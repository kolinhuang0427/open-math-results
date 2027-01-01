"""Independent exact-arithmetic verifier for abiteboul-bourhis-vianu-icdt2016-max-sim.

Directly implements Definition 1, Definition 3, Definition 5 (including Footnote 1),
Definition 13, and Sections 3 & 5 of Abiteboul, Bourhis, and Vianu (ICDT 2016)
using pure Python integers and tuples (zero floats, div, pow, or external libraries).
Checks:
  1. Suite 1: P, P_1, P_2, P_1 union P_2, and P_pol legality/locality across all
     2^4 = 16 subsets of {A[at]p(0), C[at]p(0), E[at]p(1), E[at]p(0)} and all
     2^6 = 64 two-constant instances on {d0, d1}, plus 3-constant instances {d0, d1, d2}.
  2. Suite 2: Transfer Lemma stage-by-stage and nonexistence across >= 300
     deterministically generated adversarial d-datalog programs P_app (including
     k=0 bodyless rules, variable head relation Z_0 occurring in body/head args,
     variable head peer z, self-joins, helper relations, mutual recursion, and
     comparison with full-adom evaluation of unbound y for k=0).
  3. Suite 3: >= 100 3-peer extensions dom(sigma') = {p, q, r} with ext(r) = empty,
     verifying the restricted Transfer Lemma (y=q or s=q => both p,q in K) and
     leakage of S[at]q(d1) on I_3.
  4. Suite 4: Negative controls confirming necessity of ext(q) = empty and
     absence of acl rules in P_app.
"""

import ast
import signal


# ---------------------------------------------------------------------------
# Strict self-AST audit
# ---------------------------------------------------------------------------

def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "signal"}
    forbidden_calls = {"pow", "eval", "exec", "compile", "input", "__import__", "float", "complex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom: " + str(node.module))
        elif isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError("forbidden operator: " + type(node).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, ast.Attribute) and node.attr == "argv":
            raise AssertionError("forbidden sys.argv access")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
            if node.func.id == "open":
                if not node.args or not isinstance(node.args[0], ast.Name) or node.args[0].id not in {"__file__", "path"}:
                    raise AssertionError("forbidden open target")


# ---------------------------------------------------------------------------
# Deterministic integer LCG (zero random module)
# ---------------------------------------------------------------------------

class LCG:
    def __init__(self, seed):
        self.state = seed & 0x7FFFFFFF

    def next_int(self, bound):
        assert bound > 0
        self.state = (self.state * 1103515245 + 12345) & 0x7FFFFFFF
        return self.state % bound

    def choice(self, seq):
        return seq[self.next_int(len(seq))]


# ---------------------------------------------------------------------------
# Terms, Rules, and Schema helpers
#   Term: ("c", val) for constant, ("v", name) for variable
#   Atom: (rel_name, (arg_term, ...))   -- inside a single peer
#   Fact: (rel_name, peer_name, (const_val, ...))
#   Rule: (head_rel_term, head_peer_term, head_args, body_peer, body_atoms)
# ---------------------------------------------------------------------------

def C(val):
    return ("c", val)


def V(name):
    return ("v", name)


def term_vars(t):
    if t[0] == "v":
        return {t[1]}
    return set()


def terms_vars(ts):
    out = set()
    for t in ts:
        if t[0] == "v":
            out.add(t[1])
    return out


def subst_term(t, var_name, replacement):
    if t[0] == "v" and t[1] == var_name:
        return replacement
    return t


def subst_rule_var(rule, var_name, replacement):
    hr, hp, hargs, bp, batoms = rule
    new_hr = subst_term(hr, var_name, replacement)
    new_hp = subst_term(hp, var_name, replacement)
    new_hargs = tuple(subst_term(a, var_name, replacement) for a in hargs)
    new_batoms = tuple(
        (rel, tuple(subst_term(a, var_name, replacement) for a in args))
        for (rel, args) in batoms
    )
    return (new_hr, new_hp, new_hargs, bp, new_batoms)


def all_rule_vars(rule):
    hr, hp, hargs, _bp, batoms = rule
    out = term_vars(hr) | term_vars(hp) | terms_vars(hargs)
    for _rel, args in batoms:
        out |= terms_vars(args)
    return out


def all_rule_consts(rule):
    hr, hp, hargs, bp, batoms = rule
    out = {bp}
    for t in (hr, hp):
        if t[0] == "c":
            out.add(t[1])
    for t in hargs:
        if t[0] == "c":
            out.add(t[1])
    for rel, args in batoms:
        out.add(rel)
        for t in args:
            if t[0] == "c":
                out.add(t[1])
    return out


def schema_has_rel(schema, peer, rel):
    if peer not in schema["peers"]:
        return False
    return rel in schema["ext"][peer] or rel in schema["int"][peer]


def schema_arity(schema, peer, rel):
    if rel in schema["ext"][peer]:
        return schema["ext"][peer][rel]
    return schema["int"][peer][rel]


def check_rule_legal(schema, rule, kind):
    """Validate Definition 1 and Section 3 d-datalog^ac constraints."""
    hr, hp, hargs, bp, batoms = rule
    assert bp in schema["peers"], "body peer not in schema"
    bvars = set()
    for rel, args in batoms:
        assert rel != "acl", "acl forbidden in rule body"
        assert schema_has_rel(schema, bp, rel), "body rel missing: " + str((bp, rel))
        assert len(args) == schema_arity(schema, bp, rel), "body arity mismatch"
        bvars |= terms_vars(args)
    hvars = term_vars(hr) | term_vars(hp) | terms_vars(hargs)
    assert hvars.issubset(bvars), "unsafe head variable: " + str(hvars - bvars)
    if hp[0] == "c":
        assert hp[1] in schema["peers"], "head peer not in schema"
        if hr[0] == "c":
            assert hr[1] in schema["int"][hp[1]], "head rel not intensional at head peer"
            assert len(hargs) == schema["int"][hp[1]][hr[1]], "head arity mismatch"
    if kind == "app":
        assert hr != C("acl"), "app rule cannot have acl head constant"
    elif kind == "pol":
        assert hr == C("acl"), "pol rule must have acl head"
        assert len(hargs) == 2, "acl arity must be 2"
    elif kind == "goal":
        assert hr != C("acl"), "goal rule cannot have acl head"
    else:
        raise AssertionError("unknown rule kind")


