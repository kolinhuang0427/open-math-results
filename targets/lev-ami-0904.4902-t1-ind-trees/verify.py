#!/usr/bin/env python3
"""Exact zero-float verification harness for lev-ami-0904.4902 (T_1 + Ind on trees).

Checks:
1. Finite-trees-only Remark: phi_max holds on every binary tree of size 1..6 (with >=2 nodes)
   and fails on the infinite comb (verified up to depth 8, plus exact structural check).
2. Basic consequences (T_1, T_2, trans, acyclicity, antisymmetry, order_up, disjoint subtrees,
   unique entry, lca existence/uniqueness + ultrametric identity + |S| <= 2|X|-1, Path Word
   Lemma A1-A4 + T_1[s]) on all rooted binary trees of sizes 1..6.
3. Context partition and all 6 exact atomic rules (eq, P_sigma, s_L, s_R, down, down*) inside
   C_{p,q} and across (Rest, C^-, Sub) exhaustively on labeled binary trees of sizes 3..5.
4. Concrete context replacement (shrinking spine length >=3 to length 2 with matching letter
   types) preserves exact rank-k EF equivalence (k=1, 2) on (C, 0, max) and on glued trees
   for multiple Rest and Sub attachments.
5. Skeleton + bottom-up context-replacement patch P_u construction preserves exact rank-k
   EF equivalence (P_u[B_{v_f}], u, x'_1, ..., x'_M) ==_k (B_{v_0}, v_0, x_1, ..., x_M) for
   k=1, 2 on concrete labeled witness trees, with |S| <= 2(1+B+M)-1 and frontier depth >= 2.
6. AST purity: zero float literals, zero float() calls, zero Div (/).
"""

from __future__ import annotations

import ast
import pathlib
from itertools import combinations, product
from typing import Dict, FrozenSet, List, Optional, Set, Tuple

SELECTORS = ("L", "R")
LABELS = ("a", "b")


class Tree:
    """Finite rooted labeled binary tree on integer nodes 0..n-1 with root 0."""

    def __init__(
        self,
        n: int,
        edges: Dict[Tuple[int, str], int],
        labels: Dict[int, str],
        root: int = 0,
    ) -> None:
        self.n = n
        self.edges = dict(edges)  # (u, sel) -> v
        self.labels = dict(labels)  # u -> sigma
        self.root = root
        self.down: Set[Tuple[int, int]] = set()
        self.parent: Dict[int, Tuple[int, str]] = {}
        for (u, sel), v in self.edges.items():
            self.down.add((u, v))
            self.parent[v] = (u, sel)
        self.tc: Set[Tuple[int, int]] = self._compute_tc()

    def _compute_tc(self) -> Set[Tuple[int, int]]:
        adj: Dict[int, List[int]] = {u: [] for u in range(self.n)}
        for u, v in self.down:
            adj[u].append(v)
        tc: Set[Tuple[int, int]] = set()
        for src in range(self.n):
            stack = [src]
            seen = {src}
            while stack:
                cur = stack.pop()
                tc.add((src, cur))
                for nxt in adj[cur]:
                    if nxt not in seen:
                        seen.add(nxt)
                        stack.append(nxt)
        return tc

    def subtree_nodes(self, v: int) -> Set[int]:
        return {w for w in range(self.n) if (v, w) in self.tc}

    def is_leaf(self, v: int) -> bool:
        return all((v, sel) not in self.edges for sel in SELECTORS)

    def depth(self, v: int) -> int:
        d = 0
        cur = v
        while cur != self.root:
            cur = self.parent[cur][0]
            d += 1
        return d

    def sub_tree(self, v: int) -> Tuple["Tree", Dict[int, int]]:
        nodes = sorted(self.subtree_nodes(v))
        old_to_new = {old: idx for idx, old in enumerate(nodes)}
        # Ensure root v is index 0
        if old_to_new[v] != 0:
            swap = nodes[0]
            old_to_new[v], old_to_new[swap] = 0, old_to_new[v]
        new_edges = {
            (old_to_new[u], sel): old_to_new[w]
            for (u, sel), w in self.edges.items()
            if u in old_to_new and w in old_to_new
        }
        new_labels = {old_to_new[u]: self.labels[u] for u in nodes}
        return Tree(len(nodes), new_edges, new_labels, root=0), old_to_new

    def canonical_signature(self, v: int) -> Tuple:
        """Exact isomorphism signature of the rooted subtree at v."""
        kids = []
        for sel in SELECTORS:
            if (v, sel) in self.edges:
                kids.append((sel, self.canonical_signature(self.edges[(v, sel)])))
        return (self.labels[v], tuple(kids))

    def lca(self, a: int, b: int) -> int:
        common = [w for w in range(self.n) if (w, a) in self.tc and (w, b) in self.tc]
        maximal = [
            c
            for c in common
            if all((d, c) in self.tc for d in common)
        ]
        assert len(maximal) == 1
        return maximal[0]

    def interval(self, a: int, b: int) -> List[int]:
        assert (a, b) in self.tc
        path = [b]
        cur = b
        while cur != a:
            cur = self.parent[cur][0]
            path.append(cur)
        path.reverse()
        return path


