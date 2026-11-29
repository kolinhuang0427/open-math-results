#!/usr/bin/env python3
"""Exact binary computation-tree verification for hemaspaandra-cs9910006-unnormalized-selfpath.

Verifies Theorem 1 (SelfPath_unnorm = P^{#P}) using explicit binary tree nodes
(internal Branch(left, right) and Leaf('A'|'R')), pure integer arithmetic (zero floats,
zero true divisions), and DFS lexicographical leaf-index execution.
"""

import ast
from itertools import product
import os
import random


class Leaf:
    __slots__ = ("label",)

    def __init__(self, label: str):
        assert label in ("A", "R")
        self.label = label


class Branch:
    __slots__ = ("left", "right")

    def __init__(self, left, right):
        self.left = left
        self.right = right


def complete_binary_tree(depth: int, label: str):
    node = Leaf(label)
    for _ in range(depth):
        node = Branch(node, node)
    return node


def build_fixed_tree(C: int, label: str):
    """Build exact binary tree T_fixed(C, label) with C >= 1 leaves."""
    assert C >= 1
    exps = []
    bit = 0
    tmp = C
    while tmp > 0:
        if tmp & 1:
            exps.append(bit)
        tmp >>= 1
        bit += 1
    node = complete_binary_tree(exps[-1], label)
    for a in reversed(exps[:-1]):
        node = Branch(complete_binary_tree(a, label), node)
    return node


def build_branch_tree(children):
    """Arrange len(children) == 2^m subtrees into an exact depth-m binary tree."""
    n = len(children)
    assert n >= 1 and (n & (n - 1)) == 0
    layer = list(children)
    while len(layer) > 1:
        layer = [Branch(layer[i], layer[i + 1]) for i in range(0, len(layer), 2)]
    return layer[0]


def tree_stats(root):
    """Iterative memoized post-order count of (total_leaves, acc_leaves, max_depth)."""
    stack = [(root, False)]
    res = {}
    while stack:
        node, visited = stack.pop()
        nid = id(node)
        if nid in res:
            continue
        if isinstance(node, Leaf):
            res[nid] = (1, 1 if node.label == "A" else 0, 0)
        elif not visited:
            stack.append((node, True))
            stack.append((node.right, False))
            stack.append((node.left, False))
        else:
            nl, al, dl = res[id(node.left)]
            nr, ar, dr = res[id(node.right)]
            res[nid] = (nl + nr, al + ar, 1 + (dl if dl >= dr else dr))
    return res[id(root)]


def kth_leaf_dfs(root, k: int) -> str:
    """1-indexed lexicographic k-th leaf of a binary tree via iterative DFS."""
    assert k >= 1
    rem = k
    node = root
    while isinstance(node, Branch):
        nl, _, _ = tree_stats(node.left)
        if rem <= nl:
            node = node.left
        else:
            rem -= nl
            node = node.right
    assert rem == 1
    return node.label


def simulate_upper_bound_binary_search(root) -> int:
    """Exact Section 2 P^{#P} binary search simulation (counts queries & returns 0/1)."""
    _, acc_total, _ = tree_stats(root)
    if acc_total == 0:
        return 0
    r = acc_total
    node = root
    queries = 1  # initial #acc_M(x) query
    while isinstance(node, Branch):
        nl, _, _ = tree_stats(node.left)
        queries += 1
        if r <= nl:
            node = node.left
        else:
            r -= nl
            node = node.right
    assert r == 1
    return 1 if node.label == "A" else 0


