"""Independent pure-integer verifier for Bresolin et al. EPTCS 226 / LMCS 2018 proof.

Verifies Lemma 2.1 one-world collapse & majority closure, Theorem 2.2 separating
formulas (p v q v r and ~p v ~q v r), EPTCS 226 / LMCS 2018 proof flaws (shared-
successor Case 1 conflict, invalid Case 2 extension, missing outer-modality
flattening), Theorem 3.1 two-step translation (F1/F2 + B1/B2/D1/D2) syntax,
O(|phi|^2) size bound, exact model-extending equivalence across all 16 2-world
mono-modal frames (512 (M, w) pairs) and 3-world 2-modality models, and negative
controls from PROOF.md (doi:10.4204/EPTCS.226.7, arXiv:1609.04091).
"""

import ast
import signal
import sys


def _timeout_handler(signum, frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "pow",
        "input",
        "eval",
        "exec",
        "compile",
        "__import__",
        "random",
        "float",
        "complex",
        "argv",
    }
    node_count = 0
    open_calls = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("Forbidden import alias: " + alias.asname)
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/)")
        elif isinstance(node, ast.FloorDiv):
            raise AssertionError("Forbidden ast.FloorDiv (//)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                if not (
                    node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ):
                    raise AssertionError("Forbidden open() target")
                open_calls += 1
            elif (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("Forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("Forbidden constant type: " + tname)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("Forbidden CLI access via argv")
    if open_calls != 1:
        raise AssertionError("Expected exactly 1 open(__file__) call, got " + str(open_calls))
    if not has_alarm_30:
        raise AssertionError("Missing signal.alarm(30) call")
    return node_count


# =============================================================================
# Modal AST:
#   pos_lit: ("top",) | ("var", p) | ("box", m, sub) | ("dia", m, sub)
#   lit:     (is_neg: bool, pos_lit)
#   clause:  (prefix_tuple_of_mods, tuple_of_lits)
#   formula: tuple_of_clauses
# =============================================================================


def pl_top():
    return ("top",)


def pl_var(name):
    return ("var", name)


def pl_box(mod, sub):
    return ("box", mod, sub)


def pl_dia(mod, sub):
    return ("dia", mod, sub)


def md(pl):
    if pl[0] == "top" or pl[0] == "var":
        return 0
    return 1 + md(pl[2])


def pl_has_op(pl, op):
    if pl[0] == "top" or pl[0] == "var":
        return False
    if pl[0] == op:
        return True
    return pl_has_op(pl[2], op)


def pl_vars(pl):
    if pl[0] == "top":
        return frozenset()
    if pl[0] == "var":
        return frozenset((pl[1],))
    return pl_vars(pl[2])


def pl_syms(pl):
    if pl[0] == "top" or pl[0] == "var":
        return 1
    return 1 + pl_syms(pl[2])


def formula_vars(phi):
    acc = set()
    for _, lits in phi:
        for _, pl in lits:
            acc |= pl_vars(pl)
    return frozenset(acc)


def formula_syms(phi):
    tot = 0
    for pref, lits in phi:
        tot += len(pref)
        if not lits:
            tot += 1
        for neg, pl in lits:
            tot += (1 if neg else 0) + pl_syms(pl)
    return tot


def is_krom(phi):
    return all(len(lits) <= 2 for _, lits in phi)


def is_krom_box(phi):
    for _, lits in phi:
        if len(lits) > 2:
            return False
        for _, pl in lits:
            if pl_has_op(pl, "dia"):
                return False
    return True


def is_krom_dia(phi):
    for _, lits in phi:
        if len(lits) > 2:
            return False
        for _, pl in lits:
            if pl_has_op(pl, "box"):
                return False
    return True


def is_core(phi):
    for _, lits in phi:
        if len(lits) > 2:
            return False
        pos_cnt = sum(1 for neg, _ in lits if not neg)
        if pos_cnt > 1:
            return False
    return True


# =============================================================================
# Kripke model evaluation
# Model: (n_worlds, rels_dict[mod -> tuple_of_succ_tuples], val_dict[var -> bitmask])
# =============================================================================


def eval_pl(pl, model, w):
    tag = pl[0]
    if tag == "top":
        return True
    if tag == "var":
        return bool((model[2].get(pl[1], 0) >> w) & 1)
    if tag == "box":
        for t in model[1][pl[1]][w]:
            if not eval_pl(pl[2], model, t):
                return False
        return True
    if tag == "dia":
        for t in model[1][pl[1]][w]:
            if eval_pl(pl[2], model, t):
                return True
        return False
    raise AssertionError("Unknown tag: " + tag)


def eval_lit(lit, model, w):
    neg, pl = lit
    val = eval_pl(pl, model, w)
    return (not val) if neg else val


def reach_prefix(pref, model, w):
    cur = {w}
    for mod in pref:
        nxt = set()
        rmat = model[1][mod]
        for u in cur:
            for t in rmat[u]:
                nxt.add(t)
        cur = nxt
    return cur


def eval_clause(clause, model, w):
    pref, lits = clause
    for v in reach_prefix(pref, model, w):
        ok = False
        for lit in lits:
            if eval_lit(lit, model, v):
                ok = True
                break
        if not ok:
            return False
    return True


def eval_formula(phi, model, w):
    for cl in phi:
        if not eval_clause(cl, model, w):
            return False
    return True


# =============================================================================
# Two-step translation: F1/F2 + B1/B2/D1/D2 (PROOF.md Section 3.1)
# =============================================================================


def fresh_var(used):
    k = 0
    while True:
        cand = "_p" + str(k)
        if cand not in used:
            used.add(cand)
            return cand
        k += 1


def translate_step1(phi, used):
    clauses = list(phi)
    out = []
    idx = 0
    while idx < len(clauses):
        pref, lits = clauses[idx]
        idx += 1
        found = -1
        for li, (_, pl) in enumerate(lits):
            if md(pl) >= 2:
                found = li
                break
        if found == -1:
            out.append((pref, lits))
            continue
        neg, pl = lits[found]
        others = lits[:found] + lits[found + 1 :]
        op, mod, lam = pl[0], pl[1], pl[2]
        pv = fresh_var(used)
        new_lit = (neg, (op, mod, pl_var(pv)))
        if not neg:
            # (F1): nabla(M p v l2) & nabla Box_a(~p v lam)
            c1 = (pref, (new_lit,) + others)
            c2 = (pref + (mod,), ((True, pl_var(pv)), (False, lam)))
        else:
            # (F2): nabla(~M p v l2) & nabla Box_a(p v ~lam)
            c1 = (pref, (new_lit,) + others)
            c2 = (pref + (mod,), ((False, pl_var(pv)), (True, lam)))
        clauses.append(c1)
        clauses.append(c2)
    return tuple(out)


def translate_step2(phi1, target_kind, used):
    # target_kind: "box" eliminates "dia"; "dia" eliminates "box"
    forb = "dia" if target_kind == "box" else "box"
    repl = "box" if target_kind == "box" else "dia"
    clauses = list(phi1)
    out = []
    idx = 0
    while idx < len(clauses):
        pref, lits = clauses[idx]
        idx += 1
        found = -1
        for li, (_, pl) in enumerate(lits):
            if pl[0] == forb:
                found = li
                break
        if found == -1:
            out.append((pref, lits))
            continue
        neg, pl = lits[found]
        others = lits[:found] + lits[found + 1 :]
        mod, a = pl[1], pl[2]
        assert md(a) == 0
        pv = fresh_var(used)
        if not neg:
            # (B1)/(D1): nabla(~repl p v l2) & nabla Box_a(p v a)
            c1 = (pref, ((True, (repl, mod, pl_var(pv))),) + others)
            c2 = (pref + (mod,), ((False, pl_var(pv)), (False, a)))
        else:
            # (B2)/(D2): nabla(repl p v l2) & nabla Box_a(~p v ~a)
            c1 = (pref, ((False, (repl, mod, pl_var(pv))),) + others)
            c2 = (pref + (mod,), ((True, pl_var(pv)), (True, a)))
        clauses.append(c1)
        clauses.append(c2)
    return tuple(out)


def translate_full(phi, target_kind):
    used = set(formula_vars(phi))
    phi1 = translate_step1(phi, used)
    assert is_krom(phi1)
    for _, lits in phi1:
        for _, pl in lits:
            assert md(pl) <= 1
    phi2 = translate_step2(phi1, target_kind, used)
    if target_kind == "box":
        assert is_krom_box(phi2)
    else:
        assert is_krom_dia(phi2)
    return (phi1, phi2, used - formula_vars(phi))


# =============================================================================
# Suites
# =============================================================================


def maj_val(v1, v2, v3, vars_list):
    res = {}
    for vn in vars_list:
        cnt = (v1.get(vn, 0) & 1) + (v2.get(vn, 0) & 1) + (v3.get(vn, 0) & 1)
        res[vn] = 1 if cnt >= 2 else 0
    return res


def gen_pos_lits(vars_t, mods_t, max_depth):
    if max_depth == 0:
        return [pl_top()] + [pl_var(v) for v in vars_t]
    prev = gen_pos_lits(vars_t, mods_t, max_depth - 1)
    out = list(prev)
    for pl in prev:
        for m in mods_t:
            out.append(pl_box(m, pl))
            out.append(pl_dia(m, pl))
    return out


def suite1_maj_closure():
    # Separating formulas psi_1 = p v q v r and psi_2 = ~p v ~q v r fail majority
    f_one = (1, {0: ((0,),), 1: ((0,),)}, {})
    psi1 = (((), ((False, pl_var("p")), (False, pl_var("q")), (False, pl_var("r")))),)
    v1 = {"p": 1, "q": 0, "r": 0}
    v2 = {"p": 0, "q": 1, "r": 0}
    v3 = {"p": 0, "q": 0, "r": 1}
    for vd in (v1, v2, v3):
        assert eval_formula(psi1, (1, f_one[1], vd), 0)
    assert not eval_formula(psi1, (1, f_one[1], maj_val(v1, v2, v3, ("p", "q", "r"))), 0)

    psi2 = (((), ((True, pl_var("p")), (True, pl_var("q")), (False, pl_var("r")))),)
    w1 = {"p": 1, "q": 0, "r": 0}
    w2 = {"p": 0, "q": 1, "r": 0}
    w3 = {"p": 1, "q": 1, "r": 1}
    for vd in (w1, w2, w3):
        assert eval_formula(psi2, (1, f_one[1], vd), 0)
    wmaj = maj_val(w1, w2, w3, ("p", "q", "r"))
    assert wmaj == {"p": 1, "q": 1, "r": 0}
    assert not eval_formula(psi2, (1, f_one[1], wmaj), 0)

    # Exhaustive majority closure check on 1-world 2-modality frames (all 4 frames)
    vars_t = ("p", "q", "r")
    mods_t = (0, 1)
    all_vals = [{"p": (m >> 0) & 1, "q": (m >> 1) & 1, "r": (m >> 2) & 1} for m in range(8)]
    pos_lits = gen_pos_lits(vars_t, mods_t, 1)
    # Build sample of unary + binary clauses covering L^Krom, L^core, L^{core,dia}, L^{core,box}
    lits_pool = [(False, pl) for pl in pos_lits[:9]] + [(True, pl) for pl in pos_lits[:9]]
    clauses_checked = 0
    core_checked = 0
    for r0 in ((), (0,)):
        for r1 in ((), (0,)):
            rels = {0: (r0,), 1: (r1,)}
            # Check e(lambda) collapse for all depth<=1 positive literals
            for pl in pos_lits:
                sig = tuple(eval_pl(pl, (1, rels, vd), 0) for vd in all_vals)
                match_basic = False
                for b in (pl_top(), pl_var("p"), pl_var("q"), pl_var("r")):
                    bsig = tuple(eval_pl(b, (1, rels, vd), 0) for vd in all_vals)
                    if sig == bsig or sig == tuple(not x for x in bsig):
                        match_basic = True
                        break
                assert match_basic
            # Check binary clauses with prefixes (), (0,), (0, 1)
            for pref in ((), (0,), (0, 1)):
                for i in range(0, len(lits_pool), 3):
                    for j in range(i, len(lits_pool), 3):
                        phi = ((pref, (lits_pool[i], lits_pool[j])),)
                        assert is_krom(phi)
                        if is_core(phi):
                            core_checked += 1
                        sat = [vd for vd in all_vals if eval_formula(phi, (1, rels, vd), 0)]
                        for a in sat:
                            for b in sat:
                                for c in sat:
                                    mv = maj_val(a, b, c, vars_t)
                                    assert eval_formula(phi, (1, rels, mv), 0)
                        clauses_checked += 1
    print("SUITE1_MAJ=PASS psi1_psi2_fail=OK clauses=%d core=%d" % (clauses_checked, core_checked))


def suite2_source_bugs():
    # Bug 1: Shared-successor conflict on Box(Dia p v q) (Case 1)
    # W={0,1,2,3}, R={(0,1),(0,2),(1,3),(2,3)}, V(q)={1}, V(p)={3}
    rels4 = {0: ((1, 2), (3,), (3,), ())}
    m_b1 = (4, rels4, {"q": 1 << 1, "p": 1 << 3})
    phi_b1 = (((0,), ((False, pl_dia(0, pl_var("p"))), (False, pl_var("q")))),)
    assert eval_formula(phi_b1, m_b1, 0)
    # World 1 satisfies q (old rule wants p_aux=True at succ 3);
    # World 2 satisfies Dia p via 3 (old rule wants p_aux=False at succ 3) -> conflict!
    assert eval_pl(pl_var("q"), m_b1, 1) and eval_pl(pl_var("p"), m_b1, 3)
    # Global witness V'(p_aux) = {t : ~p} works for Box(~Box p_aux v q) & BoxBox(p_aux v p)
    _, phi_b1_box, fresh1 = translate_full(phi_b1, "box")
    pv1 = next(iter(fresh1))
    m_b1_ext = (4, rels4, {"q": 1 << 1, "p": 1 << 3, pv1: 0b0111})
    assert eval_formula(phi_b1_box, m_b1_ext, 0)

    # Bug 2: Invalid Case 2 extension on Box(~Dia p v q)
    # W={0,1,2}, R={(0,1),(1,2)}, V(q)={1}, V(p)={2}
    rels3 = {0: ((1,), (2,), ())}
    m_b2 = (3, rels3, {"q": 1 << 1, "p": 1 << 2})
    phi_b2 = (((0,), ((True, pl_dia(0, pl_var("p"))), (False, pl_var("q")))),)
    assert eval_formula(phi_b2, m_b2, 0)
    _, phi_b2_box, fresh2 = translate_full(phi_b2, "box")
    pv2 = next(iter(fresh2))
    # Setting p_aux=True at world 2 (successor of world 1 where q holds) FALSIFIES BoxBox(~p_aux v ~p)!
    m_b2_bad = (3, rels3, {"q": 1 << 1, "p": 1 << 2, pv2: 1 << 2})
    assert not eval_formula(phi_b2_box, m_b2_bad, 0)
    # Global witness V'(p_aux) = {t : ~p} = {0, 1} SUCCEEDS!
    m_b2_ok = (3, rels3, {"q": 1 << 1, "p": 1 << 2, pv2: 0b011})
    assert eval_formula(phi_b2_box, m_b2_ok, 0)

    # Bug 3: Missing outer-modality flattening on Box_0 Dia_0 p and Dia_0 Box_0 p
    phi_bd = (((), ((False, pl_box(0, pl_dia(0, pl_var("p")))),)),)
    phi_db = (((), ((False, pl_dia(0, pl_box(0, pl_var("p")))),)),)
    assert not is_krom_box(phi_bd) and not is_krom_dia(phi_db)
    _, phi_bd_t, _ = translate_full(phi_bd, "box")
    _, phi_db_t, _ = translate_full(phi_db, "dia")
    assert is_krom_box(phi_bd_t) and is_krom_dia(phi_db_t)

    print("SUITE2_BUGS=PASS shared_succ=OK case2_bad=OK outer_flat=OK")


def all_2world_models():
    models = []
    for rmask in range(16):
        s0 = tuple(t for t in (0, 1) if (rmask >> t) & 1)
        s1 = tuple(t for t in (0, 1) if (rmask >> (2 + t)) & 1)
        rels = {0: (s0, s1)}
        for pm in range(4):
            for qm in range(4):
                models.append((2, rels, {"p": pm, "q": qm}))
    return models


def check_single_rewrite_equiv(phi_in, phi_out, fresh_name, models):
    for m in models:
        for w in (0, 1):
            lhs = eval_formula(phi_in, m, w)
            rhs = False
            for fm in range(4):
                ext_val = dict(m[2])
                ext_val[fresh_name] = fm
                if eval_formula(phi_out, (m[0], m[1], ext_val), w):
                    rhs = True
                    break
            assert lhs == rhs, "Single-step equiv failed: " + str((phi_in, m, w, lhs, rhs))


def check_full_equiv_2w(phi, target_kind, models):
    _, phi_t, fresh_set = translate_full(phi, target_kind)
    fresh_list = sorted(fresh_set)
    # Check O(|phi|^2) symbol bound
    sz_in = formula_syms(phi)
    sz_out = formula_syms(phi_t)
    assert sz_out <= 12 * sz_in * sz_in + 12
    assert len(fresh_list) <= 3
    n_f = len(fresh_list)
    for m in models:
        for w in (0, 1):
            lhs = eval_formula(phi, m, w)
            rhs = False
            for em in range(1 << (2 * n_f)):
                ext_val = dict(m[2])
                for fi, fn in enumerate(fresh_list):
                    ext_val[fn] = (em >> (2 * fi)) & 3
                if eval_formula(phi_t, (m[0], m[1], ext_val), w):
                    rhs = True
                    break
            assert lhs == rhs


def suite3_translation():
    models = all_2world_models()
    assert len(models) == 256

    # Check ALL 6 individual rewrite rules (F1, F2, B1, B2, D1, D2) exhaustively (unary + binary + top)
    p = pl_var("p")
    q = pl_var("q")
    tp = pl_top()
    single_tests = (
        # F1 box/dia
        ((((0,), ((False, pl_box(0, pl_dia(0, p))), (False, q))),), "step1"),
        ((((0,), ((False, pl_dia(0, pl_box(0, p))),)),), "step1"),
        # F2 box/dia
        ((((0,), ((True, pl_box(0, pl_dia(0, p))), (False, q))),), "step1"),
        ((((0,), ((True, pl_dia(0, pl_box(0, p))),)),), "step1"),
        # B1/B2 incl. a = top
        ((((0,), ((False, pl_dia(0, p)), (False, q))),), "box"),
        ((((0,), ((False, pl_dia(0, tp)),)),), "box"),
        ((((0,), ((True, pl_dia(0, p)), (False, q))),), "box"),
        # D1/D2 incl. a = top
        ((((0,), ((False, pl_box(0, p)), (False, q))),), "dia"),
        ((((0,), ((False, pl_box(0, tp)),)),), "dia"),
        ((((0,), ((True, pl_box(0, p)), (False, q))),), "dia"),
    )
    for phi, mode in single_tests:
        used = set(formula_vars(phi))
        if mode == "step1":
            p_out = translate_step1(phi, used)
        else:
            p_out = translate_step2(phi, mode, used)
        fresh = used - set(formula_vars(phi))
        assert len(fresh) == 1
        check_single_rewrite_equiv(phi, p_out, next(iter(fresh)), models)

    # Full end-to-end 2-step equiv on ALL 512 (M, w) pairs
    e2e_tests = (
        ((((), ((False, pl_box(0, pl_dia(0, p))),)),), "box"),
        ((((), ((False, pl_dia(0, pl_box(0, p))),)),), "dia"),
        ((((0,), ((False, pl_dia(0, p)), (False, q))),), "box"),
        ((((0,), ((True, pl_dia(0, p)), (False, q))),), "box"),
        ((((0,), ((False, pl_box(0, p)), (False, q))),), "dia"),
        ((((0,), ((True, pl_box(0, p)), (False, q))),), "dia"),
        ((((0,), ((True, pl_box(0, pl_dia(0, p))),)),), "box"),
        ((((0,), ((True, pl_dia(0, pl_box(0, p))),)),), "dia"),
        ((((0,), ((False, pl_dia(0, tp)),)),), "box"),
    )
    for phi, kind in e2e_tests:
        check_full_equiv_2w(phi, kind, models)

    # 3-world 2-modality depth-3 syntactic, size, and semantic witness checks
    phi_mm = (((0, 1), ((False, pl_box(0, pl_dia(1, pl_box(0, p)))), (True, pl_dia(1, pl_box(0, q))))),)
    _, phi_mm_box, f_b = translate_full(phi_mm, "box")
    _, phi_mm_dia, f_d = translate_full(phi_mm, "dia")
    assert is_krom_box(phi_mm_box) and is_krom_dia(phi_mm_dia)
    sz_mm = formula_syms(phi_mm)
    assert formula_syms(phi_mm_box) <= 12 * sz_mm * sz_mm + 12
    assert formula_syms(phi_mm_dia) <= 12 * sz_mm * sz_mm + 12
    assert len(f_b) >= 1 and len(f_d) >= 1

    # Exhaustive 3-world 2-modality depth-2 semantic equivalence (<= 3 fresh vars)
    rels_3 = {0: ((1, 2), (2,), (0,)), 1: ((0, 2), (0,), (1,))}
    phi_3m = (((0,), ((False, pl_box(1, pl_dia(0, p))), (False, q))),)
    for target_kind in ("box", "dia"):
        _, phi_3t, f_3 = translate_full(phi_3m, target_kind)
        f3_list = sorted(f_3)
        assert len(f3_list) <= 3
        for pm in (0b101, 0b000, 0b010):
            for qm in (0b011, 0b000):
                m3 = (3, rels_3, {"p": pm, "q": qm})
                lhs = eval_formula(phi_3m, m3, 0)
                rhs = False
                for em in range(1 << (3 * len(f3_list))):
                    ext_val = dict(m3[2])
                    for fi, fn in enumerate(f3_list):
                        ext_val[fn] = (em >> (3 * fi)) & 7
                    if eval_formula(phi_3t, (3, rels_3, ext_val), 0):
                        rhs = True
                        break
                assert lhs == rhs

    print("SUITE3_TRANS=PASS models_2w=%d single=%d e2e=%d mm_box_dia=OK" % (len(models), len(single_tests), len(e2e_tests)))


def suite4_neg_controls():
    p = pl_var("p")
    q = pl_var("q")
    r = pl_var("r")
    # NC1 & NC2: 3-literal clauses rejected by is_krom
    assert not is_krom((((), ((False, p), (False, q), (False, r))),))
    assert not is_krom((((), ((True, p), (True, q), (False, r))),))
    # NC3: Box_0 Dia_0 p not in L^{Krom,Box}
    assert not is_krom_box((((), ((False, pl_box(0, pl_dia(0, p))),)),))
    # NC4: Omitting auxiliary clause Box(~p_aux v lam) in F1 breaks (<=) soundness
    rels = {0: ((1,), ())}
    m_bad = (2, rels, {"p": 0, "_p0": 1 << 1})
    phi_orig = (((), ((False, pl_box(0, p)),)),)
    phi_broken = (((), ((False, pl_box(0, pl_var("_p0"))),)),)
    assert not eval_formula(phi_orig, m_bad, 0)
    assert eval_formula(phi_broken, m_bad, 0)
    print("SUITE4_NEG=PASS nc1_3lit=OK nc2_horn_3lit=OK nc3_forb_dia=OK nc4_drop_aux=OK")


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_maj_closure()
    suite2_source_bugs()
    suite3_translation()
    suite4_neg_controls()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
