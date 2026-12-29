"""Exact pure-integer verifier for single-peaked Plurality partition-of-candidates control.

Checks:
1. AST self-audit: imports only ast and sys; zero floats, complex numbers,
   division, floor division, modulo, exponentiation, shifts, or bitwise ops.
2. Exact single-peaked order counts (2^(m-1)) for m=1..5 and exhaustive
   verification of Lemma 1 (Single-Peaked Plurality Locality) for m=3..5.
3. Exact equivalence between all 8 polynomial-time DPs
   (CCPC-TE, CCPC-TP, CCRPC-TE, CCRPC-TP, DCPC-TE, DCPC-TP, DCRPC-TE, DCRPC-TP)
   and exhaustive brute-force enumeration over all 2^m partitions (C1, C2),
   under both allow_empty=True and allow_empty=False, on:
   - degenerate edge cases (m=1, m=2, n=0);
   - concrete witnesses (screening witness, TE-vs-TP separation,
     allow_empty separation, large binary-scale voter weights);
   - deterministic pseudo-random single-peaked profiles (m=3..5 for all 8;
     m=6 for the 6 O(m^10) problems).
4. Co-winner (non-unique-winner) remark checks on CCPC-TE and CCRPC-TE.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.Invert,
    )
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden import-from")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("forbidden constant type")
        elif isinstance(node, banned_ops):
            raise AssertionError("forbidden op: " + type(node).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "eval", "exec", "pow"):
                raise AssertionError("forbidden call: " + node.func.id)
    return node_count, sorted(set(imports))


def mod_sub(x, m):
    """Exact x mod m for nonnegative x and positive m using doubling and subtraction only."""
    if x < m:
        return x
    pows = [m]
    while pows[-1] + pows[-1] <= x:
        pows.append(pows[-1] + pows[-1])
    i = len(pows) - 1
    while i >= 0:
        if x >= pows[i]:
            x = x - pows[i]
        i = i - 1
    return x


class LCG:
    """Pure-integer, subtraction-only deterministic PRNG."""

    def __init__(self, seed):
        self.state = seed
        self.modulus = 65521
        self.mult = 17
        self.inc = 139

    def next_raw(self):
        self.state = mod_sub(self.state * self.mult + self.inc, self.modulus)
        return self.state

    def randrange(self, k):
        return mod_sub(self.next_raw(), k)

    def randint(self, lo, hi):
        return lo + self.randrange(hi - lo + 1)

    def choice(self, seq):
        return seq[self.randrange(len(seq))]


def gen_sp_orders(m):
    """Generate all 2^(m-1) strict single-peaked orders on axis 0 < 1 < ... < m-1."""
    out = []
    for peak in range(m):
        def build(lo, hi, cur):
            if lo < 0 and hi >= m:
                out.append(tuple(cur))
                return
            if lo >= 0:
                build(lo - 1, hi, cur + [lo])
            if hi < m:
                build(lo, hi + 1, cur + [hi])
        build(peak - 1, peak + 1, [peak])
    return out


def is_single_peaked(m, order):
    """Check forbidden-configuration definition: middle of any triple never last."""
    pos = [0] * m
    for idx in range(m):
        pos[order[idx]] = idx
    for a in range(m):
        for b in range(a + 1, m):
            for c in range(b + 1, m):
                if pos[b] > pos[a] and pos[b] > pos[c]:
                    return False
    return True


def all_subsets(m):
    """Enumerate all subsets of 0..m-1 as sorted lists (no bitops)."""
    res = [[]]
    for c in range(m):
        nxt = []
        for s in res:
            nxt.append(s)
            nxt.append(s + [c])
        res = nxt
    return res


def all_partitions(m):
    """Enumerate all ordered partitions (C1, C2) of 0..m-1 (no bitops)."""
    res = [([], [])]
    for c in range(m):
        nxt = []
        for c1, c2 in res:
            nxt.append((c1 + [c], c2))
            nxt.append((c1, c2 + [c]))
        res = nxt
    return res


def plur_winners_weighted(subset, votes, weights):
    if not subset:
        return []
    present = {}
    scores = {}
    for c in subset:
        present[c] = True
        scores[c] = 0
    for idx in range(len(votes)):
        w = weights[idx]
        for c in votes[idx]:
            if c in present:
                scores[c] = scores[c] + w
                break
    best = None
    for c in subset:
        if best is None or scores[c] > best:
            best = scores[c]
    winners = []
    for c in subset:
        if scores[c] == best:
            winners.append(c)
    return winners


def advance(subset, votes, weights, model):
    w = plur_winners_weighted(subset, votes, weights)
    if model == "TE":
        if len(w) == 1:
            return w
        return []
    return w


def union_sorted(a, b, m):
    seen = [False] * m
    for x in a:
        seen[x] = True
    for x in b:
        seen[x] = True
    return [x for x in range(m) if seen[x]]


def bf_control(m, votes, weights, p, kind, model, constructive, allow_empty, unique_final=True):
    for c1, c2 in all_partitions(m):
        if not allow_empty and (not c1 or not c2):
            continue
        w1 = advance(c1, votes, weights, model)
        if kind == "PC":
            final_c = union_sorted(w1, c2, m)
        else:
            w2 = advance(c2, votes, weights, model)
            final_c = union_sorted(w1, w2, m)
        wf = plur_winners_weighted(final_c, votes, weights)
        if unique_final:
            p_wins = (wf == [p])
        else:
            p_wins = (p in wf)
        if constructive and p_wins:
            return True
        if (not constructive) and (not p_wins):
            return True
    return False


def precompute_V(m, votes, weights):
    pos_list = []
    for v in votes:
        pos = [0] * m
        for idx in range(m):
            pos[v[idx]] = idx
        pos_list.append(pos)
    V = {}
    for c in range(m):
        for a in range(-1, c):
            for b in range(c + 1, m + 1):
                total = 0
                for vi in range(len(votes)):
                    pc = pos_list[vi][c]
                    ok = True
                    if a >= 0 and pos_list[vi][a] < pc:
                        ok = False
                    if b < m and pos_list[vi][b] < pc:
                        ok = False
                    if ok:
                        total = total + weights[vi]
                V[(a, c, b)] = total
    return V


def final_ok(score, target, constructive, unique_final):
    if constructive:
        return (score < target) if unique_final else (score <= target)
    return (score >= target) if unique_final else (score > target)


def check_elim_1(m, V, p, allow_empty, strict):
    """Test existence of nonempty C1 subset C, C2 = C - C1 nonempty (unless allow_empty),
    with p in C1 and some w in C1 - {p} having score(w) > score(p) (strict) or >= score(p)."""
    BOT = -1
    TOP = m
    for w in range(m):
        if w == p:
            continue
        for ap in range(-1, p):
            for bp in range(p + 1, m + 1):
                sp = V[(ap, p, bp)]
                states = {(BOT, BOT, 0, 0)}
                for i in range(m):
                    ns = set()
                    for x1, y1, g, e2 in states:
                        if i == p:
                            if y1 != ap:
                                continue
                            ng = g
                            if y1 == w:
                                sc = V[(x1, w, p)]
                                if (strict and sc > sp) or ((not strict) and sc >= sp):
                                    ng = 1
                            ns.add((y1, p, ng, e2))
                        else:
                            # place i in C1
                            ok1 = True
                            if i < p and i > ap:
                                ok1 = False
                            if i > p and y1 == p and i != bp:
                                ok1 = False
                            if ok1:
                                ng = g
                                if y1 == w:
                                    sc = V[(x1, w, i)]
                                    if (strict and sc > sp) or ((not strict) and sc >= sp):
                                        ng = 1
                                ns.add((y1, i, ng, e2))
                            # place i in C2 (cannot if i == w)
                            if i != w:
                                ns.add((x1, y1, g, 1))
                    states = ns
                    if not states:
                        break
                for x1, y1, g, e2 in states:
                    if y1 == p and bp != TOP:
                        continue
                    if (not allow_empty) and e2 == 0:
                        continue
                    ng = g
                    if y1 == w:
                        sc = V[(x1, w, TOP)]
                        if (strict and sc > sp) or ((not strict) and sc >= sp):
                            ng = 1
                    if ng == 1:
                        return True
    return False


def degenerate_empty_ok(m, votes, weights, p, kind, model, constructive, unique_final):
    all_c = list(range(m))
    final_sets = [advance(all_c, votes, weights, model)]
    if kind == "PC":
        final_sets.append(all_c)
    for final_c in final_sets:
        wf = plur_winners_weighted(final_c, votes, weights)
        p_wins = (wf == [p]) if unique_final else (p in wf)
        if constructive and p_wins:
            return True
        if (not constructive) and (not p_wins):
            return True
    return False


def dp_pc_te(m, votes, weights, p, constructive, allow_empty, unique_final=True):
    if m == 1 and not allow_empty:
        return False
    if allow_empty and degenerate_empty_ok(m, votes, weights, p, "PC", "TE", constructive, unique_final):
        return True
    V = precompute_V(m, votes, weights)
    BOT = -1
    TOP = m
    all_scores = sorted(set(V.values()))

    if (not constructive) and check_elim_1(m, V, p, allow_empty, False):
        return True

    # Case A: p in C1, W(C1) = {p}, F = {p} U C2
    for a1 in range(-1, p):
        for b1 in range(p + 1, m + 1):
            s1 = V[(a1, p, b1)]
            for a2 in range(-1, p):
                for b2 in range(p + 1, m + 1):
                    if (not allow_empty) and a2 == BOT and b2 == TOP:
                        continue
                    s2 = V[(a2, p, b2)]
                    if constructive:
                        def check_side(seq, t1, t2, is_left):
                            S = BOT if is_left else TOP
                            states = {(S, S, S, S)}
                            for i in seq:
                                ns = set()
                                for x1, y1, x2, y2 in states:
                                    if (is_left and i <= t1) or ((not is_left) and i >= t1):
                                        ok = True
                                        if y1 != S:
                                            sc = V[(x1, y1, i)] if is_left else V[(i, y1, x1)]
                                            if sc >= s1:
                                                ok = False
                                        if ok:
                                            ns.add((y1, i, x2, y2))
                                    if (is_left and i <= t2) or ((not is_left) and i >= t2):
                                        ok = True
                                        if y2 != S:
                                            sc = V[(x2, y2, i)] if is_left else V[(i, y2, x2)]
                                            if not final_ok(sc, s2, True, unique_final):
                                                ok = False
                                        if ok:
                                            ns.add((x1, y1, y2, i))
                                states = ns
                                if not states:
                                    return False
                            for x1, y1, x2, y2 in states:
                                if y1 != t1 or y2 != t2:
                                    continue
                                if y1 != S:
                                    sc = V[(x1, y1, p)] if is_left else V[(p, y1, x1)]
                                    if sc >= s1:
                                        continue
                                if y2 != S:
                                    sc = V[(x2, y2, p)] if is_left else V[(p, y2, x2)]
                                    if not final_ok(sc, s2, True, unique_final):
                                        continue
                                return True
                            return False
                        left_seq = list(range(0, p))
                        right_seq = list(range(m - 1, p, -1))
                        if check_side(left_seq, a1, a2, True) and check_side(right_seq, b1, b2, False):
                            return True
                    else:
                        states = {(BOT, BOT, BOT, BOT, 0)}
                        for i in range(m):
                            ns = set()
                            for x1, y1, x2, y2, ff in states:
                                if i == p:
                                    if y1 != a1 or y2 != a2:
                                        continue
                                    if y1 != BOT and V[(x1, y1, p)] >= s1:
                                        continue
                                    nff = ff
                                    if y2 != BOT and final_ok(V[(x2, y2, p)], s2, False, unique_final):
                                        nff = 1
                                    ns.add((y1, p, y2, p, nff))
                                else:
                                    ok1 = (not (i < p and i > a1)) and (not (i > p and y1 == p and i != b1))
                                    if ok1 and y1 != BOT and y1 != p and V[(x1, y1, i)] >= s1:
                                        ok1 = False
                                    if ok1:
                                        ns.add((y1, i, x2, y2, ff))
                                    ok2 = (not (i < p and i > a2)) and (not (i > p and y2 == p and i != b2))
                                    if ok2:
                                        nff = ff
                                        if y2 != BOT and y2 != p and final_ok(V[(x2, y2, i)], s2, False, unique_final):
                                            nff = 1
                                        ns.add((x1, y1, y2, i, nff))
                            states = ns
                            if not states:
                                break
                        for x1, y1, x2, y2, ff in states:
                            if y1 == p and b1 != TOP:
                                continue
                            if y1 != BOT and y1 != p and V[(x1, y1, TOP)] >= s1:
                                continue
                            if y2 == p and b2 != TOP:
                                continue
                            nff = ff
                            if y2 != BOT and y2 != p and final_ok(V[(x2, y2, TOP)], s2, False, unique_final):
                                nff = 1
                            if nff == 1:
                                return True

    # Case B1: p in C2, adv_TE(C1) = empty (C1 nonempty tie at M), F = C2
    for M in all_scores:
        for a2 in range(-1, p):
            for b2 in range(p + 1, m + 1):
                s2 = V[(a2, p, b2)]
                states = {(BOT, BOT, 0, BOT, BOT, 0)}
                for i in range(m):
                    ns = set()
                    for x1, y1, f1, x2, y2, ff in states:
                        if i == p:
                            if y2 != a2:
                                continue
                            nff = ff
                            if y2 != BOT:
                                sc = V[(x2, y2, p)]
                                if constructive:
                                    if not final_ok(sc, s2, True, unique_final):
                                        continue
                                else:
                                    if final_ok(sc, s2, False, unique_final):
                                        nff = 1
                            ns.add((x1, y1, f1, y2, p, nff))
                        else:
                            ok1 = True
                            nf1 = f1
                            if y1 != BOT:
                                sc = V[(x1, y1, i)]
                                if sc > M:
                                    ok1 = False
                                elif sc == M:
                                    nf1 = 2 if f1 >= 1 else 1
                            if ok1:
                                ns.add((y1, i, nf1, x2, y2, ff))
                            ok2 = (not (i < p and i > a2)) and (not (i > p and y2 == p and i != b2))
                            nff = ff
                            if ok2 and y2 != BOT and y2 != p:
                                sc = V[(x2, y2, i)]
                                if constructive:
                                    if not final_ok(sc, s2, True, unique_final):
                                        ok2 = False
                                else:
                                    if final_ok(sc, s2, False, unique_final):
                                        nff = 1
                            if ok2:
                                ns.add((x1, y1, f1, y2, i, nff))
                    states = ns
                    if not states:
                        break
                for x1, y1, f1, x2, y2, ff in states:
                    nf1 = f1
                    if y1 != BOT:
                        sc = V[(x1, y1, TOP)]
                        if sc > M:
                            continue
                        if sc == M:
                            nf1 = 2 if f1 >= 1 else 1
                    if nf1 != 2:
                        continue
                    if y2 == p and b2 != TOP:
                        continue
                    nff = ff
                    if y2 != BOT and y2 != p:
                        sc = V[(x2, y2, TOP)]
                        if constructive:
                            if not final_ok(sc, s2, True, unique_final):
                                continue
                        else:
                            if final_ok(sc, s2, False, unique_final):
                                nff = 1
                    if constructive or nff == 1:
                        return True

    # Case B2: p in C2, W(C1) = {w}, F = {w} U C2
    for w in range(m):
        if w == p:
            continue
        for a1 in range(-1, w):
            for b1 in range(w + 1, m + 1):
                s1 = V[(a1, w, b1)]
                for a2 in range(-1, p):
                    for b2 in range(p + 1, m + 1):
                        s2 = V[(a2, p, b2)]
                        states = {(BOT, BOT, BOT, BOT, 0)}
                        for i in range(m):
                            ns = set()
                            for x1, y1, x2, y2, ff in states:
                                if i == w:
                                    if y1 != a1:
                                        continue
                                    if y1 != BOT and V[(x1, y1, w)] >= s1:
                                        continue
                                    if w < p and w > a2:
                                        continue
                                    if w > p and y2 == p and w != b2:
                                        continue
                                    nff = ff
                                    if y2 != BOT and y2 != p:
                                        sc = V[(x2, y2, w)]
                                        if constructive:
                                            if not final_ok(sc, s2, True, unique_final):
                                                continue
                                        else:
                                            if final_ok(sc, s2, False, unique_final):
                                                nff = 1
                                    ns.add((y1, w, y2, w, nff))
                                elif i == p:
                                    if y2 != a2:
                                        continue
                                    nff = ff
                                    if y2 != BOT:
                                        sc = V[(x2, y2, p)]
                                        if constructive:
                                            if not final_ok(sc, s2, True, unique_final):
                                                continue
                                        else:
                                            if final_ok(sc, s2, False, unique_final):
                                                nff = 1
                                    ns.add((x1, y1, y2, p, nff))
                                else:
                                    ok1 = (not (i < w and i > a1)) and (not (i > w and y1 == w and i != b1))
                                    if ok1 and y1 != BOT and y1 != w and V[(x1, y1, i)] >= s1:
                                        ok1 = False
                                    if ok1:
                                        ns.add((y1, i, x2, y2, ff))
                                    ok2 = (not (i < p and i > a2)) and (not (i > p and y2 == p and i != b2))
                                    nff = ff
                                    if ok2 and y2 != BOT and y2 != p:
                                        sc = V[(x2, y2, i)]
                                        if constructive:
                                            if not final_ok(sc, s2, True, unique_final):
                                                ok2 = False
                                        else:
                                            if final_ok(sc, s2, False, unique_final):
                                                nff = 1
                                    if ok2:
                                        ns.add((x1, y1, y2, i, nff))
                            states = ns
                            if not states:
                                break
                        for x1, y1, x2, y2, ff in states:
                            if y1 == w and b1 != TOP:
                                continue
                            if y1 != BOT and y1 != w and V[(x1, y1, TOP)] >= s1:
                                continue
                            if y2 == p and b2 != TOP:
                                continue
                            nff = ff
                            if y2 != BOT and y2 != p:
                                sc = V[(x2, y2, TOP)]
                                if constructive:
                                    if not final_ok(sc, s2, True, unique_final):
                                        continue
                                else:
                                    if final_ok(sc, s2, False, unique_final):
                                        nff = 1
                            if constructive or nff == 1:
                                return True
    return False


def dp_rpc_te(m, votes, weights, p, constructive, allow_empty, unique_final=True):
    if m == 1 and not allow_empty:
        return False
    if allow_empty and degenerate_empty_ok(m, votes, weights, p, "RPC", "TE", constructive, unique_final):
        return True
    V = precompute_V(m, votes, weights)
    BOT = -1
    TOP = m
    all_scores = sorted(set(V.values()))

    if (not constructive) and check_elim_1(m, V, p, allow_empty, False):
        return True

    # Case 1 (constructive only): W(C1) = {p}, adv_TE(C2) = empty
    if constructive:
        for M in all_scores:
            for a1 in range(-1, p):
                for b1 in range(p + 1, m + 1):
                    s1 = V[(a1, p, b1)]
                    states = {(BOT, BOT, BOT, BOT, 0)}
                    for i in range(m):
                        ns = set()
                        for x1, y1, x2, y2, f2 in states:
                            if i == p:
                                if y1 == a1 and (y1 == BOT or V[(x1, y1, p)] < s1):
                                    ns.add((y1, p, x2, y2, f2))
                            else:
                                ok1 = (not (i < p and i > a1)) and (not (i > p and y1 == p and i != b1))
                                if ok1 and y1 != BOT and y1 != p and V[(x1, y1, i)] >= s1:
                                    ok1 = False
                                if ok1:
                                    ns.add((y1, i, x2, y2, f2))
                                ok2 = True
                                nf2 = f2
                                if y2 != BOT:
                                    sc = V[(x2, y2, i)]
                                    if sc > M:
                                        ok2 = False
                                    elif sc == M:
                                        nf2 = 2 if f2 >= 1 else 1
                                if ok2:
                                    ns.add((x1, y1, y2, i, nf2))
                        states = ns
                        if not states:
                            break
                    for x1, y1, x2, y2, f2 in states:
                        if y1 == p and b1 != TOP:
                            continue
                        if y1 != BOT and y1 != p and V[(x1, y1, TOP)] >= s1:
                            continue
                        nf2 = f2
                        if y2 != BOT:
                            sc = V[(x2, y2, TOP)]
                            if sc > M:
                                continue
                            if sc == M:
                                nf2 = 2 if f2 >= 1 else 1
                        if nf2 == 2:
                            return True

    # Case 2: W(C1) = {p}, W(C2) = {w}, check final {p, w}
    for w in range(m):
        if w == p:
            continue
        if w < p:
            p_sc = V[(w, p, TOP)]
            w_sc = V[(BOT, w, p)]
        else:
            p_sc = V[(BOT, p, w)]
            w_sc = V[(p, w, TOP)]
        if not final_ok(w_sc, p_sc, constructive, unique_final):
            continue
        for a1 in range(-1, p):
            for b1 in range(p + 1, m + 1):
                s1 = V[(a1, p, b1)]
                for a2 in range(-1, w):
                    for b2 in range(w + 1, m + 1):
                        s2 = V[(a2, w, b2)]
                        states = {(BOT, BOT, BOT, BOT)}
                        for i in range(m):
                            ns = set()
                            for x1, y1, x2, y2 in states:
                                if i == p:
                                    if y1 == a1 and (y1 == BOT or V[(x1, y1, p)] < s1):
                                        ns.add((y1, p, x2, y2))
                                elif i == w:
                                    if y2 == a2 and (y2 == BOT or V[(x2, y2, w)] < s2):
                                        ns.add((x1, y1, y2, w))
                                else:
                                    ok1 = (not (i < p and i > a1)) and (not (i > p and y1 == p and i != b1))
                                    if ok1 and y1 != BOT and y1 != p and V[(x1, y1, i)] >= s1:
                                        ok1 = False
                                    if ok1:
                                        ns.add((y1, i, x2, y2))
                                    ok2 = (not (i < w and i > a2)) and (not (i > w and y2 == w and i != b2))
                                    if ok2 and y2 != BOT and y2 != w and V[(x2, y2, i)] >= s2:
                                        ok2 = False
                                    if ok2:
                                        ns.add((x1, y1, y2, i))
                            states = ns
                            if not states:
                                break
                        for x1, y1, x2, y2 in states:
                            if y1 == p and b1 != TOP:
                                continue
                            if y1 != BOT and y1 != p and V[(x1, y1, TOP)] >= s1:
                                continue
                            if y2 == w and b2 != TOP:
                                continue
                            if y2 != BOT and y2 != w and V[(x2, y2, TOP)] >= s2:
                                continue
                            return True
    return False


def dp_pc_tp(m, votes, weights, p, constructive, allow_empty, unique_final=True):
    if m == 1 and not allow_empty:
        return False
    if allow_empty and degenerate_empty_ok(m, votes, weights, p, "PC", "TP", constructive, unique_final):
        return True
    V = precompute_V(m, votes, weights)
    BOT = -1
    TOP = m
    all_scores = sorted(set(V.values()))

    if (not constructive) and check_elim_1(m, V, p, allow_empty, True):
        return True

    # Case A: p in C1, p in W(C1) (so M1 = s1)
    for a1 in range(-1, p):
        for b1 in range(p + 1, m + 1):
            s1 = V[(a1, p, b1)]
            for a2 in range(-1, p):
                for b2 in range(p + 1, m + 1):
                    s2 = V[(a2, p, b2)]
                    states = {(BOT, BOT, 0, BOT, BOT, 0, 0)}
                    for i in range(m):
                        ns = set()
                        for x1, y1, by1, x2, y2, e2, ff in states:
                            if i == p:
                                if y1 != a1 or y2 != a2:
                                    continue
                                if y1 != BOT:
                                    sc = V[(x1, y1, p)]
                                    if (by1 == 1 and sc != s1) or (by1 == 0 and sc >= s1):
                                        continue
                                nff = ff
                                if y2 != BOT:
                                    sc = V[(x2, y2, p)]
                                    if constructive:
                                        if not final_ok(sc, s2, True, unique_final):
                                            continue
                                    else:
                                        if final_ok(sc, s2, False, unique_final):
                                            nff = 1
                                ns.add((y1, p, 1, y2, p, e2, nff))
                            else:
                                ok1 = (not (i < p and i > a1)) and (not (i > p and y1 == p and i != b1))
                                if ok1 and y1 != BOT and y1 != p:
                                    sc = V[(x1, y1, i)]
                                    if (by1 == 1 and sc != s1) or (by1 == 0 and sc >= s1):
                                        ok1 = False
                                if ok1:
                                    ns.add((y1, i, 0, x2, y2, e2, ff))
                                    okf = (not (i < p and i > a2)) and (not (i > p and y2 == p and i != b2))
                                    nff = ff
                                    if okf and y2 != BOT and y2 != p:
                                        sc = V[(x2, y2, i)]
                                        if constructive:
                                            if not final_ok(sc, s2, True, unique_final):
                                                okf = False
                                        else:
                                            if final_ok(sc, s2, False, unique_final):
                                                nff = 1
                                    if okf:
                                        ns.add((y1, i, 1, y2, i, e2, nff))
                                ok2 = (not (i < p and i > a2)) and (not (i > p and y2 == p and i != b2))
                                nff = ff
                                if ok2 and y2 != BOT and y2 != p:
                                    sc = V[(x2, y2, i)]
                                    if constructive:
                                        if not final_ok(sc, s2, True, unique_final):
                                            ok2 = False
                                    else:
                                        if final_ok(sc, s2, False, unique_final):
                                            nff = 1
                                if ok2:
                                    ns.add((x1, y1, by1, y2, i, 1, nff))
                        states = ns
                        if not states:
                            break
                    for x1, y1, by1, x2, y2, e2, ff in states:
                        if (not allow_empty) and e2 == 0:
                            continue
                        if y1 == p and b1 != TOP:
                            continue
                        if y1 != BOT and y1 != p:
                            sc = V[(x1, y1, TOP)]
                            if (by1 == 1 and sc != s1) or (by1 == 0 and sc >= s1):
                                continue
                        if y2 == p and b2 != TOP:
                            continue
                        nff = ff
                        if y2 != BOT and y2 != p:
                            sc = V[(x2, y2, TOP)]
                            if constructive:
                                if not final_ok(sc, s2, True, unique_final):
                                    continue
                            else:
                                if final_ok(sc, s2, False, unique_final):
                                    nff = 1
                        if constructive or nff == 1:
                            return True

    # Case B: p in C2, C1 nonempty
    for M1 in all_scores:
        for a2 in range(-1, p):
            for b2 in range(p + 1, m + 1):
                s2 = V[(a2, p, b2)]
                states = {(BOT, BOT, 0, 0, BOT, BOT, 0)}
                for i in range(m):
                    ns = set()
                    for x1, y1, by1, f1, x2, y2, ff in states:
                        if i == p:
                            if y2 != a2:
                                continue
                            nff = ff
                            if y2 != BOT:
                                sc = V[(x2, y2, p)]
                                if constructive:
                                    if not final_ok(sc, s2, True, unique_final):
                                        continue
                                else:
                                    if final_ok(sc, s2, False, unique_final):
                                        nff = 1
                            ns.add((x1, y1, by1, f1, y2, p, nff))
                        else:
                            ok1 = True
                            if y1 != BOT:
                                sc = V[(x1, y1, i)]
                                if (by1 == 1 and sc != M1) or (by1 == 0 and sc >= M1):
                                    ok1 = False
                            if ok1:
                                ns.add((y1, i, 0, f1, x2, y2, ff))
                                okf = (not (i < p and i > a2)) and (not (i > p and y2 == p and i != b2))
                                nff = ff
                                if okf and y2 != BOT and y2 != p:
                                    sc = V[(x2, y2, i)]
                                    if constructive:
                                        if not final_ok(sc, s2, True, unique_final):
                                            okf = False
                                    else:
                                        if final_ok(sc, s2, False, unique_final):
                                            nff = 1
                                if okf:
                                    ns.add((y1, i, 1, 1, y2, i, nff))
                            ok2 = (not (i < p and i > a2)) and (not (i > p and y2 == p and i != b2))
                            nff = ff
                            if ok2 and y2 != BOT and y2 != p:
                                sc = V[(x2, y2, i)]
                                if constructive:
                                    if not final_ok(sc, s2, True, unique_final):
                                        ok2 = False
                                else:
                                    if final_ok(sc, s2, False, unique_final):
                                        nff = 1
                            if ok2:
                                ns.add((x1, y1, by1, f1, y2, i, nff))
                    states = ns
                    if not states:
                        break
                for x1, y1, by1, f1, x2, y2, ff in states:
                    if f1 == 0:
                        continue
                    if y1 != BOT:
                        sc = V[(x1, y1, TOP)]
                        if (by1 == 1 and sc != M1) or (by1 == 0 and sc >= M1):
                            continue
                    if y2 == p and b2 != TOP:
                        continue
                    nff = ff
                    if y2 != BOT and y2 != p:
                        sc = V[(x2, y2, TOP)]
                        if constructive:
                            if not final_ok(sc, s2, True, unique_final):
                                continue
                        else:
                            if final_ok(sc, s2, False, unique_final):
                                nff = 1
                    if constructive or nff == 1:
                        return True
    return False


def dp_rpc_tp(m, votes, weights, p, constructive, allow_empty, unique_final=True):
    if m == 1 and not allow_empty:
        return False
    if allow_empty and degenerate_empty_ok(m, votes, weights, p, "RPC", "TP", constructive, unique_final):
        return True
    V = precompute_V(m, votes, weights)
    BOT = -1
    TOP = m
    all_scores = sorted(set(V.values()))

    if (not constructive) and check_elim_1(m, V, p, allow_empty, True):
        return True

    # WLOG p in C1, p in W(C1) (M1 = s1), C2 nonempty (f2 = 1)
    for a1 in range(-1, p):
        for b1 in range(p + 1, m + 1):
            s1 = V[(a1, p, b1)]
            for M2 in all_scores:
                for af in range(-1, p):
                    for bf in range(p + 1, m + 1):
                        sf = V[(af, p, bf)]
                        states = {(BOT, BOT, 0, BOT, BOT, 0, 0, BOT, BOT, 0)}
                        for i in range(m):
                            ns = set()
                            for x1, y1, by1, x2, y2, by2, f2, xf, yf, ff in states:
                                if i == p:
                                    if y1 != a1 or yf != af:
                                        continue
                                    if y1 != BOT:
                                        sc = V[(x1, y1, p)]
                                        if (by1 == 1 and sc != s1) or (by1 == 0 and sc >= s1):
                                            continue
                                    nff = ff
                                    if yf != BOT:
                                        sc = V[(xf, yf, p)]
                                        if constructive:
                                            if not final_ok(sc, sf, True, unique_final):
                                                continue
                                        else:
                                            if final_ok(sc, sf, False, unique_final):
                                                nff = 1
                                    ns.add((y1, p, 1, x2, y2, by2, f2, yf, p, nff))
                                else:
                                    ok1 = (not (i < p and i > a1)) and (not (i > p and y1 == p and i != b1))
                                    if ok1 and y1 != BOT and y1 != p:
                                        sc = V[(x1, y1, i)]
                                        if (by1 == 1 and sc != s1) or (by1 == 0 and sc >= s1):
                                            ok1 = False
                                    if ok1:
                                        ns.add((y1, i, 0, x2, y2, by2, f2, xf, yf, ff))
                                        okf = (not (i < p and i > af)) and (not (i > p and yf == p and i != bf))
                                        nff = ff
                                        if okf and yf != BOT and yf != p:
                                            sc = V[(xf, yf, i)]
                                            if constructive:
                                                if not final_ok(sc, sf, True, unique_final):
                                                    okf = False
                                            else:
                                                if final_ok(sc, sf, False, unique_final):
                                                    nff = 1
                                        if okf:
                                            ns.add((y1, i, 1, x2, y2, by2, f2, yf, i, nff))
                                    ok2 = True
                                    if y2 != BOT:
                                        sc = V[(x2, y2, i)]
                                        if (by2 == 1 and sc != M2) or (by2 == 0 and sc >= M2):
                                            ok2 = False
                                    if ok2:
                                        ns.add((x1, y1, by1, y2, i, 0, f2, xf, yf, ff))
                                        okf = (not (i < p and i > af)) and (not (i > p and yf == p and i != bf))
                                        nff = ff
                                        if okf and yf != BOT and yf != p:
                                            sc = V[(xf, yf, i)]
                                            if constructive:
                                                if not final_ok(sc, sf, True, unique_final):
                                                    okf = False
                                            else:
                                                if final_ok(sc, sf, False, unique_final):
                                                    nff = 1
                                        if okf:
                                            ns.add((x1, y1, by1, y2, i, 1, 1, yf, i, nff))
                            states = ns
                            if not states:
                                break
                        for x1, y1, by1, x2, y2, by2, f2, xf, yf, ff in states:
                            if f2 == 0:
                                continue
                            if y1 == p and b1 != TOP:
                                continue
                            if y1 != BOT and y1 != p:
                                sc = V[(x1, y1, TOP)]
                                if (by1 == 1 and sc != s1) or (by1 == 0 and sc >= s1):
                                    continue
                            if y2 != BOT:
                                sc = V[(x2, y2, TOP)]
                                if (by2 == 1 and sc != M2) or (by2 == 0 and sc >= M2):
                                    continue
                            if yf == p and bf != TOP:
                                continue
                            nff = ff
                            if yf != BOT and yf != p:
                                sc = V[(xf, yf, TOP)]
                                if constructive:
                                    if not final_ok(sc, sf, True, unique_final):
                                        continue
                                else:
                                    if final_ok(sc, sf, False, unique_final):
                                        nff = 1
                            if constructive or nff == 1:
                                return True
    return False


def run_dp(m, votes, weights, p, kind, model, constructive, allow_empty, unique_final=True):
    if kind == "PC" and model == "TE":
        return dp_pc_te(m, votes, weights, p, constructive, allow_empty, unique_final)
    if kind == "RPC" and model == "TE":
        return dp_rpc_te(m, votes, weights, p, constructive, allow_empty, unique_final)
    if kind == "PC" and model == "TP":
        return dp_pc_tp(m, votes, weights, p, constructive, allow_empty, unique_final)
    return dp_rpc_tp(m, votes, weights, p, constructive, allow_empty, unique_final)


def main():
    nodes, imports = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes) + " imports=" + str(imports))

    # 1. Single-peaked order counts and Lemma 1 exhaustive check
    expected_counts = [1, 2, 4, 8, 16]
    sp_cache = {}
    for m in range(1, 6):
        orders = gen_sp_orders(m)
        assert len(orders) == expected_counts[m - 1]
        assert len(set(orders)) == expected_counts[m - 1]
        for o in orders:
            assert is_single_peaked(m, o)
        sp_cache[m] = orders

    lemma_checks = 0
    for m in (3, 4, 5):
        subs = all_subsets(m)
        for o in sp_cache[m]:
            pos = [0] * m
            for idx in range(m):
                pos[o[idx]] = idx
            for s in subs:
                if not s:
                    continue
                top_s = s[0]
                for c in s:
                    if pos[c] < pos[top_s]:
                        top_s = c
                for idx in range(len(s)):
                    c = s[idx]
                    a = s[idx - 1] if idx > 0 else -1
                    b = s[idx + 1] if idx + 1 < len(s) else m
                    lhs = (c == top_s)
                    rhs = (a == -1 or pos[c] < pos[a]) and (b == m or pos[c] < pos[b])
                    assert lhs == rhs
                    lemma_checks = lemma_checks + 1
    print("LEMMA1_OK checks=" + str(lemma_checks))

    all_modes = [
        ("PC", "TE", True),
        ("PC", "TP", True),
        ("RPC", "TE", True),
        ("RPC", "TP", True),
        ("PC", "TE", False),
        ("PC", "TP", False),
        ("RPC", "TE", False),
        ("RPC", "TP", False),
    ]

    # 2. Concrete witnesses & edge cases
    # Original screening witness (m=4, n=5): global winner 0, partition ({0,1},{2,3}) yields 1
    w_screen = (
        4,
        [(0, 1, 2, 3), (0, 1, 2, 3), (1, 2, 3, 0), (2, 1, 3, 0), (3, 2, 1, 0)],
        [1, 1, 1, 1, 1],
    )
    assert plur_winners_weighted([0, 1, 2, 3], w_screen[1], w_screen[2]) == [0]
    assert plur_winners_weighted([0, 1], w_screen[1], w_screen[2]) == [1]
    assert plur_winners_weighted([2, 3], w_screen[1], w_screen[2]) == [2]
    assert plur_winners_weighted([1, 2], w_screen[1], w_screen[2]) == [1]
    assert run_dp(w_screen[0], w_screen[1], w_screen[2], 1, "RPC", "TE", True, False) is True
    assert run_dp(w_screen[0], w_screen[1], w_screen[2], 0, "RPC", "TE", False, False) is True

    edge_profiles = [
        # m=1
        (1, [(0,)], [1], 0),
        # m=1, n=0
        (1, [], [], 0),
        # m=2, tie
        (2, [(0, 1), (1, 0)], [1, 1], 0),
        # m=3, n=0
        (3, [], [], 1),
        # screening witness for every p
        (w_screen[0], w_screen[1], w_screen[2], 0),
        (w_screen[0], w_screen[1], w_screen[2], 1),
        (w_screen[0], w_screen[1], w_screen[2], 2),
        (w_screen[0], w_screen[1], w_screen[2], 3),
        # binary-scale weights
        (4, [(0, 1, 2, 3), (1, 2, 3, 0), (2, 1, 3, 0), (3, 2, 1, 0)],
         [1000000001, 500000000, 500000000, 500000001], 1),
        (5, [(0, 1, 2, 3, 4), (2, 1, 3, 4, 0), (3, 2, 4, 1, 0), (4, 3, 2, 1, 0), (1, 2, 3, 0, 4)],
         [1000000000, 700000000, 400000000, 700000000, 200000000], 2),
    ]
    edge_checks = 0
    for m, votes, weights, p in edge_profiles:
        for v in votes:
            assert is_single_peaked(m, v)
        for kind, model, cons in all_modes:
            for ae in (True, False):
                b = bf_control(m, votes, weights, p, kind, model, cons, ae, True)
                d = run_dp(m, votes, weights, p, kind, model, cons, ae, True)
                assert b == d, ("edge mismatch", m, p, kind, model, cons, ae, b, d)
                edge_checks = edge_checks + 1
    print("EDGE_AND_WEIGHTED_OK checks=" + str(edge_checks))

    # 3. Deterministic pseudo-random checks on m=3,4,5 (all 8 problems x both allow_empty)
    rng = LCG(20261228)
    rand_checks = 0
    te_tp_diff = 0
    ae_diff = 0
    non_trivial_yes = 0
    for trial in range(40):
        m = [3, 4, 5][rng.randrange(3)]
        n = rng.randint(1, 9)
        votes = [rng.choice(sp_cache[m]) for _ in range(n)]
        weights = [1] * n
        if trial >= 30:
            weights = [rng.randint(1, 5) for _ in range(n)]
        p = rng.randrange(m)
        wf_all = plur_winners_weighted(list(range(m)), votes, weights)
        for kind in ("PC", "RPC"):
            for cons in (True, False):
                for ae in (True, False):
                    d_te = run_dp(m, votes, weights, p, kind, "TE", cons, ae, True)
                    b_te = bf_control(m, votes, weights, p, kind, "TE", cons, ae, True)
                    assert d_te == b_te, ("rand TE mismatch", trial, m, p, kind, cons, ae)
                    d_tp = run_dp(m, votes, weights, p, kind, "TP", cons, ae, True)
                    b_tp = bf_control(m, votes, weights, p, kind, "TP", cons, ae, True)
                    assert d_tp == b_tp, ("rand TP mismatch", trial, m, p, kind, cons, ae)
                    rand_checks = rand_checks + 2
                    if d_te != d_tp:
                        te_tp_diff = te_tp_diff + 1
                    if ae and cons and wf_all != [p] and (d_te or d_tp):
                        non_trivial_yes = non_trivial_yes + 1
                    if ae and cons and wf_all == [p]:
                        d_te_ne = run_dp(m, votes, weights, p, kind, "TE", cons, False, True)
                        if not d_te_ne:
                            ae_diff = ae_diff + 1

    # Explicit non-degenerate m=3 allow_empty separator on CCRPC-TE
    v_aesep = [(0, 1, 2), (0, 1, 2), (1, 0, 2), (2, 1, 0)]
    w_aesep = [1, 1, 1, 1]
    assert bf_control(3, v_aesep, w_aesep, 0, "RPC", "TE", True, True, True) is True
    assert run_dp(3, v_aesep, w_aesep, 0, "RPC", "TE", True, True, True) is True
    assert bf_control(3, v_aesep, w_aesep, 0, "RPC", "TE", True, False, True) is False
    assert run_dp(3, v_aesep, w_aesep, 0, "RPC", "TE", True, False, True) is False
    ae_diff = ae_diff + 1

    # Explicit checks passed
    assert te_tp_diff > 0, "expected TE vs TP separation"
    assert ae_diff > 0, "expected allow_empty separation"
    assert non_trivial_yes > 0, "expected non-trivial constructive control YES"
    print(
        "RANDOM_M345_ALL8_OK checks=" + str(rand_checks)
        + " te_tp_diff=" + str(te_tp_diff)
        + " ae_diff=" + str(ae_diff)
        + " nontrivial_cc_yes=" + str(non_trivial_yes)
    )

    # 4. m=6 checks on the 6 O(m^10) problems (PC-TE, RPC-TE, PC-TP, constructive & destructive)
    sp6 = gen_sp_orders(6)
    assert len(sp6) == 32
    m6_checks = 0
    m6_modes = [
        ("PC", "TE", True),
        ("RPC", "TE", True),
        ("PC", "TP", True),
        ("PC", "TE", False),
        ("RPC", "TE", False),
        ("PC", "TP", False),
    ]
    for trial in range(10):
        n = rng.randint(2, 8)
        votes = [rng.choice(sp6) for _ in range(n)]
        weights = [1] * n
        p = rng.randrange(6)
        for kind, model, cons in m6_modes:
            for ae in (True, False):
                b = bf_control(6, votes, weights, p, kind, model, cons, ae, True)
                d = run_dp(6, votes, weights, p, kind, model, cons, ae, True)
                assert b == d, ("m6 mismatch", trial, p, kind, model, cons, ae)
                m6_checks = m6_checks + 1
    print("RANDOM_M6_6MODES_OK checks=" + str(m6_checks))

    # 5. Co-winner (non-unique-winner) remark checks on all 8 problems
    cowin_checks = 0
    for trial in range(30):
        m = [3, 4][rng.randrange(2)]
        n = rng.randint(1, 7)
        votes = [rng.choice(sp_cache[m]) for _ in range(n)]
        weights = [1] * n
        p = rng.randrange(m)
        for kind, model, cons in all_modes:
            for ae in (True, False):
                b = bf_control(m, votes, weights, p, kind, model, cons, ae, False)
                d = run_dp(m, votes, weights, p, kind, model, cons, ae, False)
                assert b == d, ("cowin mismatch", trial, m, p, kind, model, cons, ae)
                cowin_checks = cowin_checks + 1
    # Explicit W(W(C)) != W(C) witness (m=3, n=7) for TP degenerate partitions
    v_wwc = [(2, 1, 0), (1, 0, 2), (1, 2, 0), (0, 1, 2), (2, 1, 0), (1, 0, 2), (2, 1, 0)]
    w_wwc = [1, 1, 1, 1, 1, 1, 1]
    assert plur_winners_weighted([0, 1, 2], v_wwc, w_wwc) == [1, 2]
    assert plur_winners_weighted([1, 2], v_wwc, w_wwc) == [1]
    for kind, model, cons in all_modes:
        for uf in (True, False):
            for ae in (True, False):
                for pp in (0, 1, 2):
                    b = bf_control(3, v_wwc, w_wwc, pp, kind, model, cons, ae, uf)
                    d = run_dp(3, v_wwc, w_wwc, pp, kind, model, cons, ae, uf)
                    assert b == d, ("wwc mismatch", pp, kind, model, cons, ae, uf, b, d)
                    cowin_checks = cowin_checks + 1
    # Also check explicit global tie in co-winner allow_empty=True
    v_tie = [(0, 1, 2), (2, 1, 0)]
    w_tie = [1, 1]
    for kind, model, cons in all_modes:
        b = bf_control(3, v_tie, w_tie, 0, kind, model, cons, True, False)
        d = run_dp(3, v_tie, w_tie, 0, kind, model, cons, True, False)
        assert b == d, ("cowin tie mismatch", kind, model, cons, b, d)
        cowin_checks = cowin_checks + 1
    print("COWINNER_ALL8_OK checks=" + str(cowin_checks))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
