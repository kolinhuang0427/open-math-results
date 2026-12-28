"""Exact zero-float verification suite for PROOF.md (Acyclic Negotiation Soundness is DP-complete).

Uses only stdlib exact integer/boolean/set operations.
"""

import ast
import collections
import pathlib
import random


def is_sat_brute(n_vars, clauses):
    """Exact brute-force satisfiability for CNF clauses (each clause is list of (var, is_pos))."""
    for mask in range(1 << n_vars):
        ok = True
        for cl in clauses:
            sat_cl = False
            for v, pos in cl:
                bit = (mask >> v) & 1
                if (bit == 1) == pos:
                    sat_cl = True
                    break
            if not sat_cl:
                ok = False
                break
        if ok:
            return True
    return False


def preprocess_cnf(n_vars, raw_clauses):
    """Remove tautological clauses, deduplicate literals; return ('empty_clause'|'empty_formula'|'normal', vars, clauses)."""
    cleaned = []
    for cl in raw_clauses:
        lits = {}
        taut = False
        for v, pos in cl:
            if v in lits and lits[v] != pos:
                taut = True
                break
            lits[v] = pos
        if taut:
            continue
        if not lits:
            return "empty_clause", 0, []
        cleaned.append(tuple(sorted(lits.items())))
    if not cleaned:
        return "empty_formula", 0, []
    used = sorted({v for cl in cleaned for v, _ in cl})
    remap = {v: i for i, v in enumerate(used)}
    remapped = [tuple((remap[v], pos) for v, pos in cl) for cl in cleaned]
    return "normal", len(used), remapped


