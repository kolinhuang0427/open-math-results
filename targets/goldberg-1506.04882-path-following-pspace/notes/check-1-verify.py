"""Independent exact-arithmetic verifier for Goldberg (2015) Conjectures A & B
(arXiv:1506.04882v1) and the lex-scan counterexample in COUNTEREXAMPLE.md.

Written strictly from primary definitions in arXiv:1506.04882v1 (def:eotl,
def:reduction, def:pfa) and the construction in COUNTEREXAMPLE.md, without
reading the author's verify.py. Zero floating-point arithmetic.
"""

from __future__ import annotations

import ast
import random
import sys
from typing import Callable, Dict, List, Set, Tuple


# ---------------------------------------------------------------------------
# Exact definitions from arXiv:1506.04882v1 (def:eotl, paper.tex L167-177)
# ---------------------------------------------------------------------------

def valid_0(P: List[int], S: List[int]) -> bool:
    """Promise that 0 is a proper source: S(0) != 0 and P(S(0)) == 0."""
    s0 = S[0]
    return s0 != 0 and P[s0] == 0


def valid_0_cdt(P: List[int], S: List[int]) -> bool:
    """CDT09/FGHS promise: P(0) == 0, S(0) != 0, and P(S(0)) == 0."""
    s0 = S[0]
    return P[0] == 0 and s0 != 0 and P[s0] == 0


def build_eotl_graph(P: List[int], S: List[int]) -> Tuple[List[List[int]], List[List[int]]]:
    """Build exact directed graph G(P, S) per def:eotl.

    Arc (u, v) is included iff S(u) == v, P(v) == u, and v != 0.
    Returns (in_nbrs, out_nbrs).
    """
    N = len(P)
    assert len(S) == N
    in_nbrs: List[List[int]] = [[] for _ in range(N)]
    out_nbrs: List[List[int]] = [[] for _ in range(N)]
    for u in range(N):
        v = S[u]
        assert 0 <= v < N
        if v != 0 and P[v] == u:
            out_nbrs[u].append(v)
            in_nbrs[v].append(u)
    for v in range(N):
        assert len(in_nbrs[v]) <= 1, f"in-degree > 1 at {v}"
        assert len(out_nbrs[v]) <= 1, f"out-degree > 1 at {v}"
    return in_nbrs, out_nbrs


def eotl_solutions(P: List[int], S: List[int]) -> Tuple[Set[int], Set[int], List[List[int]]]:
    """Return (sources, sinks, out_nbrs) of G(P, S) per def:eotl (excluding 0)."""
    in_nbrs, out_nbrs = build_eotl_graph(P, S)
    sources = {v for v in range(1, len(P)) if len(in_nbrs[v]) == 0 and len(out_nbrs[v]) == 1}
    sinks = {v for v in range(1, len(P)) if len(in_nbrs[v]) == 1 and len(out_nbrs[v]) == 0}
    return sources, sinks, out_nbrs


def cdt_solutions(P: List[int], S: List[int]) -> Set[int]:
    """Return dangling-pointer solutions: v != 0 with P(S(v)) != v or S(P(v)) != v."""
    return {v for v in range(1, len(P)) if P[S[v]] != v or S[P[v]] != v}


def follow_path_from_zero(out_nbrs: List[List[int]]) -> Tuple[int, int]:
    """Follow the unique directed path from 0 until a vertex with out-degree 0.

    Returns (terminal_vertex, num_steps). Asserts no cycle is encountered.
    """
    cur = 0
    steps = 0
    seen = {0}
    while out_nbrs[cur]:
        nxt = out_nbrs[cur][0]
        assert nxt not in seen, f"cycle detected at {nxt}"
        seen.add(nxt)
        cur = nxt
        steps += 1
    return cur, steps


# ---------------------------------------------------------------------------
# Theorem 1 construction (COUNTEREXAMPLE.md)
# ---------------------------------------------------------------------------

def pack(t: int, b: int, v: int, n: int) -> int:
    return (t << (n + 1)) | (b << n) | v


def unpack(x: int, n: int) -> Tuple[int, int, int]:
    mask = (1 << n) - 1
    return (x >> (n + 1)) & 1, (x >> n) & 1, x & mask


def g_thm1(x: int, n: int) -> int:
    return x & ((1 << n) - 1)


def is_sol_local_eotl(P: List[int], S: List[int], v: int) -> bool:
    if v == 0:
        return False
    has_in = S[P[v]] == v
    has_out = S[v] != 0 and P[S[v]] == v
    return has_in ^ has_out


def is_sol_local_cdt(P: List[int], S: List[int], v: int) -> bool:
    return v != 0 and (P[S[v]] != v or S[P[v]] != v)


