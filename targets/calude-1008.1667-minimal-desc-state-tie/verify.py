"""Exact-arithmetic verification for calude-1008.1667-minimal-desc-state-tie.

Verifies Open problem 2 (Section 4, p. 45) of Calude, Salomaa, and Roblot,
arXiv:1008.1667v1 (DCFS 2010, EPTCS 31, pp. 38-47):
  x = 0^6 1^6 (01)^10 has C(x) = 40 under the standard encoding S_0,
  achieved by both a 1-state transducer T_1 and a minimal 2-state transducer T_2.
Hence x in L_{=1} cap L_{exists_min 2}, so L_{=2} != L_{exists_min 2}.

Uses pure integer arithmetic (zero floats, zero '/' or '//').
"""


def ceil_half(t):
    """Exact ceil(t / 2) for positive integer t without division."""
    q, r = divmod(t, 2)
    return q + r


def bin_pos(i):
    """Binary representation of integer i >= 1, always starting with '1'."""
    assert i >= 1
    return format(i, "b")


def dagger(v):
    """v^dagger = v_1 0 v_2 0 ... v_{m-1} 0 v_m 1 (for nonempty v)."""
    assert len(v) >= 1 and set(v).issubset({"0", "1"})
    return "0".join(v) + "1"


def diamond(v):
    """v^diamond = negate((1 v)^dagger)."""
    assert set(v).issubset({"0", "1"})
    raw = dagger("1" + v)
    return "".join("1" if ch == "0" else "0" for ch in raw)


def encode_s0(trans):
    """Encode transducer with states 1..n as S_0 string.

    trans is a list of length 2*n: trans[2*(j-1)+k] = (target_state, output_str).
    """
    assert len(trans) >= 2 and len(trans) % 2 == 0
    n, _ = divmod(len(trans), 2)
    parts = []
    for t, (tgt, out) in enumerate(trans, 1):
        assert 1 <= tgt <= n
        assert set(out).issubset({"0", "1"})
        if tgt != ceil_half(t):
            parts.append(dagger(bin_pos(tgt)))
        parts.append(diamond(out))
    return "".join(parts)


def decode_s0(sigma):
    """Decode a string sigma in D_{S_0} back to its transition list."""
    idx = 0
    m = len(sigma)
    trans = []
    t = 1
    while idx < m:
        if sigma[idx] == "1":
            bits = []
            while True:
                assert idx + 1 < m, "truncated dagger"
                bits.append(sigma[idx])
                flag = sigma[idx + 1]
                idx += 2
                if flag == "1":
                    break
            tgt = int("".join(bits), 2)
            assert tgt != ceil_half(t), "redundant self-loop encoding"
        else:
            tgt = ceil_half(t)
        assert idx < m and sigma[idx] == "0", "expected diamond"
        bits = []
        while True:
            assert idx + 1 < m, "truncated diamond"
            bits.append("1" if sigma[idx] == "0" else "0")
            flag = sigma[idx + 1]
            idx += 2
            if flag == "0":
                break
        assert bits[0] == "1", "invalid diamond header"
        out = "".join(bits[1:])
        trans.append((tgt, out))
        t += 1
    assert len(trans) >= 2 and len(trans) % 2 == 0
    n, _ = divmod(len(trans), 2)
    for tgt, _ in trans:
        assert 1 <= tgt <= n
    return trans


def run_transducer(trans, inp):
    """Run transducer (start state 1) on inp; return (output, used_transitions)."""
    state = 1
    out = []
    used = []
    for ch in inp:
        assert ch in ("0", "1")
        k = 0 if ch == "0" else 1
        t_idx = 2 * (state - 1) + k
        tgt, emit = trans[t_idx]
        used.append(t_idx)
        out.append(emit)
        state = tgt
    return "".join(out), used


def min_enc_for_d(d, sum_len):
    """Exact lower bound 2*sum|u| + 8*max(1, ceil(d/2)) - 4 without division."""
    q, r = divmod(d, 2)
    m = max(1, q + r)
    return 2 * sum_len + 8 * m - 4


