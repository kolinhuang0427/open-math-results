"""
Standalone pure-Python exact verifier for COUNTEREXAMPLE.md:
Refutes Conjecture 1 of Glasser, Jonsson & Martin (arXiv:1504.04181v1 / TCS 2017)
via U_4' = { p*q : p != q primes } U { p^(2k+1) : p prime, k >= 0 }
(and powerful-only variant U_sq = { p^2*q^2 : p != q primes } U { p^(4k+2) : p prime, k >= 0 }).

Zero external dependencies, zero floats, zero divisions (/), zero randomness.
"""
import ast
import pathlib


def suite_0_ast_purity():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            violations.append(("float_const", node.lineno, node.value))
        elif isinstance(node, ast.Div):
            violations.append(("div_op", node.lineno))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            violations.append(("aug_div", node.lineno))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            violations.append(("float_call", node.lineno))
        elif isinstance(node, ast.Import) and any(a.name == "random" for a in node.names):
            violations.append(("import_random", node.lineno))
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            violations.append(("import_from_random", node.lineno))
    assert not violations, f"AST purity check failed: {violations}"
    print("[Suite 0] PASS: AST zero-float, zero-div, zero-random verified.")


def factor_exps(n):
    assert n >= 1
    exps = {}
    d = 2
    x = n
    while d * d <= x:
        while x % d == 0:
            exps[d] = exps.get(d, 0) + 1
            x //= d
        d += 1
    if x > 1:
        exps[x] = exps.get(x, 0) + 1
    return exps


def min_exp_verbatim(n):
    """
    Verbatim definition from arXiv:1504.04181v1 L904:
    smallest j >= 1 such that some prime p divides n with p^j | n and p^(j+1) nmid n.
    """
    assert n >= 2
    ex = factor_exps(n)
    primes = list(ex.keys())
    j = 1
    while True:
        for p in primes:
            pj = p ** j
            if n % pj == 0 and n % (pj * p) != 0:
                return j
        j += 1


def is_u4_prime(n):
    if n <= 1:
        return False
    ex = factor_exps(n)
    if len(ex) == 1:
        e = next(iter(ex.values()))
        return e % 2 == 1
    if len(ex) == 2:
        return sorted(ex.values()) == [1, 1]
    return False


def is_u_sq(n):
    if n <= 1:
        return False
    ex = factor_exps(n)
    if len(ex) == 1:
        e = next(iter(ex.values()))
        return e % 4 == 2
    if len(ex) == 2:
        return sorted(ex.values()) == [2, 2]
    return False


def suite_1_fo_definability():
    # Check FO formulas for U4' on {0..60}
    dom60 = list(range(61))

    def fo_zero(dom, z):
        return all(z * y == z for y in dom)

    def fo_one(dom, e):
        return all(e * y == y for y in dom)

    def fo_div(dom, a, b):
        return any(a * c == b for c in dom)

    def fo_prime(dom, p):
        if fo_zero(dom, p) or fo_one(dom, p):
            return False
        return all((fo_one(dom, a) or fo_one(dom, b)) for a in dom for b in dom if a * b == p)

    primes60 = [p for p in dom60 if fo_prime(dom60, p)]

    def fo_prime_pow(dom, plist, x):
        if fo_zero(dom, x) or fo_one(dom, x):
            return False
        return any(all(r == p for r in plist if fo_div(dom, r, x)) for p in plist)

    def fo_non_square(dom, x):
        return not any(y * y == x for y in dom)

    def fo_two_distinct_primes(plist, x):
        return any(p != q and p * q == x for p in plist for q in plist)

    for x in dom60:
        got = fo_two_distinct_primes(primes60, x) or (
            fo_prime_pow(dom60, primes60, x) and fo_non_square(dom60, x)
        )
        assert got == is_u4_prime(x), f"FO U4' mismatch at x={x}: {got} vs {is_u4_prime(x)}"

    # Check FO formula for U_sq on {0..100}
    dom100 = list(range(101))
    primes100 = [p for p in dom100 if fo_prime(dom100, p)]

    def fo_u_sq(x):
        if fo_zero(dom100, x) or fo_one(dom100, x):
            return False
        two22 = any(
            p != q and p * p * q * q == x
            for p in primes100
            for q in primes100
        )
        pp2mod4 = fo_prime_pow(dom100, primes100, x) and any(
            p * p * (y * y * y * y) == x
            for p in primes100
            for y in dom100
        )
        return two22 or pp2mod4

    for x in dom100:
        assert fo_u_sq(x) == is_u_sq(x), f"FO U_sq mismatch at x={x}"

    print("[Suite 1] PASS: FO formulas for U4' (0..60) and U_sq (0..100) match prime-factorization specs exactly (incl. 0,1).")


