#!/usr/bin/env python3
"""Exact zero-float verifier for K x^delta Alt(1) and K x^delta DAlt(1) in EXPTIME.

Implements the exact quasimodel decision algorithm from PROOF.md Section 3,
explicit finite delta-product countermodel reconstruction from Section 4
(satisfying W_h^* = W_v^* and exact id semantics), and checks:
  suite_0_ast_audit                 : zero float/complex/div/pow/mod/eval/exec
  suite_1_diagnostic_formulas       : 12 curated diagnostic formulas incl. Alt(1) vs
                                      Alt(2), DAlt(1) vs Alt(1), 1-cycle vs 2-chain,
                                      dead vs trunc, cross-diagonal, delta-free, tauts
  suite_2_exhaustive_vs_bruteforce  : exact agreement vs brute-force small delta-product
                                      model enumeration on random formulas (both Alt(1)
                                      and DAlt(1)), plus direct eval_model check of every
                                      reconstructed countermodel
  suite_3_completeness_on_random    : random delta-product models (incl. W_h != W_v,
                                      lasso/dead/trunc, r_h outside V) verifying the
                                      extracted skeleton/I/types survive elimination
                                      (T_real <= T*, A1, A2) and reconstruct a refutation
"""

import ast
import itertools
import os
import random

# Formula AST (base grammar + sugar helpers):
#   ("p", name)
#   ("delta",)
#   ("not", a)
#   ("and", a, b)
#   ("Bh", a)
#   ("Bv", a)


def P(name):
    return ("p", name)


DELTA = ("delta",)


def NOT(a):
    return ("not", a)


def AND(a, b):
    return ("and", a, b)


def OR(a, b):
    return NOT(AND(NOT(a), NOT(b)))


def IMP(a, b):
    return OR(NOT(a), b)


def BH(a):
    return ("Bh", a)


def BV(a):
    return ("Bv", a)


def DH(a):
    return NOT(BH(NOT(a)))


def DV(a):
    return NOT(BV(NOT(a)))


TOP = OR(DELTA, NOT(DELTA))
BOT = AND(DELTA, NOT(DELTA))


def collect_sub(phi):
    seen = {}
    order = []

    def rec(f):
        if f in seen:
            return
        op = f[0]
        if op == "not" or op == "Bh" or op == "Bv":
            rec(f[1])
        elif op == "and":
            rec(f[1])
            rec(f[2])
        seen[f] = len(order)
        order.append(f)

    rec(phi)
    return order, seen


def calc_vd(order):
    vd = {}
    for f in order:
        op = f[0]
        if op == "p" or op == "delta":
            vd[f] = 0
        elif op == "not" or op == "Bh":
            vd[f] = vd[f[1]]
        elif op == "and":
            a = vd[f[1]]
            b = vd[f[2]]
            vd[f] = a if a >= b else b
        elif op == "Bv":
            vd[f] = vd[f[1]] + 1
        else:
            raise ValueError(op)
    return vd


def skeletons(d, serial):
    out = []
    for ell in range(d + 1):
        for c in range(ell + 1):
            out.append((ell, "lasso", c))
        if not serial:
            out.append((ell, "dead", None))
    out.append((d, "trunc", None))
    return out


def succ_fn(skel, j):
    ell, kind, c = skel
    if j < ell:
        return j + 1
    if kind == "lasso":
        return c
    return None


def slice_indices(order, vd, skel):
    ell, kind, _c = skel
    d = vd[order[-1]]
    res = []
    for j in range(ell + 1):
        if kind == "trunc":
            bound = d - j
            res.append([idx for idx, f in enumerate(order) if vd[f] <= bound])
        else:
            res.append(list(range(len(order))))
    return res


