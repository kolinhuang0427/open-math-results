"""Pure-integer finitary verifier for ten-cate-jair4057-alch-conj-bp.

Checks (zero floats, zero div/mod/pow/shifts/bitwise ops):
1. AST self-audit.
2. Theorem 4.18 (JAIR 48, 2013, pp. 385-386) counterexample repaired by
   ALCH(cap): verifies T_418 holds in I and J, s and w are Sigma-ALCH-
   bisimilar while separated by D = exists (R1 cap R2).top, and verifies
   T_418 |= exists S.top == exists (R1 cap R2).top across all interpretations
   of domain size 1..2 (including self-loops) satisfying T_418.
3. Disjoint-union invariance of concepts and (atomic + conjunctive) RIAs.
4. Finite-depth tree-amalgamation construction M (Step 4) across 6 cases:
   - Case 1: atomic RIAs (P <= R1, P <= R2, R1 <= R3)
   - Case 2: complex conjunctive RIAs (P cap R1 <= R2, P <= R3, R1 cap R2 <= P2)
   - Case 3: Gamma = empty (private roles with no Sigma-superroles)
   - Case 4: semantic role inclusion forced by top <= forall P.bot
   - Case 5: accidental extra Sigma-role on <s, s'> not implied by P
   - Case 6: cyclic depth-3 amalgamation with conjunctive RIAs + mixed CIAs
   Checks all RIAs of T1 cup T2, all CIAs of T1 cup T2, and the exact
   Truth Lemma on concepts of role depth <= 1 (and depth 2 on Case 6).
5. Necessity check: removing cl_{T2}^{Sigma2}(Gamma) violates a T2 RIA
   in Case 2.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
    )
    banned_calls = {"float", "complex", "pow", "divmod", "round", "eval", "exec"}
    allowed_imports = {"ast", "sys"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, "Disallowed import: " + alias.name
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), "Float/complex constant"
        if isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_binops), "Banned BinOp"
        if isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, banned_binops), "Banned AugAssign"
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in banned_calls, "Banned call: " + node.func.id
            elif isinstance(node.func, ast.Attribute):
                assert node.func.attr not in banned_calls, "Banned attr: " + node.func.attr
    return nodes


# ---------------------------------------------------------------------------
# ALCH(cap) AST and exact finite-model evaluator
# Concept AST:
#   ("top",)
#   ("atom", name)
#   ("not", c)
#   ("and", c1, c2)
#   ("ex", frozenset_role_atoms, c)
# ---------------------------------------------------------------------------

def c_top():
    return ("top",)


def c_bot():
    return ("not", ("top",))


def c_atom(name):
    return ("atom", name)


def c_not(c):
    return ("not", c)


def c_and(c1, c2):
    return ("and", c1, c2)


def c_or(c1, c2):
    return c_not(c_and(c_not(c1), c_not(c2)))


def c_ex(role_atoms, c):
    assert len(role_atoms) >= 1
    return ("ex", frozenset(role_atoms), c)


def c_all(role_atoms, c):
    return c_not(c_ex(role_atoms, c_not(c)))


def eval_concept(model, concept):
    dom, concepts, roles = model
    tag = concept[0]
    if tag == "top":
        return frozenset(dom)
    if tag == "atom":
        return concepts.get(concept[1], frozenset())
    if tag == "not":
        sub = eval_concept(model, concept[1])
        return frozenset(x for x in dom if x not in sub)
    if tag == "and":
        s1 = eval_concept(model, concept[1])
        s2 = eval_concept(model, concept[2])
        return s1.intersection(s2)
    if tag == "ex":
        ratoms = concept[1]
        sub = eval_concept(model, concept[2])
        # Compute intersection of role relations over ratoms.
        inter = None
        for rname in ratoms:
            rel = roles.get(rname, frozenset())
            if inter is None:
                inter = rel
            else:
                inter = inter.intersection(rel)
        assert inter is not None
        out = set()
        for a, b in inter:
            if b in sub:
                out.add(a)
        return frozenset(out)
    raise AssertionError("Unknown concept tag: " + tag)


def check_cia(model, lhs, rhs):
    return eval_concept(model, lhs).issubset(eval_concept(model, rhs))


def eval_role(model, ratoms):
    inter = None
    for rname in ratoms:
        rel = model[2].get(rname, frozenset())
        if inter is None:
            inter = rel
        else:
            inter = inter.intersection(rel)
    assert inter is not None
    return inter


def check_ria(model, lhs_atoms, rhs_atoms):
    return eval_role(model, lhs_atoms).issubset(eval_role(model, rhs_atoms))


def check_tbox(model, cias, rias):
    for lhs, rhs in cias:
        if not check_cia(model, lhs, rhs):
            return False
    for lr, rr in rias:
        if not check_ria(model, lr, rr):
            return False
    return True


def all_nonempty_subsets(items):
    lst = sorted(items)
    subs = [frozenset()]
    for x in lst:
        nxt = []
        for s in subs:
            nxt.append(s)
            nxt.append(s.union((x,)))
        subs = nxt
    return [s for s in subs if len(s) >= 1]


def check_bisim(m1, m2, sigma_c, sigma_r, pairs, conjunctive):
    dom1, c1, r1 = m1
    dom2, c2, r2 = m2
    if conjunctive:
        role_exprs = all_nonempty_subsets(sigma_r)
    else:
        role_exprs = [frozenset((r,)) for r in sorted(sigma_r)]
    for s, w in pairs:
        for a in sigma_c:
            in1 = s in c1.get(a, frozenset())
            in2 = w in c2.get(a, frozenset())
            if in1 != in2:
                return False
        for rexp in role_exprs:
            rel1 = eval_role(m1, rexp)
            rel2 = eval_role(m2, rexp)
            for a, s2 in rel1:
                if a == s:
                    ok = False
                    for b, w2 in rel2:
                        if b == w and (s2, w2) in pairs:
                            ok = True
                            break
                    if not ok:
                        return False
            for b, w2 in rel2:
                if b == w:
                    ok = False
                    for a, s2 in rel1:
                        if a == s and (s2, w2) in pairs:
                            ok = True
                            break
                    if not ok:
                        return False
    return True


# ---------------------------------------------------------------------------
# Check 1: Theorem 4.18 counterexample repaired by ALCH(cap)
# ---------------------------------------------------------------------------

def check_thm418_repair():
    cias = (
        (c_and(c_ex(("R1",), c_atom("A")), c_all(("S",), c_bot())), c_all(("R2",), c_not(c_atom("A")))),
        (c_and(c_ex(("R1",), c_not(c_atom("A"))), c_all(("S",), c_bot())), c_all(("R2",), c_atom("A"))),
    )
    rias = (
        (frozenset(("S",)), frozenset(("R1",))),
        (frozenset(("S",)), frozenset(("R2",))),
    )
    m_i = (
        frozenset(("s", "t")),
        {"A": frozenset()},
        {
            "R1": frozenset((("s", "t"),)),
            "R2": frozenset((("s", "t"),)),
            "S": frozenset((("s", "t"),)),
        },
    )
    m_j = (
        frozenset(("w", "v", "a", "b")),
        {"A": frozenset(("a",))},
        {
            "R1": frozenset((("w", "a"), ("v", "b"))),
            "R2": frozenset((("w", "b"), ("v", "a"))),
            "S": frozenset(),
        },
    )
    assert check_tbox(m_i, cias, rias)
    assert check_tbox(m_j, cias, rias)
    z = frozenset((("s", "w"), ("s", "v"), ("t", "a"), ("t", "b")))
    assert check_bisim(m_i, m_j, (), ("R1", "R2"), z, conjunctive=False)
    assert not check_bisim(m_i, m_j, (), ("R1", "R2"), z, conjunctive=True)
    c_s = c_ex(("S",), c_top())
    c_cap = c_ex(("R1", "R2"), c_top())
    assert ("s" in eval_concept(m_i, c_s)) and ("w" not in eval_concept(m_j, c_s))
    assert eval_concept(m_i, c_s) == eval_concept(m_i, c_cap)
    assert eval_concept(m_j, c_s) == eval_concept(m_j, c_cap)

    # Exhaustively check T_418 |= exists S.top == exists (R1 cap R2).top
    # across ALL interpretations of domain size 1 (2^4 = 16) and domain size 2
    # (2^4 * 2^4 * 2^4 * 2^2 = 16384, including all self-loops): total 16400.
    checked = 0
    models = 0
    for dom_size in (1, 2):
        if dom_size == 1:
            dom = frozenset((0,))
            edge_universe = ((0, 0),)
            a_choices = [frozenset(), frozenset((0,))]
        else:
            dom = frozenset((0, 1))
            edge_universe = ((0, 0), (0, 1), (1, 0), (1, 1))
            a_choices = [frozenset(), frozenset((0,)), frozenset((1,)), frozenset((0, 1))]
        rel_choices = [frozenset()]
        for e in edge_universe:
            nxt = []
            for s in rel_choices:
                nxt.append(s)
                nxt.append(s.union((e,)))
            rel_choices = nxt
        for r1 in rel_choices:
            for r2 in rel_choices:
                for rs in rel_choices:
                    if not rs.issubset(r1) or not rs.issubset(r2):
                        checked = checked + len(a_choices)
                        continue
                    for aset in a_choices:
                        m = (dom, {"A": aset}, {"R1": r1, "R2": r2, "S": rs})
                        checked = checked + 1
                        if check_tbox(m, cias, rias):
                            models = models + 1
                            assert eval_concept(m, c_s) == eval_concept(m, c_cap)
    return checked, models


# ---------------------------------------------------------------------------
# Check 2: Disjoint-union invariance
# ---------------------------------------------------------------------------

def disjoint_union(m1, m2):
    d1, c1, r1 = m1
    d2, c2, r2 = m2
    dom = frozenset((0, x) for x in d1).union(frozenset((1, y) for y in d2))
    all_c = set(c1.keys()).union(c2.keys())
    all_r = set(r1.keys()).union(r2.keys())
    concepts = {}
    for a in all_c:
        s1 = frozenset((0, x) for x in c1.get(a, frozenset()))
        s2 = frozenset((1, y) for y in c2.get(a, frozenset()))
        concepts[a] = s1.union(s2)
    roles = {}
    for rn in all_r:
        p1 = frozenset(((0, x), (0, y)) for x, y in r1.get(rn, frozenset()))
        p2 = frozenset(((1, x), (1, y)) for x, y in r2.get(rn, frozenset()))
        roles[rn] = p1.union(p2)
    return (dom, concepts, roles)


def gen_concepts(sigma_c, sigma_r, max_depth):
    role_exprs = all_nonempty_subsets(sigma_r)
    lvl = [c_top()] + [c_atom(a) for a in sorted(sigma_c)]
    all_c = list(lvl)
    for _ in range(1, max_depth + 1):
        nxt = []
        # Keep concept family concise yet rich: negations, conjunctions, and exists.
        for c in lvl:
            nxt.append(c_not(c))
            for rexp in role_exprs:
                nxt.append(c_ex(rexp, c))
                nxt.append(c_all(rexp, c))
        # Add binary conjunctions among atoms/top and depth-0 formulas.
        for i in range(len(lvl)):
            for j in range(i + 1, len(lvl)):
                nxt.append(c_and(lvl[i], lvl[j]))
        all_c.extend(nxt)
        lvl = nxt
    return all_c


def check_disjoint_union_invariance():
    m1 = (
        frozenset(("x", "y")),
        {"A": frozenset(("x",))},
        {"R1": frozenset((("x", "y"),)), "R2": frozenset((("x", "y"),)), "P": frozenset((("x", "y"),))},
    )
    m2 = (
        frozenset(("p", "q")),
        {"A": frozenset(("q",))},
        {"R1": frozenset((("p", "q"),)), "R2": frozenset(), "P": frozenset()},
    )
    u = disjoint_union(m1, m2)
    rias = ((frozenset(("P", "R1")), frozenset(("R2",))),)
    cias = ((c_ex(("P",), c_top()), c_ex(("R2",), c_top())),)
    assert check_tbox(m1, cias, rias) and check_tbox(m2, cias, rias)
    assert check_tbox(u, cias, rias)
    concepts = gen_concepts(("A",), ("R1", "R2", "P"), max_depth=1)
    checks = 0
    for c in concepts:
        e1 = eval_concept(m1, c)
        e2 = eval_concept(m2, c)
        eu = eval_concept(u, c)
        for x in m1[0]:
            assert (x in e1) == ((0, x) in eu)
            checks = checks + 1
        for y in m2[0]:
            assert (y in e2) == ((1, y) in eu)
            checks = checks + 1
    return checks


# ---------------------------------------------------------------------------
# Check 3: Exact finite-depth tree-amalgamation construction M (Step 4)
# ---------------------------------------------------------------------------

def horn_closure(gamma, sigma_i, rias, empty_roles):
    """Exact closure cl_{T_i}^{Sigma_i}(gamma) for pure-RIA + empty-role TBoxes."""
    if not gamma:
        return frozenset()
    closed = set(gamma)
    changed = True
    while changed:
        changed = False
        # If any role in empty_roles is already entailed, bottom-role entails all of sigma_i.
        for er in empty_roles:
            if er.issubset(closed):
                return frozenset(sigma_i)
        for lhs, rhs in rias:
            if lhs.issubset(closed):
                for p in rhs:
                    if p not in closed:
                        closed.add(p)
                        changed = True
    return frozenset(p for p in closed if p in sigma_i)


def build_tree_amalgam(
    m1,
    m2,
    s0,
    w0,
    sigma_c,
    sigma_r,
    s1_c,
    s1_r,
    s2_c,
    s2_r,
    rias1,
    rias2,
    empty1,
    empty2,
    z_pairs,
    max_depth,
    use_closure=True,
):
    """Build exact depth-bounded tree amalgam M per Step 4 of PROOF.md."""
    sig1_all_r = frozenset(sigma_r).union(s1_r)
    sig2_all_r = frozenset(sigma_r).union(s2_r)
    sig1_all_c = frozenset(sigma_c).union(s1_c)
    sig2_all_c = frozenset(sigma_c).union(s2_c)
    next_id = 0
    nodes = []
    pair_of = {}
    depth_of = {}
    edge_labels = {}

    root = next_id
    next_id = next_id + 1
    nodes.append(root)
    pair_of[root] = (s0, w0)
    depth_of[root] = 0
    frontier = [root]

    for d in range(max_depth):
        nxt_frontier = []
        for u in frontier:
            su, wu = pair_of[u]
            # Left children: for each s' with non-empty Q1(su, s').
            for sp in sorted(m1[0]):
                q1 = frozenset(
                    p for p in sig1_all_r if (su, sp) in m1[2].get(p, frozenset())
                )
                if not q1:
                    continue
                gamma = q1.intersection(sigma_r)
                wp_found = None
                for wp in sorted(m2[0]):
                    if (sp, wp) not in z_pairs:
                        continue
                    if gamma:
                        ok = True
                        for r in gamma:
                            if (wu, wp) not in m2[2].get(r, frozenset()):
                                ok = False
                                break
                        if not ok:
                            continue
                    wp_found = wp
                    break
                assert wp_found is not None, ("No forth partner", su, sp, gamma)
                vid = next_id
                next_id = next_id + 1
                nodes.append(vid)
                pair_of[vid] = (sp, wp_found)
                depth_of[vid] = d + 1
                if use_closure:
                    extra = horn_closure(gamma, s2_r, rias2, empty2)
                else:
                    extra = frozenset()
                edge_labels[(u, vid)] = q1.union(extra)
                nxt_frontier.append(vid)

            # Right children: symmetric.
            for wp in sorted(m2[0]):
                q2 = frozenset(
                    p for p in sig2_all_r if (wu, wp) in m2[2].get(p, frozenset())
                )
                if not q2:
                    continue
                gammap = q2.intersection(sigma_r)
                sp_found = None
                for sp in sorted(m1[0]):
                    if (sp, wp) not in z_pairs:
                        continue
                    if gammap:
                        ok = True
                        for r in gammap:
                            if (su, sp) not in m1[2].get(r, frozenset()):
                                ok = False
                                break
                        if not ok:
                            continue
                    sp_found = sp
                    break
                assert sp_found is not None, ("No back partner", wu, wp, gammap)
                vid = next_id
                next_id = next_id + 1
                nodes.append(vid)
                pair_of[vid] = (sp_found, wp)
                depth_of[vid] = d + 1
                if use_closure:
                    extra = horn_closure(gammap, s1_r, rias1, empty1)
                else:
                    extra = frozenset()
                edge_labels[(u, vid)] = q2.union(extra)
                nxt_frontier.append(vid)
        frontier = nxt_frontier

    # Materialize model M.
    dom_m = frozenset(nodes)
    concepts_m = {}
    for a in sig1_all_c:
        concepts_m[a] = frozenset(u for u in nodes if pair_of[u][0] in m1[1].get(a, frozenset()))
    for a in s2_c:
        concepts_m[a] = frozenset(u for u in nodes if pair_of[u][1] in m2[1].get(a, frozenset()))
    all_r = sig1_all_r.union(sig2_all_r)
    roles_m = {r: set() for r in all_r}
    for (u, v), lbls in edge_labels.items():
        for r in lbls:
            roles_m[r].add((u, v))
    roles_m = {r: frozenset(v) for r, v in roles_m.items()}
    return (dom_m, concepts_m, roles_m), pair_of, depth_of


def check_amalgam_case(
    name,
    sigma_c,
    sigma_r,
    s1_c,
    s1_r,
    s2_c,
    s2_r,
    m1,
    m2,
    s0,
    w0,
    cias1,
    rias1,
    cias2,
    rias2,
    empty1,
    empty2,
    z_pairs,
    max_depth,
):
    assert check_tbox(m1, cias1, rias1), name + ": m1 fails T1"
    assert check_tbox(m2, cias2, rias2), name + ": m2 fails T2"
    assert check_bisim(m1, m2, sigma_c, sigma_r, z_pairs, conjunctive=True), name + ": Z not bisim"
    assert (s0, w0) in z_pairs

    model_m, pair_of, depth_of = build_tree_amalgam(
        m1, m2, s0, w0, sigma_c, sigma_r, s1_c, s1_r, s2_c, s2_r,
        rias1, rias2, empty1, empty2, z_pairs, max_depth, use_closure=True,
    )
    # Check ALL RIAs of T1 and T2 on M.
    for lr, rr in rias1 + rias2:
        assert check_ria(model_m, lr, rr), (name, "RIA failed", lr, rr)
    # Check ALL CIAs of T1 and T2 at nodes of depth < max_depth (sufficient for depth-1 CIAs).
    for lhs, rhs in cias1 + cias2:
        el = eval_concept(model_m, lhs)
        er = eval_concept(model_m, rhs)
        for u in model_m[0]:
            if depth_of[u] < max_depth:
                assert (u not in el) or (u in er), (name, "CIA failed at", u, lhs, rhs)
    # Check exact Truth Lemma on depth-1 concepts at depth <= max_depth - 1
    # and depth-0 concepts at all nodes.
    tl_checks = 0
    c_sig1_d0 = gen_concepts(tuple(sigma_c) + tuple(s1_c), tuple(sigma_r) + tuple(s1_r), 0)
    c_sig1_d1 = gen_concepts(tuple(sigma_c) + tuple(s1_c), tuple(sigma_r) + tuple(s1_r), 1)
    for d in c_sig1_d0:
        em = eval_concept(model_m, d)
        e1 = eval_concept(m1, d)
        for u in model_m[0]:
            assert (u in em) == (pair_of[u][0] in e1), (name, "TL1 d0", u, d)
            tl_checks = tl_checks + 1
    for d in c_sig1_d1:
        em = eval_concept(model_m, d)
        e1 = eval_concept(m1, d)
        for u in model_m[0]:
            if depth_of[u] < max_depth:
                assert (u in em) == (pair_of[u][0] in e1), (name, "TL1 d1", u, d)
                tl_checks = tl_checks + 1

    c_sig2_d0 = gen_concepts(tuple(sigma_c) + tuple(s2_c), tuple(sigma_r) + tuple(s2_r), 0)
    c_sig2_d1 = gen_concepts(tuple(sigma_c) + tuple(s2_c), tuple(sigma_r) + tuple(s2_r), 1)
    for d in c_sig2_d0:
        em = eval_concept(model_m, d)
        e2 = eval_concept(m2, d)
        for u in model_m[0]:
            assert (u in em) == (pair_of[u][1] in e2), (name, "TL2 d0", u, d)
            tl_checks = tl_checks + 1
    for d in c_sig2_d1:
        em = eval_concept(model_m, d)
        e2 = eval_concept(m2, d)
        for u in model_m[0]:
            if depth_of[u] < max_depth:
                assert (u in em) == (pair_of[u][1] in e2), (name, "TL2 d1", u, d)
                tl_checks = tl_checks + 1
    d2_checks = 0
    if max_depth >= 3:
        d2_checks = d2_checks + check_depth2_tl(
            name, model_m, m1, pair_of, depth_of, max_depth, 0,
            tuple(sigma_c) + tuple(s1_c), tuple(sigma_r) + tuple(s1_r),
        )
        d2_checks = d2_checks + check_depth2_tl(
            name, model_m, m2, pair_of, depth_of, max_depth, 1,
            tuple(sigma_c) + tuple(s2_c), tuple(sigma_r) + tuple(s2_r),
        )
    return len(model_m[0]), tl_checks, max(depth_of.values()), d2_checks


def check_depth2_tl(name, model_m, m_side, pair_of, depth_of, max_depth, side_idx, all_c, all_r):
    role_exprs = all_nonempty_subsets(all_r)
    lits = [c_top(), c_bot()]
    for a in sorted(all_c):
        lits.append(c_atom(a))
        lits.append(c_not(c_atom(a)))
    d2_checks = 0
    for r1 in role_exprs:
        for r2 in role_exprs:
            for lit in lits:
                for d in (c_ex(r1, c_ex(r2, lit)), c_all(r1, c_ex(r2, lit))):
                    em = eval_concept(model_m, d)
                    es = eval_concept(m_side, d)
                    for u in model_m[0]:
                        if depth_of[u] <= max_depth - 2:
                            assert (u in em) == (pair_of[u][side_idx] in es), (name, "TL d2", u, d)
                            d2_checks = d2_checks + 1
    if len(all_c) >= 1:
        a0 = sorted(all_c)[0]
        for r1 in role_exprs:
            for r2 in role_exprs:
                d = c_ex(r1, c_and(c_atom(a0), c_ex(r2, c_not(c_atom(a0)))))
                em = eval_concept(model_m, d)
                es = eval_concept(m_side, d)
                for u in model_m[0]:
                    if depth_of[u] <= max_depth - 2:
                        assert (u in em) == (pair_of[u][side_idx] in es), (name, "TL d2 and", u, d)
                        d2_checks = d2_checks + 1
    return d2_checks


def check_all_amalgam_cases():
    total_nodes = 0
    total_tl = 0

    # Case 1: Atomic RIAs (P <= R1, P <= R2, R1 <= R3), separating A vs A'.
    m1 = (
        frozenset(("s0", "s1")),
        {"A": frozenset(("s0",))},
        {
            "R1": frozenset((("s0", "s1"),)),
            "R2": frozenset((("s0", "s1"),)),
            "R3": frozenset((("s0", "s1"),)),
            "P": frozenset((("s0", "s1"),)),
        },
    )
    m2 = (
        frozenset(("w0", "w1")),
        {"A2": frozenset()},
        {
            "R1": frozenset((("w0", "w1"),)),
            "R2": frozenset((("w0", "w1"),)),
            "R3": frozenset((("w0", "w1"),)),
            "P2": frozenset((("w0", "w1"),)),
        },
    )
    rias1 = (
        (frozenset(("P",)), frozenset(("R1",))),
        (frozenset(("P",)), frozenset(("R2",))),
        (frozenset(("R1",)), frozenset(("R3",))),
    )
    rias2 = (
        (frozenset(("P2",)), frozenset(("R1",))),
        (frozenset(("P2",)), frozenset(("R2",))),
        (frozenset(("R1",)), frozenset(("R3",))),
    )
    n, t, _, _ = check_amalgam_case(
        "Case1_atomic", (), ("R1", "R2", "R3"), ("A",), ("P",), ("A2",), ("P2",),
        m1, m2, "s0", "w0", (), rias1, (), rias2, (), (),
        frozenset((("s0", "w0"), ("s1", "w1"))), 2,
    )
    total_nodes = total_nodes + n
    total_tl = total_tl + t

    # Case 2: Complex conjunctive RIAs (P cap R1 <= R2, P <= R3, R1 cap R2 <= P2).
    m1_2 = (
        frozenset(("s0", "s1", "s2")),
        {"A": frozenset(("s0",))},
        {
            "R1": frozenset((("s0", "s1"),)),
            "R2": frozenset((("s0", "s1"),)),
            "R3": frozenset((("s0", "s1"), ("s0", "s2"))),
            "P": frozenset((("s0", "s1"), ("s0", "s2"))),
            "P2": frozenset((("s0", "s1"),)),
        },
    )
    m2_2 = (
        frozenset(("w0", "w1")),
        {"A2": frozenset()},
        {
            "R1": frozenset((("w0", "w1"),)),
            "R2": frozenset((("w0", "w1"),)),
            "R3": frozenset((("w0", "w1"),)),
            "P_b": frozenset((("w0", "w1"),)),
            "P2_b": frozenset((("w0", "w1"),)),
        },
    )
    rias1_2 = (
        (frozenset(("P", "R1")), frozenset(("R2",))),
        (frozenset(("P",)), frozenset(("R3",))),
        (frozenset(("R1", "R2")), frozenset(("P2",))),
    )
    rias2_2 = (
        (frozenset(("P_b", "R1")), frozenset(("R2",))),
        (frozenset(("P_b",)), frozenset(("R3",))),
        (frozenset(("R1", "R2")), frozenset(("P2_b",))),
    )
    n, t, _, _ = check_amalgam_case(
        "Case2_conjunctive", (), ("R1", "R2", "R3"), ("A",), ("P", "P2"), ("A2",), ("P_b", "P2_b"),
        m1_2, m2_2, "s0", "w0", (), rias1_2, (), rias2_2, (), (),
        frozenset((("s0", "w0"), ("s1", "w1"), ("s2", "w1"))), 2,
    )
    total_nodes = total_nodes + n
    total_tl = total_tl + t

    # Necessity check: omitting cl_{T2}^{Sigma2}(Gamma) breaks T2's (R1 cap R2 <= P2_b).
    m_naive, _, _ = build_tree_amalgam(
        m1_2, m2_2, "s0", "w0", (), ("R1", "R2", "R3"), ("A",), ("P", "P2"), ("A2",), ("P_b", "P2_b"),
        rias1_2, rias2_2, (), (),
        frozenset((("s0", "w0"), ("s1", "w1"), ("s2", "w1"))), 1, use_closure=False,
    )
    assert not check_ria(m_naive, frozenset(("R1", "R2")), frozenset(("P2_b",)))

    # Case 3: Gamma = empty (purely private roles with no Sigma-superroles).
    m1_3 = (
        frozenset(("s0", "s1")),
        {"A": frozenset(("s0",))},
        {"R1": frozenset(), "P": frozenset((("s0", "s1"),))},
    )
    m2_3 = (
        frozenset(("w0", "w1")),
        {"A2": frozenset()},
        {"R1": frozenset(), "P2": frozenset((("w0", "w1"),))},
    )
    n, t, _, _ = check_amalgam_case(
        "Case3_empty_gamma", (), ("R1",), ("A",), ("P",), ("A2",), ("P2",),
        m1_3, m2_3, "s0", "w0", (), (), (), (), (), (),
        frozenset((("s0", "w0"), ("s1", "w1"))), 2,
    )
    total_nodes = total_nodes + n
    total_tl = total_tl + t

    # Case 4: Semantic role inclusion via top <= forall P.bot (P forced empty).
    m1_4 = (
        frozenset(("s0", "s1")),
        {"A": frozenset(("s0",))},
        {"R1": frozenset((("s0", "s1"),)), "P": frozenset()},
    )
    m2_4 = (
        frozenset(("w0", "w1")),
        {"A2": frozenset()},
        {"R1": frozenset((("w0", "w1"),)), "P2": frozenset()},
    )
    cias1_4 = ((c_top(), c_all(("P",), c_bot())),)
    cias2_4 = ((c_top(), c_all(("P2",), c_bot())),)
    n, t, _, _ = check_amalgam_case(
        "Case4_semantic_empty", (), ("R1",), ("A",), ("P",), ("A2",), ("P2",),
        m1_4, m2_4, "s0", "w0", cias1_4, (), cias2_4, (), (frozenset(("P",)),), (frozenset(("P2",)),),
        frozenset((("s0", "w0"), ("s1", "w1"))), 2,
    )
    total_nodes = total_nodes + n
    total_tl = total_tl + t

    # Case 5: Accidental extra Sigma-role R2 on <s0, s1> NOT implied by P <= R1.
    m1_5 = (
        frozenset(("s0", "s1", "s2")),
        {"A": frozenset(("s0",))},
        {
            "R1": frozenset((("s0", "s1"), ("s0", "s2"))),
            "R2": frozenset((("s0", "s1"),)),
            "P": frozenset((("s0", "s2"),)),
        },
    )
    m2_5 = (
        frozenset(("w0", "w1")),
        {"A2": frozenset()},
        {
            "R1": frozenset((("w0", "w1"),)),
            "R2": frozenset((("w0", "w1"),)),
            "P2": frozenset((("w0", "w1"),)),
        },
    )
    rias1_5 = ((frozenset(("R1",)), frozenset(("P",))),)
    rias2_5 = ((frozenset(("R1",)), frozenset(("P2",))),)
    # Note s0->s1 must have P too for R1<=P; fix P to include (s0, s1).
    m1_5 = (
        m1_5[0],
        m1_5[1],
        {
            "R1": m1_5[2]["R1"],
            "R2": m1_5[2]["R2"],
            "P": frozenset((("s0", "s1"), ("s0", "s2"))),
        },
    )
    n, t, _, _ = check_amalgam_case(
        "Case5_extra_sigma", (), ("R1", "R2"), ("A",), ("P",), ("A2",), ("P2",),
        m1_5, m2_5, "s0", "w0", (), rias1_5, (), rias2_5, (), (),
        frozenset((("s0", "w0"), ("s1", "w1"), ("s2", "w1"))), 2,
    )
    total_nodes = total_nodes + n
    total_tl = total_tl + t

    # Case 6: Cyclic depth-3 amalgamation with conjunctive RIAs + mixed CIAs
    # and exhaustive Truth Lemma checks on depth-2 nested concepts.
    m1_6 = (
        frozenset(("s0", "s1")),
        {"A": frozenset(("s0",))},
        {
            "R1": frozenset((("s0", "s1"), ("s1", "s0"))),
            "R2": frozenset((("s0", "s1"), ("s1", "s0"))),
            "P1": frozenset((("s0", "s1"),)),
            "P2": frozenset((("s0", "s1"), ("s1", "s0"))),
        },
    )
    m2_6 = (
        frozenset(("w0", "w1")),
        {"A2": frozenset()},
        {
            "R1": frozenset((("w0", "w1"), ("w1", "w0"))),
            "R2": frozenset((("w0", "w1"), ("w1", "w0"))),
            "P1_b": frozenset((("w0", "w1"),)),
            "P2_b": frozenset((("w0", "w1"), ("w1", "w0"))),
        },
    )
    cias1_6 = (
        (c_atom("A"), c_ex(("P1", "R1"), c_top())),
        (c_atom("A"), c_all(("P1", "R2"), c_not(c_atom("A")))),
    )
    cias2_6 = (
        (c_atom("A2"), c_ex(("P1_b", "R1"), c_top())),
        (c_atom("A2"), c_all(("P1_b", "R2"), c_not(c_atom("A2")))),
    )
    rias1_6 = (
        (frozenset(("P1", "R1")), frozenset(("R2",))),
        (frozenset(("R1", "R2")), frozenset(("P2",))),
    )
    rias2_6 = (
        (frozenset(("P1_b", "R1")), frozenset(("R2",))),
        (frozenset(("R1", "R2")), frozenset(("P2_b",))),
    )
    n, t, max_d6, d2_6 = check_amalgam_case(
        "Case6_cyclic_depth3", (), ("R1", "R2"), ("A",), ("P1", "P2"), ("A2",), ("P1_b", "P2_b"),
        m1_6, m2_6, "s0", "w0", cias1_6, rias1_6, cias2_6, rias2_6, (), (),
        frozenset((("s0", "w0"), ("s1", "w1"))), 3,
    )
    assert max_d6 == 3, max_d6
    assert d2_6 > 0
    total_nodes = total_nodes + n
    total_tl = total_tl + t

    return 6, total_nodes, total_tl, max_d6, d2_6


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    c418, m418 = check_thm418_repair()
    print("THM418_REPAIR_OK checked=" + str(c418) + " models=" + str(m418))

    du = check_disjoint_union_invariance()
    print("DISJOINT_UNION_OK checks=" + str(du))

    ncases, mnodes, tl, max_d6, d2_6 = check_all_amalgam_cases()
    print(
        "TREE_AMALGAM_OK cases="
        + str(ncases)
        + " nodes="
        + str(mnodes)
        + " truth_lemma_checks="
        + str(tl)
        + " max_depth="
        + str(max_d6)
        + " depth2_tl_checks="
        + str(d2_6)
        + " naive_ria_violation=True"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
