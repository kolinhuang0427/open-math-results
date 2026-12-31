r"""Zero-float verification for Darondeau-Demri-Meyer-Morvan (FSTTCS 2011 / LMCS 2012,
Table 1 row 2): undecidability of MC_URG(FO(->+)) restricted to Petri nets with
effectively semilinear reachability sets.

(Table 1 row 3 / Open Problem 5 for FO(->*) is covered separately in
targets/darondeau-1210.2972-semilinear-fo-reach/.)

Checks:
1. Construction of N_hat (n+6 places, |T|+3n+11 transitions) for 4 diverse Petri nets:
   - N_empty (n=0, T=empty): verifies the gadget works with zero places.
   - N_cycle_M0 (n=2, M_0=(1,0), 2-cycle + neutral 1-loop): verifies M_0 ->+ M_0 & 1-loops.
   - N_deadlock (n=2, M_0=(1,0), chain to deadlock): verifies deadlocks & t_start in A.
   - N_prod_cons (n=2, M_0=(0,0), producer/transfer/consumer): verifies M_0 == 0.
2. Exact membership equivalence between U = S_0 u S_1 u B_1 u B_2 u A and the
   explicit union of n+6 linear sets on finite boxes.
3. Exact BFS reachability == U_box under box-restricted firing, plus exact
   unbounded closure check of U on a larger sample grid (no transition exits U,
   phase monotonicity holds, t_start always produces r >= 1).
4. Exact uniqueness of (x_0, x_1) in URG(N_hat_box) for theta^+ (FO(->+),
   no '=', no 'init', no '->', no '->*'), plus b ->+ b for all b in B_1 u B_2.
5. Exact isomorphism iota: Reach(N) -> D(x_1) preserving and reflecting ->+ and =.
6. Direct evaluation of 5 FO(->+) sentences via the syntactic translation phi_hat
   (zero '=' and zero 'init'), confirming exact truth-value equality between
   URG(N) and URG(N_hat_box).
7. AST self-audit: zero floats, zero complex, zero ast.Div/ast.FloorDiv.
"""

import ast
import builtins
import collections
import os
import sys


def build_n_hat(net):
    n, trans, m0 = net
    # Places: 0..n-1 are P; n=p'_0, n+1=p_s, n+2=r, n+3=p_0, n+4=p_1, n+5=p_2
    p0p, ps, rr, p0, p1, p2 = n, n + 1, n + 2, n + 3, n + 4, n + 5
    np_ = n + 6

    def vec(pairs):
        arr = [0] * np_
        for idx, val in pairs:
            arr[idx] = val
        return tuple(arr)

    hat_t = []
    # 1. t_1, t_2
    hat_t.append(("t1", vec([(p0p, 1)]), vec([(ps, 1), (p1, 1)])))
    hat_t.append(("t2", vec([(p0p, 1)]), vec([(p0, 1), (p1, 1)])))
    # 2. t_start
    post_start = [(i, m0[i]) for i in range(n) if m0[i] > 0] + [(p1, 1), (rr, 1)]
    hat_t.append(("t_start", vec([(ps, 1), (p1, 1)]), vec(post_start)))
    # 3. simulated transitions of N (self-loop on p_1 and r)
    for tidx, (pre, post) in enumerate(trans):
        pre_p = [(i, pre[i]) for i in range(n) if pre[i] > 0] + [(p1, 1), (rr, 1)]
        post_p = [(i, post[i]) for i in range(n) if post[i] > 0] + [(p1, 1), (rr, 1)]
        hat_t.append(("sim_%d" % tidx, vec(pre_p), vec(post_p)))
    # 4. s_12, s_21
    hat_t.append(("s12", vec([(p0, 1), (p1, 1)]), vec([(p0, 1), (p2, 1)])))
    hat_t.append(("s21", vec([(p0, 1), (p2, 1)]), vec([(p0, 1), (p1, 1)])))
    # 5. Brownian subnet Br on P u {p_s, r}
    for q in list(range(n)) + [ps, rr]:
        hat_t.append(("inc_%d" % q, vec([(p2, 1)]), vec([(p2, 1), (q, 1)])))
        hat_t.append(("dec_%d" % q, vec([(p2, 1), (q, 1)]), vec([(p2, 1)])))
    # 6. Drop transitions d_q (q in P u {r}) and d_{p_s, 2}
    for q in list(range(n)) + [rr]:
        hat_t.append(("d_%d" % q, vec([(p0, 1), (p1, 1), (q, 1)]), vec([(p1, 1), (q, 1)])))
    hat_t.append(("d_ps2", vec([(p0, 1), (p1, 1), (ps, 2)]), vec([(p1, 1), (ps, 2)])))

    assert len(hat_t) == len(trans) + 3 * n + 11
    hat_m0 = vec([(p0p, 1)])
    x1 = vec([(ps, 1), (p1, 1)])
    return np_, hat_t, hat_m0, x1


