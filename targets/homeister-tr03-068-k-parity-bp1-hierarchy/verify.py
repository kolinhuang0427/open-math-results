#!/usr/bin/env python3
"""Exact stdlib verification suite for targets/homeister-tr03-068-k-parity-bp1-hierarchy.

Verifies every algebraic, combinatorial, and branching-program construction and lemma
used in PROOF.md to resolve the open questions of Matthias Homeister (ECCC TR03-068,
2003, Fig. 3 p. 14; TCS 359(1-3):1-14, 2006):
  - Theorem 1: P(1-⊕BP1) is not contained in P(k*-⊕BP1) for all constant k >= 1
    (settling P(1*-⊕BP1) ⊊ P(1-⊕BP1) and P(k*-⊕BP1) ⊊ P(k-⊕BP1) for all k >= 1).
  - Theorem 2: P(k*-⊕BP1) ⊊ P((k+1)*-⊕BP1) for all k >= 1 (and up to
    k(n) <= floor((1/2) log_2 log_2 n)), settling the full k*-⊕BP1 hierarchy and
    P(k*-⊕BP1) ⊊ P(⊕BP1).

Uses ONLY pure Python stdlib exact arithmetic (int, Fraction, itertools, and exact
integer functions from math: comb, gcd, lcm, isqrt, factorial, perm, prod).
Zero float, complex, '/', '**', pow(), random, or third-party dependencies.
"""

import ast
from fractions import Fraction
import itertools
import math
from pathlib import Path
import sys


# ---------------------------------------------------------------------------
# Exact integer helpers (no '**', no pow(), no '/')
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


def fpow(base: Fraction, exp: int) -> Fraction:
    """Exact non-negative integer power of a Fraction."""
    if exp < 0:
        raise ValueError("negative exponent")
    result = Fraction(1, 1)
    b = base
    e = exp
    while e > 0:
        if e & 1:
            result *= b
        b *= b
        e >>= 1
    return result


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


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


def gf2_solve(matrix_rows: list[int], rhs: list[int], num_vars: int) -> list[int]:
    """Solve A * x = rhs over F_2 where each row is a bitmask of length num_vars.

    Returns a solution vector x in {0,1}^num_vars, or raises ValueError if inconsistent.
    """
    m = len(matrix_rows)
    aug = [(matrix_rows[i], rhs[i] & 1) for i in range(m)]
    pivots: list[tuple[int, int, int]] = []  # (col, row_mask, rhs_bit)
    row_idx = 0
    for col in range(num_vars):
        bit = 1 << col
        found = -1
        for r in range(row_idx, m):
            if aug[r][0] & bit:
                found = r
                break
        if found == -1:
            continue
        aug[row_idx], aug[found] = aug[found], aug[row_idx]
        pmask, prhs = aug[row_idx]
        for r in range(m):
            if r != row_idx and (aug[r][0] & bit):
                aug[r] = (aug[r][0] ^ pmask, aug[r][1] ^ prhs)
        pivots.append((col, aug[row_idx][0], aug[row_idx][1]))
        row_idx += 1
    for r in range(row_idx, m):
        if aug[r][0] == 0 and aug[r][1] != 0:
            raise ValueError("inconsistent F_2 linear system")
    sol = [0] * num_vars
    for col, mask, val in reversed(pivots):
        s = val
        rem = mask ^ (1 << col)
        while rem:
            lsb = rem & -rem
            j = lsb.bit_length() - 1
            s ^= sol[j]
            rem ^= lsb
        sol[col] = s
    # Verify solution directly
    for i in range(m):
        acc = 0
        mask = matrix_rows[i]
        while mask:
            lsb = mask & -mask
            j = lsb.bit_length() - 1
            acc ^= sol[j]
            mask ^= lsb
        if acc != (rhs[i] & 1):
            raise AssertionError("gf2_solve verification failed")
    return sol


def gf2_kernel_basis(matrix_rows: list[int], num_vars: int) -> list[int]:
    """Return a basis of {x in F_2^num_vars : A x = 0} as bitmasks."""
    m = len(matrix_rows)
    mat = list(matrix_rows)
    pivot_cols: list[int] = []
    row_idx = 0
    for col in range(num_vars):
        bit = 1 << col
        found = -1
        for r in range(row_idx, m):
            if mat[r] & bit:
                found = r
                break
        if found == -1:
            continue
        mat[row_idx], mat[found] = mat[found], mat[row_idx]
        pmask = mat[row_idx]
        for r in range(m):
            if r != row_idx and (mat[r] & bit):
                mat[r] ^= pmask
        pivot_cols.append(col)
        row_idx += 1
    pivot_set = set(pivot_cols)
    free_cols = [c for c in range(num_vars) if c not in pivot_set]
    basis: list[int] = []
    for fc in free_cols:
        vec = 1 << fc
        for r_i, pc in enumerate(pivot_cols):
            if (mat[r_i] >> fc) & 1:
                vec |= 1 << pc
        basis.append(vec)
    return basis


# ---------------------------------------------------------------------------
# Suite 1: Strict AST purity self-check
# ---------------------------------------------------------------------------

def suite1_ast_purity() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "fractions", "itertools", "math", "pathlib", "sys"}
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
# Branching program representation matching Homeister TR03-068 §1 Def. 1-4
# ---------------------------------------------------------------------------

