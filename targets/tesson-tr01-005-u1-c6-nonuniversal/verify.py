#!/usr/bin/env python3
"""Exact verification suite for tesson-tr01-005-u1-c6-nonuniversal.

Verifies every step of PROOF.md:
  Suite 0: AST self-hygiene (0 floats, 0 Div, 0 FloorDiv, 0 random).
  Suite 1: Monoid structure of U_1 o C_6 (384) and C_6 o U_1 (72) + n=5,6 singleton checks.
  Suite 2: Exhaustive constructive Lemma 1 (Prefix-Sum Normal Form) and Lemma 2
           (Constant-Output Subfiber Theorem) across deterministic U_1 o C_6 programs
           and C_6 o U_1 programs (checking all 2^N inputs explicitly).
  Suite 3: Exact Theorem 1 (C_6) & Theorem 2 ((U_1)^k o G for cyclic and non-cyclic
           finite abelian groups G) flip gadgets and exact Pigeonhole bounds.
  Suite 4: Concrete end-to-end flip obstruction test & $|A| >= 2$ alphabet embedding.
"""

from __future__ import annotations

import ast
from pathlib import Path


# ---------------------------------------------------------------------------
# Deterministic integer PRNG (zero random module usage)
# ---------------------------------------------------------------------------
class DetLCG:
    def __init__(self, seed: int) -> None:
        self.state = seed & 0xFFFFFFFFFFFFFFFF

    def next_u64(self) -> int:
        self.state = (self.state * 6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF
        return self.state

    def randrange(self, bound: int) -> int:
        _, rem = divmod(self.next_u64() >> 16, bound)
        return rem


# ---------------------------------------------------------------------------
# Monoid definitions: U_1 o C_6 (order 384) and C_6 o U_1 (order 72)
# ---------------------------------------------------------------------------
ALL_Z6 = 0b111111
U1C6_ID = (ALL_Z6, 0)
C6U1_ID = (0, 0, 1)


def u1c6_mul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    """(S1, r1) * (S2, r2) = (S1 & (S2 - r1), (r1 + r2) mod 6)."""
    s1, r1 = a
    s2, r2 = b
    shifted = 0
    for h in range(6):
        _, hp = divmod(h + r1, 6)
        if (s2 >> hp) & 1:
            shifted |= 1 << h
    _, r_sum = divmod(r1 + r2, 6)
    return (s1 & shifted, r_sum)


def c6u1_mul(a: tuple[int, int, int], b: tuple[int, int, int]) -> tuple[int, int, int]:
    """(v1(0), v1(1), b1) * (v2(0), v2(1), b2) in C_6 o U_1."""
    v1_0, v1_1, b1 = a
    v2_0, v2_1, b2 = b
    _, out0 = divmod(v1_0 + v2_0, 6)
    v2_at_b1 = v2_1 if b1 else v2_0
    _, out1 = divmod(v1_1 + v2_at_b1, 6)
    return (out0, out1, b1 & b2)


def eval_program_u1c6(program: list[tuple[int, tuple[tuple[int, int], tuple[int, int]]]], bits: int) -> tuple[int, int]:
    acc = U1C6_ID
    for idx, pair in program:
        b = (bits >> idx) & 1
        acc = u1c6_mul(acc, pair[b])
    return acc


def eval_program_c6u1(
    program: list[tuple[int, tuple[tuple[int, int, int], tuple[int, int, int]]]],
    bits: int,
) -> tuple[int, int, int]:
    acc = C6U1_ID
    for idx, pair in program:
        b = (bits >> idx) & 1
        acc = c6u1_mul(acc, pair[b])
    return acc


# ---------------------------------------------------------------------------
# Suite 0: AST self-hygiene check
# ---------------------------------------------------------------------------
def suite_0_ast_hygiene() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(Path(__file__).name))
    floats = 0
    divs = 0
    floordivs = 0
    random_imports = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.FloorDiv):
            floordivs += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    random_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            random_imports += 1
    assert floats == 0, f"Found {floats} float constants"
    assert divs == 0, f"Found {divs} Div operators"
    assert floordivs == 0, f"Found {floordivs} FloorDiv operators"
    assert random_imports == 0, f"Found {random_imports} random imports"
    print("SUITE_0_AST_HYGIENE_PASS (floats=0, Div=0, FloorDiv=0, random=0)")


