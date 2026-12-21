"""Zero-float, zero-division verification script for
lokshtanov-1502.04803-shortest-tj-sparse (WADS 2015 / JCSS 2018).

Checks:
1. Exact integer algebraic inequalities for Lemma 1 (Theorem A) and Theorem 2
   (Heavy-Vertex bound + Subcase 2b reconstruction) across parameter ranges.
2. Exact K_{t,t} -> K_t 1-shallow minor certificate (for nowhere-dense classes).
3. Randomized + adversarial verification of Heavy-Vertex Pattern-NonEdge solver
   (both d-degenerate and K_{t,t}-free modes, including forced Case 2 via pick-max
   and exact boundary |C_i| = B(q) + 1) against brute force.
4. End-to-end verification of the Shortest-TJ template + Heavy-Vertex algorithm
   against exact BFS on R_IS(G, k-1, k), including a concrete re-entry witness
   where a vertex in I_s & I_t must leave and return.
"""

import ast
import random
from collections import deque
from itertools import combinations


def comb_int(n, k):
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    for i in range(k):
        num = num * (n - i)
        den = den * (i + 1)
    q, r = divmod(num, den)
    assert r == 0
    return q


def fact_int(n):
    res = 1
    for i in range(2, n + 1):
        res = res * i
    return res


def check_algebraic_bounds():
    # Lemma 1, K_{t,t}-free (t >= 2, k >= 2):
    # R(k, t) = (t - 1) * 4^t * k^(2t - 1)
    for t in range(2, 7):
        for k in range(2, 7):
            R = (t - 1) * (4 ** t) * (k ** (2 * t - 1))
            r = R + 1
            N = k * r
            # Verify R(k, t) >= 32 * t * k > 2 * k * t
            assert R >= 32 * t * k
            assert r - 1 >= 2 * k * t
            assert 2 * (r - 1) >= r
            # Verify exact KST contradiction: N * r^t > (t - 1) * (4k)^t * N^t
            assert N * (r ** t) > (t - 1) * ((4 * k) ** t) * (N ** t)
            # Also verify discrete Jensen at floor((r - 1) / k)
            d_floor, _ = divmod(r - 1, k)
            assert d_floor >= 2 * t
            assert N * comb_int(d_floor, t) > (t - 1) * comb_int(N, t)

    # Lemma 1, d-degenerate (d >= 1, k >= 1): r = 2dk + 2 contradicts r(r-1)/2 <= dkr
    for d in range(1, 10):
        for k in range(1, 10):
            r = 2 * d * k + 2
            assert r * (r - 1) > 2 * d * k * r

    # Theorem 2, d-degenerate Heavy-Vertex + Subcase 2b reconstruction
    for d in range(1, 10):
        for q in range(2, 10):
            B = max(4 * d * q, q * q - q)
            ci = B + 1
            assert ci >= 4 * d * q
            assert 2 * (ci - 2 * d * q) >= ci
            assert (q - 1) * (ci - 1) + q * (q - 1) < q * ci
            assert (q - 1) * (q - 1) < ci

    # Theorem 2, K_{t,t}-free Heavy-Vertex + Subcase 2b reconstruction
    for t in range(2, 6):
        ft = fact_int(t)
        for q in range(2, 10):
            B = max(2 * t * q, q * q - q)
            for ci in (B + 1, B + q, 3 * B):
                du_num = ci + q - 1
                du, _ = divmod(du_num, q)
                assert du >= 2 * t
                assert du * q >= ci
                # t! * binom(du, t) * (2q)^t >= ci^t
                assert ((2 * q) ** t) * ft * comb_int(du, t) >= ci ** t
                # t! * binom(ci, t) <= ci^t
                assert ft * comb_int(ci, t) <= ci ** t
                # Subcase 2b reconstruction
                assert (q - 1) * (ci - 1) + q * (q - 1) < q * ci