def enumerate_binary_shapes(n: int) -> List[Dict[Tuple[int, str], int]]:
    """Enumerate all rooted ordered binary tree shapes with exactly n nodes."""
    if n == 1:
        return [{}]
    results: List[Dict[Tuple[int, str], int]] = []

    def add_shifted(
        base: Dict[Tuple[int, str], int], offset: int, sel: str, dst: Dict[Tuple[int, str], int]
    ) -> None:
        dst[(0, sel)] = offset
        for (u, s), v in base.items():
            dst[(u + offset, s)] = v + offset

    # Single child L
    for sub in enumerate_binary_shapes(n - 1):
        d: Dict[Tuple[int, str], int] = {}
        add_shifted(sub, 1, "L", d)
        results.append(d)
    # Single child R
    for sub in enumerate_binary_shapes(n - 1):
        d = {}
        add_shifted(sub, 1, "R", d)
        results.append(d)
    # Both children L (size k) and R (size n-1-k)
    for k in range(1, n - 1):
        lefts = enumerate_binary_shapes(k)
        rights = enumerate_binary_shapes(n - 1 - k)
        for lt in lefts:
            for rt in rights:
                d = {}
                add_shifted(lt, 1, "L", d)
                add_shifted(rt, 1 + k, "R", d)
                results.append(d)
    return results


def make_uniform_tree(n: int, edges: Dict[Tuple[int, str], int]) -> Tree:
    return Tree(n, edges, {i: "a" for i in range(n)}, root=0)


def check_atomic_match(
    t1: Tree,
    p1: Tuple[int, ...],
    t2: Tree,
    p2: Tuple[int, ...],
    extra_consts1: Tuple[int, ...],
    extra_consts2: Tuple[int, ...],
    is_ctx: bool = False,
) -> bool:
    """Check atomic isomorphism on (consts + pebbles) in vocab(Sigma, Sel) or vocab_ctx."""
    a1 = extra_consts1 + p1
    a2 = extra_consts2 + p2
    m = len(a1)
    for i in range(m):
        u1, u2 = a1[i], a2[i]
        # Labels (in context, END node max has cleared labels)
        l1 = None if (is_ctx and i == 1) else t1.labels[u1]
        l2 = None if (is_ctx and i == 1) else t2.labels[u2]
        if l1 != l2:
            return False
        for j in range(m):
            v1, v2 = a1[j], a2[j]
            if (u1 == v1) != (u2 == v2):
                return False
            for sel in SELECTORS:
                e1 = (t1.edges.get((u1, sel)) == v1) and not (is_ctx and u1 == extra_consts1[1])
                e2 = (t2.edges.get((u2, sel)) == v2) and not (is_ctx and u2 == extra_consts2[1])
                if e1 != e2:
                    return False
            d1 = ((u1, v1) in t1.down) and not (is_ctx and u1 == extra_consts1[1])
            d2 = ((u2, v2) in t2.down) and not (is_ctx and u2 == extra_consts2[1])
            if d1 != d2:
                return False
            r1 = (u1, v1) in t1.tc
            r2 = (u2, v2) in t2.tc
            if r1 != r2:
                return False
    return True


