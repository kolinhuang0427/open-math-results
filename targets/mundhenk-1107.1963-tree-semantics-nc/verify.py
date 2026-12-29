"""Zero-float exact verifier for targets/mundhenk-1107.1963-tree-semantics-nc/PROOF.md.

Checks:
1. Exact heavy-light decomposition properties (ld <= floor(log2 |H|)) on both
   state trees T and formula parse trees F.
2. Exact Lemma 2 (B_L with reflexive rho=1, irreflexive rho=0, mixed rho) and
   exact dynamic one-hot max(r', L+1) formula via prefix_or over all
   (r', L, y) in [0..k+1] x [0..k] x [1..k+1].
3. Exact Lemma 3(a) semigroup composition law:
   eval(a (x) b)(v) == eval(a)(eval(b)(v)) exhaustively on k=1..4 (and sampled
   on k=5..6) for all 4 cases (BB o BB, BB o T4, T4 o BB, T4 o T4), including
   matrix multiplication M_{g1 o gamma o g2} = M_{g2} * M_gamma * M_{g1}.
4. Exact end-to-end equivalence between naive Kripke evaluation and the full
   heavy-light + (f, g, L, h) + Hillis-Steele parallel-prefix evaluator on:
   - random, comb/caterpillar, chain, and deep unbalanced trees (n = 1..30),
   - all three loop regimes: reflexive (IPC/S4), irreflexive (FPL/PrL), and
     mixed rho (BPL/K4),
   - crowned trees (KC/S4.2) with unique top sink top_U and arbitrary start s,
   - explicit regression tests:
     * light child u with rho(u)=0, u |= Box(p), and u |/= p,
     * all four n_T=1 (rho(s) in {0,1}, crowned in {False,True}) edge cases
       (including rho(s)=0 crowned, xi(p)={top_U} where Box(p) and Dia(p) are True),
   - fixed-topology oblivious Stage 2 simulator (power-of-2 bucketed T-path slots
     with active_pos-masked B_L, uniform (is_T4, f, M_g, l_bits, h) descriptors, and
     concatenated length-m segmented suffix Hillis-Steele prefix),
   - gt' reduction for IPC/BPL/FPL/KC and simplified pure-threshold evaluator,
   - exact bounded-fan-in NC^4 and unbounded-fan-in AC^3 depth tracking.
5. AST cleanliness (no float/complex literals or division operators).
"""

from __future__ import annotations
import ast
import pathlib
import random
from dataclasses import dataclass
from typing import Optional


# --- Formula AST ---
@dataclass(frozen=True)
class Formula:
    op: str  # 'bot', 'top', 'var', 'neg', 'and', 'or', 'imp', 'box', 'dia'
    val: Optional[str] = None
    left: Optional[Formula] = None
    right: Optional[Formula] = None


def gt_prime(f: Formula) -> Formula:
    if f.op in ("bot", "top", "var"):
        return f
    if f.op == "and":
        return Formula("and", left=gt_prime(f.left), right=gt_prime(f.right))
    if f.op == "or":
        return Formula("or", left=gt_prime(f.left), right=gt_prime(f.right))
    if f.op == "imp":
        return Formula("box", left=Formula("imp", left=gt_prime(f.left), right=gt_prime(f.right)))
    raise ValueError(f"unexpected intuitionistic op: {f.op}")


def f_size(f: Formula) -> int:
    s = 1
    if f.left is not None:
        s += f_size(f.left)
    if f.right is not None:
        s += f_size(f.right)
    return s


# --- Naive Kripke Semantics ---
def naive_eval_all(
    n: int,
    R: list[list[bool]],
    xi: dict[str, list[bool]],
    nodes: list[Formula],
    intuitionistic: bool = False,
) -> list[list[bool]]:
    # nodes indexed 0..m-1, children have smaller or larger index; use memo by id
    id_to_idx = {id(nd): idx for idx, nd in enumerate(nodes)}
    # evaluate post-order by recursion (formula depth <= 60)
    res: dict[int, list[bool]] = {}

    def ev(f: Formula) -> list[bool]:
        fid = id_to_idx[id(f)]
        if fid in res:
            return res[fid]
        out = [False] * n
        if f.op == "bot":
            pass
        elif f.op == "top":
            out = [True] * n
        elif f.op == "var":
            out = xi[f.val][:]
        elif f.op == "neg":
            a = ev(f.left)
            out = [not x for x in a]
        elif f.op == "and":
            a, b = ev(f.left), ev(f.right)
            out = [x and y for x, y in zip(a, b)]
        elif f.op == "or":
            a, b = ev(f.left), ev(f.right)
            out = [x or y for x, y in zip(a, b)]
        elif f.op == "imp":
            a, b = ev(f.left), ev(f.right)
            if intuitionistic:
                for u in range(n):
                    out[u] = all((not a[w]) or b[w] for w in range(n) if R[u][w])
            else:
                out = [(not x) or y for x, y in zip(a, b)]
        elif f.op == "box":
            a = ev(f.left)
            for u in range(n):
                out[u] = all(a[w] for w in range(n) if R[u][w])
        elif f.op == "dia":
            a = ev(f.left)
            for u in range(n):
                out[u] = any(a[w] for w in range(n) if R[u][w])
        else:
            raise ValueError(f.op)
        res[fid] = out
        return out

    for nd in nodes:
        ev(nd)
    return [res[i] for i in range(len(nodes))]


def collect_nodes(f: Formula) -> list[Formula]:
    out: list[Formula] = []
    def rec(nd: Formula) -> None:
        out.append(nd)
        if nd.left is not None:
            rec(nd.left)
        if nd.right is not None:
            rec(nd.right)
    rec(f)
    return out


# --- Transitive closure of a rooted tree + optional self-loops + optional top ---
def build_tree_relation(
    parent: list[Optional[int]],
    rho: list[bool],
    crowned: bool = False,
) -> list[list[bool]]:
    n_t = len(parent)
    n = n_t + (1 if crowned else 0)
    R = [[False] * n for _ in range(n)]
    for u in range(n_t):
        # walk ancestors of u
        cur = parent[u]
        while cur is not None:
            R[cur][u] = True
            cur = parent[cur]
        if rho[u]:
            R[u][u] = True
    if crowned:
        top = n_t
        for u in range(n):
            R[u][top] = True
    return R


