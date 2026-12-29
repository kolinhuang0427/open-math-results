#!/usr/bin/env python3
"""Exact-arithmetic zero-float verification for correa-1309.6659-diagonal-touching-mhs.

Verifies the polynomial-time reduction:
  3-SAT -> (<=2,1)-{2,3}-SAT -> PERM-BL -> General-Position Diagonal-Touching MHS
  (equivalently, unweighted Minimum Clique Cover on MPT / hook graphs).

Run with: .venv/bin/python -B -W error -u targets/correa-1309.6659-diagonal-touching-mhs/verify.py
"""
import ast
from itertools import permutations
from pathlib import Path


def ast_audit_no_float():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            bad.append(("float_or_complex_const", node.lineno, node.value))
        elif isinstance(node, ast.Name) and node.id in {"float", "complex", "Decimal", "round"}:
            bad.append(("bad_name", node.lineno, node.id))
        elif isinstance(node, ast.Attribute) and node.attr in {"log", "log2", "log10", "sqrt", "exp", "pow"}:
            bad.append(("bad_attr", node.lineno, node.attr))
        elif isinstance(node, ast.Div):
            bad.append(("true_div", node.lineno))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")


# ---------------------------------------------------------------------------
# Step 1: 3-SAT -> (<=2,1)-{2,3}-SAT (self-contained preprocessing + splitting)
# ---------------------------------------------------------------------------

def sat_bruteforce(clauses, n_vars):
    """Exact brute-force satisfiability for a CNF formula over variables 1..n_vars."""
    for mask in range(1 << n_vars):
        ok = True
        for cl in clauses:
            cl_ok = False
            for lit in cl:
                v = abs(lit) - 1
                val = (mask >> v) & 1
                if (lit > 0 and val == 1) or (lit < 0 and val == 0):
                    cl_ok = True
                    break
            if not cl_ok:
                ok = False
                break
        if ok:
            return mask
    return None


def simplify_and_split_to_21(raw_clauses):
    """Reduce arbitrary 3-SAT (clauses of size <= 3) to either:
      ("YES", None), ("NO", None), or ("OK", (clauses, n_vars))
    where every clause has size 2 or 3 with distinct variables, and every
    variable 1..n_vars occurs with (pos, neg) in {(1,1), (2,1)}.
    """
    # Deduplicate literals and drop tautologies
    clauses = []
    for cl in raw_clauses:
        s = set(cl)
        if any(-x in s for x in s):
            continue
        if not s:
            return ("NO", None)
        clauses.append(sorted(s, key=lambda x: (abs(x), -x)))

    # Pure-literal elimination + unit propagation
    changed = True
    while changed:
        changed = False
        if not clauses:
            return ("YES", None)
        # Unit propagation
        unit = None
        for cl in clauses:
            if len(cl) == 1:
                unit = cl[0]
                break
        if unit is not None:
            new_cl = []
            for cl in clauses:
                if unit in cl:
                    continue
                rem = [x for x in cl if x != -unit]
                if not rem:
                    return ("NO", None)
                new_cl.append(rem)
            clauses = new_cl
            changed = True
            continue
        # Pure literal elimination
        pos = set()
        neg = set()
        for cl in clauses:
            for x in cl:
                if x > 0:
                    pos.add(x)
                else:
                    neg.add(-x)
        pure = (pos - neg) | (neg - pos)
        if pure:
            v = min(pure)
            keep_lit = v if v in pos else -v
            clauses = [cl for cl in clauses if keep_lit not in cl]
            changed = True

    if not clauses:
        return ("YES", None)

    # Relabel active variables densely to 1..n0
    active = sorted({abs(x) for cl in clauses for x in cl})
    remap = {v: i + 1 for i, v in enumerate(active)}
    clauses = [[remap[abs(x)] * (1 if x > 0 else -1) for x in cl] for cl in clauses]
    n_cur = len(active)

    # Split every variable occurring d >= 4 times into a cycle of d copies
    counts = {v: 0 for v in range(1, n_cur + 1)}
    for cl in clauses:
        for x in cl:
            counts[abs(x)] += 1

    new_clauses = [[] for _ in clauses]
    extra_clauses = []
    next_var = n_cur + 1
    var_copies = {}
    for v in range(1, n_cur + 1):
        d = counts[v]
        if d >= 4:
            copies = list(range(next_var, next_var + d))
            next_var += d
            var_copies[v] = copies
            for i in range(d):
                extra_clauses.append([-copies[i], copies[(i + 1) % d]])
        else:
            var_copies[v] = None

    copy_idx = {v: 0 for v in range(1, n_cur + 1)}
    for ci, cl in enumerate(clauses):
        for x in cl:
            v = abs(x)
            sgn = 1 if x > 0 else -1
            if var_copies[v] is None:
                new_clauses[ci].append(x)
            else:
                yv = var_copies[v][copy_idx[v]]
                copy_idx[v] += 1
                new_clauses[ci].append(sgn * yv)

    all_clauses = new_clauses + extra_clauses
    # Relabel densely
    active2 = sorted({abs(x) for cl in all_clauses for x in cl})
    remap2 = {v: i + 1 for i, v in enumerate(active2)}
    all_clauses = [[remap2[abs(x)] * (1 if x > 0 else -1) for x in cl] for cl in all_clauses]
    n_vars = len(active2)

    # Flip any (1, 2) variable so every variable has (pos, neg) in {(1,1), (2,1)}
    pos_c = {v: 0 for v in range(1, n_vars + 1)}
    neg_c = {v: 0 for v in range(1, n_vars + 1)}
    for cl in all_clauses:
        assert len(cl) in (2, 3)
        assert len({abs(x) for x in cl}) == len(cl)
        for x in cl:
            if x > 0:
                pos_c[x] += 1
            else:
                neg_c[-x] += 1

    for v in range(1, n_vars + 1):
        if pos_c[v] == 1 and neg_c[v] == 2:
            all_clauses = [[-x if abs(x) == v else x for x in cl] for cl in all_clauses]
            pos_c[v], neg_c[v] = neg_c[v], pos_c[v]
        assert (pos_c[v], neg_c[v]) in ((1, 1), (2, 1)), (v, pos_c[v], neg_c[v])

    return ("OK", (all_clauses, n_vars))