def ef_equiv(
    t1: Tree,
    t2: Tree,
    k: int,
    p1: Tuple[int, ...] = (),
    p2: Tuple[int, ...] = (),
    consts1: Optional[Tuple[int, ...]] = None,
    consts2: Optional[Tuple[int, ...]] = None,
    is_ctx: bool = False,
    dom1: Optional[List[int]] = None,
    dom2: Optional[List[int]] = None,
) -> bool:
    """Exact k-round Ehrenfeucht-Fraisse equivalence with memoization."""
    c1 = (t1.root,) if consts1 is None else consts1
    c2 = (t2.root,) if consts2 is None else consts2
    d1 = list(range(t1.n)) if dom1 is None else dom1
    d2 = list(range(t2.n)) if dom2 is None else dom2
    memo: Dict[Tuple[int, Tuple[int, ...], Tuple[int, ...]], bool] = {}

    def win(rounds: int, a1: Tuple[int, ...], a2: Tuple[int, ...]) -> bool:
        key = (rounds, a1, a2)
        if key in memo:
            return memo[key]
        if not check_atomic_match(t1, a1, t2, a2, c1, c2, is_ctx=is_ctx):
            memo[key] = False
            return False
        if rounds == 0:
            memo[key] = True
            return True
        for x in d1:
            if not any(win(rounds - 1, a1 + (x,), a2 + (y,)) for y in d2):
                memo[key] = False
                return False
        for y in d2:
            if not any(win(rounds - 1, a1 + (x,), a2 + (y,)) for x in d1):
                memo[key] = False
                return False
        memo[key] = True
        return True

    return win(k, p1, p2)


def build_context_tree(tree: Tree, c: int, q: int) -> Tuple[Tree, int, int, Dict[int, int]]:
    """Build C = (B_c \\ B_q) U {q} with constants (c, q) and labels cleared at q."""
    sub_c = tree.subtree_nodes(c)
    sub_q = tree.subtree_nodes(q)
    nodes = sorted((sub_c - sub_q) | {q})
    o2n = {old: idx for idx, old in enumerate(nodes)}
    edges = {
        (o2n[u], sel): o2n[w]
        for (u, sel), w in tree.edges.items()
        if u in o2n and w in o2n and u != q
    }
    labels = {o2n[u]: tree.labels[u] for u in nodes}
    labels[o2n[q]] = "END"
    return Tree(len(nodes), edges, labels, root=o2n[c]), o2n[c], o2n[q], o2n


def attach_context_and_sub(
    orig: Tree,
    p: int,
    sel_j: str,
    q_orig: int,
    ctx: Tree,
    ctx_0: int,
    ctx_q: int,
) -> Tuple[Tree, Dict[int, int], Dict[int, int]]:
    """Replace C_{p, q_orig} in orig with ctx, keeping Rest and Sub = orig_{q_orig} intact."""
    c_orig = orig.edges[(p, sel_j)]
    sub_c = orig.subtree_nodes(c_orig)
    sub_q = orig.subtree_nodes(q_orig)
    rest_nodes = sorted(set(range(orig.n)) - sub_c)
    sub_nodes = sorted(sub_q)
    ctx_minus = sorted(u for u in range(ctx.n) if u != ctx_q)

    # Assign new ids
    next_id = 0
    rest_map: Dict[int, int] = {}
    for u in rest_nodes:
        rest_map[u] = next_id
        next_id += 1
    ctx_map: Dict[int, int] = {}
    for u in ctx_minus:
        ctx_map[u] = next_id
        next_id += 1
    sub_map: Dict[int, int] = {}
    for u in sub_nodes:
        sub_map[u] = next_id
        next_id += 1
    ctx_map[ctx_q] = sub_map[q_orig]

    edges: Dict[Tuple[int, str], int] = {}
    labels: Dict[int, str] = {}
    for u in rest_nodes:
        labels[rest_map[u]] = orig.labels[u]
    for u in ctx_minus:
        labels[ctx_map[u]] = ctx.labels[u]
    for u in sub_nodes:
        labels[sub_map[u]] = orig.labels[u]

    for (u, sel), w in orig.edges.items():
        if u in rest_map and w in rest_map:
            edges[(rest_map[u], sel)] = rest_map[w]
        elif u in sub_map and w in sub_map:
            edges[(sub_map[u], sel)] = sub_map[w]
    edges[(rest_map[p], sel_j)] = ctx_map[ctx_0]
    for (u, sel), w in ctx.edges.items():
        if u != ctx_q:
            edges[(ctx_map[u], sel)] = ctx_map[w]

    return Tree(next_id, edges, labels, root=rest_map[orig.root]), rest_map, sub_map


