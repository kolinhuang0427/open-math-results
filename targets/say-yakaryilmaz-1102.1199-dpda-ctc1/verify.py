"""Exact zero-float verifier for targets/say-yakaryilmaz-1102.1199-dpda-ctc1/PROOF.md.

Verifies:
  1. All 16 deterministic (a0, o0, a1, o1) tuples using exact Fraction stationary
     distribution solving for M_w = ((1-o0, 1-o1), (o0, o1)):
     - exact 4 forbidden tuples, exact 12 legal tuples,
     - exact zero-error collapse (accept prob in {0, 1} for every stationary dist),
     - exact IFF formula L = P10 U Q11 U (P11 cap Q10) and complement L^c = P00 U Q01 U (P01 cap Q00),
     - exact verification of DCFL U DCFL, DCFL cap DCFL, and hybrid L1 U (L2 cap L3) encodings.
  2. Explicit real-time (zero epsilon-move) DPDA_CTC1 machine for
       L_wit = 0.{a^n b^n c^n : n>=0} U 1.{a^i b^j c^k : i=j or i=k}
     tested on ALL strings of length <= 5 over {0,1,a,b,c} (3906 strings), ALL strings
     in 0{a,b,c}^{<=6} and 1{a,b,c}^{<=6}, plus structured a^i b^j c^k words with i,j,k <= 10.
  3. Exact Ogden's lemma pumping arithmetic for K = {a^i b^j c^k : i != j and i != k}.
"""
from fractions import Fraction
import itertools
import math


def stationary_dists(o0, o1):
    """Return list of extreme stationary distributions (p0, p1) of ((1-o0, 1-o1), (o0, o1))."""
    if o0 == 0 and o1 == 0:
        return [(Fraction(1), Fraction(0))]
    if o0 == 1 and o1 == 1:
        return [(Fraction(0), Fraction(1))]
    if o0 == 0 and o1 == 1:
        # Identity matrix: all convex combinations of (1,0) and (0,1)
        return [(Fraction(1), Fraction(0)), (Fraction(0), Fraction(1))]
    # o0 == 1, o1 == 0: swap matrix
    return [(Fraction(1, 2), Fraction(1, 2))]


def eval_ctc(a0, o0, a1, o1, tau=Fraction(2, 3)):
    dists = stationary_dists(o0, o1)
    # Double-check each returned vector is genuinely a fixed point of M_w
    m00, m01 = Fraction(1 - o0), Fraction(1 - o1)
    m10, m11 = Fraction(o0), Fraction(o1)
    probs = []
    for p0, p1 in dists:
        assert m00 * p0 + m01 * p1 == p0
        assert m10 * p0 + m11 * p1 == p1
        assert p0 + p1 == 1 and p0 >= 0 and p1 >= 0
        probs.append(p0 * a0 + p1 * a1)
    if all(p >= tau for p in probs):
        assert all(p == 1 for p in probs), f"Not zero error! {(a0, o0, a1, o1)} {probs}"
        return 1
    if all(p <= 1 - tau for p in probs):
        assert all(p == 0 for p in probs), f"Not zero error! {(a0, o0, a1, o1)} {probs}"
        return 0
    return None


def verify_outcome_table():
    forbidden = set()
    legal_acc = set()
    legal_rej = set()
    for a0, o0, a1, o1 in itertools.product((0, 1), repeat=4):
        res = eval_ctc(a0, o0, a1, o1)
        # Also verify threshold-invariance for any tau = 1/2 + eps
        res_tight = eval_ctc(a0, o0, a1, o1, tau=Fraction(501, 1000))
        assert res == res_tight
        # Check exact formula
        is_forb = (a0, o0, a1, o1) in {(1, 0, 0, 1), (0, 0, 1, 1), (1, 1, 0, 0), (0, 1, 1, 0)}
        if res is None:
            assert is_forb
            forbidden.add((a0, o0, a1, o1))
        else:
            assert not is_forb
            in_L = ((a0, o0) == (1, 0)) or ((a1, o1) == (1, 1)) or ((a0, o0) == (1, 1) and (a1, o1) == (1, 0))
            in_Lc = ((a0, o0) == (0, 0)) or ((a1, o1) == (0, 1)) or ((a0, o0) == (0, 1) and (a1, o1) == (0, 0))
            assert in_L != in_Lc
            assert res == (1 if in_L else 0)
            # Check theorem:detub decomposition P10 U ((P01 U P11) cap (Q10 U Q11))
            in_detub = ((a0, o0) == (1, 0)) or (o0 == 1 and a1 == 1)
            assert res == (1 if in_detub else 0)
            # Check complement symmetry
            assert eval_ctc(1 - a0, o0, 1 - a1, o1) == 1 - res
            if res == 1:
                legal_acc.add((a0, o0, a1, o1))
            else:
                legal_rej.add((a0, o0, a1, o1))
    assert len(forbidden) == 4 and len(legal_acc) == 6 and len(legal_rej) == 6

    # Check DCFL U DCFL, DCFL cap DCFL, and hybrid L1 U (L2 cap L3) (with L1 cap L2 = empty, L1 <= L3)
    for b1, b2 in itertools.product((0, 1), repeat=2):
        # Union: branch0 = (b1, 1-b1), branch1 = (b2, b2)
        assert eval_ctc(b1, 1 - b1, b2, b2) == (b1 | b2)
        # Intersection: branch0 = (b1, b1), branch1 = (b2, 1-b2)
        assert eval_ctc(b1, b1, b2, 1 - b2) == (b1 & b2)
    for l1, l2, l3 in itertools.product((0, 1), repeat=3):
        if l1 and l2:
            continue
        if l1 and not l3:
            continue
        a0, o0 = (1, 0) if l1 else ((1, 1) if l2 else (0, 0))
        a1, o1 = (1, 0) if l3 else (0, 1)
        assert eval_ctc(a0, o0, a1, o1) == (l1 | (l2 & l3))
    print("PASS Theorem 1: all 16 tuples, zero-error collapse, complement, IFF, and encodings verified")


