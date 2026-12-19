"""Independent from-scratch exact verifier for targets/lachish-newman-shapira-tr06-103-space-query.

Written by check-r2-1 strictly from primary source ECCC TR06-103 PDF
and COUNTEREXAMPLE.md, WITHOUT reading verify.py or author scratch notes.

Pure Python exact integer / Fraction arithmetic only: zero floats, zero true division.
Must pass: .venv/bin/python -B -W error -u targets/lachish-newman-shapira-tr06-103-space-query/notes/check-r2-1-verify.py
"""

from __future__ import annotations

import itertools
import random
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# Basic exact number theory & parameters (COUNTEREXAMPLE.md §2.1)
# ---------------------------------------------------------------------------

def is_prime(n: int) -> bool:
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


def smallest_prime_ge(lo: int) -> int:
    cand = lo if lo % 2 == 1 else lo + 1
    if lo <= 2:
        return 2
    while not is_prime(cand):
        cand += 2
    return cand


def smallest_prim_root(p: int) -> int:
    c = p - 1
    for g in range(2, p):
        cur = 1
        ok = True
        for e in range(1, c):
            cur = (cur * g) % p
            if cur == 1:
                ok = False
                break
        if ok:
            assert (cur * g) % p == 1
            return g
    raise AssertionError(f"No primitive root mod {p}")


def ceil_log2(x: int) -> int:
    assert x >= 1
    return (x - 1).bit_length()


def params(k_const: int, d: int) -> Tuple[int, int, int, int, int, int, int, int]:
    """Return (t, p, c, omega, m, q, l_del, N_K(d))."""
    assert k_const >= 1 and d >= 2
    t = d ** k_const
    p = smallest_prime_ge(4 * (d ** (k_const + 1)) + 1)
    c = p - 1
    omega = smallest_prim_root(p)
    m = ceil_log2(p)
    q = 1 << m
    l_del = ceil_log2(d + 1)
    p_len = d * (1 << (d + 1)) + 1
    c_pow = c ** d
    t_len = c_pow * q + (c_pow + 1) * (l_del + 2)
    n_len = 2 * (p_len + t_len)
    return t, p, c, omega, m, q, l_del, n_len


def nu_c(ell: int, c: int) -> int:
    assert ell >= 1
    s = 0
    while ell % c == 0:
        ell //= c
        s += 1
    return s


# ---------------------------------------------------------------------------
# Encoding P_d, Had_m, Del_d, T_d, Enc_d (COUNTEREXAMPLE.md §2.3)
# ---------------------------------------------------------------------------

def bin_str(val: int, width: int) -> str:
    s = bin(val)[2:]
    assert len(s) <= width
    return "0" * (width - len(s)) + s


def build_counter_prefix(d: int) -> str:
    blocks: List[str] = []
    for r in range(1, d + 1):
        br = "#".join(bin_str(v, r) for v in range(1 << r))
        blocks.append(br)
    return "$".join(blocks) + "$$"


def hadamard(a: int, m: int) -> str:
    q = 1 << m
    assert 0 <= a < q
    return "".join("1" if ((a & u).bit_count() & 1) else "0" for u in range(q))


def del_str(s: int, l_del: int) -> str:
    return "#" + bin_str(s, l_del) + "#"


def gamma_to_bits(g: str) -> str:
    cmap = {"0": "00", "1": "01", "#": "10", "$": "11"}
    return "".join(cmap[ch] for ch in g)


def encode_tree_gamma(x: Sequence[int], c: int, d: int, m: int, l_del: int) -> str:
    assert len(x) == c ** d
    parts = [del_str(d, l_del)]
    for ell, val in enumerate(x):
        if ell >= 1:
            parts.append(del_str(nu_c(ell, c), l_del))
        parts.append(hadamard(val, m))
    parts.append(del_str(d, l_del))
    return "".join(parts)


def encode_full_bits(x: Sequence[int], k_const: int, d: int) -> str:
    _, _, c, _, m, _, l_del, n_len = params(k_const, d)
    g = build_counter_prefix(d) + encode_tree_gamma(x, c, d, m, l_del)
    b = gamma_to_bits(g)
    assert len(b) == n_len
    return b


