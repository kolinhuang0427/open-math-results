"""Independent zero-float verifier for Goldberg-Jerrum (I&C 2008 / arXiv:cs/0605140v2)
x < -1, y = 1 #P-hardness proof in targets/goldberg-cs0605140-tutte-y1/PROOF.md.

Written strictly from primary definitions (Tutte polynomial, arXiv:cs/0605140v2)
and PROOF.md without reading the author's verify.py or scratch notes.
Uses only exact int and fractions.Fraction arithmetic (zero floats).
"""

from __future__ import annotations

import ast
from fractions import Fraction
from itertools import product
import sys
from typing import Dict, List, Sequence, Set, Tuple

try:
    import networkx as nx
    HAS_NX = True
except ImportError:
    HAS_NX = False


# ---------------------------------------------------------------------------
# Exact union-find & brute-force Tutte / forest polynomial at y = 1
# ---------------------------------------------------------------------------

def count_components(num_v: int, edges: Sequence[Tuple[int, int]]) -> int:
    parent = list(range(num_v))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    comps = num_v
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            comps -= 1
    return comps


def brute_tutte_y1(num_v: int, edges: Sequence[Tuple[int, int]], x: Fraction) -> Fraction:
    """Direct evaluation of T(G; x, 1) from rank-nullity expansion."""
    w = x - 1
    cG = count_components(num_v, edges)
    m = len(edges)
    total = Fraction(0)
    for mask in range(1 << m):
        sub = [edges[i] for i in range(m) if (mask >> i) & 1]
        cA = count_components(num_v, sub)
        nullity = cA + len(sub) - num_v
        if nullity == 0:
            total += w ** (cA - cG)
    return total


def brute_forest_poly(num_v: int, edges: Sequence[Tuple[int, int]], z: Fraction) -> Fraction:
    """P_G(z) = sum_{F forest} z^{c(F) - c(G)}."""
    return brute_tutte_y1(num_v, edges, z + 1)


def brute_CD(num_v: int, edges: Sequence[Tuple[int, int]], s: int, t: int, x: Fraction) -> Tuple[Fraction, Fraction]:
    """Direct evaluation of C_H and D_H from PROOF.md eq. (30)."""
    assert s != t
    w = x - 1
    m = len(edges)
    C = Fraction(0)
    D = Fraction(0)
    for mask in range(1 << m):
        sub = [edges[i] for i in range(m) if (mask >> i) & 1]
        parent = list(range(num_v))

        def find(v: int) -> int:
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            return v

        comps = num_v
        acyclic = True
        for u, v in sub:
            ru, rv = find(u), find(v)
            if ru == rv:
                acyclic = False
                break
            parent[ru] = rv
            comps -= 1
        if not acyclic:
            continue
        if find(s) == find(t):
            C += w ** (comps - 1)
        else:
            D += w ** (comps - 2)
    return C, D


# ---------------------------------------------------------------------------
# Graph builders (2-terminal gadgets, replacement, gluing)
# ---------------------------------------------------------------------------

def make_path(L: int) -> Tuple[int, List[Tuple[int, int]], int, int]:
    return L + 1, [(i, i + 1) for i in range(L)], 0, L


def parallel_compose(
    h1: Tuple[int, List[Tuple[int, int]], int, int],
    h2: Tuple[int, List[Tuple[int, int]], int, int],
) -> Tuple[int, List[Tuple[int, int]], int, int]:
    n1, e1, s1, t1 = h1
    n2, e2, s2, t2 = h2
    remap: Dict[int, int] = {s2: s1, t2: t1}
    nxt = n1
    for v in range(n2):
        if v not in remap:
            remap[v] = nxt
            nxt += 1
    edges = list(e1) + [(remap[u], remap[v]) for u, v in e2]
    return nxt, edges, s1, t1


def series_k2(
    b: Tuple[int, List[Tuple[int, int]], int, int],
) -> Tuple[int, List[Tuple[int, int]], int, int]:
    nB, eB, sB, vmid = b
    t = nB
    return nB + 1, list(eB) + [(vmid, t)], sB, t


def materialize_H(mults: Sequence[int]) -> Tuple[int, List[Tuple[int, int]], int, int]:
    """Build H(k_1, ..., k_t) = B(k_1, ..., k_t) o K_2."""
    # Vertices: s=0, vmid=1, t=2, internal vertices start at 3
    edges: List[Tuple[int, int]] = [(1, 2)]
    nxt = 3
    for j, kj in enumerate(mults, start=1):
        L = 2 * j + 1
        for _ in range(kj):
            prev = 0
            for _step in range(L - 1):
                edges.append((prev, nxt))
                prev = nxt
                nxt += 1
            edges.append((prev, 1))
    return nxt, edges, 0, 2


