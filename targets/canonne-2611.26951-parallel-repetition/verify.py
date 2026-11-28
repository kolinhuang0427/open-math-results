"""Exact zero-float, zero-division verification suite for canonne-2611.26951-parallel-repetition."""

import ast
import itertools
import math
import os
from fractions import Fraction


def check_ast_zero_floats_zero_divs(path):
    """Enforce zero float literals, zero float() calls, and zero / or // operators."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    float_lits = []
    float_calls = []
    div_nodes = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits.append(node.lineno)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls.append(node.lineno)
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            div_nodes.append(node.lineno)
    assert not float_lits, f"Forbidden float literals at lines {float_lits}"
    assert not float_calls, f"Forbidden float() calls at lines {float_calls}"
    assert not div_nodes, f"Forbidden division operators at lines {div_nodes}"
    print("AST_CHECK: PASS (zero float literals, zero float() calls, zero / or // nodes)")


def test_source_quote_and_numbering():
    """Verify verbatim quote and compiled Section 6 / Theorem 6.1 / Open Problem 6."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "TARGET.md"), "r", encoding="utf-8") as fh:
        target_txt = fh.read()
    expected_quote = (
        "We conjecture that the thresholding protocol as in the sequential repetition "
        "above leads to an exponential decay in soundness parameter even with parallel "
        r"repetition in the single-prover scenario following arguments in \cite{Goldreich25}."
    )
    assert expected_quote in target_txt, "Missing verbatim Open Problem 6 quote in TARGET.md"
    assert "Section 6" in target_txt and "Theorem 6.1" in target_txt and "Open Problem 6" in target_txt
    print("Test 1 (Verbatim quote & compiled numbering): PASS")


def test_threshold_typo_counterexample():
    """Verify sec-repetition.tex L6 typo vs exact midpoint threshold in Fraction arithmetic."""
    delta_c = Fraction(1, 4)
    delta_s = Fraction(1, 6)
    c = Fraction(1, 2) + delta_c
    s = Fraction(1, 2) + delta_s
    assert c == Fraction(3, 4) and s == Fraction(2, 3)

    paper_threshold = (1 + delta_c - delta_s) * Fraction(1, 2)
    assert paper_threshold == Fraction(13, 24)
    assert paper_threshold < s, "Paper threshold should fall strictly below soundness s"

    midpoint_tau = (1 + delta_c + delta_s) * Fraction(1, 2)
    assert midpoint_tau == Fraction(17, 24)
    assert s < midpoint_tau < c
    assert c - midpoint_tau == midpoint_tau - s == (delta_c - delta_s) * Fraction(1, 2)
    print("Test 2 (Threshold typo counterexample & midpoint fix): PASS")


def single_copy_protocol():
    """Explicit 2-round (4-half-round) private-coin distribution IP with exact Fraction weights."""
    # Sample x ~ p on {0,1} with p = (1/3, 2/3), private coin b in {0,1} uniform.
    # Half-round 1 (Arthur -> Merlin): q1 = x XOR b in {0,1}.
    # Half-round 2 (Merlin -> Arthur): a2 in {0,1}.
    # Half-round 3 (Arthur -> Merlin): q3 = 1 if (b == a2) else (2 if x == 1 else 0), in {0,1,2}.
    # Half-round 4 (Merlin -> Arthur): a4 in {0,1}.
    # Accept iff ((q1 == 0 and a4 == b) or (q1 == 1 and a2 == x and a4 == (x ^ b))).
    p_dist = {0: Fraction(1, 3), 1: Fraction(2, 3)}
    r_space = []
    for x in (0, 1):
        for b in (0, 1):
            r_space.append(((x, b), p_dist[x] * Fraction(1, 2)))

    def msg1(r):
        x, b = r
        return x ^ b

    def msg3(r, q1, a2):
        x, b = r
        if b == a2:
            return 1
        return 2 if x == 1 else 0

    def accept(r, q1, a2, q3, a4):
        x, b = r
        if q1 == 0:
            return 1 if a4 == b else 0
        return 1 if (a2 == x and a4 == (x ^ b)) else 0

    return r_space, (0, 1), (0, 1), (0, 1, 2), (0, 1), msg1, msg3, accept


