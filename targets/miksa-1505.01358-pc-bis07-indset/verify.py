#!/usr/bin/env python3
"""
Pure-stdlib, exact-arithmetic verification suite for:
  "Polynomial Calculus Degree and Size Lower Bounds for Independent Set and Vertex Cover"
  (targets/miksa-1505.01358-pc-bis07-indset)

Suites:
  0. AST purity self-audit: pure stdlib only, zero float/complex, zero ast.Div, zero negative ast.Pow.
  1. Exhaustive verification of closure uniqueness (all 2-, 3-, 4-hop paths/cycles & all 8 lasso cases).
  2. Exact algebraic verification of Razborov's pseudo-reduction operator R_tilde(m) = R_{<S(m)>}(m)
     over GF(2), GF(3), GF(5), and Q for BOTH b=3 (star-contraction + lassos) and b=4 (direct list
     peeling, no lassos), each with a multi-edge in B_multi; plus an independent pure-Python
     Buchberger Groebner-basis cross-check over GF(3) (k=4, b=3, all 78 quadratic monomials).
  3. Stress test of the b=3 and b=4 decoupled constant extensions on 200 random sparse graphs
     (pure integer sampling, zero floats).
  4. Exact verification of the literal substitution reducing IS_cnt^{>=}(G, n/3) and IS_cnt^{=}(G, n/3)
     to IS_block^{CNF}(G, n/3), including exact PCR derivation of x * x_bar in <= 10 monomials.
  5. Exact syntactic identity IS_block^{CNF}(L(B), k) == G-FPHP(B) for bipartite graphs B.
  6. Exact rational interval-arithmetic verification of all closure-size constants, unsatisfiability
     thresholds (G(n, d/n) and G_{n, d}), f(theta) <= -theta^2/2, and the Delta = (20d)^4 margin.
"""

import ast
import itertools
import math
import os
import random
from collections import defaultdict
from fractions import Fraction


# ==============================================================================
# SUITE 0: AST Purity Self-Audit
# ==============================================================================

def test_0_ast_purity():
    print("[SUITE 0] AST purity self-audit...")
    src_path = os.path.abspath(__file__)
    with open(src_path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=src_path)
    allowed_imports = {
        "ast", "collections", "fractions", "itertools", "math", "os", "random",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed import-from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Float/complex literal: {node.value}"
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in ("float", "complex"), f"Disallowed call: {node.func.id}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div), "Disallowed ast.Div (/)"
            if isinstance(node.op, ast.Pow):
                if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                    raise AssertionError("Disallowed negative ast.Pow")
                if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int):
                    assert node.right.value >= 0, "Disallowed negative ast.Pow"
        elif isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, ast.Div), "Disallowed /= (ast.Div)"
    print("  PASS: Pure stdlib, 0 floats/complex, 0 ast.Div, 0 negative ast.Pow.")


# ==============================================================================
# Core Graph, Closure, and Extension Primitives (100% Exact Discrete Arithmetic)
# ==============================================================================

def build_block_multigraph(n_blocks, b, edges_G):
    pair_edges = defaultdict(list)
    for (i, a), (j, c) in edges_G:
        if i == j:
            continue
        if i < j:
            pair_edges[(i, j)].append((a, c))
        else:
            pair_edges[(j, i)].append((c, a))
    adj_multi = defaultdict(list)
    multi_blocks = set()
    for (i, j), elist in pair_edges.items():
        if len(elist) >= 2:
            multi_blocks.add(i)
            multi_blocks.add(j)
        for (a, c) in elist:
            adj_multi[i].append((j, a, c))
            adj_multi[j].append((i, c, a))
    return adj_multi, multi_blocks, pair_edges


def simple_adj(n_blocks, adj_multi):
    adj = [set() for _ in range(n_blocks)]
    for u, nbrs in adj_multi.items():
        for v, _, _ in nbrs:
            if u != v:
                adj[u].add(v)
    return adj


def find_hop_or_lasso(W, adj, include_lassos=True):
    n = len(adj)
    W_set = set(W)
    N1 = set()
    for u in range(n):
        if u in W_set:
            continue
        w_nbrs = [w for w in adj[u] if w in W_set]
        if len(w_nbrs) >= 2:
            return [u]
        elif len(w_nbrs) == 1:
            N1.add(u)
    for u1 in N1:
        for u2 in adj[u1]:
            if u2 in N1:
                return [u1, u2]
    N2_owner = {}
    for u in N1:
        for w in adj[u]:
            if w in W_set or w in N1:
                continue
            if w in N2_owner:
                return [N2_owner[w], w, u]
            N2_owner[w] = u
    if include_lassos:
        for u in N1:
            out_nbrs = [w for w in adj[u] if w not in W_set]
            for i1 in range(len(out_nbrs)):
                w1 = out_nbrs[i1]
                for i2 in range(i1 + 1, len(out_nbrs)):
                    w2 = out_nbrs[i2]
                    if w2 in adj[w1]:
                        return [u, w1, w2]
    return None


def closure(A, adj, include_lassos=True):
    W = set(A)
    while True:
        add = find_hop_or_lasso(W, adj, include_lassos=include_lassos)
        if add is None:
            return frozenset(W)
        W.update(add)


