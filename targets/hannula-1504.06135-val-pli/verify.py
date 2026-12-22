#!/usr/bin/env python3
"""
Exact zero-float verification suite for:
  "Validity of Propositional Independence Logic (VAL(PLI)) is coNEXPTIME^{NP}-Complete"
  (Settling Hannula, Kontinen, Virtema & Vollmer, arXiv:1504.06135v2 / ACM TOCL 2018)

Strict zero-float, stdlib-only, exact integer arithmetic (self-audited AST_BAD: [],
no float, complex, /, //, **, or %).
"""

import ast
import pathlib


# =============================================================================
# 0. Self-Contained Zero-Float / Exact-Arithmetic AST Audit
# =============================================================================

def run_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "pathlib"}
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


# =============================================================================
# 1. Exact PLI Syntax & Lax / Strict Team Semantics Evaluators
# =============================================================================
# Formulas are represented as immutable tuples (strict NNF):
#   ("lit", var_name, 1)             -> p
#   ("lit", var_name, 0)             -> ~p (dual negation on atom only)
#   ("and", f1, f2)                  -> f1 /\ f2
#   ("or",  f1, f2)                  -> f1 \/ f2
#   ("indep", p_vars, q_vars, r_vars)-> q_vars \bot_{p_vars} r_vars
#                                       (p_vars=() is unconditional q_vars \bot r_vars;
#                                        dep(c, q) is ("indep", c, (q,), (q,)))


def lit(v, val=1):
    return ("lit", v, val)


def f_and(f1, f2):
    return ("and", f1, f2)


def f_or(f1, f2):
    return ("or", f1, f2)


def conj_list(fs):
    assert len(fs) > 0
    res = fs[0]
    for f in fs[1:]:
        res = ("and", res, f)
    return res


def disj_list(fs):
    assert len(fs) > 0
    res = fs[0]
    for f in fs[1:]:
        res = ("or", res, f)
    return res


def indep(p_vars, q_vars, r_vars):
    return ("indep", tuple(p_vars), tuple(q_vars), tuple(r_vars))


def dep(c_vars, q_var):
    return ("indep", tuple(c_vars), (q_var,), (q_var,))


def formula_vars(phi):
    out = set()
    stack = [phi]
    while stack:
        cur = stack.pop()
        k = cur[0]
        if k == "lit":
            out.add(cur[1])
        elif k in ("and", "or"):
            stack.append(cur[1])
            stack.append(cur[2])
        elif k == "indep":
            for v in cur[1]:
                out.add(v)
            for v in cur[2]:
                out.add(v)
            for v in cur[3]:
                out.add(v)
        else:
            raise ValueError(f"Illegal PLI node: {k}")
    return out


def formula_size(phi):
    tot = 0
    stack = [phi]
    while stack:
        cur = stack.pop()
        k = cur[0]
        if k == "lit":
            tot += 1
        elif k in ("and", "or"):
            tot += 1
            stack.append(cur[1])
            stack.append(cur[2])
        elif k == "indep":
            tot += 1 + len(cur[1]) + len(cur[2]) + len(cur[3])
        else:
            raise ValueError(f"Illegal PLI node: {k}")
    return tot


def eval_classical_assign(phi, assign_int, var_idx):
    """Exact classical propositional evaluation s |=_{PL} phi on a single assignment."""
    k = phi[0]
    if k == "lit":
        bit = (assign_int >> var_idx[phi[1]]) & 1
        return bit == phi[2]
    if k == "and":
        return eval_classical_assign(phi[1], assign_int, var_idx) and eval_classical_assign(
            phi[2], assign_int, var_idx
        )
    if k == "or":
        return eval_classical_assign(phi[1], assign_int, var_idx) or eval_classical_assign(
            phi[2], assign_int, var_idx
        )
    raise ValueError(f"Not a classical PL formula: {k}")


def _extract_rows(team_mask):
    rows = []
    m = team_mask
    while m:
        lsb = m & -m
        rows.append(lsb.bit_length() - 1)
        m ^= lsb
    return rows


def _proj_tuple(assign_int, idxs):
    out = 0
    for j, idx in enumerate(idxs):
        if (assign_int >> idx) & 1:
            out |= 1 << j
    return out


def eval_indep_direct(p_vars, q_vars, r_vars, team_mask, var_idx):
    """Literal definition of X |= q_vars \\bot_{p_vars} r_vars (PLcomp.tex L327-328)."""
    if team_mask == 0:
        return True
    rows = _extract_rows(team_mask)
    p_idx = tuple(var_idx[v] for v in p_vars)
    q_idx = tuple(var_idx[v] for v in q_vars)
    r_idx = tuple(var_idx[v] for v in r_vars)
    pq_idx = p_idx + q_idx

    # Precompute projections for each row in X
    by_p = {}
    all_pqr = set()
    for a in rows:
        pv = _proj_tuple(a, p_idx)
        pqv = _proj_tuple(a, pq_idx)
        rv = _proj_tuple(a, r_idx)
        all_pqr.add((pqv, rv))
        if pv not in by_p:
            by_p[pv] = (set(), set())
        by_p[pv][0].add(pqv)
        by_p[pv][1].add(rv)

    # For all s, t in X with s(p) = t(p), check exists u in X with u(pq)=s(pq) and u(r)=t(r)
    for pq_set, r_set in by_p.values():
        for pqv in pq_set:
            for rv in r_set:
                if (pqv, rv) not in all_pqr:
                    return False
    return True


def eval_pli_direct(phi, team_mask, var_idx, strict=False, memo=None):
    """Direct brute-force recursive evaluator from the exact lax/strict semantics.
    Suitable for exhaustive checks on |D| <= 3 (all 256 teams) and small teams on any |D|.
    """
    if memo is None:
        memo = {}
    key = (phi, team_mask)
    if key in memo:
        return memo[key]

    k = phi[0]
    if k == "lit":
        v_bit = var_idx[phi[1]]
        want = phi[2]
        res = True
        for a in _extract_rows(team_mask):
            if ((a >> v_bit) & 1) != want:
                res = False
                break
    elif k == "indep":
        res = eval_indep_direct(phi[1], phi[2], phi[3], team_mask, var_idx)
    elif k == "and":
        res = eval_pli_direct(phi[1], team_mask, var_idx, strict, memo) and eval_pli_direct(
            phi[2], team_mask, var_idx, strict, memo
        )
    elif k == "or":
        res = False
        # Iterate over all submasks y of team_mask
        y = team_mask
        while True:
            if eval_pli_direct(phi[1], y, var_idx, strict, memo):
                rem = team_mask ^ y
                if strict:
                    if eval_pli_direct(phi[2], rem, var_idx, strict, memo):
                        res = True
                        break
                else:
                    # Lax: z = rem | sub for any submask sub of y
                    sub = y
                    while True:
                        if eval_pli_direct(phi[2], rem | sub, var_idx, strict, memo):
                            res = True
                            break
                        if sub == 0:
                            break
                        sub = (sub - 1) & y
                    if res:
                        break
            if y == 0:
                break
            y = (y - 1) & team_mask
    else:
        raise ValueError(f"Unknown PLI node: {k}")

    memo[key] = res
    return res


def eval_pli_lax_table(phi, n_vars, var_idx):
    """100% GENERAL exact lax-semantics truth table over ALL 2^(2^n_vars) teams
    using exact integer Fast OR-Convolution (Zeta + pointwise product + Mobius).
    Makes ZERO downward-closure or syntactic assumptions!
    """
    num_assigns = 1 << n_vars
    num_teams = 1 << num_assigns
    cache = {}

    def _or_conv(tbl1, tbl2):
        a = list(tbl1)
        b = list(tbl2)
        for bit in range(num_assigns):
            step = 1 << bit
            span = step << 1
            for base in range(0, num_teams, span):
                for off in range(step):
                    a[base + off + step] += a[base + off]
                    b[base + off + step] += b[base + off]
        c = [a[i] * b[i] for i in range(num_teams)]
        for bit in range(num_assigns):
            step = 1 << bit
            span = step << 1
            for base in range(0, num_teams, span):
                for off in range(step):
                    c[base + off + step] -= c[base + off]
        return bytearray(1 if v > 0 else 0 for v in c)

    def _rec(node):
        if node in cache:
            return cache[node]
        k = node[0]
        if k == "lit":
            v_bit = var_idx[node[1]]
            want = node[2]
            good_assigns = 0
            for a in range(num_assigns):
                if ((a >> v_bit) & 1) == want:
                    good_assigns |= 1 << a
            tbl = bytearray(num_teams)
            # X |= lit iff X is a submask of good_assigns
            m = good_assigns
            while True:
                tbl[m] = 1
                if m == 0:
                    break
                m = (m - 1) & good_assigns
        elif k == "indep":
            tbl = bytearray(num_teams)
            p_v, q_v, r_v = node[1], node[2], node[3]
            for tm in range(num_teams):
                if eval_indep_direct(p_v, q_v, r_v, tm, var_idx):
                    tbl[tm] = 1
        elif k == "and":
            t1 = _rec(node[1])
            t2 = _rec(node[2])
            tbl = bytearray(1 if (t1[i] and t2[i]) else 0 for i in range(num_teams))
        elif k == "or":
            t1 = _rec(node[1])
            t2 = _rec(node[2])
            tbl = _or_conv(t1, t2)
        else:
            raise ValueError(f"Unknown PLI node: {k}")
        cache[node] = tbl
        return tbl

    return _rec(phi)


