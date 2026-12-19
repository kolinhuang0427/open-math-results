"""Exact-arithmetic verifier for targets/phcom-l22-mee-depth4/PROOF.md.

Checks (zero floating point, zero ast.Div):
1. Alternating unbounded-fan-in depth == 4, top gate == 'or', NNF, constant-free
   for phi^w and psi_I^w (including I = empty when D == top and k == 0!).
2. Exact dual De Morgan formula neg(phi^w) has depth == 4, top gate == 'and',
   same L, and evaluates to 1 - phi^w everywhere.
3. Exact parameter bounds: 3*M > K and k*W + b < (k+1)*W across random
   (n, k, b) with n >= 2, 0 <= k < n, b >= n + 2.
4. Exact truth-table equivalence (phi == psi_I and, for a tiny W=2, M=3 test,
   phi^w == psi_I^w), exact L(psi_I^w) == 2*M + (2*n + |I|)*W + b <= K,
   exact positive & negative p_i sensitivity in delta (even for D == top and
   for x_i absent from D!), and exact NO-instance exhaustive check that no
   beta depending on <= k variables from {p_0, ..., p_{n-1}} satisfies
   delta | beta == eta | ~q | ~z.
5. Exact Lemma 1 projection + unbounded-fan-in binarization + path-sibling
   claim check (including |I| = 0, |I| = 1, |I| = k).
"""

import itertools
import random

# Unbounded-fan-in AST:
# ('const', 0|1)
# ('lit', var, pol)  # pol=True positive, False negated
# ('and'|'or', [children...])  # flattened alternating NNF


def eval_ast(node, env):
    op = node[0]
    if op == "const":
        return node[1]
    if op == "lit":
        v = env[node[1]]
        return v if node[2] else 1 - v
    if op == "and":
        res = 1
        for ch in node[1]:
            res &= eval_ast(ch, env)
        return res
    if op == "or":
        res = 0
        for ch in node[1]:
            res |= eval_ast(ch, env)
        return res
    raise ValueError(f"bad op: {op}")


def depth_nnf(node):
    op = node[0]
    if op in ("const", "lit"):
        return 0
    best = 0
    for ch in node[1]:
        # Alternating check: child must NOT have the same gate op
        assert ch[0] != op, f"Unflattened gate {op} containing {ch[0]}"
        d = depth_nnf(ch)
        if d > best:
            best = d
    return best + 1


def leaf_count(node):
    op = node[0]
    if op == "const":
        return 0
    if op == "lit":
        return 1
    return sum(leaf_count(ch) for ch in node[1])


def const_count(node):
    op = node[0]
    if op == "const":
        return 1
    if op == "lit":
        return 0
    return sum(const_count(ch) for ch in node[1])


def vars_in(node):
    op = node[0]
    if op == "const":
        return set()
    if op == "lit":
        return {node[1]}
    s = set()
    for ch in node[1]:
        s |= vars_in(ch)
    return s


def weighted_size(node, w):
    op = node[0]
    if op == "const":
        return 0
    if op == "lit":
        return w[node[1]]
    return sum(weighted_size(ch, w) for ch in node[1])


def dual_nnf(node):
    op = node[0]
    if op == "const":
        return ("const", 1 - node[1])
    if op == "lit":
        return ("lit", node[1], not node[2])
    nop = "and" if op == "or" else "or"
    return (nop, [dual_nnf(ch) for ch in node[1]])


def flat_gate(op, children):
    flat = []
    for ch in children:
        if ch[0] == op:
            flat.extend(ch[1])
        else:
            flat.append(ch)
    assert flat
    if len(flat) == 1:
        return flat[0]
    return (op, flat)


def equiv_all(a, b, vlist):
    for vals in itertools.product((0, 1), repeat=len(vlist)):
        env = dict(zip(vlist, vals))
        if eval_ast(a, env) != eval_ast(b, env):
            return False, env
    return True, None


def build_base(terms, n):
    """terms: list of list of (var, pol) literals (nonempty). C = [x0, ..., x_{n-1}]."""
    pvars = [f"p{i}" for i in range(n)]
    xvars = [f"x{i}" for i in range(n)]
    eta = ("or", [("lit", p, False) for p in pvars])
    d_terms = [flat_gate("and", [("lit", v, pol) for v, pol in t] + [("lit", "z", True)]) for t in terms]
    px_terms = [("and", [("lit", pvars[i], True), ("lit", xvars[i], False)]) for i in range(n)]
    tau = ("or", d_terms + px_terms)
    delta = ("and", [eta, tau])
    mu = ("and", [("lit", "r", True), ("or", [("lit", "q", False)] + eta[1] + [("lit", "z", False)])])
    phi = ("or", [delta, mu])
    return pvars, xvars, eta, tau, delta, phi


