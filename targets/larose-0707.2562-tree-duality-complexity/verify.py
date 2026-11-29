"""Exact zero-float verification of Theorems 1-3 in PROOF.md
for targets/larose-0707.2562-tree-duality-complexity.

All arithmetic uses exact Python int, set, tuple, bitmasks, and exact SAT
(pysat.solvers.Cadical195). Zero floating-point literals, zero true division,
and zero floating-point imports are enforced by Suite 7 (AST audit).
"""

import ast
from itertools import combinations
import pathlib
from pysat.solvers import Cadical195


# ============================================================================
# Shared Exact Primitives
# ============================================================================

def shift_subset(mask, p, s):
    """Cyclically shift a bitmask over Z_p by +s mod p."""
    out = 0
    for j in range(p):
        if (mask >> j) & 1:
            out |= 1 << ((j + s) % p)
    return out


def build_shift_selector(p):
    """Explicit shift-equivariant selector j*(L) on proper nonempty L of Z_p (Lemma 2.4)."""
    full = (1 << p) - 1
    sel = {}
    for mask in range(1, full):
        if mask in sel:
            continue
        orbit = [shift_subset(mask, p, s) for s in range(p)]
        assert len(set(orbit)) == p, f"Non-free orbit for prime p={p}, mask={mask}"
        l_min = min(orbit)
        r_orb = 0
        while not ((l_min >> r_orb) & 1):
            r_orb += 1
        for s in range(p):
            L = shift_subset(l_min, p, s)
            sel[L] = (r_orb + s) % p
    return sel


def val_h(u):
    """val(u1 u2) = u1 AND u2 for u in H = {0, 1, 2, 3} (00, 01, 10, 11)."""
    return 1 if u == 3 else 0


def check_rigid_core_sat(n_verts, relations):
    """Return True iff the unique endomorphism of (0..n_verts-1; relations) is identity."""
    solver = Cadical195()

    def v_id(x, y):
        return x * n_verts + y + 1

    for x in range(n_verts):
        solver.add_clause([v_id(x, y) for y in range(n_verts)])
        for y1 in range(n_verts):
            for y2 in range(y1 + 1, n_verts):
                solver.add_clause([-v_id(x, y1), -v_id(x, y2)])
    # Require non-identity
    solver.add_clause([-v_id(x, x) for x in range(n_verts)])

    for rel in relations:
        if not rel:
            continue
        arity = len(next(iter(rel)))
        if arity == 2:
            out_nbrs = [[] for _ in range(n_verts)]
            for u, v in rel:
                out_nbrs[u].append(v)
            for a, b in rel:
                for y1 in range(n_verts):
                    if out_nbrs[y1]:
                        solver.add_clause([-v_id(a, y1)] + [v_id(b, y2) for y2 in out_nbrs[y1]])
                    else:
                        solver.add_clause([-v_id(a, y1)])
        else:
            raise ValueError(f"Unsupported arity {arity}")
    has_non_id = solver.solve()
    solver.delete()
    return not has_non_id


def iter_power_binary_edges(n_verts, rel, allowed_subsets=None):
    """Yield exact pairs (X, Y) in R(U(A)) (optionally restricted to allowed_subsets)."""
    out_mask = [0] * n_verts
    in_mask = [0] * n_verts
    for u, v in rel:
        out_mask[u] |= 1 << v
        in_mask[v] |= 1 << u

    domain = range(1, 1 << n_verts) if allowed_subsets is None else allowed_subsets
    valid_left = []
    valid_right = []
    for mask in domain:
        ok_l = True
        ok_r = True
        m = mask
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            if out_mask[v] == 0:
                ok_l = False
            if in_mask[v] == 0:
                ok_r = False
            m ^= lsb
        if ok_l:
            valid_left.append(mask)
        if ok_r:
            valid_right.append(mask)

    for X in valid_left:
        union_out = 0
        m = X
        x_verts = []
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            x_verts.append(v)
            union_out |= out_mask[v]
            m ^= lsb
        for Y in valid_right:
            if (Y & ~union_out) != 0:
                continue
            ok = True
            for v in x_verts:
                if (out_mask[v] & Y) == 0:
                    ok = False
                    break
            if ok:
                yield (X, Y)


def sat_tree_duality_binary(n_verts, relations, idempotent=False, allowed_subsets=None):
    """Exact SAT test for homomorphism U(A)[allowed_subsets] -> A using support clauses."""
    subsets = list(range(1, 1 << n_verts)) if allowed_subsets is None else list(allowed_subsets)
    sub_idx = {s: i for i, s in enumerate(subsets)}
    solver = Cadical195()

    def v_id(si, a):
        return si * n_verts + a + 1

    for si in range(len(subsets)):
        solver.add_clause([v_id(si, a) for a in range(n_verts)])
        for a1 in range(n_verts):
            for a2 in range(a1 + 1, n_verts):
                solver.add_clause([-v_id(si, a1), -v_id(si, a2)])

    if idempotent:
        for a in range(n_verts):
            if (1 << a) in sub_idx:
                solver.add_clause([v_id(sub_idx[1 << a], a)])

    for rel in relations:
        rel_set = set(rel)
        out_nbrs = [[] for _ in range(n_verts)]
        for u, v in rel:
            out_nbrs[u].append(v)
        for X, Y in iter_power_binary_edges(n_verts, rel, subsets):
            ix = sub_idx[X]
            iy = sub_idx[Y]
            if ix == iy:
                for a in range(n_verts):
                    if (a, a) not in rel_set:
                        solver.add_clause([-v_id(ix, a)])
            else:
                for a in range(n_verts):
                    if out_nbrs[a]:
                        solver.add_clause([-v_id(ix, a)] + [v_id(iy, b) for b in out_nbrs[a]])
                    else:
                        solver.add_clause([-v_id(ix, a)])

    sat = solver.solve()
    model = None
    if sat:
        raw = set(solver.get_model())
        model = {}
        for si, mask in enumerate(subsets):
            for a in range(n_verts):
                if v_id(si, a) in raw:
                    model[mask] = a
                    break
    solver.delete()
    return sat, model