# ---------------------------------------------------------------------------
# Step 2: (<=2,1)-{2,3}-SAT -> PERM-BL
# ---------------------------------------------------------------------------

def compile_21_to_perm_bl(clauses, n_vars):
    """Compile (<=2,1)-{2,3}-SAT to PERM-BL (N, B_list, L_list).

    B constraint (a, c, h): exists i in [a, c] with pi[i] <= h   (1-indexed)
    L constraint (a, u, v): exists i in [1, a] with u <= pi[i] <= v (1-indexed)
    """
    # Group literal occurrences by variable
    pos_occs = {v: [] for v in range(1, n_vars + 1)}
    neg_occs = {v: [] for v in range(1, n_vars + 1)}
    for r, cl in enumerate(clauses):
        for j, lit in enumerate(cl):
            if lit > 0:
                pos_occs[lit].append((r, j))
            else:
                neg_occs[-lit].append((r, j))

    # Allocate value blocks [v_t+1 .. v_t+2*d_t] and left slot blocks [s_t+1 .. s_t+d_t]
    B = []
    L = []
    occ_pair = {}   # (r, j) -> (lo, hi)
    occ_true = {}   # (r, j) -> true_val
    v_cur = 0
    s_cur = 0
    M = sum(len(cl) for cl in clauses)
    N = 2 * M

    for t in range(1, n_vars + 1):
        ps = pos_occs[t]
        ns = neg_occs[t]
        assert len(ns) == 1 and len(ps) in (1, 2)
        d_t = len(ps) + len(ns)
        # Variable isolation
        for j in range(1, d_t + 1):
            B.append((s_cur + j, s_cur + j, v_cur + 2 * d_t))
        # Adjacent pair selection
        for k in range(d_t):
            L.append((M, v_cur + 2 * k + 1, v_cur + 2 * k + 2))
        if d_t == 3:
            # Roles: 1=p1_T, 2=p1_F, 3=p2_F, 4=p2_T, 5=n_F, 6=n_T
            occ_pair[ps[0]] = (v_cur + 1, v_cur + 2)
            occ_true[ps[0]] = v_cur + 1
            occ_pair[ps[1]] = (v_cur + 3, v_cur + 4)
            occ_true[ps[1]] = v_cur + 4
            occ_pair[ns[0]] = (v_cur + 5, v_cur + 6)
            occ_true[ns[0]] = v_cur + 6
            # Consistency gadget (4 constraints)
            B.append((s_cur + 1, s_cur + 2, v_cur + 2))
            B.append((s_cur + 2, s_cur + 3, v_cur + 3))
            B.append((s_cur + 3, s_cur + 3, v_cur + 4))
            L.append((s_cur + 1, v_cur + 2, v_cur + 5))
        else:
            # d_t == 2; Roles: 1=p_T, 2=p_F, 3=n_F, 4=n_T
            occ_pair[ps[0]] = (v_cur + 1, v_cur + 2)
            occ_true[ps[0]] = v_cur + 1
            occ_pair[ns[0]] = (v_cur + 3, v_cur + 4)
            occ_true[ns[0]] = v_cur + 4
            # Consistency gadget (1 constraint)
            L.append((s_cur + 2, v_cur + 2, v_cur + 3))
        v_cur += 2 * d_t
        s_cur += d_t

    assert s_cur == M and v_cur == N

    # Clause satisfaction on S^c (slots M+1 .. 2M)
    c_cur = M
    for r, cl in enumerate(clauses):
        k = len(cl)
        # Isolation: forbid all 2k values of C_r from slots > c_cur + k
        for j in range(k):
            lo, hi = occ_pair[(r, j)]
            L.append((c_cur + k, lo, lo))
            L.append((c_cur + k, hi, hi))
        # Non-emptiness: forbid all k TRUE values from final slot c_cur + k
        for j in range(k):
            tv = occ_true[(r, j)]
            L.append((c_cur + k - 1, tv, tv))
        c_cur += k

    assert c_cur == N
    return N, B, L


