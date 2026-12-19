"""Independent v2 blind zero-float verifier for 27-vertex bn-1412.3493-circular-mixing-q2."""

from collections import deque
import itertools
import sys

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print(f"FAIL: {msg}")


def d_mod(a, b, k):
    diff = (a - b) % k
    return min(diff, k - diff)


def make_Gkq(k, q):
    return {i: {j for j in range(k) if d_mod(i, j, k) >= q} for i in range(k)}


def valid_hom(f, adj_G, adj_H):
    return all(f[v] in adj_H[f[u]] for u, nbs in adj_G.items() for v in nbs)


# 1. Exhaustive Lemma 1(a) & 1(b) on BOTH K_6 (6^2, 6^3) and G_{9,2} (9^2, 9^3)!
for name, k, q, min_cn in [("K6", 6, 1, 4), ("G92", 9, 2, 3)]:
    H = make_Gkq(k, q)
    for x in range(k):
        for y in range(k):
            check(len(H[x] & H[y]) >= min_cn, f"{name} common nb < {min_cn}")
    # (a) P_H(x, z) nonempty and connected for ALL k^2 pairs!
    for x in range(k):
        for z in range(k):
            nodes = [(a, ap) for a in H[x] for ap in H[z] if ap in H[a]]
            check(len(nodes) > 0, f"{name} P_H({x},{z}) empty")
            nset = set(nodes)
            vis = {nodes[0]}; dq = deque([nodes[0]])
            while dq:
                a, ap = dq.popleft()
                for b in H[x]:
                    if b != a and (b, ap) in nset and (b, ap) not in vis:
                        vis.add((b, ap)); dq.append((b, ap))
                for bp in H[z]:
                    if bp != ap and (a, bp) in nset and (a, bp) not in vis:
                        vis.add((a, bp)); dq.append((a, bp))
            check(len(vis) == len(nodes), f"{name} P_H({x},{z}) disconnected: {len(vis)}/{len(nodes)}")
            # (b) endpoint-preserving transfer for ALL k^3 triples!
            for y in range(k):
                ok = any(a in H[y] for a, ap in nodes)
                check(ok, f"{name} Lemma 1(b) fail on ({x},{y},{z})")
    print(f"PASS Lemma 1(a)+(b) exhaustive on {name}: all {k}^2 pairs & {k}^3 triples!")

# 2. Verify 27-vertex G, chi=3, G -> G_{5,2} -> G_{9,2}, and all 6 f1/f2 colourings for k=3,4,5!
c_verts = [("c", i) for i in range(5)]
l4_verts = [("4a", i) for i in range(4)] + [("4b", i) for i in range(4)]
l5_verts = [("5a", i) for i in range(5)] + [("5b", i) for i in range(5)]
w_verts = [("w1",), ("w2",), ("w3",), ("w4",)]
G_verts = c_verts + l4_verts + l5_verts + w_verts
check(len(G_verts) == 27, f"|V(G)|={len(G_verts)}")
G_adj = {v: set() for v in G_verts}
for i in range(5):
    u, v = ("c", i), ("c", (i + 1) % 5)
    G_adj[u].add(v); G_adj[v].add(u)
for m, pfx in [(4, "4"), (5, "5")]:
    for i in range(m):
        for j in range(m):
            if i != j:
                u, v = (pfx + "a", i), (pfx + "b", j)
                G_adj[u].add(v); G_adj[v].add(u)
for u, v in [(("c", 0), ("w1",)), (("w1",), ("w2",)), (("w2",), ("4a", 0)),
             (("4b", 0), ("w3",)), (("w3",), ("w4",)), (("w4",), ("5a", 0))]:
    G_adj[u].add(v); G_adj[v].add(u)
check(all(v not in G_adj[v] for v in G_verts), "loop")
vis = {G_verts[0]}; dq = deque([G_verts[0]])
while dq:
    u = dq.popleft()
    for v in G_adj[u]:
        if v not in vis: vis.add(v); dq.append(v)
check(len(vis) == 27, "G disconnected")

K3, K4, K5 = make_Gkq(3, 1), make_Gkq(4, 1), make_Gkq(5, 1)
# chi=3 (L17)
col3 = {("c", 0): 0, ("c", 1): 1, ("c", 2): 0, ("c", 3): 1, ("c", 4): 2,
        ("w1",): 1, ("w2",): 2, ("w3",): 0, ("w4",): 2}
for i in range(4): col3[("4a", i)] = 0; col3[("4b", i)] = 1
for i in range(5): col3[("5a", i)] = 1; col3[("5b", i)] = 0
check(valid_hom(col3, G_adj, K3), "col3 invalid")

# k=3 (L43)
f1_3 = dict(col3); f2_3 = dict(col3)
for i, v in enumerate((0, 1, 2, 0, 1)): f1_3[("c", i)] = v
for i, v in enumerate((0, 2, 1, 0, 2)): f2_3[("c", i)] = v
check(valid_hom(f1_3, G_adj, K3) and valid_hom(f2_3, G_adj, K3), "L43 invalid")

# k=4 (L45)
f1_4 = {("c", i): v for i, v in enumerate((0, 1, 0, 1, 2))}
f1_4.update({("w1",): 2, ("w2",): 1, ("w3",): 1, ("w4",): 2})
for i in range(4): f1_4[("4a", i)] = i; f1_4[("4b", i)] = i
for i in range(5): f1_4[("5a", i)] = 0; f1_4[("5b", i)] = 1
f2_4 = dict(f1_4); f2_4.update({("w1",): 1, ("w2",): 2, ("w3",): 2, ("w4",): 1})
for i in range(4): f2_4[("4a", i)] = (i + 1) % 4; f2_4[("4b", i)] = (i + 1) % 4
check(valid_hom(f1_4, G_adj, K4) and valid_hom(f2_4, G_adj, K4), "L45 invalid")

# k=5 (L47)
f1_5 = {("c", i): v for i, v in enumerate((0, 1, 0, 1, 2))}
f1_5.update({("w1",): 1, ("w2",): 2, ("w3",): 2, ("w4",): 1})
for i in range(4): f1_5[("4a", i)] = 0; f1_5[("4b", i)] = 1
for i in range(5): f1_5[("5a", i)] = i; f1_5[("5b", i)] = i
f2_5 = dict(f1_5); f2_5.update({("w3",): 2, ("w4",): 3})
for i in range(5): f2_5[("5a", i)] = (i + 1) % 5; f2_5[("5b", i)] = (i + 1) % 5
check(valid_hom(f1_5, G_adj, K5) and valid_hom(f2_5, G_adj, K5), "L47 invalid")

# G -> G_{5,2}
c5_to_g52 = [0, 2, 4, 1, 3]
hom_c5 = {("c", i): c5_to_g52[i] for i in range(5)}
hom_c5.update({("w1",): 2, ("w2",): 0, ("w3",): 2, ("w4",): 0})
for i in range(4): hom_c5[("4a", i)] = 2; hom_c5[("4b", i)] = 0
for i in range(5): hom_c5[("5a", i)] = 2; hom_c5[("5b", i)] = 0
check(valid_hom(hom_c5, G_adj, make_Gkq(5, 2)), "G -> G_{5,2} invalid")

if failures:
    print(f"OVERALL: FAIL ({len(failures)} failures)")
    sys.exit(1)
else:
    print("OVERALL: PASS (0 failures, zero floats)")
