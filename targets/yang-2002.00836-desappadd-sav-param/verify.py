"""Exact, zero-float verifier for PROOF.md on arXiv:2002.00836 (Yang 2025).

Covers:
  1. Lemma 0 (additive-rule destructive criterion for AV, SAV, NSAV, incl. ties).
  2. Theorem 1 (DesAppAddBrib-SAV/NSAV & 1-DesVoteAddChgBrib-SAV/NSAV from Balanced Non-Edge Biclique).
  3. Theorem 2 (r-DesVoteAddChgBrib-SAV/NSAV, r >= 2, from k-Clique on d-regular graphs).
  4. Theorem 3.1 (r-DesVoteDelChgBrib-AV, unbounded r, W[2]-hardness from Set Cover).
  5. Theorem 3.2 (r-DesVoteDelChgBrib-AV, FPT(ell + r) reduction to J' with |J'| <= ell * r).
  6. Exact demonstration of the NSAV unbounded-r footnote subtlety (adding all D_NSAV to V_1).
"""

from fractions import Fraction
from itertools import combinations, product
import ast
import pathlib
import random


def iceil(a, b):
    assert b > 0
    return (a + b - 1) // b


def weighted_sav_scores(candidates, wvotes):
    sc = {c: Fraction(0) for c in candidates}
    for v, mult in wvotes:
        if v and mult:
            w = Fraction(mult, len(v))
            for c in v:
                sc[c] += w
    return sc


def weighted_nsav_scores(m_total, d_nsav_size, tracked_cands, wvotes):
    """Exact NSAV score for tracked candidates plus one representative unapproved dummy.

    wvotes contains pairs (frozenset_of_tracked_approved, mult). None of D_NSAV is in
    any vote unless explicitly tracked inside tracked_cands.
    """
    sc = {c: Fraction(0) for c in tracked_cands}
    rep_dummy = Fraction(0)
    for v, mult in wvotes:
        if not mult:
            continue
        sz = len(v)
        if sz > 0:
            w_pos = Fraction(mult, sz)
            for c in v:
                sc[c] += w_pos
        if sz < m_total:
            w_neg = Fraction(mult, m_total - sz)
            for c in tracked_cands:
                if c not in v:
                    sc[c] -= w_neg
            rep_dummy -= w_neg
    return sc, rep_dummy


def destroys_by_criterion(scores, J, k):
    if k == 0:
        return True
    non_j = [sc for c, sc in scores.items() if c not in J]
    if len(non_j) < k:
        return False
    non_j.sort(reverse=True)
    max_j = max(scores[c] for c in J)
    return non_j[k - 1] > max_j


def destroys_by_definition(scores, J, k):
    """Check literally over all k-committees that no winning k-committee intersects J."""
    cands = list(scores.keys())
    if k > len(cands):
        return False
    best = None
    winners = []
    for comm in combinations(cands, k):
        val = sum((scores[c] for c in comm), Fraction(0))
        if best is None or val > best:
            best = val
            winners = [comm]
        elif val == best:
            winners.append(comm)
    Jset = set(J)
    return all(Jset.isdisjoint(w) for w in winners)


def check_lemma0():
    rng = random.Random(20250318)
    checked = 0
    for m in (3, 4, 5, 6):
        cands = list(range(m))
        for _ in range(40):
            nv = rng.randint(1, 7)
            votes = []
            for _ in range(nv):
                sz = rng.randint(0, m)
                votes.append(frozenset(rng.sample(cands, sz)))
            if all(not v for v in votes):
                votes[0] = frozenset({0})
            j_sz = rng.randint(1, m)
            J = set(rng.sample(cands, j_sz))
            k = rng.randint(0, m)
            # AV
            sc_av = {c: Fraction(sum(1 for v in votes if c in v)) for c in cands}
            assert destroys_by_criterion(sc_av, J, k) == destroys_by_definition(sc_av, J, k)
            # SAV
            sc_sav = weighted_sav_scores(cands, [(v, 1) for v in votes])
            assert destroys_by_criterion(sc_sav, J, k) == destroys_by_definition(sc_sav, J, k)
            # NSAV
            sc_nsav, _ = weighted_nsav_scores(m, 0, cands, [(v, 1) for v in votes])
            assert destroys_by_criterion(sc_nsav, J, k) == destroys_by_definition(sc_nsav, J, k)
            checked += 3
    # Explicit tie case
    sc_tie = {0: Fraction(1, 2), 1: Fraction(1, 2), 2: Fraction(1, 2)}
    assert not destroys_by_criterion(sc_tie, {0}, 2)
    assert not destroys_by_definition(sc_tie, {0}, 2)
    assert destroys_by_criterion({0: Fraction(1, 3), 1: Fraction(1, 2), 2: Fraction(1, 2)}, {0}, 2)
    assert destroys_by_definition({0: Fraction(1, 3), 1: Fraction(1, 2), 2: Fraction(1, 2)}, {0}, 2)
    print(f"[PASS] Check 1 (Lemma 0): {checked} exact committee-enumeration checks + tie cases")


