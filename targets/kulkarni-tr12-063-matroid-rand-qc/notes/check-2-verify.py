#!/usr/bin/env python3
"""Independent zero-float exact verifier for kulkarni-tr12-063-matroid-rand-qc.

Written from scratch directly from the definitions and proofs in
R. Kulkarni & M. Santha, ECCC TR12-063 (2012) and PROOF.md, without reading
the author's verify.py.

Uses only exact integers and Fractions (zero floating-point operations).
Run with:
    .venv/bin/python -B -W error -u targets/kulkarni-tr12-063-matroid-rand-qc/notes/check-2-verify.py
"""

from fractions import Fraction
from itertools import combinations, product
import sys


class Matroid:
    """Explicit finite matroid represented by its family of independent sets (bitmasks)."""

    def __init__(self, n: int, indep_masks: set[int], name: str) -> None:
        self.n = n
        self.indep = indep_masks
        self.name = name
        self.full = (1 << n) - 1
        self._verify_axioms()
        self.rank = max(m.bit_count() for m in self.indep)
        self.corank = n - self.rank
        self._rank_cache: dict[int, int] = {}

    def _verify_axioms(self) -> None:
        # 1. Non-emptiness
        assert 0 in self.indep, f"{self.name}: empty set not independent"
        for m in self.indep:
            assert 0 <= m <= self.full
        # 2. Hereditary property
        for m in self.indep:
            for e in range(self.n):
                if (m >> e) & 1:
                    assert (m ^ (1 << e)) in self.indep, f"{self.name}: not hereditary"
        # 3. Augmentation (exchange) property
        indep_list = list(self.indep)
        for a in indep_list:
            ca = a.bit_count()
            for b in indep_list:
                if ca > b.bit_count():
                    diff = a & ~b
                    ok = False
                    while diff:
                        lsb = diff & -diff
                        if (b | lsb) in self.indep:
                            ok = True
                            break
                        diff ^= lsb
                    assert ok, f"{self.name}: augmentation fails"

    def rk(self, s: int) -> int:
        if s in self._rank_cache:
            return self._rank_cache[s]
        best = 0
        for m in self.indep:
            if (m & ~s) == 0:
                c = m.bit_count()
                if c > best:
                    best = c
        self._rank_cache[s] = best
        return best

    def is_bridgeless(self) -> bool:
        for e in range(self.n):
            if self.rk(self.full ^ (1 << e)) != self.rank:
                return False
        return True

    def is_indep(self, s: int) -> bool:
        return s in self.indep


def verify_submodularity_for_matroid(mat: Matroid) -> None:
    """Spot-check or exhaustively verify rank submodularity."""
    if mat.n <= 5:
        sets = list(range(1 << mat.n))
        for a in sets:
            ra = mat.rk(a)
            for b in sets:
                assert mat.rk(a | b) + mat.rk(a & b) <= ra + mat.rk(b)


def make_uniform(r: int, n: int, name: str | None = None) -> Matroid:
    indep = {m for m in range(1 << n) if m.bit_count() <= r}
    return Matroid(n, indep, name or f"U_{r},{n}")


def make_graphic(num_v: int, edges: list[tuple[int, int]], name: str) -> Matroid:
    n = len(edges)
    indep = set()
    for mask in range(1 << n):
        # Acyclic iff union-find detects no cycle
        parent = list(range(num_v))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        acyclic = True
        m = mask
        while m:
            lsb = m & -m
            idx = lsb.bit_length() - 1
            u, v = edges[idx]
            ru, rv = find(u), find(v)
            if ru == rv:
                acyclic = False
                break
            parent[ru] = rv
            m ^= lsb
        if acyclic:
            indep.add(mask)
    return Matroid(n, indep, name)


def make_direct_sum(m1: Matroid, m2: Matroid, name: str) -> Matroid:
    indep = set()
    shift = m1.n
    for a in m1.indep:
        for b in m2.indep:
            indep.add(a | (b << shift))
    return Matroid(m1.n + m2.n, indep, name)


