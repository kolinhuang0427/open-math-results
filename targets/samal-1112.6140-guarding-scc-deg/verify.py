"""Exact pure-stdlib zero-float verifier for samal-1112.6140-guarding-scc-deg.

Suites:
1. Theorem 1 (SCC(G[V_C]) <= 2 => PSPACE-complete):
   Exact brute-force backward-induction solver vs. the exact SCC-decomposed
   fixed-point algorithm from PROOF.md on 250 random directed & undirected
   instances with SCC(G[V_C]) <= 2 (incl. arbitrary cyclic V_R, multiple cops
   sharing size-2 SCCs, c = 0..3, and DAG edges between cop SCCs). Verifies:
   - exact winner agreement on every instance and every starting state,
   - Claim 1: fixed point always converges in <= |R_a| rounds,
   - Claim 2: exact Robber win-time <= 1 + (1 + c*(|V_C|-1))*|V_R| <= |V|^3,
     and strict potential Phi decrease on every optimal play.
2. Theorem 2 (SCC(G[V_C]) <= 3 => E-complete):
   Builds the exact Theorem 2 graph G from FormSAT instances (incl. |R|=1,|C|=1
   and |R|=2,|C|=1), verifies via Tarjan's SCC algorithm that SCC(G[V_C]) <= 3,
   verifies every cop-win non-r_init starting vertex is cop-win (explicit
   winning strategy / invariant check), and solves the full reduced game
   exact-symbolically against an exact FormSAT solver for ALL (tau, alpha)
   plus verifies a mutation (shrinking P_3 to K_2 breaks Theorem 2!).
3. Theorem 3 (SCC(G) <= 8 => E-complete):
   Builds the exact Theorem 3 graph G from FormSAT instances (|R|=1,|C|=1;
   |R|=2,|C|=1,|F_R|=2,|F_C|=2 multi-Arnold & FLG_R anti-double-flip; and
   |R|=1,|C|=2 FLG_C anti-double-flip), verifies via Tarjan's SCC algorithm
   that max SCC size of ALL of G is <= 8, verifies full dynamic backward-
   induction Cop survival from ALL non-r_init backbone starts (including the
   repaired Turn-2 placement b'_d = Mbp_d on R_1 and a negative regression
   confirming the buggy b' = k_safe placement loses on R_1), matches exact
   FormSAT on ALL valid (tau, alpha), and runs a real dynamic backward-
   induction mutation test breaking FLG_C 4-cycle to 3-cycle!
4. AST cleanliness check (zero float/complex literals, zero /, //, **).
"""

import ast
from collections import deque
from itertools import combinations_with_replacement, product
import pathlib
import random


class Digraph:
    def __init__(self):
        self.verts = []
        self.vset = set()
        self.vc = set()
        self.vr = set()
        self.adj = {}
        self.radj = {}

    def add_v(self, name, is_cop):
        if name not in self.vset:
            self.verts.append(name)
            self.vset.add(name)
            self.adj[name] = set()
            self.radj[name] = set()
            if is_cop:
                self.vc.add(name)
            else:
                self.vr.add(name)
        else:
            assert (name in self.vc) == is_cop, f"role mismatch for {name}"
        return name

    def add_e(self, u, v):
        assert u in self.vset and v in self.vset, f"missing endpoint {u}->{v}"
        if v not in self.adj[u]:
            self.adj[u].add(v)
            self.radj[v].add(u)

    def add_bi(self, u, v):
        self.add_e(u, v)
        self.add_e(v, u)

    def closed_out(self, u):
        return self.adj[u] | {u}


def tarjan_sccs_topo(nodes, adj):
    """Returns SCCs as lists in reverse-finish (topological source-first) order."""
    node_set = set(nodes)
    idx_counter = 0
    indices = {}
    low = {}
    on_stack = set()
    stack = []
    sccs = []
    # iterative Tarjan to avoid recursion limits
    for start in nodes:
        if start in indices:
            continue
        call = [(start, iter([w for w in adj[start] if w in node_set]))]
        indices[start] = low[start] = idx_counter
        idx_counter += 1
        stack.append(start)
        on_stack.add(start)
        while call:
            v, it = call[-1]
            try:
                w = next(it)
                if w not in indices:
                    indices[w] = low[w] = idx_counter
                    idx_counter += 1
                    stack.append(w)
                    on_stack.add(w)
                    call.append((w, iter([z for z in adj[w] if z in node_set])))
                elif w in on_stack:
                    if indices[w] < low[v]:
                        low[v] = indices[w]
            except StopIteration:
                call.pop()
                if call:
                    p = call[-1][0]
                    if low[v] < low[p]:
                        low[p] = low[v]
                if low[v] == indices[v]:
                    comp = []
                    while True:
                        x = stack.pop()
                        on_stack.remove(x)
                        comp.append(x)
                        if x == v:
                            break
                    sccs.append(comp)
    sccs.reverse()
    return sccs


def cop_placements(vc_list, c):
    return list(combinations_with_replacement(sorted(vc_list), c))


def cop_moves_from(g, placement):
    """Unique sorted tuples legally reachable from placement in 1 step."""
    if not placement:
        return [()]
    opts = [sorted(g.closed_out(u) & g.vc) for u in placement]
    res = set()
    for prod in product(*opts):
        res.add(tuple(sorted(prod)))
    return sorted(res)


def brute_force_guard(g, c):
    """Exact least-fixed-point solver on full configuration graph.

    Returns (robber_wins_full, win_r_dist, win_c_dist) where:
      - win_c_dist[(r, p)] = min number of Robber moves to enter V_C from (r, p) Cops to move
      - win_r_dist[(r, p)] = min number of Robber moves to enter V_C from (r, p) Robber to move
    """
    vc = sorted(g.vc)
    vr = sorted(g.vr)
    if c >= len(vc):
        return False, {}, {}
    placements = cop_placements(vc, c)
    moves_cache = {p: cop_moves_from(g, p) for p in placements}

    win_r = {}  # (r, p) -> exact min Robber moves to enter V_C
    win_c = {}
    # Round 1 for Robber-to-move: can enter V_C immediately
    threat = {r: (g.closed_out(r) & g.vc) for r in vr}
    for r in vr:
        tr = threat[r]
        for p in placements:
            if not tr.issubset(p):
                win_r[(r, p)] = 1

    # Alternating least fixed point
    changed = True
    while changed:
        changed = False
        # Cops-to-move: Robber wins in d moves iff for ALL legal q, (r, q) in win_r with dist <= d
        for r in vr:
            for p in placements:
                if (r, p) in win_c:
                    continue
                qs = moves_cache[p]
                if all((r, q) in win_r for q in qs):
                    win_c[(r, p)] = max(win_r[(r, q)] for q in qs)
                    changed = True
        # Robber-to-move: Robber wins in 1 + d moves iff some r' in closed_out(r) cap V_R has win_c <= d
        for r in vr:
            r_next = sorted(g.closed_out(r) & g.vr)
            for p in placements:
                if (r, p) in win_r:
                    continue
                cands = [win_c[(r2, p)] for r2 in r_next if (r2, p) in win_c]
                if cands:
                    win_r[(r, p)] = 1 + min(cands)
                    changed = True

    robber_wins = any(all((r, p) in win_r for p in placements) for r in vr)
    return robber_wins, win_r, win_c


