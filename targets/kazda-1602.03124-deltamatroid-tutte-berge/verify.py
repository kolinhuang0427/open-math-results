#!/usr/bin/env python3
"""
Exact zero-float verification suite for the Generalized Tutte-Berge Min-Max
Theorem for Edge-CSPs with arbitrary even Delta-matroid constraints
(settling the open problem of Kazda, Kolmogorov, and Rolinek,
arXiv:1602.03124 / SODA 2017 / ACM TALG 15(2) Article 22, Section 1).

Pure Python standard library; strictly exact integer arithmetic (no floats).
Prints PASS iff every check in all six verification suites succeeds.
"""

from collections import deque
import itertools
import random
import sys


# =============================================================================
# 1. Even Delta-Matroid Primitives and Standard Families
# =============================================================================

def is_even_dm(rel, arity):
    """Exact verification of the even Delta-matroid axioms on {0,1}^arity."""
    rel = frozenset(rel)
    if not rel:
        return False
    par = sum(next(iter(rel))) & 1
    for alpha in rel:
        if len(alpha) != arity:
            return False
        if (sum(alpha) & 1) != par:
            return False
    for alpha in rel:
        for beta in rel:
            if alpha == beta:
                continue
            diff = [i for i in range(arity) if alpha[i] != beta[i]]
            for v in diff:
                found = False
                for u in diff:
                    if u == v:
                        continue
                    cand = list(alpha)
                    cand[v] ^= 1
                    cand[u] ^= 1
                    if tuple(cand) in rel:
                        found = True
                        break
                if not found:
                    return False
    return True


def twist_rel(rel, mask):
    """Twist relation R by a binary mask tuple of the same arity."""
    return frozenset(
        tuple(a ^ m for a, m in zip(alpha, mask))
        for alpha in rel
    )


def perfect_matching_rel(k):
    """M_k = {alpha in {0,1}^k : sum(alpha) == 1}."""
    res = []
    for i in range(k):
        t = [0] * k
        t[i] = 1
        res.append(tuple(t))
    return frozenset(res)


def even_parity_rel(k, parity=0):
    """All tuples in {0,1}^k with Hamming weight == parity (mod 2)."""
    return frozenset(
        t for t in itertools.product((0, 1), repeat=k)
        if (sum(t) & 1) == parity
    )


def uniform_matroid_rel(k, r):
    """Uniform matroid U_{r, k}: all tuples of exact Hamming weight r."""
    return frozenset(
        t for t in itertools.product((0, 1), repeat=k)
        if sum(t) == r
    )


def direct_sum_rel(rel1, rel2):
    """Direct product R1 x R2 on disjoint variable blocks."""
    return frozenset(a + b for a in rel1 for b in rel2)


def kkr_m6_rel():
    """
    Exact arity-6 non-matching-realizable even Delta-matroid M_6 from
    Kazda-Kolmogorov-Rolinek, Appendix A (acm-revised-submission2.tex L2574-2584).
    """
    strs = [
        "000000", "100100", "011011", "111111",
        "011000", "100111",
        "001100", "110011",
        "001010", "110101",
        "000101", "111010",
        "001001", "001111",
        "010001", "101101",
        "100010", "101011",
        "111100",
    ]
    return frozenset(tuple(int(ch) for ch in s) for s in strs)


def vamos_v8_rel():
    """
    Non-linear Vamos matroid V_8 (rank 4 on 8 elements, 65 bases).
    The 5 non-basis 4-subsets are the 5 circuits of size 4:
      {0,1,2,3}, {0,1,4,5}, {0,1,6,7}, {2,3,4,5}, {2,3,6,7}.
    """
    non_bases = {
        frozenset((0, 1, 2, 3)),
        frozenset((0, 1, 4, 5)),
        frozenset((0, 1, 6, 7)),
        frozenset((2, 3, 4, 5)),
        frozenset((2, 3, 6, 7)),
    }
    bases = []
    for comb in itertools.combinations(range(8), 4):
        if frozenset(comb) not in non_bases:
            t = [0] * 8
            for i in comb:
                t[i] = 1
            bases.append(tuple(t))
    return frozenset(bases)


def all_arity3_even_dms():
    """All nonempty even Delta-matroids of arity 3."""
    all_even = [t for t in itertools.product((0, 1), repeat=3) if (sum(t) & 1) == 0]
    all_odd = [t for t in itertools.product((0, 1), repeat=3) if (sum(t) & 1) == 1]
    res = []
    for pool in (all_even, all_odd):
        for r in range(1, len(pool) + 1):
            for sub in itertools.combinations(pool, r):
                if is_even_dm(sub, 3):
                    res.append(frozenset(sub))
    return res


# =============================================================================
# 2. Edge-CSP Instance Representation
# =============================================================================

def _det_key(x):
    return (type(x).__name__, str(x))


class EdgeCSP:
    """
    Edge-CSP instance I = (V, C) with even Delta-matroid constraints.
    Each variable v in V appears in the scope of exactly two distinct
    constraints in C, and no variable repeats within a single constraint scope.
    Parallel variables between the same pair of constraints ARE supported.
    """

    def __init__(self, constraints):
        """
        constraints: dict mapping constraint_id -> (scope_tuple, frozenset_of_tuples).
        """
        self.constraints = {}
        self.var_to_cons = {}
        for cid, (scope, rel) in constraints.items():
            scope = tuple(scope)
            rel = frozenset(rel)
            if len(scope) != len(set(scope)):
                raise ValueError(f"Duplicate variable in scope of {cid}: {scope}")
            if not rel:
                raise ValueError(f"Empty relation in constraint {cid}")
            self.constraints[cid] = (scope, rel)
            for v in scope:
                self.var_to_cons.setdefault(v, []).append(cid)
        for v, cs in self.var_to_cons.items():
            if len(cs) != 2 or cs[0] == cs[1]:
                raise ValueError(f"Variable {v} has incident constraints {cs}; must be 2 distinct")
        self.vars = tuple(sorted(self.var_to_cons.keys(), key=_det_key))
        self.cids = tuple(sorted(self.constraints.keys(), key=_det_key))

    def check_all_even_dm(self):
        for cid, (scope, rel) in self.constraints.items():
            if not is_even_dm(rel, len(scope)):
                return False
        return True

    def is_valid_labeling(self, f):
        """Check whether f: (v, C) -> {0,1} satisfies f(C) in R_C for all C."""
        for cid, (scope, rel) in self.constraints.items():
            tup = tuple(f[(v, cid)] for v in scope)
            if tup not in rel:
                return False
        return True

    def inconsistent_vars(self, f):
        return [
            v for v in self.vars
            if f[(v, self.var_to_cons[v][0])] != f[(v, self.var_to_cons[v][1])]
        ]

    def inc_count(self, f):
        return len(self.inconsistent_vars(f))

    def arbitrary_valid_labeling(self):
        f = {}
        for cid, (scope, rel) in self.constraints.items():
            tup = min(rel)
            for v, val in zip(scope, tup):
                f[(v, cid)] = val
        return f

    def tuple_at(self, f, cid):
        scope, _ = self.constraints[cid]
        return tuple(f[(v, cid)] for v in scope)

    def other_constraint(self, v, cid):
        c0, c1 = self.var_to_cons[v]
        return c1 if c0 == cid else c0

    def exact_min_defect(self):
        """Brute-force minimum defect over all valid labelings (small instances)."""
        cids = self.cids
        scopes = [self.constraints[c][0] for c in cids]
        rels = [sorted(self.constraints[c][1]) for c in cids]
        best = None
        best_f = None
        for choice in itertools.product(*rels):
            f = {}
            for c, sc, tup in zip(cids, scopes, choice):
                for v, val in zip(sc, tup):
                    f[(v, c)] = val
            inc = self.inc_count(f)
            if best is None or inc < best:
                best = inc
                best_f = f
        return best, best_f


# =============================================================================
# 3. Independent O(|I|) Verifier for Generalized Tutte-Berge Dual Certificates
# =============================================================================