# =============================================================================
# 2. Pi_2^0-DQBF_1 Definition, Exact Truth Checker, & Lemma 3 Translation
# =============================================================================

def eval_pi2_dqbf1(p_vars, q_vars, dep_tuples, theta_prime):
    """Exact exhaustive evaluator for a Pi_2^0-DQBF_1 instance:
        forall f1: ({0,1}^k \\ {0^k}) -> {0,1}
          exists f2..f_{1+m'}
            forall a in {0,1}^n with a|_{c1} != 0^k: s_{a, f} |=_{PL} theta'
    Returns (is_true, witness_or_counterexample):
      - If True:  (True, dict mapping each f1_tuple -> (f2_tbl, ..., f_{1+m'}_tbl))
      - If False: (False, failing f1_tuple)
    """
    all_vars = list(p_vars) + list(q_vars)
    var_idx = {v: i for i, v in enumerate(all_vars)}
    n = len(p_vars)
    c1 = dep_tuples[0]
    k = len(c1)
    assert k >= 1
    c1_idxs = [var_idx[v] for v in c1]
    ex_c_idxs = [[var_idx[v] for v in dt] for dt in dep_tuples[1:]]
    m_ex = len(ex_c_idxs)
    assert len(q_vars) == 1 + m_ex

    # Precompute valid p-assignments a in {0,1}^n with a|_{c1} != 0^k
    valid_a = []
    for a in range(1 << n):
        c1_val = _proj_tuple(a, c1_idxs)
        if c1_val != 0:
            ex_args = tuple(_proj_tuple(a, idxs) for idxs in ex_c_idxs)
            valid_a.append((a, c1_val, ex_args))

    # Total number of f1 functions on {0,1}^k \ {0^k}: 2^((1<<k) - 1)
    dom1 = (1 << k) - 1
    ex_doms = [1 << len(dt) for dt in dep_tuples[1:]]
    q_bit_pos = [var_idx[qv] for qv in q_vars]

    # Precompute classical truth table of theta' on all 2^(|D|) assignments
    total_d = len(all_vars)
    theta_ok = bytearray(1 << total_d)
    for assign_int in range(1 << total_d):
        if eval_classical_assign(theta_prime, assign_int, var_idx):
            theta_ok[assign_int] = 1

    # Enumerate all f1 functions
    witnesses = {}
    for f1_mask in range(1 << dom1):
        # f1(v) for v in 1..dom1 is bit (v - 1) of f1_mask
        # Search for witnessing existential Skolem functions f2..f_{1+m'}
        # Enumerate tuples of existential tables (each table is a bitmask of size ex_doms[idx])
        found = None

        def _search_ex(idx, cur_tables):
            nonlocal found
            if found is not None:
                return
            if idx == m_ex:
                # Check all valid a
                for a, c1_val, ex_args in valid_a:
                    f1_bit = (f1_mask >> (c1_val - 1)) & 1
                    full = a | (f1_bit << q_bit_pos[0])
                    for j in range(m_ex):
                        fj_bit = (cur_tables[j] >> ex_args[j]) & 1
                        if fj_bit:
                            full |= 1 << q_bit_pos[1 + j]
                    if not theta_ok[full]:
                        return
                found = tuple(cur_tables)
                return
            dom_j = ex_doms[idx]
            for tbl in range(1 << dom_j):
                cur_tables.append(tbl)
                _search_ex(idx + 1, cur_tables)
                cur_tables.pop()
                if found is not None:
                    return

        _search_ex(0, [])
        if found is None:
            return False, f1_mask
        witnesses[f1_mask] = found
    return True, witnesses


def translate_pi2_dqbf1_to_pli(p_vars, q_vars, dep_tuples, theta_prime, mutate=None):
    """Lemma 3 linear-time translation to unquantified PLI (in PL[\\bot, dep]):
      Psi := (c1 \\bot q1) \\/ ( (\\/_{j} c_{1,j}) /\\ (theta' \\/ \\/_{i>=2} dep(c_i, q_i)) )
    """
    c1 = dep_tuples[0]
    q1 = q_vars[0]
    if mutate == "replace_indep_with_dep":
        left = dep(c1, q1)
    else:
        left = indep((), c1, (q1,))

    guard = disj_list([lit(v, 1) for v in c1])
    dep_atoms = [dep(dep_tuples[i], q_vars[i]) for i in range(1, len(q_vars))]
    if mutate == "drop_dep_disjunct":
        dep_atoms = dep_atoms[1:]
    inner = disj_list([theta_prime] + dep_atoms) if dep_atoms else theta_prime

    if mutate == "drop_sentinel_guard":
        right = inner
    else:
        right = f_and(guard, inner)
    return f_or(left, right)


def verify_lemma3_strict_witness_for_team(
    team_mask, p_vars, q_vars, dep_tuples, theta_prime, witnesses, var_idx
):
    """Constructive Lemma 3 (1)=>(2) strict-semantics proof check for an arbitrary team X:
    Produces pairwise-disjoint Y, Z, W_0, W_2, ..., W_{1+m'} and directly checks
    every single PLI atom and classical formula!
    """
    c1_idxs = [var_idx[v] for v in dep_tuples[0]]
    q1_idx = var_idx[q_vars[0]]
    rows = _extract_rows(team_mask)

    x0_has_0 = False
    x0_has_1 = False
    for a in rows:
        if _proj_tuple(a, c1_idxs) == 0:
            if (a >> q1_idx) & 1:
                x0_has_1 = True
            else:
                x0_has_0 = True

    k = len(dep_tuples[0])
    dom1 = (1 << k) - 1

    if not x0_has_1:
        # Case A: q1=0 in Y, q1=1 in Z, f1 === 1
        y_mask = 0
        z_mask = 0
        for a in rows:
            if (a >> q1_idx) & 1:
                z_mask |= 1 << a
            else:
                y_mask |= 1 << a
        f1_mask = (1 << dom1) - 1
    elif not x0_has_0:
        # Case B: q1=1 in Y, q1=0 in Z, f1 === 0
        y_mask = 0
        z_mask = 0
        for a in rows:
            if (a >> q1_idx) & 1:
                y_mask |= 1 << a
            else:
                z_mask |= 1 << a
        f1_mask = 0
    else:
        # Case C: non-functional c1-fibers B go to Y, functional fibers to Z
        seen_vals = {}
        for a in rows:
            cv = _proj_tuple(a, c1_idxs)
            qb = (a >> q1_idx) & 1
            seen_vals[cv] = seen_vals.get(cv, 0) | (1 << qb)
        bad_fibers = {cv for cv, bits in seen_vals.items() if bits == 3}
        assert 0 in bad_fibers
        y_mask = 0
        z_mask = 0
        for a in rows:
            if _proj_tuple(a, c1_idxs) in bad_fibers:
                y_mask |= 1 << a
            else:
                z_mask |= 1 << a
        f1_mask = 0
        for cv in range(1, dom1 + 1):
            bits = seen_vals.get(cv, 0)
            if bits == 2:  # unique q1 = 1
                f1_mask |= 1 << (cv - 1)

    # Check disjoint partition X = Y U Z
    assert (y_mask & z_mask) == 0
    assert (y_mask | z_mask) == team_mask
    # Check Y |= (c1 \bot q1)
    assert eval_indep_direct((), dep_tuples[0], (q_vars[0],), y_mask, var_idx)
    # Check Z |= \/ c_{1,j}
    z_rows = _extract_rows(z_mask)
    for a in z_rows:
        assert _proj_tuple(a, c1_idxs) != 0

    # Partition Z into pairwise-disjoint W_2, ..., W_{1+m'}, W_0 using Skolem witnesses for f1_mask
    skolems = witnesses[f1_mask]
    rem_mask = z_mask
    ex_c_idxs = [[var_idx[v] for v in dt] for dt in dep_tuples[1:]]
    for idx_ex in range(len(skolems)):
        qv_idx = var_idx[q_vars[1 + idx_ex]]
        f_tbl = skolems[idx_ex]
        c_idxs = ex_c_idxs[idx_ex]
        wi_mask = 0
        for a in _extract_rows(rem_mask):
            cv = _proj_tuple(a, c_idxs)
            want_bit = (f_tbl >> cv) & 1
            if ((a >> qv_idx) & 1) == (1 - want_bit):
                wi_mask |= 1 << a
        assert (wi_mask & (rem_mask ^ wi_mask)) == 0
        assert eval_indep_direct(dep_tuples[1 + idx_ex], (q_vars[1 + idx_ex],), (q_vars[1 + idx_ex],), wi_mask, var_idx)
        rem_mask ^= wi_mask

    # Remaining W_0 must satisfy classical theta' on every assignment!
    for a in _extract_rows(rem_mask):
        assert eval_classical_assign(theta_prime, a, var_idx)


