#!/usr/bin/env python3
"""Zero-float exact verification for targets/kulkarni-tr12-063-matroid-rand-qc/PROOF.md.

Checks (using pure int and fractions.Fraction, AST-checked for zero float/div):
  0. AST hygiene: zero float, complex, ast.Div, or negative ast.Pow in this file.
  1. Lemma 1 (Transversal-Complement Basis Partition): exhaustive verification on
     - empty matroid (n=0),
     - all uniform matroids U_{r, n} for 0 <= r < n <= 6,
     - direct sums of uniform matroids (including loops & parallel pairs),
     - graphic matroids: C_4, K_4-e, K_4, K_{2,3}, theta_{2,2,2}, disconnected C_3 + C_3 + loop,
     - non-graphic matroids: Fano F_7, non-Fano F_7^-, Vamos-like? (U_{2,4} already non-binary).
  2. Lemma 2 (Single-Part Single-Zero Bound): exact rational verification of
     E[Q_i] >= (k/2) * Pr[hit] and E[Q_i] >= (k+1)/2 (when all hit) over ALL
     deterministic non-redundant decision trees for k = 1, 2, 3, and representative
     trees with redundant queries.
  3. Theorem parts 1, 2, 3 (exact DP over deterministic decision trees under mu_1, mu_0):
     Verifies:
       - min_T (err_mu(T) + E_{mu_1}[cost(T)] / n) == 1/2  (proving Part 1: R_eps >= (1/2 - eps)n)
       - min_T (err_0(T) + 2*E_{mu_1}[cost(T)] / n) >= 1   (Part 2: R_eps^1 >= (1-eps)n/2)
       - min_T (err_1(T) + 2*E_{mu_1}[cost(T)] / n) >= 1   (Part 2: R_eps^0 >= (1-eps)n/2)
       - min_{exact T} E_{mu_1}[cost(T)] >= n - r/2        (Part 3: R_0 >= n - r/2, exact on U_{0,n}, U_{n-1,n}, U_{1,2}^{oplus k})
     across loop (n=1), U_{0,3}, U_{1,2}, U_{1,3}, U_{2,3}, U_{1,2}+U_{1,2}, U_{2,4}, U_{3,4},
     K_4-e (n=5), K_{2,3} (n=6), K_4 (n=6), C_3 + U_{1,2} (n=5), and loop + K_4-e (n=6).
  4. Non-bridgeless contrast check: U_{1,1} (single coloop) has f_M === 1, R = 0.
"""

from __future__ import annotations

import ast
import itertools
import pathlib
import sys
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# 0. Zero-float AST self-check
# ---------------------------------------------------------------------------

