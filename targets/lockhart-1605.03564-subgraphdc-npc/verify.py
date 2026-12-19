"""Pure-stdlib exact integer verifier for
targets/lockhart-1605.03564-subgraphdc-npc/PROOF.md (arXiv:1605.03564v1 Appendix A).
"""

import itertools
import random


def singleton_matrix(r1, r2, c1, c2, sign=1):
    """Return sparse dict {(r, c): val} for sign * (e_r1 - e_r2)(e_c1 - e_c2)^T."""
    assert r1 != r2 and c1 != c2 and sign in (1, -1)
    d = {
        (r1, c1): sign,
        (r1, c2): -sign,
        (r2, c1): -sign,
        (r2, c2): sign,
    }
    edge = ((r1, c1), (r2, c2)) if sign == 1 else ((r1, c2), (r2, c1))
    supp = (frozenset((r1, r2)), frozenset((c1, c2)))
    return d, edge, supp


def build_bundle(u_list, p_list, q_list, sign=1):
    k = len(u_list)
    assert k >= 2 and len(p_list) == k and len(q_list) == k
    assert len(set(p_list)) == k and len(set(q_list)) == k
    assert 0 not in p_list and 0 not in q_list
    assert not (set(u_list) & set(p_list)) and not (set(u_list) & set(q_list))
    assert 0 not in u_list

    mats = []
    # A_a, B_a, C_a for a = 0..k-1 (representing 1..k)
    for a in range(k):
        ua, pa, qa = u_list[a], p_list[a], q_list[a]
        mats.append(singleton_matrix(ua, pa, ua, qa, sign))
        mats.append(singleton_matrix(pa, 0, ua, qa, sign))
        mats.append(singleton_matrix(ua, pa, qa, 0, sign))
    # E_a, F_a for a = 1..k-1 (representing 2..k)
    for a in range(1, k):
        mats.append(singleton_matrix(p_list[0], p_list[a], q_list[a - 1], q_list[a], sign))
        mats.append(singleton_matrix(p_list[a], 0, q_list[a - 1], 0, sign))
    # G
    mats.append(singleton_matrix(p_list[0], 0, q_list[k - 1], 0, sign))
    assert len(mats) == 5 * k - 1
    return mats


def add_sparse(acc, d, mult=1):
    for key, val in d.items():
        nv = acc.get(key, 0) + mult * val
        if nv == 0:
            acc.pop(key, None)
        else:
            acc[key] = nv


def check_lemma1(k, u_list, sign=1, exhaustive=True):
    max_u = max(u_list)
    p_list = [max_u + 1 + i for i in range(k)]
    q_list = [max_u + 1 + i for i in range(k)]
    priv_r = set(p_list)
    priv_c = set(q_list)
    mats = build_bundle(u_list, p_list, q_list, sign=sign)

    # 1. Pairwise distinct 2x2 supports (no duplicates, no criss-crosses)
    supps = [m[2] for m in mats]
    assert len(set(supps)) == len(supps) == 5 * k - 1

    # 2. Exact base-grid sum identity
    total = {}
    for d, _, _ in mats:
        add_sparse(total, d)
    expected = {}
    for ua in u_list:
        d, _, _ = singleton_matrix(ua, 0, ua, 0, sign)
        add_sparse(expected, d)
    assert total == expected, (k, u_list, total, expected)

    # 3. Private-cell incidence forcing: verify pairwise-opposite-sign chain connects ALL 5k-1 matrices!
    cell_inc = {}
    for idx, (d, _, _) in enumerate(mats):
        for (r, c), v in d.items():
            if r in priv_r or c in priv_c:
                cell_inc.setdefault((r, c), []).append((idx, v))
    adj = {i: set() for i in range(len(mats))}
    for cell, inc in cell_inc.items():
        if len(inc) == 2 and inc[0][1] == -inc[1][1]:
            a, b = inc[0][0], inc[1][0]
            adj[a].add(b)
            adj[b].add(a)
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    assert len(seen) == len(mats), f"Forcing graph disconnected: {len(seen)}/{len(mats)}"

    # 4. Exhaustive check over all 2^(5k-1) subsets (for k <= 3: 5*3-1 = 14 -> 16384 subsets)
    if exhaustive:
        priv_list = list(cell_inc.values())
        sols = 0
        for mask in range(1 << len(mats)):
            ok = True
            for inc in priv_list:
                if sum(v for idx, v in inc if (mask >> idx) & 1) != 0:
                    ok = False
                    break
            if ok:
                sols += 1
                assert mask in (0, (1 << len(mats)) - 1), mask
        assert sols == 2


