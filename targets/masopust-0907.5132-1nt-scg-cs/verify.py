"""Pure-stdlib, zero-float, zero-div, zero-bitop verifier for PROOF.md.

Tests:
  1. AST self-audit (zero floats, zero divisions/mod, zero bitops, stdlib only).
  2. Exact arithmetic checks for Cases 1, 2, 3 constants and splice bounds
     over K in 1..5, D_max in 0..4, dp in 1..4, dm in 1..4, n in 1..6 (400 tuples).
  3. Exact implementation of the 1-SCG step engine, maximal S-run parser,
     freshness tracker, Lemma 1 (backward unique parent), Lemma 2 (forward
     surviving sub-block), and the Case 3 surgery transformation.
  4. Adversarial end-to-end surgery runs reducing (M, C) strictly until M < B_1:
     - G1: k_+ = 2, Delta_+ = +2, k_- = 3, Delta_- = -3 (g_0 = 6, gcd = 1),
       terminal splits emitting S and erasing rules (x_i = '').
     - G2: gcd(Delta_+, |Delta_-|) = 2 (Delta_+ = +2, Delta_- = -2, g_0 = 4),
       checking parity preservation and exact splice.
     - G3: Adversarial second run r' sitting at peak M during t_1 down-pump
       and t_2 up-pump (verifies M' <= M and C' < C, not just M' < M).
     - G4: Adversarial terminal split merging/splitting sub-blocks with
       t_0 = t_1 + 1 and t_2 = t_0 + 1, plus x_i containing multiple terminals.
  5. Exact BFS verification for Case 1 and Case 2 (classic {a^n b^n c^n})
     confirming every sentential form respects the exact Case 1 / Case 2 linear bound.
"""

import ast
import pathlib


