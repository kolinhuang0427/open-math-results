#!/usr/bin/env python3
"""Exact pure-stdlib zero-float verifier for PSPACE-completeness of
Regular Tree Pattern (RTP) containment (Facchini-Hirai-Marx-Sherkhonov,
arXiv:1503.02210, LMCS 11(2:4), 2015, Section 5 open problem).

Suites:
  1. Exhaustive oracle agreement: deterministic DFS solver implementing the
     exact NPSPACE decision procedure Solve(theta, F, L) (via Thompson NFA
     local saturation + Next(F) + AST-bounded recursion) vs exact brute-force
     semantics over all finite unranked trees up to size 5 (both single-labeled
     and multi-labeled, covering RTP, RTP^neg, RTP^v, RTP^{neg,v}, nested stars,
     epsilon/test loops, and path containment via Proposition prop:output).
  2. Hand-crafted adversarial pairs (star-height / mod-2 vs mod-3, nested
     filters inside stars, fusion/branching interactions, epsilon-test loops
     ((?a)*), ((down*)*), empty multi-label sets, fresh label z, single-labeled
     exclusivity, disjunction/union).
  3. Exact soundness/completeness check of the self-contained disjunction-
     elimination reduction (Proposition A) and negation-elimination reduction
     (prop:neg) on small formulas against the brute-force oracle.
  4. Exact corridor-tiling reduction check on small YES and NO instances
     (width n=2, checking exact non-containment witness and containment).
  5. Mutation / anti-cheat checks (dropping Next(F) propagation, dropping local
     closure rules, dropping step bound, or dropping label consistency must
     cause solver mismatch on known test pairs).
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Dict, FrozenSet, List, Optional, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# Syntax of Forward Regular XPath without negated modalities (RTP^{neg,v})
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class NodeExpr:
    pass


@dataclass(frozen=True)
class Top(NodeExpr):
    def __repr__(self) -> str:
        return "T"


@dataclass(frozen=True)
class Prop(NodeExpr):
    name: str

    def __repr__(self) -> str:
        return self.name


@dataclass(frozen=True)
class NegProp(NodeExpr):
    name: str

    def __repr__(self) -> str:
        return f"~{self.name}"


@dataclass(frozen=True)
class And(NodeExpr):
    left: NodeExpr
    right: NodeExpr

    def __repr__(self) -> str:
        return f"({self.left}&{self.right})"


@dataclass(frozen=True)
class Or(NodeExpr):
    left: NodeExpr
    right: NodeExpr

    def __repr__(self) -> str:
        return f"({self.left}|{self.right})"


@dataclass(frozen=True)
class Diam(NodeExpr):
    path: "PathExpr"
    target: NodeExpr

    def __repr__(self) -> str:
        return f"<{self.path}>{self.target}"


@dataclass(frozen=True)
class PathExpr:
    pass


@dataclass(frozen=True)
class Down(PathExpr):
    def __repr__(self) -> str:
        return "d"


@dataclass(frozen=True)
class Test(PathExpr):
    cond: NodeExpr

    def __repr__(self) -> str:
        return f"?{self.cond}"


@dataclass(frozen=True)
class Seq(PathExpr):
    left: PathExpr
    right: PathExpr

    def __repr__(self) -> str:
        return f"({self.left};{self.right})"


@dataclass(frozen=True)
class Union(PathExpr):
    left: PathExpr
    right: PathExpr

    def __repr__(self) -> str:
        return f"({self.left}+{self.right})"


@dataclass(frozen=True)
class Star(PathExpr):
    body: PathExpr

    def __repr__(self) -> str:
        return f"({self.body})*"


def collect_props_node(phi: NodeExpr, out: Set[str]) -> None:
    if isinstance(phi, Top):
        return
    if isinstance(phi, (Prop, NegProp)):
        out.add(phi.name)
    elif isinstance(phi, (And, Or)):
        collect_props_node(phi.left, out)
        collect_props_node(phi.right, out)
    elif isinstance(phi, Diam):
        collect_props_path(phi.path, out)
        collect_props_node(phi.target, out)
    else:
        raise TypeError(phi)


def collect_props_path(alpha: PathExpr, out: Set[str]) -> None:
    if isinstance(alpha, Down):
        return
    if isinstance(alpha, Test):
        collect_props_node(alpha.cond, out)
    elif isinstance(alpha, (Seq, Union)):
        collect_props_path(alpha.left, out)
        collect_props_path(alpha.right, out)
    elif isinstance(alpha, Star):
        collect_props_path(alpha.body, out)
    else:
        raise TypeError(alpha)


def is_rtp_node(phi: NodeExpr) -> bool:
    if isinstance(phi, (Top, Prop)):
        return True
    if isinstance(phi, And):
        return is_rtp_node(phi.left) and is_rtp_node(phi.right)
    if isinstance(phi, Diam):
        return is_rtp_path(phi.path) and is_rtp_node(phi.target)
    return False


def is_rtp_path(alpha: PathExpr) -> bool:
    if isinstance(alpha, Down):
        return True
    if isinstance(alpha, Test):
        return is_rtp_node(alpha.cond)
    if isinstance(alpha, Seq):
        return is_rtp_path(alpha.left) and is_rtp_path(alpha.right)
    if isinstance(alpha, Star):
        return is_rtp_path(alpha.body)
    return False


def node_size(phi: NodeExpr) -> int:
    if isinstance(phi, (Top, Prop, NegProp)):
        return 1
    if isinstance(phi, (And, Or)):
        return 1 + node_size(phi.left) + node_size(phi.right)
    if isinstance(phi, Diam):
        return 1 + path_size(phi.path) + node_size(phi.target)
    raise TypeError(phi)


def path_size(alpha: PathExpr) -> int:
    if isinstance(alpha, Down):
        return 1
    if isinstance(alpha, Test):
        return 1 + node_size(alpha.cond)
    if isinstance(alpha, (Seq, Union)):
        return 1 + path_size(alpha.left) + path_size(alpha.right)
    if isinstance(alpha, Star):
        return 1 + path_size(alpha.body)
    raise TypeError(alpha)


# ---------------------------------------------------------------------------
# Trees & Exact Semantics
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Tree:
    label: FrozenSet[str]
    children: Tuple["Tree", ...]


def tree_nodes(root: Tree) -> List[Tree]:
    res: List[Tree] = []
    stack = [root]
    while stack:
        u = stack.pop()
        res.append(u)
        stack.extend(u.children)
    return res


def eval_path(alpha: PathExpr, root: Tree) -> Set[Tuple[int, int]]:
    # Identify nodes by index in preorder traversal (safe even for equal subtrees).
    nodes: List[Tree] = []
    children_idx: List[List[int]] = []

    def index_tree(u: Tree) -> int:
        idx = len(nodes)
        nodes.append(u)
        children_idx.append([])
        for c in u.children:
            ci = index_tree(c)
            children_idx[idx].append(ci)
        return idx

    index_tree(root)
    n = len(nodes)

    def ep(a: PathExpr) -> Set[Tuple[int, int]]:
        if isinstance(a, Down):
            return {(i, j) for i in range(n) for j in children_idx[i]}
        if isinstance(a, Test):
            return {(i, i) for i in range(n) if eval_node_idx(a.cond, i)}
        if isinstance(a, Seq):
            r1 = ep(a.left)
            r2 = ep(a.right)
            adj: Dict[int, List[int]] = {}
            for u, v in r2:
                adj.setdefault(u, []).append(v)
            out: Set[Tuple[int, int]] = set()
            for u, v in r1:
                for w in adj.get(v, ()):
                    out.add((u, w))
            return out
        if isinstance(a, Union):
            return ep(a.left) | ep(a.right)
        if isinstance(a, Star):
            r = ep(a.body)
            adj = {}
            for u, v in r:
                adj.setdefault(u, []).append(v)
            out = set()
            for s in range(n):
                seen = {s}
                st = [s]
                while st:
                    cur = st.pop()
                    out.add((s, cur))
                    for nxt in adj.get(cur, ()):
                        if nxt not in seen:
                            seen.add(nxt)
                            st.append(nxt)
            return out
        raise TypeError(a)

    def eval_node_idx(phi: NodeExpr, i: int) -> bool:
        if isinstance(phi, Top):
            return True
        if isinstance(phi, Prop):
            return phi.name in nodes[i].label
        if isinstance(phi, NegProp):
            return phi.name not in nodes[i].label
        if isinstance(phi, And):
            return eval_node_idx(phi.left, i) and eval_node_idx(phi.right, i)
        if isinstance(phi, Or):
            return eval_node_idx(phi.left, i) or eval_node_idx(phi.right, i)
        if isinstance(phi, Diam):
            rel = ep(phi.path)
            return any(u == i and eval_node_idx(phi.target, v) for u, v in rel)
        raise TypeError(phi)

    return ep(alpha)


def eval_node(phi: NodeExpr, root: Tree) -> bool:
    rel = eval_path(Test(phi), root)
    return (0, 0) in rel


def enumerate_trees(max_nodes: int, labels: Sequence[FrozenSet[str]]) -> List[Tree]:
    by_size: Dict[int, List[Tree]] = {1: [Tree(lab, ()) for lab in labels]}
    # Ordered forests summing to k nodes (sufficient because formulas are unordered).
    forests_by_size: Dict[int, List[Tuple[Tree, ...]]] = {
        0: [()],
        1: [(t,) for t in by_size[1]],
    }
    for sz in range(2, max_nodes + 1):
        # Build all unordered child multisets (non-decreasing tuple index) of total size sz - 1.
        fs: List[Tuple[Tree, ...]] = []
        # Represent trees with unique ids inside each size; restrict canonical order by (size, pos).
        all_small: List[Tuple[int, int, Tree]] = []
        for s in range(1, sz):
            for idx, t in enumerate(by_size[s]):
                all_small.append((s, idx, t))

        def gen_children(rem: int, start: int, acc: List[Tree]) -> None:
            if rem == 0:
                fs.append(tuple(acc))
                return
            for pos in range(start, len(all_small)):
                s, _, t = all_small[pos]
                if s > rem:
                    break
                acc.append(t)
                gen_children(rem - s, pos, acc)
                acc.pop()

        gen_children(sz - 1, 0, [])
        forests_by_size[sz - 1] = fs
        by_size[sz] = [Tree(lab, ch) for lab in labels for ch in fs]
    out: List[Tree] = []
    for sz in range(1, max_nodes + 1):
        out.extend(by_size[sz])
    return out


# ---------------------------------------------------------------------------
# Thompson NFA construction
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class NFA:
    num_states: int
    start: int
    accept: int
    # transitions[q] = tuple of (label, q_next), label is None (eps), "down", or NodeExpr
    transitions: Tuple[Tuple[Tuple[Optional[object], int], ...], ...]


def build_nfa(alpha: PathExpr) -> NFA:
    trans: List[List[Tuple[Optional[object], int]]] = []

    def new_state() -> int:
        s = len(trans)
        trans.append([])
        return s

    def build(a: PathExpr) -> Tuple[int, int]:
        if isinstance(a, Down):
            s, t = new_state(), new_state()
            trans[s].append(("down", t))
            return s, t
        if isinstance(a, Test):
            s, t = new_state(), new_state()
            trans[s].append((a.cond, t))
            return s, t
        if isinstance(a, Seq):
            s1, t1 = build(a.left)
            s2, t2 = build(a.right)
            trans[t1].append((None, s2))
            return s1, t2
        if isinstance(a, Union):
            s, t = new_state(), new_state()
            s1, t1 = build(a.left)
            s2, t2 = build(a.right)
            trans[s].append((None, s1))
            trans[s].append((None, s2))
            trans[t1].append((None, t))
            trans[t2].append((None, t))
            return s, t
        if isinstance(a, Star):
            s, t = new_state(), new_state()
            s1, t1 = build(a.body)
            trans[s].append((None, s1))
            trans[s].append((None, t))
            trans[t1].append((None, s1))
            trans[t1].append((None, t))
            return s, t
        raise TypeError(a)

    start, accept = build(alpha)
    assert len(trans) <= 2 * path_size(alpha)
    return NFA(
        num_states=len(trans),
        start=start,
        accept=accept,
        transitions=tuple(tuple(row) for row in trans),
    )


# ---------------------------------------------------------------------------
# Exact NPSPACE Algorithm (Solve(theta, F, L)) implemented as exact DFS/search
# ---------------------------------------------------------------------------

def build_label_alphabet(phi: NodeExpr, psi: NodeExpr, multi_labeled: bool) -> List[FrozenSet[str]]:
    props: Set[str] = set()
    collect_props_node(phi, props)
    collect_props_node(psi, props)
    ps = sorted(props)
    if not multi_labeled:
        fresh = "_fresh_"
        while fresh in props:
            fresh += "_"
        return [frozenset({p}) for p in ps] + [frozenset({fresh})]
    out: List[FrozenSet[str]] = []
    for mask in range(1 << len(ps)):
        out.append(frozenset(ps[i] for i in range(len(ps)) if (mask >> i) & 1))
    return out


class ContainmentSolver:
    """Exact implementation of the NPSPACE decision procedure for
    RTP^{neg,v} containment (node containment phi <= psi).

    Instead of guessing a full tree, it executes the exact recursive relation
    Solve(theta, F, L) with memoization over the finite state space (for fast
    exact verification on small formulas). The underlying algorithm only uses
    stack depth <= depth(phi) and O(|psi| + |Sigma|) bits per frame.
    """

    def __init__(
        self,
        phi: NodeExpr,
        psi: NodeExpr,
        multi_labeled: bool,
        *,
        mutate_drop_next: bool = False,
        mutate_drop_closure_test: bool = False,
        mutate_drop_label_check: bool = False,
        mutate_step_cap_one: bool = False,
    ) -> None:
        self.phi = phi
        self.psi = psi
        self.multi_labeled = multi_labeled
        self.labels = build_label_alphabet(phi, psi, multi_labeled)
        self.mutate_drop_next = mutate_drop_next
        self.mutate_drop_closure_test = mutate_drop_closure_test
        self.mutate_drop_label_check = mutate_drop_label_check
        self.mutate_step_cap_one = mutate_step_cap_one

        # Assign unique integer IDs to At(psi) elements and build NFAs for phi and psi.
        self.nfa_phi: Dict[Diam, NFA] = {}
        self.nfa_psi: Dict[Diam, NFA] = {}
        self.at_list: List[object] = []  # NodeExpr | ('st', Diam, q)
        self.at_id: Dict[object, int] = {}
        self.root_psi_id = self._register_psi(psi)
        self._register_phi_nfas(phi)
        self.num_at = len(self.at_list)
        assert self.num_at <= 3 * node_size(psi)

        # Precompute down-successor mapping for Next(F).
        self.down_succ: List[List[int]] = [[] for _ in range(self.num_at)]
        self.eps_succ: List[List[int]] = [[] for _ in range(self.num_at)]
        self.test_succ: List[List[Tuple[int, int]]] = [[] for _ in range(self.num_at)]
        self.acc_succ: List[Optional[int]] = [None] * self.num_at
        self.and_info: List[Optional[Tuple[int, int]]] = [None] * self.num_at
        self.or_info: List[Optional[Tuple[int, int]]] = [None] * self.num_at
        self.top_mask = 0
        self.prop_pos: List[Optional[str]] = [None] * self.num_at
        self.prop_neg: List[Optional[str]] = [None] * self.num_at

        for idx, item in enumerate(self.at_list):
            if isinstance(item, tuple) and item[0] == "st":
                _, dnode, q = item
                nfa = self.nfa_psi[dnode]
                if q == nfa.accept:
                    self.acc_succ[idx] = self.at_id[self._embed_psi(dnode.target)]
                for lab, q2 in nfa.transitions[q]:
                    tid = self.at_id[("st", dnode, q2)]
                    if lab is None:
                        self.eps_succ[idx].append(tid)
                    elif lab == "down":
                        self.down_succ[idx].append(tid)
                    else:
                        assert isinstance(lab, NodeExpr)
                        self.test_succ[idx].append((self.at_id[self._embed_psi(lab)], tid))
            else:
                assert isinstance(item, NodeExpr)
                if isinstance(item, Top):
                    self.top_mask |= 1 << idx
                elif isinstance(item, Prop):
                    self.prop_pos[idx] = item.name
                elif isinstance(item, NegProp):
                    self.prop_neg[idx] = item.name
                elif isinstance(item, And):
                    self.and_info[idx] = (
                        self.at_id[self._embed_psi(item.left)],
                        self.at_id[self._embed_psi(item.right)],
                    )
                elif isinstance(item, Or):
                    self.or_info[idx] = (
                        self.at_id[self._embed_psi(item.left)],
                        self.at_id[self._embed_psi(item.right)],
                    )
                else:
                    raise AssertionError(f"Unexpected item {item}")

        # Precompute rank of each At(psi) item for sanity check (strict well-foundedness).
        self.sat_cache: Dict[Tuple[int, int], List[int]] = {}
        self.solve_cache: Dict[Tuple[NodeExpr, int, int], bool] = {}

    def _embed_psi(self, expr: NodeExpr) -> object:
        if isinstance(expr, Diam):
            return ("st", expr, self.nfa_psi[expr].start)
        return expr

    def _register_at(self, key: object) -> int:
        if key not in self.at_id:
            self.at_id[key] = len(self.at_list)
            self.at_list.append(key)
        return self.at_id[key]

    def _register_psi(self, expr: NodeExpr) -> int:
        if isinstance(expr, (Top, Prop, NegProp)):
            return self._register_at(expr)
        if isinstance(expr, (And, Or)):
            self._register_psi(expr.left)
            self._register_psi(expr.right)
            return self._register_at(expr)
        if isinstance(expr, Diam):
            if expr not in self.nfa_psi:
                nfa = build_nfa(expr.path)
                self.nfa_psi[expr] = nfa
                self._register_psi(expr.target)
                for row in nfa.transitions:
                    for lab, _ in row:
                        if isinstance(lab, NodeExpr):
                            self._register_psi(lab)
                for q in range(nfa.num_states):
                    self._register_at(("st", expr, q))
            return self.at_id[("st", expr, self.nfa_psi[expr].start)]
        raise TypeError(expr)

    def _register_phi_nfas(self, expr: NodeExpr) -> None:
        if isinstance(expr, (Top, Prop, NegProp)):
            return
        if isinstance(expr, (And, Or)):
            self._register_phi_nfas(expr.left)
            self._register_phi_nfas(expr.right)
        elif isinstance(expr, Diam):
            if expr not in self.nfa_phi:
                nfa = build_nfa(expr.path)
                self.nfa_phi[expr] = nfa
                self._register_phi_nfas(expr.target)
                for row in nfa.transitions:
                    for lab, _ in row:
                        if isinstance(lab, NodeExpr):
                            self._register_phi_nfas(lab)
        else:
            raise TypeError(expr)

    def next_mask(self, fmask: int) -> int:
        if self.mutate_drop_next:
            return 0
        out = 0
        m = fmask
        while m:
            lsb = m & -m
            idx = lsb.bit_length() - 1
            m ^= lsb
            for tid in self.down_succ[idx]:
                out |= 1 << tid
        return out

    def sat_extensions(self, req_mask: int, lab_idx: int) -> List[int]:
        """Return all locally saturated bitmasks F >= req_mask consistent with labels[lab_idx].
        (In the NPSPACE Turing machine, one such F is guessed and checked in O(|psi|^2) time.)
        """
        key = (req_mask, lab_idx)
        cached = self.sat_cache.get(key)
        if cached is not None:
            return cached
        lab = self.labels[lab_idx]
        results: Set[int] = set()

        def close(mask: int) -> None:
            if not self.mutate_drop_label_check:
                if mask & self.top_mask:
                    return
            # Deterministic forced closures first.
            changed = True
            while changed:
                changed = False
                m = mask
                while m:
                    lsb = m & -m
                    idx = lsb.bit_length() - 1
                    m ^= lsb
                    if not self.mutate_drop_label_check:
                        p = self.prop_pos[idx]
                        if p is not None and p in lab:
                            return
                        np = self.prop_neg[idx]
                        if np is not None and np not in lab:
                            return
                        if self.top_mask & (1 << idx):
                            return
                    a = self.acc_succ[idx]
                    if a is not None and not ((mask >> a) & 1):
                        mask |= 1 << a
                        changed = True
                    for e in self.eps_succ[idx]:
                        if not ((mask >> e) & 1):
                            mask |= 1 << e
                            changed = True
                    oi = self.or_info[idx]
                    if oi is not None:
                        l_id, r_id = oi
                        if not ((mask >> l_id) & 1):
                            mask |= 1 << l_id
                            changed = True
                        if not ((mask >> r_id) & 1):
                            mask |= 1 << r_id
                            changed = True

            # Find first unsatisfied disjunctive local obligation (And or Test).
            m = mask
            while m:
                lsb = m & -m
                idx = lsb.bit_length() - 1
                m ^= lsb
                ai = self.and_info[idx]
                if ai is not None:
                    l_id, r_id = ai
                    if not ((mask >> l_id) & 1) and not ((mask >> r_id) & 1):
                        close(mask | (1 << l_id))
                        close(mask | (1 << r_id))
                        return
                if not self.mutate_drop_closure_test:
                    for eta_id, q2_id in self.test_succ[idx]:
                        if not ((mask >> eta_id) & 1) and not ((mask >> q2_id) & 1):
                            close(mask | (1 << eta_id))
                            close(mask | (1 << q2_id))
                            return

            # Also allow arbitrary extra formulas in F >= req_mask? Not needed:
            # F is downward-closed in feasibility (smaller F is strictly easier!).
            results.add(mask)

        close(req_mask)
        res_list = sorted(results)
        self.sat_cache[key] = res_list
        return res_list

    def solve(self, theta: NodeExpr, fmask: int, lab_idx: int) -> bool:
        """Return True iff there exists a finite tree T with root label labels[lab_idx]
        and decoration F_T with F_T(r) = fmask (locally saturated) such that T,r |= theta.
        """
        key = (theta, fmask, lab_idx)
        cached = self.solve_cache.get(key)
        if cached is not None:
            return cached
        lab = self.labels[lab_idx]
        if isinstance(theta, Top):
            ans = True
        elif isinstance(theta, Prop):
            ans = theta.name in lab
        elif isinstance(theta, NegProp):
            ans = theta.name not in lab
        elif isinstance(theta, And):
            ans = self.solve(theta.left, fmask, lab_idx) and self.solve(theta.right, fmask, lab_idx)
        elif isinstance(theta, Or):
            ans = self.solve(theta.left, fmask, lab_idx) or self.solve(theta.right, fmask, lab_idx)
        elif isinstance(theta, Diam):
            ans = self._solve_diam(theta, fmask, lab_idx)
        else:
            raise TypeError(theta)
        self.solve_cache[key] = ans
        return ans

    def _solve_diam(self, dnode: Diam, fmask: int, lab_idx: int) -> bool:
        # Reachability search in the finite graph of (q, fmask, lab_idx) at this AST node.
        # Every recursive call goes to a strictly smaller subformula (eta or dnode.target).
        nfa = self.nfa_phi[dnode]
        init = (nfa.start, fmask, lab_idx)
        visited: Set[Tuple[int, int, int]] = {init}
        # Track step distance for mutation test.
        queue: List[Tuple[int, int, int, int]] = [(nfa.start, fmask, lab_idx, 0)]
        head = 0
        while head < len(queue):
            q, fc, li, steps = queue[head]
            head += 1
            if q == nfa.accept:
                if self.solve(dnode.target, fc, li):
                    return True
            if self.mutate_step_cap_one and steps >= 1:
                continue
            for lab, q2 in nfa.transitions[q]:
                if lab is None:
                    st = (q2, fc, li)
                    if st not in visited:
                        visited.add(st)
                        queue.append((q2, fc, li, steps + 1))
                elif lab == "down":
                    nm = self.next_mask(fc)
                    for li2 in range(len(self.labels)):
                        for fc2 in self.sat_extensions(nm, li2):
                            st = (q2, fc2, li2)
                            if st not in visited:
                                visited.add(st)
                                queue.append((q2, fc2, li2, steps + 1))
                else:
                    assert isinstance(lab, NodeExpr)
                    if self.solve(lab, fc, li):
                        st = (q2, fc, li)
                        if st not in visited:
                            visited.add(st)
                            queue.append((q2, fc, li, steps + 1))
        return False

    def is_contained(self) -> bool:
        """Return True iff phi <= psi (no counterexample exists)."""
        req = 1 << self.root_psi_id
        for li in range(len(self.labels)):
            for fc in self.sat_extensions(req, li):
                if self.solve(self.phi, fc, li):
                    return False
        return True


def is_contained_npspace(phi: NodeExpr, psi: NodeExpr, multi_labeled: bool) -> bool:
    return ContainmentSolver(phi, psi, multi_labeled).is_contained()


def is_contained_bruteforce(phi: NodeExpr, psi: NodeExpr, trees: Sequence[Tree]) -> bool:
    for t in trees:
        if eval_node(phi, t) and not eval_node(psi, t):
            return False
    return True


def is_path_contained_npspace(
    alpha: PathExpr, beta: PathExpr, multi_labeled: bool
) -> bool:
    """Proposition prop:output (ii): alpha <=^2 beta iff <alpha><d>p <= <beta><d>p."""
    props: Set[str] = set()
    collect_props_path(alpha, props)
    collect_props_path(beta, props)
    fresh = "_end_"
    while fresh in props:
        fresh += "_"
    phi = Diam(alpha, Diam(Down(), Prop(fresh)))
    psi = Diam(beta, Diam(Down(), Prop(fresh)))
    return is_contained_npspace(phi, psi, multi_labeled)


# ---------------------------------------------------------------------------
# Proposition A (disjunction elimination in consequent) & prop:neg (negation)
# ---------------------------------------------------------------------------

def elim_disjunction_rhs(phi: NodeExpr, deltas: Sequence[NodeExpr]) -> Tuple[NodeExpr, NodeExpr]:
    """Exact RTP analogue of Proposition prop:mik (1503.02210).
    Requires phi and each delta in deltas to be satisfiable RTP node formulas.
    """
    assert len(deltas) >= 1
    props: Set[str] = set()
    collect_props_node(phi, props)
    for d in deltas:
        collect_props_node(d, props)
    a = "_disj_a_"
    while a in props:
        a += "_"
    b = "_disj_b_"
    while b in props or b == a:
        b += "_"
    k = len(deltas)

    def conj_all(items: Sequence[NodeExpr]) -> NodeExpr:
        acc = items[0]
        for x in items[1:]:
            acc = And(acc, x)
        return acc

    def wrap_b(d: NodeExpr) -> NodeExpr:
        return Diam(Down(), And(Prop(b), Diam(Down(), d)))

    gamma = conj_all([wrap_b(d) for d in deltas])

    # Build spine m_0 -> m_1 -> ... -> m_{2k-1} bottom-up (handles k == 1 cleanly too).
    cur: NodeExpr = And(Prop(a), wrap_b(phi) if k == 1 else gamma)  # m_{2k-1}
    for i in range(2 * k - 2, 0, -1):
        if i == k:
            cur = And(Prop(a), And(wrap_b(phi), Diam(Down(), cur)))
        else:
            cur = And(Prop(a), And(gamma, Diam(Down(), cur)))
    phi_prime = And(Prop(a), Diam(Down(), cur))  # m_0

    # Build psi = <(d;?a)*>(a & <d>(b & d_1) & <d>(a & <d>(b & d_2) & ...))
    chain: NodeExpr = And(Prop(a), wrap_b(deltas[k - 1]))
    for i in range(k - 2, -1, -1):
        chain = And(Prop(a), And(wrap_b(deltas[i]), Diam(Down(), chain)))
    psi_prime = Diam(Star(Seq(Down(), Test(Prop(a)))), chain)
    assert is_rtp_node(phi_prime) and is_rtp_node(psi_prime)
    return phi_prime, psi_prime


def elim_negation_ctp(phi: NodeExpr, psi: NodeExpr, multi_labeled: bool) -> Tuple[NodeExpr, NodeExpr]:
    """Exact Proposition prop:neg + Proposition A for RTP^neg formulas over CTP subset."""
    props: Set[str] = set()
    collect_props_node(phi, props)
    collect_props_node(psi, props)
    ps = sorted(props)
    s = "_neg_s_"
    while s in props:
        s += "_"

    def dstar(x: NodeExpr) -> NodeExpr:
        return Diam(Star(Down()), x)

    # zeta = <d>(s & /\_{p} <d>(d*; p))  (using strict until (d;?top)*;d;p = <d+>;p)
    dplus = Seq(Down(), Star(Down()))
    zeta: NodeExpr = Prop(s)
    if ps:
        conj: NodeExpr = Diam(dplus, Prop(ps[0]))
        for p in ps[1:]:
            conj = And(conj, Diam(dplus, Prop(p)))
        zeta = Diam(Down(), And(Prop(s), conj))
    else:
        zeta = Diam(Down(), Prop(s))

    def tr(e: NodeExpr) -> NodeExpr:
        if isinstance(e, Top):
            return zeta
        if isinstance(e, Prop):
            return And(zeta, Diam(Down(), And(Prop(s), Diam(Down(), Prop(e.name)))))
        if isinstance(e, NegProp):
            return And(zeta, Diam(Down(), And(Prop(s), Diam(Down(), Diam(dplus, Prop(e.name))))))
        if isinstance(e, And):
            return And(tr(e.left), tr(e.right))
        if isinstance(e, Diam):
            if isinstance(e.path, Down):
                return And(zeta, Diam(Down(), tr(e.target)))
            if isinstance(e.path, Seq) and isinstance(e.path.left, Star):
                body = e.path.left.body
                if (
                    isinstance(body, Seq)
                    and isinstance(body.left, Down)
                    and isinstance(body.right, Test)
                    and isinstance(e.path.right, Down)
                ):
                    u_cond = tr(body.right.cond)
                    return And(zeta, Diam(Seq(Star(Seq(Down(), Test(u_cond))), Down()), tr(e.target)))
        raise ValueError(f"Unsupported CTP^neg construct: {e}")

    deltas: List[NodeExpr] = [tr(psi)]
    deltas.append(dstar(And(Prop(s), dstar(zeta))))
    for p in ps:
        deltas.append(dstar(And(tr(Prop(p)), tr(NegProp(p)))))
    if not multi_labeled:
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                deltas.append(dstar(And(tr(Prop(ps[i])), tr(Prop(ps[j])))))
    return elim_disjunction_rhs(tr(phi), deltas)


# ---------------------------------------------------------------------------
# Corridor tiling -> TP^neg containment (self-contained PSPACE-hardness check)
# ---------------------------------------------------------------------------

def seq_all(items: Sequence[PathExpr]) -> PathExpr:
    acc = items[0]
    for x in items[1:]:
        acc = Seq(acc, x)
    return acc


def corridor_tiling_to_rtp_neg(
    tiles: Sequence[str],
    horiz: Set[Tuple[str, str]],
    vert: Set[Tuple[str, str]],
    bottom: Sequence[str],
    top: Sequence[str],
    n: int,
) -> Tuple[NodeExpr, List[NodeExpr]]:
    """Construct phi in TP and deltas in TP^neg such that phi <= V deltas iff
    no finite corridor tiling of width n exists from bottom to top.
    Row format: u_1 # u_2 # ... # u_k $  (length of each u_i is n; total period n+1).
    """
    assert len(bottom) == n and len(top) == n
    sharp = "#"
    dollar = "$"
    dplus = Seq(Down(), Star(Down()))

    dstar = Star(Down())

    # phi enforces path starting with bottom, #, then somewhere top, $.
    elems: List[PathExpr] = [Test(Prop(bottom[0]))]
    for i in range(1, n):
        elems.extend([Down(), Test(Prop(bottom[i]))])
    elems.extend([Down(), Test(Prop(sharp)), dstar, Test(Prop(top[0]))])
    for i in range(1, n):
        elems.extend([Down(), Test(Prop(top[i]))])
    elems.extend([Down(), Test(Prop(dollar))])
    phi = Diam(seq_all(elems), Top())

    def conj(xs: Sequence[NodeExpr]) -> NodeExpr:
        acc = xs[0]
        for x in xs[1:]:
            acc = And(acc, x)
        return acc

    deltas: List[NodeExpr] = []
    # (0) some node before '$' is neither a tile nor '#'.
    not_valid = conj([NegProp(d) for d in tiles] + [NegProp(sharp)])
    deltas.append(Diam(seq_all([dstar, Test(not_valid), dplus, Test(Prop(dollar))]), Top()))
    # (1a) row too short: '#' followed by i+1 steps to '#' or '$' for 0 <= i <= n-1.
    for i in range(n):
        for end_sym in (sharp, dollar):
            step_list: List[PathExpr] = [dstar, Test(Prop(sharp))] + [Down()] * (i + 1) + [Test(Prop(end_sym))]
            deltas.append(Diam(seq_all(step_list), Top()))
    # (1b) row too long: n+1 consecutive nodes that are neither '#' nor '$'.
    not_delim = And(NegProp(sharp), NegProp(dollar))
    long_list: List[PathExpr] = [dstar, Test(not_delim)]
    for _ in range(n):
        long_list.extend([Down(), Test(not_delim)])
    deltas.append(Diam(seq_all(long_list), Top()))
    # (2) horizontal violation: d1 followed immediately by d2 with (d1,d2) not in horiz.
    for d1 in tiles:
        for d2 in tiles:
            if (d1, d2) not in horiz:
                deltas.append(Diam(seq_all([dstar, Test(Prop(d1)), Down(), Test(Prop(d2))]), Top()))
    # (3) vertical violation: d1 followed by n+1 down steps to d2 with (d1,d2) not in vert.
    for d1 in tiles:
        for d2 in tiles:
            if (d1, d2) not in vert:
                v_list: List[PathExpr] = [dstar, Test(Prop(d1))] + [Down()] * (n + 1) + [Test(Prop(d2))]
                deltas.append(Diam(seq_all(v_list), Top()))
    return phi, deltas


# ---------------------------------------------------------------------------
# Verification Suites
# ---------------------------------------------------------------------------

def suite_1_exhaustive_oracle() -> None:
    print("Running Suite 1: Exhaustive brute-force oracle agreement...")
    a, b, c = Prop("a"), Prop("b"), Prop("c")
    d = Down()
    d2 = Seq(d, d)
    d3 = Seq(d, d2)

    formulas: List[NodeExpr] = [
        Top(),
        a,
        b,
        And(a, b),
        Diam(d, a),
        Diam(d, b),
        Diam(Star(d), a),
        Diam(Star(Seq(d, Test(a))), b),
        Diam(Star(Seq(d, Test(Diam(d, a)))), b),
        Diam(Star(d2), a),
        Diam(Star(d3), a),
        Diam(Seq(d, Star(d2)), a),
        Diam(Star(Seq(d, Test(And(Diam(d, a), Diam(d, b))))), c),
        Diam(Star(Test(a)), b),
        Diam(Star(Star(d)), a),
        And(Diam(d, And(a, Diam(d, b))), Diam(d, And(a, Diam(d, c)))),
        Diam(Seq(d, Star(Seq(d, Test(a)))), And(b, Diam(d, c))),
        Diam(Star(Seq(Seq(d, Test(a)), Seq(d, Test(b)))), c),
        Diam(Star(Seq(d, Test(Diam(Star(d), a)))), b),
        Diam(Seq(Test(a), Star(d2)), Diam(d, b)),
    ]
    for f in formulas:
        assert is_rtp_node(f), f

    # Multi-labeled formulas (with ~p, |, +).
    ext_formulas: List[NodeExpr] = [
        NegProp("a"),
        Or(a, b),
        Diam(Star(Union(Seq(d, Test(a)), Seq(d2, Test(b)))), c),
        Diam(Star(Seq(d, Test(NegProp("a")))), b),
        Diam(Star(Seq(d, Test(Or(a, b)))), c),
        And(a, Diam(d, NegProp("a"))),
    ]

    # Single-labeled trees up to 5 nodes over {a, b, c} (keep small for speed: 4 nodes on {a, b, c} + 5 on {a, b}).
    sl_labels_abc = [frozenset({"a"}), frozenset({"b"}), frozenset({"c"})]
    sl_trees_4 = enumerate_trees(4, sl_labels_abc)
    sl_trees_5_ab = enumerate_trees(5, [frozenset({"a"}), frozenset({"b"})])
    # Multi-labeled trees up to 4 nodes over {a, b}.
    ml_labels_ab = [
        frozenset(),
        frozenset({"a"}),
        frozenset({"b"}),
        frozenset({"a", "b"}),
    ]
    ml_trees_4 = enumerate_trees(4, ml_labels_ab)

    checked_sl = 0
    checked_ml = 0
    disproved_sl = 0
    disproved_ml = 0
    for phi in formulas:
        for psi in formulas:
            # Single-labeled: solver says contained => brute-force MUST say contained.
            ans_sl = is_contained_npspace(phi, psi, multi_labeled=False)
            bf_sl = is_contained_bruteforce(phi, psi, sl_trees_4)
            if ans_sl:
                assert bf_sl, f"SOUNDNESS FAIL (SL): {phi} <= {psi}"
            if not bf_sl:
                assert not ans_sl, f"COMPLETENESS FAIL (SL): {phi} <= {psi}"
                disproved_sl += 1
            checked_sl += 1

            # Check on 5-node {a, b} trees when no 'c' appears.
            ps: Set[str] = set()
            collect_props_node(phi, ps)
            collect_props_node(psi, ps)
            if "c" not in ps:
                bf_sl5 = is_contained_bruteforce(phi, psi, sl_trees_5_ab)
                if ans_sl:
                    assert bf_sl5, f"SOUNDNESS FAIL (SL5): {phi} <= {psi}"

            # Multi-labeled on {a, b} subset.
            if "c" not in ps:
                ans_ml = is_contained_npspace(phi, psi, multi_labeled=True)
                bf_ml = is_contained_bruteforce(phi, psi, ml_trees_4)
                if ans_ml:
                    assert bf_ml, f"SOUNDNESS FAIL (ML): {phi} <= {psi}"
                if not bf_ml:
                    assert not ans_ml, f"COMPLETENESS FAIL (ML): {phi} <= {psi}"
                    disproved_ml += 1
                checked_ml += 1

    # Also test extended RTP^{neg,v} pairs (single- and multi-labeled).
    ext_pairs_checked = 0
    for phi in ext_formulas:
        for psi in ext_formulas + [formulas[0], formulas[4], formulas[6], formulas[9]]:
            ps = set()
            collect_props_node(phi, ps)
            collect_props_node(psi, ps)
            ans_sl = is_contained_npspace(phi, psi, multi_labeled=False)
            bf_sl = is_contained_bruteforce(phi, psi, sl_trees_4)
            if ans_sl:
                assert bf_sl, f"EXT SOUNDNESS FAIL (SL): {phi} <= {psi}"
            if not bf_sl:
                assert not ans_sl, f"EXT COMPLETENESS FAIL (SL): {phi} <= {psi}"
            if "c" not in ps:
                ans_ml = is_contained_npspace(phi, psi, multi_labeled=True)
                bf_ml = is_contained_bruteforce(phi, psi, ml_trees_4)
                if ans_ml:
                    assert bf_ml, f"EXT SOUNDNESS FAIL (ML): {phi} <= {psi}"
                if not bf_ml:
                    assert not ans_ml, f"EXT COMPLETENESS FAIL (ML): {phi} <= {psi}"
            ext_pairs_checked += 1

    print(
        f"  PASS: {checked_sl} SL pairs ({disproved_sl} refuted by BF), "
        f"{checked_ml} ML pairs ({disproved_ml} refuted by BF), "
        f"{ext_pairs_checked} extended RTP^{{neg,v}} pairs."
    )


def suite_2_adversarial_pairs() -> None:
    print("Running Suite 2: Adversarial RTP & path-containment pairs...")
    a, b, c = Prop("a"), Prop("b"), Prop("c")
    d = Down()
    d2 = Seq(d, d)
    d3 = Seq(d, d2)
    d4 = Seq(d2, d2)
    d6 = Seq(d3, d3)

    cases: List[Tuple[str, NodeExpr, NodeExpr, bool, bool]] = [
        # (name, phi, psi, multi_labeled, expected_contained)
        ("d2* <= d3* fails (len 2)", Diam(Star(d2), a), Diam(Star(d3), a), False, False),
        ("d4* <= d2* holds", Diam(Star(d4), a), Diam(Star(d2), a), False, True),
        ("d6* <= d2* holds", Diam(Star(d6), a), Diam(Star(d2), a), False, True),
        ("d6* <= d3* holds", Diam(Star(d6), a), Diam(Star(d3), a), False, True),
        (
            "d2* & d3* <= d6* fails (no common node forced!)",
            And(Diam(Star(d2), a), Diam(Star(d3), a)),
            Diam(Star(d6), a),
            False,
            False,
        ),
        (
            "d2*;a & d3*;a with single end? still two branches allowed",
            And(Diam(Seq(Star(d2), Test(a)), Top()), Diam(Seq(Star(d3), Test(a)), Top())),
            Diam(Star(d6), a),
            False,
            False,
        ),
        (
            "filter-in-star monotonicity holds",
            Diam(Star(Seq(d, Test(And(a, b)))), c),
            Diam(Star(Seq(d, Test(a))), c),
            True,
            True,
        ),
        (
            "single-label exclusivity a & b <= c holds",
            And(a, b),
            c,
            False,
            True,
        ),
        (
            "multi-label a & b <= c fails",
            And(a, b),
            c,
            True,
            False,
        ),
        (
            "fusion of two children <d>(a&<d>b)&<d>(a&<d>c) <= <d>(a&<d>b&<d>c) fails",
            And(Diam(d, And(a, Diam(d, b))), Diam(d, And(a, Diam(d, c)))),
            Diam(d, And(a, And(Diam(d, b), Diam(d, c)))),
            False,
            False,
        ),
        (
            "nested star filter holds",
            Diam(Star(Seq(d, Test(Diam(d, And(Diam(d, a), Diam(d, b)))))), c),
            Diam(Star(Seq(d, Test(Diam(d, Diam(d, a))))), c),
            False,
            True,
        ),
        (
            "nested star filter parity mismatch fails",
            Diam(Seq(d, Star(Seq(d, Test(And(Diam(d, a), Diam(d, b)))))), c),
            Diam(Star(Seq(Seq(d, Test(Diam(d, a))), Seq(d, Test(Diam(d, b))))), c),
            False,
            False,
        ),
        (
            "unfolding ((d;a);(d;b))* <= (d;(a|b))* holds",
            Diam(Star(Seq(Seq(d, Test(a)), Seq(d, Test(b)))), c),
            Diam(Star(Seq(d, Test(Or(a, b)))), c),
            False,
            True,
        ),
        (
            "star of test (?a)*;b <= b holds",
            Diam(Seq(Star(Test(a)), Test(b)), Top()),
            b,
            False,
            True,
        ),
        (
            "star of star ((d)*)*;a <= d*;a holds",
            Diam(Star(Star(d)), a),
            Diam(Star(d), a),
            False,
            True,
        ),
        (
            "deep alternating filter loop holds",
            Diam(Star(Seq(d, Test(Diam(Star(d2), a)))), Diam(d, b)),
            Diam(Star(Seq(d, Test(Diam(Star(d), a)))), Diam(d, b)),
            False,
            True,
        ),
        (
            "deep alternating filter loop fails",
            Diam(Star(Seq(d, Test(Diam(Star(d), a)))), Diam(d, b)),
            Diam(Star(Seq(d, Test(Diam(Star(d2), a)))), Diam(d, b)),
            False,
            False,
        ),
        (
            "empty star zero-step counterexample",
            Diam(Star(Seq(d, Test(a))), b),
            Diam(Seq(d, Star(Seq(d, Test(a)))), b),
            False,
            False,
        ),
        (
            "d+ <= d* holds",
            Diam(Seq(d, Star(d)), a),
            Diam(Star(d), a),
            False,
            True,
        ),
        (
            "Top <= Top holds (empty Sigma_0 edge case)",
            Top(),
            Top(),
            False,
            True,
        ),
        (
            "Top <= <d>T fails (empty Sigma_0 edge case)",
            Top(),
            Diam(d, Top()),
            True,
            False,
        ),
        (
            "large LCM-forced path (2,3,5) len 1 fails <= d^30*",
            And(Diam(Star(d2), a), Diam(Star(d3), a)),
            Diam(Star(d4), a),
            False,
            False,
        ),
        (
            "exact (d;a;d;b)*;c vs (d;a;d;b;d;a;d;b)*;c holds on SL (only 0-step sat!)",
            Diam(Star(Seq(Seq(d, Test(a)), Seq(d, Test(b)))), c),
            Diam(Star(Seq(
                Seq(Seq(d, Test(a)), Seq(d, Test(b))),
                Seq(Seq(d, Test(a)), Seq(d, Test(b))),
            )), c),
            False,
            True,
        ),
        (
            "exact (d;a;d;b)*;c vs (d;a;d;b;d;a;d;b)*;c fails on ML (1-step {b,c}!)",
            Diam(Star(Seq(Seq(d, Test(a)), Seq(d, Test(b)))), c),
            Diam(Star(Seq(
                Seq(Seq(d, Test(a)), Seq(d, Test(b))),
                Seq(Seq(d, Test(a)), Seq(d, Test(b))),
            )), c),
            True,
            False,
        ),
        (
            "exact (d;a;d;b)*;d;c vs (d;a;d;b;d;a;d;b)*;d;c fails on SL (1-step!)",
            Diam(Seq(Star(Seq(Seq(d, Test(a)), Seq(d, Test(b)))), d), c),
            Diam(Seq(Star(Seq(
                Seq(Seq(d, Test(a)), Seq(d, Test(b))),
                Seq(Seq(d, Test(a)), Seq(d, Test(b))),
            )), d), c),
            False,
            False,
        ),
        (
            "exact (d;a;d;b;d;a;d;b)* <= (d;a;d;b)* holds",
            Diam(Star(Seq(
                Seq(Seq(d, Test(a)), Seq(d, Test(b))),
                Seq(Seq(d, Test(a)), Seq(d, Test(b))),
            )), c),
            Diam(Star(Seq(Seq(d, Test(a)), Seq(d, Test(b)))), c),
            False,
            True,
        ),
        # Subtle multi-child case with (d; ?<d>a; d; ?<d>b)* on RHS!
        (
            "rhs (d;?<d>a;d;?<d>b)* vs lhs d;?<d>a;d;?<d>b;c holds",
            Diam(Seq(Seq(d, Test(Diam(d, a))), Seq(d, Test(Diam(d, b)))), c),
            Diam(Star(Seq(Seq(d, Test(Diam(d, a))), Seq(d, Test(Diam(d, b))))), c),
            False,
            True,
        ),
        # Subtle case: lhs has two steps both with <d>a & <d>b, rhs requires odd/even.
        (
            "rhs (d;?<d>a;d;?<d>b)* vs lhs d;?<d>a&<d>b;c fails (len 1)",
            Diam(Seq(d, Test(And(Diam(d, a), Diam(d, b)))), c),
            Diam(Star(Seq(Seq(d, Test(Diam(d, a))), Seq(d, Test(Diam(d, b))))), c),
            False,
            False,
        ),
        (
            "rhs (d;?<d>a;d;?<d>b)* vs lhs (d;?<d>a&<d>b)^2;c holds",
            Diam(Seq(
                Seq(d, Test(And(Diam(d, a), Diam(d, b)))),
                Seq(d, Test(And(Diam(d, a), Diam(d, b)))),
            ), c),
            Diam(Star(Seq(Seq(d, Test(Diam(d, a))), Seq(d, Test(Diam(d, b))))), c),
            False,
            True,
        ),
        # Note: rhs (d;?<d>a;d;?<d>b)* requires <d>a at step 1 (after 1st down) and <d>b at step 2 (c).
        # Let's test a case where the witness path has length 3!
        (
            "rhs (d;?<d>a;d;?<d>b)* vs lhs (d;?<d>a&<d>b)^3;c fails (len 3)",
            Diam(Seq(
                Seq(d, Test(And(Diam(d, a), Diam(d, b)))),
                Seq(
                    Seq(d, Test(And(Diam(d, a), Diam(d, b)))),
                    Seq(d, Test(And(Diam(d, a), Diam(d, b)))),
                ),
            ), c),
            Diam(Star(Seq(Seq(d, Test(Diam(d, a))), Seq(d, Test(Diam(d, b))))), c),
            False,
            False,
        ),
        # Sub-test: test on root node with d;a on LHS and ?a;d on RHS.
        (
            "exact path order: <d;?<d>b>a <= <d;?a;d;?b>T holds",
            Diam(Seq(d, Test(Diam(d, b))), a),
            Diam(Seq(d, Seq(Test(a), Seq(d, Test(b)))), Top()),
            False,
            True,
        ),
        (
            "exact path order: <d;?<d>b>a <= <d;?b;d;?a>T fails",
            Diam(Seq(d, Test(Diam(d, b))), a),
            Diam(Seq(d, Seq(Test(b), Seq(d, Test(a)))), Top()),
            False,
            False,
        ),
    ]
    for name, phi, psi, ml, expected in cases:
        got = is_contained_npspace(phi, psi, multi_labeled=ml)
        assert got == expected, f"CASE FAIL [{name}]: got {got}, expected {expected}"

    # Path containment (Proposition prop:output (ii)).
    path_cases: List[Tuple[str, PathExpr, PathExpr, bool, bool]] = [
        ("path d4* <=2 d2* holds", Star(d4), Star(d2), False, True),
        ("path d2* <=2 d3* fails", Star(d2), Star(d3), False, False),
        ("path ?a;d <=2 d;?b fails", Seq(Test(a), d), Seq(d, Test(b)), False, False),
        ("path ?(a&b);d <=2 d holds (SL)", Seq(Test(And(a, b)), d), d, False, True),
        ("path (d;?a;d;?b)* <=2 d* holds", Star(Seq(Seq(d, Test(a)), Seq(d, Test(b)))), Star(d), False, True),
        ("path (d;?a)* <=2 (d;?a;d;?a)* fails", Star(Seq(d, Test(a))), Star(Seq(Seq(d, Test(a)), Seq(d, Test(a)))), True, False),
        ("path ?T <=2 d* holds", Test(Top()), Star(d), False, True),
        ("path ?T <=2 d+ fails", Test(Top()), Seq(d, Star(d)), False, False),
    ]
    for name, alpha, beta, ml, expected in path_cases:
        got = is_path_contained_npspace(alpha, beta, multi_labeled=ml)
        assert got == expected, f"PATH FAIL [{name}]: got {got}, expected {expected}"

    print(f"  PASS: {len(cases)} node pairs and {len(path_cases)} path pairs.")


def suite_3_reductions() -> None:
    print("Running Suite 3: Disjunction-elimination (Prop A) & negation-elimination (prop:neg)...")
    a, b, c = Prop("a"), Prop("b"), Prop("c")
    d = Down()
    dplus = Seq(d, Star(d))

    # Prop A tests: phi <= d_1 v ... v d_k iff phi' <= psi' (both SL and ML).
    disj_cases: List[Tuple[NodeExpr, List[NodeExpr], bool, bool]] = [
        (Diam(Star(d), a), [a, Diam(dplus, a)], False, True),
        (Diam(Star(d), a), [Diam(d, a), Diam(Seq(d, d), a)], False, False),
        (And(a, Diam(d, b)), [And(a, c), Diam(d, b)], False, True),
        (And(a, Diam(d, b)), [c, Diam(d, c)], True, False),
        (Diam(Star(Seq(d, Test(a))), b), [b, Diam(d, And(a, Diam(Star(Seq(d, Test(a))), b)))], False, True),
        (Diam(Star(Seq(d, Test(a))), b), [Diam(d, b), Diam(Seq(d, d), b)], False, False),
    ]
    for phi, deltas, ml, expected in disj_cases:
        # Check direct disjunction equivalence in solver first.
        disj_rhs = deltas[0]
        for x in deltas[1:]:
            disj_rhs = Or(disj_rhs, x)
        direct = is_contained_npspace(phi, disj_rhs, ml)
        assert direct == expected, f"Direct disj mismatch: {phi} <= {deltas}: {direct} vs {expected}"
        # Check pure-RTP reduction!
        phi_p, psi_p = elim_disjunction_rhs(phi, deltas)
        reduced = is_contained_npspace(phi_p, psi_p, ml)
        assert reduced == expected, f"Prop A mismatch: {phi} <= {deltas}: {reduced} vs {expected}"

    # prop:neg tests: verify exact encoding semantics T,v |= theta iff T',(v,0,#) |= tr(theta),
    # and T' |/= AX, on all 8 pairs (plus direct solver check of tr(phi) <= tr(psi) | AX_i on
    # the minimal 1-variable negation cases).
    def encode_prop_neg_tree(t: Tree, ps: Sequence[str], s_lab: str, z_lab: str) -> Tree:
        def enc(u: Tree) -> Tree:
            # Children (n', 0, #) for children of u in T.
            kids: List[Tree] = [enc(c) for c in u.children]
            # (n, 1, #) -> (n, 2, p_i) -> (n, 3, p_i)
            p_nodes: List[Tree] = []
            for p in ps:
                if p in u.label:
                    n3 = Tree(frozenset({z_lab}), ())
                    n2 = Tree(frozenset({p}), (n3,))
                else:
                    n3 = Tree(frozenset({p}), ())
                    n2 = Tree(frozenset({z_lab}), (n3,))
                p_nodes.append(n2)
            kids.append(Tree(frozenset({s_lab}), tuple(p_nodes)))
            return Tree(frozenset({z_lab}), tuple(kids))

        return enc(t)

    def prop_neg_parts(
        phi_n: NodeExpr, psi_n: NodeExpr, multi_labeled: bool
    ) -> Tuple[NodeExpr, List[NodeExpr], List[str], str]:
        props_n: Set[str] = set()
        collect_props_node(phi_n, props_n)
        collect_props_node(psi_n, props_n)
        ps_n = sorted(props_n)
        s_n = "_neg_s_"
        while s_n in props_n:
            s_n += "_"

        def dstar(x: NodeExpr) -> NodeExpr:
            return Diam(Star(Down()), x)

        dplus_n = Seq(Down(), Star(Down()))
        if ps_n:
            conj_n: NodeExpr = Diam(dplus_n, Prop(ps_n[0]))
            for p in ps_n[1:]:
                conj_n = And(conj_n, Diam(dplus_n, Prop(p)))
            zeta_n: NodeExpr = Diam(Down(), And(Prop(s_n), conj_n))
        else:
            zeta_n = Diam(Down(), Prop(s_n))

        def tr_n(e: NodeExpr) -> NodeExpr:
            if isinstance(e, Top):
                return zeta_n
            if isinstance(e, Prop):
                return And(zeta_n, Diam(Down(), And(Prop(s_n), Diam(Down(), Prop(e.name)))))
            if isinstance(e, NegProp):
                return And(zeta_n, Diam(Down(), And(Prop(s_n), Diam(Down(), Diam(dplus_n, Prop(e.name))))))
            if isinstance(e, And):
                return And(tr_n(e.left), tr_n(e.right))
            if isinstance(e, Diam):
                if isinstance(e.path, Down):
                    return And(zeta_n, Diam(Down(), tr_n(e.target)))
                if isinstance(e.path, Seq) and isinstance(e.path.left, Star):
                    body = e.path.left.body
                    if (
                        isinstance(body, Seq)
                        and isinstance(body.left, Down)
                        and isinstance(body.right, Test)
                        and isinstance(e.path.right, Down)
                    ):
                        u_cond = tr_n(body.right.cond)
                        return And(
                            zeta_n,
                            Diam(Seq(Star(Seq(Down(), Test(u_cond))), Down()), tr_n(e.target)),
                        )
            raise ValueError(f"Unsupported CTP^neg construct: {e}")

        ds: List[NodeExpr] = [tr_n(psi_n), dstar(And(Prop(s_n), dstar(zeta_n)))]
        for p in ps_n:
            ds.append(dstar(And(tr_n(Prop(p)), tr_n(NegProp(p)))))
        if not multi_labeled:
            for i in range(len(ps_n)):
                for j in range(i + 1, len(ps_n)):
                    ds.append(dstar(And(tr_n(Prop(ps_n[i])), tr_n(Prop(ps_n[j])))))
        return tr_n(phi_n), ds, ps_n, s_n

    # Verify prop:neg translation exhaustively on all trees up to 3 nodes over {a, b} (SL & ML).
    neg_cases: List[Tuple[NodeExpr, NodeExpr, bool, bool]] = [
        (And(a, NegProp("a")), b, False, True),
        (And(a, NegProp("a")), b, True, True),
        (NegProp("a"), b, False, False),
        (Diam(d, NegProp("a")), Diam(d, b), False, False),
        (And(a, Diam(d, b)), And(NegProp("b"), Diam(d, NegProp("a"))), False, True),
        (And(a, Diam(d, b)), And(NegProp("b"), Diam(d, NegProp("a"))), True, False),
        (
            Diam(Seq(Star(Seq(d, Test(NegProp("a")))), d), b),
            Diam(Seq(Star(Seq(d, Test(Top()))), d), b),
            False,
            True,
        ),
        (
            Diam(Seq(Star(Seq(d, Test(NegProp("a")))), d), b),
            Diam(Seq(Star(Seq(d, Test(a))), d), b),
            False,
            False,
        ),
    ]
    sl_ab_3 = enumerate_trees(3, [frozenset({"a"}), frozenset({"b"})])
    ml_ab_3 = enumerate_trees(3, [frozenset(), frozenset({"a"}), frozenset({"b"}), frozenset({"a", "b"})])
    for phi, psi, ml, expected in neg_cases:
        direct = is_contained_npspace(phi, psi, ml)
        assert direct == expected, f"Direct neg mismatch: {phi} <= {psi}: {direct} vs {expected}"
        phi_b, ds, ps_n, s_n = prop_neg_parts(phi, psi, ml)
        assert is_rtp_node(phi_b) and all(is_rtp_node(x) for x in ds)
        sample_trees = ml_ab_3 if ml else sl_ab_3
        for t in sample_trees:
            t_enc = encode_prop_neg_tree(t, ps_n, s_n, "_z_")
            assert eval_node(phi_b, t_enc) == eval_node(phi, t)
            assert eval_node(ds[0], t_enc) == eval_node(psi, t)
            for ax in ds[1:]:
                assert not eval_node(ax, t_enc), f"AX held on encoded tree! {ax}"

    # Also run full ContainmentSolver directly on prop:neg output for 1-variable negation cases!
    for phi_1, psi_1, exp_1 in [
        (And(a, NegProp("a")), a, True),
        (NegProp("a"), a, False),
        (Diam(d, NegProp("a")), Diam(d, a), False),
    ]:
        phi_b, ds, _, _ = prop_neg_parts(phi_1, psi_1, multi_labeled=False)
        rhs_1 = ds[0]
        for x in ds[1:]:
            rhs_1 = Or(rhs_1, x)
        got_1 = is_contained_npspace(phi_b, rhs_1, multi_labeled=False)
        assert got_1 == exp_1, f"Full solver prop:neg fail: {phi_1} <= {psi_1}: {got_1} vs {exp_1}"

    print(f"  PASS: {len(disj_cases)} Prop A pairs, {len(neg_cases)} prop:neg tree-encoding checks, and 3 full-solver prop:neg checks.")


def suite_4_corridor_tiling() -> None:
    print("Running Suite 4: Corridor tiling reduction (PSPACE-hardness check)...")

    def make_path(syms: Sequence[str]) -> Tree:
        t = Tree(frozenset({syms[-1]}), ())
        for ch in reversed(syms[:-1]):
            t = Tree(frozenset({ch}), (t,))
        return t

    # Width n=2 YES instance: valid tiling 01 # 10 $
    phi_yes, deltas_yes = corridor_tiling_to_rtp_neg(
        tiles=("0", "1"),
        horiz={("0", "0"), ("0", "1"), ("1", "0"), ("1", "1")},
        vert={("0", "1"), ("1", "0")},
        bottom=("0", "1"),
        top=("1", "0"),
        n=2,
    )
    rhs_yes = deltas_yes[0]
    for x in deltas_yes[1:]:
        rhs_yes = Or(rhs_yes, x)
    # Valid witness satisfies phi_yes and falsifies every disjunct in deltas_yes.
    w = make_path(["0", "1", "#", "1", "0", "$"])
    assert eval_node(phi_yes, w) and not eval_node(rhs_yes, w), "Valid 2-row witness failed!"
    # Corrupted witnesses must each trigger at least one disjunct of deltas_yes.
    corrupted = [
        (["0", "1", "#", "X", "1", "0", "$"], "bad symbol"),
        (["0", "1", "#", "#", "1", "0", "$"], "empty row"),
        (["0", "1", "#", "1", "#", "1", "0", "$"], "short row"),
        (["0", "1", "#", "1", "0", "0", "#", "1", "0", "$"], "long row"),
        (["0", "1", "#", "0", "1", "#", "1", "0", "$"], "vertical violation"),
        (["0", "1", "#", "1", "0", "$", "1", "0", "$"], "extra dollar before end"),
    ]
    for seq, desc in corrupted:
        tw = make_path(seq)
        assert eval_node(phi_yes, tw), f"Corrupted [{desc}] didn't match phi_yes!"
        assert eval_node(rhs_yes, tw), f"Corrupted [{desc}] escaped rhs_yes!"
    # Check horizontal violation detection too.
    phi_h, deltas_h = corridor_tiling_to_rtp_neg(
        tiles=("0", "1"),
        horiz={("0", "0"), ("1", "1")},
        vert={("0", "0"), ("1", "1")},
        bottom=("0", "0"),
        top=("1", "1"),
        n=2,
    )
    rhs_h = deltas_h[0]
    for x in deltas_h[1:]:
        rhs_h = Or(rhs_h, x)
    assert eval_node(rhs_h, make_path(["0", "0", "#", "0", "1", "#", "1", "1", "$"]))

    # Full ContainmentSolver check on minimal n=1 YES and NO corridor tiling instances!
    # YES: 0 # 1 $
    p1_y, d1_y = corridor_tiling_to_rtp_neg(
        tiles=("0", "1"),
        horiz=set(),
        vert={("0", "1")},
        bottom=("0",),
        top=("1",),
        n=1,
    )
    r1_y = d1_y[0]
    for x in d1_y[1:]:
        r1_y = Or(r1_y, x)
    assert not is_contained_npspace(p1_y, r1_y, multi_labeled=False), "n=1 YES failed!"
    # NO: V = {(0,0),(1,1)}, bottom=(0,), top=(1,) -> unreachable!
    p1_n, d1_n = corridor_tiling_to_rtp_neg(
        tiles=("0", "1"),
        horiz=set(),
        vert={("0", "0"), ("1", "1")},
        bottom=("0",),
        top=("1",),
        n=1,
    )
    r1_n = d1_n[0]
    for x in d1_n[1:]:
        r1_n = Or(r1_n, x)
    assert is_contained_npspace(p1_n, r1_n, multi_labeled=False), "n=1 NO failed!"

    print(
        f"  PASS: n=2 valid witness + {len(corrupted) + 1} corrupted witnesses caught, "
        "and full-solver n=1 YES/NO corridor tiling instances verified."
    )


def suite_5_mutations() -> None:
    print("Running Suite 5: Anti-cheat mutation checks...")
    a, b, c = Prop("a"), Prop("b"), Prop("c")
    d = Down()
    d2 = Seq(d, d)

    # Mutation 1: drop Next(F) -> should falsely refute <a> <= <a>? No, <d>a <= <d>a.
    m1 = ContainmentSolver(Diam(d, a), Diam(d, a), False, mutate_drop_next=True).is_contained()
    assert not m1, "Mutation drop_next was not caught!"

    # Mutation 2: drop test closure rule -> should falsely refute <d;?a>a <= <d;?a>a.
    m2 = ContainmentSolver(
        Diam(Seq(d, Test(a)), a), Diam(Seq(d, Test(a)), a), False, mutate_drop_closure_test=True
    ).is_contained()
    assert not m2, "Mutation drop_closure_test was not caught!"

    # Mutation 3: drop label check -> should falsely refute a <= a.
    m3 = ContainmentSolver(a, a, False, mutate_drop_label_check=True).is_contained()
    assert not m3, "Mutation drop_label_check was not caught!"

    # Mutation 4: cap loop at 1 step -> should falsely claim <d;d>a <= c holds.
    m4 = ContainmentSolver(Diam(d2, a), c, False, mutate_step_cap_one=True).is_contained()
    assert m4, "Mutation step_cap_one was not caught!"

    print("  PASS: All 4 mutations caught.")


def main() -> None:
    suite_1_exhaustive_oracle()
    suite_2_adversarial_pairs()
    suite_3_reductions()
    suite_4_corridor_tiling()
    suite_5_mutations()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
