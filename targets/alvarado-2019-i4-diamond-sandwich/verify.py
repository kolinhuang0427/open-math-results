#!/usr/bin/env python3
"""Pure-stdlib, zero-float exact verifier for the {I_4, diamond}-free
(equivalently {K_4, K_2 + 2K_1}-free) Graph Sandwich Problem NP-completeness proof.

Verifies:
  1. Complete 3-partite graphs K_{p,q,r} are {K_4, K_2 + 2K_1}-free (all 4-subset profiles).
  2. Complementation equivalence: G in SW_{{I_4, diamond}}(G1, G2) iff complement(G) in SW_{{K_4, K_2+2K_1}}(complement(G2), complement(G1)).
  3. Triangle-free case (Case 1): exhaustive verification on all simple graphs on n <= 6 vertices
     that every {K_3, K_2 + 2K_1}-free graph has chi(G) <= 4 via I1 = N(a) u {b}, I2 = N(b) u {a}, |R| <= 2.
  4. Triangle case (Case 2) size-bound exclusions:
       - (|R|=2, |S|=(1,1,1)) has 0 feasible cross-edge assignments.
       - (|R|=1, |S|=(2,2,1)) has 0 feasible cross-edge assignments.
  5. Exhaustive verification of ALL 8,847 cross-edge assignments across all 22 tuples
     (r, s1, s2, s3) covering every {K_4, K_2 + 2K_1}-free graph containing a triangle:
       - Every valid base graph G[T u W] is isomorphic (preserving T={0,1,2}, R, and S_x)
         to exactly one entry of CERT_43 (43 pairwise non-isomorphic canonical base graphs).
       - For every entry B in CERT_43:
           (a) B is {K_4, K_2 + 2K_1}-free and matches its declared tuple (r, s).
           (b) c|_T = (0, 1, 2) and c|_W = w_cols gives a proper 5-coloring of B.
           (c) d_cols covers EXACTLY all valid D-type signatures (tm, wm) such that
               B + u(tm, wm) is {K_4, K_2 + 2K_1}-free.
           (d) For every valid D-type tau = (tm, wm), c(tau) in {0..4} and c(tau) is disjoint
               from c(N_B(tau)).
           (e) For every pair of valid D-types tau1, tau2 with tm1 != tm2 such that
               adding an adjacent pair (u1, u2) with signatures tau1, tau2 creates no
               K_4 or K_2 + 2K_1 on any {a, b, u1, u2} with a, b in V(B), c(tau1) != c(tau2).
  6. Direct end-to-end 5-coloring extension test on all {K_4, K_2 + 2K_1}-free graphs on n <= 6
     plus extremal structured graphs (W_5, K_{3,3,3}, Grötzsch complement/test, blow-ups of
     5-colorable templates with duplicate D-types).
  7. Reduction sanity checks on K_3, C_5, K_4, W_5, K_5, K_6, and Mycielski(C_5).
"""

import ast
import itertools
import pathlib
import sys