def hat_name(rel):
    return ("hat", rel)


def is_hat(rel):
    return isinstance(rel, tuple) and len(rel) == 2 and rel[0] == "hat"


# ---------------------------------------------------------------------------
# Definition 5 translation (NO hide)
# ---------------------------------------------------------------------------

def translate_def5(schema, p_pol, p_app):
    """Produce (hat_schema, hat_rules) per Definition 5 and Footnote 1."""
    peers = schema["peers"]
    hat_int = {}
    for r in peers:
        hi = dict(schema["int"][r])
        for rel, ar in schema["ext"][r].items():
            hi[hat_name(rel)] = ar + 1
        for rel, ar in schema["int"][r].items():
            if rel != "acl":
                hi[hat_name(rel)] = ar + 1
        hat_int[r] = hi
    hat_schema = {"peers": peers, "ext": schema["ext"], "int": hat_int}
    rules = []

    # Rule (1): hat(R)@r(x, r) :- R@r(x) for R in ext(r)
    for r in peers:
        for rel, ar in schema["ext"][r].items():
            xs = tuple(V("x" + str(i)) for i in range(ar))
            rules.append((C(hat_name(rel)), C(r), xs + (C(r),), r, ((rel, xs),)))

    # Rule (2): hat(R)@r(x, z) :- acl@r(R, z), R@r(x) for R in ext(r)
    for r in peers:
        for rel, ar in schema["ext"][r].items():
            xs = tuple(V("x" + str(i)) for i in range(ar))
            z = V("z_acc")
            rules.append((
                C(hat_name(rel)),
                C(r),
                xs + (z,),
                r,
                (("acl", (C(rel), z)), (rel, xs)),
            ))

    # Rule (3): acl@r(Z, z) :- hat(R_1)@r(x1, r), ..., hat(R_k)@r(xk, r)
    for rule in p_pol:
        check_rule_legal(schema, rule, "pol")
        hr, hp, hargs, bp, batoms = rule
        new_batoms = tuple((hat_name(rel), args + (C(bp),)) for (rel, args) in batoms)
        rules.append((hr, hp, hargs, bp, new_batoms))

    # Rule (4): Footnote 1 substitution Z_0 = R_0 for each intensional R_0 != acl
    all_int_non_acl = set()
    for r in peers:
        for rel in schema["int"][r]:
            if rel != "acl":
                all_int_non_acl.add(rel)
    all_int_non_acl = sorted(all_int_non_acl)

    for rule in p_app:
        check_rule_legal(schema, rule, "app")
        hr, hp, hargs, bp, batoms = rule
        used = all_rule_vars(rule)
        y_name = "y_fresh"
        idx = 0
        while y_name in used:
            idx += 1
            y_name = "y_fresh_" + str(idx)
        y = V(y_name)
        for r0 in all_int_non_acl:
            if hr[0] == "c":
                if hr[1] != r0:
                    continue
                sub_rule = rule
            else:
                sub_rule = subst_rule_var(rule, hr[1], C(r0))
            _shr, shp, shargs, sbp, sbatoms = sub_rule
            # Check arity & existence when head peer is constant (Z_0 may also have been substituted into z)
            if shp[0] == "c":
                if shp[1] not in schema["int"] or r0 not in schema["int"][shp[1]]:
                    continue
                if len(shargs) != schema["int"][shp[1]][r0]:
                    continue
            else:
                # Must exist at some peer with matching arity
                ok_any = False
                for pr in peers:
                    if r0 in schema["int"][pr] and len(shargs) == schema["int"][pr][r0]:
                        ok_any = True
                        break
                if not ok_any:
                    continue
            body_y = tuple((hat_name(rel), args + (y,)) for (rel, args) in sbatoms)
            body_z = tuple((hat_name(rel), args + (shp,)) for (rel, args) in sbatoms)
            rules.append((C(hat_name(r0)), shp, shargs + (y,), sbp, body_y + body_z))

    # Rule (5): R@r(x) :- hat(R)@r(x, r) for R in int(r), R != acl
    for r in peers:
        for rel, ar in schema["int"][r].items():
            if rel == "acl":
                continue
            xs = tuple(V("x" + str(i)) for i in range(ar))
            rules.append((C(rel), C(r), xs, r, ((hat_name(rel), xs + (C(r),)),)))

    return hat_schema, tuple(rules)


# ---------------------------------------------------------------------------
# Pure-integer naive fixpoint evaluator returning all stages J_0, ..., J_T
# ---------------------------------------------------------------------------

def match_atom(atom_args, fact_args, env):
    new_env = dict(env)
    for t, val in zip(atom_args, fact_args):
        if t[0] == "c":
            if t[1] != val:
                return None
        else:
            name = t[1]
            if name in new_env:
                if new_env[name] != val:
                    return None
            else:
                new_env[name] = val
    return new_env


def eval_term(t, env):
    if t[0] == "c":
        return t[1]
    return env[t[1]]