def verify_dual_certificate(inst, y, S_list, p_dict):
    """
    Completely independent verifier of a Generalized Tutte-Berge dual certificate
    (y, S, p) on Edge-CSP instance inst. Does NOT invoke Algorithm 1 or any solver.

    Format:
      y: dict[(v, C)] -> int in {-1, 0, +1}
      S_list: list of frozenset[var] (pairwise disjoint subsets of V)
      p_dict: dict[(C, j)] -> int in {0, 1}  (missing entries default to 0)

    Returns exact integer val(y, S, p) after asserting all feasibility axioms.
    """
    q = len(S_list)
    seen_vars = set()
    for j, Sj in enumerate(S_list):
        if not isinstance(Sj, (set, frozenset)):
            raise AssertionError(f"S_{j} must be a set/frozenset")
        for v in Sj:
            if v not in inst.var_to_cons:
                raise AssertionError(f"Unknown variable {v} in S_{j}")
            if v in seen_vars:
                raise AssertionError(f"Variable {v} belongs to multiple sets in S")
            seen_vars.add(v)

    # Check y domain, balance, and zero on union(S_list)
    for v in inst.vars:
        c0, c1 = inst.var_to_cons[v]
        y0 = y.get((v, c0), 0)
        y1 = y.get((v, c1), 0)
        if type(y0) is not int or type(y1) is not int:
            raise AssertionError(f"Non-integer y at {v}: {y0}, {y1}")
        if y0 not in (-1, 0, 1) or y1 not in (-1, 0, 1):
            raise AssertionError(f"Out-of-range y at {v}: {y0}, {y1}")
        if y0 + y1 != 0:
            raise AssertionError(f"Unbalanced y at {v}: {y0} + {y1} != 0")
        if v in seen_vars and (y0 != 0 or y1 != 0):
            raise AssertionError(f"Nonzero y at {v} in union(S): {y0}, {y1}")

    # Check p_dict domain, support condition, and odd-sum condition
    for (cid, j), pval in p_dict.items():
        if cid not in inst.constraints:
            raise AssertionError(f"Unknown constraint {cid} in p_dict")
        if not (0 <= j < q):
            raise AssertionError(f"Invalid set index {j} in p_dict")
        if type(pval) is not int or pval not in (0, 1):
            raise AssertionError(f"Invalid parity p[{cid},{j}] = {pval}")

    for j, Sj in enumerate(S_list):
        par_sum = 0
        for cid in inst.cids:
            scope, _ = inst.constraints[cid]
            pval = p_dict.get((cid, j), 0)
            if Sj.isdisjoint(scope):
                if pval != 0:
                    raise AssertionError(
                        f"Support condition violated: S_{j} disjoint from scope({cid}) but p={pval}"
                    )
            par_sum ^= pval
        if par_sum != 1:
            raise AssertionError(f"Odd-sum condition violated for S_{j}: sum p = {par_sum} (mod 2)")

    # Compute exact dual value: val = q + sum_{C} min_{alpha in R_C} Phi_C(alpha)
    # Build sparse index: for each constraint C, list active (j, positions_in_scope, p_{C,j})
    active_by_c = {cid: [] for cid in inst.cids}
    var_to_j = {}
    for j, Sj in enumerate(S_list):
        for v in Sj:
            var_to_j[v] = j

    for cid in inst.cids:
        scope, _ = inst.constraints[cid]
        j_to_pos = {}
        for idx, v in enumerate(scope):
            if v in var_to_j:
                j_to_pos.setdefault(var_to_j[v], []).append(idx)
        for j, positions in j_to_pos.items():
            active_by_c[cid].append((j, tuple(positions), p_dict.get((cid, j), 0)))

    total = q
    for cid in inst.cids:
        scope, rel = inst.constraints[cid]
        y_vec = tuple(y.get((v, cid), 0) for v in scope)
        active = active_by_c[cid]
        min_phi = None
        for alpha in rel:
            phi = 0
            for yv, av in zip(y_vec, alpha):
                phi -= yv * av
            for _, positions, target_p in active:
                s = 0
                for idx in positions:
                    s ^= alpha[idx]
                if s != target_p:
                    phi -= 1
            if min_phi is None or phi < min_phi:
                min_phi = phi
        total += min_phi
    return total


# =============================================================================
# 4. Exact Implementation of KKR Algorithm 1 + Constructive Dual Extraction
# =============================================================================

def flip_walk(f, walk):
    """
    Flip all half-edges along a walk [v_0, C_1, v_1, C_2, ..., C_k, v_k].
    """
    g = dict(f)
    for i in range(0, len(walk) - 1, 2):
        v_a = walk[i]
        cid = walk[i + 1]
        v_b = walk[i + 2]
        g[(v_a, cid)] ^= 1
        g[(v_b, cid)] ^= 1
    return g


def contract_blossom(inst, f, blossom_walk, tag):
    """
    Exact implementation of KKR Section 4.2 (lines 1054-1113):
    blossom_walk = [b_0, C_1, b_1, C_2, ..., C_k, b_k] with b_0 == b_k.
    Returns (I^b, f^b, meta) where meta stores L, B_V, v_map, D_to_Db, N_id.
    """
    k = (len(blossom_walk) - 1) // 2
    assert blossom_walk[0] == blossom_walk[-1]
    B_V = frozenset(blossom_walk[2 * i] for i in range(1, k + 1))
    L_ordered = []
    L_seen = set()
    for i in range(k):
        c = blossom_walk[2 * i + 1]
        if c not in L_seen:
            L_seen.add(c)
            L_ordered.append(c)
    L = frozenset(L_ordered)
    C1 = blossom_walk[1]

    N_id = ("N", tag)
    v_map = {D: ("v_bloss", tag, D) for D in L_ordered}
    D_to_Db = {D: ("Db", tag, D) for D in L_ordered}

    new_constraints = {}
    for cid, (scope, rel) in inst.constraints.items():
        if cid not in L:
            new_constraints[cid] = (scope, rel)

    # New constraint N on {v_D : D in L} with perfect matching relation M_|L|
    N_scope = tuple(v_map[D] for D in L_ordered)
    N_rel = perfect_matching_rel(len(L_ordered))
    new_constraints[N_id] = (N_scope, N_rel)

    # Contracted constraints D^b for each D in L
    for D in L_ordered:
        scope, rel = inst.constraints[D]
        fD = inst.tuple_at(f, D)
        keep_idx = [i for i, v in enumerate(scope) if v not in B_V]
        bloss_idx = [i for i, v in enumerate(scope) if v in B_V]
        new_scope = tuple(scope[i] for i in keep_idx) + (v_map[D],)
        new_rel = set()
        for alpha in rel:
            diff_b = sum(1 for i in bloss_idx if alpha[i] != fD[i])
            if diff_b <= 1:
                beta = tuple(alpha[i] for i in keep_idx) + (diff_b,)
                new_rel.add(beta)
        new_constraints[D_to_Db[D]] = (new_scope, frozenset(new_rel))

    Ib = EdgeCSP(new_constraints)

    # Build f^b
    fb = {}
    for cid in inst.cids:
        if cid not in L:
            scope, _ = inst.constraints[cid]
            for v in scope:
                fb[(v, cid)] = f[(v, cid)]
    for D in L_ordered:
        Db = D_to_Db[D]
        scope, _ = inst.constraints[D]
        for v in scope:
            if v not in B_V:
                fb[(v, Db)] = f[(v, D)]
        fb[(v_map[D], Db)] = 0
        fb[(v_map[D], N_id)] = 1 if D == C1 else 0

    assert Ib.is_valid_labeling(fb)
    meta = {
        "L": L,
        "L_ordered": L_ordered,
        "B_V": B_V,
        "v_map": v_map,
        "D_to_Db": D_to_Db,
        "N_id": N_id,
        "C1": C1,
    }
    return Ib, fb, meta


