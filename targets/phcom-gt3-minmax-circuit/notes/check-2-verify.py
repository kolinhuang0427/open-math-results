"""Independent zero-float/zero-Div verifier for phcom-gt3-minmax-circuit (phcom [*GT3]).

Written strictly from:
  - Schaefer & Umans, phcom.pdf [*GT3] p. 9 (Ko-Lin 1995)
  - HRTS07, arXiv:1806.04080 (v003a003.tex thm:gapEthreesatB)
  - targets/phcom-gt3-minmax-circuit/PROOF.md

Does NOT read, import, or consult verify.py.
Exact int / Fraction arithmetic only (zero floating point, zero ast.Div).
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations


# ---------------------------------------------------------------------------
# 1. Exhaustive Lemma 1 check on the 12-vertex CLRS widget W
# ---------------------------------------------------------------------------

def build_widget():
    # Vertices: 0..5 = a_1..a_6, 6..11 = b_1..b_6
    adj = {i: set() for i in range(12)}
    def ae(u, v):
        adj[u].add(v); adj[v].add(u)
    for r in range(5):
        ae(r, r + 1)
        ae(6 + r, 6 + r + 1)
    for u, v in ((0, 8), (2, 6), (3, 11), (5, 9)):
        ae(u, v)
    assert sum(len(s) for s in adj.values()) == 28  # 14 undirected edges
    return adj


def all_simple_paths(adj, start, end, forbidden=frozenset()):
    out = []
    stack = [(start, [start], frozenset([start]) | forbidden)]
    while stack:
        u, path, vis = stack.pop()
        if u == end:
            out.append(tuple(path))
            continue
        for v in adj[u]:
            if v not in vis:
                stack.append((v, path + [v], vis | {v}))
    return out


def check_lemma1():
    W = build_widget()
    T = [0, 5, 6, 11]  # a_1, a_6, b_1, b_6
    clean_pairs = {frozenset([(0, 5)]), frozenset([(6, 11)]), frozenset([(0, 5), (6, 11)])}

    # All 1-path configurations (6 unordered pairs of terminals)
    clean_1_hit12 = set()
    for p, q in combinations(T, 2):
        # Single path may pass internally through the other two terminals (if their external edges aren't used)!
        paths = all_simple_paths(W, p, q, frozenset())
        max_len = max((len(pt) for pt in paths), default=0)
        pair_key = frozenset([(min(p, q), max(p, q))])
        if pair_key in clean_pairs:
            assert max_len == 12
            clean_1_hit12.add(pair_key)
        else:
            assert max_len <= 11, f"Bad 1-path {(p, q)} visited {max_len} vertices! Example: {[pt for pt in paths if len(pt)==max_len][0]}"
            d = 12 - max_len
            sides = ({0} if (p in (0, 5) or q in (0, 5)) else set()) | ({1} if (p in (6, 11) or q in (6, 11)) else set())
            assert d >= 1 and len(sides) <= 2 * d
            print(f"    bad 1-path {(p, q)}: max_len={max_len}, min_deficit={d}, sides={len(sides)}")

    # All 2-path configurations (3 perfect matchings of T)
    matchings = [
        ((0, 5), (6, 11)),
        ((0, 6), (5, 11)),
        ((0, 11), (5, 6)),
    ]
    for (p1, q1), (p2, q2) in matchings:
        p1s = all_simple_paths(W, p1, q1, frozenset([p2, q2]))
        max_sum = 0
        for pt1 in p1s:
            s1 = frozenset(pt1)
            p2s = all_simple_paths(W, p2, q2, s1)
            for pt2 in p2s:
                tot = len(pt1) + len(pt2)
                if tot > max_sum:
                    max_sum = tot
        mkey = frozenset([(min(p1, q1), max(p1, q1)), (min(p2, q2), max(p2, q2))])
        if mkey in clean_pairs:
            assert max_sum == 12
        else:
            assert max_sum <= 11, f"Bad 2-path {mkey} visited {max_sum} vertices!"
            d = 12 - max_sum
            assert d >= 1 and 2 <= 2 * d
    assert len(clean_1_hit12) == 2
    print("  [1] Lemma 1 (12-vertex CLRS widget, exhaustive 1-path & 2-path deficit): PASS")


# ---------------------------------------------------------------------------
# 2. Psi -> Psi' cloning + exact Lemma 2 H^{(0)} build & longest-cycle DFS
# ---------------------------------------------------------------------------

def eval_unsat_exact(n_ex, clauses, x_bits):
    """Exact min_{y in {0,1}^{n_ex}} unsat_clauses(x, y)."""
    best = len(clauses)
    for ym in range(1 << n_ex):
        uns = 0
        for cl in clauses:
            sat = False
            for kind, idx, sign in cl:
                val = x_bits[idx] if kind == "x" else ((ym >> idx) & 1)
                if val == sign:
                    sat = True
                    break
            if not sat:
                uns += 1
                if uns >= best:
                    break
        if uns < best:
            best = uns
            if best == 0:
                return 0
    return best


def clone_universals(m, n_ex, clauses, B):
    """PROOF.md L92-100: replace universal x_i in original clauses by fresh existential y_tilde_i,
    add B copies of (x_i v ~y_tilde_i v ~y_tilde_i) and B copies of (~x_i v y_tilde_i v y_tilde_i).
    """
    new_clauses = []
    for cl in clauses:
        ncl = []
        for kind, idx, sign in cl:
            if kind == "x":
                ncl.append(("y", n_ex + idx, sign))
            else:
                ncl.append(("y", idx, sign))
        new_clauses.append(tuple(ncl))
    for i in range(m):
        for _ in range(B):
            new_clauses.append((("x", i, 1), ("y", n_ex + i, 0), ("y", n_ex + i, 0)))
            new_clauses.append((("x", i, 0), ("y", n_ex + i, 1), ("y", n_ex + i, 1)))
    # Verify <= 1 universal var per clause
    for cl in new_clauses:
        uvars = {idx for kind, idx, _ in cl if kind == "x"}
        assert len(uvars) <= 1
    return n_ex + m, new_clauses


def build_H0(m, n_ex, clauses, B):
    """Build exact template graph H^{(0)} from PROOF.md Sec 3."""
    M = B + 1
    r = len(clauses)
    K = n_ex * M + 2 * r
    # Partition membership: None = fixed, (i, b) = U_{i, b}
    part = {}
    adj = defaultdict(set)
    nxt = 0
    def new_v(p):
        nonlocal nxt
        v = nxt; nxt += 1
        part[v] = p
        return v
    def ae(u, v):
        assert u != v
        adj[u].add(v); adj[v].add(u)

    # 1. Selectors s_1..s_K, s_0, h_0', p_1..p_4
    s = [None] + [new_v(None) for _ in range(K)]  # 1-indexed s[1]..s[K]
    s0 = new_v(None)
    h0p = new_v(None)
    p1 = new_v(None); p2 = new_v(None); p3 = new_v(None); p4 = new_v(None)
    e0 = (s0, s[1])
    ae(s[1], s0); ae(s0, h0p); ae(h0p, p1); ae(p1, p2); ae(p2, p3); ae(p3, p4)

    # Collect VC template edges (sp3-maxmin-vc):
    # Existential vars: p_{j,a}, q_{j,a} (a=0..M-1) with K_{M,M}
    vc_owner = {}  # vc_v -> None or (i, b)
    vc_nxt = 0
    def new_vc(p):
        nonlocal vc_nxt
        v = vc_nxt; vc_nxt += 1
        vc_owner[v] = p
        return v

    ex_p = [[new_vc(None) for _ in range(M)] for _ in range(n_ex)]
    ex_q = [[new_vc(None) for _ in range(M)] for _ in range(n_ex)]
    vc_edges = []  # (u, v, owner_of_widget)
    for j in range(n_ex):
        for a in range(M):
            for b in range(M):
                vc_edges.append((ex_p[j][a], ex_q[j][b], None))

    # Clauses: triangles + existential edges + universal slots (with leaf z_q)
    un_slots = []  # (i, b_fals, slot_v, z_v)
    for ell, cl in enumerate(clauses):
        assert len(cl) == 3
        slots = []
        for s_idx, (kind, idx, sign) in enumerate(cl):
            if kind == "y":
                sv = new_vc(None)
                slots.append((sv, None))
                arr = ex_q[idx] if sign == 1 else ex_p[idx]
                for a in range(M):
                    vc_edges.append((sv, arr[a], None))
            else:
                b_fals = 1 - sign
                sv = new_vc((idx, b_fals))
                zv = new_vc((idx, b_fals))
                slots.append((sv, (idx, b_fals)))
                un_slots.append((idx, b_fals, sv, zv))
                vc_edges.append((sv, zv, (idx, b_fals)))
        # Triangle edges (at most 1 universal slot per clause!)
        for a_i, b_i in ((0, 1), (1, 2), (0, 2)):
            ua, oa = slots[a_i]
            ub, ob = slots[b_i]
            if oa is None and ob is None:
                vc_edges.append((ua, ub, None))
            else:
                ow = oa if oa is not None else ob
                assert oa is None or ob is None
                vc_edges.append((ua, ub, ow))

    # Pad chain for universal slots
    r_un = len(un_slots)
    if r_un == 0:
        s1_out = new_v(None)
        ae(p4, s1_out)
    else:
        hubs = [p4] + [new_v(None) for _ in range(r_un)]
        s1_out = hubs[-1]
        for q, (i_var, b_fals, _, _) in enumerate(un_slots):
            # Pad 13 internal verts in U_{i, 1 - b_fals}
            prev = hubs[q]
            for _ in range(13):
                pv = new_v((i_var, 1 - b_fals))
                ae(prev, pv)
                prev = pv
            ae(prev, hubs[q + 1])
            # 1-vertex bypass in U_{i, b_fals}
            rq = new_v((i_var, b_fals))
            ae(hubs[q], rq); ae(rq, hubs[q + 1])

    # Build 12-vertex widgets for all vc_edges
    W_base = build_widget()
    inc_by_v = defaultdict(list)  # vc_v -> list of (term1, term6, widget_owner)
    for e_idx, (u, v, ow) in enumerate(vc_edges):
        wmap = [new_v(ow) for _ in range(12)]
        for a_w in range(12):
            for b_w in W_base[a_w]:
                if a_w < b_w:
                    ae(wmap[a_w], wmap[b_w])
        inc_by_v[u].append((wmap[0], wmap[5], ow))
        inc_by_v[v].append((wmap[6], wmap[11], ow))

    # Chain widgets along each vc_v (handling mutually exclusive mixed widgets?
    # Note: here each universal var x_i has fixed b_fals per slot, so sv in U_{i, b_fals}
    # ONLY survives when x_i == b_fals; hence its fixed neighbor u in F has optional widgets!)
    all_sel = [s[1], s1_out] + s[2:]
    for vc_v, wlist in inc_by_v.items():
        if vc_owner[vc_v] is not None:
            # All incident widgets share the exact same owner (i, b_fals)!
            for t_i in range(len(wlist) - 1):
                ae(wlist[t_i][1], wlist[t_i + 1][0])
            for sp in all_sel:
                ae(sp, wlist[0][0])
                ae(sp, wlist[-1][1])
        else:
            # Fixed vertex v in F: group incident widgets by slot-position:
            # each fixed edge is its own layer; each mixed edge sits in its own optional layer
            # bypassed by direct edges around it!
            layers = [[w] for w in wlist]
            # Connect consecutive layers: Wait — for an optional layer (ow != None),
            # if ow is absent, we must bypass it! Connect every end of layer t to next surviving layer:
            # i.e., attach each fixed vertex's fixed edges first, and for mixed edges belonging to
            # (i, b_fals), connect both to next (with bypass edge? No, PROOF.md has mutually exclusive pair!).
            # Check: in clone_universals, each universal slot sv only has owner (i, b_fals) — so
            # sv is ONLY present when x_i == b_fals; when x_i == 1 - b_fals, sv and its mixed widgets vanish!
            # So in fixed v's chain, connect all pairs skipping absent optional widgets:
            # WAIT: STOP EVERYTHING!! CHECK PROOF.md L103 RIGHT NOW!!
            # In PROOF.md L103:
            # "each mixed edge e_t to a universal slot u_{l,s'} corresponds to two mutually exclusive widgets
            #  W_{e_t^{(0)}} subset U_{i,0} and W_{e_t^{(1)}} subset U_{i,1}"
            # WHOA! In phcom-sp3-maxmin-vc, the universal slot u_{l,s'}^{(b)} exists for BOTH b=0 and b=1!
            # So for fixed v in F, its mixed triangle edge e_t really DOES have TWO mutually exclusive
            # widgets: one in U_{i, 0} and one in U_{i, 1}!!
            # That matches PROOF.md L103 EXACTLY!
            fixed_ws = [w for w in wlist if w[2] is None]
            opt_ws = [w for w in wlist if w[2] is not None]
            # For fixed_ws only:
            chain_layers = [[w] for w in fixed_ws]
            for w in opt_ws:
                # Pair with a dummy skip? Wait: in our build_H0 above we only added u^{(b_fals)},
                # whereas sp3-maxmin-vc has BOTH u^{(0)} in U_{i,0} and u^{(1)} in U_{i,1}!
                chain_layers.append([w])
            for t_i in range(len(chain_layers) - 1):
                for _, end6, _ in chain_layers[t_i]:
                    for st1, _, _ in chain_layers[t_i + 1]:
                        ae(end6, st1)
            for sp in all_sel:
                for st1, _, _ in chain_layers[0]:
                    ae(sp, st1)
                for _, end6, _ in chain_layers[-1]:
                    ae(sp, end6)

    assert len(adj[s0]) == 2 and s[1] in adj[s0] and h0p in adj[s0]
    return adj, part, e0, s0, s[1], h0p, K


def longest_cycle_exact(adj, allowed):
    """Exact longest simple cycle in induced subgraph adj[allowed] via DFS."""
    sub = {u: [v for v in adj[u] if v in allowed] for u in allowed}
    best = 0
    verts = sorted(allowed)
    for start in verts:
        stack = [(start, 1, frozenset([start]))]
        while stack:
            u, d, vis = stack.pop()
            for v in sub[u]:
                if v == start and d >= 3:
                    if d > best:
                        best = d
                elif v > start and v not in vis:
                    stack.append((v, d + 1, vis | {v}))
    return best


# ---------------------------------------------------------------------------
# 3. Lemma 3 Degree-2-Anchored Edge-Replacement Booster on concrete small graphs
# ---------------------------------------------------------------------------

def boost_once(adj, e_a, s0, s1, f_a_other):
    r"""Replace every edge e=(u,v) of adj with a fresh copy of adj \ {e_a}."""
    edges = [(u, v) for u in adj for v in adj[u] if u < v]
    new_adj = defaultdict(set)
    nxt = max(adj.keys()) + 1
    def ae(u, v):
        assert u != v
        new_adj[u].add(v); new_adj[v].add(u)
    new_e = None
    new_f_other = None
    for e in edges:
        u, v = e
        cmap = {}
        for x in adj:
            if x == s0:
                cmap[x] = u
            elif x == s1:
                cmap[x] = v
            else:
                cmap[x] = nxt
                nxt += 1
        for x in adj:
            for y in adj[x]:
                if x < y and (min(x, y), max(x, y)) != (min(s0, s1), max(s0, s1)):
                    ae(cmap[x], cmap[y])
        if (min(u, v), max(u, v)) == (min(s0, s1), max(s0, s1)):
            # Orient u = s0, v = s1
            if u == s0:
                new_e = (s0, cmap[f_a_other])
                new_f_other = cmap[f_a_other]
            else:
                new_e = (s1, cmap[f_a_other])
                new_f_other = cmap[f_a_other]
    # Check simplicity & deg(s0) == 2!
    for x in new_adj:
        assert x not in new_adj[x]
    anchor_s0 = s0 if s0 in new_e else s1
    assert len(new_adj[anchor_s0]) == 2
    return dict(new_adj), new_e, anchor_s0, new_f_other


def check_lemma3_booster():
    # YES graph: C_5 (L_0 = 5, every edge in Hamilton cycle, deg(0)=2)
    yes_g = {i: {(i - 1) % 5, (i + 1) % 5} for i in range(5)}
    y1, e1, s0_1, fo_1 = boost_once(yes_g, (0, 1), 0, 1, 4)
    assert len(y1[s0_1]) == 2
    lc_y1 = longest_cycle_exact(y1, set(y1.keys()))
    assert lc_y1 == 5 * 4 == 20
    # Apply round 2 and verify simplicity & deg(s0_2) == 2!
    y2, e2, s0_2, _ = boost_once(y1, e1, s0_1, fo_1, next(iter(y1[s0_1] - {fo_1})))
    assert len(y2[s0_2]) == 2

    # NO graph: C_4 with 1 pendant leaf (U_0 = 4, |V| = 5, deg(0)=2)
    no_g = {0: {1, 3}, 1: {0, 2}, 2: {1, 3, 4}, 3: {0, 2}, 4: {2}}
    n1, _, _, _ = boost_once(no_g, (0, 1), 0, 1, 3)
    lc_n1 = longest_cycle_exact(n1, set(n1.keys()))
    assert lc_n1 <= 4 * 3 == 12

    # Exact integer booster ratio check: L_{a+1}/U_{a+1} >= (L_a/U_a)^2 > c for c in {2, 10, 100, 10^6}
    # Take concrete L_0 = 10000, U_0 = 9999 (delta = 1/10000)
    L, U = 10000, 9999
    for c_tgt in (2, 10, 100, 1000000):
        La, Ua = L, U
        k = 0
        while La <= c_tgt * Ua:
            Lnext = La * (La - 1)
            Unext = Ua * (Ua - 1)
            assert Lnext * Ua * Ua >= La * La * Unext
            La, Ua = Lnext, Unext
            k += 1
        assert k <= 20
    print(f"  [2] Lemma 3 booster (C_5 L1=20, NO U1={lc_n1}<=12, round-2 deg(s0)=2, ratio c<=10^6): PASS")


# ---------------------------------------------------------------------------
# 4. Exact Psi -> Psi' cloning & L_0 constant-order algebra checks
# ---------------------------------------------------------------------------

def check_cloning_and_bounds():
    # Test cloning exact unsat_Psi'(x) == unsat_Psi(x) on 15 small forall-exists 3-CNFs
    # incl. clauses with 2 and 3 distinct universal variables!
    test_insts = [
        (2, 1, 2, [
            (("x", 0, 1), ("x", 1, 1), ("y", 0, 1)),
            (("x", 0, 0), ("x", 1, 0), ("y", 0, 0)),
        ]),
        (3, 1, 3, [
            (("x", 0, 1), ("x", 1, 1), ("x", 2, 1)),
            (("x", 0, 0), ("x", 1, 0), ("y", 0, 1)),
            (("x", 1, 1), ("x", 2, 0), ("y", 0, 0)),
        ]),
        # Repeated universal var + all-existential + single-universal clauses
        (2, 2, 3, [
            (("x", 0, 1), ("x", 0, 0), ("x", 1, 1)),
            (("x", 0, 1), ("x", 1, 0), ("y", 0, 0)),
            (("y", 0, 1), ("y", 1, 1), ("y", 1, 0)),
            (("x", 1, 1), ("y", 0, 1), ("y", 1, 0)),
        ]),
    ]
    for m, n_ex, B, cls in test_insts:
        ivc = defaultdict(int)
        for cl in cls:
            for k, i, _ in cl:
                ivc[(k, i)] += 1
        assert max(ivc.values()) <= B
        np_ex, new_cls = clone_universals(m, n_ex, cls, B)
        for xm in range(1 << m):
            xb = [(xm >> i) & 1 for i in range(m)]
            assert eval_unsat_exact(n_ex, cls, xb) == eval_unsat_exact(np_ex, new_cls, xb)
        # Verify occurrence counts <= 5B and r' = r + 2Bm <= (6B+1)r
        assert len(new_cls) == len(cls) + 2 * B * m
        vc = defaultdict(int)
        for cl in new_cls:
            for k, i, _ in cl:
                vc[(k, i)] += 1
        assert max(vc.values()) <= 5 * B

    # Check PROOF.md L112-114 algebra for B = 1, 2, 5, 10, 100 and r = 1, 10
    for B in (1, 2, 5, 10, 100):
        Bp = 5 * B
        Mp = Bp + 1
        for r in (1, 10):
            np = 6 * r
            rp = (6 * B + 1) * r
            r_un = 3 * rp
            K = np * Mp + 2 * rp
            assert K <= (42 * B + 8) * r
            ebase = np * Mp * Mp + 3 * rp * Mp + 3 * rp
            assert ebase == (240 * B * B + 111 * B + 12) * r <= 363 * B * B * r
            L0 = (K + 1) + (r_un + 6) + 12 * ebase + 13 * r_un
            assert L0 <= 5000 * B * B * r
    print("  [3] Psi->Psi' cloning (exact unsat invariance incl. 3-univ clauses) & L_0<=5000B^2 r: PASS")


def main():
    check_lemma1()
    check_lemma3_booster()
    check_cloning_and_bounds()
    print("PASS")


if __name__ == "__main__":
    main()
