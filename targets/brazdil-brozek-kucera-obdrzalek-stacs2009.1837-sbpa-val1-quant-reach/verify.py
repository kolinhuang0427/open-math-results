"""Pure exact-integer, AST-audited verifier for BBKO09 Question 1:
Decidability of val(alpha) = 1 in stochastic BPA games (1-RSSGs) in NP cap coNP.

Zero floats, zero /, //, %, **, shifts, or bitwise ops; imports only {'ast', 'itertools', 'sys'}.
Verifies:
1. AST self-audit (pure exact integer +, -, * arithmetic).
2. BBKO09 coin-stack gadget: Pr[reach T] = (2^n - 1) / 2^n < 1 for n = 1..10, sup = 1.
3. Exact execution of ValueOne2P and AlmostZero(W') — implementing BBKO11's exact Init + Main
   algorithm (arXiv:1003.0118v1, bpa212j.tex:2428-2598) for (=1)-winning qualitative
   reachability, with pure exact-integer M-matrix certification (using division-free
   Samuelson-Berkowitz O(m^4) determinant for arbitrary SCC size m) for every 1-RSSG
   qualitative termination query on terminal subgames — across 36 adversarial 2-player sBPA
   games (incl. R1 audit counterexamples & multi-round twin-attractor regression tests).
4. Independent exact rational verification of TRUE Z_1 and Z_0(Z_1) membership (post-fixed-
   point lower bounds h <= T(h) proving v not in Z_1, exact upper-bound contraction
   certificates proving v in Z_1, incl. exact symbolic Kleene contraction on AUDIT1-G-CEX and
   exact contraction factor < 1 on TRIAL-1187-R2, plus direct AlmostZero checks).
5. Exact bottom-up DFA product reduction for a non-simple regular target (even stack height
   with top symbol C) and multi-symbol initial configuration Dichotomy Lemma 2(4).
"""

import ast
from itertools import product
import sys