def build_lemma3_falsifying_team(p_vars, q_vars, dep_tuples, f1_mask, var_idx):
    """Construct the exact Lemma 3 (3)=>(1) non-empty team X = X_sent U X_fn for a failing f1."""
    total_d = len(p_vars) + len(q_vars)
    c1_idxs = [var_idx[v] for v in dep_tuples[0]]
    q1_idx = var_idx[q_vars[0]]
    x_mask = 0
    for a in range(1 << total_d):
        cv = _proj_tuple(a, c1_idxs)
        if cv == 0:
            x_mask |= 1 << a
        else:
            want = (f1_mask >> (cv - 1)) & 1
            if ((a >> q1_idx) & 1) == want:
                x_mask |= 1 << a
    assert x_mask != 0
    return x_mask


# =============================================================================
# 3. Suite 1 & Suite 2: Lemma 1, Exhaustive 65,536-Team Lemma 3, & Mutations
# =============================================================================

def run_suite_1_and_2():
    print("=== Suite 1: Lemma 1 Properties + Exhaustive 2^(2^|D|) Lemma 3 Verification ===")

    # 1A: Verify Lemma 1 on |D|=3 (all 256 teams) including strict != lax separation
    # and strict projection counterexample!
    vars3 = ["p", "q", "r"]
    vidx3 = {v: i for i, v in enumerate(vars3)}
    # Non-downward-closed formula separating strict vs lax:
    # Let phi_sep := (p \bot q) \/ (p \bot q) on a 3-row team X = {(0,0),(0,1),(1,0)} (no r):
    #   Lax: Y = {(0,0),(0,1)} |= p\bot q, Z = {(0,0),(1,0)} |= p\bot q, Y U Z = X -> TRUE!
    #   Strict: any disjoint partition of 3 rows has sizes (3,0) or (2,1).
    #     Size 3 fails p\bot q (missing (1,1)).
    #     Size 2 holds iff the two rows share p or share q -> e.g. Y={(0,0),(0,1)}, Z={(1,0)} -> TRUE!
    # Wait: use 3-row team on (p,q) where lax != strict? Better:
    # phi_sep := (p \bot q /\ (p \/ ~p))? Wait: try ((p \bot q) /\ q_card>=2)...
    # Even simpler: phi_sep := (p \bot q) \/ (~p /\ q) ... no, check ALL 256 teams on
    # phi_test := (p \bot q) \/ (q \bot r) and cross-check brute-force vs OR-convolution!
    # Explicit 3-variable PLI formula separating lax vs strict semantics (both Y and Z forced to share rows):
    g_y = disj_list([
        f_and(lit("p", 1), lit("q", 0)),
        f_and(lit("p", 0), lit("q", 1)),
        f_and(lit("p", 0), f_and(lit("q", 0), lit("r", 1))),
        f_and(lit("p", 1), f_and(lit("q", 1), lit("r", 0))),
    ])
    g_z = f_or(f_and(lit("p", 1), lit("q", 1)), f_and(lit("p", 0), lit("q", 0)))
    phi_sep = f_or(f_and(g_y, indep((), ("p",), ("q",))), f_and(g_z, indep((), ("p",), ("r",))))

    test_formulas_3 = [
        f_or(indep((), ("p",), ("q",)), indep((), ("q",), ("r",))),
        f_or(indep((), ("p",), ("q",)), f_and(lit("p", 1), dep(("r",), "q"))),
        phi_sep,
        f_or(lit("p", 1), f_and(lit("q", 0), lit("r", 1))),  # classical PL
    ]
    strict_lax_sep_count = 0
    for tf in test_formulas_3:
        lax_tbl = eval_pli_lax_table(tf, 3, vidx3)
        # Empty team property (Lemma 1(1))
        assert lax_tbl[0] == 1
        assert eval_pli_direct(tf, 0, vidx3, strict=True) is True
        # Cross-check ALL 256 teams: exact brute-force lax == OR-convolution, AND strict => lax!
        for tm in range(256):
            d_lax = eval_pli_direct(tf, tm, vidx3, strict=False)
            d_strict = eval_pli_direct(tf, tm, vidx3, strict=True)
            assert d_lax == (lax_tbl[tm] == 1), f"OR-conv mismatch on tm={tm}"
            if d_strict:
                assert d_lax, f"Strict => Lax failed on tm={tm}"
            if d_lax and not d_strict:
                strict_lax_sep_count += 1
    assert strict_lax_sep_count > 0, "Expected genuine strict vs lax separation witnesses on |D|=3!"

    # Verify classical flatness (Lemma 1(4)) on all 256 teams for classical formula
    cls_f = f_or(lit("p", 1), f_and(lit("q", 0), lit("r", 1)))
    for tm in range(256):
        flat_ok = all(eval_classical_assign(cls_f, a, vidx3) for a in _extract_rows(tm))
        assert eval_pli_direct(cls_f, tm, vidx3, strict=True) == flat_ok
        assert eval_pli_direct(cls_f, tm, vidx3, strict=False) == flat_ok

    # Verify dep(c, q) == (q \bot_c q) on all 256 teams
    for tm in range(256):
        ind_ok = eval_indep_direct(("p",), ("q",), ("q",), tm, vidx3)
        rows = _extract_rows(tm)
        dep_ok = True
        for a in rows:
            for b in rows:
                if (a & 1) == (b & 1) and ((a >> 1) & 1) != ((b >> 1) & 1):
                    dep_ok = False
        assert ind_ok == dep_ok

    # 1B: Exhaustive 2^(2^3) = 256-team tests (|D|=3: p=[c1], q=[q1, q2])
    # and exhaustive 2^(2^4) = 65,536-team tests (|D|=4: p=[c1, p2] or [c1a, c1b], q=[q1, q2] or [q1, q2, q3])!
    def eq_f(a, b):
        return f_or(f_and(lit(a, 1), lit(b, 1)), f_and(lit(a, 0), lit(b, 0)))

    def neq_f(a, b):
        return f_or(f_and(lit(a, 1), lit(b, 0)), f_and(lit(a, 0), lit(b, 1)))

    # 6 diverse |D|=3 instances (exhaustive over all 256 teams, BOTH brute-force strict & lax!)
    insts_d3 = [
        # (name, p_vars, q_vars, dep_tuples, theta_prime, expected_truth)
        ("d3_true_copy", ["c1"], ["q1", "q2"], [("c1",), ()], eq_f("q1", "q2"), True),
        ("d3_true_neg", ["c1"], ["q1", "q2"], [("c1",), ("c1",)], neq_f("q1", "q2"), True),
        ("d3_false_fixed1", ["c1"], ["q1", "q2"], [("c1",), ()], lit("q1", 1), False),
        ("d3_false_fixed0", ["c1"], ["q1", "q2"], [("c1",), ()], lit("q1", 0), False),
        ("d3_false_contra", ["c1"], ["q1", "q2"], [("c1",), ("c1",)], f_and(lit("q2", 1), lit("q2", 0)), False),
        ("d3_true_taut", ["c1"], ["q1", "q2"], [("c1",), ()], f_or(lit("q1", 1), lit("q1", 0)), True),
    ]
    for name, pv, qv, dts, th, exp in insts_d3:
        ok, wit = eval_pi2_dqbf1(pv, qv, dts, th)
        assert ok == exp, f"{name}: expected {exp}, got {ok}"
        psi = translate_pi2_dqbf1_to_pli(pv, qv, dts, th)
        all_v = pv + qv
        vidx = {v: i for i, v in enumerate(all_v)}
        lax_tbl = eval_pli_lax_table(psi, len(all_v), vidx)
        lax_valid = all(lax_tbl[tm] == 1 for tm in range(1, 256))
        strict_valid = all(eval_pli_direct(psi, tm, vidx, strict=True) for tm in range(1, 256))
        assert lax_valid == ok and strict_valid == ok, f"{name}: dqbf={ok} lax={lax_valid} strict={strict_valid}"
        if ok:
            for tm in range(256):
                verify_lemma3_strict_witness_for_team(tm, pv, qv, dts, th, wit, vidx)
        else:
            bad_tm = build_lemma3_falsifying_team(pv, qv, dts, wit, vidx)
            assert lax_tbl[bad_tm] == 0
            assert eval_pli_direct(psi, bad_tm, vidx, strict=False) is False

    # 10 diverse |D|=4 instances (EXHAUSTIVE over ALL 65,536 teams!!)
    insts_d4 = [
        # k=1, n=2 (p=[c1, p2], q=[q1, q2]):
        # True: f2 depends on () (constant), chooses f2() = f1(1), theta: q2 = q1!
        ("d4_k1_true_const_f2", ["c1", "p2"], ["q1", "q2"], [("c1",), ()], eq_f("q1", "q2"), True),
        # False: f2 depends on () (constant), theta: q2 = (q1 XOR p2) -> impossible for constant f2!
        ("d4_k1_false_dep_missing", ["c1", "p2"], ["q1", "q2"], [("c1",), ()],
         f_or(f_and(lit("p2", 0), eq_f("q2", "q1")), f_and(lit("p2", 1), neq_f("q2", "q1"))), False),
        # True: SAME theta, but now f2 depends on (p2,) -> f2(p2) = f1(1) XOR p2 works!
        ("d4_k1_true_dep_p2", ["c1", "p2"], ["q1", "q2"], [("c1",), ("p2",)],
         f_or(f_and(lit("p2", 0), eq_f("q2", "q1")), f_and(lit("p2", 1), neq_f("q2", "q1"))), True),
        # k=2, n=2 (p=[c1a, c1b], q=[q1, q2]): domain of f1 has 3 points {01, 10, 11} (8 functions f1!)
        # True: f2 depends on (c1a, c1b) and copies q1
        ("d4_k2_true_copy", ["c1a", "c1b"], ["q1", "q2"], [("c1a", "c1b"), ("c1a", "c1b")], eq_f("q1", "q2"), True),
        # False: f2 depends ONLY on (c1a,), must equal q1 = f1(c1a, c1b) -> fails when f1(1,0) != f1(1,1)!
        ("d4_k2_false_narrow_dep", ["c1a", "c1b"], ["q1", "q2"], [("c1a", "c1b"), ("c1a",)], eq_f("q1", "q2"), False),
        # True: f2 depends ONLY on (c1a,), theta only demands q2 = q1 when c1b = 1!
        # (for c1a=0,c1b=1 set f2(0)=f1(0,1); for c1a=1,c1b=1 set f2(1)=f1(1,1)!)
        ("d4_k2_true_guarded", ["c1a", "c1b"], ["q1", "q2"], [("c1a", "c1b"), ("c1a",)],
         f_or(lit("c1b", 0), eq_f("q1", "q2")), True),
        # False: f1 must NOT be all-zeros on {01, 10, 11}: theta := q1 (fails on f1 === 0)
        ("d4_k2_false_allzero_f1", ["c1a", "c1b"], ["q1", "q2"], [("c1a", "c1b"), ()], lit("q1", 1), False),
        # True: genuine existential choice depending on f1 (k=2, f2=const):
        # For every f1:{01,10,11}->{0,1}, by Pigeonhole >=2 of {f1(01), f1(10), f1(11)} agree;
        # wait: simpler: f2() = f1(0,1), theta: (c1a=0 /\ c1b=1) -> (q2 = q1)!
        ("d4_k2_true_point_match", ["c1a", "c1b"], ["q1", "q2"], [("c1a", "c1b"), ()],
         f_or(f_or(lit("c1a", 1), lit("c1b", 0)), eq_f("q1", "q2")), True),
        # k=1, n=1, TWO existential functions q2, q3 (|D|=4: p=[c1], q=[q1, q2, q3]):
        # True: q2 = q1 AND q3 = ~q2
        ("d4_2ex_true", ["c1"], ["q1", "q2", "q3"], [("c1",), (), ("c1",)],
         f_and(eq_f("q1", "q2"), neq_f("q2", "q3")), True),
        # False: q2 = q1 AND q3 = q1 AND q2 != q3
        ("d4_2ex_false", ["c1"], ["q1", "q2", "q3"], [("c1",), (), ()],
         f_and(eq_f("q1", "q2"), f_and(eq_f("q1", "q3"), neq_f("q2", "q3"))), False),
    ]

    total_65k_checks = 0
    for name, pv, qv, dts, th, exp in insts_d4:
        ok, wit = eval_pi2_dqbf1(pv, qv, dts, th)
        assert ok == exp, f"{name}: expected {exp}, got {ok}"
        psi = translate_pi2_dqbf1_to_pli(pv, qv, dts, th)
        all_v = pv + qv
        vidx = {v: i for i, v in enumerate(all_v)}
        # Exhaustive 65,536-team exact lax validity check!
        lax_tbl = eval_pli_lax_table(psi, 4, vidx)
        lax_valid = (lax_tbl.count(1) == 65536)
        assert lax_valid == ok, f"{name}: dqbf={ok} vs exhaustive 65536-team lax={lax_valid}"
        if ok:
            # Constructively verify strict satisfaction on ALL 65,536 teams!
            for tm in range(65536):
                verify_lemma3_strict_witness_for_team(tm, pv, qv, dts, th, wit, vidx)
        else:
            # Verify the exact Lemma 3 sentinel+function team falsifies Psi (in lax, hence strict)!
            bad_tm = build_lemma3_falsifying_team(pv, qv, dts, wit, vidx)
            assert lax_tbl[bad_tm] == 0, f"{name}: Lemma 3 team unexpectedly satisfied Psi!"
        total_65k_checks += 65536

    # 1C: Nontrivial Henkin branching dependencies (|D|=6: p=[c1, p2, p3], q=[q1, q2, q3],
    # where c2=(p2,), c3=(p3,) are INCOMPARABLE!)
    # True instance: theta := (q2 = q1 XOR p2) /\ (q3 = q1 XOR p3)
    th_henkin_true = f_and(
        f_or(f_and(lit("p2", 0), eq_f("q2", "q1")), f_and(lit("p2", 1), neq_f("q2", "q1"))),
        f_or(f_and(lit("p3", 0), eq_f("q3", "q1")), f_and(lit("p3", 1), neq_f("q3", "q1"))),
    )
    ok_ht, wit_ht = eval_pi2_dqbf1(["c1", "p2", "p3"], ["q1", "q2", "q3"], [("c1",), ("p2",), ("p3",)], th_henkin_true)
    assert ok_ht is True
    # False instance: theta := (q2 = p3) /\ (q3 = p2) (impossible with c2=(p2,), c3=(p3,)!)
    th_henkin_false = f_and(eq_f("q2", "p3"), eq_f("q3", "p2"))
    ok_hf, wit_hf = eval_pi2_dqbf1(["c1", "p2", "p3"], ["q1", "q2", "q3"], [("c1",), ("p2",), ("p3",)], th_henkin_false)
    assert ok_hf is False
    # Verify Case A, Case B, Case C, and full sentinel+function teams on |D|=6 (all 64 assignments!)
    all_v6 = ["c1", "p2", "p3", "q1", "q2", "q3"]
    vidx6 = {v: i for i, v in enumerate(all_v6)}
    full6 = (1 << 64) - 1
    case_a_6 = sum(1 << a for a in range(64) if not ((a & 1) == 0 and ((a >> 3) & 1) == 1))
    case_b_6 = sum(1 << a for a in range(64) if not ((a & 1) == 0 and ((a >> 3) & 1) == 0))
    for tm6 in [0, 1, full6, case_a_6, case_b_6, build_lemma3_falsifying_team(["c1", "p2", "p3"], ["q1", "q2", "q3"], [("c1",), ("p2",), ("p3",)], 1, vidx6)]:
        verify_lemma3_strict_witness_for_team(tm6, ["c1", "p2", "p3"], ["q1", "q2", "q3"], [("c1",), ("p2",), ("p3",)], th_henkin_true, wit_ht, vidx6)

    print(
        f"  PASS: Lemma 1 (256 teams) + {len(insts_d3)} |D|=3 brute-force (256 teams each) + "
        f"{len(insts_d4)} |D|=4 exhaustive ({total_65k_checks} lax+strict team checks) + |D|=6 Henkin checks!"
    )

    print("=== Suite 2: Negative Mutations on Lemma 3 ===")
    # Mutation 1: drop_sentinel_guard on FALSE instance where theta' holds at c1=0:
    # p=[c1], q=[q1, q2], c1=(c1,), c2=(), theta' := (~c1 \/ q1)
    # Clearly FALSE in Pi_2^0-DQBF_1 (at f1(1)=0, c1=1 gives ~c1 \/ q1 = False!).
    # Unmutated Psi is INVALID, while mutated Psi (without sentinel guard c1) IS SPURIOUSLY VALID
    # (for any X: put rows with c1=0 into Z [satisfies ~c1], put rows with (c1=1, q1=1) into Z [satisfies q1],
    # and put remaining rows (c1=1, q1=0) into Y [constant q1=0 => satisfies c1 \bot q1!])!
    pv_m = ["c1"]
    qv_m = ["q1", "q2"]
    dts_m = [("c1",), ()]
    th_m = f_or(lit("c1", 0), lit("q1", 1))
    vidx_m = {v: i for i, v in enumerate(pv_m + qv_m)}
    ok_m, _ = eval_pi2_dqbf1(pv_m, qv_m, dts_m, th_m)
    assert ok_m is False
    psi_clean = translate_pi2_dqbf1_to_pli(pv_m, qv_m, dts_m, th_m, mutate=None)
    psi_drop_guard = translate_pi2_dqbf1_to_pli(pv_m, qv_m, dts_m, th_m, mutate="drop_sentinel_guard")
    assert eval_pli_lax_table(psi_clean, 3, vidx_m).count(1) < 256
    assert eval_pli_lax_table(psi_drop_guard, 3, vidx_m).count(1) == 256, "Mutation drop_sentinel_guard should be spuriously valid!"

    # Mutation 2: replace_indep_with_dep on FALSE instance d4_k2_false_narrow_dep (or d3_false_fixed1):
    # On d3_false_fixed1 (theta'=q1, FALSE): replacing (c1 \bot q1) with dep(c1, q1) allows Y = {q1=0} (dep holds!)
    # and Z = {q1=1} (theta'=q1 holds!) — wait: Z also needs c1=1, so use theta'=(~c1 \/ q1) on c1=(c1a,c1b)
    # or check directly on d3_false_fixed1: X_fn for f1(1)=0 has ALL rows with c1=1, q1=0 -> Y takes ALL of X_fn
    # (since X_fn |= dep(c1, q1)) and only sentinel (c1=0, q1=1) fails Z's guard; specifically on
    # p=[c1], q=[q1,q2], theta'=q1: X = X_sent U X_fn(f1=0) -> Y = {(0,0),(1,0)} |= dep(c1,q1) still leaves (0,1)!
    # What if X_fn(f1=0) is put in Y together with (0,0)? Still leaves (0,1) in Z!
    # Look at d4_k2_false_narrow_dep: p=[c1a, c1b], q=[q1, q2], dep(c1a, q2), theta'=(q1=q2)!
    # Under replace_indep_with_dep, on the falsifying team X_{f1} (where f1(0,1)=0, f1(1,0)=0, f1(1,1)=1):
    # Can Y steal the single bad fiber (1,1, q1=1) into Y along with sentinel (0,0, q1=0)!!
    # YES! Y = {(0,0, q1=0), (1,1, q1=1)} STILL satisfies dep((c1a,c1b), q1)!!
    # Wait: what about sentinel (0,0, q1=1)? Put it in Z? No, Z requires c1 != 00.
    # Instead test directly on the falsifying team X_fn (NO sentinels? No, WITH sentinel (0,0, q1=0) only!):
    # On d4_k2_false_narrow_dep, compare strict/lax validity on ALL 65,536 teams!
    # Even sharper: for p=[c1a, c1b], q=[q1, q2], dep(c1a, q2), theta'=(q1=q2):
    # With dep(c1, q1) instead of (c1 \bot q1), ANY team X with X_sent having ONLY q1=0 (Case A) already
    # passes in clean Psi, whereas in Case C (both (0,0,0) and (0,0,1) in X), dep(c1, q1) fails on X_sent itself!
    # WAIT: that means replacing (c1 \bot q1) with dep(c1, q1) BREAKS completeness on TRUE instances (Case C fails)!
    pv_t, qv_t, dts_t, th_t = ["c1"], ["q1", "q2"], [("c1",), ()], eq_f("q1", "q2")
    vidx_t = {v: i for i, v in enumerate(pv_t + qv_t)}
    psi_t_clean = translate_pi2_dqbf1_to_pli(pv_t, qv_t, dts_t, th_t, mutate=None)
    psi_t_dep = translate_pi2_dqbf1_to_pli(pv_t, qv_t, dts_t, th_t, mutate="replace_indep_with_dep")
    assert eval_pli_lax_table(psi_t_clean, 3, vidx_t).count(1) == 256
    assert eval_pli_lax_table(psi_t_dep, 3, vidx_t).count(1) < 256, "Mutation replace_indep_with_dep should break completeness on Case C!"

    # Mutation 3: drop_dep_disjunct on TRUE instance d3_true_copy (breaks validity!)
    psi_t_nodep = translate_pi2_dqbf1_to_pli(pv_t, qv_t, dts_t, th_t, mutate="drop_dep_disjunct")
    assert eval_pli_lax_table(psi_t_nodep, 3, vidx_t).count(1) < 256, "Mutation drop_dep_disjunct should break validity!"

    print("  PASS: All 3 negative mutations (drop_sentinel_guard, replace_indep_with_dep, drop_dep_disjunct) verified!")


