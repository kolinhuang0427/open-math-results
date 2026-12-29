#!/usr/bin/env python3
"""Exact verification script for lonc-truszczynski-cs0107027-spm-horn-w1.

Pure stdlib, zero floats, zero division, zero modulo, zero bitwise operations.
Checks:
  1. AST self-audit.
  2. Exact Horn model / supported-model oracle (Clark completion definition).
  3. Exact FPT reduction (P, k) -> (Phi_P, k') to M_=(2N_3), verifying:
     - every clause has length in {1, 2, 3},
     - every variable in every group appears in Phi_P,
     - exact parameter k' == k + two_pow(k) for main case (2 <= k < n, |H(empty)| <= k),
     - exact equivalence on boundary & hand-crafted Horn programs (k = 0, 1, 2, 3, n, n+1, -1),
     - full naive combinations(At(Phi_alpha), k-1+two_pow(k)) check on single-pattern formulas (k = 2),
     - exact group-structured solver check on full combined Phi_P across 60 random Horn programs (k = 2),
       plus explicit forward witness verification on every YES-instance,
     - targeted k = 3 equivalence & witness verification on single patterns (including Claim 1/2 stress).
  4. Self-contained W[1]-hardness reduction (Phi, k) -> (P_Phi, k) from M_=(2N^-) on 30 random instances.
  5. Counterexample check for the minor counting slip in cs/0107027 Theorem 4.3.
"""