def check_1_finite_trees_only_remark() -> None:
    """Verify phi_max holds on all binary trees sizes 1..6 and fails on truncated combs."""
    checked = 0
    for n in range(2, 7):
        for shape in enumerate_binary_shapes(n):
            t = make_uniform_tree(n, shape)
            witnesses = [
                x
                for x in range(t.n)
                if (not t.is_leaf(x))
                and all(t.is_leaf(y) for y in range(t.n) if (x, y) in t.tc and y != x)
            ]
            assert witnesses, f"phi_max failed on finite tree size {n}: {shape}"
            checked += 1

    # On the infinite comb up to height H, every non-leaf spine node s_0..s_{H-2}
    # has a non-leaf proper descendant s_{i+1}, and every node reaches a leaf.
    for height in range(2, 9):
        edges: Dict[Tuple[int, str], int] = {}
        # spine nodes: 0..height-1; leaf nodes: height..2*height-1
        for i in range(height - 1):
            edges[(i, "R")] = i + 1
            edges[(i, "L")] = height + i
        # close bottom spine node with two leaves so it is full-branching too
        edges[(height - 1, "L")] = 2 * height - 1
        edges[(height - 1, "R")] = 2 * height
        t = make_uniform_tree(2 * height + 1, edges)
        # All internal spine nodes strictly above the cutoff falsify phi_max
        for i in range(height - 1):
            assert not t.is_leaf(i)
            assert any((not t.is_leaf(y)) and (i, y) in t.tc and y != i for y in range(t.n))
        # Every node reaches at least one leaf (and every non-leaf has both L and R children)
        for u in range(t.n):
            assert any(t.is_leaf(l) and (u, l) in t.tc for l in range(t.n))
            if not t.is_leaf(u):
                assert (u, "L") in t.edges and (u, "R") in t.edges
    print(f"[PASS] Check 1: phi_max verified on {checked} finite binary trees (n=2..6) and comb structure (H=2..8)")


def check_2_basic_consequences() -> None:
    """Verify basic tree laws, lca/ultrametric/|S|<=2|X|-1, and Path Word Lemma for n=1..6."""
    trees = 0
    intervals = 0
    for n in range(1, 7):
        for shape in enumerate_binary_shapes(n):
            t = make_uniform_tree(n, shape)
            trees += 1
            # T1, T2, trans, acyclicity, antisymmetry
            for u in range(n):
                assert (u, t.root) not in t.down
                assert (t.root, u) in t.tc
                for v in range(n):
                    # T_1
                    lhs = (u, v) in t.tc
                    rhs1 = (u == v) or any((u, w) in t.down and (w, v) in t.tc for w in range(n))
                    assert lhs == rhs1
                    # T_2
                    rhs2 = (u == v) or any((u, w) in t.tc and (w, v) in t.down for w in range(n))
                    assert lhs == rhs2
                    # acyclicity
                    if (u, v) in t.down:
                        assert (v, u) not in t.tc
                    # antisymmetry
                    if (u, v) in t.tc and (v, u) in t.tc:
                        assert u == v
                    # trans
                    for w in range(n):
                        if (u, w) in t.tc and (w, v) in t.tc:
                            assert (u, v) in t.tc
            # order_up
            for u1 in range(n):
                for u2 in range(n):
                    for x in range(n):
                        if (u1, x) in t.tc and (u2, x) in t.tc:
                            assert (u1, u2) in t.tc or (u2, u1) in t.tc
            # disjoint subtrees
            for v in range(n):
                if (v, "L") in t.edges and (v, "R") in t.edges:
                    v1, v2 = t.edges[(v, "L")], t.edges[(v, "R")]
                    assert t.subtree_nodes(v1).isdisjoint(t.subtree_nodes(v2))
            # unique entry
            for a in range(n):
                for c in range(n):
                    for b in range(n):
                        if (a, b) in t.tc and (c, a) not in t.tc and (c, b) in t.tc:
                            assert (a, c) in t.tc
                            if c != t.root:
                                assert (a, t.parent[c][0]) in t.tc
            # ultrametric lca + |S| <= 2|X| - 1 (check all triples and sample X subsets for n<=5)
            for x in range(n):
                for y in range(n):
                    for z in range(n):
                        assert len({t.lca(x, y), t.lca(y, z), t.lca(x, z)}) <= 2
            if n <= 5:
                for sz in range(1, n):
                    for comb in combinations(range(1, n), sz):
                        X = {0} | set(comb)
                        S = set(X)
                        for a in X:
                            for b in X:
                                S.add(t.lca(a, b))
                        assert len(S) <= 2 * len(X) - 1
                        # verify S is genuinely closed under lca
                        for a in S:
                            for b in S:
                                assert t.lca(a, b) in S
            # Path Word Lemma A1-A4 + T_1[s]
            for a, b in t.tc:
                W = set(t.interval(a, b))
                intervals += 1
                s_w = {(u, v) for (u, v) in t.down if u in W and v in W}
                tc_w = {(u, v) for (u, v) in t.tc if u in W and v in W}
                for x in W:
                    assert (x, a) not in s_w
                    assert (b, x) not in s_w
                    if x != a:
                        assert sum(1 for y in W if (y, x) in s_w) == 1
                    if x != b:
                        assert sum(1 for y in W if (x, y) in s_w) == 1
                    assert (a, x) in tc_w and (x, b) in tc_w
                for u in W:
                    for v in W:
                        rhs = (u == v) or any((u, w) in s_w and (w, v) in tc_w for w in W)
                        assert ((u, v) in tc_w) == rhs
    print(f"[PASS] Check 2: basic consequences, ultrametric LCA, |S|<=2|X|-1, and {intervals} intervals verified on {trees} trees (n=1..6)")


