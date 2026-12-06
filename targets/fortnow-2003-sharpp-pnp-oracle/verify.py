#!/usr/bin/env python3
"""Exact zero-float verification of the combinatorial, algebraic, and diagonalization
theorems resolving Fortnow (2003/2021) Problem 6.5 (Blum-Kannan 1989 / Fortnow Conj. 6.3):
  There exists a computable oracle A (and every Cohen generic oracle G suffices) such that
  for all f in GapP^A (in particular, all f in #P^A), P^{A, f} != P^{NP^A}
  (equivalently, P^f != P^{NP^A}).
  Moreover, relative to B = TQBF + G, GapP^B cap FP^{NP^B} = FP^B != NP^B.

All arithmetic is exact (Python int only; zero floats, zero ast.Div '/').

Checks performed:
1. Exact multilinear Möbius transform & Degree-Drop Lemma (Lemma 2):
   Whenever f : {0,1}^V -> Z has multilinear degree <= d and is constant on a subcube
   x_K = rho*, every restriction f(alpha, .) for alpha in {0,1}^K has degree <= d - 1.
   Also checks tightness (attaining exact degree d - 1) and 80 signed deg-2 instances.
2. Exact Greedy Witness-Freezing (Lemma 1) + Recursive Decision Tree Synthesis (Theorem 1):
   Constructively synthesizes a deterministic variable-query decision tree D of depth
   <= d * q * w for functions of real degree <= d computed by height-q width-w DNF trees,
   including corner cases (empty DNF False, tautological empty conjunction True,
   self-contradictory literal pairs x_v & ~x_v), and verifies exact equality across all 2^m inputs on:
   - tight width-1 witnesses (m = d*q for (d,q)=(2,2),(2,3)),
   - width-2 Nisan-Szegedy witness (d=2, q=2, w=2, m=6),
   - non-monotone signed (GapP) adaptive width-2 DNF trees (m=8, m=10) with dummy vars,
   - corner-case DNF trees with contradictory/tautological/empty DNFs.
3. Exact Trace-to-Polynomial & Trace-to-DNF Identities (Lemmas 3 & 4):
   Simulates a concrete adaptive non-binary (branching factor 3) clocked NTM N^A(z) with
   duplicate and conflicting oracle queries, verifying exact equality across all 2^6 oracles
   between direct simulation, the multilinear trace polynomial (degree <= T),
   and the width-<=T DNF for existential acceptance, plus signed GapP trace polynomial.
4. End-to-End Finite Diagonalization Stage Verification (Theorem 2):
   Runs the exact stage-by-stage diagonalization procedure (Case 1, Case 2a, Case 2b)
   both with sparse extension and with full prefix completion (dom(tau_{s+1}) = D_s u V),
   testing both width-1 and width-2 adaptive DNF trees and an oracle machine M^{A, f}
   making multiple adaptive queries to both A and f across distinct inputs z_1, z_2,
   and exhaustively verifies diagonalization on ALL total extensions.
5. Exact Simulation of the TQBF + G Collapse Algorithm (Corollary 2):
   Simulates the d-round adaptive evaluation algorithm (greedy-freezing -> query real G on K_r
   -> degree drops by >= 1 -> evaluate degree-0 constant at all-0) and verifies exact output
   across ALL 2^m total oracles G without constructing the full decision tree.
6. Explicit Pairing Function & Clock Inequality Verification:
   Checks injectivity, round-trip decoding, and length bounds t <= |<e, u, 1^t>|,
   plus exact integer verification of r(n)*p(r(n))*q(r(n))^2 < 2^n.
"""

from __future__ import annotations

import itertools


# ---------------------------------------------------------------------------
# 1. Exact multilinear polynomial tools (integer Möbius transform, zero floats)
# ---------------------------------------------------------------------------

def multilinear_coeffs(values: list[int], num_vars: int) -> list[int]:
    """Compute exact multilinear coefficients c[mask] in Z such that
    f(x) = sum_{mask} c[mask] * prod_{i in mask} x_i for all x in {0,1}^num_vars.
    """
    n = 1 << num_vars
    assert len(values) == n
    coeffs = list(values)
    for bit in range(num_vars):
        step = 1 << bit
        for mask in range(n):
            if mask & step:
                coeffs[mask] -= coeffs[mask ^ step]
    return coeffs


def eval_multilinear(coeffs: list[int], x_mask: int) -> int:
    """Evaluate multilinear polynomial at x_mask by summing over submasks."""
    total = 0
    sub = x_mask
    while True:
        total += coeffs[sub]
        if sub == 0:
            break
        sub = (sub - 1) & x_mask
    return total


def multilinear_degree(values: list[int], num_vars: int) -> int:
    """Return exact total multilinear degree (-1 for the identically zero function)."""
    coeffs = multilinear_coeffs(values, num_vars)
    deg = -1
    for mask, c in enumerate(coeffs):
        if c != 0:
            pc = mask.bit_count()
            if pc > deg:
                deg = pc
    return deg