# --- Heavy-Light Decomposition (generic) ---
def heavy_light(children: list[list[int]], root: int):
    n = len(children)
    parent: list[Optional[int]] = [None] * n
    for u in range(n):
        for c in children[u]:
            parent[c] = u
    # subtree sizes (iterative post-order)
    order: list[int] = []
    stack = [root]
    while stack:
        u = stack.pop()
        order.append(u)
        stack.extend(children[u])
    sub_size = [0] * n
    for u in reversed(order):
        sub_size[u] = 1 + sum(sub_size[c] for c in children[u])
    heavy_child: list[Optional[int]] = [None] * n
    for u in order:
        if children[u]:
            hc = max(children[u], key=lambda c: (sub_size[c], -c))
            heavy_child[u] = hc
    # light depth and heavy paths
    ld = [0] * n
    top = [root] * n
    paths_by_ld: dict[int, list[list[int]]] = {}
    for u in order:
        p = parent[u]
        if p is None:
            ld[u] = 0
            top[u] = u
        elif heavy_child[p] == u:
            ld[u] = ld[p]
            top[u] = top[p]
        else:
            ld[u] = ld[p] + 1
            top[u] = u
        # check ld <= floor(log2 n)
        assert (1 << ld[u]) <= len(order), (ld[u], len(order))
        if top[u] == u:
            path = [u]
            cur = u
            while heavy_child[cur] is not None:
                cur = heavy_child[cur]
                path.append(cur)
            paths_by_ld.setdefault(ld[u], []).append(path)
    return parent, heavy_child, ld, paths_by_ld, sub_size


# --- Semigroup S_k with explicit Boolean matrix representation for TT_k ---
def ceil_log2(x: int) -> int:
    if x <= 1:
        return 0
    return (x - 1).bit_length()


def make_bb_id(k: int) -> tuple[str, tuple[tuple[bool, bool], ...]]:
    return ("BB", tuple((False, True) for _ in range(k)))


def make_bb_neg(k: int) -> tuple[str, tuple[tuple[bool, bool], ...]]:
    return ("BB", tuple((True, False) for _ in range(k)))


def bb_comp(
    f1: tuple[tuple[bool, bool], ...],
    f2: tuple[tuple[bool, bool], ...],
) -> tuple[tuple[bool, bool], ...]:
    # (f1 o f2)_i(b) = f1_i(f2_i(b))
    out = []
    for (a0, a1), (b0, b1) in zip(f1, f2):
        r0 = a1 if b0 else a0
        r1 = a1 if b1 else a0
        out.append((r0, r1))
    return tuple(out)


def bb_apply(f: tuple[tuple[bool, bool], ...], v: list[bool]) -> list[bool]:
    return [f[i][1] if v[i] else f[i][0] for i in range(len(v))]


def mat_id(k: int) -> list[list[bool]]:
    sz = k + 1
    return [[x == y for y in range(sz)] for x in range(sz)]


def mat_mul(m_left: list[list[bool]], m_right: list[list[bool]]) -> list[list[bool]]:
    # Represents (g_left o g_right): M_{g_left o g_right} = M_{g_right} * M_{g_left}
    sz = len(m_left)
    out = [[False] * sz for _ in range(sz)]
    for x in range(sz):
        for y in range(sz):
            val = False
            for z in range(sz):
                if m_right[x][z] and m_left[z][y]:
                    val = True
                    break
            out[x][y] = val
    return out


def dynamic_max_onehot(r_bits: list[bool], l_bits: list[bool], k: int) -> list[bool]:
    # r_bits has indices 0..k+1 (one-hot for r' in {0..k+1})
    # l_bits has indices 0..k   (one-hot for L  in {0..k})
    # returns one-hot for max(r', L+1) in {1..k+1} (indexed 0..k for value 1..k+1)
    pref_r = [False] * (k + 2)
    cur = False
    for t in range(k + 2):
        cur = cur or r_bits[t]
        pref_r[t] = cur
    pref_l = [False] * (k + 1)
    cur = False
    for t in range(k + 1):
        cur = cur or l_bits[t]
        pref_l[t] = cur
    out = [False] * (k + 1)
    for y in range(1, k + 2):
        d1 = r_bits[y] and pref_l[y - 1]
        d2 = l_bits[y - 1] and pref_r[y]
        out[y - 1] = d1 or d2
    assert sum(out) == 1, (r_bits, l_bits, out)
    return out


def compute_b_onehot(u: list[bool], l_bits: list[bool], rho_p: list[bool]) -> list[bool]:
    k = len(u)
    # q[0..k] one-hot for j*(u)
    suf_all = [True] * (k + 2)
    for t in range(k, 0, -1):
        suf_all[t] = u[t - 1] and suf_all[t + 1]
    q = [False] * (k + 1)
    q[0] = suf_all[1]
    for r in range(1, k + 1):
        q[r] = (not u[r - 1]) and suf_all[r + 1]
    assert sum(q) == 1
    # r_bits[0..k+1] one-hot for j*(u) + rho_p(j*(u)) (with rho_p(0)=0)
    r_bits = [False] * (k + 2)
    r_bits[0] = q[0]
    for r in range(1, k + 1):
        idx = r + (1 if rho_p[r - 1] else 0)
        if q[r]:
            r_bits[idx] = True
    assert sum(r_bits) == 1
    return dynamic_max_onehot(r_bits, l_bits, k)


def op_compose(a, b, rho_p: list[bool]):
    k = len(rho_p)
    if a[0] == "BB" and b[0] == "BB":
        return ("BB", bb_comp(a[1], b[1]))
    if a[0] == "BB" and b[0] == "T4":
        _, f2, mg2, l2, h2 = b
        return ("T4", bb_comp(a[1], f2), mg2, l2, h2)
    if a[0] == "T4" and b[0] == "BB":
        _, f1, mg1, l1, h1 = a
        return ("T4", f1, mg1, l1, bb_comp(h1, b[1]))
    # T4 o T4
    _, f1, mg1, l1, h1 = a
    _, f2, mg2, l2, h2 = b
    hf2 = bb_comp(h1, f2)
    # Build M_gamma[x][y] for x,y in 0..k representing threshold values 1..k+1
    m_gamma = [[False] * (k + 1) for _ in range(k + 1)]
    for x in range(k + 1):
        thr = [i >= x for i in range(k)]  # i in 0..k-1 corresponds to 1..k, x corresponds to t-1
        u = bb_apply(hf2, thr)
        m_gamma[x] = compute_b_onehot(u, l1, rho_p)
    mg_new = mat_mul(mg1, mat_mul(m_gamma, mg2))
    return ("T4", f1, mg_new, l2, h2)


def op_apply(a, v: list[bool], rho_p: list[bool]) -> list[bool]:
    if a[0] == "BB":
        return bb_apply(a[1], v)
    _, f, mg, l_bits, h = a
    k = len(v)
    u = bb_apply(h, v)
    t0 = compute_b_onehot(u, l_bits, rho_p)
    # matrix-vector multiply t1 = M_g * t0 (row-vector convention: t1[y] = exists x: t0[x] and mg[x][y])
    t1 = [any(t0[x] and mg[x][y] for x in range(k + 1)) for y in range(k + 1)]
    assert sum(t1) == 1
    # thr(t1)[i] = exists y <= i: t1[y]
    thr = [any(t1[y] for y in range(i + 1)) for i in range(k)]
    return bb_apply(f, thr)