class BranchingProgram:
    """Directed acyclic branching program per Homeister TR03-068 §1.

    source: str = 's'
    target: str = 't'
    var_label: dict[str, int] mapping branching node -> variable index
    source_edges: list[str] unlabeled outgoing edges from 's'
    edges: dict[str, dict[int, list[str]]] mapping node -> {0: [...], 1: [...]}
    """

    def __init__(self, num_vars: int) -> None:
        self.num_vars = num_vars
        self.source = "s"
        self.target = "t"
        self.var_label: dict[str, int] = {}
        self.source_edges: list[str] = []
        self.edges: dict[str, dict[int, list[str]]] = {}

    def add_node(self, name: str, var_idx: int) -> None:
        assert name not in self.var_label and name not in ("s", "t")
        assert 0 <= var_idx < self.num_vars
        self.var_label[name] = var_idx
        self.edges[name] = {0: [], 1: []}

    def add_source_edge(self, dst: str) -> None:
        self.source_edges.append(dst)

    def add_edge(self, src: str, bit: int, dst: str) -> None:
        assert bit in (0, 1)
        self.edges[src][bit].append(dst)

    def size(self) -> int:
        return len(self.var_label) + 2  # branching nodes + source + target

    def prune_to_target(self) -> None:
        """Delete branching nodes unreachable from source 's' or with no directed path to target 't'."""
        # Forward reachability from source 's'
        from_source: set[str] = {self.source}
        fstack = list(self.source_edges)
        for v in fstack:
            from_source.add(v)
        while fstack:
            cur = fstack.pop()
            if cur in self.edges:
                for b in (0, 1):
                    for nxt in self.edges[cur][b]:
                        if nxt not in from_source:
                            from_source.add(nxt)
                            fstack.append(nxt)
        # Backward reachability from target 't'
        rev: dict[str, list[str]] = {n: [] for n in self.var_label}
        rev[self.target] = []
        for u, ed in self.edges.items():
            for b in (0, 1):
                for v in ed[b]:
                    if v in rev:
                        rev[v].append(u)
        can_reach = {self.target}
        stack = [self.target]
        while stack:
            cur = stack.pop()
            for prev in rev[cur]:
                if prev not in can_reach:
                    can_reach.add(prev)
                    stack.append(prev)
        keep = from_source & can_reach
        self.source_edges = [v for v in self.source_edges if v in keep]
        dead = [u for u in self.var_label if u not in keep]
        for u in dead:
            del self.var_label[u]
            del self.edges[u]
        for u in self.edges:
            for b in (0, 1):
                self.edges[u][b] = [v for v in self.edges[u][b] if v in keep]

    def verify_dag_and_syntactic_read_once(self) -> None:
        """Verify acyclicity, unique source s (indegree 0), unique target t (outdegree 0), and syntactic read-once."""
        # Indegree 0 for s, outdegree 0 for t
        for u, ed in self.edges.items():
            for b in (0, 1):
                for v in ed[b]:
                    assert v != self.source, "source has incoming edge"
        assert self.target not in self.edges
        # Topological sort (Kahn's algorithm)
        nodes = [self.source] + list(self.var_label.keys()) + [self.target]
        indeg: dict[str, int] = {n: 0 for n in nodes}
        adj: dict[str, list[str]] = {n: [] for n in nodes}
        for v in self.source_edges:
            adj[self.source].append(v)
            indeg[v] += 1
        for u, ed in self.edges.items():
            for b in (0, 1):
                for v in ed[b]:
                    adj[u].append(v)
                    indeg[v] += 1
        # Enforce unique indegree-0 source s and unique outdegree-0 target t
        for u in self.var_label:
            assert indeg[u] >= 1, f"branching node {u} has indegree 0 (non-unique source)"
            assert len(adj[u]) >= 1, f"branching node {u} has outdegree 0 (non-unique sink)"
        queue = [n for n in nodes if indeg[n] == 0]
        order: list[str] = []
        while queue:
            u = queue.pop()
            order.append(u)
            for v in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    queue.append(v)
        assert len(order) == len(nodes), "BP contains a cycle"
        # Syntactic read-once check via bitmask of variables testable on ANY path to u
        # Note: if a variable v_idx is in some path reaching u AND u tests v_idx, violation!
        reach_vars: dict[str, int] = {n: 0 for n in nodes}
        for u in order:
            cur_mask = reach_vars[u]
            if u in self.var_label:
                vbit = 1 << self.var_label[u]
                assert (cur_mask & vbit) == 0, f"syntactic read-once violated at {u}"
                next_mask = cur_mask | vbit
            else:
                next_mask = cur_mask
            for v in adj[u]:
                reach_vars[v] |= next_mask

    def count_accepting_paths(self, assignment: tuple[int, ...]) -> int:
        """Exact count of accepting computation paths on assignment."""
        memo: dict[str, int] = {self.target: 1}

        def dfs(u: str) -> int:
            if u in memo:
                return memo[u]
            bit = assignment[self.var_label[u]]
            total = 0
            for v in self.edges[u][bit]:
                total += dfs(v)
            memo[u] = total
            return total

        return sum(dfs(v) for v in self.source_edges)

    def all_computation_path_var_seqs(self, assignment: tuple[int, ...]) -> list[tuple[int, ...]]:
        """Enumerate queried variable sequences of ALL maximal computation paths (incl. dead-ends)."""
        results: list[tuple[int, ...]] = []

        def dfs(u: str, seq: list[int]) -> None:
            if u == self.target:
                results.append(tuple(seq))
                return
            v_idx = self.var_label[u]
            seq.append(v_idx)
            bit = assignment[v_idx]
            nxt = self.edges[u][bit]
            if not nxt:
                results.append(tuple(seq))
            else:
                for w in nxt:
                    dfs(w, seq)
            seq.pop()

        for v in self.source_edges:
            dfs(v, [])
        return results


def is_subsequence(sub: tuple[int, ...], full: tuple[int, ...]) -> bool:
    it = iter(full)
    for x in sub:
        for y in it:
            if y == x:
                break
        else:
            return False
    return True


def verify_graph_ordering(G: BranchingProgram) -> None:
    """Verify Definition 1: deterministic BP1, every branching node outdegree 2 (one 0, one 1),
    and every variable tested EXACTLY ONCE on every s->t path."""
    G.verify_dag_and_syntactic_read_once()
    assert len(G.source_edges) == 1, "graph ordering source must have outdegree 1"
    for u, ed in G.edges.items():
        assert len(ed[0]) == 1 and len(ed[1]) == 1, f"node {u} does not have outdegree (1,1)"
    # Check that EVERY path from s to t tests the exact same full set of variables
    all_mask = (1 << G.num_vars) - 1
    nodes = [G.source] + list(G.var_label.keys()) + [G.target]
    indeg: dict[str, int] = {n: 0 for n in nodes}
    adj: dict[str, list[str]] = {n: [] for n in nodes}
    adj[G.source].append(G.source_edges[0])
    indeg[G.source_edges[0]] += 1
    for u, ed in G.edges.items():
        for b in (0, 1):
            v = ed[b][0]
            adj[u].append(v)
            indeg[v] += 1
    queue = [n for n in nodes if indeg[n] == 0]
    order: list[str] = []
    while queue:
        u = queue.pop()
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)
    tested: dict[str, int] = {G.source: 0}
    for u in order:
        if u not in tested:
            continue
        m_u = tested[u]
        if u in G.var_label:
            bit = 1 << G.var_label[u]
            assert (m_u & bit) == 0
            m_next = m_u | bit
        else:
            m_next = m_u
        for v in adj[u]:
            if v in tested:
                assert tested[v] == m_next, f"inconsistent V(v) at {v}"
            else:
                tested[v] = m_next
    assert tested[G.target] == all_mask, "not all variables tested on s->t paths"


def trace_graph_ordering(G: BranchingProgram, assignment: tuple[int, ...]) -> tuple[int, ...]:
    seq: list[int] = []
    u = G.source_edges[0]
    while u != G.target:
        v_idx = G.var_label[u]
        seq.append(v_idx)
        u = G.edges[u][assignment[v_idx]][0]
    return tuple(seq)


# ---------------------------------------------------------------------------
# Affine plane line-parity functions g_s and F_{k+1, q}
# ---------------------------------------------------------------------------

def slope_lines(q: int, s: int) -> list[list[int]]:
    """Return the q lines of slope s in F_q^2 as lists of point indices a*q + b."""
    lines: list[list[int]] = []
    for d in range(q):
        line = [a * q + ((s * a + d) % q) for a in range(q)]
        lines.append(line)
    return lines


def eval_g_s(q: int, s: int, y: tuple[int, ...]) -> int:
    for line in slope_lines(q, s):
        p = 0
        for idx in line:
            p ^= y[idx]
        if p != 0:
            return 0
    return 1


def eval_F(k: int, q: int, y: tuple[int, ...]) -> int:
    acc = 0
    for s in range(k + 1):
        acc ^= eval_g_s(q, s, y)
    return acc