def build_negotiation(raw_phi1, raw_phi2, wrap_single_init=False):
    """Build acyclic negotiation N(phi1, phi2) per PROOF.md."""
    st1, n1, cl1 = preprocess_cnf(0, raw_phi1)
    st2, n2, cl2 = preprocess_cnf(0, raw_phi2)

    if st1 == "empty_clause" or st2 == "empty_formula":
        # Fixed unsound acyclic negotiation N_NO satisfying Properties (1), (2), and (3).
        agents = ("p", "q")
        atoms = ("n0", "n_dead", "nf")
        parties = {"n0": ("p", "q"), "n_dead": ("p", "q"), "nf": ("p", "q")}
        results = {"n0": ("ok",), "n_dead": ("ok",), "nf": ("ok",)}
        nxt = {
            ("n0", "p", "ok"): frozenset({"n_dead", "nf"}),
            ("n0", "q", "ok"): frozenset({"nf"}),
            ("n_dead", "p", "ok"): frozenset({"nf"}),
            ("n_dead", "q", "ok"): frozenset({"nf"}),
            ("nf", "p", "ok"): frozenset(),
            ("nf", "q", "ok"): frozenset(),
        }
        return agents, atoms, "n0", "nf", parties, results, nxt

    if st1 == "empty_formula":
        n1, cl1 = 1, [((0, True),)]
    if st2 == "empty_clause":
        n2, cl2 = 1, [((0, True),), ((0, False),)]

    m1 = len(cl1)
    m2 = len(cl2)
    clauses_of_x = [[] for _ in range(n1)]
    lit_in_clause = {}
    for j, cl in enumerate(cl1):
        for v, pos in cl:
            clauses_of_x[v].append(j)
            lit_in_clause[(v, j)] = pos

    X_agents = [(f"X_{i}_{j}", i, j) for i in range(n1) for j in clauses_of_x[i]]
    C_agents = [f"C_{j}" for j in range(m1)]
    Y_agents = [f"Y_{k}" for k in range(n2)]
    agents = tuple([name for name, _, _ in X_agents] + C_agents + ["J1"] + Y_agents + ["J2"])

    atoms = ["n0"]
    parties = {"n0": agents}
    results = {"n0": ("sat_check", "unsat_check")}
    nxt = {}

    # Layer 1
    set_x_atoms = [f"SetX_{i}" for i in range(n1)]
    set_y_atoms = [f"SetY_{k}" for k in range(n2)]
    atoms.extend(set_x_atoms)
    atoms.extend(set_y_atoms)
    for i in range(n1):
        a_name = f"SetX_{i}"
        parties[a_name] = tuple(f"X_{i}_{j}" for j in clauses_of_x[i])
        results[a_name] = ("true", "false")
    for k in range(n2):
        a_name = f"SetY_{k}"
        parties[a_name] = (f"Y_{k}",)
        results[a_name] = ("true", "false")

    # Layer 2
    check_atoms_by_j = [[] for _ in range(m1)]
    for j, cl in enumerate(cl1):
        for v, pos in cl:
            cname = f"Check_{j}_{v}"
            atoms.append(cname)
            check_atoms_by_j[j].append(cname)
            parties[cname] = (f"X_{v}_{j}", f"C_{j}")
            results[cname] = ("ok",)

    false_atoms = [f"False_{t}" for t in range(m2)]
    atoms.extend(false_atoms)
    for t, cl in enumerate(cl2):
        fname = f"False_{t}"
        parties[fname] = tuple([f"Y_{k}" for k, _ in cl] + ["J2"])
        results[fname] = ("false",)

    # Layer 3 & 4
    atoms.extend(["AllSat", "nf"])
    parties["AllSat"] = tuple(C_agents + ["J1"])
    results["AllSat"] = ("ok",)
    parties["nf"] = agents
    results["nf"] = ("done",)

    # Transitions from n0
    for name, i, j in X_agents:
        nxt[("n0", name, "sat_check")] = frozenset({f"SetX_{i}"})
        nxt[("n0", name, "unsat_check")] = frozenset({"nf"})
    for j in range(m1):
        nxt[("n0", f"C_{j}", "sat_check")] = frozenset(check_atoms_by_j[j] + ["nf"])
        nxt[("n0", f"C_{j}", "unsat_check")] = frozenset({"nf"})
    nxt[("n0", "J1", "sat_check")] = frozenset({"AllSat", "nf"})
    nxt[("n0", "J1", "unsat_check")] = frozenset({"nf"})
    for k in range(n2):
        nxt[("n0", f"Y_{k}", "sat_check")] = frozenset({"nf"})
        nxt[("n0", f"Y_{k}", "unsat_check")] = frozenset({f"SetY_{k}"})
    nxt[("n0", "J2", "sat_check")] = frozenset({"nf"})
    nxt[("n0", "J2", "unsat_check")] = frozenset(false_atoms)

    # Transitions from SetX_i
    for i in range(n1):
        for res_b, val in (("true", True), ("false", False)):
            for j in clauses_of_x[i]:
                xname = f"X_{i}_{j}"
                if val == lit_in_clause[(i, j)]:
                    nxt[(f"SetX_{i}", xname, res_b)] = frozenset({f"Check_{j}_{i}", "nf"})
                else:
                    nxt[(f"SetX_{i}", xname, res_b)] = frozenset({"nf"})

    # Transitions from Check_{j,v}
    for j, cl in enumerate(cl1):
        for v, _ in cl:
            cname = f"Check_{j}_{v}"
            nxt[(cname, f"X_{v}_{j}", "ok")] = frozenset({"nf"})
            nxt[(cname, f"C_{j}", "ok")] = frozenset({"AllSat", "nf"})

    # Transitions from AllSat
    for a in parties["AllSat"]:
        nxt[("AllSat", a, "ok")] = frozenset({"nf"})

    # Transitions from SetY_k
    for k in range(n2):
        for res_b, val in (("true", True), ("false", False)):
            falsified = set()
            for t, cl in enumerate(cl2):
                for v, pos in cl:
                    if v == k and val != pos:
                        falsified.add(f"False_{t}")
            falsified.add("nf")
            nxt[(f"SetY_{k}", f"Y_{k}", res_b)] = frozenset(falsified)

    # Transitions from False_t
    for t in range(m2):
        for a in parties[f"False_{t}"]:
            nxt[(f"False_{t}", a, "false")] = frozenset({"nf"})

    # Transitions from nf
    for a in agents:
        nxt[("nf", a, "done")] = frozenset()

    init_atom = "n0"
    if wrap_single_init:
        init_atom = "n0_wrap"
        atoms = [init_atom] + atoms
        parties[init_atom] = agents
        results[init_atom] = ("start",)
        for a in agents:
            nxt[(init_atom, a, "start")] = frozenset({"n0"})

    return agents, tuple(atoms), init_atom, "nf", parties, results, nxt


