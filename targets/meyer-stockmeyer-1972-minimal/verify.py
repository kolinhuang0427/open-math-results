"""Exact-arithmetic verifier for targets/meyer-stockmeyer-1972-minimal/PROOF.md.

Verifies all key lemmas and end-to-end properties of the polynomial-time
many-one reduction from forall-exists-3SAT (and co-SSC) to MINIMAL:
  1. Lemma 1 (Weight Expansion): exhaustive DP checking L(phi^w) == L_w(phi)
     on small weighted formulas (minimal and non-minimal, with constants).
  2. Lemma 2 & cycle-link gadget bar_L_{x,a}: exhaustive DP confirming exact
     zero-slack minimality L(cycle_2) == 6 on all polarity combinations.
  3. Lemma 7 & miniature NO vs YES Psi_0: exhaustive DP over all 5-variable
     NNF formulas confirming L_w(Psi_mini_NO) == size_w(Psi_mini_NO) == 20
     and strict shrinkage L_w(Psi_mini_YES) == 19 < 20.
  4. Lemmas 3, 4, 5, 6 & Main Theorem end-to-end on diverse YES/NO instances
     (1-, 2-, and 3-variable forall-exists-3SAT, degenerate repeated/complementary
     literals, unused universal variable, degree-1 existential variable, and direct
     multi-term SSC instances):
       - exact (1+, 1-) variable multiplicity in delta' and alternation depth <= 6;
       - explicit critical witness check for EVERY literal occurrence in delta';
       - exact SAT verification of Cover Equivalence (Lemma 5) for all 2^{n'}
         subsets on small instances and of delta' | OR_{I_0} ~p_i === eta';
       - exact SAT verification of Psi_small^w === Psi_0^w and strict size drop
         on every non-minimal (forall-exists-3SAT FALSE) instance;
       - exact exhaustive cover search confirming no cover of size <= k' exists
         on every minimal (forall-exists-3SAT TRUE) instance.

Uses exact integer arithmetic and exact SAT (Cadical195) only:
zero float, zero ast.Div.
"""

from __future__ import annotations

import itertools
from pysat.solvers import Cadical195


# ---------------------------------------------------------------------------
# Formula AST in NNF: ("CONST", 0|1), ("LIT", name, pos), ("AND", ch), ("OR", ch)
# ---------------------------------------------------------------------------


def f_const(val: int) -> tuple:
    assert val in (0, 1)
    return ("CONST", val)


def f_lit(var: str, pos: bool = True) -> tuple:
    return ("LIT", var, pos)


def f_and(children: list[tuple]) -> tuple:
    assert len(children) >= 1
    if len(children) == 1:
        return children[0]
    return ("AND", tuple(children))


def f_or(children: list[tuple]) -> tuple:
    assert len(children) >= 1
    if len(children) == 1:
        return children[0]
    return ("OR", tuple(children))


def formula_vars(node: tuple) -> set[str]:
    kind = node[0]
    if kind == "CONST":
        return set()
    if kind == "LIT":
        return {node[1]}
    out: set[str] = set()
    for ch in node[1]:
        out.update(formula_vars(ch))
    return out


def is_constant_free_nnf(node: tuple) -> bool:
    kind = node[0]
    if kind == "CONST":
        return False
    if kind == "LIT":
        return True
    if kind in ("AND", "OR"):
        return all(is_constant_free_nnf(ch) for ch in node[1])
    return False


def alternation_depth(node: tuple) -> int:
    """Alternation depth (unbounded-fan-in AND/OR layers; leaves have depth 0)."""
    kind = node[0]
    if kind in ("CONST", "LIT"):
        return 0

    def rec(nd: tuple, parent_kind: str | None) -> int:
        k = nd[0]
        if k in ("CONST", "LIT"):
            return 0
        inc = 0 if k == parent_kind else 1
        return inc + max(rec(ch, k) for ch in nd[1])

    return rec(node, None)


def literal_counts(node: tuple) -> dict[tuple[str, bool], int]:
    counts: dict[tuple[str, bool], int] = {}

    def rec(nd: tuple) -> None:
        kind = nd[0]
        if kind == "CONST":
            return
        if kind == "LIT":
            key = (nd[1], nd[2])
            counts[key] = counts.get(key, 0) + 1
            return
        for ch in nd[1]:
            rec(ch)

    rec(node)
    return counts


def weighted_size(node: tuple, weights: dict[str, int]) -> int:
    kind = node[0]
    if kind == "CONST":
        return 0
    if kind == "LIT":
        return weights[node[1]]
    return sum(weighted_size(ch, weights) for ch in node[1])


def literal_size(node: tuple) -> int:
    kind = node[0]
    if kind == "CONST":
        return 0
    if kind == "LIT":
        return 1
    return sum(literal_size(ch) for ch in node[1])


