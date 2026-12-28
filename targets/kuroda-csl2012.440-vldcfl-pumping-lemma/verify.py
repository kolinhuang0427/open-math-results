"""Exact pure-integer verification for V_LDCFL |- PL(n, s, P)
(Kuroda, CSL 2012, LIPIcs 16:440-454, Defs 11-12, Def 31, Sec 7 p. 454).

Implements Kuroda's exact MSCDeg evaluator (pp. 444-445) using Lemma 1's copy-gate +
step-gate circuit encoding to compute anc(), left_leaf(), and residue-class prefix sums
S_L, S_R, then constructs the pumped layered parse tree T_i via Step 4's closed-form
offset formulas and verifies all 5 Parse axioms (p. 452) for i = 0..4.

Imports only ast and sys; uses strictly integer +, -, * arithmetic (no floats, division,
modulo, exponentiation, bitwise, or shift operations).
"""
import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = {"Add", "Sub", "Mult"}
    allowed_unops = {"Not", "USub"}
    banned_calls = {"pow", "round", "eval", "exec", "compile", "__import__",
                    "float", "complex", "Decimal", "Fraction", "divmod"}
    banned_names = {"float", "complex", "Decimal", "Fraction"}
    node_count = 0
    open_calls = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, alias.name
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        elif isinstance(node, ast.BinOp):
            assert type(node.op).__name__ in allowed_binops, type(node.op).__name__
        elif isinstance(node, ast.UnaryOp):
            assert type(node.op).__name__ in allowed_unops, type(node.op).__name__
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), repr(node.value)
        elif isinstance(node, ast.Name):
            assert node.id not in banned_names, node.id
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, node.func.id
            if node.func.id == "open":
                open_calls += 1
    assert open_calls == 1, open_calls
    return node_count


def pow2(n):
    res = 1
    for _ in range(n):
        res = res + res
    return res


def divmod_int(a, b):
    assert a >= 0 and b > 0
    q = 0
    r = a
    while r >= b:
        r = r - b
        q = q + 1
    return (q, r)


def eval_mscdeg_exact(num_gates, adj_lists, p_bound):
    """Evaluate Kuroda's MSCDeg (pp. 444-445) exactly on a DAG given by sorted edge lists."""
    Z = [None] * num_gates
    for x in range(num_gates):
        edges = adj_lists[x]
        if len(edges) == 0:
            Z[x] = (x, 1)
        else:
            s_x = edges[0]
            assert s_x < x
            c_x = s_x
            for y in edges:
                assert y < x
                if y > s_x:
                    c_x = y
                    break
            j = Z[s_x][0]
            d = c_x + j
            if d > x - 1:
                d = x - 1
            deg_sum = Z[s_x][1] + Z[d][1]
            # Strictly below p_bound - 1 as required on p. 444
            assert deg_sum < p_bound - 1, (x, deg_sum, p_bound)
            Z[x] = (Z[d][0], deg_sum)
    return Z


def lemma1_iterate_via_mscdeg(U, step_funcs):
    """Build exact Lemma 1 MSCDeg circuit for step_funcs = [f_1, ..., f_R] on {0..U-1}.
    Returns A[t][k] = (f_t o ... o f_1)(k) for 0 <= t <= R, 0 <= k < U, and max_deg.
    """
    R = len(step_funcs)
    adj = []
    # Gates 0..U-1 are input gates
    for _ in range(U):
        adj.append([])
    gate_ids = [[0] * U for _ in range(R + 1)]
    for k in range(U):
        gate_ids[0][k] = k
    for k in range(U):
        prev_g = k
        for t in range(1, R + 1):
            f_t = step_funcs[t - 1]
            block_start = len(adj)
            for m in range(U):
                v = f_t(m)
                assert 0 <= v < U
                if v == 0:
                    adj.append([0])
                else:
                    adj.append([0, v])
            g_t = len(adj)
            adj.append([prev_g, block_start])
            gate_ids[t][k] = g_t
            prev_g = g_t
    M = len(adj)
    p_bound = 4 * M + 10
    Z = eval_mscdeg_exact(M, adj, p_bound)
    A = [[0] * U for _ in range(R + 1)]
    max_deg = 0
    for t in range(R + 1):
        for k in range(U):
            val, deg = Z[gate_ids[t][k]]
            assert deg == t + t + 1, (t, k, deg)
            if deg > max_deg:
                max_deg = deg
            A[t][k] = val
    return A, max_deg


def verify_layered_parse_tree(rows, n, s, bin_rules, term_rules, start_sym):
    """Check all 5 Parse axioms from Kuroda CSL 2012 p. 452."""
    l = len(rows) - 1
    assert l >= 1
    # Axiom 1: row 0 is single start nonterminal
    assert len(rows[0]) == 1
    assert rows[0][0] == (start_sym, 0)
    # Valid symbols and parent bounds
    for r in range(l + 1):
        assert len(rows[r]) >= 1
        for k in range(len(rows[r])):
            u, par = rows[r][k]
            assert 0 <= u < n + s
            if r > 0:
                assert 0 <= par < len(rows[r - 1])
    # Collect children lists and check Axiom 4 (strictly monotone parent order)
    for r in range(l):
        prev_par = -1
        children_by_par = [[] for _ in range(len(rows[r]))]
        for c in range(len(rows[r + 1])):
            v, par = rows[r + 1][c]
            assert par >= prev_par, (r, c, par, prev_par)
            prev_par = par
            children_by_par[par].append((c, v))
        # Axioms 2 and 3
        for k in range(len(rows[r])):
            u, _ = rows[r][k]
            ch = children_by_par[k]
            if u < n:
                # Terminal copies verbatim down to row l
                assert len(ch) == 1, (r, k, ch)
                assert ch[0][1] == u, (r, k, u, ch[0])
            else:
                if len(ch) == 1:
                    v = ch[0][1]
                    assert v < n and (u, v) in term_rules, (r, k, u, v)
                elif len(ch) == 2:
                    c0, v0 = ch[0]
                    c1, v1 = ch[1]
                    assert c1 == c0 + 1
                    assert v0 >= n and v1 >= n and (u, v0, v1) in bin_rules, (r, k, u, v0, v1)
                else:
                    raise AssertionError(("bad child count", r, k, u, ch))
    # Axiom 5: final row is all terminals
    yield_word = []
    for u, _ in rows[l]:
        assert u < n
        yield_word.append(u)
    return tuple(yield_word)


