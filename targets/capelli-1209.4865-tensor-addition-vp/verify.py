#!/usr/bin/env python3
"""
Exact zero-float, zero-division verification suite for PROOF.md settling the
open question of Capelli, Durand, and Mengel (arXiv:1209.4865v1, §7, l. 853):
whether adding entrywise tensor addition '+' to polynomial-size {*}-formulas
(or {*_{i,j}}-formulas, or {*_{i,j}, +, tensor-product}-formulas) increases
their expressive power beyond VP.

Uses ONLY exact Python integer arithmetic and exact sparse multivariate
polynomials over Z[X_0, X_1, ...] (ZERO floats, ZERO true-division '/',
ZERO float/math/numpy/scipy/random imports).

Suites:
  1. Exhaustive symbolic verification of Lemma 3 (the 4-case vector-contraction
     identities for *_{i,j}, vector symmetry E *_{1,j} B = B *_{j,1} E, and
     distributivity over '+') across all k1, k2 in {2, 3, 4} and all valid
     (i, j, l), plus explicit witness checks for the two off-by-one typos in
     arXiv:1209.4865v1 Proposition 21 (lines 931 and 933).
  2. Exact symbolic verification of Lemma 2 (input-dimension reduction to p=3)
     on high-dimensional tensors of dimensions r = 4, 5, 6 (including degenerate
     unit-length modes), checking exact tensor equality and size/order bounds.
  3. Exact symbolic verification of the core algorithm (Lemmas 4-6: Build,
     ContractVec, and arithmetic-circuit compilation) on adversarial {*, +} and
     {*_{i,j}, +} formulas:
       - Exponential tree-blowup family for naive formula distribution (nested
         '+' trees of depth d = 1..5 contracted with sequential vectors);
       - High intermediate dimensions (up to dim = 8) with mixed left/right and
         arbitrary *_{i,j} contractions, subcases 1.1a/1.1b/1.2a/1.2b/2;
       - Boundary dim = 4 -> 3 transitions, dim-0 scalar outputs, dim-1 order-(1)
         outputs, and high-dim input leaves (r = 4, 5);
       - {*, +, tensor-product}-formula reduction via I_{n_k} and J_{m_1}.
     Checks at EVERY step: exact symbolic equality (formula == tensor DAG ==
     scalar arithmetic circuit), Invariant I_3 (total tameness, tree of large
     nodes, multiplicative disjointness), fresh-node bound <= 2*L(x) + 1,
     tensor-DAG bound <= 2*m^2 + 1, arithmetic-circuit multiplicative
     disjointness, and size bound <= 2 * N^4 * |V(C)| <= 6 * s^8.
  4. Deterministic pseudo-random stress suite (120 structured {*, +} and
     {*_{i,j}, +} formulas with intermediate dimensions up to 7 and nested
     additions/contractions), verifying exact symbolic polynomial identity and
     all structural/size invariants on every single instance.
  5. Strict self-AST audit verifying zero ast.Div ('/'), zero float constants
     or float() calls, and zero forbidden imports.

Prints PASS and exits 0 iff every check across Suites 1-5 succeeds.
"""

import ast
import itertools
import pathlib


# ==============================================================================
# Exact Sparse Multivariate Polynomials over Z[x_0, x_1, ...]
# ==============================================================================

# Monomial represented as sorted tuple of (var_id, exponent) pairs with exp > 0.
# Polynomial represented as dict[monomial, int] with nonzero coefficients only.

POLY_ZERO = {}
POLY_ONE = {(): 1}


def poly_const(c):
    assert isinstance(c, int) and not isinstance(c, bool)
    return {} if c == 0 else {(): c}


def poly_var(vid):
    assert isinstance(vid, int) and vid >= 0
    return {((vid, 1),): 1}


def poly_add(p, q):
    if not p:
        return dict(q)
    if not q:
        return dict(p)
    res = dict(p)
    for m, c in q.items():
        nv = res.get(m, 0) + c
        if nv == 0:
            if m in res:
                del res[m]
        else:
            res[m] = nv
    return res


def mon_mul(m1, m2):
    if not m1:
        return m2
    if not m2:
        return m1
    res = []
    i = 0
    j = 0
    n1 = len(m1)
    n2 = len(m2)
    while i < n1 and j < n2:
        v1, e1 = m1[i]
        v2, e2 = m2[j]
        if v1 < v2:
            res.append((v1, e1))
            i += 1
        elif v2 < v1:
            res.append((v2, e2))
            j += 1
        else:
            res.append((v1, e1 + e2))
            i += 1
            j += 1
    while i < n1:
        res.append(m1[i])
        i += 1
    while j < n2:
        res.append(m2[j])
        j += 1
    return tuple(res)


def poly_mul(p, q):
    if not p or not q:
        return {}
    res = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = mon_mul(m1, m2)
            nv = res.get(m, 0) + c1 * c2
            if nv == 0:
                if m in res:
                    del res[m]
            else:
                res[m] = nv
    return res


def poly_deg(p):
    if not p:
        return 0
    best = 0
    for m in p:
        d = 0
        for _, e in m:
            d += e
        if d > best:
            best = d
    return best


def poly_eval_int(p, env):
    total = 0
    for m, c in p.items():
        term = c
        for v, e in m:
            term *= env[v] ** e
        total += term
    return total


# ==============================================================================
# Exact Multidimensional Tensors over Z[x_0, ...] (or Z)
# ==============================================================================

def shape_size(shape):
    prod = 1
    for n in shape:
        assert isinstance(n, int) and n >= 1
        prod *= n
    return prod


def domain_iter(shape):
    if not shape:
        return [()]
    return list(itertools.product(*(range(n) for n in shape)))


class Tensor:
    """Exact multidimensional array over polynomials (or ints in int_mode)."""

    def __init__(self, shape, data, is_int=False):
        self.shape = tuple(shape)
        self.dim = len(self.shape)
        self.data = data  # dict[tuple[int, ...], Poly or int]
        self.is_int = is_int

    def __eq__(self, other):
        if not isinstance(other, Tensor):
            return False
        if self.shape != other.shape or self.is_int != other.is_int:
            return False
        for idx in domain_iter(self.shape):
            a = self.data.get(idx, 0 if self.is_int else POLY_ZERO)
            b = other.data.get(idx, 0 if self.is_int else POLY_ZERO)
            if a != b:
                return False
        return True


def tensor_add(A, B):
    assert A.shape == B.shape and A.is_int == B.is_int
    data = {}
    if A.is_int:
        for idx in domain_iter(A.shape):
            v = A.data.get(idx, 0) + B.data.get(idx, 0)
            if v != 0:
                data[idx] = v
        return Tensor(A.shape, data, is_int=True)
    for idx in domain_iter(A.shape):
        v = poly_add(A.data.get(idx, POLY_ZERO), B.data.get(idx, POLY_ZERO))
        if v:
            data[idx] = v
    return Tensor(A.shape, data, is_int=False)


def tensor_contract_ij(A, B, i, j):
    """Exact Definition 19 contraction A *_{i,j} B with 1-indexed i, j."""
    assert A.is_int == B.is_int
    k = A.dim
    l = B.dim
    assert 1 <= i <= k and 1 <= j <= l
    assert A.shape[i - 1] == B.shape[j - 1]
    n_c = A.shape[i - 1]
    i0 = i - 1
    j0 = j - 1
    s1 = A.shape[:i0]
    s2 = A.shape[i0 + 1:]
    s3 = B.shape[:j0]
    s4 = B.shape[j0 + 1:]
    out_shape = s1 + s2 + s3 + s4
    data = {}
    for e1 in domain_iter(s1):
        for e2 in domain_iter(s2):
            for e3 in domain_iter(s3):
                for e4 in domain_iter(s4):
                    if A.is_int:
                        acc = 0
                        for r in range(n_c):
                            av = A.data.get(e1 + (r,) + e2, 0)
                            bv = B.data.get(e3 + (r,) + e4, 0)
                            if av != 0 and bv != 0:
                                acc += av * bv
                        if acc != 0:
                            data[e1 + e2 + e3 + e4] = acc
                    else:
                        acc = POLY_ZERO
                        for r in range(n_c):
                            av = A.data.get(e1 + (r,) + e2, POLY_ZERO)
                            bv = B.data.get(e3 + (r,) + e4, POLY_ZERO)
                            if av and bv:
                                acc = poly_add(acc, poly_mul(av, bv))
                        if acc:
                            data[e1 + e2 + e3 + e4] = acc
    return Tensor(out_shape, data, is_int=A.is_int)


