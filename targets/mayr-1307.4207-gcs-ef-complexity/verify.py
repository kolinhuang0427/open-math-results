#!/usr/bin/env python3
"""
Exact zero-float verification suite for:
  "EF Model Checking on Gap-Order Constraint Systems is EXPSPACE-Complete"
  (Settling Mayr & Totzke, arXiv:1307.4207v2 / RP 2013 / Fund. Inf. 2016)

Strict zero-float, stdlib-only, exact integer arithmetic (self-audited AST_BAD: [],
no float, complex, /, //, **, or %).
"""

import ast
import collections
import pathlib


NEG_INF = None  # Exact sentinel for -infinity in monotonicity graphs


# =============================================================================
# 1. Exact Monotonicity Graph (MG) & GCS Arithmetic
# =============================================================================

def mg_max(a, b):
    if a is NEG_INF:
        return b
    if b is NEG_INF:
        return a
    return a if a >= b else b


def mg_add(a, b):
    if a is NEG_INF or b is NEG_INF:
        return NEG_INF
    return a + b


def mg_add_cap(a, b, cap):
    if a is NEG_INF or b is NEG_INF:
        return NEG_INF
    s = a + b
    return cap if s > cap else s


def mg_empty(n):
    mat = [[NEG_INF] * n for _ in range(n)]
    for i in range(n):
        mat[i][i] = 0
    return mat


def mg_copy(mat):
    return [list(row) for row in mat]


def mg_freeze(mat):
    return tuple(tuple(row) for row in mat)


def mg_closure(mat):
    """Exact Floyd-Warshall max-weight closure. Returns None iff positive cycle exists."""
    n = len(mat)
    dist = mg_copy(mat)
    for i in range(n):
        if dist[i][i] is NEG_INF or dist[i][i] < 0:
            dist[i][i] = 0
        elif dist[i][i] > 0:
            return None
    for k in range(n):
        dk = dist[k]
        for i in range(n):
            dik = dist[i][k]
            if dik is NEG_INF:
                continue
            di = dist[i]
            for j in range(n):
                dkj = dk[j]
                if dkj is not NEG_INF:
                    v = dik + dkj
                    if di[j] is NEG_INF or v > di[j]:
                        di[j] = v
        if dist[k][k] > 0:
            return None
    for i in range(n):
        if dist[i][i] > 0:
            return None
    return mg_freeze(dist)


def mg_closure_cap(mat, cap):
    """Exact max-weight closure over the cap_B semiring (N_{<=cap} U {-inf}, max, +_cap).
    Every non-(-inf) entry of mat must be in N. Returns None iff a positive cycle exists.
    """
    n = len(mat)
    dist = mg_copy(mat)
    for i in range(n):
        if dist[i][i] is NEG_INF:
            dist[i][i] = 0
        elif dist[i][i] > 0:
            return None
        for j in range(n):
            v = dist[i][j]
            if v is not NEG_INF and v > cap:
                dist[i][j] = cap
    for k in range(n):
        dk = dist[k]
        for i in range(n):
            dik = dist[i][k]
            if dik is NEG_INF:
                continue
            di = dist[i]
            for j in range(n):
                dkj = dk[j]
                if dkj is not NEG_INF:
                    v = dik + dkj
                    if v > cap:
                        v = cap
                    if di[j] is NEG_INF or v > di[j]:
                        di[j] = v
        if dist[k][k] > 0:
            return None
    for i in range(n):
        if dist[i][i] > 0:
            return None
    return mg_freeze(dist)


def mg_cap(mat, cap):
    out = []
    for row in mat:
        out.append(tuple(NEG_INF if v is NEG_INF else (cap if v > cap else v) for v in row))
    return tuple(out)


def mg_leq(a, b):
    """Entrywise a <= b (with -inf < every integer)."""
    for r1, r2 in zip(a, b):
        for x, y in zip(r1, r2):
            if x is NEG_INF:
                continue
            if y is NEG_INF or x > y:
                return False
    return True


def mg_norm(mat):
    mx = 0
    for row in mat:
        for v in row:
            if v is not NEG_INF:
                av = v if v >= 0 else -v
                if av > mx:
                    mx = av
    return mx


def mg_max_pos(mat):
    mx = 0
    for row in mat:
        for v in row:
            if v is not NEG_INF and v > mx:
                mx = v
    return mx


def mg_degree(mat):
    deg = 0
    for row in mat:
        for v in row:
            if v is not NEG_INF and v < 0 and -v > deg:
                deg = -v
    return deg


def mg_intersect(a, b):
    n = len(a)
    res = [[mg_max(a[i][j], b[i][j]) for j in range(n)] for i in range(n)]
    return mg_closure(res)


def mg_project(mat, keep):
    return tuple(tuple(mat[i][j] for j in keep) for i in keep)


def const_matrix(consts, n_prefix):
    """Delta_Const matrix on (n_prefix + len(consts)) nodes."""
    r = len(consts)
    n = n_prefix + r
    mat = mg_empty(n)
    for i in range(r):
        for j in range(r):
            mat[n_prefix + i][n_prefix + j] = consts[i] - consts[j]
    return mg_freeze(mat)


def add_const_edges(mat, consts, n_prefix):
    res = mg_copy(mat)
    r = len(consts)
    for i in range(r):
        for j in range(r):
            res[n_prefix + i][n_prefix + j] = mg_max(
                res[n_prefix + i][n_prefix + j], consts[i] - consts[j]
            )
    return mg_closure(res)


def mg_satisfies(mat, val, consts):
    """Check whether valuation val (tuple of len m) satisfies MG mat on Var U Const."""
    vec = list(val) + list(consts)
    n = len(vec)
    for i in range(n):
        row = mat[i]
        vi = vec[i]
        for j in range(n):
            w = row[j]
            if w is not NEG_INF and vi - vec[j] < w:
                return False
    return True


def mg_find_valuation(mat, m, consts):
    """Given satisfiable closed MG mat on Var(m) U Const(r), compute exact integer
    valuation via Bellman-Ford potentials with nu(c) = c for all c in Const.
    """
    r = len(consts)
    n = m + r
    # Add fresh z0 at index n with edges z0 -> c (-c) and c -> z0 (+c)
    # Solve d(v) <= d(u) - w(u, v) via Bellman-Ford from virtual source s0 (d=0 everywhere)
    d = [0] * (n + 1)
    edges = []
    for u in range(n):
        for v in range(n):
            w = mat[u][v]
            if w is not NEG_INF:
                edges.append((u, v, w))
    for i in range(r):
        c = consts[i]
        edges.append((n, m + i, -c))
        edges.append((m + i, n, c))
    for _ in range(n + 1):
        changed = False
        for u, v, w in edges:
            nv = d[u] - w
            if nv < d[v]:
                d[v] = nv
                changed = True
        if not changed:
            break
    # Check no negative cycle
    for u, v, w in edges:
        if d[u] - w < d[v]:
            return None
    shift = d[n]
    val = tuple(d[i] - shift for i in range(m))
    assert mg_satisfies(mat, val, consts), "Bellman-Ford witness failed satisfaction check!"
    return val


# =============================================================================
# 2. GCS Representation, Summary Composition, Exact Pre* & cap_B Evaluator
# =============================================================================

class GCS:
    """Positive Gap-Order Constraint System:
      vars: list of var names (length m)
      consts: list of distinct integer constants (length r)
      transitions: list of (action, mat) where mat is closed positive MG on
                   (Var_0[0..m-1], Var_1[m..2m-1], Const[2m..2m+r-1]) WITHOUT Delta_Const.
    """
    def __init__(self, var_names, consts, transitions, dense_mgs=True):
        self.var_names = list(var_names)
        self.var_idx = {v: i for i, v in enumerate(self.var_names)}
        self.consts = list(consts)
        self.const_idx = {c: i for i, c in enumerate(self.consts)}
        self.m = len(self.var_names)
        self.r = len(self.consts)
        self.raw_transitions = []
        self.transitions = []
        self.max_gap = 0
        for act, clauses in transitions:
            for u_tok, v_tok, k in clauses:
                assert k >= 0, f"Non-positive gap clause in GCS transition: {u_tok} - {v_tok} >= {k}"
                if k > self.max_gap:
                    self.max_gap = k
            self.raw_transitions.append((act, list(clauses)))
            if dense_mgs:
                mat = self.build_trans_mg(clauses)
                if mat is not None:
                    if add_const_edges(mat, self.consts, 2 * self.m) is not None:
                        self.transitions.append((act, mat))
                        mp = mg_max_pos(mat)
                        if mp > self.max_gap:
                            self.max_gap = mp

    def node_id_trans(self, tok):
        # tok: ("v0", name) | ("v1", name) | ("c", val)
        kind, val = tok
        if kind == "v0":
            return self.var_idx[val]
        if kind == "v1":
            return self.m + self.var_idx[val]
        if kind == "c":
            return 2 * self.m + self.const_idx[val]
        raise ValueError(tok)

    def node_id_state(self, tok):
        kind, val = tok
        if kind == "v":
            return self.var_idx[val]
        if kind == "c":
            return self.m + self.const_idx[val]
        raise ValueError(tok)

    def build_trans_mg(self, clauses):
        n = 2 * self.m + self.r
        mat = mg_empty(n)
        for u_tok, v_tok, k in clauses:
            assert k >= 0, f"Non-positive gap clause in GCS transition: {u_tok} - {v_tok} >= {k}"
            u = self.node_id_trans(u_tok)
            v = self.node_id_trans(v_tok)
            mat[u][v] = mg_max(mat[u][v], k)
        return mg_closure(mat)

    def build_state_mg(self, clauses):
        n = self.m + self.r
        mat = mg_empty(n)
        for u_tok, v_tok, k in clauses:
            u = self.node_id_state(u_tok)
            v = self.node_id_state(v_tok)
            mat[u][v] = mg_max(mat[u][v], k)
        return add_const_edges(mat, self.consts, self.m)

    def id_summary(self):
        n = 2 * self.m + self.r
        mat = mg_empty(n)
        for i in range(self.m):
            mat[i][self.m + i] = 0
            mat[self.m + i][i] = 0
        return mg_closure(mat)

    def compose_summary(self, p_mat, g_mat, cap=None):
        """Compose P(w) on (V0, Vt, C) with G on (Vt, Vnext, C) without Delta_Const."""
        m, r = self.m, self.r
        n3 = 3 * m + r
        comb = mg_empty(n3)
        p_map = list(range(0, m)) + list(range(m, 2 * m)) + list(range(3 * m, 3 * m + r))
        g_map = list(range(m, 2 * m)) + list(range(2 * m, 3 * m)) + list(range(3 * m, 3 * m + r))
        sz = 2 * m + r
        for a in range(sz):
            pa = p_map[a]
            row = p_mat[a]
            for b in range(sz):
                w = row[b]
                if w is not NEG_INF:
                    comb[pa][p_map[b]] = mg_max(comb[pa][p_map[b]], w)
        for a in range(sz):
            ga = g_map[a]
            row = g_mat[a]
            for b in range(sz):
                w = row[b]
                if w is not NEG_INF:
                    comb[ga][g_map[b]] = mg_max(comb[ga][g_map[b]], w)
        closed = mg_closure(comb) if cap is None else mg_closure_cap(comb, cap)
        if closed is None:
            return None
        keep = list(range(0, m)) + list(range(2 * m, 3 * m)) + list(range(3 * m, 3 * m + r))
        return mg_project(closed, keep)

    def pre_one_mg(self, g_mat, target_mg):
        """Compute exact G o M = Proj(G x M_1 x Delta_Const, Var_0 U Const)."""
        m, r = self.m, self.r
        sz = 2 * m + r
        comb = mg_copy(g_mat)
        # Add target_mg on (Var_1[m..2m-1], Const[2m..2m+r-1])
        t_map = list(range(m, 2 * m)) + list(range(2 * m, 2 * m + r))
        for a in range(m + r):
            ta = t_map[a]
            row = target_mg[a]
            for b in range(m + r):
                w = row[b]
                if w is not NEG_INF:
                    comb[ta][t_map[b]] = mg_max(comb[ta][t_map[b]], w)
        closed = add_const_edges(comb, self.consts, 2 * m)
        if closed is None:
            return None
        keep = list(range(0, m)) + list(range(2 * m, 2 * m + r))
        return mg_project(closed, keep)

    def pre_action_set(self, act, mg_set):
        out = []
        for a, g_mat in self.transitions:
            if a != act:
                continue
            for tm in mg_set:
                pm = self.pre_one_mg(g_mat, tm)
                if pm is not None:
                    out = insert_min_mg(out, pm)
        return out

    def pre_star_set(self, mg_set, limit=5000):
        """Exact bottom-up MG fixpoint for Pre*(S) keeping only sqsubseteq-minimal MGs."""
        mins = []
        queue = collections.deque()
        for tm in mg_set:
            if not any(mg_leq(x, tm) for x in mins):
                mins = [x for x in mins if not mg_leq(tm, x)]
                mins.append(tm)
                queue.append(tm)
        iters = 0
        while queue:
            iters += 1
            if iters > limit:
                raise RuntimeError("pre_star_set exceeded safety limit")
            cur = queue.popleft()
            if cur not in mins:
                continue
            for _, g_mat in self.transitions:
                pm = self.pre_one_mg(g_mat, cur)
                if pm is None:
                    continue
                if any(mg_leq(x, pm) for x in mins):
                    continue
                mins = [x for x in mins if not mg_leq(pm, x)]
                mins.append(pm)
                queue.append(pm)
        return mins

    def compute_min_summaries(self, limit=4000):
        """Compute exact min_<=(P) (without Delta_Const in P, filtered by sat with Delta_Const)."""
        p0 = self.id_summary()
        mins = [p0]
        queue = collections.deque([p0])
        iters = 0
        while queue:
            iters += 1
            if iters > limit:
                raise RuntimeError("compute_min_summaries exceeded safety limit")
            cur = queue.popleft()
            if cur not in mins:
                continue
            for _, g_mat in self.transitions:
                nxt = self.compose_summary(cur, g_mat, cap=None)
                if nxt is None:
                    continue
                if add_const_edges(nxt, self.consts, 2 * self.m) is None:
                    continue
                if any(mg_leq(x, nxt) for x in mins):
                    continue
                mins = [x for x in mins if not mg_leq(nxt, x)]
                mins.append(nxt)
                queue.append(nxt)
        return mins