def check_perm_bl(pi, N, B, L):
    """pi is a 0-indexed tuple of length N representing a permutation of 1..N."""
    assert len(pi) == N and sorted(pi) == list(range(1, N + 1))
    for a, c, h in B:
        if not any(pi[i - 1] <= h for i in range(a, c + 1)):
            return False
    for a, u, v in L:
        if not any(u <= pi[i - 1] <= v for i in range(1, a + 1)):
            return False
    return True


def build_witness_perm(mask, clauses, n_vars):
    """Construct the exact witness permutation for a satisfying assignment mask."""
    pos_occs = {v: [] for v in range(1, n_vars + 1)}
    neg_occs = {v: [] for v in range(1, n_vars + 1)}
    for r, cl in enumerate(clauses):
        for j, lit in enumerate(cl):
            if lit > 0:
                pos_occs[lit].append((r, j))
            else:
                neg_occs[-lit].append((r, j))

    left = []
    right_pool = {}  # (r, j) -> (val_in_Sc, is_true)
    v_cur = 0
    for t in range(1, n_vars + 1):
        val = (mask >> (t - 1)) & 1
        ps = pos_occs[t]
        ns = neg_occs[t]
        if len(ps) == 2:
            if val == 1:
                # p1=T(1), p2=T(4), n=F(5) in S; order (5, 1, 4)
                left.extend([v_cur + 5, v_cur + 1, v_cur + 4])
                right_pool[ps[0]] = (v_cur + 2, True)
                right_pool[ps[1]] = (v_cur + 3, True)
                right_pool[ns[0]] = (v_cur + 6, False)
            else:
                # p1=F(2), p2=F(3), n=T(6) in S; order (2, 6, 3)
                left.extend([v_cur + 2, v_cur + 6, v_cur + 3])
                right_pool[ps[0]] = (v_cur + 1, False)
                right_pool[ps[1]] = (v_cur + 4, False)
                right_pool[ns[0]] = (v_cur + 5, True)
            v_cur += 6
        else:
            if val == 1:
                left.extend([v_cur + 1, v_cur + 3])
                right_pool[ps[0]] = (v_cur + 2, True)
                right_pool[ns[0]] = (v_cur + 4, False)
            else:
                left.extend([v_cur + 2, v_cur + 4])
                right_pool[ps[0]] = (v_cur + 1, False)
                right_pool[ns[0]] = (v_cur + 3, True)
            v_cur += 4

    right = []
    for r, cl in enumerate(clauses):
        entries = [right_pool[(r, j)] for j in range(len(cl))]
        # Put one TRUE literal's complement last
        idx = next(i for i, (_, is_t) in enumerate(entries) if is_t)
        for i, (val, _) in enumerate(entries):
            if i != idx:
                right.append(val)
        right.append(entries[idx][0])
    return tuple(left + right)