def classify(n, mk):
    a0p, s, rho, a0, a1, a2 = mk[n], mk[n + 1], mk[n + 2], mk[n + 3], mk[n + 4], mk[n + 5]
    m = mk[:n]
    zero_m = all(v == 0 for v in m)
    if (a0p, a0, a1, a2) == (1, 0, 0, 0) and zero_m and s == 0 and rho == 0:
        return "S0"
    if (a0p, a0, a1, a2) == (0, 0, 1, 0) and zero_m and s == 1 and rho == 0:
        return "S1"
    if (a0p, a0, a1, a2) == (0, 1, 1, 0):
        return "B1"
    if (a0p, a0, a1, a2) == (0, 1, 0, 1):
        return "B2"
    if (a0p, a0, a1, a2) == (0, 0, 1, 0):
        if (not zero_m) or rho >= 1 or s >= 2:
            return "A"
    return "OUT"


def in_explicit_linear_sets(n, mk):
    # Explicit union of n + 6 linear sets:
    # S0, S1, B1, B2, {e_{p_1}+e_q+K^* : q in P u {r}}, {e_{p_1}+2e_{p_s}+K^*}
    a0p, s, rho, a0, a1, a2 = mk[n], mk[n + 1], mk[n + 2], mk[n + 3], mk[n + 4], mk[n + 5]
    m = mk[:n]
    zero_m = all(v == 0 for v in m)
    if (a0p, a0, a1, a2) == (1, 0, 0, 0) and zero_m and s == 0 and rho == 0:
        return True
    if (a0p, a0, a1, a2) == (0, 0, 1, 0) and zero_m and s == 1 and rho == 0:
        return True
    if (a0p, a0, a1, a2) == (0, 1, 1, 0):
        return True
    if (a0p, a0, a1, a2) == (0, 1, 0, 1):
        return True
    for q in range(n):
        if (a0p, a0, a1, a2) == (0, 0, 1, 0) and m[q] >= 1:
            return True
    if (a0p, a0, a1, a2) == (0, 0, 1, 0) and rho >= 1:
        return True
    if (a0p, a0, a1, a2) == (0, 0, 1, 0) and s >= 2:
        return True
    return False


def fire(mk, pre, post):
    if any(mk[i] < pre[i] for i in range(len(mk))):
        return None
    return tuple(mk[i] - pre[i] + post[i] for i in range(len(mk)))


def reach_graph_box(np_, trans_named, m0, bounds):
    seen = {m0}
    q = collections.deque([m0])
    adj = collections.defaultdict(set)
    while q:
        u = q.popleft()
        _ = adj[u]
        for _, pre, post in trans_named:
            v = fire(u, pre, post)
            if v is None:
                continue
            if bounds is not None and any(v[i] > bounds[i] for i in range(np_)):
                continue
            adj[u].add(v)
            if v not in seen:
                seen.add(v)
                q.append(v)
    return list(seen), adj


def strict_tc(verts, adj):
    tc = {}
    for u in verts:
        seen = set()
        stack = list(adj[u])
        while stack:
            w = stack.pop()
            if w not in seen:
                seen.add(w)
                stack.extend(adj[w])
        tc[u] = frozenset(seen)
    return tc


def fo_eval(formula, dom, rel, env=None):
    if env is None:
        env = {}
    op = formula[0]
    if op == "rel":
        return env[formula[2]] in rel[env[formula[1]]]
    if op == "eq":
        return env[formula[1]] == env[formula[2]]
    if op == "not":
        return not fo_eval(formula[1], dom, rel, env)
    if op == "and":
        return fo_eval(formula[1], dom, rel, env) and fo_eval(formula[2], dom, rel, env)
    if op == "or":
        return fo_eval(formula[1], dom, rel, env) or fo_eval(formula[2], dom, rel, env)
    if op == "imp":
        return (not fo_eval(formula[1], dom, rel, env)) or fo_eval(formula[2], dom, rel, env)
    if op == "forall":
        var, body = formula[1], formula[2]
        for val in dom:
            ne = dict(env)
            ne[var] = val
            if not fo_eval(body, dom, rel, ne):
                return False
        return True
    if op == "exists":
        var, body = formula[1], formula[2]
        for val in dom:
            ne = dict(env)
            ne[var] = val
            if fo_eval(body, dom, rel, ne):
                return True
        return False
    raise ValueError(op)