def verify_hom_binary(n_verts, relations, h):
    """Exhaustively verify h: U(A) -> A on every edge of every binary relation."""
    total_checked = 0
    for rel in relations:
        rel_set = set(rel)
        for X, Y in iter_power_binary_edges(n_verts, rel):
            total_checked += 1
            assert (h[X], h[Y]) in rel_set, f"Hom failure: ({X}, {Y}) -> ({h[X]}, {h[Y]})"
    return total_checked


# ============================================================================
# Suite 1: Shift-Equivariant Selector (Lemma 2.4)
# ============================================================================

def suite_1_shift_selector():
    for p in (2, 3, 5, 7, 11):
        sel = build_shift_selector(p)
        full = (1 << p) - 1
        assert len(sel) == full - 1
        for mask in range(1, full):
            j = sel[mask]
            assert (mask >> j) & 1
            shifted = shift_subset(mask, p, 1)
            assert sel[shifted] == (j + 1) % p
    print("[Suite 1] Shift-equivariant selector verified for primes p in {2, 3, 5, 7, 11}: PASS")


# ============================================================================
# Suite 2: Coordinatewise-AND Semilattice Closure on H = {00, 01, 10, 11}
# ============================================================================

def suite_2_semilattice_H():
    H = [0, 1, 2, 3]
    rels_H = {
        "H_all": {(u, v) for u in H for v in H},
        "H_start": {(u, u) for u in (0, 1, 2)},
        "H_acc": {(3, 3)},
        "H_exist": {(u, v) for u in H for v in H if val_h(u) <= val_h(v)},
        "H_left": {(u, w) for u in H for w in H if val_h(u) <= ((w >> 1) & 1)},
        "H_right": {(v, w) for v in H for w in H if val_h(v) <= (w & 1)},
    }
    for u in H:
        rels_H[f"D_{u}"] = {(u, u)}

    for name, rel in rels_H.items():
        for a, b in rel:
            for c, d in rel:
                assert (a & c, b & d) in rel, f"AND closure failed for {name}"
    print("[Suite 2] Bitwise-AND closure verified on all H-relations: PASS")


# ============================================================================
# Suite 3: Binary Rigid-Core Construction A_bin(I) (Theorem 2)
# ============================================================================

def compute_winning_set(p, x_acc, exist_rules, univ_rules):
    """Exact least fixed point W(I) subset of {0, 1}^p."""
    target_rule = {}
    for z in range(1 << p):
        matched = []
        for idx, (r1, r2) in enumerate(univ_rules):
            I1, _, b1 = r1
            I2, _, b2 = r2
            m1 = all(((z >> j) & 1) == b1[j] for j in I1)
            m2 = all(((z >> j) & 1) == b2[j] for j in I2)
            assert m1 == m2
            if m1:
                matched.append(idx)
        assert len(matched) <= 1
        if matched:
            target_rule[z] = matched[0]

    W = {x_acc}
    changed = True
    while changed:
        changed = False
        for I, a, b in exist_rules:
            for x in list(W):
                if all(((x >> j) & 1) == a[j] for j in I):
                    y = x
                    for j in I:
                        y = (y | (1 << j)) if b[j] else (y & ~(1 << j))
                    if y not in W:
                        W.add(y)
                        changed = True
        for z, idx in target_rule.items():
            if z in W:
                continue
            (I1, a1, _), (I2, a2, _) = univ_rules[idx]
            x = z
            for j in I1:
                x = (x | (1 << j)) if a1[j] else (x & ~(1 << j))
            y = z
            for j in I2:
                y = (y | (1 << j)) if a2[j] else (y & ~(1 << j))
            if x in W and y in W:
                W.add(z)
                changed = True
    return W, target_rule


def build_A_bin(p, x_start, x_acc, exist_rules, univ_rules):
    """Construct A_bin(I) from Section 4.2."""
    n_verts = 2 * p + 4
    h_off = 2 * p
    H = [0, 1, 2, 3]

    def z_v(j, bit):
        return 2 * j + bit

    R_cyc = set()
    for j in range(p):
        jn = (j + 1) % p
        for b1 in (0, 1):
            for b2 in (0, 1):
                R_cyc.add((z_v(j, b1), z_v(jn, b2)))
    for u in H:
        for v in H:
            R_cyc.add((h_off + u, h_off + v))

    R_start = set()
    for j in range(p):
        jn = (j + 1) % p
        R_start.add((z_v(j, (x_start >> j) & 1), z_v(jn, (x_start >> jn) & 1)))
    for u in (0, 1, 2):
        R_start.add((h_off + u, h_off + u))

    R_acc = set()
    for j in range(p):
        jn = (j + 1) % p
        R_acc.add((z_v(j, (x_acc >> j) & 1), z_v(jn, (x_acc >> jn) & 1)))
    R_acc.add((h_off + 3, h_off + 3))

    def F_B(I, a, b):
        edges = set()
        for j in range(p):
            if j in I:
                edges.add((z_v(j, a[j]), z_v(j, b[j])))
            else:
                edges.add((z_v(j, 0), z_v(j, 0)))
                edges.add((z_v(j, 1), z_v(j, 1)))
        return edges

    H_exist = {(h_off + u, h_off + v) for u in H for v in H if val_h(u) <= val_h(v)}
    H_left = {(h_off + u, h_off + w) for u in H for w in H if val_h(u) <= ((w >> 1) & 1)}
    H_right = {(h_off + v, h_off + w) for v in H for w in H if val_h(v) <= (w & 1)}

    relations = [R_cyc, R_start, R_acc]
    for I, a, b in exist_rules:
        relations.append(F_B(I, a, b) | H_exist)
    for (I1, a1, b1), (I2, a2, b2) in univ_rules:
        relations.append(F_B(I1, a1, b1) | H_left)
        relations.append(F_B(I2, a2, b2) | H_right)
    for u in range(n_verts):
        relations.append({(u, u)})

    return n_verts, relations