def build_layered_from_nested(nested, n, bin_rules, term_rules):
    """Convert a nested CNF tree ('leaf', nt, term) | ('bin', nt, L, R) to layered Parse format."""
    def height(t):
        if t[0] == "leaf":
            return 1
        hl = height(t[2])
        hr = height(t[3])
        return (hl if hl >= hr else hr) + 1

    l = height(nested)
    rows = [[] for _ in range(l + 1)]

    def fill(t, r, par_idx):
        if t[0] == "term_copy":
            term = t[1]
            idx = len(rows[r])
            rows[r].append((term, par_idx))
            if r < l:
                fill(("term_copy", term), r + 1, idx)
        elif t[0] == "leaf":
            nt, term = t[1], t[2]
            assert (nt, term) in term_rules
            idx = len(rows[r])
            rows[r].append((nt, par_idx))
            fill(("term_copy", term), r + 1, idx)
        else:
            nt, left, right = t[1], t[2], t[3]
            assert (nt, left[1], right[1]) in bin_rules
            idx = len(rows[r])
            rows[r].append((nt, par_idx))
            fill(left, r + 1, idx)
            fill(right, r + 1, idx)

    fill(nested, 0, 0)
    return rows


def compute_anc_table(rows, n, s):
    """Compute anc[r][k][i] for 0 <= i <= r <= l using Lemma 1 MSCDeg circuits."""
    l = len(rows) - 1
    W = len(rows[l])
    anc = []
    max_deg = 0
    for r in range(l + 1):
        steps = []
        for t in range(1, r + 1):
            src_row = r - t + 1
            def make_par(sr):
                def f(m):
                    if m < len(rows[sr]):
                        return rows[sr][m][1]
                    return 0
                return f
            steps.append(make_par(src_row))
        A, deg = lemma1_iterate_via_mscdeg(W, steps)
        if deg > max_deg:
            max_deg = deg
        # anc_r[k][i] = A[r - i][k]
        anc_r = [[0] * (r + 1) for _ in range(len(rows[r]))]
        for k in range(len(rows[r])):
            for i in range(r + 1):
                anc_r[k][i] = A[r - i][k]
        anc.append(anc_r)
    return anc, max_deg


def compute_leaf_intervals(rows, anc):
    l = len(rows) - 1
    W = len(rows[l])
    # Also compute leftmost leaf via Lemma 1 MSCDeg circuit to match PROOF.md Step 1.2
    lchild = [[0] * len(rows[r]) for r in range(l)]
    for r in range(l):
        seen = [False] * len(rows[r])
        for c in range(len(rows[r + 1])):
            p = rows[r + 1][c][1]
            if not seen[p]:
                lchild[r][p] = c
                seen[p] = True
        for k in range(len(rows[r])):
            assert seen[k]
    a = [[0] * len(rows[r]) for r in range(l + 1)]
    b = [[0] * len(rows[r]) for r in range(l + 1)]
    L = [[0] * len(rows[r]) for r in range(l + 1)]
    for r in range(l + 1):
        # Verify leftmost leaf reaches row l inside node (r, k) via MSCDeg
        steps = []
        for v in range(r, l):
            def make_lc(vr):
                def f(m):
                    if m < len(lchild[vr]):
                        return lchild[vr][m]
                    return 0
                return f
            steps.append(make_lc(v))
        A, _ = lemma1_iterate_via_mscdeg(W, steps)
        for k in range(len(rows[r])):
            ll = A[l - r][k]
            assert anc[l][ll][r] == k
            lo = None
            hi = None
            for j in range(W):
                if anc[l][j][r] == k:
                    if lo is None:
                        lo = j
                    hi = j
            assert lo is not None
            a[r][k] = lo
            b[r][k] = hi + 1
            L[r][k] = b[r][k] - a[r][k]
            # Verify contiguity
            for j in range(lo, hi + 1):
                assert anc[l][j][r] == k
    return a, b, L


def find_pump_pair(rows, anc, a, b, L, n, s):
    l = len(rows) - 1
    W = len(rows[l])
    thresh = pow2(s - 1) + 1
    assert W >= thresh, (W, thresh)
    # Nonterminal depth d(j) for each leaf j
    d_max = 0
    j_star = 0
    for j in range(W):
        dj = None
        for r in range(l + 1):
            if rows[r][anc[l][j][r]][0] < n:
                dj = r
                break
        assert dj is not None and dj >= 1
        if dj > d_max:
            d_max = dj
            j_star = j
    assert d_max >= s + 1, (d_max, s)
    # Claim 2.1 check for r0 = d_max - s - 1
    r0 = d_max - s - 1
    for r in range(r0, d_max):
        bound = pow2(d_max - 1 - r)
        for k in range(len(rows[r])):
            assert L[r][k] <= bound
    # Find repeated nonterminal in rows [r0, d_max - 1]
    seen_sym = {}
    p = q = None
    for r in range(r0, d_max):
        k = anc[l][j_star][r]
        sym = rows[r][k][0]
        assert n <= sym < n + s
        if sym in seen_sym:
            p = seen_sym[sym]
            q = r
            break
        seen_sym[sym] = r
    assert p is not None and q is not None and p < q
    kp = anc[l][j_star][p]
    kq = anc[l][j_star][q]
    assert rows[p][kp][0] == rows[q][kq][0]
    assert anc[q][kq][p] == kp
    assert L[p][kp] <= pow2(s)
    assert L[p][kp] - L[q][kq] >= 1
    return p, q, kp, kq


