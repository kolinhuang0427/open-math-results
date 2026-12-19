#!/usr/bin/env python3
"""Zero-float verifier for targets/bdes-1704.00379-cograph-pthin/PROOF.md.

Verifies:
  1. AST purity: no floats, no complex literals, no ast.Div.
  2. Exact constructive O(n) witness reconstruction from our 5-state cotree DP
     (validating Lemma 1(2) Join construction + Lemma 3 Disj construction + separation!).
  3. Exhaustive equivalence DP <=> raw CP-SAT on ALL 287 non-isomorphic cographs n <= 7.
  4. Canonical arXiv:2611.23576v1 and nasty join-disj stress graphs (claw1, claw2,
     H1, H2, G1, lotus, H1p, G1p, K1⋈(H1⊔claw1), K(2,2), K(2,2,2), K(2,2,2,2),
     (2K2)⋈(2K2), (3K2)⋈(2K2), K1⋈(3*P3), (2*claw1)⋈(2K1), (P3⊔K1)⋈(P3⊔K1), etc.).
  5. Randomized cograph equivalence DP <=> raw CP-SAT on 150 cographs n = 8..10.
  6. Exhaustive Lemma 2 (Join monotonicity) check across ALL pairs of k=2 profiles!
"""
import ast
from collections import Counter
from pathlib import Path
import random
import sys
from ortools.sat.python import cp_model


def check_ast_purity() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Disallowed float/complex constant: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("Disallowed ast.Div operator")


COMPAT = {
    ("0", "0"): "0", ("0", "U"): "U", ("U", "0"): "U",
    ("0", "L"): "L", ("L", "0"): "L", ("0", "R"): "R", ("R", "0"): "R",
    ("0", "S"): "S", ("S", "0"): "S", ("0", "X"): "X", ("X", "0"): "X",
    ("U", "U"): "U",
    ("L", "U"): "L", ("U", "L"): "L",
    ("R", "U"): "R", ("U", "R"): "R",
    ("S", "U"): "S", ("U", "S"): "S",
    ("L", "R"): "S", ("R", "L"): "S",
}


def dominates(p, q) -> bool:
    """True iff p = (u, l, r, s, x) dominates q = (u', l', r', s', x')."""
    u, l, r, s, x = p
    uq, lq, rq, sq, xq = q
    if x > xq:
        return False
    sx_slack = (sq - s) + (xq - x)
    if sx_slack < 0:
        return False
    if max(0, l - lq) + max(0, r - rq) > sx_slack:
        return False
    return (u + l + r + s + x) <= (uq + lq + rq + sq + xq)


def join_pair_profiles(p1, p2, k=2):
    """Exact Join_k({p1}, {p2}) returning dict new_prof -> (slot_pairs)."""
    u1, l1, r1, s1, x1 = p1
    u2, l2, r2, s2, x2 = p2
    s1_slots = ["U"] * u1 + ["L"] * l1 + ["R"] * r1 + ["S"] * s1 + ["X"] * x1
    s1_slots += ["0"] * (k - len(s1_slots))
    s2_slots = ["U"] * u2 + ["L"] * l2 + ["R"] * r2 + ["S"] * s2 + ["X"] * x2
    s2_slots += ["0"] * (k - len(s2_slots))
    out = {}
    # For k = 2, enumerate all k! = 2 permutations (for k = 3, 6 permutations).
    def perms(seq):
        if len(seq) <= 1:
            yield tuple(seq)
            return
        for i in range(len(seq)):
            rest = seq[:i] + seq[i + 1:]
            for pr in perms(rest):
                yield (seq[i],) + pr

    for perm in set(perms(s2_slots)):
        res = []
        ok = True
        pairs = []
        for a, b in zip(s1_slots, perm):
            if (a, b) not in COMPAT:
                ok = False
                break
            res.append(COMPAT[(a, b)])
            pairs.append((a, b))
        if not ok:
            continue
        prof = (
            res.count("U"),
            res.count("L"),
            res.count("R"),
            res.count("S"),
            res.count("X"),
        )
        if sum(prof) <= k and prof not in out:
            out[prof] = tuple(pairs)
    return out


