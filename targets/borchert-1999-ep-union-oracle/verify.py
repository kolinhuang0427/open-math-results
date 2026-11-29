#!/usr/bin/env python3
"""Exact integer & NTM path-simulation verification of unconditional EP closure
under union and polynomial-time disjunctive truth-table reductions (<=_dtt^p)
for targets/borchert-1999-ep-union-oracle/ (BHR99 arXiv:cs/9907041v1 §5, ll. 2066-2068).

Zero floating-point literals or true division (`/`). Only exact arbitrary-precision integers.
"""

import ast
import math
import pathlib


def poly_mul(p, q):
    res = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def expand_in_comb_u(poly_int):
    """Expand an integer-valued polynomial P(u) uniquely in comb(u, p) over Z."""
    deg = len(poly_int) - 1
    vals = []
    for x in range(deg + 1):
        s = 0
        xp = 1
        for c in poly_int:
            s += c * xp
            xp *= x
        vals.append(s)
    coeffs = []
    cur = list(vals)
    for _ in range(deg + 1):
        coeffs.append(cur[0])
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    return coeffs


def comb_expansion_cross(M, p_term, q):
    """Exact comb(u, p) expansion of G_{p_term, q}(u) = comb(u, p_term) * comb(M - u, q)."""
    deg = p_term + q
    vals = [math.comb(x, p_term) * math.comb(M - x, q) for x in range(deg + 1)]
    coeffs = []
    cur = list(vals)
    for _ in range(deg + 1):
        coeffs.append(cur[0])
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    return coeffs


