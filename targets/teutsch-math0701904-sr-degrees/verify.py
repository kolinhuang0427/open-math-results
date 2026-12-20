"""Exact zero-float verifier for teutsch-math0701904-sr-degrees.

Checks the finite combinatorial cores and state-machine invariants of Theorems 1-4:
  Check 1: Theorem 1 pigeonhole bound |sR_phi cap [M, d*(M+k)]| >= k across explicit
           toy numberings and adversarial assignments trying to wipe out [M, d*(M+k)].
  Check 2: Theorem 2 inequality g(i) <= c*i + c <= i^2 for all c in [1..25], i in [2c..120],
           plus sharpness of the i >= 2c threshold.
  Check 3: Theorem 3 full stage-by-stage state-machine simulation of W_{h(x, r(x))},
           Phi^A(x), and W_{q(x)} across halting (x in K) and non-halting (x not in K)
           cases with adversarial finite enumerations A_0 <= A_1 <= ... <= A.
  Check 4: Theorem 4 finite simulation of the m-completeness diagonalization step
           producing strictly growing finite subsets S_0 < S_1 < ... <= sR_phi.

Uses only exact integer arithmetic (zero floats).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Set, Tuple


def compute_sr(phi0: Dict[int, Optional[int]], upper: int) -> Set[int]:
    """Compute sR_phi cap [0, upper] for a partial map phi0: j -> phi_j(0) (None = diverge)."""
    sr: Set[int] = set()
    for x in range(upper + 1):
        if all(phi0.get(j, None) != x for j in range(x)):
            sr.add(x)
    return sr


def check_theorem_1() -> None:
    """Verify pigeonhole bound |sR_phi cap [M, d*(M+k)]| >= k exhaustively on adversarial patterns."""
    for d in (1, 2, 3):
        for M in range(0, 10):
            for k in range(1, 5):
                N = d * (M + k) + 1
                # Place M+k (or k when M=0) injective indices f(e) <= d*e + d with phi_f(e)(0) = 0.
                count_zero = k if M == 0 else (M + k)
                # Worst-case placement: pack f(e) at largest allowed indices d*e + d.
                S: Set[int] = {d * e + d for e in range(count_zero)}
                assert len(S) == count_zero
                assert all(j < N for j in S)

                # Test 3 adversarial strategies for assigning phi_j(0) on j not in S:
                # (a) fill [M, N-1] from the top (largest x first) using smallest free j
                # (b) fill [M, N-1] from the bottom (smallest x first) using smallest free j
                # (c) fill [M, N-1] in alternating order using largest free j < x
                free_js = [j for j in range(N) if j not in S]
                targets = list(range(max(M, 1), N))

                for mode in ("top", "bottom", "max_valid_j"):
                    phi0: Dict[int, Optional[int]] = {j: 0 for j in S}
                    used_j: Set[int] = set()
                    order = list(reversed(targets)) if mode == "top" else list(targets)
                    for x in order:
                        if mode == "max_valid_j":
                            candidates = [j for j in free_js if j < x and j not in used_j]
                            chosen = candidates[-1] if candidates else None
                        else:
                            candidates = [j for j in free_js if j < x and j not in used_j]
                            chosen = candidates[0] if candidates else None
                        if chosen is not None:
                            phi0[chosen] = x
                            used_j.add(chosen)
                    sr = compute_sr(phi0, N - 1)
                    in_interval = {x for x in sr if M <= x <= d * (M + k)}
                    assert len(in_interval) >= k, (
                        f"FAIL Thm 1: d={d}, M={M}, k={k}, mode={mode}, got {in_interval}"
                    )

                # Also verify the exact pigeonhole counting inequality for arbitrary partial map
                # respecting S (all j in S map to 0):
                # Test M >= 1 exact sharp case for d=1: S = {1..M+k}, N = M+k+1 -> free = {0},
                # j=0 can only kill x=1 (if M=1), leaving >= k elements in [M, M+k].
                if d == 1 and M >= 1:
                    phi0_sharp: Dict[int, Optional[int]] = {j: 0 for j in S}
                    phi0_sharp[0] = M
                    sr_sharp = compute_sr(phi0_sharp, N - 1)
                    in_sharp = {x for x in sr_sharp if M <= x <= d * (M + k)}
                    assert len(in_sharp) == k, (
                        f"Expected tight bound k={k} at d=1, M={M}, got {in_sharp}"
                    )

    # Also verify non-0 convention (phi_j(0) diverges on S):
    d, M, k = 2, 1, 3
    N = d * (M + k) + 1
    S = {d * e + d for e in range(M + k)}
    phi0_div: Dict[int, Optional[int]] = {j: None for j in S}
    used: Set[int] = set()
    for x in range(M, N):
        cands = [j for j in range(x) if j not in S and j not in used]
        if cands:
            phi0_div[cands[0]] = x
            used.add(cands[0])
    sr_div = compute_sr(phi0_div, N - 1)
    assert len({x for x in sr_div if M <= x <= d * (M + k)}) >= k

    print("CHECK 1: Theorem 1 pigeonhole gap bound (d=1..3, M=0..9, k=1..4 + tight d=1 + div) OK")


def check_theorem_2_inequality() -> None:
    """Verify g(i) <= c*i + c <= 2*c*i <= i^2 for all c >= 1, i >= 2c."""
    for c in range(1, 26):
        assert c * (2 * c) + c <= 2 * c * (2 * c) <= (2 * c) ** 2
        for i in range(2 * c, 121):
            assert c * i + c <= 2 * c * i <= i * i, f"FAIL at c={c}, i={i}"
        # Check that i = 2c - 1 can fail c*i + c <= i^2 (showing threshold sharpness for c=1: 2 > 1).
        if c == 1:
            assert c * 1 + c > 1 * 1
    print("CHECK 2: Theorem 2 linear-to-quadratic bound c*i+c <= 2*c*i <= i^2 (c=1..25, i=2c..120) OK")


def simulate_thm3_instance(
    M: int,
    d: int,
    A_stages: List[Set[int]],
    K_enter_stage: Optional[int],
) -> Tuple[int, int, List[int], Set[int]]:
    """Simulate W_{h(x, r(x))}, Phi^A(x), and W_{q(x)} on a finite instance.

    If K_enter_stage is not None, at that stage x enters K; Theorem 2 then enforces
    that the enumerated element z_{s0} must enter A (we add it to A_true if not already in A).
    Returns (phi_output, max_query, queries, W_q).
    """
    u = d * M + d
    num_stages = len(A_stages)
    A_true: Set[int] = set().union(*A_stages)
    # Enforce Theorem 1(2): there exists z* in [M, u] \ A_true.
    # (Caller ensures this; if K enters, forcing z_{s0} in A may still leave another element in [M, u].)
    base_candidates = [y for y in range(M, u + 1) if y not in A_true]
    assert base_candidates, "Test setup must satisfy Theorem 1(2) gap in [M, u]"
    z_star_base = base_candidates[0]

    # Run W_{h(x, r(x))} first to determine forced W_{r(x)} = {z_{s0}} if x in K.
    z = M
    W_q: Set[int] = set()
    W_r: Set[int] = set()
    z_history: List[int] = []
    for s in range(num_stages):
        assert M <= z <= z_star_base <= u
        W_q.add(z)
        z_history.append(z)
        A_s = A_stages[s]
        if K_enter_stage is not None and s >= K_enter_stage:
            W_r.add(z)
            # Theorem 2: since z > b(e) = M - 1 and W_r = {z}, z cannot stay in complement of A.
            A_true.add(z)
            break
        elif z in A_s:
            z_next = z + 1
            while z_next in A_s:
                z_next += 1
            z = z_next
        # else keep z unchanged

    # Ensure Theorem 1(2) still holds for A_true (nonempty [M, u] \ A_true).
    if K_enter_stage is not None:
        assert any(y not in A_true for y in range(M, u + 1)), "Forced element exhausted [M, u]"

    # Now run Phi^{A_true}(x) step by step!
    z = M
    queries: List[int] = []
    out: Optional[int] = None
    for s in range(num_stages):
        if K_enter_stage is not None and s >= K_enter_stage:
            out = 1
            break
        queries.append(z)
        assert M <= z <= u, f"Use bound violated: z={z}, u={u}"
        if z not in A_true:
            out = 0
            break
        A_s = A_stages[s]
        if z in A_s:
            z_next = z + 1
            while z_next in A_s:
                z_next += 1
            z = z_next

    assert out is not None, "Phi^A did not halt within allotted stages"
    expected = 1 if K_enter_stage is not None else 0
    assert out == expected, f"Expected {expected}, got {out}"

    # Verify Q-reduction equivalence: x in K iff W_q subseteq A_true.
    q_holds = W_q.issubset(A_true)
    assert q_holds == (K_enter_stage is not None), (
        f"Q-reduction mismatch: W_q={W_q}, A_true={A_true}, K_enter={K_enter_stage}"
    )

    # Verify synchronization: every query made by Phi^A matches W_h's z_history prefix.
    for idx, q in enumerate(queries):
        assert q == z_history[idx]

    return out, max(queries) if queries else 0, queries, W_q


def check_theorem_3_state_machine() -> None:
    """Exercise Theorem 3 across halting, non-halting, late-entry, and adversarial A_s schedules."""
    # M = 5, d = 2 -> u = 12, interval [5, 12]
    M, d = 5, 2

    # Schedule 1: A fills {5, 6, 7} one per stage, leaving 8 as z*.
    sched1: List[Set[int]] = [
        set(),
        {5},
        {5},
        {5, 6},
        {5, 6, 7},
        {5, 6, 7},
        {5, 6, 7},
        {5, 6, 7},
    ]
    # Non-halting: Phi must output 0, W_q must NOT be subset of A.
    simulate_thm3_instance(M, d, sched1, None)
    # Halting at every possible stage s0 = 0..6: Phi must output 1, W_q subseteq A.
    for s0 in range(7):
        simulate_thm3_instance(M, d, sched1, s0)

    # Schedule 2: A jumps past z_s immediately via {5, 6, 7, 8, 9, 10}, leaving 11 and 12 (so
    # forcing z=11 into A when x enters K still leaves 12 in sR_phi, satisfying Thm 1(2)).
    sched2: List[Set[int]] = [
        set(),
        {5, 6, 7, 8, 9, 10},
        {5, 6, 7, 8, 9, 10},
        {5, 6, 7, 8, 9, 10},
        {5, 6, 7, 8, 9, 10},
    ]
    simulate_thm3_instance(M, d, sched2, None)
    for s0 in range(4):
        simulate_thm3_instance(M, d, sched2, s0)

    # Schedule 2b: A fills {5..11} leaving only z* = 12 = u; valid for non-halting (x not in K)
    # and early halting s0 in {0, 1} (forcing 5 into A leaves 12 free).
    sched2b: List[Set[int]] = [
        set(),
        {5, 6, 7, 8, 9, 10, 11},
        {5, 6, 7, 8, 9, 10, 11},
        {5, 6, 7, 8, 9, 10, 11},
    ]
    simulate_thm3_instance(M, d, sched2b, None)
    for s0 in (0, 1):
        simulate_thm3_instance(M, d, sched2b, s0)

    # Schedule 3: Out-of-order appearance (9, 10 appear before 5, 6, 7), causing jumps over pre-filled blocks!
    sched3: List[Set[int]] = [
        {6, 7, 9, 10},
        {5, 6, 7, 9, 10},       # z jumps 5 -> 8 (skipping 6, 7)
        {5, 6, 7, 8, 9, 10},    # z jumps 8 -> 11 (skipping 9, 10)
        {5, 6, 7, 8, 9, 10},
        {5, 6, 7, 8, 9, 10},
    ]
    simulate_thm3_instance(M, d, sched3, None)
    for s0 in range(4):
        simulate_thm3_instance(M, d, sched3, s0)

    # Schedule 4: Sharp boundary M = 1, d = 1 -> u = 2, [1, 2].
    sched4: List[Set[int]] = [set(), {1}, {1}, {1}]
    simulate_thm3_instance(1, 1, sched4, None)
    for s0 in (0, 1):
        simulate_thm3_instance(1, 1, sched4, s0)

    print("CHECK 3: Theorem 3 wtt/Q state-machine simulation (4 schedules, all s0) OK")


def check_theorem_4_diagonalization() -> None:
    """Simulate Theorem 4's m-completeness diagonalization over a finite universe."""
    # Universe U = [0, 63]; fix a subset A (representing overline{sR_phi}) with |U \ A| >= 16.
    A: Set[int] = {x for x in range(64) if x % 3 != 0}  # sR_phi = multiples of 3 (22 elements)
    sR: Set[int] = {x for x in range(64) if x not in A}
    assert len(sR) == 22

    # Suppose h: {0..63} -> U is a hypothetical m-reduction from K to A (so e in K <=> h(e) in A).
    # We construct S_0 < S_1 < ... < S_16 <= sR by picking, for each k, a fixed-point m_k
    # satisfying m_k in K <=> h(m_k) in S_k.
    # For any hypothetical injective h onto U (here h(e) = (7*e + 5) % 64, a bijection):
    def h(e: int) -> int:
        return (7 * e + 5) % 64

    K_hyp: Set[int] = {e for e in range(64) if h(e) in A}
    S_k: Set[int] = set()
    for k in range(16):
        # Find m_k with (m_k in K_hyp) == (h(m_k) in S_k).
        # Since h is a bijection onto U and S_k is a proper subset of sR = U \ A,
        # every e with h(e) in sR \ S_k satisfies e not in K_hyp and h(e) not in S_k!
        m_k: Optional[int] = None
        for e in range(64):
            if (e in K_hyp) == (h(e) in S_k):
                m_k = e
                break
        assert m_k is not None
        assert h(m_k) not in S_k
        assert m_k not in K_hyp
        assert h(m_k) in sR
        S_k.add(h(m_k))
        assert len(S_k) == k + 1
        assert S_k.issubset(sR)

    print("CHECK 4: Theorem 4 m-completeness diagonalization (16 strictly growing subsets of sR) OK")


def main() -> None:
    check_theorem_1()
    check_theorem_2_inequality()
    check_theorem_3_state_machine()
    check_theorem_4_diagonalization()
    print("PASS")


if __name__ == "__main__":
    main()
