"""Independent exact-arithmetic verifier for targets/phcom-gt23-well-covered-sandwich.

Written strictly from TARGET.md, PROOF.md, and /tmp/phcom.pdf ([*GT23] p. 15, [L1] pp. 2-3)
without reading the author's verify.py. Uses exact integer arithmetic only (no float, no ast.Div).
"""

import ast
import itertools
import random


def check_no_float_or_div(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    banned = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned:
            raise AssertionError(f"Forbidden {banned} constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == banned:
            raise AssertionError(f"Forbidden {banned} reference at line {node.lineno}")


def mis_sizes(n, adj, subset_mask=None):
    """Exact set of sizes of ALL maximal independent sets of G[subset_mask] via Bron-Kerbosch on complement."""
    if subset_mask is None:
        subset_mask = (1 << n) - 1
    sizes = set()
    sets = []

    def bt(chosen, cand, excl):
        if cand == 0 and excl == 0:
            sizes.add(chosen.bit_count())
            sets.append(chosen)
            return
        # Iterate over vertices in cand (no pivot pruning needed or standard pivot)
        # Pivot u in cand | excl minimizing cand & ~adj[u] (no, maximizing cand & adj[u])
        p_pool = cand | excl
        # Pick pivot with max |cand & adj[u]| -> actually vertices NOT adjacent to pivot are branched on
        # To enumerate ALL MIS, standard Bron-Kerbosch pivot is exact (every MIS contains u or a neighbor of u!).
        # Since adj is adjacency in G, an MIS in G is a maximal clique in complement(G)!
        # Let's just use direct MIS Bron-Kerbosch: pick pivot u in cand | excl; any MIS must intersect N[u] = {u} | adj[u]!
        best_u = -1
        best_cnt = n + 1
        tmp_p = p_pool
        while tmp_p:
            lsb = tmp_p & -tmp_p
            u = lsb.bit_length() - 1
            tmp_p ^= lsb
            cnt = ((adj[u] | lsb) & cand).bit_count()
            if cnt < best_cnt:
                best_cnt = cnt
                best_u = u
        branch = (adj[best_u] | (1 << best_u)) & cand
        while branch:
            lsb = branch & -branch
            v = lsb.bit_length() - 1
            branch ^= lsb
            nbr_v = adj[v] | lsb
            bt(chosen | lsb, cand & ~nbr_v, excl & ~nbr_v)
            cand ^= lsb
            excl |= lsb

    bt(0, subset_mask, 0)
    return sizes, sets


def verify_lemma1_all_16():
    # Vertices: 0:x, 1:xb, 2:a, 3:u, 4:v, 5:p, 6:q
    X, XB, A, U, V, P, Q = range(7)
    mand = [(X, A), (XB, A), (U, V), (P, U), (Q, X), (Q, XB), (Q, V), (P, Q)]
    opt = [(X, U), (X, V), (XB, U), (XB, V)]
    S1 = {(X, V), (XB, U)}
    S0 = {(X, U), (XB, V)}

    R_mask = (1 << X) | (1 << XB) | (1 << A) | (1 << U) | (1 << V)
    good_cnt = 0
    bad_cnt = 0
    fam_counts = [0, 0, 0]

    for bits in range(1 << 4):
        S = {opt[i] for i in range(4) if (bits >> i) & 1}
        adj = [0] * 7
        for a, b in mand + list(S):
            adj[a] |= 1 << b
            adj[b] |= 1 << a
        sz_R, sets_R = mis_sizes(7, adj, R_mask)
        sz_Rx, _ = mis_sizes(7, adj, R_mask ^ (1 << X))
        sz_Rxb, _ = mis_sizes(7, adj, R_mask ^ (1 << XB))
        if S == S1 or S == S0:
            good_cnt += 1
            assert sz_R == {2} and sz_Rx == {2} and sz_Rxb == {2}
            np_mask = adj[P] | (1 << P)
            nq_mask = adj[Q] | (1 << Q)
            sz_np, _ = mis_sizes(7, adj, ((1 << 7) - 1) & ~np_mask)
            sz_nq, _ = mis_sizes(7, adj, ((1 << 7) - 1) & ~nq_mask)
            assert sz_np == {2} and sz_nq == {2}
            # Unique MIS in R hitting both N(p) and N(q)
            hits = [st for st in sets_R if (st & adj[P]) and (st & adj[Q])]
            exp = ((1 << X) | (1 << U)) if S == S1 else ((1 << XB) | (1 << U))
            assert hits == [exp]
            assert len(sets_R) == 5
        else:
            bad_cnt += 1
            has_23 = {2, 3} <= sz_R
            has_12_x = {1, 2} <= sz_Rx
            has_12_xb = {1, 2} <= sz_Rxb
            assert has_23 or has_12_x or has_12_xb, f"Bad S={S} escaped Lemma 1(2)!"
            if (X, U) in S and (X, V) in S and not ((XB, U) in S and (XB, V) in S):
                fam_counts[1] += 1
                assert has_12_xb
            elif (XB, U) in S and (XB, V) in S:
                fam_counts[2] += 1
                assert has_12_x
            else:
                fam_counts[0] += 1
                assert has_23

    assert good_cnt == 2 and bad_cnt == 14 and fam_counts == [7, 3, 4]
    print("Lemma 1 PASS: all 16/16 subsets verified (2 good, 14 bad = 7 + 3 + 4)")


def eval_exists_forall_3cnf_false(m, n, clauses):
    """Return True iff exists x in {0,1}^m forall y in {0,1}^n, psi(x, y) == 0."""
    for x in itertools.product((0, 1), repeat=m):
        ok_x = True
        for y in itertools.product((0, 1), repeat=n):
            # Check if all clauses satisfied
            sat_all = True
            for cl in clauses:
                sat_cl = False
                for kind, idx, neg in cl:
                    bit = x[idx] if kind == "x" else y[idx]
                    val = (1 - bit) if neg else bit
                    if val == 1:
                        sat_cl = True
                        break
                if not sat_cl:
                    sat_all = False
                    break
            if sat_all:
                ok_x = False
                break
        if ok_x:
            return True
    return False


def preprocess(m, n, clauses):
    # Step 1: discard tautologies, deduplicate literals
    step1 = []
    for cl in clauses:
        seen = {}
        taut = False
        for kind, idx, neg in cl:
            key = (kind, idx)
            if key in seen:
                if seen[key] != neg:
                    taut = True
                    break
            else:
                seen[key] = neg
        if taut:
            continue
        step1.append([(k, i, ng) for (k, i), ng in sorted(seen.items())])
    # Single pass pure-literal elimination on x
    fixed_x = {}
    for i in range(m):
        has_pos = any(k == "x" and idx == i and not neg for cl in step1 for k, idx, neg in cl)
        has_neg = any(k == "x" and idx == i and neg for cl in step1 for k, idx, neg in cl)
        if not has_pos and not has_neg:
            fixed_x[i] = "drop"
        elif has_pos and not has_neg:
            fixed_x[i] = "pos"  # fix x_i = 0 -> drop positive lit
        elif has_neg and not has_pos:
            fixed_x[i] = "neg"  # fix x_i = 1 -> drop negative lit
    step2 = []
    for cl in step1:
        ncl = []
        for k, i, neg in cl:
            if k == "x" and i in fixed_x:
                continue
            ncl.append((k, i, neg))
        if not ncl:
            return "YES", None
        step2.append(ncl)
    if not step2:
        return "NO", None
    # Relabel surviving x and y
    surv_x = sorted({i for cl in step2 for k, i, _ in cl if k == "x"})
    surv_y = sorted({i for cl in step2 for k, i, _ in cl if k == "y"})
    xmap = {old: new for new, old in enumerate(surv_x)}
    ymap = {old: new for new, old in enumerate(surv_y)}
    norm = [
        [(k, xmap[i] if k == "x" else ymap[i], neg) for k, i, neg in cl]
        for cl in step2
    ]
    return "NORM", (len(surv_x), len(surv_y), norm)


def build_sandwich(m, n, clauses):
    """Build (N, mand_adj, opt_edges) strictly from PROOF.md Step 2."""
    r = len(clauses)
    idx = 0
    H = []
    for _ in range(m):
        H.append({name: idx + off for off, name in enumerate(["x", "xb", "a", "u", "v", "p", "q"])})
        idx += 7
    Y = []
    for _ in range(n):
        Y.append((idx, idx + 1))
        idx += 2
    d1, d2, d3 = idx, idx + 1, idx + 2
    idx += 3
    C = [idx + ell for ell in range(r)]
    idx += r
    N = idx
    assert N == 7 * m + 2 * n + r + 3

    mand_adj = [0] * N
    def add_e(a, b):
        assert a != b
        mand_adj[a] |= 1 << b
        mand_adj[b] |= 1 << a

    opt_edges = []
    K = [d1]
    for h in H:
        for a, b in [
            ("x", "a"), ("xb", "a"), ("u", "v"), ("p", "u"),
            ("q", "x"), ("q", "xb"), ("q", "v"), ("p", "q"),
        ]:
            add_e(h[a], h[b])
        for a, b in [("x", "u"), ("x", "v"), ("xb", "u"), ("xb", "v")]:
            opt_edges.append((h[a], h[b]))
        K.extend([h["p"], h["q"]])
    for y0, y1 in Y:
        add_e(y0, y1)
    add_e(d1, d2)
    add_e(d2, d3)
    K.extend(C)
    # Clique K
    for i in range(len(K)):
        for j in range(i + 1, len(K)):
            add_e(K[i], K[j])
    # Clause-to-literal edges
    for ell, cl in enumerate(clauses):
        cv = C[ell]
        for k, i, neg in cl:
            if k == "x":
                lv = H[i]["xb"] if neg else H[i]["x"]
            else:
                lv = Y[i][1] if neg else Y[i][0]
            add_e(cv, lv)
    assert len(opt_edges) == 4 * m
    # Verify optional edges disjoint from mandatory edges
    for a, b in opt_edges:
        assert not ((mand_adj[a] >> b) & 1)
    return N, mand_adj, opt_edges


def verify_sandwich_exhaustive(name, m, n, clauses):
    exp = eval_exists_forall_3cnf_false(m, n, clauses)
    st, data = preprocess(m, n, clauses)
    if st == "YES":
        assert exp is True, f"{name}: preproc YES != {exp}"
        return
    if st == "NO":
        assert exp is False, f"{name}: preproc NO != {exp}"
        return
    sm, sn, norm = data
    assert sm <= 2, "Keep exhaustive 2^{4m} fast"
    N, mand_adj, opt_edges = build_sandwich(sm, sn, norm)
    assert 7 * len(opt_edges) <= 4 * N
    found_wc = False
    n_opt = len(opt_edges)
    # Check ALL 2^{4*sm} sandwich graphs AND ALL MIS of each!
    for bits in range(1 << n_opt):
        adj = list(mand_adj)
        for i in range(n_opt):
            if (bits >> i) & 1:
                a, b = opt_edges[i]
                adj[a] |= 1 << b
                adj[b] |= 1 << a
        szs, _ = mis_sizes(N, adj)
        if len(szs) == 1:
            assert szs == {2 * sm + sn + 2}
            found_wc = True
    assert found_wc == exp, f"{name}: sandwich={found_wc} != exp={exp}"


def test_suite():
    adv = [
        ("m0_n1_YES", 0, 1, [[("y", 0, False)], [("y", 0, True)]]),
        ("m0_n1_NO", 0, 1, [[("y", 0, False)]]),
        ("m1_n0_YES", 1, 0, [[("x", 0, False)], [("x", 0, True)]]),
        ("m1_n0_NO_pure_pos", 1, 0, [[("x", 0, False)]]),
        ("m1_n0_NO_pure_neg", 1, 0, [[("x", 0, True)]]),
        ("taut_only_NO", 1, 1, [[("x", 0, False), ("x", 0, True)]]),
        ("dup_lit_YES", 1, 0, [[("x", 0, False), ("x", 0, False)], [("x", 0, True)]]),
        # m=1, n=1: (x v y) & (~x v y) -> NO (y=1 satisfies for both x!)
        ("m1_n1_NO", 1, 1, [[("x", 0, False), ("y", 0, False)], [("x", 0, True), ("y", 0, False)]]),
        # m=1, n=1: (x v y) & (x v ~y) -> YES (x=0 forces y & ~y!)
        ("m1_n1_YES", 1, 1, [[("x", 0, False), ("y", 0, False)], [("x", 0, False), ("y", 0, True)]]),
        # m=1, n=2: YES with non-pure x (x=1 kills (x->y0)&(x->y1)&(~x v ...) )
        ("m1_n2_YES", 1, 2, [
            [("x", 0, False), ("y", 0, False)],
            [("x", 0, False), ("y", 0, True)],
            [("x", 0, True), ("y", 1, False)],
        ]),
        # m=1, n=2: NO (non-pure x, y0=1 for x=0, y0=0 for x=1)
        ("m1_n2_NO", 1, 2, [
            [("x", 0, False), ("y", 0, False)],
            [("x", 0, True), ("y", 0, True)],
        ]),
        # m=2, n=1 (256 sandwich graphs!): non-pure x0, x1 -> YES
        ("m2_n1_YES", 2, 1, [
            [("x", 0, False), ("x", 1, False), ("y", 0, False)],
            [("x", 0, False), ("x", 1, False), ("y", 0, True)],
            [("x", 0, True), ("x", 1, True)],
        ]),
        # m=2, n=1 (256 sandwich graphs!): non-pure x0, x1 -> NO
        ("m2_n1_NO", 2, 1, [
            [("x", 0, False), ("x", 1, False)],
            [("x", 0, True), ("x", 1, True)],
            [("x", 0, False), ("x", 1, True), ("y", 0, False)],
            [("x", 0, True), ("x", 1, False), ("y", 0, True)],
        ]),
    ]
    for name, m, n, cls in adv:
        verify_sandwich_exhaustive(name, m, n, cls)

    # 25 random m=1, n=1..2 formulas + 3 random m=2, n=1 formulas (256 sandwich graphs each!)
    rng = random.Random(20060611)
    for idx in range(25):
        m = 1
        n = rng.randint(1, 2)
        r = rng.randint(2, 5)
        pool = [("x", 0)] + [("y", j) for j in range(n)]
        cls = []
        for _ in range(r):
            w = rng.randint(1, min(3, len(pool)))
            chosen = rng.sample(pool, w)
            cls.append([(k, i, bool(rng.randint(0, 1))) for k, i in chosen])
        verify_sandwich_exhaustive(f"rand_m1_{idx}", m, n, cls)

    for idx in range(3):
        m = 2
        n = 1
        r = rng.randint(3, 5)
        pool = [("x", 0), ("x", 1), ("y", 0)]
        cls = []
        for _ in range(r):
            w = rng.randint(2, 3)
            chosen = rng.sample(pool, w)
            cls.append([(k, i, bool(rng.randint(0, 1))) for k, i in chosen])
        verify_sandwich_exhaustive(f"rand_m2_{idx}", m, n, cls)

    print(f"Full 2^(4m) Sandwich x Full MIS PASS: {len(adv)} adv + 25 rand m=1 + 3 rand m=2 (256 graphs each)")


def main():
    check_no_float_or_div(__file__)
    verify_lemma1_all_16()
    test_suite()
    print("PASS")


if __name__ == "__main__":
    main()
