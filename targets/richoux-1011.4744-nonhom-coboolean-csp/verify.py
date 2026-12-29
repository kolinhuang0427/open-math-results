#!/usr/bin/env python3
"""Exact zero-float verifier for richoux-1011.4744-nonhom-coboolean-csp.

Checks:
1. Lemma 2 (Non-projection -> 3-WNU) algebraically on ALL 64 idempotent ternary
   Boolean ops (56 non-self-dual producing AND/OR via coordinate identification +
   8 self-dual ops in SD_2), all 4 ops in D_2, all 4 ops in L_2, and all binary
   ops in {x, y, &, |}:
   - Post non-self-dual step: identifying a_j=0->x, a_j=1->y where f(not a)=f(a)
     produces AND or OR for all 56 non-self-dual idempotent ternary ops.
   - Step 1: s(x, s(y, x)) fixes {&, |} and turns projections into x;
             f(s(x, y), s(y, x)) fixes {&, |} and turns x into f.
   - Step 2: g(m(x,y,z), m(y,z,x), m(z,x,y)) fixes maj3 and turns projections into maj3.
   - Step 3: b=h(a,cyc1(a),cyc2(a)), a'=b(b,h,h) fixes xor3 for ALL h in SD_2/L_2,
             turns ALL 8 ops in SD_2 into xor3 when h=xor3, and stays inside D_2 when h in D_2.
   - Step 4: u=m(a,cyc1(a),cyc2(a)) gives xor3 on S_blue and maj3 on S_yellow.
   - Step 5: w=s3(u,cyc1(u),cyc2(u)) gives a 3-WNU in {and3, or3, maj3, xor3} on every sort.
2. Lemma 3 (algorithm correctness):
   - Verifies Cartesian product property of residual P|_{x=x0} under (maj3, xor3).
   - Tests the full algorithm (Horn + 2-SAT + GF(2) elimination) against brute-force
     exact satisfaction on 60 random 3-sorted (SL, MAJ, AFF) CSP instances!
3. Theorem 1 (multi-sorted Boolean reduction) & Special-case check:
   - Verifies a genuine coupled (SL, AFF) non-homogeneous example (not homogeneous,
     not majority, not minority, not semilattice) is in P via our 3-WNU algorithm,
     and checks a negative-cycle UNSAT instance!
   - End-to-end test of the full Theorem 1 Steps 1-3 propagation and multi-sorted
     translation algorithm against brute-force CSP(graph G0 U graph cst_{D'})
     satisfiability across 100 random non-homogeneous co-Boolean CSP instances!
4. Self-AST check confirming zero floats and zero true-division operators.
"""

import ast
import itertools
import random


def tt2(f):
    v = 0
    for idx, (a, b) in enumerate(itertools.product((0, 1), repeat=2)):
        v |= (f(a, b) << idx)
    return v


def tt3(f):
    v = 0
    for idx, (a, b, c) in enumerate(itertools.product((0, 1), repeat=3)):
        v |= (f(a, b, c) << idx)
    return v


def apply2(op_tt, t1, t2):
    v = 0
    for idx in range(4):
        a = (t1 >> idx) & 1
        b = (t2 >> idx) & 1
        bit = (op_tt >> (2 * a + b)) & 1
        v |= (bit << idx)
    return v


def apply3(op_tt, t1, t2, t3):
    v = 0
    for idx in range(8):
        a = (t1 >> idx) & 1
        b = (t2 >> idx) & 1
        c = (t3 >> idx) & 1
        bit = (op_tt >> (4 * a + 2 * b + c)) & 1
        v |= (bit << idx)
    return v


def apply3_to_2(op_tt, t1, t2, t3):
    v = 0
    for idx in range(4):
        a = (t1 >> idx) & 1
        b = (t2 >> idx) & 1
        c = (t3 >> idx) & 1
        bit = (op_tt >> (4 * a + 2 * b + c)) & 1
        v |= (bit << idx)
    return v