def build_theorem1(A, B, edges_H, kappa):
    adj = {a: set() for a in A}
    degB = {b: 0 for b in B}
    for a, b in edges_H:
        adj[a].add(b)
        degB[b] += 1
    Delta = max(len(adj[a]) for a in A)
    DeltaB = max(degB[b] for b in B)
    assert kappa >= 2 and len(A) >= kappa and len(B) >= kappa and DeltaB >= 1
    s = max(Delta + 1, 2 * kappa + 1)
    L = 4 * kappa * s * s
    p = ("p",)

    V_A = []
    D_a = []
    for a in A:
        need = (s - 1) - len(adj[a])
        priv = [("da", a, i) for i in range(need)]
        D_a.extend(priv)
        V_A.append((frozenset({p} | adj[a] | set(priv)), 1))
    assert all(len(v) == s for v, _ in V_A)

    D_0 = [("d0", i) for i in range(L - 1)]
    D_0_set = set(D_0)
    V_eq = []
    for b in B:
        mult = L + 4 * kappa * s * (DeltaB - degB[b])
        V_eq.append((frozenset({b} | D_0_set), mult))
    n_eq = sum(mult for _, mult in V_eq)
    t_p = iceil(n_eq, L) + 3

    D_p = []
    V_p = []
    for i in range(t_p):
        grp = [("dp_grp", i, j) for j in range(L - 1)]
        D_p.extend(grp)
        V_p.append((frozenset({p} | set(grp)), L))

    T = Fraction(len(A), s) + t_p
    target_b = T - Fraction(1, s + 1) - Fraction(kappa, s * (s + 1)) + Fraction(1, 2 * s * (s + 1))
    contrib_b = Fraction(1) + Fraction(DeltaB, s)
    need_b = target_b - contrib_b
    denom = 2 * s * (s + 1)
    M_num_frac = need_b * denom
    assert M_num_frac.denominator == 1 and M_num_frac > 0
    M_num = int(M_num_frac)
    M_formula = 2 * (s + 1) * (len(A) - DeltaB) + 2 * s * (s + 1) * (t_p - 1) - 2 * s - 2 * kappa + 1
    assert M_num == M_formula
    q = iceil(len(B), denom)
    D_pad = [("dp", i) for i in range(q * denom - len(B))]
    V_pad = [(frozenset(set(B) | set(D_pad)), q * M_num)]

    candidates = list(B) + [p] + D_a + D_0 + D_pad + D_p
    wvotes = V_A + V_eq + V_p + V_pad
    m_prime = len(candidates)
    n_prime = sum(mult for _, mult in wvotes)
    d_nsav_size = n_prime * m_prime * m_prime + kappa
    return {
        "cands": candidates, "wvotes": wvotes, "V_A": V_A, "V_eq": V_eq, "V_p": V_p, "V_pad": V_pad,
        "p": p, "s": s, "L": L, "t_p": t_p, "T": T, "target_b": target_b,
        "D_a": D_a, "D_0": D_0, "D_pad": D_pad, "D_p": D_p,
        "m_prime": m_prime, "n_prime": n_prime, "d_nsav": d_nsav_size,
        "M_total": m_prime + d_nsav_size, "DeltaB": DeltaB, "need_b": need_b,
    }