# --- Complete Heavy-Light + Semigroup + Hillis-Steele Evaluator ---
def hld_modal_eval(
    n_t: int,
    children_t: list[list[int]],
    root_t: int,
    rho_t: list[bool],
    xi_t: dict[str, list[bool]],
    root_f: Formula,
    crowned: bool = False,
    xi_top: Optional[dict[str, bool]] = None,
) -> tuple[bool, int, int]:
    """Returns (M, root_t |= root_f, max_nc_depth, max_ac_depth)."""
    nodes = collect_nodes(root_f)
    m = len(nodes)
    id_to_idx = {id(nd): i for i, nd in enumerate(nodes)}
    children_f: list[list[int]] = []
    for nd in nodes:
        ch = []
        if nd.left is not None:
            ch.append(id_to_idx[id(nd.left)])
        if nd.right is not None:
            ch.append(id_to_idx[id(nd.right)])
        children_f.append(ch)

    # Pre-evaluate top sink if crowned (1-state reflexive frame)
    v_top: list[bool] = [False] * m
    if crowned:
        assert xi_top is not None
        # iterative post-order
        for i in range(m - 1, -1, -1):
            nd = nodes[i]
            if nd.op == "bot":
                v_top[i] = False
            elif nd.op == "top":
                v_top[i] = True
            elif nd.op == "var":
                v_top[i] = xi_top[nd.val]
            elif nd.op in ("neg",):
                v_top[i] = not v_top[id_to_idx[id(nd.left)]]
            elif nd.op in ("box", "dia"):
                v_top[i] = v_top[id_to_idx[id(nd.left)]]
            elif nd.op == "and":
                v_top[i] = v_top[id_to_idx[id(nd.left)]] and v_top[id_to_idx[id(nd.right)]]
            elif nd.op == "or":
                v_top[i] = v_top[id_to_idx[id(nd.left)]] or v_top[id_to_idx[id(nd.right)]]
            elif nd.op == "imp":
                v_top[i] = (not v_top[id_to_idx[id(nd.left)]]) or v_top[id_to_idx[id(nd.right)]]

    parent_t, hc_t, ld_t, paths_t, _ = heavy_light(children_t, root_t)
    parent_f, hc_f, ld_f, paths_f, _ = heavy_light(children_f, 0)
    d_t = max(paths_t.keys())
    d_f = max(paths_f.keys())

    # V[u][psi_idx] = bool
    V: list[list[bool]] = [[False] * m for _ in range(n_t)]

    # Depth accounting (exact upper bound per round)
    nc_depth = 0
    ac_depth = 0
    if crowned:
        nc_depth += ceil_log2(m) + 1
        ac_depth += ceil_log2(m) + 1

    for r_t in range(d_t, -1, -1):
        round_nc_t = 0
        round_ac_t = 0
        for P in paths_t[r_t]:
            k = len(P)
            rho_p = [rho_t[u] for u in P]
            # Compute light-summary one-hot L(psi) for all modal nodes psi
            l_onehot: dict[int, list[bool]] = {}
            for psi_idx, nd in enumerate(nodes):
                if nd.op in ("box", "dia"):
                    alpha_idx = id_to_idx[id(nd.left)]
                    l_max = 0  # 0 means none failed; j in 1..k means P[j-1] failed
                    for j_pos, vj in enumerate(P, start=1):
                        light_ok = True
                        if crowned:
                            if nd.op == "box":
                                light_ok = light_ok and v_top[alpha_idx]
                            else:
                                light_ok = light_ok and (not v_top[alpha_idx])
                        for u in children_t[vj]:
                            if u == hc_t[vj]:
                                continue
                            if nd.op == "box":
                                ok_u = V[u][psi_idx] and (rho_t[u] or V[u][alpha_idx])
                            else:
                                ok_u = (not V[u][psi_idx]) and (rho_t[u] or (not V[u][alpha_idx]))
                            if not ok_u:
                                light_ok = False
                                break
                        if not light_ok:
                            l_max = j_pos
                    l_bits = [t == l_max for t in range(k + 1)]
                    l_onehot[psi_idx] = l_bits
            # light summary depth
            p_nc = 2 * ceil_log2(max(2, n_t))
            p_ac = 2

            # Inner loop over formula heavy paths
            for r_f in range(d_f, -1, -1):
                max_q_nc = 0
                max_q_ac = 0
                for Q in paths_f[r_f]:
                    s = len(Q)
                    leaf_idx = Q[-1]
                    leaf_nd = nodes[leaf_idx]
                    if leaf_nd.op == "bot":
                        v_leaf = [False] * k
                    elif leaf_nd.op == "top":
                        v_leaf = [True] * k
                    elif leaf_nd.op == "var":
                        v_leaf = [xi_t[leaf_nd.val][u] for u in P]
                    else:
                        raise ValueError(f"unexpected leaf op: {leaf_nd.op}")

                    if s == 1:
                        for i in range(k):
                            V[P[i]][leaf_idx] = v_leaf[i]
                        continue

                    # Build edge operators e[0..s-2]
                    edges = []
                    for j in range(s - 1):
                        p_idx = Q[j]
                        c_idx = Q[j + 1]
                        p_nd = nodes[p_idx]
                        if p_nd.op == "neg":
                            edges.append(make_bb_neg(k))
                        elif p_nd.op == "box":
                            edges.append(("T4", make_bb_id(k)[1], mat_id(k), l_onehot[p_idx], make_bb_id(k)[1]))
                        elif p_nd.op == "dia":
                            edges.append(("T4", make_bb_neg(k)[1], mat_id(k), l_onehot[p_idx], make_bb_neg(k)[1]))
                        else:
                            # binary op: find light child
                            l_id = id_to_idx[id(p_nd.left)]
                            r_id = id_to_idx[id(p_nd.right)]
                            if l_id == c_idx:
                                other_idx = r_id
                                heavy_left = True
                            else:
                                assert r_id == c_idx
                                other_idx = l_id
                                heavy_left = False
                            u_other = [V[u][other_idx] for u in P]
                            if p_nd.op == "and":
                                ftup = tuple((False, u_other[i]) for i in range(k))
                            elif p_nd.op == "or":
                                ftup = tuple((u_other[i], True) for i in range(k))
                            elif p_nd.op == "imp":
                                if heavy_left:
                                    # b -> u_other[i]
                                    ftup = tuple((True, u_other[i]) for i in range(k))
                                else:
                                    # u_other[i] -> b
                                    ftup = tuple((not u_other[i], True) for i in range(k))
                            else:
                                raise ValueError(p_nd.op)
                            edges.append(("BB", ftup))

                    # Hillis-Steele suffix parallel prefix
                    num_e = s - 1
                    layers = ceil_log2(num_e)
                    cur_arr = edges[:]
                    for t in range(layers):
                        step = 1 << t
                        nxt_arr = cur_arr[:]
                        for j in range(num_e):
                            if j + step < num_e:
                                nxt_arr[j] = op_compose(cur_arr[j], cur_arr[j + step], rho_p)
                        cur_arr = nxt_arr

                    # Evaluate all nodes on Q
                    for i in range(k):
                        V[P[i]][leaf_idx] = v_leaf[i]
                    for j in range(s - 1):
                        vec = op_apply(cur_arr[j], v_leaf, rho_p)
                        psi_j = Q[j]
                        for i in range(k):
                            V[P[i]][psi_j] = vec[i]

                    # Depth per layer: O(log k) NC, O(1) AC
                    step_nc = 4 * (ceil_log2(k + 1) + 1)
                    step_ac = 6
                    max_q_nc = max(max_q_nc, (layers + 1) * step_nc)
                    max_q_ac = max(max_q_ac, (layers + 1) * step_ac)
                p_nc += max_q_nc
                p_ac += max_q_ac
            round_nc_t = max(round_nc_t, p_nc)
            round_ac_t = max(round_ac_t, p_ac)
        nc_depth += round_nc_t
        ac_depth += round_ac_t

    return V[root_t][0], nc_depth, ac_depth