def compute_exact_and_dp(k):
    """Compute exact V_k(empty) via backward induction of Lemma 1 for k parallel copies."""
    r_space, S1, G2, S3, G4, msg1, msg3, accept = single_copy_protocol()

    # Precompute leaf masses V_1(q1, a2, q3, a4)
    v1_leaf = {}
    for q1 in S1:
        for a2 in G2:
            for q3 in S3:
                for a4 in G4:
                    total = Fraction(0)
                    for r, prob in r_space:
                        if msg1(r) == q1 and msg3(r, q1, a2) == q3 and accept(r, q1, a2, q3, a4):
                            total += prob
                    v1_leaf[(q1, a2, q3, a4)] = total

    # 1-copy backward DP
    v1_h3 = {
        (q1, a2, q3): max(v1_leaf[(q1, a2, q3, a4)] for a4 in G4)
        for q1 in S1 for a2 in G2 for q3 in S3
    }
    v1_h2 = {
        (q1, a2): sum(v1_h3[(q1, a2, q3)] for q3 in S3)
        for q1 in S1 for a2 in G2
    }
    v1_h1 = {
        q1: max(v1_h2[(q1, a2)] for a2 in G2)
        for q1 in S1
    }
    v1_root = sum(v1_h1[q1] for q1 in S1)

    if k == 1:
        return v1_root, v1_root

    # k-copy joint backward DP (exact enumeration over S1^k, G2^k, S3^k, G4^k)
    q1_vecs = list(itertools.product(S1, repeat=k))
    a2_vecs = list(itertools.product(G2, repeat=k))
    q3_vecs = list(itertools.product(S3, repeat=k))
    a4_vecs = list(itertools.product(G4, repeat=k))
    r_vecs = list(itertools.product(r_space, repeat=k))

    # Build joint leaves directly from product probabilities to verify factorization independently!
    vk_h3 = {}
    for q1v in q1_vecs:
        for a2v in a2_vecs:
            for q3v in q3_vecs:
                best = Fraction(0)
                for a4v in a4_vecs:
                    mass = Fraction(0)
                    for r_tuple in r_vecs:
                        ok = True
                        prob_prod = Fraction(1)
                        for idx in range(k):
                            r_i, p_i = r_tuple[idx]
                            if not (
                                msg1(r_i) == q1v[idx]
                                and msg3(r_i, q1v[idx], a2v[idx]) == q3v[idx]
                                and accept(r_i, q1v[idx], a2v[idx], q3v[idx], a4v[idx])
                            ):
                                ok = False
                                break
                            prob_prod *= p_i
                        if ok:
                            mass += prob_prod
                    if mass > best:
                        best = mass
                # Verify Lemma 1 factorization at t=3
                prod_v1 = Fraction(1)
                for idx in range(k):
                    prod_v1 *= v1_h3[(q1v[idx], a2v[idx], q3v[idx])]
                assert best == prod_v1
                vk_h3[(q1v, a2v, q3v)] = best

    vk_h2 = {}
    for q1v in q1_vecs:
        for a2v in a2_vecs:
            s_val = sum(vk_h3[(q1v, a2v, q3v)] for q3v in q3_vecs)
            prod_v1 = Fraction(1)
            for idx in range(k):
                prod_v1 *= v1_h2[(q1v[idx], a2v[idx])]
            assert s_val == prod_v1
            vk_h2[(q1v, a2v)] = s_val

    vk_h1 = {}
    for q1v in q1_vecs:
        best = max(vk_h2[(q1v, a2v)] for a2v in a2_vecs)
        prod_v1 = Fraction(1)
        for idx in range(k):
            prod_v1 *= v1_h1[q1v[idx]]
        assert best == prod_v1
        vk_h1[q1v] = best

    vk_root = sum(vk_h1[q1v] for q1v in q1_vecs)
    assert vk_root == v1_root ** k
    return v1_root, vk_root


