"""Independent from-scratch exact verifier for kmr-0511272-qcwe-oracle.

Uses ONLY exact Python ints and exact algebraic rings:
  - Gaussian integers/rationals (re, im) in Z[i] / Q[i]
  - Eisenstein integers (a, b) representing a + b*omega (omega^2 + omega + 1 = 0)
ZERO floating point anywhere.
"""

from itertools import product
import random


# ---------------------------------------------------------------------------
# Exact Gaussian rationals / integers: tuple (re, im) of ints (scale-invariant)
# ---------------------------------------------------------------------------

def g_mul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def g_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def g_sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def g_neg(u):
    return (-u[0], -u[1])


def g_is_zero(u) -> bool:
    return u[0] == 0 and u[1] == 0


def g_prop_eq(vec1: list, vec2: list) -> bool:
    """True iff vec1 and vec2 are nonzero scalar multiples over Q[i] (cross-multiply)."""
    nz = [i for i, v in enumerate(vec1) if not g_is_zero(v)]
    if not nz:
        return all(g_is_zero(v) for v in vec2)
    i0 = nz[0]
    if g_is_zero(vec2[i0]):
        return False
    a0, b0 = vec1[i0], vec2[i0]
    for a, b in zip(vec1, vec2):
        # check a * b0 == b * a0
        if g_mul(a, b0) != g_mul(b, a0):
            return False
    return True


def is_matrix_rank1(rows: list, mul=g_mul, is_zero=g_is_zero) -> bool:
    """Check if matrix (list of equal-length rows) has rank <= 1 via 2x2 minors."""
    nrows = len(rows)
    ncols = len(rows[0])
    # Find a nonzero pivot (r0, c0)
    r0 = c0 = None
    for r in range(nrows):
        for c in range(ncols):
            if not is_zero(rows[r][c]):
                r0, c0 = r, c
                break
        if r0 is not None:
            break
    if r0 is None:
        return True
    piv = rows[r0][c0]
    for r in range(nrows):
        for c in range(ncols):
            if mul(rows[r][c], piv) != mul(rows[r0][c0], rows[r][c]):
                pass  # trivial
            if mul(rows[r][c], piv) != mul(rows[r][c0], rows[r0][c]):
                return False
    return True


def is_fully_separable(state: list, n_qubits: int, mul=g_mul, is_zero=g_is_zero) -> bool:
    """A pure state on n_qubits is completely separable iff every single-qubit
    cut {q} vs rest has rank 1."""
    size = 1 << n_qubits
    assert len(state) == size
    for q in range(n_qubits):
        bit = 1 << (n_qubits - 1 - q)
        row0 = []
        row1 = []
        for idx in range(size):
            if (idx & bit) == 0:
                row0.append(state[idx])
                row1.append(state[idx | bit])
        if not is_matrix_rank1([row0, row1], mul=mul, is_zero=is_zero):
            return False
    return True


def kron(vecs: list, mul=g_mul) -> list:
    res = vecs[0]
    for v in vecs[1:]:
        nxt = []
        for a in res:
            for b in v:
                nxt.append(mul(a, b))
        res = nxt
    return res


def apply_standard_oracle(state: list, f_table: dict, n: int, m: int) -> list:
    """O_f |x, y> = |x, y ^ f(x)>. Index = (x << m) | y."""
    out = [None] * len(state)
    mask_m = (1 << m) - 1
    for idx, amp in enumerate(state):
        x = idx >> m
        y = idx & mask_m
        ny = y ^ f_table[x]
        out[(x << m) | ny] = amp
    return out