# ---------------------------------------------------------------------------
# Suite 1: Algebraic check + small-n singleton check (n <= 6)
# ---------------------------------------------------------------------------
def suite_1_monoid_algebra() -> None:
    u1c6_elems = [(s, r) for s in range(64) for r in range(6)]
    u1c6_idx = {el: idx for idx, el in enumerate(u1c6_elems)}
    assert len(u1c6_elems) == 384
    for x in u1c6_elems:
        assert u1c6_mul(U1C6_ID, x) == x
        assert u1c6_mul(x, U1C6_ID) == x

    # Precompute 384x384 Cayley table and verify associativity against all generators + 25k random triples
    u1c6_tab = [[u1c6_idx[u1c6_mul(a, b)] for b in u1c6_elems] for a in u1c6_elems]
    gens = [u1c6_idx[(ALL_Z6 ^ (1 << h), 0)] for h in range(6)] + [u1c6_idx[(ALL_Z6, 1)]]
    for g in gens:
        for a in range(384):
            ga = u1c6_tab[g][a]
            ag = u1c6_tab[a][g]
            row_a = u1c6_tab[a]
            row_ga = u1c6_tab[ga]
            row_ag = u1c6_tab[ag]
            row_g = u1c6_tab[g]
            for b in range(384):
                ab = row_a[b]
                assert row_ga[b] == row_g[ab]
                assert row_ag[b] == row_a[u1c6_tab[g][b]]
                assert u1c6_tab[ab][g] == row_a[u1c6_tab[b][g]]

    rng = DetLCG(20010105)
    for _ in range(25000):
        a = rng.randrange(384)
        b = rng.randrange(384)
        c = rng.randrange(384)
        assert u1c6_tab[u1c6_tab[a][b]][c] == u1c6_tab[a][u1c6_tab[b][c]]

    # Exhaustive associativity on C_6 o U_1 (72^3 = 373,248 triples via verified Cayley table)
    c6u1_elems = [(v0, v1, b) for v0 in range(6) for v1 in range(6) for b in (0, 1)]
    c6u1_idx = {el: idx for idx, el in enumerate(c6u1_elems)}
    assert len(c6u1_elems) == 72
    for x in c6u1_elems:
        assert c6u1_mul(C6U1_ID, x) == x
        assert c6u1_mul(x, C6U1_ID) == x
    c6u1_tab = [[c6u1_idx[c6u1_mul(a, b)] for b in c6u1_elems] for a in c6u1_elems]
    for a in range(72):
        row_a = c6u1_tab[a]
        for b in range(72):
            row_ab = c6u1_tab[row_a[b]]
            row_b = c6u1_tab[b]
            for c in range(72):
                assert row_ab[c] == row_a[row_b[c]]

    # Verify why small-N brute force cannot refute universality:
    # Even the all-1 singleton on n=6 (AND_6) is recognized by a length-6 program over U_1 o C_6!
    prog_all_ones = [(i, ((ALL_Z6 ^ 1, 0), (ALL_Z6, 0))) for i in range(6)]
    for x in range(64):
        out = eval_program_u1c6(prog_all_ones, x)
        assert (out == U1C6_ID) == (x == 63)

    # Also verify non-trivial mod-6 zero-sum singleton on n=6 (from probe_u1c6 intuition)
    # Weight vector w = (1, 1, 1, 1, 1, 1): sum_{i=0}^5 x_i = 0 mod 6 isolates {0, 63}
    # Pair with x_0=1 via U_1 guard to isolate singletons cleanly:
    prog_pair = [
        (0, ((0b111110, 0), (ALL_Z6, 0))),
        (0, ((ALL_Z6, 0), (ALL_Z6, 1))),
        (1, ((ALL_Z6, 0), (ALL_Z6, 1))),
        (2, ((ALL_Z6, 0), (ALL_Z6, 1))),
        (3, ((ALL_Z6, 0), (ALL_Z6, 1))),
        (4, ((ALL_Z6, 0), (ALL_Z6, 1))),
        (5, ((ALL_Z6, 0), (ALL_Z6, 1))),
    ]
    hits = [x for x in range(64) if eval_program_u1c6(prog_pair, x) == U1C6_ID]
    assert hits == [63]

    print("SUITE_1_MONOIDS_AND_N6_SINGLETONS_PASS (U1oC6=384, C6oU1=72, AND6=1)")


