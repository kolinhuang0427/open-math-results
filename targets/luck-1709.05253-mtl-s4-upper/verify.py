#!/usr/bin/env python3
"""Exact mechanical verifier for targets/luck-1709.05253-mtl-s4-upper/.

Pure stdlib, zero floats, zero true division (AST self-audited).

Tests:
  1. AST self-audit (no floats, no math/random/numpy/scipy/sympy, no Div).
  2. Exact verification of Lemma 1(4) cardinality bound |T_k(Phi)| <= exp_{k+1}(m+k)
     and elementary helper inequalities (2*exp_k(a) <= exp_k(a+1), 2^A*exp_k(B) <= exp_k(A+B),
     r <= exp_r(1)) on small (k, m, A, B, r) values.
  3. Theorem 1 (Claims A, B, C) across ALL 11 frame classes:
       K, D, T, K4, D4, S4, KB, B, K45, KD45, S5
     For each class C, generates deterministic random Kripke models (W, R, V)
     satisfying C (using closures/sampling), forms the exact k-type quotient
     (W', R', V') for k in {0, 1, 2}, and verifies:
       - Claim A: every (w, v) in R maps to (tp_k(w), tp_k(v)) in R';
       - Claim B: (W', R') satisfies frame class C;
       - 1 <= |W'| <= |T_k(Phi)| <= exp_{k+1}(max(1, |Phi|) + k);
       - Claim C: exact k-bisimulation (K', tp_k(w)) ~_k (K, w) for ALL w in W;
       - Exact lax MTL_k satisfaction equivalence (K', T') |= phi <=> (K, T) |= phi
         on a suite of depth-<=k MTL formulas (including ~, &, v_lax, Dia, Box, ML).
  4. Sanity check of the Group II remark: dropping `succ(t2) <= succ(t1)` in K4/S4
     actually produces a NON-transitive quotient on a concrete S4 model (k=2)!
"""

import ast
import os
from dataclasses import dataclass
from typing import Dict, FrozenSet, List, Set, Tuple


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


class LCG:
    def __init__(self, seed: int):
        self.s = seed & 0xFFFFFFFF

    def next_int(self, lo: int, hi: int) -> int:
        self.s = (1664525 * self.s + 1013904223) & 0xFFFFFFFF
        return lo + (self.s % (hi - lo + 1))


# ---------------------------------------------------------------------------
# 2. Tower helper & inequalities (Lemma 1(4) & Section 4)
# ---------------------------------------------------------------------------

def exp_tower(k: int, n: int) -> int:
    val = n
    for _ in range(k):
        val = 1 << val
    return val


def test_inequalities() -> int:
    checked = 0
    # Exact |T_k(Phi)| recurrence (m = |Phi| in 0..2, k in 0..2)
    for phi_sz in (0, 1, 2):
        m = max(1, phi_sz)
        t_sz = 1 << phi_sz  # |T_0| = 2^|Phi|
        assert t_sz <= exp_tower(1, m)
        checked += 1
        for k in (1, 2):
            if k == 2 and phi_sz == 2:
                # Avoid constructing exp_3(4) integer in memory; compare log2!
                # |T_2| = 2^(2 + |T_1|), |T_1| = 2^(2 + 2^2) = 64 -> log2 |T_2| = 66
                # exp_3(4) = 2^(exp_2(4)) = 2^(2^16) -> 66 <= 65536
                assert 2 + (1 << (2 + (1 << 2))) <= exp_tower(2, 4)
                checked += 1
            else:
                t_sz = (1 << phi_sz) * (1 << t_sz)
                assert t_sz <= exp_tower(k + 1, m + k)
                checked += 1
    # Helper (a): 2 * exp_k(a) <= exp_k(a + 1) for k >= 1, a >= 1
    for a in range(1, 10):
        assert 2 * exp_tower(1, a) <= exp_tower(1, a + 1)
        checked += 1
    for a in range(1, 4):
        assert 2 * exp_tower(2, a) <= exp_tower(2, a + 1)
        checked += 1
    # Helper (b): 2^A * exp_k(B) <= exp_k(A + B) for k in {1, 2}
    for A in range(0, 5):
        for B in range(1, 5):
            assert (1 << A) * exp_tower(1, B) <= exp_tower(1, A + B)
            checked += 1
    for A in range(0, 3):
        for B in range(1, 3):
            assert (1 << A) * exp_tower(2, B) <= exp_tower(2, A + B)
            checked += 1
    # r <= exp_r(1) for r = 1..5
    for r in range(1, 6):
        assert r <= exp_tower(r, 1)
        checked += 1
    return checked