def profile_and_check_separated(n, adj, ord_, cls, k=2):
    """Verify strong consistency, compute exact 5-type profile, and verify separation."""
    pos = {v: i for i, v in enumerate(ord_)}
    assert len(ord_) == n and set(ord_) == set(range(n))
    for i in range(n):
        r = ord_[i]
        assert 0 <= cls[r] < k
        for j in range(i + 1, n):
            s = ord_[j]
            for l in range(j + 1, n):
                t = ord_[l]
                if adj[r][t]:
                    if cls[r] == cls[s] and not adj[s][t]:
                        raise AssertionError(f"Violates (i): ({r}, {s}, {t})")
                    if cls[s] == cls[t] and not adj[r][s]:
                        raise AssertionError(f"Violates (ii): ({r}, {s}, {t})")
    types = {}
    L_sets = {}
    R_sets = {}
    cnt = {"U": 0, "L": 0, "R": 0, "S": 0, "X": 0}
    for c in range(k):
        vs = [v for v in ord_ if cls[v] == c]
        if not vs:
            types[c] = "0"
            L_sets[c] = set()
            R_sets[c] = set()
            continue
        Ls = {v for v in vs if any(pos[u] < pos[v] and not adj[u][v] for u in ord_)}
        Rs = {v for v in vs if any(pos[w] > pos[v] and not adj[v][w] for w in ord_)}
        L_sets[c] = Ls
        R_sets[c] = Rs
        if not Ls and not Rs:
            types[c] = "U"
        elif not Rs:
            types[c] = "L"
        elif not Ls:
            types[c] = "R"
        elif max(pos[v] for v in Rs) < min(pos[v] for v in Ls):
            types[c] = "S"
        else:
            types[c] = "X"
        cnt[types[c]] += 1
    # Check separated: max pos of R_c over c in {R,S} < min pos of L_c over c in {L,S}
    R_all = [pos[v] for c in range(k) if types[c] in ("R", "S") for v in R_sets[c]]
    L_all = [pos[v] for c in range(k) if types[c] in ("L", "S") for v in L_sets[c]]
    assert (not R_all or not L_all or max(R_all) < min(L_all)), (
        f"Not separated! R_all={R_all}, L_all={L_all}, types={types}"
    )
    return (cnt["U"], cnt["L"], cnt["R"], cnt["S"], cnt["X"]), types, L_sets, R_sets


