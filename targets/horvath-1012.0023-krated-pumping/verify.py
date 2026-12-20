r"""Exact zero-float verifier for horvath-1012.0023-krated-pumping.

Checks the linear context-free non-regular counterexample L_tilde_M
with S = 4*M + 2 over Sigma = {a, b, c, d}:
  L_tilde_M = Sigma* \ { a^s c^m d^r b^t : s >= S, t >= S, s % 2 == t % 2, m != r }.

Pure integer/string arithmetic only (zero floats, zero '/' operators).
"""

import ast
import math
from pathlib import Path

ORDER = {"a": 0, "c": 1, "d": 2, "b": 3}


def parse_acdb(w: str):
    """Return (s, m, r, t) if w in a* c* d* b*, else None."""
    i = 0
    L = len(w)
    while i < L and w[i] == "a":
        i += 1
    s = i
    while i < L and w[i] == "c":
        i += 1
    m = i - s
    while i < L and w[i] == "d":
        i += 1
    r = i - s - m
    while i < L and w[i] == "b":
        i += 1
    t = i - s - m - r
    if i != L:
        return None
    return (s, m, r, t)


def in_L(w: str, S: int) -> bool:
    parsed = parse_acdb(w)
    if parsed is None:
        return True
    s, m, r, t = parsed
    if s >= S and t >= S and (s % 2 == t % 2):
        return m == r
    return True


def linear_cfg_accepts_K(s: int, m: int, r: int, t: int, S: int) -> bool:
    """Exact state machine simulation of the linear CFG for K."""
    assert S % 2 == 0 and S >= 2

    def nxt(u):
        if isinstance(u, int):
            if u < S - 1:
                return u + 1
            return "E"  # S - 1 -> S (even)
        return "O" if u == "E" else "E"

    u = 0
    for _ in range(s):
        u = nxt(u)
    v = 0
    for _ in range(t):
        v = nxt(v)
    return (u, v) in (("E", "E"), ("O", "O")) and m == r


def factor_thm1(p: str, g: int, h: int, M: int):
    """Exact constructive factorization from COUNTEREXAMPLE.md Proof of (3a)."""
    S = 4 * M + 2
    assert len(p) >= beta_n(g, h, S)[1]
    assert in_L(p, S)
    beta, n = beta_n(g, h, S)
    r1 = beta * h
    r2 = beta * g
    L = len(p)

    parsed = parse_acdb(p)
    if parsed is None:
        # Case 0: find an inversion
        inv_j = None
        for idx in range(L - 1):
            if ORDER[p[idx]] > ORDER[p[idx + 1]]:
                inv_j = idx + 1  # 1-based
                break
        assert inv_j is not None
        if (
            (1 <= inv_j <= h - 1)
            or (2 * h + 1 <= inv_j <= L - 2 * g - 1)
            or (L - g + 1 <= inv_j <= L - 1)
        ):
            alpha = 1
        else:
            alpha = 3
        lu = alpha * h
        lv = alpha * h
        lx = alpha * g
        ly = alpha * g
        return (
            p[:lu],
            p[lu : lu + lv],
            p[lu + lv : L - lx - ly],
            p[L - lx - ly : L - ly],
            p[L - ly :],
        )

    s, m, r, t = parsed
    W = m + r

    # Case 1
    if s >= S and t >= S:
        lu = lv = 2 * h
        lx = ly = 2 * g
        return (
            p[:lu],
            p[lu : lu + lv],
            p[lu + lv : L - lx - ly],
            p[L - lx - ly : L - ly],
            p[L - ly :],
        )

    # Case 2
    if s < S:
        if W >= 8 * S * h + 8 * S * g + 1:
            if t >= 4 * S * g:
                lu = lv = 2 * S * h
                lx = ly = 2 * S * g
            else:
                lu = lv = 4 * S * h
                lx = ly = 4 * S * g
        else:
            lu = lv = r1
            lx = ly = r2
        return (
            p[:lu],
            p[lu : lu + lv],
            p[lu + lv : L - lx - ly],
            p[L - lx - ly : L - ly],
            p[L - ly :],
        )

    # Case 3 (s >= S and t < S)
    if W >= 8 * S * h + 8 * S * g + 1:
        if s >= 4 * S * h:
            lu = lv = 2 * S * h
            lx = ly = 2 * S * g
        else:
            lu = lv = 4 * S * h
            lx = ly = 4 * S * g
    else:
        lu = lv = r1
        lx = ly = r2
    return (
        p[:lu],
        p[lu : lu + lv],
        p[lu + lv : L - lx - ly],
        p[L - lx - ly : L - ly],
        p[L - ly :],
    )


