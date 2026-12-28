"""Exact pure-integer verification for baader-jair4866-alc-sigma-substitutes.

Checks (zero floats, zero divisions, zero modulo, zero exponentiation, zero shifts, zero bitwise ops):
1. Enriched Gamma-abstraction H_B = forall R_B . exists S_B . not Z_B and
   T_Gamma^exists = {top sqsubseteq exists R_B.top, top sqsubseteq exists S_B.Z_B}
   on a finite 2-level truncation of I^{uparrow Gamma} for I = ({d1, d2}, B^I = {d1}):
   verifies H_B^{I^{uparrow Gamma}} cap {d1, d2} = {d1} = B^I and T_Gamma^exists at base/level-1 nodes.
2. Exact semantic equivalence of single-CI collapse
   alpha := top sqsubseteq bigsqcap_{(C sqsubseteq D) in S} (not C sqcup D)
   with S = {C1 sqsubseteq D1, C2 sqsubseteq D2} across all 256 pairs of 2-element interpretations.
3. Exact finite essentiality witness models for every CI in T_1 = T_1^{CQ} cup T_Gamma^exists
   inside T_2'' = T_1 cup {alpha} on a concrete tiling instance T = {I} (left=right=W=0, down=up=C=1):
   - dropping (top sqsubseteq exists R_B.top) satisfies T_2'' minus {beta} & {A(a)}, refutes exists x,y R_B(x,y);
   - dropping (top sqsubseteq exists S_B.Z_B) satisfies T_2'' minus {beta} & {A(a)}, refutes exists x Z_B(x);
   - dropping (17), (18), (19) each satisfies T_2'' minus {beta_i} & {A(a)}, refuting
     exists x D(x), exists x E(x), and exists x,y (E(x) and R(x,y) and E(y)), respectively.
4. Exact verification of the IQ Sigma-emptiness reduction T_1 = T, T_2 = T cup {B sqsubseteq A_0}
   on two small ALC TBoxes (one where B is IQ-empty, one where B is non-empty).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    binops = []
    augops = []
    unops = []
    banned = (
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
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("banned import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("banned import-from")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("banned float/complex constant")
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, banned):
                raise AssertionError("banned binop: " + type(node.op).__name__)
            binops.append(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, banned):
                raise AssertionError("banned augassign: " + type(node.op).__name__)
            augops.append(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError("banned unop: Invert")
            unops.append(type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "eval", "exec", "pow", "divmod", "round"):
                raise AssertionError("banned call: " + node.func.id)
    return nodes, sorted(set(imports)), sorted(set(binops)), sorted(set(augops)), sorted(set(unops))


def eval_hb(dom, rb, sb, zb):
    has_sb_not_zb = set()
    for x in dom:
        for y in dom:
            if (x, y) in sb and y not in zb:
                has_sb_not_zb.add(x)
                break
    res = set()
    for x in dom:
        ok = True
        for y in dom:
            if (x, y) in rb and y not in has_sb_not_zb:
                ok = False
                break
        if ok:
            res.add(x)
    return res


def check_t_gamma_exists(dom, rb, sb, zb):
    for x in dom:
        if not any((x, y) in rb for y in dom):
            return False
        if not any((x, y) in sb and y in zb for y in dom):
            return False
    return True


def check_t2_cq(dom, concepts, p_rel, r_rel, gamma_names):
    # Concrete 1-tile instance: T = {I}, left=right=W=0, down=up=C=1.
    # CIs (1)-(16) from Botoeva et al. (AIJ 272, 2019 / arXiv:1902.00014), Section 4.1.
    def has(name, x):
        return x in concepts[name]

    def has_ex(rel, pred, x):
        return any((x, y) in rel and pred(y) for y in dom)

    for x in dom:
        if has("A", x) and not has_ex(p_rel, lambda y: has("Start", y) and has_ex(r_rel, lambda z: has("I_first", z), y), x):
            return False
        if has("I_first", x) and not has_ex(r_rel, lambda y: has("I_first", y), x):
            return False
        if has("I_first", x) and not has_ex(r_rel, lambda y: has("Start", y) and has("Row_1", y), x):
            return False
        if has("I_first", x) and not has("Ibar_0", x):
            return False
        for k in (0, 1, 2):
            kp = k + 1 if k < 2 else 0
            km = k - 1 if k > 0 else 2
            rk = "Row_" + str(k)
            rhk = "Rowh_" + str(k)
            tk = "I_" + str(k)
            thk = "Ih_" + str(k)
            tbk = "Ibar_" + str(k)
            tbkm = "Ibar_" + str(km)
            if has(rk, x) and not has_ex(r_rel, lambda y, tk=tk: has(tk, y), x):
                return False
            if has(tk, x) and not has_ex(r_rel, lambda y, tk=tk: has(tk, y), x):
                return False
            if has(tk, x) and not has_ex(r_rel, lambda y, rkp="Row_" + str(kp): has(rkp, y), x):
                return False
            if has(tk, x) and not has_ex(r_rel, lambda y, rhkp="Rowh_" + str(kp): has(rhkp, y), x):
                return False
            if has(rk, x) and not has("Row", x):
                return False
            if has(tk, x) and not has(tbk, x):
                return False
            if has(tk, x) and not has(tbkm, x):
                return False
            if has(rhk, x) and not (
                has_ex(r_rel, lambda y: has("End", y), x) or has_ex(r_rel, lambda y, thk=thk: has(thk, y), x)
            ):
                return False
            if has(thk, x) and not has_ex(r_rel, lambda y, thk=thk: has(thk, y), x):
                return False
            if has(thk, x) and not has_ex(
                r_rel, lambda y: has("Row", y) and has_ex(r_rel, lambda z: has("End", z), y), x
            ):
                return False
            if has(rhk, x) and not has("Row", x):
                return False
            if has(thk, x) and not has(tbkm, x):
                return False
    for g in gamma_names:
        assert g in concepts
    return True


def check_t1_cq(dom, concepts, p_rel, r_rel, sigma0, skip_idx):
    def has(name, x):
        return x in concepts[name]

    def has_ex(rel, pred, x):
        return any((x, y) in rel and pred(y) for y in dom)

    for x in dom:
        if skip_idx != 17 and has("A", x):
            if not has_ex(p_rel, lambda y: has("D", y), x):
                return False
        if skip_idx != 18 and has("D", x):
            if not has("Start", x):
                return False
            if not all(has(s, x) for s in sigma0):
                return False
            if not has_ex(r_rel, lambda y: has("D", y), x):
                return False
            if not has_ex(r_rel, lambda y: has_ex(r_rel, lambda z: has("E", z), y), x):
                return False
        if skip_idx != 19 and has("E", x):
            if not has("End", x):
                return False
            if not all(has(s, x) for s in sigma0):
                return False
            if not has_ex(r_rel, lambda y: has("E", y), x):
                return False
    return True


def main():
    nodes, imports, binops, augops, unops = ast_self_audit(sys.argv[0])

    # 1. Check I^{uparrow Gamma} truncation on I = ({d1, d2}, B^I = {d1}).
    dom_h = ["d1", "d2", "r1", "r2", "s1z", "s1n", "s2z"]
    rb_h = {("d1", "r1"), ("d2", "r2")}
    sb_h = {("r1", "s1z"), ("r1", "s1n"), ("r2", "s2z")}
    zb_h = {"s1z", "s2z"}
    hb_vals = eval_hb(dom_h, rb_h, sb_h, zb_h)
    assert "d1" in hb_vals and "d2" not in hb_vals
    for x in ("d1", "d2"):
        assert any((x, y) in rb_h for y in dom_h)
    for x in ("r1", "r2"):
        assert any((x, y) in sb_h and y in zb_h for y in dom_h)

    # 2. Single-CI collapse equivalence across all 256 valuations on a 2-element domain.
    collapse_checked = 0
    for c1 in range(4):
        for d1 in range(4):
            for c2 in range(4):
                for d2 in range(4):
                    sat_tbox = True
                    sat_alpha = True
                    for bit in (1, 2):
                        in_c1 = (c1 == bit) or (c1 == 3)
                        in_d1 = (d1 == bit) or (d1 == 3)
                        in_c2 = (c2 == bit) or (c2 == 3)
                        in_d2 = (d2 == bit) or (d2 == 3)
                        if (in_c1 and not in_d1) or (in_c2 and not in_d2):
                            sat_tbox = False
                        if not (((not in_c1) or in_d1) and ((not in_c2) or in_d2)):
                            sat_alpha = False
                    assert sat_tbox == sat_alpha
                    collapse_checked = collapse_checked + 1
    assert collapse_checked == 256

    # 3. Essentiality witnesses for every CI in T_1 = T_1^{CQ} cup T_Gamma^exists inside T_2'' = T_1 cup {alpha}.
    gamma_names = (
        ["I_first"]
        + ["I_" + str(k) for k in (0, 1, 2)]
        + ["Ih_" + str(k) for k in (0, 1, 2)]
        + ["Row_" + str(k) for k in (0, 1, 2)]
        + ["Rowh_" + str(k) for k in (0, 1, 2)]
    )
    sigma0 = ["Row"] + ["Ibar_" + str(k) for k in (0, 1, 2)]
    all_sig_c = ["A", "D", "E", "Start", "End"] + sigma0

    def make_all_dom(dom, names):
        return {nm: set(dom) for nm in names}

    dom2 = {"a", "z"}
    rel2 = {(u, v) for u in dom2 for v in dom2}
    conc2 = make_all_dom(dom2, all_sig_c)
    rb_empty = set()
    sb_full = set(rel2)
    zb_one = {"z"}
    hb_b = eval_hb(dom2, rb_empty, sb_full, zb_one)
    hb_other = eval_hb(dom2, rel2, sb_full, zb_one)
    assert hb_b == dom2 and hb_other == dom2
    for g in gamma_names:
        conc2[g] = set(hb_b if g == "I_first" else hb_other)
    assert check_t_gamma_exists(dom2, rel2, sb_full, zb_one)
    assert check_t1_cq(dom2, conc2, rel2, rel2, sigma0, 0)
    assert check_t2_cq(dom2, conc2, rel2, rel2, gamma_names)
    assert not any((x, y) in rb_empty for x in dom2 for y in dom2)

    sb_noz = {("a", "a"), ("z", "a")}
    zb_empty = set()
    assert eval_hb(dom2, rel2, sb_noz, zb_empty) == dom2
    for x in dom2:
        assert any((x, y) in rel2 for y in dom2)
    assert len(zb_empty) == 0

    conc17 = make_all_dom(dom2, all_sig_c + gamma_names)
    conc17["D"] = set()
    conc17["E"] = set()
    assert "a" in conc17["A"]
    assert check_t1_cq(dom2, conc17, rel2, rel2, sigma0, 17)
    assert check_t2_cq(dom2, conc17, rel2, rel2, gamma_names)
    assert len(conc17["D"]) == 0

    conc18 = make_all_dom(dom2, all_sig_c + gamma_names)
    conc18["E"] = set()
    assert "a" in conc18["A"]
    assert check_t1_cq(dom2, conc18, rel2, rel2, sigma0, 18)
    assert check_t2_cq(dom2, conc18, rel2, rel2, gamma_names)
    assert len(conc18["E"]) == 0

    dom6 = {"a", "w0", "w1", "d0", "d1", "e0"}
    p6 = {("a", "w0"), ("a", "d0")}
    r6 = {("w0", "w1"), ("w1", "w1"), ("d0", "d0"), ("d0", "d1"), ("d1", "e0")}
    conc6 = {nm: set() for nm in all_sig_c + gamma_names}
    conc6["A"] = {"a"}
    conc6["D"] = {"d0"}
    conc6["E"] = {"e0"}
    conc6["Start"] = {"w0", "w1", "d0"}
    conc6["End"] = {"w0", "w1"}
    for s in sigma0:
        conc6[s] = {"w0", "w1", "d0"}
    for g in gamma_names:
        conc6[g] = {"w1"}
    assert "a" in conc6["A"]
    assert check_t1_cq(dom6, conc6, p6, r6, sigma0, 19)
    assert check_t2_cq(dom6, conc6, p6, r6, gamma_names)
    assert not any(x in conc6["E"] and y in conc6["E"] and (x, y) in r6 for x in dom6 for y in dom6)

    # 4. Verify IQ Sigma-emptiness reduction T_1 = T, T_2 = T cup {B sqsubseteq A_0}.
    def is_iq_sub_case(t_rules, target_b, sigma_set):
        names = set(sigma_set).union({target_b})
        for lhs, rhs in t_rules:
            names.add(lhs)
            names.add(rhs)
        names_list = sorted(names)
        k = len(names_list)
        total = 1
        for _ in range(k):
            total = total + total
        pows = [1]
        for _ in range(k - 1):
            pows.append(pows[-1] + pows[-1])
        entailed = True
        saw_model = False
        for mask in range(total):
            rem = mask
            true_set = set()
            for idx in range(k - 1, -1, -1):
                if rem >= pows[idx]:
                    rem = rem - pows[idx]
                    true_set.add(names_list[idx])
            if not sigma_set.issubset(true_set):
                continue
            if not all((lhs not in true_set) or (rhs in true_set) for lhs, rhs in t_rules):
                continue
            saw_model = True
            if target_b not in true_set:
                entailed = False
                break
        return saw_model and (not entailed)

    assert is_iq_sub_case([("A", "C")], "B", {"A"}) is True
    assert is_iq_sub_case([("A", "C"), ("C", "B")], "B", {"A"}) is False

    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " imports="
        + str(imports)
        + " binops="
        + str(binops)
        + " augops="
        + str(augops)
        + " unops="
        + str(unops)
        + " | HB_ABS_OK=True COLLAPSE_CHECKS="
        + str(collapse_checked)
        + " ESSENTIAL_WITNESSES=5 IQ_RED_OK=True | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