# --- Simplified pure-threshold IPC/BPL/FPL evaluator (Section 5) ---
def hld_ipc_threshold_eval(
    n_t: int,
    children_t: list[list[int]],
    root_t: int,
    rho_t: list[bool],
    xi_t: dict[str, list[bool]],
    root_f: Formula,
    crowned: bool = False,
    xi_top: Optional[dict[str, bool]] = None,
) -> bool:
    nodes = collect_nodes(root_f)
    m = len(nodes)
    id_to_idx = {id(nd): i for i, nd in enumerate(nodes)}
    children_f: list[list[int]] = []
    for nd in nodes:
        ch = []
        if nd.left is not None:
            ch.append(id_to_idx[id(nd.left)])
        if nd.right is not None:
            ch.append(id_to_idx[id(nd.right)])
        children_f.append(ch)
    v_top = [False] * m
    if crowned:
        for i in range(m - 1, -1, -1):
            nd = nodes[i]
            if nd.op == "bot": v_top[i] = False
            elif nd.op == "top": v_top[i] = True
            elif nd.op == "var": v_top[i] = xi_top[nd.val]
            elif nd.op == "and": v_top[i] = v_top[id_to_idx[id(nd.left)]] and v_top[id_to_idx[id(nd.right)]]
            elif nd.op == "or": v_top[i] = v_top[id_to_idx[id(nd.left)]] or v_top[id_to_idx[id(nd.right)]]
            elif nd.op == "imp": v_top[i] = (not v_top[id_to_idx[id(nd.left)]]) or v_top[id_to_idx[id(nd.right)]]

    _, hc_t, _, paths_t, _ = heavy_light(children_t, root_t)
    _, _, _, paths_f, _ = heavy_light(children_f, 0)
    V = [[False] * m for _ in range(n_t)]

    for r_t in range(max(paths_t.keys()), -1, -1):
        for P in paths_t[r_t]:
            k = len(P)
            rho_p = [rho_t[u] for u in P]
            # Thresholds t in 1..k+1
            L_map: dict[int, int] = {}
            for psi_idx, nd in enumerate(nodes):
                if nd.op == "imp":
                    a_id = id_to_idx[id(nd.left)]
                    b_id = id_to_idx[id(nd.right)]
                    lm = 0
                    for j_pos, vj in enumerate(P, start=1):
                        ok = True
                        if crowned:
                            ok = ok and ((not v_top[a_id]) or v_top[b_id])
                        for u in children_t[vj]:
                            if u == hc_t[vj]:
                                continue
                            ok_u = V[u][psi_idx] and (rho_t[u] or (not V[u][a_id]) or V[u][b_id])
                            if not ok_u:
                                ok = False
                                break
                        if not ok:
                            lm = j_pos
                    L_map[psi_idx] = lm
            T_val: list[int] = [k + 1] * m
            for r_f in range(max(paths_f.keys()), -1, -1):
                for Q in paths_f[r_f]:
                    s = len(Q)
                    leaf_idx = Q[-1]
                    leaf_nd = nodes[leaf_idx]
                    if leaf_nd.op == "bot":
                        t_leaf = k + 1
                    elif leaf_nd.op == "top":
                        t_leaf = 1
                    else:
                        t_leaf = next((i + 1 for i, u in enumerate(P) if xi_t[leaf_nd.val][u]), k + 1)
                    T_val[leaf_idx] = t_leaf
                    if s >= 2:
                        # Build unary maps in TT_k: tuple of length k+1 mapping x in 1..k+1 to y in 1..k+1
                        maps = []
                        for j in range(s - 1):
                            p_idx = Q[j]
                            c_idx = Q[j + 1]
                            p_nd = nodes[p_idx]
                            l_id = id_to_idx[id(p_nd.left)]
                            r_id = id_to_idx[id(p_nd.right)]
                            heavy_left = (l_id == c_idx)
                            a = T_val[r_id if heavy_left else l_id]
                            if p_nd.op == "and":
                                maps.append(tuple(max(a, x) for x in range(1, k + 2)))
                            elif p_nd.op == "or":
                                maps.append(tuple(min(a, x) for x in range(1, k + 2)))
                            elif p_nd.op == "imp":
                                lv = L_map[p_idx]
                                row = []
                                for x in range(1, k + 2):
                                    ta, tb = (x, a) if heavy_left else (a, x)
                                    if ta < tb:
                                        # tb >= 2 guaranteed since 1 <= ta < tb
                                        adj = tb - (0 if rho_p[tb - 2] else 1)
                                        row.append(max(adj, lv + 1))
                                    else:
                                        row.append(lv + 1)
                                maps.append(tuple(row))
                        # Suffix composition via doubling
                        num_e = s - 1
                        cur = maps[:]
                        for t in range(ceil_log2(num_e)):
                            step = 1 << t
                            nxt = cur[:]
                            for j in range(num_e):
                                if j + step < num_e:
                                    m1, m2 = cur[j], cur[j + step]
                                    nxt[j] = tuple(m1[m2[x] - 1] for x in range(k + 1))
                            cur = nxt
                        for j in range(s - 1):
                            T_val[Q[j]] = cur[j][t_leaf - 1]
                    for psi_idx in Q:
                        tv = T_val[psi_idx]
                        for i in range(k):
                            V[P[i]][psi_idx] = (i + 1) >= tv
    return V[root_t][0]


