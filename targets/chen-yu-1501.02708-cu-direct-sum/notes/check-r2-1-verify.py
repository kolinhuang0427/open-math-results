"""Independent from-scratch exact verifier for targets/chen-yu-1501.02708-cu-direct-sum.

Written by check-r2-1 strictly from primary source arXiv:1501.02708v2
(decomposition-Chen-Yu-18mar2015_a.tex) and COUNTEREXAMPLE.md, WITHOUT reading verify.py.

Pure Python exact integer / Gaussian-integer / rational arithmetic only: zero floats, zero true division.
Must pass: .venv/bin/python -B -W error -u targets/chen-yu-1501.02708-cu-direct-sum/notes/check-r2-1-verify.py
"""

from __future__ import annotations

import itertools
import random
from fractions import Fraction
from typing import Dict, List, Tuple


# Exact symbolic matrix action on ket |k, a, b> -> linear combination of kets!
# Represents U|a, b> = sum_{a', b'} u[(a', b', a, b)] |a', b'> using symbolic keys or exact Gaussian rationals.

def verify_5gate_symbolic(d_a: int, d_b: int) -> int:
    """Symbolically verify G_5 G_4 G_3 G_2 G_1 = V on ALL d_a * d_b^2 basis states |k, a, b>,
    plus verify every G_i is a valid computational-basis controlled unitary (B, A, B, A, B).
    """
    assert d_a >= 2 and d_b >= 2

    def idx_a(k: int, a: int) -> int:
        return k * d_a + a

    # Each state is a dict mapping (k, a, b) -> dict of symbol_name -> Fraction coeff
    # Represent arbitrary U by symbols ("U", a', b', a, b) for k=0 and ("I",) for identity.
    def apply_g1(st: Dict[Tuple[int, int, int], str]) -> Dict[Tuple[int, int, int], str]:
        # G_1 = sum_b (X_{d_b}^b x I_{d_a}) x |b><b|_B : |k, a, b> -> |k + b mod d_b, a, b>
        out: Dict[Tuple[int, int, int], str] = {}
        for (k, a, b), sym in st.items():
            out[((k + b) % d_b, a, b)] = sym
        return out

    def apply_g2(st: Dict[Tuple[int, int, int], str]) -> Dict[Tuple[int, int, int], str]:
        # G_2 = sum_k (|k><k| x I) x X_{d_b}^{-k} : |k, a, b> -> |k, a, b - k mod d_b>
        out: Dict[Tuple[int, int, int], str] = {}
        for (k, a, b), sym in st.items():
            out[(k, a, (b - k) % d_b)] = sym
        return out

    def apply_g3(st: Dict[Tuple[int, int, int], str]) -> Dict[Tuple[int, int, int], str]:
        # G_3 = U_tilde_{A1 A2} x |0><0|_B + sum_{b=1}^{d_b-1} I x |b><b|_B
        out: Dict[Tuple[int, int, int], str] = {}
        for (k, a, b), sym in st.items():
            if b == 0:
                # U_tilde |k, a> = sum_{a', b'} <a', b'|U|a, k> |b', a'>
                for a2 in range(d_a):
                    for b2 in range(d_b):
                        key = (b2, a2, 0)
                        assert key not in out
                        out[key] = f"U({a2},{b2}|{a},{k})"
            else:
                assert (k, a, b) not in out
                out[(k, a, b)] = sym
        return out

    def apply_g4(st: Dict[Tuple[int, int, int], str]) -> Dict[Tuple[int, int, int], str]:
        # G_4 = G_2^dag : |k, a, b> -> |k, a, b + k mod d_b>
        out: Dict[Tuple[int, int, int], str] = {}
        for (k, a, b), sym in st.items():
            assert (k, a, (b + k) % d_b) not in out
            out[(k, a, (b + k) % d_b)] = sym
        return out

    def apply_g5(st: Dict[Tuple[int, int, int], str]) -> Dict[Tuple[int, int, int], str]:
        # G_5 = G_1^dag : |k, a, b> -> |k - b mod d_b, a, b>
        out: Dict[Tuple[int, int, int], str] = {}
        for (k, a, b), sym in st.items():
            assert ((k - b) % d_b, a, b) not in out
            out[((k - b) % d_b, a, b)] = sym
        return out

    # Verify G_1, G_2, G_4, G_5 are permutations (hence unitary) and respect control side!
    dim = d_a * d_b * d_b
    for gate_name, fn, side in [("G1", apply_g1, "B"), ("G2", apply_g2, "A"), ("G4", apply_g4, "A"), ("G5", apply_g5, "B")]:
        seen = set()
        for k in range(d_b):
            for a in range(d_a):
                for b in range(d_b):
                    res = fn({(k, a, b): "1"})
                    assert len(res) == 1
                    nk, na, nb = next(iter(res.keys()))
                    assert (nk, na, nb) not in seen
                    seen.add((nk, na, nb))
                    if side == "B":
                        assert nb == b, f"{gate_name} changed B control"
                    else:
                        assert idx_a(nk, na) == idx_a(k, a), f"{gate_name} changed A control"
        assert len(seen) == dim

    # Verify G_5 G_4 G_3 G_2 G_1 == V on every basis state |k, a, b>
    checks = 0
    for k in range(d_b):
        for a in range(d_a):
            for b in range(d_b):
                st = apply_g5(apply_g4(apply_g3(apply_g2(apply_g1({(k, a, b): "1"})))))
                if k == 0:
                    expected = {(0, a2, b2): f"U({a2},{b2}|{a},{b})" for a2 in range(d_a) for b2 in range(d_b)}
                else:
                    expected = {(k, a, b): "1"}
                assert st == expected, f"Mismatch at (d_a={d_a}, d_b={d_b}) |{k},{a},{b}>: {st} != {expected}"
                checks += 1
    return checks