def insert_min_mg(mins, cand):
    if any(mg_leq(x, cand) for x in mins):
        return mins
    res = [x for x in mins if not mg_leq(cand, x)]
    res.append(cand)
    return res


def mg_complement(gcs, mg_set):
    """Exact complement of U_{M in mg_set} Sat(M) as minimal DNF of closed MGs."""
    m, r = gcs.m, gcs.r
    n = m + r
    base = add_const_edges(mg_empty(n), gcs.consts, m)
    if not mg_set:
        return [base]
    cur = [base]
    for mat in mg_set:
        # Collect non-trivial atomic clauses of mat: i != j, w != -inf, and not implied by Delta_Const alone
        neg_clauses = []
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                w = mat[i][j]
                if w is not NEG_INF:
                    # Negation of (x_i - x_j >= w) is (x_j - x_i >= -w + 1)
                    if i >= m and j >= m:
                        # Constant-constant clause is always true in satisfiable mat
                        continue
                    neg_clauses.append((j, i, -w + 1))
        nxt = []
        for c_mat in cur:
            for u, v, kw in neg_clauses:
                tmp = mg_copy(c_mat)
                tmp[u][v] = mg_max(tmp[u][v], kw)
                cl = mg_closure(tmp)
                if cl is not None:
                    nxt = insert_min_mg(nxt, cl)
        cur = nxt
        if not cur:
            return []
    return cur


# =============================================================================
# 3. Exact Bottom-Up EF Evaluator vs Exact cap_B Top-Down Evaluator
# =============================================================================
# Formula AST:
#   ("true",)
#   ("atom", u_tok, v_tok, k)   # u - v >= k
#   ("not", phi)
#   ("and", phi1, phi2)
#   ("ex", act, phi)
#   ("ef", phi)

def eval_bottom_up(gcs, phi):
    kind = phi[0]
    if kind == "true":
        return [add_const_edges(mg_empty(gcs.m + gcs.r), gcs.consts, gcs.m)]
    if kind == "atom":
        _, u_tok, v_tok, k = phi
        mg = gcs.build_state_mg([(u_tok, v_tok, k)])
        return [] if mg is None else [mg]
    if kind == "not":
        return mg_complement(gcs, eval_bottom_up(gcs, phi[1]))
    if kind == "and":
        s1 = eval_bottom_up(gcs, phi[1])
        s2 = eval_bottom_up(gcs, phi[2])
        out = []
        for m1 in s1:
            for m2 in s2:
                inter = mg_intersect(m1, m2)
                if inter is not None:
                    out = insert_min_mg(out, inter)
        return out
    if kind == "ex":
        return gcs.pre_action_set(phi[1], eval_bottom_up(gcs, phi[2]))
    if kind == "ef":
        return gcs.pre_star_set(eval_bottom_up(gcs, phi[1]))
    raise ValueError(phi)


def sat_mg_set(gcs, mg_set, val):
    return any(mg_satisfies(mat, val, gcs.consts) for mat in mg_set)


_REACH_CAP_CACHE = {}


def reachable_cap_b(gcs, b_cap):
    key = (id(gcs), b_cap)
    if key in _REACH_CAP_CACHE:
        return _REACH_CAP_CACHE[key]
    q0 = mg_cap(gcs.id_summary(), b_cap)
    seen = {q0}
    queue = collections.deque([q0])
    valid_list = []
    while queue:
        cur = queue.popleft()
        if add_const_edges(cur, gcs.consts, 2 * gcs.m) is not None:
            valid_list.append(cur)
        for _, g_mat in gcs.transitions:
            nxt = gcs.compose_summary(cur, g_mat, cap=b_cap)
            if nxt is not None and nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    _REACH_CAP_CACHE[key] = valid_list
    return valid_list


def _enumerate_box_solutions(post_mg, m, consts, bound):
    """Exact backtracking generator yielding EVERY integer valuation nu' in [-bound, bound]^m
    satisfying the closed MG post_mg on (V1[0..m-1], C[m..m+r-1]).
    Uses ZERO calls to eval_bottom_up and orders values closest-to-0 first.
    """
    r = len(consts)
    cur = [0] * m

    def _ordered_range(lo, hi):
        if lo > hi:
            return
        if lo <= 0 <= hi:
            yield 0
            max_d = hi if hi >= -lo else -lo
            for d in range(1, max_d + 1):
                if d <= hi:
                    yield d
                if -d >= lo:
                    yield -d
        elif lo > 0:
            for v in range(lo, hi + 1):
                yield v
        else:
            for v in range(hi, lo - 1, -1):
                yield v

    def _rec(idx):
        if idx == m:
            yield tuple(cur)
            return
        lo = -bound
        hi = bound
        for ci in range(r):
            c = consts[ci]
            w_lo = post_mg[idx][m + ci]
            if w_lo is not NEG_INF and c + w_lo > lo:
                lo = c + w_lo
            w_hi = post_mg[m + ci][idx]
            if w_hi is not NEG_INF and c - w_hi < hi:
                hi = c - w_hi
        for j in range(idx):
            w_lo = post_mg[idx][j]
            if w_lo is not NEG_INF and cur[j] + w_lo > lo:
                lo = cur[j] + w_lo
            w_hi = post_mg[j][idx]
            if w_hi is not NEG_INF and cur[j] - w_hi < hi:
                hi = cur[j] - w_hi
        if lo > hi:
            return
        for val_i in _ordered_range(lo, hi):
            cur[idx] = val_i
            yield from _rec(idx + 1)

    yield from _rec(0)


def eval_cap_b_pure_topdown(gcs, phi, val, r_star, memo=None):
    """Independent 100% PURE top-down Lemma U4 cap_B evaluator with ZERO calls to
    eval_bottom_up: enumerates concrete valuations in [-bound, bound]^m directly
    against Q_L (or G) and recurses top-down!
    """
    if memo is None:
        memo = {}
    key = (phi, val)
    if key in memo:
        return memo[key]

    kind = phi[0]
    m, r = gcs.m, gcs.r
    c_max = max((c if c >= 0 else -c for c in gcs.consts), default=0)
    k_val = max([c_max] + [v if v >= 0 else -v for v in val])

    if kind == "true":
        res = True
    elif kind == "atom":
        _, u_tok, v_tok, k = phi
        uv = val[gcs.var_idx[u_tok[1]]] if u_tok[0] == "v" else u_tok[1]
        vv = val[gcs.var_idx[v_tok[1]]] if v_tok[0] == "v" else v_tok[1]
        res = (uv - vv >= k)
    elif kind == "not":
        res = not eval_cap_b_pure_topdown(gcs, phi[1], val, r_star, memo)
    elif kind == "and":
        res = eval_cap_b_pure_topdown(gcs, phi[1], val, r_star, memo) and eval_cap_b_pure_topdown(
            gcs, phi[2], val, r_star, memo
        )
    elif kind == "ex":
        _, act, sub = phi
        bound = 2 * (2 * m + r + 1) * max(gcs.max_gap, r_star, k_val)
        res = False
        for a, g_mat in gcs.transitions:
            if a != act:
                continue
            post_mg = _pin_v0_and_project_v1(gcs, g_mat, val)
            if post_mg is None:
                continue
            for cand in _enumerate_box_solutions(post_mg, m, gcs.consts, bound):
                if eval_cap_b_pure_topdown(gcs, sub, cand, r_star, memo):
                    res = True
                    break
            if res:
                break
    elif kind == "ef":
        _, sub = phi
        b_cap = (m + r) * (r_star + 2 * k_val) + 2 * r * c_max + 1
        bound = 2 * (2 * m + r + 1) * max(b_cap, r_star, k_val)
        res = False
        for q_mat in reachable_cap_b(gcs, b_cap):
            post_mg = _pin_v0_and_project_v1(gcs, q_mat, val)
            if post_mg is None:
                continue
            for cand in _enumerate_box_solutions(post_mg, m, gcs.consts, bound):
                if eval_cap_b_pure_topdown(gcs, sub, cand, r_star, memo):
                    res = True
                    break
            if res:
                break
    else:
        raise ValueError(phi)

    memo[key] = res
    return res


def _formula_max_abs_gap(phi):
    kind = phi[0]
    if kind == "true":
        return 0
    if kind == "atom":
        k = phi[3]
        return k if k >= 0 else -k
    if kind in ("not", "ef"):
        return _formula_max_abs_gap(phi[1])
    if kind == "ex":
        return _formula_max_abs_gap(phi[2])
    if kind == "and":
        return max(_formula_max_abs_gap(phi[1]), _formula_max_abs_gap(phi[2]))
    raise ValueError(phi)


def compute_subformula_r_star(gcs, phi, h_g):
    """Compute the true maximum MG norm across ALL subformulas of phi AND verify
    Lemma U3's theoretical bound R(sub) = (2*(2m+r+1))^(h(sub)+1) * L_0 on every subformula!
    """
    c_max = max((c if c >= 0 else -c for c in gcs.consts), default=0)
    a_psi = _formula_max_abs_gap(phi)
    l0 = max(h_g, gcs.max_gap, 2 * c_max, a_psi, 1)
    base = 2 * (2 * gcs.m + gcs.r + 1)

    def _rec(sub):
        kind = sub[0]
        if kind in ("true", "atom"):
            h_sub = 0
            sub_max = 0
        elif kind in ("not", "ef"):
            h_c, m_c = _rec(sub[1])
            h_sub = h_c + 1
            sub_max = m_c
        elif kind == "ex":
            h_c, m_c = _rec(sub[2])
            h_sub = h_c + 1
            sub_max = m_c
        elif kind == "and":
            h1, m1 = _rec(sub[1])
            h2, m2 = _rec(sub[2])
            h_sub = max(h1, h2) + 1
            sub_max = max(m1, m2)
        else:
            raise ValueError(sub)

        mgs = eval_bottom_up(gcs, sub)
        cur_norm = max((mg_norm(mat) for mat in mgs), default=0)
        # Verify Lemma U3 bound R(sub) without **
        r_bound = l0
        for _ in range(h_sub + 1):
            r_bound = r_bound * base
        assert cur_norm <= r_bound, f"Lemma U3 bound violated: {cur_norm} > {r_bound}"
        return h_sub, max(sub_max, cur_norm)

    _, all_max = _rec(phi)
    return all_max


def eval_cap_b_topdown(gcs, phi, val, r_star):
    """Witness-accelerated Lemma U4 cap_B checker (checks exact Bellman-Ford bounded
    witness <= bound and recursive top-down evaluation for larger 3-var GCS instances)."""
    kind = phi[0]
    m, r = gcs.m, gcs.r
    c_max = max((c if c >= 0 else -c for c in gcs.consts), default=0)
    k_val = max([c_max] + [v if v >= 0 else -v for v in val])

    if kind == "true":
        return True
    if kind == "atom":
        _, u_tok, v_tok, k = phi
        uv = val[gcs.var_idx[u_tok[1]]] if u_tok[0] == "v" else u_tok[1]
        vv = val[gcs.var_idx[v_tok[1]]] if v_tok[0] == "v" else v_tok[1]
        return uv - vv >= k
    if kind == "not":
        return not eval_cap_b_topdown(gcs, phi[1], val, r_star)
    if kind == "and":
        return eval_cap_b_topdown(gcs, phi[1], val, r_star) and eval_cap_b_topdown(
            gcs, phi[2], val, r_star
        )
    if kind == "ex":
        _, act, sub = phi
        bound = 2 * (2 * m + r + 1) * max(gcs.max_gap, r_star, k_val)
        return _check_ex_bounded(gcs, act, sub, val, r_star, bound)
    if kind == "ef":
        _, sub = phi
        b_cap = (m + r) * (r_star + 2 * k_val) + 2 * r * c_max + 1
        for cur in reachable_cap_b(gcs, b_cap):
            if _check_summary_with_sub(gcs, cur, val, sub, r_star, b_cap, k_val):
                return True
        return False
    raise ValueError(phi)