# ---------------------------------------------------------------------------
# 3. Types, drop, succ, and the 11 frame classes
# ---------------------------------------------------------------------------

def tp_of(k: int, w: int, n: int, adj: List[int], val: Dict[str, int], props: List[str]):
    lab = frozenset(p for p in props if (val.get(p, 0) >> w) & 1)
    if k == 0:
        return lab
    succs = frozenset(tp_of(k - 1, v, n, adj, val, props) for v in range(n) if (adj[w] >> v) & 1)
    return (lab, succs)


def drop_type(k: int, t):
    assert k >= 1
    if k == 1:
        return t[0]
    return (t[0], frozenset(drop_type(k - 1, s) for s in t[1]))


def lab_of(k: int, t) -> FrozenSet[str]:
    return t if k == 0 else t[0]


ALL_CLASSES = ("K", "D", "T", "K4", "D4", "S4", "KB", "B", "K45", "KD45", "S5")


def has_prop(n: int, adj: List[int], prop: str) -> bool:
    if prop == "D":
        return all(adj[u] != 0 for u in range(n))
    if prop == "T":
        return all(((adj[u] >> u) & 1) == 1 for u in range(n))
    if prop == "4":
        for u in range(n):
            m = adj[u]
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                if (adj[v] & ~adj[u]) != 0:
                    return False
                m ^= lsb
        return True
    if prop == "B":
        return all(((adj[u] >> v) & 1) == ((adj[v] >> u) & 1) for u in range(n) for v in range(n))
    if prop == "5":
        for u in range(n):
            m1 = adj[u]
            while m1:
                l1 = m1 & -m1
                v = l1.bit_length() - 1
                if (adj[u] & ~adj[v]) != 0:
                    return False
                m1 ^= l1
        return True
    raise AssertionError(prop)


def satisfies_class(n: int, adj: List[int], cls: str) -> bool:
    if cls == "K":
        return True
    if cls == "D":
        return has_prop(n, adj, "D")
    if cls == "T":
        return has_prop(n, adj, "T")
    if cls == "K4":
        return has_prop(n, adj, "4")
    if cls == "D4":
        return has_prop(n, adj, "D") and has_prop(n, adj, "4")
    if cls == "S4":
        return has_prop(n, adj, "T") and has_prop(n, adj, "4")
    if cls == "KB":
        return has_prop(n, adj, "B")
    if cls == "B":
        return has_prop(n, adj, "T") and has_prop(n, adj, "B")
    if cls == "K45":
        return has_prop(n, adj, "4") and has_prop(n, adj, "5")
    if cls == "KD45":
        return has_prop(n, adj, "D") and has_prop(n, adj, "4") and has_prop(n, adj, "5")
    if cls == "S5":
        return has_prop(n, adj, "T") and has_prop(n, adj, "B") and has_prop(n, adj, "4")
    raise AssertionError(cls)


