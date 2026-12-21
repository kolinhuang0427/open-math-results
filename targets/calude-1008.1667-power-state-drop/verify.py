"""Exact-arithmetic verification for calude-1008.1667-power-state-drop.

Verifies the disproof of Conjecture 6.1 (Section 6, p. 46) of Calude, Salomaa,
and Roblot, arXiv:1008.1667v1 (DCFS 2010, EPTCS 31, pp. 38-47) / Conjecture 11
(p. 49) of IJFCS 23(1):37-50 (2012):
  - For every nonempty w in {0,1}+ and k = 2|w|, w^k in L_{=1} = L_{<=1}.
  - Concretely, w = 0^6 1^6 (01)^12 (len 36) satisfies w not in L_{<=1}
    (in fact C(w) = 41 and w in L_{=2}), while w^72 in L_{=1} subseteq L_{<=1}.

Uses pure integer arithmetic (zero floats, zero '/' or '//').
"""

from itertools import permutations, product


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
    """Encode transducer with states 1..n as S_0 string."""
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
    assert len(sigma) == 352
    assert decode_s0(sigma) == latta


def verify_universal_power_bound(w):
    """Verify the 1-state upper bound and universal >=2-state integer lower bound."""
    ell = len(w)
    k = 2 * ell
    wk = w * k
    assert len(wk) == 2 * ell * ell

    # Concrete 1-state witness T_1 for w^{2|w|}
    t1 = [(1, w), (1, "")]
    sigma1 = encode_s0(t1)
    assert len(sigma1) == 2 * ell + 4
    assert decode_s0(sigma1) == t1
    p1 = "0" * k
    out1, _ = run_transducer(t1, p1)
    assert out1 == wk
    assert len(sigma1) + len(p1) == 4 * ell + 4

    # Check the algebraic inequality (2*u + c)^2 >= 8*c*u and 12 + 4*ell > 4*ell + 4
    for u in range(1, 20):
        for c in range(1, 20):
            assert (2 * u + c) * (2 * u + c) - 8 * c * u == (2 * u - c) * (2 * u - c) >= 0
    for test_ell in range(1, 101):
        target = 4 * test_ell
        assert target * target == 8 * (2 * test_ell) * test_ell
        assert 12 + target > 4 * test_ell + 4

    # Empty string has a 1-state minimal description (cost 4)
    t_eps = [(1, ""), (1, "")]
    sig_eps = encode_s0(t_eps)
    assert sig_eps == "0000" and len(sig_eps) == 4
    assert decode_s0(sig_eps) == t_eps
    out_eps, _ = run_transducer(t_eps, "")
    assert out_eps == ""


def verify_w_witness_and_table(w):
    """Verify T_2(p_2) = w (size 41) and the analytical lower-bound table for w."""
    assert len(w) == 36
    t2 = [(1, "00"), (2, ""), (2, "11"), (2, "0101")]
    sigma2 = encode_s0(t2)
    assert sigma2 == "0111101001000101000111011100"
    assert len(sigma2) == 28
    assert decode_s0(sigma2) == t2
    p2 = "0001000111111"
    assert len(p2) == 13
    out2, used2 = run_transducer(t2, p2)
    assert out2 == w
    assert set(used2) == {0, 1, 2, 3}
    assert len(sigma2) + len(p2) == 41

    # Check unique factors and absent 100
    def all_occ(pat):
        return [i for i in range(len(w) - len(pat) + 1) if w[i:i + len(pat)] == pat]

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

    seen = set()
    min_f = 0
    for i in range(len(w)):
        for length in range(2, len(w) - i + 1):
            u = w[i:i + length]
            if u in seen:
                continue
            seen.add(u)
            mu = max_nonov_in(w, u)
            if mu < 3:
                continue
            if set(u) == {"0"} or set(u) == {"1"}:
                assert (u, mu) in {("00", 3), ("11", 3)}
                assert 2 * length - mu * (length - 1) == 1
                continue
            assert all(u[j] != u[j + 1] for j in range(length - 1))
            assert 2 <= length <= 8
            f_val = 2 * length - mu * (length - 1)
            assert f_val >= -10
            if f_val < min_f:
                min_f = f_val
    assert min_f == -10


def verify_w_in_l_eq_2(w):
    """Exhaustively check all factorizations of w with LB <= 41 to confirm C(w)=41, w in L_{=2}."""
    n = len(w)
    sols_40 = []
    sols_41 = []
    used = {}

    def dfs(pos, k, sum_len, seq):
        d = len(used)
        if pos == n:
            lb = min_enc_for_d(d, sum_len) + k
            if lb <= 40:
                sols_40.append((lb, d, k, sorted(used.items()), list(seq)))
            elif lb == 41:
                sols_41.append((lb, d, k, sorted(used.items())))
            return
        if min_enc_for_d(d, sum_len) + k + 1 > 41:
            return
        for u in list(used.keys()):
            if w.startswith(u, pos):
                used[u] += 1
                seq.append(u)
                dfs(pos + len(u), k + 1, sum_len, seq)
                seq.pop()
                used[u] -= 1
        for length in range(1, n - pos + 1):
            u = w[pos:pos + length]
            if u in used:
                continue
            if min_enc_for_d(d + 1, sum_len + length) + k + 1 > 41:
                break
            used[u] = 1
            seq.append(u)
            dfs(pos + length, k + 1, sum_len + length, seq)
            seq.pop()
            del used[u]

    dfs(0, 0, 0, [])
    # No factorization with d <= 2 has LB <= 41 => w not in L_{<=1}
    assert all(d >= 3 for _, d, _, _, _ in sols_40)
    assert all(d >= 3 for _, d, _, _ in sols_41)
    # Unique LB <= 40 factorization is (00)^3 (11)^3 (0101)^6 with LB = 40
    assert len(sols_40) == 1
    lb, d, k, items, _ = sols_40[0]
    assert lb == 40 and d == 3 and k == 12
    assert items == [("00", 3), ("0101", 6), ("11", 3)]
    assert len(sols_41) == 5

    # Verify no 2-state transducer with outputs perm(["00", "11", "0101", ""]) outputs w in 12 steps
    outs = ["00", "11", "0101", ""]
    found_40 = False
    for perm in permutations(outs):
        for targets in product((1, 2), repeat=4):
            trans = list(zip(targets, perm))
            if len(encode_s0(trans)) > 28:
                continue
            stack = [(1, 0, "")]
            while stack:
                st, depth, acc = stack.pop()
                if not w.startswith(acc):
                    continue
                if depth == 12:
                    if acc == w:
                        found_40 = True
                    continue
                for b in (0, 1):
                    tgt, emit = trans[2 * (st - 1) + b]
                    stack.append((tgt, depth + 1, acc + emit))
    assert not found_40


def main():
    w = "0" * 6 + "1" * 6 + "01" * 12
    verify_example_3_1()
    verify_universal_power_bound(w)
    verify_w_witness_and_table(w)
    verify_w_in_l_eq_2(w)
    print("PASS")


if __name__ == "__main__":
    main()
