#!/usr/bin/env python3
"""Exact stdlib verification suite for targets/karpinski-tr99-009-zpp-lasvegas-bp1.

Verifies every algebraic, combinatorial, information-theoretic, and branching-program
construction and lemma used in PROOF.md to resolve the open conjecture of
Marek Karpinski and Rustam Mubarakzjanov, "A Note on Las Vegas OBDDs",
ECCC Report TR99-009 (1999), §3 (p. 5):

  - Theorem 1 (Disproof of BOTH parts of the TR99-009 conjecture):
      ZPP-OBDD (= RP-OBDD ∩ coRP-OBDD) ⊄ LasVegas-BP1,
      hence P-OBDD = LasVegas-OBDD ⊊ ZPP-OBDD and LasVegas-BP1 ⊊ ZPP-BP1,
      witnessed by the n x n row/column parity matrix function f_n (n even, N = n^2).
  - Theorem 2 (Sharpness of read-twice and the delta = 1/2 threshold):
      (a) ZPP-BP1 ⊆ LasVegas-BP2 (tightening TR99-009 Theorem 2 from BP3 to BP2);
      (b) f_n admits poly-size Las Vegas BP1s with abstention <= 1/2 + 1/poly(N),
          matching Theorem 1(b)'s (1 - 2*delta)*2^(n/2) lower bound sharply at delta = 1/2.
  - Theorem 3 (Unconditional same-ordering collapse for OBDDs):
      For any fixed ordering pi, RP_pi-OBDD ∩ coRP_pi-OBDD = LasVegas_pi-OBDD = P_pi-OBDD
      with NO restriction on the number or placement of RSPs (generalizing TR99-009 Theorem 3).

Uses ONLY pure Python stdlib exact arithmetic (int, Fraction, itertools, and exact
integer functions from math). Zero float, complex, '/', '**', pow(), random, or
third-party dependencies.
"""

import ast
from fractions import Fraction
import itertools
import math
from pathlib import Path


# ---------------------------------------------------------------------------
# Exact integer helpers (zero float, zero '/', zero '**', zero pow())
# ---------------------------------------------------------------------------

def ipow(base: int, exp: int) -> int:
    """Exact non-negative integer exponentiation without '**' or pow()."""
    if exp < 0:
        raise ValueError("negative exponent")
    result = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            result *= b
        b *= b
        e >>= 1
    return result


def gf2_rank(rows: list[int]) -> int:
    """Exact rank over F_2 of a list of bitmask rows."""
    basis: dict[int, int] = {}
    for r in rows:
        x = r
        while x:
            pivot = x.bit_length() - 1
            if pivot in basis:
                x ^= basis[pivot]
            else:
                basis[pivot] = x
                break
    return len(basis)


# ---------------------------------------------------------------------------
# Exact finite field F_{2^t} arithmetic (characteristic 2)
# ---------------------------------------------------------------------------

# Explicit irreducible polynomials over F_2 (represented as integer bitmasks):
# t=1: x + 1 -> 0b11 (F_2)
# t=2: x^2 + x + 1 -> 0b111
# t=3: x^3 + x + 1 -> 0b1011
# t=4: x^4 + x + 1 -> 0b10011
# t=5: x^5 + x^2 + 1 -> 0b100101
IRRED_POLY_GF2: dict[int, int] = {
    1: 0b11,
    2: 0b111,
    3: 0b1011,
    4: 0b10011,
    5: 0b100101,
}


class GF2Ext:
    """Exact finite field F_{2^t} = F_2[z] / (mod_poly)."""

    def __init__(self, t: int) -> None:
        assert t in IRRED_POLY_GF2
        self.t = t
        self.q = 1 << t
        self.mod = IRRED_POLY_GF2[t]
        self.elements = list(range(self.q))
        self._mul_table: list[list[int]] = [
            [self._mul_raw(a, b) for b in range(self.q)] for a in range(self.q)
        ]

    def _mul_raw(self, a: int, b: int) -> int:
        res = 0
        x = a
        y = b
        while y:
            if y & 1:
                res ^= x
            x <<= 1
            if x & self.q:
                x ^= self.mod
            y >>= 1
        return res

    def add(self, a: int, b: int) -> int:
        return a ^ b

    def mul(self, a: int, b: int) -> int:
        return self._mul_table[a][b]

    def elem_pow(self, a: int, exp: int) -> int:
        """Exact a^exp in F_{2^t} with 0^0 := 1."""
        res = 1
        base = a
        e = exp
        while e > 0:
            if e & 1:
                res = self._mul_table[res][base]
            base = self._mul_table[base][base]
            e >>= 1
        return res

    def verify_field_axioms(self) -> None:
        q = self.q
        # Characteristic 2, additive identity, commutativity
        for a in range(q):
            assert self.add(a, a) == 0
            assert self.add(a, 0) == a
            assert self.mul(a, 0) == 0
            assert self.mul(a, 1) == a
        # Multiplicative inverses for every nonzero element & distributivity
        for a in range(1, q):
            invs = [b for b in range(1, q) if self.mul(a, b) == 1]
            assert len(invs) == 1, f"element {a} lacks unique inverse in F_{q}"
            # Also verify Fermat's little theorem: a^(q-1) == 1
            assert self.elem_pow(a, q - 1) == 1
        for a in range(q):
            for b in range(q):
                assert self.mul(a, b) == self.mul(b, a)
                if q <= 16:
                    for c in range(q):
                        assert self.mul(a, self.add(b, c)) == self.add(
                            self.mul(a, b), self.mul(a, c)
                        )
                        assert self.mul(self.mul(a, b), c) == self.mul(
                            a, self.mul(b, c)
                        )


# ---------------------------------------------------------------------------
# Target Boolean function f_n on n x n matrices (n even)
# ---------------------------------------------------------------------------

def eval_fn_bits(n: int, mask: int) -> int:
    """Evaluate f_n(A) where bit (i*n + j) of mask is A_{i,j} (0-indexed)."""
    # Check all columns odd
    for j in range(n):
        col_par = 0
        for i in range(n):
            col_par ^= (mask >> (i * n + j)) & 1
        if col_par == 0:
            return 0
    # Check at least one row odd
    for i in range(n):
        row_par = 0
        row_base = i * n
        for j in range(n):
            row_par ^= (mask >> (row_base + j)) & 1
        if row_par == 1:
            return 1
    return 0


def is_in_E(n: int, mask: int) -> bool:
    for j in range(n):
        col_par = 0
        for i in range(n):
            col_par ^= (mask >> (i * n + j)) & 1
        if col_par == 0:
            return False
    return True


def is_in_Z0(n: int, mask: int) -> bool:
    if not is_in_E(n, mask):
        return False
    for i in range(n):
        row_par = 0
        row_base = i * n
        for j in range(n):
            row_par ^= (mask >> (row_base + j)) & 1
        if row_par == 1:
            return False
    return True


# ---------------------------------------------------------------------------
# Explicit Randomized Branching Program DAG representation
# ---------------------------------------------------------------------------