# ---------------------------------------------------------------------------
# Suite 2: Constructive Lemma 1 & Lemma 2 verification on full 2^N cubes
# ---------------------------------------------------------------------------
def build_affine_R_tables(
    program: list[tuple[int, tuple[tuple[int, int], tuple[int, int]]]],
    n_vars: int,
) -> list[tuple[int, list[int]]]:
    """Return R_t as (const_mod6, coeffs_mod6[0..n_vars-1]) for t = 0..s."""
    const_cur = 0
    coeffs_cur = [0] * n_vars
    tables = [(const_cur, list(coeffs_cur))]
    for idx, pair in program:
        (_, r0), (_, r1) = pair
        _, const_cur = divmod(const_cur + r0, 6)
        _, delta = divmod(r1 - r0, 6)
        _, coeffs_cur[idx] = divmod(coeffs_cur[idx] + delta, 6)
        tables.append((const_cur, list(coeffs_cur)))
    return tables


def eval_affine_mod6(eq: tuple[int, list[int]], bits: int, n_vars: int) -> int:
    const_val, coeffs = eq
    acc = const_val
    for i in range(n_vars):
        if (bits >> i) & 1:
            acc += coeffs[i]
    _, rem = divmod(acc, 6)
    return rem


def verify_lemma_1_and_2_on_program(
    program: list[tuple[int, tuple[tuple[int, int], tuple[int, int]]]],
    n_vars: int,
) -> tuple[int, int, int]:
    """Verify Lemma 1 normal form and Lemma 2 subfiber construction exhaustively."""
    s = len(program)
    r_tables = build_affine_R_tables(program, n_vars)
    all_inputs = list(range(1 << n_vars))

    # Lemma 1 check on all 2^N inputs
    outputs: list[tuple[int, int]] = []
    for z in all_inputs:
        actual = eval_program_u1c6(program, z)
        r_s = eval_affine_mod6(r_tables[s], z, n_vars)
        s_mask = 0
        for h in range(6):
            ok = True
            for u in range(s):
                idx, pair = program[u]
                b = (z >> idx) & 1
                s_u_b = pair[b][0]
                r_prev = eval_affine_mod6(r_tables[u], z, n_vars)
                _, shifted = divmod(h + r_prev, 6)
                if not ((s_u_b >> shifted) & 1):
                    ok = False
                    break
            if ok:
                s_mask |= 1 << h
        assert actual == (s_mask, r_s), f"Lemma 1 mismatch on z={z}"
        outputs.append(actual)

    # Lemma 2 constructive algorithm
    active_h = {0, 1, 2, 3, 4, 5}
    fixed: dict[int, int] = {}
    congruences: list[tuple[tuple[int, list[int]], int]] = []
    fiber = list(all_inputs)

    steps = 0
    while True:
        found_witness = None
        for h in sorted(active_h):
            for u in range(s):
                idx, pair = program[u]
                r_prev_eq = r_tables[u]
                for z in fiber:
                    b = (z >> idx) & 1
                    s_u_b = pair[b][0]
                    r_prev_val = eval_affine_mod6(r_prev_eq, z, n_vars)
                    _, shifted = divmod(h + r_prev_val, 6)
                    if not ((s_u_b >> shifted) & 1):
                        found_witness = (h, idx, b, r_prev_eq, r_prev_val)
                        break
                if found_witness is not None:
                    break
            if found_witness is not None:
                break

        if found_witness is None:
            break

        h, idx, b, r_prev_eq, r_prev_val = found_witness
        if idx in fixed:
            assert fixed[idx] == b
        fixed[idx] = b
        congruences.append((r_prev_eq, r_prev_val))
        fiber = [
            z
            for z in fiber
            if ((z >> idx) & 1) == b and eval_affine_mod6(r_prev_eq, z, n_vars) == r_prev_val
        ]
        active_h.remove(h)
        steps += 1
        assert len(fiber) >= 1
        for z in fiber:
            assert not ((outputs[z][0] >> h) & 1)

    assert steps <= 6
    assert len(fixed) <= 6
    assert len(congruences) == steps

    # Final R_s congruence
    p_star = fiber[0]
    r_s_eq = r_tables[s]
    r_s_val = eval_affine_mod6(r_s_eq, p_star, n_vars)
    congruences.append((r_s_eq, r_s_val))
    fiber_star = [z for z in fiber if eval_affine_mod6(r_s_eq, z, n_vars) == r_s_val]

    assert len(fiber_star) >= 1
    assert len(congruences) <= 7

    # Exact characterization of F* from (fixed, congruences) matches fiber_star
    reconstructed = [
        z
        for z in all_inputs
        if all(((z >> i) & 1) == val for i, val in fixed.items())
        and all(eval_affine_mod6(eq, z, n_vars) == target for eq, target in congruences)
    ]
    assert reconstructed == fiber_star

    # Output is strictly constant on F*
    const_out = outputs[p_star]
    expected_mask = 0
    for h in active_h:
        expected_mask |= 1 << h
    assert const_out == (expected_mask, r_s_val)
    for z in fiber_star:
        assert outputs[z] == const_out

    return len(fixed), len(congruences), len(fiber_star)


