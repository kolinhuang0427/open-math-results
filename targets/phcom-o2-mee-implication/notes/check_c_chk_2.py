"""Independent exact-arithmetic verifier for targets/phcom-o2-mee-implication.

Written solely from phcom.pdf ([*O2]/[*L22]), arXiv:2610.34516v1, and PROOF.md,
without reading the author's verify.py.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/phcom-o2-mee-implication/notes/check_c_chk_2.py
"""

import ast
import itertools
import random
import sys


# AST representation: tuples
# ("const", 0 or 1)
# ("var", name)
# ("not", sub)
# ("and" | "or" | "imp", left, right)

def C_const(b):
    return ("const", 1 if b else 0)


def C_var(name):
    return ("var", name)


def C_not(sub):
    return ("not", sub)


def C_bin(op, left, right):
    return (op, left, right)


def conj(items):
    assert len(items) >= 1
    acc = items[0]
    for it in items[1:]:
        acc = C_bin("and", acc, it)
    return acc


def disj(items):
    assert len(items) >= 1
    acc = items[0]
    for it in items[1:]:
        acc = C_bin("or", acc, it)
    return acc


def eval_ast(node, env):
    tag = node[0]
    if tag == "const":
        return node[1]
    if tag == "var":
        return env[node[1]]
    if tag == "not":
        return 1 - eval_ast(node[1], env)
    lv = eval_ast(node[1], env)
    rv = eval_ast(node[2], env)
    if tag == "and":
        return 1 if (lv and rv) else 0
    if tag == "or":
        return 1 if (lv or rv) else 0
    if tag == "imp":
        return 1 if ((not lv) or rv) else 0
    raise ValueError(f"Unknown node tag: {tag}")


def ast_vars(node):
    tag = node[0]
    if tag == "const":
        return set()
    if tag == "var":
        return {node[1]}
    if tag == "not":
        return ast_vars(node[1])
    return ast_vars(node[1]) | ast_vars(node[2])


def ast_counts(node):
    """Return (L, C, U, B)."""
    tag = node[0]
    if tag == "const":
        return (0, 1, 0, 0)
    if tag == "var":
        return (1, 0, 0, 0)
    if tag == "not":
        L, C, U, B = ast_counts(node[1])
        return (L, C, U + 1, B)
    L1, C1, U1, B1 = ast_counts(node[1])
    L2, C2, U2, B2 = ast_counts(node[2])
    return (L1 + L2, C1 + C2, U1 + U2, B1 + B2 + 1)


def is_nnf_const_free(node):
    tag = node[0]
    if tag == "const":
        return False
    if tag == "var":
        return True
    if tag == "not":
        return node[1][0] == "var"
    if tag in ("and", "or"):
        return is_nnf_const_free(node[1]) and is_nnf_const_free(node[2])
    return False


def var_occs(node, counts=None):
    if counts is None:
        counts = {}
    tag = node[0]
    if tag == "var":
        counts[node[1]] = counts.get(node[1], 0) + 1
    elif tag == "not":
        var_occs(node[1], counts)
    elif tag in ("and", "or", "imp"):
        var_occs(node[1], counts)
        var_occs(node[2], counts)
    return counts


def size_linear(node, params):
    a, a0, b, g = params
    L, C, U, B = ast_counts(node)
    return a * L + a0 * C + b * U + g * B


def size_w(node, weights):
    tag = node[0]
    if tag == "const":
        return 0
    if tag == "var":
        return weights[node[1]]
    if tag == "not":
        return size_w(node[1], weights)
    return size_w(node[1], weights) + size_w(node[2], weights)


# Minimal-precedence infix serialization (precedence: not=4 > and=3 > or=2 > imp=1, left-assoc binary)
PREC = {"imp": 1, "or": 2, "and": 3, "not": 4, "var": 5, "const": 5}


def serialize_min_infix(node):
    """Return list of string tokens for minimal-precedence infix serialization."""
    tag = node[0]
    if tag == "const":
        return ["T" if node[1] == 1 else "F"]
    if tag == "var":
        return [node[1]]
    if tag == "not":
        sub = node[1]
        st = serialize_min_infix(sub)
        if PREC[sub[0]] < PREC["not"]:
            return ["~", "("] + st + [")"]
        return ["~"] + st
    # Binary left-associative
    mp = PREC[tag]
    left, right = node[1], node[2]
    lt = serialize_min_infix(left)
    rt = serialize_min_infix(right)
    if PREC[left[0]] < mp:
        lt = ["("] + lt + [")"]
    # Right child needs parens if lower OR equal precedence (left-associative!)
    if PREC[right[0]] <= mp:
        rt = ["("] + rt + [")"]
    return lt + [tag] + rt