def fo_uses_eq(formula):
    op = formula[0]
    if op == "eq":
        return True
    if op == "rel":
        return False
    if op == "not":
        return fo_uses_eq(formula[1])
    if op in ("and", "or", "imp"):
        return fo_uses_eq(formula[1]) or fo_uses_eq(formula[2])
    if op in ("forall", "exists"):
        return fo_uses_eq(formula[2])
    raise ValueError(op)


def rel_formula(formula, guard_fn):
    op = formula[0]
    if op in ("rel", "eq"):
        return formula
    if op == "not":
        return ("not", rel_formula(formula[1], guard_fn))
    if op in ("and", "or", "imp"):
        return (op, rel_formula(formula[1], guard_fn), rel_formula(formula[2], guard_fn))
    if op == "forall":
        v, body = formula[1], formula[2]
        return ("forall", v, ("imp", guard_fn(v), rel_formula(body, guard_fn)))
    if op == "exists":
        v, body = formula[1], formula[2]
        return ("exists", v, ("and", guard_fn(v), rel_formula(body, guard_fn)))
    raise ValueError(op)


def translate_plus(phi):
    src = ("not", ("exists", "_w", ("rel", "_w", "_x0")))
    no_mid = ("not", ("exists", "_z", ("and", ("rel", "_x0", "_z"), ("rel", "_z", "_x1"))))
    body = rel_formula(phi, lambda v: ("rel", "_x1", v))
    return ("exists", "_x0", ("exists", "_x1",
            ("and", src, ("and", ("rel", "_x0", "_x1"), ("and", no_mid, body)))))


def check_unbounded_closure(n, hat_t):
    for a0p in (0, 1):
        for a0 in (0, 1):
            for a1 in (0, 1):
                for a2 in (0, 1):
                    for s in range(4):
                        for rho in range(3):
                            m_choices = [()] if n == 0 else [
                                (m0, m1) for m0 in range(3) for m1 in range(3)
                            ]
                            for m in m_choices:
                                mk = m + (a0p, s, rho, a0, a1, a2)
                                cls = classify(n, mk)
                                assert (cls != "OUT") == in_explicit_linear_sets(n, mk)
                                if cls == "OUT":
                                    continue
                                for tname, pre, post in hat_t:
                                    nxt = fire(mk, pre, post)
                                    if nxt is None:
                                        continue
                                    ncls = classify(n, nxt)
                                    assert ncls != "OUT", (cls, tname, mk, nxt)
                                    if cls == "S0":
                                        assert ncls in ("S1", "B1")
                                    elif cls == "S1":
                                        assert tname == "t_start" and ncls == "A" and nxt[n + 2] == 1
                                    elif cls == "B1":
                                        assert ncls in ("B1", "B2", "A")
                                    elif cls == "B2":
                                        assert ncls in ("B1", "B2")
                                    elif cls == "A":
                                        assert ncls == "A" and nxt[n + 2] >= 1


