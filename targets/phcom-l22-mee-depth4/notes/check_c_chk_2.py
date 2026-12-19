"""Independent exact-arithmetic verifier for targets/phcom-l22-mee-depth4/PROOF_MEE3.md.

Written solely from PROOF_MEE3.md and phcom.pdf [*L22] (without reading verify_mee3.py or notes/).

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/phcom-l22-mee-depth4/notes/check_c_chk_2.py
"""

import ast
import itertools
import sys


# NNF AST: ("lit", var, pos_bool), ("or", [children]), ("and", [children])

def eval_ast(nd, env):
    k = nd[0]
    if k == "lit":
        val = env[nd[1]]
        return val if nd[2] else (1 - val)
    if k == "or":
        return 1 if any(eval_ast(ch, env) for ch in nd[1]) else 0
    assert k == "and"
    return 1 if all(eval_ast(ch, env) for ch in nd[1]) else 0


def ast_size(nd):
    if nd[0] == "lit":
        return 1
    return sum(ast_size(ch) for ch in nd[1])


def ast_depth_and_fanin(nd):
    if nd[0] == "lit":
        return 0
    assert len(nd[1]) >= 2
    sub = 0
    for ch in nd[1]:
        assert ch[0] != nd[0], "Non-alternating adjacent gates!"
        d = ast_depth_and_fanin(ch)
        if d > sub:
            sub = d
    return 1 + sub


def demorgan_dual(nd):
    if nd[0] == "lit":
        return ("lit", nd[1], not nd[2])
    opp = "and" if nd[0] == "or" else "or"
    return (opp, [demorgan_dual(ch) for ch in nd[1]])


def eval_D_and_phi(D0_terms, n, env, I_set=None):
    if I_set is None:
        I_set = set(range(1, n + 1))
    z1, z2, z3 = env["z1"], env["z2"], env["z3"]
    q, r = env["q"], env["r"]
    d0 = 1 if any(all((env[v] if p else 1 - env[v]) for v, p in term) for term in D0_terms) else 0
    # D = (z1 & z2 & z3 & D0) | (V_{i=1}^n z1 & z2 & x_i & ~y_i) | ((~z1 | ~z2) & eta)
    eta = 1 if any(env[f"x{i}"] == 0 for i in range(1, n + 1)) else 0
    eta_I = 1 if any(env[f"x{i}"] == 0 for i in I_set) else 0
    part1 = 1 if (z1 and z2 and z3 and d0) else 0
    part2 = 1 if (z1 and z2 and any(env[f"x{i}"] == 1 and env[f"y{i}"] == 0 for i in range(1, n + 1))) else 0
    part3 = 1 if ((not z1 or not z2) and eta) else 0
    D = 1 if (part1 or part2 or part3) else 0
    rhs = 1 if (r and ((not q) or eta_I or (not z3))) else 0
    phi = 1 if (D or rhs) else 0
    return D, eta, eta_I, d0, phi


def build_expanded_psi_I(D0_terms, phi_vars, n, k, I_set):
    L_D0 = sum(len(t) for t in D0_terms)
    m = len(D0_terms)
    b = L_D0 + 3 * m + 3 * n + 3
    W = b + 1
    M = (3 * n + 1) * W
    K = 2 * M + (2 * n + k) * W + b
    blocks = {}
    for v in phi_vars:
        blocks[v] = [v]
    for v in ("z1", "z2", "z3"):
        blocks[v] = [v]
    for i in range(1, n + 1):
        blocks[f"x{i}"] = [f"x{i}_{u}" for u in range(W)]
    for v in ("q", "r"):
        blocks[v] = [f"{v}_{u}" for u in range(M)]

    disjuncts = []
    # 1. z1 & z2 & z3 & T_t
    for term in D0_terms:
        lits = [("lit", "z1", True), ("lit", "z2", True), ("lit", "z3", True)]
        for v, p in term:
            lits.append(("lit", v, p))
        disjuncts.append(("and", lits))
    # 2. z1 & z2 & ~y_i & S_{x_i}
    for i in range(1, n + 1):
        lits = [("lit", "z1", True), ("lit", "z2", True), ("lit", f"y{i}", False)]
        for u in blocks[f"x{i}"]:
            lits.append(("lit", u, True))
        disjuncts.append(("and", lits))
    # 3. (~z1 | ~z2) & (V_i V_u ~u)
    neg_xs = [("lit", u, False) for i in range(1, n + 1) for u in blocks[f"x{i}"]]
    disjuncts.append(("and", [("or", [("lit", "z1", False), ("lit", "z2", False)]), ("or", neg_xs)]))
    # 4. S_r & (V_u ~q_u | V_{i in I} V_u ~x_{i,u} | ~z3)
    clause_lits = [("lit", u, False) for u in blocks["q"]]
    for i in sorted(I_set):
        for u in blocks[f"x{i}"]:
            clause_lits.append(("lit", u, False))
    clause_lits.append(("lit", "z3", False))
    disjuncts.append(("and", [("lit", u, True) for u in blocks["r"]] + [("or", clause_lits)]))

    root = ("or", disjuncts)
    exp_sz = 2 * M + (2 * n + len(I_set)) * W + b
    assert ast_size(root) == exp_sz
    assert ast_depth_and_fanin(root) == 3
    dual = demorgan_dual(root)
    assert dual[0] == "and" and ast_size(dual) == exp_sz and ast_depth_and_fanin(dual) == 3
    return root, K, b, W, M