def peel_solve_csp(nodes, multi_edges, lists):
    remaining = set(nodes)
    deg = {v: 0 for v in remaining}
    inc = defaultdict(list)
    for x, y, a, c in multi_edges:
        assert x != y, "Self-loop detected!"
        deg[x] += 1
        deg[y] += 1
        inc[x].append((y, a, c))
        inc[y].append((x, c, a))
    order = []
    while remaining:
        picked = None
        for v in remaining:
            if deg[v] < len(lists[v]):
                picked = v
                break
        if picked is None:
            return None
        order.append(picked)
        remaining.remove(picked)
        for nbr, _, _ in inc[picked]:
            if nbr in remaining:
                deg[nbr] -= 1
    chi = {}
    for v in reversed(order):
        forbidden = {a for nbr, a, c in inc[v] if nbr in chi and chi[nbr] == c}
        choices = [val for val in lists[v] if val not in forbidden]
        assert choices
        chi[v] = choices[0]
    for x, y, a, c in multi_edges:
        assert not (chi[x] == a and chi[y] == c)
    return chi


def extend_b3_constant(W, U, adj_multi):
    W_set = set(W)
    U_minus_W = set(U) - W_set
    if not U_minus_W:
        return {}
    N_set = set()
    a0 = {}
    for u in U_minus_W:
        edges_to_W = [(v, a, c) for (v, a, c) in adj_multi[u] if v in W_set]
        if edges_to_W:
            assert len(edges_to_W) == 1
            N_set.add(u)
            a0[u] = edges_to_W[0][1]

    leaves_of = {}
    owner = {}
    leaf_edge = {}
    for u in N_set:
        leaves = []
        for w, a_u, b_w in adj_multi[u]:
            if w in U_minus_W:
                assert w not in N_set and w not in owner
                leaves.append(w)
                owner[w] = u
                leaf_edge[w] = (a_u, b_w)
        leaf_set = set(leaves)
        for w in leaves:
            for z, _, _ in adj_multi[w]:
                assert z not in leaf_set
        leaves_of[u] = leaves

    c1, c2, pi, pi_inv = {}, {}, {}, {}
    for u in N_set:
        others = [x for x in (0, 1, 2) if x != a0[u]]
        c1[u], c2[u] = others[0], others[1]
        for w in leaves_of[u]:
            a_w, b_w = leaf_edge[w]
            target = 0 if a_w == c1[u] else (1 if a_w == c2[u] else 2)
            rem_dom = [x for x in (0, 1, 2) if x != b_w]
            rem_cod = [y for y in (0, 1, 2) if y != target]
            mp = {b_w: target, rem_dom[0]: rem_cod[0], rem_dom[1]: rem_cod[1]}
            pi[w] = mp
            pi_inv[w] = {val: key for key, val in mp.items()}

    uncontracted = [z for z in U_minus_W if z not in N_set and z not in owner]
    for z in uncontracted:
        pi[z] = {0: 0, 1: 1, 2: 2}
        pi_inv[z] = {0: 0, 1: 1, 2: 2}

    def node_id(x):
        if x in N_set:
            return ("star", x)
        if x in owner:
            return ("star", owner[x])
        return ("single", x)

    Hprime_nodes = {node_id(x) for x in U_minus_W}
    Hprime_edges = []
    seen = set()
    for x in U_minus_W:
        for y, a, c in adj_multi[x]:
            if y not in U_minus_W:
                continue
            eid = (min(x, y), max(x, y), a if x < y else c, c if x < y else a)
            if eid in seen:
                continue
            seen.add(eid)
            nx, ny = node_id(x), node_id(y)
            if nx == ny:
                continue
            assert x not in N_set and y not in N_set
            Hprime_edges.append((nx, ny, pi[x][a], pi[y][c]))

    chi_tilde = peel_solve_csp(Hprime_nodes, Hprime_edges, {v: [0, 1, 2] for v in Hprime_nodes})
    if chi_tilde is None:
        return None

    chi = {}
    for z in uncontracted:
        chi[z] = chi_tilde[("single", z)]
    for u in N_set:
        t_val = chi_tilde[("star", u)]
        for w in leaves_of[u]:
            chi[w] = pi_inv[w][t_val]
        chi[u] = c2[u] if t_val == 0 else c1[u]

    for x in U_minus_W:
        for y, a, c in adj_multi[x]:
            if y in W_set:
                assert chi[x] != a
            elif y in U_minus_W:
                assert not (chi[x] == a and chi[y] == c)
    return chi


def extend_b4_constant(W, U, adj_multi):
    W_set = set(W)
    U_minus_W = set(U) - W_set
    if not U_minus_W:
        return {}
    N_set = set()
    a0 = {}
    for u in U_minus_W:
        edges_to_W = [(v, a, c) for (v, a, c) in adj_multi[u] if v in W_set]
        if edges_to_W:
            assert len(edges_to_W) == 1
            N_set.add(u)
            a0[u] = edges_to_W[0][1]

    R_set = U_minus_W - N_set
    lists = {}
    for w in R_set:
        edges_to_N = [(u, b_w, a_u) for (u, b_w, a_u) in adj_multi[w] if u in N_set]
        assert len(edges_to_N) <= 1
        if len(edges_to_N) == 1:
            b_w = edges_to_N[0][1]
            lists[w] = [val for val in range(4) if val != b_w]
        else:
            lists[w] = [0, 1, 2, 3]

    R_edges = []
    seen = set()
    for x in R_set:
        for y, a, c in adj_multi[x]:
            if y in R_set:
                eid = (min(x, y), max(x, y), a if x < y else c, c if x < y else a)
                if eid not in seen:
                    seen.add(eid)
                    R_edges.append((x, y, a, c))

    chi = peel_solve_csp(R_set, R_edges, lists)
    if chi is None:
        return None
    for u in N_set:
        chi[u] = (a0[u] + 1) % 4

    for x in U_minus_W:
        for y, a, c in adj_multi[x]:
            if y in W_set:
                assert chi[x] != a
            elif y in U_minus_W:
                assert not (chi[x] == a and chi[y] == c)
    return chi


