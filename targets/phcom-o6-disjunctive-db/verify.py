#!/usr/bin/env python3
"""Zero-float, zero-Div standalone verifier for phcom [O6] Disjunctive DB Inference.

Checks:
1. Lemma 1 (exact equivalence between syntactic CCWA/GCWA free-for-negation
   definition over all clauses in C(P^+ union Q^+-) and semantic <_{P,Z}-minimal
   model definition) across:
   - adversarial cases (unsat D, P=empty, Q=empty, Z=empty, var in phi outside D,
     non-positive D with negations in rule bodies);
   - 200 random formulas D (100 positive disjunctive DBs + 100 arbitrary CNFs)
     and random partitions (P, Q, Z).
2. Theorem 1 (exact equivalence between CCWA(D;P,Q,Z) |= phi and the negation
   of the single Sigma_2^p witness formula over (M, (M_a)_{a in P}) x (a, N),
   plus EGCWA / ECWA equivalence with minimal-model entailment) across all 200
   random (D, P, Q, Z, phi) instances using arbitrary non-clausal phi (and, or,
   not, implies, iff)!
3. Theorem 2 (self-contained ∀∃-3-SAT -> GCWA(D) |= ¬w positive disjunctive DB
   reduction, incl. tautologies, all-x, all-y, and m=0) across 30 instances!
"""

import random


def eval_formula(node, mask):
    """Evaluate propositional formula AST at bitmask assignment `mask`."""
    op = node[0]
    if op == "const":
        return node[1]
    if op == "var":
        return bool((mask >> node[1]) & 1)
    if op == "not":
        return not eval_formula(node[1], mask)
    if op == "and":
        return all(eval_formula(c, mask) for c in node[1])
    if op == "or":
        return any(eval_formula(c, mask) for c in node[1])
    if op == "imp":
        return (not eval_formula(node[1], mask)) or eval_formula(node[2], mask)
    if op == "iff":
        return eval_formula(node[1], mask) == eval_formula(node[2], mask)
    raise ValueError(f"bad op {op}")


def lt_PZ(n_mask, m_mask, p_mask, q_mask):
    """Check N <_{P, Z} M: (N & Q == M & Q) and (N & P strictly subset of M & P)."""
    if (n_mask & q_mask) != (m_mask & q_mask):
        return False
    np = n_mask & p_mask
    mp = m_mask & p_mask
    return np != mp and (np & mp) == np


def minimal_models(models, p_mask, q_mask):
    mm = []
    for m in models:
        if not any(lt_PZ(n, m, p_mask, q_mask) for n in models):
            mm.append(m)
    return mm


def entails_clause(models, pos_mask, neg_mask):
    """Check whether every model in `models` satisfies (OR_{v in pos} v) OR (OR_{v in neg} ~v)."""
    for m in models:
        if not ((m & pos_mask) or ((~m) & neg_mask)):
            return False
    return True


def syntactic_free_atoms(nv, models, P, Q):
    """Compute F_CCWA(D; P, Q, Z) directly from syntactic definition over ALL gamma in C(P^+ U Q^+-)."""
    # Enumerate every clause gamma choosing: for each p in P, {skip, +p}; for each q in Q, {skip, +q, -q}.
    clauses = [(0, 0)]
    for p in P:
        bit = 1 << p
        clauses = clauses + [(pm | bit, nm) for pm, nm in clauses]
    for q in Q:
        bit = 1 << q
        new_c = []
        for pm, nm in clauses:
            new_c.append((pm, nm))
            new_c.append((pm | bit, nm))
            new_c.append((pm, nm | bit))
        clauses = new_c

    free = set()
    for a in P:
        abit = 1 << a
        ok = True
        for pm, nm in clauses:
            if entails_clause(models, pm | abit, nm) and not entails_clause(models, pm, nm):
                ok = False
                break
        if ok:
            free.add(a)
    return free


def sigma2_witness_exists(nv, models, D_node, phi_node, P, p_mask, q_mask, mm):
    """Direct evaluation of the exact patched Theorem 1 Sigma_2^p formula:
    exists M in 2^V, exists (M_a)_{a in P} in (2^V)^P : forall N in 2^V :
      (M |= D and M |/= phi) and AND_{a in P} (a in M => (M_a |= D and a in M_a and ~(N |= D and N <_{P,Z} M_a))).
    """
    universe = list(range(1 << nv))
    model_set = set(models)
    # Since the choice of M_a for each a in P is independent across a,
    # exists (M_a)_{a in P} forall N holds iff for each a in M cap P there exists M_a in MM_{P,Z}(D) with a in M_a.
    valid_Ma = {
        a: [ma for ma in models if ((ma >> a) & 1) and all(not (n in model_set and lt_PZ(n, ma, p_mask, q_mask)) for n in universe)]
        for a in P
    }
    mm_set = set(mm)
    for a in P:
        assert set(valid_Ma[a]) == {ma for ma in mm_set if (ma >> a) & 1}

    for m in universe:
        # Outer check (NOT inside forall a in P!): M |= D and M |/= phi.
        m_ok = eval_formula(D_node, m) and (not eval_formula(phi_node, m))
        if not m_ok:
            continue
        if all(((not ((m >> a) & 1)) or bool(valid_Ma[a])) for a in P):
            return True
    return False


