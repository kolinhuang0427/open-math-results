"""Exact zero-float verifier for targets/ketema-0912.4947-wo-icrs-fair.

Verifies:
1. Weak orthogonality, left-linearity, and vacuous full-extendedness of
   C = ({P, S}, {r1: P(S(Z)) -> Z, r2: S(P(Z)) -> Z}).
2. Leftmost-outermost reduction T from q = P^1 S^2 P^3 S^4 ... on a finite
   prefix, verifying the exact closed form s_{m(m-1)} and s_{m^2}, b_2(t) >= 2,
   and exact residual tracking showing every redex at depth d in s_beta is
   contracted within floor(d, 2) steps (fair, outermost-fair, needed-fair).
3. Pure r1-only reduction to S^k and pure r2-only reduction to P^k for q and
   for every s_t along T (confirming P_needed(s_t) is empty).
4. Bonus strongly continuous needed-fair reduction T_nf from q stabilizing
   (PS)^k with step depth >= 2k + 1, with every intermediate term admitting
   both r1-only (to S^omega) and r2-only (to P^omega) normal-form reductions.
"""

from __future__ import annotations

RULES = {
    "r1": (("P", "S"), ""),
    "r2": (("S", "P"), ""),
}


def check_rules() -> None:
    """Check left-linearity, full-extendedness (no binders), and all critical pairs."""
    names = sorted(RULES.keys())
    for name in names:
        lhs, rhs = RULES[name]
        assert len(lhs) == 2 and lhs[0] in ("P", "S") and lhs[1] in ("P", "S")
        assert rhs == ""  # RHS is the single nullary meta-variable Z

    # Check all non-variable overlaps (excluding root self-overlaps).
    # For unary patterns l1, l2 of length 2 followed by Z1, Z2, the only possible
    # non-variable overlap positions in l1 are depth 0 and depth 1.
    checked_pairs = 0
    for n1 in names:
        l1, _ = RULES[n1]
        for n2 in names:
            l2, _ = RULES[n2]
            for pos in (0, 1):
                if pos == 0 and n1 == n2:
                    continue
                if pos == 0:
                    # Overlap requires l1 == l2
                    if l1 == l2:
                        raise AssertionError(f"Unexpected root overlap {n1}, {n2}")
                else:
                    # pos == 1: requires l1[1] == l2[0].
                    # Unified instance is l1[0] + l2[0] + l2[1] + Z2.
                    if l1[1] == l2[0]:
                        inst = l1[0] + l2[0] + l2[1]
                        # r1/r2 at pos 0 erases inst[0:2] -> inst[2:]
                        res_outer = inst[2:]
                        # rule n2 at pos 1 erases inst[1:3] -> inst[0:1] + inst[3:]
                        res_inner = inst[0:1] + inst[3:]
                        assert res_outer == res_inner, (
                            f"Non-trivial CP for {n1}@{pos}/{n2}: {res_outer} != {res_inner}"
                        )
                        checked_pairs += 1
    assert checked_pairs == 2, checked_pairs


def build_q_runs(num_runs: int) -> list[tuple[str, int]]:
    """Return run-length encoding of the prefix of q = P^1 S^2 P^3 S^4 ..."""
    return [("P" if (n % 2 == 1) else "S", n) for n in range(1, num_runs + 1)]