def enumerate_local_slice_types(order, idx_map, slice_idxs, delta_idx, allow_delta, dead_end):
    """Return all propositionally coherent subsets (as bitmasks over order) for one row j."""
    active = set(slice_idxs)
    # Free atoms in this slice: propositional variables and possibly delta
    atoms = [i for i in slice_idxs if order[i][0] == "p" or order[i][0] == "Bh" or order[i][0] == "Bv"]
    if dead_end:
        # Bv chi MUST hold when there is no vertical successor
        forced_true = {i for i in slice_idxs if order[i][0] == "Bv"}
        free = [i for i in atoms if i not in forced_true]
    else:
        forced_true = set()
        free = atoms

    # Delta is fixed to allow_delta if present in active
    delta_in = delta_idx is not None and delta_idx in active
    result = []
    count = 1 << len(free)
    for bits in range(count):
        mask = 0
        for pos, i in enumerate(free):
            if (bits >> pos) & 1:
                mask |= 1 << i
        for i in forced_true:
            mask |= 1 << i
        if delta_in and allow_delta:
            mask |= 1 << delta_idx
        # Propagate not and and in topological order (slice_idxs is already ordered)
        for i in slice_idxs:
            f = order[i]
            op = f[0]
            if op == "not":
                if not ((mask >> idx_map[f[1]]) & 1):
                    mask |= 1 << i
            elif op == "and":
                if ((mask >> idx_map[f[1]]) & 1) and ((mask >> idx_map[f[2]]) & 1):
                    mask |= 1 << i
        result.append(mask)
    return result


def precompute_bh_info(order, idx_map, slices):
    info = []
    for sl in slices:
        row = []
        for i in sl:
            f = order[i]
            if f[0] == "Bh":
                row.append((i, idx_map[f[1]]))
        info.append(row)
    return info


def build_column_types(order, idx_map, vd, skel):
    """Return (diag_types_by_i, off_types, slices) as tuples of row-bitmasks.

    Propagates Bv coherence immediately backwards along chains so only p/Bh atoms branch.
    """
    ell, kind, _c = skel
    slices = slice_indices(order, vd, skel)
    delta_idx = idx_map.get(DELTA)
    # Precompute Bv pairs on each row j
    bv_pairs = []
    for j in range(ell + 1):
        sj = succ_fn(skel, j)
        pairs_j = []
        if sj is not None:
            for i in slices[j]:
                f = order[i]
                if f[0] == "Bv":
                    pairs_j.append((i, idx_map[f[1]], sj))
        bv_pairs.append(pairs_j)

    def build_for_tag(tag):
        cols = []
        chosen = [0] * (ell + 1)

        def dfs_rev(j):
            if j < 0:
                cols.append(tuple(chosen))
                return
            sl = slices[j]
            allow_d = tag is not None and j == tag
            delta_in = delta_idx is not None and delta_idx in sl
            dead_end = kind == "dead" and j == ell
            sj = succ_fn(skel, j)
            # Determine which Bv indices are forced (either dead_end or succ(j) > j already assigned)
            forced_bv = {}
            free_bv = []
            for i in sl:
                f = order[i]
                if f[0] == "Bv":
                    if dead_end:
                        forced_bv[i] = True
                    elif sj is not None and sj > j:
                        ch_i = idx_map[f[1]]
                        forced_bv[i] = bool((chosen[sj] >> ch_i) & 1)
                    else:
                        free_bv.append(i)
            free_atoms = [i for i in sl if order[i][0] == "p" or order[i][0] == "Bh"] + free_bv
            count = 1 << len(free_atoms)
            for bits in range(count):
                mask = 0
                for pos, i in enumerate(free_atoms):
                    if (bits >> pos) & 1:
                        mask |= 1 << i
                for i, val in forced_bv.items():
                    if val:
                        mask |= 1 << i
                if delta_in and allow_d:
                    mask |= 1 << delta_idx
                for i in sl:
                    f = order[i]
                    op = f[0]
                    if op == "not":
                        if not ((mask >> idx_map[f[1]]) & 1):
                            mask |= 1 << i
                    elif op == "and":
                        if ((mask >> idx_map[f[1]]) & 1) and ((mask >> idx_map[f[2]]) & 1):
                            mask |= 1 << i
                chosen[j] = mask
                # If lasso closing row j == ell, check back-edge against chosen[c] later (when j == c is assigned)
                # For any row jj >= j whose succ is j (i.e. lasso back-edge ell -> c), check now
                ok = True
                if kind == "lasso" and sj is not None and sj < j:
                    pass
                if kind == "lasso" and j == _c:
                    mell = chosen[ell]
                    for bv_i, ch_i, _ in bv_pairs[ell]:
                        if ((mell >> bv_i) & 1) != ((mask >> ch_i) & 1):
                            ok = False
                            break
                if ok:
                    dfs_rev(j - 1)

        dfs_rev(ell)
        return cols

    diag = [build_for_tag(i) for i in range(ell + 1)]
    off = build_for_tag(None)
    return diag, off, slices