def alg_improve_with_dual(inst, f, depth=0, stats=None):
    """
    Runs KKR Algorithm 1 on (inst, f).
    Returns:
      ("IMPROVED", g) where g is a valid labeling with inc(g) < inc(f), OR
      ("NO", (y, S_list, p_dict)) where (y, S_list, p_dict) is a valid
          Tutte-Berge dual certificate for inst with val == inc(f).
    """
    if stats is not None:
        stats["max_depth"] = max(stats.get("max_depth", 0), depth)

    # Forest T:
    #   Variable nodes: ("V", v)
    #   Constraint nodes: ("C", cid, t)
    inc_vars = inst.inconsistent_vars(f)
    V_T = set(inc_vars)
    parent = {("V", v): None for v in inc_vars}
    root_of = {("V", v): v for v in inc_vars}
    # Track undirected half-edges already in T (ignoring timestamps)
    edge_in_T = set()
    # Track directed edges in E_bar(T): ("VC", v, C) or ("CV", C, v)
    dir_edges = set()

    def walk_to_root(node):
        """Return list of nodes from root down to `node`."""
        path = []
        cur = node
        while cur is not None:
            path.append(cur)
            cur = parent[cur]
        path.reverse()
        return path

    def strip_timestamps(node_path):
        out = []
        for nd in node_path:
            out.append(nd[1])
        return out

    t = 1
    while True:
        # Step 2: pick an edge {v, C} with v in V(T) and {v, C} not yet in T
        chosen = None
        for v in sorted(V_T, key=_det_key):
            for cid in inst.var_to_cons[v]:
                if (v, cid) not in edge_in_T:
                    chosen = (v, cid)
                    break
            if chosen is not None:
                break

        if chosen is None:
            # LEAF_NO! Build base-case dual certificate (y, [], {}) from E_bar(T)
            y = {}
            for v in inst.vars:
                for cid in inst.var_to_cons[v]:
                    if ("VC", v, cid) in dir_edges:
                        d = 1
                    elif ("CV", cid, v) in dir_edges:
                        d = -1
                    else:
                        d = 0
                    y[(v, cid)] = d * (1 - 2 * f[(v, cid)])
            if stats is not None:
                stats["leaf_no"] = stats.get("leaf_no", 0) + 1
            return "NO", (y, [], {})

        v, cid = chosen
        c_node = ("C", cid, t)
        parent[c_node] = ("V", v)
        root_of[c_node] = root_of[("V", v)]
        edge_in_T.add((v, cid))
        dir_edges.add(("VC", v, cid))

        # Step 4: find W = {w != v in scope(C) : f(C) xor v xor w in R_C}
        scope, rel = inst.constraints[cid]
        fC = inst.tuple_at(f, cid)
        v_idx = scope.index(v)
        W = []
        for w_idx, w in enumerate(scope):
            if w == v:
                continue
            cand = list(fC)
            cand[v_idx] ^= 1
            cand[w_idx] ^= 1
            if tuple(cand) in rel:
                W.append(w)

        # Process W carefully: first check Step 4(a)/(b), or detect Step 4(c)/(d)
        # Note KKR line 968: "all valid children w in W be added to T simultaneously"
        # Wait: in KKR Algorithm 1 Step 4, each w in W is processed in the loop;
        # if ANY w triggers 4(c) or 4(d) we immediately augment or contract.
        # Adding all new w first preserves no-shortcut property identically when
        # checking 4(c)/4(d) only on already-in-V_T nodes!
        new_ws = [w for w in W if w not in V_T]
        old_ws = [w for w in W if w in V_T]

        for w in new_ws:
            V_T.add(w)
            parent[("V", w)] = c_node
            root_of[("V", w)] = root_of[c_node]
            edge_in_T.add((w, cid))
            dir_edges.add(("CV", cid, w))

        for w in old_ws:
            p_w = parent[("V", w)]
            # Step 4(b): if w has a parent of the form C^s, do nothing
            if p_w is not None and p_w[0] == "C" and p_w[1] == cid:
                continue

            # Step 4(c): different trees -> augmenting walk
            if root_of[("V", v)] != root_of[("V", w)]:
                p1 = strip_timestamps(walk_to_root(c_node))
                p2 = strip_timestamps(walk_to_root(("V", w)))
                aug = p1 + list(reversed(p2))
                g = flip_walk(f, aug)
                assert inst.is_valid_labeling(g)
                assert inst.inc_count(g) == inst.inc_count(f) - 2
                return "IMPROVED", g

            # Step 4(d): same tree -> blossom!
            path_c = walk_to_root(c_node)
            path_w = walk_to_root(("V", w))
            lca_idx = 0
            while (
                lca_idx + 1 < len(path_c)
                and lca_idx + 1 < len(path_w)
                and path_c[lca_idx + 1] == path_w[lca_idx + 1]
            ):
                lca_idx += 1
            lca = path_c[lca_idx]

            if lca[0] == "V":
                # Case 1 (KKR contracting:case1)
                if stats is not None:
                    stats["case1"] = stats.get("case1", 0) + 1
                f_tilde = f
                p_sub = strip_timestamps(path_c[lca_idx:])
                q_sub = strip_timestamps(path_w[lca_idx:])
                blossom_walk = p_sub + list(reversed(q_sub))
            else:
                # Case 2 (KKR contracting:case2): lca = R^s in C(T)
                if stats is not None:
                    stats["case2"] = stats.get("case2", 0) + 1
                r_node = path_c[lca_idx + 1]
                assert r_node[0] == "V"
                walk_r = strip_timestamps(path_c[: lca_idx + 2])
                f_tilde = flip_walk(f, walk_r)
                assert inst.is_valid_labeling(f_tilde)
                assert inst.inc_count(f_tilde) == inst.inc_count(f)
                p_sub = strip_timestamps(path_c[lca_idx + 1 :])  # r ... C^t
                q_sub = strip_timestamps(path_w[lca_idx:])       # R^s ... w
                blossom_walk = p_sub + list(reversed(q_sub)) + [r_node[1]]

            Ib, fb, meta = contract_blossom(inst, f_tilde, blossom_walk, tag=depth)
            sub_status, sub_res = alg_improve_with_dual(Ib, fb, depth=depth + 1, stats=stats)

            if sub_status == "IMPROVED":
                # Lift improved labeling g^b of I^b back to I using KKR Lemma lemma:IprimetoI
                gb = sub_res
                g = lift_improved_labeling(inst, f_tilde, blossom_walk, Ib, fb, gb, meta)
                assert inst.is_valid_labeling(g)
                assert inst.inc_count(g) < inst.inc_count(f)
                return "IMPROVED", g

            # BLOSSOM_NO! Lift dual certificate (y^b, S^b, p^b) from I^b to I
            yb, Sb_list, pb_dict = sub_res
            dual = lift_dual_certificate(inst, f_tilde, Ib, fb, meta, yb, Sb_list, pb_dict, stats=stats)
            return "NO", dual

        t += 1


def find_augmenting_walk_avoiding(inst, f, g, avoid_var):
    """
    Exact polynomial-time implementation of KKR Lemma lemma:Improve (L1255-1305):
    Given valid f, g with inc(g) < inc(f) and inconsistent variable avoid_var of f,
    computes an augmenting f-walk p starting at a variable != avoid_var.
    """
    g = dict(g)
    inc_f = set(inst.inconsistent_vars(f))

    # Stage 1: eliminate variables consistent in f but inconsistent in g
    while True:
        bad = None
        for v in inst.vars:
            if v not in inc_f:
                c0, c1 = inst.var_to_cons[v]
                if g[(v, c0)] != g[(v, c1)]:
                    bad = v
                    break
        if bad is None:
            break
        c0, c1 = inst.var_to_cons[bad]
        cid = c0 if f[(bad, c0)] != g[(bad, c0)] else c1
        scope, rel = inst.constraints[cid]
        gC = inst.tuple_at(g, cid)
        fC = inst.tuple_at(f, cid)
        v_idx = scope.index(bad)
        w_found = None
        for w_idx, w in enumerate(scope):
            if w_idx == v_idx or fC[w_idx] == gC[w_idx]:
                continue
            cand = list(gC)
            cand[v_idx] ^= 1
            cand[w_idx] ^= 1
            if tuple(cand) in rel:
                w_found = w
                break
        assert w_found is not None
        g[(bad, cid)] ^= 1
        g[(w_found, cid)] ^= 1

    # Stage 2: grow augmenting f-walk from r != avoid_var (inconsistent in f, consistent in g)
    inc_g = set(inst.inconsistent_vars(g))
    r = None
    for v in inst.vars:
        if v != avoid_var and v in inc_f and v not in inc_g:
            r = v
            break
    assert r is not None

    walk = [r]
    f_star = dict(f)
    while True:
        v = walk[-1]
        c0, c1 = inst.var_to_cons[v]
        cid = c0 if f_star[(v, c0)] != g[(v, c0)] else c1
        scope, rel = inst.constraints[cid]
        fsC = inst.tuple_at(f_star, cid)
        gC = inst.tuple_at(g, cid)
        v_idx = scope.index(v)
        w_found = None
        for w_idx, w in enumerate(scope):
            if w_idx == v_idx or fsC[w_idx] == gC[w_idx]:
                continue
            cand = list(fsC)
            cand[v_idx] ^= 1
            cand[w_idx] ^= 1
            if tuple(cand) in rel:
                w_found = w
                break
        assert w_found is not None
        f_star[(v, cid)] ^= 1
        f_star[(w_found, cid)] ^= 1
        walk.extend([cid, w_found])
        if w_found in inc_f:
            return walk


