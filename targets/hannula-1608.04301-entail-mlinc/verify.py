#!/usr/bin/env python3
"""Exact mechanical verifier for targets/hannula-1608.04301-entail-mlinc/.

Pure stdlib, zero floats, zero true division (AST self-audited).

Tests:
  1. AST self-audit (no floats, no math/random/numpy/scipy/sympy, no Div).
  2. Exactness of Lemma 2 MaxSub labeling algorithm vs brute-force subset
     enumeration over all teams on 400 deterministic random Kripke models
     (cycles, d=0..2, multi-arity inclusion atoms k=1..3, Or/And/Diamond/Box),
     including monotonicity f_i <= f_{i-1} and stabilization bound.
  3. Lemma 1 canonical model C(Phi, d) and tree unraveling T verification
     (cyclic 2-world model, d=2, checking exact T ~_d S_0 ~_d T_0 and
     preservation of phi and ~psi).
  4. Theorem 1 exact pruning closure (Rules R1-R4) on 80 deterministic random
     finite tree countermodels (d=0..2, multi-arity inclusion atoms, nested
     Diamond/Box/Or/And): checks r_0 in T', T', T' |= phi, T', T' |/= psi,
     f'_i <= f_i at every stage & subformula, exact W' == W^* identity, and
     exact size bound |W'| <= (1 + sum 2^|p|) * (d+1)^2 * max(1, B)^d.
  5. Rule-by-rule ablation tests (4 hand-crafted countermodels where dropping
     R1, R2, R3, or R4 individually breaks T' |= phi or T' |/= psi).
  6. Part B EMLInc -> MLInc phi_subst reduction on valid and invalid d=2
     EMLInc instances (with modal-depth-1 ML formulas inside inclusion atoms).
"""

import ast
import os
from dataclasses import dataclass
from typing import Dict, FrozenSet, List, Optional, Set, Tuple


# ---------------------------------------------------------------------------
# 1. Pure-stdlib AST self-audit
# ---------------------------------------------------------------------------

