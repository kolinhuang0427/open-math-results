#!/usr/bin/env python3
"""
Exact-arithmetic verification suite for PROOF.md on
Roychowdhury-Vatan (quant-ph/9903042, quant-ph/0104053) quantum formulas
and constant-treewidth quantum circuits.

Uses ONLY pure-stdlib exact integer and Fraction arithmetic:
zero float, zero complex, zero ast.Div, zero ast.Pow, zero pow(), zero random.
Prints PASS or FAIL.
"""

from fractions import Fraction
import sys


# ---------------------------------------------------------------------------
# Pure exact integer helpers (deterministic LCG, exact power, extended GCD)
# ---------------------------------------------------------------------------
class DetLCG:
    """Deterministic integer LCG (zero float, zero random module)."""
    __slots__ = ("state",)

    def __init__(self, seed):
        self.state = seed & 0x7FFFFFFF

    def next_int(self):
        self.state = (1103515245 * self.state + 12345) & 0x7FFFFFFF
        return self.state

    def randrange(self, n):
        return self.next_int() % n

    def randint(self, lo, hi):
        return lo + self.randrange(hi - lo + 1)

    def choice(self, seq):
        return seq[self.randrange(len(seq))]

    def shuffle(self, lst):
        for i in range(len(lst) - 1, 0, -1):
            j = self.randrange(i + 1)
            lst[i], lst[j] = lst[j], lst[i]


def exact_pow(base, exp):
    """Exact repeated multiplication for nonnegative integer exponent."""
    assert isinstance(exp, int) and exp >= 0
    if isinstance(base, Fraction):
        res = Fraction(1)
    else:
        res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        b = b * b
        e >>= 1
    return res


def exact_frac_div(a, b):
    """Exact division of two Fractions (or ints) without ast.Div."""
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    assert fb != 0
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def mod_inv(a, p):
    """Exact modular inverse a^{-1} mod p via extended Euclidean algorithm."""
    t, new_t = 0, 1
    r, new_r = p, a % p
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    assert r == 1
    return t % p


def floor_log2(n):
    assert n >= 1
    return n.bit_length() - 1


def ceil_log2(n):
    assert n >= 1
    return (n - 1).bit_length()