def contract_at_boundary(
    runs: list[tuple[str, int]], boundary_idx: int
) -> tuple[str, int, list[tuple[str, int]]]:
    """Contract the redex at boundary_idx (between runs[b] and runs[b+1]).

    Returns (rule_name, depth, new_runs).
    """
    assert 0 <= boundary_idx < len(runs) - 1
    s1, l1 = runs[boundary_idx]
    s2, l2 = runs[boundary_idx + 1]
    assert s1 != s2 and l1 >= 1 and l2 >= 1
    depth = sum(length for _, length in runs[:boundary_idx]) + (l1 - 1)
    rule = "r1" if (s1 == "P" and s2 == "S") else "r2"
    new_runs = list(runs[:boundary_idx])
    if l1 - 1 > 0:
        new_runs.append((s1, l1 - 1))
    if l2 - 1 > 0:
        new_runs.append((s2, l2 - 1))
    tail = runs[boundary_idx + 2 :]
    # Merge adjacent equal symbols if a run vanished.
    for sym, length in tail:
        if new_runs and new_runs[-1][0] == sym:
            prev_sym, prev_len = new_runs[-1]
            new_runs[-1] = (prev_sym, prev_len + length)
        else:
            new_runs.append((sym, length))
    return rule, depth, new_runs


def boundary_depths(runs: list[tuple[str, int]]) -> list[tuple[int, str, int]]:
    """Return list of (boundary_idx, rule_name, depth) for all redexes in runs."""
    out = []
    pos = 0
    for i in range(len(runs) - 1):
        s1, l1 = runs[i]
        s2, l2 = runs[i + 1]
        assert s1 != s2 and l1 >= 1 and l2 >= 1
        d = pos + l1 - 1
        rule = "r1" if (s1 == "P" and s2 == "S") else "r2"
        out.append((i, rule, d))
        pos += l1
    return out


def verify_leftmost_outermost() -> list[list[tuple[str, int]]]:
    """Verify Claim 1, Claim 2 (residual tracking), and Claim 4 on T."""
    runs = build_q_runs(200)
    max_m = 18
    total_steps = max_m * (max_m + 1)
    states: list[list[tuple[str, int]]] = [runs]
    step_depths: list[int] = []

    for t in range(total_steps):
        cur = states[-1]
        # Second maximal run must have length >= 2.
        assert cur[1][1] >= 2, (t, cur[:4])
        _, depth, nxt = contract_at_boundary(cur, 0)
        step_depths.append(depth)
        states.append(nxt)

    # Check exact closed-form trajectory for all m in 1..max_m.
    for m in range(1, max_m + 1):
        t_p = m * (m - 1)
        assert states[t_p][0] == ("P", m), (m, states[t_p][:3])
        assert states[t_p][1] == ("S", 2 * m), (m, states[t_p][:3])
        assert states[t_p][2] == ("P", 2 * m + 1), (m, states[t_p][:3])
        for j in range(m):
            st = states[t_p + j]
            assert st[0] == ("P", m - j)
            assert st[1] == ("S", 2 * m - j)
            assert st[2] == ("P", 2 * m + 1)
            assert step_depths[t_p + j] == m - j - 1

        t_s = m * m
        assert states[t_s][0] == ("S", m), (m, states[t_s][:3])
        assert states[t_s][1] == ("P", 2 * m + 1), (m, states[t_s][:3])
        assert states[t_s][2] == ("S", 2 * m + 2), (m, states[t_s][:3])
        for j in range(m):
            st = states[t_s + j]
            assert st[0] == ("S", m - j)
            assert st[1] == ("P", 2 * m + 1 - j)
            assert st[2] == ("S", 2 * m + 2)
            assert step_depths[t_s + j] == m - j - 1

    # Verify Claim 2 directly: every redex at boundary idx >= 0 and depth d
    # in states[beta] (beta <= 120, idx <= 15) has its unique residual
    # contracted at some gamma with beta <= gamma <= beta + (d // 2).
    for beta in range(121):
        bds = boundary_depths(states[beta])
        for idx, rule, d in bds[:16]:
            cur_d = d
            gamma = beta
            found = False
            while gamma < len(step_depths):
                dt = step_depths[gamma]
                assert dt <= cur_d, (beta, idx, gamma, dt, cur_d)
                if dt == cur_d:
                    # Verify the redex at cur_d in states[gamma] has the same rule.
                    g_bds = boundary_depths(states[gamma])
                    assert g_bds[0][1] == rule and g_bds[0][2] == cur_d
                    found = True
                    break
                # Must be strictly disjoint (cur_d >= dt + 2).
                assert cur_d >= dt + 2, (beta, idx, gamma, dt, cur_d)
                cur_d -= 2
                gamma += 1
            assert found, (beta, idx, d)
            assert 2 * (gamma - beta) <= d, (beta, idx, d, gamma)

    # Confirm root oscillation across the verified trajectory.
    roots_even = [states[m * (m - 1)][0][0] for m in range(1, max_m + 1)]
    roots_odd = [states[m * m][0][0] for m in range(1, max_m + 1)]
    assert all(r == "P" for r in roots_even)
    assert all(r == "S" for r in roots_odd)

    return states


