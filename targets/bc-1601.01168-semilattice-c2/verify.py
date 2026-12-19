"""Zero-float exact verification of Theorems 1, 2, and 3 in
targets/bc-1601.01168-semilattice-c2/PROOF.md.

Checks:
1. Theorem 1 (F_2 above C_2, 4 states, 5 symbols):
   - Totality & determinism of delta_1 on Q_1 x B_1.
   - All 12 defining relations of R_1 as exact wreath-recursion identities on all 5 symbols.
   - Direct simulation of all 12 relations on all 5^4 = 625 words of length 4.
   - Exact reverse-word formula a^m . w = iota(rev(w)) a^{m-|w|} and b^m . w on all
     nonempty words w in {x, y}^+ of length <= 5 and m = len(w)..6.
   - Complete faithfulness on all words in {x, y}^+ (len <= 6) union {e, f}.
2. Theorem 2 (N_0 above C_2, 4 states, 6 symbols) and Theorem 3 (N_0 above C_m for m = 2..8):
   - Totality & determinism of delta^(m) on Q^(m) x B^(m).
   - All defining relations (1)-(4) of R^(m) as exact wreath-recursion identities on all 2m+2 symbols.
   - Direct simulation of all relations on sample/exhaustive words (exhaustive len 3 for m=2,3).
   - Exact base-(m+1) adding machine check: 0^n . q_1^k == enc_n(k) for all k < (m+1)^n (n=3 for m=2,3; n=2 for m=4..8).
   - Complete faithfulness separating N_0 (up to (m+1)^n - 1) and C_m.
"""

from itertools import product


def act_word(delta, word, alpha):
    cur = list(alpha)
    for q in word:
        st = q
        nxt = []
        for sym in cur:
            st, out = delta[(st, sym)]
            nxt.append(out)
        cur = nxt
    return tuple(cur)


def check_theorem_1():
    Q = ("x", "y", "e", "f")
    B = ("a", "b", "#", "E", "F")
    delta = {
        ("x", "a"): ("x", "a"),
        ("x", "b"): ("y", "a"),
        ("x", "#"): ("e", "#"),
        ("x", "E"): ("e", "E"),
        ("x", "F"): ("e", "F"),
        ("y", "a"): ("x", "b"),
        ("y", "b"): ("y", "b"),
        ("y", "#"): ("f", "#"),
        ("y", "E"): ("e", "F"),
        ("y", "F"): ("e", "E"),
        ("e", "a"): ("e", "#"),
        ("e", "b"): ("f", "#"),
        ("e", "#"): ("e", "#"),
        ("e", "E"): ("e", "E"),
        ("e", "F"): ("e", "F"),
        ("f", "a"): ("f", "#"),
        ("f", "b"): ("e", "#"),
        ("f", "#"): ("f", "#"),
        ("f", "E"): ("e", "F"),
        ("f", "F"): ("e", "E"),
    }
    assert len(delta) == len(Q) * len(B) == 20
    for q in Q:
        for s in B:
            nq, ns = delta[(q, s)]
            assert nq in Q and ns in B

    def mul_s1(u, v):
        tu, vu = u
        tv, vv = v
        if tu == "F" and tv == "F":
            return ("F", vu + vv)
        pu = (vu.count("y") % 2) if tu == "F" else vu
        pv = (vv.count("y") % 2) if tv == "F" else vv
        return ("C", (pu + pv) % 2)

    to_s1 = {"x": ("F", "x"), "y": ("F", "y"), "e": ("C", 0), "f": ("C", 1)}
    rels = [
        ("e", "e", "e"),
        ("f", "f", "e"),
        ("e", "f", "f"),
        ("f", "e", "f"),
        ("x", "e", "e"),
        ("e", "x", "e"),
        ("x", "f", "f"),
        ("f", "x", "f"),
        ("y", "e", "f"),
        ("e", "y", "f"),
        ("y", "f", "e"),
        ("f", "y", "e"),
    ]
    # Exact wreath-recursion check on all 12 x 5 = 60 pairs
    for p, q, r in rels:
        for s in B:
            np, op = delta[(p, s)]
            nq, oq = delta[(q, op)]
            nr, or_ = delta[(r, s)]
            assert oq == or_, (p, q, r, s, oq, or_)
            assert mul_s1(to_s1[np], to_s1[nq]) == to_s1[nr], (p, q, r, s, np, nq, nr)

    # Direct check on all 5^4 = 625 words of length 4
    for w in product(B, repeat=4):
        for p, q, r in rels:
            assert act_word(delta, (p, q), w) == act_word(delta, (r,), w)

    # Single-symbol identity for F_2 on {a, b}
    iota = {"x": "a", "y": "b"}
    inv_iota = {"a": "x", "b": "y"}
    for L in range(1, 6):
        for w in product(("x", "y"), repeat=L):
            for s in ("a", "b"):
                st_out = w
                cur_s = s
                for q in w:
                    nq, cur_s = delta[(q, cur_s)]
                    # Track restriction word
                    assert nq in ("x", "y")
                assert cur_s == iota[w[-1]]
                # Compute full restriction word w|_s
                cur_w = list(w)
                cur_sym = s
                nxt_w = []
                for q in cur_w:
                    nq, cur_sym = delta[(q, cur_sym)]
                    nxt_w.append(nq)
                assert tuple(nxt_w) == (inv_iota[s],) + w[:-1]
            # Exact constant-input reverse formula
            rev_w = tuple(iota[c] for c in reversed(w))
            for m in range(L, 7):
                assert act_word(delta, w, ("a",) * m) == rev_w + ("a",) * (m - L)
                assert act_word(delta, w, ("b",) * m) == rev_w + ("b",) * (m - L)

    # Faithfulness on all words of length <= 6 plus {e, f}
    seen = {}
    all_elems = [w for L in range(1, 7) for w in product(("x", "y"), repeat=L)] + [("e",), ("f",)]
    for w in all_elems:
        sig = (act_word(delta, w, ("a",) * 6), act_word(delta, w, ("b",) * 6), act_word(delta, w, ("E",)))
        assert sig not in seen, (w, seen[sig], sig)
        seen[sig] = w
    print(f"Theorem 1 PASS: F_2 above C_2 (4 states, 5 symbols, 60 wreath checks, {len(all_elems)} distinct elems)")


