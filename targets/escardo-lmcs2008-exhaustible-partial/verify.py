import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    banned = {"float", "complex", "pow", "round", "eval", "exec", "compile", "divmod", "__import__"}
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                assert al.name in allowed_imports, al.name
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(nd, ast.Constant):
            assert not isinstance(nd.value, (float, complex))
        elif isinstance(nd, (ast.BinOp, ast.AugAssign)):
            assert isinstance(nd.op, allowed_binops), type(nd.op).__name__
        elif isinstance(nd, ast.UnaryOp):
            assert isinstance(nd.op, allowed_unaryops), type(nd.op).__name__
        elif isinstance(nd, ast.Attribute):
            assert nd.attr != "open"
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name):
            assert nd.func.id not in banned, nd.func.id
            if nd.func.id == "open":
                open_calls = open_calls + 1
    assert open_calls == 1
    return nodes


# Flat Boolean domain B_bot: 0 = bot, 1 = False, 2 = True
BOT = 0
FALSE = 1
TRUE = 2


def b_le(a, b):
    return a == BOT or a == b


def b_join(a, b):
    # Least upper bound in B_bot; raises AssertionError if inconsistent ({F, T}).
    if a == BOT:
        return b
    if b == BOT:
        return a
    assert a == b, f"Inconsistent join: {a} vs {b}"
    return a


def t_le(u, v):
    assert len(u) == len(v)
    for i in range(len(u)):
        if not b_le(u[i], v[i]):
            return False
    return True


def all_tuples(vals, length):
    res = [()]
    for _ in range(length):
        nxt = []
        for t in res:
            for v in vals:
                nxt.append(t + (v,))
        res = nxt
    return res


def enumerate_monotone_maps(dom, parents):
    # dom is sorted in topological order (parents[i] contains indices strictly below i).
    # Returns list of tuples tbl with tbl[i] in {BOT, FALSE, TRUE} preserving order.
    n = len(dom)
    cur = [BOT] * n
    out = []

    def bt(pos):
        if pos == n:
            out.append(tuple(cur))
            return
        forced = BOT
        for pi in parents[pos]:
            pv = cur[pi]
            if pv != BOT:
                if forced == BOT:
                    forced = pv
                elif forced != pv:
                    return
        if forced != BOT:
            cur[pos] = forced
            bt(pos + 1)
        else:
            for v in (BOT, FALSE, TRUE):
                cur[pos] = v
                bt(pos + 1)

    bt(0)
    return out


def build_product_b_bot(m):
    dom = all_tuples((BOT, FALSE, TRUE), m)
    dom_sorted = sorted(dom, key=lambda t: sum(0 if x == BOT else 1 for x in t))
    idx = {u: i for i, u in enumerate(dom_sorted)}
    parents = [[] for _ in range(len(dom_sorted))]
    for u in dom_sorted:
        ui = idx[u]
        for i in range(m):
            if u[i] != BOT:
                p = list(u)
                p[i] = BOT
                parents[ui].append(idx[tuple(p)])
    return dom_sorted, idx, parents


def forall_subset(k_set, q_vals):
    # Valid quantifier for subset k_set of a finite domain (returns BOT if some element is BOT
    # and no element is FALSE; returns FALSE if some element is FALSE; returns TRUE if all TRUE).
    # Wait: even simpler, match Definition exhaustible:def strictly — defined on K means no BOT on K;
    # for monotone extension on partial inputs, use the canonical greatest-lower-bound / strict-check
    # quantifier: if q(x) == FALSE for some x in K and no contradiction, wait:
    # q(x) == BOT on some x_0 and q(x) == FALSE on x_1 still has q <= (lambda x. FALSE) only if
    # we allow returning FALSE; in fact, strict (all-defined) AND non-strict (monotone-AND) are both
    # valid quantifiers! We test BOTH in check_all_pairs_M2().
    if len(k_set) == 0:
        return TRUE
    has_bot = False
    for x in k_set:
        v = q_vals[x]
        if v == FALSE:
            return FALSE
        if v == BOT:
            has_bot = True
    return BOT if has_bot else TRUE