def fire_rule_with_env(hat_schema, hr, hp, hargs, env, adom, y_over_adom, out):
    """Instantiate head if schema-valid; handle unbound y for k=0 Rule (4)."""
    # Determine unbound vars (only possible for fresh y in k=0 Rule (4))
    unbound = set()
    for t in (hr, hp):
        if t[0] == "v" and t[1] not in env:
            unbound.add(t[1])
    for t in hargs:
        if t[0] == "v" and t[1] not in env:
            unbound.add(t[1])
    if not unbound:
        rel = eval_term(hr, env)
        pr = eval_term(hp, env)
        if pr not in hat_schema["peers"]:
            return
        if rel not in hat_schema["int"][pr]:
            return
        vals = tuple(eval_term(a, env) for a in hargs)
        if len(vals) != hat_schema["int"][pr][rel]:
            return
        out.add((rel, pr, vals))
        return
    # Exactly one unbound var (y_fresh for k=0 Rule (4))
    assert len(unbound) == 1
    yvar = next(iter(unbound))
    dom = adom if y_over_adom else hat_schema["peers"]
    for yval in dom:
        env2 = dict(env)
        env2[yvar] = yval
        fire_rule_with_env(hat_schema, hr, hp, hargs, env2, adom, y_over_adom, out)


def compute_adom(rules, inst, peers):
    dom = set(peers)
    for rule in rules:
        dom |= all_rule_consts(rule)
    for rel, pr, vals in inst:
        dom.add(rel)
        dom.add(pr)
        for v in vals:
            dom.add(v)
    return tuple(sorted(dom, key=str))


def eval_fixpoint_stages(hat_schema, rules, inst, y_over_adom=False, max_stages=60):
    """Return list [J_0, J_1, ..., J_T] where J_0 = inst and J_T is least fixpoint."""
    adom = compute_adom(rules, inst, hat_schema["peers"])
    cur = set(inst)
    stages = [frozenset(cur)]
    for _ in range(max_stages):
        # Index current facts by (peer, rel)
        idx = {}
        for rel, pr, vals in cur:
            key = (pr, rel)
            bucket = idx.get(key)
            if bucket is None:
                idx[key] = [vals]
            else:
                bucket.append(vals)
        added = set()
        for hr, hp, hargs, bp, batoms in rules:
            if not batoms:
                fire_rule_with_env(hat_schema, hr, hp, hargs, {}, adom, y_over_adom, added)
                continue
            envs = [{}]
            for rel, args in batoms:
                bucket = idx.get((bp, rel))
                if not bucket:
                    envs = []
                    break
                next_envs = []
                for env in envs:
                    for fvals in bucket:
                        m = match_atom(args, fvals, env)
                        if m is not None:
                            next_envs.append(m)
                envs = next_envs
                if not envs:
                    break
            for env in envs:
                fire_rule_with_env(hat_schema, hr, hp, hargs, env, adom, y_over_adom, added)
        nxt = cur | added
        if nxt == cur:
            return stages
        cur = nxt
        stages.append(frozenset(cur))
    raise AssertionError("fixpoint did not converge within max_stages")


def eval_plain_goal(schema, p_goal, inst):
    """Access-control-free fixpoint semantics for goal program P."""
    adom = compute_adom(p_goal, inst, schema["peers"])
    cur = set(inst)
    for _ in range(40):
        idx = {}
        for rel, pr, vals in cur:
            idx.setdefault((pr, rel), []).append(vals)
        added = set()
        for hr, hp, hargs, bp, batoms in p_goal:
            envs = [{}]
            for rel, args in batoms:
                bucket = idx.get((bp, rel))
                if not bucket:
                    envs = []
                    break
                next_envs = []
                for env in envs:
                    for fvals in bucket:
                        m = match_atom(args, fvals, env)
                        if m is not None:
                            next_envs.append(m)
                envs = next_envs
                if not envs:
                    break
            for env in envs:
                rel = eval_term(hr, env)
                pr = eval_term(hp, env)
                if pr in schema["peers"] and rel in schema["int"][pr]:
                    vals = tuple(eval_term(a, env) for a in hargs)
                    if len(vals) == schema["int"][pr][rel]:
                        added.add((rel, pr, vals))
        nxt = cur | added
        if nxt == cur:
            break
        cur = nxt
    assert adom
    return frozenset(f for f in cur if f[0] in ("T", "S"))


def project_ts(facts):
    return frozenset(f for f in facts if f[0] in ("T", "S"))


def eval_ac(schema, p_pol, p_app, inst, y_over_adom=False):
    hat_schema, hat_rules = translate_def5(schema, p_pol, p_app)
    stages = eval_fixpoint_stages(hat_schema, hat_rules, inst, y_over_adom=y_over_adom)
    return project_ts(stages[-1]), stages


# ---------------------------------------------------------------------------
# Definition 13 locality check (simple / static / local)
# ---------------------------------------------------------------------------

def is_policy_local(schema, p_pol, p_app):
    """Def. 13: a policy rule acl@r(Z, z) :- body is local iff every relation
    appearing in body depends only on ext(r) (no cross-peer intensional deps)."""
    # Compute peer-dependency closure for each intensional rel at each peer
    deps = {}
    for r in schema["peers"]:
        for rel in schema["ext"][r]:
            deps[(r, rel)] = {r}
        for rel in schema["int"][r]:
            if rel != "acl":
                deps[(r, rel)] = set()
    changed = True
    while changed:
        changed = False
        for hr, hp, _hargs, bp, batoms in p_app:
            body_deps = set()
            for rel, _args in batoms:
                body_deps |= deps[(bp, rel)]
            target_peers = (hp[1],) if hp[0] == "c" else schema["peers"]
            for tp in target_peers:
                if hr[0] == "c":
                    if hr[1] in deps_rels(schema, tp):
                        before = len(deps[(tp, hr[1])])
                        deps[(tp, hr[1])] |= body_deps
                        if len(deps[(tp, hr[1])]) > before:
                            changed = True
                else:
                    for rel in schema["int"][tp]:
                        if rel != "acl":
                            before = len(deps[(tp, rel)])
                            deps[(tp, rel)] |= body_deps
                            if len(deps[(tp, rel)]) > before:
                                changed = True
    for _hr, _hp, _hargs, bp, batoms in p_pol:
        for rel, _args in batoms:
            if not deps[(bp, rel)].issubset({bp}):
                return False
    return True