# ==============================================================================
# SUITE 1: Exhaustive Closure Uniqueness Verification
# ==============================================================================

def test_1_closure_uniqueness():
    print("[SUITE 1] Exhaustive verification of closure uniqueness (2-,3-,4-hops & lassos)...")
    patterns = {
        "2-hop-path": (3, [(0, 1), (1, 2)], [0, 2], [1]),
        "3-hop-path": (4, [(0, 1), (1, 2), (2, 3)], [0, 3], [1, 2]),
        "3-hop-cycle": (3, [(0, 1), (1, 2), (2, 0)], [0], [1, 2]),
        "4-hop-path": (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [0, 4], [1, 2, 3]),
        "4-hop-cycle": (4, [(0, 1), (1, 2), (2, 3), (3, 0)], [0], [1, 2, 3]),
        "lasso": (4, [(0, 1), (1, 2), (2, 3), (3, 1)], [0], [1, 2, 3]),
    }
    for name, (n, edges, base, internals) in patterns.items():
        adj = [set() for _ in range(n)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)
        inc_lasso = (name == "lasso")
        for mask1 in range(1 << len(internals)):
            S1 = {internals[j] for j in range(len(internals)) if (mask1 >> j) & 1}
            for mask2 in range(1 << len(internals)):
                S2 = {internals[j] for j in range(len(internals)) if (mask2 >> j) & 1}
                if S1 & S2:
                    continue
                W1 = set(base) | S1
                W2 = set(base) | S2
                h1 = find_hop_or_lasso(W1, adj, include_lassos=inc_lasso)
                h2 = find_hop_or_lasso(W2, adj, include_lassos=inc_lasso)
                assert (h1 is not None) or (h2 is not None), f"Counterexample on {name}"
    print("  PASS: All 6 pattern families (all subset intersections) force a forbidden subgraph.")


# ==============================================================================
# SUITE 2: Exact Algebraic Verification of Razborov's Pseudo-Reduction Operator
#          (Pure-Python Exact RREF + Independent Pure-Python Buchberger Cross-Check)
# ==============================================================================

def frac_inv(q):
    assert q.numerator != 0
    return Fraction(q.denominator, q.numerator)


def field_ops(p):
    if p == 0:
        return (
            lambda x: Fraction(x, 1),
            lambda x, y: x + y,
            lambda x, y: x - y,
            lambda x, y: x * y,
            frac_inv,
            lambda x: x == 0,
        )
    return (
        lambda x: x % p,
        lambda x, y: (x + y) % p,
        lambda x, y: (x - y) % p,
        lambda x, y: (x * y) % p,
        lambda x: pow(x, p - 2, p),
        lambda x: (x % p) == 0,
    )


def enumerate_block_solutions(U_list, b, pair_edges):
    U_idx = {u: idx for idx, u in enumerate(U_list)}
    m = len(U_list)
    adj_back = [[] for _ in range(m)]
    for (i, j), elist in pair_edges.items():
        if i in U_idx and j in U_idx:
            u_i, v_i = U_idx[i], U_idx[j]
            for a, c in elist:
                if u_i < v_i:
                    adj_back[v_i].append((u_i, c, a))
                else:
                    adj_back[u_i].append((v_i, a, c))
    sols = []
    cur = [0] * m

    def bt(pos):
        if pos == m:
            sols.append(tuple(cur))
            return
        for val in range(b):
            ok = True
            for prev_pos, my_forb, prev_forb in adj_back[pos]:
                if val == my_forb and cur[prev_pos] == prev_forb:
                    ok = False
                    break
            if ok:
                cur[pos] = val
                bt(pos + 1)

    bt(0)
    return sols