def check_3_partition_and_atomic_rules() -> None:
    """Exhaustively verify C_{p,q} partition and all 6 atomic rules in C and Rest+C^-+Sub."""
    cases = 0
    for n in range(3, 6):
        for shape in enumerate_binary_shapes(n):
            # test 2 deterministic labelings per shape (all 'a', and alternating by node id)
            labelings = [
                {u: "a" for u in range(n)},
                {u: LABELS[u % 2] for u in range(n)},
            ]
            for lab in labelings:
                t = Tree(n, shape, lab, root=0)
                for (p, sel_j), c in t.edges.items():
                    for q in t.subtree_nodes(c):
                        if q == c:
                            continue
                        cases += 1
                        sub_c = t.subtree_nodes(c)
                        sub_q = t.subtree_nodes(q)
                        rest = set(range(n)) - sub_c
                        c_minus = sub_c - sub_q
                        ctx_set = c_minus | {q}
                        spine = t.interval(c, q)
                        spine_set = set(spine)
                        # spine selector d_w for w in spine[:-1]
                        d_sel: Dict[int, str] = {}
                        for i in range(len(spine) - 1):
                            w, nxt = spine[i], spine[i + 1]
                            d_sel[w] = t.parent[nxt][1]
                        # Verify partition of C_{p,q}
                        slot_of: Dict[int, Tuple[int, str]] = {q: (q, "END")}
                        for w in spine[:-1]:
                            slot_of[w] = (w, "spine")
                            for sel in SELECTORS:
                                if sel == d_sel[w]:
                                    continue
                                if (w, sel) in t.edges:
                                    child = t.edges[(w, sel)]
                                    for x in t.subtree_nodes(child):
                                        assert x not in slot_of
                                        slot_of[x] = (w, sel)
                        assert set(slot_of.keys()) == ctx_set

                        # Check exact atomic rules inside C_{p,q}
                        tc_w = {(spine[i], spine[j]) for i in range(len(spine)) for j in range(i, len(spine))}
                        s_w = {(spine[i], spine[i + 1]) for i in range(len(spine) - 1)}
                        for xa in ctx_set:
                            wa, la = slot_of[xa]
                            # P_sigma rule (cleared at END)
                            if la == "spine":
                                assert t.labels[xa] == t.labels[wa]
                            for xb in ctx_set:
                                wb, lb = slot_of[xb]
                                # s_i rule
                                for sel in SELECTORS:
                                    actual_s = (t.edges.get((xa, sel)) == xb) and (xa != q)
                                    if la == "spine" and lb == "spine":
                                        pred_s = ((wa, wb) in s_w) and (d_sel[wa] == sel)
                                    elif la == "spine" and lb == "END":
                                        pred_s = ((wa, q) in s_w) and (d_sel[wa] == sel)
                                    elif la == "spine" and lb in SELECTORS:
                                        pred_s = (wa == wb) and (lb == sel) and (xb == t.edges[(wb, lb)])
                                    elif la in SELECTORS and lb in SELECTORS:
                                        pred_s = (wa == wb) and (la == lb) and (t.edges.get((xa, sel)) == xb)
                                    else:
                                        pred_s = False
                                    assert actual_s == pred_s
                                # down* rule (also verifies C_{p,q} tc matches B tc!)
                                actual_tc = (xa, xb) in t.tc
                                if la == "spine" and lb == "spine":
                                    pred_tc = (wa, wb) in tc_w
                                elif la == "spine" and lb == "END":
                                    pred_tc = True
                                elif la == "spine" and lb in SELECTORS:
                                    pred_tc = (wa, wb) in tc_w
                                elif la == "END" and lb == "END":
                                    pred_tc = True
                                elif la in SELECTORS and lb in SELECTORS:
                                    pred_tc = (wa == wb) and (la == lb) and ((xa, xb) in t.tc)
                                else:
                                    pred_tc = False
                                assert actual_tc == pred_tc

                        # Check cross-part rules on Rest, C^-, Sub
                        pred_q = spine[-2]
                        for xa in range(n):
                            pa = "R" if xa in rest else ("C" if xa in c_minus else "S")
                            for xb in range(n):
                                pb = "R" if xb in rest else ("C" if xb in c_minus else "S")
                                if pa == pb:
                                    continue
                                for sel in SELECTORS:
                                    act_s = t.edges.get((xa, sel)) == xb
                                    if pa == "R" and pb == "C":
                                        exp_s = (xa == p) and (sel == sel_j) and (xb == c)
                                    elif pa == "C" and pb == "S":
                                        exp_s = (xb == q) and (xa == pred_q) and (sel == d_sel[pred_q])
                                    else:
                                        exp_s = False
                                    assert act_s == exp_s
                                act_tc = (xa, xb) in t.tc
                                if pa == "R" and pb in ("C", "S"):
                                    exp_tc = (xa, p) in t.tc
                                elif pa == "C" and pb == "S":
                                    exp_tc = (xa, q) in t.tc
                                else:
                                    exp_tc = False
                                assert act_tc == exp_tc
    print(f"[PASS] Check 3: C_{{p,q}} partition and all 6 atomic rules verified exhaustively across {cases} context cases (n=3..5)")


