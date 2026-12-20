"""Exact verifier for disproof of Bisi-Chiaselotti (arXiv:1012.5486v1) Q2 and Q3 at (n, r) = (7, 3).

Zero imports, zero floats, zero complex, zero ast.Div, zero ast.Pow.
Checks:
  1. Slice-table, Min(P), Max(N), and 128-bit definitions coincide for A_+ and A_-.
  2. BT(7,3) boundary values and total-sum sign (P for A_+, N for A_-).
  3. OP(7,3) order preservation on all 128 x 128 pairs using S(7,3) string coordinates.
  4. W_+(7,3) / W_-(7,3) complementation.
  5. Pointwise complementation on all 4,139 nonempty set-partitions (and empty-augmented).
  6. Exact coordinate-by-coordinate 4-set Farkas contradictions (all sizes >= 2).
"""

N = 7
R = 3
M = 128  # 2**7, written explicitly without ast.Pow

# Bit encoding: bit 0=x1, bit 1=x2, bit 2=x3, bit 3=y1, bit 4=y2, bit 5=y3, bit 6=y4.
BITS_PLUS = (
    "1111111101111111011111110111111101111111001111110001111100011111"
    "0001011100010111000000110000000100000001000000010000000100000001"
)
BITS_MINUS = (
    "1111111100001111000011110000111100001111000000010000000100000000"
    "0000111100000001000000010000000000000001000000000000000000000000"
)


def parse_string(s):
    left, right = s.split("|")
    assert len(left) == R and len(right) == N - R
    mask = 0
    for ch in left:
        d = int(ch)
        if d > 0:
            assert 1 <= d <= R
            bit = 1 << (d - 1)
            assert (mask & bit) == 0
            mask |= bit
    for ch in right:
        d = int(ch)
        if d > 0:
            assert 1 <= d <= N - R
            bit = 1 << (R + d - 1)
            assert (mask & bit) == 0
            mask |= bit
    return mask


def to_coords(mask):
    # Chain order: -4 < -3 < -2 < -1 < 0 < 1 < 2 < 3
    left = [i + 1 for i in range(R - 1, -1, -1) if (mask >> i) & 1]
    while len(left) < R:
        left.append(0)
    right = [-(j + 1) for j in range(N - R) if (mask >> (R + j)) & 1]
    while len(right) < N - R:
        right.insert(0, 0)
    return left + right


def leq(a, b):
    ca = to_coords(a)
    cb = to_coords(b)
    for k in range(N):
        if ca[k] > cb[k]:
            return False
    return True


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def ymask(ys):
    m = 0
    for j in ys:
        m |= 1 << (j - 1)
    return m


def build_from_slices(kind):
    vals = [0] * M
    if kind == "plus":
        p_slices = {
            0: {ymask(())},
            1: {ymask(()), ymask((1,)), ymask((2,)), ymask((1, 2)), ymask((3,))},
            2: {ymask(()), ymask((1,)), ymask((2,)), ymask((1, 2)), ymask((3,)), ymask((1, 3))},
            4: {
                ymask(()), ymask((1,)), ymask((2,)), ymask((1, 2)),
                ymask((3,)), ymask((1, 3)), ymask((2, 3)), ymask((1, 2, 3)),
            },
            7: set(range(16)),
        }
        n_slices = {
            3: {ymask((2, 4)), ymask((1, 2, 4)), ymask((3, 4)), ymask((1, 3, 4)), ymask((2, 3, 4)), ymask((1, 2, 3, 4))},
            5: {ymask((2, 4)), ymask((1, 2, 4)), ymask((3, 4)), ymask((1, 3, 4)), ymask((2, 3, 4)), ymask((1, 2, 3, 4))},
            6: {ymask((1, 2, 4)), ymask((3, 4)), ymask((1, 3, 4)), ymask((2, 3, 4)), ymask((1, 2, 3, 4))},
        }
        for xm in range(8):
            for ym in range(16):
                if xm in p_slices:
                    vals[xm | (ym << R)] = 1 if ym in p_slices[xm] else 0
                else:
                    vals[xm | (ym << R)] = 0 if ym in n_slices[xm] else 1
    else:
        for xm in range(8):
            for ym in range(16):
                if xm in (0, 1, 2, 3):
                    vals[xm | (ym << R)] = 1 if ym == 0 else 0
                elif xm in (4, 5, 6):
                    vals[xm | (ym << R)] = 1 if ym in (
                        ymask(()), ymask((1,)), ymask((2,)), ymask((1, 2)), ymask((3,)), ymask((4,))
                    ) else 0
                else:
                    vals[xm | (ym << R)] = 1 if popcount(ym) <= 2 else 0
    return vals


def iter_partitions(mask):
    if mask == 0:
        yield []
        return
    lsb = mask & -mask
    rest = mask ^ lsb
    sub = rest
    while True:
        part = lsb | sub
        for tail in iter_partitions(mask ^ part):
            yield [part] + tail
        if sub == 0:
            break
        sub = (sub - 1) & rest