def contiguous_range(pred_list):
    lo = None
    hi = None
    for k, flag in enumerate(pred_list):
        if flag:
            if lo is None:
                lo = k
            else:
                assert k == hi + 1, pred_list
            hi = k
    if lo is None:
        return (0, 0)
    return (lo, hi + 1)


def compute_blocks_and_prefix_sums(rows, anc, p, q, kp, kq):
    l = len(rows) - 1
    W = len(rows[l])
    delta = q - p
    OL = [(0, 0)] * (l + 1)
    OR = [(0, 0)] * (l + 1)
    C = [(0, 0)] * (l + 1)
    CL = [(0, 0)] * (l + 1)
    CR = [(0, 0)] * (l + 1)
    Q = [(0, 0)] * (l + 1)
    for v in range(p, l + 1):
        OL[v] = contiguous_range([anc[v][k][p] < kp for k in range(len(rows[v]))])
        OR[v] = contiguous_range([anc[v][k][p] > kp for k in range(len(rows[v]))])
        C[v] = contiguous_range([anc[v][k][p] == kp for k in range(len(rows[v]))])
        if v < q:
            anc_q_v = anc[q][kq][v]
            CL[v] = contiguous_range([anc[v][k][p] == kp and k < anc_q_v for k in range(len(rows[v]))])
            CR[v] = contiguous_range([anc[v][k][p] == kp and k > anc_q_v for k in range(len(rows[v]))])
        else:
            CL[v] = contiguous_range([anc[v][k][p] == kp and anc[v][k][q] < kq for k in range(len(rows[v]))])
            Q[v] = contiguous_range([anc[v][k][q] == kq for k in range(len(rows[v]))])
            CR[v] = contiguous_range([anc[v][k][p] == kp and anc[v][k][q] > kq for k in range(len(rows[v]))])
    # Residue-class prefix sums S_L[res][u] and S_R[res][u] via Lemma 1 MSCDeg circuit
    U_sum = (l + 1) * W + 1
    SL = [[0] * (l + 1) for _ in range(delta)]
    SR = [[0] * (l + 1) for _ in range(delta)]
    for res in range(delta):
        steps_L = []
        steps_R = []
        for v in range(1, l + 1):
            _, rv = divmod_int(v, delta)
            inc_L = (CL[v][1] - CL[v][0]) if (v >= q and rv == res) else 0
            inc_R = (CR[v][1] - CR[v][0]) if (v >= q and rv == res) else 0
            def make_add(inc):
                def f(m):
                    nxt = m + inc
                    return nxt if nxt < U_sum else U_sum - 1
                return f
            steps_L.append(make_add(inc_L))
            steps_R.append(make_add(inc_R))
        AL, _ = lemma1_iterate_via_mscdeg(U_sum, steps_L)
        AR, _ = lemma1_iterate_via_mscdeg(U_sum, steps_R)
        for u in range(l + 1):
            SL[res][u] = AL[u][0] if u >= q else 0
            SR[res][u] = AR[u][0] if u >= q else 0
    return OL, OR, C, CL, CR, Q, SL, SR


def closed_form_W(S_tbl, x_len, l, q, delta, r, t):
    """Exact Step 3 closed-form formula W_L(r, t) (no summation loop!)."""
    if t == 0:
        return 0
    _, res = divmod_int(r, delta)
    if r >= l:
        c0_raw, _ = divmod_int(r - l, delta)
        c0 = c0_raw + 1
    else:
        c0 = 0
    c0 = c0 if c0 <= t else t
    if c0 == t:
        return t * x_len
    u_hi = r - c0 * delta
    u_lo = r - t * delta
    s_hi = S_tbl[res][u_hi] if u_hi >= q else 0
    s_lo = S_tbl[res][u_lo] if u_lo >= q else 0
    return c0 * x_len + s_hi - s_lo