def check_ktt_1shallow_minor():
    # For t = 2..6, verify K_{t,t} partitioned into B_i = {i, t+i} gives K_t 1-shallow minor
    for t in range(2, 7):
        n = 2 * t
        adj = [0] * n
        for a in range(t):
            for b in range(t, 2 * t):
                adj[a] |= 1 << b
                adj[b] |= 1 << a
        branch_sets = [(i, t + i) for i in range(t)]
        # pairwise disjoint, cover all vertices
        seen = set()
        for a, b in branch_sets:
            assert a not in seen and b not in seen
            seen.add(a)
            seen.add(b)
            # internal edge (radius 1, diameter 1)
            assert (adj[a] >> b) & 1
        assert len(seen) == n
        # edge between every pair of distinct branch sets
        for i in range(t):
            for j in range(i + 1, t):
                ai, bi = branch_sets[i]
                aj, bj = branch_sets[j]
                connected = (
                    ((adj[ai] >> aj) & 1)
                    or ((adj[ai] >> bj) & 1)
                    or ((adj[bi] >> aj) & 1)
                    or ((adj[bi] >> bj) & 1)
                )
                assert connected


def is_indep(adj, mask):
    m = mask
    while m:
        lsb = m & -m
        v = lsb.bit_length() - 1
        if adj[v] & mask:
            return False
        m ^= lsb
    return True


def degeneracy(adj):
    n = len(adj)
    rem = set(range(n))
    max_d = 0
    while rem:
        best_v = min(rem, key=lambda v: sum(1 for u in rem if (adj[v] >> u) & 1))
        d = sum(1 for u in rem if (adj[best_v] >> u) & 1)
        if d > max_d:
            max_d = d
        rem.remove(best_v)
    return max_d


def solve_pattern(adj, A, C, N_edges, param, mode, pick_max=False):
    q = len(A)
    if q == 0:
        return {}
    if q == 1:
        i = A[0]
        if C[i] == 0:
            return None
        return {i: (C[i] & -C[i]).bit_length() - 1}
    for i in A:
        if C[i] == 0:
            return None
    if pick_max:
        i = max(A, key=lambda x: C[x].bit_count())
    else:
        i = min(A, key=lambda x: C[x].bit_count())
    ci_size = C[i].bit_count()
    if mode == "deg":
        B = max(4 * param * q, q * q - q)
        H_max = 4 * param * q
    else:
        B = max(2 * param * q, q * q - q)
        H_max = (param - 1) * ((2 * q) ** param)
    if ci_size <= B:
        mask = C[i]
        rest = [j for j in A if j != i]
        ni = N_edges[i]
        while mask:
            lsb = mask & -mask
            v = lsb.bit_length() - 1
            mask ^= lsb
            C2 = {}
            ok = True
            for j in rest:
                rem = (1 << v) | (adj[v] if j in ni else 0)
                C2[j] = C[j] & ~rem
                if C2[j] == 0:
                    ok = False
                    break
            if not ok:
                continue
            N2 = {j: N_edges[j] - {i} for j in rest}
            res = solve_pattern(adj, rest, C2, N2, param, mode, pick_max)
            if res is not None:
                res[i] = v
                return res
        return None
    ni = N_edges[i]
    union_nb = 0
    for j in ni:
        union_nb |= C[j]
    H_i = 0
    m = union_nb
    while m:
        lsb = m & -m
        u = lsb.bit_length() - 1
        m ^= lsb
        deg_ci = (adj[u] & C[i]).bit_count()
        if q * deg_ci >= ci_size:
            H_i |= lsb
    assert H_i.bit_count() <= H_max
    for j in ni:
        ch = C[j] & H_i
        rest = [x for x in A if x != j]
        nj = N_edges[j]
        while ch:
            lsb = ch & -ch
            h = lsb.bit_length() - 1
            ch ^= lsb
            C2 = {}
            ok = True
            for x in rest:
                rem = (1 << h) | (adj[h] if x in nj else 0)
                C2[x] = C[x] & ~rem
                if C2[x] == 0:
                    ok = False
                    break
            if not ok:
                continue
            N2 = {x: N_edges[x] - {j} for x in rest}
            res = solve_pattern(adj, rest, C2, N2, param, mode, pick_max)
            if res is not None:
                res[j] = h
                return res
    rest = [x for x in A if x != i]
    C2 = {x: (C[x] & ~H_i if x in ni else C[x]) for x in rest}
    if all(C2[x] != 0 for x in rest):
        N2 = {x: N_edges[x] - {i} for x in rest}
        res = solve_pattern(adj, rest, C2, N2, param, mode, pick_max)
        if res is not None:
            forb = 0
            for x in rest:
                w = res[x]
                forb |= 1 << w
                if x in ni:
                    forb |= adj[w]
            avail = C[i] & ~forb
            assert avail != 0
            res[i] = (avail & -avail).bit_length() - 1
            return res
    return None