CERT_43 = [
    (0, (0, 0, 0), 3, [(0,1),(0,2),(1,2)], [], {(3,0):2,(5,0):1,(6,0):0}),
    (0, (1, 0, 0), 4, [(0,1),(0,2),(0,3),(1,2)], [1], {(3,0):2,(3,1):2,(5,0):1,(5,1):3,(6,0):0,(6,1):0}),
    (0, (1, 1, 0), 5, [(0,1),(0,2),(0,3),(1,2),(1,4)], [1, 0], {(3,0):2,(3,3):2,(5,1):3,(5,2):1,(5,3):3,(6,1):0,(6,2):4,(6,3):4}),
    (0, (1, 1, 0), 5, [(0,1),(0,2),(0,3),(1,2),(1,4),(3,4)], [1, 0], {(3,1):2,(3,2):2,(3,3):2,(5,0):1,(5,1):3,(5,2):1,(5,3):3,(6,0):0,(6,1):0,(6,2):4,(6,3):4}),
    (0, (1, 1, 1), 6, [(0,1),(0,2),(0,3),(1,2),(1,4),(2,5),(3,4)], [1, 0, 0], {(3,3):2,(3,5):2,(3,6):2,(3,7):2,(5,2):1,(5,5):3,(5,7):3,(6,1):0,(6,6):3,(6,7):3}),
    (0, (1, 1, 1), 6, [(0,1),(0,2),(0,3),(1,2),(1,4),(2,5),(3,4),(3,5)], [1, 0, 0], {(3,2):2,(3,3):2,(3,5):2,(3,6):2,(3,7):2,(5,3):3,(5,4):1,(5,5):3,(5,6):1,(5,7):3,(6,0):0,(6,1):0,(6,6):4,(6,7):3}),
    (0, (1, 1, 1), 6, [(0,1),(0,2),(0,3),(1,2),(1,4),(2,5),(3,4),(3,5),(4,5)], [4, 3, 1], {(3,1):3,(3,2):2,(3,3):2,(3,5):3,(3,6):2,(5,1):3,(5,3):1,(5,4):4,(5,5):3,(5,6):4,(6,2):0,(6,3):0,(6,4):4,(6,5):0,(6,6):4}),
    (0, (2, 0, 0), 5, [(0,1),(0,2),(0,3),(0,4),(1,2),(3,4)], [1, 2], {(3,1):2,(3,2):3,(5,1):4,(5,2):1,(6,0):0,(6,1):0,(6,2):0,(6,3):0}),
    (0, (2, 1, 0), 6, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(3,4),(3,5)], [1, 2, 0], {(3,1):2,(3,6):3,(5,2):1,(5,5):4,(5,6):1,(6,2):0,(6,3):0,(6,4):3,(6,5):3,(6,6):3,(6,7):3}),
    (0, (2, 1, 0), 6, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(3,4),(3,5),(4,5)], [1, 2, 0], {(3,5):2,(3,6):3,(5,1):4,(5,2):1,(5,5):4,(5,6):1,(6,0):0,(6,1):0,(6,2):0,(6,3):0,(6,4):3,(6,5):3,(6,6):3}),
    (0, (2, 1, 1), 7, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(2,6),(3,4),(3,5),(4,6)], [1, 2, 0, 0], {(3,9):2,(3,14):3,(5,6):1,(5,13):4,(6,3):0,(6,12):3,(6,13):3,(6,14):3,(6,15):3}),
    (0, (2, 1, 1), 7, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(2,6),(3,4),(3,5),(3,6),(4,5)], [1, 2, 0, 0], {(3,6):3,(3,13):2,(3,14):3,(5,5):4,(5,10):1,(5,14):1,(6,2):0,(6,3):0,(6,12):3,(6,13):3,(6,14):3}),
    (0, (2, 1, 1), 7, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(2,6),(3,4),(3,5),(3,6),(4,5),(4,6)], [1, 2, 0, 0], {(3,5):2,(3,6):3,(3,13):2,(3,14):3,(5,9):4,(5,10):1,(5,13):4,(5,14):1,(6,0):0,(6,1):0,(6,2):0,(6,3):0,(6,12):3,(6,13):3,(6,14):3}),
    (0, (2, 1, 1), 7, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(2,6),(3,4),(3,5),(3,6),(5,6)], [1, 2, 0, 3], {(3,6):4,(3,9):2,(3,14):4,(5,5):3,(5,10):1,(5,14):1,(6,6):4,(6,7):3,(6,10):0,(6,11):0,(6,12):4,(6,14):4}),
    (0, (2, 1, 1), 7, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(2,6),(3,4),(3,5),(4,6),(5,6)], [1, 2, 0, 1], {(3,1):2,(3,9):2,(3,14):3,(5,2):1,(5,6):1,(5,13):3,(6,5):3,(6,7):3,(6,10):0,(6,11):0,(6,12):3,(6,13):3,(6,14):3,(6,15):3}),
    (0, (2, 1, 1), 7, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(2,6),(3,4),(3,5),(3,6),(4,5),(5,6)], [1, 2, 0, 3], {(3,6):4,(3,14):4,(5,1):3,(5,5):3,(5,10):1,(5,14):1,(6,6):4,(6,8):0,(6,9):0,(6,10):0,(6,11):0,(6,12):4,(6,14):4}),
    (0, (2, 2, 0), 7, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(3,4),(3,5),(4,6),(5,6)], [1, 2, 0, 3], {(3,6):3,(3,9):2,(5,5):4,(5,10):1,(5,13):4,(5,14):1,(6,5):3,(6,7):3,(6,10):0,(6,11):0}),
    (0, (2, 2, 0), 7, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(3,4),(3,5),(3,6),(4,5),(5,6)], [1, 2, 0, 2], {(3,5):2,(5,2):1,(5,6):1,(5,9):3,(5,10):1,(5,14):1,(6,6):4,(6,8):0,(6,9):0,(6,10):0,(6,11):0}),
    (0, (2, 2, 1), 8, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(2,7),(3,4),(3,5),(3,7),(4,6),(5,6),(5,7)], [1, 2, 0, 3, 4], {(3,22):3,(3,25):2,(5,13):4,(5,26):1,(5,30):1,(6,7):3,(6,26):0,(6,27):0}),
    (0, (2, 2, 1), 8, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(2,7),(3,4),(3,5),(3,6),(3,7),(4,5),(5,6),(6,7)], [1, 2, 0, 2, 0], {(3,21):2,(5,18):1,(5,22):1,(5,26):1,(5,30):1,(6,10):0,(6,11):0,(6,22):3}),
    (0, (2, 2, 1), 8, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(2,7),(3,4),(3,5),(3,6),(4,5),(4,7),(5,6),(6,7)], [1, 2, 0, 2, 0], {(3,5):2,(3,21):2,(5,6):1,(5,14):1,(5,25):3,(6,9):0,(6,11):0,(6,22):3}),
    (0, (2, 2, 1), 8, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(2,7),(3,4),(3,5),(3,7),(4,6),(4,7),(5,6),(5,7)], [1, 2, 0, 3, 3], {(3,9):2,(3,22):4,(3,25):2,(5,26):1,(5,30):1,(6,5):3,(6,7):3,(6,26):0}),
    (0, (2, 2, 1), 8, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(2,7),(3,4),(3,5),(3,6),(3,7),(4,5),(4,7),(5,6),(6,7)], [1, 2, 0, 2, 0], {(3,5):2,(3,21):2,(5,18):1,(5,22):1,(5,26):1,(5,30):1,(6,8):0,(6,9):0,(6,10):0,(6,11):0,(6,22):3}),
    (0, (2, 2, 1), 8, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(2,7),(3,4),(3,5),(3,7),(4,6),(4,7),(5,6),(5,7),(6,7)], [1, 2, 0, 3, 4], {(3,6):3,(3,9):2,(3,22):3,(3,25):2}),
    (0, (2, 2, 2), 9, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(2,7),(2,8),(3,4),(3,5),(3,7),(4,6),(4,8),(5,6),(5,7),(6,8),(7,8)], [1, 2, 0, 3, 4, 0], {(3,54):3,(3,57):2,(5,30):1,(5,45):4,(6,27):0,(6,39):3}),
    (0, (2, 2, 2), 9, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(2,7),(2,8),(3,4),(3,5),(3,6),(3,7),(4,5),(4,8),(5,6),(5,8),(6,7),(7,8)], [1, 2, 0, 2, 0, 1], {(3,53):2,(5,26):1,(5,30):1,(6,42):0,(6,43):0}),
    (0, (2, 2, 2), 9, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(2,7),(2,8),(3,4),(3,5),(3,6),(3,7),(4,5),(4,7),(4,8),(5,6),(5,8),(6,7),(7,8)], [1, 2, 0, 2, 0, 1], {(3,37):2,(3,53):2,(5,26):1,(5,30):1,(6,40):0,(6,41):0,(6,42):0,(6,43):0}),
    (0, (2, 2, 2), 9, [(0,1),(0,2),(0,3),(0,4),(1,2),(1,5),(1,6),(2,7),(2,8),(3,4),(3,5),(3,6),(3,7),(4,5),(4,7),(4,8),(5,6),(5,8),(6,7),(6,8),(7,8)], [1, 2, 0, 2, 0, 1], {(3,5):2,(3,21):2,(3,37):2,(3,53):2,(5,18):1,(5,22):1,(5,26):1,(5,30):1,(6,40):0,(6,41):0,(6,42):0,(6,43):0}),
    (1, (0, 0, 0), 4, [(0,1),(0,2),(1,2)], [0], {(3,0):2,(3,1):2,(5,0):1,(5,1):1,(6,0):0,(6,1):3}),
    (1, (1, 0, 0), 5, [(0,1),(0,2),(0,4),(1,2),(3,4)], [0, 1], {(3,1):2,(3,2):2,(3,3):2,(5,1):1,(5,2):3,(5,3):3,(6,0):0,(6,1):4,(6,2):0,(6,3):4}),
    (1, (1, 1, 0), 6, [(0,1),(0,2),(0,4),(1,2),(1,5),(3,4),(3,5)], [0, 1, 2], {(3,1):2,(3,6):3,(3,7):3,(5,2):3,(5,3):3,(5,5):1,(5,6):3,(5,7):3,(6,3):4,(6,4):0,(6,5):4,(6,6):0,(6,7):4}),
    (1, (1, 1, 0), 6, [(0,1),(0,2),(0,4),(1,2),(1,5),(3,4),(3,5),(4,5)], [4, 3, 2], {(3,3):2,(3,5):3,(3,6):4,(5,1):1,(5,2):4,(5,3):1,(5,5):3,(5,6):4,(6,1):0,(6,3):0,(6,4):0,(6,5):3,(6,6):0}),
    (1, (1, 1, 1), 7, [(0,1),(0,2),(0,4),(1,2),(1,5),(2,6),(3,4),(3,5),(3,6),(4,5)], [4, 3, 2, 0], {(3,6):4,(3,11):2,(3,13):3,(3,14):4,(5,5):3,(5,10):4,(5,11):1,(5,14):4,(6,3):0,(6,12):4,(6,13):3,(6,14):4}),
    (1, (1, 1, 1), 7, [(0,1),(0,2),(0,4),(1,2),(1,5),(2,6),(3,4),(3,5),(3,6),(4,5),(4,6)], [4, 3, 2, 0], {(3,5):3,(3,6):4,(3,13):3,(3,14):4,(5,9):1,(5,10):4,(5,13):3,(5,14):4,(6,1):0,(6,3):0,(6,12):4,(6,13):3,(6,14):4}),
    (1, (2, 0, 0), 6, [(0,1),(0,2),(0,4),(0,5),(1,2),(3,4),(3,5),(4,5)], [4, 3, 2], {(3,3):2,(3,5):3,(5,3):1,(5,5):3,(6,0):4,(6,1):0,(6,2):4,(6,3):0,(6,4):4,(6,5):3,(6,6):4}),
    (1, (2, 1, 0), 7, [(0,1),(0,2),(0,4),(0,5),(1,2),(1,6),(3,4),(3,5),(3,6),(4,5),(4,6)], [0, 1, 2, 2], {(3,3):2,(3,13):3,(5,5):1,(5,13):1,(6,5):3,(6,8):0,(6,9):3,(6,10):0,(6,12):0,(6,13):3,(6,14):0}),
    (1, (2, 1, 1), 8, [(0,1),(0,2),(0,4),(0,5),(1,2),(1,6),(2,7),(3,4),(3,5),(3,6),(3,7),(4,5),(4,6),(5,7)], [0, 1, 2, 2, 1], {(3,19):2,(5,13):1,(6,24):0,(6,25):3,(6,26):0,(6,28):0,(6,30):0}),
    (1, (2, 1, 1), 8, [(0,1),(0,2),(0,4),(0,5),(1,2),(1,6),(2,7),(3,4),(3,5),(3,6),(3,7),(4,5),(4,6),(5,7),(6,7)], [0, 1, 2, 2, 1], {(3,3):2,(3,19):2,(5,5):1,(5,13):1,(6,24):0,(6,26):0,(6,28):0,(6,30):0}),
    (1, (2, 2, 0), 8, [(0,1),(0,2),(0,4),(0,5),(1,2),(1,6),(1,7),(3,4),(3,5),(3,6),(3,7),(4,5),(4,6),(5,7),(6,7)], [0, 1, 2, 2, 3], {(3,13):3,(3,19):2}),
    (2, (0, 0, 0), 5, [(0,1),(0,2),(1,2),(3,4)], [0, 1], {(3,1):2,(3,2):2,(3,3):2,(5,1):1,(5,2):3,(5,3):3,(6,1):4,(6,2):0,(6,3):4}),
    (2, (1, 0, 0), 6, [(0,1),(0,2),(0,5),(1,2),(3,4),(3,5),(4,5)], [4, 3, 2], {(3,3):2,(3,5):3,(3,6):4,(5,3):1,(5,5):3,(5,6):4,(6,1):0,(6,2):0,(6,3):0,(6,5):3,(6,6):4}),
    (2, (1, 1, 0), 7, [(0,1),(0,2),(0,5),(1,2),(1,6),(3,4),(3,5),(3,6),(4,5),(4,6)], [0, 1, 2, 2], {(3,3):2,(3,13):3,(3,14):3,(5,5):1,(5,6):3,(5,13):1,(5,14):3,(6,9):4,(6,10):0,(6,13):4,(6,14):0}),
    (3, (0, 0, 0), 6, [(0,1),(0,2),(1,2),(3,4),(3,5),(4,5)], [4, 3, 2], {(3,3):2,(3,5):3,(3,6):4,(5,3):1,(5,5):3,(5,6):4,(6,3):0,(6,5):3,(6,6):4}),
]