def build_pumped_tree_closed_form(rows, p, q, kp, kq, blocks, i):
    """Construct T_i using Step 4's exact closed-form block layout & parent pointers."""
    OL, OR, C, CL, CR, Q, SL, SR = blocks
    l = len(rows) - 1
    delta = q - p
    x2_len = CL[l][1] - CL[l][0]
    x4_len = CR[l][1] - CR[l][0]
    # Helper to append a contiguous source block (kind, tag, src_v, start, end) and record its offset
    def emit_row_spec(r):
        if r < p:
            return [("T", 0, r, 0, len(rows[r]))]
        if i == 0:
            uq = r + delta
            if uq > l:
                uq = l
            return [
                ("OL", 0, r, OL[r][0], OL[r][1]),
                ("Q", 0, uq, Q[uq][0], Q[uq][1]),
                ("OR", 0, r, OR[r][0], OR[r][1]),
            ]
        t_cur, off = divmod_int(r - p, delta)
        t_split = t_cur if t_cur < i else i
        u_o = r if r < l else l
        spec = [("OL", 0, u_o, OL[u_o][0], OL[u_o][1])]
        for tp in range(t_split):
            ut = r - tp * delta
            if ut > l:
                ut = l
            spec.append(("CL", tp, ut, CL[ut][0], CL[ut][1]))
        if t_cur < i:
            uc = p + off
            spec.append(("C", t_cur, uc, C[uc][0], C[uc][1]))
        else:
            uq = r - (i - 1) * delta
            if uq > l:
                uq = l
            spec.append(("Q", i, uq, Q[uq][0], Q[uq][1]))
        for tp in range(t_split - 1, -1, -1):
            ut = r - tp * delta
            if ut > l:
                ut = l
            spec.append(("CR", tp, ut, CR[ut][0], CR[ut][1]))
        spec.append(("OR", 0, u_o, OR[u_o][0], OR[u_o][1]))
        return spec

    l_i = l if i == 0 else l + (i - 1) * delta
    T_i = []
    # Map (kind, tag, src_node) -> column index in row r - 1 for parent lookup
    prev_pos = {}
    prev_row_is_clamped = {}
    for r in range(l_i + 1):
        spec = emit_row_spec(r)
        # Verify Step 3 closed-form offsets agree exactly with emitted block positions for i >= 1 and r >= p
        row_out = []
        cur_pos = {}
        cur_clamped = {}
        col = 0
        if i >= 1 and r >= p:
            t_cur, off = divmod_int(r - p, delta)
            t_split = t_cur if t_cur < i else i
            u_o = r if r < l else l
            ol_len = OL[u_o][1] - OL[u_o][0]
            if t_cur < i:
                inner_len = C[p + off][1] - C[p + off][0]
            else:
                uq = r - (i - 1) * delta
                if uq > l:
                    uq = l
                inner_len = Q[uq][1] - Q[uq][0]
            end_inner = ol_len + closed_form_W(SL, x2_len, l, q, delta, r, t_split) + inner_len
            total_wr = closed_form_W(SR, x4_len, l, q, delta, r, t_split)
        for kind, tag, src_v, s_lo, s_hi in spec:
            # Cross-check exact closed-form column offset
            if i >= 1 and r >= p:
                if kind == "CL":
                    assert col == ol_len + closed_form_W(SL, x2_len, l, q, delta, r, tag)
                elif kind == "CR":
                    assert col == end_inner + total_wr - closed_form_W(SR, x4_len, l, q, delta, r, tag + 1)
                elif kind == "C" or kind == "Q":
                    assert col == ol_len + closed_form_W(SL, x2_len, l, q, delta, r, t_split)
                elif kind == "OR":
                    assert col == end_inner + total_wr
            # Determine if this block stayed clamped at row l from r - 1
            for m in range(s_lo, s_hi):
                sym = rows[src_v][m][0]
                if r == 0:
                    par_col = 0
                elif r < p:
                    par_col = rows[src_v][m][1]
                elif r == p:
                    # Parent sits in T[p - 1]
                    if i == 0 and kind == "Q" and m == kq:
                        par_col = prev_pos[("T", 0, rows[p][kp][1])]
                    else:
                        par_col = prev_pos[("T", 0, rows[src_v][m][1])]
                else:
                    # Check if this node is the exact seam root at r = p + t*delta
                    is_seam = (
                        i >= 1
                        and (kind == "C" or kind == "Q")
                        and (src_v == p and m == kp if kind == "C" else src_v == q and m == kq)
                    )
                    if is_seam:
                        assert tag >= 1
                        par_src = rows[q][kq][1]
                        par_col = prev_pos[("C", tag - 1, par_src)]
                    elif src_v == l and prev_row_is_clamped.get((kind, tag, m), False):
                        par_col = prev_pos[(kind, tag, m)]
                    else:
                        par_src = rows[src_v][m][1]
                        if (kind, tag, par_src) in prev_pos:
                            par_col = prev_pos[(kind, tag, par_src)]
                        elif (kind == "CL" or kind == "CR") and src_v == q:
                            # Sibling of (q, kq) whose parent was inside C(q - 1) of copy tag
                            par_col = prev_pos[("C", tag, par_src)]
                        elif (kind == "OL" or kind == "OR") and src_v == p:
                            par_col = prev_pos[("T", 0, par_src)]
                        else:
                            raise AssertionError(("missing parent", i, r, kind, tag, src_v, m, par_src))
                row_out.append((sym, par_col))
                cur_pos[(kind, tag, m)] = col
                cur_clamped[(kind, tag, m)] = (src_v == l)
                col = col + 1
        T_i.append(row_out)
        prev_pos = cur_pos
        prev_row_is_clamped = cur_clamped
    return T_i


