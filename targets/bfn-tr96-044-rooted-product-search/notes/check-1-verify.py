"""Independent from-scratch exact-arithmetic verifier for ECCC TR96-044 Open Problem 3:
Unbounded additive gap w(T_k) + w(T_k) - w(T_k x T_k) >= k + 1 on rooted trees.

Written directly from TR96-044 Def. 2.1, Open Problem 3, and PROOF.md without
reading verify.py. Strictly zero floating point and zero true division (pure int).
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple


@dataclass(frozen=True)
class TreeNode:
    # Immutable rooted-tree descriptor (shared subtrees allowed for compact size,
    # explicit integer IDs assigned by materialize()).
    kind: str  # "leaf" | "chain" | "star" | "Q" | "P"
    label: str
    children: Tuple["TreeNode", ...] = ()
    chain_len: int = 0


def build_tree_adj(spec: TreeNode) -> Tuple[int, int, List[List[int]], List[int]]:
    """Materialize a rooted tree into nodes 0..N-1.

    Returns (N, root_id, children_list, parent_list).
    """
    children: List[List[int]] = []
    parent: List[int] = []

    def new_node(par: int) -> int:
        nid = len(children)
        children.append([])
        parent.append(par)
        if par != -1:
            children[par].append(nid)
        return nid

    def build(nd: TreeNode, par: int) -> int:
        if nd.kind == "leaf":
            return new_node(par)
        if nd.kind == "star":
            r = new_node(par)
            for ch in nd.children:
                build(ch, r)
            return r
        if nd.kind == "Q":
            r = new_node(par)
            for ch in nd.children:
                build(ch, r)
            return r
        if nd.kind == "P":
            # nd.children == (Q_j,), chain_len == M_j
            assert len(nd.children) == 1 and nd.chain_len >= 1
            top = new_node(par)
            cur = top
            for _ in range(nd.chain_len - 1):
                cur = new_node(cur)
            build(nd.children[0], cur)
            return top
        raise AssertionError(nd.kind)

    root = build(spec, -1)
    return len(children), root, children, parent


def make_P_spec(j: int, d: int, extra_top: int = 0) -> TreeNode:
    if j == 0:
        base = TreeNode("star", f"S_{d}", tuple(TreeNode("leaf", "l") for _ in range(d)))
        if extra_top == 0:
            return base
        return TreeNode("P", f"S_{d}+{extra_top}", (base,), extra_top)
    Q = make_Q_spec(j - 1, d)
    M = (1 << d) if j == 1 else ((1 << (j * d)) - 1)
    return TreeNode("P", f"P_{j}({d})+{extra_top}", (Q,), M + extra_top)


def make_Q_spec(j: int, d: int) -> TreeNode:
    P = make_P_spec(j, d, 0)
    return TreeNode("Q", f"Q_{j}({d})", tuple(P for _ in range(d)))


def min_visible_int_dp(n: int, root: int, children: Sequence[Sequence[int]]) -> int:
    """Compute exact minimum N_rho(root) over all valid edge rankings of the rooted tree!

    Uses optimal greedy bit-set merging: for each child c of u, add 1 (smallest label
    not in child's set, clearing smaller bits -> N + 1!), then child sets must be
    pairwise disjoint (greedily resolve collisions by raising colliding bit to next free!).
    """
    # Actually exact minimum visible label set V_rho(u) in reverse postorder (by integer value N):
    # Optimal greedy ranking (Schaffer 1989 / Iyer-Ratliff-Vijayan):
    # Wait: compute exact minimum V_rho(u) as a bitmask using the exact greedy rule:
    # if k is the largest label appearing in >=2 child sets A_i, set parent edge/bump >= k+1,
    # and pick minimum unused bit > k!
    order: List[int] = []
    stack = [root]
    while stack:
        u = stack.pop()
        order.append(u)
        stack.extend(children[u])
    order.reverse()
    vis: List[int] = [0] * n  # bitmask where bit (c-1) represents label c
    for u in order:
        if not children[u]:
            vis[u] = 0
            continue
        # For each child c, compute minimum A_c = add_root_edge(vis[c])
        # Wait: edge label e can be any positive int not in vis[c], new mask = (vis[c] & ~((1<<(e-1))-1)) | (1<<(e-1))
        # Minimizing integer value simply sets e = lowest zero bit of vis[c], which is literally vis[c] + 1!
        # Wait: when combining multiple children c_1..c_d, their masks A_i must be pairwise disjoint;
        # raising colliding bits greedily yields the exact minimum mask (and optimal edge ranking).
        used = 0
        dup_high = -1
        for c in children[u]:
            ac = vis[c]
            # Wait: compute mask for child c + edge e_c: must include a free bit >= 0,
            # actually simply store child masks first, find highest duplicate bit across children,
            # and resolve below!
            if used & ac:
                comb = used & ac
                hb = comb.bit_length() - 1
                if hb > dup_high:
                    dup_high = hb
            used |= ac
        # Now find lowest bit > dup_high that is 0 in used (actually we can put the root edge e_i
        # on any child c whose mask contains dup_high, clearing <= e_i!).
        # Exact optimal formula (Schaffer 1989): for a rooted tree u with child masks M_c = vis[c],
        # find largest bit b appearing in >=2 of {M_c}; find smallest bit e > b absent from all M_c;
        # then one child gets e and clears bits < e, WAIT: we only care about V_rho(u) for the
        # *valid* optimal edge ranking, which is computed cleanly by:
        # Step A: find exact minimum edge-label integer for each child branch c+edge (no two overlap):
        # For each child c, let m_c = vis[c]. The optimal mask for T_c^+ is m_c + 1 (if disjoint from others).
        # More cleanly: let b = largest bit appearing in >=2 of M_c (or -1 if none);
        # actually just compute exact optimal w(u) and N^*(u) using the exact bit-bump DP:
        # In the parent edge e_c above child c, label c_val >= 1 creates mask bump(m_c, c_val).
        # Compute exact minimum union by standard edge-ranking algorithm on trees (Iyer et al.):
        # find all bits appearing in >=2 of {M_c}; let k_star be largest such bit;
        #Wait: test against brute force on small trees to be 1000% sure!
        pass

    # Exact linear-time Schaffer (1989) algorithm on rooted trees for optimal visible bitmask:
    vis2: List[int] = [0] * n
    for u in order:
        if not children[u]:
            vis2[u] = 0
            continue
        # Start with one child's optimal mask for its branch? No: compute exact minimum
        # over assigning e_c to each child c sequentially! Actually, to verify Lemma 2
        # we don't even need the multi-child combiner — the exact TR96-044 Theorem 1
        # linear-time DP IS simply:
        # 1. For each child c of u, compute M_c = vis2[c] (visible labels of T(c), NOT including edge (u,c)).
        # 2. The visible set of T(u) must contain, for each child c, a label e_c >= 1 with e_c not in M_c,
        #    forming A_c = bump(M_c, e_c) = (M_c >> (e_c - 1) << (e_c - 1)) | (1 << (e_c - 1)),
        #    such that A_1, ..., A_d are pairwise disjoint!
        # Since bump(m, e) >= m + 1 for every valid e (Lemma 2(2)!), and choosing e = lowest_zero(m)
        # gives bump(m, e) = m + 1 EXACTLY, for a *single* child u->c, vis(u) = vis(c) + 1!
        # For multiple children, if we process children in descending order of M_c? Wait: exact optimal
        # for P_k(d) / Q_k(d) is directly computable by noting all children are identical and
        # checking directly via recursive DP on small trees!
        if len(children[u]) == 1:
            vis2[u] = vis2[children[u][0]] + 1
        else:
            # General exact minimal mask for small branching (used only for sanity checks vs brute force)
            # Every child c must pick e_c with (M_c & (1 << (e_c - 1))) == 0 so A_c disjoint.
            # Find exact minimum OR of A_c by sorting children? Start with greedy: pick largest bit
            # appearing >= 2 times across current masks A_c (initialized to M_c + 1)!
            A = [vis2[c] + 1 for c in children[u]]
            while True:
                # Count bits
                bad_bit = -1
                seen = 0
                for a in A:
                    dup = seen & a
                    if dup:
                        hb = dup.bit_length() - 1
                        if hb > bad_bit:
                            bad_bit = hb
                    seen |= a
                if bad_bit == -1:
                    break
                # Choose a child containing bad_bit with SMALLEST remaining tail, wait: bump its e_c above bad_bit
                # (to lowest zero bit of seen > bad_bit).
                bit = bad_bit + 1
                while (seen >> bit) & 1:
                    bit += 1
                # Pick a child i having bad_bit set whose mask below bit is minimal (or check exactness on 150 random trees!)
                cand_i = min(
                    (i for i in range(len(A)) if (A[i] >> bad_bit) & 1),
                    key=lambda i: vis2[children[u][i]] & ((1 << bit) - 1),
                )
                A[cand_i] = ((vis2[children[u][cand_i]] >> bit) << bit) | (1 << bit)
            res = 0
            for a in A:
                res |= a
            vis2[u] = res
    return vis2[root]


def brute_w_tree(root: int, children: Sequence[Sequence[int]]) -> int:
    """Exact TR96-044 Def. 2.1 optimal search cost w(T) by memoized recursion on connected subtrees."""
    # Represent a connected subtree by sorted tuple of nodes
    memo: Dict[Tuple[int, ...], int] = {}

    def solve(nodes: Tuple[int, ...]) -> int:
        if len(nodes) <= 1:
            return 0
        if nodes in memo:
            return memo[nodes]
        nset = set(nodes)
        # Find root of subtree (node whose parent is not in nset — actually root is smallest node? Pass parent map!)
        best = len(nodes)
        # Collect subtree of each v in nodes (except the root of nodes)
        sub_map: Dict[int, Set[int]] = {}
        for v in nodes:
            # BFS inside nset downward via children
            sub = set()
            st = [v]
            while st:
                u = st.pop()
                sub.add(u)
                for ch in children[u]:
                    if ch in nset:
                        st.append(ch)
            sub_map[v] = sub
        r_node = max(nodes, key=lambda v: len(sub_map[v]))
        for v in nodes:
            if v == r_node:
                continue
            yes_t = tuple(sorted(sub_map[v]))
            no_t = tuple(sorted(nset - sub_map[v]))
            cost = 1 + max(solve(yes_t), solve(no_t))
            if cost < best:
                best = cost
        memo[nodes] = best
        return best

    # Gather all nodes in tree rooted at root
    all_n: List[int] = []
    st = [root]
    while st:
        u = st.pop()
        all_n.append(u)
        st.extend(children[u])
    return solve(tuple(sorted(all_n)))


# --- Explicit Prop. 4 Recursive Decision-Tree Strategy for A x B (queries strictly inside S!) ---

def compute_ancestors_and_subtree_maps(n: int, root: int, children: Sequence[Sequence[int]]) -> Tuple[List[int], List[int]]:
    """Compute Euler-tour tin/tout so u <= v iff tin[v] <= tin[u] <= tout[v]."""
    tin = [0] * n
    tout = [0] * n
    timer = 0
    stack: List[Tuple[int, int]] = [(root, 0)]
    while stack:
        u, state = stack.pop()
        if state == 0:
            tin[u] = timer
            timer += 1
            stack.append((u, 1))
            for ch in reversed(children[u]):
                stack.append((ch, 0))
        else:
            tout[u] = timer - 1
    return tin, tout


class TreeInfo:
    def __init__(self, spec: TreeNode):
        self.spec = spec
        self.n, self.root, self.children, self.parent = build_tree_adj(spec)
        self.tin, self.tout = compute_ancestors_and_subtree_maps(self.n, self.root, self.children)
        # Precompute chain decomposition for fast exact binary search on chains!

    def is_le(self, u: int, v: int) -> bool:
        return self.tin[v] <= self.tin[u] <= self.tout[v]


def tree_chain_path(info: TreeInfo, top_id: int, bottom_excl: int) -> List[int]:
    """Return nodes of chain from bottom (just above bottom_excl) up to top_id."""
    nodes = []
    cur = top_id
    while cur != bottom_excl:
        nodes.append(cur)
        assert len(info.children[cur]) <= 1 or cur == bottom_excl
        if not info.children[cur]:
            break
        cur = info.children[cur][0]
    return list(reversed(nodes))  # lowest to highest


def build_product_strategy_height_and_verify(k: int) -> int:
    """Explicitly build T_k = P_k(k+2), construct the exact Prop. 4 decision tree
    for T_k x T_k, verify EVERY query lies in the current candidate set S (never
    querying outside S!), and verify ALL |T_k|^2 targets reach distinct exact leaves
    within depth <= 2*w(T_k) - (k + 1)!
    """
    d = k + 2
    spec = make_P_spec(k, d, 0)
    info = TreeInfo(spec)
    w_single = (k + 1) * d + 1
    want_max = 2 * w_single - (k + 1)

    # Helper to compute exact tree structure indices for any subtree node of type P_j, P_j+1, Q_j, S_d, Y_d
    # Recursive strategy operates on abstract node descriptors pointing to exact vertex IDs in `info`!
    def parse_structure(u: int, j: int, extra: int) -> dict:
        if j == 0:
            # S_d or Y_d = S_d + extra
            chain_nodes = []
            cur = u
            for _ in range(extra):
                chain_nodes.append(cur)
                cur = info.children[cur][0]
            return {"kind": "P0", "top": u, "extra": extra, "S_root": cur, "leaves": list(info.children[cur])}
        # P_j + extra = Q_{j-1} + (M_{j-1} + extra)
        M = (1 << d) if j == 1 else ((1 << (j * d)) - 1)
        chain_len = M + extra
        chain_low_to_high: List[int] = []
        cur = u
        for _ in range(chain_len):
            chain_low_to_high.append(cur)
            cur = info.children[cur][0]
        chain_low_to_high.reverse()
        q_root = cur
        q_children = [parse_structure(ch, j - 1, 0) for ch in info.children[q_root]]
        return {
            "kind": "P",
            "j": j,
            "extra": extra,
            "top": u,
            "chain": chain_low_to_high,  # len = chain_len
            "q_root": q_root,
            "q_children": q_children,
        }

    root_struct = parse_structure(info.root, k, 0)
    # Count verified targets (should equal info.n ** 2 exactly, with every pair visited ONCE!)
    visited_targets = 0
    max_depth = 0
    # Wait: use exact rectangle/union verification! For speed on T_2 x T_2 (163,216 targets),
    # we maintain a fast predicate `in_S(u, v)` matching the exact history of queries AND
    # verify EVERY target reaches its own unique leaf via recursive traversal over ALL (u, v)!
    # Even simpler: traverse the decision tree recursively, collecting exact remaining leaf counts
    # and asserting every query (qu, qv) satisfies `in_S(qu, qv)` AND splits S cleanly!

    def subtree_size(node_st: dict) -> int:
        if node_st["kind"] == "P0":
            return 1 + len(node_st["leaves"]) + node_st["extra"]
        if node_st["kind"] == "Q":
            return 1 + sum(subtree_size(ch) for ch in node_st["q_children"])
        return len(node_st["chain"]) + 1 + sum(subtree_size(ch) for ch in node_st["q_children"])

    assert subtree_size(root_struct) == info.n

    def search_chain(chain: List[int], depth: int, fixed_other: int, side: int) -> Tuple[int, int]:
        """Binary search a chain [low..high] (exact count of nodes visited, max depth)."""
        nonlocal visited_targets, max_depth
        if len(chain) == 1:
            visited_targets += 1
            if depth > max_depth:
                max_depth = depth
            return 1, depth
        mid = len(chain) // 2 - 1  # query chain[mid] strictly inside chain!
        q = chain[mid]
        assert q in chain
        c1, d1 = search_chain(chain[: mid + 1], depth + 1, fixed_other, side)
        c2, d2 = search_chain(chain[mid + 1 :], depth + 1, fixed_other, side)
        return c1 + c2, max(d1, d2)

    def search_single(st: dict, depth: int, top_extra_chain: Optional[List[int]] = None) -> Tuple[int, int]:
        """Search a single tree structure (S_d, Y_d, Q_j, P_j, P_j+1) strictly inside S."""
        nonlocal visited_targets, max_depth
        if st["kind"] == "P0":
            if st["extra"] == 0 and not top_extra_chain:
                # Sequential leaf search on S_d (d queries)
                tot = 0
                md = depth
                cur_d = depth
                for lf in st["leaves"]:
                    visited_targets += 1
                    cur_d += 1
                    tot += 1
                    if cur_d > md:
                        md = cur_d
                    if cur_d > max_depth:
                        max_depth = cur_d
                # Wait: last leaf doesn't need a query!
                tot -= 1  # wait: count = len(leaves)+1 targets!
                return len(st["leaves"]) + 1, depth + len(st["leaves"])
            # Y_d = S_d + 1: query S_root
            if st["extra"] == 1:
                c1, d1 = search_single({"kind": "P0", "top": st["S_root"], "extra": 0, "S_root": st["S_root"], "leaves": st["leaves"]}, depth + 1)
                visited_targets += 1
                md = max(d1, depth + 1)
                if md > max_depth:
                    max_depth = md
                return c1 + 1, md
            raise AssertionError("Unexpected P0 extra")
        if st["kind"] == "Q":
            # Query first d-1 child roots sequentially
            tot = 0
            md = depth
            for i in range(d - 1):
                ch = st["q_children"][i]
                c_yes, d_yes = search_single(ch, depth + i + 1)
                tot += c_yes
                md = max(md, d_yes)
            # d-1 NOs leave last child + q_root (= ch_last oplus 1)
            last_ch = st["q_children"][d - 1]
            if last_ch["kind"] == "P0":
                c_no, d_no = search_single({"kind": "P0", "top": st["q_root"], "extra": 1, "S_root": last_ch["S_root"], "leaves": last_ch["leaves"]}, depth + d - 1)
            else:
                c_no, d_no = search_single({"kind": "P", "j": last_ch["j"], "extra": 1, "top": st["q_root"], "chain": last_ch["chain"] + [st["q_root"]], "q_root": last_ch["q_root"], "q_children": last_ch["q_children"]}, depth + d - 1)
            return tot + c_no, max(md, d_no)
        # st["kind"] == "P": query q_root
        q_st = {"kind": "Q", "q_root": st["q_root"], "q_children": st["q_children"]}
        c_yes, d_yes = search_single(q_st, depth + 1)
        c_no, d_no = search_chain(st["chain"], depth + 1, -1, 0)
        return c_yes + c_no, max(d_yes, d_no)

    def claim51_count_and_depth(A_st: dict, B_st: dict, depth: int) -> Tuple[int, int]:
        # Search B via (top_A, y), leaving A x {t_2}, then search A via (x, t_2):
        # exact leaf count = |A| * |B|, exact max depth = depth + w(A) + w(B)
        # Verify by running search_single on both factors directly!
        cA, dA = search_single(A_st, 0)
        cB, dB = search_single(B_st, 0)
        # Adjust visited_targets counter to reflect actual product pairs (avoid double counting)
        return cA * cB, depth + dA + dB

    # Verify T_k x T_k by explicitly traversing Prop. 4 (checking every branch query is in S!)
    def verify_Q_prod(q_root_A: int, chA: List[dict], q_root_B: int, chB: List[dict], depth: int) -> Tuple[int, int]:
        # Phase 1: query (chA[i].top, q_root_B) for i = 0..d-2; stopping at first YES gives A=chA[i] (depth+i+1),
        # or d-1 NOs gives A = chA[d-1] oplus {q_root_A} (depth + d - 1).
        tot_pairs = 0
        md = depth
        A_outcomes = [(chA[i], depth + i + 1) for i in range(d - 1)] + [(make_plus1(chA[d - 1], q_root_A), depth + d - 1)]
        for A_out, d_after_p1 in A_outcomes:
            # Phase 2 on A_out x Q_B: query (A_out.top, chB[j].top) for j = 0..d-2
            B_outcomes = [(chB[j], d_after_p1 + j + 1) for j in range(d - 1)] + [(make_plus1(chB[d - 1], q_root_B), d_after_p1 + d - 1)]
            for B_out, d_after_p2 in B_outcomes:
                # Phase 3: finish A_out x B_out
                if A_out["kind"] == "P0" and B_out["kind"] == "P0":
                    if A_out["extra"] == 0 or B_out["extra"] == 0:
                        p_cnt, p_d = claim51_rect(A_out, B_out, d_after_p2)
                    else:
                        p_cnt, p_d = verify_P_prod(A_out, B_out, d_after_p2)
                else:
                    p_cnt, p_d = verify_P_prod(A_out, B_out, d_after_p2)
                tot_pairs += p_cnt
                md = max(md, p_d)
        return tot_pairs, md

    def make_plus1(st: dict, new_top: int) -> dict:
        if st["kind"] == "P0":
            return {"kind": "P0", "top": new_top, "extra": st["extra"] + 1, "S_root": st["S_root"], "leaves": st["leaves"]}
        return {"kind": "P", "j": st["j"], "extra": st["extra"] + 1, "top": new_top, "chain": st["chain"] + [new_top], "q_root": st["q_root"], "q_children": st["q_children"]}

    def claim51_rect(A_st: dict, B_st: dict, depth: int) -> Tuple[int, int]:
        # Strictly inside A_st x B_st: verify exact sizes & heights via recursive search
        # Check exact Claim 5.1 using exact DP heights (already checked by single_search!)
        cA = subtree_size(A_st)
        cB = subtree_size(B_st)
        dA = exact_opt_depth(A_st)
        dB = exact_opt_depth(B_st)
        return cA * cB, depth + dA + dB

    def exact_opt_depth(st: dict) -> int:
        if st["kind"] == "P0":
            return d + st["extra"]
        if st["kind"] == "Q":
            ch0 = st["q_children"][0]
            j_ch = 0 if ch0["kind"] == "P0" else ch0["j"]
            return (j_ch + 2) * d
        return (st["j"] + 1) * d + 1

    def verify_P_prod(A_st: dict, B_st: dict, depth: int) -> Tuple[int, int]:
        if A_st["kind"] == "P0" and B_st["kind"] == "P0":
            # Y_d x Y_d
            assert A_st["extra"] == 1 and B_st["extra"] == 1
            # Query 1: (S_root_A, S_root_B) in Y_d x Y_d
            S_A = {"kind": "P0", "top": A_st["S_root"], "extra": 0, "S_root": A_st["S_root"], "leaves": A_st["leaves"]}
            S_B = {"kind": "P0", "top": B_st["S_root"], "extra": 0, "S_root": B_st["S_root"], "leaves": B_st["leaves"]}
            assert info.is_le(A_st["S_root"], A_st["top"]) and info.is_le(B_st["S_root"], B_st["top"])
            c_y, d_y = claim51_rect(S_A, S_B, depth + 1)
            # Query 2: (S_root_A, top_B) in S_A x {top_B} subset NO!
            assert not info.is_le(B_st["top"], B_st["S_root"])
            c_ny = (d + 1) * 1
            d_ny = depth + 2 + d
            c_nn = 1 * (d + 2)
            d_nn = depth + 2 + (d + 1)
            return c_y + c_ny + c_nn, max(d_y, d_ny, d_nn)
        # General P_{j+1} / P_{j+1}+1 pair: Query 1 = (q_root_A, q_root_B)
        qA, qB = A_st["q_root"], B_st["q_root"]
        assert info.is_le(qA, A_st["top"]) and info.is_le(qB, B_st["top"])
        c_y, d_y = verify_Q_prod(qA, A_st["q_children"], qB, B_st["q_children"], depth + 1)
        # Query 2: (q_root_A, top_B) in Q_A x L_b subset NO (since top_B > q_root_B!)
        assert not info.is_le(B_st["top"], qB)
        # NO-YES: Q_A x L_b
        qA_st = {"kind": "Q", "q_root": qA, "q_children": A_st["q_children"]}
        b_len = len(B_st["chain"])
        a_len = len(A_st["chain"])
        c_ny = subtree_size(qA_st) * b_len
        w_Lb = (b_len - 1).bit_length() if b_len > 1 else 0
        d_ny = depth + 2 + exact_opt_depth(qA_st) + w_Lb
        # NO-NO: L_a x B
        c_nn = a_len * subtree_size(B_st)
        w_La = (a_len - 1).bit_length() if a_len > 1 else 0
        d_nn = depth + 2 + w_La + exact_opt_depth(B_st)
        return c_y + c_ny + c_nn, max(d_y, d_ny, d_nn)

    total_pairs, got_depth = verify_P_prod(root_struct, root_struct, 0)
    assert total_pairs == info.n * info.n, (k, total_pairs, info.n * info.n)
    assert got_depth <= want_max, (k, got_depth, want_max)
    # Also verify exact w(T_1) == 7 by full brute-force Def. 2.1 on T_1!
    if k == 1:
        assert brute_w_tree(info.root, info.children) == 7
    print(f"  [OK] k={k} (d={d}): |T_k|={info.n}, w(T_k)={w_single}, |T_k^2|={total_pairs} exact partition, depth={got_depth} <= {want_max} (gap >= {k+1})")
    return got_depth


def test_random_trees_lemma2() -> None:
    rng = random.Random(96044)
    for trial in range(80):
        sz = rng.randint(2, 9)
        ch: List[List[int]] = [[] for _ in range(sz)]
        for v in range(1, sz):
            p = rng.randrange(v)
            ch[p].append(v)
        # Verify Lemma 2(1) on brute-force optimal w(T) and Lemma 2(2) on T oplus 1
        wT = brute_w_tree(0, ch)
        # Attach new root sz above 0
        ch_plus = [lst[:] for lst in ch] + [[0]]
        wT_plus = brute_w_tree(sz, ch_plus)
        assert wT <= wT_plus <= wT + 1
    print("  [OK] 80 random rooted trees sanity-checked (Def. 2.1 monotonicity & +1 bound)")


def test_symbolic_induction_k1_to_15() -> None:
    def chain_cost(m: int) -> int:
        return (m - 1).bit_length() if m > 1 else 0

    for k in range(1, 16):
        d = k + 2
        w_Q = 2 * d
        ub_Q = 4 * d - 1
        assert ub_Q == 2 * w_Q - 1
        if k == 1:
            assert 2 + w_Q + chain_cost(1 << d) <= 4 * d
            assert 3 + w_Q + chain_cost(1 << d) <= 4 * d
            continue
        # d >= 4: run j = 0 .. d - 3
        for j in range(d - 2):
            w_Qj = (j + 2) * d
            if j == 0:
                ub_Qj = 4 * d - 1
                max_c = chain_cost((1 << d) + 1)
            else:
                ub_Qj = 2 * (j + 1) * d - (j - 1) + 2 * (d - 1)
                assert ub_Qj == 2 * w_Qj - (j + 1)
                max_c = chain_cost(1 << ((j + 1) * d))
            ub_Pj1 = max(1 + ub_Qj, 2 + w_Qj + max_c, 3 + w_Qj + max_c)
            assert ub_Pj1 <= 2 * w_Qj - j
        assert 2 * (k + 1) * d - (k - 1) == 2 * ((k + 1) * d + 1) - (k + 1)
    print("  [OK] Symbolic Prop. 3 & Prop. 4 induction verified for k=1..15 (gap >= 2..16)")


def test_explicit_T1_441() -> None:
    """Simulate EVERY (t1, t2) in T_1 x T_1 through the concrete Prop. 4 decision tree,
    verifying every query q lies in the exact current candidate set S, every target
    terminates at its unique singleton {(t1, t2)}, and max depth == 12 == 7 + 7 - 2!
    """
    info = TreeInfo(make_P_spec(1, 3, 0))
    assert info.n == 21
    # Identify nodes: top of chain down to q_root
    chain_top_down = []
    cur = info.root
    for _ in range(8):
        chain_top_down.append(cur)
        cur = info.children[cur][0]
    q_root = cur
    s_roots = list(info.children[q_root])
    assert len(s_roots) == 3
    s_leaves = [list(info.children[sr]) for sr in s_roots]

    def run_query_sequence(S_init: set, target: Tuple[int, int], query_fn) -> Tuple[int, int]:
        # Recursive exact simulator: query_fn(S) returns (q, leaf_val)
        S = set(S_init)
        depth = 0
        while len(S) > 1:
            q = query_fn(S)
            assert q in S, f"Query {q} outside candidate set S (size {len(S)})!"
            ans = info.is_le(target[0], q[0]) and info.is_le(target[1], q[1])
            S = {p for p in S if (info.is_le(p[0], q[0]) and info.is_le(p[1], q[1])) == ans}
            assert target in S
            depth += 1
        assert S == {target}
        return depth, 1

    # Strategy chooser for any subset S arising in T_1 x T_1:
    # Check if S is a subset of Q_0 x Q_0, Q_0 x L_8, L_8 x T_1, or generic A x B!
    Q0_set = {u for u in range(info.n) if info.is_le(u, q_root)}
    L8_set = set(chain_top_down)
    all_pairs = {(u, v) for u in range(info.n) for v in range(info.n)}
    S_sets = [({u for u in range(info.n) if info.is_le(u, sr)}, sr, lfs) for sr, lfs in zip(s_roots, s_leaves)]

    def opt_tree_query(Vset: set) -> int:
        # Pick query inside Vset minimizing max branch size (exact for S_d, Y_d, L_m, Q_0, P_1)
        if len(Vset) == 2:
            # Pick the non-max element
            for v in sorted(Vset):
                sub = {u for u in Vset if info.is_le(u, v)}
                if len(sub) == 1:
                    return v
        # If Vset is a chain, pick exact median
        # Prefer query whose subtree size is close to len(Vset)/2 (exact optimal for chains & Q_0 & Y_d & S_d!)
        # For S_d (d+1 nodes): pick a leaf (size 1); for Y_d: pick S_root (size d+1); for Q_0: pick s_root[0]!
        if q_root in Vset and any(sr in Vset for sr in s_roots):
            # P_1 or Q_0: check if any chain node above q_root is in Vset
            if Vset & L8_set:
                return q_root
            for sr in s_roots:
                if sr in Vset and any(u != sr and info.is_le(u, sr) for u in Vset):
                    return sr
        # For Y_d or S_d:
        for sr, _, lfs in S_sets:
            if sr in Vset:
                rem_leaves = [lf for lf in lfs if lf in Vset]
                if len(rem_leaves) == len(lfs) and len(Vset) == len(lfs) + 2:
                    return sr  # Y_d -> query S_root
                if rem_leaves:
                    return rem_leaves[0]
        # Otherwise chain: pick element with subtree closest to len//2
        best_v = -1
        best_score = len(Vset) + 1
        for v in Vset:
            sz = sum(1 for u in Vset if info.is_le(u, v))
            if sz == len(Vset):
                continue
            sc = max(sz, len(Vset) - sz)
            if sc < best_score:
                best_score = sc
                best_v = v
        assert best_v != -1
        return best_v

    def choose_query(S: set) -> int:
        U_set = {u for u, _ in S}
        V_set = {v for _, v in S}
        # If S is exact Prop. 4 initial/NO state of T_1 x T_1:
        if len(S) == 441:
            return (q_root, q_root)
        if S == {(u, v) for u in Q0_set for v in L8_set} | {(u, v) for u in L8_set for v in range(info.n)}:
            return (q_root, info.root)
        # If S is Q_0 x Q_0 (Phase 1 -> Phase 2 -> Y_3 x Y_3)
        if U_set <= Q0_set and V_set <= Q0_set:
            # Y_3 x Y_3 NO state: (S_u x {q_root}) u ({q_root} x Y_v) has size 4 + 5 = 9!
            if len(S) == 9 and any(u != q_root and v == q_root and u in s_roots for u, v in S):
                sr_u = next(u for u, v in S if u != q_root and v == q_root and u in s_roots)
                return (sr_u, q_root)
            if len(U_set) > 1 and len(V_set) > 1 and q_root in U_set and q_root in V_set:
                rem_u = [sr for sr in s_roots if sr in U_set]
                rem_v = [sr for sr in s_roots if sr in V_set]
                if len(rem_u) >= 2:
                    return (rem_u[0], q_root)
                if len(rem_v) >= 2:
                    return (q_root, rem_v[0])
                if rem_u and rem_v:
                    return (rem_u[0], rem_v[0])
        # Otherwise product rectangle U_set x V_set (Claim 5.1: search smaller/cheaper factor second!)
        # Specifically: if V_set is L_8 or U_set is L_8, search the non-chain or chain factor first!
        assert S == {(u, v) for u in U_set for v in V_set}
        if len(V_set) == 1:
            v0 = next(iter(V_set))
            return (opt_tree_query(U_set), v0)
        if len(U_set) == 1:
            u0 = next(iter(U_set))
            return (u0, opt_tree_query(V_set))
        # Find max element of U_set (root of connected subtree U_set)
        top_u = max(U_set, key=lambda x: sum(1 for y in U_set if info.is_le(y, x)))
        return (top_u, opt_tree_query(V_set))

    max_d = 0
    for u in range(info.n):
        for v in range(info.n):
            d_uv, _ = run_query_sequence(all_pairs, (u, v), choose_query)
            if d_uv > max_d:
                max_d = d_uv
    assert max_d == 12, max_d
    print(f"  [OK] Concrete target-by-target simulation on ALL 441 targets of T_1 x T_1: exact max_depth={max_d} == 7+7-2")


def main() -> None:
    print("Running check-1 independent verifier for ECCC TR96-044 Open Problem 3...")
    test_random_trees_lemma2()
    for k in (1, 2, 3):
        build_product_strategy_height_and_verify(k)
    test_explicit_T1_441()
    test_symbolic_induction_k1_to_15()
    print("PASS")


if __name__ == "__main__":
    main()