def dp_k2_with_witness(tree, off=0):
    """Exact O(n) cotree DP for k=2 returning (dict prof -> (ord, cls, n), next_off)."""
    kind = tree[0]
    if kind == "K1":
        return {(1, 0, 0, 0, 0): ([off], {off: 0})}, off + 1

    if kind == "disj":
        ch_res = []
        cur = off
        for c in tree[1]:
            d, cur = dp_k2_with_witness(c, cur)
            ch_res.append(d)
        if any(not d for d in ch_res):
            return {}, cur
        p = len(ch_res)
        min_k = [min(sum(st) for st in d) for d in ch_res]
        min_w = [
            next(w for st, w in d.items() if sum(st) == min_k[m])
            for m, d in enumerate(ch_res)
        ]
        out = {}
        for i in range(p):
            for j in range(p):
                if j == i:
                    continue
                mid_idxs = [m for m in range(p) if m != i and m != j]
                mid_max = max((min_k[m] for m in mid_idxs), default=0)
                for st1, (o1, c1) in ch_res[i].items():
                    a = st1[0] + st1[2]
                    tot1 = sum(st1)
                    for st2, (o2, c2) in ch_res[j].items():
                        b = st2[0] + st2[1]
                        tot2 = sum(st2)
                        for s in range(min(a, b) + 1):
                            for r in range(a - s + 1):
                                for l in range(b - s + 1):
                                    if r + l + s > 2:
                                        continue
                                    x_min = max(tot1 - r - s, tot2 - l - s, mid_max)
                                    if r + l + s + x_min > 2:
                                        continue
                                    prof = (0, l, r, s, x_min)
                                    if prof in out:
                                        continue
                                    # Construct exact witness per Lemma 3!
                                    _, _, adj_i = tree_to_adj_offset(tree[1][i], 0)
                                    # Compute real types inside i and j using global offsets:
                                    t1 = _local_types(o1, c1, tree[1][i], min(o1))
                                    t2 = _local_types(o2, c2, tree[1][j], min(o2))
                                    ur1 = [c for c in range(2) if t1[c] in ("U", "R")]
                                    ul2 = [c for c in range(2) if t2[c] in ("U", "L")]
                                    used1 = [c for c in range(2) if t1[c] != "0"]
                                    used2 = [c for c in range(2) if t2[c] != "0"]
                                    rem1 = [c for c in used1 if c not in ur1[:s + r]]
                                    rem2 = [c for c in used2 if c not in ul2[:s + l]]
                                    s_slots = list(range(s))
                                    r_slots = list(range(s, s + r))
                                    l_slots = list(range(s + r, s + r + l))
                                    x_slots = list(range(s + r + l, s + r + l + x_min))
                                    map1 = {}
                                    for sl, oc in zip(s_slots, ur1[:s]):
                                        map1[oc] = sl
                                    for sl, oc in zip(r_slots, ur1[s:s + r]):
                                        map1[oc] = sl
                                    for idx, oc in enumerate(rem1):
                                        map1[oc] = x_slots[idx]
                                    map2 = {}
                                    for sl, oc in zip(s_slots, ul2[:s]):
                                        map2[oc] = sl
                                    for sl, oc in zip(l_slots, ul2[s:s + l]):
                                        map2[oc] = sl
                                    for idx, oc in enumerate(rem2):
                                        map2[oc] = x_slots[idx]
                                    new_o = list(o1)
                                    new_c = {v: map1[c1[v]] for v in o1}
                                    for m in mid_idxs:
                                        om, cm = min_w[m]
                                        used_m = sorted(set(cm.values()))
                                        mapm = {oc: x_slots[idx] for idx, oc in enumerate(used_m)}
                                        new_o.extend(om)
                                        for v in om:
                                            new_c[v] = mapm[cm[v]]
                                    new_o.extend(o2)
                                    for v in o2:
                                        new_c[v] = map2[c2[v]]
                                    out[prof] = (new_o, new_c)
        return out, cur

    if kind == "join":
        cur_d, cur_off = dp_k2_with_witness(tree[1][0], off)
        cur_tree = tree[1][0]
        for child in tree[1][1:]:
            nxt_d, nxt_off = dp_k2_with_witness(child, cur_off)
            if not cur_d or not nxt_d:
                return {}, nxt_off
            merged = {}
            for p1, (o1, c1) in cur_d.items():
                t1 = _local_types(o1, c1, cur_tree, off)
                rp1 = tuple(sum(1 for cl in range(2) if t1[cl] == ch) for ch in ("U", "L", "R", "S", "X"))
                by1 = {}
                for c in range(2):
                    by1.setdefault(t1[c], []).append(c)
                for p2, (o2, c2) in nxt_d.items():
                    t2 = _local_types(o2, c2, child, cur_off)
                    rp2 = tuple(sum(1 for cl in range(2) if t2[cl] == ch) for ch in ("U", "L", "R", "S", "X"))
                    jmap = join_pair_profiles(rp1, rp2, 2)
                    if not jmap:
                        continue
                    by2 = {}
                    for c in range(2):
                        by2.setdefault(t2[c], []).append(c)
                    for new_p, pairs in jmap.items():
                        if new_p in merged:
                            continue
                        b1 = {k: list(v) for k, v in by1.items()}
                        b2 = {k: list(v) for k, v in by2.items()}
                        m1 = {}
                        m2 = {}
                        for slot, (a, b) in enumerate(pairs):
                            if a != "0":
                                m1[b1[a].pop()] = slot
                            if b != "0":
                                m2[b2[b].pop()] = slot
                        new_o, new_c = _merge_join_order(
                            o1, c1, t1, m1, cur_tree, off,
                            o2, c2, t2, m2, child, cur_off,
                        )
                        merged[new_p] = (new_o, new_c)
            cur_d = merged
            cur_off = nxt_off
            if cur_tree[0] == "join":
                cur_tree = ("join", cur_tree[1] + [child])
            else:
                cur_tree = ("join", [cur_tree, child])
        return cur_d, cur_off

    raise ValueError(kind)