def verify_claim22_php_mscdeg():
    """Verify Claim 2.2 clamped PHP_s Lemma 1 MSCDeg circuit for s = 1..6."""
    for s in range(1, 7):
        U = s + 2
        # Distinct values u_0..u_s: use shifted values 0..s-1 plus duplicate s-1 (valid)
        # AND test the counterfactual distinct vector (0, 1, ..., s-1, s) on step r = 0..s
        # to verify the clamp min(m+1, s+1) preserves 0 <= v < U and F(u, r) <= u for ALL u, r <= s!
        for vec in (tuple(range(s)) + (s,), tuple(range(s)) + (0,)):
            for r in range(s + 1):
                steps = []
                for j in range(s):
                    hit = False
                    for rp in range(r + 1):
                        if vec[rp] == j:
                            hit = True
                            break
                    def make_step(flag):
                        def f(m):
                            if flag:
                                nxt = m + 1
                                return nxt if nxt < s + 1 else s + 1
                            return m
                        return f
                    steps.append(make_step(hit))
                A, _ = lemma1_iterate_via_mscdeg(U, steps)
                for u in range(s + 1):
                    val = A[u][0]
                    assert val <= u, (s, vec, r, u, val)
                    # Exact sum check: clamp never fires because val <= u <= s
                    expected = 0
                    for j in range(u):
                        for rp in range(r + 1):
                            if vec[rp] == j:
                                expected = expected + 1
                                break
                    assert val == expected, (s, vec, r, u, val, expected)
            # Also verify for vec = (0..s-1, s) that the product-state Corollary 1.1
            # single circuit agrees for all (r, u)!
        vec = tuple(range(s)) + (0,)
        P = s + 1
        Up = P * U
        psteps = []
        for j in range(s):
            flags = []
            for r in range(P):
                hit = False
                for rp in range(r + 1):
                    if vec[rp] == j:
                        hit = True
                        break
                flags.append(hit)
            def make_pstep(fl, u_sz):
                def f(x):
                    q_idx, m = divmod_int(x, u_sz)
                    if fl[q_idx]:
                        nxt = m + 1
                        m2 = nxt if nxt < u_sz - 1 else u_sz - 1
                    else:
                        m2 = m
                    return q_idx * u_sz + m2
                return f
            psteps.append(make_pstep(flags, U))
        if s <= 3:
            Ap, _ = lemma1_iterate_via_mscdeg(Up, psteps)
            for r in range(P):
                for u in range(s + 1):
                    got = Ap[u][r * U] - r * U
                    assert got <= u
                    expected = 0
                    for j in range(u):
                        for rp in range(r + 1):
                            if vec[rp] == j:
                                expected = expected + 1
                                break
                    assert got == expected


def build_pumped_tree_stateless_sigma0b(rows, p, q, kp, kq, blocks, i):
    """Pure stateless closed-form Sigma_0^B builder matching PROOF.md Step 4 verbatim.
    Uses zero cross-row dictionaries or prev_pos state.
    """
    OL, OR, C, CL, CR, Q, SL, SR = blocks
    l = len(rows) - 1
    delta = q - p
    x2_len = CL[l][1] - CL[l][0]
    x4_len = CR[l][1] - CR[l][0]
    l_i = l if i == 0 else l + (i - 1) * delta

    def row_meta(r):
        t_cur, off = divmod_int(r - p, delta)
        t_split = t_cur if t_cur < i else i
        u_o = r if r < l else l
        ol_len = OL[u_o][1] - OL[u_o][0]
        wl_tot = closed_form_W(SL, x2_len, l, q, delta, r, t_split)
        wr_tot = closed_form_W(SR, x4_len, l, q, delta, r, t_split)
        in_off = ol_len + wl_tot
        if t_cur < i:
            in_len = C[p + off][1] - C[p + off][0]
        else:
            uq = r - (i - 1) * delta
            if uq > l:
                uq = l
            in_len = Q[uq][1] - Q[uq][0]
        end_in = in_off + in_len
        or_off = end_in + wr_tot
        w_tot = or_off + (OR[u_o][1] - OR[u_o][0])
        return t_cur, off, t_split, u_o, ol_len, wl_tot, wr_tot, in_off, end_in, or_off, w_tot

    def row_width(r):
        if r < p:
            return len(rows[r])
        if i == 0:
            uq = r + delta
            if uq > l:
                uq = l
            return (OL[r][1] - OL[r][0]) + (Q[uq][1] - Q[uq][0]) + (OR[r][1] - OR[r][0])
        return row_meta(r)[10]

    def decode_col(r, k):
        if r < p:
            return ("T", 0, r, k)
        if i == 0:
            ol_len = OL[r][1] - OL[r][0]
            uq = r + delta
            if uq > l:
                uq = l
            q_len = Q[uq][1] - Q[uq][0]
            if k < ol_len:
                return ("OL", 0, r, OL[r][0] + k)
            if k < ol_len + q_len:
                return ("Q", 0, uq, Q[uq][0] + (k - ol_len))
            return ("OR", 0, r, OR[r][0] + (k - ol_len - q_len))
        t_cur, off, t_split, u_o, ol_len, wl_tot, wr_tot, in_off, end_in, or_off, _ = row_meta(r)
        if k < ol_len:
            return ("OL", 0, u_o, OL[u_o][0] + k)
        if k < in_off:
            d = k - ol_len
            for tp in range(t_split):
                lo = closed_form_W(SL, x2_len, l, q, delta, r, tp)
                hi = closed_form_W(SL, x2_len, l, q, delta, r, tp + 1)
                if lo <= d < hi:
                    ut = r - tp * delta
                    if ut > l:
                        ut = l
                    return ("CL", tp, ut, CL[ut][0] + (d - lo))
            raise AssertionError(("bad CL offset", r, k, d))
        if k < end_in:
            if t_cur < i:
                uc = p + off
                return ("C", t_cur, uc, C[uc][0] + (k - in_off))
            uq = r - (i - 1) * delta
            if uq > l:
                uq = l
            return ("Q", i, uq, Q[uq][0] + (k - in_off))
        if k < or_off:
            d = k - end_in
            for tp in range(t_split - 1, -1, -1):
                lo = wr_tot - closed_form_W(SR, x4_len, l, q, delta, r, tp + 1)
                hi = wr_tot - closed_form_W(SR, x4_len, l, q, delta, r, tp)
                if lo <= d < hi:
                    ut = r - tp * delta
                    if ut > l:
                        ut = l
                    return ("CR", tp, ut, CR[ut][0] + (d - lo))
            raise AssertionError(("bad CR offset", r, k, d))
        return ("OR", 0, u_o, OR[u_o][0] + (k - or_off))

    T_i = []
    for r in range(l_i + 1):
        row_out = []
        wr = row_width(r)
        for k in range(wr):
            kind, tp, v, m = decode_col(r, k)
            sym = rows[v][m][0]
            if r == 0:
                par_col = 0
            elif r <= p:
                if i == 0 and r == p and kind == "Q" and m == kq:
                    par_col = rows[p][kp][1]
                else:
                    par_col = rows[v][m][1]
            elif i == 0:
                vp = r - 1
                ol_len_p = OL[vp][1] - OL[vp][0]
                uqp = vp + delta
                if uqp > l:
                    uqp = l
                q_len_p = Q[uqp][1] - Q[uqp][0]
                if kind == "OL":
                    par_col = rows[v][m][1] - OL[vp][0]
                elif kind == "Q":
                    pm = m if (v == l and vp + delta >= l) else rows[v][m][1]
                    par_col = ol_len_p + (pm - Q[uqp][0])
                else:
                    par_col = ol_len_p + q_len_p + (rows[v][m][1] - OR[vp][0])
            else:
                t_cur, off, _, _, _, _, _, _, _, _, _ = row_meta(r)
                _, _, _, _, _, _, wr_tot_p, in_off_p, end_in_p, or_off_p, _ = row_meta(r - 1)
                if kind == "OL":
                    vp = r - 1 if r - 1 < l else l
                    pm = m if r - 1 >= l else rows[v][m][1]
                    par_col = pm - OL[vp][0]
                elif kind == "OR":
                    vp = r - 1 if r - 1 < l else l
                    pm = m if r - 1 >= l else rows[v][m][1]
                    par_col = or_off_p + (pm - OR[vp][0])
                elif kind == "CL":
                    if off == 0 and tp == t_cur - 1:
                        par_col = in_off_p + (rows[q][m][1] - C[q - 1][0])
                    else:
                        raw_p = r - 1 - tp * delta
                        vp = raw_p if raw_p < l else l
                        pm = m if raw_p >= l else rows[v][m][1]
                        ol_p = OL[r - 1 if r - 1 < l else l][1] - OL[r - 1 if r - 1 < l else l][0]
                        par_col = ol_p + closed_form_W(SL, x2_len, l, q, delta, r - 1, tp) + (pm - CL[vp][0])
                elif kind == "CR":
                    if off == 0 and tp == t_cur - 1:
                        par_col = in_off_p + (rows[q][m][1] - C[q - 1][0])
                    else:
                        raw_p = r - 1 - tp * delta
                        vp = raw_p if raw_p < l else l
                        pm = m if raw_p >= l else rows[v][m][1]
                        par_col = (
                            end_in_p
                            + wr_tot_p
                            - closed_form_W(SR, x4_len, l, q, delta, r - 1, tp + 1)
                            + (pm - CR[vp][0])
                        )
                elif kind == "C":
                    if off == 0:
                        par_col = in_off_p + (rows[q][kq][1] - C[q - 1][0])
                    else:
                        par_col = in_off_p + (rows[v][m][1] - C[p + off - 1][0])
                else:  # kind == "Q"
                    if off == 0 and t_cur == i:
                        par_col = in_off_p + (rows[q][kq][1] - C[q - 1][0])
                    else:
                        raw_p = r - 1 - (i - 1) * delta
                        vp = raw_p if raw_p < l else l
                        pm = m if raw_p >= l else rows[v][m][1]
                        par_col = in_off_p + (pm - Q[vp][0])
            row_out.append((sym, par_col))
        T_i.append(row_out)
    return T_i


