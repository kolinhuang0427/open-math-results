"""Independent blind zero-float verifier for targets/bn-1412.3493-circular-mixing-q2/.

Written BLIND to verify.py, strictly from arXiv:1412.3493v1 and PROOF.md.
Zero floats anywhere.
"""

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
    adj = {i: set() for i in range(k)}
    for i in range(k):
        for j in range(k):
            if d_mod(i, j, k) >= q:
                adj[i].add(j)
    return adj


def make_Lm(m):
    verts = [("a", i) for i in range(m)] + [("b", i) for i in range(m)]
    adj = {v: set() for v in verts}
    for i in range(m):
        for j in range(m):
            if i != j:
                adj[("a", i)].add(("b", j))
                adj[("b", j)].add(("a", i))
    return verts, adj


def make_C5():
    verts = [("c", i) for i in range(5)]
    adj = {("c", i): {("c", (i - 1) % 5), ("c", (i + 1) % 5)} for i in range(5)}
    return verts, adj


def valid_hom(f, adj_G, adj_H):
    for u, nbs in adj_G.items():
        fu = f[u]
        for v in nbs:
            if f[v] not in adj_H[fu]:
                return False
    return True


def check_step(f1, f2, adj_G, adj_H, msg):
    check(valid_hom(f1, adj_G, adj_H), f"{msg}: f1 invalid")
    check(valid_hom(f2, adj_G, adj_H), f"{msg}: f2 invalid")
    diffs = [u for u in adj_G if f1[u] != f2[u]]
    check(len(diffs) == 1, f"{msg}: diffs={diffs}")


# 1. Verify G (25 vertices, simple, loopless, connected, chi=3, chi_c=5/2)
print("[1] Checking 25-vertex graph G, Bridge Lemma hypotheses, and K_3/K_4/K_5 obstructions...")
c_verts, c_adj = make_C5()
l4_verts, l4_adj = make_Lm(4)
l5_verts, l5_adj = make_Lm(5)
# Prefix vertices
G_verts = list(c_verts) + [("w1",)] + [("4" + s, i) for s, i in l4_verts] + [("w2",)] + [("5" + s, i) for s, i in l5_verts]
check(len(G_verts) == 25, f"|V(G)|={len(G_verts)}")
G_adj = {v: set() for v in G_verts}
for u in c_verts:
    for v in c_adj[u]: G_adj[u].add(v)
for s, i in l4_verts:
    for s2, j in l4_adj[(s, i)]: G_adj[("4" + s, i)].add(("4" + s2, j))
for s, i in l5_verts:
    for s2, j in l5_adj[(s, i)]: G_adj[("5" + s, i)].add(("5" + s2, j))
for u, v in [(("c", 0), ("w1",)), (("w1",), ("4a", 0)), (("4b", 0), ("w2",)), (("w2",), ("5a", 0))]:
    G_adj[u].add(v); G_adj[v].add(u)
check(all(v not in G_adj[v] for v in G_verts), "loop in G")
vis = {G_verts[0]}; dq = deque([G_verts[0]])
while dq:
    u = dq.popleft()
    for v in G_adj[u]:
        if v not in vis: vis.add(v); dq.append(v)
check(len(vis) == 25, "G disconnected")

# Verify chi(G) = 3 and G -> C_5 -> G_{9,2}
K3 = make_Gkq(3, 1); K4 = make_Gkq(4, 1); K5 = make_Gkq(5, 1); K6 = make_Gkq(6, 1); G92 = make_Gkq(9, 2)
col3 = {("c", 0): 0, ("c", 1): 1, ("c", 2): 0, ("c", 3): 1, ("c", 4): 2, ("w1",): 1, ("w2",): 0}
for i in range(4): col3[("4a", i)] = 0; col3[("4b", i)] = 1
for i in range(5): col3[("5a", i)] = 1; col3[("5b", i)] = 0
check(valid_hom(col3, G_adj, K3), "3-colouring invalid")
# Verify G -> G_{5,2} (C_5 isomorphism 0->0, 1->2, 2->4, 3->1, 4->3) and G_{5,2} -> G_{9,2}
c5_to_g52 = [0, 2, 4, 1, 3]
hom_c5 = {("c", i): c5_to_g52[i] for i in range(5)}
hom_c5[("w1",)] = 2; hom_c5[("w2",)] = 0
for i in range(4): hom_c5[("4a", i)] = 0; hom_c5[("4b", i)] = 2
for i in range(5): hom_c5[("5a", i)] = 2; hom_c5[("5b", i)] = 0
check(valid_hom(hom_c5, G_adj, make_Gkq(5, 2)), "G -> G_{5,2} invalid")
check(valid_hom({0: 0, 2: 2, 4: 4, 1: 7, 3: 5}, make_Gkq(5, 2), G92), "G_{5,2} -> G_{9,2} invalid")

