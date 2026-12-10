#!/usr/bin/env python3
"""
Exact pure-stdlib verification suite for:
  targets/arvind-1511.02308-narrow-smabp-per
  (Resolution of Arvind-Raja arXiv:1511.02308v1 Section 6 Open Question 2,
   plus unrestricted Sum-of-ROABP bounds for PER_n/DET_n, middle-layer
   n^{1/2-eps}-type-width smABP bounds, and the cyclic-interval barrier for Q1.)

Zero float, zero complex, zero ast.Div, zero negative ast.Pow, pure stdlib only.
Run with:
  .venv/bin/python -B -W error -u targets/arvind-1511.02308-narrow-smabp-per/verify.py
"""

from fractions import Fraction
import itertools
import math
import random


# =============================================================================
# Exact Linear Algebra Helpers (Fraction, GF(p), and GF(2^4))
# =============================================================================

def frac_div(a, b):
    """Exact division of two Fraction objects without ast.Div."""
    assert b != 0, "division by zero"
    return a * Fraction(b.denominator, b.numerator)


def mat_rank_fraction(mat):
    """Exact matrix rank over Q via Gaussian elimination with Fraction."""
    rows = len(mat)
    if rows == 0:
        return 0
    cols = len(mat[0])
    A = [[Fraction(x) for x in row] for row in mat]
    r = 0
    for c in range(cols):
        pivot = None
        for i in range(r, rows):
            if A[i][c] != 0:
                pivot = i
                break
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        pv = A[r][c]
        for i in range(r + 1, rows):
            if A[i][c] != 0:
                factor = frac_div(A[i][c], pv)
                for j in range(c, cols):
                    A[i][j] = A[i][j] - factor * A[r][j]
        r += 1
        if r == rows:
            break
    return r


def mat_det_fraction(mat):
    """Exact determinant of a square integer/Fraction matrix over Q."""
    n = len(mat)
    A = [[Fraction(x) for x in row] for row in mat]
    sign = 1
    det = Fraction(1)
    for c in range(n):
        pivot = None
        for i in range(c, n):
            if A[i][c] != 0:
                pivot = i
                break
        if pivot is None:
            return Fraction(0)
        if pivot != c:
            A[c], A[pivot] = A[pivot], A[c]
            sign = -sign
        pv = A[c][c]
        det = det * pv
        for i in range(c + 1, n):
            if A[i][c] != 0:
                factor = frac_div(A[i][c], pv)
                for j in range(c, n):
                    A[i][j] = A[i][j] - factor * A[c][j]
    return det * sign


def mat_rank_mod_p(mat, p):
    """Exact matrix rank over GF(p) for prime p."""
    rows = len(mat)
    if rows == 0:
        return 0
    cols = len(mat[0])
    A = [[x % p for x in row] for row in mat]
    r = 0
    for c in range(cols):
        pivot = None
        for i in range(r, rows):
            if A[i][c] != 0:
                pivot = i
                break
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        inv_pv = pow(A[r][c], p - 2, p)
        for i in range(r + 1, rows):
            if A[i][c] != 0:
                factor = (A[i][c] * inv_pv) % p
                for j in range(c, cols):
                    A[i][j] = (A[i][j] - factor * A[r][j]) % p
        r += 1
        if r == rows:
            break
    return r


# Explicit GF(16) = GF(2)[t] / (t^4 + t + 1) represented as integers 0..15
GF16_MOD = 0b10011


def gf16_mul(a, b):
    res = 0
    x = a
    y = b
    while y:
        if y & 1:
            res ^= x
        x <<= 1
        if x & 0b10000:
            x ^= GF16_MOD
        y >>= 1
    return res


def gf16_inv(a):
    assert a != 0
    # In GF(16)* of order 15, a^{-1} = a^{14}
    res = 1
    base = a
    exp = 14
    while exp:
        if exp & 1:
            res = gf16_mul(res, base)
        base = gf16_mul(base, base)
        exp >>= 1
    assert gf16_mul(a, res) == 1
    return res


def mat_rank_gf16(mat):
    """Exact matrix rank over GF(16)."""
    rows = len(mat)
    if rows == 0:
        return 0
    cols = len(mat[0])
    A = [[x for x in row] for row in mat]
    r = 0
    for c in range(cols):
        pivot = None
        for i in range(r, rows):
            if A[i][c] != 0:
                pivot = i
                break
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        inv_pv = gf16_inv(A[r][c])
        for i in range(r + 1, rows):
            if A[i][c] != 0:
                factor = gf16_mul(A[i][c], inv_pv)
                for j in range(c, cols):
                    A[i][j] ^= gf16_mul(factor, A[r][j])
        r += 1
        if r == rows:
            break
    return r


def perm_exact_int(M):
    """Exact permanent of a square integer matrix via Ryser's formula (zero floats)."""
    n = len(M)
    if n == 0:
        return 1
    total = 0
    # Ryser: per(M) = (-1)^n sum_{S subset [n]} (-1)^|S| prod_i (sum_{j in S} M[i][j])
    for mask in range(1, 1 << n):
        prod = 1
        for i in range(n):
            s = 0
            row = M[i]
            m = mask
            j = 0
            while m:
                if m & 1:
                    s += row[j]
                m >>= 1
                j += 1
            prod *= s
            if prod == 0:
                break
        bits = mask.bit_count()
        if (n - bits) & 1:
            total -= prod
        else:
            total += prod
    return total


def perm_exact_gf16(M):
    """Exact permanent (= determinant) over GF(16) (characteristic 2)."""
    n = len(M)
    if n == 0:
        return 1
    # In char 2, per == det! Use Gaussian elimination in GF(16).
    A = [[x for x in row] for row in M]
    det = 1
    for c in range(n):
        pivot = None
        for i in range(c, n):
            if A[i][c] != 0:
                pivot = i
                break
        if pivot is None:
            return 0
        if pivot != c:
            A[c], A[pivot] = A[pivot], A[c]
        pv = A[c][c]
        det = gf16_mul(det, pv)
        inv_pv = gf16_inv(pv)
        for i in range(c + 1, n):
            if A[i][c] != 0:
                factor = gf16_mul(A[i][c], inv_pv)
                for j in range(c, n):
                    A[i][j] ^= gf16_mul(factor, A[c][j])
    return det


def perm_det_by_definition(M_entries, is_det):
    """
    Brute-force exact permanent or determinant by summing over ALL n! permutations
    of a matrix whose entries are dicts {monomial_tuple: int_coeff}.
    Only used for small n <= 6 to cross-check direct definition against Laplace/Ryser.
    """
    n = len(M_entries)
    out = {}
    for p in itertools.permutations(range(n)):
        # Quick zero check
        ok = True
        for i in range(n):
            if not M_entries[i][p[i]]:
                ok = False
                break
        if not ok:
            continue
        sgn = 1
        if is_det:
            inv = 0
            for i in range(n):
                for j in range(i + 1, n):
                    if p[i] > p[j]:
                        inv += 1
            if inv & 1:
                sgn = -1
        # Multiply sparse polynomials along permutation
        acc = {(): sgn}
        for i in range(n):
            entry = M_entries[i][p[i]]
            nxt = {}
            for m1, c1 in acc.items():
                for m2, c2 in entry.items():
                    m = tuple(sorted(m1 + m2))
                    nxt[m] = nxt.get(m, 0) + c1 * c2
                    if nxt[m] == 0:
                        del nxt[m]
            acc = nxt
            if not acc:
                break
        for m, c in acc.items():
            out[m] = out.get(m, 0) + c
            if out[m] == 0:
                del out[m]
    return out


