"""Exact zero-import verifier for targets/sanderson-1310.7117-deadends-247.

Refutes Sanderson's conjecture (arXiv:1310.7117v1, paper.tex L126-128, L500):
  Alphabet A = {0, 1} (l = 2 > 1), s = (2, 4, 7) (r = 3 > l, i_r = 2 >= 2).
  Condition 3) fails (and s satisfies Condition C), yet G(2, 4, 7) has 852
  vertices, 0 dead-starts (L159/L171), and 0 dead-ends (L170).
"""


def has_square_of_len(w, k):
    n = len(w)
    limit = n - 2 * k + 1
    p = 0
    while p < limit:
        match = True
        j = 0
        while j < k:
            if w[p + j] != w[p + k + j]:
                match = False
                break
            j += 1
        if match:
            return p + 1  # 1-indexed start position
        p += 1
    return 0


def find_square(w, s):
    for k in s:
        pos = has_square_of_len(w, k)
        if pos != 0:
            return (k, pos)
    return None


def is_s_squarefree(w, s):
    return find_square(w, s) is None


def is_dead_start(w, s, alpha):
    if not is_s_squarefree(w, s):
        return False
    prefix = w[:-1]
    a = 0
    while a < alpha:
        if is_s_squarefree((a,) + prefix, s):
            return False
        a += 1
    return True


def is_dead_end(w, s, alpha):
    if not is_s_squarefree(w, s):
        return False
    suffix = w[1:]
    a = 0
    while a < alpha:
        if is_s_squarefree(suffix + (a,), s):
            return False
        a += 1
    return True


def int_to_word(val, length):
    bits = []
    i = length - 1
    while i >= 0:
        bits.append((val >> i) & 1)
        i -= 1
    return tuple(bits)


def str_to_word(text):
    out = []
    for ch in text:
        if ch == "0" or ch == "a":
            out.append(0)
        elif ch == "1" or ch == "b":
            out.append(1)
        else:
            raise AssertionError("unexpected symbol: " + ch)
    return tuple(out)


def check_conditions_247():
    l_val = 2
    s = (2, 4, 7)
    r_val = len(s)
    assert l_val > 1
    assert r_val > l_val
    assert s[0] < s[1] < s[2]
    assert s[0] >= 2  # i_r = 2 >= 2

    # Condition C (paper.tex L308-315): i_1 > i_2 + i_3 and i_2 > i_3.
    i3, i2, i1 = s
    assert i2 > i3
    assert i1 > i2 + i3

    # Condition 3) (L126): every length-2 subsequence (x, y) with x < y
    # must equal (x, 2*x) (or satisfy i_{j_t} <= sum_{u>t} i_{j_u} for 0 < t < l-1,
    # empty at l=2; even at t=1, y <= x is impossible since x < y).
    pairs = ((2, 4), (2, 7), (4, 7))
    failing_pairs = []
    for x, y in pairs:
        is_doubling = y == 2 * x
        is_non_c = y <= x
        if not (is_doubling or is_non_c):
            failing_pairs.append((x, y))
    assert failing_pairs == [(2, 7), (4, 7)]
    print("CHECK 1 PASS: (2, 4, 7) satisfies hypotheses + Cond C, fails Cond 3 on", failing_pairs)


def check_exhaustive_247():
    s = (2, 4, 7)
    n_len = 2 * s[-1]
    assert n_len == 14
    total_words = 1 << n_len
    assert total_words == 16384

    vertices = set()
    dead_starts = 0
    dead_ends = 0
    for code in range(total_words):
        w = int_to_word(code, n_len)
        if is_s_squarefree(w, s):
            vertices.add(w)
            if is_dead_start(w, s, 2):
                dead_starts += 1
            if is_dead_end(w, s, 2):
                dead_ends += 1

    # Also verify exact graph outdegree (L159: w -> a w_1..w_{N-1}) and indegree.
    out_zero = 0
    in_zero = 0
    for w in vertices:
        out_deg = 0
        in_deg = 0
        for a in (0, 1):
            if ((a,) + w[:-1]) in vertices:
                out_deg += 1
            if (w[1:] + (a,)) in vertices:
                in_deg += 1
        if out_deg == 0:
            out_zero += 1
        if in_deg == 0:
            in_zero += 1

    assert len(vertices) == 852
    assert dead_starts == 0
    assert dead_ends == 0
    assert out_zero == 0
    assert in_zero == 0
    # Reversal closure of vertex set
    for w in vertices:
        assert w[::-1] in vertices
    print("CHECK 2 PASS: G(2, 4, 7) on {0,1}: 16384 words, 852 vertices, 0 dead-starts, 0 dead-ends")