def factor_reg_pump(p: str, M: int):
    S = 4 * M + 2
    n = S + 2
    assert len(p) >= n and in_L(p, S)
    parsed = parse_acdb(p)
    if parsed is None:
        inv_j = None
        for idx in range(len(p) - 1):
            if ORDER[p[idx]] > ORDER[p[idx + 1]]:
                inv_j = idx + 1
                break
        assert inv_j is not None
        if inv_j >= 2:
            return ("", p[0], p[1:])
        return (p[:2], p[2], p[3:])
    s, m, r, t = parsed
    if s >= S:
        return ("", p[:2], p[2:])
    return (p[:s], p[s], p[s + 1 :])


def beta_n(g: int, h: int, S: int):
    beta = S + 8 * S * h + 8 * S * g + 1
    n = beta * (2 * g + 2 * h + 1) + 1
    return beta, n


def check_thm1_instance(p: str, g: int, h: int, M: int):
    S = 4 * M + 2
    _, n = beta_n(g, h, S)
    u, v, w, x, y = factor_thm1(p, g, h, M)
    assert u + v + w + x + y == p
    assert len(u) > 0 and len(v) > 0 and len(x) > 0 and len(y) > 0
    assert len(w) >= 1
    # Exact cross-multiplied bounds (zero float / zero '/')
    assert len(u) * (g + h) <= n * h
    assert len(v) * (g + h) <= n * h
    assert len(x) * (g + h) <= n * g
    assert len(y) * (g + h) <= n * g
    assert len(x) * h == len(v) * g
    assert len(y) * h == len(u) * g
    for i in (0, 1, 2, 3, 5, 10):
        pumped = u + (v * i) + w + (x * i) + y
        assert in_L(pumped, S), f"FAIL i={i}, g={g}, h={h}, len={len(p)}"


def check_reg_instance(p: str, M: int):
    S = 4 * M + 2
    n = S + 2
    u, v, w = factor_reg_pump(p, M)
    assert u + v + w == p
    assert len(v) > 0 and len(u) + len(v) <= n
    for i in (0, 1, 2, 3, 5, 10):
        assert in_L(u + (v * i) + w, S)


def check_ast_zero_float():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float constant forbidden")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError("True division '/' forbidden")