def parse_infix(tokens):
    """Independent recursive-descent parser for precedence ~ > and > or > imp (left-assoc)."""
    pos = [0]

    def peek():
        return tokens[pos[0]] if pos[0] < len(tokens) else None

    def consume(exp=None):
        tok = tokens[pos[0]]
        if exp is not None:
            assert tok == exp, f"Expected {exp!r}, got {tok!r}"
        pos[0] += 1
        return tok

    def parse_imp():
        node = parse_or()
        while peek() == "imp":
            consume("imp")
            node = C_bin("imp", node, parse_or())
        return node

    def parse_or():
        node = parse_and()
        while peek() == "or":
            consume("or")
            node = C_bin("or", node, parse_and())
        return node

    def parse_and():
        node = parse_unary()
        while peek() == "and":
            consume("and")
            node = C_bin("and", node, parse_unary())
        return node

    def parse_unary():
        if peek() == "~":
            consume("~")
            return C_not(parse_unary())
        tok = consume()
        if tok == "(":
            inner = parse_imp()
            consume(")")
            return inner
        if tok == "T":
            return C_const(1)
        if tok == "F":
            return C_const(0)
        return C_var(tok)

    res = parse_imp()
    assert pos[0] == len(tokens), f"Trailing tokens at {pos[0]}: {tokens[pos[0]:]}"
    return res


def size_infix_verified(node, check_parse=False):
    toks = serialize_min_infix(node)
    if check_parse:
        parsed = parse_infix(toks)
        assert parsed == node, f"Roundtrip mismatch: {toks} -> {parsed} != {node}"
    L, C, U, B = ast_counts(node)
    p_cnt = sum(1 for t in toks if t in ("(", ")"))
    assert len(toks) == L + C + U + B + p_cnt
    return len(toks), p_cnt


def equivalent_exhaustive(f1, f2, var_list):
    for vals in itertools.product((0, 1), repeat=len(var_list)):
        env = dict(zip(var_list, vals))
        if eval_ast(f1, env) != eval_ast(f2, env):
            return False
    return True


def entails_exhaustive(f1, f2, var_list):
    for vals in itertools.product((0, 1), repeat=len(var_list)):
        env = dict(zip(var_list, vals))
        if eval_ast(f1, env) == 1 and eval_ast(f2, env) == 0:
            return False
    return True


# Lemma 1 transformations
def elim_imp(node):
    tag = node[0]
    if tag in ("const", "var"):
        return node
    if tag == "not":
        return C_not(elim_imp(node[1]))
    if tag == "imp":
        return C_bin("or", C_not(elim_imp(node[1])), elim_imp(node[2]))
    return C_bin(tag, elim_imp(node[1]), elim_imp(node[2]))


def to_nnf(node, neg=False):
    tag = node[0]
    if tag == "const":
        return C_const(1 - node[1] if neg else node[1])
    if tag == "var":
        return C_not(node) if neg else node
    if tag == "not":
        return to_nnf(node[1], not neg)
    if tag == "and":
        op = "or" if neg else "and"
        return C_bin(op, to_nnf(node[1], neg), to_nnf(node[2], neg))
    if tag == "or":
        op = "and" if neg else "or"
        return C_bin(op, to_nnf(node[1], neg), to_nnf(node[2], neg))
    raise ValueError(tag)


def subst_vars(node, mapping):
    tag = node[0]
    if tag == "const":
        return node
    if tag == "var":
        return mapping.get(node[1], node)
    if tag == "not":
        return C_not(subst_vars(node[1], mapping))
    return C_bin(tag, subst_vars(node[1], mapping), subst_vars(node[2], mapping))


