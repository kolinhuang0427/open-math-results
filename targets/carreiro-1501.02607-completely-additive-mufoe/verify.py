#!/usr/bin/env python3
"""Exact AST/model-checking verification for Carreiro (arXiv:1501.02607v2) Conjecture.

Zero floats, zero ast.Div, zero ast.Pow, zero random.
Run with: .venv/bin/python -B -W error -u targets/carreiro-1501.02607-completely-additive-mufoe/verify.py
"""
import ast
import itertools
from pathlib import Path


def ast_self_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_type = "".join(["fl", "oat"])
    forbidden_mods = {"".join(["ran", "dom"]), "".join(["nu", "mpy"]), "".join(["sc", "ipy"])}
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), f"ast.Div forbidden at line {node.lineno}"
        assert not isinstance(node, ast.Pow), f"ast.Pow forbidden at line {node.lineno}"
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ != forbidden_type
        if isinstance(node, ast.Name):
            assert node.id != forbidden_type
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] not in forbidden_mods
        if isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split(".")[0] not in forbidden_mods
    print("[PASS] AST self-audit clean (zero Div, zero Pow, zero forbidden type/imports)")


# AST nodes are immutable tuples:
# ("pred", p, x) | ("rel", a, x, y) | ("eq", x, y) | ("bot",)
# ("not", f) | ("or", f1, f2) | ("and", f1, f2) | ("ex", x, f)
# ("lfp", p, x, body, z)

def Pred(p, x): return ("pred", p, x)
def Rel(a, x, y): return ("rel", a, x, y)
def Eq(x, y): return ("eq", x, y)
def Bot(): return ("ex", "__u_bot", ("not", ("eq", "__u_bot", "__u_bot")))
def Not(f): return ("not", f)
def Or(f1, f2): return ("or", f1, f2)
def And(f1, f2): return ("and", f1, f2)  # macro: Not(Or(Not(f1), Not(f2)))
def Imp(f1, f2): return Or(Not(f1), f2)
def Ex(x, f): return ("ex", x, f)
def All(x, f): return Not(Ex(x, Not(f)))
def Lfp(p, x, body, z): return ("lfp", p, x, body, z)


def all_vars(f) -> set[str]:
    tag = f[0]
    if tag == "pred": return {f[2]}
    if tag == "rel": return {f[2], f[3]}
    if tag == "eq": return {f[1], f[2]}
    if tag == "not": return all_vars(f[1])
    if tag in ("or", "and"): return all_vars(f[1]) | all_vars(f[2])
    if tag == "ex": return {f[1]} | all_vars(f[2])
    if tag == "lfp": return {f[2], f[4]} | all_vars(f[3])
    raise ValueError(tag)


def free_vars(f) -> set[str]:
    tag = f[0]
    if tag == "pred": return {f[2]}
    if tag == "rel": return {f[2], f[3]}
    if tag == "eq": return {f[1], f[2]}
    if tag == "not": return free_vars(f[1])
    if tag in ("or", "and"): return free_vars(f[1]) | free_vars(f[2])
    if tag == "ex": return free_vars(f[2]) - {f[1]}
    if tag == "lfp": return (free_vars(f[3]) - {f[2]}) | {f[4]}
    raise ValueError(tag)


def all_preds(f) -> set[str]:
    tag = f[0]
    if tag == "pred": return {f[1]}
    if tag in ("rel", "eq"): return set()
    if tag == "not": return all_preds(f[1])
    if tag in ("or", "and"): return all_preds(f[1]) | all_preds(f[2])
    if tag == "ex": return all_preds(f[2])
    if tag == "lfp": return {f[1]} | all_preds(f[3])
    raise ValueError(tag)


def free_preds(f) -> set[str]:
    tag = f[0]
    if tag == "pred": return {f[1]}
    if tag in ("rel", "eq"): return set()
    if tag == "not": return free_preds(f[1])
    if tag in ("or", "and"): return free_preds(f[1]) | free_preds(f[2])
    if tag == "ex": return free_preds(f[2])
    if tag == "lfp": return free_preds(f[3]) - {f[1]}
    raise ValueError(tag)


def check_positive(f, p: str, pol: int = 1) -> bool:
    tag = f[0]
    if tag == "pred":
        return pol == 1 if f[1] == p else True
    if tag in ("rel", "eq"):
        return True
    if tag == "not":
        return check_positive(f[1], p, -pol)
    if tag in ("or", "and"):
        return check_positive(f[1], p, pol) and check_positive(f[2], p, pol)
    if tag == "ex":
        return check_positive(f[2], p, pol)
    if tag == "lfp":
        if f[1] == p:
            return True
        return check_positive(f[3], p, pol)
    raise ValueError(tag)


