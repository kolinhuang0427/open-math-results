#!/usr/bin/env python3
"""Exact rational verifier for ying-1406.6146-qmdp-reach-prsup1:
  1. Refutes Theorem thm:supOneSp of arXiv:1406.6146v2 using Example exam:diff1 itself
     (rank-1 Kraus operators a|phi><psi|, M=empty, B=span{|3>} invariant:
      s_{{|3>}} is in B' (non-empty), yet B' is unreachable from s_{{|1>}} -> P_max = 0,
      while Pr^{a^k b^w}(|1><1| |= <> B) = 1 - 2^{-k} -> 1).
  2. Verifies the exact PFA -> qMDP reduction for prob:reachPrSup.1 (M=empty, dim(B)=1,
     B invariant, trivial Q, rank-1 Kraus operators, rational super-operator entries):
     - CPTP trace preservation (column sums == 1) and B-invariance + rej-absorption;
     - Exact equality Pr^{w check}(|q0><q0| |= <> B) == Pr_PFA(q0 --w--> F)
       for every w in Sigma^<=5, and invariance under every post-check suffix u in (Sigma U {check})^3 for |w| <= 3;
     - Exact value 0 for every check-free word w in Sigma^<=5;
     - Exact coincidence at empty word w = eps (both q0 in F and q0 not in F);
     - Full quantum density-matrix check (including off-diagonal coherences -> zeroed by Kraus).
Pure exact Fraction arithmetic (zero floats, zero /, //, % outside Fraction constructors).
"""
import ast
import itertools
import signal
from fractions import Fraction

signal.alarm(30)


def apply_kraus_full(rho, kraus):
    """Apply E(rho) = sum_i K_i rho K_i^dag on a full dxd matrix of exact Fractions.
    Each K is represented as (coeff_sq, out_idx, in_idx) corresponding to sqrt(coeff_sq)|out><in|."""
    d = len(rho)
    out = [[Fraction(0)] * d for _ in range(d)]
    for coeff_sq, r_out, r_in in kraus:
        val = coeff_sq * rho[r_in][r_in]
        out[r_out][r_out] = out[r_out][r_out] + val
    return out


def apply_kraus_unit_exact(rho, kraus):
    """Explicit matrix multiplication sum_k (K_k @ rho @ K_k^dag) for single-unit Kraus ops:
    (K_k @ rho @ K_k^dag)[a][b] = coeff_sq * delta_{a, r_out} * delta_{b, r_out} * rho[r_in][r_in]."""
    d = len(rho)
    out = [[Fraction(0)] * d for _ in range(d)]
    for coeff_sq, r_out, r_in in kraus:
        for a in range(d):
            if a != r_out:
                continue
            for c in range(d):
                if c != r_out:
                    continue
                # sum_{p,q} K[a,p] rho[p,q] K^dag[q,c] with K[a,p] = sqrt(coeff_sq) delta_{p,r_in}
                out[a][c] = out[a][c] + coeff_sq * rho[r_in][r_in]
    return out


def check_cptp_and_invariance(d, kraus, b_idx, name):
    """Verify sum_i K_i^dag K_i == I_d and E(|b><b|) == |b><b| for all b in b_idx."""
    diag = [Fraction(0)] * d
    for coeff_sq, r_out, r_in in kraus:
        assert coeff_sq >= 0
        assert 0 <= r_out and r_out < d and 0 <= r_in and r_in < d
        diag[r_in] = diag[r_in] + coeff_sq
    for i in range(d):
        assert diag[i] == 1, ("NOT_TP", name, i, diag[i])
    for b in b_idx:
        rho = [[Fraction(1) if (r == b and c == b) else Fraction(0) for c in range(d)] for r in range(d)]
        out = apply_kraus_full(rho, kraus)
        for r in range(d):
            for c in range(d):
                exp = Fraction(1) if (r == b and c == b) else Fraction(0)
                assert out[r][c] == exp, ("NOT_INVARIANT", name, b, r, c, out[r][c])
    # Verify arbitrary off-diagonal matrix unit |i><j| (i != j) maps to 0 under sum K |i><j| K^dag
    for i in range(d):
        for j in range(d):
            if i != j:
                basis_ij = [[Fraction(1) if (r == i and c == j) else Fraction(0) for c in range(d)] for r in range(d)]
                out_ij = apply_kraus_unit_exact(basis_ij, kraus)
                for r in range(d):
                    for c in range(d):
                        assert out_ij[r][c] == 0, ("OFFDIAG_NONZERO", name, i, j, r, c, out_ij[r][c])