def reduce_x3c(q, triples):
    U = list(range(1, 3 * q + 1))
    next_idx = 3 * q + 1
    bundles = []
    # Positive bundles for each triple
    for T in triples:
        assert len(T) == 3 and len(set(T)) == 3 and all(1 <= u <= 3 * q for u in T)
        p = [next_idx, next_idx + 1, next_idx + 2]
        next_idx += 3
        bundles.append(build_bundle(list(T), p, p, sign=1))
    # Negative master bundle for U
    p0 = list(range(next_idx, next_idx + 3 * q))
    next_idx += 3 * q
    master = build_bundle(U, p0, p0, sign=-1)
    dim = next_idx
    assert dim == 6 * q + 3 * len(triples) + 1
    all_mats = master[:]
    for b in bundles:
        all_mats.extend(b)
    assert len(all_mats) == 15 * q - 1 + 14 * len(triples)
    # Check distinct 2x2 supports globally
    supps = [m[2] for m in all_mats]
    assert len(set(supps)) == len(supps)
    return dim, master, bundles, all_mats


def laplacian_pt_row_sums_and_dd(edges):
    """Compute exact (L(H))^{Gamma_A} as sparse dict, verify row sums == sum A_e,
    and check diagonal dominance (Gershgorin certificate for PSD)."""
    Lpt = {}
    sumA = {}
    for (r1, c1), (r2, c2) in edges:
        assert r1 != r2 and c1 != c2
        # 2 |psi_e><psi_e| = |r1,c1><r1,c1| + |r2,c2><r2,c2| - |r1,c1><r2,c2| - |r2,c2><r1,c1|
        # Gamma_A swaps row indices of ket and bra:
        #   -|r1,c1><r2,c2| -> -|r2,c1><r1,c2|,  -|r2,c2><r1,c1| -> -|r1,c2><r2,c1|
        u, v = (r1, c1), (r2, c2)
        u_pt, v_pt = (r2, c1), (r1, c2)
        Lpt[(u, u)] = Lpt.get((u, u), 0) + 1
        Lpt[(v, v)] = Lpt.get((v, v), 0) + 1
        Lpt[(u_pt, v_pt)] = Lpt.get((u_pt, v_pt), 0) - 1
        Lpt[(v_pt, u_pt)] = Lpt.get((v_pt, u_pt), 0) - 1
        # A_e:
        sumA[u] = sumA.get(u, 0) + 1
        sumA[v] = sumA.get(v, 0) + 1
        sumA[u_pt] = sumA.get(u_pt, 0) - 1
        sumA[v_pt] = sumA.get(v_pt, 0) - 1
    sumA = {k: val for k, val in sumA.items() if val != 0}
    row_sums = {}
    diag = {}
    off_abs = {}
    for (a, b), val in Lpt.items():
        row_sums[a] = row_sums.get(a, 0) + val
        if a == b:
            diag[a] = diag.get(a, 0) + val
        else:
            off_abs[a] = off_abs.get(a, 0) + abs(val)
    row_sums = {k: val for k, val in row_sums.items() if val != 0}
    assert row_sums == sumA
    is_dd = all(diag.get(v, 0) >= off_abs.get(v, 0) for v in set(diag) | set(off_abs))
    # Verify exact <1 | Lpt | 1> == 0
    quad_1 = sum(Lpt.values())
    assert quad_1 == 0
    return Lpt, sumA, is_dd


def brute_x3c(q, triples):
    target = set(range(1, 3 * q + 1))
    for r_idx in itertools.combinations(range(len(triples)), q):
        cov = set()
        ok = True
        for j in r_idx:
            for u in triples[j]:
                if u in cov:
                    ok = False
                    break
                cov.add(u)
            if not ok:
                break
        if ok and cov == target:
            return r_idx
    return None