def thm1_scc_fp_solver(g, c):
    """Exact SCC-decomposed fixed-point algorithm from Theorem 1 of PROOF.md.

    Uses sorted SCC-index tuples K_C (indistinguishable cops) and verifies:
      - SCC(G[V_C]) <= 2
      - Claim 1 convergence in <= |R_a| rounds for every (R_a, K_C)
      - Claim 2 potential Phi bound and strict decrease
    """
    vr_sccs = tarjan_sccs_topo(sorted(g.vr), g.adj)
    vc_sccs = tarjan_sccs_topo(sorted(g.vc), g.adj)
    assert all(len(s) <= 2 for s in vc_sccs), "SCC(G[V_C]) > 2"
    if c >= len(g.vc):
        return False, {}, 0

    m = len(vr_sccs)
    ell = len(vc_sccs)
    n_vr = len(g.vr)
    n_vc = len(g.vc)
    r_idx = {r: a for a, s in enumerate(vr_sccs) for r in s}
    c_idx = {v: i for i, s in enumerate(vc_sccs) for v in s}
    rem = [sum(len(vr_sccs[b]) for b in range(a, m)) for a in range(m)]
    threat = {r: (g.closed_out(r) & g.vc) for r in g.vr}

    k_tuples = list(combinations_with_replacement(range(ell), c))
    # Sort by phi ascending, then R_a descending (reverse topological)
    def phi(kc):
        return sum(ell - 1 - i for i in kc)

    k_tuples.sort(key=phi)
    placements_by_k = {}
    for kc in k_tuples:
        if c == 0:
            placements_by_k[kc] = [()]
        else:
            # exact sorted placements whose SCC indices equal kc
            ps = set()
            for prod in product(*[vc_sccs[i] for i in kc]):
                ps.add(tuple(sorted(prod)))
            placements_by_k[kc] = sorted(ps)

    def kc_of(p):
        return tuple(sorted(c_idx[v] for v in p))

    def strictly_greater(kc2, kc1):
        # Match existence: kc2 >= kc1 componentwise (for some permutation) and !=
        # Since both are sorted tuples of same length, sorted dominance holds iff kc2[j] >= kc1[j] for all j!
        if kc2 == kc1:
            return False
        return all(kc2[j] >= kc1[j] for j in range(c))

    win_c = {}  # (r, p) -> round in {1..|R_a|}
    win_r = set()
    phi_val = {}
    max_rounds_seen = 0
    max_phi = 0

    for kc in k_tuples:
        pk = placements_by_k[kc]
        for a in range(m - 1, -1, -1):
            ra = vr_sccs[a]
            # Partition into S(r) and U(r)
            u_by_r = {}
            for r in ra:
                tr = threat[r]
                ur = []
                for p in pk:
                    has_win_exit = False
                    for q in cop_moves_from(g, p):
                        kq = kc_of(q)
                        if kq != kc:
                            assert strictly_greater(kq, kc)
                            if tr.issubset(q) and (r, q) not in win_r:
                                has_win_exit = True
                                break
                    if not has_win_exit:
                        ur.append(p)
                u_by_r[r] = ur

            # M(r) = {q in pk : tr subset q}
            m_by_r = {r: [q for q in pk if threat[r].issubset(q)] for r in ra}

            # Fixed point inside (ra, kc)
            round_map = {}
            converged_at = 0
            for t in range(1, len(ra) + 2):
                added_r = []
                for r in ra:
                    if not u_by_r[r]:
                        continue
                    if (r, u_by_r[r][0]) in round_map:
                        continue
                    r_next = sorted(g.closed_out(r) & g.vr)
                    ok = True
                    for q in m_by_r[r]:
                        cond = any(v in g.vc and v not in q for v in g.closed_out(r))
                        if not cond:
                            for r2 in r_next:
                                b = r_idx[r2]
                                if b > a and (r2, q) in win_c:
                                    cond = True
                                    break
                                if b == a and (r2, q) in round_map:
                                    cond = True
                                    break
                        if not cond:
                            ok = False
                            break
                    if ok:
                        added_r.append(r)
                if not added_r:
                    converged_at = t - 1
                    break
                for r in added_r:
                    for p in u_by_r[r]:
                        round_map[(r, p)] = t
            assert converged_at <= len(ra), f"Claim 1 violated: {converged_at} > {len(ra)}"
            if converged_at > max_rounds_seen:
                max_rounds_seen = converged_at

            # Record win_c, phi, and win_r
            for (r, p), t in round_map.items():
                win_c[(r, p)] = t
                pv = phi(kc) * n_vr + (rem[a] - len(ra)) + t
                phi_val[(r, p)] = pv
                if pv > max_phi:
                    max_phi = pv
                # Verify Claim 2 potential decrease against every legal cop move q
                for q in cop_moves_from(g, p):
                    if not threat[r].issubset(q):
                        continue
                    if any(v in g.vc and v not in q for v in g.closed_out(r)):
                        continue
                    cands = [
                        phi_val[(r2, q)]
                        for r2 in (g.closed_out(r) & g.vr)
                        if (r2, q) in phi_val
                    ]
                    assert cands and min(cands) <= pv - 1, f"Claim 2 violated at {(r, p)} -> {q}"

            for r in ra:
                tr = threat[r]
                r_next = sorted(g.closed_out(r) & g.vr)
                for p in pk:
                    if not tr.issubset(p) or any((r2, p) in win_c for r2 in r_next):
                        win_r.add((r, p))

    bound = 1 + (1 + c * max(0, n_vc - 1)) * n_vr
    assert 1 + max_phi <= bound
    if len(g.verts) >= 2:
        nv = len(g.verts)
        assert bound <= nv * nv * nv
    robber_wins = any(
        all((r, p) in win_r for p in cop_placements(sorted(g.vc), c))
        for r in sorted(g.vr)
    )
    return robber_wins, win_r, bound


def suite_1_thm1():
    rng = random.Random(20261222)
    tested = 0
    rob_wins = 0
    cop_wins = 0
    max_ratio = (0, 1)

    for trial in range(250):
        g = Digraph()
        # Choose cop SCCs of sizes 1 and 2
        n_c_sccs = rng.randint(1, 3)
        vc_sccs = []
        cid = 0
        for _ in range(n_c_sccs):
            sz = rng.choice([1, 2])
            comp = []
            for _ in range(sz):
                nm = f"c{cid}"
                cid += 1
                g.add_v(nm, True)
                comp.append(nm)
            if sz == 2:
                g.add_bi(comp[0], comp[1])
            vc_sccs.append(comp)
        # Random forward DAG edges between cop SCCs
        undir = (trial % 5 == 0)
        if not undir:
            for i in range(n_c_sccs):
                for j in range(i + 1, n_c_sccs):
                    for u in vc_sccs[i]:
                        for v in vc_sccs[j]:
                            if rng.randrange(100) < 35:
                                g.add_e(u, v)
        # Choose arbitrary robber region (incl. cyclic SCCs of size 1..5!)
        n_r = rng.randint(1, 5)
        vr = [g.add_v(f"r{i}", False) for i in range(n_r)]
        for u in vr:
            for v in vr:
                if u != v and rng.randrange(100) < (35 if not undir else 25):
                    if undir:
                        g.add_bi(u, v)
                    else:
                        g.add_e(u, v)
        # Threat edges from V_R to V_C
        vc = sorted(g.vc)
        for u in vr:
            for v in vc:
                if rng.randrange(100) < 32:
                    if undir:
                        g.add_bi(u, v)
                        # If undirected, keep SCC(G[V_C]) <= 2 check via skip if violated
                    else:
                        g.add_e(u, v)
        if undir:
            if any(len(s) > 2 for s in tarjan_sccs_topo(vc, g.adj)):
                continue
        c = rng.randint(0, min(2, len(vc) - 1) if len(vc) > 1 else 0)
        bf_win, bf_wr, _ = brute_force_guard(g, c)
        fp_win, fp_wr, bound = thm1_scc_fp_solver(g, c)
        assert bf_win == fp_win, f"trial {trial}: bf={bf_win} fp={fp_win}"
        assert set(bf_wr.keys()) == fp_wr, f"trial {trial}: W^R mismatch"
        if bf_wr:
            mx = max(bf_wr.values())
            assert mx <= bound, f"trial {trial}: dist {mx} > bound {bound}"
            if mx * max_ratio[1] > max_ratio[0] * bound:
                max_ratio = (mx, bound)
        if bf_win:
            rob_wins += 1
        else:
            cop_wins += 1
        tested += 1

    # Explicit tight witness: c=2 cops on K_2 + K_2, cyclic 4-node V_R
    g = Digraph()
    for v in ["r0", "r1", "r2", "r3"]:
        g.add_v(v, False)
    for v in ["u0", "u1", "w0", "w1"]:
        g.add_v(v, True)
    g.add_e("r0", "r1"); g.add_e("r1", "r2"); g.add_e("r2", "r3"); g.add_e("r3", "r0")
    g.add_bi("u0", "u1"); g.add_bi("w0", "w1")
    g.add_e("u0", "w0")
    g.add_e("r0", "u0"); g.add_e("r0", "w0")
    g.add_e("r1", "u1"); g.add_e("r1", "w1")
    g.add_e("r2", "w0"); g.add_e("r2", "w1")
    bf_win, bf_wr, _ = brute_force_guard(g, 2)
    fp_win, fp_wr, bound = thm1_scc_fp_solver(g, 2)
    assert bf_win == fp_win and set(bf_wr.keys()) == fp_wr and bf_win is True
    tested += 1
    rob_wins += 1

    assert rob_wins >= 15 and cop_wins >= 15, f"poor balance: {rob_wins}/{cop_wins}"
    print(
        f"SUITE 1 PASS: {tested} instances (rob={rob_wins}, cop={cop_wins}), "
        f"max_dist/bound={max_ratio[0]}/{max_ratio[1]}"
    )


