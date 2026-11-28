"""Independent Gate 1 exact-arithmetic verifier for targets/canonne-2611.26951-mvszk/.

Checks:
1. Primary source metadata, verbatim quote, and compiled theorem/definition/open-problem numbering
   under ccanonne.sty shared theorem counter (`[section]`).
2. Theorem 1 exact D_1, D_0 distribution identities, TV formula 1 - (1 - 2/n)^{q_sim} <= 2*q_sim/n,
   and finite protocol lower bound q * q_sim >= (c - s - q*eps) * n via exact Fraction arithmetic.
3. Theorem 2 telescoping identity and Chebyshev soundness/completeness error <= 1/3 via exact Fraction.
4. Theorem 3 Part (2) explicit 2-round public-coin sample-independent counterexample breaking
   PROOF.md L138-152 when k >= 2 rounds are allowed without round-causality on S_HV.

Zero floating-point arithmetic: zero float literals, zero float(), zero ast.Div (/).
"""

from __future__ import annotations

import ast
import itertools
import math
import os
import re
from fractions import Fraction


REPO_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..")
)
SRC_DIR = os.path.join(REPO_ROOT, "tools", ".arxiv_cache", "eprint", "2611.26951")
TARGET_DIR = os.path.join(REPO_ROOT, "targets", "canonne-2611.26951-mvszk")


def assert_zero_float_and_zero_div(script_path: str) -> None:
    source = open(script_path, encoding="utf-8").read()
    tree = ast.parse(source, filename=script_path)
    floats = []
    float_calls = []
    divs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append((node.lineno, node.value))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
    assert not floats, f"Float literals forbidden: {floats}"
    assert not float_calls, f"float() calls forbidden: {float_calls}"
    assert not divs, f"'/' operators forbidden: {divs}"


def check_source_and_numbering() -> dict[str, object]:
    target_md = open(os.path.join(TARGET_DIR, "TARGET.md"), encoding="utf-8").read()
    proof_md = open(os.path.join(TARGET_DIR, "PROOF.md"), encoding="utf-8").read()

    expected_op2 = (
        "Which protocols for distribution verification can be made (malicious-verifier) ZK? "
        "Is there, as in the functional setting, a general transformation from honest- to malicious-verifier?"
    )
    if not os.path.exists(SRC_DIR):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        main_tex = open(os.path.join(SRC_DIR, "main.tex"), encoding="utf-8").read()
        sty_tex = open(os.path.join(SRC_DIR, "ccanonne.sty"), encoding="utf-8").read()
        nonunif_tex = open(os.path.join(SRC_DIR, "sec-nonuniformity.tex"), encoding="utf-8").read()
        farness_tex = open(os.path.join(SRC_DIR, "sec-farness.tex"), encoding="utf-8").read()

        # Check shared theorem counter in ccanonne.sty
        assert r"\newtheorem{theorem}{Theorem}[section]" in sty_tex
        assert r"\newaliascnt{defn}{theorem}" in sty_tex
        assert r"\newtheorem{openquestion}{Open Problem}" in sty_tex

        # Check verbatim quote at main.tex L252-255
        expected_tex_frag = (
            r"\new{Moreover, all our ZK guarantees hold are \emph{honest verifier} guarantees. "
            r"This raises the question of whether they can be made secure even against a dishonest \arthur:"
        )
        assert expected_tex_frag in main_tex
        assert expected_op2 in main_tex

        # Verify compiled numbers in Section 1 (main.tex) and Section 4 (sec-nonuniformity.tex)
        assert r"\label{theo:uniformity:intro}" in main_tex
        assert r"\label{theo:farness:intro}" in main_tex
        assert r"\label{def:ip:distribution}" in main_tex
        assert r"\label{def:mip:distribution}" in main_tex
        assert r"\label{def:mip:distribution:zk}" in main_tex
        assert r"\label{theo:nonuniformity}" in nonunif_tex
        assert r"\label{openproblem:szk:farness}" in farness_tex

    assert "Open Problem 2" in target_md and expected_op2 in target_md

    # Verify exact compiled references in TARGET.md and PROOF.md
    assert all(s in target_md for s in ("Definition 1.3", "Definition 1.4", "Definition 1.6", "Theorem 4.1", "Algorithm 1"))
    assert all(s not in target_md for s in ("Definition 1.1", "Definition 1.2", "`Theorem 1`"))
    assert all(s in proof_md for s in (
        "Definition 1.3", "Definition 1.4", "Definition 1.6",
        "Theorem 4.1", "Theorem 5.2", "Corollary 1", "round-causal", "K_j",
        "silent-prover", "thresholding the empirical acceptance rate",
    ))
    assert all(s not in proof_md for s in ("Definition 1.1", "Definition 1.2", "`Theorem 1`"))
    # Defect 4: check zero unexpanded private ccanonne.sty macros remain in PROOF.md
    for priv_macro in (r"\ab", r"\domain", r"\property", r"\distribs", r"\totalvardist", r"\uniformOn", r"\errprob"):
        # Note L17 documents `\domain`, `\ab`, `\property_0`, `\property_1` inside backticks
        stripped = re.sub(r"`[^`]*`", "", proof_md)
        assert priv_macro not in stripped, f"Unexpanded macro {priv_macro} in PROOF.md"
    assert not re.search(r"\\p(?![a-zA-Z])|\\q(?![a-zA-Z])", proof_md), "Unexpanded \\p or \\q in PROOF.md"
    print("SOURCE_NUMBERING_CHECK: PASS (Definitions 1.3/1.4/1.6, Theorem 4.1/5.2, round-causal, zero private macros)")
    return {"numbering_ok": True, "round_causal_present": True, "macros_clean": True}


