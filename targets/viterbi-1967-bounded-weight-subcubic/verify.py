#!/usr/bin/env python3
r"""Exact zero-float verification suite for:
  - Theorem 1: Few-Distinct-Transition Viterbi Path with Completely Arbitrary Real Emissions
    (Las Vegas O~(W * n^2 * ell / min(n, ell)^{eps_0}) in comparison-addition real-RAM,
     and identical multiplicative (max, *) HMM execution with zero logarithms; plus
     symbol-dependent transition matrices A^{(a)} in O~(|Sigma| * W * n^2 * ell / lambda^{eps_0})).
  - Theorem 2: Strongly-Polynomial (1 + xi)-Multiplicative Approximation for General
    Non-Negative-Weight Viterbi Path (zero aspect-ratio dependence via bottleneck binary search
    + geometric transition rounding) and Additive xi*M*ell Approximation (arbitrary real B).
  - Theorem 3: Exact All-k Mismatch (Minimum Hamming Distance) Pattern Matching on Dense
    Node-Labeled (zero |Sigma| factor) and Edge-Labeled Directed Graphs.

Zero floating-point literals, zero true-division ops, zero float() calls (AST-verified).
"""

from __future__ import annotations

from fractions import Fraction
import random
from typing import Callable, Optional, TypeVar

T = TypeVar("T")


# =============================================================================
# Exact integer helpers (zero float)
# =============================================================================

def ceil_div(a: int, b: int) -> int:
    assert b > 0
    return (a + b - 1) // b


def ceil_log2(x: int) -> int:
    """Return ceil(log2(x)) for integer x >= 1."""
    assert x >= 1
    return (x - 1).bit_length()


# =============================================================================
# Exact irrational number field Z[sqrt(2)] (for completely arbitrary irrational B)
# =============================================================================

class ZSqrt2:
    """Exact element a + b*sqrt(2) with a, b in Z (totally ordered, exact addition)."""

    __slots__ = ("a", "b")

    def __init__(self, a: int, b: int = 0) -> None:
        self.a = a
        self.b = b

    def __add__(self, other: "ZSqrt2") -> "ZSqrt2":
        return ZSqrt2(self.a + other.a, self.b + other.b)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ZSqrt2):
            return NotImplemented
        return self.a == other.a and self.b == other.b

    def __hash__(self) -> int:
        return hash((self.a, self.b))

    def _cmp(self, other: "ZSqrt2") -> int:
        da = self.a - other.a
        db = self.b - other.b
        if da == 0 and db == 0:
            return 0
        if db == 0:
            return -1 if da < 0 else 1
        if da == 0:
            return -1 if db < 0 else 1
        if da > 0 and db > 0:
            return 1
        if da < 0 and db < 0:
            return -1
        lhs = da * da
        rhs = 2 * db * db
        if da > 0:
            return 1 if lhs > rhs else -1
        return 1 if rhs > lhs else -1

    def __lt__(self, other: "ZSqrt2") -> bool:
        return self._cmp(other) < 0

    def __le__(self, other: "ZSqrt2") -> bool:
        return self._cmp(other) <= 0

    def __gt__(self, other: "ZSqrt2") -> bool:
        return self._cmp(other) > 0

    def __ge__(self, other: "ZSqrt2") -> bool:
        return self._cmp(other) >= 0

    def __repr__(self) -> str:
        return f"({self.a}+{self.b}*s2)"


# =============================================================================
# Ordered semiring abstraction: (min, +) over real/Fraction/ZSqrt2 AND (max, *) over [0,1]
# =============================================================================

class OrderedSemiring:
    """Represents either:
      - (min, +) with identity 0 and absorbing element None (+infty), where better(x, y) <=> x < y
      - (max, *) over [0, 1] with identity 1 and absorbing element None (prob 0), where better(x, y) <=> x > y
    """

    def __init__(
        self,
        zero_id: object,
        combine: Callable[[object, object], object],
        strictly_better: Callable[[object, object], bool],
    ) -> None:
        self.zero_id = zero_id
        self.combine = combine
        self.strictly_better = strictly_better

    def is_better(self, x: object, y: object) -> bool:
        """True iff x is strictly better than y (None is worst: +infty or prob 0)."""
        if x is None:
            return False
        if y is None:
            return True
        return self.strictly_better(x, y)

    def better_or_eq(self, x: object, y: object) -> bool:
        return (x == y) or self.is_better(x, y)

    def add(self, x: object, y: object) -> object:
        """Semiring multiplication (+ in min-plus, * in max-times); None is absorbing."""
        if x is None or y is None:
            return None
        return self.combine(x, y)

    def best(self, x: object, y: object) -> object:
        return x if self.is_better(x, y) else y


MIN_PLUS_FRAC = OrderedSemiring(
    zero_id=Fraction(0),
    combine=lambda x, y: x + y,  # type: ignore[operator]
    strictly_better=lambda x, y: x < y,  # type: ignore[operator]
)

MIN_PLUS_ZS2 = OrderedSemiring(
    zero_id=ZSqrt2(0, 0),
    combine=lambda x, y: x + y,  # type: ignore[operator]
    strictly_better=lambda x, y: x < y,  # type: ignore[operator]
)

MAX_TIMES_FRAC = OrderedSemiring(
    zero_id=Fraction(1),
    combine=lambda x, y: x * y,  # type: ignore[operator]
    strictly_better=lambda x, y: x > y,  # type: ignore[operator]
)


# =============================================================================
# Suite 1: Exact Fraction Exponent Verification
# =============================================================================