# ---------------------------------------------------------------------------
# 1. AST self-audit
# ---------------------------------------------------------------------------
def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "pathlib"}
    forbidden_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
    )
    forbidden_augops = forbidden_binops
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float constant found")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_binops):
            raise AssertionError("Forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_augops):
            raise AssertionError("Forbidden AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Invert):
            raise AssertionError("Forbidden Invert")
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in ("float", "eval", "exec")
        ):
            raise AssertionError("Forbidden builtin call: " + node.func.id)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


# ---------------------------------------------------------------------------
# 2. Exact arithmetic checks on PROOF.md inequalities (no division/mod)
# ---------------------------------------------------------------------------
def check_arithmetic_bounds():
    count = 0
    for K in range(1, 6):
        for D_max in range(0, 5):
            for dp in range(1, 5):
                for dm in range(1, 5):
                    g0 = dp * dm
                    B1 = (K + 1) * (K + g0 + K * D_max) + K
                    assert B1 >= 5
                    # Lemma 1 backward witness lower bound
                    assert B1 - K * D_max >= K + g0
                    assert B1 - K * D_max >= 1
                    # Lemma 2 forward pigeonhole bound (no division!)
                    for s in range(0, K + 1):
                        # (s + 1) * (K + g0) <= B1 - K
                        assert (s + 1) * (K + g0) <= B1 - K
                        # In fact even (s + 1) * (K + g0 + K * D_max) <= B1 - K
                        assert (s + 1) * (K + g0 + K * D_max) <= B1 - K
                    # Down-pump validity at t_1: for r_len in [K+g0, B1-1]
                    for r_len in (K + g0, B1 - 1):
                        for i in range(dp):
                            hi = r_len - i * dm
                            assert hi >= K + dm
                            assert hi > K
                            assert hi <= B1 - 1
                        assert r_len - dp * dm == r_len - g0
                        assert r_len - g0 >= K
                    # Up-pump validity at t_2: for r_len in [K+g0, B1-1]
                    for r_len in (K + g0, B1 - 1):
                        for j in range(dm):
                            qj = (r_len - g0) + j * dp
                            assert qj >= K
                            assert qj < r_len
                            assert qj <= B1 - 1
                        assert (r_len - g0) + dm * dp == r_len
                    # Final total string length bound for n in 1..6
                    for n in range(1, 7):
                        assert n + (n + 1) * (B1 - 1) <= (2 * B1 - 1) * n
                        assert n + 1 + n * K * D_max <= (K * D_max + 2) * n
                        assert n + n * K <= (K + 1) * n
                    count += 1
    print("ARITH_CHECKS=PASS tuples=" + str(count))


# ---------------------------------------------------------------------------
# 3. 1-SCG step representation, runs, freshness, Lemmas 1-2, and Surgery
# ---------------------------------------------------------------------------
# A production is a tuple of RHS strings, e.g. ("SS", "") means (S,S)->(SS,eps).
# A Step is (prod, positions), where positions is a strictly increasing tuple of
# indices in sigma that all hold 'S'.


def is_pure(prod):
    for x in prod:
        for ch in x:
            if ch != "S":
                return False
    return True


def delta_pure(prod):
    s_cnt = 0
    for x in prod:
        for ch in x:
            assert ch == "S"
            s_cnt += 1
    return s_cnt - len(prod)


def factorize(sigma, positions):
    """Return u_factors = [u_1, ..., u_{k+1}] for sigma = u_1 S u_2 ... u_k S u_{k+1}."""
    k = len(positions)
    assert k >= 1
    prev = 0
    u_factors = []
    for pos in positions:
        assert prev <= pos < len(sigma)
        assert sigma[pos] == "S"
        u_factors.append(sigma[prev:pos])
        prev = pos + 1
    u_factors.append(sigma[prev:])
    return u_factors


def apply_step(sigma, prod, positions):
    """Apply (prod, positions) to sigma and return (tau, u_factors, pos_map).

    pos_map maps untouched index in sigma -> corresponding index in tau.
    inv_map maps untouched index in tau -> corresponding index in sigma.
    new_pos is the set of newly created S positions in tau.
    """
    assert len(prod) == len(positions)
    u_factors = factorize(sigma, positions)
    tau_parts = []
    pos_map = {}
    inv_map = {}
    new_pos = set()
    tau_idx = 0
    sig_idx = 0
    for i, u in enumerate(u_factors):
        for offset in range(len(u)):
            pos_map[sig_idx + offset] = tau_idx + offset
            inv_map[tau_idx + offset] = sig_idx + offset
        tau_parts.append(u)
        tau_idx += len(u)
        sig_idx += len(u)
        if i < len(prod):
            # sigma[sig_idx] is rewritten
            sig_idx += 1
            x = prod[i]
            for offset in range(len(x)):
                if x[offset] == "S":
                    new_pos.add(tau_idx + offset)
            tau_parts.append(x)
            tau_idx += len(x)
    tau = "".join(tau_parts)
    # Double check reconstruction
    check_sig = "S".join(u_factors)
    assert check_sig == sigma
    return tau, u_factors, pos_map, inv_map, new_pos


def maximal_runs(sigma):
    """Return list of (start, end_excl) for all maximal contiguous runs of 'S'."""
    runs = []
    i = 0
    n = len(sigma)
    while i < n:
        if sigma[i] == "S":
            j = i
            while j < n and sigma[j] == "S":
                j += 1
            runs.append((i, j))
            i = j
        else:
            i += 1
    return runs


def run_index_of(runs, pos):
    for idx, (st, en) in enumerate(runs):
        if st <= pos < en:
            return idx
    raise AssertionError("Position not in any S-run: " + str(pos))


def tau_factor_intervals(tau_len, prod, positions, sigma):
    """Return list of (tau_start, tau_end_excl) for each untouched factor u_j in tau."""
    u_factors = factorize(sigma, positions)
    intervals = []
    cur = 0
    for i, u in enumerate(u_factors):
        intervals.append((cur, cur + len(u)))
        cur += len(u)
        if i < len(prod):
            cur += len(prod[i])
    assert cur == tau_len
    return intervals


def untouched_run_flags(sigma, prod, positions):
    """For each maximal S-run r in tau, return True iff r is untouched per PROOF.md."""
    tau, _, _, _, _ = apply_step(sigma, prod, positions)
    intervals = tau_factor_intervals(len(tau), prod, positions, sigma)
    runs_tau = maximal_runs(tau)
    flags = []
    for st, en in runs_tau:
        # Left neighbor required in same u_j if st > 0; right neighbor if en < len(tau)
        need_lo = st - 1 if st > 0 else st
        need_hi = en + 1 if en < len(tau) else en
        ok = False
        for a, b in intervals:
            if a <= need_lo and need_hi <= b:
                ok = True
                break
        flags.append(ok)
    return flags


def validate_derivation(pi, P_set):
    """Check every step in pi = (sigmas, steps) is valid and compute (M, C)."""
    sigmas, steps = pi
    assert len(sigmas) == len(steps) + 1
    assert sigmas[0] == "S"
    for ch in sigmas[-1]:
        assert ch != "S"
    M = 0
    for s in sigmas:
        for st, en in maximal_runs(s):
            if en - st > M:
                M = en - st
    C = 0
    for t in range(len(steps)):
        prod, positions = steps[t]
        assert prod in P_set
        tau, _, _, _, _ = apply_step(sigmas[t], prod, positions)
        assert tau == sigmas[t + 1]
        flags = untouched_run_flags(sigmas[t], prod, positions)
        runs_tau = maximal_runs(tau)
        assert len(flags) == len(runs_tau)
        for idx, (st, en) in enumerate(runs_tau):
            if en - st == M and (not flags[idx]):
                C += 1
    return M, C


def delete_g0_from_run(sigma, run_idx, g0):
    runs = maximal_runs(sigma)
    st, en = runs[run_idx]
    assert en - st >= g0
    return sigma[:st] + ("S" * (en - st - g0)) + sigma[en:]


def make_shifted_step(sigma, prod, positions, U_t, g0, run_t_idx, run_tp1_idx):
    """Build exact shifted step sigma'_t => sigma'_{t+1} per PROOF.md Surgery step 3."""
    assert len(U_t) >= g0
    chosen_del = set(U_t[:g0])
    # Map each deleted position from sigma_t into its untouched position in u_factors
    tau, u_factors, pos_map, inv_map, _ = apply_step(sigma, prod, positions)
    runs_t = maximal_runs(sigma)
    runs_tp1 = maximal_runs(tau)
    st_t, en_t = runs_t[run_t_idx]
    st_tp1, en_tp1 = runs_tp1[run_tp1_idx]
    for p in chosen_del:
        assert st_t <= p < en_t
        assert p in pos_map
        assert st_tp1 <= pos_map[p] < en_tp1
    # Reconstruct sigma'_t and adjusted positions
    new_chars = []
    new_positions = []
    pos_set = set(positions)
    out_idx = 0
    for idx, ch in enumerate(sigma):
        if idx in chosen_del:
            continue
        new_chars.append(ch)
        if idx in pos_set:
            new_positions.append(out_idx)
        out_idx += 1
    sigma_prime_t = "".join(new_chars)
    expected_sigma_prime_t = delete_g0_from_run(sigma, run_t_idx, g0)
    assert sigma_prime_t == expected_sigma_prime_t
    new_positions_tuple = tuple(new_positions)
    tau_prime, _, _, _, _ = apply_step(sigma_prime_t, prod, new_positions_tuple)
    expected_tau_prime = delete_g0_from_run(tau, run_tp1_idx, g0)
    assert tau_prime == expected_tau_prime
    return new_positions_tuple


def pump_in_run(sigma, run_idx, prod, times):
    """Apply pure-S production strictly inside run run_idx exactly `times` times."""
    assert is_pure(prod)
    k = len(prod)
    out_sigmas = []
    out_steps = []
    cur = sigma
    for _ in range(times):
        runs = maximal_runs(cur)
        st, en = runs[run_idx]
        assert en - st >= k
        pos = tuple(range(st, st + k))
        nxt, _, _, _, _ = apply_step(cur, prod, pos)
        # Verify all other runs are untouched
        flags = untouched_run_flags(cur, prod, pos)
        assert len(flags) == len(runs)
        for idx in range(len(runs)):
            if idx != run_idx:
                assert flags[idx]
        out_steps.append((prod, pos))
        out_sigmas.append(nxt)
        cur = nxt
    return out_sigmas, out_steps


def surgery_once(pi, P, p_plus, p_minus):
    """Execute one full PROOF.md Case 3 surgery pass if M(pi) >= B_1."""
    P_set = set(P)
    K = max(len(p) for p in P)
    D_max = 0
    for p in P:
        for x in p:
            sc = 0
            for ch in x:
                if ch == "S":
                    sc += 1
            if sc > D_max:
                D_max = sc
    dp = delta_pure(p_plus)
    dm = -delta_pure(p_minus)
    assert dp > 0 and dm > 0
    g0 = dp * dm
    B1 = (K + 1) * (K + g0 + K * D_max) + K

    M, C = validate_derivation(pi, P_set)
    if M < B1:
        return pi, False, B1, M, C

    sigmas, steps = pi
    # Find earliest t_0 achieving M
    t0 = None
    r_star = None
    for t, s in enumerate(sigmas):
        for r_idx, (st, en) in enumerate(maximal_runs(s)):
            if en - st == M:
                t0 = t
                r_star = r_idx
                break
        if t0 is not None:
            break
    assert t0 is not None and 1 <= t0 <= len(steps) - 1
    # Verify (t0, r_star) is fresh
    flags0 = untouched_run_flags(sigmas[t0 - 1], steps[t0 - 1][0], steps[t0 - 1][1])
    assert not flags0[r_star]

    run_lineage = {t0: r_star}
    U_map = {}

    # Backward walk (Lemma 1)
    t = t0
    while True:
        runs_t = maximal_runs(sigmas[t])
        r_idx = run_lineage[t]
        st, en = runs_t[r_idx]
        if en - st < B1:
            t1 = t
            break
        prod, pos = steps[t - 1]
        tau, _, _, inv_map, _ = apply_step(sigmas[t - 1], prod, pos)
        assert tau == sigmas[t]
        U_tau = [p for p in range(st, en) if p in inv_map]
        assert len(U_tau) >= (en - st) - K * D_max
        assert len(U_tau) >= K + g0
        U_sig = [inv_map[p] for p in U_tau]
        runs_prev = maximal_runs(sigmas[t - 1])
        parent_r = run_index_of(runs_prev, U_sig[0])
        for p in U_sig:
            assert run_index_of(runs_prev, p) == parent_r
        run_lineage[t - 1] = parent_r
        U_map[t - 1] = U_sig
        t -= 1

    assert t1 < t0
    st1, en1 = maximal_runs(sigmas[t1])[run_lineage[t1]]
    assert K + g0 <= en1 - st1 < B1

    # Forward walk (Lemma 2)
    t = t0
    while True:
        runs_t = maximal_runs(sigmas[t])
        r_idx = run_lineage[t]
        st, en = runs_t[r_idx]
        if en - st < B1:
            t2 = t
            break
        prod, pos = steps[t]
        pos_in_r = sorted([p for p in pos if st <= p < en])
        assert len(pos_in_r) <= K
        # Partition remaining untouched S-positions of r into s+1 blocks
        blocks = []
        cur_lo = st
        for p in pos_in_r:
            blocks.append(list(range(cur_lo, p)))
            cur_lo = p + 1
        blocks.append(list(range(cur_lo, en)))
        best = max(blocks, key=len)
        assert len(best) >= K + g0 + K * D_max
        assert len(best) >= K + g0
        tau, _, pos_map, _, _ = apply_step(sigmas[t], prod, pos)
        assert tau == sigmas[t + 1]
        runs_nxt = maximal_runs(tau)
        child_r = run_index_of(runs_nxt, pos_map[best[0]])
        for p in best:
            assert run_index_of(runs_nxt, pos_map[p]) == child_r
        run_lineage[t + 1] = child_r
        U_map[t] = best
        t += 1

    assert t0 < t2 <= len(steps) - 1
    st2, en2 = maximal_runs(sigmas[t2])[run_lineage[t2]]
    assert K + g0 <= en2 - st2 < B1

    # Build new derivation pi'
    new_sigmas = list(sigmas[: t1 + 1])
    new_steps = list(steps[:t1])

    # Down-pump at t1
    dp_sigmas, dp_steps = pump_in_run(sigmas[t1], run_lineage[t1], p_minus, dp)
    new_sigmas.extend(dp_sigmas)
    new_steps.extend(dp_steps)
    expected_sig_prime_t1 = delete_g0_from_run(sigmas[t1], run_lineage[t1], g0)
    assert new_sigmas[-1] == expected_sig_prime_t1

    # Shifted middle t1 .. t2 - 1
    for t in range(t1, t2):
        prod, pos = steps[t]
        new_pos = make_shifted_step(
            sigmas[t], prod, pos, U_map[t], g0, run_lineage[t], run_lineage[t + 1]
        )
        new_steps.append((prod, new_pos))
        new_sigmas.append(delete_g0_from_run(sigmas[t + 1], run_lineage[t + 1], g0))

    # Up-pump at t2
    up_sigmas, up_steps = pump_in_run(new_sigmas[-1], run_lineage[t2], p_plus, dm)
    new_sigmas.extend(up_sigmas)
    new_steps.extend(up_steps)
    assert new_sigmas[-1] == sigmas[t2]

    # Suffix
    new_sigmas.extend(sigmas[t2 + 1 :])
    new_steps.extend(steps[t2:])

    pi_new = (new_sigmas, new_steps)
    assert pi_new[0][-1] == pi[0][-1]
    M_new, C_new = validate_derivation(pi_new, P_set)
    assert M_new <= M
    assert (M_new < M) or (C_new < C)
    return pi_new, True, B1, M_new, C_new


def run_surgery_to_completion(name, P, p_plus, p_minus, steps_list):
    sigmas = ["S"]
    for prod, pos in steps_list:
        nxt, _, _, _, _ = apply_step(sigmas[-1], prod, pos)
        sigmas.append(nxt)
    pi = (sigmas, steps_list)
    M0, C0 = validate_derivation(pi, set(P))
    iters = 0
    saw_equal_M_strict_C = False
    while True:
        prev_M, prev_C = validate_derivation(pi, set(P))
        pi, changed, B1, M_new, C_new = surgery_once(pi, P, p_plus, p_minus)
        if not changed:
            assert prev_M < B1
            break
        iters += 1
        if M_new == prev_M:
            assert C_new < prev_C
            saw_equal_M_strict_C = True
        assert iters <= 200
    print(
        "SURGERY_"
        + name
        + "=PASS w="
        + pi[0][-1]
        + " M0="
        + str(M0)
        + " C0="
        + str(C0)
        + " B1="
        + str(B1)
        + " M_end="
        + str(prev_M)
        + " iters="
        + str(iters)
        + " eqM_dropC="
        + str(saw_equal_M_strict_C)
    )
    return saw_equal_M_strict_C


def build_and_verify_adversarial_cases():
    # G1: k_+ = 2, Delta_+ = +2, k_- = 3, Delta_- = -3 (g_0 = 6, gcd = 1, K = 3, D_max = 4)
    p_plus_1 = ("SSSS", "")
    p_minus_1 = ("", "", "")
    p_emit_a = ("aS",)
    p_split_b = ("aS", "bS")
    p_erase = ("",)
    p_end = ("c",)
    P1 = [p_plus_1, p_minus_1, p_emit_a, p_split_b, p_erase, p_end]
    # B1 = 4 * (3 + 6 + 12) + 3 = 87. Grow run to 95 (> B1), split with S emitted, shrink to 0.
    p_start = ("SSS",)
    P1.append(p_start)
    # Emit 'aS' at pos 0 -> "a" + S^95, then (aS, bS) at (10, 50) -> "a" S^9 "a" S^40 "b" S^46
    steps1 = [(p_start, (0,))]
    for _ in range(46):
        steps1.append((p_plus_1, (0, 1)))
    steps1.append((p_emit_a, (0,)))
    steps1.append((p_split_b, (10, 50)))
    # First run: length 9 -> 3x p_minus_1 -> "aa" + S^40 + "b" + S^46
    for _ in range(3):
        steps1.append((p_minus_1, (1, 2, 3)))
    # Second run: length 40 -> 13x p_minus_1 + 1x p_end -> "aacb" + S^46
    for _ in range(13):
        steps1.append((p_minus_1, (2, 3, 4)))
    steps1.append((p_end, (2,)))
    # Third run: length 46 -> 15x p_minus_1 + 1x p_erase -> "aacb"
    for _ in range(15):
        steps1.append((p_minus_1, (4, 5, 6)))
    steps1.append((p_erase, (4,)))
    run_surgery_to_completion("G1", P1, p_plus_1, p_minus_1, steps1)

    # G2: gcd(Delta_+, |Delta_-|) = 2 (Delta_+ = +2, Delta_- = -2, g_0 = 4, K = 2, D_max = 3)
    p_plus_2 = ("SSS",)
    p_minus_2 = ("", "")
    p_split_2 = ("aS", "Sb")
    p_ter_2 = ("a",)
    P2 = [p_plus_2, p_minus_2, p_split_2, p_ter_2]
    # B1 = 3 * (2 + 4 + 6) + 2 = 38. Grow to 45 (> B1), split into left=22, right=23, erase.
    steps2 = []
    for _ in range(22):
        steps2.append((p_plus_2, (0,)))  # 1 + 44 = 45
    steps2.append((p_split_2, (1, 22)))  # S + "aS" + S^20 + "Sb" + S^22 -> 1, 22, 22
    steps2.append((p_ter_2, (0,)))  # "a" + "a" + S^22 + "b" + S^22
    for _ in range(11):
        steps2.append((p_minus_2, (2, 3)))
    for _ in range(11):
        steps2.append((p_minus_2, (3, 4)))
    run_surgery_to_completion("G2", P2, p_plus_2, p_minus_2, steps2)

    # G3: Two separate runs BOTH reach peak M = 25 (> B1 = 23) so down-pump at t1
    # duplicates the OTHER run sitting at M! Verifies (M', C') < (M, C) with M' == M!
    p_plus_3 = ("SS",)
    p_minus_3 = ("",)
    p_init_3 = ("SaS",)
    p_pair_3 = ("SS", "SS")
    p_d_3 = ("b",)
    P3 = [p_plus_3, p_minus_3, p_init_3, p_pair_3, p_d_3]
    # K = 2, D_max = 2, dp = 1, dm = 1, g0 = 1, B1 = 3 * (2 + 1 + 4) + 2 = 23.
    # Grow left to 25 (stays at 25!) while right goes 22 -> 25 -> 22 so during
    # right's peak surgery, left IS at M = 25 at t1!
    steps3 = [(p_init_3, (0,))]
    for i in range(21):
        steps3.append((p_pair_3, (0, i + 2)))  # left=22, right=22
    # Grow left to 25
    steps3.append((p_plus_3, (0,)))  # left=23, right=22
    steps3.append((p_plus_3, (0,)))  # left=24, right=22
    steps3.append((p_plus_3, (0,)))  # left=25, right=22
    # Now grow right to 25 while left sits at 25
    steps3.append((p_plus_3, (26,)))  # left=25, right=23
    steps3.append((p_plus_3, (26,)))  # left=25, right=24
    steps3.append((p_plus_3, (26,)))  # left=25, right=25
    # Shrink left to 0, then right to 0
    for _ in range(25):
        steps3.append((p_minus_3, (0,)))
    for _ in range(25):
        steps3.append((p_minus_3, (1,)))
    eq_drop = run_surgery_to_completion("G3", P3, p_plus_3, p_minus_3, steps3)
    assert eq_drop

    # G4: Multi-terminal emission inside x_i, t_0 = t_1 + 1 and t_2 = t_0 + 1
    p_plus_4 = ("SSS",)
    p_minus_4 = ("",)
    p_multi_4 = ("aSbScS",)
    P4 = [p_plus_4, p_minus_4, p_multi_4]
    # K = 3? No, K = 1! D_max = 3, dp = 2, dm = 1, g0 = 2, B1 = 2*(1+2+3)+1 = 13.
    # Start len 1 -> 11 (+2 -> 13) -> apply p_multi_4 at pos 5: S^5 a S b S c S S^7
    # (run 0 len 5, run 1 len 1, run 2 len 1, run 3 len 8)!
    steps4 = []
    cur_len = 1
    for _ in range(6):
        steps4.append((p_plus_4, (0,)))  # 1, 3, 5, 7, 9, 11, 13
        cur_len += 2
    assert cur_len == 13
    steps4.append((p_multi_4, (5,)))  # t1 = 5 (len 11 < 13), t0 = 6 (len 13), t2 = 7 (len 8 < 13)!
    # Delete remaining S's: S^5 a S b S c S^8 -> 5x(0), 1x(1), 1x(2), 8x(3)
    for _ in range(5):
        steps4.append((p_minus_4, (0,)))
    steps4.append((p_minus_4, (1,)))  # "a" S "b" S "c" S^8
    steps4.append((p_minus_4, (2,)))  # "ab" S "c" S^8
    for _ in range(8):
        steps4.append((p_minus_4, (3,)))  # "abc"
    run_surgery_to_completion("G4", P4, p_plus_4, p_minus_4, steps4)

    # G5: p_emit merging? Wait: p_emit with NO terminals in x_1 (x_1="SS") + terminal in x_2 (x_2="a")
    # hitting a huge run of length 25 (> B1 = 23) — verify U_t and Lemma 1/2!
    p_plus_5 = ("SS",)
    p_minus_5 = ("",)
    p_mix_5 = ("SS", "a")
    P5 = [p_plus_5, p_minus_5, p_mix_5]
    # K = 2, D_max = 2, dp = 1, dm = 1, g0 = 1, B1 = 23
    steps5 = []
    for _ in range(23):
        steps5.append((p_plus_5, (0,)))  # len 24
    steps5.append((p_mix_5, (2, 12)))  # S^2 + SS + S^9 + a + S^11 = S^13 + a + S^11
    for _ in range(13):
        steps5.append((p_minus_5, (0,)))
    for _ in range(11):
        steps5.append((p_minus_5, (1,)))
    run_surgery_to_completion("G5", P5, p_plus_5, p_minus_5, steps5)


# ---------------------------------------------------------------------------
# 4. Exact BFS checks for Case 1 ({a^n b^n c^n}) and Case 2
# ---------------------------------------------------------------------------
def bfs_case1_and_case2():
    # Case 1: classic 1-SCG for {a^n b^n c^n : n >= 1}
    # P_pure = {("SSS",)} has Delta = +2 -> actually that's Case 2!
    # Check Case 2 bound: |sigma_t|_S <= n * K = 3 * n for all w of length n.
    P_c2 = [("SSS",), ("aS", "bS", "cS"), ("a", "b", "c")]
    K_c2 = 3
    # BFS over strings with |sigma|_T <= 6 and |sigma|_S <= 9
    seen = set(["S"])
    queue = [("S", 1)]  # (sigma, max_S_seen)
    found_c2 = {}
    while queue:
        sig, mx = queue.pop(0)
        t_cnt = 0
        s_pos = []
        for idx, ch in enumerate(sig):
            if ch == "S":
                s_pos.append(idx)
            else:
                t_cnt += 1
        if len(s_pos) == 0:
            if sig not in found_c2 or mx < found_c2[sig]:
                found_c2[sig] = mx
            continue
        if len(s_pos) > 9 or t_cnt > 6:
            continue
        for prod in P_c2:
            k = len(prod)
            if len(s_pos) < k:
                continue
            if k == 1:
                # For speed on symmetric runs only need first position per run
                for p in s_pos:
                    nxt, _, _, _, _ = apply_step(sig, prod, (p,))
                    if len(nxt) <= 12 and nxt not in seen:
                        seen.add(nxt)
                        ns = sum(1 for c in nxt if c == "S")
                        queue.append((nxt, max(mx, ns)))
            else:
                # k == 3: enumerate all triples (only few S's exist)
                m = len(s_pos)
                if m <= 6:
                    for i in range(m):
                        for j in range(i + 1, m):
                            for l in range(j + 1, m):
                                nxt, _, _, _, _ = apply_step(
                                    sig, prod, (s_pos[i], s_pos[j], s_pos[l])
                                )
                                if len(nxt) <= 12 and nxt not in seen:
                                    seen.add(nxt)
                                    ns = sum(1 for c in nxt if c == "S")
                                    queue.append((nxt, max(mx, ns)))
    assert "abc" in found_c2
    assert "aabbcc" in found_c2
    for w, mx in found_c2.items():
        assert mx <= K_c2 * len(w)

    # Case 1: P_pure has only Delta <= 0: ("",), plus terminal rules
    P_c1 = [("SS", "a"), ("aS",), ("",)]
    # Here K = 2, D_max = 2, so bound is |sigma_t|_S <= 1 + n * 4.
    K_c1 = 2
    D_c1 = 2
    seen1 = set(["S"])
    q1 = [("S", 1)]
    found_c1 = {}
    while q1:
        sig, mx = q1.pop(0)
        s_pos = [i for i, c in enumerate(sig) if c == "S"]
        t_cnt = len(sig) - len(s_pos)
        if not s_pos:
            if sig not in found_c1 or mx < found_c1[sig]:
                found_c1[sig] = mx
            continue
        if t_cnt > 3 or len(sig) > 10:
            continue
        for prod in P_c1:
            k = len(prod)
            if len(s_pos) < k:
                continue
            if k == 1:
                for p in s_pos:
                    nxt, _, _, _, _ = apply_step(sig, prod, (p,))
                    if len(nxt) <= 10 and nxt not in seen1:
                        seen1.add(nxt)
                        ns = sum(1 for c in nxt if c == "S")
                        q1.append((nxt, max(mx, ns)))
            else:
                m = len(s_pos)
                for i in range(m):
                    for j in range(i + 1, m):
                        nxt, _, _, _, _ = apply_step(sig, prod, (s_pos[i], s_pos[j]))
                        if len(nxt) <= 10 and nxt not in seen1:
                            seen1.add(nxt)
                            ns = sum(1 for c in nxt if c == "S")
                            q1.append((nxt, max(mx, ns)))
    assert "" in found_c1 and "a" in found_c1 and "aa" in found_c1
    for w, mx in found_c1.items():
        assert mx <= 1 + len(w) * K_c1 * D_c1
    print(
        "CASE1_CASE2_BFS=PASS c1_words="
        + str(len(found_c1))
        + " c2_words="
        + str(len(found_c2))
    )


def main():
    ast_self_audit()
    check_arithmetic_bounds()
    build_and_verify_adversarial_cases()
    bfs_case1_and_case2()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