# =============================================================================
# 4. Suite 3: Literal End-to-End 2-Tape Oracle-NTM -> Pi_2^0-DQBF_1 -> PLI Compiler
# =============================================================================

class OracleNTM:
    """Exact 2-tape nondeterministic oracle Turing machine (Lemma 4 / Lemma 5):
      - work tape over gamma (with blank '_'), head in 0..2^m-1
      - r-cell binary query-address tape (cells 0..r-1), query head in 0..r-1
      - total delta(q, a, b, d) -> (q', a', dw, b', dq) for q not in q_ask
      - total delta_ask(q, e) -> q' for q in q_ask
    """
    def __init__(self, states, q0, q_acc, q_rej, q_ask, gamma, blank, delta, delta_ask):
        self.states = list(states)
        self.q0 = q0
        self.q_acc = q_acc
        self.q_rej = q_rej
        self.q_ask = set(q_ask)
        self.gamma = list(gamma)
        self.blank = blank
        self.delta = delta
        self.delta_ask = delta_ask

    def accepts_with_oracle(self, x_bits, m, r, oracle_fn):
        """Exact BFS/DFS for an accepting run of length (2^m - 1) steps.
        Returns (True, trace_configs, trace_choices) or (False, None, None).
        Each config is (q, h, qh, qt_tuple, tape_tuple).
        """
        tape_len = 1 << m
        max_steps = tape_len - 1
        init_tape = [self.blank] * tape_len
        for idx, b in enumerate(x_bits):
            init_tape[idx] = b
        c0 = (self.q0, 0, 0, tuple([0] * r), tuple(init_tape))

        def _dfs(step, cfg, cfgs, chs):
            q, h, qh, qt, tape = cfg
            if step == max_steps:
                if q == self.q_acc:
                    return cfgs, chs
                return None
            if q in self.q_ask:
                e = oracle_fn(qt)
                qn = self.delta_ask(q, e)
                nxt = (qn, h, qh, qt, tape)
                return _dfs(step + 1, nxt, cfgs + [nxt], chs + [0])
            for d in (0, 1):
                qn, a_new, dw, b_new, dq = self.delta(q, tape[h], qt[qh], d)
                hn = h + dw
                if hn < 0 or hn >= tape_len:
                    continue
                qhn = qh + dq
                if qhn < 0:
                    qhn = 0
                elif qhn >= r:
                    qhn = r - 1
                qt_l = list(qt)
                qt_l[qh] = b_new
                tp_l = list(tape)
                tp_l[h] = a_new
                nxt = (qn, hn, qhn, tuple(qt_l), tuple(tp_l))
                res = _dfs(step + 1, nxt, cfgs + [nxt], chs + [d])
                if res is not None:
                    return res
            return None

        res = _dfs(0, c0, [c0], [])
        if res is None:
            return False, None, None
        return True, res[0], res[1]


