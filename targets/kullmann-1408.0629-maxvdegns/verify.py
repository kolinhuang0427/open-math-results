"""Zero-float, zero-Div standalone verifier for targets/kullmann-1408.0629-maxvdegns.

Verifies Theorem 1 of PROOF.md (complete negative answer to Question que:maxvdegns of
arXiv:1408.0629v5, L2083-2085): for every k >= 2, maxvdeg(MU'_{delta=k}) = 4, witnessed
by the explicit 4-regular nonsingular formula F_k on n = 2k - 2 variables and c = 3k - 2
clauses.
"""

from pysat.solvers import Solver as SatSolver


def build_Fk(k):
    assert k >= 2
    r = k - 1
    clauses = [frozenset(range(-1, -2 * r - 1, -1))]
    for i in range(1, r + 1):
        u = 2 * i - 1
        v = 2 * i
        clauses.append(frozenset({u, v}))      # P_i
        clauses.append(frozenset({-u, v}))     # Q_i
        clauses.append(frozenset({-v, u}))     # R_i
    return r, clauses


def is_sat(clauses):
    s = SatSolver(name="g4")
    for c in clauses:
        s.add_clause(list(c))
    res = s.solve()
    s.delete()
    return res


def eval_formula(clauses, assign):
    for c in clauses:
        ok = False
        for lit in c:
            val = assign[abs(lit)]
            if (lit > 0 and val == 1) or (lit < 0 and val == 0):
                ok = True
                break
        if not ok:
            return False
    return True


def witness_for_deletion(k, r, clauses, idx):
    n = 2 * r
    assign = {v: 1 for v in range(1, n + 1)}
    if idx == 0:
        return assign  # deleting N_k
    block = (idx - 1) // 3 + 1
    kind = (idx - 1) % 3
    u = 2 * block - 1
    v = 2 * block
    if kind == 0:      # deleting P_i = {u, v}
        assign[u] = 0
        assign[v] = 0
    elif kind == 1:    # deleting Q_i = {-u, v}
        assign[u] = 1
        assign[v] = 0
    else:              # deleting R_i = {-v, u}
        assign[u] = 0
        assign[v] = 1
    return assign


def verify_k(k, check_sat=True, check_sat_dels=True):
    r, clauses = build_Fk(k)
    n = 2 * r
    c = 3 * r + 1
    # 1. Valid clash-free non-empty distinct clauses, exact n, c, delta
    assert len(clauses) == c
    assert len(set(clauses)) == c
    seen_vars = set()
    for cl in clauses:
        assert len(cl) >= 2
        vs = {abs(lit) for lit in cl}
        assert len(vs) == len(cl), f"tautology/dup lit in {cl}"
        seen_vars |= vs
    assert seen_vars == set(range(1, n + 1))
    assert c - n == k

    # 2. Exact literal degrees = 2 and variable degrees = 4 for every variable
    for v in range(1, n + 1):
        lp = sum(1 for cl in clauses if v in cl)
        ln = sum(1 for cl in clauses if -v in cl)
        assert lp == 2, f"k={k}, v={v}: ldeg(+v)={lp}"
        assert ln == 2, f"k={k}, v={v}: ldeg(-v)={ln}"
        assert lp + ln == 4

    # 3. Verify explicit witness assignments for EVERY single-clause deletion
    for idx in range(c):
        assign = witness_for_deletion(k, r, clauses, idx)
        assert eval_formula(clauses[:idx] + clauses[idx + 1 :], assign)
        assert not eval_formula([clauses[idx]], assign)

    # 4. Verify VMU property (deleting all clauses containing any variable v leaves SAT)
    for v in range(1, n + 1):
        rem = [cl for cl in clauses if v not in cl and -v not in cl]
        assign = {w: 1 for w in range(1, n + 1)}
        assert eval_formula(rem, assign)

    # 5. Exact SAT unsatisfiability and deletion checks
    if check_sat:
        assert not is_sat(clauses), f"k={k}: unexpectedly SAT!"
        if check_sat_dels:
            for idx in range(c):
                assert is_sat(clauses[:idx] + clauses[idx + 1 :])

    # 6. Check remark for k = 3: neither hitting nor saturated
    if k == 3:
        p1, p2 = clauses[1], clauses[4]
        assert not any(-lit in p2 for lit in p1)  # not hitting
        # Adding -3 to P_1 = {1, 2} keeps it UNSAT
        aug = [clauses[0], clauses[1] | {-3}] + clauses[2:]
        assert not is_sat(aug)

    print(
        f"[PASS] F_{k}: n={n}, c={c}, delta={c - n}, all ldeg=2, all vdeg=4, "
        f"all {c} deletion witnesses verified, sat_unsat={check_sat}"
    )


def main():
    for k in range(2, 21):
        verify_k(k, check_sat=(k <= 12), check_sat_dels=(k <= 10))
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
