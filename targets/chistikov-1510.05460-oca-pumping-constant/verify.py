"""Exact zero-float verifier for targets/chistikov-1510.05460-oca-pumping-constant/PROOF.md.

Verifies:
1. Exact automaton structure O_p for p = 3..12 (|Q| = 5p - 4, |Sigma| = 6,
   eps-free, deterministic, unique entry to dead state f via zero test (z_p, 0, f)).
2. Exact membership w_p in L(O_p), exact end counter 0, exact length
   |w_p| = 2p^3 - 5p^2 + 5p, and exact inequality 63 * |w_p| > (5p - 4)^3 for p = 3..1000.
3. Exact exhaustive (zero-skip) verification that NO decomposition w_p = xuyvz
   with |u| + |v| > 0 satisfies x u^2 y v^2 z in L(O_p) for p = 3, 4, 5.
4. Exact verification of all algebraic identities in Lemma 1 and Case 1 / Case 2
   for p = 3..25, plus exact verification of the short accepting word (Corollary 1 sanity).
"""

ALPHABET = ("a", "b", "c", "d", "e", "g")


def build_oca(p):
    assert p >= 3
    q = p - 1
    t_pos = []
    t_zero = []
    for i in range(1, p):
        t_zero.append((f"z{i}", 1, f"c{i}", "e"))
    t_zero.append((f"z{p}", 0, "f", "e"))
    for i in range(2, p):
        t_pos.append((f"c{i}", 1, f"c{i - 1}", "c"))
    t_pos.append(("c1", 0, "p0", "c"))
    for s in range(p):
        t_pos.append((f"p{s}", 1, f"p{(s + 1) % p}", "a"))
    t_pos.append(("p0", 0, "q0", "c"))
    for t in range(q):
        t_pos.append((f"q{t}", -1, f"q{(t + 1) % q}", "b"))
    t_zero.append(("q0", 0, "z2", "g"))
    t_pos.append(("q0", -1, "z3", "c"))
    if p >= 4:
        t_pos.append(("q0", -1, "d1", "d"))
        for r in range(1, p - 3):
            t_pos.append((f"d{r}", -1, f"d{r + 1}", "d"))
        for r in range(1, p - 2):
            t_pos.append((f"d{r}", -1, f"z{r + 3}", "c"))

    delta = {}
    for u, d, v, sym in t_pos:
        assert sym in ALPHABET
        assert d in (-1, 0, 1)
        assert (u, sym) not in delta
        delta[(u, sym)] = (d, v, False)
    for u, d, v, sym in t_zero:
        assert sym in ALPHABET
        assert d in (0, 1)
        assert (u, sym) not in delta
        delta[(u, sym)] = (d, v, True)

    states = set()
    for u, d, v, sym in t_pos + t_zero:
        states.add(u)
        states.add(v)

    # Verify f is entered ONLY by zero test (z_p, 0, f) and has out-degree 0.
    into_f = [(u, d, sym, is_z) for (u, sym), (d, v, is_z) in delta.items() if v == "f"]
    assert into_f == [(f"z{p}", 0, "e", True)], into_f
    out_f = [k for k in delta if k[0] == "f"]
    assert out_f == [], out_f

    # Verify z1 has in-degree 0.
    into_z1 = [k for k, (_, v, _) in delta.items() if v == "z1"]
    assert into_z1 == [], into_z1

    return states, delta


def make_word(p):
    q = p - 1
    parts = []
    for i in range(1, p):
        parts.append("e")
        parts.append("c" * i)
        parts.append("a" * (p * (q - 1)))
        parts.append("c")
        parts.append("b" * (q * (p - 1)))
        if i == 1:
            parts.append("g")
        elif i == 2:
            parts.append("c")
        else:
            parts.append("d" * (i - 2))
            parts.append("c")
    parts.append("e")
    return "".join(parts)


def run_str(delta, st, cnt, s):
    for ch in s:
        tr = delta.get((st, ch))
        if tr is None:
            return None
        d, nxt, is_z = tr
        if is_z:
            if cnt != 0:
                return None
        else:
            if cnt < 1:
                return None
        cnt = cnt + d
        if cnt < 0:
            return None
        st = nxt
    return (st, cnt)


def short_word(p):
    # Skip via j -> j + 2 using k = l = 0 (and one j = 1 -> 2 step if p is even).
    parts = []
    if p % 2 == 1:
        j = 1
    else:
        q = p - 1
        parts.append("e" + "c" + ("a" * (p * (q - 1))) + "c" + ("b" * (q * (p - 1))) + "g")
        j = 2
    parts_fixed = []
    if p % 2 == 0:
        parts_fixed.append(parts[0])
    while j < p:
        nxt = j + 2
        if nxt == 3:
            ex = "c"
        else:
            ex = ("d" * (nxt - 3)) + "c"
        parts_fixed.append("e" + ("c" * j) + "c" + ex)
        j = nxt
    parts_fixed.append("e")
    return "".join(parts_fixed)


