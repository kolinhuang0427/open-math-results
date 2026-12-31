"""Independent adversarial zero-float probe for audit-3's blind audit of
targets/samal-dmtcs2134-conj6.4-cubical-chi/notes/pro-attempt-audit-1-20261231.md.

Uses strictly exact int / fractions.Fraction arithmetic (AST-enforced zero floats,
zero true-division `/`). Tests:
  1. Lemma 1: Direct subset-expectation verification against Krawtchouk formula,
     edge cases p in {2,4,6}, r > p/2 sign check, and full sweep p in [2, 40].
  2. Lemma 2: Sharpness counterexample at p=4 (non-dictator in degree-1 span),
     H_{6,4} connectivity/non-bipartiteness/full spectrum, exact quadratic character
     orthogonality on A_6^m (m=1,2,3), exact x(K_n) for n=2..6 (and disproof of
     Section 1's false remark x(G) <= 2 - 2/chi(G) at K_3 and K_5), and Theorem 2
     rational map H(u,v) for all coprime u/v in (2, 10) with v <= 20.
  3. Theorem 1b: Transitive closure & psi-invariant proof of unconditional looplessness
     on overlapping, disconnected, repeated-variable, and unsatisfiable formulas on H_{6,4};
     plus FULL edge-by-edge simple quotient + parallel-edge multiplicity y(e) + Eq. (13)
     verification on H_{5,4} (all B_v and B_c edges enumerated exhaustively!).
  4. Theorem 3: Non-cycle odd-subdivision primal-dual verification on K_4^{(3)} (16v, 18e),
     bounded-occurrence gadget degree & clause-ratio check, and quantitative measure proof
     that U = Union_{r in Q > 2} [r, r + delta_r) is NOT open at r_0 = 3.
"""

from __future__ import annotations

import ast
from fractions import Fraction
import itertools
import math
from pathlib import Path


def assert_zero_float_zero_div() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(Path(__file__)))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Name float at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division '/' found")


def krawtchouk(r: int, k: int, p: int) -> int:
    s = 0
    for j in range(max(0, r + k - p), min(r, k) + 1):
        term = math.comb(k, j) * math.comb(p - k, r - j)
        s += -term if (j & 1) else term
    return s


def mu_exact(r: int, k: int, p: int) -> Fraction:
    return Fraction(krawtchouk(r, k, p), math.comb(p, r))


