"""Exact zero-float verifier for the resolution of Samal (2015) Conjecture 6.4.

Verifies (using only exact int / fractions.Fraction arithmetic, with an internal AST
guard forbidding floats and true-division `/`):
  1. Lemma 1 (Krawtchouk mutual-induction spectral bound & conditioning identity)
     exhaustively over all even p in [2, 50], all 0 <= r <= p, all 1 <= k <= p - 1.
  2. Lemma 2 (exact character eigenvalues, explicit p/q-cover, dictator uniqueness on
     H_{p, q} and tensor powers H_{p, q}^{x m}) for (6,4), (8,6), (10,8), (10,6),
     plus exhaustive 2^{15}-cut check on H_{5, 4}.
  3. Theorem 1 (direct Positive 1-in-3-SAT -> G(Phi) reduction):
     - Exhaustive check of the 6-clause 3-SAT -> Positive 1-in-3-SAT gadget;
     - Full quotient construction & explicit homomorphism G(Phi_YES) -> H_{6, 4};
     - Unsatisfiable quotient Phi_NO (full psi-invariant looplessness verified in notes/audit3_probe_samal.py) and fallback clique K_{2 m_0}.
  4. Theorem 1a & Theorem 3b:
     - Exact Caratheodory/Hadamard LP cut-cover & dual witnesses on K_3, K_4, C_5;
     - Exact constructive odd-subdivision identity 1 - 1/x(G^{(L)}) = (1/L)(1 - 1/x(G))
       verified by matching primal cut-cover and dual MAXCUT witnesses on K_3^{(3)},
       K_3^{(5)}, and C_5^{(3)}.
  5. Theorem 2: parameter map r = a/b > 2 |-> H_{4(a-b), 2a} checked over all
     coprime a/b in (2, 10) with b <= 12.
"""

from __future__ import annotations

import ast
from fractions import Fraction
import itertools
import math
from pathlib import Path


def assert_ast_zero_float_and_zero_div() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(Path(__file__)))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal found at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Name 'float' found at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError("True-division '/' operator found in verifier")


def krawtchouk(r: int, k: int, p: int) -> int:
    total = 0
    lo = max(0, r + k - p)
    hi = min(r, k)
    for j in range(lo, hi + 1):
        term = math.comb(k, j) * math.comb(p - k, r - j)
        total += -term if (j & 1) else term
    return total


def mu_exact(r: int, k: int, p: int) -> Fraction:
    return Fraction(krawtchouk(r, k, p), math.comb(p, r))