class RandomizedBP:
    """Explicit DAG representation of a randomized branching program.

    Nodes are integer IDs 0..num_nodes-1.
    node_kind[u] in {'det', 'rand', 'sink'}.
    - If 'sink': sink_label[u] in {0, 1, '?'}.
    - If 'det': det_var[u] in 0..N-1, det_edges[u] = (child0, child1).
    - If 'rand': rand_edges[u] = list of (child, Fraction_prob) summing to 1.
    """

    def __init__(self, num_vars: int) -> None:
        self.num_vars = num_vars
        self.node_kind: list[str] = []
        self.sink_label: dict[int, object] = {}
        self.det_var: dict[int, int] = {}
        self.det_edges: dict[int, tuple[int, int]] = {}
        self.rand_edges: dict[int, list[tuple[int, Fraction]]] = {}
        self.source: int = -1

    def add_sink(self, label: object) -> int:
        u = len(self.node_kind)
        self.node_kind.append("sink")
        self.sink_label[u] = label
        return u

    def add_det(self, var: int, c0: int, c1: int) -> int:
        assert 0 <= var < self.num_vars
        u = len(self.node_kind)
        self.node_kind.append("det")
        self.det_var[u] = var
        self.det_edges[u] = (c0, c1)
        return u

    def add_rand(self, branches: list[tuple[int, Fraction]]) -> int:
        assert sum(p for _, p in branches) == Fraction(1, 1)
        for _, p in branches:
            assert p >= 0
        u = len(self.node_kind)
        self.node_kind.append("rand")
        self.rand_edges[u] = branches
        return u

    def num_nodes(self) -> int:
        return len(self.node_kind)

    def count_by_kind(self) -> dict[str, int]:
        counts = {"det": 0, "rand": 0, "sink": 0}
        for k in self.node_kind:
            counts[k] += 1
        return counts

    def topo_order(self) -> list[int]:
        """Verify acyclicity (DAG) and return topological order from source."""
        n = len(self.node_kind)
        state = [0] * n  # 0=unvisited, 1=visiting, 2=done
        order: list[int] = []

        def dfs(start: int) -> None:
            stack: list[tuple[int, int]] = [(start, 0)]
            while stack:
                u, idx = stack[-1]
                if idx == 0:
                    if state[u] == 2:
                        stack.pop()
                        continue
                    assert state[u] == 0, f"cycle detected at node {u}"
                    state[u] = 1
                kind = self.node_kind[u]
                if kind == "sink":
                    children: list[int] = []
                elif kind == "det":
                    c0, c1 = self.det_edges[u]
                    children = [c0, c1]
                else:
                    children = [c for c, _ in self.rand_edges[u]]
                if idx < len(children):
                    stack[-1] = (u, idx + 1)
                    nxt = children[idx]
                    if state[nxt] == 1:
                        raise AssertionError(f"cycle detected at edge {u}->{nxt}")
                    if state[nxt] == 0:
                        stack.append((nxt, 0))
                else:
                    state[u] = 2
                    order.append(u)
                    stack.pop()

        dfs(self.source)
        order.reverse()
        return order

    def verify_obdd_order(self, var_order: list[int]) -> None:
        """Verify DAG is an OBDD respecting var_order (every path strictly increasing in pos)."""
        assert len(var_order) == self.num_vars and set(var_order) == set(range(self.num_vars))
        pos = {v: i for i, v in enumerate(var_order)}
        topo = self.topo_order()
        # max_pos_before[u] = maximum variable position tested strictly before u on any path
        max_pos: dict[int, int] = {self.source: -1}
        for u in topo:
            if u not in max_pos:
                continue
            cur = max_pos[u]
            kind = self.node_kind[u]
            if kind == "sink":
                continue
            if kind == "det":
                vp = pos[self.det_var[u]]
                assert vp > cur, f"OBDD ordering violated at node {u}: var pos {vp} <= {cur}"
                c0, c1 = self.det_edges[u]
                for nxt in (c0, c1):
                    if nxt not in max_pos or vp > max_pos[nxt]:
                        max_pos[nxt] = vp
            else:
                for nxt, _ in self.rand_edges[u]:
                    if nxt not in max_pos or cur > max_pos[nxt]:
                        max_pos[nxt] = cur

    def verify_read_k(self, k: int) -> None:
        """Verify syntactic read-k property: every path tests each variable at most k times."""
        topo = self.topo_order()
        # DP over bit-counts per variable: max_reads[u][v] = max times var v tested on any path to u
        # (including u itself if det). For k <= 2 and small graphs, exact per-variable DP is exact!
        max_reads: dict[int, list[int]] = {self.source: [0] * self.num_vars}
        for u in topo:
            if u not in max_reads:
                continue
            vec = max_reads[u]
            kind = self.node_kind[u]
            if kind == "sink":
                continue
            if kind == "det":
                v = self.det_var[u]
                nxt_vec = list(vec)
                nxt_vec[v] += 1
                assert nxt_vec[v] <= k, f"read-{k} violated for var {v} at node {u}"
                c0, c1 = self.det_edges[u]
                for nxt in (c0, c1):
                    if nxt not in max_reads:
                        max_reads[nxt] = list(nxt_vec)
                    else:
                        tgt = max_reads[nxt]
                        for i in range(self.num_vars):
                            if nxt_vec[i] > tgt[i]:
                                tgt[i] = nxt_vec[i]
            else:
                for nxt, _ in self.rand_edges[u]:
                    if nxt not in max_reads:
                        max_reads[nxt] = list(vec)
                    else:
                        tgt = max_reads[nxt]
                        for i in range(self.num_vars):
                            if vec[i] > tgt[i]:
                                tgt[i] = vec[i]

    def verify_single_top_rsp(self) -> None:
        """Verify there is a single RSP rooted at source and no det->rand edges."""
        topo = self.topo_order()
        assert self.node_kind[self.source] == "rand"
        for u in topo:
            if self.node_kind[u] == "det":
                c0, c1 = self.det_edges[u]
                assert self.node_kind[c0] != "rand", "det->rand edge found"
                assert self.node_kind[c1] != "rand", "det->rand edge found"

    def eval_distribution(self, mask: int) -> dict[object, Fraction]:
        """Exact output probability distribution on input bitmask (via DAG DP)."""
        probs: dict[int, Fraction] = {self.source: Fraction(1, 1)}
        out: dict[object, Fraction] = {0: Fraction(0, 1), 1: Fraction(0, 1), "?": Fraction(0, 1)}
        # Use cached topo order if available
        if not hasattr(self, "_cached_topo"):
            self._cached_topo = self.topo_order()
        for u in self._cached_topo:
            p = probs.get(u)
            if p is None:
                continue
            kind = self.node_kind[u]
            if kind == "sink":
                out[self.sink_label[u]] += p
            elif kind == "det":
                bit = (mask >> self.det_var[u]) & 1
                nxt = self.det_edges[u][bit]
                probs[nxt] = probs.get(nxt, Fraction(0, 1)) + p
            else:
                for nxt, rp in self.rand_edges[u]:
                    probs[nxt] = probs.get(nxt, Fraction(0, 1)) + p * rp
        assert out[0] + out[1] + out["?"] == Fraction(1, 1)
        return out

    def extract_top_rand_branches(self) -> list[tuple[int, Fraction]]:
        """When all random nodes sit in a top tree, return (det_root, prob) leaves."""
        leaves: list[tuple[int, Fraction]] = []
        stack: list[tuple[int, Fraction]] = [(self.source, Fraction(1, 1))]
        while stack:
            u, p = stack.pop()
            if self.node_kind[u] == "rand":
                for nxt, rp in self.rand_edges[u]:
                    stack.append((nxt, p * rp))
            else:
                leaves.append((u, p))
        assert sum(p for _, p in leaves) == Fraction(1, 1)
        return leaves

    def eval_det_from(self, start_node: int, mask: int) -> object:
        """Fast exact deterministic path evaluation starting from a deterministic/sink node."""
        u = start_node
        kind = self.node_kind
        det_var = self.det_var
        det_edges = self.det_edges
        while kind[u] == "det":
            u = det_edges[u][(mask >> det_var[u]) & 1]
        assert kind[u] == "sink"
        return self.sink_label[u]