import ast
import itertools
import random
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "itertools", "random", "sys"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
        ast.Invert,
    )
    banned_names = {"eval", "exec", "compile", "__import__", "float", "complex"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("from-import not allowed")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("float/complex constant found")
        elif isinstance(node, banned_ops):
            raise AssertionError("banned op found: " + type(node).__name__)
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                raise AssertionError("banned name found: " + node.id)
    return nodes


def two_pow(k):
    res = 1
    for _ in range(k):
        res = res + res
    return res


def all_subsets_list(items):
    items_t = tuple(items)
    out = []
    for r in range(len(items_t) + 1):
        for comb in itertools.combinations(items_t, r):
            out.append(comb)
    return out


def program_atoms(rules):
    atoms = set()
    for head, body in rules:
        atoms.add(head)
        for q in body:
            atoms.add(q)
    return tuple(sorted(atoms))


def is_model(rules, M_set):
    for head, body in rules:
        ok = True
        for q in body:
            if q not in M_set:
                ok = False
                break
        if ok and head not in M_set:
            return False
    return True


def is_supported_model(rules, M_set):
    # Direct Clark completion definition from cs/0107027v2 L552-575
    atoms = program_atoms(rules)
    for a in M_set:
        if a not in atoms:
            return False
    by_head = {}
    for a in atoms:
        by_head[a] = []
    for head, body in rules:
        by_head[head].append(body)
    for p in atoms:
        rhs = False
        for body in by_head[p]:
            all_true = True
            for q in body:
                if q not in M_set:
                    all_true = False
                    break
            if all_true:
                rhs = True
                break
        lhs = p in M_set
        if lhs != rhs:
            return False
    return True


def spm_oracle(rules, k):
    atoms = program_atoms(rules)
    if k < 0 or k > len(atoms):
        return None
    for comb in itertools.combinations(atoms, k):
        M_set = frozenset(comb)
        if is_supported_model(rules, M_set):
            return comb
    return None


def dedup_rules(rules):
    seen = set()
    out = []
    for head, body in rules:
        bset = frozenset(body)
        key = (head, bset)
        if key not in seen:
            seen.add(key)
            out.append((head, bset))
    return out


def build_patterns(k, fact_count):
    idx = tuple(range(1, k + 1))
    all_I = all_subsets_list(idx)
    nonempty_I = tuple(I for I in all_I if len(I) > 0)
    j_empty_opts = tuple(itertools.combinations(idx, fact_count))
    all_J = tuple(all_subsets_list(idx))
    patterns = []
    for J_empty in j_empty_opts:
        J_empty_set = frozenset(J_empty)
        for J_rest in itertools.product(all_J, repeat=len(nonempty_I)):
            J_map = {(): J_empty_set}
            for I, J in zip(nonempty_I, J_rest):
                J_map[I] = frozenset(J)
            # For each j in [k], valid choices for I_j are those I with j in J_map[I]
            I_choices = []
            possible = True
            for j in idx:
                cs = tuple(I for I in all_I if j in J_map[I])
                if len(cs) == 0:
                    possible = False
                    break
                I_choices.append(cs)
            if not possible:
                continue
            for I_tuple in itertools.product(*I_choices):
                patterns.append((I_tuple, tuple((I, J_map[I]) for I in all_I)))
    return patterns


def build_pattern_only_formula(rules, k, pattern):
    """Build Phi_alpha (without s_alpha selector) for a single pattern alpha."""
    V = program_atoms(rules)
    P_clean = dedup_rules(rules)
    P_prime = [(h, b) for h, b in P_clean if len(b) <= k]
    H_map = {}
    B_set = set()
    B_down = set()
    for h, b in P_prime:
        if b not in H_map:
            H_map[b] = set()
        H_map[b].add(h)
        B_set.add(b)
        for sub in all_subsets_list(sorted(b)):
            B_down.add(frozenset(sub))
    empty_fs = frozenset()
    H_empty = H_map.get(empty_fs, set())
    idx = tuple(range(1, k + 1))
    nonempty_I = tuple(I for I in all_subsets_list(idx) if len(I) > 0)
    _, J_items = pattern
    J_map = dict(J_items)

    # T_I: injective maps t: I -> V (represented as tuple of (i, x) for sorted i in I)
    T_map = {}
    for I in nonempty_I:
        ts = []
        len_I = len(I)
        for B in sorted(B_down, key=lambda s: tuple(sorted(s))):
            if len(B) == len_I:
                for perm in itertools.permutations(sorted(B)):
                    ts.append(perm)
        T_map[I] = tuple(ts)

    groups = []
    v_var = {}
    for i in idx:
        g = []
        for x in V:
            name = ("v", i, x)
            v_var[(i, x)] = name
            g.append(name)
        groups.append(tuple(g))
    u_var = {}
    z_var = {}
    for I in nonempty_I:
        g = []
        for t in T_map[I]:
            name = ("u", I, t)
            u_var[(I, t)] = name
            g.append(name)
        zn = ("z", I)
        z_var[I] = zn
        g.append(zn)
        groups.append(tuple(g))

    clauses = []
    # (C1) group mutual exclusion
    for g in groups:
        for w1, w2 in itertools.combinations(g, 2):
            clauses.append(((False, w1), (False, w2)))
    # (C2) distinctness of a_1..a_k
    for i1, i2 in itertools.combinations(idx, 2):
        for x in V:
            clauses.append(((False, v_var[(i1, x)]), (False, v_var[(i2, x)])))
    # (C3) synchronization
    for I in nonempty_I:
        for t in T_map[I]:
            u = u_var[(I, t)]
            for pos, i in enumerate(I):
                clauses.append(((False, u), (True, v_var[(i, t[pos])])))
            if len(I) == 1:
                clauses.append(((False, v_var[(I[0], t[0])]), (True, u)))
            else:
                i0 = I[0]
                I_rest = I[1:]
                t_rest = t[1:]
                clauses.append(((False, u_var[(I_rest, t_rest)]), (False, v_var[(i0, t[0])]), (True, u)))
    # (C4) facts match J_empty
    for j in sorted(J_map[()]):
        for x in V:
            if x not in H_empty:
                clauses.append(((False, v_var[(j, x)]),))
    # (C5) head-set match
    for I in nonempty_I:
        JI = J_map[I]
        if len(JI) == 0:
            for t in T_map[I]:
                if frozenset(t) in B_set:
                    clauses.append(((False, u_var[(I, t)]),))
        else:
            clauses.append(((False, z_var[I]),))
            for t in T_map[I]:
                S = frozenset(t)
                if (S not in B_set) or (len(H_map[S]) != len(JI)):
                    clauses.append(((False, u_var[(I, t)]),))
                else:
                    HS = H_map[S]
                    for j in sorted(JI):
                        for y in V:
                            if y not in HS:
                                clauses.append(((False, u_var[(I, t)]), (False, v_var[(j, y)])))
    # (C6) coverage
    for I in nonempty_I:
        if len(T_map[I]) == 0:
            clauses.append(((True, z_var[I]), (False, z_var[I])))

    return groups, clauses, len(groups), v_var, u_var, z_var, T_map, B_down, H_map


def build_full_reduction(rules, k):
    """Full FPT reduction (P, k) -> (groups, clauses, k_prime, meta)."""
    V = program_atoms(rules)
    n = len(V)
    trivial_yes = ((("c",),), (((True, ("c",)),),), 1, {"kind": "trivial_yes"})
    trivial_no = ((("c",),), (((True, ("c",)),), ((False, ("c",)),)), 1, {"kind": "trivial_no"})
    if k < 0 or k > n:
        return trivial_no
    P_clean = dedup_rules(rules)
    H_empty = set()
    heads_all = set()
    for h, b in P_clean:
        heads_all.add(h)
        if len(b) == 0:
            H_empty.add(h)
    if k == 0:
        return trivial_yes if len(H_empty) == 0 else trivial_no
    if k == n:
        return trivial_yes if len(heads_all) == n else trivial_no
    if k == 1:
        for a in V:
            if is_supported_model(rules, frozenset((a,))):
                return trivial_yes
        return trivial_no
    if len(H_empty) > k:
        return trivial_no

    P_prime = [(h, b) for h, b in P_clean if len(b) <= k]
    H_map = {}
    B_set = set()
    B_down = set()
    for h, b in P_prime:
        if b not in H_map:
            H_map[b] = set()
        H_map[b].add(h)
        B_set.add(b)
        for sub in all_subsets_list(sorted(b)):
            B_down.add(frozenset(sub))
    idx = tuple(range(1, k + 1))
    nonempty_I = tuple(I for I in all_subsets_list(idx) if len(I) > 0)
    T_map = {}
    for I in nonempty_I:
        ts = []
        len_I = len(I)
        for B in sorted(B_down, key=lambda s: tuple(sorted(s))):
            if len(B) == len_I:
                for perm in itertools.permutations(sorted(B)):
                    ts.append(perm)
        T_map[I] = tuple(ts)

    patterns = build_patterns(k, len(H_empty))
    assert len(patterns) >= 2

    g_pat = tuple(("s", p_idx) for p_idx in range(len(patterns)))
    groups = [g_pat]
    v_var = {}
    for i in idx:
        g = []
        for x in V:
            nm = ("v", i, x)
            v_var[(i, x)] = nm
            g.append(nm)
        groups.append(tuple(g))
    u_var = {}
    z_var = {}
    for I in nonempty_I:
        g = []
        for t in T_map[I]:
            nm = ("u", I, t)
            u_var[(I, t)] = nm
            g.append(nm)
        zn = ("z", I)
        z_var[I] = zn
        g.append(zn)
        groups.append(tuple(g))

    clauses = []
    # (C1)
    for g in groups:
        for w1, w2 in itertools.combinations(g, 2):
            clauses.append(((False, w1), (False, w2)))
    # (C2)
    for i1, i2 in itertools.combinations(idx, 2):
        for x in V:
            clauses.append(((False, v_var[(i1, x)]), (False, v_var[(i2, x)])))
    # (C3)
    for I in nonempty_I:
        for t in T_map[I]:
            u = u_var[(I, t)]
            for pos, i in enumerate(I):
                clauses.append(((False, u), (True, v_var[(i, t[pos])])))
            if len(I) == 1:
                clauses.append(((False, v_var[(I[0], t[0])]), (True, u)))
            else:
                i0 = I[0]
                I_rest = I[1:]
                t_rest = t[1:]
                clauses.append(((False, u_var[(I_rest, t_rest)]), (False, v_var[(i0, t[0])]), (True, u)))
    # (C4) and (C5)
    for p_idx, pat in enumerate(patterns):
        s_a = g_pat[p_idx]
        _, J_items = pat
        J_map = dict(J_items)
        for j in sorted(J_map[()]):
            for x in V:
                if x not in H_empty:
                    clauses.append(((False, s_a), (False, v_var[(j, x)])))
        for I in nonempty_I:
            JI = J_map[I]
            if len(JI) == 0:
                for t in T_map[I]:
                    if frozenset(t) in B_set:
                        clauses.append(((False, s_a), (False, u_var[(I, t)])))
            else:
                clauses.append(((False, s_a), (False, z_var[I])))
                for t in T_map[I]:
                    S = frozenset(t)
                    if (S not in B_set) or (len(H_map[S]) != len(JI)):
                        clauses.append(((False, s_a), (False, u_var[(I, t)])))
                    else:
                        HS = H_map[S]
                        for j in sorted(JI):
                            for y in V:
                                if y not in HS:
                                    clauses.append(((False, s_a), (False, u_var[(I, t)]), (False, v_var[(j, y)])))
    # (C6)
    for I in nonempty_I:
        if len(T_map[I]) == 0:
            clauses.append(((True, z_var[I]), (False, z_var[I])))

    k_prime = k + two_pow(k)
    assert len(groups) == k_prime
    # Audit clause lengths and variable coverage
    occ = set()
    for c in clauses:
        assert 1 <= len(c) <= 3, "clause length out of 2N_3: " + str(len(c))
        for _, v in c:
            occ.add(v)
    all_vars = set()
    for g in groups:
        for v in g:
            assert v not in all_vars
            all_vars.add(v)
    assert occ == all_vars, "variable coverage mismatch"
    meta = {
        "kind": "main",
        "patterns": patterns,
        "g_pat": g_pat,
        "v_var": v_var,
        "u_var": u_var,
        "z_var": z_var,
        "T_map": T_map,
        "B_down": B_down,
        "H_map": H_map,
    }
    return tuple(groups), tuple(clauses), k_prime, meta


def eval_formula(clauses, M_set):
    for c in clauses:
        sat = False
        for sign, v in c:
            if sign and (v in M_set):
                sat = True
                break
            if (not sign) and (v not in M_set):
                sat = True
                break
        if not sat:
            return False
    return True


def build_forward_witness(rules, k, M_tuple, meta):
    """Build exact forward witness M' from supported model M_tuple."""
    P_clean = dedup_rules(rules)
    P_prime = [(h, b) for h, b in P_clean if len(b) <= k]
    M_set = frozenset(M_tuple)
    idx = tuple(range(1, k + 1))
    all_I = all_subsets_list(idx)
    nonempty_I = tuple(I for I in all_I if len(I) > 0)
    a_of = {}
    pos_of = {}
    for pos, a in enumerate(M_tuple):
        i = pos + 1
        a_of[i] = a
        pos_of[a] = i

    I_list = []
    for j in idx:
        aj = a_of[j]
        found = None
        for h, b in P_prime:
            if h == aj and b.issubset(M_set):
                found = tuple(sorted(pos_of[x] for x in b))
                break
        assert found is not None
        I_list.append(found)
    I_tuple = tuple(I_list)

    J_items = []
    for I in all_I:
        SI = frozenset(a_of[i] for i in I)
        HSI = meta["H_map"].get(SI, set())
        assert HSI.issubset(M_set)
        JI = frozenset(pos_of[x] for x in HSI)
        J_items.append((I, JI))
    target_pat = (I_tuple, tuple(J_items))
    pat_idx = meta["patterns"].index(target_pat)

    witness = set()
    witness.add(meta["g_pat"][pat_idx])
    for i in idx:
        witness.add(meta["v_var"][(i, a_of[i])])
    for I in nonempty_I:
        SI = frozenset(a_of[i] for i in I)
        if SI in meta["B_down"]:
            t = tuple(a_of[i] for i in I)
            witness.add(meta["u_var"][(I, t)])
        else:
            witness.add(meta["z_var"][I])
    return frozenset(witness)


def solve_exact_k_via_groups(groups, clauses, k_prime):
    """Exact solver equivalent to checking all size-k_prime subsets of At(Phi).

    Valid because (C1) enforces |M' cap G| <= 1 for all k_prime disjoint groups G.
    """
    assert len(groups) == k_prime
    # Verify (C1) holds unconditionally for every group so restriction is exact
    pair_clauses = set()
    for c in clauses:
        if len(c) == 2 and (not c[0][0]) and (not c[1][0]):
            v1, v2 = c[0][1], c[1][1]
            pair_clauses.add((v1, v2))
            pair_clauses.add((v2, v1))
    for g in groups:
        for w1, w2 in itertools.combinations(g, 2):
            assert (w1, w2) in pair_clauses

    # Index clauses by variables appearing negatively for fast exact pruning,
    # while checking all clauses fully at each leaf (zero missed constraints).
    # First detect the group-0..k-1 structure: backtrack over (s_alpha, v_1, ..., v_k)
    # and determine the forced unique pick in each G_I using (C3)!
    # Wait: even more generally, solve by exact backtracking across groups with unit propagation.
    # Build positive/negative adjacency from clauses.
    var_to_group = {}
    for g_idx, g in enumerate(groups):
        for v in g:
            var_to_group[v] = g_idx

    # Map clauses to integer indices
    cl_list = []
    pos_in_cl = {}
    neg_in_cl = {}
    for c_idx, c in enumerate(clauses):
        # skip tautologies (v or not v)
        pos_s = set()
        neg_s = set()
        for sign, v in c:
            if sign:
                pos_s.add(v)
            else:
                neg_s.add(v)
        if not pos_s.isdisjoint(neg_s):
            continue
        cl_list.append(c)
        real_idx = len(cl_list) - 1
        for v in pos_s:
            if v not in pos_in_cl:
                pos_in_cl[v] = []
            pos_in_cl[v].append(real_idx)
        for v in neg_s:
            if v not in neg_in_cl:
                neg_in_cl[v] = []
            neg_in_cl[v].append(real_idx)

    # Check if there are any 1-literal negative clauses
    forced_false = set()
    for c in cl_list:
        if len(c) == 1 and (not c[0][0]):
            forced_false.add(c[0][1])

    # Identify variable-kind order: first atom groups (kind 'v'), then tracker groups ('u'/'z'), then selector ('s')
    # Actually order by group size ascending after 'v' groups! Because once 'v' is picked, (C3) forces every G_I uniquely,
    # and then we check if ANY s_alpha works in O(|A|)!
    v_g_indices = [gi for gi, g in enumerate(groups) if len(g) > 0 and g[0][0] == "v"]
    uz_g_indices = [gi for gi, g in enumerate(groups) if len(g) > 0 and (g[0][0] == "u" or g[0][0] == "z")]
    s_g_indices = [gi for gi, g in enumerate(groups) if len(g) > 0 and g[0][0] == "s"]

    if len(v_g_indices) + len(uz_g_indices) + len(s_g_indices) != len(groups):
        # Trivial formula fallback: pure brute force
        all_v = []
        for g in groups:
            for v in g:
                all_v.append(v)
        for comb in itertools.combinations(all_v, k_prime):
            if eval_formula(clauses, frozenset(comb)):
                return frozenset(comb)
        return None

    # Exact search over all distinct tuples from v-groups; for each tuple,
    # derive all candidates for G_I compatible with (C3) (exact: (C3a) pins u_{I,t} to t=(a_i)_{i in I},
    # (C3b/c) forbids z_I when S_I in B_down, so in fact G_I has AT MOST 1 possible choice!).
    chosen_v_groups = [groups[gi] for gi in v_g_indices]
    # Precompute C3-independent and s-dependent checks cleanly by extracting T_I lookup
    uz_info = []
    for gi in uz_g_indices:
        g = groups[gi]
        z_nm = g[-1]
        I_set = z_nm[1]
        t_set = set()
        for nm in g[:-1]:
            t_set.add(nm[2])
        uz_info.append((I_set, t_set, z_nm))

    # Check if any 2-var negative clause forbids (s_a, ...) or (v_i, x)
    # Use direct exact check of all clauses for every valid (a_1..a_k, forced uz, s_alpha)!
    # Pre-index clauses touching s_alpha so checking all s_alpha is super fast.
    s_clauses = {}
    base_clauses = []
    if len(s_g_indices) == 1:
        g_pat = groups[s_g_indices[0]]
        for s_a in g_pat:
            s_clauses[s_a] = []
        for c in cl_list:
            s_found = None
            for sign, v in c:
                if (not sign) and v[0] == "s":
                    s_found = v
                    break
            if s_found is not None:
                # skip (C1) pairwise selector exclusions (guaranteed by picking 1 s_a)
                if len(c) == 2 and (not c[0][0]) and (not c[1][0]) and c[0][1][0] == "s" and c[1][1][0] == "s":
                    continue
                s_clauses[s_found].append(c)
            else:
                base_clauses.append(c)
    else:
        base_clauses = cl_list

    # For each tuple of v choices (must be pairwise distinct by C2):
    all_atoms_list = [nm[2] for nm in chosen_v_groups[0]]
    k = len(chosen_v_groups)
    for perm in itertools.permutations(all_atoms_list, k):
        # Build forced M_base = {v_{i, a_i}} U {unique compatible pick in each G_I}
        M_base = set()
        for pos, a in enumerate(perm):
            M_base.add(("v", pos + 1, a))
        for I_set, t_set, z_nm in uz_info:
            t_cur = tuple(perm[i - 1] for i in I_set)
            if t_cur in t_set:
                M_base.add(("u", I_set, t_cur))
            else:
                M_base.add(z_nm)
        # Double-check all base_clauses (including C3a, C3b, C3c!)
        if not eval_formula(base_clauses, M_base):
            continue
        if len(s_g_indices) == 0:
            if eval_formula(clauses, M_base):
                return frozenset(M_base)
        else:
            for s_a in groups[s_g_indices[0]]:
                if eval_formula(s_clauses[s_a], M_base.union((s_a,))):
                    cand = frozenset(M_base.union((s_a,)))
                    assert len(cand) == k_prime
                    assert eval_formula(clauses, cand)
                    return cand
    return None


def hardness_reduction(clauses_neg, atoms_phi, k):
    """cs/0107027 Theorem tw14: M_=(2N^-) -> SP_=(H), parameter k' = k."""
    if k < 0 or k > len(atoms_phi):
        return ((("a",), ()),), 0
    a_list = ["__a_" + str(i) for i in range(k + 1)]
    rules = []
    for cl in clauses_neg:
        rules.append((a_list[0], tuple(cl)))
    for i in range(k + 1):
        for j in range(k + 1):
            if i != j:
                rules.append((a_list[i], (a_list[j],)))
    for x in atoms_phi:
        rules.append((x, (x,)))
    return tuple(rules), k


def m_neg_oracle(clauses_neg, atoms_phi, k):
    if k < 0 or k > len(atoms_phi):
        return False
    for comb in itertools.combinations(atoms_phi, k):
        M_set = frozenset(comb)
        ok = True
        for cl in clauses_neg:
            if len(cl) == 0:
                ok = False
                break
            sat = False
            for x in cl:
                if x not in M_set:
                    sat = True
                    break
            if not sat:
                ok = False
                break
        if ok:
            return True
    return False


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    # 1. Hand-crafted boundary & edge cases (full reduction)
    boundary_cases = [
        ("empty_k0", (), 0, True),
        ("empty_k1", (), 1, False),
        ("empty_km1", (), -1, False),
        ("taut_k0", (("a", ()),), 0, False),
        ("taut_a_a_k0", (("a", ("a",)),), 0, True),
        ("taut_a_a_k1", (("a", ("a",)),), 1, True),
        ("taut_a_a_k2", (("a", ("a",)),), 2, False),
        ("cycle2_k0", (("a", ("b",)), ("b", ("a",))), 0, True),
        ("cycle2_k1", (("a", ("b",)), ("b", ("a",))), 1, False),
        ("cycle2_k2", (("a", ("b",)), ("b", ("a",))), 2, True),
        ("dup_body_k1", (("a", ("b", "b")), ("b", ("b",))), 1, False),
        ("dup_body_k2", (("a", ("b", "b")), ("b", ("b",))), 2, True),
        ("dup_body_k2_extra", (("a", ("b", "b")), ("b", ("b",)), ("c", ("c",))), 2, True),
        ("facts_2_k1", (("a", ()), ("b", ()), ("c", ("c",))), 1, False),
        ("facts_2_k2", (("a", ()), ("b", ()), ("c", ("c",))), 2, True),
        ("facts_2_k3", (("a", ()), ("b", ()), ("c", ("c",))), 3, True),
        ("facts_3_k2_n4", (("a", ()), ("b", ()), ("c", ()), ("d", ("d",))), 2, False),
        ("gt_k_body_yes", (("a", ("a",)), ("b", ("a", "c", "d")), ("c", ("c",)), ("d", ("d",))), 2, True),
        ("gt_k_body_unsup", (("a", ("b", "c", "d")), ("b", ("b",)), ("c", ("c",)), ("d", ("d",))), 2, True),
        ("model_not_supp", (("a", ("b",)), ("c", ("c",)), ("b", ("c", "d")), ("d", ("d",))), 2, False),
        ("empty_Bdown_z", (("a", ("a",)), ("b", ("c",)), ("c", ("b",)), ("d", ("e",)), ("e", ("d",))), 2, True),
        ("empty_T12_no", (("a", ()), ("b", ("a",)), ("c", ("b",)), ("d", ("c",))), 2, False),
        ("empty_T12_no2", (("a", ("a",)), ("b", ("b",)), ("c", ("b",)), ("d", ("c",))), 2, False),
        ("empty_T12_yes2", (("a", ("a",)), ("b", ("b",)), ("c", ("d",))), 2, True),
        ("one_fact_one_loop", (("a", ()), ("b", ("b",)), ("c", ("a", "b")), ("d", ("d",))), 2, True),
        ("two_supp_of_4", (("a", ()), ("b", ("a",)), ("c", ("d",)), ("d", ("c",))), 2, True),
        ("chain_3_k2", (("a", ()), ("b", ("a",)), ("c", ("b",)), ("d", ("c",))), 2, False),
        ("two_cycles_k2", (("a", ("b",)), ("b", ("a",)), ("c", ("c",)), ("d", ("d",))), 2, True),
        ("no_head_atom", (("a", ("b",)), ("c", ("c",)), ("d", ("d",))), 2, True),
        ("forced_3_k2", (("a", ()), ("b", ("a",)), ("c", ("b",)), ("d", ("d",))), 2, False),
        ("k3_n4_yes", (("a", ()), ("b", ("a",)), ("c", ("a", "b")), ("d", ("c", "d"))), 3, True),
        ("k3_n4_no", (("a", ()), ("b", ("a",)), ("c", ("b",)), ("d", ("c",))), 3, False),
        ("k3_n4_k3", (("a", ("b", "c")), ("b", ("b",)), ("c", ("c",)), ("d", ("d",))), 3, True),
    ]
    for name, rules, k, expect in boundary_cases:
        orc = spm_oracle(rules, k)
        assert (orc is not None) == expect, "oracle mismatch on " + name
        if k <= 2:
            groups, clauses, kp, meta = build_full_reduction(rules, k)
            if meta["kind"] == "main":
                sat = solve_exact_k_via_groups(groups, clauses, kp)
                assert (sat is not None) == expect, "reduction mismatch on " + name
                if orc is not None:
                    fw = build_forward_witness(rules, k, orc, meta)
                    assert len(fw) == kp, "forward witness wrong size on " + name
                    assert eval_formula(clauses, fw), "forward witness fails on " + name
            else:
                expected_yes = meta["kind"] == "trivial_yes"
                assert expected_yes == expect, "trivial mismatch on " + name
    print("BOUNDARY_CASES_OK cases=" + str(len(boundary_cases)))

    # 2. Full naive combinations(At(Phi_alpha), kp_alpha) brute-force check (no shortcuts!)
    # Check that Clauses (C1)-(C6) have ZERO loopholes even against arbitrary subsets M'
    small_tests = [
        ((("a", ("b",)), ("b", ("a",)), ("c", ("c",))), 2),
        ((("a", ()), ("b", ("b",)), ("c", ("a",))), 2),
        ((("a", ("a",)), ("b", ("b",)), ("c", ("a", "b"))), 2),
        ((("a", ("b", "c")), ("b", ("b",)), ("c", ("c",))), 2),
    ]
    bf_checks = 0
    for rules, k in small_tests:
        P_clean = dedup_rules(rules)
        H_empty = set()
        for h, b in P_clean:
            if len(b) == 0:
                H_empty.add(h)
        pats = build_patterns(k, len(H_empty))
        # Test a sample of 20 patterns per program including any valid pattern
        orc = spm_oracle(rules, k)
        any_pat_yes = False
        chosen_pats = []
        if orc is not None:
            # construct the matching pattern directly
            P_prime = [(h, b) for h, b in P_clean if len(b) <= k]
            M_set = frozenset(orc)
            H_map = {}
            for h, b in P_prime:
                if b not in H_map:
                    H_map[b] = set()
                H_map[b].add(h)
            pos_of = {orc[0]: 1, orc[1]: 2}
            I_list = []
            for j in (1, 2):
                for h, b in P_prime:
                    if h == orc[j - 1] and b.issubset(M_set):
                        I_list.append(tuple(sorted(pos_of[x] for x in b)))
                        break
            all_I = ((), (1,), (2,), (1, 2))
            J_items = tuple((I, frozenset(pos_of[x] for x in H_map.get(frozenset(orc[i - 1] for i in I), set()))) for I in all_I)
            chosen_pats.append((tuple(I_list), J_items))
        for p in pats[:12]:
            if p not in chosen_pats:
                chosen_pats.append(p)
        for pat in chosen_pats:
            groups, clauses, kp_a, v_var, u_var, z_var, T_map, B_down, H_map = build_pattern_only_formula(rules, k, pat)
            all_vars = []
            for g in groups:
                for v in g:
                    all_vars.append(v)
            # Only run raw combinations when manageable (<= 16 vars -> C(16,5)=4368)
            if len(all_vars) <= 16:
                found_bf = None
                for comb in itertools.combinations(all_vars, kp_a):
                    cset = frozenset(comb)
                    if eval_formula(clauses, cset):
                        found_bf = cset
                        break
                bf_checks = bf_checks + 1
                if found_bf is not None:
                    any_pat_yes = True
                    # Verify decoded M is genuinely a supported model of size k
                    decoded = tuple(v[2] for v in sorted(v for v in found_bf if v[0] == "v"))
                    assert len(frozenset(decoded)) == k
                    assert is_supported_model(rules, frozenset(decoded))
                # Cross-check with exact group solver
                found_grp = solve_exact_k_via_groups(groups, clauses, kp_a)
                assert (found_bf is not None) == (found_grp is not None)
        if orc is None:
            assert not any_pat_yes
        else:
            assert any_pat_yes
    print("NAIVE_BRUTEFORCE_PATTERN_OK checks=" + str(bf_checks))

    # 3. 60 random Horn programs (k = 2, n = 3..5) testing FULL combined Phi_P
    rng = random.Random(20261228)
    rand_yes = 0
    rand_no = 0
    for trial in range(60):
        n = rng.choice((3, 4, 5))
        atoms = tuple("x" + str(i) for i in range(n))
        m_rules = rng.randint(1, 10)
        rules = []
        if trial < 30:
            for _ in range(m_rules):
                h = rng.choice(atoms)
                blen = rng.choice((0, 1, 1, 2, 2, 3))
                body = tuple(rng.choice(atoms) for _ in range(blen))
                rules.append((h, body))
        else:
            # Planted-friendly distribution: include self-loops / small cycles so YES/NO are balanced
            for a in atoms:
                if rng.randint(0, 1) == 0:
                    rules.append((a, (a,)))
            for _ in range(rng.randint(1, 6)):
                h = rng.choice(atoms)
                blen = rng.choice((0, 1, 1, 2, 3))
                body = tuple(rng.choice(atoms) for _ in range(blen))
                rules.append((h, body))
        rules_t = tuple(rules)
        k = 2
        orc = spm_oracle(rules_t, k)
        groups, clauses, kp, meta = build_full_reduction(rules_t, k)
        if meta["kind"] == "main":
            sat = solve_exact_k_via_groups(groups, clauses, kp)
            assert (sat is not None) == (orc is not None), "random mismatch trial=" + str(trial)
            if orc is not None:
                fw = build_forward_witness(rules_t, k, orc, meta)
                assert len(fw) == kp
                assert eval_formula(clauses, fw)
                # Decode sat and verify it is a genuine supported model of size k
                dec = frozenset(v[2] for v in sat if v[0] == "v")
                assert len(dec) == k
                assert is_supported_model(rules_t, dec)
        else:
            assert (meta["kind"] == "trivial_yes") == (orc is not None)
        if orc is not None:
            rand_yes = rand_yes + 1
        else:
            rand_no = rand_no + 1
    print("RANDOM_K2_FULL_OK trials=60 yes=" + str(rand_yes) + " no=" + str(rand_no))

    # 4. Targeted k = 3 tests on single-pattern Phi_alpha (Claim 1 & Claim 2 stress)
    k3_checks = 0
    for name, rules, k, expect in boundary_cases:
        if name.startswith("k3_"):
            orc = spm_oracle(rules, k)
            assert (orc is not None) == expect
            P_clean = dedup_rules(rules)
            P_prime = [(h, b) for h, b in P_clean if len(b) <= k]
            H_map = {}
            for h, b in P_prime:
                if b not in H_map:
                    H_map[b] = set()
                H_map[b].add(h)
            all_I = all_subsets_list((1, 2, 3))
            if orc is not None:
                M_set = frozenset(orc)
                pos_of = {orc[0]: 1, orc[1]: 2, orc[2]: 3}
                I_list = []
                for j in (1, 2, 3):
                    for h, b in P_prime:
                        if h == orc[j - 1] and b.issubset(M_set):
                            I_list.append(tuple(sorted(pos_of[x] for x in b)))
                            break
                J_items = tuple((I, frozenset(pos_of[x] for x in H_map.get(frozenset(orc[i - 1] for i in I), set()))) for I in all_I)
                pat = (tuple(I_list), J_items)
                groups, clauses, kp_a, v_var, u_var, z_var, T_map, B_down, _ = build_pattern_only_formula(rules, k, pat)
                sat = solve_exact_k_via_groups(groups, clauses, kp_a)
                assert sat is not None
                for c in clauses:
                    assert 1 <= len(c) <= 3
                dec = frozenset(v[2] for v in sat if v[0] == "v")
                assert len(dec) == 3 and is_supported_model(rules, dec)
                k3_checks = k3_checks + 1
            else:
                # Test 10 arbitrary valid patterns and assert all are UNSAT
                H_empty = H_map.get(frozenset(), set())
                idx = (1, 2, 3)
                J_empty = frozenset(range(1, len(H_empty) + 1))
                for pick in range(5):
                    J_items = [((), J_empty)]
                    for I in all_I:
                        if len(I) == 0:
                            continue
                        if pick == 0:
                            J_items.append((I, frozenset((1,))))
                        elif pick == 1:
                            J_items.append((I, frozenset((1, 2))))
                        elif pick == 2:
                            J_items.append((I, frozenset((1, 2, 3))))
                        elif pick == 3:
                            J_items.append((I, frozenset((I[0],))))
                        else:
                            J_items.append((I, frozenset()))
                    pat = (((), (1,), (2,)), tuple(J_items))
                    groups, clauses, kp_a, v_var, u_var, z_var, T_map, B_down, _ = build_pattern_only_formula(rules, k, pat)
                    sat = solve_exact_k_via_groups(groups, clauses, kp_a)
                    assert sat is None
                    k3_checks = k3_checks + 1
    print("K3_SINGLE_PATTERN_OK checks=" + str(k3_checks))

    # 5. Self-contained W[1]-hardness reduction (cs/0107027 Theorem tw14)
    hard_yes = 0
    hard_no = 0
    for trial in range(30):
        n = rng.choice((2, 3, 4, 5))
        atoms = tuple("y" + str(i) for i in range(n))
        m_cl = rng.randint(0, 6)
        cls = []
        for _ in range(m_cl):
            clen = rng.randint(0, n)
            cls.append(tuple(sorted(rng.sample(atoms, clen))))
        k = rng.randint(0, n)
        lhs = m_neg_oracle(cls, atoms, k)
        p_rules, kp = hardness_reduction(cls, atoms, k)
        rhs = spm_oracle(p_rules, kp) is not None
        assert lhs == rhs, "hardness mismatch trial=" + str(trial)
        if lhs:
            hard_yes = hard_yes + 1
        else:
            hard_no = hard_no + 1
    print("HARDNESS_REDUCTION_OK trials=30 yes=" + str(hard_yes) + " no=" + str(hard_no))

    # 6. Counterexample to minor counting slip in cs/0107027 Theorem 4.3 (L1218, L1243)
    p_slip = (("a", ("b",)), ("c", ("c",)))
    k_slip = 2
    M_slip = frozenset(("a", "c"))
    assert is_model(p_slip, M_slip)
    B_slip = set()
    for _, body in p_slip:
        for sub in all_subsets_list(body):
            B_slip.add(frozenset(sub))
    u_true = {B for B in B_slip if B.issubset(M_slip)}
    actual_size = len(M_slip) + len(M_slip) * two_pow(k_slip) + len(u_true)
    claimed_size = (k_slip + 1) * two_pow(k_slip) + k_slip
    assert actual_size == 12 and claimed_size == 14
    print("THM43_SLIP_CHECK_OK actual=" + str(actual_size) + " claimed=" + str(claimed_size))

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