def lemma1_predict(phi_qubits: list, tau_qubits: list, f_table: dict, n: int, m: int,
                   query_log: set = None):
    """Exact Lemma 1 test and post-query state reconstruction.
    Returns (is_sep_predicted, post_state_or_None)."""
    # Supports S, free coords I, base x^0
    A = []
    I = []
    x0 = 0
    for i in range(n):
        a0, a1 = phi_qubits[i]
        supp = []
        if not g_is_zero(a0):
            supp.append(0)
        if not g_is_zero(a1):
            supp.append(1)
        assert supp
        A.append(supp)
        if len(supp) == 2:
            I.append(i)
        else:
            if supp[0] == 1:
                x0 |= 1 << (n - 1 - i)
    S = []
    for choices in product(*A):
        x = 0
        for i, b in enumerate(choices):
            x = (x << 1) | b
        S.append(x)

    # Target partition Z, O, B in Hadamard basis: (g0, g1) = (t0 + t1, t0 - t1)
    Z, O, B = [], [], []
    for j in range(m):
        t0, t1 = tau_qubits[j]
        g0 = g_add(t0, t1)
        g1 = g_sub(t0, t1)
        if g_is_zero(g1):
            Z.append(j)
        elif g_is_zero(g0):
            O.append(j)
        else:
            B.append(j)

    def f_bit(x: int, j: int) -> int:
        return (f_table[x] >> (m - 1 - j)) & 1

    def g_fn(x: int) -> int:
        val = 0
        for j in O:
            val ^= f_bit(x, j)
        return val

    # Check (1) constancy of f_j on S for j in B
    for j in B:
        v0 = f_bit(x0, j)
        if any(f_bit(x, j) != v0 for x in S):
            return False, None

    # Check (2) affinity of g on S
    g0_val = g_fn(x0)
    slopes = {}
    for i in I:
        bit = 1 << (n - 1 - i)
        slopes[i] = g_fn(x0 ^ bit) ^ g0_val
    for x in S:
        pred = g0_val
        for i in I:
            if (x >> (n - 1 - i)) & 1:
                pred ^= slopes[i]
        if g_fn(x) != pred:
            return False, None

    # Simulate query count (|I|+1 if O nonempty, 1 if O empty & B nonempty, 0 otherwise)
    if query_log is not None:
        if O:
            query_log.add(x0)
            for i in I:
                query_log.add(x0 ^ (1 << (n - 1 - i)))
        elif B:
            query_log.add(x0)

    # Reconstruct exact post-query product state
    new_phi = []
    for i in range(n):
        a0, a1 = phi_qubits[i]
        if i in I and slopes[i] == 1:
            new_phi.append((a0, g_neg(a1)))
        else:
            new_phi.append((a0, a1))
    new_tau = []
    for j in range(m):
        t0, t1 = tau_qubits[j]
        if j in B and f_bit(x0, j) == 1:
            new_tau.append((t1, t0))
        else:
            new_tau.append((t0, t1))
    post = kron(new_phi + new_tau)
    if g0_val == 1:
        post = [g_neg(v) for v in post]
    return True, post