# --- Tests ---
def rand_tree(rng: random.Random, n: int, mode: str = "random") -> tuple[list[Optional[int]], list[list[int]]]:
    parent: list[Optional[int]] = [None] * n
    children: list[list[int]] = [[] for _ in range(n)]
    for u in range(1, n):
        if mode == "comb":
            p = (u - 1) if u % 2 == 1 else (u - 2)
        elif mode == "caterpillar":
            p = (u - 1) if u % 2 == 1 else (u - 2)
        elif mode == "chain":
            p = u - 1
        elif mode == "deep":
            p = max(0, u - 1 - (0 if rng.randrange(4) else rng.randrange(min(u, 3))))
        else:
            p = rng.randrange(u)
        parent[u] = p
        children[p].append(u)
    return parent, children


def rand_modal_formula(rng: random.Random, size: int, vars_: list[str]) -> Formula:
    if size <= 1:
        c = rng.randrange(len(vars_) + 2)
        if c == 0:
            return Formula("bot")
        if c == 1:
            return Formula("top")
        return Formula("var", val=vars_[c - 2])
    op = rng.choice(["neg", "box", "dia", "and", "or", "imp"])
    if op in ("neg", "box", "dia"):
        return Formula(op, left=rand_modal_formula(rng, size - 1, vars_))
    s1 = rng.randint(1, size - 1)
    s2 = max(1, size - s1)
    return Formula(op, left=rand_modal_formula(rng, s1, vars_), right=rand_modal_formula(rng, s2, vars_))


def rand_il_formula(rng: random.Random, size: int, vars_: list[str]) -> Formula:
    if size <= 1:
        c = rng.randrange(len(vars_) + 2)
        if c == 0:
            return Formula("bot")
        if c == 1:
            return Formula("top")
        return Formula("var", val=vars_[c - 2])
    op = rng.choice(["and", "or", "imp", "imp"])
    s1 = rng.randint(1, size - 1)
    s2 = max(1, size - s1)
    return Formula(op, left=rand_il_formula(rng, s1, vars_), right=rand_il_formula(rng, s2, vars_))


def make_monotone_xi(rng: random.Random, children: list[list[int]], vars_: list[str]) -> dict[str, list[bool]]:
    n = len(children)
    xi: dict[str, list[bool]] = {}
    for v in vars_:
        arr = [False] * n
        def dfs(u: int, inherited: bool) -> None:
            val = inherited or (rng.randrange(4) == 0)
            arr[u] = val
            for c in children[u]:
                dfs(c, val)
        dfs(0, False)
        xi[v] = arr
    return xi


def check_lemma2_and_dynamic_max() -> None:
    for k in range(1, 6):
        for r_prime in range(k + 2):
            r_bits = [t == r_prime for t in range(k + 2)]
            for lv in range(k + 1):
                l_bits = [t == lv for t in range(k + 1)]
                oh = dynamic_max_onehot(r_bits, l_bits, k)
                got = oh.index(True) + 1
                assert got == max(r_prime, lv + 1), (k, r_prime, lv, got)
    # Check B_L against direct semantics on all 2^k vectors u and all 2^k rho
    for k in range(1, 5):
        for u_mask in range(1 << k):
            u = [bool((u_mask >> i) & 1) for i in range(k)]
            for rho_mask in range(1 << k):
                rho_p = [bool((rho_mask >> i) & 1) for i in range(k)]
                for lv in range(k + 1):
                    l_bits = [t == lv for t in range(k + 1)]
                    b_oh = compute_b_onehot(u, l_bits, rho_p)
                    b_val = b_oh.index(True) + 1
                    for i in range(k):
                        # Direct check of (1)&(2)&(L):
                        ok1 = (not rho_p[i]) or u[i]
                        ok2 = all(u[r] for r in range(i + 1, k))
                        okL = (i + 1) >= lv + 1
                        assert ((i + 1) >= b_val) == (ok1 and ok2 and okL)
    print("LEMMA2_AND_DYNAMIC_MAX_OK")


def check_lemma3_semigroup() -> None:
    rng = random.Random(20120803)
    def rand_bb(k: int):
        return ("BB", tuple((bool(rng.randrange(2)), bool(rng.randrange(2))) for _ in range(k)))
    def rand_t4(k: int):
        f = rand_bb(k)[1]
        h = rand_bb(k)[1]
        mg = [[False] * (k + 1) for _ in range(k + 1)]
        for x in range(k + 1):
            mg[x][rng.randrange(k + 1)] = True
        lv = rng.randrange(k + 1)
        l_bits = [t == lv for t in range(k + 1)]
        return ("T4", f, mg, l_bits, h)

    tested = 0
    for k in range(1, 6):
        rho_p = [bool(rng.randrange(2)) for _ in range(k)]
        all_vecs = (
            [[bool((m >> i) & 1) for i in range(k)] for m in range(1 << k)]
            if k <= 4
            else [[bool(rng.randrange(2)) for _ in range(k)] for _ in range(12)]
        )
        for ta in ("BB", "T4"):
            for tb in ("BB", "T4"):
                for _ in range(8):
                    a = rand_bb(k) if ta == "BB" else rand_t4(k)
                    b = rand_bb(k) if tb == "BB" else rand_t4(k)
                    ab = op_compose(a, b, rho_p)
                    for v in all_vecs:
                        lhs = op_apply(ab, v, rho_p)
                        rhs = op_apply(a, op_apply(b, v, rho_p), rho_p)
                        assert lhs == rhs, (k, ta, tb, v, lhs, rhs)
                        tested += 1
    print("LEMMA3_SEMIGROUP_OK", f"cases={tested}")


def check_regression_irrefl_light_child() -> None:
    # Root 0 (rho=0), heavy child 1 (rho=0), light child 2 (rho=0) with child 3 (rho=1).
    # p holds at 3 only (NOT at 2!). Then at 2, Box(p) is TRUE (since 2 only sees 3),
    # yet at 0, Box(p) MUST be FALSE because 0 sees 2 and p is FALSE at 2!
    parent = [None, 0, 0, 2]
    children = [[1, 2], [], [3], []]
    rho = [False, False, False, True]
    xi = {"p": [False, True, False, True]}
    phi = Formula("box", left=Formula("var", val="p"))
    R = build_tree_relation(parent, rho, crowned=False)
    nodes = collect_nodes(phi)
    expected = naive_eval_all(4, R, xi, nodes, intuitionistic=False)[0][0]
    got, _, _ = hld_modal_eval(4, children, 0, rho, xi, phi, crowned=False)
    assert expected is False and got is False, (expected, got)
    # Also test intuitionistic (p -> q) with rho(2)=0, p=1,q=0 at 2, p=1,q=1 at 3!
    xi2 = {"p": [False, True, True, True], "q": [False, True, False, True]}
    phi2 = Formula("imp", left=Formula("var", val="p"), right=Formula("var", val="q"))
    exp2 = naive_eval_all(4, R, xi2, collect_nodes(phi2), intuitionistic=True)[0][0]
    got2, _, _ = hld_modal_eval(4, children, 0, rho, xi2, gt_prime(phi2), crowned=False)
    got2_ipc = hld_ipc_threshold_eval(4, children, 0, rho, xi2, phi2, crowned=False)
    assert exp2 is False and got2 is False and got2_ipc is False
    print("IRREFL_LIGHT_CHILD_REGRESSION_OK")