def verify_map(name, vals, bits, expected_min_p, expected_max_n, top_val, farkas_p, farkas_n):
    assert len(vals) == M and len(bits) == M
    assert vals == [int(c) for c in bits], name + ": bitstring mismatch"

    # Exact string <-> Min(P) / Max(N) verification
    min_p_masks = [parse_string(s) for s in expected_min_p]
    max_n_masks = [parse_string(s) for s in expected_max_n]
    upset_vals = [1 if any(leq(p, w) for p in min_p_masks) else 0 for w in range(M)]
    downset_vals = [0 if any(leq(w, q) for q in max_n_masks) else 1 for w in range(M)]
    assert upset_vals == vals, name + ": Min(P) upset mismatch"
    assert downset_vals == vals, name + ": Max(N) downset mismatch"

    # Confirm listed sets are exact antichains of minimal P / maximal N
    actual_min_p = [
        w for w in range(M)
        if vals[w] == 1 and not any(u != w and vals[u] == 1 and leq(u, w) for u in range(M))
    ]
    actual_max_n = [
        w for w in range(M)
        if vals[w] == 0 and not any(v != w and vals[v] == 0 and leq(w, v) for v in range(M))
    ]
    assert sorted(actual_min_p) == sorted(min_p_masks), name + ": actual Min(P) mismatch"
    assert sorted(actual_max_n) == sorted(max_n_masks), name + ": actual Max(N) mismatch"

    # Boundary BT(7,3) and top sign
    assert vals[0] == 1
    for i in range(R):
        assert vals[1 << i] == 1
    for j in range(N - R):
        assert vals[1 << (R + j)] == 0
    assert vals[M - 1] == top_val

    # OP(7,3): all 128 x 128 pairs
    pairs_leq = 0
    for u in range(M):
        for v in range(M):
            if leq(u, v):
                pairs_leq += 1
                assert vals[u] <= vals[v], name + ": OP fail"

    # W_+/W_- complementation
    for w in range(M):
        wc = (M - 1) ^ w
        if top_val == 1 and vals[w] == 0:
            assert vals[wc] == 1
        if top_val == 0 and vals[w] == 1:
            assert vals[wc] == 0

    # Complemented pointwise on ALL set partitions (nonempty and empty-augmented)
    nonempty_parts = 0
    for w in range(M):
        t = vals[w]
        for parts in iter_partitions(w):
            if parts:
                nonempty_parts += 1
                assert any(vals[p] == t for p in parts), name + ": CP fail"
            assert any(vals[p] == t for p in parts + [0]), name + ": CP+empty fail"
    assert nonempty_parts == 4139, "unexpected Bell sum " + str(nonempty_parts)

    # Exact Farkas certificate: sum_{w in farkas_p} 1_w == sum_{w in farkas_n} 1_w
    p_masks = [parse_string(s) for s in farkas_p]
    n_masks = [parse_string(s) for s in farkas_n]
    for m in p_masks:
        assert popcount(m) >= 2 and vals[m] == 1, name + ": Farkas P fail"
    for m in n_masks:
        assert popcount(m) >= 2 and vals[m] == 0, name + ": Farkas N fail"
    lhs = [sum((m >> i) & 1 for m in p_masks) for i in range(N)]
    rhs = [sum((m >> i) & 1 for m in n_masks) for i in range(N)]
    assert lhs == rhs, name + ": Farkas vector mismatch"

    print(
        name
        + ": PASS |P|=" + str(sum(vals))
        + " |N|=" + str(M - sum(vals))
        + " leq_pairs=" + str(pairs_leq)
        + " partitions=" + str(nonempty_parts)
        + " farkas_vec=" + str(lhs)
    )


def main():
    # Verify coordinates of string parsing agree with 1012.5486 order
    assert leq(parse_string("000|0004"), parse_string("000|0001"))
    assert leq(parse_string("000|0001"), parse_string("000|0000"))
    assert leq(parse_string("000|0000"), parse_string("100|0000"))
    assert leq(parse_string("100|0000"), parse_string("300|0000"))
    assert not leq(parse_string("321|0034"), parse_string("321|0123"))
    assert leq(parse_string("321|1234"), parse_string("321|0123"))

    verify_map(
        "A_+ (Q2)",
        build_from_slices("plus"),
        BITS_PLUS,
        ["000|0000", "100|0012", "100|0003", "200|0013", "210|0123", "300|0123", "210|0014", "320|0024", "321|1234"],
        ["000|0001", "100|0013", "200|0023", "300|0004", "310|0024", "320|0124", "320|0034"],
        1,
        ["300|0123", "210|0014"],
        ["100|0013", "320|0124"],
    )
    verify_map(
        "A_- (Q3)",
        build_from_slices("minus"),
        BITS_MINUS,
        ["000|0000", "300|0012", "300|0004", "321|0034"],
        ["210|0001", "320|0013", "321|0123"],
        0,
        ["300|0012", "321|0034"],
        ["310|0013", "320|0024"],
    )
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