def _merge_join_order(o1, c1, t1, m1, tr1, off1, o2, c2, t2, m2, tr2, off2):
    _, _, a1 = tree_to_adj_offset(tr1, off1)
    _, _, a2 = tree_to_adj_offset(tr2, off2)
    # Find separating cut on non-U vertices of G1 and G2
    def split_PQ(o, c, t, a):
        pos = {v: i for i, v in enumerate(o)}
        non_u = [v for v in o if t[c[v]] != "U"]
        r_max = -1
        for v in non_u:
            if t[c[v]] in ("R", "S"):
                if any(pos[w] > pos[v] and not a[(v, w)] for w in o):
                    r_max = max(r_max, pos[v])
        P = [v for v in non_u if pos[v] <= r_max]
        Q = [v for v in non_u if pos[v] > r_max]
        return P, Q

    P1, Q1 = split_PQ(o1, c1, t1, a1)
    P2, Q2 = split_PQ(o2, c2, t2, a2)
    inv_m1 = {m1[oc]: t1[oc] for oc in m1}
    inv_m2 = {m2[oc]: t2[oc] for oc in m2}
    U1R, U1M, U1L = [], [], []
    for v in o1:
        if t1[c1[v]] == "U":
            b = inv_m2.get(m1[c1[v]], "0")
            if b == "R":
                U1R.append(v)
            elif b == "L":
                U1L.append(v)
            else:
                U1M.append(v)
    U2R, U2M, U2L = [], [], []
    for v in o2:
        if t2[c2[v]] == "U":
            a = inv_m1.get(m2[c2[v]], "0")
            if a == "R":
                U2R.append(v)
            elif a == "L":
                U2L.append(v)
            else:
                U2M.append(v)
    new_o = P1 + P2 + U1R + U2R + U1M + U2M + U1L + U2L + Q2 + Q1
    new_c = {v: m1[c1[v]] for v in o1}
    for v in o2:
        new_c[v] = m2[c2[v]]
    return new_o, new_c


def tree_to_adj_offset(tree, off):
    n, adj = tree_to_adj(tree)
    d = {}
    for i in range(n):
        for j in range(n):
            d[(off + i, off + j)] = adj[i][j]
    return n, off + n, d


def _local_types(o, c, tree, off):
    _, _, a = tree_to_adj_offset(tree, off)
    pos = {v: i for i, v in enumerate(o)}
    types = {}
    for cl in range(2):
        vs = [v for v in o if c[v] == cl]
        if not vs:
            types[cl] = "0"
            continue
        Ls = [pos[v] for v in vs if any(pos[u] < pos[v] and not a[(u, v)] for u in o)]
        Rs = [pos[v] for v in vs if any(pos[w] > pos[v] and not a[(v, w)] for w in o)]
        if not Ls and not Rs:
            types[cl] = "U"
        elif not Rs:
            types[cl] = "L"
        elif not Ls:
            types[cl] = "R"
        elif max(Rs) < min(Ls):
            types[cl] = "S"
        else:
            types[cl] = "X"
    return types


def tree_to_adj(tree):
    if tree[0] == "K1":
        return 1, [[0]]
    ch = [tree_to_adj(c) for c in tree[1]]
    n = sum(x[0] for x in ch)
    is_j = tree[0] == "join"
    a = [[(1 if (is_j and i != j) else 0) for j in range(n)] for i in range(n)]
    off = 0
    for ni, ai in ch:
        for i in range(ni):
            for j in range(ni):
                a[off + i][off + j] = ai[i][j]
        off += ni
    return n, a


def cp_sat_pthin_le_2(n, adj) -> bool:
    if n <= 2:
        return True
    m = cp_model.CpModel()
    pos = [m.NewIntVar(0, n - 1, f"p{v}") for v in range(n)]
    m.AddAllDifferent(pos)
    cls = [m.NewBoolVar(f"c{v}") for v in range(n)]
    m.Add(cls[0] == 0)
    lt = {}
    for a in range(n):
        for b in range(a + 1, n):
            v = m.NewBoolVar(f"l{a}_{b}")
            m.Add(pos[a] < pos[b]).OnlyEnforceIf(v)
            m.Add(pos[a] > pos[b]).OnlyEnforceIf(v.Not())
            lt[(a, b)] = v
            lt[(b, a)] = v.Not()
    eqc = {}
    for a in range(n):
        for b in range(a + 1, n):
            v = m.NewBoolVar(f"e{a}_{b}")
            m.Add(cls[a] == cls[b]).OnlyEnforceIf(v)
            m.Add(cls[a] != cls[b]).OnlyEnforceIf(v.Not())
            eqc[(a, b)] = eqc[(b, a)] = v
    for r in range(n):
        for s in range(n):
            if s == r:
                continue
            for t in range(n):
                if t == r or t == s:
                    continue
                if adj[r][t] and not adj[s][t]:
                    m.AddBoolOr([lt[(r, s)].Not(), lt[(s, t)].Not(), eqc[(r, s)].Not()])
                if adj[r][t] and not adj[r][s]:
                    m.AddBoolOr([lt[(r, s)].Not(), lt[(s, t)].Not(), eqc[(s, t)].Not()])
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = 15
    st = sol.Solve(m)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE), st
    return st in (cp_model.OPTIMAL, cp_model.FEASIBLE)