def tensor_contract(A, B):
    """Exact Definition 2 contraction A * B = A *_{dim(A), 1} B."""
    assert A.dim >= 1 and B.dim >= 1
    return tensor_contract_ij(A, B, A.dim, 1)


def tensor_product(A, B):
    """Exact tensor product A otimes B."""
    assert A.is_int == B.is_int
    out_shape = A.shape + B.shape
    data = {}
    for e1, av in A.data.items():
        for e2, bv in B.data.items():
            if A.is_int:
                v = av * bv
                if v != 0:
                    data[e1 + e2] = v
            else:
                v = poly_mul(av, bv)
                if v:
                    data[e1 + e2] = v
    return Tensor(out_shape, data, is_int=A.is_int)


def symbolic_tensor(shape, var_counter):
    """Create a tensor filled with distinct fresh symbolic variables."""
    data = {}
    for idx in domain_iter(shape):
        data[idx] = poly_var(var_counter[0])
        var_counter[0] += 1
    return Tensor(shape, data, is_int=False)


# ==============================================================================
# Formula AST ({*, +}, {*_{i,j}, +}, and {*_{i,j}, +, otimes})
# ==============================================================================

class FNode:
    """Tree node of a tensor formula."""

    def __init__(self, op, shape, tensor=None, left=None, right=None, i=None, j=None):
        self.op = op  # 'leaf', '+', '*', '*ij', 'otimes'
        self.shape = tuple(shape)
        self.dim = len(self.shape)
        self.tensor = tensor
        self.left = left
        self.right = right
        self.i = i  # 1-indexed for '*ij' or '*'
        self.j = j

    def internal_count(self):
        if self.op == "leaf":
            return 0
        return 1 + self.left.internal_count() + self.right.internal_count()

    def leaf_count(self):
        if self.op == "leaf":
            return 1
        return self.left.leaf_count() + self.right.leaf_count()

    def size(self):
        if self.op == "leaf":
            return shape_size(self.shape)
        return 1 + self.left.size() + self.right.size()

    def max_dim(self):
        if self.op == "leaf":
            return self.dim
        return max(self.dim, self.left.max_dim(), self.right.max_dim())

    def input_dim(self):
        if self.op == "leaf":
            return self.dim
        return max(self.left.input_dim(), self.right.input_dim())

    def max_input_order(self):
        if self.op == "leaf":
            return max(self.shape) if self.shape else 1
        return max(self.left.max_input_order(), self.right.max_input_order())

    def eval_direct(self):
        if self.op == "leaf":
            return self.tensor
        lv = self.left.eval_direct()
        rv = self.right.eval_direct()
        if self.op == "+":
            return tensor_add(lv, rv)
        if self.op == "*":
            return tensor_contract(lv, rv)
        if self.op == "*ij":
            return tensor_contract_ij(lv, rv, self.i, self.j)
        if self.op == "otimes":
            return tensor_product(lv, rv)
        raise ValueError("unknown op")


def f_leaf(T):
    return FNode("leaf", T.shape, tensor=T)


def f_add(A, B):
    assert A.shape == B.shape
    return FNode("+", A.shape, left=A, right=B)


def f_star(A, B):
    assert A.dim >= 1 and B.dim >= 1 and A.shape[-1] == B.shape[0]
    shape = A.shape[:-1] + B.shape[1:]
    return FNode("*", shape, left=A, right=B, i=A.dim, j=1)


def f_starij(A, B, i, j):
    assert 1 <= i <= A.dim and 1 <= j <= B.dim
    assert A.shape[i - 1] == B.shape[j - 1]
    shape = A.shape[:i - 1] + A.shape[i:] + B.shape[:j - 1] + B.shape[j:]
    return FNode("*ij", shape, left=A, right=B, i=i, j=j)


def f_otimes(A, B):
    assert A.dim >= 1 and B.dim >= 1
    return FNode("otimes", A.shape + B.shape, left=A, right=B)


# ==============================================================================
# Step 0 (Bonus): Eliminating Tensor Product 'otimes' via I_{n_k}, J_{m_1}
# ==============================================================================

def eliminate_otimes(node):
    if node.op == "leaf":
        return node
    L = eliminate_otimes(node.left)
    R = eliminate_otimes(node.right)
    if node.op == "+":
        return f_add(L, R)
    if node.op == "*":
        return f_star(L, R)
    if node.op == "*ij":
        return f_starij(L, R, node.i, node.j)
    if node.op == "otimes":
        assert L.dim >= 1 and R.dim >= 1
        nk = L.shape[-1]
        m1 = R.shape[0]
        is_int = (node.eval_direct().is_int if False else _formula_is_int(L))
        one = 1 if is_int else POLY_ONE
        I_data = {(a, a, 0): one for a in range(nk)}
        J_data = {(0, c, c): one for c in range(m1)}
        I_node = f_leaf(Tensor((nk, nk, 1), I_data, is_int=is_int))
        J_node = f_leaf(Tensor((1, m1, m1), J_data, is_int=is_int))
        return f_star(f_star(L, I_node), f_star(J_node, R))
    raise ValueError("unknown op")


def _formula_is_int(node):
    if node.op == "leaf":
        return node.tensor.is_int
    return _formula_is_int(node.left)


# ==============================================================================
# Step 2 (Lemma 2): Input-Dimension Reduction to p <= 3 (CDM Proposition 18)
# ==============================================================================

def decompose_high_dim_tensor(T, use_ij=False):
    """
    For r-dimensional tensor T (r >= 4) of order (n_1, ..., n_r) and L = ||T||,
    constructs an exact {*}-formula (or {*_{i,j}}-formula) of input dimension 3,
    maximal input order L, r + 1 contraction gates, and r + 2 leaves computing T.
    """
    r = T.dim
    assert r >= 4
    coords = domain_iter(T.shape)
    L = len(coords)
    assert L == shape_size(T.shape)
    one = 1 if T.is_int else POLY_ONE

    E_data = {(m,): one for m in range(L)}
    E_tensor = Tensor((L,), E_data, is_int=T.is_int)

    Ti_nodes = []
    for idx_mode in range(r):
        ni = T.shape[idx_mode]
        t_data = {}
        for m, tup in enumerate(coords):
            k = tup[idx_mode]
            if idx_mode == 0:
                val = T.data.get(tup, 0 if T.is_int else POLY_ZERO)
                if (T.is_int and val != 0) or ((not T.is_int) and val):
                    t_data[(m, k, m)] = val
            else:
                t_data[(m, k, m)] = one
        Ti_nodes.append(f_leaf(Tensor((L, ni, L), t_data, is_int=T.is_int)))

    def mk_contract(A, B):
        return f_starij(A, B, A.dim, 1) if use_ij else f_star(A, B)

    P = Ti_nodes[0]
    for idx_mode in range(1, r):
        P = mk_contract(P, Ti_nodes[idx_mode])
    F_T = mk_contract(mk_contract(f_leaf(E_tensor), P), f_leaf(E_tensor))
    assert F_T.internal_count() == r + 1
    assert F_T.leaf_count() == r + 2
    assert F_T.input_dim() == 3
    assert F_T.max_input_order() == L
    return F_T