def test_standard_oracle_lemma1() -> None:
    zero = (0, 0)
    one = (1, 0)
    minus1 = (-1, 0)
    ii = (0, 1)
    # Single-qubit test states (unnormalized Z[i]; exact)
    states_x = [
        (one, zero),        # |0>
        (zero, one),        # |1>
        (one, one),         # |+>
        (one, minus1),      # |->
        ((3, 0), (0, 4)),   # 3|0> + 4i|1>
    ]
    states_y = [
        (one, one),         # |+> (Z)
        (one, minus1),      # |-> (O)
        (one, zero),        # |0> (B)
        (zero, one),        # |1> (B)
        (one, ii),          # |0> + i|1> (B)
        ((3, 0), (4, 0)),   # 3|0> + 4|1> (B)
    ]

    # n = 0, m = 1 (exhaustive)
    for f0 in (0, 1):
        for ty in states_y:
            st = list(ty)
            out = apply_standard_oracle(st, {0: f0}, 0, 1)
            sep_true = is_fully_separable(out, 1)
            qlog = set()
            sep_pred, pred = lemma1_predict([], [ty], {0: f0}, 0, 1, qlog)
            assert sep_true and sep_pred and len(qlog) <= 1
            assert g_prop_eq(out, pred)

    # n = 1, m = 1 (exhaustive)
    for bits in range(4):
        f_tab = {x: (bits >> x) & 1 for x in range(2)}
        for sx in states_x:
            for ty in states_y:
                st = kron([sx, ty])
                out = apply_standard_oracle(st, f_tab, 1, 1)
                sep_true = is_fully_separable(out, 2)
                qlog = set()
                sep_pred, pred = lemma1_predict([sx], [ty], f_tab, 1, 1, qlog)
                assert sep_true == sep_pred
                if sep_true:
                    assert len(qlog) <= 2
                    assert g_prop_eq(out, pred)

    # n = 2, m = 1 (exhaustive: 16 functions * 25 input pairs * 6 target states = 2400 cases)
    total = 0
    sep_cnt = 0
    for bits in range(16):
        f_tab = {x: (bits >> x) & 1 for x in range(4)}
        for sx0 in states_x:
            for sx1 in states_x:
                for ty in states_y:
                    total += 1
                    st = kron([sx0, sx1, ty])
                    out = apply_standard_oracle(st, f_tab, 2, 1)
                    sep_true = is_fully_separable(out, 3)
                    qlog = set()
                    sep_pred, pred = lemma1_predict([sx0, sx1], [ty], f_tab, 2, 1, qlog)
                    assert sep_true == sep_pred, f"Mismatch at bits={bits}"
                    if sep_true:
                        sep_cnt += 1
                        assert len(qlog) <= 3
                        assert g_prop_eq(out, pred)

    # n = 2, m = 2 and n = 3, m = 1 (random 600 cases)
    rng = random.Random(20261212)
    for n, m, ntrials in [(2, 2, 300), (3, 1, 300)]:
        for _ in range(ntrials):
            f_tab = {x: rng.randrange(1 << m) for x in range(1 << n)}
            phi = [rng.choice(states_x) for _ in range(n)]
            tau = [rng.choice(states_y) for _ in range(m)]
            # Also inject affine/constant cases so we exercise the True branch heavily
            if rng.randrange(2) == 0:
                mask_const = rng.randrange(1 << m)
                c0 = rng.randrange(1 << m)
                slopes = [rng.randrange(1 << m) for _ in range(n)]
                for x in range(1 << n):
                    val = c0
                    for i in range(n):
                        if (x >> (n - 1 - i)) & 1:
                            val ^= slopes[i]
                    f_tab[x] = (val & ~mask_const) | (c0 & mask_const)
            st = kron(phi + tau)
            out = apply_standard_oracle(st, f_tab, n, m)
            sep_true = is_fully_separable(out, n + m)
            qlog = set()
            sep_pred, pred = lemma1_predict(phi, tau, f_tab, n, m, qlog)
            assert sep_true == sep_pred
            if sep_true:
                assert len(qlog) <= n + 1
                assert g_prop_eq(out, pred)

    print(f"  [OK] Lemma 1 standard oracle: n=0,1,2(m=1) exhaustive ({total} cases, {sep_cnt} sep) + 600 cases for (2,2)/(3,1)")


# ---------------------------------------------------------------------------
# 2. Generalized phase oracle: Q[omega] (q=3) and non-root-of-unity (3+4i)/5
# ---------------------------------------------------------------------------

def e_mul(u, v):
    # (a + b*w)(c + d*w) = (ac - bd) + (ad + bc - bd)*w
    a, b = u
    c, d = v
    bd = b * d
    return (a * c - bd, a * d + b * c - bd)


def e_is_zero(u) -> bool:
    return u[0] == 0 and u[1] == 0