def f_thm1(
    P: List[int],
    S: List[int],
    n: int,
    sol_pred: Callable[[List[int], List[int], int], bool] = is_sol_local_eotl,
) -> Tuple[List[int], List[int]]:
    """Construct (P', S') on {0,1}^{n+2} directly from COUNTEREXAMPLE.md."""
    N = 1 << n
    assert n >= 1 and len(P) == N and len(S) == N
    M = 1 << (n + 2)
    Pp = [0] * M
    Sp = [0] * M

    if not valid_0(P, S):
        # Case A
        p000 = pack(0, 0, 0, n)
        p001 = pack(0, 0, 1, n)
        p110 = pack(1, 1, 0, n)
        p111 = pack(1, 1, 1, n)
        special = {p000, p001, p110, p111}
        for x in range(M):
            if x not in special:
                Pp[x] = x ^ 1
                Sp[x] = x ^ 1
        Pp[p000], Sp[p000] = p000, p110
        Pp[p110], Sp[p110] = p000, p111
        Pp[p001], Sp[p001] = p111, p111
        Pp[p111], Sp[p111] = p001, p001
        return Pp, Sp

    # Case B: Phase t = 0
    Pp[pack(0, 0, 0, n)] = pack(0, 0, 0, n)
    Sp[pack(0, 0, 0, n)] = pack(0, 1, 0, n)
    Pp[pack(0, 1, 0, n)] = pack(0, 0, 0, n)
    Sp[pack(0, 1, 0, n)] = pack(0, 0, 1, n)

    for v in range(1, N):
        nxt = pack(0, 0, v + 1, n) if v < N - 1 else pack(1, 0, 0, n)
        Pp[pack(0, 0, v, n)] = pack(0, 1, v - 1, n)
        Sp[pack(0, 1, v, n)] = nxt
        if not sol_pred(P, S, v):
            Sp[pack(0, 0, v, n)] = pack(0, 1, v, n)
            Pp[pack(0, 1, v, n)] = pack(0, 0, v, n)
        else:
            Sp[pack(0, 0, v, n)] = pack(0, 0, v, n)
            Pp[pack(0, 1, v, n)] = pack(0, 1, v, n)

    # Phase t = 1, b = 0
    Pp[pack(1, 0, 0, n)] = pack(0, 1, N - 1, n)
    Sp[pack(1, 0, 0, n)] = pack(1, 0, S[0], n)
    for u in range(1, N):
        Pp[pack(1, 0, u, n)] = pack(1, 0, P[u], n)
        Sp[pack(1, 0, u, n)] = pack(1, 0, S[u], n)

    # Phase t = 1, b = 1
    for u in range(N):
        Pp[pack(1, 1, u, n)] = pack(1, 1, u ^ 1, n)
        Sp[pack(1, 1, u, n)] = pack(1, 1, u ^ 1, n)

    return Pp, Sp


def fp_np_lex_min_thm1(
    P: List[int],
    S: List[int],
    n: int,
    sol_pred: Callable[[List[int], List[int], int], bool] = is_sol_local_eotl,
) -> Tuple[int, int]:
    """Simulate exact FP^NP binary search using n adaptive queries to L_EoL."""
    lo, hi = 1, (1 << n) - 1
    queries = 0
    while lo < hi:
        mid = (lo + hi) // 2
        queries += 1
        # Oracle query: valid_0(P,S) and exists v in [1..mid] with sol_pred(v)
        ans = valid_0(P, S) and any(sol_pred(P, S, v) for v in range(1, mid + 1))
        if ans:
            hi = mid
        else:
            lo = mid + 1
    assert queries <= n
    return lo, queries


def check_thm1_instance(P: List[int], S: List[int], n: int, check_cdt_mode: bool = False) -> str:
    """Verify Theorem 1 (and optionally CDT09 variant) on one instance."""
    Pp, Sp = f_thm1(P, S, n, is_sol_local_eotl)
    src_p, snk_p, out_p = eotl_solutions(Pp, Sp)
    sol_p = src_p | snk_p

    # 0 must be a proper source with P'(0)=0 and P'(S'(0))=0
    assert valid_0_cdt(Pp, Sp), f"valid_0_cdt failed on f(I): n={n}, P={P}, S={S}"

    if not valid_0(P, S):
        # Case A check
        expected = {pack(1, 1, 0, n)}
        assert sol_p == expected and snk_p == expected and not src_p
        x_star, steps = follow_path_from_zero(out_p)
        assert x_star == pack(1, 1, 0, n) and steps == 1
        assert g_thm1(x_star, n) == 0
        # Check no spurious dangling pointers outside {x_star}
        assert cdt_solutions(Pp, Sp) == expected
        return "caseA"

    # Case B check
    src, snk, _ = eotl_solutions(P, S)
    sol = src | snk
    assert sol, "valid_0 implies non-empty solution set"

    # Check local predicate exactness (Claim 1)
    for v in range(1 << n):
        assert is_sol_local_eotl(P, S, v) == (v in sol)

    # Check exact solution set of f(I)
    expected_src = {pack(0, 1, v, n) for v in sol} | {pack(1, 0, v, n) for v in src}
    expected_snk = {pack(0, 0, v, n) for v in sol} | {pack(1, 0, v, n) for v in snk}
    assert src_p == expected_src, f"src mismatch: {src_p} != {expected_src}"
    assert snk_p == expected_snk, f"snk mismatch: {snk_p} != {expected_snk}"

    # Check g maps every solution of f(I) to a solution of I
    for y in sol_p:
        assert g_thm1(y, n) in sol

    # Check path-following reaches x* = (0, 0, v*) in 2*v* steps
    v_star = min(sol)
    x_star, steps = follow_path_from_zero(out_p)
    assert x_star == pack(0, 0, v_star, n)
    assert steps == 2 * v_star
    assert x_star in snk_p
    assert g_thm1(x_star, n) == v_star

    # Check FP^NP binary search
    found_v, q = fp_np_lex_min_thm1(P, S, n, is_sol_local_eotl)
    assert found_v == v_star and q <= n

    # Check CDT09/FGHS compatibility when P(0) == 0
    if valid_0_cdt(P, S):
        cdt_sol = cdt_solutions(P, S)
        cdt_p_unmod = cdt_solutions(Pp, Sp)
        # Every dangling pointer in f(I) (even with unmodified isSol_I) maps to a CDT solution of I!
        for y in cdt_p_unmod:
            assert g_thm1(y, n) in cdt_sol, f"spurious dangling pointer {unpack(y, n)} on CDT instance"
        assert cdt_p_unmod == (
            {pack(0, 0, v, n) for v in sol}
            | {pack(0, 1, v, n) for v in sol}
            | {pack(1, 0, v, n) for v in cdt_sol}
        )

        if check_cdt_mode:
            Pp_c, Sp_c = f_thm1(P, S, n, is_sol_local_cdt)
            assert valid_0_cdt(Pp_c, Sp_c)
            cdt_p_mod = cdt_solutions(Pp_c, Sp_c)
            expected_cdt_p = {
                pack(t, b, v, n)
                for v in cdt_sol
                for (t, b) in ((0, 0), (0, 1), (1, 0))
            }
            assert cdt_p_mod == expected_cdt_p
            _, _, out_pc = eotl_solutions(Pp_c, Sp_c)
            v_cdt = min(cdt_sol)
            xc, sc = follow_path_from_zero(out_pc)
            assert xc == pack(0, 0, v_cdt, n) and sc == 2 * v_cdt
            assert g_thm1(xc, n) == v_cdt
            found_vc, qc = fp_np_lex_min_thm1(P, S, n, is_sol_local_cdt)
            assert found_vc == v_cdt and qc <= n

    return "caseB"


