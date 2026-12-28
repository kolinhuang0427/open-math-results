"""Pure-integer verification for standard tree-size Q^kCTL formula complexity (Laroussinie-Markey LMCS 2014)."""

import ast
import sys


def self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    imports = set()
    augops = []
    binops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom: " + str(node.module))
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            fconsts = fconsts + 1
        elif isinstance(node, ast.AugAssign):
            augops.append(type(node.op).__name__)
        elif isinstance(node, ast.BinOp):
            bname = type(node.op).__name__
            if bname not in ("Add", "Sub", "Mult"):
                raise AssertionError("forbidden binop: " + bname)
            binops.add(bname)
        elif isinstance(node, ast.UnaryOp):
            uname = type(node.op).__name__
            if uname not in ("Not", "USub"):
                raise AssertionError("forbidden unop: " + uname)
            unops.add(uname)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open":
            open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"], imports
    assert augops == [], augops
    assert fconsts == 0, fconsts
    assert open_calls == 1, open_calls
    return sorted(imports), sorted(binops), augops, sorted(unops), fconsts, open_calls, nodes


def gen_bits(m):
    if m == 0:
        return [()]
    rest = gen_bits(m - 1)
    out = []
    for r in rest:
        out.append(r + (0,))
        out.append(r + (1,))
    return out


def compute_carry(y):
    m = len(y)
    # c[(j, t)] for 1 <= j <= m, 1 <= t <= j (1-indexed j matches y[j-1]).
    c = {}
    c[(1, 1)] = y[0]
    for j in range(2, m + 1):
        yj = y[j - 1]
        c[(j, 1)] = 1 if (c[(j - 1, 1)] == 1 or yj == 1) else 0
        for t in range(2, j):
            prev_t = c[(j - 1, t)]
            prev_tm1 = c[(j - 1, t - 1)]
            c[(j, t)] = 1 if (prev_t == 1 or (prev_tm1 == 1 and yj == 1)) else 0
        c[(j, j)] = 1 if (c[(j - 1, j - 1)] == 1 and yj == 1) else 0
    return c


def check_carry_uniqueness_and_correctness(max_m):
    # Verify DP correctness for all y in {0,1}^m, m = 1..max_m.
    total_y = 0
    for m in range(1, max_m + 1):
        for y in gen_bits(m):
            total_y = total_y + 1
            c = compute_carry(y)
            for j in range(1, m + 1):
                prefix_sum = 0
                for s in range(j):
                    prefix_sum = prefix_sum + y[s]
                for t in range(1, j + 1):
                    want = 1 if prefix_sum >= t else 0
                    assert c[(j, t)] == want, (m, y, j, t, c[(j, t)], want)
    # Exhaustive uniqueness of Carry_3(y, c) over all 2^6 = 64 assignments to c per y in {0,1}^3.
    for y in gen_bits(3):
        sols = 0
        for cv in gen_bits(6):
            c11, c21, c22, c31, c32, c33 = cv
            ok = (
                (c11 == y[0])
                and (c21 == (1 if (c11 == 1 or y[1] == 1) else 0))
                and (c22 == (1 if (c11 == 1 and y[1] == 1) else 0))
                and (c31 == (1 if (c21 == 1 or y[2] == 1) else 0))
                and (c32 == (1 if (c22 == 1 or (c21 == 1 and y[2] == 1)) else 0))
                and (c33 == (1 if (c22 == 1 and y[2] == 1) else 0))
            )
            if ok:
                sols = sols + 1
        assert sols == 1, (y, sols)
    return total_y


def eval_psi(a, r):
    # psi_r holds iff exists y <= a with Carry_m(y, c) and c[m, r] == 1.
    m = len(a)
    if r == 0:
        return 1
    if r > m:
        return 0
    for y in gen_bits(m):
        ok = True
        for i in range(m):
            if y[i] == 1 and a[i] == 0:
                ok = False
        if not ok:
            continue
        c = compute_carry(y)
        if c[(m, r)] == 1:
            return 1
    return 0


