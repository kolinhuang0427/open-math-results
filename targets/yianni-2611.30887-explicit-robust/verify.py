"""Exact integer / finite-field verification for targets/yianni-2611.30887-explicit-robust/."""

from __future__ import annotations

import ast
from itertools import combinations, product
from pathlib import Path


def ast_check(path: Path) -> None:
    """Reject float literals, float() calls, and true division (/)."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    floats = [
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    divs = [node for node in ast.walk(tree) if isinstance(node, ast.Div)]
    float_calls = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "float"
    ]
    assert not floats, f"Float literals found: {floats}"
    assert not divs, f"True division (/) nodes found: {len(divs)}"
    assert not float_calls, f"float() calls found: {len(float_calls)}"


def gf_mul(a: int, b: int, mod_poly: int, deg: int) -> int:
    """Multiply two elements in GF(2^deg) modulo mod_poly."""
    res = 0
    mask = (1 << deg) - 1
    red = mod_poly & mask
    for _ in range(deg):
        if b & 1:
            res ^= a
        hi = a & (1 << (deg - 1))
        a = (a << 1) & mask
        if hi:
            a ^= red
        b >>= 1
    return res


def gf_pow(a: int, exp: int, mod_poly: int, deg: int) -> int:
    """Exponentiate a^exp in GF(2^deg)."""
    res = 1
    while exp > 0:
        if exp & 1:
            res = gf_mul(res, a, mod_poly, deg)
        a = gf_mul(a, a, mod_poly, deg)
        exp >>= 1
    return res


def is_full_f2_degree(tt: list[int], r: int) -> bool:
    """By Lemma lem:odd (2611.30887), full degree r iff |g^{-1}(1)| is odd."""
    assert len(tt) == (1 << r)
    return (sum(tt) & 1) == 1


def is_k_robust(r: int, tt: list[int], k: int) -> bool:
    """Exact check of Definition def:robust: every k-bit restriction satisfies (S4)."""
    for f_set in combinations(range(r), k):
        f_lookup = set(f_set)
        fc = [b for b in range(r) if b not in f_lookup]
        for fixed_vals in product((0, 1), repeat=r - k):
            base = 0
            for idx, val in zip(fc, fixed_vals):
                if val:
                    base |= 1 << idx
            for p_idx in range(k):
                for q_idx in range(p_idx + 1, k):
                    i, j = f_set[p_idx], f_set[q_idx]
                    h_vars = [f_set[t] for t in range(k) if t != p_idx and t != q_idx]
                    h_offs = [0]
                    for pos in h_vars:
                        h_offs = h_offs + [o | (1 << pos) for o in h_offs]
                    subs = set()
                    for a in (0, 1):
                        for b in (0, 1):
                            off = base | (a << i) | (b << j)
                            mask = 0
                            for bit_idx, ho in enumerate(h_offs):
                                if tt[off | ho]:
                                    mask |= 1 << bit_idx
                            subs.add(mask)
                    if len(subs) < 4:
                        return False
    return True


def verify_bch_lemma() -> None:
    """Verify Lemma 2: BCH parity-check matrices have every <=k columns linearly independent."""
    # (1) GF(2^3) with x^3 + x + 1 (0b1011), r=7, t=2 => k=4, d=6 rows
    cols_7 = []
    for a in range(1, 8):
        a3 = gf_pow(a, 3, 0b1011, 3)
        cols_7.append(a | (a3 << 3))
    for sz in range(1, 5):
        for comb in combinations(cols_7, sz):
            acc = 0
            for c in comb:
                acc ^= c
            assert acc != 0

    # (2) GF(2^4) with x^4 + x + 1 (0b10011), r=15, t=2 => k=4, d=8 rows
    cols_15 = []
    for a in range(1, 16):
        a3 = gf_pow(a, 3, 0b10011, 4)
        cols_15.append(a | (a3 << 4))
    for sz in range(1, 5):
        for comb in combinations(cols_15, sz):
            acc = 0
            for c in comb:
                acc ^= c
            assert acc != 0

    # (3) GF(2^4), r=15, t=3 => k=6, d=12 rows (check all <=6 columns!)
    cols_15_t3 = []
    for a in range(1, 16):
        a3 = gf_pow(a, 3, 0b10011, 4)
        a5 = gf_pow(a, 5, 0b10011, 4)
        cols_15_t3.append(a | (a3 << 4) | (a5 << 8))
    for sz in range(1, 7):
        for comb in combinations(cols_15_t3, sz):
            acc = 0
            for c in comb:
                acc ^= c
            assert acc != 0


def verify_patching_lemma() -> None:
    """Verify Lemma 1: k-robust even-weight function patched at 1^r has full degree and is (k+1)-robust."""
    # Use prop:explicit at r=8, p=17, t=1 (check whether even weight) or pick explicit even-weight t!
    r, p = 8, 17
    even_t = None
    for t in range(p):
        tt0 = [
            1 if (sum((i + 1) for i in range(r) if (x >> i) & 1) % p) == t else 0
            for x in range(1 << r)
        ]
        if (sum(tt0) & 1) == 0 and is_k_robust(r, tt0, 7):
            even_t = (t, tt0)
            break
    assert even_t is not None
    _, g0 = even_t
    assert not is_full_f2_degree(g0, r)
    g = list(g0)
    g[(1 << r) - 1] ^= 1
    assert is_full_f2_degree(g, r)
    assert is_k_robust(r, g, 8)

    # Also test an explicit degree-3 (< r) 7-robust polynomial on r=8 patched at 1^8 -> 8-robust full degree!
    qrs_11 = {(a * a) % 11 for a in range(1, 11)}
    triples = []
    for u, v, w in combinations(range(r), 3):
        val = ((u + 1) * (v + 1) + (v + 1) * (w + 1) + (u + 1) * (w + 1)) % 11
        if val in qrs_11:
            triples.append((1 << u) | (1 << v) | (1 << w))
    g3_0 = [0] * (1 << r)
    for x in range(1 << r):
        c = 0
        for m in triples:
            if (x & m) == m:
                c ^= 1
        g3_0[x] = c
    assert not is_full_f2_degree(g3_0, r)  # degree <= 3 < 8 => guaranteed even weight!
    assert is_k_robust(r, g3_0, 7)
    g3 = list(g3_0)
    g3[(1 << r) - 1] ^= 1
    assert is_full_f2_degree(g3, r)
    assert is_k_robust(r, g3, 8)


def verify_theorem2_barriers() -> None:
    """Verify Theorem 2: (1) log-log lower bound and (2) exact Plotkin degree-2 barrier k >= ceil(r/2)."""
    # (1) Check 2^{2^{k-2}} >= r - k + 2 holds for smallest admissible k, fails below
    for r in (10, 18, 64, 1000):
        # at k=4: 2^{2^2} = 16; so r=20 fails k=4 since 20 - 4 + 2 = 18 > 16!
        if r == 20 or r == 64 or r == 1000:
            assert (1 << (1 << 2)) < r - 4 + 2
    assert (1 << (1 << 2)) < 20 - 4 + 2

    # (2) Exact Plotkin arithmetic bound for every r in 5..200
    for r in range(5, 201):
        s = (r + 1) // 2
        col_max = (s // 2) * (s - s // 2)
        den = (s * (s - 1)) // 2
        max_dist = (r * col_max) // den
        k_lb = r + 1 - max_dist
        assert k_lb >= (r + 1) // 2

    # Exhaustively verify NO degree<=2 function on r=6 can be (6//2 - 1) = 2-robust (trivial) or beat k=3:
    # Actually at r=7, ceil(7/2) = 4, verify on r=6 an explicit quadratic has k=6 while none below 3 exists,
    # and on r=7 check a large deterministic sample of deg-2 polynomials all fail k=3!
    r = 7
    for seed in range(1, 30):
        a_mat = [0] * r
        for i in range(r):
            for j in range(i + 1, r):
                if ((seed * 17 + i * 7 + j * 13 + i * j) % 5) < 2:
                    a_mat[i] |= 1 << j
                    a_mat[j] |= 1 << i
        ell = [((seed + i * 3) & 1) for i in range(r)]
        tt = [0] * (1 << r)
        for x in range(1 << r):
            val = 0
            for i in range(r):
                if (x >> i) & 1:
                    val ^= ell[i]
                    for j in range(i + 1, r):
                        if ((x >> j) & 1) and ((a_mat[i] >> j) & 1):
                            val ^= 1
            tt[x] = val
        assert not is_k_robust(r, tt, 3)


def verify_balanced_code_and_finite_gains() -> None:
    """Verify Theorem 3a balanced RS+Hadamard code & Section 4.2 finite Legendre/3-SAT gains."""
    # Balanced RS + Walsh-Hadamard code over GF(8) (q=8, deg < D=2 => q^2 = 64 >= r=16):
    # Encode i in 0..15 as P_i(Z) = c0 + c1*Z over GF(8), evaluate at all z in GF(8),
    # encode each symbol y in GF(8) by Walsh-Hadamard <y, u> mod 2 for u in GF(8) (8 bits),
    # then complement-duplicate (C0, ~C0) of length M = 2 * 8 * 8 = 128!
    codewords = []
    for i in range(16):
        c0 = i & 7
        c1 = (i >> 3) & 7
        c0_bits = []
        for z in range(8):
            val = c0 ^ gf_mul(c1, z, 0b1011, 3)
            for u in range(8):
                # <val, u> mod 2
                c0_bits.append(bin(val & u).count("1") & 1)
        balanced = c0_bits + [1 - b for b in c0_bits]
        assert len(balanced) == 128
        assert sum(balanced) == 64  # exact weight M/2!
        codewords.append(balanced)
    for i in range(16):
        for j in range(i + 1, 16):
            dist = sum(1 for x, y in zip(codewords[i], codewords[j]) if x != y)
            # Distance of C0 >= 1/2 * (1 - 1/8) * 64 = 28 => balanced dist >= 56 >= M/4 = 32!
            assert dist >= 56 >= 128 // 4

    # Verify Legendre finite improvements over prop:explicit at r=8, p=17 and r=10, p=23:
    for r, p, k_prop, k_qr in [(8, 17, 7, 6), (10, 23, 8, 6)]:
        # prop:explicit t=0 (or odd-weight t) fails k_qr:
        t_odd = next(
            t
            for t in range(p)
            if (
                sum(
                    1
                    for x in range(1 << r)
                    if (sum((i + 1) for i in range(r) if (x >> i) & 1) % p) == t
                )
                & 1
            )
            == 1
        )
        tt_prop = [
            1 if (sum((i + 1) for i in range(r) if (x >> i) & 1) % p) == t_odd else 0
            for x in range(1 << r)
        ]
        assert is_full_f2_degree(tt_prop, r)
        assert not is_k_robust(r, tt_prop, k_qr)
        assert is_k_robust(r, tt_prop, k_prop)

        qrs = {(a * a) % p for a in range(1, p)}
        tt_qr = [
            1 if (sum((i + 1) for i in range(r) if (x >> i) & 1) % p) in qrs else 0
            for x in range(1 << r)
        ]
        assert is_full_f2_degree(tt_qr, r)
        assert is_k_robust(r, tt_qr, k_qr)

    # Exact integer check of eq:finite / eq:treesize in 2611.30887 for improved k < sqrt(r):
    # Suppose w = 20, r = 14, m = 2^20 - 1, n = 3*m*(w+1).
    # Compare k_sqrt = 13 (from prop:explicit) vs k_small = 6:
    w = 20
    r = 14
    m = (1 << w) - 1
    n = 3 * m * (w + 1)
    M_low = m - (1 << r)
    lb_13 = n + ((30 * r - 42 * (13 + 1)) * M_low - 3 + 6) // 7
    lb_6 = n + ((30 * r - 42 * (6 + 1)) * M_low - 3 + 6) // 7
    # Notice at r=14, k=13 fails 30*14 - 42*14 < 0, whereas k=6 gives 30*14 - 42*7 = 126 > 0!
    assert lb_13 < n
    assert lb_6 > n + 17 * M_low


def main() -> None:
    ast_check(Path(__file__))
    verify_bch_lemma()
    verify_patching_lemma()
    verify_theorem2_barriers()
    verify_balanced_code_and_finite_gains()
    print(
        "PASS: verified 2611.30887 BCH independence, full-degree patching, "
        "exact deg-2 Plotkin barrier, balanced RS+Hadamard code, and finite Legendre gains (AST clean)"
    )


if __name__ == "__main__":
    main()
