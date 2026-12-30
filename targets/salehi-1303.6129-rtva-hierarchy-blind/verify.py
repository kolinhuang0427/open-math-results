"""Exact zero-float verification of PROOF.md.

Checks:
1. Lemma 1 (1-state collapse of m-state rtDVA(k) to 1-state rtDVA(m*k)) on
   randomized machines across (m, k) pairs, both with and without left
   endmarker processing, including m=1 and Q_a=empty.
2. Lemma 1 monotonicity padding (1-state rtDVA(d) -> 1-state rtDVA(d+1)).
3. Lemma 2 base case: K_1 recognized by explicit 1-state rtDVA(1) (both with
   and without cent transition), exhaustive up to length 7.
4. Lemma 4 p-adic lifting:
   - K_1 -> K_2 (exhaustive up to length 5 over Sigma_2, |Sigma_2|=6, plus
     randomized words of length 6..14).
   - K_2 -> K_3 (exhaustive up to length 4 over Sigma_3, |Sigma_3|=11, plus
     randomized words of length 5..14).
   - Lifting a 1-state rtDVA(2) for K_1 (with nontrivial rational denominators) to K_2.
   - Negative control: choosing a prime p that DIVIDES a denominator of V breaks
     exact recognition (false positive on a pi-free word when x_end[1] = 1 - 1/p).
5. Lemma 3 numerical bounds:
   - Sauer-Shelah polynomial bound sum_{j=0}^d C(m0, j) <= (m0 + 1)^d.
   - 17 * d^2 < 2^(5*d) and 2^m > (m + 1)^(3*d) for m = 16*d^2 .. 16*d^2 + 5,
     for 1 <= d <= 50.
   - Exact Bernoulli inequality step check.
6. Remark 2 sanity check: 1-state rtNBVA(4) simulation of a 4-state DFA (exhaustive
   over {a, b}^{<= 5}, unpruned up to length 4).
"""

from fractions import Fraction
from itertools import product
from math import comb
import random


CENT = "<CENT>"
DOLLAR = "<DOLLAR>"


def vec_mat(v, M):
    k = len(M[0])
    out = [Fraction(0)] * k
    for i, vi in enumerate(v):
        if vi:
            row = M[i]
            for j in range(k):
                out[j] += vi * row[j]
    return tuple(out)


def mat_mul(A, B):
    r = len(A)
    c = len(B[0])
    mid = len(B)
    return tuple(
        tuple(sum(A[i][t] * B[t][j] for t in range(mid)) for j in range(c))
        for i in range(r)
    )


def eye(n):
    return tuple(
        tuple(Fraction(1 if i == j else 0) for j in range(n)) for i in range(n)
    )


def zero_mat(r, c):
    return tuple(tuple(Fraction(0) for _ in range(c)) for _ in range(r))


def run_rtdva(m, k, delta, q_start, q_accept, v0, word, use_cent=True):
    q = q_start
    v = tuple(v0)
    tape = ([CENT] if use_cent else []) + list(word) + [DOLLAR]
    for sym in tape:
        omega = "=" if v[0] == 1 else "!="
        q, M = delta[(q, sym, omega)]
        v = vec_mat(v, M)
    return (q in q_accept) and (v[0] == 1)