def eval_tau(a, r, pred):
    # tau_r holds iff exists y <= a with sum(y) == r (via Carry_m) and pred(y) == 1.
    m = len(a)
    if r == 0:
        return 1 if pred(tuple([0] * m)) == 1 else 0
    for y in gen_bits(m):
        ok = True
        for i in range(m):
            if y[i] == 1 and a[i] == 0:
                ok = False
        if not ok:
            continue
        c = compute_carry(y)
        exact = (c[(m, r)] == 1) and (r == m or c[(m, r + 1)] == 0)
        if exact and pred(y) == 1:
            return 1
    return 0


def is_even(n):
    k = 0
    while k + k < n:
        k = k + 1
    return k + k == n


def check_parity_and_direct(max_m):
    parity_cases = 0
    for m in range(1, max_m + 1):
        for a in gen_bits(m):
            parity_cases = parity_cases + 1
            cnt = 0
            for bit in a:
                cnt = cnt + bit
            for r in range(0, m + 2):
                want = 1 if cnt >= r else 0
                assert eval_psi(a, r) == want, (m, a, r)
            # PARITY(Sigma_k^P): even number of positive instances.
            theta_parity = 0
            for r in range(0, m + 1):
                if is_even(r):
                    p_r = eval_psi(a, r)
                    p_rp1 = eval_psi(a, r + 1)
                    if p_r == 1 and p_rp1 == 0:
                        theta_parity = 1
            assert theta_parity == (1 if is_even(cnt) else 0), (m, a, cnt, theta_parity)

    # Depth-2 adaptive query tree (m = 3 histories: eps, 0, 1).
    def adaptive_pred(y):
        if y[0] == 0:
            return y[1]
        return 1 - y[2]

    def xor_pred(y):
        s = y[0] + y[1] + y[2]
        return 0 if is_even(s) else 1

    def mixed_pred(y):
        return 1 if (y[0] == 1 and y[1] == 0) or (y[0] == 0 and y[1] == 1 and y[2] == 1) else 0

    direct_cases = 0
    for pred in (adaptive_pred, xor_pred, mixed_pred):
        for a in gen_bits(3):
            direct_cases = direct_cases + 1
            theta = 0
            for r in range(0, 4):
                p_r = eval_psi(a, r)
                p_rp1 = eval_psi(a, r + 1)
                t_r = eval_tau(a, r, pred)
                if p_r == 1 and p_rp1 == 0 and t_r == 1:
                    theta = 1
            assert theta == pred(a), (a, theta, pred(a))
    return parity_cases, direct_cases


def bit_at(code, pos):
    # Extract pos-th bit (0..3) using subtraction only.
    rem = code
    if pos <= 2:
        while rem >= 8:
            rem = rem - 8
    else:
        return 1 if rem >= 8 else 0
    if pos <= 1:
        while rem >= 4:
            rem = rem - 4
    else:
        return 1 if rem >= 4 else 0
    if pos == 0:
        while rem >= 2:
            rem = rem - 2
        return rem
    return 1 if rem >= 2 else 0


def check_prenex_merge_k2():
    # Exhaustive check over all 16*16 = 256 pairs of 2-variable predicates P1(x1,u1), P2(x2,u2),
    # all (y1, y2) in {0,1}^2, and both alpha in {0,1}: 2048 total cases.
    cases = 0
    for c1 in range(16):
        for c2 in range(16):
            for y1 in (0, 1):
                for y2 in (0, 1):
                    for alpha in (0, 1):
                        cases = cases + 1
                        e1 = 0
                        for x1 in (0, 1):
                            if bit_at(c1, x1 + x1) == 1 and bit_at(c1, x1 + x1 + 1) == 1:
                                e1 = 1
                        e2 = 0
                        for x2 in (0, 1):
                            if bit_at(c2, x2 + x2) == 1 and bit_at(c2, x2 + x2 + 1) == 1:
                                e2 = 1
                        lhs = 1 if (alpha == 1 and (y1 == 0 or e1 == 1) and (y2 == 0 or e2 == 1)) else 0
                        rhs = 0
                        for x1 in (0, 1):
                            for x2 in (0, 1):
                                all_ok = 1
                                for u1 in (0, 1):
                                    for u2 in (0, 1):
                                        p1 = bit_at(c1, x1 + x1 + u1)
                                        p2 = bit_at(c2, x2 + x2 + u2)
                                        conj = (
                                            alpha == 1
                                            and (y1 == 0 or p1 == 1)
                                            and (y2 == 0 or p2 == 1)
                                        )
                                        if not conj:
                                            all_ok = 0
                                if all_ok == 1:
                                    rhs = 1
                        assert lhs == rhs, (c1, c2, y1, y2, alpha, lhs, rhs)
    return cases