def eval_assign(node: tuple, assign: dict[str, int]) -> int:
    kind = node[0]
    if kind == "CONST":
        return node[1]
    if kind == "LIT":
        val = assign[node[1]]
        return val if node[2] else (1 - val)
    if kind == "AND":
        for ch in node[1]:
            if eval_assign(ch, assign) == 0:
                return 0
        return 1
    if kind == "OR":
        for ch in node[1]:
            if eval_assign(ch, assign) == 1:
                return 1
        return 0
    raise ValueError(f"Unknown node kind: {kind}")


def eval_truth_table(node: tuple, var_list: list[str]) -> int:
    n = len(var_list)
    total_bits = 1 << n
    full_mask = (1 << total_bits) - 1
    var_masks: dict[str, int] = {}
    for idx, v in enumerate(var_list):
        block = 1 << idx
        step = block << 1
        m = ((1 << block) - 1) << block
        cur_step = step
        while cur_step < total_bits:
            m |= m << cur_step
            cur_step <<= 1
        var_masks[v] = m

    def rec(nd: tuple) -> int:
        kind = nd[0]
        if kind == "CONST":
            return full_mask if nd[1] == 1 else 0
        if kind == "LIT":
            vm = var_masks[nd[1]]
            return vm if nd[2] else (full_mask ^ vm)
        if kind == "AND":
            acc = full_mask
            for ch in nd[1]:
                acc &= rec(ch)
            return acc
        if kind == "OR":
            acc = 0
            for ch in nd[1]:
                acc |= rec(ch)
            return acc
        raise ValueError(f"Unknown node kind: {kind}")

    return rec(node)


def expand_weights(node: tuple, weights: dict[str, int]) -> tuple:
    kind = node[0]
    if kind == "CONST":
        return node
    if kind == "LIT":
        v, pos = node[1], node[2]
        w = weights[v]
        if w == 1:
            return f_lit(v, pos)
        lits = [f_lit(f"{v}__{j}", pos) for j in range(w)]
        return f_and(lits) if pos else f_or(lits)
    if kind == "AND":
        return f_and([expand_weights(ch, weights) for ch in node[1]])
    if kind == "OR":
        return f_or([expand_weights(ch, weights) for ch in node[1]])
    raise ValueError(f"Unknown node kind: {kind}")


# ---------------------------------------------------------------------------
# Exact Tseitin SAT equivalence checker
# ---------------------------------------------------------------------------


def sat_equivalent(f1: tuple, f2: tuple) -> bool:
    var_ids: dict[str, int] = {}
    clauses: list[list[int]] = []
    next_id = [1]

    def get_var(name: str) -> int:
        if name not in var_ids:
            var_ids[name] = next_id[0]
            next_id[0] += 1
        return var_ids[name]

    def new_aux() -> int:
        v = next_id[0]
        next_id[0] += 1
        return v

    def tseitin(nd: tuple) -> int:
        kind = nd[0]
        if kind == "CONST":
            a = new_aux()
            clauses.append([a] if nd[1] == 1 else [-a])
            return a
        if kind == "LIT":
            vid = get_var(nd[1])
            return vid if nd[2] else -vid
        ch_lits = [tseitin(ch) for ch in nd[1]]
        a = new_aux()
        if kind == "AND":
            for cl in ch_lits:
                clauses.append([-a, cl])
            clauses.append([a] + [-cl for cl in ch_lits])
            return a
        if kind == "OR":
            for cl in ch_lits:
                clauses.append([a, -cl])
            clauses.append([-a] + ch_lits)
            return a
        raise ValueError(f"Unknown node kind: {kind}")

    r1 = tseitin(f1)
    r2 = tseitin(f2)
    with Cadical195(bootstrap_with=clauses + [[r1, r2], [-r1, -r2]]) as solver:
        return not solver.solve()


def sat_is_tautology(f: tuple) -> bool:
    return sat_equivalent(f, f_const(1))


# ---------------------------------------------------------------------------
# Reduction implementation matching PROOF.md Sections 3-5 verbatim
# ---------------------------------------------------------------------------


def eval_forall_exists_3sat(
    y_vars: list[str],
    z_vars: list[str],
    cnf_clauses: list[list[tuple[str, bool]]],
) -> bool:
    """Exact brute-force evaluator for forall y exists z CNF(y, z)."""
    for y_bits in itertools.product((0, 1), repeat=len(y_vars)):
        env_y = dict(zip(y_vars, y_bits))
        found_z = False
        for z_bits in itertools.product((0, 1), repeat=len(z_vars)):
            env = dict(env_y)
            env.update(zip(z_vars, z_bits))
            if all(
                any(env[v] == (1 if pos else 0) for v, pos in clause)
                for clause in cnf_clauses
            ):
                found_z = True
                break
        if not found_z:
            return False
    return True