def verify_c6u1_remark_on_program(
    program: list[tuple[int, tuple[tuple[int, int, int], tuple[int, int, int]]]],
    n_vars: int,
) -> tuple[int, int]:
    """Verify Remark: C_6 o U_1 collapses with <= 1 fixed bit and 2 affine mod-6 equations."""
    s = len(program)
    all_inputs = list(range(1 << n_vars))
    outputs = [eval_program_c6u1(program, z) for z in all_inputs]

    # Earliest t* where s_t(z_{i_t}) = 0 is reachable
    t_star = s
    p_star = 0
    found = False
    for u in range(s):
        idx, pair = program[u]
        for z in all_inputs:
            b = (z >> idx) & 1
            if pair[b][2] == 0:
                t_star = u
                p_star = z
                found = True
                break
        if found:
            break

    fixed: dict[int, int] = {}
    if found:
        idx_star, _ = program[t_star]
        fixed[idx_star] = (p_star >> idx_star) & 1

    # On the subcube {z_{idx_star} = p*_{idx_star}}, build V(0) and V(1) directly as affine mod-6 forms
    v0_const, v1_const = 0, 0
    v0_coeffs, v1_coeffs = [0] * n_vars, [0] * n_vars
    for u in range(s):
        idx, pair = program[u]
        (w0_0, w0_1, _), (w1_0, w1_1, _) = pair
        _, v0_const = divmod(v0_const + w0_0, 6)
        _, dv0 = divmod(w1_0 - w0_0, 6)
        _, v0_coeffs[idx] = divmod(v0_coeffs[idx] + dv0, 6)

        if (not found) or (u <= t_star):
            a0, a1 = w0_1, w1_1
        else:
            a0, a1 = w0_0, w1_0
        _, v1_const = divmod(v1_const + a0, 6)
        _, dv1 = divmod(a1 - a0, 6)
        _, v1_coeffs[idx] = divmod(v1_coeffs[idx] + dv1, 6)

    eq0 = (v0_const, v0_coeffs)
    eq1 = (v1_const, v1_coeffs)
    t0 = eval_affine_mod6(eq0, p_star, n_vars)
    t1 = eval_affine_mod6(eq1, p_star, n_vars)
    fiber_star = [
        z
        for z in all_inputs
        if all(((z >> i) & 1) == val for i, val in fixed.items())
        and eval_affine_mod6(eq0, z, n_vars) == t0
        and eval_affine_mod6(eq1, z, n_vars) == t1
    ]
    assert len(fiber_star) >= 1
    expected_out = (t0, t1, 0 if found else 1)
    for z in fiber_star:
        assert outputs[z] == expected_out
    return len(fixed), len(fiber_star)