def eval_dnf(dnf, assign):
    for cl in dnf:
        if all((assign[v] == pos) for v, pos in cl):
            return True
    return False


def solve_formsat(r_vars, c_vars, fr, fc, tau, alpha):
    """Exact backward-induction solver for FormSAT (G_2 of Stockmeyer-Chandra)."""
    all_vars = r_vars + c_vars
    all_assigns = [dict(zip(all_vars, bits)) for bits in product([False, True], repeat=len(all_vars))]
    def key(a):
        return tuple(a[v] for v in all_vars)
    win1 = set()  # (t, key(a)) winning for Player I

    # Immediate states: at (1, a) if fc(a) then P2 already won; at (2, a) if fr(a) then P1 already won
    def p1_moves(a):
        res = [a]
        for v in r_vars:
            b = dict(a); b[v] = not b[v]; res.append(b)
        return res

    def p2_moves(a):
        res = [a]
        for v in c_vars:
            b = dict(a); b[v] = not b[v]; res.append(b)
        return res

    for a in all_assigns:
        if eval_dnf(fr, a):
            win1.add((2, key(a)))
        if not eval_dnf(fc, a):
            for b in p1_moves(a):
                if eval_dnf(fr, b):
                    win1.add((1, key(a)))
                    break

    changed = True
    while changed:
        changed = False
        for a in all_assigns:
            k = key(a)
            if (1, k) not in win1 and not eval_dnf(fc, a):
                if any((2, key(b)) in win1 for b in p1_moves(a)):
                    win1.add((1, k))
                    changed = True
            if (2, k) not in win1 and not eval_dnf(fr, a):
                if all((1, key(b)) in win1 for b in p2_moves(a)):
                    win1.add((2, k))
                    changed = True
    return (tau, key(alpha)) in win1


def add_block(g, u, s_set, tag):
    p = g.add_v(f"bp_{tag}", False)
    q = g.add_v(f"bq_{tag}", True)
    g.add_e(u, p)
    g.add_e(p, q)
    for s in s_set:
        g.add_e(s, q)
    return p, q


def add_force1(g, s_nodes, v_families, tag):
    f = g.add_v(f"f_{tag}", False)
    for u in s_nodes:
        g.add_e(u, f)
    qs = []
    for idx, vf in enumerate(v_families):
        q = g.add_v(f"fq_{tag}_{idx}", True)
        g.add_e(f, q)
        for v in vf:
            g.add_e(v, q)
        qs.append(q)
    return f, qs


def add_double_force1(g, s_nodes, v_families, tag):
    f1, q1 = add_force1(g, s_nodes, v_families, f"{tag}_a")
    f2, q2 = add_force1(g, s_nodes, v_families, f"{tag}_b")
    return (f1, q1), (f2, q2)


def bit(k, d):
    return (k >> d) & 1


def build_thm2_graph(r_vars, c_vars, fr, fc, tau, alpha, mutate_p3_to_k2=False):
    """Exact Theorem 2 reduction: SCC(G[V_C]) <= 3."""
    g = Digraph()
    all_vars = r_vars + c_vars
    lr = max(1, (len(r_vars) - 1).bit_length())
    lc = max(1, (len(c_vars) - 1).bit_length())

    # 1. Variable cells
    for v in all_vars:
        t = g.add_v(f"T_{v}", True)
        f = g.add_v(f"F_{v}", True)
        if mutate_p3_to_k2:
            g.add_bi(t, f)
        else:
            m = g.add_v(f"M_{v}", True)
            g.add_bi(t, m)
            g.add_bi(m, f)

    # 2. Selector cells
    for d in range(lc):
        ts = g.add_v(f"TS_{d}", True)
        fs = g.add_v(f"FS_{d}", True)
        g.add_bi(ts, fs)

    # 3. Cop gates (acyclic!)
    a2 = g.add_v("a_pp", True)
    for pi in range(len(fc)):
        ap = g.add_v(f"a_{pi}", True)
        ap1 = g.add_v(f"ap_{pi}", True)
        g.add_e(ap, ap1)
        g.add_e(ap1, a2)

    # 4. Robber backbone
    r_init = g.add_v("r_init", False)
    rm = g.add_v("RM", False)
    rt = g.add_v("RT", False)
    cm = g.add_v("CM", False)
    rw = g.add_v("RW", False)
    ct = g.add_v("CT", False)
    g.add_e(rm, rt); g.add_e(rt, cm); g.add_e(cm, rw); g.add_e(rw, ct); g.add_e(ct, rm)
    g.add_e(r_init, rm if tau == 1 else cm)

    sw = {}
    rty = {}
    for y in r_vars:
        for b in (0, 1):
            sw[(y, b)] = g.add_v(f"Sw_{y}_{b}", False)
            rty[(y, b)] = g.add_v(f"RTy_{y}_{b}", False)
            g.add_e(rm, sw[(y, b)])
            g.add_e(sw[(y, b)], rty[(y, b)])
            g.add_e(rty[(y, b)], rt)

    sw_all = list(sw.values()) + list(rty.values())
    s_all = [rm, rt, cm, rw, ct] + sw_all
    s1 = [rm, rt, cm, rw] + sw_all
    s2 = [rm, rt, rw, ct]

    # 5. Double enforcers
    add_double_force1(g, s2 + [r_init], [{f"T_{v}", f"F_{v}"} for v in all_vars], "vlock")
    for d in range(lr):
        for u in (0, 1):
            srcs = [sw[(r_vars[k], b)] for k in range(len(r_vars)) if bit(k, d) == 1 - u for b in (0, 1)]
            srcs += [rty[(r_vars[k], b)] for k in range(len(r_vars)) if bit(k, d) == 1 - u for b in (0, 1)]
            tgts = [{f"T_{r_vars[j]}", f"F_{r_vars[j]}"} for j in range(len(r_vars)) if bit(j, d) == u]
            if srcs and tgts:
                add_double_force1(g, srcs, tgts, f"rlock_{d}_{u}")
    add_double_force1(g, sw_all, [{f"T_{x}", f"F_{x}"} for x in c_vars], "rclock")
    add_double_force1(g, [cm], [{f"T_{y}", f"F_{y}"} for y in r_vars], "cmrlock")
    add_double_force1(g, s_all + [r_init], [{f"TS_{d}", f"FS_{d}"} for d in range(lc)], "slock")
    add_double_force1(g, s1, [{f"a_{pi}", "a_pp"} for pi in range(len(fc))], "alock")
    init_fams = [{f"T_{v}" if alpha[v] else f"F_{v}"} for v in all_vars] + [{f"a_{pi}"} for pi in range(len(fc))]
    add_double_force1(g, [r_init], init_fams, "init")

    # 6. Robber switches
    for y in r_vars:
        if mutate_p3_to_k2:
            add_block(g, sw[(y, 0)], {f"F_{y}"}, f"sw0_{y}")
            add_block(g, sw[(y, 1)], {f"T_{y}"}, f"sw1_{y}")
        else:
            add_block(g, sw[(y, 0)], {f"M_{y}", f"F_{y}"}, f"sw0_{y}")
            add_block(g, sw[(y, 1)], {f"M_{y}", f"T_{y}"}, f"sw1_{y}")
        add_block(g, rty[(y, 0)], {f"F_{y}"}, f"rty0_{y}")
        add_block(g, rty[(y, 1)], {f"T_{y}"}, f"rty1_{y}")

    # 7. Cop selector blockers at CM
    for j, x in enumerate(c_vars):
        for d in range(lc):
            sv = f"TS_{d}" if bit(j, d) == 1 else f"FS_{d}"
            add_block(g, cm, {sv, f"T_{x}", f"F_{x}"}, f"cm_{j}_{d}")

    # 8. ROBG
    for fi, cl in enumerate(fr):
        vphi = {f"F_{v}" if pos else f"T_{v}" for v, pos in cl}
        add_block(g, rt, vphi | {"a_pp"}, f"robg_{fi}")

    # 9. COPG
    for pi, cl in enumerate(fc):
        for li, (v, pos) in enumerate(cl):
            lv = f"T_{v}" if pos else f"F_{v}"
            add_block(g, ct, {lv, f"a_{pi}", "a_pp"}, f"copg_{pi}_{li}")

    c = len(all_vars) + len(fc) + lc
    return g, c, r_init