def suite1_fixed_and_additive_subtractive_gadgets():
    print("Suite 1: Exact T_fixed(C) (C=1..128) and P_+/P_- leaf-count gadgets")
    for C in range(1, 129):
        tA = build_fixed_tree(C, "A")
        nA, aA, dA = tree_stats(tA)
        assert nA == C and aA == C and dA <= 2 * (C.bit_length() - 1) + 1
        tR = build_fixed_tree(C, "R")
        nR, aR, _ = tree_stats(tR)
        assert nR == C and aR == 0

    rng = random.Random(20261129)
    for m_pad in [1, 2, 3]:
        m0 = m_pad + 1
        S = 4
        for _ in range(25):
            arr = [rng.randint(0, 1) for _ in range(1 << m_pad)]
            g_val = 1 + sum(arr)
            # P_+ children
            p_plus_leaves = [
                build_fixed_tree(2 + arr[w] + (1 if w == 0 else 0), "R")
                for w in range(1 << m_pad)
            ]
            copies_plus = [build_branch_tree(p_plus_leaves) for _ in range(S)]
            p_plus = build_branch_tree(copies_plus)
            np, ap, _ = tree_stats(p_plus)
            assert np == S * ((1 << m0) + g_val) and ap == 0

            # P_- children
            p_minus_leaves = [
                build_fixed_tree(6 - arr[w] - (1 if w == 0 else 0), "R")
                for w in range(1 << m_pad)
            ]
            copies_minus = [build_branch_tree(p_minus_leaves) for _ in range(S)]
            p_minus = build_branch_tree(copies_minus)
            nm, am, _ = tree_stats(p_minus)
            assert nm == S * (3 * (1 << m0) - g_val) and am == 0
    print("  T_fixed(1..128) & P_+/P_- gadgets for m_pad in {1,2,3}: PASS")


def build_simulating_nptm_tree(d: int, m_pad: int, H_tab, D_tab):
    """Construct the exact binary computation tree M(x) of Section 3."""
    m0 = m_pad + 1
    m = m0 + 2
    M = 1 << m
    H_max = 1 << m_pad

    e = {d + 1: 1}
    N_prime = {d + 1: 2}
    S = {}
    for i in range(d, 0, -1):
        S[i] = N_prime[i + 1]
        if i >= 2:
            N_prime[i] = 2 * M * N_prime[i + 1]
            e[i] = 1 + m + e[i + 1]
        else:
            N_prime[i] = M * N_prime[i + 1]
            e[i] = m + e[i + 1]

    const_shift = {d: 0}
    for i in range(d - 1, 0, -1):
        if i % 2 == 1:
            const_shift[i] = M * N_prime[i + 2] + const_shift[i + 1]
        else:
            const_shift[i] = const_shift[i + 1]

    # Verify C_i < N'_{i+1} invariant
    for i in range(1, d + 1):
        assert 0 <= const_shift[i] < N_prime[i + 1]

    def is_valid(tup):
        return all(1 <= v <= H_max + 1 for v in tup)

    def make_P_plus(e_next: int, i: int, tup):
        if not is_valid(tup):
            sub = complete_binary_tree(m0, "R")
        else:
            arr = H_tab[i][tuple(v - 1 for v in tup)]
            children = [
                build_fixed_tree(2 + arr[w] + (1 if w == 0 else 0), "R")
                for w in range(1 << m_pad)
            ]
            sub = build_branch_tree(children)
        # S_i = 2^{e_next} copies
        node = sub
        for _ in range(e_next):
            node = Branch(node, node)
        return node

    def make_P_minus(e_next: int, i: int, tup):
        if not is_valid(tup):
            children = [build_fixed_tree(6, "R") for _ in range(1 << m_pad)]
        else:
            arr = H_tab[i][tuple(v - 1 for v in tup)]
            children = [
                build_fixed_tree(6 - arr[w] - (1 if w == 0 else 0), "R")
                for w in range(1 << m_pad)
            ]
        sub = build_branch_tree(children)
        node = sub
        for _ in range(e_next):
            node = Branch(node, node)
        return node

    def make_T(i: int, tup):
        if i == d + 1:
            bit = D_tab[tuple(v - 1 for v in tup)] if is_valid(tup) else 0
            return Branch(Leaf("A"), Leaf("R")) if bit == 1 else Branch(Leaf("R"), Leaf("A"))

        odd = (i % 2 == 1)
        if odd:
            core_children = [make_T(i + 1, tup + (w,)) for w in range(M)]
        else:
            core_children = [make_T(i + 1, tup + (M - r,)) for r in range(M)]
        core = build_branch_tree(core_children)
        if i == 1:
            return core
        if odd:
            tup_prev = tup[:-1] + (tup[-1] - 1,)
            pad = Branch(make_P_plus(e[i + 1], i, tup), make_P_minus(e[i + 1], i, tup_prev))
        else:
            tup_next = tup[:-1] + (tup[-1] + 1,)
            pad = Branch(make_P_plus(e[i + 1], i, tup_next), make_P_minus(e[i + 1], i, tup))
        return Branch(core, pad)

    T1 = make_T(1, ())
    B_shift = (1 << m_pad) * N_prime[2]
    L0 = (M ** d) + B_shift
    T_left = build_fixed_tree(L0, "R")

    arr1 = H_tab[1][()]
    right_part0_children = [
        complete_binary_tree(e[2] + (1 if arr1[w] == 1 else 0), "A")
        for w in range(1 << m_pad)
    ]
    T_right_0 = build_branch_tree(right_part0_children)
    T_right_1 = build_fixed_tree(N_prime[2] + const_shift[1] + 1, "A")
    T_right = Branch(T_right_0, T_right_1)

    root = Branch(T_left, Branch(T1, T_right))
    return root, N_prime, const_shift