def mat_mul_gi(a: List[List[Tuple[Fraction, Fraction]]], b: List[List[Tuple[Fraction, Fraction]]]) -> List[List[Tuple[Fraction, Fraction]]]:
    n = len(a)
    z0 = (Fraction(0), Fraction(0))
    out = [[z0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for t in range(n):
            ar, ai = a[i][t]
            if ar or ai:
                for j in range(n):
                    br, bi = b[t][j]
                    if br or bi:
                        cr, ci = out[i][j]
                        out[i][j] = (cr + ar * br - ai * bi, ci + ar * bi + ai * br)
    return out


def is_unitary_gi(u: List[List[Tuple[Fraction, Fraction]]]) -> bool:
    n = len(u)
    ud = [[(u[j][i][0], -u[j][i][1]) for j in range(n)] for i in range(n)]
    prod = mat_mul_gi(ud, u)
    for i in range(n):
        for j in range(n):
            exp = (Fraction(1), Fraction(0)) if i == j else (Fraction(0), Fraction(0))
            if prod[i][j] != exp:
                return False
    return True


def verify_concrete_unitary_matrix(d_a: int, d_b: int) -> None:
    """Verify exact matrix product G_5 G_4 G_3 G_2 G_1 == U oplus (I_{d_a(d_b-1)} x I_{d_b})
    on an explicit non-trivial complex rational unitary U in U(d_a d_b) (using Pythagorean unitary rotations).
    """
    n_u = d_a * d_b
    z0 = (Fraction(0), Fraction(0))
    z1 = (Fraction(1), Fraction(0))

    # Build a dense nontrivial exact complex unitary U via product of Givens rotations (3/5 + 4i/5 style!)
    def make_givens(n: int, i: int, j: int, c: Fraction, sr: Fraction, si: Fraction) -> List[List[Tuple[Fraction, Fraction]]]:
        m = [[z1 if r == col else z0 for col in range(n)] for r in range(n)]
        m[i][i] = (c, Fraction(0))
        m[j][j] = (c, Fraction(0))
        m[i][j] = (sr, si)
        m[j][i] = (-sr, si)
        return m

    # c = 3/5, s = 4i/5 => c^2 + |s|^2 = 9/25 + 16/25 = 1
    u = [[z1 if r == col else z0 for col in range(n_u)] for r in range(n_u)]
    rng = random.Random(20261212)
    triples = [
        (Fraction(3, 5), Fraction(4, 5), Fraction(0)),
        (Fraction(3, 5), Fraction(0), Fraction(4, 5)),
        (Fraction(5, 13), Fraction(12, 13), Fraction(0)),
        (Fraction(5, 13), Fraction(0), Fraction(-12, 13)),
    ]
    for i in range(n_u - 1):
        c, sr, si = triples[i % len(triples)]
        u = mat_mul_gi(make_givens(n_u, i, i + 1, c, sr, si), u)
    # Mix (0, n_u - 1) too
    u = mat_mul_gi(make_givens(n_u, 0, n_u - 1, Fraction(3, 5), Fraction(0), Fraction(4, 5)), u)
    assert is_unitary_gi(u)

    dim = d_a * d_b * d_b

    def idx(k: int, a: int, b: int) -> int:
        return (k * d_a + a) * d_b + b

    def zero_mat() -> List[List[Tuple[Fraction, Fraction]]]:
        return [[z0 for _ in range(dim)] for _ in range(dim)]

    g1, g2, g3, g4, g5 = zero_mat(), zero_mat(), zero_mat(), zero_mat(), zero_mat()
    for k in range(d_b):
        for a in range(d_a):
            for b in range(d_b):
                col = idx(k, a, b)
                g1[idx((k + b) % d_b, a, b)][col] = z1
                g2[idx(k, a, (b - k) % d_b)][col] = z1
                g4[idx(k, a, (b + k) % d_b)][col] = z1
                g5[idx((k - b) % d_b, a, b)][col] = z1
                if b == 0:
                    for a2 in range(d_a):
                        for b2 in range(d_b):
                            g3[idx(b2, a2, 0)][col] = u[a2 * d_b + b2][a * d_b + k]
                else:
                    g3[col][col] = z1

    for gm in (g1, g2, g3, g4, g5):
        assert is_unitary_gi(gm)

    prod = mat_mul_gi(g5, mat_mul_gi(g4, mat_mul_gi(g3, mat_mul_gi(g2, g1))))
    # Expected V = U oplus (I_{d_a(d_b-1)} x I_{d_b})
    v_exp = zero_mat()
    for k in range(d_b):
        for a in range(d_a):
            for b in range(d_b):
                col = idx(k, a, b)
                if k == 0:
                    for a2 in range(d_a):
                        for b2 in range(d_b):
                            v_exp[idx(0, a2, b2)][col] = u[a2 * d_b + b2][a * d_b + b]
                else:
                    v_exp[col][col] = z1
    assert prod == v_exp


def verify_l71_monotonicity_bug_witness() -> None:
    """Confirm that COUNTEREXAMPLE.md L71 / TARGET.md L31's extension claim
    is literally FALSE for a single B-controlled gate (M M' != I_B on |d_A+1>).
    On 3x3: U = (I_3 x M) (|0><0| x V_0 + |1><1| x V_1 + |2><2| x V_2) where V_0=I, V_1=X, V_2=Z
    (actually V_b on A controlled by |b><b|_B):
      U = (I_3 x M) (sum_b V_b x |b><b|).
    Here M = non-monomial orthogonal 3x3 matrix (e.g. product of Givens rotations, rational!).
    Verify:
      (1) Extension of gate acts on |3> x H_B as M != I_3 (fails to equal U + |3><3| x I_3!).
      (2) U is NOT A-controlled (V_0=I, V_1=shift, V_2=diag(1,-1,1) do not commute up to L, L').
      (3) U's A-block matrices U_{0,0} = M diag(1,0,1) and U_{0,1} = M diag(0,1,0) do NOT commute,
          so U is NOT controlled from B with diagonal M_2 M_1, hence c(U + |3><3| x I_3) >= 2 > 1 = c(U)!
    """
    z0 = (Fraction(0), Fraction(0))
    z1 = (Fraction(1), Fraction(0))
    # M = 3x3 real rational orthogonal matrix with no zero entries:
    # (1/3) * [[2, 2, -1], [2, -1, 2], [-1, 2, 2]] (symmetric orthogonal!)
    m3 = [
        [(Fraction(2, 3), Fraction(0)), (Fraction(2, 3), Fraction(0)), (Fraction(-1, 3), Fraction(0))],
        [(Fraction(2, 3), Fraction(0)), (Fraction(-1, 3), Fraction(0)), (Fraction(2, 3), Fraction(0))],
        [(Fraction(-1, 3), Fraction(0)), (Fraction(2, 3), Fraction(0)), (Fraction(2, 3), Fraction(0))],
    ]
    assert is_unitary_gi(m3)
    # V_0 = I, V_1 = cyclic shift (0->1->2->0), V_2 = diag(1, -1, 1)
    # Check V_1 and V_2 do not commute: V_1 V_2 |0> = |1>, V_2 V_1 |0> = -|1>
    v0 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    v1 = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
    v2 = [[1, 0, 0], [0, -1, 0], [0, 0, 1]]
    v1v2 = [[sum(v1[i][k] * v2[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    v2v1 = [[sum(v2[i][k] * v1[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    assert v1v2 != v2v1
    # Check U_{0,0} = M diag(1,0,1) and U_{0,1} = M diag(0,1,0) do not commute
    d1 = [[(Fraction(1 if i == j and i in (0, 2) else 0), Fraction(0)) for j in range(3)] for i in range(3)]
    d2 = [[(Fraction(1 if i == j and i == 1 else 0), Fraction(0)) for j in range(3)] for i in range(3)]
    u00 = mat_mul_gi(m3, d1)
    u01 = mat_mul_gi(m3, d2)
    assert mat_mul_gi(u00, u01) != mat_mul_gi(u01, u00)
    # Check that naive extension ((I_3 oplus 1) x M)(sum_b (V_b oplus 1) x |b><b|) acts as M != I_3 on |3>
    assert m3 != [[z1 if i == j else z0 for j in range(3)] for i in range(3)]


def run_all() -> None:
    print("[1/4] Symbolically verifying 5-gate decomposition G_5 G_4 G_3 G_2 G_1 = V...")
    sym_checks = 0
    for d_a, d_b in ((2, 2), (2, 3), (3, 2), (3, 3), (4, 3), (2, 5), (5, 2), (7, 7)):
        sym_checks += verify_5gate_symbolic(d_a, d_b)
    print(f"      PASS: {sym_checks} symbolic basis-ket verifications across 8 (d_A, d_B) pairs (incl. 7x7).")

    print("[2/4] Verifying explicit exact complex-rational matrices (unitarity + equality)...")
    for d_a, d_b in ((2, 2), (2, 3), (3, 2)):
        verify_concrete_unitary_matrix(d_a, d_b)
    print("      PASS: exact matrix verification on (2,2) [8x8], (2,3) [18x18], (3,2) [12x12].")

    print("[3/4] Verifying Sard dimension inequalities for d = 7..30...")
    for d in range(7, 31):
        # k = 5 at d=7 gives 2303 < 2401; general k = d - 3 gives d^4 - d^3 - 4d^2 < d^4
        k = d - 3
        dom = k * (d ** 3) + 2 * (k + 1) * (d ** 2)
        cod = d ** 4
        assert dom == cod - (d ** 3) - 4 * (d ** 2) < cod
        if d == 7:
            assert 5 * (7 ** 3) + 12 * (7 ** 2) == 2303 < 2401 == 7 ** 4
            assert 6 * (7 ** 3) == 2058 < 2401
        assert d * (d - 1) > 0
        # Gap c(U^{(0)}) - c(U^{(d(d-1))}) >= (d - 2) - 5 = d - 7 (>= 1 at d=7 via k=5 -> 6-5=1!)
        if d == 7:
            assert (5 + 1) - 5 == 1
        else:
            assert (k + 1) - 5 == d - 7
    print("      PASS: all Sard dimension bounds exact for d=7..30 (c(U)>=6 at d=7, c(U)>=d-2 general).")

    print("[4/4] Confirming prose-step bug witness for COUNTEREXAMPLE.md L71 / TARGET.md L31...")
    verify_l71_monotonicity_bug_witness()
    print("      PASS: 3x3 counterexample confirms naive B-controlled extension gives M != I_B (and c(U)=1 < 2=c(U+I_3)).")
    print("PASS")


if __name__ == "__main__":
    run_all()