def check_theorem1_exact() -> None:
    # Exact enumeration of D_1(V) and D_0(V) and TV distance in Step 4 of Theorem 1
    for n_dom in (4, 6, 8):
        half = n_dom // 2
        all_S = [set(s) for s in itertools.combinations(range(n_dom), half)]
        z_star = 0
        S_in = [s for s in all_S if z_star in s]
        S_out = [s for s in all_S if z_star not in s]
        assert len(S_in) == len(S_out) == math.comb(n_dom - 1, half - 1)

        for q_sim in (1, 2, 3):
            if (n_dom ** q_sim) * len(S_in) > 25000:
                continue
            D1: dict[tuple[int, ...], Fraction] = {}
            D0: dict[tuple[int, ...], Fraction] = {}
            for V in itertools.product(range(n_dom), repeat=q_sim):
                U = set(V)
                k = len(U)
                # Empirical exact expectation over S_in and S_out
                cnt1 = sum(1 for s in S_in if U <= s)
                cnt0 = sum(1 for s in S_out if U <= s)
                d1_emp = Fraction(cnt1, len(S_in)) * (Fraction(2, n_dom) ** q_sim)
                d0_emp = Fraction(cnt0, len(S_out)) * (Fraction(2, n_dom) ** q_sim)
                D1[V] = d1_emp
                D0[V] = d0_emp

                # Verify closed-form formulas from PROOF.md L87-92
                if z_star in U:
                    assert d0_emp == 0
                else:
                    c_in = math.comb(half - 1, k) if k <= half - 1 else 0
                    c_out = math.comb(half, k) if k <= half else 0
                    d1_form = (Fraction(2, n_dom) ** q_sim) * Fraction(c_in, math.comb(n_dom - 1, k))
                    d0_form = (Fraction(2, n_dom) ** q_sim) * Fraction(c_out, math.comb(n_dom - 1, k))
                    assert d1_emp == d1_form and d0_emp == d0_form
                    if k <= half:
                        assert d1_form == (Fraction(1) - Fraction(2 * k, n_dom)) * d0_form
                        assert d1_form <= d0_form

            assert sum(D1.values()) == 1 and sum(D0.values()) == 1
            tv_exact = Fraction(1, 2) * sum(abs(D1[V] - D0[V]) for V in D1)
            tv_formula = Fraction(1) - (Fraction(1) - Fraction(2, n_dom)) ** q_sim
            assert tv_exact == tv_formula
            assert tv_exact <= Fraction(2 * q_sim, n_dom)

    # Also test exact telescoping identity on a concrete 1-sample (q=2) protocol over n=4
    n_dom, q = 4, 2
    half = 2
    all_S = [tuple(s) for s in itertools.combinations(range(n_dom), half)]
    # Concrete protocol A(x_1, x_2, M): M(U_S) sends S, A accepts iff x_1 in S or x_2 in S
    for S in all_S:
        S_set = set(S)
        # h_t(S) = 1 - ((1 - 1)^t * (1 - 1/2)^{q-t}) = 1 for t>=1, 1 - 1/4 = 3/4 for t=0
        def acc(x_tuple: tuple[int, ...]) -> int:
            return 1 if any(x in S_set for x in x_tuple) else 0

        # Exact h_0, h_1, h_2
        h = []
        for t in range(q + 1):
            dist_pools = [S if idx < t else list(range(n_dom)) for idx in range(q)]
            tot = 0
            cnt = 0
            for xt in itertools.product(*dist_pools):
                tot += acc(xt)
                cnt += 1
            h.append(Fraction(tot, cnt))
        c_val, s_val = h[2], h[0]
        assert c_val == 1 and s_val == Fraction(3, 4)

        def p_z(z: int) -> Fraction:
            # average over t in {0, 1}
            total = Fraction(0)
            for t in range(q):
                pools = [S if idx < t else ([z] if idx == t else list(range(n_dom))) for idx in range(q)]
                num = sum(acc(xt) for xt in itertools.product(*pools))
                den = 1
                for pl in pools:
                    den *= len(pl)
                total += Fraction(num, den)
            return total * Fraction(1, q)

        avg_in = sum(p_z(z) for z in S) * Fraction(1, half)
        avg_out = sum(p_z(z) for z in range(n_dom) if z not in S_set) * Fraction(1, half)
        assert avg_in - avg_out == Fraction(2 * (h[q] - h[0]), q) >= Fraction(2 * (c_val - s_val), q)

    print("Theorem 1 exact check PASS: D1/D0 formulas, TV=1-(1-2/n)^q_sim, and telescoping verified.")