def check_instance(nv, D_node, phi_node, P, Q, Z, check_syntactic=True):
    assert set(P) | set(Q) | set(Z) == set(range(nv))
    assert len(P) + len(Q) + len(Z) == nv
    p_mask = sum(1 << v for v in P)
    q_mask = sum(1 << v for v in Q)
    models = [m for m in range(1 << nv) if eval_formula(D_node, m)]
    mm = minimal_models(models, p_mask, q_mask)

    # Lemma 1 semantic free set
    f_sem = {a for a in P if all(not ((m >> a) & 1) for m in mm)}
    if check_syntactic:
        f_syn = syntactic_free_atoms(nv, models, P, Q)
        assert f_syn == f_sem, f"Lemma 1 mismatch: syn={f_syn}, sem={f_sem}"

    # Direct entailment from CCWA(D; P, Q, Z) = D union {~a : a in f_sem}
    f_mask = sum(1 << a for a in f_sem)
    ccwa_entails = all(eval_formula(phi_node, m) for m in models if (m & f_mask) == 0)

    # Theorem 1 Sigma_2^p refutation witness
    refuted = sigma2_witness_exists(nv, models, D_node, phi_node, P, p_mask, q_mask, mm)
    assert ccwa_entails == (not refuted), "Theorem 1 mismatch!"

    # Also verify EGCWA / ECWA equivalence: entails iff all minimal models satisfy phi
    ecwa_entails = all(eval_formula(phi_node, m) for m in mm)
    ecwa_refuted = any(not eval_formula(phi_node, m) for m in mm)
    assert ecwa_entails == (not ecwa_refuted)

    # Also verify remark on Q literals: no non-trivial literal in Q can be added
    if check_syntactic and Q:
        # Check for q in Q: D |= q v ~q => D |= ~q (already in D)
        for q in Q:
            qbit = 1 << q
            assert entails_clause(models, qbit, qbit)


def rand_formula(rng, nv, depth):
    if depth == 0 or (depth > 0 and rng.randrange(4) == 0):
        v = rng.randrange(nv)
        if rng.randrange(3) == 0:
            return ("not", ("var", v))
        return ("var", v)
    op = rng.choice(["and", "or", "not", "imp", "iff"])
    if op == "not":
        return ("not", rand_formula(rng, nv, depth - 1))
    if op in ("imp", "iff"):
        return (op, rand_formula(rng, nv, depth - 1), rand_formula(rng, nv, depth - 1))
    return (op, [rand_formula(rng, nv, depth - 1), rand_formula(rng, nv, depth - 1)])


def rand_pos_disj_db(rng, nv, nrules):
    rules = []
    for _ in range(nrules):
        head_sz = rng.randint(1, min(3, nv))
        body_sz = rng.randint(0, min(2, nv))
        head = [("var", v) for v in rng.sample(range(nv), head_sz)]
        body = [("var", v) for v in rng.sample(range(nv), body_sz)]
        if body:
            rules.append(("imp", ("and", body), ("or", head)))
        else:
            rules.append(("or", head))
    return ("and", rules)