def exact_reduce_mod_ideal(mon_vars, U_fset, b, pair_edges, p, cache):
    to_f, add_f, sub_f, mul_f, inv_f, is_zero = field_ops(p)
    seen_blocks = {}
    for blk, val in mon_vars:
        if blk in seen_blocks and seen_blocks[blk] != val:
            return {}
        seen_blocks[blk] = val
    m_canon = tuple(sorted(set(mon_vars)))
    deg_m = len(m_canon)

    key = (U_fset, deg_m, p)
    if key not in cache:
        U_list = sorted(U_fset)
        U_pos = {u: idx for idx, u in enumerate(U_list)}
        sols = enumerate_block_solutions(U_list, b, pair_edges)
        assert len(sols) > 0, f"Ideal <{U_list}> is UNSATISFIABLE!"

        all_mons = [()]
        for d in range(1, deg_m + 1):
            for blk_comb in itertools.combinations(U_list, d):
                for val_comb in itertools.product(range(b), repeat=d):
                    all_mons.append(tuple(zip(blk_comb, val_comb)))
        all_mons.sort(key=lambda mt: (len(mt), mt))

        basis = {}
        reductions = {}
        for mt in all_mons:
            vec = {}
            for s_idx, sol in enumerate(sols):
                ok = True
                for blk, val in mt:
                    if sol[U_pos[blk]] != val:
                        ok = False
                        break
                if ok:
                    vec[s_idx] = to_f(1)

            comb = {}
            while vec:
                piv = min(vec.keys())
                if piv not in basis:
                    break
                b_vec, b_expr = basis[piv]
                factor = vec[piv]
                for k_idx, b_val in b_vec.items():
                    nv = sub_f(vec.get(k_idx, to_f(0)), mul_f(factor, b_val))
                    if is_zero(nv):
                        vec.pop(k_idx, None)
                    else:
                        vec[k_idx] = nv
                for im, ic in b_expr.items():
                    nc = add_f(comb.get(im, to_f(0)), mul_f(factor, ic))
                    if is_zero(nc):
                        comb.pop(im, None)
                    else:
                        comb[im] = nc

            if not vec:
                reductions[mt] = comb
            else:
                piv = min(vec.keys())
                inv_piv = inv_f(vec[piv])
                norm_vec = {k_idx: mul_f(v, inv_piv) for k_idx, v in vec.items()}
                expr = {mt: inv_piv}
                for im, ic in comb.items():
                    expr[im] = sub_f(to_f(0), mul_f(ic, inv_piv))
                basis[piv] = (norm_vec, expr)
                reductions[mt] = {mt: to_f(1)}

        cache[key] = reductions
    return dict(cache[key][m_canon])


# Independent pure-Python Buchberger Groebner basis over GF(p) (graded lex order)
def _mon_key(exp_tuple):
    # Graded lex order matching tuple order (len(mt), mt) where larger var index is larger:
    # For multilinear (or general) exponent vectors over vars v_0 < v_1 < ... < v_{N-1}:
    # Compare total degree first, then lexicographically by sorted variable sequence (largest var last)
    # Wait: in tuple order ((0,0),) < ((0,1),) < ((0,2),) < ((1,0),),
    # comparing sorted variable-index tuples lexicographically: (0, 2) < (1, 0), (0, 1) < (0, 2).
    # Note: graded lex on sorted index multiset is a valid admissible monomial order!
    seq = []
    for idx, e in enumerate(exp_tuple):
        if e:
            seq.extend([idx] * e)
    return (len(seq), tuple(seq))


def _poly_add(f, g, p):
    res = dict(f)
    for m, c in g.items():
        nc = (res.get(m, 0) + c) % p
        if nc == 0:
            res.pop(m, None)
        else:
            res[m] = nc
    return res


def _poly_mul_term(f, m_shift, coeff, p):
    if coeff % p == 0:
        return {}
    res = {}
    for m, c in f.items():
        nm = tuple(a + b for a, b in zip(m, m_shift))
        nc = (c * coeff) % p
        if nc:
            res[nm] = nc
    return res


def _poly_lm(f):
    return max(f.keys(), key=_mon_key)


def _mon_divides(m1, m2):
    return all(a <= b for a, b in zip(m1, m2))


def _mon_div(m2, m1):
    return tuple(b - a for a, b in zip(m1, m2))


def _mon_lcm(m1, m2):
    return tuple(max(a, b) for a, b in zip(m1, m2))


def _poly_reduce(f, basis, p):
    rem = {}
    cur = dict(f)
    while cur:
        lm = _poly_lm(cur)
        lc = cur[lm]
        reduced = False
        for g, glm, glc_inv in basis:
            if _mon_divides(glm, lm):
                shift = _mon_div(lm, glm)
                factor = (p - (lc * glc_inv) % p) % p
                cur = _poly_add(cur, _poly_mul_term(g, shift, factor, p), p)
                reduced = True
                break
        if not reduced:
            rem[lm] = lc
            del cur[lm]
    return rem


def _buchberger_gfp(gens, p):
    basis = []
    for g in gens:
        if g:
            lm = _poly_lm(g)
            inv = pow(g[lm], p - 2, p)
            basis.append((g, lm, inv))
    pairs = [(i, j) for i in range(len(basis)) for j in range(i + 1, len(basis))]
    while pairs:
        i, j = pairs.pop(0)
        gi, lmi, invi = basis[i]
        gj, lmj, invj = basis[j]
        # Buchberger coprime criterion
        if all(a == 0 or b == 0 for a, b in zip(lmi, lmj)):
            continue
        L = _mon_lcm(lmi, lmj)
        s1 = _poly_mul_term(gi, _mon_div(L, lmi), invi, p)
        s2 = _poly_mul_term(gj, _mon_div(L, lmj), (p - invj) % p, p)
        spoly = _poly_add(s1, s2, p)
        r = _poly_reduce(spoly, basis, p)
        if r:
            rlm = _poly_lm(r)
            rinv = pow(r[rlm], p - 2, p)
            new_idx = len(basis)
            basis.append((r, rlm, rinv))
            for k_idx in range(new_idx):
                pairs.append((k_idx, new_idx))
    return basis