def verify_example_3_1():
    """Sanity check against Example 3.1 (Figure 1, p. 41): |sigma_1| = 352."""
    # States: 1=A1, 2=B1, 3=B2, 4=B3, 5=B4, 6=B5, 7=A2, 8=A3, 9=A4, 10=A5, 11=A6, 12=A7
    latta = [
        (2, ""), (1, "1"),
        (4, ""), (3, ""),
        (7, ""), (8, ""),
        (6, ""), (5, ""),
        (9, ""), (10, ""),
        (11, ""), (12, ""),
        (7, "0"), (1, ""),
        (8, "0" * 5), (1, ""),
        (9, "0" * 10), (1, ""),
        (10, "0" * 18), (1, ""),
        (11, "0" * 25), (1, ""),
        (12, "0" * 50), (1, ""),
    ]
    sigma = encode_s0(latta)
    assert len(sigma) == 352, f"expected 352, got {len(sigma)}"
    assert decode_s0(sigma) == latta


def verify_witnesses(x):
    """Verify both minimal descriptions T_1 and T_2 of x and minimality of T_2."""
    t1 = [(1, "0"), (1, "1")]
    sigma1 = encode_s0(t1)
    assert sigma1 == "01100100"
    assert len(sigma1) == 8
    assert decode_s0(sigma1) == t1
    out1, _ = run_transducer(t1, x)
    assert out1 == x
    assert len(sigma1) + len(x) == 40

    t2 = [(1, "00"), (2, ""), (2, "11"), (2, "0101")]
    sigma2 = encode_s0(t2)
    assert sigma2 == "0111101001000101000111011100"
    assert len(sigma2) == 28
    assert decode_s0(sigma2) == t2
    p2 = "000100011111"
    assert len(p2) == 12
    out2, used2 = run_transducer(t2, p2)
    assert out2 == x
    assert set(used2) == {0, 1, 2, 3}, "all 4 transitions of T_2 must be executed"
    assert len(sigma2) + len(p2) == 40

    # Verify T_2 cannot be computed by any 1-state transducer: T_2(10) != T_2(1) + T_2(0)
    o0, _ = run_transducer(t2, "0")
    o1, _ = run_transducer(t2, "1")
    o10, _ = run_transducer(t2, "10")
    assert o0 == "00" and o1 == "" and o10 == "11" and o10 != o1 + o0


def verify_claim_1_inequality(x):
    """Verify g(u, c) = 20*f(u, c) + 7*r_u >= 0 and equality classification on M_-."""
    # Check unique occurrences of 001, 011, 110 and absence of 100
    def all_occ(pat):
        res = []
        for i in range(len(x) - len(pat) + 1):
            if x[i:i + len(pat)] == pat:
                res.append(i)
        return res

    assert all_occ("001") == [4]
    assert all_occ("011") == [5]
    assert all_occ("110") == [10]
    assert all_occ("100") == []

    # Check all substrings u of length >= 2 with max non-overlapping count >= 3
    def max_nonov_in(s, pat):
        cnt = 0
        i = 0
        lp = len(pat)
        while True:
            j = s.find(pat, i)
            if j == -1:
                break
            cnt += 1
            i = j + lp
        return cnt

    r_suffix = x[11:]
    assert len(r_suffix) == 21
    seen = set()
    neg_zero = []
    for i in range(len(x)):
        for length in range(2, len(x) - i + 1):
            u = x[i:i + length]
            if u in seen:
                continue
            seen.add(u)
            mu = max_nonov_in(x, u)
            if mu < 3:
                continue
            if set(u) == {"0"} or set(u) == {"1"}:
                assert (u, mu) in {("00", 3), ("11", 3)}
                assert 2 * length - mu * (length - 1) == 1
                continue
            # Mixed word with mu >= 3 must be alternating of length 2..6
            assert all(u[j] != u[j + 1] for j in range(length - 1))
            assert 2 <= length <= 6
            for c in range(3, mu + 1):
                f = 2 * length - c * (length - 1)
                if u == "01":
                    assert c <= 11
                    r_min = 2 * (c - 1)
                    g = 20 * f + 7 * r_min
                    assert g >= 0
                    if f >= 0:
                        assert g >= 28
                    if g == 0:
                        neg_zero.append((u, c, f, r_min))
                    else:
                        assert g >= 12 or (c == 10 and g == 6 and f == -6 and r_min == 18)
                else:
                    r_min = c * length
                    g = 20 * f + 7 * r_min
                    assert g >= 0
                    if f >= 0:
                        assert g >= 28
                    if g == 0:
                        neg_zero.append((u, c, f, r_min))
                    else:
                        assert g >= 20
    assert sorted(neg_zero) == [
        ("01", 11, -7, 20),
        ("0101", 5, -7, 20),
        ("1010", 5, -7, 20),
    ]