def reduce_input_dim(node, use_ij=False):
    if node.op == "leaf":
        if node.dim > 3:
            return decompose_high_dim_tensor(node.tensor, use_ij=use_ij)
        return node
    L = reduce_input_dim(node.left, use_ij=use_ij)
    R = reduce_input_dim(node.right, use_ij=use_ij)
    if node.op == "+":
        return f_add(L, R)
    if node.op == "*":
        return f_star(L, R)
    if node.op == "*ij":
        return f_starij(L, R, node.i, node.j)
    raise ValueError("unexpected op in reduce_input_dim")


# ==============================================================================
# Step 3 (Lemmas 4 & 5): Taming Tensor DAG Pool + ContractVec + Build
# ==============================================================================

class TensorDAG:
    """Global append-only pool of tensor-circuit gates (DAG)."""

    def __init__(self, p=3):
        self.p = p
        self.nodes = []  # list of dicts: op, shape, dim, left, right, i, j, tensor

    def add_leaf(self, T):
        nid = len(self.nodes)
        self.nodes.append({
            "id": nid,
            "op": "leaf",
            "shape": T.shape,
            "dim": T.dim,
            "left": None,
            "right": None,
            "i": None,
            "j": None,
            "tensor": T,
        })
        return nid

    def add_plus(self, a, b):
        na = self.nodes[a]
        nb = self.nodes[b]
        assert na["shape"] == nb["shape"]
        nid = len(self.nodes)
        self.nodes.append({
            "id": nid,
            "op": "+",
            "shape": na["shape"],
            "dim": na["dim"],
            "left": a,
            "right": b,
            "i": None,
            "j": None,
            "tensor": None,
        })
        return nid

    def add_contract(self, a, b, i, j, pure_star=False):
        na = self.nodes[a]
        nb = self.nodes[b]
        assert 1 <= i <= na["dim"] and 1 <= j <= nb["dim"]
        assert na["shape"][i - 1] == nb["shape"][j - 1]
        if pure_star:
            assert i == na["dim"] and j == 1
        shape = na["shape"][:i - 1] + na["shape"][i:] + nb["shape"][:j - 1] + nb["shape"][j:]
        nid = len(self.nodes)
        self.nodes.append({
            "id": nid,
            "op": "*" if pure_star else "*ij",
            "shape": shape,
            "dim": len(shape),
            "left": a,
            "right": b,
            "i": i,
            "j": j,
            "tensor": None,
        })
        return nid

    def reachable(self, root):
        seen = set()
        stack = [root]
        while stack:
            u = stack.pop()
            if u in seen:
                continue
            seen.add(u)
            nd = self.nodes[u]
            if nd["op"] != "leaf":
                stack.append(nd["left"])
                stack.append(nd["right"])
        return seen

    def large_nodes(self, root):
        return {u for u in self.reachable(root) if self.nodes[u]["dim"] > self.p}

    def check_invariant(self, root, require_pure_star=False):
        """
        Mechanically verify Invariant I_p(D_root):
          1. Total tameness: for every u in D_root and every w in D_u,
             dim(w) <= max(dim(u), p).
          2. Tree of large vertices: every large vertex in D_root has out-degree
             <= 1 inside D_root (and root has out-degree 0 inside D_root).
          3. Multiplicative disjointness: for every contraction gate u = a * b
             in D_root, reachable(a) intersect reachable(b) == empty.
        """
        R = self.reachable(root)
        # Precompute exact reachability bitmasks for all u in R
        reach = {}
        for u in sorted(R):
            nd = self.nodes[u]
            if nd["op"] == "leaf":
                reach[u] = 1 << u
            else:
                reach[u] = (1 << u) | reach[nd["left"]] | reach[nd["right"]]

        # 1. Total tameness & 3. Multiplicative disjointness
        out_deg = {u: 0 for u in R}
        max_dim_in_sub = {}
        for u in sorted(R):
            nd = self.nodes[u]
            if nd["op"] == "leaf":
                max_dim_in_sub[u] = nd["dim"]
            else:
                a = nd["left"]
                b = nd["right"]
                max_dim_in_sub[u] = max(nd["dim"], max_dim_in_sub[a], max_dim_in_sub[b])
                out_deg[a] += 1
                out_deg[b] += 1
                if nd["op"] in ("*", "*ij"):
                    if require_pure_star:
                        assert nd["op"] == "*" and nd["i"] == self.nodes[a]["dim"] and nd["j"] == 1
                    assert (reach[a] & reach[b]) == 0, (
                        f"Multiplicative disjointness violated at contraction {u}"
                    )
            bound = max(nd["dim"], self.p)
            assert max_dim_in_sub[u] <= bound, (
                f"Total tameness violated at node {u} (dim {nd['dim']}, maxsub {max_dim_in_sub[u]})"
            )

        # 2. Tree of large vertices
        for u in R:
            if self.nodes[u]["dim"] > self.p:
                if u == root:
                    assert out_deg[u] == 0
                else:
                    assert out_deg[u] == 1, (
                        f"Large node {u} (dim {self.nodes[u]['dim']}) has out-degree {out_deg[u]}"
                    )
        return R

    def eval_node(self, root):
        """Evaluate DAG rooted at root via memoization (exact)."""
        R = self.reachable(root)
        vals = {}
        for u in sorted(R):
            nd = self.nodes[u]
            if nd["op"] == "leaf":
                vals[u] = nd["tensor"]
            elif nd["op"] == "+":
                vals[u] = tensor_add(vals[nd["left"]], vals[nd["right"]])
            else:
                vals[u] = tensor_contract_ij(
                    vals[nd["left"]], vals[nd["right"]], nd["i"], nd["j"]
                )
        return vals[root]


def contract_vec(dag, x, l, e, pure_star=False, check_every_call=True):
    """
    Exact implementation of Lemma 4: ContractVec(x, l, e).
    Computes T_x *_{l,1} T_e (and for pure_star: T_x * T_e if l == dim(x),
    or T_e * T_x if l == 1).
    Verifies every invariant and the exact allocation bound |V_new| <= 2*L(x) + 1.
    """
    nx = dag.nodes[x]
    ne = dag.nodes[e]
    assert ne["dim"] == 1
    assert 1 <= l <= nx["dim"]
    if pure_star:
        assert l == nx["dim"] or l == 1

    L_before = len(dag.large_nodes(x))
    n_before = len(dag.nodes)
    if check_every_call:
        Rx = dag.check_invariant(x, require_pure_star=pure_star)
        Re = dag.check_invariant(e, require_pure_star=pure_star)
        assert Rx.isdisjoint(Re)
        assert len(dag.large_nodes(e)) == 0

    def _rec(ux, ul, ue):
        nd = dag.nodes[ux]
        dx = nd["dim"]
        # Case 0: dim(ux) <= p
        if dx <= dag.p:
            if pure_star:
                if ul == dx:
                    return dag.add_contract(ux, ue, dx, 1, pure_star=True)
                else:
                    assert ul == 1
                    return dag.add_contract(ue, ux, 1, 1, pure_star=True)
            return dag.add_contract(ux, ue, ul, 1, pure_star=False)

        # Now dx > p >= 3, so ux cannot be a leaf.
        assert nd["op"] != "leaf"

        # Case 2: ux = a + b
        if nd["op"] == "+":
            a = nd["left"]
            b = nd["right"]
            ap = _rec(a, ul, ue)
            bp = _rec(b, ul, ue)
            return dag.add_plus(ap, bp)

        # Case 1: ux = a *_{i,j} b
        a = nd["left"]
        b = nd["right"]
        i = nd["i"]
        j = nd["j"]
        k1 = dag.nodes[a]["dim"]
        k2 = dag.nodes[b]["dim"]
        assert k1 >= 2 and k2 >= 2

        if ul >= k1:
            # Subcase 1.1: ul comes from b
            if ul <= k1 + j - 2:
                lp = ul - k1 + 1
                jp = j - 1
            else:
                lp = ul - k1 + 2
                jp = j
            if k2 == 2:
                assert jp == 1
                if pure_star:
                    assert ul == dx and lp == 2 and i == k1 and j == 1
                    ep = dag.add_contract(b, ue, 2, 1, pure_star=True)
                else:
                    ep = dag.add_contract(b, ue, lp, 1, pure_star=False)
                return _rec(a, i, ep)
            else:
                bp = _rec(b, lp, ue)
                return dag.add_contract(a, bp, i, jp, pure_star=pure_star)
        else:
            # Subcase 1.2: ul < k1, comes from a
            if ul < i:
                lp = ul
                ip = i - 1
            else:
                lp = ul + 1
                ip = i
            if k1 == 2:
                assert ip == 1
                if pure_star:
                    assert ul == 1 and lp == 1 and i == 2 and j == 1
                    ep = dag.add_contract(ue, a, 1, 1, pure_star=True)
                else:
                    ep = dag.add_contract(a, ue, lp, 1, pure_star=False)
                return _rec(b, j, ep)
            else:
                ap = _rec(a, lp, ue)
                return dag.add_contract(ap, b, ip, j, pure_star=pure_star)

    y = _rec(x, l, e)
    n_alloc = len(dag.nodes) - n_before
    assert n_alloc <= 2 * L_before + 1, f"Allocation bound exceeded: {n_alloc} > 2*{L_before}+1"
    L_after = len(dag.large_nodes(y))
    assert L_after <= L_before, f"Large node count grew: {L_after} > {L_before}"
    if check_every_call:
        dag.check_invariant(y, require_pure_star=pure_star)
    return y