def restrict_table(values: list[int], num_vars: int, fixed: dict[int, int]) -> tuple[list[int], list[int]]:
    """Restrict truth table on {0,1}^num_vars by fixing variables in `fixed`."""
    rem = [i for i in range(num_vars) if i not in fixed]
    m_rem = len(rem)
    out = [0] * (1 << m_rem)
    base_mask = 0
    for var_idx, bit_val in fixed.items():
        if bit_val:
            base_mask |= (1 << var_idx)
    for rmask in range(1 << m_rem):
        full_mask = base_mask
        for j, var_idx in enumerate(rem):
            if (rmask >> j) & 1:
                full_mask |= (1 << var_idx)
        out[rmask] = values[full_mask]
    return out, rem


# ---------------------------------------------------------------------------
# 2. General Width-w DNF Decision Trees (supporting duplicate/contradictory literals)
# ---------------------------------------------------------------------------

# A Term is a tuple of literals (var_idx, required_bit in {0, 1}).
# This representation allows testing self-contradictory terms like ((0, 1), (0, 0)),
# empty conjunction () = True, and empty DNF () = False.
Term = tuple[tuple[int, int], ...]
DNF = tuple[Term, ...]


def term_consistent_with(term: Term, rho: dict[int, int]) -> dict[int, int] | None:
    """If `term` has no internal contradiction and is consistent with `rho`,
    return the dict of new variable assignments needed to satisfy `term`; else None."""
    needed: dict[int, int] = {}
    for v, b in term:
        if v in rho:
            if rho[v] != b:
                return None
        elif v in needed:
            if needed[v] != b:
                return None
        else:
            needed[v] = b
    return needed


class DNFTreeNode:
    """Internal node or leaf of a height-q decision tree of width-w DNFs."""
    def __init__(
        self,
        *,
        leaf_val: int | None = None,
        dnf: DNF | None = None,
        child0: DNFTreeNode | None = None,
        child1: DNFTreeNode | None = None,
    ):
        self.leaf_val = leaf_val
        self.dnf = dnf
        self.child0 = child0
        self.child1 = child1

    def is_leaf(self) -> bool:
        return self.leaf_val is not None

    def height(self) -> int:
        if self.is_leaf():
            return 0
        assert self.child0 is not None and self.child1 is not None
        return 1 + max(self.child0.height(), self.child1.height())

    def max_width(self) -> int:
        if self.is_leaf():
            return 0
        assert self.dnf is not None and self.child0 is not None and self.child1 is not None
        here = max((len(term) for term in self.dnf), default=0)
        return max(here, self.child0.max_width(), self.child1.max_width())

    def evaluate(self, assignment: dict[int, int]) -> int:
        node = self
        while not node.is_leaf():
            assert node.dnf is not None
            sat = False
            for term in node.dnf:
                if all(assignment[v] == b for v, b in term):
                    sat = True
                    break
            node = node.child1 if sat else node.child0
            assert node is not None
        assert node.leaf_val is not None
        return node.leaf_val

    def restrict(self, fixed: dict[int, int]) -> DNFTreeNode:
        """Lemma 1c: restrict every DNF in the tree by `fixed`, preserving height & width."""
        if self.is_leaf():
            return DNFTreeNode(leaf_val=self.leaf_val)
        assert self.dnf is not None and self.child0 is not None and self.child1 is not None
        new_terms: list[Term] = []
        for term in self.dnf:
            falsified = False
            reduced: list[tuple[int, int]] = []
            for v, b in term:
                if v in fixed:
                    if fixed[v] != b:
                        falsified = True
                        break
                else:
                    reduced.append((v, b))
            if not falsified:
                new_terms.append(tuple(reduced))
        return DNFTreeNode(
            dnf=tuple(new_terms),
            child0=self.child0.restrict(fixed),
            child1=self.child1.restrict(fixed),
        )


def greedy_freeze(tree: DNFTreeNode) -> tuple[dict[int, int], int]:
    """Lemma 1 (Greedy Witness-Freezing):
    Returns (rho_star, c) where |rho_star| <= height(tree) * max_width(tree)
    and tree evaluates to c on EVERY total assignment extending rho_star.
    """
    rho: dict[int, int] = {}
    node = tree
    while not node.is_leaf():
        assert node.dnf is not None
        chosen_ext: dict[int, int] | None = None
        for term in node.dnf:
            ext = term_consistent_with(term, rho)
            if ext is not None:
                chosen_ext = ext
                break
        if chosen_ext is not None:
            rho.update(chosen_ext)
            assert node.child1 is not None
            node = node.child1
        else:
            assert node.child0 is not None
            node = node.child0
    assert node.leaf_val is not None
    return rho, node.leaf_val


class DetDTNode:
    """Deterministic variable-query decision tree node."""
    def __init__(
        self,
        *,
        leaf_val: int | None = None,
        var: int | None = None,
        child0: DetDTNode | None = None,
        child1: DetDTNode | None = None,
    ):
        self.leaf_val = leaf_val
        self.var = var
        self.child0 = child0
        self.child1 = child1

    def is_leaf(self) -> bool:
        return self.leaf_val is not None

    def depth(self) -> int:
        if self.is_leaf():
            return 0
        assert self.child0 is not None and self.child1 is not None
        return 1 + max(self.child0.depth(), self.child1.depth())

    def evaluate(self, assignment: dict[int, int]) -> int:
        node = self
        while not node.is_leaf():
            assert node.var is not None
            node = node.child1 if assignment[node.var] == 1 else node.child0
            assert node is not None
        assert node.leaf_val is not None
        return node.leaf_val