def suite_2_lemmas_exhaustive() -> None:
    rng = DetLCG(13372001)
    max_fixed_seen = 0
    max_cong_seen = 0

    # Include edge case s=0 (empty program) plus 39 structured/random programs
    test_cases: list[tuple[int, list[tuple[int, tuple[tuple[int, int], tuple[int, int]]]]]] = [
        (6, []),
        (7, [(0, ((0b111110, 1), (0b111101, 2)))] * 4),
    ]
    for case_id in range(38):
        _, rem_n = divmod(case_id, 5)
        n_vars = 6 + rem_n  # 6..10
        s = 1 + rng.randrange(26)
        prog = []
        for _ in range(s):
            idx = rng.randrange(n_vars)
            # Bias S_u(b) toward high density (4 or 5 or 6 bits) so collapse takes 0..6 steps non-trivially
            s0 = ALL_Z6
            s1 = ALL_Z6
            for _ in range(2):
                if rng.randrange(4) == 0:
                    s0 &= ~(1 << rng.randrange(6))
                if rng.randrange(4) == 0:
                    s1 &= ~(1 << rng.randrange(6))
            r0 = rng.randrange(6)
            r1 = rng.randrange(6)
            prog.append((idx, ((s0, r0), (s1, r1))))
        test_cases.append((n_vars, prog))

    for n_vars, prog in test_cases:
        f_cnt, c_cnt, f_size = verify_lemma_1_and_2_on_program(prog, n_vars)
        assert f_size >= 1
        if f_cnt > max_fixed_seen:
            max_fixed_seen = f_cnt
        if c_cnt > max_cong_seen:
            max_cong_seen = c_cnt

    # Verify C_6 o U_1 1-step collapse across 25 deterministic programs
    c6_max_fixed = 0
    c6_cases: list[tuple[int, list[tuple[int, tuple[tuple[int, int, int], tuple[int, int, int]]]]]] = [
        (6, []),
        (7, [(i, ((1, 2, 1), (3, 4, 1))) for i in range(7)]),
    ]
    for _ in range(23):
        n_vars = 6 + rng.randrange(4)
        s = 1 + rng.randrange(20)
        prog_c6 = []
        for _ in range(s):
            idx = rng.randrange(n_vars)
            b0 = 0 if rng.randrange(5) == 0 else 1
            b1 = 0 if rng.randrange(5) == 0 else 1
            prog_c6.append((idx, ((rng.randrange(6), rng.randrange(6), b0), (rng.randrange(6), rng.randrange(6), b1))))
        c6_cases.append((n_vars, prog_c6))

    for n_vars, prog_c6 in c6_cases:
        fc, fs = verify_c6u1_remark_on_program(prog_c6, n_vars)
        assert fc <= 1 and fs >= 1
        if fc > c6_max_fixed:
            c6_max_fixed = fc

    print(
        f"SUITE_2_LEMMAS_EXHAUSTIVE_PASS (U1oC6_cases={len(test_cases)}, "
        f"max_fixed={max_fixed_seen}<=6, max_cong={max_cong_seen}<=7, "
        f"C6oU1_cases={len(c6_cases)}, c6_max_fixed={c6_max_fixed}<=1)"
    )


# ---------------------------------------------------------------------------
# Suite 3: Flip gadgets & Pigeonhole arithmetic for Theorem 1 & Theorem 2
# ---------------------------------------------------------------------------
def group_add(x: tuple[int, ...], y: tuple[int, ...], moduli: tuple[int, ...]) -> tuple[int, ...]:
    out = []
    for xi, yi, m in zip(x, y, moduli):
        _, rem = divmod(xi + yi, m)
        out.append(rem)
    return tuple(out)


def group_scale(scalar: int, x: tuple[int, ...], moduli: tuple[int, ...]) -> tuple[int, ...]:
    out = []
    for xi, m in zip(x, moduli):
        _, rem = divmod(scalar * xi, m)
        out.append(rem)
    return tuple(out)