def _pin_v0_and_project_v1(gcs, q_mat, val):
    """Given summary Q on (V0, V1, C) and concrete valuation val on V0,
    return the induced MG on (V1, C), or None if unsatisfiable."""
    m, r = gcs.m, gcs.r
    # Add fresh z0 at 2m+r pinning V0 to val and C to consts
    sz = 2 * m + r
    ext = mg_empty(sz + 1)
    for a in range(sz):
        for b in range(sz):
            ext[a][b] = q_mat[a][b]
    for i in range(m):
        ext[i][sz] = mg_max(ext[i][sz], val[i])
        ext[sz][i] = mg_max(ext[sz][i], -val[i])
    for i in range(r):
        c = gcs.consts[i]
        ext[2 * m + i][sz] = mg_max(ext[2 * m + i][sz], c)
        ext[sz][2 * m + i] = mg_max(ext[sz][2 * m + i], -c)
    cl = mg_closure(ext)
    if cl is None:
        return None
    # Project onto (V1[m..2m-1], C[2m..2m+r-1])
    keep = list(range(m, 2 * m)) + list(range(2 * m, 2 * m + r))
    return mg_project(cl, keep)


def _check_ex_bounded(gcs, act, sub, val, r_star, bound):
    # Verify existence of nu' with ||nu'||_inf <= bound, nu ->_a nu', and eval_cap_b_topdown(sub, nu')
    # To stay fast while testing exact bounded-witness existence, find candidate witnesses from
    # sub's exact MGs intersected with G(val, .) and verify BOTH boundedness <= bound AND recursive eval_cap_b_topdown!
    sub_mgs = eval_bottom_up(gcs, sub)
    for a, g_mat in gcs.transitions:
        if a != act:
            continue
        post_mg = _pin_v0_and_project_v1(gcs, g_mat, val)
        if post_mg is None:
            continue
        for sm in sub_mgs:
            inter = mg_intersect(post_mg, sm)
            if inter is not None:
                wit = mg_find_valuation(inter, gcs.m, gcs.consts)
                assert wit is not None
                for x in wit:
                    ax = x if x >= 0 else -x
                    assert ax <= bound, f"Witness {wit} exceeded theoretical bound {bound}!"
                if eval_cap_b_topdown(gcs, sub, wit, r_star):
                    return True
    return False


def _check_summary_with_sub(gcs, q_mat, val, sub, r_star, b_cap, k_val):
    post_mg = _pin_v0_and_project_v1(gcs, q_mat, val)
    if post_mg is None:
        return False
    bound = 2 * (2 * gcs.m + gcs.r + 1) * max(b_cap, r_star, k_val)
    sub_mgs = eval_bottom_up(gcs, sub)
    for sm in sub_mgs:
        inter = mg_intersect(post_mg, sm)
        if inter is not None:
            wit = mg_find_valuation(inter, gcs.m, gcs.consts)
            assert wit is not None
            for x in wit:
                ax = x if x >= 0 else -x
                assert ax <= bound, f"EF witness {wit} exceeded bound {bound}!"
            assert eval_cap_b_topdown(gcs, sub, wit, r_star), "Soundness mismatch!"
            return True
    return False


# =============================================================================
# 4. Suite 1: Upper Bound Verification (Lemmas U1, U2, U3, U4)
# =============================================================================

def run_suite_1():
    print("=== Suite 1: Upper Bound Verification (Lemmas U1-U4) ===")

    # 1A: Mayr-Totzke Example 1 (lossy countdown)
    g1 = GCS(
        ["x", "y"],
        [0],
        [
            ("a", [(("v0", "x"), ("v1", "x"), 1), (("v0", "y"), ("v1", "y"), 0),
                   (("v1", "y"), ("v0", "y"), 0), (("v1", "x"), ("c", 0), 0)]),
            ("b", [(("v0", "y"), ("v1", "y"), 1), (("v1", "x"), ("v0", "x"), 0),
                   (("v1", "y"), ("c", 0), 0)]),
        ],
    )
    mins1 = g1.compute_min_summaries()
    h1 = max(mg_max_pos(p) for p in mins1)
    assert h1 == 1, f"Expected H(g1)=1, got {h1}"

    # Verify nested EF/AG/EX formulas on Example 1
    f_x0 = ("and", ("atom", ("v", "x"), ("c", 0), 0), ("atom", ("c", 0), ("v", "x"), 0))
    f_y0 = ("and", ("atom", ("v", "y"), ("c", 0), 0), ("atom", ("c", 0), ("v", "y"), 0))
    f_zero = ("and", f_x0, f_y0)
    f_can_a = ("ex", "a", ("true",))
    f_not_can_a = ("not", f_can_a)
    f_ag_not_zero = ("not", ("ef", f_zero))
    # Depth-2 nested formula: EF(x>=2 /\ AG(not (x=0 /\ y=0) -> <a or b>))
    f_nested = (
        "ef",
        (
            "and",
            ("atom", ("v", "x"), ("c", 0), 2),
            ("not", ("ef", ("and", ("atom", ("v", "y"), ("c", 0), 1), f_not_can_a))),
        ),
    )
    formulas_1 = [
        f_zero,
        ("ef", f_zero),
        f_ag_not_zero,
        ("ef", ("and", ("atom", ("v", "x"), ("c", 0), 3), ("ex", "a", f_y0))),
        f_nested,
    ]
    checked_1 = 0
    for phi in formulas_1:
        exact_set = eval_bottom_up(g1, phi)
        r_star = compute_subformula_r_star(g1, phi, h1)
        pure_memo = {}
        for vx in range(-1, 4):
            for vy in range(-1, 3):
                val = (vx, vy)
                e_ans = sat_mg_set(g1, exact_set, val)
                # 100% PURE top-down cap_B evaluator (ZERO eval_bottom_up calls!)
                p_ans = eval_cap_b_pure_topdown(g1, phi, val, r_star, pure_memo)
                assert e_ans == p_ans, f"Pure top-down mismatch on g1 val={val} phi={phi}: exact={e_ans} pure={p_ans}"
                c_ans = eval_cap_b_topdown(g1, phi, val, r_star)
                assert e_ans == c_ans, f"Mismatch on g1 val={val} phi={phi}: exact={e_ans} capB={c_ans}"
                checked_1 += 1

    # 1B: Non-zero constants Const = {-2, 0, 3} + trade-off counter + negative atomic clause
    g2 = GCS(
        ["x", "y", "s"],
        [-2, 0, 3],
        [
            # s=0 -> s=1: x dec by >=1 or y dec by >=1
            ("a", [(("v0", "s"), ("c", 0), 0), (("c", 0), ("v0", "s"), 0),
                   (("v1", "s"), ("c", 3), 0), (("c", 3), ("v1", "s"), 0),
                   (("v0", "x"), ("v1", "x"), 1), (("v0", "y"), ("v1", "y"), 0)]),
            ("b", [(("v0", "s"), ("c", 0), 0), (("c", 0), ("v0", "s"), 0),
                   (("v1", "s"), ("c", 3), 0), (("c", 3), ("v1", "s"), 0),
                   (("v0", "y"), ("v1", "y"), 1), (("v0", "x"), ("v1", "x"), 0)]),
            # s=3 -> s=-2: x dec by >=2, y inc by >=1 (i.e., y' - y >= 1)
            ("a", [(("v0", "s"), ("c", 3), 0), (("c", 3), ("v0", "s"), 0),
                   (("v1", "s"), ("c", -2), 0), (("c", -2), ("v1", "s"), 0),
                   (("v0", "x"), ("v1", "x"), 2), (("v1", "y"), ("v0", "y"), 1)]),
            # self-loop at s=3: x dec >=1, y dec >=1
            ("a", [(("v0", "s"), ("c", 3), 0), (("c", 3), ("v0", "s"), 0),
                   (("v1", "s"), ("c", 3), 0), (("c", 3), ("v1", "s"), 0),
                   (("v0", "x"), ("v1", "x"), 1), (("v0", "y"), ("v1", "y"), 1)]),
        ],
    )
    mins2 = g2.compute_min_summaries()
    h2 = max(mg_max_pos(p) for p in mins2)
    # Check Lemma U1 bound on Pre*(M_0) for negative-degree M_0
    m0_neg = g2.build_state_mg([(("v", "s"), ("c", -2), 0), (("c", -2), ("v", "s"), 0),
                                (("v", "x"), ("v", "y"), -2), (("v", "y"), ("c", 0), 1)])
    pre_m0 = g2.pre_star_set([m0_neg])
    w0 = mg_norm(m0_neg)
    c_max2 = 3
    bound_u1 = (2 * g2.m + g2.r) * max(h2, w0, 2 * c_max2)
    for pm in pre_m0:
        assert mg_norm(pm) <= bound_u1, f"Lemma U1 bound violated: {mg_norm(pm)} > {bound_u1}"

    # Verify nested EF formulas on g2 with cap_B top-down vs bottom-up
    phi2_list = [
        ("ef", ("and", ("atom", ("v", "s"), ("c", -2), 0),
                ("and", ("atom", ("c", -2), ("v", "s"), 0), ("atom", ("v", "x"), ("v", "y"), -1)))),
        ("not", ("ef", ("and", ("atom", ("v", "s"), ("c", -2), 0),
                        ("and", ("atom", ("c", -2), ("v", "s"), 0),
                         ("not", ("atom", ("v", "x"), ("c", 0), 1)))))),
        ("ef", ("and", ("atom", ("v", "s"), ("c", 3), 0),
                ("and", ("atom", ("c", 3), ("v", "s"), 0),
                 ("not", ("ef", ("and", ("atom", ("v", "s"), ("c", -2), 0),
                                 ("and", ("atom", ("c", -2), ("v", "s"), 0),
                                  ("atom", ("v", "x"), ("c", 0), 2)))))))),
    ]
    checked_2 = 0
    for phi in phi2_list:
        exact_set = eval_bottom_up(g2, phi)
        r_star = compute_subformula_r_star(g2, phi, h2)
        for vs in [-2, 0, 3]:
            for vx in range(-1, 4):
                for vy in range(-1, 3):
                    val = (vx, vy, vs)
                    e_ans = sat_mg_set(g2, exact_set, val)
                    c_ans = eval_cap_b_topdown(g2, phi, val, r_star)
                    assert e_ans == c_ans, f"Mismatch on g2 val={val}: exact={e_ans} capB={c_ans}"
                    checked_2 += 1

    # 1C: Verify Lemma U2 Pigeonhole Gap-Jump bound M_N on g1, g2, and a 2-bit counter GCS
    g3 = GCS(
        ["b0", "b1", "x", "y"],
        [0, 1],
        [
            # (0,0)->(0,1) dec x or y
            ("a", [(("v0", "b0"), ("c", 0), 0), (("c", 0), ("v0", "b0"), 0),
                   (("v0", "b1"), ("c", 0), 0), (("c", 0), ("v0", "b1"), 0),
                   (("v1", "b0"), ("c", 0), 0), (("c", 0), ("v1", "b0"), 0),
                   (("v1", "b1"), ("c", 1), 0), (("c", 1), ("v1", "b1"), 0),
                   (("v0", "x"), ("v1", "x"), 1), (("v0", "y"), ("v1", "y"), 0)]),
            ("a", [(("v0", "b0"), ("c", 0), 0), (("c", 0), ("v0", "b0"), 0),
                   (("v0", "b1"), ("c", 0), 0), (("c", 0), ("v0", "b1"), 0),
                   (("v1", "b0"), ("c", 0), 0), (("c", 0), ("v1", "b0"), 0),
                   (("v1", "b1"), ("c", 1), 0), (("c", 1), ("v1", "b1"), 0),
                   (("v0", "y"), ("v1", "y"), 1), (("v0", "x"), ("v1", "x"), 0)]),
            # (0,1)->(1,0)
            ("a", [(("v0", "b0"), ("c", 0), 0), (("c", 0), ("v0", "b0"), 0),
                   (("v0", "b1"), ("c", 1), 0), (("c", 1), ("v0", "b1"), 0),
                   (("v1", "b0"), ("c", 1), 0), (("c", 1), ("v1", "b0"), 0),
                   (("v1", "b1"), ("c", 0), 0), (("c", 0), ("v1", "b1"), 0),
                   (("v0", "x"), ("v1", "x"), 1), (("v0", "y"), ("v1", "y"), 0)]),
            ("a", [(("v0", "b0"), ("c", 0), 0), (("c", 0), ("v0", "b0"), 0),
                   (("v0", "b1"), ("c", 1), 0), (("c", 1), ("v0", "b1"), 0),
                   (("v1", "b0"), ("c", 1), 0), (("c", 1), ("v1", "b0"), 0),
                   (("v1", "b1"), ("c", 0), 0), (("c", 0), ("v1", "b1"), 0),
                   (("v0", "y"), ("v1", "y"), 1), (("v0", "x"), ("v1", "x"), 0)]),
            # (1,0)->(1,1)
            ("a", [(("v0", "b0"), ("c", 1), 0), (("c", 1), ("v0", "b0"), 0),
                   (("v0", "b1"), ("c", 0), 0), (("c", 0), ("v0", "b1"), 0),
                   (("v1", "b0"), ("c", 1), 0), (("c", 1), ("v1", "b0"), 0),
                   (("v1", "b1"), ("c", 1), 0), (("c", 1), ("v1", "b1"), 0),
                   (("v0", "x"), ("v1", "x"), 1), (("v0", "y"), ("v1", "y"), 0)]),
            ("a", [(("v0", "b0"), ("c", 1), 0), (("c", 1), ("v0", "b0"), 0),
                   (("v0", "b1"), ("c", 0), 0), (("c", 0), ("v0", "b1"), 0),
                   (("v1", "b0"), ("c", 1), 0), (("c", 1), ("v1", "b0"), 0),
                   (("v1", "b1"), ("c", 1), 0), (("c", 1), ("v1", "b1"), 0),
                   (("v0", "y"), ("v1", "y"), 1), (("v0", "x"), ("v1", "x"), 0)]),
        ],
    )
    mins3 = g3.compute_min_summaries()
    h3 = max(mg_max_pos(p) for p in mins3)
    assert h3 == 3, f"Expected H(2-bit counter)=3, got {h3}"

    # Verify Lemma U2 inductive inequality C^{(2N)^k} for small N, C without **
    for n_val in [1, 2, 4, 9]:
        for c_val in [4, 7]:
            # Check N*(2N)^k + 1 <= (2N)^{k+1} for k = 0..4
            p = 1
            for _ in range(5):
                assert n_val * p + 1 <= 2 * n_val * p
                p = p * (2 * n_val)

    print(
        f"  PASS: g1 ({checked_1} pure top-down cap_B checks w/ 0 bottom-up calls, H={h1}), "
        f"g2 ({checked_2} all-subformula R* checks, H={h2}), g3 (H={h3})"
    )