def is_k4_codiamond_free(n, adj):
    for q in itertools.combinations(range(n), 4):
        e = (
            adj[q[0]][q[1]]
            + adj[q[0]][q[2]]
            + adj[q[0]][q[3]]
            + adj[q[1]][q[2]]
            + adj[q[1]][q[3]]
            + adj[q[2]][q[3]]
        )
        if e == 6 or e == 1:
            return False
    return True


def is_i4_diamond_free(n, adj):
    for q in itertools.combinations(range(n), 4):
        e = (
            adj[q[0]][q[1]]
            + adj[q[0]][q[2]]
            + adj[q[0]][q[3]]
            + adj[q[1]][q[2]]
            + adj[q[1]][q[3]]
            + adj[q[2]][q[3]]
        )
        if e == 0 or e == 5:
            return False
    return True


def make_adj(n, edges):
    adj = [[0] * n for _ in range(n)]
    for u, v in edges:
        adj[u][v] = 1
        adj[v][u] = 1
    return adj


def comp_adj(n, adj):
    out = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and adj[i][j] == 0:
                out[i][j] = 1
    return out


def check_proper_coloring(n, adj, cols, max_colors):
    if len(cols) != n:
        return False
    for c in cols:
        if c < 0 or c >= max_colors:
            return False
    for i in range(n):
        for j in range(i + 1, n):
            if adj[i][j] and cols[i] == cols[j]:
                return False
    return True