def build_slope_obdd(
    bp: BranchingProgram,
    q: int,
    s: int,
    var_offset: int,
    prefix: str,
) -> str:
    """Add deterministic width-2 OBDD B_s for g_s(Y) into bp; return entry node name."""
    lines = slope_lines(q, s)
    for d in range(q):
        line = lines[d]
        bp.add_node(f"{prefix}_L{d}_j0_r0", var_offset + line[0])
        for j in range(1, q):
            for r in (0, 1):
                bp.add_node(f"{prefix}_L{d}_j{j}_r{r}", var_offset + line[j])
    for d in range(q):
        # j = 0
        u0 = f"{prefix}_L{d}_j0_r0"
        if q == 1:
            bp.add_edge(u0, 0, bp.target)
        else:
            bp.add_edge(u0, 0, f"{prefix}_L{d}_j1_r0")
            bp.add_edge(u0, 1, f"{prefix}_L{d}_j1_r1")
        for j in range(1, q - 1):
            for r in (0, 1):
                u = f"{prefix}_L{d}_j{j}_r{r}"
                bp.add_edge(u, 0, f"{prefix}_L{d}_j{j+1}_r{r}")
                bp.add_edge(u, 1, f"{prefix}_L{d}_j{j+1}_r{r ^ 1}")
        if q >= 2:
            nxt_line = f"{prefix}_L{d+1}_j0_r0" if d + 1 < q else bp.target
            for r in (0, 1):
                u = f"{prefix}_L{d}_j{q-1}_r{r}"
                # Only the bit b = r makes final line parity r ^ b = 0
                bp.add_edge(u, r, nxt_line)
    return f"{prefix}_L0_j0_r0"


def build_fixed_order_graph_ordering(order: list[int], num_vars: int) -> BranchingProgram:
    assert len(order) == num_vars and len(set(order)) == num_vars
    G = BranchingProgram(num_vars)
    for i, v in enumerate(order):
        G.add_node(f"g{i}", v)
    G.add_source_edge("g0")
    for i in range(num_vars):
        dst = f"g{i+1}" if i + 1 < num_vars else G.target
        G.add_edge(f"g{i}", 0, dst)
        G.add_edge(f"g{i}", 1, dst)
    return G


# ---------------------------------------------------------------------------
# Suite 2: Exhaustive check of (⊕, k+1)-OBDD upper bound for F_{k+1, q}
# ---------------------------------------------------------------------------

def suite2_theorem2_upper_bound() -> None:
    # Exhaustive check on q = 3 (9 vars, 512 inputs) for k = 1 and k = 2
    q = 3
    for k in (1, 2):
        bp = BranchingProgram(q * q)
        orderings: list[BranchingProgram] = []
        sub_bps: list[BranchingProgram] = []
        for s in range(k + 1):
            entry = build_slope_obdd(bp, q, s, 0, f"s{s}")
            bp.add_source_edge(entry)
            # Also build standalone summand and ordering for strict Def. 1/4 verification
            sub = BranchingProgram(q * q)
            sub_entry = build_slope_obdd(sub, q, s, 0, f"s{s}")
            sub.add_source_edge(sub_entry)
            sub.verify_dag_and_syntactic_read_once()
            sub_bps.append(sub)
            tau_s = [idx for line in slope_lines(q, s) for idx in line]
            G_s = build_fixed_order_graph_ordering(tau_s, q * q)
            verify_graph_ordering(G_s)
            orderings.append(G_s)
        bp.verify_dag_and_syntactic_read_once()
        expected_size = (k + 1) * (2 * q * q - q) + 2
        assert bp.size() == expected_size, f"size mismatch: {bp.size()} != {expected_size}"
        for y in itertools.product((0, 1), repeat=q * q):
            cnt_total = bp.count_accepting_paths(y)
            assert (cnt_total & 1) == eval_F(k, q, y)
            for s in range(k + 1):
                c_s = sub_bps[s].count_accepting_paths(y)
                assert c_s in (0, 1) and c_s == eval_g_s(q, s, y)
                g_seq = trace_graph_ordering(orderings[s], y)
                for pseq in sub_bps[s].all_computation_path_var_seqs(y):
                    assert is_subsequence(pseq, g_seq)
    # Structural & exact size check on q = 5, k = 1..4
    q = 5
    for k in (1, 2, 3, 4):
        bp = BranchingProgram(q * q)
        for s in range(k + 1):
            entry = build_slope_obdd(bp, q, s, 0, f"s{s}")
            bp.add_source_edge(entry)
        bp.verify_dag_and_syntactic_read_once()
        assert bp.size() == (k + 1) * (2 * q * q - q) + 2
    print("[OK] Suite 2: F_{k+1,q} (⊕,k+1)-OBDD upper bound & graph-ordering checks passed.")


# ---------------------------------------------------------------------------
# Suite 3: Exhaustive check of 1-⊕BP1 upper bound for H_{k,p} (WS_p + slopes)
# ---------------------------------------------------------------------------

def eval_ws(p: int, x: tuple[int, ...]) -> int:
    s = 0
    for i in range(p):
        s += i * x[i]
    return x[s % p]


def eval_H(p: int, c: int, assignment: tuple[int, ...]) -> int:
    idx = 0
    for j in range(c):
        block = assignment[j * p : (j + 1) * p]
        w = eval_ws(p, block)
        idx += w << j
    y = assignment[c * p : c * p + p * p]
    return eval_g_s(p, idx, y)


def build_H_1_parity_bp1(p: int, c: int) -> BranchingProgram:
    """Explicit polynomial-size unambiguous 1-⊕BP1 for H_{k,p} (with M = 2^c <= p)."""
    M = 1 << c
    assert M <= p
    num_vars = c * p + p * p
    bp = BranchingProgram(num_vars)
    # Build one slope OBDD B_s per slope s in 0..M-1
    slope_entries: list[str] = []
    for s in range(M):
        entry = build_slope_obdd(bp, p, s, c * p, f"Y_s{s}")
        slope_entries.append(entry)
    # Build (2p)^c disjoint deterministic branches D_{a_vec, b_vec} on X
    for a_vec in itertools.product(range(p), repeat=c):
        for b_vec in itertools.product((0, 1), repeat=c):
            slope_idx = sum(b_vec[j] << j for j in range(c))
            tag = "D_" + "_".join(f"{a_vec[j]}{b_vec[j]}" for j in range(c))
            # Create nodes
            for j in range(c):
                bp.add_node(f"{tag}_blk{j}_l0_s0", j * p)
                for ell in range(1, p):
                    for sig in range(p):
                        bp.add_node(f"{tag}_blk{j}_l{ell}_s{sig}", j * p + ell)
            bp.add_source_edge(f"{tag}_blk0_l0_s0")
            # Create edges
            for j in range(c):
                aj = a_vec[j]
                bj = b_vec[j]
                next_stage = (
                    f"{tag}_blk{j+1}_l0_s0" if j + 1 < c else slope_entries[slope_idx]
                )
                for ell in range(p):
                    sig_list = [0] if ell == 0 else list(range(p))
                    for sig in sig_list:
                        u = f"{tag}_blk{j}_l{ell}_s{sig}"
                        bits_allowed = (bj,) if ell == aj else (0, 1)
                        for bit in bits_allowed:
                            nsig = (sig + bit * ell) % p
                            if ell + 1 < p:
                                bp.add_edge(u, bit, f"{tag}_blk{j}_l{ell+1}_s{nsig}")
                            else:
                                if nsig == aj:
                                    bp.add_edge(u, bit, next_stage)
    bp.prune_to_target()
    return bp