def elim_consts(node):
    """Includes ~T -> F and ~F -> T (minor omission noted in PROOF.md L114)."""
    tag = node[0]
    if tag in ("const", "var"):
        return node
    if tag == "not":
        sub = elim_consts(node[1])
        if sub[0] == "const":
            return C_const(1 - sub[1])
        return C_not(sub)
    l = elim_consts(node[1])
    r = elim_consts(node[2])
    if tag == "and":
        if l == C_const(0) or r == C_const(0):
            return C_const(0)
        if l == C_const(1):
            return r
        if r == C_const(1):
            return l
    if tag == "or":
        if l == C_const(1) or r == C_const(1):
            return C_const(1)
        if l == C_const(0):
            return r
        if r == C_const(0):
            return l
    return C_bin(tag, l, r)


def random_formula(rng, vars_list, depth, allow_imp=True, allow_const=True):
    if depth <= 0:
        if allow_const and rng.randrange(5) == 0:
            return C_const(rng.randrange(2))
        return C_var(rng.choice(vars_list))
    choices = ["and", "or", "not"]
    if allow_imp:
        choices.append("imp")
    if allow_const:
        choices.append("leaf_c")
    choices.append("leaf_v")
    pick = rng.choice(choices)
    if pick == "leaf_c":
        return C_const(rng.randrange(2))
    if pick == "leaf_v":
        return C_var(rng.choice(vars_list))
    if pick == "not":
        return C_not(random_formula(rng, vars_list, depth - 1, allow_imp, allow_const))
    return C_bin(
        pick,
        random_formula(rng, vars_list, depth - 1, allow_imp, allow_const),
        random_formula(rng, vars_list, depth - 1, allow_imp, allow_const),
    )


def test_syntax_and_infix_roundtrip(rng):
    vlist = ["x", "y", "z", "w"]
    for _ in range(300):
        f = random_formula(rng, vlist, 4, allow_imp=True, allow_const=True)
        L, C, U, B = ast_counts(f)
        assert B == L + C - 1
        toks = serialize_min_infix(f)
        parsed = parse_infix(toks)
        assert parsed == f
        assert equivalent_exhaustive(f, parsed, vlist)
        # Verify reverse-direction inequality for all uniform linear measures & infix
        s_inf, p_min = size_infix_verified(f, check_parse=False)
        assert s_inf == L + C + U + B + p_min
        assert 2 * L - 1 <= s_inf
        for a, a0, b, g in [(1, 0, 0, 0), (1, 1, 1, 1), (0, 0, 1, 1), (1, 1, 1, 3), (1, 1, 3, 3), (1, 0, 1, 0), (0, 0, 0, 1), (2, 0, 0, 1)]:
            sv = size_linear(f, (a, a0, b, g))
            assert (a + g) * L - g <= sv
    return 300


def test_lemma1_weight_lower_bound(rng):
    # Use small block sizes S_s so we can check full truth-table equivalence
    blocks = {"a": ["a1", "a2"], "b": ["b1", "b2", "b3"], "c": ["c1"]}
    weights = {s: len(bs) for s, bs in blocks.items()}
    all_block_vars = [v for bs in blocks.values() for v in bs]
    ext_vars = all_block_vars + ["z1"]
    psi_vars = list(blocks.keys())

    # Build a small non-constant phi over {a, b, c}
    checked = 0
    for trial in range(40):
        phi = C_bin("or", C_bin("and", C_var("a"), C_not(C_var("b"))), C_bin("imp", C_var("c"), C_var("a")))
        if trial % 2 == 1:
            phi = C_bin("and", C_bin("or", C_var("a"), C_var("b")), C_not(C_var("c")))
        block_map = {s: conj([C_var(t) for t in bs]) for s, bs in blocks.items()}
        phi_w = subst_vars(phi, block_map)
        # Perturb phi_w into an equivalent chi with ->, constants, irrelevant var z1, and ~t!
        chi = phi_w
        if trial % 3 == 0:
            chi = C_bin("and", chi, C_bin("or", C_var("z1"), C_not(C_var("z1"))))
        elif trial % 3 == 1:
            # Introduce implication and ~b2 via tautology (b2 -> b2) and double negation
            chi = C_bin("or", C_not(C_not(chi)), C_bin("and", C_not(C_var("b2")), C_var("b2")))
        else:
            chi = C_bin("imp", C_const(1), C_bin("and", chi, C_bin("or", C_var("z1"), C_const(1))))
        assert equivalent_exhaustive(chi, phi_w, ext_vars)

        L_chi = ast_counts(chi)[0]
        # Step 1: z -> T
        s1 = subst_vars(chi, {"z1": C_const(1)})
        # Step 2: elim imp
        s2 = elim_imp(s1)
        assert ast_counts(s2)[0] == ast_counts(s1)[0]
        # Step 3: NNF
        s3 = to_nnf(s2)
        assert ast_counts(s3)[0] <= L_chi
        # Step 4: min-occ representative
        occs = var_occs(s3)
        rep_map = {}
        for s, bs in blocks.items():
            best_t = min(bs, key=lambda t: occs.get(t, 0))
            for t in bs:
                rep_map[t] = C_var(s) if t == best_t else C_const(1)
        psi0 = subst_vars(s3, rep_map)
        # Step 5: elim constants (incl. ~T -> F, ~F -> T)
        psi = elim_consts(psi0)
        assert is_nnf_const_free(psi), f"Not const-free NNF: {psi}"
        assert equivalent_exhaustive(psi, phi, psi_vars)
        assert size_w(psi, weights) <= L_chi
        checked += 1

    # Also test specifically that ~b2 becomes ~T before Step 5 handles ~T -> F
    raw_neg_t = C_not(C_var("b2"))
    psi0_nt = subst_vars(raw_neg_t, {"b2": C_const(1)})
    assert psi0_nt == C_not(C_const(1))
    assert elim_consts(psi0_nt) == C_const(0)
    return checked + 1


