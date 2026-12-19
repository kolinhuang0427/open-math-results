"""Exact integer/Boolean verifier for PROOF_MEE3.md (MEE_3 many-one Sigma_2^p-completeness).

No floating-point arithmetic, no ast.Div. Run with:
    python3 -B -W error -u targets/phcom-l22-mee-depth4/verify_mee3.py
"""

import ast
import itertools
from pathlib import Path


# NNF AST: ('lit', name, pos: bool) | ('and', tuple) | ('or', tuple)
def lit(name, pos=True):
    return ("lit", name, pos)


def neg_lit(node):
    assert node[0] == "lit"
    return ("lit", node[1], not node[2])


def band(children):
    children = tuple(children)
    assert len(children) >= 2
    return ("and", children)


def bor(children):
    children = tuple(children)
    assert len(children) >= 2
    return ("or", children)


def eval_f(node, env):
    tag = node[0]
    if tag == "lit":
        v = env[node[1]]
        return v if node[2] else (not v)
    if tag == "and":
        return all(eval_f(c, env) for c in node[1])
    if tag == "or":
        return any(eval_f(c, env) for c in node[1])
    raise ValueError(tag)


def size_f(node):
    if node[0] == "lit":
        return 1
    return sum(size_f(c) for c in node[1])


def depth_f(node):
    if node[0] == "lit":
        return 0
    tag = node[0]
    # Enforce strict alternation (no adjacent identical gates)
    for c in node[1]:
        assert c[0] != tag, f"non-alternating {tag} inside {tag}"
    return 1 + max(depth_f(c) for c in node[1])


def dual_f(node):
    if node[0] == "lit":
        return neg_lit(node)
    new_tag = "or" if node[0] == "and" else "and"
    return (new_tag, tuple(dual_f(c) for c in node[1]))


def eval_D0(terms, env):
    return any(all(env[v] if p else (not env[v]) for (v, p) in t) for t in terms)


def build_base(terms, n, I):
    # terms: list of list of (var_name, pos)
    disj = []
    for t in terms:
        disj.append(band([lit("z1"), lit("z2"), lit("z3")] + [lit(v, p) for v, p in t]))
    for i in range(1, n + 1):
        disj.append(band([lit("z1"), lit("z2"), lit(f"x{i}"), lit(f"y{i}", False)]))
    eta = bor([lit(f"x{i}", False) for i in range(1, n + 1)])
    disj.append(band([bor([lit("z1", False), lit("z2", False)]), eta]))
    clause_mu = [lit("q", False)] + [lit(f"x{i}", False) for i in I] + [lit("z3", False)]
    disj.append(band([lit("r"), bor(clause_mu)]))
    return bor(disj)


def build_expanded(terms, n, k, I, override_weights=None):
    m = len(terms)
    L_D0 = sum(len(t) for t in terms)
    b = L_D0 + 3 * m + 3 * n + 3
    if override_weights is None:
        W = b + 1
        M = (3 * n + 1) * W
    else:
        W, M = override_weights
    K = 2 * M + (2 * n + k) * W + b
    disj = []
    for t in terms:
        disj.append(band([lit("z1"), lit("z2"), lit("z3")] + [lit(v, p) for v, p in t]))
    for i in range(1, n + 1):
        disj.append(
            band(
                [lit("z1"), lit("z2"), lit(f"y{i}", False)]
                + [lit(f"x{i}_{u}") for u in range(W)]
            )
        )
    eta_w = bor([lit(f"x{i}_{u}", False) for i in range(1, n + 1) for u in range(W)])
    disj.append(band([bor([lit("z1", False), lit("z2", False)]), eta_w]))
    clause_mu = (
        [lit(f"q_{u}", False) for u in range(M)]
        + [lit(f"x{i}_{u}", False) for i in I for u in range(W)]
        + [lit("z3", False)]
    )
    disj.append(band([lit(f"r_{u}") for u in range(M)] + [bor(clause_mu)]))
    return bor(disj), K, b, W, M


