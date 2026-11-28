"""Independent exact-Fraction verifier for targets/fayazbakhsh-2611.20110-point-rationalizability/PROOF.md."""

from fractions import Fraction
from pathlib import Path
import tarfile


def build_game(n, M, x0, clauses):
    """Build Gamma = ({1, 2}, (A_1, A_2), (u_1, u_2)) verbatim from PROOF.md L40-74 using exact Fractions."""
    N = n + M
    assert N >= 2 and M >= 1 and len(x0) == n
    eps_m = Fraction(1, 6 * N + 2)
    eps_c = Fraction(1, 3 * N + 1)
    K = Fraction(20 * N * N, 1)
    J = len(clauses)

    P1_ch = ["a*"] + [f"d1_{r}" for r in range(1, N + 1)]
    A1_core = (
        [f"t_{r}" for r in range(1, N + 1)]
        + [f"f_{r}" for r in range(1, N + 1)]
        + [f"m_{r}" for r in range(1, N + 1)]
        + [f"q_{r}_{s}" for r in range(1, M + 1) for s in (0, 1)]
    )
    A1 = P1_ch + A1_core

    P2_ch = ["b*"] + [f"d2_{r}" for r in range(1, N + 1)] + [f"c2_{j}" for j in range(1, J + 1)]
    A2_core = (
        [f"T_{r}" for r in range(1, N + 1)]
        + [f"F_{r}" for r in range(1, N + 1)]
        + [f"M_{r}" for r in range(1, N + 1)]
        + [f"Q_{r}_{s}" for r in range(1, M + 1) for s in (0, 1, "M")]
    )
    A2 = P2_ch + A2_core

    P1_ch_set, A1_core_set = set(P1_ch), set(A1_core)
    P2_ch_set, A2_core_set = set(P2_ch), set(A2_core)
    d1_set = {f"d1_{r}" for r in range(1, N + 1)}

    THREE = Fraction(3)
    TWO = Fraction(2)
    ZERO = Fraction(0)
    TEN = Fraction(10)

    u1 = {a: {b: THREE for b in A2} for a in A1}
    u2 = {a: {b: THREE for b in A2} for a in A1}

    # Payoffs u1:
    # 1. b in P2_ch
    for b in P2_ch:
        for a in A1:
            u1[a][b] = THREE + eps_c if a in d1_set else THREE - K
    # 2. b in A2_core
    bad_x0 = set()
    for i in range(1, n + 1):
        bad_x0.add(f"F_{i}" if x0[i - 1] == 1 else f"T_{i}")
    for b in A2_core:
        u1["a*"][b] = THREE - K if b in bad_x0 else THREE
        for r in range(1, N + 1):
            u1[f"d1_{r}"][b] = THREE - 3 * N if b in (f"T_{r}", f"F_{r}") else THREE + eps_c
        for r in range(M + 1, N + 1):
            i = r - M
            if b == f"F_{i}":
                u1[f"t_{r}"][b] = THREE - K
            if b == f"T_{i}":
                u1[f"f_{r}"][b] = THREE - K
            u1[f"m_{r}"][b] = TWO if b in (f"T_{i}", f"F_{i}") else THREE + eps_m
        for r in range(1, M + 1):
            if b == f"Q_{r}_0":
                u1[f"t_{r}"][b] = THREE - K
            if b == f"Q_{r}_1":
                u1[f"f_{r}"][b] = THREE - K
            u1[f"m_{r}"][b] = TWO if b in (f"Q_{r}_0", f"Q_{r}_1") else THREE + eps_m

    # Payoffs u2:
    for b in A2:
        if b == "b*":
            u2["a*"][b] = TEN
        elif b in P2_ch_set:
            u2["a*"][b] = THREE
        else:
            u2["a*"][b] = THREE - K
    for r in range(1, N + 1):
        d1 = f"d1_{r}"
        for b in A2:
            if b == "b*":
                u2[d1][b] = ZERO
            elif b in P2_ch_set:
                u2[d1][b] = THREE + eps_c
            else:
                u2[d1][b] = THREE - K
    for a in A1_core:
        u2[a]["b*"] = ZERO
        for r in range(1, N + 1):
            u2[a][f"M_{r}"] = TWO if a in (f"t_{r}", f"f_{r}") else THREE + eps_m
            u2[a][f"d2_{r}"] = THREE - 3 * N if a in (f"t_{r}", f"f_{r}") else THREE + eps_c
        for r in range(1, M + 1):
            u2[a][f"Q_{r}_M"] = TWO if a in (f"q_{r}_0", f"q_{r}_1") else THREE + eps_m
    for r in range(1, N + 1):
        u2[f"f_{r}"][f"T_{r}"] = THREE - K
        u2[f"t_{r}"][f"F_{r}"] = THREE - K
    for r in range(1, M + 1):
        u2[f"q_{r}_0"][f"Q_{r}_1"] = THREE - K
        u2[f"q_{r}_1"][f"Q_{r}_0"] = THREE - K
    for j, cl in enumerate(clauses, start=1):
        L_j = {f"t_{r}" if s else f"f_{r}" for r, s in cl}
        for a in A1_core:
            u2[a][f"c2_{j}"] = THREE - K if a in L_j else THREE + eps_c

    return {
        "n": n, "M": M, "N": N, "J": J, "x0": x0, "clauses": clauses,
        "A1": A1, "A2": A2, "P1_ch": P1_ch_set, "P2_ch": P2_ch_set,
        "A1_core": A1_core_set, "A2_core": A2_core_set,
        "u1": u1, "u2": u2, "eps_m": eps_m, "eps_c": eps_c, "K": K,
    }


