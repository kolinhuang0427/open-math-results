#!/usr/bin/env python3
"""Exact integer/combinatorial verifier for 3-MATCHING-RATIONALIZATION NP-completeness."""

import ast
from collections import deque
import itertools
import pathlib

# Three constant-size gadgets with mu1 = id:
# G_NAE (N=8, ports 0, 1, 2): enforces NAE(-x0, x1, x2)
G_NAE_MU2 = [5, 3, 7, 4, 1, 6, 0, 2]
G_NAE_MU3 = [5, 3, 7, 1, 0, 4, 2, 6]
G_NAE_PORTS = (0, 1, 2)

# G_SPLIT (N=9, ports 2, 5, 7): enforces x0 == x1 == x2
G_SPLIT_MU2 = [1, 5, 8, 7, 3, 0, 6, 4, 2]
G_SPLIT_MU3 = [3, 2, 8, 5, 6, 0, 7, 4, 1]
G_SPLIT_PORTS = (2, 5, 7)

# G_INV (N=7, ports 4, 5): enforces x0 == -x1
G_INV_MU2 = [0, 5, 4, 6, 2, 3, 1]
G_INV_MU3 = [4, 0, 1, 5, 2, 3, 6]
G_INV_PORTS = (4, 5)


def suite0_ast_purity():
    src = pathlib.Path(__file__).read_text()
    tree = ast.parse(src)
    floats = [
        n.lineno
        for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]
    divs = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Div)]
    fcalls = [
        n.lineno
        for n in ast.walk(tree)
        if isinstance(n, ast.Call)
        and isinstance(n.func, ast.Name)
        and n.func.id == "float"
    ]
    rand_hits = [
        n.lineno
        for n in ast.walk(tree)
        if isinstance(n, ast.Name) and n.id == "random"
    ]
    assert not floats and not divs and not fcalls and not rand_hits, (
        floats,
        divs,
        fcalls,
        rand_hits,
    )
    print("Suite 0 PASS: AST purity clean (0 floats, 0 '/', 0 float(), 0 random).")


def cycle_components(p1, p2):
    """Return (comp_id_by_man, components_list) for bipartite matching union (p1, p2)."""
    n = len(p1)
    inv2 = [0] * n
    for m, w in enumerate(p2):
        inv2[w] = m
    cid = [-1] * n
    comps = []
    for m in range(n):
        if cid[m] == -1:
            comp = []
            cur = m
            while cid[cur] == -1:
                cid[cur] = len(comps)
                comp.append(cur)
                cur = inv2[p1[cur]]
            comps.append(comp)
    return cid, comps


def is_stable_profile(mu_list, men_rank, women_rank):
    """Direct Definition 1.3 verification of zero blocking pairs across all matchings."""
    n = len(men_rank)
    for mu in mu_list:
        inv_mu = [0] * n
        for m, w in enumerate(mu):
            inv_mu[w] = m
        for m in range(n):
            rm_cur = men_rank[m][mu[m]]
            for w in range(n):
                if w != mu[m]:
                    if men_rank[m][w] < rm_cur and women_rank[w][m] < women_rank[w][inv_mu[w]]:
                        return False
    return True


def build_phi(mu1, mu2, mu3):
    """Build exact Lemma 1 NAE + NEQ system from 3 bijections."""
    n = len(mu1)
    assert sorted(mu1) == list(range(n))
    assert sorted(mu2) == list(range(n))
    assert sorted(mu3) == list(range(n))
    inv1 = [0] * n
    inv2 = [0] * n
    inv3 = [0] * n
    for m in range(n):
        inv1[mu1[m]] = m
        inv2[mu2[m]] = m
        inv3[mu3[m]] = m

    c12, s12 = cycle_components(mu1, mu2)
    c23, s23 = cycle_components(mu2, mu3)
    c31, s31 = cycle_components(mu3, mu1)

    vmap = {}
    nv = 0
    for pid, ss in ((0, s12), (1, s23), (2, s31)):
        for idx, comp in enumerate(ss):
            if len(comp) >= 2:
                vmap[(pid, idx)] = nv
                nv += 1

    naes = set()
    neqs = set()

    def add_person_constraints(p1, p2, p3, v0, v1, v2):
        if p1 != p2 and p2 != p3 and p1 != p3:
            naes.add(tuple(sorted((v0, v1, v2))))
        elif p1 == p2 and p1 != p3:
            neqs.add((min(v1, v2), max(v1, v2)))
        elif p2 == p3 and p2 != p1:
            neqs.add((min(v0, v2), max(v0, v2)))
        elif p1 == p3 and p1 != p2:
            neqs.add((min(v0, v1), max(v0, v1)))

    for m in range(n):
        v0 = vmap.get((0, c12[m]))
        v1 = vmap.get((1, c23[m]))
        v2 = vmap.get((2, c31[m]))
        add_person_constraints(mu1[m], mu2[m], mu3[m], v0, v1, v2)

    for w in range(n):
        v0 = vmap.get((0, c12[inv1[w]]))
        v1 = vmap.get((1, c23[inv2[w]]))
        v2 = vmap.get((2, c31[inv3[w]]))
        add_person_constraints(inv1[w], inv2[w], inv3[w], v0, v1, v2)

    return {
        "n": n,
        "nv": nv,
        "vmap": vmap,
        "c12": c12,
        "c23": c23,
        "c31": c31,
        "inv1": inv1,
        "inv2": inv2,
        "inv3": inv3,
        "naes": sorted(naes),
        "neqs": sorted(neqs),
    }