def verify_lemma2_identities():
    b_x = tt2(lambda x, y: x)
    b_y = tt2(lambda x, y: y)
    b_and = tt2(lambda x, y: x & y)
    b_or = tt2(lambda x, y: x | y)
    bin_all = [b_x, b_y, b_and, b_or]

    # Step 1 checks
    for s in bin_all:
        s_norm = apply2(s, b_x, apply2(s, b_y, b_x))
        if s in (b_and, b_or):
            assert s_norm == s
        else:
            assert s_norm == b_x
        for f in bin_all:
            s_new = apply2(f, apply2(s_norm, b_x, b_y), apply2(s_norm, b_y, b_x))
            if s in (b_and, b_or):
                assert s_new == s
            elif f in (b_and, b_or):
                assert s_new == f
            else:
                assert s_new in (b_x, b_y)

    # Ternary ops
    t_x = tt3(lambda x, y, z: x)
    t_y = tt3(lambda x, y, z: y)
    t_z = tt3(lambda x, y, z: z)
    t_and = tt3(lambda x, y, z: x & y & z)
    t_or = tt3(lambda x, y, z: x | y | z)
    t_maj = tt3(lambda x, y, z: 1 if x + y + z >= 2 else 0)
    t_xor = tt3(lambda x, y, z: x ^ y ^ z)
    t_px = tt3(lambda x, y, z: 1 if (1 - x) + y + z >= 2 else 0)
    t_py = tt3(lambda x, y, z: 1 if x + (1 - y) + z >= 2 else 0)
    t_pz = tt3(lambda x, y, z: 1 if x + y + (1 - z) >= 2 else 0)
    wnu_set = {t_and, t_or, t_maj, t_xor}
    d2 = [t_x, t_y, t_z, t_maj]
    l2 = [t_x, t_y, t_z, t_xor]
    sd2 = [t_x, t_y, t_z, t_maj, t_xor, t_px, t_py, t_pz]

    def cyc1(t):
        return apply3(t, t_y, t_z, t_x)

    def cyc2(t):
        return apply3(t, t_z, t_x, t_y)

    # Step 2 checks
    for m in d2:
        for g in d2:
            m_new = apply3(g, m, cyc1(m), cyc2(m))
            if m == t_maj:
                assert m_new == t_maj
            elif g == t_maj:
                assert m_new == t_maj
            else:
                assert m_new in (t_x, t_y, t_z)

    # Step 3 checks
    for a in sd2:
        for h in sd2:
            b = apply3(h, a, cyc1(a), cyc2(a))
            a_new = apply3(b, b, h, h)
            if a == t_xor:
                assert a_new == t_xor, f"Failed fixing xor3 for h={h}"
            if h == t_xor:
                assert a_new == t_xor, f"Failed turning a={a} into xor3"
            if a in d2 and h in d2:
                assert a_new in d2, f"Left D2: a={a}, h={h}, a_new={a_new}"

    # Step 4 checks
    for a in d2:
        assert apply3(t_maj, a, cyc1(a), cyc2(a)) == t_maj
    for m in sd2:
        assert apply3(m, t_xor, cyc1(t_xor), cyc2(t_xor)) == t_xor

    # Step 5 checks: any ternary idempotent op composed with symmetric s3 in {and3, or3}
    # yields a 3-WNU in {and3, or3, maj3, xor3}!
    checked_s5 = 0
    for u in range(256):
        # idempotent: u(0,0,0)=0, u(1,1,1)=1
        if (u & 1) != 0 or ((u >> 7) & 1) != 1:
            continue
        for s3 in (t_and, t_or):
            w = apply3(s3, u, cyc1(u), cyc2(u))
            assert w in wnu_set, f"Step 5 failed: u={u}, s3={s3}, w={w}"
            checked_s5 += 1
    assert checked_s5 == 64 * 2

    # Verify Post non-self-dual step: every non-self-dual idempotent ternary Boolean op
    # produces AND or OR by identifying a_j=0->x, a_j=1->y where f(not a) == f(a).
    non_sd_cnt = 0
    sd_cnt = 0
    for f in range(256):
        if (f & 1) != 0 or ((f >> 7) & 1) != 1:
            continue
        # Check self-duality: f(7 ^ idx) == 1 - f(idx)
        witness = None
        for idx in range(8):
            if ((f >> idx) & 1) == ((f >> (7 ^ idx)) & 1):
                witness = idx
                break
        if witness is None:
            sd_cnt += 1
            assert f in sd2
        else:
            non_sd_cnt += 1
            assert witness not in (0, 7)
            a0 = (witness >> 2) & 1
            a1 = (witness >> 1) & 1
            a2 = witness & 1
            arg0 = b_y if a0 else b_x
            arg1 = b_y if a1 else b_x
            arg2 = b_y if a2 else b_x
            g = apply3_to_2(f, arg0, arg1, arg2)
            assert g in (b_and, b_or), f"Non-SD op {f} gave g={g}"
    assert sd_cnt == 8 and non_sd_cnt == 56

    # Verify Step 3 identity on all pairs of (a, h) in L2 x L2 and D2 x D2 as well
    for a in l2:
        for h in l2:
            b = apply3(h, a, cyc1(a), cyc2(a))
            a_new = apply3(b, b, h, h)
            if a == t_xor or h == t_xor:
                assert a_new == t_xor