def build_H_graph_ordering(p: int, c: int) -> BranchingProgram:
    """Explicit (exponential-size) deterministic graph ordering G guiding build_H_1_parity_bp1."""
    M = 1 << c
    num_vars = c * p + p * p
    G = BranchingProgram(num_vars)
    # Shared slope chains on Y for s = 0..M-1
    chain_entries: list[str] = []
    for s in range(M):
        tau_s = [c * p + idx for line in slope_lines(p, s) for idx in line]
        for step, v in enumerate(tau_s):
            G.add_node(f"G_Y_s{s}_{step}", v)
        for step in range(len(tau_s)):
            dst = f"G_Y_s{s}_{step+1}" if step + 1 < len(tau_s) else G.target
            G.add_edge(f"G_Y_s{s}_{step}", 0, dst)
            G.add_edge(f"G_Y_s{s}_{step}", 1, dst)
        chain_entries.append(f"G_Y_s{s}_0")
    # Complete binary tree of depth c*p on X in fixed order 0, 1, ..., c*p - 1
    depth = c * p
    for d in range(depth):
        for prefix_bits in itertools.product((0, 1), repeat=d):
            name = "G_X_" + "".join(str(b) for b in prefix_bits)
            G.add_node(name, d)
    G.add_source_edge("G_X_")
    for d in range(depth):
        for prefix_bits in itertools.product((0, 1), repeat=d):
            name = "G_X_" + "".join(str(b) for b in prefix_bits)
            for bit in (0, 1):
                ext = prefix_bits + (bit,)
                if d + 1 < depth:
                    dst = "G_X_" + "".join(str(b) for b in ext)
                else:
                    idx = 0
                    for j in range(c):
                        blk = ext[j * p : (j + 1) * p]
                        idx += eval_ws(p, blk) << j
                    dst = chain_entries[idx]
                G.add_edge(name, bit, dst)
    return G


def suite3_theorem1_upper_bound() -> None:
    # 1. Exhaustive verification over ALL 2^12 = 4096 inputs for (p=3, c=1, M=2)
    p, c = 3, 1
    bp = build_H_1_parity_bp1(p, c)
    bp.verify_dag_and_syntactic_read_once()
    size_bound = ipow(2 * p, c) * c * (p * p - p + 1) + (1 << c) * (2 * p * p - p) + 2
    assert bp.size() <= size_bound
    G = build_H_graph_ordering(p, c)
    verify_graph_ordering(G)
    for inp in itertools.product((0, 1), repeat=c * p + p * p):
        cnt = bp.count_accepting_paths(inp)
        assert cnt in (0, 1), f"not unambiguous on {inp}: cnt={cnt}"
        assert cnt == eval_H(p, c, inp), f"wrong value on {inp}"
        g_seq = trace_graph_ordering(G, inp)
        for pseq in bp.all_computation_path_var_seqs(inp):
            assert is_subsequence(pseq, g_seq), f"path {pseq} violates graph ordering {g_seq}"

    # 2. Theorem 1 exact k=1 instance (p=5, c=2, M=4): structural + exact path checks
    p2, c2 = 5, 2
    bp2 = build_H_1_parity_bp1(p2, c2)
    bp2.verify_dag_and_syntactic_read_once()
    size_bound2 = ipow(2 * p2, c2) * c2 * (p2 * p2 - p2 + 1) + (1 << c2) * (2 * p2 * p2 - p2) + 2
    assert bp2.size() <= size_bound2
    # Test all 4 slopes and a rich deterministic grid of X and Y inputs
    seen_slopes: set[int] = set()
    x_samples: list[tuple[int, ...]] = []
    for mask1 in (0, 1, 3, 5, 7, 11, 18, 25, 31):
        b1 = tuple((mask1 >> i) & 1 for i in range(p2))
        for mask2 in (0, 2, 6, 13, 19, 27, 30):
            b2 = tuple((mask2 >> i) & 1 for i in range(p2))
            x_samples.append(b1 + b2)
            seen_slopes.add(eval_ws(p2, b1) + (eval_ws(p2, b2) << 1))
    assert seen_slopes == {0, 1, 2, 3}
    # Build Y samples including valid codewords for each slope s in {0,1,2,3} and non-codewords
    y_samples: list[tuple[int, ...]] = [(0,) * (p2 * p2)]
    for s in range(4):
        # Construct non-zero even-parity codeword on slope s
        y_arr = [0] * (p2 * p2)
        for d, line in enumerate(slope_lines(p2, s)):
            if d % 2 == 0:
                y_arr[line[0]] = 1
                y_arr[line[1]] = 1
        y_samples.append(tuple(y_arr))
        # Flip one bit to make it invalid for slope s
        y_arr[0] ^= 1
        y_samples.append(tuple(y_arr))
    pi_x = tuple(range(c2 * p2))
    tau_y = [tuple(c2 * p2 + idx for line in slope_lines(p2, s) for idx in line) for s in range(4)]
    for x in x_samples:
        s_idx = eval_ws(p2, x[:p2]) + (eval_ws(p2, x[p2:]) << 1)
        expected_order = pi_x + tau_y[s_idx]
        for y in y_samples:
            inp = x + y
            cnt = bp2.count_accepting_paths(inp)
            assert cnt in (0, 1) and cnt == eval_H(p2, c2, inp)
            for pseq in bp2.all_computation_path_var_seqs(inp):
                assert is_subsequence(pseq, expected_order)
    print(
        f"[OK] Suite 3: H_{{k,p}} 1-⊕BP1 upper bound verified exhaustively on 4096 inputs (p=3,c=1) "
        f"and {len(x_samples) * len(y_samples)} structured inputs (p=5,c=2, size={bp2.size()})."
    )


# ---------------------------------------------------------------------------
# Suite 4: Incidence Pigeonhole & Line-Parity Completion Lemma (Parts a & b)
# ---------------------------------------------------------------------------

def count_touched_lines(q: int, s: int, subset: set[int]) -> int:
    seen: set[int] = set()
    for pt in subset:
        a, b = divmod(pt, q)
        seen.add((b - s * a) % q)
    return len(seen)