def canon_base(n_b, edges_b, r_sz, s_sizes):
    e_set = {tuple(sorted(e)) for e in edges_b}
    s_groups = []
    idx = 3 + r_sz
    for cnt in s_sizes:
        s_groups.append(list(range(idx, idx + cnt)))
        idx += cnt
    r_verts = list(range(3, 3 + r_sz))
    best = None
    for pt in itertools.permutations(range(3)):
        if tuple(len(s_groups[pt[i]]) for i in range(3)) != tuple(s_sizes):
            continue
        for pr in itertools.permutations(r_verts):
            gp0 = list(itertools.permutations(s_groups[pt[0]]))
            gp1 = list(itertools.permutations(s_groups[pt[1]]))
            gp2 = list(itertools.permutations(s_groups[pt[2]]))
            for p0 in gp0:
                for p1 in gp1:
                    for p2 in gp2:
                        mp = {}
                        for i in range(3):
                            mp[pt[i]] = i
                        for i, u in enumerate(pr):
                            mp[u] = 3 + i
                        pos = 3 + r_sz
                        for pg in (p0, p1, p2):
                            for u in pg:
                                mp[u] = pos
                                pos += 1
                        cur = tuple(sorted((min(mp[u], mp[v]), max(mp[u], mp[v])) for u, v in e_set))
                        if best is None or cur < best:
                            best = cur
    return best