def check_guard_by_exact_factored_game(g, c, start_r, comp_list, init_cop_tuple, max_block_check=True):
    """Exact backward-induction solver restricted to non-sink moves, verified exact.

    Each element of comp_list is a cop-region component (set of vertices) holding
    EXACTLY 1 cop; a move is legal iff each cop moves in closed_out inside its component.
    Also checks EVERY blocker/forcer reachable from r against q-sinks (exact semantics!).
    """
    # Identify all backbone robber vertices (not f_* or bp_*)
    backbone = sorted([v for v in g.vr if not v.startswith(("f_", "bp_"))])
    # For each backbone vertex u, classify its outgoing blockers/forcers:
    # - A blocker (bp_*) requires at least one cop in radj(bq) cap V_C.
    # - A forcer (f_*) requires an injective matching of cops to its q-sinks!
    forcer_reqs = {}
    blocker_reqs = {}
    for u in backbone:
        breqs = []
        freqs = []
        for w in g.adj[u]:
            if w.startswith("bp_"):
                q = next(iter(g.adj[w]))
                breqs.append(g.radj[q] & g.vc)
            elif w.startswith("f_"):
                # Each q has radj(q) cap V_C (excluding f_* and q itself)
                fams = [g.radj[q] & g.vc for q in sorted(g.adj[w])]
                freqs.append(fams)
        blocker_reqs[u] = breqs
        forcer_reqs[u] = freqs

    def safe_cop_state(u, p_tuple):
        occ = set(p_tuple)
        # Check blockers: at least one cop in each blocker's S
        for s in blocker_reqs[u]:
            if not (occ & s):
                return False
        # Check forcers: injective assignment of cop indices to q-sink families
        for fams in forcer_reqs[u]:
            # Simple backtracking matching (small fams)
            def match(i, used_mask):
                if i == len(fams):
                    return True
                fs = fams[i]
                for ci, cv in enumerate(p_tuple):
                    if not (used_mask & (1 << ci)) and cv in fs:
                        if match(i + 1, used_mask | (1 << ci)):
                            return True
                return False
            if not match(0, 0):
                return False
        return True

    # Note: every pair of forcers is double (two disjoint sink sets), so no cop may sit in a sink!
    # Also check: when a cop stays in its component, can moving to a sink help cover a blocker?
    # A blocker q_{u,S} has no outgoing edges, so leaving its component loses on the next double forcer.
    # Generate all component states reachable from init_cop_tuple (restricted to comp_list).
    states_p = list(product(*[sorted(comp) for comp in comp_list]))
    # Precompute legal transitions inside comp_list
    legal_p = {}
    for p in states_p:
        opts = [sorted(g.closed_out(p[i]) & comp_list[i]) for i in range(len(comp_list))]
        legal_p[p] = list(product(*opts))
    # Precompute safe(u, p)
    safe = {(u, p): safe_cop_state(u, p) for u in backbone for p in states_p}

    # Exact O(|V|+|E|) queue-based alternating least fixed point for Robber winning
    win_r = {(u, p) for u in backbone for p in states_p if not safe[(u, p)]}
    win_c = set()
    r_next_map = {u: [w for w in g.closed_out(u) if w in backbone] for u in backbone}
    r_prev_map = {u: [] for u in backbone}
    for u in backbone:
        for w in r_next_map[u]:
            r_prev_map[w].append(u)
    p_prev_map = {p: [] for p in states_p}
    for p in states_p:
        for q in legal_p[p]:
            p_prev_map[q].append(p)
    c_rem = {(u, p): len(legal_p[p]) for u in backbone for p in states_p}
    q_win = deque([("R", st) for st in win_r])
    while q_win:
        side, (u, p) = q_win.popleft()
        if side == "R":
            for prev_p in p_prev_map[p]:
                cst = (u, prev_p)
                if cst not in win_c:
                    c_rem[cst] -= 1
                    if c_rem[cst] == 0:
                        win_c.add(cst)
                        q_win.append(("C", cst))
        else:
            for prev_u in r_prev_map[u]:
                rst = (prev_u, p)
                if rst not in win_r:
                    win_r.add(rst)
                    q_win.append(("R", rst))

    return (start_r, init_cop_tuple) in win_r, safe, backbone, win_r


def suite_2_thm2():
    # Verify SCC(G[V_C]) <= 3 and exact FormSAT equivalence on ALL (tau, alpha)
    # for three non-trivial FormSAT instances, plus dynamic non-r_init Cop survival!
    cases = [
        (
            ["r0"],
            ["c0"],
            [[("r0", True), ("c0", True)]],
            [[("r0", False), ("c0", False)]],
        ),
        (
            ["r0", "r1"],
            ["c0"],
            [[("r0", True), ("r1", True), ("c0", True)]],
            [[("r0", False), ("c0", False)], [("r1", False), ("c0", False)]],
        ),
        (
            ["r0", "r1"],
            ["c0", "c1"],
            [[("r0", True), ("c0", True), ("c1", False)]],
            [[("r1", False), ("c0", False)], [("r0", False), ("c1", True)]],
        ),
    ]
    total_checked = 0
    r_wins = 0
    c_wins = 0
    for ci, (rv, cv, fr, fc) in enumerate(cases):
        all_v = rv + cv
        lc = max(1, (len(cv) - 1).bit_length())
        for tau in (1, 2):
            for bits in product([False, True], repeat=len(all_v)):
                alpha = dict(zip(all_v, bits))
                if (tau == 1 and eval_dnf(fc, alpha)) or (tau == 2 and eval_dnf(fr, alpha)):
                    continue
                fs = solve_formsat(rv, cv, fr, fc, tau, alpha)
                g, c, r_init = build_thm2_graph(rv, cv, fr, fc, tau, alpha)
                # Verify SCC(G[V_C]) <= 3
                vc_sccs = tarjan_sccs_topo(sorted(g.vc), g.adj)
                max_vc_scc = max(len(s) for s in vc_sccs)
                assert max_vc_scc <= 3, f"SCC(V_C)={max_vc_scc} > 3"
                assert max_vc_scc == 3
                # Build component partition (exact topological components of G[V_C])
                comps = [{f"T_{v}", f"M_{v}", f"F_{v}"} for v in all_vars_of(rv, cv)]
                comps += [{f"TS_{d}", f"FS_{d}"} for d in range(lc)]
                comps += [{f"a_{pi}", f"ap_{pi}", "a_pp"} for pi in range(len(fc))]
                init_p = (
                    tuple(f"T_{v}" if alpha[v] else f"F_{v}" for v in all_vars_of(rv, cv))
                    + tuple(f"TS_{d}" for d in range(lc))
                    + tuple(f"a_{pi}" for pi in range(len(fc)))
                )
                assert len(init_p) == c
                # Check r_init uniquely pins all cops (and selector cops are in {TS, FS})
                g_win, safe, backbone, win_r = check_guard_by_exact_factored_game(g, c, r_init, comps, init_p)
                assert safe[(r_init, init_p)]
                # Full dynamic backward-induction check: EVERY non-r_init backbone start is cop-win!
                for u in backbone:
                    if u == r_init:
                        continue
                    def cop_val_for(v):
                        if u in (f"Sw_{v}_0", f"RTy_{v}_0"):
                            return f"F_{v}"
                        return f"T_{v}"
                    p_safe = (
                        tuple(cop_val_for(v) for v in all_vars_of(rv, cv))
                        + tuple(f"TS_{d}" for d in range(lc))
                        + ("a_pp",)
                        + tuple(f"a_{pi}" for pi in range(1, len(fc)))
                    )
                    assert safe[(u, p_safe)], f"non-r_init {u} not immediately safe!"
                    assert (u, p_safe) not in win_r, f"non-r_init {u} not dynamically cop-win!"
                assert g_win == fs, f"case {ci} tau={tau} alpha={alpha}: g={g_win} fs={fs}"
                if fs:
                    r_wins += 1
                else:
                    c_wins += 1
                total_checked += 1

    # Mutation check: shrinking VAR(x) from P_3 to K_2 breaks Theorem 2!
    rv, cv = ["r0"], ["c0"]
    # Use fr = [(r0=1)], fc = [(r0=0)]: tau=2, alpha={r0:1, c0:0}.
    # Under P_3: P2 cannot flip r0, so at RT P1 passes and wins (r0=1)!
    # Under K_2: P2 secretly flips r0: 1->0 during CM->RW -> P1 loses!
    fr_m = [[("r0", True)]]
    fc_m = [[("r0", False)]]
    al_m = {"r0": True, "c0": False}
    fs_m = solve_formsat(rv, cv, fr_m, fc_m, 2, al_m)
    assert fs_m is True
    gm, cm, rim = build_thm2_graph(rv, cv, fr_m, fc_m, 2, al_m, mutate_p3_to_k2=True)
    comps_m = [{f"T_{v}", f"F_{v}"} for v in rv + cv] + [{"TS_0", "FS_0"}, {"a_0", "ap_0", "a_pp"}]
    ip_m = ("T_r0", "F_c0", "TS_0", "a_0")
    gm_win, _, _, _ = check_guard_by_exact_factored_game(gm, cm, rim, comps_m, ip_m)
    assert gm_win is False, "mutation K_2 should have broken exact simulation!"

    assert r_wins >= 5 and c_wins >= 5, f"poor balance: {r_wins}/{c_wins}"
    print(
        f"SUITE 2 PASS: {total_checked} FormSAT (tau,alpha) instances matched "
        f"(rob={r_wins}, cop={c_wins}), dynamic non-r_init verified, SCC(G[V_C])==3, K_2 mutation caught"
    )