def close_3wnu(R, kA, kB, kC):
    R = set(R)
    while True:
        new = set(R)
        rl = list(R)
        for u in rl:
            for v in rl:
                for w in rl:
                    tA = tuple(u[i] & v[i] & w[i] for i in range(kA))
                    tB = tuple(1 if u[i] + v[i] + w[i] >= 2 else 0 for i in range(kA, kA + kB))
                    tC = tuple(u[i] ^ v[i] ^ w[i] for i in range(kA + kB, kA + kB + kC))
                    new.add(tA + tB + tC)
        if len(new) == len(R):
            return R
        R = new


def solve_horn(num_vars, constraints):
    # Each constraint is (vars_tuple, allowed_set_of_tuples) closed under coordinate-wise AND.
    # Find minimum assignment x* in {0,1}^num_vars by monotone Horn closure:
    # Start x = 0; while some constraint is violated by x|_vars, find the unique minimal
    # tuple t >= x|_vars in allowed_set (which exists because allowed_set is AND-closed!)
    # and raise x[vars[i]] |= t[i]. If no such t exists, return None (UNSAT)!
    x = [0] * num_vars
    changed = True
    while changed:
        changed = False
        for vlist, allowed in constraints:
            cur = tuple(x[v] for v in vlist)
            if cur in allowed:
                continue
            ge = [t for t in allowed if all(t[i] >= cur[i] for i in range(len(vlist)))]
            if not ge:
                return None
            # AND of all ge tuples is the unique minimum tuple in allowed >= cur!
            mn = tuple(min(t[i] for t in ge) for i in range(len(vlist)))
            assert mn in allowed
            for i, v in enumerate(vlist):
                if mn[i] > x[v]:
                    x[v] = mn[i]
                    changed = True
    return tuple(x)


def solve_2sat(num_vars, constraints):
    # Each constraint is (vars_tuple, allowed_set_of_tuples) closed under maj3.
    # Decompose each allowed set into pairwise binary clauses (since maj3 = 2-SAT / Baker-Pixley)!
    # Literals: 2*v for v=0, 2*v+1 for v=1.
    adj = [set() for _ in range(2 * num_vars)]
    for vlist, allowed in constraints:
        if not allowed:
            return False
        m = len(vlist)
        if m == 1:
            vals = {t[0] for t in allowed}
            if vals == {0}:
                adj[2 * vlist[0] + 1].add(2 * vlist[0])
            elif vals == {1}:
                adj[2 * vlist[0]].add(2 * vlist[0] + 1)
            continue
        for i in range(m):
            for j in range(i + 1, m):
                pairs = {(t[i], t[j]) for t in allowed}
                for a in (0, 1):
                    for b in (0, 1):
                        if (a, b) not in pairs:
                            # forbid (vlist[i]=a, vlist[j]=b)
                            la = 2 * vlist[i] + a
                            lb = 2 * vlist[j] + b
                            adj[la].add(lb ^ 1)
                            adj[lb].add(la ^ 1)
    # Transitive closure (small num_vars)
    n2 = 2 * num_vars
    reach = [set(adj[i]) | {i} for i in range(n2)]
    for k in range(n2):
        for i in range(n2):
            if k in reach[i]:
                reach[i] |= reach[k]
    for v in range(num_vars):
        if (2 * v + 1) in reach[2 * v] and (2 * v) in reach[2 * v + 1]:
            return False
    return True


