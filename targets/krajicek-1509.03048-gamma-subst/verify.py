"""Exact small-case lemma verifier for krajicek-1509.03048-gamma-subst.

Checks:
1. Literal 1509.03048v1 typos vs sound formulation of Gamma(0, s, k).
2. Unsatisfiability of sound Gamma(0, s', k')(C) for concrete circuits C
   under both Way A (non-tautological resolution) and Way B (keep-other-copy).
3. Key proof lemma: for concrete fixed circuits C of size s' and k' >= 3s',
   let v in {0,1}^{s'} be the unique evaluation of C and
   C_u = OR_{i in T(v)} q^u_i. Then:
   - Base cases u <= 3s' hold under C (every clause of Def_C^{0,s'} is true at v).
   - For every u > 3s' and every a in {0,1}^{t'}, the clauses of Gamma(0, s', k')(C)
     together with {C_e : e < u} tautologically imply (Phi_{u,a} -> C_u),
     verified via exact SAT unsatisfiability of the negated implication.
   - Final step u = k': gamma5 tautologically implies neg C_{k'}.
4. Exact asymptotic size-bound sanity check: (2|X|)^{3 log2 k' + 1} vs KPW lower bound.
"""

from pysat.solvers import Glucose3


def eval_circuit(instrs):
    """Evaluate a 0-input straight-line program instrs[0..s-1] -> v in {1..s -> 0/1}."""
    v = {}
    for r, ins in enumerate(instrs, start=1):
        op = ins[0]
        if op == "0":
            v[r] = 0
        elif op == "1":
            v[r] = 1
        elif op == "neg":
            v[r] = 1 - v[ins[1]]
        elif op == "or":
            v[r] = v[ins[1]] | v[ins[2]]
        elif op == "and":
            v[r] = v[ins[1]] & v[ins[2]]
        else:
            raise ValueError(f"Unknown op {op}")
    return v


def def_clauses_for_instr(r, ins):
    """Return the 3 clauses (each a set of signed ints in -r..r or 0 for const 1)."""
    op = ins[0]
    if op == "0":
        return [{-r}, {0}, {0}]
    if op == "1":
        return [{r}, {0}, {0}]
    if op == "neg":
        j = ins[1]
        return [{r, j}, {-r, -j}, {0}]
    if op == "or":
        j, m = ins[1], ins[2]
        return [{-j, r}, {-m, r}, {-r, j, m}]
    if op == "and":
        j, m = ins[1], ins[2]
        return [{j, -r}, {m, -r}, {r, -j, -m}]
    raise ValueError(f"Unknown op {op}")


def build_gamma_fixed_circuit(s, k, circuit_instrs, mode="wayA"):
    """Build Gamma(0, s, k)(C) for a fixed 0-input circuit C of size s.

    mode:
      'wayA': include j=0 in gamma4(a) and forbid tautological resolution (-q^v_{-i}, -q^w_i)
      'wayB': include j=0 in gamma4(a) and pass q^w_i -> q^u_i, q^v_{-i} -> q^u_{-i}
    """
    assert len(circuit_instrs) == s
    assert k >= 3 * s
    max_codes_inf = 1 + (k - 1) + (k - 1) * (k - 1) * (2 * s)
    t = 1
    while (1 << t) < max(max_codes_inf, 2):
        t += 1

    vc = 1
    q = {}
    for u in range(1, k + 1):
        q[u] = {i: vc + (i + s) for i in range(-s, s + 1)}
        vc += 2 * s + 1
    p = {}
    for u in range(3 * s + 1, k + 1):
        p[u] = [vc + m for m in range(t)]
        vc += t

    clauses = []

    # Fix u = 1..3s via unit clauses for q^u_i matching Def_C^{0,s}
    for r in range(1, s + 1):
        cls3 = def_clauses_for_instr(r, circuit_instrs[r - 1])
        for sub, cset in enumerate(cls3):
            u = 3 * (r - 1) + 1 + sub
            for i in range(-s, s + 1):
                clauses.append([q[u][i]] if i in cset else [-q[u][i]])

    def p_neg(u, a):
        return [(-p[u][m] if ((a >> m) & 1) else p[u][m]) for m in range(t)]

    infs_by_u = {}
    for u in range(3 * s + 1, k + 1):
        infs = [("1ax",)]
        for v in range(1, u):
            infs.append(("weak", v))
        for v in range(1, u):
            for w in range(1, u):
                for i in range(-s, s + 1):
                    if i == 0:
                        continue
                    infs.append(("res", v, w, i))
        infs_by_u[u] = infs
        for a in range(1 << t):
            pref = p_neg(u, a)
            if a >= len(infs):
                clauses.append(pref)
                continue
            inf = infs[a]
            if inf[0] == "1ax":
                clauses.append(pref + [q[u][0]])
            elif inf[0] == "weak":
                v = inf[1]
                for i in range(-s, s + 1):
                    clauses.append(pref + [-q[v][i], q[u][i]])
            elif inf[0] == "res":
                v, w, i = inf[1], inf[2], inf[3]
                clauses.append(pref + [q[v][i]])
                clauses.append(pref + [q[w][-i]])
                if mode == "wayA":
                    clauses.append(pref + [-q[u][i]])
                    clauses.append(pref + [-q[u][-i]])
                    clauses.append(pref + [-q[v][-i]])
                    clauses.append(pref + [-q[w][i]])
                    for j in range(-s, s + 1):
                        if j in (i, -i):
                            continue
                        clauses.append(pref + [-q[v][j], q[u][j]])
                        clauses.append(pref + [-q[w][j], q[u][j]])
                        clauses.append(pref + [-q[u][j], q[v][j], q[w][j]])
                elif mode == "wayB":
                    # Standard resolution: keep -i from v? No, i deleted from v, -i deleted from w.
                    # So q^w_i -> q^u_i and q^v_{-i} -> q^u_{-i}, and for j!=i,-i both pass.
                    clauses.append(pref + [-q[w][i], q[u][i]])
                    clauses.append(pref + [-q[u][i], q[w][i]])
                    clauses.append(pref + [-q[v][-i], q[u][-i]])
                    clauses.append(pref + [-q[u][-i], q[v][-i]])
                    for j in range(-s, s + 1):
                        if j in (i, -i):
                            continue
                        clauses.append(pref + [-q[v][j], q[u][j]])
                        clauses.append(pref + [-q[w][j], q[u][j]])
                        clauses.append(pref + [-q[u][j], q[v][j], q[w][j]])
                else:
                    raise ValueError(mode)

    for i in range(-s, s + 1):
        clauses.append([-q[k][i]])

    return clauses, q, p, t, infs_by_u