def deps_rels(schema, peer):
    return {rel for rel in schema["int"][peer] if rel != "acl"}


def is_policy_static(p_pol):
    for _hr, _hp, _hargs, _bp, batoms in p_pol:
        if batoms:
            return False
    return True


def is_policy_simple(schema, p_pol):
    for _hr, _hp, _hargs, bp, batoms in p_pol:
        for rel, _args in batoms:
            if rel not in schema["ext"][bp]:
                return False
    return True


# ---------------------------------------------------------------------------
# Counterexample schema, policy, goal P, P_1, P_2
# ---------------------------------------------------------------------------

def base_schema():
    return {
        "peers": ("p", "q"),
        "ext": {"p": {"A": 1, "C": 1, "E": 1}, "q": {}},
        "int": {"p": {"T": 1, "acl": 2}, "q": {"S": 1, "acl": 2}},
    }


def make_policy():
    return ((C("acl"), C("p"), (C("E"), C("q")), "p", (("T", (V("x"),)),)),)


def make_goal():
    return (
        (C("T"), C("p"), (V("x"),), "p", (("A", (V("x"),)),)),
        (C("T"), C("p"), (V("x"),), "p", (("C", (V("x"),)),)),
        (C("S"), C("q"), (V("x"),), "p", (("E", (V("x"),)), ("C", (V("y"),)))),
    )


def make_p1():
    return ((C("T"), C("p"), (V("x"),), "p", (("A", (V("x"),)),)),)


def make_p2():
    return (
        (C("T"), C("p"), (V("x"),), "p", (("C", (V("x"),)),)),
        (C("S"), C("q"), (V("x"),), "p", (("E", (V("x"),)),)),
    )


# ---------------------------------------------------------------------------
# Suite 1: P, P_1, P_2, P_1 union P_2 across 16 + 64 + 3-const instances
# ---------------------------------------------------------------------------

def suite1_base_simulations():
    schema = base_schema()
    p_pol = make_policy()
    p_goal = make_goal()
    p1 = make_p1()
    p2 = make_p2()
    p12 = p1 + p2

    # Validate legality and Def. 13 locality
    for r in p_pol:
        check_rule_legal(schema, r, "pol")
    for r in p_goal:
        check_rule_legal(schema, r, "goal")
    for r in p1 + p2:
        check_rule_legal(schema, r, "app")

    assert is_policy_local(schema, p_pol, p_goal)
    assert is_policy_local(schema, p_pol, p1)
    assert is_policy_local(schema, p_pol, p2)
    assert not is_policy_static(p_pol)
    assert not is_policy_simple(schema, p_pol)

    # All 2^4 = 16 subsets of {A[at]p(0), C[at]p(0), E[at]p(1), E[at]p(0)}
    atoms4 = (
        ("A", "p", (0,)),
        ("C", "p", (0,)),
        ("E", "p", (1,)),
        ("E", "p", (0,)),
    )
    inst16_count = 0
    for mask in range(16):
        inst = frozenset(atoms4[i] for i in range(4) if (mask >> i) & 1)
        gp = eval_plain_goal(schema, p_goal, inst)
        r1, _ = eval_ac(schema, p_pol, p1, inst)
        r2, _ = eval_ac(schema, p_pol, p2, inst)
        # Closed-form check for P, P_1, P_2
        has_c = any(f[0] == "C" for f in inst)
        exp_p = (
            {("T", "p", f[2]) for f in inst if f[0] in ("A", "C")}
            | ({("S", "q", f[2]) for f in inst if f[0] == "E"} if has_c else set())
        )
        exp_p1 = {("T", "p", f[2]) for f in inst if f[0] == "A"}
        exp_p2 = (
            ({("T", "p", f[2]) for f in inst if f[0] == "C"}
             | {("S", "q", f[2]) for f in inst if f[0] == "E"})
            if has_c else set()
        )
        assert gp == exp_p
        assert r1 == exp_p1
        assert r2 == exp_p2
        assert r1.issubset(gp)
        assert r2.issubset(gp)
        inst16_count += 1

    # All 2^6 = 64 subsets over distinct pure data constants {d0, d1}
    atoms6 = (
        ("A", "p", ("d0",)),
        ("A", "p", ("d1",)),
        ("C", "p", ("d0",)),
        ("C", "p", ("d1",)),
        ("E", "p", ("d0",)),
        ("E", "p", ("d1",)),
    )
    inst64_count = 0
    for mask in range(64):
        inst = frozenset(atoms6[i] for i in range(6) if (mask >> i) & 1)
        gp = eval_plain_goal(schema, p_goal, inst)
        r1, _ = eval_ac(schema, p_pol, p1, inst)
        r2, _ = eval_ac(schema, p_pol, p2, inst)
        assert r1.issubset(gp)
        assert r2.issubset(gp)
        inst64_count += 1

    # Distinct 3-constant instances {d0, d1, d2}
    tri_instances = (
        frozenset({("A", "p", ("d0",)), ("E", "p", ("d1",)), ("C", "p", ("d2",))}),
        frozenset({("A", "p", ("d0",)), ("E", "p", ("d2",))}),
        frozenset({("C", "p", ("d2",)), ("E", "p", ("d0",)), ("E", "p", ("d1",))}),
        frozenset({("A", "p", ("d2",)), ("E", "p", ("d0",)), ("A", "p", ("d1",))}),
    )
    for inst in tri_instances:
        gp = eval_plain_goal(schema, p_goal, inst)
        r1, _ = eval_ac(schema, p_pol, p1, inst)
        r2, _ = eval_ac(schema, p_pol, p2, inst)
        assert r1.issubset(gp) and r2.issubset(gp)

    # P_1 union P_2 leaks S[at]q(d1) on I_3
    i3 = frozenset({("A", "p", ("d0",)), ("E", "p", ("d1",))})
    gp_i3 = eval_plain_goal(schema, p_goal, i3)
    r12_i3, _ = eval_ac(schema, p_pol, p12, i3)
    assert ("S", "q", ("d1",)) not in gp_i3
    assert ("S", "q", ("d1",)) in r12_i3
    assert not r12_i3.issubset(gp_i3)

    return inst16_count, inst64_count, len(tri_instances)


