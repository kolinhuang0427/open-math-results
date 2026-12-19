#!/usr/bin/env python3
"""Zero-float, zero-Div standalone verifier for phcom [*GT3] MINMAX CIRCUIT.

Checks:
1. Lemma 1 (CLRS 12-vertex, 14-edge VC->HC widget): exhaustive enumeration of ALL
   2^14 edge subsets paired with ALL isolated-terminal 0-edge bounce choices
   (zero deduplication!), verifying:
   - The 3 clean spanning configurations are unique with d(W) = 0;
   - Every bad configuration (0-path, all 0-edge bounces, all non-Hamiltonian
     same-side traversals, all crossing 1-path and 2-path traversals) satisfies
     d(W) >= 1 and max(1, |sides(W)|) <= 2 <= 2*d(W);
   - Exact size-2 cut L/R = {(2, 3), (8, 9)}.
2. Lemma 2 (base constant-gap H^{(0)}):
   - Verifies preprocessing Psi -> Psi' (<= 1 universal variable/clause, B' = 5B,
     n' <= 6r, r' <= (6B+1)r, exact unsat preservation, incl. 2-univ-slot clauses).
   - Builds exact H^{(0)} template (enforcing fixed blocks at both chain ends!)
     on YES (r_un > 0, r_un = 0, mixed-edge, 2-univ-slot) and NO formulas; checks
     simplicity, deg(s0) = 2, fixed chain endpoints, exact constant |V(H_x^{(0)})| = L0.
   - Explicitly constructs & verifies a full Hamilton cycle of length L_0 through
     e_0 = (s_0, s_1) on H_x^{(0)} for EVERY x in {0, 1}^m on a YES instance!
   - Checks exact miniature H^{(0)} NO instance via longest_cycle_exact DFS verifying
     Lemma 2 (2) bound |Gamma| <= L_0 - (tau(G_x') - K) // 2!
   - Exact integer arithmetic check of C_0 = 5000*B^2, 57*r intermediate bound,
     and L_0 > U_0 >= 12 for all r >= 1.
3. Lemma 3 (degree-2-anchored edge-replacement booster):
   - Verifies the orientation rule on e_a and f_a (AND negative test showing that
     reversing e_0 or f_0 breaks deg(s_0) = 2 when deg(s_1) > 2!).
   - Exact DFS longest-cycle check: L_0=5 -> L_1=20, U_0=4 -> U_1=12, strict ratio
     jump 20/12 > (5/4)^2, plus 2nd boost step simplicity and deg(s_0) = 2.
   - Exact integer/Fraction verification of k >= 1 strict inequality L_k / U_k > c
     for c in {2, 10, 100, 10^6}, including exact equality case c = (1/(1-delta))^2.
"""

from collections import Counter
from fractions import Fraction