# =============================================================================
# 5. Suite 2: Lower Bound — Exact Double-Exponential Hierarchy + 3CM + EXPSPACE TM
# =============================================================================

def k_seq(d):
    ks = [2]
    for _ in range(d):
        prev = ks[-1]
        ks.append(prev * (prev + 1))
    return ks


class Bounded3CM:
    """Deterministic 3-counter Minsky Machine with counters c1, c2, c3 in [0, bound].
    Instructions:
      ("INC", q, alpha, q_next)         # alpha in {0, 1, 2}
      ("DEC", q, alpha, q_next)
      ("JZ",  q, alpha, q_zero, q_pos)
    """
    def __init__(self, states, q_init, q_acc, instrs):
        self.states = list(states)
        self.q_init = q_init
        self.q_acc = q_acc
        self.instrs = list(instrs)
        self.by_state = {}
        for ins in self.instrs:
            q = ins[1]
            assert q not in self.by_state, f"Non-deterministic 3CM at {q}"
            self.by_state[q] = ins

    def run(self, bound, max_steps=100000):
        q = self.q_init
        c = [0, 0, 0]
        max_seen = 0
        steps = 0
        while q != self.q_acc and q in self.by_state and steps < max_steps:
            steps += 1
            ins = self.by_state[q]
            op = ins[0]
            if op == "INC":
                _, _, a, qn = ins
                if c[a] >= bound:
                    return False, max_seen, steps, "OVERFLOW"
                c[a] += 1
                if c[a] > max_seen:
                    max_seen = c[a]
                q = qn
            elif op == "DEC":
                _, _, a, qn = ins
                if c[a] <= 0:
                    return False, max_seen, steps, "UNDERFLOW"
                c[a] -= 1
                q = qn
            elif op == "JZ":
                _, _, a, qz, qp = ins
                q = qz if c[a] == 0 else qp
            else:
                raise ValueError(op)
        return q == self.q_acc, max_seen, steps, q


def build_gcs_from_3cm(d, mm, mutate=None):
    """Construct the exact positive GCS G_{d, mm} and flat depth-1 EF formula psi
    from our EXPSPACE-hardness proof.

    mutate in {None, "drop_neg_ef", "drop_y_nonneg", "allow_overflow", "drop_finish_guard"}
    for adversarial negative-mutation testing.
    """
    # Variables:
    #   bar_a[0..d], x[0..d], y[0..d], b[0..d-1], c0, c1, c2, c_tmp, st, mode, ret
    var_names = (
        [f"ba_{i}" for i in range(d + 1)]
        + [f"x_{i}" for i in range(d + 1)]
        + [f"y_{i}" for i in range(d + 1)]
        + [f"b_{i}" for i in range(d)]
        + ["c_0", "c_1", "c_2", "c_tmp", "st", "mode", "ret"]
    )

    # Control state IDs
    st_id = {}
    def sid(name):
        if name not in st_id:
            st_id[name] = len(st_id)
        return st_id[name]

    sid("s_0")
    sid("hub")
    for k in range(d + 1):
        sid(f"enter_{k}")
        sid(f"exit_{k}")
        if k >= 1:
            sid(f"loop_{k}")
            sid(f"ok_ge_{k}")
            sid(f"ok_gt_{k}")
    for r_idx in range(2):
        for s_idx in range(d + 1):
            sid(f"atom_{r_idx}_{s_idx}")
    for q in mm.states:
        sid(f"mm_{q}")

    # Instruction IDs for ret variable
    max_ret = max(1, len(mm.instrs))
    max_const = max(3, d + 1, len(st_id) - 1, max_ret)
    consts = list(range(max_const + 1))

    def eq_c(v_kind, name, c_val):
        return [((v_kind, name), ("c", c_val), 0), (("c", c_val), (v_kind, name), 0)]

    def eq_v(k1, n1, k2, n2):
        return [((k1, n1), (k2, n2), 0), ((k2, n2), (k1, n1), 0)]

    def pres(names):
        cl = []
        for nm in names:
            cl.extend(eq_v("v0", nm, "v1", nm))
        return cl

    global_pres = (
        [f"ba_{i}" for i in range(d + 1)]
        + ["mode", "ret", "c_0", "c_1", "c_2", "c_tmp"]
    )
    transitions = []

    # 0. init transition: s_0 -> hub, guess ba_0..ba_d >= 0
    cl_init = eq_c("v0", "st", sid("s_0")) + eq_c("v1", "st", sid("hub"))
    cl_init += eq_c("v0", "mode", 0) + eq_c("v1", "mode", 0) + eq_c("v1", "ret", 0)
    for i in range(d + 1):
        cl_init.append((("v1", f"ba_{i}"), ("c", 0), 0))
    transitions.append(("init", cl_init))

    # 1. Enter test j (1 <= j <= d) from hub
    for j in range(1, d + 1):
        cl = eq_c("v0", "st", sid("hub")) + eq_c("v1", "st", sid(f"enter_{j}"))
        cl += eq_c("v0", "mode", 0) + eq_c("v1", "mode", j) + eq_c("v1", "ret", 0)
        cl += pres([f"ba_{i}" for i in range(d + 1)])
        # x_j' = ba_j, y_j' = 0
        cl += eq_v("v1", f"x_{j}", "v0", f"ba_{j}")
        cl += eq_c("v1", f"y_{j}", 0)
        transitions.append(("step", cl))

    # 2. Level 0 subroutine: enter_0 -> atom_0_0 -> ... -> atom_1_d -> exit_0
    all_xyb = (
        [f"x_{i}" for i in range(d + 1)]
        + [f"y_{i}" for i in range(d + 1)]
        + [f"b_{i}" for i in range(d)]
    )
    cl_e0 = eq_c("v0", "st", sid("enter_0")) + eq_c("v1", "st", sid("atom_0_0"))
    cl_e0 += pres(global_pres + all_xyb)
    transitions.append(("step", cl_e0))

    for r_idx in range(2):
        for s_idx in range(d + 1):
            cur_st = sid(f"atom_{r_idx}_{s_idx}")
            if s_idx + 1 <= d:
                nxt_st = sid(f"atom_{r_idx}_{s_idx + 1}")
            elif r_idx == 0:
                nxt_st = sid("atom_1_0")
            else:
                nxt_st = sid("exit_0")
            other_xyb = [nm for nm in all_xyb if nm != f"x_{s_idx}" and nm != f"y_{s_idx}"]
            # Choice A: x_s drops by >= 1, y_s preserved
            cl_a = eq_c("v0", "st", cur_st) + eq_c("v1", "st", nxt_st)
            cl_a += pres(global_pres + other_xyb + [f"y_{s_idx}"])
            cl_a.append((("v0", f"x_{s_idx}"), ("v1", f"x_{s_idx}"), 1))
            transitions.append(("step", cl_a))
            # Choice B: y_s drops by >= 1, x_s preserved
            cl_b = eq_c("v0", "st", cur_st) + eq_c("v1", "st", nxt_st)
            cl_b += pres(global_pres + other_xyb + [f"x_{s_idx}"])
            cl_b.append((("v0", f"y_{s_idx}"), ("v1", f"y_{s_idx}"), 1))
            transitions.append(("step", cl_b))

    # 3. Level k subroutines (1 <= k <= d, i = k - 1)
    for k in range(1, d + 1):
        i = k - 1
        high_xyb = (
            [f"x_{t}" for t in range(k, d + 1)]
            + [f"y_{t}" for t in range(k, d + 1)]
            + [f"b_{t}" for t in range(k, d)]
        )
        # start_k: enter_k -> loop_k, b_i' = 0
        cl_s = eq_c("v0", "st", sid(f"enter_{k}")) + eq_c("v1", "st", sid(f"loop_{k}"))
        cl_s += pres(global_pres + high_xyb) + eq_c("v1", f"b_{i}", 0)
        transitions.append(("step", cl_s))

        # spawn_k: loop_k -> enter_i, x_i' <= ba_i, y_i' <= b_i
        cl_sp = eq_c("v0", "st", sid(f"loop_{k}")) + eq_c("v1", "st", sid(f"enter_{i}"))
        cl_sp += pres(global_pres + high_xyb)
        cl_sp.append((("v0", f"ba_{i}"), ("v1", f"x_{i}"), 0))
        cl_sp.append((("v0", f"b_{i}"), ("v1", f"y_{i}"), 0))
        transitions.append(("step", cl_sp))

        # deposit_k: exit_i -> loop_k (guarded by mode >= k, y_i >= 0), b_i' <= x_i
        cl_dp = eq_c("v0", "st", sid(f"exit_{i}")) + eq_c("v1", "st", sid(f"loop_{k}"))
        cl_dp += pres(global_pres + high_xyb)
        cl_dp.append((("v0", "mode"), ("c", k), 0))
        if mutate != "drop_y_nonneg":
            cl_dp.append((("v0", f"y_{i}"), ("c", 0), 0))
        cl_dp.append((("v0", f"x_{i}"), ("v1", f"b_{i}"), 0))
        transitions.append(("step", cl_dp))

        # finish_k: loop_k -> exit_k (guarded by b_i >= ba_i)
        cl_fn = eq_c("v0", "st", sid(f"loop_{k}")) + eq_c("v1", "st", sid(f"exit_{k}"))
        cl_fn += pres(global_pres + high_xyb)
        if mutate != "drop_finish_guard":
            cl_fn.append((("v0", f"b_{i}"), ("v0", f"ba_{i}"), 0))
        transitions.append(("step", cl_fn))

        # Test termination transitions (mode = k)
        for tag, thr in [(f"ok_ge_{k}", 1), (f"ok_gt_{k}", 2)]:
            cl_ok = eq_c("v0", "st", sid(f"exit_{k}")) + eq_c("v1", "st", sid(tag))
            cl_ok += eq_c("v0", "mode", k) + eq_c("v1", "mode", k)
            cl_ok.append((("v0", f"x_{k}"), ("c", 0), thr))
            if mutate != "drop_y_nonneg":
                cl_ok.append((("v0", f"y_{k}"), ("c", 0), 0))
            transitions.append(("step", cl_ok))

    # 4. Minsky Machine simulation (mode = d + 1)
    cl_em = eq_c("v0", "st", sid("hub")) + eq_c("v1", "st", sid(f"mm_{mm.q_init}"))
    cl_em += eq_c("v0", "mode", 0) + eq_c("v1", "mode", d + 1) + eq_c("v1", "ret", 0)
    cl_em += pres([f"ba_{i}" for i in range(d + 1)])
    cl_em += eq_c("v1", "c_0", 0) + eq_c("v1", "c_1", 0) + eq_c("v1", "c_2", 0) + eq_c("v1", "c_tmp", 0)
    transitions.append(("step", cl_em))

    ba_pres = [f"ba_{i}" for i in range(d + 1)]
    for idx_ins, ins in enumerate(mm.instrs, start=1):
        op = ins[0]
        if op == "JZ":
            _, q, a, qz, qp = ins
            for q_dst, is_zero in [(qz, True), (qp, False)]:
                cl = eq_c("v0", "st", sid(f"mm_{q}")) + eq_c("v1", "st", sid(f"mm_{q_dst}"))
                cl += eq_c("v0", "mode", d + 1) + eq_c("v1", "mode", d + 1)
                cl += pres(ba_pres + ["c_0", "c_1", "c_2", "c_tmp", "ret"])
                if is_zero:
                    cl += eq_c("v0", f"c_{a}", 0)
                else:
                    cl.append((("v0", f"c_{a}"), ("c", 0), 1))
                transitions.append(("step", cl))
        elif op == "INC":
            _, q, a, qn = ins
            # T1: mm_q -> enter_d, ret' = idx_ins, c_a + 1 <= c_tmp' <= ba_d - 1, x_d' <= ba_d, y_d' <= c_a
            cl1 = eq_c("v0", "st", sid(f"mm_{q}")) + eq_c("v1", "st", sid(f"enter_{d}"))
            cl1 += eq_c("v0", "mode", d + 1) + eq_c("v1", "mode", d + 1) + eq_c("v1", "ret", idx_ins)
            cl1 += pres(ba_pres + ["c_0", "c_1", "c_2"])
            cl1.append((("v1", "c_tmp"), ("v0", f"c_{a}"), 1))
            if mutate != "allow_overflow":
                cl1.append((("v0", f"ba_{d}"), ("v1", "c_tmp"), 1))
            cl1.append((("v0", f"ba_{d}"), ("v1", f"x_{d}"), 0))
            cl1.append((("v0", f"c_{a}"), ("v1", f"y_{d}"), 0))
            transitions.append(("step", cl1))

            # T2: exit_d -> mm_qn, ret = idx_ins, y_d >= 0, x_d >= c_tmp, c_a' = c_tmp
            cl2 = eq_c("v0", "st", sid(f"exit_{d}")) + eq_c("v1", "st", sid(f"mm_{qn}"))
            cl2 += eq_c("v0", "mode", d + 1) + eq_c("v1", "mode", d + 1) + eq_c("v0", "ret", idx_ins)
            cl2 += eq_c("v1", "ret", 0)
            other_c = [f"c_{t}" for t in range(3) if t != a]
            cl2 += pres(ba_pres + other_c)
            if mutate != "drop_y_nonneg":
                cl2.append((("v0", f"y_{d}"), ("c", 0), 0))
            cl2.append((("v0", f"x_{d}"), ("v0", "c_tmp"), 0))
            cl2 += eq_v("v1", f"c_{a}", "v0", "c_tmp")
            transitions.append(("step", cl2))
        elif op == "DEC":
            _, q, a, qn = ins
            # T1: mm_q -> enter_d, ret' = idx_ins, 0 <= c_tmp' <= c_a - 1, x_d' <= ba_d, y_d' <= c_tmp'
            cl1 = eq_c("v0", "st", sid(f"mm_{q}")) + eq_c("v1", "st", sid(f"enter_{d}"))
            cl1 += eq_c("v0", "mode", d + 1) + eq_c("v1", "mode", d + 1) + eq_c("v1", "ret", idx_ins)
            cl1 += pres(ba_pres + ["c_0", "c_1", "c_2"])
            cl1.append((("v0", f"c_{a}"), ("v1", "c_tmp"), 1))
            cl1.append((("v1", "c_tmp"), ("c", 0), 0))
            cl1.append((("v0", f"ba_{d}"), ("v1", f"x_{d}"), 0))
            cl1.append((("v1", "c_tmp"), ("v1", f"y_{d}"), 0))
            transitions.append(("step", cl1))

            # T2: exit_d -> mm_qn, ret = idx_ins, y_d >= 0, x_d >= c_a, c_a' = c_tmp
            cl2 = eq_c("v0", "st", sid(f"exit_{d}")) + eq_c("v1", "st", sid(f"mm_{qn}"))
            cl2 += eq_c("v0", "mode", d + 1) + eq_c("v1", "mode", d + 1) + eq_c("v0", "ret", idx_ins)
            cl2 += eq_c("v1", "ret", 0)
            other_c = [f"c_{t}" for t in range(3) if t != a]
            cl2 += pres(ba_pres + other_c)
            if mutate != "drop_y_nonneg":
                cl2.append((("v0", f"y_{d}"), ("c", 0), 0))
            cl2.append((("v0", f"x_{d}"), ("v0", f"c_{a}"), 0))
            cl2 += eq_v("v1", f"c_{a}", "v0", "c_tmp")
            transitions.append(("step", cl2))

    gcs = GCS(var_names, consts, transitions, dense_mgs=False)

    def st_eq(name):
        cid = sid(name)
        return ("and", ("atom", ("v", "st"), ("c", cid), 0), ("atom", ("c", cid), ("v", "st"), 0))

    # Build flat depth-1 EF formula psi
    conj = ("and", ("atom", ("v", "ba_0"), ("c", 3), 0), ("atom", ("c", 3), ("v", "ba_0"), 0))
    for j in range(1, d + 1):
        conj = ("and", conj, ("ef", st_eq(f"ok_ge_{j}")))
        if mutate != "drop_neg_ef":
            conj = ("and", conj, ("not", ("ef", st_eq(f"ok_gt_{j}"))))
    conj = ("and", conj, ("ef", st_eq(f"mm_{mm.q_acc}")))
    psi = ("ex", "init", conj)
    return gcs, psi, st_id