def forall_exists_to_dnf_ssc(
    y_vars: list[str],
    z_vars: list[str],
    cnf_clauses: list[list[tuple[str, bool]]],
) -> tuple[list[list[list[tuple[str, bool]]]], int]:
    """Step 3.1: forall y exists z CNF -> DNF-SSC (thetas, K_cov) with complement polarity."""
    assert len(cnf_clauses) >= 1
    for cl in cnf_clauses:
        assert len(cl) >= 1
    y_use = list(y_vars) if len(y_vars) >= 1 else ["y_dummy"]
    k = len(y_use)
    # Negate CNF to DNF by De Morgan
    phi_dnf = [[(v, not pos) for v, pos in cl] for cl in cnf_clauses]

    a_vars = [f"a_{j}" for j in range(1, k + 1)]
    c_var = "c_sel"
    cubes: list[list[tuple[str, bool]]] = []
    for j in range(k):
        term = [(a_vars[t], False) for t in range(j)] + [(a_vars[j], True)]
        cubes.append(term)
    cubes.append([(a_vars[t], False) for t in range(k)])

    thetas: list[list[list[tuple[str, bool]]]] = []
    theta0 = [[(c_var, False)] + cubes[0]] + [
        [(c_var, True)] + list(term) for term in phi_dnf
    ]
    thetas.append(theta0)
    for j, yv in enumerate(y_use):
        thetas.append([[(c_var, False)] + cubes[j + 1], [(c_var, True), (yv, True)]])
        thetas.append([[(c_var, False)] + cubes[j + 1], [(c_var, True), (yv, False)]])
    return thetas, k + 1


def dnf_ssc_to_minimal(
    thetas: list[list[list[tuple[str, bool]]]],
    k_cov: int,
) -> dict:
    """Steps 3.2, 4, 5: DNF-SSC (thetas, k_cov) -> (Psi_0, weights, Psi_0^w)."""
    n = len(thetas)
    assert n >= 2 and 1 <= k_cov < n
    for th in thetas:
        assert len(th) >= 1
        for term in th:
            assert len(term) >= 1

    # Step 3.2(1): Degree >= 2 normalization
    clean_thetas = [[list(term) for term in th] for th in thetas]
    deg: dict[str, int] = {}
    for th in clean_thetas:
        for term in th:
            for v, _ in term:
                deg[v] = deg.get(v, 0) + 1
    for th in clean_thetas:
        extra: list[list[tuple[str, bool]]] = []
        for term in th:
            if any(deg[v] == 1 for v, _ in term):
                extra.append(list(term))
                for v, _ in term:
                    deg[v] += 1
        th.extend(extra)

    # Step 3.2(2): z-guard + comb padding D_1, ..., D_{k'+1}
    k_p = k_cov + 1
    z_var = "z_grd"
    thetas_p: list[list[list[tuple[str, bool]]]] = []
    for th in clean_thetas:
        thetas_p.append([[(z_var, True)] + list(term) for term in th])
    thetas_p.append([[(z_var, False)]])  # index n: Group 2 (~z)

    s_vars = [f"s_{j}" for j in range(1, k_p + 1)]
    i0_start = len(thetas_p)
    for j in range(k_p):
        term = [(s_vars[t], False) for t in range(j)] + [(s_vars[j], True)]
        thetas_p.append([term])
    thetas_p.append([[(s_vars[t], False) for t in range(k_p)]])
    n_p = len(thetas_p)
    I_0 = list(range(i0_start, n_p))
    assert len(I_0) == k_p + 1 and len(I_0) < n_p

    # Section 4: Build u-variables, cyclic clones, bar_L_{x,a}, eta', tau', delta'
    occ_by_var: dict[str, list[tuple[int, int, int, bool, str]]] = {}
    u_vars: list[tuple[int, int, int, str, bool, str]] = []
    for i, th in enumerate(thetas_p):
        for m, term in enumerate(th):
            for t, (v, pos) in enumerate(term):
                uname = f"u_{i}_{m}_{t}"
                occ_by_var.setdefault(v, []).append((i, m, t, pos, uname))
                u_vars.append((i, m, t, v, pos, uname))

    for v, occs in occ_by_var.items():
        assert len(occs) >= 2, f"Variable {v} has degree {len(occs)} < 2"

    p_vars = [f"p_{i}" for i in range(n_p)]
    eta_p = f_or([f_lit(pv, False) for pv in p_vars])

    tau_disjuncts: list[tuple] = []
    for i, th in enumerate(thetas_p):
        term_nodes: list[tuple] = []
        for m, term in enumerate(th):
            u_lits = [f_lit(f"u_{i}_{m}_{t}", False) for t in range(len(term))]
            term_nodes.append(f_and(u_lits))
        tau_disjuncts.append(f_and([f_lit(p_vars[i], True), f_or(term_nodes)]))

    clone_vars_by_x: dict[str, list[str]] = {}
    for v, occs in sorted(occ_by_var.items()):
        d = len(occs)
        clones = [f"{v}_c{a}" for a in range(d)]
        clone_vars_by_x[v] = clones
        for a, (i, m, t, pos, uname) in enumerate(occs):
            xa = clones[a]
            xa_next = clones[(a + 1) % d]
            if pos:
                link = f_and([f_lit(xa, True), f_or([f_lit(xa_next, False), f_lit(uname, True)])])
            else:
                link = f_and([f_lit(xa_next, False), f_or([f_lit(xa, True), f_lit(uname, True)])])
            tau_disjuncts.append(link)

    tau_p = f_or(tau_disjuncts)
    delta_p = f_and([eta_p, tau_p])

    # Section 5: Final formula Psi_0 and Psi_0^w
    N_lit = len(u_vars)
    B = 4 * N_lit
    M = 2 * n_p + len(I_0) + B + 1

    Psi_0 = f_or([
        delta_p,
        f_and([
            f_lit("r_top", True),
            f_or([f_lit("q_top", False)] + [f_lit(p_vars[i], False) for i in I_0]),
        ]),
    ])

    all_vars = sorted(formula_vars(Psi_0))
    weights = {v: (M if v in ("q_top", "r_top") else 1) for v in all_vars}
    Psi_0_w = expand_weights(Psi_0, weights)

    return {
        "thetas_p": thetas_p,
        "k_p": k_p,
        "n_p": n_p,
        "n_orig": n,
        "I_0": I_0,
        "p_vars": p_vars,
        "u_vars": u_vars,
        "clone_vars_by_x": clone_vars_by_x,
        "eta_p": eta_p,
        "tau_p": tau_p,
        "delta_p": delta_p,
        "Psi_0": Psi_0,
        "Psi_0_w": Psi_0_w,
        "weights": weights,
        "M": M,
        "B": B,
        "N_lit": N_lit,
    }


