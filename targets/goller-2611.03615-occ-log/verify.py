#!/usr/bin/env python3
"""
Exact zero-floating-point verification script for:
  targets/goller-2611.03615-occ-log/PROOF.md

Verifies all 6 suites:
  1. Exact rational bounds of Lemmas 3.1, 3.2, and 4.3 (fractions.Fraction, math.comb).
  2. Explicit deterministic bottom-up linear codes C_i (Psi_1, Psi_2, Psi_3) and
     amplified codes E_{b_i} for t in {2, 3, 4}, b_i in {1, 2, 4, 8}.
  3. Literal Definition D Circuit construction and exhaustive simulation of Theorem 1 (Occ_t).
  4. Exact rational recursion (t=2..6, r=2..10) and literal Definition D Circuit
     construction + exhaustive simulation of Theorem 2 (level r=2).
  5. Literal Definition D Circuit for < and +j (Lemma 5.1) and end-to-end
     regular language L_3 = c* a c* b c* a c* over {a,b,c}^6.
  6. Exact integer size and depth recurrences of Lemma 3.4 for k = 0..20.

ZERO floating-point arithmetic is used anywhere in this script.
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
from itertools import combinations, product
import math
import random
import time


# ---------------------------------------------------------------------------
# Exact integer helpers (no floats)
# ---------------------------------------------------------------------------

def ceil_log2(x: int) -> int:
    """Return ceil(log2(x)) for integer x >= 1 using exact integer bit_length."""
    assert x >= 1
    return (x - 1).bit_length()


def ceil_pow_rat(m: int, p: int, q: int) -> int:
    """Return ceil(m ** (p / q)) for integers m >= 1, p >= 0, q >= 1."""
    assert m >= 1 and p >= 0 and q >= 1
    target = m ** p
    lo, hi = 1, m + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** q >= target:
            hi = mid
        else:
            lo = mid + 1
    return lo


def bin_lsb(val: int, width: int) -> tuple[int, ...]:
    """Return LSB-first binary representation of val in width bits."""
    return tuple((val >> i) & 1 for i in range(width))


# ---------------------------------------------------------------------------
# Strict Definition D Circuit (2.tex L215-265) and Dual-Rail Compilation
# ---------------------------------------------------------------------------

class DCircuit:
    """
    Strict implementation of Göller-Manuel Definition D Circuit (2.tex L215-265):
      - G_0: input gates (pos, frozenset(Gamma)) with pos in [0, n-1], Gamma <= Sigma.
      - G_1: non-input gates with type in {'AND', 'OR'} and in-degree >= 1.
      - prec: set of directed wires (u, v) with u in G, v in G_1 (no parallel wires).
      - Verified acyclic via Kahn's topological sort.
      - G_out = {g in G_1 : out_degree(g) == 0} equals set(out), len(out) == m,
        and all entries in out are distinct.
    """

    def __init__(
        self,
        n: int,
        sigma: tuple,
        g0: set[tuple[int, frozenset]],
        g1: dict[int, tuple[str, tuple]],
        out: list[int],
    ) -> None:
        assert n >= 1
        sigma_set = frozenset(sigma)
        assert len(sigma_set) >= 1
        self.n = n
        self.sigma = sigma_set
        self.g0 = set(g0)
        self.g1 = dict(g1)
        self.out = list(out)

        # Validate G_0 gates
        for gate in self.g0:
            assert isinstance(gate, tuple) and len(gate) == 2
            pos, gamma = gate
            assert isinstance(pos, int) and 0 <= pos < n
            assert isinstance(gamma, frozenset) and gamma <= sigma_set

        # Validate G_1 gates are disjoint from G_0, types in {'AND', 'OR'}, in-deg >= 1,
        # and build prec set with no parallel wires.
        all_gates = set(self.g0) | set(self.g1.keys())
        assert len(self.g0 & set(self.g1.keys())) == 0

        prec: set[tuple[object, int]] = set()
        out_degree: dict[object, int] = {g: 0 for g in all_gates}
        in_degree: dict[int, int] = {}
        succ: dict[object, list[int]] = {g: [] for g in all_gates}

        for g, (gtype, preds) in self.g1.items():
            assert gtype in ("AND", "OR"), f"Invalid gate type: {gtype}"
            assert len(preds) >= 1, f"Gate {g} has in-degree 0"
            assert len(set(preds)) == len(preds), f"Parallel wire into gate {g}"
            in_degree[g] = len(preds)
            for p in preds:
                assert p in all_gates, f"Unknown predecessor {p} of {g}"
                edge = (p, g)
                assert edge not in prec, f"Duplicate edge {edge}"
                prec.add(edge)
                out_degree[p] += 1
                succ[p].append(g)

        self.prec = prec

        # Verify output list is a bijection [0, m-1] -> G_out
        assert len(self.out) >= 1
        assert len(set(self.out)) == len(self.out), "Duplicate gates in out"
        g_out = {g for g in self.g1 if out_degree[g] == 0}
        assert set(self.out) == g_out, (
            f"G_out mismatch: out_set={len(set(self.out))}, g_out={len(g_out)}"
        )

        # Verify acyclicity via topological sort and compute exact depths
        q = deque(self.g0)
        topo_g1: list[int] = []
        depth: dict[object, int] = {g: 0 for g in self.g0}

        while q:
            u = q.popleft()
            d_u = depth[u]
            for v in succ[u]:
                d_cand = d_u + 1
                if v not in depth or d_cand > depth[v]:
                    depth[v] = d_cand
                in_degree[v] -= 1
                if in_degree[v] == 0:
                    topo_g1.append(v)
                    q.append(v)

        assert len(topo_g1) == len(self.g1), "Cycle detected in DCircuit"
        self.topo_g1 = topo_g1
        self.depth_map = depth
        self.size = len(self.g1)
        self.depth = max(depth[g] for g in g_out)

    def eval_batch(self, words: list[tuple]) -> list[int]:
        """
        Evaluate the circuit on all words simultaneously using bit-parallel
        arbitrary-precision Python integers. Returns a list of m integers,
        where bit idx of res[r] is the output bit r on words[idx].
        """
        k = len(words)
        full_mask = (1 << k) - 1
        val: dict[object, int] = {}

        # Precompute input masks by (pos, letter) for speed
        pos_letter_mask: list[dict[object, int]] = [
            {sym: 0 for sym in self.sigma} for _ in range(self.n)
        ]
        for idx, w in enumerate(words):
            bit = 1 << idx
            for pos in range(self.n):
                pos_letter_mask[pos][w[pos]] |= bit

        for g in self.g0:
            pos, gamma = g
            m_val = 0
            pm = pos_letter_mask[pos]
            for sym in gamma:
                m_val |= pm[sym]
            val[g] = m_val & full_mask

        g1 = self.g1
        for g in self.topo_g1:
            gtype, preds = g1[g]
            if gtype == "AND":
                acc = val[preds[0]]
                for p in preds[1:]:
                    acc &= val[p]
                val[g] = acc
            else:
                acc = val[preds[0]]
                for p in preds[1:]:
                    acc |= val[p]
                val[g] = acc

        return [val[g] for g in self.out]


class DualRailBuilder:
    """
    Lemma 2.1 dual-rail De Morgan builder compiling to strict DCircuit.
    Each wire is a pair (pos_gate, neg_gate).
    """

    def __init__(self, n: int, sigma: tuple) -> None:
        self.n = n
        self.sigma = frozenset(sigma)
        self.sigma_tuple = tuple(sigma)
        self._next_id = 0
        self.g0: set[tuple[int, frozenset]] = set()
        self.g1: dict[int, tuple[str, tuple]] = {}
        self._cache: dict[tuple[str, frozenset], int] = {}
        self.const0_node = (0, frozenset())
        self.const1_node = (0, self.sigma)
        self.g0.add(self.const0_node)
        self.g0.add(self.const1_node)

    def const(self, bit: int) -> tuple[object, object]:
        if bit:
            return (self.const1_node, self.const0_node)
        return (self.const0_node, self.const1_node)

    def inp(self, pos: int, gamma: frozenset | set | tuple) -> tuple[object, object]:
        g_pos = (pos, frozenset(gamma))
        g_neg = (pos, self.sigma - frozenset(gamma))
        self.g0.add(g_pos)
        self.g0.add(g_neg)
        return (g_pos, g_neg)

    def bit_inp(self, pos: int) -> tuple[object, object]:
        return self.inp(pos, (1,))

    def not_gate(self, wire: tuple[object, object]) -> tuple[object, object]:
        return (wire[1], wire[0])

    def _new_gate(self, gtype: str, preds: tuple) -> int:
        key = (gtype, frozenset(preds))
        cached = self._cache.get(key)
        if cached is not None:
            return cached
        gid = self._next_id
        self._next_id += 1
        self.g1[gid] = (gtype, preds)
        self._cache[key] = gid
        return gid

    def _fresh_or_buffer(self, pred: object) -> int:
        gid = self._next_id
        self._next_id += 1
        self.g1[gid] = ("OR", (pred,))
        return gid

    def or_gate(self, wires: list[tuple[object, object]]) -> tuple[object, object]:
        assert len(wires) >= 1
        filtered: list[tuple[object, object]] = []
        for w in wires:
            if w[0] == self.const1_node:
                return self.const(1)
            if w[0] != self.const0_node:
                filtered.append(w)
        if not filtered:
            return self.const(0)
        pos_preds = tuple(dict.fromkeys(w[0] for w in filtered))
        neg_preds = tuple(dict.fromkeys(w[1] for w in filtered))
        p_node = pos_preds[0] if len(pos_preds) == 1 else self._new_gate("OR", pos_preds)
        n_node = neg_preds[0] if len(neg_preds) == 1 else self._new_gate("AND", neg_preds)
        return (p_node, n_node)

    def and_gate(self, wires: list[tuple[object, object]]) -> tuple[object, object]:
        assert len(wires) >= 1
        filtered: list[tuple[object, object]] = []
        for w in wires:
            if w[0] == self.const0_node:
                return self.const(0)
            if w[0] != self.const1_node:
                filtered.append(w)
        if not filtered:
            return self.const(1)
        pos_preds = tuple(dict.fromkeys(w[0] for w in filtered))
        neg_preds = tuple(dict.fromkeys(w[1] for w in filtered))
        p_node = pos_preds[0] if len(pos_preds) == 1 else self._new_gate("AND", pos_preds)
        n_node = neg_preds[0] if len(neg_preds) == 1 else self._new_gate("OR", neg_preds)
        return (p_node, n_node)

    def xor_small(self, wires: list[tuple[object, object]]) -> tuple[object, object]:
        """Exact <= 3-bit XOR in <= 2 De Morgan levels."""
        m = len(wires)
        assert 1 <= m <= 3
        if m == 1:
            return wires[0]
        if m == 2:
            a, b = wires
            return self.or_gate([
                self.and_gate([a, self.not_gate(b)]),
                self.and_gate([self.not_gate(a), b]),
            ])
        a, b, c = wires
        na, nb, nc = self.not_gate(a), self.not_gate(b), self.not_gate(c)
        return self.or_gate([
            self.and_gate([a, nb, nc]),
            self.and_gate([na, b, nc]),
            self.and_gate([na, nb, c]),
            self.and_gate([a, b, c]),
        ])

    def eq_bit(self, a: tuple[object, object], b: tuple[object, object]) -> tuple[object, object]:
        return self.or_gate([
            self.and_gate([a, b]),
            self.and_gate([self.not_gate(a), self.not_gate(b)]),
        ])

    def compile(self, output_wires: list[tuple[object, object]]) -> DCircuit:
        """Attach fresh 1-input OR output buffers and prune unreachable G_1 gates."""
        out_gates = [self._fresh_or_buffer(w[0]) for w in output_wires]
        reachable: set[int] = set()
        stack = list(out_gates)
        while stack:
            g = stack.pop()
            if g in reachable or g not in self.g1:
                continue
            reachable.add(g)
            _, preds = self.g1[g]
            for p in preds:
                if p in self.g1 and p not in reachable:
                    stack.append(p)
        pruned_g1 = {g: self.g1[g] for g in reachable}
        return DCircuit(self.n, self.sigma_tuple, self.g0, pruned_g1, out_gates)


# ---------------------------------------------------------------------------
# Suite 1: Exact rational probabilistic bounds (Lemmas 3.1, 3.2, 4.3)
# ---------------------------------------------------------------------------

def run_suite_1() -> None:
    # Lemma 3.1
    assert Fraction(3, 4) ** 9 < Fraction(1, 10)
    assert 2 * (Fraction(31, 40) ** 4) < Fraction(3, 4)
    assert Fraction(81, 256) < Fraction(1, 3)
    for exp in range(0, 11):  # b = 1, 2, 4, ..., 1024
        b = 1 << exp
        lhs = (2 ** b - 1) * (Fraction(81, 256) ** b)
        assert lhs < 1, f"Lemma 3.1 failed at b={b}: {lhs}"

    # Lemma 3.2
    for b in [1, 2, 4, 8, 16, 32]:
        assert math.factorial(b) * (3 ** b) >= b ** b
    for t in range(1, 6):
        # kappa = ceil(log_{4/3}(16*t)) via exact integers
        kappa = 1
        while (4 ** kappa) < 16 * t * (3 ** kappa):
            kappa += 1
        assert Fraction(3, 4) ** kappa <= Fraction(1, 16 * t)
        for b in [1, 2, 4, 8, 16, 32]:
            lhs = (2 ** b - 1) * math.comb(t * b, b) * (Fraction(3, 4) ** (kappa * b))
            assert lhs < 1, f"Lemma 3.2 failed at t={t}, b={b}: {lhs}"

    # Lemma 4.3
    for t in range(2, 5):
        for b in [1, 2, 4, 8]:
            lhs = math.comb(2 ** b, 2) * math.comb(2 * t * b, b) * (Fraction(1, 64 * t) ** b)
            assert lhs < 1, f"Lemma 4.3(1) failed at t={t}, b={b}: {lhs}"
            for m in range(1, t + 1):
                rhs = (2 ** ((t + 1) * m * b)) * (Fraction(1, 2) ** ((t + 1) * m * b + 1))
                assert rhs == Fraction(1, 2)

    print("Suite 1 PASS: All exact Fraction/comb bounds in Lemmas 3.1, 3.2, 4.3 verified.")


# ---------------------------------------------------------------------------
# Suite 2: Explicit Bottom-Up Codes C_i and Amplified Codes E_{b_i}
# ---------------------------------------------------------------------------

def build_bottom_up_codes(max_i: int = 3):
    """
    Construct explicit deterministic transition maps Psi_1..Psi_{max_i} (alpha=16)
    with 9-XOR reduced mod 2 to odd support S_r, and exhaustively verify
    min_{u != 0} |C_i(u)|_1 >= M_i / 4.
    Returns (C_tables, psi_supports, psi_seeds).
    """
    C_tables: list[dict[int, int]] = [{0: 0, 1: (1 << 16) - 1}]
    psi_supports: list[list[tuple[int, ...]] | None] = [None]
    psi_seeds: list[int | None] = [None]

    for i in range(1, max_i + 1):
        b = 1 << i
        M = 16 * b
        half_b = b >> 1
        half_M = M >> 1
        mask_half = (1 << half_b) - 1
        prev = C_tables[-1]
        xs = [prev[u & mask_half] | (prev[u >> half_b] << half_M) for u in range(1, 1 << b)]

        seed = 0
        while True:
            rng = random.Random(seed)
            supports: list[tuple[int, ...]] = []
            row_masks: list[int] = []
            for _ in range(M):
                mask = 0
                for _ in range(9):
                    mask ^= 1 << rng.randrange(M)
                row_masks.append(mask)
                supp = tuple(idx for idx in range(M) if (mask >> idx) & 1)
                assert len(supp) in (1, 3, 5, 7, 9)
                supports.append(supp)

            ok = True
            for x in xs:
                w = sum((x & m).bit_count() & 1 for m in row_masks)
                if w < M // 4:
                    ok = False
                    break
            if ok:
                cur = {0: 0}
                for u in range(1, 1 << b):
                    x = xs[u - 1]
                    c_val = 0
                    for r, mask in enumerate(row_masks):
                        if (x & mask).bit_count() & 1:
                            c_val |= 1 << r
                    cur[u] = c_val
                C_tables.append(cur)
                psi_supports.append(supports)
                psi_seeds.append(seed)
                break
            seed += 1

    return C_tables, psi_supports, psi_seeds


def find_amplified_code_e(
    C_table: dict[int, int], b: int, t: int, kappa: int, seed_offset: int
) -> tuple[list[tuple[int, ...]], int]:
    """
    Deterministically sample coordinate indices (i_{r,s}) in [0, 16*b - 1]
    and exhaustively verify max_{u != 0} |{r : E_b(u)_r == 0^kappa}| < b.
    """
    M = 16 * b
    N = t * b
    seed = 0
    while True:
        rng = random.Random(seed_offset + seed)
        groups = [tuple(rng.randrange(M) for _ in range(kappa)) for _ in range(N)]
        ok = True
        for u in range(1, 1 << b):
            cu = C_table[u]
            zeros = 0
            for grp in groups:
                if all(((cu >> idx) & 1) == 0 for idx in grp):
                    zeros += 1
                    if zeros >= b:
                        ok = False
                        break
            if not ok:
                break
        if ok:
            return groups, seed
        seed += 1


def run_suite_2():
    C_tables, psi_supports, psi_seeds = build_bottom_up_codes(3)
    for i in range(1, 4):
        b = 1 << i
        M = 16 * b
        min_w = min(C_tables[i][u].bit_count() for u in range(1, 1 << b))
        assert min_w >= M // 4

    # Verify E_{b_i} for t in {2, 3, 4}, b_i in {1, 2, 4, 8}
    E_tables: dict[tuple[int, int], tuple[int, list[tuple[int, ...]]]] = {}
    for t in (2, 3, 4):
        for i in range(4):
            b = 1 << i
            kappa = 4 if (t == 4 and b == 8) else 3
            groups, seed = find_amplified_code_e(
                C_tables[i], b, t, kappa, seed_offset=1000 * t + 100 * i
            )
            max_z = max(
                sum(1 for grp in groups if all(((C_tables[i][u] >> idx) & 1) == 0 for idx in grp))
                for u in range(1, 1 << b)
            )
            assert max_z < b
            E_tables[(t, i)] = (kappa, groups)

    print(
        f"Suite 2 PASS: Psi_1..3 seeds={psi_seeds[1:]} verified on all nonzero u; "
        f"E_{{b_i}} verified for t in {{2,3,4}}, b_i in {{1,2,4,8}}."
    )
    return C_tables, psi_supports, E_tables


# ---------------------------------------------------------------------------
# Suite 3: Literal D Circuit Construction & Simulation for Theorem 1 (Occ_t)
# ---------------------------------------------------------------------------

def build_occ_theorem1_builder(
    builder: DualRailBuilder,
    input_wires: list[tuple[object, object]],
    t: int,
    C_tables: list[dict[int, int]],
    psi_supports: list[list[tuple[int, ...]] | None],
    E_tables: dict[tuple[int, int], tuple[int, list[tuple[int, ...]]]],
) -> tuple[list[tuple[object, object]], int]:
    """
    Construct the literal Lemma 3.4 + root truncation dual-rail circuit
    on input_wires (length n) for Occ_t, returning (output_wires, k).
    """
    n = len(input_wires)
    ell = ceil_log2(n + 1)
    k = ceil_log2(ell)
    L = 1 << k

    if n < t:
        return [builder.const(0) for _ in range(t * ell)], k

    def eval_E_bits(i_lvl: int, u_val: int) -> list[int]:
        kappa, groups = E_tables[(t, i_lvl)]
        cu = C_tables[i_lvl][u_val]
        return [((cu >> idx) & 1) for grp in groups for idx in grp]

    def build_node(i_lvl: int, j_idx: int):
        b_i = 1 << i_lvl
        M_i = 16 * b_i

        if i_lvl == 0:
            # Base case (i = 0, b_0 = 1, M_0 = 16)
            p0_list = [input_wires[p] for p in range(n) if ((p >> j_idx) & 1) == 0]
            p1_list = [input_wires[p] for p in range(n) if ((p >> j_idx) & 1) == 1]
            z0 = builder.or_gate(p0_list) if p0_list else builder.const(0)
            z1 = builder.or_gate(p1_list) if p1_list else builder.const(0)

            chi_list = [builder.const(1)]
            u_list = [[builder.not_gate(z0)]]
            if t >= 2:
                both = builder.and_gate([z0, z1])
                chi_list.append(both)
                u_list.append([both])
            for _ in range(2, t):
                chi_list.append(builder.const(0))
                u_list.append([builder.const(0)])

            c_list = [[u_list[s][0]] * 16 for s in range(t)]
            return u_list, c_list, chi_list

        # Recursive children
        u_l, c_l, chi_l = build_node(i_lvl - 1, 2 * j_idx)
        u_r, c_r, chi_r = build_node(i_lvl - 1, 2 * j_idx + 1)

        # 1. Input-layer table Z_{B, r, sigma}(w)
        kappa, groups = E_tables[(t, i_lvl)]
        N_bi = t * b_i
        shift = j_idx * b_i
        mask_b = (1 << b_i) - 1
        # Precompute E_{b_i}(bin_B(p)) for all p in [0, n-1]
        p_by_r_sigma: list[dict[int, list[tuple[object, object]]]] = [
            {} for _ in range(N_bi)
        ]
        for p in range(n):
            u_p = (p >> shift) & mask_b
            cu = C_tables[i_lvl][u_p]
            for r_idx, grp in enumerate(groups):
                sig = 0
                for s_bit, idx in enumerate(grp):
                    if (cu >> idx) & 1:
                        sig |= 1 << s_bit
                p_by_r_sigma[r_idx].setdefault(sig, []).append(input_wires[p])

        sigma_count = 1 << kappa
        Z_table: list[list[tuple[object, object]]] = []
        for r_idx in range(N_bi):
            row = []
            d_r = p_by_r_sigma[r_idx]
            for sig in range(sigma_count):
                if sig in d_r:
                    row.append(builder.or_gate(d_r[sig]))
                else:
                    row.append(builder.const(0))
            Z_table.append(row)

        # Consistency filter A_i for repeated coordinates in grp
        consistent_sigs: list[list[int]] = []
        for r_idx, grp in enumerate(groups):
            valid = []
            for sig in range(sigma_count):
                seen: dict[int, int] = {}
                ok = True
                for s_bit, coord in enumerate(grp):
                    bit_val = (sig >> s_bit) & 1
                    if coord in seen and seen[coord] != bit_val:
                        ok = False
                        break
                    seen[coord] = bit_val
                if ok:
                    valid.append(sig)
            consistent_sigs.append(valid)

        # 2. Candidate codewords c_{q, r} = Psi_i(c'_q, c''_r)
        supports = psi_supports[i_lvl]
        assert supports is not None
        c_cand: list[list[list[tuple[object, object]]]] = [[[] for _ in range(t)] for _ in range(t)]
        for q in range(t):
            for r in range(t):
                x_wires = c_l[q] + c_r[r]
                c_qr = []
                for supp in supports:
                    # Partition supp (<= 9 elements) into <= 3 groups of <= 3
                    g_xors = [
                        builder.xor_small([x_wires[idx] for idx in supp[pos : pos + 3]])
                        for pos in range(0, len(supp), 3)
                    ]
                    c_qr.append(builder.xor_small(g_xors))
                c_cand[q][r] = c_qr

        # 3. Candidate validity flags beta_{q, r} = Mem_B(w, c_{q, r}) AND chi'_q AND chi''_r
        beta: list[list[tuple[object, object]]] = [[builder.const(0) for _ in range(t)] for _ in range(t)]
        for q in range(t):
            for r in range(t):
                c_qr = c_cand[q][r]
                clauses = [chi_l[q], chi_r[r]]
                for r_idx, grp in enumerate(groups):
                    for sig in consistent_sigs[r_idx]:
                        lits = [Z_table[r_idx][sig]]
                        seen_coords: set[int] = set()
                        for s_bit, coord in enumerate(grp):
                            if coord in seen_coords:
                                continue
                            seen_coords.add(coord)
                            bit_val = (sig >> s_bit) & 1
                            lits.append(
                                builder.not_gate(c_qr[coord]) if bit_val else c_qr[coord]
                            )
                        clauses.append(builder.or_gate(lits))
                beta[q][r] = builder.and_gate(clauses)

        # 4. Lexicographic rank selectors S_{q, r}^s
        # Order: (q', r') <_{lex} (q, r) iff r' < r or (r' == r and q' < q)
        lex_pairs = [(q, r) for r in range(t) for q in range(t)]
        S_sel: dict[tuple[int, int, int], tuple[object, object]] = {}
        for idx, (q, r) in enumerate(lex_pairs):
            pred_betas = [beta[qp][rp] for (qp, rp) in lex_pairs[:idx]]
            for s in range(t):
                if len(pred_betas) < s:
                    S_sel[(q, r, s)] = builder.const(0)
                elif idx == 0 and s == 0:
                    S_sel[(q, r, s)] = beta[q][r]
                else:
                    terms = []
                    all_indices = set(range(len(pred_betas)))
                    for comb in combinations(range(len(pred_betas)), s):
                        comb_set = set(comb)
                        term_lits = [beta[q][r]]
                        for p_i in range(len(pred_betas)):
                            if p_i in comb_set:
                                term_lits.append(pred_betas[p_i])
                            else:
                                term_lits.append(builder.not_gate(pred_betas[p_i]))
                        terms.append(builder.and_gate(term_lits))
                    S_sel[(q, r, s)] = builder.or_gate(terms)

        # 5. Multiplex outputs and codewords
        chi_out = []
        u_out = []
        c_out = []
        half_b = b_i >> 1
        for s in range(t):
            chi_out.append(builder.or_gate([S_sel[(q, r, s)] for (q, r) in lex_pairs]))
            u_s = []
            for h in range(b_i):
                if h < half_b:
                    u_s.append(
                        builder.or_gate(
                            [builder.and_gate([S_sel[(q, r, s)], u_l[q][h]]) for (q, r) in lex_pairs]
                        )
                    )
                else:
                    h2 = h - half_b
                    u_s.append(
                        builder.or_gate(
                            [builder.and_gate([S_sel[(q, r, s)], u_r[r][h2]]) for (q, r) in lex_pairs]
                        )
                    )
            u_out.append(u_s)
            c_s = []
            for mu in range(M_i):
                c_s.append(
                    builder.or_gate(
                        [builder.and_gate([S_sel[(q, r, s)], c_cand[q][r][mu]]) for (q, r) in lex_pairs]
                    )
                )
            c_out.append(c_s)

        return u_out, c_out, chi_out

    u_root, _, _ = build_node(k, 0)
    out_wires = []
    for s in range(t):
        out_wires.extend(u_root[s][:ell])
    return out_wires, k


def build_occ_theorem1(
    n: int,
    t: int,
    C_tables: list[dict[int, int]],
    psi_supports: list[list[tuple[int, ...]] | None],
    E_tables: dict[tuple[int, int], tuple[int, list[tuple[int, ...]]]],
) -> tuple[DCircuit, int, int]:
    builder = DualRailBuilder(n, (0, 1))
    in_wires = [builder.bit_inp(p) for p in range(n)]
    out_wires, k = build_occ_theorem1_builder(
        builder, in_wires, t, C_tables, psi_supports, E_tables
    )
    return builder.compile(out_wires), k, ceil_log2(n + 1)


def generate_occ_inputs(n: int, t: int) -> tuple[list[tuple[int, ...]], list[tuple[int, ...]]]:
    """Generate all comb(n, t) valid weight-t inputs and exact expected LSB outputs."""
    ell = ceil_log2(n + 1)
    words = []
    expected = []
    for ones in combinations(range(n), t):
        w = [0] * n
        exp_bits = []
        for p in ones:
            w[p] = 1
            exp_bits.extend(bin_lsb(p, ell))
        words.append(tuple(w))
        expected.append(tuple(exp_bits))
    return words, expected


def verify_circuit_outputs(circ: DCircuit, words: list[tuple], expected: list[tuple[int, ...]]) -> None:
    res = circ.eval_batch(words)
    m = len(expected[0])
    assert len(res) == m
    for r in range(m):
        exp_mask = 0
        for idx, exp in enumerate(expected):
            if exp[r]:
                exp_mask |= 1 << idx
        assert res[r] == exp_mask, f"Mismatch at output bit {r}"


def run_suite_3(C_tables, psi_supports, E_tables) -> None:
    # Ensure (1, 1) works: need (1, 0) in E_tables? Base case k=0 never queries E_tables.
    cases = [(1, 1), (3, 2), (8, 2), (16, 2), (32, 2), (12, 3), (16, 3), (8, 4)]
    metrics = []
    for n, t in cases:
        circ, k, ell = build_occ_theorem1(n, t, C_tables, psi_supports, E_tables)
        assert circ.depth <= 10 * k + 3, f"Depth {circ.depth} > {10*k+3} for ({n},{t})"
        words, expected = generate_occ_inputs(n, t)
        assert len(words) == math.comb(n, t)
        verify_circuit_outputs(circ, words, expected)
        metrics.append(f"({n},{t}):|G1|={circ.size},d={circ.depth}<={10*k+3}")
    print("Suite 3 PASS: " + "; ".join(metrics))


# ---------------------------------------------------------------------------
# Suite 4: Exact Rational Recursion & Theorem 2 (Level r=2) Circuit
# ---------------------------------------------------------------------------

def build_lt_lex(
    builder: DualRailBuilder,
    x: list[tuple[object, object]],
    y: list[tuple[object, object]],
) -> tuple[object, object]:
    """Right-to-left lexicographic comparison x <_{lex} y on LSB-first bit vectors."""
    m = len(x)
    assert len(y) == m
    eqs = [builder.eq_bit(x[r], y[r]) for r in range(m)]
    terms = []
    for k_idx in range(m):
        lits = [builder.not_gate(x[k_idx]), y[k_idx]]
        lits.extend(eqs[k_idx + 1 :])
        terms.append(builder.and_gate(lits))
    return builder.or_gate(terms)


def sort_items(
    builder: DualRailBuilder,
    items: list[list[tuple[object, object]]],
    lt_matrix: list[list[tuple[object, object]]],
) -> list[list[tuple[object, object]]]:
    """Constant-depth rank sort (6.tex L sort) given strict total order lt_matrix[d1][d2]."""
    t = len(items)
    if t == 1:
        return items
    M = len(items[0])
    # Rank[d][s] = 1 iff item d has exactly s predecessors d' != d with lt[d'][d] = 1
    rank_flags: list[list[tuple[object, object]]] = [
        [builder.const(0) for _ in range(t)] for _ in range(t)
    ]
    for d in range(t):
        others = [dp for dp in range(t) if dp != d]
        for s in range(t):
            terms = []
            for comb in combinations(others, s):
                comb_set = set(comb)
                lits = []
                for dp in others:
                    lits.append(lt_matrix[dp][d] if dp in comb_set else builder.not_gate(lt_matrix[dp][d]))
                terms.append(builder.and_gate(lits))
            rank_flags[d][s] = builder.or_gate(terms)

    sorted_items: list[list[tuple[object, object]]] = []
    for s in range(t):
        vec = []
        for h in range(M):
            vec.append(
                builder.or_gate([builder.and_gate([rank_flags[d][s], items[d][h]]) for d in range(t)])
            )
        sorted_items.append(vec)
    return sorted_items


def build_friedman_scheme(U: list[int], m: int) -> list[tuple[frozenset[int], ...]]:
    """
    Deterministically construct a (U, m)-scheme: list of m-tuples of pairwise
    disjoint subsets of U such that every m-subset of U hits all m buckets
    for at least one j.
    """
    assert len(U) >= m >= 1
    if m == 1:
        return [(frozenset(U),)]
    if m == 2 and len(U) <= 4:
        # Optimal balanced partitions for |U| <= 4
        if len(U) == 2:
            return [(frozenset([U[0]]), frozenset([U[1]]))]
        if len(U) == 3:
            return [
                (frozenset([U[0]]), frozenset([U[1], U[2]])),
                (frozenset([U[1]]), frozenset([U[2]])),
            ]
        # |U| == 4: 2 balanced partitions cover all 6 pairs!
        return [
            (frozenset([U[0], U[1]]), frozenset([U[2], U[3]])),
            (frozenset([U[0], U[2]]), frozenset([U[1], U[3]])),
        ]

    # General greedy deterministic cover
    uncovered = set(combinations(U, m))
    scheme: list[tuple[frozenset[int], ...]] = []
    rng = random.Random(777 + len(U) * 13 + m)
    while uncovered:
        best_part = None
        best_cov = set()
        for _ in range(32):
            buckets = [set() for _ in range(m)]
            for x in U:
                buckets[rng.randrange(m)].add(x)
            part = tuple(frozenset(b) for b in buckets)
            cov = {
                S for S in uncovered
                if all(len(b.intersection(S)) == 1 for b in part)
            }
            if len(cov) > len(best_cov):
                best_cov = cov
                best_part = part
        if not best_cov:
            S = next(iter(uncovered))
            best_part = tuple(frozenset([x]) for x in S)
            best_cov = {S}
        scheme.append(best_part)
        uncovered -= best_cov
    return scheme


def find_lemma43_params(b: int, t: int, max_m: int) -> tuple[int, list[list[int]], dict[int, list[tuple[int, ...]]]]:
    """
    Find and exhaustively verify E_b and Mem_T probes for Lemma 4.3.
    """
    Nb = 2 * t * b
    kappa = 2 if t == 2 else 3
    sigma_size = 1 << kappa

    # Find E_b: {0,1}^b -> Sigma_t^{Nb} with max_{x!=y} agreements < b
    seed = 0
    while True:
        rng = random.Random(5000 * t + seed)
        Eb = [[rng.randrange(sigma_size) for _ in range(Nb)] for _ in range(1 << b)]
        ok = True
        for x in range(1 << b):
            for y in range(x + 1, 1 << b):
                if sum(1 for r in range(Nb) if Eb[x][r] == Eb[y][r]) >= b:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            break
        seed += 1

    probes_by_m: dict[int, list[tuple[int, ...]]] = {}
    for m in range(1, max_m + 1):
        R_m = (t + 1) * m * b + 1
        mb = m * b
        num_V = 1 << mb
        v_blocks = [[(v >> (a * b)) & ((1 << b) - 1) for a in range(m)] for v in range(num_V)]
        pseed = 0
        while True:
            rng = random.Random(10000 * t + 100 * m + pseed)
            probes = [tuple(rng.randrange(Nb) for _ in range(m)) for _ in range(R_m)]
            pvals = [
                [tuple(Eb[v_blocks[v][a]][probes[j][a]] for a in range(m)) for j in range(R_m)]
                for v in range(num_V)
            ]
            same = [[0] * num_V for _ in range(num_V)]
            for v in range(num_V):
                pv = pvals[v]
                for q in range(num_V):
                    if q == v:
                        continue
                    pq = pvals[q]
                    mask = 0
                    for j in range(R_m):
                        if pv[j] == pq[j]:
                            mask |= 1 << j
                    same[v][q] = mask
            full = (1 << R_m) - 1
            ok = True
            for v in range(num_V):
                others = [same[v][q] for q in range(num_V) if q != v]
                # Exhaustively verify all Q of size 1..t (checking up to t covers smaller Q too)
                for q_tuple in combinations(others, min(t, len(others))):
                    m_or = 0
                    for qm in q_tuple:
                        m_or |= qm
                    if m_or == full:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                probes_by_m[m] = probes
                break
            pseed += 1

    return kappa, Eb, probes_by_m


def build_extract_base_r1(
    builder: DualRailBuilder,
    in_wires: list[tuple[object, object]],
    t: int,
    phi_vals: list[int],
    M_prime: int,
) -> tuple[list[list[tuple[object, object]]], list[tuple[object, object]]]:
    """
    Lemma 4.2 (r=1): Extract_t(Phi) using Friedman (U, m)-schemes and L sort.
    """
    n = len(in_wires)
    U = sorted(set(phi_vals))

    T_flags: dict[int, tuple[object, object]] = {t + 1: builder.const(0)}
    v_sorted_by_m: dict[int, list[list[tuple[object, object]]]] = {}

    for m in range(1, t + 1):
        if len(U) < m:
            T_flags[m] = builder.const(0)
            v_sorted_by_m[m] = [[builder.const(0)] * M_prime for _ in range(t)]
            continue

        scheme = build_friedman_scheme(U, m)
        P_mj: list[tuple[object, object]] = []
        for part in scheme:
            bucket_ors = []
            for a in range(m):
                ps = [in_wires[p] for p in range(n) if phi_vals[p] in part[a]]
                bucket_ors.append(builder.or_gate(ps) if ps else builder.const(0))
            P_mj.append(builder.and_gate(bucket_ors))
        T_flags[m] = builder.or_gate(P_mj)

        U_mj = []
        for j_idx in range(len(scheme)):
            lits = [P_mj[j_idx]]
            for jp in range(j_idx):
                lits.append(builder.not_gate(P_mj[jp]))
            U_mj.append(builder.and_gate(lits))

        v_m: list[list[tuple[object, object]]] = []
        for a in range(m):
            vec_a = []
            for h in range(M_prime):
                terms = []
                for j_idx, part in enumerate(scheme):
                    ps = [
                        in_wires[p]
                        for p in range(n)
                        if phi_vals[p] in part[a] and ((phi_vals[p] >> h) & 1)
                    ]
                    if ps:
                        terms.append(builder.and_gate([U_mj[j_idx], builder.or_gate(ps)]))
                vec_a.append(builder.or_gate(terms) if terms else builder.const(0))
            v_m.append(vec_a)

        lt_mat = [[builder.const(0) for _ in range(m)] for _ in range(m)]
        for d1 in range(m):
            for d2 in range(m):
                if d1 != d2:
                    lt_mat[d1][d2] = build_lt_lex(builder, v_m[d1], v_m[d2])
        sorted_m = sort_items(builder, v_m, lt_mat)
        while len(sorted_m) < t:
            sorted_m.append([builder.const(0)] * M_prime)
        v_sorted_by_m[m] = sorted_m

    E_flags = {
        m: builder.and_gate([T_flags[m], builder.not_gate(T_flags[m + 1])])
        for m in range(1, t + 1)
    }
    chi_out = [T_flags[s + 1] for s in range(t)]
    u_out: list[list[tuple[object, object]]] = []
    for s in range(t):
        vec_s = []
        for h in range(M_prime):
            vec_s.append(
                builder.or_gate([builder.and_gate([E_flags[m], v_sorted_by_m[m][s][h]]) for m in range(1, t + 1)])
            )
        u_out.append(vec_s)
    return u_out, chi_out


def build_occ_theorem2_r2(n: int, t: int) -> DCircuit:
    """
    Build the literal constant-depth Theorem 2 (level r=2) DCircuit for Occ_t.
    """
    ell = ceil_log2(n + 1)
    M = ell
    # gamma_2 = 1 / t
    K = ceil_pow_rat(M, 1, t)
    b = (M + K - 1) // K
    max_m = min(K, t)
    kappa, Eb, probes_by_m = find_lemma43_params(b, t, max_m)
    Nb = 2 * t * b
    sigma_count = 1 << kappa

    builder = DualRailBuilder(n, (0, 1))
    in_wires = [builder.bit_inp(p) for p in range(n)]

    # Block projections Phi(p)_{B_c}
    block_vals = [
        [(p >> (c * b)) & ((1 << b) - 1) for p in range(n)]
        for c in range(K)
    ]

    # Step 1: Recursive r=1 extraction for each block c in [0, K-1]
    M_prime = b + Nb * kappa
    u_blocks: list[list[list[tuple[object, object]]]] = []
    e_blocks: list[list[list[list[tuple[object, object]]]]] = []
    chi_blocks: list[list[tuple[object, object]]] = []

    for c in range(K):
        phi_c_vals = []
        for p in range(n):
            u_val = block_vals[c][p]
            code_bits = 0
            for r_idx in range(Nb):
                sym = Eb[u_val][r_idx]
                code_bits |= sym << (r_idx * kappa)
            phi_c_vals.append(u_val | (code_bits << b))

        out_c, chi_c = build_extract_base_r1(builder, in_wires, t, phi_c_vals, M_prime)
        u_c = [out_c[s][:b] for s in range(t)]
        e_c = [
            [[out_c[s][b + r_idx * kappa + bit] for bit in range(kappa)] for r_idx in range(Nb)]
            for s in range(t)
        ]
        u_blocks.append(u_c)
        e_blocks.append(e_c)
        chi_blocks.append(chi_c)

    # Step 2: Joint membership beta_{T, vec_s} for all 1 <= |T| <= max_m
    beta: dict[tuple[tuple[int, ...], tuple[int, ...]], tuple[object, object]] = {}
    for m in range(1, max_m + 1):
        probes = probes_by_m[m]
        for T in combinations(range(K), m):
            # Depth-1 input gates Z_{T, j, vec_sigma}(w)
            Z_T: list[dict[tuple[int, ...], tuple[object, object]]] = []
            for j_idx, probe in enumerate(probes):
                buckets: dict[tuple[int, ...], list[tuple[object, object]]] = {}
                for p in range(n):
                    vec_sig = tuple(Eb[block_vals[T[a]][p]][probe[a]] for a in range(m))
                    buckets.setdefault(vec_sig, []).append(in_wires[p])
                Z_T.append({vs: builder.or_gate(ps) for vs, ps in buckets.items()})

            for vec_s in product(range(t), repeat=m):
                clauses = [chi_blocks[T[a]][vec_s[a]] for a in range(m)]
                for j_idx, probe in enumerate(probes):
                    z_map = Z_T[j_idx]
                    for vec_sig in product(range(sigma_count), repeat=m):
                        lits = [z_map.get(vec_sig, builder.const(0))]
                        for a in range(m):
                            sym = vec_sig[a]
                            e_sym = e_blocks[T[a]][vec_s[a]][probe[a]]
                            for bit in range(kappa):
                                bval = (sym >> bit) & 1
                                lits.append(builder.not_gate(e_sym[bit]) if bval else e_sym[bit])
                        clauses.append(builder.or_gate(lits))
                beta[(T, vec_s)] = builder.and_gate(clauses)

    # Step 3: Separating subset S* in S = {S <= [0, K-1] : |S| <= t - 1}
    S_family: list[tuple[int, ...]] = []
    for sz in range(0, min(K, t - 1) + 1):
        S_family.extend(combinations(range(K), sz))

    N_Sv: dict[tuple[tuple[int, ...], int], tuple[object, object]] = {}
    G_Sv: dict[tuple[tuple[int, ...], int], tuple[object, object]] = {}
    for S in S_family:
        if len(S) == 0:
            N_Sv[(S, 1)] = builder.const(1)
            G_Sv[(S, 1)] = builder.const(1)
            for v in range(2, t + 1):
                N_Sv[(S, v)] = builder.const(0)
                G_Sv[(S, v)] = builder.const(0)
        else:
            tuples_S = list(product(range(t), repeat=len(S)))
            bits_S = [beta[(S, vs)] for vs in tuples_S]
            for v in range(1, t + 1):
                if v > len(bits_S):
                    N_Sv[(S, v)] = builder.const(0)
                    G_Sv[(S, v)] = builder.const(0)
                else:
                    g_terms = [
                        builder.and_gate([bits_S[idx] for idx in comb])
                        for comb in combinations(range(len(bits_S)), v)
                    ]
                    G_Sv[(S, v)] = builder.or_gate(g_terms)
                    n_terms = []
                    for comb in combinations(range(len(bits_S)), v):
                        cset = set(comb)
                        n_terms.append(
                            builder.and_gate([
                                bits_S[idx] if idx in cset else builder.not_gate(bits_S[idx])
                                for idx in range(len(bits_S))
                            ])
                        )
                    N_Sv[(S, v)] = builder.or_gate(n_terms)

    H_v = {v: builder.or_gate([G_Sv[(S, v)] for S in S_family]) for v in range(1, t + 1)}
    H_v[t + 1] = builder.const(0)
    M_v = {v: builder.and_gate([H_v[v], builder.not_gate(H_v[v + 1])]) for v in range(1, t + 1)}

    Sep_S = {
        S: builder.or_gate([builder.and_gate([M_v[v], N_Sv[(S, v)]]) for v in range(1, t + 1)])
        for S in S_family
    }
    U_S = {}
    for idx, S in enumerate(S_family):
        lits = [Sep_S[S]] + [builder.not_gate(Sep_S[S_family[jp]]) for jp in range(idx)]
        U_S[S] = builder.and_gate(lits)

    # Step 4: Reconstruct and sort W
    rho: dict[tuple[tuple[int, ...], int, tuple[int, ...]], tuple[object, object]] = {}
    for S in S_family:
        if len(S) == 0:
            rho[(S, 0, ())] = builder.const(1)
            for d in range(1, t):
                rho[(S, d, ())] = builder.const(0)
        else:
            tuples_S = list(product(range(t), repeat=len(S)))
            for idx, vs in enumerate(tuples_S):
                b_vs = beta[(S, vs)]
                preds = [beta[(S, tuples_S[jp])] for jp in range(idx)]
                for d in range(t):
                    if len(preds) < d:
                        rho[(S, d, vs)] = builder.const(0)
                    elif idx == 0 and d == 0:
                        rho[(S, d, vs)] = b_vs
                    else:
                        terms = []
                        for comb in combinations(range(len(preds)), d):
                            cset = set(comb)
                            lits = [b_vs] + [
                                preds[jp] if jp in cset else builder.not_gate(preds[jp])
                                for jp in range(len(preds))
                            ]
                            terms.append(builder.and_gate(lits))
                        rho[(S, d, vs)] = builder.or_gate(terms)

    B_dcs: dict[tuple[int, int, int], tuple[object, object]] = {}
    for d in range(t):
        for c in range(K):
            for sc in range(t):
                terms_S = []
                for S in S_family:
                    tuples_S = [()] if len(S) == 0 else list(product(range(t), repeat=len(S)))
                    if c in S:
                        a_pos = S.index(c)
                        matching = [rho[(S, d, vs)] for vs in tuples_S if vs[a_pos] == sc]
                        A_val = builder.or_gate(matching) if matching else builder.const(0)
                    else:
                        S_plus = tuple(sorted(S + (c,)))
                        pos_c = S_plus.index(c)
                        sub = [
                            builder.and_gate([
                                rho[(S, d, vs)],
                                beta[(S_plus, vs[:pos_c] + (sc,) + vs[pos_c:])],
                            ])
                            for vs in tuples_S
                        ]
                        A_val = builder.or_gate(sub)
                    terms_S.append(builder.and_gate([U_S[S], A_val]))
                B_dcs[(d, c, sc)] = builder.or_gate(terms_S)

    v_items: list[list[tuple[object, object]]] = []
    tilde_chi = [H_v[d + 1] for d in range(t)]
    for d in range(t):
        vec = []
        for bit_idx in range(M):
            c = bit_idx // b
            h = bit_idx % b
            vec.append(
                builder.or_gate([builder.and_gate([B_dcs[(d, c, sc)], u_blocks[c][sc][h]]) for sc in range(t)])
            )
        v_items.append(vec)

    # Strict total order P_{d1, d2} from Proof of Theorem 4.4 Step 4.5
    lt_mat = [[builder.const(0) for _ in range(t)] for _ in range(t)]
    for d1 in range(t):
        for d2 in range(t):
            if d1 == d2:
                continue
            lt_lex = build_lt_lex(builder, v_items[d1], v_items[d2])
            c1, c2 = tilde_chi[d1], tilde_chi[d2]
            nc1, nc2 = builder.not_gate(c1), builder.not_gate(c2)
            parts = [
                builder.and_gate([c1, c2, lt_lex]),
                builder.and_gate([c1, nc2]),
            ]
            if d1 < d2:
                parts.append(builder.and_gate([nc1, nc2]))
            lt_mat[d1][d2] = builder.or_gate(parts)

    sorted_v = sort_items(builder, v_items, lt_mat)
    out_wires = [w for s in range(t) for w in sorted_v[s]]
    return builder.compile(out_wires)


def run_suite_4() -> None:
    # Exact rational identities for t=2..6, r=2..10
    for t in range(2, 7):
        alpha = {1: Fraction(2, 1)}
        for r in range(2, 11):
            alpha_prev = alpha[r - 1]
            gamma_r = Fraction(alpha_prev - 1, alpha_prev + t - 2)
            expected_gamma = Fraction(1, r + t - 2)
            expected_alpha = Fraction(1) + Fraction(t - 1, r + t - 2)
            assert gamma_r == expected_gamma
            assert 1 + (t - 1) * gamma_r == expected_alpha
            assert alpha_prev - (alpha_prev - 1) * gamma_r == expected_alpha
            alpha[r] = expected_alpha

    # Literal D Circuit simulation for level r=2
    metrics = []
    for n, t in [(16, 2), (32, 2), (10, 3)]:
        circ = build_occ_theorem2_r2(n, t)
        words, expected = generate_occ_inputs(n, t)
        assert len(words) == math.comb(n, t)
        verify_circuit_outputs(circ, words, expected)
        metrics.append(f"({n},{t}):|G1|={circ.size},d={circ.depth}")

    print("Suite 4 PASS: Rational identities t=2..6,r=2..10 verified; Thm 2 r=2: " + "; ".join(metrics))


# ---------------------------------------------------------------------------
# Suite 5: Lemma 5.1 (<, +j) & End-to-End Regular Language L_3 = c* a c* b c* a c*
# ---------------------------------------------------------------------------

def build_add_const_eq(
    builder: DualRailBuilder,
    x: list[tuple[object, object]],
    y: list[tuple[object, object]],
    j: int,
) -> tuple[object, object]:
    """
    Lemma 5.1(2): exact x + j = y (no overflow) in depth <= 7 before output buffer
    (depth <= 8 after compilation).
    """
    m = len(x)
    assert len(y) == m and j >= 0
    if j == 0:
        return builder.and_gate([builder.eq_bit(x[r], y[r]) for r in range(m)])

    q = ceil_log2(j + 1)
    if m <= q:
        # Truth table over all valid pairs (x_val, y_val) with x_val + j == y_val
        terms = []
        for x_val in range(1 << m):
            y_val = x_val + j
            if y_val < (1 << m):
                lits = [
                    x[r] if ((x_val >> r) & 1) else builder.not_gate(x[r])
                    for r in range(m)
                ] + [
                    y[r] if ((y_val >> r) & 1) else builder.not_gate(y[r])
                    for r in range(m)
                ]
                terms.append(builder.and_gate(lits))
        return builder.or_gate(terms) if terms else builder.const(0)

    # m > q: low q bits sum s_0..s_{q-1} and carry c_q via DNF over x[0..q-1]
    s_low: list[tuple[object, object]] = []
    c_q_terms = []
    for bit_idx in range(q):
        terms = []
        for x_low in range(1 << q):
            if ((x_low + j) >> bit_idx) & 1:
                terms.append(
                    builder.and_gate([
                        x[r] if ((x_low >> r) & 1) else builder.not_gate(x[r])
                        for r in range(q)
                    ])
                )
        s_low.append(builder.or_gate(terms) if terms else builder.const(0))

    for x_low in range(1 << q):
        if (x_low + j) >= (1 << q):
            c_q_terms.append(
                builder.and_gate([
                    x[r] if ((x_low >> r) & 1) else builder.not_gate(x[r])
                    for r in range(q)
                ])
            )
    c_q = builder.or_gate(c_q_terms) if c_q_terms else builder.const(0)

    # Carry bits c_k = c_q AND AND_{r=q}^{k-1} x_r for k in [q, m] (depth <= 3)
    carries: dict[int, tuple[object, object]] = {q: c_q}
    for k_idx in range(q + 1, m + 1):
        carries[k_idx] = builder.and_gate([c_q] + x[q:k_idx])

    # Low bits equality: s_low[k] == y[k] (depth <= 4),
    # High bits equality: (x_k XOR c_k) == y_k as 4-term DNF over (x_k, y_k, c_k) (depth <= 5)
    clauses = [builder.not_gate(carries[m])]
    for k_idx in range(q):
        clauses.append(builder.eq_bit(s_low[k_idx], y[k_idx]))
    for k_idx in range(q, m):
        xk, yk, ck = x[k_idx], y[k_idx], carries[k_idx]
        nxk, nyk, nck = builder.not_gate(xk), builder.not_gate(yk), builder.not_gate(ck)
        clauses.append(
            builder.or_gate([
                builder.and_gate([xk, yk, nck]),
                builder.and_gate([nxk, nyk, nck]),
                builder.and_gate([xk, nyk, ck]),
                builder.and_gate([nxk, yk, ck]),
            ])
        )
    return builder.and_gate(clauses)


def build_l3_circuit(
    n: int,
    C_tables: list[dict[int, int]],
    psi_supports: list[list[tuple[int, ...]] | None],
    E_tables: dict[tuple[int, int], tuple[int, list[tuple[int, ...]]]],
) -> DCircuit:
    """
    End-to-end strict D Circuit for L_3 = c* a c* b c* a c* over {a,b,c}^n.
    Uses:
      - Friedman ([0, n-1], r)-schemes for exact cardinality |P_a|=2, |P_b|=1,
      - Theorem 1 Occ_2 (on 1_{w_p='a'}) and Occ_1 (on 1_{w_p='b'}),
      - Lemma 5.1 < comparators checking p_0 < q_0 < p_1.
    """
    sigma = ("a", "b", "c")
    ell = ceil_log2(n + 1)
    builder = DualRailBuilder(n, sigma)

    a_wires = [builder.inp(p, ("a",)) for p in range(n)]
    b_wires = [builder.inp(p, ("b",)) for p in range(n)]

    # Exact cardinality via Friedman ([0, n-1], r)-schemes
    def friedman_at_least(wires: list[tuple[object, object]], r: int) -> tuple[object, object]:
        if r == 1:
            return builder.or_gate(wires)
        scheme = build_friedman_scheme(list(range(n)), r)
        # Verify scheme property exhaustively
        for subset in combinations(range(n), r):
            assert any(all(len(bkt.intersection(subset)) == 1 for bkt in part) for part in scheme)
        return builder.or_gate([
            builder.and_gate([builder.or_gate([wires[p] for p in bkt]) for bkt in part])
            for part in scheme
        ])

    ta2 = friedman_at_least(a_wires, 2)
    ta3 = friedman_at_least(a_wires, 3)
    ca2 = builder.and_gate([ta2, builder.not_gate(ta3)])

    tb1 = friedman_at_least(b_wires, 1)
    tb2 = friedman_at_least(b_wires, 2)
    cb1 = builder.and_gate([tb1, builder.not_gate(tb2)])

    # Occ_2 on a_wires -> p_0, p_1; Occ_1 on b_wires -> q_0
    e_tables_full = dict(E_tables)
    for i_lvl in range(3):
        if (1, i_lvl) not in e_tables_full:
            grps, _ = find_amplified_code_e(
                C_tables[i_lvl], 1 << i_lvl, 1, 2, seed_offset=9000 + 100 * i_lvl
            )
            e_tables_full[(1, i_lvl)] = (2, grps)
    occ2_out, _ = build_occ_theorem1_builder(builder, a_wires, 2, C_tables, psi_supports, e_tables_full)
    occ1_out, _ = build_occ_theorem1_builder(builder, b_wires, 1, C_tables, psi_supports, e_tables_full)

    p0 = occ2_out[0:ell]
    p1 = occ2_out[ell : 2 * ell]
    q0 = occ1_out[0:ell]

    lt1 = build_lt_lex(builder, p0, q0)
    lt2 = build_lt_lex(builder, q0, p1)

    ans = builder.and_gate([ca2, cb1, lt1, lt2])
    return builder.compile([ans])


def run_suite_5(C_tables, psi_supports, E_tables) -> None:
    # Part 1: Lemma 5.1 < and +j for j in {0, 1, 2, 3, 5}, ell in {4, 5}
    max_lt_depth = 0
    max_add_depth = 0
    for ell in (4, 5):
        all_pairs = []
        for x_val in range(1 << ell):
            xb = bin_lsb(x_val, ell)
            for y_val in range(1 << ell):
                yb = bin_lsb(y_val, ell)
                all_pairs.append((x_val, y_val, xb + yb))
        words = [w for _, _, w in all_pairs]

        # Test x < y
        b_lt = DualRailBuilder(2 * ell, (0, 1))
        xs = [b_lt.bit_inp(i) for i in range(ell)]
        ys = [b_lt.bit_inp(ell + i) for i in range(ell)]
        c_lt = b_lt.compile([build_lt_lex(b_lt, xs, ys)])
        assert c_lt.depth <= 8
        max_lt_depth = max(max_lt_depth, c_lt.depth)
        exp_lt = [(1,) if xv < yv else (0,) for xv, yv, _ in all_pairs]
        verify_circuit_outputs(c_lt, words, exp_lt)

        # Test x + j = y
        for j in (0, 1, 2, 3, 5):
            b_add = DualRailBuilder(2 * ell, (0, 1))
            xs = [b_add.bit_inp(i) for i in range(ell)]
            ys = [b_add.bit_inp(ell + i) for i in range(ell)]
            c_add = b_add.compile([build_add_const_eq(b_add, xs, ys, j)])
            assert c_add.depth <= 8, f"add depth {c_add.depth} > 8 for ell={ell}, j={j}"
            max_add_depth = max(max_add_depth, c_add.depth)
            exp_add = [(1,) if xv + j == yv else (0,) for xv, yv, _ in all_pairs]
            verify_circuit_outputs(c_add, words, exp_add)

    # Part 2: End-to-end L_3 = c* a c* b c* a c* at n = 6 on all 3^6 = 729 words
    n_l3 = 6
    c_l3 = build_l3_circuit(n_l3, C_tables, psi_supports, E_tables)
    all_words = list(product(("a", "b", "c"), repeat=n_l3))
    assert len(all_words) == 729

    def in_l3(w: tuple[str, ...]) -> int:
        a_pos = [i for i, ch in enumerate(w) if ch == "a"]
        b_pos = [i for i, ch in enumerate(w) if ch == "b"]
        return 1 if (len(a_pos) == 2 and len(b_pos) == 1 and a_pos[0] < b_pos[0] < a_pos[1]) else 0

    exp_l3 = [(in_l3(w),) for w in all_words]
    verify_circuit_outputs(c_l3, all_words, exp_l3)

    print(
        f"Suite 5 PASS: Lemma 5.1 (< max_d={max_lt_depth}, +j max_d={max_add_depth} <= 8) "
        f"exhaustively verified on all 2^(2*ell) pairs (ell=4,5); "
        f"L_3 at n=6 (|G1|={c_l3.size}, d={c_l3.depth}) verified on all 729 words."
    )


# ---------------------------------------------------------------------------
# Suite 6: Exact Integer Recurrences of Lemma 3.4 (k = 0..20)
# ---------------------------------------------------------------------------

def run_suite_6() -> None:
    for A1, A2 in [(1, 1), (100, 10), (700, 50), (3000, 200)]:
        S = 6
        D = 2
        for k in range(0, 21):
            expected_S = 6 * (1 << k) + A1 * k * (1 << k) + A2 * ((1 << k) - 1)
            expected_D = 10 * k + 2
            assert S == expected_S, f"Size recurrence mismatch at k={k}"
            assert D == expected_D, f"Depth recurrence mismatch at k={k}"
            assert expected_D + 1 == 10 * k + 3
            S = 2 * S + A1 * (1 << (k + 1)) + A2
            D = D + 10

    print("Suite 6 PASS: Exact integer size and depth recurrences of Lemma 3.4 verified for k=0..20.")


# ---------------------------------------------------------------------------
# Main Entrypoint
# ---------------------------------------------------------------------------

def main() -> None:
    t0 = time.monotonic_ns()
    s_t = t0
    run_suite_1()
    print(f"  [t1={(time.monotonic_ns()-s_t)//1_000_000}ms]")
    s_t = time.monotonic_ns()
    C_tables, psi_supports, E_tables = run_suite_2()
    print(f"  [t2={(time.monotonic_ns()-s_t)//1_000_000}ms]")
    s_t = time.monotonic_ns()
    run_suite_3(C_tables, psi_supports, E_tables)
    print(f"  [t3={(time.monotonic_ns()-s_t)//1_000_000}ms]")
    s_t = time.monotonic_ns()
    run_suite_4()
    print(f"  [t4={(time.monotonic_ns()-s_t)//1_000_000}ms]")
    s_t = time.monotonic_ns()
    run_suite_5(C_tables, psi_supports, E_tables)
    print(f"  [t5={(time.monotonic_ns()-s_t)//1_000_000}ms]")
    s_t = time.monotonic_ns()
    run_suite_6()
    print(f"  [t6={(time.monotonic_ns()-s_t)//1_000_000}ms]")
    elapsed_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(f"ALL 6 SUITES VERIFIED ({elapsed_ms} ms)")
    print("PASS")


if __name__ == "__main__":
    main()