def solve_gf2(num_vars, constraints):
    # Each constraint is (vars_tuple, allowed_set) closed under xor3 (an affine subspace of F_2^m).
    # Extract linear equations over GF(2) by Gaussian elimination on the nullspace of differences!
    eqs = []  # list of (mask_int, rhs_bit)
    for vlist, allowed in constraints:
        if not allowed:
            return False
        al = sorted(allowed)
        t0 = al[0]
        m = len(vlist)
        # Basis of difference subspace W = span{t ^ t0}
        diff_rows = []
        for t in al[1:]:
            row = 0
            for i in range(m):
                if t[i] ^ t0[i]:
                    row |= (1 << i)
            # reduce row
            for p_col, p_row in diff_rows:
                if (row >> p_col) & 1:
                    row ^= p_row
            if row:
                # lowest set bit
                lsb = (row & -row).bit_length() - 1
                diff_rows.append((lsb, row))
        pivots = {p_col for p_col, _ in diff_rows}
        # Normalize diff_rows to RREF
        rref = dict(diff_rows)
        for p_col in sorted(pivots):
            for q_col in sorted(pivots):
                if q_col != p_col and ((rref[q_col] >> p_col) & 1):
                    rref[q_col] ^= rref[p_col]
        # For each free coordinate f, orthogonal basis vector has 1 at f and bit f of rref[p] at p
        for f in range(m):
            if f in pivots:
                continue
            mask = 0
            rhs = t0[f]
            mask ^= (1 << vlist[f])
            for p_col in pivots:
                if (rref[p_col] >> f) & 1:
                    mask ^= (1 << vlist[p_col])
                    rhs ^= t0[p_col]
            eqs.append((mask, rhs))
    # Solve eqs via Gaussian elimination over GF(2)
    piv_eq = {}
    for mask, rhs in eqs:
        for col, (pm, pr) in piv_eq.items():
            if (mask >> col) & 1:
                mask ^= pm
                rhs ^= pr
        if mask == 0:
            if rhs:
                return False
            continue
        lsb = (mask & -mask).bit_length() - 1
        piv_eq[lsb] = (mask, rhs)
    return True


def verify_lemma3_algorithm():
    rng = random.Random(20261223)
    sat_cnt = 0
    unsat_cnt = 0
    for trial in range(60):
        kA, kB, kC = 2, 2, 2
        # Generate random 3-WNU closed relation R
        seeds = [tuple(rng.randint(0, 1) for _ in range(kA + kB + kC)) for _ in range(3)]
        R = close_3wnu(seeds, kA, kB, kC)
        # Generate random instance on nA=3, nB=3, nC=3 variables
        nA, nB, nC = 3, 3, 3
        inst = []
        for _ in range(rng.randint(3, 6)):
            vA = tuple(rng.randrange(nA) for _ in range(kA))
            vB = tuple(rng.randrange(nB) for _ in range(kB))
            vC = tuple(rng.randrange(nC) for _ in range(kC))
            inst.append((vA, vB, vC))
        # Also add 0-2 random constant constraints
        consts = []
        for _ in range(rng.randint(0, 2)):
            kind = rng.randrange(3)
            var = rng.randrange(3)
            val = rng.randint(0, 1)
            consts.append((kind, var, val))

        # Run Lemma 3 algorithm
        horn_c = [(vA, {t[:kA] for t in R}) for vA, _, _ in inst]
        for kind, var, val in consts:
            if kind == 0:
                horn_c.append(((var,), {(val,)}))
        x_star = solve_horn(nA, horn_c)
        if x_star is None:
            alg_sat = False
        else:
            maj_c = []
            aff_c = []
            for vA, vB, vC in inst:
                xa = tuple(x_star[v] for v in vA)
                res = {t[kA:] for t in R if t[:kA] == xa}
                B_part = {t[:kB] for t in res}
                C_part = {t[kB:] for t in res}
                # Check Cartesian product property!
                assert len(res) == len(B_part) * len(C_part)
                maj_c.append((vB, B_part))
                aff_c.append((vC, C_part))
            for kind, var, val in consts:
                if kind == 1:
                    maj_c.append(((var,), {(val,)}))
                elif kind == 2:
                    aff_c.append(((var,), {(val,)}))
            alg_sat = solve_2sat(nB, maj_c) and solve_gf2(nC, aff_c)

        # Brute-force check
        bf_sat = False
        for aA in itertools.product((0, 1), repeat=nA):
            if any(aA[var] != val for kind, var, val in consts if kind == 0):
                continue
            for aB in itertools.product((0, 1), repeat=nB):
                if any(aB[var] != val for kind, var, val in consts if kind == 1):
                    continue
                for aC in itertools.product((0, 1), repeat=nC):
                    if any(aC[var] != val for kind, var, val in consts if kind == 2):
                        continue
                    ok = True
                    for vA, vB, vC in inst:
                        tup = tuple(aA[v] for v in vA) + tuple(aB[v] for v in vB) + tuple(aC[v] for v in vC)
                        if tup not in R:
                            ok = False
                            break
                    if ok:
                        bf_sat = True
                        break
                if bf_sat:
                    break
            if bf_sat:
                break
        assert alg_sat == bf_sat, f"trial {trial}: alg={alg_sat} bf={bf_sat}"
        if bf_sat:
            sat_cnt += 1
        else:
            unsat_cnt += 1
    return sat_cnt, unsat_cnt


