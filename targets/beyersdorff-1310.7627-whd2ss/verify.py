#!/usr/bin/env python3
"""
Exact zero-float mechanical verification for targets/beyersdorff-1310.7627-whd2ss/PROOF.md
(Beyersdorff & Kullmann, arXiv:1310.7627v2, Question 6.7 / que:whd2ss).

Suites:
  1. Theorem 1 (whd(F_sub(Pi_h)) = 2): explicit 2-resolution refutation check and
     unit-free post-restriction phi_0 * F_sub(Pi_h) check for h = 1..8.
  2. Theorem 2 & Lemma 3.1: exhaustive truth-table equivalence of M_r over Omega^+
     (all 2^6 = 64 assignments), psi_B^clean in Omega^+ (all 2^6 = 64 subsets of Pi_2),
     and sink-weakening entailment preservation on Pi_1 and Pi_2.
  3. Lemma 4.1: exhaustive coordinate-box containment, pairwise disjointness of N_mod(v),
     and separation N_mod(v) cap B = empty across all 16 congruence classes on Pi_1..Pi_12.
  4. Lemma 4.2 & Theorem 4: exact truth-table computation of P_{Omega^+}^{min}(C),
     chargeable set R(C), Claim A, Claim B (|Z(phi_1)| <= |C_1|), and |R(C)| <= 16|C|^2 + 1
     on Pi_1 (6 vars) and Pi_2 (12 vars) over deterministic core-entailed clause-sets.
  5. Main Theorem exact integer arithmetic check for k = 1..50.
"""

from __future__ import annotations

import itertools
import sys


# ---------------------------------------------------------------------------
# Pyramid DAG Pi_h and Formula F_sub(Pi_h)
# ---------------------------------------------------------------------------

def pyramid_vertices(h: int) -> list[tuple[int, int]]:
    return [(i, j) for i in range(h + 1) for j in range(h - i + 1)]


def pyramid_pred(v: tuple[int, int]) -> list[tuple[int, int]]:
    i, j = v
    if i == 0:
        return []
    return [(i - 1, j), (i - 1, j + 1)]


def pyramid_succ(v: tuple[int, int], h: int) -> list[tuple[int, int]]:
    i, j = v
    if i == h:
        return []
    res = []
    if j - 1 >= 0:
        res.append((i + 1, j - 1))
    if j <= h - (i + 1):
        res.append((i + 1, j))
    return res


def pyramid_edges(h: int) -> list[tuple[tuple[int, int], tuple[int, int]]]:
    edges = []
    for v in pyramid_vertices(h):
        for u in pyramid_pred(v):
            edges.append((u, v))
    return edges


def pyramid_below(v: tuple[int, int]) -> set[tuple[int, int]]:
    i2, j2 = v
    out = set()
    for i1 in range(i2 + 1):
        for j1 in range(j2, j2 + (i2 - i1) + 1):
            out.add((i1, j1))
    return out


def pyramid_above(v: tuple[int, int], h: int) -> set[tuple[int, int]]:
    i1, j1 = v
    out = set()
    for i2 in range(i1, h + 1):
        lo = max(0, j1 - (i2 - i1))
        hi = min(h - i2, j1)
        for j2 in range(lo, hi + 1):
            out.add((i2, j2))
    return out


def var_map(h: int) -> tuple[dict[tuple[int, int], tuple[int, int]], int]:
    verts = pyramid_vertices(h)
    vmap: dict[tuple[int, int], tuple[int, int]] = {}
    idx = 1
    for v in verts:
        vmap[v] = (idx, idx + 1)  # (a_v, b_v)
        idx += 2
    return vmap, idx - 1


def build_f_sub(h: int) -> tuple[list[frozenset[int]], list[frozenset[int]], list[frozenset[int]], dict[tuple[int, int], tuple[int, int]]]:
    vmap, _ = var_map(h)
    core: list[frozenset[int]] = []
    omega_plus: list[frozenset[int]] = []
    for v in pyramid_vertices(h):
        av, bv = vmap[v]
        preds = pyramid_pred(v)
        if not preds:
            core.append(frozenset([av, bv]))
        else:
            u, w = preds
            au, bu = vmap[u]
            aw, bw = vmap[w]
            lu = frozenset([au, -bu, av])
            rw = frozenset([aw, -bw, av])
            mv = frozenset([-au, -aw, av, bv])
            omega_plus.append(lu)
            omega_plus.append(rw)
            core.append(lu)
            core.append(rw)
            core.append(mv)
    az, bz = vmap[(h, 0)]
    full = list(core) + [frozenset([-az]), frozenset([-bz])]
    return full, core, omega_plus, vmap