def exact_tree_size_counts():
    # Exact syntax-tree node counts (no DAG sharing) for Carry_m(y, c):
    # Unexpanded {IFF, OR, AND} clause trees (excluding joining ANDs):
    #   c_{1,1} <=> y_1: 3 nodes;
    #   c_{j,1} <=> (c_{j-1,1} v y_j): 5 nodes;
    #   c_{j,j} <=> (c_{j-1,j-1} ^ y_j): 5 nodes;
    #   c_{j,t} <=> (c_{j-1,t} v (c_{j-1,t-1} ^ y_j)): 7 nodes (2 <= t <= j-1).
    # Closed forms: 2*num_clauses = m*(m+1), 2*carry_nodes = 7*m*m - m.
    # Literal primitive {not, or, var} trees (a ^ b = ~(~a v ~b), a => b = ~a v b,
    # a <=> b = (a => b) ^ (b => a)):
    # Closed forms: prim_clause_nodes = 13*m*m - m, prim_total_nodes = 15*m*m + m - 4.
    def p_var(name):
        return ("var", name)

    def p_not(a):
        return ("not", a)

    def p_or(a, b):
        return ("or", a, b)

    def p_and(a, b):
        return p_not(p_or(p_not(a), p_not(b)))

    def p_imp(a, b):
        return p_or(p_not(a), b)

    def p_iff(a, b):
        return p_and(p_imp(a, b), p_imp(b, a))

    def tree_size(t):
        if t[0] == "var":
            return 1
        if t[0] == "not":
            return 1 + tree_size(t[1])
        return 1 + tree_size(t[1]) + tree_size(t[2])

    for m in range(1, 11):
        carry_nodes = 3
        num_clauses = 1
        clauses = [p_iff(p_var("c11"), p_var("y1"))]
        for j in range(2, m + 1):
            carry_nodes = carry_nodes + 5
            num_clauses = num_clauses + 1
            clauses.append(p_iff(p_var(("c", j, 1)), p_or(p_var(("c", j - 1, 1)), p_var(("y", j)))))
            for t in range(2, j):
                carry_nodes = carry_nodes + 7
                num_clauses = num_clauses + 1
                clauses.append(
                    p_iff(
                        p_var(("c", j, t)),
                        p_or(
                            p_var(("c", j - 1, t)),
                            p_and(p_var(("c", j - 1, t - 1)), p_var(("y", j))),
                        ),
                    )
                )
            carry_nodes = carry_nodes + 5
            num_clauses = num_clauses + 1
            clauses.append(
                p_iff(p_var(("c", j, j)), p_and(p_var(("c", j - 1, j - 1)), p_var(("y", j))))
            )
        assert 2 * num_clauses == m * (m + 1), (m, num_clauses)
        assert 2 * carry_nodes == 7 * m * m - m, (m, carry_nodes)
        prim_clause_nodes = 0
        for cl in clauses:
            prim_clause_nodes = prim_clause_nodes + tree_size(cl)
        assert prim_clause_nodes == 13 * m * m - m, (m, prim_clause_nodes)
        joined = clauses[0]
        for idx in range(1, len(clauses)):
            joined = p_and(joined, clauses[idx])
        prim_total_nodes = tree_size(joined)
        assert prim_total_nodes == 15 * m * m + m - 4, (m, prim_total_nodes)
    return 10


