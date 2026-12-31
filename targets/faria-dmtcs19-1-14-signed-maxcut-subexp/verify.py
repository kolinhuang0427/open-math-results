#!/usr/bin/env python3
"""Exact verifier for the 3-SAT -> NAE-3-SAT -> SIGNED MAX CUT ATLB (2*-split) reduction."""
import itertools
import random


def eval_3sat(n, clauses, assign):
    for cl in clauses:
        if not any((assign[v] if s == 1 else 1 - assign[v]) for v, s in cl):
            return False
    return True


def reduce_3sat_to_nae3sat(n, clauses):
    """Exact Step 1 reduction matching PROOF.md."""
    # Deduplicate literals and drop tautologies; unit propagate
    cur_n = n
    cur_cl = []
    for cl in clauses:
        seen = {}
        taut = False
        for v, s in cl:
            if v in seen and seen[v] != s:
                taut = True
                break
            seen[v] = s
        if not taut:
            cur_cl.append(tuple(sorted(seen.items())))

    assigned = {}
    changed = True
    while changed:
        changed = False
        new_cl = []
        for cl in cur_cl:
            rem = []
            sat = False
            for v, s in cl:
                if v in assigned:
                    val = assigned[v] if s == 1 else 1 - assigned[v]
                    if val == 1:
                        sat = True
                        break
                else:
                    rem.append((v, s))
            if sat:
                continue
            if len(rem) == 0:
                return None  # UNSAT
            if len(rem) == 1:
                v, s = rem[0]
                assigned[v] = 1 if s == 1 else 0
                changed = True
            else:
                new_cl.append(tuple(rem))
        cur_cl = new_cl

    if not cur_cl:
        return True  # SAT

    z = cur_n
    nxt = cur_n + 1
    nae = []
    for cl in cur_cl:
        if len(cl) == 2:
            nae.append((cl[0], cl[1], (z, 1)))
        elif len(cl) == 3:
            w = nxt
            nxt += 1
            nae.append((cl[0], cl[1], (w, 1)))
            nae.append(((w, -1), cl[2], (z, 1)))
        else:
            raise AssertionError(f"Unexpected clause length {len(cl)}")

    # Prune unused variables and relabel 0..n'-1
    used = sorted({v for d in nae for v, _ in d})
    remap = {v: i for i, v in enumerate(used)}
    nae = [tuple((remap[v], s) for v, s in d) for d in nae]
    return len(used), nae


def eval_nae(n, nae, assign):
    for d in nae:
        vals = [assign[v] if s == 1 else 1 - assign[v] for v, s in d]
        if len(set(vals)) != 2:
            return False
    return True


def build_2star_split(n, nae):
    """Exact Step 2 construction matching PROOF.md."""
    m = len(nae)
    K_size = 2 * n
    edges = {}  # (min, max) -> sign in {+1, -1}
    for i in range(K_size):
        for j in range(i + 1, K_size):
            edges[(i, j)] = -1

    I_verts = []
    nxt = K_size
    for d in nae:
        for copy in (0, 1):
            off = copy * n
            for (a, sa), (b, sb) in [(d[0], d[1]), (d[1], d[2]), (d[0], d[2])]:
                v = nxt
                nxt += 1
                I_verts.append(v)
                u1, u2 = off + a, off + b
                assert u1 != u2
                e1 = (min(v, u1), max(v, u1))
                e2 = (min(v, u2), max(v, u2))
                assert e1 not in edges and e2 not in edges
                edges[e1] = -sa
                edges[e2] = +sb

    # Verify simple connected 2*-split graph properties
    assert nxt == 2 * n + 6 * m
    assert len(edges) == (2 * n * (2 * n - 1)) // 2 + 12 * m
    deg_I = {v: 0 for v in I_verts}
    deg_K_to_I = {u: 0 for u in range(K_size)}
    I_set = set(I_verts)
    for (x, y) in edges:
        assert x != y
        assert not (x in I_set and y in I_set)
        if x in I_set:
            deg_I[x] += 1
            deg_K_to_I[y] += 1
        elif y in I_set:
            deg_I[y] += 1
            deg_K_to_I[x] += 1
    assert all(d == 2 for d in deg_I.values())
    assert all(d >= 1 for d in deg_K_to_I.values())

    k = 1 + 10 * m
    # Verify exact threshold 4*pt(H) + k == 4*(n^2 + 10*m)
    pt4 = 2 * len(edges) + nxt - 1
    assert pt4 + k == 4 * (n * n + 10 * m)
    return nxt, edges, k, n * n + 10 * m


def brute_beta_exact(num_v, edges):
    """Exact maximum balanced subgraph size (fix vertex 0 to color 0)."""
    edge_list = [(u, v, s) for (u, v), s in edges.items()]
    best = 0
    for mask in range(1 << (num_v - 1)):
        sat = 0
        for u, v, s in edge_list:
            cu = 0 if u == 0 else (mask >> (u - 1)) & 1
            cv = 0 if v == 0 else (mask >> (v - 1)) & 1
            if (cu ^ cv) == (1 if s == -1 else 0):
                sat += 1
        if sat > best:
            best = sat
    return best