def resolve(c1: frozenset[int], c2: frozenset[int], pivot: int) -> frozenset[int]:
    assert pivot > 0
    if pivot in c1 and -pivot in c2:
        res = (c1 - {pivot}) | (c2 - {-pivot})
    elif -pivot in c1 and pivot in c2:
        res = (c1 - {-pivot}) | (c2 - {pivot})
    else:
        raise AssertionError(f"Cannot resolve {c1} and {c2} on {pivot}")
    for lit in res:
        if -lit in res:
            raise AssertionError(f"Tautological resolvent {res}")
    return res


def apply_partial(clauses: list[frozenset[int]], assign: dict[int, int]) -> list[frozenset[int]]:
    out = []
    for cl in clauses:
        sat = False
        new_lits = []
        for lit in cl:
            var = abs(lit)
            if var in assign:
                val = assign[var] if lit > 0 else (1 - assign[var])
                if val == 1:
                    sat = True
                    break
            else:
                new_lits.append(lit)
        if not sat:
            out.append(frozenset(new_lits))
    return out


# ---------------------------------------------------------------------------
# Suite 1: Theorem 1 — Exact whd(F_sub(Pi_h)) = 2 for h = 1..8
# ---------------------------------------------------------------------------

def suite_1_theorem_1() -> None:
    for h in range(1, 9):
        full, core, omega_plus, vmap = build_f_sub(h)
        nv = (h + 1) * (h + 2)
        expected_m = (3 * h * h + 5 * h) // 2 + 3
        assert len(vmap) * 2 == nv
        assert len(full) == expected_m, f"Clause count mismatch at h={h}"
        full_set = set(full)

        # Verify explicit 2-resolution derivation of {a_v, b_v} and final bot
        derived: dict[tuple[int, int], frozenset[int]] = {}
        max_min_parent = 0
        for v in pyramid_vertices(h):
            av, bv = vmap[v]
            preds = pyramid_pred(v)
            if not preds:
                cl = frozenset([av, bv])
                assert cl in full_set
                derived[v] = cl
            else:
                u, w = preds
                au, bu = vmap[u]
                aw, bw = vmap[w]
                du = derived[u]
                dw = derived[w]
                lu = frozenset([au, -bu, av])
                rw = frozenset([aw, -bw, av])
                mv = frozenset([-au, -aw, av, bv])
                assert lu in full_set and rw in full_set and mv in full_set

                step1 = resolve(du, lu, bu)
                max_min_parent = max(max_min_parent, min(len(du), len(lu)))
                assert step1 == frozenset([au, av])

                step2 = resolve(dw, rw, bw)
                max_min_parent = max(max_min_parent, min(len(dw), len(rw)))
                assert step2 == frozenset([aw, av])

                step3 = resolve(mv, step1, au)
                max_min_parent = max(max_min_parent, min(len(mv), len(step1)))
                assert step3 == frozenset([-aw, av, bv])

                step4 = resolve(step3, step2, aw)
                max_min_parent = max(max_min_parent, min(len(step3), len(step2)))
                assert step4 == frozenset([av, bv])
                derived[v] = step4

        az, bz = vmap[(h, 0)]
        dz = derived[(h, 0)]
        za = frozenset([-az])
        zb = frozenset([-bz])
        assert za in full_set and zb in full_set
        s5 = resolve(dz, za, az)
        max_min_parent = max(max_min_parent, min(len(dz), len(za)))
        assert s5 == frozenset([bz])
        s6 = resolve(s5, zb, bz)
        max_min_parent = max(max_min_parent, min(len(s5), len(zb)))
        assert s6 == frozenset()
        assert max_min_parent == 2

        # Verify whd >= 2 via phi_0 = {a_z: 0, b_z: 0}
        f_prime = apply_partial(full, {az: 0, bz: 0})
        min_len = min(len(c) for c in f_prime)
        assert min_len == 2, f"Expected min clause length 2 in phi_0 * F_sub(Pi_{h}), got {min_len}"

        # Also verify core is SAT via all-ones assignment
        all_ones = {var: 1 for var in range(1, nv + 1)}
        assert apply_partial(core, all_ones) == []

    print("Suite 1 PASS: Theorem 1 verified exactly (whd(F_sub(Pi_h)) = 2 for h = 1..8).")