def forall_subset_strict(k_set, q_vals):
    # Strict quantifier: returns BOT if ANY x in k_set has q(x) == BOT.
    if len(k_set) == 0:
        return TRUE
    ans = TRUE
    for x in k_set:
        v = q_vals[x]
        if v == BOT:
            return BOT
        if v == FALSE:
            ans = FALSE
    return ans


def check_all_pairs_M2():
    # Exhaustively verify Theorem 1's Kleene-chain construction f^(k)_n on B_bot^2
    # for ALL 7^2 = 49 pairs (K_0, K_1) of non-empty subsets of B_bot,
    # for BOTH strict and non-strict valid quantifiers,
    # across ALL monotone predicates p: B_bot^2 -> B_bot!
    dom2, idx2, par2 = build_product_b_bot(2)
    preds2 = enumerate_monotone_maps(dom2, par2)
    # Double-check monotonicity of every generated map
    for tbl in preds2:
        for a in range(len(dom2)):
            for b in range(len(dom2)):
                if t_le(dom2[a], dom2[b]):
                    assert b_le(tbl[a], tbl[b])

    nonempty_subsets = []
    for mask in ((0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)):
        nonempty_subsets.append(mask)
    assert len(nonempty_subsets) == 7

    bot2 = idx2[(BOT, BOT)]
    pair_count = 0
    consistency_checks = 0
    monotone_checks = 0
    defined_checks = 0

    for q_fn in (forall_subset, forall_subset_strict):
        for k0 in nonempty_subsets:
            for k1 in nonempty_subsets:
                # Truncated Kleene chain f^(k)_n for n = 0, 1, 2 (base f_2 = bot):
                # f^(0)_n(p) = BOT
                # f^(k+1)_0(p) = p(BOT, BOT) join forall_0(lambda x. f^(k)_1(p_x))
                # f^(k+1)_1(p) = p(BOT, BOT) join forall_1(lambda y. f^(k)_2(p_y))
                # Note at M = 2, p_x is a function on B_bot (index 1); p_{x,y} is constant p(x, y).
                # So f^(k)_2(const c) = c (base case of finite truncation).
                def run_chain(tbl):
                    # f_k[n] for n in (0, 1) where at n=1 we evaluate p_x(y) = tbl[(x, y)] directly
                    # using p_x(BOT) = tbl[(x, BOT)] and forall_1(lambda y. tbl[(x, y)]).
                    # To mirror the infinite chain faithfully, compute f^(0), f^(1), f^(2), f^(3):
                    f_prev_0 = BOT
                    f_prev_1 = [BOT, BOT, BOT]  # indexed by x in {0, 1, 2}
                    hist_0 = [f_prev_0]
                    hist_1 = [tuple(f_prev_1)]
                    for _ in range(3):
                        # Update n = 1 for each x in {0, 1, 2}:
                        f_cur_1 = []
                        for x in (0, 1, 2):
                            px_bot = tbl[idx2[(x, BOT)]]
                            q_y = [tbl[idx2[(x, y)]] for y in (0, 1, 2)]
                            g1 = q_fn(k1, q_y)
                            f1 = b_join(px_bot, g1)
                            # Step (a): if px_bot != BOT then f1 in {BOT, px_bot}
                            if px_bot != BOT:
                                assert f1 == px_bot
                                assert g1 == BOT or g1 == px_bot
                            f_cur_1.append(f1)
                        # Update n = 0:
                        p_bot = tbl[bot2]
                        g0 = q_fn(k0, f_prev_1)
                        f_cur_0 = b_join(p_bot, g0)
                        if p_bot != BOT:
                            assert f_cur_0 == p_bot
                            assert g0 == BOT or g0 == p_bot
                        hist_0.append(f_cur_0)
                        hist_1.append(tuple(f_cur_1))
                        f_prev_0 = f_cur_0
                        f_prev_1 = f_cur_1
                    return hist_0, hist_1

                for tbl in preds2:
                    h0, h1 = run_chain(tbl)
                    # Step (c): monotonicity in k
                    for k in range(3):
                        assert b_le(h0[k], h0[k + 1])
                        for x in (0, 1, 2):
                            assert b_le(h1[k][x], h1[k + 1][x])
                        monotone_checks = monotone_checks + 1
                    # Fixed point reached at k = 2 (and unchanged at k = 3)
                    assert h0[2] == h0[3]
                    assert h1[2] == h1[3]
                    # Fixed-point equation at limit
                    assert h0[3] == b_join(tbl[bot2], q_fn(k0, h1[3]))
                    consistency_checks = consistency_checks + 1
                    # Exact correctness whenever p is defined on K_0 x K_1
                    all_def = True
                    all_true = True
                    for x in k0:
                        for y in k1:
                            v = tbl[idx2[(x, y)]]
                            if v == BOT:
                                all_def = False
                            elif v == FALSE:
                                all_true = False
                    if all_def:
                        exp = TRUE if all_true else FALSE
                        assert h0[3] == exp
                        defined_checks = defined_checks + 1
                pair_count = pair_count + 1

    # Also test empty K_0 edge case: forall_empty(lambda a. FALSE) = TRUE != p(BOT, BOT) = FALSE
    const_false = tuple([FALSE] * len(dom2))
    assert forall_subset((), [FALSE, FALSE, FALSE]) == TRUE
    assert const_false[bot2] == FALSE

    return len(preds2), pair_count, consistency_checks, monotone_checks, defined_checks