def is_well_formed(f) -> bool:
    tag = f[0]
    if tag in ("pred", "rel", "eq"):
        return True
    if tag == "not":
        return is_well_formed(f[1])
    if tag in ("or", "and"):
        return is_well_formed(f[1]) and is_well_formed(f[2])
    if tag == "ex":
        return is_well_formed(f[2])
    if tag == "lfp":
        return check_positive(f[3], f[1], 1) and is_well_formed(f[3])
    raise ValueError(tag)


def in_add_Q(f, q_set: frozenset[str]) -> bool:
    """Exact syntactic membership test in add_Q(muFO=)."""
    if not (free_preds(f) & q_set) and not (all_preds(f) & q_set):
        return is_well_formed(f)
    tag = f[0]
    if tag == "pred":
        return f[1] in q_set
    if tag == "ex":
        return in_add_Q(f[2], q_set)
    if tag == "or":
        return in_add_Q(f[1], q_set) and in_add_Q(f[2], q_set)
    if tag == "and":
        # Check f1 in add_Q and f2 in muFO=(P \ Q) (or symmetric by commutativity)
        f1, f2 = f[1], f[2]
        c1 = in_add_Q(f1, q_set) and not (all_preds(f2) & q_set) and is_well_formed(f2)
        c2 = in_add_Q(f2, q_set) and not (all_preds(f1) & q_set) and is_well_formed(f1)
        return c1 or c2
    if tag == "lfp":
        p, _, body, _ = f[1], f[2], f[3], f[4]
        return (p not in q_set) and check_positive(body, p, 1) and in_add_Q(body, q_set | {p})
    return False


def rename_pred(f, old: str, new: str):
    tag = f[0]
    if tag == "pred": return ("pred", new if f[1] == old else f[1], f[2])
    if tag in ("rel", "eq"): return f
    if tag == "not": return ("not", rename_pred(f[1], old, new))
    if tag in ("or", "and"): return (tag, rename_pred(f[1], old, new), rename_pred(f[2], old, new))
    if tag == "ex": return ("ex", f[1], rename_pred(f[2], old, new))
    if tag == "lfp":
        if f[1] == old:
            return f
        return ("lfp", f[1], f[2], rename_pred(f[3], old, new), f[4])
    raise ValueError(tag)


def alpha_rename_bound_in_Q(f, q_set: frozenset[str], used: set[str], counter: list[int]):
    tag = f[0]
    if tag in ("pred", "rel", "eq"): return f
    if tag == "not": return ("not", alpha_rename_bound_in_Q(f[1], q_set, used, counter))
    if tag in ("or", "and"):
        return (
            tag,
            alpha_rename_bound_in_Q(f[1], q_set, used, counter),
            alpha_rename_bound_in_Q(f[2], q_set, used, counter),
        )
    if tag == "ex": return ("ex", f[1], alpha_rename_bound_in_Q(f[2], q_set, used, counter))
    if tag == "lfp":
        p, x, body, z = f[1], f[2], f[3], f[4]
        body_ren = alpha_rename_bound_in_Q(body, q_set, used, counter)
        if p in q_set:
            fresh = f"__p{counter[0]}"
            counter[0] += 1
            while fresh in used or fresh in q_set:
                fresh = f"__p{counter[0]}"
                counter[0] += 1
            used.add(fresh)
            return ("lfp", fresh, x, rename_pred(body_ren, p, fresh), z)
        return ("lfp", p, x, body_ren, z)
    raise ValueError(tag)


def subst_Q(f, q_list: tuple[str, ...], active_idx: int | None, y_var: str):
    tag = f[0]
    if tag == "pred":
        p, x = f[1], f[2]
        if p in q_list:
            if active_idx is not None and p == q_list[active_idx]:
                return Eq(x, y_var)
            return Bot()
        return f
    if tag in ("rel", "eq"): return f
    if tag == "not": return ("not", subst_Q(f[1], q_list, active_idx, y_var))
    if tag in ("or", "and"):
        return (
            tag,
            subst_Q(f[1], q_list, active_idx, y_var),
            subst_Q(f[2], q_list, active_idx, y_var),
        )
    if tag == "ex": return ("ex", f[1], subst_Q(f[2], q_list, active_idx, y_var))
    if tag == "lfp":
        assert f[1] not in q_list
        return ("lfp", f[1], f[2], subst_Q(f[3], q_list, active_idx, y_var), f[4])
    raise ValueError(tag)