# ---------------------------------------------------------------------------
# Explicit Boolean Gate-DAG compiler for Theorem 1 Case B (proves O(|P|+|S|+n))
# ---------------------------------------------------------------------------

class CircuitDAG:
    """Simple Boolean circuit DAG with ops: INPUT, CONST, NOT, AND, OR, XOR."""

    def __init__(self, num_inputs: int) -> None:
        self.num_inputs = num_inputs
        # Each gate is (op, a, b)
        self.gates: List[Tuple[str, int, int]] = [("INPUT", i, -1) for i in range(num_inputs)]
        self.const0 = self._add("CONST", 0, -1)
        self.const1 = self._add("CONST", 1, -1)

    def _add(self, op: str, a: int, b: int = -1) -> int:
        idx = len(self.gates)
        self.gates.append((op, a, b))
        return idx

    def size(self) -> int:
        """Number of non-input, non-constant logic gates."""
        return len(self.gates) - self.num_inputs - 2

    def bnot(self, a: int) -> int:
        return self._add("NOT", a)

    def band(self, a: int, b: int) -> int:
        return self._add("AND", a, b)

    def bor(self, a: int, b: int) -> int:
        return self._add("OR", a, b)

    def bxor(self, a: int, b: int) -> int:
        return self._add("XOR", a, b)

    def mux(self, sel: int, when1: int, when0: int) -> int:
        return self.bor(self.band(sel, when1), self.band(self.bnot(sel), when0))

    def mux_vec(self, sel: int, v1: List[int], v0: List[int]) -> List[int]:
        assert len(v1) == len(v0)
        return [self.mux(sel, a, b) for a, b in zip(v1, v0)]

    def eq_vec(self, a: List[int], b: List[int]) -> int:
        assert len(a) == len(b)
        acc = self.const1
        for x, y in zip(a, b):
            bit_eq = self.bnot(self.bxor(x, y))
            acc = self.band(acc, bit_eq)
        return acc

    def is_zero(self, a: List[int]) -> int:
        return self.eq_vec(a, [self.const0] * len(a))

    def is_all_ones(self, a: List[int]) -> int:
        return self.eq_vec(a, [self.const1] * len(a))

    def inc_vec(self, a: List[int]) -> List[int]:
        """a + 1 mod 2^n (LSB-first)."""
        out: List[int] = []
        carry = self.const1
        for bit in a:
            out.append(self.bxor(bit, carry))
            carry = self.band(bit, carry)
        return out

    def dec_vec(self, a: List[int]) -> List[int]:
        """a - 1 mod 2^n (LSB-first)."""
        out: List[int] = []
        borrow = self.const1
        for bit in a:
            out.append(self.bxor(bit, borrow))
            borrow = self.band(self.bnot(bit), borrow)
        return out

    def embed_truth_table(self, table: List[int], in_bits: List[int]) -> List[int]:
        """Build a small Boolean circuit for an n-bit -> n-bit function."""
        n = len(in_bits)
        assert len(table) == (1 << n)
        out = [self.const0] * n
        for x, y in enumerate(table):
            match = self.const1
            for i in range(n):
                lit = in_bits[i] if ((x >> i) & 1) else self.bnot(in_bits[i])
                match = self.band(match, lit)
            for j in range(n):
                if (y >> j) & 1:
                    out[j] = self.bor(out[j], match)
        return out

    def eval_outputs(self, inp_bits: List[int], outputs: List[int]) -> List[int]:
        assert len(inp_bits) == self.num_inputs
        vals = [0] * len(self.gates)
        for i, (op, a, b) in enumerate(self.gates):
            if op == "INPUT":
                vals[i] = inp_bits[a]
            elif op == "CONST":
                vals[i] = a
            elif op == "NOT":
                vals[i] = 1 - vals[a]
            elif op == "AND":
                vals[i] = vals[a] & vals[b]
            elif op == "OR":
                vals[i] = vals[a] | vals[b]
            elif op == "XOR":
                vals[i] = vals[a] ^ vals[b]
            else:
                raise ValueError(f"unknown op {op}")
        return [vals[o] for o in outputs]


