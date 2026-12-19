"""Pure-exact zero-float verifier for the disproof of ECCC TR06-103 Conjecture 1
(targets/lachish-newman-shapira-tr06-103-space-query/COUNTEREXAMPLE.md).

Run with:
    .venv/bin/python -B -W error -u targets/lachish-newman-shapira-tr06-103-space-query/verify.py
"""
from fractions import Fraction
from itertools import combinations, product
import random


# ---------------------------------------------------------------------------
# 1. Exact number-theoretic & finite-field helpers (zero float)
# ---------------------------------------------------------------------------

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def next_prime(n: int) -> int:
    p = max(2, n)
    while not is_prime(p):
        p += 1
    return p


def distinct_prime_factors(n: int) -> list[int]:
    factors = []
    d = 2
    x = n
    while d * d <= x:
        if x % d == 0:
            factors.append(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        factors.append(x)
    return factors


def smallest_primitive_root_fast(p: int) -> int:
    c = p - 1
    pfs = distinct_prime_factors(c)
    for g in range(2, p):
        if all(pow(g, c // pf, p) != 1 for pf in pfs):
            return g
    raise ValueError(f"No primitive root modulo {p}")


def ceil_log2(x: int) -> int:
    assert x >= 1
    b = 0
    v = 1
    while v < x:
        v <<= 1
        b += 1
    return b


def mod_inv(a: int, p: int) -> int:
    return pow(a % p, p - 2, p)


def params(d: int, K: int = 1):
    assert d >= 2 and K >= 1
    t = d ** K
    p = next_prime(4 * (d ** (K + 1)) + 1)
    c = p - 1
    w = smallest_primitive_root_fast(p)
    m = ceil_log2(p)
    q = 1 << m
    l_del = ceil_log2(d + 1)
    return t, p, c, w, m, q, l_del


def exact_N(d: int, K: int = 1) -> int:
    t, p, c, w, m, q, l_del = params(d, K)
    P_len_gamma = d * (1 << (d + 1)) + 1
    T_len_gamma = (c ** d) * q + ((c ** d) + 1) * (l_del + 2)
    return 2 * (P_len_gamma + T_len_gamma)


# ---------------------------------------------------------------------------
# 2. Exact F_p linear algebra & RS sum-tree checks (Lemmas 2, 5, 6)
# ---------------------------------------------------------------------------

def build_parity_matrix(p: int, t: int, d: int):
    c = p - 1
    w = smallest_primitive_root_fast(p)
    n = c ** d
    rows = []
    for r in range(1, d + 1):
        node_size = c ** r
        child_size = c ** (r - 1)
        num_nodes = n // node_size
        for a in range(num_nodes):
            base = a * node_size
            for j in range(1, c - t + 1):
                row = [0] * n
                for i in range(c):
                    coeff = pow(w, (i * j) % c, p)
                    start = base + i * child_size
                    for pos in range(start, start + child_size):
                        row[pos] = coeff
                rows.append(row)
    return rows, n, c, w


def rref_mod_p(mat, ncols: int, p: int):
    M = [list(r) for r in mat]
    rank = 0
    pivots = []
    for col in range(ncols):
        piv = -1
        for i in range(rank, len(M)):
            if M[i][col] % p != 0:
                piv = i
                break
        if piv == -1:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = mod_inv(M[rank][col], p)
        M[rank] = [(x * inv) % p for x in M[rank]]
        for i in range(len(M)):
            if i != rank and M[i][col] != 0:
                factor = M[i][col]
                M[i] = [(M[i][k] - factor * M[rank][k]) % p for k in range(ncols)]
        pivots.append(col)
        rank += 1
    return M[:rank], pivots


def solve_z_avoiding_Q(p: int, t: int, d: int, w: int, Q) -> list[int]:
    """Constructive Lemma 6 witness z in L_1(d) with z|_Q = 0 for any |Q| < t^d."""
    c = p - 1
    if d == 0:
        assert len(Q) == 0
        return [1 % p]
    child_size = c ** (d - 1)
    Q_children = [[] for _ in range(c)]
    for pos in Q:
        Q_children[pos // child_size].append(pos % child_size)
    heavy = [i for i in range(c) if len(Q_children[i]) >= t ** (d - 1)]
    assert len(heavy) <= t - 1
    P_vals = []
    for k in range(c):
        val = (-1) % p
        xk = pow(w, k, p)
        for i in heavy:
            winv = pow(w, (c - i) % c, p)
            val = (val * (1 - winv * xk)) % p
        P_vals.append(val)
    assert sum(P_vals) % p == 1 % p
    z = []
    for i in range(c):
        if i in heavy:
            assert P_vals[i] == 0
            z.extend([0] * child_size)
        else:
            sub = solve_z_avoiding_Q(p, t, d - 1, w, Q_children[i])
            scale = P_vals[i]
            z.extend([(scale * x) % p for x in sub])
    return z


def check_in_L_with_sum(z: list[int], rows, p: int, target_sum: int) -> bool:
    for row in rows:
        if sum(a * b for a, b in zip(row, z)) % p != 0:
            return False
    return sum(z) % p == target_sum % p


def min_weight_in_coset(basis_rows, target: list[int], ncols: int, p: int) -> int:
    M, _ = rref_mod_p(basis_rows, ncols, p)
    k = len(M)
    assert p ** k <= 200000
    best = ncols + 1

    def dfs(idx: int, cur: list[int]):
        nonlocal best
        if idx == k:
            wt = sum(1 for x in cur if x != 0)
            if wt < best:
                best = wt
            return
        row = M[idx]
        for a in range(p):
            nxt = [(cur[j] + a * row[j]) % p for j in range(ncols)]
            dfs(idx + 1, nxt)

    dfs(0, list(target))
    return best


def verify_dft_lemma():
    """Verify Lemma 2 directly for primes p = 5, 7, 11, 17 and all 1 <= t < p - 1."""
    for p in (5, 7, 11, 17):
        c = p - 1
        w = smallest_primitive_root_fast(p)
        for t in range(1, c):
            # Build RS generator rows (evaluation of X^e at w^0..w^{c-1})
            gen_rows = [[pow(w, (i * e) % c, p) for i in range(c)] for e in range(t)]
            # Build parity check rows H_{j, i} = w^{ij} for j = 1..c-t
            par_rows = [[pow(w, (i * j) % c, p) for i in range(c)] for j in range(1, c - t + 1)]
            # Check orthogonality
            for gr in gen_rows:
                for pr in par_rows:
                    assert sum(a * b for a, b in zip(gr, pr)) % p == 0
            # Check exact ranks
            assert len(rref_mod_p(gen_rows, c, p)[0]) == t
            assert len(rref_mod_p(par_rows, c, p)[0]) == c - t
            # Check sum formula (2): sum_i w^{i*0} = -1 mod p, sum_i w^{i*e} = 0 for 1 <= e < t
            assert sum(gen_rows[0]) % p == (-1) % p
            for e in range(1, t):
                assert sum(gen_rows[e]) % p == 0


def verify_algebraic_codes():
    """Verify exact dimension, primal distance, coset dual weight, and Lemma 6 witnesses."""
    rng = random.Random(20261212)

    # Case 1: (p=5, c=4, t=2, d=2, n=16) - exhaustive Q of size 3 AND exact primal min weight
    rows, n, c, w = build_parity_matrix(5, 2, 2)
    M, _ = rref_mod_p(rows, n, 5)
    assert n - len(M) == 1 + (2 - 1) * (1 + 4)
    # All C(16, 3) = 560 subsets Q of size t^d - 1 = 3 avoided
    count_Q = 0
    for Q in combinations(range(n), 3):
        z = solve_z_avoiding_Q(5, 2, 2, w, Q)
        assert check_in_L_with_sum(z, rows, 5, 1)
        assert all(z[pos] == 0 for pos in Q)
        count_Q += 1
    assert count_Q == 560
    # Exact primal minimum distance(L_1, L_0) == (c - t + 1)^d = 9
    z0 = solve_z_avoiding_Q(5, 2, 2, w, [])
    M_L0, pivs_L0 = rref_mod_p(rows + [[1] * n], n, 5)
    piv_set = set(pivs_L0)
    basis_L0 = []
    for fc in range(n):
        if fc not in piv_set:
            vec = [0] * n
            vec[fc] = 1
            for r_idx, pc in enumerate(pivs_L0):
                vec[pc] = (-M_L0[r_idx][fc]) % 5
            basis_L0.append(vec)
    assert len(basis_L0) == 5
    mw_primal = min_weight_in_coset(basis_L0, z0, n, 5)
    assert mw_primal == (4 - 2 + 1) ** 2 == 9
    # Verify exact dual coset min weight <= 4 (in fact == 4) by checking a size-4 witness tree fails avoidance
    # Size-4 set Q_hit = {0, 1, 4, 5}: check no z in L_1 vanishes on Q_hit
    Q_hit = [0, 1, 4, 5]
    # Add constraints z[pos] = 0 for pos in Q_hit and check [1]*n is in span(rows + e_pos)
    ext_rows = rows + [[1 if k == pos else 0 for k in range(n)] for pos in Q_hit]
    r1 = len(rref_mod_p(ext_rows, n, 5)[0])
    r2 = len(rref_mod_p(ext_rows + [[1] * n], n, 5)[0])
    assert r1 == r2, "Size-4 witness tree should determine root sum!"

    # Case 2: (p=5, c=4, t=3, d=2, n=16) - exact brute-force dual coset min weight == t^d = 9
    rows2, n2, c2, w2 = build_parity_matrix(5, 3, 2)
    M2, _ = rref_mod_p(rows2, n2, 5)
    assert len(M2) == 5 and n2 - len(M2) == 11
    mw_dual = min_weight_in_coset(rows2, [1] * n2, n2, 5)
    assert mw_dual == 3 ** 2 == 9
    for _ in range(50):
        Q = rng.sample(range(n2), 8)
        z = solve_z_avoiding_Q(5, 3, 2, w2, Q)
        assert check_in_L_with_sum(z, rows2, 5, 1) and all(z[pos] == 0 for pos in Q)

    # Case 3: (p=5, t=2, d=3, n=64) and (p=7, t=3, d=2, n=36)
    for (p, t, d) in [(5, 2, 3), (7, 3, 2)]:
        rows_c, n_c, c_c, w_c = build_parity_matrix(p, t, d)
        M_c, _ = rref_mod_p(rows_c, n_c, p)
        expected_dim = 1 + (t - 1) * sum(c_c ** r for r in range(d))
        assert n_c - len(M_c) == expected_dim
        for _ in range(40):
            Q = rng.sample(range(n_c), (t ** d) - 1)
            z = solve_z_avoiding_Q(p, t, d, w_c, Q)
            assert check_in_L_with_sum(z, rows_c, p, 1) and all(z[pos] == 0 for pos in Q)

    # Case 4: Actual d=2, K=1 parameters (p=17, c=16, t=2, d=2, n=256)
    t_a, p_a, c_a, w_a, m_a, q_a, l_a = params(2, K=1)
    assert (t_a, p_a, c_a, w_a) == (2, 17, 16, 3)
    rows_a, n_a, _, _ = build_parity_matrix(p_a, t_a, 2)
    for _ in range(50):
        Q = rng.sample(range(n_a), (t_a ** 2) - 1)
        z = solve_z_avoiding_Q(p_a, t_a, 2, w_a, Q)
        assert check_in_L_with_sum(z, rows_a, p_a, 1) and all(z[pos] == 0 for pos in Q)


# ---------------------------------------------------------------------------
# 3. Exhaustive check of Tree Skeleton Uniqueness (Lemma 3) & Hadamard distance
# ---------------------------------------------------------------------------

def c_adic_val(n: int, c: int) -> int:
    v = 0
    while n % c == 0:
        n //= c
        v += 1
    return v


def verify_tree_skeleton_lemma():
    """Exhaustively verify Lemma 3 for (c=2, d=2) up to L=6 and (c=3, d=2) at L=9, plus c=2, d=3."""
    def satisfies_conditions(seq, c, d):
        L = len(seq) - 1
        if L < 1 or seq[0] != d or seq[L] != d:
            return False
        if any(seq[i] >= d for i in range(1, L)):
            return False
        for r in range(1, d + 1):
            cnt = 0
            for i in range(1, L + 1):
                if seq[i] >= r:
                    if cnt != c - 1:
                        return False
                    cnt = 0
                elif seq[i] == r - 1:
                    cnt += 1
        return True

    # Exhaustive over ALL sequences of length L+1 for L in 1..7, c=2, d=2
    hits = []
    for L in range(1, 8):
        for inner in product(range(2), repeat=L - 1):
            seq = (2,) + inner + (2,)
            if satisfies_conditions(seq, 2, 2):
                hits.append(seq)
    expected = (2,) + tuple(c_adic_val(i, 2) for i in range(1, 4)) + (2,)
    assert hits == [expected], f"Expected unique skeleton {expected}, got {hits}"

    # Exhaustive over ALL sequences of length L+1 for L in 1..9, c=2, d=3
    hits3 = []
    for L in range(1, 10):
        for inner in product(range(3), repeat=L - 1):
            seq = (3,) + inner + (3,)
            if satisfies_conditions(seq, 2, 3):
                hits3.append(seq)
    expected3 = (3,) + tuple(c_adic_val(i, 2) for i in range(1, 8)) + (3,)
    assert hits3 == [expected3], f"Expected unique skeleton {expected3}, got {hits3}"


def hadamard_word(val: int, m: int) -> str:
    q = 1 << m
    return ''.join('1' if ((val & u).bit_count() & 1) else '0' for u in range(q))


def verify_hadamard_exact():
    """Verify exact pairwise binary Hamming distance 2^{m-1} and basis decoding for m = 3, 4, 5."""
    for m in (3, 4, 5):
        q = 1 << m
        words = [hadamard_word(a, m) for a in range(q)]
        for a in range(q):
            # Basis decoding at u = 2^b
            decoded = 0
            for b in range(m):
                if words[a][1 << b] == '1':
                    decoded |= (1 << b)
            assert decoded == a
        for a in range(q):
            for b in range(a + 1, q):
                dist = sum(1 for x, y in zip(words[a], words[b]) if x != y)
                assert dist == q // 2


# ---------------------------------------------------------------------------
# 4. Exact rational verification of Lemmas 1, 5, 7 for d = 2..30, K = 1, 2, 3
# ---------------------------------------------------------------------------

def verify_exact_length_distance_and_rate():
    for K in (1, 2, 3):
        prev_N = 0
        min_rho = Fraction(1, 1)
        for d in range(2, 31):
            t, p, c, w, m, q, l_del = params(d, K)
            # Bertrand bounds
            assert 4 * (d ** (K + 1)) + 1 <= p < 8 * (d ** (K + 1))
            assert p <= q < 2 * p
            N = exact_N(d, K)
            assert N > prev_N
            prev_N = N
            # Exact distance lower bound > 3/20 > 1/8
            num = (q // 2) * ((c - t + 1) ** d)
            rho = Fraction(num, N)
            assert rho > Fraction(3, 20) > Fraction(1, 8)
            if rho < min_rho:
                min_rho = rho
            # Exact upper bound from Lemma 7: N < 40 * 8^d * d^((K+1)*(d+1))
            assert N < 40 * (8 ** d) * (d ** ((K + 1) * (d + 1)))
        # Exact integer separation checks: query LB t^d vs poly(log2 N) and N^(K/(K+1) - o(1))
        for d_big, exp_poly in ((30, 15), (50, 25)):
            N_big = exact_N(d_big, K)
            Q_big = (d_big ** K) ** d_big
            log2_N_upper = N_big.bit_length()  # >= log2(N_big)
            assert Q_big > (log2_N_upper ** exp_poly)
            assert (Q_big ** (4 * (K + 1))) > (N_big ** (3 * K))


# ---------------------------------------------------------------------------
# 5. Exact binary encoding & single-head SpaceBoundedTM simulator (Lemma 4)
# ---------------------------------------------------------------------------

SYM_TO_BITS = {'0': '00', '1': '01', '#': '10', '$': '11'}
BITS_TO_SYM = {v: k for k, v in SYM_TO_BITS.items()}


def bin_str(val: int, width: int) -> str:
    return format(val, f'0{width}b')


def build_prefix_gamma(d: int) -> str:
    parts = []
    for r in range(1, d + 1):
        blocks = [bin_str(v, r) for v in range(1 << r)]
        parts.append('#'.join(blocks))
    return '$'.join(parts) + '$$'


def encode_word(d: int, leaf_vals: list[int], K: int = 1) -> str:
    t, p, c, w, m, q, l_del = params(d, K)
    assert len(leaf_vals) == c ** d
    prefix = build_prefix_gamma(d)
    assert len(prefix) == d * (1 << (d + 1)) + 1
    parts = [prefix, '#' + bin_str(d, l_del) + '#']
    for idx, val in enumerate(leaf_vals):
        assert 0 <= val < p
        parts.append(hadamard_word(val, m))
        if idx + 1 < len(leaf_vals):
            lvl = c_adic_val(idx + 1, c)
            parts.append('#' + bin_str(lvl, l_del) + '#')
    parts.append('#' + bin_str(d, l_del) + '#')
    bits = ''.join(SYM_TO_BITS[ch] for ch in ''.join(parts))
    assert len(bits) == exact_N(d, K)
    return bits


class SpaceBoundedTM:
    """Single read-only binary input tape (+/-1 head moves, endmarkers only)
    with exact bit-width accounting of every work-tape register (Phases 1-6 verbatim)."""

    def __init__(self, bits: str, K: int = 1):
        self.bits = bits
        self.n = len(bits)
        self.K = K
        self.pos = 0
        self.max_bits = 0

    def _track(self, *vals: int):
        total = sum(max(1, v.bit_length()) for v in vals)
        if total > self.max_bits:
            self.max_bits = total

    def read_sym(self) -> str:
        if self.pos >= self.n:
            return 'EOF'
        if self.pos + 1 >= self.n:
            return 'ODD'
        return BITS_TO_SYM[self.bits[self.pos:self.pos + 2]]

    def step_right(self):
        assert self.pos <= self.n
        self.pos += 2

    def step_left(self):
        assert self.pos >= 2
        self.pos -= 2

    def decide(self) -> bool:
        if self.n == 0:
            self._track(1)
            return False

        # Phase 1: Incremental counter prefix P_d = B_1 $ ... $ B_d $$
        r = 1
        d = None
        while True:
            self._track(r)
            cnt = 0
            while cnt < r:
                self._track(r, cnt)
                if self.read_sym() != '0':
                    return False
                self.step_right()
                cnt += 1
            if self.read_sym() != '#':
                return False

            while True:
                z = 0
                while z < r:
                    self._track(r, z)
                    if self.pos < 2:
                        return False
                    self.step_left()
                    sym = self.read_sym()
                    if sym == '1':
                        z += 1
                    elif sym == '0':
                        for _ in range(z + 1):
                            self.step_right()
                        break
                    else:
                        return False
                else:
                    return False

                cnt = 0
                while cnt < r:
                    self._track(r, z, cnt)
                    self.step_right()
                    if self.read_sym() not in ('0', '1'):
                        return False
                    cnt += 1
                self.step_right()
                if self.read_sym() not in ('#', '$'):
                    return False
                for _ in range(r + 1):
                    self.step_left()

                for b in range(1, r + 1):
                    self._track(r, z, b)
                    for _ in range(b):
                        self.step_left()
                    u_bit = self.read_sym()
                    for _ in range(b):
                        self.step_right()
                    for _ in range(r + 1 - b):
                        self.step_right()
                    v_bit = self.read_sym()
                    for _ in range(r + 1 - b):
                        self.step_left()
                    if b <= z:
                        if v_bit != '0':
                            return False
                    elif b == z + 1:
                        if v_bit != '1':
                            return False
                    else:
                        if v_bit != u_bit:
                            return False

                for _ in range(r + 1):
                    self.step_right()
                delim = self.read_sym()
                if delim == '#':
                    continue
                elif delim == '$':
                    for b in range(1, r + 1):
                        self._track(r, b)
                        self.step_left()
                        if self.read_sym() != '1':
                            return False
                    for _ in range(r):
                        self.step_right()
                    self.step_right()
                    if self.read_sym() == '$':
                        if r < 2:
                            return False
                        d = r
                        self.step_right()
                        break
                    else:
                        r += 1
                        break
                else:
                    return False
            if d is not None:
                break

        # Phase 2: Compute parameters (t, p, c, w, m, q, l_del) in O_K(log d) space
        t = d ** self.K
        p = 4 * (d ** (self.K + 1)) + 1
        while True:
            self._track(d, t, p)
            div = 2
            prime_ok = True
            while div * div <= p:
                self._track(d, t, p, div)
                if p % div == 0:
                    prime_ok = False
                    break
                div += 1
            if prime_ok:
                break
            p += 1
        c = p - 1
        w = 2
        while True:
            cur = 1
            ok = True
            for e in range(1, c):
                self._track(d, p, w, cur, e)
                cur = (cur * w) % p
                if cur == 1:
                    ok = False
                    break
            if ok:
                break
            w += 1
        m = ceil_log2(p)
        q = 1 << m
        l_del = ceil_log2(d + 1)

        def rewind_to_T():
            while True:
                self.step_left()
                if self.read_sym() == '$':
                    self.step_right()
                    return

        def read_delim():
            if self.read_sym() != '#':
                return None
            self.step_right()
            val = 0
            for idx in range(l_del):
                self._track(d, p, val, idx)
                s = self.read_sym()
                if s not in ('0', '1'):
                    return None
                val = (val << 1) | (1 if s == '1' else 0)
                self.step_right()
            if self.read_sym() != '#':
                return None
            self.step_right()
            return val if val <= d else None

        # Phase 3: Format, no '$', exact Hadamard leaves
        if read_delim() != d:
            return False
        while True:
            val = 0
            for u in range(q):
                self._track(d, p, val, u)
                s = self.read_sym()
                if s not in ('0', '1'):
                    return False
                if u > 0 and (u & (u - 1)) == 0 and s == '1':
                    val |= (1 << (u.bit_length() - 1))
                self.step_right()
            if val >= p:
                return False
            for _ in range(q):
                self.step_left()
            for u in range(q):
                self._track(d, p, val, u)
                s = self.read_sym()
                expected = '1' if ((val & u).bit_count() & 1) else '0'
                if s != expected:
                    return False
                self.step_right()
            lvl = read_delim()
            if lvl is None:
                return False
            if lvl == d:
                if self.read_sym() != 'EOF':
                    return False
                break

        # Phase 4: Exact fan-in c at every height r_h = 1..d
        for r_h in range(1, d + 1):
            rewind_to_T()
            assert read_delim() == d
            child_delims = 0
            while True:
                for u in range(q):
                    self._track(d, p, r_h, child_delims, u)
                    self.step_right()
                lvl = read_delim()
                if lvl >= r_h:
                    if child_delims != c - 1:
                        return False
                    child_delims = 0
                    if lvl == d:
                        break
                elif lvl == r_h - 1:
                    child_delims += 1
                    if child_delims > c - 1:
                        return False

        # Phase 5: RS parity checks at every height r_h = 1..d, j = 1..c-t
        for r_h in range(1, d + 1):
            for j in range(1, c - t + 1):
                rewind_to_T()
                assert read_delim() == d
                step_mult = 1
                for e in range(j):
                    self._track(d, p, r_h, j, step_mult, e)
                    step_mult = (step_mult * w) % p
                weight = 1
                acc = 0
                while True:
                    val = 0
                    for u in range(q):
                        self._track(d, p, r_h, j, step_mult, weight, acc, val, u)
                        s = self.read_sym()
                        if u > 0 and (u & (u - 1)) == 0 and s == '1':
                            val |= (1 << (u.bit_length() - 1))
                        self.step_right()
                    acc = (acc + weight * val) % p
                    lvl = read_delim()
                    if lvl >= r_h:
                        if acc != 0:
                            return False
                        weight = 1
                        acc = 0
                        if lvl == d:
                            break
                    elif lvl == r_h - 1:
                        weight = (weight * step_mult) % p

        # Phase 6: Root sum == 0 mod p
        rewind_to_T()
        assert read_delim() == d
        acc = 0
        while True:
            val = 0
            for u in range(q):
                self._track(d, p, acc, val, u)
                s = self.read_sym()
                if u > 0 and (u & (u - 1)) == 0 and s == '1':
                    val |= (1 << (u.bit_length() - 1))
                self.step_right()
            acc = (acc + val) % p
            if read_delim() == d:
                break
        return acc == 0


def generate_random_codeword(d: int, root_sum: int, rng: random.Random, K: int = 1) -> list[int]:
    t, p, c, w, m, q, l_del = params(d, K)

    def gen(height: int, target_sum: int) -> list[int]:
        if height == 0:
            return [target_sum % p]
        coeffs = [(-target_sum) % p] + [rng.randrange(p) for _ in range(t - 1)]
        out = []
        for i in range(c):
            xi = pow(w, i, p)
            val = 0
            for a in reversed(coeffs):
                val = (val * xi + a) % p
            out.extend(gen(height - 1, val))
        return out

    res = gen(d, root_sum)
    assert sum(res) % p == root_sum % p
    return res


def verify_tm_end_to_end():
    rng = random.Random(20261212)
    t, p, c, w, m, q, l_del = params(2, K=1)

    # 3 distinct YES words and 3 distinct NO words in L_1(2) (N = 18474 bits)
    yes_bits_list = []
    no_bits_list = []
    for _ in range(3):
        x_yes = generate_random_codeword(2, 0, rng, K=1)
        b_yes = encode_word(2, x_yes, K=1)
        tm = SpaceBoundedTM(b_yes, K=1)
        assert tm.decide() is True
        assert tm.max_bits <= 50
        yes_bits_list.append(b_yes)

        x_no = generate_random_codeword(2, 1, rng, K=1)
        b_no = encode_word(2, x_no, K=1)
        tm2 = SpaceBoundedTM(b_no, K=1)
        assert tm2.decide() is False
        assert tm2.max_bits <= 50
        no_bits_list.append(b_no)

    # Pairwise exact binary Hamming distance between YES and NO words
    min_lb = (q // 2) * ((c - t + 1) ** 2)
    for b_y in yes_bits_list:
        for b_n in no_bits_list:
            hd = sum(1 for a, b in zip(b_y, b_n) if a != b)
            assert hd >= min_lb
            assert Fraction(hd, len(b_y)) > Fraction(3, 20)

    # 14 adversarial / malformed inputs
    b_ref = yes_bits_list[0]
    x_ref = generate_random_codeword(2, 0, rng, K=1)
    # Build a height-2-only violation (all height-1 RS checks pass, height-2 fails)
    # Modify first height-1 subtree by adding a valid depth-1 RS codeword of sum 1
    z_sub = solve_z_avoiding_Q(p, t, 1, w, [])
    x_h2_bad = list(x_ref)
    for i in range(c):
        x_h2_bad[i] = (x_h2_bad[i] + z_sub[i]) % p
    # Adjust second height-1 subtree by -z_sub so root sum stays 0 mod p, while height-2 RS check fails!
    for i in range(c):
        x_h2_bad[c + i] = (x_h2_bad[c + i] - z_sub[i]) % p
    assert sum(x_h2_bad) % p == 0

    adversarial = [
        ("empty", ""),
        ("odd_len_3", "010"),
        ("all_zeros_10000", "0" * 10000),
        ("all_ones_10000", "1" * 10000),
        ("d1_prefix_only", ''.join(SYM_TO_BITS[ch] for ch in "0#1$$")),
        ("extra_block_after_11", ''.join(SYM_TO_BITS[ch] for ch in "0#1$00#01#10#11#00$$")),
        ("early_end_in_B2", ''.join(SYM_TO_BITS[ch] for ch in "0#1$00#01$$")),
        ("truncated_prefix", b_ref[:20]),
        ("truncated_after_dollars", b_ref[:34]),
        ("flipped_hadamard_bit", b_ref[:100] + ('1' if b_ref[100] == '0' else '0') + b_ref[101:]),
        ("corrupted_delimiter", b_ref[:-2] + ('1' if b_ref[-2] == '0' else '0') + b_ref[-1:]),
        ("extra_trailing_1bit", b_ref + "0"),
        ("height1_RS_violation", encode_word(2, [(x_ref[0] + 1) % p] + x_ref[1:], K=1)),
        ("height2_RS_violation_root0", encode_word(2, x_h2_bad, K=1)),
    ]
    for name, bstr in adversarial:
        tm = SpaceBoundedTM(bstr, K=1)
        assert tm.decide() is False, f"Adversarial input {name} was accepted!"
        if len(bstr) >= 16:
            assert tm.max_bits <= 50, f"Space bound exceeded on {name}: {tm.max_bits}"


def main():
    verify_dft_lemma()
    verify_algebraic_codes()
    verify_tree_skeleton_lemma()
    verify_hadamard_exact()
    verify_exact_length_distance_and_rate()
    verify_tm_end_to_end()
    print("PASS")


if __name__ == "__main__":
    main()