def check_instance(name, phi_vars, terms, n, k, expected_yes):
    # Verify C = {y1..yn} is an implicant of D0
    extra = [v for v in phi_vars if v not in {f"y{i}" for i in range(1, n + 1)}]
    for vals in itertools.product((False, True), repeat=len(extra)):
        env = {f"y{i}": True for i in range(1, n + 1)}
        env.update(zip(extra, vals))
        assert eval_D0(terms, env), f"{name}: C does not imply D0 at {env}"

    # Find all implicant cores of size <= k
    cores = []
    for r in range(k + 1):
        for I in itertools.combinations(range(1, n + 1), r):
            Iset = set(I)
            free = [v for v in phi_vars if v not in {f"y{i}" for i in Iset}]
            ok = True
            for vals in itertools.product((False, True), repeat=len(free)):
                env = {f"y{i}": True for i in Iset}
                env.update(zip(free, vals))
                if not eval_D0(terms, env):
                    ok = False
                    break
            if ok:
                cores.append(I)
    assert (len(cores) > 0) == expected_yes, f"{name}: cores={cores} vs {expected_yes}"

    # Suite 1: Expanded depth=3, strict alternation, exact size, inequalities, De Morgan dual
    phi_w, K, b, W, M = build_expanded(terms, n, k, list(range(1, n + 1)))
    assert phi_w[0] == "or"
    assert depth_f(phi_w) == 3
    assert size_f(phi_w) == 2 * M + 3 * n * W + b
    assert K <= 2 * M + 3 * n * W - 1 < 2 * M + 3 * n * W < 3 * M
    assert k * W + b < (k + 1) * W

    dphi_w = dual_f(phi_w)
    assert dphi_w[0] == "and"
    assert depth_f(dphi_w) == 3
    assert size_f(dphi_w) == size_f(phi_w)

    # Check depth-3 witnesses for ALL cores (including I = () when k >= 0)
    for I in cores:
        psi_w, K2, _, _, _ = build_expanded(terms, n, k, list(I))
        assert K2 == K
        assert psi_w[0] == "or"
        assert depth_f(psi_w) == 3
        assert size_f(psi_w) == 2 * M + (2 * n + len(I)) * W + b <= K
        dpsi_w = dual_f(psi_w)
        assert dpsi_w[0] == "and" and depth_f(dpsi_w) == 3 and size_f(dpsi_w) <= K

    # Suite 2: Exhaustive truth-table equivalence of base phi vs psi_I for ALL subsets I
    base_vars = list(phi_vars) + [f"x{i}" for i in range(1, n + 1)] + ["z1", "z2", "z3", "q", "r"]
    phi_base = build_base(terms, n, list(range(1, n + 1)))
    assert depth_f(phi_base) == 3
    tt_phi = []
    envs = []
    for vals in itertools.product((False, True), repeat=len(base_vars)):
        env = dict(zip(base_vars, vals))
        envs.append(env)
        tt_phi.append(eval_f(phi_base, env))
    assert any(tt_phi) and not all(tt_phi)  # non-constant

    # Verify projection equivalence directly (with tiny weights W=2, M=2) on a subset / full if small
    if len(base_vars) <= 9:
        pw_s, _, _, Ws, Ms = build_expanded(terms, n, k, list(range(1, n + 1)), override_weights=(2, 2))
        for env in envs:
            e2 = dict(env)
            for i in range(1, n + 1):
                e2[f"x{i}_0"] = env[f"x{i}"]
                e2[f"x{i}_1"] = True
            for nm in ("q", "r"):
                e2[f"{nm}_0"] = env[nm]
                e2[f"{nm}_1"] = True
            assert eval_f(pw_s, e2) == eval_f(phi_base, env)

    # Check phi|_{r=0} == D and phi == psi_I iff I is an implicant core (for ALL I subseteq [n])
    core_set = set()
    for r in range(n + 1):
        for I in itertools.combinations(range(1, n + 1), r):
            free = [v for v in phi_vars if v not in {f"y{i}" for i in I}]
            if all(
                eval_D0(terms, {**{f"y{i}": True for i in I}, **dict(zip(free, vals))})
                for vals in itertools.product((False, True), repeat=len(free))
            ):
                core_set.add(I)
            psi_b = build_base(terms, n, list(I))
            eq = all(eval_f(psi_b, env) == tp for env, tp in zip(envs, tt_phi))
            assert eq == (I in core_set), f"{name}: I={I} eq={eq} in_core={I in core_set}"

    # Verify the depth-4 shortcut phi_4 = D v (r & (~q v (z1 & z2) v ~z3)) really IS equivalent to phi!
    D_node = bor(phi_base[1][:-1])
    phi4 = bor(list(phi_base[1][:-1]) + [band([lit("r"), bor([lit("q", False), band([lit("z1"), lit("z2")]), lit("z3", False)])])])
    assert depth_f(phi4) == 4
    assert all(eval_f(phi4, env) == tp for env, tp in zip(envs, tt_phi))

    # Suite 3: Verify ALL proof witness assignments explicitly on base phi and D
    # Step 2: rho_0 -> r & ~q
    for rv, qv in itertools.product((False, True), repeat=2):
        env = {v: False for v in phi_vars}
        for i in range(1, n + 1):
            env[f"x{i}"] = True
        env.update({"z1": False, "z2": False, "z3": True, "q": qv, "r": rv})
        assert eval_f(phi_base, env) == (rv and (not qv))

    # Step 3c / Step 5 polarity flip witnesses for D
    for i in range(1, n + 1):
        ep = {v: False for v in base_vars}
        ep.update({"z1": True, "z2": True, "z3": False, f"x{i}": True})
        assert eval_f(D_node, ep) is True
        ep[f"x{i}"] = False
        assert eval_f(D_node, ep) is False

        en = {v: False for v in base_vars}
        for j in range(1, n + 1):
            en[f"x{j}"] = (j != i)
        en.update({"z1": False, "z2": False, "z3": True})
        assert eval_f(D_node, en) is True
        en[f"x{i}"] = True
        assert eval_f(D_node, en) is False

    # Step 4: no single literal in Psi \ {r, ~r, q, ~q} implies D
    non_rq = [v for v in base_vars if v not in ("r", "q")]
    for vname in non_rq:
        for pos in (True, False):
            killed = any(
                (eval_f(lit(vname, pos), env) is True) and (eval_f(D_node, env) is False)
                for env in envs
            )
            assert killed, f"{name}: literal {(vname, pos)} implies D!"

    # Step 5: exhaustive check of ALL flat clauses B_q containing ~q over {~q, ~z3, +-z1, +-z2, +-x_j, +-y_a}
    # For EVERY subset J of size <= k, compute the exact set of literals forced False whenever D=0, q=1, eta=0, z3=1
    bad_envs = [
        env for env in envs
        if (not eval_f(D_node, env))
        and env["q"]
        and all(env[f"x{i}"] for i in range(1, n + 1))
        and env["z3"]
    ]
    assert len(bad_envs) > 0
    allowed_lits = set()
    for vname in non_rq:
        for pos in (True, False):
            if all(not eval_f(lit(vname, pos), env) for env in bad_envs):
                allowed_lits.add((vname, pos))
    expected_allowed = {("z3", False)} | {(f"x{i}", False) for i in range(1, n + 1)}
    assert allowed_lits == expected_allowed, f"{name}: allowed={allowed_lits}"

    # Verify for every J with |J| <= k: if J not in core_set, then B_q = ~q v ~z3 v bigvee_{j in J} ~x_j fails D v B_q == D v ~q v eta v ~z3
    for r in range(k + 1):
        for J in itertools.combinations(range(1, n + 1), r):
            Bq = bor([lit("q", False), lit("z3", False)] + [lit(f"x{j}", False) for j in J])
            covers = all(
                (eval_f(D_node, env) or eval_f(Bq, env)) == eval_f(phi_base, {**env, "r": True})
                for env in envs
            )
            assert covers == (J in core_set)


