"""Independent blind zero-float verifier for targets/ws-1612.09343-info-critical-core/.

Written BLIND to verify.py, strictly from arXiv:1612.09343v2 and PROOF.md.
Pure int / set / fractions.Fraction arithmetic (zero floats anywhere).
"""

from collections import deque
from fractions import Fraction
import itertools
import sys

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print(f"FAIL: {msg}")


# 1. Build C_5 \boxtimes C_5 and its complement H = \overline{C_5 \boxtimes C_5}
print("[1] Checking C_5 strong square, complement H, (25:4)-colouring, and alpha/omega...")
def d5(a, b):
    diff = (a - b) % 5
    return min(diff, 5 - diff)

V25 = [(i, j) for i in range(5) for j in range(5)]
strong_adj = {u: set() for u in V25}
comp_adj = {u: set() for u in V25}
for u in V25:
    for v in V25:
        if u == v:
            continue
        if max(d5(u[0], v[0]), d5(u[1], v[1])) <= 1:
            strong_adj[u].add(v)
        else:
            comp_adj[u].add(v)

# Verify degrees (C5 box C5 is 8-regular => complement is 16-regular, connected, >=7 common nbs)
for u in V25:
    check(len(strong_adj[u]) == 8 and len(comp_adj[u]) == 16, "degree mismatch")
for u, v in itertools.combinations(V25, 2):
    check(len(comp_adj[u] & comp_adj[v]) >= 7, "common nb < 7")

# Verify independent set of size 5 in C5 x C5 (=> 5-clique in H!)
ind5 = [(i, (2 * i) % 5) for i in range(5)]
for u, v in itertools.combinations(ind5, 2):
    check(v not in strong_adj[u] and v in comp_adj[u], "ind5 not indep in C5xC5!")

# Verify explicit (25:4)-colouring C_0 of H
C0 = {u: {(i % 5, j % 5) for i in (u[0], u[0] - 1) for j in (u[1], u[1] - 1)} for u in V25}
for u in V25:
    check(len(C0[u]) == 4, "C0 size != 4")
    for v in comp_adj[u]:
        check(C0[u].isdisjoint(C0[v]), "C0 not proper!")

# Verify Case 2 extension of (25:4)-colouring for ANY v in V25 (and any core vertex phi(v))
for v in V25:
    rem_u = sorted(set(V25) - C0[v])
    check(len(rem_u) == 21 >= 4, "rem_u < 4")
    Cu = set(rem_u[:4])
    rem_x = sorted(set(V25) - Cu)
    check(len(rem_x) == 21 >= 20, "rem_x < 20")
    Cx = [set(rem_x[4 * k:4 * k + 4]) for k in range(5)]
    check(Cu.isdisjoint(C0[v]), "Cu hits Cv")
    all_k6 = [Cu] + Cx
    for a, b in itertools.combinations(all_k6, 2):
        check(a.isdisjoint(b), "K6 colour sets overlap")

# Verify Lemma 2 Cauchy-Schwarz inequality algebraically on exact Fractions
for t_n in range(0, 11):
    t = Fraction(t_n, 10)
    for M in [Fraction(1), Fraction(5), Fraction(25, 4)]:
        # Check (sqrt(t) + sqrt((1-t)M))^2 <= (1+M)*1
        # Equivalent (squaring): 4 t (1-t) M <= (M(1-t) - t - ... ) -> exact:
        # (1+M) - (t + (1-t)M) = M t + (1 - t) >= 0, and (M t + 1 - t)^2 - 4 t (1-t) M = (M t - (1-t))^2 >= 0!
        lhs = (M * t + (1 - t)) ** 2 - 4 * t * (1 - t) * M
        check(lhs == (M * t - (1 - t)) ** 2 >= 0, "CS fail")


# 2. Verify Proposition 2: F_0 = K_4 \sqcup KG(7, 2) (25 vertices, 189 non-edges)
print("[2] Checking Proposition 2 (F_0 = K_4 U KG(7,2), 189 edges, exact fractional 4-colourings)...")
kg_verts = list(itertools.combinations(range(7), 2))
check(len(kg_verts) == 21, "KG(7,2) != 21")
k4_verts = [("K", i) for i in range(4)]
F0_verts = k4_verts + kg_verts
check(len(F0_verts) == 25, "F0 != 25")
F0_adj = {v: set() for v in F0_verts}
for u, v in itertools.combinations(k4_verts, 2):
    F0_adj[u].add(v); F0_adj[v].add(u)
for u, v in itertools.combinations(kg_verts, 2):
    if set(u).isdisjoint(set(v)):
        F0_adj[u].add(v); F0_adj[v].add(u)
G0_edges = [(u, v) for u, v in itertools.combinations(F0_verts, 2) if v not in F0_adj[u]]
check(len(G0_edges) == 189, f"|E(G0)|={len(G0_edges)} != 189")

# Check omega(KG(7,2)) = 3 exhaustively
has_k4_in_kg = any(
    all(set(a).isdisjoint(set(b)) for a, b in itertools.combinations(q, 2))
    for q in itertools.combinations(kg_verts, 4)
)
check(not has_k4_in_kg, "KG(7,2) contains K_4!")
check(all(set(a).isdisjoint(set(b)) for a, b in itertools.combinations([(0, 1), (2, 3), (4, 5)], 2)), "KG(7,2) K3")

# Check ALL 189 non-edges of F_0 admit an explicit weight-4 fractional colouring (8 indep sets of wt 1/2)!
stars = {i: {v for v in kg_verts if i in v} for i in range(7)}
for i in range(7):
    check(all(v not in F0_adj[u] for u, v in itertools.combinations(stars[i], 2)), f"star {i} not indep")

for e in G0_edges:
    u, v = e
    if u in kg_verts and v in kg_verts:
        inter = set(u) & set(v)
        check(len(inter) == 1, "KG non-edge intersection != 1")
        a = next(iter(inter))
        others = [i for i in range(7) if i != a]
        sets8 = [stars[i] for i in others] + [stars[a] - {u}, stars[a] - {v}]
        # Pair up the 8 sets with the 4 vertices of K_4
        for idx in range(4):
            sets8[2 * idx] = sets8[2 * idx] | {k4_verts[idx]}
            sets8[2 * idx + 1] = sets8[2 * idx + 1] | {k4_verts[idx]}
    else:
        # Cross edge: ensure u in K4, v in KG(7,2)
        if v in k4_verts:
            u, v = v, u
        a, b = v
        cs = [i for i in range(7) if i not in (a, b)]
        k_rest = [k for k in k4_verts if k != u]
        x, y, z = k_rest
        sets8 = [
            stars[a] | {x}, stars[b] | {x},
            stars[cs[0]] | {y}, stars[cs[1]] | {y},
            stars[cs[2]] | {z}, stars[cs[3]] | {z},
            stars[cs[4]] | {u}, {u},
        ]
    check(len(sets8) == 8, "not 8 sets")
    # Check each is independent in F_0 + e
    for S_set in sets8:
        check(not (u in S_set and v in S_set), f"edge {e} inside indep set!")
        for p, q in itertools.combinations(S_set, 2):
            check(q not in F0_adj[p], f"F0 edge {(p,q)} inside indep set!")
    # Check every vertex covered with weight >= 1 (i.e. >= 2 sets)
    for w in F0_verts:
        cnt = sum(1 for S_set in sets8 if w in S_set)
        check(cnt >= 2, f"vertex {w} covered only {cnt} times for edge {e}")

print()
if failures:
    print(f"OVERALL: FAIL ({len(failures)} failures)")
    sys.exit(1)
else:
    print("OVERALL: PASS (0 failures, zero floats)")