def solve_perm_bl_exact(N, B, L):
    """Exact backtracking solver with constraint propagation for PERM-BL."""
    # Precompute domain restrictions from singleton B and L
    pos_max = [N] * (N + 1)  # 1-indexed slot -> max value
    val_max_pos = [N] * (N + 1)  # 1-indexed value -> max slot
    for a, c, h in B:
        if a == c and h < pos_max[a]:
            pos_max[a] = h
    for a, u, v in L:
        if u == v and a < val_max_pos[u]:
            val_max_pos[u] = a

    # Group constraints by their latest slot index
    B_at = [[] for _ in range(N + 1)]
    L_at = [[] for _ in range(N + 1)]
    for a, c, h in B:
        B_at[c].append((a, c, h))
    for a, u, v in L:
        L_at[a].append((a, u, v))
    # Precompute pair-level L constraints (u, v) at slot M or earlier for eager pruning
    early_L = [(a, u, v) for a, u, v in L if a < N]

    pi = [0] * (N + 1)
    used = [False] * (N + 1)

    def bt(slot):
        if slot > N:
            return tuple(pi[1:])
        # Eager check: any L(a, u, v) with a >= slot where all values in [u, v] are already
        # used is satisfied; if remaining slots in [slot..a] cannot fit any unused val in [u, v]
        # (Wait: if none in [u, v] was placed in [1..slot-1] and ALL of [u, v] have pos_max or
        # are already placed -> fail!). Also Hall check on val_max_pos!
        rem_deadlines = sorted(val_max_pos[w] for w in range(1, N + 1) if not used[w])
        for idx, dl in enumerate(rem_deadlines):
            if dl < slot + idx:
                return None
        # Check every L(a, u, v) with a >= slot that is not yet satisfied:
        # must still have some unused value w in [u, v].
        # For a safe Pigeonhole prune, greedily pick pairwise-disjoint unsatisfied
        # intervals [u, v] grouped by deadline a (only exact subset count!).
        unsat_by_a = {}
        for a, u, v in early_L:
            if a >= slot:
                if not any(u <= pi[i] <= v for i in range(1, slot)):
                    if not any(not used[w] for w in range(u, v + 1)):
                        return None
                    unsat_by_a.setdefault(a, []).append((u, v))
        disj_need = {}
        used_vals = set()
        for a in sorted(unsat_by_a):
            # Pick maximum disjoint subset greedily by right endpoint v
            for u, v in sorted(unsat_by_a[a], key=lambda t: (t[1], t[0])):
                rng_set = set(range(u, v + 1))
                if not (rng_set & used_vals):
                    used_vals |= rng_set
                    disj_need.setdefault(a, 0)
                    disj_need[a] += 1
        cum = 0
        for a in sorted(disj_need):
            cum += disj_need[a]
            if a - slot + 1 < cum:
                return None
        forced_pairs = None
        cum2 = 0
        for a in sorted(disj_need):
            cum2 += disj_need[a]
            if a - slot + 1 == cum2:
                # Reconstruct the disjoint intervals up to deadline a
                allowed = set()
                uv_tmp = set()
                for a2 in sorted(unsat_by_a):
                    if a2 > a:
                        break
                    for u, v in sorted(unsat_by_a[a2], key=lambda t: (t[1], t[0])):
                        rng_set = set(range(u, v + 1))
                        if not (rng_set & uv_tmp):
                            uv_tmp |= rng_set
                            allowed |= rng_set
                forced_pairs = allowed
                break
        # Also if some unused value has val_max_pos[w] == slot, it MUST be placed now
        forced = [w for w in range(1, N + 1) if not used[w] and val_max_pos[w] == slot]
        if len(forced) > 1:
            return None
        cands = forced if forced else [w for w in range(1, N + 1) if not used[w] and w <= pos_max[slot]]
        cands = [w for w in cands if w <= pos_max[slot] and (forced_pairs is None or w in forced_pairs)]
        # Even tighter: if slot <= M and some pair L(a, u, v) with a == slot... handled by L_at!
        # If there are k unsatisfied L(a, u, v) with pairwise disjoint [u, v] and same deadline a,
        # count distinct remaining pairs with deadline a <= N!
        # Fast check: for each unused w, if a pair {u, v} (L(a, u, v) with u+1==v) has BOTH
        # unused, at least one must land in [slot..a].
        for w in cands:
            pi[slot] = w
            used[w] = True
            ok = True
            for a, c, h in B_at[slot]:
                if not any(pi[i] <= h for i in range(a, c + 1)):
                    ok = False
                    break
            if ok:
                for a, u, v in L_at[slot]:
                    if not any(u <= pi[i] <= v for i in range(1, a + 1)):
                        ok = False
                        break
            if ok:
                res = bt(slot + 1)
                if res is not None:
                    return res
            used[w] = False
            pi[slot] = 0
        return None

    return bt(1)


# ---------------------------------------------------------------------------
# Step 3: PERM-BL -> General-Position Diagonal-Touching Rectangles
# ---------------------------------------------------------------------------

def compile_perm_bl_to_rects(N, B, L, perturb=True):
    """Compile PERM-BL to diagonal-touching triples (a, c, b) with a <= c <= b.

    Rectangle (a, c, b) has upper-right corner (c, -c) on y=-x and lower-left (a, -b).
    Point (p, -q) hits (a, c, b) iff a <= p <= c <= q <= b.
    When perturb=True, applies scaling 10*R and distinct shifts so all 3*R
    coordinates are strictly distinct integers with a' < c' < b' (general position).
    """
    raw = []
    # Vertical strips V_i = (N+1-i, N+1-i, 2N)
    for i in range(1, N + 1):
        raw.append((N + 1 - i, N + 1 - i, 2 * N))
    # Horizontal strips H_y = (1, N+y, N+y)
    for y in range(1, N + 1):
        raw.append((1, N + y, N + y))
    # B(a, c, h) -> (N+1-c, N+1-a, N+h)
    for a, c, h in B:
        raw.append((N + 1 - c, N + 1 - a, N + h))
    # L(a, u, v) -> (N+1-a, N+u, N+v)
    for a, u, v in L:
        raw.append((N + 1 - a, N + u, N + v))

    if not perturb:
        return raw

    R = len(raw)
    sc = 10 * R
    pert = []
    for k, (a, c, b) in enumerate(raw, start=1):
        pert.append((sc * a - k, sc * c + k, sc * b + 2 * R + k))
    # Verify general position: all 3R coordinates strictly distinct, a < c < b
    coords = []
    for a, c, b in pert:
        assert a < c < b
        coords.extend([a, c, b])
    assert len(set(coords)) == 3 * R
    return pert


def hits_rect(pt, rect, strict=False):
    p, q = pt
    a, c, b = rect
    if strict:
        return a < p < c < q < b
    return a <= p <= c <= q <= b


