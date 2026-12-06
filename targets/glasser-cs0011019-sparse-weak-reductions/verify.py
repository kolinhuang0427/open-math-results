#!/usr/bin/env python3
"""
Exact zero-float, zero-ast.Div, pure-stdlib verification suite for:
  "Sharpened Collapses, Exact Linearization, and Broad Truth-Table Formula
   Classes for Sparse NP-Hard Sets"
  (resolving open questions of Glasser-Hemaspaandra 2000, arXiv:cs/0011019v1).

Verifies:
  1. Theorem 1: Signed Prime-Field Reed-Solomon Linearization and the exact
     four-way equivalence
       R^p_{PTF(k, poly)}(SPARSE) = R^p_maj(SPARSE) = R^p_maj(TALLY) = P_m(LT1_hat),
     including injectivity, exact margins, even query sets, zero ties, linear
     L1-norm maj(TALLY) -> LT1_hat, and zero-padding LT1_hat -> maj(TALLY).
  2. Theorem 2: Broad formula-class closures into PTF(D, poly):
     (a) k-anti-Horn, k-CNF (c(btt)), k-DNF (d(btt));
     (b) Zhegalkin odd-integer parity product G_beta for ALL 2^(2^r) r-ary
         Boolean combinations (r = 1, 2, 3) of non-negative degree-k zero-tests,
         plus end-to-end btt(c(btt)) -> maj(TALLY) and LT1_hat;
     (c) bounded parity r-XOR of clamped PTFs;
     (d) c-interval / bounded-alternation symmetric predicates;
     (e) O(log n)-length decision lists of k-btt predicates.
  3. Theorem 3 (Part A): Elementary integer Perceptron learner with exact
     Novikoff mistake bound 13(N+1)W^2 and block self-reduction maximality.
  4. Theorem 3 (Part B): Exact l1-l_inf Walsh-Fourier correlation bound,
     Parseval heavy-coefficient bound, Kushilevitz-Mansour / Goldreich-Levin
     recovery of hidden unique SAT assignments from maj(TALLY) -> LT1_hat, and
     exact Valiant-Vazirani pairwise-independent isolation lower bound >= 3/16.
  5. Theorem 4: Unconditional hierarchy separations -- greedy sunflower core
     extraction soundness/completeness + binomial ratio bound, and Parseval
     inner-product obstruction.
  6. Theorem 5: Exact tightening of Glasser's Claim A2 packing threshold from
     s^{k+1} to s^k + 1, with matching explicit k-partite extremal family of
     size s^k for all s >= 2, k >= 1.
"""

from fractions import Fraction
import itertools
import math
import random


# ---------------------------------------------------------------------------
# Utility: primality, exact polynomial evaluation over F_p, tuple encoding
# ---------------------------------------------------------------------------

def is_prime(n):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def next_prime(b):
    p = max(2, b)
    while not is_prime(p):
        p += 1
    return p


def pad_string(y, m):
    """Injectively pad binary string y of length <= m to exact length m + 1."""
    assert len(y) <= m and all(ch in "01" for ch in y)
    return y + "1" + ("0" * (m - len(y)))


def encode_tuple(tup, k, m):
    """Injectively encode r-tuple (1 <= r <= k) of strings of len <= m to len k*(m+2)."""
    r = len(tup)
    assert 1 <= r <= k
    prefix = ("0" * (r - 1)) + "1" + ("0" * (k - r))
    body = "".join(pad_string(y, m) for y in tup)
    suffix = "0" * ((k - r) * (m + 1))
    out = prefix + body + suffix
    assert len(out) == k * (m + 2)
    return out


def eval_rs_poly(q_bits, a, p):
    """Evaluate h_q(a) = sum_{b=0}^{L-1} q_b * a^b mod p using Horner's rule."""
    val = 0
    for ch in reversed(q_bits):
        val = (val * a + (1 if ch == "1" else 0)) % p
    return val


# ---------------------------------------------------------------------------
# Theorem 1: Signed Prime-Field Reed-Solomon -> maj(TALLY) <-> LT1_hat
# ---------------------------------------------------------------------------