def assert_simple_planar_dist4(H: Tuple[int, List[Tuple[int, int]], int, int]) -> None:
    n, edges, s, t = H
    seen = set()
    for u, v in edges:
        assert u != v, "self-loop"
        e = (u, v) if u < v else (v, u)
        assert e not in seen, f"parallel edge {e}"
        seen.add(e)
    if HAS_NX:
        G = nx.Graph()
        G.add_nodes_from(range(n))
        G.add_edges_from(edges)
        is_pl, _ = nx.check_planarity(G)
        assert is_pl, "gadget not planar"
        if nx.has_path(G, s, t):
            assert nx.shortest_path_length(G, s, t) >= 4, "dist(s,t) < 4"


def replace_and_glue(
    nG: int,
    eG: Sequence[Tuple[int, int]],
    K: Tuple[int, List[Tuple[int, int]], int, int],
    glue: Tuple[int, int, Tuple[int, List[Tuple[int, int]], int, int]] | None = None,
) -> Tuple[int, List[Tuple[int, int]]]:
    nxt = nG
    edges: List[Tuple[int, int]] = []
    nK, eK, sK, tK = K
    for u, v in eG:
        remap = {sK: u, tK: v}
        for w in range(nK):
            if w not in remap:
                remap[w] = nxt
                nxt += 1
        edges.extend((remap[a], remap[b]) for a, b in eK)
    if glue is not None:
        gu, gv, H = glue
        nH, eH, sH, tH = H
        remap = {sH: gu, tH: gv}
        for w in range(nH):
            if w not in remap:
                remap[w] = nxt
                nxt += 1
        edges.extend((remap[a], remap[b]) for a, b in eH)
    return nxt, edges


def contract_edge(num_v: int, edges: Sequence[Tuple[int, int]], u: int, v: int) -> Tuple[int, List[Tuple[int, int]]]:
    """Identify u and v, dropping self-loops (loops don't affect forest counts)."""
    assert u != v
    keep, drop = (u, v) if u < v else (v, u)

    def mp(x: int) -> int:
        if x == drop:
            return keep
        return x - 1 if x > drop else x

    new_edges = []
    for a, b in edges:
        ma, mb = mp(a), mp(b)
        if ma != mb:
            new_edges.append((ma, mb))
    return num_v - 1, new_edges


# ---------------------------------------------------------------------------
# Exact integer-only Lemma 3 greedy construction (zero floats!)
# ---------------------------------------------------------------------------

def alpha_odd_path(r: Fraction, j: int) -> Fraction:
    L = 2 * j + 1
    return (r + 1) / (r ** L + 1)