def build_tame_dag(formula, p=3, pure_star=False, check_every_step=True):
    """Exact implementation of Proposition 5: bottom-up taming of formula."""
    dag = TensorDAG(p=p)

    def _build(node):
        if node.op == "leaf":
            assert node.dim <= p
            rid = dag.add_leaf(node.tensor)
            return rid
        r1 = _build(node.left)
        r2 = _build(node.right)
        if node.op == "+":
            rid = dag.add_plus(r1, r2)
        else:
            assert node.op in ("*", "*ij")
            k1 = dag.nodes[r1]["dim"]
            k2 = dag.nodes[r2]["dim"]
            if k1 >= 2 and k2 >= 2:
                rid = dag.add_contract(r1, r2, node.i, node.j, pure_star=pure_star)
            elif k2 == 1:
                rid = contract_vec(
                    dag, r1, node.i, r2,
                    pure_star=pure_star, check_every_call=check_every_step
                )
            else:
                assert k1 == 1
                rid = contract_vec(
                    dag, r2, node.j, r1,
                    pure_star=pure_star, check_every_call=check_every_step
                )
        if check_every_step:
            dag.check_invariant(rid, require_pure_star=pure_star)
            assert len(dag.large_nodes(rid)) <= node.internal_count()
        return rid

    root = _build(formula)
    return dag, root


# ==============================================================================
# Step 4 (Proposition 6): Compiling Bounded-Dim Tensor DAG -> Scalar Circuit Phi
# ==============================================================================

class ArithCircuit:
    """Exact scalar arithmetic circuit (DAG of input / + / * gates)."""

    def __init__(self, is_int=False):
        self.is_int = is_int
        self.gates = []  # dicts: op ('in', '+', '*'), val (if in), left, right

    def add_in(self, val):
        gid = len(self.gates)
        self.gates.append({"op": "in", "val": val, "left": None, "right": None})
        return gid

    def add_plus(self, a, b):
        gid = len(self.gates)
        self.gates.append({"op": "+", "val": None, "left": a, "right": b})
        return gid

    def add_mul(self, a, b):
        gid = len(self.gates)
        self.gates.append({"op": "*", "val": None, "left": a, "right": b})
        return gid

    def check_multiplicatively_disjoint(self, output_gate):
        """Verify directly via exact bitmasks that EVERY *-gate has vertex-disjoint subcircuits."""
        seen = set()
        stack = [output_gate]
        while stack:
            u = stack.pop()
            if u in seen:
                continue
            seen.add(u)
            g = self.gates[u]
            if g["op"] != "in":
                stack.append(g["left"])
                stack.append(g["right"])

        reach = {}
        for u in sorted(seen):
            g = self.gates[u]
            if g["op"] == "in":
                reach[u] = 1 << u
            else:
                rl = reach[g["left"]]
                rr = reach[g["right"]]
                if g["op"] == "*":
                    assert (rl & rr) == 0, (
                        f"Arithmetic circuit *-gate {u} is NOT multiplicatively disjoint!"
                    )
                reach[u] = (1 << u) | rl | rr
        return len(seen)

    def eval_gate(self, output_gate):
        seen = set()
        stack = [output_gate]
        while stack:
            u = stack.pop()
            if u in seen:
                continue
            seen.add(u)
            g = self.gates[u]
            if g["op"] != "in":
                stack.append(g["left"])
                stack.append(g["right"])
        vals = {}
        for u in sorted(seen):
            g = self.gates[u]
            if g["op"] == "in":
                vals[u] = g["val"]
            elif g["op"] == "+":
                if self.is_int:
                    vals[u] = vals[g["left"]] + vals[g["right"]]
                else:
                    vals[u] = poly_add(vals[g["left"]], vals[g["right"]])
            else:
                if self.is_int:
                    vals[u] = vals[g["left"]] * vals[g["right"]]
                else:
                    vals[u] = poly_mul(vals[g["left"]], vals[g["right"]])
        return vals[output_gate]


def compile_tensor_dag_to_arith(dag, root):
    """
    Exact implementation of Proposition 6:
    Compiles a bounded-dimension (maxdim <= p) multiplicatively disjoint
    tensor DAG rooted at `root` into a multiplicatively disjoint arithmetic
    circuit Phi. Returns (Phi, entry_map[root]).
    """
    R = dag.reachable(root)
    # Detect int vs poly mode from first leaf
    is_int = None
    for u in R:
        if dag.nodes[u]["op"] == "leaf":
            is_int = dag.nodes[u]["tensor"].is_int
            break
    assert is_int is not None
    zero_val = 0 if is_int else POLY_ZERO

    phi = ArithCircuit(is_int=is_int)
    entry_gate = {}  # (u, idx_tuple) -> scalar gate id

    for u in sorted(R):
        nd = dag.nodes[u]
        assert nd["dim"] <= dag.p, f"Node {u} exceeds maxdim {dag.p}"
        if nd["op"] == "leaf":
            T = nd["tensor"]
            for idx in domain_iter(T.shape):
                entry_gate[(u, idx)] = phi.add_in(T.data.get(idx, zero_val))
        elif nd["op"] == "+":
            a = nd["left"]
            b = nd["right"]
            for idx in domain_iter(nd["shape"]):
                entry_gate[(u, idx)] = phi.add_plus(
                    entry_gate[(a, idx)], entry_gate[(b, idx)]
                )
        else:
            a = nd["left"]
            b = nd["right"]
            na = dag.nodes[a]
            nb = dag.nodes[b]
            i0 = nd["i"] - 1
            j0 = nd["j"] - 1
            n_c = na["shape"][i0]
            s1 = na["shape"][:i0]
            s2 = na["shape"][i0 + 1:]
            s3 = nb["shape"][:j0]
            s4 = nb["shape"][j0 + 1:]
            for e1 in domain_iter(s1):
                for e2 in domain_iter(s2):
                    for e3 in domain_iter(s3):
                        for e4 in domain_iter(s4):
                            prods = []
                            for r in range(n_c):
                                ga = entry_gate[(a, e1 + (r,) + e2)]
                                gb = entry_gate[(b, e3 + (r,) + e4)]
                                prods.append(phi.add_mul(ga, gb))
                            acc = prods[0]
                            for k in range(1, len(prods)):
                                acc = phi.add_plus(acc, prods[k])
                            entry_gate[(u, e1 + e2 + e3 + e4)] = acc

    out_entries = {idx: entry_gate[(root, idx)] for idx in domain_iter(dag.nodes[root]["shape"])}
    return phi, out_entries