def suite_2_basis_and_geom():
    assert not is_u4_prime(0) and not is_u4_prime(1)
    assert not is_u_sq(0) and not is_u_sq(1)

    odd_basis_witnessed = []
    for k in range(31):
        val = 2 ** (2 * k + 1)
        assert is_u4_prime(val)
        me = min_exp_verbatim(val)
        assert me == 2 * k + 1
        odd_basis_witnessed.append(me)
    assert odd_basis_witnessed == [2 * k + 1 for k in range(31)]

    # Also check base 3 up to k=15
    for k in range(16):
        val = 3 ** (2 * k + 1)
        assert is_u4_prime(val) and min_exp_verbatim(val) == 2 * k + 1

    sq_basis_witnessed = []
    for k in range(16):
        val = 2 ** (4 * k + 2)
        assert is_u_sq(val)
        me = min_exp_verbatim(val)
        assert me == 4 * k + 2
        sq_basis_witnessed.append(me)
    assert sq_basis_witnessed == [4 * k + 2 for k in range(16)]

    # Check Proposition prop:P geometric progression fails for all m in 2..500
    for m in range(2, 501):
        assert not (is_u4_prime(m) and is_u4_prime(m * m)), f"m={m} satisfies m,m^2 in U4'"
        assert not (is_u_sq(m) and is_u_sq(m * m)), f"m={m} satisfies m,m^2 in U_sq"

    print("[Suite 2] PASS: basis(U4') covers 1..61 odd, basis(U_sq) covers 2..62 (2 mod 4); no {m,m^2} for m<=500.")