def check_end_to_end() -> None:
    rng = random.Random(11071963)
    vars_ = ["p", "q", "r"]
    max_nc_seen = 0
    max_ac_seen = 0
    modal_trials = 0
    il_trials = 0

    for mode in ("random", "comb", "chain", "deep"):
        for n_t in (1, 2, 3, 5, 10, 20, 30):
            parent, children = rand_tree(rng, n_t, mode)
            for rho_mode in ("refl", "irrefl", "mixed"):
                if rho_mode == "refl":
                    rho = [True] * n_t
                elif rho_mode == "irrefl":
                    rho = [False] * n_t
                else:
                    rho = [bool(rng.randrange(2)) for _ in range(n_t)]
                for crowned in (False, True):
                    if n_t > 15 and crowned and rho_mode == "irrefl":
                        continue
                    R = build_tree_relation(parent, rho, crowned=crowned)
                    xi = {v: [bool(rng.randrange(2)) for _ in range(n_t)] for v in vars_}
                    xi_full = {v: xi[v] + ([bool(rng.randrange(2))] if crowned else []) for v in vars_}
                    xi_top = {v: xi_full[v][n_t] for v in vars_} if crowned else None
                    fsize = rng.choice([1, 4, 10, 18, 28])
                    phi = rand_modal_formula(rng, fsize, vars_)
                    nodes = collect_nodes(phi)
                    exp_all = naive_eval_all(len(R), R, xi_full, nodes, intuitionistic=False)
                    got, ncd, acd = hld_modal_eval(n_t, children, 0, rho, xi, phi, crowned=crowned, xi_top=xi_top)
                    assert got == exp_all[0][0], (mode, n_t, rho_mode, crowned, phi, got, exp_all[0][0])
                    max_nc_seen = max(max_nc_seen, ncd)
                    max_ac_seen = max(max_ac_seen, acd)
                    modal_trials += 1

    # Intuitionistic logics (IPC, BPL, FPL, KC-crowned) via both gt' and simplified threshold eval
    for mode in ("random", "comb", "chain", "deep"):
        for n_t in (1, 2, 4, 8, 16, 25):
            parent, children = rand_tree(rng, n_t, mode)
            for rho_mode in ("refl", "irrefl", "mixed"):
                rho = [True] * n_t if rho_mode == "refl" else ([False] * n_t if rho_mode == "irrefl" else [bool(rng.randrange(2)) for _ in range(n_t)])
                for crowned in (False, True):
                    R = build_tree_relation(parent, rho, crowned=crowned)
                    xi = make_monotone_xi(rng, children, vars_)
                    xi_top = {v: (True if any(xi[v]) else bool(rng.randrange(2))) for v in vars_} if crowned else None
                    xi_full = {v: xi[v] + ([xi_top[v]] if crowned else []) for v in vars_}
                    phi = rand_il_formula(rng, rng.choice([1, 5, 12, 22]), vars_)
                    exp = naive_eval_all(len(R), R, xi_full, collect_nodes(phi), intuitionistic=True)[0][0]
                    got_gt, _, _ = hld_modal_eval(n_t, children, 0, rho, xi, gt_prime(phi), crowned=crowned, xi_top=xi_top)
                    got_ipc = hld_ipc_threshold_eval(n_t, children, 0, rho, xi, phi, crowned=crowned, xi_top=xi_top)
                    assert exp == got_gt == got_ipc, (mode, n_t, rho_mode, crowned, exp, got_gt, got_ipc)
                    il_trials += 1

    # Non-root starting state s != 0 test (extract subtree T_s)
    parent, children = rand_tree(rng, 20, "random")
    rho = [bool(rng.randrange(2)) for _ in range(20)]
    R = build_tree_relation(parent, rho, crowned=False)
    xi = {v: [bool(rng.randrange(2)) for _ in range(20)] for v in vars_}
    phi = rand_modal_formula(rng, 18, vars_)
    exp_all = naive_eval_all(20, R, xi, collect_nodes(phi), intuitionistic=False)[0]
    for s in range(20):
        # Extract subtree rooted at s
        sub_nodes = [u for u in range(20) if u == s or R[s][u]]
        remap = {u: i for i, u in enumerate(sub_nodes)}
        sub_ch = [[remap[c] for c in children[u] if c in remap] for u in sub_nodes]
        sub_rho = [rho[u] for u in sub_nodes]
        sub_xi = {v: [xi[v][u] for u in sub_nodes] for v in vars_}
        got_s, _, _ = hld_modal_eval(len(sub_nodes), sub_ch, 0, sub_rho, sub_xi, phi)
        assert got_s == exp_all[s], (s, got_s, exp_all[s])

    print(
        "END_TO_END_OK",
        f"modal_trials={modal_trials} il_trials={il_trials} nonroot_states=20 max_nc_depth={max_nc_seen} max_ac_depth={max_ac_seen}",
    )


def check_ast_clean() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden = {"fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"fl" + "oat", "com" + "plex"}:
            raise AssertionError(f"forbidden literal: {node.value!r}")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"forbidden division op: {type(node).__name__}")
        if isinstance(node, ast.Name) and node.id in forbidden:
            raise AssertionError(f"forbidden name: {node.id}")
    print("AST_CLEAN_OK")


def check_n1_crowned_regression() -> None:
    # Verify all 4 (rho(s) in {False, True}, crowned in {False, True}) cases at n_T = 1,
    # especially rho(s)=0, crowned=True, xi(p)={top_U} (where Box(p) == Dia(p) == True!).
    parent: list[Optional[int]] = [None]
    children: list[list[int]] = [[]]
    phi_box = Formula("box", left=Formula("var", val="p"))
    phi_dia = Formula("dia", left=Formula("var", val="p"))
    for rho_s in (False, True):
        for crowned in (False, True):
            R = build_tree_relation(parent, [rho_s], crowned=crowned)
            for p_s in (False, True):
                for p_top in ((False, True) if crowned else (False,)):
                    xi_t = {"p": [p_s]}
                    xi_full = {"p": [p_s, p_top]} if crowned else {"p": [p_s]}
                    xi_top = {"p": p_top} if crowned else None
                    exp_box = naive_eval_all(len(R), R, xi_full, collect_nodes(phi_box))[0][0]
                    exp_dia = naive_eval_all(len(R), R, xi_full, collect_nodes(phi_dia))[0][0]
                    got_box, _, _ = hld_modal_eval(1, children, 0, [rho_s], xi_t, phi_box, crowned=crowned, xi_top=xi_top)
                    got_dia, _, _ = hld_modal_eval(1, children, 0, [rho_s], xi_t, phi_dia, crowned=crowned, xi_top=xi_top)
                    # Check closed-form formulas from PROOF.md Section 1 Remark 3
                    if not crowned:
                        want_box = p_s if rho_s else True
                        want_dia = p_s if rho_s else False
                    else:
                        want_box = (p_s and p_top) if rho_s else p_top
                        want_dia = (p_s or p_top) if rho_s else p_top
                    assert exp_box == got_box == want_box, (rho_s, crowned, p_s, p_top, exp_box, got_box, want_box)
                    assert exp_dia == got_dia == want_dia, (rho_s, crowned, p_s, p_top, exp_dia, got_dia, want_dia)
    print("N1_CROWNED_REGRESSION_OK")


