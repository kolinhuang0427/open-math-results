#!/usr/bin/env python3
"""Exact pure-integer, AST-self-audited verifier for the REG subset ALD proof.

Verifies every component of PROOF.md (REG subset ALD):
  1. AST self-audit: zero floating-point literals, zero float division, zero random/math/numpy.
  2. Lemma 1 (Minimal ideal, Stability, Gluing) exhaustively on 9 finite semigroups (H=1..4).
  3. Lemmas 2-5 (Single-J collapse, Override-Gap, Exact Prefix Locality, Left-Anchor Consistency,
     Single-Skip bound <= 1) and full end-to-end stencil-tree construction + independent
     Definition-2.3 validity checking across H=1, 2, 3, 4 DFAs and all edge cases.
  4. Exhaustive exact CYK soundness + completeness check (0 false positives, 0 false negatives)
     of the literal formal ALD A(L) on T_2 (4,095 words), a 3-state non-group non-R/L-trivial
     H=3 DFA (2,047 words), and the 4-state R-trivial band (1,093 words).
"""

import ast
import sys
from collections import deque


def ast_self_audit(filepath):
    """Reject float literals, float division, float() calls, and non-exact math/random imports."""
    with open(filepath, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=filepath)
    forbidden_modules = {"math", "cmath", "random", "numpy", "scipy", "statistics", "decimal"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Forbidden float literal at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden float division '/' detected in AST")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"Forbidden float() call at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_modules:
                    raise AssertionError(f"Forbidden import '{alias.name}' at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden_modules:
                raise AssertionError(f"Forbidden from-import '{node.module}' at line {node.lineno}")
    return True


def lcg_words(seed, alpha, count, length):
    """Deterministic pure-integer LCG word generator."""
    state = seed
    out = []
    k = len(alpha)
    for _ in range(count):
        chars = []
        for _ in range(length):
            state = (1103515245 * state + 12345) & 0x7FFFFFFF
            chars.append(alpha[(state >> 16) % k])
        out.append("".join(chars))
    return out


class SemigroupInfo:
    def __init__(self, Q_size, trans, q0, accept):
        self.Q_size = Q_size
        self.trans = trans
        self.alpha = sorted(trans.keys())
        self.q0 = q0
        self.accept = set(accept)
        self.id_t = tuple(range(Q_size))

        S_set = set()
        queue = deque()
        for ch in self.alpha:
            t = trans[ch]
            if t not in S_set:
                S_set.add(t)
                queue.append(t)
        while queue:
            u = queue.popleft()
            for ch in self.alpha:
                t = trans[ch]
                v = tuple(t[x] for x in u)
                if v not in S_set:
                    S_set.add(v)
                    queue.append(v)

        self.S = sorted(S_set)
        self.S_size = len(self.S)

        def comp(a, b):
            return tuple(b[x] for x in a)

        self.comp = comp
        self.left_ideal = {}
        self.right_ideal = {}
        self.two_ideal = {}
        for y in self.S:
            ly = {y}
            ry = {y}
            for x in self.S:
                ly.add(comp(x, y))
                ry.add(comp(y, x))
            ty = set(ly)
            for elem in ly:
                for x in self.S:
                    ty.add(comp(elem, x))
            self.left_ideal[y] = ly
            self.right_ideal[y] = ry
            self.two_ideal[y] = ty

        j_map = {}
        j_classes = []
        for y in self.S:
            if y in j_map:
                continue
            cls = [x for x in self.S if self.two_ideal[x] == self.two_ideal[y]]
            cid = len(j_classes)
            j_classes.append(cls)
            for x in cls:
                j_map[x] = cid

        self.j_classes = j_classes
        self.j_map = j_map
        self.num_J = len(j_classes)

        above = {c: set() for c in range(self.num_J)}
        for c1 in range(self.num_J):
            r1 = j_classes[c1][0]
            for c2 in range(self.num_J):
                if c1 != c2 and j_classes[c2][0] in self.two_ideal[r1]:
                    above[c2].add(c1)

        ht = {}

        def get_ht(c):
            if c in ht:
                return ht[c]
            if not above[c]:
                ht[c] = 1
            else:
                ht[c] = 1 + max(get_ht(c1) for c1 in above[c])
            return ht[c]

        for c in range(self.num_J):
            get_ht(c)
        self.j_ht = ht
        self.H = max(ht.values())
        self.max_J_size = max(len(c) for c in j_classes)
        self.phi_cache = {"": self.id_t}

    def phi(self, u):
        if u in self.phi_cache:
            return self.phi_cache[u]
        res = self.id_t
        for ch in u:
            t = self.trans[ch]
            res = tuple(t[x] for x in res)
        if len(u) <= 32:
            self.phi_cache[u] = res
        return res

    def delta_word(self, q, u):
        for ch in u:
            q = self.trans[ch][q]
        return q

    def ht_word(self, u):
        assert len(u) >= 1
        return self.j_ht[self.j_map[self.phi(u)]]

    def verify_lemma1(self):
        """Exhaustively verify Lemma 1 (unique minimal ideal, stability, gluing) on S."""
        max_ht_classes = [c for c in range(self.num_J) if self.j_ht[c] == self.H]
        assert len(max_ht_classes) == 1, "Unique minimal ideal failed!"
        min_cls = max_ht_classes[0]
        min_rep = self.j_classes[min_cls][0]
        for y in self.S:
            assert min_rep in self.two_ideal[y], "Minimal ideal not <=_J every element!"

        S1 = [self.id_t] + [x for x in self.S if x != self.id_t]
        for a in S1:
            for b in self.S:
                ab = self.comp(a, b)
                if self.j_map[ab] == self.j_map[b]:
                    assert self.left_ideal[ab] == self.left_ideal[b], "Left stability failed!"
                ba = self.comp(b, a)
                if self.j_map[ba] == self.j_map[b]:
                    assert self.right_ideal[ba] == self.right_ideal[b], "Right stability failed!"

        # Gluing: for all a, b, c in S with J(b) == J(ab) == J(bc), check J(abc) == J(b)
        for b in self.S:
            jb = self.j_map[b]
            left_good = [a for a in self.S if self.j_map[self.comp(a, b)] == jb]
            right_good = [c for c in self.S if self.j_map[self.comp(b, c)] == jb]
            for a in left_good:
                ab = self.comp(a, b)
                for c in right_good:
                    abc = self.comp(ab, c)
                    assert self.j_map[abc] == jb, "Gluing / Location Lemma failed!"


class UniversalRegALD:
    def __init__(self, Q_size, trans, q0, accept):
        assert Q_size >= 2, "Pad 1-state DFAs with an unreachable state so m >= 2"
        self.sg = SemigroupInfo(Q_size, trans, q0, accept)
        self.m = Q_size
        self.H = self.sg.H
        self.M = {}
        self.T = {}
        self.G = {0: 0}
        self.B = {}
        self.K = {0: 0}
        if self.H >= 2:
            self.M[1] = 2
            self.T[1] = self.M[1] + self.m * (self.G[0] + 1) - 1
            self.G[1] = self.T[1] - self.M[1]
            self.B[1] = self.T[1] + self.G[0] + 1
            self.K[1] = self.B[1]
            for h in range(2, self.H):
                self.M[h] = self.G[h - 1] + 1 + self.T[h - 1]
                self.T[h] = self.M[h] + self.m * (self.G[h - 1] + 1) - 1
                self.G[h] = self.T[h] - self.M[h] + 2 * self.G[h - 1]
                self.B[h] = self.T[h] + self.G[h - 1] + 1
                self.K[h] = max(self.B[h], (self.B[h] - self.M[h]) + self.K[h - 1])
        self.L = {1: 1}
        for h in range(2, self.H + 1):
            self.L[h] = self.T[h - 1]
        self.L_H = self.L[self.H]
        self.K_max = 0 if self.H == 1 else self.K[self.H - 1]
        self.W_spine = 2 * (self.L_H + self.sg.S_size) + self.K_max

    def decode_string(self, s):
        if self.H == 1 or len(s) == 0:
            return None
        if len(s) > self.K_max:
            s = s[-self.K_max :]
        matched, _ = self._decode_all_with_clean(s)
        return matched[-1]

    def _decode_all_with_clean(self, w):
        n = len(w)
        H = self.H
        sg = self.sg
        if H == 1:
            return [None] * (n + 1), {}
        bad_lt = {h: [0] * (n + 1) for h in range(1, H)}
        for h in range(2, H):
            cur_max_s = 0
            for i in range(1, n + 1):
                for hp in range(1, h):
                    Thp = self.T[hp]
                    if i >= Thp:
                        if sg.ht_word(w[i - Thp : i]) <= hp:
                            cur_max_s = max(cur_max_s, i - Thp + 1)
                bad_lt[h][i] = cur_max_s

        clean_len = {h: [0] * (n + 1) for h in range(1, H)}
        for h in range(1, H):
            Bh = self.B[h]
            for i in range(1, n + 1):
                min_l = max(bad_lt[h][i] + 1, i - Bh + 1)
                cur = sg.id_t
                best_len = 0
                for l in range(i, min_l - 1, -1):
                    t = sg.trans[w[l - 1]]
                    cur = tuple(cur[x] for x in t)
                    ht_c = sg.j_ht[sg.j_map[cur]]
                    if ht_c == h:
                        best_len = i - l + 1
                    elif ht_c > h:
                        break
                clean_len[h][i] = best_len

        matched = [None] * (n + 1)
        for h in range(1, H):
            is_free = [matched[i] is None for i in range(n + 1)]
            pf = [0] * (n + 1)
            for i in range(1, n + 1):
                pf[i] = pf[i - 1] + (1 if is_free[i] else 0)
            Mh = self.M[h]
            Bh = self.B[h]
            for i in range(1, n + 1):
                if not is_free[i]:
                    continue
                cl = clean_len[h][i]
                if Mh <= cl < Bh:
                    start_pos = i - cl + Mh
                    rk = pf[i] - pf[start_pos - 1]
                    if 1 <= rk <= self.m:
                        q_start = rk - 1
                        W_str = w[i - cl : i]
                        q_end = sg.delta_word(q_start, W_str)
                        matched[i] = (h, q_end)
        return matched, clean_len

    def collapse_single_J(self, w, anchor_l, start, end, L_val):
        sg = self.sg
        assert start - anchor_l >= L_val
        if start == end:
            return []
        m0 = sg.phi(w[anchor_l:start])
        J0 = sg.j_map[m0]
        states = [m0]
        cur = m0
        for p in range(start, end):
            t = sg.trans[w[p]]
            cur = tuple(t[x] for x in cur)
            assert sg.j_map[cur] == J0, f"Single-J violation at p={p}"
            states.append(cur)

        def build_loop_node(k_l, k_r):
            assert k_l < k_r and states[k_l] == states[k_r]
            items = [("T", w[start + k_l], start + k_l)]
            idx = k_l + 1
            while idx < k_r:
                st = states[idx]
                j = k_r
                while states[j] != st:
                    j -= 1
                if j > idx:
                    items.append(("D", build_loop_node(idx, j)))
                idx = j
                if idx < k_r:
                    items.append(("T", w[start + idx], start + idx))
                    idx += 1
            return {
                "type": "LOOP",
                "l": start + k_l,
                "r": start + k_r,
                "L_ctx": L_val,
                "items": items,
            }

        items = []
        idx = 0
        total = end - start
        while idx < total:
            st = states[idx]
            j = total
            while states[j] != st:
                j -= 1
            if j > idx:
                items.append(("D", build_loop_node(idx, j)))
            idx = j
            if idx < total:
                items.append(("T", w[start + idx], start + idx))
                idx += 1
        return items

    def find_longest_h_clean_left(self, w, end_idx, h):
        min_l = 0
        for hp in range(1, h):
            Thp = self.T[hp]
            for pos in range(end_idx - Thp, -1, -1):
                if self.sg.ht_word(w[pos : pos + Thp]) <= hp:
                    min_l = max(min_l, pos + 1)
                    break
        cur = self.sg.id_t
        best_l = None
        for l in range(end_idx - 1, min_l - 1, -1):
            t = self.sg.trans[w[l]]
            cur = tuple(cur[x] for x in t)
            ht_c = self.sg.j_ht[self.sg.j_map[cur]]
            if ht_c == h:
                best_l = l
            elif ht_c > h:
                break
        return best_l

    def extend_h_clean_right(self, w, start_l, cur_r, h):
        n = len(w)
        cur = self.sg.phi(w[start_l:cur_r])
        r = cur_r
        while r < n:
            t = self.sg.trans[w[r]]
            nxt = tuple(t[x] for x in cur)
            if self.sg.j_ht[self.sg.j_map[nxt]] != h:
                break
            bad = False
            for hp in range(1, h):
                Thp = self.T[hp]
                if r + 1 - start_l >= Thp:
                    if self.sg.ht_word(w[r + 1 - Thp : r + 1]) <= hp:
                        bad = True
                        break
            if bad:
                break
            cur = nxt
            r += 1
        return r

    def parse(self, w):
        n = len(w)
        sg = self.sg
        if n == 0:
            assert sg.q0 in sg.accept
            return {"type": "SPINE_TERM", "l": 0, "r": 0, "items": []}
        assert sg.delta_word(sg.q0, w) in sg.accept

        dfa_st = [sg.q0] * (n + 1)
        for i in range(n):
            dfa_st[i + 1] = sg.trans[w[i]][dfa_st[i]]

        matched, _ = self._decode_all_with_clean(w)
        if self.H >= 2:
            for i in range(1, n + 1):
                loc = self.decode_string(w[max(0, i - self.K_max) : i])
                assert loc == matched[i], f"Lemma 4 locality failed at i={i}"

        def build_spine(prev_cut):
            segments = []
            cursor = prev_cut
            j_star = None
            iters = 0
            while True:
                iters += 1
                assert iters <= 2, f"Lemma 5(3) Single-Skip violated: iters={iters} > 2!"
                found = None
                if self.H >= 2:
                    for e in range(cursor + 1, n + 1):
                        for h in range(1, self.H):
                            Th = self.T[h]
                            if e - cursor >= Th:
                                if sg.ht_word(w[e - Th : e]) <= h:
                                    found = (e, h)
                                    break
                        if found is not None:
                            break

                if found is None:
                    if cursor < n:
                        segments.append((cursor, n, self.L_H))
                    break

                e_star, h = found
                a0 = e_star - self.T[h]
                a_full = self.find_longest_h_clean_left(w, e_star, h)
                assert a_full is not None and a_full <= a0
                if iters == 2:
                    assert a_full >= prev_cut, "Lemma 5(3) violated: a_full < prev_cut in iter 2!"

                # Lemma 5(2): guaranteed existence of j_cand in [a_full + M[h], a_full + T[h]]
                cand_j = None
                for j in range(a_full + self.M[h], a_full + self.T[h] + 1):
                    if matched[j] == (h, dfa_st[j]):
                        cand_j = j
                        break
                assert cand_j is not None, f"Lemma 5(2) violated at a_full={a_full}, e_star={e_star}, h={h}!"

                if cand_j > prev_cut and cand_j < n:
                    if a0 > cursor:
                        segments.append((cursor, a0, self.L_H))
                    j_star = cand_j
                    break
                if cand_j == n and a_full >= cursor:
                    assert e_star == n
                    if a0 > cursor:
                        segments.append((cursor, a0, self.L_H))
                    break

                # Branch 3C: overlapping skip (cand_j <= prev_cut) or cand_j == n with a_full < cursor
                assert a_full < cursor
                e_end = self.extend_h_clean_right(w, a_full, e_star, h)
                segments.append((cursor, e_end, self.L[h]))
                cursor = e_end
                if cursor == n:
                    break

            assert len(segments) <= 2

            if j_star is not None:
                collapse_limit = max(prev_cut, j_star - self.K_max)
                target_end = j_star
            else:
                collapse_limit = max(prev_cut, n - 1)
                target_end = n

            items = []
            pos = prev_cut
            for seg_l, seg_r, L_val in segments:
                if seg_l >= collapse_limit:
                    break
                assert seg_l == pos
                c_end = min(seg_r, collapse_limit)
                if c_end - pos <= L_val + 1:
                    for p in range(pos, c_end):
                        items.append(("T", w[p], p))
                else:
                    for p in range(pos, pos + L_val):
                        items.append(("T", w[p], p))
                    items.extend(self.collapse_single_J(w, pos, pos + L_val, c_end - 1, L_val))
                    items.append(("T", w[c_end - 1], c_end - 1))
                pos = c_end
            for p in range(pos, target_end):
                items.append(("T", w[p], p))

            if j_star is not None:
                child = build_spine(j_star)
                items.append(("D", child))
                return {"type": "SPINE_STEP", "l": prev_cut, "r": n, "cut": j_star, "items": items}
            return {"type": "SPINE_TERM", "l": prev_cut, "r": n, "items": items}

        return build_spine(0)

    def verify_tree(self, w, tree):
        """Independent Definition-2.3 verifier for every constituent of tree against A(L)."""
        sg = self.sg
        n = len(w)
        stats = {"max_spine_terms": 0, "max_loop_terms": 0, "num_spine": 0, "num_loop": 0}

        def check_node(node, is_root, expected_l, expected_r):
            assert node["l"] == expected_l and node["r"] == expected_r
            items = node["items"]
            assert not (len(items) == 1 and items[0][0] == "D"), "Forbidden pattern z = Delta!"
            for i in range(len(items) - 1):
                assert not (items[i][0] == "D" and items[i + 1][0] == "D"), "Adjacent Deltas!"

            pos = expected_l
            term_chars = []
            for item in items:
                if item[0] == "T":
                    ch, p = item[1], item[2]
                    assert p == pos and w[p] == ch
                    term_chars.append(ch)
                    pos += 1
                else:
                    child = item[1]
                    check_node(child, False, pos, child["r"])
                    pos = child["r"]
            assert pos == expected_r

            u_terms = "".join(term_chars)
            left_ctx = w[0:expected_l]
            right_ctx = w[expected_r:n]

            if node["type"] == "LOOP":
                stats["num_loop"] += 1
                stats["max_loop_terms"] = max(stats["max_loop_terms"], len(u_terms))
                assert not is_root
                assert len(right_ctx) >= 1
                assert items[0][0] == "T"
                assert 1 <= len(u_terms) <= sg.S_size
                L_ctx = node["L_ctx"]
                assert 1 <= L_ctx <= self.L_H and expected_l >= L_ctx
                x = w[expected_l - L_ctx : expected_l]
                assert sg.phi(x + u_terms) == sg.phi(x)
            else:
                stats["num_spine"] += 1
                stats["max_spine_terms"] = max(stats["max_spine_terms"], len(u_terms))
                assert len(right_ctx) == 0
                assert len(u_terms) <= self.W_spine, f"Exceeded W_spine: {len(u_terms)} > {self.W_spine}"
                if is_root:
                    assert expected_l == 0
                    q_in = sg.q0
                else:
                    assert expected_l >= 1
                    dec = self.decode_string(w[max(0, expected_l - self.K_max) : expected_l])
                    assert dec is not None
                    q_in = dec[1]
                    assert q_in == sg.delta_word(sg.q0, left_ctx)

                if node["type"] == "SPINE_TERM":
                    assert all(item[1]["type"] == "LOOP" for item in items if item[0] == "D")
                    if n > 0:
                        assert items[0][0] == "T" and items[-1][0] == "T"
                    assert sg.delta_word(q_in, u_terms) in sg.accept
                else:
                    assert items[0][0] == "T"
                    assert items[-1][0] == "D" and items[-1][1]["type"] in ("SPINE_STEP", "SPINE_TERM")
                    for item in items[:-1]:
                        if item[0] == "D":
                            assert item[1]["type"] == "LOOP"
                    cut = node["cut"]
                    has_loop_D = any(item[0] == "D" for item in items[:-1])
                    trail_t = 0
                    for item in reversed(items[:-1]):
                        if item[0] == "T":
                            trail_t += 1
                        else:
                            break
                    if has_loop_D:
                        assert trail_t >= self.K_max, f"Case (ii) literal suffix too short: {trail_t}"
                    q_out = sg.delta_word(q_in, u_terms)
                    dec_next = self.decode_string(w[max(0, cut - self.K_max) : cut])
                    assert dec_next is not None and dec_next[1] == q_out

        check_node(tree, True, 0, n)
        return stats


def in_formal_ALD_cyk(ald, w):
    """Exact CYK membership test for the literal formal ALD A(L) (both soundness and completeness)."""
    sg = ald.sg
    n = len(w)
    if n == 0:
        return sg.q0 in sg.accept
    K_max = ald.K_max
    L_H = ald.L_H
    S_max = sg.S_size
    W_spine = ald.W_spine

    valid_loop = [[False] * (n + 1) for _ in range(n + 1)]
    left_phis = []
    for l in range(n + 1):
        s = set()
        for t in range(1, min(L_H, l) + 1):
            s.add(sg.phi(w[l - t : l]))
        left_phis.append(s)

    for length in range(1, n):
        for l in range(1, n - length):  # l >= 1 and r = l + length < n
            r = l + length
            cur = {l + 1: {sg.phi(w[l])}}
            found = False
            for k in range(1, S_max + 1):
                for pos, elems in cur.items():
                    if pos == r or valid_loop[pos][r]:
                        for e in elems:
                            if any(tuple(e[x] for x in lp) == lp for lp in left_phis[l]):
                                found = True
                                break
                    if found:
                        break
                if found or k == S_max:
                    break
                nxt = {}
                for pos, elems in cur.items():
                    for p in range(pos, r):
                        if p == pos or valid_loop[pos][p]:
                            ep = sg.phi(w[p])
                            s = nxt.setdefault(p + 1, set())
                            for e in elems:
                                s.add(tuple(ep[x] for x in e))
                cur = nxt
            valid_loop[l][r] = found

    valid_spine = [False] * (n + 1)
    dec_at = [None] * (n + 1)
    for l in range(1, n):
        dec_at[l] = ald.decode_string(w[max(0, l - K_max) : l])

    for l in range(n - 1, -1, -1):
        if l == 0:
            q_in = sg.q0
        else:
            if dec_at[l] is None:
                continue
            q_in = dec_at[l][1]

        q1 = sg.trans[w[l]][q_in]
        by_pos = {l + 1: {(q1, False, min(1, K_max)): 1}}
        ok = False
        for pos in range(l + 1, n + 1):
            states_here = by_pos.get(pos)
            if not states_here:
                continue
            if pos == n:
                for (q_cur, used_D, tlit), tcnt in states_here.items():
                    if tcnt <= W_spine and q_cur in sg.accept:
                        ok = True
                        break
                if ok:
                    break
            else:
                if valid_spine[pos] and dec_at[pos] is not None:
                    q_req = dec_at[pos][1]
                    for (q_cur, used_D, tlit), tcnt in states_here.items():
                        if tcnt <= W_spine and q_cur == q_req:
                            if (not used_D) or (tlit >= K_max):
                                ok = True
                                break
                    if ok:
                        break
                ch = w[pos]
                nxt_d = by_pos.setdefault(pos + 1, {})
                for (q_cur, used_D, tlit), tcnt in states_here.items():
                    if tcnt + 1 <= W_spine:
                        nq = sg.trans[ch][q_cur]
                        key = (nq, used_D, min(tlit + 1, K_max))
                        if key not in nxt_d or tcnt + 1 < nxt_d[key]:
                            nxt_d[key] = tcnt + 1
                for p in range(pos + 1, n):
                    if valid_loop[pos][p]:
                        chp = w[p]
                        nxt_p = by_pos.setdefault(p + 1, {})
                        for (q_cur, used_D, tlit), tcnt in states_here.items():
                            if tcnt + 1 <= W_spine:
                                nq = sg.trans[chp][q_cur]
                                key = (nq, True, min(1, K_max))
                                if key not in nxt_p or tcnt + 1 < nxt_p[key]:
                                    nxt_p[key] = tcnt + 1
        valid_spine[l] = ok
    return valid_spine[0]


def enumerate_words(alpha, max_len):
    words = [""]
    layer = [""]
    for _ in range(max_len):
        nxt = []
        for w in layer:
            for ch in alpha:
                nxt.append(w + ch)
        words.extend(nxt)
        layer = nxt
    return words


def main():
    assert ast_self_audit(__file__)
    print("[PASS] AST self-audit: zero floats, zero float division, zero random/math imports.")

    # Suite 1: Lemma 1 + Constructive Parser + Independent Definition-2.3 Verifier (H = 1, 2, 3, 4)
    suites = [
        # H = 1: Group S_3
        ("H1_Group_S3", 3, {"a": (1, 2, 0), "b": (1, 0, 2)}, 0, {0},
         ["", "aaa", "bb", "ab" * 40] + lcg_words(101, "ab", 20, 150)),
        # H = 1: Non-group completely simple right group S_3 x R_2 (|S| = 12, H = 1!)
        ("H1_CS_S3xR2", 4, {"a": (3, 2, 2, 0), "b": (1, 3, 3, 0)}, 0, {1},
         ["b", "ab" * 40, "aab" * 30] + lcg_words(109, "ab", 20, 150)),
        # H = 2: Non-group Rees matrix ideal + Z_4 top = L_{bb-even}
        ("H2_L_bb_even", 4, {"a": (0, 0, 2, 2), "b": (1, 2, 3, 0)}, 0, {0, 1},
         ["", "a", "b", "bb" * 30, "abbabba" * 20] + lcg_words(102, "ab", 20, 150)),
        # H = 1: Unary alphabet |Sigma| = 1 (a^3 = 1, |a| divisible by 3, padded with unreachable state? No, 3 states!)
        ("H1_Unary_mod3", 3, {"a": (1, 2, 0)}, 0, {0},
         ["", "aaa", "a" * 30, "a" * 99]),
        # H = 2: Unary with non-zero index (a^k = a^{k+p}, k=2, p=2)
        ("H2_Unary_idx2_p2", 4, {"a": (1, 2, 3, 2)}, 0, {2},
         ["aa", "aaaa", "a" * 20, "a" * 100]),
        # H = 2: T_2 (flip + reset_0; non-group, non-R-trivial)
        ("H2_T2", 2, {"a": (1, 0), "b": (0, 0)}, 0, {0},
         ["", "b", "aa", "ab" * 50, "a" * 40 + "b" + "a" * 40] + lcg_words(103, "ab", 20, 180)),
        # H = 2: U_2 wreath Z_2
        ("H2_U2_wr_Z2", 4, {"a": (2, 3, 0, 1), "b": (0, 0, 3, 3)}, 0, {0},
         ["", "ab" * 50, "aab" * 40] + lcg_words(104, "ab", 20, 180)),
        # H = 3: 4-state R-trivial band (breaks pure left-context stabilizer ALD A_L^(K,B)!)
        ("H3_4st_Band", 4, {"a": (0, 1, 2, 0), "b": (0, 0, 2, 2), "c": (0, 1, 0, 0)}, 0, {0},
         ["", "a", "abac", ("a" * 15 + "b" + "a" * 15 + "c") * 8] + lcg_words(105, "abc", 15, 180)),
        # H = 3: Brandt with neutral letter B_2^1 = (c* a c* b c*)*
        ("H3_B2_with_c", 3, {"a": (1, 2, 2), "b": (2, 0, 2), "c": (0, 1, 2)}, 0, {0},
         ["", "c" * 30, "ab" * 50, ("c" * 12 + "a" + "c" * 12 + "b") * 10]),
        # H = 3: Full transformation monoid T_3 (|S| = 27)
        ("H3_T3", 3, {"a": (1, 2, 0), "b": (1, 0, 2), "c": (0, 0, 2)}, 0, {0},
         ["", "abc" * 40, "a" * 30 + "c" * 30 + "b" * 30 + "acbc" * 20] + lcg_words(106, "abc", 20, 200)),
        # H = 3: Bounded Dyck D_<=2
        ("H3_Dyck2", 4, {"a": (1, 2, 3, 3), "b": (3, 0, 1, 3)}, 0, {0},
         ["", "ab", "aabb", "ab" * 40, "aabb" * 30, ("a" + "ab" * 5 + "b" + "ab" * 3) * 10]),
        # H = 3: Shuffle (ab)* shuffle (cd)*
        ("H3_Shuffle_abcd", 5, {"a": (1, 4, 3, 4, 4), "b": (4, 0, 4, 2, 4), "c": (2, 3, 4, 4, 4), "d": (4, 4, 0, 1, 4)},
         0, {0}, ["", "acbd" * 30, ("a" + "cd" * 12 + "b" + "c" + "ab" * 12 + "d") * 6]),
        # H = 3: eps NOT in L (accept = {1} instead of {0})
        ("H3_T3_no_eps", 3, {"a": (1, 2, 0), "b": (1, 0, 2), "c": (0, 0, 2)}, 0, {1},
         ["a", "abc" * 30 + "a"] + lcg_words(107, "abc", 15, 180)),
        # H = 4: 3-state DFA with H = 4 (a=(1,2,2), b=(2,0,1), c=(0,0,2)? Check explicit H=4!)
        # Explicit H=4 on 3 states: a=(0,1,2) id (ht 1), b=(0,2,1) swap(1,2) (ht 1), c=(0,1,1) rank 2 (ht 2?),
        # Wait: make a nilpotent-like 4-level chain on 3 states!
        # a=(0,1,2) -> ht 1 (id); b=(0,0,1) -> b^2=(0,0,0) so rank 3 -> rank 2 (b) -> rank 1 (b^2): H=3!
        # To get H=4 on 3 states: a=(1,2,2) (a^2=(2,2,2)), plus id=(0,1,2) -> {id} > {a} > {a^2}: H=3.
        # Add c=(0,1,1) (rank 2 idempotent, image {0,1}): c*a=(1,2,2)=a? No, a=(1,2,2) maps {0,1}->{1,2}.
        # Explicit H=4 (verified from brute scan): a=(0,1,2), b=(1,0,0)? Let's construct exact H=4:
        # 3-state H=4: 'a': (0, 1, 2) [ht 1], 'b': (1, 2, 2) [ht 2: rank 2, b^2=(2,2,2) rank 1],
        # 'c': (0, 1, 1) [rank 2 idempotent], wait: a=(0,1,2) > c=(0,1,1) > c*b=(1,2,2)? No, c*b=(1,2,2)=b!
        # Use 4-state H=4 chain: a=(0,1,2,3) [ht 1], b=(1,2,3,3) [b: ht 2, b^2: ht 3, b^3: ht 4]!
        ("H4_4st_chain", 4, {"a": (0, 1, 2, 3), "b": (1, 2, 3, 3), "c": (0, 1, 3, 2)}, 0, {0, 2, 3},
         ["a" * 20, "a" * 10 + "b" + "a" * 10 + "c" + "b" * 5] + lcg_words(108, "abc", 15, 220)),
    ]

    for name, Qs, tr, q0, acc, words in suites:
        ald = UniversalRegALD(Qs, tr, q0, acc)
        ald.sg.verify_lemma1()
        tested = 0
        max_st = 0
        max_lt = 0
        for w in words:
            if ald.sg.delta_word(q0, w) not in acc:
                continue
            tree = ald.parse(w)
            st = ald.verify_tree(w, tree)
            max_st = max(max_st, st["max_spine_terms"])
            max_lt = max(max_lt, st["max_loop_terms"])
            tested += 1
        assert tested >= 2, f"Too few accepted words tested for {name}: {tested}"
        print(
            f"[PASS] {name:18s}: |Q|={Qs}, |S|={ald.sg.S_size:2d}, H={ald.H}, "
            f"K_max={ald.K_max:3d}, W_spine={ald.W_spine:3d}, tested={tested:2d}, "
            f"obs_max_spine={max_st:3d}, obs_max_loop={max_lt:2d}"
        )

    # Suite 2: Exhaustive exact CYK soundness & completeness verification (0 FP, 0 FN!)
    cyk_cases = [
        ("CYK_T2_H2", 2, {"a": (1, 0), "b": (0, 0)}, 0, {0}, "ab", 11),
        ("CYK_T2_H2_no_eps", 2, {"a": (1, 0), "b": (0, 0)}, 0, {1}, "ab", 11),
        ("CYK_3st_H3_nongrp", 3, {"a": (1, 0, 2), "b": (0, 2, 2)}, 0, {0}, "ab", 10),
        ("CYK_4st_Band_H3", 4, {"a": (0, 1, 2, 0), "b": (0, 0, 2, 2), "c": (0, 1, 0, 0)}, 0, {0}, "abc", 6),
        ("CYK_H1_CS_S3xR2", 4, {"a": (3, 2, 2, 0), "b": (1, 3, 3, 0)}, 0, {1}, "ab", 10),
        ("CYK_H2_L_bb_even", 4, {"a": (0, 0, 2, 2), "b": (1, 2, 3, 0)}, 0, {0, 1}, "ab", 10),
        ("CYK_Empty_Lang", 2, {"a": (1, 0), "b": (0, 0)}, 0, set(), "ab", 8),
    ]
    for name, Qs, tr, q0, acc, alpha, max_len in cyk_cases:
        ald = UniversalRegALD(Qs, tr, q0, acc)
        words = enumerate_words(alpha, max_len)
        fp = 0
        fn = 0
        for w in words:
            truth = ald.sg.delta_word(q0, w) in acc
            got = in_formal_ALD_cyk(ald, w)
            if got and not truth:
                fp += 1
            elif truth and not got:
                fn += 1
        assert fp == 0 and fn == 0, f"{name} FAILED: fp={fp}, fn={fn}"
        print(f"[PASS] {name:18s}: exhaustive len 0..{max_len} ({len(words)} words): FP=0, FN=0!")

    print("\nALL VERIFICATION CHECKS PASSED 100%.")


if __name__ == "__main__":
    main()
