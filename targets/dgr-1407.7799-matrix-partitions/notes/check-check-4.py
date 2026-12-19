"""Independent pure-integer zero-float verifier for targets/dgr-1407.7799-matrix-partitions.

Written directly from PROOF.md and arXiv:1407.7799v4 BEFORE reading finder's
verify.py. Pure int, AST-verified zero float and zero ast.Div.
"""

import ast
from collections import deque
import itertools
import random


def build_M():
    # 0=0, 1=1, 2=*
    T1 = (0, 1)
    T2 = (2, 3, 4, 5)
    T3 = (6, 7)
    psi = {2: (0, 6), 3: (0, 7), 4: (1, 7), 5: (1, 6)}
    M = [[0] * 8 for _ in range(8)]
    for i in range(8):
        for j in range(8):
            if i in T1 and j in T1:
                M[i][j] = 0
            elif i in T2 and j in T2:
                M[i][j] = 0
            elif (i in T1 and j in T3) or (i in T3 and j in T1):
                M[i][j] = 0
            elif i in T3 and j in T3:
                M[i][j] = 1
            elif i in T1 and j in T2:
                M[i][j] = 2 if i == psi[j][0] else 0
            elif i in T2 and j in T1:
                M[i][j] = 2 if j == psi[i][0] else 0
            elif i in T2 and j in T3:
                M[i][j] = 2 if psi[i][1] == j else 1
            elif i in T3 and j in T2:
                M[i][j] = 2 if psi[j][1] == i else 1
    # Verify exact printed table from PROOF.md L21-31
    printed = [
        [0, 0, 2, 2, 0, 0, 0, 0],
        [0, 0, 0, 0, 2, 2, 0, 0],
        [2, 0, 0, 0, 0, 0, 2, 1],
        [2, 0, 0, 0, 0, 0, 1, 2],
        [0, 2, 0, 0, 0, 0, 1, 2],
        [0, 2, 0, 0, 0, 0, 2, 1],
        [0, 0, 2, 1, 1, 2, 1, 1],
        [0, 0, 1, 2, 2, 1, 1, 1],
    ]
    assert M == printed
    for i in range(8):
        for j in range(8):
            assert M[i][j] == M[j][i]
    return M


def check_derectangularising(M):
    D1, D2, D3 = (0, 1), (2, 3, 4), (6, 7)
    for X in (D1, D2, D3):
        for Y in (D1, D2, D3):
            vals = {M[x][y] for x in X for y in Y}
            assert not (0 in vals and 1 in vals), f"Not pure: {X} x {Y}"
    H12 = {(a, b) for a in D1 for b in D2 if M[a][b] == 2}
    H23 = {(b, c) for b in D2 for c in D3 if M[b][c] == 2}
    comp = {(a, c) for a, b in H12 for bb, c in H23 if b == bb}
    assert H12 == {(0, 2), (0, 3), (1, 4)}
    assert H23 == {(2, 6), (3, 7), (4, 7)}
    assert comp == {(0, 6), (0, 7), (1, 7)}
    assert (0, 6) in comp and (0, 7) in comp and (1, 7) in comp and (1, 6) not in comp


def brute_list_count(M, n, adj, lists):
    cnt = 0
    assign = [0] * n

    def bt(v):
        nonlocal cnt
        if v == n:
            cnt += 1
            return
        for c in lists[v]:
            ok = True
            for u in range(v):
                m_val = M[assign[u]][c]
                if u in adj[v]:
                    if m_val == 0:
                        ok = False
                        break
                else:
                    if m_val == 1:
                        ok = False
                        break
            if ok:
                assign[v] = c
                bt(v + 1)

    bt(0)
    return cnt


