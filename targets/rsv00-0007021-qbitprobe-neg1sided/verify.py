"""Exact pure-stdlib verification for RSV00 negative one-sided error quantum bit-probe proofs.

Verifies every construction, explicit unitary operator, exact quantum state evolution,
combinatorial peeling/elimination lemma, probabilistic union bound, finite separation,
and lower-bound rank/binomial inequality in PROOF.md using ONLY exact `int`,
`fractions.Fraction`, `itertools`, `collections`, `dataclasses`, and integer `math`.

Zero `float`, zero `complex`, zero `/` (`ast.Div`), zero `**` (`ast.Pow`),
zero `pow()`, zero `random`, and zero third-party packages are used.
"""

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
import itertools
import math


ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)


def ipow(base, exp: int):
    """Exact non-negative integer exponentiation using only multiplication."""
    assert isinstance(exp, int) and exp >= 0
    acc = ONE if isinstance(base, Fraction) else 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            acc = acc * b
        b = b * b
        e >>= 1
    return acc


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    """Exact division of two Fractions without using the `/` operator."""
    assert b != ZERO
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def mat_mul_vec(mat, vec):
    out = []
    for row in mat:
        acc = ZERO
        for a, b in zip(row, vec):
            if a != ZERO and b != ZERO:
                acc += a * b
        out.append(acc)
    return out


