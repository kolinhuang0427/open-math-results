"""Exact zero-float verification of the core lemmas in PROOF.md for
Saillard (EPTCS 185:87-101, 2015, doi:10.4204/EPTCS.185.6).

Checks on untyped lambda-Pi terms (represented with de Bruijn indices for
exact alpha-equivalence):
  1. Lemma 1 & Corollary 1 (S-by-B and B-by-S one-step simulation) across
     beta-normal constant-headed pattern rules (including Saillard's D/fMult,
     arity-2, non-left-linear, erasing, duplicating, and Pi rules).
  2. Lemma 2 (beta-projection over ->_S) on multi-step beta reductions
     (disjoint, erasing, duplicating, and inside non-linear pattern leaves).
  3. Sharpness / boundary remark (Gamma_nonbn): verifies t_0 ->_S d (NF),
     t_0 ->_beta^2 t_2 (only t_2 ->_S t_2), and t_2 ->_B t_1 ->_B t_0 ->_B d.
"""

import ast
from collections import deque
import pathlib


def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    bad_types = frozenset({"fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion"})
    bad_mods = frozenset({"frac" + "tions", "deci" + "mal"})
    bad_names = bad_types | bad_mods | frozenset({"ev" + "al", "ex" + "ec", "comp" + "ile", "__imp" + "ort__"})
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"forbidden division op: {type(node).__name__}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_types:
            raise AssertionError(f"forbidden literal: {node.value}")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError(f"forbidden name: {node.id}")
        if isinstance(node, ast.Attribute) and node.attr in bad_names:
            raise AssertionError(f"forbidden attr: {node.attr}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in bad_mods:
                    raise AssertionError(f"forbidden import: {alias.name}")
        if isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in bad_mods:
                raise AssertionError(f"forbidden import-from: {node.module}")
            for alias in node.names:
                if alias.name in bad_names:
                    raise AssertionError(f"forbidden import-from name: {alias.name}")
    print("PASS AST_SELF_AUDIT (0 float/complex/Decimal/Fraction/Div/FloorDiv/eval/exec/compile/__import__)")


# Term constructors (tuples, exact immutable de Bruijn AST):
# ("db", i)                bound variable (de Bruijn index i >= 0)
# ("fv", name)             free/pattern variable (str)
# ("c", name)              constant (str)
# ("type",) / ("kind",)    sorts
# ("app", u, v)            application
# ("lam", A, body)         lambda abstraction (binds db 0 in body)
# ("pi", A, body)          Pi product (binds db 0 in body)
# ("pvar", name, args)     pattern variable applied to args (in rule LHS/RHS)

def DB(i):
    return ("db", i)

def FV(x):
    return ("fv", x)

def C(name):
    return ("c", name)

def APP(u, v):
    return ("app", u, v)

def LAM(A, body):
    return ("lam", A, body)

def PI(A, body):
    return ("pi", A, body)

def PVAR(name, args):
    return ("pvar", name, tuple(args))

def is_beta_normal(t):
    tag = t[0]
    if tag == "app":
        if t[1][0] == "lam":
            return False
        return is_beta_normal(t[1]) and is_beta_normal(t[2])
    if tag in ("lam", "pi"):
        return is_beta_normal(t[1]) and is_beta_normal(t[2])
    return True

def shift(t, d, cutoff=0):
    tag = t[0]
    if tag == "db":
        return DB(t[1] + d) if t[1] >= cutoff else t
    if tag in ("fv", "c", "type", "kind"):
        return t
    if tag == "app":
        return APP(shift(t[1], d, cutoff), shift(t[2], d, cutoff))
    if tag in ("lam", "pi"):
        return (tag, shift(t[1], d, cutoff), shift(t[2], d, cutoff + 1))
    raise ValueError(f"unexpected tag {tag}")

def subst_db(t, idx, val):
    tag = t[0]
    if tag == "db":
        if t[1] == idx:
            return val
        if t[1] > idx:
            return DB(t[1] - 1)
        return t
    if tag in ("fv", "c", "type", "kind"):
        return t
    if tag == "app":
        return APP(subst_db(t[1], idx, val), subst_db(t[2], idx, val))
    if tag in ("lam", "pi"):
        return (tag, subst_db(t[1], idx, val), subst_db(t[2], idx + 1, shift(val, 1)))
    raise ValueError(f"unexpected tag {tag}")

def subst_multi_db(body, args):
    # body has bound indices 0..n-1 corresponding to args[n-1]..args[0]
    # Simultaneous substitution via lifting
    n = len(args)
    def go(t, depth):
        tag = t[0]
        if tag == "db":
            i = t[1]
            if i < depth:
                return t
            j = i - depth
            if j < n:
                return shift(args[n - 1 - j], depth)
            return DB(i - n)
        if tag in ("fv", "c", "type", "kind"):
            return t
        if tag == "app":
            return APP(go(t[1], depth), go(t[2], depth))
        if tag in ("lam", "pi"):
            return (tag, go(t[1], depth), go(t[2], depth + 1))
        raise ValueError(f"unexpected tag {tag}")
    return go(body, 0)

def contains_low_db(t, k, depth=0):
    # True iff t mentions a db index in [depth, depth + k - 1]
    tag = t[0]
    if tag == "db":
        return depth <= t[1] < depth + k
    if tag in ("fv", "c", "type", "kind"):
        return False
    if tag == "app":
        return contains_low_db(t[1], k, depth) or contains_low_db(t[2], k, depth)
    if tag in ("lam", "pi"):
        return contains_low_db(t[1], k, depth) or contains_low_db(t[2], k + 0, depth + 1)
    raise ValueError(f"unexpected tag {tag}")

def beta_steps_1(t):
    res = []
    tag = t[0]
    if tag == "app":
        u, v = t[1], t[2]
        if u[0] == "lam":
            res.append(subst_db(u[2], 0, v))
        for u2 in beta_steps_1(u):
            res.append(APP(u2, v))
        for v2 in beta_steps_1(v):
            res.append(APP(u, v2))
    elif tag in ("lam", "pi"):
        A, body = t[1], t[2]
        for A2 in beta_steps_1(A):
            res.append((tag, A2, body))
        for b2 in beta_steps_1(body):
            res.append((tag, A, b2))
    return res

def beta_closure(start, max_nodes=200, max_depth=6):
    dist = {start: 0}
    q = deque([start])
    while q:
        cur = q.popleft()
        d = dist[cur]
        if d >= max_depth:
            continue
        for nxt in beta_steps_1(cur):
            if nxt not in dist:
                if len(dist) >= max_nodes:
                    return dist
                dist[nxt] = d + 1
                q.append(nxt)
    return dist

# Pattern matching for a rule (lhs, rhs, arities) where pvar("f", [db(i1),...,db(in)])
# maps f -> body (with free indices 0..n-1 representing the n bound args in order).
def invert_pattern_leaf(sub, db_indices, depth):
    # Check that all db indices strictly inside [0, depth) used by sub lie in db_indices,
    # and remap each db_index in db_indices to (n - 1 - pos) so subst_multi_db recovers sub.
    n = len(db_indices)
    assert len(set(db_indices)) == n, "pattern args must be distinct"
    pos_map = {idx: n - 1 - pos for pos, idx in enumerate(db_indices)}
    def go(t, d):
        tag = t[0]
        if tag == "db":
            i = t[1]
            if i < d:
                return t
            j = i - d
            if j < depth:
                if j not in pos_map:
                    return None
                return DB(d + pos_map[j])
            return DB(d + n + (j - depth))
        if tag in ("fv", "c", "type", "kind"):
            return t
        if tag == "app":
            u = go(t[1], d)
            if u is None:
                return None
            v = go(t[2], d)
            if v is None:
                return None
            return APP(u, v)
        if tag in ("lam", "pi"):
            A = go(t[1], d)
            if A is None:
                return None
            b = go(t[2], d + 1)
            if b is None:
                return None
            return (tag, A, b)
        return None
    return go(sub, 0)

def match_pattern(pat, term, sigma, depth=0):
    # Returns list of valid sigma dicts (actually 0 or 1 for deterministic patterns).
    tag = pat[0]
    if tag == "pvar":
        name, args = pat[1], pat[2]
        db_idxs = []
        for a in args:
            if a[0] != "db" or a[1] >= depth:
                return []
            db_idxs.append(a[1])
        body = invert_pattern_leaf(term, db_idxs, depth)
        if body is None:
            return []
        if name in sigma:
            return [sigma] if sigma[name] == body else []
        ns = dict(sigma)
        ns[name] = body
        return [ns]
    if tag in ("db", "fv", "c", "type", "kind"):
        return [sigma] if pat == term else []
    if tag == "app":
        if term[0] != "app":
            return []
        out = []
        for s1 in match_pattern(pat[1], term[1], sigma, depth):
            out.extend(match_pattern(pat[2], term[2], s1, depth))
        return out
    if tag in ("lam", "pi"):
        if term[0] != tag:
            return []
        out = []
        for s1 in match_pattern(pat[1], term[1], sigma, depth):
            out.extend(match_pattern(pat[2], term[2], s1, depth + 1))
        return out
    return []

def eval_saillard(rhs, sigma, depth=0):
    # r_S(sigma): meta-level beta-normal substitution
    tag = rhs[0]
    if tag == "pvar":
        name, args = rhs[1], rhs[2]
        eargs = [eval_saillard(a, sigma, depth) for a in args]
        body = sigma[name]
        if not eargs:
            return shift(body, depth)
        # Shift free vars above len(eargs) by depth
        n = len(eargs)
        sbody = shift(body, depth, cutoff=n)
        return subst_multi_db(sbody, eargs)
    if tag in ("db", "fv", "c", "type", "kind"):
        return rhs
    if tag == "app":
        return APP(eval_saillard(rhs[1], sigma, depth), eval_saillard(rhs[2], sigma, depth))
    if tag in ("lam", "pi"):
        return (tag, eval_saillard(rhs[1], sigma, depth), eval_saillard(rhs[2], sigma, depth + 1))
    raise ValueError(f"unexpected tag {tag}")

def eval_blanqui(rhs, sigma, ann_types, depth=0):
    # r * sigma: ordinary substitution keeping lambda wrappers (Blanqui Def 26)
    tag = rhs[0]
    if tag == "pvar":
        name, args = rhs[1], rhs[2]
        eargs = [eval_blanqui(a, sigma, ann_types, depth) for a in args]
        body = sigma[name]
        anns = ann_types[name]
        n = len(anns)
        lam = shift(body, depth, cutoff=n)
        for k in range(n - 1, -1, -1):
            lam = LAM(shift(anns[k], depth), lam)
        cur = lam
        for ea in eargs:
            cur = APP(cur, ea)
        return cur
    if tag in ("db", "fv", "c", "type", "kind"):
        return rhs
    if tag == "app":
        return APP(eval_blanqui(rhs[1], sigma, ann_types, depth), eval_blanqui(rhs[2], sigma, ann_types, depth))
    if tag in ("lam", "pi"):
        return (tag, eval_blanqui(rhs[1], sigma, ann_types, depth), eval_blanqui(rhs[2], sigma, ann_types, depth + 1))
    raise ValueError(f"unexpected tag {tag}")

def rule_steps_1(t, rules, mode, ann_map=None):
    # Returns list of (reduct, rule_name, sigma)
    res = []
    for rname, lhs, rhs, _ar in rules:
        for sigma in match_pattern(lhs, t, {}, 0):
            if mode == "S":
                res.append((eval_saillard(rhs, sigma, 0), rname, sigma))
            else:
                res.append((eval_blanqui(rhs, sigma, ann_map[rname], 0), rname, sigma))
    tag = t[0]
    if tag == "app":
        for u2, rn, sg in rule_steps_1(t[1], rules, mode, ann_map):
            res.append((APP(u2, t[2]), rn, sg))
        for v2, rn, sg in rule_steps_1(t[2], rules, mode, ann_map):
            res.append((APP(t[1], v2), rn, sg))
    elif tag in ("lam", "pi"):
        for A2, rn, sg in rule_steps_1(t[1], rules, mode, ann_map):
            res.append(((tag, A2, t[2]), rn, sg))
        for b2, rn, sg in rule_steps_1(t[2], rules, mode, ann_map):
            res.append(((tag, t[1], b2), rn, sg))
    return res

def bS_closure(start, rules, max_nodes=250, max_depth=5):
    seen = {start}
    q = deque([(start, 0)])
    while q:
        cur, d = q.popleft()
        if d >= max_depth:
            continue
        nxts = beta_steps_1(cur) + [x[0] for x in rule_steps_1(cur, rules, "S")]
        for nxt in nxts:
            if nxt not in seen:
                if len(seen) >= max_nodes:
                    return seen
                seen.add(nxt)
                q.append((nxt, d + 1))
    return seen


def main():
    R = C("R")
    Exp = C("Exp")
    D = C("D")
    fMult = C("fMult")
    h = C("h")
    g = C("g")
    k = C("k")
    a = C("a")
    b = C("b")
    d = C("d")
    p = C("p")
    id_R = LAM(R, DB(0))
    redex_id = lambda x: APP(id_R, x)
    wrap_R = lambda M: APP(LAM(R, M), DB(0))

    # --- Part 1: Beta-normal constant-headed rules (Main Theorem) ---
    rules_bn = [
        # Saillard's D / fMult rule
        ("D_exp",
         APP(D, LAM(R, APP(Exp, PVAR("f", [DB(0)])))),
         APP(APP(fMult, APP(D, LAM(R, PVAR("f", [DB(0)])))),
             LAM(R, APP(Exp, PVAR("f", [DB(0)])))),
         {"f": 1}),
        # Arity-2 rule with duplication and swap
        ("dup2",
         APP(g, LAM(R, LAM(R, PVAR("f", [DB(1), DB(0)])))),
         APP(APP(fMult, PVAR("f", [a, b])), PVAR("f", [b, a])),
         {"f": 2}),
        # Non-left-linear rule
        ("nl",
         APP(APP(p, LAM(R, PVAR("f", [DB(0)]))), LAM(R, PVAR("f", [DB(0)]))),
         APP(k, PVAR("f", [a])),
         {"f": 1}),
        # Erasing rule
        ("erase",
         APP(k, LAM(R, PVAR("f", [DB(0)]))),
         d,
         {"f": 1}),
        # Pi-product rule
        ("pirule",
         APP(g, PI(R, PVAR("f", [DB(0)]))),
         PI(R, PVAR("f", [DB(0)])),
         {"f": 1}),
    ]
    ann_map_bn = {
        "D_exp": {"f": (R,)},
        "dup2": {"f": (R, R)},
        "nl": {"f": (R,)},
        "erase": {"f": (R,)},
        "pirule": {"f": (R,)},
    }
    for rn, lhs, rhs, _ar in rules_bn:
        assert is_beta_normal(lhs), f"LHS of {rn} not beta-normal"
        assert lhs[0] == "app", f"LHS of {rn} not constant-headed"

    test_terms = [
        # Saillard's D(lam x:R. Exp ((lam y:R. y) x))
        APP(D, LAM(R, APP(Exp, APP(id_R, DB(0))))),
        # Double redex inside D
        APP(D, LAM(R, APP(Exp, APP(id_R, APP(id_R, DB(0)))))),
        # Duplicating context around D
        APP(LAM(R, APP(APP(fMult, DB(0)), DB(0))), APP(D, LAM(R, APP(Exp, APP(id_R, DB(0)))))),
        # Erasing context around D
        APP(LAM(R, d), APP(D, LAM(R, APP(Exp, APP(id_R, DB(0)))))),
        # Arity-2 with redexes
        APP(g, LAM(R, LAM(R, APP(id_R, APP(APP(fMult, DB(1)), DB(0)))))),
        # Non-left-linear with redex in both copies
        APP(APP(p, LAM(R, APP(id_R, DB(0)))), LAM(R, APP(id_R, DB(0)))),
        # Erasing rule with redex inside f
        APP(k, LAM(R, APP(id_R, DB(0)))),
        # Pi rule with redex
        APP(g, PI(R, APP(id_R, DB(0)))),
        # Nested D inside D
        APP(D, LAM(R, APP(Exp, APP(D, LAM(R, APP(Exp, DB(0))))))),
    ]

    # Check Corollary 1 (S-by-B and B-by-S) and Lemma 2 (beta-projection over ->_S)
    cor1_sb = 0
    cor1_bs = 0
    lem2_ok = 0
    for t in test_terms:
        s_steps = rule_steps_1(t, rules_bn, "S")
        b_steps = rule_steps_1(t, rules_bn, "B", ann_map_bn)
        s_set = {x[0] for x in s_steps}
        b_set = {x[0] for x in b_steps}
        # S-by-B: every s in s_set has some b in b_set with b ->_beta^* s
        for s_red in s_set:
            ok = False
            for b_red in b_set:
                if s_red in beta_closure(b_red, max_nodes=250, max_depth=6):
                    ok = True
                    break
            assert ok, f"S-by-B failed on {t} ->S {s_red}"
            cor1_sb += 1
        # B-by-S: every b in b_set has some s in s_set with b ->_beta^* s
        for b_red in b_set:
            ok = False
            bcl = beta_closure(b_red, max_nodes=250, max_depth=6)
            for s_red in s_set:
                if s_red in bcl:
                    ok = True
                    break
            assert ok, f"B-by-S failed on {t} ->B {b_red}"
            cor1_bs += 1
        # Lemma 2: for every t ->_S b and every t ->_beta^* t' (depth <= 3),
        # exists b' with t' ->_{beta S}^* b' and b ->_beta^* b'
        tcl = beta_closure(t, max_nodes=60, max_depth=3)
        for s_red in s_set:
            bcl = set(beta_closure(s_red, max_nodes=120, max_depth=4).keys())
            for t2 in tcl:
                bs_cl = bS_closure(t2, rules_bn, max_nodes=200, max_depth=4)
                assert bcl & bs_cl, f"Lemma 2 failed on t={t}, b={s_red}, t2={t2}"
                lem2_ok += 1

    print(f"PASS Main Theorem checks: S-by-B={cor1_sb}, B-by-S={cor1_bs}, Lemma2={lem2_ok}")

    # Verify Saillard p. 101 concrete example explicitly
    lhs_d = rules_bn[0][1]
    rhs_d = rules_bn[0][2]
    d_x = APP(D, LAM(R, APP(Exp, DB(0))))
    s_d = rule_steps_1(d_x, [rules_bn[0]], "S")
    b_d = rule_steps_1(d_x, [rules_bn[0]], "B", ann_map_bn)
    exp_s = APP(APP(fMult, APP(D, LAM(R, DB(0)))), LAM(R, APP(Exp, DB(0))))
    exp_b = APP(APP(fMult, APP(D, LAM(R, APP(id_R, DB(0))))), LAM(R, APP(Exp, APP(id_R, DB(0)))))
    assert len(s_d) == 1 and s_d[0][0] == exp_s
    assert len(b_d) == 1 and b_d[0][0] == exp_b
    assert exp_s in beta_closure(exp_b, max_nodes=20, max_depth=3)
    print("PASS Saillard p. 101 concrete D(lam x:R. Exp x) comparison")

    # --- Part 2: Sharpness remark (Gamma_nonbn) ---
    # W(W(x)) = (lam z:R. (lam y:R. y) z) x
    t2 = APP(h, LAM(R, DB(0)))                                       # h(lam x:R. x)
    t1 = APP(h, LAM(R, APP(LAM(R, DB(0)), DB(0))))                   # h(lam x:R. (lam z:R. z) x)
    t0 = APP(h, LAM(R, APP(LAM(R, APP(LAM(R, DB(0)), DB(0))), DB(0))))  # h(lam x:R. (lam z:R. (lam y:R. y) z) x)

    rules_nonbn = [
        ("r1", APP(h, LAM(R, PVAR("f", [DB(0)]))), APP(h, LAM(R, PVAR("f", [DB(0)]))), {"f": 1}),
        ("r2", t0, d, {}),
    ]
    ann_nonbn = {"r1": {"f": (R,)}, "r2": {}}

    # Verify beta chain t0 ->_beta t1 ->_beta t2 (and t2 is beta-NF)
    assert t1 in beta_steps_1(t0)
    assert t2 in beta_steps_1(t1)
    assert beta_steps_1(t2) == []

    # Verify under Saillard ->_S: t0 ->_S d (NF), while t2 only has t2 ->_S t2
    s_t0 = {x[0] for x in rule_steps_1(t0, rules_nonbn, "S")}
    assert d in s_t0
    assert beta_steps_1(d) == [] and rule_steps_1(d, rules_nonbn, "S") == []
    s_t2 = {x[0] for x in rule_steps_1(t2, rules_nonbn, "S")}
    assert s_t2 == {t2}
    # Full closure confirms d and t2 are unreachable from each other under ->_{beta S}
    assert d not in bS_closure(t2, rules_nonbn, max_nodes=50, max_depth=6)
    print("PASS Gamma_nonbn: CR(->_{beta S}) = FALSE (d <-_S t0 ->_beta^2 t2, d and t2 unjoinable)")

    # Verify under Blanqui ->_B: t2 ->_B t1 ->_B t0 ->_B d!
    b_t2 = {x[0] for x in rule_steps_1(t2, rules_nonbn, "B", ann_nonbn)}
    b_t1 = {x[0] for x in rule_steps_1(t1, rules_nonbn, "B", ann_nonbn)}
    b_t0 = {x[0] for x in rule_steps_1(t0, rules_nonbn, "B", ann_nonbn)}
    assert t1 in b_t2, f"expected t1 in b_t2, got {b_t2}"
    assert t0 in b_t1, f"expected t0 in b_t1, got {b_t1}"
    assert d in b_t0, f"expected d in b_t0, got {b_t0}"
    print("PASS Gamma_nonbn: t2 ->_B t1 ->_B t0 ->_B d (closing the non-beta-normal fork)")
    ast_self_audit()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