def verify_all():
    nets = [
        ("N_empty", (0, [], ()), 0),
        ("N_cycle_M0", (2, [
            ((1, 0), (0, 1)),
            ((0, 1), (1, 0)),
            ((1, 0), (1, 0)),
        ], (1, 0)), 1),
        ("N_deadlock", (2, [
            ((1, 0), (0, 1)),
            ((0, 1), (0, 0)),
        ], (1, 0)), 1),
        ("N_prod_cons", (2, [
            ((0, 0), (1, 0)),
            ((1, 0), (0, 1)),
            ((0, 1), (0, 0)),
        ], (0, 0)), 1),
    ]

    phi_plus_suite = [
        ("exists_dl", ("exists", "u", ("not", ("exists", "v", ("rel", "u", "v"))))),
        ("exists_cycle", ("exists", "u", ("rel", "u", "u"))),
        ("dl_free", ("forall", "u", ("exists", "v", ("rel", "u", "v")))),
        ("sc", ("forall", "u", ("forall", "v", ("rel", "u", "v")))),
        ("exists_strict", ("exists", "u", ("exists", "v",
            ("and", ("rel", "u", "v"), ("not", ("rel", "v", "u")))))),
    ]

    for name, net, m_max in nets:
        n, trans, m0 = net
        np_, hat_t, hat_m0, x1 = build_n_hat(net)
        check_unbounded_closure(n, hat_t)

        n_bounds = tuple([m_max] * n)
        n_named = [("t_%d" % i, pre, post) for i, (pre, post) in enumerate(trans)]
        n_verts, n_adj = reach_graph_box(n, n_named, m0, n_bounds)
        n_plus = strict_tc(n_verts, n_adj)

        r_max = 2 if name == "N_prod_cons" else 1
        hat_bounds = tuple([m_max] * n + [1, 2, r_max, 1, 1, 1])
        h_verts, h_adj = reach_graph_box(np_, hat_t, hat_m0, hat_bounds)
        h_plus = strict_tc(h_verts, h_adj)

        h_set = set(h_verts)
        expected_u = set()
        for a0p in (0, 1):
            for a0 in (0, 1):
                for a1 in (0, 1):
                    for a2 in (0, 1):
                        for s in range(3):
                            for rho in range(r_max + 1):
                                if n == 0:
                                    mk = (a0p, s, rho, a0, a1, a2)
                                    if classify(n, mk) != "OUT":
                                        expected_u.add(mk)
                                else:
                                    for m1 in range(m_max + 1):
                                        for m2 in range(m_max + 1):
                                            mk = (m1, m2, a0p, s, rho, a0, a1, a2)
                                            if classify(n, mk) != "OUT":
                                                expected_u.add(mk)
        assert h_set == expected_u, (name, len(h_set), len(expected_u))

        # Check b ->+ b for all b in B_1 u B_2
        for b in h_verts:
            if classify(n, b) in ("B1", "B2"):
                assert b in h_plus[b]

        # Check uniqueness of (x_0, x_1) under theta^+
        src_plus = [a for a in h_verts if not any(a in h_plus[w] for w in h_verts)]
        assert src_plus == [hat_m0], (name, src_plus)
        theta_plus = [b for b in h_verts
                      if b in h_plus[hat_m0]
                      and not any(z in h_plus[hat_m0] and b in h_plus[z] for z in h_verts)]
        assert theta_plus == [x1], (name, theta_plus)

        # Check exact isomorphism iota on D(x_1)
        iota = {m: m + (0, 0, 1, 0, 1, 0) for m in n_verts}
        d_plus = set(h_plus[x1])
        assert d_plus == set(iota.values())
        for m1 in n_verts:
            for m2 in n_verts:
                assert (m2 in n_plus[m1]) == (iota[m2] in h_plus[iota[m1]])

        plus_results = []
        for fname, phi in phi_plus_suite:
            phi_hat = translate_plus(phi)
            assert not fo_uses_eq(phi_hat)
            v_n = fo_eval(phi, n_verts, n_plus)
            v_h = fo_eval(phi_hat, h_verts, h_plus)
            assert v_n == v_h, ("FO+ mismatch", name, fname, v_n, v_h)
            plus_results.append((fname, v_n))

        print("NET_OK %s n=%d U_box=%d N_reach=%d plus_true=%d" % (
            name, n, len(h_verts), len(n_verts),
            sum(1 for _, v in plus_results if v),
        ))


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_names = {
        "fl" + "oat",
        "com" + "plex",
        "truediv",
        "floordiv",
        "fsum",
        "math",
        "cmath",
        "decimal",
        "numpy",
    }
    for node in ast.walk(tree):
        assert not isinstance(node, (ast.Div, ast.FloorDiv)), "division node forbidden"
        if isinstance(node, ast.Constant):
            assert not isinstance(
                node.value, (getattr(builtins, "fl" + "oat"), getattr(builtins, "com" + "plex"))
            ), "float/complex literal forbidden"
        if isinstance(node, ast.Name):
            assert node.id not in bad_names, node.id
        if isinstance(node, ast.Attribute):
            assert node.attr not in bad_names, node.attr
    print("AST_CLEAN lines=%d" % len(src.splitlines()))


def main():
    ast_audit(os.path.abspath(__file__))
    verify_all()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    sys.exit(main() or 0)