def check_theorem_3(m):
    Q = ("q0", "q1") + tuple(f"g{i}" for i in range(m))
    B = tuple(range(m + 1)) + ("#",) + tuple(f"E{j}" for j in range(m))
    delta = {}
    # State q0 (identity)
    for s in B:
        delta[("q0", s)] = ("q0", s)
    # State q1 (base-(m+1) adding machine + C_m shift)
    for d in range(m):
        delta[("q1", d)] = ("q0", d + 1)
    delta[("q1", m)] = ("q1", 0)
    delta[("q1", "#")] = ("g1", "#")
    for j in range(m):
        delta[("q1", f"E{j}")] = ("q0", f"E{(j + 1) % m}")
    # States g_i
    for i in range(m):
        gi = f"g{i}"
        for d in range(m + 1):
            delta[(gi, d)] = (f"g{(i + d) % m}", "#")
        delta[(gi, "#")] = (gi, "#")
        for j in range(m):
            delta[(gi, f"E{j}")] = ("q0", f"E{(j + i) % m}")

    assert len(Q) == m + 2 and len(B) == 2 * m + 2
    assert len(delta) == len(Q) * len(B)
    for q in Q:
        for s in B:
            nq, ns = delta[(q, s)]
            assert nq in Q and ns in B

    def mul_sm(u, v):
        tu, vu = u
        tv, vv = v
        if tu == "N" and tv == "N":
            return ("N", vu + vv)
        return ("C", (vu + vv) % m)

    to_sm = {"q0": ("N", 0), "q1": ("N", 1)}
    for i in range(m):
        to_sm[f"g{i}"] = ("C", i)

    rels = [("q0", "q0", "q0"), ("q0", "q1", "q1"), ("q1", "q0", "q1")]
    for i in range(m):
        gi = f"g{i}"
        gi1 = f"g{(i + 1) % m}"
        rels.append(("q0", gi, gi))
        rels.append((gi, "q0", gi))
        rels.append(("q1", gi, gi1))
        rels.append((gi, "q1", gi1))
        for j in range(m):
            rels.append((gi, f"g{j}", f"g{(i + j) % m}"))

    # Exact wreath-recursion check on every relation and every symbol
    for p, q, r in rels:
        for s in B:
            np, op = delta[(p, s)]
            nq, oq = delta[(q, op)]
            nr, or_ = delta[(r, s)]
            assert oq == or_, (m, p, q, r, s, oq, or_)
            assert mul_sm(to_sm[np], to_sm[nq]) == to_sm[nr], (m, p, q, r, s, np, nq, nr)

    # Direct word-action check (exhaustive length 3 for m=2,3)
    if m <= 3:
        for w in product(B, repeat=3):
            for p, q, r in rels:
                assert act_word(delta, (p, q), w) == act_word(delta, (r,), w)

    # Exact base-(m+1) adding-machine check and faithfulness
    def enc(a, n):
        digits = []
        x = a
        for _ in range(n):
            digits.append(x % (m + 1))
            x //= m + 1
        return tuple(digits)

    n = 3 if m <= 3 else 2
    lim = (m + 1) ** n
    for a in range(lim):
        assert act_word(delta, ("q1",), enc(a, n)) == enc((a + 1) % lim, n)

    seen = {}
    cur = (0,) * n
    for k in range(lim):
        assert cur == enc(k, n)
        sig = (cur, act_word(delta, ("q0",) if k == 0 else ("q1",) * k, ("E0",)))
        assert sig not in seen
        seen[sig] = ("N", k)
        cur = act_word(delta, ("q1",), cur)
    for i in range(m):
        gi = f"g{i}"
        sig = (act_word(delta, (gi,), (0,) * n), act_word(delta, (gi,), ("E0",)))
        assert sig not in seen
        seen[sig] = ("C", i)

    # Verify explicit Table 2 for m = 2 matches
    if m == 2:
        assert delta[("q1", 2)] == ("q1", 0)
        assert delta[("q1", "#")] == ("g1", "#")
        assert delta[("g0", 1)] == ("g1", "#")
        assert delta[("g0", 2)] == ("g0", "#")
        assert delta[("g1", 0)] == ("g1", "#")
        assert delta[("g1", 1)] == ("g0", "#")
        assert delta[("g1", 2)] == ("g1", "#")
    print(f"Theorem 3 (m={m}) PASS: N_0 above C_{m} ({len(Q)} states, {len(B)} symbols, {len(rels)*len(B)} wreath checks, {lim + m} distinct elems)")


def main():
    check_theorem_1()
    for m in range(2, 9):
        check_theorem_3(m)
    print("PASS")


if __name__ == "__main__":
    main()
