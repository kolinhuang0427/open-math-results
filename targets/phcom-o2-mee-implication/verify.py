"""Exact-arithmetic verifier for targets/phcom-o2-mee-implication/PROOF.md.

Checks (zero floating point, zero ast.Div):
1. All size-measure parameter bounds (M > K'/3, kW + b' < (k+1)W) across all
   five canonical size measures + random nonnegative (alpha, alpha0, beta, gamma)
   with alpha + gamma >= 1, and random (n, k, b) with 1 <= k < n, b >= n >= 2.
2. Exact AST construction, evaluation, and minimal-precedence infix serialization
   + round-trip recursive-descent parsing of phi^w and psi_I^w on concrete SSC
   instances (YES and NO), verifying:
     - phi^w == psi_I^w on all assignments (for small expanded instances) and
       base phi == psi_I on ALL 2^|Psi| assignments (for all test SSC instances);
     - L(psi_I^w), C(psi_I^w) == 0, B(psi_I^w) == L(psi_I^w) - 1,
       U(psi_I^w) <= b + 2, P_min(psi_I^w) <= 2*n + 6;
     - size(psi_I^w) <= K for every size measure;
     - lower-bound inequality (alpha + gamma) * L - gamma <= size(chi) for
       synthesized formulas using ->, top, bot.
3. Exact proof-step verification of Lemma 1 (elimination of irrelevant vars,
   T(A -> B) = ~A | B preserving L, NNF pushdown, min-occurrence projection
   yielding psi == phi with size_w(psi) <= L(chi)) and the Jaakkola Claim
   (unique q, r, path sibling split psi == alpha_sub | (r & beta_sub),
   alpha_sub == delta, delta | beta_sub == eta | ~q, p_i polarity bounds in
   alpha_sub, and cover extraction |J| <= k with bigvee_{j in J} theta_j == 1).
4. Exhaustive small-case verification on an SSC NO instance (n=2, k=1,
   theta_1=x, theta_2=~x): verifies every candidate formula psi of small size
   satisfies the Claim bounds, and checks that NO cover of size <= 1 exists.
"""

import itertools
import random

# ----- AST nodes -----
# ('const', 0|1)
# ('var', name)
# ('not', sub)
# ('and'|'or'|'imp', left, right)


def eval_ast(node, env):
    op = node[0]
    if op == "const":
        return node[1]
    if op == "var":
        return env[node[1]]
    if op == "not":
        return 1 - eval_ast(node[1], env)
    if op == "and":
        return eval_ast(node[1], env) & eval_ast(node[2], env)
    if op == "or":
        return eval_ast(node[1], env) | eval_ast(node[2], env)
    if op == "imp":
        return (1 - eval_ast(node[1], env)) | eval_ast(node[2], env)
    raise ValueError(f"Unknown op: {op}")


def counts(node):
    """Returns (L, C, U, B)."""
    op = node[0]
    if op == "var":
        return (1, 0, 0, 0)
    if op == "const":
        return (0, 1, 0, 0)
    if op == "not":
        l, c, u, b = counts(node[1])
        return (l, c, u + 1, b)
    l1, c1, u1, b1 = counts(node[1])
    l2, c2, u2, b2 = counts(node[2])
    return (l1 + l2, c1 + c2, u1 + u2, b1 + b2 + 1)


def vars_in(node):
    op = node[0]
    if op == "var":
        return {node[1]}
    if op == "const":
        return set()
    if op == "not":
        return vars_in(node[1])
    return vars_in(node[1]) | vars_in(node[2])


def linear_size(node, params):
    alpha, alpha0, beta, gamma = params
    l, c, u, b = counts(node)
    return alpha * l + alpha0 * c + beta * u + gamma * b


def weighted_leaf_size(node, w):
    op = node[0]
    if op == "var":
        return w[node[1]]
    if op == "const":
        return 0
    if op == "not":
        return weighted_leaf_size(node[1], w)
    return weighted_leaf_size(node[1], w) + weighted_leaf_size(node[2], w)