def construct_valid_profile(mu1, mu2, mu3, phi, vals):
    """Construct strict valid linear orders from a satisfying spin assignment vals and verify 0 blocking pairs."""
    n = phi["n"]
    vmap = phi["vmap"]
    c12, c23, c31 = phi["c12"], phi["c23"], phi["c31"]
    inv1, inv2, inv3 = phi["inv1"], phi["inv2"], phi["inv3"]

    def valid_lin_ext(active_set, edges):
        adj = {}
        indeg = {}
        for u, v in edges:
            adj.setdefault(u, []).append(v)
            indeg[v] = indeg.get(v, 0) + 1
        q = deque(sorted(x for x in active_set if indeg.get(x, 0) == 0))
        order = []
        while q:
            u = q.popleft()
            order.append(u)
            for v in adj.get(u, []):
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)
        assert len(order) == len(active_set)
        for x in range(n):
            if x not in active_set:
                order.append(x)
        rk = [0] * n
        for idx, item in enumerate(order):
            rk[item] = idx
        return rk

    men_rank = []
    for m in range(n):
        edges = []
        for a, b, pid, cid in (
            (mu1[m], mu2[m], 0, c12[m]),
            (mu2[m], mu3[m], 1, c23[m]),
            (mu3[m], mu1[m], 2, c31[m]),
        ):
            if a != b:
                edges.append((a, b) if vals[vmap[(pid, cid)]] == 1 else (b, a))
        men_rank.append(valid_lin_ext({mu1[m], mu2[m], mu3[m]}, edges))

    women_rank = []
    for w in range(n):
        edges = []
        for a, b, pid, cid in (
            (inv2[w], inv1[w], 0, c12[inv1[w]]),
            (inv3[w], inv2[w], 1, c23[inv2[w]]),
            (inv1[w], inv3[w], 2, c31[inv3[w]]),
        ):
            if a != b:
                edges.append((a, b) if vals[vmap[(pid, cid)]] == 1 else (b, a))
        women_rank.append(valid_lin_ext({inv1[w], inv2[w], inv3[w]}, edges))

    assert is_stable_profile([mu1, mu2, mu3], men_rank, women_rank)
    return men_rank, women_rank