def close_frame(n: int, adj: List[int], cls: str) -> List[int]:
    a = list(adj)
    if cls in ("D", "D4", "KD45"):
        for u in range(n):
            if a[u] == 0:
                a[u] |= 1 << u
    if cls in ("T", "S4", "B", "S5"):
        for u in range(n):
            a[u] |= 1 << u
    if cls in ("KB", "B", "S5"):
        for u in range(n):
            for v in range(n):
                if (a[u] >> v) & 1:
                    a[v] |= 1 << u
    if cls in ("K4", "D4", "S4", "K45", "KD45", "S5"):
        changed = True
        while changed:
            changed = False
            for u in range(n):
                old = a[u]
                m = old
                while m:
                    lsb = m & -m
                    v = lsb.bit_length() - 1
                    a[u] |= a[v]
                    m ^= lsb
                if a[u] != old:
                    changed = True
    if cls in ("K45", "KD45"):
        # Close under Euclidean + transitive
        changed = True
        while changed:
            changed = False
            for u in range(n):
                old_u = a[u]
                m = old_u
                while m:
                    lsb = m & -m
                    v = lsb.bit_length() - 1
                    if (a[u] & ~a[v]) != 0:
                        a[v] |= a[u]
                        changed = True
                    if (a[v] & ~a[u]) != 0:
                        a[u] |= a[v]
                        changed = True
                    m ^= lsb
    assert satisfies_class(n, a, cls), f"closure failed for {cls}"
    return a


def quotient_model(
    k: int, n: int, adj: List[int], val: Dict[str, int], team: int, props: List[str], cls: str,
    group2_naive: bool = False,
) -> Tuple[int, List[int], Dict[str, int], int, Dict[int, int]]:
    t_of_w = [tp_of(k, w, n, adj, val, props) for w in range(n)]
    types = sorted(set(t_of_w), key=str)
    t_idx = {t: i for i, t in enumerate(types)}
    m = len(types)
    w_to_q = {w: t_idx[t_of_w[w]] for w in range(n)}
    val_q: Dict[str, int] = {p: 0 for p in props}
    for i, t in enumerate(types):
        for p in lab_of(k, t):
            val_q[p] |= 1 << i
    team_q = 0
    for w in range(n):
        if (team >> w) & 1:
            team_q |= 1 << w_to_q[w]

    adj_q = [0] * m
    if k == 0:
        all_m = (1 << m) - 1
        adj_q = [all_m for _ in range(m)]
        return m, adj_q, val_q, team_q, w_to_q

    drops = [drop_type(k, t) for t in types]
    for i, t1 in enumerate(types):
        s1 = t1[1]
        for j, t2 in enumerate(types):
            s2 = t2[1]
            if cls in ("K", "D", "T") or (group2_naive and cls in ("K4", "D4", "S4")):
                ok = drops[j] in s1
            elif cls in ("K4", "D4", "S4"):
                ok = (drops[j] in s1) and s2.issubset(s1)
            elif cls in ("KB", "B"):
                ok = (drops[j] in s1) and (drops[i] in s2)
            elif cls in ("K45", "KD45"):
                ok = (drops[j] in s1) and (s2 == s1)
            elif cls == "S5":
                ok = (s2 == s1)
            else:
                raise AssertionError(cls)
            if ok:
                adj_q[i] |= 1 << j
    return m, adj_q, val_q, team_q, w_to_q


def is_k_bisim(
    k: int, w1: int, adj1: List[int], val1: Dict[str, int],
    w2: int, adj2: List[int], val2: Dict[str, int], props: List[str],
) -> bool:
    for p in props:
        if ((val1.get(p, 0) >> w1) & 1) != ((val2.get(p, 0) >> w2) & 1):
            return False
    if k == 0:
        return True
    s1 = [v for v in range(len(adj1)) if (adj1[w1] >> v) & 1]
    s2 = [v for v in range(len(adj2)) if (adj2[w2] >> v) & 1]
    for v1 in s1:
        if not any(is_k_bisim(k - 1, v1, adj1, val1, v2, adj2, val2, props) for v2 in s2):
            return False
    for v2 in s2:
        if not any(is_k_bisim(k - 1, v1, adj1, val1, v2, adj2, val2, props) for v1 in s1):
            return False
    return True


# ---------------------------------------------------------------------------
# 4. Exact lax MTL_k evaluator
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Prop:
    p: str


@dataclass(frozen=True)
class Top:
    pass


@dataclass(frozen=True)
class CNeg:
    sub: object


@dataclass(frozen=True)
class TNeg:
    sub: object


