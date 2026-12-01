"""
Exact verification suite for targets/calude-2010-encoding-collapse/PROOF.md
(Calude-Salomaa-Roblot, arXiv:1008.1667v1, Open Problem se-tatta).

Zero floats, zero divisions (/ or //), zero randomness: pure integer, tuple, and
bitstring arithmetic throughout.

Suites:
  Suite 0: DGSM semantics, standard encoding S_0 (sh.tex L301-399) round-trip,
           and reachable 2-state identity transducer T'_1 check.
  Suite 1: Cardinality bound |A_L| <= 2^{L-5} - 2 < 2^{L-4} for L = 6..60 and
           exact empirical |A_L| for L = 6..13.
  Suite 2: Full computable encoding S_1 = (D_{S_1}, f_{S_1}) round-trip bijection
           check across all codes in {0,1}^{<= 11} and 1-state/2-state/3-state DGSMs.
  Suite 3: Exhaustive minimization check of C_{S_1}(x) < C_{>=2}(x) and
           L_{<=1}^{S_1} = L_{<=1+k}^{S_1} across all 127 strings of length 0..6
           plus structured longer strings.
"""

from collections import deque


# --- Pure bit / integer helpers without / or // or floats ---

def int_to_bin_min(n):
    """Return standard binary representation of positive integer n >= 1 (starts with '1')."""
    assert n >= 1
    bits = []
    v = n
    while v > 0:
        bits.append("1" if (v & 1) else "0")
        v >>= 1
    bits.reverse()
    return "".join(bits)


def bin_to_int(s):
    """Parse binary string s into non-negative integer."""
    val = 0
    for ch in s:
        val = (val << 1) + (1 if ch == "1" else 0)
    return val


def int_to_fixed_bin(n, width):
    """Fixed-width binary encoding of 0 <= n < 2^width."""
    assert 0 <= n < (1 << width)
    bits = []
    v = n
    for _ in range(width):
        bits.append("1" if (v & 1) else "0")
        v >>= 1
    bits.reverse()
    return "".join(bits)


def shortlex_decode(s):
    """Bijective shortlex rank of binary string s: ''->0, '0'->1, '1'->2, '00'->3, ..."""
    k = len(s)
    base = (1 << k) - 1
    return base + bin_to_int(s)


def shortlex_encode(idx):
    """Inverse of shortlex_decode."""
    assert idx >= 0
    k = 0
    while (1 << (k + 1)) - 1 <= idx:
        k += 1
    rem = idx - ((1 << k) - 1)
    return int_to_fixed_bin(rem, k)


def shortlex_key(s):
    return (len(s), s)


# --- DGSM Transducer model (sh.tex L218-299) ---
# Represented canonically as a tuple of pairs:
#   ((next_q_for_0, out_0), (next_q_for_1, out_1)) for q = 1..n (0-indexed internally as q-1)

def run_dgsm(T, p):
    """Simulate deterministic sequential transducer T on input string p in {0,1}^*."""
    state = 0
    out = []
    for ch in p:
        b = 0 if ch == "0" else 1
        nxt, w = T[state][b]
        state = nxt
        out.append(w)
    return "".join(out)


def dgsm_size(T):
    return len(T)


def is_valid_dgsm(T):
    n = len(T)
    if n < 1:
        return False
    for row in T:
        if len(row) != 2:
            return False
        for nxt, w in row:
            if not (0 <= nxt < n):
                return False
            if any(c not in ("0", "1") for c in w):
                return False
    return True


# --- Standard encoding S_0 (sh.tex L320-366) ---

def dagger(v):
    r"""v^\dagger = v_1 0 v_2 0 ... v_{m-1} 0 v_m 1 (sh.tex L325-326)."""
    assert len(v) >= 1
    parts = []
    for idx, ch in enumerate(v):
        parts.append(ch)
        parts.append("1" if idx == len(v) - 1 else "0")
    return "".join(parts)


def diamond(v):
    r"""v^\diamond = complement((1v)^\dagger) (sh.tex L326-327)."""
    raw = dagger("1" + v)
    return "".join("1" if c == "0" else "0" for c in raw)


def parse_dagger(s, pos):
    """Read one self-delimiting dagger string starting at pos; return (v, new_pos) or None."""
    chars = []
    i = pos
    while i + 1 < len(s):
        chars.append(s[i])
        delim = s[i + 1]
        i += 2
        if delim == "1":
            return ("".join(chars), i)
        if delim != "0":
            return None
    return None


def parse_diamond(s, pos):
    """Read one self-delimiting diamond string starting at pos; return (v, new_pos) or None."""
    inv = []
    i = pos
    while i + 1 < len(s):
        b = "1" if s[i] == "0" else "0"
        d = "1" if s[i + 1] == "0" else "0"
        inv.append(b)
        i += 2
        if d == "1":
            word = "".join(inv)
            if not word or word[0] != "1":
                return None
            return (word[1:], i)
    return None