# =============================================================================
# Suite 1: Lemma 1 (Partition-Independent Full-Rank Projection M(Z, Y))
# =============================================================================

def build_Y0_for_partition(d, P, N):
    """Construct the exact 0-1 matrix Y_0 (d x 2d) for balanced partition (P, N)."""
    half = d // 2
    assert len(P) == half and len(N) == half
    Y0 = [[0] * (2 * d) for _ in range(d)]
    for t in range(half):
        p_t = P[t]
        q_t = N[t]
        # Row 2t: 1 in columns 2*p_t and 2*q_t
        Y0[2 * t][2 * p_t] = 1
        Y0[2 * t][2 * q_t] = 1
        # Row 2t+1: 1 in columns 2*p_t+1 and 2*q_t+1
        Y0[2 * t + 1][2 * p_t + 1] = 1
        Y0[2 * t + 1][2 * q_t + 1] = 1
    return Y0


def eval_Q_coeffs_from_Y(d, Y_mat, is_det, mod_p=None, is_gf16=False):
    """
    Compute exact coefficients of Q(Z, Y) = PER_{2d}(M(Z,Y)) or DET_{2d}(M(Z,Y))
    indexed by bit-tuple b in {0, 1}^d (selecting z_{a, b_a} in col 2a + b_a).
    Note: for DET, moving column 2a + b_a into row a introduces a sign
    determined by the permutation of columns! Let's compute the exact sign carefully:
    in M(Z, Y), row a picks column c_a = 2*a + b_a (0-indexed), and rows d..2d-1
    pick the remaining columns R(b) in increasing order. The inversion count of
    [c_0, ..., c_{d-1}] + R(b) determines the sign of the minor!
    """
    coeffs = {}
    for b in itertools.product((0, 1), repeat=d):
        chosen = [2 * a + b[a] for a in range(d)]
        chosen_set = set(chosen)
        rem = [col for col in range(2 * d) if col not in chosen_set]
        sub = [[Y_mat[i][col] for col in rem] for i in range(d)]
        if is_gf16:
            val = perm_exact_gf16(sub)
        elif is_det:
            det_sub = mat_det_fraction(sub)
            assert det_sub.denominator == 1
            val = det_sub.numerator
            # Sign of column permutation (chosen + rem)
            perm_cols = chosen + rem
            inv = 0
            for i in range(2 * d):
                for j in range(i + 1, 2 * d):
                    if perm_cols[i] > perm_cols[j]:
                        inv += 1
            if inv & 1:
                val = -val
            if mod_p is not None:
                val %= mod_p
        else:
            val = perm_exact_int(sub)
            if mod_p is not None:
                val %= mod_p
        coeffs[b] = val
    return coeffs


def build_partial_deriv_matrix(d, coeffs, P, N):
    """Build the 2^{d/2} x 2^{d/2} partial derivative matrix M_{P|N}(Q)."""
    half = d // 2
    rows_idx = list(itertools.product((0, 1), repeat=half))
    cols_idx = list(itertools.product((0, 1), repeat=half))
    M = []
    for bp in rows_idx:
        row = []
        for bn in cols_idx:
            b = [0] * d
            for idx_i, a in enumerate(P):
                b[a] = bp[idx_i]
            for idx_j, a in enumerate(N):
                b[a] = bn[idx_j]
            row.append(coeffs[tuple(b)])
        M.append(row)
    return M