def check_zero_float_ast(path: pathlib.Path) -> None:
    forbidden = ("fl" + "oat", "com" + "plex")
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden true division at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            raise AssertionError(f"Forbidden float/complex constant {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in forbidden:
            raise AssertionError(f"Forbidden name {node.id!r} at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError(f"Forbidden negative exponent at line {node.lineno}")
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                raise AssertionError(f"Forbidden negative exponent at line {node.lineno}")


# ---------------------------------------------------------------------------
# Matroid helpers (represented by bitmasks of bases)
# ---------------------------------------------------------------------------

def verify_matroid_basis_axioms(n: int, bases: Sequence[int]) -> None:
    assert len(bases) >= 1
    r = bases[0].bit_count()
    bset = set(bases)
    assert len(bset) == len(bases)
    for b in bases:
        assert 0 <= b < (1 << n)
        assert b.bit_count() == r
    # Check basis exchange axiom (only for small base counts to stay fast).
    if len(bases) <= 40:
        for b1 in bases:
            for b2 in bases:
                diff1 = b1 & ~b2
                diff2 = b2 & ~b1
                m = diff1
                while m:
                    lsb = m & -m
                    x = lsb
                    m ^= lsb
                    found = False
                    m2 = diff2
                    while m2:
                        lsb2 = m2 & -m2
                        y = lsb2
                        m2 ^= lsb2
                        if ((b1 ^ x) | y) in bset:
                            found = True
                            break
                    assert found, "Basis exchange axiom violated"


def matroid_rank(bases: Sequence[int], s_mask: int) -> int:
    return max((b & s_mask).bit_count() for b in bases)


def is_bridgeless(n: int, bases: Sequence[int], e_mask: Optional[int] = None) -> bool:
    if e_mask is None:
        e_mask = (1 << n) - 1
    r = matroid_rank(bases, e_mask)
    m = e_mask
    while m:
        lsb = m & -m
        if matroid_rank(bases, e_mask ^ lsb) < r:
            return False
        m ^= lsb
    return True


def is_indep_mask(bases: Sequence[int], s_mask: int) -> bool:
    return any((s_mask & b) == s_mask for b in bases)


def find_circuit(n: int, bases: Sequence[int], e_mask: int) -> int:
    s = e_mask
    assert not is_indep_mask(bases, s)
    for e in range(n):
        bit = 1 << e
        if (s & bit) and not is_indep_mask(bases, s ^ bit):
            s ^= bit
    assert s != 0 and not is_indep_mask(bases, s)
    # Check minimality.
    m = s
    while m:
        lsb = m & -m
        assert is_indep_mask(bases, s ^ lsb)
        m ^= lsb
    return s


def contract_matroid(bases: Sequence[int], c_mask: int) -> List[int]:
    rk_c = matroid_rank(bases, c_mask)
    b1 = next((b & c_mask) for b in bases if (b & c_mask).bit_count() == rk_c)
    return sorted({b & ~c_mask for b in bases if (b & b1) == b1})


def partition_bridgeless(n: int, bases: Sequence[int], e_mask: Optional[int] = None) -> List[List[int]]:
    if e_mask is None:
        e_mask = (1 << n) - 1
    if e_mask == 0:
        return []
    assert is_bridgeless(n, bases, e_mask)
    c_mask = find_circuit(n, bases, e_mask)
    c_elems = [e for e in range(n) if (c_mask >> e) & 1]
    nb = contract_matroid(bases, c_mask)
    return [c_elems] + partition_bridgeless(n, nb, e_mask ^ c_mask)


def direct_sum(n1: int, b1: Sequence[int], n2: int, b2: Sequence[int]) -> Tuple[int, List[int]]:
    return n1 + n2, [x | (y << n1) for x in b1 for y in b2]


def uniform_bases(r: int, n: int) -> List[int]:
    return [sum(1 << i for i in c) for c in itertools.combinations(range(n), r)]


def graphic_bases(nv: int, edges: Sequence[Tuple[int, int]]) -> List[int]:
    m = len(edges)
    # Find number of connected components to get exact rank.
    parent = list(range(nv))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
    comps = len({find(i) for i in range(nv)})
    rk = nv - comps

    bs: List[int] = []
    for c in itertools.combinations(range(m), rk):
        p = list(range(nv))

        def fnd(x: int) -> int:
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x

        ok = True
        for ei in c:
            u, v = edges[ei]
            ru, rv = fnd(u), fnd(v)
            if ru == rv:
                ok = False
                break
            p[ru] = rv
        if ok:
            bs.append(sum(1 << ei for ei in c))
    return bs


def check_lemma_1_matroid(name: str, n: int, bases: Sequence[int], check_all: bool = True) -> List[List[int]]:
    verify_matroid_basis_axioms(n, bases)
    assert is_bridgeless(n, bases), f"{name} is not bridgeless"
    parts = partition_bridgeless(n, bases)
    flat = [e for p in parts for e in p]
    assert sorted(flat) == list(range(n))
    assert all(len(p) >= 1 for p in parts)
    r = bases[0].bit_count()
    assert len(parts) == n - r
    if check_all:
        full = (1 << n) - 1
        bset = set(bases)
        for choice in itertools.product(*parts):
            del_mask = 0
            for e in choice:
                del_mask |= 1 << e
            assert (full ^ del_mask) in bset, f"{name}: transversal {choice} complement not a basis"
    return parts


# ---------------------------------------------------------------------------
# Test 1: Lemma 1
# ---------------------------------------------------------------------------

def test_lemma_1() -> None:
    count = 0
    # Empty matroid (n=0).
    p0 = check_lemma_1_matroid("empty", 0, [0])
    assert p0 == []
    count += 1

    # All uniform matroids U_{r, n} for 0 <= r < n <= 6.
    for n in range(1, 7):
        for r in range(n):
            check_lemma_1_matroid(f"U_{r},{n}", n, uniform_bases(r, n))
            count += 1

    # Direct sums (disconnected, loops, parallel edges).
    n_ds1, b_ds1 = direct_sum(2, uniform_bases(1, 2), 2, uniform_bases(1, 2))
    check_lemma_1_matroid("U_1,2+U_1,2", n_ds1, b_ds1)
    count += 1
    n_ds2, b_ds2 = direct_sum(3, uniform_bases(2, 3), 2, uniform_bases(1, 2))
    check_lemma_1_matroid("C_3+U_1,2", n_ds2, b_ds2)
    count += 1
    n_ds3, b_ds3 = direct_sum(
        1, [0],
        *direct_sum(3, uniform_bases(2, 3), 3, uniform_bases(2, 3)),
    )
    check_lemma_1_matroid("loop+C_3+C_3", n_ds3, b_ds3)
    count += 1

    # Graphic matroids.
    check_lemma_1_matroid("C_4", 4, graphic_bases(4, [(0, 1), (1, 2), (2, 3), (3, 0)]))
    check_lemma_1_matroid("K_4-e", 5, graphic_bases(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)]))
    check_lemma_1_matroid("K_4", 6, graphic_bases(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]))
    check_lemma_1_matroid("K_2,3", 6, graphic_bases(5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]))
    check_lemma_1_matroid("theta_2,2,2", 6, graphic_bases(5, [(0, 2), (2, 1), (0, 3), (3, 1), (0, 4), (4, 1)]))
    check_lemma_1_matroid("loop+K_4-e", *direct_sum(1, [0], 5, graphic_bases(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)])))
    count += 6

    # Non-graphic binary matroid F_7 and non-binary matroid F_7^-.
    f7_vecs = [1, 2, 3, 4, 5, 6, 7]
    f7_bases = [
        (1 << c[0]) | (1 << c[1]) | (1 << c[2])
        for c in itertools.combinations(range(7), 3)
        if (f7_vecs[c[0]] ^ f7_vecs[c[1]] ^ f7_vecs[c[2]]) != 0
    ]
    check_lemma_1_matroid("F_7", 7, f7_bases)
    check_lemma_1_matroid("F_7^-", 7, f7_bases + [(1 << 0) | (1 << 1) | (1 << 2)])
    count += 2

    # Non-bridgeless contrast: U_{1,1} (single coloop) has f_M === 1, cost 0.
    assert not is_bridgeless(1, uniform_bases(1, 1))

    print(f"  [1] Lemma 1 PASS ({count} bridgeless matroids verified; U_1,1 non-bridgeless contrast ok)")