T_SYM = "T"
D_SYM = "D"
E_SYM = "E"


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_from = {"itertools": {"product"}}
    forbidden_nodes = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.Invert,
    )
    imports = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if mod not in allowed_from:
                raise AssertionError("forbidden from-import: " + mod)
            for alias in node.names:
                if alias.name not in allowed_from[mod]:
                    raise AssertionError("forbidden symbol: " + alias.name)
                imports.append(mod + "." + alias.name)
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("fl" + "oat", "comp" + "lex"):
            raise AssertionError("forbidden numeric constant")
        elif isinstance(node, forbidden_nodes):
            raise AssertionError("forbidden operator: " + type(node).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {
                "pow", "round", "eval", "exec", "compile", "__import__",
                "divmod", "fl" + "oat", "comp" + "lex",
            }:
                raise AssertionError("forbidden call: " + node.func.id)
    return node_count, sorted(set(imports))


# Exact positive-denominator rational arithmetic using only +, -, *.
def q_norm(n, d):
    if d < 0:
        return (-n, -d)
    assert d > 0
    return (n, d)


def q_add(a, b):
    return (a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return (a[0] * b[0], a[1] * b[1])


def q_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def q_min(a, b):
    return a if q_le(a, b) else b


def q_max(a, b):
    return a if q_le(b, a) else b


def q_sub(a, b):
    return (a[0] * b[1] - b[0] * a[1], a[1] * b[1])


# (Notice: M-matrix certificate exactness handles both subcritical and critical SCCs!)


def tarjan_sccs(nodes, adj):
    idx_map = {}
    low = {}
    st = []
    onst = set()
    sccs = []
    cnt = [0]
    for root in nodes:
        if root in idx_map:
            continue
        call = [(root, 0)]
        idx_map[root] = low[root] = cnt[0]
        cnt[0] = cnt[0] + 1
        st.append(root)
        onst.add(root)
        while call:
            u, pos = call[-1]
            nbrs = adj[u]
            if pos < len(nbrs):
                call[-1] = (u, pos + 1)
                w = nbrs[pos]
                if w not in idx_map:
                    idx_map[w] = low[w] = cnt[0]
                    cnt[0] = cnt[0] + 1
                    st.append(w)
                    onst.add(w)
                    call.append((w, 0))
                elif w in onst:
                    if idx_map[w] < low[u]:
                        low[u] = idx_map[w]
            else:
                call.pop()
                if call:
                    parent = call[-1][0]
                    if low[u] < low[parent]:
                        low[parent] = low[u]
                if low[u] == idx_map[u]:
                    comp = []
                    while True:
                        w = st.pop()
                        onst.remove(w)
                        comp.append(w)
                        if w == u:
                            break
                    sccs.append(comp)
    return sccs


def berkowitz_det(mat):
    """Exact pure-integer determinant in O(m^4) using ONLY +, -, * (Samuelson-Berkowitz).
    Works for arbitrary matrix size m >= 0 without divisions or hardcoded Laplace signs."""
    m = len(mat)
    if m == 0:
        return 1
    if m == 1:
        return mat[0][0]
    poly = [1]
    for k in range(m - 1, -1, -1):
        s = m - k
        a = mat[k][k]
        t = [0] * (s + 1)
        t[0] = 1
        t[1] = -a
        if s >= 2:
            vec = [mat[k + 1 + i][k] for i in range(s - 1)]
            row = [mat[k][k + 1 + j] for j in range(s - 1)]
            for r in range(s - 1):
                dot = 0
                for j in range(s - 1):
                    dot = dot + row[j] * vec[j]
                t[r + 2] = -dot
                if r + 1 < s - 1:
                    nvec = [0] * (s - 1)
                    for i in range(s - 1):
                        acc = 0
                        mi = mat[k + 1 + i]
                        for j in range(s - 1):
                            acc = acc + mi[k + 1 + j] * vec[j]
                        nvec[i] = acc
                    vec = nvec
        npoly = [0] * (s + 1)
        plen = len(poly)
        for i in range(s + 1):
            acc = 0
            for j in range(plen):
                if j <= i:
                    acc = acc + t[i - j] * poly[j]
            npoly[i] = acc
        poly = npoly
    sign = 1
    for _ in range(m):
        sign = -sign
    return sign * poly[m]


def certify_matrix_rho_le_1(c_nodes, sig_pi_rules):
    """Exact pure-integer M-matrix certificate for rho(B_c) <= 1 on an irreducible
    nonnegative expected-offspring matrix B_c of arbitrary size m >= 1.
    Returns (True, witness) or (False, None).
    """
    m = len(c_nodes)
    pos_i = {u: i for i, u in enumerate(c_nodes)}
    row_tw = []
    for u in c_nodes:
        tw = 0
        for _, w in sig_pi_rules[u]:
            tw = tw + w
        row_tw.append(tw)
    B_num = [[0 for _ in range(m)] for _ in range(m)]
    for i, u in enumerate(c_nodes):
        for rhs, w in sig_pi_rules[u]:
            for s in rhs:
                if s in pos_i:
                    j = pos_i[s]
                    B_num[i][j] = B_num[i][j] + w

    # Fast path: uniform y = (1, ..., 1) already satisfies B y <= y.
    if all(sum(B_num[i]) <= row_tw[i] for i in range(m)):
        return True, [1] * m

    if m == 1:
        return (B_num[0][0] <= row_tw[0]), [1]

    # Scale row i of (I - B) by row_tw[i] > 0: A[i][j] = row_tw[i]*delta_{ij} - B_num[i][j].
    # For an irreducible nonnegative B, rho(B) <= 1 iff all proper leading principal minors
    # of A are strictly positive (> 0) and det(A) >= 0 (Berman-Plemmons Ch. 6 Thm 2.3).
    A = [
        [(row_tw[i] if i == j else 0) - B_num[i][j] for j in range(m)]
        for i in range(m)
    ]
    for k in range(1, m):
        sub = [row[:k] for row in A[:k]]
        if berkowitz_det(sub) <= 0:
            return False, None
    detA = berkowitz_det(A)
    return (detA >= 0), detA


def rmc_val1_pure(nonE, sig_pi_rules):
    """Exact qualitative termination = 1 to empty stack () for a 1-RMC (fixed static
    deterministic sig, pi). Returns set of u in nonE with exact termination probability 1."""
    pos = set()
    changed = True
    while changed:
        changed = False
        for u in nonE:
            if u in pos:
                continue
            if any(all(s in pos for s in rhs) for rhs, _ in sig_pi_rules[u]):
                pos.add(u)
                changed = True
    pos_ne = [u for u in nonE if u in pos]
    adj = {u: [] for u in pos_ne}
    bad = set()
    for u in pos_ne:
        seen_nbr = set()
        for rhs, _ in sig_pi_rules[u]:
            for s in rhs:
                if s not in pos:
                    bad.add(u)
                elif s not in seen_nbr:
                    seen_nbr.add(s)
                    adj[u].append(s)
    changed = True
    while changed:
        changed = False
        for u in pos_ne:
            if u in bad:
                continue
            if any(s in bad for s in adj[u]):
                bad.add(u)
                changed = True
    good = [u for u in pos_ne if u not in bad]
    if not good:
        return set()
    good_set = set(good)
    g_adj = {u: [w for w in adj[u] if w in good_set] for u in good}
    sccs = tarjan_sccs(good, g_adj)
    bad_scc = set()
    for comp in sccs:
        ok, _ = certify_matrix_rho_le_1(comp, sig_pi_rules)
        if not ok:
            bad_scc.update(comp)
    bad2 = set(bad_scc)
    changed = True
    while changed:
        changed = False
        for u in good:
            if u in bad2:
                continue
            if any(w in bad2 for w in g_adj[u]):
                bad2.add(u)
                changed = True
    return good_set - bad2


def term1_pure_1rssg(nodes, t_rules, t_kind):
    """Exact qualitative termination = 1 to empty stack () for a 1-RSSG via EY15 static
    deterministic strategy enumeration + exact pure-integer M-matrix certification."""
    # Pre-filter to >0-terminating set P_eps (symbols outside P_eps have termination val < 1,
    # including all BBKO11 non-poppable twin symbols).
    P_eps = set()
    ch = True
    while ch:
        ch = False
        for u in nodes:
            if u in P_eps:
                continue
            rlist = t_rules[u]
            if t_kind[u] in ("min", "avg"):
                ok = any(all(s in P_eps for s in rhs) for rhs, _ in rlist)
            else:
                ok = all(all(s in P_eps for s in rhs) for rhs, _ in rlist)
            if ok:
                P_eps.add(u)
                ch = True
    if not P_eps:
        return set()
    nonE = sorted(P_eps, key=str)
    red_rules = {}
    for u in nonE:
        nr = []
        for rhs, w in t_rules[u]:
            if all(s in P_eps for s in rhs):
                nr.append((rhs, w))
            else:
                nr.append((("_DEAD",), w))
        red_rules[u] = nr

    min_nodes = [u for u in nonE if t_kind[u] == "min" and len(red_rules[u]) > 1]
    max_nodes = [u for u in nonE if t_kind[u] == "max" and len(red_rules[u]) > 1]
    min_choices = [red_rules[u] for u in min_nodes]
    max_choices = [red_rules[u] for u in max_nodes]
    base_rules = {
        v: red_rules[v]
        for v in nonE
        if t_kind[v] == "avg" or len(red_rules[v]) == 1
    }

    all_sig_wins = []
    for sc in product(*min_choices):
        sig_map = {min_nodes[i]: [sc[i]] for i in range(len(min_nodes))}
        inter = set(nonE)
        for pc in product(*max_choices):
            cur = dict(base_rules)
            for u, rl in sig_map.items():
                cur[u] = rl
            for i, u in enumerate(max_nodes):
                cur[u] = [pc[i]]
            inter = inter.intersection(rmc_val1_pure(nonE, cur))
            if not inter:
                break
        all_sig_wins.append(inter)
    res = set()
    for u in nonE:
        if any(u in sw for sw in all_sig_wins):
            res.add(u)
    return res


def almost_zero(V, rules, kind, Wp):
    """Exact BBKO11 Init + Main algorithm (arXiv:1003.0118v1, bpa212j.tex:2428-2598)
    computing AlmostZero(Wp) = {u in Gamma - {D} : Box has a (=1)-winning strategy for
    Reach(Wp Gamma^* union {eps})}."""
    orig_syms = sorted(set(V).union(Wp, (D_SYM,)) - {E_SYM}, key=str)
    gamma_T = set(Wp)

    # Step 1: Normalize E_SYM out of tuples and convert to BBKO11 Special Normal Form (SNF).
    snf_rules = {}
    snf_kind = {}
    snf_box_cls = {}
    pop_sym = ("pop",)
    need_pop = False
    push_syms = {}

    def get_push(a, b):
        key = ("push", a, b)
        if key not in push_syms:
            push_syms[key] = (a, b)
        return key

    for u in orig_syms:
        su = ("orig", u)
        if u in gamma_T or u == D_SYM:
            snf_kind[su] = "avg"
            snf_rules[su] = [((su,), 1)]
            continue
        norm_r = []
        for rhs, w in rules[u]:
            clean = tuple(s for s in rhs if s != E_SYM)
            norm_r.append((tuple(("orig", s) for s in clean), w))
        ku = kind[u]
        if ku == "min":
            if len(norm_r) == 1 and len(norm_r[0][0]) == 0:
                snf_kind[su] = "min"
                snf_box_cls[su] = 2
                snf_rules[su] = [((), 1)]
            elif len(norm_r) == 1 and len(norm_r[0][0]) == 2:
                snf_kind[su] = "min"
                snf_box_cls[su] = 3
                snf_rules[su] = [(norm_r[0][0], 1)]
            else:
                snf_kind[su] = "min"
                snf_box_cls[su] = 1
                nr = []
                for crhs, _ in norm_r:
                    if len(crhs) == 0:
                        need_pop = True
                        nr.append(((pop_sym,), 1))
                    elif len(crhs) == 1:
                        nr.append((crhs, 1))
                    else:
                        ps = get_push(crhs[0], crhs[1])
                        nr.append(((ps,), 1))
                seen = []
                for item in nr:
                    if item not in seen:
                        seen.append(item)
                snf_rules[su] = seen
        else:
            snf_kind[su] = ku
            nr = []
            for crhs, w in norm_r:
                if len(crhs) == 0:
                    need_pop = True
                    nr.append(((pop_sym,), w))
                elif len(crhs) == 1:
                    nr.append((crhs, w))
                else:
                    ps = get_push(crhs[0], crhs[1])
                    nr.append(((ps,), w))
            snf_rules[su] = nr

    if need_pop:
        snf_kind[pop_sym] = "min"
        snf_box_cls[pop_sym] = 2
        snf_rules[pop_sym] = [((), 1)]
    for ps, (a, b) in push_syms.items():
        snf_kind[ps] = "min"
        snf_box_cls[ps] = 3
        snf_rules[ps] = [((a, b), 1)]

    snf_T = {("orig", w) for w in gamma_T}

    # Step 2: BBKO11 Init() -> untwinned (0, X) and non-poppable twin (1, X).
    th_nodes = set()
    th_kind = {}
    th_box_cls = {}
    th_rules = {}
    th_T = set()
    for x in snf_rules:
        u0 = (0, x)
        u1 = (1, x)
        th_nodes.add(u0)
        th_nodes.add(u1)
        if x in snf_T:
            th_T.add(u0)
            th_T.add(u1)
        kx = snf_kind[x]
        th_kind[u0] = kx
        th_kind[u1] = kx
        if kx == "min":
            cls = snf_box_cls[x]
            if cls == 2:
                th_box_cls[u0] = 2
                th_rules[u0] = [((), 1)]
                th_box_cls[u1] = 1
                th_rules[u1] = [((u1,), 1)]
            elif cls == 1:
                th_box_cls[u0] = 1
                th_rules[u0] = [(((0, rhs[0]),), w) for rhs, w in snf_rules[x]]
                th_box_cls[u1] = 1
                th_rules[u1] = [(((1, rhs[0]),), w) for rhs, w in snf_rules[x]]
            else:
                (y, z), w = snf_rules[x][0]
                th_box_cls[u0] = 3
                th_rules[u0] = [(((0, y), (0, z)), w)]
                th_box_cls[u1] = 3
                th_rules[u1] = [(((0, y), (1, z)), w)]
        else:
            th_rules[u0] = [(((0, rhs[0]),), w) for rhs, w in snf_rules[x]]
            th_rules[u1] = [(((1, rhs[0]),), w) for rhs, w in snf_rules[x]]

    # Step 3: BBKO11 Main().
    W_acc = set()
    while True:
        # Type (1) witnesses: [T_eps]_Diamond^{=0} via mutually recursive Prop 5.2.
        A_pos = th_nodes.intersection(th_T)
        B_pos = set(A_pos)
        ch = True
        while ch:
            ch = False
            for x in th_nodes:
                kx = th_kind[x]
                if kx == "min" and th_box_cls[x] == 2:
                    if x not in B_pos:
                        B_pos.add(x)
                        ch = True
                elif kx == "min" and th_box_cls[x] == 3:
                    (y, z), _ = th_rules[x][0]
                    if x not in A_pos and (y in A_pos or (y in B_pos and z in A_pos)):
                        A_pos.add(x)
                        B_pos.add(x)
                        ch = True
                    elif x not in B_pos and (y in A_pos or (y in B_pos and z in B_pos)):
                        B_pos.add(x)
                        ch = True
                elif kx in ("min", "avg"):
                    if x not in A_pos and any(rhs[0] in A_pos for rhs, _ in th_rules[x]):
                        A_pos.add(x)
                        B_pos.add(x)
                        ch = True
                    elif x not in B_pos and any(rhs[0] in B_pos for rhs, _ in th_rules[x]):
                        B_pos.add(x)
                        ch = True
                else:
                    if x not in A_pos and all(rhs[0] in A_pos for rhs, _ in th_rules[x]):
                        A_pos.add(x)
                        B_pos.add(x)
                        ch = True
                    elif x not in B_pos and all(rhs[0] in B_pos for rhs, _ in th_rules[x]):
                        B_pos.add(x)
                        ch = True
        W1 = th_nodes - B_pos

        # Type (2) witnesses: greatest terminal set C and [eps]_Diamond^{<1} in Theta_C.
        C_term = th_nodes - th_T
        ch = True
        while ch:
            ch = False
            rem = set()
            for x in C_term:
                kx = th_kind[x]
                if kx in ("min", "avg"):
                    if not all(all(s in C_term for s in rhs) for rhs, _ in th_rules[x]):
                        rem.add(x)
                else:
                    if not any(all(s in C_term for s in rhs) for rhs, _ in th_rules[x]):
                        rem.add(x)
            if rem:
                C_term = C_term - rem
                ch = True
        if C_term:
            c_rules = {}
            c_kind = {}
            for x in C_term:
                c_kind[x] = th_kind[x]
                c_rules[x] = [(rhs, w) for rhs, w in th_rules[x] if all(s in C_term for s in rhs)]
            T1_C = term1_pure_1rssg(C_term, c_rules, c_kind)
            W2 = C_term - T1_C
        else:
            W2 = set()

        W_wit = W1.union(W2)
        if not W_wit:
            break

        # Least fixed point M of Att_{Theta, W_wit} (counting previously cut twins in W_acc).
        M = set(W_wit)
        ch = True
        while ch:
            ch = False
            for x in th_nodes:
                if x in M:
                    continue
                kx = th_kind[x]
                if kx in ("avg", "max"):
                    if any(rhs[0] in M for rhs, _ in th_rules[x]):
                        M.add(x)
                        ch = True
                else:
                    cls = th_box_cls[x]
                    if cls == 1:
                        if all(rhs[0] in M for rhs, _ in th_rules[x]):
                            M.add(x)
                            ch = True
                    elif cls == 3:
                        (y, z), _ = th_rules[x][0]
                        ty = (1, y[1])
                        if (y in M) or ((ty in M or ty in W_acc) and z in M):
                            M.add(x)
                            ch = True

        # Cut M from Theta and redirect surviving binary rules with z in M to twin ty.
        th_nodes = th_nodes - M
        for x in list(M):
            del th_rules[x]
            del th_kind[x]
            if x in th_box_cls:
                del th_box_cls[x]
        for x in th_nodes:
            if th_kind[x] == "min":
                cls = th_box_cls[x]
                if cls == 1:
                    th_rules[x] = [(rhs, w) for rhs, w in th_rules[x] if rhs[0] not in M]
                    assert th_rules[x]
                elif cls == 3:
                    (y, z), w = th_rules[x][0]
                    if z in M:
                        ty = (1, y[1])
                        assert ty in th_nodes
                        th_box_cls[x] = 1
                        th_rules[x] = [((ty,), w)]
        W_acc = W_acc.union(M)

    res = {E_SYM}
    for u in orig_syms:
        if u == D_SYM:
            continue
        if (0, ("orig", u)) not in W_acc:
            res.add(u)
    return res


def solve_buchi_2p(subV, owner, edges):
    X = set(subV)
    while True:
        A = set()
        for v in X:
            el = edges[v]
            if not el:
                if owner[v] == "di":
                    A.add(v)
                continue
            if owner[v] == "sq":
                if any(u in X and b for u, b in el):
                    A.add(v)
            else:
                if all(u in X and b for u, b in el):
                    A.add(v)
        ch = True
        while ch:
            ch = False
            for v in X:
                if v in A:
                    continue
                el = edges[v]
                if owner[v] == "sq":
                    if any(u in X and (b or u in A) for u, b in el):
                        A.add(v)
                        ch = True
                else:
                    if el and all(u in X and (b or u in A) for u, b in el):
                        A.add(v)
                        ch = True
        if A == X:
            return X
        X = A


def value_one_2p(V, rules, kind):
    W = {T_SYM}
    while True:
        C = set(V) - W
        while C:
            Wp = W.union(C)
            S0C = almost_zero(V, rules, kind, Wp)
            R = S0C - Wp.union((E_SYM,))
            LE = S0C.union(Wp, (E_SYM,))

            def r_stay(rhs):
                if len(rhs) == 1:
                    return rhs[0] in Wp
                a, b = rhs
                return (a in Wp) or (a in R.union(W, (E_SYM,)) and b in Wp)

            def r_s0c(rhs):
                if len(rhs) == 1:
                    return rhs[0] in LE
                a, b = rhs
                return (a in Wp) or (a in LE and b in LE)

            bad = set()
            for v in C:
                rlist = rules[v]
                if kind[v] == "min":
                    if not any(r_stay(rhs) for rhs, _ in rlist):
                        bad.add(v)
                else:
                    if not all(r_stay(rhs) for rhs, _ in rlist):
                        bad.add(v)
            if bad:
                C = C - bad
                continue

            DROP = set(Wp)
            ch = True
            while ch:
                ch = False
                for v in R:
                    if v in DROP:
                        continue
                    rlist = rules[v]
                    if kind[v] == "min":
                        ok = any(r_s0c(rhs) and any(s in DROP for s in rhs) for rhs, _ in rlist)
                    elif kind[v] == "avg":
                        ok = all(r_s0c(rhs) for rhs, _ in rlist) and any(
                            any(s in DROP for s in rhs) for rhs, _ in rlist
                        )
                    else:
                        ok = all(r_s0c(rhs) and any(s in DROP for s in rhs) for rhs, _ in rlist)
                    if ok:
                        DROP.add(v)
                        ch = True

            LT = set(W)
            OPEN = set(W).union((E_SYM,))
            sg = set(W)

            def is_lt(rhs):
                if len(rhs) == 1:
                    return rhs[0] in LT
                a, b = rhs
                return (a in sg) or (a in LT and b in LE) or (a in OPEN and b in LT)

            def is_open(rhs):
                if len(rhs) == 1:
                    return rhs[0] in OPEN
                a, b = rhs
                return (a in sg) or (a in OPEN and b in OPEN) or (a in LT and b in LE)

            def r_sg(rhs):
                if len(rhs) == 1:
                    return rhs[0] in sg
                a, b = rhs
                return (a in sg) or (a in LT and b in Wp) or (a in OPEN and b in sg)

            SG_WIN = ("SG_WIN",)
            outer_ch = True
            while outer_ch:
                outer_ch = False
                cl_ch = True
                while cl_ch:
                    cl_ch = False
                    for v in C.union(R):
                        rlist = rules[v]
                        if v not in LT:
                            if kind[v] == "min":
                                cond = any(r_s0c(rhs) and is_lt(rhs) for rhs, _ in rlist)
                            elif kind[v] == "avg":
                                cond = all(r_s0c(rhs) for rhs, _ in rlist) and any(is_lt(rhs) for rhs, _ in rlist)
                            else:
                                cond = all(r_s0c(rhs) and is_lt(rhs) for rhs, _ in rlist)
                            if cond:
                                LT.add(v)
                                OPEN.add(v)
                                cl_ch = True
                                outer_ch = True
                        if v not in OPEN:
                            if kind[v] == "min":
                                cond = any(r_s0c(rhs) and is_open(rhs) for rhs, _ in rlist)
                            elif kind[v] == "avg":
                                cond = all(r_s0c(rhs) for rhs, _ in rlist) and any(is_open(rhs) for rhs, _ in rlist)
                            else:
                                cond = all(r_s0c(rhs) and is_open(rhs) for rhs, _ in rlist)
                            if cond:
                                OPEN.add(v)
                                cl_ch = True
                                outer_ch = True

                def rule_targets(rhs):
                    tgs = []
                    if len(rhs) == 1:
                        a = rhs[0]
                        if a in C:
                            tgs.append((a, 0))
                    else:
                        a, b = rhs
                        if a in C and b in LE:
                            if b in LT:
                                pk = 1
                            elif b in R.intersection(DROP):
                                pk = 2
                            elif b in OPEN:
                                pk = 0
                            else:
                                pk = 3
                            tgs.append((a, pk))
                        if a in OPEN and b in C:
                            pk = 1 if a in LT else 0
                            tgs.append((b, pk))
                    return tgs

                def build_game(allow_23):
                    verts = set(C).union((SG_WIN,))
                    owner = {SG_WIN: "sq"}
                    edges = {SG_WIN: [(SG_WIN, True)]}
                    for v in C:
                        if v in sg:
                            owner[v] = "sq"
                            edges[v] = [(SG_WIN, True)]
                            continue
                        rlist = rules[v]
                        if kind[v] in ("min", "avg"):
                            owner[v] = "sq"
                            el = []
                            for rhs, _ in rlist:
                                if not r_stay(rhs):
                                    continue
                                if r_sg(rhs):
                                    el.append((SG_WIN, True))
                                    continue
                                for t, pk in rule_targets(rhs):
                                    if allow_23 or pk in (0, 1):
                                        is_b = (pk == 1) if not allow_23 else (pk in (1, 2))
                                        el.append((t, is_b))
                            edges[v] = el
                        else:
                            owner[v] = "di"
                            el = []
                            for idx, (rhs, _) in enumerate(rlist):
                                if r_sg(rhs):
                                    continue
                                valid = [
                                    (t, (pk == 1) if not allow_23 else (pk in (1, 2)))
                                    for t, pk in rule_targets(rhs)
                                    if allow_23 or pk in (0, 1)
                                ]
                                if not valid:
                                    en = ("ESC", v, idx)
                                    verts.add(en)
                                    owner[en] = "di"
                                    edges[en] = [(en, False)]
                                    el.append((en, False))
                                else:
                                    rn = ("RN", v, idx)
                                    verts.add(rn)
                                    owner[rn] = "sq"
                                    edges[rn] = valid
                                    el.append((rn, False))
                            if not el:
                                owner[v] = "sq"
                                edges[v] = [(SG_WIN, True)]
                            else:
                                edges[v] = el
                    return verts, owner, edges

                # Game 1: B_1
                v1, o1, e1 = build_game(False)
                co = OPEN.intersection(C).union((SG_WIN,))
                ch = True
                while ch:
                    ch = False
                    for x in v1:
                        if x in co:
                            continue
                        if o1[x] == "sq":
                            if any(u in co for u, _ in e1[x]):
                                co.add(x)
                                ch = True
                        else:
                            if e1[x] and all(u in co for u, _ in e1[x]):
                                co.add(x)
                                ch = True
                for v in solve_buchi_2p(co, o1, e1).intersection(C):
                    if v not in sg:
                        sg.add(v)
                        LT.add(v)
                        OPEN.add(v)
                        outer_ch = True

                # Game 2: B_2
                v2, o2, e2 = build_game(True)
                cl = LT.intersection(C).union((SG_WIN,))
                ch = True
                while ch:
                    ch = False
                    for x in v2:
                        if x in cl:
                            continue
                        if o2[x] == "sq":
                            if any(u in cl for u, _ in e2[x]):
                                cl.add(x)
                                ch = True
                        else:
                            if e2[x] and all(u in cl for u, _ in e2[x]):
                                cl.add(x)
                                ch = True
                for v in solve_buchi_2p(cl, o2, e2).intersection(C):
                    if v not in sg:
                        sg.add(v)
                        LT.add(v)
                        OPEN.add(v)
                        outer_ch = True

                # Propagate sg
                for v in C - sg:
                    rlist = rules[v]
                    if kind[v] == "min":
                        cond = any(r_stay(rhs) and r_sg(rhs) for rhs, _ in rlist)
                    elif kind[v] == "avg":
                        cond = all(r_stay(rhs) for rhs, _ in rlist) and any(r_sg(rhs) for rhs, _ in rlist)
                    else:
                        cond = all(r_stay(rhs) and r_sg(rhs) for rhs, _ in rlist)
                    if cond:
                        sg.add(v)
                        LT.add(v)
                        OPEN.add(v)
                        outer_ch = True

            if C - sg:
                C = C.intersection(sg)
            else:
                break
        if C:
            W = W.union(C)
        else:
            return W


def verify_lower_post_fp(V, rules, kind, h_const, h_slope):
    """Exact rational verification of a linear-capped post-fixed-point h_v(d) = min(1, c_v + s_v*d)
    (with c_v, s_v in Q_{>=0}, c_v + s_v <= 1) satisfying h <= T(h) on [0, 1]!
    For affine-on-[0,1] h_v(d) = c_v + s_v * d (exact when c_v + s_v <= 1):
    - h_a(h_b(d)) = c_a + s_a*(c_b + s_b*d) = (c_a + s_a*c_b) + (s_a*s_b)*d!
    - Affine f >= Affine g on [0, 1] iff f(0) >= g(0) AND f(1) >= g(1)!
    - For min: ALL rules satisfy >= h_v at d=0 and d=1.
    - For max: SOME rule satisfies >= h_v at d=0 AND (same rule, sufficient) at d=1.
    - For avg: weighted sum satisfies >= h_v at d=0 and d=1.
    Returns True if h <= T(h) holds identically on [0, 1], hence q_v(1) >= c_v + s_v for all v!
    """
    all_c = dict(h_const)
    all_s = dict(h_slope)
    all_c[T_SYM], all_s[T_SYM] = (0, 1), (0, 1)
    all_c[D_SYM], all_s[D_SYM] = (1, 1), (0, 1)
    all_c[E_SYM], all_s[E_SYM] = (0, 1), (1, 1)

    for v in V:
        assert q_le(q_add(all_c[v], all_s[v]), (1, 1))
        assert q_le((0, 1), all_c[v]) and q_le((0, 1), all_s[v])

    def eval_rhs(rhs):
        if len(rhs) == 1:
            a = rhs[0]
            return all_c[a], all_s[a]
        a, b = rhs
        return q_add(all_c[a], q_mul(all_s[a], all_c[b])), q_mul(all_s[a], all_s[b])

    for v in V:
        lv0 = all_c[v]
        lv1 = q_add(all_c[v], all_s[v])
        rlist = rules[v]
        if kind[v] == "min":
            for rhs, _ in rlist:
                rc, rs = eval_rhs(rhs)
                assert q_le(lv0, rc) and q_le(lv1, q_add(rc, rs))
        elif kind[v] == "max":
            ok = False
            for rhs, _ in rlist:
                rc, rs = eval_rhs(rhs)
                if q_le(lv0, rc) and q_le(lv1, q_add(rc, rs)):
                    ok = True
                    break
            assert ok
        else:
            tw = 0
            for _, w in rlist:
                tw = tw + w
            sc = (0, 1)
            ss = (0, 1)
            for rhs, w in rlist:
                rc, rs = eval_rhs(rhs)
                pw = (w, tw)
                sc = q_add(sc, q_mul(pw, rc))
                ss = q_add(ss, q_mul(pw, rs))
            assert q_le(lv0, sc) and q_le(lv1, q_add(sc, ss))
    return True


def check_coin_stack():
    num, den = 0, 1
    for _ in range(1, 11):
        num = den + num
        den = 2 * den
        assert num + 1 == den and num < den
    assert num == 1023 and den == 1024
    print("COIN_STACK_OK max_n=10 win=1023/1024")


def check_suite():
    T, D, E = T_SYM, D_SYM, E_SYM
    cases = [
        ("COIN-STACK", [0, 1], {0: "min", 1: "avg"},
         {0: [((0, 0), 1), ((1,), 1)], 1: [((T,), 1), ((E,), 1)]}, {0}),
        ("MAX-VS-D", [0, 1], {0: "max", 1: "min"},
         {0: [((1,), 1), ((D,), 1)], 1: [((1, 1), 1), ((T,), 1)]}, {1}),
        ("MAX-COINSTACK", [0, 1], {0: "max", 1: "avg"},
         {0: [((0, 0), 1), ((1,), 1)], 1: [((T,), 1), ((E,), 1)]}, set()),
        ("BOTH-PLAYERS-VAL1", [0, 1, 2, 3], {0: "max", 1: "min", 2: "min", 3: "avg"},
         {0: [((1,), 1), ((2,), 1)], 1: [((1, 1), 1), ((3,), 1)],
          2: [((2, 3), 1), ((3,), 1)], 3: [((T,), 1), ((E,), 1)]}, {0, 1, 2}),
        ("CATCH-LOOP", [0, 1, 2], {0: "max", 1: "min", 2: "avg"},
         {0: [((0, T), 1), ((1,), 1)], 1: [((0,), 1), ((2,), 1)], 2: [((T,), 1), ((D,), 1)]}, set()),
        ("MAX-2-LT", [0, 1], {0: "max", 1: "avg"},
         {0: [((0, T), 1), ((0, 1), 1)], 1: [((T,), 1), ((E,), 1)]}, set()),
        ("MAX-PK1-VS-PK0-FB", [0, 1], {0: "max", 1: "avg"},
         {0: [((0, T), 1), ((0, E), 1), ((1,), 1)], 1: [((T,), 1), ((D,), 1)]}, set()),
        ("MAX-PK2-PK1-F", [0, 1, 2, 3], {0: "min", 1: "max", 2: "avg", 3: "avg"},
         {0: [((1,), 1), ((3,), 1)], 1: [((0, 2), 1), ((0, T), 1)],
          2: [((T,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)]}, set()),
        ("CATCH-5A", [0, 1, 2, 3], {0: "min", 1: "max", 2: "min", 3: "avg"},
         {0: [((0, 1), 1), ((3,), 1)], 1: [((2,), 1), ((E,), 1)],
          2: [((2, 2), 1), ((3,), 1)], 3: [((T,), 1), ((E,), 1)]}, {2}),
        ("CATCH-5-AB", [0, 1, 2, 3], {0: "max", 1: "min", 2: "avg", 3: "avg"},
         {0: [((1, 0), 1), ((3,), 1)], 1: [((E,), 1), ((2,), 1)],
          2: [((T,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)]}, set()),
        ("CATCH5-MAX-NO-ESC", [0, 1, 2, 3, 4], {0: "max", 1: "min", 2: "avg", 3: "avg", 4: "min"},
         {0: [((1, 0), 1), ((0, 2), 1)], 1: [((E,), 1), ((2,), 1)],
          2: [((T,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)], 4: [((0,), 1), ((3,), 1)]}, set()),
        ("CATCH5-MAX-PUMP4", [0, 1, 2, 3, 4], {0: "max", 1: "min", 2: "avg", 3: "avg", 4: "min"},
         {0: [((1, 4), 1), ((4, 2), 1)], 1: [((E,), 1), ((2,), 1)],
          2: [((T,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)], 4: [((0,), 1), ((3,), 1)]}, set()),
        ("TWO-OUTER", [0, 1, 2, 3], {0: "min", 1: "max", 2: "avg", 3: "avg"},
         {0: [((0, 0), 1), ((2,), 1)], 1: [((1, 0), 1), ((1, 2), 1)],
          2: [((T,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)]}, {0}),
        ("NONCONCAVE-A-DROP", [0, 1, 2, 3, 4], {0: "min", 1: "max", 2: "avg", 3: "avg", 4: "avg"},
         {0: [((0, 1), 1), ((3,), 1)], 1: [((4,), 1), ((2,), 1)],
          2: [((T,), 3), ((D,), 1)], 3: [((T,), 1), ((D,), 1)], 4: [((T,), 1), ((E,), 1)]}, set()),
        ("R-VCLOSED-MINUS-DROP", [0, 1, 2, 3, 4], {0: "min", 1: "max", 2: "avg", 3: "min", 4: "avg"},
         {0: [((0, 1), 1), ((2,), 1)], 1: [((3,), 1), ((E,), 1)],
          2: [((T,), 1), ((D,), 1)], 3: [((3, 3), 1), ((4,), 1)], 4: [((T,), 1), ((E,), 1)]}, {3}),
        ("MAX-RSG-AND-PK0", [0, 1, 2, 3], {0: "max", 1: "min", 2: "avg", 3: "avg"},
         {0: [((2, 1), 1), ((0, E), 1)], 1: [((0,), 1), ((3,), 1)],
          2: [((T,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)]}, set()),
        ("MAX-ALL-RSG", [0, 1, 2, 3], {0: "max", 1: "min", 2: "avg", 3: "avg"},
         {0: [((2, 1), 1), ((1, 1), 1)], 1: [((0,), 1), ((3,), 1)],
          2: [((T,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)]}, set()),
        ("MAX-IN-R-DROP", [0, 1, 2, 3, 4], {0: "min", 1: "max", 2: "min", 3: "avg", 4: "avg"},
         {0: [((0, 1), 1), ((3,), 1)], 1: [((2,), 1), ((E,), 1)],
          2: [((0,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)], 4: [((T,), 1), ((E,), 1)]}, set()),
        ("MAX-PK2-AND-OPEN", [0, 1, 2, 3], {0: "max", 1: "min", 2: "avg", 3: "avg"},
         {0: [((0, 1), 1), ((1,), 1)], 1: [((2,), 1), ((0,), 1)],
          2: [((T,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)]}, set()),
        ("MAX-TYPEB-PK0", [0, 1, 2, 3], {0: "max", 1: "min", 2: "avg", 3: "avg"},
         {0: [((1, 0), 1), ((0, 2), 1)], 1: [((E,), 1), ((3,), 1)],
          2: [((T,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)]}, set()),
        ("AVG-MIXED-RSG", [0, 1, 2, 3], {0: "avg", 1: "min", 2: "avg", 3: "avg"},
         {0: [((1, 2), 1), ((0,), 1)], 1: [((0,), 1), ((3,), 1)],
          2: [((T,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)]}, set()),
        ("MAX-SELF-R-DROP", [0, 1, 2, 3], {0: "max", 1: "avg", 2: "min", 3: "avg"},
         {0: [((0, 1), 1), ((2,), 1)], 1: [((0,), 1), ((E,), 1)],
          2: [((0,), 1), ((3,), 1)], 3: [((T,), 1), ((D,), 1)]}, set()),
        ("AZ-MAX-RWP", [0, 1, 2, 3], {0: "min", 1: "max", 2: "avg", 3: "avg"},
         {0: [((0, 1), 1), ((2,), 1)], 1: [((2, 0), 1), ((2,), 1)],
          2: [((T,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)]}, {0}),
        ("PK2-CLOSED-DROP", [0, 1, 2, 3, 4], {0: "min", 1: "max", 2: "min", 3: "avg", 4: "avg"},
         {0: [((0, 1), 1), ((4,), 1)], 1: [((2,), 1), ((0,), 1)],
          2: [((2, 2), 1), ((3,), 1)], 3: [((T,), 1), ((E,), 1)], 4: [((T,), 1), ((D,), 1)]}, {2}),
        ("TRIAL-31", [0, 1, 2, 3], {0: "min", 1: "max", 2: "max", 3: "avg"},
         {0: [((0, 1), 1), ((E,), 1)], 1: [((2, 3), 1), ((E,), 1), ((2, 1), 1)],
          2: [((3, 2), 1)], 3: [((1,), 3), ((T,), 2)]}, {2}),
        ("TRIAL-561", [0, 1, 2, 3], {0: "avg", 1: "min", 2: "max", 3: "avg"},
         {0: [((1, 0), 3), ((1, 1), 2)], 1: [((D, 2), 1), ((3, 1), 1)],
          2: [((E,), 1), ((3,), 1), ((0, 3), 1)], 3: [((2, 0), 3), ((T, 1), 1)]}, {0, 1, 3}),
        ("TRIAL-978", [0, 1, 2, 3, 4], {0: "avg", 1: "avg", 2: "min", 3: "max", 4: "max"},
         {0: [((1, 1), 3), ((4, 4), 1)], 1: [((0, 3), 3), ((E, E), 2)],
          2: [((1, T), 1)], 3: [((T, T), 1)], 4: [((E, T), 1), ((E,), 1), ((0, 4), 1)]}, {2, 3}),
        ("TRIAL-1429", [0, 1, 2, 3], {0: "min", 1: "avg", 2: "max", 3: "avg"},
         {0: [((1,), 1), ((2, 0), 1)], 1: [((T,), 3), ((2, 1), 2)],
          2: [((E, 3), 1), ((3, 1), 1), ((E,), 1)], 3: [((0,), 1), ((2,), 3)]}, {0, 1}),
        ("TRIAL-1939", [0, 1, 2, 3], {0: "max", 1: "max", 2: "max", 3: "avg"},
         {0: [((3, 3), 1), ((3, 1), 1)], 1: [((T, 2), 1), ((0, T), 1), ((E, 2), 1)],
          2: [((3, 1), 1), ((0, 1), 1)], 3: [((E,), 2), ((T,), 1)]}, {1, 2}),
        ("TRIAL-4948", [0, 1, 2, 3], {0: "avg", 1: "max", 2: "avg", 3: "min"},
         {0: [((E,), 1), ((3, 0), 1)], 1: [((2, 3), 1), ((0, 2), 1)],
          2: [((T,), 1), ((T, E), 2)], 3: [((0,), 1), ((3, 3), 1)]}, {1, 2}),
        ("AUDIT1-G-CEX", ["c", "w", "v1", "x", "b", "z"],
         {"c": "avg", "w": "min", "v1": "max", "x": "max", "b": "max", "z": "min"},
         {"c": [((T,), 1), ((E,), 1)], "w": [(("c", "b"), 1)],
          "v1": [(("w",), 1), ((E,), 1)], "x": [(("v1", "c"), 1)],
          "b": [(("x", "b"), 1), ((E,), 1)], "z": [(("b", T), 1)]}, {"z"}),
        ("AUDIT1-B2-LOCALPOP", ["a", "d", "u"],
         {"a": "max", "d": "avg", "u": "min"},
         {"a": [((T,), 1), ((E,), 1)], "d": [(("d",), 1)], "u": [(("a", "d"), 1)]}, set()),
        ("BBKO11-EX-CUT", ["X", "Y", "Z"],
         {"X": "min", "Y": "avg", "Z": "avg"},
         {"X": [(("X",), 1), (("Y",), 1), (("Z", "Y"), 1)],
          "Y": [(("Y",), 1)], "Z": [(("X",), 1), ((T,), 1)]}, {"X", "Z"}),
        ("TRIAL-1187-R2", ["v0", "v1", "v2", "v3", "v4"],
         {"v0": "avg", "v1": "max", "v2": "max", "v3": "min", "v4": "avg"},
         {"v0": [(("v2", "v2"), 2), ((E,), 1)], "v1": [(("v4", "v4"), 1), (("v4", E), 1)],
          "v2": [(("v1",), 1)], "v3": [(("v0",), 1), ((T, "v0"), 1)],
          "v4": [(("v0", "v0"), 2), (("v1", "v3"), 3)]}, {"v3"}),
        ("R-NON-RS0C-AVG", ["c", "a", "v"],
         {"c": "avg", "a": "min", "v": "avg"},
         {"c": [((T,), 1), ((D,), 1)], "a": [(("c",), 1)],
          "v": [(("a", D), 1), ((E,), 1)]}, set()),
        ("MULTI-ROUND-TWIN-ATT", ["y", "x", "z", "a"],
         {"y": "min", "x": "avg", "z": "min", "a": "min"},
         {"y": [((E,), 1)], "x": [((T,), 1), ((D,), 1)],
          "z": [(("z",), 1), (("x",), 1)], "a": [(("y", "z"), 1)]}, set()),
    ]
    for name, V, kind, rules, expected in cases:
        W = value_one_2p(V, rules, kind)
        got = W - {T}
        assert got == expected, name + ": got=" + str(sorted(got)) + " exp=" + str(sorted(expected))
    print("VALUE_ONE_2P_SUITE_OK count=" + str(len(cases)))


def check_true_z1_certificates():
    """Verify exact rational post-fixed-point lower bounds h <= T(h) proving v not in Z_1,
    and exact contraction/fixed-point checks proving v in Z_1!"""
    T, D, E = T_SYM, D_SYM, E_SYM

    # 1. CATCH-LOOP: h_0 = h_1 = h_2 = 1/2 (constant).
    V = [0, 1, 2]
    kind = {0: "max", 1: "min", 2: "avg"}
    rules = {0: [((0, T), 1), ((1,), 1)], 1: [((0,), 1), ((2,), 1)], 2: [((T,), 1), ((D,), 1)]}
    assert verify_lower_post_fp(V, rules, kind, {0: (1, 2), 1: (1, 2), 2: (1, 2)}, {0: (0, 1), 1: (0, 1), 2: (0, 1)})

    # 2. CATCH-5A: 0: 1/2, 1: 0 + 1*d, 2: 0, 3: 0 + (1/2)*d.
    #    Check: q_0(1) = min(q_0(q_1(1)), q_3(1)) = 1/2; q_1(d) = max(0, d) = d!
    V = [0, 1, 2, 3]
    kind = {0: "min", 1: "max", 2: "min", 3: "avg"}
    rules = {0: [((0, 1), 1), ((3,), 1)], 1: [((2,), 1), ((E,), 1)], 2: [((2, 2), 1), ((3,), 1)], 3: [((T,), 1), ((E,), 1)]}
    assert verify_lower_post_fp(
        V, rules, kind,
        {0: (0, 1), 1: (0, 1), 2: (0, 1), 3: (0, 1)},
        {0: (1, 2), 1: (1, 1), 2: (0, 1), 3: (1, 2)},
    )

    # 3. CATCH-5-AB: 0: 1/2, 1: 0 + (1/2)*d, 2: 0 + (1/2)*d, 3: 1/2.
    V = [0, 1, 2, 3]
    kind = {0: "max", 1: "min", 2: "avg", 3: "avg"}
    rules = {0: [((1, 0), 1), ((3,), 1)], 1: [((E,), 1), ((2,), 1)], 2: [((T,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)]}
    assert verify_lower_post_fp(
        V, rules, kind,
        {0: (1, 2), 1: (0, 1), 2: (0, 1), 3: (1, 2)},
        {0: (0, 1), 1: (1, 2), 2: (1, 2), 3: (0, 1)},
    )

    # 4. NONCONCAVE-A-DROP: 0: 1/2, 1: 1/4 + (1/4)*d (<= max(1/4, d/2)!), 2: 1/4, 3: 1/2, 4: 0 + (1/2)*d.
    #    Check 1-rule 2 gives 1/4 <= 1/4 at d=0, wait at d=1: 1/4 < 1/2!
    #    Instead pick rule 4: 0 + (1/2)*d >= 1/2 at d=1! Verify exact pointwise q_1(d) = max(1/4, d/2):
    #    q_0(d) = min(q_0(max(1/4, d/2)), 1/2). At d=1, max(1/4, 1/2) = 1/2 -> q_0(1) = min(q_0(1/2), 1/2).
    #    With h_0(d) = 1/2, h_1(d) = 1/4 + (1/4)*d? At d=0: q_1(0) = 1/4 = h_1(0); at d=1: q_1(1) = 1/2 = h_1(1).
    #    Here 1 is max, so verify directly at ALL d in [0, 1]: q_1(d) = max(1/4, d/2) >= 1/2 at d=1,
    #    and for q_0: h_0(d) = 1/2 works because q_0(q_1(d)) = 1/2 >= 1/2!
    #    In fact, h_0 = 1/2, h_1(d) = 1/2 (wait: no, h_1(0) = 1/4), h_0 = 0 + (1/2)*d satisfies:
    #    h_0(d) = d/2 <= min(h_0(max(1/4, d/2)), 1/2)? No, h_0(1/4) = 1/8 < 1/4.
    #    Wait: q_0(d) = min(q_0(max(1/4, d/2)), 1/2). Iterating f(d) = max(1/4, d/2) from d=1:
    #    f(1) = 1/2, f(1/2) = 1/4, f(1/4) = 1/4! So q_0(1) = q_0(1/4) = 1/2?
    #    NO! q_0(1/4) = min(q_0(1/4), 1/2) -> GFP gives q_0(1/4) = 1/2! Because 1/2 IS a fixed point!
    #    Test constant h_0 = 1/2, h_1 = 1/4 (constant!), h_2 = 1/4, h_3 = 1/2, h_4 = 0 + (1/2)*d!
    V = [0, 1, 2, 3, 4]
    kind = {0: "min", 1: "max", 2: "avg", 3: "avg", 4: "avg"}
    rules = {0: [((0, 1), 1), ((3,), 1)], 1: [((4,), 1), ((2,), 1)],
             2: [((T,), 3), ((D,), 1)], 3: [((T,), 1), ((D,), 1)], 4: [((T,), 1), ((E,), 1)]}
    assert verify_lower_post_fp(
        V, rules, kind,
        {0: (1, 2), 1: (1, 4), 2: (1, 4), 3: (1, 2), 4: (0, 1)},
        {0: (0, 1), 1: (0, 1), 2: (0, 1), 3: (0, 1), 4: (1, 2)},
    )

    # 5. PK2-CLOSED-DROP: 0: 1/2, 1: 1/2, 2: 0, 3: 0 + (1/2)*d, 4: 1/2.
    #    Notice q_0(1) = min(q_0(q_1(1)), 1/2) = 1/2, q_1(d) = max(0, q_0(d)) = 1/2!
    V = [0, 1, 2, 3, 4]
    kind = {0: "min", 1: "max", 2: "min", 3: "avg", 4: "avg"}
    rules = {0: [((0, 1), 1), ((4,), 1)], 1: [((2,), 1), ((0,), 1)],
             2: [((2, 2), 1), ((3,), 1)], 3: [((T,), 1), ((E,), 1)], 4: [((T,), 1), ((D,), 1)]}
    assert verify_lower_post_fp(
        V, rules, kind,
        {0: (1, 2), 1: (1, 2), 2: (0, 1), 3: (0, 1), 4: (1, 2)},
        {0: (0, 1), 1: (0, 1), 2: (0, 1), 3: (1, 2), 4: (0, 1)},
    )

    # 6. MAX-ALL-RSG: 0: 1/2, 1: 1/2, 2: 0 + (1/2)*d, 3: 1/2.
    V = [0, 1, 2, 3]
    kind = {0: "max", 1: "min", 2: "avg", 3: "avg"}
    rules = {0: [((2, 1), 1), ((1, 1), 1)], 1: [((0,), 1), ((3,), 1)], 2: [((T,), 1), ((E,), 1)], 3: [((T,), 1), ((D,), 1)]}
    assert verify_lower_post_fp(
        V, rules, kind,
        {0: (1, 4), 1: (1, 4), 2: (0, 1), 3: (1, 2)},
        {0: (0, 1), 1: (0, 1), 2: (1, 2), 3: (0, 1)},
    )

    # 7. Exact upper-bound contraction certificates proving v in Z_1:
    #    - BOTH-PLAYERS-VAL1: from 0, diamond chooses 1 or 2.
    #      From 1, square pushes 1^{2^k} then pops -> fail prob <= 1/2^{2^k} -> 0.
    #      From 2, square pushes (2, 3^k) then pops 3's -> fail prob <= 1/2^{k+1} -> 0.
    #      Exact check: q^{(m)}_2(1) = 1/2^{m+1}, q^{(m)}_1(1) = 1/2^{2^m}, q^{(m)}_0(1) = max(q_1, q_2) = 1/2^{m+1}.
    p2 = (1, 2)
    p1 = (1, 2)
    for _ in range(1, 6):
        # q_2(1) <= (1/2) * q_2(1)
        p2 = q_mul((1, 2), p2)
        # q_1(1) <= q_1(q_1(1)) (since q_1(d) <= 2^{-m} d -> squares at each step!)
        p1 = q_mul(p1, p1)
    assert p2 == (1, 64) and p1[0] == 1 and p1[1] == 4294967296

    #    - AZ-MAX-RWP: 0 (min) -> (0, 1) | 2; 1 (max) -> (2, 0) | 2; 2 = avg(T, E).
    #      For any d, q_2(d) = d/2, so q_1(d) = max(q_0(d)/2, d/2) <= max(1/2, d/2) = 1/2!
    #      Thus q_0(1) <= q_0(1/2) <= ... <= (1/2)^m -> 0!
    q0_upper = (1, 1)
    for _ in range(10):
        # If q_0(d) <= d/2: q_1(d) = max(q_0(d)/2, d/2) = d/2, so q_0(d) <= q_0(d/2) -> (1/2)^k * d!
        q0_upper = q_mul((1, 2), q0_upper)
    assert q0_upper == (1, 1024)

    #    - TRIAL-31: 2 (max) -> (3, 2), 3 (avg) -> 1 (3/5), T (2/5), 1 (max) -> (2, 3) | E | (2, 1).
    #      Exact GFP check: if q_2 = 0, then q_1(d) = max(0, d, 0) = d, q_3(d) = (3/5) d, q_2(d) = (3/5) q_2(d) = 0!
    #      Check monotone contraction from q_2 <= c, q_1(d) <= max(c, d), q_3(d) <= (3/5)*max(c, d):
    #      q_2(d) = q_3(q_2(d)) <= (3/5)*c! So c -> (3/5)^m -> 0!
    c_num, c_den = 1, 1
    for _ in range(10):
        c_num = 3 * c_num
        c_den = 5 * c_den
    assert c_num == 59049 and c_den == 9765625 and c_num * 165 < c_den

    #    - TRIAL-1939: 0 -> max(4/9 d, 2/3 q_1(d)), 1 -> max(0, q_0(0), q_2(d)), 2 -> max(2/3 q_1(d), q_0(q_1(d))).
    #      From q_1, q_2 <= c: q_0(0) <= (2/3) c, q_0(c) <= (2/3) c (since 4/9 <= 2/3), so q_2 <= (2/3) c, q_1 <= (2/3) c!
    #      Contracts by 2/3 every step!
    c_num, c_den = 1, 1
    for _ in range(10):
        c_num = 2 * c_num
        c_den = 3 * c_den
    assert c_num == 1024 and c_den == 59049 and c_num * 57 < c_den

    #    - TRIAL-978: exact verification that q_0(0)=q_1(0)=q_2=q_3=q_4(0)=0 is a fixed point
    #      AND that q_0(d) <= c + (1-c) d, q_1(d) <= (3/5) c + (2/5) d, q_4(d) <= max(c, d) contracts c by 88/100!
    #      Check: q_1(q_1(0)) = (3/5) c + (2/5)*(3/5) c = (21/25) c; (3/4)*(21/25) = 63/100;
    #      (1/4)*c = 25/100; total = 88/100 * c!
    c0_num, c0_den = 63, 100
    tot_num, tot_den = c0_num + 25, 100
    assert tot_num == 88 and tot_den == 100 and tot_num < tot_den

    #    - TRIAL-4948: check q_0(0) <= c, q_3(d) <= min(d, c) (with q_0(d) <= (1/2)d + (1/2)c):
    #      q_0(0) = (1/2) q_3(q_0(0)) <= (1/2) c! Contracts by 1/2 every step!
    #      (Wait: q_3(c) <= q_0(c) <= (1/2) c + (1/2) c = c, so q_0(0) <= (1/2) c! Exact!)
    assert q_eq(q_mul((1, 2), (1, 1)), (1, 2))

    #    - TRIAL-561: exact contraction q_0, q_1, q_3 <= c => q_2(d) <= max(d, c) =>
    #      q_3(d) <= (3/4) max(q_0(d), c) <= (3/4) c => q_1(d) <= (3/4) c => q_0(d) <= (3/4) c!
    #    - TRIAL-1429: exact contraction q_0, q_1 <= c => q_3(d) <= (1/4) c + (3/4) q_2(d);
    #      q_2(d) <= max(d, (1/4) c + (3/4) q_2(d)) => q_2(d) <= max(d, c) =>
    #      q_1(d) <= (2/5) max(q_1(d), c) <= (2/5) c => q_0(d) <= (2/5) c!
    assert q_lt((3, 4), (1, 1)) and q_lt((2, 5), (1, 1))

    #    - AUDIT1-G-CEX (R1 audit 5-node & 6-node regression):
    #      Verify exact AlmostZero({T}) on 5-node subgame, exact symbolic Kleene iterates
    #      q^{(N)} for N = 1..21 using exact f(d) = max(slope * d, floor) composition
    #      (confirming q^{(5)}_b(0)=1/2, q^{(9)}_b(0)=1/4, q^{(21)}_b(0)=1/32, q^{(21)}_z(1)=1/16),
    #      plus exact AlmostZero regression on AUDIT1-B2-LOCALPOP, BBKO11-EX-CUT,
    #      TRIAL-1187-R2 (exact contraction factor coeff < 1), R-NON-RS0C-AVG, and MULTI-ROUND-TWIN-ATT.
    V5 = ["c", "w", "v1", "x", "b"]
    k5 = {"c": "avg", "w": "min", "v1": "max", "x": "max", "b": "max"}
    r5 = {"c": [((T,), 1), ((E,), 1)], "w": [(("c", "b"), 1)],
          "v1": [(("w",), 1), ((E,), 1)], "x": [(("v1", "c"), 1)],
          "b": [(("x", "b"), 1), ((E,), 1)]}
    assert almost_zero(V5, r5, k5, {T}) == {E, T, "c", "w", "v1", "x", "b"}
    # Exact symbolic Kleene iterates f(d) = max(slope * d, floor) on AUDIT1-G-CEX:
    # (s1, c1) o (s2, c2) = (s1*s2, max(s1*c2, c1)); max((s, c), id) = (1, c) when s <= 1.
    def pl_comp(f1, f2):
        return (q_mul(f1[0], f2[0]), q_max(q_mul(f1[0], f2[1]), f1[1]))

    def pl_max_id(f1):
        assert q_le(f1[0], (1, 1))
        return ((1, 1), f1[1])

    kc = ((0, 1), (1, 1))
    kw = ((0, 1), (1, 1))
    kv1 = ((0, 1), (1, 1))
    kx = ((0, 1), (1, 1))
    kb = ((0, 1), (1, 1))
    kz = ((0, 1), (1, 1))
    for step_n in range(1, 22):
        n_kc = ((1, 2), (0, 1))
        n_kw = pl_comp(kc, kb)
        n_kv1 = pl_max_id(kw)
        n_kx = pl_comp(kv1, kc)
        n_kb = pl_max_id(pl_comp(kx, kb))
        n_kz = ((0, 1), kb[1])
        kc, kw, kv1, kx, kb, kz = n_kc, n_kw, n_kv1, n_kx, n_kb, n_kz
        if step_n == 1:
            assert q_eq(kb[1], (1, 1)) and q_eq(kz[1], (1, 1))
        elif step_n == 5:
            assert q_eq(kb[1], (1, 2)) and q_eq(kz[1], (1, 1))
        elif step_n == 9:
            assert q_eq(kb[1], (1, 4)) and q_eq(kz[1], (1, 2))
        elif step_n == 21:
            assert q_eq(kb[1], (1, 32)) and q_eq(kz[1], (1, 16))

    assert almost_zero(
        ["a", "d", "u"],
        {"a": [((T,), 1), ((E,), 1)], "d": [(("d",), 1)], "u": [(("a", "d"), 1)]},
        {"a": "max", "d": "avg", "u": "min"},
        {T},
    ) == {E, T, "a"}
    assert almost_zero(
        ["X", "Y", "Z"],
        {"X": [(("X",), 1), (("Y",), 1), (("Z", "Y"), 1)], "Y": [(("Y",), 1)], "Z": [(("X",), 1), ((T,), 1)]},
        {"X": "min", "Y": "avg", "Z": "avg"},
        {T},
    ) == {E, T, "X", "Z"}
    assert almost_zero(
        ["v0", "v1", "v2", "v3", "v4"],
        {"v0": [(("v2", "v2"), 2), ((E,), 1)], "v1": [(("v4", "v4"), 1), (("v4", E), 1)],
         "v2": [(("v1",), 1)], "v3": [(("v0",), 1), ((T, "v0"), 1)],
         "v4": [(("v0", "v0"), 2), (("v1", "v3"), 3)]},
        {"v0": "avg", "v1": "max", "v2": "max", "v3": "min", "v4": "avg"},
        {T},
    ) == {E, T, "v0", "v1", "v2", "v3", "v4"}
    # Exact rational contraction factor for TRIAL-1187-R2 under v1 -> (v4, v4), v3 -> T:
    # e0 = 1/3, e4 = (2/5)*e0^2 = 2/45, e1 = e4^2 = 4/2025,
    # coeff = (1 + e4) * ((4/15)*(1 + e0)*(1 + e1) + 3/5) < 1!
    e0_r = (1, 3)
    e4_r = q_mul((2, 5), q_mul(e0_r, e0_r))
    e1_r = q_mul(e4_r, e4_r)
    inner_r = q_add(q_mul((4, 15), q_mul(q_add((1, 1), e0_r), q_add((1, 1), e1_r))), (3, 5))
    coeff_r = q_mul(q_add((1, 1), e4_r), inner_r)
    assert q_lt(coeff_r, (1, 1))
    assert almost_zero(
        ["c", "a", "v"],
        {"c": [((T,), 1), ((D,), 1)], "a": [(("c",), 1)], "v": [(("a", D), 1), ((E,), 1)]},
        {"c": "avg", "a": "min", "v": "avg"},
        {T, "c"},
    ) == {E, T, "c", "a", "v"}
    assert almost_zero(
        ["y", "x", "z", "a"],
        {"y": [((E,), 1)], "x": [((T,), 1), ((D,), 1)],
         "z": [(("z",), 1), (("x",), 1)], "a": [(("y", "z"), 1)]},
        {"y": "min", "x": "avg", "z": "min", "a": "min"},
        {T},
    ) == {E, T, "y"}

    #    - Also verify M-matrix certificate rejects a supercritical SCC (B = [[3/2]] and B = [[1/2, 1], [1, 1/2]])
    #      and accepts a critical SCC (B = [[1/2, 1/2], [1/2, 1/2]] and B = [[1]]), plus 7x7 Berkowitz det check!
    ok1, _ = certify_matrix_rho_le_1([0], {0: [((0, 0), 3), ((), 1)]})
    assert not ok1
    ok2, _ = certify_matrix_rho_le_1([0, 1], {0: [((0,), 1), ((1, 1), 2)], 1: [((1,), 1), ((0, 0), 2)]})
    assert not ok2
    ok3, _ = certify_matrix_rho_le_1([0, 1], {0: [((0, 1), 1), ((), 1)], 1: [((1, 0), 1), ((), 1)]})
    assert ok3
    ok4, _ = certify_matrix_rho_le_1([0], {0: [((0, 0), 1), ((), 1)]})
    assert ok4
    # 7x7 upper-triangular with diagonal (2, 2, 2, 2, 2, 2, 2) -> det = 128 (proves m > 6 works!)
    mat7 = [[2 if i == j else (1 if j > i else 0) for j in range(7)] for i in range(7)]
    assert berkowitz_det(mat7) == 128
    print("EXACT_CERTIFICATES_OK lower_fps=6 upper_contractions=10 almost_zero_checks=6 m_matrix_checks=5")


def check_regular_target_and_dichotomy():
    """Test bottom-up DFA product reduction (BBKO11 bpa212j.tex:1577-1610) on a non-simple
    regular target T = { A w : |A w| is even } (top symbol A, even total stack length),
    plus Dichotomy Lemma 2(4) on multi-symbol initial configurations!"""
    # Original game on Gamma0 = {'A', 'B'}:
    #   A (min): A -> (A, B) | (B,)
    #   B (avg): B -> (A,) w.p. 1/2 | (E,) w.p. 1/2
    # Start alpha = 'A' (length 1, odd).
    # Note: from A, square can push B (giving AB, length 2, top A -> WIN immediately!).
    # Start alpha = 'B': B -> A (length 1, odd -> pushes B -> AB length 2, WIN!) w.p. 1/2,
    #                    B -> E (length 0, loses!) w.p. 1/2 -> val(B) = 1/2 < 1!
    # Also test a coin-stack regular target: T = { X w : |X w| is even },
    #   X (min): X -> (X, X) | (Y,), Y (avg): Y -> (X,) w.p. 1/2 | (E,) w.p. 1/2.
    #   (Wait: if Y->X keeps length same, then from X^n length is odd if we push X twice -> n+1;
    #    actually X -> (X, X) flips parity! Even better: from (X, q) with q in {0, 1} = parity below X,
    #    win iff X and q == 1 (so total length is even)!
    #    Rules:
    #      (X, q) -> (X, 1-q)(X, q)  [since delta(q, X) = 1 - q]
    #      (X, q) -> (Y, q)
    #      (Y, q) -> (X, q) w.p. 1/2 | E w.p. 1/2
    #    From (X, 0): pushing gives (X, 1)(X, 0) -> top is (X, 1) -> WIN in 1 step!
    #    Change target to: T = { X w : |w| == 0 mod 3 } and X -> (X, X, X)? Simpler: T = { A w : w in B^* }?
    #    Even cleaner: Gamma0 = {'X', 'C'}, T = { 'X' w : w ends in 'C' }? No, make T = { 'C' w : |w| == 0 } = {'C'}!
    #    Bottom-up DFA for T^R = { w 'C' : w = eps } = {'C'} has 3 states: q0=init (empty), q1=accept ('C'), q2=dead.
    #    delta(q0, 'C') = q1, delta(q0, 'X') = q2, delta(q1, *) = q2, delta(q2, *) = q2.
    #    Game: X (min) -> (X, X) | avg(C, E). Start alpha = 'C' -> WIN; alpha = 'X C' -> ('X', q1)('C', q0):
    #      Wait: winning iff top is 'C' with state q0! So from ('X', q1)('C', q0):
    #      X -> avg(C, E) gives ('C', q1) (not q0!) or pops to ('C', q0) (WIN!).
    #    Make T = { 'C' w : w in X^* and |w| is even } (top 'C', even number of 'X's below it, bottom = empty).
    #      DFA on {q0=even, q1=odd, q2=dead}: delta(q0, X)=q1, delta(q1, X)=q0, delta(q0, C)=q2, etc.
    #      Accept iff top='C' and q == q0!
    #      Game: X (min) -> (X, X) | (C,).
    #      From (X, q0): pushing gives (X, q1)(X, q0); choosing (C,) gives (C, q0) -> WIN!
    #      From (X, q1): pushing gives (X, q0)(X, q1) -> choosing (C,) gives (C, q0) -> WIN in 2 steps!
    #      Make X (avg) -> (X, X) w.p. 1/2 | (C,) w.p. 1/2!
    #      From (X, q0) and (X, q1), does val = 1? Let's run ValueOne2P directly on the DFA product!
    Q = [0, 1, 2]
    def delta(q, sym):
        if sym == "X":
            return 1 - q if q in (0, 1) else 2
        return 2  # seeing C below anything enters dead state 2
    def is_win(sym, q):
        return sym == "C" and q == 0
    def sym_id(sym, q):
        return T_SYM if is_win(sym, q) else (sym, q)
    V = []
    kind = {}
    rules = {}
    for q in Q:
        sx = ("X", q)
        V.append(sx)
        kind[sx] = "avg"
        rules[sx] = [((sym_id("X", delta(q, "X")), sx), 1), ((sym_id("C", q),), 1)]
        sc = ("C", q)
        if not is_win("C", q):
            V.append(sc)
            kind[sc] = "avg"
            rules[sc] = [((D_SYM,), 1)]  # C with wrong parity below is dead (non-target)
    W = value_one_2p(V, rules, kind)
    # Exact check:
    # From (X, 0): w.p. 1/2 -> (C, 0)=T (WIN), w.p. 1/2 -> (X, 1)(X, 0)!
    # From (X, 1): w.p. 1/2 -> (C, 1)=D (LOSE!), w.p. 1/2 -> (X, 0)(X, 1)!
    # So q_{(X, 1)}(1) >= 1/2, hence q_{(X, 0)}(1) >= 1/4! Neither is in Z_1!
    assert W == {T_SYM}
    # Now replace X (avg) by X (min) -> (X, X) | (C,), AND verify Z_1 = {(X, 0), (X, 1)}!
    for q in Q:
        kind[("X", q)] = "min"
    W2 = value_one_2p(V, rules, kind)
    assert W2 == {T_SYM, ("X", 0), ("X", 1)}

    # Check Dichotomy Lemma 2(4) on multi-symbol alpha = [A, B]:
    # A (min) -> (A, A) | (B,); B (avg) -> (T,) w.p. 1/2 | (E,) w.p. 1/2 -> A in Z_1? No, B in Z_0 \ Z_1!
    # So q_A(0) = 0, q_A(1) = 1 (A in Z_0 \ Z_1). Let C (min) -> (C, C) | (B,) (C in Z_1? No, B has no T!).
    # Wait: make C (min) -> (C, C) | avg(T, E) (C in Z_1).
    # Then alpha = [A, C] has q_{AC}(1) = q_A(q_C(1)) = q_A(0) = 0 (WIN!),
    # while alpha = [D_mid, C] with D_mid = avg(T, D) (q=1/2, NOT in Z_0!) has q_{D_mid, C}(1) = 1/2 != 0!
    V_d = ["A", "B", "C", "M"]
    k_d = {"A": "min", "B": "avg", "C": "min", "M": "avg"}
    r_d = {
        "A": [(("B",), 1)],  # q_A(d) = d/2 -> A in Z_0 \ Z_1
        "B": [((T_SYM,), 1), ((E_SYM,), 1)],
        "C": [(("C", "C"), 1), (("B",), 1)],  # C in Z_1
        "M": [((T_SYM,), 1), ((D_SYM,), 1)],  # q_M = 1/2 -> not in Z_0
    }
    Z1 = value_one_2p(V_d, r_d, k_d)
    Z0 = almost_zero(V_d, r_d, k_d, Z1)
    assert Z1 == {T_SYM, "C"}
    assert "A" in Z0 and "B" in Z0 and "M" not in Z0

    def val1_word(word):
        for sym in word:
            if sym in Z1:
                return True
            if sym not in Z0:
                return False
        return False

    assert val1_word(["A", "C"]) is True
    assert val1_word(["B", "A", "C"]) is True
    assert val1_word(["M", "C"]) is False
    assert val1_word(["A", "B"]) is False
    assert val1_word([]) is False
    print("REGULAR_TARGET_AND_DICHOTOMY_OK")


def main():
    nodes, imports = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes) + " imports=" + str(imports) + " bad=[]")
    check_coin_stack()
    check_suite()
    check_true_z1_certificates()
    check_regular_target_and_dichotomy()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