def all_vars_of(rv, cv):
    return rv + cv


def build_thm3_graph(r_vars, c_vars, fr, fc, tau, alpha, mutate_flgc_to_3cycle=False):
    """Exact Theorem 3 reduction: SCC(G) <= 8."""
    g = Digraph()
    kr = len(r_vars)
    kc_idx = kr + len(c_vars) + 1
    l_bits = (kr + len(c_vars) + 2).bit_length()  # 2^l_bits >= kr + |C| + 3
    mod = 1 << l_bits
    k_safe = mod - 1
    assert kc_idx < k_safe
    v_by_idx = {}
    for i, y in enumerate(r_vars):
        v_by_idx[i] = y
    for i, x in enumerate(c_vars):
        v_by_idx[kr + 1 + i] = x
    all_vars = r_vars + c_vars

    # 1. Cop-region components
    for v in all_vars:
        t, m, f = g.add_v(f"T_{v}", True), g.add_v(f"M_{v}", True), g.add_v(f"F_{v}", True)
        g.add_bi(t, m); g.add_bi(m, f)
    for d in range(l_bits):
        t, m, f = g.add_v(f"Tb_{d}", True), g.add_v(f"Mb_{d}", True), g.add_v(f"Fb_{d}", True)
        g.add_bi(t, m); g.add_bi(m, f)
        tp, mp, fp = g.add_v(f"Tbp_{d}", True), g.add_v(f"Mbp_{d}", True), g.add_v(f"Fbp_{d}", True)
        g.add_bi(tp, mp); g.add_bi(mp, fp)
    # FLG_R: 5-cycle F_R -> M_R1 -> M_R2 -> T_R -> M_R0 -> F_R
    fr_f = g.add_v("FR_f", True); mr1 = g.add_v("MR1", True); mr2 = g.add_v("MR2", True)
    fr_t = g.add_v("FR_t", True); mr0 = g.add_v("MR0", True)
    g.add_e(fr_f, mr1); g.add_e(mr1, mr2); g.add_e(mr2, fr_t); g.add_e(fr_t, mr0); g.add_e(mr0, fr_f)
    # FLG_C: 4-cycle F_C -> M_C1 -> T_C -> M_C0 -> F_C (mutation: 3-cycle F_C -> M_C1 -> T_C -> F_C)
    fc_f = g.add_v("FC_f", True); mc1 = g.add_v("MC1", True); fc_t = g.add_v("FC_t", True)
    if mutate_flgc_to_3cycle:
        g.add_e(fc_f, mc1); g.add_e(mc1, fc_t); g.add_e(fc_t, fc_f)
        mc0 = None
    else:
        mc0 = g.add_v("MC0", True)
        g.add_e(fc_f, mc1); g.add_e(mc1, fc_t); g.add_e(fc_t, mc0); g.add_e(mc0, fc_f)
    # Cop gates
    a2 = g.add_v("a_pp", True)
    for pi in range(len(fc)):
        ap, ap1 = g.add_v(f"a_{pi}", True), g.add_v(f"ap_{pi}", True)
        g.add_e(ap, ap1); g.add_e(ap1, a2)

    # 2. Robber backbone (8-vertex SCC K_R + r_init)
    r_init = g.add_v("r_init", False)
    r0 = g.add_v("r0", False)
    r1 = {s: g.add_v(f"r1_{s}", False) for s in ("0", "1", "s")}
    r2 = {s: g.add_v(f"r2_{s}", False) for s in ("0", "1", "s")}
    r3 = g.add_v("r3", False)
    g.add_e(r_init, r0)
    for s in ("0", "1", "s"):
        g.add_e(r0, r1[s]); g.add_e(r1[s], r2[s]); g.add_e(r2[s], r3)
    g.add_e(r3, r0)
    r1_list = list(r1.values())
    r2_list = list(r2.values())

    def ek(k):
        return {f"Fb_{d}" if bit(k, d) == 1 else f"Tb_{d}" for d in range(l_bits)}

    def enf_eq(u, k, s_set, tag):
        add_block(g, u, ek(k) | s_set, f"eq_{tag}")

    def enf_neq(u, k, s_set, tag):
        for d in range(l_bits):
            sv = f"Tb_{d}" if bit(k, d) == 1 else f"Fb_{d}"
            add_block(g, u, {sv} | s_set, f"neq_{tag}_{d}")

    # 3. Double enforcers
    add_double_force1(g, [r_init, r0] + r1_list + r2_list, [{f"Tb_{d}", f"Fb_{d}"} for d in range(l_bits)], "blk")
    add_double_force1(g, [r_init, r0, r3] + r2_list, [{f"Tbp_{d}", f"Fbp_{d}"} for d in range(l_bits)], "bplk")
    add_double_force1(g, [r_init, r0, r3], [{fr_f, fr_t}, {fc_f, fc_t}], "flglk")
    add_double_force1(g, [r_init, r0, r3], [{f"T_{v}", f"F_{v}"} for v in all_vars], "vlk")
    add_double_force1(g, r1_list + r2_list + [r3], [{f"a_{pi}", "a_pp"} for pi in range(len(fc))], "alk")

    k0 = 0 if tau == 1 else kr + 1
    init_fams = (
        [{f"T_{v}" if alpha[v] else f"F_{v}"} for v in all_vars]
        + [{f"Tb_{d}" if bit(k0, d) == 1 else f"Fb_{d}"} for d in range(l_bits)]
        + [{f"Tbp_{d}" if bit(k0, d) == 1 else f"Fbp_{d}"} for d in range(l_bits)]
        + [{fr_f}, {fc_f}]
        + [{f"a_{pi}"} for pi in range(len(fc))]
    )
    add_double_force1(g, [r_init], init_fams, "init")

    # 4. Counter sync
    for d in range(l_bits):
        add_block(g, r0, {f"Tb_{d}", f"Fbp_{d}"}, f"sync0_{d}")
        add_block(g, r0, {f"Fb_{d}", f"Tbp_{d}"}, f"sync1_{d}")
    for s in ("0", "1", "s"):
        for k in range(mod):
            nk = (k + 1) % mod
            for d in range(l_bits):
                sv = f"Tbp_{d}" if bit(nk, d) == 1 else f"Fbp_{d}"
                enf_eq(r2[s], k, {sv}, f"inc_{s}_{k}_{d}")

    # 5. Variable locks during R1, R2
    for u in r1_list + r2_list:
        for i, v in v_by_idx.items():
            enf_neq(u, i, {f"T_{v}", f"F_{v}"}, f"vneq_{u}_{i}")
        for j in range(mod):
            if j not in set(range(kr)) | {kc_idx}:
                enf_eq(u, j, {fr_f, fr_t}, f"frlk_{u}_{j}")
            if j not in set(range(kr, kc_idx)):
                enf_eq(u, j, {fc_f, fc_t}, f"fclk_{u}_{j}")

    # 6. Phase actions
    # 6.1 Robber variables
    for k in range(kr):
        y = v_by_idx[k]
        enf_eq(r1["0"], k, {fr_t, mr1}, f"r10a_{k}")
        enf_eq(r1["0"], k, {fr_t, f"M_{y}", f"F_{y}"}, f"r10b_{k}")
        enf_eq(r1["0"], k, {mr1, f"T_{y}", f"F_{y}"}, f"r10c_{k}")
        enf_eq(r2["0"], k, {mr2, fr_t}, f"r20a_{k}")
        enf_eq(r2["0"], k, {fr_t, f"F_{y}"}, f"r20b_{k}")
        enf_eq(r2["0"], k, {f"T_{y}", f"F_{y}"}, f"r20c_{k}")

        enf_eq(r1["1"], k, {fr_t, mr1}, f"r11a_{k}")
        enf_eq(r1["1"], k, {fr_t, f"M_{y}", f"T_{y}"}, f"r11b_{k}")
        enf_eq(r1["1"], k, {mr1, f"T_{y}", f"F_{y}"}, f"r11c_{k}")
        enf_eq(r2["1"], k, {mr2, fr_t}, f"r21a_{k}")
        enf_eq(r2["1"], k, {fr_t, f"T_{y}"}, f"r21b_{k}")
        enf_eq(r2["1"], k, {f"T_{y}", f"F_{y}"}, f"r21c_{k}")

        enf_eq(r1["s"], k, {fr_f, fr_t}, f"r1sa_{k}")
        enf_eq(r1["s"], k, {f"T_{y}", f"F_{y}"}, f"r1sb_{k}")
        enf_eq(r2["s"], k, {fr_f, fr_t}, f"r2sa_{k}")
        enf_eq(r2["s"], k, {f"T_{y}", f"F_{y}"}, f"r2sb_{k}")

    # 6.2 Test F_R & reset FLG_C
    for fi, cl in enumerate(fr):
        vphi = {f"F_{v}" if pos else f"T_{v}" for v, pos in cl}
        enf_eq(r0, kr, vphi | {"a_pp"}, f"robg_{fi}")
    for s in ("0", "1", "s"):
        rst = {fc_f} if mc0 is None else {mc0, fc_f}
        enf_eq(r1[s], kr, rst, f"r1rc_{s}")
        enf_eq(r2[s], kr, {fc_f}, f"r2rc_{s}")

    # 6.3 Cop variables
    for k in range(kr + 1, kc_idx):
        x = v_by_idx[k]
        for s in ("0", "1", "s"):
            enf_eq(r1[s], k, {fc_f, mc1, fc_t}, f"r1ca_{s}_{k}")
            enf_eq(r1[s], k, {f"T_{x}", f"F_{x}", mc1}, f"r1cb_{s}_{k}")
            enf_eq(r1[s], k, {fc_f, mc1, f"T_{x}", f"F_{x}"}, f"r1cc_{s}_{k}")
            enf_eq(r2[s], k, {fc_f, fc_t}, f"r2ca_{s}_{k}")
            enf_eq(r2[s], k, {f"T_{x}", f"F_{x}"}, f"r2cb_{s}_{k}")

    # 6.4 Test F_C & reset FLG_R
    for pi, cl in enumerate(fc):
        enf_neq(r0, kc_idx, {f"a_{pi}", "a_pp"}, f"aneq_{pi}")
        for li, (v, pos) in enumerate(cl):
            lv = f"T_{v}" if pos else f"F_{v}"
            enf_eq(r0, kc_idx, {lv, f"a_{pi}", "a_pp"}, f"copg_{pi}_{li}")
    for s in ("0", "1", "s"):
        enf_eq(r1[s], kc_idx, {mr0, fr_f}, f"r1rr_{s}")
        enf_eq(r2[s], kc_idx, {fr_f}, f"r2rr_{s}")

    c = len(all_vars) + len(fc) + 2 * l_bits + 2
    comps = (
        [{f"T_{v}", f"M_{v}", f"F_{v}"} for v in all_vars]
        + [{f"Tb_{d}", f"Mb_{d}", f"Fb_{d}"} for d in range(l_bits)]
        + [{f"Tbp_{d}", f"Mbp_{d}", f"Fbp_{d}"} for d in range(l_bits)]
        + [{fr_f, mr1, mr2, fr_t, mr0}]
        + [{fc_f, mc1, fc_t} | (set() if mc0 is None else {mc0})]
        + [{f"a_{pi}", f"ap_{pi}", "a_pp"} for pi in range(len(fc))]
    )
    return g, c, r_init, comps, l_bits, k0, k_safe


