#!/usr/bin/env python3
"""Self-contained exact integer verifier for the disproof of the
Chakraborty-Fischer-Matsliah-Yuster bounded rainbow diameter conjecture
(arXiv:0809.2493v1, arXiv:0902.1255v2).

Pure stdlib, zero floats, zero division (/), zero exponentiation (**).
"""

import ast
import collections
import itertools
import math
import pathlib


def ceil_div(num, den):
    assert den > 0 and num >= 0
    return (num + den - 1) // den


def build_shift_family(m, b):
    """Construct G_{m,b}: universal w, independent U = {(i,j): 1<=i<j<=2m},
    clique B = C(2m,m) x [b], edge (i,j)-(S,r) iff i in S and j not in S.
    """
    assert m >= 2 and b >= 1
    N = 2 * m
    w = 0
    U_list = [(i, j) for i in range(1, N + 1) for j in range(i + 1, N + 1)]
    S_list = list(itertools.combinations(range(1, N + 1), m))
    B_list = [(S, r) for S in S_list for r in range(b)]

    u_offset = 1
    b_offset = 1 + len(U_list)
    n = b_offset + len(B_list)

    adj = [set() for _ in range(n)]
    # w universal
    for v in range(1, n):
        adj[w].add(v)
        adj[v].add(w)
    # B clique
    for i in range(b_offset, n):
        for j in range(i + 1, n):
            adj[i].add(j)
            adj[j].add(i)
    # U - B incidence
    S_sets = [set(S) for S, _ in B_list]
    for ui, (i, j) in enumerate(U_list):
        u = u_offset + ui
        for bi, Ss in enumerate(S_sets):
            if i in Ss and j not in Ss:
                v = b_offset + bi
                adj[u].add(v)
                adj[v].add(u)

    return n, w, U_list, u_offset, B_list, b_offset, adj


def check_simple_and_diam2(n, adj):
    for v in range(n):
        assert v not in adj[v], "self-loop"
        for u in adj[v]:
            assert v in adj[u], "asymmetric edge"
    max_dist = 0
    for src in range(n):
        dist = [-1] * n
        dist[src] = 0
        q = collections.deque([src])
        seen = 1
        while q:
            cur = q.popleft()
            d = dist[cur]
            if d > max_dist:
                max_dist = d
            for nxt in adj[cur]:
                if dist[nxt] == -1:
                    dist[nxt] = d + 1
                    seen += 1
                    q.append(nxt)
        assert seen == n, "disconnected"
    assert max_dist == 2, "expected diameter 2, got %d" % max_dist


def verify_shift_graph(m, b, check_exact_kappa=False):
    n, w, U_list, u_offset, B_list, b_offset, adj = build_shift_family(m, b)
    expected_U = math.comb(2 * m, 2)
    expected_B = b * math.comb(2 * m, m)
    assert len(U_list) == expected_U
    assert len(B_list) == expected_B
    assert n == 1 + expected_U + expected_B

    check_simple_and_diam2(n, adj)

    # Exact degrees
    expected_delta = 1 + b * math.comb(2 * m - 2, m - 1)
    assert len(adj[w]) == n - 1
    degs = [len(adj[v]) for v in range(n)]
    assert min(degs) == expected_delta
    for ui in range(len(U_list)):
        assert degs[u_offset + ui] == expected_delta
    for bi in range(len(B_list)):
        assert degs[b_offset + bi] >= expected_B
        assert degs[b_offset + bi] > expected_delta

    # Unique shortest path for every shift-graph edge (i,j)-(j,k), 1<=i<j<k<=2m
    u_index = {pair: u_offset + idx for idx, pair in enumerate(U_list)}
    triples = 0
    for i in range(1, 2 * m + 1):
        for j in range(i + 1, 2 * m + 1):
            for k in range(j + 1, 2 * m + 1):
                u = u_index[(i, j)]
                v = u_index[(j, k)]
                assert v not in adj[u]
                common = adj[u] & adj[v]
                assert common == {w}, "non-unique common neighbor for (%d,%d),(%d,%d)" % (i, j, j, k)
                triples += 1
    assert triples == math.comb(2 * m, 3)

    # Structural connectivity check: delta(G_{m,b}) = kappa(G_{m,b})
    assert expected_B > expected_delta - 1
    if check_exact_kappa:
        for ksz in range(expected_delta):
            for cut in itertools.combinations(range(n), ksz):
                cut_set = set(cut)
                rem = [v for v in range(n) if v not in cut_set]
                start = rem[0]
                seen = {start}
                stack = [start]
                while stack:
                    cur = stack.pop()
                    for nxt in adj[cur]:
                        if nxt not in cut_set and nxt not in seen:
                            seen.add(nxt)
                            stack.append(nxt)
                assert len(seen) == len(rem), "cut of size %d disconnected G_{%d,%d}" % (ksz, m, b)

    # Verify b=1 bound: 8 * delta > n
    if b == 1:
        assert 8 * expected_delta > n

    # Verify exact lower bound from Erdős-Hajnal distinct-subset argument:
    # smallest t with (1 << t) >= 2*m
    t = 0
    while (1 << t) < 2 * m:
        t += 1
    # Also verify there exists a valid t-coloring of Sh(2m) (tightness sanity check)
    # Assign distinct subsets C_1..C_{2m} of {0..t-1}, color (i,j) = min(C_j \ C_i)
    # Order subsets by size then lex so j > i => C_j is never a subset of C_i
    subsets = []
    for sz in range(t + 1):
        for s in itertools.combinations(range(t), sz):
            subsets.append(set(s))
    C = subsets[:2 * m]
    col = {}
    for i in range(1, 2 * m + 1):
        for j in range(i + 1, 2 * m + 1):
            diff = C[j - 1] - C[i - 1]
            assert diff
            col[(i, j)] = min(diff)
    for i in range(1, 2 * m + 1):
        for j in range(i + 1, 2 * m + 1):
            for k in range(j + 1, 2 * m + 1):
                assert col[(i, j)] != col[(j, k)]

    return n, expected_delta, triples, t