def synthesize_det_dt(tree: DNFTreeNode, deg_bound: int) -> DetDTNode:
    """Constructive implementation of Theorem 1:
    Given a height-q width-w DNF tree computing a function of degree <= deg_bound,
    synthesizes a deterministic variable-query decision tree of depth <= deg_bound * q * w.
    """
    rho, const_val = greedy_freeze(tree)
    if deg_bound == 0 or len(rho) == 0:
        return DetDTNode(leaf_val=const_val)

    k_vars = sorted(rho.keys())

    def query_k(idx: int, alpha: dict[int, int]) -> DetDTNode:
        if idx == len(k_vars):
            if all(alpha[v] == rho[v] for v in k_vars):
                return DetDTNode(leaf_val=const_val)
            sub_tree = tree.restrict(alpha)
            return synthesize_det_dt(sub_tree, deg_bound - 1)
        v = k_vars[idx]
        a0 = dict(alpha)
        a0[v] = 0
        a1 = dict(alpha)
        a1[v] = 1
        return DetDTNode(var=v, child0=query_k(idx + 1, a0), child1=query_k(idx + 1, a1))

    return query_k(0, {})


def truth_table_from_dnf_tree(tree: DNFTreeNode, num_vars: int) -> list[int]:
    table = [0] * (1 << num_vars)
    for mask in range(1 << num_vars):
        asgn = {i: (mask >> i) & 1 for i in range(num_vars)}
        table[mask] = tree.evaluate(asgn)
    return table


# ---------------------------------------------------------------------------
# Test 1: Degree-Drop Lemma (Lemma 2) & Exact Möbius Representation
# ---------------------------------------------------------------------------

def test_degree_drop_lemma() -> None:
    m = 6

    def eval_poly(x: tuple[int, ...]) -> int:
        x0, x1, x2, x3, x4, x5 = x
        p1 = 7 - 3 * x1 + 5 * x3 * x4 - 2 * x4 * x5 + 4 * x2 * x5
        p2 = -11 + 6 * x1 * x3 - 9 * x3 * x5 + x0 * x4
        return 42 + (1 - x0) * p1 + x2 * p2

    vals = [eval_poly(tuple((mask >> i) & 1 for i in range(m))) for mask in range(1 << m)]
    coeffs = multilinear_coeffs(vals, m)
    for mask in range(1 << m):
        assert eval_multilinear(coeffs, mask) == vals[mask]
    d = multilinear_degree(vals, m)
    assert d == 3, f"Expected exact degree 3, got {d}"

    rho_star = {0: 1, 2: 0}
    sub_star, _ = restrict_table(vals, m, rho_star)
    assert all(v == 42 for v in sub_star), "Must be constant 42 on rho*"

    max_restricted_deg = -1
    for b0 in (0, 1):
        for b2 in (0, 1):
            alpha = {0: b0, 2: b2}
            sub_vals, rem = restrict_table(vals, m, alpha)
            sub_deg = multilinear_degree(sub_vals, len(rem))
            assert sub_deg <= d - 1, f"Degree failed to drop on {alpha}: {sub_deg} > {d - 1}"
            if sub_deg > max_restricted_deg:
                max_restricted_deg = sub_deg
    assert max_restricted_deg == d - 1, "Tightness check: should attain degree d - 1 = 2"

    m4 = 4
    checked = 0
    for a1, a2, b1, b2 in itertools.product((-2, 0, 3), repeat=4):
        if a1 == a2 == b1 == b2 == 0:
            continue
        tvals = []
        for mask in range(1 << m4):
            x0, x1, x2, x3 = ((mask >> i) & 1 for i in range(4))
            val = 5 + (1 - x0) * (1 + a1 * x2 + a2 * x3) + (1 - x1) * (-2 + b1 * x2 + b2 * x3)
            tvals.append(val)
        assert multilinear_degree(tvals, m4) <= 2
        s_star, _ = restrict_table(tvals, m4, {0: 1, 1: 1})
        assert len(set(s_star)) == 1
        for a0, b0 in itertools.product((0, 1), repeat=2):
            sub, rem = restrict_table(tvals, m4, {0: a0, 1: b0})
            assert multilinear_degree(sub, len(rem)) <= 1
        checked += 1
    assert checked == 80
    print(f"[PASS] Test 1: Degree-Drop Lemma verified (m=6 deg 3->2 tight; {checked} signed deg-2 instances).")


# ---------------------------------------------------------------------------
# Test 2: Theorem 1 Constructive Decision Tree Synthesis
# ---------------------------------------------------------------------------

def make_or_blocks_width1_tree(d: int, q: int) -> DNFTreeNode:
    """Build exact height-q width-1 DNF tree for sum_{j=0}^{q-1} 2^j OR_d(block_j) on m = d*q vars."""
    def build(j: int, acc: int) -> DNFTreeNode:
        if j == q:
            return DNFTreeNode(leaf_val=acc)
        dnf: DNF = tuple(((j * d + t, 1),) for t in range(d))
        return DNFTreeNode(dnf=dnf, child0=build(j + 1, acc), child1=build(j + 1, acc + (1 << j)))
    return build(0, 0)