def compat(t1, t2, bh_info):
    for j in range(len(t1)):
        m1 = t1[j]
        m2 = t2[j]
        for bh_i, ch_i in bh_info[j]:
            if ((m1 >> bh_i) & 1) and not ((m2 >> ch_i) & 1):
                return False
    return True


def build_bitmask_tables(all_types, bh_info):
    """Precompute exact integer bitmasks for O(1) witness checks."""
    n = len(all_types)
    # req_mask[j][ch_i]: bitmask of types containing ch_i at row j
    # ref_mask[j][ch_i]: bitmask of types NOT containing ch_i at row j
    ell1 = len(bh_info)
    ref_masks = [{} for _ in range(ell1)]
    req_masks = [{} for _ in range(ell1)]
    all_bits = (1 << n) - 1
    for j in range(ell1):
        for _bh_i, ch_i in bh_info[j]:
            if ch_i not in req_masks[j]:
                rm = 0
                for idx, t in enumerate(all_types):
                    if (t[j] >> ch_i) & 1:
                        rm |= 1 << idx
                req_masks[j][ch_i] = rm
                ref_masks[j][ch_i] = all_bits ^ rm
    # compat_mask[idx]: bitmask of sigma indices s such that all_types[idx] => all_types[s]
    compat_mask = []
    # needs_list[idx]: list of ref_mask ints required by diamonds of all_types[idx]
    needs_list = []
    for t in all_types:
        cm = all_bits
        needs = []
        for j in range(ell1):
            mj = t[j]
            for bh_i, ch_i in bh_info[j]:
                if (mj >> bh_i) & 1:
                    cm &= req_masks[j][ch_i]
                else:
                    needs.append(ref_masks[j][ch_i])
        compat_mask.append(cm)
        needs_list.append(needs)
    return compat_mask, needs_list


def eliminate_off_fast(off_offset, off_count, diag_mask, compat_mask, needs_list):
    t_mask = ((1 << off_count) - 1) << off_offset
    while True:
        pool = diag_mask | t_mask
        new_t = 0
        rem = t_mask
        while rem:
            lsb = rem & -rem
            rem ^= lsb
            idx = lsb.bit_length() - 1
            cm_pool = compat_mask[idx] & pool
            ok = True
            for refm in needs_list[idx]:
                if not (cm_pool & refm):
                    ok = False
                    break
            if ok:
                new_t |= lsb
        if new_t == t_mask:
            return t_mask
        t_mask = new_t


def eliminate_off(off_types, diag_sel, bh_info):
    """Reference list-based elimination (kept for suite_3 clarity)."""
    T = list(off_types)
    while True:
        pool = diag_sel + T
        new_T = []
        changed = False
        for t in T:
            ok = True
            for j in range(len(t)):
                mj = t[j]
                for bh_i, ch_i in bh_info[j]:
                    if not ((mj >> bh_i) & 1):
                        found = False
                        for sig in pool:
                            if not ((sig[j] >> ch_i) & 1) and compat(t, sig, bh_info):
                                found = True
                                break
                        if not found:
                            ok = False
                            break
                if not ok:
                    break
            if ok:
                new_T.append(t)
            else:
                changed = True
        T = new_T
        if not changed:
            return T


def check_accept(phi_idx, diag_sel, T_star, bh_info):
    pool = diag_sel + T_star
    for t in diag_sel:
        for j in range(len(t)):
            mj = t[j]
            for bh_i, ch_i in bh_info[j]:
                if not ((mj >> bh_i) & 1):
                    found = False
                    for sig in pool:
                        if not ((sig[j] >> ch_i) & 1) and compat(t, sig, bh_info):
                            found = True
                            break
                    if not found:
                        return False
    for sig in pool:
        if not ((sig[0] >> phi_idx) & 1):
            return True
    return False