# ---------------------------------------------------------------------------
# Recursive RS Sum-Tree L(d) & Lemma 6 Witness Builder
# ---------------------------------------------------------------------------

def in_rs_code_dft(vec: Sequence[int], p: int, omega: int, t: int) -> bool:
    c = p - 1
    assert len(vec) == c
    for j in range(1, c - t + 1):
        step = pow(omega, j, p)
        w = 1
        acc = 0
        for v in vec:
            acc = (acc + w * v) % p
            w = (w * step) % p
        if acc != 0:
            return False
    return True


def in_tree_code(x: Sequence[int], p: int, omega: int, t: int, d: int) -> Tuple[bool, int]:
    c = p - 1
    assert len(x) == c ** d
    vals = [v % p for v in x]
    for _r in range(1, d + 1):
        next_vals: List[int] = []
        for start in range(0, len(vals), c):
            block = vals[start : start + c]
            if not in_rs_code_dft(block, p, omega, t):
                return False, -1
            next_vals.append(sum(block) % p)
        vals = next_vals
    assert len(vals) == 1
    return True, vals[0]


def lemma6_witness(p: int, omega: int, t: int, r: int, q_set: Set[int]) -> List[int]:
    """Build z in L(r) with v_root(z) = 1 mod p and z|_Q = 0, for |Q| < t^r."""
    c = p - 1
    assert len(q_set) < (t ** r)
    if r == 0:
        assert not q_set
        return [1]
    sub_size = c ** (r - 1)
    thresh = t ** (r - 1)
    children_q: List[Set[int]] = [set() for _ in range(c)]
    for ell in q_set:
        children_q[ell // sub_size].add(ell % sub_size)
    heavy = [i for i in range(c) if len(children_q[i]) >= thresh]
    assert len(heavy) <= t - 1
    # P(X) = - prod_{i in heavy} (1 - omega^{-i} X)
    z_out: List[int] = []
    heavy_set = set(heavy)
    for i in range(c):
        if i in heavy_set:
            z_out.extend([0] * sub_size)
        else:
            xi = pow(omega, i, p)
            pval = (-1) % p
            for h in heavy:
                inv_wh = pow(omega, (c - h) % c, p)
                pval = (pval * (1 - inv_wh * xi)) % p
            w_sub = lemma6_witness(p, omega, t, r - 1, children_q[i])
            z_out.extend([(pval * val) % p for val in w_sub])
    return z_out


def sample_codeword(rng: random.Random, p: int, omega: int, t: int, r: int, root_sum: int) -> List[int]:
    """Uniformly sample x in L(r) with v_root(x) == root_sum mod p."""
    c = p - 1
    if r == 0:
        return [root_sum % p]
    # P(0) = -root_sum mod p; choose a_1..a_{t-1} uniformly in F_p
    coeffs = [(-root_sum) % p] + [rng.randrange(p) for _ in range(t - 1)]
    out: List[int] = []
    for i in range(c):
        xi = pow(omega, i, p)
        val = 0
        xp = 1
        for a in coeffs:
            val = (val + a * xp) % p
            xp = (xp * xi) % p
        out.extend(sample_codeword(rng, p, omega, t, r - 1, val))
    return out


# ---------------------------------------------------------------------------
# Independent 2-way read-only-input TM simulator for M_K (Lemma 4 Phases 1–6)
# ---------------------------------------------------------------------------

class SpaceTM:
    """Strict 2-way read-only binary input tape simulator tracking exact work-tape bits."""

    def __init__(self, bits: str) -> None:
        self.bits = bits
        self.n = len(bits)
        self.head = 0  # bit position in [0..n]; n is right endmarker, -1 is left endmarker
        self.max_bits = 0

    def record_space(self, num_bits: int) -> None:
        if num_bits > self.max_bits:
            self.max_bits = num_bits

    def read_sym(self) -> Optional[str]:
        """Read 2-bit symbol at current head (even alignment). Return None for endmarker, 'ODD' if 1 bit left."""
        if self.head == self.n:
            return None
        if self.head < 0:
            return "LEFT"
        if self.head == self.n - 1:
            return "ODD"
        pair = self.bits[self.head : self.head + 2]
        return {"00": "0", "01": "1", "10": "#", "11": "$"}[pair]

    def step_right(self, k: int = 1) -> None:
        self.head += 2 * k
        assert self.head <= self.n + 2

    def step_left(self, k: int = 1) -> None:
        self.head -= 2 * k
        assert self.head >= -2


def run_mk(bits: str, k_const: int) -> Tuple[bool, int, str]:
    """Run Phases 1-6 verbatim from COUNTEREXAMPLE.md Lemma 4.
    Returns (accepted, max_work_bits, reason).
    """
    tm = SpaceTM(bits)

    def bits_for(x: int) -> int:
        return max(1, x.bit_length())

    # Phase 1: Incremental counter prefix verification
    r = 1
    tm.head = 0
    while True:
        # Track active registers r, cnt, z, b
        tm.record_space(4 * bits_for(r) + 4)
        # First block must be 0^r followed by '#'
        for _cnt in range(r):
            s = tm.read_sym()
            if s != "0":
                return False, tm.max_bits, "p1_init_zero"
            tm.step_right()
        s = tm.read_sym()
        if s != "#":
            return False, tm.max_bits, "p1_init_hash"

        while True:
            # Head is on '#' separating verified r-sym block u (left) from v (right)
            # Walk left at most r syms to count trailing '1's in u
            z = 0
            for _step in range(r):
                tm.step_left()
                su = tm.read_sym()
                if su == "1":
                    z += 1
                else:
                    tm.step_right()
                    break
            tm.step_right(z)
            assert tm.read_sym() == "#"
            if z == r:
                return False, tm.max_bits, "p1_all_ones_before_hash"

            # Verify v has exact length r over {0,1} followed by '#' or '$'
            tm.step_right()
            for _cnt in range(r):
                sv = tm.read_sym()
                if sv not in ("0", "1"):
                    return False, tm.max_bits, "p1_v_sym"
                tm.step_right()
            delim = tm.read_sym()
            if delim not in ("#", "$"):
                return False, tm.max_bits, "p1_v_delim"
            tm.step_left(r + 1)
            assert tm.read_sym() == "#"

            # Verify carry rule for b = 1..r from the right
            for b in range(1, r + 1):
                tm.step_left(b)
                ub = tm.read_sym()
                tm.step_right(b)
                tm.step_right(r + 1 - b)
                vb = tm.read_sym()
                tm.step_left(r + 1 - b)
                if b <= z:
                    exp_v = "0"
                elif b == z + 1:
                    exp_v = "1"
                else:
                    exp_v = str(ub)
                if vb != exp_v:
                    return False, tm.max_bits, "p1_carry"

            # Advance r + 1 to delimiter after v
            tm.step_right(r + 1)
            delim = tm.read_sym()
            if delim == "#":
                continue
            assert delim == "$"
            # Verify v == 1^r
            for _step in range(r):
                tm.step_left()
                if tm.read_sym() != "1":
                    return False, tm.max_bits, "p1_dollar_not_all_ones"
            tm.step_right(r)
            assert tm.read_sym() == "$"
            tm.step_right()
            nxt = tm.read_sym()
            if nxt == "$":
                if r < 2:
                    return False, tm.max_bits, "p1_r_lt_2"
                d = r
                tm.step_right()
                break
            r += 1
            break
        else:
            continue
        if nxt == "$":
            break

    # Phase 2: Parameter computation
    t = d ** k_const
    p = smallest_prime_ge(4 * (d ** (k_const + 1)) + 1)
    c = p - 1
    omega = smallest_prim_root(p)
    m = ceil_log2(p)
    q = 1 << m
    l_del = ceil_log2(d + 1)
    tm.record_space(4 * bits_for(p * p) + 4 * bits_for(d) + 4 * bits_for(q))

    def read_delim() -> Optional[int]:
        if tm.read_sym() != "#":
            return None
        tm.step_right()
        val = 0
        for _ in range(l_del):
            sy = tm.read_sym()
            if sy not in ("0", "1"):
                return None
            val = (val << 1) | (1 if sy == "1" else 0)
            tm.step_right()
        if tm.read_sym() != "#":
            return None
        tm.step_right()
        if val > d:
            return None
        return val

    def rewind_to_t() -> None:
        tm.step_left()
        while tm.read_sym() != "$":
            tm.step_left()
        tm.step_right()

    def decode_leaf_and_advance() -> Optional[int]:
        val = 0
        next_p2 = 1
        b = 0
        for u in range(q):
            sy = tm.read_sym()
            if sy not in ("0", "1"):
                return None
            if u == next_p2:
                if sy == "1":
                    val |= (1 << b)
                next_p2 <<= 1
                b += 1
            tm.step_right()
        if val >= p:
            return None
        return val

    # Phase 3: Format, absence of '$', and Hadamard leaf check
    opening = read_delim()
    if opening != d:
        return False, tm.max_bits, "p3_open"
    while True:
        # Read & verify one leaf
        val = 0
        next_p2 = 1
        b = 0
        for u in range(q):
            sy = tm.read_sym()
            if sy not in ("0", "1"):
                return False, tm.max_bits, "p3_leaf_sym"
            if u == next_p2:
                if sy == "1":
                    val |= (1 << b)
                next_p2 <<= 1
                b += 1
            tm.step_right()
        if val >= p:
            return False, tm.max_bits, "p3_val_ge_p"
        tm.step_left(q)
        for u in range(q):
            sy = tm.read_sym()
            exp = "1" if ((val & u).bit_count() & 1) else "0"
            if sy != exp:
                return False, tm.max_bits, "p3_hadamard"
            tm.step_right()
        s = read_delim()
        if s is None:
            return False, tm.max_bits, "p3_delim"
        if s == d:
            if tm.read_sym() is not None:
                return False, tm.max_bits, "p3_trailing"
            break

    # Phase 4: Exact tree skeleton verification
    for rh in range(1, d + 1):
        rewind_to_t()
        assert read_delim() == d
        child_delims = 0
        while True:
            tm.step_right(q)
            s = read_delim()
            assert s is not None
            if s == rh - 1:
                child_delims += 1
                if child_delims > c - 1:
                    return False, tm.max_bits, "p4_too_many_children"
            elif s >= rh:
                if child_delims != c - 1:
                    return False, tm.max_bits, "p4_wrong_child_count"
                child_delims = 0
                if s == d:
                    break

    # Phase 5: Reed-Solomon parity checks at every height
    for rh in range(1, d + 1):
        for j in range(1, c - t + 1):
            rewind_to_t()
            assert read_delim() == d
            step = pow(omega, j, p)
            weight = 1
            acc = 0
            while True:
                val = decode_leaf_and_advance()
                assert val is not None
                acc = (acc + weight * val) % p
                s = read_delim()
                assert s is not None
                if s < rh - 1:
                    pass
                elif s == rh - 1:
                    weight = (weight * step) % p
                else:
                    if acc != 0:
                        return False, tm.max_bits, f"p5_rs_h{rh}_j{j}"
                    weight = 1
                    acc = 0
                    if s == d:
                        break

    # Phase 6: Root sum check
    rewind_to_t()
    assert read_delim() == d
    tot = 0
    while True:
        val = decode_leaf_and_advance()
        assert val is not None
        tot = (tot + val) % p
        s = read_delim()
        assert s is not None
        if s == d:
            break
    if tot != 0:
        return False, tm.max_bits, "p6_root_sum"
    return True, tm.max_bits, "accept"


# ---------------------------------------------------------------------------
# Verification Suites
# ---------------------------------------------------------------------------

def run_all() -> None:
    print("[1/6] Checking Lemmas 1, 5 & 7 exact rational bounds (K=1..3, d=2..25)...")
    b_checks = 0
    for k_const in (1, 2, 3):
        prev_n = 0
        for d in range(2, 26):
            t, p, c, omega, m, q, l_del, n_len = params(k_const, d)
            assert is_prime(p)
            assert 4 * (d ** (k_const + 1)) + 1 <= p < 8 * (d ** (k_const + 1))
            assert p <= q < 2 * p < 16 * (d ** (k_const + 1))
            assert c >= 4 * d * t
            assert n_len > prev_n
            prev_n = n_len
            if d <= 6:
                assert len(build_counter_prefix(d)) == d * (1 << (d + 1)) + 1
            # Exact Lemma 5 Fraction check
            c_pow = c ** d
            ratio = Fraction(q * ((c - t + 1) ** d), 2 * n_len)
            assert ratio > Fraction(3, 20) > Fraction(1, 8)
            # Check intermediate alpha(d) bounds
            alpha_1 = Fraction((c_pow + 1) * (l_del + 2), c_pow * q)
            alpha_2 = Fraction(d * (1 << (d + 1)) + 1, c_pow * q)
            assert alpha_1 < Fraction(1, 5)
            assert alpha_2 <= Fraction(1, 256)
            assert alpha_1 + alpha_2 < Fraction(1, 4)
            # Check Lemma 7 bound
            assert n_len < (1 << (3 * d + 6)) * (d ** ((k_const + 1) * (d + 1)))
            b_checks += 1
    print(f"      PASS: {b_checks} exact (K, d) parameter/monotonicity/distance checks.")

    print("[2/6] Checking Lemma 2 DFT parity check == RS[c, t]_p & sum == -P(0)...")
    l2_checks = 0
    for p, t in ((5, 2), (7, 3), (11, 4), (17, 2)):
        c = p - 1
        om = smallest_prim_root(p)
        # Verify geometric sum
        for r in range(0, 2 * c + 1):
            gs = sum(pow(om, i * r, p) for i in range(c)) % p
            assert gs == ((p - 1) if (r % c == 0) else 0)
        # Verify all codewords generated by degree < t polynomials pass DFT & sum == -P(0)
        if p ** t <= 500:
            code = set()
            for coeffs in itertools.product(range(p), repeat=t):
                v = tuple(sum(coeffs[e] * pow(om, i * e, p) for e in range(t)) % p for i in range(c))
                assert in_rs_code_dft(v, p, om, t)
                assert sum(v) % p == (-coeffs[0]) % p
                code.add(v)
            assert len(code) == p ** t
            # Check ALL p^c vectors when small!
            if p ** c <= 2000:
                cnt_ker = 0
                for v in itertools.product(range(p), repeat=c):
                    in_k = in_rs_code_dft(v, p, om, t)
                    assert in_k == (v in code)
                    if in_k:
                        cnt_ker += 1
                assert cnt_ker == p ** t
        # Also verify exact primal min weight & dual coset weight on (p=5, t=2, d=2)
        if (p, t) == (5, 2):
            rng = random.Random(20261212)
            min_primal = 100
            for _ in range(400):
                z = sample_codeword(rng, 5, om, 2, 2, 1)
                ok, rs = in_tree_code(z, 5, om, 2, 2)
                assert ok and rs == 1
                wt = sum(1 for v in z if v != 0)
                assert wt >= (4 - 2 + 1) ** 2  # = 9
                if wt < min_primal:
                    min_primal = wt
            assert min_primal == 9  # tight!
        l2_checks += 1
    print(f"      PASS: {l2_checks} exact DFT/RS/sum checks (incl. tight primal weight 9 on (5,2,2)).")

    print("[3/6] Checking Lemma 3 tree skeleton uniqueness exhaustively...")
    sk_checks = 0
    for c, d in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2)):
        # Recursively enumerate sequences (s_0=d, s_1, ..., s_L=d) satisfying (a) & (b)
        def gen_valid(cur_d: int) -> List[Tuple[int, ...]]:
            if cur_d == 0:
                return [(0,)]
            sub = gen_valid(cur_d - 1)
            assert len(sub) == 1
            inner = sub[0]
            # Must glue c copies of inner separated by (cur_d - 1), endpoints set to cur_d!
            mid = inner[1:-1]
            seq = [cur_d]
            for i in range(c):
                seq.extend(mid)
                seq.append((cur_d - 1) if i < c - 1 else cur_d)
            return [tuple(seq)]

        # Also brute-force check all sequences of length <= c^d + 2 for small (c, d)
        def obeys_ab(seq: Sequence[int]) -> bool:
            L = len(seq) - 1
            if L < 1 or seq[0] != d or seq[L] != d:
                return False
            if any(seq[i] >= d for i in range(1, L)):
                return False
            for r in range(1, d + 1):
                big = [i for i in range(L + 1) if seq[i] >= r]
                for a, b in zip(big, big[1:]):
                    cnt = sum(1 for i in range(a + 1, b) if seq[i] == r - 1)
                    if cnt != c - 1:
                        return False
            return True

        expected = (d,) + tuple(nu_c(ell, c) for ell in range(1, c ** d)) + (d,)
        assert obeys_ab(expected)
        assert gen_valid(d) == [expected]
        if (c, d) in ((2, 1), (2, 2), (3, 1)):
            for L in range(1, c ** d + 3):
                for inner in itertools.product(range(d), repeat=L - 1):
                    seq = (d,) + inner + (d,)
                    if obeys_ab(seq):
                        assert seq == expected
                        sk_checks += 1
        sk_checks += 1
    print(f"      PASS: {sk_checks} skeleton uniqueness checks.")

    print("[4/6] Checking Lemma 5 exact binary Hadamard distance...")
    h_checks = 0
    for m in (2, 3, 4, 5):
        q = 1 << m
        codes = [gamma_to_bits(hadamard(a, m)) for a in range(q)]
        for a in range(q):
            for b in range(a + 1, q):
                dist = sum(1 for x, y in zip(codes[a], codes[b]) if x != y)
                assert dist == q // 2
                h_checks += 1
    print(f"      PASS: {h_checks} pairwise binary Hadamard distances equal q/2.")

    print("[5/6] Checking Lemma 6 heavy-child witness + exact 0-TV adaptive bijection...")
    rng = random.Random(20261213)
    w_checks = 0
    # Exhaustive C(16, 3) = 560 subsets on (p=5, t=2, d=2)
    om5 = smallest_prim_root(5)
    for combo in itertools.combinations(range(16), 3):
        qs = set(combo)
        z = lemma6_witness(5, om5, 2, 2, qs)
        ok, rs = in_tree_code(z, 5, om5, 2, 2)
        assert ok and rs == 1
        assert all(z[ell] == 0 for ell in qs)
        w_checks += 1

    # Random + adversarial on (5,3,2), (5,2,3), (7,3,2), and actual K=1,d=2 (17,2,2)
    for p, t, d in ((5, 3, 2), (5, 2, 3), (7, 3, 2), (17, 2, 2)):
        c = p - 1
        om = smallest_prim_root(p)
        qsz = (t ** d) - 1
        n_leaves = c ** d
        # Adversarial: concentrate inside first child
        adv = set(range(qsz))
        z = lemma6_witness(p, om, t, d, adv)
        ok, rs = in_tree_code(z, p, om, t, d)
        assert ok and rs == 1 and all(z[e] == 0 for e in adv)
        w_checks += 1
        for _ in range(100):
            qs = set(rng.sample(range(n_leaves), qsz))
            z = lemma6_witness(p, om, t, d, qs)
            ok, rs = in_tree_code(z, p, om, t, d)
            assert ok and rs == 1 and all(z[e] == 0 for e in qs)
            w_checks += 1

    # Verify exact 0 TV distance on ALL 5^5 = 3,125 codewords of L_0(2) vs L_1(2) for (5, 2, 2)
    # under a non-trivial 3-query adaptive decision tree!
    l0_all: List[Tuple[int, ...]] = []
    for a0 in [0]:
        for c_root in itertools.product(range(5), repeat=1):
            p_root = [0] + list(c_root)
            s_children = [sum(p_root[e] * pow(om5, i * e, 5) for e in range(2)) % 5 for i in range(4)]
            # For each child, root sum = s_children[i], free coeff in F_5
            child_opts = []
            for sc in s_children:
                opts = []
                for ac in range(5):
                    p_ch = [(-sc) % 5, ac]
                    opts.append(tuple(sum(p_ch[e] * pow(om5, i * e, 5) for e in range(2)) % 5 for i in range(4)))
                child_opts.append(opts)
            for prod_c in itertools.product(*child_opts):
                l0_all.append(prod_c[0] + prod_c[1] + prod_c[2] + prod_c[3])
    assert len(l0_all) == 5 ** 5
    z_shift = lemma6_witness(5, om5, 2, 2, set())
    l1_all = [tuple((x[i] + z_shift[i]) % 5 for i in range(16)) for x in l0_all]
    for x in l0_all:
        assert in_tree_code(x, 5, om5, 2, 2) == (True, 0)
    for y in l1_all:
        assert in_tree_code(y, 5, om5, 2, 2) == (True, 1)

    def adaptive_3query(vec: Tuple[int, ...]) -> Tuple[int, int, int]:
        q1 = 0
        v1 = vec[q1]
        q2 = (v1 * 3 + 1) % 16
        v2 = vec[q2]
        q3 = (v1 + 2 * v2 + 5) % 16
        v3 = vec[q3]
        return (v1, v2, v3)

    dist0: Dict[Tuple[int, int, int], int] = {}
    dist1: Dict[Tuple[int, int, int], int] = {}
    for x in l0_all:
        tr = adaptive_3query(x)
        dist0[tr] = dist0.get(tr, 0) + 1
    for y in l1_all:
        tr = adaptive_3query(y)
        dist1[tr] = dist1.get(tr, 0) + 1
    assert dist0 == dist1, "Adaptive 3-query distributions differed on L_0(2) vs L_1(2)!"
    print(f"      PASS: {w_checks} witness checks (incl. 560/560 exhaustive) + exact 0-TV on all 3,125 codewords.")

    print("[6/6] Running independent 2-way TM simulator M_1 on N_1(2) = 18,474-bit inputs...")
    t, p, c, omega, m, q, l_del, n_len = params(1, 2)
    assert (t, p, c, m, q, l_del, n_len) == (2, 17, 16, 5, 32, 2, 18474)
    # Construct nontrivial YES word in L_0(2) and NO word in L_1(2)
    x_yes = sample_codeword(rng, p, omega, t, 2, 0)
    assert any(v != 0 for v in x_yes)
    assert in_tree_code(x_yes, p, omega, t, 2) == (True, 0)
    y_no = [(x_yes[i] + lemma6_witness(p, omega, t, 2, {0, 1, 2})[i]) % p for i in range(c ** 2)]
    assert in_tree_code(y_no, p, omega, t, 2) == (True, 1)

    b_yes = encode_full_bits(x_yes, 1, 2)
    b_no = encode_full_bits(y_no, 1, 2)
    assert len(b_yes) == 18474 and len(b_no) == 18474

    acc, sp_y, rsn = run_mk(b_yes, 1)
    assert acc is True and rsn == "accept", f"YES rejected: {rsn}"
    acc, sp_n, rsn = run_mk(b_no, 1)
    assert acc is False and rsn == "p6_root_sum", f"NO wrong reason: {acc} {rsn}"

    # Zero codeword YES
    b_zero = encode_full_bits([0] * (c ** 2), 1, 2)
    assert run_mk(b_zero, 1)[0] is True

    # Adversarial malformed inputs
    # (1) Violate height-1 RS check while preserving root sum 0 (add +1 to leaf 0, -1 to leaf 1)
    x_bad_h1 = x_yes[:]
    x_bad_h1[0] = (x_bad_h1[0] + 1) % p
    x_bad_h1[1] = (x_bad_h1[1] - 1) % p
    assert in_tree_code(x_bad_h1, p, omega, t, 2)[0] is False
    acc, _, rsn = run_mk(encode_full_bits(x_bad_h1, 1, 2), 1)
    assert acc is False and rsn.startswith("p5_rs_h1"), f"bad_h1: {acc} {rsn}"

    # (2) Violate height-2 RS check while keeping ALL height-1 blocks valid and root sum 0!
    # Add valid height-1 codeword w0 (sum +1) to child 0 and -w0 (sum -1) to child 1:
    # child sums delta = (+1, -1, 0, ..., 0) -> NOT in RS[16, 2]!
    w0 = lemma6_witness(p, omega, t, 1, set())
    x_bad_h2 = x_yes[:]
    for i in range(c):
        x_bad_h2[i] = (x_bad_h2[i] + w0[i]) % p
        x_bad_h2[c + i] = (x_bad_h2[c + i] - w0[i]) % p
    acc, _, rsn = run_mk(encode_full_bits(x_bad_h2, 1, 2), 1)
    assert acc is False and rsn.startswith("p5_rs_h2"), f"bad_h2: {acc} {rsn}"

    # (3) Flip 1 non-power-of-2 bit inside first Hadamard leaf
    p_len_bits = 2 * (2 * (1 << 3) + 1)
    pos_flip = p_len_bits + 2 * (l_del + 2) + 2 * 3 + 1  # u=3 (not power of 2), low bit of 2-bit symbol
    b_bad_had = b_yes[:pos_flip] + ("0" if b_yes[pos_flip] == "1" else "1") + b_yes[pos_flip + 1 :]
    acc, _, rsn = run_mk(b_bad_had, 1)
    assert acc is False and rsn == "p3_hadamard", f"bad_had: {acc} {rsn}"

    # (4) Inject '$' inside T
    b_dollar = b_yes[:pos_flip - 1] + "11" + b_yes[pos_flip + 1 :]
    assert run_mk(b_dollar, 1)[0] is False

    # (5) Odd length, short strings, B_1$$ (r=1 < 2), trailing bits, bad counter, bad skeleton
    assert run_mk(b_yes[:-1], 1)[0] is False
    assert run_mk("", 1)[0] is False
    assert run_mk("0", 1)[0] is False
    assert run_mk("0010", 1)[0] is False
    assert run_mk(gamma_to_bits("0#1$$"), 1)[0] is False
    assert run_mk(b_yes + "00", 1)[0] is False
    assert run_mk(gamma_to_bits("0#1$00#10#01#11$$") + b_yes[p_len_bits:], 1)[0] is False
    # Wrong skeleton: replace first Del(0) with Del(1)
    del1_pos = p_len_bits + 2 * (l_del + 2) + 2 * q
    b_bad_skel = b_yes[:del1_pos] + gamma_to_bits(del_str(1, l_del)) + b_yes[del1_pos + 2 * (l_del + 2) :]
    acc, _, rsn = run_mk(b_bad_skel, 1)
    assert acc is False and rsn.startswith("p4_"), f"bad_skel: {acc} {rsn}"
    # Value >= p inside leaf (set bits for 17 = 16 + 1, i.e., val = 17 >= 17)
    g_bad_val = build_counter_prefix(2) + del_str(2, l_del) + hadamard(17, m) + encode_tree_gamma(x_yes, c, 2, m, l_del)[l_del + 2 + q :]
    acc, _, rsn = run_mk(gamma_to_bits(g_bad_val), 1)
    assert acc is False and rsn == "p3_val_ge_p", f"bad_val: {acc} {rsn}"
    # Missing trailing '$' (single '$')
    assert run_mk(b_yes[: p_len_bits - 2] + b_yes[p_len_bits:], 1)[0] is False

    print(f"      PASS: M_1 accepted YES/zero & rejected NO + 14 adversarial inputs (work_bits={sp_y}).")
    print("PASS")


if __name__ == "__main__":
    run_all()