def check_hand_proof_cases():
    s = (2, 4, 7)

    # Case 1: T = {2, 4} => w1=w3=w5=w7, w2=w6, w4!=w2, w8!=w2 => w4=w8 => 4-sq @1
    c1 = 0
    for w1 in (0, 1):
        for w2 in (0, 1):
            for w4 in (0, 1):
                for w8 in (0, 1):
                    prefix = (w1, w2, w1, w4, w1, w2, w1, w8)
                    hit = find_square(prefix, s)
                    assert hit is not None
                    if w4 == w2:
                        assert hit == (2, 1)
                    elif w8 == w2:
                        assert hit == (2, 5)
                    else:
                        assert w4 == w8
                        assert hit == (4, 1)
                    c1 += 1
    assert c1 == 16

    # Case 2: T = {2, 7} => w = (a,0,a,1,d,e,1,a,0,a,1,d,e,0) (WLOG b=0, R2=>f=1, 7-sq@1=>g=0, 2-sq@1=>c=1)
    expected_hits = {
        (0, 0, 0): (4, 5),
        (0, 0, 1): (2, 3),
        (0, 1, 0): (2, 5),
        (0, 1, 1): (2, 4),
        (1, 0, 0): (4, 2),
        (1, 0, 1): (2, 11),
        (1, 1, 0): (4, 1),
        (1, 1, 1): (2, 3),
    }
    for (a, d, e), exp in expected_hits.items():
        w = (a, 0, a, 1, d, e, 1, a, 0, a, 1, d, e, 0)
        hit = find_square(w, s)
        assert hit == exp, (a, d, e, hit, exp)
    # Also verify b=0, f=1 forces g=0 (7-sq@1) and c=1 (2-sq@1)
    assert has_square_of_len((0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1), 7) == 1
    assert has_square_of_len((0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0), 2) == 1

    # Case 3: T = {4, 7} => w = (a,b,c,d,a,b,c,a,b,c,d,a,b,g), d!=c (R2), d!=a (4-sq@1) => a=c
    c3 = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                for d in (0, 1):
                    for g in (0, 1):
                        if d == c:
                            continue  # violates R2 (w4 != w7)
                        w = (a, b, c, d, a, b, c, a, b, c, d, a, b, g)
                        hit = find_square(w, s)
                        assert hit is not None
                        if d == a:
                            assert has_square_of_len(w, 4) == 1
                        else:
                            assert a == c
                            if b == a:
                                assert has_square_of_len(w, 2) == 5 or has_square_of_len(w, 2) == 1
                            else:
                                assert b == d
                                assert has_square_of_len(w, 2) == 1
                        c3 += 1
    assert c3 == 16
    print("CHECK 3 PASS: hand-proof Cases 1-3 verified (16 + 8 + 16 subcases)")


def check_paper_contrast_examples():
    # paper.tex L500: printed w = a^3 b a^4 b a actually contains 5-sq (aaaba)^2;
    # corrected w' = a^3 b a^4 b^2 is a genuine (4, 5) dead-start failing 2-sqfree.
    w_45_printed = str_to_word("aaabaaaaba")
    assert has_square_of_len(w_45_printed, 5) == 1
    w_45 = str_to_word("aaabaaaabb")
    assert len(w_45) == 10
    assert is_dead_start(w_45, (4, 5), 2)
    assert not is_s_squarefree(w_45, (2, 4, 5))
    assert has_square_of_len(w_45, 2) == 5

    # paper.tex L500: v = b^3 a^2 b^3 a b is a dead-start for (2, 4, 5)
    v_245 = str_to_word("bbbaabbbab")
    assert len(v_245) == 10
    assert is_dead_start(v_245, (2, 4, 5), 2)
    assert is_dead_end(v_245[::-1], (2, 4, 5), 2)

    # Theorem 2 (paper.tex L254-276): G(2, 4) on {0, 1} has 0 dead-starts and 0 dead-ends
    ds_24 = 0
    de_24 = 0
    for code in range(1 << 8):
        w = int_to_word(code, 8)
        if is_dead_start(w, (2, 4), 2):
            ds_24 += 1
        if is_dead_end(w, (2, 4), 2):
            de_24 += 1
    assert ds_24 == 0 and de_24 == 0
    print("CHECK 4 PASS: paper contrast examples (4,5), (2,4,5), and (2,4) confirmed")


def main():
    check_conditions_247()
    check_exhaustive_247()
    check_hand_proof_cases()
    check_paper_contrast_examples()
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
