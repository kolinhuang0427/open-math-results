#!/usr/bin/env python3
"""Deterministic, zero-float verification of all theorems in PROOF.md for
schwerdtfeger-1403.6165-noconstants-connectivity:
  Suite 1: Exhaustive census of all 255 non-empty 3-ary relations (79 permutation classes)
           confirming Row 1 = {R_NAE, R_2} and Row 2 = {R_2a, ~R_2a, R_2b, ~R_2b}.
  Suite 2: Stage 1 + Stage 2 verification of Conn_ni({R_NAE}) PSPACE-completeness.
  Suite 3: Stage 1 + Stage 2 verification of Conn_ni({R_2}) PSPACE-completeness.
  Suite 4: 1-in-3 SAT -> ~Conn_ni({R}) verification for all 4 Row 2 classes
           (R_2a, ~R_2a, R_2b, ~R_2b).
"""

from collections import deque
import itertools


# ==============================================================================
# Shared graph & CNF helpers
# ==============================================================================

def bfs_components(solutions_set, nvars):
    """Exact connected components on {0,1}^nvars induced by solutions_set."""
    seen = set()
    comps = []
    for sol in sorted(solutions_set):
        if sol in seen:
            continue
        comp = []
        q = deque([sol])
        seen.add(sol)
        while q:
            u = q.popleft()
            comp.append(u)
            for i in range(nvars):
                v = u ^ (1 << i)
                if v in solutions_set and v not in seen:
                    seen.add(v)
                    q.append(v)
        comps.append(sorted(comp))
    return comps


def fmt_rel(R, k):
    return "{" + ",".join(format(a, f"0{k}b")[::-1] for a in sorted(R)) + "}"


# ==============================================================================
# Suite 1: Exhaustive 3-ary Classification Census
# ==============================================================================

def _is_closed(R_set, k, op, arity):
    if arity == 2:
        for a in R_set:
            for b in R_set:
                res = 0
                for i in range(k):
                    res |= (op((a >> i) & 1, (b >> i) & 1) << i)
                if res not in R_set:
                    return False
        return True
    Rlist = list(R_set)
    for a in Rlist:
        for b in Rlist:
            for c in Rlist:
                res = 0
                for i in range(k):
                    res |= (op((a >> i) & 1, (b >> i) & 1, (c >> i) & 1) << i)
                if res not in R_set:
                    return False
    return True


def is_bijunctive(R, k):
    return _is_closed(set(R), k, lambda x, y, z: (x & y) | (y & z) | (z & x), 3)


def is_horn(R, k):
    return _is_closed(set(R), k, lambda x, y: x & y, 2)


def is_dual_horn(R, k):
    return _is_closed(set(R), k, lambda x, y: x | y, 2)


def is_affine(R, k):
    return _is_closed(set(R), k, lambda x, y, z: x ^ y ^ z, 3)


def is_ihsb_minus(R, k):
    return _is_closed(set(R), k, lambda x, y, z: x & (y | z), 3)


def is_ihsb_plus(R, k):
    return _is_closed(set(R), k, lambda x, y, z: x | (y & z), 3)


def is_componentwise(R, k, prop):
    return all(prop(c, k) for c in bfs_components(set(R), k))


def all_identifications(R, k):
    results = []
    Rset = set(R)

    def gen(idx, ng, assign):
        if idx == k:
            Rp = []
            for ap in range(1 << ng):
                full = 0
                for j in range(k):
                    full |= (((ap >> assign[j]) & 1) << j)
                if full in Rset:
                    Rp.append(ap)
            results.append((tuple(Rp), ng))
            return
        for g in range(ng):
            gen(idx + 1, ng, assign + [g])
        gen(idx + 1, ng + 1, assign + [ng])

    gen(0, 0, [])
    return list(set(results))


def is_or_free(R, k):
    if k < 2:
        return True
    Rset = set(R)
    for i, j in itertools.permutations(range(k), 2):
        others = [p for p in range(k) if p not in (i, j)]
        for cm in range(1 << len(others)):
            sub = set()
            for bi in (0, 1):
                for bj in (0, 1):
                    v = (bi << i) | (bj << j)
                    for idx, p in enumerate(others):
                        v |= (((cm >> idx) & 1) << p)
                    if v in Rset:
                        sub.add((bi << 1) | bj)
            if sub == {1, 2, 3}:
                return False
    return True