def main():
    # Suite 0: AST check (no float, no ast.Div)
    src = Path(__file__).read_text()
    tree = ast.parse(src)
    assert not any(isinstance(nd, ast.Div) for nd in ast.walk(tree))
    assert not any(
        isinstance(nd, ast.Constant) and isinstance(nd.value, float) for nd in ast.walk(tree)
    )

    instances = [
        # (name, phi_vars, terms, n, k, expected_yes)
        ("n2_k1_yes_core1", ["y1", "y2"], [[("y1", True)]], 2, 1, True),
        ("n2_k1_no_both", ["y1", "y2"], [[("y1", True), ("y2", True)]], 2, 1, False),
        ("n2_k0_no", ["y1", "y2"], [[("y1", True)], [("y2", True)]], 2, 0, False),
        ("n2_k1_yes_taut_hidden", ["y1", "y2"], [[("y1", True)], [("y1", False)]], 2, 1, True),
        ("n2_k0_yes_taut_hidden", ["y1", "y2"], [[("y1", True)], [("y1", False)]], 2, 0, True),
        ("n2_k1_no_extra_var", ["y1", "y2", "a"], [[("y1", True), ("a", True)], [("y2", True), ("a", False)]], 2, 1, False),
        ("n2_k1_yes_extra_var", ["y1", "y2", "a"], [[("y1", True), ("a", True)], [("y1", True), ("a", False)], [("y2", True), ("a", True)]], 2, 1, True),
        ("n3_k1_no_need2", ["y1", "y2", "y3"], [[("y1", True), ("y2", True)], [("y2", True), ("y3", True)]], 3, 1, False),
        ("n3_k2_yes_need2", ["y1", "y2", "y3"], [[("y1", True), ("y2", True)], [("y2", True), ("y3", True)]], 3, 2, True),
        ("n3_k2_no_need3", ["y1", "y2", "y3"], [[("y1", True), ("y2", True), ("y3", True)]], 3, 2, False),
        ("n3_k2_yes_resolution", ["y1", "y2", "y3", "a"], [[("y1", True), ("a", True)], [("y3", True), ("a", False)]], 3, 2, True),
        ("n3_k1_no_resolution", ["y1", "y2", "y3", "a"], [[("y1", True), ("a", True)], [("y3", True), ("a", False)]], 3, 1, False),
        ("n3_k1_no_not_y1_implies_D0", ["y1", "y2", "y3"], [[("y1", False)], [("y1", True), ("y2", True), ("y3", True)]], 3, 1, False),
        ("n3_k2_yes_not_y1_implies_D0", ["y1", "y2", "y3"], [[("y1", False)], [("y1", True), ("y2", True), ("y3", True)]], 3, 2, True),
    ]
    for inst in instances:
        check_instance(*inst)
        print(f"PASS {inst[0]}")

    # Suite 4: Brute-force test ALL single-occurrence top-AND Step 3c inequalities on n=2,3
    # Verify for n2_k1_no_both that NO CNF beta' with |var(beta') cap {x1,x2}| <= 1 satisfies D v beta' == phi|_{r=1}
    phi_vars = ["y1", "y2"]
    terms = [[("y1", True), ("y2", True)]]
    n = 2
    base_vars = ["y1", "y2", "x1", "x2", "z1", "z2", "z3", "q"]
    phi_b = build_base(terms, n, [1, 2])
    D_b = bor(phi_b[1][:-1])
    envs = [dict(zip(base_vars, vals)) for vals in itertools.product((False, True), repeat=len(base_vars))]
    # For each J in {(), (1,), (2,)}, test ALL clauses B_q containing ~q over allowed vars (2^(2*(6+|J|))? just test all clauses of size <= 5 and check B_q subset {~q, ~z3, ~x_j})
    for J in [(), (1,), (2,)]:
        avail = [(v, p) for v in (["y1", "y2", "z1", "z2", "z3"] + [f"x{j}" for j in J]) for p in (True, False)]
        # Any clause B_q in a valid beta' must satisfy: on every env with D=0 and phi|_{r=1}=0, B_q(env)=0!
        # (Because B_q is the only clause mentioning q, so on q=0 every other clause B_h is True when D=0!)
        for r in range(len(avail) + 1):
            for sub in itertools.combinations(avail, r):
                # Check if sub is satisfied on any env with D=0, q=1, eta=0, z3=1
                cls_lits = [("q", False)] + list(sub)
                ok_sound = True
                for env in envs:
                    if not eval_f(D_b, env) and not eval_f(phi_b, {**env, "r": True}):
                        if any((env[v] if p else not env[v]) for v, p in cls_lits):
                            ok_sound = False
                            break
                if ok_sound:
                    assert set(sub) <= {("z3", False)} | {(f"x{j}", False) for j in J}
    print("PASS Suite 4 exhaustive B_q clause soundness (n=2, all J of size <= 1)")
    print(f"ALL SUITES PASS ({len(instances)} instances + AST + exhaustive B_q)")


if __name__ == "__main__":
    main()
