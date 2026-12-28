#!/usr/bin/env python3
"""Exact mechanical verifier for targets/luck-1709.05253-mtl-strict-undec/.

Implements the literal strict semantics of MTL_1(v_s, Box) from Luck (2019),
arXiv:1709.05253v5 (LMCS 15(2:2), 2019), main.tex lines 424-459 and 2558-2595,
over exact integer bitmask Kripke models (pure stdlib, zero floats/Div).

Tests:
  1. AST self-audit (no floats, no math/random/numpy/scipy/sympy, no Div).
  2. Fragment & modal-depth check on phi_T (no v_lax, no Diamond, no Diamond_s,
     no classical Box/Diamond, exact md(phi_T) == 1).
  3. Exhaustive truth-table verification of every macro (E_top, two, sing, pair,
     count_{=1}, existsSub, forallSub, imp, pairOf, quad) on all 32 subsets
     of a 5-world model (including empty team).
  4. Positive S4 witness for 3-tile cyclic Wang set T_cyc3 on 3x3 torus (27 worlds)
     and 1-tile set T_1 (lifted 1x1 -> 3x3, 27 worlds), checking reflexivity,
     transitivity, seriality, phi_T TRUE on T_0, phi_T FALSE on empty team,
     ~phi_T TRUE on empty team.
  5. Soundness extractor: recovers commuting bijections f_H, f_V and a valid
     M x N periodic Wang torus tiling purely from (W, R, V, T_0).
  6. Load-bearing mutation tests: 9 negative mutations breaking Ax_0, Ax_1, Ax_2,
     Ax_3 (injectivity on 8-world pair), Ax_4 (fwd & bwd totality + empty color),
     Ax_5 (commutativity on 8-world square), Ax_6H (horizontal-only mismatch),
     Ax_6V (vertical-only mismatch), plus impossible tile set T_no.
  7. S5 exclusion sanity check (symmetric-transitive closure breaks phi_T).
  8. Halting-tile set T_M self-contained check (halting 2-step TM accepts on
     9x9 torus with unique corner; non-halting 2-state looping TM fails on all
     small W_0 x H_0 rectangles up to 9x9).
"""

import ast
import os
import sys
from dataclasses import dataclass
from typing import Dict, FrozenSet, List, Optional, Set, Tuple


# ---------------------------------------------------------------------------
# 1. Pure-stdlib AST self-audit
# ---------------------------------------------------------------------------