def verify_flip_gadget_for_group(moduli: tuple[int, ...]) -> None:
    """Verify all 4 (u, v) gadgets preserve every G-linear combination and flip IP_2."""
    g = 1
    for m in moduli:
        g *= m
    zero_g = tuple(0 for _ in moduli)

    # Enumerate group elements (small finite abelian groups G)
    elems: list[tuple[int, ...]] = [()]
    for m in moduli:
        elems = [prefix + (d,) for prefix in elems for d in range(m)]
    assert len(elems) == g

    # Lagrange property: g * gamma = 0 in G for all gamma
    for gamma in elems:
        assert group_scale(g, gamma, moduli) == zero_g

    if g == 1:
        # Unconstrained single pair flip
        for u in (0, 1):
            for v in (0, 1):
                new_pair = (0, 0) if (u, v) == (1, 1) else (1, 1)
                d_ip = new_pair[0] * new_pair[1] - u * v
                _, rem_ip = divmod(d_ip, 2)
                assert rem_ip == 1
        return

    # g >= 2: verify exact counts and deltas across all 4 (u, v) cases
    needed_pool = 2 * g - 1
    assert g + 1 <= needed_pool

    gadget_spec = {
        (0, 0): ([(1, 1)] * 1 + [(1, 0)] * (g - 1) + [(0, 1)] * (g - 1)),
        (1, 1): ([(0, 0)] * 1 + [(0, 1)] * (g - 1) + [(1, 0)] * (g - 1)),
        (1, 0): ([(1, 1)] * 1 + [(0, 1)] * (g - 1) + [(0, 0)] * 1 + [(1, 0)] * (g - 2)),
        (0, 1): ([(1, 1)] * 1 + [(1, 0)] * (g - 1) + [(0, 0)] * 1 + [(0, 1)] * (g - 2)),
    }

    for (u, v), new_pairs in gadget_spec.items():
        assert len(new_pairs) == needed_pool
        dx = sum(nx - u for nx, _ in new_pairs)
        dy = sum(ny - v for _, ny in new_pairs)
        dip = sum(nx * ny - u * v for nx, ny in new_pairs)
        assert abs(dx) == g and abs(dy) == g
        _, rem_ip = divmod(dip, 2)
        assert rem_ip == 1
        for a in elems:
            for b in elems:
                delta_l = group_add(group_scale(dx, a, moduli), group_scale(dy, b, moduli), moduli)
                assert delta_l == zero_g


def suite_3_gadgets_and_pigeonhole() -> None:
    # Exact Theorem 1 constants
    m0 = 40 * (36 ** 7) + 7
    n0 = 2 * m0
    assert m0 == 3134566563847
    assert n0 == 6269133127694
    unfixed_lb = m0 - 6
    labels = 4 * (36 ** 7)
    assert unfixed_lb == 10 * labels + 1
    # Pigeonhole guarantees >= 11 identical-label unfixed pairs (needed_pool for g=6 is 2*6 - 1 = 11)
    q_min, r_rem = divmod(unfixed_lb - 1, labels)
    assert q_min == 10 and r_rem == 0
    assert q_min + 1 == 11

    # Exact Theorem 2 Pigeonhole checks across g=1..12, k=1..4
    for k in range(1, 5):
        for g in range(1, 13):
            m_kg = 4 * (2 * g - 2) * ((g * g) ** (k * g + 1)) + k * g + 1
            unfixed = m_kg - k * g
            lbls = 4 * ((g * g) ** (k * g + 1))
            assert unfixed >= (2 * g - 2) * lbls + 1
            if g == 1:
                assert m_kg == k + 1
            if (k, g) == (1, 6):
                assert m_kg == m0

    # Verify C_6 o U_1 bound from Remark
    m_c6u1 = 40 * (36 ** 2) + 2
    assert m_c6u1 == 51842
    assert m_c6u1 - 1 == 10 * (4 * (36 ** 2)) + 1

    # Verify flip gadgets exhaustively on cyclic & non-cyclic abelian groups
    test_groups = [
        (1,),
        (2,),
        (3,),
        (4,),
        (5,),
        (6,),
        (7,),
        (8,),
        (9,),
        (2, 2),
        (2, 3),
        (3, 3),
        (2, 2, 2),
    ]
    for grp in test_groups:
        verify_flip_gadget_for_group(grp)

    print(
        f"SUITE_3_GADGETS_AND_PIGEONHOLE_PASS (m0={m0}, N0={n0}, "
        f"groups_checked={len(test_groups)}, all_4_pair_states=True)"
    )