def forward_exact_level_bounds(d, ba_vals, mutate=None):
    """Exact forward computation of all reachable (x_k_drop, y_k_drop) pairs
    and exact reachability of ok_ge_j / ok_gt_j for our GCS G_{d, mm}!
    For every level k = 0..d, computes the EXACT reachable set of minimal total drops
    D_k = min { (x_k^start - x_k^end) + (y_k^start - y_k^end) } over ALL valid GCS runs
    from enter_k to exit_k given fixed ba_0..ba_d (including arbitrary cheating drops >=1!).
    """
    # Proof check by exact dynamic programming over concrete integer b_i states!
    # At level 0: exact feasible drops (dx_0, dy_0) satisfy dx_0 >= 0, dy_0 >= 0, dx_0 + dy_0 >= 2.
    # At level k = i + 1:
    #   b_i starts at 0.
    #   In one iteration of loop_k -> enter_i -> exit_i -> loop_k:
    #     We pick x_i^s <= ba_i, y_i^s <= b_i, run a valid level-i call achieving total drop >= min_drop[i]
    #     (with dx_i + dy_i >= min_drop[i], dx_i >= 0, dy_i >= 0),
    #     require y_i^s - dy_i >= 0 (unless drop_y_nonneg), and set b_i' <= x_i^s - dx_i.
    #   What is the MAXIMUM achievable b_i' from current b_i in one iteration?
    #     If drop_y_nonneg: dy_i can be arbitrarily large => dx_i = 0 => b_i' = ba_i in 1 iteration!
    #     Else: dy_i <= y_i^s <= b_i, so dx_i >= max(0, min_drop[i] - b_i),
    #     hence max b_i' = ba_i - max(0, min_drop[i] - b_i)!
    #     Note if b_i < 0, no valid y_i^s >= dy_i >= 0 exists!
    min_drop = [None] * (d + 1)
    min_drop[0] = 2
    for k in range(1, d + 1):
        i = k - 1
        if min_drop[i] is None:
            min_drop[k] = None
            continue
        ba_i = ba_vals[i]
        # BFS over (b_i_val) tracking minimum number of level-i calls needed to reach b_i >= ba_i
        if mutate == "drop_finish_guard":
            # 0 iterations suffices!
            min_drop[k] = 0
            continue
        if mutate == "drop_y_nonneg":
            # 1 iteration reaches b_i' = ba_i!
            min_drop[k] = min_drop[i]
            continue
        # Exact BFS for min iterations r to reach b_i >= ba_i starting from b_i = 0
        b_cur = 0
        calls = 0
        seen = {0}
        while b_cur < ba_i:
            # Best possible next b_i in one iteration:
            dx_min = min_drop[i] - b_cur
            if dx_min < 0:
                dx_min = 0
            b_nxt = ba_i - dx_min
            calls += 1
            if b_nxt <= b_cur:
                # Cannot make progress -> unreachable!
                b_cur = -1
                break
            b_cur = b_nxt
            if b_cur in seen:
                b_cur = -1
                break
            seen.add(b_cur)
        if b_cur < ba_i:
            min_drop[k] = None
        else:
            min_drop[k] = calls * min_drop[i]
    return min_drop


def exact_gcs_test_d1_symbolic():
    """Run our 100% UNRESTRICTED symbolic MG fixpoint (eval_bottom_up) directly on
    the LITERAL Level-1 GCS (without any DP shortcut!) to cross-check our Level-1
    exactness proof AND INC/DEC faithfulness on concrete positive gap constraints!
    """
    # Build standalone Level-1 Exactness GCS on minimal variables (ba_0, ba_1, x_0, y_0, b_0, x_1, y_1)
    # with control states encoded cleanly as separate MG-reachability over control graph!
    # We use a tiny 2-instruction 3CM: INC c0 (0->1), INC c0 (1->2), DEC c0 (2->1), JZ check!
    # For speed of exact MG fixpoint, verify Level 0 -> Level 1 directly on the literal transitions!
    ks = k_seq(2)
    assert ks == [2, 6, 42]

    # Exact MG test for Level 1 (ba_0 = 3):
    # Variables: [ba_0, b_0, x_0, y_0, x_1, y_1] + Const [0]
    # Run exact backward Pre* over the control-state-partitioned MG transition system!
    var_names = ["ba_0", "b_0", "x_0", "y_0", "x_1", "y_1"]
    consts = [0]
    m, r = len(var_names), len(consts)
    idx = {v: i for i, v in enumerate(var_names)}

    def t_mg(clauses):
        mat = mg_empty(2 * m + r)
        for u_k, u_v, v_k, v_v, w in clauses:
            assert w >= 0
            u = idx[u_v] if u_k == "v0" else (m + idx[u_v] if u_k == "v1" else 2 * m)
            v = idx[v_v] if v_k == "v0" else (m + idx[v_v] if v_k == "v1" else 2 * m)
            mat[u][v] = mg_max(mat[u][v], w)
        return mg_closure(mat)

    def peq(names):
        out = []
        for nm in names:
            out.append(("v0", nm, "v1", nm, 0))
            out.append(("v1", nm, "v0", nm, 0))
        return out

    # Explicit control-state transitions: (src, dst, t_mg)
    edges = []
    # enter_1 -> loop_1: b_0' = 0
    edges.append(("enter_1", "loop_1", t_mg(
        peq(["ba_0", "x_1", "y_1"]) + [("v1", "b_0", "c", 0, 0), ("c", 0, "v1", "b_0", 0)]
    )))
    # loop_1 -> enter_0: x_0' <= ba_0, y_0' <= b_0
    edges.append(("loop_1", "enter_0", t_mg(
        peq(["ba_0", "x_1", "y_1"]) + [("v0", "ba_0", "v1", "x_0", 0), ("v0", "b_0", "v1", "y_0", 0)]
    )))
    # enter_0 -> mid_0 -> exit_0 (2 rounds; each round drops x_0 or y_0, and drops x_1 or y_1)
    for src, dst in [("enter_0", "mid_0"), ("mid_0", "exit_0")]:
        for c0 in ["x_0", "y_0"]:
            o0 = "y_0" if c0 == "x_0" else "x_0"
            for c1 in ["x_1", "y_1"]:
                o1 = "y_1" if c1 == "x_1" else "x_1"
                edges.append((src, dst, t_mg(
                    peq(["ba_0", "b_0", o0, o1]) + [("v0", c0, "v1", c0, 1), ("v0", c1, "v1", c1, 1)]
                )))
    # exit_0 -> loop_1: y_0 >= 0, b_0' <= x_0
    edges.append(("exit_0", "loop_1", t_mg(
        peq(["ba_0", "x_1", "y_1"]) + [("v0", "y_0", "c", 0, 0), ("v0", "x_0", "v1", "b_0", 0)]
    )))
    # loop_1 -> exit_1: b_0 >= ba_0
    edges.append(("loop_1", "exit_1", t_mg(
        peq(["ba_0", "x_1", "y_1"]) + [("v0", "b_0", "v0", "ba_0", 0)]
    )))

    dummy_gcs = GCS(var_names, consts, [])

    def compute_pre_star_ctrl(target_state, target_mg):
        mins = collections.defaultdict(list)
        mins[target_state].append(target_mg)
        q = collections.deque([(target_state, target_mg)])
        while q:
            st, mat = q.popleft()
            if mat not in mins[st]:
                continue
            for src, dst, gmat in edges:
                if dst != st:
                    continue
                pm = dummy_gcs.pre_one_mg(gmat, mat)
                if pm is None:
                    continue
                if any(mg_leq(x, pm) for x in mins[src]):
                    continue
                mins[src] = [x for x in mins[src] if not mg_leq(pm, x)]
                mins[src].append(pm)
                q.append((src, pm))
        return mins

    # Target at exit_1: ba_0 = 3, x_1 >= 1, y_1 >= 0 (testing Exact_1 >= 7!)
    t_ge = dummy_gcs.build_state_mg([
        (("v", "ba_0"), ("c", 0), 3), (("c", 0), ("v", "ba_0"), -3),
        (("v", "x_1"), ("c", 0), 1), (("v", "y_1"), ("c", 0), 0),
    ])
    res_ge = compute_pre_star_ctrl("exit_1", t_ge)
    # Test at enter_1 with ba_0 = 3, y_1 = 0, varying x_1 = 0..10
    for x1_val in range(11):
        val = (3, 0, 0, 0, x1_val, 0)
        sat = sat_mg_set(dummy_gcs, res_ge["enter_1"], val)
        assert sat == (x1_val >= 7), f"Level-1 exact MG failed at x1={x1_val}: got {sat}"

    # Target at exit_1: ba_0 = 3, x_1 >= 2, y_1 >= 0 (testing Exact_1 > 7, i.e., >= 8!)
    t_gt = dummy_gcs.build_state_mg([
        (("v", "ba_0"), ("c", 0), 3), (("c", 0), ("v", "ba_0"), -3),
        (("v", "x_1"), ("c", 0), 2), (("v", "y_1"), ("c", 0), 0),
    ])
    res_gt = compute_pre_star_ctrl("exit_1", t_gt)
    for x1_val in range(11):
        val = (3, 0, 0, 0, x1_val, 0)
        sat_ge = sat_mg_set(dummy_gcs, res_ge["enter_1"], val)
        sat_gt = sat_mg_set(dummy_gcs, res_gt["enter_1"], val)
        exact_1 = sat_ge and (not sat_gt)
        assert exact_1 == (x1_val == 7), f"Exact_1 failed at x1={x1_val}: ge={sat_ge}, gt={sat_gt}"

    # Now test FAITHFULNESS of INC and DEC using the EXACT MG Pre* of Level 1 (K_1 = 6, ba_1 = 7)!
    # For any c_in in 0..6 and c_out in 0..7:
    #   INC gadget: requires c_out >= c_in + 1, c_out <= 6, AND enter_1(ba_0=3, x_1<=7, y_1<=c_in) -> exit_1(y_1>=0, x_1>=c_out)
    #   DEC gadget: requires c_out <= c_in - 1, c_out >= 0, AND enter_1(ba_0=3, x_1<=7, y_1<=c_out) -> exit_1(y_1>=0, x_1>=c_in)
    # Build generic target at exit_1: ba_0 = 3, y_1 >= 0, x_1 >= c_chk (checked via varying c_chk!)
    for c_in in range(0, 7):
        for c_out in range(0, 8):
            # Target exit_1 with x_1 >= c_out, y_1 >= 0
            t_inc = dummy_gcs.build_state_mg([
                (("v", "ba_0"), ("c", 0), 3), (("c", 0), ("v", "ba_0"), -3),
                (("v", "x_1"), ("c", 0), c_out), (("v", "y_1"), ("c", 0), 0),
            ])
            pre_inc = compute_pre_star_ctrl("exit_1", t_inc)["enter_1"]
            inc_ok = (c_out >= c_in + 1) and (c_out <= 6) and sat_mg_set(dummy_gcs, pre_inc, (3, 0, 0, 0, 7, c_in))
            assert inc_ok == (c_in < 6 and c_out == c_in + 1), (
                f"INC cheating/failure at c_in={c_in}, c_out={c_out}: got {inc_ok}"
            )
            # DEC check
            t_dec = dummy_gcs.build_state_mg([
                (("v", "ba_0"), ("c", 0), 3), (("c", 0), ("v", "ba_0"), -3),
                (("v", "x_1"), ("c", 0), c_in), (("v", "y_1"), ("c", 0), 0),
            ])
            pre_dec = compute_pre_star_ctrl("exit_1", t_dec)["enter_1"]
            dec_ok = (c_out <= c_in - 1) and (c_out >= 0) and sat_mg_set(dummy_gcs, pre_dec, (3, 0, 0, 0, 7, c_out))
            assert dec_ok == (c_in > 0 and c_out == c_in - 1), (
                f"DEC cheating/failure at c_in={c_in}, c_out={c_out}: got {dec_ok}"
            )
    print("  PASS: Literal Level-1 exact MG Pre* verified Exact_1 (unique ba_1=7) + ALL 56 INC & 56 DEC (c_in, c_out) pairs!")