# ---------------------------------------------------------------------------
# Suite 2: Theorem 2 & Lemma 3.1 — Semantic equivalences and cleanliness
# ---------------------------------------------------------------------------

def eval_clause(cl: frozenset[int], bits: int) -> bool:
    for lit in cl:
        v = abs(lit) - 1
        val = (bits >> v) & 1
        if (lit > 0 and val == 1) or (lit < 0 and val == 0):
            return True
    return False


def models_of(clauses: list[frozenset[int]], nv: int) -> list[int]:
    out = []
    for mask in range(1 << nv):
        ok = True
        for cl in clauses:
            if not eval_clause(cl, mask):
                ok = False
                break
        if ok:
            out.append(mask)
    return out


def suite_2_theorem_2_and_lemma_3_1() -> None:
    # (a) Exhaustive 64-assignment truth-table check of Lemma 3.1(3)
    # vars: 1=a_u, 2=b_u, 3=a_w, 4=b_w, 5=a_r, 6=b_r
    lu = frozenset([1, -2, 5])
    rw = frozenset([3, -4, 5])
    mr = frozenset([-1, -3, 5, 6])
    peb_or2 = [
        frozenset([-1, -3, 5, 6]),
        frozenset([-1, -4, 5, 6]),
        frozenset([-2, -3, 5, 6]),
        frozenset([-2, -4, 5, 6]),
    ]
    lhs_models = set(models_of([lu, rw, mr], 6))
    rhs_models = set(models_of([lu, rw] + peb_or2, 6))
    assert lhs_models == rhs_models, "Lemma 3.1(3) equivalence failed"

    # (b) Verify psi_B^clean in Omega^+ for all 2^6 = 64 subsets B of V(Pi_2)
    _, _, omega_plus_2, vmap2 = build_f_sub(2)
    verts2 = pyramid_vertices(2)
    for bmask in range(1 << len(verts2)):
        assign = 0
        for idx, v in enumerate(verts2):
            av, bv = vmap2[v]
            if not ((bmask >> idx) & 1):  # v not in B => (1, 1)
                assign |= (1 << (av - 1)) | (1 << (bv - 1))
        for cl in omega_plus_2:
            assert eval_clause(cl, assign), f"psi_B^clean failed Omega^+ for bmask={bmask}"

    # (c) Verify Theorem 2 sink-weakening W_z preserves entailment on Pi_1 and Pi_2
    def weaken_z(cset: list[frozenset[int]], az: int, bz: int) -> list[frozenset[int]]:
        out = []
        for cl in cset:
            if -az not in cl and -bz not in cl:
                out.append(cl | {az, bz})
        return out

    def clause_sat_bitmask(cl: frozenset[int], nv: int) -> int:
        bm = 0
        for mask in range(1 << nv):
            if eval_clause(cl, mask):
                bm |= (1 << mask)
        return bm

    # Pi_1 (6 vars, 2^6 = 64 assignments)
    full1, _, _, vmap1 = build_f_sub(1)
    az1, bz1 = vmap1[(1, 0)]
    nv1 = 6
    base_clauses_1 = list(full1) + [
        frozenset([1, 5]), frozenset([3, 5]), frozenset([-3, 5, 6]),
        frozenset([5, 6]), frozenset([6]), frozenset([-1, -3]),
        frozenset([1, -2]), frozenset([3, -4]),
    ]
    all_mask_1 = (1 << (1 << nv1)) - 1
    sat1 = {cl: clause_sat_bitmask(cl, nv1) for cl in base_clauses_1}
    wsat1: dict[frozenset[int], int] = {}
    for cl in base_clauses_1:
        w = weaken_z([cl], az1, bz1)
        wsat1[cl] = clause_sat_bitmask(w[0], nv1) if w else all_mask_1

    pairs_checked_1 = 0
    for i in range(len(base_clauses_1)):
        for j in range(i + 1, len(base_clauses_1)):
            c1, c2 = base_clauses_1[i], base_clauses_1[j]
            m_c = sat1[c1] & sat1[c2]
            m_wc = wsat1[c1] & wsat1[c2]
            for d_cl in base_clauses_1:
                if (m_c & ~sat1[d_cl]) == 0:
                    assert (m_wc & ~wsat1[d_cl]) == 0
                    pairs_checked_1 += 1
    assert pairs_checked_1 > 0
    m_wfull1 = all_mask_1
    for cl in full1:
        m_wfull1 &= wsat1[cl]
    assert (m_wfull1 & ~clause_sat_bitmask(frozenset([az1, bz1]), nv1)) == 0

    # Pi_2 (12 vars, 2^12 = 4096 assignments)
    full2, _, _, vmap2 = build_f_sub(2)
    az2, bz2 = vmap2[(2, 0)]
    nv2 = 12
    a10, b10 = vmap2[(1, 0)]
    a11, b11 = vmap2[(1, 1)]
    base_clauses_2 = list(full2) + [
        frozenset([a10, b10]),
        frozenset([a11, b11]),
        frozenset([a10, az2]),
        frozenset([a11, az2]),
        frozenset([-a11, az2, bz2]),
        frozenset([az2, bz2]),
        frozenset([bz2]),
        frozenset([-a10, -a11]),
    ]
    all_mask_2 = (1 << (1 << nv2)) - 1
    sat2 = {cl: clause_sat_bitmask(cl, nv2) for cl in base_clauses_2}
    wsat2: dict[frozenset[int], int] = {}
    for cl in base_clauses_2:
        w = weaken_z([cl], az2, bz2)
        wsat2[cl] = clause_sat_bitmask(w[0], nv2) if w else all_mask_2

    pairs_checked_2 = 0
    for i in range(len(base_clauses_2)):
        for j in range(i + 1, len(base_clauses_2)):
            c1, c2 = base_clauses_2[i], base_clauses_2[j]
            m_c = sat2[c1] & sat2[c2]
            m_wc = wsat2[c1] & wsat2[c2]
            for d_cl in base_clauses_2:
                if (m_c & ~sat2[d_cl]) == 0:
                    assert (m_wc & ~wsat2[d_cl]) == 0
                    pairs_checked_2 += 1
    assert pairs_checked_2 > 0
    m_wfull2 = all_mask_2
    for cl in full2:
        m_wfull2 &= wsat2[cl]
    assert (m_wfull2 & ~clause_sat_bitmask(frozenset([az2, bz2]), nv2)) == 0

    print(
        f"Suite 2 PASS: Lemma 3.1(1,3) & Theorem 2 verified "
        f"(64/64 M_r models, 64/64 psi_B^clean in Omega^+, "
        f"{pairs_checked_1} Pi_1 & {pairs_checked_2} Pi_2 W_z entailment checks)."
    )