def build_ep_gadget(n):
    """Construct exact non-negative integer polynomials A(u), B(u), C(u) for M = 2^n."""
    M = 1 << n
    # P(u) = (-1)^{n+1} * prod_{k=0}^n (u - 2^k)
    P = [1]
    for k in range(n + 1):
        P = poly_mul(P, [-(1 << k), 1])
    if (n + 1) % 2 == 1:
        P = [-c for c in P]
    expected_P0 = 1 << (n * (n + 1) // 2)
    assert P[0] == expected_P0

    gammas = expand_in_comb_u(P)
    assert gammas[0] == expected_P0
    A_coeffs = {0: gammas[0]}
    B_coeffs = {}
    for p in range(1, n + 2):
        if gammas[p] > 0:
            A_coeffs[p] = gammas[p]
        elif gammas[p] < 0:
            B_coeffs[p] = -gammas[p]

    # Top-down cancellation of R(u) = M * B(u) in comb(u, p) basis to 2^{K0} * u.
    R_comb = [0] * (n + 2)
    for p, val in B_coeffs.items():
        R_comb[p] = M * val

    C_comb_u = {}
    C_cross = {}

    for k in range(n + 1, 1, -1):
        rk = R_comb[k]
        if rk == 0:
            continue
        if rk < 0:
            need = -rk
            C_comb_u[k] = C_comb_u.get(k, 0) + need
            R_comb[k] += need
        else:
            p_term = 1 if (k % 2 == 0) else 2
            q = k - p_term
            assert q >= 1 and q % 2 == 1
            gc = comb_expansion_cross(M, p_term, q)
            m_top = -gc[k]
            assert m_top == math.comb(k, p_term) and m_top >= 1
            C_cross[(p_term, q)] = C_cross.get((p_term, q), 0) + rk
            if m_top > 1:
                C_comb_u[k] = C_comb_u.get(k, 0) + rk * (m_top - 1)
            for j in range(k + 1):
                R_comb[j] += rk * gc[j]
            R_comb[k] += rk * (m_top - 1)
        assert R_comb[k] == 0

    assert R_comb[0] == 0 and all(R_comb[j] == 0 for j in range(2, n + 2))
    a1 = R_comb[1]
    K0 = max(0, a1).bit_length()
    if (1 << K0) < a1:
        K0 += 1
    C_comb_u[1] = C_comb_u.get(1, 0) + ((1 << K0) - a1)
    assert C_comb_u[1] >= 0

    all_coeffs = (
        list(A_coeffs.values())
        + list(B_coeffs.values())
        + list(C_comb_u.values())
        + list(C_cross.values())
    )
    assert all(c >= 0 for c in all_coeffs)
    max_coeff = max(all_coeffs) if all_coeffs else 0
    B_c = max(1, max_coeff.bit_length())
    assert (1 << B_c) > max_coeff

    idx_bits = (n + 1).bit_length()
    assert (1 << idx_bits) > n + 1
    delta_bits = 2 + idx_bits + B_c + (n + 1) * n

    return {
        "n": n,
        "M": M,
        "K0": K0,
        "A_coeffs": A_coeffs,
        "B_coeffs": B_coeffs,
        "C_comb_u": C_comb_u,
        "C_cross": C_cross,
        "max_coeff": max_coeff,
        "B_c": B_c,
        "idx_bits": idx_bits,
        "delta_bits": delta_bits,
    }


def eval_A(g, u):
    return sum(c * math.comb(u, p) for p, c in g["A_coeffs"].items())


def eval_B(g, u):
    return sum(c * math.comb(u, p) for p, c in g["B_coeffs"].items())


def eval_C(g, u):
    M = g["M"]
    s = sum(c * math.comb(u, p) for p, c in g["C_comb_u"].items())
    s += sum(c * math.comb(u, pt) * math.comb(M - u, q) for (pt, q), c in g["C_cross"].items())
    return s


def eval_R_recursive(g, u_list):
    """Exact accepting path count R_r(u_1, ..., u_r) of recursive tail-call machine M_r."""
    n = g["n"]
    delta = g["delta_bits"]
    r = len(u_list)
    R = u_list[-1]
    b = n
    for t in range(2, r + 1):
        u = u_list[r - t]
        valA = eval_A(g, u)
        valB = eval_B(g, u)
        valC = eval_C(g, u)
        R_next = valA * R + valB * ((1 << b) - R) + (1 << (b - n)) * valC
        b_next = b + delta
        assert 0 <= R_next <= (1 << b_next)
        R, b = R_next, b_next
    return R, b


def simulate_N_accept(accept_sets, query_idx, pi):
    """Deterministic verifier for base EP machine N(q_i) on n-bit path index pi in [0, M-1]."""
    return pi in accept_sets[query_idx]


def simulate_Mr_leaf(g, accept_sets, total_bits, rand_int):
    """Explicit bit-by-bit NTM computation-path evaluator for M_r on a single leaf rand_int in [0, 2^{b_r}-1]."""
    n = g["n"]
    M = g["M"]
    r = len(accept_sets)
    idx_bits = g["idx_bits"]
    B_c = g["B_c"]
    delta = g["delta_bits"]
    assert total_bits == n + (r - 1) * delta

    pos = total_bits
    flip_parity = 0

    for q_idx in range(r - 1):
        pos -= 2
        typ = (rand_int >> pos) & 3

        pos -= idx_bits
        idx = (rand_int >> pos) & ((1 << idx_bits) - 1)

        pos -= B_c
        j = (rand_int >> pos) & ((1 << B_c) - 1)

        pis = []
        for _ in range(n + 1):
            pos -= n
            pis.append((rand_int >> pos) & (M - 1))

        if typ == 0:
            if idx > n + 1:
                return False ^ bool(flip_parity)
            coef = g["A_coeffs"].get(idx, 0)
            if j >= coef:
                return False ^ bool(flip_parity)
            for slot in range(idx - 1):
                if not (pis[slot] < pis[slot + 1]):
                    return False ^ bool(flip_parity)
            for slot in range(idx, n + 1):
                if pis[slot] != 0:
                    return False ^ bool(flip_parity)
            for slot in range(idx):
                if not simulate_N_accept(accept_sets, q_idx, pis[slot]):
                    return False ^ bool(flip_parity)
        elif typ == 1:
            if idx == 0 or idx > n + 1:
                return False ^ bool(flip_parity)
            coef = g["B_coeffs"].get(idx, 0)
            if j >= coef:
                return False ^ bool(flip_parity)
            for slot in range(idx - 1):
                if not (pis[slot] < pis[slot + 1]):
                    return False ^ bool(flip_parity)
            for slot in range(idx, n + 1):
                if pis[slot] != 0:
                    return False ^ bool(flip_parity)
            for slot in range(idx):
                if not simulate_N_accept(accept_sets, q_idx, pis[slot]):
                    return False ^ bool(flip_parity)
            flip_parity ^= 1
        elif typ == 2:
            if idx == 0 or idx > n + 1:
                return False ^ bool(flip_parity)
            coef = g["C_comb_u"].get(idx, 0)
            if j >= coef:
                return False ^ bool(flip_parity)
            for slot in range(idx - 1):
                if not (pis[slot] < pis[slot + 1]):
                    return False ^ bool(flip_parity)
            for slot in range(idx, n + 1):
                if pis[slot] != 0:
                    return False ^ bool(flip_parity)
            for slot in range(idx):
                if not simulate_N_accept(accept_sets, q_idx, pis[slot]):
                    return False ^ bool(flip_parity)
            rem_mask = (1 << n) - 1
            if (rand_int & rem_mask) != 0:
                return False ^ bool(flip_parity)
            return True ^ bool(flip_parity)
        else:  # typ == 3
            if idx < 2 or idx > n + 1:
                return False ^ bool(flip_parity)
            p_term = 1 if (idx % 2 == 0) else 2
            q = idx - p_term
            coef = g["C_cross"].get((p_term, q), 0)
            if j >= coef:
                return False ^ bool(flip_parity)
            for slot in range(p_term - 1):
                if not (pis[slot] < pis[slot + 1]):
                    return False ^ bool(flip_parity)
            for slot in range(p_term, p_term + q - 1):
                if not (pis[slot] < pis[slot + 1]):
                    return False ^ bool(flip_parity)
            for slot in range(p_term + q, n + 1):
                if pis[slot] != 0:
                    return False ^ bool(flip_parity)
            for slot in range(p_term):
                if not simulate_N_accept(accept_sets, q_idx, pis[slot]):
                    return False ^ bool(flip_parity)
            for slot in range(p_term, p_term + q):
                if simulate_N_accept(accept_sets, q_idx, pis[slot]):
                    return False ^ bool(flip_parity)
            rem_mask = (1 << n) - 1
            if (rand_int & rem_mask) != 0:
                return False ^ bool(flip_parity)
            return True ^ bool(flip_parity)

    assert pos == n
    base_pi = rand_int & (M - 1)
    return simulate_N_accept(accept_sets, r - 1, base_pi) ^ bool(flip_parity)


def is_zero_or_pow2(x):
    return x == 0 or (x > 0 and (x & (x - 1)) == 0)


def suite1_polynomial_identities():
    print("Suite 1: Exact polynomial identities & poly(n) bit bounds (n = 1..11)")
    for n in range(1, 12):
        g = build_ep_gadget(n)
        M = g["M"]
        K0 = g["K0"]
        assert eval_A(g, 0) == (1 << (n * (n + 1) // 2))
        assert eval_B(g, 0) == 0
        assert eval_C(g, 0) == 0
        for u in range(n + 3):
            lhs = M * eval_B(g, u) + eval_C(g, u)
            rhs = (1 << K0) * u
            assert lhs == rhs, f"Identity failed at n={n}, u={u}: {lhs} != {rhs}"
        for k in range(n + 1):
            u = 1 << k
            assert eval_A(g, u) == eval_B(g, u)
        bound_bits = n ** 3 + 3 * (n ** 2) + 8 * n + 4
        assert g["max_coeff"].bit_length() <= bound_bits
        allowed = [0] + [1 << k for k in range(n + 1)]
        for u in allowed:
            for v in allowed:
                qval = eval_A(g, u) * v + eval_B(g, u) * (M - v) + eval_C(g, u)
                if u == 0 and v == 0:
                    assert qval == 0
                else:
                    assert qval > 0 and is_zero_or_pow2(qval)
        print(
            f"  n={n:2d} M={M:4d} K0={K0:3d} max_coeff_bits={g['max_coeff'].bit_length():3d} "
            f"delta_bits={g['delta_bits']:3d} PASS"
        )


def suite2_rway_disjunctive_formula():
    print("Suite 2: Exhaustive r-way disjunctive recurrence R_r(u_1, ..., u_r)")
    configs = [
        (1, 4),
        (2, 4),
        (3, 3),
        (4, 3),
    ]
    total_checked = 0
    for n, r in configs:
        g = build_ep_gadget(n)
        allowed = [0] + [1 << k for k in range(n + 1)]
        base = len(allowed)
        count = base ** r
        for code in range(count):
            tmp = code
            u_list = []
            for _ in range(r):
                u_list.append(allowed[tmp % base])
                tmp //= base
            R_r, b_r = eval_R_recursive(g, u_list)
            if all(u == 0 for u in u_list):
                assert R_r == 0
            else:
                assert R_r > 0 and is_zero_or_pow2(R_r)
                assert R_r <= (1 << b_r)
            total_checked += 1
    print(f"  Checked {total_checked} exhaustive r-way tuples across (n,r)={configs}: PASS")


def suite3_explicit_ntm_tree_simulation():
    print("Suite 3: Full bit-by-bit NTM path-tree enumeration M_2 (n=1, all 9 (u_1,u_2) & shifted sets)")
    g = build_ep_gadget(1)
    n = g["n"]
    total_bits = n + g["delta_bits"]
    assert total_bits == 10

    subsets = [[], [0], [1], [0, 1]]
    cases = 0
    for s1 in subsets:
        for s2 in subsets:
            accept_sets = [set(s1), set(s2)]
            u_list = [len(s1), len(s2)]
            expected_R, expected_b = eval_R_recursive(g, u_list)
            assert expected_b == total_bits
            acc_count = 0
            for rand_int in range(1 << total_bits):
                if simulate_Mr_leaf(g, accept_sets, total_bits, rand_int):
                    acc_count += 1
            assert acc_count == expected_R
            if u_list == [0, 0]:
                assert acc_count == 0
            else:
                assert acc_count > 0 and is_zero_or_pow2(acc_count)
            cases += 1
    print(f"  Verified all {cases} explicit subset pairs x 2^{total_bits}={1<<total_bits} paths: PASS")

    total_bits_3 = n + 2 * g["delta_bits"]
    assert total_bits_3 == 19
    tricky_triples = [
        ([0, 1], [1], []),
        ([], [0], [0, 1]),
        ([], [], []),
        ([1], [], [0]),
    ]
    for s1, s2, s3 in tricky_triples:
        accept_sets = [set(s1), set(s2), set(s3)]
        u_list = [len(s1), len(s2), len(s3)]
        expected_R, expected_b = eval_R_recursive(g, u_list)
        assert expected_b == total_bits_3
        acc_count = 0
        for rand_int in range(1 << total_bits_3):
            if simulate_Mr_leaf(g, accept_sets, total_bits_3, rand_int):
                acc_count += 1
        assert acc_count == expected_R
        if all(u == 0 for u in u_list):
            assert acc_count == 0
        else:
            assert acc_count > 0 and is_zero_or_pow2(acc_count)
    print(f"  Verified {len(tricky_triples)} explicit 3-way triples x 2^{total_bits_3}={1<<total_bits_3} paths: PASS")


def suite4_ast_purity():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = [
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    bin_divs = [
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)
    ]
    aug_divs = [
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div)
    ]
    assert floats == [], f"Found floats: {floats}"
    assert bin_divs == [] and aug_divs == [], f"Found truediv: {bin_divs} {aug_divs}"
    print("Suite 4: AST exactness check (floats=[], truedivs=[]): PASS")


if __name__ == "__main__":
    suite1_polynomial_identities()
    suite2_rway_disjunctive_formula()
    suite3_explicit_ntm_tree_simulation()
    suite4_ast_purity()
    print("PASS")