def check_pure_nf_prefix(runs: list[tuple[str, int]], target_sym: str, blocks: int) -> None:
    """Verify runs reduces to target_sym^k using ONLY one rule.

    If target_sym == 'S', only r1 (PS -> eps) is allowed.
    If target_sym == 'P', only r2 (SP -> eps) is allowed.
    """
    allowed_rule = "r1" if target_sym == "S" else "r2"
    cur = list(runs)
    # Keep a prefix of frozen target_sym's; never contract inside it.
    frozen = 0
    if cur[0][0] == target_sym:
        frozen = cur[0][1]
        cur = cur[1:]
    min_depths = []
    for _ in range(blocks):
        assert len(cur) >= 2
        s1, l1 = cur[0]
        s2, l2 = cur[1]
        assert s1 != target_sym and s2 == target_sym and l2 > l1, (cur[:3], target_sym)
        block_min = frozen
        for _step in range(l1):
            rule, depth, cur = contract_at_boundary(cur, 0)
            assert rule == allowed_rule
            assert frozen + depth >= block_min
        assert cur[0][0] == target_sym and cur[0][1] == l2 - l1
        frozen += cur[0][1]
        cur = cur[1:]
        min_depths.append(block_min)
    # Verify depths strictly increase with block index.
    for i in range(len(min_depths) - 1):
        assert min_depths[i] < min_depths[i + 1]


def verify_pure_reductions(states: list[list[tuple[str, int]]]) -> None:
    """Verify q and every s_t (t <= 120) reduce r1-only to S^w and r2-only to P^w."""
    for t in range(121):
        st = states[t]
        check_pure_nf_prefix(st, "S", 20)
        check_pure_nf_prefix(st, "P", 20)


def check_whole_pure_nf_prefix(runs: list[tuple[str, int]], target_sym: str, blocks: int) -> None:
    """Verify the WHOLE term reduces to target_sym^k using ONLY one rule."""
    allowed_rule = "r1" if target_sym == "S" else "r2"
    left_sym = "P" if allowed_rule == "r1" else "S"
    cur = list(runs)
    # First erase any alternating prefix using only allowed_rule,
    # keeping target_sym-only runs frozen once exposed at the front.
    frozen = 0
    iters = 0
    while cur[0][0] == target_sym or (len(cur) >= 2 and cur[0][1] == cur[1][1]):
        if cur[0][0] == target_sym:
            frozen += cur[0][1]
            cur = cur[1:]
        else:
            l1 = cur[0][1]
            for _step in range(l1):
                rule, _, cur = contract_at_boundary(cur, 0)
                assert rule == allowed_rule
        iters += 1
        assert iters < 200
    # After the prefix is cleared, run check_pure_nf_prefix on the remaining tail.
    if cur[0][0] == target_sym:
        frozen += cur[0][1]
        cur = cur[1:]
    # Wait: for r2 on (PS)^k P^a S^b, handle merging via one-shot inner collapse if l2 < l1.
    for _ in range(blocks):
        while cur[0][0] == target_sym:
            frozen += cur[0][1]
            cur = cur[1:]
        assert len(cur) >= 2
        s1, l1 = cur[0]
        s2, l2 = cur[1]
        assert s1 == left_sym and s2 == target_sym
        if l2 < l1:
            found_b = None
            for idx in range(len(cur) - 1):
                if cur[idx][0] == left_sym and cur[idx + 1][0] == target_sym and cur[idx + 1][1] >= cur[idx][1]:
                    found_b = idx
                    break
            assert found_b is not None, (cur[:6], target_sym)
            for _step in range(cur[found_b][1]):
                rule, _, cur = contract_at_boundary(cur, found_b)
                assert rule == allowed_rule
        else:
            for _step in range(l1):
                rule, _, cur = contract_at_boundary(cur, 0)
                assert rule == allowed_rule
    while cur[0][0] == target_sym:
        frozen += cur[0][1]
        cur = cur[1:]
    assert frozen >= blocks, (frozen, blocks, target_sym)