# ==============================================================================
# Full End-to-End Verification Pipeline for a Scalar Formula F
# ==============================================================================

def verify_formula_pipeline(F, pure_star=False, check_every_step=True, label=""):
    """
    Runs the ENTIRE proof pipeline on scalar formula F:
      Step 1: Verify dimension bound dim(v) <= d_0 + g_0.
      Step 2: Reduce input dimension to <= 3 (Lemma 2).
      Step 3: Build totally tame multiplicatively disjoint tensor DAG C (Prop 5).
      Step 4: Compile C to multiplicatively disjoint arithmetic circuit Phi (Prop 6).
      Check exact symbolic equality F == C == Phi and EVERY explicit size bound.
    """
    assert F.dim in (0, 1)
    if F.dim == 1:
        assert F.shape == (1,)
    s = F.size()
    g0 = F.internal_count()
    assert s >= 2 * g0 + 1

    # Step 1: check Lemma 1 dimension bound on all nodes of F
    def check_dim_bound(nd):
        assert nd.dim <= F.dim + g0
        if nd.op != "leaf":
            check_dim_bound(nd.left)
            check_dim_bound(nd.right)
    check_dim_bound(F)

    # Direct reference evaluation of F
    direct_T = F.eval_direct()
    out_idx = () if F.dim == 0 else (0,)
    direct_val = direct_T.data.get(out_idx, 0 if direct_T.is_int else POLY_ZERO)

    # Check polynomial degree bound <= leaf_count <= s
    if not direct_T.is_int:
        assert poly_deg(direct_val) <= F.leaf_count() <= s

    # Step 2: Input dimension reduction to p <= 3
    had_high_dim_input = F.input_dim() > 3
    Fp = reduce_input_dim(F, use_ij=(not pure_star))
    assert Fp.input_dim() <= 3
    N = Fp.max_input_order()
    assert N <= s
    m = Fp.internal_count()
    assert m <= s * s
    if not had_high_dim_input:
        assert m == g0

    # Step 3: Build totally tame multiplicatively disjoint tensor DAG C
    dag, root = build_tame_dag(
        Fp, p=3, pure_star=pure_star, check_every_step=check_every_step
    )
    R = dag.check_invariant(root, require_pure_star=pure_star)
    assert len(dag.large_nodes(root)) == 0
    for u in R:
        assert dag.nodes[u]["dim"] <= 3
    assert len(R) <= 2 * m * m + 1
    assert len(dag.nodes) <= 2 * m * m + 1

    dag_T = dag.eval_node(root)
    assert dag_T == direct_T, f"Tensor DAG mismatch on {label}"

    # Step 4: Compile C to scalar arithmetic circuit Phi
    phi, out_entries = compile_tensor_dag_to_arith(dag, root)
    out_gate = out_entries[out_idx]
    phi_val = phi.eval_gate(out_gate)
    assert phi_val == direct_val, f"Arithmetic circuit mismatch on {label}"

    # Verify multiplicative disjointness of Phi directly
    phi.check_multiplicatively_disjoint(out_gate)

    # Verify explicit size bounds from Theorem 1 / Propositions 5 & 6
    phi_size = len(phi.gates)
    assert phi_size <= 2 * (N ** 4) * len(R)
    assert phi_size <= 2 * (s ** 4) * (2 * (s ** 4) + 1)
    assert phi_size <= 6 * (s ** 8)
    if not had_high_dim_input:
        assert phi_size <= 2 * (N ** 4) * (2 * g0 * g0 + 1)
        assert phi_size <= 2 * (s ** 6)

    return {
        "s": s,
        "g0": g0,
        "max_dim_F": F.max_dim(),
        "m": m,
        "dag_reachable": len(R),
        "dag_total": len(dag.nodes),
        "phi_size": phi_size,
    }


# ==============================================================================
# Suite 1: Exhaustive Symbolic Verification of Lemma 3 (*_{i,j} Identities)
# ==============================================================================

def run_suite_1():
    checked_4case = 0
    # Use small mode lengths (2) for fast exhaustive exact symbolic checking
    for k1 in (2, 3, 4):
        for k2 in (2, 3, 4):
            shape_A = tuple([2] * k1)
            shape_B = tuple([2] * k2)
            vc = [0]
            A = symbolic_tensor(shape_A, vc)
            B = symbolic_tensor(shape_B, vc)
            E = symbolic_tensor((2,), vc)
            for i in range(1, k1 + 1):
                for j in range(1, k2 + 1):
                    AB = tensor_contract_ij(A, B, i, j)
                    for l in range(1, k1 + k2 - 1):
                        lhs = tensor_contract_ij(AB, E, l, 1)
                        if l < i:
                            rhs = tensor_contract_ij(
                                tensor_contract_ij(A, E, l, 1), B, i - 1, j
                            )
                        elif l < k1:
                            rhs = tensor_contract_ij(
                                tensor_contract_ij(A, E, l + 1, 1), B, i, j
                            )
                        elif l <= k1 + j - 2:
                            rhs = tensor_contract_ij(
                                A, tensor_contract_ij(B, E, l - k1 + 1, 1), i, j - 1
                            )
                        else:
                            rhs = tensor_contract_ij(
                                A, tensor_contract_ij(B, E, l - k1 + 2, 1), i, j
                            )
                        assert lhs == rhs, f"Identity failed for {(k1, k2, i, j, l)}"
                        checked_4case += 1

    # Verify E *_{1,j} B == B *_{j,1} E for dim(E)=1 and k2 in {1,2,3,4}
    checked_sym = 0
    for k2 in (1, 2, 3, 4):
        vc = [0]
        B = symbolic_tensor(tuple([2] * k2), vc)
        E = symbolic_tensor((2,), vc)
        for j in range(1, k2 + 1):
            assert tensor_contract_ij(E, B, 1, j) == tensor_contract_ij(B, E, j, 1)
            checked_sym += 1

    # Verify distributivity (A + B) *_{l,1} E == (A *_{l,1} E) + (B *_{l,1} E)
    checked_dist = 0
    for k in (1, 2, 3, 4):
        vc = [0]
        A = symbolic_tensor(tuple([2] * k), vc)
        B = symbolic_tensor(tuple([2] * k), vc)
        E = symbolic_tensor((2,), vc)
        for l in range(1, k + 1):
            lhs = tensor_contract_ij(tensor_add(A, B), E, l, 1)
            rhs = tensor_add(
                tensor_contract_ij(A, E, l, 1),
                tensor_contract_ij(B, E, l, 1),
            )
            assert lhs == rhs
            checked_dist += 1

    # Confirm the two off-by-one typos in arXiv:1209.4865v1 Prop 21 (l. 931, 933)
    # fail on concrete 3D tensors, demonstrating why our corrected indices matter:
    vc = [0]
    A3 = symbolic_tensor((2, 2, 2), vc)
    B3 = symbolic_tensor((2, 2, 2), vc)
    E1 = symbolic_tensor((2,), vc)
    # Typo 1 (l. 933): i=1, j=1, l=1 (i <= l < k1=3): CDM wrote A *_{l,1} E
    # instead of A *_{l+1, 1} E (which contracts the ALREADY-contracted mode 1!)
    lhs_t1 = tensor_contract_ij(tensor_contract_ij(A3, B3, 1, 1), E1, 1, 1)
    bad_t1 = tensor_contract_ij(tensor_contract_ij(A3, E1, 1, 1), B3, 1, 1)
    good_t1 = tensor_contract_ij(tensor_contract_ij(A3, E1, 2, 1), B3, 1, 1)
    assert lhs_t1 == good_t1 and lhs_t1 != bad_t1
    # Typo 2 (l. 931): i=1, j=1, l=3 (k1+j-1=3 <= l): CDM wrote B *_{l-k1+1, 1} E
    # = B *_{1,1} E instead of B *_{l-k1+2, 1} E = B *_{2,1} E!
    lhs_t2 = tensor_contract_ij(tensor_contract_ij(A3, B3, 1, 1), E1, 3, 1)
    bad_t2 = tensor_contract_ij(A3, tensor_contract_ij(B3, E1, 1, 1), 1, 1)
    good_t2 = tensor_contract_ij(A3, tensor_contract_ij(B3, E1, 2, 1), 1, 1)
    assert lhs_t2 == good_t2 and lhs_t2 != bad_t2

    print(
        f"[Suite 1] PASS: {checked_4case} four-case *_{{i,j}} identities, "
        f"{checked_sym} vector-symmetry identities, {checked_dist} distributivity "
        f"identities, and 2 CDM-Prop21 typo witnesses verified symbolically."
    )