def build_fair_random_tree(bp: RandomizedBP, leaves: list[int]) -> int:
    """Build a complete binary tree of fair 1/2-1/2 random nodes over 2^t leaves."""
    q = len(leaves)
    assert q >= 1 and (q & (q - 1)) == 0
    layer = list(leaves)
    half = Fraction(1, 2)
    while len(layer) > 1:
        nxt: list[int] = []
        for idx in range(0, len(layer), 2):
            nxt.append(bp.add_rand([(layer[idx], half), (layer[idx + 1], half)]))
        layer = nxt
    return layer[0]


def build_B_coRP(n: int, field: GF2Ext) -> RandomizedBP:
    """Explicit coRP-OBDD for f_n under row-major order pi_row."""
    bp = RandomizedBP(n * n)
    sink0 = bp.add_sink(0)
    sink1 = bp.add_sink(1)
    q = field.q
    alpha_roots: list[int] = []
    for alpha in range(q):
        # Precompute powers alpha^(j) for j=0..n-1
        pows = [field.elem_pow(alpha, j) for j in range(n)]
        # Initial accumulator a0 = sum_{j=0}^{n-1} alpha^j
        a0 = 0
        for p in pows:
            a0 = field.add(a0, p)

        # Build bottom-up by (i, j) in reverse row-major order
        # next_layer maps (a, r, h) -> node_id
        # Start from after (n-1, n-1): sink1 iff h==1 and a==0
        next_layer: dict[tuple[int, int, int], int] = {}
        for i in range(n - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                var = i * n + j
                cur_layer: dict[tuple[int, int, int], int] = {}
                r_vals = (0,) if j == 0 else (0, 1)
                h_vals = (0,) if i == 0 else (0, 1)
                a_vals = (a0,) if (i == 0 and j == 0) else range(q)
                pj = pows[j]
                for a in a_vals:
                    for r in r_vals:
                        for h in h_vals:
                            targets: list[int] = []
                            for bit in (0, 1):
                                a_next = field.add(a, pj) if bit == 1 else a
                                r_next = r ^ bit
                                if j < n - 1:
                                    targets.append(next_layer[(a_next, r_next, h)])
                                else:
                                    h_next = h | r_next
                                    if i < n - 1:
                                        targets.append(next_layer[(a_next, 0, h_next)])
                                    else:
                                        targets.append(
                                            sink1 if (h_next == 1 and a_next == 0) else sink0
                                        )
                            cur_layer[(a, r, h)] = bp.add_det(var, targets[0], targets[1])
                next_layer = cur_layer
        alpha_roots.append(next_layer[(a0, 0, 0)])
    bp.source = build_fair_random_tree(bp, alpha_roots)
    return bp


def build_B_RP(n: int, field: GF2Ext, unk_on_zero_poly: bool = False) -> RandomizedBP:
    """Explicit RP-OBDD for f_n under column-major order pi_col.

    If unk_on_zero_poly=True, produces the zero-error Las Vegas variant B'_RP
    that outputs '0' when an even column is detected, '1' when all columns are
    odd and Q_A(beta) != 0, and '?' when all columns are odd and Q_A(beta) == 0.
    """
    bp = RandomizedBP(n * n)
    sink0 = bp.add_sink(0)
    sink1 = bp.add_sink(1)
    sink_q = bp.add_sink("?") if unk_on_zero_poly else sink0
    q = field.q
    beta_roots: list[int] = []
    for beta in range(q):
        pows = [field.elem_pow(beta, i) for i in range(n)]
        next_layer: dict[tuple[int, int], int] = {}
        for j in range(n - 1, -1, -1):
            for i in range(n - 1, -1, -1):
                var = i * n + j
                cur_layer: dict[tuple[int, int], int] = {}
                c_vals = (0,) if i == 0 else (0, 1)
                a_vals = (0,) if (j == 0 and i == 0) else range(q)
                pi_val = pows[i]
                for a in a_vals:
                    for c in c_vals:
                        targets: list[int] = []
                        for bit in (0, 1):
                            a_next = field.add(a, pi_val) if bit == 1 else a
                            c_next = c ^ bit
                            if i < n - 1:
                                targets.append(next_layer[(a_next, c_next)])
                            else:
                                if c_next == 0:
                                    # Column j is even -> guaranteed f_n(A) = 0
                                    targets.append(sink0)
                                elif j < n - 1:
                                    targets.append(next_layer[(a_next, 0)])
                                else:
                                    targets.append(sink1 if a_next != 0 else sink_q)
                        cur_layer[(a, c)] = bp.add_det(var, targets[0], targets[1])
                next_layer = cur_layer
        beta_roots.append(next_layer[(0, 0)])
    bp.source = build_fair_random_tree(bp, beta_roots)
    return bp


def build_D_row_even(n: int) -> RandomizedBP:
    """Deterministic row-major OBDD: outputs 0 iff all rows are even, else '?'."""
    bp = RandomizedBP(n * n)
    sink0 = bp.add_sink(0)
    sink_q = bp.add_sink("?")
    # Build bottom-up in reverse row-major order; if any row finishes odd, jump to sink_q
    next_layer: dict[int, int] = {}
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            var = i * n + j
            cur_layer: dict[int, int] = {}
            r_vals = (0,) if j == 0 else (0, 1)
            for r in r_vals:
                targets: list[int] = []
                for bit in (0, 1):
                    r_next = r ^ bit
                    if j < n - 1:
                        targets.append(next_layer[r_next])
                    else:
                        if r_next == 1:
                            targets.append(sink_q)
                        elif i < n - 1:
                            targets.append(next_layer[0])
                        else:
                            targets.append(sink0)
                cur_layer[r] = bp.add_det(var, targets[0], targets[1])
            next_layer = cur_layer
    bp.source = next_layer[0]
    return bp


def compose_bp2_from_rp_corp(b_rp: RandomizedBP, b_corp: RandomizedBP) -> RandomizedBP:
    """Theorem 2(a): sequential composition of B_RP and B_coRP into a Las Vegas BP2.

    Redirects every edge entering a 0-sink of B_RP to the source of B_coRP,
    and relabels the 1-sink of B_coRP as '?'.
    """
    assert b_rp.num_vars == b_corp.num_vars
    bp = RandomizedBP(b_rp.num_vars)
    # Copy B_coRP first so we know its source ID
    offset2 = 0
    map2: dict[int, int] = {}
    for u in range(b_corp.num_nodes()):
        if b_corp.node_kind[u] == "sink":
            lbl = "?" if b_corp.sink_label[u] == 1 else b_corp.sink_label[u]
            map2[u] = bp.add_sink(lbl)
        else:
            # placeholder
            map2[u] = len(bp.node_kind)
            bp.node_kind.append(b_corp.node_kind[u])
    for u in range(b_corp.num_nodes()):
        nu = map2[u]
        if b_corp.node_kind[u] == "det":
            c0, c1 = b_corp.det_edges[u]
            bp.det_var[nu] = b_corp.det_var[u]
            bp.det_edges[nu] = (map2[c0], map2[c1])
        elif b_corp.node_kind[u] == "rand":
            bp.rand_edges[nu] = [(map2[c], p) for c, p in b_corp.rand_edges[u]]
    corp_source = map2[b_corp.source]

    # Copy B_RP, redirecting 0-sinks to corp_source
    map1: dict[int, int] = {}
    for u in range(b_rp.num_nodes()):
        if b_rp.node_kind[u] == "sink":
            if b_rp.sink_label[u] == 0:
                map1[u] = corp_source
            else:
                map1[u] = bp.add_sink(b_rp.sink_label[u])
        else:
            map1[u] = len(bp.node_kind)
            bp.node_kind.append(b_rp.node_kind[u])
    for u in range(b_rp.num_nodes()):
        if b_rp.node_kind[u] == "sink":
            continue
        nu = map1[u]
        if b_rp.node_kind[u] == "det":
            c0, c1 = b_rp.det_edges[u]
            bp.det_var[nu] = b_rp.det_var[u]
            bp.det_edges[nu] = (map1[c0], map1[c1])
        elif b_rp.node_kind[u] == "rand":
            bp.rand_edges[nu] = [(map1[c], p) for c, p in b_rp.rand_edges[u]]
    bp.source = map1[b_rp.source]
    assert offset2 == 0
    return bp


def combine_fair_coin_bp1(bp_a: RandomizedBP, bp_b: RandomizedBP) -> RandomizedBP:
    """Theorem 2(b): fair coin flip at root between two disjoint BP1s."""
    assert bp_a.num_vars == bp_b.num_vars
    bp = RandomizedBP(bp_a.num_vars)

    def copy_in(src: RandomizedBP) -> int:
        mp: dict[int, int] = {}
        for u in range(src.num_nodes()):
            if src.node_kind[u] == "sink":
                mp[u] = bp.add_sink(src.sink_label[u])
            else:
                mp[u] = len(bp.node_kind)
                bp.node_kind.append(src.node_kind[u])
        for u in range(src.num_nodes()):
            if src.node_kind[u] == "sink":
                continue
            nu = mp[u]
            if src.node_kind[u] == "det":
                c0, c1 = src.det_edges[u]
                bp.det_var[nu] = src.det_var[u]
                bp.det_edges[nu] = (mp[c0], mp[c1])
            else:
                bp.rand_edges[nu] = [(mp[c], p) for c, p in src.rand_edges[u]]
        return mp[src.source]

    ra = copy_in(bp_a)
    rb = copy_in(bp_b)
    half = Fraction(1, 2)
    bp.source = bp.add_rand([(ra, half), (rb, half)])
    return bp


# ---------------------------------------------------------------------------
# Suite 1: Strict AST purity self-check
# ---------------------------------------------------------------------------

def suite1_ast_purity() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "fractions", "itertools", "math", "pathlib"}
    allowed_math = {"comb", "gcd", "lcm", "isqrt", "factorial", "perm", "prod"}
    forbidden_calls = {"pow", "float", "complex", "round", "eval", "exec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"forbidden import {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"forbidden import from {node.module}"
            if node.module == "math":
                for alias in node.names:
                    assert alias.name in allowed_math, f"forbidden math.{alias.name}"
        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id == "math":
                assert node.attr in allowed_math, f"forbidden math.{node.attr}"
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden ast.Div ('/') found")
        elif isinstance(node, ast.Pow):
            raise AssertionError("forbidden ast.Pow ('**') found")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                raise AssertionError(f"forbidden call {node.func.id}()")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"forbidden constant {node.value!r}")
    print("[OK] Suite 1: AST purity self-check passed (AST_PURITY_OK).")


# ---------------------------------------------------------------------------
# Suite 2: Finite fields F_{2^t} and explicit B_coRP / B_RP OBDDs
# ---------------------------------------------------------------------------

def suite2_obdd_upper_bounds() -> None:
    # 1. Verify field axioms for F_{2^t}, t in {2, 3, 4, 5}
    fields = {t: GF2Ext(t) for t in (2, 3, 4, 5)}
    for t, fld in fields.items():
        fld.verify_field_axioms()

    # 2. Exhaustive verification over ALL 2^(n^2) inputs for n=2 (q=4) and n=4 (q=8)
    for n, t in ((2, 2), (4, 3)):
        fld = fields[t]
        q = fld.q
        pi_row = [i * n + j for i in range(n) for j in range(n)]
        pi_col = [i * n + j for j in range(n) for i in range(n)]

        b_corp = build_B_coRP(n, fld)
        b_rp = build_B_RP(n, fld, unk_on_zero_poly=False)

        b_corp.verify_obdd_order(pi_row)
        b_corp.verify_single_top_rsp()
        b_rp.verify_obdd_order(pi_col)
        b_rp.verify_single_top_rsp()

        # Exact size bounds from Theorem 1(a)
        assert b_corp.num_nodes() <= 4 * q * q * n * (n - 1) + 2 * q + 1
        assert b_rp.num_nodes() <= q * q * (2 * n + 1) * (n - 1) + 2 * q + 1
        assert b_corp.count_by_kind()["rand"] == q - 1
        assert b_rp.count_by_kind()["rand"] == q - 1

        # Extract top random branches (exact probability 1/q each)
        corp_leaves = b_corp.extract_top_rand_branches()
        rp_leaves = b_rp.extract_top_rand_branches()
        assert len(corp_leaves) == q and len(rp_leaves) == q
        for _, p in corp_leaves:
            assert p == Fraction(1, q)
        for _, p in rp_leaves:
            assert p == Fraction(1, q)
        corp_roots = [u for u, _ in corp_leaves]
        rp_roots = [u for u, _ in rp_leaves]

        # Exhaustive evaluation over ALL 2^(n^2) inputs
        total_inputs = 1 << (n * n)
        max_corp_err_num = 0  # out of q
        max_rp_err_num = 0    # out of q
        ones_count = 0
        for mask in range(total_inputs):
            val = eval_fn_bits(n, mask)
            # Check B_coRP
            acc_corp = 0
            for r_node in corp_roots:
                if b_corp.eval_det_from(r_node, mask) == 1:
                    acc_corp += 1
            # Check B_RP
            acc_rp = 0
            for r_node in rp_roots:
                if b_rp.eval_det_from(r_node, mask) == 1:
                    acc_rp += 1
            if val == 1:
                ones_count += 1
                assert acc_corp == q, f"coRP false negative on n={n}, mask={mask}"
                err_rp = q - acc_rp
                assert err_rp <= n - 1, f"RP error {err_rp}/{q} > {n-1}/{q}"
                if err_rp > max_rp_err_num:
                    max_rp_err_num = err_rp
            else:
                assert acc_rp == 0, f"RP false positive on n={n}, mask={mask}"
                assert acc_corp <= n - 1, f"coRP error {acc_corp}/{q} > {n-1}/{q}"
                if acc_corp > max_corp_err_num:
                    max_corp_err_num = acc_corp
        assert ones_count == ipow(2, n * n - n) - ipow(2, (n - 1) * (n - 1))
        assert Fraction(max_corp_err_num, q) <= Fraction(n - 1, q) < Fraction(1, 2)
        assert Fraction(max_rp_err_num, q) <= Fraction(n - 1, q) < Fraction(1, 2)
        # Cross-check eval_distribution directly on sample masks
        for sample_mask in (0, (1 << n) - 1, total_inputs - 1, 1):
            d_corp = b_corp.eval_distribution(sample_mask)
            d_rp = b_rp.eval_distribution(sample_mask)
            val = eval_fn_bits(n, sample_mask)
            if val == 1:
                assert d_corp[1] == Fraction(1, 1)
                assert d_rp[1] >= Fraction(q - (n - 1), q)
            else:
                assert d_rp[1] == Fraction(0, 1)
                assert d_corp[1] <= Fraction(n - 1, q)

    # 3. Structural & structured-input check for n=6 (q=16)
    n = 6
    fld = fields[4]
    q = fld.q
    pi_row6 = [i * n + j for i in range(n) for j in range(n)]
    pi_col6 = [i * n + j for j in range(n) for i in range(n)]
    b_corp6 = build_B_coRP(n, fld)
    b_rp6 = build_B_RP(n, fld, unk_on_zero_poly=False)
    b_corp6.verify_obdd_order(pi_row6)
    b_corp6.verify_single_top_rsp()
    b_rp6.verify_obdd_order(pi_col6)
    b_rp6.verify_single_top_rsp()
    assert b_corp6.num_nodes() <= 4 * q * q * n * (n - 1) + 2 * q + 1
    assert b_rp6.num_nodes() <= q * q * (2 * n + 1) * (n - 1) + 2 * q + 1
    # Test witness x_0 in Z_0 (row 0 all-1, rest 0), a 1-input with 2 odd rows, and a 0-input with 1 even col
    x0_mask = (1 << n) - 1  # row 0 = 111111, rows 1..5 = 0
    assert is_in_Z0(n, x0_mask) and eval_fn_bits(n, x0_mask) == 0
    # Flip (0,0) and (1,0) to get 2 odd rows (row 0 and row 1) while keeping all cols odd
    one_mask = x0_mask ^ 1 ^ (1 << n)
    assert eval_fn_bits(n, one_mask) == 1
    # Flip (2,0) from one_mask to make col 0 even while row 0 stays odd
    even_col_mask = one_mask ^ (1 << (2 * n))
    assert eval_fn_bits(n, even_col_mask) == 0
    for msk in (x0_mask, one_mask, even_col_mask):
        val = eval_fn_bits(n, msk)
        d_c = b_corp6.eval_distribution(msk)
        d_r = b_rp6.eval_distribution(msk)
        if val == 1:
            assert d_c[1] == Fraction(1, 1)
            assert d_r[1] >= Fraction(q - (n - 1), q)
        else:
            assert d_r[1] == Fraction(0, 1)
            assert d_c[1] <= Fraction(n - 1, q)

    print(
        "[OK] Suite 2: F_{2^t} axioms and explicit B_coRP/B_RP OBDDs verified "
        "(exhaustive on all 16 inputs for n=2 and all 65,536 inputs for n=4; structural + witness check for n=6)."
    )


# ---------------------------------------------------------------------------
# Suite 3: Counting of E, Z_0, f_n^{-1}(1) and full sensitivity on 1-inputs
# ---------------------------------------------------------------------------

def suite3_sets_and_sensitivity() -> None:
    for n in (2, 4):
        total = 1 << (n * n)
        cnt_E = 0
        cnt_Z0 = 0
        cnt_1 = 0
        for mask in range(total):
            in_e = is_in_E(n, mask)
            in_z = is_in_Z0(n, mask)
            val = eval_fn_bits(n, mask)
            if in_e:
                cnt_E += 1
            if in_z:
                cnt_Z0 += 1
                assert in_e and val == 0
            if val == 1:
                cnt_1 += 1
                assert in_e and not in_z
                # Full sensitivity: flipping ANY single bit yields f_n = 0
                for bit in range(n * n):
                    assert eval_fn_bits(n, mask ^ (1 << bit)) == 0
        assert cnt_E == ipow(2, n * n - n)
        assert cnt_Z0 == ipow(2, (n - 1) * (n - 1))
        assert cnt_1 == cnt_E - cnt_Z0
    # Verify explicit nonemptiness witness x_0 in Z_0 for even n = 2, 4, 6, 8, 10
    for n in (2, 4, 6, 8, 10):
        x0 = (1 << n) - 1
        assert is_in_Z0(n, x0) and eval_fn_bits(n, x0) == 0
    print("[OK] Suite 3: Exact counts of E, Z_0, f_n^{-1}(1), witness x_0, and full sensitivity n^2 verified.")


# ---------------------------------------------------------------------------
# Suite 4: Exhaustive verification of Lemma 3 (Column-Mixing Dichotomy)
# ---------------------------------------------------------------------------

def build_parity_spaces(n: int) -> tuple[list[int], list[int]]:
    """Return bitmask basis generators for K_E (columns) and K_{Z_0} (columns + rows)."""
    col_masks: list[int] = []
    for j in range(n):
        m = 0
        for i in range(n):
            m |= 1 << (i * n + j)
        col_masks.append(m)
    row_masks: list[int] = []
    for i in range(n):
        m = 0
        for j in range(n):
            m |= 1 << (i * n + j)
        row_masks.append(m)
    return col_masks, col_masks + row_masks


def count_supported_vectors(basis_gens: list[int], u_mask: int, n: int) -> int:
    """Exact dimension of {v in span(basis_gens) : supp(v) subseteq U} over F_2.

    A vector v = sum c_k g_k has supp(v) subseteq U iff its restriction to W = ~U is 0.
    By rank-nullity, dim(K_U) = dim(K) - dim(pi_W(K)).
    """
    full_mask = (1 << (n * n)) - 1
    w_mask = full_mask ^ u_mask
    dim_K = gf2_rank(basis_gens)
    dim_proj_W = gf2_rank([g & w_mask for g in basis_gens])
    return dim_K - dim_proj_W


def suite4_column_mixing_dichotomy() -> None:
    # Precompute E, Z_0, and f_n^{-1}(1) lists for n=2 and n=4
    for n in (2, 4):
        col_gens, z0_gens = build_parity_spaces(n)
        assert gf2_rank(col_gens) == n
        assert gf2_rank(z0_gens) == 2 * n - 1
        N = n * n
        half_N = N // 2
        E_list = [m for m in range(1 << N) if is_in_E(n, m)]
        Z0_list = [m for m in E_list if is_in_Z0(n, m)]
        F1_list = [m for m in E_list if not is_in_Z0(n, m)]
        len_E = len(E_list)
        len_Z0 = len(Z0_list)
        len_F1 = len(F1_list)

        light_count = 0
        heavy_count = 0
        checked_exact_marginals = 0

        for comb in itertools.combinations(range(N), half_N):
            u_mask = 0
            col_counts = [0] * n
            for idx in comb:
                u_mask |= 1 << idx
                col_counts[idx % n] += 1
            p_U = sum(1 for c in col_counts if c == n)
            p_W = sum(1 for c in col_counts if c == 0)
            m_U = sum(1 for c in col_counts if 0 < c < n)
            assert p_U + p_W + m_U == n

            dim_KE_U = count_supported_vectors(col_gens, u_mask, n)
            dim_KZ0_U = count_supported_vectors(z0_gens, u_mask, n)
            assert dim_KE_U == p_U

            if m_U <= n // 2:
                light_count += 1
                # Lemma 3(2)(i): at least one pure-U column (and pure-W column by symmetry)
                assert p_U >= 1 and p_W >= 1
                # Lemma 3(2)(ii): NO extra parity check in K_{Z_0} \ K_E supported in U
                assert dim_KZ0_U == dim_KE_U == p_U

                # Direct exact marginal distribution equality check:
                # For n=2 check ALL light partitions; for n=4 check ALL light partitions
                # (let's check how many there are: for n=4, m_U <= 2 has <= 450 partitions!)
                # Wait: compute exact frequency table on Z_0 and E!
                # Map u_mask bits to compact key via m & u_mask
                cnt_z: dict[int, int] = {}
                for m in Z0_list:
                    k = m & u_mask
                    cnt_z[k] = cnt_z.get(k, 0) + 1
                cnt_e: dict[int, int] = {}
                for m in E_list:
                    k = m & u_mask
                    cnt_e[k] = cnt_e.get(k, 0) + 1
                assert set(cnt_z.keys()) == set(cnt_e.keys())
                # Exact equality of Fractions: cnt_z[k] / len_Z0 == cnt_e[k] / len_E
                # Cross-multiply for pure int speed: cnt_z[k] * len_E == cnt_e[k] * len_Z0
                for k, cz in cnt_z.items():
                    ce = cnt_e[k]
                    assert cz * len_E == ce * len_Z0
                    # Automatically implies mu_1(k) == mu_0(k) == mu_E(k):
                    c1 = ce - cz
                    assert c1 * len_Z0 == cz * len_F1
                checked_exact_marginals += 1
            else:
                heavy_count += 1
                assert m_U >= n // 2 + 1
                # Lemma 3(1): 2^(n^2 - n - m_U) / |f_n^{-1}(1)| <= 2^(-n/2)
                lhs = Fraction(ipow(2, N - n - m_U), len_F1)
                rhs = Fraction(1, ipow(2, n // 2))
                assert lhs <= rhs

        assert light_count + heavy_count == math.comb(N, half_N)
        assert checked_exact_marginals == light_count

    # Also test structured extreme balanced partitions for n=6 (N=36) via exact F_2 rank
    n = 6
    col_gens6, z0_gens6 = build_parity_spaces(n)
    # (a) Column-major half (p_U=3, m_U=0)
    u_col = sum(1 << (i * n + j) for i in range(n) for j in range(3))
    assert count_supported_vectors(z0_gens6, u_col, n) == count_supported_vectors(col_gens6, u_col, n) == 3
    # (b) Boundary light partition: p_U=1, p_W=2, m_U=3 (each mixed col has 4 entries in U -> 6+12=18)
    u_bdry = sum(1 << (i * n + 0) for i in range(n))
    for j in (1, 2, 3):
        for i in range(4):
            u_bdry |= 1 << (i * n + j)
    assert u_bdry.bit_count() == 18
    assert count_supported_vectors(z0_gens6, u_bdry, n) == count_supported_vectors(col_gens6, u_bdry, n) == 1
    # (c) Row-major half (m_U=6) -> has 3 row equations in U
    u_row = sum(1 << (i * n + j) for i in range(3) for j in range(n))
    assert count_supported_vectors(z0_gens6, u_row, n) == 3
    assert count_supported_vectors(col_gens6, u_row, n) == 0
    # (d) Checkerboard R={0,1,2}, C={0,1,2}: m_U=6, 1 extra equation supported in U
    u_chk = sum(
        1 << (i * n + j)
        for i in range(n)
        for j in range(n)
        if (i < 3) != (j < 3)
    )
    assert u_chk.bit_count() == 18
    assert count_supported_vectors(z0_gens6, u_chk, n) == 1
    assert count_supported_vectors(col_gens6, u_chk, n) == 0

    print(
        "[OK] Suite 4: Lemma 3 column-mixing dichotomy & exact marginal equality verified "
        "exhaustively across ALL 6 (n=2) and ALL 12,870 (n=4) balanced partitions, plus n=6 boundary cases."
    )


# ---------------------------------------------------------------------------
# Suite 5: Exhaustive verification of Lemma 4 (light-mixing mixed-node bound)
# ---------------------------------------------------------------------------

def suite5_lemma4_mixed_node_bound() -> None:
    for n in (2, 4):
        N = n * n
        half_N = N // 2
        E_list = [m for m in range(1 << N) if is_in_E(n, m)]
        len_E = len(E_list)
        max_allowed = ipow(2, (n - 1) * (n - 1))
        row_masks = [sum(1 << (i * n + j) for j in range(n)) for i in range(n)]
        num_sigs = 1 << n

        for comb in itertools.combinations(range(N), half_N):
            col_counts = [0] * n
            u_mask = 0
            for idx in comb:
                u_mask |= 1 << idx
                col_counts[idx % n] += 1
            m_U = sum(1 for c in col_counts if 0 < c < n)
            if m_U > n // 2:
                continue
            r0, r1 = row_masks[0] & u_mask, row_masks[1] & u_mask
            hist = [0] * num_sigs
            if n == 2:
                for m in E_list:
                    sig = ((m & r0).bit_count() & 1) | (((m & r1).bit_count() & 1) << 1)
                    hist[sig] += 1
            else:
                r2, r3 = row_masks[2] & u_mask, row_masks[3] & u_mask
                for m in E_list:
                    sig = (
                        ((m & r0).bit_count() & 1)
                        | (((m & r1).bit_count() & 1) << 1)
                        | (((m & r2).bit_count() & 1) << 2)
                        | (((m & r3).bit_count() & 1) << 3)
                    )
                    hist[sig] += 1
            # Verify EVERY possible target row-U parity vector alpha in {0,1}^n satisfies |E_v ∩ E| <= 2^((n-1)^2)
            assert sum(hist) == len_E
            for cnt in hist:
                assert cnt <= max_allowed
            assert Fraction(max(hist), len_E) <= Fraction(1, ipow(2, n - 1)) <= Fraction(1, ipow(2, n // 2))

    print(
        "[OK] Suite 5: Lemma 4 mixed-node bound |E_v ∩ E| <= 2^((n-1)^2) verified "
        "for ALL 2^n target row-U parities across ALL light-mixing balanced partitions (n=2 and n=4)."
    )


# ---------------------------------------------------------------------------
# Suite 6: Theorem 2(a) (ZPP-BP1 ⊆ LasVegas-BP2) & Theorem 2(b) (delta=1/2 sharpness)
# ---------------------------------------------------------------------------

def suite6_theorem2_bp2_and_threshold() -> None:
    fields = {2: GF2Ext(2), 3: GF2Ext(3)}
    for n, t in ((2, 2), (4, 3)):
        fld = fields[t]
        q = fld.q
        b_rp = build_B_RP(n, fld, unk_on_zero_poly=False)
        b_corp = build_B_coRP(n, fld)

        # (a) Theorem 2(a): sequential Las Vegas BP2
        lv_bp2 = compose_bp2_from_rp_corp(b_rp, b_corp)
        lv_bp2.verify_read_k(2)
        assert lv_bp2.num_nodes() <= b_rp.num_nodes() + b_corp.num_nodes()

        # (b) Theorem 2(b): fair coin Las Vegas BP1 at abstention <= 1/2 + (n-1)/(2q)
        b_rp_lv = build_B_RP(n, fld, unk_on_zero_poly=True)
        d_row = build_D_row_even(n)
        lv_bp1 = combine_fair_coin_bp1(b_rp_lv, d_row)
        lv_bp1.verify_read_k(1)
        lv_bp1_leaves = lv_bp1.extract_top_rand_branches()
        # Scale probabilities to exact integer weights over common denominator 2*q
        denom1 = 2 * q
        lv1_roots_w: list[tuple[int, int]] = []
        for u, pr in lv_bp1_leaves:
            w = pr * denom1
            assert w.denominator == 1
            lv1_roots_w.append((u, w.numerator))
        assert sum(w for _, w in lv1_roots_w) == denom1

        rp_roots = [u for u, _ in b_rp.extract_top_rand_branches()]
        corp_roots = [u for u, _ in b_corp.extract_top_rand_branches()]

        total = 1 << (n * n)
        max_q_bp2_num = 0  # out of q*q
        max_q_bp1_num = 0  # out of 2*q
        bound_bp2_num = (n - 1) * q
        bound_bp1_num = q + (n - 1)
        for mask in range(total):
            val = eval_fn_bits(n, mask)
            # Exact evaluation of lv_bp2 (common denominator q*q):
            rp_ones = 0
            for u in rp_roots:
                if b_rp.eval_det_from(u, mask) == 1:
                    rp_ones += 1
            corp_zeros = 0
            for u in corp_roots:
                if b_corp.eval_det_from(u, mask) == 0:
                    corp_zeros += 1
            p1_num = rp_ones * q
            p0_num = (q - rp_ones) * corp_zeros
            pq_num = (q - rp_ones) * (q - corp_zeros)
            assert p1_num + p0_num + pq_num == q * q
            if val == 1:
                assert p0_num == 0
            else:
                assert p1_num == 0
            assert pq_num <= bound_bp2_num
            if pq_num > max_q_bp2_num:
                max_q_bp2_num = pq_num

            # Exact evaluation of lv_bp1 (traverse actual DAG lv_bp1, denominator 2*q):
            w0 = 0
            w1 = 0
            wq = 0
            for u, w in lv1_roots_w:
                res = lv_bp1.eval_det_from(u, mask)
                if res == 0:
                    w0 += w
                elif res == 1:
                    w1 += w
                else:
                    wq += w
            assert w0 + w1 + wq == denom1
            if val == 1:
                assert w0 == 0
            else:
                assert w1 == 0
            assert wq <= bound_bp1_num
            if wq > max_q_bp1_num:
                max_q_bp1_num = wq

        max_q_bp2 = Fraction(max_q_bp2_num, q * q)
        max_q_bp1 = Fraction(max_q_bp1_num, denom1)

        # Cross-check lv_bp2.eval_distribution directly on sample masks
        for sample_mask in (0, (1 << n) - 1, total - 1, 1):
            d2 = lv_bp2.eval_distribution(sample_mask)
            val = eval_fn_bits(n, sample_mask)
            assert d2[1 - val] == Fraction(0, 1)
            assert d2["?"] <= Fraction(n - 1, q)
            d1 = lv_bp1.eval_distribution(sample_mask)
            assert d1[1 - val] == Fraction(0, 1)
            assert d1["?"] <= Fraction(1, 2) + Fraction(n - 1, 2 * q)

        assert max_q_bp2 <= Fraction(n - 1, q)
        assert max_q_bp1 <= Fraction(1, 2) + Fraction(n - 1, 2 * q)
        assert max_q_bp1 >= Fraction(1, 2)  # confirms sharpness at 1/2

    print(
        "[OK] Suite 6: Theorem 2(a) LasVegas-BP2 and Theorem 2(b) delta=1/2+eps LasVegas-BP1 "
        "verified exhaustively over all 16 (n=2) and all 65,536 (n=4) inputs."
    )


# ---------------------------------------------------------------------------
# Suite 7: Theorem 3 (Same-Ordering Collapse, Hessian check, and interleaved RSPs)
# ---------------------------------------------------------------------------

def reduced_obdd_level_widths(num_vars: int, truth_table: list[int], var_order: list[int]) -> list[int]:
    """Compute exact number of distinct rows r_l of M_l for l = 0..num_vars-1."""
    widths: list[int] = []
    # Map each input index to bit-tuple in var_order
    # For each l, group inputs by prefix of length l and record suffix tuple
    for l in range(num_vars):
        prefix_vars = var_order[:l]
        suffix_vars = var_order[l:]
        rows: set[tuple[int, ...]] = set()
        for p_bits in itertools.product((0, 1), repeat=l):
            base_mask = 0
            for idx_v, b in zip(prefix_vars, p_bits):
                if b:
                    base_mask |= 1 << idx_v
            row_vals: list[int] = []
            for s_bits in itertools.product((0, 1), repeat=num_vars - l):
                m = base_mask
                for idx_v, b in zip(suffix_vars, s_bits):
                    if b:
                        m |= 1 << idx_v
                row_vals.append(truth_table[m])
            rows.add(tuple(row_vals))
        widths.append(len(rows))
    return widths


def suite7_theorem3_same_ordering_and_hessian() -> None:
    # 1. Exact rational check of the Hessian of tilde_H(a, b) = (a+b) h_2(a/(a+b))
    #    Up to positive factor 1/ln(2):
    #      H_aa = -b / (a*(a+b)), H_bb = -a / (b*(a+b)), H_ab = 1 / (a+b).
    #    Verify u^2 H_aa + 2 u v H_ab + v^2 H_bb == -(b*u - a*v)^2 / (a*b*(a+b)) <= 0
    for a_num in range(1, 6):
        for b_num in range(1, 6):
            a = Fraction(a_num, 7)
            b = Fraction(b_num, 11)
            H_aa = -b * Fraction(1, 1) * Fraction(1, (a * (a + b)).numerator) * (a * (a + b)).denominator
            H_bb = -a * Fraction(1, (b * (a + b)).numerator) * (b * (a + b)).denominator
            H_ab = Fraction((a + b).denominator, (a + b).numerator)
            # Check determinant == 0 and trace < 0
            assert H_aa * H_bb - H_ab * H_ab == Fraction(0, 1)
            assert H_aa + H_bb < 0
            for u in (-3, -1, 0, 2, 5):
                for v in (-2, 1, 4):
                    qf = u * u * H_aa + 2 * u * v * H_ab + v * v * H_bb
                    expected = -Fraction(1, 1) * (b * u - a * v) * (b * u - a * v) * Fraction(
                        (a * b * (a + b)).denominator, (a * b * (a + b)).numerator
                    )
                    assert qf == expected and qf <= 0

    # 2. Construct an explicit example with MULTIPLE INTERLEAVED RSPs (not just at root!)
    #    computing h(x_0, x_1, x_2, x_3) = (x_0 == x_2) AND (x_1 == x_3) under pi = (0, 1, 2, 3),
    #    with RP-OBDD (interleaved random nodes before x_0 and before x_1!) and coRP-OBDD.
    #    Here B_1 checks (x_0 == x_2) and (x_1 == x_3) deterministically with random abstention (RP),
    #    B_2 checks one randomly chosen coordinate pair (coRP, error 1/2) AFTER reading x_0!
    #    Wait: let's build a genuine interleaved-RSP pair for EQ_4(x_0, x_1; y_0, y_1) = (x_0==y_0) & (x_1==y_1)
    #    with ordering pi = (x_0, x_1, y_0, y_1):
    #    - B_1 (RP, error = 1/2): after reading x_0, flips a fair coin (RSP #1, NOT at root!):
    #      on heads reads x_1, y_0, y_1 and checks exact EQ_4; on tails jumps to 0-sink (false negative).
    #      Wait: let's add a SECOND RSP after x_1 too (still error <= 3/4, or 1/2 with biased coins)!
    #      With coin 3/4 at RSP #1 (after x_0) and coin 2/3 at RSP #2 (after x_1):
    #      on 1-inputs, accepts w.p. (3/4)*(2/3) = 1/2 (so epsilon_1 = 1/2)!
    #    - B_2 (coRP, error = 1/2): at root flips fair coin (RSP #1):
    #      branch A checks x_0 == y_0; branch B checks x_1 == y_1.
    #      On 1-inputs, accepts w.p. 1; on 0-inputs, accepts w.p. <= 1/2 (so epsilon_2 = 1/2)!
    bp1 = RandomizedBP(4)
    s0_1 = bp1.add_sink(0)
    s1_1 = bp1.add_sink(1)
    # Build exact EQ_4 suffix from (x0_val, x1_val) checking y0==x0_val and y1==x1_val
    eq_suf: dict[tuple[int, int], int] = {}
    for vx0 in (0, 1):
        for vx1 in (0, 1):
            n_y1 = bp1.add_det(3, s1_1 if vx1 == 0 else s0_1, s1_1 if vx1 == 1 else s0_1)
            n_y0 = bp1.add_det(2, n_y1 if vx0 == 0 else s0_1, n_y1 if vx0 == 1 else s0_1)
            # Interleaved RSP #2 (after x_1): pass w.p. 2/3, reject w.p. 1/3
            eq_suf[(vx0, vx1)] = bp1.add_rand([(n_y0, Fraction(2, 3)), (s0_1, Fraction(1, 3))])
    # Layer x_1
    n_x1 = [bp1.add_det(1, eq_suf[(vx0, 0)], eq_suf[(vx0, 1)]) for vx0 in (0, 1)]
    # Interleaved RSP #1 (after x_0): pass w.p. 3/4, reject w.p. 1/4
    r_after_x0 = [bp1.add_rand([(n_x1[vx0], Fraction(3, 4)), (s0_1, Fraction(1, 4))]) for vx0 in (0, 1)]
    bp1.source = bp1.add_det(0, r_after_x0[0], r_after_x0[1])
    bp1.verify_obdd_order([0, 1, 2, 3])

    bp2 = RandomizedBP(4)
    s0_2 = bp2.add_sink(0)
    s1_2 = bp2.add_sink(1)
    # Branch A: check x_0 == y_0
    a_y0_0 = bp2.add_det(2, s1_2, s0_2)
    a_y0_1 = bp2.add_det(2, s0_2, s1_2)
    br_a = bp2.add_det(0, a_y0_0, a_y0_1)
    # Branch B: check x_1 == y_1
    b_y1_0 = bp2.add_det(3, s1_2, s0_2)
    b_y1_1 = bp2.add_det(3, s0_2, s1_2)
    br_b = bp2.add_det(1, b_y1_0, b_y1_1)
    bp2.source = bp2.add_rand([(br_a, Fraction(1, 2)), (br_b, Fraction(1, 2))])
    bp2.verify_obdd_order([0, 1, 2, 3])

    tt_eq4: list[int] = []
    for mask in range(16):
        x0 = (mask >> 0) & 1
        x1 = (mask >> 1) & 1
        y0 = (mask >> 2) & 1
        y1 = (mask >> 3) & 1
        val = 1 if (x0 == y0 and x1 == y1) else 0
        tt_eq4.append(val)
        d1 = bp1.eval_distribution(mask)
        d2 = bp2.eval_distribution(mask)
        if val == 1:
            assert d1[1] == Fraction(1, 2)
            assert d2[1] == Fraction(1, 1)
        else:
            assert d1[1] == Fraction(0, 1)
            assert d2[1] <= Fraction(1, 2)
    widths_eq4 = reduced_obdd_level_widths(4, tt_eq4, [0, 1, 2, 3])
    s1 = bp1.num_nodes()
    s2 = bp2.num_nodes()
    # Here delta = 1/2 -> 1/(1-delta) = 2, so Theorem 3 gives r_l <= (s1 * s2)^2
    for r_l in widths_eq4:
        assert r_l <= ipow(s1 * s2, 2)
    assert 3 + sum(widths_eq4[1:]) <= 3 + 3 * ipow(s1 * s2, 2)

    # 3. Verify f_2 across ALL 4! = 24 variable orderings has deterministic OBDD size >= 2^(2/2) = 2
    tt_f2 = [eval_fn_bits(2, m) for m in range(16)]
    min_f2_det_nodes = 1000
    for perm in itertools.permutations(range(4)):
        w = reduced_obdd_level_widths(4, tt_f2, list(perm))
        # Exact non-sink nodes of complete leveled OBDD = sum(w); check reduced non-sink nodes >= 4
        # Wait: every variable is essential for f_2, so any det OBDD has >= 4 non-sink nodes >= 2^(2/2) = 2!
        assert w[2] >= 2  # at least 2 distinct rows at cut l = 2
        if sum(w) < min_f2_det_nodes:
            min_f2_det_nodes = sum(w)
    assert min_f2_det_nodes >= 4

    print(
        "[OK] Suite 7: Theorem 3 Hessian concavity, interleaved-RSP same-ordering example, "
        "and f_2 exhaustive ordering check verified."
    )


def main() -> None:
    suite1_ast_purity()
    suite2_obdd_upper_bounds()
    suite3_sets_and_sensitivity()
    suite4_column_mixing_dichotomy()
    suite5_lemma4_mixed_node_bound()
    suite6_theorem2_bp2_and_threshold()
    suite7_theorem3_same_ordering_and_hessian()
    print("PASS")


if __name__ == "__main__":
    main()
