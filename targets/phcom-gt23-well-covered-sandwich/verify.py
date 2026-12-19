"""Zero-float, zero-ast.Div standalone verifier for phcom [*GT23] WELL-COVERED GRAPH SANDWICH.

Exhaustively verifies:
1. Lemma 1 (7-vertex C_5 + p + q switch gadget): ALL 16 subsets S of E_H^opt,
   checking:
   - Good states S_1 = {(x,v),(xbar,u)} and S_0 = {(x,u),(xbar,v)}: both yield C_5,
     all 5 induced subgraphs (R, R-{x}, R-{xbar}, V-N[p], V-N[q]) have MIS == {2},
     and the UNIQUE max IS hitting both N(p) and N(q) is {x, u} (for S_1) and
     {xbar, u} (for S_0)!
   - All 14 bad subsets: exact partition into Family A (7: {2,3} in R),
     Family B (3: {1,2} in R-{xbar}), Family C (4: {1,2} in R-{x}).
2. Theorem 1 end-to-end (exact reduction from exists x forall y ~psi(x, y), incl.
   one-pass preprocessing with tautologies, duplicates, pure literals, empty
   clauses, r=0, m=0, n=0):
   - Full brute-force enumeration of ALL 2^{4m} sandwich graphs F <= G <= F' AND
     ALL maximal independent sets of each G on small formulas (m in {0,1,2}, n in {0,1,2})!
   - Confirms: (exists G well-covered with F <= G <= F') <=> (exists x forall y ~psi(x,y)),
     AND in every YES instance confirms every well-covered completion has alpha = 2m + n + 2,
     AND in every NO instance confirms EVERY one of the 2^{4m} sandwich graphs fails
     well-coveredness!
   - Also tests a random batch of m=1,2 formulas (100% exhaustive over all 2^{4m} sandwich graphs)!
"""

import itertools
import random


def make_adj(nv: int, edges: list[tuple[int, int]] | set[tuple[int, int]]) -> list[int]:
    adj = [0] * nv
    for u, v in edges:
        assert u != v
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def mis_sizes_mask(adj: list[int], mask: int, want_sets: bool = False):
    """Exact enumeration of ALL maximal independent sets of G[mask] via Bron-Kerbosch-style branching."""
    sizes: set[int] = set()
    sets: list[int] = []

    def bt(chosen: int, avail: int, excl: int) -> None:
        if avail == 0:
            if excl == 0:
                sizes.add(chosen.bit_count())
                if want_sets:
                    sets.append(chosen)
            return
        # Pivot from avail | excl to stay blazing fast (exact!)
        # Actually plain branching on any v in avail (no pivot needed for small n, but pivot is 100% exact
        # and handles nv <= 30 effortlessly!):
        # Wait: standard MIS pivot picks u in avail | excl, branches only on v in avail \ N[u]?
        # Wait: careful! u in excl with no neighbors in avail? If u in excl has no nbr in avail,
        # then NO subset of avail hits u, so `excl` stays nonempty -> prune!
        # Otherwise pick u in avail | excl maximizing |avail & N(u)|; any MIS must pick either u (if in avail)
        # or some neighbor of u in avail!
        pool = avail | excl
        best_u = -1
        best_cnt = -1
        tmp = pool
        while tmp:
            lsb = tmp & -tmp
            u = lsb.bit_length() - 1
            c = (avail & adj[u]).bit_count()
            if c == 0 and ((excl >> u) & 1):
                return  # u in excl cannot ever be dominated!
            if c > best_cnt:
                best_cnt = c
                best_u = u
            tmp ^= lsb
        # Branch candidates: avail & ~adj[best_u] (Wait: if best_u is in avail, include best_u; if in excl, exclude best_u).
        # Specifically: every maximal IS extending `chosen` must include some vertex in avail & ({best_u} | adj[best_u]).
        cands = avail & ((1 << best_u) | adj[best_u])
        while cands:
            lsb = cands & -cands
            v = lsb.bit_length() - 1
            nb = adj[v]
            bt(chosen | lsb, avail & ~(lsb | nb), excl & ~nb)
            avail ^= lsb
            excl |= lsb
            cands ^= lsb

    bt(0, mask, 0)
    return (sizes, sets) if want_sets else sizes