def build_thm1_caseb_circuit(P: List[int], S: List[int], n: int) -> Tuple[CircuitDAG, List[int], List[int]]:
    """Build explicit Boolean DAG for Case B (P', S') on n+2 bits (LSB-first: v_0..v_{n-1}, b, t)."""
    assert valid_0(P, S)
    dag = CircuitDAG(n + 2)
    v = list(range(n))          # LSB-first
    b = n
    t = n + 1
    c0, c1 = dag.const0, dag.const1
    zero_n = [c0] * n

    def eval_P(x: List[int]) -> List[int]:
        return dag.embed_truth_table(P, x)

    def eval_S(x: List[int]) -> List[int]:
        return dag.embed_truth_table(S, x)

    # Local isSol_I(v): 4 oracle evaluations of (P, S)
    pv = eval_P(v)
    spv = eval_S(pv)
    sv = eval_S(v)
    psv = eval_P(sv)
    v_is_zero = dag.is_zero(v)
    v_nz = dag.bnot(v_is_zero)
    v_is_max = dag.is_all_ones(v)
    has_in = dag.band(v_nz, dag.eq_vec(spv, v))
    has_out = dag.band(dag.bnot(dag.is_zero(sv)), dag.eq_vec(psv, v))
    is_sol = dag.band(v_nz, dag.bxor(has_in, has_out))

    vm1 = dag.dec_vec(v)
    vp1 = dag.inc_vec(v)
    v_xor1 = [dag.bxor(v[0], c1)] + v[1:]
    s0_bits = [(S[0] >> i) & 1 for i in range(n)]
    s0_vec = [c1 if bit else c0 for bit in s0_bits]
    max_vec = [c1] * n

    # Phase t=0, b=0:
    # P'(0,0,v) = (0,0,0) if v==0 else (0,1,v-1)
    p_00 = dag.mux_vec(v_is_zero, zero_n + [c0, c0], vm1 + [c1, c0])
    # S'(0,0,v) = (0,1,0) if v==0 else ((0,0,v) if is_sol else (0,1,v))
    s_00 = dag.mux_vec(
        v_is_zero,
        zero_n + [c1, c0],
        dag.mux_vec(is_sol, v + [c0, c0], v + [c1, c0]),
    )

    # Phase t=0, b=1:
    # P'(0,1,v) = (0,0,0) if v==0 else ((0,1,v) if is_sol else (0,0,v))
    p_01 = dag.mux_vec(
        v_is_zero,
        zero_n + [c0, c0],
        dag.mux_vec(is_sol, v + [c1, c0], v + [c0, c0]),
    )
    # S'(0,1,v) = (1,0,0) if v==N-1 else (0,0,v+1)
    s_01 = dag.mux_vec(v_is_max, zero_n + [c0, c1], vp1 + [c0, c0])

    # Phase t=1, b=0:
    p_10 = dag.mux_vec(v_is_zero, max_vec + [c1, c0], pv + [c0, c1])
    s_10 = dag.mux_vec(v_is_zero, s0_vec + [c0, c1], sv + [c0, c1])

    # Phase t=1, b=1:
    p_11 = v_xor1 + [c1, c1]
    s_11 = v_xor1 + [c1, c1]

    p_out = dag.mux_vec(t, dag.mux_vec(b, p_11, p_10), dag.mux_vec(b, p_01, p_00))
    s_out = dag.mux_vec(t, dag.mux_vec(b, s_11, s_10), dag.mux_vec(b, s_01, s_00))
    return dag, p_out, s_out


# ---------------------------------------------------------------------------
# Theorem 2 construction verification on toy total NP/PPAD problems
# ---------------------------------------------------------------------------