def is_nand_free(R, k):
    if k < 2:
        return True
    Rset = set(R)
    for i, j in itertools.permutations(range(k), 2):
        others = [p for p in range(k) if p not in (i, j)]
        for cm in range(1 << len(others)):
            sub = set()
            for bi in (0, 1):
                for bj in (0, 1):
                    v = (bi << i) | (bj << j)
                    for idx, p in enumerate(others):
                        v |= (((cm >> idx) & 1) << p)
                    if v in Rset:
                        sub.add((bi << 1) | bj)
            if sub == {0, 1, 2}:
                return False
    return True


def classify_rel(R, k):
    Rset = set(R)
    v0 = 0 in Rset
    v1 = ((1 << k) - 1) in Rset
    comp = all((((1 << k) - 1) ^ a) in Rset for a in Rset)
    schaefer = is_bijunctive(R, k) or is_horn(R, k) or is_dual_horn(R, k) or is_affine(R, k)
    idents = all_identifications(R, k)
    strict_idents = [(Rp, kp) for Rp, kp in idents if kp < k]

    safely_or_free = all(is_or_free(Rp, kp) for Rp, kp in idents)
    safely_nand_free = all(is_nand_free(Rp, kp) for Rp, kp in idents)
    safely_cbij = all(is_componentwise(Rp, kp, is_bijunctive) for Rp, kp in idents)
    safely_cihsbm = all(is_componentwise(Rp, kp, is_ihsb_minus) for Rp, kp in idents)
    safely_cihsbp = all(is_componentwise(Rp, kp, is_ihsb_plus) for Rp, kp in idents)

    safely_tight = safely_cbij or safely_or_free or safely_nand_free
    nc_cpss = (v0 or v1 or schaefer) and (
        safely_cbij or safely_cihsbm or safely_cihsbp or is_affine(R, k)
    )

    def q_type(prop):
        if not (v0 and v1):
            return False
        if all(is_componentwise(Rp, kp, prop) for Rp, kp in idents):
            return True
        if any(((1 << k) - 1) in c for c in bfs_components(Rset, k) if 0 in c):
            return False
        return all(is_componentwise(Rp, kp, prop) for Rp, kp in strict_idents)

    q_affine = (v0 and v1) and (
        is_affine(R, k)
        or (
            all(((1 << k) - 1) not in c for c in bfs_components(Rset, k) if 0 in c)
            and all(is_affine(Rp, kp) for Rp, kp in strict_idents)
        )
    )
    q_disc = q_type(is_bijunctive) or q_type(is_ihsb_minus) or q_type(is_ihsb_plus) or q_affine

    return {
        "v0": v0, "v1": v1, "comp": comp, "star": v0 or v1 or comp,
        "schaefer": schaefer, "safely_tight": safely_tight,
        "nc_cpss": nc_cpss, "q_disc": q_disc,
    }


def canon_perm(R, k):
    best = None
    for perm in itertools.permutations(range(k)):
        Rp = []
        for a in R:
            b = 0
            for idx, p in enumerate(perm):
                b |= (((a >> p) & 1) << idx)
            Rp.append(b)
        t = tuple(sorted(Rp))
        if best is None or t < best:
            best = t
    return best


def dual_rel(R, k):
    full = (1 << k) - 1
    return tuple(sorted(full ^ a for a in R))


def run_suite1():
    print("Suite 1: Exhaustive census of 3-ary Boolean relations...")
    seen = set()
    row1, row2 = [], []
    for mask in range(1, 256):
        R = tuple(a for a in range(8) if (mask >> a) & 1)
        c = canon_perm(R, 3)
        if c in seen:
            continue
        seen.add(c)
        info = classify_rel(c, 3)
        if not info["safely_tight"] and not info["q_disc"] and info["star"]:
            row1.append(c)
        elif info["safely_tight"] and info["star"] and not info["schaefer"] and not info["q_disc"] and not info["nc_cpss"]:
            row2.append(c)

    assert len(seen) == 79, f"Expected 79 canonical 3-ary relations, got {len(seen)}"
    exp_nae = canon_perm(tuple(a for a in range(8) if a not in (0, 7)), 3)
    exp_r2 = canon_perm(tuple(a for a in range(8) if a not in (1, 6)), 3)
    exp_r2a = canon_perm(tuple(a for a in range(8) if a not in (4, 7)), 3)
    exp_r2b = canon_perm(tuple(a for a in range(8) if a not in (1, 6, 7)), 3)

    assert set(row1) == {exp_nae, exp_r2}, f"Unexpected Row 1: {row1}"
    assert set(row2) == {exp_r2a, canon_perm(dual_rel(exp_r2a, 3), 3),
                         exp_r2b, canon_perm(dual_rel(exp_r2b, 3), 3)}, f"Unexpected Row 2: {row2}"
    print(f"  PASS Suite 1: 79 canonical 3-ary classes; Row 1={len(row1)} ({{R_NAE, R_2}}), Row 2={len(row2)} ({{R_2a, ~R_2a, R_2b, ~R_2b}}).")


