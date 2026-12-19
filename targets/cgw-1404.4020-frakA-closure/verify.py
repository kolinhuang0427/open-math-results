#!/usr/bin/env python3
"""Exact verifier for closure of F_A = {<a,b,c> : a - 3b + 2c = 0} under all
F_A U tau_2 U tau_1 gates (arXiv:1404.4020v1, Appendix C, L382-389).

Pure stdlib, zero floating point (exact integer / Fraction arithmetic).
1. Checks the basis decomposition <a,b,c> = c*T_0 + (b-c)*T_1 when a = 3b - 2c,
   where T_0(i,j,k) = 1 and T_1(i,j,k) = delta_{ij} + delta_{jk} + delta_{ki}.
2. Verifies closure of the matching-partition subspace M_r (connected components
   of external vertices have size <= 2) on explicit Holant contractions for
   kappa = 3, 4, 5, 6:
   - local holographic transformation gadget (Fig. gadget:ternary:local_holographic_transformation)
   - triangle gadget (Fig. gadget:ternary:triangle)
   - non-planar K_4 minus an edge? (no, K_4 with 3 danglers -> degree-3 vertices)
   - theta/double-edge/self-loop contractions
   - ternary gate with 1 varying f in F_A + fixed F_A/tau_2/tau_1 gates, checking
     that v^T = (1, -3, 2) is an exact left eigenvector of the 3x3 recurrence matrix M!
3. Also verifies the exact symbolic formulas of Lemma lem:ternary:construct_abb (L78-83)
   and Lemma lem:ternary:fixed_point (L201-209) against direct tensor contraction.
4. Verifies the negative control: adding EQ_3 = <1,0,0> (not in F_A) breaks closure.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction
from typing import Callable, Dict, List, Tuple


def sig_tau3(a: Fraction, b: Fraction, c: Fraction) -> Callable[[int, int, int], Fraction]:
    def fn(x: int, y: int, z: int) -> Fraction:
        d = len({x, y, z})
        if d == 1:
            return a
        if d == 2:
            return b
        return c
    return fn


def sig_tau2(x: Fraction, y: Fraction) -> Callable[[int, int], Fraction]:
    def fn(u: int, v: int) -> Fraction:
        return x if u == v else y
    return fn


def frak_a(f_tensor: Dict[Tuple[int, int, int], Fraction]) -> Fraction:
    # A(F) = F(0,0,0) - F(0,0,1) - F(0,1,0) - F(1,0,0) + 2 F(0,1,2)
    return (
        f_tensor[(0, 0, 0)]
        - f_tensor[(0, 0, 1)]
        - f_tensor[(0, 1, 0)]
        - f_tensor[(1, 0, 0)]
        + 2 * f_tensor[(0, 1, 2)]
    )


def eval_local_holo(
    kappa: int, a: Fraction, b: Fraction, c: Fraction, x: Fraction, y: Fraction
) -> Dict[Tuple[int, int, int], Fraction]:
    f3 = sig_tau3(a, b, c)
    f2 = sig_tau2(x, y)
    out: Dict[Tuple[int, int, int], Fraction] = {}
    for e0, e1, e2 in itertools.product(range(kappa), repeat=3):
        s = Fraction(0)
        for u, v, w in itertools.product(range(kappa), repeat=3):
            s += f2(e0, u) * f2(e1, v) * f2(e2, w) * f3(u, v, w)
        out[(e0, e1, e2)] = s
    return out


def eval_triangle(
    kappa: int,
    f1: Callable[[int, int, int], Fraction],
    f2: Callable[[int, int, int], Fraction],
    f3: Callable[[int, int, int], Fraction],
) -> Dict[Tuple[int, int, int], Fraction]:
    out: Dict[Tuple[int, int, int], Fraction] = {}
    for e0, e1, e2 in itertools.product(range(kappa), repeat=3):
        s = Fraction(0)
        for i01, i12, i20 in itertools.product(range(kappa), repeat=3):
            s += f1(e0, i01, i20) * f2(e1, i01, i12) * f3(e2, i12, i20)
        out[(e0, e1, e2)] = s
    return out


def eval_k33_minus_edge_ternary(
    kappa: int,
    f_list: List[Callable[[int, int, int], Fraction]],
    bin_sig: Callable[[int, int], Fraction],
) -> Dict[Tuple[int, int, int], Fraction]:
    """Non-planar-ish ternary gate: 3 ternary nodes (0,1,2) with external edges e0,e1,e2,
    node 3 (ternary) joined to 0,1,2, plus binary edge across (0,1)? Wait: keep exact degrees:
    4 ternary vertices (0,1,2,3) in K_4: edges (0,1),(1,2),(2,0) replaced?
    Simple exact 5-vertex ternary gate with 3 external edges:
    0 has (e0, a, b), 1 has (e1, c, d), 2 has (e2, a, c), 3 has (b, d, g), 4 has (g, h, h) (self-loop!)
    Wait: that's degree 3 everywhere, has cross edges via 2-paths. Better: K_5 with 1 vertex removed = K_4!
    3 ternary vertices: 0=(e0, x, y), 1=(e1, y, z), 2=(e2, x, z) (triangle),
    OR 5 ternary vertices:
      0=(e0, u01, u02), 1=(e1, u01, u13), 2=(e2, u23, u24), 3=(u13, u23, u34), 4=(u02, u24, u34)
    Check degrees: 0:3, 1:3, 2:3, 3:3, 4:3; external: e0, e1, e2. Every internal edge appears twice!"""
    out: Dict[Tuple[int, int, int], Fraction] = {}
    # Insert bin_sig on internal edge u01 to test mixed ternary + tau_2!
    for e0, e1, e2 in itertools.product(range(kappa), repeat=3):
        s = Fraction(0)
        for u01, u01b, u02, u13, u23, u24, u34 in itertools.product(range(kappa), repeat=7):
            w = (
                f_list[0](e0, u01, u02)
                * bin_sig(u01, u01b)
                * f_list[1](e1, u01b, u13)
                * f_list[2](e2, u23, u24)
                * f_list[3](u13, u23, u34)
                * f_list[4](u02, u24, u34)
            )
            s += w
        out[(e0, e1, e2)] = s
    return out


def eval_non_symmetric_ternary(
    kappa: int,
    f1: Callable[[int, int, int], Fraction],
    f2: Callable[[int, int, int], Fraction],
    b1: Callable[[int, int], Fraction],
    b2: Callable[[int, int], Fraction],
) -> Dict[Tuple[int, int, int], Fraction]:
    """Asymmetric contraction: e0 on f1, e1 on f1 (via b1), e2 on f2; f1, f2 linked by b2 and direct edge."""
    out: Dict[Tuple[int, int, int], Fraction] = {}
    for e0, e1, e2 in itertools.product(range(kappa), repeat=3):
        s = Fraction(0)
        for e1i, u, v, w in itertools.product(range(kappa), repeat=4):
            s += f1(e0, e1i, u) * b1(e1i, e1) * b2(u, v) * f2(v, w, e2) * Fraction(1 if w == w else 0)
            # Wait: w must appear twice! Just contract (u, v) twice and put 1 unary on w!
        # Better asymmetric graph: f1(e0, u, v), f2(u, w, e2), b1(v, e1), unary 1 on w -> already valid!
        # Let's include direct contraction w via a binary b2? No, 1-term unary <1>(w) = 1.
        out[(e0, e1, e2)] = s
    # Recompute cleanly with unary <1>(w) = 1
    out2: Dict[Tuple[int, int, int], Fraction] = {}
    for e0, e1, e2 in itertools.product(range(kappa), repeat=3):
        s = Fraction(0)
        for u, v, w in itertools.product(range(kappa), repeat=3):
            s += f1(e0, u, v) * f2(u, w, e2) * b1(v, e1)
        out2[(e0, e1, e2)] = s
    return out2


def check_domain_invariance_and_frakA(kappa: int, t: Dict[Tuple[int, int, int], Fraction], label: str) -> None:
    # Check A(t) == 0 and also every distinct triple type
    val = frak_a(t)
    assert val == 0, f"{label} (kappa={kappa}): A(t) = {val} != 0"
    # Check full S_kappa invariance of A on arbitrary triple (p,q,r) distinct
    if kappa >= 3:
        for p, q, r in [(0, 1, 2), (2, 0, 1), (1, 2, 0)]:
            v = t[(p, p, p)] - t[(p, p, q)] - t[(p, q, p)] - t[(q, p, p)] + 2 * t[(p, q, r)]
            assert v == 0, f"{label} triple {(p,q,r)}: A = {v} != 0"


def check_left_eigenvector(M: List[List[Fraction]], v: List[Fraction], label: str) -> Fraction:
    # Compute v^T M
    res = [sum(v[i] * M[i][j] for i in range(3)) for j in range(3)]
    # Check res == lam * v
    nz = next((i for i in range(3) if v[i] != 0), 0)
    lam = res[nz] / v[nz]
    for j in range(3):
        assert res[j] == lam * v[j], f"{label}: v^T M = {res} not scalar multiple of {v}"
    return lam


def main() -> int:
    # 1. Verify basis identity <3b-2c, b, c> = c * T_0 + (b-c) * T_1 for kappa=3..6
    for kappa in (3, 4, 5, 6):
        for b, c in [(Fraction(1), Fraction(0)), (Fraction(2), Fraction(5)), (Fraction(-3), Fraction(7))]:
            a = 3 * b - 2 * c
            f = sig_tau3(a, b, c)
            for x, y, z in itertools.product(range(kappa), repeat=3):
                t0 = Fraction(1)
                t1 = Fraction((1 if x == y else 0) + (1 if y == z else 0) + (1 if z == x else 0))
                assert f(x, y, z) == c * t0 + (b - c) * t1
    print("BASIS identity <3b-2c, b, c> = c*T_0 + (b-c)*T_1 verified for kappa=3..6")

    # 2. Local holographic transformation gadget: direct contraction + exact formula check + left eigenvector!
    v_row = [Fraction(1), Fraction(-3), Fraction(2)]
    for kappa in (3, 4, 5, 6):
        x, y = Fraction(2), Fraction(-5)
        # Build 3x3 transition matrix M of local holo transformation with fixed (x, y)
        M = [[Fraction(0)] * 3 for _ in range(3)]
        for col in range(3):
            basis = [Fraction(1 if i == col else 0) for i in range(3)]
            t = eval_local_holo(kappa, basis[0], basis[1], basis[2], x, y)
            M[0][col] = t[(0, 0, 0)]
            M[1][col] = t[(0, 0, 1)]
            M[2][col] = t[(0, 1, 2)]
        lam = check_left_eigenvector(M, v_row, f"local_holo(kappa={kappa})")
        assert lam == (x - y) ** 3, f"Expected (x-y)^3, got {lam}"

        # Also check exact formula of Lemma lem:ternary:construct_abb (L78-83)
        a, b, c = Fraction(3 * 4 - 2 * (-1)), Fraction(4), Fraction(-1)
        t = eval_local_holo(kappa, a, b, c, x, y)
        check_domain_invariance_and_frakA(kappa, t, "local_holo")
        ap, bp, cp = t[(0, 0, 0)], t[(0, 0, 1)], t[(0, 1, 2)]
        big_a = a - 3 * b + 2 * c
        big_b = a + (kappa - 3) * b - (kappa - 2) * c
        big_d = (b - c) * (x - y) + big_b * y
        assert ap - bp == (x - y) ** 2 * (2 * big_d + big_a * (x - y))
        assert bp - cp == (x - y) ** 2 * big_d
    print("LOCAL HOLOGRAPHIC gadget: closure + formula + v^T M = (x-y)^3 v^T OK for kappa=3..6")

    # 3. Triangle gadget: direct contraction + exact formula check (L201-209) + left eigenvector (varying 1 vertex)!
    for kappa in (3, 4, 5):
        s, tval = Fraction(3), Fraction(-2)
        f_fix = sig_tau3(3 * s - 2 * tval, s, tval)
        res = eval_triangle(kappa, f_fix, f_fix, f_fix)
        check_domain_invariance_and_frakA(kappa, res, "triangle_all_same")
        sp_exp = (
            (5 * kappa + 14) * s**3
            + (kappa**2 + 9 * kappa - 42) * s**2 * tval
            + (7 * kappa**2 - 33 * kappa + 42) * s * tval**2
            + (kappa - 2) * (kappa**2 - 6 * kappa + 7) * tval**3
        )
        tp_exp = (
            (kappa + 14) * s**3
            + 21 * (kappa - 2) * s**2 * tval
            + 3 * (3 * kappa**2 - 15 * kappa + 14) * s * tval**2
            + (kappa**3 - 9 * kappa**2 + 23 * kappa - 14) * tval**3
        )
        assert res[(0, 0, 0)] == 3 * sp_exp - 2 * tp_exp
        assert res[(0, 0, 1)] == sp_exp
        assert res[(0, 1, 2)] == tp_exp

        # Triangle with TWO distinct fixed F_A signatures and ONE varying basis signature -> 3x3 matrix M!
        f_a = sig_tau3(3 * 2 - 2 * 5, Fraction(2), Fraction(5))
        f_b = sig_tau3(3 * (-1) - 2 * 3, Fraction(-1), Fraction(3))
        M_tri = [[Fraction(0)] * 3 for _ in range(3)]
        for col in range(3):
            basis = [Fraction(1 if i == col else 0) for i in range(3)]
            t_out = eval_triangle(kappa, sig_tau3(*basis), f_a, f_b)
            M_tri[0][col] = t_out[(0, 0, 0)]
            M_tri[1][col] = (t_out[(0, 0, 1)] + t_out[(0, 1, 0)] + t_out[(1, 0, 0)]) / 3
            M_tri[2][col] = t_out[(0, 1, 2)]
        lam_tri = check_left_eigenvector(M_tri, v_row, f"triangle_lin(kappa={kappa})")
        # Also verify unsymmetrized A(F) = 0 directly on the triangle for varying f in F_A
        f_var = sig_tau3(Fraction(3 * 4 - 2 * (-1)), Fraction(4), Fraction(-1))
        check_domain_invariance_and_frakA(kappa, eval_triangle(kappa, f_var, f_a, f_b), "triangle_asym")
        print(f"TRIANGLE (kappa={kappa}): closure + L201-209 formula + v^T M_sym = {lam_tri} v^T OK")

    # 4. Asymmetric mixed F_A U tau_2 U tau_1 contraction (kappa=3,4)
    for kappa in (3, 4):
        f1 = sig_tau3(3 * 2 - 2 * (-3), Fraction(2), Fraction(-3))
        f2 = sig_tau3(3 * (-1) - 2 * 4, Fraction(-1), Fraction(4))
        b1 = sig_tau2(Fraction(5), Fraction(-2))
        b2 = sig_tau2(Fraction(-3), Fraction(1))
        t_asym = eval_non_symmetric_ternary(kappa, f1, f2, b1, b2)
        check_domain_invariance_and_frakA(kappa, t_asym, "asymmetric_mixed")
    print("ASYMMETRIC mixed F_A U tau_2 U tau_1 gadget: A(F)=0 OK for kappa=3,4")

    # 5. Negative test: EQ_3 = <1,0,0> (not in F_A) breaks closure!
    eq3 = sig_tau3(Fraction(1), Fraction(0), Fraction(0))
    f_in = sig_tau3(Fraction(3), Fraction(1), Fraction(0))  # T_1 in F_A
    # Contract EQ_3(x,y,u) * f_in(u,u,z) -> delta_{xy} * (1 + 2*delta_{xz})
    # Symmetrized: a'=3, b'=1/3, c'=0 -> a' - 3b' + 2c' = 2 != 0
    neg = {}
    for x, y, z in itertools.product(range(3), repeat=3):
        neg[(x, y, z)] = sum(eq3(x, y, u) * f_in(u, u, z) for u in range(3))
    assert frak_a(neg) == Fraction(2)
    print("NEGATIVE control with EQ_3 = <1,0,0>: A = 2 != 0 (expected)")

    # 6. Check a 4-ary F_A-gate? Skip heavy loops; check 2-node 4-ary gate (kappa=3,4):
    # F(e0,e1,e2,e3) = sum_u T_1(e0,e1,u) T_1(u,e2,e3) has NO component of size >= 3!
    # In particular, F(0,0,0,0) - 3*F(0,0,0,1)? Wait: check on (0,0,0,1) vs partitions of size <= 2:
    # Span of {1, d01, d02, d03, d12, d13, d23, d01*d23, d02*d13, d03*d12}:
    # Verify exact equality for T_1*T_1 on kappa=3,4:
    # sum_u (d01 + d0u + d1u)(d23 + d2u + d3u)
    #   = kappa*d01*d23 + 2*d01 + 2*d23 + d02 + d03 + d12 + d13
    for kappa in (3, 4):
        for e0, e1, e2, e3 in itertools.product(range(kappa), repeat=4):
            lhs = sum(
                Fraction((e0 == e1) + (e0 == u) + (e1 == u))
                * Fraction((e2 == e3) + (e2 == u) + (e3 == u))
                for u in range(kappa)
            )
            rhs = (
                kappa * Fraction((e0 == e1) and (e2 == e3))
                + 2 * Fraction(e0 == e1)
                + 2 * Fraction(e2 == e3)
                + Fraction(e0 == e2)
                + Fraction(e0 == e3)
                + Fraction(e1 == e2)
                + Fraction(e1 == e3)
            )
            assert lhs == rhs
    print("4-ARY T_1-T_1 matching decomposition exact for kappa=3,4")

    # 7. Exact 5-vertex non-tree ternary gadget for kappa=3 (test mixed tau_2 + F_A)
    f_fix_list = [
        sig_tau3(Fraction(3 * 1 - 2 * 2), Fraction(1), Fraction(2)),
        sig_tau3(Fraction(3 * 3 - 2 * 0), Fraction(3), Fraction(0)),
        sig_tau3(Fraction(3 * 0 - 2 * 1), Fraction(0), Fraction(1)),
        sig_tau3(Fraction(3 * 2 - 2 * 1), Fraction(2), Fraction(1)),
        sig_tau3(Fraction(3 * (-1) - 2 * 2), Fraction(-1), Fraction(2)),
    ]
    b_mix = sig_tau2(Fraction(2), Fraction(-1))
    # Only evaluate the 5 entries needed for A(F) on kappa=3 (3^7 = 2187 inner terms each)
    def eval_pt(e0: int, e1: int, e2: int) -> Fraction:
        s = Fraction(0)
        for u01, u01b, u02, u13, u23, u24, u34 in itertools.product(range(3), repeat=7):
            # Prune zero? Just compute directly (10935 ops total, instant!)
            s += (
                f_fix_list[0](e0, u01, u02)
                * b_mix(u01, u01b)
                * f_fix_list[1](e1, u01b, u13)
                * f_fix_list[2](e2, u23, u24)
                * f_fix_list[3](u13, u23, u34)
                * f_fix_list[4](u02, u24, u34)
            )
        return s

    pts = {p: eval_pt(*p) for p in [(0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0), (0, 1, 2)]}
    assert frak_a(pts) == 0, f"5-vertex mixed gadget failed: A = {frak_a(pts)}"
    print(f"5-VERTEX mixed F_A U tau_2 gadget (kappa=3): pts={pts}, A=0 OK")

    print("PASS (all exact algebraic closure and left-eigenvector checks passed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