# Bridge Lemma hypotheses for K_6 and G_{9,2}
for name, H in [("K6", K6), ("G92", G92)]:
    for x in H:
        for y in H:
            check(len(H[x] & H[y]) >= (4 if name == "K6" else 3), f"Bridge fail {name}")

# Check K_3 winding invariant on ALL 30 3-colourings of C_5!
all_c5_k3 = [dict(zip(c_verts, p)) for p in itertools.product(range(3), repeat=5)
             if all(p[i] != p[(i + 1) % 5] for i in range(5))]
check(len(all_c5_k3) == 30, f"c5 k3 count={len(all_c5_k3)}")
def winding(f):
    tot = 0
    for i in range(5):
        d = (f[("c", (i + 1) % 5)] - f[("c", i)]) % 3
        tot += 1 if d == 1 else -1
    return tot
for f in all_c5_k3:
    wf = winding(f)
    for v in c_verts:
        for nc in range(3):
            if nc != f[v]:
                f2 = dict(f); f2[v] = nc
                if valid_hom(f2, c_adj, K3):
                    check(winding(f2) == wf, "winding changed!")
# Check f1, f2 extensions in PROOF.md L35
f1_3 = dict(col3); f2_3 = dict(col3)
f1_3[("w1",)] = 2; f2_3[("w1",)] = 2
for i, v in enumerate((0, 1, 2, 0, 1)): f1_3[("c", i)] = v
for i, v in enumerate((0, 2, 1, 0, 2)): f2_3[("c", i)] = v
check(valid_hom(f1_3, G_adj, K3) and valid_hom(f2_3, G_adj, K3), "L35 ext invalid")
check(winding(f1_3) == 3 and winding(f2_3) == -3, "L35 winding mismatch")

# Check K_4 and K_5 frozen extensions (L37, L39)
f1_4 = {("c", i): v for i, v in enumerate((0, 1, 0, 1, 2))}
f1_4.update({("w1",): 1, ("w2",): 1})
for i in range(4): f1_4[("4a", i)] = i; f1_4[("4b", i)] = i
for i in range(5): f1_4[("5a", i)] = 0; f1_4[("5b", i)] = 1
f2_4 = dict(f1_4); f2_4.update({("w1",): 2, ("w2",): 2})
for i in range(4): f2_4[("4a", i)] = (i + 1) % 4; f2_4[("4b", i)] = (i + 1) % 4
check(valid_hom(f1_4, G_adj, K4) and valid_hom(f2_4, G_adj, K4), "L37 K4 invalid")
for f in (f1_4, f2_4):
    for v in [("4a", i) for i in range(4)] + [("4b", i) for i in range(4)]:
        seen_c = {f[nb] for nb in G_adj[v] if nb[0] in ("4a", "4b")}
        check(seen_c == set(range(4)) - {f[v]}, "L4 not frozen in K4!")

f1_5 = {("c", i): v for i, v in enumerate((0, 1, 0, 1, 2))}
f1_5.update({("w1",): 1, ("w2",): 2})
for i in range(4): f1_5[("4a", i)] = 0; f1_5[("4b", i)] = 1
for i in range(5): f1_5[("5a", i)] = i; f1_5[("5b", i)] = i
f2_5 = dict(f1_5); f2_5[("w2",)] = 3
for i in range(5): f2_5[("5a", i)] = (i + 1) % 5; f2_5[("5b", i)] = (i + 1) % 5
check(valid_hom(f1_5, G_adj, K5) and valid_hom(f2_5, G_adj, K5), "L39 K5 invalid")
for f in (f1_5, f2_5):
    for v in [("5a", i) for i in range(5)] + [("5b", i) for i in range(5)]:
        seen_c = {f[nb] for nb in G_adj[v] if nb[0] in ("5a", "5b")}
        check(seen_c == set(range(5)) - {f[v]}, "L5 not frozen in K5!")