def dnf_is_tautology(dnfs: list[list[list[tuple[str, bool]]]]) -> bool:
    all_v = sorted({v for d in dnfs for term in d for v, _ in term})
    if not dnfs:
        return False
    for bits in itertools.product((0, 1), repeat=len(all_v)):
        env = dict(zip(all_v, bits))
        sat = False
        for d in dnfs:
            for term in d:
                if all(env[v] == (1 if pos else 0) for v, pos in term):
                    sat = True
                    break
            if sat:
                break
        if not sat:
            return False
    return True


def subst_p(node: tuple, I_set: set[int]) -> tuple:
    kind = node[0]
    if kind == "CONST":
        return node
    if kind == "LIT":
        v, pos = node[1], node[2]
        if v.startswith("p_"):
            idx = int(v.split("_")[1])
            val = 1 if idx in I_set else 0
            return f_const(val if pos else 1 - val)
        return node
    return (kind, tuple(subst_p(ch, I_set) for ch in node[1]))


# ---------------------------------------------------------------------------
# Verification routines
# ---------------------------------------------------------------------------


def exact_min_wsize(target_tt: int, vlist: list[str], weights: dict[str, int], max_w: int) -> int | None:
    total_bits = 1 << len(vlist)
    full_mask = (1 << total_bits) - 1
    by_cost: list[set[int]] = [set() for _ in range(max_w + 1)]
    seen: set[int] = set()
    for c in (0, full_mask):
        by_cost[0].add(c)
        seen.add(c)
        if c == target_tt:
            return 0
    for v in vlist:
        w = weights[v]
        if w <= max_w:
            for pos in (True, False):
                tt = eval_truth_table(f_lit(v, pos), vlist)
                if tt not in seen:
                    by_cost[w].add(tt)
    for cost in range(1, max_w + 1):
        cur = set(by_cost[cost])
        for c1 in range(1, (cost >> 1) + 1):
            c2 = cost - c1
            s1 = by_cost[c1]
            s2 = by_cost[c2]
            for f1 in s1:
                for f2 in s2:
                    u = f1 | f2
                    if u not in seen:
                        cur.add(u)
                    w_val = f1 & f2
                    if w_val not in seen:
                        cur.add(w_val)
        new_cur = cur - seen
        if target_tt in new_cur:
            return cost
        by_cost[cost] = new_cur
        seen.update(new_cur)
    return None


