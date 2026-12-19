"""Independent exact verifier for targets/amarilli-1707.04310-cts-k1-k2-pcomplete.

Written from scratch directly from arXiv:1707.04310v3 and PROOF.md,
WITHOUT reading verify.py. Zero floating point.
"""

from collections import deque
import itertools
import random


def in_K1(w):
    # K_1 = (ab)*(eps + b A*)
    i = 0
    n = len(w)
    while i + 1 < n and w[i] == 'a' and w[i + 1] == 'b':
        i += 2
    return i == n or w[i] == 'b'


def in_K2(w):
    # K_2 = (ab)*(eps + aa A*)
    i = 0
    n = len(w)
    while i + 1 < n and w[i] == 'a' and w[i + 1] == 'b':
        i += 2
    return i == n or (i + 1 < n and w[i] == 'a' and w[i + 1] == 'a')


def swap_str(w):
    return ''.join('b' if c == 'a' else 'a' for c in w)


def greedy_K1(verts, edges, labels):
    """Lemma 4 greedy algorithm for CTS[K_1]."""
    rem = set(verts)
    adj_out = {v: set() for v in verts}
    adj_in = {v: set() for v in verts}
    for u, v in edges:
        adj_out[u].add(v)
        adj_in[v].add(u)
    while rem:
        # Step 1: b-source in G[rem]
        if any(labels[v] == 'b' and not (adj_in[v] & rem) for v in rem):
            return True
        # Step 2: profitable pair (v, w)
        found = None
        for v in sorted(rem, key=str):
            if labels[v] == 'a' and not (adj_in[v] & rem):
                for w in sorted(adj_out[v] & rem, key=str):
                    if labels[w] == 'b' and (adj_in[w] & rem) == {v}:
                        found = (v, w)
                        break
            if found:
                break
        if found:
            rem.remove(found[0])
            rem.remove(found[1])
        else:
            return False
    return True


def brute_cts(verts, edges, labels, lang_fn):
    """Exact backtracking search over ALL topological sorts of G."""
    adj_out = {v: set() for v in verts}
    indeg = {v: 0 for v in verts}
    for u, v in edges:
        if v not in adj_out[u]:
            adj_out[u].add(v)
            indeg[v] += 1
    rem = set(verts)
    def dfs(word):
        if not rem:
            return lang_fn(word)
        sources = [v for v in rem if indeg[v] == 0]
        for v in sources:
            rem.remove(v)
            for w in adj_out[v]:
                indeg[w] -= 1
            ok = dfs(word + labels[v])
            for w in adj_out[v]:
                indeg[w] += 1
            rem.add(v)
            if ok:
                return True
        return False
    return dfs('')


def frame_dag(verts, edges, labels, c, d):
    new_v = list(verts) + ['__r', '__q']
    new_l = {v: ('b' if labels[v] == 'a' else 'a') for v in verts}
    new_l['__r'] = c
    new_l['__q'] = d
    new_e = list(edges) + [('__r', v) for v in verts] + [(v, '__q') for v in verts]
    return new_v, new_e, new_l


def build_nand_to_k1(n, xs, gates):
    """Exact Theorem 5 reduction NAND-CVP -> CTS[K_1].
    gates: list of (u, v) for g = n+1 .. m (1-indexed, u,v in 1..g-1).
    """
    m = n + len(gates)
    vals = {i: xs[i - 1] for i in range(1, n + 1)}
    # Build C' nodes and compute vals
    c_nodes = []  # (id, kind, parents)
    p_val = {}
    for i in range(1, n + 1):
        for tag, val in [('T', xs[i - 1]), ('F', 1 - xs[i - 1])]:
            pid = (i, tag)
            c_nodes.append((pid, 'IN', []))
            p_val[pid] = val
    for idx, (u, v) in enumerate(gates):
        g = n + 1 + idx
        assert 1 <= u < g and 1 <= v < g
        vg = 1 - vals[u] * vals[v]
        vals[g] = vg
        # 1. (g, F)
        ps_f = sorted({(u, 'T'), (v, 'T')})
        c_nodes.append(((g, 'F'), 'AND', ps_f))
        p_val[(g, 'F')] = vals[u] & vals[v]
        # 2. (g, mid)
        c_nodes.append(((g, 'mid'), 'AND', [(u, 'F')]))
        p_val[(g, 'mid')] = 1 - vals[u]
        # 3. (g, h)
        ps_h = [(u, 'T'), (v, 'F')]
        c_nodes.append(((g, 'h'), 'AND', ps_h))
        p_val[(g, 'h')] = vals[u] & (1 - vals[v])
        # 4. (g, T)
        c_nodes.append(((g, 'T'), 'DOR', [(g, 'mid'), (g, 'h')]))
        assert p_val[(g, 'mid')] + p_val[(g, 'h')] == vg
        p_val[(g, 'T')] = vg
    # Final unary AND
    c_nodes.append((('fin',), 'AND', [(m, 'T')]))
    p_val[('fin',)] = vals[m]

    # Build G
    verts = ['s', 'b_win']
    labels = {'s': 'a', 'b_win': 'b'}
    edges = []
    for pid, kind, parents in c_nodes:
        ap = ('a', pid)
        verts.append(ap)
        labels[ap] = 'a'
        if kind == 'IN':
            if p_val[pid] == 1:
                bp = ('b', pid)
                verts.append(bp)
                labels[bp] = 'b'
                edges.append((ap, bp))
            else:
                edges.append(('s', ap))
        elif kind == 'AND':
            for q in parents:
                edges.append((('a', q), ap))
            bp = ('b', pid)
            verts.append(bp)
            labels[bp] = 'b'
            edges.append((ap, bp))
        elif kind == 'DOR':
            q1, q2 = parents
            b1, b2 = ('b1', pid), ('b2', pid)
            verts.extend([b1, b2])
            labels[b1] = labels[b2] = 'b'
            edges.extend([(('a', q1), b1), (ap, b1), (('a', q2), b2), (ap, b2)])
    edges.append((('a', ('fin',)), 'b_win'))

    # Verify in-degree <= 2, no duplicate edges, acyclicity, size <= 9m + 4
    assert len(verts) <= 9 * m + 4
    edge_set = set(edges)
    assert len(edge_set) == len(edges), "Duplicate edge!"
    indeg = {v: 0 for v in verts}
    adj = {v: [] for v in verts}
    for u, v in edges:
        indeg[v] += 1
        adj[u].append(v)
    assert all(d <= 2 for d in indeg.values())
    q = deque(v for v in verts if indeg[v] == 0)
    seen = 0
    while q:
        u = q.popleft()
        seen += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    assert seen == len(verts), "Cycle!"
    return verts, edges, labels, vals[m]