def decide_k_dprod_alt1(phi, serial=False, return_witness=False):
    """Return True iff phi is VALID in K x^delta Alt(1) (or DAlt(1) if serial=True).

    If return_witness=True, returns (is_valid, witness_or_None).
    """
    order, idx_map = collect_sub(phi)
    vd = calc_vd(order)
    d = vd[phi]
    phi_idx = idx_map[phi]

    for skel in skeletons(d, serial):
        ell, _kind, _c = skel
        diag_by_i, off_types, slices = build_column_types(order, idx_map, vd, skel)
        bh_info = precompute_bh_info(order, idx_map, slices)
        # Flatten all types into one indexed array for O(1) bitmask operations
        all_types = []
        diag_indices = []
        for i in range(ell + 1):
            base = len(all_types)
            all_types.extend(diag_by_i[i])
            diag_indices.append(list(range(base, len(all_types))))
        off_offset = len(all_types)
        off_count = len(off_types)
        all_types.extend(off_types)
        compat_mask, needs_list = build_bitmask_tables(all_types, bh_info)
        # Precompute root refutation bitmask
        root_ref_mask = 0
        for idx, t in enumerate(all_types):
            if not ((t[0] >> phi_idx) & 1):
                root_ref_mask |= 1 << idx

        # Precompute for each type whether it can realize its own diamonds inside pool_all
        # (fast exact pruning: if a diag type fails even against all types, skip it)
        all_diag_bits = (1 << off_offset) - 1
        off_all_bits = ((1 << off_count) - 1) << off_offset

        for imask in range(1 << (ell + 1)):
            i_list = [i for i in range(ell + 1) if (imask >> i) & 1]
            if any(len(diag_indices[i]) == 0 for i in i_list):
                continue
            for combo in itertools.product(*(diag_indices[i] for i in i_list)):
                diag_mask = 0
                for idx in combo:
                    diag_mask |= 1 << idx
                # Quick exact filter: check (A1) against full off_all_bits before iterating
                pool0 = diag_mask | off_all_bits
                a1_ok = True
                for idx in combo:
                    cm_p = compat_mask[idx] & pool0
                    for refm in needs_list[idx]:
                        if not (cm_p & refm):
                            a1_ok = False
                            break
                    if not a1_ok:
                        break
                if not a1_ok:
                    continue
                t_mask = eliminate_off_fast(off_offset, off_count, diag_mask, compat_mask, needs_list)
                pool = diag_mask | t_mask
                if not (pool & root_ref_mask):
                    continue
                ok_a1 = True
                for idx in combo:
                    cm_p = compat_mask[idx] & pool
                    for refm in needs_list[idx]:
                        if not (cm_p & refm):
                            ok_a1 = False
                            break
                    if not ok_a1:
                        break
                if ok_a1:
                    if return_witness:
                        diag_sel = [all_types[idx] for idx in combo]
                        T_star = []
                        rem = t_mask
                        while rem:
                            lsb = rem & -rem
                            rem ^= lsb
                            T_star.append(all_types[lsb.bit_length() - 1])
                        return False, (order, idx_map, vd, skel, i_list, diag_sel, T_star, bh_info)
                    return False
    if return_witness:
        return True, None
    return True


def reconstruct_model(witness, serial):
    """Construct exact finite delta-product countermodel M* with W_h^* = W_v^*."""
    order, idx_map, _vd, skel, i_list, diag_sel, T_star, bh_info = witness
    ell, kind, c = skel
    # Points: 0..ell are y_0..y_ell; ell+1.. are w_tau for tau in T_star
    y_pts = list(range(ell + 1))
    w_pts = [ell + 1 + k for k in range(len(T_star))]
    Wh = y_pts + w_pts
    Wv = list(Wh)  # exact equal-domain W_h^* = W_v^*

    tp = {}
    for i, t in zip(i_list, diag_sel):
        tp[i] = t
    for w, t in zip(w_pts, T_star):
        tp[w] = t
    W_act = list(i_list) + w_pts

    Rh = {u: set() for u in Wh}
    for u in W_act:
        for u2 in W_act:
            if compat(tp[u], tp[u2], bh_info):
                Rh[u].add(u2)

    Rv = {y: set() for y in Wv}
    for j in range(ell):
        Rv[j].add(j + 1)
    if kind == "lasso":
        Rv[ell].add(c)
    elif kind == "trunc" and serial:
        Rv[ell].add(ell)
    if serial:
        for w in w_pts:
            Rv[w].add(w)

    # Check Alt(1) / DAlt(1)
    for y in Wv:
        deg = len(Rv[y])
        assert deg <= 1
        if serial:
            assert deg == 1

    nu = {}
    for idx, f in enumerate(order):
        if f[0] == "p":
            name = f[1]
            s = nu.setdefault(name, set())
            for u in W_act:
                tu = tp[u]
                for j in y_pts:
                    if (tu[j] >> idx) & 1:
                        s.add((u, j))

    # Pick root u0 in W_act refuting phi at (u0, 0)
    phi_idx = idx_map[order[-1]]
    u0 = None
    for u in W_act:
        if not ((tp[u][0] >> phi_idx) & 1):
            u0 = u
            break
    assert u0 is not None
    return Wh, Rh, Wv, Rv, nu, (u0, 0)


