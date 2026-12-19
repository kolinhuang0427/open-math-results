"""Independent exact-arithmetic verifier for targets/gwynne-1406.7398-whdtwx1.

Written strictly from TARGET.md, PROOF.md, and arXiv:1406.7398v2 (main.tex)
without reading the author's verify.py. Uses exact integer arithmetic only
(no float, no ast.Div).
"""

import ast
import itertools
import random
from collections import deque


def check_no_float_or_div(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    banned = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned:
            raise AssertionError(f"Forbidden {banned} constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == banned:
            raise AssertionError(f"Forbidden {banned} reference at line {node.lineno}")


def build_Fkk(k):
    """Build F_{k,k} in column-major variable order from PROOF.md Section 1."""
    assert k >= 4
    def var_id(i, j):
        # 1 <= i, j <= k -> 1..k^2 column-major
        return (j - 1) * k + i

    clauses = []
    for i in range(1, k + 1):
        lits = []
        for j in range(1, k + 1):
            if i == 1:
                pair = [var_id(1, j), var_id(k, j)]
            elif 2 <= i <= k - 1:
                pair = [var_id(i - 1, j), var_id(i, j)]
            else:  # i == k
                if j == 1:
                    pair = [var_id(k - 1, 1), -var_id(k, 1)]
                else:
                    pair = [var_id(k - 1, j), var_id(k, j)]
            assert abs(pair[0]) < abs(pair[1])
            lits.extend(pair)
        # Strictly increasing variable order!
        for t in range(len(lits) - 1):
            assert abs(lits[t]) < abs(lits[t + 1])
        assert len(lits) == 2 * k
        clauses.append(lits)
    return clauses


def verify_lemma1_td(k, clauses):
    """Build and verify the exact width-2 tree decomposition of B(F_{k,k}) + C_4 subgraph."""
    # Check C_4 subgraph: {C1, C2, x_{1,1}, x_{1,2}}
    c1_vars = {abs(x) for x in clauses[0]}
    c2_vars = {abs(x) for x in clauses[1]}
    assert 1 in c1_vars and 1 in c2_vars
    assert (k + 1) in c1_vars and (k + 1) in c2_vars
    # Check distinct clauses and clash-free
    assert len({frozenset(c) for c in clauses}) == k
    for c in clauses:
        assert len({abs(x) for x in c}) == len(c)

    # Build tree decomposition
    bags = {}
    t_adj = {}
    def add_bag(name, content):
        assert len(content) == 3
        bags[name] = frozenset(content)
        t_adj[name] = []
    def add_edge(a, b):
        t_adj[a].append(b)
        t_adj[b].append(a)

    for i in range(2, k):
        add_bag(("P", i), [("C", 1), ("C", i), ("C", i + 1)])
    for i in range(2, k - 1):
        add_edge(("P", i), ("P", i + 1))

    for i in range(1, k + 1):
        nxt_c = (i % k) + 1
        for j in range(1, k + 1):
            vid = (j - 1) * k + i
            lname = ("L", i, j)
            add_bag(lname, [("C", i), ("C", nxt_c), ("X", vid)])
            if i == 1:
                add_edge(lname, ("P", 2))
            elif 2 <= i <= k - 1:
                add_edge(lname, ("P", i))
            else:
                add_edge(lname, ("P", k - 1))

    # Verify T is a tree
    n_t = len(bags)
    e_t2 = sum(len(ns) for ns in t_adj.values())
    assert e_t2 == 2 * (n_t - 1)
    root = ("P", 2)
    seen = {root}
    q = deque([root])
    while q:
        u = q.popleft()
        for w in t_adj[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    assert len(seen) == n_t

    # Verify all incidence edges covered
    all_nodes = {("C", i) for i in range(1, k + 1)}
    for i, c in enumerate(clauses, start=1):
        for lit in c:
            vnode = ("X", abs(lit))
            cnode = ("C", i)
            all_nodes.add(vnode)
            assert any(vnode in b and cnode in b for b in bags.values())

    # Verify running intersection for EVERY node in B(F_{k,k})
    for nd in all_nodes:
        sub = {bn for bn, b in bags.items() if nd in b}
        assert len(sub) >= 1
        s0 = next(iter(sub))
        vis = {s0}
        dq = deque([s0])
        while dq:
            u = dq.popleft()
            for w in t_adj[u]:
                if w in sub and w not in vis:
                    vis.add(w)
                    dq.append(w)
        assert vis == sub


def x0_clauses(lits):
    """Exact CNF X_0(C) enforcing XOR_{l in lits} l == 0 (even parity).
    A clause falsifies assignment iff all its literals are false; forbid every assignment
    with odd number of true literals in lits!
    """
    r = len(lits)
    out = []
    for vals in itertools.product((0, 1), repeat=r):
        if sum(vals) % 2 == 1:
            # Forbid lits[p] == vals[p] for all p -> clause has -lits[p] if vals[p]==1 else lits[p]
            cl = frozenset((-lits[p] if vals[p] == 1 else lits[p]) for p in range(r))
            out.append(cl)
    assert len(out) == (1 << (r - 1))
    return out


def eval_cnf_clauses(clauses, assign):
    for cl in clauses:
        ok = False
        for lit in cl:
            v = abs(lit)
            bit = assign[v]
            if (lit > 0 and bit == 1) or (lit < 0 and bit == 0):
                ok = True
                break
        if not ok:
            return False
    return True


def build_x1_and_blocks(k, clauses):
    """Build X_1^<=(F_{k,k}) strictly from def:1softxor and verify decomposition into A_v."""
    next_aux = k * k + 1
    all_cnf = []
    A_blocks = {}
    Z_vars = {}
    h_vars = {}
    for i, c in enumerate(clauses, start=1):
        n = len(c)
        assert n == 2 * k and n >= 8
        ys = {}
        for p in range(2, n):
            ys[p] = next_aux
            next_aux += 1
        # Literal def:1softxor constraints:
        #   {x1, x2, y2}, {y_{p-1}, x_p, y_p} (p=3..n-1), {y_{n-1}, x_n}
        x1_cls = []
        # Step p=2: {c[0], c[1], y2}
        blk1 = x0_clauses([c[0], c[1], ys[2]])
        A_blocks[(i, 1)] = blk1
        Z_vars[(i, 1)] = set()
        h_vars[(i, 1)] = ys[2]
        x1_cls.extend(blk1)
        for j in range(2, k):
            # y_{2j-2}=h_{i,j-1}, x_{2j-1}=a_{i,j}, y_{2j-1}=z_{i,j}
            # y_{2j-1}=z_{i,j}, x_{2j}=b_{i,j}, y_{2j}=h_{i,j}
            p_a = 2 * j - 1
            p_b = 2 * j
            blkj = x0_clauses([ys[p_a - 1], c[p_a - 1], ys[p_a]]) + x0_clauses([ys[p_a], c[p_b - 1], ys[p_b]])
            A_blocks[(i, j)] = blkj
            Z_vars[(i, j)] = {ys[p_a]}
            h_vars[(i, j)] = ys[p_b]
            x1_cls.extend(blkj)
        # j == k: {y_{2k-2}, x_{2k-1}, y_{2k-1}}, {y_{2k-1}, x_{2k}}
        p_a = 2 * k - 1
        blkk = x0_clauses([ys[p_a - 1], c[p_a - 1], ys[p_a]]) + x0_clauses([ys[p_a], c[2 * k - 1]])
        A_blocks[(i, k)] = blkk
        Z_vars[(i, k)] = {ys[p_a]}
        x1_cls.extend(blkk)
        all_cnf.extend(x1_cls)

    assert len(all_cnf) == k * (8 * k - 6)
    assert next_aux - 1 == 3 * k * k - 2 * k
    assert all(len(cl) <= 3 for cl in all_cnf)
    # Check pairwise disjointness of Z_v and edge variables
    seen_z = set()
    edge_set = set(range(1, k * k + 1)) | set(h_vars.values())
    for zs in Z_vars.values():
        assert not (zs & seen_z)
        assert not (zs & edge_set)
        seen_z |= zs
    return all_cnf, A_blocks, Z_vars, h_vars


def verify_star_and_spanning_tree(k, clauses, A_blocks, Z_vars, h_vars):
    # Build cylinder grid G_k edges
    edges = []
    inc = {(i, j): [] for i in range(1, k + 1) for j in range(1, k + 1)}
    for i in range(1, k + 1):
        ni = (i % k) + 1
        for j in range(1, k + 1):
            vid = (j - 1) * k + i
            edges.append((vid, (i, j), (ni, j)))
            inc[(i, j)].append(vid)
            inc[(ni, j)].append(vid)
    for i in range(1, k + 1):
        for j in range(1, k):
            hid = h_vars[(i, j)]
            edges.append((hid, (i, j), (i, j + 1)))
            inc[(i, j)].append(hid)
            inc[(i, j + 1)].append(hid)
    # Check max degree 4, simple
    pair_seen = set()
    for eid, u, v in edges:
        assert u != v
        pe = tuple(sorted((u, v)))
        assert pe not in pair_seen
        pair_seen.add(pe)
    for v, el in inc.items():
        assert len(el) == (3 if v[1] in (1, k) else 4)

    charge = {(i, j): (1 if (i, j) == (k, 1) else 0) for i in range(1, k + 1) for j in range(1, k + 1)}

    # Check (*) exhaustively on representative blocks (i, j) for i in {1, 2, k} and j in {1, 2, k}
    for i in (1, 2, k):
        for j in (1, 2, k):
            v = (i, j)
            inc_e = inc[v]
            blk = A_blocks[(i, j)]
            zv = list(Z_vars[v])
            for e_vals in itertools.product((0, 1), repeat=len(inc_e)):
                base = {e: val for e, val in zip(inc_e, e_vals)}
                parity_ok = (sum(e_vals) % 2) == charge[v]
                sat_zs = []
                for z_vals in itertools.product((0, 1), repeat=len(zv)):
                    asn = dict(base)
                    for z_id, zv_bit in zip(zv, z_vals):
                        asn[z_id] = zv_bit
                    if eval_cnf_clauses(blk, asn):
                        sat_zs.append(z_vals)
                if parity_ok:
                    assert len(sat_zs) == 1, f"Block {v} parity OK gave {len(sat_zs)} z-solutions"
                else:
                    assert len(sat_zs) == 0, f"Block {v} parity FAIL gave {len(sat_zs)} z-solutions"

    # Spanning-tree satisfiability of A_{V \ {w}} for w in {(k,1), (1,1), (2,2)}
    adj_g = {v: [] for v in inc}
    for eid, u, v in edges:
        adj_g[u].append((v, eid))
        adj_g[v].append((u, eid))

    for w in ((k, 1), (1, 1), (2, 2)):
        parent = {w: None}
        order = [w]
        q = deque([w])
        while q:
            u = q.popleft()
            for nb, eid in adj_g[u]:
                if nb not in parent:
                    parent[nb] = (u, eid)
                    order.append(nb)
                    q.append(nb)
        assert len(order) == k * k
        assign = {eid: 0 for eid, _, _ in edges}
        for u in reversed(order[1:]):
            _, peid = parent[u]
            cur_sum = sum(assign[eid] for eid in inc[u] if eid != peid)
            assign[peid] = (charge[u] - cur_sum) % 2
        # Check parity at all v != w and parity mismatch at w
        for v in inc:
            s = sum(assign[eid] for eid in inc[v]) % 2
            if v != w:
                assert s == charge[v]
            else:
                assert s != charge[v]
        # Extend to Z_v uniquely and verify ALL clauses in A_{V \ {w}} satisfied!
        for i in range(1, k + 1):
            for j in range(2, k + 1):
                z_id = next(iter(Z_vars[(i, j)]))
                # First sub-XOR of A_{(i,j)} contains h_{i,j-1}, a_{i,j}, z_{i,j}
                c_i = clauses[i - 1]
                a_ij = c_i[2 * j - 2]
                a_val = assign[abs(a_ij)] if a_ij > 0 else (1 - assign[abs(a_ij)])
                assign[z_id] = (assign[h_vars[(i, j - 1)]] + a_val) % 2
        for v in inc:
            if v != w:
                assert eval_cnf_clauses(A_blocks[v], assign), f"Tree assign failed block {v} (omit {w})"
        assert not eval_cnf_clauses(A_blocks[w], assign)


def verify_lemma2_isoperimetry():
    # Exhaustive check over ALL 2^16 = 65536 subsets of G_4 (k = 4)
    k = 4
    n = k * k
    edges = []
    for i in range(k):
        ni = (i + 1) % k
        for j in range(k):
            edges.append((i * k + j, ni * k + j))
    for i in range(k):
        for j in range(k - 1):
            edges.append((i * k + j, i * k + (j + 1)))
    checked = 0
    min_bd = 999
    for mask in range(1 << n):
        sz = mask.bit_count()
        if 4 < sz <= 8:
            bd = sum(1 for u, v in edges if ((mask >> u) & 1) != ((mask >> v) & 1))
            assert bd >= k, f"G4 subset {mask} size {sz} had boundary {bd} < 4"
            if bd < min_bd:
                min_bd = bd
            checked += 1
    assert checked > 0 and min_bd >= 4

    # Random subsets for k = 5..12 (testing both general subsets and rectangle/band subsets!)
    rng = random.Random(14067398)
    for k in range(5, 13):
        es = []
        for i in range(k):
            ni = (i + 1) % k
            for j in range(k):
                es.append((i * k + j, ni * k + j))
        for i in range(k):
            for j in range(k - 1):
                es.append((i * k + j, i * k + (j + 1)))
        lo = (k * k) // 4 + 1
        hi = (k * k) // 2
        for trial in range(40):
            if trial == 0:
                # Half-cylinder (first floor(k/2) columns) -> tight |dU| = k!
                cols = k // 2
                u_set = {i * k + j for i in range(k) for j in range(cols)}
                if not (lo <= len(u_set) <= hi):
                    continue
            elif trial == 1:
                # Half-rows (first floor(k/2) rows) -> boundary = 2 * k
                rows = k // 2
                u_set = {i * k + j for i in range(rows) for j in range(k)}
            else:
                sz = rng.randint(lo, hi)
                u_set = set(rng.sample(range(k * k), sz))
            bd = sum(1 for u, v in es if (u in u_set) != (v in u_set))
            assert bd >= k, f"G_{k} boundary {bd} < {k}"
    print(f"Lemma 2 Isoperimetry PASS: exhaustive {checked} subsets on G_4 (min |dU|={min_bd}) + G_5..G_12 checks")


def verify_main_arithmetic():
    for k in range(4, 50):
        # 1 < k^2/4 and k^2 > k^2/4
        assert 4 < k * k
        # AM-GM check for R_mix + 2*C_mix < k
        for r_mix in range(k):
            for c_mix in range(k):
                if r_mix + 2 * c_mix < k:
                    assert 8 * r_mix * c_mix <= (r_mix + 2 * c_mix) ** 2 < k * k
                    assert 4 * (r_mix * c_mix) < k * k
                    assert 2 * (k * k - r_mix * c_mix) > k * k
        if k >= 28:
            # wid >= ceil(k/4) >= 7 > 6 => whard >= 4 => whard >= ceil(wid/2) >= k/8
            wid_lb = (k + 3) // 4
            assert wid_lb >= 7
            wh_lb = (wid_lb + 1) // 2
            assert 8 * wh_lb >= k
    assert (32 + 3) // 4 == 8 and (8 + 1) // 2 == 4 and 4 > 3
    print("Main Arithmetic PASS: exact integer checks for k=4..49 (k=32: whard >= 4 > 3 = tw_in + 1)")


def main():
    check_no_float_or_div(__file__)
    for k in (4, 5, 6, 8, 12, 16, 28, 32):
        clauses = build_Fkk(k)
        verify_lemma1_td(k, clauses)
        if k <= 8:
            _, A_blocks, Z_vars, h_vars = build_x1_and_blocks(k, clauses)
            verify_star_and_spanning_tree(k, clauses, A_blocks, Z_vars, h_vars)
    verify_lemma2_isoperimetry()
    verify_main_arithmetic()
    print("PASS")


if __name__ == "__main__":
    main()