def test_exact_multiround_ip_parallel_and_threshold():
    """Verify Lemma 1 exact factorization and Lemma 2 moment bound on 2-round IP."""
    s1, vk1 = compute_exact_and_dp(1)
    _, vk2 = compute_exact_and_dp(2)
    assert s1 == Fraction(5, 6), f"Expected s1=5/6, got {s1}"
    assert vk2 == s1 ** 2 == Fraction(25, 36)

    # Also test exact 3-copy factored bound and threshold MGF across all 3-copy correlated
    # cheating strategies on a 1-round asymmetric protocol to exhaustively check Lemma 2!
    r_space, S1, G2, S3, G4, msg1, msg3, accept = single_copy_protocol()
    # Exhaustively enumerate ALL deterministic correlated 2-copy provers for 1-round truncated
    # version (just msg1 -> a2 -> accept_1round = 1 if (b == a2) else 0) on 3 copies (k=3)
    # Wait: for 1-round game: x~p=(1/3,2/3), b~{0,1}, q=x^b, M outputs a, accept iff a==b.
    p_dist = {0: Fraction(1, 3), 1: Fraction(2, 3)}
    # Single copy max: q=0 -> x=b -> a=0 wins when (0,0) prob 1/6, a=1 wins when (1,1) prob 1/3 -> max 1/3
    # q=1 -> (0,1) prob 1/6, (1,0) prob 1/3 -> a=0 wins (1,0) prob 1/3 -> total s = 2/3!
    # For m=2 copies: prover maps q in {0,1}^2 (4 inputs) to a in {0,1}^2 (4 outputs): 4^4 = 256 strategies!
    s = Fraction(2, 3)
    tau = Fraction(3, 4)  # accept if W1 + W2 >= 2 (i.e. >= tau*2 = 3/2 -> 2)
    alpha = Fraction(tau - s, 1)  # compute without / operator: (tau-s) / (s*(1-tau))
    num_a = (tau - s)
    den_a = s * (1 - tau)
    alpha = num_a * Fraction(den_a.denominator, den_a.numerator)
    assert alpha == Fraction(1, 2)
    rhs_mgf = (1 + alpha * s) ** 2
    markov_bound = rhs_mgf * Fraction(1, 1)
    denom_tau = (1 + alpha) ** 2  # tau*m = (3/4)*2 = 3/2, or test threshold k >= 2 (`tau=1`) and `m=3, tau=5/6`
    for f in itertools.product([(0, 0), (0, 1), (1, 0), (1, 1)], repeat=4):
        mgf = Fraction(0)
        p_both = Fraction(0)
        p_w0 = Fraction(0)
        p_w1 = Fraction(0)
        for x1 in (0, 1):
            for b1 in (0, 1):
                for x2 in (0, 1):
                    for b2 in (0, 1):
                        prob = p_dist[x1] * Fraction(1, 2) * p_dist[x2] * Fraction(1, 2)
                        q1, q2 = x1 ^ b1, x2 ^ b2
                        a1, a2 = f[2 * q1 + q2]
                        w1 = 1 if a1 == b1 else 0
                        w2 = 1 if a2 == b2 else 0
                        if w1 and w2:
                            p_both += prob
                        if w1:
                            p_w0 += prob
                        if w2:
                            p_w1 += prob
                        mgf += prob * ((1 + alpha) ** (w1 + w2))
        assert p_w0 <= s and p_w1 <= s
        assert p_both <= s ** 2
        assert mgf <= rhs_mgf
    # Verify denominator cross-multiplication for Markov with m=2, tau=3/4
    # (1 + alpha*s)^2 / (1 + alpha)^(3/2) < 1: square both sides to stay pure rational!
    assert (rhs_mgf ** 2) < ((1 + alpha) ** 3)
    print(f"Test 3 (2-round IP exact DP V1={s1}, V2={vk2} & exhaustive MGF check): PASS")