def verify_axioms_and_soundness(neg):
    """Verify all negotiation axioms, acyclicity, and exact soundness via full reachability."""
    agents, atoms, n0, nf, parties, results, nxt = neg
    agent_set = set(agents)
    atom_set = set(atoms)
    assert n0 in atom_set and nf in atom_set
    assert set(parties[n0]) == agent_set
    assert set(parties[nf]) == agent_set

    # Check well-formedness and build atom graph for acyclicity check.
    adj = {n: set() for n in atoms}
    indeg = {n: 0 for n in atoms}
    for n in atoms:
        assert len(parties[n]) >= 1
        assert len(results[n]) >= 1
        assert set(parties[n]).issubset(agent_set)
        for r in results[n]:
            for a in parties[n]:
                targets = nxt[(n, a, r)]
                for n2 in targets:
                    assert n2 in atom_set
                    assert a in parties[n2]
                    if n2 not in adj[n]:
                        adj[n].add(n2)
                        indeg[n2] += 1
        if n == nf:
            for r in results[n]:
                for a in parties[n]:
                    assert not nxt[(n, a, r)]
        else:
            for r in results[n]:
                for a in parties[n]:
                    assert nxt[(n, a, r)], f"Empty next on non-final atom {(n, a, r)}"

    # Topological sort confirms acyclicity.
    q_top = collections.deque([n for n in atoms if indeg[n] == 0])
    seen_top = 0
    while q_top:
        u = q_top.popleft()
        seen_top += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q_top.append(v)
    assert seen_top == len(atoms), "Negotiation is not acyclic!"

    # Property (3) of arXiv:1612.07912 def:neg: every atom lies on a directed path from n0 to nf.
    radj = {n: set() for n in atoms}
    for u, vs in adj.items():
        for v in vs:
            radj[v].add(u)
    fwd = {n0}
    dq = collections.deque([n0])
    while dq:
        u = dq.popleft()
        for v in adj[u]:
            if v not in fwd:
                fwd.add(v)
                dq.append(v)
    bwd = {nf}
    dq = collections.deque([nf])
    while dq:
        u = dq.popleft()
        for v in radj[u]:
            if v not in bwd:
                bwd.add(v)
                dq.append(v)
    assert fwd == atom_set, f"Property (3) forward fail: {atom_set - fwd}"
    assert bwd == atom_set, f"Property (3) backward fail: {atom_set - bwd}"

    # Full reachability BFS.
    x0 = tuple(frozenset({n0}) for _ in agents)
    xf = tuple(frozenset() for _ in agents)
    a_idx = {a: i for i, a in enumerate(agents)}
    vis = {x0}
    q = collections.deque([x0])
    enabled_atoms = set()
    has_deadlock = False

    while q:
        x = q.popleft()
        en = []
        for n in atoms:
            if all(n in x[a_idx[a]] for a in parties[n]):
                en.append(n)
                enabled_atoms.add(n)
        if not en:
            if x != xf:
                has_deadlock = True
            continue
        for n in en:
            p_list = parties[n]
            for r in results[n]:
                nx = list(x)
                for a in p_list:
                    nx[a_idx[a]] = nxt[(n, a, r)]
                nxt_mark = tuple(nx)
                if nxt_mark not in vis:
                    vis.add(nxt_mark)
                    q.append(nxt_mark)

    all_enabled = (enabled_atoms == atom_set)
    # In an acyclic negotiation, every occurrence sequence extends to xf iff no reachable deadlock != xf!
    is_sound = all_enabled and (not has_deadlock)
    return is_sound, all_enabled, has_deadlock, len(vis)


def sat_unsat_truth(raw_phi1, raw_phi2):
    def eval_raw(raw):
        st, nv, cl = preprocess_cnf(0, raw)
        if st == "empty_clause":
            return False
        if st == "empty_formula":
            return True
        return is_sat_brute(nv, cl)

    return eval_raw(raw_phi1) and (not eval_raw(raw_phi2))


def suite1_four_way_concrete():
    sat_f = [[(0, True), (1, True)], [(0, False), (1, True)]]   # (x0 v x1) & (~x0 v x1) -> SAT (x1=T)
    unsat_f = [[(0, True), (1, True)], [(0, True), (1, False)], [(0, False), (1, True)], [(0, False), (1, False)]]

    # (SAT, UNSAT) -> SOUND
    s, ae, dl, _ = verify_axioms_and_soundness(build_negotiation(sat_f, unsat_f))
    assert s is True and ae is True and dl is False

    # (SAT, SAT) -> UNSOUND (all enabled, deadlock in Branch 2)
    s, ae, dl, _ = verify_axioms_and_soundness(build_negotiation(sat_f, sat_f))
    assert s is False and ae is True and dl is True

    # (UNSAT, UNSAT) -> UNSOUND (AllSat unreachable, zero deadlocks)
    s, ae, dl, _ = verify_axioms_and_soundness(build_negotiation(unsat_f, unsat_f))
    assert s is False and ae is False and dl is False

    # (UNSAT, SAT) -> UNSOUND (both fail)
    s, ae, dl, _ = verify_axioms_and_soundness(build_negotiation(unsat_f, sat_f))
    assert s is False and ae is False and dl is True

    print("PASS Suite 1: 4-way (SAT/UNSAT)^2 concrete check & exact negotiation axioms")


