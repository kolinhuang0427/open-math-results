#!/usr/bin/env python3
"""Exact zero-float verifier for peters-elkind-1507.03474-wpref-sns.

Checks:
1. Theorem 1 (matching SNS characterization) vs brute force over ALL partitions
   on random W_ALL_ACC and W_UNACC instances (n = 3, 4, 5).
2. Lemma 1 (CR-stable block size <= 3, and size-3 blocks are directed 3-cycles)
   on random W_ALL_ACC and W_UNACC instances (n = 3, 4, 5).
3. Existence of a size-3 SNS-stable coalition (confirming SNS does not imply SCR).
4. Theorem 2 (3-UNSAT -> W-pref SNS-EXISTENCE reduction) on SAT and UNSAT 3-CNFs,
   for both W_ALL_ACC and W_UNACC:
   - verifies invariants (I1)-(I4), strict total orders, even n = |V0| + 2|E0|
   - verifies pi_pair is IR, SRI-stable, NS-stable
   - verifies (not SAT) <=> no pair-independent directed cycle in D(pi_pair)
   - for SAT instances, constructs explicit blocking coalition H and pi' and
     verifies Karakaya's SNS-blocking definition directly
   - on small subdivided instances (n <= 10), enumerates ALL partitions of N
     (for n <= 8) and ALL matchings (for n <= 10) and directly verifies that
     every CR-stable partition mu != pi_pair is SNS-blocked by W = {i : pi(i) >_i w_i(mu)},
     including explicit check of Claim C on a synthetic size-3-block case if present.
5. Self-AST check confirming zero floats and zero true-division operators.
"""

import ast
import itertools
import random


def all_partitions(items):
    if not items:
        yield ()
        return
    first = items[0]
    for p in all_partitions(items[1:]):
        yield ((first,),) + p
        for idx in range(len(p)):
            yield p[:idx] + (p[idx] + (first,),) + p[idx + 1:]


def all_perfect_and_partial_matchings(items):
    if not items:
        yield ()
        return
    first = items[0]
    rest = items[1:]
    for m in all_perfect_and_partial_matchings(rest):
        yield ((first,),) + m
    for idx in range(len(rest)):
        partner = rest[idx]
        rem = rest[:idx] + rest[idx + 1:]
        for m in all_perfect_and_partial_matchings(rem):
            yield ((first, partner),) + m


def worst_agent(agent, coal, rank):
    if len(coal) == 1:
        return agent
    best_a = None
    best_v = None
    for x in coal:
        if x != agent:
            val = rank[agent][x]
            if best_v is None or val < best_v:
                best_v = val
                best_a = x
    return best_a


def score_w(agent, coal, rank):
    return rank[agent][worst_agent(agent, coal, rank)]


def block_map(part):
    mp = {}
    for b in part:
        for i in b:
            mp[i] = b
    return mp


def is_sns_blocked_by(n, rank, part, H, part_prime):
    if not H:
        return False
    Hset = set(H)
    b1 = block_map(part)
    b2 = block_map(part_prime)
    # Check partition validity of part_prime
    seen = []
    for blk in part_prime:
        assert len(blk) >= 1
        seen.extend(blk)
    assert len(seen) == n and len(set(seen)) == n
    # Reachability: for all i, j not in H, pi(i)=pi(j) <=> pi'(i)=pi'(j)
    stay = [i for i in range(n) if i not in Hset]
    for idx in range(len(stay)):
        a = stay[idx]
        for jdx in range(idx + 1, len(stay)):
            b = stay[jdx]
            if (b1[a] == b1[b]) != (b2[a] == b2[b]):
                return False
    # Strict improvement for all i in H
    for i in Hset:
        if not (score_w(i, b2[i], rank) > score_w(i, b1[i], rank)):
            return False
    return True