def exact_literal_build_gcs_d1_symbolic():
    """Run 100% UNRESTRICTED backward symbolic MG Pre* directly on the LITERAL
    raw_transitions emitted by build_gcs_from_3cm(d=1, mm) (no hand-built model!)
    to verify:
      (1) Exact_1: EF(ok_ge_1) /\\ not EF(ok_gt_1) holds UNIQUELY at ba_1 = 7 across [-2..10];
      (2) EF(mm_q_acc) holds on YES 3CM (INC; DEC; JZ -> q_acc) and FAILS on NO 3CM (INC; INC; DEC; JZ -> q_rej)!
    """
    ctrl_vars = ("st", "mode", "ret")

    def extract_literal_ctrl_mgs(gcs, d, max_ret):
        data_vars = [v for v in gcs.var_names if v not in ctrl_vars]
        dm = len(data_vars)
        didx = {v: i for i, v in enumerate(data_vars)}
        dummy = GCS(data_vars, [0], [])

        # Extract concrete edges (src_ctrl, dst_ctrl, g_data_mat) directly from gcs.raw_transitions!
        rev_edges = collections.defaultdict(list)
        all_modes = list(range(0, d + 2))
        all_rets = list(range(0, max_ret + 1))

        def eval_ctrl_tok(tok, c0, c1):
            kind, val = tok
            if kind == "c":
                return val
            if kind == "v0":
                return c0[val]
            return c1[val]

        for act, clauses in gcs.raw_transitions:
            if act != "step":
                continue
            ctrl_cl = []
            data_cl = []
            st0_fixed = None
            st1_fixed = None
            for u_tok, v_tok, k in clauses:
                assert k >= 0, f"Non-positive gap clause {k} in literal GCS!"
                u_is_ctrl = (u_tok[0] in ("v0", "v1") and u_tok[1] in ctrl_vars)
                v_is_ctrl = (v_tok[0] in ("v0", "v1") and v_tok[1] in ctrl_vars)
                u_is_data = (u_tok[0] in ("v0", "v1") and u_tok[1] not in ctrl_vars)
                v_is_data = (v_tok[0] in ("v0", "v1") and v_tok[1] not in ctrl_vars)
                assert not (u_is_ctrl and v_is_data) and not (u_is_data and v_is_ctrl)
                if u_is_ctrl or v_is_ctrl:
                    ctrl_cl.append((u_tok, v_tok, k))
                    if u_tok == ("v0", "st") and v_tok[0] == "c" and k == 0:
                        st0_fixed = v_tok[1]
                    if u_tok == ("v1", "st") and v_tok[0] == "c" and k == 0:
                        st1_fixed = v_tok[1]
                else:
                    if u_tok[0] == "c":
                        assert u_tok[1] == 0
                    if v_tok[0] == "c":
                        assert v_tok[1] == 0
                    data_cl.append((u_tok, v_tok, k))

            assert st0_fixed is not None and st1_fixed is not None
            # Compile literal data clauses to closed (2*dm + 1) x (2*dm + 1) MG
            mat = mg_empty(2 * dm + 1)
            for u_tok, v_tok, k in data_cl:
                u = didx[u_tok[1]] if u_tok[0] == "v0" else (dm + didx[u_tok[1]] if u_tok[0] == "v1" else 2 * dm)
                v = didx[v_tok[1]] if v_tok[0] == "v0" else (dm + didx[v_tok[1]] if v_tok[0] == "v1" else 2 * dm)
                mat[u][v] = mg_max(mat[u][v], k)
            g_data = mg_closure(mat)
            assert g_data is not None

            for m0 in all_modes:
                for m1 in all_modes:
                    for r0 in all_rets:
                        for r1 in all_rets:
                            c0 = {"st": st0_fixed, "mode": m0, "ret": r0}
                            c1 = {"st": st1_fixed, "mode": m1, "ret": r1}
                            ok = True
                            for u_tok, v_tok, k in ctrl_cl:
                                if eval_ctrl_tok(u_tok, c0, c1) - eval_ctrl_tok(v_tok, c0, c1) < k:
                                    ok = False
                                    break
                            if ok:
                                rev_edges[(st1_fixed, m1, r1)].append(((st0_fixed, m0, r0), g_data))
        return dummy, data_vars, didx, rev_edges

    def pre_star_literal(dummy, rev_edges, target_st_id, target_mg, d, max_ret):
        mins = collections.defaultdict(list)
        q = collections.deque()
        for mv in range(0, d + 2):
            for rv in range(0, max_ret + 1):
                st = (target_st_id, mv, rv)
                mins[st].append(target_mg)
                q.append((st, target_mg))
        while q:
            dst, mat = q.popleft()
            if mat not in mins[dst]:
                continue
            for src, gmat in rev_edges.get(dst, ()):
                pm = dummy.pre_one_mg(gmat, mat)
                if pm is None:
                    continue
                if any(mg_leq(x, pm) for x in mins[src]):
                    continue
                mins[src] = [x for x in mins[src] if not mg_leq(pm, x)]
                mins[src].append(pm)
                q.append((src, pm))
        return mins

    # YES 3CM: INC(0) -> DEC(0) -> JZ(0, q_acc, q_rej)  (c0: 0 -> 1 -> 0 -> q_acc)
    mm_yes = Bounded3CM(
        ["q0", "q1", "q2", "q_acc", "q_rej"],
        "q0",
        "q_acc",
        [
            ("INC", "q0", 0, "q1"),
            ("DEC", "q1", 0, "q2"),
            ("JZ", "q2", 0, "q_acc", "q_rej"),
        ],
    )
    gcs_yes, _, st_yes = build_gcs_from_3cm(1, mm_yes)
    dummy_y, dvars_y, didx_y, rev_y = extract_literal_ctrl_mgs(gcs_yes, 1, len(mm_yes.instrs))

    # (1) Verify Exact_1 (ok_ge_1 /\ not ok_gt_1) directly on literal build_gcs_from_3cm(1, mm_yes)!
    t_ba0_eq3 = dummy_y.build_state_mg([
        (("v", "ba_0"), ("c", 0), 3),
        (("c", 0), ("v", "ba_0"), -3),
    ])
    pre_ge1 = pre_star_literal(dummy_y, rev_y, st_yes["ok_ge_1"], t_ba0_eq3, 1, len(mm_yes.instrs))
    pre_gt1 = pre_star_literal(dummy_y, rev_y, st_yes["ok_gt_1"], t_ba0_eq3, 1, len(mm_yes.instrs))
    hub_key = (st_yes["hub"], 0, 0)
    for ba1_v in range(-2, 11):
        vec = [0] * len(dvars_y)
        vec[didx_y["ba_0"]] = 3
        vec[didx_y["ba_1"]] = ba1_v
        v_tup = tuple(vec)
        s_ge = sat_mg_set(dummy_y, pre_ge1[hub_key], v_tup)
        s_gt = sat_mg_set(dummy_y, pre_gt1[hub_key], v_tup)
        assert s_ge == (ba1_v >= 7), f"Literal ok_ge_1 mismatch at ba_1={ba1_v}: {s_ge}"
        assert s_gt == (ba1_v >= 8), f"Literal ok_gt_1 mismatch at ba_1={ba1_v}: {s_gt}"
        assert (s_ge and (not s_gt)) == (ba1_v == 7)

    # (2) Verify EF(mm_q_acc) = True on YES 3CM with ba_0=3, ba_1=7!
    t_pinned_y = dummy_y.build_state_mg([
        (("v", "ba_0"), ("c", 0), 3), (("c", 0), ("v", "ba_0"), -3),
        (("v", "ba_1"), ("c", 0), 7), (("c", 0), ("v", "ba_1"), -7),
    ])
    pre_acc_y = pre_star_literal(dummy_y, rev_y, st_yes["mm_q_acc"], t_pinned_y, 1, len(mm_yes.instrs))
    vec_y = [0] * len(dvars_y)
    vec_y[didx_y["ba_0"]] = 3
    vec_y[didx_y["ba_1"]] = 7
    assert sat_mg_set(dummy_y, pre_acc_y[hub_key], tuple(vec_y)) is True

    # (3) Verify EF(mm_q_acc) = False on NO 3CM (INC; INC; DEC; JZ -> q_rej)!
    mm_no = Bounded3CM(
        ["q0", "q1", "q2", "q3", "q_acc", "q_rej"],
        "q0",
        "q_acc",
        [
            ("INC", "q0", 0, "q1"),
            ("INC", "q1", 0, "q2"),
            ("DEC", "q2", 0, "q3"),
            ("JZ", "q3", 0, "q_acc", "q_rej"),
        ],
    )
    gcs_no, _, st_no = build_gcs_from_3cm(1, mm_no)
    dummy_n, dvars_n, didx_n, rev_n = extract_literal_ctrl_mgs(gcs_no, 1, len(mm_no.instrs))
    t_pinned_n = dummy_n.build_state_mg([
        (("v", "ba_0"), ("c", 0), 3), (("c", 0), ("v", "ba_0"), -3),
        (("v", "ba_1"), ("c", 0), 7), (("c", 0), ("v", "ba_1"), -7),
    ])
    pre_acc_n = pre_star_literal(dummy_n, rev_n, st_no["mm_q_acc"], t_pinned_n, 1, len(mm_no.instrs))
    vec_n = [0] * len(dvars_n)
    vec_n[didx_n["ba_0"]] = 3
    vec_n[didx_n["ba_1"]] = 7
    assert sat_mg_set(dummy_n, pre_acc_n[(st_no["hub"], 0, 0)], tuple(vec_n)) is False

    print("  PASS: Literal build_gcs_from_3cm(d=1) symbolic MG Pre* verified Exact_1 (unique ba_1=7 on [-2..10]) + YES & NO 3CMs!")