# ==============================================================================
# Stage 1 (Lemma 1)
# ==============================================================================

def stage1_reduce(n, clauses_3cnf, s_bits, t_bits):
    assert len(s_bits) == n and len(t_bits) == n and s_bits != t_bits

    def flip_lit(lit):
        v = abs(lit)
        sign = 1 if lit > 0 else -1
        if s_bits[v - 1] == 1:
            sign = -sign
        return sign * v

    t_prime = [t_bits[i] ^ s_bits[i] for i in range(n)]
    I_set = [i + 1 for i in range(n) if t_prime[i] == 0]
    J_set = [i + 1 for i in range(n) if t_prime[i] == 1]
    assert len(J_set) >= 1

    p, q, next_v = n + 1, n + 2, n + 3
    c2, c3_ppn, c3_nnp = [], [], []
    c2.append((p, q))
    for j in J_set:
        c2.append((j, p))
    for i in I_set:
        c3_nnp.append((p, i, q))

    for cl in clauses_3cnf:
        # Collapse duplicates, skip tautologies
        dedup = []
        lset = set()
        taut = False
        for lit in cl:
            fl = flip_lit(lit)
            if -fl in lset:
                taut = True
                break
            if fl not in lset:
                lset.add(fl)
                dedup.append(fl)
        if taut:
            continue
        neg_idx = next(idx for idx, l in enumerate(dedup) if l < 0)
        dedup[0], dedup[neg_idx] = dedup[neg_idx], dedup[0]
        if len(dedup) == 1:
            c2.append((p, abs(dedup[0])))
        elif len(dedup) == 2:
            l0, l1 = dedup
            v1 = next_v; next_v += 1
            c3_ppn.append((p, v1, abs(l0)))
            if l1 > 0:
                c3_ppn.append((l1, p, v1))
            else:
                c3_nnp.append((v1, abs(l1), p))
        else:
            assert len(dedup) == 3
            l0, l1, l2 = dedup
            v1, v2 = next_v, next_v + 1
            next_v += 2
            c3_ppn.append((p, v1, abs(l0)))
            if l1 > 0:
                c3_ppn.append((l1, v2, v1))
            else:
                c3_nnp.append((v1, abs(l1), v2))
            if l2 > 0:
                c3_ppn.append((l2, p, v2))
            else:
                c3_nnp.append((v2, abs(l2), p))

    N = next_v - 1
    return N, c2, c3_ppn, c3_nnp


def eval_cnf_solutions(clauses, nvars):
    sols = set()
    for a in range(1 << nvars):
        ok = True
        for cl in clauses:
            if not any(((a >> (abs(l) - 1)) & 1) == (1 if l > 0 else 0) for l in cl):
                ok = False
                break
        if ok:
            sols.add(a)
    return sols


def eval_rel_solutions(M, triples, allowed_set):
    sols = set()
    for a in range(1 << M):
        ok = True
        for x1, x2, x3 in triples:
            tup = (((a >> (x1 - 1)) & 1)
                   | (((a >> (x2 - 1)) & 1) << 1)
                   | (((a >> (x3 - 1)) & 1) << 2))
            if tup not in allowed_set:
                ok = False
                break
        if ok:
            sols.add(a)
    return sols