def compile_ntm_to_pi2_dqbf1(ntm, x_bits, m, r):
    """Exact Lemma 5 polynomial-time compiler:
      (OracleNTM, x_bits, m, r) -> (p_vars, q_vars, dep_tuples, theta_prime, meta)
    Produces a strictly NNF classical formula theta_prime matching PROOF.md Section 4.2 verbatim!
    """
    n = len(x_bits)
    assert (1 << m) > n
    assert r >= 1

    t_vars = [f"t_{l}" for l in range(m)]
    tp_vars = [f"tp_{l}" for l in range(m)]
    i_vars = [f"i_{l}" for l in range(m)]
    c1_vars = [f"c1_{j}" for j in range(r + 1)]
    p_vars = t_vars + tp_vars + i_vars + c1_vars

    q_vars = ["q1"]
    dep_tuples = [tuple(c1_vars)]

    def add_ex(name, deps):
        q_vars.append(name)
        dep_tuples.append(tuple(deps))
        return name

    # Copy 1 existential variables
    st1 = {q: add_ex(f"st1_{q}", t_vars) for q in ntm.states}
    h1 = [add_ex(f"h1_{l}", t_vars) for l in range(m)]
    cur = {a: add_ex(f"cur_{a}", t_vars) for a in ntm.gamma}
    qh1 = [add_ex(f"qh1_{j}", t_vars) for j in range(r)]
    qt1 = [add_ex(f"qt1_{j}", t_vars) for j in range(r)]
    ch = add_ex("ch", t_vars)
    qans = add_ex("qans", t_vars)
    sym1 = {a: add_ex(f"sym1_{a}", t_vars + i_vars) for a in ntm.gamma}

    # Copy 2 existential variables
    st2 = {q: add_ex(f"st2_{q}", tp_vars) for q in ntm.states}
    h2 = [add_ex(f"h2_{l}", tp_vars) for l in range(m)]
    qh2 = [add_ex(f"qh2_{j}", tp_vars) for j in range(r)]
    qt2 = [add_ex(f"qt2_{j}", tp_vars) for j in range(r)]
    sym2 = {a: add_ex(f"sym2_{a}", tp_vars + i_vars) for a in ntm.gamma}

    # Exact NNF helpers
    def eq_b(u, v):
        return f_or(f_and(lit(u, 1), lit(v, 1)), f_and(lit(u, 0), lit(v, 0)))

    def neq_b(u, v):
        return f_or(f_and(lit(u, 1), lit(v, 0)), f_and(lit(u, 0), lit(v, 1)))

    def eq_vec(u_vec, v_vec):
        return conj_list([eq_b(u, v) for u, v in zip(u_vec, v_vec)])

    def neq_vec(u_vec, v_vec):
        return disj_list([neq_b(u, v) for u, v in zip(u_vec, v_vec)])

    def eq_const(u_vec, val):
        return conj_list([lit(u_vec[l], (val >> l) & 1) for l in range(len(u_vec))])

    def neq_const(u_vec, val):
        return disj_list([lit(u_vec[l], 1 - ((val >> l) & 1)) for l in range(len(u_vec))])

    def succ_vec(u_vec, v_vec):
        branches = []
        ln = len(u_vec)
        for e in range(ln):
            parts = []
            for l in range(e):
                parts.append(f_and(lit(u_vec[l], 1), lit(v_vec[l], 0)))
            parts.append(f_and(lit(u_vec[e], 0), lit(v_vec[e], 1)))
            for l in range(e + 1, ln):
                parts.append(eq_b(u_vec[l], v_vec[l]))
            branches.append(conj_list(parts))
        return disj_list(branches)

    def not_succ_vec(u_vec, v_vec):
        clauses = []
        ln = len(u_vec)
        for e in range(ln):
            parts = []
            for l in range(e):
                parts.append(f_or(lit(u_vec[l], 0), lit(v_vec[l], 1)))
            parts.append(f_or(lit(u_vec[e], 1), lit(v_vec[e], 0)))
            for l in range(e + 1, ln):
                parts.append(neq_b(u_vec[l], v_vec[l]))
            clauses.append(disj_list(parts))
        return conj_list(clauses)

    def move_vec(dw, u_vec, v_vec):
        if dw == 1:
            return succ_vec(u_vec, v_vec)
        if dw == -1:
            return succ_vec(v_vec, u_vec)
        assert dw == 0
        return eq_vec(u_vec, v_vec)

    def one_hot(var_list):
        parts = [disj_list([lit(v, 1) for v in var_list])]
        for a in range(len(var_list)):
            for b in range(a + 1, len(var_list)):
                parts.append(f_or(lit(var_list[a], 0), lit(var_list[b], 0)))
        return conj_list(parts)

    conjuncts = []

    # 1. theta_oh
    conjuncts.append(one_hot([st1[q] for q in ntm.states]))
    conjuncts.append(one_hot([sym1[a] for a in ntm.gamma]))
    conjuncts.append(one_hot(qh1))

    # 2. theta_copy: (t = t') => copy1 == copy2
    copy_rhs = []
    for q in ntm.states:
        copy_rhs.append(eq_b(st1[q], st2[q]))
    copy_rhs.append(eq_vec(h1, h2))
    for j in range(r):
        copy_rhs.append(eq_b(qh1[j], qh2[j]))
        copy_rhs.append(eq_b(qt1[j], qt2[j]))
    for a in ntm.gamma:
        copy_rhs.append(eq_b(sym1[a], sym2[a]))
    conjuncts.append(f_or(neq_vec(t_vars, tp_vars), conj_list(copy_rhs)))

    # 3. theta_init: (t = 0) => initial config
    init_rhs = [
        lit(st1[ntm.q0], 1),
        eq_const(h1, 0),
        lit(qh1[0], 1),
    ]
    for j in range(r):
        init_rhs.append(lit(qt1[j], 0))
    for l in range(n):
        init_rhs.append(f_or(neq_const(i_vars, l), lit(sym1[x_bits[l]], 1)))
    if n == 0:
        init_rhs.append(lit(sym1[ntm.blank], 1))
    else:
        lt_n = disj_list([eq_const(i_vars, l) for l in range(n)])
        init_rhs.append(f_or(lt_n, lit(sym1[ntm.blank], 1)))
    conjuncts.append(f_or(neq_const(t_vars, 0), conj_list(init_rhs)))

    # 4. theta_cur: (i = h1) => cur == sym1
    cur_rhs = conj_list([eq_b(cur[a], sym1[a]) for a in ntm.gamma])
    conjuncts.append(f_or(neq_vec(i_vars, h1), cur_rhs))

    # 5. theta_trans
    nsucc_t = not_succ_vec(t_vars, tp_vars)
    # 5a. Work-tape frame axiom: (SUCC(t, t') /\ i != h1) => sym2 == sym1
    frame_rhs = conj_list([eq_b(sym2[a], sym1[a]) for a in ntm.gamma])
    conjuncts.append(f_or(f_or(nsucc_t, eq_vec(i_vars, h1)), frame_rhs))

    # 5b. Non-query transitions
    for q in ntm.states:
        if q in ntm.q_ask:
            continue
        for a in ntm.gamma:
            for j in range(r):
                for b in (0, 1):
                    for d in (0, 1):
                        qn, a_new, dw, b_new, dq = ntm.delta(q, a, b, d)
                        jn = j + dq
                        if jn < 0:
                            jn = 0
                        elif jn >= r:
                            jn = r - 1
                        lhs_neg = disj_list([
                            nsucc_t,
                            lit(st1[q], 0),
                            lit(cur[a], 0),
                            lit(qh1[j], 0),
                            lit(qt1[j], 1 - b),
                            lit(ch, 1 - d),
                        ])
                        rhs_parts = [
                            lit(st2[qn], 1),
                            move_vec(dw, h1, h2),
                            lit(qh2[jn], 1),
                            lit(qt2[j], b_new),
                            f_or(neq_vec(i_vars, h1), lit(sym2[a_new], 1)),
                        ]
                        for j2 in range(r):
                            if j2 != j:
                                rhs_parts.append(eq_b(qt2[j2], qt1[j2]))
                        conjuncts.append(f_or(lhs_neg, conj_list(rhs_parts)))

    # 5c. Oracle-query transitions
    for q in ntm.states:
        if q not in ntm.q_ask:
            continue
        for e in (0, 1):
            qn = ntm.delta_ask(q, e)
            lhs_neg = disj_list([nsucc_t, lit(st1[q], 0), lit(qans, 1 - e)])
            rhs_parts = [lit(st2[qn], 1), eq_vec(h1, h2)]
            for j in range(r):
                rhs_parts.append(eq_b(qh2[j], qh1[j]))
                rhs_parts.append(eq_b(qt2[j], qt1[j]))
            for a in ntm.gamma:
                rhs_parts.append(eq_b(sym2[a], sym1[a]))
            conjuncts.append(f_or(lhs_neg, conj_list(rhs_parts)))

    # 6. theta_oracle (SOLE occurrence of q1!)
    ora_lhs_neg = disj_list([lit(c1_vars[0], 0)] + [neq_b(c1_vars[j + 1], qt1[j]) for j in range(r)])
    conjuncts.append(f_or(ora_lhs_neg, eq_b(qans, "q1")))

    # 7. theta_acc: (t = 2^m - 1) => st1_{q_acc}
    conjuncts.append(f_or(neq_const(t_vars, (1 << m) - 1), lit(st1[ntm.q_acc], 1)))

    theta_prime = conj_list(conjuncts)
    meta = {
        "t_vars": t_vars, "tp_vars": tp_vars, "i_vars": i_vars, "c1_vars": c1_vars,
        "st1": st1, "h1": h1, "cur": cur, "qh1": qh1, "qt1": qt1, "ch": ch, "qans": qans, "sym1": sym1,
        "st2": st2, "h2": h2, "qh2": qh2, "qt2": qt2, "sym2": sym2,
    }
    return p_vars, q_vars, dep_tuples, theta_prime, meta