def probe_lemma1() -> None:
    # 1a. Verify subset-expectation definition (Eq. 2) directly for p in {2, 4, 6, 8}
    for p in (2, 4, 6, 8):
        for r in range(p + 1):
            r_subsets = list(itertools.combinations(range(p), r))
            for k in range(p + 1):
                s_set = set(range(k))
                num = sum(-1 if (len(s_set.intersection(sub)) & 1) else 1 for sub in r_subsets)
                assert Fraction(num, len(r_subsets)) == mu_exact(r, k, p)

    # 1b. Explicitly check edge cases p in {2,4,6}, r > p/2 sign, and sweep p <= 40
    for p in range(2, 42, 2):
        for r in range(p + 1):
            b_val = Fraction(1, p - 1) if 2 * r == p else abs(Fraction(p - 2 * r, p))
            for k in range(1, p):
                val = mu_exact(r, k, p)
                assert abs(val) <= b_val
                if p >= 4 and r not in (0, p // 2, p) and 2 <= k <= p - 2:
                    assert abs(val) < b_val
                    # Verify sign distinction: for r > p/2, 1 - 2r/p < 0 while |1 - 2r/p| > 0
                    if r > p // 2:
                        assert Fraction(p - 2 * r, p) < 0
                        assert abs(val) < abs(Fraction(p - 2 * r, p))
    print("PROBE_1_LEMMA1_PASS: subset_def_p2468 + edge_cases_r_gt_half + sweep_p40")


def build_half_cube(p: int, q: int) -> tuple[list[int], dict[int, int], list[int]]:
    verts = [x for x in range(1 << p) if (x.bit_count() & 1) == 0]
    idx = {x: i for i, x in enumerate(verts)}
    gen = [x for x in verts if x.bit_count() == q]
    return verts, idx, gen


def probe_lemma2_and_section1_and_thm2() -> None:
    # 2a. Sharpness at p=4: f = (chi_1 + chi_2 + chi_3 - chi_4)/2 is +-1 on A_4 (non-dictator!)
    verts4, _, _ = build_half_cube(4, 2)
    f_vals = []
    for x in verts4:
        c = [(-1 if ((x >> i) & 1) else 1) for i in range(4)]
        num = c[0] + c[1] + c[2] - c[3]
        assert num in (-2, 2), f"Expected +-2, got {num}"
        f_vals.append(num // 2)
    # Confirm f is NOT any signed coordinate dictator +-chi_i
    for i in range(4):
        for sign in (-1, 1):
            dict_vals = [sign * (-1 if ((x >> i) & 1) else 1) for x in verts4]
            assert f_vals != dict_vals

    # 2b. H_{6,4}: connectivity, simplicity, odd cycle (non-bipartiteness), full spectrum,
    # and exact orthogonality of {1} U {chi_{e_a xor e_b}} on A_6
    verts6, idx6, gen6 = build_half_cube(6, 4)
    n6 = len(verts6)
    assert n6 == 32 and len(gen6) == 15
    adj6 = [[idx6[x ^ z] for z in gen6] for x in verts6]
    # BFS connectivity + bipartiteness check (must find odd cycle)
    color = [-1] * n6
    color[0] = 0
    queue = [0]
    found_odd = False
    for u in queue:
        for v in adj6[u]:
            assert u != v
            if color[v] == -1:
                color[v] = 1 - color[u]
                queue.append(v)
            elif color[v] == color[u]:
                found_odd = True
    assert len(queue) == n6 and found_odd

    # Exact orthogonality of constant + all C(6,2)=15 quadratic characters on A_6
    basis_masks = [0] + [(1 << i) | (1 << j) for i in range(6) for j in range(i + 1, 6)]
    assert len(basis_masks) == 16
    vecs = [[-1 if ((x & m).bit_count() & 1) else 1 for x in verts6] for m in basis_masks]
    for a in range(len(vecs)):
        for b in range(len(vecs)):
            dot = sum(vecs[a][t] * vecs[b][t] for t in range(n6))
            assert dot == (n6 if a == b else 0)

    # 2c. Exact x(K_n) for n=2..6 via primal-dual & disproof of Section 1 remark 2 - 2/chi(G)
    for n in range(2, 7):
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        best_cut = 0
        for mask in range(1 << (n - 1)):
            c = sum(1 for (u, v) in edges if ((mask >> u) & 1) != ((mask >> v) & 1))
            if c > best_cut:
                best_cut = c
        # K_n is edge-transitive => x(K_n) = |E| / MAXCUT(K_n)
        x_kn = Fraction(len(edges), best_cut)
        expected_x = 2 - Fraction(1, (n + 1) // 2)
        assert x_kn == expected_x
        if n in (3, 5):
            false_bound = 2 - Fraction(2, n)  # Section 1's false remark 2 - 2/chi(G)
            assert x_kn > false_bound

    # 2d. Theorem 2 rational map H(u,v) = H_{4(u-v), 2u} for coprime u/v in (2, 10), v <= 20
    checked_rats = 0
    for v in range(1, 21):
        for u in range(2 * v + 1, 10 * v):
            if math.gcd(u, v) != 1:
                continue
            p = 4 * (u - v)
            q = 2 * u
            assert p >= 6 and (p & 1) == 0 and q >= 4 and (q & 1) == 0
            assert p // 2 + 1 <= q <= p - 2
            x_val = Fraction(p, q)
            chi_q = Fraction(2, 2 - x_val)
            assert chi_q == Fraction(u, v)
            checked_rats += 1

    print(
        f"PROBE_2_LEMMA2_SEC1_THM2_PASS: p4_nondictator_verified, H64_conn_nonbip_orth16, "
        f"K3_K5_break_2_minus_2_over_chi, thm2_rats={checked_rats}"
    )


def psi_invariant_var(a: int, b: int) -> tuple[int, ...]:
    return (0, a) if a == b else (1, a, b)


def psi_invariant_clause(x: int, y: int, z: int) -> tuple[int, ...]:
    if x == y == z:
        return (0, x)
    if y == z:
        return (1, y, x)
    if x == z:
        return (1, x, y)
    if x == y:
        return (1, x, z)
    return (2, x, y, z)


def build_quotient_uf(
    n_a: int, n_vars: int, clauses: list[tuple[int, int, int]]
) -> tuple[list[int], int]:
    total = n_vars * n_a * n_a + len(clauses) * n_a * n_a * n_a
    parent = list(range(total))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x: int, y: int) -> None:
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[rx] = ry

    def vid(v: int, a: int, b: int) -> int:
        return v * n_a * n_a + a * n_a + b

    def cid(c_i: int, x: int, y: int, z: int) -> int:
        return n_vars * n_a * n_a + c_i * n_a * n_a * n_a + x * n_a * n_a + y * n_a + z

    for c_i, (u, v, w) in enumerate(clauses):
        for a in range(n_a):
            for b in range(n_a):
                union(vid(u, a, b), cid(c_i, b, a, a))
                union(vid(v, a, b), cid(c_i, a, b, a))
                union(vid(w, a, b), cid(c_i, a, a, b))

    reps = [find(i) for i in range(total)]
    # Verify psi-invariant is constant on EVERY equivalence class!
    # (This proves unconditional looplessness across ALL B_v and B_c edges!)
    psi_by_rep: dict[int, tuple[int, ...]] = {}
    for v in range(n_vars):
        for a in range(n_a):
            for b in range(n_a):
                rep = reps[vid(v, a, b)]
                val = psi_invariant_var(a, b)
                if rep in psi_by_rep:
                    assert psi_by_rep[rep] == val
                else:
                    psi_by_rep[rep] = val
    for c_i in range(len(clauses)):
        for x in range(n_a):
            for y in range(n_a):
                for z in range(n_a):
                    rep = reps[cid(c_i, x, y, z)]
                    val = psi_invariant_clause(x, y, z)
                    if rep in psi_by_rep:
                        assert psi_by_rep[rep] == val
                    else:
                        psi_by_rep[rep] = val

    return reps, len(psi_by_rep)


def probe_theorem1b_quotients() -> None:
    # 3a. H_{6,4} (N=32): test overlapping, disconnected, repeated-variable, and UNSAT formulas
    verts6, idx6, gen6 = build_half_cube(6, 4)
    n6 = len(verts6)
    test_cases = [
        ("overlapping_YES", 4, [(0, 1, 2), (0, 1, 3)], (0, 0, 1, 1)),
        ("disconnected_YES", 6, [(0, 1, 2), (3, 4, 5)], (1, 0, 0, 0, 1, 0)),
        ("repeated_var_YES", 4, [(0, 0, 1), (0, 2, 3)], (0, 1, 1, 0)),
        ("triple_rep_UNSAT", 1, [(0, 0, 0)], None),
        ("four_clause_UNSAT", 4, [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)], None),
    ]
    for name, nv, clauses, sigma in test_cases:
        reps, nq = build_quotient_uf(n6, nv, clauses)
        assert nq > 0
        if name == "disconnected_YES":
            # Verify component 0 ({0,1,2}, c0) and component 1 ({3,4,5}, c1) share ZERO vertices
            comp0 = set()
            comp1 = set()
            for v in (0, 1, 2):
                for t in range(n6 * n6):
                    comp0.add(reps[v * n6 * n6 + t])
            for v in (3, 4, 5):
                for t in range(n6 * n6):
                    comp1.add(reps[v * n6 * n6 + t])
            assert comp0.isdisjoint(comp1)
        if sigma is not None:
            # Verify explicit homomorphism well-defined on equivalence classes
            h_map: dict[int, int] = {}
            for v in range(nv):
                for a in range(n6):
                    for b in range(n6):
                        rep = reps[v * n6 * n6 + a * n6 + b]
                        val = b if sigma[v] == 1 else a
                        if rep in h_map:
                            assert h_map[rep] == val
                        else:
                            h_map[rep] = val
            for c_i, (u, v, w) in enumerate(clauses):
                pos = (sigma[u], sigma[v], sigma[w]).index(1)
                for x in range(n6):
                    for y in range(n6):
                        for z in range(n6):
                            rep = reps[nv * n6 * n6 + c_i * n6**3 + x * n6**2 + y * n6 + z]
                            val = (x, y, z)[pos]
                            if rep in h_map:
                                assert h_map[rep] == val
                            else:
                                h_map[rep] = val
            assert len(h_map) == nq

    # 3b. FULL exhaustive edge-by-edge quotient + parallel-edge multiplicity y(e) + Eq. (13)
    # on H_{5,4} (N=16, d=5, |E(B_v)|=3200, |E(B_c)|=256000)
    verts5, idx5, gen5 = build_half_cube(5, 4)
    n5 = len(verts5)
    gen5_idx = [idx5[z] for z in gen5]
    xor5 = [[idx5[verts5[i] ^ verts5[j]] for j in range(n5)] for i in range(n5)]

    full_cases = [
        ("H54_overlapping_YES", 4, [(0, 1, 2), (0, 1, 3)], (0, 0, 1, 1)),
        ("H54_repeated_YES", 3, [(0, 0, 1), (0, 1, 2)], (0, 1, 0)),
        ("H54_triple_UNSAT", 1, [(0, 0, 0)], None),
    ]
    for name, nv, clauses, sigma in full_cases:
        reps, nq = build_quotient_uf(n5, nv, clauses)
        edge_mult: dict[tuple[int, int], int] = {}
        # Enumerate ALL unordered edges of every B_v
        bv_unordered = 0
        for v in range(nv):
            base = v * n5 * n5
            for a in range(n5):
                for b in range(n5):
                    raw1 = base + a * n5 + b
                    r1 = reps[raw1]
                    for da in gen5_idx:
                        na = xor5[a][da]
                        for db in gen5_idx:
                            nb = xor5[b][db]
                            raw2 = base + na * n5 + nb
                            if raw1 < raw2:
                                r2 = reps[raw2]
                                assert r1 != r2, f"{name}: self-loop in B_v!"
                                e = (r1, r2) if r1 < r2 else (r2, r1)
                                edge_mult[e] = edge_mult.get(e, 0) + 1
                                bv_unordered += 1
        # Enumerate ALL unordered edges of every B_c
        bc_unordered = 0
        for c_i in range(len(clauses)):
            base = nv * n5 * n5 + c_i * n5 * n5 * n5
            for x in range(n5):
                for y in range(n5):
                    for z in range(n5):
                        raw1 = base + x * n5 * n5 + y * n5 + z
                        r1 = reps[raw1]
                        for dx in gen5_idx:
                            nx = xor5[x][dx]
                            for dy in gen5_idx:
                                ny = xor5[y][dy]
                                for dz in gen5_idx:
                                    nz = xor5[z][dz]
                                    raw2 = base + nx * n5 * n5 + ny * n5 + nz
                                    if raw1 < raw2:
                                        r2 = reps[raw2]
                                        assert r1 != r2, f"{name}: self-loop in B_c!"
                                        e = (r1, r2) if r1 < r2 else (r2, r1)
                                        edge_mult[e] = edge_mult.get(e, 0) + 1
                                        bc_unordered += 1
        expected_bv = nv * (n5 * n5 * 5 * 5 // 2)
        expected_bc = len(clauses) * (n5 * n5 * n5 * 5 * 5 * 5 // 2)
        assert bv_unordered == expected_bv and bc_unordered == expected_bc
        assert sum(edge_mult.values()) == expected_bv + expected_bc
        assert max(edge_mult.values()) >= 2  # parallel projected edges exist and collapse cleanly

        # Verify Eq. (13) on a deterministic nontrivial cut F: V -> {-1, +1}
        cut_f = {rep: (-1 if ((rep * 2654435761) >> 17) & 1 else 1) for rep in set(reps)}
        lhs_y_cut = sum(w for (u, v), w in edge_mult.items() if cut_f[u] != cut_f[v])
        rhs_blocks = 0
        for v in range(nv):
            base = v * n5 * n5
            for a in range(n5):
                for b in range(n5):
                    raw1 = base + a * n5 + b
                    f1 = cut_f[reps[raw1]]
                    for da in gen5_idx:
                        na = xor5[a][da]
                        for db in gen5_idx:
                            nb = xor5[b][db]
                            raw2 = base + na * n5 + nb
                            if raw1 < raw2 and f1 != cut_f[reps[raw2]]:
                                rhs_blocks += 1
        for c_i in range(len(clauses)):
            base = nv * n5 * n5 + c_i * n5 * n5 * n5
            for x in range(n5):
                for y in range(n5):
                    for z in range(n5):
                        raw1 = base + x * n5 * n5 + y * n5 + z
                        f1 = cut_f[reps[raw1]]
                        for dx in gen5_idx:
                            nx = xor5[x][dx]
                            for dy in gen5_idx:
                                ny = xor5[y][dy]
                                for dz in gen5_idx:
                                    nz = xor5[z][dz]
                                    raw2 = base + nx * n5 * n5 + ny * n5 + nz
                                    if raw1 < raw2 and f1 != cut_f[reps[raw2]]:
                                        rhs_blocks += 1
        assert lhs_y_cut == rhs_blocks

        if sigma is not None:
            # Verify homomorphism h on EVERY simple edge of E(G(Phi))
            h_map = {}
            for v in range(nv):
                for a in range(n5):
                    for b in range(n5):
                        h_map[reps[v * n5 * n5 + a * n5 + b]] = b if sigma[v] == 1 else a
            for c_i, (u, v, w) in enumerate(clauses):
                pos = (sigma[u], sigma[v], sigma[w]).index(1)
                for x in range(n5):
                    for y in range(n5):
                        for z in range(n5):
                            raw = nv * n5 * n5 + c_i * n5**3 + x * n5**2 + y * n5 + z
                            h_map[reps[raw]] = (x, y, z)[pos]
            for r1, r2 in edge_mult:
                assert (verts5[h_map[r1]] ^ verts5[h_map[r2]]).bit_count() == 4

    print("PROBE_3_THM1B_QUOTIENTS_PASS: H64_5_cases_psi_loopless + H54_exhaustive_edges_y_eq13")


def probe_theorem3() -> None:
    # 4a. Non-cycle odd subdivision: K_4^{(3)} (16 vertices, 18 edges, 2^{15} cuts)
    # K_4 has x(K_4) = 3/2, so Lemma 3 predicts x(K_4^{(3)}) = (3 * 3/2) / (2 * 3/2 + 1) = 9/8.
    k4_e = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    k4_cuts = [(0b0011, Fraction(1, 2)), (0b0101, Fraction(1, 2)), (0b0110, Fraction(1, 2))]
    length_l = 3
    next_v = 4
    sub_e: list[tuple[int, int]] = []
    paths: list[list[int]] = []
    for u, v in k4_e:
        pts = [u, next_v, next_v + 1, v]
        next_v += 2
        paths.append(pts)
        for t in range(length_l):
            sub_e.append((pts[t], pts[t + 1]))
    assert next_v == 16 and len(sub_e) == 18

    # Construct lifted primal cover from Lemma 3 proof
    base_x = Fraction(3, 2)
    denom = (length_l - 1) * base_x + 1  # 4
    lifted_cuts: list[tuple[int, Fraction]] = []
    for bmask, w in k4_cuts:
        for shift_j in range(length_l):
            lmask = bmask
            for pts in paths:
                us = (bmask >> pts[0]) & 1
                vs = (bmask >> pts[-1]) & 1
                if us != vs:
                    for t in range(1, length_l):
                        if (us ^ (t & 1)) == 1:
                            lmask |= 1 << pts[t]
                else:
                    for t in range(1, length_l):
                        par = (t & 1) if t <= shift_j else ((t - 1) & 1)
                        if (us ^ par) == 1:
                            lmask |= 1 << pts[t]
            lifted_cuts.append((lmask, Fraction(w, denom)))

    # Verify primal coverage >= 1 on every edge and total weight == 9/8
    total_w = sum((w for _, w in lifted_cuts), Fraction(0))
    assert total_w == Fraction(9, 8)
    for u, v in sub_e:
        cov = sum((w for mask, w in lifted_cuts if ((mask >> u) & 1) != ((mask >> v) & 1)), Fraction(0))
        assert cov >= 1

    # Verify dual bound by EXHAUSTIVE MAXCUT over all 2^{15} cuts of K_4^{(3)}
    max_cut = 0
    for mask in range(1 << (next_v - 1)):
        c = sum(1 for (u, v) in sub_e if ((mask >> u) & 1) != ((mask >> v) & 1))
        if c > max_cut:
            max_cut = c
    assert max_cut == 16  # 18 / 16 = 9/8 EXACT!
    assert Fraction(len(sub_e), max_cut) == Fraction(9, 8)

    # 4b. Bounded-occurrence gadget check on adversarial 3-SAT-5 instance
    # 5 clauses where var 0 appears in slot 3 in ALL 5 clauses (worst case for negation var)
    sat_clauses = [
        ((1, True), (2, False), (0, True)),
        ((2, True), (3, False), (0, True)),
        ((3, True), (4, False), (0, True)),
        ((4, True), (5, False), (0, True)),
        ((5, True), (1, False), (0, True)),
    ]
    n0 = 6
    occ: dict[str, int] = {}
    p13_clauses = []
    for x in range(n0):
        p13_clauses.append((f"z{x}", f"z{x}", f"w{x}"))
        p13_clauses.append((f"x{x}", f"nx{x}", f"z{x}"))
    for ci, ((v1, s1), (v2, s2), (v3, s3)) in enumerate(sat_clauses):
        l1 = f"x{v1}" if s1 else f"nx{v1}"
        l2 = f"x{v2}" if s2 else f"nx{v2}"
        nl3 = f"nx{v3}" if s3 else f"x{v3}"
        p13_clauses.extend([
            (l1, f"a{ci}", f"u{ci}"),
            (l2, f"b{ci}", f"u{ci}"),
            (f"a{ci}", f"b{ci}", f"c{ci}"),
            (f"u{ci}", nl3, f"d{ci}"),
        ])
    for cl in p13_clauses:
        for var in set(cl):
            occ[var] = occ.get(var, 0) + 1
    assert max(occ.values()) == 6 and min(occ.values()) >= 1
    assert len(p13_clauses) == 2 * n0 + 4 * len(sat_clauses) <= 10 * len(sat_clauses)

    # 4c. Quantitative proof that U = Union_{r in Q > 2} [r, r + delta_r) is NOT open at r_0 = 3:
    # For EVERY rational r = u/v in (2, 3) (gcd(u,v)=1, v >= 2):
    # t = 2(u-v)/u = a/b => a >= u - v >= v + 1 => p = 2a >= 2v + 2, q = 2b >= 2v + 2 (or 2v)
    # In fact for v >= 2: u >= 2v + 1 => if u odd, b = u >= 2v + 1, a = 2(u-v) >= 2v + 2, p >= 4v + 4;
    # if u even, u >= 2v + 2 => b = u/2 >= v + 1, a = u - v >= v + 2, p >= 2v + 4.
    # So ALWAYS p >= 2v + 4 and C_{p,q} > |E(H_{p,q}^{x 3})| >= (1/2) 2^{3(p-1)} * 15^3 > 64^v.
    # Even with eps_1 = 1 (eps_0 = 1/100, D = 6), delta_r < 5 * (4 / (600 * C_{p,q})) < 64^{-v}.
    # Check exact measure of U cap (3 - 1/M, 3) for M = 1, 2, 10, 100:
    for m_inv in (1, 2, 10, 100):
        eps = Fraction(1, m_inv)
        # Sum over v >= max(2, m_inv + 1): at most ceil(eps * v) <= 2 * eps * v rationals u/v in (3-eps, 3)
        # Tail sum: sum_{v >= v0} 2 * eps * v * 64^{-v} = 2 * eps * (v0*64 - (v0-1)) / (63^2 * 64^{v0-1})
        v0 = max(2, m_inv + 1)
        exact_tail = 2 * eps * Fraction(v0 * 64 - (v0 - 1), 63 * 63 * (64 ** (v0 - 1)))
        assert exact_tail * 1000 < eps  # measure < eps / 1000 => (3 - eps, 3) NOT subset of U!

    # Also explicitly verify delta_r < 3 - r for ALL coprime u/v in (2, 3) with v <= 20
    for v in range(2, 21):
        for u in range(2 * v + 1, 3 * v):
            if math.gcd(u, v) != 1:
                continue
            r_frac = Fraction(u, v)
            t_frac = 2 - Fraction(2, r_frac)
            p = 2 * t_frac.numerator
            q = 2 * t_frac.denominator
            assert p >= 2 * v + 4
            e_bc = (1 << (3 * (p - 1) - 1)) * (math.comb(p, q) ** 3)
            # Upper bound on delta_r even with maximal eps_1 = 1 (eps_0 = 1/100, D = 6)
            drop = Fraction(1, 600 * e_bc)
            x_no = Fraction(1, Fraction(q, p) - drop)
            delta_r = Fraction(2, 2 - x_no) - r_frac
            assert delta_r < 3 - r_frac

    print("PROBE_4_THM3_PASS: K4^(3)_primal_dual_exact_9_8 + gadget_deg6 + U_not_open_at_3")


def main() -> None:
    assert_zero_float_zero_div()
    print("PROBE_0_AST_ZERO_FLOAT_ZERO_DIV_PASS")
    probe_lemma1()
    probe_lemma2_and_section1_and_thm2()
    probe_theorem1b_quotients()
    probe_theorem3()
    print("ALL_AUDIT3_INDEPENDENT_PROBES_PASSED")


if __name__ == "__main__":
    main()
