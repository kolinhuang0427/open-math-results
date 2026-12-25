"""Exact pure-integer verifier for Ferguson (E-JC 2001, #R9) p. 9 conjecture disproof.

Verifies:
  1. AST self-audit (no float, complex, Decimal, Fraction, Div, FloorDiv, Pow,
     eval, exec, compile, __import__, decimal, fractions, math, cmath, random).
  2. Exact Theorem 5 characterization against direct normal-play CGT comparisons
     on all (0, b; c, d) with 0 <= b, c, d <= 6.
  3. Direct normal-play minimax refutation G || (m +- 2) on (2, b; c, d) for
     c in {3, 4, 5}, b in [c+3, c+5], d in [2c+1, 2c+3], plus concrete checks
     for a=1 (equality) and a=3 (failure).
  4. Exhaustive proof-branch verification of Parts 1 and 2 across all
     3 <= c <= 10, c+3 <= b <= c+10, 2c+1 <= d <= 2c+10.
"""

import ast
from pathlib import Path


def ast_self_audit(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    banned_imports = {"decimal", "fractions", "math", "cmath", "random", "numpy", "scipy"}
    banned_names = {"float", "complex", "Decimal", "Fraction", "eval", "exec", "compile", "__import__"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"Banned literal {node.value!r} at line {node.lineno}")
        if isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                raise AssertionError(f"Banned operator {type(node.op).__name__} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned name {node.id!r} at line {node.lineno}")
        if isinstance(node, ast.Attribute) and node.attr in banned_names:
            raise AssertionError(f"Banned attribute {node.attr!r} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_imports:
                    raise AssertionError(f"Banned import {alias.name!r} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            mod_root = (node.module or "").split(".")[0]
            if mod_root in banned_imports:
                raise AssertionError(f"Banned import-from {node.module!r} at line {node.lineno}")
            for alias in node.names:
                if alias.name in banned_names or alias.name in banned_imports:
                    raise AssertionError(f"Banned imported symbol {alias.name!r} at line {node.lineno}")


def imin(x: int, y: int) -> int:
    return x if x < y else y


def left_moves(a: int, b: int, c: int, d: int):
    # Left subtracts k >= 1 from a column.
    mc = imin(a, c)
    for k in range(1, mc + 1):
        yield (a - k, b, c - k, d)
    md = imin(b, d)
    for k in range(1, md + 1):
        yield (a, b - k, c, d - k)


def right_moves(a: int, b: int, c: int, d: int):
    # Right subtracts k >= 1 from a row.
    ma = imin(a, b)
    for k in range(1, ma + 1):
        yield (a - k, b - k, c, d)
    mb = imin(c, d)
    for k in range(1, mb + 1):
        yield (a, b, c - k, d - k)


def thm5_value(b: int, c: int, d: int):
    """Exact value of (0, b; c, d) encoded as:
      ("dyad", num, exp) meaning num * 2^(-exp) with exp >= 0
      ("nim", k) meaning *k with k >= 0 (note ("nim", 0) == 0 == ("dyad", 0, 0))
    """
    neg = False
    if b < c:
        b, c = c, b
        neg = True
    if d <= c:
        if d == 0:
            return ("dyad", 0, 0)
        return ("nim", d)
    if b == c:
        return ("dyad", 0, 0)
    if d <= 2 * c:
        exp = 2 * c + 1 - d
        return ("dyad", -1 if neg else 1, exp)
    m = imin(d - 2 * c, b - c)
    return ("dyad", -m if neg else m, 0)


def make_evaluator():
    memo_dyad = {}
    memo_nim = {}
    memo_int = {}
    memo_sw = {}

    def left_wins_dyad(a: int, b: int, c: int, d: int, num: int, exp: int, turn: int) -> bool:
        """Left wins G + num * 2^(-exp) where turn=0 is Left, turn=1 is Right."""
        while exp > 0 and (num & 1) == 0:
            num = num >> 1
            exp = exp - 1
        key = (a, b, c, d, num, exp, turn)
        if key in memo_dyad:
            return memo_dyad[key]
        if turn == 0:
            for nm in left_moves(a, b, c, d):
                if left_wins_dyad(nm[0], nm[1], nm[2], nm[3], num, exp, 1):
                    memo_dyad[key] = True
                    return True
            if exp == 0:
                if num > 0 and left_wins_dyad(a, b, c, d, num - 1, 0, 1):
                    memo_dyad[key] = True
                    return True
            else:
                if left_wins_dyad(a, b, c, d, (num - 1) >> 1, exp - 1, 1):
                    memo_dyad[key] = True
                    return True
            memo_dyad[key] = False
            return False
        else:
            for nm in right_moves(a, b, c, d):
                if not left_wins_dyad(nm[0], nm[1], nm[2], nm[3], num, exp, 0):
                    memo_dyad[key] = False
                    return False
            if exp == 0:
                if num < 0 and not left_wins_dyad(a, b, c, d, num + 1, 0, 0):
                    memo_dyad[key] = False
                    return False
            else:
                if not left_wins_dyad(a, b, c, d, (num + 1) >> 1, exp - 1, 0):
                    memo_dyad[key] = False
                    return False
            memo_dyad[key] = True
            return True

    def left_wins_nim(a: int, b: int, c: int, d: int, nim: int, turn: int) -> bool:
        """Left wins G + *nim where turn=0 is Left, turn=1 is Right."""
        key = (a, b, c, d, nim, turn)
        if key in memo_nim:
            return memo_nim[key]
        if turn == 0:
            for nm in left_moves(a, b, c, d):
                if left_wins_nim(nm[0], nm[1], nm[2], nm[3], nim, 1):
                    memo_nim[key] = True
                    return True
            for s in range(nim):
                if left_wins_nim(a, b, c, d, s, 1):
                    memo_nim[key] = True
                    return True
            memo_nim[key] = False
            return False
        else:
            for nm in right_moves(a, b, c, d):
                if not left_wins_nim(nm[0], nm[1], nm[2], nm[3], nim, 0):
                    memo_nim[key] = False
                    return False
            for s in range(nim):
                if not left_wins_nim(a, b, c, d, s, 0):
                    memo_nim[key] = False
                    return False
            memo_nim[key] = True
            return True

    def left_wins_int(a: int, b: int, c: int, d: int, s: int, turn: int) -> bool:
        key = (a, b, c, d, s, turn)
        if key in memo_int:
            return memo_int[key]
        if turn == 0:
            for nm in left_moves(a, b, c, d):
                if left_wins_int(nm[0], nm[1], nm[2], nm[3], s, 1):
                    memo_int[key] = True
                    return True
            if s > 0 and left_wins_int(a, b, c, d, s - 1, 1):
                memo_int[key] = True
                return True
            memo_int[key] = False
            return False
        else:
            for nm in right_moves(a, b, c, d):
                if not left_wins_int(nm[0], nm[1], nm[2], nm[3], s, 0):
                    memo_int[key] = False
                    return False
            if s < 0 and not left_wins_int(a, b, c, d, s + 1, 0):
                memo_int[key] = False
                return False
            memo_int[key] = True
            return True

    def left_wins_sw(a: int, b: int, c: int, d: int, s_left: int, s_right: int, turn: int) -> bool:
        """Left wins G + {s_left | s_right} where s_left, s_right are integers."""
        key = (a, b, c, d, s_left, s_right, turn)
        if key in memo_sw:
            return memo_sw[key]
        if turn == 0:
            for nm in left_moves(a, b, c, d):
                if left_wins_sw(nm[0], nm[1], nm[2], nm[3], s_left, s_right, 1):
                    memo_sw[key] = True
                    return True
            if left_wins_int(a, b, c, d, s_left, 1):
                memo_sw[key] = True
                return True
            memo_sw[key] = False
            return False
        else:
            for nm in right_moves(a, b, c, d):
                if not left_wins_sw(nm[0], nm[1], nm[2], nm[3], s_left, s_right, 0):
                    memo_sw[key] = False
                    return False
            if not left_wins_int(a, b, c, d, s_right, 0):
                memo_sw[key] = False
                return False
            memo_sw[key] = True
            return True

    return left_wins_dyad, left_wins_nim, left_wins_sw


def main() -> None:
    self_path = Path(__file__).resolve()
    ast_self_audit(self_path)
    print("AST_SELF_AUDIT=PASS")

    left_wins_dyad, left_wins_nim, left_wins_sw = make_evaluator()

    # Suite 1: verify Theorem 5 + transposition identity on 0 <= b, c, d <= 6.
    thm5_checked = 0
    for b in range(7):
        for c in range(7):
            for d in range(7):
                val = thm5_value(b, c, d)
                if val[0] == "dyad":
                    num, exp = val[1], val[2]
                    # Check G - val = 0 is a P-position (Left loses first, Right loses first).
                    l_first = left_wins_dyad(0, b, c, d, -num, exp, 0)
                    r_first = not left_wins_dyad(0, b, c, d, -num, exp, 1)
                    assert not l_first and not r_first, (b, c, d, val, l_first, r_first)
                else:
                    nim = val[1]
                    l_first = left_wins_nim(0, b, c, d, nim, 0)
                    r_first = not left_wins_nim(0, b, c, d, nim, 1)
                    assert not l_first and not r_first, (b, c, d, val, l_first, r_first)
                thm5_checked += 1
    print(f"SUITE1_OK thm5_checked={thm5_checked}")

    # Suite 2: direct normal-play minimax refutation for a=2, c in {3,4,5}.
    a2_refuted = 0
    for c in (3, 4, 5):
        for b in range(c + 3, c + 6):
            for d in range(2 * c + 1, 2 * c + 4):
                m = imin(b - c, 2 + d - 2 * c)
                l_beats = left_wins_sw(2, b, c, d, -m + 2, -m - 2, 0)
                r_beats = not left_wins_sw(2, b, c, d, -m + 2, -m - 2, 1)
                assert l_beats and r_beats, (2, b, c, d, m, l_beats, r_beats)
                a2_refuted += 1
    # Concrete smallest witness (2, 6; 3, 7): m=3, conj {5|1}, verify Left Col1 k=1 & Right Row1 k=1 win!
    assert left_wins_sw(1, 6, 2, 7, -1, -5, 1), "G1=(1,6;2,7) must win for Left with Right to move"
    assert not left_wins_sw(1, 5, 3, 7, -1, -5, 0), "H1=(1,5;3,7) must win for Right with Left to move"
    print(f"SUITE2_OK a2_confused_count={a2_refuted} witness=(2,6,3,7) m=3 sw=(5|1)")

    # Suite 3: sanity checks for a=1 (holds on tested grid) and a=3 (also fails).
    a1_ok = 0
    for c in (2, 3, 4):
        for b in range(c + 2, c + 5):
            for d in range(2 * c + 1, 2 * c + 4):
                m = imin(b - c, 1 + d - 2 * c)
                l_beats = left_wins_sw(1, b, c, d, -m + 1, -m - 1, 0)
                r_beats = not left_wins_sw(1, b, c, d, -m + 1, -m - 1, 1)
                assert not l_beats and not r_beats, (1, b, c, d, m, l_beats, r_beats)
                a1_ok += 1
    a3_refuted = 0
    for (c, b, d) in ((4, 8, 9), (4, 10, 11), (5, 9, 11)):
        m = imin(b - c, 3 + d - 2 * c)
        l_beats = left_wins_sw(3, b, c, d, -m + 3, -m - 3, 0)
        r_beats = not left_wins_sw(3, b, c, d, -m + 3, -m - 3, 1)
        assert l_beats and r_beats, (3, b, c, d, m, l_beats, r_beats)
        a3_refuted += 1
    print(f"SUITE3_OK a1_equal={a1_ok} a3_confused={a3_refuted}")

    # Suite 4: exhaustive branch checks matching Parts 1 and 2 of COUNTEREXAMPLE.md.
    triples_checked = 0
    branches_checked = 0
    for c in range(3, 11):
        for b in range(c + 3, c + 11):
            for d in range(2 * c + 1, 2 * c + 11):
                m = imin(b - c, 2 + d - 2 * c)
                assert m >= 3
                # Part 1(1): (0, b; c-2, d) = m + 2
                assert thm5_value(b, c - 2, d) == ("dyad", m + 2, 0)
                # Part 1(2): (0, b-1; c-1, d) = m
                assert thm5_value(b - 1, c - 1, d) == ("dyad", m, 0)
                # Part 1(3): (1, b; 0, d-c+1) = (0, d-c+1; 1, b) = m + c - 2 >= m + 1
                v13 = thm5_value(d - c + 1, 1, b)
                assert v13 == ("dyad", m + c - 2, 0) and v13[1] >= m + 1
                # Part 1(4): k in 1..c-2 -> (0, b; c-2-k, d-k) = m + 2 + k
                for k in range(1, c - 1):
                    v14 = thm5_value(b, c - 2 - k, d - k)
                    assert v14 == ("dyad", m + 2 + k, 0)
                    branches_checked += 1
                # Part 2(1): (0, b-2; c, d) = m - 2
                assert thm5_value(b - 2, c, d) == ("dyad", m - 2, 0)
                # Part 2(2): (0, b-1; c-1, d) = m
                assert thm5_value(b - 1, c - 1, d) == ("dyad", m, 0)
                # Part 2(3a, 3b): k in 1..min(b-1, d)
                for k in range(1, imin(b - 1, d) + 1):
                    if b - 1 - k >= 1:
                        vx = thm5_value(b - 2 - k, c, d - k)
                        if vx[0] == "dyad":
                            num, exp = vx[1], vx[2]
                            # Check num * 2^(-exp) < m - 2 (strictly).
                            scale = 1
                            for _ in range(exp):
                                scale = scale * 2
                            assert num < (m - 2) * scale, (b, c, d, k, vx, m)
                        else:
                            # Nimber *t satisfies *t < 1 <= m - 2.
                            assert m - 2 >= 1
                    else:
                        # Y = (1, 0; c, d-b+1) = -(0, d-b+1; 1, c) <= 1 < m + 2
                        vy = thm5_value(d - b + 1, 1, c)
                        if vy[0] == "dyad":
                            assert vy[2] == 0 and -vy[1] <= 1 and -vy[1] < m + 2
                        else:
                            assert m + 2 >= 5
                    branches_checked += 1
                triples_checked += 1
    print(f"SUITE4_OK triples={triples_checked} branches={branches_checked}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