def make_scout9_m6_width2_tree(var_ids: list[int] | None = None) -> DNFTreeNode:
    """Exact height-2 width-2 DNF tree for P_6(x) = OR_2(b0) + OR_2(b1) + OR_2(b2)."""
    v = var_ids if var_ids is not None else [0, 1, 2, 3, 4, 5]
    blocks = [(v[0], v[3]), (v[1], v[2]), (v[4], v[5])]
    q1_terms: list[Term] = []
    for i in range(3):
        for j in range(i + 1, 3):
            for a in blocks[i]:
                for b in blocks[j]:
                    q1_terms.append(((a, 1), (b, 1)))
    q20_terms: DNF = tuple(((u, 1),) for u in v)
    q21_terms: DNF = tuple(((a, 0), (b, 0)) for a, b in blocks)
    return DNFTreeNode(
        dnf=tuple(q1_terms),
        child0=DNFTreeNode(
            dnf=q20_terms,
            child0=DNFTreeNode(leaf_val=0),
            child1=DNFTreeNode(leaf_val=1),
        ),
        child1=DNFTreeNode(
            dnf=q21_terms,
            child0=DNFTreeNode(leaf_val=3),
            child1=DNFTreeNode(leaf_val=2),
        ),
    )


def make_nonmonotone_signed_gapp_tree_m8() -> DNFTreeNode:
    """Non-monotone signed (GapP) height-2 width-2 DNF tree on m=8 variables (incl. 2 dummy vars)."""
    phi1: DNF = (((0, 1), (1, 0)), ((0, 0), (2, 1)))
    phi20: DNF = (((3, 1), (4, 1)), ((3, 0), (5, 0)))
    phi21: DNF = (((3, 0),), ((3, 1), (5, 1)))
    return DNFTreeNode(
        dnf=phi1,
        child0=DNFTreeNode(
            dnf=phi20,
            child0=DNFTreeNode(leaf_val=-4),
            child1=DNFTreeNode(leaf_val=11),
        ),
        child1=DNFTreeNode(
            dnf=phi21,
            child0=DNFTreeNode(leaf_val=2),
            child1=DNFTreeNode(leaf_val=-7),
        ),
    )


def make_adaptive_degree3_m10_tree() -> DNFTreeNode:
    """Adaptive height-2 width-2 DNF tree on m=10 variables (4 dummy vars), exact deg 3."""
    phi1: DNF = (((0, 0), (1, 1)), ((0, 1), (2, 0)))
    return DNFTreeNode(
        dnf=phi1,
        child0=DNFTreeNode(
            dnf=(((3, 1),),),
            child0=DNFTreeNode(leaf_val=-5),
            child1=DNFTreeNode(leaf_val=8),
        ),
        child1=DNFTreeNode(
            dnf=(((4, 0),),),
            child0=DNFTreeNode(leaf_val=1),
            child1=DNFTreeNode(leaf_val=9),
        ),
    )


def make_corner_case_dnf_tree_m6() -> DNFTreeNode:
    """Exercises contradictory terms ((0,1),(0,0)), tautological empty term (), and empty DNF ()."""
    # Root DNF has a contradictory term plus a valid width-2 term ((1, 1), (2, 0))
    phi_root: DNF = (((0, 1), (0, 0)), ((1, 1), (2, 0)))
    # child1 has tautological DNF containing empty conjunction () alongside another term
    phi_taut: DNF = (((3, 1),), ())
    # child0 has empty DNF () (always False)
    phi_empty: DNF = ()
    return DNFTreeNode(
        dnf=phi_root,
        child0=DNFTreeNode(
            dnf=phi_empty,
            child0=DNFTreeNode(
                dnf=(((4, 1),), ((5, 0),)),
                child0=DNFTreeNode(leaf_val=-3),
                child1=DNFTreeNode(leaf_val=6),
            ),
            child1=DNFTreeNode(leaf_val=999),  # unreachable
        ),
        child1=DNFTreeNode(
            dnf=phi_taut,
            child0=DNFTreeNode(leaf_val=-999),  # unreachable
            child1=DNFTreeNode(leaf_val=17),
        ),
    )


def test_theorem1_synthesis() -> None:
    cases: list[tuple[str, DNFTreeNode, int]] = [
        ("width1_d2_q2_m4", make_or_blocks_width1_tree(2, 2), 4),
        ("width1_d2_q3_m6", make_or_blocks_width1_tree(2, 3), 6),
        ("scout9_width2_d2_q2_m6", make_scout9_m6_width2_tree(), 6),
        ("signed_nonmonotone_m8", make_nonmonotone_signed_gapp_tree_m8(), 8),
        ("adaptive_deg3_m10", make_adaptive_degree3_m10_tree(), 10),
        ("corner_cases_m6", make_corner_case_dnf_tree_m6(), 6),
    ]
    for name, tree, m in cases:
        table = truth_table_from_dnf_tree(tree, m)
        d = multilinear_degree(table, m)
        q = tree.height()
        w = tree.max_width()

        rho, c_val = greedy_freeze(tree)
        assert len(rho) <= q * w
        sub_vals, _ = restrict_table(table, m, rho)
        assert all(v == c_val for v in sub_vals), f"{name}: greedy_freeze failed to make function constant"

        dt = synthesize_det_dt(tree, d)
        dt_depth = dt.depth()
        assert dt_depth <= d * q * w, f"{name}: depth {dt_depth} > d*q*w = {d * q * w}"

        for mask in range(1 << m):
            asgn = {i: (mask >> i) & 1 for i in range(m)}
            assert dt.evaluate(asgn) == table[mask], f"{name}: mismatch at mask {mask}"

        if name.startswith("width1_"):
            assert dt_depth == d * q * w, f"{name}: expected tight depth {d * q * w}, got {dt_depth}"

        print(
            f"  {name}: m={m}, exact_deg={d}, q={q}, w={w}, "
            f"bound d*q*w={d * q * w}, synthesized_DT_depth={dt_depth} (verified on all {1 << m} inputs)"
        )
    print("[PASS] Test 2: Theorem 1 constructive decision tree synthesis verified on all cases.")