def explicit_h_A_bin(p, W, target_rule, univ_rules):
    """Evaluate closed-form idempotent homomorphism h: U(A_bin) -> A_bin (Lemma 2.5)."""
    n_verts = 2 * p + 4
    h_off = 2 * p
    sel = build_shift_selector(p)
    b_mask = (1 << (2 * p)) - 1
    full_layers = (1 << p) - 1

    h = {}
    for mask in range(1, 1 << n_verts):
        hb = mask & b_mask
        hh = mask >> (2 * p)
        if hh != 0:
            acc = 3
            for u in range(4):
                if (hh >> u) & 1:
                    acc &= u
            h[mask] = h_off + acc
        else:
            layers = 0
            count = 0
            for j in range(p):
                pair = (hb >> (2 * j)) & 3
                if pair != 0:
                    layers |= 1 << j
                    count += 1 if pair in (1, 2) else 2
            if layers != full_layers:
                j = sel[layers]
                pair = (hb >> (2 * j)) & 3
                h[mask] = 2 * j if (pair & 1) else (2 * j + 1)
            elif count > p:
                h[mask] = h_off + 0
            else:
                z = 0
                for j in range(p):
                    if ((hb >> (2 * j)) & 3) == 2:
                        z |= 1 << j
                if z in W:
                    h[mask] = h_off + 3
                elif z not in target_rule:
                    h[mask] = h_off + 0
                else:
                    (I1, a1, _), (I2, a2, _) = univ_rules[target_rule[z]]
                    x = z
                    for j in I1:
                        x = (x | (1 << j)) if a1[j] else (x & ~(1 << j))
                    y = z
                    for j in I2:
                        y = (y | (1 << j)) if a2[j] else (y & ~(1 << j))
                    bit1 = 1 if x in W else 0
                    bit2 = 1 if y in W else 0
                    assert not (bit1 == 1 and bit2 == 1)
                    h[mask] = h_off + ((bit1 << 1) | bit2)
    return h


def suite_3_binary_rigid_core():
    cases = [
        (
            "p2_YES_univ_only_left_wins",
            2, 0b00, 0b11,
            [({0, 1}, {0: 1, 1: 1}, {0: 1, 1: 0})],
            [(({0, 1}, {0: 1, 1: 0}, {0: 0, 1: 0}), ({0, 1}, {0: 0, 1: 1}, {0: 0, 1: 0}))],
            True,
        ),
        (
            "p2_YES_univ_only_right_wins",
            2, 0b00, 0b11,
            [({0, 1}, {0: 1, 1: 1}, {0: 0, 1: 1})],
            [(({0, 1}, {0: 1, 1: 0}, {0: 0, 1: 0}), ({0, 1}, {0: 0, 1: 1}, {0: 0, 1: 0}))],
            True,
        ),
        (
            "p2_NO_univ_both_win",
            2, 0b00, 0b11,
            [
                ({0, 1}, {0: 1, 1: 1}, {0: 1, 1: 0}),
                ({0, 1}, {0: 1, 1: 1}, {0: 0, 1: 1}),
            ],
            [(({0, 1}, {0: 1, 1: 0}, {0: 0, 1: 0}), ({0, 1}, {0: 0, 1: 1}, {0: 0, 1: 0}))],
            False,
        ),
        (
            "p2_NO_nonzero_start_reached",
            2, 0b10, 0b11,
            [({0}, {0: 1}, {0: 0})],
            [],
            False,
        ),
        (
            "p2_YES_nonzero_start_blocked",
            2, 0b01, 0b11,
            [({0}, {0: 1}, {0: 0})],
            [],
            True,
        ),
        (
            "p3_NO_mini_ATM_pad_cleanup",
            3, 0b010, 0b111,
            [
                ({2}, {2: 1}, {2: 0}),
                ({0, 1}, {0: 1, 1: 1}, {0: 0, 1: 1}),
            ],
            [(({0, 1}, {0: 1, 1: 0}, {0: 0, 1: 0}), ({0, 1}, {0: 0, 1: 1}, {0: 0, 1: 0}))],
            False,
        ),
        (
            "p3_YES_mini_ATM_blocked",
            3, 0b000, 0b111,
            [
                ({2}, {2: 1}, {2: 0}),
                ({0, 1}, {0: 1, 1: 1}, {0: 0, 1: 1}),
            ],
            [(({0, 1}, {0: 1, 1: 0}, {0: 0, 1: 0}), ({0, 1}, {0: 0, 1: 1}, {0: 0, 1: 0}))],
            True,
        ),
        (
            "p3_NO_mini_ATM_full_tree",
            3, 0b000, 0b111,
            [
                ({2}, {2: 1}, {2: 0}),
                ({0, 1}, {0: 1, 1: 1}, {0: 0, 1: 1}),
                ({0, 1}, {0: 1, 1: 1}, {0: 1, 1: 0}),
            ],
            [(({0, 1}, {0: 1, 1: 0}, {0: 0, 1: 0}), ({0, 1}, {0: 0, 1: 1}, {0: 0, 1: 0}))],
            False,
        ),
    ]

    for name, p, x_start, x_acc, erules, urules, expected_td in cases:
        W, target_rule = compute_winning_set(p, x_acc, erules, urules)
        assert (x_start not in W) == expected_td, f"W mismatch on {name}"
        n_verts, rels = build_A_bin(p, x_start, x_acc, erules, urules)
        for r in rels:
            assert 0 < len(r) < n_verts * n_verts
        assert check_rigid_core_sat(n_verts, rels), f"Not rigid core: {name}"
        if expected_td:
            h = explicit_h_A_bin(p, W, target_rule, urules)
            for u in range(n_verts):
                assert h[1 << u] == u
            # Exhaustive verification on ALL 2^|A|-1 subsets (Pure-B, Pure-H, AND Mixed!)
            verify_hom_binary(n_verts, rels, h)
        if p == 2:
            # Unrestricted FULL SAT over all 255 subsets
            sat, _ = sat_tree_duality_binary(n_verts, rels, idempotent=False)
            assert sat == expected_td, f"Full SAT mismatch on {name}"
        elif not expected_td:
            # For p=3 NO cases, UNSAT on Pure-B + Pure-H induced substructure proves UNSAT of full U(A)
            pure_subs = list(range(1, 1 << (2 * p))) + [m << (2 * p) for m in range(1, 16)]
            sat, _ = sat_tree_duality_binary(n_verts, rels, idempotent=False, allowed_subsets=pure_subs)
            assert not sat, f"p=3 NO instance unexpectedly SAT on {name}"

    print(f"[Suite 3] Binary rigid-core A_bin verified exhaustively across {len(cases)} YES/NO cases (p=2,3): PASS")