def check_bis_reduction(M):
    cases = [
        (0, 0, []),
        (1, 1, []),
        (2, 2, [(0, 0), (1, 1)]),
        (2, 3, [(0, 0), (0, 1), (1, 1), (1, 2)]),
        (3, 2, [(0, 0), (1, 0), (1, 1), (2, 1)]),
    ]
    for nu, nv, e_b in cases:
        # Count independent sets in bipartite graph B
        is_cnt = 0
        for mask in range(1 << (nu + nv)):
            ok = True
            for u, v in e_b:
                if ((mask >> u) & 1) and ((mask >> (nu + v)) & 1):
                    ok = False
                    break
            if ok:
                is_cnt += 1
        # Build G_B, L
        n = nu + nv + len(e_b)
        adj = [set() for _ in range(n)]
        for i in range(nv):
            for j in range(i + 1, nv):
                adj[nu + i].add(nu + j)
                adj[nu + j].add(nu + i)
        for idx, (u, v) in enumerate(e_b):
            we = nu + nv + idx
            adj[u].add(we)
            adj[we].add(u)
            for vv in range(nv):
                if vv != v:
                    adj[nu + vv].add(we)
                    adj[we].add(nu + vv)
        lists = [(0, 1)] * nu + [(6, 7)] * nv + [(2, 3, 4)] * len(e_b)
        assert brute_list_count(M, n, adj, lists) == is_cnt


def is_clique(adj, S):
    sl = list(S)
    for i in range(len(sl)):
        for j in range(i + 1, len(sl)):
            if sl[j] not in adj[sl[i]]:
                return False
    return True


def is_indep(adj, S):
    sl = list(S)
    for i in range(len(sl)):
        for j in range(i + 1, len(sl)):
            if sl[j] in adj[sl[i]]:
                return False
    return True


def enumerate_cliques_lemma2(n, adj):
    res = {frozenset()}
    for v in range(n):
        verts = [v] + sorted(adj[v])
        vset = set(verts)
        m = len(verts)
        sub_adj = {u: adj[u] & vset for u in verts}
        verts.sort(key=lambda u: (-len(sub_adj[u]), u))
        p = 0
        for i in range(m):
            if len(sub_adj[verts[i]]) >= i:
                p = i + 1
        K0 = set(verts[:p])
        I0 = set(verts[p:])
        if not (is_clique(sub_adj, K0) and is_indep(sub_adj, I0)):
            continue
        x_opts = [None] + list(K0)
        y_opts = [None] + list(I0)
        for x in x_opts:
            for y in y_opts:
                C = set(K0)
                if x is not None:
                    C.remove(x)
                if y is not None:
                    C.add(y)
                if v not in C:
                    continue
                if is_clique(sub_adj, C) and is_indep(sub_adj, vset - C):
                    res.add(frozenset(C))
    assert len(res) <= 1 + n ** 3
    return res


