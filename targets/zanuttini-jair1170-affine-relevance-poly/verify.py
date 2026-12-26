"""Exact zero-float verification for zanuttini-jair1170-affine-relevance-poly.

Checks:
  1. AST self-audit (strict allowlist {"ast", "sys"}, zero float/complex/
     Decimal/Fraction/div/floordiv/mod/pow/shifts/bitwise/round/eval/exec).
  2. Exact agreement between Theorem 1's polynomial-time RREF/bipartite-component
     algorithm and brute-force enumeration of ALL 3^|A| hypotheses and subset-minimal
     (best) explanations on:
       - Edge cases: A empty, W_A empty (Sigma |= alpha), W_A = U_A (no explanation),
         tautological / contradictory disjuncts in alpha, redundant equations in Sigma
         and alpha, A = V, A strict subset of V, disconnected R with multiple components,
         m = 1, 2, 3, 4.
       - Exhaustive sweep over all normalized single-equation and pair-equation systems
         on small variable sets (n = 3, |A| = 3).
       - Deterministic pseudo-random (pure integer LCG, no random module, no mod!)
         full-pipeline instances with n in {3, 4, 5}, k in {1, 2, 3}, k' in {1, 2, 3}.
       - Adversarial witness verification of Claims 1-4 on selected m >= 2 instances
         (explicitly constructing E = (S, v) from (a, q) in S and verifying Sigma & E SAT,
         Sigma & E |= alpha, and subset-minimality).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    forbidden_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
    )
    forbidden_calls = {
        "float",
        "complex",
        "divmod",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"forbidden import {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"forbidden from-import {node.module}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}, (
                f"forbidden literal {node.value!r}"
            )
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            assert not isinstance(node.op, forbidden_binops), (
                f"forbidden op {type(node.op).__name__} at line {node.lineno}"
            )
        elif isinstance(node, ast.UnaryOp):
            assert not isinstance(node.op, ast.Invert), (
                f"forbidden unary invert at line {node.lineno}"
            )
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in forbidden_calls, (
                f"forbidden call {node.func.id} at line {node.lineno}"
            )


def f2_xor(a, b):
    return 0 if a == b else 1


def row_xor(r1, r2):
    return [f2_xor(a, b) for a, b in zip(r1, r2)]


def rref_f2(rows, num_var_cols):
    """Exact RREF over F_2 on the first num_var_cols columns; keeps all rows."""
    mat = [list(r) for r in rows]
    nrows = len(mat)
    if nrows == 0:
        return mat, []
    pivots = []
    r = 0
    for c in range(num_var_cols):
        piv = -1
        for i in range(r, nrows):
            if mat[i][c] == 1:
                piv = i
                break
        if piv == -1:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        pivot_row = mat[r]
        for i in range(nrows):
            if i != r and mat[i][c] == 1:
                mat[i] = row_xor(mat[i], pivot_row)
        pivots.append(c)
        r = r + 1
    return mat, pivots


def has_inconsistent_row(rref_rows, num_var_cols):
    for row in rref_rows:
        if all(row[c] == 0 for c in range(num_var_cols)) and row[num_var_cols] == 1:
            return True
    return False


def is_consistent(eqs, n):
    red, _ = rref_f2(eqs, n)
    return not has_inconsistent_row(red, n)


def project_affine(eqs, n, abducibles):
    """Project affine system eqs (each len n+1) onto sorted abducibles.

    Returns None if inconsistent, else list of reduced equations of len |A|+1.
    """
    a_set = set(abducibles)
    non_a = [j for j in range(n) if j not in a_set]
    order = non_a + list(abducibles)
    perm_eqs = [[eq[j] for j in order] + [eq[n]] for eq in eqs]
    red, _ = rref_f2(perm_eqs, n)
    if has_inconsistent_row(red, n):
        return None
    k = len(non_a)
    out = []
    for row in red:
        if all(row[c] == 0 for c in range(k)) and any(row[c] == 1 for c in range(k, n)):
            out.append(row[k:])
    return out


def theorem1_relevant(sigma, alpha_disj, n, abducibles):
    """Polynomial-time algorithm from Theorem 1 (PROOF.md Step 6).

    Returns (relevant_set, status_tag, extra_info).
    """
    if len(abducibles) == 0:
        return frozenset(), "EMPTY_A", {}
    neg_alpha = [eq[:n] + [f2_xor(eq[n], 1)] for eq in alpha_disj]
    u_eqs = project_affine(sigma, n, abducibles)
    assert u_eqs is not None, "Sigma must be satisfiable"
    w_eqs = project_affine(sigma + neg_alpha, n, abducibles)
    if w_eqs is None:
        return frozenset(), "EMPTY_W", {"r0": len(u_eqs), "m": 0}

    na = len(abducibles)
    r_red, _ = rref_f2(u_eqs, na)
    r_rows = [row for row in r_red if any(row[c] == 1 for c in range(na))]
    r0 = len(r_rows)

    # Extend linear-part basis of R using rows of W_A
    basis_lin = [row[:na] + [0] for row in r_rows]
    c_rows = []
    for w_row in w_eqs:
        cand = [w_row[:na] + [0]]
        red_test, _ = rref_f2(basis_lin + cand, na)
        new_rank = sum(1 for row in red_test if any(row[c] == 1 for c in range(na)))
        if new_rank > len(basis_lin):
            basis_lin = [row for row in red_test if any(row[c] == 1 for c in range(na))]
            c_rows.append(w_row)
    m = len(c_rows)
    if m == 0:
        return frozenset(), "W_EQ_U", {"r0": r0, "m": 0}

    # Build H = [[R, 0], [C, I_m]] (no rhs column; append dummy 0 for rref_f2)
    h_aug = []
    for row in r_rows:
        h_aug.append(row[:na] + [0] * m + [0])
    for t, crow in enumerate(c_rows):
        z_vec = [0] * m
        z_vec[t] = 1
        h_aug.append(crow[:na] + z_vec + [0])
    ncols = na + m
    b_red, _ = rref_f2(h_aug, ncols)
    b_rows = [row[:ncols] for row in b_red if any(row[c] == 1 for c in range(ncols))]

    # BFS on bipartite incidence graph G_B starting from Z = {na .. na+m-1}
    row_to_cols = []
    col_to_rows = [[] for _ in range(ncols)]
    for ri, row in enumerate(b_rows):
        cols = [c for c in range(ncols) if row[c] == 1]
        row_to_cols.append(cols)
        for c in cols:
            col_to_rows[c].append(ri)

    visited_cols = [False] * ncols
    visited_rows = [False] * len(b_rows)
    queue = []
    for t in range(m):
        col = na + t
        visited_cols[col] = True
        queue.append(col)
    head = 0
    while head < len(queue):
        col = queue[head]
        head = head + 1
        for ri in col_to_rows[col]:
            if not visited_rows[ri]:
                visited_rows[ri] = True
                for nxt_col in row_to_cols[ri]:
                    if not visited_cols[nxt_col]:
                        visited_cols[nxt_col] = True
                        queue.append(nxt_col)

    rel = frozenset(abducibles[j] for j in range(na) if visited_cols[j])
    return rel, "OK", {"r0": r0, "m": m, "r_rows": r_rows, "c_rows": c_rows, "b_rows": b_rows}


def all_hypotheses(abducibles):
    """Yield all 3^|A| consistent partial assignments as tuples of (var, val)."""
    if len(abducibles) == 0:
        yield ()
        return
    head = abducibles[0]
    rest = abducibles[1:]
    for sub in all_hypotheses(rest):
        yield sub
        yield ((head, 0),) + sub
        yield ((head, 1),) + sub


def brute_force_relevant(sigma, alpha_disj, n, abducibles):
    """Exact brute-force computation of relevant abducibles over all 3^|A| hypotheses."""
    neg_alpha = [eq[:n] + [f2_xor(eq[n], 1)] for eq in alpha_disj]
    expls = []
    for hyp in all_hypotheses(abducibles):
        e_eqs = []
        for var, val in hyp:
            row = [0] * (n + 1)
            row[var] = 1
            row[n] = val
            e_eqs.append(row)
        if not is_consistent(sigma + e_eqs, n):
            continue
        if is_consistent(sigma + neg_alpha + e_eqs, n):
            continue
        expls.append(frozenset(hyp))
    best = [e for e in expls if not any(o < e for o in expls)]
    rel = set()
    for e in best:
        for var, _ in e:
            rel.add(var)
    return frozenset(rel), best


def eval_eq(eq, assignment, n):
    acc = 0
    for j in range(n):
        if eq[j] == 1 and assignment[j] == 1:
            acc = f2_xor(acc, 1)
    return acc == eq[n]


def all_binary_tuples(k):
    if k == 0:
        yield ()
        return
    for sub in all_binary_tuples(k - 1):
        yield (0,) + sub
        yield (1,) + sub


def check_instance(sigma, alpha_disj, n, abducibles, label):
    # Preconditions: Sigma satisfiable, alpha satisfiable
    assert is_consistent(sigma, n), f"{label}: Sigma unsatisfiable"
    alpha_sat = any(
        any(eval_eq(eq, asg, n) for eq in alpha_disj)
        for asg in all_binary_tuples(n)
    )
    assert alpha_sat, f"{label}: alpha unsatisfiable"
    got, tag, info = theorem1_relevant(sigma, alpha_disj, n, abducibles)
    exp, best = brute_force_relevant(sigma, alpha_disj, n, abducibles)
    assert got == exp, (
        f"MISMATCH {label}: tag={tag} got={sorted(got)} exp={sorted(exp)} "
        f"sigma={sigma} alpha={alpha_disj} A={abducibles} best={best}"
    )
    # Cross-check brute-force truth-table semantics matches RREF semantics
    if tag == "EMPTY_A":
        assert best in ([], [frozenset()]), f"{label}: bad best={best}"
    elif tag == "EMPTY_W":
        assert best == [frozenset()], f"{label}: expected unique empty best expl, got {best}"
    elif tag == "W_EQ_U":
        assert best == [], f"{label}: expected no best expl, got {best}"
    else:
        assert len(best) >= 1 and frozenset() not in best, f"{label}: bad best={best}"
    return tag, info


def verify_edge_cases():
    # 1. A empty
    tag, _ = check_instance([[1, 0, 1]], [[0, 1, 1]], 2, [], "empty_A")
    assert tag == "EMPTY_A"
    # 2. Sigma |= alpha (W_A empty), including tautological disjunct 0=0 in alpha
    tag, _ = check_instance([[1, 1, 0]], [[1, 1, 0]], 2, [0, 1], "sigma_entails_alpha")
    assert tag == "EMPTY_W"
    tag, _ = check_instance([[1, 0, 0]], [[0, 0, 0], [0, 1, 1]], 2, [0, 1], "taut_disjunct")
    assert tag == "EMPTY_W"
    # 3. Contradictory disjunct 0=1 alongside a satisfiable disjunct
    tag, _ = check_instance([[1, 1, 0, 0]], [[0, 0, 0, 1], [1, 0, 1, 1]], 3, [0, 1, 2], "contra_disjunct")
    assert tag == "OK"
    # 4. W_A = U_A (query depends on non-abducible variable independent of A)
    tag, _ = check_instance([[1, 1, 0, 0]], [[0, 0, 1, 1]], 3, [0, 1], "w_eq_u_indep")
    assert tag == "W_EQ_U"
    # 5. Disconnected R components with non-trivial m=2
    sigma = [
        [1, 1, 1, 0, 0, 0, 0],  # x0 + x1 + x2 = 0
        [0, 0, 0, 1, 1, 0, 1],  # x3 + x4 = 1 (disconnected from Z!)
        [0, 0, 0, 0, 1, 1, 0],  # x4 + x5 = 0
    ]
    alpha = [
        [1, 0, 0, 0, 0, 0, 1],  # x0 = 1
        [0, 1, 0, 0, 0, 0, 1],  # x1 = 1
    ]
    tag, info = check_instance(sigma, alpha, 6, [0, 1, 2, 3, 4, 5], "disconn_m2")
    assert tag == "OK" and info["m"] == 2
    got, _, _ = theorem1_relevant(sigma, alpha, 6, [0, 1, 2, 3, 4, 5])
    assert got == frozenset([0, 1, 2])
    # 6. Case where alpha equations become dependent mod R (k'=2, m=1)
    sigma = [[1, 1, 1, 0, 0]]  # x0 + x1 + x2 = 0
    alpha = [[1, 1, 0, 0, 1], [0, 0, 1, 0, 1]]  # x0+x1=1 v x2=1 (neg: x0+x1=0 & x2=0, rank 1 mod R!)
    tag, info = check_instance(sigma, alpha, 4, [0, 1, 2, 3], "dep_alpha_m1")
    assert tag == "OK" and info["m"] == 1
    got, _, _ = theorem1_relevant(sigma, alpha, 4, [0, 1, 2, 3])
    assert got == frozenset([0, 1, 2])
    # 7. Non-trivial cancellation where a variable cancels out mod R (x0+x1=0 in R, x0+x1+x2=0 in alpha)
    sigma = [[1, 1, 0, 0, 0]]
    alpha = [[1, 1, 1, 0, 1]]
    tag, info = check_instance(sigma, alpha, 4, [0, 1, 2, 3], "cancel_mod_r")
    assert tag == "OK" and info["m"] == 1
    got, _, _ = theorem1_relevant(sigma, alpha, 4, [0, 1, 2, 3])
    assert got == frozenset([2])
    # 8. Redundant equations in Sigma and alpha
    sigma = [[1, 1, 0, 1], [0, 1, 1, 0], [1, 0, 1, 1]]
    alpha = [[1, 0, 0, 0], [1, 0, 0, 0], [0, 0, 1, 1]]
    tag, info = check_instance(sigma, alpha, 3, [0, 1, 2], "redundant_eqs")
    assert tag == "OK"
    # 9. Non-abducible bridge variable between two abducibles (x0+x3=0, x3+x1=0, alpha: x1=1)
    sigma = [[1, 0, 0, 1, 0], [0, 1, 0, 1, 0]]
    alpha = [[0, 1, 0, 0, 1]]
    tag, info = check_instance(sigma, alpha, 4, [0, 1, 2], "bridge_non_a")
    assert tag == "OK" and info["m"] == 1
    got, _, _ = theorem1_relevant(sigma, alpha, 4, [0, 1, 2])
    assert got == frozenset([0, 1])
    # 10. m = 4 instance (n = 5, R has 1 eq, alpha has 4 disjuncts, A = V)
    sigma = [[1, 1, 1, 1, 1, 0]]
    alpha = [
        [1, 0, 0, 0, 0, 1],
        [0, 1, 0, 0, 0, 1],
        [0, 0, 1, 0, 0, 1],
        [0, 0, 0, 1, 0, 1],
    ]
    tag, info = check_instance(sigma, alpha, 5, [0, 1, 2, 3, 4], "m4_full")
    assert tag == "OK" and info["m"] == 4
    print("EDGE_CASES_OK count=10")


def verify_exhaustive_n3():
    """Exhaustive check over all pairs (1-eq Sigma, 1-eq alpha) with A={0,1,2}."""
    # All 7 nonzero linear forms on 3 variables, both rhs 0 and 1
    eqs = []
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                if a == 0 and b == 0 and c == 0:
                    continue
                for rhs in (0, 1):
                    eqs.append([a, b, c, rhs])
    count = 0
    counts_tag = {"EMPTY_W": 0, "W_EQ_U": 0, "OK": 0}
    for s in eqs:
        for al in eqs:
            tag, _ = check_instance([s], [al], 3, [0, 1, 2], f"exh_{count}")
            counts_tag[tag] = counts_tag[tag] + 1
            count = count + 1
    # Also all 2-eq alpha with fixed representative Sigma equations and all A of size 2
    pair_count = 0
    s_reps = [[1, 0, 0, 0], [1, 1, 0, 0], [1, 1, 0, 1], [1, 1, 1, 0], [1, 1, 1, 1]]
    a_reps = [[0, 1], [0, 2], [1, 2], [0, 1, 2]]
    for s in s_reps:
        for i in range(len(eqs)):
            for j in range(i + 1, len(eqs)):
                for a_sub in a_reps:
                    check_instance([s], [eqs[i], eqs[j]], 3, a_sub, f"pair_{pair_count}")
                    pair_count = pair_count + 1
    print(f"EXHAUSTIVE_N3_OK single={count} tags={counts_tag} pair_disj={pair_count}")


# Pure integer LCG avoiding %, *, >>, << overflow issues (exact modular reduction via subtraction)
LCG_M = 2147483647  # 2^31 - 1
LCG_A = 16807


def int_mod(x, m):
    assert m > 0 and x >= 0
    step = m
    doubles = []
    while step <= x:
        doubles.append(step)
        step = step + step
    idx = len(doubles) - 1
    while idx >= 0:
        if x >= doubles[idx]:
            x = x - doubles[idx]
        idx = idx - 1
    return x


class DetRng:
    def __init__(self, seed):
        self.s = seed

    def next_int(self, lo, hi):
        self.s = int_mod(LCG_A * self.s, LCG_M)
        return lo + int_mod(self.s, hi - lo + 1)

    def sample(self, items, k):
        pool = list(items)
        out = []
        for _ in range(k):
            idx = self.next_int(0, len(pool) - 1)
            out.append(pool.pop(idx))
        return out


def verify_random_suite():
    rng = DetRng(20261226)
    checked = 0
    by_m = {}
    for trial in range(450):
        n = rng.next_int(3, 5)
        k = rng.next_int(1, 3)
        kp = rng.next_int(1, 3)
        na = rng.next_int(1, n)
        abducibles = sorted(rng.sample(list(range(n)), na))
        sigma = [[rng.next_int(0, 1) for _ in range(n + 1)] for _ in range(k)]
        alpha = [[rng.next_int(0, 1) for _ in range(n + 1)] for _ in range(kp)]
        if not is_consistent(sigma, n):
            continue
        if not any(any(eval_eq(eq, asg, n) for eq in alpha) for asg in all_binary_tuples(n)):
            continue
        tag, info = check_instance(sigma, alpha, n, abducibles, f"rand_{trial}")
        key = f"m={info['m']}" if tag == "OK" else tag
        by_m[key] = by_m.get(key, 0) + 1
        checked = checked + 1
    print(f"DETERMINISTIC_SUITE_OK checked={checked} breakdown={sorted(by_m.items())}")


def verify_sparse_disconnected():
    rng = DetRng(987654321)
    checked = 0
    m_ge_2 = 0
    for trial in range(250):
        n = 5
        k = rng.next_int(1, 3)
        kp = rng.next_int(2, 3)
        sigma = []
        for _ in range(k):
            row = [0] * (n + 1)
            wt = rng.next_int(1, 3)
            for j in rng.sample(list(range(n)), wt):
                row[j] = 1
            row[n] = rng.next_int(0, 1)
            sigma.append(row)
        alpha = []
        for _ in range(kp):
            row = [0] * (n + 1)
            wt = rng.next_int(1, 3)
            for j in rng.sample(list(range(n)), wt):
                row[j] = 1
            row[n] = rng.next_int(0, 1)
            alpha.append(row)
        if not is_consistent(sigma, n):
            continue
        if not any(any(eval_eq(eq, asg, n) for eq in alpha) for asg in all_binary_tuples(n)):
            continue
        abducibles = sorted(rng.sample(list(range(n)), rng.next_int(3, 5)))
        tag, info = check_instance(sigma, alpha, n, abducibles, f"sparse_{trial}")
        if tag == "OK" and info["m"] >= 2:
            m_ge_2 = m_ge_2 + 1
        checked = checked + 1
    print(f"SPARSE_SUITE_OK checked={checked} m_ge_2={m_ge_2}")


def verify_claim3_construction():
    """Explicitly check Claims 1-4 witness construction (v = v* + h) on m=2 and m=3 cases."""
    cases = [
        (
            "claim3_m2",
            [[1, 1, 1, 0, 0], [0, 0, 1, 1, 1]],
            [[1, 0, 0, 0, 1], [0, 1, 0, 0, 0]],
            4,
            [0, 1, 2, 3],
        ),
        (
            "claim3_m3",
            [[1, 1, 1, 1, 0, 0], [0, 1, 0, 1, 1, 1]],
            [[1, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 1]],
            5,
            [0, 1, 2, 3, 4],
        ),
    ]
    total_witnesses = 0
    for label, sigma, alpha, n, abducibles in cases:
        rel, tag, info = theorem1_relevant(sigma, alpha, n, abducibles)
        assert tag == "OK"
        r_rows = info["r_rows"]
        c_rows = info["c_rows"]
        na = len(abducibles)
        m = len(c_rows)
        # Enumerate full rowspan(H_aug)
        gens = []
        for row in r_rows:
            gens.append(row[:na] + [0] * m + [row[na]])
        for t, crow in enumerate(c_rows):
            z = [0] * m
            z[t] = 1
            gens.append(crow[:na] + z + [crow[na]])
        rowspan = []
        for mask in all_binary_tuples(len(gens)):
            vec = [0] * (na + m + 1)
            for bit, g in zip(mask, gens):
                if bit == 1:
                    vec = row_xor(vec, g)
            rowspan.append(vec)
        # Pick one point x* in W_A
        neg_alpha = [eq[:n] + [f2_xor(eq[n], 1)] for eq in alpha]
        x_star = None
        for asg in all_binary_tuples(n):
            if all(eval_eq(eq, asg, n) for eq in sigma + neg_alpha):
                x_star = [asg[j] for j in abducibles]
                break
        assert x_star is not None
        for x0 in sorted(rel):
            idx0 = abducibles.index(x0)
            # Find S_family from Step 5
            s_fam = []
            for vec in rowspan:
                a_part = vec[:na]
                q_part = vec[na : na + m]
                if a_part[idx0] == 1 and any(q_part):
                    s_set = frozenset(j for j in range(na) if a_part[j] == 1)
                    ok = True
                    for vec2 in rowspan:
                        a2 = vec2[:na]
                        q2 = vec2[na : na + m]
                        if not any(q2) and any(a2) and a2[idx0] == 1:
                            s2 = frozenset(j for j in range(na) if a2[j] == 1)
                            if s2 < s_set:
                                ok = False
                                break
                    if ok:
                        s_fam.append((len(s_set), s_set, vec))
            assert len(s_fam) >= 1, f"{label} x0={x0}: S empty"
            s_fam.sort(key=lambda item: item[0])
            _, s_set, chosen = s_fam[0]
            s_list = sorted(s_set)
            # Verify Claim 1: no nonzero (a',0) with supp(a') < S
            for vec2 in rowspan:
                a2 = vec2[:na]
                q2 = vec2[na : na + m]
                if not any(q2) and any(a2):
                    s2 = frozenset(j for j in range(na) if a2[j] == 1)
                    assert not (s2 < s_set), f"{label}: Claim 1 failed"
            # Build E_eqs on S: <a', h> = 0 for supp(a') < S, <a, h> = 1
            h_sys = []
            for vec2 in rowspan:
                a2 = vec2[:na]
                s2 = frozenset(j for j in range(na) if a2[j] == 1)
                if s2 < s_set:
                    h_sys.append([a2[j] for j in s_list] + [0])
            h_sys.append([chosen[j] for j in s_list] + [1])
            red_h, _ = rref_f2(h_sys, len(s_list))
            assert not has_inconsistent_row(red_h, len(s_list)), f"{label}: Claim 3 failed"
            # Extract one solution h
            h_vec = [0] * len(s_list)
            for row in reversed(red_h):
                piv = -1
                for j in range(len(s_list)):
                    if row[j] == 1:
                        piv = j
                        break
                if piv != -1:
                    val = row[len(s_list)]
                    for j in range(piv + 1, len(s_list)):
                        if row[j] == 1 and h_vec[j] == 1:
                            val = f2_xor(val, 1)
                    h_vec[piv] = val
            v_vec = [f2_xor(x_star[j], hv) for j, hv in zip(s_list, h_vec)]
            hyp = frozenset((abducibles[j], vv) for j, vv in zip(s_list, v_vec))
            # Check hyp is indeed a best explanation containing x0!
            _, best = brute_force_relevant(sigma, alpha, n, abducibles)
            assert hyp in best, f"{label} x0={x0}: constructed {hyp} not in best={best}"
            total_witnesses = total_witnesses + 1
    print(f"CLAIM3_WITNESSES_OK verified={total_witnesses}")


def main():
    ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS")
    verify_edge_cases()
    verify_exhaustive_n3()
    verify_random_suite()
    verify_sparse_disconnected()
    verify_claim3_construction()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