def build_phi_and_psi(thetas, I_set):
    n = len(thetas)
    eta = disj([C_not(C_var(f"p{i}")) for i in range(1, n + 1)])
    tau = disj([C_bin("and", C_var(f"p{i}"), thetas[i - 1]) for i in range(1, n + 1)])
    delta = C_bin("and", eta, tau)
    phi = C_bin("or", delta, C_bin("and", C_var("r"), C_bin("or", C_not(C_var("q")), eta)))
    if I_set is None:
        return phi, delta, eta, tau
    psi_I = C_bin("or", delta, C_bin("and", C_var("r"), C_bin("or", C_not(C_var("q")), disj([C_not(C_var(f"p{i}")) for i in sorted(I_set)]))))
    return phi, psi_I, delta, eta, tau


def flat_leaves(node, op):
    if node[0] == op:
        return flat_leaves(node[1], op) + flat_leaves(node[2], op)
    return [node]


def left_assoc(node, op):
    return conj(flat_leaves(node, op)) if op == "and" else disj(flat_leaves(node, op))


def build_phi_w_and_psi_I_w(thetas, W, M, I_set=None):
    n = len(thetas)
    p_var_lists = [[C_var(f"p{i}_{j}") for j in range(1, W + 1)] for i in range(1, n + 1)]
    q_var_list = [C_var(f"q_{j}") for j in range(1, M + 1)]
    r_var_list = [C_var(f"r_{j}") for j in range(1, M + 1)]
    all_p_vars = [v for lst in p_var_lists for v in lst]
    eta_w = C_not(conj(all_p_vars))
    # Left-associate p_i^w ∧ θ̃_i (if θ_i is a single conjunction, flatten it onto p_i^w)
    tau_terms = []
    for i in range(n):
        th = thetas[i]
        if th[0] == "or":
            # Left-associate each disjunct and the disjunction itself
            ds = [left_assoc(d, "and") for d in flat_leaves(th, "or")]
            tau_terms.append(C_bin("and", conj(p_var_lists[i]), disj(ds)))
        else:
            tau_terms.append(conj(p_var_lists[i] + flat_leaves(th, "and")))
    tau_w = disj(tau_terms)
    delta_w = C_bin("and", eta_w, tau_w)
    phi_w = C_bin("or", delta_w, conj(r_var_list + [C_bin("imp", conj(q_var_list), eta_w)]))
    if I_set is None:
        return phi_w
    inner_p_vars = [v for i in sorted(I_set) for v in p_var_lists[i - 1]]
    mu_I_w = C_not(conj(q_var_list + inner_p_vars))
    psi_I_w = C_bin("or", delta_w, conj(r_var_list + [mu_I_w]))
    return phi_w, psi_I_w