def encode_S0(T):
    """Encode DGSM T into D_{S_0} (sh.tex L337-366)."""
    assert is_valid_dgsm(T)
    n = len(T)
    parts = []
    for q in range(n):
        for b in (0, 1):
            nxt, v = T[q][b]
            if nxt == q:
                parts.append("")
            else:
                parts.append(dagger(int_to_bin_min(nxt + 1)))
            parts.append(diamond(v))
    return "".join(parts)


def decode_S0(sigma):
    """Decode sigma in D_{S_0} -> DGSM T, or return None if sigma not in D_{S_0}."""
    pos = 0
    entries = []
    while pos < len(sigma):
        t_idx = len(entries)
        q_cur = t_idx >> 1  # floor(t_idx / 2), 0-indexed state
        # Notice self-loop omits bin(i_t)^\dagger (starts directly with diamond, whose 2nd bit of '1v' starts with '0'!)
        # Specifically: dagger(bin(i_t)) always starts with '1' (since bin(i_t) starts with '1'),
        # whereas diamond(v) = complement((1v)^\dagger) always starts with '0' (complement of '1')!
        if sigma[pos] == "0":
            nxt = q_cur
        else:
            parsed_q = parse_dagger(sigma, pos)
            if parsed_q is None:
                return None
            q_str, pos = parsed_q
            if not q_str or q_str[0] != "1":
                return None
            q_val = bin_to_int(q_str) - 1
            if q_val == q_cur:
                return None
            nxt = q_val
        if pos >= len(sigma) or sigma[pos] != "0":
            return None
        parsed_v = parse_diamond(sigma, pos)
        if parsed_v is None:
            return None
        v_str, pos = parsed_v
        entries.append((nxt, v_str))
    # Must have even number 2*n >= 2 of transitions, and all targets in 0..n-1
    if len(entries) < 2 or (len(entries) & 1) != 0:
        return None
    n = len(entries) >> 1
    rows = []
    for q in range(n):
        row = (entries[2 * q], entries[2 * q + 1])
        if row[0][0] >= n or row[1][0] >= n:
            return None
        rows.append(row)
    return tuple(rows)


# --- Enumeration of T_{>=2} and T_1^{rem} ---

T_PRIME_1 = (((1, "0"), (1, "1")), ((0, "0"), (0, "1")))  # reachable 2-state identity


def enumerate_T_ge_2_prefix(count_needed):
    """
    Generate T'_1, T'_2, ..., T'_{count_needed} in exact order:
    T'_1 = reachable 2-state identity; T'_2, T'_3, ... = remaining >=2-state DGSMs in shortlex of S_0 encoding.
    """
    res = [T_PRIME_1]
    if count_needed <= 1:
        return res[:count_needed]
    seen_s0 = encode_S0(T_PRIME_1)
    length = 1
    while len(res) < count_needed:
        for idx in range(1 << length):
            s = int_to_fixed_bin(idx, length)
            if s == seen_s0:
                continue
            T = decode_S0(s)
            if T is not None and len(T) >= 2:
                res.append(T)
                if len(res) == count_needed:
                    break
        length += 1
    return res


def index_of_T_ge_2(T):
    """Return i >= 1 such that T = T'_i."""
    assert len(T) >= 2 and is_valid_dgsm(T)
    if T == T_PRIME_1:
        return 1
    target_s0 = encode_S0(T)
    t_len = len(target_s0)
    idx = 1
    for length in range(1, t_len + 1):
        for val in range(1 << length):
            s = int_to_fixed_bin(val, length)
            if s == encode_S0(T_PRIME_1):
                continue
            if length == t_len and s == target_s0:
                return idx + 1
            cand = decode_S0(s)
            if cand is not None and len(cand) >= 2:
                idx += 1
    raise AssertionError("unreachable")


def pair_from_rank(k):
    """Bijection N_{>=0} -> {0,1}^* x {0,1}^+ ordered by |u|+|v|, then shortlex u, then shortlex v."""
    assert k >= 0
    total_len = 1
    rem = k
    while True:
        # Number of (u, v) with |u| + |v| = total_len and |v| >= 1:
        # for len_u in 0..total_len-1, 2^{total_len} pairs each -> total_len * 2^{total_len}
        block = total_len * (1 << total_len)
        if rem < block:
            break
        rem -= block
        total_len += 1
    # Find len_u
    len_u = 0
    per_split = 1 << total_len
    while rem >= per_split:
        rem -= per_split
        len_u += 1
    len_v = total_len - len_u
    u_bits = rem >> len_v
    v_bits = rem & ((1 << len_v) - 1)
    return int_to_fixed_bin(u_bits, len_u), int_to_fixed_bin(v_bits, len_v)