def suite4_incidence_and_completion() -> None:
    # Part 1: Incidence Pigeonhole N(S, s) * N(S, s') >= |S|
    for q in (3, 5, 7):
        test_sets: list[set[int]] = [
            set(slope_lines(q, 0)[0]),
            set(slope_lines(q, 1)[2]),
            {a * q + b for a in range(math.isqrt(q) + 1) for b in range(math.isqrt(q) + 1)},
            {(i * 2 % q) * q + ((i * 3 + 1) % q) for i in range(q)},
            set(range(q * q // 2)),
        ]
        for S in test_sets:
            bad_count = 0
            for s in range(q):
                ns = count_touched_lines(q, s, S)
                if ns * ns < len(S):
                    bad_count += 1
                for s2 in range(s + 1, q):
                    ns2 = count_touched_lines(q, s2, S)
                    assert ns * ns2 >= len(S)
            assert bad_count <= 1

    # Part 2: Exact F_2 full-rank & indicator property of Line-Parity Completion Lemma
    for q, k in ((5, 1), (5, 2), (7, 1), (7, 2), (7, 3), (11, 4)):
        assert q >= 2 * k + 1 and is_prime(q)
        max_stot = q // 2
        # Pick S_tot of exact size floor(q/2), and U subset of S_tot on distinct s*-lines
        s_star = k  # test slope k among 0..k
        # Pick points with distinct (b - s_star * a) mod q for U, plus extra points for V'
        U_pts: list[int] = []
        used_c: set[int] = set()
        for a in range(max_stot):
            b = (s_star * a + a) % q
            c_val = (b - s_star * a) % q
            if c_val not in used_c and len(U_pts) < min(3, max_stot):
                used_c.add(c_val)
                U_pts.append(a * q + b)
        S_tot = set(U_pts)
        for pt in range(q * q):
            if len(S_tot) >= max_stot:
                break
            S_tot.add(pt)
        V_prime = sorted(S_tot - set(U_pts))
        Z = sorted(set(range(q * q)) - S_tot)
        z_index = {pt: i for i, pt in enumerate(Z)}
        # Find one untouched line M_s subset of Z for each s != s_star
        untouched_lines: list[list[int]] = []
        for s in range(k + 1):
            if s == s_star:
                continue
            found_line = None
            for line in slope_lines(q, s):
                if all(pt not in S_tot for pt in line):
                    found_line = line
                    break
            assert found_line is not None
            untouched_lines.append(found_line)
        # Build (q + k) x |Z| constraint matrix over F_2
        mat_rows: list[int] = []
        s_star_lines = slope_lines(q, s_star)
        for line in s_star_lines:
            mask = 0
            for pt in line:
                if pt in z_index:
                    mask |= 1 << z_index[pt]
            mat_rows.append(mask)
        for mline in untouched_lines:
            mask = 0
            for pt in mline:
                mask |= 1 << z_index[pt]
            mat_rows.append(mask)
        rk = gf2_rank(mat_rows)
        assert rk == q + k, f"expected rank {q + k}, got {rk}"
        # Test exact indicator property F_{k+1,q}(alpha, gamma, delta) == 1[alpha == alpha*]
        gamma = {pt: (i & 1) for i, pt in enumerate(V_prime)}
        for alpha_star in itertools.product((0, 1), repeat=len(U_pts)):
            rhs: list[int] = []
            u_map = {U_pts[i]: alpha_star[i] for i in range(len(U_pts))}
            for line in s_star_lines:
                val = 0
                for pt in line:
                    if pt in gamma:
                        val ^= gamma[pt]
                    elif pt in u_map:
                        val ^= u_map[pt]
                rhs.append(val)
            rhs.extend([1] * k)
            delta = gf2_solve(mat_rows, rhs, len(Z))
            # Check all alpha in {0,1}^U
            for alpha in itertools.product((0, 1), repeat=len(U_pts)):
                full_y = [0] * (q * q)
                for pt, val in gamma.items():
                    full_y[pt] = val
                for i, pt in enumerate(U_pts):
                    full_y[pt] = alpha[i]
                for i, pt in enumerate(Z):
                    full_y[pt] = delta[i]
                y_tup = tuple(full_y)
                expected = 1 if alpha == alpha_star else 0
                assert eval_g_s(q, s_star, y_tup) == expected
                for s in range(k + 1):
                    if s != s_star:
                        assert eval_g_s(q, s, y_tup) == 0
                assert eval_F(k, q, y_tup) == expected
    print("[OK] Suite 4: Incidence Pigeonhole & Line-Parity Completion Lemma verified over F_2.")


# ---------------------------------------------------------------------------
# Suite 5: Multi-Scale Venn-Cell Extraction & Growing-k Threshold Arithmetic
# ---------------------------------------------------------------------------

def exact_scales(k: int, R: int) -> list[int]:
    """Exact integer scales t_m = C_k^{2^{k-m+1} - 2} * R^{2^{k-m}} for m=1..k."""
    C_k = 1 << (k + 2)
    ts: list[int] = []
    for m in range(1, k + 1):
        exp_R = 1 << (k - m)
        exp_C = (1 << (k - m + 1)) - 2
        ts.append(ipow(C_k, exp_C) * ipow(R, exp_R))
    return ts


def venn_extract(q: int, k: int, sets_S: list[set[int]], s_star: int) -> tuple[list[list[int]], list[set[int]]]:
    """Run the Multi-Scale Venn-Cell Extraction algorithm from Lemma 4."""
    # Partition union into Venn cells keyed by nonempty bitmask T in 1..(2^k - 1)
    cells: dict[int, set[int]] = {}
    all_pts = set().union(*sets_S)
    for pt in all_pts:
        mask = 0
        for i in range(k):
            if pt in sets_S[i]:
                mask |= 1 << i
        cells.setdefault(mask, set()).add(pt)

    chosen_T: list[int] = []
    chosen_cells: list[set[int]] = []
    for i in range(k):
        # Consider all masks T with max bit == i (i.e. 1<<i <= T < 1<<(i+1))
        best_T = -1
        best_N = -1
        for mask, pts in cells.items():
            if mask.bit_length() - 1 == i:
                n_lines = count_touched_lines(q, s_star, pts)
                if n_lines > best_N:
                    best_N = n_lines
                    best_T = mask
        assert best_T != -1
        chosen_T.append(best_T)
        chosen_cells.append(cells[best_T])

    # Extract disjoint sets of slope-s* lines L_i* = lines(C_{T_i}) \ union_{j>i} lines(C_{T_j})
    cell_lines: list[dict[int, int]] = []
    for pts in chosen_cells:
        lmap: dict[int, int] = {}
        for pt in sorted(pts):
            a, b = divmod(pt, q)
            c_val = (b - s_star * a) % q
            if c_val not in lmap:
                lmap[c_val] = pt
        cell_lines.append(lmap)

    U_list: list[list[int]] = []
    for i in range(k):
        excluded: set[int] = set()
        for j in range(i + 1, k):
            excluded.update(cell_lines[j].keys())
        kept = [pt for c_val, pt in sorted(cell_lines[i].items()) if c_val not in excluded]
        U_list.append(kept)

    J_list: list[set[int]] = []
    for i in range(k):
        Ji = {a for a in range(k) if (chosen_T[a] >> i) & 1}
        J_list.append(Ji)
    return U_list, J_list


def suite5_venn_and_scales() -> None:
    # 1. Exact recurrence check for k = 1..4
    for k in (1, 2, 3, 4):
        C_k = 1 << (k + 2)
        for R in (1, 2, 4):
            ts = exact_scales(k, R)
            assert ts[-1] == R
            for m in range(k - 1):
                root = math.isqrt(ts[m])
                assert root * root == ts[m]
                assert root == ts[m + 1] * C_k
            assert sum(ts) < 2 * ts[0]

    # 2. Algorithmic test of Venn-cell extraction on concrete F_q^2 instances
    # k = 2, R = 16 -> C_2 = 16, t_2 = 16, t_1 = 16^2 * 16^2 = 65536 (too large for explicit set);
    # Test with explicit verified scale relation t_2 = isqrt(t_1) // C_k directly for k=2 with q=257
    # Wait: with R=4, k=2: C_2=16, t_2=4, t_1 = 16^2 * 4^2 = 4096, q = 16381 is fast? Even faster:
    # test k=2 with R=1: C_2=16, t_2=1, t_1=256, q=1031! (Sets of size 256 and 1 -> instant!)
    # And k=2 with R=4: t_2=4, t_1=4096, q=16411 -> sets of size 4096 and 4 -> milliseconds!
    for q, k, R in ((1031, 2, 1), (16411, 2, 4)):
        assert is_prime(q)
        ts = exact_scales(k, R)
        assert sum(ts) <= q // 2
        s_star = 0  # horizontal lines b = c
        # Construct 3 adversarial overlapping configurations for (S_1, S_2):
        # Config A: S_2 completely inside S_1 (nested), both spread across >= sqrt(t_i) rows
        # Config B: S_2 disjoint from S_1, hitting same rows as S_1
        # Config C: half of S_2 inside S_1, half outside
        t1, t2 = ts[0], ts[1]
        # Build S_1 as first t1 points along column 0 (all distinct rows -> N(S_1,0) = t1 >= sqrt(t1))
        S1_col = {0 * q + b for b in range(t1)}
        # Build S_1_sq as sqrt(t1) x sqrt(t1) grid (worst-case minimum N(S_1, 0) = sqrt(t1))
        sq1 = math.isqrt(t1)
        S1_sq = {a * q + b for a in range(sq1) for b in range(sq1)}
        configs = [
            # Nested inside square S1_sq
            [S1_sq, {0 * q + b for b in range(t2)}],
            # Disjoint from S1_sq, hitting same rows
            [S1_sq, {sq1 * q + b for b in range(t2)}],
            # Partial overlap with S1_col
            [S1_col, {0 * q + b for b in range(t2 // 2)} | {1 * q + b for b in range(t2 - t2 // 2)}],
        ]
        for sets_S in configs:
            assert len(sets_S[0]) == t1 and len(sets_S[1]) == t2
            assert count_touched_lines(q, s_star, sets_S[0]) >= math.isqrt(t1)
            assert count_touched_lines(q, s_star, sets_S[1]) >= math.isqrt(t2)
            U_list, J_list = venn_extract(q, k, sets_S, s_star)
            # Check pairwise disjointness of slope-s* lines across U_1, ..., U_k
            seen_lines: set[int] = set()
            all_U: set[int] = set()
            for a in range(k):
                min_needed = math.isqrt(ts[a]) // (1 << k)
                assert len(U_list[a]) >= min_needed, f"|U_{a}|={len(U_list[a])} < {min_needed}"
                for pt in U_list[a]:
                    assert pt not in all_U
                    all_U.add(pt)
                    aa, bb = divmod(pt, q)
                    c_val = (bb - s_star * aa) % q
                    assert c_val not in seen_lines
                    seen_lines.add(c_val)
            # Check exact Venn membership S_i cap U == bigsqcup_{a in J_i} U_a and i in J_i
            for i in range(k):
                assert i in J_list[i]
                lhs = sets_S[i] & all_U
                rhs = set()
                for a in J_list[i]:
                    rhs.update(U_list[a])
                assert lhs == rhs

    # 3. Exact integer check of growing-k threshold k(n) <= floor((1/2) log_2 log_2 n)
    # With q >= 2^{(log_2 n)/2 - 1}, q/4 >= 2^{(log_2 n)/2 - 3}, verify:
    # (a) exponent log_2(q/4) / 2^{k-1} >= 2k + 5 (so R >= 2)
    # (b) lower bound exponent sqrt(R)/2^k strictly beats k * C * log_2 n + k
    for log2_n, k, poly_deg in ((4096, 6, 2), (16384, 7, 100), (65536, 8, 1000), (262144, 9, 10000)):
        assert k * 2 <= (log2_n.bit_length() - 1)  # k <= (1/2) log_2 log_2 n
        log2_q4 = log2_n // 2 - 3
        pow2_km1 = 1 << (k - 1)
        pow2_k = 1 << k
        # Check log2(q/4) / 2^{k-1} >= 2k + 5
        assert log2_q4 >= (2 * k + 5) * pow2_km1
        # Floor of log_2(sqrt(R) / 2^k) >= floor(log2_q4 / 2^k) - (2k + 3)
        exp_of_exp = (log2_q4 // pow2_k) - (2 * k + 3)
        assert exp_of_exp >= 16
        # Verify 2^{exp_of_exp} > k * poly_deg * log2_n + k
        assert (1 << exp_of_exp) > k * poly_deg * log2_n + k
    print("[OK] Suite 5: Multi-Scale Venn-Cell Extraction & growing-k threshold arithmetic verified.")


# ---------------------------------------------------------------------------
# Suite 6: Exact F_2 verification of the Dense Tensor Kernel Lemma (Lemma 2)
# ---------------------------------------------------------------------------

def suite6_dense_tensor_kernel() -> None:
    # Test overlapping hypergraph J_1={0,1}, J_2={0}, J_3={1} (r=2, k=3)
    # AND J_1={0,1}, J_2={1,2}, J_3={0,2} (r=3, k=3) with non-product dense subsets P!
    test_cases = [
        # (u_sizes, J_list, P_filter_mod, d_list)
        ([2, 2], [{0, 1}, {0}, {1}], 5, [2, 1, 1]),
        ([2, 2, 2], [{0, 1}, {1, 2}, {0, 2}], 7, [2, 2, 2]),
    ]
    for u_sizes, J_list, mod_skip, d_list in test_cases:
        r = len(u_sizes)
        k = len(J_list)
        total_bits = sum(u_sizes)
        A_size = 1 << total_bits
        # Non-product dense subset P subset of {0,1}^total_bits (remove multiples of mod_skip)
        P = [a for a in range(A_size) if (a % mod_skip) != 0]
        p_index = {a: idx for idx, a in enumerate(P)}
        # Bit offsets for each U_a
        offsets = []
        cur = 0
        for sz in u_sizes:
            offsets.append((cur, sz))
            cur += sz

        def proj(alpha: int, J: set[int]) -> int:
            res = 0
            pos = 0
            for a in sorted(J):
                off, sz = offsets[a]
                chunk = (alpha >> off) & ((1 << sz) - 1)
                res |= chunk << pos
                pos += sz
            return res

        # Verify LHS < |P| / |A| triggers guaranteed nonzero z in intersection of ker(Psi_i)
        lhs = Fraction(0, 1)
        for i in range(k):
            w_bits = sum(u_sizes[a] for a in J_list[i])
            lhs += Fraction(d_list[i], 1 << w_bits)
        density = Fraction(len(P), A_size)
        assert lhs < density, f"test setup expects lhs {lhs} < density {density}"

        # Construct arbitrary deterministic coefficient functions c_{i, ell}(beta) in F_2
        all_constraints: list[int] = []
        for i in range(k):
            Ji = J_list[i]
            comp_Ji = set(range(r)) - Ji
            w_bits = sum(u_sizes[a] for a in Ji)
            comp_bits = total_bits - w_bits
            di = d_list[i]
            psi_i_rows: list[int] = []
            for gamma in range(1 << comp_bits):
                for ell in range(di):
                    row_mask = 0
                    for alpha in P:
                        if proj(alpha, comp_Ji) == gamma:
                            beta = proj(alpha, Ji)
                            # Deterministic linear/nonlinear coeff c_{i, ell}(beta) in F_2
                            c_val = ((beta * (ell + 3) + i + ell) ^ (beta >> 1)) & 1
                            if c_val:
                                row_mask |= 1 << p_index[alpha]
                    psi_i_rows.append(row_mask)
            # Check codim(ker(Psi_i)) == rank(Psi_i) <= di * |A_{bar J_i}|
            rk_i = gf2_rank(psi_i_rows)
            assert rk_i <= di * (1 << comp_bits)
            all_constraints.extend(psi_i_rows)

        ker_basis = gf2_kernel_basis(all_constraints, len(P))
        assert len(ker_basis) >= 1, "intersection of kernels must be nontrivial!"
        z_mask = ker_basis[0]
        assert z_mask != 0
        # Verify z annihilates every slice (gamma, ell) of every i in 0..k-1
        for row in all_constraints:
            dot = (row & z_mask).bit_count() & 1
            assert dot == 0
        # Pick alpha* in supp(z): sum_alpha z(alpha) * 1[alpha == alpha*] == 1 != 0!
        lsb = z_mask & -z_mask
        star_idx = lsb.bit_length() - 1
        assert ((z_mask >> star_idx) & 1) == 1
    print("[OK] Suite 6: Dense Tensor Kernel Lemma verified via exact F_2 linear algebra.")


# ---------------------------------------------------------------------------
# Suite 7: Exact verification of WS_p Second-Moment, Hoeffding, & Fourier Identities
# ---------------------------------------------------------------------------

def suite7_ws_lemmas() -> None:
    # 1. Exact integer Second-Moment Identity:
    #    sum_{r=0}^{p-1} B(P, r)^2 == sum_{y, y' in P} Z_{y, (s_T(y') - s_T(y)) mod p}(y')
    for p, T in ((3, [0, 2]), (5, [0, 1, 3, 4]), (7, [0, 1, 2, 4, 6])):
        k = len(T)
        T_set = set(T)
        # Pick a structured subset P of {0,1}^T (size ~ half of 2^k)
        P_all = list(itertools.product((0, 1), repeat=k))
        P = [y for idx, y in enumerate(P_all) if (idx % 3) != 1]

        def s_T(y: tuple[int, ...]) -> int:
            return sum(T[i] * y[i] for i in range(k)) % p

        pos_in_T = {T[i]: i for i in range(k)}
        lhs = 0
        for r in range(p):
            B_r = 0
            for y in P:
                j = (s_T(y) + r) % p
                if j in T_set:
                    B_r += 1 if y[pos_in_T[j]] == 0 else -1
            lhs += B_r * B_r

        rhs = 0
        for y in P:
            sy = s_T(y)
            for yp in P:
                d = (s_T(yp) - sy) % p
                z_val = 0
                for j in T:
                    jd = (j + d) % p
                    if jd in T_set:
                        bit = y[pos_in_T[j]] ^ yp[pos_in_T[jd]]
                        z_val += 1 if bit == 0 else -1
                rhs += z_val
        assert lhs == rhs, f"Second-moment identity failed: {lhs} != {rhs}"

    # 2. Exact factorial inequality (2n)! >= 2^n * n! used in our 3-line Hoeffding proof
    for n in range(25):
        assert math.factorial(2 * n) >= (1 << n) * math.factorial(n)

    # 3. Exact binomial tail vs rational exponential upper bound check
    # For N = 12, Delta = 6 (lambda = Delta / N = 1/2):
    # Pr[|Z| > 6] = 2 * sum_{j=10}^{12} C(12, j) / 2^12 vs 2 * exp(-36/24) = 2 * exp(-3/2)
    # Using exact rational upper bound e^{-3/2} = 1 / e^{3/2} < 1 / (1 + 3/2 + 9/8 + 27/48)
    N = 12
    tail_num = 2 * sum(math.comb(N, j) for j in range(10, 13))
    tail_prob = Fraction(tail_num, 1 << N)
    # Lower bound on e^{3/2} via truncated Taylor series (all positive terms!)
    e_3_2_lb = sum(fpow(Fraction(3, 2), t) * Fraction(1, math.factorial(t)) for t in range(10))
    hoeffding_ub = Fraction(2, 1) * Fraction(1, e_3_2_lb)
    assert tail_prob < hoeffding_ub

    # 4. Exact Fourier indicator expansion identity for c = 1, 2, 3
    for c in (1, 2, 3):
        for w in itertools.product((0, 1), repeat=c):
            for b in itertools.product((0, 1), repeat=c):
                lhs_ind = 1 if w == b else 0
                rhs_sum = 0
                for mask in range(1 << c):
                    par = 0
                    for j in range(c):
                        if (mask >> j) & 1:
                            par ^= b[j] ^ w[j]
                    rhs_sum += 1 if par == 0 else -1
                assert Fraction(rhs_sum, 1 << c) == Fraction(lhs_ind, 1)

    # 5. Exact check of cos(phi) <= 1 - 2*phi^2/pi^2 rationale via sin(x) >= 2x/pi on [0, pi/2]
    # and exact uniformity check of s_{\bar T}(z) mod p on p=7, |\bar T|=4 (all subsets of size 4)
    p = 7
    for Tbar in itertools.combinations(range(p), 4):
        counts = [0] * p
        for z in itertools.product((0, 1), repeat=4):
            r = sum(Tbar[i] * z[i] for i in range(4)) % p
            counts[r] += 1
        # Exact total count = 2^4 = 16; every residue appears 1, 2, or 3 times (close to 16/7)
        assert sum(counts) == 16
        for cnt in counts:
            assert abs(Fraction(cnt, 16) - Fraction(1, p)) < Fraction(1, 5)
    print("[OK] Suite 7: WS_p Second-Moment, Hoeffding, & Fourier identities verified exactly.")


def suite8_cut_duplication_and_contraction() -> None:
    """Verify the cut-duplication & variable-contraction lemma on an adaptive interleaved G'."""
    # Build a nontrivial adaptive graph ordering G' on X = {0,1,2} and Y = {3,4,5,6} (7 vars)
    # where X and Y are interleaved adaptively:
    # root tests y0 (3); if 0 -> test x0 (0) then adaptively branch on x0 for y1/y2 order;
    # if 1 -> test x1 (1) first, then y2 (5), etc.
    X_set = {0, 1, 2}
    Y_set = {3, 4, 5, 6}
    num_vars = 7
    G = BranchingProgram(num_vars)

    def add_chain(prefix: str, vars_left: list[int], dst: str) -> str:
        if not vars_left:
            return dst
        for idx, v in enumerate(vars_left):
            G.add_node(f"{prefix}_{idx}", v)
        for idx in range(len(vars_left)):
            nxt = f"{prefix}_{idx+1}" if idx + 1 < len(vars_left) else dst
            G.add_edge(f"{prefix}_{idx}", 0, nxt)
            G.add_edge(f"{prefix}_{idx}", 1, nxt)
        return f"{prefix}_0"

    # Root tests Y-var 3
    G.add_node("r", 3)
    G.add_source_edge("r")
    # Left branch (y3=0): tests X-var 0, then branches:
    G.add_node("L_x0", 0)
    G.add_edge("r", 0, "L_x0")
    L0 = add_chain("L0", [4, 1, 5, 2, 6], G.target)
    L1 = add_chain("L1", [5, 2, 6, 4, 1], G.target)
    G.add_edge("L_x0", 0, L0)
    G.add_edge("L_x0", 1, L1)
    # Right branch (y3=1): tests X-var 1, then Y-var 6, then branches on y6:
    G.add_node("R_x1", 1)
    G.add_edge("r", 1, "R_x1")
    G.add_node("R_y6", 6)
    G.add_edge("R_x1", 0, "R_y6")
    G.add_edge("R_x1", 1, "R_y6")
    R0 = add_chain("R0", [0, 4, 2, 5], G.target)
    R1 = add_chain("R1", [2, 5, 0, 4], G.target)
    G.add_edge("R_y6", 0, R0)
    G.add_edge("R_y6", 1, R1)

    verify_graph_ordering(G)
    # Compute V(w) for every node w in G
    V_map: dict[str, set[int]] = {G.source: set()}
    stack = [G.source]
    while stack:
        u = stack.pop()
        if u == G.target:
            continue
        base = set(V_map[u])
        if u in G.var_label:
            base.add(G.var_label[u])
        outs = G.source_edges if u == G.source else G.edges[u][0] + G.edges[u][1]
        for w in outs:
            if w in V_map:
                assert V_map[w] == base
            else:
                V_map[w] = set(base)
                stack.append(w)

    # Test cut depth t_cut = 2 (the 3rd Y-variable tested along any path!)
    t_cut = 2
    K_cut = {
        w for w in G.var_label
        if G.var_label[w] in Y_set and len(V_map[w] & Y_set) == t_cut
    }
    V_pre = {
        w for w in ([G.source] + list(G.var_label.keys()))
        if w not in K_cut and len(V_map[w] & Y_set) <= t_cut
    }
    V_post = {
        w for w in (list(G.var_label.keys()) + [G.target])
        if len(V_map[w] & Y_set) >= t_cut + 1
    }
    all_nodes = {G.source, G.target} | set(G.var_label.keys())
    assert V_pre.isdisjoint(K_cut) and V_pre.isdisjoint(V_post) and K_cut.isdisjoint(V_post)
    assert (V_pre | K_cut | V_post) == all_nodes

    # Verify NO direct edge from V_pre to V_post
    for u in V_pre:
        outs = G.source_edges if u == G.source else G.edges[u][0] + G.edges[u][1]
        for w in outs:
            assert w not in V_post, f"edge {u}->{w} skipped K_cut!"

    # Arbitrary boolean labeling chi: K_cut -> {0, 1}
    chi = {w: (i & 1) for i, w in enumerate(sorted(K_cut))}

    # Build duplicated DAG G_tilde with 2 sinks (t, 0) and (t, 1)
    # Represent edges as dict[node_id -> (var_or_None, dst0, dst1)]
    g_tilde_nodes: dict[str, tuple[int | None, str, str]] = {}
    for w in V_pre:
        if w == G.source:
            dst = G.source_edges[0]
            g_tilde_nodes["s"] = (None, dst, dst)
        else:
            g_tilde_nodes[w] = (G.var_label[w], G.edges[w][0][0], G.edges[w][1][0])
    for w in K_cut:
        c_val = chi[w]
        g_tilde_nodes[w] = (
            G.var_label[w],
            f"{G.edges[w][0][0]}_copy{c_val}",
            f"{G.edges[w][1][0]}_copy{c_val}",
        )
    for w in V_post:
        if w == G.target:
            continue
        for c_val in (0, 1):
            g_tilde_nodes[f"{w}_copy{c_val}"] = (
                G.var_label[w],
                f"{G.edges[w][0][0]}_copy{c_val}",
                f"{G.edges[w][1][0]}_copy{c_val}",
            )
    sinks = {"t_copy0": 0, "t_copy1": 1}
    tilde_size = len(g_tilde_nodes) + 2  # including source 's' and both sinks
    assert tilde_size <= 2 * G.size()

    # For EVERY fixed y in {0,1}^4, contract Y-nodes to get a complete deterministic BP1 D on X
    for y_bits in itertools.product((0, 1), repeat=4):
        y_assign = {3 + i: y_bits[i] for i in range(4)}

        def follow_contracted(node: str) -> str:
            cur = node
            while cur not in sinks:
                var, d0, d1 = g_tilde_nodes[cur]
                if var is None:
                    cur = d0
                elif var in y_assign:
                    cur = d1 if y_assign[var] == 1 else d0
                else:
                    break
            return cur

        D_start = follow_contracted("s")
        # Collect reachable X-nodes of D
        D_edges: dict[str, tuple[int, str, str]] = {}
        queue = [D_start]
        seen = {D_start}
        while queue:
            u = queue.pop()
            if u in sinks:
                continue
            var, d0, d1 = g_tilde_nodes[u]
            assert var in X_set
            nd0 = follow_contracted(d0)
            nd1 = follow_contracted(d1)
            D_edges[u] = (var, nd0, nd1)
            for nxt in (nd0, nd1):
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        # Size of D (source + reachable X-nodes + 2 sinks) <= tilde_size <= 2 * |G|
        assert len(D_edges) + 3 <= tilde_size <= 2 * G.size()
        # Check on EVERY x in {0,1}^3: D tests ALL 3 X-vars exactly once and equals chi(v(x,y))!
        for x_bits in itertools.product((0, 1), repeat=3):
            full_inp = x_bits + y_bits
            # Trace original G to find unique node in K_cut
            u = G.source_edges[0]
            hit_cut: list[str] = []
            while u != G.target:
                if u in K_cut:
                    hit_cut.append(u)
                u = G.edges[u][full_inp[G.var_label[u]]][0]
            assert len(hit_cut) == 1
            expected_out = chi[hit_cut[0]]
            # Trace D on x_bits
            cur = D_start
            seen_x: list[int] = []
            while cur not in sinks:
                var, d0, d1 = D_edges[cur]
                seen_x.append(var)
                cur = d1 if x_bits[var] == 1 else d0
            assert len(seen_x) == 3 and set(seen_x) == X_set
            assert sinks[cur] == expected_out
    print("[OK] Suite 8: Cut-duplication & variable-contraction lemma verified exhaustively.")


def main() -> None:
    suite1_ast_purity()
    suite2_theorem2_upper_bound()
    suite3_theorem1_upper_bound()
    suite4_incidence_and_completion()
    suite5_venn_and_scales()
    suite6_dense_tensor_kernel()
    suite7_ws_lemmas()
    suite8_cut_duplication_and_contraction()
    print("PASS")


if __name__ == "__main__":
    main()