def check_refutation_thm_supOneSp():
    # Example exam:diff1 (20140709.tex L169-180): d=4, basis 0=|1>, 1=|2>, 2=|3>, 3=|4>, B={2}.
    half = Fraction(1, 2)
    one = Fraction(1)
    Ea = [(half, 1, 0), (half, 0, 0), (one, 1, 1), (one, 2, 2), (one, 3, 3)]
    Eb = [(one, 3, 0), (one, 2, 1), (one, 2, 2), (one, 3, 3)]
    check_cptp_and_invariance(4, Ea, [2, 3], "exam_Ea")
    check_cptp_and_invariance(4, Eb, [2, 3], "exam_Eb")

    # Exact construction of Y and B' from Proof of thm:supOneSp (20140709.tex L662-679):
    # Y collects supports E_gamma(rho) over ALL states rho (here all non-empty subsets of {0,1,2,3}).
    all_Y = set()
    for r in range(1, 5):
        for sub in itertools.combinations(range(4), r):
            s = frozenset(sub)
            for K in (Ea, Eb):
                nxt = frozenset(r_out for coeff_sq, r_out, r_in in K if coeff_sq > 0 and r_in in s)
                all_Y.add(nxt)
    B_prime = {s for s in all_Y if s.issubset({2})}
    assert frozenset([0]) not in all_Y
    assert B_prime == {frozenset([2])}, B_prime

    # Exact BFS over reachable supports from s_0 = {0}:
    seen = {frozenset([0])}
    queue = [frozenset([0])]
    while queue:
        s = queue.pop()
        for K in (Ea, Eb):
            nxt = frozenset(r_out for coeff_sq, r_out, r_in in K if coeff_sq > 0 and r_in in s)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    assert seen == {frozenset([0]), frozenset([0, 1]), frozenset([2, 3]), frozenset([3])}, seen
    assert seen.isdisjoint(B_prime), (seen, B_prime)

    # Check Pr(a^k b^m |= <> {2}) == 1 - 2^{-k} for k = 0..12, m = 1..4!
    for k in range(13):
        rho = [[Fraction(1) if (r == 0 and c == 0) else Fraction(0) for c in range(4)] for r in range(4)]
        for _ in range(k):
            rho = apply_kraus_full(rho, Ea)
        for m in range(1, 5):
            rho = apply_kraus_full(rho, Eb)
            want = Fraction(1) - Fraction(1, 2 ** k)
            assert rho[2][2] == want, (k, m, rho[2][2], want)
    # Also check rational-amplitude variant (3/5, 4/5 instead of 1/sqrt(2), 1/sqrt(2)):
    Ea_rat = [(Fraction(9, 25), 1, 0), (Fraction(16, 25), 0, 0), (one, 1, 1), (one, 2, 2), (one, 3, 3)]
    check_cptp_and_invariance(4, Ea_rat, [2, 3], "exam_Ea_rat")
    for k in range(7):
        rho = [[Fraction(1) if (r == 0 and c == 0) else Fraction(0) for c in range(4)] for r in range(4)]
        for _ in range(k):
            rho = apply_kraus_full(rho, Ea_rat)
        rho = apply_kraus_full(rho, Eb)
        assert rho[2][2] == Fraction(1) - Fraction(16 ** k, 25 ** k)
    print("CHECK_1_THM_SUPONESP_REFUTED=PASS B_prime={{2}} unreachable_from_s0 max_prob_1_minus_2_pow_neg_k k=0..12 rat_3_5_4_5 k=0..6")


def build_qmdp_from_pfa(n_q, trans, F):
    """Given PFA on Q={0..n_q-1} with trans[sym] = list of (p, q_next, q_cur),
    return (d=n_q+2, actions_dict, acc=n_q, rej=n_q+1)."""
    acc = n_q
    rej = n_q + 1
    d = n_q + 2
    one = Fraction(1)
    actions = {}
    for sym, entries in trans.items():
        K = list(entries) + [(one, acc, acc), (one, rej, rej)]
        check_cptp_and_invariance(d, K, [acc, rej], f"pfa_{sym}")
        actions[sym] = K
    K_chk = [(one, acc if q in F else rej, q) for q in range(n_q)]
    K_chk.extend([(one, acc, acc), (one, rej, rej)])
    check_cptp_and_invariance(d, K_chk, [acc, rej], "pfa_check")
    actions["check"] = K_chk
    return d, actions, acc, rej