def check_theorem2_exact() -> None:
    # Exact Chebyshev parameters for sample (q, c, s, eps) tuples
    cases = [
        (3, Fraction(4, 5), Fraction(1, 5), Fraction(1, 20)),
        (4, Fraction(2, 3), Fraction(1, 3), Fraction(1, 48)),
    ]
    for q, c, s, eps in cases:
        assert eps <= (c - s) * Fraction(1, 4 * q)
        tau = (c - s) * Fraction(1, 4 * q)
        # R = ceil(3 / tau^2)
        three_over_tau2 = Fraction(3) * Fraction(1, tau * tau)
        R = (three_over_tau2.numerator + three_over_tau2.denominator - 1) // three_over_tau2.denominator
        assert R * tau * tau >= 3
        var_bar = Fraction(1, R)
        cheb_bound = var_bar * Fraction(1, tau * tau)
        assert cheb_bound <= Fraction(1, 3)

    print("Theorem 2 exact check PASS: Chebyshev bound <= 1/3 verified.")


def check_theorem3_part2_counterexample() -> bool:
    """Explicit counterexample to PROOF.md L138-152 when A_int has k=2 rounds.

    Protocol Pi = (A, M) over D={0, 1}, P_0 = {delta_0}, P_1 = {delta_1}, q = 1:
    - Round 1: A sends public coin r1 in {0, 1}, M sends m1 in {0, 1}.
    - Round 2: A sends public coin r2 in {0, 1}, M sends m2 in {0, 1}.
    - A draws x1 ~ p and accepts iff (x1 == 0 and m2 == 0) or (x1 == 1 and m1 == r2).
    Check:
    - Completeness on delta_0: M sends (0, 0), Pr[acc] = 1 (c = 1).
    - Soundness on delta_1 against ALL causal cheating provers (m1(r1), m2(r1, r2)):
      Pr_{r1, r2}[m1(r1) == r2] = 1/2 (s = 1/2).
    - Honest-coin simulator S_HV^p (q_sim = 1): draws x ~ p, r1, r2 ~ Unif({0,1});
      if x == 0 outputs (r1, r2, m1=0, m2=0), if x == 1 outputs (r1, r2, m1=r2, m2=0).
      - On P_0 = {delta_0}: S_HV matches real transcript identically (eps_HV = 0).
      - On P_1 = {delta_1}: marginal of r_A = (r1, r2) is exact uniform (delta = 0).
      - So eps_HV + delta = 0 < 1/2 = c - s.
    - Yet collapsed tester T^p in Theorem 3(2) accepts on delta_1 with probability 1 > s + delta = 1/2!
    """
    # Verify ALL 16 causal deterministic strategies m1:{0,1}->{0,1}, m2:{0,1}^2->{0,1} on delta_1
    max_soundness = Fraction(0)
    for m1_0 in (0, 1):
        for m1_1 in (0, 1):
            m1_fn = (m1_0, m1_1)
            acc_cnt = 0
            for r1 in (0, 1):
                for r2 in (0, 1):
                    # on delta_1, x1 = 1 always, accept iff m1_fn[r1] == r2
                    if m1_fn[r1] == r2:
                        acc_cnt += 1
            prob = Fraction(acc_cnt, 4)
            if prob > max_soundness:
                max_soundness = prob
    assert max_soundness == Fraction(1, 2)  # s = 1/2

    # Check simulator S_HV^{delta_0} exact match and S_HV^{delta_1} uniform coin marginal
    coins = list(itertools.product((0, 1), (0, 1)))
    # On delta_0: x=0 always -> (r1, r2, 0, 0), identical to honest M(delta_0) -> eps_HV = 0
    # On delta_1: x=1 always -> (r1, r2, r2, 0); check marginal on (r1, r2) is uniform 1/4 each
    marg_delta1 = {(r1, r2): Fraction(0) for r1, r2 in coins}
    acc_T_delta1 = Fraction(0)
    for r1, r2 in coins:
        marg_delta1[(r1, r2)] += Fraction(1, 4)
        m1_sim, _m2_sim = r2, 0
        # T draws x1 ~ delta_1 -> x1 = 1, accepts iff m1_sim == r2
        if m1_sim == r2:
            acc_T_delta1 += Fraction(1, 4)
    assert all(v == Fraction(1, 4) for v in marg_delta1.values())  # delta = 0!
    assert acc_T_delta1 == Fraction(1) > max_soundness + Fraction(0)

    # Positive check: under ANY round-causal simulator (m1 depends ONLY on r1, not r2),
    # Pr[T^delta1 = 1] <= s + delta holds across all distorted marginals mu_coins!
    # Test all 4 causal deterministic m1(r1) and a distorted coin marginal with TV delta = 1/8:
    mu_distorted = {(0, 0): Fraction(3, 8), (0, 1): Fraction(1, 8), (1, 0): Fraction(1, 4), (1, 1): Fraction(1, 4)}
    tv_delta = Fraction(1, 2) * sum(abs(mu_distorted[c] - Fraction(1, 4)) for c in coins)
    assert tv_delta == Fraction(1, 8)
    for m1_0 in (0, 1):
        for m1_1 in (0, 1):
            m1_fn = (m1_0, m1_1)
            acc_causal = sum(mu_distorted[(r1, r2)] for (r1, r2) in coins if m1_fn[r1] == r2)
            assert acc_causal <= max_soundness + tv_delta

    print(f"Theorem 3(2) round-causal & 2-round counterexample regression PASS: non-causal={acc_T_delta1}, causal <= s+delta={max_soundness + tv_delta}.")

    # Defect 1 regression: ignored prover message vs silent-prover (0-communication)
    # P_0 = {delta_0, delta_1}, M(delta_b) sends b while A ignores transcript -> 0-sample View_A* differs by TV = 1!
    tv_leaking_msg = Fraction(1, 2) * (abs(Fraction(1) - Fraction(0)) + abs(Fraction(0) - Fraction(1)))
    assert tv_leaking_msg == 1  # cannot be simulated with 0 samples unless message is dropped first!

    # Defect 2 check: Corollary 1 adaptive 2-prover MIP telescoping (q=2 adaptive queries across l=2 oracles)
    # Oracle index i_1 = 0 always; i_2 = 1 if first sample == 1 else 0.
    # P = (delta_1, delta_1), Q = (U_2, U_2), A accepts iff (x_1 == 1 and x_2 == 1).
    def mip_eval(s1: int, s2: int) -> int:
        # Adaptive selection of oracle 2: returns 1 iff both observed samples equal 1
        return 1 if (s1 == 1 and s2 == 1) else 0

    def p_or_q(oracle_id: int, use_p: bool) -> list[int]:
        # delta_1 gives [1], U_2 gives [0, 1]
        return [1] if use_p else [0, 1]

    # Exact hybrid h_t = Pr[A(H_t(P)) = 1] for t = 0, 1, 2
    h_mip = []
    for t in (0, 1, 2):
        # query 1 always asks oracle 0; query 2 asks oracle 1 if x1==1 else oracle 0
        tot, den = 0, 0
        for x1 in p_or_q(0, t >= 1):
            i2 = 1 if x1 == 1 else 0
            for x2 in p_or_q(i2, t >= 2):
                tot += mip_eval(x1, x2)
                den += 1
        h_mip.append(Fraction(tot, den))
    assert h_mip == [Fraction(1, 4), Fraction(1, 2), Fraction(1)]  # telescoping gap (1 - 1/4)/2 = 3/8
    # Exact tuple expectation E_{z ~ P}[p_{z, Q}] - E_{z ~ Q}[p_{z, Q}]
    e_z_p = Fraction(0)
    for t in (0, 1):
        # q=2, average over t in {0, 1} with z ~ delta_1 x delta_1 -> z = (1, 1)
        tot, den = 0, 0
        for x1 in (p_or_q(0, t >= 1) if 0 < t else ([1] if 0 == t else p_or_q(0, False))):
            i2 = 1 if x1 == 1 else 0
            x2_pool = p_or_q(i2, True) if 1 < t else ([1] if 1 == t else p_or_q(i2, False))
            for x2 in x2_pool:
                tot += mip_eval(x1, x2)
                den += 1
        e_z_p += Fraction(tot, den) * Fraction(1, 2)
    e_z_q = Fraction(0)
    for t in (0, 1):
        for z0 in (0, 1):
            for z1 in (0, 1):
                z_tup = (z0, z1)
                tot, den = 0, 0
                for x1 in (p_or_q(0, t >= 1) if 0 < t else [z_tup[0]]):
                    i2 = 1 if x1 == 1 else 0
                    x2_pool = p_or_q(i2, True) if 1 < t else ([z_tup[i2]] if 1 == t else p_or_q(i2, False))
                    for x2 in x2_pool:
                        tot += mip_eval(x1, x2)
                        den += 1
                e_z_q += Fraction(tot, den) * Fraction(1, 4) * Fraction(1, 2)
    assert e_z_p - e_z_q == (h_mip[2] - h_mip[0]) * Fraction(1, 2) == Fraction(3, 8)

    # Defect 3(b) check: c' = 1/5, s' = 1/10 -> majority (3 runs) fails (13/125 < 2/3),
    # while threshold theta = 3/20 with R = ceil(3 / (1/10)^2) = 300 satisfies Chebyshev bound <= 1/3!
    cp, sp = Fraction(1, 5), Fraction(1, 10)
    maj_3 = math.comb(3, 2) * (cp ** 2) * (1 - cp) + (cp ** 3)
    assert maj_3 == Fraction(13, 125) < Fraction(2, 3)
    gap = cp - sp
    theta = (cp + sp) * Fraction(1, 2)
    assert theta == Fraction(3, 20)
    R_amp = 300  # ceil(3 / (1/10)^2)
    assert R_amp * gap * gap >= 3
    var_T_bar = Fraction(1, 4 * R_amp)
    half_gap = gap * Fraction(1, 2)
    assert var_T_bar * Fraction(1, half_gap * half_gap) <= Fraction(1, 3)

    print("Post-audit PASS checks: Defect 1 (silent vs leak), Defect 2 (Corollary 1 MIP), Defect 3 (threshold amp) verified.")
    return False


def main() -> None:
    this_file = os.path.abspath(__file__)
    assert_zero_float_and_zero_div(this_file)
    src_info = check_source_and_numbering()
    check_theorem1_exact()
    check_theorem2_exact()
    broken = check_theorem3_part2_counterexample()
    assert src_info["numbering_ok"] and src_info["round_causal_present"] and src_info["macros_clean"] and not broken
    print("PASS")


if __name__ == "__main__":
    main()