# ============================================================================
# Suite 4: Fan Digraph D_n, Height-Min Retraction, & Fixed-Sig B(A) (Lemmas 3.1-3.4)
# ============================================================================

def build_Dn(n):
    meta = {0: ("S", -1, 0)}
    edges = set()
    nxt = 1
    a, p_v, q_v, c = {}, {}, {}, {}
    for i in range(n + 1):
        a[i, 1] = nxt
        meta[nxt] = ("A", i, 1)
        nxt += 1
        edges.add((0, a[i, 1]))
        for l in range(1, n + 1):
            a[i, l + 1] = nxt
            meta[nxt] = ("A", i, l + 1)
            nxt += 1
            if i >= 1 and l == i:
                edges.add((a[i, l], a[i, l + 1]))
            else:
                p_v[i, l] = nxt
                meta[nxt] = ("P", i, l + 1)
                nxt += 1
                q_v[i, l] = nxt
                meta[nxt] = ("Q", i, l)
                nxt += 1
                edges.add((a[i, l], p_v[i, l]))
                edges.add((q_v[i, l], p_v[i, l]))
                edges.add((q_v[i, l], a[i, l + 1]))
        c[i] = nxt
        meta[nxt] = ("C", i, n + 2)
        nxt += 1
        edges.add((a[i, n + 1], c[i]))
    return nxt, edges, meta, a, p_v, q_v, c