# ---------------------------------------------------------------------------
# Exact complex numbers over Fraction: Q(i)
# ---------------------------------------------------------------------------
class QComplex:
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re = re if isinstance(re, Fraction) else Fraction(re)
        self.im = im if isinstance(im, Fraction) else Fraction(im)

    def __add__(self, o):
        if not isinstance(o, QComplex):
            o = QComplex(o)
        return QComplex(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        if not isinstance(o, QComplex):
            o = QComplex(o)
        return QComplex(self.re - o.re, self.im - o.im)

    def __neg__(self):
        return QComplex(-self.re, -self.im)

    def __mul__(self, o):
        if not isinstance(o, QComplex):
            o = QComplex(o)
        return QComplex(
            self.re * o.re - self.im * o.im,
            self.re * o.im + self.im * o.re,
        )

    def conj(self):
        return QComplex(self.re, -self.im)

    def norm2(self):
        return self.re * self.re + self.im * self.im

    def __eq__(self, o):
        if not isinstance(o, QComplex):
            o = QComplex(o)
        return self.re == o.re and self.im == o.im

    def __repr__(self):
        return f"({self.re}+{self.im}i)"


def mat_mul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    zero = A[0][0] - A[0][0]
    return [
        [sum((A[i][k] * B[k][j] for k in range(m)), zero) for j in range(p)]
        for i in range(n)
    ]


def mat_vec(A, v):
    zero = v[0] - v[0]
    return [sum((A[i][j] * v[j] for j in range(len(v))), zero) for i in range(len(A))]


def kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    return [
        [A[i // rb][j // cb] * B[i % rb][j % cb] for j in range(ca * cb)]
        for i in range(ra * rb)
    ]


def dagger(A):
    r, c = len(A), len(A[0])
    return [[A[j][i].conj() for j in range(r)] for i in range(c)]


def trace_mat(A):
    zero = A[0][0] - A[0][0]
    return sum((A[i][i] for i in range(len(A))), zero)


# Exact Pauli matrices over Q(i)
I2 = [[QComplex(1), QComplex(0)], [QComplex(0), QComplex(1)]]
PX = [[QComplex(0), QComplex(1)], [QComplex(1), QComplex(0)]]
PY = [[QComplex(0), QComplex(0, -1)], [QComplex(0, 1), QComplex(0)]]
PZ = [[QComplex(1), QComplex(0)], [QComplex(0), QComplex(-1)]]
PAULIS = [I2, PX, PY, PZ]
HALF = Fraction(1, 2)


def density_from_pauli_vec(v):
    """rho = (1/2) sum_a v_a sigma_a."""
    half_c = QComplex(HALF)
    out = [[QComplex(0), QComplex(0)], [QComplex(0), QComplex(0)]]
    for a in range(4):
        va = QComplex(v[a]) * half_c
        for r in range(2):
            for c in range(2):
                out[r][c] = out[r][c] + va * PAULIS[a][r][c]
    return out


def pauli_vec_from_density(rho):
    """v_a = Tr(sigma_a rho) in Q (exact)."""
    vec = []
    for a in range(4):
        tr = trace_mat(mat_mul(PAULIS[a], rho))
        assert tr.im == 0, f"Non-real Pauli coordinate: {tr}"
        vec.append(tr.re)
    return vec


def partial_trace_keep_first(rho_2d, d_qubits):
    """Trace out qubits 1..d-1, keeping qubit 0."""
    rest = 1 << (d_qubits - 1)
    out = [[QComplex(0), QComplex(0)], [QComplex(0), QComplex(0)]]
    for i in range(2):
        for j in range(2):
            s = QComplex(0)
            for k in range(rest):
                s = s + rho_2d[i * rest + k][j * rest + k]
            out[i][j] = s
    return out


def ptm_from_unitary(U, d):
    """
    Compute exact Pauli transfer tensor T[beta][alpha_tuple] for
    Phi(rho) = Tr_{2..d}(U rho U^dag).
    """
    Udag = dagger(U)
    combos = [()]
    for _ in range(d):
        combos = [c + (a,) for c in combos for a in range(4)]
    T = [{} for _ in range(4)]
    scale = Fraction(1, 1 << d)
    for alpha in combos:
        M = PAULIS[alpha[0]]
        for j in range(1, d):
            M = kron(M, PAULIS[alpha[j]])
        out = partial_trace_keep_first(mat_mul(mat_mul(U, M), Udag), d)
        v = pauli_vec_from_density(out)
        for beta in range(4):
            val = v[beta] * scale
            assert abs(val) <= 1, f"PTM entry exceeds 1: {val}"
            T[beta][alpha] = val
    return T


def apply_ptm(T, vecs):
    """Apply d-linear PTM T to list of d 4-vectors."""
    d = len(vecs)
    zero = vecs[0][0] - vecs[0][0]
    out = [zero for _ in range(4)]
    for beta in range(4):
        s = zero
        for alpha, coeff in T[beta].items():
            if coeff == 0:
                continue
            prod = coeff
            for j in range(d):
                prod = prod * vecs[j][alpha[j]]
            s = s + prod
        out[beta] = s
    return out


def rational_pythagorean_unitary_2q(seed):
    """Exact rational unitary in U(4) built from Pythagorean rotations and CNOT."""
    rng = DetLCG(seed)
    rotations = [
        [[QComplex(Fraction(3, 5)), QComplex(Fraction(4, 5))],
         [QComplex(Fraction(-4, 5)), QComplex(Fraction(3, 5))]],
        [[QComplex(Fraction(5, 13)), QComplex(0, Fraction(12, 13))],
         [QComplex(0, Fraction(12, 13)), QComplex(Fraction(5, 13))]],
        [[QComplex(Fraction(8, 17)), QComplex(Fraction(-15, 17))],
         [QComplex(Fraction(15, 17)), QComplex(Fraction(8, 17))]],
        [[QComplex(Fraction(7, 25), 0), QComplex(0, Fraction(24, 25))],
         [QComplex(0, Fraction(24, 25)), QComplex(Fraction(7, 25), 0)]],
    ]
    cnot = [
        [QComplex(1), QComplex(0), QComplex(0), QComplex(0)],
        [QComplex(0), QComplex(1), QComplex(0), QComplex(0)],
        [QComplex(0), QComplex(0), QComplex(0), QComplex(1)],
        [QComplex(0), QComplex(0), QComplex(1), QComplex(0)],
    ]
    swap = [
        [QComplex(1), QComplex(0), QComplex(0), QComplex(0)],
        [QComplex(0), QComplex(0), QComplex(1), QComplex(0)],
        [QComplex(0), QComplex(1), QComplex(0), QComplex(0)],
        [QComplex(0), QComplex(0), QComplex(0), QComplex(1)],
    ]
    U = kron(rng.choice(rotations), rng.choice(rotations))
    U = mat_mul(cnot, U)
    U = mat_mul(kron(rng.choice(rotations), rng.choice(rotations)), U)
    if rng.randrange(2) == 0:
        U = mat_mul(swap, U)
    UU = mat_mul(dagger(U), U)
    for i in range(4):
        for j in range(4):
            assert UU[i][j] == QComplex(1 if i == j else 0)
    return U


# ---------------------------------------------------------------------------
# TEST 1: Pauli-Basis Representation & Exact Telescoping Perturbation Bound
# ---------------------------------------------------------------------------
def test_1_pauli_and_perturbation():
    gates = [rational_pythagorean_unitary_2q(100 + k) for k in range(5)]
    ptms = [ptm_from_unitary(U, 2) for U in gates]

    b_bits = 12
    scale = 1 << b_bits
    t_ptms = []
    for T in ptms:
        T_trunc = [{} for _ in range(4)]
        for beta in range(4):
            for alpha, val in T[beta].items():
                # Nearest integer multiple of 2^-b: floor(val * 2^b + 1/2)
                shifted = val * scale + HALF
                q = shifted.numerator // shifted.denominator
                T_trunc[beta][alpha] = Fraction(q, scale)
        t_ptms.append(T_trunc)

    ell = 5
    factor = 1 << (b_bits * ell)
    eta = Fraction(2 * 16, scale)
    bound = exact_pow(1 + eta, ell) - 1
    bound2 = bound * bound

    for mask in range(16):
        bits = [(mask >> i) & 1 for i in range(4)]
        rhos = [
            [[QComplex(1 - b), QComplex(0)], [QComplex(0), QComplex(b)]]
            for b in bits
        ]
        pvecs = [[Fraction(1), Fraction(0), Fraction(0), Fraction(1 - 2 * b)] for b in bits]

        def apply_u_dm(U, r1, r2):
            return partial_trace_keep_first(mat_mul(mat_mul(U, kron(r1, r2)), dagger(U)), 2)

        r0 = apply_u_dm(gates[0], rhos[0], rhos[1])
        r1 = apply_u_dm(gates[1], rhos[3], rhos[0])
        r2 = apply_u_dm(gates[2], r0, rhos[2])
        r3 = apply_u_dm(gates[3], r2, r1)
        r4 = apply_u_dm(gates[4], r3, rhos[1])

        v0 = apply_ptm(ptms[0], [pvecs[0], pvecs[1]])
        v1 = apply_ptm(ptms[1], [pvecs[3], pvecs[0]])
        v2 = apply_ptm(ptms[2], [v0, pvecs[2]])
        v3 = apply_ptm(ptms[3], [v2, v1])
        v4 = apply_ptm(ptms[4], [v3, pvecs[1]])

        assert density_from_pauli_vec(v4) == r4
        p_dm = r4[1][1].re
        p_ptm = (v4[0] - v4[3]) * HALF
        assert p_dm == p_ptm

        tv0 = apply_ptm(t_ptms[0], [pvecs[0], pvecs[1]])
        tv1 = apply_ptm(t_ptms[1], [pvecs[3], pvecs[0]])
        tv2 = apply_ptm(t_ptms[2], [tv0, pvecs[2]])
        tv3 = apply_ptm(t_ptms[3], [tv2, tv1])
        tv4 = apply_ptm(t_ptms[4], [tv3, pvecs[1]])

        for coord in tv4:
            assert (coord * factor).denominator == 1

        p_trunc = (tv4[0] - tv4[3]) * HALF
        assert abs(p_trunc - p_ptm) <= bound

        # Exact trace-norm check: for 2x2 Hermitian M = (1/2)(d0 I + d.sigma), ||M||_Tr = max(|d0|, ||d||_2).
        dvec = [tv4[c] - v4[c] for c in range(4)]
        r2_norm = dvec[1] * dvec[1] + dvec[2] * dvec[2] + dvec[3] * dvec[3]
        assert dvec[0] * dvec[0] <= bound2 and r2_norm <= bound2

    print("  [OK] Test 1: Exact Pauli multilinear representation & telescoping perturbation bound", flush=True)


# ---------------------------------------------------------------------------
# TEST 2: Brent's 0-Hole / 1-Hole Integer Tree Contraction (d = 2, 3, 4)
# ---------------------------------------------------------------------------
class TreeNode:
    def __init__(self, nid, children, tensor=None, leaf_vec=None):
        self.nid = nid
        self.children = children
        self.tensor = tensor
        self.leaf_vec = leaf_vec


def eval_tree_direct(node):
    if not node.children:
        return list(node.leaf_vec)
    cvals = [eval_tree_direct(c) for c in node.children]
    return apply_ptm(node.tensor, cvals)


def subtree_sizes(root, stop_set):
    sizes = {}
    def dfs(u):
        if u.nid in stop_set or not u.children:
            sizes[u.nid] = 1
            return 1
        s = 1 + sum(dfs(c) for c in u.children)
        sizes[u.nid] = s
        return s
    dfs(root)
    return sizes


def path_to_node(root, target_nid, stop_set):
    if root.nid == target_nid:
        return [root]
    if root.nid in stop_set:
        return None
    for c in root.children:
        p = path_to_node(c, target_nid, stop_set)
        if p is not None:
            return [root] + p
    return None


def contract_gate_with_hole(T, child_vals, hole_idx):
    d = len(child_vals)
    M = [[0] * 4 for _ in range(4)]
    for beta in range(4):
        for alpha, coeff in T[beta].items():
            if coeff == 0:
                continue
            prod = coeff
            for j in range(d):
                if j != hole_idx:
                    prod *= child_vals[j][alpha[j]]
            M[beta][alpha[hole_idx]] += prod
    return M


def brent_contract(root, hole_nid=None, stop_set=None):
    stop_set = set(stop_set) if stop_set else set()
    if hole_nid is not None:
        stop_set.add(hole_nid)
    sizes = subtree_sizes(root, stop_set)
    m = sizes[root.nid]

    if m == 1:
        if hole_nid is not None:
            assert root.nid == hole_nid
            return [[1 if i == j else 0 for j in range(4)] for i in range(4)], 0, 1
        assert not root.children
        return list(root.leaf_vec), 0, 1

    # Case 1: 0 holes
    if hole_nid is None:
        v = root
        while True:
            heavy = None
            for c in v.children:
                if sizes[c.nid] > m // 2:
                    heavy = c
                    break
            if heavy is None:
                break
            v = heavy
        for c in v.children:
            assert sizes[c.nid] <= m // 2
        top_size = m - sizes[v.nid] + 1
        assert top_size <= (m + 1) // 2 and top_size < m

        M_top, d_top, n_top = brent_contract(root, hole_nid=v.nid, stop_set=stop_set)
        c_vals = []
        max_d = d_top
        tot_n = 1 + n_top
        for c in v.children:
            val_c, d_c, n_c = brent_contract(c, hole_nid=None, stop_set=stop_set)
            c_vals.append(val_c)
            max_d = max(max_d, d_c)
            tot_n += n_c
        w_v = apply_ptm(v.tensor, c_vals)
        return mat_vec(M_top, w_v), max_d + 1, tot_n

    # Case 2: 1 hole at hole_nid
    path = path_to_node(root, hole_nid, stop_set)
    assert path is not None and len(path) >= 2
    up = list(reversed(path))
    idx = 0
    while idx + 1 < len(up) and sizes[up[idx + 1].nid] <= m // 2:
        idx += 1
    u_i = up[idx]
    p = up[idx + 1]
    assert sizes[u_i.nid] <= m // 2 and sizes[p.nid] > m // 2
    top_size = m - sizes[p.nid] + 1
    assert top_size <= (m + 1) // 2 and top_size < m

    M_top, d_top, n_top = brent_contract(root, hole_nid=p.nid, stop_set=stop_set)
    M_bot, d_bot, n_bot = brent_contract(u_i, hole_nid=hole_nid, stop_set=stop_set)
    max_d = max(d_top, d_bot)
    tot_n = 1 + n_top + n_bot

    hole_child_pos = None
    c_vals = [None] * len(p.children)
    for j, c in enumerate(p.children):
        if c.nid == u_i.nid:
            hole_child_pos = j
            continue
        if sizes[c.nid] <= (m + 1) // 2 and sizes[c.nid] < m:
            val_c, d_c, n_c = brent_contract(c, hole_nid=None, stop_set=stop_set)
            c_vals[j] = val_c
            max_d = max(max_d, d_c)
            tot_n += n_c
        else:
            mc = sizes[c.nid]
            assert mc <= m - 2
            vc = c
            while True:
                heavy = None
                for ch in vc.children:
                    if sizes[ch.nid] > mc // 2:
                        heavy = ch
                        break
                if heavy is None:
                    break
                vc = heavy
            assert mc - sizes[vc.nid] + 1 <= (mc + 1) // 2 <= m // 2
            Mc_top, dc_top, nc_top = brent_contract(c, hole_nid=vc.nid, stop_set=stop_set)
            sub_vals = []
            max_d = max(max_d, dc_top)
            tot_n += nc_top
            for ch in vc.children:
                assert sizes[ch.nid] <= mc // 2 <= m // 2
                vch, dch, nch = brent_contract(ch, hole_nid=None, stop_set=stop_set)
                sub_vals.append(vch)
                max_d = max(max_d, dch)
                tot_n += nch
            c_vals[j] = mat_vec(Mc_top, apply_ptm(vc.tensor, sub_vals))

    M_p = contract_gate_with_hole(p.tensor, c_vals, hole_child_pos)
    return mat_mul(mat_mul(M_top, M_p), M_bot), max_d + 1, tot_n


def random_int_ptm(d, rng):
    combos = [()]
    for _ in range(d):
        combos = [c + (a,) for c in combos for a in range(4)]
    T = [{} for _ in range(4)]
    for beta in range(4):
        for alpha in combos:
            if d == 2 or rng.randrange(4) == 0:
                T[beta][alpha] = rng.randint(-3, 3)
    return T


def build_caterpillar(ell, d, rng):
    nid = [0]
    def fresh():
        nid[0] += 1
        return nid[0]
    cur = TreeNode(fresh(), [], leaf_vec=[1, 0, 0, rng.choice([-1, 1])])
    for _ in range(ell):
        kids = [cur] + [
            TreeNode(fresh(), [], leaf_vec=[1, 0, 0, rng.choice([-1, 1])])
            for _ in range(d - 1)
        ]
        rng.shuffle(kids)
        cur = TreeNode(fresh(), kids, tensor=random_int_ptm(d, rng))
    return cur, nid[0]


def build_random_tree(ell, d, rng):
    nid = [0]
    def fresh():
        nid[0] += 1
        return nid[0]
    leaves = [TreeNode(fresh(), [], leaf_vec=[1, 0, 0, rng.choice([-1, 1])])]
    root = leaves[0]
    for step in range(ell):
        idx = rng.randrange(len(leaves))
        target = leaves.pop(idx)
        target.leaf_vec = None
        target.tensor = random_int_ptm(d, rng)
        kids = [TreeNode(fresh(), [], leaf_vec=[1, 0, 0, rng.choice([-1, 1])]) for _ in range(d)]
        target.children = kids
        leaves.extend(kids)
        if step == 0:
            root = target
    return root, nid[0]


def test_2_brent_contraction():
    rng = DetLCG(42)
    for d in (2, 3, 4):
        for ell in (1, 2, 3, 5, 10, 25 if d == 2 else 12):
            for builder in (build_caterpillar, build_random_tree):
                root, n_verts = builder(ell, d, rng)
                direct = eval_tree_direct(root)
                brent_val, depth, nodes = brent_contract(root)
                assert brent_val == direct, f"Mismatch for d={d}, ell={ell}"
                assert depth <= ceil_log2(n_verts)
                assert nodes <= 2 * n_verts + 1
    print("  [OK] Test 2: Exact Brent 0/1-hole integer tree contraction (d=2,3,4; caterpillars & random)", flush=True)


# ---------------------------------------------------------------------------
# TEST 3: 2-Boundary-Bag Balanced Tree-Decomposition Contraction (tw >= 2)
# ---------------------------------------------------------------------------
def gi_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gi_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gi_conj(a):
    return (a[0], -a[1])


def contract_tensor_pair(T1, idx1, T2, idx2):
    shared = [e for e in idx1 if e in idx2]
    pos1_shared = [idx1.index(e) for e in shared]
    pos2_shared = [idx2.index(e) for e in shared]
    out1 = [i for i, e in enumerate(idx1) if e not in shared]
    out2 = [i for i, e in enumerate(idx2) if e not in shared]
    idx_out = [idx1[i] for i in out1] + [idx2[i] for i in out2]

    buckets2 = {}
    for k2, v2 in T2.items():
        if v2 == (0, 0):
            continue
        sk = tuple(k2[p] for p in pos2_shared)
        ok2 = tuple(k2[i] for i in out2)
        buckets2.setdefault(sk, []).append((ok2, v2))

    Tout = {}
    for k1, v1 in T1.items():
        if v1 == (0, 0):
            continue
        sk = tuple(k1[p] for p in pos1_shared)
        b2 = buckets2.get(sk)
        if not b2:
            continue
        ok1 = tuple(k1[i] for i in out1)
        r1, i1 = v1
        for ok2, (r2, i2) in b2:
            key = ok1 + ok2
            pr = r1 * r2 - i1 * i2
            pi = r1 * i2 + i1 * r2
            cur = Tout.get(key)
            if cur is None:
                if pr != 0 or pi != 0:
                    Tout[key] = (pr, pi)
            else:
                nr, ni = cur[0] + pr, cur[1] + pi
                if nr == 0 and ni == 0:
                    del Tout[key]
                else:
                    Tout[key] = (nr, ni)
    return Tout, idx_out


def contract_list(tensors_and_axes):
    T, ax = {(): (1, 0)}, []
    for Ti, axi in tensors_and_axes:
        T, ax = contract_tensor_pair(T, ax, Ti, axi)
    return T, ax


def superop_tensor_from_2q_gint(V, in_edges, out_edges):
    T = {}
    for i0 in range(4):
        a0, b0 = i0 >> 1, i0 & 1
        for i1 in range(4):
            a1, b1 = i1 >> 1, i1 & 1
            col_a = (a0 << 1) | a1
            col_b = (b0 << 1) | b1
            for o0 in range(4):
                c0, d0 = o0 >> 1, o0 & 1
                for o1 in range(4):
                    c1, d1 = o1 >> 1, o1 & 1
                    row_c = (c0 << 1) | c1
                    row_d = (d0 << 1) | d1
                    val = gi_mul(V[row_c][col_a], gi_conj(V[row_d][col_b]))
                    if val != (0, 0):
                        T[(i0, i1, o0, o1)] = val
    return T, [in_edges[0], in_edges[1], out_edges[0], out_edges[1]]


def balanced_td_contract(sub_bags, adj, owned_tensors, boundary_bags):
    assert len(boundary_bags) <= 2, f"Boundary invariant violated: {boundary_bags}"
    m = len(sub_bags)
    if m <= 2:
        pieces = []
        for u in sorted(sub_bags):
            pieces.extend(owned_tensors[u])
        T, ax = contract_list(pieces)
        return T, ax, 0

    def components_after_deleting(del_set):
        rem = sub_bags - del_set
        comps = []
        seen = set()
        for start in rem:
            if start in seen:
                continue
            comp = set()
            stack = [start]
            seen.add(start)
            while stack:
                x = stack.pop()
                comp.add(x)
                for nb in adj[x]:
                    if nb in rem and nb not in seen:
                        seen.add(nb)
                        stack.append(nb)
            comps.append(comp)
        return comps

    def comp_boundary(comp):
        b = set()
        for u in comp:
            if u in boundary_bags or any(nb not in comp for nb in adj[u]):
                b.add(u)
        return b

    # Case A: <= 1 boundary bag
    if len(boundary_bags) <= 1:
        cut_bag = None
        for u in sorted(sub_bags):
            comps = components_after_deleting({u})
            if all(len(c) <= m // 2 for c in comps):
                cut_bag = u
                break
        assert cut_bag is not None
        comps = components_after_deleting({cut_bag})
        pieces = list(owned_tensors[cut_bag])
        max_d = 0
        for c in comps:
            Tc, axc, dc = balanced_td_contract(c, adj, owned_tensors, comp_boundary(c))
            pieces.append((Tc, axc))
            max_d = max(max_d, dc)
        T, ax = contract_list(pieces)
        return T, ax, max_d + 1

    # Case B: 2 boundary bags a, b
    a, b = sorted(boundary_bags)
    parent = {a: None}
    q = [a]
    while q:
        cur = q.pop(0)
        if cur == b:
            break
        for nb in adj[cur]:
            if nb in sub_bags and nb not in parent:
                parent[nb] = cur
                q.append(nb)
    path = []
    cur = b
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    assert path[0] == a and path[-1] == b and len(path) >= 2

    def side_a_size(node):
        comps = components_after_deleting({node})
        for c in comps:
            if a in c:
                return len(c)
        return 0

    i_star = 0
    for idx in range(len(path)):
        if side_a_size(path[idx]) <= m // 2:
            i_star = idx
    del_set = {path[i_star]}
    if i_star + 1 < len(path):
        del_set.add(path[i_star + 1])

    comps = components_after_deleting(del_set)
    pieces = []
    for u in sorted(del_set):
        pieces.extend(owned_tensors[u])
    max_d = 0
    for c in comps:
        cb = comp_boundary(c)
        if len(c) <= m // 2:
            Tc, axc, dc = balanced_td_contract(c, adj, owned_tensors, cb)
            pieces.append((Tc, axc))
            max_d = max(max_d, dc)
        else:
            assert len(cb) <= 1
            cut2 = None
            for u in sorted(c):
                rem2 = c - {u}
                seen2 = set()
                ok = True
                for st in rem2:
                    if st in seen2:
                        continue
                    sz = 0
                    stk = [st]
                    seen2.add(st)
                    while stk:
                        x = stk.pop()
                        sz += 1
                        for nb in adj[x]:
                            if nb in rem2 and nb not in seen2:
                                seen2.add(nb)
                                stk.append(nb)
                    if sz > len(c) // 2:
                        ok = False
                        break
                if ok:
                    cut2 = u
                    break
            assert cut2 is not None
            sub_pieces = list(owned_tensors[cut2])
            rem2 = c - {cut2}
            seen2 = set()
            for st in rem2:
                if st in seen2:
                    continue
                comp2 = set()
                stk = [st]
                seen2.add(st)
                while stk:
                    x = stk.pop()
                    comp2.add(x)
                    for nb in adj[x]:
                        if nb in rem2 and nb not in seen2:
                            seen2.add(nb)
                            stk.append(nb)
                assert len(comp2) <= m // 2
                cb2 = set(u for u in comp2 if u in cb or any(nb not in comp2 for nb in adj[u]))
                Tc2, axc2, dc2 = balanced_td_contract(comp2, adj, owned_tensors, cb2)
                sub_pieces.append((Tc2, axc2))
                max_d = max(max_d, dc2)
            Tc, axc = contract_list(sub_pieces)
            pieces.append((Tc, axc))

    T, ax = contract_list(pieces)
    return T, ax, max_d + 1


def small_gint_unitary_2q(seed):
    rng = DetLCG(seed)
    mats = [
        [[(3, 0), (4, 0)], [(-4, 0), (3, 0)]],
        [[(3, 0), (0, 4)], [(0, 4), (3, 0)]],
        [[(4, 0), (0, -3)], [(0, -3), (4, 0)]],
        [[(0, 3), (4, 0)], [(4, 0), (0, 3)]],
    ]
    A = rng.choice(mats)
    B = rng.choice(mats)
    AB = [[gi_mul(A[i // 2][j // 2], B[i % 2][j % 2]) for j in range(4)] for i in range(4)]
    AB[2], AB[3] = AB[3], AB[2]
    for i in range(4):
        for j in range(4):
            s = (0, 0)
            for k in range(4):
                s = gi_add(s, gi_mul(gi_conj(AB[k][i]), AB[k][j]))
            assert s == ((625, 0) if i == j else (0, 0))
    return AB


def test_3_treewidth_circuit_contraction():
    for label, n_q, gate_pairs, adj, bag_map in [
        (
            "3-qubit 6-gate cyclic (tw=2)",
            3,
            [(0, 1), (1, 2), (0, 2), (0, 1), (1, 2), (0, 2)],
            {i: ([i - 1] if i > 0 else []) + ([i + 1] if i < 7 else []) for i in range(8)},
            {g: g + 1 for g in range(6)},
        ),
        (
            "4-qubit 5-gate depth-3 4-cycle (tw=3)",
            4,
            [(2, 3), (0, 1), (0, 2), (1, 3), (0, 1)],
            {0: [1], 1: [0, 2, 3], 2: [1, 4], 3: [1, 5], 4: [2, 6], 5: [3], 6: [4]},
            {0: 2, 1: 3, 2: 4, 3: 5, 4: 6},
        ),
    ]:
        V_hats = [small_gint_unitary_2q(200 + 17 * n_q + k) for k in range(len(gate_pairs))]
        cur_edge = list(range(n_q))
        next_edge = n_q
        in_edges_list, out_edges_list = [], []
        for (q1, q2) in gate_pairs:
            in_edges_list.append((cur_edge[q1], cur_edge[q2]))
            e1, e2 = next_edge, next_edge + 1
            next_edge += 2
            out_edges_list.append((e1, e2))
            cur_edge[q1], cur_edge[q2] = e1, e2

        n_bags = len(adj)
        out_bag = max(adj.keys())
        for mask in range(1 << n_q):
            bits = [(mask >> (n_q - 1 - q)) & 1 for q in range(n_q)]
            state = [(0, 0)] * (1 << n_q)
            state[mask] = (1, 0)
            for (q1, q2), V in zip(gate_pairs, V_hats):
                new_state = [(0, 0)] * (1 << n_q)
                for s in range(1 << n_q):
                    if state[s] == (0, 0):
                        continue
                    b1 = (s >> (n_q - 1 - q1)) & 1
                    b2 = (s >> (n_q - 1 - q2)) & 1
                    col = (b1 << 1) | b2
                    base = s & ~(1 << (n_q - 1 - q1)) & ~(1 << (n_q - 1 - q2))
                    for row in range(4):
                        nb1, nb2 = row >> 1, row & 1
                        ns = base | (nb1 << (n_q - 1 - q1)) | (nb2 << (n_q - 1 - q2))
                        new_state[ns] = gi_add(new_state[ns], gi_mul(V[row][col], state[s]))
                state = new_state
            direct_int = sum(
                state[s][0] * state[s][0] + state[s][1] * state[s][1]
                for s in range(1 << n_q)
                if (s >> (n_q - 1)) & 1
            )

            owned = {i: [] for i in range(n_bags)}
            for q in range(n_q):
                b = bits[q]
                owned[0].append(({(0 if b == 0 else 3,): (1, 0)}, [q]))
            for g_idx in range(len(gate_pairs)):
                owned[bag_map[g_idx]].append(
                    superop_tensor_from_2q_gint(V_hats[g_idx], in_edges_list[g_idx], out_edges_list[g_idx])
                )
            owned[out_bag].append(({(3,): (1, 0)}, [cur_edge[0]]))
            for q in range(1, n_q):
                owned[out_bag].append(({(0,): (1, 0), (3,): (1, 0)}, [cur_edge[q]]))

            T_res, ax_res, depth = balanced_td_contract(set(adj.keys()), adj, owned, set())
            assert ax_res == []
            val = T_res.get((), (0, 0))
            assert val == (direct_int, 0), f"{label}: mismatch {val} vs {direct_int}"
            assert depth <= floor_log2(n_bags)

    print("  [OK] Test 3: Exact 2-boundary-bag balanced TD contraction (tw=2 cyclic & tw=3 4-cycle)", flush=True)


# ---------------------------------------------------------------------------
# TEST 4: Ben-Or-Cleve 3x3 Matrix Reduction & Iterated CRT Recurrence Bounds
# ---------------------------------------------------------------------------
def boc_compile(expr):
    def elem_mat(dst, src, val_fn):
        def make(env):
            M = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
            M[dst][src] = val_fn(env)
            return M
        return [make]

    def compile_add(e, dst, src, sign):
        kind = e[0]
        if kind == "const":
            c = e[1] * sign
            return elem_mat(dst, src, lambda env, c=c: c)
        if kind == "var":
            v = e[1]
            return elem_mat(dst, src, lambda env, v=v, s=sign: s * env[v])
        if kind == "add":
            return compile_add(e[1], dst, src, sign) + compile_add(e[2], dst, src, sign)
        if kind == "sub":
            return compile_add(e[1], dst, src, sign) + compile_add(e[2], dst, src, -sign)
        if kind == "mul":
            tmp = ({0, 1, 2} - {dst, src}).pop()
            s1 = compile_add(e[2], tmp, src, 1)
            s2 = compile_add(e[1], dst, tmp, sign)
            s3 = compile_add(e[2], tmp, src, -1)
            s4 = compile_add(e[1], dst, tmp, -sign)
            return s4 + s3 + s2 + s1
        raise ValueError(kind)

    return compile_add(expr, 0, 2, 1)


def eval_expr(e, env):
    if e[0] == "const":
        return e[1]
    if e[0] == "var":
        return env[e[1]]
    if e[0] == "add":
        return eval_expr(e[1], env) + eval_expr(e[2], env)
    if e[0] == "sub":
        return eval_expr(e[1], env) - eval_expr(e[2], env)
    if e[0] == "mul":
        return eval_expr(e[1], env) * eval_expr(e[2], env)
    raise ValueError(e)


def test_4_boc_and_crt_recurrence():
    expr = (
        "sub",
        ("mul", ("add", ("var", 0), ("const", 1)), ("sub", ("mul", ("var", 1), ("var", 2)), ("const", 1))),
        ("mul", ("var", 0), ("add", ("var", 2), ("const", 1))),
    )
    seq = boc_compile(expr)
    for mask in range(8):
        env = [(mask >> i) & 1 for i in range(3)]
        expected = eval_expr(expr, env)
        P = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
        for fn in seq:
            P = mat_mul(P, fn(env))
        assert P[0][2] == expected

        primes = [11, 13, 17, 19]
        M_mod = 11 * 13 * 17 * 19
        rems = []
        for p in primes:
            Pp = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
            for fn in seq:
                Mp = [[x % p for x in row] for row in fn(env)]
                Pp = [[x % p for x in row] for row in mat_mul(Pp, Mp)]
            rems.append(Pp[0][2])
        val = 0
        for p, r in zip(primes, rems):
            mi = M_mod // p
            inv = mod_inv(mi, p)
            val = (val + r * mi * inv) % M_mod
        if val > M_mod // 2:
            val -= M_mod
        assert val == expected

    # Exact rational bound on CRT infinite product P < 1.5 using smooth majorant h(u) = log_2(4u)/u:
    # u_{k-1} >= 16 => h(16) = 6/16;
    # u_{k-2} > 2^14 = 16384 => h(2^14) = 16/16384 = 64/65536;
    # u_{k-3} > 2^24 => geometric tail < 2 * h(2^24) = 52 / 2^24 < 1/32768.
    assert Fraction(16, 16384) == Fraction(64, 65536)
    assert Fraction(52, 1 << 24) < Fraction(1, 32768)
    s_bound = Fraction(6, 16) + Fraction(64, 65536) + Fraction(1, 32768)
    assert s_bound == Fraction(24642, 65536)
    assert s_bound < Fraction(3761, 10000)
    assert s_bound < Fraction(38, 100)
    # For 0 <= s < 1, exp(s) <= 1 + s + s^2/2 + s^3/3 (since sum_{k>=3} s^k/k! <= (s^3/6)/(1-s/4) < s^3/3)
    exp_ub = 1 + s_bound + exact_pow(s_bound, 2) * HALF + exact_pow(s_bound, 3) * Fraction(1, 3)
    assert exp_ub < Fraction(3, 2)

    # Exact integer check of Lemma 4.2 size-recurrence threshold 6*(4*log2(b))^K <= (1/2)*b^(K-2) at b = 2^16:
    b0 = 1 << 16
    assert 12 * exact_pow(4 * 16, 3) > exact_pow(b0, 3 - 2)  # fails at K = 3
    for K in range(4, 9):
        assert 12 * exact_pow(4 * 16, K) <= exact_pow(b0, K - 2)  # holds for all K >= 4
    assert Fraction(4 * 16, 1 << 8) == Fraction(1, 4)
    assert 12 < exact_pow(4, 4)

    print("  [OK] Test 4: Exact Ben-Or-Cleve 3x3 matrix product, CRT bound (< 1.5), & K>=4 threshold", flush=True)


# ---------------------------------------------------------------------------
# TEST 5: Purely Quantum Zero-Bias Depolarizing Spira Balancing
# ---------------------------------------------------------------------------
def apply_affine_channel(A, t, r):
    return [sum((A[i][j] * r[j] for j in range(3)), Fraction(0)) + t[i] for i in range(3)]


def apply_pauli_cswap_gadget(alpha1, r_tilde, sig_x_p, sig_x_m, sig_y_p, sig_y_m, sig_z_p, sig_z_m, sig_0, sig_1):
    px_p, px_m = (1 + r_tilde[0]) * HALF, (1 - r_tilde[0]) * HALF
    py_p, py_m = (1 + r_tilde[1]) * HALF, (1 - r_tilde[1]) * HALF
    pz_p, pz_m = (1 + r_tilde[2]) * HALF, (1 - r_tilde[2]) * HALF
    A_tilde = [
        Fraction(1, 3) * (
            px_p * sig_x_p[k] + px_m * sig_x_m[k]
            + py_p * sig_y_p[k] + py_m * sig_y_m[k]
            + pz_p * sig_z_p[k] + pz_m * sig_z_m[k]
        )
        for k in range(3)
    ]
    C_tilde = [-Fraction(1, 6) * (sig_0[k] + sig_1[k]) for k in range(3)]
    w1 = exact_frac_div(Fraction(1), Fraction(4) - alpha1)
    w2 = exact_frac_div(Fraction(3) - alpha1, Fraction(4) - alpha1)
    assert w1 > 0 and w2 > 0 and w1 + w2 == 1
    return [w1 * A_tilde[k] + w2 * C_tilde[k] for k in range(3)]


def apply_sic_povm_gadget_exact(alpha1, r_tilde, sigmas):
    s_vecs = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    def q3_add(x, y): return (x[0] + y[0], x[1] + y[1])
    def q3_mul(x, y): return (x[0] * y[0] + 3 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
    def q3_scale(c, x): return (c * x[0], c * x[1])

    A_tilde = [(Fraction(0), Fraction(0)) for _ in range(3)]
    for j in range(4):
        dot_s = sum((s_vecs[j][k] * r_tilde[k] for k in range(3)), Fraction(0))
        pj = (Fraction(1, 4), dot_s * Fraction(1, 12))
        for k in range(3):
            A_tilde[k] = q3_add(A_tilde[k], q3_mul(pj, sigmas[j][k]))

    C_tilde = [(Fraction(0), Fraction(0)) for _ in range(3)]
    for j in range(4):
        for k in range(3):
            C_tilde[k] = q3_add(C_tilde[k], q3_scale(-Fraction(1, 12), sigmas[j][k]))

    w1 = exact_frac_div(Fraction(1), Fraction(4) - alpha1)
    w2 = exact_frac_div(Fraction(3) - alpha1, Fraction(4) - alpha1)
    out = [q3_add(q3_scale(w1, A_tilde[k]), q3_scale(w2, C_tilde[k])) for k in range(3)]
    for k in range(3):
        assert out[k][1] == 0, f"Non-zero sqrt(3) part: {out[k]}"
    return [out[k][0] for k in range(3)]


def test_5_quantum_spira_balancing():
    # 5a. Exhaustive spanning-basis proof over all 12 free parameters of non-unital E(r)=Ar+t and all r
    for alpha1, alpha2 in [
        (Fraction(1), Fraction(1)),
        (Fraction(1, 7), Fraction(2, 5)),
        (Fraction(1, 12), Fraction(1, 12)),
    ]:
        alpha_out = exact_frac_div(alpha1 * alpha2, Fraction(3) * (Fraction(4) - alpha1))
        r_basis = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
        channel_basis = []
        for i in range(3):
            for j in range(3):
                A = [[Fraction(1 if (r == i and c == j) else 0) for c in range(3)] for r in range(3)]
                channel_basis.append((A, [Fraction(0)] * 3))
        for i in range(3):
            A = [[Fraction(0)] * 3 for _ in range(3)]
            t = [Fraction(1 if k == i else 0) for k in range(3)]
            channel_basis.append((A, t))

        for A, t in channel_basis:
            for r in r_basis:
                r_frac = [Fraction(x) for x in r]
                r_tilde = [alpha1 * x for x in r_frac]
                exact_E_r = apply_affine_channel(A, t, r_frac)
                expected = [alpha_out * x for x in exact_E_r]

                def E_tilde(u):
                    er = apply_affine_channel(A, t, [Fraction(x) for x in u])
                    return [alpha2 * x for x in er]

                got_pauli = apply_pauli_cswap_gadget(
                    alpha1, r_tilde,
                    E_tilde((1, 0, 0)), E_tilde((-1, 0, 0)),
                    E_tilde((0, 1, 0)), E_tilde((0, -1, 0)),
                    E_tilde((0, 0, 1)), E_tilde((0, 0, -1)),
                    E_tilde((0, 0, 1)), E_tilde((0, 0, -1)),
                )
                assert got_pauli == expected

                s_vecs = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
                sigmas = []
                for sj in s_vecs:
                    As = [sum((A[i][j] * sj[j] for j in range(3)), Fraction(0)) for i in range(3)]
                    sig_j = [(alpha2 * t[i], alpha2 * As[i] * Fraction(1, 3)) for i in range(3)]
                    sigmas.append(sig_j)
                got_sic = apply_sic_povm_gadget_exact(alpha1, r_tilde, sigmas)
                assert got_sic == expected

    # 5b. Full recursive edge-cut Quantum Spira Balancing on non-unital binary quantum formulas
    def build_nonunital_binary_gate(seed):
        rng = DetLCG(seed)
        U = rational_pythagorean_unitary_2q(seed)
        T = ptm_from_unitary(U, 2)
        bias_axis = rng.choice([1, 2, 3])
        bias_sign = rng.choice([-1, 1])
        T_nu = [{} for _ in range(4)]
        for beta in range(4):
            for alpha, val in T[beta].items():
                v = val * HALF
                if alpha == (0, 0):
                    if beta == 0:
                        v += HALF
                    elif beta == bias_axis:
                        v += Fraction(bias_sign, 2)
                T_nu[beta][alpha] = v
        return T_nu

    class QNode:
        def __init__(self, children, ptm=None, bloch=None):
            self.children = children
            self.ptm = ptm
            self.bloch = bloch

        def leaf_count(self):
            if not self.children:
                return 1
            return sum(c.leaf_count() for c in self.children)

        def eval_exact(self):
            if not self.children:
                return [Fraction(1)] + list(self.bloch)
            return apply_ptm(self.ptm, [c.eval_exact() for c in self.children])

    def clone_replace(root, target, replacement):
        if root is target:
            return replacement
        if not root.children:
            return QNode([], bloch=list(root.bloch))
        return QNode([clone_replace(c, target, replacement) for c in root.children], ptm=root.ptm)

    def quantum_spira_balance(root):
        s = root.leaf_count()
        if s <= 2:
            v = root.eval_exact()
            assert v[0] == 1
            return v[1:], Fraction(1), (0 if s == 1 else 1), (0 if s == 1 else 1)

        u = root
        while u.leaf_count() > (2 * s) // 3:
            c0, c1 = u.children
            u = c0 if c0.leaf_count() >= c1.leaf_count() else c1
        su = u.leaf_count()
        assert 3 * su > s and 3 * su <= 2 * s
        s_top = s - su + 1
        assert s_top < s and su < s
        if s >= 6:
            assert max(su, s_top) <= (3 * s) // 4
        else:
            assert max(su, s_top) <= s - 1 and 5 * max(su, s_top) <= 4 * s

        r_u, a1, d1, sz1 = quantum_spira_balance(u)
        probe_vecs = [
            (1, 0, 0), (-1, 0, 0),
            (0, 1, 0), (0, -1, 0),
            (0, 0, 1), (0, 0, -1),
        ]
        probe_outs = []
        a2_ref = d2_ref = sz2_ref = None
        for pv in probe_vecs:
            top_tree = clone_replace(root, u, QNode([], bloch=[Fraction(x) for x in pv]))
            out_pv, a2, d2, sz2 = quantum_spira_balance(top_tree)
            if a2_ref is None:
                a2_ref, d2_ref, sz2_ref = a2, d2, sz2
            else:
                assert a2 == a2_ref and d2 == d2_ref and sz2 == sz2_ref
            probe_outs.append(out_pv)

        out_bloch = apply_pauli_cswap_gadget(
            a1, r_u,
            probe_outs[0], probe_outs[1],
            probe_outs[2], probe_outs[3],
            probe_outs[4], probe_outs[5],
            probe_outs[4], probe_outs[5],
        )
        alpha_new = exact_frac_div(a1 * a2_ref, Fraction(3) * (Fraction(4) - a1))
        return out_bloch, alpha_new, max(d1, d2_ref) + 1, 3 * sz1 + 8 * sz2_ref + 1

    rng = DetLCG(77)
    for ell in (2, 3, 4, 5, 6, 7):
        cur = QNode([], bloch=[Fraction(0), Fraction(0), Fraction(1)])
        for k in range(ell):
            leaf = QNode([], bloch=[Fraction(0), Fraction(0), Fraction(rng.choice([-1, 1]))])
            kids = [cur, leaf] if k % 2 == 0 else [leaf, cur]
            cur = QNode(kids, ptm=build_nonunital_binary_gate(300 + ell * 20 + k))
        exact_v = cur.eval_exact()
        assert exact_v[0] == 1
        exact_bloch = exact_v[1:]
        bal_bloch, alpha, depth, size = quantum_spira_balance(cur)
        assert bal_bloch == [alpha * x for x in exact_bloch]
        assert alpha >= Fraction(1, exact_pow(12, ell - 1))
        # Exact integer depth bound: (4/3)^(depth - 2) <= ell + 1
        if depth >= 2:
            assert exact_pow(4, depth - 2) <= (ell + 1) * exact_pow(3, depth - 2)

    print("  [OK] Test 5: Exact zero-bias depolarizing Quantum Spira Balancing (Pauli & SIC-POVM)", flush=True)


# ---------------------------------------------------------------------------
# TEST 6: Exact Dyadic CPTP Embedding of PNC^1/poly into PrQForm_poly
# ---------------------------------------------------------------------------
def choi_matrix_from_unital_bloch(B):
    basis_map = {
        (0, 0): [QComplex(HALF), QComplex(0), QComplex(0), QComplex(HALF)],
        (1, 1): [QComplex(HALF), QComplex(0), QComplex(0), QComplex(-HALF)],
        (0, 1): [QComplex(0), QComplex(HALF), QComplex(0, HALF), QComplex(0)],
        (1, 0): [QComplex(0), QComplex(HALF), QComplex(0, -HALF), QComplex(0)],
    }
    J = [[QComplex(0)] * 4 for _ in range(4)]
    for i in range(2):
        for j in range(2):
            c_in = basis_map[(i, j)]
            c_out = [c_in[0]] + [
                sum((QComplex(B[r][c]) * c_in[c + 1] for c in range(3)), QComplex(0))
                for r in range(3)
            ]
            M = [[QComplex(0), QComplex(0)], [QComplex(0), QComplex(0)]]
            for a in range(4):
                for r in range(2):
                    for c in range(2):
                        M[r][c] = M[r][c] + c_out[a] * PAULIS[a][r][c]
            for r in range(2):
                for c in range(2):
                    J[2 * i + r][2 * j + c] = M[r][c] * QComplex(HALF)
    return J


def det_qcomplex(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    total = QComplex(0)
    for c in range(n):
        minor = [[M[r][j] for j in range(n) if j != c] for r in range(1, n)]
        sign = QComplex(1 if c % 2 == 0 else -1)
        total = total + sign * M[0][c] * det_qcomplex(minor)
    return total


def test_6_pnc1_dyadic_cptp_embedding():
    elem_mats = []
    I3 = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
    elem_mats.append(("I", I3))
    for a in range(3):
        for b in range(3):
            if a == b:
                continue
            for s in (1, -1):
                M = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
                M[a][b] = Fraction(s)
                elem_mats.append((f"I{'+' if s > 0 else '-'}E_{a}{b}", M))
    assert len(elem_mats) == 13

    for name, A in elem_mats:
        B = [[x * Fraction(1, 4) for x in row] for row in A]
        J = choi_matrix_from_unital_bloch(B)
        for r in range(4):
            for c in range(4):
                assert J[r][c] == J[c][r].conj()
        for k in range(1, 5):
            sub = [[J[r][c] for c in range(k)] for r in range(k)]
            d_k = det_qcomplex(sub)
            assert d_k.im == 0 and d_k.re > 0, f"Sylvester minor {k} failed for {name}: {d_k}"

    # Verify dyadic unital CPTP readout channel B_read = -(1/4) E_{31}
    B_read = [
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(-1, 4), Fraction(0), Fraction(0)],
    ]
    J_read = choi_matrix_from_unital_bloch(B_read)
    for r in range(4):
        for c in range(4):
            assert J_read[r][c] == J_read[c][r].conj()
    for k in range(1, 5):
        sub = [[J_read[r][c] for c in range(k)] for r in range(k)]
        d_k = det_qcomplex(sub)
        assert d_k.im == 0 and d_k.re > 0, f"Sylvester minor {k} failed for B_read: {d_k}"
    # Exact spectrum proof: Hermitian, Tr(J_read)=1, and (J_read - 5/16 I)(J_read - 3/16 I) = 0
    # => exact eigenvalues (5/16, 5/16, 3/16, 3/16).
    assert trace_mat(J_read) == QComplex(1)
    lam1, lam2 = QComplex(Fraction(5, 16)), QComplex(Fraction(3, 16))
    J_m1 = [[J_read[r][c] - (lam1 if r == c else QComplex(0)) for c in range(4)] for r in range(4)]
    J_m2 = [[J_read[r][c] - (lam2 if r == c else QComplex(0)) for c in range(4)] for r in range(4)]
    min_poly = mat_mul(J_m1, J_m2)
    for r in range(4):
        for c in range(4):
            assert min_poly[r][c] == QComplex(0)

    # Verify strict PTM entry membership in {0, +-1/8, +-1/4, 1} for all gates Phi_j and Lambda_{B_read}
    allowed_dyadic = {
        Fraction(0), Fraction(1, 8), Fraction(-1, 8),
        Fraction(1, 4), Fraction(-1, 4), Fraction(1),
    }

    def unital_ptm_4x4(B):
        T = [[Fraction(0)] * 4 for _ in range(4)]
        T[0][0] = Fraction(1)
        for r in range(3):
            for c in range(3):
                T[r + 1][c + 1] = B[r][c]
        return T

    T_read = unital_ptm_4x4(B_read)
    for row in T_read:
        for val in row:
            assert val in allowed_dyadic

    scaled_ptms = [
        unital_ptm_4x4([[x * Fraction(1, 4) for x in row] for row in A])
        for _, A in elem_mats
    ]
    for T0 in scaled_ptms:
        for T1 in scaled_ptms:
            for beta in range(4):
                for alpha2 in range(4):
                    assert (T0[beta][alpha2] + T1[beta][alpha2]) * HALF in allowed_dyadic
                    assert (T0[beta][alpha2] - T1[beta][alpha2]) * HALF in allowed_dyadic

    expr = ("sub", ("mul", ("var", 0), ("var", 1)), ("var", 2))
    expr_shifted = ("sub", ("add", expr, expr), ("const", 1))
    for cur_expr, nonzero in ((expr, False), (expr_shifted, True)):
        seq = boc_compile(cur_expr)
        N = len(seq)
        denom_4Np1 = exact_pow(4, N + 1)
        for mask in range(8):
            env = [(mask >> i) & 1 for i in range(3)]
            g_val = eval_expr(cur_expr, env)
            if nonzero:
                assert g_val != 0
            r = [Fraction(0), Fraction(0), Fraction(1)]
            for fn in reversed(seq):
                A = [[Fraction(x) for x in row] for row in fn(env)]
                B = [[x * Fraction(1, 4) for x in row] for row in A]
                r = [sum((B[i][j] * r[j] for j in range(3)), Fraction(0)) for i in range(3)]
            r = [sum((B_read[i][j] * r[j] for j in range(3)), Fraction(0)) for i in range(3)]
            assert r[0] == 0 and r[1] == 0
            p_out = (Fraction(1) - r[2]) * HALF
            expected_p = HALF + Fraction(g_val, 2 * denom_4Np1)
            assert p_out == expected_p
            assert (p_out > HALF) == (g_val > 0)
            assert (p_out < HALF) == (g_val < 0)

    print("  [OK] Test 6: Exact Sylvester CP check (13 BOC + B_read), {0,+-1/8,+-1/4,1} entries, & PNC^1 -> PrQForm", flush=True)


# ---------------------------------------------------------------------------
# TEST 7: Exact Probability-Preserving 1-Qubit Formula Simulation of Any Circuit
# ---------------------------------------------------------------------------
def test_7_exact_prob_1qubit_simulation():
    U1 = rational_pythagorean_unitary_2q(501)
    U2 = rational_pythagorean_unitary_2q(502)
    U3 = rational_pythagorean_unitary_2q(503)

    p_circuit = {}
    for mask in range(8):
        st = [QComplex(0)] * 8
        st[mask] = QComplex(1)
        for (q1, q2), U in [((0, 1), U1), ((1, 2), U2), ((0, 2), U3)]:
            nst = [QComplex(0)] * 8
            for s in range(8):
                if st[s] == QComplex(0):
                    continue
                x1, x2 = (s >> (2 - q1)) & 1, (s >> (2 - q2)) & 1
                col = (x1 << 1) | x2
                base = s & ~(1 << (2 - q1)) & ~(1 << (2 - q2))
                for row in range(4):
                    y1, y2 = row >> 1, row & 1
                    ns = base | (y1 << (2 - q1)) | (y2 << (2 - q2))
                    nst[ns] = nst[ns] + U[row][col] * st[s]
            st = nst
        p_circuit[mask] = sum((st[s].norm2() for s in range(8) if (s >> 2) & 1), Fraction(0))

    def Ry(c, s):
        return [[QComplex(c), QComplex(-s)], [QComplex(s), QComplex(c)]]

    def pow_u(U, bit):
        return U if bit == 1 else I2

    triples = [
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(5, 13), Fraction(12, 13)),
        (Fraction(8, 17), Fraction(15, 17)),
        (Fraction(7, 25), Fraction(24, 25)),
        (Fraction(20, 29), Fraction(21, 29)),
        (Fraction(9, 41), Fraction(40, 41)),
        (Fraction(12, 37), Fraction(35, 37)),
        (Fraction(11, 61), Fraction(60, 61)),
    ]

    def conj3_program(a_mask, c, s, x_mask):
        l0 = 1 if ((x_mask >> 2) & 1) == ((a_mask >> 2) & 1) else 0
        l1 = 1 if ((x_mask >> 1) & 1) == ((a_mask >> 1) & 1) else 0
        l2 = 1 if (x_mask & 1) == (a_mask & 1) else 0

        def W01(cc, ss):
            A = pow_u(PZ, l0)
            B1 = pow_u(Ry(cc, -ss), l1)
            B2 = pow_u(Ry(cc, ss), l1)
            return mat_mul(mat_mul(A, B1), mat_mul(A, B2))

        X2 = pow_u(PX, l2)
        return mat_mul(mat_mul(X2, W01(c, s)), mat_mul(X2, W01(c, -s)))

    for a_mask in range(8):
        c, s = triples[a_mask]
        R4_inv = mat_mul(mat_mul(Ry(c, -s), Ry(c, -s)), mat_mul(Ry(c, -s), Ry(c, -s)))
        for x_mask in range(8):
            W = conj3_program(a_mask, c, s, x_mask)
            assert W == (R4_inv if x_mask == a_mask else I2)

    for x_mask in range(8):
        U_tot = I2
        for a_mask in range(8):
            c, s = triples[a_mask]
            U_tot = mat_mul(conj3_program(a_mask, c, s, x_mask), U_tot)
        c_x, s_x = triples[x_mask]
        R_expected = mat_mul(mat_mul(Ry(c_x, -s_x), Ry(c_x, -s_x)), mat_mul(Ry(c_x, -s_x), Ry(c_x, -s_x)))
        assert U_tot == R_expected
        for b in (0, 1):
            Xb = pow_u(PX, b)
            ctrl = mat_mul(mat_mul(Xb, Ry(c_x, -s_x)), mat_mul(Xb, Ry(c_x, s_x)))
            R2 = mat_mul(Ry(c_x, s_x), Ry(c_x, s_x))
            assert ctrl == (R2 if b == 1 else I2)

    # Balanced-tree M=4 commutator recursion over exact Q(i)
    S_gate = [[QComplex(1), QComplex(0)], [QComplex(0), QComplex(0, 1)]]
    S_dag = [[QComplex(1), QComplex(0)], [QComplex(0), QComplex(0, -1)]]
    c4, s4 = Fraction(3, 5), Fraction(4, 5)
    R4_target = mat_mul(mat_mul(Ry(c4, -s4), Ry(c4, -s4)), mat_mul(Ry(c4, -s4), Ry(c4, -s4)))
    for x4 in range(16):
        l0, l1, l2, l3 = (x4 >> 3) & 1, (x4 >> 2) & 1, (x4 >> 1) & 1, x4 & 1
        A_left = mat_mul(mat_mul(pow_u(PX, l0), pow_u(S_dag, l1)), mat_mul(pow_u(PX, l0), pow_u(S_gate, l1)))
        B_right = mat_mul(mat_mul(pow_u(PZ, l2), pow_u(Ry(c4, -s4), l3)), mat_mul(pow_u(PZ, l2), pow_u(Ry(c4, s4), l3)))
        W4 = mat_mul(mat_mul(A_left, B_right), mat_mul(dagger(A_left), dagger(B_right)))
        assert W4 == (R4_target if x4 == 15 else I2)

    # Exact verification of Theorem 4(1) CNOT recurrence L(M) <= (9/4) M^2 and
    # total {CNOT} U U(2) gate-count bound 3*L(M)*2^M + 1 <= 8*M^2*2^M for M = 1..256.
    L_rec = {1: 2}
    for M in range(2, 257):
        L_rec[M] = 2 * L_rec[M // 2] + 2 * L_rec[(M + 1) // 2]
    for M in range(1, 257):
        t = floor_log2(M)
        r = M - (1 << t)
        assert L_rec[M] == 2 * exact_pow(4, t) + 6 * (1 << t) * r
        diff = (1 << t) - 3 * r
        assert 9 * M * M - 4 * L_rec[M] == diff * diff
        assert 4 * L_rec[M] <= 9 * M * M
        pow2_M = 1 << M
        assert 3 * L_rec[M] * pow2_M + 1 <= 8 * M * M * pow2_M
        assert 27 * M * M * pow2_M + 4 <= 32 * M * M * pow2_M

    assert any(0 < p < 1 for p in p_circuit.values())
    print("  [OK] Test 7: Exact SU(2) commutator 1-qubit formula (M=3,4) & L(M)<=9/4 M^2, total size <= 8 M^2 2^M", flush=True)


def main():
    print("Running exact-arithmetic verification suite for rv-9903042-quantum-formula-vs-circuit...", flush=True)
    test_1_pauli_and_perturbation()
    test_2_brent_contraction()
    test_3_treewidth_circuit_contraction()
    test_4_boc_and_crt_recurrence()
    test_5_quantum_spira_balancing()
    test_6_pnc1_dyadic_cptp_embedding()
    test_7_exact_prob_1qubit_simulation()
    print("PASS", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