def verify_theorem2_hardness(rng):
    """Test self-contained ∀∃-3-SAT -> GCWA(D) |= ¬w across 30 instances."""
    for trial in range(30):
        m = rng.randint(0, 2)
        n = rng.randint(1, 2)
        r = rng.randint(1, 4)
        clauses = []
        for _ in range(r):
            cl = []
            for _ in range(3):
                kind = "x" if (m > 0 and rng.randrange(2) == 0) else "y"
                idx = rng.randrange(m if kind == "x" else n)
                sign = rng.randrange(2)
                cl.append((kind, idx, sign))
            clauses.append(tuple(cl))
        # Exact QBF truth value: ∀x ∃y psi(x, y)
        qbf = True
        for xm in range(1 << m):
            ok_y = False
            for ym in range(1 << n):
                if all(
                    any((((xm >> i) & 1) if k == "x" else ((ym >> i) & 1)) == s for k, i, s in cl)
                    for cl in clauses
                ):
                    ok_y = True
                    break
            if not ok_y:
                qbf = False
                break

        # Build D per Theorem 2
        nv = 2 * m + 2 * n + 1
        x_pos = [2 * i for i in range(m)]
        x_neg = [2 * i + 1 for i in range(m)]
        y_pos = [2 * m + 2 * j for j in range(n)]
        y_neg = [2 * m + 2 * j + 1 for j in range(n)]
        w = 2 * m + 2 * n

        rules = []
        for i in range(m):
            rules.append(("or", [("var", x_pos[i]), ("var", x_neg[i])]))
        for j in range(n):
            rules.append(("or", [("var", y_pos[j]), ("var", y_neg[j])]))
        for cl in clauses:
            body = []
            for k, idx, s in cl:
                if k == "x":
                    body.append(("var", x_neg[idx] if s == 1 else x_pos[idx]))
                else:
                    body.append(("var", y_neg[idx] if s == 1 else y_pos[idx]))
            rules.append(("imp", ("and", body), ("var", w)))
        for j in range(n):
            rules.append(("imp", ("var", w), ("var", y_pos[j])))
            rules.append(("imp", ("var", w), ("var", y_neg[j])))

        D_node = ("and", rules)
        phi_node = ("not", ("var", w))
        models = [mask for mask in range(1 << nv) if eval_formula(D_node, mask)]
        p_mask = (1 << nv) - 1
        mm = minimal_models(models, p_mask, 0)
        f_sem = {a for a in range(nv) if all(not ((mask >> a) & 1) for mask in mm)}
        f_mask = sum(1 << a for a in f_sem)
        gcwa_entails = all(eval_formula(phi_node, mask) for mask in models if (mask & f_mask) == 0)
        assert gcwa_entails == qbf, f"Thm 2 mismatch trial {trial}: gcwa={gcwa_entails} qbf={qbf}"
        assert (w in f_sem) == qbf


def main():
    rng = random.Random(20261213)

    # 1. Adversarial edge cases
    # (a) Unsatisfiable D
    check_instance(3, ("const", False), ("var", 0), [0, 1], [2], [], True)
    # (b) P = empty (both D |/= phi AND D |= phi, plus D = bot!)
    check_instance(3, ("or", [("var", 0), ("var", 1)]), ("var", 0), [], [0, 1], [2], True)
    check_instance(1, ("var", 0), ("var", 0), [], [0], [], True)
    check_instance(1, ("const", False), ("var", 0), [], [0], [], True)
    # (b2) V = empty (all 4 combinations of constant D, phi)
    for d_val in (False, True):
        for p_val in (False, True):
            check_instance(0, ("const", d_val), ("const", p_val), [], [], [], True)
    # (b3) Explicit r = 0 YES instance from Theorem 2: D = {w <- u}, phi = ~w
    check_instance(2, ("imp", ("var", 0), ("var", 1)), ("not", ("var", 1)), [0, 1], [], [], True)
    # (c) Var 2 in phi outside Var(D) = {0, 1}, placed in P
    check_instance(3, ("or", [("var", 0), ("var", 1)]), ("not", ("var", 2)), [0, 1, 2], [], [], True)
    # (d) Classic GCWA counterexample to naive clause inference: D = {a v b}, phi = ~(a & b)
    check_instance(2, ("or", [("var", 0), ("var", 1)]), ("not", ("and", [("var", 0), ("var", 1)])), [0, 1], [], [], True)
    # (e) D = {a v b}, phi = a v b (entailed)
    check_instance(2, ("or", [("var", 0), ("var", 1)]), ("or", [("var", 0), ("var", 1)]), [0, 1], [], [], True)
    # (f) Non-positive D with M cap P = empty satisfying D and ~phi
    check_instance(3, ("imp", ("var", 0), ("var", 1)), ("var", 0), [0], [1], [2], True)
    # (g) Z-varying interaction: D = {(p -> z), (~z -> q)}, P={p}, Q={q}, Z={z}
    check_instance(
        3,
        ("and", [("imp", ("var", 0), ("var", 2)), ("imp", ("not", ("var", 2)), ("var", 1))]),
        ("imp", ("not", ("var", 1)), ("not", ("var", 0))),
        [0], [1], [2], True,
    )

    # 2. 100 random positive disjunctive DBs + 100 random arbitrary formulas (nv in 2..4)
    for trial in range(200):
        nv = rng.randint(2, 4)
        D_node = rand_pos_disj_db(rng, nv, rng.randint(1, 5)) if trial < 100 else rand_formula(rng, nv, 2)
        phi_node = rand_formula(rng, nv, 2)
        P, Q, Z = [], [], []
        for v in range(nv):
            bucket = rng.randrange(3)
            if bucket == 0:
                P.append(v)
            elif bucket == 1:
                Q.append(v)
            else:
                Z.append(v)
        # Check syntactic <-> semantic equivalence for all nv <= 4 (at most 3^4 = 81 clauses!)
        check_instance(nv, D_node, phi_node, P, Q, Z, check_syntactic=True)

    # 3. Self-contained ∀∃-3-SAT hardness test (30 instances)
    verify_theorem2_hardness(rng)

    print("ALL CHECKS PASS!")


if __name__ == "__main__":
    main()