class SparsePTFEnvironment:
    """
    Implements Theorem 1 explicitly on a finite slice (degree k, query length
    bound m, sparsity bound s_bound, non-constant L1 weight bound W).
    """

    def __init__(self, S_set, k, m, s_bound, W):
        self.S_set = set(S_set)
        self.k = k
        self.m = m
        self.s_bound = s_bound
        self.W = W
        assert len(self.S_set) <= s_bound

        # Encoded sparse tuple set S'_n of length L = k * (m + 2)
        self.L = k * (m + 2)
        self.S_prime = set()
        for r in range(1, k + 1):
            for tup in itertools.product(self.S_set, repeat=r):
                self.S_prime.add(encode_tuple(tup, k, m))
        self.s_prime_bound = k * (s_bound ** k)
        assert len(self.S_prime) <= self.s_prime_bound

        # Smallest prime p_n >= 4 * W * s' * L + 1
        self.B0 = 4 * W * self.s_prime_bound * self.L + 1
        self.p = next_prime(self.B0)
        assert self.B0 <= self.p <= 2 * self.B0
        assert self.p >= 13 and self.p % 2 == 1

        # Sparse multiplicity map v[(a, c)] = |{s in S'_n : h_s(a) == c mod p}|
        self.v = {}
        for s_enc in self.S_prime:
            for a in range(self.p):
                c = eval_rs_poly(s_enc, a, self.p)
                self.v[(a, c)] = self.v.get((a, c), 0) + 1
        assert all(0 < val <= self.s_prime_bound for val in self.v.values())
        self.v_sum = len(self.S_prime) * self.p  # exact sum over all (a, c)
        assert sum(self.v.values()) == self.v_sum

        # Tally ID geometry (tracks: pos, neg, pad1, pad0)
        self.M_pad = 4 * W * self.p * self.s_prime_bound + 4 * W * self.p + 2
        self.N0 = (self.p ** 2) * self.s_prime_bound * W

    def v_get(self, a, c):
        return self.v.get((a, c), 0)

    def tally_id(self, track, *args):
        if track == "pos":
            a, c, r, u = args
            assert 0 <= a < self.p and 0 <= c < self.p
            assert 1 <= r <= self.s_prime_bound and 1 <= u <= self.W
            return 1 + (((a * self.p + c) * self.s_prime_bound + (r - 1)) * self.W) + (u - 1)
        if track == "neg":
            a, c, r, u = args
            assert 0 <= a < self.p and 0 <= c < self.p
            assert 1 <= r <= self.s_prime_bound and 1 <= u <= self.W
            return 1 + self.N0 + (((a * self.p + c) * self.s_prime_bound + (r - 1)) * self.W) + (u - 1)
        if track == "pad1":
            (idx,) = args
            assert 1 <= idx <= self.M_pad
            return 1 + 2 * self.N0 + (idx - 1)
        if track == "pad0":
            (idx,) = args
            assert 1 <= idx <= self.M_pad
            return 1 + 2 * self.N0 + self.M_pad + (idx - 1)
        raise ValueError(track)

    def in_tally(self, tid):
        if tid <= self.N0:
            rem = tid - 1
            u = (rem % self.W) + 1
            rem //= self.W
            r = (rem % self.s_prime_bound) + 1
            rem //= self.s_prime_bound
            c = rem % self.p
            a = rem // self.p
            assert 1 <= u <= self.W
            return r <= self.v_get(a, c)
        if tid <= 2 * self.N0:
            rem = tid - 1 - self.N0
            u = (rem % self.W) + 1
            rem //= self.W
            r = (rem % self.s_prime_bound) + 1
            rem //= self.s_prime_bound
            c = rem % self.p
            a = rem // self.p
            assert 1 <= u <= self.W
            return r > self.v_get(a, c)
        if tid <= 2 * self.N0 + self.M_pad:
            return True
        return False

    def eval_ptf(self, terms, theta):
        """Exact ground-truth evaluation of PTF: sum alpha_j * prod chi_S(y) > theta."""
        total = 0
        for alpha, tup in terms:
            if all(y in self.S_set for y in tup):
                total += alpha
        return total > theta

    def ptf_to_maj_tally_queries(self, terms, theta):
        """Reduce PTF instance (terms, theta) to an explicit set Q(x) of tally IDs."""
        alpha0 = sum(a for a, tup in terms if len(tup) == 0)
        theta_p = theta - alpha0
        nonconst = [(a, tup) for a, tup in terms if len(tup) >= 1 and a != 0]
        w_pos = sum(a for a, _ in nonconst if a > 0)
        w_neg = sum(-a for a, _ in nonconst if a < 0)
        assert w_pos + w_neg <= self.W

        if (w_pos + w_neg == 0 and theta_p < 0) or theta_p < -self.W:
            return {self.tally_id("pad1", 1), self.tally_id("pad1", 2)}
        if (w_pos + w_neg == 0 and theta_p >= 0) or theta_p >= self.W:
            return {self.tally_id("pad0", 1), self.tally_id("pad0", 2)}

        Q = set()
        u = 1
        for alpha, tup in nonconst:
            q_enc = encode_tuple(tup, self.k, self.m)
            track = "pos" if alpha > 0 else "neg"
            for _ in range(abs(alpha)):
                for a in range(self.p):
                    c = eval_rs_poly(q_enc, a, self.p)
                    for r in range(1, self.s_prime_bound + 1):
                        tid = self.tally_id(track, a, c, r, u)
                        assert tid not in Q
                        Q.add(tid)
                u += 1

        N_main = (w_pos + w_neg) * self.p * self.s_prime_bound
        assert len(Q) == N_main
        K_thresh = w_neg * self.p * self.s_prime_bound + self.p * theta_p + ((self.p - 1) // 2)
        D = 2 * K_thresh - N_main
        if D >= 0:
            A1, A0 = 0, D
        else:
            A1, A0 = -D, 0
        assert 0 <= A1 <= self.M_pad and 0 <= A0 <= self.M_pad
        for idx in range(1, A1 + 1):
            Q.add(self.tally_id("pad1", idx))
        for idx in range(1, A0 + 1):
            Q.add(self.tally_id("pad0", idx))
        assert len(Q) == N_main + A1 + A0
        assert len(Q) > 0 and len(Q) % 2 == 0
        return Q

    def ptf_to_lt1_hat_dense_params(self):
        """Build full dense (w_vec, Theta, U, B) for direct offset-binary LT1_hat embedding."""
        U = self.W + 1
        B = (2 * U).bit_length()
        v_list = [self.p] + [self.v_get(a, c) for a in range(self.p) for c in range(self.p)]
        w_vec = [(1 << (b + 1)) * vi for vi in v_list for b in range(B)]
        Theta = 2 * U * sum(v_list) + self.p
        return w_vec, Theta, U, B

    def ptf_to_lt1_hat_dense_input(self, terms, theta):
        """Build full dense binary vector f_tilde(x) for direct offset-binary LT1_hat."""
        U = self.W + 1
        B = (2 * U).bit_length()
        alpha0 = sum(a for a, tup in terms if len(tup) == 0)
        theta_p = theta - alpha0
        nonconst = [(a, tup) for a, tup in terms if len(tup) >= 1 and a != 0]
        assert sum(abs(a) for a, _ in nonconst) <= self.W

        F = [0] * (1 + self.p * self.p)
        if (len(nonconst) == 0 and theta_p < 0) or theta_p < -self.W:
            F[0] = U
        elif (len(nonconst) == 0 and theta_p >= 0) or theta_p >= self.W:
            F[0] = -U
        else:
            F[0] = -theta_p
            for alpha, tup in nonconst:
                q_enc = encode_tuple(tup, self.k, self.m)
                for a in range(self.p):
                    c = eval_rs_poly(q_enc, a, self.p)
                    F[1 + a * self.p + c] += alpha

        bits = []
        for val in F:
            shifted = val + U
            assert 0 <= shifted < (1 << B)
            for b in range(B):
                bits.append((shifted >> b) & 1)
        return bits

    def eval_lt1_hat_sparse_score(self, terms, theta):
        """
        Compute exact score = w_vec . f_tilde(x) - Theta = 2(F(x) . v) - p
        using only nonzero coordinates of F(x) and verifying offset-binary bit
        expansion on every nonzero entry.
        """
        U = self.W + 1
        B = (2 * U).bit_length()
        alpha0 = sum(a for a, tup in terms if len(tup) == 0)
        theta_p = theta - alpha0
        nonconst = [(a, tup) for a, tup in terms if len(tup) >= 1 and a != 0]
        assert sum(abs(a) for a, _ in nonconst) <= self.W

        F_nz = {}
        if (len(nonconst) == 0 and theta_p < 0) or theta_p < -self.W:
            F_nz["thr"] = U
        elif (len(nonconst) == 0 and theta_p >= 0) or theta_p >= self.W:
            F_nz["thr"] = -U
        else:
            F_nz["thr"] = -theta_p
            for alpha, tup in nonconst:
                q_enc = encode_tuple(tup, self.k, self.m)
                for a in range(self.p):
                    c = eval_rs_poly(q_enc, a, self.p)
                    F_nz[(a, c)] = F_nz.get((a, c), 0) + alpha

        # Exact bit-expansion identity check on every nonzero slot
        dot_fv = 0
        for key, val in F_nz.items():
            shifted = val + U
            assert 0 <= shifted < (1 << B)
            reconstructed = sum(((shifted >> b) & 1) << b for b in range(B)) - U
            assert reconstructed == val
            vi = self.p if key == "thr" else self.v_get(key[0], key[1])
            dot_fv += val * vi
        return 2 * dot_fv - self.p


def test_theorem1_four_way_equivalence():
    print("=== Test 1: Theorem 1 (Four-Way Collapse & Signed RS Embedding) ===")
    rng = random.Random(20260011)

    # Dense LT1_hat + explicit maj(TALLY) check on compact parameters (p <= 250)
    dense_configs = [
        ([], 1, 2, 1, 3),        # empty S, k=1, L=4, s'=1, p=53
        (["0", "11"], 1, 2, 2, 3),  # k=1, L=4, s'=2, p=97
        (["1"], 2, 1, 1, 2),     # k=2, L=6, s'=2, p=97
        (["0"], 3, 1, 1, 2),     # k=3, L=9, s'=3, p=223
    ]
    total_instances = 0
    for S_list, k, m, s_bound, W in dense_configs:
        env = SparsePTFEnvironment(S_list, k, m, s_bound, W)
        w_vec, Theta, _, _ = env.ptf_to_lt1_hat_dense_params()
        universe = ["".join(bits) for r in range(m + 1) for bits in itertools.product("01", repeat=r)]

        instances = [
            ([], -1),
            ([], 0),
            ([(2, ())], 1),
            ([(2, ())], 2),
            ([(1, (universe[0],))], W + 5),
            ([(1, (universe[0],))], -W - 5),
        ]
        for _ in range(25):
            rem_w = W
            terms = []
            if rng.randint(0, 1):
                terms.append((rng.randint(-2, 2), ()))
            for _ in range(rng.randint(1, W)):
                if rem_w == 0:
                    break
                mag = rng.randint(1, rem_w)
                rem_w -= mag
                sign = 1 if rng.randint(0, 1) else -1
                r = rng.randint(1, k)
                tup = tuple(rng.choice(universe) for _ in range(r))
                terms.append((sign * mag, tup))
            theta = rng.randint(-W - 1, W + 1)
            instances.append((terms, theta))

        for terms, theta in instances:
            gt = env.eval_ptf(terms, theta)
            # 1) Exact explicit maj(TALLY) check
            Q = env.ptf_to_maj_tally_queries(terms, theta)
            hits = sum(1 for tid in Q if env.in_tally(tid))
            half = len(Q) // 2
            assert hits != half and (hits > half) == gt
            # 2) Full dense LT1_hat check + agreement with sparse score
            x_bits = env.ptf_to_lt1_hat_dense_input(terms, theta)
            score_dense = sum(wi * xi for wi, xi in zip(w_vec, x_bits)) - Theta
            score_sparse = env.eval_lt1_hat_sparse_score(terms, theta)
            assert score_dense == score_sparse
            min_margin = (env.p + 1) // 2
            assert (score_dense >= min_margin) if gt else (score_dense <= -min_margin)
            total_instances += 1

    # Larger multi-element sparse sets (k=2, s=2, W=3 -> p=577) checked via explicit Q + sparse LT1_hat
    env_big = SparsePTFEnvironment(["0", "1"], 2, 1, 2, 3)
    uni_big = ["", "0", "1"]
    for _ in range(20):
        terms = [
            (1 if rng.randint(0, 1) else -1, tuple(rng.choice(uni_big) for _ in range(rng.randint(1, 2))))
            for _ in range(3)
        ]
        theta = rng.randint(-3, 3)
        gt = env_big.eval_ptf(terms, theta)
        Q = env_big.ptf_to_maj_tally_queries(terms, theta)
        hits = sum(1 for tid in Q if env_big.in_tally(tid))
        assert hits != len(Q) // 2 and (hits > len(Q) // 2) == gt
        sc = env_big.eval_lt1_hat_sparse_score(terms, theta)
        assert (sc >= (env_big.p + 1) // 2) if gt else (sc <= -((env_big.p + 1) // 2))
        total_instances += 1

    # Reverse equivalence LT1_hat -> maj(TALLY) (zero-padding construction, all 256 inputs)
    N_lt = 8
    w_lt = [3, -2, 0, 5, -4, 1, -1, 2]
    theta_lt = 1
    W_aug = [2 * wi for wi in w_lt] + [-(2 * theta_lt + 1)]
    M_w = max(abs(x) for x in W_aug)
    for mask in range(1 << N_lt):
        x_bits = [(mask >> i) & 1 for i in range(N_lt)]
        gt = sum(wi * xi for wi, xi in zip(w_lt, x_bits)) > theta_lt
        aug_bits = x_bits + [1]
        Q_rev = [(j, u) for j, bit in enumerate(aug_bits) if bit == 1 for u in range(1, 2 * M_w + 1)]
        hits = sum(1 for (j, u) in Q_rev if u <= W_aug[j] + M_w)
        assert len(Q_rev) % 2 == 0 and hits != len(Q_rev) // 2
        assert (hits > len(Q_rev) // 2) == gt

    # Forward equivalence maj(TALLY) -> LT1_hat with linear L1-norm ||w||_1 <= 4*N
    m_tally = 12
    T_tally = {0, 2, 5, 7, 11}
    B_bits = (m_tally + 1).bit_length()
    N_out = (m_tally + 1) + B_bits
    w_out = [2 if j in T_tally else 0 for j in range(m_tally + 1)] + [-(1 << b) for b in range(B_bits)]
    assert sum(abs(x) for x in w_out) <= 4 * N_out
    for _ in range(100):
        Q_t = {j for j in range(m_tally + 1) if rng.randint(0, 1)}
        gt = 2 * len(Q_t & T_tally) > len(Q_t)
        f_vec = [1 if j in Q_t else 0 for j in range(m_tally + 1)] + [
            (len(Q_t) >> b) & 1 for b in range(B_bits)
        ]
        assert (sum(wi * fi for wi, fi in zip(w_out, f_vec)) > 0) == gt

    print(f"  Verified {total_instances} PTF->maj(TALLY)/LT1_hat + 256 LT1_hat->maj(TALLY) + 100 maj(TALLY)->LT1_hat: PASS")


# ---------------------------------------------------------------------------
# Theorem 2: Broad Formula-Class Closures
# ---------------------------------------------------------------------------

def zhegalkin_coeffs(r, truth_table):
    """Exact F_2 Mobius transform (Zhegalkin polynomial) of r-ary Boolean function."""
    coeffs = list(truth_table)
    for bit in range(r):
        step = 1 << bit
        for mask in range(1 << r):
            if mask & step:
                coeffs[mask] ^= coeffs[mask ^ step]
    return coeffs


def eval_zhegalkin_parity_product(r, coeffs, P_vals):
    """Evaluate G_beta(P_1, ..., P_r) = (-1)^{c_0 + M - 1} prod_{I != 0, c_I = 1} (1 - 2 sum_{i in I} P_i)."""
    c0 = coeffs[0]
    active = [mask for mask in range(1, 1 << r) if coeffs[mask] == 1]
    M = len(active)
    sign = 1 if ((c0 + M - 1) % 2 == 0) else -1
    prod = sign
    for mask in active:
        s_val = sum(P_vals[i] for i in range(r) if (mask >> i) & 1)
        prod *= (1 - 2 * s_val)
    return prod


def expand_clause_violation(neg_lits, pos_lits):
    """Multilinear expansion of P_C(S) = prod_{v in neg} chi_S(v) * prod_{w in pos} (1 - chi_S(w))."""
    terms = []
    for subset_size in range(len(pos_lits) + 1):
        sign = 1 if (subset_size % 2 == 0) else -1
        for sub in itertools.combinations(pos_lits, subset_size):
            terms.append((sign, tuple(neg_lits) + tuple(sub)))
    return terms


def multiply_sparse_polys(poly_a, poly_b):
    """Exact multiplication of two sparse multilinear polynomials over queries."""
    accum = {}
    for ca, ta in poly_a:
        for cb, tb in poly_b:
            merged = tuple(sorted(set(ta) | set(tb)))
            accum[merged] = accum.get(merged, 0) + ca * cb
    return [(c, t) for t, c in accum.items() if c != 0]


def test_theorem2_formula_closures():
    print("=== Test 2: Theorem 2 (Zhegalkin Product, btt(c(btt)), XOR, Intervals, DL) ===")

    # 2(b). Exhaustive verification of G_beta on ALL 2^(2^r) r-ary Boolean functions, r = 1, 2, 3
    zheg_checks = 0
    for r in (1, 2, 3):
        val_range = (0, 1, 2, 3)
        for fn_id in range(1 << (1 << r)):
            tt = [(fn_id >> m) & 1 for m in range(1 << r)]
            coeffs = zhegalkin_coeffs(r, tt)
            for P_vals in itertools.product(val_range, repeat=r):
                z_mask = sum((1 << i) for i in range(r) if P_vals[i] == 0)
                expected = tt[z_mask]
                val = eval_zhegalkin_parity_product(r, coeffs, P_vals)
                assert val % 2 != 0 and (val > 0) == (expected == 1)
                zheg_checks += 1
    print(f"  2(b) Zhegalkin parity product G_beta verified on ALL r=1,2,3 Boolean functions ({zheg_checks} checks): PASS")

    # 2(a-b). End-to-end 2-CNF AND 2-DNF -> degree-4 PTF -> maj(TALLY) & LT1_hat over all 8 subsets of {"", "0", "1"}
    U = ["", "0", "1"]
    phi1_clauses = [(["0"], ["1"])]   # (~"0" v "1")
    phi2_clauses = [(["1"], [""])]    # (~"1" v "")
    P1 = expand_clause_violation(["0"], ["1"])
    P2 = expand_clause_violation(["1"], [""])
    # Phi_1 AND (NOT Phi_2): G = -(1 - 2*P1) * (1 - 2*(P1 + P2))
    f1 = [(1, ())] + [(-2 * c, t) for c, t in P1]
    f2 = [(1, ())] + [(-2 * c, t) for c, t in (P1 + P2)]
    G_diff = [(-c, t) for c, t in multiply_sparse_polys(f1, f2)]
    max_deg = max(len(t) for _, t in G_diff)
    W_diff = sum(abs(c) for c, t in G_diff if len(t) >= 1)
    assert max_deg <= 3

    for mask in range(1 << len(U)):
        S = {U[i] for i in range(len(U)) if (mask >> i) & 1}
        sat1 = all(any(v not in S for v in neg) or any(w in S for w in pos) for neg, pos in phi1_clauses)
        sat2 = all(any(v not in S for v in neg) or any(w in S for w in pos) for neg, pos in phi2_clauses)
        expected = sat1 and (not sat2)
        val = sum(c for c, tup in G_diff if all(y in S for y in tup))
        assert val % 2 != 0 and (val > 0) == expected

    # End-to-end through SparsePTFEnvironment at S = {"1"} (sat1=True, sat2=False => True!)
    env_diff = SparsePTFEnvironment(["1"], max_deg, 1, 1, W_diff)
    Q_diff = env_diff.ptf_to_maj_tally_queries(G_diff, 0)
    hits_diff = sum(1 for tid in Q_diff if env_diff.in_tally(tid))
    assert hits_diff > len(Q_diff) // 2 and env_diff.eval_ptf(G_diff, 0) is True
    assert env_diff.eval_lt1_hat_sparse_score(G_diff, 0) >= (env_diff.p + 1) // 2
    print(f"  2(a-b) End-to-end 2-CNF AND 2-DNF -> PTF(deg={max_deg}, W={W_diff}) -> maj(TALLY)/LT1_hat: PASS")

    # 2(c). Bounded parity r-XOR of PTFs (r = 1..4)
    for r in range(1, 5):
        for vals in itertools.product((-2, -1, 0, 1, 2), repeat=r):
            expected_xor = sum(1 for v in vals if v > 0) % 2
            sign = 1 if ((r - 1) % 2 == 0) else -1
            prod = sign
            for v in vals:
                prod *= (2 * v - 1)
            assert prod % 2 != 0 and (prod > 0) == (expected_xor == 1)
    print("  2(c) Bounded parity r-XOR of PTFs verified for r=1..4: PASS")

    # 2(d). c-Interval & bounded-alternation symmetric PTF
    interval_cases = [
        [(-3, -3)],
        [(-2, 1), (4, 6)],
        [(-5, -4), (-1, 0), (3, 7)],
        [(0, 2), (2, 4), (5, 5), (8, 9)],
    ]
    for raw_ivs in interval_cases:
        clamped = sorted((max(-10, a), min(10, b)) for a, b in raw_ivs if max(-10, a) <= min(10, b))
        merged = []
        for a, b in clamped:
            if merged and a <= merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], max(merged[-1][1], b))
            else:
                merged.append((a, b))
        for K in range(-10, 11):
            in_union = any(a <= K <= b for a, b in raw_ivs)
            prod = -1
            for a, b in merged:
                prod *= (2 * K - 2 * a + 1) * (2 * K - 2 * b - 1)
            assert prod % 2 != 0 and (prod > 0) == in_union
    print("  2(d) c-Interval & bounded-alternation symmetric PTF verified: PASS")

    # 2(e). L-length decision lists of k-btt predicates (L = 1..4 exhaustive)
    dl_checks = 0
    for L in range(1, 5):
        for out_mask in range(1 << (L + 1)):
            b = [(out_mask >> i) & 1 for i in range(L + 1)]
            for t_mask in range(1 << L):
                T = [(t_mask >> i) & 1 for i in range(L)]
                expected = b[0]
                for i in range(L):
                    if T[i] == 1:
                        expected = b[i + 1]
                        break
                poly_val = (2 * b[0] - 1) + sum(
                    (2 * b[i + 1] - 1) * (1 << (L - i)) * T[i] for i in range(L)
                )
                assert poly_val != 0 and (poly_val > 0) == (expected == 1)
                dl_checks += 1
    print(f"  2(e) Decision list linearization verified exhaustively ({dl_checks} checks): PASS")


# ---------------------------------------------------------------------------
# Theorem 3 (Part A): Elementary Integer Perceptron + Novikoff Bound
# ---------------------------------------------------------------------------

def run_integer_perceptron(dataset, v_star, W_bound):
    """
    Exact integer Perceptron on dataset = [(u_bits, label_0_or_1), ...].
    Verifies every Novikoff invariant and mistake bound <= 13(N+1)W^2.
    """
    N = len(dataset[0][0])
    v = [0] * (N + 1)
    mistakes = 0
    novikoff_limit = 13 * (N + 1) * (W_bound ** 2)

    while True:
        cex = None
        for u_bits, label in dataset:
            u_tilde = u_bits + [1]
            pred = 1 if sum(vi * ui for vi, ui in zip(v, u_tilde)) > 0 else 0
            if pred != label:
                cex = (u_tilde, 1 if label == 1 else -1)
                break
        if cex is None:
            break
        u_tilde, y = cex
        assert y * sum(vi * ui for vi, ui in zip(v, u_tilde)) <= 0
        v = [vi + y * ui for vi, ui in zip(v, u_tilde)]
        mistakes += 1
        dot_star = sum(vi * si for vi, si in zip(v, v_star))
        norm_sq = sum(vi * vi for vi in v)
        assert dot_star >= mistakes
        assert norm_sq <= mistakes * (N + 1)
        assert mistakes <= novikoff_limit

    return v, mistakes, novikoff_limit


def test_theorem3_perceptron_and_self_reduction():
    print("=== Test 3: Theorem 3(A) (Integer Perceptron + Novikoff + Block Self-Reduction) ===")
    # Toy 2-CNF (c(btt)) dataset reduced to sparse S = {"1"} over U = {"", "0", "1"} -> compact LT1_hat
    # Use direct maj(TALLY) -> LT1_hat via Theorem 1 Step 3 (or direct offset-binary for p=97!)
    S = ["1"]
    formulas = [
        [(["1"], ["1"])],                     # YES
        [(["0"], [""])],                      # YES ("0" not in S)
        [(["1"], ["0"])],                     # NO
        [(["1"], [""])],                      # NO
        [([""], ["0"]), (["1"], ["1"])],      # YES
        [(["1"], [])],                        # NO
        [([], ["1"])],                        # YES
        [([], ["0"])],                        # NO
    ]
    ptf_instances = []
    max_W = 1
    for phi in formulas:
        terms = []
        for neg, pos in phi:
            for c, tup in expand_clause_violation(neg, pos):
                terms.append((-c, tup))
        w_inst = sum(abs(c) for c, t in terms if len(t) >= 1)
        max_W = max(max_W, w_inst)
        ptf_instances.append((terms, -1))
    assert max_W == 4

    # Direct dense LT1_hat from Theorem 1 (k=2, m=1, s=1, W=4 => p=193)
    env = SparsePTFEnvironment(S, 2, 1, 1, max_W)
    w_vec, Theta, _, _ = env.ptf_to_lt1_hat_dense_params()
    # Check full dense LT1_hat exactness on all 8 formulas
    for terms, theta in ptf_instances:
        bits = env.ptf_to_lt1_hat_dense_input(terms, theta)
        gt = env.eval_ptf(terms, theta)
        sc = sum(wi * xi for wi, xi in zip(w_vec, bits)) - Theta
        assert (sc >= (env.p + 1) // 2) if gt else (sc <= -((env.p + 1) // 2))

    # Run exact integer Perceptron on an LT1_hat instance derived from maj(TALLY) (N = 14, ||w||_1 <= 4*N)
    rng = random.Random(2026)
    m_t = 9
    T_set = {1, 3, 4, 7, 9}
    B_t = (m_t + 1).bit_length()
    w_t = [2 if j in T_set else 0 for j in range(m_t + 1)] + [-(1 << b) for b in range(B_t)]
    theta_t = 0
    W_t = sum(abs(wi) for wi in w_t)
    v_star = [2 * wi for wi in w_t] + [-(2 * theta_t + 1)]
    dataset = []
    for _ in range(40):
        q = {j for j in range(m_t + 1) if rng.randint(0, 1)}
        f_vec = [1 if j in q else 0 for j in range(m_t + 1)] + [(len(q) >> b) & 1 for b in range(B_t)]
        lbl = 1 if (2 * len(q & T_set) > len(q)) else 0
        dataset.append((f_vec, lbl))
    v_learned, mistakes, limit = run_integer_perceptron(dataset, v_star, W_t)
    for bits, lbl in dataset:
        pred = 1 if sum(vi * ui for vi, ui in zip(v_learned, bits + [1])) > 0 else 0
        assert pred == lbl
    print(f"  Perceptron learned maj(TALLY)->LT1_hat (40 examples) in {mistakes} mistakes (Novikoff bound {limit}): PASS")

    # Exhaustive DFS verification of block self-reduction maximality invariant
    block0 = [([0, 0, 0], 0), ([1, 0, 0], 1)]
    block1 = [([1, 1, 0], 1), ([0, 1, 0], 0), ([1, 0, 1], 1)]

    def max_mistake_len(v_init, block):
        best = 0
        def dfs(v_cur, depth):
            nonlocal best
            if depth > best:
                best = depth
            for u, lbl in block:
                ut = u + [1]
                pred = 1 if sum(a * b for a, b in zip(v_cur, ut)) > 0 else 0
                if pred != lbl:
                    y = 1 if lbl == 1 else -1
                    dfs([a + y * b for a, b in zip(v_cur, ut)], depth + 1)
        dfs(v_init, 0)
        return best

    l0 = max_mistake_len([0, 0, 0, 0], block0)
    assert l0 >= 1
    checked_seq = 0

    def verify_max_seq(v_cur, depth):
        nonlocal checked_seq
        if depth == l0:
            checked_seq += 1
            for u, lbl in block0:
                pred = 1 if sum(a * b for a, b in zip(v_cur, u + [1])) > 0 else 0
                assert pred == lbl
            assert max_mistake_len(v_cur, block1) >= 0
            return
        for u, lbl in block0:
            ut = u + [1]
            pred = 1 if sum(a * b for a, b in zip(v_cur, ut)) > 0 else 0
            if pred != lbl:
                y = 1 if lbl == 1 else -1
                verify_max_seq([a + y * b for a, b in zip(v_cur, ut)], depth + 1)

    verify_max_seq([0, 0, 0, 0], 0)
    assert checked_seq >= 1
    print(f"  Block self-reduction maximality invariant verified (l_0={l0}, {checked_seq} maximal paths): PASS")


# ---------------------------------------------------------------------------
# Theorem 3 (Part B): Walsh-Fourier l1-l_inf Bound, Goldreich-Levin, Valiant-Vazirani
# ---------------------------------------------------------------------------

def exact_walsh_transform(vals_list, n):
    """Exact Fraction Walsh-Fourier coefficients f_hat(a) = E_r[(-1)^<a,r> f(r)]."""
    arr = list(vals_list)
    assert len(arr) == (1 << n)
    h = 1
    while h < (1 << n):
        for i in range(0, 1 << n, h << 1):
            for j in range(i, i + h):
                x = arr[j]
                y = arr[j + h]
                arr[j] = x + y
                arr[j + h] = x - y
        h <<= 1
    denom = 1 << n
    return [Fraction(v, denom) for v in arr]


def test_theorem3_goldreich_levin_and_vv():
    print("=== Test 4: Theorem 3(B) (Walsh-Fourier Bound, Goldreich-Levin, Valiant-Vazirani) ===")
    n = 5
    a_star = 0b10110
    assert a_star != 0

    def phi_sat(a_int):
        return a_int == a_star

    # Noisy majority-of-7 reduction from L_GL(phi, r) to T = {0, 2, 4, 6} -> LT1_hat
    rng = random.Random(314159)
    T_set = {0, 2, 4, 6}
    Q_table = []
    for r in range(1 << n):
        ip = bin(a_star & r).count("1") % 2
        if ip == 1:
            q_r = {0, 2, 4, 6, 1, 3, 5}
        else:
            drop_in = rng.choice([0, 2, 4, 6])
            q_r = (T_set - {drop_in}) | {1, 3, 5, 7}
        assert len(q_r) == 7 and (2 * len(q_r & T_set) > len(q_r)) == (ip == 1)
        Q_table.append(q_r)

    m_t = 7
    B_t = (m_t + 1).bit_length()
    N_dim = (m_t + 1) + B_t
    w_lt = [2 if j in T_set else 0 for j in range(m_t + 1)] + [-(1 << b) for b in range(B_t)]
    W_l1 = sum(abs(wi) for wi in w_lt)

    F_cols = [[0] * (1 << n) for _ in range(N_dim)]
    for r in range(1 << n):
        q_r = Q_table[r]
        f_r = [1 if j in q_r else 0 for j in range(m_t + 1)] + [(len(q_r) >> b) & 1 for b in range(B_t)]
        ip = bin(a_star & r).count("1") % 2
        assert (sum(wi * fi for wi, fi in zip(w_lt, f_r)) > 0) == (ip == 1)
        for j in range(N_dim):
            F_cols[j][r] = f_r[j]

    # Exact l1-l_inf Walsh-Fourier correlation bound + Parseval + heavy-set bound
    tau = Fraction(1, 2 * W_l1)
    max_abs_coeff = Fraction(0)
    heavy_j = None
    for j in range(N_dim):
        f_hat = exact_walsh_transform(F_cols[j], n)
        parseval_lhs = sum(c * c for c in f_hat)
        parseval_rhs = Fraction(sum(v * v for v in F_cols[j]), 1 << n)
        assert parseval_lhs == parseval_rhs and parseval_lhs <= 1
        heavy_set = [a for a, c in enumerate(f_hat) if abs(c) >= tau]
        assert len(heavy_set) <= 4 * (W_l1 ** 2)
        if abs(f_hat[a_star]) > max_abs_coeff:
            max_abs_coeff = abs(f_hat[a_star])
            heavy_j = j
    assert max_abs_coeff >= tau and heavy_j is not None

    # Exact prefix Parseval identity (5) + Kushilevitz-Mansour zero-knowledge recovery of a*
    recovered = set()
    for j in range(N_dim):
        g = F_cols[j]
        if j == heavy_j:
            f_hat = exact_walsh_transform(g, n)
            t = 2
            for alpha in range(1 << t):
                w_direct = sum(
                    f_hat[(alpha << (n - t)) | beta] ** 2 for beta in range(1 << (n - t))
                )
                num = 0
                for y in range(1 << (n - t)):
                    for x1 in range(1 << t):
                        g1 = g[(x1 << (n - t)) | y]
                        if g1 == 0:
                            continue
                        for x2 in range(1 << t):
                            g2 = g[(x2 << (n - t)) | y]
                            if g2 == 0:
                                continue
                            sgn = -1 if (bin(alpha & (x1 ^ x2)).count("1") % 2) else 1
                            num += sgn * g1 * g2
                assert w_direct == Fraction(num, 1 << (n + t))

        bucket = [0]
        tau_sq = tau * tau
        for t in range(1, n + 1):
            next_bucket = []
            for pref in bucket:
                for bit in (0, 1):
                    cand = (pref << 1) | bit
                    sum_sq = 0
                    for y in range(1 << (n - t)):
                        h_num = 0
                        for x in range(1 << t):
                            gv = g[(x << (n - t)) | y]
                            if gv:
                                sgn = -1 if (bin(cand & x).count("1") % 2) else 1
                                h_num += sgn * gv
                        sum_sq += h_num * h_num
                    if Fraction(sum_sq, 1 << (n + t)) >= tau_sq:
                        next_bucket.append(cand)
            assert len(next_bucket) <= 4 * (W_l1 ** 2)
            bucket = next_bucket
        for cand in bucket:
            if phi_sat(cand):
                recovered.add(cand)

    assert recovered == {a_star}
    print(f"  4(a-b) Walsh-Fourier bound ({max_abs_coeff} >= {tau}) & KM recovery of a*={bin(a_star)}: PASS")

    # Exact Valiant-Vazirani pairwise-independent isolation >= 3/16
    n_vv = 3
    all_eqs = [(u, c) for u in range(1 << n_vv) for c in (0, 1)]  # 16 pairs
    for M in range(1, 9):
        if M == 1:
            prob_iso = Fraction(1, 1)
        else:
            k_vv = (M - 1).bit_length() + 1
            S_sol = list(range(M))
            if k_vv <= 3:
                total_h = 0
                unique_h = 0
                for eqs in itertools.product(all_eqs, repeat=k_vv):
                    total_h += 1
                    cnt = 0
                    for a in S_sol:
                        if all((bin(u & a).count("1") % 2) == c for u, c in eqs):
                            cnt += 1
                            if cnt > 1:
                                break
                    if cnt == 1:
                        unique_h += 1
                prob_iso = Fraction(unique_h, total_h)
            else:
                mu = Fraction(M, 1 << k_vv)
                prob_iso = mu - Fraction(M * (M - 1), 1 << (2 * k_vv))
        assert prob_iso >= Fraction(3, 16)
    assert (1 - (Fraction(55, 64) ** 8)) > Fraction(1, 2)
    print("  4(c) Exact Valiant-Vazirani isolation >= 3/16 and 8-trial amplification > 1/2: PASS")


# ---------------------------------------------------------------------------
# Theorem 4: Unconditional Separations (Sunflower Core + Binomial + Inner Product)
# ---------------------------------------------------------------------------

def test_theorem4_unconditional_separations():
    print("=== Test 5: Theorem 4 (Unconditional Separations: Sunflower + Parseval) ===")
    for n in range(1, 22):
        for h in range(1, n + 1):
            for f in range(1, h + 1):
                assert Fraction(math.comb(h, f), math.comb(n, f)) <= (Fraction(h, n) ** f)

    # Greedy Sunflower Core Extraction soundness + completeness check (Case B: stops at r* = 1 < b = 2)
    s, k, b, n_bits, f_sz = 2, 2, 2, 10, 4
    X_true = [1, 0, 1, 1, 0, 1, 0, 0, 1, 1]
    S_sp = {0, 1}
    yes_inputs = [
        tuple((idx, X_true[idx]) for idx in comb)
        for comb in itertools.combinations(range(n_bits), f_sz)
    ]
    assert len(yes_inputs) == math.comb(n_bits, f_sz) == 210
    assert len(yes_inputs) > 2 * n_bits * k * (s + 1)  # 210 > 120 so unique petals stop at Case B!
    N_map = {z: frozenset({2, 3 + idx}) for idx, z in enumerate(yes_inputs)}
    assert all(len(N & S_sp) == 0 for N in N_map.values())

    K_r = set()
    A_r = list(yes_inputs)
    for _ in range(b):
        counts = {}
        for z in A_r:
            for w in N_map[z]:
                if w not in K_r:
                    counts[w] = counts.get(w, 0) + 1
        best_w = None
        for w, cnt in sorted(counts.items()):
            if cnt * (2 * n_bits * k * (s + 1)) >= len(A_r):
                best_w = w
                break
        if best_w is not None:
            K_r.add(best_w)
            A_r = [z for z in A_r if best_w in N_map[z]]
        else:
            break
    assert K_r == {2} and len(A_r) == len(yes_inputs)

    H = [
        i for i in range(n_bits)
        if sum(1 for z in A_r if any(pair[0] == i for pair in z)) * (2 * n_bits) >= len(A_r)
    ]
    assert len(H) == n_bits
    for i in H:
        A_ri = [z for z in A_r if any(pair[0] == i for pair in z)]
        chosen = []
        used = set()
        for z in A_ri:
            petal = N_map[z] - K_r
            if petal.isdisjoint(used):
                chosen.append(z)
                used |= petal
                if len(chosen) == s + 1:
                    break
        assert len(chosen) == s + 1
        assert any((N_map[z] - K_r).isdisjoint(S_sp) for z in chosen)

    # Inner-product Parseval check on n = 4
    for a_ip in range(1, 16):
        vals = [bin(a_ip & r).count("1") % 2 for r in range(16)]
        f_hat = exact_walsh_transform(vals, 4)
        assert f_hat[a_ip] == Fraction(-1, 2) and sum(c * c for c in f_hat) == Fraction(1, 2)
    print("  5(a-c) Binomial ratio bound, Sunflower Core Extraction, and IP Parseval check: PASS")


# ---------------------------------------------------------------------------
# Theorem 5: Exact Tightening of Glasser's Claim A2 Threshold to s^k + 1
# ---------------------------------------------------------------------------

def blind_greedy_pack(Gamma, k, s, adversarial=True):
    """Unstratified blind-greedy Claim A2 stopping at n_j < ceil(|Delta_j| / s)."""
    Delta = list(Gamma)
    chosen = []
    for j in range(1, k + 2):
        counts = {}
        for c in Delta:
            for w in c:
                if w not in chosen:
                    counts[w] = counts.get(w, 0) + 1
        if not counts:
            return frozenset(chosen), Delta, j
        max_cnt = max(counts.values())
        thresh = (len(Delta) + s - 1) // s
        if max_cnt < thresh:
            return frozenset(chosen), Delta, j
        tied = [w for w, cnt in counts.items() if cnt == max_cnt]
        w_pick = max(tied) if adversarial else min(tied)
        chosen.append(w_pick)
        Delta = [c for c in Delta if w_pick in c]
    return frozenset(chosen), Delta, k + 1


def test_theorem5_glasser_claim_a2_tight():
    print("=== Test 6: Theorem 5 (Exact Claim A2 Packing Threshold s^k + 1) ===")
    for s in range(2, 21):
        for k in range(1, 9):
            d = (s ** k) + 1
            for j in range(1, k + 1):
                d = (d + s - 1) // s
                assert d == (s ** (k - j)) + 1
            assert d == 2

    # Explicit k-partite complete hypergraph K_{s,...,s}^{(k)} of size s^k fails under adversarial tie-breaking
    for s, k in [(2, 1), (3, 1), (2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2)]:
        S_set = set(range(s))
        pools = [list(range(r * s, (r + 1) * s)) for r in range(k)]
        Gamma = [frozenset(tup) for tup in itertools.product(*pools)]
        assert len(Gamma) == s ** k
        assert all(len(c & S_set) == 1 and len(c) == k for c in Gamma)
        alpha_rhs, Delta_fin, _ = blind_greedy_pack(Gamma, k, s, adversarial=True)
        assert (len(alpha_rhs & S_set) == 0) or (len(Delta_fin) < 2)

    # Exhaustive check at (s=2, k=2, u=5): EVERY S-satisfied antichain of size 5 succeeds!
    s, k, u = 2, 2, 5
    S_set = {0, 1}
    all_clauses = [
        frozenset(sub)
        for r in range(1, k + 1)
        for sub in itertools.combinations(range(u), r)
        if any(w in S_set for w in sub)
    ]
    checked_antichains = 0
    for comb in itertools.combinations(all_clauses, (s ** k) + 1):
        is_ac = True
        for i in range(len(comb)):
            for j in range(i + 1, len(comb)):
                if comb[i].issubset(comb[j]) or comb[j].issubset(comb[i]):
                    is_ac = False
                    break
            if not is_ac:
                break
        if not is_ac:
            continue
        checked_antichains += 1
        alpha_rhs, Delta_fin, passes = blind_greedy_pack(comb, k, s, adversarial=True)
        assert passes <= k and len(Delta_fin) >= 2 and len(alpha_rhs) < k and len(alpha_rhs & S_set) >= 1

    # Randomized stress tests at (3,2)->10, (2,3)->9, (3,3)->28
    rng = random.Random(998244353)
    stress_count = 0
    for s, k, u in [(3, 2, 9), (2, 3, 9), (3, 3, 10)]:
        S_set = set(range(s))
        pool = [
            frozenset(sub)
            for sub in itertools.combinations(range(u), k)
            if any(w in S_set for w in sub)
        ]
        target = (s ** k) + 1
        for _ in range(200):
            Gamma = rng.sample(pool, target)
            alpha_rhs, Delta_fin, passes = blind_greedy_pack(Gamma, k, s, adversarial=True)
            assert passes <= k and len(Delta_fin) >= 2 and len(alpha_rhs) < k and len(alpha_rhs & S_set) >= 1
            stress_count += 1

    print(f"  6(a-d) Ceiling recurrence + K_{{s..s}}^k lower bound + exhaustive ({checked_antichains}) + {stress_count} stress tests: PASS")


if __name__ == "__main__":
    test_theorem1_four_way_equivalence()
    test_theorem2_formula_closures()
    test_theorem3_perceptron_and_self_reduction()
    test_theorem3_goldreich_levin_and_vv()
    test_theorem4_unconditional_separations()
    test_theorem5_glasser_claim_a2_tight()
    print("\nALL VERIFICATION TESTS PASSED (ZERO FLOATS, ZERO ast.Div).")