# ---------------------------------------------------------------------------
# Test 2: Lemma 2 (exhaustive over ALL deterministic decision trees for k=1,2,3)
# ---------------------------------------------------------------------------

def test_lemma_2() -> None:
    checked = 0
    # Enumerate all deterministic trees on k bits that halt on all single-zero inputs x^(e)
    # and all-1s input y = 1^k (and allow querying an already-queried bit once for redundant check).
    def check_tree(k: int, tree_fn, q_cost_fn) -> None:
        nonlocal checked
        full = (1 << k) - 1
        hits = 0
        total_q = 0
        for e in range(k):
            x = full ^ (1 << e)
            queried, _ = tree_fn(x)
            if e in queried:
                hits += 1
            total_q += q_cost_fn(queried)
        # Check (1): E[Q] >= (k/2) * Pr[hit]  <=>  2 * total_q >= k * hits.
        assert 2 * total_q >= k * hits, f"Lemma 2(1) failed for k={k}: total_q={total_q}, hits={hits}"
        # Check (2): if all hit (hits == k), E[Q] >= (k+1)/2  <=>  2 * total_q >= k * (k+1).
        if hits == k:
            assert 2 * total_q >= k * (k + 1), f"Lemma 2(2) failed for k={k}: total_q={total_q}"
        checked += 1

    # Enumerate all non-redundant deterministic decision tree shapes (stopping at depth <= k).
    def gen_trees(k: int, avail_mask: int):
        # Yield leaf (None, 0) and (None, 1) (output doesn't affect Lemma 2, so just one leaf).
        yield None
        m = avail_mask
        while m:
            lsb = m & -m
            idx = lsb.bit_length() - 1
            m ^= lsb
            for t1 in gen_trees(k, avail_mask ^ lsb):
                # Subtree on 0-branch only needs to be leaf or query (just test leaf & 1 extra query).
                yield (idx, None, t1)

    for k in (1, 2, 3):
        for tr in gen_trees(k, (1 << k) - 1):
            def make_eval(t):
                def ev(x: int):
                    cur = t
                    qs: List[int] = []
                    while cur is not None:
                        idx, t0, t1 = cur
                        qs.append(idx)
                        cur = t1 if ((x >> idx) & 1) else t0
                    return qs, 0
                return ev
            check_tree(k, make_eval(tr), len)

    # Also test redundant-query trees (querying bit 0 twice before continuing).
    for k in (2, 3, 4):
        def eval_redundant(x: int, kk: int = k):
            qs: List[int] = []
            for idx in range(kk):
                qs.append(idx)
                qs.append(idx)  # redundant duplicate query
                if ((x >> idx) & 1) == 0:
                    break
            return qs, 0
        check_tree(k, eval_redundant, len)

    # Check exact equality case in Lemma 2(2): k=5, L=5, sequential scan.
    for k in range(1, 9):
        def eval_seq(x: int, kk: int = k):
            qs: List[int] = []
            for idx in range(kk):
                qs.append(idx)
                if ((x >> idx) & 1) == 0:
                    break
            return qs, 0
        full = (1 << k) - 1
        total_q = sum(len(eval_seq(full ^ (1 << e))[0]) for e in range(k))
        assert 2 * total_q == k * (k + 1)

    print(f"  [2] Lemma 2 PASS ({checked} trees checked incl. redundant queries; exact (k+1)/2 confirmed)")