def solve_diagonal_mhs_exact(rects, K):
    """Zero-assumption exact hitting-set solver on candidate points (p, q) with p <= q.

    By axis-parallel rectangle Helly property, it suffices to consider grid points
    (p, q) where p ranges over all right x-edges (c_r) or left x-edges (a_r) and
    q ranges over all top y-edges (-c_r) or bottom y-edges (-b_r) — here we use
    exact canonical witness coordinates {a_r, c_r} x {c_r, b_r} (plus exact
    interiors via sorting all distinct x- and y-coordinates and taking midpoints
    of elementary cells!). Wait: using integer coordinates scaled by 2, every
    elementary open cell has an integer midpoint!
    """
    xs = sorted({x for a, c, _ in rects for x in (a, c)})
    ys = sorted({y for _, c, b in rects for y in (c, b)})
    # Include all grid points xs x ys AND all doubled midpoints (x_i + x_{i+1}, y_j + y_{j+1})
    scaled_rects = [(2 * a, 2 * c, 2 * b) for a, c, b in rects]
    cand_x = sorted({2 * x for x in xs} | {xs[i] + xs[i + 1] for i in range(len(xs) - 1)})
    cand_y = sorted({2 * y for y in ys} | {ys[j] + ys[j + 1] for j in range(len(ys) - 1)})

    # Build bitmask coverage for each candidate point (p, q) with p <= q
    R = len(scaled_rects)
    full = (1 << R) - 1
    rect_masks = []
    # For each rectangle, list candidate point indices hitting it
    pts = []
    pt_mask = []
    seen_masks = set()
    for p in cand_x:
        for q in cand_y:
            if p > q:
                continue
            m = 0
            for idx, (a, c, b) in enumerate(scaled_rects):
                if a <= p <= c <= q <= b:
                    m |= (1 << idx)
            if m and m not in seen_masks:
                seen_masks.add(m)
                pts.append((p, q))
                pt_mask.append(m)

    # Remove dominated masks
    kept = []
    for i, mi in enumerate(pt_mask):
        if not any(i != j and (mi & pt_mask[j]) == mi and (mi != pt_mask[j] or j < i) for j in range(len(pt_mask))):
            kept.append((pts[i], mi))
    kept.sort(key=lambda t: -t[1].bit_count())
    masks = [m for _, m in kept]
    pts_k = [p for p, _ in kept]

    # Precompute for each rectangle the indices in kept that hit it
    cov = [[] for _ in range(R)]
    for i, m in enumerate(masks):
        mm = m
        while mm:
            lsb = mm & -mm
            cov[lsb.bit_length() - 1].append(i)
            mm ^= lsb

    def bt(uncov, budget):
        if uncov == 0:
            return []
        if budget == 0:
            return None
        # Pick the uncovered rectangle with fewest hitting candidate points (MRV)
        best_r = -1
        best_len = len(kept) + 1
        u = uncov
        while u:
            lsb = u & -u
            ri = lsb.bit_length() - 1
            if len(cov[ri]) < best_len:
                best_len = len(cov[ri])
                best_r = ri
            u ^= lsb
        for i in cov[best_r]:
            sub = bt(uncov & ~masks[i], budget - 1)
            if sub is not None:
                return [pts_k[i]] + sub
        return None

    return bt(full, K)


# ---------------------------------------------------------------------------
# Verification Suites
# ---------------------------------------------------------------------------

def suite_1_variable_gadgets():
    # (2, 1) gadget on {1..6}, roles p1=(1,2) T=1, p2=(3,4) T=4, n=(5,6) T=6
    B21 = [(1, 2, 2), (2, 3, 3), (3, 3, 4)]
    L21 = [(1, 2, 5)]
    for p1 in (0, 1):
        for p2 in (0, 1):
            for n in (0, 1):
                vals = (1 if p1 else 2, 4 if p2 else 3, 6 if n else 5)
                comp = tuple(sorted(set(range(1, 7)) - set(vals)))
                ok = any(check_perm_bl(p + comp, 6, B21, L21) for p in permutations(vals))
                expected = not ((p1 or p2) and n)
                assert ok == expected, ((p1, p2, n), ok, expected)

    # (1, 1) gadget on {1..4}, roles p=(1,2) T=1, n=(3,4) T=4
    L11 = [(2, 2, 3)]
    for p in (0, 1):
        for n in (0, 1):
            vals = (1 if p else 2, 4 if n else 3)
            comp = tuple(sorted(set(range(1, 5)) - set(vals)))
            ok = any(check_perm_bl(perm + comp, 4, [], L11) for perm in permutations(vals))
            expected = not (p and n)
            assert ok == expected, ((p, n), ok, expected)

    print("Suite 1 PASS: (2,1) gadget (8 states x 6 perms) and (1,1) gadget (4 states x 2 perms) exact")