def make_thm3_solver(g, comps):
    """Exact bitmask-accelerated reachable-state backward-induction solver for Theorem 3."""
    backbone = sorted([v for v in g.vr if not v.startswith(("f_", "bp_"))])
    backbone_set = set(backbone)
    r_next_map = {u: [w for w in sorted(g.closed_out(u)) if w in backbone_set] for u in backbone}

    # Assign compact bitmasks to every non-sink cop vertex appearing in comps
    comp_verts = sorted({v for comp in comps for v in comp})
    vbit = {v: (1 << i) for i, v in enumerate(comp_verts)}
    comp_masks = [0] * len(comps)
    for ci, comp in enumerate(comps):
        m = 0
        for v in comp:
            m |= vbit[v]
        comp_masks[ci] = m

    def to_mask(s):
        m = 0
        for v in s:
            b = vbit.get(v)
            if b is not None:
                m |= b
        return m

    breqs = {}
    freqs = {}
    multi_freqs = {}
    comp_must = {}
    for u in backbone:
        bm = []
        for w in g.adj[u]:
            if w.startswith("bp_"):
                q = next(iter(g.adj[w]))
                bm.append(to_mask(g.radj[q] & g.vc))
        # Deduplicate blocker masks preserving exact semantics
        breqs[u] = sorted(set(bm))

        # Deduplicate double forcers (identical families) for speed without changing semantics
        seen_f = set()
        f_list = []
        mf_list = []
        must_u = [set(comp) for comp in comps]
        for w in g.adj[u]:
            if w.startswith("f_"):
                q_list = sorted(g.adj[w])
                fams = tuple(to_mask(g.radj[q] & g.vc) for q in q_list)
                is_multi = False
                for q in q_list:
                    fs_i = g.radj[q] & g.vc
                    hit_comps = [ci for ci, comp in enumerate(comps) if fs_i & comp]
                    if len(hit_comps) == 1:
                        ci = hit_comps[0]
                        must_u[ci] &= fs_i
                    else:
                        is_multi = True
                if fams not in seen_f:
                    seen_f.add(fams)
                    f_list.append(fams)
                    if is_multi:
                        mf_list.append(fams)
        freqs[u] = f_list
        multi_freqs[u] = mf_list
        comp_must[u] = must_u

    # Precompute legal single-component moves filtered by comp_must[u]
    n_comps = len(comps)
    comp_opts = {}
    for u in backbone:
        mu = comp_must[u]
        comp_opts[u] = [
            {v: tuple(sorted(g.closed_out(v) & mu[ci])) for v in comps[ci]}
            for ci in range(n_comps)
        ]

    def safe_state(u, p_tuple):
        occ = 0
        p_bits = [0] * n_comps
        for ci, cv_p in enumerate(p_tuple):
            b = vbit[cv_p]
            p_bits[ci] = b
            occ |= b
        for sm in breqs[u]:
            if not (occ & sm):
                return False
        for fams in freqs[u]:
            def match(i, used):
                if i == len(fams):
                    return True
                fm = fams[i]
                for ci in range(n_comps):
                    if not (used & (1 << ci)) and (p_bits[ci] & fm):
                        if match(i + 1, used | (1 << ci)):
                            return True
                return False
            if not match(0, 0):
                return False
        return True

    moves_cache = {}

    def safe_cop_moves(u, p):
        key = (u, p)
        if key in moves_cache:
            return moves_cache[key]
        cu = comp_opts[u]
        opts = [cu[ci][p[ci]] for ci in range(n_comps)]
        if any(not o for o in opts):
            moves_cache[key] = ()
            return ()
        opt_masks = [0] * n_comps
        for ci in range(n_comps):
            m = 0
            for v in opts[ci]:
                m |= vbit[v]
            opt_masks[ci] = m
        rem_union = [0] * (n_comps + 1)
        for ci in range(n_comps - 1, -1, -1):
            rem_union[ci] = rem_union[ci + 1] | opt_masks[ci]
        # Only blockers NOT already guaranteed by a single-option component need runtime checking
        occ_reqs = breqs[u]
        mf_u = multi_freqs[u]
        valid = []
        chosen = [None] * n_comps

        def bt(i, chosen_mask):
            if i == n_comps:
                qt = tuple(chosen)
                # All blockers & single-component forcers are guaranteed satisfied; check multi-component forcers!
                if mf_u:
                    p_bits = [vbit[v] for v in qt]
                    for fams in mf_u:
                        def match(fi, used):
                            if fi == len(fams):
                                return True
                            fm = fams[fi]
                            for ci in range(n_comps):
                                if not (used & (1 << ci)) and (p_bits[ci] & fm):
                                    if match(fi + 1, used | (1 << ci)):
                                        return True
                            return False
                        if not match(0, 0):
                            return
                valid.append(qt)
                return
            rem_after = rem_union[i + 1]
            for cand in opts[i]:
                nm = chosen_mask | vbit[cand]
                avail = nm | rem_after
                ok = True
                for sm in occ_reqs:
                    if not (avail & sm):
                        ok = False
                        break
                if ok:
                    chosen[i] = cand
                    bt(i + 1, nm)

        bt(0, 0)
        res = tuple(valid)
        moves_cache[key] = res
        return res

    def solve_many(starts):
        """Exact reachable-state backward induction from a list of (start_r, init_p) Robber-to-move states."""
        r_nodes = set()
        c_nodes = set()
        r_edges = {}
        c_edges = {}
        q_bfs = deque()
        immediate_win = set()
        for start_r, init_p in starts:
            if not safe_state(start_r, init_p):
                immediate_win.add((start_r, init_p))
            elif (start_r, init_p) not in r_nodes:
                r_nodes.add((start_r, init_p))
                q_bfs.append(("R", start_r, init_p))
        while q_bfs:
            side, u, p = q_bfs.popleft()
            if side == "R":
                nxts = r_next_map[u]
                r_edges[(u, p)] = nxts
                for w in nxts:
                    st = (w, p)
                    if st not in c_nodes:
                        c_nodes.add(st)
                        q_bfs.append(("C", w, p))
            else:
                qs = safe_cop_moves(u, p)
                c_edges[(u, p)] = qs
                for q in qs:
                    st = (u, q)
                    if st not in r_nodes:
                        r_nodes.add(st)
                        q_bfs.append(("R", u, q))

        win_c = {st for st in c_nodes if not c_edges[st]}
        win_r = set(immediate_win)
        r_parents = {}
        c_parents = {}
        c_rem = {}
        for st, nxts in r_edges.items():
            for w in nxts:
                c_parents.setdefault((w, st[1]), []).append(st)
        for st, qs in c_edges.items():
            c_rem[st] = len(qs)
            for q in qs:
                r_parents.setdefault((st[0], q), []).append(st)
        q_win = deque([("C", st) for st in win_c])
        while q_win:
            side, st = q_win.popleft()
            if side == "C":
                for rst in c_parents.get(st, ()):
                    if rst not in win_r:
                        win_r.add(rst)
                        q_win.append(("R", rst))
            else:
                for cst in r_parents.get(st, ()):
                    if cst not in win_c:
                        c_rem[cst] -= 1
                        if c_rem[cst] == 0:
                            win_c.add(cst)
                            q_win.append(("C", cst))
        return win_r, len(r_nodes), len(c_nodes)

    def solve_from(start_r, init_p):
        win_r, nr, nc = solve_many([(start_r, init_p)])
        return (start_r, init_p) in win_r, nr, nc

    return backbone, breqs, freqs, safe_state, safe_cop_moves, solve_from, solve_many