def eval_model(Wh, Rh, Wv, Rv, nu, phi):
    """Exact model checker on F_h x^delta F_v with id = {(x,x) : x in Wh & Wv}."""
    id_set = set(Wh) & set(Wv)
    cache = {}

    def truth_set(f):
        if f in cache:
            return cache[f]
        op = f[0]
        if op == "p":
            s = nu.get(f[1], set())
            res = {(x, y) for x in Wh for y in Wv if (x, y) in s}
        elif op == "delta":
            res = {(x, x) for x in id_set}
        elif op == "not":
            sub = truth_set(f[1])
            res = {(x, y) for x in Wh for y in Wv if (x, y) not in sub}
        elif op == "and":
            res = truth_set(f[1]) & truth_set(f[2])
        elif op == "Bh":
            sub = truth_set(f[1])
            res = set()
            for x in Wh:
                succs = Rh[x]
                for y in Wv:
                    if all((x2, y) in sub for x2 in succs):
                        res.add((x, y))
        elif op == "Bv":
            sub = truth_set(f[1])
            res = set()
            for y in Wv:
                succs = Rv[y]
                for x in Wh:
                    if all((x, y2) in sub for y2 in succs):
                        res.add((x, y))
        else:
            raise ValueError(op)
        cache[f] = res
        return res

    return truth_set(phi)


def is_sat_alt_k(phi, k_bound, max_h=3, max_v=3, serial=False):
    """Brute-force check if NOT phi is satisfiable on small F_h x^delta F_v with deg(Rv) <= k_bound."""
    order, _ = collect_sub(phi)
    props = sorted({f[1] for f in order if f[0] == "p"})
    for nh in range(1, max_h + 1):
        Wh = list(range(nh))
        h_pairs = [(a, b) for a in Wh for b in Wh]
        for h_mask in range(1 << len(h_pairs)):
            Rh = {a: set() for a in Wh}
            for bit, (a, b) in enumerate(h_pairs):
                if (h_mask >> bit) & 1:
                    Rh[a].add(b)
            for nv in range(1, max_v + 1):
                Wv = list(range(nv))
                # Row choices for each y in Wv with deg <= k_bound (and >=1 if serial)
                row_choices = []
                for _y in Wv:
                    opts = []
                    for rlen in range(1 if serial else 0, min(k_bound, nv) + 1):
                        for comb in itertools.combinations(Wv, rlen):
                            opts.append(comb)
                    row_choices.append(opts)
                for rv_tup in itertools.product(*row_choices):
                    Rv = {y: set(rv_tup[y]) for y in Wv}
                    # Enumerate valuations over Wh x Wv
                    grid = [(x, y) for x in Wh for y in Wv]
                    if not props:
                        nu_list = [{}]
                    else:
                        total_bits = len(props) * len(grid)
                        if total_bits > 8:
                            continue
                        nu_list = []
                        for vmask in range(1 << total_bits):
                            nu = {}
                            pos = 0
                            for pname in props:
                                s = set()
                                for pt in grid:
                                    if (vmask >> pos) & 1:
                                        s.add(pt)
                                    pos += 1
                                nu[pname] = s
                            nu_list.append(nu)
                    for nu in nu_list:
                        ts = eval_model(Wh, Rh, Wv, Rv, nu, phi)
                        if len(ts) < len(grid):
                            return True
    return False