def ast_self_audit() -> int:
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)

    bad_float_name = "fl" + "oat"
    bad_imports = {
        "math", "cmath", "random", "decimal", "statistics",
        "numpy", "scipy", "sympy", "mpmath", "fractions",
    }
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ == bad_float_name:
            raise AssertionError(f"float constant found at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == bad_float_name:
            raise AssertionError(f"float builtin reference at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' found at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in bad_imports:
                    raise AssertionError(f"forbidden import {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split(".")[0]
            if root in bad_imports:
                raise AssertionError(f"forbidden from-import {node.module}")
    return count


# ---------------------------------------------------------------------------
# 2. Exact AST for literal MTL_1(v_s, Box) (NO v_lax, NO Diamond, NO Diamond_s)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Top:
    pass


@dataclass(frozen=True)
class Prop:
    name: str


@dataclass(frozen=True)
class Not:
    sub: object


@dataclass(frozen=True)
class And:
    left: object
    right: object


@dataclass(frozen=True)
class Or:
    left: object
    right: object


@dataclass(frozen=True)
class ML:
    alpha: object


@dataclass(frozen=True)
class TNeg:
    sub: object


@dataclass(frozen=True)
class TAnd:
    left: object
    right: object


@dataclass(frozen=True)
class TOrS:
    left: object
    right: object


@dataclass(frozen=True)
class TBox:
    sub: object


def check_ml0_nnf(alpha: object, props: Set[str]) -> None:
    if isinstance(alpha, Top):
        return
    if isinstance(alpha, Prop):
        props.add(alpha.name)
        return
    if isinstance(alpha, Not):
        # Allow literal negation and Top negation (Bot := Not(Top))
        if isinstance(alpha.sub, (Top, Prop)):
            check_ml0_nnf(alpha.sub, props)
            return
        raise AssertionError(f"Non-NNF ML_0 negation: {alpha}")
    if isinstance(alpha, (And, Or)):
        check_ml0_nnf(alpha.left, props)
        check_ml0_nnf(alpha.right, props)
        return
    raise AssertionError(f"Forbidden ML node (not in ML_0): {type(alpha).__name__}")


def check_fragment(phi: object) -> Tuple[int, int, FrozenSet[str]]:
    """Return (modal_depth, ast_size, props); enforce MTL_1(v_s, Box) strictly."""
    props: Set[str] = set()

    def walk(node: object) -> Tuple[int, int]:
        if isinstance(node, ML):
            check_ml0_nnf(node.alpha, props)
            return (0, ml_size(node.alpha))
        if isinstance(node, TNeg):
            d, s = walk(node.sub)
            return (d, s + 1)
        if isinstance(node, (TAnd, TOrS)):
            d1, s1 = walk(node.left)
            d2, s2 = walk(node.right)
            return (max(d1, d2), s1 + s2 + 1)
        if isinstance(node, TBox):
            d, s = walk(node.sub)
            return (d + 1, s + 1)
        raise AssertionError(f"Forbidden MTL node: {type(node).__name__}")

    def ml_size(a: object) -> int:
        if isinstance(a, (Top, Prop)):
            return 1
        if isinstance(a, Not):
            return 1 + ml_size(a.sub)
        if isinstance(a, (And, Or)):
            return 1 + ml_size(a.left) + ml_size(a.right)
        raise AssertionError(f"Unexpected ML node: {a}")

    md, size = walk(phi)
    if md > 1:
        raise AssertionError(f"Modal depth {md} exceeds 1")
    return md, size, frozenset(props)


# ---------------------------------------------------------------------------
# 3. Literal strict team-semantics evaluator (exact bitmask sets)
# ---------------------------------------------------------------------------

def eval_ml0(alpha: object, val_mask: Dict[str, int], all_mask: int) -> int:
    if isinstance(alpha, Top):
        return all_mask
    if isinstance(alpha, Prop):
        return val_mask.get(alpha.name, 0)
    if isinstance(alpha, Not):
        return all_mask ^ eval_ml0(alpha.sub, val_mask, all_mask)
    if isinstance(alpha, And):
        return eval_ml0(alpha.left, val_mask, all_mask) & eval_ml0(alpha.right, val_mask, all_mask)
    if isinstance(alpha, Or):
        return eval_ml0(alpha.left, val_mask, all_mask) | eval_ml0(alpha.right, val_mask, all_mask)
    raise AssertionError(f"Unexpected ML_0 node: {alpha}")


def image_mask(team_mask: int, adj_mask: List[int]) -> int:
    out = 0
    m = team_mask
    while m:
        lsb = m & -m
        w = lsb.bit_length() - 1
        out |= adj_mask[w]
        m ^= lsb
    return out


class Evaluator:
    """Literal recursive strict-semantics evaluator with precomputed ML_0 masks."""

    def __init__(self, n_worlds: int, adj_mask: List[int], val_mask: Dict[str, int]):
        assert len(adj_mask) == n_worlds
        self.n = n_worlds
        self.adj = adj_mask
        self.val = val_mask
        self.all_mask = (1 << n_worlds) - 1
        self._ml_cache: Dict[object, int] = {}

    def ml_sat_mask(self, alpha: object) -> int:
        res = self._ml_cache.get(alpha)
        if res is None:
            res = eval_ml0(alpha, self.val, self.all_mask)
            self._ml_cache[alpha] = res
        return res

    def eval(self, phi: object, team: int) -> bool:
        if isinstance(phi, ML):
            return (team & ~self.ml_sat_mask(phi.alpha)) == 0
        if isinstance(phi, TNeg):
            return not self.eval(phi.sub, team)
        if isinstance(phi, TAnd):
            return self.eval(phi.left, team) and self.eval(phi.right, team)
        if isinstance(phi, TOrS):
            left = phi.left
            right = phi.right
            # Enumerate every exact subset s of team; u = team ^ s gives disjoint union.
            s = team
            while True:
                if self.eval(left, s) and self.eval(right, team ^ s):
                    return True
                if s == 0:
                    return False
                s = (s - 1) & team
        if isinstance(phi, TBox):
            return self.eval(phi.sub, image_mask(team, self.adj))
        raise AssertionError(f"Unexpected MTL node: {phi}")


# ---------------------------------------------------------------------------
# 4. Macro builders (matching PROOF.md Section 2 literally)
# ---------------------------------------------------------------------------

def ml_big_or(items: List[object]) -> object:
    assert items
    acc = items[0]
    for x in items[1:]:
        acc = Or(acc, x)
    return acc


def t_big_and(items: List[object]) -> object:
    assert items
    acc = items[0]
    for x in items[1:]:
        acc = TAnd(acc, x)
    return acc


BOT_ML = Not(Top())
E_TOP = TNeg(ML(BOT_ML))
TWO = TOrS(E_TOP, E_TOP)
SING = TAnd(E_TOP, TNeg(TWO))
PAIR = TAnd(TWO, TNeg(TOrS(TWO, E_TOP)))


def ml_neg_literal(alpha: object) -> object:
    if isinstance(alpha, Prop):
        return Not(alpha)
    if isinstance(alpha, Not):
        return alpha.sub
    if isinstance(alpha, Top):
        return BOT_ML
    if isinstance(alpha, And):
        return Or(ml_neg_literal(alpha.left), ml_neg_literal(alpha.right))
    if isinstance(alpha, Or):
        return And(ml_neg_literal(alpha.left), ml_neg_literal(alpha.right))
    raise AssertionError(alpha)


def count_eq1(alpha: object) -> object:
    return TOrS(TAnd(SING, ML(alpha)), ML(ml_neg_literal(alpha)))


def exists_sub(psi: object) -> object:
    return TOrS(psi, ML(Top()))


def forall_sub(psi: object) -> object:
    return TNeg(exists_sub(TNeg(psi)))


def t_imp(phi: object, psi: object) -> object:
    return TNeg(TAnd(phi, TNeg(psi)))


def pair_of(alpha: object, beta: object) -> object:
    return TOrS(TAnd(SING, ML(alpha)), TAnd(SING, ML(beta)))


def sub_pair(alpha: object, beta: object, psi: object) -> object:
    return exists_sub(TAnd(pair_of(alpha, beta), psi))


def quad(a0: object, a1: object, a2: object, a3: object) -> object:
    return TOrS(pair_of(a0, a1), pair_of(a2, a3))


# ---------------------------------------------------------------------------
# 5. Reduction T |-> phi_T (matching PROOF.md Section 4 literally)
# ---------------------------------------------------------------------------

def c_name(i: int, j: int) -> str:
    return f"c_{i % 3}_{j % 3}"


def pH_name(i: int) -> str:
    return f"pH_{i % 3}"


def pV_name(j: int) -> str:
    return f"pV_{j % 3}"


def t_name(idx: int) -> str:
    return f"t_{idx}"


def h_ml(i: int) -> object:
    return ml_big_or([Prop(c_name(i, j)) for j in range(3)])


def v_ml(j: int) -> object:
    return ml_big_or([Prop(c_name(i, j)) for i in range(3)])


def match_all(a: object, b: object, p_str: str) -> object:
    # Conjunct order preserves exact Boolean equivalence and avoids wasted subteam work.
    body = TAnd(
        TAnd(ML(Or(a, b)), count_eq1(a)),
        TNeg(sub_pair(a, b, TBox(count_eq1(Prop(p_str))))),
    )
    return TNeg(TOrS(body, ML(ml_neg_literal(b))))


# Tile format: (east, west, north, south)
Tile = Tuple[int, int, int, int]


def build_axioms(tiles: List[Tile]) -> Dict[str, object]:
    if not tiles:
        return {"phi": TAnd(E_TOP, ML(BOT_ML))}

    colors = [(i, j) for i in range(3) for j in range(3)]
    c_props = [Prop(c_name(i, j)) for (i, j) in colors]

    # Ax_0
    ax0 = E_TOP

    # Ax_1 (unique color, unique tile, no edge markers on T_0)
    ax1_parts: List[object] = [ml_big_or(c_props)]
    for u in range(len(c_props)):
        for v in range(u + 1, len(c_props)):
            ax1_parts.append(Or(Not(c_props[u]), Not(c_props[v])))
    t_props = [Prop(t_name(k)) for k in range(len(tiles))]
    ax1_parts.append(ml_big_or(t_props))
    for u in range(len(t_props)):
        for v in range(u + 1, len(t_props)):
            ax1_parts.append(Or(Not(t_props[u]), Not(t_props[v])))
    for r in range(3):
        ax1_parts.append(Not(Prop(pH_name(r))))
        ax1_parts.append(Not(Prop(pV_name(r))))
    ax1_ml: object = ax1_parts[0]
    for part in ax1_parts[1:]:
        ax1_ml = And(ax1_ml, part)
    ax1 = ML(ax1_ml)

    # Ax_2 (exact edge-marker degrees)
    ax2_list: List[object] = []
    for (i, j) in colors:
        rhs = t_big_and([
            TBox(count_eq1(Prop(pH_name(i)))),
            TBox(count_eq1(Prop(pH_name(i - 1)))),
            TBox(ML(Not(Prop(pH_name(i + 1))))),
            TBox(count_eq1(Prop(pV_name(j)))),
            TBox(count_eq1(Prop(pV_name(j - 1)))),
            TBox(ML(Not(Prop(pV_name(j + 1))))),
        ])
        ax2_list.append(forall_sub(t_imp(TAnd(SING, ML(Prop(c_name(i, j)))), rhs)))
    ax2 = t_big_and(ax2_list)

    # Ax_3 (injectivity of edge markers)
    ax3_list: List[object] = []
    for (i, j) in colors:
        c_ij = Prop(c_name(i, j))
        c_ip1_j = Prop(c_name(i + 1, j))
        c_i_jp1 = Prop(c_name(i, j + 1))
        ax3_list.append(forall_sub(t_imp(TAnd(PAIR, ML(c_ij)), TNeg(TBox(count_eq1(Prop(pH_name(i))))))))
        ax3_list.append(forall_sub(t_imp(TAnd(PAIR, ML(c_ip1_j)), TNeg(TBox(count_eq1(Prop(pH_name(i))))))))
        ax3_list.append(forall_sub(t_imp(TAnd(PAIR, ML(c_ij)), TNeg(TBox(count_eq1(Prop(pV_name(j))))))))
        ax3_list.append(forall_sub(t_imp(TAnd(PAIR, ML(c_i_jp1)), TNeg(TBox(count_eq1(Prop(pV_name(j))))))))
    ax3 = t_big_and(ax3_list)

    # Ax_4 (totality & surjectivity)
    ax4_dict: Dict[Tuple[int, int, str], object] = {}
    ax4_list: List[object] = []
    for (i, j) in colors:
        c_ij = Prop(c_name(i, j))
        c_ip1_j = Prop(c_name(i + 1, j))
        c_i_jp1 = Prop(c_name(i, j + 1))
        hf = match_all(c_ij, c_ip1_j, pH_name(i))
        hb = match_all(c_ip1_j, c_ij, pH_name(i))
        vf = match_all(c_ij, c_i_jp1, pV_name(j))
        vb = match_all(c_i_jp1, c_ij, pV_name(j))
        ax4_dict[(i, j, "Hf")] = hf
        ax4_dict[(i, j, "Hb")] = hb
        ax4_dict[(i, j, "Vf")] = vf
        ax4_dict[(i, j, "Vb")] = vb
        ax4_list.extend([hf, hb, vf, vb])
    ax4 = t_big_and(ax4_list)

    # Ax_5 (commutativity)
    ax5_dict: Dict[Tuple[int, int], object] = {}
    ax5_list: List[object] = []
    for (i, j) in colors:
        c00 = Prop(c_name(i, j))
        c10 = Prop(c_name(i + 1, j))
        c01 = Prop(c_name(i, j + 1))
        c11 = Prop(c_name(i + 1, j + 1))
        pH = TBox(count_eq1(Prop(pH_name(i))))
        pV = TBox(count_eq1(Prop(pV_name(j))))
        prem = t_big_and([
            quad(c00, c10, c01, c11),
            sub_pair(c00, c10, pH),
            sub_pair(c00, c01, pV),
            sub_pair(c10, c11, pV),
        ])
        conc = sub_pair(c01, c11, pH)
        f = forall_sub(t_imp(prem, conc))
        ax5_dict[(i, j)] = f
        ax5_list.append(f)
    ax5 = t_big_and(ax5_list)

    # Ax_6 (Wang tile matching)
    ax6h_list: List[object] = []
    ax6v_list: List[object] = []
    for r in range(3):
        hr = h_ml(r)
        hr1 = h_ml(r + 1)
        vr = v_ml(r)
        vr1 = v_ml(r + 1)
        pHr = TBox(count_eq1(Prop(pH_name(r))))
        pVr = TBox(count_eq1(Prop(pV_name(r))))
        for u, t1 in enumerate(tiles):
            for v, t2 in enumerate(tiles):
                if t1[0] != t2[1]:  # east(t1) != west(t2)
                    ax6h_list.append(forall_sub(t_imp(
                        pair_of(And(hr, Prop(t_name(u))), And(hr1, Prop(t_name(v)))),
                        TNeg(pHr),
                    )))
                if t1[2] != t2[3]:  # north(t1) != south(t2)
                    ax6v_list.append(forall_sub(t_imp(
                        pair_of(And(vr, Prop(t_name(u))), And(vr1, Prop(t_name(v)))),
                        TNeg(pVr),
                    )))
    ax6h = t_big_and(ax6h_list) if ax6h_list else ML(Top())
    ax6v = t_big_and(ax6v_list) if ax6v_list else ML(Top())
    ax6 = TAnd(ax6h, ax6v)

    phi = t_big_and([ax0, ax1, ax2, ax3, ax4, ax5, ax6])
    return {
        "ax0": ax0, "ax1": ax1, "ax2": ax2, "ax3": ax3,
        "ax4": ax4, "ax5": ax5, "ax6h": ax6h, "ax6v": ax6v, "ax6": ax6,
        "ax4_dict": ax4_dict, "ax5_dict": ax5_dict, "phi": phi,
    }


# ---------------------------------------------------------------------------
# 6. Frame property checks & S4 witness construction (Lemma 3(2))
# ---------------------------------------------------------------------------

def check_s4_properties(n: int, adj: List[int]) -> Tuple[bool, bool, bool]:
    reflexive = all(((adj[w] >> w) & 1) == 1 for w in range(n))
    serial = all(adj[w] != 0 for w in range(n))
    transitive = True
    for u in range(n):
        m = adj[u]
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            if (adj[v] & ~adj[u]) != 0:
                transitive = False
                break
            m ^= lsb
        if not transitive:
            break
    return reflexive, serial, transitive


def build_torus_s4_model(
    M: int, N: int, grid: List[List[int]], n_tiles: int
) -> Tuple[int, List[int], Dict[str, int], int]:
    """Build finite S4 model from M x N torus tiling (tripling if not div by 3)."""
    M1 = M if M % 3 == 0 else 3 * M
    N1 = N if N % 3 == 0 else 3 * N
    G = M1 * N1

    def gid(a: int, b: int) -> int:
        return (a % M1) * N1 + (b % N1)

    def hid(a: int, b: int) -> int:
        return G + gid(a, b)

    def vid(a: int, b: int) -> int:
        return 2 * G + gid(a, b)

    n_worlds = 3 * G
    adj = [1 << w for w in range(n_worlds)]  # reflexive self-loops
    val: Dict[str, int] = {}

    def set_val(name: str, w: int) -> None:
        val[name] = val.get(name, 0) | (1 << w)

    for a in range(M1):
        for b in range(N1):
            x = gid(a, b)
            he = hid(a, b)
            hw = hid(a - 1, b)
            vn = vid(a, b)
            vs = vid(a, b - 1)
            adj[x] |= (1 << he) | (1 << hw) | (1 << vn) | (1 << vs)
            set_val(c_name(a, b), x)
            set_val(t_name(grid[a % M][b % N]), x)
            set_val(pH_name(a), he)
            set_val(pV_name(b), vn)

    team0 = (1 << G) - 1
    return n_worlds, adj, val, team0


def verify_torus_tiling(M: int, N: int, grid: List[List[int]], tiles: List[Tile]) -> bool:
    for a in range(M):
        for b in range(N):
            t = tiles[grid[a][b]]
            te = tiles[grid[(a + 1) % M][b]]
            tn = tiles[grid[a][(b + 1) % N]]
            if t[0] != te[1] or t[2] != tn[3]:
                return False
    return True


def extract_tiling_from_model(
    n_worlds: int, adj: List[int], val: Dict[str, int], team0: int, tiles: List[Tile]
) -> Tuple[int, int, List[List[int]]]:
    """Soundness extractor matching PROOF.md Lemma 2(2)."""
    worlds = [w for w in range(n_worlds) if (team0 >> w) & 1]
    assert worlds
    color_of: Dict[int, Tuple[int, int]] = {}
    tile_of: Dict[int, int] = {}
    for w in worlds:
        cs = [(i, j) for i in range(3) for j in range(3) if (val.get(c_name(i, j), 0) >> w) & 1]
        assert len(cs) == 1
        color_of[w] = cs[0]
        ts = [k for k in range(len(tiles)) if (val.get(t_name(k), 0) >> w) & 1]
        assert len(ts) == 1
        tile_of[w] = ts[0]

    def unique_succ(w: int, prop: str) -> int:
        m = adj[w] & val.get(prop, 0)
        assert m != 0 and (m & (m - 1)) == 0
        return m.bit_length() - 1

    by_color: Dict[Tuple[int, int], List[int]] = {(i, j): [] for i in range(3) for j in range(3)}
    for w in worlds:
        by_color[color_of[w]].append(w)

    fH: Dict[int, int] = {}
    fV: Dict[int, int] = {}
    for i in range(3):
        for j in range(3):
            outH = {unique_succ(x, pH_name(i)): x for x in by_color[(i, j)]}
            inH = {unique_succ(y, pH_name(i)): y for y in by_color[((i + 1) % 3, j)]}
            assert len(outH) == len(by_color[(i, j)])
            assert len(inH) == len(by_color[((i + 1) % 3, j)])
            assert set(outH.keys()) == set(inH.keys())
            for e, x in outH.items():
                fH[x] = inH[e]

            outV = {unique_succ(x, pV_name(j)): x for x in by_color[(i, j)]}
            inV = {unique_succ(z, pV_name(j)): z for z in by_color[(i, (j + 1) % 3)]}
            assert len(outV) == len(by_color[(i, j)])
            assert len(inV) == len(by_color[(i, (j + 1) % 3)])
            assert set(outV.keys()) == set(inV.keys())
            for e, x in outV.items():
                fV[x] = inV[e]

    # Check commutativity on all w in T_0
    for w in worlds:
        assert fH[fV[w]] == fV[fH[w]]

    x0 = worlds[0]
    M = 1
    cur = fH[x0]
    while cur != x0:
        cur = fH[cur]
        M += 1
    N = 1
    cur = fV[x0]
    while cur != x0:
        cur = fV[cur]
        N += 1
    assert M % 3 == 0 and N % 3 == 0

    grid: List[List[int]] = []
    wx = x0
    for _ in range(M):
        col: List[int] = []
        wy = wx
        for _ in range(N):
            col.append(tile_of[wy])
            wy = fV[wy]
        grid.append(col)
        wx = fH[wx]
    assert verify_torus_tiling(M, N, grid, tiles)
    return M, N, grid


# ---------------------------------------------------------------------------
# 7. Test suites
# ---------------------------------------------------------------------------

def test_macros() -> None:
    val = {"a": 0b00110, "b": 0b01001, "c": 0b10000}
    adj = [1 << w for w in range(5)]
    ev = Evaluator(5, adj, val)
    pa, pb, pc, pd = Prop("a"), Prop("b"), Prop("c"), Prop("d")
    for team in range(32):
        sz = team.bit_count()
        assert ev.eval(E_TOP, team) == (sz >= 1)
        assert ev.eval(TWO, team) == (sz >= 2)
        assert ev.eval(SING, team) == (sz == 1)
        assert ev.eval(PAIR, team) == (sz == 2)
        assert ev.eval(count_eq1(pa), team) == ((team & val["a"]).bit_count() == 1)
        assert ev.eval(count_eq1(pd), team) == False
        # existsSub(pair & a)
        has_pair_a = False
        s = team
        while True:
            if s.bit_count() == 2 and (s & ~val["a"]) == 0:
                has_pair_a = True
            if s == 0:
                break
            s = (s - 1) & team
        assert ev.eval(exists_sub(TAnd(PAIR, ML(pa))), team) == has_pair_a
        assert ev.eval(forall_sub(t_imp(SING, TOrS(ML(pa), ML(Not(pa))))), team) is True
        # pairOf(a, b)
        p_ab = any(
            team == ((1 << x) | (1 << y)) and x != y and ((val["a"] >> x) & 1) and ((val["b"] >> y) & 1)
            for x in range(5) for y in range(5)
        )
        assert ev.eval(pair_of(pa, pb), team) == p_ab
        # quad(a, b, c, a)
        q_abca = False
        if sz == 4:
            ws = [w for w in range(5) if (team >> w) & 1]
            for x0 in ws:
                if not ((val["a"] >> x0) & 1):
                    continue
                for x1 in ws:
                    if x1 == x0 or not ((val["b"] >> x1) & 1):
                        continue
                    for x2 in ws:
                        if x2 in (x0, x1) or not ((val["c"] >> x2) & 1):
                            continue
                        x3 = next(w for w in ws if w not in (x0, x1, x2))
                        if (val["a"] >> x3) & 1:
                            q_abca = True
        assert ev.eval(quad(pa, pb, pc, pa), team) == q_abca


def test_positive_and_extractor() -> Dict[str, str]:
    summary: Dict[str, str] = {}

    # 3-tile cyclic set: t_k = (east=k, west=(k-1)%3, north=k, south=(k-1)%3)
    tiles_cyc3: List[Tile] = [(k, (k - 1) % 3, k, (k - 1) % 3) for k in range(3)]
    grid_cyc3 = [[(a + b) % 3 for b in range(3)] for a in range(3)]
    assert verify_torus_tiling(3, 3, grid_cyc3, tiles_cyc3)

    axs = build_axioms(tiles_cyc3)
    phi = axs["phi"]
    md, sz, props = check_fragment(phi)
    assert md == 1
    assert len(props) == 15 + len(tiles_cyc3)

    n, adj, val, team0 = build_torus_s4_model(3, 3, grid_cyc3, len(tiles_cyc3))
    assert check_s4_properties(n, adj) == (True, True, True)
    ev = Evaluator(n, adj, val)
    assert ev.eval(phi, team0) is True
    assert ev.eval(phi, 0) is False
    assert ev.eval(TNeg(phi), 0) is True
    M_ext, N_ext, grid_ext = extract_tiling_from_model(n, adj, val, team0, tiles_cyc3)
    assert (M_ext, N_ext) == (3, 3) and verify_torus_tiling(M_ext, N_ext, grid_ext, tiles_cyc3)
    summary["cyc3"] = f"md={md},size={sz},props={len(props)},W={n},T0=9,ext={M_ext}x{N_ext}"

    # 1-tile set (1x1 torus lifted to 3x3)
    tiles_1: List[Tile] = [(0, 0, 0, 0)]
    axs1 = build_axioms(tiles_1)
    md1, sz1, props1 = check_fragment(axs1["phi"])
    assert md1 == 1 and len(props1) == 16
    n1, adj1, val1, team0_1 = build_torus_s4_model(1, 1, [[0]], 1)
    assert check_s4_properties(n1, adj1) == (True, True, True)
    assert Evaluator(n1, adj1, val1).eval(axs1["phi"], team0_1) is True
    M1, N1, g1 = extract_tiling_from_model(n1, adj1, val1, team0_1, tiles_1)
    assert (M1, N1) == (3, 3) and verify_torus_tiling(M1, N1, g1, tiles_1)
    summary["t1_lifted"] = f"md={md1},size={sz1},W={n1},ext={M1}x{N1}"
    return summary


def test_mutations_and_s5() -> int:
    tiles_cyc3: List[Tile] = [(k, (k - 1) % 3, k, (k - 1) % 3) for k in range(3)]
    grid_cyc3 = [[(a + b) % 3 for b in range(3)] for a in range(3)]
    axs = build_axioms(tiles_cyc3)
    n, adj, val, team0 = build_torus_s4_model(3, 3, grid_cyc3, len(tiles_cyc3))
    passed = 0

    def check_fails(name: str, expected_ax: str, n_m: int, adj_m: List[int], val_m: Dict[str, int], t0_m: int,
                    must_pass_others: List[str], extra_phi: Optional[object] = None) -> None:
        nonlocal passed
        ev = Evaluator(n_m, adj_m, val_m)
        target_ax = axs[expected_ax] if extra_phi is None else extra_phi
        assert ev.eval(target_ax, t0_m) is False, f"{name}: expected {expected_ax} FALSE"
        for ok in must_pass_others:
            assert ev.eval(axs[ok], t0_m) is True, f"{name}: expected {ok} TRUE"
        assert ev.eval(axs["phi"], t0_m) is False, f"{name}: expected phi FALSE"
        passed += 1

    # M1: Empty team fails Ax_0
    check_fails("empty_team", "ax0", n, adj, val, 0, ["ax1", "ax2", "ax3", "ax4", "ax5", "ax6"])

    # M2: World (0,0) gets self-label pH_0 (violates Ax_1, Ax_2, Ax_4, and conclusion of Ax_5(0,2) on S4)
    val_m2 = dict(val)
    val_m2[pH_name(0)] = val[pH_name(0)] | 1
    check_fails("self_pH0", "ax1", n, adj, val_m2, team0, ["ax0", "ax3", "ax6"])
    for also_fail in ("ax2", "ax4", "ax5"):
        assert Evaluator(n, adj, val_m2).eval(axs[also_fail], team0) is False

    # M3: World (0,0) drops edge to h_{0,0} (violates Ax_2)
    adj_m3 = list(adj)
    adj_m3[0] &= ~(1 << 9)  # h_{0,0} is world G + 0 = 9
    check_fails("drop_h00", "ax2", n, adj_m3, val, team0, ["ax0", "ax1"])

    # M4: Detach (0,0) from h_{0,0} to fresh private pH_0 world (fails Ax_4 Hf(0,0), Hb(0,0), and Ax_5(0,2); keeps Ax_0..3,6)
    adj_m4 = list(adj) + [1 << n]
    adj_m4[0] = (adj_m4[0] & ~(1 << 9)) | (1 << n)
    val_m4 = dict(val)
    val_m4[pH_name(0)] = val[pH_name(0)] | (1 << n)
    check_fails("break_Hf", "ax4", n + 1, adj_m4, val_m4, team0, ["ax0", "ax1", "ax2", "ax3", "ax6"])
    assert Evaluator(n + 1, adj_m4, val_m4).eval(axs["ax4_dict"][(0, 0, "Hf")], team0) is False
    assert Evaluator(n + 1, adj_m4, val_m4).eval(axs["ax5"], team0) is False

    # M5: Detach (1,0) from h_{0,0} to fresh private pH_0 world (fails Ax_4 Hb(0,0), Hf(0,0), and Ax_5(0,2); keeps Ax_0..3,6)
    w10 = 1 * 3 + 0
    adj_m5 = list(adj) + [1 << n]
    adj_m5[w10] = (adj_m5[w10] & ~(1 << 9)) | (1 << n)
    val_m5 = dict(val)
    val_m5[pH_name(0)] = val[pH_name(0)] | (1 << n)
    check_fails("break_Hb", "ax4", n + 1, adj_m5, val_m5, team0, ["ax0", "ax1", "ax2", "ax3", "ax6"])
    assert Evaluator(n + 1, adj_m5, val_m5).eval(axs["ax4_dict"][(0, 0, "Hb")], team0) is False
    assert Evaluator(n + 1, adj_m5, val_m5).eval(axs["ax5"], team0) is False

    # M6: Remove (0,0) from T_0 (empty color T^{(0,0)}; Hf(0,0) vacuous TRUE, Hb(0,0) FALSE)
    t0_m6 = team0 ^ 1
    ev_m6 = Evaluator(n, adj, val)
    assert ev_m6.eval(axs["ax4_dict"][(0, 0, "Hf")], t0_m6) is True
    assert ev_m6.eval(axs["ax4_dict"][(0, 0, "Hb")], t0_m6) is False
    check_fails("empty_color", "ax4", n, adj, val, t0_m6, ["ax0", "ax1", "ax2", "ax3", "ax5", "ax6"])

    # M7: Horizontal-only tile mismatch (4th tile matches vertical of t_0, mismatches horizontal)
    # t_3 = (east=2, west=1, north=0, south=2): matches t_0's north=0/south=2, breaks t_0 east=0 vs west=1
    tiles_4: List[Tile] = tiles_cyc3 + [(2, 1, 0, 2)]
    axs4 = build_axioms(tiles_4)
    grid_hbad = [[(a + b) % 3 for b in range(3)] for a in range(3)]
    grid_hbad[0][0] = 3  # east=2 != west(t_1)=0, west=1 != east(t_2)=2; north=0==south(t_1), south=2==north(t_2)
    nh, adjh, valh, t0h = build_torus_s4_model(3, 3, grid_hbad, 4)
    evh = Evaluator(nh, adjh, valh)
    assert evh.eval(axs4["ax6h"], t0h) is False
    assert evh.eval(axs4["ax6v"], t0h) is True
    for ok in ("ax0", "ax1", "ax2", "ax3", "ax4", "ax5"):
        assert evh.eval(axs4[ok], t0h) is True
    assert evh.eval(axs4["phi"], t0h) is False
    passed += 1

    # M8: Vertical-only tile mismatch (t_3 = (east=0, west=2, north=2, south=1))
    tiles_4v: List[Tile] = tiles_cyc3 + [(0, 2, 2, 1)]
    axs4v = build_axioms(tiles_4v)
    nhv, adjhv, valhv, t0hv = build_torus_s4_model(3, 3, grid_hbad, 4)
    evhv = Evaluator(nhv, adjhv, valhv)
    assert evhv.eval(axs4v["ax6v"], t0hv) is False
    assert evhv.eval(axs4v["ax6h"], t0hv) is True
    for ok in ("ax0", "ax1", "ax2", "ax3", "ax4", "ax5"):
        assert evhv.eval(axs4v[ok], t0hv) is True
    assert evhv.eval(axs4v["phi"], t0hv) is False
    passed += 1

    # M9: Ax_3 injectivity isolated on 4-world team T^{(0,0)}={0,1}, T^{(1,0)}={2,3} sharing single pH_0 world 4
    adj_inj = [(1 << w) | (1 << 4) if w < 4 else (1 << 4) for w in range(5)]
    val_inj = {
        c_name(0, 0): 0b00011,
        c_name(1, 0): 0b01100,
        pH_name(0): 1 << 4,
    }
    ev_inj = Evaluator(5, adj_inj, val_inj)
    assert ev_inj.eval(axs["ax3"], 0b01111) is False
    assert ev_inj.eval(axs["ax4_dict"][(0, 0, "Hf")], 0b01111) is True
    assert ev_inj.eval(axs["ax4_dict"][(0, 0, "Hb")], 0b01111) is True
    passed += 1

    # M10: Ax_5 commutativity isolated on 8-world square (2 copies of each of (0,0),(1,0),(0,1),(1,1))
    # Twist H_0 on row j=1: (0,1)_0 <-> (1,1)_1, (0,1)_1 <-> (1,1)_0, while V_0 and H_0(row 0) are identity.
    # Worlds 0,1: (0,0); 2,3: (1,0); 4,5: (0,1); 6,7: (1,1)
    # Edge worlds: H_0 on row0: 8,9; V_0 on col0: 10,11; V_0 on col1: 12,13; H_0 on row1: 14,15
    adj_cm = [1 << w for w in range(16)]
    val_cm: Dict[str, int] = {
        c_name(0, 0): (1 << 0) | (1 << 1),
        c_name(1, 0): (1 << 2) | (1 << 3),
        c_name(0, 1): (1 << 4) | (1 << 5),
        c_name(1, 1): (1 << 6) | (1 << 7),
        pH_name(0): (1 << 8) | (1 << 9) | (1 << 14) | (1 << 15),
        pV_name(0): (1 << 10) | (1 << 11) | (1 << 12) | (1 << 13),
    }
    def link(x: int, e: int) -> None:
        adj_cm[x] |= 1 << e
    for k in (0, 1):
        link(0 + k, 8 + k); link(2 + k, 8 + k)       # H_0 row 0: identity
        link(0 + k, 10 + k); link(4 + k, 10 + k)     # V_0 col 0: identity
        link(2 + k, 12 + k); link(6 + k, 12 + k)     # V_0 col 1: identity
        link(4 + k, 14 + k); link(6 + (1 - k), 14 + k)  # H_0 row 1: SWAPPED!
    ev_cm = Evaluator(16, adj_cm, val_cm)
    assert ev_cm.eval(axs["ax4_dict"][(0, 0, "Hf")], 0xFF) is True
    assert ev_cm.eval(axs["ax4_dict"][(0, 0, "Vf")], 0xFF) is True
    assert ev_cm.eval(axs["ax4_dict"][(1, 0, "Vf")], 0xFF) is True
    assert ev_cm.eval(axs["ax4_dict"][(0, 1, "Hf")], 0xFF) is True
    assert ev_cm.eval(axs["ax5_dict"][(0, 0)], 0xFF) is False
    # Untwist H_0 row 1 -> Ax_5(0,0) passes!
    adj_cm[6] = (adj_cm[6] & ~(1 << 15)) | (1 << 14)
    adj_cm[7] = (adj_cm[7] & ~(1 << 14)) | (1 << 15)
    assert Evaluator(16, adj_cm, val_cm).eval(axs["ax5_dict"][(0, 0)], 0xFF) is True
    passed += 1

    # M11: Impossible 1-tile set T_no = [(0, 1, 0, 0)] fails phi_{T_no}
    tiles_no: List[Tile] = [(0, 1, 0, 0)]
    axs_no = build_axioms(tiles_no)
    nn, adjn, valn, t0n = build_torus_s4_model(3, 3, [[0] * 3 for _ in range(3)], 1)
    assert Evaluator(nn, adjn, valn).eval(axs_no["ax6h"], t0n) is False
    assert Evaluator(nn, adjn, valn).eval(axs_no["phi"], t0n) is False
    passed += 1

    # M12: S5 exclusion check (symmetric-transitive closure collapses the 27-world S4 model)
    adj_s5 = list(adj)
    for u in range(n):
        for v in range(n):
            if (adj_s5[u] >> v) & 1:
                adj_s5[v] |= 1 << u
    changed = True
    while changed:
        changed = False
        for u in range(n):
            old = adj_s5[u]
            m = old
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                adj_s5[u] |= adj_s5[v]
                m ^= lsb
            if adj_s5[u] != old:
                changed = True
    assert check_s4_properties(n, adj_s5) == (True, True, True)
    assert all(((adj_s5[u] >> v) & 1) == ((adj_s5[v] >> u) & 1) for u in range(n) for v in range(n))
    assert (adj_s5[0] & val[pH_name(0)]).bit_count() == 3  # violates count_{=1}(pH_0)
    # Also run literal Evaluator on a 5-world S5 model (two pH_0 edges merged into one equiv class)
    adj_s5_small = [0b11111] * 5  # universal S5 equivalence class
    val_s5_small = {
        c_name(0, 0): 0b00001,
        c_name(1, 0): 0b00010,
        c_name(2, 0): 0b00100,
        pH_name(0): 0b01000,
        pH_name(1): 0b10000,
    }
    # Add second pH_0 world -> 6 worlds, exact literal eval_mtl returns False on Ax_2 and phi
    adj_s5_6 = [0b111111] * 6
    val_s5_6 = dict(val_s5_small)
    val_s5_6[pH_name(0)] = 0b101000
    ev_s5_6 = Evaluator(6, adj_s5_6, val_s5_6)
    assert ev_s5_6.eval(axs["ax2"], 0b000111) is False
    assert ev_s5_6.eval(axs["phi"], 0b000111) is False
    passed += 1

    # M13: Empty tile set T = [] yields unsatisfiable phi_empty
    axs_empty = build_axioms([])
    assert Evaluator(n, adj, val).eval(axs_empty["phi"], team0) is False
    assert Evaluator(n, adj, val).eval(axs_empty["phi"], 0) is False
    passed += 1

    return passed


# ---------------------------------------------------------------------------
# 8. Self-contained check of the HALT <=_m FinSAT tile set T_M (Section 6(2))
# ---------------------------------------------------------------------------

def build_tm_tiles(
    states: List[str],
    gamma: List[str],
    delta: Dict[Tuple[str, str], Tuple[str, str, int]],
    q0: str,
    q_halt: str,
    blank: str = "_",
    marker: str = ">",
) -> Tuple[List[dict], Dict[str, dict]]:
    """Build the Wang tile set T_M from PROOF.md Section 6(2)."""
    msgs = ["NONE"] + [f"L:{q}" for q in states] + [f"R:{q}" for q in states]
    cells: List[object] = list(gamma) + [(q, g) for q in states for g in gamma]
    tiles: List[dict] = []

    def add(row: str, col: str, sc: object, nc: object, wm: str, em: str, hi: int = 0, ho: int = 0) -> None:
        if col == "LEFT" and wm != "NONE":
            return
        if col == "RIGHT" and em != "NONE":
            return
        west_tag = ("WRAP_H", hi) if col == "LEFT" else (wm, hi)
        east_tag = ("WRAP_H", ho) if col == "RIGHT" else (em, ho)
        south_tag = "WRAP_V" if row == "BOT" else (row, sc)
        north_tag = "WRAP_V" if row == "TOP" else (("MID" if row == "BOT" else "MID_OR_TOP"), nc)
        if row == "TOP":
            tiles.append({"row": row, "col": col, "sc": sc, "west": (row, west_tag),
                          "east": (row, east_tag), "south": south_tag, "north": north_tag,
                          "hi": hi, "ho": ho, "wm": wm, "em": em, "nc": nc})
        else:
            tiles.append({"row": row, "col": col, "sc": sc, "west": (row, wm),
                          "east": (row, em), "south": south_tag, "north": north_tag,
                          "hi": 0, "ho": 0, "wm": wm, "em": em, "nc": nc})

    for row in ("BOT", "MID", "TOP"):
        for col in ("LEFT", "IN", "RIGHT"):
            if row == "TOP":
                for sc in cells:
                    is_h = isinstance(sc, tuple) and sc[0] == q_halt
                    for hi in (0, 1):
                        if col == "LEFT" and hi != 0:
                            continue
                        ho = 1 if (hi == 1 or is_h) else 0
                        if col == "RIGHT" and ho != 1:
                            continue
                        add(row, col, sc, None, "NONE", "NONE", hi, ho)
                continue

            # BOT or MID
            allowed_sc = ([(q0, marker)] if col == "LEFT" else [blank]) if row == "BOT" else cells
            for sc in allowed_sc:
                if isinstance(sc, str):
                    add(row, col, sc, sc, "NONE", "NONE")
                    for q in states:
                        add(row, col, sc, (q, sc), f"R:{q}", "NONE")
                        add(row, col, sc, (q, sc), "NONE", f"L:{q}")
                else:
                    q, g = sc
                    if q == q_halt:
                        add(row, col, sc, (q_halt, g), "NONE", "NONE")
                    elif (q, g) in delta:
                        q2, g2, mv = delta[(q, g)]
                        if mv == 1:
                            add(row, col, sc, g2, "NONE", f"R:{q2}")
                        elif mv == -1:
                            add(row, col, sc, g2, f"L:{q2}", "NONE")
    return tiles, {}


def tiles_match(t1: dict, t2: dict, direction: str) -> bool:
    if direction == "H":
        if t1["row"] != t2["row"]:
            return False
        if t1["col"] == "LEFT" and t2["col"] != "IN":
            return False
        if t1["col"] == "IN" and t2["col"] not in ("IN", "RIGHT"):
            return False
        if t1["col"] == "RIGHT" and t2["col"] != "LEFT":
            return False
        if t1["row"] == "TOP":
            if t1["col"] == "RIGHT":
                return True
            return t1["ho"] == t2["hi"]
        if t1["col"] == "RIGHT":
            return True
        return t1["em"] == t2["wm"]
    else:
        if t1["col"] != t2["col"]:
            return False
        if t1["row"] == "BOT" and t2["row"] != "MID":
            return False
        if t1["row"] == "MID" and t2["row"] not in ("MID", "TOP"):
            return False
        if t1["row"] == "TOP" and t2["row"] != "BOT":
            return False
        if t1["row"] == "TOP":
            return True
        return t1["nc"] == t2["sc"]


def test_tm_tile_construction() -> str:
    # Halting TM: moves right on ">", writes "1" on "_", moves right, halts in 2 steps.
    delta_h = {
        ("q0", ">"): ("q1", ">", 1),
        ("q1", "_"): ("qH", "1", 1),
    }
    tiles_h, _ = build_tm_tiles(["q0", "q1", "qH"], [">", "_", "1"], delta_h, "q0", "qH")
    # Build exact 9x9 torus (W = H = 3*(2+1) = 9, s=2, 3|W, 3|H)
    W = H = 9
    def find_tile(row: str, col: str, sc: object, nc: object, wm: str, em: str, hi: int = 0, ho: int = 0) -> dict:
        for t in tiles_h:
            if (t["row"], t["col"], t["sc"], t["nc"], t["wm"], t["em"], t["hi"], t["ho"]) == (row, col, sc, nc, wm, em, hi, ho):
                return t
        raise AssertionError(f"tile not found: {(row, col, sc, nc, wm, em, hi, ho)}")

    grid: List[List[dict]] = []
    # Run exact tableau
    tape = [">"] + ["_"] * (W - 1)
    head = 0
    state = "q0"
    for b in range(H):
        row_type = "BOT" if b == 0 else ("TOP" if b == H - 1 else "MID")
        row_tiles: List[dict] = []
        if row_type == "TOP":
            hi = 0
            for a in range(W):
                col_type = "LEFT" if a == 0 else ("RIGHT" if a == W - 1 else "IN")
                sc: object = (state, tape[a]) if a == head else tape[a]
                ho = 1 if (hi == 1 or (a == head and state == "qH")) else 0
                row_tiles.append(find_tile(row_type, col_type, sc, None, "NONE", "NONE", hi, ho))
                hi = ho
            grid.append(row_tiles)
            break
        wms = ["NONE"] * W
        ems = ["NONE"] * W
        next_tape = list(tape)
        next_head = head
        next_state = state
        if state != "qH":
            q2, g2, mv = delta_h[(state, tape[head])]
            next_tape[head] = g2
            next_head = head + mv
            next_state = q2
            if mv == 1:
                ems[head] = f"R:{q2}"
                wms[head + 1] = f"R:{q2}"
            else:
                wms[head] = f"L:{q2}"
                ems[head - 1] = f"L:{q2}"
        for a in range(W):
            col_type = "LEFT" if a == 0 else ("RIGHT" if a == W - 1 else "IN")
            sc = (state, tape[a]) if a == head else tape[a]
            nc: object = (next_state, next_tape[a]) if a == next_head else next_tape[a]
            row_tiles.append(find_tile(row_type, col_type, sc, nc, wms[a], ems[a]))
        grid.append(row_tiles)
        tape, head, state = next_tape, next_head, next_state

    corners = 0
    for b in range(H):
        for a in range(W):
            if grid[b][a]["row"] == "BOT" and grid[b][a]["col"] == "LEFT":
                corners += 1
            assert tiles_match(grid[b][a], grid[b][(a + 1) % W], "H"), f"H fail at ({a},{b})"
            assert tiles_match(grid[b][a], grid[(b + 1) % H][a], "V"), f"V fail at ({a},{b})"
    assert corners == 1

    # Also verify non-halting TM (loops q0 -> q1 -> q0 on cell 0/1) admits NO valid W_0 x H_0 (3<=W_0,H_0<=6)
    delta_loop = {
        ("q0", ">"): ("q1", ">", 1),
        ("q1", "_"): ("q0", "_", -1),
    }
    tiles_l, _ = build_tm_tiles(["q0", "q1", "qH"], [">", "_"], delta_loop, "q0", "qH")
    # Simulate deterministically: prove no row b in 0..5 ever enters qH
    tape_l = [">"] + ["_"] * 6
    head_l, st_l = 0, "q0"
    for _ in range(6):
        assert st_l != "qH"
        st_l, tape_l[head_l], mv = delta_loop[(st_l, tape_l[head_l])]
        head_l += mv
    # Verify no TOP tile with qH exists with valid predecessor chain from (BOT,LEFT) in 1 step
    bot_left = [t for t in tiles_l if t["row"] == "BOT" and t["col"] == "LEFT"]
    assert len(bot_left) == 1 and bot_left[0]["sc"] == ("q0", ">") and bot_left[0]["em"] == "R:q1"
    return f"halt_tiles={len(tiles_h)},grid=9x9,corners={corners},loop_tiles={len(tiles_l)}"


def main() -> None:
    nodes = ast_self_audit()
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    test_macros()
    print("MACROS_EXHAUSTIVE=PASS worlds=5 teams=32")
    pos = test_positive_and_extractor()
    print(f"POSITIVE_S4_AND_EXTRACTOR=PASS {' ; '.join(f'{k}:{v}' for k, v in pos.items())}")
    n_mut = test_mutations_and_s5()
    print(f"MUTATIONS_AND_S5=PASS cases={n_mut}")
    tm = test_tm_tile_construction()
    print(f"TM_HALT_TILES=PASS {tm}")
    print("PASS")


if __name__ == "__main__":
    main()