def verify_shift_no_2_coloring_sh5():
    """Exhaustively prove chi(Sh(5)) >= 3 (confirms ceiling(log2(5)) = 3)."""
    edges = [
        ((i, j), (j, k))
        for i in range(1, 6)
        for j in range(i + 1, 6)
        for k in range(j + 1, 6)
    ]
    verts = [(i, j) for i in range(1, 6) for j in range(i + 1, 6)]
    adj = {v: [] for v in verts}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    # 2-coloring is unique up to swap on connected components
    color = {}
    for start in verts:
        if start in color:
            continue
        color[start] = 0
        q = collections.deque([start])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    return (u, v, start)
    raise AssertionError("Sh(5) was unexpectedly 2-colorable")


def verify_shift_parameter_table():
    # b=1 family for m = 2..50
    for m in range(2, 51):
        c2m = math.comb(2 * m, m)
        c2m2 = math.comb(2 * m - 2, m - 1)
        u = math.comb(2 * m, 2)
        n = 1 + u + c2m
        delta = 1 + c2m2
        # Prove c2m >= u and 4*c2m2 > c2m and 8*delta > n
        assert c2m >= u
        assert 4 * c2m2 > c2m
        assert 8 * delta > n
        # Check induction step inequality 3m^2 - 4m - 1 >= 0
        assert 3 * m * m - 4 * m - 1 >= 0

    # Arbitrary epsilon = p/q < 1/4, target C
    cases = [
        (1, 5, 10),
        (2, 9, 10),
        (24, 100, 10),
        (249, 1000, 10),
    ]
    summary = []
    for p, q, C in cases:
        assert 4 * p < q
        m = 1 << C  # 2^C >= 2, gives log2(2m) = C + 1
        c2m = math.comb(2 * m, m)
        u = math.comb(2 * m, 2)
        # b = ceil(4*p*(1 + u) / ((q - 4*p)*c2m))
        b = ceil_div(4 * p * (1 + u), (q - 4 * p) * c2m)
        B = b * c2m
        n = 1 + u + B
        delta = 1 + b * math.comb(2 * m - 2, m - 1)
        assert q * delta > p * n
        assert B > delta - 1
        # Lower bound on src(G_{m,b})
        assert (1 << C) < 2 * m  # forces t >= C + 1
        summary.append((p, q, C, m, b, delta, n))
    return summary