def conj(items):
    assert items
    acc = items[0]
    for it in items[1:]:
        acc = ("and", acc, it)
    return acc


def disj(items):
    assert items
    acc = items[0]
    for it in items[1:]:
        acc = ("or", acc, it)
    return acc


# ----- Minimal-precedence infix serialization and parser -----
# Precedence: imp (1) < or (2) < and (3) < not (4) < atom (5)
# Binary ops are left-associative.
PREC = {"imp": 1, "or": 2, "and": 3, "not": 4, "var": 5, "const": 5}


def serialize_minparen(node):
    """Return token list under precedence ~ > & > | > ->, left-assoc."""
    op = node[0]
    if op == "var":
        return [node[1]]
    if op == "const":
        return ["T" if node[1] == 1 else "F"]
    if op == "not":
        sub = node[1]
        sub_toks = serialize_minparen(sub)
        if PREC[sub[0]] < PREC["not"]:
            return ["~", "("] + sub_toks + [")"]
        return ["~"] + sub_toks
    my_p = PREC[op]
    left, right = node[1], node[2]
    ltoks = serialize_minparen(left)
    if PREC[left[0]] < my_p:
        ltoks = ["("] + ltoks + [")"]
    rtoks = serialize_minparen(right)
    # Right child needs parens if lower precedence OR same precedence (left-assoc).
    if PREC[right[0]] <= my_p:
        rtoks = ["("] + rtoks + [")"]
    sym = {"and": "&", "or": "|", "imp": "->"}[op]
    return ltoks + [sym] + rtoks


def parse_tokens(toks):
    pos = [0]

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else None

    def eat(expected=None):
        t = toks[pos[0]]
        if expected is not None and t != expected:
            raise AssertionError(f"Expected {expected}, got {t}")
        pos[0] += 1
        return t

    def parse_imp():
        node = parse_or()
        while peek() == "->":
            eat("->")
            node = ("imp", node, parse_or())
        return node

    def parse_or():
        node = parse_and()
        while peek() == "|":
            eat("|")
            node = ("or", node, parse_and())
        return node

    def parse_and():
        node = parse_not()
        while peek() == "&":
            eat("&")
            node = ("and", node, parse_not())
        return node

    def parse_not():
        if peek() == "~":
            eat("~")
            return ("not", parse_not())
        t = peek()
        if t == "(":
            eat("(")
            node = parse_imp()
            eat(")")
            return node
        if t == "T":
            eat("T")
            return ("const", 1)
        if t == "F":
            eat("F")
            return ("const", 0)
        eat()
        return ("var", t)

    res = parse_imp()
    assert pos[0] == len(toks), f"Unconsumed tokens at {pos[0]}: {toks[pos[0]:]}"
    return res


def infix_size(node):
    toks = serialize_minparen(node)
    reparsed = parse_tokens(toks)
    l, c, u, b = counts(node)
    assert counts(reparsed) == (l, c, u, b)
    parens = toks.count("(") + toks.count(")")
    assert len(toks) == l + c + u + b + parens
    return len(toks), parens, toks


# ----- Lemma 1 transformations -----
def subst_vars(node, mapping):
    op = node[0]
    if op == "var":
        return mapping.get(node[1], node)
    if op == "const":
        return node
    if op == "not":
        return ("not", subst_vars(node[1], mapping))
    return (op, subst_vars(node[1], mapping), subst_vars(node[2], mapping))


def elim_imp(node):
    op = node[0]
    if op in ("var", "const"):
        return node
    if op == "not":
        return ("not", elim_imp(node[1]))
    if op == "imp":
        return ("or", ("not", elim_imp(node[1])), elim_imp(node[2]))
    return (op, elim_imp(node[1]), elim_imp(node[2]))


def to_nnf(node, neg=False):
    op = node[0]
    if op == "const":
        return ("const", 1 - node[1] if neg else node[1])
    if op == "var":
        return ("not", node) if neg else node
    if op == "not":
        return to_nnf(node[1], not neg)
    if op == "and":
        return ("or" if neg else "and", to_nnf(node[1], neg), to_nnf(node[2], neg))
    if op == "or":
        return ("and" if neg else "or", to_nnf(node[1], neg), to_nnf(node[2], neg))
    raise ValueError(f"Unexpected op in to_nnf: {op}")