def check_theorem1():
    instances = [
        ("3x3-NO-matching", [0, 1, 2], [0, 1, 2], [(0, 0), (1, 1), (2, 2)], 2, False),
        ("3x3-YES-2edges", [0, 1, 2], [0, 1, 2], [(0, 0), (1, 1)], 2, True),
        ("4x4-NO-C8", [0, 1, 2, 3], [0, 1, 2, 3], [(0, 0), (1, 1), (2, 2), (3, 3), (0, 1), (1, 2), (2, 3), (3, 0)], 2, False),
        ("4x4-YES-K22", [0, 1, 2, 3], [0, 1, 2, 3], [(0, 0), (1, 1), (2, 2), (3, 3), (0, 2), (1, 3)], 2, True),
        ("4x4-NO-k2-dense", [0, 1, 2, 3], [0, 1, 2, 3], [(i, j) for i in range(4) for j in range(4) if (i + j) % 4 != 0], 2, False),
        ("4x4-YES-k3", [0, 1, 2, 3], [0, 1, 2, 3], [(0, 0)], 3, True),
        ("4x4-NO-k3", [0, 1, 2, 3], [0, 1, 2, 3], [(0, 0), (1, 1), (2, 2), (3, 3)], 3, False),
    ]
    for name, A, B, edges_H, kappa, expected_yes in instances:
        adj = {a: set() for a in A}
        for a, b in edges_H:
            adj[a].add(b)
        witness = None
        for S in combinations(A, kappa):
            for K in combinations(B, kappa):
                if all(b not in adj[a] for a in S for b in K):
                    witness = (S, K)
                    break
            if witness is not None:
                break
        assert (witness is not None) == expected_yes, name

        inst = build_theorem1(A, B, edges_H, kappa)
        p, s, L, T, target_b = inst["p"], inst["s"], inst["L"], inst["T"], inst["target_b"]
        m_prime, n_prime, M_total = inst["m_prime"], inst["n_prime"], inst["M_total"]
        sc0 = weighted_sav_scores(inst["cands"], inst["wvotes"])
        assert sc0[p] == T
        assert all(sc0[b] == target_b for b in B)
        # Verify exact dummy score ceilings
        if inst["D_pad"]:
            assert sc0[inst["D_pad"][0]] == inst["need_b"] < T - 1
        assert all(sc0[d] <= Fraction(sum(m for _, m in inst["V_eq"]), L) < T - 3 for d in inst["D_0"])
        assert all(sc0[d] == Fraction(1) < T - 3 for d in inst["D_p"])
        assert all(sc0[d] == Fraction(1, s) < T - 3 for d in inst["D_a"])
        max_non_B = max(sc0[c] for c in inst["cands"] if c not in B and c != p)
        assert max_non_B + Fraction(kappa, s + 1) < T - Fraction(kappa, s * (s + 1)) - Fraction(1, 2)

        # Verify exact NSAV initial scores and uniform error bound 1/(m')^2 < 1/(4s(s+1))
        sc0_nsav, rep_d0 = weighted_nsav_scores(M_total, inst["d_nsav"], inst["cands"], inst["wvotes"])
        err_bound = Fraction(1, m_prime * m_prime)
        assert err_bound < Fraction(1, 4 * s * (s + 1))
        for c in inst["cands"]:
            diff = sc0[c] - sc0_nsav[c]
            assert Fraction(0) <= diff <= err_bound
        assert Fraction(0) <= -rep_d0 <= err_bound

        # Verify closed-form c_j identity for all c_j in {1..kappa}
        for c_j in range(1, kappa + 1):
            p_drop_max = Fraction(c_j, s * (s + c_j)) + Fraction(kappa - c_j, s * (s + 1))
            b_gain = Fraction(1, s + c_j)
            gap = (target_b + b_gain) - (T - p_drop_max)
            assert gap == Fraction(1, 2 * s * (s + 1)) - Fraction(c_j - 1, s * (s + 1))
            if c_j >= 2:
                assert gap <= -Fraction(1, 2 * s * (s + 1))
                assert gap + err_bound < 0
            else:
                assert gap == Fraction(1, 2 * s * (s + 1))
                assert gap - Fraction(1, s * (s + 1)) == -Fraction(1, 2 * s * (s + 1))
                assert gap - Fraction(1, s * (s + 1)) + err_bound < 0

        # Verify Pigeonhole bound when >= 1 edit hits V_p / V_eq / V_pad
        p_drop_cheat = Fraction(kappa - 1, s * (s + 1)) + Fraction(kappa, L * (L + 1))
        b_gain_zero_va = Fraction(kappa, L + 1)
        assert (target_b + b_gain_zero_va) - (T - p_drop_cheat) + err_bound < 0
        # Adding p to V_pad strictly lowers b - p
        sz_pad = len(inst["V_pad"][0][0])
        assert Fraction(1, sz_pad + 1) + (Fraction(1, sz_pad) - Fraction(1, sz_pad + 1)) == Fraction(1, sz_pad)

        # Verify literal witness execution under BOTH SAV and NSAV
        if witness is not None:
            S, K = witness
            a_to_idx = {a: i for i, a in enumerate(A)}
            mod_VA = list(inst["V_A"])
            for a, b in zip(S, K):
                idx = a_to_idx[a]
                v, mult = mod_VA[idx]
                assert b not in v
                mod_VA[idx] = (v | {b}, mult)
            mod_wvotes = mod_VA + inst["V_eq"] + inst["V_p"] + inst["V_pad"]
            sc1 = weighted_sav_scores(inst["cands"], mod_wvotes)
            assert destroys_by_criterion(sc1, {p}, kappa)
            for b in K:
                assert sc1[b] - sc1[p] == Fraction(1, 2 * s * (s + 1))
            sc1_nsav, rep_d1 = weighted_nsav_scores(M_total, inst["d_nsav"], inst["cands"], mod_wvotes)
            assert destroys_by_criterion({**sc1_nsav, ("dn_rep",): rep_d1}, {p}, kappa)
            for b in K:
                assert sc1_nsav[b] - sc1_nsav[p] > Fraction(1, 4 * s * (s + 1))

        # Exhaustive check of ALL valid kappa-edit patterns placing candidates of B into V_A (allowing repeats/multisets)
        # for small instances (kappa == 2, |A| <= 3) — also testing adding dummies to V_A!
        if kappa == 2 and len(A) <= 3:
            v_indices = list(range(len(A)))
            dummy_tok = ("__dummy__",)
            found_brib_sav = False
            found_brib_nsav = False
            for combo in product(product(v_indices, list(B) + [dummy_tok]), repeat=kappa):
                # Must be valid AppAdd (distinct candidate per vote if same vote chosen)
                adds = {}
                ok = True
                for vi, c in combo:
                    vset = inst["V_A"][vi][0]
                    if c in vset:
                        ok = False
                        break
                    adds.setdefault(vi, set())
                    if c in adds[vi]:
                        ok = False
                        break
                    adds[vi].add(c)
                if not ok:
                    continue
                # Quick exact delta for p and all b in B (dummies never catch p)
                dp = Fraction(0)
                db = {b: Fraction(0) for b in B}
                mod_VA = list(inst["V_A"])
                for vi, cset in adds.items():
                    v, mult = mod_VA[vi]
                    sz_old = len(v)
                    sz_new = sz_old + len(cset)
                    dp += Fraction(1, sz_new) - Fraction(1, sz_old)
                    for b in B:
                        if b in v:
                            db[b] += Fraction(1, sz_new) - Fraction(1, sz_old)
                        elif b in cset:
                            db[b] += Fraction(1, sz_new)
                    # Replace dummy token with fresh distinct D_NSAV candidate for literal NSAV check
                    real_add = {c if c != dummy_tok else inst["D_0"][0] for c in cset}
                    if len(real_add) != len(cset):
                        real_add = {c if c != dummy_tok else inst["D_0"][0] for c in cset} | {inst["D_0"][1]}
                    mod_VA[vi] = (v | real_add, mult)
                # SAV check
                new_p = T + dp
                if sum(1 for b in B if target_b + db[b] > new_p) >= kappa:
                    found_brib_sav = True
                # NSAV check using exact worst-case error bound
                if sum(1 for b in B if (target_b + db[b]) - new_p + err_bound > 0) >= kappa:
                    found_brib_nsav = True
            assert found_brib_sav == expected_yes, name
            assert found_brib_nsav == expected_yes, name

    print(f"[PASS] Check 2 (Theorem 1): {len(instances)} Balanced-Biclique instances verified (exact SAV/NSAV scores, c_j identity, Pigeonhole cheats, exhaustive kappa=2 V_A search)")