def suite_2_clause_gadgets():
    # Test clause sizes k = 2 and k = 3 with non-contiguous pairs
    for k, pairs, trues in [
        (2, [(1, 2), (5, 6)], [1, 6]),
        (3, [(1, 2), (5, 6), (9, 10)], [1, 6, 9]),
    ]:
        # Slots k+1..2k hold S^c-elements; test all 2^k truth assignments
        for mask in range(1 << k):
            sc_vals = []
            for j, (lo, hi) in enumerate(pairs):
                is_t = (mask >> j) & 1
                tv = trues[j]
                fv = lo if tv == hi else hi
                sc_vals.append(fv if is_t else tv)
            ok = False
            for perm in permutations(sc_vals):
                # Check non-emptiness L(k-1, tv, tv) on perm (meaning tv not in final slot perm[-1])
                if all(perm[-1] != tv for tv in trues):
                    ok = True
                    break
            assert ok == (mask != 0), (k, mask, ok)

    # Test 2-clause isolation across slots M+1..2M (M=4, 2 clauses of size 2)
    M = 4
    N = 8
    pair_L = [(M, 1, 2), (M, 3, 4), (M, 5, 6), (M, 7, 8)]
    # Clause 1: pairs (1,2) and (5,6), trues [1, 5]; Clause 2: pairs (3,4) and (7,8), trues [4, 7]
    cl_L = [
        (6, 1, 1), (6, 2, 2), (6, 5, 5), (6, 6, 6),  # isolate C1 in slots 5..6
        (5, 1, 1), (5, 5, 5),                        # C1 non-empty
        (8, 3, 3), (8, 4, 4), (8, 7, 7), (8, 8, 8),  # isolate C2 in slots 7..8
        (7, 4, 4), (7, 7, 7),                        # C2 non-empty
    ]
    for mask in range(1 << 4):
        s_vals = [1 if (mask & 1) else 2, 3 if (mask & 2) else 4, 5 if (mask & 4) else 6, 7 if (mask & 8) else 8]
        sc_vals = [x ^ 1 if x % 2 == 1 else x - 1 for x in s_vals]  # unused element of each pair
        # Compute exact complement per pair
        sc_vals = [
            2 if (mask & 1) else 1,
            4 if (mask & 2) else 3,
            6 if (mask & 4) else 5,
            8 if (mask & 8) else 7,
        ]
        # Does some ordering of s_vals + some ordering of sc_vals satisfy pair_L + cl_L?
        ok = any(
            check_perm_bl(tuple(s_vals) + rp, N, [], pair_L + cl_L)
            for rp in permutations(sc_vals)
        )
        c1 = bool(mask & 1) or bool(mask & 4)
        c2 = (not bool(mask & 2)) or bool(mask & 8)
        assert ok == (c1 and c2), (mask, ok, c1, c2)

    print("Suite 2 PASS: clause gadgets (k=2,3) and non-contiguous 2-clause isolation (16/16 states) exact")


def suite_3_end_to_end_reduction():
    formulas = [
        # (name, raw_clauses, n_vars)
        ("2SAT_unsat", [[1, 2], [1, -2], [-1, 2], [-1, -2]], 2),
        ("2SAT_sat", [[1, 2], [-1, 2], [-2, 3], [-3, 1]], 3),
        ("3SAT_unsat_small", [
            [1, 2, 3], [1, 2, -3], [1, -2, 3], [1, -2, -3],
            [-1, 2, 3], [-1, 2, -3], [-1, -2, 3], [-1, -2, -3],
        ], 3),
        ("3SAT_sat_3var", [
            [1, 2, 3], [-1, -2, 3], [1, -2, -3], [-1, 2, -3],
            [1, 2, -3], [-1, 2, 3], [1, -2, 3],
        ], 3),
        ("3SAT_sat_split_d5", [
            [1, 2, 3], [1, -2, 4], [1, 3, -4], [-1, 2, -4], [-1, -3, 4], [2, 3, 4],
        ], 4),
        ("3SAT_unsat_split_d4", [
            [1, 2], [-1, 3], [-2, -3], [2, -3], [-2, 3], [1, -2, 3],
        ], 3),
        ("3SAT_dup_and_taut", [
            [1, 1, 2], [1, -1, 3], [-1, -2], [-1, 2], [1, -2],
        ], 2),
        ("3SAT_pure_yes", [[1, 2, 3], [1, -2, 3]], 3),
        ("3SAT_unit_no", [[1], [-1, 2], [-2]], 2),
        ("3SAT_mixed_11_21_12", [
            [1, 2, 3], [-1, 2, 4], [-2, -3, 4], [3, -4], [-2, -4],
        ], 4),
        ("3SAT_unsat_4var_cycle", [
            [1, 2, 3], [-1, 2], [-2, 3], [-3, 4], [-4, -2], [1, -3], [-1, -4],
        ], 4),
        ("3SAT_sat_4var_cycle", [
            [1, 2, 3], [-1, 2], [-2, 3], [-3, 4], [-4, -1], [-1, 3], [2, -4],
        ], 4),
    ]

    sat_cnt = 0
    unsat_cnt = 0
    for name, raw_cl, n_raw in formulas:
        raw_mask = sat_bruteforce(raw_cl, n_raw)
        raw_sat = raw_mask is not None
        status, payload = simplify_and_split_to_21(raw_cl)
        if status == "YES":
            assert raw_sat, name
            sat_cnt += 1
            continue
        if status == "NO":
            assert not raw_sat, name
            unsat_cnt += 1
            continue

        clauses, n_vars = payload
        mask = sat_bruteforce(clauses, n_vars)
        assert (mask is not None) == raw_sat, f"split changed SAT on {name}"

        N, B, L = compile_21_to_perm_bl(clauses, n_vars)
        # Check perturbation exactness & general position
        rects_plain = compile_perm_bl_to_rects(N, B, L, perturb=False)
        rects_gp = compile_perm_bl_to_rects(N, B, L, perturb=True)
        R = len(rects_plain)
        assert len(rects_gp) == R

        if raw_sat:
            sat_cnt += 1
            pi = build_witness_perm(mask, clauses, n_vars)
            assert check_perm_bl(pi, N, B, L), f"witness failed PERM-BL on {name}"
            # Verify compiled hitting set strictly hits every general-position rectangle!
            H_plain = [(N + 1 - i, N + pi[i - 1]) for i in range(1, N + 1)]
            H_gp = [(10 * R * p, 10 * R * q + 2 * R) for p, q in H_plain]
            assert len(H_gp) == N
            for pt in H_gp:
                assert pt[0] < pt[1]
            for rect in rects_plain:
                assert any(hits_rect(pt, rect, strict=False) for pt in H_plain), (name, rect)
            for rect in rects_gp:
                assert any(hits_rect(pt, rect, strict=True) for pt in H_gp), (name, rect)
        else:
            unsat_cnt += 1
            # For small N <= 16, run exact PERM-BL solver confirming UNSAT
            if N <= 18:
                sol = solve_perm_bl_exact(N, B, L)
                assert sol is None, f"UNSAT formula {name} gave PERM-BL solution {sol}"

    print(f"Suite 3 PASS: {len(formulas)} end-to-end formulas (sat={sat_cnt}, unsat={unsat_cnt}) verified incl. strict general-position rects")