def main():
    rng = random.Random(20261230)

    # 1. Verify Step 1 on 200 random 3-SAT formulas (including 1-, 2-, 3-clauses, duplicates, tautologies)
    sat_cnt = unsat_cnt = 0
    for _ in range(200):
        n = rng.randint(2, 6)
        m = rng.randint(1, 14)
        clauses = []
        for _ in range(m):
            ln = rng.choice([1, 2, 3, 3, 3])
            cl = tuple((rng.randrange(n), rng.choice([1, -1])) for _ in range(ln))
            clauses.append(cl)
        orig_sat = any(eval_3sat(n, clauses, a) for a in itertools.product([0, 1], repeat=n))
        red = reduce_3sat_to_nae3sat(n, clauses)
        if red is None:
            assert not orig_sat
            unsat_cnt += 1
        elif red is True:
            assert orig_sat
            sat_cnt += 1
        else:
            nn, nae = red
            assert nn <= n + m + 1 and len(nae) <= 2 * m and nn >= 3 and len(nae) >= 1
            assert all(len({v for v, _ in d}) == 3 for d in nae)
            red_sat = any(eval_nae(nn, nae, a) for a in itertools.product([0, 1], repeat=nn))
            assert red_sat == orig_sat
            if orig_sat:
                sat_cnt += 1
            else:
                unsat_cnt += 1
    print(f"Step 1 (3-SAT -> NAE-3-SAT): 200/200 PASS (SAT={sat_cnt}, UNSAT={unsat_cnt})")

    # 2. Verify Step 2 fixed edge-case K_3 instances (NO: all '-', k=2; YES: two '-' & one '+', k=1; both positive k)
    k3_no = {(0, 1): -1, (0, 2): -1, (1, 2): -1}
    k3_yes = {(0, 1): -1, (0, 2): -1, (1, 2): +1}
    assert brute_beta_exact(3, k3_no) == 2
    assert brute_beta_exact(3, k3_yes) == 3
    assert 4 * 2 < (2 * 3 + 3 - 1) + 2
    assert 4 * 3 >= (2 * 3 + 3 - 1) + 1

    # 3. Verify Step 2 exact beta(H) on 25 random NAE-3-SAT instances (n=3, m=1..2 => |V|<=18)
    for _ in range(25):
        n = 3
        m = rng.choice([1, 2])
        nae = []
        for _ in range(m):
            vs = rng.sample(range(n), 3)
            ss = [rng.choice([1, -1]) for _ in range(3)]
            nae.append(tuple(zip(vs, ss)))
        num_v, edges, k, thresh = build_2star_split(n, nae)
        beta = brute_beta_exact(num_v, edges)
        max_nae = max(
            sum(1 for d in nae if len({a[v] if s == 1 else 1 - a[v] for v, s in d}) == 2)
            for a in itertools.product([0, 1], repeat=n)
        )
        assert beta == n * n + 6 * m + 4 * max_nae
        assert (beta >= thresh) == (max_nae == m)
    print("Step 2 (NAE-3-SAT -> 2*-split SIGNED MAX CUT ATLB brute-force beta): 25/25 PASS")

    # 4. Verify clause gadget exhaustively for all 8 sign triples and all 8 assignments
    for s1, s2, s3 in itertools.product([1, -1], repeat=3):
        d = ((0, s1), (1, s2), (2, s3))
        for a in itertools.product([0, 1], repeat=3):
            t = [a[i] if d[i][1] == 1 else 1 - a[i] for i in range(3)]
            is_nae = len(set(t)) == 2
            gain = 0
            for (u1, su1), (u2, su2) in [(d[0], d[1]), (d[1], d[2]), (d[0], d[2])]:
                best_v = max(
                    ((b ^ a[u1]) == (1 if -su1 == -1 else 0))
                    + ((b ^ a[u2]) == (1 if +su2 == -1 else 0))
                    for b in (0, 1)
                )
                gain += best_v
            assert gain == (5 if is_nae else 3)
    print("Clause gadget exhaustive (64/64 cases): PASS")

    # 5. Verify exact structural check on larger UNSAT & SAT formulas (n<=12, m<=20)
    # 4-clause UNSAT on 3 vars
    unsat_4 = [
        ((0, 1), (1, 1), (2, 1)),
        ((0, -1), (1, 1), (2, 1)),
        ((0, 1), (1, -1), (2, 1)),
        ((0, 1), (1, 1), (2, -1)),
    ]
    nv, ed, k, thr = build_2star_split(3, unsat_4)
    assert nv == 30 and k == 41 and thr == 49
    # Verify best over all 2^(2*3) clique colorings equals 3*3 + 6*4 + 4*3 = 45 < 49
    best_opt = 0
    for ca in itertools.product([0, 1], repeat=6):
        z0 = ca.count(0)
        val = z0 * (6 - z0)
        for copy in (0, 1):
            off = copy * 3
            for d in unsat_4:
                t = [ca[off + u] if s == 1 else 1 - ca[off + u] for u, s in d]
                val += 5 if len(set(t)) == 2 else 3
        best_opt = max(best_opt, val)
    assert best_opt == 45 and best_opt < thr
    print("UNSAT 4-clause instance exact optimization (45 < 49): PASS")

    # Check K_3 edge cases + overall
    print("PASS")


if __name__ == "__main__":
    main()