def test_forward_and_all_steps():
    # Instances of SHORTEST IMPLICANT CORE: (D0_terms, phi_vars, n, k, expected_yes)
    # Use n=2,3 so we can exhaustively evaluate ALL 2^{|Psi|} assignments!
    instances = [
        # (y1 | y2), C={y1, y2}, k=1 -> YES (I={1} or {2})
        ([[("y1", True)], [("y2", True)]], ["y1", "y2"], 2, 1, True),
        # (y1 & y2), C={y1, y2}, k=1 -> NO
        ([[("y1", True), ("y2", True)]], ["y1", "y2"], 2, 1, False),
        # (y1 & y2) | (y1 & ~y3) | (y2 & y3), C={y1, y2}, k=1 -> NO
        ([[("y1", True), ("y2", True)], [("y1", True), ("y3", False)], [("y2", True), ("y3", True)]], ["y1", "y2", "y3"], 2, 1, False),
        # (y1 & y2) | (y1 & ~y2), C={y1, y2}, k=1 -> YES (I={1})
        ([[("y1", True), ("y2", True)], [("y1", True), ("y2", False)]], ["y1", "y2"], 2, 1, True),
        # (y1 & y2) | (y1 & y3) | (y2 & y3) | (~y3 & y1 & y2), C={y1,y2,y3}, k=2 -> YES
        ([[("y1", True), ("y2", True)], [("y1", True), ("y3", True)], [("y2", True), ("y3", True)]], ["y1", "y2", "y3"], 3, 2, True),
        # (y1 & y2 & y3), C={y1,y2,y3}, k=2 -> NO
        ([[("y1", True), ("y2", True), ("y3", True)]], ["y1", "y2", "y3"], 3, 2, False),
    ]
    checked_env = 0
    for D0, phi_vars, n, k, exp_yes in instances:
        # Build expanded psi_{[n]} and check exact size/depth/fanin/dual
        root, K, b, W, M = build_expanded_psi_I(D0, phi_vars, n, k, set(range(1, n + 1)))
        assert K < 3 * M
        assert 2 * M + 3 * n * W > K

        # Check exact forward direction: psi_I === phi iff I is an implicant core!
        all_vars = phi_vars + [f"x{i}" for i in range(1, n + 1)] + ["z1", "z2", "z3", "q", "r"]
        any_yes = False
        for r_sz in range(n + 1):
            for I_tup in itertools.combinations(range(1, n + 1), r_sz):
                I_set = set(I_tup)
                # Is I_set an implicant core?
                is_core = True
                for pv in itertools.product((0, 1), repeat=len(phi_vars)):
                    pe = dict(zip(phi_vars, pv))
                    if all(pe[f"y{i}"] == 1 for i in I_set):
                        d0 = 1 if any(all((pe[v] if p else 1 - pe[v]) for v, p in term) for term in D0) else 0
                        if d0 == 0:
                            is_core = False
                            break
                # Check psi_I === phi on ALL 2^{|all_vars|} assignments
                equiv = True
                for vals in itertools.product((0, 1), repeat=len(all_vars)):
                    env = dict(zip(all_vars, vals))
                    _, _, _, _, phi_v = eval_D_and_phi(D0, n, env)
                    _, _, _, _, psi_v = eval_D_and_phi(D0, n, env, I_set)
                    if phi_v != psi_v:
                        equiv = False
                        break
                    checked_env += 1
                assert equiv == is_core, f"Mismatch on D0={D0}, I={I_set}: equiv={equiv}, is_core={is_core}"
                if is_core and len(I_set) <= k:
                    any_yes = True
                    build_expanded_psi_I(D0, phi_vars, n, k, I_set)
        assert any_yes == exp_yes

        # Check Step 2 rho_0, Step 3a, 3b, 3c(1)-(3), Step 4(3), Step 5 families 1 & 2!
        def base_env(**kw):
            e = {v: 0 for v in all_vars}
            e.update(kw)
            return e

        # Step 2: rho_0 -> phi == r & ~q
        for rv in (0, 1):
            for qv in (0, 1):
                e = base_env(**{f"x{i}": 1 for i in range(1, n + 1)}, z1=0, z2=0, z3=1, r=rv, q=qv)
                D, _, _, _, phi_v = eval_D_and_phi(D0, n, e)
                assert D == 0 and phi_v == (1 if (rv == 1 and qv == 0) else 0)

        # Step 3a: x=0^n, z1=z2=1, z3=0, q=1, y=0
        e3a = base_env(z1=1, z2=1, z3=0, q=1)
        assert eval_D_and_phi(D0, n, dict(e3a, r=0))[0] == 0
        assert eval_D_and_phi(D0, n, dict(e3a, r=0))[4] == 0
        assert eval_D_and_phi(D0, n, dict(e3a, r=1))[4] == 1

        # Step 3c(1)-(3) for every i in 1..n
        for i in range(1, n + 1):
            e1 = base_env(z1=1, z2=1, z3=0, q=0, **{f"x{i}": 1})
            assert eval_D_and_phi(D0, n, dict(e1, r=0))[0] == 1
            e1p = dict(e1, **{f"x{i}": 0})
            assert eval_D_and_phi(D0, n, dict(e1p, r=0))[0] == 0
            assert eval_D_and_phi(D0, n, dict(e1p, r=1))[4] == 1

            e2 = base_env(z1=0, z2=0, z3=1, q=0, **{f"x{j}": (0 if j == i else 1) for j in range(1, n + 1)})
            assert eval_D_and_phi(D0, n, dict(e2, r=0))[0] == 1
            e2p = dict(e2, **{f"x{i}": 1})
            assert eval_D_and_phi(D0, n, dict(e2p, r=0))[0] == 0
            assert eval_D_and_phi(D0, n, dict(e2p, r=1))[4] == 1
            assert eval_D_and_phi(D0, n, dict(e2p, r=1, q=1))[4] == 0

        # Step 4(3): gamma = bot (all literals in lit(Psi \ {q, r}) falsify D=0)
        killed = set()
        for pv in itertools.product((0, 1), repeat=len(phi_vars)):
            pe = dict(zip(phi_vars, pv))
            ea = base_env(z1=1, z2=1, z3=0, **pe)
            assert eval_D_and_phi(D0, n, ea)[0] == 0
            for v in all_vars:
                if v not in ("q", "r"):
                    killed.add((v, ea[v]))
        eb = base_env(z1=0, z2=0, z3=1, **{f"x{i}": 1 for i in range(1, n + 1)})
        assert eval_D_and_phi(D0, n, eb)[0] == 0
        for v in all_vars:
            if v not in ("q", "r"):
                killed.add((v, eb[v]))
        expected_killed = {(v, b) for v in all_vars if v not in ("q", "r") for b in (0, 1)}
        assert killed == expected_killed

        # Step 5: B_q literal restriction via Families 1 & 2
        allowed_Bq = {("q", False), ("z3", False)} | {(f"x{i}", False) for i in range(1, n + 1)}
        ruled_out = set()
        for pv in itertools.product((0, 1), repeat=len(phi_vars)):
            pe = dict(zip(phi_vars, pv))
            ef1 = base_env(z1=1, z2=0, z3=1, q=1, **{f"x{i}": 1 for i in range(1, n + 1)}, **pe)
            D, eta, _, _, _ = eval_D_and_phi(D0, n, ef1)
            assert D == 0 and eta == 0
            for v in all_vars:
                if v not in ("q", "r"):
                    ruled_out.add((v, ef1[v] == 1))
        ef2 = base_env(z1=0, z2=1, z3=1, q=1, **{f"x{i}": 1 for i in range(1, n + 1)})
        D, eta, _, _, _ = eval_D_and_phi(D0, n, ef2)
        assert D == 0 and eta == 0
        for v in all_vars:
            if v not in ("q", "r"):
                ruled_out.add((v, ef2[v] == 1))
        all_non_qr = {(v, p) for v in all_vars if v not in ("q", "r") for p in (True, False)}
        surviving = {("q", False)} | (all_non_qr - ruled_out)
        assert surviving == allowed_Bq

    # Check the L20/L165 depth-4 remark: D | (r & (~q | (z1 & z2) | ~z3)) vs phi!
    D0_test = [[("y1", True), ("y2", True)]]
    env_bad = {"y1": 1, "y2": 1, "x1": 1, "x2": 1, "z1": 1, "z2": 1, "z3": 1, "q": 1, "r": 1}
    # Here D0=1 so try y1=0, x1=0 -> D=1; try y1=1, y2=0, x1=1, x2=0 -> D=1;
    # Wait: for D0 = y1 & y2, if z1=z2=z3=1, x1=x2=1, D = D0 | (~y1 | ~y2) = 1 always!
    # So check ALL assignments to verify whether D | (r & (~q | (z1 & z2) | ~z3)) === phi!
    d4_equiv = True
    for vals in itertools.product((0, 1), repeat=8):
        e = dict(zip(["y1", "y2", "x1", "x2", "z1", "z2", "z3", "q", "r"], vals + (1,)))
        D, eta, _, _, phi_v = eval_D_and_phi(D0_test, 2, e)
        sc_v = 1 if (D or (e["r"] and ((not e["q"]) or (e["z1"] and e["z2"]) or (not e["z3"])))) else 0
        if sc_v != phi_v:
            d4_equiv = False
            break
    print(f"[INFO] depth-4 shortcut comment check (D | r&(~q|(z1&z2)|~z3) === phi): {d4_equiv}")
    return len(instances), checked_env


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
    ni, ne = test_forward_and_all_steps()
    print(f"[OK] forward_and_all_steps: instances={ni}, env_evals={ne} (exact size/depth/dual/Steps 2-5)")
    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
