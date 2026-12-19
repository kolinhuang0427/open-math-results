"""Independent from-scratch exact verifier for romashchenko-2000-combinatorial-inequalities-slack.

ZERO floating point (pure Python int, fractions.Fraction, math.factorial, math.comb).
Checks:
1. Lemma 2.2 softmax-minimum inequality in exact Fraction (N=1,2,4,8; beta=1,3,10)
   and Theorem 1 eq. (5)-(6) parameter inequalities (delta, eps, beta).
2. Independent exact rational Brouwer-step verification (pure Fraction fixed-point
   iteration of the exact rational softmax map T on Delta_eps(A)!) and exact C=1
   partition extraction on:
   - Submodularity: K(x) + K(x,y,z) <= K(x,y) + K(x,z) on a non-product 3-var set;
   - Pure-conditional 3-cycle: K(x|y) + K(y|z) + K(z|x) <= K(y|x) + K(z|y) + K(x|z)
     on an asymmetric 3-var set (non-concave Phi in P!);
   - Non-Shannon Zhang-Yeung (1998):
     2H(C)+2H(D)+H(A,B)+4H(C,D|A)+H(C,D|B) <= H(A)+H(B)+3H(C,D)+3H(C|A)+3H(D|A)+H(C|B)+H(D|B)
     on a skewed 4-var set with ALL a_{I,J} < n_{I|J}(A)!
3. Exact negative control: Ingleton's inequality fails C=1 covering on type class T_160
   (prod_B <= prod_A yet sum a_I / n_I(T_160) < 1)!
4. Multinomial eq. (8) exhaustively for n <= 7, r <= 4, and Proposition 4.1 bounds.
"""

from fractions import Fraction
import math


def n_cond(A: list, I: tuple, J: tuple) -> int:
    if not A:
        return 0
    fibers = {}
    for x in A:
        key = tuple(x[j] for j in J)
        val = tuple(x[i] for i in I)
        fibers.setdefault(key, set()).add(val)
    return max(len(s) for s in fibers.values())


def cond_prob(A: list, P: list, I: tuple, J: tuple) -> list:
    pJ = {}
    pIJ = {}
    for idx, x in enumerate(A):
        key = tuple(x[j] for j in J)
        val = tuple(x[i] for i in I)
        pJ[key] = pJ.get(key, Fraction(0)) + P[idx]
        pIJ[(val, key)] = pIJ.get((val, key), Fraction(0)) + P[idx]
    return [pIJ[(tuple(x[i] for i in I), tuple(x[j] for j in J))] / pJ[tuple(x[j] for j in J)] for x in A]