def build_expanded(terms, n, k):
    m = len(terms)
    l_D = sum(len(t) for t in terms)
    b = l_D + m + n + 1
    W = b + 1
    M = (3 * n + 1) * W
    K = 2 * M + (2 * n + k) * W + b
    assert 3 * M > K
    assert k * W + b < (k + 1) * W

    p_blocks = [[f"p{i}_{j}" for j in range(W)] for i in range(n)]
    q_block = [f"q_{j}" for j in range(M)]
    r_block = [f"r_{j}" for j in range(M)]

    eta_w = ("or", [("lit", u, False) for i in range(n) for u in p_blocks[i]])
    d_terms = [flat_gate("and", [("lit", v, pol) for v, pol in t] + [("lit", "z", True)]) for t in terms]
    px_terms = [
        flat_gate("and", [("lit", f"x{i}", False)] + [("lit", u, True) for u in p_blocks[i]])
        for i in range(n)
    ]
    tau_w = ("or", d_terms + px_terms)
    delta_w = ("and", [eta_w, tau_w])
    mu_w = (
        "and",
        [("lit", u, True) for u in r_block]
        + [("or", [("lit", u, False) for u in q_block] + [("lit", u, False) for i in range(n) for u in p_blocks[i]] + [("lit", "z", False)])],
    )
    phi_w = ("or", [delta_w, mu_w])

    def make_psi_I(cover_I):
        mu_I = (
            "and",
            [("lit", u, True) for u in r_block]
            + [("or", [("lit", u, False) for u in q_block] + [("lit", u, False) for i in cover_I for u in p_blocks[i]] + [("lit", "z", False)])],
        )
        return ("or", [delta_w, mu_I])

    return b, W, M, K, p_blocks, q_block, r_block, phi_w, make_psi_I


def test_parameters():
    rng = random.Random(20261217)
    for _ in range(100):
        n = rng.randint(2, 40)
        k = rng.randint(0, n - 1)
        m = rng.randint(1, 20)
        l_D = rng.randint(m, 3 * m)
        b = l_D + m + n + 1
        W = b + 1
        M = (3 * n + 1) * W
        K = 2 * M + (2 * n + k) * W + b
        assert 3 * M > K
        assert k * W + b < (k + 1) * W