def check_depth3_and_early_termination():
    # M = 3 over B_bot^3 (27 elements): test Kleene chain f^(k)_n on concrete partial+total triples,
    # including early-termination depth-1 vs depth-2, constant-TRUE vs naive recursion divergence,
    # and depth-3 dependency.
    def eval_chain(p_fn, q_fns, ks, max_k):
        # Returns list of f^(k)_0(p) for k = 0..max_k
        def f(k, n, prefix):
            if k == 0:
                return BOT
            # Thread A: p(prefix + BOT^rest)
            rem = 3 - len(prefix)
            p_bot = p_fn(prefix + tuple([BOT] * rem))
            if n == 3:
                return p_bot
            # Thread B: forall_n(lambda x. f(k-1, n+1, prefix + (x,)))
            vals = [f(k - 1, n + 1, prefix + (x,)) for x in (0, 1, 2)]
            g = q_fns[n](ks[n], vals)
            res = b_join(p_bot, g)
            if p_bot != BOT:
                assert res == p_bot
                assert g == BOT or g == p_bot
            return res

        return [f(k, 0, ()) for k in range(max_k + 1)]

    def eval_naive(p_fn, q_fns, ks, max_k):
        def g(k, n, prefix):
            if k == 0:
                return BOT
            if n == 3:
                return p_fn(prefix)
            vals = [g(k - 1, n + 1, prefix + (x,)) for x in (0, 1, 2)]
            return q_fns[n](ks[n], vals)

        return [g(k, 0, ()) for k in range(max_k + 1)]

    ks_cantor = ((FALSE, TRUE), (FALSE, TRUE), (FALSE, TRUE))
    q_strict = (forall_subset_strict, forall_subset_strict, forall_subset_strict)

    # 1. Constant TRUE: f^(1) = TRUE immediately; naive stays BOT for k = 0, 1, 2, 3 (needs full depth 4).
    p_const_t = lambda a: TRUE
    assert eval_chain(p_const_t, q_strict, ks_cantor, 4) == [BOT, TRUE, TRUE, TRUE, TRUE]
    assert eval_naive(p_const_t, q_strict, ks_cantor, 4) == [BOT, BOT, BOT, BOT, TRUE]

    # 2. Early-termination asymmetric predicate (scout-1's worry case):
    #    p(FALSE, *, *) = TRUE (depth 1),
    #    p(TRUE, FALSE, *) = FALSE (depth 2),
    #    p(TRUE, TRUE, z) = z (depth 3).
    def p_asym(a):
        if a[0] == BOT:
            return BOT
        if a[0] == FALSE:
            return TRUE
        if a[1] == BOT:
            return BOT
        if a[1] == FALSE:
            return FALSE
        return a[2]

    # With strict quantifier, f^(0)=BOT, f^(1)=BOT, f^(2)=BOT, f^(3)=FALSE (Wait: f_1(T) needs f_2(T, T)=T
    # before strict forall_1 returns FALSE; with non-strict forall_1, f^(2)=FALSE).
    assert eval_chain(p_asym, q_strict, ks_cantor, 4) == [BOT, BOT, BOT, BOT, FALSE]
    q_nonstrict = (forall_subset, forall_subset, forall_subset)
    assert eval_chain(p_asym, q_nonstrict, ks_cantor, 4) == [BOT, BOT, BOT, FALSE, FALSE]

    # 3. Partial mixed triple: K_0 = {BOT, TRUE}, K_1 = {FALSE, TRUE}, K_2 = {BOT, FALSE}
    ks_partial = ((BOT, TRUE), (FALSE, TRUE), (BOT, FALSE))
    # p(x, y, z) = if y == FALSE then TRUE else (if y == TRUE then TRUE else BOT) on K_0xK_1xK_2
    # Wait: make it depend on x (returns TRUE on x=T only after checking y), with BOT at x=BOT:
    # if y == FALSE then FALSE else TRUE (ignores x and z; defined on K_0xK_1xK_2 even though x=BOT, z=BOT).
    p_skip = lambda a: a[1]
    assert eval_chain(p_skip, q_strict, ks_partial, 4) == [BOT, BOT, BOT, FALSE, FALSE]
    assert eval_chain(p_skip, q_nonstrict, ks_partial, 4) == [BOT, BOT, BOT, FALSE, FALSE]

    # 4. Non-flat-like partial predicate on K_0 = {BOT, TRUE}, K_1 = {BOT, FALSE}, K_2 = {FALSE, TRUE}:
    #    p(a) = if a[0] == FALSE then BOT else a[2] (defined on K_0 x K_1 x K_2, answer FALSE)
    ks_partial2 = ((BOT, TRUE), (BOT, FALSE), (FALSE, TRUE))
    def p_guard(a):
        if a[0] == FALSE:
            return BOT
        return a[2]

    # Wait: at x = BOT, p_guard(BOT, *, *) = a[2] (defined on all of K_0 x K_1 x K_2!).
    assert eval_chain(p_guard, q_strict, ks_partial2, 4) == [BOT, BOT, BOT, BOT, FALSE]
    return 4