def check_structural_gadget(allowed_set, triples, n_main, n_aux, target_main_set, exp_f0, exp_f1):
    """Verify exact structural expressibility with z0=0, z1=1."""
    fibers = {}
    for xm in range(1 << n_main):
        x_bits = tuple((xm >> i) & 1 for i in range(n_main))
        ws = []
        for wm in range(1 << n_aux):
            w_bits = tuple((wm >> i) & 1 for i in range(n_aux))
            vals = x_bits + w_bits
            ok = True
            for i1, i2, i3 in triples:
                def g(idx):
                    if idx == -1: return 0
                    if idx == -2: return 1
                    return vals[idx]
                if (g(i1) | (g(i2) << 1) | (g(i3) << 2)) not in allowed_set:
                    ok = False
                    break
            if ok:
                ws.append(wm)
        fibers[x_bits] = ws
    proj = {k for k, v in fibers.items() if v}
    assert proj == target_main_set
    for k in proj:
        assert len(bfs_components(set(fibers[k]), n_aux)) == 1
    for k1 in proj:
        for k2 in proj:
            if sum(a != b for a, b in zip(k1, k2)) == 1:
                assert set(fibers[k1]) & set(fibers[k2])
    assert exp_f0 in fibers[(0,) * n_main]
    assert exp_f1 in fibers[(1,) * n_main]


# ==============================================================================
# Suite 2: R_NAE PSPACE-completeness verification
# ==============================================================================

R_NAE = {a for a in range(8) if a not in (0, 7)}


def stage2_nae(N, c2, c3_ppn, c3_nnp):
    next_v = N + 1
    w_vars = [next_v + i for i in range(len(c2))]
    next_v += len(c2)
    u_ppn = [next_v + i for i in range(len(c3_ppn))]
    next_v += len(c3_ppn)
    u_nnp = [next_v + i for i in range(len(c3_nnp))]
    next_v += len(c3_nnp)
    z0, z1 = next_v, next_v + 1
    M = next_v + 1

    triples = []
    for (a, b), w in zip(c2, w_vars):
        triples += [(a, w, z0), (w, b, z1)]
    for (a, c, b), u in zip(c3_ppn, u_ppn):
        triples += [(a, c, u), (u, b, z1)]
    for (a, b, c), u in zip(c3_nnp, u_nnp):
        triples += [(a, b, u), (u, c, z0)]
    for i in range(1, N + 1):
        triples.append((i, z0, z1))
    for t in triples:
        assert len(set(t)) == 3
    return M, triples


def run_suite2():
    print("Suite 2: Conn_ni({R_NAE}) PSPACE-completeness reduction...")
    # Structural gadget checks (0=a, 1=b, 2=c or aux; -1=z0=0, -2=z1=1)
    check_structural_gadget(R_NAE, [(0, 2, -1), (2, 1, -2)], 2, 1,
                            {(0, 0), (1, 0), (1, 1)}, 1, 0)
    check_structural_gadget(R_NAE, [(0, 2, 3), (3, 1, -2)], 3, 1,
                            {(a, b, c) for a in (0,1) for b in (0,1) for c in (0,1) if a or c or (not b)}, 1, 0)
    check_structural_gadget(R_NAE, [(0, 1, 3), (3, 2, -1)], 3, 1,
                            {(a, b, c) for a in (0,1) for b in (0,1) for c in (0,1) if (not a) or (not b) or c}, 1, 0)

    # Direct Stage 2 tests
    for label, N, c2, ppn, nnp, cl_star, exp_c in [
        ("direct_cycle_disc", 4, [(1,2),(2,3),(3,4),(4,1)], [], [], [[-2,1],[-3,2],[-4,3],[-1,4]], 2),
        ("direct_3cl_disc", 4, [(1,2),(2,1)], [(1,3,4)], [(1,4,3)], [[-2,1],[-1,2],[1,3,-4],[-1,-4,3]], 2),
        ("direct_3cl_conn", 4, [(1,2)], [(2,3,4)], [(1,3,4)], [[-2,1],[2,3,-4],[-1,-3,4]], 1),
    ]:
        assert len(bfs_components(eval_cnf_solutions(cl_star, N), N)) == exp_c
        M, triples = stage2_nae(N, c2, ppn, nnp)
        comps = bfs_components(eval_rel_solutions(M, triples, R_NAE), M)
        assert len(comps) == exp_c, f"{label}: got {len(comps)} != {exp_c}"

    # Full Stage 1 + Stage 2 tests (varying s, t, I, J)
    for label, n, cls, s, t, exp_conn in [
        ("full_disc", 2, [[-1, 2], [1, -2]], (0, 0), (1, 1), False),
        ("full_conn", 2, [[-1, 2]], (0, 0), (1, 1), True),
        ("full_flip_conn", 2, [[1, -2]], (1, 0), (1, 1), True),
        ("full_flip_disc", 2, [[1, 2], [-1, -2]], (1, 0), (0, 1), False),
    ]:
        N, c2, ppn, nnp = stage1_reduce(n, cls, s, t)
        M, triples = stage2_nae(N, c2, ppn, nnp)
        comps = bfs_components(eval_rel_solutions(M, triples, R_NAE), M)
        assert len(comps) == (1 if exp_conn else 2), f"{label}: got {len(comps)}"
    print("  PASS Suite 2: R_NAE gadgets, 3 direct Stage 2 tests, and 4 full Stage 1+2 tests passed.")