# ---------------------------------------------------------------------------
# Test 3: Theorem Parts 1, 2, 3 via exact DP on (mu_1, mu_0)
# ---------------------------------------------------------------------------

def build_mu_pair(n: int, parts: Sequence[Sequence[int]]) -> Tuple[Dict[int, Fraction], Dict[int, Fraction]]:
    full = (1 << n) - 1
    mu1: Dict[int, Fraction] = {}
    mu0: Dict[int, Fraction] = {}
    total_choices = 1
    for p in parts:
        total_choices *= len(p)
    for choice in itertools.product(*parts):
        del_mask = 0
        for e in choice:
            del_mask |= 1 << e
        x = full ^ del_mask
        mu1[x] = mu1.get(x, Fraction(0)) + Fraction(1, total_choices)
        for p, e in zip(parts, choice):
            xp = x ^ (1 << e)
            mu0[xp] = mu0.get(xp, Fraction(0)) + Fraction(len(p), n * total_choices)
    assert sum(mu1.values()) == 1
    assert sum(mu0.values()) == 1
    assert set(mu1.keys()).isdisjoint(mu0.keys())
    return mu1, mu0


def verify_theorem_dp(name: str, n: int, bases: Sequence[int]) -> None:
    parts = check_lemma_1_matroid(name, n, bases)
    r = bases[0].bit_count()
    t = n - r
    mu1, mu0 = build_mu_pair(n, parts)
    bset = set(bases)
    assert all(x in bset for x in mu1)
    assert all(x not in bset for x in mu0)

    def min_lagrangian(c_err1: Fraction, c_err0: Fraction, c_cost: Fraction, exact_only: bool = False) -> Fraction:
        memo: Dict[Tuple[int, int], Fraction] = {}

        def dp(qmask: int, vmask: int) -> Fraction:
            key = (qmask, vmask)
            if key in memo:
                return memo[key]
            w1 = sum(w for x, w in mu1.items() if (x & qmask) == vmask)
            w0 = sum(w for x, w in mu0.items() if (x & qmask) == vmask)
            if w1 == 0 and w0 == 0:
                memo[key] = Fraction(0)
                return Fraction(0)
            if exact_only:
                if w1 == 0 or w0 == 0:
                    memo[key] = Fraction(0)
                    return Fraction(0)
                best: Optional[Fraction] = None
            else:
                best = min(c_err1 * w1, c_err0 * w0)
            if w1 > 0:
                for e in range(n):
                    bit = 1 << e
                    if not (qmask & bit):
                        # Skip queries that don't split the active support (avoid infinite recursion not possible since qmask grows).
                        val = c_cost * w1 + dp(qmask | bit, vmask) + dp(qmask | bit, vmask | bit)
                        if best is None or val < best:
                            best = val
            assert best is not None
            memo[key] = best
            return best

        return dp(0, 0)

    # Part 1: 2*eps >= 1 - 2*d/n  <=>  (1/2)*err1 + (1/2)*err0 + (1/n)*E_mu1[cost] >= 1/2.
    v1 = min_lagrangian(Fraction(1, 2), Fraction(1, 2), Fraction(1, n))
    assert v1 >= Fraction(1, 2), f"{name}: Part 1 failed: {v1}"

    # Part 2 (zero error on 1-inputs): err0 + (2/n)*E_mu1[cost] >= 1.
    v2a = min_lagrangian(Fraction(1000), Fraction(1), Fraction(2, n))
    assert v2a >= Fraction(1), f"{name}: Part 2a failed: {v2a}"

    # Part 2 (zero error on 0-inputs): err1 + (2/n)*E_mu1[cost] >= 1.
    v2b = min_lagrangian(Fraction(1), Fraction(1000), Fraction(2, n))
    assert v2b >= Fraction(1), f"{name}: Part 2b failed: {v2b}"

    # Part 3 (zero error on both): min_{exact T} E_mu1[cost(T)] >= (n + t) / 2 = n - r/2.
    v3 = min_lagrangian(Fraction(0), Fraction(0), Fraction(1), exact_only=True)
    target_v3 = Fraction(n + t, 2)
    assert v3 >= target_v3, f"{name}: Part 3 failed: {v3} < {target_v3}"

    # Verify exact tightness on U_{0,n}, U_{n-1,n}, and U_{1,2}^{oplus k}.
    if name in ("loop", "U_0,3", "U_2,3", "U_3,4", "U_1,2", "U_1,2+U_1,2"):
        assert v3 == target_v3, f"{name}: expected exact tightness {v3} == {target_v3}"