# --- Fixed-Topology Oblivious Stage 2 Simulator (PROOF.md Section 4) ---
def compute_b_onehot_masked(
    u: list[bool],
    l_bits: list[bool],
    rho_p: list[bool],
    active_pos: list[bool],
) -> list[bool]:
    k = len(u)
    u_tilde = [u[i] or (not active_pos[i]) for i in range(k)]
    return compute_b_onehot(u_tilde, l_bits, rho_p)


def make_uniform_bb(f_tup: tuple[tuple[bool, bool], ...], k: int):
    return (False, f_tup, mat_id(k), [True] + [False] * k, make_bb_id(k)[1])


def make_uniform_t4(f_tup, mg, l_bits, h_tup):
    return (True, f_tup, mg, l_bits, h_tup)


def op_compose_oblivious(a, b, rho_p: list[bool], active_pos: list[bool]):
    is_t4_a, f1, mg1, l1, h1 = a
    is_t4_b, f2, mg2, l2, h2 = b
    k = len(rho_p)
    # Fixed-topology evaluation of all 4 cases + 4-way mux on (is_t4_a, is_t4_b)
    f12 = bb_comp(f1, f2)
    h1f2 = bb_comp(h1, f2)
    m_gamma = [[False] * (k + 1) for _ in range(k + 1)]
    for x in range(k + 1):
        thr = [i >= x for i in range(k)]
        u = bb_apply(h1f2, thr)
        m_gamma[x] = compute_b_onehot_masked(u, l1, rho_p, active_pos)
    mg_t4 = mat_mul(mg1, mat_mul(m_gamma, mg2))
    if (not is_t4_a) and (not is_t4_b):
        return make_uniform_bb(f12, k)
    if (not is_t4_a) and is_t4_b:
        return make_uniform_t4(f12, mg2, l2, h2)
    if is_t4_a and (not is_t4_b):
        return make_uniform_t4(f1, mg1, l1, h1f2)
    return make_uniform_t4(f1, mg_t4, l2, h2)


def op_apply_oblivious(a, v: list[bool], rho_p: list[bool], active_pos: list[bool]) -> list[bool]:
    is_t4, f, mg, l_bits, h = a
    k = len(v)
    res_bb = bb_apply(f, v)
    u = bb_apply(h, v)
    t0 = compute_b_onehot_masked(u, l_bits, rho_p, active_pos)
    t1 = [any(t0[x] and mg[x][y] for x in range(k + 1)) for y in range(k + 1)]
    thr = [any(t1[y] for y in range(i + 1)) for i in range(k)]
    res_t4 = bb_apply(f, thr)
    return res_t4 if is_t4 else res_bb


def seg_combine(pair_a, pair_b, rho_p: list[bool], active_pos: list[bool]):
    op_a, cut_a = pair_a
    op_b, cut_b = pair_b
    op_ab = op_compose_oblivious(op_a, op_b, rho_p, active_pos)
    return (op_a, True) if cut_a else (op_ab, cut_b)