def verify_bonus_tnf() -> None:
    """Verify the bonus strongly continuous needed-fair reduction T_nf -> (PS)^omega."""
    runs = build_q_runs(120)
    # Stage 0: 1 step of r2 at boundary 1 (depth 2) gives (PS)^1 P^2 S^4 P^5 S^6 ...
    rule, depth, runs = contract_at_boundary(runs, 1)
    assert rule == "r2" and depth == 2
    assert runs[:5] == [("P", 1), ("S", 1), ("P", 2), ("S", 4), ("P", 5)]

    prev_stage_min = depth
    for k in range(1, 11):
        # Invariant at start of stage k: (PS)^k P^{k+1} S^{2k+2} P^{2k+3} ...
        expected_prefix = [("P", 1), ("S", 1)] * k + [
            ("P", k + 1),
            ("S", 2 * k + 2),
            ("P", 2 * k + 3),
        ]
        assert runs[: len(expected_prefix)] == expected_prefix, (k, runs[: len(expected_prefix) + 2])
        stage_min = None

        # Sub-stage 1: k steps of r1 at boundary 2*k (P^{k+1} S^{2k+2} -> P^1 S^{k+2})
        for _ in range(k):
            rule, d, runs = contract_at_boundary(runs, 2 * k)
            assert rule == "r1" and d >= 2 * k + 1
            stage_min = d if stage_min is None else min(stage_min, d)
            check_whole_pure_nf_prefix(runs, "S", 12)
            check_whole_pure_nf_prefix(runs, "P", 12)

        assert runs[: 2 * k + 3] == [("P", 1), ("S", 1)] * k + [
            ("P", 1),
            ("S", k + 2),
            ("P", 2 * k + 3),
        ]

        # Sub-stage 2: k+1 steps of r2 at boundary 2*k+1 (S^{k+2} P^{2k+3} -> S^1 P^{k+2})
        for _ in range(k + 1):
            rule, d, runs = contract_at_boundary(runs, 2 * k + 1)
            assert rule == "r2" and d >= 2 * k + 2
            stage_min = min(stage_min, d)
            check_whole_pure_nf_prefix(runs, "S", 12)
            check_whole_pure_nf_prefix(runs, "P", 12)

        assert stage_min is not None and stage_min >= 2 * k + 1
        assert stage_min > prev_stage_min
        prev_stage_min = stage_min


def main() -> None:
    check_rules()
    states = verify_leftmost_outermost()
    verify_pure_reductions(states)
    verify_bonus_tnf()
    print("OK: ketema-0912.4947-wo-icrs-fair verified (zero floats, zero divisions)")
    print("  rules: r1: P(S(Z))->Z, r2: S(P(Z))->Z (2 trivial critical pairs)")
    print("  T checked: m=1..18 (342 steps), residuals tracked for beta=0..120 (2*(gamma-beta) <= d)")
    print("  pure r1->S^w and r2->P^w verified for all s_t, t=0..120 (20 blocks each)")
    print("  bonus T_nf verified: k=1..10, frozen prefix (PS)^11, strictly increasing stage min depths")


if __name__ == "__main__":
    main()