def exhaustive_lb_check(x):
    """Exhaustively enumerate ALL factorizations of x with LB(S, c) <= 40."""
    n = len(x)
    sols_39 = []
    sols_40 = []
    used = {}

    def dfs(pos, k, sum_len, seq):
        d = len(used)
        if pos == n:
            lb = min_enc_for_d(d, sum_len) + k
            if lb <= 39:
                sols_39.append((lb, k, sorted(used.items()), list(seq)))
            elif lb == 40:
                sols_40.append((lb, k, sorted(used.items())))
            return
        if min_enc_for_d(d, sum_len) + k + 1 > 40:
            return
        for u in list(used.keys()):
            if x.startswith(u, pos):
                used[u] += 1
                seq.append(u)
                dfs(pos + len(u), k + 1, sum_len, seq)
                seq.pop()
                used[u] -= 1
        for length in range(1, n - pos + 1):
            u = x[pos:pos + length]
            if u in used:
                continue
            if min_enc_for_d(d + 1, sum_len + length) + k + 1 > 40:
                break
            used[u] = 1
            seq.append(u)
            dfs(pos + length, k + 1, sum_len + length, seq)
            seq.pop()
            del used[u]

    dfs(0, 0, 0, [])
    assert len(sols_39) == 1, f"expected 1 LB<=39 factorization, got {len(sols_39)}"
    lb, k, items, seq = sols_39[0]
    assert lb == 39 and k == 11
    assert items == [("00", 3), ("0101", 5), ("11", 3)]
    assert seq == ["00", "00", "00", "11", "11", "11", "0101", "0101", "0101", "0101", "0101"]

    # Confirm no 2-state transducer can execute seq with 0 epsilon-transitions
    # (unique start state 1 has out-degree 2, while transitions t_A, t_B, t_C must all leave 1)
    assert len(sols_40) == 7, f"expected 7 LB==40 factorizations, got {len(sols_40)}"

    # Directly verify no 2-state transducer whose outputs are a permutation of
    # {"00", "11", "0101", ""} computes x with input length 11 (zero eps transitions)
    outs = ["00", "11", "0101", ""]
    from itertools import permutations, product

    found_39 = False
    for perm in permutations(outs):
        for targets in product((1, 2), repeat=4):
            trans = list(zip(targets, perm))
            # Check encoding size <= 28
            if len(encode_s0(trans)) > 28:
                continue
            # Check if any 11-bit input outputs x
            stack = [(1, 0, "")]
            while stack:
                st, depth, acc = stack.pop()
                if not x.startswith(acc):
                    continue
                if depth == 11:
                    if acc == x:
                        found_39 = True
                    continue
                for b in (0, 1):
                    tgt, emit = trans[2 * (st - 1) + b]
                    stack.append((tgt, depth + 1, acc + emit))
    assert not found_39, "found unexpected 2-state description of size 39!"


def main():
    x = "0" * 6 + "1" * 6 + "01" * 10
    assert len(x) == 32
    verify_example_3_1()
    verify_witnesses(x)
    verify_claim_1_inequality(x)
    exhaustive_lb_check(x)
    print("PASS")


if __name__ == "__main__":
    main()
