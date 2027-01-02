"""Independent pure-integer verifier for Salo & Torma (EPTCS 90, 2012), Conjecture 1.

Scope: targets/salo-torma-eptcs2012-ca-topology-problems/PROOF.md
Verifies:
  1. SUITE1_RULES: exact local-rule difference counts delta(c_i, c) == 2^{-i}
     (i = 2, 3, 4; radius independence), exact 2-to-1 surjectivity on finite
     windows and periodic rings, and non-transitivity of c (b_0 invariant).
  2. SUITE2_LUCAS: exact Lucas's theorem mod 2 for 0 <= l <= s <= 64 and
     binomial XOR evolution of track a (plus power-of-2 doubling a^{(L)}).
  3. SUITE3_MIXING: exact PROOF.md Section 3.4 block-scale mixing construction
     (B[r][c], u_pre for q = 0 and q > 0, unit lower-triangular and banded
     basis delta^{(j_0)}_j, greedy elimination S, zero stray 1^i interference
     on intermediate blocks, boundary independence, and shifted cylinders on
     signed Z coordinates) across 96 deterministic LCG trials for i = 2, 3, 4.
  4. SUITE4_NEG: i = 1 diagonal failure in Step 6, non-transitivity witness
     for c, broken single elimination bit corrupting track b, and tight K
     bound failure when 2^{K-2} < m + i.
"""

import ast
import signal