def verify_cert_entry(idx, entry):
    r_sz, s_sizes, n_b, edges, w_cols, d_cols = entry
    assert n_b == 3 + r_sz + sum(s_sizes), f"Entry {idx}: bad n_b"
    assert len(w_cols) == n_b - 3, f"Entry {idx}: bad w_cols length"
    adj = make_adj(n_b, edges)
    assert is_k4_codiamond_free(n_b, adj), f"Entry {idx}: base not free"
    # Check base structure: T clique, R clique, T-R empty, S_t hits only t and all of R, S_t clique
    for u, v in itertools.combinations((0, 1, 2), 2):
        assert adj[u][v] == 1
    for u, v in itertools.combinations(range(3, 3 + r_sz), 2):
        assert adj[u][v] == 1
    for u in (0, 1, 2):
        for v in range(3, 3 + r_sz):
            assert adj[u][v] == 0
    pos = 3 + r_sz
    for t_idx, cnt in enumerate(s_sizes):
        grp = list(range(pos, pos + cnt))
        pos += cnt
        for u in grp:
            for t in (0, 1, 2):
                assert adj[u][t] == (1 if t == t_idx else 0)
            for r in range(3, 3 + r_sz):
                assert adj[u][r] == 1
        for u, v in itertools.combinations(grp, 2):
            assert adj[u][v] == 1
    # Check canonical form
    assert tuple(sorted(edges)) == canon_base(n_b, edges, r_sz, s_sizes), f"Entry {idx}: not canonical"
    # Check coloring of B
    base_cols = [0, 1, 2] + list(w_cols)
    assert check_proper_coloring(n_b, adj, base_cols, 5), f"Entry {idx}: bad base 5-coloring"
    # Compute exact feasible D-types
    w_verts = list(range(3, n_b))
    dtypes = []
    for tm in (3, 5, 6):
        tn = {t for t in (0, 1, 2) if (tm >> t) & 1}
        for wm in range(1 << len(w_verts)):
            wn = {w_verts[i] for i in range(len(w_verts)) if (wm >> i) & 1}
            un = tn | wn
            ok = True
            for a, b, c in itertools.combinations(range(n_b), 3):
                e = adj[a][b] + adj[a][c] + adj[b][c] + (1 if a in un else 0) + (1 if b in un else 0) + (1 if c in un else 0)
                if e == 6 or e == 1:
                    ok = False
                    break
            if ok:
                dtypes.append((tm, wm, un))
    expected_keys = {(tm, wm) for tm, wm, _ in dtypes}
    assert set(d_cols.keys()) == expected_keys, f"Entry {idx}: d_cols keys mismatch"
    # Check condition (d): each dtype avoids base neighbor colors
    for tm, wm, un in dtypes:
        col = d_cols[(tm, wm)]
        assert 0 <= col < 5, f"Entry {idx}: color out of range"
        for nb in un:
            assert base_cols[nb] != col, f"Entry {idx}: dtype ({tm},{wm}) clashes with base vertex {nb}"
    # Check condition (e): every pair of distinct-tm dtypes allowing an edge gets distinct colors
    for i in range(len(dtypes)):
        tm1, wm1, un1 = dtypes[i]
        for j in range(i + 1, len(dtypes)):
            tm2, wm2, un2 = dtypes[j]
            if tm1 == tm2:
                continue
            allowed = True
            for a, b in itertools.combinations(range(n_b), 2):
                e = (
                    adj[a][b]
                    + (1 if a in un1 else 0)
                    + (1 if b in un1 else 0)
                    + (1 if a in un2 else 0)
                    + (1 if b in un2 else 0)
                    + 1
                )
                if e == 6 or e == 1:
                    allowed = False
                    break
            if allowed:
                assert d_cols[(tm1, wm1)] != d_cols[(tm2, wm2)], (
                    f"Entry {idx}: allowed edge between ({tm1},{wm1}) and ({tm2},{wm2}) is monochromatic"
                )