def thm3_safe_turn2_placement(u, all_v, l_bits, k_safe, n_fc):
    """Repaired Turn-2 Cop placement from PROOF.md Theorem 3 for r in K_R."""
    if u == "r0":
        b_val = tuple(f"Tb_{d}" if bit(k_safe, d) else f"Fb_{d}" for d in range(l_bits))
        bp_val = tuple(f"Tbp_{d}" if bit(k_safe, d) else f"Fbp_{d}" for d in range(l_bits))
    elif u.startswith("r1_"):
        b_val = tuple(f"Tb_{d}" if bit(k_safe, d) else f"Fb_{d}" for d in range(l_bits))
        bp_val = tuple(f"Mbp_{d}" for d in range(l_bits))
    elif u.startswith("r2_"):
        b_val = tuple(f"Tb_{d}" if bit(k_safe, d) else f"Fb_{d}" for d in range(l_bits))
        bp_val = tuple(f"Fbp_{d}" for d in range(l_bits))
    elif u == "r3":
        b_val = tuple(f"Mb_{d}" for d in range(l_bits))
        bp_val = tuple(f"Fbp_{d}" for d in range(l_bits))
    else:
        raise ValueError(f"unexpected K_R vertex {u}")
    return (
        tuple(f"T_{v}" for v in all_v)
        + b_val
        + bp_val
        + ("FR_f", "FC_f", "a_pp")
        + tuple(f"a_{pi}" for pi in range(1, n_fc))
    )