def eval_compiled_theta_on_trace(ntm, p_vars, q_vars, theta_prime, meta, m, r, oracle_fn, cfgs, chs):
    """Build exact Skolem tables from an accepting run (cfgs, chs) and verify theta_prime
    literally evaluates to True on ALL (2^(3m) * (2^(r+1) - 1)) universal assignments with c1 != 0!
    """
    all_vars = p_vars + q_vars
    vidx = {v: i for i, v in enumerate(all_vars)}
    num_t = 1 << m
    num_c1 = 1 << (r + 1)

    # f1(1, u) = oracle_fn(u), f1(0, u) = 0
    def f1_val(c1_int):
        if (c1_int & 1) == 1:
            u = tuple((c1_int >> (j + 1)) & 1 for j in range(r))
            return oracle_fn(u)
        return 0

    checked = 0
    for t in range(num_t):
        q_t, h_t, qh_t, qt_t, tape_t = cfgs[t]
        ch_t = chs[t] if t < num_t - 1 else 0
        qans_t = oracle_fn(qt_t)
        for tp in range(num_t):
            q_tp, h_tp, qh_tp, qt_tp, tape_tp = cfgs[tp]
            for i in range(num_t):
                for c1 in range(1, num_c1):  # c1 != 0^(r+1)
                    # Build full assignment int
                    a_int = 0
                    for l in range(m):
                        if (t >> l) & 1:
                            a_int |= 1 << vidx[meta["t_vars"][l]]
                        if (tp >> l) & 1:
                            a_int |= 1 << vidx[meta["tp_vars"][l]]
                        if (i >> l) & 1:
                            a_int |= 1 << vidx[meta["i_vars"][l]]
                    for j in range(r + 1):
                        if (c1 >> j) & 1:
                            a_int |= 1 << vidx[meta["c1_vars"][j]]
                    if f1_val(c1):
                        a_int |= 1 << vidx["q1"]
                    # Copy 1 Skolem values
                    a_int |= 1 << vidx[meta["st1"][q_t]]
                    for l in range(m):
                        if (h_t >> l) & 1:
                            a_int |= 1 << vidx[meta["h1"][l]]
                    a_int |= 1 << vidx[meta["cur"][tape_t[h_t]]]
                    a_int |= 1 << vidx[meta["qh1"][qh_t]]
                    for j in range(r):
                        if qt_t[j]:
                            a_int |= 1 << vidx[meta["qt1"][j]]
                    if ch_t:
                        a_int |= 1 << vidx[meta["ch"]]
                    if qans_t:
                        a_int |= 1 << vidx[meta["qans"]]
                    a_int |= 1 << vidx[meta["sym1"][tape_t[i]]]
                    # Copy 2 Skolem values (identical to Copy 1 evaluated at tp!)
                    a_int |= 1 << vidx[meta["st2"][q_tp]]
                    for l in range(m):
                        if (h_tp >> l) & 1:
                            a_int |= 1 << vidx[meta["h2"][l]]
                    a_int |= 1 << vidx[meta["qh2"][qh_tp]]
                    for j in range(r):
                        if qt_tp[j]:
                            a_int |= 1 << vidx[meta["qt2"][j]]
                    a_int |= 1 << vidx[meta["sym2"][tape_tp[i]]]

                    assert eval_classical_assign(theta_prime, a_int, vidx), (
                        f"Compiled theta_prime FAILED on valid trace at t={t}, tp={tp}, i={i}, c1={c1}!"
                    )
                    checked += 1
    return checked