def suite_4_fan_and_fixed_sig():
    # 4a. Verify D_n explicit f_D on all span-0 edges for n = 1, 2, 3 + full U(D_1) retraction
    for n in (1, 2, 3):
        V, edges, meta, a, p_v, q_v, c = build_Dn(n)
        assert V == 1 + (n + 1) * (3 * n + 2) - 2 * n
        assert len(edges) == (n + 1) * (3 * n + 2) - 2 * n
        max_h = n + 2
        by_h = [[] for _ in range(max_h + 1)]
        for v in range(V):
            by_h[meta[v][2]].append(v)
        out_adj = [0] * V
        for u, v in edges:
            out_adj[u] |= 1 << v

        def f_0(verts, h_val):
            if len(verts) == 1:
                return verts[0]
            if h_val == 0:
                return 0
            if h_val == max_h:
                return c[0]
            branches = {meta[v][1] for v in verts}
            kinds = {meta[v][0] for v in verts}
            tb = next(iter(branches)) if len(branches) == 1 else 0
            if "P" in kinds and "Q" in kinds:
                return a[tb, h_val]
            if "P" in kinds:
                return p_v[tb, h_val - 1]
            if "Q" in kinds:
                return q_v[tb, h_val]
            return a[tb, h_val]

        by_h_subs = [[] for _ in range(max_h + 1)]
        f_val = {}
        for h_val in range(max_h + 1):
            vs = by_h[h_val]
            for m in range(1, 1 << len(vs)):
                verts = [vs[i] for i in range(len(vs)) if (m >> i) & 1]
                s = 0
                for v in verts:
                    s |= 1 << v
                by_h_subs[h_val].append((s, verts))
                f_val[s] = f_0(verts, h_val)

        for v in range(V):
            assert f_val[1 << v] == v
        for m in range(1, 1 << (n + 1)):
            if m.bit_count() >= 2:
                s = 0
                for i in range(n + 1):
                    if (m >> i) & 1:
                        s |= 1 << c[i]
                assert f_val[s] == c[0]

        for h_val in range(max_h):
            for X, x_verts in by_h_subs[h_val]:
                if any(out_adj[v] == 0 for v in x_verts):
                    continue
                u_out = 0
                for v in x_verts:
                    u_out |= out_adj[v]
                for Y, _ in by_h_subs[h_val + 1]:
                    if (Y & ~u_out) != 0:
                        continue
                    if all((out_adj[v] & Y) != 0 for v in x_verts):
                        assert (f_val[X], f_val[Y]) in edges

        if n == 1:
            full_h = {}
            for mask in range(1, 1 << V):
                verts = [v for v in range(V) if (mask >> v) & 1]
                min_ht = min(meta[v][2] for v in verts)
                rho_mask = 0
                for v in verts:
                    if meta[v][2] == min_ht:
                        rho_mask |= 1 << v
                full_h[mask] = f_val[rho_mask]
            verify_hom_binary(V, [edges], full_h)

    # 4b. Verify B(A) rigidity AND full U_0(D_2) U U(A) -> B(A) SAT equivalence on n=2 rigid cores!
    # Both A_yes_rigid and A_no_rigid are 2-element rigid cores with n=2 binary relations:
    #   A_yes_rigid = ({0,1}; R_1={(0,0),(0,1),(1,1)}, R_2={(0,0)}) -> rigid! (Wait: check: (0,0) fixes 0;
    #     if 1->0 then (1,1)->(0,0) is in R_1! So add R_2={(1,1)}? No, with R_1={(0,0),(0,1),(1,1)} and
    #     R_2={(1,1)}, 1 is fixed, 0 could map to 1! So use n=2 with A_yes=({0,1}; {(0,1)}, {(0,0),(0,1),(1,1)}) ->
    #     {(0,1)} ALREADY makes A_yes rigid (P_2 is rigid AND has min set polymorphism!)!
    #   A_no_rigid  = ({0,1}; {(0,1),(1,0)}, {(0,0)}) -> rigid core (0 fixed by {(0,0)}, 1 fixed by K_2), NO tree duality!
    for label, A_verts, A_rels, exp_td in [
        ("B(P2_plus_le_rigid_YES)", 2, [{(0, 1)}, {(0, 0), (0, 1), (1, 1)}], True),
        ("B(K2_plus_pin_rigid_NO)", 2, [{(0, 1), (1, 0)}, {(0, 0)}], False),
    ]:
        assert check_rigid_core_sat(A_verts, A_rels), f"{label}: base A not rigid"
        sat_a, _ = sat_tree_duality_binary(A_verts, A_rels)
        assert sat_a == exp_td
        n_rel = len(A_rels)
        V_D, E_D, meta_D, _, _, _, c = build_Dn(n_rel)
        V_B = V_D + A_verts
        R_tri = set()
        for u in range(A_verts):
            for v in range(A_verts):
                R_tri.add((c[0], V_D + u, V_D + v))
        for idx, rel in enumerate(A_rels, start=1):
            for u, v in rel:
                R_tri.add((c[idx], V_D + u, V_D + v))

        # Rigidity check via SAT on B(A)
        solver = Cadical195()

        def v_id(x, y):
            return x * V_B + y + 1

        for x in range(V_B):
            solver.add_clause([v_id(x, y) for y in range(V_B)])
            for y1 in range(V_B):
                for y2 in range(y1 + 1, V_B):
                    solver.add_clause([-v_id(x, y1), -v_id(x, y2)])
        solver.add_clause([-v_id(x, x) for x in range(V_B)])
        out_ed = [[] for _ in range(V_B)]
        for u, v in E_D:
            out_ed[u].append(v)
        for u, v in E_D:
            for y1 in range(V_B):
                if out_ed[y1]:
                    solver.add_clause([-v_id(u, y1)] + [v_id(v, y2) for y2 in out_ed[y1]])
                else:
                    solver.add_clause([-v_id(u, y1)])
        for u in range(V_D, V_B):
            for y in range(V_D):
                solver.add_clause([-v_id(u, y)])
        c_set = {c[i] for i in range(n_rel + 1)}
        for a0, b0, c0 in R_tri:
            for y1 in c_set:
                for y2 in range(V_D, V_B):
                    for y3 in range(V_D, V_B):
                        if (y1, y2, y3) not in R_tri:
                            solver.add_clause([-v_id(a0, y1), -v_id(b0, y2), -v_id(c0, y3)])
        assert not solver.solve(), f"B(A) not rigid for {label}"
        solver.delete()

        # Direct SAT check of U_0(D_2) U U(A) -> B(A) (exact equivalent of U(B(A)) -> B(A) by Lemma 3.1!)
        max_h = n_rel + 2
        by_h = [[] for _ in range(max_h + 1)]
        for v in range(V_D):
            by_h[meta_D[v][2]].append(v)
        out_adj = [0] * V_D
        for u, v in E_D:
            out_adj[u] |= 1 << v

        # Collect all span-0 subsets of V_D and all nonempty subsets of A
        d_subs = []
        by_h_subs = [[] for _ in range(max_h + 1)]
        for h_val in range(max_h + 1):
            vs = by_h[h_val]
            for m in range(1, 1 << len(vs)):
                verts = [vs[i] for i in range(len(vs)) if (m >> i) & 1]
                s = 0
                for v in verts:
                    s |= 1 << v
                d_subs.append(s)
                by_h_subs[h_val].append((s, verts))
        a_subs = [m << V_D for m in range(1, 1 << A_verts)]
        all_subs = d_subs + a_subs
        s_idx = {s: i for i, s in enumerate(all_subs)}

        td_solver = Cadical195()

        def tvid(si, v):
            return si * V_B + v + 1

        for si in range(len(all_subs)):
            td_solver.add_clause([tvid(si, v) for v in range(V_B)])
            for v1 in range(V_B):
                for v2 in range(v1 + 1, V_B):
                    td_solver.add_clause([-tvid(si, v1), -tvid(si, v2)])

        # E_D edges in U_0(D_2)
        for h_val in range(max_h):
            for X, x_verts in by_h_subs[h_val]:
                if any(out_adj[v] == 0 for v in x_verts):
                    continue
                u_out = 0
                for v in x_verts:
                    u_out |= out_adj[v]
                for Y, _ in by_h_subs[h_val + 1]:
                    if (Y & ~u_out) != 0:
                        continue
                    if all((out_adj[v] & Y) != 0 for v in x_verts):
                        ix, iy = s_idx[X], s_idx[Y]
                        for u in range(V_B):
                            if out_ed[u]:
                                td_solver.add_clause([-tvid(ix, u)] + [tvid(iy, w) for w in out_ed[u]])
                            else:
                                td_solver.add_clause([-tvid(ix, u)])

        # R_tri triples in U(B(A)): X <= {c[0]..c[n_rel]}, Y, Z <= A
        # Check every triple (X, Y, Z) in R_tri(U(B(A)))
        c_subs = [s for s, _ in by_h_subs[max_h]]
        for X in c_subs:
            x_cs = [c[i] for i in range(n_rel + 1) if (X >> c[i]) & 1]
            for Y in a_subs:
                y_vs = [V_D + u for u in range(A_verts) if (Y >> (V_D + u)) & 1]
                for Z in a_subs:
                    z_vs = [V_D + u for u in range(A_verts) if (Z >> (V_D + u)) & 1]
                    # Check R_tri(U(B)) condition
                    ok = True
                    for xc in x_cs:
                        if not any((xc, yv, zv) in R_tri for yv in y_vs for zv in z_vs):
                            ok = False
                            break
                    if ok:
                        for yv in y_vs:
                            if not any((xc, yv, zv) in R_tri for xc in x_cs for zv in z_vs):
                                ok = False
                                break
                    if ok:
                        for zv in z_vs:
                            if not any((xc, yv, zv) in R_tri for xc in x_cs for yv in y_vs):
                                ok = False
                                break
                    if ok:
                        ix, iy, iz = s_idx[X], s_idx[Y], s_idx[Z]
                        # Enforce g(X) in c_set, g(Y) in A, g(Z) in A, and (g(X), g(Y), g(Z)) in R_tri
                        for v in range(V_B):
                            if v not in c_set:
                                td_solver.add_clause([-tvid(ix, v)])
                        for v in range(V_D):
                            td_solver.add_clause([-tvid(iy, v)])
                            td_solver.add_clause([-tvid(iz, v)])
                        for xc in c_set:
                            for yv in range(V_D, V_B):
                                for zv in range(V_D, V_B):
                                    if (xc, yv, zv) not in R_tri:
                                        td_solver.add_clause([-tvid(ix, xc), -tvid(iy, yv), -tvid(iz, zv)])

        sat_b = td_solver.solve()
        td_solver.delete()
        assert sat_b == exp_td, f"B(A) tree-duality SAT mismatch for {label}: sat_b={sat_b}, exp={exp_td}"

    print("[Suite 4] Fan D_n (n=1,2,3), full U(D_1) retraction, and rigid-core B(A) SAT equivalence verified: PASS")