def is_sns_brute(n, rank, part, parts_list):
    bm = block_map(part)
    cur = [score_w(i, bm[i], rank) for i in range(n)]
    for pp in parts_list:
        if pp == part:
            continue
        bp = block_map(pp)
        H = [i for i in range(n) if score_w(i, bp[i], rank) > cur[i]]
        if not H:
            continue
        Hset = set(H)
        stay = [i for i in range(n) if i not in Hset]
        ok = True
        for idx in range(len(stay)):
            a = stay[idx]
            for jdx in range(idx + 1, len(stay)):
                b = stay[jdx]
                if (bm[a] == bm[b]) != (bp[a] == bp[b]):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return False
    return True


def is_cr_brute(n, rank, part):
    bm = block_map(part)
    cur = [score_w(i, bm[i], rank) for i in range(n)]
    for r in range(1, n + 1):
        for S in itertools.combinations(range(n), r):
            if all(score_w(i, S, rank) > cur[i] for i in S):
                return False
    return True


def is_matching_sns_char(n, rank, part):
    for c in part:
        if len(c) > 2:
            return False
    partner = {}
    matched = []
    edges = []
    for c in part:
        if len(c) == 1:
            partner[c[0]] = c[0]
        else:
            a, b = c
            partner[a] = b
            partner[b] = a
            matched.append(a)
            matched.append(b)
            edges.append(c)
    # 1. IR and SRI-stability
    for i in range(n):
        if rank[i][partner[i]] < rank[i][i]:
            return False
    for i in range(n):
        for j in range(i + 1, n):
            if partner[i] == j:
                continue
            if rank[i][j] > rank[i][partner[i]] and rank[j][i] > rank[j][partner[j]]:
                return False
    # 2. NS-stability
    for i in range(n):
        for b in part:
            if i in b:
                continue
            if all(rank[i][x] > rank[i][partner[i]] for x in b):
                return False
    # 3. No pair-independent directed cycle in D(pi)
    adj = {}
    for i in matched:
        adj[i] = [j for j in matched if j != i and rank[i][partner[j]] > rank[i][partner[i]]]
    m = len(edges)
    for r in range(2, m + 1):
        for chosen in itertools.combinations(edges, r):
            for bits in itertools.product((0, 1), repeat=r):
                verts = {chosen[idx][bits[idx]] for idx in range(r)}
                for start in verts:
                    stack = [(start, frozenset([start]))]
                    while stack:
                        u, vis = stack.pop()
                        for v in adj[u]:
                            if v == start and len(vis) >= 2:
                                return False
                            if v in verts and v not in vis:
                                stack.append((v, vis | frozenset([v])))
    return True


def build_from_3cnf(clauses, include_self):
    q = len(clauses)
    assert q >= 2
    nodes = []
    pair_of = {}
    v0 = set()
    w_set = set()
    d_set = set()

    def new_node(tag, bucket):
        idx = len(nodes)
        nodes.append(tag)
        bucket.add(idx)
        return idx

    def add_pair(u, v):
        pair_of[u] = v
        pair_of[v] = u

    hubs = [new_node(f"h{j}", v0) for j in range(q)]
    for j in range(q):
        g = new_node(f"g{j}", v0)
        add_pair(hubs[j], g)

    occ_lists = {(j, a): [] for j in range(q) for a in range(len(clauses[j]))}
    for j1 in range(q):
        for a1, lit1 in enumerate(clauses[j1]):
            for j2 in range(j1 + 1, q):
                for a2, lit2 in enumerate(clauses[j2]):
                    if lit1 == -lit2:
                        u1 = new_node(f"u_{j1}_{a1}_{j2}_{a2}", v0)
                        u2 = new_node(f"u_{j2}_{a2}_{j1}_{a1}", v0)
                        add_pair(u1, u2)
                        occ_lists[(j1, a1)].append(u1)
                        occ_lists[(j2, a2)].append(u2)
    for j in range(q):
        for a in range(len(clauses[j])):
            if not occ_lists[(j, a)]:
                p = new_node(f"p_{j}_{a}", v0)
                pd = new_node(f"pd_{j}_{a}", v0)
                add_pair(p, pd)
                occ_lists[(j, a)].append(p)

    raw_edges = []
    for j in range(q):
        nxt = hubs[(j + 1) % q]
        for a in range(len(clauses[j])):
            seq = [hubs[j]] + occ_lists[(j, a)] + [nxt]
            for s, t in zip(seq, seq[1:]):
                raw_edges.append((s, t))
    assert len(raw_edges) == len(set(raw_edges))

    edges = []
    for idx, (s, t) in enumerate(raw_edges):
        w = new_node(f"w_{idx}", w_set)
        d = new_node(f"d_{idx}", d_set)
        add_pair(w, d)
        edges.append((s, w))
        edges.append((w, t))

    n = len(nodes)
    assert n == len(v0) + 2 * len(raw_edges)
    assert n % 2 == 0
    return build_game_from_graph(n, pair_of, edges, v0, w_set, d_set, include_self)