def greedy_H_exact(x: Fraction, u_t: Fraction, delta: Fraction) -> Tuple[List[int], Fraction, int]:
    """Exact Lemma 3 greedy algorithm stopping once rem <= delta (zero float ln)."""
    assert x < -1 and u_t > 0 and delta > 0
    r = -x
    a, b = r.numerator, r.denominator
    assert a > b >= 1

    if u_t <= delta:
        return [0], Fraction(0), 1

    mults: List[int] = []
    rem = u_t
    j = 1
    u = Fraction(0)
    while True:
        aj = alpha_odd_path(r, j)
        kj = int(rem // aj)  # exact floor division of positive Fractions
        assert kj >= 0
        if j == 1:
            assert kj <= int((u_t * (r ** 3 + 1)) // (r + 1))
        else:
            assert kj <= int(r * r)  # floor(r^2)
        mults.append(kj)
        u += kj * aj
        rem -= kj * aj
        assert Fraction(0) <= rem < aj
        if rem <= delta:
            break
        j += 1

    t = len(mults)
    assert u_t - delta <= u <= u_t

    # Verify exact Lemma 3(3) edge bound
    num_e = 1 + sum((2 * idx + 1) * mults[idx - 1] for idx in range(1, t + 1))
    k1 = mults[0]
    assert num_e <= 1 + 3 * k1 + int(r * r) * (t * t + 2 * t - 3)

    # Verify exact Lemma 3(4) denominator bound when 0 < u < r
    if Fraction(0) < u < r:
        z_tilde = (r + 1) * (r - u) / u
        d_star = 1
        for idx in range(1, t + 1):
            L = 2 * idx + 1
            d_star *= (a ** L) + (b ** L)
        assert z_tilde.denominator <= b * d_star
        assert b * d_star <= b * ((2 * a) ** (t * t + 2 * t))

    # Also verify exact t bound: r^{2(t-1)} < (r+1)/delta if t >= 2
    if t >= 2:
        # At step t-1, rem_{t-1} > delta and rem_{t-1} < alpha(S_{2t-1}) < (r+1)/(r^{2t-1})
        assert (r ** (2 * t - 1)) < (r + 1) / delta

    return mults, u, t


def lagrange_eval(points: Sequence[Tuple[Fraction, Fraction]], x0: Fraction) -> Fraction:
    total = Fraction(0)
    n = len(points)
    for k in range(n):
        xk, yk = points[k]
        num = Fraction(1)
        den = Fraction(1)
        for j in range(n):
            if j == k:
                continue
            xj = points[j][0]
            num *= x0 - xj
            den *= xk - xj
        total += yk * num / den
    return total


# ---------------------------------------------------------------------------
# Verification routines
# ---------------------------------------------------------------------------

def check_lemma1_and_lemma2() -> None:
    xs = [Fraction(-2), Fraction(-3, 2), Fraction(-5, 4), Fraction(-11, 7), Fraction(-10, 9)]
    for x in xs:
        r = -x
        # Lemma 1(1): S_L for L=1..7
        for L in range(1, 8):
            S = make_path(L)
            C, D = brute_CD(*S, x)
            assert C == 1
            assert D == (x ** L - 1) / (x - 1)
            if L % 2 == 1:
                assert D == (r ** L + 1) / (r + 1) > 0
                assert C / D == (r + 1) / (r ** L + 1) > 0

        # Lemma 1(2): S_3 || S_5
        H1 = make_path(3)
        H2 = make_path(5)
        C1, D1 = brute_CD(*H1, x)
        C2, D2 = brute_CD(*H2, x)
        Hp = parallel_compose(H1, H2)
        Cp, Dp = brute_CD(*Hp, x)
        assert Cp == C1 * D2 + D1 * C2 and Dp == D1 * D2
        assert Cp / Dp == C1 / D1 + C2 / D2

        # Lemma 1(3): (S_3 || S_3) o K_2
        B = parallel_compose(make_path(3), make_path(3))
        CB, DB = brute_CD(*B, x)
        H = series_k2(B)
        CH, DH = brute_CD(*H, x)
        assert CH == CB and DH == x * DB + CB
        assert CH / DH == (CB / DB) / (x + CB / DB)

        # Lemma 2(1) & 2(2): small K = S_2, H = S_3 (with exact brute force!)
        # Connected C_4 with opposite vertices (0, 2) non-adjacent, and disconnected C_3 U K_2
        K = make_path(2)
        CK, DK = brute_CD(*K, x)
        gK = CK / DK
        z = (x - 1) / gK

        H_g = make_path(3)
        CHg, DHg = brute_CD(*H_g, x)
        aH = CHg / DHg

        # Case A: C_4 (n=4, m=4, c=1, r=3), glue on non-edge (0, 2)
        e_c4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
        n_rep, e_rep = replace_and_glue(4, e_c4, K)
        assert brute_tutte_y1(n_rep, e_rep, x) == (DK ** 4) * (gK ** 3) * brute_forest_poly(4, e_c4, z)

        n_gl, e_gl = replace_and_glue(4, e_c4, K, glue=(0, 2, H_g))
        n_ct, e_ct = contract_edge(4, e_c4, 0, 2)
        expected_gl = DHg * (DK ** 4) * (gK ** 3) * (
            brute_forest_poly(4, e_c4, z) + (aH / gK) * brute_forest_poly(n_ct, e_ct, z)
        )
        assert brute_tutte_y1(n_gl, e_gl, x) == expected_gl

        # Case B: disconnected C_3 U K_2 (n=5, m=4, c=2, r=3), wait C_3 has no non-edge;
        # use C_4 U K_2 (n=6, m=5, c=2, r=4), glue on (0, 2) inside C_4
        e_disc = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5)]
        n_gl2, e_gl2 = replace_and_glue(6, e_disc, K, glue=(0, 2, H_g))
        n_ct2, e_ct2 = contract_edge(6, e_disc, 0, 2)
        expected_gl2 = DHg * (DK ** 5) * (gK ** 4) * (
            brute_forest_poly(6, e_disc, z) + (aH / gK) * brute_forest_poly(n_ct2, e_ct2, z)
        )
        assert brute_tutte_y1(n_gl2, e_gl2, x) == expected_gl2