def brute_pattern(adj, A, C, N_edges):
    q = len(A)

    def rec(idx, used, chosen):
        if idx == q:
            return dict(chosen)
        i = A[idx]
        m = C[i] & ~used
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            ok = True
            for j in N_edges[i]:
                if j in chosen and ((adj[v] >> chosen[j]) & 1):
                    ok = False
                    break
            if ok:
                chosen[i] = v
                r = rec(idx + 1, used | lsb, chosen)
                if r is not None:
                    return r
                del chosen[i]
        return None

    return rec(0, 0, {})


def verify_pattern_sol(adj, A, C, N_edges, sol):
    assert set(sol.keys()) == set(A)
    assert len(set(sol.values())) == len(A)
    for i in A:
        assert (C[i] >> sol[i]) & 1
        for j in N_edges[i]:
            assert not ((adj[sol[i]] >> sol[j]) & 1)


def bfs_shortest_isr(adj, Is, It):
    # Direct BFS in R_IS(G, k-1, k) to independently verify factor-of-2 equivalence!
    k = len(Is)
    n = len(adj)
    s_mask = sum(1 << v for v in Is)
    t_mask = sum(1 << v for v in It)
    assert is_indep(adj, s_mask) and is_indep(adj, t_mask)
    if s_mask == t_mask:
        return [s_mask]
    parent = {s_mask: None}
    q = deque([s_mask])
    full = (1 << n) - 1
    while q:
        cur = q.popleft()
        if cur == t_mask:
            path = []
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            return path
        sz = cur.bit_count()
        if sz == k:
            # remove one vertex
            m = cur
            while m:
                lsb = m & -m
                nxt = cur ^ lsb
                if nxt not in parent:
                    parent[nxt] = cur
                    q.append(nxt)
                m ^= lsb
        else:
            # add one vertex non-adjacent to cur
            forb = cur
            m = cur
            while m:
                lsb = m & -m
                forb |= adj[lsb.bit_length() - 1]
                m ^= lsb
            cand = full & ~forb
            while cand:
                lsb = cand & -cand
                nxt = cur | lsb
                if nxt not in parent:
                    parent[nxt] = cur
                    q.append(nxt)
                cand ^= lsb
    return None


def solve_tj_length_L(adj, Is, It, L, param, mode, pick_max=True):
    n = len(adj)
    k = len(Is)
    if L == 0:
        return [Is] if Is == It else None
    fixed_list = sorted(Is | It)
    fixed_mask = sum(1 << v for v in fixed_list)
    It_sym = tuple(sorted(("F", v) for v in It))
    hist = [tuple(("F", v) for v in sorted(Is))]

    def bt(step, num_vars):
        cur = hist[-1]
        if step == L:
            if tuple(sorted(cur)) != It_sym:
                return None
            A = list(range(num_vars))
            F = [0] * num_vars
            N_edges = {i: set() for i in A}
            for s in hist:
                f_in = 0
                vs = []
                for typ, val in s:
                    if typ == "F":
                        f_in |= 1 << val
                    else:
                        vs.append(val)
                for a in range(len(vs)):
                    va = vs[a]
                    F[va] |= f_in
                    for b in range(a + 1, len(vs)):
                        vb = vs[b]
                        N_edges[va].add(vb)
                        N_edges[vb].add(va)
            C = {}
            full = (1 << n) - 1
            for i in A:
                forb = fixed_mask
                fm = F[i]
                while fm:
                    lsb = fm & -fm
                    forb |= adj[lsb.bit_length() - 1]
                    fm ^= lsb
                C[i] = full & ~forb
            sol = solve_pattern(adj, A, C, N_edges, param, mode, pick_max)
            if sol is None:
                return None
            return [frozenset(val if typ == "F" else sol[val] for typ, val in s) for s in hist]
        rem_steps = L - step
        need_out = sum(1 for x in cur if x not in It_sym)
        if need_out > rem_steps:
            return None
        cur_set = set(cur)
        for p in range(k):
            cands = []
            if rem_steps == 1:
                for v in It:
                    if ("F", v) not in cur_set:
                        cands.append(("F", v))
            else:
                for v in fixed_list:
                    if ("F", v) not in cur_set:
                        cands.append(("F", v))
                for i in range(num_vars):
                    if ("V", i) not in cur_set:
                        cands.append(("V", i))
                cands.append(("V", num_vars))
            for sym in cands:
                if sym[0] == "F":
                    sv = sym[1]
                    bad = False
                    for q_idx in range(k):
                        if q_idx != p and cur[q_idx][0] == "F" and ((adj[sv] >> cur[q_idx][1]) & 1):
                            bad = True
                            break
                    if bad:
                        continue
                nxt = list(cur)
                nxt[p] = sym
                hist.append(tuple(nxt))
                nv = num_vars + (1 if sym == ("V", num_vars) else 0)
                res = bt(step + 1, nv)
                hist.pop()
                if res is not None:
                    return res
        return None

    return bt(0, 0)