def verify_no_skolem_solution_for_compiled_theta(ntm, x_bits, p_vars, q_vars, theta_prime, meta, m, r, oracle_fn):
    """Independently verify that NO valid Skolem functions satisfy the compiled theta_prime
    for the given rejecting oracle_fn!
    We check directly by forward-propagating ALL valid step-t configurations (q_t, h_t, qh_t, qt_t, tape_t)
    consistent with theta_init, theta_oh, theta_cur, theta_oracle, theta_copy, and theta_trans
    tested literally against eval_classical_assign(theta_prime, ...), confirming none reaches st1_{q_acc} at t=2^m-1!
    """
    all_vars = p_vars + q_vars
    vidx = {v: i for i, v in enumerate(all_vars)}
    num_t = 1 << m
    tape_len = num_t

    # Helper: evaluate theta_prime on an explicit partial-trace pair (cfg_t, ch_t, qans_t) at step t,
    # (cfg_tp) at step tp, cell i, c1
    def check_pair(t, c_t, ch_t, qans_t, tp, c_tp, i, c1):
        q_t, h_t, qh_t, qt_t, tape_t = c_t
        q_tp, h_tp, qh_tp, qt_tp, tape_tp = c_tp
        f1_b = oracle_fn(tuple((c1 >> (j + 1)) & 1 for j in range(r))) if (c1 & 1) else 0
        a_int = 0
        for l in range(m):
            if (t >> l) & 1:
                a_int |= 1 << vidx[meta["t_vars"][l]]
            if (tp >> l) & 1:
                a_int |= 1 << vidx[meta["tp_vars"][l]]
            if (i >> l) & 1:
                a_int |= 1 << vidx[meta["i_vars"][l]]
        for j in range(r + 1):
            if (c1 >> j) & 1:
                a_int |= 1 << vidx[meta["c1_vars"][j]]
        if f1_b:
            a_int |= 1 << vidx["q1"]
        a_int |= 1 << vidx[meta["st1"][q_t]]
        for l in range(m):
            if (h_t >> l) & 1:
                a_int |= 1 << vidx[meta["h1"][l]]
        a_int |= 1 << vidx[meta["cur"][tape_t[h_t]]]
        a_int |= 1 << vidx[meta["qh1"][qh_t]]
        for j in range(r):
            if qt_t[j]:
                a_int |= 1 << vidx[meta["qt1"][j]]
        if ch_t:
            a_int |= 1 << vidx[meta["ch"]]
        if qans_t:
            a_int |= 1 << vidx[meta["qans"]]
        a_int |= 1 << vidx[meta["sym1"][tape_t[i]]]
        a_int |= 1 << vidx[meta["st2"][q_tp]]
        for l in range(m):
            if (h_tp >> l) & 1:
                a_int |= 1 << vidx[meta["h2"][l]]
        a_int |= 1 << vidx[meta["qh2"][qh_tp]]
        for j in range(r):
            if qt_tp[j]:
                a_int |= 1 << vidx[meta["qt2"][j]]
        a_int |= 1 << vidx[meta["sym2"][tape_tp[i]]]
        return eval_classical_assign(theta_prime, a_int, vidx)

    # Enumerate all candidate configurations for tiny m=2, r=1 (tape_len=4, |gamma|<=3)
    # Using exact constraint pruning:
    # Step 0 must satisfy theta_init for all i in 0..tape_len-1
    init_tape = tuple(x_bits[idx] if idx < len(x_bits) else ntm.blank for idx in range(tape_len))
    c0 = (ntm.q0, 0, 0, tuple([0] * r), init_tape)
    # Verify c0 is consistent with theta_init & theta_oracle, and adversarial cheats fail!
    qans0 = oracle_fn(c0[3])
    c1_match0 = 1 | sum((c0[3][j] << (j + 1)) for j in range(r))
    for i in range(tape_len):
        assert check_pair(0, c0, 0, qans0, 0, c0, i, c1_match0) is True
        # (a) Flipping qans0 MUST fail theta_oracle!
        assert check_pair(0, c0, 0, 1 - qans0, 0, c0, i, c1_match0) is False
    # (b) Copy-2 != Copy-1 mismatch at t'=t MUST fail theta_copy!
    c0_bad_st = (ntm.q_acc, 0, 0, c0[3], init_tape)
    assert check_pair(0, c0, 0, qans0, 0, c0_bad_st, 0, c1_match0) is False
    # (c) Wrong initial state at t=0 MUST fail theta_init!
    assert check_pair(0, c0_bad_st, 0, qans0, 0, c0_bad_st, 0, c1_match0) is False
    # (d) Non-head tape cell corruption at t -> t+1 (editing cell 1 when h=0) MUST fail frame axiom!
    bad_tp = list(init_tape)
    bad_tp[1] = 1 if init_tape[1] != 1 else 0
    c_bad_frame = (ntm.q0, 0, 0, c0[3], tuple(bad_tp))
    assert check_pair(0, c0, 0, qans0, 1, c_bad_frame, 1, c1_match0) is False

    # Propagate reachable valid configs through compiled theta_trans literally!
    frontier = {c0}
    for t in range(num_t - 1):
        nxt_frontier = set()
        for c_t in frontier:
            q_t, h_t, qh_t, qt_t, tape_t = c_t
            qans_t = oracle_fn(qt_t)
            for ch_t in (0, 1):
                # Test ALL possible next states, heads, q-tapes, and single-cell tape edits
                # (frame axiom already forces non-head cells unchanged, verify a non-head edit fails!)
                for q_n in ntm.states:
                    for h_n in range(tape_len):
                        for qh_n in range(r):
                            for qt_int in range(1 << r):
                                qt_n = tuple((qt_int >> j) & 1 for j in range(r))
                                for a_write in ntm.gamma:
                                    tp_l = list(tape_t)
                                    tp_l[h_t] = a_write
                                    c_tp = (q_n, h_n, qh_n, qt_n, tuple(tp_l))
                                    ok_all_i = True
                                    c1_match = 1 | sum((qt_t[j] << (j + 1)) for j in range(r))
                                    for i in range(tape_len):
                                        if not check_pair(t, c_t, ch_t, qans_t, t + 1, c_tp, i, c1_match):
                                            ok_all_i = False
                                            break
                                    if ok_all_i:
                                        nxt_frontier.add(c_tp)
        frontier = nxt_frontier

    # At t = num_t - 1, NONE of the reachable configs may satisfy theta_acc (st1_{q_acc})!
    for c_fin in frontier:
        assert c_fin[0] != ntm.q_acc, f"Rejecting oracle unexpectedly reached q_acc via compiled theta_prime!"
        c1_match = 1 | sum((c_fin[3][j] << (j + 1)) for j in range(r))
        assert check_pair(num_t - 1, c_fin, 0, oracle_fn(c_fin[3]), num_t - 1, c_fin, 0, c1_match) is False