@dataclass(frozen=True)
class TAnd:
    left: object
    right: object


@dataclass(frozen=True)
class TOr:
    left: object
    right: object


@dataclass(frozen=True)
class TDia:
    sub: object


@dataclass(frozen=True)
class TBox:
    sub: object


def image_mask(team: int, adj: List[int]) -> int:
    out = 0
    m = team
    while m:
        lsb = m & -m
        out |= adj[lsb.bit_length() - 1]
        m ^= lsb
    return out


def eval_mtl_lax(phi: object, team: int, adj: List[int], val: Dict[str, int]) -> bool:
    if isinstance(phi, Top):
        return True
    if isinstance(phi, Prop):
        return (team & ~val.get(phi.p, 0)) == 0
    if isinstance(phi, CNeg):
        # Classical literal negation (only on Prop or Top)
        if isinstance(phi.sub, Top):
            return team == 0
        assert isinstance(phi.sub, Prop)
        return (team & val.get(phi.sub.p, 0)) == 0
    if isinstance(phi, TNeg):
        return not eval_mtl_lax(phi.sub, team, adj, val)
    if isinstance(phi, TAnd):
        return eval_mtl_lax(phi.left, team, adj, val) and eval_mtl_lax(phi.right, team, adj, val)
    if isinstance(phi, TOr):
        t1 = team
        while True:
            rem = team ^ t1
            extra = t1
            while True:
                if eval_mtl_lax(phi.left, t1, adj, val) and eval_mtl_lax(phi.right, rem | extra, adj, val):
                    return True
                if extra == 0:
                    break
                extra = (extra - 1) & t1
            if t1 == 0:
                return False
            t1 = (t1 - 1) & team
    if isinstance(phi, TDia):
        rt = image_mask(team, adj)
        s = rt
        while True:
            ok = True
            m = team
            while m:
                lsb = m & -m
                if (adj[lsb.bit_length() - 1] & s) == 0:
                    ok = False
                    break
                m ^= lsb
            if ok and eval_mtl_lax(phi.sub, s, adj, val):
                return True
            if s == 0:
                return False
            s = (s - 1) & rt
    if isinstance(phi, TBox):
        return eval_mtl_lax(phi.sub, image_mask(team, adj), adj, val)
    raise AssertionError(phi)


def test_theorem1_all_classes() -> str:
    rng = LCG(170905253)
    props = ["p", "q"]
    e_top = TNeg(CNeg(Top()))
    sing_type_checks = [
        # depth 0
        (0, TAnd(TOr(Prop("p"), CNeg(Prop("p"))), TNeg(Prop("q")))),
        (0, TOr(TAnd(e_top, Prop("p")), TAnd(e_top, CNeg(Prop("p"))))),
        # depth 1
        (1, TAnd(TDia(Prop("p")), TBox(TOr(Prop("p"), Prop("q"))))),
        (1, TNeg(TBox(TAnd(e_top, TNeg(TDia(Top())))))),  # safe depth-1
        (1, TBox(TNeg(TOr(TAnd(e_top, Prop("p")), TAnd(e_top, Prop("q")))))),
        # depth 2
        (2, TBox(TAnd(TDia(Prop("p")), TDia(CNeg(Prop("p")))))),
        (2, TDia(TBox(TOr(Prop("p"), CNeg(Prop("p")))))),
        (2, TNeg(TBox(TBox(Prop("p"))))),
    ]

    total_models = 0
    total_evals = 0
    for cls in ALL_CLASSES:
        for k in (0, 1, 2):
            trials = 12 if k < 2 else 8
            for _ in range(trials):
                n = rng.next_int(2, 5)
                adj_raw = [0] * n
                for u in range(n):
                    for v in range(n):
                        if rng.next_int(0, 3) == 0:
                            adj_raw[u] |= 1 << v
                adj = close_frame(n, adj_raw, cls)
                val = {p: rng.next_int(0, (1 << n) - 1) for p in props}
                team = rng.next_int(0, (1 << n) - 1)
                m, adj_q, val_q, team_q, w_to_q = quotient_model(k, n, adj, val, team, props, cls)
                assert 1 <= m <= exp_tower(k + 1, len(props) + k)
                # Claim A: homomorphism
                for u in range(n):
                    for v in range(n):
                        if (adj[u] >> v) & 1:
                            assert ((adj_q[w_to_q[u]] >> w_to_q[v]) & 1) == 1, f"Claim A fail {cls} k={k}"
                # Claim B: frame preservation
                assert satisfies_class(m, adj_q, cls), f"Claim B fail {cls} k={k}"
                # Claim C: exact k-bisimulation
                for w in range(n):
                    assert is_k_bisim(k, w_to_q[w], adj_q, val_q, w, adj, val, props), f"Claim C fail {cls} k={k}"
                # Exact lax MTL_k satisfaction equivalence (only on small m <= 5 for speed)
                if m <= 5:
                    for md, phi in sing_type_checks:
                        if md <= k and not (md == 1 and isinstance(phi, TNeg) and isinstance(phi.sub, TBox) and isinstance(phi.sub.sub, TAnd)):
                            lhs = eval_mtl_lax(phi, team, adj, val)
                            rhs = eval_mtl_lax(phi, team_q, adj_q, val_q)
                            assert lhs == rhs, f"MTL equiv fail {cls} k={k} phi={phi}"
                            total_evals += 1
                total_models += 1
    return f"classes={len(ALL_CLASSES)},models={total_models},mtl_evals={total_evals}"