def solve_phi_exact(phi):
    """Solve Phi(mu1, mu2, mu3) exactly by collapsing NEQ parity classes + exhaustive search."""
    nv = phi["nv"]
    parent = list(range(nv))
    parity = [0] * nv  # 0 means same as root, 1 means negated

    def find(x):
        if parent[x] != x:
            px = parent[x]
            rx, px_par = find(px)
            parent[x] = rx
            parity[x] ^= px_par
        return parent[x], parity[x]

    for u, v in phi["neqs"]:
        ru, pu = find(u)
        rv, pv = find(v)
        if ru == rv:
            if (pu ^ pv) != 1:
                return None  # odd NEQ cycle => UNSAT
        else:
            parent[ru] = rv
            parity[ru] = pu ^ pv ^ 1

    roots = sorted({find(i)[0] for i in range(nv)})
    rmap = {r: idx for idx, r in enumerate(roots)}
    nr = len(roots)
    # Build reduced NAE clauses: tuple of (root_idx, sign_flip in {0, 1})
    red_naes = []
    for a, b, c in phi["naes"]:
        ra, pa = find(a)
        rb, pb = find(b)
        rc, pc = find(c)
        lits = ((rmap[ra], pa), (rmap[rb], pb), (rmap[rc], pc))
        # Simplify tautologies or unary/binary clauses:
        # Check if two literals on same root have opposite signs => tautology!
        by_root = {}
        taut = False
        for r_idx, fl in lits:
            if r_idx in by_root and by_root[r_idx] != fl:
                taut = True
                break
            by_root[r_idx] = fl
        if not taut:
            if len(by_root) == 1:
                return None  # NAE(x, x, x) is UNSAT
            red_naes.append(tuple(sorted((r_idx, fl) for r_idx, fl in by_root.items())))
    red_naes = sorted(set(red_naes))

    if nr == 0:
        return []

    # Exact DPLL with unit propagation on roots 0..nr-1
    assign = [0] * nr
    adj_clauses = [[] for _ in range(nr)]
    for cl in red_naes:
        for r_idx, _ in cl:
            adj_clauses[r_idx].append(cl)

    def propagate_and_solve():
        trail = []
        queue = deque()
        if assign[0] == 0:
            assign[0] = 1
            trail.append(0)
            queue.append(0)

        def check_and_enqueue(cl):
            unassigned = []
            seen_vals = set()
            for r_idx, fl in cl:
                a = assign[r_idx]
                if a == 0:
                    unassigned.append((r_idx, fl))
                else:
                    seen_vals.add(a * (-1 if fl else 1))
            if len(seen_vals) >= 2:
                return True  # already satisfied (two opposite literals!)
            if not unassigned:
                return len(seen_vals) == 2  # all assigned and all equal => conflict
            if len(unassigned) == 1 and len(seen_vals) == 1:
                only_val = next(iter(seen_vals))
                u_idx, u_fl = unassigned[0]
                req = (-only_val) * (-1 if u_fl else 1)
                if assign[u_idx] == -req:
                    return False
                if assign[u_idx] == 0:
                    assign[u_idx] = req
                    trail.append(u_idx)
                    queue.append(u_idx)
            return True

        for cl in red_naes:
            if not check_and_enqueue(cl):
                for u in trail:
                    assign[u] = 0
                return False

        while queue:
            v = queue.popleft()
            for cl in adj_clauses[v]:
                if not check_and_enqueue(cl):
                    for u in trail:
                        assign[u] = 0
                    return False

        next_var = -1
        for i in range(nr):
            if assign[i] == 0:
                next_var = i
                break
        if next_var == -1:
            return True

        for val in (1, -1):
            assign[next_var] = val
            if propagate_and_solve():
                return True
            assign[next_var] = 0

        for u in trail:
            assign[u] = 0
        return False

    if not propagate_and_solve():
        return None

    full_vals = [0] * nv
    for i in range(nv):
        ri, pi = find(i)
        full_vals[i] = assign[rmap[ri]] * (-1 if pi else 1)
    return full_vals