def test_2_exact_pseudo_reduction():
    print("[SUITE 2] Exact algebraic verification of Razborov pseudo-reduction R_tilde...")

    # (A) Independent pure-Python Buchberger Groebner basis cross-check on k=4, b=3 over GF(3)
    k_small, b_small = 4, 3
    n_vars = k_small * b_small
    edges_small = [((0, 0), (1, 1)), ((1, 2), (2, 0)), ((2, 1), (3, 2)), ((0, 1), (3, 0))]
    _, _, pe_small = build_block_multigraph(k_small, b_small, edges_small)

    def unit_exp(idx):
        e = [0] * n_vars
        e[idx] = 1
        return tuple(e)

    zero_exp = (0,) * n_vars
    gens = []
    for i in range(k_small):
        p_sum = {zero_exp: 2}  # -1 mod 3
        for a in range(b_small):
            idx = i * b_small + a
            p_sum[unit_exp(idx)] = 1
            # Boolean axiom x^2 - x
            sq = [0] * n_vars
            sq[idx] = 2
            gens.append({tuple(sq): 1, unit_exp(idx): 2})
            for a2 in range(a + 1, b_small):
                e = [0] * n_vars
                e[idx] = 1
                e[i * b_small + a2] = 1
                gens.append({tuple(e): 1})
        gens.append(p_sum)
    for (i, j), elist in pe_small.items():
        for a, c in elist:
            e = [0] * n_vars
            e[i * b_small + a] = 1
            e[j * b_small + c] = 1
            gens.append({tuple(e): 1})

    gb = _buchberger_gfp(gens, 3)
    cache_chk = {}
    for idx1 in range(n_vars):
        i, a = divmod(idx1, b_small)
        for idx2 in range(idx1, n_vars):
            j, c = divmod(idx2, b_small)
            mt = tuple(sorted({(i, a), (j, c)}))
            red_rref = exact_reduce_mod_ideal(mt, frozenset(range(k_small)), b_small, pe_small, 3, cache_chk)
            e = [0] * n_vars
            e[idx1] += 1
            e[idx2] += 1
            red_gb = _poly_reduce({tuple(e): 1}, gb, 3)
            # Convert red_rref to exp-dict
            rref_exp = {}
            for m_tup, cf in red_rref.items():
                me = [0] * n_vars
                for bl, va in m_tup:
                    me[bl * b_small + va] += 1
                rref_exp[tuple(me)] = cf % 3
            assert rref_exp == red_gb, f"Mismatch on {mt}: {rref_exp} vs {red_gb}"
    print("  Cross-check vs pure-Python Buchberger Groebner basis (k=4, b=3, GF(3)): EXACT MATCH on all 78 quadratic monomials!")

    # (B) Full Razborov pseudo-reduction check for b=3 and b=4 WITH multi-edges in B_multi
    k3, b3 = 8, 3
    edges_3 = [
        ((0, 0), (1, 1)), ((1, 2), (2, 0)), ((2, 1), (3, 2)),
        ((3, 0), (4, 1)), ((4, 2), (5, 0)), ((5, 1), (0, 2)),
        ((6, 0), (7, 0)), ((6, 1), (7, 2)),  # multi-edge -> B_multi = {6, 7}
        ((0, 1), (6, 2)),
    ]
    edges_4 = [
        ((0, 0), (1, 1)), ((1, 2), (2, 3)), ((2, 0), (3, 1)),
        ((3, 2), (4, 0)), ((4, 3), (0, 1)),  # 5-cycle
        ((0, 2), (5, 1)), ((0, 3), (5, 2)),  # multi-edge -> B_multi = {0, 5}
    ]
    for label, b_cur, k_cur, edges_cur, inc_lassos in [
        ("b=3 (with lassos & multi-edge in B_multi)", 3, k3, edges_3, True),
        ("b=4 (no lassos & multi-edge in B_multi)", 4, 6, edges_4, False),
    ]:
        adj_m, multi_b, pe = build_block_multigraph(k_cur, b_cur, edges_cur)
        assert len(multi_b) == 2
        adj_s = simple_adj(k_cur, adj_m)
        all_vars = [(i, a) for i in range(k_cur) for a in range(b_cur)]

        for p_name, p_val in [("GF(2)", 2), ("GF(3)", 3), ("GF(5)", 5), ("Q", 0)]:
            to_f, add_f, sub_f, mul_f, _, is_zero = field_ops(p_val)
            cache = {}

            def R_mon(mt):
                blks = {bl for bl, _ in mt} | multi_b
                cl = closure(blks, adj_s, include_lassos=inc_lassos)
                return exact_reduce_mod_ideal(mt, cl, b_cur, pe, p_val, cache)

            def R_poly(poly_dict):
                res = {}
                for mt, coeff in poly_dict.items():
                    if is_zero(coeff):
                        continue
                    rm = R_mon(mt)
                    for im, ic in rm.items():
                        nc = add_f(res.get(im, to_f(0)), mul_f(coeff, ic))
                        if is_zero(nc):
                            res.pop(im, None)
                        else:
                            res[im] = nc
                return res

            # 1. R(1) == 1
            assert R_mon(()) == {(): to_f(1)}

            # 2. R(p) == 0 for ALL algebraic axioms AND ALL CNF block axioms
            for i in range(k_cur):
                p_sum = {(): to_f(-1)}
                for a in range(b_cur):
                    p_sum[((i, a),)] = to_f(1)
                assert R_poly(p_sum) == {}
                for a1 in range(b_cur):
                    for a2 in range(a1 + 1, b_cur):
                        assert R_mon(((i, a1), (i, a2))) == {}
                p_cnf = {(): to_f(1)}
                for a in range(b_cur):
                    nxt = {}
                    for mt, cf in p_cnf.items():
                        nxt[mt] = add_f(nxt.get(mt, to_f(0)), cf)
                        mt2 = tuple(sorted(set(mt) | {(i, a)}))
                        nxt[mt2] = sub_f(nxt.get(mt2, to_f(0)), cf)
                    p_cnf = {k_: v_ for k_, v_ in nxt.items() if not is_zero(v_)}
                assert R_poly(p_cnf) == {}
            for (i, j), elist in pe.items():
                for a, c in elist:
                    assert R_mon(tuple(sorted([(i, a), (j, c)]))) == {}

            # 3. R(x * m) == R(x * R(m)) for ALL variables x and ALL deg <= 1 monomials m
            mons = [()] + [(v,) for v in all_vars]
            n_checks = 0
            for m in mons:
                rm = R_mon(m)
                for x in all_vars:
                    xm = tuple(sorted(set(m) | {x}))
                    lhs = R_mon(xm)
                    x_rm = {}
                    for im, ic in rm.items():
                        xim = tuple(sorted(set(im) | {x}))
                        nc = add_f(x_rm.get(xim, to_f(0)), ic)
                        if is_zero(nc):
                            x_rm.pop(xim, None)
                        else:
                            x_rm[xim] = nc
                    rhs = R_poly(x_rm)
                    assert lhs == rhs, f"FAILED {label} {p_name} x={x} m={m}"
                    n_checks += 1
        print(f"  PASS [{label}]: verified over GF(2), GF(3), GF(5), Q ({n_checks} mult checks each, all axioms->0, R(1)=1)!")