def suite2_end_to_end_selfpath_trees():
    print("Suite 2: End-to-end binary tree simulation of adaptive P^{#P} machines")
    rng = random.Random(20261130)

    # d=2, m_pad=1 (M=16)
    for d, m_pad, trials in [(2, 1, 80), (3, 1, 25)]:
        H_max = 1 << m_pad
        M = 1 << (m_pad + 3)
        for trial in range(trials):
            H_tab = {i: {} for i in range(1, d + 1)}
            for i in range(1, d + 1):
                for tup in product(range(H_max + 1), repeat=i - 1):
                    # Include extremal all-0 and all-1 vectors frequently
                    if trial % 4 == 0:
                        arr = [0] * (1 << m_pad)
                    elif trial % 4 == 1:
                        arr = [1] * (1 << m_pad)
                    else:
                        arr = [rng.randint(0, 1) for _ in range(1 << m_pad)]
                    H_tab[i][tup] = arr
            D_tab = {tup: rng.randint(0, 1) for tup in product(range(H_max + 1), repeat=d)}

            # Ground truth adaptive execution
            cur = ()
            for i in range(1, d + 1):
                cur = cur + (sum(H_tab[i][cur]),)
            truth = D_tab[cur]

            root, N_prime, const_shift = build_simulating_nptm_tree(d, m_pad, H_tab, D_tab)
            n_tot, acc_tot, depth = tree_stats(root)
            assert acc_tot > 0 and acc_tot <= n_tot
            # Check Lemma 1 A(T1) == M^d
            _, acc_T1, _ = tree_stats(root.right.left)
            assert acc_T1 == M ** d

            # DFS k-th leaf check and Section 2 binary search check
            leaf_label = kth_leaf_dfs(root, acc_tot)
            got = 1 if leaf_label == "A" else 0
            assert got == truth, f"d={d} trial={trial}: got={got}, truth={truth}"
            ub_got = simulate_upper_bound_binary_search(root)
            assert ub_got == truth
        print(f"  d={d}, m_pad={m_pad} (M={M}): {trials}/{trials} binary trees verified (exact DFS + Sec 2 search): PASS")


def suite3_ast_exactness_audit():
    with open(os.path.abspath(__file__), "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    floats = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    truedivs = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Div)]
    assert not floats, f"Float literals found at lines {floats}"
    assert not truedivs, f"True-division nodes found at lines {truedivs}"
    print("Suite 3: AST exactness check (floats=[], truedivs=[]): PASS")


def main():
    suite1_fixed_and_additive_subtractive_gadgets()
    suite2_end_to_end_selfpath_trees()
    suite3_ast_exactness_audit()
    print("PASS")


if __name__ == "__main__":
    main()