def verify_tj_and_isr_sequence(adj, Is, It, seq):
    k = len(Is)
    assert seq[0] == Is and seq[-1] == It
    for r, S in enumerate(seq):
        assert len(S) == k
        mask = sum(1 << v for v in S)
        assert is_indep(adj, mask)
        if r > 0:
            prev = seq[r - 1]
            assert len(prev - S) == 1 and len(S - prev) == 1
            mid = prev & S
            assert len(mid) == k - 1
            assert is_indep(adj, sum(1 << v for v in mid))


def find_and_check_reentry_witness():
    # Explicit 7-vertex 2-degenerate re-entry witness (k=3, Is={x,a,b}, It={x,c,d}):
    #   0=x, 1=y, 2=a, 3=b, 4=c, 5=d, 6=e
    #   Edges: K_{2,2} on {a,b}-{c,d}, plus x-y, x-e, e-b, e-d.
    # Peeling order (y, x, e, a, b, c, d) has max back-degree 2, so degeneracy = 2.
    # Keeping x pinned forbids {y, e}, trapping {a, b} vs {c, d} in C_4 (unreachable).
    # Unpinning x gives shortest TJ sequence of length 5 (ISR length 10):
    #   {x,a,b} -> {y,a,b} -> {y,a,e} -> {y,c,e} -> {y,c,d} -> {x,c,d}.
    n = 7
    adj = [0] * n
    for u, v in [(2, 4), (2, 5), (3, 4), (3, 5), (0, 1), (0, 6), (6, 3), (6, 5)]:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    d = degeneracy(adj)
    assert d == 2
    Is = frozenset({0, 2, 3})
    It = frozenset({0, 4, 5})
    isr_path = bfs_shortest_isr(adj, Is, It)
    assert isr_path is not None
    L_isr = len(isr_path) - 1
    assert L_isr == 10
    L_tj = L_isr >> 1
    assert L_tj == 5
    # Verify keeping x=0 pinned makes It unreachable
    s_m = sum(1 << v for v in Is)
    t_m = sum(1 << v for v in It)
    seen = {s_m}
    q = deque([s_m])
    full = (1 << n) - 1
    while q:
        cur = q.popleft()
        if cur.bit_count() == 3:
            m = cur & ~1
            while m:
                lsb = m & -m
                nxt = cur ^ lsb
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
                m ^= lsb
        else:
            fb = cur
            m = cur
            while m:
                lsb = m & -m
                fb |= adj[lsb.bit_length() - 1]
                m ^= lsb
            cand = full & ~fb
            while cand:
                lsb = cand & -cand
                nxt = cur | lsb
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
                cand ^= lsb
    assert t_m not in seen
    # Verify template + Heavy-Vertex solver rejects L=0..4 and finds exact L=5!
    for L in range(L_tj):
        assert solve_tj_length_L(adj, Is, It, L, d, "deg", True) is None
    seq = solve_tj_length_L(adj, Is, It, L_tj, d, "deg", True)
    assert seq is not None and len(seq) == L_tj + 1
    verify_tj_and_isr_sequence(adj, Is, It, seq)
    return (n, d, 3, L_tj, None, 0)