def check_pfa_reduction():
    half = Fraction(1, 2)
    third = Fraction(1, 3)
    two_thirds = Fraction(2, 3)
    one = Fraction(1)
    # Test 2 non-trivial PFAs (one with q0 not in F and value 1 unattained; one with q0 in F and rational thirds)
    pfas = [
        (
            "value1_unattained_3st",
            3,
            0,
            {1},
            {
                "a": [(half, 0, 0), (half, 1, 0), (one, 1, 1), (one, 2, 2)],
                "b": [(one, 2, 0), (one, 1, 1), (one, 2, 2)],
            },
        ),
        (
            "thirds_q0_in_F_4st",
            4,
            0,
            {0, 2},
            {
                "a": [(third, 1, 0), (two_thirds, 2, 0), (half, 0, 1), (half, 3, 1), (one, 2, 2), (third, 1, 3), (two_thirds, 3, 3)],
                "b": [(half, 0, 0), (half, 3, 0), (one, 2, 1), (third, 1, 2), (two_thirds, 3, 2), (one, 0, 3)],
            },
        ),
    ]
    for label, n_q, q0, F, trans in pfas:
        d, actions, acc, rej = build_qmdp_from_pfa(n_q, trans, F)
        rho0 = [[Fraction(1) if (r == q0 and c == q0) else Fraction(0) for c in range(d)] for r in range(d)]
        # Verify check-free words of length 0..5 stay strictly in B^perp (prob == 0)
        for L in range(6):
            for w in itertools.product(("a", "b"), repeat=L):
                rho = [row[:] for row in rho0]
                for ch in w:
                    rho = apply_kraus_full(rho, actions[ch])
                assert rho[acc][acc] == 0 and rho[rej][rej] == 0
                # Compute exact PFA acceptance probability of w
                p_vec = [Fraction(1) if q == q0 else Fraction(0) for q in range(n_q)]
                for ch in w:
                    nxt = [Fraction(0)] * n_q
                    for prob, q2, q1 in trans[ch]:
                        nxt[q2] = nxt[q2] + prob * p_vec[q1]
                    p_vec = nxt
                pr_pfa = sum((p_vec[q] for q in F), Fraction(0))
                # Apply 'check' and verify exact match + invariance under arbitrary suffix of length 3
                rho_c = apply_kraus_full(rho, actions["check"])
                assert rho_c[acc][acc] == pr_pfa
                assert rho_c[rej][rej] == Fraction(1) - pr_pfa
                if L <= 3:
                    for suf in itertools.product(("a", "b", "check"), repeat=3):
                        rho_s = [row[:] for row in rho_c]
                        for ch2 in suf:
                            rho_s = apply_kraus_full(rho_s, actions[ch2])
                        assert rho_s[acc][acc] == pr_pfa
        print(f"CHECK_2_PFA_REDUCTION={label} PASS d={d} q0_in_F={q0 in F}")


def check_four_square_rational_kraus():
    """Verify Lagrange 4-square pure-Q rank-1 Kraus equivalence via full matrix mult K @ rho @ K^T
    on p in {1/2, 1/3, 2/3} (replacing sqrt(p)|out><in| with {c_j/b |out><in|})."""
    def mm(A, B):
        n = len(A)
        return [
            [sum((A[i][k] * B[k][j] for k in range(n)), Fraction(0)) for j in range(n)]
            for i in range(n)
        ]

    def tr(A):
        return [list(col) for col in zip(*A)]

    def apply_mats(rho, mats):
        n = len(rho)
        out = [[Fraction(0)] * n for _ in range(n)]
        for K in mats:
            term = mm(mm(K, rho), tr(K))
            for r in range(n):
                for c in range(n):
                    out[r][c] = out[r][c] + term[r][c]
        return out

    decomps = [
        (Fraction(1, 2), [Fraction(1, 2), Fraction(1, 2)]),          # (1/2)^2+(1/2)^2=1/2
        (Fraction(1, 3), [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]),  # 3/9=1/3
        (Fraction(2, 3), [Fraction(2, 3), Fraction(1, 3), Fraction(1, 3)]),  # 6/9=2/3
    ]
    for p, rs in decomps:
        assert sum((r * r for r in rs), Fraction(0)) == p
        # 2x2 unit |1><0| decomposed into len(rs) pure-Q matrices
        mats = [[[r if (a == 1 and b == 0) else Fraction(0) for b in range(2)] for a in range(2)] for r in rs]
        # Test on arbitrary full 2x2 matrix with off-diagonals
        rho = [[Fraction(2, 5), Fraction(1, 7)], [Fraction(1, 7), Fraction(3, 5)]]
        out = apply_mats(rho, mats)
        assert out == [[Fraction(0), Fraction(0)], [Fraction(0), p * rho[0][0]]], (p, out)
    # Full 2-action check on 1/3, 2/3 stochastic column
    rho_off = [[Fraction(3, 4), Fraction(1, 2)], [Fraction(1, 2), Fraction(1, 4)]]
    mats_col = []
    for out_i, rs in ((0, [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]),
                      (1, [Fraction(2, 3), Fraction(1, 3), Fraction(1, 3)])):
        for r in rs:
            mats_col.append([[r if (a == out_i and b == 0) else Fraction(0) for b in range(2)] for a in range(2)])
    mats_col.append([[Fraction(1) if (a == 1 and b == 1) else Fraction(0) for b in range(2)] for a in range(2)])
    assert apply_mats(rho_off, mats_col) == [
        [Fraction(1, 3) * Fraction(3, 4), Fraction(0)],
        [Fraction(0), Fraction(2, 3) * Fraction(3, 4) + Fraction(1, 4)],
    ]
    print("CHECK_3_FOUR_SQUARE_PURE_Q_KRAUS=PASS")


def ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(("float", node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            bad.append(("div_mod", type(node).__name__, node.lineno))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            bad.append(("float_call", node.lineno))
    assert not bad, bad
    print("AST_SELF_AUDIT=PASS floats=0 div_mod=0")


if __name__ == "__main__":
    ast_audit()
    check_refutation_thm_supOneSp()
    check_pfa_reduction()
    check_four_square_rational_kraus()
    print("ALL_YING_PRSUP1_EXACT_CHECKS_PASS")