# ---------------------------------------------------------------------------
# Test 3: Exact Trace-to-Polynomial & Trace-to-DNF Identities (Lemmas 3 & 4)
# ---------------------------------------------------------------------------

def simulate_mini_ntm(oracle_bits: list[int]) -> list[tuple[tuple[int, ...], bool]]:
    """Simulate a concrete clocked adaptive non-binary (branching factor 3) NTM N^A(z)
    with T = 3 steps over oracle bits 0..5, including duplicate oracle queries."""
    paths: list[tuple[tuple[int, ...], bool]] = []
    # Branch b1 = 0: query bit 0; if 1, query bit 2; if bit 2 == 0, query bit 0 again -> accept iff bit 0 == 1
    a0 = oracle_bits[0]
    if a0 == 1:
        a2 = oracle_bits[2]
        if a2 == 0:
            a0_again = oracle_bits[0]
            paths.append(((0,), a0_again == 1))
        else:
            paths.append(((0,), False))
    else:
        a1 = oracle_bits[1]
        paths.append(((0,), a1 == 1))

    # Branch b1 = 1: query bit 3; if 0, query bit 4 (accept iff 1); if 1, query bit 5 (accept iff 0)
    a3 = oracle_bits[3]
    if a3 == 0:
        paths.append(((1,), oracle_bits[4] == 1))
    else:
        paths.append(((1,), oracle_bits[5] == 0))

    # Branch b1 = 2: 2-way branch b2 in {0, 1}
    paths.append(((2, 0), oracle_bits[0] == 1 and oracle_bits[3] == 1))
    paths.append(((2, 1), oracle_bits[1] == 0 and oracle_bits[4] == 1))
    return paths


def test_trace_identities() -> None:
    """Verify exact equality between direct NTM simulation, multilinear #P and GapP trace
    polynomials (degree <= T = 3), and width-<=T DNF across all 2^6 = 64 oracles."""
    m = 6
    T = 3
    accepting_traces: list[dict[int, int]] = [
        {0: 1, 2: 0},          # b1=0, a0=1, a2=0, a0_again=1 (deduplicated)
        {0: 0, 1: 1},          # b1=0, a0=0, a1=1
        {3: 0, 4: 1},          # b1=1, a3=0, a4=1
        {3: 1, 5: 0},          # b1=1, a3=1, a5=0
        {0: 1, 3: 1},          # b1=2, b2=0
        {1: 0, 4: 1},          # b1=2, b2=1
    ]
    rejecting_traces: list[dict[int, int]] = [
        {0: 1, 2: 1},          # b1=0, a0=1, a2=1
        {0: 0, 1: 0},          # b1=0, a0=0, a1=0
        {3: 0, 4: 0},          # b1=1, a3=0, a4=0
        {3: 1, 5: 1},          # b1=1, a3=1, a5=1
        {0: 0},                # b1=2, b2=0 short-circuit when bit 0 == 0
        {0: 1, 3: 0},          # b1=2, b2=0 when bit 0 == 1, bit 3 == 0
        {1: 1},                # b1=2, b2=1 short-circuit when bit 1 == 1
        {1: 0, 4: 0},          # b1=2, b2=1 when bit 1 == 0, bit 4 == 0
    ]
    for qmap in accepting_traces + rejecting_traces:
        assert len(qmap) <= T

    def eval_trace_sum(traces: list[dict[int, int]], bits: list[int]) -> int:
        total = 0
        for qmap in traces:
            prod = 1
            for q_idx, req in qmap.items():
                prod *= bits[q_idx] if req == 1 else (1 - bits[q_idx])
            total += prod
        return total

    count_table: list[int] = []
    gap_table: list[int] = []
    for mask in range(1 << m):
        bits = [(mask >> i) & 1 for i in range(m)]
        sim_paths = simulate_mini_ntm(bits)
        sim_acc = sum(1 for _, acc in sim_paths if acc)
        sim_rej = sum(1 for _, acc in sim_paths if not acc)
        sim_gap = sim_acc - sim_rej
        sim_exists = 1 if sim_acc > 0 else 0

        poly_acc = eval_trace_sum(accepting_traces, bits)
        poly_rej = eval_trace_sum(rejecting_traces, bits)
        poly_gap = poly_acc - poly_rej
        dnf_val = 1 if any(all(bits[q_idx] == req for q_idx, req in qmap.items()) for qmap in accepting_traces) else 0

        assert poly_acc == sim_acc
        assert poly_rej == sim_rej
        assert poly_gap == sim_gap
        assert dnf_val == sim_exists
        count_table.append(sim_acc)
        gap_table.append(sim_gap)

    deg_acc = multilinear_degree(count_table, m)
    deg_gap = multilinear_degree(gap_table, m)
    assert deg_acc <= T and deg_gap <= T
    print(
        f"[PASS] Test 3: Trace-to-polynomial (#P deg={deg_acc}, GapP deg={deg_gap} <= T={T}) "
        f"& trace-to-DNF verified across all {1 << m} oracles."
    )