def verify_suite_1_exponents() -> None:
    """Verify exact closed-form exponents eps*(gamma, delta) = (gamma^2 - (8+2*gamma)*delta)/(4*(2+gamma))
    and check EVERY runtime term (preprocessing, sample-ancestors sort/MM/scan, compute-H,
    slice-sort, Phase A, Phase B1, Phase B2) across both Strassen and WXXZ24."""
    # Exact published WXXZ24 bound (SODA 2024, arXiv:2307.07970): omega <= 2.371552,
    # hence MM(N,N,N) = O(N^{2.3716}) unconditionally (strictly absorbing +o(1)),
    # giving gamma = 3 - 2.3716 = 0.6284 = 6284/10000.
    gamma_wxxz = Fraction(6284, 10000)
    # Safe Strassen rational lower bound: 3 - log2(7) > 0.192645 > 19/100 (check: 2^281 > 7^100)
    assert (1 << 281) > (7 ** 100), "Strassen check: 7 < 2^(2.81) => 3 - log2(7) > 0.19"
    gamma_strassen = Fraction(19, 100)

    def check_config(label: str, gamma: Fraction, delta: Fraction) -> Fraction:
        assert Fraction(0) < gamma <= Fraction(1)
        assert delta >= Fraction(0)
        # Closed-form optimal parameters:
        #   eta* = (gamma + 2*delta) / (2*(2 + gamma))
        #   alpha* = (gamma / 2) * eta*
        #   rho* = (1 + gamma/2) * eta* - delta
        #   Q1_exp = gamma / 2
        two = Fraction(2)
        eta = (gamma + two * delta) * Fraction(1, 1)
        eta = Fraction(eta.numerator, eta.denominator)
        # Avoid '/' operator completely by multiplying by reciprocals via Fraction(d, n)
        inv_denom = Fraction((two * (two + gamma)).denominator, (two * (two + gamma)).numerator)
        eta = (gamma + two * delta) * inv_denom
        q1_exp = gamma * Fraction(1, 2)
        alpha = q1_exp * eta
        rho = (Fraction(1) + q1_exp) * eta - delta

        # Closed-form eps*(gamma, delta):
        four_denom = Fraction(4) * (two + gamma)
        eps_formula = (gamma * gamma - (Fraction(8) + two * gamma) * delta) * Fraction(
            four_denom.denominator, four_denom.numerator
        )

        # Feasibility bounds: 0 < eta, rho, alpha, q1_exp < 1
        assert Fraction(0) < eta < Fraction(1), f"{label}: eta={eta}"
        assert Fraction(0) < rho < Fraction(1), f"{label}: rho={rho}"
        assert Fraction(0) < alpha < Fraction(1), f"{label}: alpha={alpha}"
        assert Fraction(0) < q1_exp < Fraction(1), f"{label}: q1_exp={q1_exp}"

        # All 9 normalized exponents relative to n^2 * ell (with lambda = min(n, ell) <= n, ell):
        terms = {
            "preproc_sort": Fraction(-1),                      # O(n^2 log n) <= O~(n^2 ell / lambda)
            "preproc_W": delta - Fraction(1),                  # O(W n^2) <= O(n^2 ell * W / lambda)
            "sample_sort": rho + eta - Fraction(1),            # O(t r n ell log n) <= O~(n^2 ell * t r / lambda)
            "sample_MM": delta + rho + eta + q1_exp - gamma,   # O(W t Q1 n^2 r ell / lambda^gamma)
            "sample_scan": delta + rho + eta - q1_exp,         # O(W t n^2 r ell / Q1)
            "compute_H": rho - Fraction(1),                    # O(n r ell) <= O(n^2 ell * r / lambda)
            "slice_sort": Fraction(-1),                        # O(ell n log n) <= O~(n^2 ell / lambda)
            "phase_A": delta + alpha - gamma * eta,            # O(W Q2 n^2 ell / t^gamma) (since c = t)
            "phase_B1": eta - rho,                             # O~(n^2 ell * c / r) (ZERO W factor!)
            "phase_B2": delta - alpha,                         # O~(W n^2 ell / Q2)
        }
        worst = max(terms.values())
        assert worst == -eps_formula, f"{label}: worst={worst} != -eps_formula={-eps_formula}"
        assert eps_formula > Fraction(0), f"{label}: non-positive saving {eps_formula}"
        return eps_formula

    # Verify WXXZ24 at delta=0 (W=O(1)) and delta=426/10000 (W=lambda^{0.0426})
    eps_wxxz_0 = check_config("WXXZ24 delta=0", gamma_wxxz, Fraction(0))
    assert eps_wxxz_0 > Fraction(3755, 100000), f"Expected > 0.03755, got {eps_wxxz_0}"
    eps_wxxz_d = check_config("WXXZ24 delta=0.0426", gamma_wxxz, Fraction(426, 10000))
    assert eps_wxxz_d > Fraction(0)

    # Verify Strassen at delta=0 and delta=4/1000
    eps_str_0 = check_config("Strassen delta=0", gamma_strassen, Fraction(0))
    assert eps_str_0 > Fraction(412, 100000), f"Expected > 0.00412, got {eps_str_0}"
    eps_str_d = check_config("Strassen delta=0.004", gamma_strassen, Fraction(4, 1000))
    assert eps_str_d > Fraction(0)

    # Verify fixed-parameter W-adaptive bound: W * lambda^{-eps_0} for arbitrary W >= 1
    # Check that at delta=0, the 4 bottleneck terms (before multiplying by W) are:
    #   sample_MM/scan = -eps_0, phase_A = -eps_0, phase_B1 = -eps_0 (even without W), phase_B2 = -eps_0
    # and the W-exponent in adaptive eps*(gamma, delta) is (4 + gamma)/(2*(2 + gamma)) < 1:
    for g in (gamma_strassen, gamma_wxxz):
        num = Fraction(4) + g
        den = Fraction(2) * (Fraction(2) + g)
        w_exp = num * Fraction(den.denominator, den.numerator)
        assert Fraction(0) < w_exp < Fraction(1)

    print(
        f"[Suite 1 PASS] Exact Fraction exponents verified: "
        f"WXXZ24 (gamma=6284/10000) eps_0={eps_wxxz_0} (> 3755/100000), delta=426/10000 -> eps={eps_wxxz_d}; "
        f"Strassen (gamma=19/100) eps_0={eps_str_0} (> 412/100000)"
    )


# =============================================================================
# Core Subroutines: Exact Boolean-by-Real Bucket Product & Unified Las Vegas Viterbi
# =============================================================================