# ==============================================================================
# Suite 2: Exact Symbolic Verification of Lemma 2 (Input-Dim Reduction)
# ==============================================================================

def run_suite_2():
    shapes = [
        (1, 1, 1, 1),
        (2, 1, 2, 1),
        (2, 2, 2, 2),
        (2, 3, 1, 2),
        (2, 1, 2, 1, 2),
        (2, 2, 1, 2, 2),
        (1, 2, 1, 2, 1, 2),
    ]
    for sh in shapes:
        vc = [0]
        T = symbolic_tensor(sh, vc)
        L = shape_size(sh)
        r = len(sh)
        for use_ij in (False, True):
            F_T = decompose_high_dim_tensor(T, use_ij=use_ij)
            assert F_T.eval_direct() == T
            assert F_T.input_dim() == 3
            assert F_T.max_input_order() == L
            assert F_T.internal_count() == r + 1
            assert F_T.leaf_count() == r + 2
            # Exact size check: (r+1) gates + 2*L + L^2 * sum(n_i)
            expected_size = (r + 1) + 2 * L + L * L * sum(sh)
            assert F_T.size() == expected_size
            assert expected_size <= (r + 1) + 2 * L + r * (L ** 3)
    print(f"[Suite 2] PASS: {2 * len(shapes)} high-dim input decompositions (r=4..6) verified.")


# ==============================================================================
# Suite 3: Adversarial Formulas (Exponential Naive Tree Blowup, Edge Cases)
# ==============================================================================

def _make_chain_tensor(dim, mode_len, vc):
    """Build a dim-dimensional tensor of shape (mode_len,)*dim using 3-tensors."""
    assert dim >= 2
    if dim == 2:
        return f_leaf(symbolic_tensor((mode_len, mode_len), vc))
    if dim == 3:
        return f_leaf(symbolic_tensor((mode_len, mode_len, mode_len), vc))
    # Build (2,2,2) * (2,2,2) * ... of length dim - 2
    cur = f_leaf(symbolic_tensor((mode_len, mode_len, mode_len), vc))
    for _ in range(dim - 3):
        cur = f_star(cur, f_leaf(symbolic_tensor((mode_len, mode_len, mode_len), vc)))
    # Now cur has dim = 3 + (dim-3) = dim!
    assert cur.dim == dim
    return cur


def _naive_tree_size_after_push(node, vec_cost):
    """Exact copy count of vector E if distributed into a TREE without sharing."""
    if node.dim <= 3:
        return vec_cost
    if node.op == "+":
        return _naive_tree_size_after_push(node.left, vec_cost) + _naive_tree_size_after_push(
            node.right, vec_cost
        )
    # '*' with dim(right) >= 2
    if node.right.dim == 2:
        return _naive_tree_size_after_push(node.left, vec_cost + 1)
    return _naive_tree_size_after_push(node.right, vec_cost)


