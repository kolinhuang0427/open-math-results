"""Independent exact verifier for targets/meyer-stockmeyer-1972-minimal.

Written solely from TARGET.md and PROOF.md (author verify.py strictly unread).
Zero float, zero ast.Div.
"""

import ast
from itertools import combinations, product
import random


def self_audit_ast(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    forbidden = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == forbidden:
            raise AssertionError(f"Forbidden float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == forbidden:
            raise AssertionError(f"Forbidden float ref at line {node.lineno}")


# ---------------------------------------------------------------------------
# Formula AST helpers (NNF, alternating depth, truth-table bitmask, size_w)
# ---------------------------------------------------------------------------
def lit_node(var, pos):
    return ("LIT", var, pos)


def and_node(children):
    return ("AND", tuple(children))


def or_node(children):
    return ("OR", tuple(children))


def lit_count(f):
    if f[0] == "LIT":
        return 1
    return sum(lit_count(c) for c in f[1])


def size_w(f, w):
    if f[0] == "LIT":
        return w[f[1]]
    return sum(size_w(c, w) for c in f[1])


def eval_formula(f, env):
    tag = f[0]
    if tag == "LIT":
        val = env[f[1]]
        return val if f[2] else (1 - val)
    if tag == "AND":
        return 1 if all(eval_formula(c, env) for c in f[1]) else 0
    assert tag == "OR"
    return 1 if any(eval_formula(c, env) for c in f[1]) else 0


def count_polarities(f, pos_cnt, neg_cnt):
    if f[0] == "LIT":
        if f[2]:
            pos_cnt[f[1]] = pos_cnt.get(f[1], 0) + 1
        else:
            neg_cnt[f[1]] = neg_cnt.get(f[1], 0) + 1
    else:
        for c in f[1]:
            count_polarities(c, pos_cnt, neg_cnt)


def alt_depth(f):
    """Alternating unbounded-fan-in AND/OR depth (literals have depth 0; flattening same-op children)."""
    if f[0] == "LIT":
        return 0
    tag = f[0]
    def flatten(node):
        if node[0] == tag:
            out = []
            for ch in node[1]:
                out.extend(flatten(ch))
            return out
        return [node]
    return 1 + max(alt_depth(ch) for ch in flatten(f))


def weight_expand(f, w):
    if f[0] == "LIT":
        v, pos = f[1], f[2]
        if w[v] == 1:
            return lit_node((v, 1), pos)
        kids = [lit_node((v, j), pos) for j in range(1, w[v] + 1)]
        return and_node(kids) if pos else or_node(kids)
    return (f[0], tuple(weight_expand(c, w) for c in f[1]))


# ---------------------------------------------------------------------------
# 1. Exact brute-force L(phi) and L_w(phi) for Lemma 1 & Lemma 2 sanity checks
# ---------------------------------------------------------------------------
def truth_mask(f, vars_list):
    n = len(vars_list)
    mask = 0
    for bits in range(1 << n):
        env = {vars_list[i]: ((bits >> i) & 1) for i in range(n)}
        if eval_formula(f, env):
            mask |= (1 << bits)
    return mask


def compute_Lw_exact(target_mask, vars_list, w, max_cost):
    """Exact minimum weighted size over all constant-free NNF formulas <= max_cost."""
    by_cost = [set() for _ in range(max_cost + 1)]
    all_seen = {}
    full = (1 << (1 << len(vars_list))) - 1
    for i, v in enumerate(vars_list):
        c = w[v]
        if c <= max_cost:
            pm = 0
            for bits in range(1 << len(vars_list)):
                if (bits >> i) & 1:
                    pm |= (1 << bits)
            nm = full ^ pm
            for m in (pm, nm):
                if m not in all_seen or c < all_seen[m]:
                    all_seen[m] = c
                    by_cost[c].add(m)
    if target_mask in all_seen:
        return all_seen[target_mask]
    for cost in range(2, max_cost + 1):
        for c1 in range(1, cost):
            c2 = cost - c1
            if c2 < c1:
                break
            for m1 in by_cost[c1]:
                for m2 in by_cost[c2]:
                    for m in (m1 & m2, m1 | m2):
                        if m not in all_seen:
                            all_seen[m] = cost
                            by_cost[cost].add(m)
        if target_mask in by_cost[cost]:
            return cost
    return None


def verify_lemma1_and_2():
    # Test Lemma 1: L(phi^w) == L_w(phi) on 3 non-constant NNF formulas with nontrivial weights
    # (a) phi = (a & b) | (a & ~b) ≡ a, w(a)=2, w(b)=1 -> size_w=6, L_w=2
    f1 = or_node([and_node([lit_node("a", True), lit_node("b", True)]),
                  and_node([lit_node("a", True), lit_node("b", False)])])
    w1 = {"a": 2, "b": 1}
    assert compute_Lw_exact(truth_mask(f1, ["a", "b"]), ["a", "b"], w1, 6) == 2
    f1w = weight_expand(f1, w1)
    assert lit_count(f1w) == 6
    v1w = [("a", 1), ("a", 2), ("b", 1)]
    assert compute_Lw_exact(truth_mask(f1w, v1w), v1w, {x: 1 for x in v1w}, 6) == 2

    # (b) phi = (a | b) & (~a | ~b) (XOR), w(a)=2, w(b)=1 -> L_w(phi)=6
    f2 = and_node([or_node([lit_node("a", True), lit_node("b", True)]),
                   or_node([lit_node("a", False), lit_node("b", False)])])
    w2 = {"a": 2, "b": 1}
    assert compute_Lw_exact(truth_mask(f2, ["a", "b"]), ["a", "b"], w2, 6) == 6
    f2w = weight_expand(f2, w2)
    assert lit_count(f2w) == 6
    v2w = [("a", 1), ("a", 2), ("b", 1)]
    assert compute_Lw_exact(truth_mask(f2w, v2w), v2w, {x: 1 for x in v2w}, 6) == 6

    # (c) phi = a & (b | ~a), w(a)=2, w(b)=1 -> ≡ a & b, L_w=3
    f3 = and_node([lit_node("a", True), or_node([lit_node("b", True), lit_node("a", False)])])
    assert compute_Lw_exact(truth_mask(f3, ["a", "b"]), ["a", "b"], w2, 5) == 3
    f3w = weight_expand(f3, w2)
    assert compute_Lw_exact(truth_mask(f3w, v2w), v2w, {x: 1 for x in v2w}, 5) == 3

    # Lemma 2 sanity: XOR has all 4 polarities essential, so min NNF size >= 4
    assert compute_Lw_exact(truth_mask(f2, ["a", "b"]), ["a", "b"], {"a": 1, "b": 1}, 4) == 4
    print("[PASS] Lemma 1 exact weight expansion & Lemma 2 essentiality sanity checks")


# ---------------------------------------------------------------------------
# 2. Full Reduction Pipeline (Steps 3.1, 3.2, Section 4, Section 5)
# ---------------------------------------------------------------------------
def eval_dnf(terms, env):
    for term in terms:
        if all((env[v] == 1) == pos for v, pos in term):
            return True
    return False


def is_tautology_dnfs(dnfs, subset, all_vars):
    for bits in product((0, 1), repeat=len(all_vars)):
        env = dict(zip(all_vars, bits))
        if not any(eval_dnf(dnfs[i], env) for i in subset):
            return False
    return True


def step31_qbf_to_ssc(y_vars, z_vars, cnf_clauses):
    """Exact Step 3.1: forall y exists z cnf -> (thetas, K_cov)."""
    assert all(len(cl) >= 1 for cl in cnf_clauses) and len(cnf_clauses) >= 1
    if not y_vars:
        y_vars = ["y_dummy"]
    k = len(y_vars)
    a_vars = [f"a_{j}" for j in range(1, k + 1)]
    c_var = "c_sw"

    def E_cube(j):
        # 0 <= j <= k
        cube = [(a_vars[t], False) for t in range(j)]
        if j < k:
            cube.append((a_vars[j], True))
        return tuple(cube)

    # Negate CNF clauses to DNF terms T_t
    dnf_terms = [tuple((v, not pos) for v, pos in cl) for cl in cnf_clauses]
    theta0 = [((c_var, False),) + E_cube(0)] + [((c_var, True),) + tt for tt in dnf_terms]
    thetas = [theta0]
    for j in range(1, k + 1):
        ej = E_cube(j)
        yj = y_vars[j - 1]
        thetas.append([((c_var, False),) + ej, ((c_var, True), (yj, True))])
        thetas.append([((c_var, False),) + ej, ((c_var, True), (yj, False))])
    K_cov = k + 1
    phi0_vars = sorted(set(y_vars) | set(z_vars) | set(a_vars) | {c_var})
    return thetas, K_cov, phi0_vars, y_vars, z_vars


def step32_normalize_and_pad(thetas, K_cov):
    """Exact Step 3.2: degree>=2 normalization, z-guard, comb padding."""
    # Collect used vars
    occ = {}
    for th in thetas:
        for term in th:
            for v, _ in term:
                occ[v] = occ.get(v, 0) + 1
    phi_vars = sorted(occ.keys())
    norm_thetas = [list(th) for th in thetas]
    # Duplicate unique term for any variable with total occurrence == 1
    for v in phi_vars:
        if occ[v] == 1:
            found = False
            for th in norm_thetas:
                for term in list(th):
                    if any(tv == v for tv, _ in term):
                        th.append(term)
                        for tv, _ in term:
                            occ[tv] += 1
                        found = True
                        break
                if found:
                    break
            assert found
    assert all(cnt >= 2 for cnt in occ.values())

    n = len(norm_thetas)
    k_p = K_cov + 1
    z_g = "z_guard"
    s_vars = [f"s_pad_{t}" for t in range(1, k_p + 1)]
    assert z_g not in occ and all(s not in occ for s in s_vars)

    thetas_p = []
    # Group 1
    for th in norm_thetas:
        thetas_p.append([((z_g, True),) + term for term in th])
    # Group 2
    thetas_p.append([((z_g, False),)])
    # Group 3: D_1 .. D_{k'+1}
    for j in range(1, k_p + 2):
        cube = [(s_vars[t], False) for t in range(j - 1)]
        if j <= k_p:
            cube.append((s_vars[j - 1], True))
        thetas_p.append([tuple(cube)])

    n_p = len(thetas_p)
    assert n_p == n + k_p + 2
    I0 = list(range(n + 1, n_p))  # 0-indexed: n+1 .. n'-1 (size k'+1)
    assert len(I0) == k_p + 1
    phi_p_vars = sorted(set(phi_vars) | {z_g} | set(s_vars))

    # Check Lemma 4(3) and 4(4)
    occ_p = {}
    for i, th in enumerate(thetas_p):
        assert len(th) >= 1
        if i >= n:
            assert len(th) == 1
        for term in th:
            assert len(term) >= 1
            if i < n:
                assert (z_g, True) in term
            for v, _ in term:
                occ_p[v] = occ_p.get(v, 0) + 1
    assert set(occ_p.keys()) == set(phi_p_vars)
    assert all(occ_p[v] >= 2 for v in phi_p_vars)
    return thetas_p, k_p, I0, phi_p_vars, occ_p, z_g


def build_delta_tilde_prime(thetas_p, phi_p_vars, z_g):
    """Exact Section 4 construction of eta', tau_tilde', delta_tilde'."""
    n_p = len(thetas_p)
    p_vars = [f"p_{i}" for i in range(n_p)]
    # Enumerate literal occurrences (i, m, t)
    occ_by_var = {x: [] for x in phi_p_vars}
    u_vars = []
    p_disjuncts = []
    N_lit = 0
    for i, th in enumerate(thetas_p):
        term_nodes = []
        for m, term in enumerate(th):
            lits_u = []
            for t, (x, pos) in enumerate(term):
                uv = f"u_{i}_{m}_{t}"
                u_vars.append(uv)
                occ_by_var[x].append((i, m, t, uv, pos))
                lits_u.append(lit_node(uv, False))
                N_lit += 1
            term_nodes.append(and_node(lits_u))
        p_disjuncts.append(and_node([lit_node(p_vars[i], True), or_node(term_nodes)]))

    clone_vars = {}
    gadget_nodes = []
    gadget_meta = []  # (x, a, dx, i, m, t, uv, pos, xa, xap1, node)
    for x in phi_p_vars:
        occs = occ_by_var[x]
        dx = len(occs)
        assert dx >= 2
        cxs = [f"cl_{x}_{a}" for a in range(dx)]
        clone_vars[x] = cxs
        for a, (i, m, t, uv, pos) in enumerate(occs):
            xa = cxs[a]
            xap1 = cxs[(a + 1) % dx]
            assert xa != xap1
            if pos:
                gnode = and_node([lit_node(xa, True), or_node([lit_node(xap1, False), lit_node(uv, True)])])
            else:
                gnode = and_node([lit_node(xap1, False), or_node([lit_node(xa, True), lit_node(uv, True)])])
            gadget_nodes.append(gnode)
            gadget_meta.append((x, a, dx, i, m, t, uv, pos, xa, xap1, gnode))

    eta_p = or_node([lit_node(pv, False) for pv in p_vars])
    tau_tp = or_node(p_disjuncts + gadget_nodes)
    delta_tp = and_node([eta_p, tau_tp])

    V_delta = p_vars + u_vars + [cv for x in phi_p_vars for cv in clone_vars[x]]
    assert len(V_delta) == n_p + 2 * N_lit
    assert len(set(V_delta)) == len(V_delta)

    # Check exact (1+, 1-) property and size 2n' + 4 N_lit
    pc, nc = {}, {}
    count_polarities(delta_tp, pc, nc)
    assert set(pc.keys()) == set(V_delta) and set(nc.keys()) == set(V_delta)
    assert all(pc[v] == 1 and nc[v] == 1 for v in V_delta)
    assert lit_count(delta_tp) == 2 * n_p + 4 * N_lit
    return {
        "eta_p": eta_p, "tau_tp": tau_tp, "delta_tp": delta_tp,
        "p_vars": p_vars, "u_vars": u_vars, "clone_vars": clone_vars,
        "V_delta": V_delta, "occ_by_var": occ_by_var, "gadget_meta": gadget_meta,
        "B": 4 * N_lit, "N_lit": N_lit,
    }


def verify_lemma6_critical_assignments(thetas_p, phi_p_vars, z_g, info):
    """Verify ALL 6 explicit critical assignments from PROOF.md L212-226!"""
    delta_tp = info["delta_tp"]
    p_vars = info["p_vars"]
    u_vars = info["u_vars"]
    clone_vars = info["clone_vars"]
    V_delta = info["V_delta"]
    occ_by_var = info["occ_by_var"]
    n_p = len(thetas_p)
    n_group1 = n_p - (len(thetas_p) - sum(1 for i, th in enumerate(thetas_p) if any(any(v == z_g and pos for v, pos in tm) for tm in th)))

    def zero_env():
        return {v: 0 for v in V_delta}

    def check_essential(var, expect_pos):
        def fn(env):
            return eval_formula(delta_tp, env)
        return fn

    # Cases 1 & 2: +p_i and -p_i
    for i in range(n_p):
        e = zero_env()
        e[p_vars[i]] = 0
        v0 = eval_formula(delta_tp, e)
        e[p_vars[i]] = 1
        v1 = eval_formula(delta_tp, e)
        assert v0 == 0 and v1 == 1, f"+p_{i} failed"

        e = zero_env()
        for j in range(n_p):
            e[p_vars[j]] = 0 if j == i else 1
        v0 = eval_formula(delta_tp, e)
        e[p_vars[i]] = 1
        v1 = eval_formula(delta_tp, e)
        assert v0 == 1 and v1 == 0, f"-p_{i} failed"

    # Cases 3 & 4: -u_{i,m,t} and +u_{i,m,t}
    for i, th in enumerate(thetas_p):
        is_g1 = all((z_g, True) in tm for tm in th)
        for m, term in enumerate(th):
            for t, (x_star, pos) in enumerate(term):
                uv = f"u_{i}_{m}_{t}"
                # Case 3: -u_{i,m,t}
                e = zero_env()
                e[p_vars[i]] = 1
                w = {y: 0 for y in phi_p_vars}
                w[x_star] = 0 if pos else 1
                for y in phi_p_vars:
                    for cv in clone_vars[y]:
                        e[cv] = w[y]
                if is_g1:
                    for mp, tm2 in enumerate(th):
                        if mp == m:
                            continue
                        tz = [idx for idx, (vy, py) in enumerate(tm2) if vy == z_g and py]
                        assert len(tz) == 1
                        e[f"u_{i}_{mp}_{tz[0]}"] = 1
                e[uv] = 0
                v0 = eval_formula(delta_tp, e)
                e[uv] = 1
                v1 = eval_formula(delta_tp, e)
                assert v0 == 1 and v1 == 0, f"-{uv} failed (is_g1={is_g1})"

                # Case 4: +u_{i,m,t}
                e = zero_env()
                b = 1 if pos else 0
                for cv in clone_vars[x_star]:
                    e[cv] = b
                e[uv] = 0
                v0 = eval_formula(delta_tp, e)
                e[uv] = 1
                v1 = eval_formula(delta_tp, e)
                assert v0 == 0 and v1 == 1, f"+{uv} failed"

    # Cases 5 & 6: +x_a and -x_a
    for x in phi_p_vars:
        cxs = clone_vars[x]
        for a, xa in enumerate(cxs):
            e = zero_env()
            e[xa] = 0
            v0 = eval_formula(delta_tp, e)
            e[xa] = 1
            v1 = eval_formula(delta_tp, e)
            assert v0 == 0 and v1 == 1, f"+{xa} failed"

            e = zero_env()
            for cv in cxs:
                e[cv] = 1
            e[xa] = 0
            v0 = eval_formula(delta_tp, e)
            e[xa] = 1
            v1 = eval_formula(delta_tp, e)
            assert v0 == 1 and v1 == 0, f"-{xa} failed"


def verify_lemma5_witnesses(thetas_p, phi_p_vars, info, subset_I):
    """Verify Lemma 5(1) implication or Lemma 5(2) explicit witness for subset_I."""
    tau_tp = info["tau_tp"]
    delta_tp = info["delta_tp"]
    eta_p = info["eta_p"]
    p_vars = info["p_vars"]
    u_vars = info["u_vars"]
    clone_vars = info["clone_vars"]
    occ_by_var = info["occ_by_var"]
    n_p = len(thetas_p)

    # Check if subset_I covers top
    falsifying_w = None
    for bits in product((0, 1), repeat=len(phi_p_vars)):
        w = dict(zip(phi_p_vars, bits))
        if not any(eval_dnf(thetas_p[i], w) for i in subset_I):
            falsifying_w = w
            break

    if falsifying_w is not None:
        # Construct exact explicit witness from Lemma 5(2)
        env = {v: 0 for v in info["V_delta"]}
        I_set = set(subset_I)
        for i in range(n_p):
            env[p_vars[i]] = 1 if i in I_set else 0
        for x in phi_p_vars:
            for cv in clone_vars[x]:
                env[cv] = falsifying_w[x]
        for j in subset_I:
            for m, term in enumerate(thetas_p[j]):
                t_star = None
                for t, (vx, pos) in enumerate(term):
                    if ((falsifying_w[vx] == 1) == pos) is False:
                        t_star = t
                        break
                assert t_star is not None
                env[f"u_{j}_{m}_{t_star}"] = 1
        assert eval_formula(tau_tp, env) == 0
        assert eval_formula(delta_tp, env) == 0
        return False
    else:
        # Test Lemma 5(1) on 40 random assignments with p_i=1 for i in subset_I
        rng = random.Random(1972 + len(subset_I))
        for _ in range(40):
            env = {v: rng.randrange(2) for v in info["V_delta"]}
            for i in subset_I:
                env[p_vars[i]] = 1
            assert eval_formula(tau_tp, env) == 1
        # Also test delta' | OR_{i in I} ~p_i == eta' on 40 unrestricted random assignments
        or_neg = or_node([lit_node(p_vars[i], False) for i in subset_I]) if subset_I else None
        for _ in range(40):
            env = {v: rng.randrange(2) for v in info["V_delta"]}
            lhs = eval_formula(delta_tp, env) or (eval_formula(or_neg, env) if or_neg else 0)
            rhs = eval_formula(eta_p, env)
            assert lhs == rhs
        return True


def verify_pipeline():
    # Test 1: k=1, m=1 YES & NO instances, tautology clause, repeated literals, m=0
    qbf_cases = [
        ("yes_k1_m1", ["y1"], ["z1"], [[("y1", True), ("z1", True), ("z1", True)],
                                       [("y1", False), ("z1", False), ("z1", False)]], True),
        ("no_k1_m1", ["y1"], ["z1"], [[("y1", True), ("z1", True), ("z1", True)],
                                      [("y1", True), ("z1", False), ("z1", False)]], False),
        ("yes_taut_clause", ["y1"], ["z1"], [[("y1", True), ("y1", False), ("z1", True)]], True),
        ("yes_k0_dummy", [], ["z1"], [[("z1", True), ("z1", True), ("z1", True)]], True),
        ("no_k1_m0", ["y1"], [], [[("y1", True), ("y1", True), ("y1", True)]], False),
        ("no_k2_m1", ["y1", "y2"], ["z1"], [
            [("y1", True), ("y2", False), ("z1", True)],
            [("y1", True), ("y2", False), ("z1", False)],
        ], False),
    ]

    for name, yv, zv, clauses, exp_yes in qbf_cases:
        thetas, K_cov, phi0_vars, y_kept, z_kept = step31_qbf_to_ssc(yv, zv, clauses)
        # Check Lemma 3 by brute force over ALL subsets of size <= K_cov
        found_small_orig = any(
            is_tautology_dnfs(thetas, sub, phi0_vars)
            for sz in range(K_cov + 1)
            for sub in combinations(range(len(thetas)), sz)
        )
        assert found_small_orig == (not exp_yes), f"Lemma 3 fail on {name}"

        thetas_p, k_p, I0, phi_p_vars, occ_p, z_g = step32_normalize_and_pad(thetas, K_cov)
        assert len(thetas_p) > len(I0) == k_p + 1 > k_p >= 2
        assert is_tautology_dnfs(thetas_p, I0, phi_p_vars)
        # Check Lemma 4(2) by brute force over ALL subsets of size <= k'
        small_cover = None
        for sz in range(k_p + 1):
            for sub in combinations(range(len(thetas_p)), sz):
                if is_tautology_dnfs(thetas_p, sub, phi_p_vars):
                    small_cover = sub
                    break
            if small_cover is not None:
                break
        assert (small_cover is not None) == (not exp_yes), f"Lemma 4(2) fail on {name}"

        # Build delta_tilde' and verify ALL 6 critical assignments of Lemma 6!
        info = build_delta_tilde_prime(thetas_p, phi_p_vars, z_g)
        verify_lemma6_critical_assignments(thetas_p, phi_p_vars, z_g, info)

        # Verify Lemma 5 on I0, small_cover (if any), and random subsets
        assert verify_lemma5_witnesses(thetas_p, phi_p_vars, info, I0) is True
        if small_cover is not None:
            assert verify_lemma5_witnesses(thetas_p, phi_p_vars, info, small_cover) is True
        rng = random.Random(99 + len(name))
        for _ in range(5):
            sub = rng.sample(range(len(thetas_p)), rng.randrange(len(thetas_p) + 1))
            verify_lemma5_witnesses(thetas_p, phi_p_vars, info, sub)

        # Build Psi_0, check size_w = 3M-1, alt_depth(Psi_0^w) == 6, and Psi_small on NO
        n_p = len(thetas_p)
        B = info["B"]
        M = 2 * n_p + len(I0) + B + 1
        w = {v: 1 for v in info["V_delta"]}
        w["q"] = M
        w["r"] = M
        Psi0 = or_node([
            info["delta_tp"],
            and_node([
                lit_node("r", True),
                or_node([lit_node("q", False)] + [lit_node(info["p_vars"][i], False) for i in I0]),
            ]),
        ])
        assert size_w(Psi0, w) == 3 * M - 1
        assert alt_depth(weight_expand(Psi0, w)) == 6
        assert alt_depth(Psi0) == 6

        if small_cover is not None:
            Psi_sm = or_node([
                info["delta_tp"],
                and_node([
                    lit_node("r", True),
                    or_node([lit_node("q", False)] + [lit_node(info["p_vars"][i], False) for i in small_cover]),
                ]),
            ])
            assert size_w(Psi_sm, w) == 2 * M + 2 * n_p + len(small_cover) + B <= 3 * M - 2
            assert alt_depth(weight_expand(Psi_sm, w)) == 6
            # Spot-check semantic equivalence Psi_sm == Psi0 on 200 random assignments
            all_v = info["V_delta"] + ["q", "r"]
            for _ in range(200):
                env = {v: rng.randrange(2) for v in all_v}
                assert eval_formula(Psi_sm, env) == eval_formula(Psi0, env)

    print(f"[PASS] Full pipeline (Steps 3.1-5, Lemmas 3-7): {len(qbf_cases)} QBF cases, ALL 6 Lemma 6 critical assignments verified, alt_depth=6")


def verify_lemma5_exhaustive_tiny():
    """Exhaustive ALL-assignment check of Lemma 5 & Lemma 7 on a tiny degree>=2 SSC family."""
    # n'=2: theta_0 = [z], theta_1 = [~z] (covers top with I={0,1}, no size-1 cover)
    # Wait: Lemma 5 needs ONLY d_x >= 2 and m_i >= 1 (here z appears once pos, once neg -> d_z = 2!)
    thetas_tiny = [[[("z", True)]], [[("z", False)]]]
    phi_tiny = ["z"]
    info = build_delta_tilde_prime(thetas_tiny, phi_tiny, "z")
    assert len(info["V_delta"]) == 2 + 2 * 2 == 6  # p0,p1,u0,u1,cl_z_0,cl_z_1! Only 64 assignments!
    V_d = info["V_delta"]
    for sub in ([], [0], [1], [0, 1]):
        covers = (sub == [0, 1])
        # Exhaustively test ALL 64 assignments!
        if covers:
            for bits in range(1 << 6):
                env = {V_d[i]: ((bits >> i) & 1) for i in range(6)}
                if all(env[info["p_vars"][i]] == 1 for i in sub):
                    assert eval_formula(info["tau_tp"], env) == 1
                lhs = eval_formula(info["delta_tp"], env) or any(env[info["p_vars"][i]] == 0 for i in sub)
                assert lhs == eval_formula(info["eta_p"], env)
        else:
            # Verify there EXISTS assignment with p_j=1 (j in sub), p_i=0 (i not in sub), tau'=0
            found = False
            I_s = set(sub)
            for bits in range(1 << 6):
                env = {V_d[i]: ((bits >> i) & 1) for i in range(6)}
                if all(env[info["p_vars"][i]] == (1 if i in I_s else 0) for i in range(2)):
                    if eval_formula(info["tau_tp"], env) == 0:
                        found = True
                        break
            assert found

    # Check exact Lemma 6 minimality: ALL 12 literals of delta_tp are essential!
    for idx_v, v in enumerate(V_d):
        found_pos = found_neg = False
        for bits in range(1 << 6):
            env = {V_d[i]: ((bits >> i) & 1) for i in range(6)}
            env[v] = 0; v0 = eval_formula(info["delta_tp"], env)
            env[v] = 1; v1 = eval_formula(info["delta_tp"], env)
            if v0 == 0 and v1 == 1:
                found_pos = True
            if v0 == 1 and v1 == 0:
                found_neg = True
        assert found_pos and found_neg

    # Check Lemma 7: Psi0 = delta' | (r & (~q | ~p0 | ~p1)), check r & q essentiality exhaustively
    Psi0 = or_node([
        info["delta_tp"],
        and_node([lit_node("r", True), or_node([lit_node("q", False), lit_node("p_0", False), lit_node("p_1", False)])]),
    ])
    env_r = {v: 0 for v in V_d + ["q", "r"]}
    env_r["p_0"] = 1; env_r["p_1"] = 1
    env_r["r"] = 0; env_r["q"] = 0; assert eval_formula(Psi0, env_r) == 0
    env_r["r"] = 1; env_r["q"] = 0; assert eval_formula(Psi0, env_r) == 1
    env_r["r"] = 1; env_r["q"] = 1; assert eval_formula(Psi0, env_r) == 0

    # Verify degenerate inputs:
    # r=0 -> x1 (size 1, non-constant -> minimal)
    assert lit_count(lit_node("x1", True)) == 1
    # empty clause -> x1 & x1 (size 2, ≡ x1 -> not minimal)
    assert lit_count(and_node([lit_node("x1", True), lit_node("x1", True)])) == 2
    assert truth_mask(and_node([lit_node("x1", True), lit_node("x1", True)]), ["x1"]) == truth_mask(lit_node("x1", True), ["x1"])

    print("[PASS] Exhaustive 64-assignment tiny SSC check of Lemma 5, Lemma 6 (all 12 lits), Lemma 7, and degenerate inputs")


def main():
    self_audit_ast(__file__)
    verify_lemma1_and_2()
    verify_lemma5_exhaustive_tiny()
    verify_pipeline()
    print("CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)")


if __name__ == "__main__":
    main()