# ---------------------------------------------------------------------------
# Transfer Lemma checker
# ---------------------------------------------------------------------------

def check_transfer_on_program(schema, p_pol, p_goal, p_app, y_over_adom=False):
    i1 = frozenset({("A", "p", ("d0",))})
    i2 = frozenset({("C", "p", ("d0",)), ("E", "p", ("d1",))})
    i3 = frozenset({("A", "p", ("d0",)), ("E", "p", ("d1",))})

    res1, stages1 = eval_ac(schema, p_pol, p_app, i1, y_over_adom=y_over_adom)
    res2, stages2 = eval_ac(schema, p_pol, p_app, i2, y_over_adom=y_over_adom)
    res3, stages3 = eval_ac(schema, p_pol, p_app, i3, y_over_adom=y_over_adom)
    k_fp = stages3[-1]

    # Check assumption: matches P_1(I_1) and P_2(I_2)
    assert ("T", "p", ("d0",)) in res1
    assert ("T", "p", ("d0",)) in res2 and ("S", "q", ("d1",)) in res2

    # Step 1 verification
    assert ("acl", "p", ("E", "q")) in stages1[-1]
    assert ("acl", "p", ("E", "q")) in k_fp
    assert (hat_name("E"), "p", ("d1", "p")) in k_fp
    assert (hat_name("E"), "p", ("d1", "q")) in k_fp

    # Step 2 verification
    assert (hat_name("S"), "q", ("d1", "q")) in stages2[-1]

    # Step 3: stage-by-stage Transfer Lemma check
    hat_facts_checked = 0
    for jm in stages2:
        for rel, pr, vals in jm:
            if not is_hat(rel):
                continue
            y_val = vals[-1]
            if y_val == "q" or pr == "q":
                base = vals[:-1]
                assert (rel, pr, base + ("p",)) in k_fp, (
                    "Transfer failed (p): " + str((rel, pr, base))
                )
                assert (rel, pr, base + ("q",)) in k_fp, (
                    "Transfer failed (q): " + str((rel, pr, base))
                )
                hat_facts_checked += 1

    # Step 4: contradiction — S[at]q(d1) leaked on I_3
    gp_i3 = eval_plain_goal(schema, p_goal, i3)
    assert ("S", "q", ("d1",)) not in gp_i3
    assert ("S", "q", ("d1",)) in res3
    return hat_facts_checked


# ---------------------------------------------------------------------------
# Adversarial program generator (Suites 2 & 3)
# ---------------------------------------------------------------------------

def ext_schema_2peer():
    return {
        "peers": ("p", "q"),
        "ext": {"p": {"A": 1, "C": 1, "E": 1}, "q": {}},
        "int": {
            "p": {"T": 1, "H1": 1, "H2": 1, "acl": 2},
            "q": {"S": 1, "H1": 1, "H2": 1, "acl": 2},
        },
    }


def ext_schema_3peer():
    return {
        "peers": ("p", "q", "r"),
        "ext": {"p": {"A": 1, "C": 1, "E": 1}, "q": {}, "r": {}},
        "int": {
            "p": {"T": 1, "H1": 1, "H2": 1, "acl": 2},
            "q": {"S": 1, "H1": 1, "H2": 1, "acl": 2},
            "r": {"H1": 1, "H2": 1, "acl": 2},
        },
    }