def check_compact_graph_W_nonflat():
    # Exact verification of the compact-element graph enumeration W_k(n) from Theorem 1
    # on a NON-FLAT domain D = B_bot^2 (9 elements, all compact!) with M = 2 (product D^2).
    # Note: every element of D is compact; compact elements of D^2 are pairs (d0, d1) in D^2.
    # A compact element c of E = [D^2 -> B_bot] is represented by its minimal step-function set
    # (equivalently, its full upward-closed graph tuple over D^2).
    D, d_idx, d_par = build_product_b_bot(2)
    # Build D^2 (81 elements)
    D2 = []
    for d0 in D:
        for d1 in D:
            D2.append((d0, d1))
    d2_idx = {u: i for i, u in enumerate(D2)}

    def u_le(u, v):
        return t_le(u[0], v[0]) and t_le(u[1], v[1])

    def c_slice(c_tbl, d0):
        # Given c: D^2 -> B_bot, c_{d0}: D -> B_bot sends d1 -> c(d0, d1).
        # Verify exact step-function formula:
        # c_{d0}(d1) = join { b : u=(u0, u1) in supp(c), u0 <= d0, u1 <= d1 }.
        out = []
        for d1 in D:
            out.append(c_tbl[d2_idx[(d0, d1)]])
        return tuple(out)

    # Check step-function slicing identity on representative compact elements c = join_j (u_j => b_j)
    def make_compact(steps):
        tbl = []
        for v in D2:
            val = BOT
            for u, b in steps:
                if u_le(u, v):
                    val = b_join(val, b)
            tbl.append(val)
        return tuple(tbl)

    sample_compacts = [
        [],
        [(((BOT, BOT), (BOT, BOT)), TRUE)],
        [(((BOT, BOT), (BOT, BOT)), FALSE)],
        [(((BOT, FALSE), (BOT, BOT)), TRUE), (((TRUE, TRUE), (FALSE, BOT)), FALSE)],
        [(((TRUE, FALSE), (BOT, TRUE)), TRUE), (((BOT, FALSE), (BOT, FALSE)), FALSE)],
        [(((BOT, FALSE), (BOT, BOT)), TRUE), (((TRUE, TRUE), (TRUE, TRUE)), TRUE), (((TRUE, TRUE), (FALSE, BOT)), FALSE)],
        [(((BOT, FALSE), (FALSE, BOT)), FALSE), (((TRUE, TRUE), (BOT, TRUE)), TRUE)],
    ]
    c_tbls = [make_compact(st) for st in sample_compacts]

    # Verify syntactic step-function formula matches direct evaluation c(d0, d1)
    step_checks = 0
    for steps, c_tbl in zip(sample_compacts, c_tbls):
        for d0 in D:
            sliced_steps = [(u1, b) for ((u0, u1), b) in steps if t_le(u0, d0)]
            direct = c_slice(c_tbl, d0)
            for di, d1 in enumerate(D):
                syn = BOT
                for u1, b in sliced_steps:
                    if t_le(u1, d1):
                        syn = b_join(syn, b)
                assert syn == direct[di]
                step_checks = step_checks + 1

    # Verify W_k(n) on two non-flat partial quantifier pairs:
    # Case A: K_0 = {(BOT, FALSE), (TRUE, TRUE)}, K_1 = {(FALSE, BOT), (BOT, TRUE)} (purely partial!).
    # Case B: K_0 = {(BOT, FALSE), (TRUE, TRUE)} with DOMINATING quantifier forall_0(q) = q(T,F) and q(T,T)
    #         (exact finite analogue of K_L where (T,F) not in K_0 dominates (BOT, FALSE) in K_0!).
    cases = [
        (
            "pure_partial",
            [(BOT, FALSE), (TRUE, TRUE)],
            [(FALSE, BOT), (BOT, TRUE)],
            lambda q: forall_subset_strict([(BOT, FALSE), (TRUE, TRUE)], q),
            lambda q: forall_subset_strict([(FALSE, BOT), (BOT, TRUE)], q),
        ),
        (
            "dominating_outside_K",
            [(BOT, FALSE), (TRUE, TRUE)],
            [(BOT, FALSE), (TRUE, TRUE)],
            lambda q: forall_subset_strict([(TRUE, FALSE), (TRUE, TRUE)], q),
            lambda q: forall_subset_strict([(TRUE, FALSE), (TRUE, TRUE)], q),
        ),
    ]

    # Run W_k on all sample compacts + a rich suite of explicit monotone predicates on D^2
    def pred_from_fn(fn):
        return tuple(fn(u) for u in D2)

    extra_preds = [
        pred_from_fn(lambda u: TRUE),
        pred_from_fn(lambda u: FALSE),
        pred_from_fn(lambda u: u[0][1]),
        pred_from_fn(lambda u: u[1][1]),
        pred_from_fn(lambda u: BOT if u[0][1] == BOT else (FALSE if u[0][1] == FALSE else u[1][0])),
        pred_from_fn(lambda u: BOT if u[0][1] == BOT else (TRUE if u[0][1] == FALSE else u[1][1])),
        pred_from_fn(lambda u: TRUE if (u[0][0] == TRUE and u[0][1] == TRUE) else (FALSE if u[0][1] == FALSE else BOT)),
        pred_from_fn(lambda u: BOT if u[0][1] == BOT else (FALSE if u[0][1] == FALSE else u[1][1])),
        pred_from_fn(lambda u: FALSE if u[1][0] == FALSE else (TRUE if (u[1][0] == TRUE and u[1][1] == TRUE) else BOT)),
    ]
    # Verify monotonicity of all test preds!
    valid_preds = []
    for tbl in c_tbls + extra_preds:
        for i in range(len(D2)):
            for j in range(len(D2)):
                if u_le(D2[i], D2[j]):
                    assert b_le(tbl[i], tbl[j])
        valid_preds.append(tbl)
    assert len(valid_preds) == 16

    def_checks = 0
    for name, k0, k1, fa0, fa1 in cases:
        for tbl in valid_preds:
            # Compute W_k(n) with n in {0, 1}, base W_0 = empty (BOT):
            def f1(d0):
                c_d0 = c_slice(tbl, d0)
                q1 = {d: c_d0[d_idx[d]] for d in D}
                p_bot = q1[(BOT, BOT)]
                g1 = fa1(q1)
                res = b_join(p_bot, g1)
                if p_bot != BOT:
                    assert res == p_bot
                    assert g1 == BOT or g1 == p_bot
                return res

            q0 = {d0: f1(d0) for d0 in D}
            p_bot0 = tbl[d2_idx[((BOT, BOT), (BOT, BOT))]]
            g0 = fa0(q0)
            res0 = b_join(p_bot0, g0)
            if p_bot0 != BOT:
                assert res0 == p_bot0
                assert g0 == BOT or g0 == p_bot0

            all_def = True
            all_true = True
            for x in k0:
                for y in k1:
                    v = tbl[d2_idx[(x, y)]]
                    if v == BOT:
                        all_def = False
                    elif v == FALSE:
                        all_true = False
            if all_def:
                exp = TRUE if all_true else FALSE
                assert res0 == exp, f"{name}: got {res0} exp {exp}"
                def_checks = def_checks + 1
    assert def_checks >= 14
    return step_checks, len(valid_preds), def_checks