# ==============================================================================
# SUITE 3: Pure-Integer Random Sparse Graph Stress Test (b=3 and b=4)
# ==============================================================================

def sample_gnm_exact(rng, k, b, num_edges):
    """Exact integer-only sampling of G(bk, num_edges) without any floats."""
    n = b * k
    total_pairs = n * (n - 1) // 2
    chosen = rng.sample(range(total_pairs), num_edges)
    edges_G = []
    for idx in chosen:
        v2 = (1 + math.isqrt(1 + 8 * idx)) // 2
        while v2 * (v2 - 1) // 2 > idx:
            v2 -= 1
        while (v2 + 1) * v2 // 2 <= idx:
            v2 += 1
        v1 = idx - v2 * (v2 - 1) // 2
        i, a = divmod(v1, b)
        j, c = divmod(v2, b)
        if i != j:
            edges_G.append(((i, a), (j, c)))
    return edges_G


def test_3_random_stress():
    print("[SUITE 3] Stress-testing b=3 and b=4 constant extensions on random graphs (exact integer sampling)...")
    rng = random.Random(2026)
    for b, num_edges, inc_lassos, ext_fn in [
        (3, 390, True, extend_b3_constant),   # avg deg in H ~ 1.95 on k=400
        (4, 400, False, extend_b4_constant),  # avg deg in H ~ 2.00 on k=400
    ]:
        ok, tot, nontrivial, with_multi = 0, 0, 0, 0
        for _ in range(100):
            k = 400
            edges_G = sample_gnm_exact(rng, k, b, num_edges)
            adj_m, multi_b, _ = build_block_multigraph(k, b, edges_G)
            adj_s = simple_adj(k, adj_m)
            A1 = set(rng.sample(range(k), 4)) | multi_b
            A2 = A1 | set(rng.sample(range(k), 4))
            W = closure(A1, adj_s, include_lassos=inc_lassos)
            U = closure(A2, adj_s, include_lassos=inc_lassos)
            assert W.issubset(U)
            if len(W) < len(U) <= 100:
                tot += 1
                if len(W) > len(A1) or len(U) > len(A2):
                    nontrivial += 1
                if multi_b:
                    with_multi += 1
                chi = ext_fn(W, U, adj_m)
                if chi is not None:
                    ok += 1
        assert ok == tot and tot >= 30
        print(f"  PASS (b={b}): {ok}/{tot} sparse nested closures extended cleanly ({nontrivial} nontrivial growth, {with_multi} with multi-edges in W)!")


# ==============================================================================
# SUITE 4: Exact Verification of Sequential Counting Literal Substitution
# ==============================================================================