def run_end_to_end_reduction(
    name: str, num_v: int, edges: Sequence[Tuple[int, int]], x: Fraction, check_actual_H: bool = False
) -> Tuple[int, int]:
    """Run exact Steps 1-3 using ONLY the sign of T(G_M; x, 1) (via Lemma 2(2))."""
    r = -x
    w = x - 1
    n = num_v
    m = len(edges)
    true_forests = brute_forest_poly(n, edges, Fraction(1))
    assert true_forests.denominator == 1

    # Step 1
    z_list: List[Fraction] = []
    gamma_list: List[Fraction] = []
    for k in range(1, n + 1):
        z_kt = Fraction(k, 16 * n * (2 ** m)) + Fraction(1, 64 * n * (2 ** m))
        assert Fraction(0) < z_kt < 1 < r + 1
        u_kt = r * (r + 1) / (r + 1 + z_kt)
        assert r / 2 < u_kt < r
        dk = min(r / 4, r / (16 * (r + 1) * 64 * n * (2 ** m)))
        _, u_k, _ = greedy_H_exact(x, u_kt, dk)
        assert r / 4 < u_k < r
        g_k = u_k / (u_k - r)
        assert g_k < 0
        zt = w / g_k
        assert z_kt <= zt < Fraction(k, 16 * n * (2 ** m)) + Fraction(1, 32 * n * (2 ** m))
        if z_list:
            assert z_list[-1] < zt
        assert zt < Fraction(1, 2 ** (m + 3))
        assert abs(g_k) > Fraction(2 ** (m + 4))
        z_list.append(zt)
        gamma_list.append(g_k)

    # Step 2
    pts: List[Tuple[Fraction, Fraction]] = []
    queries = 0
    h_checked = 0
    for k in range(n):
        zt = z_list[k]
        gk = gamma_list[k]
        abs_gk = -gk
        qk = zt.denominator
        Qk = qk ** (n - 1)
        M = (2 ** m) * Qk
        assert M >= 2
        assert 4 * M + 2 < 6 * M

        cur_edges: List[Tuple[int, int]] = []
        P_cur = Fraction(1)
        for i, (ui, vi) in enumerate(edges, start=1):
            c_before = count_components(n, cur_edges)
            c_after = count_components(n, cur_edges + [(ui, vi)])
            if c_after == c_before - 1:
                P_cur = (1 + zt) * P_cur
                cur_edges.append((ui, vi))
                continue

            # Case 2: same component
            B_val = Qk * P_cur
            assert B_val.denominator == 1
            B_int = B_val.numerator
            assert Qk <= B_int <= M

            n_ct, e_ct = contract_edge(n, cur_edges, ui, vi)
            true_A_val = Qk * brute_forest_poly(n_ct, e_ct, zt)
            assert true_A_val.denominator == 1
            true_A = true_A_val.numerator
            assert Qk <= true_A <= M

            lo, hi = Qk, M
            while lo < hi:
                mid = (lo + hi) // 2
                rho_test = Fraction(B_int, mid) if False else B_val / (Fraction(mid) + Fraction(1, 2))
                assert Fraction(1, 2 ** m) < rho_test < Fraction(2 ** m)
                alpha_test = abs_gk * rho_test
                assert alpha_test > 16
                eps_test = abs_gk / (6 * M * M)
                u_t = r + r / (alpha_test - 1)
                assert r < u_t < Fraction(16, 15) * r
                delta = min(r / (2 * (alpha_test - 1)), r * eps_test / (2 * (alpha_test - 1) ** 2))

                # Check BOTH endpoints of the allowed perturbation interval [alpha_test, alpha_test + eps_test]
                for a_tilde in (alpha_test, alpha_test + eps_test):
                    rho_t = a_tilde / abs_gk
                    diff = B_int - rho_t * true_A
                    assert abs(diff) >= Fraction(B_int, 2 * (2 * M + 1)) > 0
                    assert (diff > 0) == (true_A <= mid)

                # Optionally verify actual greedy H once per graph (not every binary step)
                if check_actual_H and h_checked == 0:
                    mults, u_act, _ = greedy_H_exact(x, u_t, delta)
                    assert u_act > r
                    alpha_act = u_act / (u_act - r)
                    assert alpha_test <= alpha_act <= alpha_test + eps_test
                    # Check planarity of small gadget if tractable
                    if sum((2 * j + 1) * mults[j - 1] for j in range(1, len(mults) + 1)) <= 4000:
                        H_mat = materialize_H(mults)
                        assert_simple_planar_dist4(H_mat)
                    h_checked += 1

                # Oracle returns strict sign of T(G_M; x, 1); multiply by (-1)^{i-1+r(G_{i-1})}
                r_prev = n - c_before
                pref_sgn = -1 if ((i - 1 + r_prev) % 2 == 1) else 1
                # Use worst-case perturbed endpoint rho_test + 1/(6M^2)
                rho_worst = rho_test + Fraction(1, 6 * M * M)
                diff_worst = B_int - rho_worst * true_A
                oracle_sgn = pref_sgn * (1 if diff_worst > 0 else -1)
                recovered_sgn = oracle_sgn * pref_sgn
                assert recovered_sgn in (-1, 1)
                queries += 1
                if recovered_sgn < 0:
                    lo = mid + 1
                else:
                    hi = mid

            assert lo == true_A, f"{name}: binary search recovered {lo} != {true_A}"
            P_cur = P_cur + Fraction(lo, Qk)
            cur_edges.append((ui, vi))

        assert P_cur == brute_forest_poly(n, edges, zt)
        pts.append((zt, P_cur))

    # Step 3: exact Lagrange interpolation
    got = lagrange_eval(pts, Fraction(1))
    assert got == true_forests, f"{name}: got {got} != {true_forests}"
    return queries, h_checked