def is_well_covered(nv: int, adj: list[int]) -> tuple[bool, set[int]]:
    sizes = mis_sizes_mask(adj, (1 << nv) - 1)
    return (len(sizes) == 1), sizes


def verify_lemma1_gadget() -> None:
    # 0=x, 1=xbar, 2=a, 3=u, 4=v, 5=p, 6=q
    mand = [(0, 2), (1, 2), (3, 4), (5, 3), (6, 0), (6, 1), (6, 4), (5, 6)]
    opt = [(0, 3), (0, 4), (1, 3), (1, 4)]  # e_xu, e_xv, e_xbaru, e_xbarv
    assert len(mand) == 8 and len(opt) == 4
    all_v = (1 << 7) - 1
    rest = all_v ^ ((1 << 5) | (1 << 6))  # {0, 1, 2, 3, 4}

    fam_a = 0
    fam_b = 0
    fam_c = 0
    good = 0
    for sm in range(16):
        chosen = [opt[i] for i in range(4) if (sm >> i) & 1]
        adj = make_adj(7, mand + chosen)
        s0, mis_r = mis_sizes_mask(adj, rest, want_sets=True)
        s_nox = mis_sizes_mask(adj, rest & ~(1 << 0))
        s_noxbar = mis_sizes_mask(adj, rest & ~(1 << 1))
        s_nop = mis_sizes_mask(adj, all_v & ~((1 << 5) | adj[5]))
        s_noq = mis_sizes_mask(adj, all_v & ~((1 << 6) | adj[6]))

        if chosen == [(0, 4), (1, 3)]:  # S_1
            good += 1
            assert s0 == s_nox == s_noxbar == s_nop == s_noq == {2}
            assert len(mis_r) == 5
            hits_both = [m for m in mis_r if (m & adj[5]) and (m & adj[6])]
            assert hits_both == [(1 << 0) | (1 << 3)], f"S_1 hits_both={hits_both}"
        elif chosen == [(0, 3), (1, 4)]:  # S_0
            good += 1
            assert s0 == s_nox == s_noxbar == s_nop == s_noq == {2}
            assert len(mis_r) == 5
            hits_both = [m for m in mis_r if (m & adj[5]) and (m & adj[6])]
            assert hits_both == [(1 << 1) | (1 << 3)], f"S_0 hits_both={hits_both}"
        else:
            # Verify exact partition into Families A (7), B (3), C (4)!
            has_x_both = ((0, 3) in chosen) and ((0, 4) in chosen)
            has_xb_both = ((1, 3) in chosen) and ((1, 4) in chosen)
            if has_xb_both:
                fam_c += 1
                assert {1, 2}.issubset(s_nox)
            elif has_x_both:
                fam_b += 1
                assert {1, 2}.issubset(s_noxbar)
            else:
                fam_a += 1
                assert {2, 3}.issubset(s0)
    assert (good, fam_a, fam_b, fam_c) == (2, 7, 3, 4)
    print(f"Lemma 1 exhaustive (all 16 subsets): good={good}, famA={fam_a}, famB={fam_b}, famC={fam_c} PASS")