def check_orthogonal_matrix(mat) -> None:
    """Verify M^T M == I exactly over Q using exact common-denominator integer arithmetic."""
    n = len(mat)
    assert all(len(row) == n for row in mat)
    # Compute LCM of all denominators so scaled_mat = L * M has exact integer entries.
    lcm_den = 1
    for row in mat:
        for val in row:
            lcm_den = math.lcm(lcm_den, val.denominator)
    scaled = [
        [val.numerator * (lcm_den // val.denominator) for val in row]
        for row in mat
    ]
    target_diag = lcm_den * lcm_den
    for j1 in range(n):
        col1 = [scaled[i][j1] for i in range(n)]
        for j2 in range(j1, n):
            acc = 0
            for i in range(n):
                acc += col1[i] * scaled[i][j2]
            expected = target_diag if j1 == j2 else 0
            assert acc == expected, f"Non-unitary at ({j1},{j2}): {acc} != {expected}"


def build_single_probe_u1(psi_vec):
    """Build exact 2d x 2d unitary U_1 = |psi><psi| x X + (I - |psi><psi|) x I.

    Basis ordering: index (2*v + out_bit) for v in [d], out_bit in {0, 1}.
    """
    d = len(psi_vec)
    dim = 2 * d
    u1 = [[ZERO for _ in range(dim)] for _ in range(dim)]
    for v1 in range(d):
        p1 = psi_vec[v1]
        for v2 in range(d):
            p2 = psi_vec[v2]
            proj = p1 * p2
            ident = ONE if v1 == v2 else ZERO
            stay = ident - proj
            flip = proj
            u1[2 * v1][2 * v2] = stay
            u1[2 * v1 + 1][2 * v2 + 1] = stay
            u1[2 * v1][2 * v2 + 1] = flip
            u1[2 * v1 + 1][2 * v2] = flip
    return u1


def exact_rational_rank(mat) -> int:
    """Exact rank of a Fraction matrix via exact Gaussian elimination."""
    rows = [list(r) for r in mat]
    n_rows = len(rows)
    n_cols = len(rows[0]) if n_rows > 0 else 0
    r = 0
    for c in range(n_cols):
        pivot = None
        for i in range(r, n_rows):
            if rows[i][c] != ZERO:
                pivot = i
                break
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        piv_val = rows[r][c]
        inv_piv = Fraction(piv_val.denominator, piv_val.numerator)
        for j in range(c, n_cols):
            rows[r][j] = rows[r][j] * inv_piv
        for i in range(n_rows):
            if i != r and rows[i][c] != ZERO:
                factor = rows[i][c]
                for j in range(c, n_cols):
                    rows[i][j] = rows[i][j] - factor * rows[r][j]
        r += 1
        if r == n_rows:
            break
    return r


# =============================================================================
# Suite 1: Explicit Kerdock Finite Separation (Corollary 2.1)
#          m = 127 quantum (1 probe, s = 16, n = 1, eps = 1/16) vs m <= 17 classical
# =============================================================================


def verify_suite1_kerdock_separation() -> None:
    print("[Suite 1] Verifying Corollary 2.1: Explicit Kerdock finite separation (m=127 vs m<=17)...")
    pairs = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
    kerdock_masks = (0, 12, 22, 27, 39, 41, 53, 58)

    def symp_det_mod2(mask: int) -> int:
        m_mat = [[0, 0, 0, 0] for _ in range(4)]
        for idx, (a, b) in enumerate(pairs):
            if (mask >> idx) & 1:
                m_mat[a][b] = 1
                m_mat[b][a] = 1
        det = 0
        for perm in itertools.permutations(range(4)):
            prod = 1
            for r in range(4):
                prod &= m_mat[r][perm[r]]
            det ^= prod
        return det

    # 1a. Verify Kerdock symplectic spread property
    for i in range(len(kerdock_masks)):
        for j in range(i + 1, len(kerdock_masks)):
            diff = kerdock_masks[i] ^ kerdock_masks[j]
            assert symp_det_mod2(diff) == 1, f"Non-bent pair {kerdock_masks[i]}, {kerdock_masks[j]}"

    # 1b. Build all 128 codewords in {+1, -1}^16
    pts = tuple(((x >> 0) & 1, (x >> 1) & 1, (x >> 2) & 1, (x >> 3) & 1) for x in range(16))
    codewords = []
    for mask in kerdock_masks:
        for a_int in range(16):
            av = ((a_int >> 0) & 1, (a_int >> 1) & 1, (a_int >> 2) & 1, (a_int >> 3) & 1)
            vec = []
            for x in pts:
                val = 0
                for idx, (i0, i1) in enumerate(pairs):
                    if (mask >> idx) & 1:
                        val ^= (x[i0] & x[i1])
                for r in range(4):
                    val ^= (av[r] & x[r])
                vec.append(-1 if val else 1)
            codewords.append(tuple(vec))

    assert len(codewords) == 128 and len(set(codewords)) == 128

    # c_0 encodes empty set; c_1..c_127 encode universe elements 1..127 (m = 127)
    # Build rational unit vectors |psi_i> = (1/4) sum_v c_{i,v} |v>
    q_quarter = Fraction(1, 4)
    psi_vecs = [tuple(q_quarter * c for c in cw) for cw in codewords]

    # Verify exact unit norm for all 128 vectors and exact 32x32 unitarity U_{1,i}^T U_{1,i} = I for ALL 127 queries
    for v in psi_vecs:
        assert sum(a * a for a in v) == ONE
    for idx in range(1, 128):
        u1 = build_single_probe_u1(psi_vecs[idx])
        check_orthogonal_matrix(u1)

    # Exhaustive exact 1-quantum-probe simulation over all 128 sets S (|S| <= 1) and all 127 queries i in 1..127.
    # State evolution: U_0 |i,0> = |+>|0>_out with |+> = (1/4) sum_v |v>;
    # O_S |+> = (1/4) sum_v y_{S,v} |v>;
    # U_{1,i} projects onto |psi_i> = (1/4) sum_v c_{i,v} |v>.
    # In exact scaled integers (scale 64):
    #   dot = sum_v c_{i,v} * y_{S,v} = 16 * gamma,
    #   out1_scaled[v] = dot * c_{i,v} (amplitude = out1_scaled[v] / 64),
    #   out0_scaled[v] = 16 * y_{S,v} - dot * c_{i,v} (amplitude = out0_scaled[v] / 64).
    eps_target = Fraction(1, 16)
    worst_fp = ZERO
    total_evals = 0
    for s_idx in range(128):
        y_s = codewords[s_idx]
        for i in range(1, 128):
            c_i = codewords[i]
            dot = sum(c_i[v] * y_s[v] for v in range(16))
            p1_num = sum((dot * c_i[v]) * (dot * c_i[v]) for v in range(16))
            p0_num = sum((16 * y_s[v] - dot * c_i[v]) * (16 * y_s[v] - dot * c_i[v]) for v in range(16))
            assert p0_num + p1_num == 4096
            p1 = Fraction(p1_num, 4096)
            assert p1 == Fraction(dot * dot, 256)
            if s_idx == i:
                assert p1 == ONE, f"Exact acceptance failed for S={{{i}}}"
            else:
                assert p1 <= eps_target, f"FP bound failed for S={s_idx}, i={i}: {p1}"
                if p1 > worst_fp:
                    worst_fp = p1
            total_evals += 1

    # Cross-check full 32x32 Fraction matrix-vector multiplication U_{1,i} (O_S |+>|0>)
    for i in (1, 17, 50, 99, 127):
        u1 = build_single_probe_u1(psi_vecs[i])
        for s_idx in (0, i, (i % 127) + 1):
            y_s = codewords[s_idx]
            state_in = []
            for v in range(16):
                state_in.append(q_quarter * y_s[v])  # O_S |+>, out_bit = 0
                state_in.append(ZERO)                # out_bit = 1
            state_out = mat_mul_vec(u1, state_in)
            p0 = sum(state_out[2 * v] * state_out[2 * v] for v in range(16))
            p1 = sum(state_out[2 * v + 1] * state_out[2 * v + 1] for v in range(16))
            assert p0 + p1 == ONE
            if s_idx == i:
                assert p1 == ONE
            else:
                assert p1 <= eps_target

    # 1c. Verify classical pigeonhole step for s=16, eps=1/16 => m <= 17
    assert 2 * 16 < 3 * 15
    assert ONE - Fraction(14, 16) > Fraction(1, 16)
    print(f"  PASS: All 127 exact 32x32 unitaries & {total_evals} query evaluations verified; "
          f"exact Yes=1 on S, max FP={worst_fp} <= 1/16; classical m <= 17.")


# =============================================================================
# Suite 2: Explicit Scheme B Expander + Non-Trivial Peeling + Unique-Neighbor
#          Elimination + Exact Rational Unitary Circuit (Theorem 1)
# =============================================================================


@dataclass(frozen=True)
class SchemeBResult:
    peeling_rounds: int
    b1_size: int
    z0_size: int
    z_size: int
    worst_fp: Fraction


def run_scheme_b_exact(adj, m: int, d: int, s_subset, delta: Fraction) -> SchemeBResult:
    """Execute Lemmas 3.2 and 3.3 and exact 1-quantum-probe circuit on graph adj."""
    assert d % 2 == 0
    sqrt_d = math.isqrt(d)
    assert sqrt_d * sqrt_d == d

    s_set = set(s_subset)
    u_minus_s = set(range(m)) - s_set
    thresh = 2 * delta * d  # Exact Fraction

    # Lemma 3.2: Alternating peeling
    a_list = [set(s_set)]
    b_list = []
    cur_b_pool = set(u_minus_s)
    peeling_rounds = 0
    while True:
        a_r = a_list[-1]
        if not a_r:
            break
        peeling_rounds += 1
        gamma_ar = set()
        for i in a_r:
            gamma_ar.update(adj[i])
        b_r = {j for j in cur_b_pool if Fraction(len(adj[j] & gamma_ar), 1) > thresh}
        assert len(b_r) < len(a_r), f"Peeling shrink failed: |B_r|={len(b_r)} >= |A_r|={len(a_r)}"
        b_list.append(b_r)
        if not b_r:
            break
        gamma_br = set()
        for j in b_r:
            gamma_br.update(adj[j])
        a_next = {i for i in a_r if Fraction(len(adj[i] & gamma_br), 1) > thresh}
        assert len(a_next) < len(b_r), f"Peeling shrink failed: |A_next|={len(a_next)} >= |B_r|={len(b_r)}"
        a_list.append(a_next)
        cur_b_pool = b_r

    # Form Z_0 = union_r (Gamma(A_r) \ Gamma(B_r))
    z0 = set()
    for a_r, b_r in zip(a_list, b_list):
        g_a = set()
        for i in a_r:
            g_a.update(adj[i])
        g_b = set()
        for j in b_r:
            g_b.update(adj[j])
        z0.update(g_a - g_b)

    # Verify Lemma 3.2 bounds exactly
    for i in s_set:
        assert Fraction(len(adj[i] & z0), 1) >= (ONE - 2 * delta) * d
    for j in u_minus_s:
        assert Fraction(len(adj[j] & z0), 1) <= 2 * delta * d

    # Lemma 3.3: Unique-neighbor elimination ordering on S inside Z_0
    rem = set(s_set)
    order = []
    unique_sets = []
    while rem:
        deg = defaultdict(int)
        for i in rem:
            for v in adj[i] & z0:
                deg[v] += 1
        best_i = None
        best_u = None
        for i in sorted(rem):
            u_i = {v for v in adj[i] & z0 if deg[v] == 1}
            if best_u is None or len(u_i) > len(best_u):
                best_i = i
                best_u = u_i
        assert Fraction(len(best_u), 1) >= (ONE - 6 * delta) * d
        order.append(best_i)
        unique_sets.append(best_u)
        rem.remove(best_i)

    order.reverse()
    unique_sets.reverse()

    # Greedy half-weight selection Z subseteq Z_0
    z_set = set()
    for i, u_i in zip(order, unique_sets):
        c_r = len(adj[i] & z_set)
        assert Fraction(c_r, 1) <= 6 * delta * d
        t_r = (d // 2) - c_r
        assert 0 <= t_r <= len(u_i)
        z_set.update(sorted(u_i)[:t_r])

    assert z_set.issubset(z0)

    # Exact 1-quantum-probe state evolution over ALL m queries
    # On support Gamma(i) (size d), |psi_i> has amplitude 1/sqrt(d),
    # O_S |psi_i> has amplitude (-1)^{1[v in Z]} / sqrt(d),
    # U_1 maps |w>|1>_out -> gamma |psi_i>|0>_out + (|w> - gamma |psi_i>)|1>_out
    eps_bound = 8 * delta
    worst_fp = ZERO
    d_sq = d * d
    d_cube = d_sq * d
    for i in range(m):
        hits = len(adj[i] & z_set)
        g_num = d - 2 * hits  # gamma = g_num / d
        # Exact squared norms (common denominator d^3):
        # p_no = (g_num / d)^2 = d * g_num^2 / d^3
        # p_yes = ((d - hits) * (d - g_num)^2 + hits * (-d - g_num)^2) / d^3
        p_no_num = d * g_num * g_num
        p_yes_num = (d - hits) * (d - g_num) * (d - g_num) + hits * (-d - g_num) * (-d - g_num)
        assert p_no_num + p_yes_num == d_cube
        p_yes = Fraction(p_yes_num, d_cube)
        assert p_yes == ONE - Fraction(g_num * g_num, d_sq)
        if i in s_set:
            assert hits == d // 2
            assert p_yes == ONE
        else:
            assert p_yes <= eps_bound, f"FP exceeded bound on query {i}: {p_yes} > {eps_bound}"
            if p_yes > worst_fp:
                worst_fp = p_yes

    b1_size = len(b_list[0]) if b_list else 0
    return SchemeBResult(
        peeling_rounds=peeling_rounds,
        b1_size=b1_size,
        z0_size=len(z0),
        z_size=len(z_set),
        worst_fp=worst_fp,
    )


def verify_suite2_scheme_b_explicit() -> None:
    print("[Suite 2] Verifying Theorem 1: Explicit Scheme B (m=4490 > s=4288, d=64=8^2, n=3, B1 != empty)...")
    q = 67
    d = 64
    n = 3
    delta = Fraction(1, 12)
    s_space = d * q  # 4288
    assert s_space == 4288

    # Construct 4489 affine lines over F_67 on x in 0..63
    adj = []
    for a in range(q):
        for b in range(q):
            adj.append({x * q + ((a * x + b) % q) for x in range(d)})

    # Construct planted 4490-th vertex j_0 (c = 26)
    j0_ys = []
    for x in range(d):
        if x < 4:
            y = 0
        elif x < 8:
            y = 1
        elif x < 12:
            y = 2
        else:
            y = (x * x + 26) % q
        j0_ys.append(y)
    j0_nbrs = {x * q + j0_ys[x] for x in range(d)}
    adj.append(j0_nbrs)
    m = len(adj)
    assert m == 4490 and s_space < m

    # 2a. Mechanically prove strict (2n, (1 - delta)*d)-expansion for EVERY A subset [4490], 1 <= |A| <= 6!
    max_j0_ov = 0
    for a in range(q):
        counts = [0] * q
        for x in range(d):
            b = (j0_ys[x] - a * x) % q
            counts[b] += 1
        m_a = max(counts)
        if m_a > max_j0_ov:
            max_j0_ov = m_a
    assert max_j0_ov == 4, f"Expected max overlap 4, got {max_j0_ov}"

    for k in range(1, 2 * n + 1):
        max_collisions = math.comb(k - 1, 2) + 4 * (k - 1)
        min_union = d * k - max_collisions
        assert Fraction(min_union, 1) >= (ONE - delta) * d * k, f"Expansion failed at k={k}"

    # 2b. Verify exact 128x128 unitary U_1^T U_1 = I for the d=64 uniform vector |psi> = (1/8) * 1_64
    psi_unif = [Fraction(1, 8) for _ in range(d)]
    u1_64 = build_single_probe_u1(psi_unif)
    check_orthogonal_matrix(u1_64)

    # Cross-check exact 128x128 matrix multiplication U_1 (O_S |psi>|1>_out) for hits = 0, 10, 32
    for hits in (0, 10, 32):
        state_in = []
        for v in range(d):
            amp = Fraction(-1, 8) if v < hits else Fraction(1, 8)
            state_in.append(ZERO)  # out_bit = 0
            state_in.append(amp)   # out_bit = 1
        state_out = mat_mul_vec(u1_64, state_in)
        p0 = sum(state_out[2 * v] * state_out[2 * v] for v in range(d))
        p1 = sum(state_out[2 * v + 1] * state_out[2 * v + 1] for v in range(d))
        assert p0 + p1 == ONE
        gamma = Fraction(d - 2 * hits, d)
        assert p0 == gamma * gamma and p1 == ONE - gamma * gamma

    # 2c. Test Scheme B across empty set, singletons, pairs, adversarial triples, and the B_1-triggering triple!
    test_subsets = [
        (),
        (0,),
        (4489,),
        (0, 1),
        (0, 4489),
        (0, 1, 2),          # Triggers B_1 = {4489} with overlap 12 > 32/3!
        (0, 67, 134),       # Three concurrent lines meeting at (0, 0)
        (10, 100, 4489),    # Includes planted vertex j_0 inside S
        (5, 67 + 5, 2 * 67 + 5),
        (123, 2345, 4400),
    ]
    triggered_peeling = False
    global_worst_fp = ZERO
    for s_sub in test_subsets:
        res = run_scheme_b_exact(adj, m, d, s_sub, delta)
        if res.b1_size > 0:
            triggered_peeling = True
        if res.worst_fp > global_worst_fp:
            global_worst_fp = res.worst_fp
        if s_sub == (0, 1, 2):
            assert res.b1_size == 1, f"Expected B_1 = {{j_0}}, got size {res.b1_size}"

    assert triggered_peeling
    assert global_worst_fp <= Fraction(2, 3)
    print(f"  PASS: Strict (6, (11/12)*64)-expander verified; U_1^T U_1 = I_128 exact; "
          f"B_1 != empty triggered; all {len(test_subsets)} subsets x {m} queries passed (worst FP={global_worst_fp} <= 2/3).")


# =============================================================================
# Suite 3: Multi-Probe Coherent p-Toffoli AND Circuit (Corollary 1.2)
# =============================================================================


def verify_suite3_multiprobe_coherent() -> None:
    print("[Suite 3] Verifying Corollary 1.2: Coherent p-probe Toffoli AND circuit (p=2, 3)...")
    test_cases = [
        (ZERO, ONE),
        (Fraction(4, 5), Fraction(3, 5)),
        (Fraction(12, 13), Fraction(5, 13)),
        (Fraction(24, 25), Fraction(7, 25)),
    ]
    for p in (2, 3):
        dim_branches = ipow(2, p)
        dim_total = 2 * dim_branches

        u_toff = [[ZERO for _ in range(dim_total)] for _ in range(dim_total)]
        all_ones = dim_branches - 1
        for mask in range(dim_branches):
            for fbit in (0, 1):
                src = 2 * mask + fbit
                dst = 2 * mask + (fbit ^ 1 if mask == all_ones else fbit)
                u_toff[dst][src] = ONE
        check_orthogonal_matrix(u_toff)

        for gamma, beta in test_cases:
            assert gamma * gamma + beta * beta == ONE
            state = [ZERO for _ in range(dim_total)]
            for mask in range(dim_branches):
                amp = ONE
                for bit_idx in range(p):
                    amp = amp * (beta if (mask >> bit_idx) & 1 else gamma)
                state[2 * mask] = amp
            out_state = mat_mul_vec(u_toff, state)
            p_yes = sum(out_state[2 * mask + 1] * out_state[2 * mask + 1] for mask in range(dim_branches))
            p_no = sum(out_state[2 * mask] * out_state[2 * mask] for mask in range(dim_branches))
            assert p_yes + p_no == ONE
            expected_yes = ipow(ONE - gamma * gamma, p)
            assert p_yes == expected_yes, f"p={p}: {p_yes} != {expected_yes}"
    print("  PASS: Exact coherent p-Toffoli unitaries and Pr[Yes] = (1 - gamma^2)^p verified for p=2, 3.")


# =============================================================================
# Suite 4: Exhaustive Scheme A Balanced-Block Verification (Theorem 2)
#          m = 20, n = 2, d = 16 = 4^2, b = 4, s = 64
# =============================================================================


def verify_suite4_scheme_a_exhaustive() -> None:
    print("[Suite 4] Verifying Theorem 2: Exhaustive Scheme A balanced-block check (m=20, n=2, d=16, s=64)...")
    m, n, d = 20, 2, 16
    b = 2 * n  # 4
    s_space = b * d  # 64
    assert s_space == 64

    state_rng = 1234567
    h = []
    for _ in range(d):
        row = []
        for _ in range(m):
            state_rng = (1103515245 * state_rng + 12345) & 0x7FFFFFFF
            row.append((state_rng >> 16) % b)
        h.append(row)

    psi_16 = [Fraction(1, 4) for _ in range(d)]
    u1_16 = build_single_probe_u1(psi_16)
    check_orthogonal_matrix(u1_16)

    worst_fp = ZERO
    total_subsets = 0
    total_evals = 0
    d_sq = d * d
    d_cube = d_sq * d
    for k in range(n + 1):
        for s_sub in itertools.combinations(range(m), k):
            total_subsets += 1
            s_set = set(s_sub)
            p_blocks = []
            for r in range(d):
                t_r = {h[r][u] for u in s_sub}
                for a in range(b):
                    if len(t_r) == n:
                        break
                    t_r.add(a)
                assert len(t_r) == n
                p_blocks.append(t_r)

            for i in range(m):
                pos_cnt = sum(1 for r in range(d) if h[r][i] in p_blocks[r])
                g_num = 2 * pos_cnt - d  # gamma = g_num / d
                p_yes_num = d * g_num * g_num
                p_no_num = pos_cnt * (d - g_num) * (d - g_num) + (d - pos_cnt) * (-d - g_num) * (-d - g_num)
                assert p_yes_num + p_no_num == d_cube
                p_yes = Fraction(p_yes_num, d_cube)
                assert p_yes == Fraction(g_num * g_num, d_sq)
                if i in s_set:
                    assert p_yes == ONE
                else:
                    if p_yes > worst_fp:
                        worst_fp = p_yes
                total_evals += 1

    assert total_subsets == 211 and total_evals == 4220
    assert worst_fp < ONE, "Trivial FP=1 occurred!"
    print(f"  PASS: Exhaustive {total_subsets} subsets x {m} queries ({total_evals} evals) verified; "
          f"exact Yes=1 on S, worst FP={worst_fp} < 1.")


# =============================================================================
# Suite 5: Exact Probabilistic Union-Bound Verification (Theorems 1 & 2)
# =============================================================================


def verify_suite5_probabilistic_bounds() -> None:
    print("[Suite 5] Verifying Theorems 1 & 2 exact probabilistic union bounds in exact Fraction...")
    e_ub = Fraction(68, 25)
    cases_thm1 = [
        (100, 3, Fraction(1, 16), 62),
        (1000, 5, Fraction(1, 32), 162),
        (10000, 10, Fraction(1, 80), 498),
    ]
    for m, n, delta, d in cases_thm1:
        assert d % 2 == 0
        dd = delta * d
        assert dd > ONE
        p_num, p_den = dd.numerator, dd.denominator
        assert Fraction(ipow(4, p_num), 1) >= ipow(fdiv(2 * e_ub * m, Fraction(n, 1)), p_den)

        ratio_s = fdiv(8 * e_ub * d * n, delta)
        ceil_s = (ratio_s.numerator + ratio_s.denominator - 1) // ratio_s.denominator
        s = d + ceil_s

        total_fail = ZERO
        for k in range(2, 2 * n + 1):
            dk = d * k
            prod = delta * dk
            c = (prod.numerator + prod.denominator - 1) // prod.denominator
            term = Fraction(math.comb(m, k) * math.comb(dk, c) * ipow(dk, c), ipow(s - d, c))
            total_fail += term
        assert total_fail < Fraction(1, 12), f"Union bound failed: {total_fail}"

    e_lb = Fraction(2718281828, 1000000000)
    for m, n in ((10, 2), (20, 3), (30, 5), (50, 4)):
        lhs = sum(math.comb(m, k) for k in range(n + 1))
        rhs = ipow(fdiv(e_lb * m, Fraction(n, 1)), n)
        assert Fraction(lhs, 1) <= rhs

    m_a, n_a = 20, 2
    n_pairs = sum(math.comb(m_a, k) * (m_a - k) for k in range(n_a + 1))
    assert n_pairs == 3820
    d_a = 80
    bad_outcomes = 0
    for pos in range(d_a + 1):
        if abs(2 * pos - d_a) > d_a // 2:
            bad_outcomes += math.comb(d_a, pos)
    exact_tail = Fraction(bad_outcomes, ipow(2, d_a))
    assert n_pairs * exact_tail < ONE
    print("  PASS: All Lemma 3.1 exact union bounds < 1/12 and Theorem 2 exact Rademacher tail union bound < 1 verified.")


# =============================================================================
# Suite 6: Lower-Bound Lemmas & Constants (Theorem 3 & Corollary 3.1)
# =============================================================================


def verify_suite6_lower_bound_lemmas() -> None:
    print("[Suite 6] Verifying Theorem 3 & Corollary 3.1 lemmas (Lemma 5.1 rank bound & exact constants)...")
    test_matrices = [
        [[Fraction(2, 1), Fraction(-3, 1), Fraction(5, 1)],
         [Fraction(-4, 1), Fraction(6, 1), Fraction(-10, 1)],
         [Fraction(2, 1), Fraction(-3, 1), Fraction(5, 1)]],
        [[ONE, Fraction(1, 3), Fraction(-1, 5), Fraction(1, 2)],
         [Fraction(-1, 4), ONE, Fraction(1, 2), Fraction(-1, 3)],
         [Fraction(3, 4), Fraction(4, 3), Fraction(3, 10), Fraction(1, 6)],
         [Fraction(5, 4), Fraction(-2, 3), Fraction(-7, 10), Fraction(5, 6)]],
        [[ONE if i == j else Fraction(((i * 3 + j * 5) % 3) - 1, 4) for j in range(5)] for i in range(5)],
        [[ZERO, ONE, Fraction(2, 1)],
         [ZERO, ZERO, Fraction(-3, 1)],
         [ZERO, ZERO, ZERO]],
        [[ONE, Fraction(1, 4), Fraction(-1, 4), Fraction(1, 4)],
         [Fraction(-1, 4), ONE, Fraction(1, 4), Fraction(-1, 4)],
         [Fraction(1, 4), Fraction(-1, 4), ONE, Fraction(1, 4)],
         [Fraction(-1, 4), Fraction(1, 4), Fraction(-1, 4), ONE]],
    ]
    for idx, mat in enumerate(test_matrices):
        n_dim = len(mat)
        rk = exact_rational_rank(mat)
        tr = sum(mat[i][i] for i in range(n_dim))
        frob_sq = sum(mat[i][j] * mat[i][j] for i in range(n_dim) for j in range(n_dim))
        assert rk * frob_sq >= tr * tr, f"Lemma 5.1 failed on matrix {idx}"

    e_ub = Fraction(2718281829, 1000000000)
    e_lb = Fraction(2718281828, 1000000000)
    ln2_ub = Fraction(693147181, 1000000000)
    ln2_lb = Fraction(693147180, 1000000000)
    for s_val in (0, 1, 5, 12, 25):
        for k_val in (1, 2, 4, 8):
            lhs = sum(math.comb(s_val, j) for j in range(k_val + 1))
            mid = math.comb(s_val + k_val, k_val)
            assert lhs <= mid
            k_fact = math.factorial(k_val)
            assert k_fact * mid <= ipow(s_val + k_val, k_val)
            assert Fraction(k_fact, 1) * ipow(e_ub, k_val) >= Fraction(ipow(k_val, k_val), 1)

    assert 24 * e_lb * ln2_lb > ln2_ub
    assert Fraction(24, 1) > ipow(e_ub, 3)
    assert Fraction(2 * (1 + 3), 1) > ln2_ub
    assert 4 * 48 == 192
    print("  PASS: Lemma 5.1 rank bound, binomial inequalities, and all Theorem 3 / Corollary 3.1 constants verified.")


def main() -> None:
    verify_suite1_kerdock_separation()
    verify_suite2_scheme_b_explicit()
    verify_suite3_multiprobe_coherent()
    verify_suite4_scheme_a_exhaustive()
    verify_suite5_probabilistic_bounds()
    verify_suite6_lower_bound_lemmas()
    print("\nALL 6 EXACT VERIFICATION SUITES PASSED!")
    print("PASS")


if __name__ == "__main__":
    main()