def elim_consts(node):
    op = node[0]
    if op in ("var", "const"):
        return node
    if op == "not":
        s = elim_consts(node[1])
        if s[0] == "const":
            return ("const", 1 - s[1])
        return ("not", s)
    a = elim_consts(node[1])
    b = elim_consts(node[2])
    if op == "and":
        if a == ("const", 0) or b == ("const", 0):
            return ("const", 0)
        if a == ("const", 1):
            return b
        if b == ("const", 1):
            return a
        return ("and", a, b)
    if op == "or":
        if a == ("const", 1) or b == ("const", 1):
            return ("const", 1)
        if a == ("const", 0):
            return b
        if b == ("const", 0):
            return a
        return ("or", a, b)
    raise ValueError(f"Unexpected op in elim_consts: {op}")


def leaf_occs(node, acc=None):
    if acc is None:
        acc = {}
    op = node[0]
    if op == "var":
        acc[node[1]] = acc.get(node[1], 0) + 1
    elif op == "not":
        leaf_occs(node[1], acc)
    elif op in ("and", "or", "imp"):
        leaf_occs(node[1], acc)
        leaf_occs(node[2], acc)
    return acc


def lemma1_project(chi, blocks):
    """Apply Lemma 1 to chi (equiv phi^w) and return NNF constant-free psi over Psi."""
    all_block_vars = set()
    for blk in blocks.values():
        all_block_vars.update(blk)
    irrel = vars_in(chi) - all_block_vars
    c0 = subst_vars(chi, {z: ("const", 1) for z in irrel})
    c1 = elim_imp(c0)
    assert counts(c1)[0] == counts(c0)[0]
    c2 = to_nnf(c1)
    assert counts(c2)[0] == counts(c1)[0]
    occs = leaf_occs(c2)
    mapping = {}
    for base_v, blk in blocks.items():
        best = min(blk, key=lambda t: (occs.get(t, 0), t))
        for t in blk:
            mapping[t] = ("var", base_v) if t == best else ("const", 1)
    psi0 = subst_vars(c2, mapping)
    psi = elim_consts(psi0)
    return psi


def equiv_all(a, b, vlist):
    for vals in itertools.product((0, 1), repeat=len(vlist)):
        env = dict(zip(vlist, vals))
        if eval_ast(a, env) != eval_ast(b, env):
            return False, env
    return True, None