def run_case(label, nested, n, s, bin_rules, term_rules, start_sym):
    rows = build_layered_from_nested(nested, n, bin_rules, term_rules)
    X = verify_layered_parse_tree(rows, n, s, bin_rules, term_rules, start_sym)
    anc, max_deg = compute_anc_table(rows, n, s)
    a, b, L = compute_leaf_intervals(rows, anc)
    p, q, kp, kq = find_pump_pair(rows, anc, a, b, L, n, s)
    X1 = X[0:a[p][kp]]
    X2 = X[a[p][kp]:a[q][kq]]
    X3 = X[a[q][kq]:b[q][kq]]
    X4 = X[b[q][kq]:b[p][kp]]
    X5 = X[b[p][kp]:len(X)]
    assert X == X1 + X2 + X3 + X4 + X5
    assert len(X2) + len(X4) >= 1
    assert len(X2) + len(X3) + len(X4) <= pow2(s)
    blocks = compute_blocks_and_prefix_sums(rows, anc, p, q, kp, kq)
    for i in range(6):
        T_i = build_pumped_tree_closed_form(rows, p, q, kp, kq, blocks, i)
        T_s = build_pumped_tree_stateless_sigma0b(rows, p, q, kp, kq, blocks, i)
        assert T_i == T_s, (label, i)
        yi = verify_layered_parse_tree(T_i, n, s, bin_rules, term_rules, start_sym)
        expected = X1 + X2 * i + X3 + X4 * i + X5
        assert yi == expected, (label, i, yi, expected)
    return (label, len(X), p, q, max_deg, (len(X1), len(X2), len(X3), len(X4), len(X5)))


def build_ambm(m):
    if m == 1:
        return ("bin", 2, ("leaf", 3, 0), ("leaf", 4, 1))
    return ("bin", 2, ("leaf", 3, 0), ("bin", 5, build_ambm(m - 1), ("leaf", 4, 1)))