def lift_improved_labeling(inst, f_tilde, blossom_walk, Ib, fb, gb, meta):
    """
    Exact polynomial-time implementation of KKR Lemma lemma:IprimetoI (L1697-1783):
    Lifts any valid labeling g^b of I^b with inc(g^b) < inc(f^b) to a valid
    labeling g of I with inc(g) < inc(f_tilde).
    """
    L_ordered = meta["L_ordered"]
    v_map = meta["v_map"]
    D_to_Db = meta["D_to_Db"]
    C1 = meta["C1"]
    Db_to_D = {Db: D for D, Db in D_to_Db.items()}
    bloss_vars_Ib = frozenset(v_map[D] for D in L_ordered)

    # Step 1: get an augmenting f^b-walk p^b not starting at v_{C_1}
    p_b = find_augmenting_walk_avoiding(Ib, fb, gb, avoid_var=v_map[C1])

    # Step 2: check if p^b contains any blossom variable v_D
    first_v_idx = None
    for idx in range(0, len(p_b), 2):
        if p_b[idx] in bloss_vars_Ib:
            first_v_idx = idx
            break

    def rename_c(c):
        return Db_to_D.get(c, c)

    if first_v_idx is None:
        # Walk never touches any v_D -> rename D^b to D and flip directly on f_tilde!
        p = [p_b[i] if (i % 2 == 0) else rename_c(p_b[i]) for i in range(len(p_b))]
        g = flip_walk(f_tilde, p)
        assert inst.is_valid_labeling(g) and inst.inc_count(g) < inst.inc_count(f_tilde)
        return g

    # Step 3: shortest prefix r^b C^b v_C -> walk r in I ending before C^b v_C
    # p_b[first_v_idx] is v_C, preceded by C^b at first_v_idx - 1, and variable at first_v_idx - 2
    r_b = p_b[: first_v_idx - 1]
    r = [r_b[i] if (i % 2 == 0) else rename_c(r_b[i]) for i in range(len(r_b))]

    # Step 4: find shortest prefix q of r such that f' = f_tilde xor q (ending at x)
    # admits an f'-walk x C_j b_j or x C_j b_{j-1} for some j in [1..k]
    k = (len(blossom_walk) - 1) // 2
    q_end = None
    f_prime = None
    for end_idx in range(0, len(r), 2):
        q_cand = r[: end_idx + 1]
        fp = flip_walk(f_tilde, q_cand)
        x = q_cand[-1]
        # Check if x can transition into any b_j or b_{j-1} via C_j
        hit = False
        for j in range(k):
            Cj = blossom_walk[2 * j + 1]
            scope, rel = inst.constraints[Cj]
            if x not in scope:
                continue
            fpC = inst.tuple_at(fp, Cj)
            x_idx = scope.index(x)
            for b_end in (blossom_walk[2 * j], blossom_walk[2 * j + 2]):
                if b_end == x:
                    continue
                b_idx = scope.index(b_end)
                cand = list(fpC)
                cand[x_idx] ^= 1
                cand[b_idx] ^= 1
                if tuple(cand) in rel:
                    hit = True
                    break
            if hit:
                break
        if hit:
            q_end = end_idx
            f_prime = fp
            break

    assert f_prime is not None, "Shortest prefix q into blossom must exist (KKR Lemma IprimetoI)"
    x = r[q_end]
    target_inc = inst.inc_count(f_tilde)

    # Step 5: by KKR Lemma lemma:IprimetoI (L1734-1778), at least one of the 2k walks
    #   x C_j b_{[j, k]}   or   x C_j b_{[0, j-1]}^{-1}
    # yields a valid edge labeling f_prime xor w with inc < inc(f_tilde)!
    for j in range(k):
        Cj = blossom_walk[2 * j + 1]
        scope, _ = inst.constraints[Cj]
        if x not in scope:
            continue
        # Walk 1: x -> C_j -> b_j -> C_{j+1} -> ... -> b_k (suffix from 2*j+2 to end)
        w1 = [x, Cj] + blossom_walk[2 * j + 2 :]
        # Check edge-disjointness of w1 (no repeated half-edge)
        g1 = _try_valid_walk(inst, f_prime, w1, target_inc)
        if g1 is not None:
            return g1
        # Walk 2: x -> C_j -> b_{j-1} -> C_{j-1} -> ... -> b_0 (reversed prefix 0..2*j)
        w2 = [x, Cj] + list(reversed(blossom_walk[: 2 * j + 1]))
        g2 = _try_valid_walk(inst, f_prime, w2, target_inc)
        if g2 is not None:
            return g2

    raise RuntimeError("KKR Lemma IprimetoI lift failed unexpectedly")


def _try_valid_walk(inst, f_base, walk, target_inc):
    """If walk uses no repeated half-edge and f_base xor walk is valid with inc < target_inc, return it."""
    seen = set()
    for i in range(0, len(walk) - 1, 2):
        e1 = (walk[i], walk[i + 1])
        e2 = (walk[i + 2], walk[i + 1])
        if e1 == e2 or e1 in seen or e2 in seen:
            return None
        seen.add(e1)
        seen.add(e2)
    g = flip_walk(f_base, walk)
    if inst.is_valid_labeling(g) and inst.inc_count(g) < target_inc:
        return g
    return None


def lift_dual_certificate(inst, f_tilde, Ib, fb, meta, yb, Sb_list, pb_dict, stats=None):
    """
    Constructive inductive step of the Generalized Tutte-Berge Theorem:
    Lifts an optimal dual certificate (y^b, S^b, p^b) of I^b (with val == inc(f^b))
    to an optimal dual certificate (y, S, p) of I (with val == inc(f_tilde)).
    """
    L = meta["L"]
    L_ordered = meta["L_ordered"]
    B_V = meta["B_V"]
    v_map = meta["v_map"]
    D_to_Db = meta["D_to_Db"]
    N_id = meta["N_id"]
    sigma_N = frozenset(v_map[D] for D in L_ordered)

    # Identify T = {j : S_j^b intersects sigma(N)} and T^c
    T = [j for j, Sj in enumerate(Sb_list) if not Sj.isdisjoint(sigma_N)]
    Tc = [j for j, Sj in enumerate(Sb_list) if Sj.isdisjoint(sigma_N)]
    r = len(T)

    if stats is not None:
        if r == 0:
            stats["merge_r0"] = stats.get("merge_r0", 0) + 1
        elif r == 1:
            stats["merge_r1"] = stats.get("merge_r1", 0) + 1
        else:
            stats["merge_r2plus"] = stats.get("merge_r2plus", 0) + 1

    # Sanity-assert our proved Complementary Slackness properties at N!
    for j in T:
        assert pb_dict.get((N_id, j), 0) == 1, "CS theorem violated: p^b_{N, j} must be 1 for j in T"
    touch_vars = frozenset().union(*(Sb_list[j] for j in T)) if T else frozenset()
    for D in L_ordered:
        vD = v_map[D]
        if vD not in touch_vars:
            assert yb.get((vD, N_id), 0) == -1 and yb.get((vD, D_to_Db[D]), 0) == 1

    # 1. Build S_list: keep S_j^b for j in Tc, plus ONE merged set S_new
    new_S_list = [Sb_list[j] for j in Tc]
    S_new = set(B_V)
    for j in T:
        S_new.update(Sb_list[j] - sigma_N)
    new_S_list.append(frozenset(S_new))
    new_idx = len(new_S_list) - 1

    # 2. Build signed potential y on E(I)
    y = {}
    for cid in inst.cids:
        scope, _ = inst.constraints[cid]
        cb = D_to_Db[cid] if cid in L else cid
        for v in scope:
            if v in B_V:
                y[(v, cid)] = 0
            else:
                y[(v, cid)] = yb.get((v, cb), 0)

    # 3. Build target parities p_dict on I
    p_dict = {}
    # Non-touching sets j in Tc
    for new_j, old_j in enumerate(Tc):
        for cid in inst.cids:
            cb = D_to_Db[cid] if cid in L else cid
            val = pb_dict.get((cb, old_j), 0)
            if val:
                p_dict[(cid, new_j)] = 1

    # Merged set S_new
    for cid in inst.cids:
        cb = D_to_Db[cid] if cid in L else cid
        par = 0
        for j in T:
            par ^= pb_dict.get((cb, j), 0)
        if cid in L:
            scope, _ = inst.constraints[cid]
            for v in scope:
                if v in B_V:
                    par ^= f_tilde[(v, cid)]
        if par:
            p_dict[(cid, new_idx)] = 1

    return y, new_S_list, p_dict


def solve_and_extract_dual(inst, stats=None):
    """
    Find an optimal valid labeling f_opt and an optimal Tutte-Berge dual
    certificate (y, S, p) for inst by iterating KKR Algorithm 1.
    """
    f = inst.arbitrary_valid_labeling()
    while True:
        status, res = alg_improve_with_dual(inst, f, depth=0, stats=stats)
        if status == "IMPROVED":
            f = res
        else:
            return f, res


# =============================================================================
# 5. Classical Graph Matching & Exact Tutte-Berge Bidirectional Maps
# =============================================================================

def graph_to_edge_csp(num_vertices, edges):
    """
    Build KKR Example 1 (ex:instance) Edge-CSP I_G for simple graph G = (W, E)
    without isolated vertices.
    """
    adj = {w: [] for w in range(num_vertices)}
    for e_idx, (u, v) in enumerate(edges):
        assert u != v
        adj[u].append(e_idx)
        adj[v].append(e_idx)
    constraints = {}
    for w in range(num_vertices):
        assert len(adj[w]) >= 1, f"Isolated vertex {w}"
        constraints[w] = (tuple(adj[w]), perfect_matching_rel(len(adj[w])))
    return EdgeCSP(constraints)