def collapse_to_one_state(m, k, alphabet, delta, q_accept, v0, use_cent=True):
    """Lemma 1 construction; assumes start state is 0."""
    s = m * k
    P = [[Fraction(1 if i == j else 0) for j in range(s)] for i in range(s)]
    Pinv = [[Fraction(1 if i == j else 0) for j in range(s)] for i in range(s)]
    for a in range(1, m):
        P[a * k][0] = Fraction(1)
        Pinv[a * k][0] = Fraction(-1)
    P = tuple(tuple(r) for r in P)
    Pinv = tuple(tuple(r) for r in Pinv)
    assert mat_mul(P, Pinv) == eye(s)
    assert mat_mul(Pinv, P) == eye(s)

    iota1_v0 = tuple(v0) + (Fraction(0),) * (s - k)
    v0_p = vec_mat(iota1_v0, P)

    syms = ([CENT] if use_cent else []) + list(alphabet)
    delta_p = {}
    for sym in syms:
        for omega in ("=", "!="):
            B = [[Fraction(0) for _ in range(s)] for _ in range(s)]
            for a in range(m):
                j, M = delta[(a, sym, omega)]
                for r in range(k):
                    for c in range(k):
                        B[a * k + r][j * k + c] = M[r][c]
            B_t = tuple(tuple(row) for row in B)
            delta_p[(0, sym, omega)] = (0, mat_mul(mat_mul(Pinv, B_t), P))

    for omega in ("=", "!="):
        B = [[Fraction(0) for _ in range(s)] for _ in range(s)]
        for a in range(m):
            j, M = delta[(a, DOLLAR, omega)]
            if j in q_accept:
                for r in range(k):
                    for c in range(k):
                        B[a * k + r][j * k + c] = M[r][c]
        B_t = tuple(tuple(row) for row in B)
        delta_p[(0, DOLLAR, omega)] = (0, mat_mul(mat_mul(Pinv, B_t), P))

    return s, delta_p, {0}, v0_p