def build_and_check_thm2(
    m: int,
    R_X: Callable[[int], bool],
    P0: List[int],
    S0: List[int],
    n0: int,
    g0: Callable[[int], int],
    inst_len: int,
) -> int:
    """Verify Theorem 2 reduction (f_X, g_X) on a concrete instance I of X."""
    assert m >= 0 and n0 >= 1 and len(P0) == (1 << n0) and len(S0) == (1 << n0)
    assert valid_0(P0, S0)
    src0, snk0, _ = eotl_solutions(P0, S0)
    sol0 = src0 | snk0
    assert sol0
    for u in sol0:
        assert 0 <= g0(u) < (1 << m) and R_X(g0(u)), "base reduction (f0, g0) must be valid"

    k = max(m + 1, n0, inst_len)
    assert k >= 1 and (1 << m) <= (1 << (k - 1)) <= (1 << k) - 1
    K = 1 << k
    N0 = 1 << n0
    M_sol = 1 << m

    S_I = {v for v in range(M_sol) if R_X(v)}
    assert S_I, "X must be total"

    M = 1 << (k + 2)
    Pp = [0] * M
    Sp = [0] * M

    # Phase t = 0
    Pp[pack(0, 0, 0, k)] = pack(0, 0, 0, k)
    Sp[pack(0, 0, 0, k)] = pack(0, 1, 0, k)
    Pp[pack(0, 1, 0, k)] = pack(0, 0, 0, k)
    Sp[pack(0, 1, 0, k)] = pack(0, 0, 1, k)
    for w in range(1, K):
        nxt = pack(0, 0, w + 1, k) if w < K - 1 else pack(1, 0, 0, k)
        Pp[pack(0, 0, w, k)] = pack(0, 1, w - 1, k)
        Sp[pack(0, 1, w, k)] = nxt
        hit = (1 <= w <= M_sol) and R_X(w - 1)
        if not hit:
            Sp[pack(0, 0, w, k)] = pack(0, 1, w, k)
            Pp[pack(0, 1, w, k)] = pack(0, 0, w, k)
        else:
            Sp[pack(0, 0, w, k)] = pack(0, 0, w, k)
            Pp[pack(0, 1, w, k)] = pack(0, 1, w, k)

    # Phase t = 1, b = 0
    Pp[pack(1, 0, 0, k)] = pack(0, 1, K - 1, k)
    Sp[pack(1, 0, 0, k)] = pack(1, 0, S0[0], k)
    for u in range(1, N0):
        Pp[pack(1, 0, u, k)] = pack(1, 0, P0[u], k)
        Sp[pack(1, 0, u, k)] = pack(1, 0, S0[u], k)
    for u in range(N0, K):
        assert (u ^ 1) >= N0 and (u ^ 1) < K
        Pp[pack(1, 0, u, k)] = pack(1, 0, u ^ 1, k)
        Sp[pack(1, 0, u, k)] = pack(1, 0, u ^ 1, k)

    # Phase t = 1, b = 1
    for u in range(K):
        Pp[pack(1, 1, u, k)] = pack(1, 1, u ^ 1, k)
        Sp[pack(1, 1, u, k)] = pack(1, 1, u ^ 1, k)

    def g_X(y: int) -> int:
        t, b, w = unpack(y, k)
        if t == 0:
            return w - 1
        assert b == 0 and w < N0
        return g0(w)

    assert valid_0_cdt(Pp, Sp)
    src_p, snk_p, out_p = eotl_solutions(Pp, Sp)
    sol_p = src_p | snk_p
    expected_sol_p = (
        {pack(0, 0, v + 1, k) for v in S_I}
        | {pack(0, 1, v + 1, k) for v in S_I}
        | {pack(1, 0, u, k) for u in sol0}
    )
    assert sol_p == expected_sol_p
    for y in sol_p:
        assert g_X(y) in S_I

    # No spurious dangling pointers if base instance is CDT-valid
    if valid_0_cdt(P0, S0):
        cdt0 = cdt_solutions(P0, S0)
        cdt_p = cdt_solutions(Pp, Sp)
        assert cdt_p == (
            {pack(0, 0, v + 1, k) for v in S_I}
            | {pack(0, 1, v + 1, k) for v in S_I}
            | {pack(1, 0, u, k) for u in cdt0}
        )

    v_star = min(S_I)
    x_star, steps = follow_path_from_zero(out_p)
    assert x_star == pack(0, 0, v_star + 1, k)
    assert x_star in snk_p
    assert steps == 2 * (v_star + 1)
    assert g_X(x_star) == v_star

    # FP^NP binary search over v in [0..2^m - 1] in exactly m queries
    lo, hi = 0, M_sol - 1
    q = 0
    while lo < hi:
        mid = (lo + hi) // 2
        q += 1
        if any(R_X(v) for v in range(mid + 1)):
            hi = mid
        else:
            lo = mid + 1
    assert lo == v_star and q == m
    return k