# ---------------------------------------------------------------------------
# Suite 3: Lemma 4.1 — Disjointness & Separation of Congruence Classes on Pi_1..Pi_12
# ---------------------------------------------------------------------------

def mention_zone(v: tuple[int, int]) -> set[tuple[int, int]]:
    return {v} | set(pyramid_pred(v))


def mod_zone(v: tuple[int, int], h: int) -> set[tuple[int, int]]:
    mv = mention_zone(v)
    res = set(mv)
    for x in mv:
        res.update(pyramid_pred(x))
        res.update(pyramid_succ(x, h))
    return res


def suite_3_lemma_4_1() -> None:
    total_pairs = 0
    total_sep = 0
    for h in range(1, 13):
        verts = pyramid_vertices(h)
        z = (h, 0)
        # Check coordinate box containment for every vertex
        for v in verts:
            i, j = v
            nz = mod_zone(v, h)
            for (i2, j2) in nz:
                assert i - 2 <= i2 <= i + 1, f"Level box violated at h={h}, v={v}, x={(i2, j2)}"
                assert j - 1 <= j2 <= j + 2, f"Col box violated at h={h}, v={v}, x={(i2, j2)}"

        # Check all 16 congruence classes (i mod 4, j mod 4)
        classes: dict[tuple[int, int], list[tuple[int, int]]] = {}
        for v in verts:
            if v == z:
                continue
            classes.setdefault((v[0] % 4, v[1] % 4), []).append(v)

        for key, cls in classes.items():
            # Pairwise disjointness of N_mod(v)
            zones = {v: mod_zone(v, h) for v in cls}
            for idx1 in range(len(cls)):
                for idx2 in range(idx1 + 1, len(cls)):
                    v1, v2 = cls[idx1], cls[idx2]
                    assert zones[v1].isdisjoint(zones[v2]), f"Overlap at h={h}, {v1}, {v2}"
                    total_pairs += 1

            # Separation: for every r in cls, every v in cls\{r} with level(v) <= level(r)
            # has N_mod(v) cap above(r) = empty (since any chain B with r in below(bot(B))
            # satisfies B subseteq above(r))
            for r in cls:
                abv_r = pyramid_above(r, h)
                for v in cls:
                    if v != r and v[0] <= r[0]:
                        assert zones[v].isdisjoint(abv_r), f"Separation failed at h={h}, r={r}, v={v}"
                        total_sep += 1

    print(
        f"Suite 3 PASS: Lemma 4.1 verified exhaustively on Pi_1..Pi_12 "
        f"({total_pairs} disjointness pairs, {total_sep} separation pairs)."
    )