def check_prop2_spliced_disproof():
    # Verify Proposition 2 (disproof of the earlier spliced question "exhaustible => searchable"):
    # (a) scout-1's 2-element K_1 = {y_A, 1} in B_bot^m
    # (b) our Scott-compact, Lawson-closed, computable-element K_L in B_bot^(m+1)
    #     (unique witnesses p_e and Scott-compactness basis)
    # (c) exhaustive check of Scott-closed subsets of B_bot^2 (every non-empty one contains bot)
    def sigma(e, m):
        return tuple(FALSE if i < e else TRUE for i in range(m))

    def sigma_inf(m):
        return tuple(FALSE for _ in range(m))

    def eval_p_e(e, alpha):
        if e == 0:
            return alpha[1]
        v = alpha[e]
        if v == BOT:
            return BOT
        if v == TRUE:
            return FALSE
        return alpha[e + 1]

    # (a) Check K_1 = {y_A, 1} on m = 2: all monotone preds defined on K_1 agree with forall_{0, 1}
    dom2, idx2, par2 = build_product_b_bot(2)
    preds2 = enumerate_monotone_maps(dom2, par2)
    k1_checks = 0
    for y_a in ((FALSE, BOT), (BOT, FALSE), (BOT, BOT)):
        k1_idx = [idx2[y_a], idx2[(TRUE, TRUE)]]
        i0 = idx2[(FALSE, FALSE)]
        i1 = idx2[(TRUE, TRUE)]
        for tbl in preds2:
            if tbl[k1_idx[0]] != BOT and tbl[k1_idx[1]] != BOT:
                exp = TRUE if (tbl[k1_idx[0]] == TRUE and tbl[k1_idx[1]] == TRUE) else FALSE
                got = TRUE if (tbl[i0] == TRUE and tbl[i1] == TRUE) else FALSE
                assert got == exp
                k1_checks = k1_checks + 1

    # (b) Check K_L on m = 1, 2, 3 for all 2^m halting masks
    pe_checks = 0
    compact_checks = 0
    for m in (1, 2, 3):
        for mask in all_tuples((0, 1), m):
            xs = [((BOT if mask[e] == 1 else TRUE),) + sigma(e, m) for e in range(m)]
            ys = [(TRUE,) + sigma(e, m) for e in range(m)]
            x_inf = (BOT,) + sigma_inf(m)
            y_inf = (TRUE,) + sigma_inf(m)
            kl = xs + [x_inf, y_inf]
            for e in range(m):
                assert t_le(xs[e], ys[e])
            assert t_le(x_inf, y_inf)
            for e in range(m):
                wits = []
                for x in kl:
                    px = eval_p_e(e, x)
                    assert px in (FALSE, TRUE)
                    if px == TRUE:
                        wits.append(x)
                assert len(wits) == 1 and wits[0] == xs[e]
                assert (wits[0][0] == TRUE) == (mask[e] == 0)
                pe_checks = pe_checks + 1
            for tail in all_tuples((BOT, FALSE), m):
                c = (BOT,) + tail
                assert t_le(c, x_inf) and t_le(c, y_inf)
                nb = 0
                for i in range(m):
                    if tail[i] != BOT:
                        nb = i + 1
                for e in range(nb, m):
                    assert t_le(c, xs[e])
                compact_checks = compact_checks + 1

    # (c) Exhaustive Scott-closed check on all 512 subsets of B_bot^2
    n = len(dom2)
    le_mat = [[t_le(dom2[i], dom2[j]) for j in range(n)] for i in range(n)]
    bot_i = idx2[(BOT, BOT)]
    subsets = [[]]
    for i in range(n):
        nxt = []
        for s in subsets:
            nxt.append(s)
            nxt.append(s + [i])
        subsets = nxt
    down_ok = 0
    for s in subsets:
        if len(s) == 0:
            continue
        ss = set(s)
        is_down = True
        for i in s:
            for j in range(n):
                if le_mat[j][i] and j not in ss:
                    is_down = False
                    break
            if not is_down:
                break
        if is_down:
            assert bot_i in ss
            for tbl in preds2:
                if all(tbl[i] != BOT for i in s):
                    assert all(tbl[i] == tbl[bot_i] for i in s)
            down_ok = down_ok + 1
    return k1_checks, pe_checks, compact_checks, down_ok


def main():
    nodes = ast_self_audit(sys.argv[0])
    m2_preds, m2_pairs, m2_cons, m2_mono, m2_def = check_all_pairs_M2()
    d3_cases = check_depth3_and_early_termination()
    nf_steps, nf_preds, nf_def = check_compact_graph_W_nonflat()
    k1_c, pe_c, cmp_c, dn_c = check_prop2_spliced_disproof()
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    print(
        f"THEOREM1_M2_OK mono_preds={m2_preds} pairs_x2={m2_pairs} "
        f"consistency={m2_cons} monotone={m2_mono} defined_exact={m2_def}"
    )
    print(f"THEOREM1_M3_OK cases={d3_cases} early_term_ok=True naive_const_delayed=True")
    print(f"THEOREM1_NONFLAT_W_OK step_slice_checks={nf_steps} valid_preds={nf_preds} defined_exact={nf_def}")
    print(f"PROP2_SPLICED_OK k1_checks={k1_c} pe_checks={pe_c} compact_checks={cmp_c} scott_closed={dn_c}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