# 2. Check K_6 mixing of C_5 (full BFS on all homomorphisms!) and L_4/L_5 canonical
print("[2] Checking K_6 mixing (C_5 full BFS + ordered edges/triangles)...")
def check_bfs_connected(verts, adj_G, adj_H, label, expected_cnt=None):
    homs = []
    # Backtracking enumeration
    k = len(verts)
    cur = {}
    def enum(idx):
        if idx == k:
            homs.append(tuple(cur[v] for v in verts))
            return
        v = verts[idx]
        for c in adj_H:
            ok = True
            for nb in adj_G[v]:
                if nb in cur and cur[nb] not in adj_H[c]:
                    ok = False; break
            if ok:
                cur[v] = c; enum(idx + 1); del cur[v]
    enum(0)
    if expected_cnt is not None:
        check(len(homs) == expected_cnt, f"{label}: count={len(homs)} != {expected_cnt}")
    hset = set(homs)
    start = homs[0]
    vis = {start}; dq = deque([start])
    while dq:
        h = dq.popleft()
        hl = list(h)
        for idx in range(k):
            orig = hl[idx]
            for nc in adj_H:
                if nc != orig:
                    hl[idx] = nc
                    t = tuple(hl)
                    if t in hset and t not in vis:
                        vis.add(t); dq.append(t)
            hl[idx] = orig
    check(len(vis) == len(homs), f"{label}: NOT connected! {len(vis)}/{len(homs)}")
    print(f"    {label}: {len(homs)} homs, 1 connected component!")

check_bfs_connected(c_verts, c_adj, K6, "C5 -> K6", 3120)

# 3. Check Observation A (ordered edges of G_{9,2}), Observation B, Lemma 3 (all 9 L_4 paths), Lemma 4 (all C_5 -> G_{9,2}!)
print("[3] Checking G_{9,2} mixing (Obs A, Obs B, Lemma 3 exact 9 configs, Lemma 4 full C_5 BFS)...")

# Obs A: ordered edges of G_{9,2}
oedges = [(x, y) for x in range(9) for y in G92[x]]
check(len(oedges) == 54, f"G92 oedges={len(oedges)}")
oe_set = set(oedges)
vis = {oedges[0]}; dq = deque([oedges[0]])
while dq:
    x, y = dq.popleft()
    for xp in G92[y]:
        if (xp, y) not in vis: vis.add((xp, y)); dq.append((xp, y))
    for yp in G92[x]:
        if (x, yp) not in vis: vis.add((x, yp)); dq.append((x, yp))
check(len(vis) == 54, "G92 ordered edges not connected!")

# Obs B: check disjointness for all valid pairs in Z_9 with d_9 <= 1
def get_S(a, b):
    if a == b or (b - a) % 9 == 1:
        t = a
    elif (a - b) % 9 == 1:
        t = b
    else:
        return None
    return t, {t, (t + 1) % 9}

for a1 in range(9):
    for b1 in range(9):
        r1 = get_S(a1, b1)
        if r1 is None: continue
        t1, S1 = r1
        for a2 in range(9):
            for b2 in range(9):
                r2 = get_S(a2, b2)
                if r2 is None: continue
                t2, S2 = r2
                if S1 & S2:
                    check(d_mod(a1, b2, 9) <= 1 or d_mod(a2, b1, 9) <= 1, "Obs B failed!")

# Lemma 3: check exact 9 valid configurations out of 3^4 = 81!
choices = [[(2 * i, 2 * i), (2 * i, 2 * i + 1), (2 * i + 1, 2 * i)] for i in range(4)]
valid_9 = []
for tup in itertools.product(*choices):
    a = [p[0] for p in tup]
    b = [p[1] for p in tup]
    f = {("a", i): a[i] for i in range(4)}
    f.update({("b", i): b[i] for i in range(4)})
    if valid_hom(f, l4_adj, G92):
        valid_9.append((tuple(a), tuple(b)))
check(len(valid_9) == 9, f"Lemma 3 valid configs={len(valid_9)} != 9!")

def tuple_to_f(t):
    a, b = t[:4], t[4:]
    f = {("a", i): a[i] for i in range(4)}
    f.update({("b", i): b[i] for i in range(4)})
    return f