# ============================================================================
# Suite 5: Balanced Digraph Encoding D(S) (Lemma 3.5)
# ============================================================================

def build_D_S(S_size, R_tuples):
    """Build balanced digraph D(S) for k-ary nonempty relation R_tuples on 0..S_size-1."""
    k = len(R_tuples[0])
    meta = {}
    edges = set()
    nxt = 0
    v_S = {}
    for a in range(S_size):
        v_S[a] = nxt
        meta[nxt] = ("BASE", None, 0, a, None)
        nxt += 1
    v_R = {}
    for r in R_tuples:
        v_R[r] = nxt
        meta[nxt] = ("REL", None, k + 2, None, r)
        nxt += 1
    a_node, p_node, q_node = {}, {}, {}
    for a in range(S_size):
        for r in R_tuples:
            e = (a, r)
            a_node[e, 1] = nxt
            meta[nxt] = ("A", e, 1, a, r)
            nxt += 1
            edges.add((v_S[a], a_node[e, 1]))
            for l in range(1, k + 1):
                a_node[e, l + 1] = nxt
                meta[nxt] = ("A", e, l + 1, a, r)
                nxt += 1
                if a == r[l - 1]:
                    edges.add((a_node[e, l], a_node[e, l + 1]))
                else:
                    p_node[e, l] = nxt
                    meta[nxt] = ("P", e, l + 1, a, r)
                    nxt += 1
                    q_node[e, l] = nxt
                    meta[nxt] = ("Q", e, l, a, r)
                    nxt += 1
                    edges.add((a_node[e, l], p_node[e, l]))
                    edges.add((q_node[e, l], p_node[e, l]))
                    edges.add((q_node[e, l], a_node[e, l + 1]))
            edges.add((a_node[e, k + 1], v_R[r]))
    assert nxt == (3 * k + 1) * len(R_tuples) * S_size + (1 - 2 * k) * len(R_tuples) + S_size
    assert len(edges) == (3 * k + 2) * len(R_tuples) * S_size - 2 * k * len(R_tuples)
    return nxt, edges, meta, v_S, v_R, a_node, p_node, q_node