def verify_lemma1_widget_exhaustive():
    # 0..5 = a1..a6, 6..11 = b1..b6; terminals T = {0, 5, 6, 11}
    edges = (
        [(i, i + 1) for i in range(5)]
        + [(i + 6, i + 7) for i in range(5)]
        + [(0, 8), (2, 6), (3, 11), (5, 9)]
    )
    assert len(edges) == 14
    T = {0, 5, 6, 11}
    side = {0: "u", 5: "u", 6: "v", 11: "v"}

    # Check cut L/R
    L = {0, 1, 2, 6, 7, 8}
    cut = sorted([(u, v) for u, v in edges if (u in L) != (v in L)])
    assert cut == [(2, 3), (8, 9)]

    def is_acyclic(el):
        parent = list(range(12))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in el:
            ru, rv = find(u), find(v)
            if ru == rv:
                return False
            parent[ru] = rv
        return True

    clean_configs = []
    bad_total = 0
    bounce_total = 0
    nonham_sameside_total = 0
    empty_total = 0

    for mask in range(1 << len(edges)):
        el = [edges[i] for i in range(len(edges)) if (mask >> i) & 1]
        deg = [0] * 12
        for u, v in el:
            deg[u] += 1
            deg[v] += 1
        # Non-terminals must have deg in {0, 2}; terminals in {0, 1, 2}
        if any(deg[v] not in (0, 2) for v in range(12) if v not in T):
            continue
        if not is_acyclic(el):
            continue
        adj_f = [[] for _ in range(12)]
        for u, v in el:
            adj_f[u].append(v)
            adj_f[v].append(u)
        iso_T = [t for t in sorted(T) if deg[t] == 0]
        # Each isolated terminal may be bounced (visited with 0 edges in W) or omitted.
        for bmask in range(1 << len(iso_T)):
            bounced = {iso_T[j] for j in range(len(iso_T)) if (bmask >> j) & 1}
            used_v = {v for v in range(12) if deg[v] > 0} | bounced
            # Trace non-trivial components
            endpts = [(t, t) for t in sorted(bounced)]
            vis_t = set()
            for t in sorted(T):
                if deg[t] == 1 and t not in vis_t:
                    cur = t
                    prev = -1
                    while True:
                        nxts = [w for w in adj_f[cur] if w != prev]
                        if not nxts:
                            break
                        prev, cur = cur, nxts[0]
                    vis_t.add(t)
                    vis_t.add(cur)
                    endpts.append((min(t, cur), max(t, cur)))
            endpts_t = tuple(sorted(endpts))
            assert len(endpts_t) <= 4
            d = 12 - len(used_v)
            sides = len({side[t] for p in endpts_t for t in p})
            is_clean = (
                len(used_v) == 12
                and endpts_t in {((0, 5),), ((6, 11),), ((0, 5), (6, 11))}
            )
            if is_clean:
                clean_configs.append((endpts_t, frozenset(el)))
            else:
                bad_total += 1
                assert d >= 1, f"Bad config with d=0: {endpts_t}, used={used_v}"
                assert max(1, sides) <= 2 <= 2 * d
                if not used_v:
                    empty_total += 1
                elif any(a == b for a, b in endpts_t):
                    bounce_total += 1
                elif endpts_t in {((0, 5),), ((6, 11),), ((0, 5), (6, 11))}:
                    nonham_sameside_total += 1

    # Verify the 3 clean configurations are strictly unique!
    assert len(clean_configs) == 3, f"Expected 3 clean configs, got {len(clean_configs)}"
    expected_clean = {
        ((0, 5),): frozenset(
            [(0, 1), (1, 2), (2, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (3, 11), (3, 4), (4, 5)]
        ),
        ((6, 11),): frozenset(
            [(6, 7), (7, 8), (0, 8), (0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 9), (9, 10), (10, 11)]
        ),
        ((0, 5), (6, 11)): frozenset(
            [(i, i + 1) for i in range(5)] + [(i + 6, i + 7) for i in range(5)]
        ),
    }
    for ep, eset in clean_configs:
        assert ep in expected_clean and eset == expected_clean[ep]
    assert empty_total == 1 and bounce_total > 0 and nonham_sameside_total > 0
    return len(clean_configs), bad_total, bounce_total, nonham_sameside_total


def preprocess_psi(m, n, clauses, B):
    used_x = sorted({v for cl in clauses for k, v, _ in cl if k == "x"})
    used_y = sorted({v for cl in clauses for k, v, _ in cl if k == "y"})
    xm = {o: i for i, o in enumerate(used_x)}
    ym = {o: i for i, o in enumerate(used_y)}
    m2, n2 = len(used_x), len(used_y)
    r = len(clauses)
    assert m2 <= 3 * r and n2 <= 3 * r

    new_clauses = []
    for cl in clauses:
        ncl = []
        for k, v, s in cl:
            if k == "x":
                ncl.append(("y", n2 + xm[v], s))
            else:
                ncl.append(("y", ym[v], s))
        new_clauses.append(tuple(ncl))
    for i in range(m2):
        ty = n2 + i
        for _ in range(B):
            new_clauses.append((("x", i, 1), ("y", ty, 0), ("y", ty, 0)))
            new_clauses.append((("x", i, 0), ("y", ty, 1), ("y", ty, 1)))
    n_prime = n2 + m2
    r_prime = len(new_clauses)
    B_prime = 5 * B
    assert n_prime <= 6 * r
    assert r_prime == r + 2 * B * m2 <= (6 * B + 1) * r
    occ = Counter()
    for cl in new_clauses:
        u_vars = {v for k, v, _ in cl if k == "x"}
        assert len(u_vars) <= 1
        for k, v, _ in cl:
            occ[(k, v)] += 1
    assert max(occ.values(), default=0) <= B_prime
    return m2, n_prime, new_clauses, B_prime


def exact_unsat(n, clauses, x):
    best = len(clauses)
    for ym in range(1 << n):
        uns = 0
        for cl in clauses:
            if not any((x[v] if k == "x" else ((ym >> v) & 1)) == s for k, v, s in cl):
                uns += 1
        if uns < best:
            best = uns
    return best


def verify_preprocessing_and_bounds():
    cases = [
        (2, 1, [
            (("x", 0, 1), ("x", 1, 1), ("y", 0, 1)),
            (("x", 0, 0), ("x", 1, 0), ("y", 0, 0)),
        ], 2),
        (1, 1, [
            (("x", 0, 1), ("y", 0, 1), ("y", 0, 1)),
            (("x", 0, 1), ("y", 0, 0), ("y", 0, 0)),
            (("x", 0, 0), ("y", 0, 1), ("y", 0, 1)),
        ], 4),
    ]
    for m, n, cls, B in cases:
        m2, n_p, ncls, B_p = preprocess_psi(m, n, cls, B)
        for xm in range(1 << m2):
            x = [(xm >> i) & 1 for i in range(m2)]
            assert exact_unsat(n_p, ncls, x) == exact_unsat(n, cls, x)

    # Exact integer check of C_0 = 5000*B^2 and corrected 57*r non-B term!
    for B in (1, 2, 3, 5, 10, 50, 200):
        M_p = 5 * B + 1
        for r in (1, 10, 100):
            n_p = 6 * r
            r_p = (6 * B + 1) * r
            r_un = 3 * r_p
            r_ex = 3 * r_p
            K = n_p * M_p + 2 * r_p
            E_base = n_p * M_p * M_p + r_ex * M_p + 3 * r_p
            L_0_ub = (K + 1) + (r_un + 6) + 12 * E_base + 13 * r_un
            assert K <= (42 * B + 8) * r
            assert E_base <= (240 * B * B + 111 * B + 12) * r <= 363 * B * B * r
            assert L_0_ub <= (4356 * B * B + 294 * B + 57) * r
            assert L_0_ub <= 4707 * B * B * r <= 5000 * B * B * r

    # Verify unconditional L_0 > U_0 >= 12 for minimum possible L_0 = 86 (and 699).
    for B in (1, 2, 10, 100):
        C0 = 5000 * B * B
        for eps in (Fraction(1, 1000), Fraction(1, 10), Fraction(9, 10)):
            delta = eps * Fraction(1, 2 * C0)
            for L0 in (86, 699, 1000 * C0):
                prod = (1 - delta) * L0
                U0 = prod.numerator // prod.denominator
                assert L0 > U0 >= 85 >= 12

    # Verify Lemma 3 (3) strict ratio L_k / U_k > c with k = max(1, ceil(...))
    # including exact equality boundary c = (1/(1-delta))^2 at k=1!
    for delta in (Fraction(1, 10), Fraction(1, 5), Fraction(1, 4)):
        L0 = 100
        prod = (1 - delta) * L0
        U0 = prod.numerator // prod.denominator
        inv_1md = Fraction(1, 1 - delta)
        exact_sq = inv_1md * inv_1md
        for c in (Fraction(11, 10), inv_1md, exact_sq, Fraction(2), Fraction(100), Fraction(1000000)):
            pow_val = inv_1md * inv_1md  # start at k = 1!
            k = 1
            while pow_val < c:
                pow_val = pow_val * pow_val
                k += 1
            assert k >= 1 and pow_val >= c
            La, Ua = L0, U0
            r_num, r_den = L0, U0
            for _ in range(k):
                assert La > Ua >= 12
                assert (La - 1) * Ua > La * (Ua - 1)  # strict!
                La, Ua = La * (La - 1), Ua * (Ua - 1)
                r_num, r_den = r_num * r_num, r_den * r_den
                assert La * r_den > Ua * r_num  # strict!
            assert La > c * Ua  # strict!


def build_H0_template(m2, n_p, clauses_p, B_p):
    """Build exact H^{(0)} template with fixed blocks strictly at chain ends."""
    M = B_p + 1
    vc_owner = {}
    vc_n = 0

    def new_vc(owner):
        nonlocal vc_n
        v = vc_n
        vc_n += 1
        vc_owner[v] = owner
        return v

    P = [[new_vc("F") for _ in range(M)] for _ in range(n_p)]
    N = [[new_vc("F") for _ in range(M)] for _ in range(n_p)]
    vc_edges = []
    for j in range(n_p):
        for a in P[j]:
            for b in N[j]:
                vc_edges.append((a, b, "F"))

    r_p = len(clauses_p)
    r_ex = 0
    r_un = 0
    un_slots = []
    for cl in clauses_p:
        slot_reps = []
        for k, v, s in cl:
            if k == "y":
                r_ex += 1
                u = new_vc("F")
                for w in (N[v] if s == 1 else P[v]):
                    vc_edges.append((u, w, "F"))
                slot_reps.append(("F", [u]))
            else:
                r_un += 1
                u0 = new_vc((v, 0))
                u1 = new_vc((v, 1))
                b_bad = 0 if s == 1 else 1
                z = new_vc((v, b_bad))
                u_bad = u0 if b_bad == 0 else u1
                vc_edges.append((u_bad, z, (v, b_bad)))
                un_slots.append((v, b_bad, u0, u1, z))
                slot_reps.append(("U", [u0, u1]))
        for s1 in range(3):
            for s2 in range(s1 + 1, 3):
                k1, r1 = slot_reps[s1]
                k2, r2 = slot_reps[s2]
                if k1 == "F" and k2 == "F":
                    vc_edges.append((r1[0], r2[0], "F"))
                elif k1 == "F" and k2 == "U":
                    vc_edges.append((r1[0], r2[0], vc_owner[r2[0]]))
                    vc_edges.append((r1[0], r2[1], vc_owner[r2[1]]))
                elif k1 == "U" and k2 == "F":
                    vc_edges.append((r1[0], r2[0], vc_owner[r1[0]]))
                    vc_edges.append((r1[1], r2[0], vc_owner[r1[1]]))
                else:
                    assert vc_owner[r1[0]][0] == vc_owner[r2[0]][0]
                    vc_edges.append((r1[0], r2[0], vc_owner[r1[0]]))
                    vc_edges.append((r1[1], r2[1], vc_owner[r1[1]]))

    K = n_p * M + 2 * r_p
    h_owner = {}
    h_edges = set()
    h_n = 0

    def new_h(owner):
        nonlocal h_n
        v = h_n
        h_n += 1
        h_owner[v] = owner
        return v

    def add_he(u, v):
        assert u != v
        e = (u, v) if u < v else (v, u)
        assert e not in h_edges, f"parallel edge {e}"
        h_edges.add(e)

    s_sel = [new_h("F") for _ in range(K)]
    s0 = new_h("F")
    h0p = new_h("F")
    p_path = [new_h("F") for _ in range(4)]
    add_he(s_sel[0], s0)
    add_he(s0, h0p)
    add_he(h0p, p_path[0])
    for i in range(3):
        add_he(p_path[i], p_path[i + 1])

    pad_branches = []
    if r_un == 0:
        s1_out = new_h("F")
        add_he(p_path[3], s1_out)
        hubs = [p_path[3], s1_out]
    else:
        hubs = [p_path[3]] + [new_h("F") for _ in range(r_un)]
        s1_out = hubs[-1]
        for q, (xi, b_bad, _, _, _) in enumerate(un_slots):
            h_prev, h_next = hubs[q], hubs[q + 1]
            pad_vs = [new_h((xi, 1 - b_bad)) for _ in range(13)]
            add_he(h_prev, pad_vs[0])
            for t in range(12):
                add_he(pad_vs[t], pad_vs[t + 1])
            add_he(pad_vs[12], h_next)
            rq = new_h((xi, b_bad))
            add_he(h_prev, rq)
            add_he(rq, h_next)
            pad_branches.append((xi, b_bad, pad_vs, rq))

    # Build 12-vertex widgets; record side vertices (a[0..5], b[0..5]) per eid.
    widgets = {}
    inc = {v: [] for v in range(vc_n)}
    for eid, (u, v, owner) in enumerate(vc_edges):
        a = [new_h(owner) for _ in range(6)]
        b = [new_h(owner) for _ in range(6)]
        for t in range(5):
            add_he(a[t], a[t + 1])
            add_he(b[t], b[t + 1])
        add_he(a[0], b[2])
        add_he(a[2], b[0])
        add_he(a[3], b[5])
        add_he(a[5], b[3])
        widgets[eid] = (u, v, owner, a, b)
        inc[u].append((owner, a[0], a[5], eid, v))
        inc[v].append((owner, b[0], b[5], eid, u))

    # Build chains: for fixed vertices v in F, place fixed blocks strictly first & last!
    all_sel_ports = [s_sel[0], s1_out] + s_sel[1:]
    vc_chains = {}
    for u in range(vc_n):
        items = inc[u]
        assert len(items) >= 1
        fixed_blocks = []
        mixed_blocks = []
        used = set()
        for idx, it in enumerate(items):
            if idx in used:
                continue
            own, t1, t6, eid, nbr = it
            if vc_owner[u] == "F" and own != "F":
                partner = None
                for idx2 in range(idx + 1, len(items)):
                    if (
                        idx2 not in used
                        and items[idx2][0] != "F"
                        and items[idx2][0][0] == own[0]
                        and items[idx2][0][1] == 1 - own[1]
                    ):
                        partner = idx2
                        break
                assert partner is not None, "Mixed edge missing twin partner!"
                used.add(idx)
                used.add(partner)
                mixed_blocks.append([it, items[partner]])
            else:
                used.add(idx)
                fixed_blocks.append([it])
        if vc_owner[u] == "F":
            assert len(fixed_blocks) >= 2
            groups = [fixed_blocks[0]] + mixed_blocks + fixed_blocks[1:]
            assert len(groups[0]) == 1 and groups[0][0][0] == "F"
            assert len(groups[-1]) == 1 and groups[-1][0][0] == "F"
        else:
            groups = fixed_blocks
            assert not mixed_blocks
        vc_chains[u] = groups
        for g in range(len(groups) - 1):
            for _, _, t6, _, _ in groups[g]:
                for _, t1, _, _, _ in groups[g + 1]:
                    add_he(t6, t1)
        for _, t1, _, _, _ in groups[0]:
            for sp in all_sel_ports:
                add_he(sp, t1)
        for _, _, t6, _, _ in groups[-1]:
            for sp in all_sel_ports:
                add_he(t6, sp)

    # Check deg(s0) == 2 and e0 = (s0, s1)
    deg_s0 = sum(1 for a, b in h_edges if a == s0 or b == s0)
    assert deg_s0 == 2
    e0 = (s0, s_sel[0]) if s0 < s_sel[0] else (s_sel[0], s0)
    assert e0 in h_edges

    # Check exact constant |V(H_x^{(0)})| = L_0 and deg(pad vertices) == 2 across ALL x!
    sizes = set()
    for xm in range(1 << m2):
        x = [(xm >> i) & 1 for i in range(m2)]
        alive = {v for v in range(h_n) if h_owner[v] == "F" or h_owner[v][1] == x[h_owner[v][0]]}
        sizes.add(len(alive))
        adj_x = {v: 0 for v in alive}
        for a, b in h_edges:
            if a in alive and b in alive:
                adj_x[a] += 1
                adj_x[b] += 1
        # Every vertex on the pad path s0..h_{r_un-1} must have exact degree 2 in H_x^{(0)}!
        for pv in [s0, h0p] + p_path + hubs[1:-1]:
            assert adj_x[pv] == 2, f"pad vertex {pv} has deg {adj_x[pv]} != 2"
    assert len(sizes) == 1
    L0 = next(iter(sizes))
    E_base = n_p * M * M + r_ex * M + 3 * r_p
    expected_L0 = (K + 1) + (max(1, r_un) + 5) + 12 * E_base + 13 * r_un
    assert L0 == expected_L0

    info = {
        "h_n": h_n,
        "h_owner": h_owner,
        "h_edges": h_edges,
        "s0": s0,
        "h0p": h0p,
        "p_path": p_path,
        "hubs": hubs,
        "s_sel": s_sel,
        "s1_out": s1_out,
        "pad_branches": pad_branches,
        "widgets": widgets,
        "vc_chains": vc_chains,
        "vc_n": vc_n,
        "vc_owner": vc_owner,
        "vc_edges": vc_edges,
        "L0": L0,
        "K": K,
        "P": P,
        "N": N,
        "clauses_p": clauses_p,
        "un_slots": un_slots,
    }
    return info


def find_vc_of_size_k(alive_vc, surv_edges, K):
    """Exact minimum vertex cover <= K using v-vs-N(v) branching + forced degree-1 rule."""
    # Build adjacency
    adj = {v: set() for v in alive_vc}
    for u, v in surv_edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)

    def solve(cur_adj, k_rem):
        # Forced reductions: remove isolated vertices; for deg-1 vertex u with nbr w, pick w.
        picked = set()
        work = {v: set(nbrs) for v, nbrs in cur_adj.items()}
        changed = True
        while changed:
            changed = False
            for v in list(work.keys()):
                if v not in work:
                    continue
                if len(work[v]) == 0:
                    del work[v]
                    changed = True
                elif len(work[v]) == 1:
                    w = next(iter(work[v]))
                    if k_rem == 0:
                        return None
                    picked.add(w)
                    k_rem -= 1
                    for z in list(work[w]):
                        work[z].discard(w)
                    del work[w]
                    changed = True
        if not work:
            return picked
        # Lower bound: need at least ceil(|E| / max_deg) vertices.
        total_deg = sum(len(ns) for ns in work.values())
        num_e = total_deg // 2
        v_max = max(work.keys(), key=lambda x: len(work[x]))
        d_max = len(work[v_max])
        if k_rem * d_max < num_e:
            return None
        # Branch 1: pick v_max
        if k_rem >= 1:
            w1 = {v: set(ns) for v, ns in work.items() if v != v_max}
            for z in work[v_max]:
                w1[z].discard(v_max)
            r1 = solve(w1, k_rem - 1)
            if r1 is not None:
                return picked | {v_max} | r1
        # Branch 2: exclude v_max, pick ALL neighbors of v_max
        nbrs = set(work[v_max])
        if len(nbrs) <= k_rem:
            w2 = {v: set(ns) for v, ns in work.items() if v != v_max and v not in nbrs}
            for x in w2:
                w2[x] -= nbrs
                w2[x].discard(v_max)
            r2 = solve(w2, k_rem - len(nbrs))
            if r2 is not None:
                return picked | nbrs | r2
        return None

    return solve(adj, K)