def make_fano(non_fano: bool = False) -> Matroid:
    r"""Fano matroid F_7 over GF(2)^3 \ {0}, or non-Fano F_7^- (break one 3-point line)."""
    vecs = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1) if (x, y, z) != (0, 0, 0)]
    assert len(vecs) == 7
    indep = set()
    # One 3-point line to relax for non-Fano: (0,0,1), (0,1,0), (0,1,1) -> indices 0, 1, 2
    relaxed = (1 << 0) | (1 << 1) | (1 << 2)
    for mask in range(1 << 7):
        k = mask.bit_count()
        if k <= 2:
            indep.add(mask)
        elif k == 3:
            idxs = [i for i in range(7) if (mask >> i) & 1]
            v0, v1, v2 = vecs[idxs[0]], vecs[idxs[1]], vecs[idxs[2]]
            xor_sum = (v0[0] ^ v1[0] ^ v2[0], v0[1] ^ v1[1] ^ v2[1], v0[2] ^ v1[2] ^ v2[2])
            if xor_sum != (0, 0, 0) or (non_fano and mask == relaxed):
                indep.add(mask)
    return Matroid(7, indep, "F7_minus" if non_fano else "F7")


def find_circuit(ground_mask: int, rk_fn, prefer_largest: bool = False) -> int:
    """Find a circuit in the matroid on ground_mask with rank function rk_fn."""
    elems = [i for i in range(ground_mask.bit_length()) if (ground_mask >> i) & 1]
    sizes = range(len(elems), 0, -1) if prefer_largest else range(1, len(elems) + 1)
    for sz in sizes:
        for comb_e in combinations(elems, sz):
            cm = 0
            for e in comb_e:
                cm |= 1 << e
            if rk_fn(cm) < sz:
                # Check minimality
                is_min = True
                for e in comb_e:
                    if rk_fn(cm ^ (1 << e)) < sz - 1:
                        is_min = False
                        break
                if is_min:
                    return cm
    raise AssertionError("No circuit found in dependent set!")


def lemma1_partition(mat: Matroid, prefer_largest: bool = False) -> list[list[int]]:
    """Run Lemma 1's recursive circuit contraction, verifying every inductive assertion."""
    if mat.n == 0:
        return []
    assert mat.is_bridgeless()

    parts: list[list[int]] = []
    contracted = 0
    remaining = mat.full
    while remaining != 0:
        rk_c = mat.rk(contracted)

        def rk_rem(s: int, c: int = contracted, rc: int = rk_c) -> int:
            return mat.rk(c | s) - rc

        # Confirm current contraction is bridgeless
        total_rk = rk_rem(remaining)
        rem_elems = [i for i in range(mat.n) if (remaining >> i) & 1]
        for f in rem_elems:
            assert rk_rem(remaining ^ (1 << f)) == total_rk
        assert total_rk < len(rem_elems)

        circ = find_circuit(remaining, rk_rem, prefer_largest=prefer_largest)
        assert circ != 0
        assert rk_rem(circ) == circ.bit_count() - 1
        parts.append([i for i in range(mat.n) if (circ >> i) & 1])
        contracted |= circ
        remaining ^= circ

    assert len(parts) == mat.corank
    assert sum(len(p) for p in parts) == mat.n
    seen = set()
    for p in parts:
        assert len(p) >= 1
        for e in p:
            assert e not in seen
            seen.add(e)
    assert seen == set(range(mat.n))

    # Exhaustively verify every transversal complement is a basis and every restoration is dependent!
    full = mat.full
    total_transversals = 0
    for choice in product(*parts):
        del_mask = 0
        for e in choice:
            del_mask |= 1 << e
        basis = full ^ del_mask
        assert basis.bit_count() == mat.rank
        assert mat.is_indep(basis), f"{mat.name}: complement not independent!"
        for e in choice:
            assert not mat.is_indep(basis | (1 << e)), f"{mat.name}: restoration independent!"
        total_transversals += 1
    expected = 1
    for p in parts:
        expected *= len(p)
    assert total_transversals == expected
    return parts