def eval_Z_for_C(n, adj, C):
    rem = sorted(set(range(n)) - C)
    rem_set = set(rem)
    # Bipartition & components of G[V \ C]
    color = {}
    comps = []
    for s in rem:
        if s in color:
            continue
        color[s] = 0
        L, R = [s], []
        q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w not in rem_set:
                    continue
                if w not in color:
                    color[w] = 1 - color[u]
                    (L if color[w] == 0 else R).append(w)
                    q.append(w)
                elif color[w] == color[u]:
                    return 0
        comps.append((L, R))

    r = len(comps)
    if not C:
        tot = 1
        for L, R in comps:
            if not R:
                tot *= 6
            else:
                tot *= (1 << (len(R) + 1)) + (1 << (len(L) + 1))
        return tot

    F = {u: (1 if C <= adj[u] else 0) for u in rem}
    hit = {u: (1 if (adj[u] & C) else 0) for u in rem}

    # Subcase 2a: monochromatic C
    mono_per_c0 = 1
    for L, R in comps:
        if not R:
            u = L[0]
            mono_per_c0 *= 2 * (1 - hit[u]) + 2 * (1 << F[u])
        else:
            ways = 0
            if not any(hit[u] for u in L):
                ways += 1 << (1 + sum(F[u] for u in R))
            if not any(hit[u] for u in R):
                ways += 1 << (1 + sum(F[u] for u in L))
            mono_per_c0 *= ways
    z_mono = 2 * mono_per_c0

    # Subcase 2b: bichromatic C
    z_bi = 0
    B_star = []
    ok_bi = True
    for L, R in comps:
        hl = any(hit[u] for u in L)
        hr = any(hit[u] for u in R)
        if not R:
            if hit[L[0]]:
                B_star.append(L[0])
            continue
        if hl and hr:
            ok_bi = False
            break
        elif hl and not hr:
            if any(hit[u] == 0 for u in L):
                ok_bi = False
                break
            B_star.extend(L)
        elif hr and not hl:
            if any(hit[u] == 0 for u in R):
                ok_bi = False
                break
            B_star.extend(R)
        else:
            ok_bi = False
            break

    if ok_bi:
        # Count components of bipartite complement G_bar[B_star, C]
        nodes = [("B", u) for u in B_star] + [("C", w) for w in C]
        vis = set()
        n_comp = 0
        for nd in nodes:
            if nd in vis:
                continue
            n_comp += 1
            vis.add(nd)
            q = deque([nd])
            while q:
                kind, x = q.popleft()
                if kind == "B":
                    for w in C:
                        if w not in adj[x] and ("C", w) not in vis:
                            vis.add(("C", w))
                            q.append(("C", w))
                else:
                    for u in B_star:
                        if u not in adj[x] and ("B", u) not in vis:
                            vis.add(("B", u))
                            q.append(("B", u))
        full_b = sum(F[u] for u in B_star)
        z_bi = (1 << r) * ((1 << n_comp) - (1 << (1 + full_b)))

    return z_mono + z_bi


def fp_count(n, adj):
    C_hat = enumerate_cliques_lemma2(n, adj)
    return sum(eval_Z_for_C(n, adj, C) for C in C_hat)


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    M = build_M()
    check_derectangularising(M)
    check_bis_reduction(M)
    print("OK M symmetry/product law, derectangularising (D1,D2,D3), and 5/5 exact #BIS reductions")

    # Exhaustive ALL 1,099 labeled graphs on n = 1..5
    tot_g = 0
    for n in range(1, 6):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        all_d = [tuple(range(8))] * n
        for mask in range(1 << len(pairs)):
            adj = [set() for _ in range(n)]
            for k, (u, v) in enumerate(pairs):
                if (mask >> k) & 1:
                    adj[u].add(v)
                    adj[v].add(u)
            got = fp_count(n, adj)
            want = brute_list_count(M, n, adj, all_d)
            assert got == want, f"Mismatch n={n}, mask={mask}: got={got}, want={want}"
            tot_g += 1
    print(f"OK exhaustive ALL {tot_g} labeled graphs on n=1..5: exact Z_M(G) match!")

    # Adversarial n = 6..7 graphs (split false-twin tie, B*=empty, bichromatic C with isolated A* verts)
    rng = random.Random(14077799)
    adv = [
        # K_6 (B*=empty, C=K_6)
        (6, [(i, j) for i in range(6) for j in range(i + 1, 6)]),
        # K_3 + 3 isolated vertices (bichrom C=K_3, B*=empty)
        (6, [(0, 1), (1, 2), (0, 2)]),
        # Split graph with false-twin tie H_= (K_2 + 3 twins attached to K_2 + 1 isolated)
        (6, [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (0, 4), (1, 4)]),
        # Bichromatic C={0,1,2} + edge (3,4) with hit(3)=1, hit(4)=0, plus (5) isolated
        (6, [(0, 1), (1, 2), (0, 2), (3, 4), (0, 3), (1, 3)]),
    ]
    for _ in range(25):
        n = 6
        edges = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.randrange(2) == 1]
        adv.append((n, edges))
    for n, edges in adv:
        adj = [set() for _ in range(n)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)
        assert fp_count(n, adj) == brute_list_count(M, n, adj, [tuple(range(8))] * n)
    print(f"OK {len(adv)}/29 adversarial + random n=6 graphs exact Z_M(G) match!")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