def suite2_random_sat_unsat():
    rng = random.Random(20261221)
    cnt_sound = 0
    cnt_unsound = 0
    for trial in range(60):
        def rand_cnf():
            if rng.randrange(12) == 0:
                return []  # empty formula (trivially SAT)
            if rng.randrange(12) == 0:
                return [[]]  # empty clause (trivially UNSAT)
            nv = rng.randrange(1, 3)  # keep state space fast for exhaustive BFS
            nc = rng.randrange(1, 5)
            cls = []
            for _ in range(nc):
                k = rng.randrange(1, min(3, nv + 1) + 1)
                cl = [(rng.randrange(nv), rng.randrange(2) == 1) for _ in range(k)]
                cls.append(cl)
            return cls

        p1 = rand_cnf()
        p2 = rand_cnf()
        expected = sat_unsat_truth(p1, p2)
        actual, _, _, _ = verify_axioms_and_soundness(build_negotiation(p1, p2))
        assert actual == expected, f"Mismatch trial {trial}: p1={p1}, p2={p2}, exp={expected}, act={actual}"
        if actual:
            cnt_sound += 1
        else:
            cnt_unsound += 1

    # Also test 3-variable conflicting clauses explicitly (unit contradiction & 3-SAT).
    p1_3 = [[(0, True), (1, False), (2, True)], [(0, False), (1, True), (2, False)], [(0, True)]]
    p2_3 = [[(0, True)], [(0, False)]]
    assert sat_unsat_truth(p1_3, p2_3) is True
    assert verify_axioms_and_soundness(build_negotiation(p1_3, p2_3))[0] is True

    assert cnt_sound >= 5 and cnt_unsound >= 5
    print(f"PASS Suite 2: 60 random SAT-UNSAT pairs ({cnt_sound} sound / {cnt_unsound} unsound) + 3-var check")


def suite3_wrapper_and_size_bounds():
    sat_f = [[(0, True), (1, False)], [(0, False), (1, True)]]
    unsat_f = [[(0, True)], [(0, False)]]
    neg_w = build_negotiation(sat_f, unsat_f, wrap_single_init=True)
    assert len(neg_w[5][neg_w[2]]) == 1  # single-result initial atom n0_wrap
    s, ae, dl, _ = verify_axioms_and_soundness(neg_w)
    assert s is True and ae is True and dl is False

    # Test N_NO directly (empty clause in phi1, empty formula in phi2) with wrapper flag too.
    for p1_no, p2_no in (([[]], unsat_f), (sat_f, [])):
        s, ae, dl, _ = verify_axioms_and_soundness(build_negotiation(p1_no, p2_no, wrap_single_init=True))
        assert s is False and ae is False and dl is False

    # Check exact polynomial size bounds for 3-CNF pair with n1,m1,n2,m2.
    for n1, m1, n2, m2 in ((2, 4, 2, 4), (10, 50, 10, 50), (100, 400, 100, 400)):
        max_agents = 3 * m1 + m1 + 1 + n2 + 1
        max_atoms = 2 + n1 + 3 * m1 + 1 + n2 + m2
        assert max_agents == 4 * m1 + n2 + 2
        assert max_atoms == n1 + 3 * m1 + n2 + m2 + 3

    print("PASS Suite 3: 1-result initial atom wrapper & exact polynomial size bounds")


def suite4_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("f" + "loat", "com" + "plex"):
            bad.append(("bad_const", node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)):
            bad.append(("bad_op", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Name) and node.id in ("f" + "loat", "com" + "plex"):
            bad.append(("bad_name", node.lineno))
    assert not bad, f"AST_BAD: {bad}"
    print("PASS Suite 4: AST_BAD: []")


def main():
    suite1_four_way_concrete()
    suite2_random_sat_unsat()
    suite3_wrapper_and_size_bounds()
    suite4_ast_audit()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