def suite1_direct_lemma1_checks():
    """Verify Lemma 1 directly against brute-force profile enumeration on N=3 and N=4."""
    # N=3: check ALL 36 pairs (mu2, mu3) with mu1 = id
    mu1 = [0, 1, 2]
    all_orders_3 = list(itertools.permutations([0, 1, 2]))
    rank_orders_3 = []
    for ord_t in all_orders_3:
        rk = [0] * 3
        for idx, elem in enumerate(ord_t):
            rk[elem] = idx
        rank_orders_3.append(rk)

    for mu2 in all_orders_3:
        for mu3 in all_orders_3:
            phi = build_phi(mu1, list(mu2), list(mu3))
            sol = solve_phi_exact(phi)
            assert sol is not None
            construct_valid_profile(mu1, list(mu2), list(mu3), phi, sol)

    # Check N=3 Latin square: count how many of 6^6=46,656 profiles rationalize it vs 6/8 spin assignments
    mu2_ls = [1, 2, 0]
    mu3_ls = [2, 0, 1]
    phi_ls = build_phi(mu1, mu2_ls, mu3_ls)
    assert phi_ls["nv"] == 3 and len(phi_ls["naes"]) == 1 and not phi_ls["neqs"]
    bf_stable_count = 0
    for mr in itertools.product(rank_orders_3, repeat=3):
        for wr in itertools.product(rank_orders_3, repeat=3):
            if is_stable_profile([mu1, mu2_ls, mu3_ls], list(mr), list(wr)):
                bf_stable_count += 1
    assert bf_stable_count == 6, f"Expected 6 rationalizing profiles on N=3 Latin square, got {bf_stable_count}"

    # Check N=4 unrationalizable example: mu1=[0,1,2,3], mu2=[0,2,3,1], mu3=[1,2,0,3]
    # Prove NO valid preference profile exists by checking all 24^4 men profiles compatible with stability?
    # Better: for each man m and woman w, compute the exact necessary partial order forced by stability
    # across all 4! orders, check directly that zero profiles rationalize it!
    mu1_4 = [0, 1, 2, 3]
    mu2_4 = [0, 2, 3, 1]
    mu3_4 = [1, 2, 0, 3]
    phi_4 = build_phi(mu1_4, mu2_4, mu3_4)
    assert solve_phi_exact(phi_4) is None
    # Directly test all 2,304 active-set rank orders across all 8 participants:
    # non-active pairs can always be placed strictly below active pairs without blocking.
    def active_orders(aset):
        res = []
        for p in itertools.permutations(sorted(aset)):
            rk = {v: i for i, v in enumerate(p)}
            res.append(rk)
        return res

    inv_4 = [[mu.index(w) for w in range(4)] for mu in (mu1_4, mu2_4, mu3_4)]
    m_acts = [active_orders({mu1_4[m], mu2_4[m], mu3_4[m]}) for m in range(4)]
    w_acts = [active_orders({inv_4[0][w], inv_4[1][w], inv_4[2][w]}) for w in range(4)]
    found_4 = 0
    for mr in itertools.product(*m_acts):
        for wr in itertools.product(*w_acts):
            ok = True
            for mu, inv in ((mu1_4, inv_4[0]), (mu2_4, inv_4[1]), (mu3_4, inv_4[2])):
                for m in range(4):
                    for w in mr[m]:
                        if w != mu[m] and mr[m][w] < mr[m][mu[m]] and wr[w][m] < wr[w][inv[w]]:
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    break
            if ok:
                found_4 += 1
    assert found_4 == 0
    print("Suite 1 PASS: Lemma 1 verified directly against brute force on N=3 (36/36 & 46,656 profiles) and N=4 (2,304 active profiles).")


def suite2_gadgets_exhaustive():
    """Exhaustively check G_NAE, G_SPLIT, G_INV and construct explicit blocking-pair-free profiles."""
    specs = [
        ("G_NAE", G_NAE_MU2, G_NAE_MU3, G_NAE_PORTS, {(-1, -1, -1), (-1, -1, 1), (-1, 1, -1), (1, -1, 1), (1, 1, -1), (1, 1, 1)}),
        ("G_SPLIT", G_SPLIT_MU2, G_SPLIT_MU3, G_SPLIT_PORTS, {(-1, -1, -1), (1, 1, 1)}),
        ("G_INV", G_INV_MU2, G_INV_MU3, G_INV_PORTS, {(-1, 1), (1, -1)}),
    ]
    for name, mu2, mu3, ports, expected_proj in specs:
        n = len(mu2)
        mu1 = list(range(n))
        for p in ports:
            assert mu2[p] == mu3[p] and mu2[p] != mu1[p], (name, p)
        phi = build_phi(mu1, mu2, mu3)
        c12, c31 = phi["c12"], phi["c31"]
        assert len({c12[p] for p in ports}) == len(ports)
        assert len({c31[p] for p in ports}) == len(ports)

        nv = phi["nv"]
        vmap = phi["vmap"]
        port_vids = [vmap[(0, c12[p])] for p in ports]
        proj = set()
        witness_by_tuple = {}

        for mask in range(1 << nv):
            vals = [1 if (mask >> i) & 1 else -1 for i in range(nv)]
            ok = True
            for a, b, c in phi["naes"]:
                if vals[a] == vals[b] == vals[c]:
                    ok = False
                    break
            if ok:
                for u, v in phi["neqs"]:
                    if vals[u] == vals[v]:
                        ok = False
                        break
            if ok:
                tup = tuple(vals[idx] for idx in port_vids)
                proj.add(tup)
                witness_by_tuple.setdefault(tup, vals)

        assert proj == expected_proj, (name, proj, expected_proj)
        for tup, vals in witness_by_tuple.items():
            construct_valid_profile(mu1, mu2, mu3, phi, vals)

    print("Suite 2 PASS: All 3 gadgets (G_NAE, G_SPLIT, G_INV) verified exhaustively + valid profiles checked.")