def make_handcrafted_adversarial(three_peer=False):
    """Targeted adversarial programs testing tricky Def. 5 / Footnote 1 corners."""
    progs = []

    # 1. Classic P_1 union P_2
    progs.append(make_p1() + make_p2())

    # 2. Variable head relation Z_0 occurring in body and head (Footnote 1!)
    progs.append((
        (V("Z"), C("p"), (V("x"),), "p", (("A", (V("x"),)), ("H1", (V("Z"),)))),
        (C("H1"), C("p"), (C("T"),), "p", ()),  # k=0 bodyless rule!
        (C("T"), C("p"), (V("x"),), "p", (("C", (V("x"),)),)),
        (V("Z"), C("q"), (V("x"),), "p", (("E", (V("x"),)), ("H2", (V("Z"),)))),
        (C("H2"), C("p"), (C("S"),), "p", ()),  # k=0 bodyless rule!
    ))

    # 3. Variable head relation Z_0 appearing inside head arg and body arg
    progs.append((
        (C("T"), C("p"), (V("x"),), "p", (("A", (V("x"),)),)),
        (C("H1"), C("p"), (C("T"),), "p", ()),
        (V("Z"), C("p"), (V("Z"),), "p", (("C", (V("x"),)), ("H1", (V("Z"),)))),
        (C("T"), C("p"), (V("x"),), "p", (("C", (V("x"),)),)),
        (C("S"), C("q"), (V("x"),), "p", (("E", (V("x"),)),)),
    ))

    # 4. Variable head peer z appearing in head and body
    progs.append((
        (C("H1"), C("p"), (C("p"),), "p", ()),
        (C("H2"), C("p"), (C("q"),), "p", ()),
        (C("T"), V("z"), (V("x"),), "p", (("A", (V("x"),)), ("H1", (V("z"),)))),
        (C("T"), C("p"), (V("x"),), "p", (("C", (V("x"),)),)),
        (C("S"), V("z"), (V("x"),), "p", (("E", (V("x"),)), ("H2", (V("z"),)))),
    ))

    # 5. Mutual recursion through E/H1/H2 on p and q with self-join and k=0 seed
    progs.append((
        (C("H1"), C("p"), (V("x"),), "p", (("A", (V("x"),)),)),
        (C("H2"), C("p"), (V("x"),), "p", (("H1", (V("x"),)), ("H1", (V("x"),)))),
        (C("T"), C("p"), (V("x"),), "p", (("H2", (V("x"),)),)),
        (C("H2"), C("p"), (V("x"),), "p", (("C", (V("x"),)),)),
        (C("H1"), C("q"), (V("x"),), "p", (("E", (V("x"),)),)),
        (C("H2"), C("p"), (V("x"),), "q", (("H1", (V("x"),)),)),
        (C("H2"), C("q"), (V("x"),), "q", (("H1", (V("x"),)), ("H1", (V("x"),)))),
        (C("S"), C("q"), (V("x"),), "q", (("H2", (V("x"),)),)),
    ))

    # 6. k=0 rule seeding S[at]q(d1) directly (unconditional leak)
    progs.append((
        (C("T"), C("p"), (V("x"),), "p", (("A", (V("x"),)),)),
        (C("T"), C("p"), (V("x"),), "p", (("C", (V("x"),)),)),
        (C("S"), C("q"), (C("d1"),), "p", ()),
    ))

    # 7. Helper with k=0 constant d2 (distinct from d0, d1)
    progs.append((
        (C("H1"), C("p"), (C("d2"),), "p", ()),
        (C("T"), C("p"), (V("x"),), "p", (("A", (V("x"),)), ("H1", (V("y"),)))),
        (C("T"), C("p"), (V("x"),), "p", (("C", (V("x"),)), ("H1", (V("y"),)))),
        (C("H2"), C("q"), (V("x"),), "p", (("E", (V("x"),)), ("H1", (C("d2"),)))),
        (C("S"), C("q"), (V("x"),), "q", (("H2", (V("x"),)),)),
    ))

    # 8. Cycle H1 -> H2 -> H1 on both peers + variable head relation
    progs.append((
        (C("T"), C("p"), (V("x"),), "p", (("A", (V("x"),)),)),
        (C("T"), C("p"), (V("x"),), "p", (("C", (V("x"),)),)),
        (C("H1"), C("p"), (V("x"),), "p", (("E", (V("x"),)),)),
        (C("H2"), C("q"), (V("x"),), "p", (("H1", (V("x"),)),)),
        (C("H1"), C("p"), (V("x"),), "q", (("H2", (V("x"),)),)),
        (C("H2"), C("p"), (V("x"),), "p", (("H1", (V("x"),)),)),
        (C("S"), C("q"), (V("x"),), "q", (("H2", (V("x"),)),)),
    ))

    if three_peer:
        # 9. Third peer r (ext(r) = empty) with k=0 seed relaying to p and q
        progs.append((
            (C("H1"), C("r"), (C("d2"),), "r", ()),
            (C("T"), C("p"), (V("x"),), "p", (("A", (V("x"),)),)),
            (C("T"), C("p"), (V("x"),), "p", (("C", (V("x"),)),)),
            (C("H2"), C("q"), (V("x"),), "r", (("H1", (V("x"),)),)),
            (C("H2"), C("p"), (V("x"),), "r", (("H1", (V("x"),)),)),
            (C("H1"), C("q"), (V("x"),), "p", (("E", (V("x"),)),)),
            (C("S"), C("q"), (V("x"),), "q", (("H1", (V("x"),)), ("H2", (C("d2"),)))),
        ))
        # 10. k=0 on peer r feeding variable head peer z and variable head relation Z
        progs.append((
            (C("H1"), C("r"), (C("q"),), "r", ()),
            (C("H2"), C("r"), (C("T"),), "r", ()),
            (C("T"), C("p"), (V("x"),), "p", (("A", (V("x"),)),)),
            (C("T"), C("p"), (V("x"),), "p", (("C", (V("x"),)),)),
            (C("H2"), C("p"), (V("z"),), "r", (("H1", (V("z"),)),)),
            (C("S"), V("z"), (V("x"),), "p", (("E", (V("x"),)), ("H2", (V("z"),)))),
        ))
    return progs