def make_adversarial_instances(n: int) -> List[Tuple[str, List[int], List[int]]]:
    N = 1 << n
    insts: List[Tuple[str, List[int], List[int]]] = []

    # 1. Unique solution at v = 1 (shortest path)
    P = [0] * N
    S = [0] * N
    S[0], P[1] = 1, 0
    # 2-cycles on remaining vertices (N-2 is even)
    for u in range(2, N):
        P[u] = u ^ 1
        S[u] = u ^ 1
    insts.append((f"n{n}_unique_at_1", P, S))

    # 2. Unique solution at v = N - 1 (longest path, single chain 0->1->...->N-1)
    P = [0] * N
    S = [0] * N
    for u in range(N - 1):
        S[u] = u + 1
        P[u + 1] = u
    insts.append((f"n{n}_unique_at_max", P, S))

    # 3. Unique solution at v = N - 1 with self-loops on 1..N-2 (CDT-valid, 0->N-1)
    P = list(range(N))
    S = list(range(N))
    S[0], P[N - 1] = N - 1, 0
    S[N - 1] = 0  # edge targeting 0 while P[0]=0
    insts.append((f"n{n}_selfloops_edge_to_0_cdt", P, S))

    # 4. Edge targeting 0 WITH P[0] = u != 0 (def:eotl valid, non-CDT)
    P = list(range(N))
    S = list(range(N))
    S[0], P[N - 1] = N - 1, 0
    S[N - 1], P[0] = 0, N - 1
    insts.append((f"n{n}_edge_to_0_P0_nonzero", P, S))

    # 5. Half self-loops and P(u)=0 with S(0)!=u and dangling isolated vertices before v*
    if n >= 2:
        P = [0] * N
        S = [0] * N
        S[0], P[N - 1] = N - 1, 0
        S[N - 1] = N - 1  # half self-loop at sink N-1
        # u = 1: both dangling (S(1)=2, P(2)=3 -> no out; P(1)=0, S(0)=N-1 -> no in)
        if N >= 4:
            S[1], P[1] = 2, 0
            S[2], P[2] = 2, 1 if N == 4 else 3
            for u in range(3, N - 1):
                P[u], S[u] = u, u
            # Fix u=2 if N>4 so P(2)=3 doesn't match S(3)=3
            insts.append((f"n{n}_both_dangling_before_vstar", P, S))

    # 6. Source solution smaller than sink solution (0->N-1, source at 1->2 sink)
    if n >= 2:
        P = list(range(N))
        S = list(range(N))
        S[0], P[N - 1] = N - 1, 0
        S[N - 1] = N - 1
        S[1], P[2] = 2, 1
        P[1], S[2] = 0, 0
        insts.append((f"n{n}_source_min_sol", P, S))

    # 7. Adjacent solutions at every vertex 1..N-1 (0->1, 2->3, ..., N-2->N-1? wait N-1 is odd)
    # 0->1 (sink 1), and for odd pairs (2,3), (4,5), ... (N-2, N-1) -> 2->3 makes 2 source, 3 sink!
    if n >= 2:
        P = [0] * N
        S = [0] * N
        S[0], P[1] = 1, 0
        S[1] = 0
        for u in range(2, N, 2):
            S[u] = u + 1
            P[u + 1] = u
            P[u] = 0
            S[u + 1] = 0
        insts.append((f"n{n}_all_nonzero_are_sols", P, S))

    # 8. Pure cycle not containing 0, with sink at N-1
    if n >= 2:
        P = [0] * N
        S = [0] * N
        S[0], P[N - 1] = N - 1, 0
        S[N - 1] = N - 1
        cyc = list(range(1, N - 1))
        L = len(cyc)
        for i, u in enumerate(cyc):
            S[u] = cyc[(i + 1) % L]
            P[cyc[(i + 1) % L]] = u
        insts.append((f"n{n}_pure_cycle_before_vstar", P, S))

    # 9. Invalid Case A instances
    P_a1 = [0] * N
    S_a1 = [0] * N  # S(0) == 0
    insts.append((f"n{n}_caseA_S0_zero", P_a1, S_a1))

    P_a2 = [0] * N
    S_a2 = [0] * N
    S_a2[0] = 1
    P_a2[1] = 1  # P(S(0)) != 0
    insts.append((f"n{n}_caseA_PS0_bad", P_a2, S_a2))

    return insts


def check_no_floats(path: str) -> None:
    """Verify this script contains zero float literals and zero true-division ops."""
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal found at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' found at line {node.lineno}")


def shortlex_encode(s: str) -> int:
    return (1 << len(s)) + (int(s, 2) if s else 0)


def shortlex_decode(w: int) -> str:
    assert w >= 1
    bl = w.bit_length()
    rem = w - (1 << (bl - 1))
    return format(rem, f"0{bl - 1}b") if bl > 1 else ""