def suite_5_balanced_digraph_D():
    # 5a. Exhaustive completeness check of explicit f_0 on D(S_yes)
    R_yes = [(0, 0), (0, 1), (1, 1)]
    V, edges, meta, v_S, v_R, a_node, p_node, q_node = build_D_S(2, R_yes)
    k = 2
    by_h = [[] for _ in range(k + 3)]
    for v in range(V):
        by_h[meta[v][2]].append(v)
    out_adj = [0] * V
    for u, v in edges:
        out_adj[u] |= 1 << v

    def h_min(xs):
        return min(xs)

    def f_0(verts, h_val):
        if h_val == 0:
            return v_S[h_min({meta[v][3] for v in verts})]
        if h_val == k + 2:
            rs = [meta[v][4] for v in verts]
            return v_R[tuple(h_min({r[l] for r in rs}) for l in range(k))]
        a_star = h_min({meta[v][3] for v in verts})
        rs = [meta[v][4] for v in verts]
        r_star = tuple(h_min({r[l] for r in rs}) for l in range(k))
        e_star = (a_star, r_star)
        kinds = {meta[v][0] for v in verts}
        if "P" in kinds and "Q" in kinds:
            return a_node[e_star, h_val]
        if "P" in kinds:
            return p_node[e_star, h_val - 1] if (e_star, h_val - 1) in p_node else a_node[e_star, h_val]
        if "Q" in kinds:
            return q_node[e_star, h_val] if (e_star, h_val) in q_node else a_node[e_star, h_val]
        return a_node[e_star, h_val]

    by_h_subs = [[] for _ in range(k + 3)]
    f_val = {}
    for h_val in range(k + 3):
        vs = by_h[h_val]
        for m in range(1, 1 << len(vs)):
            verts = [vs[i] for i in range(len(vs)) if (m >> i) & 1]
            s = 0
            for v in verts:
                s |= 1 << v
            by_h_subs[h_val].append((s, verts))
            f_val[s] = f_0(verts, h_val)
    for v in range(V):
        assert f_val[1 << v] == v
    checked_edges = 0
    for h_val in range(k + 2):
        for X, x_verts in by_h_subs[h_val]:
            if any(out_adj[v] == 0 for v in x_verts):
                continue
            u_out = 0
            for v in x_verts:
                u_out |= out_adj[v]
            for Y, _ in by_h_subs[h_val + 1]:
                if (Y & ~u_out) != 0:
                    continue
                if all((out_adj[v] & Y) != 0 for v in x_verts):
                    checked_edges += 1
                    assert (f_val[X], f_val[Y]) in edges

    # 5b. Rigidity preservation on rigid core P_2 = ({0,1}; {(0,1)})
    V_r, E_r, _, _, _, _, _, _ = build_D_S(2, [(0, 1)])
    assert check_rigid_core_sat(V_r, [E_r])

    # 5c. Exact SAT soundness check on NO-instance D(K_2) (height 4!)
    V_no, E_no, meta_no, _, _, _, _, _ = build_D_S(2, [(0, 1), (1, 0)])
    by_h_no = [[] for _ in range(5)]
    for v in range(V_no):
        by_h_no[meta_no[v][2]].append(v)
    out_no = [0] * V_no
    out_nbrs_no = [[] for _ in range(V_no)]
    for u, v in E_no:
        out_no[u] |= 1 << v
        out_nbrs_no[u].append(v)
    subs_no = []
    by_h_subs_no = [[] for _ in range(5)]
    for h_val in range(5):
        vs = by_h_no[h_val]
        for m in range(1, 1 << len(vs)):
            verts = [vs[i] for i in range(len(vs)) if (m >> i) & 1]
            s = 0
            for v in verts:
                s |= 1 << v
            subs_no.append(s)
            by_h_subs_no[h_val].append((s, verts))
    s_idx = {s: i for i, s in enumerate(subs_no)}
    solver = Cadical195()

    def vid(si, v):
        return si * V_no + v + 1

    for si in range(len(subs_no)):
        solver.add_clause([vid(si, v) for v in range(V_no)])
        for v1 in range(V_no):
            for v2 in range(v1 + 1, V_no):
                solver.add_clause([-vid(si, v1), -vid(si, v2)])
    for h_val in range(4):
        for X, x_verts in by_h_subs_no[h_val]:
            if any(out_no[v] == 0 for v in x_verts):
                continue
            u_out = 0
            for v in x_verts:
                u_out |= out_no[v]
            for Y, _ in by_h_subs_no[h_val + 1]:
                if (Y & ~u_out) != 0:
                    continue
                if all((out_no[v] & Y) != 0 for v in x_verts):
                    ix, iy = s_idx[X], s_idx[Y]
                    for u in range(V_no):
                        if out_nbrs_no[u]:
                            solver.add_clause([-vid(ix, u)] + [vid(iy, w) for w in out_nbrs_no[u]])
                        else:
                            solver.add_clause([-vid(ix, u)])
    assert not solver.solve(), "D(K_2) must NOT admit U_0(D(K_2)) -> D(K_2)"
    solver.delete()

    print(
        f"[Suite 5] Balanced digraph D(S) verified (explicit f_0 on {len(f_val)} span-0 subsets / "
        f"{checked_edges} edges, rigid D(P_2), SAT UNSAT on D(K_2)): PASS"
    )


# ============================================================================
# Suite 6: Deterministic EXPTIME AC Self-Reduction Algorithm (Theorem 1)
# ============================================================================

def find_core_exact(n_verts, relations):
    """Find minimum-cardinality induced substructure B with A -> B (Lemma 1.1)."""
    for k in range(1, n_verts + 1):
        for B in combinations(range(n_verts), k):
            B_set = set(B)
            solver = Cadical195()

            def vid(x, bi):
                return x * k + bi + 1

            for x in range(n_verts):
                solver.add_clause([vid(x, bi) for bi in range(k)])
                for b1 in range(k):
                    for b2 in range(b1 + 1, k):
                        solver.add_clause([-vid(x, b1), -vid(x, b2)])
            for rel in relations:
                out_b = [[] for _ in range(k)]
                for b1 in range(k):
                    for b2 in range(k):
                        if (B[b1], B[b2]) in rel:
                            out_b[b1].append(b2)
                for u, v in rel:
                    for b1 in range(k):
                        if out_b[b1]:
                            solver.add_clause([-vid(u, b1)] + [vid(v, b2) for b2 in out_b[b1]])
                        else:
                            solver.add_clause([-vid(u, b1)])
            if solver.solve():
                raw = set(solver.get_model())
                rho = {}
                for x in range(n_verts):
                    for bi in range(k):
                        if vid(x, bi) in raw:
                            rho[x] = bi
                            break
                solver.delete()
                b_idx = {b: i for i, b in enumerate(B)}
                B_rels = [
                    {(b_idx[u], b_idx[v]) for u, v in rel if u in B_set and v in B_set}
                    for rel in relations
                ]
                return k, B_rels, list(B), rho
            solver.delete()
    raise RuntimeError("Unreachable")