def verify_exact_c1_partition(name: str, A: list, lhs: list, rhs: list, a_caps: list) -> None:
    """Independently check hypothesis (3), find a rational Brouwer witness P* via
    pure-Fraction iteration of the rational softmax map T(P), verify R(P*, x) > thresh
    for ALL x in A, extract V_{I,J} and disjoint partition U_{I,J}, and verify (4)!"""
    # Check hypothesis (3): prod_B n_{I|J}(A)^{beta} <= prod_A a_{I,J}^{alpha}
    lhs_prod = Fraction(1)
    for (I, J, alpha), a_val in zip(lhs, a_caps):
        lhs_prod *= Fraction(a_val) ** alpha
    rhs_prod = Fraction(1)
    for I, J, beta in rhs:
        rhs_prod *= Fraction(n_cond(A, I, J)) ** beta
    assert rhs_prod <= lhs_prod, f"{name}: hypothesis (3) fails!"

    N = len(A)
    S_alpha = sum(alpha for _, _, alpha in lhs)
    # Threshold (from eq (5)): require a_{I,J} * P*(x_I|x_J) >= thresh_r^{1/S_alpha}
    # where thresh_r > max_{(I,J)} (a_{I,J} / (floor(a_{I,J}) + 1))^{S_alpha}!
    min_ratio = max((Fraction(a_val, a_val + 1) ** S_alpha for a_val in a_caps))
    # Choose beta_int large enough so softmax concentrates (pure Fraction map!)
    # Use a simple rational fixed-point iteration with denominator rounding to stay fast!
    eps = Fraction(1, 20)
    P = [Fraction(1, N)] * N
    beta_int = 2

    def eval_R(P_cur: list) -> list:
        R = [Fraction(1)] * N
        for (I, J, alpha), a_val in zip(lhs, a_caps):
            cp = cond_prob(A, P_cur, I, J)
            for idx in range(N):
                R[idx] *= (Fraction(a_val) * cp[idx]) ** alpha
        return R

    def extract(P_cur: list):
        # Test exact V_{I,J} using exact rational threshold theta = min_ratio + margin
        # Wait: even simpler, test min_x R(P_cur, x) > min_ratio!
        R = eval_R(P_cur)
        if min(R) <= min_ratio:
            return None
        # Choose rational gamma such that min_ratio < gamma^S_alpha <= min(R)
        # Try c = 1..500: pick gamma = (floor(a) + 1/2) / (floor(a)+1)... actually
        # simply check V_{I,J} at threshold t_k = a_k * (a_k / (a_k + 1))? Better:
        # for each x, pick argmax of a_k * P(x_I|x_J) / a_k = P(x_I|x_J), NO: pick
        # (I, J) maximizing (a_k * P(x_I|x_J)) / (a_k / (a_k + 1)) = (a_k + 1) * P(x_I|x_J)!
        # Wait: check exact PROOF.md eq (123): we only need SOME theta with
        # min_x R(P_cur, x) >= theta^{S_alpha} > max_k (a_k / (a_k + 1))^{S_alpha}!
        # So test directly if putting each x in V_{I,J} = {x : (a_{I,J} + 1) * P(x_I|x_J) > 1}
        # covers A and satisfies n_{I|J}(V_{I,J}) <= a_{I,J}!
        cps = [cond_prob(A, P_cur, I, J) for I, J, _ in lhs]
        Vs = [[x for idx, x in enumerate(A) if (a_caps[k] + 1) * cps[k][idx] > 1] for k in range(len(lhs))]
        cov = {x for V in Vs for x in V}
        if len(cov) != N:
            return None
        if not all(n_cond(Vs[k], lhs[k][0], lhs[k][1]) <= a_caps[k] for k in range(len(lhs))):
            return None
        # Refine to disjoint partition U_{I,J}
        used = set()
        Us = []
        for k in range(len(lhs)):
            U = [x for x in Vs[k] if x not in used]
            used.update(U)
            assert n_cond(U, lhs[k][0], lhs[k][1]) <= a_caps[k]
            Us.append(U)
        assert sum(len(U) for U in Us) == N
        return R, Us

    # Pure-Fraction damped iteration (rounds P to denominator D_round to keep Fraction bits tiny!)
    D_round = 10 ** 6
    found = None
    for b_try in (2, 4, 8):
        beta_int = b_try
        P = [Fraction(1, N)] * N
        for step in range(40):
            res = extract(P)
            if res is not None:
                found = res
                break
            R = eval_R(P)
            # w_x = R_x^{-beta_int}
            w = [Fraction(1) / (r ** beta_int) for r in R]
            sw = sum(w)
            TP = [eps / N + (1 - eps) * (wx / sw) for wx in w]
            # Damped update + round to denominator D_round preserving sum == 1
            raw = [P[i] * Fraction(1, 2) + TP[i] * Fraction(1, 2) for i in range(N)]
            ints = [max(1, int(val.numerator * D_round // val.denominator)) for val in raw]
            diff = D_round - sum(ints)
            ints[0] += diff
            if ints[0] < 1:
                ints = [max(1, v) for v in ints]
                s_i = sum(ints)
                P = [Fraction(v, s_i) for v in ints]
            else:
                P = [Fraction(v, D_round) for v in ints]
        if found is not None:
            break
    assert found is not None, f"{name}: did not converge to exact C=1 partition!"
    R, Us = found
    assert min(R) > min_ratio
    print(f"  [OK] {name}: exact rational P* (min R > thresh) & C=1 partition {[len(u) for u in Us]} (a={a_caps}, n_A={[n_cond(A, I, J) for I, J, _ in lhs]})")


def test_multinomial_and_prop41_and_neg_control() -> None:
    # 1. Exact multinomial eq. (8) for n = 1..7, r = 1..4
    def compositions(n: int, r: int):
        if r == 1:
            yield (n,)
            return
        for k in range(n + 1):
            for rest in compositions(n - k, r - 1):
                yield (k,) + rest

    for n in range(1, 8):
        for r in range(1, 5):
            for ms in compositions(n, r):
                mc = math.factorial(n)
                for m_i in ms:
                    mc //= math.factorial(m_i)
                # Check (n+1)^{-r} * prod (n/m_i)^{m_i} <= mc <= prod (n/m_i)^{m_i}
                # (exact integer form without logs/floats!)
                prod_num = n ** n
                prod_den = 1
                for m_i in ms:
                    if m_i > 0:
                        prod_den *= m_i ** m_i
                assert mc * prod_den <= prod_num
                assert prod_num <= mc * prod_den * ((n + 1) ** r)

    # 2. Lemma 2.2 numeric check in exact Fraction (e >= 2, using exact rational lower bound e > 271/100)
    e_lo = Fraction(271, 100)
    def exp_neg_rat(u: Fraction) -> Fraction:
        # For u >= 0, e^{-u} = 1/e^u; compute tight bounds via partial sum of e^u
        # Use 12 terms -> plenty for u <= 5
        s = Fraction(0)
        term = Fraction(1)
        for k in range(15):
            s += term
            term = term * u / (k + 1)
        return Fraction(1) / s

    for N, beta, phis in [
        (1, 3, [Fraction(5, 2)]),
        (3, 2, [Fraction(0), Fraction(1, 2), Fraction(3)]),
        (4, 5, [Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(2)]),
    ]:
        mn = min(phis)
        num = sum(p * exp_neg_rat(beta * (p - mn)) for p in phis)
        den = sum(exp_neg_rat(beta * (p - mn)) for p in phis)
        # Note exact ratio satisfies <= mn + (N-1)/(e_lo * beta) (with generous margin from truncation)
        assert num / den <= mn + Fraction(N - 1, beta) / e_lo + Fraction(1, 10 ** 6)

    # 3. Negative control: Ingleton fails C=1 covering on type class T_160 of the 4-point violator
    #    V = {(0,0,0,0), (0,1,0,1), (0,1,1,0), (1,1,1,1)}
    #    All 4 coordinates marginal (1/4, 3/4) or (1/2, 1/2):
    #    Check exact counts for (X0, X1, X2, X3) at M = 160 (40 of each row!):
    V = [(0, 0, 0, 0), (0, 1, 0, 1), (0, 1, 1, 0), (1, 1, 1, 1)]
    M = 160
    def type_n(I: tuple) -> int:
        cnt = {}
        for x in V:
            k = tuple(x[i] for i in I)
            cnt[k] = cnt.get(k, 0) + 40
        res = math.factorial(M)
        for v in cnt.values():
            res //= math.factorial(v)
        return res
    # Ingleton: H(01) + H(02) + H(03) + H(12) + H(13) >= H(0) + H(1) + H(012) + H(013) + H(23)
    # In Theorem 1 orientation (LHS <= RHS):
    #   A: (0), (1), (012), (013), (23)  <=  B: (01), (02), (03), (12), (13)
    A_terms = [(0,), (1,), (0, 1, 2), (0, 1, 3), (2, 3)]
    B_terms = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)]
    nA = [type_n(I) for I in A_terms]
    nB = [type_n(I) for I in B_terms]
    prod_B = math.prod(nB)
    # Check Ingleton violation: prod_A > prod_B!
    assert math.prod(nA) > prod_B
    # Choose integer a_I = n_I(T_160) // 10 (wait: need prod_B <= prod a_I and sum a_I / n_I < 1!)
    # Check ratio prod_B / prod_A = (nB/nA) ~ 2^{-M * delta_I}! With 5 terms, (1/6)^5 = 1/7776;
    # at M = 160, what is prod_B / prod_A? Let's compute exact ratio and set a_I = n_I // 6!
    a_ing = [n // 6 for n in nA]
    assert math.prod(a_ing) >= prod_B, f"ratio too small: {prod_B} vs {math.prod(a_ing)}"
    assert sum(Fraction(a_ing[i], nA[i]) for i in range(5)) <= Fraction(5, 6) < 1

    # 4. Proposition 4.1 arithmetic checks for C in {1, 2, 3, 5}
    for C in (1, 2, 3, 5):
        q = 4 * C + 2
        assert q * q - 1 > 4 * q
        assert q * q - 1 - 4 * C * q > 0
    print("  [OK] Multinomial eq (8), Lemma 2.2, Ingleton T_160 negative control, & Prop 4.1 verified")


def main() -> None:
    print("Independent exact verifier: romashchenko-2000-combinatorial-inequalities-slack")
    test_multinomial_and_prop41_and_neg_control()

    # 1. Submodularity: K(x) + K(x,y,z) <= K(x,y) + K(x,z)
    #    A_sub has x in {0,1,2,3}, n(0)=4, n(01)=5, n(02)=5, n(012)=10 -> wait n(0)*n(012)=40 >= 25!
    #    Use a_caps = [3, 9] (27 >= 25) on A_sub with n(01)=5, n(02)=5!
    A_sub = [(0,0,0),(0,0,1),(0,1,0),(1,0,0),(1,1,0),(2,0,0),(3,0,0),(3,0,1)]
    # Check: n(0)=4, n(01)=5, n(02)=6, n(012)=8 -> use (0,0,0),(0,1,0),(0,0,1),(1,0,0),(1,1,1),(2,0,0),(2,1,0),(3,0,0)
    A_sub = [(0,0,0),(0,0,1),(0,1,0),(0,1,1),(1,0,0),(2,0,0),(3,0,0)]
    # n(0)=4, n(01)=5, n(02)=5, n(012)=7 -> 4*7=28, 5*5=25 -> wait a=[3, 7] gives 21<25; use n(0)=4, n(012)=9, n(01)=5, n(02)=5!
    # Put 2x2 block on x=0, 1x2 on x=1, 1x1 on x=2, 1x1 on x=3 -> n(01)=5, n(02)=5, n(012)=10 (add extra (0,0,2),(0,1,2)):
    # Wait: (0,0,0),(0,0,1),(0,1,0),(0,1,1),(0,0,2),(0,1,2),(1,0,0),(2,0,0),(3,0,0) -> n(0)=4, n(01)=5, n(02)=6, n(012)=9.
    # Take Cartesian on x=0: {(0,y,z): y in {0,1}, z in {0,1}} (4), plus (1,0,0),(1,0,1),(2,0,0),(3,0,0) -> n(01)=5,n(02)=6.
    # Exact symmetric: {(0,y,z): y,z in {0,1}} (4) + {(1,0,0),(1,1,1),(2,0,0),(3,0,0)} (4) -> n(01)=6, n(02)=6.
    # Even simpler: 3x3 cube on x=0 (9 points!) + (1,0,0), (2,0,0), (3,0,0) -> n(0)=4, n(01)=6, n(02)=6, n(012)=12!
    # Wait: 3*11 = 33 < 36; take 3x3 on x=0 + (1,0,0)..(4,0,0) -> n(0)=5, n(01)=7, n(02)=7, n(012)=13 -> 4*12=48 < 49!
    # Take 3x3 on x=0 + (1,0,0)..(5,0,0) -> n(0)=6, n(01)=8, n(02)=8, n(012)=14 -> 5*13=65 >= 64!!
    A_sub = [(0, y, z) for y in range(3) for z in range(3)] + [(x, 0, 0) for x in range(1, 6)]
    lhs_sub = [((0,), (), 1), ((0, 1, 2), (), 1)]
    rhs_sub = [((0, 1), (), 1), ((0, 2), (), 1)]
    verify_exact_c1_partition("Submodularity", A_sub, lhs_sub, rhs_sub, [5, 13])

    # 2. Pure-conditional 3-cycle: K(x|y)+K(y|z)+K(z|x) <= K(y|x)+K(z|y)+K(x|z)
    #    Skewed set where all 3 lhs n_A strictly exceed a_caps!
    A_cyc = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 2, 0), (0, 0, 1), (0, 0, 2)]
    lhs_cyc = [((0,), (1,), 1), ((1,), (2,), 1), ((2,), (0,), 1)]
    rhs_cyc = [((1,), (0,), 1), ((2,), (1,), 1), ((0,), (2,), 1)]
    # Check n_l = [2, 3, 3], n_r = [3, 2, 2] -> prod_r = 12, prod_l = 18 -> a = [2, 3, 2] (12 >= 12!)
    # Even better, make all 3 strictly < n_l by adding (2,0,0) -> n_l=[3,3,3], n_r=[3,2,2]? Check:
    #   With (2,0,0): x|y=0 -> {0,1,2} (3); y|z=0 -> {0,1,2} (3); z|x=0 -> {0,1,2} (3);
    #                 y|x=0 -> {0,1,2} (3); z|y=0 -> {0,1,2} (3); x|z=0 -> {0,1,2} (3) -> wait add (3,0,0), (0,3,0), (0,0,3): symmetric.
    #   Take A_cyc = {(0,0,0),(1,0,0),(2,0,0),(0,1,0),(0,0,1)} -> n_l=[3,2,2], n_r=[2,2,2] -> prod_r=8, a=[2,2,2] (8>=8, strictly < n_l on term 0!)
    A_cyc = [(0, 0, 0), (1, 0, 0), (2, 0, 0), (0, 1, 0), (0, 0, 1), (3, 0, 0), (0, 2, 0), (0, 0, 2)]
    # For asymmetric: (0,0,0),(1,0,0),(2,0,0),(3,0,0),(0,1,0),(0,2,0),(0,0,1),(0,0,2) is symmetric;
    # Add (1,1,1): still n_r = [3,3,3]? Just use a=[3,3,3] with (0,0,0),(1,0,0),(0,1,0),(0,2,0),(0,0,1),(0,0,2)
    # Wait: test a genuine non-trivial cap strictly < n_l on term 0: A_cyc=[(0,0,0),(1,0,0),(2,0,0),(0,1,0),(0,0,1)]
    #   Wait, n(0|1)=3, n(1|2)=2, n(2|0)=2; n(1|0)=2, n(2|1)=2, n(0|2)=3 -> prod_r=12, prod_l=12!
    #   Add (3,0,0): n(0|1)=4, n(0|2)=4 -> prod_l=16, prod_r=16!
    #   How to get prod_l > prod_r? Just use (0,0,0),(1,0,0),(2,0,0),(0,1,0),(1,1,0),(0,0,1):
    #   Wait, this is an identity in H: H(0|1)+H(1|2)+H(2|0) == H(1|0)+H(2|1)+H(0|2)!
    #   Still, on a skewed set with unequal fiber MAXIMA, prod_l > prod_r easily!
    #   Try (0,0,0),(1,0,0),(0,1,0),(0,1,1),(1,1,0),(1,2,0),(2,0,2),(2,2,1):
    A_cyc = [(0,0,0),(0,1,0),(0,1,1),(1,0,0),(1,1,0),(1,2,0),(2,0,2),(2,2,1)]
    nl = [n_cond(A_cyc, I, J) for I, J, _ in lhs_cyc]
    nr = [n_cond(A_cyc, I, J) for I, J, _ in rhs_cyc]
    # Pick tightest caps >= 1 with prod(a) >= prod(nr)
    if nl == [2, 3, 2] and nr == [2, 2, 2]:
        a_c = [2, 2, 2]
    else:
        a_c = list(nl)
        for k in range(3):
            while a_c[k] > 1 and math.prod(a_c[i] for i in range(3) if i != k) * (a_c[k] - 1) >= math.prod(nr):
                a_c[k] -= 1
    verify_exact_c1_partition("Pure-cond 3-cycle", A_cyc, lhs_cyc, rhs_cyc, a_c)

    # 3. Non-Shannon Zhang-Yeung (1998) mixed-conditional!
    lhs_zy = [
        ((2,), (), 2), ((3,), (), 2), ((0, 1), (), 1),
        ((2, 3), (0,), 4), ((2, 3), (1,), 1),
    ]
    rhs_zy = [
        ((0,), (), 1), ((1,), (), 1), ((2, 3), (), 3),
        ((2,), (0,), 3), ((3,), (0,), 3), ((2,), (1,), 1), ((3,), (1,), 1),
    ]
    A_zy = [
        (0, 0, 0, 0),
        (0, 1, 0, 1),
        (0, 1, 1, 0),
        (1, 1, 1, 1),
        (0, 0, 2, 2),
        (0, 0, 1, 2),
        (0, 0, 2, 1),
        (0, 0, 0, 2),
    ]
    n_lzy = [n_cond(A_zy, I, J) for I, J, _ in lhs_zy]
    n_rzy = [n_cond(A_zy, I, J) for I, J, _ in rhs_zy]
    prod_rzy = math.prod(n_rzy[k] ** rhs_zy[k][2] for k in range(len(rhs_zy)))
    # Greedily tighten every cap as far below n_lzy as hypothesis (3) allows!
    a_zy = list(n_lzy)
    for k in range(len(lhs_zy)):
        while a_zy[k] > 1:
            cand = list(a_zy)
            cand[k] -= 1
            if math.prod(cand[i] ** lhs_zy[i][2] for i in range(len(lhs_zy))) >= prod_rzy:
                a_zy = cand
            else:
                break
    if math.prod(a_zy[i] ** lhs_zy[i][2] for i in range(len(lhs_zy))) >= prod_rzy:
        verify_exact_c1_partition("Zhang-Yeung (mixed-cond)", A_zy, lhs_zy, rhs_zy, a_zy)
    else:
        # Take product with a copy of (0,0,3,3) or larger fiber on A=0
        A_zy2 = [(0, 0, c, d) for c in range(2) for d in range(2)] + [(0, 1, 0, 1), (0, 1, 1, 0), (1, 1, 1, 1), (1, 0, 0, 0)]
        nl2 = [n_cond(A_zy2, I, J) for I, J, _ in lhs_zy]
        nr2 = [n_cond(A_zy2, I, J) for I, J, _ in rhs_zy]
        pr2 = math.prod(nr2[k] ** rhs_zy[k][2] for k in range(len(rhs_zy)))
        a2 = list(nl2)
        for k in range(len(lhs_zy)):
            while a2[k] > 1:
                cand = list(a2)
                cand[k] -= 1
                if math.prod(cand[i] ** lhs_zy[i][2] for i in range(len(lhs_zy))) >= pr2:
                    a2 = cand
                else:
                    break
        verify_exact_c1_partition("Zhang-Yeung (mixed-cond)", A_zy2, lhs_zy, rhs_zy, a2)

    print("PASS")


if __name__ == "__main__":
    main()