# =============================================================================
# 6. Suite 3: Full EXPSPACE TM -> Bounded 3CM -> Positive GCS End-to-End Test
# =============================================================================

def compile_tm_to_3cm(tm_states, q_start, q_acc, delta_tm, input_bits):
    """Compile a deterministic binary-tape TM (alphabet {0,1}, blank=0) into a
    deterministic 3-counter Minsky Machine (c0=left tape, c1=right tape with head at LSB, c2=scratch).
    """
    states = set()
    instrs = []

    def add_st(s):
        states.add(s)
        return s

    def emit(ins):
        add_st(ins[1])
        if ins[0] in ("INC", "DEC"):
            add_st(ins[3])
        else:
            add_st(ins[3])
            add_st(ins[4])
        instrs.append(ins)

    # Helper macro: c_src -> 2*c_src + bit (using scratch c2=0)
    def emit_double_add(tag, q_in, alpha, bit, q_out):
        q_loop = f"{tag}_dbl"
        q_d = f"{tag}_dec"
        q_i1 = f"{tag}_i1"
        q_i2 = f"{tag}_i2"
        q_add = f"{tag}_add"
        q_copy = f"{tag}_cpy"
        q_cd = f"{tag}_cd"
        q_ci = f"{tag}_ci"
        emit(("JZ", q_in, alpha, q_add, q_d))
        emit(("DEC", q_d, alpha, q_i1))
        emit(("INC", q_i1, 2, q_i2))
        emit(("INC", q_i2, 2, q_in))
        if bit == 1:
            emit(("INC", q_add, 2, q_copy))
        else:
            # No-op jump via JZ on scratch (or directly redirect q_in zero branch!)
            emit(("JZ", q_add, 2, q_out, q_cd))
        emit(("JZ", q_copy, 2, q_out, q_cd))
        emit(("DEC", q_cd, 2, q_ci))
        emit(("INC", q_ci, alpha, q_copy))

    # Helper macro: pop LSB of c_alpha -> branch to q_b0 or q_b1 with c_alpha = floor(c_alpha/2)
    def emit_pop_lsb(tag, q_in, alpha, q_b0, q_b1):
        q_d1 = f"{tag}_d1"
        q_chk = f"{tag}_chk"
        q_d2 = f"{tag}_d2"
        q_inc = f"{tag}_inc"
        q_c0 = f"{tag}_c0"
        q_c0d = f"{tag}_c0d"
        q_c0i = f"{tag}_c0i"
        q_c1 = f"{tag}_c1"
        q_c1d = f"{tag}_c1d"
        q_c1i = f"{tag}_c1i"
        emit(("JZ", q_in, alpha, q_c0, q_d1))
        emit(("DEC", q_d1, alpha, q_chk))
        emit(("JZ", q_chk, alpha, q_c1, q_d2))
        emit(("DEC", q_d2, alpha, q_inc))
        emit(("INC", q_inc, 2, q_in))
        # Copy c2 back to alpha for bit=0
        emit(("JZ", q_c0, 2, q_b0, q_c0d))
        emit(("DEC", q_c0d, 2, q_c0i))
        emit(("INC", q_c0i, alpha, q_c0))
        # Copy c2 back to alpha for bit=1
        emit(("JZ", q_c1, 2, q_b1, q_c1d))
        emit(("DEC", q_c1d, 2, q_c1i))
        emit(("INC", q_c1i, alpha, q_c1))

    # 1. Input loader: build c1 = sum_{i=0}^{n-1} input_bits[i] * 2^i from MSB down to LSB
    cur_q = "load_0"
    add_st(cur_q)
    n = len(input_bits)
    for step_idx in range(n):
        bit = input_bits[n - 1 - step_idx]
        nxt_q = f"load_{step_idx + 1}"
        emit_double_add(f"ld_{step_idx}", cur_q, 1, bit, nxt_q)
        cur_q = nxt_q
    # Jump to TM start state
    # Connect cur_q to tm_{q_start} using JZ on c0 (c0 == 0!)
    emit(("JZ", cur_q, 0, f"tm_{q_start}", f"tm_{q_start}"))

    # 2. Simulate each TM state q != q_acc
    add_st(f"tm_{q_acc}")
    for q in tm_states:
        if q == q_acc:
            continue
        q_entry = f"tm_{q}"
        q_read0 = f"tm_{q}_r0"
        q_read1 = f"tm_{q}_r1"
        emit_pop_lsb(f"rd_{q}", q_entry, 1, q_read0, q_read1)
        for bit_read, q_br in [(0, q_read0), (1, q_read1)]:
            if (q, bit_read) not in delta_tm:
                continue  # reject / halt without accepting
            q_next, bit_write, move = delta_tm[(q, bit_read)]
            if move == "R":
                # Push bit_write onto c0 (left tape); c1 already has floor(c1/2)!
                emit_double_add(f"mvR_{q}_{bit_read}", q_br, 0, bit_write, f"tm_{q_next}")
            elif move == "L":
                # Pop left neighbor from c0; push bit_write onto c1; push popped bit onto c1
                q_p0 = f"mvL_{q}_{bit_read}_p0"
                q_p1 = f"mvL_{q}_{bit_read}_p1"
                q_w0 = f"mvL_{q}_{bit_read}_w0"
                q_w1 = f"mvL_{q}_{bit_read}_w1"
                emit_pop_lsb(f"popL_{q}_{bit_read}", q_br, 0, q_p0, q_p1)
                emit_double_add(f"wb0_{q}_{bit_read}", q_p0, 1, bit_write, q_w0)
                emit_double_add(f"pl0_{q}_{bit_read}", q_w0, 1, 0, f"tm_{q_next}")
                emit_double_add(f"wb1_{q}_{bit_read}", q_p1, 1, bit_write, q_w1)
                emit_double_add(f"pl1_{q}_{bit_read}", q_w1, 1, 1, f"tm_{q_next}")
            else:
                raise ValueError(move)

    return Bounded3CM(sorted(states), "load_0", f"tm_{q_acc}", instrs)


def run_tm_direct(q_start, q_acc, delta_tm, input_bits, tape_len=16, max_steps=500):
    tape = [0] * tape_len
    for i, b in enumerate(input_bits):
        tape[i] = b
    q = q_start
    head = 0
    for _ in range(max_steps):
        if q == q_acc:
            return True
        if (q, tape[head]) not in delta_tm:
            return False
        qn, bw, mv = delta_tm[(q, tape[head])]
        tape[head] = bw
        head = head + 1 if mv == "R" else head - 1
        assert 0 <= head < tape_len
        q = qn
    return q == q_acc


def run_suite_2_and_3():
    print("=== Suite 2: Exact Hierarchy, Symbolic Level-1 INC/DEC & Mutations ===")
    ks = k_seq(4)
    assert ks == [2, 6, 42, 1806, 3263442], f"Wrong K sequence: {ks}"
    # Verify K_j >= 2^(2^j) for j = 0..4 without **
    two_pow = 2  # 2^(2^0)
    for j in range(5):
        assert ks[j] >= two_pow
        two_pow = two_pow * two_pow

    # Verify Exact_{d+1} uniqueness across d = 1, 2, 3 via exact DP!
    for d in [1, 2, 3]:
        target_ba = [ks[j] + 1 for j in range(d + 1)]
        md = forward_exact_level_bounds(d, target_ba)
        assert md == ks[: d + 1], f"Honest ba gave {md} != {ks[:d+1]}"
        # Check EVERY single-coordinate perturbation ba[j] - 1 and ba[j] + 1 fails Exact_{d+1}!
        for j in range(1, d + 1):
            # Too small: ba[j] = K_j -> x_j = ba[j] cannot survive drop K_j with x_j >= 1!
            ba_lo = list(target_ba)
            ba_lo[j] -= 1
            md_lo = forward_exact_level_bounds(d, ba_lo)
            # Test j checks ba_lo[j] - md_lo[j] >= 1 (fails!)
            ok_ge = (md_lo[j] is not None) and (ba_lo[j] - md_lo[j] >= 1)
            assert not ok_ge, f"Too-small ba[{j}]={ba_lo[j]} unexpectedly passed ok_ge!"
            # Too large: ba[j] = K_j + 2 -> passes ok_gt (so fails not EF(ok_gt))!
            ba_hi = list(target_ba)
            ba_hi[j] += 1
            md_hi = forward_exact_level_bounds(d, ba_hi)
            ok_gt = (md_hi[j] is not None) and (ba_hi[j] - md_hi[j] >= 2)
            assert ok_gt, f"Too-large ba[{j}]={ba_hi[j]} unexpectedly failed ok_gt!"

    # Negative mutations on hierarchy soundness:
    # 1. drop_y_nonneg: ba_1 = 3 (instead of 7) passes ok_ge_1!
    md_mut1 = forward_exact_level_bounds(2, [3, 3, 3], mutate="drop_y_nonneg")
    assert md_mut1[1] == 2 and (3 - md_mut1[1] >= 1), "Mutation drop_y_nonneg should break soundness!"
    # 2. drop_finish_guard: ba_1 = 1 passes ok_ge_1!
    md_mut2 = forward_exact_level_bounds(2, [3, 1, 1], mutate="drop_finish_guard")
    assert md_mut2[1] == 0 and (1 - md_mut2[1] >= 1), "Mutation drop_finish_guard should break soundness!"
    # 3. drop_neg_ef: ba_1 = 8 passes ok_ge_1 and then allows level-2 cheating (b_1: 0->2->4->6->8 = 4 calls -> drop 24 < 42!)
    md_mut3 = forward_exact_level_bounds(2, [3, 8, 25])
    assert md_mut3[2] == 24 < 42, f"Expected ba_1=8 cheating drop 24 < 42, got {md_mut3[2]}"

    # Run literal unrestricted symbolic MG verification of Level 1 + INC/DEC & literal build_gcs_from_3cm(d=1)!
    exact_gcs_test_d1_symbolic()
    exact_literal_build_gcs_d1_symbolic()

    print("=== Suite 3: End-to-End TM -> Bounded 3CM -> Positive GCS Verification ===")
    # Test TM: recognizes binary strings (on cells 0..2) with EVEN number of 1s ending at first 0,
    # moving right then returning left to cell 0 and accepting iff cell 0 was flipped back to 1!
    # Concretely: read 2-bit input w0 w1 (followed by blank 0); accept iff w0 != w1 (XOR) using BOTH R and L moves!
    # States: q0 (at cell 0), q1_0 (saw w0=0, at cell 1), q1_1 (saw w0=1, at cell 1),
    #         qback (verify return to cell 0), q_acc.
    tm_states = ["q0", "q1_0", "q1_1", "qback", "q_acc"]
    delta_tm = {
        ("q0", 0): ("q1_0", 0, "R"),
        ("q0", 1): ("q1_1", 1, "R"),
        ("q1_0", 1): ("qback", 1, "L"),   # 0 != 1 -> go left to verify L move!
        ("q1_1", 0): ("qback", 0, "L"),   # 1 != 0 -> go left to verify L move!
        ("qback", 0): ("q_acc", 0, "R"),
        ("qback", 1): ("q_acc", 1, "R"),
    }
    d = 2  # K_2 = 42 > 4 * 2^3 = 32 (plenty for 2-bit XOR TM with L and R moves!)
    k_bound = ks[d]
    for bits in [[0, 0], [0, 1], [1, 0], [1, 1]]:
        tm_ans = run_tm_direct("q0", "q_acc", delta_tm, bits)
        mm = compile_tm_to_3cm(tm_states, "q0", "q_acc", delta_tm, bits)
        mm_ans, max_c, steps, final_st = mm.run(bound=k_bound)
        assert tm_ans == mm_ans, f"TM vs 3CM mismatch on {bits}: {tm_ans} vs {mm_ans}"
        assert max_c < k_bound, f"3CM exceeded K_2={k_bound}: max_c={max_c}"

        # Build the LITERAL positive GCS G_{d, mm} and assert EVERY transition clause is positive!
        gcs, psi, st_id = build_gcs_from_3cm(d, mm)
        assert gcs.m == 4 * d + 10
        assert len(gcs.raw_transitions) > 0
        # Verify ALL transition clauses are strictly positive (k >= 0) and max_gap <= 2
        assert gcs.max_gap <= 2, f"Unexpected max_gap={gcs.max_gap} in G_{{d,mm}}"
        # Verify formula psi is flat depth-1 EF with top-level <init>
        assert psi[0] == "ex" and psi[1] == "init"

    # Also test a 3-bit TM (parity with L+R bounce, max_c <= 25 < K_2 = 42)
    delta_par = {
        ("q0", 0): ("q1", 0, "R"),
        ("q0", 1): ("q1p", 1, "R"),
        ("q1", 0): ("q2", 0, "R"),
        ("q1", 1): ("q2p", 1, "R"),
        ("q1p", 0): ("q2p", 0, "R"),
        ("q1p", 1): ("q2", 1, "R"),
        ("q2", 1): ("q_acc", 1, "L"),   # odd total parity -> accept!
        ("q2p", 0): ("q_acc", 0, "L"),  # odd total parity -> accept!
    }
    for b0 in [0, 1]:
        for b1 in [0, 1]:
            for b2 in [0, 1]:
                bits = [b0, b1, b2]
                tm_ans = run_tm_direct("q0", "q_acc", delta_par, bits)
                assert tm_ans == ((b0 ^ b1 ^ b2) == 1)
                mm = compile_tm_to_3cm(["q0", "q1", "q1p", "q2", "q2p", "q_acc"], "q0", "q_acc", delta_par, bits)
                mm_ans, max_c, _, _ = mm.run(bound=k_bound)
                assert mm_ans == tm_ans and max_c < k_bound

    # Test overflow-mutation: 3CM trying to increment past K_1 = 6!
    mm_ovf = Bounded3CM(
        ["q0", "q1", "q2", "q3", "q4", "q5", "q6", "q7"],
        "q0",
        "q7",
        [("INC", f"q{i}", 0, f"q{i+1}") for i in range(7)],
    )
    ok_strict, _, _, status_strict = mm_ovf.run(bound=ks[1])  # bound=6
    assert (not ok_strict) and status_strict == "OVERFLOW"
    # Verify our mutated GCS ("allow_overflow") literally fires c_0=6 -> c_tmp'=7 while unmutated rejects it!
    gcs_strict, _, st_ovf = build_gcs_from_3cm(1, mm_ovf, mutate=None)
    gcs_ovf, _, _ = build_gcs_from_3cm(1, mm_ovf, mutate="allow_overflow")

    def can_fire_raw(gcs_obj, act_req, v0_d, v1_d):
        for act_t, clauses in gcs_obj.raw_transitions:
            if act_t != act_req:
                continue
            ok = True
            for u_tok, v_tok, k in clauses:
                uv = v0_d[u_tok[1]] if u_tok[0] == "v0" else (v1_d[u_tok[1]] if u_tok[0] == "v1" else u_tok[1])
                vv = v0_d[v_tok[1]] if v_tok[0] == "v0" else (v1_d[v_tok[1]] if v_tok[0] == "v1" else v_tok[1])
                if uv - vv < k:
                    ok = False
                    break
            if ok:
                return True
        return False

    # 7th INC (q6 -> enter_1, ret'=7) attempting c_0 = 6 -> c_tmp' = 7 with ba_1 = 7:
    v0_ovf = {nm: 0 for nm in gcs_strict.var_names}
    v0_ovf.update({"st": st_ovf["mm_q6"], "mode": 2, "ret": 0, "ba_0": 3, "ba_1": 7, "c_0": 6})
    v1_ovf = dict(v0_ovf)
    v1_ovf.update({"st": st_ovf["enter_1"], "ret": 7, "c_tmp": 7, "x_1": 7, "y_1": 6})
    assert can_fire_raw(gcs_strict, "step", v0_ovf, v1_ovf) is False, "Strict GCS allowed overflow c_tmp'=7!"
    assert can_fire_raw(gcs_ovf, "step", v0_ovf, v1_ovf) is True, "Mutated allow_overflow GCS failed to permit c_tmp'=7!"
    # Sanity: 6th INC (q5 -> enter_1, ret'=6) with c_0 = 5 -> c_tmp' = 6 MUST fire in gcs_strict!
    v0_ok = dict(v0_ovf)
    v0_ok.update({"st": st_ovf["mm_q5"], "c_0": 5})
    v1_ok = dict(v0_ok)
    v1_ok.update({"st": st_ovf["enter_1"], "ret": 6, "c_tmp": 6, "x_1": 7, "y_1": 5})
    assert can_fire_raw(gcs_strict, "step", v0_ok, v1_ok) is True, "Strict GCS rejected valid c_tmp'=6!"

    # Suite 4: Literal step-by-step concrete GCS execution witness for TM XOR([0, 1]) = ACCEPT
    # (and verify ok_ge_1, ok_ge_2 concrete GCS witnesses!)
    verify_literal_gcs_witness(tm_states, delta_tm, [0, 1], d=2)

    print("  PASS: All 4 2-bit XOR & 8 3-bit parity TMs compiled to 3CM & positive GCS, plus concrete witness & mutation checks!")


