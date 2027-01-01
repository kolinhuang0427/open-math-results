"""Independent pure-integer verifier for David & Nour (LMCS 10(1:3), 2014), arXiv:1311.0363v3.

Scope: targets/david-nour-lmcs2014-range-property-generators/PROOF.md
Verifies (pure-integer de Bruijn lambda-calculus engine, zero float/div/pow):
  1. SUITE1_ENCODE_NF: verifies F = lam z. t0^, I, W, t* = W W I F are closed,
     F/I/W are in strict beta-normal form with every subterm already a HNF
     (including when t0 has unsolvable subterms Omega, Omega3, or lam x. Omega),
     and F I ->^+_beta t0 in exactly apps(t0) + 1 steps.
  2. SUITE2_SUBST_AND_SOLVABLE: verifies Lemma 3a substitution closure on open
     Spine(V_i, V_f) terms across Clauses 1-4 (capture-free substitution of I
     and F), and verifies every subterm outside L- and R-slots reaches a HNF
     in <= 3 head beta-steps.
  3. SUITE3_BFS_BETAO_EXTRACT: runs bounded BFS over full beta-Omega reductions
     from t* across 13 diverse closed t0 (depth <= 5; firing Omega-steps on
     unsolvable L-slots as delta delta), verifies
     100% Spine closure, closedness, step-by-step Lemma 4 pure-beta extraction
     recovering exact t0, and open-context compatibility C[s] ->^*_beta C[s'].
  4. SUITE4_NEG: verifies c' in FV(R) breaks Spine, Omega inside R breaks Spine
     and extraction (while Omega inside L preserves both), and bare F I loses
     self-reproduction.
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


# --- Pure-integer de Bruijn AST constructors ---

def var(k):
    return (0, k)


def lam(body):
    return (1, body)


def app(fn, arg):
    return (2, fn, arg)


def fv(term):
    tag = term[0]
    if tag == 0:
        return frozenset((term[1],))
    if tag == 1:
        return frozenset(k - 1 for k in fv(term[1]) if k > 0)
    if tag == 2:
        return fv(term[1]) | fv(term[2])
    return frozenset()


def is_closed(term):
    return len(fv(term)) == 0


def shift(term, delta, cutoff=0):
    if delta == 0:
        return term
    tag = term[0]
    if tag == 0:
        k = term[1]
        return var(k + delta) if k >= cutoff else term
    if tag == 1:
        return lam(shift(term[1], delta, cutoff + 1))
    if tag == 2:
        return app(shift(term[1], delta, cutoff), shift(term[2], delta, cutoff))
    return term


def subst(term, idx, val):
    tag = term[0]
    if tag == 0:
        k = term[1]
        if k == idx:
            return val
        return term
    if tag == 1:
        return lam(subst(term[1], idx + 1, shift(val, 1)))
    if tag == 2:
        return app(subst(term[1], idx, val), subst(term[2], idx, val))
    return term


def beta_contract(body, arg):
    """(lam body) arg -> shift(-1, subst(body, 0, shift(+1, arg)))."""
    return shift(subst(body, 0, shift(arg, 1)), -1)


def apps_count(term):
    tag = term[0]
    if tag == 1:
        return apps_count(term[1])
    if tag == 2:
        return 1 + apps_count(term[1]) + apps_count(term[2])
    return 0


def term_size(term):
    tag = term[0]
    if tag == 1:
        return 1 + term_size(term[1])
    if tag == 2:
        return 1 + term_size(term[1]) + term_size(term[2])
    return 1


def is_hnf(term):
    cur = term
    while cur[0] == 1:
        cur = cur[1]
    while cur[0] == 2:
        cur = cur[1]
    return cur[0] == 0


def is_beta_normal(term):
    tag = term[0]
    if tag == 1:
        return is_beta_normal(term[1])
    if tag == 2:
        if term[1][0] == 1:
            return False
        return is_beta_normal(term[1]) and is_beta_normal(term[2])
    return True


def all_subterms(term):
    out = [term]
    tag = term[0]
    if tag == 1:
        out.extend(all_subterms(term[1]))
    elif tag == 2:
        out.extend(all_subterms(term[1]))
        out.extend(all_subterms(term[2]))
    return out


def contains_subterm(haystack, needle):
    if haystack == needle:
        return True
    tag = haystack[0]
    if tag == 1:
        return contains_subterm(haystack[1], needle)
    if tag == 2:
        return contains_subterm(haystack[1], needle) or contains_subterm(haystack[2], needle)
    return False


def one_step_beta(term):
    """All distinct 1-step beta-reducts of term."""
    seen = set()
    out = []

    def add(t):
        if t not in seen:
            seen.add(t)
            out.append(t)

    tag = term[0]
    if tag == 1:
        for b2 in one_step_beta(term[1]):
            add(lam(b2))
    elif tag == 2:
        fn, arg = term[1], term[2]
        if fn[0] == 1:
            add(beta_contract(fn[1], arg))
        for fn2 in one_step_beta(fn):
            add(app(fn2, arg))
        for arg2 in one_step_beta(arg):
            add(app(fn, arg2))
    return out


def head_beta_step(term):
    """Single leftmost-outermost head beta-step, or None if HNF."""
    if term[0] == 1:
        sub = head_beta_step(term[1])
        return lam(sub) if sub is not None else None
    if term[0] == 2:
        fn, arg = term[1], term[2]
        if fn[0] == 1:
            return beta_contract(fn[1], arg)
        sub = head_beta_step(fn)
        return app(sub, arg) if sub is not None else None
    return None


def reaches_hnf_in(term, max_steps):
    cur = term
    for step in range(max_steps + 1):
        if is_hnf(cur):
            return True, step
        nxt = head_beta_step(cur)
        if nxt is None:
            return False, step
        cur = nxt
    return False, max_steps


# --- Standard combinators & PROOF.md encodings ---

I_COMB = lam(var(0))
K_COMB = lam(lam(var(1)))
S_COMB = lam(lam(lam(app(app(var(2), var(0)), app(var(1), var(0))))))
DELTA = lam(app(var(0), var(0)))
OMEGA = app(DELTA, DELTA)
W3 = lam(app(app(var(0), var(0)), var(0)))
OMEGA3 = app(W3, W3)
Y_COMB = lam(
    app(
        lam(app(var(1), app(var(0), var(0)))),
        lam(app(var(1), app(var(0), var(0)))),
    )
)
# W = lam x. lam i. lam f. lam c. c (f i) (x x i f)
W_COMB = lam(
    lam(
        lam(
            lam(
                app(
                    app(var(0), app(var(1), var(2))),
                    app(app(app(var(3), var(3)), var(2)), var(1)),
                )
            )
        )
    )
)


def encode_body(term, depth=0):
    """Translate term with fresh z bound at de Bruijn index `depth`."""
    tag = term[0]
    if tag == 0:
        assert term[1] < depth, f"term not closed at depth {depth}: {term}"
        return term
    if tag == 1:
        return lam(encode_body(term[1], depth + 1))
    if tag == 2:
        return app(
            app(var(depth), encode_body(term[1], depth)),
            encode_body(term[2], depth),
        )
    raise AssertionError(f"unexpected AST tag: {tag}")


def make_F(t0):
    return lam(encode_body(t0, 0))


def make_tstar(t0):
    return app(app(app(W_COMB, W_COMB), I_COMB), make_F(t0))


def decode_body_steps(orig_m, cur_m):
    """Exact structural steps from Lemma 1b: contract only z-inserted I redexes."""
    tag = orig_m[0]
    if tag == 0:
        assert cur_m == orig_m
        return []
    if tag != 1 and tag != 2:
        raise AssertionError(f"unexpected AST tag: {tag}")
    if tag == 1:
        assert cur_m[0] == 1
        return [lam(s) for s in decode_body_steps(orig_m[1], cur_m[1])]
    # orig_m == app(a, b); cur_m == app(app(I, ca), cb)
    a, b = orig_m[1], orig_m[2]
    assert cur_m[0] == 2 and cur_m[1][0] == 2 and cur_m[1][1] == I_COMB
    ca, cb = cur_m[1][2], cur_m[2]
    out = [app(ca, cb)]
    for sa in decode_body_steps(a, ca):
        out.append(app(sa, cb))
    for sb in decode_body_steps(b, cb):
        out.append(app(a, sb))
    return out


def decode_FI_trace(t0, f_term):
    """Explicit step-by-step pure-beta reduction F I ->^+_beta t0 in apps(t0) + 1 steps."""
    cur = app(f_term, I_COMB)
    steps = [cur]
    step1 = beta_contract(f_term[1], I_COMB)
    assert step1 in one_step_beta(cur)
    cur = step1
    steps.append(cur)
    for nxt in decode_body_steps(t0, step1):
        assert nxt in one_step_beta(cur)
        cur = nxt
        steps.append(cur)
    assert cur == t0
    assert len(steps) - 1 == apps_count(t0) + 1
    return steps


def test_terms():
    return [
        ("I", I_COMB),
        ("I_I", app(I_COMB, I_COMB)),
        ("K_I_I", app(app(K_COMB, I_COMB), I_COMB)),
        ("S_K_K", app(app(S_COMB, K_COMB), K_COMB)),
        ("Omega", OMEGA),
        ("Omega3", OMEGA3),
        ("Y", Y_COMB),
        ("delta_I", app(DELTA, I_COMB)),
        ("lam_Omega", lam(OMEGA)),
        ("lam_Omega3", lam(OMEGA3)),
        ("lam_xy_Omega", lam(lam(app(app(var(1), var(0)), OMEGA)))),
        ("lam_z_collision", lam(app(lam(var(1)), var(0)))),
        ("nested_II", app(app(I_COMB, I_COMB), app(I_COMB, I_COMB))),
    ]


# --- Exact 4-clause Spine(V_i, V_f) recognizer & Lemma 4 extractor ---

def is_alpha_ok(term, v_i):
    return term == I_COMB or (term[0] == 0 and term[1] in v_i)


def is_beta_ok(term, v_f, f_term):
    return term == f_term or (term[0] == 0 and term[1] in v_f)


def match_spine(term, v_i, v_f, f_term):
    """Return (clause, parts) if term in Spine(v_i, v_f), else None."""
    # Clause 1: W W alpha beta
    if term[0] == 2 and term[1][0] == 2 and term[1][1][0] == 2:
        if term[1][1][1] == W_COMB and term[1][1][2] == W_COMB:
            alpha = term[1][2]
            beta = term[2]
            if is_alpha_ok(alpha, v_i) and is_beta_ok(beta, v_f, f_term):
                return (1, (alpha, beta))

    # Clause 2: (lam i'. lam f'. lam c'. c' L R) alpha beta
    if term[0] == 2 and term[1][0] == 2 and term[1][1][0] == 1:
        b1 = term[1][1][1]
        if b1[0] == 1 and b1[1][0] == 1:
            inner = b1[1][1]
            if inner[0] == 2 and inner[1][0] == 2 and inner[1][1] == var(0):
                alpha = term[1][2]
                beta = term[2]
                L = inner[1][2]
                R = inner[2]
                if (
                    is_alpha_ok(alpha, v_i)
                    and is_beta_ok(beta, v_f, f_term)
                    and (0 not in fv(R))
                ):
                    vi_p = frozenset(k + 3 for k in v_i) | frozenset((2,))
                    vf_p = frozenset(k + 3 for k in v_f) | frozenset((1,))
                    if match_spine(R, vi_p, vf_p, f_term) is not None:
                        return (2, (alpha, beta, L, R, vi_p, vf_p))

    # Clause 3: (lam f'. lam c'. c' L R) beta
    if term[0] == 2 and term[1][0] == 1 and term[1][1][0] == 1:
        inner = term[1][1][1]
        if inner[0] == 2 and inner[1][0] == 2 and inner[1][1] == var(0):
            beta = term[2]
            L = inner[1][2]
            R = inner[2]
            if is_beta_ok(beta, v_f, f_term) and (0 not in fv(R)):
                vi_p = frozenset(k + 2 for k in v_i)
                vf_p = frozenset(k + 2 for k in v_f) | frozenset((1,))
                if match_spine(R, vi_p, vf_p, f_term) is not None:
                    return (3, (beta, L, R, vi_p, vf_p))

    # Clause 4: lam c'. c' L R
    if term[0] == 1:
        inner = term[1]
        if inner[0] == 2 and inner[1][0] == 2 and inner[1][1] == var(0):
            L = inner[1][2]
            R = inner[2]
            if 0 not in fv(R):
                vi_p = frozenset(k + 1 for k in v_i)
                vf_p = frozenset(k + 1 for k in v_f)
                if match_spine(R, vi_p, vf_p, f_term) is not None:
                    return (4, (L, R, vi_p, vf_p))

    return None


def in_spine(term, v_i, v_f, f_term):
    return match_spine(term, v_i, v_f, f_term) is not None


def check_outside_LR_solvable(term, v_i, v_f, f_term):
    """Verify every subterm outside L- and R-slots reaches HNF in <= 3 head beta-steps."""
    m = match_spine(term, v_i, v_f, f_term)
    assert m is not None
    cls, parts = m
    if cls == 1:
        for sub in all_subterms(term):
            ok, steps = reaches_hnf_in(sub, 3)
            assert ok and steps <= 3
        return
    if cls == 2:
        alpha, beta, L, R, vi_p, vf_p = parts
        outer_nodes = [
            term,
            term[1],
            term[1][1],
            term[1][1][1],
            term[1][1][1][1],
            term[1][1][1][1][1],
            term[1][1][1][1][1][1],
            term[1][1][1][1][1][1][1],
        ]
        for node in outer_nodes:
            ok, steps = reaches_hnf_in(node, 3)
            assert ok and steps <= 3
        for sub in all_subterms(alpha) + all_subterms(beta):
            assert is_hnf(sub)
        assert L is not None
        check_outside_LR_solvable(R, vi_p, vf_p, f_term)
        return
    if cls == 3:
        beta, L, R, vi_p, vf_p = parts
        outer_nodes = [
            term,
            term[1],
            term[1][1],
            term[1][1][1],
            term[1][1][1][1],
            term[1][1][1][1][1],
        ]
        for node in outer_nodes:
            ok, steps = reaches_hnf_in(node, 3)
            assert ok and steps <= 3
        for sub in all_subterms(beta):
            assert is_hnf(sub)
        assert L is not None
        check_outside_LR_solvable(R, vi_p, vf_p, f_term)
        return
    # Clause 4
    L, R, vi_p, vf_p = parts
    outer_nodes = [term, term[1], term[1][1], term[1][1][1]]
    for node in outer_nodes:
        ok, steps = reaches_hnf_in(node, 3)
        assert ok and steps <= 3
    assert L is not None
    check_outside_LR_solvable(R, vi_p, vf_p, f_term)


def extract_pure_beta_trace(s, t0, f_term):
    """Constructive Lemma 4 pure-beta trace s = s_0 ->_beta ... ->_beta s_m with t0 in s_m."""
    m = match_spine(s, frozenset(), frozenset(), f_term)
    assert m is not None
    cls, parts = m
    if cls == 1:
        # s = W W I F ->^3 lam c. c (F I) (W W I F) ->^+ lam c. c t0 (W W I F)
        trace = [s]
        cur = s
        for _ in range(3):
            nxt = head_beta_step(cur)
            assert nxt is not None and nxt in one_step_beta(cur)
            cur = nxt
            trace.append(cur)
        # Now cur = lam(app(app(var(0), app(F, I)), app(app(app(W, W), I), F)))
        fi_steps = decode_FI_trace(t0, f_term)
        r_tail = cur[1][2]
        for mid_l in fi_steps[1:]:
            nxt = lam(app(app(var(0), mid_l), r_tail))
            assert nxt in one_step_beta(cur)
            cur = nxt
            trace.append(cur)
        assert contains_subterm(cur, t0)
        return trace

    if cls == 2:
        # (lam lam lam c' L R) I F ->^2 lam c' L' R'
        trace = [s]
        cur = s
        for _ in range(2):
            nxt = head_beta_step(cur)
            assert nxt is not None and nxt in one_step_beta(cur)
            cur = nxt
            trace.append(cur)
        inner = cur[1]
        L_p, R_p = inner[1][2], inner[2]
        # Note R_p has 0 not in FV(R_p), so shift(-1, R_p) is closed Spine!
        r_closed = shift(R_p, -1)
        sub_trace = extract_pure_beta_trace(r_closed, t0, f_term)
        for r_step in sub_trace[1:]:
            nxt = lam(app(app(var(0), L_p), shift(r_step, 1)))
            assert nxt in one_step_beta(cur)
            cur = nxt
            trace.append(cur)
        assert contains_subterm(cur, t0)
        return trace

    if cls == 3:
        # (lam lam c' L R) F -> lam c' L' R'
        trace = [s]
        cur = head_beta_step(s)
        assert cur is not None and cur in one_step_beta(s)
        trace.append(cur)
        inner = cur[1]
        L_p, R_p = inner[1][2], inner[2]
        r_closed = shift(R_p, -1)
        sub_trace = extract_pure_beta_trace(r_closed, t0, f_term)
        for r_step in sub_trace[1:]:
            nxt = lam(app(app(var(0), L_p), shift(r_step, 1)))
            assert nxt in one_step_beta(cur)
            cur = nxt
            trace.append(cur)
        assert contains_subterm(cur, t0)
        return trace

    # Clause 4: lam c' L R
    L_p, R_p, _, _ = parts
    trace = [s]
    cur = s
    r_closed = shift(R_p, -1)
    sub_trace = extract_pure_beta_trace(r_closed, t0, f_term)
    for r_step in sub_trace[1:]:
        nxt = lam(app(app(var(0), L_p), shift(r_step, 1)))
        assert nxt in one_step_beta(cur)
        cur = nxt
        trace.append(cur)
    assert contains_subterm(cur, t0)
    return trace


def suite1_encode_nf():
    """Verify Lemma 1a/1b and Step 2: closedness, strict beta-NF, HNF subterms, F I ->^+ t0."""
    # Check W and I
    assert is_closed(I_COMB) and is_beta_normal(I_COMB)
    assert all(is_hnf(sub) for sub in all_subterms(I_COMB))
    assert is_closed(W_COMB) and is_beta_normal(W_COMB)
    assert all(is_hnf(sub) for sub in all_subterms(W_COMB))

    checked = 0
    for _, t0 in test_terms():
        assert is_closed(t0)
        f_term = make_F(t0)
        t_star = make_tstar(t0)
        assert is_closed(f_term) and is_closed(t_star)
        assert is_beta_normal(f_term)
        assert all(is_hnf(sub) for sub in all_subterms(f_term))
        trace = decode_FI_trace(t0, f_term)
        assert trace[0] == app(f_term, I_COMB) and trace[-1] == t0
        checked += 1

    return f"SUITE1_ENCODE_NF=PASS terms={checked}"


def suite2_subst_and_solvable():
    """Verify Lemma 3a substitution closure and <= 3-step HNF solvability outside L/R."""
    f_term = make_F(app(I_COMB, I_COMB))
    # Build open Spine terms over Clauses 1..4 with placeholders in V_i, V_f
    # Use indices 10 (in V_i) and 20 (in V_f), plus u = 30 to substitute away.
    vi = frozenset((10,))
    vf = frozenset((20,))
    vi_u = frozenset((10, 30))
    vf_u = frozenset((20, 30))

    c1_i = app(app(app(W_COMB, W_COMB), var(30)), var(20))
    c1_f = app(app(app(W_COMB, W_COMB), var(10)), var(30))
    c2_i = app(
        app(
            lam(lam(lam(app(app(var(0), app(var(1), var(2))), shift(c1_i, 3))))),
            var(30),
        ),
        F_ := f_term,
    )
    c3_f = app(
        lam(lam(app(app(var(0), OMEGA), shift(c1_f, 2)))),
        var(30),
    )
    c4_i = lam(app(app(var(0), OMEGA), shift(c2_i, 1)))
    c4_f = lam(app(app(var(0), var(31)), shift(c3_f, 1)))

    checks = 0
    for term in (c1_i, c2_i, c4_i):
        assert in_spine(term, vi_u, vf, F_)
        check_outside_LR_solvable(term, vi_u, vf, F_)
        for alpha in (I_COMB, var(10)):
            sub_t = subst(term, 30, alpha)
            assert in_spine(sub_t, vi, vf, F_)
            check_outside_LR_solvable(sub_t, vi, vf, F_)
            checks += 1
    for term in (c1_f, c3_f, c4_f):
        assert in_spine(term, vi, vf_u, F_)
        check_outside_LR_solvable(term, vi, vf_u, F_)
        for beta in (F_, var(20)):
            sub_t = subst(term, 30, beta)
            assert in_spine(sub_t, vi, vf, F_)
            check_outside_LR_solvable(sub_t, vi, vf, F_)
            checks += 1

    return f"SUITE2_SUBST_AND_SOLVABLE=PASS subst_checks={checks}"


def replace_L_subterms(term, v_i, v_f, f_term, new_L, only_unsolvable=False):
    """Generate 1-step Omega-reducts inside L-slots (and verify none exist outside L/R)."""
    m = match_spine(term, v_i, v_f, f_term)
    assert m is not None
    cls, parts = m
    out = []
    if cls == 1:
        return out
    if cls == 2:
        alpha, beta, L, R, vi_p, vf_p = parts
        if (not only_unsolvable) or (not reaches_hnf_in(L, 6)[0]):
            if L != new_L:
                out.append(app(app(lam(lam(lam(app(app(var(0), new_L), R)))), alpha), beta))
        for R2 in replace_L_subterms(R, vi_p, vf_p, f_term, new_L, only_unsolvable):
            out.append(app(app(lam(lam(lam(app(app(var(0), L), R2)))), alpha), beta))
        return out
    if cls == 3:
        beta, L, R, vi_p, vf_p = parts
        if (not only_unsolvable) or (not reaches_hnf_in(L, 6)[0]):
            if L != new_L:
                out.append(app(lam(lam(app(app(var(0), new_L), R))), beta))
        for R2 in replace_L_subterms(R, vi_p, vf_p, f_term, new_L, only_unsolvable):
            out.append(app(lam(lam(app(app(var(0), L), R2))), beta))
        return out
    L, R, vi_p, vf_p = parts
    if (not only_unsolvable) or (not reaches_hnf_in(L, 6)[0]):
        if L != new_L:
            out.append(lam(app(app(var(0), new_L), R)))
    for R2 in replace_L_subterms(R, vi_p, vf_p, f_term, new_L, only_unsolvable):
        out.append(lam(app(app(var(0), L), R2)))
    return out


def wrap_open_ctx(term):
    """C[.] = lam a. a [] b (b is free var(0) outside, var(1) inside)."""
    return lam(app(app(var(0), shift(term, 1)), var(1)))


def suite3_bfs_betao_extract():
    """Bounded BFS over beta-Omega reductions + pure-beta Lemma 4 extraction + open C[.]."""
    total_reducts = 0
    total_omega_fires = 0
    total_ctx_checks = 0
    unsolvable_omega_fired = 0

    for name, t0 in test_terms():
        f_term = make_F(t0)
        t_star = make_tstar(t0)
        assert in_spine(t_star, frozenset(), frozenset(), f_term)

        visited = {t_star}
        frontier = [(t_star, 0)]
        max_depth = 5
        max_visited = 45

        while frontier:
            cur, depth = frontier.pop(0)
            assert in_spine(cur, frozenset(), frozenset(), f_term)
            assert is_closed(cur)
            check_outside_LR_solvable(cur, frozenset(), frozenset(), f_term)

            # Pure-beta Lemma 4 extraction on every reachable state
            trace = extract_pure_beta_trace(cur, t0, f_term)
            assert trace[0] == cur and contains_subterm(trace[-1], t0)
            total_reducts += 1

            # Open context compatibility check on a representative sample
            if total_reducts % 5 == 0 or depth == 0:
                c_cur = wrap_open_ctx(cur)
                for step_idx in range(len(trace) - 1):
                    c_next = wrap_open_ctx(trace[step_idx + 1])
                    assert c_next in one_step_beta(c_cur)
                    c_cur = c_next
                assert contains_subterm(c_cur, t0)
                total_ctx_checks += 1

            if depth >= max_depth or len(visited) >= max_visited:
                continue

            # All 1-step beta-reducts
            next_terms = one_step_beta(cur)
            # 1-step Omega-reducts on unsolvable L-slots (Omega = delta delta)
            om_reducts = replace_L_subterms(cur, frozenset(), frozenset(), f_term, OMEGA, only_unsolvable=True)
            if om_reducts:
                total_omega_fires += len(om_reducts)
                if name in ("Omega", "Omega3"):
                    unsolvable_omega_fired += 1

            for nxt in next_terms + om_reducts:
                if nxt not in visited and term_size(nxt) <= 220 and len(visited) < max_visited:
                    visited.add(nxt)
                    frontier.append((nxt, depth + 1))

    assert unsolvable_omega_fired >= 2, "expected real Omega-step firing on Omega and Omega3"
    return (
        f"SUITE3_BFS_BETAO_EXTRACT=PASS terms=13 reducts={total_reducts} "
        f"omega_fires={total_omega_fires} ctx_checks={total_ctx_checks} "
        f"unsolv_fired={unsolvable_omega_fired}"
    )


def suite4_neg():
    """Negative checks: c' in FV(R), Omega in R vs L, bare F I."""
    t0 = app(I_COMB, I_COMB)
    f_term = make_F(t0)

    # 1. Putting c' (de Bruijn 0) inside R breaks Spine Clause 4 (capture hazard)
    bad_c_in_r = lam(app(app(var(0), OMEGA), var(0)))
    assert not in_spine(bad_c_in_r, frozenset(), frozenset(), f_term)

    # 2. Putting Omega inside L preserves Spine and extraction;
    #    putting it inside R breaks Spine!
    good_l_om = lam(app(app(var(0), OMEGA), shift(make_tstar(t0), 1)))
    assert in_spine(good_l_om, frozenset(), frozenset(), f_term)
    assert contains_subterm(extract_pure_beta_trace(good_l_om, t0, f_term)[-1], t0)

    bad_r_om = lam(app(app(var(0), t0), OMEGA))
    assert not in_spine(bad_r_om, frozenset(), frozenset(), f_term)

    # 3. Bare F I normalizes to I I (cannot reproduce another copy of I I or K)
    fi_norm = decode_FI_trace(t0, f_term)[-1]
    assert fi_norm == t0
    assert not in_spine(fi_norm, frozenset(), frozenset(), f_term)
    assert one_step_beta(fi_norm) == [I_COMB]
    assert one_step_beta(I_COMB) == []

    return "SUITE4_NEG=PASS c_in_r=REJECT omega_L=OK omega_R=REJECT bare_FI=OK"


def main():
    signal.alarm(30)
    nodes = ast_audit(__file__)
    print(f"AST_AUDIT=PASS nodes={nodes}")
    print(suite1_encode_nf())
    print(suite2_subst_and_solvable())
    print(suite3_bfs_betao_extract())
    print(suite4_neg())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