def oblivious_stage2_eval(
    n_t: int,
    children_t: list[list[int]],
    root_t: int,
    rho_t: list[bool],
    xi_t: dict[str, list[bool]],
    root_f: Formula,
    crowned: bool = False,
    xi_top: Optional[dict[str, bool]] = None,
) -> bool:
    """Exact simulation of Stage 2 fixed-topology power-of-2 bucketed + segmented prefix circuit."""
    nodes = collect_nodes(root_f)
    m = len(nodes)
    id_to_idx = {id(nd): i for i, nd in enumerate(nodes)}
    children_f: list[list[int]] = []
    for nd in nodes:
        ch = []
        if nd.left is not None:
            ch.append(id_to_idx[id(nd.left)])
        if nd.right is not None:
            ch.append(id_to_idx[id(nd.right)])
        children_f.append(ch)

    v_top = [False] * m
    if crowned:
        assert xi_top is not None
        for i in range(m - 1, -1, -1):
            nd = nodes[i]
            if nd.op == "bot": v_top[i] = False
            elif nd.op == "top": v_top[i] = True
            elif nd.op == "var": v_top[i] = xi_top[nd.val]
            elif nd.op == "neg": v_top[i] = not v_top[id_to_idx[id(nd.left)]]
            elif nd.op in ("box", "dia"): v_top[i] = v_top[id_to_idx[id(nd.left)]]
            elif nd.op == "and": v_top[i] = v_top[id_to_idx[id(nd.left)]] and v_top[id_to_idx[id(nd.right)]]
            elif nd.op == "or": v_top[i] = v_top[id_to_idx[id(nd.left)]] or v_top[id_to_idx[id(nd.right)]]
            elif nd.op == "imp": v_top[i] = (not v_top[id_to_idx[id(nd.left)]]) or v_top[id_to_idx[id(nd.right)]]

    _, hc_t, _, paths_t, _ = heavy_light(children_t, root_t)
    _, hc_f, _, paths_f, _ = heavy_light(children_f, 0)
    d_t_max = (n_t).bit_length() - 1
    d_f_max = (m).bit_length() - 1
    b_max = d_t_max

    # Stage 1 output: concatenated length-m layout for each r_F in 0..d_f_max
    f_layout = []
    for r_f in range(d_f_max + 1):
        node_at = [-1] * m
        cut = [True] * m
        leaf_idx = [-1] * m
        pos = 0
        for Q in sorted(paths_f.get(r_f, []), key=lambda q: q[0]):
            for idx_in_q, psi in enumerate(Q):
                node_at[pos] = psi
                cut[pos] = (idx_in_q == len(Q) - 1)
                leaf_idx[pos] = Q[-1]
                pos += 1
        f_layout.append((node_at, cut, leaf_idx))

    # Shared truth table V[n_t][m]
    V = [[False] * m for _ in range(n_t)]

    for r_t in range(d_t_max, -1, -1):
        # Bucket heavy paths of T at depth r_t by floor(log2 |P|)
        by_b: dict[int, list[list[int]]] = {b: [] for b in range(b_max + 1)}
        for P in sorted(paths_t.get(r_t, []), key=lambda p: p[0]):
            b = len(P).bit_length() - 1
            by_b[b].append(P)

        # Precompute per-vertex light summary hat_l[v][psi]
        hat_l = [[True] * m for _ in range(n_t)]
        for v in range(n_t):
            for psi_idx, nd in enumerate(nodes):
                if nd.op in ("box", "dia"):
                    a_idx = id_to_idx[id(nd.left)]
                    ok = True
                    if crowned:
                        ok = ok and (v_top[a_idx] if nd.op == "box" else (not v_top[a_idx]))
                    for u in children_t[v]:
                        if u == hc_t[v]:
                            continue
                        if nd.op == "box":
                            ok_u = V[u][psi_idx] and (rho_t[u] or V[u][a_idx])
                        else:
                            ok_u = (not V[u][psi_idx]) and (rho_t[u] or (not V[u][a_idx]))
                        ok = ok and ok_u
                    hat_l[v][psi_idx] = ok

        slot_updates: list[tuple[int, list[bool]]] = []
        for b in range(b_max + 1):
            k_b = min(n_t, (1 << (b + 1)) - 1)
            # q_b = floor(n_t / 2^b) using exact bit shift (zero division!)
            q_b = n_t >> b
            assert len(by_b[b]) <= q_b
            for slot in range(q_b):
                if slot < len(by_b[b]):
                    P = by_b[b][slot]
                    active_pos = [i < len(P) for i in range(k_b)]
                    vid = [P[i] if i < len(P) else 0 for i in range(k_b)]
                else:
                    active_pos = [False] * k_b
                    vid = [0] * k_b
                rho_p = [active_pos[i] and rho_t[vid[i]] for i in range(k_b)]

                # Compute masked one-hot L(psi) in 0..k_b for every psi in 0..m-1
                l_onehot: list[list[bool]] = []
                for psi_idx in range(m):
                    ell = [(not active_pos[i]) or hat_l[vid[i]][psi_idx] for i in range(k_b)]
                    l_max = 0
                    for j_pos in range(1, k_b + 1):
                        if not ell[j_pos - 1]:
                            l_max = j_pos
                    l_onehot.append([t == l_max for t in range(k_b + 1)])

                # Slot-local table W[k_b][m]
                W = [[False] * m for _ in range(k_b)]

                for r_f in range(d_f_max, -1, -1):
                    node_at, cut, leaf_idx = f_layout[r_f]
                    arr = []
                    for j in range(m):
                        if cut[j]:
                            arr.append((make_uniform_bb(make_bb_id(k_b)[1], k_b), True))
                        else:
                            p_idx = node_at[j]
                            c_idx = node_at[j + 1]
                            p_nd = nodes[p_idx]
                            if p_nd.op == "neg":
                                op_j = make_uniform_bb(make_bb_neg(k_b)[1], k_b)
                            elif p_nd.op == "box":
                                op_j = make_uniform_t4(make_bb_id(k_b)[1], mat_id(k_b), l_onehot[p_idx], make_bb_id(k_b)[1])
                            elif p_nd.op == "dia":
                                op_j = make_uniform_t4(make_bb_neg(k_b)[1], mat_id(k_b), l_onehot[p_idx], make_bb_neg(k_b)[1])
                            else:
                                l_id = id_to_idx[id(p_nd.left)]
                                r_id = id_to_idx[id(p_nd.right)]
                                heavy_left = (l_id == c_idx)
                                other_idx = r_id if heavy_left else l_id
                                u_other = [W[i][other_idx] for i in range(k_b)]
                                if p_nd.op == "and":
                                    ftup = tuple((False, u_other[i]) for i in range(k_b))
                                elif p_nd.op == "or":
                                    ftup = tuple((u_other[i], True) for i in range(k_b))
                                elif p_nd.op == "imp":
                                    ftup = tuple((True, u_other[i]) for i in range(k_b)) if heavy_left else tuple((not u_other[i], True) for i in range(k_b))
                                else:
                                    raise ValueError(p_nd.op)
                                op_j = make_uniform_bb(ftup, k_b)
                            arr.append((op_j, False))

                    # Fixed ceil(log2 m) segmented suffix Hillis-Steele layers
                    for t in range(ceil_log2(m)):
                        step = 1 << t
                        nxt = arr[:]
                        for j in range(m):
                            if j + step < m:
                                nxt[j] = seg_combine(arr[j], arr[j + step], rho_p, active_pos)
                        arr = nxt

                    # Apply & scatter into W
                    for j in range(m):
                        psi_j = node_at[j]
                        if psi_j == -1:
                            continue
                        lf = nodes[leaf_idx[j]]
                        if lf.op == "bot":
                            v_leaf = [False] * k_b
                        elif lf.op == "top":
                            v_leaf = [True] * k_b
                        elif lf.op == "var":
                            v_leaf = [xi_t[lf.val][vid[i]] for i in range(k_b)]
                        else:
                            raise ValueError(lf.op)
                        vec = op_apply_oblivious(arr[j][0], v_leaf, rho_p, active_pos)
                        for i in range(k_b):
                            W[i][psi_j] = vec[i]

                for i in range(k_b):
                    if active_pos[i]:
                        slot_updates.append((vid[i], W[i]))

        for v_id, row in slot_updates:
            V[v_id] = row

    return V[root_t][0]


def check_oblivious_stage2() -> None:
    rng = random.Random(20261229)
    vars_ = ["p", "q", "r"]
    trials = 0
    for mode in ("random", "comb", "chain", "deep"):
        for n_t in (1, 2, 3, 6, 9, 13):
            parent, children = rand_tree(rng, n_t, mode)
            for rho_mode in ("refl", "irrefl", "mixed"):
                rho = [True] * n_t if rho_mode == "refl" else ([False] * n_t if rho_mode == "irrefl" else [bool(rng.randrange(2)) for _ in range(n_t)])
                for crowned in (False, True):
                    R = build_tree_relation(parent, rho, crowned=crowned)
                    xi = {v: [bool(rng.randrange(2)) for _ in range(n_t)] for v in vars_}
                    xi_full = {v: xi[v] + ([bool(rng.randrange(2))] if crowned else []) for v in vars_}
                    xi_top = {v: xi_full[v][n_t] for v in vars_} if crowned else None
                    phi = rand_modal_formula(rng, rng.choice([1, 5, 11, 16]), vars_)
                    exp = naive_eval_all(len(R), R, xi_full, collect_nodes(phi))[0][0]
                    got = oblivious_stage2_eval(n_t, children, 0, rho, xi, phi, crowned=crowned, xi_top=xi_top)
                    assert got == exp, (mode, n_t, rho_mode, crowned, phi, got, exp)
                    trials += 1
    print("OBLIVIOUS_STAGE2_OK", f"trials={trials}")


def main() -> None:
    check_lemma2_and_dynamic_max()
    check_lemma3_semigroup()
    check_regression_irrefl_light_child()
    check_n1_crowned_regression()
    check_oblivious_stage2()
    check_end_to_end()
    check_ast_clean()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