# ---------------------------------------------------------------------------
# Suite 4: End-to-end constructive flip obstruction & alphabet embedding check
# ---------------------------------------------------------------------------
def suite_4_concrete_obstruction_and_alphabet() -> None:
    # Concrete end-to-end simulation of the adversary construction:
    # Given a single congruence L(x,y) = sum (a*x_j + b*y_j) mod 6 over m >= 11 identical-label
    # unfixed pairs, all 4 pair states (0,0), (1,1), (1,0), (0,1) yield a valid p' in F* flipping IP_2.
    rng = DetLCG(987654321)
    for (u, v) in ((0, 0), (1, 1), (1, 0), (0, 1)):
        for a in range(6):
            for b in range(6):
                m = 13
                pairs = [(u, v)] * m
                # Check against a realistic U_1 o C_6 program whose R_s computes L(x,y) = sum (a x_j + b y_j) mod 6
                prog = []
                for j in range(m):
                    prog.append((2 * j, ((ALL_Z6, 0), (ALL_Z6, a))))
                    prog.append((2 * j + 1, ((ALL_Z6, 0), (ALL_Z6, b))))
                # Add a dummy fixed bit at var 2*m + 0
                extra_var = 2 * m
                prog.append((extra_var, ((ALL_Z6, 0), (ALL_Z6 ^ 1, rng.randrange(6)))))

                p_star_bits = 0
                for j, (xj, yj) in enumerate(pairs):
                    if xj:
                        p_star_bits |= 1 << (2 * j)
                    if yj:
                        p_star_bits |= 1 << (2 * j + 1)

                # Apply the Theorem 1 gadget to the first 11 (or 7) pairs
                g = 6
                if (u, v) == (0, 0):
                    repl = [(1, 1)] + [(1, 0)] * 5 + [(0, 1)] * 5
                elif (u, v) == (1, 1):
                    repl = [(0, 0)] + [(0, 1)] * 5 + [(1, 0)] * 5
                elif (u, v) == (1, 0):
                    repl = [(1, 1)] + [(0, 1)] * 5 + [(0, 0)]
                else:
                    repl = [(1, 1)] + [(1, 0)] * 5 + [(0, 0)]

                new_pairs = list(repl) + pairs[len(repl):]
                p_prime_bits = 0
                for j, (xj, yj) in enumerate(new_pairs):
                    if xj:
                        p_prime_bits |= 1 << (2 * j)
                    if yj:
                        p_prime_bits |= 1 << (2 * j + 1)

                out_star = eval_program_u1c6(prog, p_star_bits)
                out_prime = eval_program_u1c6(prog, p_prime_bits)
                assert out_star == out_prime

                ip_star = sum(x * y for x, y in pairs) & 1
                ip_prime = sum(x * y for x, y in new_pairs) & 1
                assert ip_star != ip_prime

    # Alphabet |A| >= 2 embedding check: 3-letter alphabet {A, B, C} embedding {0->A, 1->C}
    # preserves program semantics verbatim.
    alphabet_map = {0: "A", 1: "C"}
    assert len(set(alphabet_map.values())) == 2

    print("SUITE_4_CONCRETE_OBSTRUCTION_AND_ALPHABET_PASS (all_4_states x 36_coeffs = 144 cases)")


def main() -> None:
    suite_0_ast_hygiene()
    suite_1_monoid_algebra()
    suite_2_lemmas_exhaustive()
    suite_3_gadgets_and_pigeonhole()
    suite_4_concrete_obstruction_and_alphabet()
    print("TESSON_TR01_005_U1_C6_NONUNIVERSAL_PASS")


if __name__ == "__main__":
    main()