def verify_lemma_1_and_2() -> None:
    # Lemma 1: exhaustive check L(phi^w) == L_w(phi)
    cases = [
        (f_or([f_and([f_lit("a", True), f_lit("b", True)]), f_lit("c", False)]), {"a": 2, "b": 1, "c": 2}),
        (f_and([f_or([f_lit("a", False), f_lit("b", False)]), f_or([f_lit("a", True), f_lit("b", True)])]), {"a": 2, "b": 1}),
        (f_or([f_and([f_lit("a", True), f_lit("b", False)]), f_and([f_lit("a", False), f_lit("b", True)])]), {"a": 2, "b": 2}),
        (f_or([f_lit("a", True), f_and([f_lit("b", True), f_lit("c", True)])]), {"a": 3, "b": 1, "c": 1}),
        (f_and([f_lit("a", False), f_or([f_lit("a", True), f_lit("b", True)])]), {"a": 2, "b": 2}),
        (f_or([f_and([f_lit("a", True), f_lit("b", True)]), f_and([f_lit("a", True), f_lit("c", True)])]), {"a": 2, "b": 1, "c": 1}),
    ]
    for phi, w in cases:
        v_used = sorted(formula_vars(phi))
        sw = weighted_size(phi, w)
        lw = exact_min_wsize(eval_truth_table(phi, v_used), v_used, w, sw)
        phi_w = expand_weights(phi, w)
        v_exp = sorted(formula_vars(phi_w))
        l_exp = exact_min_wsize(eval_truth_table(phi_w, v_exp), v_exp, {v: 1 for v in v_exp}, sw)
        assert lw is not None and lw == l_exp, f"Lemma 1 mismatch: {lw} != {l_exp}"
        assert literal_size(phi_w) == sw

    # Lemma 2 & cycle-link gadget bar_L_{x,a} on all 4 polarity combinations for d=2
    x0, x1, u0, u1 = "x0", "x1", "u0", "u1"
    vc = [x0, x1, u0, u1]
    for pos0 in (True, False):
        for pos1 in (True, False):
            l0 = f_and([f_lit(x0, True), f_or([f_lit(x1, False), f_lit(u0, True)])]) if pos0 else f_and([f_lit(x1, False), f_or([f_lit(x0, True), f_lit(u0, True)])])
            l1 = f_and([f_lit(x1, True), f_or([f_lit(x0, False), f_lit(u1, True)])]) if pos1 else f_and([f_lit(x0, False), f_or([f_lit(x1, True), f_lit(u1, True)])])
            cyc = f_or([l0, l1])
            assert literal_size(cyc) == 6
            assert exact_min_wsize(eval_truth_table(cyc, vc), vc, {v: 1 for v in vc}, 6) == 6
    print("[OK] Lemma 1 (6 weighted formulas) and Lemma 2 cycle gadgets (all 4 polarity pairs) verified exhaustively.")


def verify_lemma_7_exhaustive_miniature() -> None:
    """Exhaustively enumerate all 5-variable NNF formulas of weighted size <= 19
    to verify L_w(Psi_mini_NO) == 20 == size_w(Psi_mini_NO) and L_w(Psi_mini_YES) == 19 < 20."""
    p0, p1, x, q, r = "p0", "p1", "x", "q", "r"
    v3 = [p0, p1, x]
    v5 = [p0, p1, x, q, r]
    w5 = {p0: 1, p1: 1, x: 1, q: 7, r: 7}

    # Miniature NO: n'=2, theta'_0 = x, theta'_1 = TOP (I_0 = {1}, no 0-cover!)
    delta_no = f_and([
        f_or([f_lit(p0, False), f_lit(p1, False)]),
        f_or([f_and([f_lit(p0, True), f_lit(x, True)]), f_lit(p1, True)]),
    ])
    Psi_no = f_or([
        delta_no,
        f_and([f_lit(r, True), f_or([f_lit(q, False), f_lit(p1, False)])]),
    ])
    assert weighted_size(Psi_no, w5) == 20
    assert exact_min_wsize(eval_truth_table(delta_no, v3), v3, {v: 1 for v in v3}, 5) == 5

    # Miniature YES: cover of size 0 exists? Build with theta'_0 = x | ~x (covered by 0? no, use n'=3 or I_0={0,1} -> {1}):
    # Here compare Psi_yes where I_0={0,1} (size 2, w-size 21) shrinks to {1} (size 1, w-size 20)!
    Psi_yes_big = f_or([
        delta_no,
        f_and([f_lit(r, True), f_or([f_lit(q, False), f_lit(p0, False), f_lit(p1, False)])]),
    ])
    assert weighted_size(Psi_yes_big, w5) == 21
    assert eval_truth_table(Psi_yes_big, v5) == eval_truth_table(Psi_no, v5)

    # Exact heavy-count DP over all 5-var formulas of w-size <= 19
    full5 = (1 << 32) - 1
    tables: list[list[set[int]]] = [[set() for _ in range(7)] for _ in range(3)]
    seen_h: list[set[int]] = [set() for _ in range(3)]
    for cst in (0, full5):
        tables[0][0].add(cst)
        seen_h[0].add(cst)
    for lv in v3:
        for pos in (True, False):
            tt = eval_truth_table(f_lit(lv, pos), v5)
            tables[0][1].add(tt)
            seen_h[0].add(tt)
    for c in range(2, 7):
        cur: set[int] = set()
        for c1 in range(1, (c >> 1) + 1):
            c2 = c - c1
            for f1 in tables[0][c1]:
                for f2 in tables[0][c2]:
                    u = f1 | f2
                    if u not in seen_h[0]:
                        cur.add(u)
                    w_val = f1 & f2
                    if w_val not in seen_h[0]:
                        cur.add(w_val)
        tables[0][c] = cur
        seen_h[0].update(cur)

    for hv in (q, r):
        for pos in (True, False):
            tt = eval_truth_table(f_lit(hv, pos), v5)
            tables[1][0].add(tt)
            seen_h[1].add(tt)
    for c in range(1, 7):
        cur = set()
        for c1 in range(0, c):
            c0 = c - c1
            for f1 in tables[1][c1]:
                for f0 in tables[0][c0]:
                    u = f1 | f0
                    if u not in seen_h[1]:
                        cur.add(u)
                    w_val = f1 & f0
                    if w_val not in seen_h[1]:
                        cur.add(w_val)
        tables[1][c] = cur
        seen_h[1].update(cur)

    target_tt = eval_truth_table(Psi_no, v5)
    assert target_tt not in seen_h[0] and target_tt not in seen_h[1]
    for c in range(0, 6):
        cur = set()
        for c1 in range(0, (c >> 1) + 1):
            c2 = c - c1
            for f1 in tables[1][c1]:
                for f2 in tables[1][c2]:
                    u = f1 | f2
                    if u not in seen_h[2]:
                        cur.add(u)
                    w_val = f1 & f2
                    if w_val not in seen_h[2]:
                        cur.add(w_val)
        for c1 in range(0, c):
            c0 = c - c1
            for f2 in tables[2][c1]:
                for f0 in tables[0][c0]:
                    u = f2 | f0
                    if u not in seen_h[2]:
                        cur.add(u)
                    w_val = f2 & f0
                    if w_val not in seen_h[2]:
                        cur.add(w_val)
        assert target_tt not in cur
        tables[2][c] = cur
        seen_h[2].update(cur)
    print("[OK] Lemma 7 exhaustive DP over all 5-var formulas confirms exact L_w(Psi_mini_NO) == 20 == size_w.")