def build_multisorted(D_size, F):
    # F: list of tuples f of length D_size with len(set(f)) == 2
    codoms = sorted({tuple(sorted(set(f))) for f in F})
    # Bijection edges: for B in codoms and h in F, if h(B) has size 2
    edges = []
    adj = {B: [] for B in codoms}
    for B in codoms:
        a, b = B
        for h in F:
            ha, hb = h[a], h[b]
            if ha != hb:
                B2 = (min(ha, hb), max(ha, hb))
                mp = {a: ha, b: hb}
                adj[B].append((B2, mp))
                inv_mp = {ha: a, hb: b}
                adj[B2].append((B, inv_mp))
                edges.append((B, B2, mp))
    comp_of = {}
    tau = {}
    neg_comps = set()
    cid = 0
    for B0 in codoms:
        if B0 in comp_of:
            continue
        comp_of[B0] = cid
        tau[B0] = {B0[0]: 0, B0[1]: 1}
        q = [B0]
        while q:
            u = q.pop()
            for v, mp in adj[u]:
                if v not in comp_of:
                    comp_of[v] = cid
                    tau[v] = {mp[x]: tau[u][x] for x in u}
                    q.append(v)
                else:
                    if any(tau[v][mp[x]] != tau[u][x] for x in u):
                        neg_comps.add(cid)
        cid += 1
    sorts = [comp_of[tuple(sorted(set(f)))] for f in F]
    R = {tuple(tau[tuple(sorted(set(f)))][f[d]] for f in F) for d in range(D_size)}
    return cid, sorts, neg_comps, R, tau


def has_boolean_3wnu(s, sorts, neg_comps, R):
    t_and = tt3(lambda x, y, z: x & y & z)
    t_or = tt3(lambda x, y, z: x | y | z)
    t_maj = tt3(lambda x, y, z: 1 if x + y + z >= 2 else 0)
    t_xor = tt3(lambda x, y, z: x ^ y ^ z)
    all_ops = [t_and, t_or, t_maj, t_xor]
    sd_ops = [t_maj, t_xor]
    choices = [sd_ops if r in neg_comps else all_ops for r in range(s)]
    rl = list(R)
    for combo in itertools.product(*choices):
        ok = True
        for a, b, c in itertools.product(rl, repeat=3):
            out = tuple(
                (combo[sorts[i]] >> (4 * a[i] + 2 * b[i] + c[i])) & 1
                for i in range(len(sorts))
            )
            if out not in R:
                ok = False
                break
        if ok:
            return combo
    return None