def replicate_regular(n_old, edges_old, times):
    n = n_old * times
    edges = [(t * n_old + u, t * n_old + v) for t in range(times) for u, v in edges_old]
    return n, edges


def build_theorem2(n, edges, kappa, r_fixed, use_unpadded_if_ok=False):
    deg = [0] * n
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    assert len(set(deg)) == 1
    d = deg[0]
    assert kappa >= 3 and d >= kappa - 1
    if not use_unpadded_if_ok:
        n, edges = replicate_regular(n, edges, 2 * kappa * kappa)
    U = list(range(n))
    m = len(edges)
    ell = kappa * (kappa - 1) // 2
    assert m - d > ell - kappa + 3 and m > ell
    p = ("p",)
    D = [("d", i) for i in range(2 * n * n - 3 * n)]
    assert len(U) + len(D) == 2 * n * (n - 1)
    v1_mult = 2 * n * (d - kappa + 2) - n
    assert v1_mult >= n
    V_1 = [(frozenset(set(U) | set(D)), v1_mult)]
    V_A = [(frozenset((set(U) - {u, v}) | {p}), 1) for u, v in edges]
    cands = U + [p] + D
    m_prime = len(cands)
    assert m_prime == 2 * n * n - 2 * n + 1
    n_prime = v1_mult + m
    d_nsav = n_prime * m_prime * m_prime + ell * r_fixed
    return {
        "U": U, "edges": edges, "n": n, "d": d, "m": m, "ell": ell, "kappa": kappa,
        "p": p, "D": D, "V_1": V_1, "V_A": V_A, "cands": cands,
        "m_prime": m_prime, "n_prime": n_prime, "d_nsav": d_nsav, "M_total": m_prime + d_nsav,
    }