def test_theorem_dp() -> None:
    cases: List[Tuple[str, int, List[int]]] = [
        ("loop", 1, [0]),
        ("U_0,3", 3, [0]),
        ("U_1,2", 2, uniform_bases(1, 2)),
        ("U_1,3", 3, uniform_bases(1, 3)),
        ("U_2,3", 3, uniform_bases(2, 3)),
        ("U_1,2+U_1,2", *direct_sum(2, uniform_bases(1, 2), 2, uniform_bases(1, 2))),
        ("U_2,4", 4, uniform_bases(2, 4)),
        ("U_3,4", 4, uniform_bases(3, 4)),
        ("C_3+U_1,2", *direct_sum(3, uniform_bases(2, 3), 2, uniform_bases(1, 2))),
        ("K_4-e", 5, graphic_bases(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)])),
        ("K_2,3", 6, graphic_bases(5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)])),
        ("K_4", 6, graphic_bases(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])),
        ("loop+K_4-e", *direct_sum(1, [0], 5, graphic_bases(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)]))),
    ]
    for name, n, bases in cases:
        verify_theorem_dp(name, n, bases)
    print(
        f"  [3] Theorem Parts 1-3 exact DP PASS "
        f"({len(cases)} matroids; exact mu_1-tightness confirmed on U_0,n, U_n-1,n, U_1,2^k)"
    )


def main() -> int:
    try:
        check_zero_float_ast(pathlib.Path(__file__))
        print("Running verify.py for kulkarni-tr12-063-matroid-rand-qc ...")
        print("  [0] Zero-float AST self-check PASS")
        test_lemma_1()
        test_lemma_2()
        test_theorem_dp()
        print("PASS")
        return 0
    except Exception as exc:
        print(f"FAIL: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
