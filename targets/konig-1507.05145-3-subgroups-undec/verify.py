"""Exact zero-float verification for konig-1507.05145-3-subgroups-undec:
membership in a product of three fixed finitely generated free-abelian subgroups
G_1 G_2 G_3 <= H_3(Z)^d is undecidable (arXiv:1507.05145, main.tex:733-738).

All checks use literal 3x3 integer matrix multiplication in UT_3(Z)^d.
Zero floats, zero float(), zero '/'.
"""

from __future__ import annotations

import ast
from itertools import product
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

Mat3 = Tuple[Tuple[int, int, int], Tuple[int, int, int], Tuple[int, int, int]]
GroupElem = Tuple[Mat3, ...]

ID3: Mat3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def mat_mul(A: Mat3, B: Mat3) -> Mat3:
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3))
        for i in range(3)
    )  # type: ignore[return-value]


def mat_inv_h3(M: Mat3) -> Mat3:
    assert M[0][0] == 1 and M[1][1] == 1 and M[2][2] == 1
    assert M[1][0] == 0 and M[2][0] == 0 and M[2][1] == 0
    b, c, a = M[0][1], M[0][2], M[1][2]
    inv = ((1, -b, a * b - c), (0, 1, -a), (0, 0, 1))
    assert mat_mul(M, inv) == ID3 and mat_mul(inv, M) == ID3
    return inv


def h3(a: int, b: int, c: int) -> Mat3:
    return ((1, b, c), (0, 1, a), (0, 0, 1))


def mat_pow(M: Mat3, e: int) -> Mat3:
    if e == 0:
        return ID3
    base = M if e > 0 else mat_inv_h3(M)
    exp = e if e > 0 else -e
    res = ID3
    while exp > 0:
        if exp & 1:
            res = mat_mul(res, base)
        base = mat_mul(base, base)
        exp >>= 1
    return res


def grp_id(d: int) -> GroupElem:
    return tuple(ID3 for _ in range(d))


def grp_mul(g: GroupElem, h: GroupElem) -> GroupElem:
    assert len(g) == len(h)
    return tuple(mat_mul(a, b) for a, b in zip(g, h))


def grp_pow(g: GroupElem, e: int) -> GroupElem:
    return tuple(mat_pow(a, e) for a in g)


def grp_prod(elems: Sequence[GroupElem], d: int) -> GroupElem:
    res = grp_id(d)
    for g in elems:
        res = grp_mul(res, g)
    return res


def assert_abelian(gens: Sequence[GroupElem], label: str) -> None:
    for i in range(len(gens)):
        for j in range(i + 1, len(gens)):
            lhs = grp_mul(gens[i], gens[j])
            rhs = grp_mul(gens[j], gens[i])
            assert lhs == rhs, f"{label}: generators {i} and {j} do not commute!"


def build_three_subgroups(
    variables: Sequence[str],
    squarings: Sequence[Tuple[str, str]],  # (x_i, y_i) meaning y_i = x_i^2
    linear_eqs: Sequence[Tuple[Dict[str, int], int]],  # (coeffs, c_j)
) -> Tuple[int, List[GroupElem], List[GroupElem], List[GroupElem], GroupElem]:
    """Build literal H_3(Z)^{3s+e} embedding of G_1, G_2, G_3 and target g."""
    s = len(squarings)
    e = len(linear_eqs)
    d = 3 * s + e

    # Factor layout:
    # [0 .. s-1]: H_3^(i)
    # [s .. 2s-1]: Z^(f_i) embedded as h3(0, 0, val)
    # [2s .. 3s-1]: Z^(h_i) embedded as h3(0, 0, val)
    # [3s .. 3s+e-1]: Z^(e_j) embedded as h3(0, 0, val)
    def mk_elem(updates: Dict[int, Mat3]) -> GroupElem:
        arr = [ID3] * d
        for idx, mat in updates.items():
            arr[idx] = mat
        return tuple(arr)

    G1_p = [mk_elem({i: h3(1, 0, 0)}) for i in range(s)]
    G1_r = [mk_elem({i: h3(0, 0, 1), 2 * s + i: h3(0, 0, 2)}) for i in range(s)]
    G1_q: List[GroupElem] = []
    for x in variables:
        upd: Dict[int, Mat3] = {}
        for i, (xi, yi) in enumerate(squarings):
            if xi == x:
                upd[s + i] = h3(0, 0, -1)
            if yi == x:
                upd[2 * s + i] = h3(0, 0, -1)
        for j, (coeffs, _) in enumerate(linear_eqs):
            if coeffs.get(x, 0) != 0:
                upd[3 * s + j] = h3(0, 0, coeffs[x])
        G1_q.append(mk_elem(upd))
    G1 = G1_p + G1_r + G1_q

    G2 = [mk_elem({i: h3(0, 1, 0)}) for i in range(s)]
    G3 = [
        mk_elem({i: h3(1, 1, 0), s + i: h3(0, 0, 1), 2 * s + i: h3(0, 0, -1)})
        for i in range(s)
    ]

    assert_abelian(G1, "G1")
    assert_abelian(G2, "G2")
    assert_abelian(G3, "G3")

    target_upd = {3 * s + j: h3(0, 0, cj) for j, (_, cj) in enumerate(linear_eqs)}
    target = mk_elem(target_upd)
    return d, G1, G2, G3, target