def build_and_check_thm2_shortlex(
    m: int,
    S_I: Set[str],
    P0: List[int],
    S0: List[int],
    n0: int,
    g0: Callable[[int], str],
    inst_len: int,
) -> int:
    """Verify Pass-2 Theorem 2 bijective shortlex encoding e(s) = 2^|s| + val(s)."""
    assert m >= 0 and n0 >= 1 and len(P0) == (1 << n0) and len(S0) == (1 << n0)
    assert valid_0(P0, S0) and S_I
    for s in S_I:
        assert len(s) <= m and all(ch in "01" for ch in s)
        assert shortlex_decode(shortlex_encode(s)) == s
    # Verify bijection on {0,1}^{<= m} -> {1..2^{m+1}-1}
    seen_codes = {}
    for ln in range(m + 1):
        for bits in range(1 << ln):
            s = format(bits, f"0{ln}b") if ln > 0 else ""
            w = shortlex_encode(s)
            assert 1 <= w <= (1 << (m + 1)) - 1
            assert shortlex_decode(w) == s
            assert w not in seen_codes
            seen_codes[w] = s
    assert len(seen_codes) == (1 << (m + 1)) - 1

    src0, snk0, _ = eotl_solutions(P0, S0)
    sol0 = src0 | snk0
    for u in sol0:
        assert g0(u) in S_I

    k = max(m + 2, n0, inst_len)
    assert k >= 2 and (1 << (m + 1)) - 1 < (1 << k)
    K = 1 << k
    N0 = 1 << n0
    M = 1 << (k + 2)
    Pp = [0] * M
    Sp = [0] * M

    # Phase t = 0
    Pp[pack(0, 0, 0, k)] = pack(0, 0, 0, k)
    Sp[pack(0, 0, 0, k)] = pack(0, 1, 0, k)
    Pp[pack(0, 1, 0, k)] = pack(0, 0, 0, k)
    Sp[pack(0, 1, 0, k)] = pack(0, 0, 1, k)
    max_e = (1 << (m + 1)) - 1
    for w in range(1, K):
        nxt = pack(0, 0, w + 1, k) if w < K - 1 else pack(1, 0, 0, k)
        Pp[pack(0, 0, w, k)] = pack(0, 1, w - 1, k)
        Sp[pack(0, 1, w, k)] = nxt
        hit = (1 <= w <= max_e) and (shortlex_decode(w) in S_I)
        if not hit:
            Sp[pack(0, 0, w, k)] = pack(0, 1, w, k)
            Pp[pack(0, 1, w, k)] = pack(0, 0, w, k)
        else:
            Sp[pack(0, 0, w, k)] = pack(0, 0, w, k)
            Pp[pack(0, 1, w, k)] = pack(0, 1, w, k)

    # Phase t = 1, b = 0
    Pp[pack(1, 0, 0, k)] = pack(0, 1, K - 1, k)
    Sp[pack(1, 0, 0, k)] = pack(1, 0, S0[0], k)
    for u in range(1, N0):
        Pp[pack(1, 0, u, k)] = pack(1, 0, P0[u], k)
        Sp[pack(1, 0, u, k)] = pack(1, 0, S0[u], k)
    for u in range(N0, K):
        assert (u ^ 1) >= N0
        Pp[pack(1, 0, u, k)] = pack(1, 0, u ^ 1, k)
        Sp[pack(1, 0, u, k)] = pack(1, 0, u ^ 1, k)

    # Phase t = 1, b = 1
    for u in range(K):
        Pp[pack(1, 1, u, k)] = pack(1, 1, u ^ 1, k)
        Sp[pack(1, 1, u, k)] = pack(1, 1, u ^ 1, k)

    def g_X(y: int) -> str:
        t, b, w = unpack(y, k)
        if t == 0:
            return shortlex_decode(w)
        assert b == 0 and w < N0
        return g0(w)

    assert valid_0_cdt(Pp, Sp)
    src_p, snk_p, out_p = eotl_solutions(Pp, Sp)
    sol_p = src_p | snk_p
    e_codes = {shortlex_encode(s) for s in S_I}
    expected = (
        {pack(0, 0, w, k) for w in e_codes}
        | {pack(0, 1, w, k) for w in e_codes}
        | {pack(1, 0, u, k) for u in sol0}
    )
    assert sol_p == expected
    for y in sol_p:
        assert g_X(y) in S_I

    s_star = min(S_I, key=shortlex_encode)
    e_star = shortlex_encode(s_star)
    x_star, steps = follow_path_from_zero(out_p)
    assert x_star == pack(0, 0, e_star, k) and x_star in snk_p
    assert steps == 2 * e_star
    assert g_X(x_star) == s_star

    # Binary search over r in [1..2^{m+1}-1] takes at most m+1 queries
    lo, hi = 1, max_e
    q = 0
    while lo < hi:
        mid = (lo + hi) // 2
        q += 1
        if any(shortlex_encode(s) <= mid for s in S_I):
            hi = mid
        else:
            lo = mid + 1
    assert lo == e_star and shortlex_decode(lo) == s_star and q <= m + 1
    return k