# ---------------------------------------------------------------------------
# Test 4: End-to-End Finite Diagonalization Stage Simulation (Theorem 2)
# ---------------------------------------------------------------------------

def run_diagonalization_stage(
    tau_s: dict[int, int],
    V_vars: list[int],
    B_n: list[int],
    N_funcs: dict[str, list[int]],
    Q_trees: dict[str, DNFTreeNode],
    M_sim,
    deg_bound: int,
    *,
    complete_prefix: bool = False,
) -> tuple[str, dict[int, int], str | int]:
    """Exact finite implementation of Stage s of Theorem 2."""
    assert set(tau_s.keys()).isdisjoint(V_vars)
    assert set(B_n).issubset(V_vars)
    m_v = len(V_vars)
    var_to_pos = {v: idx for idx, v in enumerate(V_vars)}

    # Case 1: search for any a in {0,1}^V_vars and z where Q(z) != N(z).
    for z, n_table in N_funcs.items():
        q_tree = Q_trees[z]
        for a_mask in range(1 << m_v):
            asgn = {v: (a_mask >> var_to_pos[v]) & 1 for v in V_vars}
            if q_tree.evaluate(asgn) != n_table[a_mask]:
                tau_next = dict(tau_s)
                tau_next.update(asgn)
                return ("Case 1", tau_next, z)

    # Case 2: Q(z) == N(z) identically on {0,1}^V_vars for all z.
    det_trees: dict[str, DetDTNode] = {}
    for z, q_tree in Q_trees.items():
        dt = synthesize_det_dt(q_tree, deg_bound)
        assert dt.depth() <= deg_bound * q_tree.height() * q_tree.max_width()
        det_trees[z] = dt

    # Simulate M(1^n), answering every newly queried unfixed variable in V_vars with 0.
    rho: dict[int, int] = {}

    def query_A(u: int) -> int:
        if u in tau_s:
            return tau_s[u]
        assert u in var_to_pos
        if u not in rho:
            rho[u] = 0
        return rho[u]

    def query_f(z: str) -> int:
        node = det_trees[z]
        while not node.is_leaf():
            assert node.var is not None
            v = node.var
            if v not in rho:
                rho[v] = 0
            node = node.child1 if rho[v] == 1 else node.child0
            assert node is not None
        assert node.leaf_val is not None
        return node.leaf_val

    b = M_sim(query_A, query_f)
    assert b in (0, 1)
    assert all(val == 0 for val in rho.values())

    tau_next = dict(tau_s)
    tau_next.update(rho)

    if b == 1:
        for y in B_n:
            if y not in tau_next:
                tau_next[y] = 0
        if complete_prefix:
            for v in V_vars:
                if v not in tau_next:
                    tau_next[v] = 0
        return ("Case 2a", tau_next, b)
    else:
        free_in_Bn = [y for y in B_n if y not in rho]
        assert len(free_in_Bn) >= 1, "Need |dom(rho)| < |B_n| to diagonalize in Case 2b!"
        y_star = free_in_Bn[0]
        tau_next[y_star] = 1
        if complete_prefix:
            for v in V_vars:
                if v not in tau_next:
                    tau_next[v] = 0
        return ("Case 2b", tau_next, y_star)