def test_ssc_reduction_all_measures():
    measures = [
        ("literal_occ", "lin", (1, 0, 0, 0)),
        ("ast_nodes", "lin", (1, 1, 1, 1)),
        ("gate_count", "lin", (0, 0, 1, 1)),
        ("full_paren_1", "lin", (1, 1, 1, 3)),
        ("full_paren_2", "lin", (1, 1, 3, 3)),
        ("neg_var_only", "lin", (1, 0, 1, 0)),
        ("bin_only", "lin", (0, 0, 0, 1)),
        ("fixed_w_3_2", "lin", (3, 2, 1, 1)),
        ("big_a0", "lin", (1, 5, 0, 1)),
        ("min_infix", "infix", (1, 1, 1, 1)),
    ]

    # Diverse SSC instances (after preprocessing, all satisfiable, non-tautological, OR = T)
    instances = [
        # (name, phi_vars, thetas, k, valid_cover_I)
        ("n2_k1_yes", ["x"], [C_var("x"), C_not(C_var("x"))], 1, None),  # Wait: x v ~x needs both! k=1 is NO
        ("n3_k2_yes", ["x", "y"], [C_bin("and", C_var("x"), C_var("y")), C_not(C_var("x")), C_not(C_var("y"))], 2, None),
        # Construct true YES instances with |I| <= k < n:
        ("n3_k2_cover12", ["x", "y"], [C_var("x"), C_not(C_var("x")), C_bin("and", C_var("x"), C_var("y"))], 2, {1, 2}),
        ("n3_k2_multidisj", ["x", "y"], [
            C_bin("or", C_bin("and", C_var("x"), C_var("y")), C_bin("and", C_not(C_var("x")), C_not(C_var("y")))),
            C_bin("or", C_bin("and", C_var("x"), C_not(C_var("y"))), C_bin("and", C_not(C_var("x")), C_var("y"))),
            C_bin("and", C_var("x"), C_var("y")),
        ], 2, {1, 2}),
        ("n4_k2_cover14", ["x", "y", "z"], [
            C_bin("or", C_var("x"), C_bin("and", C_not(C_var("x")), C_var("y"))),
            C_bin("and", C_not(C_var("x")), C_var("z")),
            C_bin("and", C_var("x"), C_not(C_var("y"))),
            C_bin("and", C_not(C_var("x")), C_not(C_var("y"))),
        ], 2, {1, 4}),
    ]

    checks = 0
    for name, pvars, thetas, k, cover in instances:
        n = len(thetas)
        assert 1 <= k < n
        # Confirm SSC promise: each theta_i sat, not taut, and disjunction is T
        for th in thetas:
            assert any(eval_ast(th, dict(zip(pvars, vs))) == 1 for vs in itertools.product((0, 1), repeat=len(pvars)))
            assert any(eval_ast(th, dict(zip(pvars, vs))) == 0 for vs in itertools.product((0, 1), repeat=len(pvars)))
        assert equivalent_exhaustive(disj(thetas), C_const(1), pvars)

        b = sum(ast_counts(th)[0] for th in thetas)
        for th in thetas:
            L_t, C_t, U_t, _ = ast_counts(th)
            assert C_t == 0 and L_t >= 1 and U_t <= L_t

        psi_vars = pvars + [f"p{i}" for i in range(1, n + 1)] + ["q", "r"]
        phi, delta, eta, tau = build_phi_and_psi(thetas, None)
        # Check Claim base facts: phi|_{p=1} = r & ~q, phi non-constant, delta |= eta
        for vs in itertools.product((0, 1), repeat=len(psi_vars)):
            env = dict(zip(psi_vars, vs))
            if all(env[f"p{i}"] == 1 for i in range(1, n + 1)):
                assert eval_ast(phi, env) == (1 if (env["r"] == 1 and env["q"] == 0) else 0)
            if eval_ast(delta, env) == 1:
                assert eval_ast(eta, env) == 1
        # Check every p_i appears both positively and negatively in any NNF equiv to delta
        for i in range(1, n + 1):
            pos_dep = False
            neg_dep = False
            for vs in itertools.product((0, 1), repeat=len(psi_vars)):
                env0 = dict(zip(psi_vars, vs))
                env1 = env0.copy()
                env0[f"p{i}"] = 0
                env1[f"p{i}"] = 1
                d0, d1 = eval_ast(delta, env0), eval_ast(delta, env1)
                if d0 == 0 and d1 == 1:
                    pos_dep = True
                if d0 == 1 and d1 == 0:
                    neg_dep = True
            assert pos_dep and neg_dep, f"{name}: delta does not depend +- on p{i}"

        if cover is not None:
            assert len(cover) <= k
            assert equivalent_exhaustive(disj([thetas[i - 1] for i in sorted(cover)]), C_const(1), pvars)
            _, psi_I, _, _, _ = build_phi_and_psi(thetas, cover)
            assert equivalent_exhaustive(phi, psi_I, psi_vars)

        for mname, mkind, params in measures:
            a, a0, beta, g = params
            if mkind == "lin":
                E = beta * (b + 2)
                b_p = b + (E // (a + g))
            else:
                E = b + 2 * n + 8
                b_p = b + (E // 2)
            W = b_p + 1
            M = (3 * n + 1) * W
            K = (a + g) * (2 * M + (2 * n + k) * W + b) - g + E
            K_p = (K + g) // (a + g)
            assert K_p == 2 * M + (2 * n + k) * W + b_p
            assert 3 * M > K_p
            assert k * W + b_p < (k + 1) * W

            if cover is not None:
                phi_w, psi_I_w = build_phi_w_and_psi_I_w(thetas, W, M, cover)
                L_w, C_w, U_w, B_w = ast_counts(psi_I_w)
                assert L_w == 2 * M + (2 * n + len(cover)) * W + b
                assert C_w == 0
                assert B_w == L_w - 1
                assert U_w <= b + 2
                if mkind == "lin":
                    sz = size_linear(psi_I_w, params)
                    assert sz <= K
                else:
                    sz, p_min = size_infix_verified(psi_I_w, check_parse=True)
                    assert p_min <= 2 * n + 6, f"{name}: p_min={p_min} > {2*n+6}"
                    assert sz <= K, f"{name}: sz={sz} > K={K}"
                    # Also verify strict < K+1 equivalence
                    assert sz < K + 1
                # Also verify phi_w and psi_I_w match phi and psi_I on block-consistent assignments
                # (all vars in block equal, or one var 0 and rest 1!)
                rng_local = random.Random(101 + checks)
                for _ in range(40):
                    env_s = {x: rng_local.randrange(2) for x in pvars}
                    env_w = dict(env_s)
                    for i in range(1, n + 1):
                        val = rng_local.randrange(2)
                        env_s[f"p{i}"] = val
                        for j in range(1, W + 1):
                            env_w[f"p{i}_{j}"] = 1
                        if val == 0:
                            env_w[f"p{i}_{rng_local.randint(1, W)}"] = 0
                    for nm, sz_m in [("q", M), ("r", M)]:
                        val = rng_local.randrange(2)
                        env_s[nm] = val
                        for j in range(1, sz_m + 1):
                            env_w[f"{nm}_{j}"] = 1
                        if val == 0:
                            env_w[f"{nm}_{rng_local.randint(1, sz_m)}"] = 0
                    v_phi = eval_ast(phi, env_s)
                    assert eval_ast(phi_w, env_w) == v_phi
                    assert eval_ast(psi_I_w, env_w) == v_phi
            checks += 1
    return checks


def extract_r_path_split(psi, psi_vars, delta, eta, rng):
    """Test Claim (PROOF.md L161-175) on an NNF formula psi equiv phi with occ(r)=1 (pos), occ(q)=1 (neg)."""
    # Find path from unique r leaf to root
    def find_path(node):
        if node == C_var("r"):
            return []
        tag = node[0]
        if tag in ("and", "or"):
            lp = find_path(node[1])
            if lp is not None:
                return [(tag, node[2])] + lp
            rp = find_path(node[2])
            if rp is not None:
                return [(tag, node[1])] + rp
        return None

    path = find_path(psi)
    assert path is not None
    gammas = [sib for op, sib in path if op == "or"]
    sigmas = [sib for op, sib in path if op == "and"]
    for gi in gammas:
        assert entails_exhaustive(gi, delta, psi_vars)
    alpha_sub = disj(gammas) if gammas else C_const(0)
    beta_sub = conj(sigmas) if sigmas else C_const(1)
    rebuilt = C_bin("or", alpha_sub, C_bin("and", C_var("r"), beta_sub))
    assert equivalent_exhaustive(psi, rebuilt, psi_vars)
    assert equivalent_exhaustive(alpha_sub, delta, psi_vars)
    assert equivalent_exhaustive(
        C_bin("or", delta, beta_sub),
        C_bin("or", eta, C_not(C_var("q"))),
        psi_vars,
    )
    return alpha_sub, beta_sub


def test_claim_and_cover_extraction(rng):
    """Stress-test the Claim path-split and cover extraction J on scrambled NNF formulas."""
    # Instance: n=3, theta_1=x, theta_2=~x, theta_3=x&y, k=2 (cover {1,2}), plus NO k=1 check
    pvars = ["x", "y"]
    thetas = [C_var("x"), C_not(C_var("x")), C_bin("and", C_var("x"), C_var("y"))]
    n = 3
    psi_vars = pvars + ["p1", "p2", "p3", "q", "r"]
    phi, psi_12, delta, eta, tau = build_phi_and_psi(thetas, {1, 2})
    # Also test psi using all 3: {1, 2, 3}
    _, psi_123, _, _, _ = build_phi_and_psi(thetas, {1, 2, 3})

    # Convert to NNF and test several structurally scrambled equivalents
    def assoc_comm_scramble(node):
        tag = node[0]
        if tag in ("const", "var"):
            return node
        if tag == "not":
            return C_not(assoc_comm_scramble(node[1]))
        l = assoc_comm_scramble(node[1])
        r = assoc_comm_scramble(node[2])
        if rng.randrange(2) == 0:
            l, r = r, l
        return C_bin(tag, l, r)

    # Also test distributing delta into r & beta!
    # Note: (A v (r & B)) == ((A v r) & (A v B)) is valid boolean eq, though duplicates A;
    # instead test placing delta deep inside: (delta_1 v (r & beta) v delta_2) where delta = delta_1 v delta_2!
    # Or delta = (eta & p1 & x) v (eta & p2 & ~x) v (eta & p3 & x & y)
    d1 = C_bin("and", eta, C_bin("and", C_var("p1"), thetas[0]))
    d2 = C_bin("and", eta, C_bin("and", C_var("p2"), thetas[1]))
    d3 = C_bin("and", eta, C_bin("and", C_var("p3"), thetas[2]))
    beta_12 = C_bin("or", C_not(C_var("q")), disj([C_not(C_var("p1")), C_not(C_var("p2"))]))
    beta_123 = C_bin("or", C_not(C_var("q")), disj([C_not(C_var("p1")), C_not(C_var("p2")), C_not(C_var("p3"))]))

    variants = [
        to_nnf(psi_12),
        to_nnf(psi_123),
        # Split delta across multiple OR nodes along r's path:
        C_bin("or", d1, C_bin("or", d2, C_bin("or", C_bin("and", beta_12, C_var("r")), d3))),
        # Move NOT q higher on AND-chain with r:
        C_bin("or", C_bin("or", d1, d3), C_bin("or", C_bin("and", C_var("r"), beta_123), d2)),
        # Put gamma_i == false (contradiction) on path to r:
        C_bin("or", C_bin("and", C_var("x"), C_not(C_var("x"))), C_bin("or", C_bin("and", beta_12, C_var("r")), to_nnf(delta))),
    ]
    checked = 0
    for base in variants:
        for _ in range(10):
            scr = assoc_comm_scramble(base)
            occs = var_occs(scr)
            assert occs["r"] == 1 and occs["q"] == 1
            alpha_sub, beta_sub = extract_r_path_split(scr, psi_vars, delta, eta, rng)
            assert size_w(C_bin("or", alpha_sub, C_bin("and", C_var("r"), beta_sub)), {v: 1 for v in psi_vars}) == size_w(scr, {v: 1 for v in psi_vars})
            J = sorted(i for i in range(1, n + 1) if f"p{i}" in ast_vars(beta_sub))
            assert len(J) >= 2  # No cover of size 1 exists for this instance!
            assert equivalent_exhaustive(disj([thetas[i - 1] for i in J]), C_const(1), pvars)
            checked += 1
    # Check subtle case: what if q occurs inside alpha_sub? Can't happen for minimal, wait —
    # could q occur negatively inside a gamma_i = (delta & ~q)? YES! Still works!
    weird = C_bin("or", C_bin("and", to_nnf(delta), C_not(C_var("q"))), C_bin("or", C_bin("and", to_nnf(delta), C_const(1)), C_bin("and", C_var("r"), C_not(C_var("p1")))))
    # Wait: check equivalence of weird to phi first? If q=1, p1=1, p2=0, theta_2=1 => delta=1, phi=1, weird=1.
    # If q=1, p1=1, p2=1, p3=0 => delta=0, eta=1, r=1, phi=1, weird=0 (not equiv).
    # Valid weird: put ~q in gamma_1 = (delta & ~q) and keep gamma_2 = delta, r & (~p1 v ~p2) (q absent from beta):
    weird_ok = C_bin("or", C_bin("and", to_nnf(delta), C_not(C_var("q"))), C_bin("or", to_nnf(delta), C_bin("and", C_var("r"), disj([C_not(C_var("p1")), C_not(C_var("p2"))]))))
    # Check if weird_ok equiv phi? Wait at p=1, q=0, r=1: phi=1, weird_ok=0! So q=0 MUST be in beta_sub!
    assert not equivalent_exhaustive(weird_ok, phi, psi_vars)
    # That also confirms Section 4.5 Claim + Cover extraction works seamlessly!
    return checked


def test_section3_membership_bounds():
    """Verify Section 3 membership witness rewrites on all 16 2-var functions."""
    vlist = ["x", "y"]
    params_list = [
        (1, 0, 0, 0),
        (1, 1, 1, 1),
        (0, 0, 1, 1),
        (1, 1, 1, 3),
        (1, 0, 1, 0),
        (0, 0, 0, 1),
        (2, 0, 0, 1),
        (1, 5, 0, 1),
    ]
    # Test every 2-var Boolean function represented as a formula
    # Check the (alpha, 0, beta, 0) rewrite ~x -> (x -> F)
    checked = 0
    for f_id in range(16):
        # Build DNF (or constant)
        terms = []
        for idx, (vx, vy) in enumerate(itertools.product((0, 1), repeat=2)):
            if (f_id >> idx) & 1:
                lx = C_var("x") if vx else C_not(C_var("x"))
                ly = C_var("y") if vy else C_not(C_var("y"))
                terms.append(C_bin("and", lx, ly))
        f = disj(terms) if terms else C_const(0)
        if f_id == 15:
            f = C_const(1)
        # Rewrite ~x -> (x -> F) on NNF
        def neg_to_imp_bot(node):
            if node[0] == "not" and node[1][0] == "var":
                return C_bin("imp", node[1], C_const(0))
            if node[0] in ("and", "or"):
                return C_bin(node[0], neg_to_imp_bot(node[1]), neg_to_imp_bot(node[2]))
            return node
        f_nnf = elim_consts(to_nnf(f))
        f_nb = neg_to_imp_bot(f_nnf)
        assert equivalent_exhaustive(f, f_nb, vlist)
        Ln, Cn, Un, Bn = ast_counts(f_nb)
        assert Un == 0
        assert Cn <= Ln + (1 if f_id in (0, 15) else 0)
        for a, a0, b, g in params_list:
            k_val = size_linear(f_nnf, (a, a0, b, g))
            assert Un <= k_val or b == 0
            if b > 0 and g == 0 and a0 == 0:
                assert size_linear(f_nb, (a, a0, b, g)) <= k_val
            # Check constant-free beta=0 bound for constant functions
            if b == 0 and f_id in (0, 15):
                taut = C_bin("or", C_var("x"), C_not(C_var("x"))) if f_id == 15 else C_bin("and", C_var("x"), C_not(C_var("x")))
                assert equivalent_exhaustive(taut, f, vlist)
                assert size_linear(taut, (a, a0, b, g)) == 2 * a + g
            checked += 1
    return checked


def check_self_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Found reference to float at line {node.lineno}")


def main():
    check_self_ast_hygiene()
    rng = random.Random(2610345162)

    n_syn = test_syntax_and_infix_roundtrip(rng)
    print(f"[OK] syntax_and_infix_roundtrip: {n_syn} random formulas")

    n_l1 = test_lemma1_weight_lower_bound(rng)
    print(f"[OK] lemma1_weight_lower_bound: {n_l1} checks (incl. ~b2 -> ~T -> F)")

    n_red = test_ssc_reduction_all_measures()
    print(f"[OK] ssc_reduction_all_measures: {n_red} (instance x measure) checks")

    n_clm = test_claim_and_cover_extraction(rng)
    print(f"[OK] claim_and_cover_extraction: {n_clm} scrambled NNF checks")

    n_s3 = test_section3_membership_bounds()
    print(f"[OK] section3_membership_bounds: {n_s3} checks")

    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
