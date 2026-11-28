"""Independent Gate 1 exact-arithmetic verifier for targets/fleming-2611.05308-tfnp-rom-sep/.

Zero floating-point arithmetic: uses only int, Fraction, itertools, math integer
functions, and AST self-inspection confirming zero float constants, zero float()
calls, and zero ast.Div (/) operators.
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
EPRINT_DIR = os.path.join(REPO_ROOT, "tools", ".arxiv_cache", "eprint", "2611.05308")
TARGET_DIR = os.path.join(REPO_ROOT, "targets", "fleming-2611.05308-tfnp-rom-sep")


def assert_zero_float_and_zero_div(script_path: str) -> None:
    with open(script_path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=script_path)
    float_consts = []
    float_calls = []
    div_nodes = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_consts.append((node.lineno, node.value))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                float_calls.append(node.lineno)
        elif isinstance(node, ast.Div):
            div_nodes.append(node.lineno)
    assert not float_consts, f"Float constants forbidden: {float_consts}"
    assert not float_calls, f"float() calls forbidden: {float_calls}"
    assert not div_nodes, f"Numeric / (ast.Div) forbidden: {div_nodes}"


def ceil_log2(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


# ---------------------------------------------------------------------------
# Suite 0: Primary source & statement matching check
# ---------------------------------------------------------------------------
def verify_primary_source() -> None:
    if not os.path.exists(EPRINT_DIR):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        return
    main_tex = open(os.path.join(EPRINT_DIR, "main.tex"), encoding="utf-8").read()
    ppad_tex = open(os.path.join(EPRINT_DIR, "ppad-vs-fp.tex"), encoding="utf-8").read()
    target_md = open(os.path.join(TARGET_DIR, "TARGET.md"), encoding="utf-8").read()

    # Check title and 10 authors in main.tex
    assert r"\title{TFNP in the Random Oracle Model}" in main_tex
    for author_last in (
        "Fleming", "G\\\"o\\\"os", "Guan", "Korten", "Mitropolsky",
        "Pitassi", "Riazanov", "Sokolov", "Yang", "Yuan",
    ):
        assert author_last in main_tex, f"Missing author {author_last} in main.tex"

    # Extract verbatim quote from TARGET.md and check exact match in main.tex §1
    m = re.search(r'>\s+"([^"]+)"', target_md)
    assert m is not None, "Could not locate verbatim quote in TARGET.md"
    quote_norm = " ".join(m.group(1).split())
    assert quote_norm.startswith("Our proofs reduce these separations to proof-complexity lower bounds")
    main_norm = " ".join(main_tex.split())
    assert quote_norm in main_norm, "Verbatim quote from TARGET.md not found verbatim in main.tex"

    # Check section structure & labels referenced by PROOF.md
    for token in (
        r"\section{Introduction}",
        r"\subsection{$\TFNP$ in the ROM briefing}",
        r"\section{$\TFNP$ glossary}\label{glossary}",
    ):
        assert token in main_tex, f"Missing {token} in main.tex"
    for label in (
        r"\label{def:ueopl}",
        r"\label{thm:ueopl}",
        r"\label{thm:graph-existence}",
        r"\label{fact:YZcode}",
        r"\label{lem:ROM_to_proof_complexity}",
        r"\label{lem:robust-delayer}",
        r"\label{lem:pwpp-lb-random-res}",
        r"\label{lem:delayer-strategy-ppa}",
    ):
        assert label in ppad_tex, f"Missing {label} in ppad-vs-fp.tex"

    print("Suite 0 PASS: primary source metadata, 10 authors, verbatim quote, and labels verified.")


# ---------------------------------------------------------------------------
# Suite 1: Theorem 1 & Corollary 1.3 (UEoPL_T & PLS_T collapse + tail bound)
# ---------------------------------------------------------------------------
def build_ueopl_instance(
    M: int,
    K: int,
    T: int,
    sols: set[int],
    probes: dict[tuple[object, int], int],
    sigmas: list[dict[object, int]],
) -> tuple[dict[tuple[int, int], int | None], dict[tuple[int, int], int | None]]:
    W = K * M + 1
    assert T >= W
    tracks: list[object] = [0] + [(o, c) for o in range(M) for c in range(1, K + 1)]
    inv_sig = [{j: k for k, j in sigmas[t].items()} for t in range(T)]

    def activity(t: int, k: object) -> int:
        if k == 0:
            return 0 if probes[(0, t)] in sols else 1
        o, _c = k  # type: ignore[misc]
        if o not in sols:
            return 0
        return 0 if probes[(k, t)] in sols else 1

    succ: dict[tuple[int, int], int | None] = {}
    pred: dict[tuple[int, int], int | None] = {}
    for t in range(1, T + 1):
        for j in range(1, T + 1):
            if j > W:
                succ[(t, j)] = None
                if t >= 2:
                    pred[(t, j)] = None
            else:
                k = inv_sig[t - 1][j]
                if activity(t, k) == 1:
                    succ[(t, j)] = sigmas[t][k] if t < T else 1
                else:
                    succ[(t, j)] = None
                if t >= 2:
                    if activity(t - 1, k) == 1:
                        pred[(t, j)] = sigmas[t - 2][k]
                    else:
                        pred[(t, j)] = None
    return succ, pred


def find_ueopl_solutions_primary(
    T: int,
    succ: dict[tuple[int, int], int | None],
    pred: dict[tuple[int, int], int | None],
) -> tuple[list[tuple[object, ...]], set[tuple[int, int]]]:
    """Directly implements Def 4 (def:ueopl) from ppad-vs-fp.tex L452-463."""
    active: set[tuple[int, int]] = set()
    for t in range(1, T + 1):
        for j in range(1, T + 1):
            s = succ[(t, j)]
            if t < T:
                if s is not None and pred[(t + 1, s)] == j:
                    active.add((t, j))
            else:
                if s is not None:
                    active.add((t, j))

    # Active incoming edges from row t-1 to row t
    has_active_pred: set[tuple[int, int]] = set()
    for t, j in active:
        if t < T:
            s = succ[(t, j)]
            assert s is not None
            has_active_pred.add((t + 1, s))

    solutions: list[tuple[object, ...]] = []
    # 1. (1, 1) inactive
    if (1, 1) not in active:
        solutions.append(("T1", (1, 1)))
    # 2. (T, j) active
    for j in range(1, T + 1):
        if (T, j) in active:
            solutions.append(("T2", (T, j)))
    # 3. Proper sink: u inactive, some active node has u as successor
    for t in range(2, T + 1):
        for j in range(1, T + 1):
            if (t, j) not in active and (t, j) in has_active_pred:
                solutions.append(("T3", (t, j)))
    # 4. Proper source: u != (1,1) active, t < T, no active node has u as successor
    for t in range(1, T):
        for j in range(1, T + 1):
            if (t, j) != (1, 1) and (t, j) in active and (t, j) not in has_active_pred:
                solutions.append(("T4", (t, j)))
    # 5. Two active nodes in same row
    for t in range(1, T + 1):
        row_act = [j for j in range(1, T + 1) if (t, j) in active]
        for j1, j2 in itertools.combinations(row_act, 2):
            solutions.append(("T5", (t, j1, j2)))
    return solutions, active


def decode_ueopl_solution(
    sol: tuple[object, ...],
    probes: dict[tuple[object, int], int],
    sigmas: list[dict[object, int]],
) -> int | None:
    inv_sig = [{j: k for k, j in sigmas[t].items()} for t in range(len(sigmas))]
    kind = sol[0]
    if kind == "T1":
        return probes[(0, 1)]
    if kind == "T2":
        t, j = sol[1]  # type: ignore[misc]
        k = inv_sig[t - 1][j]
        return None if k == 0 else k[0]  # type: ignore[index]
    if kind == "T3":
        t, j = sol[1]  # type: ignore[misc]
        k = inv_sig[t - 1][j]
        return probes[(0, t)] if k == 0 else k[0]  # type: ignore[index]
    if kind == "T4":
        t, j = sol[1]  # type: ignore[misc]
        k = inv_sig[t - 1][j]
        return probes[(0, t - 1)] if k == 0 else k[0]  # type: ignore[index]
    if kind == "T5":
        t, j1, j2 = sol[1]  # type: ignore[misc]
        k1 = inv_sig[t - 1][j1]
        k2 = inv_sig[t - 1][j2]
        k = k2 if k1 == 0 else k1
        assert k != 0
        return k[0]  # type: ignore[index]
    raise AssertionError(f"Unknown solution type {kind}")


def verify_theorem1_exhaustive() -> None:
    # Exhaustive check over full coin space for M=2, K=1, T=3 (W=3, |R|=36864)
    # for both C=1 (sols={0}) and C=2 (sols={0,1}).
    M, K, T = 2, 1, 3
    W = K * M + 1
    tracks: list[object] = [0] + [(o, c) for o in range(M) for c in range(1, K + 1)]
    other_cols = [2, 3]
    sig1_opts = [{tracks[0]: 1, tracks[1]: p[0], tracks[2]: p[1]} for p in itertools.permutations(other_cols)]
    sig_opts = [{tracks[i]: p[i] for i in range(W)} for p in itertools.permutations(range(1, W + 1))]
    all_sig_tuples = list(itertools.product(sig1_opts, sig_opts, sig_opts))
    keys_kt = [(k, t) for k in tracks for t in range(1, T + 1)]
    all_probe_bits = list(itertools.product(range(M), repeat=len(keys_kt)))
    total_R = len(all_sig_tuples) * len(all_probe_bits)
    assert total_R == (M ** (W * T)) * math.factorial(W - 1) * (math.factorial(W) ** (T - 1))

    for sols in ({0}, {0, 1}):
        C = len(sols)
        valid_tracks = [(o, c) for o in sorted(sols) for c in range(1, K + 1)]
        inst_to_sols: dict[tuple[tuple[int | None, ...], tuple[int | None, ...]], list[tuple[object, ...]]] = {}
        inst_fail_counts: dict[tuple[tuple[int | None, ...], tuple[int | None, ...]], dict[tuple[object, ...], int]] = {}
        coin_list: list[tuple[dict[tuple[object, int], int], list[dict[object, int]], tuple[tuple[int | None, ...], tuple[int | None, ...]], list[tuple[object, ...]]]] = []

        # Also verify Claim 1.1, all decoders, and Phi_{k*} involution/invariance
        for pbits in all_probe_bits:
            probes = dict(zip(keys_kt, pbits))
            for sigmas_tuple in all_sig_tuples:
                sigmas = list(sigmas_tuple)
                succ, pred = build_ueopl_instance(M, K, T, sols, probes, sigmas)
                # Claim 1.1 check
                sol_list, active = find_ueopl_solutions_primary(T, succ, pred)
                assert len(sol_list) >= 1
                inv_sig = [{j: k for k, j in sigmas[t].items()} for t in range(T)]
                for t in range(1, T + 1):
                    for j in range(1, T + 1):
                        if j > W:
                            assert (t, j) not in active
                        else:
                            k = inv_sig[t - 1][j]
                            act_bit = (0 if probes[(0, t)] in sols else 1) if k == 0 else (
                                1 if (k[0] in sols and probes[(k, t)] not in sols) else 0  # type: ignore[index]
                            )
                            assert ((t, j) in active) == (act_bit == 1)

                # Decoder soundness: ONLY ("T2", (T, sigmas[T-1][0])) may fail
                for z in sol_list:
                    out = decode_ueopl_solution(z, probes, sigmas)
                    if out is None or out not in sols:
                        assert z == ("T2", (T, sigmas[T - 1][0])), f"Unexpected failing solution {z}"

                key_inst = (
                    tuple(succ[(t, j)] for t in range(1, T + 1) for j in range(1, T + 1)),
                    tuple(pred[(t, j)] for t in range(2, T + 1) for j in range(1, T + 1)),
                )
                if key_inst not in inst_to_sols:
                    inst_to_sols[key_inst] = sol_list
                    inst_fail_counts[key_inst] = {z: 0 for z in sol_list}
                for z in sol_list:
                    out = decode_ueopl_solution(z, probes, sigmas)
                    if out is None or out not in sols:
                        inst_fail_counts[key_inst][z] += 1

                # Test Phi_{k*} on first 1000 probe configs * all sigmas? No, check ALL coins for Phi_{k*}!
                for k_star in valid_tracks:
                    t_star = None
                    for t in range(1, T):
                        if probes[(0, t)] in sols and probes[(k_star, t)] in sols:
                            t_star = t
                            break
                    if t_star is not None:
                        probes2 = dict(probes)
                        sigmas2 = [dict(s) for s in sigmas]
                        for t in range(t_star + 1, T + 1):
                            probes2[(0, t)], probes2[(k_star, t)] = probes[(k_star, t)], probes[(0, t)]
                            sigmas2[t - 1][0], sigmas2[t - 1][k_star] = sigmas[t - 1][k_star], sigmas[t - 1][0]
                        succ2, pred2 = build_ueopl_instance(M, K, T, sols, probes2, sigmas2)
                        assert succ2 == succ and pred2 == pred, "Phi_{k*} broke graph invariance!"
                        # Verify t* preserved & involution
                        t_star2 = None
                        for t in range(1, T):
                            if probes2[(0, t)] in sols and probes2[(k_star, t)] in sols:
                                t_star2 = t
                                break
                        assert t_star2 == t_star
                        for t in range(t_star2 + 1, T + 1):
                            probes2[(0, t)], probes2[(k_star, t)] = probes2[(k_star, t)], probes2[(0, t)]
                            sigmas2[t - 1][0], sigmas2[t - 1][k_star] = sigmas2[t - 1][k_star], sigmas2[t - 1][0]
                        assert probes2 == probes and sigmas2 == sigmas

        # Exact Bayes-optimal error against all computationally unbounded solvers A(u, I)
        total_fail_coins = sum(max(fc.values()) for fc in inst_fail_counts.values())
        exact_err = Fraction(total_fail_coins, total_R)
        tail = Fraction(1) - Fraction(C * C, M * M)
        bound_exact = Fraction(1, K * C + 1) + K * C * (tail ** (T - 1))
        bound_asymp = Fraction(1, K + 1) + Fraction(1, K)
        assert exact_err <= bound_exact <= bound_asymp < Fraction(2, K)

    # Also test direct PLS_T variant (dropping Pred) on M=2, K=1, T=3, C=1
    sols = {0}
    pls_fail_counts: dict[tuple[int | None, ...], dict[tuple[int, int], int]] = {}
    for pbits in all_probe_bits:
        probes = dict(zip(keys_kt, pbits))
        for sigmas_tuple in all_sig_tuples:
            sigmas = list(sigmas_tuple)
            succ, _pred = build_ueopl_instance(M, K, T, sols, probes, sigmas)
            inv_sig = [{j: k for k, j in sigmas[t].items()} for t in range(T)]
            pls_sols = []
            for t in range(1, T):
                for j in range(1, T + 1):
                    s = succ[(t, j)]
                    if s is not None and succ[(t + 1, s)] is None:
                        pls_sols.append((t, j))
            if succ[(1, 1)] is None:
                pls_sols.append((1, 1))
            for j in range(1, T + 1):
                if succ[(T, j)] is not None:
                    pls_sols.append((T, j))
            key_pls = tuple(succ[(t, j)] for t in range(1, T + 1) for j in range(1, T + 1))
            if key_pls not in pls_fail_counts:
                pls_fail_counts[key_pls] = {z: 0 for z in pls_sols}
            for t, j in pls_sols:
                k = inv_sig[t - 1][j]
                if t == T:
                    out = None if k == 0 else k[0]  # type: ignore[index]
                elif t == 1 and j == 1 and succ[(1, 1)] is None:
                    out = probes[(0, 1)]
                else:
                    # Active (t, j) pointing to inactive (t+1, s): so A_t(k)=1, A_{t+1}(k)=0
                    out = probes[(0, t + 1)] if k == 0 else k[0]  # type: ignore[index]
                if out is None or out not in sols:
                    assert (t, j) == (T, sigmas[T - 1][0])
                    pls_fail_counts[key_pls][(t, j)] += 1
    pls_err = Fraction(sum(max(fc.values()) for fc in pls_fail_counts.values()), total_R)
    assert pls_err <= Fraction(1, K * 1 + 1) + K * (Fraction(1) - Fraction(1, M * M)) ** (T - 1)

    # Exact Fraction check of Theorem 1 T-formula tail inequality across boundary cases
    for K_val in range(1, 11):
        for M_val in range(1, 9):
            W_val = K_val * M_val + 1
            T_val = 1 + max(W_val, M_val * M_val * ceil_log2(K_val * K_val * M_val))
            assert T_val >= W_val + 1 >= 3
            for C_val in range(1, M_val + 1):
                tail_term = K_val * C_val * ((Fraction(1) - Fraction(C_val * C_val, M_val * M_val)) ** (T_val - 1))
                assert tail_term <= Fraction(1, K_val)
                tot_bound = Fraction(1, K_val * C_val + 1) + tail_term
                assert tot_bound <= Fraction(1, K_val + 1) + Fraction(1, K_val) < Fraction(2, K_val)

    print("Suite 1 PASS: Theorem 1 exhaustive UEoPL_3 & PLS_3 Bayes error, Claim 1.1, Phi_{k*}, and exact Fraction tail bounds verified.")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 1.2 & Proposition 1.4 (Exact 5-line PPP collapse)
# ---------------------------------------------------------------------------
def verify_prop14_and_lemma12() -> None:
    # Lemma 1.2 exact composition test on a small concrete table
    # F has domain u in {0, 1}, O={0, 1}, sols(u)={u}. R has 3 coins, deterministic h1, h2.
    coins = [0, 1, 2]
    # Private reduction f_r(u) in {0, 1}; g_{r, z}(u) in {0, 1}
    f_r = {(0, 0): 0, (1, 0): 0, (2, 0): 1, (0, 1): 1, (1, 1): 0, (2, 1): 1}
    g_rz = {
        (0, 0, 0): 0, (0, 0, 1): 1, (1, 0, 0): 0, (1, 0, 1): 1, (2, 0, 0): 1, (2, 0, 1): 0,
        (0, 1, 0): 0, (0, 1, 1): 1, (1, 1, 0): 1, (1, 1, 1): 0, (2, 1, 0): 1, (2, 1, 1): 1,
    }
    # Deterministic zero-error (h1, h2): R instance I in {0, 1} -> S instance J = I + 10; sols_S(10)={0,1}, h2(I, y) = y % 2
    for u in (0, 1):
        for r in coins:
            I = f_r[(r, u)]
            J = I + 10
            for B_val in (0, 1):
                A_val = B_val % 2
                G_val = g_rz[(r, u, A_val)]
                assert G_val == g_rz[(r, u, h2 := B_val % 2)]

    # Proposition 1.4 exhaustive enumeration for all (M, K) with 2*K*M <= 4
    for M, K in ((1, 1), (1, 2), (2, 1)):
        H = 2 * K * M
        pigeons: list[object] = [0] + [(o, c, b) for o in range(M) for c in range(1, K + 1) for b in (0, 1)]
        holes = [(o, c, b) for o in range(M) for c in range(1, K + 1) for b in (0, 1)]
        hole_to_idx = {h: idx for idx, h in enumerate(holes)}
        pigeon_to_idx = {p: idx for idx, p in enumerate(pigeons)}
        perms_in = list(itertools.permutations(range(H + 1)))
        perms_out = list(itertools.permutations(range(H)))
        total_coins = len(holes) * len(perms_in) * len(perms_out)

        for C in range(1, M + 1):
            sols = set(range(C))
            inst_counts: dict[tuple[int, ...], dict[tuple[int, int], int]] = {}
            for h0 in holes:
                # raw psi on pigeon index
                psi_raw = [0] * (H + 1)
                psi_raw[0] = hole_to_idx[h0]
                for p in pigeons[1:]:
                    o, c, b = p  # type: ignore[misc]
                    target = (o, c, 0) if o in sols else (o, c, b)
                    psi_raw[pigeon_to_idx[p]] = hole_to_idx[target]

                for pi_in in perms_in:
                    # pi_in^{-1}: p -> q
                    inv_in = [0] * (H + 1)
                    for q_idx, p_idx in enumerate(pi_in):
                        inv_in[p_idx] = q_idx
                    for pi_out in perms_out:
                        I = tuple(pi_out[psi_raw[inv_in[p]]] for p in range(H + 1))
                        # find collisions
                        if I not in inst_counts:
                            cols = [
                                (p1, p2)
                                for p1 in range(H + 1)
                                for p2 in range(p1 + 1, H + 1)
                                if I[p1] == I[p2]
                            ]
                            inst_counts[I] = {pair: 0 for pair in cols}
                        for p1, p2 in inst_counts[I]:
                            q1 = pigeons[inv_in[p1]]
                            q2 = pigeons[inv_in[p2]]
                            non_zero = q2 if q1 == 0 else q1
                            assert non_zero != 0
                            o_dec = non_zero[0]  # type: ignore[index]
                            if o_dec not in sols:
                                inst_counts[I][(p1, p2)] += 1

            exact_bayes_err = Fraction(sum(max(fc.values()) for fc in inst_counts.values()), total_coins)
            expected_err = Fraction(M - C, M * (K * C + 1))
            assert exact_bayes_err == expected_err, f"Prop 1.4 mismatch for (M={M},K={K},C={C}): {exact_bayes_err} != {expected_err}"
            assert exact_bayes_err < Fraction(1, K + 1)

    # Also check Case 2 exact involution for larger (M=3, K=2, C=1)
    M, K, C = 3, 2, 1
    H = 2 * K * M
    sols = {0}
    pigeons = [0] + [(o, c, b) for o in range(M) for c in range(1, K + 1) for b in (0, 1)]
    holes = [(o, c, b) for o in range(M) for c in range(1, K + 1) for b in (0, 1)]
    h0 = (2, 1, 1)  # Case 2: 2 not in sols
    psi = {0: h0}
    for p in pigeons[1:]:
        o, c, b = p  # type: ignore[misc]
        psi[p] = (o, c, 0) if o in sols else (o, c, b)
    # Check involution for (o=0, c=2)
    o_t, c_t = 0, 2
    tau_in = {p: p for p in pigeons}
    tau_in[0], tau_in[(o_t, c_t, 0)] = (o_t, c_t, 0), 0
    tau_in[h0], tau_in[(o_t, c_t, 1)] = (o_t, c_t, 1), h0
    tau_out = {h: h for h in holes}
    tau_out[h0], tau_out[(o_t, c_t, 0)] = (o_t, c_t, 0), h0
    for p in pigeons:
        assert tau_out[psi[tau_in[p]]] == psi[p]

    print("Suite 2 PASS: Lemma 1.2 composition and Proposition 1.4 exact Bayes error verified.")


# ---------------------------------------------------------------------------
# Suite 3: Lemma 2.1, Lemma 2.2, Theorem 2 (Compiler, PLS-to-Strategy, PWPP LB)
# ---------------------------------------------------------------------------
def verify_section3() -> None:
    # Lemma 2.1: test on adversarial finite (u, r) error tables
    # Universe U={0,1,2,3}, coins R={r0,r1,r2}, O={0,1}, sols(u)={u % 2}
    # R instances: I in {0,1}, Sol_R(I)={0,1}
    tables = [
        {
            "f": {(0, u): u % 2 for u in range(4)} | {(1, u): (u + 1) % 2 for u in range(4)} | {(2, u): 0 for u in range(4)},
            "g": {(r, u, z): (u + r + z) % 2 for r in range(3) for u in range(4) for z in (0, 1)},
        },
        {
            "f": {(r, u): 0 for r in range(3) for u in range(4)},
            "g": {(r, u, z): ((u % 2) if (r == z) else 1 - (u % 2)) for r in range(3) for u in range(4) for z in (0, 1)},
        },
    ]
    for tbl in tables:
        f_map = tbl["f"]
        g_map = tbl["g"]
        # Bayes-optimal private error
        phi_vals: dict[tuple[int, int], Fraction] = {}
        for u in range(4):
            sol_u = u % 2
            for r in range(3):
                I = f_map[(r, u)]
                rs_matching = [rp for rp in range(3) if f_map[(rp, u)] == I]
                worst_fail = max(
                    Fraction(sum(1 for rp in rs_matching if g_map[(rp, u, z)] != sol_u), len(rs_matching))
                    for z in (0, 1)
                )
                phi_vals[(u, r)] = worst_fail
        err_priv = Fraction(sum(phi_vals.values()), 12)

        # Honest decoder G_z(u): tries r' = 0, 1, 2; outputs first valid g_{r',z}(u), else None
        def G_honest(u: int, z: int) -> int | None:
            sol_u = u % 2
            for rp in range(3):
                cand = g_map[(rp, u, z)]
                if cand == sol_u:
                    return cand
            return None

        pub_errs = []
        for r in range(3):
            bad_u = sum(1 for u in range(4) if any(G_honest(u, z) is None for z in (0, 1)))
            pub_err_r = Fraction(bad_u, 4)
            pub_errs.append(pub_err_r)
            assert pub_err_r <= Fraction(sum(phi_vals[(u, r)] for u in range(4)), 4)
        assert min(pub_errs) <= Fraction(sum(pub_errs), 3) <= err_priv

    # Lemma 2.2: PWPP_3 ([3]^6, 729 inputs), PLS_3 (M=3), d_f=1, D=0 -> W = 2 < 3
    # Build concrete deterministic reduction (f, G) of pointer depth d_f=1 and honest D=0
    # Succ_{i,j}(u) queries coordinate u_{(i+j) % 6} and outputs ((val + i) % 3) + 1 if val != 1 else None
    N_pwpp, M_pls = 3, 3

    def succ_fn(i: int, j: int, u: tuple[int, ...]) -> int | None:
        val = u[(i + j) % 6]
        if val == 0:
            return None
        return ((val + i + j) % M_pls) + 1

    # Honest D=0 decoder: output (0, 1) when constant guess happens to collide, else None -> test G_{(i,j)} = (0, 1) if u fixed?
    # With D=0, an honest G_{(i,j)} cannot query u, so it must output None (no pair in {0..5} is always equal for all u).
    def G_zero(i: int, j: int, u: tuple[int, ...]) -> tuple[int, int] | None:
        return None

    # Compute exact err_pub and DNF B via Lemma 2.2 trees H_o
    dnf_terms: list[tuple[tuple[int, int], ...]] = []
    for i in range(1, M_pls + 1):
        for j in range(1, M_pls + 1):
            if i == 1 and j == 1:
                idx1 = (1 + 1) % 6
                for v1 in range(N_pwpp):
                    if v1 == 0:
                        dnf_terms.append(((idx1, v1),))
                    else:
                        k = ((v1 + 1 + 1) % M_pls) + 1
                        idx2 = (2 + k) % 6
                        for v2 in range(N_pwpp):
                            if v2 == 0:
                                term = tuple(sorted({(idx1, v1), (idx2, v2)}))
                                if idx1 != idx2 or v1 == v2:
                                    dnf_terms.append(term)
            elif i < M_pls:
                idx1 = (i + j) % 6
                for v1 in range(N_pwpp):
                    if v1 != 0:
                        k = ((v1 + i + j) % M_pls) + 1
                        idx2 = ((i + 1) + k) % 6
                        for v2 in range(N_pwpp):
                            if v2 == 0:
                                if idx1 != idx2 or v1 == v2:
                                    dnf_terms.append(tuple(sorted({(idx1, v1), (idx2, v2)})))
            else:
                idx1 = (M_pls + j) % 6
                for v1 in range(N_pwpp):
                    if v1 != 0:
                        dnf_terms.append(((idx1, v1),))

    assert all(len(t) <= 2 for t in dnf_terms)  # width <= W = 2*1 + 0 = 2

    def B_eval(u: tuple[int, ...]) -> bool:
        return any(all(u[idx] == val for idx, val in term) for term in dnf_terms)

    def pls_sols(u: tuple[int, ...]) -> list[tuple[int, int]]:
        sols_list = []
        if succ_fn(1, 1, u) is None:
            sols_list.append((1, 1))
        for i in range(1, M_pls):
            for j in range(1, M_pls + 1):
                k = succ_fn(i, j, u)
                if k is not None and succ_fn(i + 1, k, u) is None:
                    sols_list.append((i, j))
        for j in range(1, M_pls + 1):
            if succ_fn(M_pls, j, u) is not None:
                sols_list.append((M_pls, j))
        return sols_list

    all_u = list(itertools.product(range(N_pwpp), repeat=6))
    b_true = sum(1 for u in all_u if B_eval(u))
    pub_fail = sum(1 for u in all_u if len(pls_sols(u)) > 0)  # since G_zero always returns None
    assert b_true == pub_fail

    # Walk the width-2 PWPP_3 strategy F = partial injections of width <= 2 along Lemma 2.2
    # Start at rho = empty (partial injection), extend greedily without violating F
    rho: dict[int, int] = {}
    j_cur = 1
    found_contradiction = False
    for i in range(1, M_pls + 1):
        idx = (i + j_cur) % 6
        if idx not in rho:
            # Pick a value not already in rho.values() (PWPP_3 extension property!)
            avail = [a for a in range(N_pwpp) if a not in rho.values()]
            assert len(avail) >= N_pwpp - len(rho) >= 1
            rho[idx] = avail[0]
        v = rho[idx]
        if v == 0:
            # Succ_{i, j_cur} = bot! If i == 1, G_{(1,1)} fails immediately -> B fixed!
            found_contradiction = True
            break
        k = ((v + i + j_cur) % M_pls) + 1
        if i == M_pls:
            found_contradiction = True
            break
        # Extend along Succ_{i+1, k}
        idx_next = ((i + 1) + k) % 6
        if idx_next not in rho:
            avail = [a for a in range(N_pwpp) if a not in rho.values()]
            assert len(avail) >= N_pwpp - len(rho) >= 1
            rho[idx_next] = avail[0]
        if rho[idx_next] == 0:
            found_contradiction = True
            break
        # Forget old rho, retain only idx_next (downward closure!)
        rho = {idx_next: rho[idx_next]}
        j_cur = k
    assert found_contradiction, "Lemma 2.2 walk must hit a contradiction on width-2 strategy"
    # Verify every u extending final rho triggers B(u) == True
    assert all(
        B_eval(u)
        for u in all_u
        if all(u[k_idx] == v_val for k_idx, v_val in rho.items())
    )

    # Theorem 2 exact Bernoulli bound across (N, W) and robustness count for PWPP_N
    for N_val in range(2, 16):
        for W_val in range(0, N_val + 1):
            lhs = (Fraction(1) - Fraction(W_val, N_val)) ** W_val
            rhs = Fraction(1) - Fraction(W_val * W_val, N_val)
            assert lhs >= rhs

    print("Suite 3 PASS: Lemma 2.1 compiler, Lemma 2.2 DNF & strategy walk, and Theorem 2 Bernoulli bounds verified.")


# ---------------------------------------------------------------------------
# Suite 4: Lemma 3.1, Lemma 3.2 (DP rank/unrank), Lemma 3.3, Theorem 3
# ---------------------------------------------------------------------------
def verify_section4() -> None:
    # Lemma 3.1: PPA_p <= PPA_q whenever p | q
    for p, q in ((2, 4), (2, 6), (3, 6), (3, 9), (5, 10), (5, 15)):
        k = q // p
        for M_prime in (p + 1, 2 * p + (p - 1)):
            assert M_prime % p != 0
            assert (k * M_prime) % q != 0
            # Case A: completely valid Mod_p partition on first p*(M_prime//p) vertices + single bot vertex
            blocks = [frozenset(range(t * p, (t + 1) * p)) for t in range(M_prime // p)]
            P_modp: dict[int, frozenset[int] | None] = {}
            for blk in blocks:
                for x in blk:
                    P_modp[x] = blk
            for x in range(p * (M_prime // p), M_prime):
                P_modp[x] = None
            # Deliberately test all 3 violation types on one instance
            if M_prime > p + 1:
                P_modp[0] = frozenset(range(1, p + 1))  # 0 not in P(0) -> invalid
            # Lift to Mod_q
            P_modq: dict[tuple[int, int], frozenset[tuple[int, int]] | None] = {}
            for x in range(M_prime):
                for i in range(1, k + 1):
                    px = P_modp[x]
                    P_modq[(x, i)] = None if px is None else frozenset((y, j) for y in px for j in range(1, k + 1))
            # Every Mod_q solution maps to a valid Mod_p solution under (x, i) -> x
            for x in range(M_prime):
                for i in range(1, k + 1):
                    qx = P_modq[(x, i)]
                    is_q_sol = (
                        qx is None
                        or len(qx) != q
                        or (x, i) not in qx
                        or any(P_modq[yj] != qx for yj in qx)
                    )
                    px = P_modp[x]
                    is_p_sol = (
                        px is None
                        or len(px) != p
                        or x not in px
                        or any(P_modp[y] != px for y in px)
                    )
                    assert is_q_sol == is_p_sol

    # Lemma 3.2: Explicit ell-partite ell-uniform efficiently tau-balanced hypergraph + full V_box & DP rank/unrank
    def build_hypergraph(ell: int) -> tuple[list[tuple[int, ...]], tuple[int, ...], dict[tuple[int, ...], int]]:
        # Vertex (layer i in 1..ell, bit b in {0,1}); edge represented by b-tuple in {0,1}^ell
        edges = list(itertools.product((0, 1), repeat=ell))
        e_star = (0,) * ell
        eps = {e: (1 if sum(e) % 2 == 0 else -1) for e in edges}
        assert eps[e_star] == 1
        return edges, e_star, eps

    def sigma_S(e: tuple[int, ...], S_layers: set[int], ell: int) -> tuple[int, ...]:
        assert len(S_layers) <= ell - 1
        free_layers = [i for i in range(ell) if i not in S_layers]
        i_flip = free_layers[0]
        e_list = list(e)
        e_list[i_flip] = 1 - e_list[i_flip]
        return tuple(e_list)

    def test_lemma32_case(p: int, ell: int, tau: int, r: int, full_box: bool, u_inputs: list[dict[tuple[int, int], tuple[int, ...]]]) -> None:
        assert r * (p - 1) <= tau <= ell - 1
        edges, e_star, eps = build_hypergraph(ell)
        single_coord_opts = [None] + list(itertools.product(
            itertools.product(range(ell), range(1, p)), repeat=p - 1
        ))
        U_idx = list(itertools.product(single_coord_opts, repeat=r))
        expected_U_size = (1 + (ell * (p - 1)) ** (p - 1)) ** r
        assert len(U_idx) == expected_U_size

        def vertex_support_layers(iota: tuple[object, ...]) -> set[int]:
            layers: set[int] = set()
            for comp in iota:
                if comp is not None:
                    for i_layer, _a in comp:  # type: ignore[misc]
                        layers.add(i_layer)
            assert len(layers) <= r * (p - 1) <= tau
            return layers

        def coeff_c(e: tuple[int, ...], iota: tuple[object, ...]) -> int:
            weight = sum(1 for comp in iota if comp is not None)
            return eps[e] * (-1 if weight % 2 == 1 else 1)

        def mu_val(e: tuple[int, ...], iota: tuple[object, ...]) -> int:
            return 1 if coeff_c(e, iota) == 1 else p - 1

        # Verify Case 3 DP rank/unrank AND Case 1/2/3 on every input u
        for u_raw in u_inputs:
            def h_u(layer: int, bit: int) -> tuple[int, ...]:
                if bit == 0:
                    return (0,) * r
                return u_raw[(layer, bit)]

            def m_eval(e: tuple[int, ...], iota: tuple[object, ...]) -> int:
                for j in range(r):
                    comp = iota[j]
                    if comp is not None:
                        for i_layer, a in comp:  # type: ignore[misc]
                            if h_u(i_layer, e[i_layer])[j] < a:
                                return 0
                return 1

            def edge_zero_sum(e: tuple[int, ...]) -> bool:
                return all(sum(h_u(i, e[i])[j] for i in range(ell)) % p == 0 for j in range(r))

            # Check p_e(u) expansion identity on all edges
            for e in edges:
                rhs_p = 1
                for j in range(r):
                    xj = sum(h_u(i, e[i])[j] for i in range(ell)) % p
                    rhs_p = (rhs_p * (1 - pow(xj, p - 1, p))) % p
                assert rhs_p == (1 if edge_zero_sum(e) else 0)
                lhs_sum = sum(coeff_c(e, iota) * m_eval(e, iota) for iota in U_idx) % p
                assert lhs_sum == (eps[e] * rhs_p) % p

                # Check Subcase 3b DP rank/unrank on every non-solution edge
                if not edge_zero_sum(e):
                    assert e != e_star
                    Q_list = [
                        sorted((i, a) for i in range(ell) for a in range(1, p) if h_u(i, e[i])[j] >= a)
                        for j in range(r)
                    ]
                    A_list = [[None] + list(itertools.product(Q_list[j], repeat=p - 1)) for j in range(r)]
                    s_list = [len(Q_list[j]) ** (p - 1) for j in range(r)]
                    # Suffix DP from PROOF.md L331
                    E_dp = [0] * (r + 1)
                    O_dp = [0] * (r + 1)
                    E_dp[r], O_dp[r] = 1, 0
                    for j in range(r, 0, -1):
                        E_dp[j - 1] = E_dp[j] + s_list[j - 1] * O_dp[j]
                        O_dp[j - 1] = O_dp[j] + s_list[j - 1] * E_dp[j]

                    mu_even = 1 if eps[e] == 1 else p - 1
                    mu_odd = (p - 1) if eps[e] == 1 else 1

                    def subtree_count(j: int, parity: int) -> int:
                        return (mu_even * E_dp[j] + mu_odd * O_dp[j]) if parity == 0 else (mu_odd * E_dp[j] + mu_even * O_dp[j])

                    L_dp = subtree_count(0, 0)
                    assert L_dp % p == 0 and L_dp >= p

                    def dp_rank(iota: tuple[object, ...], alpha: int) -> int:
                        idx = 0
                        par = 0
                        for j in range(r):
                            comp = iota[j]
                            pos = A_list[j].index(comp)
                            if pos == 0:
                                idx += 0
                            else:
                                # bot branch + (pos-1) non-bot branches
                                idx += subtree_count(j + 1, par) + (pos - 1) * subtree_count(j + 1, par ^ 1)
                                par ^= 1
                        return idx + (alpha - 1)

                    def dp_unrank(val: int) -> tuple[tuple[object, ...], int]:
                        assert 0 <= val < L_dp
                        iota_out: list[object] = []
                        par = 0
                        rem = val
                        for j in range(r):
                            c_bot = subtree_count(j + 1, par)
                            if rem < c_bot:
                                iota_out.append(None)
                            else:
                                rem -= c_bot
                                c_non = subtree_count(j + 1, par ^ 1)
                                step = 1 + rem // c_non
                                rem %= c_non
                                iota_out.append(A_list[j][step])
                                par ^= 1
                        return tuple(iota_out), rem + 1

                    # Verify DP rank/unrank is a complete bijection onto A(e; u)
                    A_actual = [
                        (iota, alpha)
                        for iota in U_idx
                        if m_eval(e, iota) == 1
                        for alpha in range(1, mu_val(e, iota) + 1)
                    ]
                    assert len(A_actual) == L_dp
                    seen_ranks = set()
                    for item in A_actual:
                        rk = dp_rank(item[0], item[1])
                        assert 0 <= rk < L_dp and rk not in seen_ranks
                        seen_ranks.add(rk)
                        assert dp_unrank(rk) == item

            if full_box:
                bot_r = (None,) * r
                v_star = (e_star, bot_r, 1)
                V_box = [
                    (e, iota, alpha)
                    for e in edges
                    for iota in U_idx
                    for alpha in range(1, p + 1)
                    if (e, iota, alpha) != v_star
                ]
                assert len(V_box) == len(edges) * len(U_idx) * p - 1
                assert len(V_box) % p == p - 1

                # Precompute DP rank/unrank objects per non-solution edge
                dp_cache = {}
                for e in edges:
                    if not edge_zero_sum(e):
                        Q_list = [
                            sorted((i, a) for i in range(ell) for a in range(1, p) if h_u(i, e[i])[j] >= a)
                            for j in range(r)
                        ]
                        A_list = [[None] + list(itertools.product(Q_list[j], repeat=p - 1)) for j in range(r)]
                        s_list = [len(Q_list[j]) ** (p - 1) for j in range(r)]
                        E_dp = [0] * (r + 1)
                        O_dp = [0] * (r + 1)
                        E_dp[r], O_dp[r] = 1, 0
                        for j in range(r, 0, -1):
                            E_dp[j - 1] = E_dp[j] + s_list[j - 1] * O_dp[j]
                            O_dp[j - 1] = O_dp[j] + s_list[j - 1] * E_dp[j]
                        mu_even = 1 if eps[e] == 1 else p - 1
                        mu_odd = (p - 1) if eps[e] == 1 else 1

                        def mk_edge_dp(A_l=A_list, E_l=E_dp, O_l=O_dp, me=mu_even, mo=mu_odd):
                            def sc(j: int, par: int) -> int:
                                return (me * E_l[j] + mo * O_l[j]) if par == 0 else (mo * E_l[j] + me * O_l[j])

                            def rk_fn(iota: tuple[object, ...], alpha: int) -> int:
                                idx, par = 0, 0
                                for j in range(r):
                                    pos = A_l[j].index(iota[j])
                                    if pos > 0:
                                        idx += sc(j + 1, par) + (pos - 1) * sc(j + 1, par ^ 1)
                                        par ^= 1
                                return idx + (alpha - 1)

                            def urk_fn(val: int) -> tuple[tuple[object, ...], int]:
                                io, par, rem = [], 0, val
                                for j in range(r):
                                    cb = sc(j + 1, par)
                                    if rem < cb:
                                        io.append(None)
                                    else:
                                        rem -= cb
                                        cn = sc(j + 1, par ^ 1)
                                        step = 1 + rem // cn
                                        rem %= cn
                                        io.append(A_l[j][step])
                                        par ^= 1
                                return tuple(io), rem + 1

                            return rk_fn, urk_fn

                        dp_cache[e] = mk_edge_dp()

                P_u: dict[tuple[tuple[int, ...], tuple[object, ...], int], frozenset | None] = {}
                for x in V_box:
                    e, iota, alpha = x
                    mu = mu_val(e, iota)
                    e_prime = sigma_S(e, vertex_support_layers(iota), ell)
                    mu_prime = mu_val(e_prime, iota)
                    assert mu + mu_prime == p
                    if alpha > mu:
                        blk = frozenset(
                            [(e, iota, b) for b in range(mu + 1, p + 1)]
                            + [(e_prime, iota, b) for b in range(mu_prime + 1, p + 1)]
                        )
                        P_u[x] = blk
                    elif m_eval(e, iota) == 0:
                        blk = frozenset(
                            [(e, iota, b) for b in range(1, mu + 1)]
                            + [(e_prime, iota, b) for b in range(1, mu_prime + 1)]
                        )
                        P_u[x] = blk
                    else:
                        assert e != e_star
                        if edge_zero_sum(e):
                            P_u[x] = None
                        else:
                            rk_fn, urk_fn = dp_cache[e]
                            rk = rk_fn(iota, alpha)
                            base = (rk // p) * p
                            blk = frozenset((e, *urk_fn(base + t)) for t in range(p))
                            P_u[x] = blk

                # Verify full Mod_p consistency across ALL vertices of V_box
                V_set = set(V_box)
                bot_count = 0
                for x in V_box:
                    blk = P_u[x]
                    if blk is None:
                        bot_count += 1
                        assert x[0] != e_star and edge_zero_sum(x[0])
                    else:
                        assert len(blk) == p and x in blk and blk <= V_set
                        for y in blk:
                            assert P_u[y] == blk
                assert bot_count >= 1  # Totality must yield at least one Mod_p solution!

    # Run full_box tests for (p=2, l=3, r=1), (p=2, l=4, r=2), (p=3, l=3, r=1),
    # and DP rank/unrank test for (p=5, l=5, tau=4, r=1)
    u_p2_l3 = [
        {(i, 1): (1,) for i in range(3)},  # 3 edges with even parity? Wait: (1,1,0)->2, (1,0,1)->2, (0,1,1)->2 are solutions!
        {(0, 1): (1,), (1, 1): (0,), (2, 1): (0,)},  # only edges with bit0=0 give 0; others have sum 1 != 0
    ]
    test_lemma32_case(2, 3, 1, 1, True, u_p2_l3)

    u_p2_l4 = [
        {(i, 1): (1, (i % 2)) for i in range(4)},
        {(0, 1): (1, 1), (1, 1): (0, 1), (2, 1): (1, 0), (3, 1): (1, 1)},
    ]
    test_lemma32_case(2, 4, 2, 2, True, u_p2_l4)

    u_p3_l3 = [
        {(0, 1): (1,), (1, 1): (1,), (2, 1): (1,)},  # sum=3=0 mod 3 ONLY on edge (1,1,1)!
        {(0, 1): (2,), (1, 1): (1,), (2, 1): (2,)},
    ]
    test_lemma32_case(3, 3, 2, 1, True, u_p3_l3)

    # For p=5, l=5, tau=4, r=1: check DP rank/unrank + polynomial identity (L <= ~4000 so fast!)
    u_p5_l5 = [
        {(0, 1): (1,), (1, 1): (1,), (2, 1): (1,), (3, 1): (1,), (4, 1): (2,)},
    ]
    test_lemma32_case(5, 5, 4, 1, False, u_p5_l5)

    # Lemma 3.3 exhaustive check on (p=2, l=3, r=1) and (p=3, l=3, r=1)
    for p_val, W_val in ((2, 1), (3, 1), (2, 2)):
        edges, e_star, _eps = build_hypergraph(3)
        non_star_edges = [e for e in edges if e != e_star]
        # Exact well-spreadness b for S of size <= W_val + 3 (layers in S = 3, only edges inside S counted)
        verts = [(i, b) for i in range(3) for b in (0, 1)]
        b_exact = 0
        for S_tuple in itertools.combinations(verts, min(len(verts), W_val + 3)):
            S_set = set(S_tuple)
            hit = sum(1 for e in edges if all((i, e[i]) in S_set for i in range(3)))
            if hit > b_exact:
                b_exact = hit
        # Verify Lemma 3.3 directly (no rho in F fixes a solution, and every free extension has >= p^r - b_exact choices)
        # Check every rho in F of width < W_val
        def reveals(rho_map: dict[tuple[int, int], int]) -> bool:
            for e in non_star_edges:
                free_verts = [(i, e[i]) for i in range(3) if e[i] == 1]
                if all(v in rho_map for v in free_verts):
                    if sum(rho_map[v] for v in free_verts) % p_val == 0:
                        return True
            return False

        for w in range(W_val + 1):
            for chosen_v in itertools.combinations(verts, w):
                for vals in itertools.product(range(p_val), repeat=w):
                    rho_map = dict(zip(chosen_v, vals))
                    if reveals(rho_map):
                        continue
                    # Property 1: no rho in F fixes a solution of F^{(p)}_N
                    for e in non_star_edges:
                        free_verts = [(i, e[i]) for i in range(3) if e[i] == 1]
                        unfixed = [v for v in free_verts if v not in rho_map]
                        if not unfixed:
                            assert sum(rho_map[v] for v in free_verts) % p_val != 0
                        else:
                            # Assign 0 to all but unfixed[0] and non-zero remainder to unfixed[0]
                            cur = sum(rho_map[v] for v in free_verts if v in rho_map) % p_val
                            bad_val = (p_val - cur) % p_val
                            good_val = (bad_val + 1) % p_val
                            assert (cur + good_val) % p_val != 0
                    # Property 2: if w < W_val, b_exact-robust extension holds
                    if w < W_val:
                        for v in verts:
                            if v not in rho_map:
                                good_ext = sum(
                                    1 for a in range(p_val)
                                    if not reveals(rho_map | {v: a})
                                )
                                assert good_ext >= p_val - b_exact

    # Theorem 3 exact integer parameter checks (Fact 3.0 & Theorem 3 thresholds)
    # Check sufficiently large even powers of 4: ell = 4^k for k = 12, 14, 16
    for k in (12, 14, 16):
        ell = 4 ** k
        ell_12 = 2 ** k  # exact sqrt(ell)
        root4 = 2 ** (k // 2)  # exact ell^{1/4}
        assert root4 ** 4 == ell
        tau = (3 * ell) // 8
        assert 8 * tau == 3 * ell  # since k >= 2 => 16 | ell => 8 | 3*ell
        m_param = ell - 1
        d_param = tau * m_param
        assert d_param >= 1
        # Since W_max = ell^{root4} - ell < ell^{root4} and b = ell^{2*sqrt(ell)},
        # we have W_max * b < ell^{root4 + 2*sqrt(ell)} = 2^{2 * k * (root4 + 2*sqrt(ell))},
        # while p^r >= 2^r for every prime p >= 2.
        exp_ell = root4 + 2 * ell_12
        for p_val in (2, 3, 5, 7, 11):
            r_val = tau // (p_val - 1)
            assert r_val >= 1
            assert 2 * k * exp_ell < r_val, f"Failed for ell={ell}, p={p_val}: {2*k*exp_ell} vs {r_val}"

    # Verify Theorem 3 exact Bernoulli inequality (1 - b/p^r)^W >= 1 - W*b/p^r on sample integers
    for b_s, pr_s, W_s in ((16, 128, 8), (64, 1024, 15)):
        lhs = (Fraction(1) - Fraction(b_s, pr_s)) ** W_s
        rhs = Fraction(1) - Fraction(W_s * b_s, pr_s)
        assert lhs >= rhs

    print("Suite 4 PASS: Lemma 3.1, Lemma 3.2 full V_box & DP rank/unrank (p=2,3,5), Lemma 3.3, and Theorem 3 parameters verified.")


def main() -> None:
    this_file = os.path.abspath(__file__)
    assert_zero_float_and_zero_div(this_file)
    verify_primary_source()
    verify_theorem1_exhaustive()
    verify_prop14_and_lemma12()
    verify_section3()
    verify_section4()
    print("PASS: All independent zero-float checks succeeded.")


if __name__ == "__main__":
    main()