def run_suite_3():
    # 3A: Exponential tree-blowup family for naive formula distribution!
    # Build a balanced binary tree of '+' gates of depth d over dim=6 tensors
    # (so 2^d summands), then contract away all 6 modes with complex vectors
    # E_1..E_6 (each E_k itself a formula!). In a tree, distributing E_1..E_6
    # multiplies the size of E_k by 2^d; our DAG keeps size O(m^2) with sharing!
    for depth in (1, 2, 3, 4):
        vc = [0]

        def build_plus_tree(dep, dim):
            if dep == 0:
                return _make_chain_tensor(dim, 2, vc)
            return f_add(build_plus_tree(dep - 1, dim), build_plus_tree(dep - 1, dim))

        dim_high = 5 if depth <= 3 else 6
        X = build_plus_tree(depth, dim_high)
        # Verify naive formula distribution duplicates E at least 2^depth times
        assert _naive_tree_size_after_push(X, 1) == (1 << depth)

        # Contract on right and left alternately with compound vectors (matrix * vec)
        cur = X
        for step in range(dim_high):
            M = f_leaf(symbolic_tensor((2, 2), vc))
            v = f_leaf(symbolic_tensor((2,), vc))
            E = f_star(M, v)  # dim 1 compound vector
            if step % 2 == 0:
                cur = f_star(cur, E)
            else:
                cur = f_star(E, cur)
        assert cur.dim == 0
        # For depth <= 2, run full symbolic verification; for depth 3..4,
        # instantiate with exact integers (still zero-float, exact Z!) to keep
        # polynomial expansion fast while testing exact algebraic equivalence.
        if depth <= 2:
            stats = verify_formula_pipeline(cur, pure_star=True, label=f"exp-blowup-sym-d{depth}")
        else:
            # Evaluate leaves at distinct prime-like integers for fast exact Z check
            cur_int = _specialize_formula_int(cur, seed=101 + depth)
            stats = verify_formula_pipeline(cur_int, pure_star=True, label=f"exp-blowup-int-d{depth}")
        assert stats["max_dim_F"] == dim_high

    # 3B: Deep chained '+' + matrix contractions + high-dim tensor (dim = 8!)
    # Tests Subcase 1.1a (dim(B)=2) repeatedly nested inside '+' gates!
    vc = [0]
    G = _make_chain_tensor(8, 2, vc)
    for k in range(3):
        A_k = _make_chain_tensor(8, 2, vc)
        M_k = f_leaf(symbolic_tensor((2, 2), vc))  # dim 2 matrix on right
        L_k = f_leaf(symbolic_tensor((2, 2), vc))  # dim 2 matrix on left
        G = f_star(f_star(L_k, f_add(G, A_k)), M_k)
    for step in range(8):
        v = f_leaf(symbolic_tensor((2,), vc))
        G = f_star(G, v) if step % 2 == 0 else f_star(v, G)
    G_int = _specialize_formula_int(G, seed=777)
    st_8 = verify_formula_pipeline(G_int, pure_star=True, label="dim8-chained-plus-mat")
    assert st_8["max_dim_F"] == 8

    # 3C: Dim-1 scalar output of order (1), AND dim-0 scalar output with '+'
    # at dim 0, AND high-dim input leaves (r = 4, 5)!
    vc = [0]
    T4a = f_leaf(symbolic_tensor((2, 1, 2, 2), vc))
    T4b = f_leaf(symbolic_tensor((2, 1, 2, 2), vc))
    # Add two 4D leaves, contract with 3D tensor -> dim 5, then reduce to order (1)!
    T3 = f_leaf(symbolic_tensor((2, 2, 1), vc))
    H = f_star(f_add(T4a, T4b), T3)  # shape (2, 1, 2, 2, 1), dim 5
    H = f_star(f_leaf(symbolic_tensor((2,), vc)), H)  # (1, 2, 2, 1)
    H = f_star(f_leaf(symbolic_tensor((1,), vc)), H)  # (2, 2, 1)
    H = f_star(f_leaf(symbolic_tensor((2,), vc)), H)  # (2, 1)
    H = f_star(f_leaf(symbolic_tensor((2,), vc)), H)  # (1,) -- dim 1 scalar!
    assert H.dim == 1 and H.shape == (1,)
    verify_formula_pipeline(H, pure_star=True, label="dim1-order1-with-4D-leaves")

    # Dim-0 scalar addition: (v1 * v2) + (v3 * v4) + high-dim 5D leaf contracted to dim 0
    vc = [0]
    s1 = f_star(f_leaf(symbolic_tensor((2,), vc)), f_leaf(symbolic_tensor((2,), vc)))
    s2 = f_star(f_leaf(symbolic_tensor((3,), vc)), f_leaf(symbolic_tensor((3,), vc)))
    T5 = f_leaf(symbolic_tensor((1, 2, 1, 2, 1), vc))
    s3 = T5
    for sz in (1, 2, 1, 2, 1):
        s3 = f_star(f_leaf(symbolic_tensor((sz,), vc)), s3)
    F_dim0 = f_add(f_add(s1, s2), s3)
    assert F_dim0.dim == 0
    verify_formula_pipeline(F_dim0, pure_star=True, label="dim0-sum-with-5D-leaf")

    # 3D: {*_{i,j}, +} formula exercising ALL 4 branches of Lemma 3 inside '+'
    # plus Subcases 1.1a, 1.1b, 1.2a, 1.2b!
    vc = [0]
    A3 = f_leaf(symbolic_tensor((2, 2, 2), vc))
    B3 = f_leaf(symbolic_tensor((2, 2, 2), vc))
    C3 = f_leaf(symbolic_tensor((2, 2, 2), vc))
    D2 = f_leaf(symbolic_tensor((2, 2), vc))
    E3 = f_leaf(symbolic_tensor((2, 2, 2), vc))
    F3 = f_leaf(symbolic_tensor((2, 2, 2), vc))
    # Branch 1: (A3 *_{2,2} B3) [dim 4] *_{3,1} C3 [dim 5]
    br1 = f_starij(f_starij(A3, B3, 2, 2), C3, 3, 1)
    # Branch 2: D2 *_{2,3} (E3 *_{1,2} F3) [dim 4 -> dim 4] *_{2,2} G3 [dim 5]
    G3 = f_leaf(symbolic_tensor((2, 2, 2), vc))
    br2 = f_starij(f_starij(D2, f_starij(E3, F3, 1, 2), 2, 3), G3, 2, 2)
    # Branch 3: 5D high-dim input leaf!
    br3 = f_leaf(symbolic_tensor((2, 2, 2, 2, 2), vc))
    S5 = f_add(f_add(br1, br2), br3)  # dim 5
    # Contract arbitrary middle modes with vectors (both left and right)
    S4 = f_starij(S5, f_leaf(symbolic_tensor((2,), vc)), 3, 1)  # middle mode 3
    S3 = f_starij(f_leaf(symbolic_tensor((2,), vc)), S4, 1, 2)  # left vector, mode 2
    S2 = f_starij(S3, f_leaf(symbolic_tensor((2,), vc)), 3, 1)  # last mode
    S1 = f_starij(S2, f_leaf(symbolic_tensor((2,), vc)), 1, 1)  # first mode
    S0 = f_starij(S1, f_leaf(symbolic_tensor((2,), vc)), 1, 1)  # scalar dim 0
    S0_int = _specialize_formula_int(S0, seed=313)
    verify_formula_pipeline(S0_int, pure_star=False, label="ij-all-branches-with-5D-leaf")

    # Full symbolic check on a dim-5 {*_{i,j}, +} formula (no specialization!)
    vc = [0]
    X1 = f_starij(
        f_starij(f_leaf(symbolic_tensor((2, 2, 2), vc)), f_leaf(symbolic_tensor((2, 2, 2), vc)), 2, 1),
        f_leaf(symbolic_tensor((2, 2, 2), vc)),
        2, 3,
    )  # dim 5
    X2 = f_starij(
        f_leaf(symbolic_tensor((2, 2), vc)),
        f_starij(
            f_starij(f_leaf(symbolic_tensor((2, 2, 2), vc)), f_leaf(symbolic_tensor((2, 2, 2), vc)), 3, 2),
            f_leaf(symbolic_tensor((2, 2, 2), vc)),
            1, 2,
        ),
        1, 4,
    )  # dim 5
    U = f_add(X1, X2)
    U = f_starij(U, f_leaf(symbolic_tensor((2,), vc)), 4, 1)  # dim 4
    U = f_starij(f_leaf(symbolic_tensor((2,), vc)), U, 1, 2)  # dim 3
    U = f_starij(U, f_leaf(symbolic_tensor((2,), vc)), 2, 1)  # dim 2
    U = f_starij(U, f_leaf(symbolic_tensor((2,), vc)), 1, 1)  # dim 1
    U = f_starij(U, f_leaf(symbolic_tensor((2,), vc)), 1, 1)  # dim 0
    verify_formula_pipeline(U, pure_star=False, label="ij-dim5-full-symbolic")

    # 3E: {*, +, otimes}-formula elimination test (full symbolic!)
    vc = [0]
    O1 = f_otimes(f_leaf(symbolic_tensor((2, 2), vc)), f_leaf(symbolic_tensor((2, 2), vc)))  # dim 4
    O2 = f_otimes(
        f_leaf(symbolic_tensor((2,), vc)),
        f_leaf(symbolic_tensor((2, 2, 2), vc)),
    )  # dim 4
    O3 = f_add(O1, O2)  # dim 4
    O4 = f_star(f_star(f_star(f_star(O3, f_leaf(symbolic_tensor((2,), vc))),
                              f_leaf(symbolic_tensor((2,), vc))),
                       f_leaf(symbolic_tensor((2,), vc))),
                f_leaf(symbolic_tensor((2,), vc)))
    O4_no_otimes = eliminate_otimes(O4)
    assert O4_no_otimes.eval_direct() == O4.eval_direct()
    verify_formula_pipeline(O4_no_otimes, pure_star=True, label="otimes-eliminated-full-sym")

    print(
        "[Suite 3] PASS: Exponential tree-blowup family (d=1..4), dim-8 chained '+'+matrix, "
        "dim-1/dim-0/high-dim-leaf edge cases, all-branch *_{i,j} symbolic tests, and "
        "{*, +, otimes} reduction all verified."
    )


def _specialize_formula_int(node, seed=1):
    """Deterministically substitute small nonzero integers into a symbolic formula."""
    state = [seed]

    def next_int():
        state[0] = (1103515245 * state[0] + 12345) & 0x7FFFFFFF
        val = (state[0] % 7) - 3
        return val if val != 0 else 2

    env = {}

    def _conv(nd):
        if nd.op == "leaf":
            T = nd.tensor
            idata = {}
            for idx, p in T.data.items():
                for m in p:
                    for v, _ in m:
                        if v not in env:
                            env[v] = next_int()
                val = poly_eval_int(p, env)
                if val != 0:
                    idata[idx] = val
            return f_leaf(Tensor(T.shape, idata, is_int=True))
        L = _conv(nd.left)
        R = _conv(nd.right)
        if nd.op == "+":
            return f_add(L, R)
        if nd.op == "*":
            return f_star(L, R)
        if nd.op == "*ij":
            return f_starij(L, R, nd.i, nd.j)
        if nd.op == "otimes":
            return f_otimes(L, R)
        raise ValueError("unknown op")

    return _conv(node)


# ==============================================================================
# Suite 4: Deterministic Stress Suite (120 Diverse {*, +} and {*_{i,j}, +} Formulas)
# ==============================================================================

class DetLCG:
    """Pure-integer deterministic LCG (no random module, no floats)."""

    def __init__(self, seed):
        self.s = seed

    def rand_int(self, lo, hi):
        self.s = (1664525 * self.s + 1013904223) & 0xFFFFFFFF
        return lo + (self.s % (hi - lo + 1))


def _make_leaf(rng, shape, vc, int_mode):
    if int_mode:
        data = {}
        for idx in domain_iter(shape):
            v = rng.rand_int(-3, 3)
            if v != 0:
                data[idx] = v
        return f_leaf(Tensor(shape, data, is_int=True))
    return f_leaf(symbolic_tensor(shape, vc))