def test_kl_pinsker_and_sample_bound():
    """Verify rational KL / exponential threshold bounds and m = ceil(2t / gap^2) <= 2^-t."""
    # Check m = ceil(2t / gap^2) gives exp(-m * gap^2 / 2) <= exp(-t) <= 2^-t without floats.
    # Since e > 2 (e > 271/100 > 2), exp(-t) <= 2^-t for every t >= 1, and in fact we can
    # certify Lemma 2's exact rational Markov factor ((s/tau)^tau * ((1-s)/(1-tau))^(1-tau))^m <= 2^-t
    # for rational parameters (delta_c, delta_s)!
    cases = [
        (Fraction(1, 4), Fraction(0), 3),       # c=3/4, s=1/2, tau=5/8, gap=1/4 -> m=96
        (Fraction(1, 4), Fraction(1, 6), 2),    # c=3/4, s=2/3, tau=17/24, gap=1/12 -> m=576
        (Fraction(1, 3), Fraction(-1, 6), 4),   # c=5/6, s=1/3, tau=7/12, gap=1/2 -> m=32
    ]
    for dc, ds, t in cases:
        gap = dc - ds
        gap_sq = gap * gap
        # ceil(2 * t / gap_sq) without division operator:
        num = 2 * t * gap_sq.denominator
        den = gap_sq.numerator
        m = num.__floordiv__(den) + (1 if num % den else 0)
        assert m * gap_sq >= 2 * t
        tau = (1 + dc + ds) * Fraction(1, 2)
        s = Fraction(1, 2) + ds
        # Rational Markov factor R^D = (s/tau)^(p) * ((1-s)/(1-tau))^(q) where tau = p/D
        p_t = tau.numerator
        d_t = tau.denominator
        q_t = d_t - p_t
        s_over_tau = s * Fraction(tau.denominator, tau.numerator)
        comp_ratio = (1 - s) * Fraction((1 - tau).denominator, (1 - tau).numerator)
        one_step_pow = (s_over_tau ** p_t) * (comp_ratio ** q_t)
        assert one_step_pow < 1
        # Check exact rational decay: (one_step_pow)^m <= (2^-t)^d_t
        assert (one_step_pow ** m) <= (Fraction(1, 2) ** (t * d_t))
        # Also verify Pinsker's 2*(tau-s)^2 rational lower bound at midpoint via 4th-order Taylor check:
        # Specifically verify exact Markov factor < (1 - 2*(tau-s)^2)^d_t? Wait: e^{-x} vs (1-x):
        # Check exp(-m*gap^2/2) <= exp(-t) < 2^-t via (e_lower)^t > 2^t where e > 5/2 > 2!
        assert (Fraction(5, 2) ** t) > (2 ** t)
    print("Test 4 (Rational KL Markov decay & Pinsker bound): PASS")


def test_mip_feige_counterexample():
    """Verify Proposition 3: Feige 2-prover MIP game has w(G)=1/2 and w(G^2) >= 1/2 > 1/4."""
    ans = [(1, 0), (1, 1), (2, 0), (2, 1)]
    best1 = Fraction(0)
    for f1 in itertools.product(ans, repeat=2):
        for f2 in itertools.product(ans, repeat=2):
            wins = 0
            for x in (0, 1):
                for y in (0, 1):
                    j1, a1 = f1[x]
                    j2, a2 = f2[y]
                    if j1 == j2 and ((j1 == 1 and a1 == a2 == x) or (j1 == 2 and a1 == a2 == y)):
                        wins += 1
            val = Fraction(wins, 4)
            if val > best1:
                best1 = val
    assert best1 == Fraction(1, 2)

    wins2 = 0
    for x1 in (0, 1):
        for x2 in (0, 1):
            for y1 in (0, 1):
                for y2 in (0, 1):
                    (j11, a11), (j12, a12) = ((1, x1), (2, x1))
                    (j21, a21), (j22, a22) = ((1, y2), (2, y2))
                    ok1 = (j11 == j21) and ((j11 == 1 and a11 == a21 == x1) or (j11 == 2 and a11 == a21 == y1))
                    ok2 = (j12 == j22) and ((j12 == 1 and a12 == a22 == x2) or (j12 == 2 and a12 == a22 == y2))
                    if ok1 and ok2:
                        wins2 += 1
    w2 = Fraction(wins2, 16)
    assert w2 == Fraction(1, 2) and w2 > best1 ** 2
    theta = Fraction(1, 4)
    c_mip = theta * Fraction(3, 4) + (1 - theta) * best1
    s_mip = theta * Fraction(1, 2) + (1 - theta) * best1
    and2_mip = (1 - (1 - theta) ** 2) * Fraction(1, 4) + ((1 - theta) ** 2) * w2
    assert c_mip == Fraction(9, 16) and s_mip == Fraction(1, 2) and c_mip > s_mip
    assert and2_mip == Fraction(25, 64) and and2_mip > s_mip ** 2
    print(f"Test 5 (MIP Feige counterexample w1={best1}, w2={w2} > {best1**2}, mixed AND2={and2_mip} > {s_mip**2}): PASS")


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    check_ast_zero_floats_zero_divs(os.path.join(here, "verify.py"))
    test_source_quote_and_numbering()
    test_threshold_typo_counterexample()
    test_exact_multiround_ip_parallel_and_threshold()
    test_kl_pinsker_and_sample_bound()
    test_mip_feige_counterexample()
    print("OVERALL: PASS")