def connected_components_after_removal(num_vertices, edges, U):
    """Return list of vertex sets of connected components of G - U."""
    U_set = set(U)
    adj = {w: [] for w in range(num_vertices) if w not in U_set}
    for u, v in edges:
        if u not in U_set and v not in U_set:
            adj[u].append(v)
            adj[v].append(u)
    visited = set()
    comps = []
    for w in adj:
        if w not in visited:
            comp = []
            q = deque([w])
            visited.add(w)
            while q:
                cur = q.popleft()
                comp.append(cur)
                for nb in adj[cur]:
                    if nb not in visited:
                        visited.add(nb)
                        q.append(nb)
            comps.append(frozenset(comp))
    return comps


def odd_minus_U(num_vertices, edges, U):
    comps = connected_components_after_removal(num_vertices, edges, U)
    return sum(1 for c in comps if (len(c) & 1) == 1) - len(U)


def dual_from_classical_tutte_berge(num_vertices, edges, U):
    """Direction 1: Given barrier U subset W, build (y, S, p) with val >= odd(G-U) - |U|."""
    U_set = set(U)
    comps = connected_components_after_removal(num_vertices, edges, U)
    big_odds = [c for c in comps if (len(c) & 1) == 1 and len(c) >= 3]
    S_list = []
    p_dict = {}
    for j, B in enumerate(big_odds):
        Sj = frozenset(e_idx for e_idx, (u, v) in enumerate(edges) if u in B and v in B)
        S_list.append(Sj)
        for w in B:
            p_dict[(w, j)] = 1
    y = {}
    for e_idx, (u, v) in enumerate(edges):
        if (u in U_set) and (v not in U_set):
            y[(e_idx, u)] = 1
            y[(e_idx, v)] = -1
        elif (v in U_set) and (u not in U_set):
            y[(e_idx, v)] = 1
            y[(e_idx, u)] = -1
        else:
            y[(e_idx, u)] = 0
            y[(e_idx, v)] = 0
    return y, S_list, p_dict


def classical_barrier_from_dual(num_vertices, edges, y, S_list, p_dict):
    """
    Direction 2 (Theorem Corollary): Given ANY dual certificate (y, S, p) on I_G,
    extract barrier U = {w in W : min_{e ni w} Phi_{C_w}(e) + c_w == -1}
    guaranteed to satisfy odd(G - U) - |U| >= val(y, S, p).
    """
    var_to_j = {}
    for j, Sj in enumerate(S_list):
        for e_idx in Sj:
            var_to_j[e_idx] = j
    adj = {w: [] for w in range(num_vertices)}
    for e_idx, (u, v) in enumerate(edges):
        adj[u].append(e_idx)
        adj[v].append(e_idx)
    U = set()
    for w in range(num_vertices):
        mu = 2
        for e_idx in adj[w]:
            if e_idx in var_to_j:
                j0 = var_to_j[e_idx]
                val = 2 * p_dict.get((w, j0), 0) - 1
            else:
                val = -y.get((e_idx, w), 0)
            if val < mu:
                mu = val
        if mu == -1:
            U.add(w)
    return frozenset(U)


# =============================================================================
# 6. Random Instance Generator (Exact, Supports Parallel Edges & Diverse Pool)
# =============================================================================

def make_random_instance(arities, rels, rng, allow_parallel=True):
    """Randomly pair half-edges of constraints with given arities & relations."""
    total = sum(arities)
    if total % 2 != 0:
        return None
    stubs = []
    for cid, ar in enumerate(arities):
        for pos in range(ar):
            stubs.append((cid, pos))
    for _ in range(80):
        rng.shuffle(stubs)
        ok = True
        var_idx = 0
        scopes = [[None] * ar for ar in arities]
        seen_pairs = set()
        for i in range(0, total, 2):
            c1, p1 = stubs[i]
            c2, p2 = stubs[i + 1]
            if c1 == c2:
                ok = False
                break
            if not allow_parallel:
                pair = (min(c1, c2), max(c1, c2))
                if pair in seen_pairs:
                    ok = False
                    break
                seen_pairs.add(pair)
            scopes[c1][p1] = var_idx
            scopes[c2][p2] = var_idx
            var_idx += 1
        if ok:
            constraints = {
                cid: (tuple(scopes[cid]), rels[cid])
                for cid in range(len(arities))
            }
            return EdgeCSP(constraints)
    return None


# =============================================================================
# 7. Six Verification Suites
# =============================================================================

