#!/usr/bin/env python3
"""Standalone exact-arithmetic verification for PROOF.md (Statement (S) in arXiv:cs/9809002v1).

Uses ONLY Python `int` and `fractions.Fraction` (zero floating-point operations,
zero float literals, zero `/` division operators). Prints `PASS` on its final line.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
import math
import time


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1, Section 2.1 (pi_2, pi_4), and Lemmas 2-4 (T(A) encoding)
# ---------------------------------------------------------------------------

def eval_poly(coeffs: tuple[int, ...], n: int) -> int:
    """Evaluate sum_l coeffs[l] * n^l using exact integer arithmetic."""
    acc = 0
    power = 1
    for a in coeffs:
        acc += a * power
        power *= n
    return acc


def verify_lemma1() -> None:
    """Verify Lemma 1: for any 3 polynomials p1, p2, p3, c = max(d + S, 1) gives
    p(n) = n^c + c dominating max(p1, p2, p3), >= n+1, and strictly increasing."""
    test_triples = [
        ((0,), (1,), (2,)),
        ((3, 2, 1), (0, 0, 0, 1), (5, 1)),
        ((2, 0, 3), (1, 4, 0, 2), (7,)),
        ((0, 0, 0, 0, 1), (10, 5), (3, 2, 1)),
    ]
    for p1, p2, p3 in test_triples:
        d = max(len(p1) - 1, len(p2) - 1, len(p3) - 1)
        S = max(sum(p1), sum(p2), sum(p3))
        c = max(d + S, 1)
        prev = -1
        for n in range(0, 25):
            pn = (n ** c) + c
            mval = max(eval_poly(p1, n), eval_poly(p2, n), eval_poly(p3, n))
            assert pn >= mval, f"Lemma 1 domination failed at n={n}: {pn} < {mval}"
            assert pn >= n + 1, f"Lemma 1 n+1 failed at n={n}: {pn} < {n+1}"
            assert pn > prev, f"Lemma 1 strict monotonicity failed at n={n}"
            prev = pn


def pi2(a: int, b: int) -> int:
    assert a >= 1 and b >= 1
    return ((a + b - 2) * (a + b - 1)) // 2 + a


def inv_pi2(m: int) -> tuple[int, int]:
    assert m >= 1
    t = (math.isqrt(8 * m - 7) - 1) // 2
    a = m - (t * (t + 1)) // 2
    b = (t + 2) - a
    return a, b


def pi4(i: int, r: int, q: int, j: int) -> int:
    return pi2(pi2(pi2(i, r), q), j)


def inv_pi4(m: int) -> tuple[int, int, int, int]:
    xy, j = inv_pi2(m)
    x, q = inv_pi2(xy)
    i, r = inv_pi2(x)
    return i, r, q, j


def to_bin_str(v: int) -> str:
    assert v >= 0
    return "0" if v == 0 else format(v, "b")


def simulate_T_up_to(A: frozenset[str], max_L: int) -> dict[int, set[str]]:
    """Inductively build T(A)^{=L} for L = 0..max_L under the toy enumeration:
    - M_1^E(1^n, y): accepts iff y in A (queries 0y in E, takes |y|+1 = q+1 steps)
    - M_2^E(1^n, y): accepts iff y in A and y.count('1') % 2 == 0 (takes q+1 steps)
    - M_i^E (i >= 3): rejects in 1 step.
    Returns dict mapping length L -> set of strings in T(A)^{=L}.
    """
    T_by_len: dict[int, set[str]] = {0: set(), 1: set()}
    for L in range(2, max_L + 1):
        m = L - 1
        i, r, q, j = inv_pi4(m)
        if q >= j:
            T_by_len[L] = set()
            continue
        # Only queries of length <= j - 1 <= m - 1 = L - 2 can happen;
        # for E = A (+) T, 0y has length |y| + 1, so |y| <= L - 3.
        # In M_1 / M_2, query 0y has length q + 1 <= j - 1 when q + 1 < j.
        steps_budget = j - 1
        if i == 1 and q + 1 <= steps_budget:
            v_m = sum(1 for bits in range(1 << q) if format(bits, f"0{q}b") in A)
        elif i == 2 and q + 1 <= steps_budget:
            v_m = sum(
                1
                for bits in range(1 << q)
                if (s := format(bits, f"0{q}b")) in A and s.count("1") % 2 == 0
            )
        else:
            v_m = 0
        bstr = to_bin_str(v_m)
        Lm = len(bstr)
        assert 1 <= Lm <= q + 1 <= j <= m
        layer = {("1" * k) + ("0" * (m - k)) + bstr[k - 1] for k in range(1, Lm + 1)}
        assert all(len(s) == L for s in layer)
        T_by_len[L] = layer
    return T_by_len


def verify_suite_1() -> dict[str, int]:
    verify_lemma1()

    # Check pi2 bijectivity and >= max
    for a in range(1, 51):
        for b in range(1, 51):
            m = pi2(a, b)
            assert m >= max(a, b)
            assert inv_pi2(m) == (a, b)
    for m in range(1, 2501):
        a, b = inv_pi2(m)
        assert a >= 1 and b >= 1 and pi2(a, b) == m

    # Check pi4 bijectivity and >= max
    for i in range(1, 6):
        for r in range(1, 6):
            for q in range(1, 6):
                for j in range(1, 6):
                    m = pi4(i, r, q, j)
                    assert m >= max(i, r, q, j) >= j
                    assert inv_pi4(m) == (i, r, q, j)
    for m in range(1, 2501):
        i, r, q, j = inv_pi4(m)
        assert pi4(i, r, q, j) == m

    # Check T(A) encoding injectivity & length m+1 for m = 1..20
    for m in range(1, 21):
        seen: set[str] = set()
        for k in range(1, m + 1):
            for b in ("0", "1"):
                s = ("1" * k) + ("0" * (m - k)) + b
                assert len(s) == m + 1
                assert s not in seen
                seen.add(s)
        assert len(seen) == 2 * m

    # Check Lemma 2 (prefix invariance) and Lemma 3 (sparsity & config count)
    # Enumerate all 2^7 = 128 subsets of Sigma^{<= 2}, paired with distinct high-length suffixes
    universe_le2 = ["", "0", "1", "00", "01", "10", "11"]
    high_suffixes = [frozenset(), frozenset(["000", "111", "0101"])]
    max_L_pref = 16
    configs_by_L: dict[int, set[frozenset[str]]] = {L: set() for L in range(1, max_L_pref + 1)}

    for mask in range(1 << len(universe_le2)):
        base_A = {universe_le2[idx] for idx in range(len(universe_le2)) if (mask >> idx) & 1}
        T_list = [simulate_T_up_to(frozenset(base_A | ext), max_L_pref) for ext in high_suffixes]
        # Verify sparsity and prefix invariance across extensions differing on length >= 3
        for L in range(1, max_L_pref + 1):
            cum0 = frozenset().union(*(T_list[0][ell] for ell in range(L + 1)))
            cum1 = frozenset().union(*(T_list[1][ell] for ell in range(L + 1)))
            assert len(cum0) <= (L * (L - 1)) // 2
            assert len(cum1) <= (L * (L - 1)) // 2
            if L <= 5:
                # L - 3 <= 2, so A^{<= L-3} agrees identically for ext0 and ext1
                assert cum0 == cum1, f"Lemma 2 prefix invariance failed at L={L}"
            configs_by_L[L].add(cum0)
            configs_by_L[L].add(cum1)

    for L in range(1, max_L_pref + 1):
        assert len(configs_by_L[L]) <= (1 << ((L * (L - 1)) // 2))

    # Check Lemma 4 census recovery from E(A) = A (+) T(A) for n=1 (m=pi4(1,2,1,3)=13)
    # Wait: M_1 needs q+1 <= j-1 => j >= q+2. For n=1 (q=1): j=3 -> m = pi4(1,2,1,3) = 13.
    # For n=2 (q=2): j=4 -> m = pi4(1,3,2,4) = 150.
    m_n1 = pi4(1, 2, 1, 3)
    assert m_n1 == 13
    for mask in range(1 << 2):
        A1 = frozenset(format(idx, "01b") for idx in range(2) if (mask >> idx) & 1)
        T1 = simulate_T_up_to(A1, m_n1 + 1)
        T_all = frozenset().union(*T1.values())
        E = {f"0{x}" for x in A1} | {f"1{y}" for y in T_all}
        # Reconstruct bin(census_A(1^1)) by querying 1 . 1^k 0^{m-k} b in E for k=1..n+1
        bits: list[str] = []
        for k in range(1, 1 + 2):
            in0 = ("1" + ("1" * k) + ("0" * (m_n1 - k)) + "0") in E
            in1 = ("1" + ("1" * k) + ("0" * (m_n1 - k)) + "1") in E
            assert not (in0 and in1)
            if in0:
                bits.append("0")
            elif in1:
                bits.append("1")
            else:
                break
        recovered = int("".join(bits), 2)
        assert recovered == len(A1)

    m_n2 = pi4(1, 3, 2, 4)
    for mask in range(1 << 4):
        A2 = frozenset(format(idx, "02b") for idx in range(4) if (mask >> idx) & 1)
        T2 = simulate_T_up_to(A2, m_n2 + 1)
        T_all = frozenset().union(*T2.values())
        E = {f"0{x}" for x in A2} | {f"1{y}" for y in T_all}
        bits = []
        for k in range(1, 2 + 2):
            in0 = ("1" + ("1" * k) + ("0" * (m_n2 - k)) + "0") in E
            in1 = ("1" + ("1" * k) + ("0" * (m_n2 - k)) + "1") in E
            assert not (in0 and in1)
            if in0:
                bits.append("0")
            elif in1:
                bits.append("1")
            else:
                break
        recovered = int("".join(bits), 2)
        assert recovered == len(A2)

    return {"m_n1": m_n1, "m_n2": m_n2, "max_L_pref": max_L_pref}


# ---------------------------------------------------------------------------
# Decision tree representation & exact Theorem 5 verifier (Suite 2)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Leaf:
    val: int


@dataclass(frozen=True)
class Branch:
    var: int
    zero: Leaf | Branch
    one: Leaf | Branch


Tree = Leaf | Branch


def tree_depth(tree: Tree) -> int:
    if isinstance(tree, Leaf):
        return 0
    return 1 + max(tree_depth(tree.zero), tree_depth(tree.one))


def eval_tree(tree: Tree, x: tuple[int, ...]) -> int:
    cur = tree
    while isinstance(cur, Branch):
        cur = cur.zero if x[cur.var] == 0 else cur.one
    return cur.val


def collect_leaves(tree: Tree) -> set[int]:
    if isinstance(tree, Leaf):
        return {tree.val}
    return collect_leaves(tree.zero) | collect_leaves(tree.one)


def simplify_tree(tree: Tree, fixed: dict[int, int] | None = None) -> Tree:
    """Eliminate repeated queries to the same variable along any root-to-leaf path."""
    if fixed is None:
        fixed = {}
    if isinstance(tree, Leaf):
        return tree
    if tree.var in fixed:
        sub = tree.zero if fixed[tree.var] == 0 else tree.one
        return simplify_tree(sub, fixed)
    fixed[tree.var] = 0
    z = simplify_tree(tree.zero, fixed)
    fixed[tree.var] = 1
    o = simplify_tree(tree.one, fixed)
    del fixed[tree.var]
    return Branch(tree.var, z, o)


def restrict_tree(tree: Tree, v_set: frozenset[int], x_out: dict[int, int]) -> Tree:
    """Contract nodes outside v_set using x_out, keeping at most one query per v in v_set per path."""
    def _rec(node: Tree, seen_v: dict[int, int]) -> Tree:
        if isinstance(node, Leaf):
            return node
        if node.var not in v_set:
            sub = node.zero if x_out[node.var] == 0 else node.one
            return _rec(sub, seen_v)
        if node.var in seen_v:
            sub = node.zero if seen_v[node.var] == 0 else node.one
            return _rec(sub, seen_v)
        seen_v[node.var] = 0
        z = _rec(node.zero, seen_v)
        seen_v[node.var] = 1
        o = _rec(node.one, seen_v)
        del seen_v[node.var]
        return Branch(node.var, z, o)

    return _rec(tree, {})


def parse_le1_restricted(rtree: Tree) -> tuple[str, int, int, int] | None:
    """Check whether every root-to-leaf path of rtree queries <= 1 coordinate in V."""
    if isinstance(rtree, Leaf):
        return ("const", -1, rtree.val, rtree.val)
    if isinstance(rtree.zero, Leaf) and isinstance(rtree.one, Leaf):
        return ("var", rtree.var, rtree.zero.val, rtree.one.val)
    return None


def check_theorem5(
    name: str,
    N: int,
    W: int,
    D: int,
    trees: list[Tree],
    m_values: list[int],
    require_nonzero_failures: bool = False,
) -> dict[str, object]:
    """Exact verification of Theorem 5 Claims A & B (with PROOF.md's exact tighter
    bound 3*D^2*m^2/N, <= 1/3 when m_thm >= 1, and |G| <= (3/2)*2^{N-m_thm})."""
    assert N >= 1
    assert 0 <= W <= N
    assert D >= 0
    assert len(trees) == W

    clean_trees = [simplify_tree(t) for t in trees]
    for t in clean_trees:
        assert tree_depth(t) <= D
        assert all(0 <= z < N for z in collect_leaves(t))

    G: list[tuple[int, ...]] = []
    for ones in combinations(range(N), W):
        vec = [0] * N
        for idx in ones:
            vec[idx] = 1
        x = tuple(vec)
        if {eval_tree(t, x) for t in clean_trees} == set(ones):
            G.append(x)

    tot_not_e1 = 0
    tot_e1_not_e2 = 0
    tot_e1_not_e3 = 0
    stats_by_m: dict[int, dict[str, object]] = {}

    for m in m_values:
        assert 1 <= m <= N
        V_list = list(combinations(range(N), m))
        num_V = len(V_list)

        if N == 1:
            bound_e1 = Fraction(0)
            bound_e2 = Fraction(0)
            bound_e3 = Fraction(0)
        else:
            bound_e1 = Fraction(3 * W * D * max(0, D - 1) * m * (m - 1), 2 * N * (N - 1))
            bound_e2 = Fraction(2 * W * D * m * (m - 1), N * (N - 1))
            bound_e3 = Fraction(W * D * D * m * (m - 1), N * (N - 1))
        # Exact tighter total bound from PROOF.md Section 3 (Claim A, L178): 3*D^2*m^2 / N
        bound_total = Fraction(3 * D * D * m * m, N)

        per_x_counts = [[0, 0, 0, 0] for _ in range(len(G))]
        max_p_not_e1 = Fraction(0)
        max_p_e1_not_e2 = Fraction(0)
        max_p_e1_not_e3 = Fraction(0)
        max_p_fail = Fraction(0)

        for v_tuple in V_list:
            v_set = frozenset(v_tuple)
            out_indices = [i for i in range(N) if i not in v_set]
            fibers: dict[tuple[int, ...], list[int]] = defaultdict(list)
            for x_idx, x in enumerate(G):
                fibers[tuple(x[i] for i in out_indices)].append(x_idx)

            for x_out_key, x_indices in fibers.items():
                x_out_map = {out_indices[i]: x_out_key[i] for i in range(len(out_indices))}
                e1_holds = True
                S_v_0: dict[int, set[int]] = {v: set() for v in v_tuple}
                S_v_1: dict[int, set[int]] = {v: set() for v in v_tuple}

                for k, t in enumerate(clean_trees):
                    rt = restrict_tree(t, v_set, x_out_map)
                    info = parse_le1_restricted(rt)
                    if info is None:
                        e1_holds = False
                        break
                    kind, var, val0, val1 = info
                    if kind == "var":
                        S_v_0[var].add(val0)
                        S_v_1[var].add(val1)

                if not e1_holds:
                    for x_idx in x_indices:
                        per_x_counts[x_idx][0] += 1
                        per_x_counts[x_idx][3] += 1
                        tot_not_e1 += 1
                    continue

                allowed_out = set(out_indices)
                e2_holds = all(
                    S_v_0[v].issubset(allowed_out | {v}) and S_v_1[v].issubset(allowed_out | {v})
                    for v in v_tuple
                )

                any_isolated = False
                for x_idx in x_indices:
                    x = G[x_idx]
                    if not e2_holds:
                        per_x_counts[x_idx][1] += 1
                        tot_e1_not_e2 += 1

                    e3_holds = True
                    for v in v_tuple:
                        if x[v] == 0 and S_v_0[v]:
                            for u in v_tuple:
                                if u == v:
                                    continue
                                su_flip = S_v_1[u] if x[u] == 0 else S_v_0[u]
                                if not S_v_0[v].isdisjoint(su_flip):
                                    e3_holds = False
                                    break
                        if not e3_holds:
                            break

                    if not e3_holds:
                        per_x_counts[x_idx][2] += 1
                        tot_e1_not_e3 += 1

                    if e2_holds and e3_holds:
                        any_isolated = True
                    else:
                        per_x_counts[x_idx][3] += 1

                if any_isolated:
                    assert len(x_indices) == 1, f"{name} (m={m}): Claim B violated"

        for c_e1, c_e2, c_e3, c_tot in per_x_counts:
            p1 = Fraction(c_e1, num_V)
            p2 = Fraction(c_e2, num_V)
            p3 = Fraction(c_e3, num_V)
            pt = Fraction(c_tot, num_V)
            assert p1 <= bound_e1
            assert p2 <= bound_e2
            assert p3 <= bound_e3
            assert pt <= bound_total
            if D >= 1 and m == math.isqrt(N) // (3 * D):
                assert pt <= Fraction(1, 3)
            if p1 > max_p_not_e1:
                max_p_not_e1 = p1
            if p2 > max_p_e1_not_e2:
                max_p_e1_not_e2 = p2
            if p3 > max_p_e1_not_e3:
                max_p_e1_not_e3 = p3
            if pt > max_p_fail:
                max_p_fail = pt

        stats_by_m[m] = {
            "max_p_not_e1": max_p_not_e1,
            "bound_e1": bound_e1,
            "max_p_e1_not_e2": max_p_e1_not_e2,
            "bound_e2": bound_e2,
            "max_p_e1_not_e3": max_p_e1_not_e3,
            "bound_e3": bound_e3,
            "max_p_fail": max_p_fail,
            "bound_total": bound_total,
        }

    if require_nonzero_failures:
        assert tot_not_e1 > 0 and tot_e1_not_e2 > 0 and tot_e1_not_e3 > 0

    if D >= 1:
        m_thm = math.isqrt(N) // (3 * D)
        if m_thm >= 1:
            assert 2 * len(G) <= 3 * (1 << (N - m_thm))
            assert len(G) < (1 << (N - m_thm + 1))
        else:
            assert len(G) <= (1 << N) < (1 << (N + 1))
    else:
        m_thm = N
        assert len(G) <= 1

    return {
        "name": name,
        "N": N,
        "W": W,
        "D": D,
        "G_size": len(G),
        "m_thm": m_thm,
        "tot_not_e1": tot_not_e1,
        "tot_e1_not_e2": tot_e1_not_e2,
        "tot_e1_not_e3": tot_e1_not_e3,
        "stats_by_m": stats_by_m,
    }


def make_block4_pair_trees(base: int) -> list[Tree]:
    a, b, c, d = base, base + 1, base + 2, base + 3
    return [
        Branch(a, Branch(b, Leaf(c), Leaf(b)), Leaf(a)),
        Branch(d, Branch(c, Leaf(b), Leaf(c)), Leaf(d)),
    ]


def verify_suite_2() -> list[dict[str, object]]:
    results: list[dict[str, object]] = []

    # (a) Block-sorting + large-N m_thm=2
    trees_12 = []
    for base in (0, 4, 8):
        a, b, c, d = base, base + 1, base + 2, base + 3
        trees_12.append(Branch(a, Branch(b, Branch(c, Leaf(d), Leaf(c)), Leaf(b)), Leaf(a)))
        trees_12.append(Branch(d, Branch(c, Branch(b, Leaf(a), Leaf(b)), Leaf(c)), Leaf(d)))

    suite_a = [
        ("a1_block_N8_W4_D2", 8, 4, 2, make_block4_pair_trees(0) + make_block4_pair_trees(4), [1, 2, 3]),
        ("a2_block_N12_W6_D3", 12, 6, 3, trees_12, [1, 2, 3]),
        (
            "a3_block_N9_W3_D3",
            9,
            3,
            3,
            [
                Branch(b, Branch(b + 1, Branch(b + 2, Leaf(b), Leaf(b + 2)), Leaf(b + 1)), Leaf(b))
                for b in (0, 3, 6)
            ],
            [1, 2, 3],
        ),
        (
            "a4_block_N10_W5_D2",
            10,
            5,
            2,
            make_block4_pair_trees(0) + make_block4_pair_trees(4) + [Branch(8, Leaf(9), Leaf(8))],
            [1, 2, 3],
        ),
        (
            "a5_largeN_m2_N36_W4_D1",
            36,
            4,
            1,
            [Branch(2 * i, Leaf(2 * i + 1), Leaf(2 * i)) for i in range(4)],
            [1, 2],
        ),
    ]
    for args in suite_a:
        results.append(check_theorem5(*args))

    # (b) toy_check.py N=4 + disjoint copies N=8, N=12
    def toy_pair(off: int) -> list[Tree]:
        return [Branch(off + 0, Leaf(off + 2), Leaf(off + 0)), Branch(off + 1, Leaf(off + 3), Leaf(off + 1))]

    suite_b = [
        ("b0_toy_phi_inv_N4", 4, 2, 1, [Branch(2, Leaf(0), Leaf(2)), Branch(1, Leaf(1), Leaf(3))], [1, 2]),
        ("b1_toy_N4_W2_D1", 4, 2, 1, toy_pair(0), [1, 2]),
        ("b2_toy_2copies_N8_W4_D1", 8, 4, 1, toy_pair(0) + toy_pair(4), [1, 2, 3]),
        ("b3_toy_3copies_N12_W6_D1", 12, 6, 1, toy_pair(0) + toy_pair(4) + toy_pair(8), [1, 2, 3]),
    ]
    for args in suite_b:
        results.append(check_theorem5(*args))

    # (c) Adversarial adaptive/interleaved depth-2/3 trees triggering ~E1, E1&~E2, E1&~E3
    adv_c1 = [
        Branch(0, Branch(1, Branch(2, Leaf(0), Leaf(2)), Leaf(1)), Branch(4, Leaf(0), Leaf(0))),
        Branch(0, Branch(3, Leaf(0), Leaf(3)), Branch(2, Branch(3, Leaf(0), Leaf(3)), Leaf(2))),
        Branch(7, Branch(5, Branch(4, Leaf(1), Leaf(4)), Leaf(5)), Branch(0, Branch(5, Leaf(6), Leaf(5)), Leaf(4))),
        Branch(7, Branch(6, Branch(0, Leaf(1), Leaf(6)), Leaf(6)), Branch(1, Leaf(7), Leaf(7))),
    ]
    adv_c2 = [
        Branch(0, Branch(1, Leaf(5), Leaf(1)), Branch(2, Leaf(0), Leaf(0))),
        Branch(0, Branch(2, Branch(3, Leaf(0), Leaf(3)), Leaf(2)), Branch(4, Leaf(5), Leaf(4))),
        Branch(5, Branch(6, Leaf(0), Leaf(6)), Branch(0, Branch(7, Leaf(5), Leaf(7)), Leaf(5))),
        Branch(5, Branch(7, Branch(8, Leaf(5), Leaf(8)), Leaf(7)), Branch(8, Leaf(8), Leaf(9))),
        Branch(9, Branch(4, Branch(0, Leaf(0), Leaf(4)), Leaf(4)), Branch(8, Leaf(9), Leaf(9))),
    ]
    adv_c3 = [
        Branch(0, Branch(1, Leaf(2), Leaf(1)), Leaf(0)),
        Branch(2, Branch(3, Leaf(0), Leaf(3)), Branch(0, Leaf(2), Leaf(3))),
        Branch(4, Branch(5, Leaf(0), Leaf(5)), Branch(6, Leaf(4), Leaf(4))),
        Branch(7, Branch(6, Leaf(1), Leaf(6)), Branch(5, Leaf(7), Leaf(7))),
    ]
    for args in [
        ("c1_adv_N8_W4_D3", 8, 4, 3, adv_c1, [1, 2, 3]),
        ("c2_adv_N10_W5_D3", 10, 5, 3, adv_c2, [1, 2, 3]),
        ("c3_adv_N8_W4_D2", 8, 4, 2, adv_c3, [1, 2, 3]),
    ]:
        results.append(check_theorem5(*args, require_nonzero_failures=True))

    # (d) Edge cases W=0, W=1, W=N, D=0
    suite_d = [
        ("d1_edge_W0_N1_D1", 1, 0, 1, [], [1]),
        ("d2_edge_W0_N6_D2", 6, 0, 2, [], [1, 2, 3]),
        ("d3_edge_W1_N1_D1", 1, 1, 1, [Leaf(0)], [1]),
        ("d4_edge_W1_N6_D2", 6, 1, 2, [Branch(0, Branch(1, Leaf(2), Leaf(1)), Leaf(0))], [1, 2, 3]),
        ("d5_edge_WN_N4_D2", 4, 4, 2, [Leaf(0), Leaf(1), Leaf(2), Leaf(3)], [1, 2]),
        ("d6_edge_D0_N6_W3", 6, 3, 0, [Leaf(0), Leaf(2), Leaf(4)], [1, 2, 3]),
        ("d7_edge_D0_N6_W0", 6, 0, 0, [], [1, 2, 3]),
    ]
    for args in suite_d:
        results.append(check_theorem5(*args))

    return results


# ---------------------------------------------------------------------------
# Suite 3: Lemma 7 binary-search reduction from concrete (phi, phi^-1, r) triples
# ---------------------------------------------------------------------------

def all_strings_up_to(max_len: int) -> list[str]:
    res: list[str] = []
    for length in range(max_len + 1):
        for bits in range(1 << length):
            res.append("" if length == 0 else format(bits, f"0{length}b"))
    return res


def lex_key(s: str) -> tuple[int, str]:
    return (len(s), s)


def build_tree_from_table(N: int, fn) -> Tree:
    def _rec(depth_idx: int, prefix: list[int]) -> Tree:
        if depth_idx == N:
            return Leaf(fn(tuple(prefix)))
        t0 = _rec(depth_idx + 1, prefix + [0])
        t1 = _rec(depth_idx + 1, prefix + [1])
        return t0 if t0 == t1 else Branch(depth_idx, t0, t1)

    return _rec(0, [])


def compose_trees_on_leaves(prefix_tree: Tree, leaf_builder) -> Tree:
    if isinstance(prefix_tree, Leaf):
        return leaf_builder(prefix_tree.val)
    return Branch(
        prefix_tree.var,
        compose_trees_on_leaves(prefix_tree.zero, leaf_builder),
        compose_trees_on_leaves(prefix_tree.one, leaf_builder),
    )


def build_rank_tree_from_slice(
    N: int,
    valid_xs: list[tuple[int, ...]],
    fn,
    max_depth: int,
) -> Tree:
    def _rec(subset: list[tuple[int, ...]], used_vars: frozenset[int], depth_left: int) -> Tree:
        vals = {fn(x) for x in subset}
        if len(vals) == 1:
            return Leaf(next(iter(vals)))
        assert depth_left > 0
        best_var = -1
        best_score = None
        for v in range(N):
            if v in used_vars:
                continue
            s0 = [x for x in subset if x[v] == 0]
            s1 = [x for x in subset if x[v] == 1]
            if not s0 or not s1:
                continue
            score = (max(len({fn(x) for x in s0}), len({fn(x) for x in s1})), max(len(s0), len(s1)))
            if best_score is None or score < best_score:
                best_score = score
                best_var = v
        assert best_var != -1
        return Branch(
            best_var,
            _rec([x for x in subset if x[best_var] == 0], used_vars | {best_var}, depth_left - 1),
            _rec([x for x in subset if x[best_var] == 1], used_vars | {best_var}, depth_left - 1),
        )

    return _rec(valid_xs, frozenset(), max_depth)


def run_lemma7_instance(
    label: str,
    n_s: int,
    W: int,
    L_1: int,
    B_s: int,
    B_prime_s: int,
    F_0: list[str],
    swaps: list[tuple[str, str, int]],
    valid_xs: list[tuple[int, ...]],
    m_test_values: list[int],
) -> dict[str, object]:
    N = 1 << n_s
    Y = all_strings_up_to(L_1)
    str_to_idx = {s: idx for idx, s in enumerate(Y)}
    domain_0x = [f"0{format(i, f'0{n_s}b')}" for i in range(N)]
    assert set(F_0).isdisjoint(set(domain_0x))
    assert all(s in str_to_idx for s in F_0)

    def eval_phi(s: str, x: tuple[int, ...]) -> str:
        for a, b, var in swaps:
            if s == a:
                return b if x[var] == 1 else a
            if s == b:
                return a if x[var] == 1 else b
        return s

    phi_F0_trees = [build_tree_from_table(N, lambda x, f=f: str_to_idx[eval_phi(f, x)]) for f in F_0]
    for t in phi_F0_trees:
        assert tree_depth(t) <= B_prime_s

    phi_inv_trees: dict[int, Tree] = {}
    for y_idx, y_str in enumerate(Y):
        def _inv(x: tuple[int, ...], ys: str = y_str) -> int:
            pre = eval_phi(ys, x)
            if len(pre) == n_s + 1 and pre[0] == "0":
                return int(pre[1:], 2)
            return -1

        t = build_tree_from_table(N, _inv)
        assert tree_depth(t) <= B_s
        phi_inv_trees[y_idx] = t

    r_trees: dict[int, Tree] = {}
    for y_idx, y_str in enumerate(Y):
        yk = lex_key(y_str)

        def _rank(x: tuple[int, ...], yk: tuple[int, str] = yk) -> int:
            imgs = [eval_phi(f, x) for f in F_0]
            imgs.extend(eval_phi(domain_0x[i], x) for i in range(N) if x[i] == 1)
            return sum(1 for z in imgs if lex_key(z) <= yk)

        t = build_rank_tree_from_slice(N, valid_xs, _rank, B_s)
        assert tree_depth(t) <= B_s
        r_trees[y_idx] = t

    # Exact rank adjustment check across all valid_xs and all y in Y
    for x in valid_xs:
        phi_F0 = [eval_phi(f, x) for f in F_0]
        phi_0X = [eval_phi(domain_0x[i], x) for i in range(N) if x[i] == 1]
        for y_idx, y_str in enumerate(Y):
            yk = lex_key(y_str)
            r_hat = eval_tree(r_trees[y_idx], x)
            r_tilde = r_hat - sum(1 for z in phi_F0 if lex_key(z) <= yk)
            truth = sum(1 for z in phi_0X if lex_key(z) <= yk)
            assert r_tilde == truth

    D_exact = len(F_0) * B_prime_s + (L_1 + 2) * B_s

    def build_gt(t_rank: int) -> tuple[Tree, int]:
        def _bsearch(lo: int, hi: int, phi_0_idxs: tuple[int, ...], steps: int) -> Tree:
            if lo == hi:
                return compose_trees_on_leaves(
                    phi_inv_trees[lo], lambda val: Leaf(val if val >= 0 else 0)
                )
            assert steps < L_1 + 1
            mid = (lo + hi) // 2
            delta = sum(1 for z_idx in phi_0_idxs if z_idx <= mid)
            return compose_trees_on_leaves(
                r_trees[mid],
                lambda r_val: _bsearch(lo, mid, phi_0_idxs, steps + 1)
                if (r_val - delta) >= t_rank
                else _bsearch(mid + 1, hi, phi_0_idxs, steps + 1),
            )

        def _phase1(f_idx: int, acc: tuple[int, ...]) -> Tree:
            if f_idx == len(phi_F0_trees):
                return _bsearch(0, len(Y) - 1, acc, 0)
            return compose_trees_on_leaves(
                phi_F0_trees[f_idx], lambda y_idx: _phase1(f_idx + 1, acc + (y_idx,))
            )

        raw = _phase1(0, ())
        return raw, tree_depth(raw)

    g_trees: list[Tree] = []
    raw_depths: list[int] = []
    clean_depths: list[int] = []
    for t_rank in range(1, W + 1):
        raw_t, raw_d = build_gt(t_rank)
        assert raw_d <= D_exact
        clean_t = simplify_tree(raw_t)
        clean_d = tree_depth(clean_t)
        assert clean_d <= D_exact
        raw_depths.append(raw_d)
        clean_depths.append(clean_d)
        g_trees.append(clean_t)

    for x in valid_xs:
        assert {eval_tree(t, x) for t in g_trees} == {i for i in range(N) if x[i] == 1}

    thm_res = check_theorem5(label, N, W, D_exact, g_trees, m_test_values)
    thm_res["raw_depths"] = raw_depths
    thm_res["clean_depths"] = clean_depths
    thm_res["D_exact"] = D_exact
    return thm_res


def verify_suite_3() -> list[dict[str, object]]:
    # Instance 1: n_s=2 (N=4, W=2), L_1=3, B_s=4, B'_s=1, F_0={"01", "100"}
    valid_xs_n2 = [tuple(1 if i in c else 0 for i in range(4)) for c in combinations(range(4), 2)]
    res1 = run_lemma7_instance(
        label="lemma7_N4_W2_F0_2",
        n_s=2,
        W=2,
        L_1=3,
        B_s=4,
        B_prime_s=1,
        F_0=["01", "100"],
        swaps=[("01", "111", 0), ("000", "010", 2), ("001", "011", 1), ("100", "101", 3)],
        valid_xs=valid_xs_n2,
        m_test_values=[1, 2],
    )

    # Instance 2: n_s=3 (N=8, W=4), L_1=4, B_s=3, B'_s=1, F_0={"01", "100", "1101"}
    valid_xs_n3 = []
    for a in (0, 4):
        for b in (1, 5):
            for c in (2, 6):
                for d in (3, 7):
                    v = [0] * 8
                    v[a] = v[b] = v[c] = v[d] = 1
                    valid_xs_n3.append(tuple(v))
    res2 = run_lemma7_instance(
        label="lemma7_N8_W4_F0_3",
        n_s=3,
        W=4,
        L_1=4,
        B_s=3,
        B_prime_s=1,
        F_0=["01", "100", "1101"],
        swaps=[
            ("01", "1110", 0),
            ("100", "1010", 1),
            ("1101", "1111", 2),
            ("0000", "0100", 4),
            ("0001", "0101", 5),
            ("0010", "0110", 6),
            ("0011", "0111", 7),
        ],
        valid_xs=valid_xs_n3,
        m_test_values=[1, 2, 3],
    )
    return [res1, res2]


# ---------------------------------------------------------------------------
# Suite 4: Lemma 6 & Section 4.3 exact stage-s inequality
# ---------------------------------------------------------------------------

def stage_s_eval(n_s: int, c: int, n_0: int) -> dict[str, int]:
    """Exact PROOF.md Section 4.1 formulas for p(n) = n^c + c."""
    def p(n: int) -> int:
        return (n ** c) + c

    N = 1 << n_s
    L_1 = p(n_s + 1)
    B_s = p(L_1)
    B_prime_s = p(B_s)
    D = ((1 << n_0) + B_s * B_s) * B_prime_s + (L_1 + 2) * B_s
    m = math.isqrt(N) // (3 * D)
    needed = (B_prime_s * (B_prime_s - 1)) // 2 + n_s + 3
    holds = (1 <= m < N) and (m >= needed)
    return {
        "c": c,
        "n_0": n_0,
        "n_s": n_s,
        "N": N,
        "L_1": L_1,
        "B_s": B_s,
        "B_prime_s": B_prime_s,
        "D": D,
        "m": m,
        "needed": needed,
        "holds": int(holds),
    }


def verify_suite_4() -> list[dict[str, int]]:
    rows: list[dict[str, int]] = []
    for n_0 in (1, 2):
        for c in (1, 2, 3):
            lo, hi = n_0, max(n_0 + 1, 8)
            while not stage_s_eval(hi, c, n_0)["holds"]:
                lo = hi
                hi *= 2
            while lo < hi:
                mid = (lo + hi) // 2
                if stage_s_eval(mid, c, n_0)["holds"]:
                    hi = mid
                else:
                    lo = mid + 1
            row = stage_s_eval(lo, c, n_0)
            assert row["holds"] == 1
            if lo > n_0:
                assert stage_s_eval(lo - 1, c, n_0)["holds"] == 0

            # Exact algebraic check of (N + 1) * 2^{B'_s*(B'_s - 1)//2 + 2} < 2^m:
            # Since N = 2^{n_s} (n_s >= 1) => N + 1 < 2^{n_s + 1},
            # (N + 1) * 2^{B'_s*(B'_s - 1)//2 + 2} < 2^{B'_s*(B'_s - 1)//2 + n_s + 3} <= 2^m.
            rhs_exp_bound = (row["B_prime_s"] * (row["B_prime_s"] - 1)) // 2 + row["n_s"] + 3
            assert row["m"] >= rhs_exp_bound

            # Direct bigint verification for c = 1
            if c == 1:
                lhs = (row["N"] + 1) * (1 << ((row["B_prime_s"] * (row["B_prime_s"] - 1)) // 2 + 2))
                rhs = 1 << row["m"]
                assert lhs < rhs
                row["direct_bigint"] = 1
            else:
                row["direct_bigint"] = 0
            rows.append(row)
    return rows


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def main() -> None:
    t0 = time.monotonic_ns()

    s1 = verify_suite_1()
    print(f"Suite 1 PASS: Lemma 1, pi2/pi4 bijectivity, Lemmas 2-4 T(A) encoding (m_n1={s1['m_n1']}, m_n2={s1['m_n2']}, L<=16)")

    s2 = verify_suite_2()
    adv_e1 = sum(int(r["tot_not_e1"]) for r in s2 if str(r["name"]).startswith("c"))
    adv_e2 = sum(int(r["tot_e1_not_e2"]) for r in s2 if str(r["name"]).startswith("c"))
    adv_e3 = sum(int(r["tot_e1_not_e3"]) for r in s2 if str(r["name"]).startswith("c"))
    large_a5 = [r for r in s2 if r["name"] == "a5_largeN_m2_N36_W4_D1"][0]
    a5_s = large_a5["stats_by_m"][2]
    print(
        f"Suite 2 PASS: {len(s2)} Theorem 5 instances (3*D^2*m^2/N, Claims A&B, |G|<=(3/2)*2^(N-m)); "
        f"adv triggers=(~E1:{adv_e1}, E1&~E2:{adv_e2}, E1&~E3:{adv_e3}); "
        f"N=36(m_thm=2) maxP(fail)={a5_s['max_p_fail']}<=1/3"
    )

    s3 = verify_suite_3()
    s3_desc = "; ".join(
        f"{r['name']}(D={r['D_exact']}, raw={r['raw_depths']}, clean={r['clean_depths']})" for r in s3
    )
    print(f"Suite 3 PASS: Lemma 7 binary-search reductions [{s3_desc}]")

    s4 = verify_suite_4()
    s4_desc = ", ".join(
        f"(n0={r['n_0']},c={r['c']}):min_n={r['n_s']},m={r['m']}>={r['needed']}"
        + ("[bigint]" if r["direct_bigint"] else "")
        for r in s4
    )
    print(f"Suite 4 PASS: Lemma 6 & Sec 4.3 stage-s inequalities [{s4_desc}]")

    elapsed_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(f"Elapsed: {elapsed_ms} ms (0 floats)")
    print("PASS")


if __name__ == "__main__":
    main()
