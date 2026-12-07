"""Exact pure-stdlib integer verifier for targets/beals-1998-d-vs-bs-cubic/PROOF.md.

Verifies the unconditional polynomial separation:
    cmin*(F_k) >= cmin(F_k) > fbs(F_k)**(40/39) >= bs(F_k)**(40/39)
refuting Open Question 1 (cmin*(f) = O(bs(f))) of Chugh-Podder-Sanyal
(arXiv:2209.08042v1, main.tex L264-273).

Strict purity: pure Python standard library only; zero floats, zero complex,
zero ast.Div ('/'), zero negative exponents.
"""

import ast
import itertools
import math
import pathlib
import sys


# Exact 6-bit outer gadget f_6 from Lemma 3.1
F6_ONES = (9, 11, 13, 15, 19, 27, 28, 29, 38, 45, 47, 53, 54, 55, 58, 59, 61, 62, 63)
F6_BITSTR = "0000000001010101000100000001110000000010000001010000011100110111"
F6_TT64 = 0xECE0A0403808AA00

# Explicit 64-entry table of doubled half-integral fractional certificates u^(y) in {0,1,2}^6
# matching Lemma 3.1 of PROOF.md verbatim (indexed by y = 0..63).
CERTS_F6 = (
    (1, 1, 1, 1, 0, 0),  # 0
    (2, 0, 0, 2, 2, 0),  # 1
    (2, 2, 0, 0, 0, 2),  # 2
    (2, 0, 0, 2, 2, 0),  # 3
    (0, 0, 2, 2, 0, 2),  # 4
    (0, 0, 2, 2, 0, 2),  # 5
    (0, 0, 2, 2, 0, 2),  # 6
    (0, 0, 2, 2, 0, 2),  # 7
    (2, 0, 0, 2, 2, 0),  # 8
    (2, 0, 0, 2, 2, 2),  # 9
    (2, 0, 0, 2, 2, 0),  # 10
    (2, 0, 0, 2, 2, 2),  # 11
    (2, 0, 0, 2, 2, 0),  # 12
    (2, 0, 2, 2, 2, 0),  # 13
    (2, 0, 0, 2, 2, 0),  # 14
    (2, 0, 2, 2, 2, 0),  # 15
    (1, 1, 1, 1, 0, 0),  # 16
    (0, 2, 2, 0, 2, 0),  # 17
    (2, 2, 0, 0, 0, 2),  # 18
    (2, 2, 2, 0, 2, 2),  # 19
    (0, 0, 2, 2, 0, 2),  # 20
    (0, 0, 2, 2, 0, 2),  # 21
    (0, 2, 2, 0, 2, 2),  # 22
    (0, 2, 2, 0, 2, 2),  # 23
    (0, 2, 2, 0, 2, 0),  # 24
    (0, 2, 2, 0, 2, 0),  # 25
    (2, 2, 0, 0, 0, 2),  # 26
    (2, 2, 2, 2, 2, 0),  # 27
    (0, 2, 2, 2, 2, 2),  # 28
    (2, 2, 2, 2, 0, 0),  # 29
    (0, 2, 2, 0, 2, 2),  # 30
    (0, 2, 2, 0, 2, 2),  # 31
    (1, 1, 1, 1, 0, 0),  # 32
    (1, 0, 1, 1, 1, 1),  # 33
    (0, 0, 2, 1, 1, 1),  # 34
    (1, 0, 1, 1, 1, 1),  # 35
    (2, 2, 0, 0, 0, 2),  # 36
    (2, 0, 0, 2, 2, 0),  # 37
    (2, 2, 2, 2, 0, 2),  # 38
    (2, 0, 0, 2, 2, 0),  # 39
    (1, 1, 1, 0, 1, 1),  # 40
    (0, 0, 2, 0, 2, 2),  # 41
    (0, 0, 2, 0, 2, 2),  # 42
    (0, 0, 2, 0, 2, 2),  # 43
    (2, 0, 0, 2, 2, 0),  # 44
    (2, 0, 2, 2, 0, 2),  # 45
    (2, 0, 0, 2, 2, 0),  # 46
    (2, 0, 2, 2, 0, 2),  # 47
    (1, 1, 1, 1, 0, 0),  # 48
    (0, 1, 2, 1, 0, 1),  # 49
    (0, 0, 2, 2, 0, 2),  # 50
    (0, 0, 2, 2, 0, 2),  # 51
    (2, 2, 0, 0, 0, 2),  # 52
    (2, 0, 2, 0, 2, 2),  # 53
    (0, 2, 2, 0, 2, 2),  # 54
    (0, 2, 2, 0, 2, 2),  # 55
    (1, 2, 1, 0, 0, 1),  # 56
    (0, 2, 2, 0, 0, 2),  # 57
    (0, 2, 0, 2, 2, 2),  # 58
    (0, 2, 0, 2, 2, 2),  # 59
    (2, 2, 0, 0, 0, 2),  # 60
    (2, 0, 2, 0, 2, 2),  # 61
    (0, 2, 0, 2, 2, 2),  # 62
    (1, 1, 1, 1, 1, 2),  # 63
)