def suite1_lemma1_full_rank_projection():
    # 1A: Cross-check brute-force n! definition for n = 4, 5, 6 (d = 2, c = 0, 1, 2)
    # against Laplace formula and verify exact det in {-1, +1} for all balanced partitions.
    for n in (4, 5, 6):
        d = 2 * (n // 4)
        c = n - 2 * d
        assert d == 2
        for P in itertools.combinations(range(d), d // 2):
            N = tuple(a for a in range(d) if a not in P)
            Y0 = build_Y0_for_partition(d, P, N)
            # Build n x n symbolic matrix M(Z, Y0)
            M_sym = [[{} for _ in range(n)] for _ in range(n)]
            for a in range(d):
                M_sym[a][2 * a] = {((a, 0),): 1}
                M_sym[a][2 * a + 1] = {((a, 1),): 1}
            for i in range(d):
                for j in range(2 * d):
                    if Y0[i][j] != 0:
                        M_sym[d + i][j] = {(): Y0[i][j]}
            for l in range(c):
                M_sym[2 * d + l][2 * d + l] = {(): 1}

            for is_det in (False, True):
                poly = perm_det_by_definition(M_sym, is_det=is_det)
                # Verify strict set-multilinearity over Z_0, ..., Z_{d-1}
                for mon in poly:
                    assert len(mon) == d
                    assert [v[0] for v in mon] == list(range(d))
                coeffs_def = {}
                for b in itertools.product((0, 1), repeat=d):
                    mon = tuple((a, b[a]) for a in range(d))
                    coeffs_def[b] = poly.get(mon, 0)
                coeffs_fast = eval_Q_coeffs_from_Y(d, Y0, is_det=is_det)
                assert coeffs_def == coeffs_fast, f"Mismatch at n={n}, is_det={is_det}"
                mat = build_partial_deriv_matrix(d, coeffs_def, P, N)
                det_val = mat_det_fraction(mat)
                assert det_val in (Fraction(1), Fraction(-1)), f"Unexpected det={det_val}"

    # 1B: Symbolic determinant check in Z[Y] for d = 2 (n = 4) for both PER_4 and DET_4
    # M(Z, Y) has Y = [[y00..y03], [y10..y13]].
    # Compute exact 2x2 matrix entries in Z[Y] via brute-force 4! permutations.
    M_full_sym = [[{} for _ in range(4)] for _ in range(4)]
    M_full_sym[0][0] = {(("z", 0, 0),): 1}
    M_full_sym[0][1] = {(("z", 0, 1),): 1}
    M_full_sym[1][2] = {(("z", 1, 0),): 1}
    M_full_sym[1][3] = {(("z", 1, 1),): 1}
    for i in range(2):
        for j in range(4):
            M_full_sym[2 + i][j] = {(("y", i, j),): 1}

    def poly_mul(p1, p2):
        res = {}
        for m1, c1 in p1.items():
            for m2, c2 in p2.items():
                m = tuple(sorted(m1 + m2))
                res[m] = res.get(m, 0) + c1 * c2
                if res[m] == 0:
                    del res[m]
        return res

    def poly_sub(p1, p2):
        res = dict(p1)
        for m, c in p2.items():
            res[m] = res.get(m, 0) - c
            if res[m] == 0:
                del res[m]
        return res

    for is_det, expected_eval in ((False, -1), (True, 1)):
        Q_sym = perm_det_by_definition(M_full_sym, is_det=is_det)
        # Extract 2x2 matrix entries as polynomials in Y
        entries = [[{}, {}], [{}, {}]]
        for mon, coeff in Q_sym.items():
            z_part = [v for v in mon if v[0] == "z"]
            y_part = tuple(v for v in mon if v[0] == "y")
            assert len(z_part) == 2 and z_part[0][1] == 0 and z_part[1][1] == 1
            b0, b1 = z_part[0][2], z_part[1][2]
            entries[b0][b1][y_part] = entries[b0][b1].get(y_part, 0) + coeff
        det_Y = poly_sub(
            poly_mul(entries[0][0], entries[1][1]),
            poly_mul(entries[0][1], entries[1][0]),
        )
        assert len(det_Y) > 0, "Symbolic determinant vanished over Z"
        # Check non-vanishing mod 2 as well
        det_Y_mod2 = {m: c % 2 for m, c in det_Y.items() if c % 2 != 0}
        assert len(det_Y_mod2) > 0, "Symbolic determinant vanished mod 2"
        # Evaluate det_Y at Y0 for P=(0,), N=(1,)
        Y0 = build_Y0_for_partition(2, (0,), (1,))
        val_at_Y0 = 0
        for mon, coeff in det_Y.items():
            prod = coeff
            for _, i, j in mon:
                prod *= Y0[i][j]
            val_at_Y0 += prod
        assert val_at_Y0 == expected_eval, f"Expected {expected_eval}, got {val_at_Y0}"

    # 1C: d = 4 (n = 8) — verify ALL 6 balanced partitions via Y_0 over Z (det in {-1,+1})
    # AND verify a SINGLE deterministic matrix Y_1 gives simultaneous full rank 4 across
    # ALL 6 balanced partitions over Q, GF(3), GF(5), GF(7), GF(17), AND GF(16) (char 2)!
    d = 4
    all_parts = list(itertools.combinations(range(d), d // 2))
    assert len(all_parts) == 6
    for P in all_parts:
        N = tuple(a for a in range(d) if a not in P)
        Y0 = build_Y0_for_partition(d, P, N)
        for is_det in (False, True):
            coeffs = eval_Q_coeffs_from_Y(d, Y0, is_det=is_det)
            mat = build_partial_deriv_matrix(d, coeffs, P, N)
            det_val = mat_det_fraction(mat)
            assert det_val in (Fraction(1), Fraction(-1))
            assert mat_rank_mod_p(mat, 2) == 4

    # Single matrix Y_1 over Z (deterministic seed) achieving simultaneous full rank over Q and GF(p)
    rng = random.Random(20261209)
    Y1_int = [[rng.randint(1, 16) for _ in range(2 * d)] for _ in range(d)]
    for is_det in (False, True):
        coeffs_Q = eval_Q_coeffs_from_Y(d, Y1_int, is_det=is_det)
        for P in all_parts:
            N = tuple(a for a in range(d) if a not in P)
            mat = build_partial_deriv_matrix(d, coeffs_Q, P, N)
            assert mat_rank_fraction(mat) == 4
            assert mat_rank_mod_p(mat, 17) == 4

    # Single matrix Y_1 over GF(16) (char 2!) achieving simultaneous full rank across all 6 partitions
    Y1_gf16 = None
    for seed in range(100):
        r2 = random.Random(1000 + seed)
        cand = [[r2.randint(0, 15) for _ in range(2 * d)] for _ in range(d)]
        coeffs_gf16 = eval_Q_coeffs_from_Y(d, cand, is_det=True, is_gf16=True)
        if all(
            mat_rank_gf16(
                build_partial_deriv_matrix(
                    d, coeffs_gf16, P, tuple(a for a in range(d) if a not in P)
                )
            )
            == 4
            for P in all_parts
        ):
            Y1_gf16 = cand
            break
    assert Y1_gf16 is not None, "Failed to find simultaneous GF(16) witness for d=4"

    # 1D: d = 6 (n = 12) — check all 20 balanced partitions with Y_0 give exact det in {-1, +1}
    d6 = 6
    parts6 = list(itertools.combinations(range(d6), 3))
    assert len(parts6) == 20
    for P in parts6:
        N = tuple(a for a in range(d6) if a not in P)
        Y0 = build_Y0_for_partition(d6, P, N)
        # Fast exact check: for Y0 block-diagonal, verify exact 8x8 matrix is a signed permutation
        # matrix for both PER and DET (using Ryser / Fraction det on 6x6 submatrices).
        for is_det in (False, True):
            coeffs = eval_Q_coeffs_from_Y(d6, Y0, is_det=is_det)
            mat = build_partial_deriv_matrix(d6, coeffs, P, N)
            # Check each row and column has a unique nonzero entry in {-1, +1}
            for row in mat:
                nz = [x for x in row if x != 0]
                assert len(nz) == 1 and nz[0] in (1, -1)
            for col_i in range(8):
                nz = [mat[r_i][col_i] for r_i in range(8) if mat[r_i][col_i] != 0]
                assert len(nz) == 1 and nz[0] in (1, -1)
            assert mat_det_fraction(mat) in (Fraction(1), Fraction(-1))

    print("Suite 1 (Lemma 1: Partition-independent full-rank projection M(Z,Y) for PER & DET over Q, GF(p), GF(16)): PASS")


# =============================================================================
# Suite 2: Lemma 2 (Laminar Uniqueness & Proof-Tree-Type Decomposition)
# =============================================================================

def enumerate_all_binary_trees(leaves):
    """Enumerate all unordered full binary trees (as frozenset of index-set frozensets) on `leaves`."""
    leaves = tuple(sorted(leaves))
    if len(leaves) == 1:
        return [frozenset([frozenset(leaves)])]
    out = []
    # Break symmetry: fix leaves[0] in left subtree
    first = leaves[0]
    rest = leaves[1:]
    for k in range(len(rest)):
        for sub in itertools.combinations(rest, k):
            left = (first,) + sub
            right = tuple(x for x in rest if x not in sub)
            L_trees = enumerate_all_binary_trees(left)
            R_trees = enumerate_all_binary_trees(right)
            root_set = frozenset(leaves)
            for lt in L_trees:
                for rt in R_trees:
                    out.append(lt | rt | frozenset([root_set]))
    return out


class SMCircuit:
    """
    Set-multilinear arithmetic circuit (DAG) over integer/GF coefficients with:
      - 'var' gates: leaf (var_set_idx, var_local_idx)
      - 'add' gates: weighted sum [(child_id, weight), ...] with same index set I
      - 'mul' gates: product (child1_id, child2_id) with disjoint index sets I1, I2
    """

    def __init__(self):
        self.gates = []  # list of dicts: {'op', 'I', 'inputs'}
        self.output = None

    def add_var(self, set_idx, local_idx):
        gid = len(self.gates)
        self.gates.append({"op": "var", "I": frozenset([set_idx]), "inputs": (set_idx, local_idx)})
        return gid

    def add_sum(self, index_set, weighted_children):
        for ch, _ in weighted_children:
            assert self.gates[ch]["I"] == index_set
        gid = len(self.gates)
        self.gates.append({"op": "add", "I": index_set, "inputs": list(weighted_children)})
        return gid

    def add_mul(self, c1, c2):
        I1 = self.gates[c1]["I"]
        I2 = self.gates[c2]["I"]
        assert I1.isdisjoint(I2)
        gid = len(self.gates)
        self.gates.append({"op": "mul", "I": I1 | I2, "inputs": (c1, c2)})
        return gid

    def eval_poly(self, root_id=None, gate_overrides=None):
        """
        Evaluate exact set-multilinear polynomial as dict {tuple_of_(set, local): int_coeff}.
        gate_overrides: dict {gid: {mon: coeff}} overriding gate output.
        """
        if root_id is None:
            root_id = self.output
        if gate_overrides is None:
            gate_overrides = {}
        memo = {}

        def rec(gid):
            if gid in memo:
                return memo[gid]
            if gid in gate_overrides:
                memo[gid] = gate_overrides[gid]
                return memo[gid]
            g = self.gates[gid]
            op = g["op"]
            if op == "var":
                res = {(g["inputs"],): 1}
            elif op == "add":
                res = {}
                for ch, w in g["inputs"]:
                    if w == 0:
                        continue
                    sub = rec(ch)
                    for m, c in sub.items():
                        nv = res.get(m, 0) + w * c
                        if nv == 0:
                            res.pop(m, None)
                        else:
                            res[m] = nv
            elif op == "mul":
                p1 = rec(g["inputs"][0])
                p2 = rec(g["inputs"][1])
                res = {}
                for m1, c1 in p1.items():
                    for m2, c2 in p2.items():
                        m = tuple(sorted(m1 + m2))
                        nv = res.get(m, 0) + c1 * c2
                        if nv == 0:
                            res.pop(m, None)
                        else:
                            res[m] = nv
            else:
                raise ValueError(op)
            memo[gid] = res
            return res

        return rec(root_id)


def build_random_upt_dag(tree_nodes, rng, num_vars_per_set=2, reuse_width=3):
    """
    Build a rich random set-multilinear DAG (with shared gates, +-gate chains,
    and multiple x-gates per index set) whose unique proof-tree type is `tree_nodes`.
    Returns (circuit, mul_gates_by_I).
    """
    C = SMCircuit()
    # Recover child pairs of every internal set in tree_nodes
    children_map = {}
    sets_sorted = sorted(tree_nodes, key=len)
    for S in sets_sorted:
        if len(S) == 1:
            continue
        found = None
        for A in sets_sorted:
            if len(A) >= len(S):
                break
            if A.issubset(S):
                B = S - A
                if B in tree_nodes:
                    found = (A, B)
                    break
        assert found is not None
        children_map[S] = found

    gates_by_I = {}
    mul_gates_by_I = {}
    for S in sets_sorted:
        if len(S) == 1:
            idx = next(iter(S))
            v_ids = [C.add_var(idx, loc) for loc in range(num_vars_per_set)]
            # Also add a linear-combination + gate layer
            add_ids = []
            for _ in range(reuse_width):
                terms = [(vid, rng.randint(-3, 3)) for vid in v_ids]
                add_ids.append(C.add_sum(S, terms))
            gates_by_I[S] = v_ids + add_ids
        else:
            A, B = children_map[S]
            m_ids = []
            for _ in range(reuse_width):
                c1 = rng.choice(gates_by_I[A])
                c2 = rng.choice(gates_by_I[B])
                m_ids.append(C.add_mul(c1, c2))
            mul_gates_by_I[S] = list(m_ids)
            # Create a 2-layer chain of +-gates above the x-gates for index set S
            add1 = []
            for _ in range(reuse_width):
                terms = [(mid, rng.randint(-2, 2)) for mid in m_ids]
                add1.append(C.add_sum(S, terms))
            add2 = []
            for _ in range(reuse_width):
                pool = m_ids + add1
                terms = [(gid, rng.randint(-2, 2)) for gid in pool]
                add2.append(C.add_sum(S, terms))
            gates_by_I[S] = m_ids + add1 + add2

    root_S = sets_sorted[-1]
    C.output = C.add_sum(root_S, [(gid, rng.randint(-2, 2)) for gid in gates_by_I[root_S]])
    return C, mul_gates_by_I, children_map


def suite2_lemma2_laminar_and_pt_decomp():
    # 2A: Exhaustive laminar uniqueness for all binary trees on d = 2, 3, 4, 5 leaves
    # (counts: 1, 3, 15, 105 = (2d-3)!!)
    expected_counts = {2: 1, 3: 3, 4: 15, 5: 105}
    for d, exp_cnt in expected_counts.items():
        trees = enumerate_all_binary_trees(range(d))
        assert len(trees) == exp_cnt
        # Verify distinct trees have distinct laminar families (neither subset of other)
        assert len(set(trees)) == exp_cnt
        for T in trees:
            # Verify every internal S in T has a UNIQUE unordered split A u B = S with A, B in T
            for S in T:
                if len(S) < 2:
                    continue
                splits = set()
                for A in T:
                    if 0 < len(A) < len(S) and A.issubset(S):
                        B = S - A
                        if B in T:
                            splits.add(frozenset([A, B]))
                assert len(splits) == 1, f"Non-unique split in laminar family: {S} -> {splits}"

    # 2B: Multi-proof-tree-type DAG decomposition C = sum_i C_i (exact polynomial identity!)
    rng = random.Random(42)
    trees4 = enumerate_all_binary_trees(range(4))
    chosen_trees = [trees4[0], trees4[4], trees4[9], trees4[14]]
    # Build a single combined DAG sharing input variables and some common sub-index-sets!
    C = SMCircuit()
    vars_by_i = {i: [C.add_var(i, loc) for loc in range(2)] for i in range(4)}
    # Collect all internal sets appearing in chosen_trees and their allowed splits
    splits_by_S = {}
    for T in chosen_trees:
        for S in T:
            if len(S) < 2:
                continue
            for A in T:
                if 0 < len(A) < len(S) and A.issubset(S) and (S - A) in T:
                    splits_by_S.setdefault(S, set()).add(frozenset([A, S - A]))

    gates_by_I = {frozenset([i]): list(vars_by_i[i]) for i in range(4)}
    for sz in (2, 3, 4):
        for S, sp_set in splits_by_S.items():
            if len(S) != sz:
                continue
            m_ids = []
            for sp in sp_set:
                A, B = tuple(sp)
                for _ in range(2):
                    m_ids.append(C.add_mul(rng.choice(gates_by_I[A]), rng.choice(gates_by_I[B])))
            # Add +-gates mixing the different splits (valid in general multi-PT DAG!)
            a_ids = [C.add_sum(S, [(m, rng.randint(-2, 2)) for m in m_ids]) for _ in range(2)]
            gates_by_I[S] = m_ids + a_ids
    root_S = frozenset(range(4))
    C.output = C.add_sum(root_S, [(g, rng.randint(-2, 2)) for g in gates_by_I[root_S]])

    # Enumerate ALL syntactic proof-tree types actually reachable in C
    def reachable_pt_types(circuit, gid, memo_pt):
        if gid in memo_pt:
            return memo_pt[gid]
        g = circuit.gates[gid]
        if g["op"] == "var":
            res = {frozenset([g["I"]])}
        elif g["op"] == "add":
            res = set()
            for ch, w in g["inputs"]:
                if w != 0:
                    res |= reachable_pt_types(circuit, ch, memo_pt)
        else:
            t1 = reachable_pt_types(circuit, g["inputs"][0], memo_pt)
            t2 = reachable_pt_types(circuit, g["inputs"][1], memo_pt)
            res = {a | b | frozenset([g["I"]]) for a in t1 for b in t2}
        memo_pt[gid] = res
        return res

    all_types = list(reachable_pt_types(C, C.output, {}))
    assert len(all_types) >= 4

    # Extract C_i for each T_i in all_types by zeroing gates whose I_v not in L(T_i)
    poly_total = C.eval_poly()
    poly_sum = {}
    for T_i in all_types:
        overrides = {}
        for gid, g in enumerate(C.gates):
            if g["I"] not in T_i:
                overrides[gid] = {}
        p_i = C.eval_poly(gate_overrides=overrides)
        for m, coeff in p_i.items():
            nv = poly_sum.get(m, 0) + coeff
            if nv == 0:
                poly_sum.pop(m, None)
            else:
                poly_sum[m] = nv
    assert poly_sum == poly_total, "Laminar proof-tree-type decomposition failed!"

    # 2C: Substitution preservation (collapsing non-Z rows {3, 4, 5} to constants in a 6-row UPT DAG)
    root6, ch6, par6, nodes6 = random_binary_tree_structure(6, rng)
    C6, _, _ = build_random_upt_dag(nodes6, rng, num_vars_per_set=2, reuse_width=2)
    # Assign concrete integer constants to all variables in rows 3, 4, 5
    const_vals = {(row, loc): rng.randint(-3, 3) for row in (3, 4, 5) for loc in (0, 1)}
    # Evaluate C6 directly and substitute rows 3, 4, 5
    full_p6 = C6.eval_poly()
    sub_direct = {}
    for mon, coeff in full_p6.items():
        z_mon = []
        factor = coeff
        for r_idx, loc in mon:
            if r_idx < 3:
                z_mon.append((r_idx, loc))
            else:
                factor *= const_vals[(r_idx, loc)]
        if factor != 0:
            zm = tuple(sorted(z_mon))
            nv = sub_direct.get(zm, 0) + factor
            if nv == 0:
                sub_direct.pop(zm, None)
            else:
                sub_direct[zm] = nv

    # Now collapse C6 bottom-up into a UPT DAG on rows {0, 1, 2}:
    # gates with J_v = I_v & {0,1,2} == empty evaluate to constants;
    # x-gates with one empty-J child become unary weighted +-gates.
    active = frozenset((0, 1, 2))
    C_red = SMCircuit()
    scalar_val = {}
    red_id = {}
    for gid, g in enumerate(C6.gates):
        J = g["I"] & active
        op = g["op"]
        if not J:
            if op == "var":
                scalar_val[gid] = const_vals[g["inputs"]]
            elif op == "add":
                scalar_val[gid] = sum(w * scalar_val[ch] for ch, w in g["inputs"])
            else:
                scalar_val[gid] = scalar_val[g["inputs"][0]] * scalar_val[g["inputs"][1]]
        else:
            if op == "var":
                red_id[gid] = C_red.add_var(g["inputs"][0], g["inputs"][1])
            elif op == "add":
                red_id[gid] = C_red.add_sum(J, [(red_id[ch], w) for ch, w in g["inputs"]])
            else:
                c1, c2 = g["inputs"]
                J1 = C6.gates[c1]["I"] & active
                J2 = C6.gates[c2]["I"] & active
                if not J1:
                    red_id[gid] = C_red.add_sum(J, [(red_id[c2], scalar_val[c1])])
                elif not J2:
                    red_id[gid] = C_red.add_sum(J, [(red_id[c1], scalar_val[c2])])
                else:
                    red_id[gid] = C_red.add_mul(red_id[c1], red_id[c2])
    C_red.output = red_id[C6.output]
    assert C_red.eval_poly() == sub_direct, "Substitution collapse mismatch!"
    # Verify C_red has UNIQUE proof-tree type equal to T6|_{0,1,2}
    red_types = reachable_pt_types(C_red, C_red.output, {})
    assert len(red_types) <= 1, f"Expected unique PT type after restriction, got {len(red_types)}"
    expected_T_red = frozenset(S & active for S in nodes6 if S & active)
    if red_types:
        assert next(iter(red_types)) == expected_T_red

    print("Suite 2 (Lemma 2: Exhaustive laminar uniqueness d<=5, multi-PT DAG decomp & substitution collapse): PASS")


# =============================================================================
# Suite 3: Lemma 3 (Direct LCA-Closure Tree-Cluster Factorization on DAGs)
# =============================================================================

def random_binary_tree_structure(d, rng):
    """
    Generate a random full binary tree on leaves 0..d-1.
    Returns (root_set, children_map, parent_map, all_nodes).
    """
    all_nodes = []
    children_map = {}
    parent_map = {}

    def build(items):
        S = frozenset(items)
        all_nodes.append(S)
        if len(items) == 1:
            return S
        k = rng.randint(1, len(items) - 1)
        left = build(items[:k])
        right = build(items[k:])
        children_map[S] = (left, right)
        parent_map[left] = S
        parent_map[right] = S
        return S

    items = list(range(d))
    rng.shuffle(items)
    root = build(items)
    return root, children_map, parent_map, frozenset(all_nodes)


def balanced_binary_tree_structure(d):
    all_nodes = []
    children_map = {}
    parent_map = {}

    def build(items):
        S = frozenset(items)
        all_nodes.append(S)
        if len(items) == 1:
            return S
        mid = len(items) // 2
        left = build(items[:mid])
        right = build(items[mid:])
        children_map[S] = (left, right)
        parent_map[left] = S
        parent_map[right] = S
        return S

    root = build(list(range(d)))
    return root, children_map, parent_map, frozenset(all_nodes)


def caterpillar_binary_tree_structure(d):
    all_nodes = []
    children_map = {}
    parent_map = {}
    cur = frozenset([0])
    all_nodes.append(cur)
    for i in range(1, d):
        leaf = frozenset([i])
        all_nodes.append(leaf)
        nxt = cur | leaf
        all_nodes.append(nxt)
        children_map[nxt] = (cur, leaf)
        parent_map[cur] = nxt
        parent_map[leaf] = nxt
        cur = nxt
    return cur, children_map, parent_map, frozenset(all_nodes)


def lca_cluster_decomposition(root, children_map, parent_map, r):
    """
    Implement Lemma 3 greedy marking + LCA closure M* = LCA_T(M) u {root}.
    Returns (M, M_star, ch_Mstar, L_u_map).
    """
    # Compute depth and post-order traversal
    depth = {root: 0}
    postorder = []

    def dfs(u):
        if u in children_map:
            l, ri = children_map[u]
            depth[l] = depth[u] + 1
            depth[ri] = depth[u] + 1
            dfs(l)
            dfs(ri)
        postorder.append(u)

    dfs(root)

    # Greedy bottom-up marking: track unmarked count at each node
    marked_leaves = set()
    M = []

    def unmarked_count(u):
        return len(u - marked_leaves)

    while unmarked_count(root) >= r:
        # Pick deepest node u with unmarked_count(u) >= r
        best_u = None
        best_depth = -1
        for u in postorder:
            if unmarked_count(u) >= r and depth[u] > best_depth:
                best_depth = depth[u]
                best_u = u
        assert best_u is not None
        cnt = unmarked_count(best_u)
        assert r <= cnt <= 2 * r - 2
        assert len(best_u) >= 2
        M.append(best_u)
        marked_leaves |= set(best_u)

    # LCA closure of M u {root}
    def ancestors(u):
        anc = []
        cur = u
        while True:
            anc.append(cur)
            if cur == root:
                break
            cur = parent_map[cur]
        return anc

    def lca(u, v):
        anc_u = set(ancestors(u))
        cur = v
        while cur not in anc_u:
            cur = parent_map[cur]
        return cur

    M_star = set(M)
    M_star.add(root)
    for u in M:
        for v in M:
            M_star.add(lca(u, v))

    # Build compressed tree edges ch_Mstar[u] = maximal proper descendants of u in M_star
    ch_Mstar = {u: [] for u in M_star}
    for u in M_star:
        if u == root:
            continue
        cur = parent_map[u]
        while cur not in M_star:
            cur = parent_map[cur]
        ch_Mstar[cur].append(u)

    # Leaf clusters L_u = u \ union_{u' in ch_Mstar[u]} u'
    L_u_map = {}
    for u in M_star:
        covered = set()
        for ch in ch_Mstar[u]:
            covered |= set(ch)
        L_u_map[u] = frozenset(set(u) - covered)

    return M, M_star, ch_Mstar, L_u_map


def suite3_lemma3_tree_cluster_dag_factorization():
    rng = random.Random(2026)

    # 3A: Combinatorial invariants across balanced, caterpillar, and random binary trees
    checked_trees = 0
    for d in (8, 12, 16, 24, 32, 64):
        structures = [
            balanced_binary_tree_structure(d),
            caterpillar_binary_tree_structure(d),
        ] + [random_binary_tree_structure(d, rng) for _ in range(18)]
        r_vals = [r for r in (2, 3, 4, 6, 8, 12, 16) if 2 <= r <= d // 2]
        for root, ch_map, par_map, _ in structures:
            for r in r_vals:
                M, M_star, ch_Mstar, L_u_map = lca_cluster_decomposition(root, ch_map, par_map, r)
                k = len(M)
                assert k <= d // r
                assert len(M_star) <= 2 * k if k > 0 else len(M_star) == 1
                # Partition check + size bounds
                union_leaves = set()
                for u in M_star:
                    assert len(u) >= 2
                    assert len(ch_Mstar[u]) <= 2
                    assert len(L_u_map[u]) <= 2 * r - 2
                    assert union_leaves.isdisjoint(L_u_map[u])
                    union_leaves |= set(L_u_map[u])
                assert union_leaves == set(range(d))
                # Large-cluster count: B = {u in M*: 4*|L_u| >= r} satisfies 4*r*|B| > d
                B = [u for u in M_star if 4 * len(L_u_map[u]) >= r]
                if d >= 2 * r:
                    assert 4 * r * len(B) > d, f"Failed 4r|B|>d at d={d}, r={r}, |B|={len(B)}"
                checked_trees += 1
    assert checked_trees >= 400

    # 3B: Exact DAG polynomial factorization check on non-trivial random DAGs!
    # Verify f(C) == sum_{vec_v in prod S_u} prod_{u in M*} g_u(v_u; (v_{u'}))
    # coefficient-by-coefficient across ALL 2^d monomials!
    dag_tests = 0
    for d, r in ((6, 2), (6, 3), (8, 2), (8, 3), (8, 4)):
        for trial in range(4):
            if trial == 0:
                root, ch_map, par_map, all_nodes = balanced_binary_tree_structure(d)
            elif trial == 1:
                root, ch_map, par_map, all_nodes = caterpillar_binary_tree_structure(d)
            else:
                root, ch_map, par_map, all_nodes = random_binary_tree_structure(d, rng)

            C, mul_by_I, _ = build_random_upt_dag(all_nodes, rng, num_vars_per_set=2, reuse_width=2)
            _, M_star, ch_Mstar, L_u_map = lca_cluster_decomposition(root, ch_map, par_map, r)
            M_list = sorted(M_star, key=len)

            # Define S_u: S_root = [C.output], and S_u = mul_by_I[u] for u != root
            S_map = {}
            for u in M_list:
                if u == root:
                    S_map[u] = [C.output]
                else:
                    S_map[u] = list(mul_by_I[u])

            # Precompute g_u(v_u; child_choices) by overriding all gates in S_{u'} for u' in ch_Mstar[u]
            g_cache = {}
            for u in M_list:
                chs = ch_Mstar[u]
                child_domains = [S_map[u_p] for u_p in chs]
                for v_u in S_map[u]:
                    for ch_tuple in itertools.product(*child_domains):
                        overrides = {}
                        for u_p, chosen_vp in zip(chs, ch_tuple):
                            for cand in S_map[u_p]:
                                if cand == chosen_vp:
                                    overrides[cand] = {(): 1}
                                else:
                                    overrides[cand] = {}
                        poly_gu = C.eval_poly(root_id=v_u, gate_overrides=overrides)
                        # Verify poly_gu is set-multilinear over L_u
                        for mon in poly_gu:
                            assert frozenset(v[0] for v in mon) == L_u_map[u]
                        g_cache[(u, v_u, ch_tuple)] = poly_gu

            # Sum the products over all tuples vec_v in prod_{u in M_list} S_map[u]
            factored_poly = {}
            for vec_v in itertools.product(*(S_map[u] for u in M_list)):
                v_of = dict(zip(M_list, vec_v))
                term = {(): 1}
                for u in M_list:
                    ch_tuple = tuple(v_of[u_p] for u_p in ch_Mstar[u])
                    gu = g_cache[(u, v_of[u], ch_tuple)]
                    nxt = {}
                    for m1, c1 in term.items():
                        for m2, c2 in gu.items():
                            m = tuple(sorted(m1 + m2))
                            nv = nxt.get(m, 0) + c1 * c2
                            if nv == 0:
                                nxt.pop(m, None)
                            else:
                                nxt[m] = nv
                    term = nxt
                    if not term:
                        break
                for m, c in term.items():
                    nv = factored_poly.get(m, 0) + c
                    if nv == 0:
                        factored_poly.pop(m, None)
                    else:
                        factored_poly[m] = nv

            direct_poly = C.eval_poly()
            assert factored_poly == direct_poly, f"DAG cluster factorization mismatch at d={d}, r={r}"
            dag_tests += 1

    assert dag_tests == 20
    print(f"Suite 3 (Lemma 3: LCA-closure invariants [{checked_trees} trees] & exact DAG factorization [{dag_tests} DAGs]): PASS")


# =============================================================================
# Suite 4: Exact Combinatorial & Probabilistic Inequalities (Zero Float!)
# =============================================================================

def suite4_exact_inequalities():
    # 4A: Central binomial upper bound: (C(m, m//2))^2 * (m + 1) <= 4^m for all 1 <= m <= 500
    # and stronger even bound (C(2k, k))^2 * (3k + 1) <= 16^k for all 1 <= k <= 250
    for k in range(1, 251):
        c2k = math.comb(2 * k, k)
        assert c2k * c2k * (3 * k + 1) <= (1 << (4 * k))
        # Also lower bound: (C(2k, k))^2 * (4k) >= 16^k (i.e. C(2k,k)/4^k >= 1/sqrt(2d) where d=2k)
        assert c2k * c2k * (4 * k) >= (1 << (4 * k))
    for m in range(1, 501):
        cm = math.comb(m, m // 2)
        assert cm * cm * (m + 1) <= (1 << (2 * m))

    # 4B: Exact Rademacher anti-concentration: for all 64 <= m <= 300,
    # Pr[|Z| <= sqrt(m)/8] < 1/4 (exact integer count vs 2^m)
    for m in range(64, 301):
        # |2j - m| <= sqrt(m)/8  <=>  64 * (2j - m)^2 <= m
        cnt = 0
        for j in range(m + 1):
            diff = 2 * j - m
            if 64 * diff * diff <= m:
                cnt += math.comb(m, j)
        assert 4 * cnt < (1 << m), f"Anti-concentration failed at m={m}"

    # 4C: Exact 1-line Markov-Chernoff bounds
    # (1) (4/3)^5 = 1024/243 > 4 = 2^2 <=> (3/4)^{b/2} < 2^{-b/5}
    assert 4 ** 5 > 4 * (3 ** 5)  # 1024 > 972
    # Verify exact binomial tail Pr[Bin(b, 1/4) >= ceil(b/2)] <= (3/4)^{b/2} < 2^{-b/5} for 1 <= b <= 150
    for b in range(1, 151):
        # Pr[Bin(b, 1/4) >= ceil(b/2)] = sum_{j=(b+1)//2}^b C(b,j) * 3^{b-j} / 4^b
        num = sum(math.comb(b, j) * (3 ** (b - j)) for j in range((b + 1) // 2, b + 1))
        den = 4 ** b
        # Compare (num/den)^5 < 2^{-b} <=> num^5 * 2^b < den^5
        assert (num ** 5) * (1 << b) < (den ** 5), f"Chernoff 1/4 failed at b={b}"

    # (2) 3^9 > 2^14 (19683 > 16384) <=> (2 / 3^{3/4}) < 2^{-1/6}
    assert (3 ** 9) > (1 << 14)
    # Verify exact binomial tail Pr[Bin(K, 1/2) <= K // 4] < 2^{-K/6} for 1 <= K <= 150
    for K in range(1, 151):
        num = sum(math.comb(K, j) for j in range(K // 4 + 1))
        den = 1 << K
        # Compare (num/den)^6 < 2^{-K} <=> num^6 * 2^K < den^6
        assert (num ** 6) * (1 << K) < (den ** 6), f"Chernoff 1/2 failed at K={K}"

    # 4D: Exact Hypergeometric point-probability bound (Theorem 2):
    # For all even d in [4..60], all 1 <= K <= d-1, all a:
    # (C(K,a)*C(d-K, d/2 - a) / C(d, d/2))^2 * min(K, d-K) < 4
    for d in range(4, 62, 2):
        half = d // 2
        denom = math.comb(d, half)
        denom_sq = denom * denom
        for K in range(1, d):
            m = min(K, d - K)
            a_lo = max(0, half - (d - K))
            a_hi = min(K, half)
            for a in range(a_lo, a_hi + 1):
                num = math.comb(K, a) * math.comb(d - K, half - a)
                assert num * num * m < 4 * denom_sq, f"Hypergeom bound failed at d={d}, K={K}, a={a}"

    print("Suite 4 (Exact central-binomial, Rademacher, Chernoff & Hypergeometric inequalities): PASS")


# =============================================================================
# Suite 5: Theorem 1 / Corollary 1c / Theorem 2 Exact Rank-Deficit & Parameters
# =============================================================================

def suite5_rank_deficit_and_parameters():
    # 5A: Exact rank-deficit check for a single cut (J, [d]\J) on d = 6 balanced partitions
    # Verify rk_w(L(Z_J) * R(Z_{J^c})) <= 2^{-|w_J|} for all balanced w and random L, R over Q and GF(2)
    rng = random.Random(777)
    d = 6
    all_w = []
    for P in itertools.combinations(range(d), d // 2):
        w = [-1] * d
        for i in P:
            w[i] = 1
        all_w.append((P, tuple(i for i in range(d) if i not in P), w))

    for J in ((0, 1, 2), (0, 1), (0, 1, 2, 3)):
        Jc = tuple(i for i in range(d) if i not in J)
        L_coeffs = {b: rng.randint(-3, 3) for b in itertools.product((0, 1), repeat=len(J))}
        R_coeffs = {b: rng.randint(-3, 3) for b in itertools.product((0, 1), repeat=len(Jc))}
        prod_coeffs = {}
        for b in itertools.product((0, 1), repeat=d):
            bJ = tuple(b[i] for i in J)
            bJc = tuple(b[i] for i in Jc)
            prod_coeffs[b] = L_coeffs[bJ] * R_coeffs[bJc]
        for P, N, w in all_w:
            wJ = abs(sum(w[i] for i in J))
            mat = build_partial_deriv_matrix(d, prod_coeffs, P, N)
            rk_Q = mat_rank_fraction(mat)
            rk_2 = mat_rank_mod_p(mat, 2)
            # Full dimension is 2^{d/2} = 8; relative rank bound is 2^{-wJ}, so rank <= 2^{d/2 - wJ}
            max_rk = 1 << (d // 2 - wJ)
            assert rk_Q <= max_rk and rk_2 <= max_rk

    # 5B: Exact integer parameter-regime verification for Theorem 1, Corollary 1c, and Theorem 2
    # Check Theorem 1: for t = n^c (c = 1, 2, 5) at concrete large n, there exists r >= 256
    # satisfying d > 20 * r * log2(t * sqrt(2d)) (checked via exact integer powers: 2^(d//r) > (t^2 * 2d)^10!)
    # Wait: d/(20r) > log2(t * sqrt(2d)) <=> 2^{d/r} > (t^2 * 2d)^{10}
    for c, n in ((1, 10**6), (2, 10**6), (5, 2 * 10**6)):
        d = 2 * (n // 4)
        t = n ** c
        # Choose r so that q = d // r > 20 * (log2(t) + (1 + log2(d))/2)
        t_sq_2d = t * t * 2 * d
        # bit_length gives ceil(log2(x)) upper bound: 2^L > x
        L = t_sq_2d.bit_length()
        q_req = 10 * L + 1  # guarantees 2^q_req > (t^2 * 2d)^10 => q_req / 20 > log2(t * sqrt(2d))
        r = d // q_req
        assert r >= 256, f"r too small: {r}"
        # Verify exact integer union-bound condition: 2^{q_req} > (t^2 * 2d)^10
        assert (1 << q_req) > (t_sq_2d ** 10)
        # Verify the resulting exponential exponent floor(isqrt(r) // 512) > 0 (and grows as sqrt(n / log n))
        # For n = 10^6, r ~ 1200..2500, let's also verify at n = 10^8 where sqrt(r) / 512 >> 1!
    for c, n in ((1, 10**12), (2, 10**12), (5, 10**12)):
        d = 2 * (n // 4)
        t = n ** c
        t_sq_2d = t * t * 2 * d
        q_req = 10 * t_sq_2d.bit_length() + 1
        r = d // q_req
        assert r >= 256
        assert (1 << q_req) > (t_sq_2d ** 10)
        exp_lb = math.isqrt(r) // 512
        assert exp_lb >= 10, f"Expected strong exponent at n={n}, c={c}, got {exp_lb}"

    # 5C: Exact integer check for Corollary 1b (sub-exponential t = 2^{n^{1/2}})
    # At n = 10^{20}, d = 5*10^{19}, log2(t) = 10^{10}:
    # Need d / (20 r) > log2(t * sqrt(2d)), i.e., q = d // r > 20 * (10^{10} + ceil(log2(2d)/2))
    n_sub = 10**20
    d_sub = 2 * (n_sub // 4)
    log2_t_sub = 10**10
    q_sub = 20 * (log2_t_sub + (2 * d_sub).bit_length()) + 1
    r_sub = d_sub // q_sub
    assert r_sub >= 256
    assert 2 * q_sub > 20 * (2 * log2_t_sub + (2 * d_sub).bit_length())
    assert math.isqrt(r_sub) // 512 >= 30

    # 5D: Exact integer check for Corollary 1c (unrestricted sum of ROABPs: W >= 2^{Omega(n^{1/3})})
    # Condition: q > 5 * log2(t * sqrt(2d)) <=> 2q > 5 * (2*log2_t + log2(2d)), with r = d // q >= 64
    n = 10**12
    d = 2 * (n // 4)
    log2_t = 10**4
    q = 60000
    r = d // q
    assert r >= 64
    assert 2 * q > 5 * (2 * log2_t + (2 * d).bit_length())
    assert math.isqrt(r) // 32 - 1 >= 80

    # 5E: Exact integer check for Theorem 2 (middle-layer type-width t <= n^{1/2 - eps})
    # At n = 10^8, k = n // 2, m = n // 2, m' = (m - 3 + 3) // 4 >= 12_500_000, t = n^{1/4} = 100:
    # Condition 1: t * 4 * sqrt(d) < 2^{(m-3)//6} (trivially true: m ~ 5*10^7)
    # Condition 2: tau = sqrt(m') / (2t) - 1 >= isqrt(m') // (2*t) - 1 >= 16
    n_t2 = 10**8
    m_t2 = n_t2 // 2
    m_prime = (m_t2 - 3 + 3) // 4
    t_t2 = 100
    assert (t_t2 * 4 * (math.isqrt(n_t2) + 1)).bit_length() < (m_t2 - 3) // 6
    tau_lb = math.isqrt(m_prime) // (2 * t_t2) - 1
    assert tau_lb >= 16

    print("Suite 5 (Exact rank-deficit verification & non-asymptotic parameter feasibility): PASS")


# =============================================================================
# Suite 6: Proposition 3 (Cyclic-Interval Single-Word Relative-Rank Barrier)
# =============================================================================

def suite6_proposition3_cyclic_interval_barrier():
    rng = random.Random(314159)

    # 6A: For all d in {4, 6, 8, 10, 12} and all k in {1..d-1}, test rational weights w in [-L, L]^d
    # and verify min_j (|w_{I_j}| + |w_{I_j^c}| - |w_{[d]}|) <= 2L.
    L = Fraction(7, 3)
    for d in (4, 6, 8, 10, 12):
        for k in range(1, d):
            intervals = [tuple((j + offset) % d for offset in range(k)) for j in range(d)]
            for _ in range(30):
                # Mix balanced and unbalanced rational weights in [-L, L]
                w = [Fraction(rng.randint(-7, 7), 3) for _ in range(d)]
                B = abs(sum(w))
                best_excess = None
                for I in intervals:
                    wI = sum(w[i] for i in I)
                    wIc = sum(w[i] for i in range(d) if i not in I)
                    excess = abs(wI) + abs(wIc) - B
                    if best_excess is None or excess < best_excess:
                        best_excess = excess
                assert best_excess <= 2 * L, f"Barrier failed at d={d}, k={k}: {best_excess} > {2*L}"

    # 6B: Exhaustive check for d = 4, 8 (m = d/2 even, k = m):
    # EVERY balanced w in {-1, +1}^d has an exact-zero cyclic interval I_{j*} (1 <= j* <= m).
    for d in (4, 8):
        m = d // 2
        intervals = [tuple((j + offset) % d for offset in range(m)) for j in range(m)]
        count_w = 0
        for P in itertools.combinations(range(d), m):
            w = [-1] * d
            for i in P:
                w[i] = 1
            assert any(sum(w[i] for i in I) == 0 for I in intervals)
            count_w += 1
        assert count_w == math.comb(d, m)

    # 6C: Constructive full-rank barrier polynomial H(X) for d = 4, k = 2 across ONLY 2 cyclic cuts:
    # I_0 = {0, 1} | {2, 3}  and  I_1 = {1, 2} | {3, 0}.
    # Let H(X) = z_0 * (X_0 . X_1)(X_2 . X_3) + z_1 * (X_1 . X_2)(X_3 . X_0)
    # Wait: (X_a . X_b) = x_{a,0}x_{b,0} + x_{a,1}x_{b,1} is full-rank on {a, b} (for {a}|{b})!
    # Check:
    #   - Across I_0 = {0,1}|{2,3}, term 0 has rank 1; across I_1 = {1,2}|{3,0}, term 1 has rank 1.
    #     So H has multi-partition rank <= 2 across the 2 cyclic intervals!
    #   - Check rank of M_w(H) across ALL 6 balanced partitions w in {-1,+1}^4 at (z_0, z_1) = (1, 3):
    #     Wait: for P = {0,1} (w_{I_0} = +2, w_{I_1} = 0), term 1 gives full rank 4!
    #     For P = {1,2} (w_{I_0} = 0, w_{I_1} = +2), term 0 gives full rank 4!
    #     For P = {0,2} (w_{I_0} = 0, w_{I_1} = 0), BOTH terms give full rank 4!
    #   Verify by exact linear algebra over Q and GF(17) at a concrete (z_0, z_1) = (1, 3)!
    z0, z1 = 1, 3
    H_coeffs = {}
    for b in itertools.product((0, 1), repeat=4):
        val = 0
        if b[0] == b[1] and b[2] == b[3]:
            val += z0
        if b[1] == b[2] and b[3] == b[0]:
            val += z1
        H_coeffs[b] = val
    for P in itertools.combinations(range(4), 2):
        N = tuple(i for i in range(4) if i not in P)
        mat = build_partial_deriv_matrix(4, H_coeffs, P, N)
        assert mat_rank_fraction(mat) == 4, f"H not full rank over Q at P={P}"
        assert mat_rank_mod_p(mat, 17) == 4, f"H not full rank over GF(17) at P={P}"

    print("Suite 6 (Proposition 3: Cyclic-interval barrier & explicit rank-2 full-rank witness H): PASS")


if __name__ == "__main__":
    suite1_lemma1_full_rank_projection()
    suite2_lemma2_laminar_and_pt_decomp()
    suite3_lemma3_tree_cluster_dag_factorization()
    suite4_exact_inequalities()
    suite5_rank_deficit_and_parameters()
    suite6_proposition3_cyclic_interval_barrier()
    print("ALL SUITES PASSED: PASS")