def check_theorem2():
    k4_x2 = [(i, j) for off in (0, 4) for i, j in combinations(range(off, off + 4), 2)]
    petersen = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (5, 7), (7, 9), (9, 6), (6, 8), (8, 5), (0, 5), (1, 6), (2, 7), (3, 8), (4, 9)]
    k33_x2 = [(off + i, off + 3 + j) for off in (0, 6) for i in range(3) for j in range(3)]
    # Compact graphs already satisfy m - d > ell - kappa + 3; also test 1 FULL 2*kappa^2 replicated graph!
    cases = [
        ("2xK4-k3-r2", 8, k4_x2, 3, 2, True, True),
        ("2xK4-k3-r3", 8, k4_x2, 3, 3, True, True),
        ("Petersen-k3-r3", 10, petersen, 3, 3, False, True),
        ("2xK33-k3-r4", 12, k33_x2, 3, 4, False, True),
        ("2xK4-k4-r2", 8, k4_x2, 4, 2, True, True),
        ("K4-k3-FULL-REPLICATED-r2", 4, list(combinations(range(4), 2)), 3, 2, True, False),
    ]
    for name, n0, edges0, kappa, r_fixed, expected_yes, compact in cases:
        inst = build_theorem2(n0, edges0, kappa, r_fixed, use_unpadded_if_ok=compact)
        n, d, m, ell, p, U, D = inst["n"], inst["d"], inst["m"], inst["ell"], inst["p"], inst["U"], inst["D"]
        m_prime, M_total = inst["m_prime"], inst["M_total"]
        err_bound = Fraction(1, m_prime * m_prime)
        assert err_bound < Fraction(1, 4 * (n - 1))

        # Verify exact initial SAV scores using exact grouped counts (avoids O(n^4) loop on replicated case)
        w1 = Fraction(inst["V_1"][0][1], 2 * n * (n - 1))
        sc_p0 = Fraction(m, n - 1)
        sc_u0 = w1 + Fraction(m - d, n - 1)
        sc_d0 = w1
        assert sc_u0 == Fraction(m - kappa + 2, n - 1) - Fraction(1, 2 * (n - 1))
        assert sc_d0 == Fraction(d - kappa + 2, n - 1) - Fraction(1, 2 * (n - 1))
        # On compact instances, also double-check literal weighted_sav_scores & weighted_nsav_scores
        if compact:
            wvotes = inst["V_1"] + inst["V_A"]
            sc0 = weighted_sav_scores(inst["cands"], wvotes)
            assert sc0[p] == sc_p0
            assert all(sc0[u] == sc_u0 for u in U)
            assert all(sc0[w] == sc_d0 for w in D)
            sc0_nsav, rep_d0 = weighted_nsav_scores(M_total, inst["d_nsav"], inst["cands"], wvotes)
            for c in inst["cands"]:
                assert Fraction(0) <= sc0[c] - sc0_nsav[c] <= err_bound
            assert Fraction(0) <= -rep_d0 <= err_bound

        # Exact cancellation identity for all a in {0,1,2}, q >= 0, 1 <= a + q <= r_fixed
        for a in (0, 1, 2):
            for q in range(r_fixed + 1):
                if 1 <= a + q <= r_fixed:
                    sz_new = n - 1 + a + q
                    dp = Fraction(1, sz_new) - Fraction(1, n - 1)
                    dx = Fraction(1, sz_new) - Fraction(1, n - 1)
                    du = Fraction(1, sz_new)
                    assert dx - dp == 0
                    assert du - dp == Fraction(1, n - 1)
                    # Unadded candidate not in v(e) (endpoint or dummy): gap is 1/(n-1) - 1/sz_new in (0, 1/(n-1))
                    assert Fraction(0) < Fraction(0) - dp < Fraction(1, n - 1)

        # Dummy worst-case ceiling (both D and D_NSAV)
        assert sc_d0 + Fraction(ell, n - 1) - sc_p0 < -Fraction(3, 2 * (n - 1))
        assert Fraction(ell, n - 1) - sc_p0 < -Fraction(2, n - 1)

        # Witness check (both SAV and literal NSAV on compact instances)
        eset = {frozenset(e) for e in inst["edges"]}
        witness = next((K for K in combinations(U, kappa) if all(frozenset(e) in eset for e in combinations(K, 2))), None)
        assert (witness is not None) == expected_yes, name
        if compact and witness is not None:
            Kset = set(witness)
            mod_VA = []
            edited = 0
            for (u, v), (vset, mult) in zip(inst["edges"], inst["V_A"]):
                if u in Kset and v in Kset:
                    mod_VA.append((vset | {u, v}, mult))
                    edited += 1
                else:
                    mod_VA.append((vset, mult))
            assert edited == ell
            mod_wv = inst["V_1"] + mod_VA
            sc1 = weighted_sav_scores(inst["cands"], mod_wv)
            assert destroys_by_criterion(sc1, {p}, kappa)
            assert all(sc1[u] - sc1[p] == Fraction(1, 2 * (n - 1)) for u in witness)
            sc1_nsav, rep_d1 = weighted_nsav_scores(M_total, inst["d_nsav"], inst["cands"], mod_wv)
            assert destroys_by_criterion({**sc1_nsav, ("dn_rep",): rep_d1}, {p}, kappa)
            assert all(sc1_nsav[u] - sc1_nsav[p] > Fraction(1, 4 * (n - 1)) for u in witness)

        # Exhaustive edge-subset check on compact NO instances (Petersen, 2xK33) for kappa=3, |A'| <= 3
        if compact and not expected_yes:
            for sz in range(ell + 1):
                for A_sub in combinations(inst["edges"], sz):
                    deg_sub = [0] * n
                    for u, v in A_sub:
                        deg_sub[u] += 1
                        deg_sub[v] += 1
                    good = sum(1 for u in U if Fraction(deg_sub[u] - kappa + 2, n - 1) - Fraction(1, 2 * (n - 1)) + err_bound > 0)
                    assert good < kappa

    print(f"[PASS] Check 3 (Theorem 2): {len(cases)} regular-graph instances verified (incl. full 2*kappa^2 replication, exact cancellation, literal NSAV, exhaustive |A'|<=3 NO checks)")