def suite_3_pp_primes_exhaustive():
    limit = 20000
    u4_list = [n for n in range(2, limit + 1) if is_u4_prime(n)]
    u4_set = set(u4_list)
    u4_witnesses = set()
    for u in u4_list:
        for v in u4_list:
            z = u * v
            if z > limit:
                break
            if z in u4_set:
                ex = factor_exps(u)
                assert len(ex) == 1 and next(iter(ex.values())) == 1, (u, v, z)
                u4_witnesses.add(u)
    expected_primes = {n for n in range(2, limit // 2 + 1) if len(factor_exps(n)) == 1 and next(iter(factor_exps(n).values())) == 1}
    assert u4_witnesses == expected_primes

    usq_list = [n for n in range(2, limit + 1) if is_u_sq(n)]
    usq_set = set(usq_list)
    usq_witnesses = set()
    for u in usq_list:
        for v in usq_list:
            z = u * v
            if z > limit:
                break
            if z in usq_set:
                ex = factor_exps(u)
                assert len(ex) == 1 and next(iter(ex.values())) == 2, (u, v, z)
                usq_witnesses.add(u)
    expected_psq = {p * p for p in expected_primes if p * p * 4 <= limit}
    assert usq_witnesses == expected_psq

    print(f"[Suite 3] PASS: Exhaustive check <= {limit}: {len(u4_witnesses)} prime witnesses for U4' and {len(usq_witnesses)} p^2 witnesses for U_sq, 0 spurious triples.")


def solve_1in3_sat_all(n_vars, clauses):
    sols = []
    for mask in range(1 << n_vars):
        tau = [(mask >> i) & 1 for i in range(n_vars)]
        if all(tau[a] + tau[b] + tau[c] == 1 for a, b, c in clauses):
            sols.append(tau)
    return sols


def build_csp_u4(n_vars, clauses):
    var_names = (
        ["p0", "v0", "z0"]
        + [f"x_{i}" for i in range(n_vars)]
        + [f"xb_{i}" for i in range(n_vars)]
        + [f"t_{c}" for c in range(len(clauses))]
    )
    u4_atoms = ["p0", "v0", "z0"]
    mul_atoms = [("p0", "v0", "z0")]
    for i in range(n_vars):
        mul_atoms.append((f"x_{i}", f"xb_{i}", "p0"))
    for c, (a, b, d) in enumerate(clauses):
        mul_atoms.append((f"x_{a}", f"x_{b}", f"t_{c}"))
        mul_atoms.append((f"t_{c}", f"x_{d}", "p0"))
    return var_names, u4_atoms, mul_atoms


def eval_csp_u4(assignment, u4_atoms, mul_atoms):
    for v in u4_atoms:
        if not is_u4_prime(assignment[v]):
            return False
    for a, b, c in mul_atoms:
        if assignment[a] * assignment[b] != assignment[c]:
            return False
    return True


def enumerate_bounded_csp_solutions(n_vars, clauses, dom_max=10):
    """
    Exhaustively find ALL solutions s: V -> {0, 1, ..., dom_max} (explicitly including 0 and 1!)
    using constraint propagation / backtracking.
    """
    var_names, u4_atoms, mul_atoms = build_csp_u4(n_vars, clauses)
    u4_dom = [n for n in range(dom_max + 1) if is_u4_prime(n)]
    full_dom = list(range(dom_max + 1))

    # Candidate pairs (p0, v0, z0) in u4_dom^3 with p0 * v0 = z0
    sols = []
    for p0 in u4_dom:
        for v0 in u4_dom:
            z0 = p0 * v0
            if z0 > dom_max or z0 not in u4_dom:
                continue
            # All divisors of p0 in {0..dom_max}
            div_pairs = [(x, xb) for x in full_dom for xb in full_dom if x * xb == p0]
            # Backtrack on x_0..x_{n-1}
            n = n_vars

            def bt(idx, xs, xbs):
                if idx == n:
                    ts = []
                    for a, b, d in clauses:
                        prod_ab = xs[a] * xs[b]
                        if prod_ab > dom_max or prod_ab * xs[d] != p0:
                            return
                        ts.append(prod_ab)
                    assign = {"p0": p0, "v0": v0, "z0": z0}
                    for i in range(n):
                        assign[f"x_{i}"] = xs[i]
                        assign[f"xb_{i}"] = xbs[i]
                    for ci, tv in enumerate(ts):
                        assign[f"t_{ci}"] = tv
                    assert eval_csp_u4(assign, u4_atoms, mul_atoms)
                    sols.append(assign)
                    return
                for xv, xbv in div_pairs:
                    xs.append(xv)
                    xbs.append(xbv)
                    bt(idx + 1, xs, xbs)
                    xs.pop()
                    xbs.pop()

            bt(0, [], [])
    return var_names, u4_atoms, mul_atoms, sols


def suite_4_reduction_verification():
    # Bounded-domain exhaustive test (explicitly allowing 0 and 1) on small instances
    small_cases = [
        ("empty_clauses_2vars", 2, []),
        ("single_clause", 3, [(0, 1, 2)]),
        ("repeated_var_clause_sat", 2, [(0, 0, 1)]),
        ("repeated_var_conflict_unsat", 2, [(0, 0, 1), (1, 1, 0)]),
        ("two_clauses_sat", 4, [(0, 1, 2), (1, 2, 3)]),
        ("forced_conflict_unsat", 4, [(0, 1, 2), (0, 1, 3), (2, 3, 2)]),
        ("k4_parity_unsat", 4, [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]),
    ]
    for name, nv, clauses in small_cases:
        sat_sols = solve_1in3_sat_all(nv, clauses)
        vnames, u4_atoms, mul_atoms, csp_sols = enumerate_bounded_csp_solutions(nv, clauses, dom_max=10)
        assert len(vnames) == 3 + 2 * nv + len(clauses)
        assert len(u4_atoms) == 3 and len(mul_atoms) == 1 + nv + 2 * len(clauses)
        assert (len(sat_sols) > 0) == (len(csp_sols) > 0), (name, len(sat_sols), len(csp_sols))
        # Verify EVERY bounded CSP solution (even though 0,1,4,6,8,9,10 were allowed) decodes cleanly!
        for assign in csp_sols:
            p0 = assign["p0"]
            ex = factor_exps(p0)
            assert len(ex) == 1 and next(iter(ex.values())) == 1
            tau = []
            for i in range(nv):
                assert assign[f"x_{i}"] in (1, p0)
                tau.append(1 if assign[f"x_{i}"] == p0 else 0)
            assert tau in sat_sols, (name, assign, tau)
        # Verify EVERY 1-in-3-SAT solution maps to a valid CSP assignment with p0=2,v0=3,z0=6
        for tau in sat_sols:
            assign = {"p0": 2, "v0": 3, "z0": 6}
            for i in range(nv):
                assign[f"x_{i}"] = 2 if tau[i] == 1 else 1
                assign[f"xb_{i}"] = 1 if tau[i] == 1 else 2
            for ci, (a, b, d) in enumerate(clauses):
                assign[f"t_{ci}"] = assign[f"x_{a}"] * assign[f"x_{b}"]
            assert eval_csp_u4(assign, u4_atoms, mul_atoms)

    # Also verify completeness embedding on a 6-variable SAT instance
    nv6, cl6 = 6, [(0, 1, 2), (2, 3, 4), (1, 4, 5), (0, 3, 5)]
    sols6 = solve_1in3_sat_all(nv6, cl6)
    assert len(sols6) > 0
    _, u4_6, mul_6 = build_csp_u4(nv6, cl6)
    tau6 = sols6[0]
    a6 = {"p0": 2, "v0": 3, "z0": 6}
    for i in range(nv6):
        a6[f"x_{i}"] = 2 if tau6[i] == 1 else 1
        a6[f"xb_{i}"] = 1 if tau6[i] == 1 else 2
    for ci, (a, b, d) in enumerate(cl6):
        a6[f"t_{ci}"] = a6[f"x_{a}"] * a6[f"x_{b}"]
    assert eval_csp_u4(a6, u4_6, mul_6)

    print(f"[Suite 4] PASS: {len(small_cases)} exhaustive {{0..10}} reductions + 6-var embedding verified (0 spurious 0/1 solutions).")


if __name__ == "__main__":
    suite_0_ast_purity()
    suite_1_fo_definability()
    suite_2_basis_and_geom()
    suite_3_pp_primes_exhaustive()
    suite_4_reduction_verification()
    print("PASS")