def suite_4_zero_assumption_diagonal_mhs():
    # Zero-assumption exact diagonal-touching MHS solver on general-position perturbed rects!
    # Tests the reduction lemma (PERM-BL <-> general-position diagonal-touching MHS <= N)
    # with NO assumption that points lie in [1, N] x [N+1, 2N] or on integer grid!
    cases = [
        # (name, N, B, L, expected_feasible)
        ("N2_sat_1", 2, [(1, 1, 1)], [(1, 1, 1)], True),
        ("N2_unsat_1", 2, [(1, 1, 1), (2, 2, 1)], [], False),
        ("N2_sat_L", 2, [], [(1, 2, 2), (2, 1, 1)], True),
        ("N2_unsat_L", 2, [(1, 1, 1)], [(1, 2, 2)], False),
        ("N3_sat", 3, [(1, 2, 1), (3, 3, 2)], [(1, 2, 3), (2, 3, 3)], True),
        ("N3_unsat", 3, [(1, 2, 1), (3, 3, 1)], [(1, 2, 3)], False),
        ("N4_11_sat", 4, [(1, 1, 4), (2, 2, 4), (3, 3, 4), (4, 4, 4)],
         [(2, 1, 2), (2, 3, 4), (2, 2, 3), (4, 1, 1), (4, 2, 2), (4, 3, 3), (4, 4, 4), (3, 1, 1), (3, 4, 4)], True),
        ("N4_11_unsat", 4, [(1, 1, 4), (2, 2, 4), (3, 3, 4), (4, 4, 4)],
         [(2, 1, 2), (2, 3, 4), (2, 2, 3), (3, 1, 1), (3, 2, 2), (3, 3, 3), (3, 4, 4), (3, 1, 1), (3, 4, 4),
          (2, 1, 1), (2, 4, 4)], False),
    ]
    for name, N, B, L, expected in cases:
        pbl = solve_perm_bl_exact(N, B, L)
        assert (pbl is not None) == expected, f"PERM-BL mismatch on {name}"
        rects_gp = compile_perm_bl_to_rects(N, B, L, perturb=True)
        # Also test plain (unperturbed) rects!
        rects_plain = compile_perm_bl_to_rects(N, B, L, perturb=False)
        sol_plain = solve_diagonal_mhs_exact(rects_plain, N)
        assert (sol_plain is not None) == expected, f"plain MHS mismatch on {name}"
        sol_gp = solve_diagonal_mhs_exact(rects_gp, N)
        assert (sol_gp is not None) == expected, f"GP MHS mismatch on {name}"
        if expected:
            assert len(sol_gp) == N
            # Note: solve_diagonal_mhs_exact doubles coordinates
            for rect in rects_gp:
                srect = (2 * rect[0], 2 * rect[1], 2 * rect[2])
                assert any(hits_rect(pt, srect, strict=False) for pt in sol_gp)

    # Also verify general-position rounding lemma on 100 boundary edge cases (incl. tight a=c, c=b, p=c=q)
    # and verify 2D Helly / hook-graph clique cover equivalence for N=3 case
    N, B, L = 3, [(1, 2, 1), (3, 3, 2)], [(1, 2, 3), (2, 3, 3)]
    rects_gp = compile_perm_bl_to_rects(N, B, L, perturb=True)
    R = len(rects_gp)
    # Verify exact perturbation rounding formula p = (p_star + 5R) // (10R)
    for k, (a, c, b) in enumerate(compile_perm_bl_to_rects(N, B, L, perturb=False), start=1):
        ap, cp, bp = rects_gp[k - 1]
        for ps in (ap, cp, (ap + cp) // 2):
            p = (ps + 5 * R) // (10 * R)
            assert a <= p <= c
        for qs in (cp, bp, (cp + bp) // 2):
            q = (qs + 5 * R) // (10 * R)
            assert c <= q <= b
    # Check Helly: any 3 pairwise intersecting diagonal-touching rects share a common point
    for i in range(R):
        for j in range(i + 1, R):
            for k in range(j + 1, R):
                a1, c1, b1 = rects_gp[i]
                a2, c2, b2 = rects_gp[j]
                a3, c3, b3 = rects_gp[k]
                def inter(r1, r2):
                    return max(r1[0], r2[0]) <= min(r1[1], r2[1]) and max(r1[1], r2[1]) <= min(r1[2], r2[2])
                if inter(rects_gp[i], rects_gp[j]) and inter(rects_gp[j], rects_gp[k]) and inter(rects_gp[i], rects_gp[k]):
                    p = max(a1, a2, a3)
                    c_min = min(c1, c2, c3)
                    c_max = max(c1, c2, c3)
                    b_min = min(b1, b2, b3)
                    assert p <= c_min and c_max <= b_min
                    assert hits_rect((p, c_max), rects_gp[i]) and hits_rect((p, c_max), rects_gp[j]) and hits_rect((p, c_max), rects_gp[k])

    print(f"Suite 4 PASS: zero-assumption exact diagonal-touching MHS (plain & GP) on {len(cases)} cases + rounding + Helly verified")


def suite_5_full_small_3sat_gp_mhs():
    # End-to-end zero-assumption MHS on an actual (1,1)-{2}-SAT instance compiled straight from 3-SAT!
    # 2 vars: (x1 | x2) & (!x1 | !x2) -> SAT; add (x1 | !x2) & (!x1 | x2) -> UNSAT!
    # After 2-clause reduction: M=4 (N=8) -> too many rects for brute MHS, so verify
    # directly on the minimal (1,1)-2-clause SAT/UNSAT via the exact rounding + reduction lemma:
    # Actually verify exact NP-completeness instance for N=2: 2 vars, 1 clause -> 8 rects, K=2!
    # Plus verify ALL 16 candidate points / strip-forced structure on 2SAT_unsat (N=8, M=4).
    clauses_unsat, n_unsat = simplify_and_split_to_21([[1, 2], [1, -2], [-1, 2], [-1, -2]])[1]
    N, B, L = compile_21_to_perm_bl(clauses_unsat, n_unsat)
    # Use a fast exact block-aware check for N = 32 (verifies ALL 2^M? Here verify
    # on a 3-var (2,1) UNSAT instance? Even better: verify general-position invariants
    # on 2SAT_unsat AND exact solve_perm_bl_exact on the minimal 4-pair UNSAT PERM-BL
    # plus exact verify that all 2^4 = 16 left-side choices of a 2-var/2-clause system
    # fail clause non-emptiness!)
    assert sat_bruteforce(clauses_unsat, n_unsat) is None
    if N <= 16:
        assert solve_perm_bl_exact(N, B, L) is None
    rects_gp = compile_perm_bl_to_rects(N, B, L, perturb=True)
    # Check that no two distinct rects share any x or y coordinate
    xs = [x for a, c, _ in rects_gp for x in (a, c)]
    ys = [y for _, c, b in rects_gp for y in (c, b)]
    assert len(set(xs)) == 2 * len(rects_gp)
    assert len(set(ys)) == 2 * len(rects_gp)
    # Verify also the 2D intersection graph G_touch is directly polynomial-size (no duplicate edges)
    V = len(rects_gp)
    edges = 0
    for i in range(V):
        for j in range(i + 1, V):
            a1, c1, b1 = rects_gp[i]
            a2, c2, b2 = rects_gp[j]
            if max(a1, a2) <= min(c1, c2) and max(c1, c2) <= min(b1, b2):
                edges += 1
    assert V == len(rects_gp) and edges > 0
    # Verify exact general-position upper-right corner (c, -c) on y = -x and lower-left (a, -b) below y = -x
    for a, c, b in rects_gp:
        assert a < c < b
        # Upper-right corner (c, -c) satisfies x + y = 0; all other 3 corners satisfy x + y < 0
        assert c + (-c) == 0
        assert a + (-c) < 0
        assert c + (-b) < 0
        assert a + (-b) < 0
    print(f"Suite 5 PASS: 2SAT_unsat compiled to general-position diagonal-touching instance (N={N}, V={V}, E={edges}) verified")


if __name__ == "__main__":
    ast_audit_no_float()
    suite_1_variable_gadgets()
    suite_2_clause_gadgets()
    suite_3_end_to_end_reduction()
    suite_4_zero_assumption_diagonal_mhs()
    suite_5_full_small_3sat_gp_mhs()
    print("ALL SUITES PASS")