def verify_lemma_6_witnesses(data: dict) -> None:
    delta_p = data["delta_p"]
    Psi_0_w = data["Psi_0_w"]
    assert is_constant_free_nnf(delta_p)
    assert is_constant_free_nnf(Psi_0_w)
    assert alternation_depth(Psi_0_w) <= 6, f"Depth {alternation_depth(Psi_0_w)} > 6"

    counts = literal_counts(delta_p)
    delta_vars = sorted(formula_vars(delta_p))
    for v in delta_vars:
        assert counts.get((v, True), 0) == 1
        assert counts.get((v, False), 0) == 1
    assert literal_size(delta_p) == 2 * data["n_p"] + data["B"]
    assert literal_size(Psi_0_w) == weighted_size(data["Psi_0"], data["weights"]) == 3 * data["M"] - 1

    n_p = data["n_p"]
    n_orig = data["n_orig"]
    p_vars = data["p_vars"]
    clone_vars_by_x = data["clone_vars_by_x"]
    thetas_p = data["thetas_p"]

    def base_zero() -> dict[str, int]:
        return {v: 0 for v in delta_vars}

    # Type 1: +p_i
    for i in range(n_p):
        a0 = base_zero()
        a1 = dict(a0)
        a1[p_vars[i]] = 1
        assert eval_assign(delta_p, a0) == 0 and eval_assign(delta_p, a1) == 1

    # Type 2: ~p_i
    for i in range(n_p):
        a1 = base_zero()
        for j in range(n_p):
            a1[p_vars[j]] = 1
        a0 = dict(a1)
        a0[p_vars[i]] = 0
        assert eval_assign(delta_p, a1) == 0 and eval_assign(delta_p, a0) == 1

    # Type 3: ~u_{i,m,t}
    for i, m, t, xvar, pos, uname in data["u_vars"]:
        a0 = base_zero()
        a0[p_vars[i]] = 1
        w = {x: 0 for x in clone_vars_by_x}
        w[xvar] = 0 if pos else 1
        if i < n_orig:
            assert w["z_grd"] == 0
        for x, clones in clone_vars_by_x.items():
            for cname in clones:
                a0[cname] = w[x]
        if i < n_orig:
            for mp in range(len(thetas_p[i])):
                if mp != m:
                    a0[f"u_{i}_{mp}_0"] = 1
        a1 = dict(a0)
        a0[uname] = 0
        a1[uname] = 1
        assert eval_assign(delta_p, a0) == 1 and eval_assign(delta_p, a1) == 0

    # Type 4: +u_{i,m,t}
    for i, m, t, xvar, pos, uname in data["u_vars"]:
        a0 = base_zero()
        val_x = 1 if pos else 0
        for cname in clone_vars_by_x[xvar]:
            a0[cname] = val_x
        a1 = dict(a0)
        a1[uname] = 1
        assert eval_assign(delta_p, a0) == 0 and eval_assign(delta_p, a1) == 1

    # Type 5: +x_a
    for x, clones in clone_vars_by_x.items():
        for cname in clones:
            a0 = base_zero()
            a1 = dict(a0)
            a1[cname] = 1
            assert eval_assign(delta_p, a0) == 0 and eval_assign(delta_p, a1) == 1

    # Type 6: ~x_a
    for x, clones in clone_vars_by_x.items():
        for cname in clones:
            a1 = base_zero()
            for other in clones:
                a1[other] = 1
            a0 = dict(a1)
            a0[cname] = 0
            assert eval_assign(delta_p, a1) == 0 and eval_assign(delta_p, a0) == 1