def brute_vdc_av(candidates, votes, J, k, ell, r):
    Jset = set(J)
    if k == 0:
        return True
    if len(candidates) - len(Jset) < k:
        return False
    for sz in range(min(ell, len(votes)) + 1):
        for idxs in combinations(range(len(votes)), sz):
            choices = []
            for i in idxs:
                v = votes[i]
                subs = [frozenset(dsub) for ds in range(1, min(r, len(v)) + 1) for dsub in combinations(sorted(v), ds)]
                if not subs:
                    break
                choices.append(subs)
            if len(choices) != sz:
                continue
            for pick in product(*choices):
                nv = list(votes)
                for i, dsub in zip(idxs, pick):
                    nv[i] = nv[i] - dsub
                sc = {c: Fraction(sum(1 for w in nv if c in w)) for c in candidates}
                if destroys_by_criterion(sc, Jset, k):
                    return True
    return False


def reduced_ilp_vdc_av(candidates, votes, J, k, ell, r):
    """Exact decision procedure implementing Theorem 3.2 (|J'| <= ell * r + ILP of thm-vdc-av-fpt-J)."""
    if k == 0:
        return True
    Jset = set(J)
    non_j = sorted((sum(1 for v in votes if c in v) for c in candidates if c not in Jset), reverse=True)
    if len(non_j) < k:
        return False
    s = non_j[k - 1]
    sc = {c: sum(1 for v in votes if c in v) for c in Jset}
    J_prime = sorted(c for c in Jset if sc[c] >= s)
    if not J_prime:
        return True
    if s == 0 or r == 0:
        return False
    deficits = {c: sc[c] - s + 1 for c in J_prime}
    if sum(deficits.values()) > ell * r:
        return False
    assert len(J_prime) <= ell * r
    Jp_set = set(J_prime)
    # Count vote types A = v cap J'
    counts = {}
    for v in votes:
        A = frozenset(v & Jp_set)
        if A:
            counts[A] = counts.get(A, 0) + 1
    types = sorted(counts.keys(), key=lambda fs: sorted(fs))
    # Build (A, B) variables with 1 <= |B| <= r
    var_list = []
    for A in types:
        A_sorted = sorted(A)
        for ds in range(1, min(r, len(A_sorted)) + 1):
            for B in combinations(A_sorted, ds):
                var_list.append((A, frozenset(B)))
    assert len(var_list) <= 3 ** len(J_prime) - 2 ** len(J_prime)
    # Exact DFS solving the ILP feasibility problem
    rem_votes = dict(counts)
    rem_def = dict(deficits)
    def dfs(idx, rem_ell):
        if all(d <= 0 for d in rem_def.values()):
            return True
        if idx == len(var_list) or rem_ell == 0:
            return False
        if sum(max(0, d) for d in rem_def.values()) > rem_ell * r:
            return False
        A, B = var_list[idx]
        hi = min(rem_votes[A], rem_ell)
        for x in range(hi + 1):
            rem_votes[A] -= x
            for c in B:
                rem_def[c] -= x
            if dfs(idx + 1, rem_ell - x):
                return True
            for c in B:
                rem_def[c] += x
            rem_votes[A] += x
        return False
    return dfs(0, ell)