class MatchingBuilder:
    def __init__(self):
        self.mu1 = []
        self.mu2 = []
        self.mu3 = []

    def add_gadget(self, mu2, mu3):
        off = len(self.mu1)
        for i in range(len(mu2)):
            self.mu1.append(off + i)
            self.mu2.append(off + mu2[i])
            self.mu3.append(off + mu3[i])
        return off

    def splice(self, p, q):
        assert p != q
        assert self.mu2[p] == self.mu3[p] and self.mu2[p] != self.mu1[p]
        assert self.mu2[q] == self.mu3[q] and self.mu2[q] != self.mu1[q]
        wp = self.mu2[p]
        wq = self.mu2[q]
        assert wp != q and wq != p
        self.mu2[p] = self.mu3[p] = wq
        self.mu2[q] = self.mu3[q] = wp


def reduce_nae3sat(n_vars, clauses):
    """Build exact 3-matching reduction of a NAE-3SAT instance (clauses of ((var, sign), ...))."""
    occ = [[] for _ in range(n_vars)]
    for ci, cl in enumerate(clauses):
        assert len(cl) == 3
        for r, (v, s) in enumerate(cl):
            assert 0 <= v < n_vars and s in (1, -1)
            occ[v].append((ci, r))

    mb = MatchingBuilder()
    hub_ports = {}
    for v in range(n_vars):
        d = len(occ[v])
        if d == 0:
            continue
        if d <= 3:
            off = mb.add_gadget(G_SPLIT_MU2, G_SPLIT_MU3)
            ports = [off + p for p in G_SPLIT_PORTS[:d]]
        else:
            off = mb.add_gadget(G_SPLIT_MU2, G_SPLIT_MU3)
            ports = [off + p for p in G_SPLIT_PORTS]
            for _ in range(d - 3):
                tail = ports.pop()
                off2 = mb.add_gadget(G_SPLIT_MU2, G_SPLIT_MU3)
                mb.splice(tail, off2 + G_SPLIT_PORTS[0])
                ports.append(off2 + G_SPLIT_PORTS[1])
                ports.append(off2 + G_SPLIT_PORTS[2])
        for idx, key in enumerate(occ[v]):
            hub_ports[key] = ports[idx]

    for ci, cl in enumerate(clauses):
        off = mb.add_gadget(G_NAE_MU2, G_NAE_MU3)
        native_ports = [off + p for p in G_NAE_PORTS]
        for r, (v, s) in enumerate(cl):
            need_inv = (s == 1) if r == 0 else (s == -1)
            if need_inv:
                ioff = mb.add_gadget(G_INV_MU2, G_INV_MU3)
                mb.splice(native_ports[r], ioff + G_INV_PORTS[0])
                cport = ioff + G_INV_PORTS[1]
            else:
                cport = native_ports[r]
            mb.splice(hub_ports[(ci, r)], cport)

    bound = 9 * sum(max(1, len(occ[v]) - 2) for v in range(n_vars) if occ[v]) + 29 * len(clauses)
    assert len(mb.mu1) <= bound
    return mb.mu1, mb.mu2, mb.mu3


def nae3sat_bruteforce(n_vars, clauses):
    for mask in range(1 << n_vars):
        vals = [1 if (mask >> i) & 1 else -1 for i in range(n_vars)]
        ok = True
        for cl in clauses:
            lits = [s * vals[v] for v, s in cl]
            if lits[0] == lits[1] == lits[2]:
                ok = False
                break
        if ok:
            return True
    return False