def preprocess_formula(m: int, n: int, clauses: list[list[tuple[str, int, int]]]):
    """Exact Step 1 preprocessing: drop tautologies, dedupe, 1-pass pure-literal elim on x."""
    # Each literal is ('x' | 'y', idx, sign in {0, 1})
    cleaned = []
    for cl in clauses:
        seen = {}
        taut = False
        for k, v, s in cl:
            if (k, v) in seen:
                if seen[(k, v)] != s:
                    taut = True
                    break
            else:
                seen[(k, v)] = s
        if not taut:
            cleaned.append([(k, v, s) for (k, v), s in seen.items()])

    # Single pass on x variables
    pos_x = set()
    neg_x = set()
    for cl in cleaned:
        for k, v, s in cl:
            if k == "x":
                if s == 1:
                    pos_x.add(v)
                else:
                    neg_x.add(v)
    keep_x = sorted(pos_x & neg_x)
    x_map = {old: idx for idx, old in enumerate(keep_x)}
    new_clauses = []
    for cl in cleaned:
        ncl = []
        for k, v, s in cl:
            if k == "x":
                if v in x_map:
                    ncl.append(("x", x_map[v], s))
            else:
                ncl.append(("y", v, s))
        new_clauses.append(ncl)

    if any(len(cl) == 0 for cl in new_clauses):
        return "YES", 0, 0, []
    if len(new_clauses) == 0:
        return "NO", 0, 0, []
    return "MAIN", len(keep_x), n, new_clauses


def build_sandwich(m: int, n: int, clauses: list[list[tuple[str, int, int]]]):
    """Build exact Step 2 (F, F') sandwich instance."""
    nv = 0
    x_pos, x_neg, p_vs, q_vs = [], [], [], []
    mand = []
    opt_groups = []  # list of 4-tuples of optional edges per H_i
    for _ in range(m):
        x, xb, a, u, v, p, q = range(nv, nv + 7)
        nv += 7
        x_pos.append(x)
        x_neg.append(xb)
        p_vs.append(p)
        q_vs.append(q)
        mand.extend([(x, a), (xb, a), (u, v), (p, u), (q, x), (q, xb), (q, v)])
        opt_groups.append([(x, u), (x, v), (xb, u), (xb, v)])

    y_pos, y_neg = [], []
    for _ in range(n):
        y, yb = nv, nv + 1
        nv += 2
        y_pos.append(y)
        y_neg.append(yb)
        mand.append((y, yb))

    d1, d2, d3 = nv, nv + 1, nv + 2
    nv += 3
    mand.extend([(d1, d2), (d2, d3)])

    c_vs = list(range(nv, nv + len(clauses)))
    nv += len(clauses)

    # Clique K = {d1} U P U Q U C
    K = [d1] + p_vs + q_vs + c_vs
    for i in range(len(K)):
        for j in range(i + 1, len(K)):
            mand.append((K[i], K[j]))

    # Clause edges
    for ell, cl in enumerate(clauses):
        cv = c_vs[ell]
        for k, idx, s in cl:
            lv = (x_pos[idx] if s == 1 else x_neg[idx]) if k == "x" else (y_pos[idx] if s == 1 else y_neg[idx])
            mand.append((cv, lv))

    # Sanity: simple graph, disjoint mand and opt
    mand_set = {(a, b) if a < b else (b, a) for a, b in mand}
    assert len(mand_set) == len(mand), "Duplicate mandatory edge!"
    opt_all = [e for grp in opt_groups for e in grp]
    opt_set = {(a, b) if a < b else (b, a) for a, b in opt_all}
    assert len(opt_set) == 4 * m
    assert not (mand_set & opt_set), "Mandatory and optional overlap!"
    assert nv == 7 * m + 2 * n + len(clauses) + 3
    return nv, mand, opt_all, opt_groups


def exact_eval_exists_x_forall_y_not_psi(m: int, n: int, clauses: list[list[tuple[str, int, int]]]) -> bool:
    for xm in range(1 << m):
        all_false = True
        for ym in range(1 << n):
            sat = True
            for cl in clauses:
                if not any((((xm >> v) & 1) if k == "x" else ((ym >> v) & 1)) == s for k, v, s in cl):
                    sat = False
                    break
            if sat:
                all_false = False
                break
        if all_false:
            return True
    return False