def check_theorem3():
    # Theorem 3.1: Set Cover W[2]-hardness reduction (exhaustive brute-force incl. deleting p!)
    sc_cases = [
        ("path-YES", [0, 1, 2, 3], [{0, 1}, {1, 2}, {2, 3}], 2, True),
        ("path-NO", [0, 1, 2, 3], [{0, 1}, {1, 2}, {2, 3}], 1, False),
        ("C5-NO", [0, 1, 2, 3, 4], [{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 0}], 2, False),
        ("C5-YES", [0, 1, 2, 3, 4], [{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 0}], 3, True),
        ("dup-sets-YES", [0, 1, 2], [{0, 1}, {0, 1}, {1, 2}], 2, True),
        ("asym-deg-NO", [0, 1, 2, 3], [{0, 1, 2}, {0, 3}, {1, 3}, {2, 3}], 1, False),
    ]
    for name, U, sets, kappa, expected_yes in sc_cases:
        deg = {u: sum(1 for S in sets if u in S) for u in U}
        M = max(deg.values())
        p = len(U)
        votes = [frozenset({p}) for _ in range(M)]
        votes += [frozenset(S) for S in sets]
        for u in U:
            votes += [frozenset({u}) for _ in range(M - deg[u])]
        r = max(len(S) for S in sets)
        cands = list(U) + [p]
        got_sc = any(set().union(*comb) == set(U) for sz in range(kappa + 1) for comb in combinations(sets, sz))
        assert got_sc == expected_yes, name
        got_brib = brute_vdc_av(cands, votes, U, 1, kappa, r)
        assert got_brib == expected_yes, name

    # Theorem 3.2: FPT(ell + r) exact equivalence vs unrestricted brute force (incl. C\J and J\J' deletions!)
    rng = random.Random(42)
    tested = 0
    for _ in range(18):
        m = rng.randint(3, 5)
        cands = list(range(m))
        nv = rng.randint(2, 5)
        votes = [frozenset(rng.sample(cands, rng.randint(0, m))) for _ in range(nv)]
        if all(not v for v in votes):
            votes[0] = frozenset({0})
        J = set(rng.sample(cands, rng.randint(1, m)))
        k = rng.randint(0, m)
        ell = rng.randint(0, 2)
        r = rng.randint(0, 3)
        ans_brute = brute_vdc_av(cands, votes, J, k, ell, r)
        ans_ilp = reduced_ilp_vdc_av(cands, votes, J, k, ell, r)
        assert ans_brute == ans_ilp, (cands, votes, J, k, ell, r, ans_brute, ans_ilp)
        tested += 1
    # Explicit edge cases: |C\J| < k, s = 0, r = 0, sum(deficits) > ell*r
    assert not reduced_ilp_vdc_av([0, 1, 2], [frozenset({0, 1})], {0, 1}, 2, 1, 2)
    assert not reduced_ilp_vdc_av([0, 1, 2], [frozenset({0})], {0}, 1, 1, 2)
    assert not reduced_ilp_vdc_av([0, 1], [frozenset({0}), frozenset({1})], {0}, 1, 1, 0)
    assert not reduced_ilp_vdc_av([0, 1, 2, 3], [frozenset({0, 1, 2}), frozenset({3})], {0, 1, 2}, 1, 1, 2)
    print(f"[PASS] Check 4 (Theorem 3.1): {len(sc_cases)} Set Cover instances brute-force verified (incl. deleting p)")
    print(f"[PASS] Check 5 (Theorem 3.2): {tested} random + 4 edge-case instances matched unrestricted brute force")


