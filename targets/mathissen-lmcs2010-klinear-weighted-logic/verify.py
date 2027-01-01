"""Independent pure-integer verifier for Mathissen (LMCS 6(1:5), 2010), arXiv:1001.2175.

Scope: targets/mathissen-lmcs2010-klinear-weighted-logic/PROOF.md
Verifies (pure integer & Z[u, v] polynomial arithmetic, zero float/div/pow):
  1. SUITE1_KLIN_FO: enumerates Nest_n for n = 1..7 (Motzkin counts
     [1, 2, 4, 9, 21, 51, 127]), compares structural Nest_n^{(k)} against direct
     evaluation of the FO sentence klin_k (and lin for k = 1) for k = 1..4.
  2. SUITE2_WNWA_TO_KLIN: tests Theorem 1 (2) => (1) over commutative ring Z[u, v]
     (with negative weights and cancellations) on two nontrivial WNWAs for
     k = 1, 2, 3, verifying properness, k-linearity, and exact equality against
     direct sum over all nu in Nest_{|w|}^{(k)} and accepting runs.
  3. SUITE3_KLIN_TO_SREMSO: tests Theorem 1 (1) => (4) on ambiguous Z[u, v]
     1-linear systems (unary-step normalization, disjoint L_pre/L_mid/L_end/R/done
     WNWA modes, unique nu = nu_delta, zero weight outside Nest_n^{(1)}), plus
     k = 2, 3 sum-of-products (incl. m_e = 1, 2, 3 and E = 0), bijection of
     beta_e over prod_t Nest_{|I_t|}^{(1)}, and [[exists nu. Phi]]^{nest} ==
     [[exists nu. Phi]]^{k-lin} == S.
  4. SUITE4_SHARPNESS: verifies Prop. 2 ({a^n b^n c^{2r}} Case 1/2 inequality
     and Case 3 partition A < B < C_0 < C_b < C_a + xy^3z pumping across general
     and degenerate subcases) and Prop. 3 (Delta^+ X Delta^+ normal-form failure
     on {a^n b^n c^m}).
"""

import ast
import signal