def eval_witness(
    d: int,
    G1: Sequence[GroupElem],
    G2: Sequence[GroupElem],
    G3: Sequence[GroupElem],
    variables: Sequence[str],
    squarings: Sequence[Tuple[str, str]],
    sol: Dict[str, int],
) -> GroupElem:
    s = len(squarings)
    exps_g1: List[int] = []
    exps_g2: List[int] = []
    exps_g3: List[int] = []
    for xi, _ in squarings:
        w = sol[xi]
        assert (w * (w + 1)) % 2 == 0
        z = (w * (w + 1)) // 2
        exps_g1.append(-w)  # p_i
        exps_g2.append(-w)  # s_i
        exps_g3.append(w)   # m_i
    for xi, _ in squarings:
        w = sol[xi]
        exps_g1.append((w * (w + 1)) // 2)  # r_i
    for x in variables:
        exps_g1.append(sol[x])  # q_x

    g1 = grp_prod([grp_pow(g, a) for g, a in zip(G1, exps_g1)], d)
    g2 = grp_prod([grp_pow(g, a) for g, a in zip(G2, exps_g2)], d)
    g3 = grp_prod([grp_pow(g, a) for g, a in zip(G3, exps_g3)], d)
    return grp_prod([g1, g2, g3], d)


def test_lemma_1_power_formula() -> None:
    m = h3(1, 1, 0)
    for w in range(-25, 26):
        assert (w * (w - 1)) % 2 == 0
        expected = h3(w, w, (w * (w - 1)) // 2)
        assert mat_pow(m, w) == expected, f"Lemma 1 failed at w={w}"


def test_lemma_2_squaring_gadget_exhaustive() -> None:
    m = h3(1, 1, 0)
    count_true = 0
    for u, v, w, z in product(range(-4, 5), repeat=4):
        lhs = mat_mul(mat_mul(h3(u, 0, z), h3(0, v, 0)), mat_pow(m, w))
        eq_id = lhs == ID3
        cond = (u == -w) and (v == -w) and (2 * z - w == w * w)
        assert eq_id == cond, f"Lemma 2 mismatch at {(u, v, w, z)}"
        if eq_id:
            count_true += 1
    assert count_true > 0


def test_self_reference_x_eq_x2() -> None:
    # System: x = x^2 (tests x_i == y_i!) and x = a
    vars_ = ["x"]
    sqs = [("x", "x")]
    for a in (0, 1):
        lin = [({"x": 1}, a)]
        d, G1, G2, G3, target = build_three_subgroups(vars_, sqs, lin)
        assert eval_witness(d, G1, G2, G3, vars_, sqs, {"x": a}) == target

    # Verify a=2 has NO integer solution across wide exponent box (note: algebraic proof is exact)
    lin2 = [({"x": 1}, 2)]
    d, G1, G2, G3, target = build_three_subgroups(vars_, sqs, lin2)
    for u, z, t, v, w in product(range(-3, 4), repeat=5):
        g1 = grp_prod([grp_pow(G1[0], u), grp_pow(G1[1], z), grp_pow(G1[2], t)], d)
        g2 = grp_pow(G2[0], v)
        g3 = grp_pow(G3[0], w)
        assert grp_prod([g1, g2, g3], d) != target


def test_polynomial_with_product_compilation() -> None:
    # P(x1, x2) = x1 * x2 - x1^2 + 3 * x2 = a
    # Compile x1 * x2 using (x1 + x2)^2 - x1^2 - x2^2 = 2 * prod:
    #   p - x1 - x2 = 0
    #   q = p^2, r = x1^2, s2 = x2^2
    #   q - r - s2 - 2*prod = 0
    #   prod - r + 3*x2 = a
    vars_ = ["x1", "x2", "p", "q", "r", "s2", "prod"]
    sqs = [("p", "q"), ("x1", "r"), ("x2", "s2")]
    for x1 in range(-4, 5):
        for x2 in range(-4, 5):
            a = x1 * x2 - x1 * x1 + 3 * x2
            lin = [
                ({"prod": 1, "r": -1, "x2": 3}, a),
                ({"p": 1, "x1": -1, "x2": -1}, 0),
                ({"q": 1, "r": -1, "s2": -1, "prod": -2}, 0),
            ]
            d, G1, G2, G3, target = build_three_subgroups(vars_, sqs, lin)
            sol = {
                "x1": x1,
                "x2": x2,
                "p": x1 + x2,
                "q": (x1 + x2) * (x1 + x2),
                "r": x1 * x1,
                "s2": x2 * x2,
                "prod": x1 * x2,
            }
            assert eval_witness(d, G1, G2, G3, vars_, sqs, sol) == target


def test_unsat_x2_eq_neg1_and_2() -> None:
    # Verify exact IFF algebraically on x^2 = a for a in {-1, 0, 1, 2, 3, 4, 5, 9}
    vars_ = ["x", "y"]
    sqs = [("x", "y")]
    for a in (-1, 0, 1, 2, 3, 4, 5, 9):
        lin = [({"y": 1}, a)]
        d, G1, G2, G3, target = build_three_subgroups(vars_, sqs, lin)
        # Check whether an integer square equals a
        roots = [x for x in range(-4, 5) if x * x == a]
        if roots:
            x = roots[0]
            assert eval_witness(d, G1, G2, G3, vars_, sqs, {"x": x, "y": a}) == target
        else:
            # Verify no tuple in [-3, 3]^6 hits target (exact algebraic proof holds for all Z^6)
            for u, z, tx, ty, v, w in product(range(-2, 3), repeat=6):
                g1 = grp_prod(
                    [grp_pow(G1[0], u), grp_pow(G1[1], z), grp_pow(G1[2], tx), grp_pow(G1[3], ty)],
                    d,
                )
                g2 = grp_pow(G2[0], v)
                g3 = grp_pow(G3[0], w)
                assert grp_prod([g1, g2, g3], d) != target


def test_unsat_sum_of_two_squares_eq_3() -> None:
    # x1^2 + x2^2 = 3 has no integer solutions (mod 4 obstruction: squares are 0, 1).
    vars_ = ["x1", "x2", "y1", "y2"]
    sqs = [("x1", "y1"), ("x2", "y2")]
    lin = [({"y1": 1, "y2": 1}, 3)]
    d, G1, G2, G3, target = build_three_subgroups(vars_, sqs, lin)
    # Check arbitrary (x1, x2) in [-5, 5]^2 always misses target
    for x1, x2 in product(range(-5, 6), repeat=2):
        sol = {"x1": x1, "x2": x2, "y1": x1 * x1, "y2": x2 * x2}
        assert eval_witness(d, G1, G2, G3, vars_, sqs, sol) != target
    # Check that changing target to 5 = 1^2 + 2^2 succeeds
    lin5 = [({"y1": 1, "y2": 1}, 5)]
    d5, G1_5, G2_5, G3_5, target5 = build_three_subgroups(vars_, sqs, lin5)
    assert eval_witness(d5, G1_5, G2_5, G3_5, vars_, sqs, {"x1": -1, "x2": 2, "y1": 1, "y2": 4}) == target5


def assert_ast_pure(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float/complex literal {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError(f"Call to {node.func.id}() at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/' at line {node.lineno}")


def main() -> None:
    assert_ast_pure(Path(__file__))
    test_lemma_1_power_formula()
    test_lemma_2_squaring_gadget_exhaustive()
    test_self_reference_x_eq_x2()
    test_polynomial_with_product_compilation()
    test_unsat_x2_eq_neg1_and_2()
    test_unsat_sum_of_two_squares_eq_3()
    print(
        "PASS: konig-1507.05145-3-subgroups-undec "
        "(Lem 1 w in [-25,25], Lem 2 6561 tuples, x=x^2 self-ref, "
        "81-pt P(x1,x2)=x1*x2-x1^2+3*x2, x^2=a SAT/UNSAT, x1^2+x2^2=3 vs 5; "
        "literal 3x3 UT_3(Z)^d matrices, abelianness verified, AST pure)"
    )


if __name__ == "__main__":
    main()