# ---------------------------------------------------------------------------
# Suite 4: Lemma 4.2 & Theorem 4 — Exact P_{Omega^+}^{min}(C) on Pi_1 and Pi_2
# ---------------------------------------------------------------------------

def all_chains(h: int) -> list[tuple[tuple[int, int], ...]]:
    verts = pyramid_vertices(h)
    below_map = {v: pyramid_below(v) for v in verts}
    chains: list[tuple[tuple[int, int], ...]] = []
    # Build chains ordered from bottom to top (increasing level)
    ordered = sorted(verts, key=lambda x: (x[0], x[1]))

    def backtrack(idx: int, cur: list[tuple[int, int]]) -> None:
        if cur:
            chains.append(tuple(cur))
        for nxt in range(idx, len(ordered)):
            v = ordered[nxt]
            if not cur or (v[0] > cur[-1][0] and cur[-1] in below_map[v]):
                cur.append(v)
                backtrack(nxt + 1, cur)
                cur.pop()

    backtrack(0, [])
    return chains


def lpp_of_chain(chain: tuple[tuple[int, int], ...], h: int) -> set[tuple[int, int]]:
    # chain is ordered bottom-to-top
    bot = chain[0]
    bset = set(chain)
    res = pyramid_below(bot) - {bot}
    # For consecutive chain elements b_k < b_{k+1}, vertices on paths via chain
    # between b_k and b_{k+1} are above(b_k) cap below(b_{k+1})
    for k in range(len(chain) - 1):
        seg = pyramid_above(chain[k], h) & pyramid_below(chain[k + 1])
        res.update(seg - bset)
    return res


def compute_induced_min(
    cset: list[frozenset[int]],
    h: int,
    omega_models: list[int],
    vmap: dict[tuple[int, int], tuple[int, int]],
) -> list[tuple[tuple[tuple[int, int], ...], frozenset[tuple[int, int]], frozenset[tuple[int, int]]]]:
    """
    Computes exact P_{Omega^+}^{min}(C) by brute-force over all omega_models.
    Returns list of (B_chain, W_frozenset, S_frozenset).
    """
    verts = pyramid_vertices(h)
    # Filter omega_models satisfying C
    c_models = [m for m in omega_models if all(eval_clause(cl, m) for cl in cset)]
    # Precompute truth bit of each vertex (a_v or b_v) on each model in c_models
    v_true_mask: dict[tuple[int, int], int] = {}
    for v in verts:
        av, bv = vmap[v]
        am = 1 << (av - 1)
        bm = 1 << (bv - 1)
        bits = 0
        for idx, m in enumerate(c_models):
            if (m & am) or (m & bm):
                bits |= (1 << idx)
        v_true_mask[v] = bits
    all_c_mask = (1 << len(c_models)) - 1

    def entails(b_tup: tuple[tuple[int, int], ...], s_set: set[tuple[int, int]]) -> bool:
        # C U blacktruth(S) |=_{Omega^+} cl(B) iff every model in c_models that
        # makes all s in S true ALSO makes at least one b in B true.
        active = all_c_mask
        for s in s_set:
            active &= v_true_mask[s]
            if active == 0:
                return True
        b_union = 0
        for b in b_tup:
            b_union |= v_true_mask[b]
        return (active & ~b_union) == 0

    induced: list[tuple[tuple[tuple[int, int], ...], frozenset[tuple[int, int]], frozenset[tuple[int, int]]]] = []
    chains = all_chains(h)
    for b_tup in chains:
        bset = set(b_tup)
        rem = [v for v in verts if v not in bset]
        # Find all inclusion-minimal S subseteq rem with entails(b_tup, S)
        # AND check B-minimality for each such S
        minimal_s: list[set[tuple[int, int]]] = []
        for rsize in range(len(rem) + 1):
            for comb in itertools.combinations(rem, rsize):
                sset = set(comb)
                if any(ms.issubset(sset) for ms in minimal_s):
                    continue
                if entails(b_tup, sset):
                    minimal_s.append(sset)
        lpp_b = lpp_of_chain(b_tup, h)
        for sset in minimal_s:
            # Check Condition 3: no strict B' subsetneq B satisfies entails(B', sset)
            b_min = True
            for k in range(len(b_tup)):
                b_sub = b_tup[:k] + b_tup[k + 1:]
                if not b_sub:
                    # B' = empty requires active == 0, impossible since 1_all in c_models
                    continue
                if entails(b_sub, sset):
                    b_min = False
                    break
            if b_min:
                wset = frozenset(sset & lpp_b)
                induced.append((b_tup, wset, frozenset(sset)))
    return induced