def suite_0_ast_audit():
    here = os.path.abspath(__file__)
    with open(here, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=here)
    bad = []
    banned_ops = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
    banned_names = {"float", "complex", "Decimal", "Fraction", "eval", "exec", "compile", "round"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            bad.append(("const", node.lineno, type(node.value).__name__))
        elif isinstance(node, banned_ops):
            bad.append(("op", node.lineno, type(node).__name__))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.ImportFrom) and node.module in {"decimal", "fractions", "math"}:
            bad.append(("import", node.lineno, node.module))
    print(f"AST_BAD: {bad}")
    assert bad == []
    print("PASS suite_0_ast_audit")


def suite_1_diagnostic_formulas():
    a, b, p = P("a"), P("b"), P("p")
    # Note: decide_k_dprod_alt1(NOT(psi)) returns False iff psi is SAT in K x^delta (D)Alt(1)!
    cases = [
        ("taut_lem", OR(DELTA, NOT(DELTA)), True, True),
        ("taut_alt1_axiom", OR(BV(p), BV(NOT(p))), True, True),
        ("taut_dalt1_serial", NOT(BV(BOT)), False, True),
        ("sat_delta_Dh_delta", NOT(AND(DELTA, DH(DELTA))), False, False),
        ("sat_delta_Bh_nd_Dh_top", NOT(AND(AND(DELTA, BH(NOT(DELTA))), DH(TOP))), False, False),
        ("sat_delta_Dv_delta", NOT(AND(DELTA, DV(DELTA))), False, False),
        ("sat_2cycle_delta", NOT(AND(AND(DELTA, DV(NOT(DELTA))), DV(DV(DELTA)))), False, False),
        ("sat_cross_diag", NOT(AND(DELTA, DV(AND(NOT(DELTA), DH(AND(DELTA, DH(AND(NOT(DELTA), DV(DELTA))))))))), False, False),
        (
            "unsat_alt1_sat_alt2",
            NOT(AND(AND(DELTA, DH(AND(p, DV(DELTA)))), DH(AND(NOT(p), DV(DELTA))))),
            True,
            True,
        ),
        (
            "sat_2chain_diff_y1_y2",
            NOT(AND(AND(DELTA, DH(AND(p, DV(DELTA)))), DH(AND(NOT(p), DV(AND(NOT(DELTA), DV(DELTA))))))),
            False,
            False,
        ),
        (
            "sat_chain_d_dead_vs_serial",
            NOT(AND(AND(DELTA, DV(p)), BV(BV(BOT)))),
            False,
            True,
        ),
        (
            "sat_delta_free_K_modal",
            NOT(AND(DH(p), DH(NOT(p)))),
            False,
            False,
        ),
    ]
    for name, phi, exp_alt1, exp_dalt1 in cases:
        v1, w1 = decide_k_dprod_alt1(phi, serial=False, return_witness=True)
        v2, w2 = decide_k_dprod_alt1(phi, serial=True, return_witness=True)
        assert v1 == exp_alt1, f"{name} Alt(1): got {v1}, expected {exp_alt1}"
        assert v2 == exp_dalt1, f"{name} DAlt(1): got {v2}, expected {exp_dalt1}"
        if not v1:
            Wh, Rh, Wv, Rv, nu, root = reconstruct_model(w1, serial=False)
            assert Wh == Wv
            assert root not in eval_model(Wh, Rh, Wv, Rv, nu, phi), f"{name} Alt(1) model failed!"
        if not v2:
            Wh, Rh, Wv, Rv, nu, root = reconstruct_model(w2, serial=True)
            assert Wh == Wv
            assert root not in eval_model(Wh, Rh, Wv, Rv, nu, phi), f"{name} DAlt(1) model failed!"
    # Also confirm unsat_alt1_sat_alt2 IS satisfiable in K x^delta Alt(2)!
    psi_alt2 = NOT(AND(AND(DELTA, DH(AND(p, DV(DELTA)))), DH(AND(NOT(p), DV(DELTA)))))
    assert is_sat_alt_k(psi_alt2, k_bound=2, max_h=3, max_v=3, serial=False) is True
    # Confirm unsat_alt1_sat_alt2 is NOT sat in Alt(1) on small models
    assert is_sat_alt_k(psi_alt2, k_bound=1, max_h=3, max_v=3, serial=False) is False
    print(f"STATS suite_1: cases={len(cases)} alt2_sep=PASS")
    print("PASS suite_1_diagnostic_formulas")