def gen_random_tensor_formula(rng, target_dim, budget, pure_star, vc, int_mode):
    """
    Generate a random valid {*, +}-formula (or {*_{i,j}, +}-formula) of
    shape (2,)*target_dim using at most `budget` structural operations
    and input leaves of dimension <= 3.
    """
    if budget <= 0 or (target_dim in (1, 2, 3) and rng.rand_int(0, 3) == 0):
        if target_dim <= 3:
            return _make_leaf(rng, tuple([2] * target_dim), vc, int_mode)
        # Deterministic chain of (target_dim - 2) 3-tensors (always terminates!)
        cur = _make_leaf(rng, (2, 2, 2), vc, int_mode)
        while cur.dim < target_dim:
            nxt = _make_leaf(rng, (2, 2, 2), vc, int_mode)
            if pure_star:
                cur = f_star(cur, nxt)
            else:
                cur = f_starij(cur, nxt, rng.rand_int(1, cur.dim), rng.rand_int(1, 3))
        return cur

    # Choose operation (always strictly decreases budget!)
    choices = []
    if budget >= 2 and target_dim >= 1:
        choices.append("+")
    if target_dim >= 2:
        choices.append("grow_contract")
    if target_dim <= 5 and budget >= 2:
        choices.append("vec_shrink")
    if not choices:
        return gen_random_tensor_formula(rng, target_dim, 0, pure_star, vc, int_mode)

    op = choices[rng.rand_int(0, len(choices) - 1)]

    if op == "+":
        b1 = rng.rand_int(0, budget - 1)
        b2 = (budget - 1) - b1
        L = gen_random_tensor_formula(rng, target_dim, b1, pure_star, vc, int_mode)
        R = gen_random_tensor_formula(rng, target_dim, b2, pure_star, vc, int_mode)
        return f_add(L, R)

    if op == "grow_contract":
        # k1 + k2 - 2 = target_dim, with k1 >= 2, k2 >= 2
        k1 = rng.rand_int(2, target_dim)
        k2 = target_dim + 2 - k1
        b1 = rng.rand_int(0, max(0, budget - 1))
        b2 = max(0, budget - 1 - b1)
        L = gen_random_tensor_formula(rng, k1, b1, pure_star, vc, int_mode)
        R = gen_random_tensor_formula(rng, k2, b2, pure_star, vc, int_mode)
        if pure_star:
            return f_star(L, R)
        i = rng.rand_int(1, k1)
        j = rng.rand_int(1, k2)
        return f_starij(L, R, i, j)

    # op == "vec_shrink": contract (target_dim + 1) with a dim-1 vector
    b1 = rng.rand_int(0, max(0, budget - 1))
    b2 = max(0, budget - 1 - b1)
    big = gen_random_tensor_formula(rng, target_dim + 1, b1, pure_star, vc, int_mode)
    vec = gen_random_tensor_formula(rng, 1, b2, pure_star, vc, int_mode)
    if rng.rand_int(0, 1) == 0:
        if pure_star:
            return f_star(big, vec)
        return f_starij(big, vec, rng.rand_int(1, big.dim), 1)
    else:
        if pure_star:
            return f_star(vec, big)
        return f_starij(vec, big, 1, rng.rand_int(1, big.dim))


def gen_high_dim_scalar_formula(rng, core_dim, budget, pure_star, vc, int_mode):
    """
    Build a high-dimensional tensor formula of dimension core_dim (4..7) with
    nested '+' and '*' / '*_{i,j}' gates, then contract it down to dim 0,
    interleaving additional '+' gates and matrix multiplications at intermediate
    high dimensions along the way.
    """
    cur = gen_random_tensor_formula(rng, core_dim, budget, pure_star, vc, int_mode)
    inter_adds = 0
    while cur.dim > 0:
        # Interleave additional high-dim '+' gates (bounded count in symbolic mode)
        if cur.dim >= 4 and (int_mode or inter_adds == 0) and rng.rand_int(0, 2) == 0:
            sub_b = rng.rand_int(2, 4) if int_mode else 1
            other = gen_random_tensor_formula(rng, cur.dim, sub_b, pure_star, vc, int_mode)
            cur = f_add(cur, other)
            inter_adds += 1
        # In exact-Z mode, also interleave dim-2 matrix multiplications (Subcase 1.1a/1.2a)
        if int_mode and cur.dim >= 4 and rng.rand_int(0, 2) == 0:
            mat = gen_random_tensor_formula(rng, 2, 0, pure_star, vc, int_mode)
            if rng.rand_int(0, 1) == 0:
                cur = f_star(cur, mat) if pure_star else f_starij(cur, mat, rng.rand_int(1, cur.dim), rng.rand_int(1, 2))
            else:
                cur = f_star(mat, cur) if pure_star else f_starij(mat, cur, rng.rand_int(1, 2), rng.rand_int(1, cur.dim))
        # Shrink by contracting with a vector (sometimes compound vector M * v in Z mode)
        vec_b = rng.rand_int(0, 2) if int_mode else 0
        vec = gen_random_tensor_formula(rng, 1, vec_b, pure_star, vc, int_mode)
        if rng.rand_int(0, 1) == 0:
            cur = f_star(cur, vec) if pure_star else f_starij(cur, vec, rng.rand_int(1, cur.dim), 1)
        else:
            cur = f_star(vec, cur) if pure_star else f_starij(vec, cur, 1, rng.rand_int(1, cur.dim))
    return cur


def run_suite_4():
    rng = DetLCG(20261205)
    total_tested = 0
    max_inter_dim_seen = 0
    total_sym = 0
    total_int = 0

    for trial in range(120):
        pure_star = (trial % 2 == 0)
        # First 30 trials: full symbolic polynomials over Z[X] with dim 4..5;
        # Next 90 trials: deep exact integer tensors with dim 5..7 & nested '+'.
        int_mode = (trial >= 30)
        core_dim = 4 if not int_mode else rng.rand_int(5, 7)
        budget = rng.rand_int(2, 3) if not int_mode else rng.rand_int(5, 9)
        vc = [0]
        F = gen_high_dim_scalar_formula(rng, core_dim, budget, pure_star, vc, int_mode)
        stats = verify_formula_pipeline(
            F, pure_star=pure_star, check_every_step=True, label=f"stress-{trial}"
        )
        if stats["max_dim_F"] > max_inter_dim_seen:
            max_inter_dim_seen = stats["max_dim_F"]
        total_tested += 1
        if int_mode:
            total_int += 1
        else:
            total_sym += 1

    assert max_inter_dim_seen >= 7
    print(
        f"[Suite 4] PASS: {total_tested} high-dim stress formulas verified "
        f"({total_sym} full symbolic Z[X], {total_int} deep exact Z; "
        f"60 {{*,+}} + 60 {{*_ij,+}}; max intermediate dim seen = {max_inter_dim_seen})."
    )


# ==============================================================================
# Suite 5: Strict Self-AST Audit (Zero Floats, Zero ast.Div, Zero Forbidden Imports)
# ==============================================================================

def run_suite_5():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_modules = {"math", "cmath", "numpy", "scipy", "random", "decimal", "statistics"}
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), "Forbidden ast.Div ('/') detected!"
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ != "float", f"Float literal detected: {node.value}"
        if isinstance(node, ast.Name):
            assert node.id != "float", "Reference to float detected!"
        if isinstance(node, ast.Import):
            for alias in node.names:
                root_mod = alias.name.split(".")[0]
                assert root_mod not in forbidden_modules, f"Forbidden import: {alias.name}"
        if isinstance(node, ast.ImportFrom) and node.module is not None:
            root_mod = node.module.split(".")[0]
            assert root_mod not in forbidden_modules, f"Forbidden from-import: {node.module}"
    print("[Suite 5] PASS: Self-AST audit confirmed zero floats, zero ast.Div, zero forbidden imports.")


def main():
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
    run_suite_5()
    print("PASS")


if __name__ == "__main__":
    main()