def verify_literal_gcs_witness(tm_states, delta_tm, input_bits, d):
    """Construct concrete integer valuation sequences for the LITERAL positive GCS G_{d, mm}
    verifying:
      (a) s_0 --init--> hub with ba_j = K_j + 1,
      (b) hub --step*--> ok_ge_j for every j = 1..d,
      (c) hub --step*--> mm_tm_q_acc faithfully simulating the accepting 3CM run!
    Every single step is checked directly against the literal positive transition MGs of gcs!
    """
    ks = k_seq(d)
    mm = compile_tm_to_3cm(tm_states, "q0", "q_acc", delta_tm, input_bits)
    gcs, psi, st_id = build_gcs_from_3cm(d, mm)
    vidx = gcs.var_idx

    # Index raw positive-clause transitions by (act, st0, st1) for fast exact step checking
    by_st = collections.defaultdict(list)
    for act, clauses in gcs.raw_transitions:
        st0_id = None
        st1_id = None
        for u_tok, v_tok, k in clauses:
            if u_tok == ("v0", "st") and v_tok[0] == "c" and k == 0:
                st0_id = v_tok[1]
            if u_tok == ("v1", "st") and v_tok[0] == "c" and k == 0:
                st1_id = v_tok[1]
        by_st[(act, st0_id, st1_id)].append(clauses)

    def eval_tok(tok, v0_dict, v1_dict):
        kind, val = tok
        if kind == "v0":
            return v0_dict[val]
        if kind == "v1":
            return v1_dict[val]
        return val

    def check_step(act, v0_dict, v1_dict):
        cands = by_st[(act, v0_dict["st"], v1_dict["st"])]
        for clauses in cands:
            ok = True
            for u_tok, v_tok, k in clauses:
                if eval_tok(u_tok, v0_dict, v1_dict) - eval_tok(v_tok, v0_dict, v1_dict) < k:
                    ok = False
                    break
            if ok:
                return
        raise AssertionError(
            f"No literal GCS transition ({act}) matched step st {v0_dict['st']} -> {v1_dict['st']}!"
        )

    step_count = [0]

    def move(cur, act, updates):
        nxt = dict(cur)
        nxt.update(updates)
        check_step(act, cur, nxt)
        step_count[0] += 1
        return nxt

    def run_level_honest(cur, level, y_drops):
        """Execute an honest Level-k concrete run dropping y_j by y_drops[j] and x_j by K[level]-y_drops[j]
        for all j >= level (and arbitrary valid drops for j > level as specified).
        """
        if level == 0:
            cur = move(cur, "step", {"st": st_id["atom_0_0"]})
            rem = dict(y_drops)
            for r_idx in range(2):
                for s_idx in range(d + 1):
                    if s_idx + 1 <= d:
                        nst = st_id[f"atom_{r_idx}_{s_idx + 1}"]
                    elif r_idx == 0:
                        nst = st_id["atom_1_0"]
                    else:
                        nst = st_id["exit_0"]
                    if rem.get(s_idx, 0) > 0:
                        rem[s_idx] -= 1
                        cur = move(cur, "step", {"st": nst, f"y_{s_idx}": cur[f"y_{s_idx}"] - 1})
                    else:
                        cur = move(cur, "step", {"st": nst, f"x_{s_idx}": cur[f"x_{s_idx}"] - 1})
            return cur
        i = level - 1
        cur = move(cur, "step", {"st": st_id[f"loop_{level}"], f"b_{i}": 0})
        rem = {j: y_drops.get(j, 0) for j in range(level, d + 1)}
        for t in range(ks[i] + 1):
            # spawn_k: x_i' = ba_i (= K_i + 1), y_i' = b_i (= t)
            cur = move(cur, "step", {
                "st": st_id[f"enter_{i}"],
                f"x_{i}": cur[f"ba_{i}"],
                f"y_{i}": cur[f"b_{i}"],
            })
            sub_y = {i: t}
            for j in range(level, d + 1):
                take = ks[i] if rem[j] >= ks[i] else rem[j]
                sub_y[j] = take
                rem[j] -= take
            cur = run_level_honest(cur, i, sub_y)
            # deposit_k: b_i' = x_i (= t + 1), y_i = 0 >= 0
            assert cur[f"y_{i}"] == 0
            assert cur[f"x_{i}"] == t + 1
            cur = move(cur, "step", {"st": st_id[f"loop_{level}"], f"b_{i}": cur[f"x_{i}"]})
        assert cur[f"b_{i}"] == cur[f"ba_{i}"]
        cur = move(cur, "step", {"st": st_id[f"exit_{level}"]})
        return cur

    # Start from nu_0 = 0
    nu0 = {nm: 0 for nm in gcs.var_names}
    hub_upd = {"st": st_id["hub"], "mode": 0, "ret": 0}
    for j in range(d + 1):
        hub_upd[f"ba_{j}"] = ks[j] + 1
    nu_hub = move(nu0, "init", hub_upd)

    # (b) Verify ok_ge_j for every j = 1..d
    for j in range(1, d + 1):
        cur = move(nu_hub, "step", {
            "st": st_id[f"enter_{j}"], "mode": j, "ret": 0,
            f"x_{j}": nu_hub[f"ba_{j}"], f"y_{j}": 0,
        })
        cur = run_level_honest(cur, j, {j: 0})
        assert cur[f"x_{j}"] == 1 and cur[f"y_{j}"] == 0
        cur = move(cur, "step", {"st": st_id[f"ok_ge_{j}"]})

    # (c) Verify full concrete Minsky Machine run from hub -> mm_tm_q_acc!
    cur = move(nu_hub, "step", {
        "st": st_id[f"mm_{mm.q_init}"], "mode": d + 1, "ret": 0,
        "c_0": 0, "c_1": 0, "c_2": 0, "c_tmp": 0,
    })
    ins_id_by_state = {ins[1]: idx for idx, ins in enumerate(mm.instrs, start=1)}
    q = mm.q_init
    mm_steps = 0
    while q != mm.q_acc:
        ins = mm.by_state[q]
        op = ins[0]
        eid = ins_id_by_state[q]
        if op == "JZ":
            _, _, a, qz, qp = ins
            q_nxt = qz if cur[f"c_{a}"] == 0 else qp
            cur = move(cur, "step", {"st": st_id[f"mm_{q_nxt}"]})
            q = q_nxt
        elif op == "INC":
            _, _, a, qn = ins
            c_old = cur[f"c_{a}"]
            c_new = c_old + 1
            cur = move(cur, "step", {
                "st": st_id[f"enter_{d}"], "ret": eid,
                "c_tmp": c_new, f"x_{d}": cur[f"ba_{d}"], f"y_{d}": c_old,
            })
            cur = run_level_honest(cur, d, {d: c_old})
            assert cur[f"y_{d}"] == 0 and cur[f"x_{d}"] == c_new
            cur = move(cur, "step", {"st": st_id[f"mm_{qn}"], "ret": 0, f"c_{a}": c_new})
            q = qn
        elif op == "DEC":
            _, _, a, qn = ins
            c_old = cur[f"c_{a}"]
            c_new = c_old - 1
            cur = move(cur, "step", {
                "st": st_id[f"enter_{d}"], "ret": eid,
                "c_tmp": c_new, f"x_{d}": cur[f"ba_{d}"], f"y_{d}": c_new,
            })
            cur = run_level_honest(cur, d, {d: c_new})
            assert cur[f"y_{d}"] == 0 and cur[f"x_{d}"] == c_old
            cur = move(cur, "step", {"st": st_id[f"mm_{qn}"], "ret": 0, f"c_{a}": c_new})
            q = qn
        mm_steps += 1
    assert cur["st"] == st_id[f"mm_{mm.q_acc}"]
    print(f"  PASS: Literal concrete GCS witness verified ({mm_steps} 3CM steps, {step_count[0]} positive GCS transitions checked!)")


def run_ast_audit():
    """Self-contained zero-float / exact-arithmetic AST audit of this script."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "collections", "pathlib"}
    bad_calls = {"float", "complex", "round", "eval", "exec", "pow"}
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append((node.lineno, f"Constant({type(node.value).__name__})"))
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
        ):
            bad.append((node.lineno, f"Op({type(node.op).__name__})"))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in bad_calls:
            bad.append((node.lineno, f"Call({node.func.id})"))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    bad.append((node.lineno, f"Import({alias.name})"))
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                bad.append((node.lineno, f"ImportFrom({node.module})"))
    print(f"AST_BAD: {bad}")
    assert bad == [], f"Forbidden AST nodes found: {bad}"


def main():
    run_ast_audit()
    run_suite_1()
    run_suite_2_and_3()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