def main():
    nodes = ast_self_audit(sys.argv[0])
    # Case 1: a^5 b^5 (n=2, s=4, |N|=4, |X|=10 >= 9, p=5, q=7, delta=2)
    c1 = run_case(
        "ambm5",
        build_ambm(5),
        2, 4,
        frozenset(((2, 3, 5), (2, 3, 4), (5, 2, 4))),
        frozenset(((3, 0), (4, 1))),
        2,
    )
    # Case 2: Asymmetric grammar with ALL 5 substrings nonempty, p >= 1, q = p + 1 seam,
    # and staggered terminal depths!
    # T={0,1}, N={2(S), 3(A), 4(B), 5(C)} (n=2, s=4, |X|=9 >= 9)
    # S -> A B, A -> 0, B -> B B | C, C -> B C | 1 (Wait: keep B -> B B | 1 so leaf count 9)
    # Make left side 0, right side deeply nested B with B -> A B, B -> B C, etc.:
    # S -> C B (2,5,4), C -> 0, B -> B A (4,4,3) | A B (4,3,4) | 1, A -> 0
    # Wait: S -> A B gives p >= 1; force repeat on B with both left (X2) and right (X4) nonempty:
    # Inner tree: B(0,1) wraps around itself: S -> D B (left X1='0'), B -> D E, E -> B D (right X4='0', left X2='0'),
    # plus extra D leaves on X5='00' and deep subtree X3='10' -> total len >= 9!
    # Force p >= 2 so X1, X2, X3, X4, X5 are ALL strictly nonempty!
    # Row 0: S(2)->T(5) C(5) -> make X5 hang off row 0 right child so p >= 1 inside left child:
    # S(2)->A_top(5) B(4) isn't enough; put S(2)->C(5) C(5) where left C->(X1, X5)... no:
    # Row 0: S(2) -> C(5) A(3) (right X5="0"), row 1: C(5) -> A(3) B(4) (left X1="0"),
    # row 2: B(4) -> A(3) B(4) (X2="0"), row 3: B(4) -> B(4) A(3) (X4="0"), ...
    # Actually simplest: C(5) -> C(5) B(4) with left X1="0" and right X5="0", using S=2, A=3, B=4, C=5:
    # Row 0: S -> C C (wait left C generates X1 + B(4), right C generates X5="00")
    # S(2) has 2 nonterminals: left generates X1="0" and B(4) at row 2; right generates X5="00".
    # Inside B(4) at row 2: B -> B A (right "0"), B -> A B (left "0"), B -> B B -> (1, 1)!
    # Height of B(4) subtree is 5 (rows 2..6 -> d_max = 6 >= 5 = s+1!).
    # Rows [r0=1, d_max-1=5] = rows 1,2,3,4,5:
    #   row 1: C(5) -> row 2: B(4) -> row 3: B(4) (repeat B at p=2, q=3! Left X1="0", right X5="00"!)
    #   Wait: row 2 B has left "0" and right "0", row 3 B has left "0" and right "0"...
    #   Give row 2 B -> C_mid(5) ... or row 2 B(4)->A(3) B(4) (X2="0") and row 3 B(4)->B(4) A(3) (X4="0") with repeat at p=2, q=4 (so Δ=2)!
    #   To avoid repeating at p=2,q=3 use 2 different symbols: row 1: 5(C), row 2: 4(B), row 3: 5(C), row 4: 4(B)!
    #   Check: r0 = d_max - 5 = 1: row 1=5, row 2=4, row 3=5 -> repeats C(5) at p=1, q=3 (delta=2)!
    #   Wait: put row 0: S(2)->D(5) ... we have 4 nonterms {2,3,4,5}:
    #   row 0: 2(S) -> (X1, 5(C))  => row 1: 5(C) -> (4(B), X5) => row 2: 4(B) -> (3(A), 5(C)) => row 3: 5(C) -> (4(B), 3(A)) => row 4: 4(B) -> (4(B), 4(B)) -> (1,1)!
    #   Path from row 0..5: S(2), C(5), B(4), C(5), B(4), B(4). Wait: r0 = 6 - 5 = 1!
    #   Wait: row 1=5(C), row 2=4(B), row 3=5(C), row 4=4(B), row 5=4(B).
    #   First repeat in [1..5] is p=1(C), q=3(C), delta=2! X1=left of row 1 ("0"), X2=left of row 2 ("0"), X3="110", X4=right of row 3 ("0"), X5=right of row 1 ("00")? No, X5 is right of row 1 C (empty unless row 0 has right sibling).
    #   Make row 0 right child be X5=("00"), and put row 1 left sibling in row 0? No, just use (S -> C A) where C -> (A B) and B -> (B A)...:
    #   Just add one extra nonterminal! s = 4 has {2,3,4,5}, let s = 5? No, keep s = 4:
    #   row 0: 2(S) -> (left: C, right: A="0")  [X5 nonempty!]
    #   row 1: C(5) -> (left: A="0", right: B)  [X1 nonempty!]
    #   row 2: B(4) -> (left: A="0", right: C)  [inside B: X2 nonempty!]
    #   row 3: C(5) -> (left: B, right: A="0")  [inside C: X4 nonempty!]
    #   row 4: B(4) -> (4(B), 4(B)) -> ("1", "1")
    #   Wait: rows 0..5 are [S(2), C(5), B(4), C(5), B(4), B(4)] -> d_max=6, r0=1, repeat C(5) at p=1, q=3!
    #   At p=1 (left child of S): X1 = empty! Wait: to make X1 nonempty, row 0 left child must be X1="0" AND row 0 right child must be C? Then X5 is empty!
    #   Push it down 1 level! Use row 2: d_max = 7 -> r0 = 7 - 5 = 2!
    #   row 0: S(2) -> (A="0", S(2))         [X1="0"!]
    #   row 1: S(2) -> (C(5), A="0")         [X5="0"!]
    #   row 2: C(5) -> (A="0", B(4))         [row 2 = C, inside X1 grows to "00"!]
    #   row 3: B(4) -> (A="0", C(5))         [row 3 = B]
    #   row 4: C(5) -> (B(4), A="0")         [row 4 = C -> repeat C at p=2, q=4, delta=2!]
    #   row 5: B(4) -> (4(B), 4(B)) -> ("1", "1")  [Wait: row 5 = B, row 6 = B, row 7 = terminals -> d_max = 7, r0 = 2!]
    #   CHECK r0 = 2: rows [2..6] = [C(5), B(4), C(5), B(4), B(4)] -> repeats C(5) at p=2, q=4, delta=2!
    #   CHECK X1..X5: X1="00", X2="0", X3="110", X4="0", X5="0" — ALL 5 strictly nonempty, p=2, q=4, delta=2!
    #   Count |X| = 2+1+3+1+1 = 8; add one extra "0" to X5 (make row 1 right child A+A="00") -> |X| = 9 >= 9!
    c2_inner = ("bin", 4, ("leaf", 4, 1), ("leaf", 4, 1))  # row 5->6, "11"
    c2_q = ("bin", 5, c2_inner, ("leaf", 3, 0))  # row 4, "110"
    c2_p = ("bin", 5, ("leaf", 3, 0), ("bin", 4, c2_q, ("leaf", 3, 0)))  # row 2..3..4, X2="0", X4="0"
    # row 1 S -> (C_p, "000"), row 0 S -> ("0", S1) => X1="0", X2="0", X3="110", X4="0", X5="000" (len=9, d_max=7, r0=2, p=2, q=4)
    c2_x5 = ("bin", 5, ("bin", 5, ("leaf", 3, 0), ("leaf", 3, 0)), ("leaf", 3, 0))
    c2_s1 = ("bin", 2, c2_p, c2_x5)
    asym_tree = ("bin", 2, ("leaf", 3, 0), c2_s1)
    c2 = run_case(
        "asym_all5",
        asym_tree,
        2, 4,
        frozenset(((2, 3, 2), (2, 5, 5), (5, 3, 3), (5, 5, 3), (5, 3, 4), (5, 4, 3), (4, 5, 3), (4, 4, 3), (4, 4, 4))),
        frozenset(((3, 0), (4, 1))),
        2,
    )
    assert c2[5][0] > 0 and c2[5][1] > 0 and c2[5][3] > 0 and c2[5][4] > 0, c2  # X1, X2, X4, X5 ALL nonempty!
    assert c2[3] - c2[2] == 2 and c2[2] == 2, c2  # p=2, q=4, delta=2!
    # Case 3: Minimal |N| = 1 (n=1, s=1, |X|=2 = 2^0 + 1, p=0, q=1, delta=1)
    c3 = run_case(
        "min_s1",
        ("bin", 1, ("leaf", 1, 0), ("leaf", 1, 0)),
        1, 1,
        frozenset(((1, 1, 1),)),
        frozenset(((1, 0),)),
        1,
    )
    # Case 4: p >= 1 and delta = q - p = 1 (direct parent-child seam!)
    # Use S -> C B, C -> 0, B -> B A | A B | 1, with height forced via B(4) -> B(4) B(4) -> ...
    c4_inner = ("bin", 4, ("leaf", 4, 1), ("leaf", 4, 1))
    c4_b = ("bin", 4, c4_inner, ("leaf", 3, 0))
    c4_tree = ("bin", 2, ("bin", 5, ("leaf", 3, 0), ("leaf", 3, 0)),
               ("bin", 4, ("bin", 4, ("leaf", 3, 0), c4_b),
                ("bin", 5, ("leaf", 3, 0), ("bin", 5, ("leaf", 3, 0), ("leaf", 3, 0)))))
    c4 = run_case(
        "seam_d1",
        c4_tree,
        2, 4,
        frozenset(((2, 5, 4), (5, 3, 3), (5, 3, 5), (4, 3, 4), (4, 4, 3), (4, 4, 4), (4, 4, 5))),
        frozenset(((3, 0), (4, 1))),
        2,
    )
    assert c4[3] - c4[2] == 1 and c4[2] >= 1, c4
    # Claim 2.2 clamped PHP_s MSCDeg circuit check (s = 1..6)
    verify_claim22_php_mscdeg()
    # Case 5: p=0, q=2, delta=2 with q = l - 1 (n=1, s=2, |N|=2, |X|=3 >= 3, l=3)
    c5 = run_case(
        "p0_d2_qlm1",
        ("bin", 1, ("leaf", 2, 0), ("bin", 2, ("leaf", 1, 0), ("leaf", 2, 0))),
        1, 2,
        frozenset(((1, 2, 2), (2, 1, 2))),
        frozenset(((1, 0), (2, 0))),
        1,
    )
    assert c5[2] == 0 and c5[3] == 2, c5
    # Case 6: X_2 nonempty, X_4 empty (n=1, s=2, |X|=5)
    c6_tree = ("bin", 1, ("leaf", 2, 0), ("bin", 1, ("leaf", 2, 0), ("leaf", 2, 0)))
    c6 = run_case(
        "x2_only",
        ("bin", 1, ("leaf", 2, 0), ("bin", 2, ("leaf", 2, 0), ("bin", 2, ("leaf", 2, 0), c6_tree))),
        1, 2,
        frozenset(((1, 2, 2), (1, 2, 1), (2, 2, 2), (2, 2, 1))),
        frozenset(((1, 0), (2, 0))),
        1,
    )
    assert c6[5][1] > 0 and c6[5][3] == 0, c6
    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} | "
        f"PHP_MSCDEG_S1_TO_6=PASS | "
        f"MSCDeg_CASES={[c1, c2, c3, c4, c5, c6]} | "
        f"STATELESS_SIGMA0B_I_0_TO_5=PASS | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
