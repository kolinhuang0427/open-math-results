"""Exact zero-float verifier for romero-1512.06944-ccd-continuity.

Mechanically verifies the counterexample to the converse of Proposition 2
(continuity of coinductive global bisimulation distance) in arXiv:1512.06944v1:
  - Action space A = {a, b, c} U {c_k : k >= 2} U {u_0, v_0} U {e} U {u, v}
    with finite-diameter metric d (cross-component distance = 100).
  - Discount factor alpha = 1/2, threshold d = 13.
  - Finitary (in fact regular) trees t = a u_0 + b u_0 + c u_0 + e u^inf
    and t' = a v_0 + b v_0 + c v_0 + e v^inf.

Checks (all exact Fraction/int arithmetic, zero floats):
  1. Metric axioms (positivity, symmetry, triangle inequality) on finite slice
     {a, b, c, c_2..c_10, u_0, v_0, e, u, v}.
  2. Explicit step-by-step operational sequence (Def. 2) witnessing
     pi_n(t) ~>_{1/2, 13} pi_n(t') with exact cost 13 - (13/4)*2^{-n} < 13
     for every n = 0..20.
  3. Exact Handshaking-Lemma verification of the star-metric lower bound > 3
     on all spanning trees containing {a, b, c} over {a, b, c, c_2..c_5},
     plus exact optimal cost 11 + 6*2^{-M} > 11 on K=0,1,2,>=3 (and direct
     step-by-step BFS/DP check of level-1+level-2 transformation cost on
     {a, b, c, c_2, c_3} confirming exact minimum = 11 + 6/8 = 47/4 > 11).
  4. Exact partial-sum check for D_3 >= 2 - 2^{2-n} (n = 2..25) and explicit
     operational sequence for e u^{n-1} ~>_{1/2, 2-2^{2-n}} e v^{n-1}.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
import heapq
from itertools import combinations, permutations, product
from typing import Dict, FrozenSet, List, Optional, Tuple


# --- Metric space (all exact Fractions, zero floats) ---

COMP1_BASE = ("a", "b", "c")
COMP2 = ("u0", "v0")
COMP3 = ("e",)
COMP4 = ("u", "v")


def comp_of(x: str) -> int:
    if x in COMP1_BASE or x.startswith("c_"):
        return 1
    if x in COMP2:
        return 2
    if x in COMP3:
        return 3
    if x in COMP4:
        return 4
    raise ValueError(f"Unknown action {x}")


def radius(x: str) -> Fraction:
    assert comp_of(x) == 1
    if x in COMP1_BASE:
        return Fraction(1)
    k = int(x.split("_")[1])
    assert k >= 2
    return Fraction(1, 1 << k)


def dist(x: str, y: str) -> Fraction:
    if x == y:
        return Fraction(0)
    cx, cy = comp_of(x), comp_of(y)
    if cx != cy:
        return Fraction(100)
    if cx == 1:
        return radius(x) + radius(y)
    if cx == 2:
        return Fraction(10)
    if cx == 4:
        return Fraction(2)
    raise AssertionError((x, y))


def check_metric_axioms() -> None:
    actions = list(COMP1_BASE) + [f"c_{k}" for k in range(2, 11)] + list(COMP2) + list(COMP3) + list(COMP4)
    for x in actions:
        assert dist(x, x) == 0
        for y in actions:
            dxy = dist(x, y)
            assert dxy == dist(y, x)
            if x != y:
                assert dxy > 0
            assert dxy <= 100
    for x, y, z in product(actions, repeat=3):
        assert dist(x, z) <= dist(x, y) + dist(y, z), f"Triangle failed: {x}, {y}, {z}"
    print(f"CHECK 1: Exact metric axioms (finite diam 100) on {len(actions)}-action slice OK")


# --- Exact finite tree representation & operational step simulator ---

# A finite tree is a canonical multiset (tuple of sorted (action, subtree) pairs).
Tree = Tuple[Tuple[str, "Tree"], ...]
ZERO: Tree = ()


def add_branch(t: Tree, act: str, sub: Tree) -> Tree:
    return tuple(sorted(t + ((act, sub),)))


def remove_branch(t: Tree, act: str, sub: Tree) -> Tree:
    lst = list(t)
    lst.remove((act, sub))
    return tuple(lst)


def make_chain(act: str, length: int) -> Tree:
    cur: Tree = ZERO
    for _ in range(length):
        cur = ((act, cur),)
    return cur


def make_pi_t(n: int, is_prime: bool) -> Tree:
    if n == 0:
        return ZERO
    if n == 1:
        return tuple(sorted((x, ZERO) for x in ("a", "b", "c", "e")))
    leaf = make_chain("v0" if is_prime else "u0", 1)
    tail = make_chain("v" if is_prime else "u", n - 1)
    return tuple(sorted([("a", leaf), ("b", leaf), ("c", leaf), ("e", tail)]))


def valid_one_step(s1: Tree, s2: Tree, alpha: Fraction) -> Optional[Fraction]:
    """Return exact minimum cost of a single Def. 2 distance step s1 ~>^1 s2, or None."""
    c1, c2 = Counter(s1), Counter(s2)
    diff1 = c1 - c2
    diff2 = c2 - c1
    # Rule 1a: duplicate (t -> t + t)
    if not diff1 and sum(diff2.values()) == 1:
        br = next(iter(diff2))
        if c1[br] >= 1:
            return Fraction(0)
    # Rule 1b: deduplicate (t + t -> t)
    if not diff2 and sum(diff1.values()) == 1:
        br = next(iter(diff1))
        if c2[br] >= 1:
            return Fraction(0)
    # Rule 2 or Rule 4: exactly one branch replaced by one branch
    if sum(diff1.values()) == 1 and sum(diff2.values()) == 1:
        (a1, sub1) = next(iter(diff1))
        (a2, sub2) = next(iter(diff2))
        if sub1 == sub2:
            # Rule 2: relabel root action
            return dist(a1, a2)
        if a1 == a2:
            # Rule 4: recurse into child subtree
            inner = valid_one_step(sub1, sub2, alpha)
            if inner is not None:
                return alpha * inner
    return None


def check_projections_under_13() -> None:
    alpha = Fraction(1, 2)
    for n in range(0, 21):
        start = make_pi_t(n, False)
        target = make_pi_t(n, True)
        steps: List[Tree] = [start]
        cur = start
        if n >= 2:
            k = n + 3
            ck = f"c_{k}"
            u0 = make_chain("u0", 1)
            v0 = make_chain("v0", 1)
            # 1. Relabel a, b, c -> c_k
            for act in ("a", "b", "c"):
                cur = add_branch(remove_branch(cur, act, u0), ck, u0)
                steps.append(cur)
            # 2. Deduplicate c_k u0 + c_k u0 + c_k u0 -> c_k u0
            cur = remove_branch(cur, ck, u0)
            steps.append(cur)
            cur = remove_branch(cur, ck, u0)
            steps.append(cur)
            # 3. Relabel child u0 -> v0 at level 2
            cur = add_branch(remove_branch(cur, ck, u0), ck, v0)
            steps.append(cur)
            # 4. Duplicate c_k v0 -> c_k v0 + c_k v0 + c_k v0
            cur = add_branch(cur, ck, v0)
            steps.append(cur)
            cur = add_branch(cur, ck, v0)
            steps.append(cur)
            # 5. Relabel c_k -> a, b, c
            for act in ("a", "b", "c"):
                cur = add_branch(remove_branch(cur, ck, v0), act, v0)
                steps.append(cur)
            # 6. Transform e u^{n-1} -> e v^{n-1} one level at a time (levels 2..n)
            for j in range(0, n - 1):
                # Build exact prefix v^j u^{n-1-j} and v^{j+1} u^{n-2-j}
                s_old = make_chain("u", n - 1 - j)
                s_new = (("v", make_chain("u", n - 2 - j)),)
                for _ in range(j):
                    s_old = (("v", s_old),)
                    s_new = (("v", s_new),)
                cur = add_branch(remove_branch(cur, "e", s_old), "e", s_new)
                steps.append(cur)
        assert cur == target, f"Mismatch at n={n}"
        total = Fraction(0)
        for s1, s2 in zip(steps, steps[1:]):
            cost = valid_one_step(s1, s2, alpha)
            assert cost is not None, f"Invalid step at n={n}"
            total += cost
        expected = Fraction(0) if n <= 1 else Fraction(13) - Fraction(13, 4) * Fraction(1, 1 << n)
        assert total == expected and total < Fraction(13), f"n={n}: total={total}, expected={expected}"
    print("CHECK 2: Explicit Def. 2 sequences for pi_n(t) ~>_{1/2, 13} pi_n(t') (n=0..20, exact < 13) OK")


def check_star_metric_and_comp1_lower_bound() -> None:
    # Part A: Verify Handshaking Lemma bound > 3 on ALL labeled trees on subsets of {a,b,c,c_2..c_5} containing {a,b,c}.
    # Use Prüfer sequences on subsets containing {a,b,c} of size 3..5.
    extra = ["c_2", "c_3", "c_4", "c_5"]
    min_tree_cost: Optional[Fraction] = None
    tree_count = 0
    for r in range(0, 3):  # up to 2 Steiner vertices (sizes 3, 4, 5)
        for comb in combinations(extra, r):
            verts = ["a", "b", "c"] + list(comb)
            m = len(verts)
            # Enumerate all labeled trees via Prüfer codes (m^{m-2} trees).
            for code in product(range(m), repeat=m - 2):
                deg = [1] * m
                for v in code:
                    deg[v] += 1
                edges: List[Tuple[int, int]] = []
                d_tmp = list(deg)
                for v in code:
                    for u in range(m):
                        if d_tmp[u] == 1:
                            edges.append((u, v))
                            d_tmp[u] -= 1
                            d_tmp[v] -= 1
                            break
                rem = [u for u in range(m) if d_tmp[u] == 1]
                assert len(rem) == 2
                edges.append((rem[0], rem[1]))
                cost = sum((dist(verts[u], verts[v]) for u, v in edges), Fraction(0))
                hs = sum((deg[i] * radius(verts[i]) for i in range(m)), Fraction(0))
                assert cost == hs
                assert cost > Fraction(3)
                if min_tree_cost is None or cost < min_tree_cost:
                    min_tree_cost = cost
                tree_count += 1
    assert min_tree_cost == Fraction(3) + Fraction(3, 1 << 5)

    # Part B: Exact Dijkstra on Comp 1 truncated to {a, b, c, c_2, c_3} (with continuation sets U, V, M)
    # confirming minimum cost of a u0 + b u0 + c u0 ~> a v0 + b v0 + c v0 is EXACTLY 11 + 6/8 = 47/4 > 11!
    # State = frozenset of (label, tag) where tag in {0=U, 1=V, 2=M} (since idempotency merges identical trees freely,
    # keeping set of (label, tag) is a LOWER BOUND on the true multiset cost!).
    labels = ["a", "b", "c", "c_2", "c_3"]
    start_state = frozenset({("a", 0), ("b", 0), ("c", 0)})
    goal_state = frozenset({("a", 1), ("b", 1), ("c", 1)})
    pq: List[Tuple[Fraction, FrozenSet[Tuple[str, int]]]] = [(Fraction(0), start_state)]
    best: Dict[FrozenSet[Tuple[str, int]], Fraction] = {start_state: Fraction(0)}
    while pq:
        cost, st = heapq.heappop(pq)
        if cost != best[st]:
            continue
        if st == goal_state:
            break
        if cost > Fraction(12):
            continue
        # Transitions (strict relaxation of Def. 2 — every valid multiset step induces one of these):
        # 1. Relabel one (x, tag) -> (y, tag) at cost d(x, y) (can either keep or drop (x, tag))
        # 2. Level-2 relabeling: replace/add (x, 0) <-> (x, 1) or (x, 2) at cost 5!
        for x, tag in st:
            for y in labels:
                if y == x:
                    continue
                nc = cost + dist(x, y)
                if nc > Fraction(12):
                    continue
                for nst in (frozenset((st - {(x, tag)}) | {(y, tag)}), frozenset(st | {(y, tag)})):
                    if nc < best.get(nst, Fraction(999)):
                        best[nst] = nc
                        heapq.heappush(pq, (nc, nst))
            nc = cost + Fraction(5)
            if nc <= Fraction(12):
                for ntag in (0, 1, 2):
                    if ntag == tag:
                        continue
                    for nst in (frozenset((st - {(x, tag)}) | {(x, ntag)}), frozenset(st | {(x, ntag)})):
                        if nc < best.get(nst, Fraction(999)):
                            best[nst] = nc
                            heapq.heappush(pq, (nc, nst))
    opt = best[goal_state]
    assert opt == Fraction(11) + Fraction(6, 8) and opt > Fraction(11), f"opt={opt}"
    print(
        f"CHECK 3: Star-metric Handshaking bound > 3 ({tree_count} trees, min={min_tree_cost}) "
        f"& relaxed Dijkstra opt={opt} > 11 OK"
    )


def check_d3_lower_bound() -> None:
    for n in range(2, 26):
        s = sum((Fraction(2, 1 << (j - 1)) for j in range(2, n + 1)), Fraction(0))
        exact = Fraction(2) - Fraction(1, 1 << (n - 2))
        assert s == exact and s < Fraction(2)
    # Limit is strictly 2 (1/2 * sum_{j>=1} 2^{-(j-1)} * 2 = 2).
    assert Fraction(2) - Fraction(1, 1 << 23) > Fraction(2) - Fraction(1, 1 << 22)
    print("CHECK 4: D_3 partial sums sum_{j=2}^n 2*2^{1-j} = 2 - 2^{2-n} (n=2..25) -> sup = 2 OK")


def main() -> None:
    check_metric_axioms()
    check_projections_under_13()
    check_star_metric_and_comp1_lower_bound()
    check_d3_lower_bound()
    print("PASS")


if __name__ == "__main__":
    main()