def suite_4_lemma_4_2_and_theorem_4() -> None:
    for h in (1, 2):
        _, core, omega_plus, vmap = build_f_sub(h)
        nv = (h + 1) * (h + 2)
        omega_models = models_of(omega_plus, nv)
        core_models = set(models_of(core, nv))

        # Construct deterministic core-entailed test clause-sets C of sizes 0..4
        # including axioms and derived resolvents
        derived_clauses = list(core)
        # Add genuine resolvents of core clauses
        for i in range(len(core)):
            for j in range(i + 1, len(core)):
                c1, c2 = core[i], core[j]
                clashes = [abs(l) for l in c1 if -l in c2]
                if len(clashes) == 1:
                    res = resolve(c1, c2, clashes[0])
                    if res not in derived_clauses:
                        derived_clauses.append(res)
        # Verify every clause in derived_clauses is entailed by core
        for cl in derived_clauses:
            assert all(eval_clause(cl, m) for m in core_models)

        test_sets: list[list[frozenset[int]]] = [[]]
        # All 1-clause sets from core
        for cl in core:
            test_sets.append([cl])
        # Deterministic 2-clause and 3-clause sets (including multi-clause resolvent sets)
        step = max(1, len(derived_clauses) // 8)
        sample = derived_clauses[::step][:10]
        for i in range(len(sample)):
            for j in range(i + 1, len(sample)):
                test_sets.append([sample[i], sample[j]])
        for i in range(0, min(len(sample), 6)):
            for j in range(i + 1, min(len(sample), 6)):
                for k in range(j + 1, min(len(sample), 6)):
                    test_sets.append([sample[i], sample[j], sample[k]])

        max_r = 0
        checks_4_2 = 0
        checks_claim_a = 0
        checks_claim_a_nonempty = 0
        checks_claim_b = 0
        verts = pyramid_vertices(h)
        for cset in test_sets:
            induced = compute_induced_min(cset, h, omega_models, vmap)
            r_set: set[tuple[int, int]] = set()
            for b_tup, wset, sset in induced:
                bot = b_tup[0]
                r_set.add(bot)
                below_bot = pyramid_below(bot)
                chargeable: list[tuple[int, int]] = [bot]
                for w in sorted(wset):
                    if w in below_bot:
                        r_set.add(w)
                        chargeable.append(w)

                # Verify Lemma 4.2(1): every r in S has -a_r in some clause of C
                for r in sset:
                    ar, _ = vmap[r]
                    assert any(-ar in cl for cl in cset), f"Lemma 4.2(1) failed for r={r}"
                    checks_4_2 += 1

                # Verify Lemma 4.2(2): bot(B) has some variable in M(bot(B)) mentioned in C
                m_bot = mention_zone(bot)
                m_vars = {var for x in m_bot for var in vmap[x]}
                assert any(any(abs(l) in m_vars for l in cl) for cl in cset), (
                    f"Lemma 4.2(2) failed for bot={bot}"
                )
                checks_4_2 += 1

                # Verify Claim A & Claim B directly for every chargeable vertex r of [B]W:
                # let C_1 = {C in Cset : C mentions no variable of M(r)}, so r not in N_M(C_1).
                # Claim A asserts unconditionally that C_1 U blacktruth(S) does NOT entail cl(B)
                # over Omega^+ (so best_mask >= 0 must exist); Claim B asserts |Z(phi_1)| <= |C_1|
                # for a maximal-in-a witness phi_1.
                bset = set(b_tup)
                bs_models = [
                    m for m in omega_models
                    if all(
                        ((m >> (vmap[s][0] - 1)) & 1) or ((m >> (vmap[s][1] - 1)) & 1)
                        for s in sset
                    )
                    and not any(
                        ((m >> (vmap[b][0] - 1)) & 1) or ((m >> (vmap[b][1] - 1)) & 1)
                        for b in bset
                    )
                ]
                non_b_verts = [y for y in verts if y not in bset]
                for r in chargeable:
                    mr_vars = {var for x in mention_zone(r) for var in vmap[x]}
                    c1 = [cl for cl in cset if not any(abs(l) in mr_vars for l in cl)]
                    best_count = -1
                    best_mask = -1
                    for m in bs_models:
                        if not all(eval_clause(cl, m) for cl in c1):
                            continue
                        cnt = sum(1 for y in non_b_verts if (m >> (vmap[y][0] - 1)) & 1)
                        if cnt > best_count:
                            best_count = cnt
                            best_mask = m
                    # Direct unconditional Claim A check
                    assert best_mask >= 0, (
                        f"Claim A failed at h={h}, r={r}, B={b_tup}, S={sset}, C_1={c1}"
                    )
                    checks_claim_a += 1
                    if c1:
                        checks_claim_a_nonempty += 1
                    # Direct Claim B check on the maximal-in-a witness
                    z_size = len(non_b_verts) - best_count
                    assert z_size <= len(c1), (
                        f"Claim B failed at h={h}, r={r}: |Z|={z_size} > |C_1|={len(c1)}"
                    )
                    checks_claim_b += 1

            s = len(cset)
            if s == 0:
                assert len(r_set) == 0
            assert len(r_set) <= 16 * s * s + 1, f"Theorem 4 violated: |R|={len(r_set)}, s={s}"
            if len(r_set) > max_r:
                max_r = len(r_set)

        assert checks_claim_a > 0 and checks_claim_a_nonempty > 0
        assert checks_claim_b == checks_claim_a
        print(
            f"Suite 4 (Pi_{h}) PASS: {len(test_sets)} clause-sets checked, "
            f"max |R(C)|={max_r}, {checks_4_2} Lemma 4.2 checks, "
            f"{checks_claim_a} Claim A ({checks_claim_a_nonempty} nonempty C_1) & "
            f"{checks_claim_b} Claim B checks."
        )


# ---------------------------------------------------------------------------
# Suite 5: Exact Integer Arithmetic of Final Lower Bound
# ---------------------------------------------------------------------------

def suite_5_final_arithmetic() -> None:
    # From (h + 2) / 27 <= 32 * s^2 + 6, equivalently h + 2 <= 864 * s^2 + 162.
    # For every k >= 1, setting h = 864 * k^2 + 160 gives h + 2 = 864 * k^2 + 162,
    # so s <= k - 1 would force 864 * (k - 1)^2 + 162 >= 864 * k^2 + 162, contradiction.
    for k in range(1, 51):
        h = 864 * k * k + 160
        assert h >= 161
        assert 27 * (32 * (k - 1) * (k - 1) + 6) < h + 2
        assert 27 * (32 * k * k + 6) == h + 2
        # Check exact variable and clause counts are integers
        n = (h + 1) * (h + 2)
        m_num = 3 * h * h + 5 * h
        assert m_num % 2 == 0
        m = m_num // 2 + 3
        assert n > 0 and m > 0
    print("Suite 5 PASS: Exact integer bound verified for k = 1..50 (h = 864 k^2 + 160).")


def main() -> int:
    suite_1_theorem_1()
    suite_2_theorem_2_and_lemma_3_1()
    suite_3_lemma_4_1()
    suite_4_lemma_4_2_and_theorem_4()
    suite_5_final_arithmetic()
    print("ALL 5 SUITES PASSED")
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