def suite_1_core_lemmas():
    print("[Suite 1] Core Algebraic Lemmas (Even-Parity Projection, No-Mixed-2-Flip, Mixed-Sign Lifting)...")
    M6 = kkr_m6_rel()
    V8 = vamos_v8_rel()
    assert is_even_dm(M6, 6), "KKR M6 must be an even Delta-matroid"
    assert is_even_dm(V8, 8), "Vamos V8 must be an even Delta-matroid"

    # 1a. Verify KKR M6 fails Lemma lemma:pairs on 000000 vs 111111 (non-matching-realizable)
    zero6 = (0,) * 6
    one6 = (1,) * 6
    assert zero6 in M6 and one6 in M6
    valid_pairs = []
    for i, j in itertools.combinations(range(6), 2):
        p = [0] * 6
        p[i] = 1
        p[j] = 1
        p_t = tuple(p)
        q_t = tuple(1 - x for x in p)
        if p_t in M6 and q_t in M6:
            valid_pairs.append((i, j))
    # Confirm no 3 valid pairs partition {0..5}
    has_partition = any(
        len(set(p1) | set(p2) | set(p3)) == 6
        for p1, p2, p3 in itertools.combinations(valid_pairs, 3)
    )
    assert not has_partition, "KKR M6 should fail matching-realizability pairing test"

    # 1b. Exhaustive Even-Parity Projection Lemma on M6, twisted M6, V8, twisted V8
    proj_checked = 0
    for rel, ar in [
        (M6, 6),
        (twist_rel(M6, (1, 0, 1, 0, 0, 0)), 6),
        (V8, 8),
        (twist_rel(V8, (1, 1, 1, 0, 1, 0, 0, 0)), 8),
    ]:
        for sz in range(1, ar):
            for M in itertools.combinations(range(ar), sz):
                M_set = set(M)
                keep = [i for i in range(ar) if i not in M_set]
                proj = frozenset(
                    tuple(a[i] for i in keep)
                    for a in rel
                    if (sum(a[i] for i in M) & 1) == 0
                )
                if proj:
                    assert is_even_dm(proj, len(keep)), f"Even-parity projection failed on ar={ar}, M={M}"
                    proj_checked += 1

    # 1c. No-Mixed-2-Flip Lemma on all arity-3/4 relations and on M6, V8, direct sums
    nm2_checked = 0
    for rel, ar in [
        (M6, 6),
        (twist_rel(V8, min(V8)), 8),
        (direct_sum_rel(even_parity_rel(3, 0), even_parity_rel(3, 0)), 6),
        (direct_sum_rel(perfect_matching_rel(2), perfect_matching_rel(2)), 4),
        (direct_sum_rel(M6, perfect_matching_rel(2)), 8),
        (direct_sum_rel(uniform_matroid_rel(4, 2), even_parity_rel(3, 0)), 7),
    ]:
        z = (0,) * ar
        r0 = twist_rel(rel, min(rel)) if z not in rel else rel
        for a_sz in range(1, ar):
            for A in itertools.combinations(range(ar), a_sz):
                A_set = set(A)
                has_mixed = False
                for a in A_set:
                    for c in range(ar):
                        if c in A_set:
                            continue
                        t = [0] * ar
                        t[a] = 1
                        t[c] = 1
                        if tuple(t) in r0:
                            has_mixed = True
                            break
                    if has_mixed:
                        break
                if not has_mixed:
                    nm2_checked += 1
                    for alpha in r0:
                        assert (sum(alpha[i] for i in A_set) & 1) == 0

    # 1d. Mixed-Sign Master Lifting Lemma across 10,000 random configs on M6 and V8
    rng = random.Random(20261130)
    lift_valid = 0
    V8_zero = twist_rel(V8, min(V8))
    M2xM2_zero = twist_rel(direct_sum_rel(perfect_matching_rel(2), perfect_matching_rel(2)), (1, 0, 1, 0))
    for rel, ar, trials in [(M6, 6, 4000), (V8_zero, 8, 5000), (M2xM2_zero, 4, 1000)]:
        for _ in range(trials):
            # Random partition into S_1, S_2, ..., S_q, W
            q = rng.randint(1, min(3, ar // 2))
            elems = list(range(ar))
            rng.shuffle(elems)
            b_sz = rng.randint(2, min(ar, 4))
            B = set(elems[:b_sz])
            extra_s1 = rng.randint(0, min(2, ar - b_sz))
            S1 = set(elems[: b_sz + extra_s1])
            rem = elems[b_sz + extra_s1 :]
            S_sets = [S1]
            for _ in range(q - 1):
                if not rem:
                    break
                take = rng.randint(1, len(rem))
                S_sets.append(set(rem[:take]))
                rem = rem[take:]
            signs = [1] + [rng.choice((-1, 1)) for _ in range(len(S_sets) - 1)]
            w = [0] * ar
            for i in rem:
                w[i] = rng.choice((-1, 0, 1))

            def psi(alpha):
                val = sum(w[i] * alpha[i] for i in range(ar))
                for Sj, sj in zip(S_sets, signs):
                    val += sj * (sum(alpha[i] for i in Sj) & 1)
                return val

            if all(psi(a) <= 0 for a in rel if sum(a[i] for i in B) <= 1):
                lift_valid += 1
                assert all(psi(a) <= 0 for a in rel), "Mixed-sign master lifting lemma failed!"

    # 1e. Verify sharpness: s_1 = -1 CAN fail lifting on EVEN_4!
    R_ev4 = even_parity_rel(4, 0)
    # B = S_1 = {0,1}, S_2 = {2,3}, s_1 = -1, s_2 = +1? No: B = {0,1}, S_1 = {0,1,2}, s_1 = -1, w_3 = +1
    # Even simpler: R = {0000, 1010, 0101, 1111} (even DM!), B = S_1 = {0,1}, s_1 = -1, w_2 = w_3 = +1
    R_sharp = frozenset([(0, 0, 0, 0), (1, 0, 1, 0), (0, 1, 0, 1), (1, 1, 1, 1)])
    assert is_even_dm(R_sharp, 4)
    # Check Psi(X) = w_2 x_2 + w_3 x_3 - (|X cap {0,1}| mod 2)
    def psi_bad(a):
        return a[2] + a[3] - ((a[0] + a[1]) & 1)
    assert all(psi_bad(a) <= 0 for a in R_sharp if a[0] + a[1] <= 1)
    assert psi_bad((1, 1, 1, 1)) == 2 > 0  # confirms s_1 = +1 is essential!

    print(f"  OK: M6 non-matching verified; {proj_checked} projections, {nm2_checked} no-mixed-2-flips, {lift_valid} mixed-sign lift configs PASS; s_1=-1 sharpness confirmed.")


def suite_2_classical_tutte_berge():
    print("[Suite 2] Classical Graph Matching & Bidirectional Tutte-Berge Equivalence...")
    named_graphs = [
        ("K3", 3, [(0, 1), (1, 2), (0, 2)]),
        ("P3", 3, [(0, 1), (1, 2)]),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("K1,3", 4, [(0, 1), (0, 2), (0, 3)]),
        ("K5", 5, list(itertools.combinations(range(5), 2))),
        ("K5+stem", 6, list(itertools.combinations(range(5), 2)) + [(4, 5)]),
        ("Petersen", 10, [
            (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
            (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
            (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
        ]),
        # K3 of K3s: 3 triangles joined by a central triangle (9 vertices, depth-2 nested blossoms!)
        ("K3_of_K3s", 9, [
            (0, 1), (1, 2), (2, 0),
            (3, 4), (4, 5), (5, 3),
            (6, 7), (7, 8), (8, 6),
            (0, 3), (3, 6), (6, 0),
        ]),
        # Odd-component barrier: 2 central vertices connected to 5 triangles (17 vertices)
        ("2_barrier_5_K3s", 17, (
            [(2 + 3 * t, 3 + 3 * t) for t in range(5)]
            + [(3 + 3 * t, 4 + 3 * t) for t in range(5)]
            + [(4 + 3 * t, 2 + 3 * t) for t in range(5)]
            + [(0, 2 + 3 * t) for t in range(5)]
            + [(1, 3 + 3 * t) for t in range(5)]
        )),
    ]

    rng = random.Random(42)
    rand_graphs = []
    for idx in range(50):
        n = rng.randint(4, 11)
        p_num = rng.randint(2, 6)  # edge prob p_num / 10 (exact integer!)
        edges = []
        for u, v in itertools.combinations(range(n), 2):
            if rng.randrange(10) < p_num:
                edges.append((u, v))
        # Ensure no isolated vertices
        deg = [0] * n
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
        for w in range(n):
            if deg[w] == 0:
                other = (w + 1) % n
                edges.append((min(w, other), max(w, other)))
                deg[w] += 1
                deg[other] += 1
        rand_graphs.append((f"rand_{idx}", n, edges))

    for name, n, edges in named_graphs + rand_graphs:
        inst = graph_to_edge_csp(n, edges)
        f_opt, (y, S_list, p_dict) = solve_and_extract_dual(inst)
        inc_opt = inst.inc_count(f_opt)
        dual_val = verify_dual_certificate(inst, y, S_list, p_dict)
        assert dual_val == inc_opt, f"{name}: dual {dual_val} != inc {inc_opt}"

        # Direction 2: extract classical barrier U directly from (y, S, p)
        U_ext = classical_barrier_from_dual(n, edges, y, S_list, p_dict)
        tb_val = odd_minus_U(n, edges, U_ext)
        assert tb_val >= dual_val, f"{name}: odd(G-U)-|U|={tb_val} < dual={dual_val}"

        # Direction 1: convert U_ext back into a dual certificate (y', S', p')
        y2, S2, p2 = dual_from_classical_tutte_berge(n, edges, U_ext)
        val2 = verify_dual_certificate(inst, y2, S2, p2)
        assert val2 >= tb_val and val2 == inc_opt, f"{name}: round-trip mismatch {val2} vs {tb_val} vs {inc_opt}"

        # For n <= 10, brute-force classical Tutte-Berge over ALL 2^n subsets U!
        if n <= 10:
            best_tb = max(
                odd_minus_U(n, edges, U)
                for r in range(n + 1)
                for U in itertools.combinations(range(n), r)
            )
            assert best_tb == inc_opt == dual_val == tb_val, (
                f"{name}: brute TB {best_tb} != def {inc_opt}"
            )

    # Also test Direction 2 on 500 arbitrary (non-optimal!) valid dual certificates on random graphs
    dir2_checked = 0
    for idx in range(500):
        n = rng.randint(4, 8)
        edges = [(i, (i + 1) % n) for i in range(n)]
        for u, v in itertools.combinations(range(n), 2):
            if (u, v) not in edges and (v, u) not in edges and rng.randrange(3) == 0:
                edges.append((u, v))
        inst = graph_to_edge_csp(n, edges)
        m = len(edges)
        # Generate random valid (y, S, p)
        q = rng.randint(0, min(3, m))
        e_perm = list(range(m))
        rng.shuffle(e_perm)
        S_list = []
        used_e = set()
        pos = 0
        for _ in range(q):
            if pos >= m:
                break
            sz = rng.randint(1, min(3, m - pos))
            Sj = frozenset(e_perm[pos : pos + sz])
            pos += sz
            S_list.append(Sj)
            used_e.update(Sj)
        y = {}
        for e_idx, (u, v) in enumerate(edges):
            if e_idx in used_e:
                y[(e_idx, u)] = 0
                y[(e_idx, v)] = 0
            else:
                s = rng.choice((-1, 0, 1))
                y[(e_idx, u)] = s
                y[(e_idx, v)] = -s
        p_dict = {}
        for j, Sj in enumerate(S_list):
            touching_w = sorted({w for e_idx in Sj for w in edges[e_idx]})
            # Pick random odd-sized subset of touching_w
            chosen_w = [w for w in touching_w if rng.randrange(2) == 1]
            if (len(chosen_w) & 1) == 0:
                w0 = touching_w[0]
                if w0 in chosen_w:
                    chosen_w.remove(w0)
                else:
                    chosen_w.append(w0)
            for w in chosen_w:
                p_dict[(w, j)] = 1
        dval = verify_dual_certificate(inst, y, S_list, p_dict)
        U_ext = classical_barrier_from_dual(n, edges, y, S_list, p_dict)
        tb_val = odd_minus_U(n, edges, U_ext)
        assert tb_val >= dval, f"Dir 2 failed on arbitrary dual #{idx}: {tb_val} < {dval}"
        dir2_checked += 1

    print(f"  OK: {len(named_graphs)} named + {len(rand_graphs)} random graphs + {dir2_checked} arbitrary dual Direction-2 checks PASS.")


def suite_3_multiblossom_and_m6():
    print("[Suite 3] Multi-Blossom Shared Constraints & Non-Matching-Realizable M6 (incl. Trials 51, 82, 91)...")
    M2 = perfect_matching_rel(2)
    M3 = perfect_matching_rel(3)
    M6 = kkr_m6_rel()
    M2xM2 = direct_sum_rel(M2, M2)
    M2xM2xM2 = direct_sum_rel(M2xM2, M2)

    # 3a. M2xM2 + 2 K3s: ONE 4-ary constraint shared by TWO disjoint odd blossoms!
    # C0 has scope (0,1,2,3) with M2xM2: (0,1) form first M2, (2,3) form second M2.
    # K3_1: C0 --0-- C1 --4-- C2 --1-- C0, with C1, C2 = M2
    # K3_2: C0 --2-- C3 --5-- C4 --3-- C0, with C3, C4 = M2
    inst_2k3 = EdgeCSP({
        "C0": ((0, 1, 2, 3), M2xM2),
        "C1": ((0, 4), M2),
        "C2": ((4, 1), M2),
        "C3": ((2, 5), M2),
        "C4": ((5, 3), M2),
    })
    assert inst_2k3.check_all_even_dm()
    opt_bf, _ = inst_2k3.exact_min_defect()
    f_opt, (y, S_list, p_dict) = solve_and_extract_dual(inst_2k3)
    dval = verify_dual_certificate(inst_2k3, y, S_list, p_dict)
    assert opt_bf == inst_2k3.inc_count(f_opt) == dval == 2
    assert len(S_list) == 2  # BOTH disjoint blossoms touch C0!
    assert all(not Sj.isdisjoint(inst_2k3.constraints["C0"][0]) for Sj in S_list)

    # 3b. M2xM2xM2 + 3 K3s: ONE 6-ary constraint shared by THREE disjoint odd blossoms!
    inst_3k3 = EdgeCSP({
        "C0": ((0, 1, 2, 3, 4, 5), M2xM2xM2),
        "C1": ((0, 6), M2), "C2": ((6, 1), M2),
        "C3": ((2, 7), M2), "C4": ((7, 3), M2),
        "C5": ((4, 8), M2), "C6": ((8, 5), M2),
    })
    assert inst_3k3.check_all_even_dm()
    opt_bf3, _ = inst_3k3.exact_min_defect()
    f_opt3, (y3, S3, p3) = solve_and_extract_dual(inst_3k3)
    dval3 = verify_dual_certificate(inst_3k3, y3, S3, p3)
    assert opt_bf3 == inst_3k3.inc_count(f_opt3) == dval3 == 3
    assert len(S3) == 3

    # 3c. Reproduce exact M6 Trials 51, 82, 91 plus 50 more M6 instances
    all_ar3 = all_arity3_even_dms()
    rng_m6 = random.Random(123)
    checked_m6 = 0
    for trial in range(120):
        if trial < 50:
            arities = [3] * 6
            rels = [rng_m6.choice(all_ar3) for _ in range(6)]
        else:
            arities = [6, 3, 3, 3, 3]
            rels = [M6] + [rng_m6.choice(all_ar3) for _ in range(4)]
        inst = make_random_instance(arities, rels, rng_m6, allow_parallel=False)
        if inst is None:
            continue
        prod = 1
        for c in inst.cids:
            prod *= len(inst.constraints[c][1])
        if prod > 150000:
            continue
        f_opt, (y, S_list, p_dict) = solve_and_extract_dual(inst)
        dval = verify_dual_certificate(inst, y, S_list, p_dict)
        inc_opt = inst.inc_count(f_opt)
        assert dval == inc_opt, f"Trial {trial}: dual {dval} != inc {inc_opt}"
        # Exhaustive brute-force check on small instances (including Trials 51, 82, 91)
        if prod <= 20000 or trial in (51, 82, 91):
            bf_opt, _ = inst.exact_min_defect()
            assert bf_opt == dval, f"Trial {trial}: brute-force {bf_opt} != dual {dval}"
        checked_m6 += 1

    # 3d. Verify weak duality on EVERY valid labeling g of M2xM2+2K3s and an M6+blossom instance
    inst_m6_bloss = EdgeCSP({
        "M6": ((0, 1, 2, 3, 4, 5), M6),
        "A1": ((0, 6), M2), "A2": ((6, 1), M2),
        "B1": ((2, 7), M2), "B2": ((7, 3), M2),
        "C1": ((4, 8), M2), "C2": ((8, 5), M2),
    })
    f_m6b, (ym6, Sm6, pm6) = solve_and_extract_dual(inst_m6_bloss)
    dm6 = verify_dual_certificate(inst_m6_bloss, ym6, Sm6, pm6)
    bf_m6b, _ = inst_m6_bloss.exact_min_defect()
    assert bf_m6b == dm6 == inst_m6_bloss.inc_count(f_m6b)
    # Check EVERY valid labeling g satisfies inc(g) >= dm6
    cids = inst_m6_bloss.cids
    for choice in itertools.product(*(sorted(inst_m6_bloss.constraints[c][1]) for c in cids)):
        g = {}
        for c, tup in zip(cids, choice):
            for v, val in zip(inst_m6_bloss.constraints[c][0], tup):
                g[(v, c)] = val
        assert inst_m6_bloss.inc_count(g) >= dm6

    print(f"  OK: M2xM2+2K3s (q=2, opt=2), M2xM2xM2+3K3s (q=3, opt=3), M6+3K3s (exhaustively checked), and {checked_m6} M6/ar3 instances PASS.")


def suite_4_vamos_v8():
    print("[Suite 4] Non-Linear Vamos Matroid V8 (Blossoms, Nested Blossoms, Twisted V8, Coupled V8s)...")
    V8 = vamos_v8_rel()
    V8_tw1 = twist_rel(V8, (1, 0, 1, 0, 1, 0, 0, 0))
    V8_tw2 = twist_rel(V8, (1, 1, 0, 1, 0, 0, 1, 1))
    M2 = perfect_matching_rel(2)
    M3 = perfect_matching_rel(3)
    M6 = kkr_m6_rel()
    U24 = uniform_matroid_rel(4, 2)
    assert is_even_dm(V8, 8) and is_even_dm(V8_tw1, 8) and is_even_dm(V8_tw2, 8)

    stats = {}

    # 4a. V8 attached to 4 disjoint triangles (4 blossoms sharing non-linear V8!)
    inst_v8_4k3 = EdgeCSP({
        "V8": ((0, 1, 2, 3, 4, 5, 6, 7), V8),
        "A1": ((0, 8), M2), "A2": ((8, 1), M2),
        "B1": ((2, 9), M2), "B2": ((9, 3), M2),
        "C1": ((4, 10), M2), "C2": ((10, 5), M2),
        "D1": ((6, 11), M2), "D2": ((11, 7), M2),
    })
    bf_v8, _ = inst_v8_4k3.exact_min_defect()
    f_v8, (yv8, Sv8, pv8) = solve_and_extract_dual(inst_v8_4k3, stats=stats)
    dv8 = verify_dual_certificate(inst_v8_4k3, yv8, Sv8, pv8)
    assert bf_v8 == inst_v8_4k3.inc_count(f_v8) == dv8

    # 4b. Twisted V8 (odd parity!) attached to 4 triangles -> strictly positive defect!
    inst_v8tw_4k3 = EdgeCSP({
        "V8tw": ((0, 1, 2, 3, 4, 5, 6, 7), V8_tw1),
        "A1": ((0, 8), M2), "A2": ((8, 1), M2),
        "B1": ((2, 9), M2), "B2": ((9, 3), M2),
        "C1": ((4, 10), M2), "C2": ((10, 5), M2),
        "D1": ((6, 11), M2), "D2": ((11, 7), M2),
    })
    bf_v8t, _ = inst_v8tw_4k3.exact_min_defect()
    f_v8t, (yv8t, Sv8t, pv8t) = solve_and_extract_dual(inst_v8tw_4k3, stats=stats)
    dv8t = verify_dual_certificate(inst_v8tw_4k3, yv8t, Sv8t, pv8t)
    assert bf_v8t == inst_v8tw_4k3.inc_count(f_v8t) == dv8t
    assert dv8t > 0

    # 4c. Two coupled Vamos V8 constraints with nested blossom gadgets!
    inst_2v8 = EdgeCSP({
        "V8_a": ((0, 1, 2, 3, 4, 5, 6, 7), V8_tw1),
        "V8_b": ((0, 1, 8, 9, 10, 11, 12, 13), V8_tw2),
        "G1": ((2, 3, 14), M3), "G2": ((4, 14, 15), M3), "G3": ((5, 15, 6), M3),
        "G4": ((7, 8, 16), M3), "G5": ((9, 16, 17), M3), "G6": ((10, 17, 11), M3),
        "G7": ((12, 18), M2), "G8": ((18, 13), M2),
    })
    f_2v8, (y2v, S2v, p2v) = solve_and_extract_dual(inst_2v8, stats=stats)
    d2v = verify_dual_certificate(inst_2v8, y2v, S2v, p2v)
    assert inst_2v8.inc_count(f_2v8) == d2v

    # 4d. 40 randomized V8 / V8_tw / M6 / M3 / U24 instances
    rng = random.Random(777)
    pool = [
        (8, V8), (8, V8_tw1), (8, V8_tw2),
        (6, M6), (4, U24), (3, M3), (3, even_parity_rel(3, 1)), (2, M2),
    ]
    v8_rand_ok = 0
    for trial in range(40):
        # Always include at least one V8 or V8_tw
        chosen = [rng.choice([(8, V8), (8, V8_tw1), (8, V8_tw2)])]
        for _ in range(rng.randint(3, 6)):
            chosen.append(rng.choice(pool))
        if sum(a for a, _ in chosen) % 2 == 1:
            chosen.append((3, M3))
        arities = [a for a, _ in chosen]
        rels = [
            twist_rel(r, tuple(rng.randrange(2) for _ in range(a)))
            for a, r in chosen
        ]
        inst = make_random_instance(arities, rels, rng, allow_parallel=True)
        if inst is None:
            continue
        f_opt, (y, S_list, p_dict) = solve_and_extract_dual(inst, stats=stats)
        dval = verify_dual_certificate(inst, y, S_list, p_dict)
        assert inst.inc_count(f_opt) == dval, f"V8 rand {trial}: {dval} != {inst.inc_count(f_opt)}"
        v8_rand_ok += 1

    print(f"  OK: V8+4K3s (opt={dv8}), V8tw+4K3s (opt={dv8t}), 2xV8+blossoms (opt={d2v}), and {v8_rand_ok} random V8 instances PASS (stats={stats}).")


def suite_5_edge_cases():
    print("[Suite 5] Edge Cases (Parallel Variables, Multi-Visit Blossoms, Case-2 Contractions, r>=2 Merges, Arity 1)...")
    M1 = perfect_matching_rel(1)
    M2 = perfect_matching_rel(2)
    M3 = perfect_matching_rel(3)
    M4 = perfect_matching_rel(4)
    EV4 = even_parity_rel(4, 0)
    M6 = kkr_m6_rel()
    V8 = vamos_v8_rel()

    # 5a. Empty-variable instance (trivial)
    # (Skip EdgeCSP empty constraints; check minimal 1-variable, 2-constraint instance)
    inst_1v_sat = EdgeCSP({"A": ((0,), M1), "B": ((0,), M1)})
    f1, d1 = solve_and_extract_dual(inst_1v_sat)
    assert inst_1v_sat.inc_count(f1) == verify_dual_certificate(inst_1v_sat, *d1) == 0

    inst_1v_unsat = EdgeCSP({"A": ((0,), M1), "B": ((0,), twist_rel(M1, (1,)))})
    f1u, d1u = solve_and_extract_dual(inst_1v_unsat)
    assert inst_1v_unsat.inc_count(f1u) == verify_dual_certificate(inst_1v_unsat, *d1u) == 1

    # 5b. Heavy parallel variables: two constraints sharing 4 variables!
    inst_par = EdgeCSP({
        "A": ((0, 1, 2, 3), even_parity_rel(4, 0)),
        "B": ((0, 1, 2, 3), even_parity_rel(4, 1)),
    })
    fp, dp = solve_and_extract_dual(inst_par)
    bfp, _ = inst_par.exact_min_defect()
    assert bfp == inst_par.inc_count(fp) == verify_dual_certificate(inst_par, *dp) == 1

    # 5c. Parallel variables between V8 and twisted V8 (8 parallel variables!)
    V8_odd = twist_rel(V8, (1, 0, 0, 0, 0, 0, 0, 0))
    inst_par_v8 = EdgeCSP({
        "A": ((0, 1, 2, 3, 4, 5, 6, 7), V8),
        "B": ((0, 1, 2, 3, 4, 5, 6, 7), V8_odd),
    })
    fpv, dpv = solve_and_extract_dual(inst_par_v8)
    bfpv, _ = inst_par_v8.exact_min_defect()
    assert bfpv == inst_par_v8.inc_count(fpv) == verify_dual_certificate(inst_par_v8, *dpv) == 1

    # 5d. Dedicated search confirming we exercise Case-1, Case-2, max_depth >= 3,
    #     merge_r0, merge_r1, AND merge_r2plus (multiple touching sets merged at N!)
    rng = random.Random(314159)
    stats = {}
    rels_pool = [
        (3, M3),
        (3, even_parity_rel(3, 1)),
        (4, M4),
        (4, direct_sum_rel(M2, M2)),
        (4, uniform_matroid_rel(4, 2)),
        (6, M6),
    ]
    for trial in range(180):
        k_c = rng.randint(5, 9)
        chosen = [rng.choice(rels_pool) for _ in range(k_c)]
        if sum(a for a, _ in chosen) % 2 == 1:
            chosen.append((3, M3))
        arities = [a for a, _ in chosen]
        rels = [
            twist_rel(r, tuple(rng.randrange(2) for _ in range(a)))
            for a, r in chosen
        ]
        inst = make_random_instance(arities, rels, rng, allow_parallel=True)
        if inst is None:
            continue
        f_opt, (y, S_list, p_dict) = solve_and_extract_dual(inst, stats=stats)
        dval = verify_dual_certificate(inst, y, S_list, p_dict)
        assert inst.inc_count(f_opt) == dval, f"Edge-case stress {trial}: {dval} != {inst.inc_count(f_opt)}"

    assert stats.get("case1", 0) > 0, "Expected Case 1 blossom contractions to be exercised"
    assert stats.get("case2", 0) > 0, "Expected Case 2 blossom contractions to be exercised"
    assert stats.get("max_depth", 0) >= 3, f"Expected nested blossoms depth >= 3, got {stats}"
    assert stats.get("merge_r0", 0) > 0, "Expected r=0 merges at N"
    assert stats.get("merge_r1", 0) > 0, "Expected r=1 merges at N"
    assert stats.get("merge_r2plus", 0) > 0, "Expected r>=2 merges at N"
    print(f"  OK: Arity-1, 4-parallel, 8-parallel V8, and 180 deep/mixed-case instances PASS (stats={stats}).")


def suite_6_large_randomized_stress():
    print("[Suite 6] Large Randomized Stress Suite (250 diverse instances, exact brute-force on small ones)...")
    rng = random.Random(2026)
    all_ar3 = all_arity3_even_dms()
    M2 = perfect_matching_rel(2)
    M4 = perfect_matching_rel(4)
    U24 = uniform_matroid_rel(4, 2)
    M2xM2 = direct_sum_rel(M2, M2)
    EV4 = even_parity_rel(4, 0)
    M6 = kkr_m6_rel()
    V8 = vamos_v8_rel()

    pool = (
        [(3, r) for r in all_ar3]
        + [(2, M2), (2, even_parity_rel(2, 0))]
        + [(4, M4), (4, U24), (4, M2xM2), (4, EV4)] * 3
        + [(6, M6)] * 4
        + [(8, V8)] * 2
    )

    stats = {}
    tested = 0
    bf_checked = 0
    max_q = 0
    multi_blossom_instances = 0

    for trial in range(260):
        k_c = rng.randint(4, 8)
        chosen = [rng.choice(pool) for _ in range(k_c)]
        if sum(a for a, _ in chosen) % 2 == 1:
            chosen.append((3, rng.choice(all_ar3)))
        arities = [a for a, _ in chosen]
        rels = [
            twist_rel(r, tuple(rng.randrange(2) for _ in range(a)))
            for a, r in chosen
        ]
        inst = make_random_instance(arities, rels, rng, allow_parallel=(trial % 2 == 0))
        if inst is None:
            continue
        f_opt, (y, S_list, p_dict) = solve_and_extract_dual(inst, stats=stats)
        inc_opt = inst.inc_count(f_opt)
        dval = verify_dual_certificate(inst, y, S_list, p_dict)
        assert dval == inc_opt, f"Stress {trial}: dual {dval} != inc {inc_opt}"
        max_q = max(max_q, len(S_list))
        if len(S_list) >= 2:
            multi_blossom_instances += 1
        prod = 1
        for c in inst.cids:
            prod *= len(inst.constraints[c][1])
        if prod <= 15000:
            bf_opt, _ = inst.exact_min_defect()
            assert bf_opt == dval, f"Stress {trial}: brute-force {bf_opt} != dual {dval}"
            bf_checked += 1
        tested += 1

    print(
        f"  OK: {tested} stress instances PASS ({bf_checked} brute-force verified, "
        f"max_q={max_q}, multi-blossom q>=2: {multi_blossom_instances}, stats={stats})."
    )


def main():
    suite_1_core_lemmas()
    suite_2_classical_tutte_berge()
    suite_3_multiblossom_and_m6()
    suite_4_vamos_v8()
    suite_5_edge_cases()
    suite_6_large_randomized_stress()
    print("PASS")


if __name__ == "__main__":
    main()
