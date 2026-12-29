"""Exact zero-float verifier for Shen-Zhao (arXiv:1006.0403) non-existence of a strongest NP-system."""

from itertools import product


def R_A(t, w, A):
    n = len(t)
    if len(w) != n + 1:
        return False
    if w == "a" * (n + 1):
        return True
    if w == "b" * (n + 1) and t in A:
        return True
    return False


def models_A(t, A):
    n = len(t)
    return {
        "".join(w)
        for w in product("ab", repeat=n + 1)
        if R_A(t, "".join(w), A)
    }


def verify_lemma1():
    Gamma = {"0", "1"}
    Delta = {"a", "b"}
    assert Gamma.isdisjoint(Delta)
    inputs = ["".join(s) for L in range(5) for s in product("01", repeat=L)]
    A = {"", "0", "10", "011", "1101"}
    for t in inputs:
        ms = models_A(t, A)
        assert len(ms) == (2 if t in A else 1)
        assert "a" * (len(t) + 1) in ms
        for w in ms:
            assert len(w) == len(t) + 1
    print(f"PASS: Lemma 1 verified across all {len(inputs)} inputs (incl. empty string)")


def verify_theorem2_diagonalization():
    # Concrete finite demonstration of the diagonalization principle in Theorem 2
    def count_star(u):
        # Toy computable model count: count of '1's in u (0 if invalid)
        if any(ch not in "01" for ch in u):
            return 0
        return u.count("1")

    # Enumeration of 8 candidate functions f_e: {0,1}* -> {0,1}*
    funcs = [
        lambda t: "",
        lambda t: "1",
        lambda t: "11",
        lambda t: "111",
        lambda t: t,
        lambda t: "1" * (len(t) % 4),
        lambda t: "0" + "1" * (len(t) % 3),
        lambda t: "bad",
    ]
    A = {"0" * (e + 1) for e, f in enumerate(funcs) if count_star(f("0" * (e + 1))) != 2}
    for e, f in enumerate(funcs):
        te = "0" * (e + 1)
        ms = models_A(te, A)
        assert len(ms) != count_star(f(te)), (e, te, len(ms), count_star(f(te)))
    print(f"PASS: Theorem 2 diagonalization verified for {len(funcs)} candidate reductions")


def verify_lemma2_disjoint_union():
    # Non-binary source system L* with Gamma*={x,y,z}, Delta*={u,v,w}, p*(n)=n^2+1
    # Test small n in {0, 1, 2} (max |w*| = 5, 3^5 = 243)
    Gamma_star = ("x", "y", "z")
    Delta_star = ("u", "v", "w")
    enc_G = {"x": "00", "y": "01", "z": "10"}  # c = 2
    enc_D = {"u": "aa", "v": "ab", "w": "ba"}  # d = 2
    dec_G = {v: k for k, v in enc_G.items()}
    dec_D = {v: k for k, v in enc_D.items()}
    c, d = 2, 2

    def p_star(n):
        return n * n + 1

    def p_plus(n):
        return d * p_star(n) + n + 1

    def R_star(u, v):
        if len(v) != p_star(len(u)):
            return False
        # Arbitrary relation with 0, 1, 2, 3+ models
        return v.count("u") == (len(u) % 2) and (u.count("x") % 2 == 0 or v.startswith("u"))

    def encode_str(s, enc):
        return "".join(enc[ch] for ch in s)

    def decode_str(bs, dec, width):
        if len(bs) % width != 0:
            return None
        out = []
        for i in range(0, len(bs), width):
            chunk = bs[i : i + width]
            if chunk not in dec:
                return None
            out.append(dec[chunk])
        return "".join(out)

    A = {"", "0", "11"}

    def R_plus(t, w):
        n = len(t)
        if len(w) != p_plus(n) or not t:
            return False
        if t[0] == "0":
            u = decode_str(t[1:], dec_G, c)
            if u is None:
                return False
            plen = d * p_star(len(u))
            if plen >= len(w):
                return False
            if any(ch != "a" for ch in w[plen:]):
                return False
            v = decode_str(w[:plen], dec_D, d)
            if v is None:
                return False
            return R_star(u, v)
        if t[0] == "1":
            u = t[1:]
            return w == "a" * p_plus(n) or (w == "b" * p_plus(n) and u in A)
        return False

    # Check L* <=_ptime L_plus bijections on u of length <= 1 (|u|=1 => |t|=3, p*(1)=2, check exact)
    # Use |u| <= 1 so p_plus(3)=24 is tested cleanly via structural enumeration + R_plus check
    test_u = ["", "x", "y", "z"]
    for u in test_u:
        f1_u = "0" + encode_str(u, enc_G)
        n = len(f1_u)
        ms_star = {"".join(v) for v in product(Delta_star, repeat=p_star(len(u))) if R_star(u, "".join(v))}
        pad_len = p_plus(n) - d * p_star(len(u))
        assert pad_len >= 1
        mapped = set()
        for v in ms_star:
            gv = encode_str(v, enc_D) + ("a" * pad_len)
            assert len(gv) == p_plus(n)
            assert R_plus(f1_u, gv)
            mapped.add(gv)
        assert len(mapped) == len(ms_star)
        # Verify no extra models in R_plus(f1_u, .) by checking every valid decoded v in Delta_star^{p*(|u|)}
        for v_tup in product(Delta_star, repeat=p_star(len(u))):
            v = "".join(v_tup)
            gv = encode_str(v, enc_D) + ("a" * pad_len)
            assert R_plus(f1_u, gv) == R_star(u, v)
        # Verify flipping any padding bit breaks R_plus
        sample_gv = encode_str("u" * p_star(len(u)), enc_D) + ("a" * pad_len)
        bad_pad = sample_gv[:-1] + "b"
        assert not R_plus(f1_u, bad_pad)

    # Check L_A <=_ptime L_plus bijections on u of length <= 3
    for L in range(4):
        for ut in product("01", repeat=L):
            u = "".join(ut)
            f2_u = "1" + u
            n = len(f2_u)
            ms_a = models_A(u, A)
            mapped = set()
            for w in ms_a:
                gw = ("a" if w[0] == "a" else "b") * p_plus(n)
                assert len(gw) == p_plus(n)
                assert R_plus(f2_u, gw)
                mapped.add(gw)
            assert len(mapped) == len(ms_a)
            assert R_plus(f2_u, "a" * p_plus(n))
            assert R_plus(f2_u, "b" * p_plus(n)) == (u in A)
            assert not R_plus(f2_u, "a" * (p_plus(n) - 1) + "b")

    print("PASS: Lemma 2 disjoint union verified (exact length, disjoint alphabets, bijections g1 and g2)")


def verify_theorem4_e2_identity():
    for sz in range(5):
        items = list(range(sz))
        ge2 = any(x != y for x in items for y in items)
        ge3 = any(x != y and y != z and x != z for x in items for y in items for z in items)
        e2 = ge2 and (not ge3)
        assert e2 == (sz == 2)
    print("PASS: Theorem 4 E_2 == E_{>=2} & ~E_{>=3} verified for sizes 0..4")


def main():
    verify_lemma1()
    verify_theorem2_diagonalization()
    verify_lemma2_disjoint_union()
    verify_theorem4_e2_identity()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