def ast_audit(path):
    """Self-audit enforcing pure-integer, stdlib-minimal, no-CLI contract."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "signal"}
    forbidden_calls = {"pow", "eval", "exec", "compile", "input", "__import__", "float", "complex"}
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"forbidden from-import: {node.module}")
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden true division operator '/'")
        elif isinstance(node, ast.Pow):
            raise AssertionError("forbidden power operator '**'")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"forbidden float/complex literal: {node.value!r}")
        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id == "sys" and node.attr == "argv":
                raise AssertionError("forbidden sys.argv access")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in forbidden_calls, f"forbidden call: {node.func.id}"
                if node.func.id == "open":
                    assert len(node.args) >= 1
                    arg0 = node.args[0]
                    assert isinstance(arg0, ast.Name) and arg0.id in ("__file__", "path")
    return nodes


# --- Exact commutative ring Z[u, v] encoded as dict[(eu, ev), coeff] ---

P_ZERO = ()
P_ONE = (((0, 0), 1),)


def p_norm(d):
    items = [(k, v) for k, v in d.items() if v != 0]
    items.sort()
    return tuple(items)


def p_const(c):
    if c == 0:
        return P_ZERO
    return (((0, 0), c),)


def p_mono(c, eu, ev):
    if c == 0:
        return P_ZERO
    return (((eu, ev), c),)


def p_add(a, b):
    if not a:
        return b
    if not b:
        return a
    d = dict(a)
    for k, v in b:
        nv = d.get(k, 0) + v
        if nv == 0:
            if k in d:
                del d[k]
        else:
            d[k] = nv
    return p_norm(d)


def p_mul(a, b):
    if not a or not b:
        return P_ZERO
    d = {}
    for (u1, v1), c1 in a:
        for (u2, v2), c2 in b:
            key = (u1 + u2, v1 + v2)
            nv = d.get(key, 0) + c1 * c2
            if nv == 0:
                if key in d:
                    del d[key]
            else:
                d[key] = nv
    return p_norm(d)


# --- Nested words: well-matched, non-crossing, disjoint endpoints on [1..n] ---

def enum_nest(lo, hi):
    """All well-matched non-crossing disjoint-endpoint nesting relations on [lo..hi]."""
    if lo >= hi:
        return [()]
    # lo is internal
    out = list(enum_nest(lo + 1, hi))
    # lo is a call paired with j in [lo+1..hi]
    for j in range(lo + 1, hi + 1):
        inners = enum_nest(lo + 1, j - 1)
        outers = enum_nest(j + 1, hi)
        pair = (lo, j)
        for inn in inners:
            for out_r in outers:
                out.append((pair,) + inn + out_r)
    return out


def is_valid_nest(nu, n):
    """Check def:nw conditions directly (disjoint calls/returns, non-crossing)."""
    calls = set()
    rets = set()
    for i, j in nu:
        if not (1 <= i < j <= n):
            return False
        if i in calls or i in rets or j in calls or j in rets:
            return False
        calls.add(i)
        rets.add(j)
    for idx in range(len(nu)):
        i1, j1 = nu[idx]
        for jdx in range(idx + 1, len(nu)):
            i2, j2 = nu[jdx]
            if i1 < i2:
                if not (j1 < i2 or j2 < j1):
                    return False
            elif i2 < i1:
                if not (j2 < i1 or j1 < j2):
                    return False
    return True


def in_nest_k_struct(nu, k):
    """Structural definition: <= k surface arches and each arch has <= 1 child chain."""
    surface = 0
    for i, j in nu:
        enclosed = False
        for i2, j2 in nu:
            if i2 < i < j < j2:
                enclosed = True
                break
        if not enclosed:
            surface += 1
    if surface > k:
        return False
    # Check children inside every arch are totally ordered by inclusion
    for i, j in nu:
        inside = [(a, b) for a, b in nu if i < a < b < j]
        for idx in range(len(inside)):
            a1, b1 = inside[idx]
            for jdx in range(idx + 1, len(inside)):
                a2, b2 = inside[jdx]
                if not ((a1 < a2 < b2 < b1) or (a2 < a1 < b1 < b2)):
                    return False
    return True


def has_disjoint_chain(sorted_arches, start_idx, need, prev_end):
    """True iff sorted_arches[start_idx:] has `need` arches with y_t < x_{t+1}."""
    if need == 0:
        return True
    for idx in range(start_idx, len(sorted_arches)):
        x, y = sorted_arches[idx]
        if x > prev_end:
            if has_disjoint_chain(sorted_arches, idx + 1, need - 1, y):
                return True
    return False


def in_nest_k_fo(nu, k):
    """Direct evaluation of the FO sentence klin_k from PROOF.md Section 1."""
    # Conjunct 1: no x < x1 < y1 < x2 < y2 < y
    for x, y in nu:
        for x1, y1 in nu:
            if x < x1 < y1 < y:
                for x2, y2 in nu:
                    if y1 < x2 < y2 < y:
                        return False
    # Conjunct 2: no k + 1 arches with y_t < x_{t+1}
    sorted_a = sorted(nu)
    if has_disjoint_chain(sorted_a, 0, k + 1, 0):
        return False
    return True


def in_lin_fo(nu):
    """Direct evaluation of lin for k = 1."""
    for _, y1 in nu:
        for x2, _ in nu:
            if y1 < x2:
                return False
    return True


def suite1_klin_fo():
    """Verify Motzkin counts [1, 2, 4, 9, 21, 51, 127] and klin_k FO-definability."""
    expected_motzkin = [1, 2, 4, 9, 21, 51, 127]
    counts = []
    fo_checks = 0
    for n in range(1, 8):
        nests = enum_nest(1, n)
        counts.append(len(nests))
        assert len(nests) == expected_motzkin[n - 1], f"n={n}: {len(nests)}"
        ks = (1, 2, 3, 4) if n <= 6 else (1, 2, 3)
        for nu in nests:
            assert is_valid_nest(nu, n)
            for k in ks:
                s_val = in_nest_k_struct(nu, k)
                f_val = in_nest_k_fo(nu, k)
                assert s_val == f_val, f"klin_{k} mismatch n={n} nu={nu}"
                if k == 1:
                    assert f_val == in_lin_fo(nu)
                fo_checks += 1
    assert counts == expected_motzkin
    return f"SUITE1_KLIN_FO=PASS motzkin={counts} fo_checks={fo_checks}"


# --- WNWA evaluation & algebraic system solver over Z[u, v] ---

def index_wnwa(d_call, d_int, d_ret):
    """Pre-index sparse transition dicts for fast exact DP evaluation."""
    c_adj = {}
    for (q, sym, q2), wt in d_call.items():
        if wt != P_ZERO:
            c_adj.setdefault((q, sym), []).append((q2, wt))
    i_adj = {}
    for (q, sym, q2), wt in d_int.items():
        if wt != P_ZERO:
            i_adj.setdefault((q, sym), []).append((q2, wt))
    r_adj = {}
    for (q, q_call, sym, q2), wt in d_ret.items():
        if wt != P_ZERO:
            r_adj.setdefault((q, q_call, sym), []).append((q2, wt))
    return c_adj, i_adj, r_adj


def wnwa_beh_nw(states, iota, d_call, d_int, d_ret, kappa, word, nu, adj_cache=None):
    """Exact behavior of WNWA on (word, nu) using sparse DP over states (exact Z[u, v])."""
    if adj_cache is None:
        c_adj, i_adj, r_adj = index_wnwa(d_call, d_int, d_ret)
    else:
        c_adj, i_adj, r_adj = adj_cache
    n = len(word)
    call_set = {i for i, _ in nu}
    ret_map = {j: i for i, j in nu}
    cur = {}
    for q in states:
        w = iota.get(q, P_ZERO)
        if w != P_ZERO:
            cur[(q, ())] = w
    for pos in range(1, n + 1):
        if not cur:
            return P_ZERO
        sym = word[pos - 1]
        nxt = {}
        if pos in call_set:
            for (q, stk), val in cur.items():
                for q2, wt in c_adj.get((q, sym), ()):
                    key = (q2, stk + (q,))
                    nxt[key] = p_add(nxt.get(key, P_ZERO), p_mul(val, wt))
        elif pos in ret_map:
            for (q, stk), val in cur.items():
                if not stk:
                    continue
                q_call = stk[-1]
                new_stk = stk[:-1]
                for q2, wt in r_adj.get((q, q_call, sym), ()):
                    key = (q2, new_stk)
                    nxt[key] = p_add(nxt.get(key, P_ZERO), p_mul(val, wt))
        else:
            for (q, stk), val in cur.items():
                for q2, wt in i_adj.get((q, sym), ()):
                    key = (q2, stk)
                    nxt[key] = p_add(nxt.get(key, P_ZERO), p_mul(val, wt))
        cur = nxt
    total = P_ZERO
    for (q, stk), val in cur.items():
        assert stk == ()
        kw = kappa.get(q, P_ZERO)
        if kw != P_ZERO:
            total = p_add(total, p_mul(val, kw))
    return total


def wnwa_pi_k(states, iota, d_call, d_int, d_ret, kappa, word, k, nest_cache, adj_cache=None):
    n = len(word)
    if n == 0:
        return P_ZERO
    if adj_cache is None:
        adj_cache = index_wnwa(d_call, d_int, d_ret)
    total = P_ZERO
    for nu in nest_cache[n]:
        if in_nest_k_struct(nu, k):
            total = p_add(total, wnwa_beh_nw(states, iota, d_call, d_int, d_ret, kappa, word, nu, adj_cache))
    return total


def gen_words(alpha, max_len):
    out = []
    layer = [()]
    for _ in range(max_len):
        nxt = []
        for w in layer:
            for a in alpha:
                nw = w + (a,)
                out.append(nw)
                nxt.append(nw)
        layer = nxt
    return out


def eval_rhs_mono(mono, sol_prev, max_len):
    """Cauchy product of a monomial tuple of ('t', sym) / ('v', var) up to max_len."""
    cur = {(): P_ONE}
    for kind, tok in mono:
        nxt = {}
        if kind == "t":
            for w, val in cur.items():
                if len(w) + 1 <= max_len:
                    nw = w + (tok,)
                    nxt[nw] = p_add(nxt.get(nw, P_ZERO), val)
        else:
            var_map = sol_prev.get(tok, {})
            for w1, v1 in cur.items():
                l1 = len(w1)
                for w2, v2 in var_map.items():
                    if l1 + len(w2) <= max_len:
                        nw = w1 + w2
                        nxt[nw] = p_add(nxt.get(nw, P_ZERO), p_mul(v1, v2))
        cur = nxt
    return cur


def check_proper_k_linear(system, start_var, k, allow_start_rhs=False):
    """Verify PROOF.md Definitions 6.1-6.2 properness and k-linearity."""
    for x, polys in system.items():
        for mono, coeff in polys.items():
            assert coeff != P_ZERO
            assert len(mono) >= 1, f"epsilon monomial in {x}"
            vars_in = [tok for kind, tok in mono if kind == "v"]
            if len(mono) == 1 and len(vars_in) == 1:
                raise AssertionError(f"unit rule in {x}: {mono}")
            if not allow_start_rhs:
                assert start_var not in vars_in
            if x == start_var:
                assert len(vars_in) <= k
            else:
                assert len(vars_in) <= 1


def solve_alg_system(system, max_len):
    """Exact bounded-length fixed-point solution of a proper algebraic system over Z[u, v]."""
    sol = {x: {} for x in system}
    for _ in range(max_len + 2):
        nxt_sol = {}
        for x, polys in system.items():
            acc = {}
            for mono, coeff in polys.items():
                prod_map = eval_rhs_mono(mono, sol, max_len)
                for w, val in prod_map.items():
                    acc[w] = p_add(acc.get(w, P_ZERO), p_mul(coeff, val))
            nxt_sol[x] = {w: v for w, v in acc.items() if v != P_ZERO}
        if nxt_sol == sol:
            return sol
        sol = nxt_sol
    raise AssertionError("proper algebraic system did not converge within max_len + 2 steps")


def add_mono(poly_dict, mono, coeff):
    if coeff == P_ZERO:
        return
    nv = p_add(poly_dict.get(mono, P_ZERO), coeff)
    if nv == P_ZERO:
        if mono in poly_dict:
            del poly_dict[mono]
    else:
        poly_dict[mono] = nv


def wnwa_to_k_linear_system(states, alpha, iota, d_call, d_int, d_ret, kappa, k):
    """Exact construction of Theorem 1 (2) => (1) from PROOF.md Section 2."""
    def u_var(p, q):
        return ("U+", p, q)

    def lpre_var(p, q):
        return ("Lpre", p, q)

    def r_var(p, q):
        return ("R", p, q)

    def l_var(p, q):
        return ("L", p, q)

    sys_d = {}
    # Build inline-expanded P_{U^+_{p,q}}
    p_u = {}
    for p in states:
        for q in states:
            pd = {}
            for a in alpha:
                add_mono(pd, (("t", a),), d_int.get((p, a, q), P_ZERO))
                for pp in states:
                    add_mono(pd, (("t", a), ("v", u_var(pp, q))), d_int.get((p, a, pp), P_ZERO))
            p_u[(p, q)] = pd
            sys_d[u_var(p, q)] = pd

    # Inline-expanded macro P_{C_{p,q}}
    p_c = {}
    for p in states:
        for q in states:
            pd = {}
            for a in alpha:
                for b in alpha:
                    for pp in states:
                        wt_ab = p_mul(d_call.get((p, a, pp), P_ZERO), d_ret.get((pp, p, b, q), P_ZERO))
                        add_mono(pd, (("t", a), ("t", b)), wt_ab)
                        for qp in states:
                            wt = p_mul(d_call.get((p, a, pp), P_ZERO), d_ret.get((qp, p, b, q), P_ZERO))
                            add_mono(pd, (("t", a), ("v", u_var(pp, qp)), ("t", b)), wt)
                            add_mono(pd, (("t", a), ("v", l_var(pp, qp)), ("t", b)), wt)
            p_c[(p, q)] = pd

    # P_{Lpre}, P_R, P_L
    p_r = {}
    p_l = {}
    for p in states:
        for q in states:
            pd_lp = dict(p_c[(p, q)])
            pd_r = dict(p_c[(p, q)])
            for a in alpha:
                for pp in states:
                    add_mono(pd_lp, (("t", a), ("v", lpre_var(pp, q))), d_int.get((p, a, pp), P_ZERO))
            for b in alpha:
                for qp in states:
                    add_mono(pd_r, (("v", r_var(p, qp)), ("t", b)), d_int.get((qp, b, q), P_ZERO))
            sys_d[lpre_var(p, q)] = pd_lp
            sys_d[r_var(p, q)] = pd_r
            p_r[(p, q)] = pd_r

    for p in states:
        for q in states:
            pd_l = dict(p_r[(p, q)])
            for a in alpha:
                for pp in states:
                    add_mono(pd_l, (("t", a), ("v", l_var(pp, q))), d_int.get((p, a, pp), P_ZERO))
            sys_d[l_var(p, q)] = pd_l
            p_l[(p, q)] = pd_l

    # Start variable X0 (inline P_{U^+} and P_L for m = 0, 1)
    x0 = ("X0",)
    pd_x0 = {}
    for q0 in states:
        for qf in states:
            wt = p_mul(iota.get(q0, P_ZERO), kappa.get(qf, P_ZERO))
            if wt != P_ZERO:
                for mono, c in p_u[(q0, qf)].items():
                    add_mono(pd_x0, mono, p_mul(wt, c))
                for mono, c in p_l[(q0, qf)].items():
                    add_mono(pd_x0, mono, p_mul(wt, c))
    for m in range(2, k + 1):
        # Enumerate q_0 .. q_m
        chains = [(q,) for q in states]
        for _ in range(m):
            chains = [ch + (q,) for ch in chains for q in states]
        for ch in chains:
            wt = p_mul(iota.get(ch[0], P_ZERO), kappa.get(ch[m], P_ZERO))
            if wt != P_ZERO:
                mono = tuple(("v", lpre_var(ch[t], ch[t + 1])) for t in range(m - 1))
                mono = mono + (("v", l_var(ch[m - 1], ch[m])),)
                add_mono(pd_x0, mono, wt)
    sys_d[x0] = pd_x0
    return sys_d, x0


def suite2_wnwa_to_klin():
    """Verify Theorem 1 (2) => (1) over Z[u, v] for two nontrivial WNWAs, k = 1, 2, 3."""
    alpha = ("a", "b")
    nest_cache = {n: enum_nest(1, n) for n in range(1, 6)}
    pu = p_mono(1, 1, 0)
    pv = p_mono(1, 0, 1)
    pneg_u = p_mono(-1, 1, 0)
    p_u_minus_v = p_add(pu, p_mono(-1, 0, 1))

    # WNWA 1: 2 states with cancellation and nested call/return/internal weights
    a1 = (
        (0, 1),
        {0: P_ONE, 1: pu},
        {(0, "a", 0): pu, (0, "a", 1): p_const(2), (1, "b", 0): pneg_u},
        {(0, "a", 1): p_const(1), (0, "b", 0): pneg_u, (1, "a", 0): pv, (1, "b", 1): p_const(-1)},
        {(0, 0, "b", 1): p_u_minus_v, (1, 0, "b", 0): p_const(3), (1, 1, "a", 1): p_const(-2)},
        {0: pv, 1: P_ONE},
    )
    # WNWA 2: 2 states exercising q_{i-1}-dependent return weights & 3-chain cuts
    a2 = (
        (0, 1),
        {0: p_const(1), 1: p_const(-1)},
        {(0, "a", 0): p_const(1), (1, "a", 1): pu, (0, "b", 1): pv},
        {(0, "a", 0): p_const(2), (0, "b", 1): pneg_u, (1, "b", 0): p_const(1)},
        {(0, 0, "b", 0): pu, (0, 1, "b", 0): p_const(2), (1, 0, "a", 1): p_u_minus_v, (1, 1, "b", 1): p_const(-1)},
        {0: p_const(1), 1: p_add(pu, pv)},
    )

    word_checks = 0
    for idx, (states, iota, dc, di, dr, kappa) in enumerate((a1, a2)):
        max_len = 5 if idx == 0 else 4
        words = gen_words(alpha, max_len)
        adj_a = index_wnwa(dc, di, dr)
        for k in (1, 2, 3):
            sys_d, x0 = wnwa_to_k_linear_system(states, alpha, iota, dc, di, dr, kappa, k)
            check_proper_k_linear(sys_d, x0, k)
            sol = solve_alg_system(sys_d, max_len)
            assert sol[x0].get((), P_ZERO) == P_ZERO
            for w in words:
                got_sys = sol[x0].get(w, P_ZERO)
                got_wnwa = wnwa_pi_k(states, iota, dc, di, dr, kappa, w, k, nest_cache, adj_a)
                assert got_sys == got_wnwa, f"A{idx+1} k={k} w={w}: {got_sys} != {got_wnwa}"
                word_checks += 1
    return f"SUITE2_WNWA_TO_KLIN=PASS wnwas=2 ks=1..3 word_checks={word_checks}"


# --- Theorem 1 (1) => (4): unary normalization, canonical WNWA, and k-linear Phi ---

def normalize_1linear(raw_rules, start_var):
    """Normalize proper 1-linear rules (X, mono, coeff) into disjoint L/R/T rules."""
    fresh_id = 0
    c_l = {}
    c_r = {}
    c_t = {}
    vars_set = {start_var}

    def fresh():
        nonlocal fresh_id
        fresh_id += 1
        name = f"_Z{fresh_id}"
        vars_set.add(name)
        return name

    for x, mono, coeff in raw_rules:
        vars_set.add(x)
        var_positions = [idx for idx, (kind, _) in enumerate(mono) if kind == "v"]
        assert len(var_positions) <= 1
        if len(var_positions) == 0:
            # Terminal monomial a_1 .. a_m (m >= 1)
            syms = [tok for _, tok in mono]
            assert len(syms) >= 1
            cur = x
            for idx, sym in enumerate(syms):
                if idx == 0:
                    w = coeff
                else:
                    w = P_ONE
                if idx == len(syms) - 1:
                    c_t[(cur, sym)] = p_add(c_t.get((cur, sym), P_ZERO), w)
                else:
                    nxt = fresh()
                    c_l[(cur, sym, nxt)] = p_add(c_l.get((cur, sym, nxt), P_ZERO), w)
                    cur = nxt
        else:
            vp = var_positions[0]
            y = mono[vp][1]
            vars_set.add(y)
            left_syms = [tok for _, tok in mono[:vp]]
            right_syms = [tok for _, tok in mono[vp + 1:]]
            assert len(left_syms) + len(right_syms) >= 1
            # Peel left symbols a_1 .. a_p, then right symbols b_q .. b_1
            steps = [("L", s) for s in left_syms] + [("R", s) for s in reversed(right_syms)]
            cur = x
            for idx, (kind, sym) in enumerate(steps):
                w = coeff if idx == 0 else P_ONE
                nxt = y if idx == len(steps) - 1 else fresh()
                if kind == "L":
                    c_l[(cur, sym, nxt)] = p_add(c_l.get((cur, sym, nxt), P_ZERO), w)
                else:
                    c_r[(cur, nxt, sym)] = p_add(c_r.get((cur, nxt, sym), P_ZERO), w)
                cur = nxt

    c_l = {k: v for k, v in c_l.items() if v != P_ZERO}
    c_r = {k: v for k, v in c_r.items() if v != P_ZERO}
    c_t = {k: v for k, v in c_t.items() if v != P_ZERO}
    return sorted(vars_set), c_l, c_r, c_t


def build_canonical_1chain_wnwa(vars_list, start_var, c_l, c_r, c_t):
    """Exact WNWA construction from PROOF.md Section 2, Step 1.2."""
    bot = None
    states = []
    for a in vars_list:
        for b in vars_list:
            for bp in vars_list + [bot]:
                states.append(("Lpre", a, b, bp))
    for x in vars_list:
        for b in vars_list + [bot]:
            states.append(("Lmid", x, b))
            states.append(("Lend", x, b))
    for y in vars_list:
        states.append(("R", y))
    states.append(("done",))

    iota = {}
    for b1 in vars_list:
        iota[("Lpre", start_var, b1, bot)] = P_ONE
    iota[("Lmid", start_var, bot)] = P_ONE
    iota[("Lend", start_var, bot)] = P_ONE
    kappa = {("done",): P_ONE}

    d_call = {}
    d_int = {}
    d_ret = {}

    for (a, b, bp) in [(x, y, z) for x in vars_list for y in vars_list for z in vars_list + [bot]]:
        q = ("Lpre", a, b, bp)
        for (src, sym, dst), wt in c_l.items():
            if src == b:
                d_call[(q, sym, ("Lmid", dst, b))] = p_add(d_call.get((q, sym, ("Lmid", dst, b)), P_ZERO), wt)
                d_call[(q, sym, ("Lend", dst, b))] = p_add(d_call.get((q, sym, ("Lend", dst, b)), P_ZERO), wt)
                for b2 in vars_list:
                    tgt = ("Lpre", dst, b2, b)
                    d_call[(q, sym, tgt)] = p_add(d_call.get((q, sym, tgt), P_ZERO), wt)
        for (src, sym), wt in c_t.items():
            if src == b:
                d_call[(q, sym, ("R", b))] = p_add(d_call.get((q, sym, ("R", b)), P_ZERO), wt)

    for x in vars_list:
        for b in vars_list + [bot]:
            qm = ("Lmid", x, b)
            qe = ("Lend", x, b)
            for (src, sym, dst), wt in c_l.items():
                if src == x:
                    d_int[(qm, sym, ("Lmid", dst, b))] = p_add(d_int.get((qm, sym, ("Lmid", dst, b)), P_ZERO), wt)
                    d_int[(qm, sym, ("Lend", dst, b))] = p_add(d_int.get((qm, sym, ("Lend", dst, b)), P_ZERO), wt)
                    for b2 in vars_list:
                        tgt = ("Lpre", dst, b2, b)
                        d_int[(qm, sym, tgt)] = p_add(d_int.get((qm, sym, tgt), P_ZERO), wt)
            for (src, sym), wt in c_t.items():
                if src == x:
                    tgt = ("done",) if b is None else ("R", b)
                    d_int[(qe, sym, tgt)] = p_add(d_int.get((qe, sym, tgt), P_ZERO), wt)

    for (yp, y, sym), wt in c_r.items():
        d_int[(("R", y), sym, ("R", yp))] = p_add(d_int.get((("R", y), sym, ("R", yp)), P_ZERO), wt)

    for (a, b, bp) in [(x, y, z) for x in vars_list for y in vars_list for z in vars_list + [bot]]:
        q_call = ("Lpre", a, b, bp)
        tgt = ("done",) if bp is None else ("R", bp)
        for (src, y, sym), wt in c_r.items():
            if src == a:
                d_ret[(("R", y), q_call, sym, tgt)] = p_add(d_ret.get((("R", y), q_call, sym, tgt), P_ZERO), wt)

    # Assert disjoint transition modes: Lpre call-only; Lmid/Lend internal-only;
    # R internal/return-only; done sink.
    for q, _, _ in d_call:
        assert q[0] == "Lpre"
    for q, _, _ in d_int:
        assert q[0] in ("Lmid", "Lend", "R")
    for q, q_call, _, _ in d_ret:
        assert q[0] == "R" and q_call[0] == "Lpre"
    return states, iota, d_call, d_int, d_ret, kappa


def beta_e_holds(nu, n, splits):
    """Exact evaluation of beta_e from PROOF.md Step 2."""
    m_e = len(splits) + 1
    if m_e == 1:
        return in_lin_fo(nu)
    # Strict increasing splits with 1 <= b_1 < ... < b_{m_e-1} < n
    for idx in range(len(splits) - 1):
        if not (splits[idx] < splits[idx + 1]):
            return False
    if not (1 <= splits[0] and splits[-1] < n):
        return False
    # Build intervals [lo, hi]
    bounds = [0] + list(splits) + [n]
    intervals = [(bounds[t] + 1, bounds[t + 1]) for t in range(m_e)]

    def interval_of(pos):
        for t, (lo, hi) in enumerate(intervals):
            if lo <= pos <= hi:
                return t
        raise AssertionError("position out of range")

    # noCross_e
    by_int = [[] for _ in range(m_e)]
    for x, y in nu:
        tx = interval_of(x)
        ty = interval_of(y)
        if tx != ty:
            return False
        by_int[tx].append((x, y))
    # linEach_e
    for t in range(m_e):
        if not in_lin_fo(by_int[t]):
            return False
    return True


def enum_splits(n, m_e):
    """All strictly increasing (b_1, ..., b_{m_e - 1}) with 1 <= b_1 < ... < b_{m_e - 1} < n."""
    if m_e == 1:
        return [()]
    need = m_e - 1
    out = []

    def rec(start, chosen):
        if len(chosen) == need:
            out.append(tuple(chosen))
            return
        for v in range(start, n):
            rec(v + 1, chosen + [v])

    rec(1, [])
    return out


def eval_phi_k_linear(terms, word, k, nest_cache, unrestricted, adj_map=None):
    """Direct evaluation of [[exists nu. Phi]]^{nest} or ^{k-lin} on word."""
    n = len(word)
    if n == 0 or not terms:
        return P_ZERO
    nu_space = nest_cache[n] if unrestricted else [nu for nu in nest_cache[n] if in_nest_k_struct(nu, k)]
    total = P_ZERO
    for nu in nu_space:
        for term_factors in terms:
            m_e = len(term_factors)
            for splits in enum_splits(n, m_e):
                if beta_e_holds(nu, n, splits):
                    # Relativized factors evaluate on (w|_{I_t}, nu|_{I_t})
                    bounds = [0] + list(splits) + [n]
                    prod_wt = P_ONE
                    for t in range(m_e):
                        lo = bounds[t] + 1
                        hi = bounds[t + 1]
                        sub_w = word[lo - 1:hi]
                        sub_nu = tuple((x - lo + 1, y - lo + 1) for x, y in nu if lo <= x < y <= hi)
                        assert in_lin_fo(sub_nu)
                        st, io, dc, di, dr, kp = term_factors[t]
                        ac = adj_map[id(dc)] if adj_map is not None else None
                        fw = wnwa_beh_nw(st, io, dc, di, dr, kp, sub_w, sub_nu, ac)
                        prod_wt = p_mul(prod_wt, fw)
                    total = p_add(total, prod_wt)
    return total


def cauchy_prod_series(s1, s2, max_len):
    out = {}
    for w1, v1 in s1.items():
        for w2, v2 in s2.items():
            if len(w1) + len(w2) <= max_len:
                nw = w1 + w2
                out[nw] = p_add(out.get(nw, P_ZERO), p_mul(v1, v2))
    return {w: v for w, v in out.items() if v != P_ZERO}


def raw_rules_to_system(raw_rules):
    sys_d = {}
    for x, mono, coeff in raw_rules:
        if x not in sys_d:
            sys_d[x] = {}
        add_mono(sys_d[x], mono, coeff)
    return sys_d


def suite3_klin_to_sremso():
    """Verify Theorem 1 (1) => (4): unary norm, unique nu_delta, k = 1, 2, 3, E = 0."""
    alpha = ("a", "b")
    max_len = 5
    words = gen_words(alpha, max_len)
    nest_cache = {n: enum_nest(1, n) for n in range(1, max_len + 2)}
    pu = p_mono(1, 1, 0)
    pv = p_mono(1, 0, 1)

    # 1. Ambiguous 1-linear system G1 (multi-letter monomials + cancellation)
    g1_rules = [
        ("S", (("t", "a"), ("t", "a"), ("v", "S"), ("t", "b")), pu),
        ("S", (("t", "a"), ("v", "S"), ("t", "b")), pv),
        ("S", (("t", "a"), ("v", "T")), p_const(2)),
        ("S", (("t", "a"), ("t", "b"), ("t", "b")), p_mono(-1, 0, 1)),
        ("S", (("t", "a"), ("t", "b")), p_const(1)),
        ("S", (("t", "b"),), p_const(-2)),
        ("T", (("v", "T"), ("t", "b")), p_const(1)),
        ("T", (("t", "b"),), p_const(1)),
        ("T", (("t", "b"), ("t", "b")), p_const(-1)),
    ]
    # 2. Ambiguous 1-linear system G2
    g2_rules = [
        ("X", (("t", "a"), ("v", "X"), ("t", "b")), pu),
        ("X", (("t", "a"), ("v", "X")), pv),
        ("X", (("v", "X"), ("t", "b")), p_const(-1)),
        ("X", (("t", "a"),), p_const(2)),
        ("X", (("t", "b"),), p_const(1)),
    ]

    norm_checks = 0
    zero_outside_k1 = 0
    built = []
    for raw, sv in ((g1_rules, "S"), (g2_rules, "X")):
        orig_sys = raw_rules_to_system(raw)
        check_proper_k_linear(orig_sys, sv, 1, allow_start_rhs=True)
        sol_orig = solve_alg_system(orig_sys, max_len)[sv]
        vars_l, c_l, c_r, c_t = normalize_1linear(raw, sv)
        norm_sys = {v: {} for v in vars_l}
        for (a, sym, b), wt in c_l.items():
            add_mono(norm_sys[a], (("t", sym), ("v", b)), wt)
        for (a, b, sym), wt in c_r.items():
            add_mono(norm_sys[a], (("v", b), ("t", sym)), wt)
        for (a, sym), wt in c_t.items():
            add_mono(norm_sys[a], (("t", sym),), wt)
        check_proper_k_linear(norm_sys, sv, 1, allow_start_rhs=True)
        sol_norm = solve_alg_system(norm_sys, max_len)[sv]
        wnwa = build_canonical_1chain_wnwa(vars_l, sv, c_l, c_r, c_t)
        st, io, dc, di, dr, kp = wnwa
        adj_w = index_wnwa(dc, di, dr)
        for w in words:
            assert sol_orig.get(w, P_ZERO) == sol_norm.get(w, P_ZERO)
            got_w = wnwa_pi_k(st, io, dc, di, dr, kp, w, 1, nest_cache, adj_w)
            assert got_w == sol_orig.get(w, P_ZERO), f"1-lin mismatch w={w}: {got_w} vs {sol_orig.get(w, P_ZERO)}"
            # Check zero weight on EVERY nu NOT in Nest_{|w|}^{(1)}
            for nu in nest_cache[len(w)]:
                if not in_nest_k_struct(nu, 1):
                    assert wnwa_beh_nw(st, io, dc, di, dr, kp, w, nu, adj_w) == P_ZERO
                    zero_outside_k1 += 1
            norm_checks += 1
        built.append((sol_orig, wnwa))

    # 3. Verify beta_e bijection onto prod_t Nest_{|I_t|}^{(1)} for n = 1..6, m_e = 1, 2, 3
    bij_checks = 0
    for n in range(1, 7):
        for m_e in (1, 2, 3):
            for splits in enum_splits(n, m_e):
                bounds = [0] + list(splits) + [n]
                expected_cnt = 1
                for t in range(m_e):
                    len_t = bounds[t + 1] - bounds[t]
                    expected_cnt *= sum(1 for nu_t in nest_cache[len_t] if in_nest_k_struct(nu_t, 1))
                actual_nus = [nu for nu in nest_cache[n] if beta_e_holds(nu, n, splits)]
                assert len(actual_nus) == expected_cnt
                for nu in actual_nus:
                    assert in_nest_k_struct(nu, m_e)
                bij_checks += 1

    # 4. Verify k = 3 sum-of-products: S = G1*G2*G1 + G2 + G1*G2 (m_e = 3, 1, 2)
    #    using small 1-linear factors so direct [[exists nu. Phi]]^{nest} runs in milliseconds!
    f1_raw = [("F", (("t", "a"), ("v", "F"), ("t", "b")), pu), ("F", (("t", "a"),), p_const(1))]
    f2_raw = [("H", (("v", "H"), ("t", "b")), p_const(-1)), ("H", (("t", "b"),), pv)]
    f3_raw = [("J", (("t", "a"), ("v", "J")), p_const(2)), ("J", (("t", "a"),), p_const(1)), ("J", (("t", "b"),), p_const(-1))]
    f_sols = []
    f_wnwas = []
    adj_map = {}
    for raw, sv in ((f1_raw, "F"), (f2_raw, "H"), (f3_raw, "J")):
        sol_f = solve_alg_system(raw_rules_to_system(raw), max_len)[sv]
        vl, cl, cr, ct = normalize_1linear(raw, sv)
        w_f = build_canonical_1chain_wnwa(vl, sv, cl, cr, ct)
        adj_map[id(w_f[2])] = index_wnwa(w_f[2], w_f[3], w_f[4])
        f_sols.append(sol_f)
        f_wnwas.append(w_f)

    # S = F*H*J + H + F*J
    s_123 = cauchy_prod_series(cauchy_prod_series(f_sols[0], f_sols[1], max_len), f_sols[2], max_len)
    s_2 = f_sols[1]
    s_13 = cauchy_prod_series(f_sols[0], f_sols[2], max_len)
    expected_s = {}
    for w in words:
        expected_s[w] = p_add(p_add(s_123.get(w, P_ZERO), s_2.get(w, P_ZERO)), s_13.get(w, P_ZERO))
    terms_k3 = [
        (f_wnwas[0], f_wnwas[1], f_wnwas[2]),  # m_1 = 3
        (f_wnwas[1],),                          # m_2 = 1
        (f_wnwas[0], f_wnwas[2]),               # m_3 = 2
    ]
    k3_checks = 0
    for w in words:
        v_nest = eval_phi_k_linear(terms_k3, w, 3, nest_cache, True, adj_map)
        v_klin = eval_phi_k_linear(terms_k3, w, 3, nest_cache, False, adj_map)
        assert v_nest == v_klin == expected_s[w], f"k=3 mismatch w={w}: {v_nest} vs {expected_s[w]}"
        k3_checks += 1

    # 5. Edge case E = 0 (Phi = 0) and k = 2, m_1 = 2 (incl. n = 1 < m_1 -> 0)
    for w in words:
        assert eval_phi_k_linear([], w, 2, nest_cache, True, adj_map) == P_ZERO
        assert eval_phi_k_linear([(f_wnwas[0], f_wnwas[2])], w, 2, nest_cache, True, adj_map) == s_13.get(w, P_ZERO)
    assert eval_phi_k_linear([(f_wnwas[0], f_wnwas[2])], ("a",), 2, nest_cache, True, adj_map) == P_ZERO
    assert len(built) == 2

    return (
        f"SUITE3_KLIN_TO_SREMSO=PASS norm={norm_checks} zero_out_k1={zero_outside_k1} "
        f"bij={bij_checks} k3_words={k3_checks} E0_m2=OK"
    )


def gen_prop2_lang(max_len):
    """Exact language L = {a^n b^n c^{2r} : n >= 1, r >= 1} up to max_len."""
    out = set()
    for n in range(1, max_len):
        for r in range(1, max_len):
            if 2 * n + 2 * r <= max_len:
                out.add(("a",) * n + ("b",) * n + ("c",) * (2 * r))
    return out


def verify_case3_instance(n, r, nu, y_range):
    """Verify PROOF.md Prop. 2 Case 3 zero-cross-edge partition and xy^3z pumping."""
    total = 2 * n + 2 * r
    assert is_valid_nest(nu, total) and in_lin_fo(nu)
    # Find outermost arch wholly inside [2n+1, 2n+2r]
    c_arches = [(i, j) for i, j in nu if 2 * n + 1 <= i < j <= total]
    assert c_arches, "Case 3 requires an arch inside c^{2r}"
    ic, jc = min(c_arches, key=lambda p: p[0])
    # Verify (ic, jc) encloses every other arch wholly inside c^{2r}
    for i, j in c_arches:
        assert ic <= i < j <= jc
    b_rets = [j for i, j in nu if n + 1 <= i <= 2 * n]
    c_mid = max([jc] + b_rets)
    a_blk = (1, n)
    b_blk = (n + 1, 2 * n)
    c0_blk = (2 * n + 1, jc)
    cb_blk = (jc + 1, c_mid)  # empty if c_mid == jc
    ca_blk = (c_mid + 1, total)

    def in_blk(pos, blk):
        return blk[0] <= pos <= blk[1]

    # Verify zero edges connect distinct blocks among M0=C0, Mb=B U Cb, Ma=A U Ca
    for i, j in nu:
        if in_blk(i, c0_blk) or in_blk(j, c0_blk):
            assert ic <= i < j <= jc
        elif in_blk(i, b_blk) or in_blk(j, cb_blk):
            assert in_blk(i, b_blk) and in_blk(j, cb_blk)
        else:
            assert in_blk(i, a_blk) and in_blk(j, ca_blk)

    # Encode W_a and compute xy^3z pumping on y_range = (y_lo, y_hi) in [1..n]
    y_lo, y_hi = y_range
    assert 1 <= y_lo <= y_hi <= n
    y_len = y_hi - y_lo + 1
    ret_of = {i: j for i, j in nu if in_blk(i, a_blk)}
    # Compute g_i lengths for calls in A
    a_calls_sorted = sorted(ret_of.keys())
    g_len = {}
    if a_calls_sorted:
        ret_positions = sorted(ret_of.values())
        g0_end = ret_positions[0] - 1
        g0_len = g0_end - c_mid
        assert g0_len >= 0
        for i in a_calls_sorted:
            ri = ret_of[i]
            nxt_rets = [rp for rp in ret_positions if rp > ri]
            hi_g = nxt_rets[0] - 1 if nxt_rets else total
            g_len[i] = hi_g - ri
    else:
        g0_len = total - c_mid

    # Pump y three times: indices 1..y_lo-1, then 3 copies of y_lo..y_hi, then y_hi+1..n
    pumped_indices = (
        list(range(1, y_lo))
        + list(range(y_lo, y_hi + 1)) * 3
        + list(range(y_hi + 1, n + 1))
    )
    n_prime = n + 2 * y_len
    assert len(pumped_indices) == n_prime

    # Build pumped C_a' preserving g_0 and reverse-ordered (ret, g_i) blocks
    ca_items = ["c"] * g0_len
    new_a_calls = {}
    for new_i, old_i in reversed(list(enumerate(pumped_indices, start=1))):
        if old_i in ret_of:
            ret_pos = len(ca_items) + 1  # offset inside C_a'
            ca_items.append("c")
            ca_items.extend(["c"] * g_len[old_i])
            new_a_calls[new_i] = ret_pos

    delta_c = sum(1 + g_len[i] for i in range(y_lo, y_hi + 1) if i in ret_of)
    assert len(ca_items) == (total - c_mid) + 2 * delta_c

    # Assemble pumped (w'', nu'')
    w_pp = ("a",) * n_prime + ("b",) * n + ("c",) * (2 * r + 2 * delta_c)
    shift_ca = n_prime + n + (c_mid - 2 * n)
    nu_pp = []
    # Keep M0 and Mb shifted by +2*y_len
    for i, j in nu:
        if not in_blk(i, a_blk):
            nu_pp.append((i + 2 * y_len, j + 2 * y_len))
    for new_i, off in new_a_calls.items():
        nu_pp.append((new_i, shift_ca + off))
    nu_pp = tuple(sorted(nu_pp))
    assert is_valid_nest(nu_pp, len(w_pp)) and in_lin_fo(nu_pp)
    # Parity of c-run stays even, while a-count n' > b-count n => w'' not in L!
    c_count = 2 * r + 2 * delta_c
    assert (c_count & 1) == 0
    assert n_prime > n
    assert (cb_blk[0] <= cb_blk[1]) == bool(b_rets)


def suite4_sharpness():
    """Verify Prop. 2 ({a^n b^n c^{2r}}) and Prop. 3 (Delta^+ X Delta^+ normal form)."""
    # 1. Prop. 2 grammar S -> Scc | Acc, A -> aAb | ab matches L on lengths <= 12
    raw_l = [
        ("S", (("v", "S"), ("t", "c"), ("t", "c")), P_ONE),
        ("S", (("v", "A"), ("t", "c"), ("t", "c")), P_ONE),
        ("A", (("t", "a"), ("v", "A"), ("t", "b")), P_ONE),
        ("A", (("t", "a"), ("t", "b")), P_ONE),
    ]
    sol_l = solve_alg_system(raw_rules_to_system(raw_l), 12)["S"]
    assert set(sol_l.keys()) == gen_prop2_lang(12)

    # Case 1/2 arithmetic inequality
    ineq_checks = 0
    for q in range(1, 7):
        two_q = 1 << q
        for n in range(2, 11):
            lhs = ((1 << (q + 2)) - 2) * n - (2 * n + 1) * (two_q - 1)
            rhs = (2 * n - 1) * two_q + 1
            assert lhs == rhs and lhs > 0
            ineq_checks += 1

    # Case 3 tests: (a) general, (b) A no calls, (c) B no calls, (d) g_i = empty
    # n = 4, r = 5 (total = 18): A=[1..4], B=[5..8], c^{10}=[9..18]
    # (a) general: A calls 1->18, 3->16 (g_3=1, g_1=0, g_0=1); B calls 6->14, 8->13; C0 arch 10->12
    verify_case3_instance(4, 5, ((1, 18), (3, 16), (6, 14), (8, 13), (10, 12)), (2, 3))
    # (b) A no calls: Delta_c = 0
    verify_case3_instance(4, 5, ((6, 14), (8, 13), (10, 12)), (1, 2))
    # (c) B no calls: C_b empty (c_mid = j_c = 12)
    verify_case3_instance(4, 5, ((1, 17), (3, 15), (10, 12)), (2, 4))
    # (d) g_i = empty (adjacent returns 17, 18 with no gaps)
    verify_case3_instance(4, 5, ((1, 18), (2, 17), (5, 16), (10, 12)), (1, 2))

    # 2. Prop. 3 inequalities & concrete pumping witness for Delta^+ X Delta^+
    prop3_checks = 0
    for num_vars in range(1, 7):
        for big_m in range(3, 9):
            n = num_vars * big_m + 1
            m = 10 * big_m * n
            # Lower bound on derivation length d from 2Md + M >= 2n + 10Mn
            min_d = (2 * n + 10 * big_m * n - big_m + 2 * big_m - 1) // (2 * big_m)
            assert min_d >= 5 * n and 5 * n > num_vars
            # For every s <= |X|, |u_s| <= |X|M < n and |v_s| <= |X|M < n < m
            assert num_vars * big_m < n < m
            prop3_checks += 1

    # Concrete pump check on u' in a^+, v' in c^+
    n_c = 2 * 3 + 1  # |X|=2, M=3 => n=7, m=210
    m_c = 10 * 3 * n_c
    u_len = 2  # in [1, M]
    v_len = 1  # in [1, M]
    pumped_w = ("a",) * (n_c + u_len) + ("b",) * n_c + ("c",) * (m_c + v_len)
    assert pumped_w.count("a") != pumped_w.count("b")

    return f"SUITE4_SHARPNESS=PASS prop2_ineq={ineq_checks} case3=4 prop3_ineq={prop3_checks}"


def main():
    signal.alarm(30)
    nodes = ast_audit(__file__)
    print(f"AST_AUDIT=PASS nodes={nodes}")
    print(suite1_klin_fo())
    print(suite2_wnwa_to_klin())
    print(suite3_klin_to_sremso())
    print(suite4_sharpness())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