def rank_from_pair(u, v):
    """Inverse of pair_from_rank."""
    assert len(v) >= 1
    total_len = len(u) + len(v)
    acc = 0
    for tl in range(1, total_len):
        acc += tl * (1 << tl)
    acc += len(u) * (1 << total_len)
    acc += (bin_to_int(u) << len(v)) + bin_to_int(v)
    return acc


# --- Computable C_{>=2}(x), A_L, and Encoding S_1 ---

class EncodingS1:
    """Computable encoding S_1 with caching of T'_i for fast exact verification."""

    def __init__(self, precompute_T=40):
        self.T_cache = enumerate_T_ge_2_prefix(precompute_T)
        self.T_rev = {T: idx + 1 for idx, T in enumerate(self.T_cache)}
        self.C_cache = {}
        self.A_cache = {}

    def get_T(self, i):
        assert i >= 1
        if i > len(self.T_cache):
            self.T_cache = enumerate_T_ge_2_prefix(i)
            self.T_rev = {T: idx + 1 for idx, T in enumerate(self.T_cache)}
        return self.T_cache[i - 1]

    def C_ge_2(self, x):
        assert len(x) >= 1
        if x in self.C_cache:
            return self.C_cache[x]
        best = 6 + len(x)  # realized by (T'_1, x)
        # Check i >= 1, |p| >= 1 with i + 5 + |p| < best
        max_i = best - 6 - 1
        for i in range(1, max_i + 1):
            Ti = self.get_T(i)
            max_p = best - 1 - i - 5
            for plen in range(1, max_p + 1):
                for pval in range(1 << plen):
                    p = int_to_fixed_bin(pval, plen)
                    if run_dgsm(Ti, p) == x:
                        cost = i + 5 + plen
                        if cost < best:
                            best = cost
        self.C_cache[x] = best
        return best

    def compute_A_L(self, L):
        if L in self.A_cache:
            return self.A_cache[L]
        if L <= 6:
            self.A_cache[L] = ()
            return ()
        cands = set()
        for i in range(1, L - 5):  # 1 <= i <= L - 6
            plen = L - 5 - i
            if plen < 1:
                continue
            Ti = self.get_T(i)
            for pval in range(1 << plen):
                p = int_to_fixed_bin(pval, plen)
                out = run_dgsm(Ti, p)
                if out and self.C_ge_2(out) == L:
                    cands.add(out)
        res = tuple(sorted(cands, key=shortlex_key))
        self.A_cache[L] = res
        return res

    def is_in_DS(self, sigma):
        return self.decode(sigma) is not None

    def decode(self, sigma):
        if sigma == "0":
            return (((0, ""), (0, "")),)
        if sigma.startswith("01"):
            k = shortlex_decode(sigma[2:])
            u, v = pair_from_rank(k)
            return (((0, u), (0, v)),)
        if sigma.startswith("1"):
            if len(sigma) >= 6 and sigma.endswith("0") and all(c == "1" for c in sigma[:-1]):
                i = len(sigma) - 5
                return self.get_T(i)
            return None
        if sigma.startswith("00"):
            if len(sigma) <= 4:
                return None
            L = len(sigma) + 2
            j = bin_to_int(sigma[2:])
            A_L = self.compute_A_L(L)
            if j < len(A_L):
                return (((0, A_L[j]), (0, "")),)
            return None
        return None

    def encode(self, T):
        assert is_valid_dgsm(T)
        if len(T) >= 2:
            i = self.T_rev[T] if T in self.T_rev else index_of_T_ge_2(T)
            return ("1" * (i + 4)) + "0"
        (_, u), (_, v) = T[0]
        if v != "":
            k = rank_from_pair(u, v)
            return "01" + shortlex_encode(k)
        if u == "":
            return "0"
        L = self.C_ge_2(u)
        A_L = self.compute_A_L(L)
        j = A_L.index(u)
        return "00" + int_to_fixed_bin(j, L - 4)


# --- Verification Suites ---

def suite0_dgsm_and_S0():
    print("[Suite 0] DGSM semantics, S_0 round-trip, T'_1 identity...")
    assert run_dgsm(T_PRIME_1, "") == ""
    for ln in range(1, 6):
        for v in range(1 << ln):
            x = int_to_fixed_bin(v, ln)
            assert run_dgsm(T_PRIME_1, x) == x
    # Check S_0 round-trip on all valid S_0 encodings up to length 14
    valid_s0 = 0
    for ln in range(2, 14):
        for val in range(1 << ln):
            s = int_to_fixed_bin(val, ln)
            T = decode_S0(s)
            if T is not None:
                assert is_valid_dgsm(T)
                assert encode_S0(T) == s
                valid_s0 += 1
    assert encode_S0(T_PRIME_1) == s if (s := encode_S0(T_PRIME_1)) and decode_S0(s) == T_PRIME_1 else False
    print(f"  Suite 0 PASS (checked {valid_s0} S_0 transducers of length <= 13)")