def main() -> int:
    check_no_floats(__file__)

    counts: Dict[str, int] = {"caseA": 0, "caseB": 0, "cdt": 0, "dag": 0, "thm2": 0}

    # 1. Exhaustive n = 1 (all 16 instances)
    for s0 in range(2):
        for s1 in range(2):
            for p0 in range(2):
                for p1 in range(2):
                    res = check_thm1_instance([p0, p1], [s0, s1], 1, check_cdt_mode=True)
                    counts[res] += 1
                    if valid_0_cdt([p0, p1], [s0, s1]):
                        counts["cdt"] += 1
    assert counts["caseB"] == 4 and counts["caseA"] == 12

    # 2. Exhaustive n = 2 (all 65,536 instances: 12,288 Case B + 53,248 Case A)
    n2_b = 0
    n2_a = 0
    n2_cdt = 0
    for s_code in range(256):
        S = [(s_code >> (2 * i)) & 3 for i in range(4)]
        for p_code in range(256):
            P = [(p_code >> (2 * i)) & 3 for i in range(4)]
            res = check_thm1_instance(P, S, 2, check_cdt_mode=True)
            if res == "caseB":
                n2_b += 1
            else:
                n2_a += 1
            if valid_0_cdt(P, S):
                n2_cdt += 1
    assert n2_b == 12288 and n2_a == 53248 and n2_cdt == 3072
    counts["caseB"] += n2_b
    counts["caseA"] += n2_a
    counts["cdt"] += n2_cdt

    # 3. Adversarial + random instances for n = 3, 4, 5
    rng = random.Random(20261212)
    for n in (3, 4, 5):
        N = 1 << n
        for name, P, S in make_adversarial_instances(n):
            res = check_thm1_instance(P, S, n, check_cdt_mode=True)
            counts[res] += 1
            if valid_0_cdt(P, S):
                counts["cdt"] += 1
        num_rand = 400 if n <= 4 else 150
        for _ in range(num_rand):
            P = [rng.randrange(N) for _ in range(N)]
            S = [rng.randrange(N) for _ in range(N)]
            # Force half to be valid_0 (and half of those CDT-valid)
            mode = rng.randrange(4)
            if mode in (0, 1):
                s0 = rng.randrange(1, N)
                S[0] = s0
                P[s0] = 0
                if mode == 1:
                    P[0] = 0
            res = check_thm1_instance(P, S, n, check_cdt_mode=True)
            counts[res] += 1
            if valid_0_cdt(P, S):
                counts["cdt"] += 1

    # 4. Explicit Boolean gate-DAG verification for n = 1, 2, 3
    max_dag_size = {}
    for n in (1, 2, 3):
        N = 1 << n
        samples = [
            (name, P, S)
            for name, P, S in make_adversarial_instances(n)
            if valid_0(P, S)
        ]
        if n == 1:
            samples.append(("n1_alt", [0, 0], [1, 1]))
        for name, P, S in samples:
            dag, p_out, s_out = build_thm1_caseb_circuit(P, S, n)
            Pp_ref, Sp_ref = f_thm1(P, S, n, is_sol_local_eotl)
            for x in range(1 << (n + 2)):
                inp_bits = [(x >> i) & 1 for i in range(n + 2)]
                pv = sum(bit << i for i, bit in enumerate(dag.eval_outputs(inp_bits, p_out)))
                sv = sum(bit << i for i, bit in enumerate(dag.eval_outputs(inp_bits, s_out)))
                assert pv == Pp_ref[x], f"DAG P' mismatch on {name} x={x}: {pv} != {Pp_ref[x]}"
                assert sv == Sp_ref[x], f"DAG S' mismatch on {name} x={x}: {sv} != {Sp_ref[x]}"
            counts["dag"] += 1
            max_dag_size[n] = max(max_dag_size.get(n, 0), dag.size())

    # 5. Theorem 2 verification across boundary regimes
    # 5a. m=0, n0=1, inst_len=0 -> k=1 (2^m = 1 = 2^k - 1)
    k1 = build_and_check_thm2(0, lambda v: v == 0, [0, 0], [1, 0], 1, lambda u: 0, 0)
    assert k1 == 1
    counts["thm2"] += 1

    # 5b. m=1, n0=2, inst_len=1 -> k=2 (2^m = 2 = 2^{k-1}, v*=0 and v*=1)
    build_and_check_thm2(1, lambda v: True, [0, 0, 1, 2], [1, 2, 3, 0], 2, lambda u: u & 1, 1)
    build_and_check_thm2(1, lambda v: v == 1, [0, 0, 1, 2], [1, 2, 3, 0], 2, lambda u: 1, 1)
    counts["thm2"] += 2

    # 5c. m=2, n0=1, inst_len=2 -> k=3 (2^{n0}=2 < 2^k=8 padding 2-cycles)
    for target in ({0}, {3}, {1, 3}):
        build_and_check_thm2(
            2,
            lambda v, t=target: v in t,
            [0, 0],
            [1, 0],
            1,
            lambda u, t=target: min(t),
            2,
        )
        counts["thm2"] += 1

    # 5d. m=3, n0=2, inst_len=1 -> k=4 (both 2^m < 2^k - 1 and 2^{n0} < 2^k)
    for target in ({0}, {5}, {7}, {2, 6, 7}):
        # base EoL has source at 2 (2->3) and sink at 1 (0->1)
        P0 = [0, 0, 0, 2]
        S0 = [1, 0, 3, 0]
        g_map = {1: max(target), 2: min(target), 3: max(target)}
        build_and_check_thm2(
            3,
            lambda v, t=target: v in t,
            P0,
            S0,
            2,
            lambda u, gm=g_map: gm[u],
            1,
        )
        counts["thm2"] += 1

    # 5e. m=2, n0=2, inst_len=5 -> k=5 (inst_len dominates)
    build_and_check_thm2(2, lambda v: v in {1, 2}, [0, 0, 1, 2], [1, 2, 3, 0], 2, lambda u: 2, 5)
    counts["thm2"] += 1

    # 6. Pass-2 Theorem 2 bijective shortlex variable-length encoding e(s) = 2^|s| + val(s)
    shortlex_cases = [
        (0, {""}, [0, 0], [1, 0], 1, lambda u: "", 0),
        (1, {"", "1"}, [0, 0], [1, 0], 1, lambda u: "1", 1),
        (2, {"0", "11"}, [0, 0, 1, 2], [1, 2, 3, 0], 2, lambda u: "11", 1),
        (2, {"01", "10", "11"}, [0, 0, 1, 2], [1, 2, 3, 0], 2, lambda u: "10", 2),
        (3, {"111"}, [0, 0], [1, 0], 1, lambda u: "111", 1),
        (2, {"", "00"}, [0, 0, 1, 2], [1, 2, 3, 0], 2, lambda u: "00", 6),
    ]
    for m_s, SI_s, P0_s, S0_s, n0_s, g0_s, il_s in shortlex_cases:
        build_and_check_thm2_shortlex(m_s, SI_s, P0_s, S0_s, n0_s, g0_s, il_s)
    counts["thm2_shortlex"] = len(shortlex_cases)

    print(
        f"PASS: zero-float check OK; "
        f"thm1_caseB={counts['caseB']} (incl. exhaustive n=1:4, n=2:12288), "
        f"thm1_caseA={counts['caseA']} (incl. exhaustive n=1:12, n=2:53248), "
        f"cdt_dual_verified={counts['cdt']}, "
        f"dag_circuits={counts['dag']} max_gates={max_dag_size}, "
        f"thm2_cases={counts['thm2']}, "
        f"thm2_shortlex={counts['thm2_shortlex']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