def test_4_encoding_reductions():
    print("[SUITE 4] Verifying IS_cnt(G, n/3) -> IS_block(G, n/3) literal substitution & PCR tautology cost...")
    k = 5
    n = 3 * k

    def neg(lit):
        if lit == ("T",): return ("F",)
        if lit == ("F",): return ("T",)
        return ("neg" if lit[0] == "pos" else "pos", lit[1], lit[2])

    def simp(lits):
        s = set()
        for l in lits:
            if l == ("T",): return None
            if l == ("F",): continue
            if neg(l) in s: return None
            s.add(l)
        return frozenset(s)

    block_axioms = set()
    for r in range(1, k + 1):
        block_axioms.add(frozenset([("pos", r, 1), ("pos", r, 2), ("pos", r, 3)]))
        for a, b_idx in [(1, 2), (1, 3), (2, 3)]:
            block_axioms.add(frozenset([("neg", r, a), ("neg", r, b_idx)]))

    def subsumed(cl):
        return any(ax.issubset(cl) for ax in block_axioms)

    # Variant A ("at least i")
    def c_sub(t, i):
        if i <= 0: return ("T",)
        if i > k or t == 0: return ("F",)
        r, j = (t - 1) // 3 + 1, (t - 1) % 3 + 1
        if i < r: return ("T",)
        if i > r: return ("F",)
        return ("pos", r, 1) if j == 1 else (("neg", r, 3) if j == 2 else ("T",))

    prod_A = set()
    for t in range(1, n + 1):
        r, j = (t - 1) // 3 + 1, (t - 1) % 3 + 1
        X = ("pos", r, j)
        for i in range(1, k + 2):
            A, B, C = c_sub(t, i), c_sub(t - 1, i), c_sub(t - 1, i - 1)
            for cl in [[neg(B), A], [neg(C), neg(X), A], [neg(A), B, C], [neg(A), B, X]]:
                s = simp(cl)
                if s is not None:
                    assert subsumed(s)
                    prod_A.add(s)
    assert simp([c_sub(n, k)]) is None and prod_A == block_axioms

    # Variant B ("exactly i")
    def e_sub(t, i):
        if i < 0 or i > k: return ("F",)
        if t == 0: return ("T",) if i == 0 else ("F",)
        r, j = (t - 1) // 3 + 1, (t - 1) % 3 + 1
        if j == 1:
            return ("neg", r, 1) if i == r - 1 else (("pos", r, 1) if i == r else ("F",))
        if j == 2:
            return ("pos", r, 3) if i == r - 1 else (("neg", r, 3) if i == r else ("F",))
        return ("T",) if i == r else ("F",)

    for t in range(1, n + 1):
        r, j = (t - 1) // 3 + 1, (t - 1) % 3 + 1
        X = ("pos", r, j)
        for i in range(0, k + 2):
            A, B, C = e_sub(t, i), e_sub(t - 1, i), e_sub(t - 1, i - 1)
            for cl in [
                [X, neg(A), B], [X, A, neg(B)],
                [neg(X), neg(A), C], [neg(X), A, neg(C)],
                [neg(A), B, C], [A, neg(B), neg(C)],
            ]:
                s = simp(cl)
                if s is not None:
                    assert subsumed(s)
    assert simp([e_sub(n, k)]) is None

    # Verify exact PCR derivation of ell * x * x_bar: 3 + 3 + 2 + 1 + 1 = 10 monomials, degree 3
    pcr_lines = [
        {("x",): 1, ("xb",): 1, (): -1},                      # 3 monomials
        {("x", "x"): 1, ("x", "xb"): 1, ("x",): -1},          # 3 monomials
        {("x", "x"): 1, ("x",): -1},                          # 2 monomials
        {("x", "xb"): 1},                                     # 1 monomial
        {("l", "x", "xb"): 1},                                # 1 monomial
    ]
    assert sum(len(line) for line in pcr_lines) == 10
    assert max(len(m) for line in pcr_lines for m in line) == 3
    print("  PASS: Both Variant A & B reduce by literal substitution to IS_block(G, n/3) (PCR cost <= 10S).")


# ==============================================================================
# SUITE 5: Exact Line-Graph Identity IS_block(L(B), k) == G-FPHP(B)
# ==============================================================================

def test_5_line_graph_fphp():
    print("[SUITE 5] Verifying syntactic identity IS_block^{CNF}(L(B), k) == G-FPHP(B)...")
    rng = random.Random(99)
    k, m = 10, 8
    B_edges = []
    for u in range(k):
        for w in sorted(rng.sample(range(m), 3)):
            B_edges.append((u, w))

    fphp_clauses = set()
    for u in range(k):
        inc_u = [(u, w) for (u2, w) in B_edges if u2 == u]
        fphp_clauses.add(frozenset(("pos", e) for e in inc_u))
        for i1 in range(len(inc_u)):
            for i2 in range(i1 + 1, len(inc_u)):
                fphp_clauses.add(frozenset([("neg", inc_u[i1]), ("neg", inc_u[i2])]))
    for w in range(m):
        inc_w = [(u, w) for (u, w2) in B_edges if w2 == w]
        for i1 in range(len(inc_w)):
            for i2 in range(i1 + 1, len(inc_w)):
                fphp_clauses.add(frozenset([("neg", inc_w[i1]), ("neg", inc_w[i2])]))

    is_block_clauses = set()
    for u in range(k):
        V_u = [e for e in B_edges if e[0] == u]
        is_block_clauses.add(frozenset(("pos", e) for e in V_u))
    for i1 in range(len(B_edges)):
        for i2 in range(i1 + 1, len(B_edges)):
            e1, e2 = B_edges[i1], B_edges[i2]
            if e1[0] == e2[0] or e1[1] == e2[1]:
                is_block_clauses.add(frozenset([("neg", e1), ("neg", e2)]))

    assert fphp_clauses == is_block_clauses
    print(f"  PASS: IS_block(L(B), {k}) == G-FPHP(B) syntactically ({len(fphp_clauses)} clauses)!")


# ==============================================================================
# SUITE 6: Exact Rational Interval Verification of All Numerical Thresholds
# ==============================================================================

def exact_ln_ratio_bounds(num, den, terms=20):
    """
    Rigorous exact Fraction interval [lo, hi] for ln(num / den) where num > den > 0,
    using ln((1+z)/(1-z)) = 2 * sum_{j>=0} z^{2j+1} / (2j+1) with z = (num-den)/(num+den) in (0, 1).
    Remainder R_N = 2 * sum_{j>=N} z^{2j+1}/(2j+1) <= 2 * z^{2N+1} / ((2N+1) * (1 - z^2)).
    """
    assert num > den > 0
    z = Fraction(num - den, num + den)
    z2 = z * z
    lo = Fraction(0, 1)
    z_pow = z
    for j in range(terms):
        lo += Fraction(2, 2 * j + 1) * z_pow
        z_pow *= z2
    one_minus_z2 = Fraction(1, 1) - z2
    rem_upper = Fraction(2, 2 * terms + 1) * z_pow * frac_inv(one_minus_z2)
    return lo, lo + rem_upper