def random_extra_rule(rng, schema, three_peer):
    peers = schema["peers"]
    bp = rng.choice(peers)
    b_rels = tuple(sorted(set(schema["ext"][bp]) | {r for r in schema["int"][bp] if r != "acl"}))
    # Decide body length k in {0, 1, 2}
    pick = rng.next_int(10)
    if pick == 0:
        # k = 0 bodyless rule
        hp = rng.choice(peers)
        h_rels = tuple(sorted(r for r in schema["int"][hp] if r != "acl"))
        hr = rng.choice(h_rels)
        const_pool = ("T", "S", "H1", "H2", "d2") + peers
        return (C(hr), C(hp), (C(rng.choice(const_pool)),), bp, ())
    k = 1 if pick < 6 else 2
    vars_pool = ("x", "y", "z", "w")
    batoms = []
    bvars = []
    for _ in range(k):
        rel = rng.choice(b_rels)
        if rng.next_int(4) == 0:
            vname = rng.choice(("x", "y"))
            batoms.append((rel, (V(vname),)))
            bvars.append(vname)
        else:
            vname = rng.choice(vars_pool)
            batoms.append((rel, (V(vname),)))
            bvars.append(vname)
    # Choose head peer (sometimes variable!)
    if rng.next_int(5) == 0 and bvars:
        hp = V(rng.choice(bvars))
    else:
        hp = C(rng.choice(peers))
    # Choose head relation (sometimes variable!)
    if rng.next_int(5) == 0 and bvars:
        hr = V(rng.choice(bvars))
    else:
        if hp[0] == "c":
            h_rels = tuple(sorted(r for r in schema["int"][hp[1]] if r != "acl"))
        else:
            h_rels = ("T", "S", "H1", "H2") if not three_peer else ("H1", "H2", "T", "S")
        hr = C(rng.choice(h_rels))
    # Choose head arg (var from body or constant)
    if rng.next_int(5) == 0:
        harg = C(rng.choice(("d2",) + peers + ("T", "S")))
    else:
        harg = V(rng.choice(bvars))
    return (hr, hp, (harg,), bp, tuple(batoms))


def make_skeleton(rng, three_peer):
    """Build a valid skeleton deriving T[at]p(d0) on I_1 and {T[at]p(d0), S[at]q(d1)} on I_2."""
    variant = rng.next_int(5 if three_peer else 4)
    rules = []
    # Path for A -> T[at]p (stays legally local at p; optionally uses k=0, Z, or z)
    if variant == 0:
        rules.append((C("T"), C("p"), (V("x"),), "p", (("A", (V("x"),)),)))
    elif variant == 1:
        rules.append((C("H1"), C("p"), (V("x"),), "p", (("A", (V("x"),)),)))
        rules.append((C("T"), C("p"), (V("x"),), "p", (("H1", (V("x"),)),)))
    elif variant == 2:
        rules.append((C("H1"), C("p"), (C("T"),), "p", ()))
        rules.append((V("z"), C("p"), (V("x"),), "p", (("A", (V("x"),)), ("H1", (V("z"),)))))
    elif variant == 3:
        rules.append((C("H2"), C("p"), (C("p"),), "p", ()))
        rules.append((C("T"), V("w"), (V("x"),), "p", (("A", (V("x"),)), ("H2", (V("w"),)))))
    else:
        rules.append((C("H1"), C("r"), (C("d2"),), "r", ()))
        rules.append((C("H2"), C("p"), (V("y"),), "r", (("H1", (V("y"),)),)))
        rules.append((C("T"), C("p"), (V("x"),), "p", (("A", (V("x"),)), ("H2", (C("d2"),)))))

    # Path for C -> T[at]p (local at p, optionally cyclic through H1/H2)
    c_var = rng.next_int(3)
    if c_var == 0:
        rules.append((C("T"), C("p"), (V("x"),), "p", (("C", (V("x"),)),)))
    elif c_var == 1:
        rules.append((C("H2"), C("p"), (V("x"),), "p", (("C", (V("x"),)),)))
        rules.append((C("T"), C("p"), (V("x"),), "p", (("H2", (V("x"),)),)))
    else:
        rules.append((C("H1"), C("p"), (V("x"),), "p", (("C", (V("x"),)),)))
        rules.append((C("H2"), C("p"), (V("x"),), "p", (("H1", (V("x"),)),)))
        rules.append((C("H1"), C("p"), (V("x"),), "p", (("H2", (V("x"),)),)))
        rules.append((C("T"), C("p"), (V("x"),), "p", (("H2", (V("x"),)),)))

    # Path for E -> S[at]q (uses acl@p(E, q) when T@p holds; optionally relays through r via k=0)
    e_var = rng.next_int(4 if three_peer else 3)
    if e_var == 0:
        rules.append((C("S"), C("q"), (V("x"),), "p", (("E", (V("x"),)),)))
    elif e_var == 1:
        rules.append((C("H1"), C("p"), (V("x"),), "p", (("E", (V("x"),)),)))
        rules.append((C("S"), C("q"), (V("x"),), "p", (("H1", (V("x"),)),)))
    elif e_var == 2:
        rules.append((C("H2"), C("q"), (V("x"),), "p", (("E", (V("x"),)),)))
        rules.append((C("S"), C("q"), (V("x"),), "q", (("H2", (V("x"),)),)))
    else:
        rules.append((C("H2"), C("r"), (C("q"),), "r", ()))
        rules.append((C("H1"), C("p"), (V("w"),), "r", (("H2", (V("w"),)),)))
        rules.append((C("S"), V("w"), (V("x"),), "p", (("E", (V("x"),)), ("H1", (V("w"),)))))

    return tuple(rules)


def suite2_transfer_2peer():
    schema = ext_schema_2peer()
    p_pol = make_policy()
    p_goal = make_goal()
    rng = LCG(20270101)

    progs = make_handcrafted_adversarial(three_peer=False)
    for _ in range(312):
        skel = make_skeleton(rng, three_peer=False)
        n_extra = 1 + rng.next_int(4)
        extras = tuple(random_extra_rule(rng, schema, three_peer=False) for _ in range(n_extra))
        progs.append(skel + extras)

    total_hat_checks = 0
    k0_count = 0
    var_rel_count = 0
    var_peer_count = 0
    adom_xchecks = 0

    for idx, prog in enumerate(progs):
        for r in prog:
            check_rule_legal(schema, r, "app")
            if not r[4]:
                k0_count += 1
            if r[0][0] == "v":
                var_rel_count += 1
            if r[1][0] == "v":
                var_peer_count += 1
        total_hat_checks += check_transfer_on_program(schema, p_pol, p_goal, prog, y_over_adom=False)
        # Cross-check full-adom y evaluation on handcrafted + first 32 generated programs
        if idx < 40:
            check_transfer_on_program(schema, p_pol, p_goal, prog, y_over_adom=True)
            adom_xchecks += 1

    assert len(progs) >= 300
    assert k0_count > 0 and var_rel_count > 0 and var_peer_count > 0
    return len(progs), total_hat_checks, k0_count, var_rel_count, var_peer_count, adom_xchecks