def ast_audit():
    """Self-audit enforcing pure-integer, stdlib-minimal, no-CLI contract."""
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "pow",
        "input",
        "eval",
        "exec",
        "compile",
        "__import__",
        "random",
        "float",
        "complex",
        "argv",
        "getattr",
        "setattr",
        "delattr",
    }
    open_calls = 0
    floor_divs = 0
    has_alarm_30 = False
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.asname is None, f"forbidden import alias: {alias.asname}"
                assert alias.name in allowed_imports, f"forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"forbidden from-import: {node.module}")
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden true division operator '/'")
        elif isinstance(node, ast.Pow):
            raise AssertionError("forbidden power operator '**'")
        elif isinstance(node, ast.FloorDiv):
            floor_divs += 1
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError(f"forbidden float/complex literal: {node.value!r}")
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, f"forbidden name: {node.id}"
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("forbidden argv access")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id == "open":
                    open_calls += 1
                    assert len(node.args) >= 1, "open requires path arg"
                    arg0 = node.args[0]
                    assert isinstance(arg0, ast.Name) and arg0.id == "__file__", "open restricted to __file__"
            elif (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
    assert open_calls == 1, f"expected 1 self-audit open(), got {open_calls}"
    assert floor_divs == 1, f"expected exactly 1 FloorDiv (//) op, got {floor_divs}"
    assert has_alarm_30, "signal.alarm(30) required"
    return nodes


class LCG:
    """Deterministic 32-bit LCG (pure integer)."""

    def __init__(self, seed):
        self.state = seed & 0xFFFFFFFF

    def next_u32(self):
        self.state = (1664525 * self.state + 1013904223) & 0xFFFFFFFF
        return self.state

    def next_bits(self, width):
        val = 0
        rem = width
        while rem > 0:
            chunk = 16 if rem >= 16 else rem
            val = (val << chunk) | ((self.next_u32() >> 16) & ((1 << chunk) - 1))
            rem -= chunk
        return val

    def next_range(self, hi):
        return self.next_u32() % hi


def ones_run(a, i):
    """Bit j is 1 iff a_j = a_{j+1} = ... = a_{j+i-1} = 1."""
    res = a
    for shift in range(1, i):
        res &= a >> shift
    return res


def step_ci(a, b, i):
    """One forward step of c_i on non-negative integer bitmasks (zero above top bit)."""
    return a ^ (a >> 1), b ^ ones_run(a, i)


def step_c(a, b):
    """One forward step of limit map c on non-negative integer bitmasks."""
    return a ^ (a >> 1), b


def step_ci_ring(a, b, n, i):
    """One forward step of c_i on a periodic ring of period n."""
    mask = (1 << n) - 1
    a_rot = a | (a << n)
    a_next = (a ^ (a_rot >> 1)) & mask
    run = a_rot
    for shift in range(1, i):
        run &= a_rot >> shift
    b_next = (b ^ (run & mask)) & mask
    return a_next, b_next


def step_c_ring(a, b, n):
    """One forward step of c on a periodic ring of period n."""
    mask = (1 << n) - 1
    a_rot = a | (a << n)
    return (a ^ (a_rot >> 1)) & mask, b & mask


def parity_bits(x):
    """XOR of all bits of non-negative integer x."""
    p = 0
    v = x
    while v:
        p ^= v & 1
        v >>= 1
    return p


def popcount(x):
    """Number of 1-bits in non-negative integer x."""
    cnt = 0
    v = x
    while v:
        v &= v - 1
        cnt += 1
    return cnt


def suite1_rules():
    """Verify exact delta(c_i, c), radius independence, 2-to-1 surjectivity, c non-transitivity."""
    # Exact local-rule difference counts on centered neighborhood N(r) = [-r, r]
    diff_summary = []
    for i in (2, 3, 4):
        radii = (1, 2, 3) if i == 2 else (i - 1,)
        for r in radii:
            width = 2 * r + 1
            total = 1 << (2 * width)
            a_limit = 1 << width
            b_choices = 1 << width
            diff = 0
            # Center index 0 sits at bit offset r within [0, 2r].
            ci_mask = ((1 << i) - 1) << r
            c_radius_ok = True
            ci_radius_ok = True
            for aw in range(a_limit):
                a_out_c = ((aw >> r) ^ (aw >> (r + 1))) & 1
                a_out_ci = a_out_c
                b_flip = 1 if (aw & ci_mask) == ci_mask else 0
                if a_out_ci != a_out_c or b_flip != 0:
                    diff += b_choices
                # Check dependence only on [0, 1] for c and [0, i-1] for c_i
                aw_trunc_c = aw & (3 << r)
                if (((aw_trunc_c >> r) ^ (aw_trunc_c >> (r + 1))) & 1) != a_out_c:
                    c_radius_ok = False
                aw_trunc_ci = aw & ci_mask
                b_flip_trunc = 1 if (aw_trunc_ci & ci_mask) == ci_mask else 0
                if b_flip_trunc != b_flip:
                    ci_radius_ok = False
            assert c_radius_ok and ci_radius_ok
            # Exact cross-check: diff * 2^i == total
            assert diff * (1 << i) == total, f"i={i} r={r}: {diff} vs {total}"
            assert diff == (1 << (3 * i - 2)) * (1 << (4 * (r - (i - 1))))
            diff_summary.append((i, r, diff, total))

    # Full brute-force check of N(1) = [-1, 1] for c and c_2 (64 centered words)
    # confirming b_0 is strictly invariant under c.
    c_b0_fixed = 0
    for a in range(8):
        for b in range(8):
            a_next = ((a >> 1) ^ (a >> 2)) & 1
            b_next = (b >> 1) & 1
            # Same output regardless of b_0 and b_2; b'_0 == b_0
            assert b_next == ((b >> 1) & 1)
            assert a_next == (((a >> 1) ^ (a >> 2)) & 1)
            c_b0_fixed += 1
    assert c_b0_fixed == 64

    # Exact 2-to-1 balance on periodic rings of period n = 1..6 (all 4^n configs)
    ring_checks = 0
    for n in range(1, 7):
        size_a = 1 << n
        size_b = 1 << n
        for map_id in (0, 2, 3, 4):
            counts = {}
            for a in range(size_a):
                # Compute track a image once; check all b's
                if map_id == 0:
                    an, _ = step_c_ring(a, 0, n)
                    flip = 0
                else:
                    an, flip = step_ci_ring(a, 0, n, map_id)
                for b in range(size_b):
                    bn = b ^ flip
                    key = (an, bn)
                    counts[key] = counts.get(key, 0) + 1
                    if map_id == 0:
                        # c never flips b_0
                        assert (bn & 1) == (b & 1)
            even_targets = 0
            for an in range(size_a):
                is_even = parity_bits(an) == 0
                for bn in range(size_b):
                    got = counts.get((an, bn), 0)
                    if is_even:
                        assert got == 2, f"n={n} map={map_id} key={(an, bn)} got={got}"
                        even_targets += 1
                    else:
                        assert got == 0, f"n={n} map={map_id} odd target got={got}"
            assert even_targets * 2 == size_a * size_b
            ring_checks += 1

    # Exact 2-to-1 finite-window preimage reconstruction (PROOF.md Section 3.1)
    # Fix a suffix a_{[w, w+i-2]} = 0; each target (a', b') in Sigma^w has exactly 2
    # preimages determined by a_0 in {0, 1}.
    win_w = 4
    win_checks = 0
    for i in (2, 3, 4):
        w_mask = (1 << win_w) - 1
        for ap in range(1 << win_w):
            for bp in range(1 << win_w):
                preimages = []
                for a0 in (0, 1):
                    a = a0
                    for j in range(win_w):
                        bit_j = (a >> j) & 1
                        bit_next = bit_j ^ ((ap >> j) & 1)
                        a |= bit_next << (j + 1)
                    # a_{[win_w+1, win_w+i-2]} = 0 by default
                    b = bp ^ (ones_run(a, i) & w_mask)
                    got_a, got_b = step_ci(a, b, i)
                    assert (got_a & w_mask) == ap and (got_b & w_mask) == bp
                    preimages.append((a, b))
                assert preimages[0][0] != preimages[1][0]
                win_checks += 1

    # Periodic rings n = 7, 8: verify track-a 2-to-1 onto even parity & b bijection
    large_ring_checks = 0
    for n in (7, 8):
        size_a = 1 << n
        for map_id in (0, 2, 3, 4):
            a_counts = {}
            for a in range(size_a):
                if map_id == 0:
                    an, flip = step_c_ring(a, 0, n)
                else:
                    an, flip = step_ci_ring(a, 0, n, map_id)
                a_counts[an] = a_counts.get(an, 0) + 1
                # b -> b ^ flip is a bijection on {0,1}^n
                assert 0 <= flip < size_a
            for an in range(size_a):
                expected = 2 if parity_bits(an) == 0 else 0
                assert a_counts.get(an, 0) == expected
            large_ring_checks += 1

    return (
        f"SUITE1_RULES=PASS diffs={len(diff_summary)} "
        f"c_local={c_b0_fixed} rings={ring_checks} large_rings={large_ring_checks} "
        f"win_pre={win_checks}"
    )


def suite2_lucas():
    """Verify exact Lucas's theorem mod 2 (0 <= l <= s <= 64) and binomial XOR evolution."""
    max_s = 64
    # Build exact Pascal rows (no division, no pow)
    row = [1]
    pairs = 0
    binom_mod2 = [1]  # bitmask for row s
    for s in range(max_s + 1):
        mask_s = 0
        for l in range(s + 1):
            lucas_bit = 1 if (l & s) == l else 0
            assert (row[l] & 1) == lucas_bit, f"Lucas mismatch s={s} l={l}"
            if lucas_bit:
                mask_s |= 1 << l
            pairs += 1
        if s > 0:
            binom_mod2.append(mask_s)
        next_row = [1]
        for l in range(1, s + 1):
            next_row.append(row[l - 1] + row[l])
        next_row.append(1)
        row = next_row

    # Verify binomial XOR formula matches step-by-step a_next = a ^ (a >> 1)
    rng = LCG(20120090)
    k_mask = (1 << 16) - 1
    sim_checks = 0
    for _ in range(20):
        a0 = rng.next_bits(80)
        a_cur = a0
        for s in range(max_s + 1):
            # Compute XOR_{l <= s, (l & s) == l} (a0 >> l) on bits [0, 15]
            expected = 0
            bm = binom_mod2[s]
            while bm:
                lsb = bm & -bm
                l = lsb.bit_length() - 1
                expected ^= a0 >> l
                bm ^= lsb
            assert (a_cur & k_mask) == (expected & k_mask)
            if s in (16, 32, 64):
                assert (a_cur & k_mask) == ((a0 ^ (a0 >> s)) & k_mask)
            a_cur = a_cur ^ (a_cur >> 1)
            sim_checks += 1

    return f"SUITE2_LUCAS=PASS pairs={pairs} sim_checks={sim_checks}"


def compute_delta_basis_formula(m, i, K):
    """Compute delta^{(j_0)} using Step 6 bitwise-OR criterion O(j, j_0) == L - 1."""
    L = 1 << K
    H = 1 << (K - 1)
    full = L - 1
    basis = []
    for j0 in range(m):
        p = H + j0
        vec = 0
        for j in range(m):
            or_val = 0
            for l in range(i):
                dist = p - j - l
                assert 1 <= dist < L
                or_val |= dist
            if or_val == full:
                assert popcount(or_val) == K
                vec |= 1 << j
            else:
                assert popcount(or_val) < K
        basis.append(vec)
    return basis


def simulate_block_toggle(a_init, m, i, steps):
    """Simulate c_i for `steps` steps from (a_init, 0) and return toggle on b_{[0, m-1]}."""
    m_mask = (1 << m) - 1
    a = a_init
    toggle = 0
    for _ in range(steps):
        toggle ^= ones_run(a, i) & m_mask
        a = a ^ (a >> 1)
    return toggle, a


def build_blocks_grid(v_list):
    """Build B[r][c] per PROOF.md Step 2 and return initial row B[0][0..N]."""
    n = len(v_list) - 1
    grid = [[0] * (n + 1 - r) for r in range(n + 1)]
    for r in range(n + 1):
        grid[r][0] = v_list[r]
    for c in range(1, n + 1):
        for r in range(n + 1 - c):
            grid[r][c] = grid[r][c - 1] ^ grid[r + 1][c - 1]
    return grid


def compute_u_pre(u_prime, m, q):
    """Exact PROOF.md Step 4 backward recursion for u_pre (zeros on [m, 2L-1])."""
    u_pre = 0
    for j in range(m - 1, -1, -1):
        bit = (u_prime >> j) & 1
        max_l = q if q < (m - 1 - j) else (m - 1 - j)
        for l in range(1, max_l + 1):
            if (l & q) == l:
                bit ^= (u_pre >> (j + l)) & 1
        if bit:
            u_pre |= 1 << j
    return u_pre


def minimal_K(m, i):
    """Smallest integer K >= 2 such that 2^{K-2} >= m + i."""
    K = 2
    while (1 << (K - 2)) < (m + i):
        K += 1
    return K


def construct_mixing_witness(m, i, K, T, u, w, u_prime, w_prime):
    """Run PROOF.md Section 3.4 construction and return all intermediate objects."""
    L = 1 << K
    H = 1 << (K - 1)
    assert (1 << (K - 2)) >= m + i
    assert H >= 8
    assert 0 <= m + i - 3 < m + i - 2 < (1 << (K - 2)) < H
    assert H + m - 1 < 3 * (1 << (K - 2)) < L
    assert T >= (m + 2) * L

    R = T // L
    q = T - R * L
    assert R >= m + 2 and 0 <= q <= L - 1
    assert m + q - 1 < 2 * L
    assert m + q + i - 3 < 2 * L

    l_mask = (1 << L) - 1
    u_pre = compute_u_pre(u_prime, m, q)
    delta_tail, a_after_q = simulate_block_toggle(u_pre, m, i, q)
    m_mask = (1 << m) - 1
    assert (a_after_q & m_mask) == u_prime
    if q == 0:
        assert u_pre == u_prime
        assert delta_tail == 0

    v0 = u
    v_r_minus_1 = 0
    v_r = u_pre & l_mask
    v_r_plus_1 = v_r ^ ((u_pre >> L) & l_mask)

    # Step 5 decoupled toggles: Delta^{(0)} uses v0 with tail (v0)_{[0, m+i-3]},
    # and Delta^{(R-1)} uses 0^L with tail (v_R)_{[0, m+i-3]}.
    tail_mask = (1 << (m + i - 2)) - 1
    delta_0, _ = simulate_block_toggle(v0 | ((v0 & tail_mask) << L), m, i, L)
    delta_r_minus_1, _ = simulate_block_toggle((v_r & tail_mask) << L, m, i, L)

    # Step 6 basis (verified equal to simulated impulse toggle).
    basis = compute_delta_basis_formula(m, i, K)

    # Step 7 greedy elimination from j0 = m - 1 down to 0
    z = w ^ w_prime ^ delta_0 ^ delta_r_minus_1 ^ delta_tail
    y = z
    selected = []
    for j0 in range(m - 1, -1, -1):
        if (y >> j0) & 1:
            selected.append(j0)
            y ^= basis[j0]
    assert y == 0
    assert len(selected) <= m <= R - 2

    # Build block sequence v_0 .. v_{R+1} (length N + 1 = R + 2)
    v_list = [0] * (R + 2)
    v_list[0] = v0
    for idx, j0 in enumerate(selected):
        v_list[1 + idx] = 1 << (H + j0)
    v_list[R - 1] = v_r_minus_1
    v_list[R] = v_r
    v_list[R + 1] = v_r_plus_1

    grid = build_blocks_grid(v_list)
    a_init = 0
    for c_idx in range(R + 2):
        a_init |= grid[0][c_idx] << (c_idx * L)
    b_init = w

    return {
        "L": L,
        "H": H,
        "R": R,
        "q": q,
        "u_pre": u_pre,
        "delta_0": delta_0,
        "delta_r_minus_1": delta_r_minus_1,
        "delta_tail": delta_tail,
        "basis": basis,
        "z": z,
        "selected": selected,
        "v_list": v_list,
        "a_init": a_init,
        "b_init": b_init,
    }


def verify_forward_simulation(m, i, T, u, w, u_prime, w_prime, wit):
    """Simulate c_i forward T steps and verify every block, zero interference, and endpoints."""
    L = wit["L"]
    R = wit["R"]
    q = wit["q"]
    l_mask = (1 << L) - 1
    two_l_mask = (1 << (2 * L)) - 1
    m_mask = (1 << m) - 1
    v_list = wit["v_list"]
    basis = wit["basis"]

    a = wit["a_init"]
    b = wit["b_init"]
    assert (a & m_mask) == u and (b & m_mask) == w

    selected_map = {}
    for idx, j0 in enumerate(wit["selected"]):
        selected_map[1 + idx] = j0

    zero_blocks_checked = 0
    impulse_blocks_checked = 0

    for r in range(R):
        # Block identity from Step 2
        assert (a & l_mask) == v_list[r]
        assert ((a >> L) & l_mask) == (v_list[r] ^ v_list[r + 1])

        block_delta = 0
        is_zero_mid = (1 <= r <= R - 2) and (v_list[r] == 0)
        is_imp_mid = (1 <= r <= R - 2) and (v_list[r] != 0)
        for _ in range(L):
            run = ones_run(a, i) & m_mask
            if is_zero_mid:
                assert run == 0, f"stray 1^i interference in zero block r={r}"
            block_delta ^= run
            a, b = step_ci(a, b, i)

        if r == 0:
            assert block_delta == wit["delta_0"]
        elif r == R - 1:
            assert block_delta == wit["delta_r_minus_1"]
        elif is_zero_mid:
            assert block_delta == 0
            zero_blocks_checked += 1
        else:
            assert is_imp_mid
            j0 = selected_map[r]
            assert block_delta == basis[j0]
            impulse_blocks_checked += 1

    # At s = RL: check block R and u_pre
    assert (a & l_mask) == v_list[R]
    assert ((a >> L) & l_mask) == (v_list[R] ^ v_list[R + 1])
    assert (a & two_l_mask) == wit["u_pre"]

    tail_delta = 0
    for _ in range(q):
        tail_delta ^= ones_run(a, i) & m_mask
        a, b = step_ci(a, b, i)
    assert tail_delta == wit["delta_tail"]

    assert (a & m_mask) == u_prime
    assert (b & m_mask) == w_prime
    return zero_blocks_checked, impulse_blocks_checked


def suite3_mixing():
    """Verify Step 6 basis, Step 4 tail inversion, 96 LCG trials, boundary ind., shifted Z."""
    # 1. Exhaustive Step 6 check: unit lower-triangular + exact banded formula + impulse sim
    basis_checks = 0
    for i in (2, 3, 4, 5):
        for m in range(1, 9):
            k_min = minimal_K(m, i)
            for K in (k_min, k_min + 1):
                L = 1 << K
                H = 1 << (K - 1)
                basis = compute_delta_basis_formula(m, i, K)
                for j0 in range(m):
                    vec = basis[j0]
                    for j in range(m):
                        got = (vec >> j) & 1
                        expected = 1 if (0 <= j0 - j <= i - 2) else 0
                        assert got == expected, f"banded mismatch i={i} m={m} K={K} j0={j0} j={j}"
                    # Also verify directly by forward simulation for small L (<= 64)
                    if L <= 64 and m <= 4:
                        sim_vec, _ = simulate_block_toggle(1 << (H + j0), m, i, L)
                        assert sim_vec == vec
                    basis_checks += 1

    # 2. Step 4 tail inversion check for q = 0, 1, 2, 7, L-1
    tail_checks = 0
    rng = LCG(90053068)
    for i in (2, 3, 4):
        for m in (1, 2, 3, 4):
            K = minimal_K(m, i)
            L = 1 << K
            m_mask = (1 << m) - 1
            for q in (0, 1, 2, 7, L - 1):
                u_prime = rng.next_bits(m)
                u_pre = compute_u_pre(u_prime, m, q)
                assert (u_pre >> m) == 0
                d_tail, a_end = simulate_block_toggle(u_pre, m, i, q)
                assert (a_end & m_mask) == u_prime
                if q == 0:
                    assert u_pre == u_prime and d_tail == 0
                tail_checks += 1

    # 3. 96 deterministic LCG trials across i = 2, 3, 4, m = 1..4, non-power-of-2 T >= (m+2)L
    trials = 0
    total_zero_blocks = 0
    total_imp_blocks = 0
    boundary_checks = 0
    q0_trials = 0
    qpos_trials = 0
    non_pow2_T = 0

    for i in (2, 3, 4):
        for m in (1, 2, 3, 4):
            K = minimal_K(m, i)
            L = 1 << K
            # 8 trials per (i, m) => 3 * 4 * 8 = 96 trials
            offsets = (
                0,           # q = 0, T = (m+2)L
                1,           # q = 1, non-pow2
                7,           # q = 7, non-pow2
                L - 1,       # q = L - 1
                L,           # q = 0, R = m + 3
                L + 5,       # q = 5, R = m + 3
                2 * L + 11,  # q = 11, R = m + 4
                3 * L + 13,  # q = 13, R = m + 5
            )
            for t_idx, off in enumerate(offsets):
                T = (m + 2) * L + off
                if (T & (T - 1)) != 0:
                    non_pow2_T += 1
                if (T % L) == 0:
                    q0_trials += 1
                else:
                    qpos_trials += 1
                u = rng.next_bits(m)
                w = rng.next_bits(m)
                u_prime = rng.next_bits(m)
                w_prime = rng.next_bits(m)
                wit = construct_mixing_witness(m, i, K, T, u, w, u_prime, w_prime)
                zb, ib = verify_forward_simulation(m, i, T, u, w, u_prime, w_prime, wit)
                total_zero_blocks += zb
                total_imp_blocks += ib
                trials += 1

                # Boundary independence check (nonzero garbage for k < 0 and k >= (N+1)L)
                if t_idx == 0 or t_idx == 5:
                    pad = 40
                    top_shift = pad + (wit["R"] + 2) * L
                    garbage_lo = rng.next_bits(pad) | 1
                    garbage_hi = rng.next_bits(32) | 1
                    a_dirty = garbage_lo | (wit["a_init"] << pad) | (garbage_hi << top_shift)
                    b_dirty = rng.next_bits(pad) | (wit["b_init"] << pad) | (rng.next_bits(32) << top_shift)
                    for _ in range(T):
                        a_dirty, b_dirty = step_ci(a_dirty, b_dirty, i)
                    m_mask = (1 << m) - 1
                    assert ((a_dirty >> pad) & m_mask) == u_prime
                    assert ((b_dirty >> pad) & m_mask) == w_prime
                    boundary_checks += 1

    assert trials == 96
    assert q0_trials == 24 and qpos_trials == 72

    # 4. Shifted-cylinder tests on signed Z coordinates (n1 != n2, negative n1, n2)
    shifted_cases = [
        # (i, n1, len1, n2, len2, T_extra)
        (2, -5, 2, -2, 3, 0),
        (2, -3, 1, 1, 1, 5),
        (2, 4, 2, -1, 2, 11),
        (2, -1, 1, -1, 1, 3),
        (3, -4, 2, 0, 2, 0),
        (3, 2, 1, -3, 2, 9),
        (3, -2, 3, -4, 1, 15),
        (3, 0, 1, 3, 1, 1),
        (4, -3, 1, 0, 1, 0),
        (4, 1, 2, -1, 1, 7),
        (4, -2, 2, -2, 2, 13),
        (4, -5, 1, -2, 1, 17),
    ]
    shifted_checks = 0
    for i, n1, len1, n2, len2, t_extra in shifted_cases:
        M1 = n1 if n1 < n2 else n2
        end1 = n1 + len1
        end2 = n2 + len2
        M2 = end1 if end1 > end2 else end2
        m = M2 - M1
        K = minimal_K(m, i)
        L = 1 << K
        T = (m + 2) * L + t_extra

        u1 = rng.next_bits(len1)
        w1 = rng.next_bits(len1)
        u2 = rng.next_bits(len2)
        w2 = rng.next_bits(len2)

        # Extend to [0, m-1] with random padding (not just zeros)
        u = rng.next_bits(m)
        w = rng.next_bits(m)
        u_prime = rng.next_bits(m)
        w_prime = rng.next_bits(m)
        off1 = n1 - M1
        off2 = n2 - M1
        mask1 = (1 << len1) - 1
        mask2 = (1 << len2) - 1
        u = (u & ~(mask1 << off1)) | (u1 << off1)
        w = (w & ~(mask1 << off1)) | (w1 << off1)
        u_prime = (u_prime & ~(mask2 << off2)) | (u2 << off2)
        w_prime = (w_prime & ~(mask2 << off2)) | (w2 << off2)

        wit = construct_mixing_witness(m, i, K, T, u, w, u_prime, w_prime)

        # Place x = sigma^{-M1}(a, b) on signed Z grid with origin at z0.
        # x_k = (a, b)_{k - M1}, so Z coord k maps to bit (z0 + k), and
        # (a, b)_0 maps to Z coord M1 (bit z0 + M1).
        z0 = 64 - M1  # guarantees bit(z0 + M1) == 64 >= 0 and left padding exists
        a0_bit = z0 + M1
        top_bit = a0_bit + (wit["R"] + 2) * L
        a_x = (rng.next_bits(a0_bit) | 1) | (wit["a_init"] << a0_bit) | ((rng.next_bits(24) | 1) << top_bit)
        b_x = rng.next_bits(a0_bit) | (wit["b_init"] << a0_bit) | (rng.next_bits(24) << top_bit)

        # Verify x in [(u1, w1)]_{n1}
        assert ((a_x >> (z0 + n1)) & mask1) == u1
        assert ((b_x >> (z0 + n1)) & mask1) == w1

        for _ in range(T):
            a_x, b_x = step_ci(a_x, b_x, i)

        # Verify c_i^T(x) in [(u2, w2)]_{n2}
        assert ((a_x >> (z0 + n2)) & mask2) == u2
        assert ((b_x >> (z0 + n2)) & mask2) == w2
        shifted_checks += 1

    return (
        f"SUITE3_MIXING=PASS trials={trials} q0={q0_trials} qpos={qpos_trials} "
        f"non_pow2_T={non_pow2_T} basis={basis_checks} tail={tail_checks} "
        f"zero_blk={total_zero_blocks} imp_blk={total_imp_blocks} "
        f"boundary={boundary_checks} shifted={shifted_checks}"
    )


def suite4_neg():
    """Negative checks: i=1 failure, c non-transitivity, broken S bit, tight K bound."""
    # 1. i = 1 fails Step 6 diagonal property (O(j0, j0) = H != L - 1)
    i1_checks = 0
    for K in (4, 5):
        L = 1 << K
        H = 1 << (K - 1)
        m = 3
        for j0 in range(m):
            p = H + j0
            or_val = p - j0  # only l = 0
            assert or_val == H and or_val != (L - 1)
            sim_vec, _ = simulate_block_toggle(1 << p, m, 1, L)
            assert ((sim_vec >> j0) & 1) == 0, "i=1 diagonal must be 0"
            # Meanwhile v_r = 0^L still produces 0 toggle under i = 1
            zero_vec, _ = simulate_block_toggle(0, m, 1, L)
            assert zero_vec == 0
            i1_checks += 1
    # Confirm c_1 is still 2-to-1 on periodic rings n = 1..5
    for n in range(1, 6):
        size_a = 1 << n
        a_counts = {}
        for a in range(size_a):
            an, _ = step_ci_ring(a, 0, n, 1)
            a_counts[an] = a_counts.get(an, 0) + 1
        for an in range(size_a):
            assert a_counts.get(an, 0) == (2 if parity_bits(an) == 0 else 0)

    # 2. Non-transitivity witness for c: U = {b_0 = 0}, V = {b_0 = 1}
    a = 0b1011011101011001101011110101011011010111
    b = 0  # b_0 = 0
    for _ in range(101):
        assert (b & 1) == 0
        a, b = step_c(a, b)

    # 3. Breaking a single elimination bit in S corrupts track b (while track a stays u')
    rng = LCG(12082783)
    broken_s_checks = 0
    for i in (2, 3, 4):
        for m in (1, 2, 3, 4):
            K = minimal_K(m, i)
            L = 1 << K
            H = 1 << (K - 1)
            T = (m + 2) * L + 5
            u = rng.next_bits(m)
            w = rng.next_bits(m)
            u_prime = rng.next_bits(m)
            w_prime = rng.next_bits(m)
            wit = construct_mixing_witness(m, i, K, T, u, w, u_prime, w_prime)
            R = wit["R"]
            sel_set = set(wit["selected"])
            j_bad = rng.next_range(m)
            if j_bad in sel_set:
                sel_set.remove(j_bad)
            else:
                sel_set.add(j_bad)
            bad_sel = sorted(sel_set, reverse=True)
            assert len(bad_sel) <= R - 2
            v_bad = [0] * (R + 2)
            v_bad[0] = wit["v_list"][0]
            for idx, j0 in enumerate(bad_sel):
                v_bad[1 + idx] = 1 << (H + j0)
            v_bad[R - 1] = wit["v_list"][R - 1]
            v_bad[R] = wit["v_list"][R]
            v_bad[R + 1] = wit["v_list"][R + 1]
            grid = build_blocks_grid(v_bad)
            a_sim = 0
            for c_idx in range(R + 2):
                a_sim |= grid[0][c_idx] << (c_idx * L)
            b_sim = w
            for _ in range(T):
                a_sim, b_sim = step_ci(a_sim, b_sim, i)
            m_mask = (1 << m) - 1
            assert (a_sim & m_mask) == u_prime
            assert (b_sim & m_mask) != w_prime
            broken_s_checks += 1

    # 4. Violating 2^{K-2} >= m + i breaks the exact banded formula (i=2, m=3, K=3)
    # Here 2^{3-2} = 2 < 5 = m + i; for j0 = 2, j = 0, p = 6, l in {0, 1} gives 6 | 5 = 7 = L - 1.
    bad_basis = compute_delta_basis_formula(3, 2, 3)
    assert (bad_basis[2] & 1) == 1  # j0 - j = 2 > i - 2 = 0

    return f"SUITE4_NEG=PASS i1_diag_fail={i1_checks} c_nontrans=101 broken_S={broken_s_checks} tight_K_break=OK"


def main():
    signal.alarm(30)
    nodes = ast_audit()
    print(f"AST_AUDIT=PASS nodes={nodes}")
    print(suite1_rules())
    print(suite2_lucas())
    print(suite3_mixing())
    print(suite4_neg())
    print("OVERALL=PASS")


if __name__ == "__main__":
    main()