def translate_add_Q(phi, q_list: tuple[str, ...]):
    q_set = frozenset(q_list)
    if not q_list:
        return phi
    used = all_preds(phi) | q_set
    phi_clean = alpha_rename_bound_in_Q(phi, q_set, used, [0])
    used_v = all_vars(phi_clean)
    y_idx = 0
    while f"__y{y_idx}" in used_v:
        y_idx += 1
    y_var = f"__y{y_idx}"
    psi_empty = subst_Q(phi_clean, q_list, None, y_var)
    res = psi_empty
    for i, qi in enumerate(q_list):
        psi_i = subst_Q(phi_clean, q_list, i, y_var)
        res = Or(res, Ex(y_var, And(Pred(qi, y_var), psi_i)))
    return res


def eval_f(f, dom: tuple[int, ...], rels: dict[str, set[tuple[int, int]]], vals: dict[str, int], env: dict[str, int]) -> bool:
    tag = f[0]
    if tag == "pred":
        return ((vals.get(f[1], 0) >> env[f[2]]) & 1) == 1
    if tag == "rel":
        return (env[f[2]], env[f[3]]) in rels.get(f[1], set())
    if tag == "eq":
        return env[f[1]] == env[f[2]]
    if tag == "not":
        return not eval_f(f[1], dom, rels, vals, env)
    if tag == "or":
        return eval_f(f[1], dom, rels, vals, env) or eval_f(f[2], dom, rels, vals, env)
    if tag == "and":
        return eval_f(f[1], dom, rels, vals, env) and eval_f(f[2], dom, rels, vals, env)
    if tag == "ex":
        x, body = f[1], f[2]
        for s in dom:
            ne = dict(env)
            ne[x] = s
            if eval_f(body, dom, rels, vals, ne):
                return True
        return False
    if tag == "lfp":
        p, x, body, z = f[1], f[2], f[3], f[4]
        cur = 0
        while True:
            nxt = 0
            nv = dict(vals)
            nv[p] = cur
            for s in dom:
                ne = dict(env)
                ne[x] = s
                if eval_f(body, dom, rels, nv, ne):
                    nxt |= 1 << s
            if nxt == cur:
                break
            cur = nxt
        return ((cur >> env[z]) & 1) == 1
    raise ValueError(tag)


def is_completely_additive(phi, q_list: tuple[str, ...], dom: tuple[int, ...], rels, vals, env) -> bool:
    full_val = eval_f(phi, dom, rels, vals, env)
    # Enumerate quasi-atoms of V(Q): empty tuple + atoms
    q_atoms: list[dict[str, int]] = [{q: 0 for q in q_list}]
    for i, qi in enumerate(q_list):
        mask = vals.get(qi, 0)
        for t in dom:
            if (mask >> t) & 1:
                qa = {q: 0 for q in q_list}
                qa[qi] = 1 << t
                q_atoms.append(qa)
    rhs = False
    for qa in q_atoms:
        nv = dict(vals)
        nv.update(qa)
        if eval_f(phi, dom, rels, nv, env):
            rhs = True
            break
    return full_val == rhs


def check_formula(label: str, phi, q_list: tuple[str, ...], expect_ca: bool, graphs, base_preds: tuple[str, ...]) -> None:
    assert is_well_formed(phi), f"{label}: phi not well-formed"
    phi_p = translate_add_Q(phi, q_list)
    assert is_well_formed(phi_p), f"{label}: phi' not well-formed"
    assert in_add_Q(phi_p, frozenset(q_list)), f"{label}: phi' not in add_Q"
    assert free_vars(phi_p) <= free_vars(phi), f"{label}: FV grew"

    all_ca = True
    all_eq = True
    checked = 0
    fv = sorted(free_vars(phi))
    for dom, rels in graphs:
        n_d = len(dom)
        q_masks = list(itertools.product(range(1 << n_d), repeat=len(q_list)))
        b_masks = list(itertools.product(range(1 << n_d), repeat=len(base_preds)))
        envs = [dict(zip(fv, tup)) for tup in itertools.product(dom, repeat=len(fv))]
        for qm in q_masks:
            for bm in b_masks:
                vals = {}
                for q, m in zip(q_list, qm):
                    vals[q] = m
                for b, m in zip(base_preds, bm):
                    vals[b] = m
                for env in envs:
                    ca = is_completely_additive(phi, q_list, dom, rels, vals, env)
                    if not ca:
                        all_ca = False
                    v1 = eval_f(phi, dom, rels, vals, env)
                    v2 = eval_f(phi_p, dom, rels, vals, env)
                    if v1 != v2:
                        all_eq = False
                    checked += 1
    assert all_ca == expect_ca, f"{label}: expect_ca={expect_ca}, got {all_ca}"
    if expect_ca:
        assert all_eq, f"{label}: phi != phi' on some model!"
    else:
        assert not all_eq, f"{label}: non-CA unexpectedly equal to phi'!"
    print(f"[PASS] {label}: in_add_Q=True, FV_ok=True, CA={all_ca}, eq={all_eq} ({checked} model/env checks)")