def gen_formula(rng, depth, max_vd):
    if depth == 0:
        return rng.choice([P("p"), DELTA])
    choices = ["not", "and", "Bh"]
    if max_vd > 0:
        choices.append("Bv")
    op = rng.choice(choices)
    if op == "not":
        return NOT(gen_formula(rng, depth - 1, max_vd))
    if op == "and":
        return AND(gen_formula(rng, depth - 1, max_vd), gen_formula(rng, depth - 1, max_vd))
    if op == "Bh":
        return BH(gen_formula(rng, depth - 1, max_vd))
    return BV(gen_formula(rng, depth - 1, max_vd - 1))


def suite_2_exhaustive_vs_bruteforce():
    # For small formulas (1 prop, vd <= 2), verify:
    #   (a) whenever brute force finds a countermodel, decide_k_dprod_alt1 returns False (completeness)
    #   (b) whenever decide_k_dprod_alt1 returns False, reconstruct_model gives a verified finite countermodel (soundness)
    #   (c) whenever decide_k_dprod_alt1 returns True, brute force agrees (no countermodel)
    # Mix random formulas with modal/Alt(1)/DAlt(1) axiom instances so both valid and non-valid are stressed!
    rng = random.Random(150902060)
    tested = 0
    valid_cnt = 0
    nonvalid_cnt = 0
    pool_valid = []
    for _ in range(40):
        f1 = gen_formula(rng, 1, 1)
        f2 = gen_formula(rng, 1, 0)
        pool_valid.append(rng.choice([
            f1,
            OR(f1, NOT(f1)),
            IMP(DV(f2), BV(f2)),
            IMP(BV(f2), DV(f2)),
            IMP(BH(IMP(f2, DELTA)), IMP(BH(f2), BH(DELTA))),
            IMP(BV(IMP(f2, DELTA)), IMP(BV(f2), BV(DELTA))),
        ]))
    pool_rand = [gen_formula(rng, rng.randint(1, 2), rng.randint(0, 2)) for _ in range(40)]
    for phi in pool_rand + pool_valid:
        order, _ = collect_sub(phi)
        if len(order) > 12:
            continue
        tested += 1
        for serial in (False, True):
            v, w = decide_k_dprod_alt1(phi, serial=serial, return_witness=True)
            if v:
                valid_cnt += 1
                if len(order) <= 7:
                    assert is_sat_alt_k(phi, k_bound=1, max_h=2, max_v=2, serial=serial) is False, (
                        f"Completeness bug on {phi} serial={serial}"
                    )
            else:
                nonvalid_cnt += 1
                Wh, Rh, Wv, Rv, nu, root = reconstruct_model(w, serial=serial)
                assert Wh == Wv
                assert root not in eval_model(Wh, Rh, Wv, Rv, nu, phi), (
                    f"Soundness bug on {phi} serial={serial}"
                )
    print(f"STATS suite_2: formulas={tested} valid={valid_cnt} nonvalid={nonvalid_cnt}")
    assert tested >= 40 and valid_cnt >= 10 and nonvalid_cnt >= 10
    print("PASS suite_2_exhaustive_vs_bruteforce")