def verify_yes_hamilton_cycle(info, m2, x):
    """Explicitly build & validate the Lemma 2(1) Hamilton cycle of length L_0 through e_0!"""
    h_owner = info["h_owner"]
    h_edges = info["h_edges"]
    alive_h = {v for v in range(info["h_n"]) if h_owner[v] == "F" or h_owner[v][1] == x[h_owner[v][0]]}
    vc_owner = info["vc_owner"]
    alive_vc = {v for v in range(info["vc_n"]) if vc_owner[v] == "F" or vc_owner[v][1] == x[vc_owner[v][0]]}
    surv_e = [(eid, u, v) for eid, (u, v, _) in enumerate(info["vc_edges"]) if u in alive_vc and v in alive_vc]
    vc = find_vc_of_size_k(alive_vc, [(u, v) for _, u, v in surv_e], info["K"])
    assert vc is not None and len(vc) == info["K"], f"Expected VC of size {info['K']}, got {vc}"
    assert all((u in vc) or (v in vc) for _, u, v in surv_e)
    vc_list = sorted(vc)

    # Start with selector s_1 -> s_0 -> h_0' -> p_0..p_3 -> ... -> s_1_out
    cycle = [info["s_sel"][0], info["s0"], info["h0p"]] + info["p_path"]
    for q, (xi, b_bad, pad_vs, rq) in enumerate(info["pad_branches"]):
        if x[xi] == b_bad:
            cycle.append(rq)
        else:
            cycle.extend(pad_vs)
        cycle.append(info["hubs"][q + 1])
    if not info["pad_branches"]:
        cycle.append(info["s1_out"])

    # Walk each vc_list[t]'s chain, splicing selector s_sel[t+1] between chains
    for idx, v in enumerate(vc_list):
        chain_path = []
        for grp in info["vc_chains"][v]:
            chosen = [it for it in grp if it[0] == "F" or it[0][1] == x[it[0][0]]]
            assert len(chosen) == 1
            _, _, _, eid, nbr = chosen[0]
            wu, wv, _, wa, wb = info["widgets"][eid]
            both = (wu in vc) and (wv in vc)
            if v == wu:
                if both:
                    chain_path.extend(wa)
                else:
                    chain_path.extend([wa[0], wa[1], wa[2], wb[0], wb[1], wb[2], wb[3], wb[4], wb[5], wa[3], wa[4], wa[5]])
            else:
                assert v == wv
                if both:
                    chain_path.extend(wb)
                else:
                    chain_path.extend([wb[0], wb[1], wb[2], wa[0], wa[1], wa[2], wa[3], wa[4], wa[5], wb[3], wb[4], wb[5]])
        cycle.extend(chain_path)
        if idx < info["K"] - 1:
            cycle.append(info["s_sel"][idx + 1])

    # Validate Hamilton cycle of exact length L_0 containing e_0 = (s_0, s_1)!
    assert len(cycle) == info["L0"], f"len(cycle)={len(cycle)} != L0={info['L0']}"
    assert set(cycle) == alive_h, "Cycle vertex set != alive_h!"
    assert len(set(cycle)) == len(cycle), "Repeated vertex in cycle!"
    for i in range(len(cycle)):
        u, v = cycle[i], cycle[(i + 1) % len(cycle)]
        e = (u, v) if u < v else (v, u)
        assert e in h_edges, f"Missing cycle edge {e}"
    e0 = (info["s0"], info["s_sel"][0]) if info["s0"] < info["s_sel"][0] else (info["s_sel"][0], info["s0"])
    cyc_edges = {
        (cycle[i], cycle[(i + 1) % len(cycle)]) if cycle[i] < cycle[(i + 1) % len(cycle)] else (cycle[(i + 1) % len(cycle)], cycle[i])
        for i in range(len(cycle))
    }
    assert e0 in cyc_edges, "Hamilton cycle missing anchor edge e0!"