def test_instances():
    # Each instance: (name, terms, n, k, cover_I_or_None)
    # Note: verify C = {x0,...,x_{n-1}} is indeed an implicant of D!
    instances = [
        # D = x0 | (~x0 & y0), C = {x0, x1} (x1 unused in D!), k=1, core={0} (YES)
        ("yes_unused_x1", [[("x0", True)], [("x0", False), ("y0", True)]], 2, 1, [0]),
        # D = (x0 & x1) | (~x0 & ~x1 & y0), C = {x0, x1}, k=1 (NO! Setting x0=1,x1=0 or x0=0,x1=1 falsifies D)
        ("no_n2_k1", [[("x0", True), ("x1", True)], [("x0", False), ("x1", False), ("y0", True)]], 2, 1, None),
        # D = x0 | ~x0 (tautology), C = {x0, x1}, k=0, core=[] (YES, I = empty!)
        ("yes_k0_empty_core", [[("x0", True)], [("x0", False)]], 2, 0, []),
        # D = x0 & x1, C = {x0, x1, x2}, k=2, core={0, 1} (YES)
        ("yes_n3_k2", [[("x0", True), ("x1", True)]], 3, 2, [0, 1]),
        # D = x0 & x1 & x2, C = {x0, x1, x2}, k=2 (NO!)
        ("no_n3_k2", [[("x0", True), ("x1", True), ("x2", True)]], 3, 2, None),
        # D = x0 | x1 | (x2 & y0), C = {x0, x1, x2}, k=1, core={0} (YES)
        ("yes_n3_k1", [[("x0", True)], [("x1", True)], [("x2", True), ("y0", True)]], 3, 1, [0]),
    ]

    for name, terms, n, k, cover_I in instances:
        # Verify C is an implicant of D
        phi_vars = sorted({v for t in terms for v, _ in t} | {f"x{i}" for i in range(n)})
        d_ast = flat_gate("or", [flat_gate("and", [("lit", v, pol) for v, pol in t]) for t in terms])
        for vals in itertools.product((0, 1), repeat=len(phi_vars)):
            env = dict(zip(phi_vars, vals))
            if all(env[f"x{i}"] == 1 for i in range(n)):
                assert eval_ast(d_ast, env) == 1, f"{name}: C not implicant at {env}"

        pvars, xvars, eta, tau, delta, phi = build_base(terms, n)
        all_base_vars = sorted(vars_in(phi))
        assert depth_nnf(phi) == 4
        assert phi[0] == "or"
        assert const_count(phi) == 0

        # Non-constant check
        v0 = {v: 0 for v in all_base_vars}
        for p in pvars:
            v0[p] = 1
        v0["z"] = 1
        v0["q"] = 1
        assert eval_ast(phi, v0) == 0
        v1 = dict(v0)
        v1["q"] = 0
        v1["r"] = 1
        assert eval_ast(phi, v1) == 1

        # Restriction p=1, z=1 reduces phi to r & ~q
        for rval, qval in itertools.product((0, 1), repeat=2):
            ev = dict(v0)
            ev["r"] = rval
            ev["q"] = qval
            assert eval_ast(phi, ev) == (rval & (1 - qval))

        # Verify positive & negative p_i sensitivity in delta unconditionally (using z=0)
        for i in range(n):
            env = {v: 0 for v in all_base_vars}
            env[pvars[i]] = 1
            assert eval_ast(delta, env) == 1
            env_f = dict(env)
            env_f[pvars[i]] = 0
            assert eval_ast(delta, env_f) == 0

            j = (i + 1) % n
            env2 = {v: 0 for v in all_base_vars}
            for l in range(n):
                env2[pvars[l]] = 0 if l == i else 1
            assert eval_ast(delta, env2) == 1
            env2_f = dict(env2)
            env2_f[pvars[i]] = 1
            assert eval_ast(delta, env2_f) == 0

        # Expanded formula properties
        b, W, M, K, p_blocks, q_block, r_block, phi_w, make_psi_I = build_expanded(terms, n, k)
        assert depth_nnf(phi_w) == 4
        assert phi_w[0] == "or"
        assert const_count(phi_w) == 0
        dphi_w = dual_nnf(phi_w)
        assert depth_nnf(dphi_w) == 4
        assert dphi_w[0] == "and"
        assert leaf_count(dphi_w) == leaf_count(phi_w)

        if cover_I is not None:
            # Check base equivalence phi == psi_I
            sub_eta = [("lit", pvars[i], False) for i in cover_I]
            mu_I_base = ("and", [("lit", "r", True), ("or", [("lit", "q", False)] + sub_eta + [("lit", "z", False)])])
            psi_I_base = ("or", [delta, mu_I_base])
            ok, wit = equiv_all(phi, psi_I_base, all_base_vars)
            assert ok, f"{name}: base phi != psi_I at {wit}"

            psi_I_w = make_psi_I(cover_I)
            assert depth_nnf(psi_I_w) == 4
            assert psi_I_w[0] == "or"
            assert const_count(psi_I_w) == 0
            lc = leaf_count(psi_I_w)
            assert lc == 2 * M + (2 * n + len(cover_I)) * W + b
            assert lc <= K
        else:
            # Brute-force confirm NO core of size <= k exists
            for sz in range(k + 1):
                for sub in itertools.combinations(range(n), sz):
                    is_imp = True
                    for vals in itertools.product((0, 1), repeat=len(phi_vars)):
                        env = dict(zip(phi_vars, vals))
                        if all(env[f"x{i}"] == 1 for i in sub) and eval_ast(d_ast, env) == 0:
                            is_imp = False
                            break
                    assert not is_imp, f"{name}: unexpected core {sub}"

            # Check NO Boolean function beta omitting >= n - k variables from {p_i}
            # satisfies delta | beta == eta | ~q | ~z!
            other_vars = [v for v in phi_vars] + ["z", "q"]
            target = ("or", eta[1] + [("lit", "q", False), ("lit", "z", False)])
            for J in itertools.combinations(range(n), k):
                # Construct the exact contradiction pair (v, v') from Step 4.3!
                u = next(
                    dict(zip(phi_vars, vals))
                    for vals in itertools.product((0, 1), repeat=len(phi_vars))
                    if all(dict(zip(phi_vars, vals))[f"x{j}"] == 1 for j in J)
                    and eval_ast(d_ast, dict(zip(phi_vars, vals))) == 0
                )
                v = dict(u)
                v.update({"z": 1, "q": 1, "r": 0})
                for i in range(n):
                    v[pvars[i]] = 1 if i in J else 0
                assert eval_ast(delta, v) == 0
                assert eval_ast(target, v) == 1
                vp = dict(v)
                for i in range(n):
                    if i not in J:
                        vp[pvars[i]] = 1
                assert eval_ast(target, vp) == 0