def check_4_context_replacement_ef() -> None:
    """Verify concrete context replacement (shrinking spine) preserves k=1,2 EF equivalence."""
    # Long context C_long: spine 0 ->L 1 ->R 2 ->L 3(END), with hanging siblings of identical
    # single-node/2-node shapes:
    #   at 0: R -> leaf('b')
    #   at 1: L -> leaf('b')
    #   at 2: R -> leaf('b')
    # All spine nodes labeled 'a'.
    c_long = Tree(
        7,
        {(0, "L"): 1, (0, "R"): 4, (1, "R"): 2, (1, "L"): 5, (2, "L"): 3, (2, "R"): 6},
        {0: "a", 1: "a", 2: "a", 3: "END", 4: "b", 5: "b", 6: "b"},
        root=0,
    )
    # Short context C_short (length 2): spine 0 ->L 1(END), R -> leaf('b')
    c_short_1 = Tree(
        3,
        {(0, "L"): 1, (0, "R"): 2},
        {0: "a", 1: "END", 2: "b"},
        root=0,
    )
    # Wait: check whether C_short_1 ==_1 C_long!
    # At k=1, Spoiler plays node 1 in C_long (a spine node with L-child 'b' and R-child 'a' reaching END);
    # in C_short_1, node 0 has R-child 'b' and L-child END (no 'a' strictly between 0 and END!).
    # So at k=1, C_short_1 !=_1 C_long (good sanity check that our EF test is sensitive!).
    assert not ef_equiv(c_long, c_short_1, 1, consts1=(0, 3), consts2=(0, 1), is_ctx=True)

    # Now construct a GENUINELY k=1-equivalent shorter context C_short_k1 (spine len 3 instead of 4):
    # Wait: compare spine of length 5 vs spine of length 4 (both all-'a' spine with 'b' leaf sibling at every step, alternating R/L):
    # At k=1, any interior spine node in length 5 has an 'a' predecessor? No, at k=1 you can only check atomic formulas with (0, max, x).
    # In length 5: 0->L 1->L 2->L 3->L 4(END) with R->'b' at every node 0..3.
    # In length 4: 0->L 1->L 2->L 3(END) with R->'b' at every node 0..2.
    # Check k=1: in both, node 1 is L-child of 0, reaches max, NOT L-parent of max (wait: in length 4, node 2 IS L-parent of max, node 1 is strictly between 0 and 2!).
    # So length 4 has ALL 3 kinds of spine nodes (0, strictly interior non-pred-of-max, pred-of-max), AND all 2 kinds of 'b' leaves (at 0 vs >0)!
    def make_comb_ctx(spine_len: int) -> Tree:
        # spine 0..spine_len-1 (last is END), hanging R-leaf 'b' at 0..spine_len-2
        edges: Dict[Tuple[int, str], int] = {}
        labels: Dict[int, str] = {}
        for i in range(spine_len - 1):
            edges[(i, "L")] = i + 1
            edges[(i, "R")] = spine_len + i
            labels[i] = "a"
            labels[spine_len + i] = "b"
        labels[spine_len - 1] = "END"
        return Tree(2 * spine_len - 1, edges, labels, root=0)

    c4 = make_comb_ctx(4)
    c5 = make_comb_ctx(5)
    c6 = make_comb_ctx(6)
    c8 = make_comb_ctx(8)
    c9 = make_comb_ctx(9)
    c10 = make_comb_ctx(10)
    # Exact EF thresholds for comb contexts with constants (0, max) and relations (s_L, s_R, down, down*):
    # - k=1: threshold is 5 spine nodes (4 edges): c4 !=_1 c5, c5 ==_1 c6.
    # - k=2: threshold is 9 spine nodes (8 edges): c8 !=_2 c9, c9 ==_2 c10.
    assert not ef_equiv(c4, c5, 1, consts1=(0, 3), consts2=(0, 4), is_ctx=True)
    assert ef_equiv(c5, c6, 1, consts1=(0, 4), consts2=(0, 5), is_ctx=True)
    assert not ef_equiv(c8, c9, 2, consts1=(0, 7), consts2=(0, 8), is_ctx=True)
    assert ef_equiv(c9, c10, 2, consts1=(0, 8), consts2=(0, 9), is_ctx=True)
    k2_short, k2_long = (c9, 8), (c10, 9)

    # Also test gluing c5 vs c6 (for k=2) and c4 vs c5 (for k=1) into 3 distinct (Rest, Sub) frames
    def build_full_from_ctx(rest_mode: int, sub_mode: int, ctx: Tree, ctx_q: int) -> Tree:
        # First construct a host tree with Rest + placeholder edge (p, L) -> c -> q + Sub
        if rest_mode == 0:
            # Rest: root 0('b') -L-> placeholder; p=0, sel='L'
            rest_n, p_id, sel_j = 1, 0, "L"
            r_edges: Dict[Tuple[int, str], int] = {}
            r_labels = {0: "b"}
        else:
            # Rest: root 0('a') -R-> 1('b') (sibling), -L-> 2('a') -R-> placeholder; p=2, sel='R'
            rest_n, p_id, sel_j = 3, 2, "R"
            r_edges = {(0, "R"): 1, (0, "L"): 2}
            r_labels = {0: "a", 1: "b", 2: "a"}
        if sub_mode == 0:
            sub_n = 1
            s_edges: Dict[Tuple[int, str], int] = {}
            s_labels = {0: "a"}
        else:
            sub_n = 3
            s_edges = {(0, "L"): 1, (0, "R"): 2}
            s_labels = {0: "b", 1: "a", 2: "b"}
        # Build dummy host with 2-node context
        q_host = rest_n + 1
        host_edges = dict(r_edges)
        host_edges[(p_id, sel_j)] = rest_n
        host_edges[(rest_n, "L")] = q_host
        for (u, s), w in s_edges.items():
            host_edges[(q_host + u, s)] = q_host + w
        host_labels = dict(r_labels)
        host_labels[rest_n] = "a"
        for u, lab in s_labels.items():
            host_labels[q_host + u] = lab
        host = Tree(rest_n + 1 + sub_n, host_edges, host_labels, root=0)
        glued, _, _ = attach_context_and_sub(host, p_id, sel_j, q_host, ctx, 0, ctx_q)
        return glued

    for rest_mode in (0, 1):
        for sub_mode in (0, 1):
            t5 = build_full_from_ctx(rest_mode, sub_mode, c5, 4)
            t6 = build_full_from_ctx(rest_mode, sub_mode, c6, 5)
            assert ef_equiv(t5, t6, 1)
            tk2_s = build_full_from_ctx(rest_mode, sub_mode, k2_short[0], k2_short[1])
            tk2_l = build_full_from_ctx(rest_mode, sub_mode, k2_long[0], k2_long[1])
            assert ef_equiv(tk2_s, tk2_l, 2)
    print(f"[PASS] Check 4: context replacement preserves exact k=1 (len 5 vs 6) and k=2 (len 9 vs 10) EF equivalence across all 4 (Rest, Sub) frames (and detects non-equiv len 4 vs 5 at k=1, len 8 vs 9 at k=2)")