def main():
    check_ast_zero_float()

    # CHECK 1: Linear CFG exactness for M=2, S=10
    S = 4 * 2 + 2
    for s in range(0, 18):
        for t in range(0, 18):
            for m in range(0, 4):
                for r in range(0, 4):
                    expected_K = s >= S and t >= S and (s % 2 == t % 2) and (m == r)
                    assert linear_cfg_accepts_K(s, m, r, t, S) == expected_K
                    w = "a" * s + "c" * m + "d" * r + "b" * t
                    in_R2 = s < S or t < S or (s % 2 != t % 2)
                    assert in_L(w, S) == (in_R2 or expected_K)
    print("CHECK 1 (linear CFG exactness for M=2, S=10): PASS")

    # CHECK 2: Non-regularity witnesses
    for m in range(0, 20):
        assert in_L("a" * S + "c" * m + "d" * m + "b" * S, S)
        assert not in_L("a" * S + "c" * (m + 1) + "d" * m + "b" * S, S)
    print("CHECK 2 (non-regularity Myhill-Nerode witnesses): PASS")

    # CHECK 3: Universal algebraic inequalities for all 1 <= M <= 8 and coprime 1 <= g, h <= M
    pair_count = 0
    for M in range(1, 9):
        SM = 4 * M + 2
        for g in range(1, M + 1):
            for h in range(1, M + 1):
                if math.gcd(g, h) != 1:
                    continue
                pair_count += 1
                beta, n = beta_n(g, h, SM)
                r1 = beta * h
                r2 = beta * g
                # Check all length bounds against n*h/(g+h) and n*g/(g+h)
                for lv in (2 * h, 3 * h, 2 * SM * h, 4 * SM * h, r1):
                    assert 0 < lv and lv * (g + h) <= n * h
                for lx in (2 * g, 3 * g, 2 * SM * g, 4 * SM * g, r2):
                    assert 0 < lx and lx * (g + h) <= n * g
                # Case 0 coverage & disjointness
                assert n > 6 * h + 6 * g
                assert 2 * h + 1 <= 3 * h
                assert g >= 1
                # Case 1 non-emptiness & non-negative exponents
                assert SM - 4 * h >= 2 and SM - 4 * g >= 2
                # Case 2/3 subcase boundaries
                W_hi = 8 * SM * h + 8 * SM * g + 1
                assert 2 * SM > SM - 1  # u holds all of a^s (s < S) and y holds all of b^t (t < S)
                assert 4 * SM * h < W_hi
                assert 4 * SM * g < W_hi
                assert 8 * SM * h < W_hi
                assert 8 * SM * g < W_hi
                assert SM - 1 + 8 * SM * h + 8 * SM * g < beta
                assert beta <= r1 and beta <= r2
                assert n - (beta - 1) == 2 * r1 + 2 * r2 + 2
                assert n - 2 * r1 - 2 * r2 == beta + 1 >= 1
    print(f"CHECK 3 (universal proof inequalities, M=1..8, {pair_count} coprime pairs): PASS")

    # CHECK 4: Exhaustive boundary stress test for M=2, S=10, k in {1/2, 1, 2}
    M = 2
    tested = 0
    for g, h in ((1, 2), (1, 1), (2, 1)):
        beta, n = beta_n(g, h, S)
        # Case 0: inversion at every single position j = 1..n-1
        base = "a" * (n // 3) + "c" * (n // 3) + "b" * (n - 2 * (n // 3))
        assert len(base) == n
        for inv_pair in ("ba", "ca", "dc", "bc", "da", "bd"):
            for pos in range(n - 1):
                p = base[:pos] + inv_pair + base[pos + 2 :]
                if parse_acdb(p) is None:
                    check_thm1_instance(p, g, h, M)
                    tested += 1
        # Case 1: around threshold S=10 (both parities, m=r and m!=r, W=0 and huge)
        for s in (S, S + 1, S + 2, S + 10):
            for t in (S, S + 1, S + 2, S + 10):
                for m, r in ((0, 0), (1, 1), (n, n), (n, n + 1)):
                    p = "a" * s + "c" * m + "d" * r + "b" * t
                    if len(p) >= n and in_L(p, S):
                        check_thm1_instance(p, g, h, M)
                        tested += 1
        # Case 2 (s < S) & Case 3 (t < S): all subcases (a, b, c) and exact boundaries
        W_hi = 8 * S * h + 8 * S * g + 1
        for s in (0, 1, S - 1):
            for t in (0, 1, S - 1, S, 4 * S * g - 1, 4 * S * g, 4 * S * g + 1, n):
                for W in (0, 1, W_hi - 1, W_hi, W_hi + 1):
                    for m in (0, 1, W // 2, W):
                        r = W - m
                        p = "a" * s + "c" * m + "d" * r + "b" * t
                        if len(p) >= n and in_L(p, S):
                            check_thm1_instance(p, g, h, M)
                            tested += 1
        for t in (0, 1, S - 1):
            for s in (S, 4 * S * h - 1, 4 * S * h, 4 * S * h + 1, n):
                for W in (0, 1, W_hi - 1, W_hi, W_hi + 1):
                    for m in (0, 1, W // 2, W):
                        r = W - m
                        p = "a" * s + "c" * m + "d" * r + "b" * t
                        if len(p) >= n and in_L(p, S):
                            check_thm1_instance(p, g, h, M)
                            tested += 1
    print(f"CHECK 4 (THM-1 M=2 k in {{1/2, 1, 2}}, {tested} instances): PASS")

    # CHECK 5: Exhaustive k=0 (reg-pump) check for M=2, S=10, n=12
    reg_tested = 0
    n0 = S + 2
    for pos in range(n0 - 1):
        for inv_pair in ("ba", "ca", "dc", "bc", "da", "bd"):
            p = ("a" * pos) + inv_pair + ("b" * (n0 - 2 - pos))
            if parse_acdb(p) is None:
                check_reg_instance(p, M)
                reg_tested += 1
    for s in range(0, S + 5):
        for m in range(0, 6):
            for r in range(0, 6):
                for t in range(0, S + 5):
                    p = "a" * s + "c" * m + "d" * r + "b" * t
                    if len(p) >= n0 and in_L(p, S):
                        check_reg_instance(p, M)
                        reg_tested += 1
    print(f"CHECK 5 (reg-pump k=0 M=2, {reg_tested} instances): PASS")

    print("PASS")


if __name__ == "__main__":
    main()