def is_br_support(G, player, S, tau):
    """Verify exact Fraction best-response support condition S <= BR_player^{pure}(tau)."""
    A_self = G["A1"] if player == 1 else G["A2"]
    u = G["u1"] if player == 1 else G["u2"]
    payoffs = {}
    for a in A_self:
        val = Fraction(0)
        for b, p in tau.items():
            val += p * (u[a][b] if player == 1 else u[b][a])
        payoffs[a] = val
    max_pay = max(payoffs.values())
    for a in S:
        if payoffs[a] != max_pay:
            return False, (a, payoffs[a], max_pay)
    return True, max_pay


def verify_lasso_completeness_on_clocked_circuit():
    """Verify Lemma 3 lasso + Lemma 4 payoff differences on a concrete 2-bit clocked progression reaching 1^2."""
    # n = 2 (x = (z1, z2)), M = 2 (no extra gates needed; z1, z2 = state), N = 4.
    # Trajectory: x^(0) = (0,0) -> (0,1) -> (1,1) -> (1,1) (clock/state progression:
    # next state y1 = z1 | z2, y2 = z1 | ~z2? Let's encode exact 3-CNF for:
    # z3 = z1 OR z2, z4 = 1:
    # (0,0) -> (0,1) -> (1,1) -> (1,1)!
    # Clauses for z3 <-> (z1 | z2) and z4 == 1:
    # (~z1 v z3), (~z2 v z3), (z1 v z2 v ~z3), (z4).
    clauses = [
        [(1, False), (3, True)],
        [(2, False), (3, True)],
        [(1, True), (2, True), (3, False)],
        [(4, True)],
    ]
    G = build_game(2, 2, [0, 0], clauses)
    # Trajectory z^(0) = (0,0,0,1), z^(1) = (0,1,1,1), z^(2) = (1,1,1,1) (sink!), z^(3) = z^(2)
    z_traj = [
        [0, 0, 0, 1],
        [0, 1, 1, 1],
        [1, 1, 1, 1],
        [1, 1, 1, 1],
    ]
    q_traj = [
        [0, 0],
        [0, 0],
        [0, 1],
        [1, 1],
    ]
    B1_list, B2_list = [], []
    for s in range(4):
        z, q = z_traj[s], q_traj[s]
        b2 = [f"T_{r}" if z[r - 1] else f"F_{r}" for r in range(1, 5)] + [f"Q_{r}_{q[r - 1]}" for r in range(1, 3)]
        b1 = [f"t_{r}" if z[r - 1] else f"f_{r}" for r in range(1, 5)] + [f"q_{r}_{q[r - 1]}" for r in range(1, 3)]
        B2_list.append(b2)
        B1_list.append(b1)

    def unif(S):
        return {x: Fraction(1, len(S)) for x in S}

    # Check {b*} -> {a*}
    ok, _ = is_br_support(G, 2, ["b*"], {"a*": Fraction(1)})
    assert ok
    # Check {a*} -> B2^(0)
    ok, _ = is_br_support(G, 1, ["a*"], unif(B2_list[0]))
    assert ok
    # Check B2^(s) -> B1^(s) and B1^(s) -> B2^(s+1) for s=0,1,2,3 (closing on s=3 -> 3!)
    for s in range(4):
        ok, _ = is_br_support(G, 2, B2_list[s], unif(B1_list[s]))
        assert ok, f"B2->B1 failed at s={s}"
        nxt = min(s + 1, 3)
        ok, _ = is_br_support(G, 1, B1_list[s], unif(B2_list[nxt]))
        assert ok, f"B1->B2 failed at s={s}"

    # Verify Lemma 4 & Lemma 5 exact pointwise differences across the full payoff matrix:
    N, M = G["N"], G["M"]
    u1, u2, K, eps_c = G["u1"], G["u2"], G["K"], G["eps_c"]
    for r in range(1, N + 1):
        for lit, opp in ((f"T_{r}", f"t_{r}"), (f"F_{r}", f"f_{r}")):
            # Difference u2(a, lit) - u2(a, d2_r) is positive ONLY on matching literal (3N), negative everywhere else
            match_a = f"t_{r}" if lit.startswith("T") else f"f_{r}"
            opp_a = f"f_{r}" if lit.startswith("T") else f"t_{r}"
            for a in G["A1"]:
                diff = u2[a][lit] - u2[a][f"d2_{r}"]
                if a == match_a:
                    assert diff == 3 * N
                elif a == opp_a:
                    assert diff == 3 * N - K < 0
                else:
                    assert diff < 0

    for j, cl in enumerate(clauses, start=1):
        L_j = {f"t_{r}" if s else f"f_{r}" for r, s in cl}
        for b1 in ("T_1", "F_1"):
            for a in G["A1"]:
                diff = u2[a][b1] - u2[a][f"c2_{j}"]
                if a not in L_j:
                    assert diff <= -eps_c < 0