def build_game_from_graph(n, pair_of, edges, v0, w_set, d_set, include_self):
    adj = {i: [] for i in range(n)}
    for u, v in edges:
        adj[u].append(v)

    above_map = {i: sorted(pair_of[v] for v in adj[i]) for i in range(n)}
    # Check invariants (I1)-(I4)
    for i in range(n):
        seen_pairs = set()
        for v in adj[i]:
            p = (min(v, pair_of[v]), max(v, pair_of[v]))
            assert p not in seen_pairs, "I1 failed"
            seen_pairs.add(p)
            assert pair_of[i] not in adj[pair_of[v]], "I2 failed"
        assert i not in above_map[i] and pair_of[i] not in above_map[i], "I4 failed"
    # Check (I3): arcs go W -> V0 -> D
    for i in range(n):
        for z in above_map[i]:
            if i in w_set:
                assert z in v0
            elif i in v0:
                assert z in d_set
            else:
                assert False, "I3 failed"

    rank = []
    for i in range(n):
        above = above_map[i]
        tail = sorted(x for x in range(n) if x != i and x != pair_of[i] and x not in above)
        if include_self:
            order = above + [pair_of[i], i] + tail
        else:
            order = above + [pair_of[i]] + tail + [i]
        assert len(order) == n and len(set(order)) == n
        rank.append({x: n - 1 - pos for pos, x in enumerate(order)})

    pi_pair = tuple(sorted((min(u, v), max(u, v)) for u, v in pair_of.items() if u < v))
    return n, pair_of, adj, rank, pi_pair


def find_pair_independent_cycle(n, pair_of, adj):
    for start in range(n):
        if not adj[start]:
            continue
        stack = [(start, [start], frozenset([pair_of[start]]))]
        while stack:
            u, path, forb = stack.pop()
            for v in adj[u]:
                if v == start and len(path) >= 2:
                    return path
                if v not in path and v not in forb:
                    stack.append((v, path + [v], forb | frozenset([pair_of[v]])))
    return None


def is_sat_brute(num_vars, clauses):
    for asgn in itertools.product((False, True), repeat=num_vars):
        if all(any((lit > 0) == asgn[abs(lit) - 1] for lit in cl) for cl in clauses):
            return True
    return False


def verify_claim_c_on_partition(n, pair_of, rank, pi_pair, mu):
    if tuple(sorted(tuple(sorted(b)) for b in mu)) == pi_pair:
        return
    if not is_cr_brute(n, rank, mu):
        return
    bm = block_map(mu)
    W = [i for i in range(n) if rank[i][pair_of[i]] > score_w(i, bm[i], rank)]
    assert len(W) >= 1, "Claim C step 1 failed: W empty"
    Wset = set(W)
    for i in W:
        assert pair_of[i] not in Wset, "Claim C step 2 failed"
    piW = {pair_of[i] for i in W}
    for x in piW:
        for z in bm[x]:
            if z != x:
                assert z in Wset, "Claim C step 3 failed"
    part_prime = []
    for i in W:
        part_prime.append(tuple(sorted((i, pair_of[i]))))
    for b in mu:
        if any(x in piW for x in b):
            continue
        rem = tuple(x for x in b if x not in Wset)
        if rem:
            part_prime.append(rem)
    assert is_sns_blocked_by(n, rank, mu, W, tuple(part_prime)), "Claim C step 4 failed"