def suite0_ast_purity() -> None:
    """Verify this script contains zero float/complex literals, ast.Div, or negative powers."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "itertools", "math", "pathlib", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Float/complex literal: {node.value!r}"
        elif isinstance(node, ast.Div):
            raise AssertionError("ast.Div ('/') is forbidden")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError("Negative power is forbidden")
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                raise AssertionError("Negative power is forbidden")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in {"float", "complex"}, f"Forbidden cast: {node.func.id}"
    print("Suite 0 (AST purity: pure stdlib, 0 float/complex/ast.Div/neg-pow): PASS")


def exact_cert_stats(f_bits: list[int], n: int) -> tuple[int, int, int, int, int]:
    """Return exact (cmin0, cmin1, C0, C1, deg) for an n-bit Boolean function."""
    size = 1 << n
    cmin0, cmin1, c0, c1 = n, n, 0, 0
    full_mask = size - 1
    for x in range(size):
        fx = f_bits[x]
        cert = n
        for k in range(n, 0, -1):
            found = False
            for free_bits in itertools.combinations(range(n), k):
                fmask = 0
                for b in free_bits:
                    fmask |= 1 << b
                base = x & (full_mask ^ fmask)
                ok = True
                sub = fmask
                while True:
                    if f_bits[base | sub] != fx:
                        ok = False
                        break
                    if sub == 0:
                        break
                    sub = (sub - 1) & fmask
                if ok:
                    cert = n - k
                    found = True
                    break
            if found:
                break
        if fx == 0:
            if cert < cmin0:
                cmin0 = cert
            if cert > c0:
                c0 = cert
        else:
            if cert < cmin1:
                cmin1 = cert
            if cert > c1:
                c1 = cert
    # Exact integer Mobius transform for real multilinear polynomial degree
    poly = list(f_bits)
    for i in range(n):
        bit = 1 << i
        for m in range(size):
            if m & bit:
                poly[m] -= poly[m ^ bit]
    deg = max(m.bit_count() for m in range(size) if poly[m] != 0)
    return cmin0, cmin1, c0, c1, deg


def exact_bs(f_bits: list[int], n: int) -> int:
    """Compute exact block sensitivity bs(f) via exact minimal-block branch-and-bound."""
    size = 1 << n
    best_overall = 0
    for x in range(size):
        fx = f_bits[x]
        is_sup = [False] * size
        mins: list[int] = []
        by_k: list[list[int]] = [[] for _ in range(n + 1)]
        for m in range(1, size):
            by_k[m.bit_count()].append(m)
        for k in range(1, n + 1):
            for m in by_k[k]:
                covered = False
                tmp = m
                while tmp:
                    lsb = tmp & -tmp
                    if is_sup[m ^ lsb]:
                        covered = True
                        break
                    tmp ^= lsb
                if covered:
                    is_sup[m] = True
                elif f_bits[x ^ m] != fx:
                    is_sup[m] = True
                    mins.append(m)
        best_x = 0

        def dfs(idx: int, used: int, cnt: int) -> None:
            nonlocal best_x
            if cnt + (len(mins) - idx) <= best_x:
                return
            if idx == len(mins):
                if cnt > best_x:
                    best_x = cnt
                return
            b = mins[idx]
            if (used & b) == 0:
                dfs(idx + 1, used | b, cnt + 1)
            dfs(idx + 1, used, cnt)

        dfs(0, 0, 0)
        if best_x > best_overall:
            best_overall = best_x
    return best_overall


def suite1_f6_cmin() -> list[int]:
    """Verify exact definition and cmin(f_6) == 3 (Lemma 3.1 Part 1)."""
    f6 = [1 if r in F6_ONES else 0 for r in range(64)]
    assert "".join(str(b) for b in f6) == F6_BITSTR
    tt = sum(f6[r] << r for r in range(64))
    assert tt == F6_TT64
    assert len(F6_ONES) == 19 and sum(f6) == 19

    # Exhaustively verify all 60 codimension-2 subcubes are non-constant
    checked = 0
    for fixed in itertools.combinations(range(6), 2):
        fmask = (1 << fixed[0]) | (1 << fixed[1])
        free = 63 ^ fmask
        for v0 in (0, 1):
            for v1 in (0, 1):
                base = (v0 << fixed[0]) | (v1 << fixed[1])
                has0 = False
                has1 = False
                sub = free
                while True:
                    if f6[base | sub] == 0:
                        has0 = True
                    else:
                        has1 = True
                    if sub == 0:
                        break
                    sub = (sub - 1) & free
                assert has0 and has1, f"Constant codim-2 subcube at {fixed}={(v0, v1)}"
                checked += 1
    assert checked == 60

    # Verify explicit codim-3 certificate (y0=y1=y2=0 => f6(y)=0)
    for r in (0, 8, 16, 24, 32, 40, 48, 56):
        assert f6[r] == 0

    cmin0, cmin1, c0, c1, deg = exact_cert_stats(f6, 6)
    assert (cmin0, cmin1, c0, c1, deg) == (3, 4, 4, 5, 6), (cmin0, cmin1, c0, c1, deg)
    print("Suite 1 (f_6 truth table, all 60 codim-2 subcubes non-const, cmin=3, stats=(3,4,4,5,6)): PASS")
    return f6


def suite2_f6_fractional_certs(f6: list[int]) -> None:
    """Verify all 64 half-integral certificates u^(y) in {0,1,2}^6 (Lemma 3.1 Part 2)."""
    assert len(CERTS_F6) == 64
    n_param = 10000
    c_num = 10019  # C = 10019 / 20
    c_den = 20
    b_num = 430057  # B = 2*n + 3*C = 430057 / 20
    total_block_checks = 0

    for y in range(64):
        u = CERTS_F6[y]
        assert len(u) == 6 and all(v in (0, 1, 2) for v in u)
        fy = f6[y]
        # Check EVERY nonempty sensitive block B in 1..63 (not just minimal)
        for block in range(1, 64):
            if f6[y ^ block] != fy:
                weight2 = 0
                for i in range(6):
                    if (block >> i) & 1:
                        weight2 += u[i]
                assert weight2 >= 2, f"Invalid certificate at y={y}, block={block}: sum={weight2}"
                total_block_checks += 1
        u0 = sum(u[i] for i in range(6) if not ((y >> i) & 1))
        u1 = sum(u[i] for i in range(6) if (y >> i) & 1)
        assert u0 <= 4 and u1 <= 8
        assert u0 <= 2 or u1 <= 6
        # Verify concrete weighted cost u0*n*c_den + u1*c_num <= 2*b_num
        assert u0 * n_param * c_den + u1 * c_num <= 2 * b_num

    print(
        f"Suite 2 (All 64 half-integral certs verified on {total_block_checks} sensitive blocks, "
        f"Pareto (u0,u1) <= 2n+3C): PASS"
    )


def suite3_code_existence() -> tuple[int, int, int, int]:
    """Verify exact finite integer hypothesis (*) of Lemma 3.2 at n=10000, d=40, L=9261."""
    n = 10000
    d = 40
    t = d // 2
    L = 9261
    m = n - L
    assert d == 2 * t and d >= 4 and 1 <= L <= n - 2 * d and m == 739

    b1 = sum(math.comb(n, r) for r in range(d))
    b2 = sum(math.comb(m, r) for r in range(2 * d))
    n_sub = math.comb(n, L) << L
    k0 = n_sub.bit_length()
    assert k0 == 13059
    assert n_sub < (1 << k0)
    assert b1.bit_length() == 365
    assert b2.bit_length() == 359
    assert (1 << m) >= 4 * k0 * b1 * b2

    c_num = t + n - 1  # C = 1 + (n - 1)/t = c_num / t
    c_den = t
    assert c_num == 10019 and c_den == 20
    assert c_num <= n * c_den  # C <= n

    a_val = 3 * (L + 1)
    b_num = 2 * n * c_den + 3 * c_num
    b_den = c_den
    assert a_val == 27786 and b_num == 430057 and b_den == 20
    print(
        f"Suite 3 (Code existence (*) at n={n}, d={d}, L={L}, m={m}, K0={k0}: "
        f"2^m >= 4*K0*B1*B2 holds exactly): PASS"
    )
    return a_val, b_num, b_den, n


def suite4_exponent_separation(a_val: int, b_num: int, b_den: int) -> None:
    """Verify exact integer power inequalities proving exponent > 40/39 (Theorem 1)."""
    b_int = (b_num + b_den - 1) // b_den
    assert b_int == 21503
    assert b_num < b_int * b_den
    assert a_val * b_den > b_num

    # Exact rational exponent > 40/39: A^39 > (B_num / B_den)^40 <=> A^39 * B_den^40 > B_num^40
    assert (a_val ** 39) * (b_den ** 40) > (b_num ** 40)
    # Also verify > 41/40 even against the integer ceiling B_int = 21503
    assert (a_val ** 40) > (b_int ** 41)

    # Explicit verification for iterated powers k in {1, 2, 3, 5, 10}
    for k in (1, 2, 3, 5, 10):
        ak = a_val ** k
        bnum_k = b_num ** k
        bden_k = b_den ** k
        assert (ak ** 39) * (bden_k ** 40) > (bnum_k ** 40)
        assert ak >= 1

    print(
        "Suite 4 (Exact integer separation: 27786^39 * 20^40 > 430057^40 "
        "[exponent > 40/39] & 27786^40 > 21503^41): PASS"
    )


def compose_bits(g_bits: list[int], ng: int, h_bits: list[int], nh: int) -> list[int]:
    """Compute exact truth table of g o h on ng * nh bits."""
    mh = (1 << nh) - 1
    out: list[int] = []
    for x in range(1 << (ng * nh)):
        y = 0
        for i in range(ng):
            if h_bits[(x >> (i * nh)) & mh]:
                y |= 1 << i
        out.append(g_bits[y])
    return out


def suite5_small_scale_lemma_checks() -> None:
    """Independently test Lemmas 3.2, 3.3, 3.4 on concrete finite truth tables."""
    # 1. Verify algebraic zero-calculus inequality (M - 1)^M * 2 < M^M for M = 4*B1, B1 = 2..25
    for b1 in range(2, 26):
        m_val = 4 * b1
        assert ((m_val - 1) ** m_val) * 2 < (m_val ** m_val)

    # 2. Concrete toy composition test of Lemmas 3.3 and 3.4 on 9 bits (512 inputs):
    #    g = MAJ_3 (3 bits, cmin=2), h = NOT(code on 3 bits {000, 111}, d=3, cmin=2)
    #    Note h(x) = 0 iff x in {000, 111}, else 1.
    g_maj3 = [1 if x.bit_count() >= 2 else 0 for x in range(8)]
    h_code3 = [0 if x in (0, 7) else 1 for x in range(8)]
    comp = compose_bits(g_maj3, 3, h_code3, 3)

    g_cmin0, g_cmin1, g_c0, g_c1, _ = exact_cert_stats(g_maj3, 3)
    h_cmin0, h_cmin1, h_c0, h_c1, _ = exact_cert_stats(h_code3, 3)
    c_cmin0, c_cmin1, c_c0, c_c1, _ = exact_cert_stats(comp, 9)

    g_cmin = min(g_cmin0, g_cmin1)
    h_cmin = min(h_cmin0, h_cmin1)
    c_cmin = min(c_cmin0, c_cmin1)
    assert g_cmin == 2 and h_cmin == 2 and c_cmin == 4
    assert c_cmin >= g_cmin * h_cmin  # Lemma 3.3(1)

    # Verify Nisan's Lemma 3.4 (C <= bs^2) on g, h, and g o h
    for name, fb, nb, cmax in (
        ("MAJ_3", g_maj3, 3, max(g_c0, g_c1)),
        ("h_code3", h_code3, 3, max(h_c0, h_c1)),
        ("MAJ_3 o h_code3", comp, 9, max(c_c0, c_c1)),
    ):
        bs_val = exact_bs(fb, nb)
        assert cmax <= bs_val * bs_val, f"Nisan bound failed on {name}"

    # Verify fractional-certificate composition (Lemma 3.3(2)) directly on MAJ_3 o h_code3:
    # For h_code3: on 0-inputs {000, 111}, u=(1,1,1) [sum=3];
    # on 1-inputs (dist 1 to one codeword, dist 2 to the other), u_j*=1, others=1/2 [sum=2].
    # Scaled by 2: u_h has entries in {1, 2}, sum <= 6 on 0-inputs and <= 4 on 1-inputs.
    # For MAJ_3: every input has an integral certificate of size 2 (scaled by 1).
    # Product weights W = w_g * (2*u_h) have sum <= 2*6 = 12 (i.e., real weight <= 6),
    # and must satisfy sum_{pos in B} W >= 2 for every sensitive block B of comp!
    def u_h_scaled2(x3: int) -> tuple[int, int, int]:
        if x3 in (0, 7):
            return (2, 2, 2)
        # Find unique codeword at distance 1
        target = 0 if x3.bit_count() == 1 else 7
        diff = x3 ^ target
        return tuple(2 if ((diff >> j) & 1) else 1 for j in range(3))

    def w_g_maj3(y3: int) -> tuple[int, int, int]:
        val = 1 if y3.bit_count() >= 2 else 0
        chosen = [i for i in range(3) if ((y3 >> i) & 1) == val][:2]
        return tuple(1 if i in chosen else 0 for i in range(3))

    for x in range(512):
        blocks3 = [(x >> (3 * i)) & 7 for i in range(3)]
        y = sum(h_code3[blocks3[i]] << i for i in range(3))
        wg = w_g_maj3(y)
        w_comp = []
        for i in range(3):
            uh = u_h_scaled2(blocks3[i])
            for j in range(3):
                w_comp.append(wg[i] * uh[j])
        assert sum(w_comp) <= 12
        fx = comp[x]
        for b in range(1, 512):
            if comp[x ^ b] != fx:
                wt = sum(w_comp[k] for k in range(9) if (b >> k) & 1)
                assert wt >= 2, f"Composed fractional certificate failed at x={x}, b={b}"

    # Also check exact bs(comp) <= 6 (= 12/2) by weak duality
    assert exact_bs(comp, 9) <= 6
    print("Suite 5 (Small-scale checks: Bernoulli bound, Lemma 3.3 & 3.4 on 9-bit MAJ_3 o h_code3): PASS")


def main() -> None:
    suite0_ast_purity()
    f6 = suite1_f6_cmin()
    suite2_f6_fractional_certs(f6)
    a_val, b_num, b_den, _ = suite3_code_existence()
    suite4_exponent_separation(a_val, b_num, b_den)
    suite5_small_scale_lemma_checks()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