# ==============================================================================
# Suite 3: R_2 PSPACE-completeness verification
# ==============================================================================

R_2 = {a for a in range(8) if a not in (1, 6)}  # x1 in {x2, x3}


def stage2_r2(N, c2, c3_ppn, c3_nnp):
    next_v = N + 1
    u_ppn = [next_v + i for i in range(len(c3_ppn))]
    next_v += len(c3_ppn)
    u_nnp = [next_v + i for i in range(len(c3_nnp))]
    next_v += len(c3_nnp)
    z0, z1 = next_v, next_v + 1
    M = next_v + 1

    triples = []
    for (a, b) in c2:
        triples.append((a, b, z1))
    for (a, c, b), u in zip(c3_ppn, u_ppn):
        triples += [(u, a, c), (u, b, z1)]
    for (a, b, c), u in zip(c3_nnp, u_nnp):
        triples += [(u, a, b), (u, c, z0)]
    for i in range(1, N + 1):
        triples.append((i, z0, z1))
    for t in triples:
        assert len(set(t)) == 3
    return M, triples


def run_suite3():
    print("Suite 3: Conn_ni({R_2}) PSPACE-completeness reduction...")
    check_structural_gadget(R_2, [(0, 1, -2)], 2, 0, {(0, 0), (1, 0), (1, 1)}, 0, 0)
    check_structural_gadget(R_2, [(3, 0, 2), (3, 1, -2)], 3, 1,
                            {(a, b, c) for a in (0,1) for b in (0,1) for c in (0,1) if a or c or (not b)}, 0, 1)
    check_structural_gadget(R_2, [(3, 0, 1), (3, 2, -1)], 3, 1,
                            {(a, b, c) for a in (0,1) for b in (0,1) for c in (0,1) if (not a) or (not b) or c}, 0, 1)

    for label, n, cls, s, t, exp_conn in [
        ("full_disc", 2, [[-1, 2], [1, -2]], (0, 0), (1, 1), False),
        ("full_conn", 2, [[-1, 2]], (0, 0), (1, 1), True),
        ("full_flip_conn", 2, [[1, -2]], (1, 0), (1, 1), True),
        ("full_flip_disc", 2, [[1, 2], [-1, -2]], (1, 0), (0, 1), False),
    ]:
        N, c2, ppn, nnp = stage1_reduce(n, cls, s, t)
        M, triples = stage2_r2(N, c2, ppn, nnp)
        comps = bfs_components(eval_rel_solutions(M, triples, R_2), M)
        assert len(comps) == (1 if exp_conn else 2), f"{label}: got {len(comps)}"
    print("  PASS Suite 3: R_2 gadgets and 4 full Stage 1+2 tests passed.")


# ==============================================================================
# Suite 4: All Four Row 2 3-ary Relations (R_2a, ~R_2a, R_2b, ~R_2b)
# ==============================================================================

R_2A = {a for a in range(8) if a not in (4, 7)}
R_2A_DUAL = set(dual_rel(R_2A, 3))
R_2B = {a for a in range(8) if a not in (1, 6, 7)}
R_2B_DUAL = set(dual_rel(R_2B, 3))


def build_r2a_1in3(n, triples_1in3):
    t1, t2, t3, z0, one = 1, 2, 3, 4, 5
    next_v = 6
    x, w, s = {}, {}, {}
    for i in range(1, n + 1):
        x[i], w[i], s[i] = next_v, next_v + 1, next_v + 2
        next_v += 3
    cls = [
        (t1, t2, t3), (t2, t3, t1), (t3, t1, t2),
        (t1, t2, z0), (t2, t3, z0), (t3, t1, z0),
        (t3, one, t1), (t1, one, t2), (t2, one, t3),
    ]
    for i in range(1, n + 1):
        cls += [(z0, one, w[i]), (w[i], x[i], one), (s[i], w[i], one)]
    for (a, b, c) in triples_1in3:
        assert len({a, b, c}) == 3
        cls += [(w[a], w[b], w[c]), (w[b], w[c], w[a]), (w[c], w[a], w[b]), (one, x[a], s[b])]
    for t in cls:
        assert len(set(t)) == 3
    return next_v - 1, cls