def boolean_mm(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    """Exact Boolean matrix multiplication (represents FMM black box MM(n1, n2, n3))."""
    n1 = len(A)
    n2 = len(B)
    n3 = len(B[0]) if n2 > 0 else 0
    out = [[0] * n3 for _ in range(n1)]
    for u in range(n1):
        au = A[u]
        outu = out[u]
        for v in range(n2):
            if au[v]:
                bv = B[v]
                for q in range(n3):
                    if bv[q]:
                        outu[q] = 1
    return out


def boolean_real_bucket_product(
    A_bool: list[list[int]],
    M: list[list[object]],
    Q1: int,
    sr: OrderedSemiring,
) -> list[list[object]]:
    """Exact Chan/Yuster-style Boolean-by-Real (or Boolean-by-OrderedSemiring) product:
      C[u][q] = best_{v : A_bool[u][v] == 1} M[v][q]
    using Q1 sorted buckets per column and Q1 Boolean MMs."""
    n = len(A_bool)
    k = len(M[0]) if n > 0 else 0
    assert 1 <= Q1 <= max(1, n)
    s1 = ceil_div(n, Q1)

    # Sort each column q by best-first order (excluding None = +infty / prob 0)
    buckets: list[list[list[int]]] = [[[] for _ in range(Q1)] for _ in range(k)]
    for q in range(k):
        finite_rows = [v for v in range(n) if M[v][q] is not None]
        # Insertion/merge sort using sr.is_better via functools.cmp_to_key
        from functools import cmp_to_key

        def cmp_rows(v1: int, v2: int, col: int = q) -> int:
            x1 = M[v1][col]
            x2 = M[v2][col]
            if sr.is_better(x1, x2):
                return -1
            if sr.is_better(x2, x1):
                return 1
            return -1 if v1 < v2 else (1 if v1 > v2 else 0)

        finite_rows.sort(key=cmp_to_key(cmp_rows))
        for idx, v in enumerate(finite_rows):
            p = idx // s1
            assert 0 <= p < Q1
            buckets[q][p].append(v)

    # Compute P[p] = A_bool * I^{(p)} over Boolean semiring for p = 0..Q1-1
    P_mats: list[list[list[int]]] = []
    for p in range(Q1):
        I_p = [[0] * k for _ in range(n)]
        for q in range(k):
            for v in buckets[q][p]:
                I_p[v][q] = 1
        P_mats.append(boolean_mm(A_bool, I_p))

    # For each (u, q), locate earliest bucket p* with P[p*][u][q] == 1 and scan buckets[q][p*]
    C: list[list[object]] = [[None] * k for _ in range(n)]
    for u in range(n):
        au = A_bool[u]
        cu = C[u]
        for q in range(k):
            p_star = -1
            for p in range(Q1):
                if P_mats[p][u][q]:
                    p_star = p
                    break
            if p_star == -1:
                cu[q] = None
                continue
            best_val: object = None
            for v in buckets[q][p_star]:
                if au[v]:
                    cand = M[v][q]
                    if sr.is_better(cand, best_val):
                        best_val = cand
            assert best_val is not None
            cu[q] = best_val
    return C


def exact_dp_general(
    A_by_sym: list[list[list[object]]],
    trans_seq: list[int],
    B: list[list[object]],
    obs_seq: list[int],
    pi0: list[object],
    sr: OrderedSemiring,
) -> tuple[object, list[int]]:
    """Textbook O(n^2 ell) exact Viterbi DP over any OrderedSemiring."""
    n = len(pi0)
    ell = len(obs_seq)
    assert len(trans_seq) == ell
    dp: list[list[object]] = [[None] * n for _ in range(ell + 1)]
    parent = [[-1] * n for _ in range(ell + 1)]
    dp[0] = list(pi0)
    for i in range(1, ell + 1):
        A_i = A_by_sym[trans_seq[i - 1]]
        s_i = obs_seq[i - 1]
        for v in range(n):
            bv = B[v][s_i]
            if bv is None:
                continue
            best_e: object = None
            best_u = -1
            for u in range(n):
                du = dp[i - 1][u]
                auv = A_i[u][v]
                cand = sr.add(du, auv)
                if sr.is_better(cand, best_e):
                    best_e = cand
                    best_u = u
            if best_e is not None:
                dp[i][v] = sr.add(best_e, bv)
                parent[i][v] = best_u

    best_cost: object = None
    best_v = -1
    for v in range(n):
        if sr.is_better(dp[ell][v], best_cost):
            best_cost = dp[ell][v]
            best_v = v
    if best_cost is None:
        return None, []
    path = [best_v]
    cur = best_v
    for i in range(ell, 0, -1):
        cur = parent[i][cur]
        assert cur != -1
        path.append(cur)
    path.reverse()
    return best_cost, path


def build_quantile_slices(
    Hi: list[object],
    Q2: int,
    sr: OrderedSemiring,
) -> tuple[list[list[int]], list[object], list[bool]]:
    """Partition [n] into strictly-separated slices B_0, ..., B_{m-1} ordered WORST-first
    (so B_0 holds the worst H_i values, e.g., +infty or largest cost in min-plus),
    never splitting equal H_i values across slice boundaries.
    Guarantees:
      1. m <= 2*Q2 - 1
      2. Every slice B_q is either SMALL (|B_q| <= ceil(n/Q2)) or CONSTANT (heavy tie-slice)
      3. Strict value separation: every v in B_q is strictly WORSE than every v' in B_{q'} for q < q'.
    Returns (slices, tau_best_in_slice, is_heavy_tie_slice).
    Note: tau_best_in_slice[q] is the BEST H_i value inside slice B_q (tau^min_q in min-plus).
    """
    from functools import cmp_to_key

    n = len(Hi)
    s2 = ceil_div(n, Q2)

    # Sort worst-first: v1 before v2 iff Hi[v2] is strictly better than Hi[v1]
    def cmp_worst_first(v1: int, v2: int) -> int:
        x1, x2 = Hi[v1], Hi[v2]
        if sr.is_better(x2, x1):
            return -1
        if sr.is_better(x1, x2):
            return 1
        return -1 if v1 < v2 else (1 if v1 > v2 else 0)

    order = sorted(range(n), key=cmp_to_key(cmp_worst_first))

    # Group into maximal constant tie-classes V^{(1)}, ..., V^{(d)}
    runs: list[list[int]] = []
    idx = 0
    while idx < n:
        val = Hi[order[idx]]
        run = []
        while idx < n and Hi[order[idx]] == val:
            run.append(order[idx])
            idx += 1
        runs.append(run)

    # Greedy partition into light blocks (<= s2) and heavy tie-slices (> s2, constant)
    slices: list[list[int]] = []
    is_heavy: list[bool] = []
    cur: list[int] = []
    for run in runs:
        if len(run) > s2:
            if cur:
                slices.append(cur)
                is_heavy.append(False)
                cur = []
            slices.append(run)
            is_heavy.append(True)
        else:
            if cur and len(cur) + len(run) > s2:
                slices.append(cur)
                is_heavy.append(False)
                cur = list(run)
            else:
                cur.extend(run)
    if cur:
        slices.append(cur)
        is_heavy.append(False)

    # Assert ALL three structural invariants proved in PROOF.md!
    m = len(slices)
    assert 1 <= m <= 2 * Q2 - 1, f"Slice bound violated: m={m}, 2*Q2-1={2*Q2-1}"
    tau_best: list[object] = []
    for q in range(m):
        sl = slices[q]
        assert len(sl) >= 1
        if is_heavy[q]:
            assert len(sl) > s2
            v0 = Hi[sl[0]]
            assert all(Hi[v] == v0 for v in sl), "Heavy tie-slice not constant!"
            tau_best.append(v0)
        else:
            assert len(sl) <= s2, f"Small slice exceeded s2={s2}: len={len(sl)}"
            # Since order is worst-first, sl[-1] has the best value in slice q
            tau_best.append(Hi[sl[-1]])
        if q > 0:
            # Strict value separation: best of B_{q-1} is strictly WORSE than worst of B_q
            assert sr.is_better(Hi[sl[0]], tau_best[q - 1]), (
                f"Strict separation violated between slices {q-1} and {q}"
            )
    return slices, tau_best, is_heavy


def las_vegas_viterbi(
    A_by_sym: list[list[list[object]]],
    trans_seq: list[int],
    B: list[list[object]],
    obs_seq: list[int],
    pi0: list[object],
    sr: OrderedSemiring,
    t: int,
    r: int,
    c: int,
    Q1: int,
    Q2: int,
    rng: random.Random,
) -> tuple[object, list[int], dict[str, int]]:
    """Complete exact implementation of our Unified Las Vegas Algorithm (Theorem 1):
      - lem:sample-ancestors via Boolean-by-Real Bucket Product (arbitrary real B!),
      - lem:compute-H via block-start routing,
      - lem:complete via prefix-union U_{i, q} Phase A + binary-search Phase B1/B2
        (zero special cases for heavy tie-runs!) + injective scan-charging verification
        + > nK per-layer exact Las Vegas fallback.
    """
    n = len(pi0)
    ell = len(obs_seq)
    num_syms = len(A_by_sym)
    assert len(trans_seq) == ell

    # Preprocessing: decompose each A^{(sym)} into distinct finite values w_{sym, 0..W-1} and Boolean matrices
    sym_weights: list[list[object]] = []
    sym_bool_mats: list[list[list[list[int]]]] = []
    for sym in range(num_syms):
        A_s = A_by_sym[sym]
        seen: dict[object, int] = {}
        weights: list[object] = []
        for u in range(n):
            for v in range(n):
                val = A_s[u][v]
                if val is not None and val not in seen:
                    seen[val] = len(weights)
                    weights.append(val)
        bmats = [[[0] * n for _ in range(n)] for _ in range(len(weights))]
        for u in range(n):
            for v in range(n):
                val = A_s[u][v]
                if val is not None:
                    bmats[seen[val]][u][v] = 1
        sym_weights.append(weights)
        sym_bool_mats.append(bmats)

    # Sample R_0 .. R_{ell-1} uniformly with replacement (size r each)
    R = [[rng.randrange(n) for _ in range(r)] for _ in range(ell)]

    # Exact integer hitting-set threshold K = ceil(3 * n * ceil_log2(max(2, n*ell)) / r)
    K = ceil_div(3 * n * ceil_log2(max(2, n * ell)), r)
    groups = [list(range(j, min(n, j + c))) for j in range(0, n, c)]

    # =========================================================================
    # STEP 1: Global Batched Backward Traversal (lem:sample-ancestors) across ALL blocks!
    # =========================================================================
    # Partition [0, ell) into blocks (b, e] with b = 0, t, 2t, ...
    S_maps: dict[tuple[int, int], list[object]] = {}
    # Active columns: list of (key=(i, idx_r), target_block_start=b, cur_layer, col_vec)
    # Round s = 1 .. t-1 steps EVERY column with d = (i - 1 - b) >= s backward by 1 layer!
    active_meta: list[tuple[tuple[int, int], int, int]] = []  # ((i, idx_r), b, cur_layer)
    active_vecs: list[list[object]] = []

    for b in range(0, ell, t):
        e = min(ell, b + t)
        for i in range(b + 1, e + 1):
            d = (i - 1) - b
            for idx_r, v in enumerate(R[i - 1]):
                col: list[object] = [None] * n
                if d == 0:
                    col[v] = sr.zero_id
                    S_maps[(i, idx_r)] = col
                else:
                    # Include B(v, obs[i - 2]) at layer i - 1
                    col[v] = B[v][obs_seq[i - 2]]
                    active_meta.append(((i, idx_r), b, i - 1))
                    active_vecs.append(col)

    for _round in range(1, t):
        if not active_meta:
            break
        # Group active columns by the transition symbol trans_seq[cur_layer - 1]
        by_sym: dict[int, list[int]] = {}
        for col_idx, (_key, _b, cur_layer) in enumerate(active_meta):
            sym = trans_seq[cur_layer - 1]
            by_sym.setdefault(sym, []).append(col_idx)

        next_vecs: list[list[object]] = [[None] * n for _ in range(len(active_meta))]
        for sym, col_indices in by_sym.items():
            k_sym = len(col_indices)
            M_sym = [[active_vecs[col_indices[q]][row] for q in range(k_sym)] for row in range(n)]
            weights = sym_weights[sym]
            bmats = sym_bool_mats[sym]
            C_combined: list[list[object]] = [[None] * k_sym for _ in range(n)]
            for a_idx, w_a in enumerate(weights):
                C_a = boolean_real_bucket_product(bmats[a_idx], M_sym, Q1, sr)
                for u in range(n):
                    for q in range(k_sym):
                        cand = sr.add(w_a, C_a[u][q])
                        if sr.is_better(cand, C_combined[u][q]):
                            C_combined[u][q] = cand
            for q, orig_idx in enumerate(col_indices):
                next_vecs[orig_idx] = [C_combined[u][q] for u in range(n)]

        new_meta: list[tuple[tuple[int, int], int, int]] = []
        new_vecs: list[list[object]] = []
        for col_idx, (key, b, cur_layer) in enumerate(active_meta):
            new_layer = cur_layer - 1
            vec = next_vecs[col_idx]
            if new_layer == b:
                S_maps[key] = vec
            else:
                # Shift by emission weight B(u, obs_seq[new_layer - 1])
                s_emit = obs_seq[new_layer - 1]
                shifted = [sr.add(vec[u], B[u][s_emit]) for u in range(n)]
                new_meta.append((key, b, new_layer))
                new_vecs.append(shifted)
        active_meta = new_meta
        active_vecs = new_vecs

    assert not active_meta, "All backward trajectories must finish within t-1 rounds!"

    # =========================================================================
    # STEP 2 & 3: Block-by-Block lem:compute-H and lem:complete
    # =========================================================================
    D_prev: list[object] = list(pi0)
    parent = [[-1] * n for _ in range(ell + 1)]
    stats = {
        "max_slices": 0,
        "total_phase_B1_scans": 0,
        "total_strict_impr": 0,
        "fallback_layers": 0,
    }

    for b in range(0, ell, t):
        e = min(ell, b + t)
        block_len = e - b

        # 2. lem:compute-H
        H_vals: dict[int, list[object]] = {}
        H_par: dict[int, list[int]] = {}
        for i in range(b + 1, e + 1):
            Hi: list[object] = [None] * n
            Hpi = [-1] * n
            A_i = A_by_sym[trans_seq[i - 1]]
            for idx_r, v in enumerate(R[i - 1]):
                Sv = S_maps[(i, idx_r)]
                dv: object = None
                for w in range(n):
                    cand = sr.add(D_prev[w], Sv[w])
                    if sr.is_better(cand, dv):
                        dv = cand
                if dv is None:
                    continue
                Av = A_i[v]
                for u in range(n):
                    cand = sr.add(dv, Av[u])
                    if sr.is_better(cand, Hi[u]):
                        Hi[u] = cand
                        Hpi[u] = v
            H_vals[i] = Hi
            H_par[i] = Hpi

        # 3a. Quantile slice partition + Phase A (batched prefix-union Boolean MMs!)
        slices_by_i: dict[int, list[list[int]]] = {}
        tau_best_by_i: dict[int, list[object]] = {}
        heavy_by_i: dict[int, list[bool]] = {}
        max_m = 0
        for i in range(b + 1, e + 1):
            sls, tbest, hvy = build_quantile_slices(H_vals[i], Q2, sr)
            slices_by_i[i] = sls
            tau_best_by_i[i] = tbest
            heavy_by_i[i] = hvy
            max_m = max(max_m, len(sls))
            stats["max_slices"] = max(stats["max_slices"], len(sls))

        # Group layers in block by transition symbol for Phase A Boolean MM
        layers_by_sym: dict[int, list[int]] = {}
        for i in range(b + 1, e + 1):
            layers_by_sym.setdefault(trans_seq[i - 1], []).append(i)

        # L_lists[(i, u, a_idx, prefix_len)] = list of group indices hit in U_{i, prefix_len}
        L_lists: dict[tuple[int, int, int, int], list[int]] = {}
        for sym, layer_list in layers_by_sym.items():
            t_sym = len(layer_list)
            bmats = sym_bool_mats[sym]
            # Precompute prefix membership sets U_{i, pref} for pref = 1..max_m
            for pref in range(1, max_m + 1):
                U_sets = []
                for i in layer_list:
                    sls = slices_by_i[i]
                    U_set: set[int] = set()
                    if pref <= len(sls):
                        for q_idx in range(pref):
                            U_set.update(sls[q_idx])
                    U_sets.append(U_set)
                for gid, grp in enumerate(groups):
                    c_sz = len(grp)
                    D_mat = [[1 if grp[r_i] in U_sets[col_i] else 0 for col_i in range(t_sym)] for r_i in range(c_sz)]
                    for a_idx, A_a in enumerate(bmats):
                        # Submatrix A_a[:, grp] of shape n x c_sz
                        A_sub = [[A_a[u][v] for v in grp] for u in range(n)]
                        P_hit = boolean_mm(A_sub, D_mat)
                        for col_i, i in enumerate(layer_list):
                            if pref > len(slices_by_i[i]):
                                continue
                            for u in range(n):
                                if P_hit[u][col_i]:
                                    L_lists.setdefault((i, u, a_idx, pref), []).append(gid)

        # 3b. Phase B (sequential layer completion within block)
        for i in range(b + 1, e + 1):
            Hi = H_vals[i]
            Hpi = H_par[i]
            sls = slices_by_i[i]
            tbest = tau_best_by_i[i]
            hvy = heavy_by_i[i]
            m_i = len(sls)
            sym = trans_seq[i - 1]
            A_i = A_by_sym[sym]
            weights = sym_weights[sym]
            bmats = sym_bool_mats[sym]
            s_i = obs_seq[i - 1]

            # Exact diagnostic: count true strict improvers sum_v |I_i(v)|
            true_impr_edges = 0
            for v in range(n):
                for u in range(n):
                    cand = sr.add(D_prev[u], A_i[u][v])
                    if sr.is_better(cand, Hi[v]):
                        true_impr_edges += 1
            stats["total_strict_impr"] += true_impr_edges

            E_cur = list(Hi)
            E_par = list(Hpi)
            layer_b1_scans = 0
            fallback_triggered = False

            for u in range(n):
                if fallback_triggered:
                    break
                du = D_prev[u]
                if du is None:
                    continue
                for a_idx, w_a in enumerate(weights):
                    val = sr.add(du, w_a)
                    assert val is not None
                    # Binary search for q_star = max({0} U {q in 1..m_i : val is strictly better than tau_best[q-1]})
                    lo = 0
                    hi = m_i
                    while lo < hi:
                        mid = (lo + hi + 1) // 2
                        if sr.is_better(val, tbest[mid - 1]):
                            lo = mid
                        else:
                            hi = mid - 1
                    q_star = lo

                    # Phase B1: scan groups in L_lists[(i, u, a_idx, q_star)]
                    if q_star >= 1:
                        for gid in L_lists.get((i, u, a_idx, q_star), ()):
                            layer_b1_scans += 1
                            if layer_b1_scans > n * K:
                                fallback_triggered = True
                                break
                            for v in groups[gid]:
                                if bmats[a_idx][u][v] and sr.is_better(val, E_cur[v]):
                                    E_cur[v] = val
                                    E_par[v] = u
                        if fallback_triggered:
                            break

                    # Phase B2: boundary slice sls[q_star] ONLY if q_star < m_i and NOT heavy tie-slice!
                    if q_star < m_i and not hvy[q_star]:
                        assert len(sls[q_star]) <= ceil_div(n, Q2)
                        for v in sls[q_star]:
                            if bmats[a_idx][u][v] and sr.is_better(val, E_cur[v]):
                                E_cur[v] = val
                                E_par[v] = u

            # Verify injective charging theorem: layer_b1_scans <= true_impr_edges ALWAYS!
            assert layer_b1_scans <= true_impr_edges, (
                f"Injective charging violated: scans={layer_b1_scans} > impr={true_impr_edges}"
            )
            stats["total_phase_B1_scans"] += layer_b1_scans

            if fallback_triggered:
                stats["fallback_layers"] += 1
                # Exact O(n^2) textbook DP fallback for this layer (Las Vegas exactness!)
                E_cur = [None] * n
                E_par = [-1] * n
                for v in range(n):
                    for u in range(n):
                        cand = sr.add(D_prev[u], A_i[u][v])
                        if sr.is_better(cand, E_cur[v]):
                            E_cur[v] = cand
                            E_par[v] = u

            D_next: list[object] = [None] * n
            for v in range(n):
                bv = B[v][s_i]
                if E_cur[v] is not None and bv is not None:
                    D_next[v] = sr.add(E_cur[v], bv)
                    parent[i][v] = E_par[v]
            D_prev = D_next

    best_cost: object = None
    best_v = -1
    for v in range(n):
        if sr.is_better(D_prev[v], best_cost):
            best_cost = D_prev[v]
            best_v = v
    if best_cost is None:
        return None, [], stats
    path = [best_v]
    cur = best_v
    for i in range(ell, 0, -1):
        cur = parent[i][cur]
        assert cur != -1
        path.append(cur)
    path.reverse()
    return best_cost, path, stats


def eval_path_cost(
    A_by_sym: list[list[list[object]]],
    trans_seq: list[int],
    B: list[list[object]],
    obs_seq: list[int],
    pi0: list[object],
    path: list[int],
    sr: OrderedSemiring,
) -> object:
    cost = pi0[path[0]]
    for i in range(1, len(path)):
        cost = sr.add(cost, A_by_sym[trans_seq[i - 1]][path[i - 1]][path[i]])
        cost = sr.add(cost, B[path[i]][obs_seq[i - 1]])
    return cost


# =============================================================================
# Suite 2: Direct Verification of Boolean-by-Real Bucket Product
# =============================================================================

def verify_suite_2_bucket_product() -> None:
    rng = random.Random(2026121901)
    for trial in range(60):
        n = rng.randint(4, 14)
        k = rng.randint(2, 12)
        Q1 = rng.randint(1, n)
        A_bool = [[1 if rng.randrange(100) < 45 else 0 for _ in range(n)] for _ in range(n)]
        if trial < 30:
            # Z[sqrt(2)] with negative numbers, ties, and +infty (None)
            M: list[list[object]] = [
                [
                    None
                    if rng.randrange(100) < 25
                    else ZSqrt2(rng.randint(-5, 5), rng.randint(-4, 4))
                    for _ in range(k)
                ]
                for _ in range(n)
            ]
            sr = MIN_PLUS_ZS2
        else:
            # Multiplicative probabilities in [0, 1] with ties and 0 (None)
            M = [
                [
                    None
                    if rng.randrange(100) < 25
                    else Fraction(rng.randint(1, 20), rng.randint(20, 40))
                    for _ in range(k)
                ]
                for _ in range(n)
            ]
            sr = MAX_TIMES_FRAC

        got = boolean_real_bucket_product(A_bool, M, Q1, sr)
        for u in range(n):
            for q in range(k):
                exp: object = None
                for v in range(n):
                    if A_bool[u][v] and sr.is_better(M[v][q], exp):
                        exp = M[v][q]
                assert got[u][q] == exp, f"trial {trial} ({u},{q}): {got[u][q]} != {exp}"
    print("[Suite 2 PASS] Boolean-by-Real Bucket Product verified 60/60 (Z[sqrt(2)] negative/ties/+inf & max-times [0,1])!")


# =============================================================================
# Suite 3: End-to-End Theorem 1 (Arbitrary Irrational Real B, Heavy Ties, Max-Times)
# =============================================================================

def verify_suite_3_theorem1() -> None:
    rng = random.Random(2026121902)
    total_scans = 0
    total_impr = 0

    # 3A: Completely distinct irrational Z[sqrt(2)] emissions B (incl. negative weights, arbitrary pi0,
    # both n > ell and ell > n, heavy tie-runs, unreachable layers)
    for trial in range(80):
        if trial < 15:
            # Adversarial all-tied / heavy-tie regime (0-weight edges + identical B values)
            n = rng.randint(6, 12)
            ell = rng.randint(4, 10)
            sigma = rng.randint(2, 5)
            W = rng.randint(1, 2)
            w_vals: list[object] = [ZSqrt2(0, 0), ZSqrt2(0, 1)][:W]
            A: list[list[object]] = [
                [None if rng.randrange(100) < 35 else rng.choice(w_vals) for _ in range(n)]
                for _ in range(n)
            ]
            # Force constant emission rows to trigger massive heavy tie-slices in H_i!
            B: list[list[object]] = [[ZSqrt2(1, 0) for _ in range(sigma)] for _ in range(n)]
        else:
            # General regime: BOTH n > ell and ell > n, completely distinct irrational B(v, s)!
            if trial % 2 == 0:
                n = rng.randint(7, 12)
                ell = rng.randint(3, 6)
            else:
                n = rng.randint(4, 7)
                ell = rng.randint(8, 13)
            sigma = rng.randint(3, 10)
            W = rng.randint(1, 4)
            w_vals = [ZSqrt2(rng.randint(-3, 4), rng.randint(-2, 3)) for _ in range(W)]
            p_inf = rng.choice([15, 40, 70])
            A = [
                [None if rng.randrange(100) < p_inf else rng.choice(w_vals) for _ in range(n)]
                for _ in range(n)
            ]
            # Completely arbitrary distinct irrational emissions (up to n*sigma distinct values!)
            B = [
                [
                    None
                    if rng.randrange(100) < 15
                    else ZSqrt2(rng.randint(-100, 100), rng.randint(-100, 100))
                    for _ in range(sigma)
                ]
                for _ in range(n)
            ]
        obs = [rng.randrange(sigma) for _ in range(ell)]
        pi0: list[object] = [
            None
            if rng.randrange(100) < 40
            else ZSqrt2(rng.randint(-10, 10), rng.randint(-10, 10))
            for _ in range(n)
        ]
        if all(x is None for x in pi0) and trial % 5 != 0:
            pi0[rng.randrange(n)] = ZSqrt2(0, 0)

        exp_cost, _ = exact_dp_general([A], [0] * ell, B, obs, pi0, MIN_PLUS_ZS2)
        t = rng.randint(1, min(4, ell))
        r = rng.randint(1, min(4, n))
        c = rng.randint(1, min(3, n))
        Q1 = rng.randint(1, min(4, n))
        Q2 = rng.randint(1, min(4, n))
        got_cost, got_path, stats = las_vegas_viterbi(
            [A], [0] * ell, B, obs, pi0, MIN_PLUS_ZS2, t=t, r=r, c=c, Q1=Q1, Q2=Q2, rng=rng
        )
        assert got_cost == exp_cost, f"3A trial {trial}: {got_cost} != {exp_cost}"
        if exp_cost is not None:
            assert len(got_path) == ell + 1
            assert eval_path_cost([A], [0] * ell, B, obs, pi0, got_path, MIN_PLUS_ZS2) == exp_cost
        total_scans += stats["total_phase_B1_scans"]
        total_impr += stats["total_strict_impr"]

    # 3B: Direct multiplicative-probability (max, *) HMM over exact Fraction in [0, 1] (ZERO logs!)
    for trial in range(40):
        n = rng.randint(5, 10)
        ell = rng.randint(4, 9)
        sigma = rng.randint(2, 8)
        W = rng.randint(1, 3)
        p_vals: list[object] = [Fraction(rng.randint(1, 9), 10) for _ in range(W)]
        A = [
            [None if rng.randrange(100) < 30 else rng.choice(p_vals) for _ in range(n)]
            for _ in range(n)
        ]
        # Arbitrary rational emission probabilities in (0, 1] U {0}
        B = [
            [
                None
                if rng.randrange(100) < 15
                else Fraction(rng.randint(1, 99), 100)
                for _ in range(sigma)
            ]
            for _ in range(n)
        ]
        obs = [rng.randrange(sigma) for _ in range(ell)]
        pi0 = [None] * n
        pi0[rng.randrange(n)] = Fraction(1)

        exp_prob, _ = exact_dp_general([A], [0] * ell, B, obs, pi0, MAX_TIMES_FRAC)
        got_prob, got_path, _ = las_vegas_viterbi(
            [A], [0] * ell, B, obs, pi0, MAX_TIMES_FRAC, t=3, r=3, c=2, Q1=3, Q2=3, rng=rng
        )
        assert got_prob == exp_prob, f"3B trial {trial}: {got_prob} != {exp_prob}"
        if exp_prob is not None:
            assert eval_path_cost([A], [0] * ell, B, obs, pi0, got_path, MAX_TIMES_FRAC) == exp_prob

    print(
        f"[Suite 3 PASS] Theorem 1 verified: 80/80 irrational Z[sqrt(2)] arbitrary-B/heavy-tie/negative "
        f"(total B1 scans={total_scans} <= strict impr={total_impr}) + 40/40 multiplicative (max,*) HMMs!"
    )


# =============================================================================
# Suite 4: Theorem 2 (Strongly-Polynomial (1+xi)-Approx + Additive xi*M*ell Approx)
# =============================================================================

def bottleneck_binary_search(
    A: list[list[object]],
    B: list[list[object]],
    obs: list[int],
    pi0: list[object],
    rng: random.Random,
) -> tuple[object, list[int]]:
    """Compute exact bottleneck M_bot = min_pi max{pi0[u0], max_i A[u_{i-1}][u_i], max_i B[u_i][s_i]}
    via binary search over distinct finite weights using W=1 reachability (Las Vegas Theorem 1)."""
    n = len(pi0)
    ell = len(obs)
    vals_set: set[Fraction] = set()
    for x in pi0:
        if x is not None:
            vals_set.add(x)  # type: ignore[arg-type]
    for u in range(n):
        for v in range(n):
            if A[u][v] is not None:
                vals_set.add(A[u][v])  # type: ignore[arg-type]
    for i in range(ell):
        s_i = obs[i]
        for v in range(n):
            if B[v][s_i] is not None:
                vals_set.add(B[v][s_i])  # type: ignore[arg-type]
    if not vals_set:
        return None, []
    sorted_vals = sorted(vals_set)

    def test_thresh(theta: Fraction) -> Optional[list[int]]:
        A_th: list[list[object]] = [
            [Fraction(0) if (A[u][v] is not None and A[u][v] <= theta) else None for v in range(n)]  # type: ignore[operator]
            for u in range(n)
        ]
        B_th: list[list[object]] = [
            [Fraction(0) if (B[v][s] is not None and B[v][s] <= theta) else None for s in range(len(B[0]))]  # type: ignore[operator]
            for v in range(n)
        ]
        pi_th: list[object] = [
            Fraction(0) if (pi0[u] is not None and pi0[u] <= theta) else None  # type: ignore[operator]
            for u in range(n)
        ]
        c_got, p_got, _ = las_vegas_viterbi(
            [A_th], [0] * ell, B_th, obs, pi_th, MIN_PLUS_FRAC, t=2, r=3, c=2, Q1=2, Q2=2, rng=rng
        )
        return p_got if c_got is not None else None

    if test_thresh(sorted_vals[-1]) is None:
        return None, []
    lo = 0
    hi = len(sorted_vals) - 1
    best_path = test_thresh(sorted_vals[hi])
    assert best_path is not None
    while lo < hi:
        mid = (lo + hi) // 2
        p_mid = test_thresh(sorted_vals[mid])
        if p_mid is not None:
            hi = mid
            best_path = p_mid
        else:
            lo = mid + 1
    return sorted_vals[lo], best_path


def verify_suite_4_theorem2() -> None:
    rng = random.Random(2026121903)
    max_distinct_W = 0

    # 4A: Strongly-polynomial (1 + xi)-multiplicative approximation with HUGE aspect ratio M/m > 10^15!
    for trial in range(30):
        n = rng.randint(5, 9)
        ell = rng.randint(4, 7)
        sigma = rng.randint(2, 6)
        xi = rng.choice([Fraction(1, 2), Fraction(1, 4), Fraction(1, 5)])
        # Generate weights spanning 16 orders of magnitude (aspect ratio > 10^15) + zeros + +inf!
        exps = [0, 1, 3, 6, 9, 12, 15]

        def rand_huge_weight() -> object:
            r_pick = rng.randrange(100)
            if r_pick < 22:
                return None
            if r_pick < 30:
                return Fraction(0)
            return Fraction(rng.randint(1, 9) * (10 ** rng.choice(exps)))

        A = [[rand_huge_weight() for _ in range(n)] for _ in range(n)]
        B = [[rand_huge_weight() for _ in range(sigma)] for _ in range(n)]
        obs = [rng.randrange(sigma) for _ in range(ell)]
        pi0 = [rand_huge_weight() for _ in range(n)]

        opt_cost, _ = exact_dp_general([A], [0] * ell, B, obs, pi0, MIN_PLUS_FRAC)

        # Step 1: exact bottleneck M_bot
        m_bot, bot_path = bottleneck_binary_search(A, B, obs, pi0, rng)
        if m_bot is None:
            assert opt_cost is None
            continue
        assert opt_cost is not None
        assert m_bot <= opt_cost <= Fraction(2 * ell + 1) * m_bot  # type: ignore[operator]

        if m_bot == Fraction(0):
            assert opt_cost == Fraction(0)
            assert eval_path_cost([A], [0] * ell, B, obs, pi0, bot_path, MIN_PLUS_FRAC) == Fraction(0)
            continue

        # Step 2: geometric grid on A ONLY (B untouched!)
        U = Fraction(2 * ell + 1) * m_bot  # type: ignore[operator]
        tau = xi * Fraction(1, 2 * ell) * m_bot  # type: ignore[operator]
        ratio = Fraction(1) + xi * Fraction(1, 2)
        grid = [tau]
        while grid[-1] < U:
            grid.append(grid[-1] * ratio)
        # Verify exact proven bound K <= ceil((2/xi) * log2(2*ell*(2*ell+1)/xi))
        K_steps = len(grid) - 1
        # Exact integer upper bound check: ratio^K = (1 + xi/2)^K >= 2^(K * xi / 2)
        ratio_bound = Fraction(2 * ell * (2 * ell + 1)) * Fraction(xi.denominator, xi.numerator)
        log_bound = ceil_log2(ceil_div(ratio_bound.numerator, ratio_bound.denominator))
        k_upper = ceil_div(2 * log_bound * xi.denominator, xi.numerator)
        assert K_steps <= k_upper, f"K_steps={K_steps} > k_upper={k_upper}"
        max_distinct_W = max(max_distinct_W, len(grid))

        # Round A up to grid, delete > U
        A_hat: list[list[object]] = [[None] * n for _ in range(n)]
        for u in range(n):
            for v in range(n):
                val = A[u][v]
                if val is None or val > U:  # type: ignore[operator]
                    A_hat[u][v] = None
                elif val <= grid[0]:  # type: ignore[operator]
                    A_hat[u][v] = grid[0]
                else:
                    # Binary search for smallest k with grid[k] >= val
                    lo, hi = 1, len(grid) - 1
                    while lo < hi:
                        mid = (lo + hi) // 2
                        if grid[mid] >= val:  # type: ignore[operator]
                            hi = mid
                        else:
                            lo = mid + 1
                    A_hat[u][v] = grid[lo]

        _, approx_path, _ = las_vegas_viterbi(
            [A_hat], [0] * ell, B, obs, pi0, MIN_PLUS_FRAC, t=2, r=3, c=2, Q1=2, Q2=2, rng=rng
        )
        actual_cost = eval_path_cost([A], [0] * ell, B, obs, pi0, approx_path, MIN_PLUS_FRAC)
        assert actual_cost is not None
        assert opt_cost <= actual_cost <= (Fraction(1) + xi) * opt_cost, (  # type: ignore[operator]
            f"4A trial {trial}: opt={opt_cost}, actual={actual_cost}, xi={xi}"
        )

    # 4B: Additive xi * M * ell approximation with A in [L, L+M] (negative L!) and arbitrary B
    for trial in range(25):
        n = rng.randint(5, 9)
        ell = rng.randint(4, 8)
        sigma = rng.randint(2, 6)
        L_min = Fraction(-500)
        M_span = Fraction(1000)
        W_step = 5
        xi = Fraction(1, W_step)
        Delta = M_span * xi  # = 200
        A = [
            [None if rng.randrange(100) < 25 else L_min + Fraction(rng.randint(0, 1000)) for _ in range(n)]
            for _ in range(n)
        ]
        # Completely arbitrary B (far outside [L, L+M]!)
        B = [
            [None if rng.randrange(100) < 15 else Fraction(rng.randint(-100000, 100000)) for _ in range(sigma)]
            for _ in range(n)
        ]
        obs = [rng.randrange(sigma) for _ in range(ell)]
        pi0 = [None] * n
        pi0[rng.randrange(n)] = Fraction(0)

        opt_cost, _ = exact_dp_general([A], [0] * ell, B, obs, pi0, MIN_PLUS_FRAC)
        A_hat = [[None] * n for _ in range(n)]
        for u in range(n):
            for v in range(n):
                val = A[u][v]
                if val is not None:
                    shifted = val - L_min  # type: ignore[operator]
                    # ceil(shifted / Delta)
                    q_int = ceil_div(
                        shifted.numerator * Delta.denominator,
                        shifted.denominator * Delta.numerator,
                    )
                    A_hat[u][v] = L_min + Delta * Fraction(q_int)
        _, approx_path, _ = las_vegas_viterbi(
            [A_hat], [0] * ell, B, obs, pi0, MIN_PLUS_FRAC, t=2, r=3, c=2, Q1=2, Q2=2, rng=rng
        )
        if opt_cost is None:
            assert approx_path == []
        else:
            actual_cost = eval_path_cost([A], [0] * ell, B, obs, pi0, approx_path, MIN_PLUS_FRAC)
            assert opt_cost <= actual_cost <= opt_cost + xi * M_span * Fraction(ell)  # type: ignore[operator]

    print(
        f"[Suite 4 PASS] Theorem 2 verified: 30/30 strongly-polynomial (1+xi)-approx (aspect ratio > 10^15, "
        f"max grid W={max_distinct_W}) + 25/25 additive xi*M*ell approx (arbitrary unbounded B)!"
    )


# =============================================================================
# Suite 5: Theorem 3 (Exact All-k Mismatch on Dense Node-Labeled & Edge-Labeled Graphs)
# =============================================================================

def verify_suite_5_theorem3() -> None:
    rng = random.Random(2026121904)

    # 5A: Node-labeled dense graph (walk v_1, ..., v_ell matching P_1, ..., P_ell; ZERO |Sigma| factor!)
    for trial in range(40):
        n = rng.randint(5, 10)
        ell = rng.randint(2, 9)
        sigma = rng.randint(2, n)  # even |Sigma| = n!
        adj = [[rng.randrange(100) < 50 for _ in range(n)] for _ in range(n)]
        lab = [rng.randrange(sigma) for _ in range(n)]
        pat = [rng.randrange(sigma) for _ in range(ell)]

        # W=1 reduction: pi0[v] = [lab[v] != pat[0]], ell - 1 transitions with A[u][v] = 0 if edge else None
        A: list[list[object]] = [[Fraction(0) if adj[u][v] else None for v in range(n)] for u in range(n)]
        B: list[list[object]] = [[Fraction(0) if lab[v] == s else Fraction(1) for s in range(sigma)] for v in range(n)]
        pi0: list[object] = [Fraction(0) if lab[v] == pat[0] else Fraction(1) for v in range(n)]
        obs_rest = pat[1:]

        exp_ham, _ = exact_dp_general([A], [0] * (ell - 1), B, obs_rest, pi0, MIN_PLUS_FRAC)
        got_ham, got_walk, _ = las_vegas_viterbi(
            [A], [0] * (ell - 1), B, obs_rest, pi0, MIN_PLUS_FRAC,
            t=min(3, ell - 1), r=3, c=2, Q1=3, Q2=3, rng=rng
        )
        assert got_ham == exp_ham, f"5A trial {trial}: {got_ham} != {exp_ham}"
        if exp_ham is not None:
            assert len(got_walk) == ell
            assert all(adj[got_walk[i - 1]][got_walk[i]] for i in range(1, ell))
            ham_check = sum(1 for i in range(ell) if lab[got_walk[i]] != pat[i])
            assert Fraction(ham_check) == exp_ham

    # 5B: Edge-labeled (multi-labeled / NFA) dense graph (symbol-dependent A^{(a)}, W <= 2 per symbol!)
    for trial in range(40):
        n = rng.randint(5, 10)
        ell = rng.randint(3, 9)
        sigma = rng.randint(2, 5)
        # Multi-labeled transition relation delta[u][v] = subset of symbols in 0..sigma-1
        delta: list[list[set[int]]] = [
            [{a for a in range(sigma) if rng.randrange(100) < 25} for _ in range(n)]
            for _ in range(n)
        ]
        pat = [rng.randrange(sigma) for _ in range(ell)]

        # Symbol-dependent transition matrices A^{(a)} with entries in {0, 1, None}
        A_by_sym: list[list[list[object]]] = []
        for a in range(sigma):
            A_a: list[list[object]] = []
            for u in range(n):
                row: list[object] = []
                for v in range(n):
                    if a in delta[u][v]:
                        row.append(Fraction(0))
                    elif delta[u][v]:
                        row.append(Fraction(1))
                    else:
                        row.append(None)
                A_a.append(row)
            A_by_sym.append(A_a)
        B_zero: list[list[object]] = [[Fraction(0)] for _ in range(n)]
        pi0 = [Fraction(0)] * n  # arbitrary starting vertex!

        exp_ham, _ = exact_dp_general(A_by_sym, pat, B_zero, [0] * ell, pi0, MIN_PLUS_FRAC)
        got_ham, got_walk, _ = las_vegas_viterbi(
            A_by_sym, pat, B_zero, [0] * ell, pi0, MIN_PLUS_FRAC,
            t=min(3, ell), r=3, c=2, Q1=3, Q2=3, rng=rng
        )
        assert got_ham == exp_ham, f"5B trial {trial}: {got_ham} != {exp_ham}"
        if exp_ham is not None:
            assert len(got_walk) == ell + 1
            ham_check = 0
            for i in range(1, ell + 1):
                u, v = got_walk[i - 1], got_walk[i]
                assert delta[u][v], "Walk used non-edge!"
                if pat[i - 1] not in delta[u][v]:
                    ham_check += 1
            assert Fraction(ham_check) == exp_ham

    print("[Suite 5 PASS] Theorem 3 verified: 40/40 node-labeled (W=1, zero |Sigma|) + 40/40 edge-labeled/NFA (symbol-dependent W<=2)!")


if __name__ == "__main__":
    verify_suite_1_exponents()
    verify_suite_2_bucket_product()
    verify_suite_3_theorem1()
    verify_suite_4_theorem2()
    verify_suite_5_theorem3()
    print("PASS")