def check_source_structure_semantics():
    # Check Definition 2.4 & Example 2.7 formulas from LMCS 10(4:17) pp. 5-7 on finite Kripke structures.
    def eval_ex(succ, s_set):
        return set(q for q in succ if any(r in s_set for r in succ[q]))

    def eval_ef(succ, s_set):
        cur = set(s_set)
        while True:
            nxt = cur.union(eval_ex(succ, cur))
            if nxt == cur:
                return cur
            cur = nxt

    def eval_ag(succ, s_set):
        all_q = set(succ.keys())
        return all_q.difference(eval_ef(succ, all_q.difference(s_set)))

    def eval_eu(succ, s1, s2):
        cur = set(s2)
        while True:
            nxt = cur.union(s1.intersection(eval_ex(succ, cur)))
            if nxt == cur:
                return cur
            cur = nxt

    def subsets(items):
        if len(items) == 0:
            return [set()]
        first = items[0]
        rest = subsets(items[1:])
        out = []
        for r in rest:
            out.append(set(r))
            out.append(set(r).union({first}))
        return out

    # 3-state structure for selfloop, uniq(p), EX_1(p).
    qs3 = [0, 1, 2]
    succ3 = {0: [1, 2], 1: [1], 2: [0]}
    all_sub3 = subsets(qs3)
    for q in qs3:
        # selfloop := forall z. (z => EX z)
        sl = all((q not in z) or (q in eval_ex(succ3, z)) for z in all_sub3)
        assert sl == (q in succ3[q]), (q, sl)
    for p_set in all_sub3:
        for q in qs3:
            ef_p = eval_ef(succ3, p_set)
            # uniq(p) := EF p ^ forall z. (EF(p ^ z) => AG(p => z))
            uniq = (q in ef_p) and all(
                (q not in eval_ef(succ3, p_set.intersection(z)))
                or (q in eval_ag(succ3, set(qs3).difference(p_set).union(z)))
                for z in all_sub3
            )
            reach_p = set(u for u in p_set if q in eval_ef(succ3, {u}))
            assert uniq == (len(reach_p) == 1), (p_set, q, uniq, reach_p)
            # EX_1(p) := EX p ^ forall z. (EX(p ^ z) => AX(p => z))
            ex1 = (q in eval_ex(succ3, p_set)) and all(
                (q not in eval_ex(succ3, p_set.intersection(z)))
                or all((r not in p_set) or (r in z) for r in succ3[q])
                for z in all_sub3
            )
            succ_p = [r for r in succ3[q] if r in p_set]
            assert ex1 == (len(succ_p) == 1), (p_set, q, ex1, succ_p)

    # Equation (2.1) on 4-state structure: E(p1 U p2) == ex z1,z2. (E(z1 U z2) ^ AG((z1=>p1) ^ (z2=>p2)))
    qs4 = [0, 1, 2, 3]
    succ4 = {0: [1], 1: [2, 3], 2: [0], 3: [3]}
    all_sub4 = subsets(qs4)
    p1 = {0, 1}
    p2 = {3}
    direct = eval_eu(succ4, p1, p2)
    for q in qs4:
        quant = any(
            (q in eval_eu(succ4, z1, z2))
            and (
                q
                in eval_ag(
                    succ4,
                    set(qs4).difference(z1).union(p1).intersection(set(qs4).difference(z2).union(p2)),
                )
            )
            for z1 in all_sub4
            for z2 in all_sub4
        )
        assert quant == (q in direct), (q, quant, direct)
    return 1


def main():
    audit = self_audit()
    n_carry = check_carry_uniqueness_and_correctness(6)
    n_parity, n_direct = check_parity_and_direct(5)
    n_merge = check_prenex_merge_k2()
    n_sizes = exact_tree_size_counts()
    n_src = check_source_structure_semantics()
    print(
        "AST_SELF_AUDIT=PASS imports={} binops={} augops={} unops={} fconsts={} open_calls={} nodes={}".format(
            *audit
        )
    )
    print(
        "CLEAN_LM14_QCTL_TREE_OK carry_vectors={} parity_vectors={} direct_cases={} merge_k2_cases={} size_checks={} source_checks={}".format(
            n_carry, n_parity, n_direct, n_merge, n_sizes, n_src
        )
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