def test_lemma1():
    rng = random.Random(20261230)
    vals = [Fraction(a, b) for a in (-2, -1, 0, 1, 2) for b in (1, 2, 3)]
    alphabet = ("a", "b")
    for use_cent in (True, False):
        for m, k in ((1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (3, 2)):
            for trial in range(5):
                delta = {}
                syms = ([CENT] if use_cent else []) + list(alphabet) + [DOLLAR]
                for q in range(m):
                    for sym in syms:
                        for omega in ("=", "!="):
                            qn = rng.randrange(m)
                            M = tuple(
                                tuple(rng.choice(vals) for _ in range(k))
                                for _ in range(k)
                            )
                            delta[(q, sym, omega)] = (qn, M)
                if trial == 0:
                    q_accept = set()
                elif trial == 1:
                    q_accept = set(range(m))
                else:
                    q_accept = {q for q in range(m) if rng.choice((True, False))}
                v0 = tuple(rng.choice(vals) for _ in range(k))
                if trial % 2 == 0:
                    v0 = (Fraction(1),) + v0[1:]
                s, dp, qap, v0p = collapse_to_one_state(
                    m, k, alphabet, delta, q_accept, v0, use_cent=use_cent
                )
                assert s == m * k
                for length in range(6):
                    for w in product(alphabet, repeat=length):
                        r1 = run_rtdva(m, k, delta, 0, q_accept, v0, w, use_cent)
                        r2 = run_rtdva(1, s, dp, 0, qap, v0p, w, use_cent)
                        assert r1 == r2, (use_cent, m, k, trial, w, r1, r2)

                # Also check padding monotonicity d -> d + 1 on the collapsed machine.
                v0_pad = v0p + (Fraction(0),)
                dp_pad = {}
                for key, (_, M) in dp.items():
                    Mp = tuple(row + (Fraction(0),) for row in M) + (
                        (Fraction(0),) * (s + 1),
                    )
                    dp_pad[key] = (0, Mp)
                for length in range(5):
                    for w in product(alphabet, repeat=length):
                        r2 = run_rtdva(1, s, dp, 0, qap, v0p, w, use_cent)
                        r3 = run_rtdva(1, s + 1, dp_pad, 0, qap, v0_pad, w, use_cent)
                        assert r2 == r3


def sigma_N(N):
    pis = tuple(("pi", s) for s in range(1, N + 1))
    fs = tuple(("f", frozenset(s for s in range(1, N + 1) if (mask >> (s - 1)) & 1))
               for mask in range(1 << N))
    return pis + fs


def in_K_N(N, word):
    pi_hits = [sym[1] for sym in word if sym[0] == "pi"]
    if len(pi_hits) != 1:
        return False
    s = pi_hits[0]
    if not (1 <= s <= N):
        return False
    for sym in word:
        if sym[0] == "f" and s not in sym[1]:
            return False
    return True


def build_V1(use_cent=True):
    delta = {}
    if use_cent:
        for omega in ("=", "!="):
            delta[(0, CENT, omega)] = (0, ((Fraction(1),),))
    for omega in ("=", "!="):
        delta[(0, ("f", frozenset({1})), omega)] = (0, ((Fraction(1),),))
        delta[(0, ("f", frozenset()), omega)] = (0, ((Fraction(0),),))
    delta[(0, ("pi", 1), "=")] = (0, ((Fraction(0),),))
    delta[(0, ("pi", 1), "!=")] = (0, ((Fraction(1, 2),),))
    delta[(0, DOLLAR, "=")] = (0, ((Fraction(1),),))
    delta[(0, DOLLAR, "!=")] = (0, ((Fraction(0),),))
    return 1, delta, {0}, (Fraction(2),)


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def smallest_avoiding_prime(v0, delta):
    denoms = {x.denominator for x in v0}
    for _, M in delta.values():
        for row in M:
            for x in row:
                denoms.add(x.denominator)
    p = 2
    while True:
        if is_prime(p) and all(dn % p != 0 for dn in denoms):
            return p
        p += 1


def lift_machine(N, d, delta, v0, p, use_cent=True):
    """Lemma 4 construction: 1-state rtDVA(d) for K_N -> 1-state rtDVA(d+1) for K_{N+1}."""
    new_v0 = tuple(v0) + (Fraction(1),)
    new_delta = {}

    def diag_pad(M, val):
        return tuple(row + (Fraction(0),) for row in M) + (
            (Fraction(0),) * d + (Fraction(val),),
        )

    if use_cent:
        for omega in ("=", "!="):
            new_delta[(0, CENT, omega)] = (0, diag_pad(delta[(0, CENT, omega)][1], 1))

    for mask in range(1 << (N + 1)):
        T = frozenset(s for s in range(1, N + 2) if (mask >> (s - 1)) & 1)
        Tp = T - {N + 1}
        beta = 1 if (N + 1) in T else 0
        for omega in ("=", "!="):
            new_delta[(0, ("f", T), omega)] = (
                0,
                diag_pad(delta[(0, ("f", Tp), omega)][1], beta),
            )

    for s in range(1, N + 1):
        for omega in ("=", "!="):
            new_delta[(0, ("pi", s), omega)] = (
                0,
                diag_pad(delta[(0, ("pi", s), omega)][1], 0),
            )

    zdd = zero_mat(d, d)
    for omega in ("=", "!="):
        new_delta[(0, ("pi", N + 1), omega)] = (0, diag_pad(zdd, p))

    new_delta[(0, DOLLAR, "=")] = (0, diag_pad(delta[(0, DOLLAR, "=")][1], 0))
    M_d_neq = delta[(0, DOLLAR, "!=")][1]
    bottom = (Fraction(1, p),) + (Fraction(0),) * d
    new_delta[(0, DOLLAR, "!=")] = (
        0,
        tuple(row + (Fraction(0),) for row in M_d_neq) + (bottom,),
    )
    return d + 1, new_delta, {0}, new_v0


def test_lemmas_2_and_4():
    rng = random.Random(13036129)
    for use_cent in (True, False):
        # Lemma 2: K_1
        d1, del1, qa1, v1 = build_V1(use_cent=use_cent)
        sig1 = sigma_N(1)
        for length in range(8):
            for w in product(sig1, repeat=length):
                assert run_rtdva(1, d1, del1, 0, qa1, v1, w, use_cent) == in_K_N(1, w)

        # Lemma 4: K_1 -> K_2
        p1 = smallest_avoiding_prime(v1, del1)
        assert p1 == 3
        d2, del2, qa2, v2 = lift_machine(1, d1, del1, v1, p1, use_cent=use_cent)
        sig2 = sigma_N(2)
        for length in range(6):
            for w in product(sig2, repeat=length):
                assert run_rtdva(1, d2, del2, 0, qa2, v2, w, use_cent) == in_K_N(2, w)
        for _ in range(3000):
            length = rng.randint(6, 14)
            w = tuple(rng.choice(sig2) for _ in range(length))
            assert run_rtdva(1, d2, del2, 0, qa2, v2, w, use_cent) == in_K_N(2, w)

        # Lemma 4: K_2 -> K_3
        p2 = smallest_avoiding_prime(v2, del2)
        assert p2 == 5
        d3, del3, qa3, v3 = lift_machine(2, d2, del2, v2, p2, use_cent=use_cent)
        sig3 = sigma_N(3)
        for length in range(5):
            for w in product(sig3, repeat=length):
                assert run_rtdva(1, d3, del3, 0, qa3, v3, w, use_cent) == in_K_N(3, w)
        for _ in range(3000):
            length = rng.randint(5, 14)
            w = tuple(rng.choice(sig3) for _ in range(length))
            assert run_rtdva(1, d3, del3, 0, qa3, v3, w, use_cent) == in_K_N(3, w)

    # Negative control: V1' recognizing K_1 where pi-free word hits x_end[1] = 1 - 1/3 = 2/3,
    # so choosing bad prime p = 3 MUST fail on empty word epsilon!
    _, del_bad, _, v_bad = build_V1(use_cent=True)
    del_bad[(0, DOLLAR, "!=")] = (0, ((Fraction(1, 3),),))  # 2*(1/3)=2/3 != 1, 0*(1/3)=0
    for length in range(6):
        for w in product(sigma_N(1), repeat=length):
            assert run_rtdva(1, 1, del_bad, 0, {0}, v_bad, w, True) == in_K_N(1, w)
    # With bad p = 3 (divides denominator 3), epsilon gets 2/3 + 1/3 = 1 -> false accept!
    _, del_fail, _, v_fail = lift_machine(1, 1, del_bad, v_bad, p=3, use_cent=True)
    assert run_rtdva(1, 2, del_fail, 0, {0}, v_fail, (), True) is True
    assert in_K_N(2, ()) is False
    # With good p = 5, K_2 is recognized exactly!
    p_ok = smallest_avoiding_prime(v_bad, del_bad)
    assert p_ok == 5
    _, del_ok, _, v_ok = lift_machine(1, 1, del_bad, v_bad, p=p_ok, use_cent=True)
    for length in range(5):
        for w in product(sigma_N(2), repeat=length):
            assert run_rtdva(1, 2, del_ok, 0, {0}, v_ok, w, True) == in_K_N(2, w)

    # Verify a non-trivial 2-state rtDVA(1) for K_1 collapsed to 1-state rtDVA(2) lifts cleanly to K_2.
    # States: 0 (before pi_1), 1 (after pi_1); v0 = [1], f_empty multiplies by 0.
    del_2s = {}
    for q in (0, 1):
        for omega in ("=", "!="):
            del_2s[(q, CENT, omega)] = (q, ((Fraction(1),),))
            del_2s[(q, ("f", frozenset({1})), omega)] = (q, ((Fraction(1),),))
            del_2s[(q, ("f", frozenset()), omega)] = (q, ((Fraction(0),),))
            del_2s[(q, DOLLAR, omega)] = (q, ((Fraction(1),),))
        del_2s[(q, ("pi", 1), "=")] = (1 if q == 0 else 1, ((Fraction(1 if q == 0 else 0),),))
        del_2s[(q, ("pi", 1), "!=")] = (q, ((Fraction(0),),))
    s_c, del_c, qa_c, v_c = collapse_to_one_state(2, 1, sigma_N(1), del_2s, {1}, (Fraction(1),), True)
    assert s_c == 2
    for length in range(6):
        for w in product(sigma_N(1), repeat=length):
            assert run_rtdva(1, 2, del_c, 0, qa_c, v_c, w, True) == in_K_N(1, w)
    p_c = smallest_avoiding_prime(v_c, del_c)
    assert p_c == 2
    _, del_cl, _, v_cl = lift_machine(1, 2, del_c, v_c, p=p_c, use_cent=True)
    for length in range(5):
        for w in product(sigma_N(2), repeat=length):
            assert run_rtdva(1, 3, del_cl, 0, {0}, v_cl, w, True) == in_K_N(2, w)


def test_lemma3_bounds():
    for d in range(1, 51):
        assert 17 * d * d < (1 << (5 * d))
        for m in range(16 * d * d, 16 * d * d + 6):
            assert (1 << m) > (m + 1) ** (3 * d)
            lhs = Fraction(m + 1, m + 2) ** (3 * d)
            assert lhs >= Fraction(1) - Fraction(3 * d, m + 2) > Fraction(13, 16) > Fraction(1, 2)
    for d in range(1, 12):
        for m0 in range(0, 25):
            ss = sum(comb(m0, j) for j in range(d + 1))
            assert ss <= (m0 + 1) ** d


def test_remark2_rtnbva4():
    """Verify 1-state rtNBVA(4) sum-of-squares simulation on a 4-state DFA."""
    # States 1..4, start 1, accept {1, 3}
    dfa = {
        (1, "a"): 2, (1, "b"): 3,
        (2, "a"): 4, (2, "b"): 1,
        (3, "a"): 3, (3, "b"): 2,
        (4, "a"): 1, (4, "b"): 4,
    }
    q0 = 1
    acc = {1, 3}

    def step_mat(q, qp):
        # (S, x, x^2, 1) -> (S + x^2 - 2*q*x + q^2, qp, qp^2, 1)
        return (
            (Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(-2 * q), Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(q * q), Fraction(qp), Fraction(qp * qp), Fraction(1)),
        )

    def end_mat(qa):
        # (S, x, x^2, 1) -> (S + x^2 - 2*qa*x + qa^2 + 1, 0, 0, 0)
        return (
            (Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(-2 * qa), Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(qa * qa + 1), Fraction(0), Fraction(0), Fraction(0)),
        )

    trans = {
        sym: [step_mat(q, dfa[(q, sym)]) for q in range(1, 5)]
        for sym in ("a", "b")
    }
    ends = [end_mat(qa) for qa in acc]
    v_init = (Fraction(0), Fraction(q0), Fraction(q0 * q0), Fraction(1))

    for length in range(6):
        for w in product(("a", "b"), repeat=length):
            qd = q0
            for ch in w:
                qd = dfa[(qd, ch)]
            want = qd in acc

            # Track only vectors with S == 0 (since S is monotonically nondecreasing >= 0,
            # no S > 0 branch can ever reach S_end + 1 == 1) AND also verify without pruning up to len 4!
            if length <= 4:
                states = {v_init}
                for ch in w:
                    nxt = set()
                    for v in states:
                        for M in trans[ch]:
                            vn = vec_mat(v, M)
                            assert vn[0] >= v[0]
                            nxt.add(vn)
                    states = nxt
                got = any(vec_mat(v, M)[0] == 1 for v in states for M in ends)
                assert got == want, (w, got, want)
            else:
                states = {v_init}
                for ch in w:
                    nxt = set()
                    for v in states:
                        for M in trans[ch]:
                            vn = vec_mat(v, M)
                            assert vn[0] >= v[0]
                            if vn[0] == 0:
                                nxt.add(vn)
                    states = nxt
                got = any(vec_mat(v, M)[0] == 1 for v in states for M in ends)
                assert got == want, (w, got, want)


if __name__ == "__main__":
    test_lemma1()
    print("PASS: Lemma 1 (1-state collapse + monotonicity padding)")
    test_lemmas_2_and_4()
    print("PASS: Lemmas 2 & 4 (K_1, K_1->K_2->K_3, negative p-adic control, collapsed lift)")
    test_lemma3_bounds()
    print("PASS: Lemma 3 (Sauer-Shelah + 2^m > (m+1)^(3d) + Bernoulli bounds)")
    test_remark2_rtnbva4()
    print("PASS: Remark 2 (1-state rtNBVA(4) sum-of-squares DFA simulation)")
    print("ALL CHECKS PASSED")