def test_lemma3():
    # Check ALL words of length 0..10 (2047 words) + parity bug in closureproof.tex L72
    total = 0
    for L in range(11):
        for tup in itertools.product('ab', repeat=L):
            w = ''.join(tup)
            sw = swap_str(w)
            assert in_K1(w) == in_K2('a' + sw + 'b')
            if L % 2 == 0:
                assert in_K2(w) == in_K1('a' + sw + 'b')
            else:
                assert in_K2(w) == in_K1('a' + sw + 'a')
            total += 1
    # L72 counterexample: w='b' -> 'abb' in K1, 'a' not in K2
    assert in_K1('abb') and not in_K2('a')
    print(f"Lemma 3 OK: {total} words (len 0..10) + L72 bug reproduced")


def test_lemma4():
    rng = random.Random(12345)
    for trial in range(400):
        n = rng.randint(1, 7)
        verts = list(range(n))
        edges = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.35]
        labels = {i: rng.choice('ab') for i in verts}
        g_res = greedy_K1(verts, edges, labels)
        b_res = brute_cts(verts, edges, labels, in_K1)
        assert g_res == b_res, (verts, edges, labels, g_res, b_res)
        if n <= 5:
            # Also check frame_dag reduction to K_2!
            fv, fe, fl = frame_dag(verts, edges, labels, 'a', 'b')
            assert brute_cts(fv, fe, fl, in_K2) == b_res
            # And K_2 -> K_1!
            b2 = brute_cts(verts, edges, labels, in_K2)
            d = 'b' if n % 2 == 0 else 'a'
            f2v, f2e, f2l = frame_dag(verts, edges, labels, 'a', d)
            assert greedy_K1(f2v, f2e, f2l) == b2
    print("Lemma 4 & frame_dag OK: 400 random DAGs vs brute-force exact match")


def test_theorem5():
    rng = random.Random(67890)
    # 1. Edge cases: m=n (no gates), duplicate inputs u=v
    for xs in ([0], [1], [0, 1]):
        v, e, l, val = build_nand_to_k1(len(xs), xs, [])
        assert greedy_K1(v, e, l) == (val == 1)
    for xs in ([0], [1]):
        v, e, l, val = build_nand_to_k1(1, xs, [(1, 1)])
        assert greedy_K1(v, e, l) == (val == 1)
        v2, e2, l2, val2 = build_nand_to_k1(1, xs, [(1, 1), (2, 2)])
        assert greedy_K1(v2, e2, l2) == (val2 == 1)

    # 2. 1000 random NAND circuits (up to 15 gates, incl. duplicate inputs u==v)
    yes_cnt = no_cnt = 0
    for trial in range(1000):
        n = rng.randint(1, 5)
        xs = [rng.randint(0, 1) for _ in range(n)]
        ng = rng.randint(1, 15)
        gates = []
        for g in range(n + 1, n + ng + 1):
            u = rng.randint(1, g - 1)
            v = rng.randint(1, g - 1)
            gates.append((u, v))
        verts, edges, labels, val = build_nand_to_k1(n, xs, gates)
        got = greedy_K1(verts, edges, labels)
        assert got == (val == 1), (n, xs, gates, val, got)
        if val == 1:
            yes_cnt += 1
        else:
            no_cnt += 1

    # 3. Exhaustive brute-force topological-sort check on ALL 2^2 * 4 = 16 2-input 1-gate NANDs (wait: |V|=12)
    # Use 1-input 0-gate (|V|=5) and 2-input 0-gate (|V|=7) and 1-input 1-gate (|V|=14 too big for all perms? No, pruned!)
    bf_cnt = 0
    for n in (1, 2):
        for xs in itertools.product((0, 1), repeat=n):
            verts, edges, labels, val = build_nand_to_k1(n, list(xs), [])
            assert brute_cts(verts, edges, labels, in_K1) == (val == 1)
            fv, fe, fl = frame_dag(verts, edges, labels, 'a', 'b')
            assert brute_cts(fv, fe, fl, in_K2) == (val == 1)
            bf_cnt += 1

    print(f"Theorem 5 OK: 1000 random NAND-CVP (yes={yes_cnt}, no={no_cnt}) + {bf_cnt} brute-force K1/K2 checks passed")


if __name__ == "__main__":
    test_lemma3()
    test_lemma4()
    test_theorem5()
    print("PASS")