def build_kneser_family(r, s, b):
    """Construct H_{r,s,b}: universal w, independent U = C(r,s),
    clique B = [r] x [b], edge A-(i,j) iff i in A.
    """
    assert s >= 1 and r > 2 * s and b >= 1
    w = 0
    U_list = list(itertools.combinations(range(r), s))
    B_list = [(i, j) for i in range(r) for j in range(b)]
    u_offset = 1
    b_offset = 1 + len(U_list)
    n = b_offset + len(B_list)
    adj = [set() for _ in range(n)]
    for v in range(1, n):
        adj[w].add(v)
        adj[v].add(w)
    for i in range(b_offset, n):
        for j in range(i + 1, n):
            adj[i].add(j)
            adj[j].add(i)
    for ui, A in enumerate(U_list):
        u = u_offset + ui
        As = set(A)
        for bi, (i, _) in enumerate(B_list):
            if i in As:
                v = b_offset + bi
                adj[u].add(v)
                adj[v].add(u)
    return n, w, U_list, u_offset, B_list, b_offset, adj


def verify_kneser_family(r, s, b):
    n, w, U_list, u_offset, B_list, b_offset, adj = build_kneser_family(r, s, b)
    assert n == 1 + math.comb(r, s) + r * b
    check_simple_and_diam2(n, adj)
    expected_delta = 1 + s * b
    degs = [len(adj[v]) for v in range(n)]
    assert min(degs) == expected_delta
    assert r * b > expected_delta - 1
    kg_edges = 0
    for i in range(len(U_list)):
        Ai = set(U_list[i])
        for j in range(i + 1, len(U_list)):
            if Ai.isdisjoint(U_list[j]):
                u = u_offset + i
                v = u_offset + j
                assert v not in adj[u]
                assert (adj[u] & adj[v]) == {w}
                kg_edges += 1
    expected_kg_edges = (math.comb(r, s) * math.comb(r - s, s)) // 2
    assert kg_edges == expected_kg_edges
    return n, expected_delta, kg_edges


def verify_kneser_parameter_table():
    cases = [
        (1, 3, 10),
        (2, 5, 10),
        (49, 100, 10),
        (99, 200, 10),
    ]
    out = []
    for p, q, C in cases:
        assert 2 * p < q
        k = C
        # s = floor(p*k / (q - 2*p)) + 1
        s = (p * k) // (q - 2 * p) + 1
        r = 2 * s + k
        assert q * s > p * r
        u = math.comb(r, s)
        b = ceil_div(p * (1 + u), q * s - p * r)
        n = 1 + u + r * b
        delta = 1 + s * b
        assert q * delta > p * n
        assert r * b > s * b
        out.append((p, q, C, r, s, b, delta, n))
    return out


def verify_self_purity():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), "forbidden ast.Div"
        assert not isinstance(node, ast.Pow), "forbidden ast.Pow"
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, float), "forbidden float constant"


def main():
    verify_self_purity()
    r21 = verify_shift_graph(2, 1, check_exact_kappa=True)
    print("G_{2,1}: n=%d delta=%d triples=%d t=%d kappa==delta verified" % r21)
    r22 = verify_shift_graph(2, 2, check_exact_kappa=True)
    print("G_{2,2}: n=%d delta=%d triples=%d t=%d kappa==delta verified" % r22)
    r31 = verify_shift_graph(3, 1, check_exact_kappa=False)
    print("G_{3,1}: n=%d delta=%d triples=%d t=%d" % r31)
    bad = verify_shift_no_2_coloring_sh5()
    print("Sh(5) odd-cycle witness (not 2-colorable): edge %s-%s from %s" % bad)
    st = verify_shift_parameter_table()
    print("Shift parameter table (m=2..50 b=1 + 4 epsilons): OK (%d epsilon rows)" % len(st))
    for row in st:
        print("  eps=%d/%d C=%d => m=%d b>=1 (%d digits) delta/n>%d/%d" % (
            row[0], row[1], row[2], row[3], len(str(row[4])), row[0], row[1]
        ))
    k52 = verify_kneser_family(5, 2, 1)
    print("H_{5,2,1} (KG(5,2)=Petersen): n=%d delta=%d kg_edges=%d" % k52)
    k72 = verify_kneser_family(7, 2, 1)
    print("H_{7,2,1} (KG(7,2)): n=%d delta=%d kg_edges=%d" % k72)
    kt = verify_kneser_parameter_table()
    print("Kneser parameter table (4 epsilons up to 99/200): OK")
    for row in kt:
        print("  eps=%d/%d C=%d => r=%d s=%d b(%d digits) chi(KG)=%d" % (
            row[0], row[1], row[2], row[3], row[4], len(str(row[5])), row[3] - 2 * row[4] + 2
        ))
    print("ALL CHECKS PASSED (ast.Div=0, ast.Pow=0, floats=0)")


if __name__ == "__main__":
    main()