def ac_closure_binary(n_verts, u_rel_edges, rels, L0):
    """Exact arc-consistency closure AC(L0) on U(B) (Lemma 1.2)."""
    L = dict(L0)
    out_m = []
    in_m = []
    for rel in rels:
        om = [0] * n_verts
        im = [0] * n_verts
        for u, v in rel:
            om[u] |= 1 << v
            im[v] |= 1 << u
        out_m.append(om)
        in_m.append(im)

    changed = True
    while changed:
        changed = False
        for r_idx, u_edges in enumerate(u_rel_edges):
            om = out_m[r_idx]
            im = in_m[r_idx]
            for X, Y in u_edges:
                lx = L[X]
                ly = L[Y]
                if lx == 0 or ly == 0:
                    return None
                new_lx = 0
                m = lx
                while m:
                    lsb = m & -m
                    u = lsb.bit_length() - 1
                    if om[u] & ly:
                        new_lx |= lsb
                    m ^= lsb
                if new_lx == 0:
                    return None
                if new_lx != lx:
                    L[X] = new_lx
                    lx = new_lx
                    changed = True
                new_ly = 0
                m = ly
                while m:
                    lsb = m & -m
                    v = lsb.bit_length() - 1
                    if im[v] & lx:
                        new_ly |= lsb
                    m ^= lsb
                if new_ly == 0:
                    return None
                if new_ly != ly:
                    L[Y] = new_ly
                    changed = True
    return L


def decide_tree_duality_exptime(n_verts, relations):
    """Direct implementation of Theorem 1 (Lemmas 1.1 & 1.2) on binary structures."""
    k, B_rels, B_list, rho = find_core_exact(n_verts, relations)
    u_rel_edges = [list(iter_power_binary_edges(k, rel)) for rel in B_rels]
    all_b = (1 << k) - 1
    singletons = [1 << b for b in range(k)]
    others = [m for m in range(1, 1 << k) if m.bit_count() >= 2]
    order = singletons + others

    h_B = {1 << b: b for b in range(k)}
    for idx in range(k, len(order)):
        X_t = order[idx]
        found = None
        for b in range(k):
            L0 = {order[s]: (1 << h_B[order[s]]) for s in range(idx)}
            L0[X_t] = 1 << b
            for s in range(idx + 1, len(order)):
                L0[order[s]] = all_b
            L_star = ac_closure_binary(k, u_rel_edges, B_rels, L0)
            if L_star is not None:
                found = b
                break
        if found is None:
            return False, None
        h_B[X_t] = found

    verify_hom_binary(k, B_rels, h_B)
    h_A = {}
    for mask in range(1, 1 << n_verts):
        img = 0
        for a in range(n_verts):
            if (mask >> a) & 1:
                img |= 1 << rho[a]
        h_A[mask] = B_list[h_B[img]]
    verify_hom_binary(n_verts, relations, h_A)
    return True, h_A


def suite_6_exptime_algorithm():
    T3 = {(0, 1), (0, 2), (1, 2)}
    P3 = {(0, 1), (1, 2)}
    T3_twin = T3 | {(0, 3), (3, 2)}
    K2 = {(0, 1), (1, 0)}
    C3 = {(0, 1), (1, 2), (2, 0)}

    n_yes, rels_yes = build_A_bin(
        2, 0b00, 0b11,
        [({0, 1}, {0: 1, 1: 1}, {0: 1, 1: 0})],
        [(({0, 1}, {0: 1, 1: 0}, {0: 0, 1: 0}), ({0, 1}, {0: 0, 1: 1}, {0: 0, 1: 0}))],
    )
    n_no, rels_no = build_A_bin(
        2, 0b00, 0b11,
        [({0, 1}, {0: 1, 1: 1}, {0: 1, 1: 0}), ({0, 1}, {0: 1, 1: 1}, {0: 0, 1: 1})],
        [(({0, 1}, {0: 1, 1: 0}, {0: 0, 1: 0}), ({0, 1}, {0: 0, 1: 1}, {0: 0, 1: 0}))],
    )

    tests = [
        ("T_3", 3, [T3], True),
        ("P_3", 3, [P3], True),
        ("T_3_noncore", 4, [T3_twin], True),
        ("K_2", 2, [K2], False),
        ("C_3", 3, [C3], False),
        ("A_bin_p2_YES", n_yes, rels_yes, True),
        ("A_bin_p2_NO", n_no, rels_no, False),
    ]
    for name, nv, rels, exp in tests:
        ans, h = decide_tree_duality_exptime(nv, rels)
        sat, _ = sat_tree_duality_binary(nv, rels)
        assert ans == exp == sat, f"EXPTIME AC mismatch on {name}: ans={ans}, sat={sat}, exp={exp}"
        if exp:
            assert h is not None
    print(f"[Suite 6] Theorem 1 EXPTIME AC self-reduction verified on {len(tests)} structures: PASS")


# ============================================================================
# Suite 7: AST Zero-Float Audit
# ============================================================================

def suite_7_ast_zero_float():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_modules = {"math", "cmath", "numpy", "scipy", "statistics", "random", "decimal"}
    forbidden_calls = {"float", "truediv"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division '/' operator found")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] not in forbidden_modules
        if isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split(".")[0] not in forbidden_modules
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in forbidden_calls
    print("[Suite 7] AST zero-float / zero-truediv audit: PASS")


def main():
    suite_1_shift_selector()
    suite_2_semilattice_H()
    suite_3_binary_rigid_core()
    suite_4_fan_and_fixed_sig()
    suite_5_balanced_digraph_D()
    suite_6_exptime_algorithm()
    suite_7_ast_zero_float()
    print("PASS")


if __name__ == "__main__":
    main()