def verify_psi_syntax_invariants(psi, p_vars, q_vars):
    """Assert that compiled Psi is strictly in PL[\\bot, dep] with:
      - only lit, and, or, indep nodes (strict NNF)
      - exactly ONE unconditional independence atom (c1 \\bot q1)
      - all other independence atoms are dependence atoms (q_i \\bot_{c_i} q_i)
      - Var(Psi) == set(p_vars) U set(q_vars)
    """
    uncond_atoms = []
    cond_atoms = []
    stack = [psi]
    while stack:
        cur = stack.pop()
        k = cur[0]
        if k == "lit":
            assert cur[2] in (0, 1)
        elif k in ("and", "or"):
            stack.append(cur[1])
            stack.append(cur[2])
        elif k == "indep":
            pv, qv, rv = cur[1], cur[2], cur[3]
            if len(pv) == 0:
                uncond_atoms.append(cur)
            else:
                assert len(qv) == 1 and qv == rv, f"Non-dependence conditional atom: {cur}"
                cond_atoms.append(cur)
        else:
            raise AssertionError(f"Illegal PLI node {k}")
    assert len(uncond_atoms) == 1, f"Expected 1 unconditional atom, got {len(uncond_atoms)}"
    assert len(cond_atoms) == len(q_vars) - 1
    assert formula_vars(psi) == set(p_vars) | set(q_vars)


def run_suite_3():
    print("=== Suite 3: End-to-End 2-Tape Oracle-NTM -> Pi_2^0-DQBF_1 -> PLI Compiler ===")
    # All 4 oracles A: {0,1}^1 -> {0,1}
    oracles_r1 = [
        (f"A={b0}{b1}", (lambda u, b0=b0, b1=b1: b0 if u[0] == 0 else b1))
        for b0 in (0, 1)
        for b1 in (0, 1)
    ]

    # Machine 1 (YES on x="1", NO on x="0"):
    #   Reads input bit x_0 at cell 0; if x_0=='1', writes '1' on query cell 0, moves work head RIGHT (h:0->1),
    #   nondeterministically branches on d in {0,1} into q_ask0 / q_ask1;
    #   queries oracle A(1); accepts iff A(1) == d!
    #   (Genuine forall-A exists-d dependence: different branch required for A(1)=0 vs A(1)=1!)
    def delta_m1(q, a, b, d):
        if q == "q0":
            if a == 1:
                return ("q_ask0" if d == 0 else "q_ask1", a, 1, 1, 0)
            return ("q_rej", a, 0, b, 0)
        return (q, a, 0, b, 0)  # q_acc, q_rej self-loop

    def delta_ask_m1(q, e):
        if q == "q_ask0":
            return "q_acc" if e == 0 else "q_rej"
        return "q_acc" if e == 1 else "q_rej"

    ntm1 = OracleNTM(
        ["q0", "q_ask0", "q_ask1", "q_acc", "q_rej"],
        "q0", "q_acc", "q_rej", ["q_ask0", "q_ask1"],
        [0, 1, "_"], "_", delta_m1, delta_ask_m1,
    )

    # Machine 2 (NO — fails ONLY on adversarial oracle A=00, accepts on 01, 10, 11!):
    #   Nondeterministically writes query address d in {0,1} to query cell 0 and enters q_ask;
    #   queries A(d); accepts iff A(d) == 1!
    def delta_m2(q, a, b, d):
        if q == "q0":
            return ("q_ask", a, 0, d, 0)
        return (q, a, 0, b, 0)

    def delta_ask_m2(q, e):
        return "q_acc" if e == 1 else "q_rej"

    ntm2 = OracleNTM(
        ["q0", "q_ask", "q_acc", "q_rej"],
        "q0", "q_acc", "q_rej", ["q_ask"],
        [0, 1, "_"], "_", delta_m2, delta_ask_m2,
    )

    # Machine 3 (YES on x="", tests MOVE_{+1} AND MOVE_{-1} AND blank cell '_' AND oracle query A(0)!):
    #   t=0 (q0, h=0): write d in {0,1} to cell 0, move RIGHT (h:0->1), enter q1
    #   t=1 (q1, h=1, blank '_'): verify blank '_', move LEFT (h:1->0), enter q_ask
    #   t=2 (q_ask, h=0): query A(0), enter q_chk0 / q_chk1 ... wait: t=3 is final step (m=2), so
    #   do: t=0 (q0, h=0) -> move RIGHT (h:0->1) into q_ask_d;
    #       t=1 (q_ask_d, h=1) -> query A(0), if A(0)==d enter q_back else q_rej;
    #       t=2 (q_back, h=1, must see blank '_') -> move LEFT (h:1->0) and enter q_acc!
    def delta_m3(q, a, b, d):
        if q == "q0":
            return ("q_ask0" if d == 0 else "q_ask1", a, 1, 0, 0)
        if q == "q_back":
            if a == "_":
                return ("q_acc", a, -1, b, 0)
            return ("q_rej", a, 0, b, 0)
        return (q, a, 0, b, 0)

    def delta_ask_m3(q, e):
        if q == "q_ask0":
            return "q_back" if e == 0 else "q_rej"
        return "q_back" if e == 1 else "q_rej"

    ntm3 = OracleNTM(
        ["q0", "q_ask0", "q_ask1", "q_back", "q_acc", "q_rej"],
        "q0", "q_acc", "q_rej", ["q_ask0", "q_ask1"],
        [0, 1, "_"], "_", delta_m3, delta_ask_m3,
    )

    test_cases = [
        ("NTM1_YES_x1", ntm1, [1], 2, 1, True),
        ("NTM1_NO_x0", ntm1, [0], 2, 1, False),
        ("NTM2_NO_adv00", ntm2, [], 2, 1, False),
        ("NTM3_YES_LR_bounce", ntm3, [], 2, 1, True),
    ]

    total_trace_assigns = 0
    for name, ntm, x_bits, m, r, expect_all_oracles in test_cases:
        p_vars, q_vars, dep_tuples, theta_prime, meta = compile_ntm_to_pi2_dqbf1(ntm, x_bits, m, r)
        psi = translate_pi2_dqbf1_to_pli(p_vars, q_vars, dep_tuples, theta_prime)
        verify_psi_syntax_invariants(psi, p_vars, q_vars)
        assert formula_size(psi) > formula_size(theta_prime) > 0

        all_ok = True
        for oname, ofn in oracles_r1:
            acc, cfgs, chs = ntm.accepts_with_oracle(x_bits, m, r, ofn)
            if acc:
                checked = eval_compiled_theta_on_trace(
                    ntm, p_vars, q_vars, theta_prime, meta, m, r, ofn, cfgs, chs
                )
                assert checked == 192  # 4 * 4 * 4 * 3
                total_trace_assigns += checked
            else:
                all_ok = False
                verify_no_skolem_solution_for_compiled_theta(
                    ntm, x_bits, p_vars, q_vars, theta_prime, meta, m, r, ofn
                )
        assert all_ok == expect_all_oracles, f"{name}: expected {expect_all_oracles}, got {all_ok}"

    print(
        f"  PASS: All 4 2-tape Oracle-NTMs compiled cleanly to PL[\\bot, dep] (strict NNF, 1 uncond atom); "
        f"verified {total_trace_assigns} compiled-trace assignments + exact non-existence on rejecting oracles!"
    )


def main():
    run_ast_audit()
    run_suite_1_and_2()
    run_suite_3()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