def run_rt_dpda_mode(word, mode):
    """Explicit real-time DPDA (no epsilon moves) returning (a, o) upon reading '$'.

    mode in {'L_ij', 'L_jk', 'L_ik'}: accepts iff word in a*b*c* with the corresponding equality.
    Stack is a list of 'X' on top of bottom marker 'Z'.
    """
    phase = 0  # 0=reading a's, 1=reading b's, 2=reading c's, 3=dead
    stack = ["Z"]
    for ch in word:
        if phase == 3:
            continue
        if ch not in ("a", "b", "c"):
            phase = 3
            continue
        sym_ph = {"a": 0, "b": 1, "c": 2}[ch]
        if sym_ph < phase:
            phase = 3
            continue
        phase = sym_ph
        if mode == "L_ij":
            if ch == "a":
                stack.append("X")
            elif ch == "b":
                if stack[-1] == "X":
                    stack.pop()
                else:
                    phase = 3
            # ignore 'c'
        elif mode == "L_jk":
            if ch == "b":
                stack.append("X")
            elif ch == "c":
                if stack[-1] == "X":
                    stack.pop()
                else:
                    phase = 3
            # ignore 'a'
        elif mode == "L_ik":
            if ch == "a":
                stack.append("X")
            elif ch == "c":
                if stack[-1] == "X":
                    stack.pop()
                else:
                    phase = 3
            # ignore 'b'
        else:
            raise ValueError(mode)
    return 1 if (phase != 3 and stack == ["Z"]) else 0


def run_lwit_ctc1(word, ctc_bit):
    """Explicit real-time DPDA_CTC1 for L_wit returning (a, o)."""
    if not word:
        return (0, 0)
    first = word[0]
    rest = word[1:]
    if first == "0":
        if ctc_bit == 0:
            acc = run_rt_dpda_mode(rest, "L_ij")
            return (1, 1) if acc else (0, 0)
        else:
            acc = run_rt_dpda_mode(rest, "L_jk")
            return (1, 0) if acc else (0, 1)
    elif first == "1":
        if ctc_bit == 0:
            acc = run_rt_dpda_mode(rest, "L_ij")
            return (1, 0) if acc else (0, 1)
        else:
            acc = run_rt_dpda_mode(rest, "L_ik")
            return (1, 1) if acc else (0, 0)
    else:
        return (0, 0)


def in_lwit_spec(word):
    if not word or word[0] not in ("0", "1"):
        return 0
    tag, rest = word[0], word[1:]
    # Check rest in a* b* c*
    i = 0
    while i < len(rest) and rest[i] == "a":
        i += 1
    ca = i
    while i < len(rest) and rest[i] == "b":
        i += 1
    cb = i - ca
    while i < len(rest) and rest[i] == "c":
        i += 1
    cc = i - ca - cb
    if i != len(rest):
        return 0
    if tag == "0":
        return 1 if (ca == cb == cc) else 0
    return 1 if (ca == cb or ca == cc) else 0


def verify_lwit():
    tested = 0
    # All strings of length <= 5 over {0,1,a,b,c}
    alpha = "01abc"
    for L in range(6):
        for tup in itertools.product(alpha, repeat=L):
            w = "".join(tup)
            a0, o0 = run_lwit_ctc1(w, 0)
            a1, o1 = run_lwit_ctc1(w, 1)
            got = eval_ctc(a0, o0, a1, o1)
            assert got is not None and got == in_lwit_spec(w), (w, a0, o0, a1, o1, got)
            tested += 1
    # All strings in 0{a,b,c}^{<=6} and 1{a,b,c}^{<=6}
    for tag in ("0", "1"):
        for L in range(7):
            for tup in itertools.product("abc", repeat=L):
                w = tag + "".join(tup)
                a0, o0 = run_lwit_ctc1(w, 0)
                a1, o1 = run_lwit_ctc1(w, 1)
                got = eval_ctc(a0, o0, a1, o1)
                assert got is not None and got == in_lwit_spec(w), (w, a0, o0, a1, o1, got)
                tested += 1
    # Structured a^i b^j c^k with i, j, k in 0..10
    for tag in ("0", "1"):
        for i in range(11):
            for j in range(11):
                for k in range(11):
                    w = tag + "a" * i + "b" * j + "c" * k
                    a0, o0 = run_lwit_ctc1(w, 0)
                    a1, o1 = run_lwit_ctc1(w, 1)
                    got = eval_ctc(a0, o0, a1, o1)
                    assert got is not None and got == in_lwit_spec(w)
                    tested += 1
    print(f"PASS Theorem 2: explicit real-time DPDA_CTC1 for L_wit verified on {tested} words (zero error)")


def verify_ogden():
    for p in range(1, 9):
        pf = math.factorial(p)
        # z = a^p b^{p+pf} c^{p+pf} in K
        assert p != p + pf
        for s in range(1, p + 1):
            assert pf % s == 0
            r = 1 + pf // s
            assert r >= 2
            na = p + (r - 1) * s
            assert na == p + pf
            # Case q = 0 (any t >= 0): nc = p + pf == na -> not in K
            # Case t = 0 (any q >= 0): nb = p + pf == na -> not in K
    print("PASS Ogden lemma arithmetic verified for p = 1..8")


def main():
    verify_outcome_table()
    verify_lwit()
    verify_ogden()
    print("ALL CHECKS PASSED!")


if __name__ == "__main__":
    main()