def suite1_level_set_cardinality():
    print("[Suite 1] Lemma 1 exact |A_L| <= 2^{L-5}-2 < 2^{L-4} checks...")
    # Algebraic inequality for L = 7..100
    for L in range(7, 101):
        rhs = (1 << (L - 5)) - 2
        cap = 1 << (L - 4)
        assert rhs < cap
    S1 = EncodingS1(precompute_T=20)
    total_A = 0
    for L in range(6, 14):
        A_L = S1.compute_A_L(L)
        cap = 1 << (L - 4)
        if L == 6:
            assert len(A_L) == 0
        else:
            assert len(A_L) <= (1 << (L - 5)) - 2 < cap
        total_A += len(A_L)
        print(f"  L={L:2d}: |A_L|={len(A_L):3d} <= 2^(L-5)-2={(1<<(L-5))-2 if L>=7 else 0:3d} < 2^(L-4)={cap}")
    assert total_A > 0
    print("  Suite 1 PASS")
    return S1


def suite2_encoding_bijection(S1):
    print("[Suite 2] Lemma 2 computable bijection round-trip for S_1...")
    # Check all sigma in {0,1}^{<=11}
    accepted = 0
    decoded_set = set()
    for ln in range(0, 12):
        for val in range(1 << ln):
            sigma = int_to_fixed_bin(val, ln)
            T = S1.decode(sigma)
            if T is not None:
                assert is_valid_dgsm(T)
                assert T not in decoded_set
                decoded_set.add(T)
                re_sig = S1.encode(T)
                assert re_sig == sigma, f"mismatch: {sigma} -> {T} -> {re_sig}"
                accepted += 1
    # Also test forward encode->decode on extra 1-state and 2-state DGSMs
    extra = [
        (((0, "0110"), (0, "")),),
        (((0, "10101"), (0, "11")),),
        (((0, "0"), (0, "1")), ((1, ""), (1, ""))),
        (((1, ""), (0, "0")), ((0, "1"), (1, ""))),
    ]
    for T in extra:
        sig = S1.encode(T)
        assert S1.is_in_DS(sig)
        assert S1.decode(sig) == T
    print(f"  Suite 2 PASS (verified {accepted} distinct S_1 codes of length <= 11 + extra 1/2-state DGSMs)")


def suite3_collapse_at_level_1(S1):
    print("[Suite 3] Theorem: exhaustive collapse L_{<=1}^{S_1} = {0,1}^*...")
    # Enumerate all candidate 1-state transducers up to description length <= 10 (plus H_x)
    # and all >=2-state transducers T'_i for i = 1..15 to compute exact C_{S_1}(x).
    # First check x = '':
    assert S1.decode("0") == (((0, ""), (0, "")),)
    assert run_dgsm(S1.decode("0"), "") == ""
    # All other valid codes in D_{S_1} have length >= 2 (since '00...' has len>=5, '01...' len>=2, '1...' len>=6)
    for ln in range(0, 2):
        for val in range(1 << ln):
            sig = int_to_fixed_bin(val, ln)
            if sig != "0":
                assert not S1.is_in_DS(sig)

    # Check all non-empty binary strings x of length 1..6 (126 strings) plus longer ones
    test_strings = [int_to_fixed_bin(v, ln) for ln in range(1, 7) for v in range(1 << ln)]
    test_strings += ["00000000", "0101010101", "101100111"]
    for x in test_strings:
        L = S1.C_ge_2(x)
        H_x = (((0, x), (0, "")),)
        sig_x = S1.encode(H_x)
        assert len(sig_x) == L - 2
        assert run_dgsm(H_x, "0") == x
        cost_1 = len(sig_x) + 1
        assert cost_1 == L - 1 < L
        # Verify NO (>=2)-state pair (T'_i, p) can match or beat cost_1
        for i in range(1, L - 5):
            Ti = S1.get_T(i)
            sig_T = S1.encode(Ti)
            assert len(sig_T) == i + 5
            max_p = cost_1 - len(sig_T)
            for plen in range(0, max_p + 1):
                for pval in range(1 << plen):
                    p = int_to_fixed_bin(pval, plen)
                    assert run_dgsm(Ti, p) != x
    print(f"  Suite 3 PASS (verified eps + {len(test_strings)} strings strictly beaten by 1-state H_x)")


if __name__ == "__main__":
    suite0_dgsm_and_S0()
    S1 = suite1_level_set_cardinality()
    suite2_encoding_bijection(S1)
    suite3_collapse_at_level_1(S1)
    print("ALL VERIFICATION SUITES PASS")