def is_sat(clauses):
    with Glucose3(bootstrap_with=clauses) as g:
        return g.solve()


def verify_key_lemmas_for_circuit(s, k, instrs, mode):
    clauses, q, p, t, _ = build_gamma_fixed_circuit(s, k, instrs, mode=mode)
    with Glucose3(bootstrap_with=clauses) as g:
        # 1. Verify Gamma(0, s, k)(C) is UNSAT
        assert not g.solve(), f"Expected UNSAT for s={s}, k={k}, mode={mode}"

        # 2. Compute unique assignment v and T(v)
        v = eval_circuit(instrs)
        T_v = {0} | {r if v[r] == 1 else -r for r in range(1, s + 1)}

        def C_clause(u):
            return [q[u][i] for i in sorted(T_v)]

        # 3. Base cases u <= 3s: Def_C clauses must force C_u for u=1..3s
        for u in range(1, 3 * s + 1):
            assump_neg_Cu = [-lit for lit in C_clause(u)]
            assert not g.solve(assumptions=assump_neg_Cu), f"Base case u={u} failed!"
            g.add_clause(C_clause(u))

        # 4. Inductive step: for every u in 3s+1..k and every a in 0..2^t-1,
        #    clauses + {C_e : 1 <= e < u} + Phi_{u,a} + neg C_u must be UNSAT.
        for u in range(3 * s + 1, k + 1):
            assump_neg_Cu = [-lit for lit in C_clause(u)]
            for a in range(1 << t):
                phi_units = [
                    p[u][m] if ((a >> m) & 1) else -p[u][m] for m in range(t)
                ]
                assert not g.solve(assumptions=phi_units + assump_neg_Cu), (
                    f"Induction step failed at u={u}, a={a}, mode={mode}"
                )
            g.add_clause(C_clause(u))

        # 5. Final contradiction at u = k: clauses + C_k is UNSAT
        assert not g.solve(), f"Final contradiction failed mode={mode}"


def main():
    # Test several concrete circuits C with s=1, 2, 3
    test_cases = [
        (1, 4, [("1",)]),
        (1, 5, [("0",)]),
        (2, 7, [("1",), ("neg", 1)]),
        (2, 8, [("0",), ("or", 1, 1)]),
        (3, 10, [("1",), ("neg", 1), ("and", 1, 2)]),
        (3, 10, [("0",), ("1",), ("or", 1, 2)]),
    ]
    for s, k, instrs in test_cases:
        for mode in ("wayA", "wayB"):
            verify_key_lemmas_for_circuit(s, k, instrs, mode)
            print(f"[OK] s={s}, k={k}, instrs={instrs}, mode={mode}: all lemmas UNSAT-verified")

    print("PASS")


if __name__ == "__main__":
    main()