def verify_path(seq, label):
    for i in range(len(seq) - 1):
        check_step(tuple_to_f(seq[i]), tuple_to_f(seq[i + 1]), l4_adj, G92, f"{label} step {i}")
    last = seq[-1]
    check(any(d_mod(last[k], last[4 + k], 9) >= 2 for k in range(4)), f"{label} did not reach adj pair!")

# Check ALL 9 paths from PROOF.md L77-85 verbatim!
p1 = [(0,2,4,6, 0,2,4,6), (8,2,4,6, 0,2,4,6), (8,2,4,7, 0,2,4,6), (8,2,4,7, 0,1,4,6), (8,2,3,7, 0,1,4,6), (8,2,3,7, 5,1,4,6)]
p2 = [(0,2,4,6, 0,2,4,7), (0,2,5,6, 0,2,4,7), (0,2,5,6, 8,2,4,7), (0,1,5,6, 8,2,4,7), (0,1,5,6, 3,2,4,7)]
p3 = [(0,2,4,7, 0,2,4,6), (8,2,4,7, 0,2,4,6), (8,2,4,7, 0,1,4,6), (8,2,3,7, 0,1,4,6), (8,2,3,7, 5,1,4,6)]
p4 = [(0,2,4,7, 0,2,5,6), (8,2,4,7, 0,2,5,6), (8,3,4,7, 0,2,5,6), (8,3,4,7, 1,2,5,6)]
p5 = [(0,2,5,6, 0,2,4,7), (0,2,5,6, 8,2,4,7), (0,1,5,6, 8,2,4,7), (0,1,5,6, 3,2,4,7)]
p6 = [(0,2,5,6, 0,3,4,7), (1,2,5,6, 0,3,4,7), (1,2,5,6, 8,3,4,7)]
p7 = [(0,3,4,7, 0,2,5,6), (8,3,4,7, 0,2,5,6), (8,3,4,7, 1,2,5,6)]
p8 = [(0,3,4,7, 1,2,5,6), (8,3,4,7, 1,2,5,6)]
p9 = [(1,2,5,6, 0,3,4,7), (1,2,5,6, 8,3,4,7)]
all_paths = [p1, p2, p3, p4, p5, p6, p7, p8, p9]
for idx, p in enumerate(all_paths, 1):
    verify_path(p, f"L3-path{idx}")
check({(p[0][:4], p[0][4:]) for p in all_paths} == set(valid_9), "9 paths do not cover exact 9 valid configs!")

# Lemma 4: full BFS of C_5 -> G_{9,2} + ordered triangles + 4-step path + Case 2 2-step path
check_bfs_connected(c_verts, c_adj, G92, "C5 -> G92", 7560)
otris = [(x, y, z) for x in range(9) for y in G92[x] for z in G92[x] & G92[y]]
check(len(otris) == 180, f"G92 otris={len(otris)}")
ot_set = set(otris)
vis = {(0, 2, 4)}; dq = deque([(0, 2, 4)])
while dq:
    x, y, z = dq.popleft()
    for xp in G92[y] & G92[z]:
        if (xp, y, z) not in vis: vis.add((xp, y, z)); dq.append((xp, y, z))
    for yp in G92[x] & G92[z]:
        if (x, yp, z) not in vis: vis.add((x, yp, z)); dq.append((x, yp, z))
    for zp in G92[x] & G92[y]:
        if (x, y, zp) not in vis: vis.add((x, y, zp)); dq.append((x, y, zp))
check(len(vis) == 180, "G92 ordered triangles not connected!")

# Explicit 4-step path (L94) and 2-step path (L95)
def c5f(t): return {("c", i): t[i] for i in range(5)}
flip4 = [(0,2,4,0,2), (0,6,4,0,2), (0,6,2,0,2), (0,4,2,0,2), (0,4,2,0,4)]
for i in range(4):
    check_step(c5f(flip4[i]), c5f(flip4[i + 1]), c_adj, G92, f"L94 flip {i}")
c2p = [(0,2,4,2,4), (0,2,4,0,4), (0,2,4,0,2)]
for i in range(2):
    check_step(c5f(c2p[i]), c5f(c2p[i + 1]), c_adj, G92, f"L95 c2 {i}")

print()
if failures:
    print(f"OVERALL: FAIL ({len(failures)} failures)")
    sys.exit(1)
else:
    print("OVERALL: PASS (0 failures, zero floats)")