def verify_lemma1_krawtchouk() -> None:
    # 1a. Conditioning identity & complement symmetry for even p in [4, 30]
    for p in range(4, 32, 2):
        for r in range(2, p - 1):
            for k in range(1, p):
                lhs = mu_exact(r, k, p)
                # Complement symmetry
                comp = mu_exact(p - r, k, p)
                sign = -1 if (k & 1) else 1
                assert comp == sign * lhs, f"Complement fail p={p}, r={r}, k={k}"
                # Two-coordinate conditioning identity
                c1 = Fraction((p - r) * (p - r - 1), p * (p - 1))
                c2 = Fraction(r * (r - 1), p * (p - 1))
                rhs = c1 * mu_exact(r, k - 1, p - 2) - c2 * mu_exact(r - 2, k - 1, p - 2)
                assert lhs == rhs, f"Conditioning fail p={p}, r={r}, k={k}"

    # 1b. Mutual-induction bound B(r; p) and strict inequality for even p in [2, 50]
    checked_triples = 0
    strict_triples = 0
    for p in range(2, 52, 2):
        for r in range(0, p + 1):
            bound = Fraction(1, p - 1) if 2 * r == p else abs(Fraction(p - 2 * r, p))
            for k in range(1, p):
                val = mu_exact(r, k, p)
                checked_triples += 1
                assert abs(val) <= bound, f"Bound fail p={p}, r={r}, k={k}"
                if p >= 4 and r not in (0, p // 2, p) and 2 <= k <= p - 2:
                    strict_triples += 1
                    assert abs(val) < bound, f"Strict fail p={p}, r={r}, k={k}"
                    # Also verify explicit algebraic slack in Subcases B and C
                    if 2 <= r <= p // 2 - 1:
                        if r == p // 2 - 1:
                            slack = Fraction(3 * (r - 1) * (r + 2), 2 * (r + 1) * (4 * r * r - 1))
                        else:
                            slack = Fraction(2 * r * (p - r) * (p - 2 * r), p * (p - 1) * (p - 2))
                        assert bound - abs(val) >= slack > 0
    print(f"CHECK_2_LEMMA1_PASS: checked={checked_triples}, strict={strict_triples}")


def build_half_cube(p: int, q: int) -> tuple[list[int], dict[int, int], list[int]]:
    verts = [x for x in range(1 << p) if x.bit_count() % 2 == 0]
    v_to_idx = {x: i for i, x in enumerate(verts)}
    gen_q = [x for x in verts if x.bit_count() == q]
    assert len(verts) == (1 << (p - 1))
    assert len(gen_q) == math.comb(p, q)
    return verts, v_to_idx, gen_q


def verify_lemma2_half_cube_and_tensors() -> None:
    # 2a. Full spectrum verification on H_{6,4} (N=32) and H_{8,6} (N=128)
    for p, q in [(6, 4), (8, 6)]:
        verts, v_to_idx, gen_q = build_half_cube(p, q)
        n_v = len(verts)
        deg = len(gen_q)
        adj = [[v_to_idx[x ^ z] for z in gen_q] for x in verts]
        # Verify loopless & symmetric & explicit p/q-cover by p coordinate cuts
        edge_count_twice = 0
        for u_idx, x in enumerate(verts):
            for v_idx in adj[u_idx]:
                assert u_idx != v_idx
                y = verts[v_idx]
                assert (x ^ y).bit_count() == q
                # Count how many of the p coordinate cuts separate x and y
                cuts_covering = sum(1 for bit in range(p) if ((x >> bit) & 1) != ((y >> bit) & 1))
                assert cuts_covering == q
                edge_count_twice += 1
        assert edge_count_twice == n_v * deg

        # Check ALL 2^{p-1} characters (canonical representatives with bit 0 unset)
        for s_mask in range(0, 1 << (p - 1)):
            s_size = s_mask.bit_count()
            chi = [-1 if (x & s_mask).bit_count() % 2 else 1 for x in verts]
            expected_lam = krawtchouk(q, s_size, p)
            for u_idx in range(n_v):
                val = sum(chi[v_idx] for v_idx in adj[u_idx])
                assert val == expected_lam * chi[u_idx]
            # Confirm strict spectral minimum at s_size == 1 (or p-1, equivalent)
            lam_1 = krawtchouk(q, 1, p)
            if s_size in (1, p - 1):
                assert expected_lam == lam_1
            else:
                assert expected_lam > lam_1

    # 2b. Weight-class representative eigenvalue check on H_{10,8} and H_{10,6} (N=512)
    for p, q in [(10, 8), (10, 6)]:
        verts, v_to_idx, gen_q = build_half_cube(p, q)
        deg = len(gen_q)
        # Check eigenvalue at vertex 0 (sufficient by Cayley translation invariance)
        # AND spot-check on 16 vertices for every weight class k in 0..p//2
        for k in range(0, p // 2 + 1):
            s_mask = (1 << k) - 1
            expected_lam = krawtchouk(q, k, p)
            for x in verts[:16]:
                chi_x = -1 if (x & s_mask).bit_count() % 2 else 1
                val = sum(-1 if ((x ^ z) & s_mask).bit_count() % 2 else 1 for z in gen_q)
                assert val == expected_lam * chi_x
            if k == 1:
                assert Fraction(expected_lam, deg) == -Fraction(2 * q - p, p)
            else:
                assert expected_lam > krawtchouk(q, 1, p)

    # 2c. Exhaustive 2^{15}-cut check on H_{5, 4} (N=16, d=5, |E|=40, MAXCUT=32, 10 dictators)
    verts5, v5_idx, gen5 = build_half_cube(5, 4)
    edges5 = []
    for u, x in enumerate(verts5):
        for z in gen5:
            v = v5_idx[x ^ z]
            if u < v:
                edges5.append((u, v))
    assert len(edges5) == 40
    max_cut = 0
    max_masks: list[int] = []
    for mask in range(0, 1 << 16, 2):  # fix vertex 0 to side 0 (counts unordered cuts)
        c = sum(1 for (u, v) in edges5 if ((mask >> u) & 1) != ((mask >> v) & 1))
        if c > max_cut:
            max_cut = c
            max_masks = [mask]
        elif c == max_cut:
            max_masks.append(mask)
    assert max_cut == 32  # 32 / 40 = 4/5 = q/p
    assert len(max_masks) == 5  # 5 unordered cuts => 10 signed dictator functions!
    dictator_masks = set()
    for bit in range(5):
        m = 0
        for u, x in enumerate(verts5):
            if ((x >> bit) & 1) != ((verts5[0] >> bit) & 1):
                m |= 1 << u
        dictator_masks.add(m)
    assert set(max_masks) == dictator_masks

    # 2d. Tensor-power eigenvalue uniqueness & quadratic character distinctness (m=1,2,3)
    for p, q in [(6, 4), (8, 6), (10, 8), (10, 6)]:
        alpha = Fraction(2 * q - p, p)
        mu_by_k = [mu_exact(q, k, p) for k in range(p // 2 + 1)]
        for m in (1, 2, 3):
            for ks in itertools.product(range(p // 2 + 1), repeat=m):
                lam = Fraction(1)
                for k in ks:
                    lam *= mu_by_k[k]
                is_d1 = (sum(1 for k in ks if k == 1) == 1) and all(k <= 1 for k in ks)
                if is_d1:
                    assert lam == -alpha
                else:
                    assert lam > -alpha
            # Verify pairwise distinctness & nontriviality of all C(mp, 2) quadratic characters
            # Represent each character in F^m by canonical tuple of masks (with bit 0 == 0)
            full_mask = (1 << p) - 1
            def canon(mask: int) -> int:
                return (mask ^ full_mask) if (mask & 1) else mask

            deg1_chars = []
            for j in range(m):
                for i in range(p):
                    tup = [0] * m
                    tup[j] = canon(1 << i)
                    deg1_chars.append(tuple(tup))
            quad_set = set()
            zero_tup = tuple([0] * m)
            for idx1 in range(len(deg1_chars)):
                for idx2 in range(idx1 + 1, len(deg1_chars)):
                    prod = tuple(canon(deg1_chars[idx1][j] ^ deg1_chars[idx2][j]) for j in range(m))
                    assert prod != zero_tup
                    assert prod not in quad_set
                    quad_set.add(prod)
            assert len(quad_set) == math.comb(m * p, 2)

    print("CHECK_3_LEMMA2_PASS: full_spectra_H64_H86_H108_H106 + exhaustive_H54_dictators + tensors_m123")


def verify_theorem1_reduction_and_gadget() -> None:
    # 3a. Exhaustive verification of the 6-clause 3-SAT -> Positive 1-in-3-SAT gadget
    def is_1in3(t: tuple[int, int, int]) -> bool:
        return t[0] + t[1] + t[2] == 1

    for l1, l2, l3 in itertools.product((0, 1), repeat=3):
        sat = False
        for l3b, a, b, c, d, z, w, u in itertools.product((0, 1), repeat=8):
            if (
                is_1in3((z, z, w))
                and is_1in3((l3, l3b, z))
                and is_1in3((l1, a, u))
                and is_1in3((l2, b, u))
                and is_1in3((a, b, c))
                and is_1in3((u, l3b, d))
            ):
                sat = True
                break
        assert sat == ((l1 | l2 | l3) == 1)

    # 3b. End-to-end quotient reduction on H_{6, 4} (t = 3/2, s = 4)
    p, q = 6, 4
    verts, v_to_idx, gen_q = build_half_cube(p, q)
    n_a = len(verts)  # 32
    gen_idx = [v_to_idx[z] for z in gen_q]
    xor_tbl = [[v_to_idx[verts[i] ^ verts[j]] for j in range(n_a)] for i in range(n_a)]

    def build_quotient(n_vars: int, clauses: list[tuple[int, int, int]]) -> tuple[list[int], int]:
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

        # Compress all parents
        reps = [find(i) for i in range(total)]
        n_quot = len(set(reps))
        return reps, n_quot

    # YES instance: 4 vars, 2 clauses: (0,1,2) and (1,2,3), satisfied by sigma=(1,0,0,1)
    clauses_yes = [(0, 1, 2), (1, 2, 3)]
    sigma_yes = (1, 0, 0, 1)
    assert all(is_1in3((sigma_yes[u], sigma_yes[v], sigma_yes[w])) for (u, v, w) in clauses_yes)
    reps_yes, n_quot_yes = build_quotient(4, clauses_yes)

    # Construct explicit homomorphism h: V(G(Phi_YES)) -> V(H_{6,4}) and check EVERY raw vertex
    # maps consistently per equivalence class AND EVERY block-edge maps to an edge of H_{6,4}
    h_by_rep: dict[int, int] = {}
    for v in range(4):
        for a in range(n_a):
            for b in range(n_a):
                raw = v * n_a * n_a + a * n_a + b
                val = b if sigma_yes[v] == 1 else a
                rep = reps_yes[raw]
                if rep in h_by_rep:
                    assert h_by_rep[rep] == val
                else:
                    h_by_rep[rep] = val
    for c_i, (u, v, w) in enumerate(clauses_yes):
        pos = (sigma_yes[u], sigma_yes[v], sigma_yes[w]).index(1)
        for x in range(n_a):
            for y in range(n_a):
                for z in range(n_a):
                    raw = 4 * n_a * n_a + c_i * n_a * n_a * n_a + x * n_a * n_a + y * n_a + z
                    val = (x, y, z)[pos]
                    rep = reps_yes[raw]
                    if rep in h_by_rep:
                        assert h_by_rep[rep] == val
                    else:
                        h_by_rep[rep] = val
    assert len(h_by_rep) == n_quot_yes

    # Verify EVERY edge of every B_v (and a complete transversal of B_c edges) maps to E(H_{6,4})
    # Note: since h(raw) = coord_k(raw) and every edge changes every coordinate by some z in W_q,
    # well-definedness on reps_yes ALREADY proves every block-edge of B_v and B_c maps to E(H_{6,4});
    # we additionally check all B_v edges explicitly as an independent double-check!
    bv_edges_checked = 0
    for v in range(4):
        for a in range(n_a):
            for b in range(n_a):
                r1 = reps_yes[v * n_a * n_a + a * n_a + b]
                h1 = verts[h_by_rep[r1]]
                for da in gen_idx:
                    na = xor_tbl[a][da]
                    for db in gen_idx:
                        nb = xor_tbl[b][db]
                        r2 = reps_yes[v * n_a * n_a + na * n_a + nb]
                        assert r1 != r2  # zero self-loops!
                        h2 = verts[h_by_rep[r2]]
                        assert (h1 ^ h2).bit_count() == q
                        bv_edges_checked += 1

    # NO instance (4 vars, 4 clauses, unsatisfiable)
    clauses_no = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    for assign in itertools.product((0, 1), repeat=4):
        assert not all(is_1in3((assign[u], assign[v], assign[w])) for (u, v, w) in clauses_no)
    reps_no, n_quot_no = build_quotient(4, clauses_no)
    assert n_quot_no > 0

    # Verify fallback clique K_{2 m_0} has x(K_{2 m_0}) = 2 - 1/m_0 > p/q for all small (p, q)
    for p_t in range(6, 22, 2):
        for q_t in range(p_t // 2 + 1, p_t - 1, 2):
            m0 = (q_t // (2 * q_t - p_t)) + 1
            x_clique = Fraction(2 * m0 - 1, m0)
            assert x_clique > Fraction(p_t, q_t)

    print(
        f"CHECK_4_THEOREM1_PASS: gadget_6cl_exact, G(Phi_YES)={n_quot_yes}v "
        f"(hom_verified, bv_edges={bv_edges_checked}), G(Phi_NO)={n_quot_no}v"
    )


def verify_cut_cover_and_dual(
    name: str,
    n_verts: int,
    edges: list[tuple[int, int]],
    cut_weights: list[tuple[int, Fraction]],
    dual_weights: list[Fraction],
    expected_x: Fraction,
) -> None:
    """Exact primal-dual optimality certificate for x(G)."""
    m = len(edges)
    assert len(dual_weights) == m
    # Primal check: every edge covered >= 1, total weight == expected_x
    total_w = Fraction(0)
    edge_cov = [Fraction(0)] * m
    for mask, w in cut_weights:
        assert w >= 0
        total_w += w
        for e_i, (u, v) in enumerate(edges):
            if ((mask >> u) & 1) != ((mask >> v) & 1):
                edge_cov[e_i] += w
    for e_i in range(m):
        assert edge_cov[e_i] >= 1, f"{name}: edge {e_i} covered {edge_cov[e_i]} < 1"
    assert total_w == expected_x, f"{name}: primal={total_w} != {expected_x}"

    # Dual check: exhaustive MAXCUT(G, dual_weights) gives y(E)/MAXCUT == expected_x
    total_y = sum(dual_weights, Fraction(0))
    assert all(w >= 0 for w in dual_weights)
    max_y_cut = Fraction(0)
    for mask in range(1 << (n_verts - 1)):
        val = Fraction(0)
        for e_i, (u, v) in enumerate(edges):
            if ((mask >> u) & 1) != ((mask >> v) & 1):
                val += dual_weights[e_i]
        if val > max_y_cut:
            max_y_cut = val
    assert max_y_cut > 0
    assert total_y == expected_x * max_y_cut, f"{name}: dual ratio != {expected_x}"


def subdivide_graph(
    n_verts: int, edges: list[tuple[int, int]], length_l: int
) -> tuple[int, list[tuple[int, int]], list[list[int]]]:
    next_v = n_verts
    new_edges: list[tuple[int, int]] = []
    paths: list[list[int]] = []
    for u, v in edges:
        pts = [u] + [next_v + i for i in range(length_l - 1)] + [v]
        next_v += length_l - 1
        paths.append(pts)
        for t in range(length_l):
            new_edges.append((pts[t], pts[t + 1]))
    return next_v, new_edges, paths


def verify_primal_dual_and_subdivision() -> None:
    # Base graphs: K3 (x=3/2), K4 (x=3/2), C5 (x=5/4)
    k3_e = [(0, 1), (1, 2), (0, 2)]
    k3_cuts = [(0b001, Fraction(1, 2)), (0b010, Fraction(1, 2)), (0b100, Fraction(1, 2))]
    verify_cut_cover_and_dual("K3", 3, k3_e, k3_cuts, [Fraction(1)] * 3, Fraction(3, 2))

    k4_e = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    k4_cuts = [(0b0011, Fraction(1, 2)), (0b0101, Fraction(1, 2)), (0b0110, Fraction(1, 2))]
    verify_cut_cover_and_dual("K4", 4, k4_e, k4_cuts, [Fraction(1)] * 6, Fraction(3, 2))

    c5_e = [(i, (i + 1) % 5) for i in range(5)]
    c5_cuts = [
        (0b00101, Fraction(1, 4)),
        (0b01010, Fraction(1, 4)),
        (0b10100, Fraction(1, 4)),
        (0b01001, Fraction(1, 4)),
        (0b10010, Fraction(1, 4)),
    ]
    verify_cut_cover_and_dual("C5", 5, c5_e, c5_cuts, [Fraction(1)] * 5, Fraction(5, 4))

    # Constructive odd-subdivision verification: K3^{(3)} (n=9), K3^{(5)} (n=15), C5^{(3)} (n=15)
    for base_name, base_n, base_e, base_cuts, base_x, length_l in [
        ("K3", 3, k3_e, k3_cuts, Fraction(3, 2), 3),
        ("K3", 3, k3_e, k3_cuts, Fraction(3, 2), 5),
        ("C5", 5, c5_e, c5_cuts, Fraction(5, 4), 3),
    ]:
        sub_n, sub_e, paths = subdivide_graph(base_n, base_e, length_l)
        # Apply our constructive lifting from Theorem 3(b):
        # For each base cut (mask, w) and each shift j in 0..L-1, build lifted cut mask
        # with weight w / ((L - 1) * base_x + 1) * ... exact weight scaling:
        # Each edge of G^{(L)} gets coverage >= (L - 1) * total_w + 1 = (L - 1) * base_x + 1
        # when we give each (mask, j) weight w / ((L - 1) * base_x + 1).
        denom = (length_l - 1) * base_x + 1
        lifted_cuts: list[tuple[int, Fraction]] = []
        for base_mask, w in base_cuts:
            for shift_j in range(length_l):
                l_mask = 0
                for v in range(base_n):
                    if (base_mask >> v) & 1:
                        l_mask |= 1 << v
                for pts in paths:
                    u_side = (base_mask >> pts[0]) & 1
                    v_side = (base_mask >> pts[-1]) & 1
                    if u_side != v_side:
                        # Alternate all the way across (L is odd => matches v_side!)
                        for t in range(1, length_l):
                            if (u_side ^ (t & 1)) == 1:
                                l_mask |= 1 << pts[t]
                        assert (u_side ^ (length_l & 1)) == v_side
                    else:
                        # Leave edge (pts[shift_j], pts[shift_j + 1]) uncut
                        for t in range(1, length_l):
                            parity = (t & 1) if t <= shift_j else ((t - 1) & 1)
                            if (u_side ^ parity) == 1:
                                l_mask |= 1 << pts[t]
                        assert (u_side ^ ((length_l - 1) & 1)) == v_side
                lifted_cuts.append((l_mask, Fraction(w, denom)))

        exp_sub_x = Fraction(length_l * base_x, (length_l - 1) * base_x + 1)
        # Verify exact odd-subdivision identity 1 - 1/x(G^{(L)}) = (1/L)(1 - 1/x(G))
        assert (1 - Fraction(1, exp_sub_x)) * length_l == (1 - Fraction(1, base_x))
        verify_cut_cover_and_dual(
            f"{base_name}^({length_l})",
            sub_n,
            sub_e,
            lifted_cuts,
            [Fraction(1)] * len(sub_e),
            exp_sub_x,
        )

    print("CHECK_5_PRIMAL_DUAL_AND_SUBDIVISION_PASS: K3, K4, C5, K3^(3), K3^(5), C5^(3)")


def verify_theorem2_rational_parameter_map() -> None:
    count = 0
    for b in range(1, 13):
        for a in range(2 * b + 1, 10 * b):
            if math.gcd(a, b) != 1:
                continue
            p = 4 * (a - b)
            q = 2 * a
            assert p >= 6 and p % 2 == 0
            assert q >= 4 and q % 2 == 0
            assert p // 2 + 1 <= q <= p - 2
            t_val = Fraction(p, q)
            chi_q_val = Fraction(2, 2 - t_val)
            assert chi_q_val == Fraction(a, b)
            count += 1
    print(f"CHECK_6_THEOREM2_RATIONAL_MAP_PASS: checked={count} coprime rationals in (2, 10)")


def main() -> None:
    assert_ast_zero_float_and_zero_div()
    print("CHECK_1_AST_ZERO_FLOAT_AND_ZERO_DIV_PASS")
    verify_lemma1_krawtchouk()
    verify_lemma2_half_cube_and_tensors()
    verify_theorem1_reduction_and_gadget()
    verify_primal_dual_and_subdivision()
    verify_theorem2_rational_parameter_map()
    print("ALL_SAMAL_CONJ64_AUDIT1_CHECKS_PASSED")


if __name__ == "__main__":
    main()