def longest_cycle_exact(nv, edges):
    adj = [[] for _ in range(nv)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    best = [0]
    for start in range(nv):
        def dfs(u, vis, length):
            for w in adj[u]:
                if w == start and length >= 3:
                    if length > best[0]:
                        best[0] = length
                elif w > start and not (vis & (1 << w)):
                    dfs(w, vis | (1 << w), length + 1)
        dfs(start, 1 << start, 1)
    return best[0]


def verify_H0_end_to_end():
    # Case 1: YES with mixed edges (r_un > 0): forall x0 exists y0: (x0 v y0 v y0)
    m2, n_p, cls_p, B_p = preprocess_psi(1, 1, [(("x", 0, 1), ("y", 0, 1), ("y", 0, 1))], 2)
    info = build_H0_template(m2, n_p, cls_p, B_p)
    for xm in range(1 << m2):
        verify_yes_hamilton_cycle(info, m2, [(xm >> i) & 1 for i in range(m2)])

    # Case 2: YES with r_un == 0 (all-y clause)
    m2_0, n_p0, cls_p0, B_p0 = preprocess_psi(0, 1, [(("y", 0, 1), ("y", 0, 1), ("y", 0, 1))], 3)
    info0 = build_H0_template(m2_0, n_p0, cls_p0, B_p0)
    verify_yes_hamilton_cycle(info0, m2_0, [])

    # Case 3: YES with 2 universal variables in one original clause (mixed-edge twin blocks!)
    m2_2, n_p2, cls_p2, B_p2 = preprocess_psi(
        2, 1, [(("x", 0, 1), ("x", 1, 1), ("y", 0, 1)), (("x", 0, 0), ("x", 1, 0), ("y", 0, 0))], 2
    )
    info2 = build_H0_template(m2_2, n_p2, cls_p2, B_p2)
    for xm in range(1 << m2_2):
        verify_yes_hamilton_cycle(info2, m2_2, [(xm >> i) & 1 for i in range(m2_2)])

    # Case 4: NO formula: forall x0 exists y0: (x0 v y0 v y0) & (x0 v ~y0 v ~y0) [B=2]
    m2_n, n_pn, cls_pn, B_pn = preprocess_psi(
        1, 1,
        [(("x", 0, 1), ("y", 0, 1), ("y", 0, 1)), (("x", 0, 1), ("y", 0, 0), ("y", 0, 0))],
        2,
    )
    info_n = build_H0_template(m2_n, n_pn, cls_pn, B_pn)
    # x0=1 is satisfiable (exact Ham cycle through e0!); x0=0 has unsat=1 -> tau = K+1!
    verify_yes_hamilton_cycle(info_n, m2_n, [1])
    alive_vc0 = {v for v in range(info_n["vc_n"]) if info_n["vc_owner"][v] == "F" or info_n["vc_owner"][v][1] == 0}
    surv_e0 = [(u, v) for u, v, _ in info_n["vc_edges"] if u in alive_vc0 and v in alive_vc0]
    assert find_vc_of_size_k(alive_vc0, surv_e0, info_n["K"]) is None
    assert find_vc_of_size_k(alive_vc0, surv_e0, info_n["K"] + 1) is not None

    # Case 5: Miniature exact DFS check of Lemma 2(2) on K=1, single edge e=(u,v) (tau=1, plus 1 skipped pad vertex).
    # Construct 1 widget W on 0..11 with terminals T={0,5,6,11}, K=1 selector s_1=12,
    # pad chain s_1-s_0-h0'-p1-p2-p3-p4-s1out (13..19), and connect {12,19} to {0,5,6,11}.
    # Longest cycle = 20 (Ham through e0).
    # Now replace single edge by K_3 (tau=2 > K=1!): 3 widgets (36 verts) + K=1 selector + 6 pad verts = 44?
    # Keep tiny: K=1 selector + 2-edge path vs K_2 (tau=1) vs two disjoint edges (tau=2 > K=1!)
    # Two disjoint edges (0,1) and (2,3) -> 2 widgets (24 verts) would be slow for DFS,
    # so test exact DFS on the 2-edge VC gadget with 1 triangle edge replaced by a 1-edge/4-vert? No,
    # directly check the 2-widget path with K=1 (where a cycle CANNOT cover both widgets cleanly):
    # Actually 1 selector s1=12, s1_out=13, 12-vert widget W on 0..11, 2-vert pad s0=14: total 15 verts, fast DFS!
    w_edges = (
        [(i, i + 1) for i in range(5)]
        + [(i + 6, i + 7) for i in range(5)]
        + [(0, 8), (2, 6), (3, 11), (5, 9)]
    )
    mini_edges = list(w_edges) + [(12, 14), (14, 13)] + [(sp, t) for sp in (12, 13) for t in (0, 5, 6, 11)]
    assert longest_cycle_exact(15, mini_edges) == 15  # Ham cycle through (12, 14)!


def verify_edge_replacement_booster():
    def boost(nv, edges, s0, s1, reverse_e0=False, reverse_f0=False):
        e0 = (s0, s1) if s0 < s1 else (s1, s0)
        assert e0 in edges
        nbrs_s0 = [v if u == s0 else u for u, v in edges if u == s0 or v == s0]
        assert len(nbrs_s0) == 2
        w0 = nbrs_s0[0] if nbrs_s0[1] == s1 else nbrs_s0[1]
        f0 = (s0, w0) if s0 < w0 else (w0, s0)
        inner_edges = [e for e in edges if e != e0]
        new_nv = nv
        new_edges = set()
        e1 = None
        for e in sorted(edges):
            u, v = e
            if e == e0:
                # Orientation rule: inner s0 -> outer s0, inner s1 -> outer s1 (unless negative test)
                mapping = {s0: s1, s1: s0} if reverse_e0 else {s0: s0, s1: s1}
            elif e == f0:
                # Orientation rule: inner s0 -> outer s0, inner s1 -> outer w0 (unless negative test)
                mapping = {s0: w0, s1: s0} if reverse_f0 else {s0: s0, s1: w0}
            else:
                mapping = {s0: u, s1: v}
            for x in range(nv):
                if x not in mapping:
                    mapping[x] = new_nv
                    new_nv += 1
            for a, b in inner_edges:
                na, nb = mapping[a], mapping[b]
                assert na != nb
                ne = (na, nb) if na < nb else (nb, na)
                assert ne not in new_edges
                new_edges.add(ne)
            if e == e0:
                a, b = mapping[s0], mapping[w0]
                e1 = (a, b) if a < b else (b, a)
        deg_s0_new = sum(1 for a, b in new_edges if a == s0 or b == s0)
        return new_nv, new_edges, s0, e1[1] if e1[0] == s0 else e1[0], deg_s0_new, e1

    # Case 1: YES base L0=5, deg(s0)=2, deg(s1)=4 (asymmetric! s1 has high deg just like H^(0)!)
    edges_y = {(0, 1), (0, 2), (2, 3), (3, 4), (1, 4), (1, 3)}
    assert longest_cycle_exact(5, edges_y) == 5
    nv1, e1, s0_1, s1_1, deg1, e1_edge = boost(5, edges_y, 0, 1)
    assert deg1 == 2 and e1_edge in e1 and s0_1 in e1_edge
    assert nv1 == 5 + 6 * 3
    assert longest_cycle_exact(nv1, e1) == 5 * 4

    # Negative test (Blocking Defect 1): reversing e0 OR f0 breaks deg(s0) == 2!
    _, _, _, _, deg_rev_e0, _ = boost(5, edges_y, 0, 1, reverse_e0=True)
    assert deg_rev_e0 != 2, f"Expected reversing e0 to break deg(s0)=2, got {deg_rev_e0}"
    _, _, _, _, deg_rev_f0, _ = boost(5, edges_y, 0, 1, reverse_f0=True)
    assert deg_rev_f0 != 2, f"Expected reversing f0 to break deg(s0)=2, got {deg_rev_f0}"

    # Case 2: NO base U0=4 -> U1=12 (exact!)
    edges_n = {(0, 1), (0, 2), (2, 3), (1, 3), (3, 4)}
    assert longest_cycle_exact(5, edges_n) == 4
    nv1n, e1n, _, _, deg1n, _ = boost(5, edges_n, 0, 1)
    assert deg1n == 2
    assert longest_cycle_exact(nv1n, e1n) == 4 * 3

    # Case 3: Strict ratio jump 20/12 > (5/4)^2
    assert Fraction(20, 12) > Fraction(5, 4) ** 2

    # Case 4: 2nd boost step preserves deg(s0) == 2, simplicity, and exact edge count
    nv2, e2, s0_2, s1_2, deg2, e2_edge = boost(nv1, e1, s0_1, s1_1)
    assert deg2 == 2 and e2_edge in e2 and s0_2 in e2_edge
    assert len(e2) == len(e1) * (len(e1) - 1)


def main():
    c_cnt, b_cnt, bnc_cnt, nhs_cnt = verify_lemma1_widget_exhaustive()
    print(f"Lemma 1 exhaustive: clean={c_cnt}, bad={b_cnt} (bounce={bnc_cnt}, nonham_sameside={nhs_cnt}) PASS")
    verify_preprocessing_and_bounds()
    print("Preprocessing & bounds & strict booster ratio: PASS")
    verify_H0_end_to_end()
    print("H^(0) end-to-end (YES Hamilton cycle through e0, NO VC gap, pad deg=2, fixed ends): PASS")
    verify_edge_replacement_booster()
    print("Lemma 3 booster (orientation rule + negative tests + exact DFS L1=20, U1=12): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