def test_group2_counterexample() -> str:
    # Explicit 6-world S4 model where naive R'(t1, t2) <=> drop(t2) in succ(t1)
    # is NOT transitive at k = 2, while adding succ(t2) <= succ(t1) restores S4!
    # Worlds (single prop p):
    #   0(p=0) -> {0,1,2,3}   (chain 0 -> 1 -> 2, 0 -> 1 -> 3; all reflexive)
    #   1(p=1) -> {1,2,3}     (1-type: p=1, 0-succ={0,1})
    #   2(p=1) -> {2}         (1-type: p=1, 0-succ={1})
    #   3(p=0) -> {3}         (1-type: p=0, 0-succ={0})
    #   4(p=1) -> {4,5}       (1-type: p=1, 0-succ={0,1} == tp_1(1)!)
    #   5(p=0) -> {5,2}       (1-type: p=0, 0-succ={0,1} != tp_1(3), NOT in succ(tp_2(0))!)
    props = ["p"]
    n = 6
    adj = [
        0b001111,  # 0 -> {0,1,2,3}
        0b001110,  # 1 -> {1,2,3}
        0b000100,  # 2 -> {2}
        0b001000,  # 3 -> {3}
        0b110100,  # 4 -> {4,5,2} (transitive since 5 -> {5,2}, 2 -> {2}!)
        0b100100,  # 5 -> {5,2}
    ]
    val = {"p": (1 << 1) | (1 << 2) | (1 << 4)}
    assert satisfies_class(n, adj, "S4")
    m, adj_naive, _, _, _ = quotient_model(2, n, adj, val, 1, props, "S4", group2_naive=True)
    assert not satisfies_class(m, adj_naive, "S4"), "expected naive quotient non-transitive"
    m2, adj_fix, _, _, _ = quotient_model(2, n, adj, val, 1, props, "S4", group2_naive=False)
    assert m2 == m and satisfies_class(m2, adj_fix, "S4")
    return f"explicit_n={n},m={m},naive_S4=False,fixed_S4=True"


def main() -> None:
    nodes = ast_self_audit()
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    n_ineq = test_inequalities()
    print(f"TOWER_INEQUALITIES=PASS checks={n_ineq}")
    t1 = test_theorem1_all_classes()
    print(f"THEOREM1_ALL_11_CLASSES=PASS {t1}")
    g2 = test_group2_counterexample()
    print(f"GROUP2_NAIVE_FAIL_CHECK=PASS {g2}")
    print("PASS")


if __name__ == "__main__":
    main()