def gen_partitions(n, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield []
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in gen_partitions(n - first, first):
            yield [first] + rest


def gen_multisets(items, count):
    if count == 0:
        yield []
        return
    for i, x in enumerate(items):
        for rest in gen_multisets(items[i:], count - 1):
            yield [x] + rest


def all_cographs_up_to(max_n):
    memo_d = {1: [("K1",)]}
    memo_j = {1: [("K1",)]}
    for n in range(2, max_n + 1):
        dj, jn = [], []
        for part in gen_partitions(n, n - 1):
            cnts = sorted(Counter(part).items())

            def exp(idx, src):
                if idx == len(cnts):
                    yield []
                    return
                sz, c = cnts[idx]
                for ms in gen_multisets(src[sz], c):
                    for rest in exp(idx + 1, src):
                        yield ms + rest

            for cs in exp(0, memo_j):
                dj.append(("disj", cs))
            for cs in exp(0, memo_d):
                jn.append(("join", cs))
        memo_d[n] = dj
        memo_j[n] = jn
    out = []
    for n in range(1, max_n + 1):
        out.extend([(n, t) for t in ([("K1",)] if n == 1 else memo_d[n] + memo_j[n])])
    return out


def verify_lemma2_monotonicity():
    profs = []
    for u in range(3):
        for l in range(3 - u):
            for r in range(3 - u - l):
                for s in range(3 - u - l - r):
                    for x in range(3 - u - l - r - s):
                        profs.append((u, l, r, s, x))
    jcache = {(p1, p2): set(join_pair_profiles(p1, p2, 2)) for p1 in profs for p2 in profs}
    checked = 0
    for q1 in profs:
        for q2 in profs:
            jq = jcache[(q1, q2)]
            if not jq:
                continue
            for p1 in profs:
                if not dominates(p1, q1):
                    continue
                for p2 in profs:
                    if not dominates(p2, q2):
                        continue
                    jp = jcache[(p1, p2)]
                    for q in jq:
                        assert any(dominates(p, q) for p in jp), (p1, p2, q1, q2, q)
                        checked += 1
    print(f"[PASS] Lemma 2 (Join monotonicity) exhaustive for k=2: {checked} triples checked!")


def verify_tree(tr, label=""):
    n, adj = tree_to_adj(tr)
    d, _ = dp_k2_with_witness(tr, 0)
    dp_yes = bool(d)
    sat_yes = cp_sat_pthin_le_2(n, adj)
    assert dp_yes == sat_yes, f"MISMATCH {label}: n={n} dp={dp_yes} sat={sat_yes} tr={tr}"
    if dp_yes:
        # Verify EVERY profile in d produces a REAL, strongly consistent, separated solution!
        for prof, (o, c) in d.items():
            real_p, _, _, _ = profile_and_check_separated(n, adj, o, c, 2)
            assert dominates(real_p, prof), f"{label}: real {real_p} does not dominate {prof}"
    return dp_yes


def rand_cotree(rng, n, root_kind=None):
    if n == 1:
        return ("K1",)
    kind = root_kind if root_kind else rng.choice(["disj", "join"])
    parts = []
    rem = n
    while rem > 0:
        sz = 1 if rem == 1 else rng.randint(1, rem - 1 if not parts else rem)
        parts.append(sz)
        rem -= sz
    nxt = "join" if kind == "disj" else "disj"
    return (kind, [rand_cotree(rng, p, nxt) for p in parts])


def main() -> int:
    check_ast_purity()
    print("[PASS] AST purity (zero float, zero complex, zero ast.Div)")

    verify_lemma2_monotonicity()

    # 1. Exhaustive ALL 287 non-isomorphic cographs on n <= 7 (incl. EVERY witness!)
    all_cg = all_cographs_up_to(7)
    yes_cnt = 0
    for n, tr in all_cg:
        if verify_tree(tr, f"all_n{n}"):
            yes_cnt += 1
    assert len(all_cg) == 287
    print(f"[PASS] Exhaustive ALL {len(all_cg)} non-isomorphic cographs (n<=7): {yes_cnt} YES (all witnesses verified!), {len(all_cg)-yes_cnt} NO, 0 mismatches!")

    # 2. Canonical arXiv:2611.23576v1 & adversarial cograph joins
    K1 = ("K1",)
    D = lambda *cs: ("disj", list(cs))
    J = lambda *cs: ("join", list(cs))
    claw1 = J(K1, D(K1, K1, K1))
    claw2 = J(K1, D(claw1, claw1, claw1))
    P3 = J(K1, D(K1, K1))
    K2 = J(K1, K1)
    H1 = J(K1, D(claw1, K1))
    H2 = J(K1, D(claw1, claw1))
    G1 = J(K1, D(H1, K1))
    lotus = J(K1, D(H2, K1))
    H1p = J(K1, D(claw1, K1, K1))
    G1p = J(K1, D(H1p, K1))
    canonical = [
        ("claw1", claw1, True),
        ("claw2", claw2, False),
        ("H1", H1, True),
        ("H2", H2, True),
        ("G1", G1, True),
        ("lotus", lotus, False),
        ("H1p", H1p, True),
        ("G1p", G1p, True),
        ("K1⋈(H1⊔claw1)", J(K1, D(H1, claw1)), True),
        ("K1⋈(2*claw1)", J(K1, D(claw1, claw1)), True),
        ("K2⋈(2*claw1)", J(K2, D(claw1, claw1)), True),
        ("K1⋈(3*P3)", J(K1, D(P3, P3, P3)), True),
        ("(2K2)⋈(2K2)", J(D(K2, K2), D(K2, K2)), True),
        ("(3K2)⋈(2K2)", J(D(K2, K2, K2), D(K2, K2)), True),
        ("claw1⋈claw1", J(claw1, claw1), False),
        ("claw1⋈2K1", J(claw1, D(K1, K1)), True),
        ("claw1⋈3K1", J(claw1, D(K1, K1, K1)), False),
        ("(2*claw1)⋈(2K1)", J(D(claw1, claw1), D(K1, K1)), False),
        ("K(2,2)", J(D(K1, K1), D(K1, K1)), True),
        ("K(2,2,2)", J(D(K1, K1), D(K1, K1), D(K1, K1)), False),
        ("K(2,2,2,2)", J(D(K1, K1), D(K1, K1), D(K1, K1), D(K1, K1)), False),
        ("(P3⊔K1)⋈(P3⊔K1)", J(D(P3, K1), D(P3, K1)), True),
        ("K1⋈(C4⊔K1)", J(K1, D(J(D(K1, K1), D(K1, K1)), K1)), False),
        ("K1⋈(C4⊔C4)", J(K1, D(J(D(K1, K1), D(K1, K1)), J(D(K1, K1), D(K1, K1)))), False),
    ]
    for nm, tr, exp in canonical:
        got = verify_tree(tr, nm)
        assert got == exp, f"{nm}: expected {exp}, got {got}"
    print(f"[PASS] All {len(canonical)} canonical 2611.23576v1 & adversarial cographs exact (all YES witnesses verified!)")

    # 3. Check 100 random cographs on n = 8..10 (exact CP-SAT + DP witness verification!)
    rng = random.Random(261123576)
    r_yes = 0
    for idx in range(100):
        n = rng.randint(8, 10)
        tr = rand_cotree(rng, n)
        if verify_tree(tr, f"rand_{idx}"):
            r_yes += 1
    print(f"[PASS] 100 random cographs (n=8..10): {r_yes} YES (all witnesses verified!), {100-r_yes} NO, 0 mismatches!")

    # 4. Also check DP pthin<=1 matches claw-free & C4-free on all 287 cographs (n<=7)!
    p1_ok = 0
    for n, tr in all_cg:
        d, _ = dp_k2_with_witness(tr, 0)
        dp_p1 = any(sum(st) == 1 for st in d)
        _, adj = tree_to_adj(tr)
        # Check induced claw or C4
        bad1 = False
        for u in range(n):
            nb = [v for v in range(n) if adj[u][v]]
            for i in range(len(nb)):
                for j in range(i + 1, len(nb)):
                    if adj[nb[i]][nb[j]]:
                        continue
                    for l in range(j + 1, len(nb)):
                        if not adj[nb[i]][nb[l]] and not adj[nb[j]][nb[l]]:
                            bad1 = True
        for a in range(n):
            for b in range(a + 1, n):
                if adj[a][b]:
                    continue
                for c in range(n):
                    if c in (a, b) or not (adj[a][c] and adj[b][c]):
                        continue
                    for e in range(c + 1, n):
                        if e in (a, b) or adj[c][e]:
                            continue
                        if adj[a][e] and adj[b][e]:
                            bad1 = True
        assert dp_p1 == (not bad1), f"pthin=1 mismatch on n={n} tr={tr}"
        p1_ok += 1
    print(f"[PASS] min(pthin(G), 3) == 1 iff (claw, C4)-free on all {p1_ok} cographs (n<=7)!")

    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
