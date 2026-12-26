import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.Invert,
    )
    banned_names = {
        "divmod",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "getattr",
        "setattr",
        "delattr",
        "globals",
        "locals",
        "vars",
    }
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, ("bad import", alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(("ImportFrom not allowed", node.module))
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in ("float", "complex"), ("bad literal", tname)
        elif isinstance(node, banned_ops):
            raise AssertionError(("banned op", type(node).__name__, node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(("banned name", node.id, node.lineno))
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            raise AssertionError(("banned attr", node.attr, node.lineno))
    return node_count


def div_and_rem(a, b):
    assert a >= 0 and b > 0
    q = 0
    r = a
    while r >= b:
        r = r - b
        q = q + 1
    return q, r


def pow2(k):
    res = 1
    i = 0
    while i < k:
        res = res + res
        i = i + 1
    return res


def int_to_bits(val, length):
    bits = [0] * length
    cur = val
    pos = length - 1
    while pos >= 0:
        q, r = div_and_rem(cur, 2)
        bits[pos] = r
        cur = q
        pos = pos - 1
    assert cur == 0
    return tuple(bits)


def eval_cnf(clauses, tau):
    # tau: tuple of 0/1 indexed by 0..n-1 (var 1..n)
    for cl in clauses:
        ok = False
        for var_idx, is_pos in cl:
            val = tau[var_idx - 1]
            if (is_pos and val == 1) or ((not is_pos) and val == 0):
                ok = True
                break
        if not ok:
            return False
    return True


def check_acyclic_and_sinks(num_vars, p_plus_fn, p_minus_fn, potential_fn=None, expect_cp_net=False):
    total = pow2(num_vars)
    adj = {}
    sinks = []
    for mask in range(total):
        gamma = int_to_bits(mask, num_vars)
        if expect_cp_net:
            for v in range(num_vars):
                pp = p_plus_fn(v, gamma)
                pm = p_minus_fn(v, gamma)
                assert not (pp and pm), ("not locally consistent", v, gamma)
                assert pp or pm, ("not locally complete", v, gamma)
        outs = []
        for v in range(num_vars):
            if gamma[v] == 0 and p_plus_fn(v, gamma):
                nxt = list(gamma)
                nxt[v] = 1
                nt = tuple(nxt)
                if potential_fn is not None:
                    assert potential_fn(nt) > potential_fn(gamma), ("potential not strict", gamma, nt)
                outs.append(nt)
            elif gamma[v] == 1 and p_minus_fn(v, gamma):
                nxt = list(gamma)
                nxt[v] = 0
                nt = tuple(nxt)
                if potential_fn is not None:
                    assert potential_fn(nt) > potential_fn(gamma), ("potential not strict", gamma, nt)
                outs.append(nt)
        adj[gamma] = outs
        if not outs:
            sinks.append(gamma)

    # Iterative Kahn topological sort to independently verify global acyclicity
    indeg = {}
    for g in adj:
        indeg[g] = 0
    for g in adj:
        for h in adj[g]:
            indeg[h] = indeg[h] + 1
    queue = [g for g in adj if indeg[g] == 0]
    visited = 0
    head = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        visited = visited + 1
        for h in adj[u]:
            indeg[h] = indeg[h] - 1
            if indeg[h] == 0:
                queue.append(h)
    is_acyclic = visited == total
    return is_acyclic, sinks, adj


def dominates_all(adj, target):
    # Check whether every node in adj can reach target (reverse BFS)
    rev = {}
    for u in adj:
        rev[u] = []
    for u in adj:
        for v in adj[u]:
            rev[v].append(u)
    seen = {target}
    queue = [target]
    head = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        for p in rev[u]:
            if p not in seen:
                seen.add(p)
                queue.append(p)
    return len(seen) == len(adj)


def test_cp_net_construction():
    # Variables ordering: x_0..x_n (0..n), x'_0..x'_n (n+1..2n+1), y (2n+2)
    cases = [
        # (n, clauses, name)
        (0, [], "const_true"),
        (0, [[]], "const_false"),
        (1, [[(1, True)]], "n1_single_1"),
        (1, [[(1, False)]], "n1_single_0"),
        (1, [[(1, True)], [(1, False)]], "n1_unsat"),
        (1, [[(1, True), (1, False)]], "n1_taut"),
        (2, [[(1, True)], [(2, True)]], "n2_unique_all1"),
        (2, [[(1, True), (2, True)], [(1, False), (2, False)]], "n2_xor"),
        (2, [[(1, True), (2, True)], [(1, True), (2, False)], [(1, False), (2, True)], [(1, False), (2, False)]], "n2_unsat"),
        (3, [[(1, True)], [(2, True)], [(3, True)]], "n3_unique_all1"),
        (3, [[(1, True), (2, False), (3, True)], [(1, False), (2, True), (3, False)], [(1, True), (2, True), (3, False)]], "n3_sat"),
        (
            3,
            [
                [(1, True), (2, True), (3, True)],
                [(1, True), (2, True), (3, False)],
                [(1, True), (2, False), (3, True)],
                [(1, True), (2, False), (3, False)],
                [(1, False), (2, True), (3, True)],
                [(1, False), (2, True), (3, False)],
                [(1, False), (2, False), (3, True)],
                [(1, False), (2, False), (3, False)],
            ],
            "n3_unsat",
        ),
    ]
    checked = 0
    for n, clauses, name in cases:
        nvars = (n + 1) + (n + 1) + 1
        y_idx = nvars - 1
        off = n + 1

        # Count models of phi
        models = []
        tot_tau = pow2(n)
        for tm in range(tot_tau):
            tau = int_to_bits(tm, n) if n > 0 else ()
            if eval_cnf(clauses, tau):
                models.append(tau)
        is_unsat = len(models) == 0

        def psi_val(gamma):
            return gamma[0] == 0 and eval_cnf(clauses, gamma[1:off])

        def eq_val(gamma):
            for i in range(off):
                if gamma[i] != gamma[off + i]:
                    return False
            return True

        def pp(v, gamma):
            if v == y_idx:
                return (not psi_val(gamma)) or (not eq_val(gamma))
            if v < off:
                return gamma[y_idx] == 1 or gamma[off + v] == 1
            return gamma[y_idx] == 1 or gamma[v - off] == 1

        def pm(v, gamma):
            if v == y_idx:
                return psi_val(gamma) and eq_val(gamma)
            if v < off:
                return gamma[y_idx] == 0 and gamma[off + v] == 0
            return gamma[y_idx] == 0 and gamma[v - off] == 0

        def pot(gamma):
            if gamma[y_idx] == 1:
                return (n + 2) + sum(gamma[: y_idx])
            dist = 0
            for i in range(off):
                if gamma[i] != gamma[off + i]:
                    dist = dist + 1
            if dist > 0:
                return off - dist
            if psi_val(gamma):
                return (3 * n) + 5
            return off

        acyclic, sinks, adj = check_acyclic_and_sinks(nvars, pp, pm, potential_fn=pot, expect_cp_net=True)
        assert acyclic, ("cycle!", name)
        alpha_star = tuple([1] * nvars)
        expected_sinks = {alpha_star}
        for tau in models:
            s = (0,) + tau + (0,) + tau + (0,)
            expected_sinks.add(s)
        assert set(sinks) == expected_sinks, ("sink mismatch", name, len(sinks), len(expected_sinks))
        assert dominates_all(adj, alpha_star) == is_unsat, ("dom mismatch", name)
        has_dom = False
        for s in sinks:
            if dominates_all(adj, s):
                has_dom = True
                break
        assert has_dom == is_unsat, ("exists-dom mismatch", name)
        checked = checked + 1

    # Mutation 1: drop dummy x_0 on n=1 unique model (x_1) => alpha* is NOT a sink, 1 sink total (false positive!)
    def mut1_test():
        # Variables: x_1 (0), x'_1 (1), y (2); phi = (x_1)
        def pp(v, g):
            if v == 2:
                return (not (g[0] == 1)) or (g[0] != g[1])
            if v == 0:
                return g[2] == 1 or g[1] == 1
            return g[2] == 1 or g[0] == 1

        def pm(v, g):
            return not pp(v, g)

        acyc, sinks, _ = check_acyclic_and_sinks(3, pp, pm, expect_cp_net=True)
        assert acyc and len(sinks) == 1 and sinks[0] == (1, 1, 0)  # alpha*=(1,1,1) lost!

    mut1_test()

    # Mutation 2: drop Eq(x,x') from p^-(y) on n=1 phi=(x_1) => creates a cycle!
    def mut2_test():
        # Variables: x_0 (0), x_1 (1), x'_0 (2), x'_1 (3), y (4)
        def pp(v, g):
            if v == 4:
                return not (g[0] == 0 and g[1] == 1)
            if v < 2:
                return g[4] == 1 or g[2 + v] == 1
            return g[4] == 1 or g[v - 2] == 1

        def pm(v, g):
            return not pp(v, g)

        acyc, _, _ = check_acyclic_and_sinks(5, pp, pm, expect_cp_net=True)
        assert not acyc  # cycle MUST appear without Eq(x,x')!

    mut2_test()
    return checked


def test_conj_gcp_construction():
    # Each clause has 3 literals (padded if shorter).
    # Variables: x_0..x_n (0..n), a_1..a_m, c_1..c_m, g_1..g_m, y.
    cases = [
        (1, [[(1, True), (1, True), (1, True)]], "m1_single_1"),
        (1, [[(1, False), (1, False), (1, False)]], "m1_single_0"),
        (1, [[(1, True), (1, False), (1, True)]], "m1_taut"),
        (1, [[(1, True), (1, True), (1, True)], [(1, False), (1, False), (1, False)]], "m2_unsat"),
        (2, [[(1, True), (2, True), (2, True)], [(1, False), (2, False), (2, False)]], "m2_xor"),
        (2, [[(1, True), (1, True), (1, True)], [(2, True), (2, True), (2, True)]], "m2_unique_all1"),
        (1, [[(1, True), (1, True), (1, True)], [(1, True), (1, False), (1, True)], [(1, False), (1, True), (1, True)]], "m3_single_1"),
        (2, [[(1, True), (2, True), (2, True)], [(1, True), (2, False), (2, False)], [(1, False), (2, True), (2, True)], [(1, False), (2, False), (2, False)]], "m4_unsat_struct"),
    ]
    checked = 0
    for n, clauses, name in cases:
        m = len(clauses)
        x_end = n + 1
        a_off = x_end
        c_off = a_off + m
        g_off = c_off + m
        y_idx = g_off + m
        nvars = y_idx + 1

        # Build parent sets and verify conjunctive form, self-exclusion, and max_parents <= 3
        parents = [set() for _ in range(nvars)]
        for i in range(x_end):
            parents[i].add(y_idx)
        for j, cl in enumerate(clauses):
            assert len(cl) == 3
            l1, l2, l3 = cl
            aj = a_off + j
            cj = c_off + j
            gj = g_off + j
            parents[aj].add(y_idx)
            if not (l1[0] == l2[0] and l1[1] != l2[1]):
                parents[aj].add(l1[0])
                parents[aj].add(l2[0])
            parents[cj].add(y_idx)
            parents[cj].add(aj)
            parents[cj].add(l3[0])
            prev_g = 0 if j == 0 else g_off + (j - 1)
            parents[gj].add(prev_g)
            parents[gj].add(cj)
        parents[y_idx].add(g_off + (m - 1))
        for v in range(nvars):
            assert v not in parents[v], ("self-dep", name, v)
            assert len(parents[v]) <= 3, ("indeg > 3", name, v, parents[v])

        def lit_neg(lit, gamma):
            vi, is_pos = lit
            return (gamma[vi] == 0) if is_pos else (gamma[vi] == 1)

        def pp(v, gamma):
            if v < x_end:
                return gamma[y_idx] == 1
            if v < c_off:
                j = v - a_off
                l1, l2, _ = clauses[j]
                return gamma[y_idx] == 1 or (lit_neg(l1, gamma) and lit_neg(l2, gamma))
            if v < g_off:
                j = v - c_off
                _, _, l3 = clauses[j]
                return gamma[y_idx] == 1 or (gamma[a_off + j] == 1 and lit_neg(l3, gamma))
            if v < y_idx:
                j = v - g_off
                prev_g = 0 if j == 0 else g_off + (j - 1)
                return gamma[prev_g] == 1 or gamma[c_off + j] == 1
            return gamma[g_off + (m - 1)] == 1

        def pm(v, gamma):
            return False

        def eval_lit(lit, tau):
            vi, is_pos = lit
            return (tau[vi - 1] == 1) if is_pos else (tau[vi - 1] == 0)

        # Exact expected sink count formula from PROOF.md Section 3
        models = []
        tot_tau = pow2(n)
        expected_y0_count = 0
        for tm in range(tot_tau):
            tau = int_to_bits(tm, n)
            if eval_cnf(clauses, tau):
                models.append(tau)
                free = 0
                for cl in clauses:
                    l1, l2, l3 = cl
                    if (eval_lit(l1, tau) or eval_lit(l2, tau)) and eval_lit(l3, tau):
                        free = free + 1
                expected_y0_count = expected_y0_count + pow2(free)
        is_unsat = len(models) == 0

        if nvars <= 12:
            acyclic, sinks, adj = check_acyclic_and_sinks(nvars, pp, pm, potential_fn=sum, expect_cp_net=False)
            assert acyclic, ("cycle!", name)
            alpha_star = tuple([1] * nvars)
            assert alpha_star in sinks
            assert len(sinks) == 1 + expected_y0_count, ("sink count", name, len(sinks), 1 + expected_y0_count)
            assert dominates_all(adj, alpha_star) == is_unsat, ("dom mismatch", name)
            has_dom = False
            for s in sinks:
                if dominates_all(adj, s):
                    has_dom = True
                    break
            assert has_dom == is_unsat, ("exists-dom mismatch", name)
        else:
            # Structural check for m=4, n=2 (16 vars): verify y=0 sinks directly
            # By proof, y=0 forces g_m=..=g_1=x_0=0 and c_1=..=c_m=0, leaving only (tau, a)
            y0_sinks = 0
            for tm in range(tot_tau):
                tau = int_to_bits(tm, n)
                for am in range(pow2(m)):
                    ab = int_to_bits(am, m)
                    g = [0] * nvars
                    for i in range(n):
                        g[1 + i] = tau[i]
                    for j in range(m):
                        g[a_off + j] = ab[j]
                    gt = tuple(g)
                    stuck = True
                    for v in range(nvars):
                        if gt[v] == 0 and pp(v, gt):
                            stuck = False
                            break
                    if stuck:
                        y0_sinks = y0_sinks + 1
            assert y0_sinks == expected_y0_count
            assert (y0_sinks == 0) == is_unsat
        checked = checked + 1
    return checked


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    cp_cases = test_cp_net_construction()
    print(f"CP_NET_CONSTRUCTION_OK cases={cp_cases} muts_rejected=2")
    conj_cases = test_conj_gcp_construction()
    print(f"CONJ_GCP_MAX3PARENTS_OK cases={conj_cases}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