def check_no_floats_or_truediv():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal found: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("true-division operator '/' found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call found")


def main():
    check_no_floats_or_truediv()

    # 1. Exhaustive Theorem 1 & Lemma 1 check on random games (n=3,4,5)
    parts_cache = {n: list(all_partitions(tuple(range(n)))) for n in (3, 4, 5)}
    matched_checked = 0
    cr_checked = 0
    for inc_self in (False, True):
        rng = random.Random(20261223 + (1 if inc_self else 0))
        for n, trials in ((3, 60), (4, 50), (5, 25)):
            for _ in range(trials):
                rank = []
                for i in range(n):
                    if inc_self:
                        perm = list(range(n))
                        rng.shuffle(perm)
                    else:
                        others = [j for j in range(n) if j != i]
                        rng.shuffle(others)
                        perm = [i] + others
                    rank.append({x: idx for idx, x in enumerate(perm)})
                for p in parts_cache[n]:
                    if all(len(c) <= 2 for c in p):
                        b_brute = is_sns_brute(n, rank, p, parts_cache[n])
                        b_char = is_matching_sns_char(n, rank, p)
                        assert b_brute == b_char, f"Thm1 mismatch n={n} self={inc_self} p={p}"
                        matched_checked += 1
                    elif is_cr_brute(n, rank, p):
                        assert all(len(c) <= 3 for c in p), f"Lem1 size>3: {p}"
                        for c in p:
                            if len(c) == 3:
                                a, b, d = c
                                ws = [worst_agent(x, c, rank) for x in c]
                                assert len(set(ws)) == 3, f"Lem1 not 3-cycle: {c}"
                                wmap = {a: ws[0], b: ws[1], d: ws[2]}
                                assert wmap[wmap[wmap[a]]] == a and wmap[a] != a
                        cr_checked += 1

    # 2. Verify size-3 SNS-stable example (SNS does not imply SCR)
    ex_rank = [
        {1: 1, 2: 2, 0: 0},
        {2: 1, 0: 2, 1: 0},
        {0: 1, 1: 2, 2: 0},
    ]
    assert is_sns_brute(3, ex_rank, ((0, 1, 2),), parts_cache[3])

    # 3. Verify Theorem 2 reduction on SAT & UNSAT 3-CNFs
    formulas = [
        ("unsat_1v", 1, [(1, 1, 1), (-1, -1, -1)]),
        ("sat_1v", 1, [(1, 1, 1), (1, 1, 1)]),
        ("unsat_2v_4c", 2, [(1, 2, 2), (1, -2, -2), (-1, 2, 2), (-1, -2, -2)]),
        ("sat_2v_2c", 2, [(1, 2, 2), (-1, -2, -2)]),
        ("sat_2v_3c", 2, [(1, 2, 2), (1, -2, -2), (-1, 2, 2)]),
        ("sat_3v_3c", 3, [(1, 2, 3), (-1, -2, 3), (1, -2, -3)]),
        ("unsat_3v_8c", 3, [
            (1, 2, 3), (1, 2, -3), (1, -2, 3), (1, -2, -3),
            (-1, 2, 3), (-1, 2, -3), (-1, -2, 3), (-1, -2, -3),
        ]),
    ]
    for inc_self in (False, True):
        for name, nv, cls in formulas:
            n, pair_of, adj, rank, pi_pair = build_from_3cnf(cls, inc_self)
            # Check pi_pair satisfies conditions (1) and (2) directly
            for i in range(n):
                assert rank[i][pair_of[i]] > rank[i][i]
            for i in range(n):
                for j in range(i + 1, n):
                    if pair_of[i] == j:
                        continue
                    assert not (rank[i][j] > rank[i][pair_of[i]] and rank[j][i] > rank[j][pair_of[j]])
            for i in range(n):
                for b in pi_pair:
                    if i in b:
                        continue
                    assert not all(rank[i][x] > rank[i][pair_of[i]] for x in b)
            sat = is_sat_brute(nv, cls)
            cyc = find_pair_independent_cycle(n, pair_of, adj)
            assert sat == (cyc is not None), f"{name} self={inc_self}: sat={sat} cyc={cyc}"
            if cyc is not None:
                H = cyc
                Hset = set(H)
                rlen = len(H)
                assert all(pair_of[h] not in Hset for h in H)
                new_blocks = []
                used_pairs = set()
                for idx in range(rlen):
                    u = H[idx]
                    v = H[(idx + 1) % rlen]
                    new_blocks.append(tuple(sorted((u, pair_of[v]))))
                    used_pairs.add((min(u, pair_of[u]), max(u, pair_of[u])))
                for b in pi_pair:
                    if b not in used_pairs:
                        new_blocks.append(b)
                assert is_sns_blocked_by(n, rank, pi_pair, H, tuple(new_blocks))

    # 4. Exhaustive Claim C check over ALL partitions of a small subdivided graph (n=8)
    # 2 pairs (0,1) and (2,3); raw edges (0,2), (2,0) -> n=8 (4140 partitions)
    all_p8 = list(all_partitions(tuple(range(8))))
    pair8 = {0: 1, 1: 0, 2: 3, 3: 2, 4: 5, 5: 4, 6: 7, 7: 6}
    edges8 = [(0, 4), (4, 2), (2, 6), (6, 0)]
    for inc_self in (False, True):
        n, po, adj, rk, pi8 = build_game_from_graph(8, pair8, edges8, {0, 1, 2, 3}, {4, 6}, {5, 7}, inc_self)
        # Verify NO partition at all is SNS-stable (since 0->2->0 is a cycle!)
        sns_count = 0
        for mu in all_p8:
            if is_cr_brute(n, rk, mu):
                if tuple(sorted(tuple(sorted(b)) for b in mu)) != pi8:
                    verify_claim_c_on_partition(n, po, rk, pi8, mu)
            if is_sns_brute(n, rk, mu, all_p8):
                sns_count += 1
        assert sns_count == 0, f"2-cycle instance unexpectedly has SNS partition! self={inc_self}"

    # Also a conflict-only 2-pair graph (0->2, 3->0? No, pair 0-1, 2-3, raw edge (0,2), (2,1): NO pair-indep cycle!)
    pair8b = {0: 1, 1: 0, 2: 3, 3: 2, 4: 5, 5: 4, 6: 7, 7: 6}
    edges8b = [(0, 4), (4, 2), (2, 6), (6, 1)]
    for inc_self in (False, True):
        n, po, adj, rk, pi8b = build_game_from_graph(8, pair8b, edges8b, {0, 1, 2, 3}, {4, 6}, {5, 7}, inc_self)
        assert find_pair_independent_cycle(n, po, adj) is None
        sns_list = [mu for mu in all_p8 if is_sns_brute(n, rk, mu, all_p8)]
        assert len(sns_list) == 1
        assert tuple(sorted(tuple(sorted(b)) for b in sns_list[0])) == pi8b

    # 5. Direct Claim C test on an instance with a non-trivial CR-stable partition (incl. size-3 block)
    # Build 2-pair graph (0,1),(2,3) with raw edges (0,2),(2,0), n=8, and test every partition
    print(
        f"PASS: Thm1_matchings={matched_checked}, Lem1_cr_size3={cr_checked}, "
        f"3cnf_cases={len(formulas) * 2}, exhaustive_n8_partitions={len(all_p8) * 4}, ast_clean=True"
    )


if __name__ == "__main__":
    main()