def verify_formula_exhaustive(name: str, m: int, n: int, clauses: list[list[tuple[str, int, int]]], full_sandwich: bool = True) -> None:
    truth = exact_eval_exists_x_forall_y_not_psi(m, n, clauses)
    kind, mp, np_, cls = preprocess_formula(m, n, clauses)
    if kind == "YES":
        assert truth is True, f"{name}: preprocess gave YES but truth=False"
        # K_1 is well-covered
        ok, sz = is_well_covered(1, [0])
        assert ok and sz == {1}
        return
    if kind == "NO":
        assert truth is False, f"{name}: preprocess gave NO but truth=True"
        # P_3 is NOT well-covered
        ok, sz = is_well_covered(3, make_adj(3, [(0, 1), (1, 2)]))
        assert (not ok) and sz == {1, 2}
        return

    nv, mand, opt_all, opt_groups = build_sandwich(mp, np_, cls)
    expected_alpha = 2 * mp + np_ + 2

    if full_sandwich:
        assert len(opt_all) <= 8
        found_wc = False
        for sm in range(1 << len(opt_all)):
            chosen = [opt_all[i] for i in range(len(opt_all)) if (sm >> i) & 1]
            adj = make_adj(nv, mand + chosen)
            ok, sz = is_well_covered(nv, adj)
            if ok:
                found_wc = True
                assert sz == {expected_alpha}, f"{name}: wc size={sz} != {expected_alpha}"
        assert found_wc == truth, f"{name}: sandwich={found_wc} != truth={truth} (m'={mp}, n'={np_}, r'={len(cls)})"
    else:
        # For larger m' (e.g. m'=2 with n'=2, check ALL 256 sandwich graphs only if nv <= 22; here nv <= 22 anyway!)
        raise AssertionError("Expected full_sandwich=True")