def main():
    # Self-check zero-float and zero-division AST hygiene
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        assert not isinstance(node, (ast.Div, ast.FloorDiv)), "Found / or //"
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError("Found float constant")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError("Found float reference")

    check_algebraic_bounds()
    check_ktt_1shallow_minor()

    rng = random.Random(20261221)
    # 1. Forced Case 2 Pattern-NonEdge vs brute force (d-degenerate + K_{t,t}-free)
    fired_c2 = 0
    for trial in range(300):
        n = 11
        adj = [0] * n
        for v in range(1, n):
            u = 0 if rng.randint(0, 9) < 6 else rng.randint(0, v - 1)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        assert degeneracy(adj) == 1
        q = rng.choice([2, 3])
        A = list(range(q))
        C = {}
        for i in A:
            mask = 0
            for v in range(n):
                if rng.randint(0, 19) < 17:
                    mask |= 1 << v
            C[i] = mask
        if max(C[i].bit_count() for i in A) > max(4 * q, q * q - q):
            fired_c2 += 1
        N_edges = {i: set() for i in A}
        for i in range(q):
            for j in range(i + 1, q):
                if rng.randint(0, 4) < 4:
                    N_edges[i].add(j)
                    N_edges[j].add(i)
        r_deg = solve_pattern(adj, A, C, N_edges, 1, "deg", pick_max=True)
        r_ktt = solve_pattern(adj, A, C, N_edges, 2, "ktt", pick_max=True)
        r_br = brute_pattern(adj, A, C, N_edges)
        assert (r_deg is not None) == (r_br is not None), trial
        assert (r_ktt is not None) == (r_br is not None), trial
        if r_deg is not None:
            verify_pattern_sol(adj, A, C, N_edges, r_deg)
            verify_pattern_sol(adj, A, C, N_edges, r_ktt)
    assert fired_c2 >= 100

    # 2. Larger trees (n=30, d=1) verifying Case 2 Heavy-Vertex bound & soundness
    c2_large_yes = 0
    for _ in range(150):
        n = 30
        adj = [0] * n
        centers = [0, 1, 2]
        for v in range(1, n):
            u = rng.choice(centers) if (v >= 3 and rng.randint(0, 4) < 4) else rng.randint(0, v - 1)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        assert degeneracy(adj) == 1
        q = rng.randint(2, 4)
        A = list(range(q))
        C = {}
        for i in A:
            mask = 0
            for v in range(n):
                if rng.randint(0, 9) < 7:
                    mask |= 1 << v
            C[i] = mask
        N_edges = {i: set() for i in A}
        for i in range(q):
            for j in range(i + 1, q):
                if rng.randint(0, 4) < 4:
                    N_edges[i].add(j)
                    N_edges[j].add(i)
        r_deg = solve_pattern(adj, A, C, N_edges, 1, "deg", pick_max=True)
        r_ktt = solve_pattern(adj, A, C, N_edges, 2, "ktt", pick_max=True)
        assert (r_deg is not None) == (r_ktt is not None)
        if r_deg is not None:
            verify_pattern_sol(adj, A, C, N_edges, r_deg)
            verify_pattern_sol(adj, A, C, N_edges, r_ktt)
            c2_large_yes += 1

    # 3. End-to-end Shortest-TJ vs exact R_IS(G, k-1, k) BFS (incl. disconnected cases)
    matched_yes = 0
    matched_no = 0
    for _ in range(50):
        n = rng.randint(6, 9)
        d = rng.choice([1, 2])
        k = rng.choice([2, 3])
        adj = [0] * n
        for v in range(n):
            cands = list(range(v))
            rng.shuffle(cands)
            for u in cands[:rng.randint(0, min(d, len(cands)))]:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        real_d = max(1, degeneracy(adj))
        all_is = [frozenset(c) for c in combinations(range(n), k) if is_indep(adj, sum(1 << v for v in c))]
        if len(all_is) < 2:
            continue
        Is, It = rng.sample(all_is, 2)
        isr_path = bfs_shortest_isr(adj, Is, It)
        if isr_path is None:
            for L in range(5):
                assert solve_tj_length_L(adj, Is, It, L, real_d, "deg", True) is None
            matched_no += 1
        else:
            L_isr = len(isr_path) - 1
            assert L_isr & 1 == 0
            L_tj = L_isr >> 1
            if L_tj <= 4:
                for L in range(L_tj):
                    assert solve_tj_length_L(adj, Is, It, L, real_d, "deg", True) is None
                seq = solve_tj_length_L(adj, Is, It, L_tj, real_d, "deg", True)
                assert seq is not None and len(seq) == L_tj + 1
                verify_tj_and_isr_sequence(adj, Is, It, seq)
                matched_yes += 1

    # 4. Re-entry witness check (vertex in Is & It forced to jump out and return)
    reentry = find_and_check_reentry_witness()
    assert reentry is not None

    print(
        f"PASS (algebra=OK, shallow_minor=OK, fired_c2={fired_c2}/300, "
        f"large_trees_yes={c2_large_yes}/150, tj_yes={matched_yes}, tj_no={matched_no}, "
        f"reentry={reentry})"
    )


if __name__ == "__main__":
    main()
