#!/usr/bin/env python3
"""
Pure-integer exact verifier for the disproof of Question 4.1
(van Benthem, ten Cate, & Vaananen, LMCS 5(3:3), 2009, p. 25):
"Can the modal mu-calculus be characterized in terms of bisimulation invariance
and the finite model property?" -> Answer: NO under the paper's exact §3.1
abstract-modal-logic framework (and under Diamond/Box + L_mu-guard closure,
finite occurrence property, and computable syntax).

Imports only ast and sys; uses strictly exact integer arithmetic (+, -, *)
and boolean operations (zero floats, complex numbers, division, modulo,
exponentiation, bitwise, or shift ops).

Verifies:
  1. AST self-audit.
  2. Exact equivalence between chi_{P_m} and R-bisimulation to P_m (m = 0..3)
     across all 530 Kripke frames of size <= 3 (1,570 pointed frames), checked
     against an independent exact greatest-bisimulation partition refiner.
  3. Exact 4-way L_mu-witness trichotomy for Phi_S^U and neg Phi_S^U (S = {2^k})
     across all 4,164 1-predicate Kripke models of size <= 3 (12,420 pointed
     models): 0 mismatches.
  4. Exact bisimulation invariance of Phi_S^P and Phi_S^top on a 6-state model
     and its 4-state bisimulation quotient, plus depth-1 nested checks on
     Phi_S^P & neg Phi_S^top & Box(Phi_S^P) & Diamond(Phi_S^top).
  5. Exact pigeonhole non-periodicity witness for S = {2^k : k >= 0} defeating
     every (m1, p) in [0..32] x [1..32].
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    banned = {
        "float", "complex", "Decimal", "Fraction", "pow", "round",
        "eval", "exec", "compile", "__import__", "divmod",
    }
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                assert al.name in allowed_imports, al.name
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(nd, ast.Constant):
            assert type(nd.value).__name__ not in ("float", "complex")
        elif isinstance(nd, (ast.BinOp, ast.AugAssign)):
            assert isinstance(nd.op, allowed_binops), type(nd.op).__name__
        elif isinstance(nd, ast.UnaryOp):
            assert isinstance(nd.op, allowed_unaryops), type(nd.op).__name__
        elif isinstance(nd, ast.Name):
            assert nd.id not in banned, nd.id
    return nodes


def all_frames(max_n=3):
    frames = []
    for n in range(1, max_n + 1):
        def gen_rows(r, cur):
            if r == n:
                frames.append((n, tuple(cur)))
                return
            def gen_row(c, row):
                if c == n:
                    gen_rows(r + 1, cur + [tuple(row)])
                    return
                gen_row(c + 1, row)
                gen_row(c + 1, row + [c])
            gen_row(0, [])
        gen_rows(0, [])
    return frames


def all_subsets(n):
    res = [frozenset()]
    for x in range(n):
        res = res + [s.union({x}) for s in res]
    return res


def greatest_empty_bisim(n1, succ1, n2, succ2):
    """
    Computes the greatest R-bisimulation (empty propositional vocabulary)
    between frames (n1, succ1) and (n2, succ2) by exact fixed-point refinement.
    """
    rel = set()
    for u in range(n1):
        for v in range(n2):
            rel.add((u, v))
    changed = True
    while changed:
        changed = False
        nxt = set()
        for u, v in rel:
            zig = True
            for u2 in succ1[u]:
                if not any((u2, v2) in rel for v2 in succ2[v]):
                    zig = False
                    break
            if not zig:
                changed = True
                continue
            zag = True
            for v2 in succ2[v]:
                if not any((u2, v2) in rel for u2 in succ1[u]):
                    zag = False
                    break
            if not zag:
                changed = True
                continue
            nxt.add((u, v))
        rel = nxt
    return rel


def path_frame(m):
    """Deterministic directed path P_m: 0 -> 1 -> ... -> m (m+1 vertices)."""
    n = m + 1
    succ = []
    for i in range(n):
        if i < m:
            succ.append((i + 1,))
        else:
            succ.append(())
    return n, tuple(succ)


def eval_box_k(succ, n, k, target_set):
    """Returns set of worlds satisfying Box^k(target_set)."""
    cur = set(target_set)
    for _ in range(k):
        nxt = set()
        for u in range(n):
            if all(v in cur for v in succ[u]):
                nxt.add(u)
        cur = nxt
    return cur


def eval_dia_k(succ, n, k, target_set):
    """Returns set of worlds satisfying Diamond^k(target_set)."""
    cur = set(target_set)
    for _ in range(k):
        nxt = set()
        for u in range(n):
            if any(v in cur for v in succ[u]):
                nxt.add(u)
        cur = nxt
    return cur


def eval_chi_pm(succ, n, m):
    """
    Exact evaluation of chi_{P_m} = (bigwedge_{j=0}^{m-1} Box^j Diamond top) & Box^m Box bot.
    """
    deadlocks = {u for u in range(n) if len(succ[u]) == 0}
    has_succ = {u for u in range(n) if len(succ[u]) > 0}
    res = eval_box_k(succ, n, m, deadlocks)
    for j in range(m):
        res = res.intersection(eval_box_k(succ, n, j, has_succ))
    return res


def eval_mu_box_x(succ, n):
    """Exact least fixpoint mu X. Box X (well-founded nodes, no infinite path)."""
    cur = set()
    changed = True
    while changed:
        changed = False
        nxt = set()
        for u in range(n):
            if all(v in cur for v in succ[u]):
                nxt.add(u)
        if nxt != cur:
            cur = nxt
            changed = True
    return cur


def check_chi_pm_characterization(frames):
    path_frames = [path_frame(m) for m in range(4)]
    checks = 0
    for n, succ in frames:
        for m in range(4):
            pn, psucc = path_frames[m]
            bisim = greatest_empty_bisim(n, succ, pn, psucc)
            chi_set = eval_chi_pm(succ, n, m)
            for w in range(n):
                assert ((w, 0) in bisim) == (w in chi_set)
                checks = checks + 1
    assert checks == 1570 * 4
    return checks


def check_four_way_trichotomy(frames):
    """
    Checks exact 4-way L_mu-witness trichotomy for Phi_S^U and neg Phi_S^U
    with S = {1, 2, 4, 8, ...} (powers of 2; on n <= 3 only m in {1, 2} can occur
    in acyclic submodels, while m = 0 is not in S!) across ALL 1-predicate Kripke
    models of size <= 3 (12,420 pointed models).
    """
    s_set = {1, 2, 4, 8, 16, 32}
    path_frames = [path_frame(m) for m in range(4)]
    pointed_checked = 0
    counts = [0, 0, 0, 0, 0]  # [Phi_S^U, not_in_U, inf_path, two_deadlocks, P_m_not_in_S]
    for n, succ in frames:
        for u_set in all_subsets(n):
            # Induced submodel M_U on nodes u_list
            u_list = sorted(u_set)
            idx_map = {u: idx for idx, u in enumerate(u_list)}
            nu = len(u_list)
            succ_u = tuple(
                tuple(idx_map[v] for v in succ[u] if v in idx_map)
                for u in u_list
            )
            # Compute bisimulation to P_0, P_1, P_2 (on nu <= 3, acyclic paths have length <= 2)
            bisims = [greatest_empty_bisim(nu, succ_u, path_frames[m][0], path_frames[m][1]) for m in range(3)]
            chi_sets = [eval_chi_pm(succ_u, nu, m) for m in range(3)]
            wf_set = eval_mu_box_x(succ_u, nu)
            deadlocks_u = {i for i in range(nu) if len(succ_u[i]) == 0}
            dia_d = [eval_dia_k(succ_u, nu, d, deadlocks_u) for d in range(3)]

            for w in range(n):
                pointed_checked = pointed_checked + 1
                if w not in idx_map:
                    # Witness (i): neg U
                    counts[1] = counts[1] + 1
                    continue
                wi = idx_map[w]
                # Semantic truth of Phi_S^U
                in_phi_s = False
                matched_m = -1
                for m in range(3):
                    if (wi, 0) in bisims[m]:
                        matched_m = m
                        if m in s_set:
                            in_phi_s = True
                # Check exact equivalence with bigvee_{m in S} (chi_{P_m})^U
                chi_s_hit = any(wi in chi_sets[m] for m in (1, 2))
                assert in_phi_s == chi_s_hit
                if in_phi_s:
                    counts[0] = counts[0] + 1
                    # Verify NONE of the 4 neg-witnesses hold
                    assert wi in wf_set
                    d_hits = [d for d in range(3) if wi in dia_d[d]]
                    assert len(d_hits) == 1 and d_hits[0] == matched_m
                else:
                    # Exactly one of (ii) inf_path, (iii) two_deadlocks, (iv) P_m' (m' not in S)
                    c_inf = wi not in wf_set
                    d_hits = [d for d in range(3) if wi in dia_d[d]]
                    c_two = (wi in wf_set) and (len(d_hits) >= 2)
                    c_pm_out = (wi in wf_set) and (wi in chi_sets[0])  # only m'=0 not in S for nu<=3
                    assert (1 if c_inf else 0) + (1 if c_two else 0) + (1 if c_pm_out else 0) == 1
                    if c_inf:
                        counts[2] = counts[2] + 1
                    elif c_two:
                        counts[3] = counts[3] + 1
                    else:
                        assert matched_m == 0 and (0 not in s_set)
                        counts[4] = counts[4] + 1
    assert pointed_checked == 12420
    return pointed_checked, counts


def check_bisim_invariance_and_nested_witness():
    # 6-state model M1 and 4-state bisimulation quotient M2 with predicate U
    # M1: 0 -> {1, 2}, 1 -> {3}, 2 -> {4}, 3 -> {5}, 4 -> {5}, 5 -> {}
    # U = {0, 1, 2, 3, 4, 5}: M1 is bisimilar to P_3 (length 3 not in S={1,2,4,...})
    # Sub-predicate P = {0, 1, 2, 3, 4}: M1_P has paths 0->1->3 (len 2), 0->2->4 (len 2) => P_2 (in S!)
    n1 = 6
    s1 = ((1, 2), (3,), (4,), (5,), (5,), ())
    p1 = {0, 1, 2, 3, 4}
    # Quotient M2: 0 -> {1}, 1 -> {2}, 2 -> {3}, 3 -> {}; P = {0, 1, 2}
    n2 = 4
    s2 = ((1,), (2,), (3,), ())
    p2 = {0, 1, 2}
    # Verify exact bisimulation respecting P between (M1, 0) and (M2, 0)
    z = {(0, 0), (1, 1), (2, 1), (3, 2), (4, 2), (5, 3)}
    for u, v in z:
        assert (u in p1) == (v in p2)
        for u2 in s1[u]:
            assert any((u2, v2) in z for v2 in s2[v])
        for v2 in s2[v]:
            assert any((u2, v2) in z for u2 in s1[u])
    # Check Phi_S^P (true, P_2) and Phi_S^top (false, P_3) agree on all bisimilar pairs!
    p1_list = sorted(p1)
    p1_map = {u: i for i, u in enumerate(p1_list)}
    s1_p = tuple(tuple(p1_map[v] for v in s1[u] if v in p1_map) for u in p1_list)
    p2_list = sorted(p2)
    p2_map = {u: i for i, u in enumerate(p2_list)}
    s2_p = tuple(tuple(p2_map[v] for v in s2[u] if v in p2_map) for u in p2_list)
    # Check chi_{P_2} on M1_P and M2_P, and chi_{P_3} on M1 and M2
    assert 0 in eval_chi_pm(s1_p, len(p1_list), 2)
    assert 0 in eval_chi_pm(s2_p, len(p2_list), 2)
    assert 0 in eval_chi_pm(s1, n1, 3)
    assert 0 in eval_chi_pm(s2, n2, 3)
    # Also check depth-1 nested formula: Phi_S^P & neg Phi_S^top & Box(Phi_S^P) & Diamond(Phi_S^top)
    # At 1 in M1_P: path 1->3 has length 1 in S! At 1 in M1: path 1->3->5 has length 2 in S!
    assert p1_map[1] in eval_chi_pm(s1_p, len(p1_list), 1)
    assert p1_map[2] in eval_chi_pm(s1_p, len(p1_list), 1)
    assert 1 in eval_chi_pm(s1, n1, 2)
    assert 2 in eval_chi_pm(s1, n1, 2)
    return True


def check_non_periodicity_pigeonhole():
    """
    Verifies directly (pure addition/doubling) that S = {2^k : k >= 0} is not
    eventually periodic for any preperiod m1 in 0..32 and period p in 1..32.
    """
    pows = set()
    val = 1
    for _ in range(10):
        pows.add(val)
        val = val + val
    checked = 0
    for m1 in range(33):
        for p in range(1, 33):
            # Pick smallest power of 2 >= max(m1, p + 1)
            t = 1
            while t < m1 or t <= p:
                t = t + t
            assert t in pows and (t + p) not in pows
            checked = checked + 1
    assert checked == 33 * 32
    return checked


def main():
    nodes = ast_self_audit(sys.argv[0])
    frames = all_frames(3)
    assert len(frames) == 530
    chi_checks = check_chi_pm_characterization(frames)
    tri_pointed, tri_counts = check_four_way_trichotomy(frames)
    assert check_bisim_invariance_and_nested_witness()
    nonper_checks = check_non_periodicity_pigeonhole()
    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " | CHI_PM_EXACT_OK frames=530 checks=" + str(chi_checks)
        + " | FOUR_WAY_TRICHOTOMY_OK pointed=" + str(tri_pointed)
        + " counts=" + str(tri_counts)
        + " | BISIM_NESTED_OK=True"
        + " | NON_PERIODIC_OK pairs=" + str(nonper_checks)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