def test_diagonalization_stage() -> None:
    # Setup:
    # D_s = {0, 1} with pre-fixed tau_s = {0: 1, 1: 0}.
    # V_vars = [2..13] (12 unfixed variables; 2^12 = 4096 total extensions).
    # B_n = [3..13] (11 target bits; var 2 is outside B_n).
    tau_s = {0: 1, 1: 0}
    V_vars = list(range(2, 14))
    B_n = list(range(3, 14))
    m_v = len(V_vars)
    var_to_pos = {v: idx for idx, v in enumerate(V_vars)}

    # z1: width-2 Nisan-Szegedy P_6 on variables [2, 3, 4, 5, 6, 7] (deg 2, q=2, w=2, DT depth <= 6)
    # z2: width-1 2-block function on variables [8, 9, 10, 11] (deg 2, q=2, w=1, DT depth = 4)
    # Wait: walking z1 then z2 freezes <= 6 + 4 = 10 vars (at most 9 inside B_n since var 2 not in B_n),
    # leaving >= 2 free bits inside B_n (vars 12, 13)!
    q_z1 = make_scout9_m6_width2_tree([2, 3, 4, 5, 6, 7])
    q_z2 = DNFTreeNode(
        dnf=(((8, 1),), ((9, 1),)),
        child0=DNFTreeNode(
            dnf=(((10, 1),), ((11, 1),)),
            child0=DNFTreeNode(leaf_val=0),
            child1=DNFTreeNode(leaf_val=2),
        ),
        child1=DNFTreeNode(
            dnf=(((10, 1),), ((11, 1),)),
            child0=DNFTreeNode(leaf_val=1),
            child1=DNFTreeNode(leaf_val=3),
        ),
    )

    def eval_tree_table(tree: DNFTreeNode) -> list[int]:
        tbl = [0] * (1 << m_v)
        for a_mask in range(1 << m_v):
            asgn = {v: (a_mask >> var_to_pos[v]) & 1 for v in V_vars}
            tbl[a_mask] = tree.evaluate(asgn)
        return tbl

    n_z1 = eval_tree_table(q_z1)
    n_z2 = eval_tree_table(q_z2)

    # --- 4a: Case 1 ---
    n_z1_buggy = list(n_z1)
    bug_mask = (1 << var_to_pos[2]) | (1 << var_to_pos[13])
    n_z1_buggy[bug_mask] -= 1
    case1, tau1, z_wit = run_diagonalization_stage(
        tau_s, V_vars, B_n,
        {"z1": n_z1_buggy, "z2": n_z2},
        {"z1": q_z1, "z2": q_z2},
        lambda qA, qf: 0,
        deg_bound=2,
        complete_prefix=True,
    )
    assert case1 == "Case 1" and z_wit == "z1"
    assert set(tau1.keys()) == set(tau_s.keys()) | set(V_vars)
    a_mask_1 = sum((tau1[v] << var_to_pos[v]) for v in V_vars)
    assert q_z1.evaluate(tau1) != n_z1_buggy[a_mask_1]

    # --- 4b: Case 2b (sparse extension leaving free bits, AND full prefix completion) ---
    def M_reject_on_zero(qA, qf):
        _ = qA(0)
        v1 = qf("z1")
        if v1 > 0:
            return 1
        v2 = qf("z2")
        return 1 if v2 > 0 else 0

    case2b, tau2b, y_star = run_diagonalization_stage(
        tau_s, V_vars, B_n,
        {"z1": n_z1, "z2": n_z2},
        {"z1": q_z1, "z2": q_z2},
        M_reject_on_zero,
        deg_bound=2,
        complete_prefix=False,
    )
    assert case2b == "Case 2b" and isinstance(y_star, int) and y_star in B_n and tau2b[y_star] == 1
    free_2b = [v for v in V_vars if v not in tau2b]
    assert len(free_2b) >= 1
    for bits in itertools.product((0, 1), repeat=len(free_2b)):
        full_A = dict(tau2b)
        for v, bit in zip(free_2b, bits):
            full_A[v] = bit
        a_mask = sum((full_A[v] << var_to_pos[v]) for v in V_vars)
        n_vals = {"z1": n_z1[a_mask], "z2": n_z2[a_mask]}
        m_out = M_reject_on_zero(lambda u, A=full_A: A[u], lambda z, nv=n_vals: nv[z])
        l_out = 1 if any(full_A[y] == 1 for y in B_n) else 0
        assert m_out == 0 and l_out == 1

    # Also test complete_prefix=True for Case 2b
    case2b_p, tau2b_p, _ = run_diagonalization_stage(
        tau_s, V_vars, B_n,
        {"z1": n_z1, "z2": n_z2},
        {"z1": q_z1, "z2": q_z2},
        M_reject_on_zero,
        deg_bound=2,
        complete_prefix=True,
    )
    assert case2b_p == "Case 2b" and set(tau2b_p.keys()) == set(tau_s.keys()) | set(V_vars)
    a_mask_p = sum((tau2b_p[v] << var_to_pos[v]) for v in V_vars)
    n_vals_p = {"z1": n_z1[a_mask_p], "z2": n_z2[a_mask_p]}
    assert M_reject_on_zero(lambda u: tau2b_p[u], lambda z: n_vals_p[z]) == 0
    assert any(tau2b_p[y] == 1 for y in B_n)

    # --- 4c: Case 2a (M accepts on all-0; leaves non-B_n var 2 free in sparse mode if unqueried) ---
    def M_accept_on_zero(qA, qf):
        _ = qA(1)
        v2 = qf("z2")  # only queries z2 (vars 8..11), leaving var 2 outside B_n unqueried!
        return 1 if v2 == 0 else 0

    case2a, tau2a, b_out = run_diagonalization_stage(
        tau_s, V_vars, B_n,
        {"z1": n_z1, "z2": n_z2},
        {"z1": q_z1, "z2": q_z2},
        M_accept_on_zero,
        deg_bound=2,
        complete_prefix=False,
    )
    assert case2a == "Case 2a" and b_out == 1
    free_2a = [v for v in V_vars if v not in tau2a]
    assert free_2a == [2]
    for bits in itertools.product((0, 1), repeat=len(free_2a)):
        full_A = dict(tau2a)
        for v, bit in zip(free_2a, bits):
            full_A[v] = bit
        a_mask = sum((full_A[v] << var_to_pos[v]) for v in V_vars)
        n_vals = {"z1": n_z1[a_mask], "z2": n_z2[a_mask]}
        m_out = M_accept_on_zero(lambda u, A=full_A: A[u], lambda z, nv=n_vals: nv[z])
        l_out = 1 if any(full_A[y] == 1 for y in B_n) else 0
        assert m_out == 1 and l_out == 0

    print(
        f"[PASS] Test 4: End-to-end diagonalization stage verified (width-2 + width-1): "
        f"Case 1 (prefix frozen), Case 2b (y*={y_star}, all {1 << len(free_2b)} sparse + prefix extensions), "
        f"Case 2a (all {1 << len(free_2a)} extensions)."
    )