def test_phase_oracles() -> None:
    # q = 3: omega = (0, 1), powers: 1, omega, omega^2 = (-1, -1)
    w_pows = [(1, 0), (0, 1), (-1, -1)]
    plus = [(1, 0), (1, 0)]
    q0 = [(1, 0), (0, 0)]
    sep3 = 0
    for f_vals in product(range(3), repeat=4):
        # Full support |+>|+>
        st = kron([plus, plus], mul=e_mul)
        out = [e_mul(st[x], w_pows[f_vals[x]]) for x in range(4)]
        sep_true = is_fully_separable(out, 2, mul=e_mul, is_zero=e_is_zero)
        # Check affine mod 3: f(x0,x1) - f(0,0) = (f(1,0)-f(0,0))*x0 + (f(0,1)-f(0,0))*x1 mod 3
        a0 = (f_vals[2] - f_vals[0]) % 3
        a1 = (f_vals[1] - f_vals[0]) % 3
        sep_pred = all((f_vals[x] - f_vals[0]) % 3 == (a0 * ((x >> 1) & 1) + a1 * (x & 1)) % 3 for x in range(4))
        assert sep_true == sep_pred
        if sep_true:
            sep3 += 1
        # Also test partial support |0>|+> (only x=0,1 matter; always separable!)
        st_p = kron([q0, plus], mul=e_mul)
        out_p = [e_mul(st_p[x], w_pows[f_vals[x]]) for x in range(4)]
        assert is_fully_separable(out_p, 2, mul=e_mul, is_zero=e_is_zero)
    assert sep3 == 27  # 3 choices for (f(00), a0, a1)

    # Non-root-of-unity phase: u = 3 + 4i (scale-free using 5^v factor on unqueried!)
    # Represent phase factor of f(x) in {0..3} as (3+4i)^f(x) * 5^(3 - f(x)), which is
    # injective in Z[i] and stays in Z[i] with no division!
    p_base = (3, 4)
    p_pow = [(1, 0)]
    for _ in range(3):
        p_pow.append(g_mul(p_pow[-1], p_base))
    # Multiply by 5^(3-v)
    phase_tab = [(p_pow[v][0] * (5 ** (3 - v)), p_pow[v][1] * (5 ** (3 - v))) for v in range(4)]
    # Verify distinctness up to scalar? They all have norm 125, so check pairwise distinctness
    assert len(set(phase_tab)) == 4
    # Verify ratios u^k != 1 for 1 <= k <= 10
    cur = (1, 0)
    for k in range(1, 11):
        cur = g_mul(cur, p_base)
        assert cur != (5 ** k, 0)

    sep_nr = 0
    for f_vals in product(range(4), repeat=4):
        out = [phase_tab[f_vals[x]] for x in range(4)]  # input |+>|+>
        sep_true = is_fully_separable(out, 2, mul=g_mul, is_zero=g_is_zero)
        # Since phi is NOT a rational multiple of 2pi, e^{i phi (f(11)-f(00))} = e^{i phi (f(10)+f(01)-2f(00))}
        # iff f(11) - f(00) == (f(10)-f(00)) + (f(01)-f(00)) in Z!
        sep_pred = (f_vals[3] + f_vals[0] == f_vals[2] + f_vals[1])
        assert sep_true == sep_pred
        if sep_true:
            sep_nr += 1
    print(f"  [OK] Phase oracles: q=3 Q[omega] ({sep3}/81 affine mod 3), non-root (3+4i)/5 q=4 ({sep_nr}/256 additive in Z)")


# ---------------------------------------------------------------------------
# 3. Controlled-O_f on n=2, m=1
# ---------------------------------------------------------------------------

def test_controlled_oracle() -> None:
    # c-O_f |c, x0, x1, y> = |c, x0, x1, y ^ (c & f(x0, x1))>
    # Treat as standard oracle on n'=3 bits (c, x0, x1) with f~(c, x) = c * f(x)
    c_states = [((1, 0), (0, 0)), ((0, 0), (1, 0)), ((1, 0), (1, 0)), ((3, 0), (0, 4))]
    x_states = [((1, 0), (0, 0)), ((1, 0), (1, 0)), ((1, 0), (0, 1))]
    y_states = [((1, 0), (1, 0)), ((1, 0), (-1, 0)), ((1, 0), (0, 0)), ((3, 0), (4, 0))]
    checked = 0
    superpos_sep = 0
    for bits in range(16):
        ftilde = {}
        for c in (0, 1):
            for x in range(4):
                ftilde[(c << 2) | x] = ((bits >> x) & 1) if c == 1 else 0
        for sc in c_states:
            for sx0 in x_states:
                for sx1 in x_states:
                    for ty in y_states:
                        checked += 1
                        st = kron([sc, sx0, sx1, ty])
                        out = apply_standard_oracle(st, ftilde, 3, 1)
                        sep_true = is_fully_separable(out, 4)
                        qlog = set()
                        sep_pred, pred = lemma1_predict([sc, sx0, sx1], [ty], ftilde, 3, 1, qlog)
                        assert sep_true == sep_pred
                        if sep_true:
                            assert g_prop_eq(out, pred)
                            # Verify Extension 2 claim: if A_c = {0,1}, then f|_S is CONSTANT
                            # (and == 0 if ty in B), so at most 1 query f(x0) suffices!
                            if not g_is_zero(sc[0]) and not g_is_zero(sc[1]):
                                superpos_sep += 1
                                # Support on x:
                                supp0 = [0] if g_is_zero(sx0[1]) else ([1] if g_is_zero(sx0[0]) else [0, 1])
                                supp1 = [0] if g_is_zero(sx1[1]) else ([1] if g_is_zero(sx1[0]) else [0, 1])
                                S_x = [(a << 1) | b for a in supp0 for b in supp1]
                                is_Z = g_is_zero(g_sub(ty[0], ty[1]))
                                is_O = g_is_zero(g_add(ty[0], ty[1]))
                                if is_O:
                                    assert len({(bits >> x) & 1 for x in S_x}) == 1
                                elif not is_Z:  # in B
                                    assert all(((bits >> x) & 1) == 0 for x in S_x)
    print(f"  [OK] Controlled-O_f (n=2, m=1): {checked} cases, {superpos_sep} c-superposition separable (all constant on S)")