def main():
    # 1. Verify Lemma 1 exhaustively for k=2, 3 and structurally for k=4, 6
    check_lemma1(2, [1, 2], sign=1, exhaustive=True)
    check_lemma1(2, [1, 1], sign=-1, exhaustive=True)
    check_lemma1(3, [1, 2, 3], sign=1, exhaustive=True)
    check_lemma1(3, [1, 2, 3], sign=-1, exhaustive=True)
    check_lemma1(4, [1, 2, 3, 4], sign=1, exhaustive=False)
    check_lemma1(6, [1, 2, 3, 4, 5, 6], sign=-1, exhaustive=False)
    print("OK: Lemma 1 verified (exhaustive on k=2,3; pairwise-forcing chain on k=4,6).")

    # 2. Verify full end-to-end X3C -> SubgraphDC / SubsetPPT reduction on 25 instances
    rng = random.Random(2026)
    instances = [
        # (q, triples, expected_yes)
        (1, [(1, 2, 3)], True),
        (1, [(1, 2, 3)], True),
        (2, [(1, 2, 3), (4, 5, 6)], True),
        (2, [(1, 2, 4), (2, 3, 5), (3, 4, 6), (1, 5, 6)], False),
        (2, [(1, 2, 4), (2, 3, 5), (3, 4, 6), (1, 3, 5), (2, 4, 6)], True),
        (2, [(1, 2, 3), (2, 3, 4), (3, 4, 5), (4, 5, 6), (5, 6, 1)], True),
        (2, [(1, 2, 3), (1, 2, 4), (1, 3, 5), (1, 4, 6), (2, 3, 6)], False),
        (3, [(1, 2, 3), (4, 5, 6), (7, 8, 9), (1, 4, 7), (2, 5, 8)], True),
    ]
    # Add 18 random instances with q in {2, 3}
    while len(instances) < 25:
        q = rng.choice([2, 3])
        all_t = list(itertools.combinations(range(1, 3 * q + 1), 3))
        t_sz = rng.randint(q, min(len(all_t), 7))
        ts = rng.sample(all_t, t_sz)
        instances.append((q, ts, brute_x3c(q, ts) is not None))

    yes_cnt = 0
    no_cnt = 0
    for idx, (q, triples, exp_yes) in enumerate(instances):
        sol = brute_x3c(q, triples)
        assert (sol is not None) == exp_yes
        dim, master, bundles, all_mats = reduce_x3c(q, triples)
        if exp_yes:
            yes_cnt += 1
        else:
            no_cnt += 1

        # Verify ALL nonempty bundle subsets (private cells force every bundle to take a single bit!)
        found_zero = False
        witness_edges = None
        t = len(bundles)
        for z in (0, 1):
            for mask in range(1 << t):
                if z == 0 and mask == 0:
                    continue
                acc = {}
                edges = []
                if z == 1:
                    for d, e, _ in master:
                        add_sparse(acc, d)
                        edges.append(e)
                for j in range(t):
                    if (mask >> j) & 1:
                        for d, e, _ in bundles[j]:
                            add_sparse(acc, d)
                            edges.append(e)
                if not acc:
                    found_zero = True
                    if witness_edges is None:
                        witness_edges = edges
                elif idx < 7 and z == 1 and mask == 1:
                    # Also verify exact non-zero row sums match Lpt * 1 for a non-DC subset!
                    Lpt, sumA, is_dd = laplacian_pt_row_sums_and_dd(edges)
                    assert sumA == acc
        assert found_zero == exp_yes, (idx, exp_yes, found_zero)
        if exp_yes:
            assert witness_edges is not None
            _, sumA, is_dd = laplacian_pt_row_sums_and_dd(witness_edges)
            assert not sumA and is_dd
    print(f"OK: End-to-end X3C reduction verified on {len(instances)} instances ({yes_cnt} YES, {no_cnt} NO), all supports distinct & no criss-crosses.")

    # 3. Verify that on a non-DC subset (single edge), Lpt has a strictly negative eigenvalue (-1)!
    Lpt1, sumA1, is_dd1 = laplacian_pt_row_sums_and_dd([((1, 1), (2, 2))])
    assert not is_dd1 and len(sumA1) == 4
    # v = |1,2> + |2,1> gives <v | Lpt1 | v> = -2 < 0!
    qform = Lpt1.get(((1, 2), (1, 2)), 0) + Lpt1.get(((2, 1), (2, 1)), 0) + Lpt1.get(((1, 2), (2, 1)), 0) + Lpt1.get(((2, 1), (1, 2)), 0)
    assert qform == -2
    print("OK: Single diagonal edge gives <v|L^Gamma_A|v> = -2 < 0 (entangled).")
    print("PASS")


if __name__ == "__main__":
    main()