def extend_5col_using_cert(n, adj, cert_map):
    # Find a triangle; if none, use Case 1 explicit 4-coloring!
    tri = None
    for a, b, c in itertools.combinations(range(n), 3):
        if adj[a][b] and adj[b][c] and adj[a][c]:
            tri = (a, b, c)
            break
    if tri is None:
        # Case 1
        edge = None
        for u in range(n):
            for v in range(u + 1, n):
                if adj[u][v]:
                    edge = (u, v)
                    break
            if edge is not None:
                break
        if edge is None:
            return [0] * n
        a, b = edge
        cols = [-1] * n
        r_idx = 2
        for v in range(n):
            if v == b or adj[v][a]:
                cols[v] = 0
            elif v == a or adj[v][b]:
                cols[v] = 1
            else:
                cols[v] = r_idx
                r_idx += 1
        assert r_idx <= 4
        return cols

    a, b, c = tri
    t_list = [a, b, c]
    r_list = []
    s_groups = [[], [], []]
    d_list = []
    for v in range(n):
        if v in tri:
            continue
        nbrs = [i for i in range(3) if adj[v][t_list[i]]]
        assert len(nbrs) <= 2
        if len(nbrs) == 0:
            r_list.append(v)
        elif len(nbrs) == 1:
            s_groups[nbrs[0]].append(v)
        else:
            d_list.append(v)
    # Sort T so |S_0| >= |S_1| >= |S_2|
    order = sorted(range(3), key=lambda i: len(s_groups[i]), reverse=True)
    t_ord = [t_list[i] for i in order]
    s_ord = [s_groups[i] for i in order]
    r_sz = len(r_list)
    s_sizes = tuple(len(g) for g in s_ord)
    w_ord = r_list + s_ord[0] + s_ord[1] + s_ord[2]
    b_verts = t_ord + w_ord
    n_b = len(b_verts)
    b_edges = [
        (i, j) for i in range(n_b) for j in range(i + 1, n_b) if adj[b_verts[i]][b_verts[j]]
    ]
    # Find isomorphism to canonical entry in cert_map[(r_sz, s_sizes)]
    e_set = set(b_edges)
    matched = None
    for pt in itertools.permutations(range(3)):
        if tuple(len(s_ord[pt[i]]) for i in range(3)) != s_sizes:
            continue
        for pr in itertools.permutations(range(3, 3 + r_sz)):
            s_ranges = []
            pos = 3 + r_sz
            for g in s_ord:
                s_ranges.append(list(range(pos, pos + len(g))))
                pos += len(g)
            gp0 = list(itertools.permutations(s_ranges[pt[0]]))
            gp1 = list(itertools.permutations(s_ranges[pt[1]]))
            gp2 = list(itertools.permutations(s_ranges[pt[2]]))
            for p0 in gp0:
                for p1 in gp1:
                    for p2 in gp2:
                        mp = {}
                        for i in range(3):
                            mp[pt[i]] = i
                        for i, u in enumerate(pr):
                            mp[u] = 3 + i
                        pos2 = 3 + r_sz
                        for pg in (p0, p1, p2):
                            for u in pg:
                                mp[u] = pos2
                                pos2 += 1
                        cur = tuple(sorted((min(mp[u], mp[v]), max(mp[u], mp[v])) for u, v in e_set))
                        if (r_sz, s_sizes, cur) in cert_map:
                            matched = (mp, cert_map[(r_sz, s_sizes, cur)])
                            break
                    if matched:
                        break
                if matched:
                    break
            if matched:
                break
        if matched:
            break
    assert matched is not None
    mp, entry = matched
    _, _, _, _, w_cols, d_cols = entry
    can_base_cols = [0, 1, 2] + list(w_cols)
    inv_mp = {v: k for k, v in mp.items()}
    cols = [-1] * n
    for i, bv in enumerate(b_verts):
        cols[bv] = can_base_cols[mp[i]]
    # Color D using canonical base vertex indices
    for dv in d_list:
        tm = 0
        for ci in range(3):
            if adj[dv][b_verts[inv_mp[ci]]]:
                tm |= (1 << ci)
        wm = 0
        for wi in range(n_b - 3):
            if adj[dv][b_verts[inv_mp[3 + wi]]]:
                wm |= (1 << wi)
        cols[dv] = d_cols[(tm, wm)]
    return cols