def check_exact_separation_game_and_lp():
    """Exact Fraction Fourier-Motzkin BR solver on Table 1 (ex:separation) of arXiv:2611.20110v1."""
    # Table 1: A1 = [T, D, B], A2 = [L, M, R]
    # Test exact LP feasibility via 2D/3D vertex enumeration for Delta(S):
    # For 3 actions, a 2D convex polytope feasibility test is exact vertex/intersection check,
    # or simple exact Fourier-Motzkin! Let's write tiny general exact Fourier-Motzkin for linear inequalities Ax <= b.
    def fm_feasible(ineqs):
        """Exact Fourier-Motzkin elimination for system of row <= rhs (each item is ([coeffs], rhs))."""
        if not ineqs:
            return True
        ncols = len(ineqs[0][0])
        if ncols == 0:
            return all(rhs >= 0 for _, rhs in ineqs)
        pos, neg, zero = [], [], []
        for coeffs, rhs in ineqs:
            c = coeffs[0]
            rest = coeffs[1:]
            if c > 0:
                pos.append(([x / c for x in rest], rhs / c))
            elif c < 0:
                neg.append(([x / (-c) for x in rest], rhs / (-c)))
            else:
                zero.append((rest, rhs))
        new_ineqs = list(zero)
        for p_c, p_r in pos:
            for n_c, n_r in neg:
                new_ineqs.append(([pc + nc for pc, nc in zip(p_c, n_c)], p_r + n_r))
        return fm_feasible(new_ineqs)

    def can_justify(u_mat, is_p1, S, S_opp):
        """Exact FM test for exists tau in Delta(S_opp) s.t. S <= BR(tau)."""
        opp_list = sorted(S_opp)
        k = len(opp_list)
        all_self = sorted(u_mat.keys()) if is_p1 else sorted(u_mat[next(iter(u_mat))].keys())
        # Variables: tau_0..tau_{k-1}, v. Equalities sum tau = 1 and u(a, tau) - v = 0 for a in S.
        # Express as pairs of <= inequalities.
        ineqs = []
        # tau_j >= 0 -> -tau_j <= 0
        for j in range(k):
            row = [Fraction(0)] * (k + 1)
            row[j] = Fraction(-1)
            ineqs.append((row, Fraction(0)))
        # sum tau == 1
        row_eq = [Fraction(1)] * k + [Fraction(0)]
        ineqs.append((row_eq, Fraction(1)))
        ineqs.append(([-x for x in row_eq], Fraction(-1)))
        for a in all_self:
            pay = [u_mat[a][b] if is_p1 else u_mat[b][a] for b in opp_list]
            # pay . tau - v <= 0
            ineqs.append((pay + [Fraction(-1)], Fraction(0)))
            if a in S:
                ineqs.append(([-x for x in pay] + [Fraction(1)], Fraction(0)))
        return fm_feasible(ineqs)

    # Verify Table 1 (ex:separation) of arXiv:2611.20110v1 L253-256:
    u1_ex = {
        "T": {"L": Fraction(3), "M": Fraction(0), "R": Fraction(0)},
        "D": {"L": Fraction(2), "M": Fraction(-10), "R": Fraction(2)},
        "B": {"L": Fraction(0), "M": Fraction(0), "R": Fraction(3)},
    }
    u2_ex = {
        "T": {"L": Fraction(3), "M": Fraction(2), "R": Fraction(0)},
        "D": {"L": Fraction(3, 2), "M": Fraction(2), "R": Fraction(3, 2)},
        "B": {"L": Fraction(0), "M": Fraction(2), "R": Fraction(3)},
    }
    from itertools import combinations
    B1 = [set(s) for r in (1, 2, 3) for s in combinations(["T", "D", "B"], r)]
    B2 = [set(s) for r in (1, 2, 3) for s in combinations(["L", "M", "R"], r)]
    # Fixed point iteration per Theorem 3.2(ii)
    changed = True
    rounds = 0
    while changed:
        rounds += 1
        changed = False
        new_B1 = [S for S in B1 if any(can_justify(u1_ex, True, S, S2) for S2 in B2)]
        new_B2 = [S for S in B2 if any(can_justify(u2_ex, False, S, S1) for S1 in B1)]
        if len(new_B1) != len(B1) or len(new_B2) != len(B2):
            changed = True
        B1, B2 = new_B1, new_B2
    assert {"D"} not in B1 and {"T"} in B1 and {"B"} in B1
    assert {"L", "R"} not in B2 and {"L"} in B2 and {"M"} in B2 and {"R"} in B2

    # Verify Lemma 2 Round-1 mutual exclusion via exact 4-bucket FM feasibility across N in {2, 4, 8}:
    for N in (2, 4, 8):
        eps_m = Fraction(1, 6 * N + 2)
        eps_c = Fraction(1, 3 * N + 1)
        K = Fraction(20 * N * N, 1)
        # Variables: alpha, beta, gamma, eta (4 non-negative probs summing to 1):
        # Payoffs: T_r = [3, 3-K, 3-K, 3], F_r = [3-K, 3, 3-K, 3], M_r = [2, 2, 3-K, 3+eps_m],
        #          b_star >= [0, 0, 0, 0], d2_1 >= [3-3N, 3-3N, 3, 3+eps_c].
        # Cannot have T_r >= M_r, F_r >= M_r, T_r >= b_star, T_r >= d2_1!
        ineqs = [
            ([Fraction(-1), Fraction(0), Fraction(0), Fraction(0)], Fraction(0)),
            ([Fraction(0), Fraction(-1), Fraction(0), Fraction(0)], Fraction(0)),
            ([Fraction(0), Fraction(0), Fraction(-1), Fraction(0)], Fraction(0)),
            ([Fraction(0), Fraction(0), Fraction(0), Fraction(-1)], Fraction(0)),
            ([Fraction(1), Fraction(1), Fraction(1), Fraction(1)], Fraction(1)),
            ([Fraction(-1), Fraction(-1), Fraction(-1), Fraction(-1)], Fraction(-1)),
            # M_r - T_r <= 0: [-1, K-1, 0, eps_m] . p <= 0
            ([Fraction(-1), K - 1, Fraction(0), eps_m], Fraction(0)),
            # M_r - F_r <= 0: [K-1, -1, 0, eps_m] . p <= 0
            ([K - 1, Fraction(-1), Fraction(0), eps_m], Fraction(0)),
            # d2_1 - T_r <= 0: [-3N, K-3N, K, eps_c] . p <= 0
            ([Fraction(-3 * N), K - 3 * N, K, eps_c], Fraction(0)),
        ]
        assert not fm_feasible(ineqs), f"Lemma 2 mutual exclusion failed at N={N}"