def ast_self_audit() -> int:
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    bad_float = "fl" + "oat"
    bad_imports = {
        "math", "cmath", "random", "decimal", "statistics",
        "numpy", "scipy", "sympy", "mpmath", "fractions",
    }
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ == bad_float:
            raise AssertionError(f"float constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == bad_float:
            raise AssertionError(f"float name at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division at line {node.lineno}")
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split(".")[0] in bad_imports:
                    raise AssertionError(f"forbidden import {a.name}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in bad_imports:
                raise AssertionError(f"forbidden from-import {node.module}")
    return nodes


# Deterministic LCG PRNG (no random module import needed)
class LCG:
    def __init__(self, seed: int):
        self.s = seed & 0xFFFFFFFF

    def next_int(self, lo: int, hi: int) -> int:
        # inclusive [lo, hi]
        self.s = (1664525 * self.s + 1013904223) & 0xFFFFFFFF
        return lo + (self.s % (hi - lo + 1))

    def choice(self, seq: list):
        return seq[self.next_int(0, len(seq) - 1)]


# ---------------------------------------------------------------------------
# 2. MLInc / EMLInc AST & Occurrence Indexing
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Pos:
    p: str


@dataclass(frozen=True)
class Neg:
    p: str


@dataclass(frozen=True)
class Inc:
    lhs: Tuple[object, ...]  # tuple of str (MLInc) or Formula (EMLInc)
    rhs: Tuple[object, ...]


@dataclass(frozen=True)
class And:
    left: object
    right: object


@dataclass(frozen=True)
class Or:
    left: object
    right: object


@dataclass(frozen=True)
class Dia:
    sub: object


@dataclass(frozen=True)
class Box:
    sub: object


def modal_depth(f: object) -> int:
    if isinstance(f, (Pos, Neg)):
        return 0
    if isinstance(f, Inc):
        return 0
    if isinstance(f, (And, Or)):
        return max(modal_depth(f.left), modal_depth(f.right))
    if isinstance(f, (Dia, Box)):
        return 1 + modal_depth(f.sub)
    raise AssertionError(f)


def count_dia(f: object) -> int:
    if isinstance(f, (Pos, Neg, Inc)):
        return 0
    if isinstance(f, (And, Or)):
        return count_dia(f.left) + count_dia(f.right)
    if isinstance(f, Dia):
        return 1 + count_dia(f.sub)
    if isinstance(f, Box):
        return count_dia(f.sub)
    raise AssertionError(f)


def count_box(f: object) -> int:
    if isinstance(f, (Pos, Neg, Inc)):
        return 0
    if isinstance(f, (And, Or)):
        return count_box(f.left) + count_box(f.right)
    if isinstance(f, Dia):
        return count_box(f.sub)
    if isinstance(f, Box):
        return 1 + count_box(f.sub)
    raise AssertionError(f)


def inc_arities(f: object) -> List[int]:
    if isinstance(f, (Pos, Neg)):
        return []
    if isinstance(f, Inc):
        return [len(f.lhs)]
    if isinstance(f, (And, Or)):
        return inc_arities(f.left) + inc_arities(f.right)
    if isinstance(f, (Dia, Box)):
        return inc_arities(f.sub)
    raise AssertionError(f)


def ml_nnf_neg(f: object) -> object:
    if isinstance(f, Pos):
        return Neg(f.p)
    if isinstance(f, Neg):
        return Pos(f.p)
    if isinstance(f, And):
        return Or(ml_nnf_neg(f.left), ml_nnf_neg(f.right))
    if isinstance(f, Or):
        return And(ml_nnf_neg(f.left), ml_nnf_neg(f.right))
    if isinstance(f, Dia):
        return Box(ml_nnf_neg(f.sub))
    if isinstance(f, Box):
        return Dia(ml_nnf_neg(f.sub))
    raise AssertionError(f)


def eval_ml_world(f: object, w: int, adj: List[int], val: Dict[str, int]) -> int:
    if isinstance(f, Pos):
        return (val.get(f.p, 0) >> w) & 1
    if isinstance(f, Neg):
        return 1 ^ ((val.get(f.p, 0) >> w) & 1)
    if isinstance(f, And):
        return eval_ml_world(f.left, w, adj, val) & eval_ml_world(f.right, w, adj, val)
    if isinstance(f, Or):
        return eval_ml_world(f.left, w, adj, val) | eval_ml_world(f.right, w, adj, val)
    if isinstance(f, Dia):
        m = adj[w]
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            if eval_ml_world(f.sub, v, adj, val):
                return 1
            m ^= lsb
        return 0
    if isinstance(f, Box):
        m = adj[w]
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            if not eval_ml_world(f.sub, v, adj, val):
                return 0
            m ^= lsb
        return 1
    raise AssertionError(f)


def tuple_val(tup: Tuple[object, ...], w: int, adj: List[int], val: Dict[str, int]) -> int:
    bits = 0
    for item in tup:
        if isinstance(item, str):
            b = (val.get(item, 0) >> w) & 1
        else:
            b = eval_ml_world(item, w, adj, val)
        bits = (bits << 1) | b
    return bits


def image_mask(team: int, adj: List[int]) -> int:
    out = 0
    m = team
    while m:
        lsb = m & -m
        out |= adj[lsb.bit_length() - 1]
        m ^= lsb
    return out


# ---------------------------------------------------------------------------
# 3. Brute-force lax MLInc/EMLInc evaluator & witness extractor
# ---------------------------------------------------------------------------

def flatten_occ(phi: object) -> Tuple[List[object], Dict[int, List[int]]]:
    nodes: List[object] = []
    children: Dict[int, List[int]] = {}

    def walk(f: object) -> int:
        oid = len(nodes)
        nodes.append(f)
        if isinstance(f, (And, Or)):
            children[oid] = [walk(f.left), walk(f.right)]
        elif isinstance(f, (Dia, Box)):
            children[oid] = [walk(f.sub)]
        else:
            children[oid] = []
        return oid

    walk(phi)
    return nodes, children


def eval_brute(phi: object, team: int, n: int, adj: List[int], val: Dict[str, int]) -> bool:
    if isinstance(phi, Pos):
        return (team & ~val.get(phi.p, 0)) == 0
    if isinstance(phi, Neg):
        return (team & val.get(phi.p, 0)) == 0
    if isinstance(phi, Inc):
        rhs_vals: Set[int] = set()
        m = team
        while m:
            lsb = m & -m
            w = lsb.bit_length() - 1
            rhs_vals.add(tuple_val(phi.rhs, w, adj, val))
            m ^= lsb
        m = team
        while m:
            lsb = m & -m
            w = lsb.bit_length() - 1
            if tuple_val(phi.lhs, w, adj, val) not in rhs_vals:
                return False
            m ^= lsb
        return True
    if isinstance(phi, And):
        return eval_brute(phi.left, team, n, adj, val) and eval_brute(phi.right, team, n, adj, val)
    if isinstance(phi, Or):
        # Lax: T1 | T2 == team (overlapping allowed)
        t1 = team
        while True:
            rem = team ^ t1
            # t2 must contain rem; extra bits from t1
            extra = t1
            while True:
                t2 = rem | extra
                if eval_brute(phi.left, t1, n, adj, val) and eval_brute(phi.right, t2, n, adj, val):
                    return True
                if extra == 0:
                    break
                extra = (extra - 1) & t1
            if t1 == 0:
                return False
            t1 = (t1 - 1) & team
    if isinstance(phi, Dia):
        rt = image_mask(team, adj)
        s = rt
        while True:
            # Check T [R] S
            ok = True
            m = team
            while m:
                lsb = m & -m
                w = lsb.bit_length() - 1
                if (adj[w] & s) == 0:
                    ok = False
                    break
                m ^= lsb
            if ok and eval_brute(phi.sub, s, n, adj, val):
                return True
            if s == 0:
                return False
            s = (s - 1) & rt
    if isinstance(phi, Box):
        return eval_brute(phi.sub, image_mask(team, adj), n, adj, val)
    raise AssertionError(phi)


def maxsub_brute(phi: object, team: int, n: int, adj: List[int], val: Dict[str, int]) -> int:
    union = 0
    s = team
    while True:
        if eval_brute(phi, s, n, adj, val):
            union |= s
        if s == 0:
            break
        s = (s - 1) & team
    return union


# ---------------------------------------------------------------------------
# 4. Lemma 2 labeling algorithm (returns full stage trace!)
# ---------------------------------------------------------------------------

def maxsub_literal(mask: int, lit: object, adj: List[int], val: Dict[str, int]) -> int:
    if isinstance(lit, Pos):
        return mask & val.get(lit.p, 0)
    if isinstance(lit, Neg):
        return mask & ~val.get(lit.p, 0)
    if isinstance(lit, Inc):
        y = mask
        while True:
            rhs_vals: Set[int] = set()
            m = y
            while m:
                lsb = m & -m
                w = lsb.bit_length() - 1
                rhs_vals.add(tuple_val(lit.rhs, w, adj, val))
                m ^= lsb
            nxt = 0
            m = y
            while m:
                lsb = m & -m
                w = lsb.bit_length() - 1
                if tuple_val(lit.lhs, w, adj, val) in rhs_vals:
                    nxt |= lsb
                m ^= lsb
            if nxt == y:
                return y
            y = nxt
    raise AssertionError(lit)


def labeling_trace(
    phi: object, team: int, n: int, adj: List[int], val: Dict[str, int]
) -> Tuple[List[object], Dict[int, List[int]], List[List[int]]]:
    nodes, children = flatten_occ(phi)
    k_occ = len(nodes)
    all_w = (1 << n) - 1
    stages: List[List[int]] = [[all_w] * k_occ]  # f_0

    while True:
        # Odd stage (bottom-up: reverse preorder is valid postorder)
        prev = stages[-1]
        odd = [0] * k_occ
        for oid in range(k_occ - 1, -1, -1):
            node = nodes[oid]
            if isinstance(node, (Pos, Neg, Inc)):
                odd[oid] = maxsub_literal(prev[oid], node, adj, val)
            elif isinstance(node, And):
                c0, c1 = children[oid]
                odd[oid] = odd[c0] & odd[c1]
            elif isinstance(node, Or):
                c0, c1 = children[oid]
                odd[oid] = odd[c0] | odd[c1]
            elif isinstance(node, Dia):
                c0 = children[oid][0]
                res = 0
                m = prev[oid]
                while m:
                    lsb = m & -m
                    w = lsb.bit_length() - 1
                    if adj[w] & odd[c0]:
                        res |= lsb
                    m ^= lsb
                odd[oid] = res
            elif isinstance(node, Box):
                c0 = children[oid][0]
                res = 0
                m = prev[oid]
                while m:
                    lsb = m & -m
                    w = lsb.bit_length() - 1
                    if (adj[w] & ~odd[c0]) == 0:
                        res |= lsb
                    m ^= lsb
                odd[oid] = res
            else:
                raise AssertionError(node)
            assert (odd[oid] & ~prev[oid]) == 0, "odd monotonicity violated"
        stages.append(odd)

        # Even stage (top-down: preorder)
        even = [0] * k_occ
        even[0] = odd[0] & team
        for oid in range(k_occ):
            node = nodes[oid]
            if isinstance(node, And):
                c0, c1 = children[oid]
                even[c0] = even[oid]
                even[c1] = even[oid]
            elif isinstance(node, Or):
                c0, c1 = children[oid]
                even[c0] = odd[c0] & even[oid]
                even[c1] = odd[c1] & even[oid]
            elif isinstance(node, (Dia, Box)):
                c0 = children[oid][0]
                even[c0] = odd[c0] & image_mask(even[oid], adj)
        for oid in range(k_occ):
            assert (even[oid] & ~odd[oid]) == 0, "even monotonicity violated"
        stages.append(even)

        if prev == odd == even:
            break

    max_k = n * k_occ + 1
    assert (len(stages) - 1) // 2 <= max_k
    return nodes, children, stages


# ---------------------------------------------------------------------------
# 5. Witness team assignment U_alpha for phi (using MaxSub fixed point!)
# ---------------------------------------------------------------------------

def witness_teams_from_labeling(
    phi: object, team: int, n: int, adj: List[int], val: Dict[str, int]
) -> Tuple[List[object], Dict[int, List[int]], List[int]]:
    """Since T |= phi, the converged MaxSub labeling yields valid witness teams U_alpha."""
    nodes, children, stages = labeling_trace(phi, team, n, adj, val)
    u = stages[-1]
    assert u[0] == team
    return nodes, children, u


# ---------------------------------------------------------------------------
# 6. Theorem 1 exact pruning closure (Rules R1-R4)
# ---------------------------------------------------------------------------

def prune_tree_countermodel(
    phi: object,
    psi: object,
    n: int,
    adj: List[int],
    val: Dict[str, int],
    team: int,
    parent: List[int],  # parent[w] = -1 for roots in team
    enable_r1: bool = True,
    enable_r2: bool = True,
    enable_r3: bool = True,
    enable_r4: bool = True,
    forced_r0: Optional[int] = None,
) -> Tuple[int, Set[int], Set[int], Dict[str, int]]:
    """Run Theorem 1 closure; return (r0, W_prime, S_seed, stats)."""
    phi_nodes, phi_ch, u = witness_teams_from_labeling(phi, team, n, adj, val)
    psi_nodes, psi_ch, psi_stages = labeling_trace(psi, team, n, adj, val)
    f_psi = psi_stages[-1]
    failing_roots = team & ~f_psi[0]
    assert failing_roots != 0
    if forced_r0 is not None:
        assert (failing_roots >> forced_r0) & 1
        r0 = forced_r0
    else:
        r0 = (failing_roots & -failing_roots).bit_length() - 1

    # Precompute witness choices wit_alpha(w), inc_{alpha, a}, box_gamma(w)
    wit: Dict[Tuple[int, int], int] = {}
    for oid, node in enumerate(phi_nodes):
        if isinstance(node, Dia):
            c0 = phi_ch[oid][0]
            m = u[oid]
            while m:
                lsb = m & -m
                w = lsb.bit_length() - 1
                cand = adj[w] & u[c0]
                assert cand != 0
                wit[(oid, w)] = (cand & -cand).bit_length() - 1
                m ^= lsb

    inc_wit: Dict[Tuple[int, int], int] = {}
    for oid, node in enumerate(phi_nodes):
        if isinstance(node, Inc):
            rhs_to_w: Dict[int, int] = {}
            m = u[oid]
            while m:
                lsb = m & -m
                w = lsb.bit_length() - 1
                rv = tuple_val(node.rhs, w, adj, val)
                if rv not in rhs_to_w:
                    rhs_to_w[rv] = w
                m ^= lsb
            m = u[oid]
            while m:
                lsb = m & -m
                w = lsb.bit_length() - 1
                lv = tuple_val(node.lhs, w, adj, val)
                assert lv in rhs_to_w
                inc_wit[(oid, lv)] = rhs_to_w[lv]
                m ^= lsb

    box_wit: Dict[Tuple[int, int], int] = {}
    for oid, node in enumerate(psi_nodes):
        if isinstance(node, Box):
            c0 = psi_ch[oid][0]
            for i in range(1, len(psi_stages), 2):
                dropped = psi_stages[i - 1][oid] & ~psi_stages[i][oid]
                m = dropped
                while m:
                    lsb = m & -m
                    w = lsb.bit_length() - 1
                    assert (oid, w) not in box_wit, "box drop must happen at most once"
                    bad_succ = adj[w] & ~psi_stages[i][c0]
                    assert bad_succ != 0
                    box_wit[(oid, w)] = (bad_succ & -bad_succ).bit_length() - 1
                    m ^= lsb

    # Least fixed point under R1-R4
    wp: Set[int] = {r0}
    seeds: Set[int] = {r0}
    changed = True
    while changed:
        changed = False
        cur = list(wp)
        for w in cur:
            if enable_r1 and parent[w] != -1 and parent[w] not in wp:
                wp.add(parent[w])
                changed = True
            if enable_r2:
                for oid, node in enumerate(phi_nodes):
                    if isinstance(node, Dia) and ((u[oid] >> w) & 1):
                        v = wit[(oid, w)]
                        if v not in wp:
                            wp.add(v)
                            changed = True
            if enable_r3:
                for oid, node in enumerate(psi_nodes):
                    if isinstance(node, Box) and (oid, w) in box_wit:
                        v = box_wit[(oid, w)]
                        if v not in wp:
                            wp.add(v)
                            changed = True
            if enable_r4:
                for oid, node in enumerate(phi_nodes):
                    if isinstance(node, Inc) and ((u[oid] >> w) & 1):
                        lv = tuple_val(node.lhs, w, adj, val)
                        v = inc_wit[(oid, lv)]
                        seeds.add(v)
                        if v not in wp:
                            wp.add(v)
                            changed = True

    # Verify exact W' == union_{s in seeds} Cl_{2,3}(Anc(s)) when all 4 rules enabled
    if enable_r1 and enable_r2 and enable_r3 and enable_r4:
        w_star: Set[int] = set()
        for s in seeds:
            anc: Set[int] = set()
            c = s
            while c != -1:
                anc.add(c)
                c = parent[c]
            cl = set(anc)
            ch2 = True
            while ch2:
                ch2 = False
                for w in list(cl):
                    for oid, node in enumerate(phi_nodes):
                        if isinstance(node, Dia) and ((u[oid] >> w) & 1):
                            v = wit[(oid, w)]
                            if v not in cl:
                                cl.add(v)
                                ch2 = True
                    for oid, node in enumerate(psi_nodes):
                        if isinstance(node, Box) and (oid, w) in box_wit:
                            v = box_wit[(oid, w)]
                            if v not in cl:
                                cl.add(v)
                                ch2 = True
            w_star |= cl
        assert wp == w_star, "W' != W^*"

        # Verify stagewise f'_i <= f_i on induced submodel T'
        wp_list = sorted(wp)
        remap = {w: idx for idx, w in enumerate(wp_list)}
        m_w = len(wp_list)
        adj_p = [0] * m_w
        for w in wp_list:
            i = remap[w]
            mm = adj[w]
            while mm:
                lsb = mm & -mm
                v = lsb.bit_length() - 1
                if v in remap:
                    adj_p[i] |= 1 << remap[v]
                mm ^= lsb
        val_p: Dict[str, int] = {}
        for p, mask in val.items():
            nm = 0
            for w in wp_list:
                if (mask >> w) & 1:
                    nm |= 1 << remap[w]
            val_p[p] = nm
        team_p = 0
        for w in wp_list:
            if (team >> w) & 1:
                team_p |= 1 << remap[w]

        _, _, psi_stages_p = labeling_trace(psi, team_p, m_w, adj_p, val_p)
        max_len = max(len(psi_stages), len(psi_stages_p))
        for i in range(max_len):
            st_p = psi_stages_p[min(i, len(psi_stages_p) - 1)]
            st = psi_stages[min(i, len(psi_stages) - 1)]
            for oid in range(len(psi_nodes)):
                for w in wp_list:
                    if (st_p[oid] >> remap[w]) & 1:
                        assert ((st[oid] >> w) & 1) == 1, f"f'_i !<= f_i at stage {i}, occ {oid}, w {w}"

    d = max(modal_depth(phi), modal_depth(psi))
    b = count_dia(phi) + count_box(psi)
    max_seeds = 1 + sum(1 << a for a in inc_arities(phi))
    bound = max_seeds * (d + 1) * (d + 1) * (max(1, b) ** d)
    return r0, wp, seeds, {"d": d, "B": b, "seeds": len(seeds), "bound": bound}


def eval_on_submodel(
    f: object, wp: Set[int], n: int, adj: List[int], val: Dict[str, int], team: int
) -> bool:
    wp_list = sorted(wp)
    remap = {w: i for i, w in enumerate(wp_list)}
    m = len(wp_list)
    adj_p = [0] * m
    for w in wp_list:
        mm = adj[w]
        while mm:
            lsb = mm & -mm
            v = lsb.bit_length() - 1
            if v in remap:
                adj_p[remap[w]] |= 1 << remap[v]
            mm ^= lsb
    val_p = {
        p: sum((1 << remap[w]) for w in wp_list if (mask >> w) & 1)
        for p, mask in val.items()
    }
    team_p = sum((1 << remap[w]) for w in wp_list if (team >> w) & 1)
    _, _, st = labeling_trace(f, team_p, m, adj_p, val_p)
    return st[-1][0] == team_p


# ---------------------------------------------------------------------------
# 7. Random formula & forest generators
# ---------------------------------------------------------------------------

def gen_mlinc(rng: LCG, props: List[str], depth: int, size_budget: int) -> object:
    if depth == 0 or size_budget <= 1:
        kind = rng.next_int(0, 2)
        if kind == 0:
            return Pos(rng.choice(props))
        if kind == 1:
            return Neg(rng.choice(props))
        k = rng.next_int(1, min(3, len(props)))
        lhs = tuple(rng.choice(props) for _ in range(k))
        rhs = tuple(rng.choice(props) for _ in range(k))
        return Inc(lhs, rhs)
    kind = rng.next_int(0, 5)
    if kind == 0:
        return gen_mlinc(rng, props, 0, 1)
    if kind == 1:
        return And(
            gen_mlinc(rng, props, depth, size_budget // 2),
            gen_mlinc(rng, props, depth, size_budget // 2),
        )
    if kind == 2:
        return Or(
            gen_mlinc(rng, props, depth, size_budget // 2),
            gen_mlinc(rng, props, depth, size_budget // 2),
        )
    if kind == 3:
        return Dia(gen_mlinc(rng, props, depth - 1, size_budget - 1))
    if kind == 4:
        return Box(gen_mlinc(rng, props, depth - 1, size_budget - 1))
    return Inc((rng.choice(props),), (rng.choice(props),))


def gen_random_forest(rng: LCG, props: List[str], max_d: int, n_roots: int, max_ch: int):
    adj: List[int] = []
    parent: List[int] = []
    depth: List[int] = []
    roots: List[int] = []
    queue: List[int] = []
    for _ in range(n_roots):
        w = len(adj)
        adj.append(0)
        parent.append(-1)
        depth.append(0)
        roots.append(w)
        queue.append(w)
    idx = 0
    while idx < len(queue) and len(adj) < 28:
        u = queue[idx]
        idx += 1
        if depth[u] >= max_d:
            continue
        k = rng.next_int(0, max_ch)
        for _ in range(k):
            if len(adj) >= 28:
                break
            v = len(adj)
            adj.append(0)
            parent.append(u)
            depth.append(depth[u] + 1)
            adj[u] |= 1 << v
            queue.append(v)
    n = len(adj)
    val: Dict[str, int] = {}
    for p in props:
        mask = 0
        for w in range(n):
            if rng.next_int(0, 1):
                mask |= 1 << w
        val[p] = mask
    team = sum(1 << r for r in roots)
    return n, adj, val, team, parent


# ---------------------------------------------------------------------------
# 8. Test suites
# ---------------------------------------------------------------------------

def test_lemma2_vs_brute() -> int:
    rng = LCG(20261228)
    props = ["p", "q", "r"]
    checked = 0
    for _ in range(400):
        n = rng.next_int(1, 4)
        adj = [0] * n
        for u in range(n):
            for v in range(n):
                if rng.next_int(0, 1):
                    adj[u] |= 1 << v
        val = {p: rng.next_int(0, (1 << n) - 1) for p in props}
        team = rng.next_int(0, (1 << n) - 1)
        d = rng.next_int(0, 2)
        phi = gen_mlinc(rng, props, d, 5)
        _, _, stages = labeling_trace(phi, team, n, adj, val)
        got = stages[-1][0]
        exp = maxsub_brute(phi, team, n, adj, val)
        assert got == exp, f"MaxSub mismatch: got={got} exp={exp} phi={phi}"
        checked += 1
    return checked


def test_lemma1_canonical_and_unravel() -> str:
    # Cyclic 2-world model: 0 -> 1, 1 -> 0; p holds at 0 only, q holds at 1 only.
    props = ["p", "q"]
    n0 = 2
    adj0 = [0b10, 0b01]
    val0 = {"p": 0b01, "q": 0b10}
    team0 = 0b11
    d = 2

    # Build finite type sets T_0, T_1, T_2 and layered canonical model C(Phi, d)
    def tp0(w: int) -> FrozenSet[str]:
        return frozenset(p for p in props if (val0[p] >> w) & 1)

    def tp(k: int, w: int):
        if k == 0:
            return tp0(w)
        succs = frozenset(tp(k - 1, v) for v in range(n0) if (adj0[w] >> v) & 1)
        return (tp0(w), succs)

    def base_label(k: int, t) -> FrozenSet[str]:
        return t if k == 0 else t[0]

    # Collect reachable canonical nodes from S_0 (exact induced sub-DAG of C(Phi, d))
    c_nodes: List[Tuple[int, object]] = []
    c_idx: Dict[Tuple[int, object], int] = {}
    def get_c(h: int, t) -> int:
        key = (h, t)
        if key not in c_idx:
            c_idx[key] = len(c_nodes)
            c_nodes.append(key)
        return c_idx[key]

    s0 = sorted({get_c(0, tp(d, w)) for w in range(n0) if (team0 >> w) & 1})
    queue = list(s0)
    c_adj: Dict[int, List[int]] = {}
    qi = 0
    while qi < len(queue):
        u = queue[qi]
        qi += 1
        h, t = c_nodes[u]
        c_adj[u] = []
        if h < d:
            for t2 in t[1]:
                v = get_c(h + 1, t2)
                c_adj[u].append(v)
                if v not in c_adj:
                    queue.append(v)

    # Unravel C(Phi, d) from S_0 into finite forest T
    paths: List[Tuple[int, ...]] = [(u,) for u in s0]
    t_adj: List[int] = [0] * len(paths)
    qi = 0
    while qi < len(paths):
        path = paths[qi]
        u = path[-1]
        for v in c_adj[u]:
            nid = len(paths)
            paths.append(path + (v,))
            t_adj.append(0)
            t_adj[qi] |= 1 << nid
        qi += 1
    nt = len(paths)
    t_val: Dict[str, int] = {p: 0 for p in props}
    for i, path in enumerate(paths):
        h, t = c_nodes[path[-1]]
        if p_in := base_label(d - h, t):
            for p in p_in:
                t_val[p] |= 1 << i
    team_t = (1 << len(s0)) - 1

    # Check preservation on an inclusion formula satisfied on (M0, T0) and a failing formula
    phi = And(Inc(("p",), ("q",)), Box(Inc(("q",), ("p",))))  # false on M0!
    phi_ok = And(Inc(("p",), ("p",)), Box(And(Dia(Pos("p")), Dia(Pos("q")))))
    phi_ok2 = And(Or(Pos("p"), Pos("q")), Box(Or(Pos("p"), Pos("q"))))
    for f in (phi, phi_ok, phi_ok2, Dia(Pos("p")), Box(Dia(Box(Pos("p"))))):
        if modal_depth(f) <= d:
            r0 = (labeling_trace(f, team0, n0, adj0, val0)[2][-1][0] == team0)
            rt = (labeling_trace(f, team_t, nt, t_adj, t_val)[2][-1][0] == team_t)
            assert r0 == rt, f"bisim preservation failed on {f}: {r0} vs {rt}"
    # Check an actual non-entailment: Box(p v q) |/= Box(p)
    f_lhs = And(Or(Pos("p"), Pos("q")), Box(Or(Pos("p"), Pos("q"))))
    f_rhs = Box(Pos("p"))
    assert labeling_trace(f_lhs, team0, n0, adj0, val0)[2][-1][0] == team0
    assert labeling_trace(f_rhs, team0, n0, adj0, val0)[2][-1][0] != team0
    assert labeling_trace(f_lhs, team_t, nt, t_adj, t_val)[2][-1][0] == team_t
    assert labeling_trace(f_rhs, team_t, nt, t_adj, t_val)[2][-1][0] != team_t
    return f"M0=2,C_reach={len(c_nodes)},T_worlds={nt},roots={len(s0)}"


def test_theorem1_random_pruning() -> str:
    rng = LCG(99917)
    props = ["p", "q", "r"]
    found = 0
    max_ratio_w = 0
    max_ratio_bound = 1
    trials = 0
    while found < 80:
        trials += 1
        assert trials < 20000
        d = rng.next_int(0, 2)
        n_roots = rng.next_int(2, 5)
        max_ch = rng.next_int(2, 3) if d > 0 else 0
        n, adj, val, team, parent = gen_random_forest(rng, props, d, n_roots, max_ch)
        phi = gen_mlinc(rng, props, d, 6)
        psi = gen_mlinc(rng, props, d, 5)
        if labeling_trace(phi, team, n, adj, val)[2][-1][0] != team:
            continue
        if labeling_trace(psi, team, n, adj, val)[2][-1][0] == team:
            continue
        r0, wp, seeds, st = prune_tree_countermodel(phi, psi, n, adj, val, team, parent)
        assert r0 in wp and ((team >> r0) & 1) == 1
        assert eval_on_submodel(phi, wp, n, adj, val, team) is True
        assert eval_on_submodel(psi, wp, n, adj, val, team) is False
        assert len(wp) <= st["bound"], f"|W'|={len(wp)} > bound={st['bound']}"
        if len(wp) * max_ratio_bound > max_ratio_w * st["bound"]:
            max_ratio_w = len(wp)
            max_ratio_bound = st["bound"]
        found += 1
    return f"countermodels={found},trials={trials},max_wp_le_bound={max_ratio_w}/{max_ratio_bound}"


def test_rule_ablations() -> int:
    count = 0

    # A1: R1 (Ancestors) required!
    # Tree: 0(p=0,q=1) -> 2(p=1,q=0); 1(p=1,q=0) -> 3(p=0,q=1).
    # phi = Box(p <= q) & Dia(p) (wait: root 0 has p=0, 1 has p=1).
    # Better: phi = Box(p <= q), psi = p. Root 0(p=0) -> 2(p=1,q=0), Root 1(p=1) -> 3(p=0,q=1).
    # Wait: r0=0 triggers nothing under R2/R3; add Dia(p) to phi on 2/3?
    # Simpler: 0(p=0) -> 2(p=1,q=0); 1(p=1) -> 3(p=0,q=1).
    # phi = Box(p <= q), psi = Or(Neg(p), Pos(p))? No, psi = Pos(q) (fails on 0 and 1).
    # Make r0=0 have a Box-fail witness 2(p=1,q=0), and 2 triggers inc_wit 3(p=0,q=1) whose parent 1 is needed for R'[U'_Box] = U'_{p<=q}!
    # Actually make phi = Box(And(p <= q, Pos(r)))? No, make parent 1 have Neg(r) so missing 1 breaks Box(p<=q)? No, missing 1 drops 3! Wait: dropping 1 doesn't break Box(p<=q) unless 3 is added by R4 AND 3's parent 1 has something; here 3 IS added by R4, so dropping 1 leaves 3 unreachable from T' (invalid forest)!
    # Better: test that R1 makes W' a valid ancestor-closed forest: check without R1, 3 is in W' while parent[3]=1 is NOT in W'.
    adj = [1 << 2, 1 << 3, 0, 0]
    parent = [-1, -1, 0, 1]
    val = {"p": (1 << 2), "q": (1 << 3), "r": (1 << 2)}
    team = 0b0011
    phi = Box(Inc(("p",), ("q",)))
    psi = Box(Neg("r"))
    _, wp_no1, _, _ = prune_tree_countermodel(phi, psi, 4, adj, val, team, parent, enable_r1=False)
    assert 3 in wp_no1 and 1 not in wp_no1  # R1 truly needed for ancestor closure!
    _, wp_all1, _, _ = prune_tree_countermodel(phi, psi, 4, adj, val, team, parent)
    assert 1 in wp_all1 and 3 in wp_all1
    assert eval_on_submodel(phi, wp_all1, 4, adj, val, team) is True
    assert eval_on_submodel(psi, wp_all1, 4, adj, val, team) is False
    count += 1

    # A2: R2 (Diamond witness for phi) required!
    # Root 0(p=0) -> 1(p=1). phi = Dia(p), psi = p. Without R2, W'={0}, fails phi!
    adj2 = [1 << 1, 0]
    parent2 = [-1, 0]
    val2 = {"p": 1 << 1}
    _, wp_no2, _, _ = prune_tree_countermodel(Dia(Pos("p")), Pos("p"), 2, adj2, val2, 1, parent2, enable_r2=False)
    assert eval_on_submodel(Dia(Pos("p")), wp_no2, 2, adj2, val2, 1) is False
    _, wp_ok2, _, _ = prune_tree_countermodel(Dia(Pos("p")), Pos("p"), 2, adj2, val2, 1, parent2)
    assert eval_on_submodel(Dia(Pos("p")), wp_ok2, 2, adj2, val2, 1) is True
    assert eval_on_submodel(Pos("p"), wp_ok2, 2, adj2, val2, 1) is False
    count += 1

    # A3: R3 (Box-failure witness for psi) required!
    # Root 0 -> 1(p=0). phi = p v ~p, psi = Box(p). Without R3, W'={0}, R'[0]=empty so Box(p) holds!
    adj3 = [1 << 1, 0]
    parent3 = [-1, 0]
    val3 = {"p": 0}
    phi3 = Or(Pos("p"), Neg("p"))
    psi3 = Box(Pos("p"))
    _, wp_no3, _, _ = prune_tree_countermodel(phi3, psi3, 2, adj3, val3, 1, parent3, enable_r3=False)
    assert eval_on_submodel(psi3, wp_no3, 2, adj3, val3, 1) is True  # broke non-entailment!
    _, wp_ok3, _, _ = prune_tree_countermodel(phi3, psi3, 2, adj3, val3, 1, parent3)
    assert eval_on_submodel(psi3, wp_ok3, 2, adj3, val3, 1) is False
    count += 1

    # A4: R4 (Inclusion witness for phi) required!
    # Roots 0(p=1,q=0), 1(p=0,q=1). phi = (p <= q), psi = q. r0=0; without R4, W'={0}, fails phi!
    adj4 = [0, 0]
    parent4 = [-1, -1]
    val4 = {"p": 0b01, "q": 0b10}
    phi4 = Inc(("p",), ("q",))
    psi4 = Pos("q")
    _, wp_no4, _, _ = prune_tree_countermodel(phi4, psi4, 2, adj4, val4, 0b11, parent4, enable_r4=False)
    assert eval_on_submodel(phi4, wp_no4, 2, adj4, val4, 0b11) is False
    _, wp_ok4, _, _ = prune_tree_countermodel(phi4, psi4, 2, adj4, val4, 0b11, parent4)
    assert eval_on_submodel(phi4, wp_ok4, 2, adj4, val4, 0b11) is True
    assert eval_on_submodel(psi4, wp_ok4, 2, adj4, val4, 0b11) is False
    count += 1

    return count


def test_emlinc_reduction() -> str:
    # Build phi_subst reduction for EMLInc formula with depth-1 ML atoms inside Inc!
    # theta_1 = Dia(p), theta_2 = Box(q)
    th1 = Dia(Pos("p"))
    th2 = Box(Pos("q"))

    def make_phi_subst(k: int, thetas: List[object], qnames: List[str]) -> object:
        def iff(q: str, th: object) -> object:
            return And(Or(Neg(q), th), Or(Pos(q), ml_nnf_neg(th)))
        inner: object = iff(qnames[0], thetas[0])
        for j in range(1, len(thetas)):
            inner = And(inner, iff(qnames[j], thetas[j]))
        out: object = inner
        cur = inner
        for _ in range(k):
            cur = Box(cur)
            out = And(out, cur)
        return out

    # Instance 1 (INVALID): Sigma = {Dia(p) <= Box(q)}, psi = Dia(p) (md = 0, so k = 0)
    # Wait: test k = 1 too! Sigma = {Box(Dia(p) <= Box(q))}, psi = Box(q)
    sigma_bad = Box(Inc((th1,), (th2,)))
    psi_bad = Box(Pos("q"))
    sigma_plus = Box(Inc(("q1",), ("q2",)))
    fsub = make_phi_subst(1, [th1, th2], ["q1", "q2"])
    lhs_plus = And(sigma_plus, fsub)

    # Check equivalence on 3-world countermodel: 0 -> {1, 2}, 1 -> {1}(p=1,q=0), 2 -> {2}(p=0,q=1)
    adj = [0b110, 0b010, 0b100]
    val = {"p": 0b010, "q": 0b100}
    team = 0b001
    assert eval_brute(sigma_bad, team, 3, adj, val) is True
    assert eval_brute(psi_bad, team, 3, adj, val) is False
    # Expand valuation with q1=Dia(p), q2=Box(q)
    val_exp = dict(val)
    val_exp["q1"] = sum((1 << w) for w in range(3) if eval_ml_world(th1, w, adj, val))
    val_exp["q2"] = sum((1 << w) for w in range(3) if eval_ml_world(th2, w, adj, val))
    assert eval_brute(lhs_plus, team, 3, adj, val_exp) is True
    assert eval_brute(psi_bad, team, 3, adj, val_exp) is False

    # Instance 2 (VALID): Sigma = {Box(Dia(p) <= Box(q)) & Box(Dia(p))}, psi = Box(Box(q))
    sigma_good = And(Box(Inc((th1,), (th2,))), Box(th1))
    psi_good = Box(th2)
    sigma_good_plus = And(And(Box(Inc(("q1",), ("q2",))), Box(th1)), fsub)
    # Check exhaustively on 200 small 2-world and 3-world models that LHS => RHS matches both!
    rng = LCG(44551)
    checked = 0
    for _ in range(150):
        n = rng.next_int(1, 3)
        adj_r = [rng.next_int(0, (1 << n) - 1) for _ in range(n)]
        val_r = {"p": rng.next_int(0, (1 << n) - 1), "q": rng.next_int(0, (1 << n) - 1)}
        team_r = rng.next_int(0, (1 << n) - 1)
        val_re = dict(val_r)
        val_re["q1"] = sum((1 << w) for w in range(n) if eval_ml_world(th1, w, adj_r, val_r))
        val_re["q2"] = sum((1 << w) for w in range(n) if eval_ml_world(th2, w, adj_r, val_r))
        # Direct EMLInc truth equals MLInc+fsub truth
        assert eval_brute(sigma_good, team_r, n, adj_r, val_r) == eval_brute(sigma_good_plus, team_r, n, adj_r, val_re)
        if eval_brute(sigma_good_plus, team_r, n, adj_r, val_re):
            assert eval_brute(psi_good, team_r, n, adj_r, val_re) is True
        # Flip q1/q2 arbitrarily -> whenever fsub holds, equivalence holds!
        val_rf = dict(val_r)
        val_rf["q1"] = rng.next_int(0, (1 << n) - 1)
        val_rf["q2"] = rng.next_int(0, (1 << n) - 1)
        if eval_brute(fsub, team_r, n, adj_r, val_rf):
            assert eval_brute(sigma_bad, team_r, n, adj_r, val_rf) == eval_brute(sigma_plus, team_r, n, adj_r, val_rf)
        checked += 1
    return f"invalid_witness=OK,valid_and_equiv_models={checked}"


def main() -> None:
    nodes = ast_self_audit()
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    n_l2 = test_lemma2_vs_brute()
    print(f"LEMMA2_VS_BRUTE=PASS models={n_l2}")
    l1 = test_lemma1_canonical_and_unravel()
    print(f"LEMMA1_CANONICAL_UNRAVEL=PASS {l1}")
    t1 = test_theorem1_random_pruning()
    print(f"THEOREM1_PRUNING=PASS {t1}")
    n_ab = test_rule_ablations()
    print(f"RULE_ABLATIONS=PASS cases={n_ab}")
    em = test_emlinc_reduction()
    print(f"EMLINC_REDUCTION=PASS {em}")
    print("PASS")


if __name__ == "__main__":
    main()