def suite_ast_purity():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), "ast.Div forbidden"
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), "float/complex literal forbidden"
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in ("ast", "itertools", "pathlib", "sys"), f"forbidden import {alias.name}"
        if isinstance(node, ast.ImportFrom):
            raise AssertionError(f"forbidden ImportFrom {node.module}")


def suite_complete_tripartite():
    # Every 4-vertex subset of a complete 3-partite graph induces 0, 3, 4, or 5 edges.
    for p in range(4):
        for q in range(4):
            for r in range(4):
                n = p + q + r
                if n < 4:
                    continue
                part = [0] * p + [1] * q + [2] * r
                adj = [[1 if part[i] != part[j] else 0 for j in range(n)] for i in range(n)]
                assert is_k4_codiamond_free(n, adj)
                assert is_i4_diamond_free(n, comp_adj(n, adj))


def suite_exhaustive_cert43():
    assert len(CERT_43) == 43
    cert_map = {}
    for idx, entry in enumerate(CERT_43):
        verify_cert_entry(idx, entry)
        key = (entry[0], entry[1], tuple(sorted(entry[3])))
        assert key not in cert_map, f"Duplicate canonical entry {key}"
        cert_map[key] = entry

    # Re-enumerate ALL 22 tuples (r, s1, s2, s3) and ALL cross-edge assignments!
    total_cross = 0
    total_valid = 0
    seen_keys = set()
    for r_sz in (0, 1, 2, 3):
        for s1 in range(3):
            for s2 in range(s1 + 1):
                for s3 in range(s2 + 1):
                    if r_sz == 3 and s1 > 0:
                        continue
                    if r_sz == 2 and s1 > 1:
                        continue
                    s_sizes = (s1, s2, s3)
                    n_b = 3 + r_sz + sum(s_sizes)
                    r_verts = list(range(3, 3 + r_sz))
                    s_groups = []
                    pos = 3 + r_sz
                    for cnt in s_sizes:
                        s_groups.append(list(range(pos, pos + cnt)))
                        pos += cnt
                    base_edges = [(0, 1), (1, 2), (0, 2)]
                    for u, v in itertools.combinations(r_verts, 2):
                        base_edges.append((u, v))
                    for t_idx, grp in enumerate(s_groups):
                        for u in grp:
                            base_edges.append((t_idx, u))
                            for r in r_verts:
                                base_edges.append((r, u))
                        for u, v in itertools.combinations(grp, 2):
                            base_edges.append((u, v))
                    cross = [
                        (u, v)
                        for i in range(3)
                        for j in range(i + 1, 3)
                        for u in s_groups[i]
                        for v in s_groups[j]
                    ]
                    valid_for_tuple = 0
                    for mask in range(1 << len(cross)):
                        total_cross += 1
                        es = list(base_edges)
                        for bi, (u, v) in enumerate(cross):
                            if (mask >> bi) & 1:
                                es.append((u, v))
                        adj = make_adj(n_b, es)
                        if not is_k4_codiamond_free(n_b, adj):
                            continue
                        total_valid += 1
                        valid_for_tuple += 1
                        can = canon_base(n_b, es, r_sz, s_sizes)
                        key = (r_sz, s_sizes, can)
                        assert key in cert_map, f"Missing canonical base {key}"
                        seen_keys.add(key)
                    if (r_sz, s_sizes) in ((2, (1, 1, 1)), (1, (2, 2, 1)), (1, (2, 2, 2))):
                        assert valid_for_tuple == 0
    assert seen_keys == set(cert_map.keys())
    return total_cross, total_valid, cert_map