def extract_and_check_completeness(Wh, Rh, Wv, Rv, nu, phi, r_h, r_v, serial):
    """Extract (S, I, (tau_yi), T_real) from an arbitrary model refuting phi at (r_h, r_v)
    and verify T_real <= T*, (A1), (A2), and reconstructed model soundness."""
    order, idx_map = collect_sub(phi)
    vd = calc_vd(order)
    d = vd[phi]
    phi_idx = idx_map[phi]

    # Build vertical skeleton y_0..y_ell
    ys = [r_v]
    while True:
        k = len(ys) - 1
        if k == d:
            skel = (d, "trunc", None)
            break
        succs = list(Rv[ys[k]])
        assert len(succs) <= 1
        if not succs:
            assert not serial
            skel = (k, "dead", None)
            break
        nxt = succs[0]
        if nxt in ys:
            skel = (k, "lasso", ys.index(nxt))
            break
        ys.append(nxt)

    slices = slice_indices(order, vd, skel)
    bh_info = precompute_bh_info(order, idx_map, slices)
    diag_by_i, off_types, _ = build_column_types(order, idx_map, vd, skel)

    # Full truth sets on M
    ts = {f: eval_model(Wh, Rh, Wv, Rv, nu, f) for f in order}
    assert (r_h, r_v) not in ts[phi]

    def col_type(x):
        rows = []
        for j, yj in enumerate(ys):
            m = 0
            for idx in slices[j]:
                if (x, yj) in ts[order[idx]]:
                    m |= 1 << idx
            rows.append(m)
        return tuple(rows)

    y_set = set(ys)
    i_list = [i for i, yi in enumerate(ys) if yi in Wh]
    diag_sel = []
    for i in i_list:
        ti = col_type(ys[i])
        assert ti in diag_by_i[i], f"extracted diag type missing for i={i}"
        diag_sel.append(ti)

    T_real = []
    for x in Wh:
        if x not in y_set:
            tx = col_type(x)
            assert tx in off_types, "extracted off type missing"
            if tx not in T_real:
                T_real.append(tx)

    T_star = eliminate_off(off_types, diag_sel, bh_info)
    T_star_set = set(T_star)
    for tx in T_real:
        assert tx in T_star_set, "T_real not contained in T*!"
    assert check_accept(phi_idx, diag_sel, T_star, bh_info), "Extracted witness failed A1/A2!"
    witness = (order, idx_map, vd, skel, i_list, diag_sel, T_star, bh_info)
    Wh2, Rh2, Wv2, Rv2, nu2, root2 = reconstruct_model(witness, serial=serial)
    assert Wh2 == Wv2
    assert root2 not in eval_model(Wh2, Rh2, Wv2, Rv2, nu2, phi)
    return skel[1]


def suite_3_completeness_on_random():
    rng = random.Random(20160601)
    kinds_seen = set()
    diff_domain_seen = 0
    root_outside_seen = 0
    checked = 0
    for _ in range(150):
        serial = rng.choice([False, True])
        # Deliberately test unequal domains Wh != Wv (with arbitrary overlapping labels)
        wh_start = rng.randint(0, 3)
        wh_len = rng.randint(2, 5)
        Wh = list(range(wh_start, wh_start + wh_len))
        wv_len = rng.randint(2, 5)
        Wv = list(range(0, wv_len))
        Rh = {x: {x2 for x2 in Wh if rng.randint(0, 2) == 0} for x in Wh}
        Rv = {}
        for y in Wv:
            if serial or rng.randint(0, 3) != 0:
                Rv[y] = {rng.choice(Wv)}
            else:
                Rv[y] = set()
        nu = {"p": {(x, y) for x in Wh for y in Wv if rng.randint(0, 1) == 0}}
        phi = gen_formula(rng, 2, rng.randint(0, 2))
        ts = eval_model(Wh, Rh, Wv, Rv, nu, phi)
        refuters = [(x, y) for x in Wh for y in Wv if (x, y) not in ts]
        if not refuters:
            continue
        r_h, r_v = rng.choice(refuters)
        order, _ = collect_sub(phi)
        if len(order) > 5:
            continue
        kind = extract_and_check_completeness(Wh, Rh, Wv, Rv, nu, phi, r_h, r_v, serial)
        kinds_seen.add(kind)
        if set(Wh) != set(Wv):
            diff_domain_seen += 1
        if r_h not in set(Wv):
            root_outside_seen += 1
        checked += 1
    print(
        f"STATS suite_3: checked={checked} kinds={sorted(kinds_seen)} "
        f"diff_dom={diff_domain_seen} rh_outside_Wv={root_outside_seen}"
    )
    assert checked >= 60
    assert kinds_seen == {"lasso", "dead", "trunc"}
    assert diff_domain_seen >= 10 and root_outside_seen >= 5
    print("PASS suite_3_completeness_on_random")


def main():
    suite_0_ast_audit()
    suite_1_diagnostic_formulas()
    suite_2_exhaustive_vs_bruteforce()
    suite_3_completeness_on_random()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