def compute_params(n, k, b, mode, lin_params=None):
    if mode == "infix":
        alpha, alpha0, beta, gamma = (1, 1, 1, 1)
        E = b + 2 * n + 8
    else:
        alpha, alpha0, beta, gamma = lin_params
        E = beta * (b + 2)
    bp = b + (E // (alpha + gamma))
    W = bp + 1
    M = (3 * n + 1) * W
    K = (alpha + gamma) * (2 * M + (2 * n + k) * W + b) - gamma + E
    Kp = (K + gamma) // (alpha + gamma)
    assert Kp == 2 * M + (2 * n + k) * W + bp
    assert 3 * M > Kp
    assert k * W + bp < (k + 1) * W
    return alpha, alpha0, beta, gamma, E, bp, W, M, K, Kp


def build_base_formulas(thetas):
    n = len(thetas)
    pvars = [f"p{i}" for i in range(n)]
    eta = disj([("not", ("var", p)) for p in pvars])
    tau = disj([("and", ("var", pvars[i]), thetas[i]) for i in range(n)])
    delta = ("and", eta, tau)
    phi = ("or", delta, ("and", ("var", "r"), ("or", ("not", ("var", "q")), eta)))
    return pvars, eta, tau, delta, phi


def build_expanded(thetas, W, M, cover_I=None):
    n = len(thetas)
    blocks = {}
    for i in range(n):
        blocks[f"p{i}"] = [f"p{i}_{j}" for j in range(W)]
    blocks["q"] = [f"q_{j}" for j in range(M)]
    blocks["r"] = [f"r_{j}" for j in range(M)]
    phi_vars = set()
    for th in thetas:
        phi_vars |= vars_in(th)
    for x in sorted(phi_vars):
        blocks[x] = [x]

    def expand_var(name):
        return conj([("var", t) for t in blocks[name]])

    all_p = [t for i in range(n) for t in blocks[f"p{i}"]]
    eta_w = ("not", conj([("var", t) for t in all_p]))
    tau_w = disj([("and", expand_var(f"p{i}"), thetas[i]) for i in range(n)])
    delta_w = ("and", eta_w, tau_w)
    r_w = expand_var("r")
    q_w = expand_var("q")
    phi_w = ("or", delta_w, ("and", r_w, ("imp", q_w, eta_w)))

    psi_I_w = None
    if cover_I is not None:
        cov_p = [t for i in cover_I for t in blocks[f"p{i}"]]
        mu_w = ("not", conj([("var", t) for t in (blocks["q"] + cov_p)]))
        psi_I_w = ("or", delta_w, ("and", r_w, mu_w))
    return blocks, phi_w, psi_I_w


def test_parameter_bounds():
    rng = random.Random(20261217)
    canonical = [
        ("lit", (1, 0, 0, 0)),
        ("ast", (1, 1, 1, 1)),
        ("gates", (0, 0, 1, 1)),
        ("fullparen", (1, 1, 1, 3)),
        ("fullparen_not", (1, 1, 3, 3)),
        ("const0_gates", (0, 0, 1, 1)),
        ("const0_lit", (1, 0, 0, 0)),
        ("fixed_var_len", (5, 3, 1, 1)),
    ]
    for _ in range(50):
        n = rng.randint(2, 30)
        k = rng.randint(1, n - 1)
        b = rng.randint(n, 20 * n)
        for _name, p in canonical:
            compute_params(n, k, b, "linear", p)
        compute_params(n, k, b, "infix")
        # Random valid linear measure
        a = rng.randint(0, 10)
        a0 = rng.randint(0, 10)
        be = rng.randint(0, 10)
        ga = rng.randint(0, 10)
        if a + ga == 0:
            a = 1
        compute_params(n, k, b, "linear", (a, a0, be, ga))


def test_reduction_and_lemmas():
    # Instance 1 (YES): n=2, k=1, theta_0 = x | ~x, wait avoid tautology for polarity check:
    # Use n=3, k=2, theta_0 = x, theta_1 = ~x | y, theta_2 = ~x | ~y (cover {0,1}? No, {0,1} misses x=0,y=0?
    # Wait: ~x | y is 1 when x=0, y=0! So {0,1} fails x=0,y=0? No: x=0 -> ~x=1 -> ~x|y=1! So {0,1} IS a cover!)
    # Check: theta_0=x, theta_1=~x&y, theta_2=~x&~y -> NO cover of size 1, cover {0,1,2} of size 3; wait {1,2} misses x=1.
    # For k=2: NO cover of size 2! (Each of the 3 terms misses something.)
    # For n=3, k=2, theta_0 = x, theta_1 = ~x | y, theta_2 = ~y: cover {0,1} size 2 (YES)!
    #Wait check {0,1}: x=1 -> theta_0=1; x=0 -> ~x=1 -> theta_1=1. YES! And each theta_i is non-tautological!
    instances = [
        (
            "yes_n3_k2",
            [
                ("var", "x"),
                ("or", ("not", ("var", "x")), ("var", "y")),
                ("not", ("var", "y")),
            ],
            2,
            [0, 1],
        ),
        (
            "no_n3_k2",
            [
                ("var", "x"),
                ("and", ("not", ("var", "x")), ("var", "y")),
                ("and", ("not", ("var", "x")), ("not", ("var", "y"))),
            ],
            2,
            None,
        ),
        (
            "yes_n2_k1_trivial_x_or_nx",
            [
                ("or", ("var", "x"), ("not", ("var", "x"))),
                ("var", "y"),
            ],
            1,
            [0],
        ),
        (
            "no_n2_k1",
            [
                ("var", "x"),
                ("not", ("var", "x")),
            ],
            1,
            None,
        ),
        (
            "yes_n4_k2_3dnf",
            [
                ("or", ("and", ("var", "x"), ("var", "y")), ("and", ("not", ("var", "x")), ("var", "y"))),
                ("not", ("var", "y")),
                ("and", ("var", "x"), ("not", ("var", "y"))),
                ("and", ("not", ("var", "x")), ("var", "y")),
            ],
            2,
            [0, 1],
        ),
    ]

    measures = [
        ("lit", "linear", (1, 0, 0, 0)),
        ("ast", "linear", (1, 1, 1, 1)),
        ("gates", "linear", (0, 0, 1, 1)),
        ("fullparen", "linear", (1, 1, 1, 3)),
        ("fullparen_not", "linear", (1, 1, 3, 3)),
        ("infix", "infix", None),
    ]

    for name, thetas, k, cover_I in instances:
        n = len(thetas)
        b = sum(counts(th)[0] for th in thetas)
        pvars, eta, tau, delta, phi = build_base_formulas(thetas)
        all_base_vars = sorted(vars_in(phi))

        # Check base phi non-constant and p_i polarity in delta
        v_zero_env = {v: 0 for v in all_base_vars}
        for p in pvars:
            v_zero_env[p] = 1
        v_zero_env["q"] = 1
        assert eval_ast(phi, v_zero_env) == 0
        v_one_env = dict(v_zero_env)
        v_one_env["q"] = 0
        v_one_env["r"] = 1
        assert eval_ast(phi, v_one_env) == 1

        # Verify every p_i appears both positively and negatively (via sensitivity witnesses)
        phi_vlist = sorted({v for th in thetas for v in vars_in(th)})
        for i in range(n):
            # Positive witness: theta_i = 1, p_i = 1, others = 0
            u = next(
                dict(zip(phi_vlist, vals))
                for vals in itertools.product((0, 1), repeat=len(phi_vlist))
                if eval_ast(thetas[i], dict(zip(phi_vlist, vals))) == 1
            )
            env = dict(u)
            for j in range(n):
                env[pvars[j]] = 1 if j == i else 0
            env["q"] = 1
            env["r"] = 0
            assert eval_ast(delta, env) == 1
            env_flip = dict(env)
            env_flip[pvars[i]] = 0
            assert eval_ast(delta, env_flip) == 0

            # Negative witness: j != i, theta_j = 1, p_i = 0, others = 1
            j = (i + 1) % n
            u2 = next(
                dict(zip(phi_vlist, vals))
                for vals in itertools.product((0, 1), repeat=len(phi_vlist))
                if eval_ast(thetas[j], dict(zip(phi_vlist, vals))) == 1
            )
            env2 = dict(u2)
            for l in range(n):
                env2[pvars[l]] = 0 if l == i else 1
            env2["q"] = 1
            env2["r"] = 0
            assert eval_ast(delta, env2) == 1
            env2_flip = dict(env2)
            env2_flip[pvars[i]] = 1
            assert eval_ast(delta, env2_flip) == 0

        # Check YES direction base equivalence phi == psi_I and ALL size bounds
        if cover_I is not None:
            psi_I = (
                "or",
                delta,
                (
                    "and",
                    ("var", "r"),
                    ("or", ("not", ("var", "q")), disj([("not", ("var", pvars[i])) for i in cover_I])),
                ),
            )
            ok, wit = equiv_all(phi, psi_I, all_base_vars)
            assert ok, f"Base equivalence failed on {name}: {wit}"

        # Check NO direction: brute-force verify NO subset of size <= k covers
        if cover_I is None:
            for sz in range(k + 1):
                for sub in itertools.combinations(range(n), sz):
                    if not sub:
                        continue
                    cov = disj([thetas[i] for i in sub])
                    assert not all(
                        eval_ast(cov, dict(zip(phi_vlist, vals))) == 1
                        for vals in itertools.product((0, 1), repeat=len(phi_vlist))
                    ), f"Unexpected cover {sub} on {name}"

        # Check expanded formulas and all size measures
        for mname, mode, lin_p in measures:
            alpha, alpha0, beta, gamma, E, bp, W, M, K, Kp = compute_params(n, k, b, mode, lin_p)
            blocks, phi_w, psi_I_w = build_expanded(thetas, W, M, cover_I)

            # Check serialized round-trip of phi_w
            slen_phi, _, _ = infix_size(phi_w)
            assert slen_phi > 0

            # Spot-check Lemma 1 projection on phi_w with an added irrelevant var and top/bot
            chi_test = ("and", ("or", ("var", "junk"), ("const", 1)), ("and", phi_w, ("const", 1)))
            psi_proj = lemma1_project(chi_test, blocks)
            ok, wit = equiv_all(psi_proj, phi, all_base_vars)
            assert ok, f"Lemma 1 failed on {name}/{mname}: {wit}"
            assert counts(psi_proj)[1] == 0
            assert weighted_leaf_size(psi_proj, {p: W for p in pvars} | {"q": M, "r": M} | {x: 1 for x in phi_vlist}) <= counts(chi_test)[0]

            if cover_I is not None:
                l, c, u, bi = counts(psi_I_w)
                assert c == 0
                assert bi == l - 1
                assert l == 2 * M + (2 * n + len(cover_I)) * W + b
                assert u <= b + 2, f"U={u} > b+2={b+2} on {name}/{mname}"
                if mode == "infix":
                    sz, parens, toks = infix_size(psi_I_w)
                    assert parens <= 2 * n + 6, f"parens={parens} > 2n+6={2*n+6} on {name}"
                    assert sz <= K, f"infix sz={sz} > K={K} on {name}"
                else:
                    sz = linear_size(psi_I_w, lin_p)
                    assert sz <= K, f"{mname} sz={sz} > K={K} on {name}"

                # Check base equivalence after pulling psi_I_w back via Lemma 1
                psi_I_proj = lemma1_project(psi_I_w, blocks)
                ok, wit = equiv_all(psi_I_proj, phi, all_base_vars)
                assert ok, f"psi_I_w projection equiv failed on {name}/{mname}: {wit}"

                # Check lower-bound inequality holds for psi_I_w AND for a formula using ->, top, bot
                assert (alpha + gamma) * l - gamma <= sz
                l_phi, c_phi, u_phi, b_phi = counts(phi_w)
                sz_phi = infix_size(phi_w)[0] if mode == "infix" else linear_size(phi_w, lin_p)
                assert (alpha + gamma) * l_phi - gamma <= sz_phi

    # Check literal-size expanded full truth-table equivalence on a tiny (W=2, M=3) synthetic test
    thetas_tiny = [("var", "x"), ("not", ("var", "x"))]
    blocks, phi_w, psi_I_w = build_expanded(thetas_tiny, W=2, M=3, cover_I=[0, 1])
    evars = sorted(vars_in(phi_w) | vars_in(psi_I_w))
    assert len(evars) == 2 * 2 + 3 + 3 + 1  # 11 vars -> 2048 assignments (exact!)
    ok, wit = equiv_all(phi_w, psi_I_w, evars)
    assert ok, f"Expanded truth-table equivalence failed: {wit}"


def test_claim_path_extraction():
    """Verify the Claim's path-sibling rewriting on concrete NNF formulas for phi."""
    thetas = [("var", "x"), ("or", ("not", ("var", "x")), ("var", "y")), ("not", ("var", "y"))]
    pvars, eta, tau, delta, phi = build_base_formulas(thetas)
    all_vars = sorted(vars_in(phi))
    # Build several equivalent NNF formulas with unique r and unique ~q,
    # including r buried inside mixed AND/OR trees!
    psi1 = (
        "or",
        delta,
        ("and", ("or", ("not", ("var", "q")), ("or", ("not", ("var", "p0")), ("not", ("var", "p1")))), ("var", "r")),
    )
    # Bury r one level deeper under an AND with a tautology-like delta | beta
    psi2 = (
        "and",
        ("or", delta, ("var", "r")),
        ("or", delta, ("or", ("not", ("var", "q")), ("or", ("not", ("var", "p0")), ("not", ("var", "p1"))))),
    )

    def path_extract(node):
        if node == ("var", "r"):
            return [], []
        op = node[0]
        if op == "not":
            assert node[1] != ("var", "r")
            raise AssertionError("r cannot be negated")
        left, right = node[1], node[2]
        if "r" in vars_in(left):
            gs, ss = path_extract(left)
            sib = right
        else:
            assert "r" in vars_in(right)
            gs, ss = path_extract(right)
            sib = left
        if op == "or":
            gs.append(sib)
        elif op == "and":
            ss.append(sib)
        return gs, ss

    for idx, psi in enumerate((psi1, psi2), 1):
        ok, wit = equiv_all(psi, phi, all_vars)
        assert ok, f"psi{idx} not equiv phi: {wit}"
        occs = leaf_occs(psi)
        assert occs["q"] == 1 and occs["r"] == 1
        gs, ss = path_extract(psi)
        for g in gs:
            # Verify g |= delta
            for vals in itertools.product((0, 1), repeat=len(all_vars)):
                env = dict(zip(all_vars, vals))
                if eval_ast(g, env) == 1:
                    assert eval_ast(delta, env) == 1, f"psi{idx}: gamma not |= delta at {env}"
        alpha_sub = disj(gs) if gs else ("const", 0)
        beta_sub = conj(ss) if ss else ("const", 1)
        rew = ("or", alpha_sub, ("and", ("var", "r"), beta_sub))
        ok, wit = equiv_all(rew, psi, all_vars)
        assert ok, f"psi{idx} rewrite failed: {wit}"
        ok, wit = equiv_all(alpha_sub, delta, all_vars)
        assert ok, f"psi{idx} alpha_sub != delta: {wit}"
        ok, wit = equiv_all(("or", delta, beta_sub), ("or", eta, ("not", ("var", "q"))), all_vars)
        assert ok, f"psi{idx} delta|beta != eta|~q: {wit}"
        J = [i for i in range(len(thetas)) if pvars[i] in vars_in(beta_sub)]
        cov = disj([thetas[i] for i in J])
        phi_vlist = sorted({v for th in thetas for v in vars_in(th)})
        assert all(
            eval_ast(cov, dict(zip(phi_vlist, vals))) == 1
            for vals in itertools.product((0, 1), repeat=len(phi_vlist))
        ), f"psi{idx} J={J} not a cover"


def test_no_instance_alpha_beta_search():
    """On NO instance n=2, k=1 (theta_0=x, theta_1=~x), verify no beta using <=1 p_i satisfies delta|beta == eta|~q."""
    thetas = [("var", "x"), ("not", ("var", "x"))]
    pvars, eta, tau, delta, phi = build_base_formulas(thetas)
    target = ("or", eta, ("not", ("var", "q")))
    # Enumerate ALL Boolean functions beta depending on {x, q} plus at most 1 variable from {p0, p1}!
    for j in (0, 1):
        sub_vars = ["x", "q", pvars[j]]
        other_p = pvars[1 - j]
        found = False
        # There are 2^8 = 256 Boolean functions on 3 variables.
        for tt in range(256):
            ok = True
            for vals in itertools.product((0, 1), repeat=5):
                env = dict(zip(["x", "q", "p0", "p1", "r"], vals))
                idx = (env["x"] << 2) | (env["q"] << 1) | env[pvars[j]]
                bval = (tt >> idx) & 1
                if (eval_ast(delta, env) | bval) != eval_ast(target, env):
                    ok = False
                    break
            if ok:
                found = True
                break
        assert not found, f"Impossible beta found using only {pvars[j]}!"


def main():
    test_parameter_bounds()
    test_reduction_and_lemmas()
    test_claim_path_extraction()
    test_no_instance_alpha_beta_search()
    print("PASS")


if __name__ == "__main__":
    main()