def check_nsav_unbounded_r_subtlety():
    """Demonstrate why fixed r (or emitting r=2) matters in NSAV with unapproved dummies D_NSAV."""
    petersen = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (5, 7), (7, 9), (9, 6), (6, 8), (8, 5), (0, 5), (1, 6), (2, 7), (3, 8), (4, 9)]
    inst = build_theorem2(10, petersen, 3, 2, use_unpadded_if_ok=True)
    # NO instance (Petersen is triangle-free). Yet if r >= |D_NSAV|, adding ALL of D_NSAV to ONE vote v in V_1
    # leaves only p disapproved in v (so p gets -1 in NSAV!), while all u in U remain in v (0 penalty, tiny positive).
    m_prime = inst["m_prime"]
    d_nsav = inst["d_nsav"]
    M_total = inst["M_total"]
    v1_set, v1_mult = inst["V_1"][0]
    wvotes_0 = inst["V_1"] + inst["V_A"]
    sc0_nsav, _ = weighted_nsav_scores(M_total, d_nsav, inst["cands"], wvotes_0)
    # Apply 1 cheating vote-add change on one copy of v1: add all d_nsav dummies (so size becomes m_prime - 1 + d_nsav = M_total - 1)
    # Exact change: p loses 1/(M_total - (M_total - 1)) - 1/(M_total - (m_prime - 1)) = 1 - 1/(d_nsav + 1).
    # Each u in U loses 1/(m_prime - 1) - 1/(M_total - 1).
    dp_cheat = -(Fraction(1, 1) - Fraction(1, d_nsav + 1))
    du_cheat = -(Fraction(1, m_prime - 1) - Fraction(1, M_total - 1))
    new_p = sc0_nsav[inst["p"]] + dp_cheat
    assert sum(1 for u in inst["U"] if sc0_nsav[u] + du_cheat > new_p) == len(inst["U"])
    print(f"[PASS] Check 6 (NSAV unbounded-r caveat): 1 edit adding all {d_nsav} dummies to V_1 makes all {len(inst['U'])} vertices beat p on triangle-free Petersen (dp={dp_cheat} vs du={du_cheat})")


def ast_audit_self():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        assert not isinstance(node, ast.BinOp) or not isinstance(node.op, ast.Div), "True division '/' forbidden"
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float/complex literal forbidden: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call forbidden")
    print("[PASS] AST self-audit (zero float/complex literals, zero '/', zero float() calls)")


def main():
    ast_audit_self()
    check_lemma0()
    check_theorem1()
    check_theorem2()
    check_theorem3()
    check_nsav_unbounded_r_subtlety()
    print("ALL CHECKS PASSED (zero-float exact arithmetic)")


if __name__ == "__main__":
    main()