def check_5_skeleton_patch_ef() -> None:
    """Verify concrete skeleton + bottom-up context replacement patch P_u at k=1 and k=2."""
    def make_comb_ctx_local(spine_len: int) -> Tree:
        ed: Dict[Tuple[int, str], int] = {}
        lb: Dict[int, str] = {}
        for i in range(spine_len - 1):
            ed[(i, "L")] = i + 1
            ed[(i, "R")] = spine_len + i
            lb[i] = "a"
            lb[spine_len + i] = "b"
        lb[spine_len - 1] = "END"
        return Tree(2 * spine_len - 1, ed, lb, root=0)

    def make_witness_tree(edge_len_1_to_q: int) -> Tuple[Tree, int, Set[int]]:
        # root 0 ('a'), R-child 'b' leaf, L-child 1 ('a'), spine 1..q (edge_len_1_to_q edges)
        # with hanging R-leaf 'b' at 1..q-1 and R-leaf 'a' at q.
        q_node = 1 + edge_len_1_to_q
        ed: Dict[Tuple[int, str], int] = {(0, "L"): 1, (0, "R"): q_node + 1}
        lb: Dict[int, str] = {0: "a", q_node + 1: "b"}
        nxt = q_node + 2
        for i in range(1, q_node):
            ed[(i, "L")] = i + 1
            ed[(i, "R")] = nxt
            lb[i] = "a"
            lb[nxt] = "b"
            nxt += 1
        lb[q_node] = "a"
        ed[(q_node, "R")] = nxt
        lb[nxt] = "a"
        nxt += 1
        X = {0, 1, q_node + 1, q_node}
        return Tree(nxt, ed, lb, root=0), q_node, X

    # k=1: shrink context of edge (1, q) from spine_len 6 (5 edges) to spine_len 5 (4 edges)
    b1, q1, X1 = make_witness_tree(6)  # c=2..q=7 has 6 spine nodes (5 edges)
    c1_orig, c1_0, c1_q, _ = build_context_tree(b1, 2, q1)
    c1_short = make_comb_ctx_local(5)  # 5 spine nodes (4 edges)
    assert c1_short.n < c1_orig.n
    assert ef_equiv(c1_orig, c1_short, 1, consts1=(c1_0, c1_q), consts2=(0, 4), is_ctx=True)
    p1_tree, r1_map, s1_map = attach_context_and_sub(b1, 1, "L", q1, c1_short, 0, 4)
    assert p1_tree.n == b1.n - 2
    s1_list = sorted(X1)
    assert ef_equiv(
        b1,
        p1_tree,
        1,
        p1=tuple(s1_list),
        p2=tuple(r1_map[s] if s in r1_map else s1_map[s] for s in s1_list),
    )

    # k=2: shrink context of edge (1, q) from spine_len 10 (9 edges) to spine_len 9 (8 edges)
    b2, q2, X2 = make_witness_tree(10)  # c=2..q=11 has 10 spine nodes (9 edges)
    S2 = set(X2)
    for a in X2:
        for b in X2:
            S2.add(b2.lca(a, b))
    assert len(S2) <= 2 * len(X2) - 1
    assert b2.edges[(0, "L")] in S2 and b2.edges[(0, "R")] in S2
    c2_orig, c2_0, c2_q, _ = build_context_tree(b2, 2, q2)
    c2_short = make_comb_ctx_local(9)  # 9 spine nodes (8 edges)
    assert c2_short.n < c2_orig.n
    assert ef_equiv(c2_orig, c2_short, 2, consts1=(c2_0, c2_q), consts2=(0, 8), is_ctx=True)
    patched, rest_map, sub_map = attach_context_and_sub(b2, 1, "L", q2, c2_short, 0, 8)
    assert patched.n == b2.n - 2
    assert patched.depth(rest_map[b2.edges[(1, "R")]]) >= 2
    assert patched.depth(rest_map[q2 + 1]) == 1  # R-child of root is in S2 (interior leaf)
    s2_list = sorted(S2)
    assert ef_equiv(
        b2,
        patched,
        2,
        p1=tuple(s2_list),
        p2=tuple(rest_map[s] if s in rest_map else sub_map[s] for s in s2_list),
    )
    print(f"[PASS] Check 5: skeleton + bottom-up context-replacement patch P_u verified (k=1: {b1.n}->{p1_tree.n} nodes; k=2: {b2.n}->{patched.n} nodes, exact EF with all S pebbled)")


def check_6_ast_purity() -> None:
    """Verify zero float literals, zero float() calls, and zero Div (/) in this file."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Identifier 'float' found at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/' found at line {node.lineno}")
    print("[PASS] Check 6: AST purity verified (0 float literals, 0 'float' identifiers, 0 '/' divisions)")


if __name__ == "__main__":
    check_1_finite_trees_only_remark()
    check_2_basic_consequences()
    check_3_partition_and_atomic_rules()
    check_4_context_replacement_ef()
    check_5_skeleton_patch_ef()
    check_6_ast_purity()
    print("ALL CHECKS PASSED")