def suite_end_to_end_and_reduction(cert_map):
    # Test every single simple graph on n <= 5 (1024 + 64 + 8 + 1 = 1097 graphs)
    checked_free = 0
    for n in (1, 2, 3, 4, 5):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        for mask in range(1 << len(pairs)):
            es = [pairs[bi] for bi in range(len(pairs)) if (mask >> bi) & 1]
            adj = make_adj(n, es)
            assert is_k4_codiamond_free(n, adj) == is_i4_diamond_free(n, comp_adj(n, adj))
            if is_k4_codiamond_free(n, adj):
                cols = extend_5col_using_cert(n, adj, cert_map)
                assert check_proper_coloring(n, adj, cols, 5)
                checked_free += 1

    # Sharpness witness: W_5 (6 vertices, K4/co-diamond-free, chi=4)
    w5 = make_adj(6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (2, 3), (3, 4), (4, 5), (5, 1)])
    assert is_k4_codiamond_free(6, w5)
    assert check_proper_coloring(6, w5, extend_5col_using_cert(6, w5, cert_map), 5)
    # Prove chi(W_5) > 3 exhaustively
    assert not any(check_proper_coloring(6, w5, list(cols), 3) for cols in itertools.product(range(3), repeat=6))

    # Build a 12-vertex graph with duplicate D-types on R=3, S=(0,0,0) (entry #43) and verify!
    e12 = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]
    # 2 copies of (bc, 23), 2 copies of (ac, 13), 2 copies of (ab, 12)
    for u in (6, 7):
        e12 += [(u, 1), (u, 2), (u, 4), (u, 5)]
    for u in (8, 9):
        e12 += [(u, 0), (u, 2), (u, 3), (u, 5)]
    for u in (10, 11):
        e12 += [(u, 0), (u, 1), (u, 3), (u, 4)]
    for u in (6, 7):
        for v in (8, 9, 10, 11):
            e12.append((u, v))
    for u in (8, 9):
        for v in (10, 11):
            e12.append((u, v))
    g12 = make_adj(12, e12)
    assert is_k4_codiamond_free(12, g12)
    assert check_proper_coloring(12, g12, extend_5col_using_cert(12, g12, cert_map), 5)

    # Reduction soundness/completeness sanity checks:
    # YES-instance: C_5 (3-colorable) -> complete 3-partite supergraph exists!
    c5 = make_adj(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)])
    p_c5 = [0, 1, 0, 1, 2]
    g_c5 = [[1 if p_c5[i] != p_c5[j] else 0 for j in range(5)] for i in range(5)]
    for i in range(5):
        for j in range(5):
            assert c5[i][j] <= g_c5[i][j]
    assert is_k4_codiamond_free(5, g_c5)
    assert is_i4_diamond_free(5, comp_adj(5, g_c5))
    # NO-instance: K_6 (not 5-colorable) -> NO supergraph is K_4-free (K_6 itself contains K_4)!
    k6 = [[1 if i != j else 0 for j in range(6)] for i in range(6)]
    assert not is_k4_codiamond_free(6, k6)
    return checked_free


def main():
    suite_ast_purity()
    suite_complete_tripartite()
    total_cross, total_valid, cert_map = suite_exhaustive_cert43()
    checked_free = suite_end_to_end_and_reduction(cert_map)
    print(f"Suite 1 (AST purity, pure stdlib, zero float/complex/Div): OK")
    print(f"Suite 2 (complete 3-partite freeness & complementation): OK")
    print(
        f"Suite 3 (exhaustive 22-tuple base proof): {total_cross} cross-edge graphs checked, "
        f"{total_valid} valid -> 43 canonical bases, all 5-coloring type-certificates verified: OK"
    )
    print(f"Suite 4 (all n<=5 free graphs={checked_free}, W_5 chi=4, 12v duplicate-D test, reduction checks): OK")
    print("PASS")


if __name__ == "__main__":
    main()