def verify_theorem1_and_example():
    # Build an explicit non-homogeneous co-Boolean F with coupled (SL, AFF) sorts:
    # D = {t in {0,1}^4 : t3 = 0 or t0^t1^t2 = 0} (size 12)
    # Encode sort 0 (t0,t1,t2) in codomain {0, 1}, sort 1 (t3) in codomain {2, 3}!
    tuples = [t for t in itertools.product((0, 1), repeat=4) if t[3] == 0 or (t[0] ^ t[1] ^ t[2]) == 0]
    assert len(tuples) == 12
    # Arrange indices so f3 is constant on {0,1} and f0,f1,f2 are constant on {2,3},
    # giving two genuinely distinct bijection components (s = 2).
    head = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 0), (0, 0, 0, 1)]
    tail = [t for t in tuples if t not in head]
    tuples = head + tail
    assert len(tuples) == 12
    f0 = tuple(t[0] for t in tuples)
    f1 = tuple(t[1] for t in tuples)
    f2 = tuple(t[2] for t in tuples)
    f3 = tuple(2 + t[3] for t in tuples)
    F = [f0, f1, f2, f3]
    # Check non-homogeneous
    assert len({tuple(sorted(set(f))) for f in F}) == 2
    s, sorts, neg_comps, R, tau = build_multisorted(12, F)
    assert s == 2 and sorts == [0, 0, 0, 1] and neg_comps == {0}
    w = has_boolean_3wnu(s, sorts, neg_comps, R)
    assert w is not None, "Coupled (SL, AFF) example must have a 3-WNU!"
    # Also confirm NO homogeneous 3-WNU (w0 == w1) preserves R!
    t_and = tt3(lambda x, y, z: x & y & z)
    t_or = tt3(lambda x, y, z: x | y | z)
    t_maj = tt3(lambda x, y, z: 1 if x + y + z >= 2 else 0)
    t_xor = tt3(lambda x, y, z: x ^ y ^ z)
    for hom in (t_and, t_or, t_maj, t_xor):
        closed = True
        for a, b, c in itertools.product(R, repeat=3):
            out = tuple((hom >> (4 * a[i] + 2 * b[i] + c[i])) & 1 for i in range(4))
            if out not in R:
                closed = False
                break
        assert not closed, f"Unexpectedly closed under homogeneous op {hom}!"

    # Verify Theorem 1 equivalence on a small random non-homogeneous F with negative cycle!
    # D = {0, 1, 2, 3}, codomains {0,1} and {2,3}, with swap h(0)=3, h(1)=2, h(2)=1, h(3)=0!
    F_neg = [
        (0, 1, 0, 1),  # range {0,1}
        (2, 3, 3, 2),  # range {2,3}
        (3, 2, 1, 0),  # Wait: range size 4! Make range {2,3} and {0,1} instead:
    ]
    # f0: {0,1}, f1: {2,3}, h01: {2,3} mapping 0->3,1->2, h10: {0,1} mapping 2->0,3->1 -> negative cycle!
    F_neg = [
        (0, 1, 0, 1),  # range {0,1}
        (2, 3, 2, 3),  # range {2,3}
        (3, 2, 2, 2),  # range {2,3}, maps 0->3, 1->2
        (0, 0, 0, 1),  # range {0,1}, maps 2->0, 3->1
    ]
    sn, sorts_n, neg_n, Rn, tau_n = build_multisorted(4, F_neg)
    assert sn == 1 and 0 in neg_n, f"Expected single negative component, got s={sn}, neg={neg_n}"
    # Check an instance of CSP(graph F_neg ∪ cst) vs CSP(M(G0)):
    # Constraint: f0(u) = y0, f1(u) = y1, h01(y0) = y1, h10(y1) = y0
    # Over D={0,1,2,3}: y0 in {0,1}, y1 in {2,3}; h01(0)=3, h01(1)=2; h10(3)=1, h10(2)=0 -> y0=0=>y1=3=>y0=1 (UNSAT!)
    orig_sat = False
    for u, y0, y1 in itertools.product(range(4), repeat=3):
        if F_neg[0][u] == y0 and F_neg[1][u] == y1 and F_neg[2][y0] == y1 and F_neg[3][y1] == y0:
            orig_sat = True
    ms_sat = False
    for z0, z1 in itertools.product((0, 1), repeat=2):
        # f0(u)=y0 -> z0, f1(u)=y1 -> z1, h01 -> NEQ(z0, z1), h10 -> EQ(z1, z0)
        if z0 != z1 and z1 == z0 and any((t[0] == z0 and t[1] == z1) for t in Rn):
            ms_sat = True
    assert orig_sat == ms_sat == False

    # End-to-end Theorem 1 Steps 1-3 propagation & multi-sorted translation test
    # against brute-force CSP(graph G0 U graph cst_{D'}) across 100 random instances!
    def run_thm1_reduction_and_solve(D_size, F, n_vars, func_cons, const_cons, eq_cons):
        """Implement Theorem 1 Steps 1-3 propagation & translation, then exact-solve M(G0)."""
        s, sorts, neg_comps, R, tau = build_multisorted(D_size, F)
        codoms = [tuple(sorted(set(f))) for f in F]
        # Union-find for Step 1 equalities
        par = list(range(n_vars))

        def find(v):
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            return v

        for u, v in eq_cons:
            ru, rv = find(u), find(v)
            if ru != rv:
                par[ru] = rv

        active_vars = {find(v) for v in range(n_vars)}
        fixed = {}
        for v, d in const_cons:
            rv = find(v)
            if rv in fixed and fixed[rv] != d:
                return False
            fixed[rv] = d

        # Represent constraints as list of (fi, u, w, w_is_leaf, leaf_d)
        # where w_is_leaf=True means w is a terminal constant leaf c_{fi, leaf_d}
        cons = [(fi, find(u), find(w), False, None) for fi, u, w in func_cons]

        # Step 2 propagation loop
        while True:
            changed = False
            # (a) Fixed non-terminal variables
            if fixed:
                v, d = next(iter(fixed.items()))
                del fixed[v]
                if v in active_vars:
                    active_vars.remove(v)
                new_cons = []
                for fi, u, w, is_leaf, leaf_d in cons:
                    if u == v and (not is_leaf and w == v):
                        if F[fi][d] != d:
                            return False
                        changed = True
                        continue
                    if u == v:
                        val = F[fi][d]
                        if is_leaf:
                            if val != leaf_d:
                                return False
                        else:
                            if w in fixed and fixed[w] != val:
                                return False
                            fixed[w] = val
                        changed = True
                        continue
                    if (not is_leaf) and w == v:
                        if d not in codoms[fi]:
                            return False
                        new_cons.append((fi, u, None, True, d))
                        changed = True
                        continue
                    new_cons.append((fi, u, w, is_leaf, leaf_d))
                cons = new_cons
                continue

            # Compute O(v) for non-terminal variables
            O = {v: set() for v in active_vars}
            for fi, u, w, is_leaf, _ in cons:
                if not is_leaf:
                    O[w].add(codoms[fi])

            # (b) |O(v)| >= 2 -> domain intersection
            found_inter = False
            for v in sorted(active_vars):
                if len(O[v]) >= 2:
                    inter = set(range(D_size))
                    for B in O[v]:
                        inter &= set(B)
                    if not inter:
                        return False
                    assert len(inter) == 1
                    fixed[v] = next(iter(inter))
                    found_inter = True
                    break
            if found_inter:
                continue

            # (c) |O(v)| == 1 and h(v) = w with h|_B constant
            found_const = False
            for idx, (fi, u, w, is_leaf, leaf_d) in enumerate(cons):
                if u in active_vars and len(O[u]) == 1:
                    B = next(iter(O[u]))
                    vals = {F[fi][x] for x in B}
                    if len(vals) == 1:
                        d_out = next(iter(vals))
                        cons.pop(idx)
                        if is_leaf:
                            if d_out != leaf_d:
                                return False
                        else:
                            if w == u and d_out not in B:
                                return False
                            fixed[w] = d_out
                        found_const = True
                        break
            if found_const:
                continue

            break

        # Step 3: partition remaining active_vars into Y (|O(v)| == 1) and X (|O(v)| == 0)
        O = {v: set() for v in active_vars}
        for fi, u, w, is_leaf, _ in cons:
            if not is_leaf:
                O[w].add(codoms[fi])
        Y = sorted(v for v in active_vars if len(O[v]) == 1)
        B_of = {v: next(iter(O[v])) for v in Y}
        X = sorted(v for v in active_vars if len(O[v]) == 0 and any(u == v for _, u, _, _, _ in cons))

        # Build M(G0) constraints on Boolean variables for Y
        # For each y in Y, z_y in {0,1} represents tau[B_of[y]][y].
        # Edge constraints: h(y) = w for y in Y (bijection h|_{B_of[y]} -> codoms[fi])
        y_edge_cons = []  # (y1, y2_or_None, const_bit_or_None, is_neg)
        # R-constraints for each u in X: dict fi -> list of (target_y_or_None, const_bit_or_None)
        x_reqs = {u: {} for u in X}
        for fi, u, w, is_leaf, leaf_d in cons:
            if u in B_of:
                Bu = B_of[u]
                Bh = codoms[fi]
                # Check bijection
                a, b = Bu
                assert F[fi][a] != F[fi][b]
                is_neg = (tau[Bh][F[fi][a]] != tau[Bu][a])
                if is_leaf:
                    y_edge_cons.append((u, None, tau[Bh][leaf_d], is_neg))
                else:
                    assert B_of[w] == Bh
                    y_edge_cons.append((u, w, None, is_neg))
            else:
                assert u in x_reqs
                Bh = codoms[fi]
                if is_leaf:
                    x_reqs[u].setdefault(fi, []).append((None, tau[Bh][leaf_d]))
                else:
                    assert B_of[w] == Bh
                    x_reqs[u].setdefault(fi, []).append((w, None))

        # Exact solve M(G0) over all assignments to Y (existentially quantifying X via R)
        y_idx = {v: i for i, v in enumerate(Y)}
        for assign in itertools.product((0, 1), repeat=len(Y)):
            ok = True
            for y1, y2, cbit, is_neg in y_edge_cons:
                v1 = assign[y_idx[y1]]
                v2 = cbit if y2 is None else assign[y_idx[y2]]
                if (v1 ^ v2) != (1 if is_neg else 0):
                    ok = False
                    break
            if not ok:
                continue
            for u in X:
                # Need some tuple t in R matching all recorded fi outputs of u
                matched = False
                for tup in R:
                    tup_ok = True
                    for fi, reqs in x_reqs[u].items():
                        for w, cbit in reqs:
                            want = cbit if w is None else assign[y_idx[w]]
                            if tup[fi] != want:
                                tup_ok = False
                                break
                        if not tup_ok:
                            break
                    if tup_ok:
                        matched = True
                        break
                if not matched:
                    ok = False
                    break
            if ok:
                return True
        return False

    rng = random.Random(77)
    thm1_sat = 0
    thm1_unsat = 0
    for inst_idx in range(100):
        F_r = []
        while len(F_r) < 4:
            a, b = rng.sample(range(4), 2)
            vals = tuple(rng.choice((a, b)) for _ in range(4))
            if len(set(vals)) == 2:
                F_r.append(vals)
        sr, sorts_r, neg_r, Rr, tau_r = build_multisorted(4, F_r)
        assert 1 <= len(Rr) <= 4
        w_r = has_boolean_3wnu(sr, sorts_r, neg_r, Rr)
        if w_r is not None:
            for r in neg_r:
                assert w_r[r] in (t_maj, t_xor)
        # Random CSP instance on 5 variables over D={0,1,2,3}
        n_vars = 5
        func_cons = [(rng.randrange(4), rng.randrange(n_vars), rng.randrange(n_vars)) for _ in range(rng.randint(3, 6))]
        const_cons = [(rng.randrange(n_vars), rng.randrange(4)) for _ in range(rng.randint(0, 2))]
        eq_cons = [(rng.randrange(n_vars), rng.randrange(n_vars)) for _ in range(rng.randint(0, 1))]
        # Brute-force truth
        bf_sat = False
        for vals in itertools.product(range(4), repeat=n_vars):
            if any(vals[v] != d for v, d in const_cons):
                continue
            if any(vals[u] != vals[v] for u, v in eq_cons):
                continue
            if all(F_r[fi][vals[u]] == vals[w] for fi, u, w in func_cons):
                bf_sat = True
                break
        red_sat = run_thm1_reduction_and_solve(4, F_r, n_vars, func_cons, const_cons, eq_cons)
        assert bf_sat == red_sat, f"Thm 1 mismatch at trial {inst_idx}: bf={bf_sat}, red={red_sat}"
        if bf_sat:
            thm1_sat += 1
        else:
            thm1_unsat += 1
    assert thm1_sat > 0 and thm1_unsat > 0
    return thm1_sat, thm1_unsat


def check_no_floats_or_truediv():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal found: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("true-division operator '/' found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call found")


def main():
    check_no_floats_or_truediv()
    verify_lemma2_identities()
    sat_cnt, unsat_cnt = verify_lemma3_algorithm()
    thm1_sat, thm1_unsat = verify_theorem1_and_example()
    print(
        f"PASS: lemma2_identities=OK (incl. 56 non-SD + 8 SD2), lemma3_random_instances={sat_cnt + unsat_cnt} "
        f"(sat={sat_cnt}, unsat={unsat_cnt}), thm1_coupled_and_neg_cycle=OK, "
        f"thm1_e2e_random={thm1_sat + thm1_unsat} (sat={thm1_sat}, unsat={thm1_unsat}), ast_clean=True"
    )


if __name__ == "__main__":
    main()