def build_r2b_1in3(n, triples_1in3):
    t1, t2, t3, t4, zero = 1, 2, 3, 4, 5
    one = t1
    next_v = 6
    x, wb = {}, {}
    for i in range(1, n + 1):
        x[i], wb[i] = next_v, next_v + 1
        next_v += 2
    cls = [(t1, t2, t3), (t2, t3, t1), (t3, t1, t4), (t4, t1, t3), (zero, t3, t4)]
    for i in range(1, n + 1):
        cls += [(wb[i], one, zero), (one, x[i], wb[i])]
    for (a, b, c) in triples_1in3:
        assert len({a, b, c}) == 3
        cls += [(wb[a], x[b], x[c]), (zero, x[a], x[b]), (zero, x[a], x[c]), (zero, x[b], x[c])]
    for t in cls:
        assert len(set(t)) == 3
    return next_v - 1, cls


def run_suite4():
    print("Suite 4: Conn_ni({R}) coNP-completeness for R_2a, ~R_2a, R_2b, ~R_2b...")
    # Verify exact anchor/switch solution sets
    r2a_anc = eval_rel_solutions(3, [(1,2,3),(2,3,1),(3,1,2)], R_2A)
    assert r2a_anc == {0, 3, 5, 6} and len(bfs_components(r2a_anc, 3)) == 4
    r2a_anc_full = eval_rel_solutions(5, [
        (1,2,3),(2,3,1),(3,1,2),
        (1,2,4),(2,3,4),(3,1,4),
        (3,5,1),(1,5,2),(2,5,3),
    ], R_2A)
    # (t1,t2,t3,z0,one) -> only (0,0,0,0,0) = 0 and (0,0,0,0,1) = 16
    assert r2a_anc_full == {0, 16}

    r2b_anc = eval_rel_solutions(5, [(1,2,3),(2,3,1),(3,1,4),(4,1,3),(5,3,4)], R_2B)
    assert r2b_anc == {0, 3} and len(bfs_components(r2b_anc, 5)) == 2

    cases = [
        ("sat_3v_1c", 3, [(1, 2, 3)], True),
        ("unsat_4v_4c", 4, [(1, 2, 3), (1, 2, 4), (1, 3, 4), (2, 3, 4)], False),
        ("sat_4v_2c", 4, [(1, 2, 3), (1, 2, 4)], True),
    ]
    for name, Rset, builder in [
        ("R_2a", R_2A, build_r2a_1in3),
        ("~R_2a", R_2A_DUAL, build_r2a_1in3),
        ("R_2b", R_2B, build_r2b_1in3),
        ("~R_2b", R_2B_DUAL, build_r2b_1in3),
    ]:
        for cname, n, cl_1in3, is_sat in cases:
            M, cls = builder(n, cl_1in3)
            sols = eval_rel_solutions(M, cls, Rset)
            comps = bfs_components(sols, M)
            if is_sat:
                assert len(comps) > 1, f"{name}/{cname}: SAT must be disconnected, got {len(comps)}"
                if "2a" in name:
                    one_bit = 1 << 4
                    expected_bit = one_bit if name == "R_2a" else 0
                    iso = [c for c in comps if len(c) == 1 and (c[0] & one_bit) == expected_bit]
                    assert iso, f"{name}/{cname}: expected isolated one=1 witness component"
            else:
                assert len(comps) == 1, f"{name}/{cname}: UNSAT must be connected, got {len(comps)}"
    print("  PASS Suite 4: Anchors & SAT/UNSAT 1-in-3 reductions verified for R_2a, ~R_2a, R_2b, ~R_2b.")


if __name__ == "__main__":
    run_suite1()
    run_suite2()
    run_suite3()
    run_suite4()
    print("PASS: All 4 verification suites passed (exhaustive 3-ary census, Conn_ni(R_NAE), Conn_ni(R_2), and all Row 2 3-ary classes).")