# ---------------------------------------------------------------------------
# 4. Block-k entanglement corollary + convexity bound
# ---------------------------------------------------------------------------

def test_block_k() -> None:
    # n = 3, k = 2, blocks B1 = {0,1} (size 2), B2 = {2} (size 1)
    # Full-support block state: (1, 1, 1, 1) ox (1, 1)
    def is_block_sep(out: list) -> bool:
        # Cut {0,1} vs {2}: 4 x 2 matrix must have rank 1
        rows = [[out[(b1 << 1) | b2] for b2 in (0, 1)] for b1 in range(4)]
        return is_matrix_rank1(rows)

    sep_cnt = 0
    for bits in range(256):
        f = [(bits >> x) & 1 for x in range(8)]
        out = [((-1) ** f[x], 0) for x in range(8)]
        sep_true = is_block_sep(out)
        # Criterion: f(b1, b2) ^ f(0, 0) == (f(b1, 0) ^ f(0, 0)) ^ (f(0, b2) ^ f(0, 0))
        sep_pred = all((f[(b1 << 1) | b2] ^ f[0]) == ((f[b1 << 1] ^ f[0]) ^ (f[b2] ^ f[0]))
                       for b1 in range(4) for b2 in range(2))
        assert sep_true == sep_pred
        if sep_true:
            sep_cnt += 1
    assert sep_cnt == 32  # 2^(1 + 3 + 1) = 32 functions determined by 5 queries!

    # Check convexity upper bound for all partitions of n <= 10 with parts <= k
    def check_partitions(n: int, k: int, rem: int, max_p: int, acc: int):
        if rem == 0:
            tight = 1 + (n // k) * ((1 << k) - 1) + ((1 << (n % k)) - 1)
            ceil_b = 1 + ((n + k - 1) // k) * ((1 << k) - 1)
            lin_b = 1 + n * (1 << (k - 1))
            assert acc <= tight <= ceil_b and acc <= lin_b
            return
        for p in range(1, min(max_p, rem) + 1):
            check_partitions(n, k, rem - p, p, acc + ((1 << p) - 1))

    for n in range(1, 10):
        for k in range(1, n + 1):
            check_partitions(n, k, n, k, 1)
    print(f"  [OK] Block-k corollary: n=3,k=2 exhaustive ({sep_cnt}/256 separable, 5 queries) + convexity n<=9")


# ---------------------------------------------------------------------------
# 5. Tightness: D(F_{DJ}^otimes) = n + 1
# ---------------------------------------------------------------------------

def test_dj_tensor_tightness() -> None:
    from itertools import combinations
    for n in (1, 2, 3):
        # For every set of n distinct points in {0,1}^n, check there exists a != 0, c in {0,1}
        # with a.x ^ c == 0 on all n points!
        pts_all = list(range(1 << n))
        for chosen in combinations(pts_all, n):
            found = False
            for a in range(1, 1 << n):
                vals = {bin(a & x).count('1') % 2 for x in chosen}
                if len(vals) == 1:
                    found = True
                    break
            assert found, f"Failed tightness at n={n}, chosen={chosen}"
        # Also verify n+1 points {0, e_0, ..., e_{n-1}} uniquely determine (a, c)
        probe = [0] + [1 << i for i in range(n)]
        sigs = set()
        for a in range(1 << n):
            for c in (0, 1):
                sig = tuple((bin(a & x).count('1') % 2) ^ c for x in probe)
                assert sig not in sigs
                sigs.add(sig)
        assert len(sigs) == 1 << (n + 1)
    print("  [OK] Tightness D(F_{DJ}^otimes) = n + 1 verified exhaustively for n=1,2,3")


def main() -> None:
    print("Independent exact verifier: kmr-0511272-qcwe-oracle")
    test_standard_oracle_lemma1()
    test_phase_oracles()
    test_controlled_oracle()
    test_block_k()
    test_dj_tensor_tightness()
    print("PASS")


if __name__ == "__main__":
    main()