def suite_3_thm3():
    # Three Theorem 3 families covering:
    # (A) |R|=1, |C|=1 (l_bits=3, mod=8) + B1 regression & dynamic non-r_init check
    # (B) |R|=2, |C|=1, |F_R|=2, |F_C|=2 (multi-Arnold alk & FLG_R anti-double-flip) + dynamic non-r_init
    # (C) |R|=1, |C|=2 (FLG_C anti-double-flip) + dynamic 3-cycle FLG_C mutation!
    families = [
        (
            "R1C1",
            ["r0"],
            ["c0"],
            [[("r0", True), ("c0", True)]],
            [[("r0", False), ("c0", False)]],
            True,
        ),
        (
            "R2C1_multiArnold",
            ["r0", "r1"],
            ["c0"],
            [[("r0", True), ("r1", True)], [("r0", True), ("c0", True)]],
            [[("r0", False), ("c0", False)], [("r1", False), ("c0", False)]],
            True,
        ),
        (
            "R1C2_FLGC",
            ["r0"],
            ["c0", "c1"],
            [[("r0", True)]],
            [[("c0", True), ("c1", True)]],
            False,
        ),
    ]

    checked = 0
    r_wins = 0
    c_wins = 0
    non_rinit_dynamic_checked = 0
    max_scc_seen = 0
    vc_scc_sizes_seen = None

    for fname, rv, cv, fr, fc, check_non_rinit in families:
        all_v = rv + cv
        # Build canonical graph for K_R (identical across all (tau, alpha) of this family!)
        g0, c0, r_init0, comps0, l_bits, _, k_safe = build_thm3_graph(rv, cv, fr, fc, 1, {v: False for v in all_v})
        all_sccs = tarjan_sccs_topo(sorted(g0.verts), g0.adj)
        max_scc = max(len(s) for s in all_sccs)
        assert max_scc == 8, f"{fname}: expected max SCC(G)=8, got {max_scc}"
        max_scc_seen = max(max_scc_seen, max_scc)
        vc_scc_sizes = sorted({len(s) for s in tarjan_sccs_topo(sorted(g0.vc), g0.adj)})
        assert vc_scc_sizes == [1, 3, 4, 5], f"{fname}: unexpected vc_scc_sizes={vc_scc_sizes}"
        vc_scc_sizes_seen = vc_scc_sizes

        backbone0, breqs0, freqs0, safe0, moves0, solve_from0, solve_many0 = make_thm3_solver(g0, comps0)

        # Collect all valid (tau, alpha) instances, verify per-instance r_init pinning & K_R invariance,
        # and solve all valid starts simultaneously on the exact shared K_R graph.
        instance_specs = []
        for tau in (1, 2):
            for bits in product([False, True], repeat=len(all_v)):
                alpha = dict(zip(all_v, bits))
                if (tau == 1 and eval_dnf(fc, alpha)) or (tau == 2 and eval_dnf(fr, alpha)):
                    continue
                fs = solve_formsat(rv, cv, fr, fc, tau, alpha)
                g, c, r_init, comps, lb, k0, _ = build_thm3_graph(rv, cv, fr, fc, tau, alpha)
                assert c == c0 and lb == l_bits
                init_p = (
                    tuple(f"T_{v}" if alpha[v] else f"F_{v}" for v in all_v)
                    + tuple(f"Tb_{d}" if bit(k0, d) else f"Fb_{d}" for d in range(l_bits))
                    + tuple(f"Tbp_{d}" if bit(k0, d) else f"Fbp_{d}" for d in range(l_bits))
                    + ("FR_f", "FC_f")
                    + tuple(f"a_{pi}" for pi in range(len(fc)))
                )
                assert len(init_p) == c
                # Verify per-instance r_init safety, unique Turn-4 freezing on r_init -> r0, and K_R invariance
                bb_i, breqs_i, freqs_i, safe_i, _, _, _ = make_thm3_solver(g, comps)
                assert safe_i(r_init, init_p), f"{fname} r_init not safe for tau={tau} alpha={alpha}"
                assert moves0("r0", init_p) == (init_p,), f"{fname} init_p not uniquely frozen at r0"
                for u in bb_i:
                    if u != r_init:
                        assert breqs_i[u] == breqs0[u] and freqs_i[u] == freqs0[u]
                instance_specs.append((tau, alpha, fs, init_p))

        # Solve all (r0, init_p) starts simultaneously in one exact reachable-state backward induction
        # (equivalent to (r_init, init_p) since closed_out(r_init) cap backbone == {r_init, r0} and
        # moves0("r0", init_p) == (init_p,)).
        starts_kr = [("r0", ip) for _, _, _, ip in instance_specs]
        win_r_all, n_rn, n_cn = solve_many0(starts_kr)
        for tau, alpha, fs, init_p in instance_specs:
            assert safe0("r0", init_p)
            g_win = ("r0", init_p) in win_r_all
            assert g_win == fs, f"Thm3 {fname} tau={tau} alpha={alpha}: g={g_win} fs={fs} (|R|={n_rn},|C|={n_cn})"
            if fs:
                r_wins += 1
            else:
                c_wins += 1
            checked += 1

        # Dynamic backward-induction Cop survival from ALL 8 non-r_init backbone starts (one shared pass)!
        if check_non_rinit:
            non_rinit_starts = []
            for u in backbone0:
                if u == r_init0:
                    continue
                p_safe = thm3_safe_turn2_placement(u, all_v, l_bits, k_safe, len(fc))
                assert safe0(u, p_safe), f"{fname} non-r_init {u} not immediately safe"
                non_rinit_starts.append((u, p_safe))
            win_r_non, _, _ = solve_many0(non_rinit_starts)
            for u, p_safe in non_rinit_starts:
                assert (u, p_safe) not in win_r_non, f"{fname} non-r_init {u} NOT dynamically cop-win!"
                non_rinit_dynamic_checked += 1
            # Negative regression for B1 on R1C1: old buggy b' = k_safe on R_1 MUST lose!
            if fname == "R1C1":
                buggy_starts = []
                for u in ("r1_0", "r1_1", "r1_s"):
                    p_buggy = (
                        tuple(f"T_{v}" for v in all_v)
                        + tuple(f"Tb_{d}" if bit(k_safe, d) else f"Fb_{d}" for d in range(l_bits))
                        + tuple(f"Tbp_{d}" if bit(k_safe, d) else f"Fbp_{d}" for d in range(l_bits))
                        + ("FR_f", "FC_f", "a_pp")
                    )
                    assert safe0(u, p_buggy), "buggy placement is 1-ply safe (why static check missed it)"
                    buggy_starts.append((u, p_buggy))
                win_r_bug, _, _ = solve_many0(buggy_starts)
                for u, p_buggy in buggy_starts:
                    assert (u, p_buggy) in win_r_bug, f"buggy L201 placement on {u} should dynamically lose!"

    # Real dynamic backward-induction mutation test: shrinking FLG_C from 4-cycle to 3-cycle!
    # Instance: |R|=1, |C|=2, F_R = (r0), F_C = (c0 & c1), tau=2, alpha={r0:F, c0:F, c1:F}.
    # True FormSAT: P2 flips at most 1 of {c0, c1} so F_C stays False; P1 flips r0->T and wins (fs=True).
    # Mutated 3-cycle FLG_C: P2 flips c0 on k=2 (FLG_C: F->M1->T), resets FLG_C: T->F at r3,
    # then ALSO flips c1 on k=3 in the same round, satisfying F_C and winning (gm_win=False != fs)!
    rv_m, cv_m = ["r0"], ["c0", "c1"]
    fr_m = [[("r0", True)]]
    fc_m = [[("c0", True), ("c1", True)]]
    al_m = {"r0": False, "c0": False, "c1": False}
    fs_m = solve_formsat(rv_m, cv_m, fr_m, fc_m, 2, al_m)
    assert fs_m is True
    gm, cm, rim, comps_m, lb_m, k0_m, _ = build_thm3_graph(
        rv_m, cv_m, fr_m, fc_m, 2, al_m, mutate_flgc_to_3cycle=True
    )
    ip_m = (
        tuple(f"T_{v}" if al_m[v] else f"F_{v}" for v in rv_m + cv_m)
        + tuple(f"Tb_{d}" if bit(k0_m, d) else f"Fb_{d}" for d in range(lb_m))
        + tuple(f"Tbp_{d}" if bit(k0_m, d) else f"Fbp_{d}" for d in range(lb_m))
        + ("FR_f", "FC_f", "a_0")
    )
    _, _, _, _, _, solve_m, _ = make_thm3_solver(gm, comps_m)
    gm_win, _, _ = solve_m(rim, ip_m)
    assert gm_win is False and gm_win != fs_m, "dynamic 3-cycle FLG_C mutation should break FormSAT simulation!"

    assert r_wins >= 5 and c_wins >= 5, f"poor balance: {r_wins}/{c_wins}"
    print(
        f"SUITE 3 PASS: {checked} FormSAT (tau,alpha) instances matched across R1C1/R2C1-multiArnold/R1C2 "
        f"(rob={r_wins}, cop={c_wins}), dynamic non-r_init={non_rinit_dynamic_checked}/16 + B1 regression, "
        f"max_SCC(G)={max_scc_seen}, vc_SCCs={vc_scc_sizes_seen}, dynamic FLG_C 3-cycle mutation caught"
    )


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_names = {"fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"fl" + "oat", "com" + "plex"}:
            raise AssertionError(f"forbidden constant: {node.value!r}")
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError(f"forbidden op: {type(node).__name__}")
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"forbidden name: {node.id}")
    print("AST_CLEAN_OK")


if __name__ == "__main__":
    suite_1_thm1()
    suite_2_thm2()
    suite_3_thm3()
    check_ast_clean()
    print("ALL SUITES PASS")