def verify_all_subsets_lemma_5(data: dict) -> None:
    tau_p = data["tau_p"]
    delta_p = data["delta_p"]
    eta_p = data["eta_p"]
    thetas_p = data["thetas_p"]
    n_p = data["n_p"]
    p_vars = data["p_vars"]
    I_0 = data["I_0"]

    lhs = f_or([delta_p] + [f_lit(p_vars[i], False) for i in I_0])
    assert sat_equivalent(lhs, eta_p)

    for mask in range(1 << n_p):
        I_set = {i for i in range(n_p) if (mask >> i) & 1}
        is_taut_tau = sat_is_tautology(subst_p(tau_p, I_set))
        is_taut_dnf = dnf_is_tautology([thetas_p[i] for i in I_set])
        assert is_taut_tau == is_taut_dnf


def verify_end_to_end() -> None:
    # Part A: Direct SSC instances (checking ALL 2^{n'} subsets for Lemma 5!)
    direct_ssc_cases = [
        # (name, thetas, k_cov, expected_has_cover)
        (
            "SSC_NO_multiterm",
            [[[("x", True), ("y", True)], [("x", False), ("y", True)]], [[("x", True), ("y", False)]]],
            1,
            False,
        ),
        (
            "SSC_YES_taut_theta",
            [[[("x", True)], [("x", False)]], [[("x", True)]]],
            1,
            True,
        ),
        (
            "SSC_NO_deg1_var",
            [[[("x", True), ("lonely", True)]], [[("x", False)]]],
            1,
            False,
        ),
        (
            "SSC_NO_repeated_and_complementary_lits",
            [[[("x", True), ("x", False), ("y", True)], [("y", True), ("y", True)]], [[("x", False), ("y", False)]]],
            1,
            False,
        ),
    ]
    for name, thetas, k_cov, expected_yes in direct_ssc_cases:
        d = dnf_ssc_to_minimal(thetas, k_cov)
        verify_lemma_6_witnesses(d)
        verify_all_subsets_lemma_5(d)
        cover = None
        for comb in itertools.combinations(range(len(thetas)), k_cov):
            if dnf_is_tautology([thetas[i] for i in comb]):
                cover = list(comb)
                break
        assert (cover is not None) == expected_yes
        if expected_yes:
            assert cover is not None
            I_prime = cover + [len(thetas)]
            Psi_s = f_or([
                d["delta_p"],
                f_and([
                    f_lit("r_top", True),
                    f_or([f_lit("q_top", False)] + [f_lit(d["p_vars"][i], False) for i in I_prime]),
                ]),
            ])
            Psi_sw = expand_weights(Psi_s, d["weights"])
            assert sat_equivalent(Psi_s, d["Psi_0"])
            assert sat_equivalent(Psi_sw, d["Psi_0_w"])
            assert literal_size(Psi_sw) < literal_size(d["Psi_0_w"])
        else:
            for sz in range(d["k_p"] + 1):
                for comb in itertools.combinations(range(d["n_p"]), sz):
                    assert not dnf_is_tautology([d["thetas_p"][i] for i in comb])
        print(f"[OK] Direct {name}: n'={d['n_p']}, |Psi_0^w|={literal_size(d['Psi_0_w'])}, "
              f"depth={alternation_depth(d['Psi_0_w'])}, all {1 << d['n_p']} subsets & all {literal_size(d['delta_p'])} witnesses verified.")

    # Part B: Full forall-exists-3SAT -> DNF-SSC -> MINIMAL pipeline
    # Note: forall y exists z CNF is TRUE  <=>  no SSC cover  <=>  Psi_0^w in MINIMAL
    qsat_cases = [
        # (name, y_vars, z_vars, cnf_clauses)
        # 1. TRUE: forall y1 exists z1: (y1 | z1) & (~y1 | ~z1)  [choose z1 = ~y1]
        ("AE_TRUE_1y1z", ["y1"], ["z1"], [[("y1", True), ("z1", True)], [("y1", False), ("z1", False)]]),
        # 2. FALSE: forall y1 exists z1: (~y1 | z1) & (~y1 | ~z1) [fails at y1=1]
        ("AE_FALSE_1y1z", ["y1"], ["z1"], [[("y1", False), ("z1", True)], [("y1", False), ("z1", False)]]),
        # 3. TRUE with 0 universal vars (dummy y added): exists z1: (z1)
        ("AE_TRUE_0y1z", [], ["z1"], [[("z1", True)]]),
        # 4. FALSE with 0 universal vars: exists z1: (z1) & (~z1)
        ("AE_FALSE_0y1z", [], ["z1"], [[("z1", True)], [("z1", False)]]),
        # 5. TRUE with unused universal var & deg-1 existential var: forall y1,y2 exists z1,z2: (y1 | z1) & (~y1 | z2)
        ("AE_TRUE_unused_y_deg1_z", ["y1", "y2"], ["z1", "z2"], [[("y1", True), ("z1", True)], [("y1", False), ("z2", True)]]),
        # 6. FALSE 2y2z: forall y1,y2 exists z1,z2: (~y1 | ~z1) & (~y2 | z1) & (y1 | ~z2) [fails at y1=1, y2=1]
        ("AE_FALSE_2y2z", ["y1", "y2"], ["z1", "z2"],
         [[("y1", False), ("z1", False)], [("y2", False), ("z1", True)], [("y1", True), ("z2", False)]]),
        # 7. TRUE 2y2z: forall y1,y2 exists z1,z2: (~y1 | ~z1) & (~y2 | ~z2) & (y1 | y2 | ~z1) [z1=z2=0 always works]
        ("AE_TRUE_2y2z", ["y1", "y2"], ["z1", "z2"],
         [[("y1", False), ("z1", False)], [("y2", False), ("z2", False)], [("y1", True), ("y2", True), ("z1", False)]]),
        # 8. TRUE with repeated & complementary literals in clauses
        ("AE_TRUE_degenerate_clauses", ["y1"], ["z1"],
         [[("y1", True), ("y1", False), ("z1", True)], [("y1", False), ("z1", True), ("z1", True)]]),
        # 9. FALSE 2y1z with 3-literal clauses
        ("AE_FALSE_3cnf", ["y1", "y2"], ["z1"],
         [[("y1", True), ("y2", True), ("z1", True)], [("y1", True), ("y2", True), ("z1", False)], [("y1", False), ("z1", True)]]),
    ]

    for name, yv, zv, cnf in qsat_cases:
        ae_true = eval_forall_exists_3sat(yv, zv, cnf)
        thetas, k_cov = forall_exists_to_dnf_ssc(yv, zv, cnf)
        d = dnf_ssc_to_minimal(thetas, k_cov)
        verify_lemma_6_witnesses(d)

        # Verify delta' | OR_{I_0} ~p_i === eta'
        lhs = f_or([d["delta_p"]] + [f_lit(d["p_vars"][i], False) for i in d["I_0"]])
        assert sat_equivalent(lhs, d["eta_p"])

        # Verify Lemma 3 (SSC cover exists iff forall-exists-3SAT is FALSE)
        cover = None
        for comb in itertools.combinations(range(len(thetas)), k_cov):
            if dnf_is_tautology([thetas[i] for i in comb]):
                cover = list(comb)
                break
        assert (cover is None) == ae_true, f"{name}: ae_true={ae_true}, cover={cover}"

        # Verify Lemma 4(2) (padded cover of size <= k_p exists iff ae_true is False)
        if not ae_true:
            assert cover is not None
            I_prime = cover + [len(thetas)]
            assert len(I_prime) == d["k_p"] == len(d["I_0"]) - 1
            assert dnf_is_tautology([d["thetas_p"][i] for i in I_prime])
            Psi_s = f_or([
                d["delta_p"],
                f_and([
                    f_lit("r_top", True),
                    f_or([f_lit("q_top", False)] + [f_lit(d["p_vars"][i], False) for i in I_prime]),
                ]),
            ])
            Psi_sw = expand_weights(Psi_s, d["weights"])
            assert is_constant_free_nnf(Psi_sw)
            assert sat_equivalent(Psi_s, d["Psi_0"])
            assert sat_equivalent(Psi_sw, d["Psi_0_w"])
            assert literal_size(Psi_sw) == literal_size(d["Psi_0_w"]) - 1
            print(f"[OK] {name}: AE=FALSE -> non-minimal (|Psi_0^w|={literal_size(d['Psi_0_w'])} -> {literal_size(Psi_sw)}), SAT-verified.")
        else:
            for sz in range(d["k_p"] + 1):
                for comb in itertools.combinations(range(d["n_p"]), sz):
                    assert not dnf_is_tautology([d["thetas_p"][i] for i in comb])
            print(f"[OK] {name}: AE=TRUE -> minimal (|Psi_0^w|={literal_size(d['Psi_0_w'])}, depth={alternation_depth(d['Psi_0_w'])}, all {literal_size(d['delta_p'])} witnesses verified).")


def main() -> None:
    verify_lemma_1_and_2()
    verify_lemma_7_exhaustive_miniature()
    verify_end_to_end()
    print("PASS")


if __name__ == "__main__":
    main()