def main() -> None:
    ast_self_audit()
    graphs = [
        ((0, 1, 2), {"a": {(0, 1), (1, 2)}}),
        ((0, 1, 2), {"a": {(0, 1), (1, 0), (2, 1)}}),
        ((0, 1, 2), {"a": {(0, 2)}}),
        ((0, 1, 2, 3), {"a": {(0, 1), (1, 2), (2, 3), (3, 0)}}),
        ((0, 1), {"a": {(0, 1)}}),
    ]

    # 1. Reachability written horribly with forall/-> (CA in {q1}, NOT in add_{q1})
    reach_v_w = Lfp("p", "x", Or(Eq("x", "v"), Ex("z", And(Rel("a", "z", "x"), Pred("p", "z")))), "w")
    phi1 = Or(
        And(
            Ex("u", Pred("q1", "u")),
            All("v", Imp(Pred("q1", "v"), reach_v_w)),
        ),
        And(
            Ex("u1", Ex("u2", And(And(Pred("q1", "u1"), Pred("q1", "u2")), Not(Eq("u1", "u2"))))),
            Ex("v", And(Pred("q1", "v"), reach_v_w)),
        ),
    )
    assert not in_add_Q(phi1, frozenset({"q1"}))
    check_formula("1. Reachability (forall/->, Q={q1})", phi1, ("q1",), True, graphs, ())

    # 2. Two-predicate CA formula with negation & base predicate b & lfp
    phi2 = Or(
        And(Pred("b", "w"), Ex("u", And(Pred("q1", "u"), Rel("a", "u", "w")))),
        And(Not(Pred("b", "w")), Ex("u", And(Pred("q2", "u"), Lfp("p", "x", Or(Eq("x", "u"), Ex("z", And(Rel("a", "z", "x"), Pred("p", "z")))), "w")))),
    )
    # Wrap phi2 with a non-add_Q negation trick to stay CA in {q1, q2}
    phi2_ca = And(Or(phi2, Not(Or(Ex("x", Pred("q1", "x")), Not(Ex("x", Pred("q1", "x")))))), phi2)
    assert not in_add_Q(phi2_ca, frozenset({"q1", "q2"}))
    check_formula("2. Two-pred + lfp + neg (Q={q1,q2})", phi2_ca, ("q1", "q2"), True, graphs[:3], ("b",))

    # 3. Non-empty psi_empty: holds when Q = empty, using negative occurrence of q1 inside lfp
    phi3 = Lfp("p", "x", Or(And(Not(Pred("q1", "x")), Eq("x", "w")), And(Pred("q1", "x"), Eq("x", "w"))), "w")
    assert not in_add_Q(phi3, frozenset({"q1"}))
    check_formula("3. Constant-true / neg q1 in lfp (Q={q1})", phi3, ("q1",), True, graphs[:3], ())

    # 4. Shadowed bound fixpoint variable q1 in Q (tests alpha_rename_bound_in_Q!)
    phi4 = And(
        Ex("u", Pred("q2", "u")),
        Lfp("q1", "x", Or(Eq("x", "w"), Ex("z", And(Rel("a", "z", "x"), Pred("q1", "z")))), "w"),
    )
    assert not in_add_Q(phi4, frozenset({"q1", "q2"}))
    check_formula("4. Shadowed bound lfp q1 in Q={q1,q2}", phi4, ("q1", "q2"), True, graphs[:3], ())

    # 5. Variable-capture stress test: __y0 occurs both free and bound in phi
    phi5 = Or(
        And(Pred("q1", "__y0"), Rel("a", "__y0", "w")),
        Ex("__y0", And(Pred("q1", "__y0"), Rel("a", "w", "__y0"))),
    )
    check_formula("5. Capture-avoidance (__y0 free & bound)", phi5, ("q1",), True, graphs[:3], ())

    # 6. Negative control: NOT completely additive (needs both q1 and q2 nonempty)
    phi6 = And(Ex("x", Pred("q1", "x")), Ex("y", Pred("q2", "y")))
    check_formula("6. Negative control (non-CA)", phi6, ("q1", "q2"), False, graphs[:3], ())

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