def gcd_int(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def suite1_structure():
    for p in range(3, 13):
        states, delta = build_oca(p)
        assert len(states) == 5 * p - 4, (p, len(states))
        syms_used = {sym for (_, sym) in delta}
        if p == 3:
            assert syms_used == {"a", "b", "c", "e", "g"}
        else:
            assert syms_used == set(ALPHABET)
    print("PASS Suite 1: O_p structure (p=3..12, n=5p-4, |Sigma|=6, deterministic, eps-free, F x {0} == F x N)")


def suite2_word_and_bound():
    for p in range(3, 13):
        _, delta = build_oca(p)
        w = make_word(p)
        expected_len = 2 * p * p * p - 5 * p * p + 5 * p
        assert len(w) == expected_len, (p, len(w), expected_len)
        res = run_str(delta, "z1", 0, w)
        assert res == ("f", 0), (p, res)

    for p in range(3, 1001):
        n = 5 * p - 4
        wlen = 2 * p * p * p - 5 * p * p + 5 * p
        assert 63 * wlen > n * n * n, (p, n, wlen)
        diff = 63 * wlen - n * n * n
        assert diff == (p - 5) * (p - 5) * (p - 5) + 189
    print("PASS Suite 2: w_p in L(O_p), end=(f,0), |w_p|=2p^3-5p^2+5p, 63*|w_p| > n^3 (p=3..1000)")


def suite3_exhaustive_n2():
    counts = []
    for p in (3, 4, 5):
        _, delta = build_oca(p)
        w = make_word(p)
        length = len(w)
        pref = [("z1", 0)]
        for ch in w:
            nxt = run_str(delta, pref[-1][0], pref[-1][1], ch)
            assert nxt is not None
            pref.append(nxt)
        assert pref[-1] == ("f", 0)

        u2_ok = 0
        uv_ok = 0
        for a in range(length + 1):
            s0, c0 = pref[a]
            for b in range(a, length + 1):
                if b == a:
                    res_u = (s0, c0)
                else:
                    res_u = run_str(delta, s0, c0, w[a:b] + w[a:b])
                if res_u is None:
                    continue
                u2_ok += 1
                sy, cy = res_u
                for c_idx in range(b, length + 1):
                    if c_idx > b:
                        ry = run_str(delta, sy, cy, w[c_idx - 1])
                        if ry is None:
                            break
                        sy, cy = ry
                    for d_idx in range(c_idx, length + 1):
                        if (b - a) + (d_idx - c_idx) == 0:
                            continue
                        if d_idx == c_idx:
                            rv = (sy, cy)
                        else:
                            rv = run_str(delta, sy, cy, w[c_idx:d_idx] + w[c_idx:d_idx])
                        if rv is None:
                            continue
                        uv_ok += 1
                        rz = run_str(delta, rv[0], rv[1], w[d_idx:])
                        if rz is not None and rz[0] == "f":
                            raise AssertionError(f"Found N2 witness at p={p}: {(a, b, c_idx, d_idx)}")
        counts.append((p, length, u2_ok, uv_ok))
    print(f"PASS Suite 3: Exhaustive zero-skip N2(m=2) check None for p=3,4,5 {counts}")


def suite4_algebraic_and_sanity():
    for p in range(3, 26):
        q = p - 1
        assert gcd_int(p, q) == 1
        assert p * (q - 1) - q * (p - 1) == -1
        assert p * (q - 1) >= 3
        assert q * (p - 1) >= 4
        # Subcase 1a: 4 <= t < j_t <= p => 1 <= j_t - t <= p - 4 < p
        for t in range(4, p):
            for jt in range(t + 1, p + 1):
                assert 1 <= jt - t <= p - 4
                assert (jt - t) % p != 0
        # Subcase 1b: no (alpha, beta) != (0, 0) in [0..q-1] x [0..p-1] with alpha*p == beta*q
        for alpha in range(q):
            for beta in range(p):
                if alpha == 0 and beta == 0:
                    continue
                assert alpha * p != beta * q
        # Subcase 2a(2) k=0: r2 - (p-1)^2 < 0 <= r1 - 2
        for r1 in range(2, p):
            for r2 in range(r1, p):
                assert r2 - (p - 1) * (p - 1) <= -2 < 0 <= r1 - 2
                # Subcase 2a(3): 1 <= r2 - r1 + 1 <= p - 2 < p
                assert 1 <= (r2 - r1) + 1 <= p - 2
                assert ((r2 - r1) + 1) % p != 0
                # Subcase 2a(4): 1 <= r2 - r1 + 1 <= q - 1 < q
                assert 1 <= (r2 - r1) + 1 <= q - 1
                assert ((r2 - r1) + 1) % q != 0
        # Short accepting word check (Corollary 1 sanity)
        _, delta = build_oca(p)
        sw = short_word(p)
        res = run_str(delta, "z1", 0, sw)
        assert res == ("f", 0), (p, res)
        n = 5 * p - 4
        assert len(sw) <= 14 * n * n
    print("PASS Suite 4: Algebraic identities (p=3..25) & short-word sanity (<=14n^2)")


if __name__ == "__main__":
    suite1_structure()
    suite2_word_and_bound()
    suite3_exhaustive_n2()
    suite4_algebraic_and_sanity()
    print("ALL SUITES PASS")