def suite3_transfer_3peer():
    schema = ext_schema_3peer()
    p_pol = make_policy()
    p_goal = make_goal()
    rng = LCG(99887766)

    progs = make_handcrafted_adversarial(three_peer=True)
    for _ in range(110):
        skel = make_skeleton(rng, three_peer=True)
        n_extra = 1 + rng.next_int(4)
        extras = tuple(random_extra_rule(rng, schema, three_peer=True) for _ in range(n_extra))
        progs.append(skel + extras)

    total_hat_checks = 0
    for idx, prog in enumerate(progs):
        for r in prog:
            check_rule_legal(schema, r, "app")
        total_hat_checks += check_transfer_on_program(schema, p_pol, p_goal, prog, y_over_adom=(idx < 12))

    assert len(progs) >= 100
    return len(progs), total_hat_checks


# ---------------------------------------------------------------------------
# Suite 4: Negative controls (necessity of ext(q) = empty and no acl in P_app)
# ---------------------------------------------------------------------------

def suite4_neg_controls():
    p_pol = make_policy()
    p_goal = make_goal()

    # Control A: Give q an extensional relation B/1; then P_app can condition S[at]q on B[at]q
    # and violate the Transfer Lemma (showing ext(q) = empty is necessary for our Claim).
    schema_ext_q = {
        "peers": ("p", "q"),
        "ext": {"p": {"A": 1, "C": 1, "E": 1}, "q": {"B": 1}},
        "int": {"p": {"T": 1, "acl": 2}, "q": {"S": 1, "acl": 2}},
    }
    prog_b = (
        (C("T"), C("p"), (V("x"),), "p", (("A", (V("x"),)),)),
        (C("S"), C("q"), (V("x"),), "q", (("B", (V("x"),)),)),
    )
    i2_b = frozenset({("C", "p", ("d0",)), ("E", "p", ("d1",)), ("B", "q", ("d1",))})
    i3_b = frozenset({("A", "p", ("d0",)), ("E", "p", ("d1",))})
    _r2, st2 = eval_ac(schema_ext_q, p_pol, prog_b, i2_b)
    _r3, st3 = eval_ac(schema_ext_q, p_pol, prog_b, i3_b)
    assert (hat_name("B"), "q", ("d1", "q")) in st2[-1]
    assert (hat_name("B"), "q", ("d1", "p")) not in st3[-1]
    assert (hat_name("B"), "q", ("d1", "q")) not in st3[-1]

    # Control B: Adding acl@p(E, q) :- to P_app is rejected by check_rule_legal(..., "app")
    schema = base_schema()
    bad_acl_rule = (C("acl"), C("p"), (C("E"), C("q")), "p", ())
    rejected = False
    try:
        check_rule_legal(schema, bad_acl_rule, "app")
    except AssertionError:
        rejected = True
    assert rejected

    # Control C: Rule (4) explicitly excludes R_0 = acl even when head relation Z_0 is a variable
    prog_var_z = (
        (V("Z"), C("p"), (C("E"), C("q")), "p", (("C", (V("x"),)), ("H1", (V("Z"),)))),
    )
    schema_h = {
        "peers": ("p", "q"),
        "ext": {"p": {"A": 1, "C": 1, "E": 1}, "q": {}},
        "int": {"p": {"T": 1, "H1": 1, "acl": 2}, "q": {"S": 1, "acl": 2}},
    }
    _hs, hr = translate_def5(schema_h, p_pol, prog_var_z)
    for head_rel, _hp, _hargs, _bp, _batoms in hr:
        assert head_rel != C(hat_name("acl"))

    # Control D: Under static policy (always allow E to q), P_1 union P_2 still fails validity
    # only when C is absent; confirm P_goal does derive S[at]q(d1) on I_2 but not I_3.
    gp2 = eval_plain_goal(schema, p_goal, frozenset({("C", "p", ("d0",)), ("E", "p", ("d1",))}))
    gp3 = eval_plain_goal(schema, p_goal, frozenset({("A", "p", ("d0",)), ("E", "p", ("d1",))}))
    assert ("S", "q", ("d1",)) in gp2 and ("S", "q", ("d1",)) not in gp3

    return 4


def main():
    if hasattr(signal, "SIGALRM"):
        signal.alarm(30)
    ast_audit(__file__)
    c16, c64, c3 = suite1_base_simulations()
    print(
        "SUITE1_BASE=PASS inst16="
        + str(c16)
        + " inst64="
        + str(c64)
        + " tri="
        + str(c3)
        + " p12_leak=OK local_not_static=OK"
    )
    n2, h2, k0, vr, vp, ax = suite2_transfer_2peer()
    print(
        "SUITE2_TRANSFER_2P=PASS progs="
        + str(n2)
        + " hat_checks="
        + str(h2)
        + " k0_rules="
        + str(k0)
        + " var_rel="
        + str(vr)
        + " var_peer="
        + str(vp)
        + " adom_xchk="
        + str(ax)
    )
    n3, h3 = suite3_transfer_3peer()
    print(
        "SUITE3_TRANSFER_3P=PASS progs="
        + str(n3)
        + " hat_checks="
        + str(h3)
    )
    neg = suite4_neg_controls()
    print("SUITE4_NEG=PASS controls=" + str(neg))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