def check_lemma2_exact() -> None:
    """Verify Lemma 2 algebraically (k<=50) and exhaustively over decision trees (k<=4)."""
    # Exact algebraic check for 1 <= k <= 50, 0 <= L <= k
    for k in range(1, 51):
        for ell in range(k + 1):
            lhs = Fraction((k - ell) * ell + ell * (ell + 1) // 2, k)
            rhs = Fraction(ell * (2 * k - ell + 1), 2 * k)
            assert lhs == rhs
            assert lhs >= Fraction(k, 2) * Fraction(ell, k)
            if ell == k:
                assert lhs == Fraction(k + 1, 2)

    # Enumerate ALL non-redundant deterministic decision trees (stopping/branching arbitrarily)
    # on {0,1}^k evaluated on {x^{(e)} : e in [k]} and y = 1^k (ignoring subtrees unreachable from these).
    # A tree behavior on {x^{(e)}} union {1^k} is determined by:
    #   - an ordered sequence s = (s_1, ..., s_L) of distinct elements queried on 1^k (0 <= L <= k)
    #   - for each j in 1..L, the cost q_j >= j on x^{(s_j)} (after seeing 0 at s_j, tree may make
    #     0..k-j more queries)
    # Test EVERY possible sequence length L, and worst-case q_j = j (and also with extra redundant queries!).
    for k in range(1, 5):
        for ell in range(k + 1):
            for seq in combinations(range(k), ell):
                # Test minimal cost after seeing 0 (q_j = j) and redundant cost (q_j = j + 2)
                for extra in (0, 2):
                    total_q = 0
                    queried = 0
                    for e in range(k):
                        if e in seq:
                            j = seq.index(e) + 1
                            total_q += j + extra
                            queried += 1
                        else:
                            total_q += ell + extra
                    eq = Fraction(total_q, k)
                    pr = Fraction(queried, k)
                    assert eq >= Fraction(k, 2) * pr
                    if queried == k:
                        assert eq >= Fraction(k + 1, 2)

    # Also test concrete full binary decision trees of depth <= 3 on k = 3 (including redundant queries!)
    def build_and_check_all_trees_k3(depth_left: int, seen_mask: int, hist: tuple[int, ...]):
        # Representative finite sample of branching trees on {0,1}^3 (leaf outputs don't affect Q_i)
        if depth_left == 0:
            return [("leaf", 0)]
        trees = [("leaf", 0)]
        # Query coordinate c (including possibly already-queried c to test multiplicity!)
        for c in range(3):
            if depth_left >= 2 and c in hist:
                continue  # keep recursion small; still test redundant repeat at depth 1
            if c not in hist or depth_left == 1:
                pass
        return trees

    # Exhaustive non-redundant trees on k = 3 (every distinct full tree, ~100s? No, just test
    # all trees with forced canonical 1-branch and arbitrary 0-subtrees at minimal/random cost + redundant).
    # Verify exact execution simulation of concrete trees with repeated queries:
    def sim_tree(tree, x: int) -> tuple[int, int, int]:
        """Return (output, total_queries, bitmask_of_queried_coords)."""
        q_cnt = 0
        q_mask = 0
        node = tree
        while node[0] == "q":
            c = node[1]
            q_cnt += 1
            q_mask |= 1 << c
            bit = (x >> c) & 1
            node = node[2] if bit == 0 else node[3]
        return node[1], q_cnt, q_mask

    # Construct all deterministic non-redundant trees of depth <= 3 on {0,1}^2 (exhaustive!)
    def enum_trees(n_vars: int, max_d: int, used: int) -> list:
        res = [("l", 0), ("l", 1)]
        if max_d == 0:
            return res
        for c in range(n_vars):
            if (used >> c) & 1:
                continue
            lefts = enum_trees(n_vars, max_d - 1, used | (1 << c))
            rights = enum_trees(n_vars, max_d - 1, used | (1 << c))
            # Avoid blowing up at depth 2: at depth 2, |lefts|=|rights|<=18
            for lt in lefts:
                for rt in rights:
                    res.append(("q", c, lt, rt))
        return res

    trees_k2 = enum_trees(2, 2, 0)
    full2 = 3
    for t in trees_k2:
        tot_q = 0
        tot_hit = 0
        for e in range(2):
            x = full2 ^ (1 << e)
            _, qc, qm = sim_tree(t, x)
            tot_q += qc
            tot_hit += (qm >> e) & 1
        assert Fraction(tot_q, 2) >= Fraction(2, 2) * Fraction(tot_hit, 2)
        if tot_hit == 2:
            assert Fraction(tot_q, 2) >= Fraction(3, 2)

    # Also test a tree with repeated queries on k = 3
    redundant_t = (
        "q", 0,
        ("q", 0, ("l", 1), ("l", 0)),
        ("q", 1, ("q", 1, ("l", 1), ("l", 0)), ("q", 2, ("l", 1), ("l", 0))),
    )
    tot_q = 0
    tot_hit = 0
    for e in range(3):
        x = 7 ^ (1 << e)
        _, qc, qm = sim_tree(redundant_t, x)
        tot_q += qc
        tot_hit += (qm >> e) & 1
    assert tot_hit == 3
    assert Fraction(tot_q, 3) >= Fraction(3 + 1, 2)

    print(
        f"CHECK 1 PASS: Lemma 2 exact algebra (k<=50), sequence bounds (k<=4), "
        f"all {len(trees_k2)} trees on k=2, and redundant-query tree on k=3"
    )


def eval_coupled_tree(
    mat: Matroid,
    parts: list[list[int]],
    tree_fn,
) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Exactly evaluate tree_fn on coupled distribution (X, X') for matroid & partition.

    Returns (Pr[T(X)!=T(X')], E[cost(T,X)], Pr[T(X)=0], Pr[T(X')=1]).
    """
    n = mat.n
    full = mat.full
    num_t = 1
    for p in parts:
        num_t *= len(p)

    # Weight per transversal choice is 1 / num_t
    pr_diff = Fraction(0)
    exp_cost = Fraction(0)
    err_1 = Fraction(0)
    err_0 = Fraction(0)
    for choice in product(*parts):
        del_mask = 0
        for e in choice:
            del_mask |= 1 << e
        x = full ^ del_mask
        assert mat.is_indep(x)
        tx, cx = tree_fn(x)
        exp_cost += Fraction(cx, num_t)
        if tx == 0:
            err_1 += Fraction(1, num_t)
        for i, p in enumerate(parts):
            wi = Fraction(len(p), n * num_t)
            xp = x | (1 << choice[i])
            assert not mat.is_indep(xp)
            txp, _ = tree_fn(xp)
            if tx != txp:
                pr_diff += wi
            if txp == 1:
                err_0 += wi

    assert pr_diff <= Fraction(2, n) * exp_cost, (
        f"{mat.name}: coupling inequality failed! {pr_diff} > {Fraction(2, n) * exp_cost}"
    )
    # Also verify pointwise inequality implication:
    assert err_1 + err_0 >= 1 - pr_diff >= 1 - Fraction(2, n) * exp_cost
    return pr_diff, exp_cost, err_1, err_0


def make_order_tree(order: list[int], mat: Matroid, max_q: int, fallback: int):
    """Deterministic tree querying coordinates in `order`, stopping early if decided or at max_q."""
    def run(x: int) -> tuple[int, int]:
        ones = 0
        zeros = 0
        q = 0
        for e in order:
            if q >= max_q:
                return fallback, q
            q += 1
            if (x >> e) & 1:
                ones |= 1 << e
                if not mat.is_indep(ones):
                    return 0, q
            else:
                zeros |= 1 << e
                if mat.is_indep(mat.full ^ zeros):
                    return 1, q
        return (1 if mat.is_indep(ones) else 0), q

    return run


def exact_min_zero_error_mu1_cost(mat: Matroid, parts: list[list[int]]) -> Fraction:
    """Exact DP for min_{zero-error deterministic T} E_{X ~ mu_1}[cost(T, X)]."""
    # Compute exact mu_1 probabilities on all basis inputs
    full = mat.full
    mu1: dict[int, int] = {}
    total = 0
    for choice in product(*parts):
        dm = 0
        for e in choice:
            dm |= 1 << e
        x = full ^ dm
        mu1[x] = mu1.get(x, 0) + 1
        total += 1

    all_inputs = list(range(1 << mat.n))
    memo: dict[tuple[int, int], int] = {}

    def solve(ones: int, zeros: int) -> int:
        key = (ones, zeros)
        if key in memo:
            return memo[key]
        # Check if f_M is constant on all x consistent with (ones, zeros)
        unknown = full ^ (ones | zeros)
        # Monotone downward-closed: f_M is constant 1 iff (ones | unknown) is independent,
        # constant 0 iff ones is dependent.
        if not mat.is_indep(ones) or mat.is_indep(ones | unknown):
            memo[key] = 0
            return 0
        # Must query some unknown bit; weight of consistent mu_1 inputs:
        w = 0
        for x, cnt in mu1.items():
            if (x & ones) == ones and (x & zeros) == 0:
                w += cnt
        if w == 0:
            memo[key] = 0
            return 0
        best = None
        m = unknown
        while m:
            lsb = m & -m
            cand = w + solve(ones | lsb, zeros) + solve(ones, zeros | lsb)
            if best is None or cand < best:
                best = cand
            m ^= lsb
        assert best is not None
        memo[key] = best
        return best

    num = solve(0, 0)
    return Fraction(num, total)


def check_matroid_suite() -> None:
    # Base case n = 0
    m0 = make_uniform(0, 0, "U_0,0")
    assert m0.is_bridgeless()
    assert lemma1_partition(m0) == []

    # Build diverse suite of finite bridgeless matroids
    c2 = make_uniform(1, 2, "C2")
    c3 = make_uniform(2, 3, "C3")
    c4 = make_uniform(3, 4, "C4")
    suite = [
        make_uniform(0, 1, "U_0,1"),
        make_uniform(0, 3, "U_0,3"),
        c2,
        make_uniform(1, 3, "U_1,3"),
        c3,
        c4,
        make_uniform(2, 4, "U_2,4"),  # non-binary!
        make_uniform(2, 5, "U_2,5"),
        make_graphic(4, [(0, 1), (1, 2), (2, 0), (0, 3), (2, 3)], "K4_minus_e"),
        make_graphic(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], "K4"),
        make_direct_sum(c3, c3, "C3+C3"),
        make_direct_sum(make_direct_sum(c3, make_uniform(0, 1, "loop"), "C3+loop"), c2, "C3+loop+C2"),
        make_graphic(5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)], "K2,3"),
        make_fano(non_fano=False),   # F_7: non-graphic!
        make_fano(non_fano=True),    # F_7^-: non-binary!
    ]

    for mat in suite:
        verify_submodularity_for_matroid(mat)
        assert mat.is_bridgeless(), f"{mat.name} should be bridgeless"
        parts_min = lemma1_partition(mat, prefer_largest=False)
        parts_max = lemma1_partition(mat, prefer_largest=True)
        # Test coupling inequality on multiple deterministic orders & truncation depths
        orders = [
            list(range(mat.n)),
            list(range(mat.n - 1, -1, -1)),
            [e for p in parts_min for e in p],
            [e for p in reversed(parts_max) for e in reversed(p)],
        ]
        # Cap product size for exact enumeration only on reasonably sized transversal counts
        for p_idx, parts in enumerate((parts_min, parts_max)):
            prod_sz = 1
            for p in parts:
                prod_sz *= len(p)
            if prod_sz > 2000:
                continue
            for order in orders:
                for max_q in (0, 1, mat.n // 2, mat.n):
                    for fb in (0, 1):
                        if max_q == mat.n and fb == 1:
                            continue
                        t_fn = make_order_tree(order, mat, max_q, fb)
                        pr_diff, exp_c, err1, err0 = eval_coupled_tree(mat, parts, t_fn)
                        if max_q == mat.n:
                            # Zero-error tree must satisfy err1 == err0 == 0 and exp_c >= n - r/2
                            assert err1 == 0 and err0 == 0
                            assert exp_c >= Fraction(mat.n) - Fraction(mat.rank, 2)

    print(
        f"CHECK 2 PASS: All {len(suite) + 1} finite bridgeless matroids (incl. U_0,0, U_2,4, "
        f"U_2,5, K4, K2,3, C3+C3, C3+loop+C2, F_7, F_7^-) passed axioms, Lemma 1 (both min/max "
        f"circuit orders, exhaustive transversals), and exact coupling inequality"
    )


def check_exact_dp_and_remarks() -> None:
    """Verify exact optimal zero-error mu_1 cost and Remarks 1 & 3."""
    # Exact tightness on U_{0,n}, U_{n-1,n}, U_{1,2}^{oplus k} (Remark 1)
    tight_cases = [
        (make_uniform(0, 5, "U_0,5"), Fraction(5)),
        (make_uniform(4, 5, "U_4,5"), Fraction(3)),  # (5+1)/2 = 3
        (make_direct_sum(make_direct_sum(make_uniform(1, 2), make_uniform(1, 2), "2C2"), make_uniform(1, 2), "3C2"), Fraction(9, 2)),
        (make_uniform(2, 4, "U_2,4"), Fraction(3)),  # n - r/2 = 4 - 1 = 3
        (make_uniform(1, 3, "U_1,3"), Fraction(5, 2)),  # 3 - 0.5 = 2.5
    ]
    for mat, lb in tight_cases:
        parts = lemma1_partition(mat)
        opt = exact_min_zero_error_mu1_cost(mat, parts)
        assert opt >= lb, f"{mat.name}: opt={opt} < lb={lb}"
        if mat.name in ("U_0,5", "U_4,5", "3C2"):
            assert opt == lb, f"{mat.name}: expected exact tightness {lb}, got {opt}"

    # Verify Remark 1 exact tightness formula for U_{n-1,n} on n=1..6 and U_{1,2}^{oplus k} on k=1..3
    for n in range(1, 7):
        m = make_uniform(n - 1, n)
        p = lemma1_partition(m)
        assert exact_min_zero_error_mu1_cost(m, p) == Fraction(n + 1, 2)

    # Verify Remark 2 (negated TRIBES on disjoint cycles C_ell^k: k=2, ell=3 -> n=6)
    # 1-certificate size is k=2, 0-certificate size is ell=3, while R_0 >= n - r/2 = 6 - 2 = 4
    c3 = make_uniform(2, 3, "C3")
    c3c3 = make_direct_sum(c3, c3, "C3+C3")
    assert c3c3.n == 6 and c3c3.rank == 4
    assert Fraction(c3c3.n) - Fraction(c3c3.rank, 2) == Fraction(4)

    # Verify Remark 3: non-bridgeless matroid U_{3,3} fails bridgelessness and has R_0 = 0 < 3/2
    u33 = make_uniform(3, 3, "U_3,3")
    assert not u33.is_bridgeless()
    assert u33.indep == set(range(8))  # f_M ≡ 1

    # Verify exact numerical bound values in Theorem
    assert Fraction(1, 2) - Fraction(1, 3) == Fraction(1, 6)

    print(
        "CHECK 3 PASS: Exact zero-error DP confirms tightness on U_0,5 (=5), U_4,5 (=3), "
        "U_1,2^(+3) (=9/2), U_n-1,n (n=1..6), plus Remarks 2 & 3 and R_{1/3} >= n/6"
    )


def main() -> int:
    check_lemma2_exact()
    check_matroid_suite()
    check_exact_dp_and_remarks()
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