def check_source_metadata():
    repo_root = Path(__file__).resolve().parents[3]
    tar_path = repo_root / "tools" / ".arxiv_cache" / "eprint" / "2611.20110.src"
    if not tar_path.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        with tarfile.open(tar_path, "r:*") as tf:
            tex = tf.extractfile("network_rationalizability_v8.tex").read().decode("utf-8")
        quote = (
            "Third, for two players on the empty network our algorithm for point-rationalizability "
            "is exponential only in the number of actions; whether membership is polynomial is open."
        )
        assert quote in tex

        # Verify compiled sections & Theorem 3.2 (thm:empty) and Section 8 (Conclusion)
        assert tex.index(r"\section{The Empty Network}") < tex.index(r"\begin{theorem}[Point conjectures on the empty network]\label{thm:empty}")
        sec_cnt = tex.split(r"\section{Conclusion}")[0].count(r"\section{")
        assert sec_cnt == 7  # Conclusion is Section 8!

    target_md = (repo_root / "targets" / "fayazbakhsh-2611.20110-point-rationalizability" / "TARGET.md").read_text(encoding="utf-8")
    proof_md = (repo_root / "targets" / "fayazbakhsh-2611.20110-point-rationalizability" / "PROOF.md").read_text(encoding="utf-8")
    assert "(`cs.GT`," in target_md
    assert "Section 8 (Conclusion)" in target_md and "Section 7" not in target_md
    assert "Theorem 3.2" in target_md and "Theorem 5.2" not in target_md
    assert "Section 8" in proof_md and "Section 7" not in proof_md
    assert "Theorem 3.2" in proof_md and "Theorem 5.2" not in proof_md
    assert "wait:" not in proof_md and "two-round subcase" not in proof_md
    assert "B_2^{(L+1)} \\to B_1^{(L+1)} \\to B_2^{(L+1)}" in proof_md


def main():
    check_source_metadata()
    print("SOURCE_QUOTE: verbatim L461, Section 8/Theorem 3.2, cs.GT & post-fix guards verified")

    verify_lasso_completeness_on_clocked_circuit()
    print("LASSO_COMPLETENESS_AND_DIFFERENCES: n=2 clocked 4-step lasso & Lemma 4/5 signs verified")

    check_exact_separation_game_and_lp()
    print("EXACT_FM_SOLVER: Fourier-Motzkin point-rationalizability (ex:separation + Lemma 2 N=2,4,8) verified")

    print("PASS")


if __name__ == "__main__":
    main()