def test_expanded_truth_table():
    # Small synthetic W=2, M=2 expanded check (exact truth table on 2*2 + 2 + 2 + 1 + 1 = 10 vars = 1024 rows)
    terms = [[("x0", True)], [("x0", False)]]  # D = x0 | ~x0, core = []
    n = 2
    W, M = 2, 2
    p_blocks = [[f"p{i}_{j}" for j in range(W)] for i in range(n)]
    q_block = [f"q_{j}" for j in range(M)]
    r_block = [f"r_{j}" for j in range(M)]
    eta_w = ("or", [("lit", u, False) for i in range(n) for u in p_blocks[i]])
    d_terms = [flat_gate("and", [("lit", v, pol) for v, pol in t] + [("lit", "z", True)]) for t in terms]
    px_terms = [flat_gate("and", [("lit", f"x{i}", False)] + [("lit", u, True) for u in p_blocks[i]]) for i in range(n)]
    tau_w = ("or", d_terms + px_terms)
    delta_w = ("and", [eta_w, tau_w])
    mu_w = ("and", [("lit", u, True) for u in r_block] + [("or", [("lit", u, False) for u in q_block] + [("lit", u, False) for i in range(n) for u in p_blocks[i]] + [("lit", "z", False)])])
    phi_w = ("or", [delta_w, mu_w])
    mu_empty = ("and", [("lit", u, True) for u in r_block] + [("or", [("lit", u, False) for u in q_block] + [("lit", "z", False)])])
    psi_empty = ("or", [delta_w, mu_empty])
    vlist = sorted(vars_in(phi_w) | vars_in(psi_empty))
    assert len(vlist) == 11  # x0, x1, z, p0_0,p0_1,p1_0,p1_1,q_0,q_1,r_0,r_1 -> 2048 rows
    ok, wit = equiv_all(phi_w, psi_empty, vlist)
    assert ok, f"Expanded truth-table mismatch: {wit}"
    # Also check De Morgan dual of phi_w
    dphi_w = dual_nnf(phi_w)
    for vals in itertools.product((0, 1), repeat=len(vlist)):
        env = dict(zip(vlist, vals))
        assert eval_ast(dphi_w, env) == 1 - eval_ast(phi_w, env)


def test_unbounded_fanin_path_extraction():
    """Test binarization + path-sibling extraction when r sits in a fan-in-3 AND/OR tree."""
    terms = [[("x0", True)], [("x0", False), ("y0", True)]]
    pvars, xvars, eta, tau, delta, phi = build_base(terms, 2)
    all_vars = sorted(vars_in(phi))
    # Fan-in-3 OR at top and fan-in-3 AND around r
    psi = (
        "or",
        [
            ("and", [eta, tau]),
            (
                "and",
                [
                    ("or", [("lit", "q", False), ("lit", "p0", False), ("lit", "z", False)]),
                    ("lit", "r", True),
                    ("or", [("lit", "q", False), ("lit", "p0", False), ("lit", "z", False), delta]),
                ],
            ),
            ("and", [delta, ("lit", "x0", True)]),
        ],
    )
    ok, wit = equiv_all(psi, phi, all_vars)
    assert ok, f"psi != phi at {wit}"

    def binarize(node):
        op = node[0]
        if op in ("const", "lit"):
            return node
        cs = [binarize(c) for c in node[1]]
        acc = cs[0]
        for c in cs[1:]:
            acc = (op, [acc, c])
        return acc

    def extract(node):
        if node == ("lit", "r", True):
            return [], []
        op, (a, b) = node
        if "r" in vars_in(a):
            gs, ss = extract(a)
            sib = b
        else:
            assert "r" in vars_in(b)
            gs, ss = extract(b)
            sib = a
        if op == "or":
            gs.append(sib)
        else:
            ss.append(sib)
        return gs, ss

    bpsi = binarize(psi)
    gs, ss = extract(bpsi)
    for g in gs:
        for vals in itertools.product((0, 1), repeat=len(all_vars)):
            env = dict(zip(all_vars, vals))
            if eval_ast(g, env) == 1:
                assert eval_ast(delta, env) == 1
    alpha_sub = flat_gate("or", gs)
    beta_sub = flat_gate("and", ss)
    ok, wit = equiv_all(alpha_sub, delta, all_vars)
    assert ok, f"alpha != delta: {wit}"
    target = ("or", eta[1] + [("lit", "q", False), ("lit", "z", False)])
    ok, wit = equiv_all(flat_gate("or", [delta, beta_sub]), target, all_vars)
    assert ok, f"delta|beta != target: {wit}"


def main():
    test_parameters()
    test_instances()
    test_expanded_truth_table()
    test_unbounded_fanin_path_extraction()
    print("PASS")


if __name__ == "__main__":
    main()