def main() -> None:
    verify_lemma1_gadget()

    # Adversarial cases covering every single preprocessing & structural edge case!
    adversarial = [
        # m=0, n=1, YES: UNSAT (y0) & (~y0)
        ("m0_n1_yes", 0, 1, [[("y", 0, 1)], [("y", 0, 0)]]),
        # m=0, n=1, NO: SAT (y0)
        ("m0_n1_no", 0, 1, [[("y", 0, 1)]]),
        # m=1, n=0, YES: (x0) & (~x0)
        ("m1_n0_yes", 1, 0, [[("x", 0, 1)], [("x", 0, 0)]]),
        # m=1, n=0, NO: (x0) — pure literal x0 fixed to 0 -> empty clause -> YES!
        ("m1_pure_pos_yes", 1, 0, [[("x", 0, 1)]]),
        # m=1, n=0, pure neg -> fixed to 1 -> empty clause -> YES!
        ("m1_pure_neg_yes", 1, 0, [[("x", 0, 0)]]),
        # Tautology only -> r=0 -> NO!
        ("taut_only_no", 1, 1, [[("x", 0, 1), ("x", 0, 0), ("y", 0, 1)]]),
        # Duplicate literals + tautology + surviving m=1, n=1 YES: (x0 v y0) & (x0 v ~y0) & (~x0 v y0)
        ("m1_n1_yes", 1, 1, [
            [("x", 0, 1), ("y", 0, 1), ("y", 0, 1)],
            [("x", 0, 1), ("y", 0, 0)],
            [("x", 0, 0), ("y", 0, 1)],
            [("y", 0, 1), ("y", 0, 0)],
        ]),
        # m=1, n=1 NO: (x0 v y0) & (~x0 v ~y0) [x0=0 -> y0=1 sat; x0=1 -> y0=0 sat!]
        ("m1_n1_no", 1, 1, [[("x", 0, 1), ("y", 0, 1)], [("x", 0, 0), ("y", 0, 0)]]),
        # m=1, n=2 YES (x0=1 kills all y): (~x0 v y0) & (~x0 v ~y0 v y1) & (~x0 v ~y1) & (x0 v y0)
        ("m1_n2_yes", 1, 2, [
            [("x", 0, 0), ("y", 0, 1)],
            [("x", 0, 0), ("y", 0, 0), ("y", 1, 1)],
            [("x", 0, 0), ("y", 1, 0)],
            [("x", 0, 1), ("y", 0, 1)],
        ]),
        # m=1, n=2 NO (both x0=0 and x0=1 satisfiable): (x0 v y0 v y1) & (~x0 v ~y0 v ~y1)
        ("m1_n2_no", 1, 2, [
            [("x", 0, 1), ("y", 0, 1), ("y", 1, 1)],
            [("x", 0, 0), ("y", 0, 0), ("y", 1, 0)],
        ]),
        # m=2, n=0 YES: (x0 v x1) & (~x0 v x1) & (x0 v ~x1) & (~x0 v ~x1)
        ("m2_n0_unsat_yes", 2, 0, [
            [("x", 0, 1), ("x", 1, 1)],
            [("x", 0, 0), ("x", 1, 1)],
            [("x", 0, 1), ("x", 1, 0)],
            [("x", 0, 0), ("x", 1, 0)],
        ]),
        # m=2, n=0, pure x1 + surviving m=1:
        ("m2_n0_sat_no", 2, 0, [
            [("x", 0, 1), ("x", 1, 1)],
            [("x", 0, 0), ("x", 1, 0)],
        ]),
        # m=2, n=1 YES with unique x*=(1,0) making psi(x*,y) UNSAT (uses ALL 256 sandwich graphs!)
        ("m2_n1_unique_yes", 2, 1, [
            [("x", 0, 0), ("x", 1, 1), ("y", 0, 1)],
            [("x", 0, 0), ("x", 1, 1), ("y", 0, 0)],
            [("x", 0, 1), ("x", 1, 0)],
        ]),
        # m=2, n=1 NO (every x in {0,1}^2 has a sat y!)
        ("m2_n1_all_sat_no", 2, 1, [
            [("x", 0, 1), ("x", 1, 1), ("y", 0, 1)],
            [("x", 0, 0), ("x", 1, 0), ("y", 0, 0)],
        ]),
    ]
    for name, m, n, cls in adversarial:
        verify_formula_exhaustive(name, m, n, cls)
    print(f"Adversarial FULL 2^(4m) sandwich x FULL MIS checks: {len(adversarial)}/{len(adversarial)} PASS")

    # 25 random 3-CNF formulas with m=1, n in {1, 2}, r in {2..5} (exhaustive over all 16 sandwich graphs each!)
    rng = random.Random(20261214)
    yes_cnt = 0
    no_cnt = 0
    for idx in range(25):
        m = 1
        n = rng.choice([1, 2])
        r = rng.randint(2, 5)
        cls = []
        pool = [("x", i) for i in range(m)] + [("y", j) for j in range(n)]
        for _ in range(r):
            cls.append([(k, v, rng.choice([0, 1])) for k, v in (rng.choice(pool) for _ in range(3))])
        if exact_eval_exists_x_forall_y_not_psi(m, n, cls):
            yes_cnt += 1
        else:
            no_cnt += 1
        verify_formula_exhaustive(f"rand_{idx}", m, n, cls)
    print(f"Random 3-CNF FULL 2^(4m) sandwich x FULL MIS checks: 25/25 PASS (yes={yes_cnt}, no={no_cnt})")

    # 3 random m=2, n=1 formulas (FULL 256 sandwich graphs each!)
    for idx in range(3):
        m, n, r = 2, 1, 4
        pool = [("x", 0), ("x", 1), ("y", 0)]
        cls = [[(k, v, rng.choice([0, 1])) for k, v in (rng.choice(pool) for _ in range(3))] for _ in range(r)]
        verify_formula_exhaustive(f"rand2_{idx}", m, n, cls)
    print("Random m=2, n=1 FULL 256-sandwich x FULL MIS checks: 3/3 PASS")
    print("PASS")


if __name__ == "__main__":
    main()