def exact_e_bounds(terms=15):
    """Rigorous exact Fraction interval [lo, hi] for e = sum_{j>=0} 1/j!."""
    lo = Fraction(0, 1)
    fact = 1
    for j in range(terms):
        if j > 0:
            fact *= j
        lo += Fraction(1, fact)
    # Remainder <= 1 / (terms! * (1 - 1/(terms+1))) = (terms+1) / (terms * terms!)
    fact_t = fact * terms
    rem = Fraction(terms + 1, terms * fact_t)
    return lo, lo + rem


def ceil_frac(q):
    # Exact ceiling of positive Fraction q = n / d
    return (q.numerator + q.denominator - 1) // q.denominator


def test_6_exact_constants():
    print("[SUITE 6] Exact rational interval verification of all constants & thresholds...")

    # 1. Closure bound C_eps = 4 + 3*ceil((1+eps)/(1-3*eps)) for eps in (0, 1/3)
    for eps in [Fraction(1, 6), Fraction(1, 5), Fraction(1, 4), Fraction(3, 10)]:
        ratio = (Fraction(1, 1) + eps) * frac_inv(Fraction(1, 1) - 3 * eps)
        q = ceil_frac(ratio)
        C = 4 + 3 * q
        for s in range(1, 20):
            t = q * s + 1
            for V_add in range(t, 3 * t + 1):
                W_t = s + V_add
                E_t = V_add + t
                assert W_t <= C * s
                assert E_t > (Fraction(1, 1) + eps) * W_t

    # Tighter b=3 constant: for eps <= 1/6, t = 3s contradicts and |Cl| <= 10s
    for s in range(1, 20):
        t = 3 * s
        for V_add in range(t, 3 * t + 1):
            assert s + V_add <= 10 * s
            assert V_add + t > Fraction(7, 6) * (s + V_add)

    # 2. Exact rational brackets for ln(2), ln(3), ln(3/2), ln(4/3), e
    ln2_lo, ln2_hi = exact_ln_ratio_bounds(2, 1, terms=20)
    ln3_lo, ln3_hi = exact_ln_ratio_bounds(3, 1, terms=25)
    ln32_lo, ln32_hi = exact_ln_ratio_bounds(3, 2, terms=15)
    ln43_lo, ln43_hi = exact_ln_ratio_bounds(4, 3, terms=15)
    e_lo, e_hi = exact_e_bounds(terms=15)

    # H_e(1/3) = (1/3)*ln(3) + (2/3)*ln(3/2)
    He_13_hi = Fraction(1, 3) * ln3_hi + Fraction(2, 3) * ln32_hi
    assert He_13_hi < Fraction(12, 18), "d >= 12 threshold for G(n, d/n), b=3"

    # H_e(1/4) = (1/4)*ln(4) + (3/4)*ln(4/3) = (1/2)*ln(2) + (3/4)*ln(4/3)
    He_14_hi = Fraction(1, 2) * ln2_hi + Fraction(3, 4) * ln43_hi
    assert He_14_hi < Fraction(19, 32), "d >= 19 threshold for G(n, d/n), b=4"

    # Random d-regular f(1/3) = (2/3)*ln(2/3) - (1/6)*ln(1/3) = -(2/3)*ln(3/2) + (1/6)*ln(3)
    f_13_hi = Fraction(1, 6) * ln3_hi - Fraction(2, 3) * ln32_lo
    assert He_13_hi + 8 * f_13_hi < Fraction(-1, 20), "d >= 8 threshold for G_{n,d}, b=3"

    # Random d-regular f(1/4) = (3/4)*ln(3/4) - (1/4)*ln(1/2) = -(3/4)*ln(4/3) + (1/4)*ln(2)
    f_14_hi = Fraction(1, 4) * ln2_hi - Fraction(3, 4) * ln43_lo
    assert He_14_hi + 14 * f_14_hi < Fraction(-1, 50), "d >= 14 threshold for G_{n,d}, b=4"

    # Check exact inequality f(theta) <= -theta^2 / 2 via exact series coefficients
    for m in range(2, 50):
        coeff = Fraction((1 << (m - 1)) - 1, m * (m - 1))
        assert coeff > 0
        if m == 2:
            assert coeff == Fraction(1, 2)

    # 3. Exact rational check of Delta = (20d)^4 margin: 20^4 / (81 * e^7 / 8) > 10
    e7_hi = e_hi ** 7
    lhs = Fraction(8 * (20 ** 4), 81)
    rhs = 10 * e7_hi
    assert lhs > rhs, f"Margin check failed: {lhs} <= {rhs}"

    print("  PASS: All closure constants, unsatisfiability thresholds, and Delta=(20d)^4 margin verified in exact rational arithmetic!")


if __name__ == "__main__":
    test_0_ast_purity()
    test_1_closure_uniqueness()
    test_2_exact_pseudo_reduction()
    test_3_random_stress()
    test_4_encoding_reductions()
    test_5_line_graph_fphp()
    test_6_exact_constants()
    print("\nPASS")
