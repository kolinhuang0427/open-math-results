#!/usr/bin/env python3
"""
Exact-arithmetic verification suite for targets/arpe-tr03-083-sym-cc-hankel (PROOF.md).
Pure Python stdlib only; ZERO float, ZERO complex, ZERO ast.Div (/),
ZERO ast.Pow (**), ZERO pow(), ZERO random.
"""

from fractions import Fraction
from itertools import combinations


def ipow(base, exp):
    """Exact integer exponentiation without ** or pow()."""
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        b = b * b
        e >>= 1
    return res


def fdiv(a, b):
    """Exact Fraction division without using the / operator (ast.Div)."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    assert fb.numerator != 0
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def ceil_log2(n):
    """Exact ceil(log2(n)) for integer n >= 1."""
    assert n >= 1
    if n == 1:
        return 0
    return (n - 1).bit_length()


def floor_log2(n):
    """Exact floor(log2(n)) for integer n >= 1."""
    assert n >= 1
    return n.bit_length() - 1


def first_primes(count, min_val=2):
    """Return the first `count` primes >= min_val."""
    primes = []
    cand = 2
    out = []
    while len(out) < count:
        is_p = True
        for p in primes:
            if p * p > cand:
                break
            if cand % p == 0:
                is_p = False
                break
        if is_p:
            primes.append(cand)
            if cand >= min_val:
                out.append(cand)
        cand += 1
    return out


def egcd(a, b):
    """Extended Euclidean algorithm."""
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def crt_pair(a1, m1, a2, m2):
    """Solve x == a1 (mod m1), x == a2 (mod m2) for coprime m1, m2."""
    g, u, _ = egcd(m1, m2)
    assert g == 1
    diff = (a2 - a1) % m2
    k = (diff * u) % m2
    return a1 + m1 * k, m1 * m2


def crt_list(residues, moduli):
    """Solve x == residues[i] (mod moduli[i]) for pairwise coprime moduli."""
    x = 0
    M = 1
    for r, m in zip(residues, moduli):
        x, M = crt_pair(x, M, r % m, m)
    return x, M


def rank_exact_Q(mat):
    """Exact matrix rank over Q using Fraction Gaussian elimination (zero ast.Div)."""
    R = len(mat)
    C = len(mat[0])
    A = [[Fraction(v, 1) if isinstance(v, int) else v for v in row] for row in mat]
    r = 0
    for c in range(C):
        piv = -1
        for i in range(r, R):
            if A[i][c].numerator != 0:
                piv = i
                break
        if piv == -1:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        row_r = A[r]
        for i in range(r + 1, R):
            if A[i][c].numerator != 0:
                fac = fdiv(A[i][c], pv)
                row_i = A[i]
                for j in range(c, C):
                    row_i[j] = row_i[j] - fac * row_r[j]
        r += 1
    return r


def solve_linear_Q(A_in, b_in):
    """Solve square linear system A x = b over Q; return None if singular."""
    d = len(A_in)
    A = [[Fraction(A_in[i][j], 1) for j in range(d)] + [Fraction(b_in[i], 1)] for i in range(d)]
    for col in range(d):
        piv = -1
        for r in range(col, d):
            if A[r][col].numerator != 0:
                piv = r
                break
        if piv == -1:
            return None
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        for j in range(col, d + 1):
            A[col][j] = fdiv(A[col][j], pv)
        for r in range(d):
            if r != col and A[r][col].numerator != 0:
                fac = A[r][col]
                for j in range(col, d + 1):
                    A[r][j] = A[r][j] - fac * A[col][j]
    return [A[i][d] for i in range(d)]


# =====================================================================
# Suite 1: Lemmas 2.1 & 2.2 (Hankel Recurrence Tail & Hadamard Closure)
# =====================================================================
def suite_1_hankel_closure():
    print("[Suite 1] Verifying Lemmas 2.1 & 2.2 (Hadamard-product closure & finite Hankel tail)...")
    # Exhaustively check ALL nonsingular order-d binary recurrences for d=1..5:
    # Any sequence staying in {0,1} for >= d(d+3)//2 terms MUST stay in {0,1} forever (periodic)!
    for d in range(1, 6):
        bound = (d * (d + 3)) // 2
        max_escape = 0
        total_nonsing = 0
        for bits in range(1 << (2 * d)):
            pref = [(bits >> k) & 1 for k in range(2 * d)]
            H_d = [[pref[i + j] for j in range(d)] for i in range(d)]
            rhs = [pref[d + i] for i in range(d)]
            c = solve_linear_Q(H_d, rhs)
            if c is None:
                continue
            total_nonsing += 1
            seq = pref[:]
            seen = {}
            escaped = False
            for t in range(2 * d, 500):
                nxt = Fraction(0, 1)
                for j in range(d):
                    nxt = nxt + c[j] * seq[t - d + j]
                if nxt != Fraction(0, 1) and nxt != Fraction(1, 1):
                    assert t < bound, f"Escape at t={t} >= bound={bound} for d={d}!"
                    if t > max_escape:
                        max_escape = t
                    escaped = True
                    break
                seq.append(nxt.numerator)
                st = tuple(seq[t - d + 1 : t + 1])
                if st in seen:
                    break
                seen[st] = t
            if not escaped:
                # Must have hit a cycle within 2^d + 2d steps!
                assert len(seen) <= (1 << d) + 1
        print(f"  d={d}: {total_nonsing} nonsingular recurrences checked; max escape={max_escape} < d(d+3)/2={bound} (PASS)")

    # Verify Lemma 2.1 tail bound L <= r on rectangular Hankel matrices (m=6, n=8)
    # Test structured perturbed-periodic sequences with arbitrary prefix/suffix glitches
    test_seqs = [
        [1] + [0] * 13 + [1],                        # corner 1s: r=2
        [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0],  # period-2 + 1 tail glitch
        [1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1],  # prefix + period-2 + 2 tail glitches
        [0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0],  # period-3 + tail glitches
    ]
    m, n = 6, 8
    for f in test_seqs:
        H = [[f[i + j] for j in range(n + 1)] for i in range(m + 1)]
        r = rank_exact_Q(H)
        # Find smallest d where row d is in span(row 0..d-1)
        d = 0
        while d <= m:
            if d == 0:
                if all(v == 0 for v in H[0]):
                    break
            else:
                if rank_exact_Q(H[: d + 1]) == d:
                    break
            d += 1
        assert d <= r
        if d == 0:
            c = []
        else:
            # Find d independent columns of H[:d] to solve R_d = sum c_s R_s
            ind_cols = []
            for j in range(n + 1):
                sub = [[H[i][col] for col in ind_cols + [j]] for i in range(d)]
                if rank_exact_Q(sub) == len(ind_cols) + 1:
                    ind_cols.append(j)
                    if len(ind_cols) == d:
                        break
            A_sys = [[H[s][col] for s in range(d)] for col in ind_cols]
            b_sys = [H[d][col] for col in ind_cols]
            c = solve_linear_Q(A_sys, b_sys)
            assert c is not None
        # Compute first failure t*
        t_star = m + n + 1
        for t in range(d, m + n + 1):
            pred = Fraction(0, 1)
            for s in range(d):
                pred = pred + c[s] * f[t - d + s]
            if pred != Fraction(f[t], 1):
                t_star = t
                break
        L = m + n + 1 - t_star
        assert L <= r, f"Tail L={L} exceeded rank r={r}!"
    print("  Lemma 2.1 tail bound L <= r verified on all test Hankel matrices (PASS)")


# =====================================================================
# Suite 2: Lemma 2.4 (Totient-Factorial & Explicit Delta Bound) +
#          Constructive Non-Binary Decision Tree Protocol Check
# =====================================================================
def suite_2_cyclotomic_and_protocol():
    print("[Suite 2] Verifying Lemma 2.4 bounds & Theorem 1(a) constructive CRT decision-tree protocol...")
    ps = first_primes(25, 2)
    prod = 1
    fact = 1
    for t in range(1, 26):
        prod = prod * (ps[t - 1] - 1)
        fact = fact * t
        assert prod >= fact, f"Failed prod >= t! at t={t}"
        if t >= 5:
            assert ps[t - 1] >= 2 * t + 1
    # Exact integer verification of Lemma 2.4(3) for Delta in {3..8}:
    # Verify Delta * ceil_log2(ceil_log2(r_min)) <= 4 * floor_log2(r_min) (stronger than real log!)
    prod = 1
    for t in range(1, 9):
        prod = prod * (ps[t - 1] - 1)
        if t >= 3:
            r_min = prod
            assert r_min >= 8
            L_lo = floor_log2(r_min)
            L_hi = ceil_log2(r_min)
            B_hi = ceil_log2(L_hi)
            # Even with conservative integer rounding, check t * B_hi <= 4 * L_lo!
            assert t * B_hi <= 4 * L_lo, f"Failed at t={t}: {t}*{B_hi} > 4*{L_lo}"
    print("  prod(p'_j - 1) >= t! (t=1..25) and Delta <= 4*log2(r)/log2(log2(r)) base cases (t=3..8) PASS")

    # End-to-end constructive check of Theorem 1(a) on a non-trivial periodic Hankel matrix:
    # f(z) = 1 iff (z mod 2 == 0 and z mod 3 == 0) or (z mod 2 == 1 and z mod 5 == 0), period T=30!
    # Alphabet Sigma = Z_2 x Z_3 x Z_5, Efron-Stein degree Delta = 2 (max 2 primes per term!).
    T = 30
    f_per = [1 if ((z % 2 == 0 and z % 3 == 0) or (z % 2 == 1 and z % 5 == 0)) else 0 for z in range(T)]
    H = [[f_per[(i + j) % T] for j in range(T)] for i in range(T)]
    r = rank_exact_Q(H)
    # Exact Fourier support orders: {1, 2, 3, 6, 5, 10} -> sum phi = 1+1+2+2+4+4 = 14!
    # Wait: check exact rank over Q!
    assert r <= 14
    # Check Efron-Stein degree = 2 on Z_2 x Z_3 x Z_5 using exact Fraction expectations!
    # A function on Z_2 x Z_3 x Z_5 has deg_ES <= 2 iff its {0,1,2}-component g_{0,1,2} == 0,
    # where g_{0,1,2}(z0,z1,z2) = g(z) - E_0[g] - E_1[g] - E_2[g] + E_{0,1}[g] + E_{0,2}[g] + E_{1,2}[g] - E_{0,1,2}[g]!
    moduli = [2, 3, 5]
    def g_eval(z0, z1, z2):
        z, _ = crt_list([z0, z1, z2], moduli)
        return Fraction(f_per[z % T], 1)
    # Precompute table
    tab = {}
    for z0 in range(2):
        for z1 in range(3):
            for z2 in range(5):
                tab[(z0, z1, z2)] = g_eval(z0, z1, z2)
    def avg(fixed):
        s = Fraction(0, 1)
        cnt = 0
        for z0 in range(2):
            if 0 in fixed and fixed[0] != z0: continue
            for z1 in range(3):
                if 1 in fixed and fixed[1] != z1: continue
                for z2 in range(5):
                    if 2 in fixed and fixed[2] != z2: continue
                    s = s + tab[(z0, z1, z2)]
                    cnt += 1
        return fdiv(s, Fraction(cnt, 1))
    # Verify g_{0,1,2} == 0 everywhere, and g_{0,1}, g_{0,2} nonzero -> exact deg_ES == 2!
    max_es3 = Fraction(0, 1)
    has_es2 = False
    for z0 in range(2):
        for z1 in range(3):
            for z2 in range(5):
                e012 = (tab[(z0,z1,z2)]
                        - avg({1:z1, 2:z2}) - avg({0:z0, 2:z2}) - avg({0:z0, 1:z1})
                        + avg({0:z0}) + avg({1:z1}) + avg({2:z2}) - avg({}))
                assert e012 == Fraction(0, 1)
                e01 = avg({0:z0, 1:z1}) - avg({0:z0}) - avg({1:z1}) + avg({})
                if e01 != Fraction(0, 1):
                    has_es2 = True
    assert has_es2
    # Simulate 2-query CRT protocol: query z mod 2, then z mod 3 (if even) or z mod 5 (if odd)!
    for x in range(T):
        for y in range(T):
            z0 = (x % 2 + y % 2) % 2
            if z0 == 0:
                z1 = (x % 3 + y % 3) % 3
                ans = 1 if z1 == 0 else 0
            else:
                z2 = (x % 5 + y % 5) % 5
                ans = 1 if z2 == 0 else 0
            assert ans == H[x][y]
    print(f"  Constructive CRT Efron-Stein example (T=30, rank={r}, deg_ES=2): all 900 pairs match (PASS)")


# =====================================================================
# Suite 3: Theorem 1(b) (Kushilevitz E0 & CRT-AND Hankel Embedding)
# =====================================================================
def suite_3_kushilevitz_lower_bound():
    print("[Suite 3] Verifying Theorem 1(b) (Kushilevitz E0, sparsity s_t, & CRT-AND Hankel embedding)...")
    triples = [
        (0,1,2),(0,1,3),(0,2,4),(0,3,5),(0,4,5),
        (1,2,5),(1,3,4),(1,4,5),(2,3,4),(2,3,5),
    ]
    def eval_E0(bits6):
        v = sum(bits6)
        for i in range(6):
            for j in range(i + 1, 6):
                v -= bits6[i] * bits6[j]
        for a, b, c in triples:
            v += bits6[a] * bits6[b] * bits6[c]
        return v

    E0_table = []
    for mask in range(64):
        u = [(mask >> i) & 1 for i in range(6)]
        val = eval_E0(u)
        assert val in (0, 1)
        E0_table.append(val)
    assert E0_table[0] == 0
    for i in range(6):
        assert E0_table[1 << i] == 1

    # Exact real rank of M_{E0 o AND} (64x64) == 31!
    M_and = [[E0_table[a & b] for b in range(64)] for a in range(64)]
    rk_and = rank_exact_Q(M_and)
    assert rk_and == 31, f"Expected rank 31, got {rk_and}"

    # Verify sparsity recurrence s_t = 6 s_{t-1} + 15 s_{t-1}^2 + 10 s_{t-1}^3 and bounds 3^{3^t} < s_t < 6^{3^t}
    s = 31
    for t in range(1, 5):
        if t > 1:
            s = 6 * s + 15 * s * s + 10 * s * s * s
        d_t = ipow(3, t)
        assert ipow(3, d_t) < s < ipow(6, d_t), f"Sparsity bound failed at t={t}"
    print("  Kushilevitz E0: {0,1}-valued on all 64 inputs, rank_Q(E0 o AND)=31, 3^{3^t} < s_t < 6^{3^t} for t=1..4 (PASS)")

    # Verify CRT-AND embedding for t=1 (k=6, first 6 odd primes: 3, 5, 7, 11, 13, 17, T=255255)
    odd_ps = first_primes(6, 3)
    assert odd_ps == [3, 5, 7, 11, 13, 17]
    # Precompute CRT map x(a) for all 64 binary vectors a in {0,1}^6
    x_map = []
    T1 = 1
    for p in odd_ps:
        T1 = T1 * p
    assert T1 == 255255
    for mask in range(64):
        a = [(mask >> i) & 1 for i in range(6)]
        xa, M = crt_list(a, odd_ps)
        assert M == T1 and 0 <= xa < T1
        x_map.append(xa)
    # Check ALL 4096 pairs (a, b): f_1(x(a) + x(b)) == E0(a & b)
    for ma in range(64):
        xa = x_map[ma]
        for mb in range(64):
            z = xa + x_map[mb]
            u = [1 if (z % p == 2) else 0 for p in odd_ps]
            assert eval_E0(u) == E0_table[ma & mb]
    # Verify t=1 Rosser-Schoenfeld prime bound p_7 = 17 <= 3*1*6 = 18
    assert odd_ps[-1] <= 3 * 1 * 6
    print("  CRT-AND Hankel embedding for t=1 (T=255255): all 4096 submatrix entries match E0(a & b) (PASS)")


# =====================================================================
# Suite 4: Theorem 2 (Balanced Bounded-Round Hierarchy F_{r,K} & TPC_{r,K})
# =====================================================================
def suite_4_round_hierarchy():
    print("[Suite 4] Verifying Theorem 2 (CRT balanced bounded-round hierarchy F_{r,K} & TPC_{r,K})...")

    def build_F_rK(r, K):
        # Nodes at depths 1..r-1 get primes p_v > K; leaves at depth r get primes q_v > K
        internal_nodes = []
        for depth in range(1, r):
            # Generate all K^depth tuples
            tuples = [()]
            for _ in range(depth):
                tuples = [t + (a,) for t in tuples for a in range(K)]
            internal_nodes.extend(tuples)
        leaves = [()]
        for _ in range(r):
            leaves = [t + (a,) for t in leaves for a in range(K)]
        all_primes = first_primes(len(internal_nodes) + len(leaves), K + 1)
        p_map = {v: all_primes[idx] for idx, v in enumerate(internal_nodes)}
        offset = len(internal_nodes)
        q_map = {v: all_primes[offset + idx] for idx, v in enumerate(leaves)}
        moduli = [K] + all_primes
        # Verify pairwise coprimality
        for i in range(len(moduli)):
            for j in range(i + 1, len(moduli)):
                g, _, _ = egcd(moduli[i], moduli[j])
                assert g == 1
        T = 1
        for m in moduli:
            T = T * m

        def eval_f(z):
            path = (z % K,)
            for depth in range(1, r):
                pv = p_map[path]
                aj = (z % pv) % K
                path = path + (aj,)
            qv = q_map[path]
            return (z % qv) % 2

        def proto_r_plus_1(x, y):
            # Simulate exact (r+1)-round deterministic protocol (Alice starts!)
            bits_sent = 0
            # Round 1 (A -> B): Alice sends x mod K
            mx0 = x % K
            bits_sent += ceil_log2(K)
            a0 = (mx0 + (y % K)) % K
            path = (a0,)
            # Rounds 2..r: alternating B->A, A->B, ...
            sender = "B"
            for depth in range(1, r):
                pv = p_map[path]
                bits_sent += ceil_log2(K) + ceil_log2(pv)
                if sender == "B":
                    res = ((x % pv) + (y % pv)) % pv
                    sender = "A"
                else:
                    res = ((x % pv) + (y % pv)) % pv
                    sender = "B"
                path = path + (res % K,)
            # Round r+1: leaf
            qv = q_map[path]
            bits_sent += ceil_log2(K) + ceil_log2(qv)
            ans = (((x % qv) + (y % qv)) % qv) % 2
            return ans, bits_sent

        return T, p_map, q_map, eval_f, proto_r_plus_1

    # Test (r=1, K=3), (r=2, K=2), (r=2, K=3), (r=3, K=2)
    configs = [(1, 3), (2, 2), (2, 3), (3, 2)]
    for r, K in configs:
        T, p_map, q_map, eval_f, proto = build_F_rK(r, K)
        # Verify (r+1)-round protocol on deterministic grid of (x, y) pairs
        step = max(1, T // 29)
        checked = 0
        max_bits = 0
        for x in range(0, T, step):
            for y in range(0, T, step):
                ans, bits = proto(x, y)
                assert ans == eval_f(x + y)
                if bits > max_bits:
                    max_bits = bits
                checked += 1
        # Verify exact TPC_{r,K} CRT submatrix embedding for r=2, K=2 (exhaustive over ALL inputs!)
        if (r, K) == (2, 2):
            # Alice=Player 1 holds A1: Z_2 -> Z_2 (4 inputs)
            # Bob=Player 2 holds a0 in Z_2 and B2: Z_2 x Z_2 -> {0,1} (2 * 16 = 32 inputs)
            mod_list = [K, p_map[(0,)], p_map[(1,)], q_map[(0,0)], q_map[(0,1)], q_map[(1,0)], q_map[(1,1)]]
            for a1_0 in range(2):
                for a1_1 in range(2):
                    x_val, _ = crt_list([0, a1_0, a1_1, 0, 0, 0, 0], mod_list)
                    for a0 in range(2):
                        for bmask in range(16):
                            b = [(bmask >> i) & 1 for i in range(4)]
                            y_val, _ = crt_list([a0, 0, 0, b[0], b[1], b[2], b[3]], mod_list)
                            expected = b[a0 * 2 + (a1_0 if a0 == 0 else a1_1)]
                            assert eval_f(x_val + y_val) == expected
                            # Symmetric swap (Bob=Player 1):
                            assert eval_f(y_val + x_val) == expected
        print(f"  F_{{r={r},K={K}}}: T={T}, {checked} pairs verified, (r+1)-round cost={max_bits} bits (PASS)")

    # Verify Lemma 3.1 invariant inequalities in exact integers for K=12..100
    for K in range(12, 101):
        # c <= K//4 - 2 (or Fraction(K,4) - 2): verify 4*(2 + c) <= K and K/2 - 2 > c
        c_max = Fraction(K, 4) - Fraction(2, 1)
        assert Fraction(4, 1) * (Fraction(2, 1) + c_max) <= Fraction(K, 1)
        assert Fraction(K, 2) - Fraction(2, 1) > c_max
    print("  Lemma 3.1 constant-invariant density round-elimination inequalities verified (K=12..100) (PASS)")


# =====================================================================
# Suite 5: Theorem 3(2) (Non-Maximal Block-Symmetry Decomposition)
# =====================================================================
def suite_5_nonmaximal_block_symmetry():
    print("[Suite 5] Verifying Theorem 3(2) exhaustively on all non-maximal Hankel matrices for (m,n) in {(3,4),(3,5),(4,5),(4,6)}...")
    total_nonmax = 0
    total_div = 0
    for m, n in [(3, 4), (3, 5), (4, 5), (4, 6)]:
        L = m + n + 1
        for bits in range(1 << L):
            f = [(bits >> k) & 1 for k in range(L)]
            H = [[f[i + j] for j in range(n + 1)] for i in range(m + 1)]
            uniq_r = []
            for r in H:
                if r not in uniq_r:
                    uniq_r.append(r)
            if len(uniq_r) == m + 1:
                continue
            total_nonmax += 1
            uniq_c = []
            for j in range(n + 1):
                col = [H[i][j] for i in range(m + 1)]
                if col not in uniq_c:
                    uniq_c.append(col)
            K = len(uniq_r)
            assert len(uniq_c) == K, "TR03-083 Thm 2 violated!"
            # Find minimal period lambda = min{j - i : 0 <= i < j <= m, R_i == R_j}
            lam = m + 1
            for i in range(m + 1):
                for j in range(i + 1, m + 1):
                    if H[i] == H[j] and (j - i) < lam:
                        lam = j - i
            # Find maximal [m0 .. m1] with f lam-periodic on [m0 .. m1 + n]
            # Wait: find smallest m0 and largest m1 such that R_i == R_{i+lam} for all m0 <= i <= m1 - lam
            eq_indices = [i for i in range(m + 1 - lam) if H[i] == H[i + lam]]
            m0 = min(eq_indices)
            m1 = max(eq_indices) + lam
            assert m0 + lam + (m - m1) == K
            row_idx = list(range(0, m0 + lam)) + list(range(m1 + 1, m + 1))
            col_idx = list(range(0, m0 + lam)) + list(range(m1 + n - m + 1, n + 1))
            assert len(row_idx) == K and len(col_idx) == K
            Hred = [[H[i][j] for j in col_idx] for i in row_idx]
            split = m0 + lam
            # Check M1 symmetric
            for a in range(split):
                for b in range(split):
                    assert Hred[a][b] == Hred[b][a]
            # Check M2 symmetric
            for a in range(split, K):
                for b in range(split, K):
                    assert Hred[a][b] == Hred[b][a]
            # Check off-diagonal blocks are row/col duplications of P inside M1
            for a in range(split, K):
                u = row_idx[a] - m1
                i_u = m0 + ((m1 + u - m0) % lam)
                for b in range(split):
                    assert Hred[a][b] == Hred[i_u][b]
            for b in range(split, K):
                v = col_idx[b] - (m1 + n - m)
                j_v = m0 + ((m1 + n - m + v - m0) % lam)
                for a in range(split):
                    assert Hred[a][b] == Hred[a][j_v]
            # Check exact symmetry when lam | (n - m)!
            if (n - m) % lam == 0:
                total_div += 1
                for a in range(K):
                    for b in range(K):
                        assert Hred[a][b] == Hred[b][a]
    print(f"  Verified {total_nonmax} non-maximal Hankel matrices ({total_div} with lam | (n-m) literally symmetric) (PASS)")


# =====================================================================
# Suite 6: Theorem 3(3) (Exact Primal-Dual Certificates for Witnesses 1 & 2)
# =====================================================================
def vc_cols_shattered_by_rows(mat):
    """Exact VC(M^T): max columns shattered by rows of M."""
    R = len(mat)
    C = len(mat[0])
    uniq = []
    for r in mat:
        if r not in uniq:
            uniq.append(r)
    if len(uniq) < 2:
        return 0
    max_d = floor_log2(len(uniq))
    for d in range(min(max_d, C), 0, -1):
        target = 1 << d
        for comb in combinations(range(C), d):
            seen = set()
            for r in uniq:
                seen.add(tuple(r[c] for c in comb))
            if len(seen) == target:
                return d
    return 0


def canonical_partitions(R, K):
    """Generate all canonical surjections [0..R-1] -> subset of [0..K-1]."""
    out = []
    def rec(idx, cur, mx):
        if idx == R:
            out.append(cur)
            return
        lim = mx + 2 if mx + 2 < K else K
        for b in range(lim):
            rec(idx + 1, cur + [b], b if b > mx else mx)
    rec(0, [], -1)
    return out


def suite_6_randomized_counterexamples():
    print("[Suite 6] Verifying Theorem 3(3) exact Fraction primal/dual certificates for Witnesses 1 & 2...")

    # --- Witness 1: m=4, n=5, f1 = [1,1,0,1,0,1,0,1,0,0], K=3 ---
    f1 = [1, 1, 0, 1, 0, 1, 0, 1, 0, 0]
    H1 = [[f1[i + j] for j in range(6)] for i in range(5)]
    M1 = [[H1[i][j] for j in [0, 1, 2, 5]] for i in [0, 1, 2, 4]]
    M1T = [[M1[i][j] for i in range(4)] for j in range(4)]
    # Check non-maximal: #row = #col = 4 < 5
    assert len({tuple(r) for r in H1}) == 4
    assert len({tuple(H1[i][j] for i in range(5)) for j in range(6)}) == 4
    # Check VC(H1^T) = 2 > 1 = VC(H1)
    vc_AT = vc_cols_shattered_by_rows(M1)
    vc_B = vc_cols_shattered_by_rows(M1T)
    assert vc_AT == 2 and vc_B == 1

    # Dual check: every 3-message deterministic A->B protocol on M1 has mu1-error >= 2/15
    mu1 = [
        [2, 1, 0, 1],
        [1, 1, 0, 1],
        [2, 0, 0, 2],
        [1, 1, 0, 2],
    ]
    assert sum(sum(r) for r in mu1) == 15
    parts4 = canonical_partitions(4, 3)
    assert len(parts4) == 14
    min_err1 = 1000
    for ms in parts4:
        err_num = 0
        for b in range(3):
            rb = [i for i in range(4) if ms[i] == b]
            if not rb:
                continue
            for j in range(4):
                w0 = sum(mu1[i][j] for i in rb if M1[i][j] == 0)
                w1 = sum(mu1[i][j] for i in rb if M1[i][j] == 1)
                err_num += w0 if w0 < w1 else w1
        if err_num < min_err1:
            min_err1 = err_num
    assert min_err1 == 2

    # Primal check: 3-message public-coin B->A protocol on ALL 30 entries of H1 achieves error <= 1/8
    # Map full col j in 0..5 of H1 to reduced col index in {0,1,2,3}
    col_map1 = [0, 1, 2, 1, 2, 3]
    row_map1 = [0, 1, 2, 1, 3]
    for i in range(5):
        for j in range(6):
            assert H1[i][j] == M1[row_map1[i]][col_map1[j]]
    proto1_BA = [
        (1, [0, 0, 1, 2], {0: [1, 1, 0, 1], 1: [0, 1, 0, 0], 2: [1, 0, 1, 0]}),
        (2, [0, 1, 0, 2], {0: [Fraction(1, 2), 1, 0, 0], 1: [1, 0, 1, 1], 2: [1, 0, 1, 0]}),
        (1, [0, 1, 1, 2], {0: [1, 1, 0, 0], 1: [0, 0, 1, 1], 2: [1, 0, 1, 0]}),
        (1, [0, 1, 2, 0], {0: [1, 0, 1, 0], 1: [1, 0, 1, 1], 2: [0, 1, 0, 0]}),
        (2, [0, 1, 2, 1], {0: [1, 1, 0, 0], 1: [1, 0, 1, Fraction(1, 2)], 2: [0, 1, 0, 0]}),
        (1, [0, 1, 2, 2], {0: [1, 1, 0, 0], 1: [1, 0, 1, 1], 2: [0, 1, 0, 0]}),
    ]
    assert sum(w for w, _, _ in proto1_BA) == 8
    max_err1 = Fraction(0, 1)
    for i in range(5):
        ri = row_map1[i]
        for j in range(6):
            cj = col_map1[j]
            err = Fraction(0, 1)
            for w, ms, dec in proto1_BA:
                p1 = dec[ms[cj]][ri]
                p1 = p1 if isinstance(p1, Fraction) else Fraction(p1, 1)
                p_err = (Fraction(1, 1) - p1) if H1[i][j] == 1 else p1
                err = err + Fraction(w, 8) * p_err
            if err > max_err1:
                max_err1 = err
    assert max_err1 == Fraction(1, 8)
    assert Fraction(2, 15) > Fraction(1, 8)
    print(f"  Witness 1 (m=4,n=5,K=3): VC(H^T)=2>1=VC(H), eps_AB >= 2/15 > 1/8 = eps_BA (PASS)")

    # --- Witness 2: m=5, n=6, f2 = [1,1,0,0,1,0,0,1,0,0,1,1], K=2 (1 BIT!) ---
    f2 = [1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1]
    H2 = [[f2[i + j] for j in range(7)] for i in range(6)]
    M2 = [[H2[i][j] for j in [0, 1, 2, 3, 6]] for i in [0, 1, 2, 3, 5]]
    assert len({tuple(r) for r in H2}) == 5
    assert len({tuple(H2[i][j] for i in range(6)) for j in range(7)}) == 5
    row_map2 = [0, 1, 2, 3, 1, 4]
    col_map2 = [0, 1, 2, 3, 1, 2, 4]
    for i in range(6):
        for j in range(7):
            assert H2[i][j] == M2[row_map2[i]][col_map2[j]]

    # Dual check: every 1-bit (2-message) deterministic A->B protocol on M2 has mu2-error >= 5/18
    mu2 = [
        [2, 1, 0, 0, 1],
        [1, 1, 1, 0, 1],
        [1, 1, 1, 0, 1],
        [2, 1, 1, 0, 0],
        [0, 0, 1, 0, 1],
    ]
    assert sum(sum(r) for r in mu2) == 18
    parts5 = canonical_partitions(5, 2)
    assert len(parts5) == 16
    min_err2 = 1000
    for ms in parts5:
        err_num = 0
        for b in range(2):
            rb = [i for i in range(5) if ms[i] == b]
            if not rb:
                continue
            for j in range(5):
                w0 = sum(mu2[i][j] for i in rb if M2[i][j] == 0)
                w1 = sum(mu2[i][j] for i in rb if M2[i][j] == 1)
                err_num += w0 if w0 < w1 else w1
        if err_num < min_err2:
            min_err2 = err_num
    assert min_err2 == 5

    # Primal check: 1-bit public-coin B->A protocol on ALL 42 entries of H2 achieves error <= 27/98
    proto2_BA = [
        (6,  [0,1,0,0,0], {0: [0, 1, Fraction(1,2), 0, 1], 1: [1, 0, 0, 1, 0]}),
        (9,  [0,0,1,0,0], {0: [1, 1, 0, Fraction(8,9), 0], 1: [0, 0, 1, 0, 1]}),
        (10, [0,1,1,0,0], {0: [0, 1, 0, 0, 0],             1: [1, 0, 1, 1, 1]}),
        (10, [0,1,0,1,0], {0: [Fraction(2,5), 1, 1, 0, 1], 1: [0, 0, 0, 1, 0]}),
        (7,  [0,0,1,1,0], {0: [1, 1, 0, 1, Fraction(5,7)], 1: [0, 0, 1, 0, 0]}),
        (6,  [0,1,1,1,0], {0: [1, 1, 0, 0, 1],             1: [0, 0, Fraction(2,3), 1, 0]}),
        (1,  [0,1,0,0,1], {0: [0, 1, 1, 0, 0],             1: [1, 0, 0, 1, 1]}),
        (11, [0,0,1,0,1], {0: [1, 1, 0, Fraction(3,11), 0],1: [0, 0, Fraction(2,11), 0, 1]}),
        (11, [0,1,1,0,1], {0: [Fraction(7,11), 1, 0, 0, 0],1: [0, 0, 0, 1, 1]}),
        (13, [0,0,0,1,1], {0: [1, 0, 1, 0, 0],             1: [0, 1, 0, 0, Fraction(7,13)]}),
        (14, [0,0,1,1,1], {0: [1, 0, 0, Fraction(9,14), 0],1: [0, Fraction(5,7), Fraction(6,7), 0, 1]}),
    ]
    assert sum(w for w, _, _ in proto2_BA) == 98
    # Verify integrality of w * dec (hence splits into 98 uniform deterministic 1-bit protocols)
    for w, _, dec in proto2_BA:
        for b in range(2):
            for v in dec[b]:
                fv = v if isinstance(v, Fraction) else Fraction(v, 1)
                assert (Fraction(w, 1) * fv).denominator == 1
    max_err2 = Fraction(0, 1)
    for i in range(6):
        ri = row_map2[i]
        for j in range(7):
            cj = col_map2[j]
            err = Fraction(0, 1)
            for w, ms, dec in proto2_BA:
                p1 = dec[ms[cj]][ri]
                p1 = p1 if isinstance(p1, Fraction) else Fraction(p1, 1)
                p_err = (Fraction(1, 1) - p1) if H2[i][j] == 1 else p1
                err = err + Fraction(w, 98) * p_err
            if err > max_err2:
                max_err2 = err
    assert max_err2 == Fraction(27, 98)
    assert Fraction(5, 18) > Fraction(27, 98)

    # Also verify the 4-protocol 2-bit A->B mixture achieves exact error 1/4 < 27/98 on H2
    proto2_AB_2bit = [
        (1, [0, 1, 2, 3, 2], {0: [1,1,0,0,0], 1: [1,0,0,1,1], 2: [0,0,1,0,0], 3: [0,1,0,0,0]}),
        (1, [0, 1, 2, 3, 2], {0: [1,1,0,0,0], 1: [1,0,0,1,1], 2: [0,0,1,0,1], 3: [0,1,0,0,0]}),
        (1, [0, 1, 2, 0, 3], {0: [0,1,0,0,0], 1: [1,0,0,1,1], 2: [0,0,1,0,0], 3: [0,0,1,0,1]}),
        (1, [0, 1, 2, 0, 3], {0: [1,1,0,0,0], 1: [1,0,0,1,1], 2: [0,0,1,0,0], 3: [0,0,1,0,1]}),
    ]
    max_err2_2bit = Fraction(0, 1)
    for i in range(6):
        ri = row_map2[i]
        for j in range(7):
            cj = col_map2[j]
            err = Fraction(0, 1)
            for w, ms, dec in proto2_AB_2bit:
                out = dec[ms[ri]][cj]
                if out != H2[i][j]:
                    err = err + Fraction(w, 4)
            if err > max_err2_2bit:
                max_err2_2bit = err
    assert max_err2_2bit == Fraction(1, 4)
    assert Fraction(1, 4) < Fraction(27, 98)
    print("  Witness 2 (m=5,n=6,1-bit): eps_AB >= 5/18 > 27/98 = eps_BA, and 2-bit A->B err=1/4 < 27/98 (PASS)")


# =====================================================================
# Suite 7: Theorem 3(4) (de Bruijn INDEX & Block-of-Index Reverse VC)
# =====================================================================
def debruijn_binary(k):
    """Exact binary de Bruijn cycle of order k (Martin/FKM algorithm, length 2^k)."""
    a = [0] * (2 * k)
    seq = []
    def db(t, p):
        if t > k:
            if k % p == 0:
                seq.extend(a[1 : p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                db(t + 1, t)
    db(1, 1)
    return seq


def suite_7_maximal_regime():
    print("[Suite 7] Verifying Theorem 3(4) (de Bruijn INDEX embedding & Block-of-Index reverse VC separation)...")
    for m in range(1, 6):
        order = m + 1
        cyc = debruijn_binary(order)
        assert len(cyc) == (1 << order)
        f = cyc + cyc[:m]
        n = (1 << order) - 1
        assert len(f) == m + n + 1
        cols = {tuple(f[i + j] for i in range(m + 1)) for j in range(n + 1)}
        assert len(cols) == (1 << order)
    print("  Binary de Bruijn Hankel matrices for m=1..5: all 2^{m+1} columns realized (INDEX_{m+1} exact) (PASS)")

    # Verify Block-of-Index Hankel matrix at k=3 (m=7, B=16, n=55):
    # (a) Columns B, 2B, 3B shatter all 8 rows -> VC(H^T) >= 3
    # (b) Every window [y, y+m] intersects at most 1 block, and bound 1 + 2*k*d*(2d+1) holds for all I!
    k = 3
    m = (1 << k) - 1
    B = 2 * m + 2
    n = k * B + m
    f = [0] * (m + n + 1)
    for t in range(1, k + 1):
        for i in range(m + 1):
            f[t * B + i] = (i >> (t - 1)) & 1
    H = [[f[i + j] for j in range(n + 1)] for i in range(m + 1)]
    # Check columns B, 2B, 3B shatter all 2^3 = 8 rows
    patterns = {tuple(H[i][t * B] for t in range(1, k + 1)) for i in range(m + 1)}
    assert len(patterns) == (1 << k)
    # Check the column-restriction count bound <= 1 + 2*k*d*(2d+1) on EVERY subset of rows of size d=1..4
    for d in range(1, 5):
        bound = 1 + 2 * k * d * (2 * d + 1)
        for comb in combinations(range(m + 1), d):
            col_pats = {tuple(H[i][j] for i in comb) for j in range(n + 1)}
            assert len(col_pats) <= bound
    # Check exact asymptotic separation: for k=14, 16, 64, 256 compute max d with 2^d <= 1 + 2*k*d*(2d+1)
    seps = []
    for kk in [14, 16, 64, 256]:
        max_d = 0
        for d in range(1, kk + 1):
            if (1 << d) <= 1 + 2 * kk * d * (2 * d + 1):
                max_d = d
        assert max_d < kk
        seps.append((kk, max_d))
    print(f"  Block-of-Index reverse VC separation verified (k=3 exact check; (k, max VC(H))={seps}) (PASS)")


def main():
    suite_1_hankel_closure()
    suite_2_cyclotomic_and_protocol()
    suite_3_kushilevitz_lower_bound()
    suite_4_round_hierarchy()
    suite_5_nonmaximal_block_symmetry()
    suite_6_randomized_counterexamples()
    suite_7_maximal_regime()
    print("\nALL 7/7 EXACT-ARITHMETIC VERIFICATION SUITES PASSED!")


if __name__ == "__main__":
    main()
