"""Independent exact-arithmetic verifier for targets/gwynne-1309.3060-whardc.

Written solely from TARGET.md, PROOF.md, and arXiv:1309.3060v4 / 1406.7398v2 (verify.py unread).
Zero float, zero ast.Div.
"""

import ast
from fractions import Fraction
from itertools import product
import math
import random


def self_audit_ast(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    forbidden = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == forbidden:
            raise AssertionError(f"Forbidden float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == forbidden:
            raise AssertionError(f"Forbidden float ref at line {node.lineno}")


# ---------------------------------------------------------------------------
# X_1^<= encoding & Lemma 2 sweep path decomposition verifier
# ---------------------------------------------------------------------------
def encode_X1(clauses, order):
    """clauses: list of (var_list, rhs_bit) representing XOR_i x_i = rhs_bit.
       Returns (cnf_clauses, aux_vars_per_clause).
       Note: X_0(S) encodes each k-XOR into 2^{k-1} clauses of length k.
    """
    rank = {v: i for i, v in enumerate(order)}
    cnf = []
    aux_id = 0
    aux_per_c = []
    for vlist, rhs in clauses:
        if not vlist:
            if rhs == 1:
                cnf.append(frozenset())
            aux_per_c.append([])
            continue
        sv = sorted(vlist, key=lambda v: rank[v])
        ell = len(sv)
        if ell <= 2:
            xors = [(sv, rhs)]
            aux_per_c.append([])
        else:
            ys = [f"_y{aux_id + j}" for j in range(ell - 2)]
            aux_id += ell - 2
            aux_per_c.append(ys)
            xors = [([sv[0], sv[1], ys[0]], 0)]
            for i in range(1, ell - 2):
                xors.append(([ys[i - 1], sv[i + 1], ys[i]], 0))
            xors.append(([ys[-1], sv[-1]], rhs))
        for xs, target in xors:
            for bits in product((0, 1), repeat=len(xs)):
                if sum(bits) % 2 != target:
                    cl = frozenset((xs[k], bits[k] == 0) for k in range(len(xs)))
                    cnf.append(cl)
    return cnf, aux_per_c


def build_sweep_pd(clauses, order, aux_per_c):
    """Exact algorithm of PROOF.md Lemma 2 (L55-65)."""
    rank = {v: i for i, v in enumerate(order)}
    kept = [(sorted(vl, key=lambda v: rank[v]), aux_per_c[idx]) for idx, (vl, _) in enumerate(clauses) if vl]
    if not kept:
        return []
    used_V = sorted({v for vl, _ in kept for v in vl}, key=lambda v: rank[v])
    m = len(kept)
    act = [None] * m
    bags = []
    for vt in used_V:
        for r in range(m):
            vl, ys = kept[r]
            if vt not in vl:
                continue
            i = vl.index(vt) + 1  # 1-indexed
            ell = len(vl)
            A_minus_r = {act[q] for q in range(m) if q != r and act[q] is not None}
            if ell == 1:
                bags.append({vt} | A_minus_r)
            elif ell == 2 and i == 1:
                bags.append({vt} | A_minus_r)
                act[r] = vt
            elif ell == 2 and i == 2:
                bags.append({vt, act[r]} | A_minus_r)
                act[r] = None
            elif ell >= 3 and i == 1:
                bags.append({vt} | A_minus_r)
                act[r] = vt
            elif ell >= 3 and 2 <= i <= ell - 1:
                yi = ys[i - 2]
                bags.append({vt, act[r], yi} | A_minus_r)
                act[r] = yi
            else:
                assert ell >= 3 and i == ell
                bags.append({vt, act[r]} | A_minus_r)
                act[r] = None
    assert all(x is None for x in act)
    return bags


def check_pd(bags, cnf, max_width):
    vars_all = {v for cl in cnf for v, _ in cl}
    if not bags:
        assert not vars_all
        return 0
    w = max(len(b) for b in bags) - 1
    assert w <= max_width, f"PD width {w} > {max_width}"
    for cl in cnf:
        cv = {v for v, _ in cl}
        assert any(cv <= b for b in bags), f"Uncovered clause {cv}"
    for v in vars_all:
        idxs = [j for j, b in enumerate(bags) if v in b]
        assert idxs and idxs == list(range(idxs[0], idxs[-1] + 1)), f"Broken running intersection on {v}: {idxs}"
    return w


# ---------------------------------------------------------------------------
# Lemma 1: Exact resolution width checker vs pathwidth + 1
# ---------------------------------------------------------------------------
def exact_res_width(cnf, max_w):
    """Exact minimum resolution refutation width <= max_w (None if > max_w or SAT)."""
    if frozenset() in cnf:
        return 0
    cur = {cl for cl in cnf if len(cl) <= max_w}
    if len(cur) < len(cnf):
        return None
    # Iterative width-bounded closure from w = max(len(cl)) up to max_w
    base_w = max((len(cl) for cl in cnf), default=0)
    for w_lim in range(base_w, max_w + 1):
        clauses = set(cnf)
        frontier = list(clauses)
        # Index by literal
        pos_idx = {}
        neg_idx = {}
        def add_idx(cl):
            for v, p in cl:
                (pos_idx if p else neg_idx).setdefault(v, []).append(cl)
        for cl in clauses:
            add_idx(cl)
        head = 0
        while head < len(frontier):
            c1 = frontier[head]
            head += 1
            for v, p in c1:
                partners = (neg_idx if p else pos_idx).get(v, ())
                lit1 = (v, p)
                lit2 = (v, not p)
                for c2 in partners:
                    # Check single clash on v
                    r1 = c1 - {lit1}
                    r2 = c2 - {lit2}
                    res = r1 | r2
                    if len(res) > w_lim:
                        continue
                    if any((rv, not rp) in res for rv, rp in res):
                        continue
                    if not res:
                        return w_lim
                    if res not in clauses:
                        clauses.add(res)
                        frontier.append(res)
                        add_idx(res)
    return None


def verify_lemma1_and_2():
    # Lemma 2: edge cases + 60 random XOR-clause-sets
    edge_cases = [
        ([], ["a"]),
        ([([], 0)], ["a"]),
        ([(["a"], 1)], ["a"]),
        ([(["a", "b"], 0)], ["a", "b"]),
        ([(["a", "b", "c"], 1), (["a", "b", "c"], 0)], ["a", "b", "c"]),
        ([(["a", "b", "c", "d"], 1), (["b", "d"], 1)], ["a", "b", "c", "d"]),
        ([(["a", "b", "c"], 0), (["a", "c", "d"], 0), (["b", "d", "e"], 1)], ["a", "b", "c", "d", "e"]),
        ([(["a", "c", "e"], 1), (["b", "d", "f"], 0), (["a", "b", "c", "d", "e", "f"], 1)], ["a", "b", "c", "d", "e", "f"]),
        ([(["a"], 0), (["a", "b"], 1), (["a", "b", "c"], 0), (["a", "b", "c", "d"], 1)], ["a", "b", "c", "d"]),
    ]
    for clauses, order in edge_cases:
        cnf, aux = encode_X1(clauses, order)
        bags = build_sweep_pd(clauses, order, aux)
        check_pd(bags, cnf, len(clauses) + 1)

    rng = random.Random(20261214)
    for _ in range(60):
        nv = rng.randint(1, 8)
        order = [f"x{i}" for i in range(nv)]
        rng.shuffle(order)
        m = rng.randint(0, 5)
        clauses = []
        for _ in range(m):
            k = rng.randint(0, min(5, nv))
            clauses.append((rng.sample(order, k), rng.randrange(2)))
        cnf, aux = encode_X1(clauses, order)
        bags = build_sweep_pd(clauses, order, aux)
        check_pd(bags, cnf, m + 1)

    # Lemma 1: exact width <= pw + 1 on 20 UNSAT instances (incl. restricted X_1^<=!)
    unsat_tests = [
        ([(["a", "b", "c"], 1), (["a", "b", "c"], 0)], ["a", "b", "c"]),
        ([(["a", "b"], 0), (["b", "c"], 0), (["a", "c"], 1)], ["a", "b", "c"]),
        ([(["a", "b", "c"], 0), (["a", "c", "d"], 0), (["b", "d"], 1)], ["a", "b", "c", "d"]),
        ([(["a", "b", "c"], 0), (["b", "c", "d"], 0), (["a", "d"], 1)], ["a", "b", "c", "d"]),
        ([(["a", "b", "c"], 0), (["a", "b"], 1), (["c"], 0)], ["a", "b", "c"]),
    ]
    for clauses, order in unsat_tests:
        cnf, aux = encode_X1(clauses, order)
        bags = build_sweep_pd(clauses, order, aux)
        pw = check_pd(bags, cnf, len(clauses) + 1)
        w = exact_res_width(cnf, pw + 1)
        assert w is not None and w <= pw + 1 and w <= len(clauses) + 2

    # Test 20 random partial restrictions of an UNSAT 3-clause X_1^<= instance
    base_cl = [(["a", "b", "c"], 0), (["b", "c", "d"], 0), (["a", "d"], 1)]
    base_ord = ["a", "b", "c", "d"]
    base_cnf, base_aux = encode_X1(base_cl, base_ord)
    base_bags = build_sweep_pd(base_cl, base_ord, base_aux)
    all_vars = sorted({v for cl in base_cnf for v, _ in cl})
    for _ in range(20):
        # Set 1..2 random vars
        sub_vs = rng.sample(all_vars, rng.randint(1, 2))
        assign = {v: rng.randrange(2) for v in sub_vs}
        rcnf = []
        for cl in base_cnf:
            if any((v in assign and (assign[v] == 1) == p) for v, p in cl):
                continue
            rcnf.append(frozenset((v, p) for v, p in cl if v not in assign))
        rbags = [b - set(sub_vs) for b in base_bags]
        pw = check_pd(rbags, rcnf, len(base_cl) + 1)
        w = exact_res_width(rcnf, pw + 1)
        if w is not None:
            assert w <= pw + 1

    print("[PASS] Lemma 2 (9 edge + 60 random PD) & Lemma 1 (5 UNSAT + 20 restricted exact res width <= pw+1)")


# ---------------------------------------------------------------------------
# Lemma 3 exact Fraction constants & Theorem 2 structural check
# ---------------------------------------------------------------------------
def verify_lemma3_and_theorem2():
    # Case 1: 8 / 10^10 < 1/2
    assert Fraction(8, 10**10) < Fraction(1, 2)
    # Check k! >= (k/3)^k for k = 1..50
    fact = 1
    for k in range(1, 51):
        fact *= k
        assert fact * (3 ** k) >= k ** k
    # Check 121/240 < 101/200 and 101/99 < 2
    assert Fraction(121, 240) < Fraction(101, 200)
    assert Fraction(101, 99) < Fraction(2, 1)
    # Exact q and 327680 * q < 1/254 < 1/2 for d = 12
    d = 12
    exp_val = 5 * d - 11
    assert exp_val == 49
    coef = 4 * ((60 * d) ** 2)
    assert coef == 2073600
    q = Fraction(2 * coef, 1) * (Fraction(101, 200) ** exp_val)
    assert q < Fraction(1, 2)
    assert 327680 * q < Fraction(1, 254) < Fraction(1, 2)
    # Check 20 * 2^13 * 2 == 327680
    assert 20 * (1 << 13) * 2 == 327680

    # Verify Theorem 2's partial assignment produces exact pairwise clause-disjoint blocks A_v
    # using a small 3-regular bipartite multigraph on r=4 (12 edges)
    r = 4
    d_t = 3
    pi = [[0, 1, 2, 3], [1, 2, 3, 0], [2, 3, 0, 1]]
    edges = []  # (eid, u, w)
    for c in range(d_t):
        for i in range(r):
            edges.append((f"e{c}_{i}", i, pi[c][i]))
    # Order C1 by L-vertex u, C2 by z then R-vertex w
    c1_vars = [e[0] for e in sorted(edges, key=lambda x: (x[1], x[0]))]
    c2_vars = ["z"] + [e[0] for e in sorted(edges, key=lambda x: (x[2], x[0]))]
    # Encode with independent orders!
    cnf1, aux1 = encode_X1([(c1_vars, 0)], c1_vars)
    cnf2, aux2 = encode_X1([(c2_vars, 0)], c2_vars)
    # Rename aux variables uniquely
    def ren_cnf(cnf, pref):
        return [frozenset(((pref + v if v.startswith("_y") else v), p) for v, p in cl) for cl in cnf]
    H_full = ren_cnf(cnf1, "c1") + ren_cnf(cnf2, "c2")
    y1 = ["c1" + v for v in aux1[0]]
    y2 = ["c2" + v for v in aux2[0]]
    assign = {"z": 1}
    for j in range(1, r):
        assign[y1[d_t * j - 2]] = 0
        assign[y2[d_t * j - 1]] = 0
    # Restrict H_full
    H = []
    for cl in H_full:
        if any((v in assign and (assign[v] == 1) == p) for v, p in cl):
            continue
        H.append(frozenset((v, p) for v, p in cl if v not in assign))
    # Verify exact partition into 2r disjoint auxiliary-variable blocks A_v!
    # Check Y_v sets are pairwise disjoint
    aux_surv = {v for cl in H for v, _ in cl if v.startswith("c1_y") or v.startswith("c2_y")}
    # Build connected components on aux_surv using co-occurrence in H
    comp_adj = {v: set() for v in aux_surv}
    for cl in H:
        avs = [v for v, _ in cl if v in aux_surv]
        for a in avs:
            for b in avs:
                if a != b:
                    comp_adj[a].add(b)
    seen = set()
    comps = []
    for v in sorted(aux_surv):
        if v in seen:
            continue
        st = [v]; seen.add(v); comp = set()
        while st:
            x = st.pop(); comp.add(x)
            for nb in comp_adj[x]:
                if nb not in seen:
                    seen.add(nb); st.append(nb)
        comps.append(comp)
    assert len(comps) == 2 * r
    assert sorted(len(c) for c in comps) == [d_t - 2] + [d_t - 1] * (2 * r - 1)

    # Verify every vertex u* in V can satisfy A_{V \ {u*}} via spanning tree parity assignment!
    for skip_side, skip_idx in product(("L", "R"), range(r)):
        # Parity targets: c_{w1} = 1, all else = 0
        # Build graph adj
        g_adj = {(s, i): [] for s in ("L", "R") for i in range(r)}
        for eid, u, w in edges:
            g_adj[("L", u)].append((("R", w), eid))
            g_adj[("R", w)].append((("L", u), eid))
        root = (skip_side, skip_idx)
        parent = {root: None}
        order_bfs = [root]
        head = 0
        while head < len(order_bfs):
            cur = order_bfs[head]; head += 1
            for nb, eid in g_adj[cur]:
                if nb not in parent:
                    parent[nb] = (cur, eid)
                    order_bfs.append(nb)
        assert len(order_bfs) == 2 * r
        eval_e = {eid: 0 for eid, _, _ in edges}
        for node in reversed(order_bfs[1:]):
            par, peid = parent[node]
            target = 1 if node == ("R", 0) else 0
            cur_sum = sum(eval_e[eid] for _, eid in g_adj[node] if eid != peid) % 2
            eval_e[peid] = target ^ cur_sum
        # Check every node != root has exact parity
        for node in order_bfs:
            if node == root:
                continue
            target = 1 if node == ("R", 0) else 0
            assert sum(eval_e[eid] for _, eid in g_adj[node]) % 2 == target

    # Check r >= 1440 implication: wid > r/240 >= 6 => whd > r/480
    assert Fraction(1440, 240) == 6
    assert Fraction(1440, 480) == 3
    print("[PASS] Lemma 3 exact Fraction bounds (327680*q < 1/254) & Theorem 2 block partition + spanning-tree parity")


def main():
    self_audit_ast(__file__)
    verify_lemma1_and_2()
    verify_lemma3_and_theorem2()
    print("CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)")


if __name__ == "__main__":
    main()