def check_no_floats(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal at line {node.lineno}")
        # Fraction division uses '/' — verify all '/' operate on Fraction or ints wrapped in Fraction,
        # so just check no float literal and no math.log/sqrt imports!
        if isinstance(node, ast.Import) and any(a.name == "math" for a in node.names):
            raise AssertionError(f"disallowed math import at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module == "math":
            raise AssertionError(f"disallowed math import at line {node.lineno}")


def main() -> int:
    check_no_floats(__file__)

    # 1. Lemma 1 & Lemma 2 exact brute-force verification
    check_lemma1_and_lemma2()

    # 2. Lemma 3 edge case u_t <= delta
    m0, u0, t0 = greedy_H_exact(Fraction(-2), Fraction(1, 100), Fraction(1, 10))
    assert m0 == [0] and u0 == 0 and t0 == 1

    # 3. End-to-end Step 1-3 reduction tests (exact Fraction, sign-only oracle)
    tests = [
        ("C3_x-2", 3, [(0, 1), (1, 2), (2, 0)], Fraction(-2), True),
        ("C3_x-11/10", 3, [(0, 1), (1, 2), (2, 0)], Fraction(-11, 10), False),
        ("C4_x-3/2", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], Fraction(-3, 2), False),
        ("K4e_x-5/3", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], Fraction(-5, 3), False),
        ("K4_x-2", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], Fraction(-2), False),
        ("K4_x-7/5", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], Fraction(-7, 5), False),
        ("disc_C3_K2_K2", 7, [(0, 1), (1, 2), (2, 0), (3, 4), (5, 6)], Fraction(-3, 2), False),
        ("iso_K2_3iso", 5, [(0, 1)], Fraction(-2), False),
    ]
    total_q = 0
    total_h = 0
    for name, nv, eds, x, ch in tests:
        q, hc = run_end_to_end_reduction(name, nv, eds, x, check_actual_H=ch)
        total_q += q
        total_h += hc

    # 4. Materialized simple planar gadget checks (incl. full G_M for C_3 with small K and H!)
    m_small, _, _ = greedy_H_exact(Fraction(-2), Fraction(10, 9) * Fraction(2), Fraction(1, 100))
    H_mat = materialize_H(m_small)
    assert_simple_planar_dist4(H_mat)
    # Materialize a full G_M on C_3 minus edge (0,2), i.e., P_3^K U_{0,2} H
    K_mat = materialize_H([1])  # S_3 o K_2
    assert_simple_planar_dist4(K_mat)
    gm_n, gm_e = replace_and_glue(3, [(0, 1), (1, 2)], K_mat, glue=(0, 2, H_mat))
    assert_simple_planar_dist4((gm_n, gm_e, 0, 2))

    # Also test exact planar check on C_4 with K_mat and H_mat
    gm4_n, gm4_e = replace_and_glue(4, [(0, 1), (1, 2), (2, 3), (3, 0)], K_mat, glue=(0, 2, H_mat))
    assert_simple_planar_dist4((gm4_n, gm4_e, 0, 2))

    print(
        f"PASS: zero-float Fraction check OK; "
        f"lem1_lem2_5x=OK, lem3_ut<=delta=OK, "
        f"end_to_end_graphs={len(tests)} total_sign_queries={total_q} actual_H_checked={total_h}, "
        f"planar_simple_dist4_GM=OK (nx={HAS_NX}, gm4=({gm4_n}v,{len(gm4_e)}e))"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