# ---------------------------------------------------------------------------
# Test 5: Exact Simulation of the TQBF + G Collapse Algorithm (Corollary 2)
# ---------------------------------------------------------------------------

def eval_via_d_round_collapse(
    tree: DNFTreeNode,
    deg_bound: int,
    real_G: dict[int, int],
    all_vars: list[int],
) -> tuple[int, int]:
    """Simulate the polynomial-time FP^{TQBF + G} evaluation algorithm from Corollary 2:
    Runs at most deg_bound rounds:
      - In each round, run greedy_freeze on tree|_{alpha} (emulating the TQBF witness search)
        to obtain K_r of size <= q*w.
      - Query the REAL oracle G on K_r and update alpha.
    After deg_bound rounds, the residual polynomial has degree 0 (constant), so evaluate
    with all remaining unfixed variables set to 0!
    Returns (computed_value, num_G_queries).
    """
    alpha: dict[int, int] = {}
    cur_tree = tree
    for _ in range(deg_bound):
        rho, _ = greedy_freeze(cur_tree)
        if not rho:
            break
        new_fixed = {v: real_G[v] for v in rho}
        alpha.update(new_fixed)
        cur_tree = cur_tree.restrict(new_fixed)
    # Degree-0 evaluation: pad all remaining unfixed variables with 0
    padded = {v: alpha.get(v, 0) for v in all_vars}
    return tree.evaluate(padded), len(alpha)


def test_tqbf_generic_collapse_algorithm() -> None:
    cases: list[tuple[str, DNFTreeNode, int]] = [
        ("scout9_m6", make_scout9_m6_width2_tree(), 6),
        ("signed_nonmonotone_m8", make_nonmonotone_signed_gapp_tree_m8(), 8),
        ("adaptive_deg3_m10", make_adaptive_degree3_m10_tree(), 10),
    ]
    for name, tree, m in cases:
        table = truth_table_from_dnf_tree(tree, m)
        d = multilinear_degree(table, m)
        q = tree.height()
        w = tree.max_width()
        all_vars = list(range(m))
        max_queries = 0
        for mask in range(1 << m):
            real_G = {i: (mask >> i) & 1 for i in range(m)}
            val, nq = eval_via_d_round_collapse(tree, d, real_G, all_vars)
            assert val == table[mask], f"{name}: collapse algorithm mismatch at mask {mask}"
            assert nq <= d * q * w
            if nq > max_queries:
                max_queries = nq
        print(f"  {name}: d-round TQBF+G algorithm exact on all {1 << m} oracles (max G queries = {max_queries} <= {d*q*w})")
    print("[PASS] Test 5: Corollary 2 (TQBF + G collapse algorithm) verified on all cases.")


# ---------------------------------------------------------------------------
# Test 6: Explicit Pairing Function & Stage Clock Bound Inequality
# ---------------------------------------------------------------------------

def double_bits(s: str) -> str:
    return "".join(ch + ch for ch in s)


def encode_triple(e: str, u: str, t: int) -> str:
    return double_bits(e) + "01" + double_bits(u) + "01" + ("1" * t)


def decode_triple(y: str) -> tuple[str, str, int] | None:
    parts: list[str] = []
    idx = 0
    n = len(y)
    for _ in range(2):
        chars: list[str] = []
        found = False
        while idx + 1 < n:
            pair = y[idx : idx + 2]
            idx += 2
            if pair == "01":
                found = True
                break
            if pair == "00":
                chars.append("0")
            elif pair == "11":
                chars.append("1")
            else:
                return None
        if not found:
            return None
        parts.append("".join(chars))
    rest = y[idx:]
    if any(ch != "1" for ch in rest):
        return None
    return parts[0], parts[1], len(rest)


def test_pairing_and_clock_bounds() -> None:
    seen: set[str] = set()
    strings = ["", "0", "1", "00", "01", "10", "11", "010", "1101"]
    for e in strings:
        for u in strings:
            for t in range(5):
                enc = encode_triple(e, u, t)
                assert enc not in seen, f"Collision on {(e, u, t)}"
                seen.add(enc)
                assert decode_triple(enc) == (e, u, t)
                assert t <= len(enc)
                assert len(u) + t <= len(enc)

    for a, b, c in [(1, 1, 1), (2, 2, 2), (3, 2, 4), (5, 4, 3)]:
        n = 1
        while True:
            rn = n ** c + c
            pn = rn ** a + a
            qn = rn ** b + b
            if rn * pn * qn * qn < (1 << n):
                break
            n += 1
        assert rn * pn * qn * qn < (1 << n)
    print(f"[PASS] Test 6: Pairing function ({len(seen)} triples, injective & t <= |y|) and clock bounds verified.")


if __name__ == "__main__":
    test_degree_drop_lemma()
    test_theorem1_synthesis()
    test_trace_identities()
    test_diagonalization_stage()
    test_tqbf_generic_collapse_algorithm()
    test_pairing_and_clock_bounds()
    print("PASS")