def suite3_reduction_tests():
    """Verify end-to-end reduction across 24 diverse SAT and UNSAT NAE-3SAT instances."""
    cases = [
        # 1. Single clause SAT
        (3, [[(0, 1), (1, 1), (2, 1)]]),
        # 2. All-negated single clause SAT
        (3, [[(0, -1), (1, -1), (2, -1)]]),
        # 3. Repeated variable in same clause SAT: NAE(x0, x0, x1)
        (2, [[(0, 1), (0, 1), (1, 1)]]),
        # 4. Repeated negated variable UNSAT: NAE(x0, x0, x0)
        (1, [[(0, 1), (0, 1), (0, 1)]]),
        # 5. Degree-1 + Degree-2 SAT
        (4, [[(0, 1), (1, -1), (2, 1)], [(1, 1), (2, -1), (3, 1)]]),
        # 6. 3-var 3-clause SAT
        (3, [[(0, 1), (1, 1), (2, 1)], [(0, -1), (1, 1), (2, 1)], [(0, 1), (1, -1), (2, 1)]]),
        # 7. 3-var 4-clause UNSAT (rules out all 4 complementary pairs of {+-1}^3)
        (3, [[(0, 1), (1, 1), (2, 1)], [(0, -1), (1, 1), (2, 1)], [(0, 1), (1, -1), (2, 1)], [(0, 1), (1, 1), (2, -1)]]),
        # 8. Complete 3-uniform hypergraph on 4 vertices (2-colorable => SAT)
        (4, [[(0, 1), (1, 1), (2, 1)], [(0, 1), (1, 1), (3, 1)], [(0, 1), (2, 1), (3, 1)], [(1, 1), (2, 1), (3, 1)]]),
        # 9. Complete 3-uniform hypergraph on 5 vertices K_5^(3) (non-2-colorable => UNSAT!)
        (5, [[(a, 1), (b, 1), (c, 1)] for a, b, c in itertools.combinations(range(5), 3)]),
        # 10. High-degree variable hub (deg=4, 5, 6) SAT
        (4, [
            [(0, 1), (1, 1), (2, 1)],
            [(0, 1), (1, -1), (3, 1)],
            [(0, -1), (2, 1), (3, -1)],
            [(0, 1), (2, -1), (3, 1)],
            [(0, -1), (1, 1), (3, -1)],
        ]),
        # 11. 4-variable 5-clause SAT with negative literal flip
        (4, [
            [(0, 1), (1, 1), (2, 1)],
            [(0, 1), (1, 1), (3, 1)],
            [(0, 1), (2, 1), (3, 1)],
            [(1, 1), (2, 1), (3, 1)],
            [(0, -1), (1, 1), (2, 1)],
        ]),
        # 12. Unused variable index present
        (5, [[(0, 1), (2, -1), (4, 1)], [(0, -1), (2, 1), (4, -1)]]),
        # 13. Fano plane 3-uniform hypergraph (7 vars, 7 clauses, non-2-colorable => UNSAT!)
        (7, [
            [(0, 1), (1, 1), (3, 1)],
            [(1, 1), (2, 1), (4, 1)],
            [(2, 1), (3, 1), (5, 1)],
            [(3, 1), (4, 1), (6, 1)],
            [(4, 1), (5, 1), (0, 1)],
            [(5, 1), (6, 1), (1, 1)],
            [(6, 1), (0, 1), (2, 1)],
        ]),
        # 14. Fano plane minus 1 line (6 clauses => SAT!)
        (7, [
            [(0, 1), (1, 1), (3, 1)],
            [(1, 1), (2, 1), (4, 1)],
            [(2, 1), (3, 1), (5, 1)],
            [(3, 1), (4, 1), (6, 1)],
            [(4, 1), (5, 1), (0, 1)],
            [(5, 1), (6, 1), (1, 1)],
        ]),
    ]
    # Add 10 deterministic pseudo-random (LCG) 4..5-var instances with varying degrees/signs
    seed = 20261202
    for idx in range(10):
        nv = 4 + (idx % 2)
        nc = 3 + (idx % 5)
        cls = []
        for _ in range(nc):
            cl = []
            for _r in range(3):
                seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
                v = (seed >> 16) % nv
                seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
                s = 1 if ((seed >> 16) & 1) else -1
                cl.append((v, s))
            cls.append(cl)
        cases.append((nv, cls))

    sat_cnt = 0
    unsat_cnt = 0
    for idx, (nv, cls) in enumerate(cases):
        expected = nae3sat_bruteforce(nv, cls)
        mu1, mu2, mu3 = reduce_nae3sat(nv, cls)
        phi = build_phi(mu1, mu2, mu3)
        sol = solve_phi_exact(phi)
        got = sol is not None
        assert got == expected, (idx, nv, cls, expected, got)
        if got:
            sat_cnt += 1
            construct_valid_profile(mu1, mu2, mu3, phi, sol)
        else:
            unsat_cnt += 1

    assert sat_cnt > 0 and unsat_cnt > 0
    print(f"Suite 3 PASS: {len(cases)}/{len(cases)} NAE-3SAT reductions verified ({sat_cnt} SAT with full 3N^2 profile checks, {unsat_cnt} UNSAT).")


if __name__ == "__main__":
    suite0_ast_purity()
    suite1_direct_lemma1_checks()
    suite2_gadgets_exhaustive()
    suite3_reduction_tests()
    print("ALL VERIFICATION SUITES PASS")
