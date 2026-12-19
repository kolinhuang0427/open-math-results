"""Independent blind zero-float verifier for targets/fhhlmn-1607.04777-tropical-chordal-bipartite/.

Written BLIND to verify.py, strictly from arXiv:1607.04777v2 and PROOF.md.
Zero floats anywhere.
"""

from collections import deque
import itertools
import random
import sys

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print(f"FAIL: {msg}")


# 1. Build base graph G_2 (10 vertices: X={0..5}, Y={6..9})
G2_adj = {v: set() for v in range(10)}
for y, nbs in {6: [0], 7: [0, 1, 2, 3], 8: [1, 3, 4], 9: [1, 2, 5]}.items():
    for x in nbs:
        G2_adj[x].add(y)
        G2_adj[y].add(x)

# Verify symmetric X neighborhoods listed in PROOF.md L13
exp_X = {0: {6, 7}, 1: {7, 8, 9}, 2: {7, 9}, 3: {7, 8}, 4: {8}, 5: {9}}
for x, s in exp_X.items():
    check(G2_adj[x] == s, f"G2 N({x}) mismatch")

# 2. Define 14 colour subsets
S = {
    "X0": {0, 1}, "X1": {0, 4}, "X2": {0, 5}, "X3": {2, 3},
    "X4": {2, 4}, "X5": {3, 5}, "X6": {0, 4, 5},
    "Y0": {7, 8}, "Y1": {7, 8, 9}, "Y2": {6, 8}, "Y3": {6, 9},
    "Y4": {6, 8, 9}, "Y5": {7, 9}, "Y6": {8, 9},
}
colours = sorted(S.keys())
check(len(colours) == 14, "not 14 colours")
check(set().union(*S.values()) == set(range(10)), "pi not surjective")

# 3. Build 31-vertex blow-up (H, c_H)
H_verts = [(c, v) for c in colours for v in sorted(S[c])]
check(len(H_verts) == 31, f"|V(H)|={len(H_verts)} != 31")
H_adj = {u: set() for u in H_verts}
for u in H_verts:
    for w in H_verts:
        if u[1] in G2_adj[w[1]]:
            H_adj[u].add(w)
# Check simple, loopless, symmetric
for u in H_verts:
    check(u not in H_adj[u], "self-loop in H!")
    for w in H_adj[u]:
        check(u in H_adj[w], "asymmetric H!")
# Check connected
seen = {H_verts[0]}
dq = deque([H_verts[0]])
while dq:
    cur = dq.popleft()
    for nb in H_adj[cur]:
        if nb not in seen:
            seen.add(nb); dq.append(nb)
check(len(seen) == 31, "H not connected!")
# Check bipartite (and c_H is proper!)
A_side = [u for u in H_verts if u[1] < 6]
B_side = [u for u in H_verts if u[1] >= 6]
check(len(A_side) == 15 and len(B_side) == 16, "side sizes")
for u in A_side:
    check(all(w[1] >= 6 for w in H_adj[u]), "edge inside A")
for u in B_side:
    check(all(w[1] < 6 for w in H_adj[u]), "edge inside B")
for u in H_verts:
    check(all(w[0] != u[0] for w in H_adj[u]), "c_H not proper!")


# 4. Independently verify G_2 AND H are chordal bipartite (exact induced C_{>=6} search via false-twin compression!)
def has_induced_long_even_cycle(verts, adj):
    by_nb = {}
    for v in verts:
        key = frozenset(adj[v])
        if key not in by_nb:
            by_nb[key] = v
    cverts = list(by_nb.values())
    cset = set(cverts)
    cadj = {v: adj[v] & cset for v in cverts}
    for k in range(6, len(cverts) + 1, 2):
        for comb in itertools.combinations(cverts, k):
            s = set(comb)
            if all(len(cadj[v] & s) == 2 for v in comb):
                # Check connected (single cycle, not disjoint union of smaller cycles!)
                vis = {comb[0]}
                dq = deque([comb[0]])
                while dq:
                    cur = dq.popleft()
                    for nb in cadj[cur] & s:
                        if nb not in vis:
                            vis.add(nb); dq.append(nb)
                if len(vis) == k:
                    return comb
    return None

check(has_induced_long_even_cycle(list(range(10)), G2_adj) is None, "G2 has induced C_{>=6}!")
check(has_induced_long_even_cycle(H_verts, H_adj) is None, "H has induced C_{>=6}!")


# 5. Independently verify G_2 AND H are G_1-free (subdivided K_{1,3}: center r, 3 paths r-a_i-b_i-c_i!)
def has_induced_G1(verts, adj):
    # First compress false twins (exact for any false-twin-free pattern such as G_1!)
    by_nb = {}
    for v in verts:
        key = frozenset(adj[v])
        if key not in by_nb:
            by_nb[key] = v
    cverts = list(by_nb.values())
    cset = set(cverts)
    cadj = {v: adj[v] & cset for v in cverts}
    # Find center r with deg >= 3
    for r in cverts:
        Nr = list(cadj[r])
        if len(Nr) < 3:
            continue
        for a1, a2, a3 in itertools.combinations(Nr, 3):
            b_cands = []
            for ai, aj, ak in [(a1, a2, a3), (a2, a1, a3), (a3, a1, a2)]:
                bc = [b for b in cadj[ai] if b != r and b not in cadj[r]
                      and b not in cadj[aj] and b not in cadj[ak] and b != aj and b != ak]
                b_cands.append(bc)
            for b1 in b_cands[0]:
                for b2 in b_cands[1]:
                    if b2 == b1 or b2 in cadj[b1]:
                        continue
                    for b3 in b_cands[2]:
                        if b3 in (b1, b2) or b3 in cadj[b1] or b3 in cadj[b2]:
                            continue
                        used = {r, a1, a2, a3, b1, b2, b3}
                        c_cands = []
                        for bi in (b1, b2, b3):
                            cc = [c for c in cadj[bi] if c not in used
                                  and all(c not in cadj[x] for x in used if x != bi)]
                            c_cands.append(cc)
                        for c1 in c_cands[0]:
                            for c2 in c_cands[1]:
                                if c2 == c1 or c2 in cadj[c1]:
                                    continue
                                for c3 in c_cands[2]:
                                    if c3 not in (c1, c2) and c3 not in cadj[c1] and c3 not in cadj[c2]:
                                        return (r, (a1, b1, c1), (a2, b2, c2), (a3, b3, c3))
    return None

# Also explicitly verify G_1 itself is false-twin-free!
g1_ref = {i: set() for i in range(10)}
for a, b in [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5), (5, 6), (0, 7), (7, 8), (8, 9)]:
    g1_ref[a].add(b); g1_ref[b].add(a)
for u, v in itertools.combinations(range(10), 2):
    check(g1_ref[u] != g1_ref[v], f"G1 has false twins {u},{v}")
# Also verify C_6, C_8, C_10 are false-twin-free!
for m in (6, 8, 10):
    cm = {i: {(i - 1) % m, (i + 1) % m} for i in range(m)}
    for u, v in itertools.combinations(range(m), 2):
        check(cm[u] != cm[v], f"C_{m} has false twins {u},{v}")

# Verify exact blow-up property: u,v in V(H) adjacent iff pi(u), pi(v) adjacent in G2!
for u in H_verts:
    for w in H_verts:
        check((w in H_adj[u]) == (w[1] in G2_adj[u[1]]), "H not exact blow-up of G2")

check(has_induced_G1(list(range(10)), G2_adj) is None, "G2 has induced G1!")
check(has_induced_G1(H_verts, H_adj) is None, "H has induced G1!")

# Also check false-twin-free property of H's base G2!
for u, v in itertools.combinations(range(10), 2):
    check(G2_adj[u] != G2_adj[v], f"G2 has false twins {u},{v}")


# 6. Directly verify ALL 4 path gadgets ON THE 31-VERTEX GRAPH (H, c_H) (NOT just via G_2!)
def gadget_relation_on_H(seq):
    """Exact binary relation on S[seq[0]] x S[seq[-1]] realized by a path of colours seq in (H, c_H)."""
    rel = set()
    start_verts = [(seq[0], v) for v in S[seq[0]]]
    for s in start_verts:
        cur = {s}
        for c in seq[1:]:
            nxt = set()
            for u in cur:
                for w in H_adj[u]:
                    if w[0] == c:
                        nxt.add(w)
            cur = nxt
        for t in cur:
            rel.add((s[1], t[1]))
    return rel

NEQ_seq = ["Y0", "X1", "Y2", "X0", "Y3", "X2", "Y5", "X5", "Y6", "X4", "Y0"]
R8_seq  = ["Y0", "X0", "Y3", "X2", "Y5", "X3", "Y1"]
R7_seq  = ["Y0", "X0", "Y4", "X6", "Y1"]
R9_seq  = ["Y0", "X3", "Y1"]

check(set(NEQ_seq + R8_seq + R7_seq + R9_seq) == set(colours), "Not all 14 colours used in gadgets!")
check(gadget_relation_on_H(NEQ_seq) == {(7, 8), (8, 7)}, "NEQ relation fail")
all_01 = {(a, b) for a in (7, 8) for b in (7, 8, 9)}
check(gadget_relation_on_H(R8_seq) == all_01 - {(8, 8)}, "R8 relation fail")
check(gadget_relation_on_H(R7_seq) == all_01 - {(8, 7)}, "R7 relation fail")
check(gadget_relation_on_H(R9_seq) == all_01 - {(8, 9)}, "R9 relation fail")


# 7. Verify end-to-end 3-SAT -> (H, c_H)-Colouring on random formulas with brute-force solver!
def build_G_phi(n, clauses):
    """Build (G_phi, c1) directly as edge list + color dict."""
    vc = {}
    edges = []
    nxt = 0
    def new_v(c):
        nonlocal nxt
        v = nxt; nxt += 1
        vc[v] = c
        return v
    def add_path(u, w, seq):
        assert vc[u] == seq[0] and vc[w] == seq[-1]
        prev = u
        for c in seq[1:-1]:
            mid = new_v(c)
            edges.append((prev, mid))
            prev = mid
        edges.append((prev, w))
    pos_u = [new_v("Y0") for _ in range(n)]
    neg_u = [new_v("Y0") for _ in range(n)]
    for i in range(n):
        add_path(pos_u[i], neg_u[i], NEQ_seq)
    for (l1, l2, l3) in clauses:
        def lit_v(lit):
            return pos_u[lit - 1] if lit > 0 else neg_u[-lit - 1]
        y = new_v("Y1")
        add_path(lit_v(l1), y, R8_seq)
        add_path(lit_v(l2), y, R7_seq)
        add_path(lit_v(l3), y, R9_seq)
    check(len(vc) == 11 * n + 10 * len(clauses), "vertex count mismatch")
    check(len(edges) == 10 * n + 12 * len(clauses), "edge count mismatch")
    # Check simple & loopless
    eset = set()
    for a, b in edges:
        check(a != b, "self-loop in G_phi")
        e = (min(a, b), max(a, b))
        check(e not in eset, "parallel edge in G_phi")
        eset.add(e)
    return vc, edges, pos_u, neg_u

def has_hom_to_H(vc, edges):
    """Exact backtracking solver with forward checking (MRV) for (G_phi, vc) -> (H, c_H)."""
    adj = {v: [] for v in vc}
    for a, b in edges:
        adj[a].append(b); adj[b].append(a)
    doms = {v: {(vc[v], hv) for hv in S[vc[v]]} for v in vc}
    def bt(doms):
        # Arc-consistency queue (AC-3)
        q = deque(doms.keys())
        in_q = set(q)
        while q:
            u = q.popleft(); in_q.discard(u)
            du = doms[u]
            if not du:
                return False
            if len(du) == 1:
                only = next(iter(du))
                for w in adj[u]:
                    dw = doms[w]
                    ndw = dw & H_adj[only]
                    if len(ndw) < len(dw):
                        if not ndw:
                            return False
                        doms[w] = ndw
                        if w not in in_q:
                            q.append(w); in_q.add(w)
        # Pick unassigned variable with smallest domain > 1
        cands = [v for v, d in doms.items() if len(d) > 1]
        if not cands:
            # Verify all edges satisfied
            for a, b in edges:
                ua, ub = next(iter(doms[a])), next(iter(doms[b]))
                if ub not in H_adj[ua]:
                    return False
            return True
        v = min(cands, key=lambda x: len(doms[x]))
        for val in doms[v]:
            new_doms = {k: set(d) for k, d in doms.items()}
            new_doms[v] = {val}
            if bt(new_doms):
                return True
        return False
    return bt(doms)

def sat_brute(n, clauses):
    for mask in range(1 << n):
        ok = True
        for l1, l2, l3 in clauses:
            def val(lit):
                bit = (mask >> (abs(lit) - 1)) & 1
                return bit == 1 if lit > 0 else bit == 0
            if not (val(l1) or val(l2) or val(l3)):
                ok = False; break
        if ok:
            return True
    return False

rng = random.Random(160704777)
test_cases = [
    (1, [(1, 1, 1), (-1, -1, -1)]),           # UNSAT repeated lit
    (1, [(1, -1, 1)]),                         # SAT repeated lit
    (2, [(1, 2, 2), (1, -2, -2), (-1, 2, 2), (-1, -2, -2)]),  # UNSAT
    (2, [(1, 2, 2), (-1, -2, -2)]),            # SAT
]
for _ in range(30):
    n = rng.randint(2, 4)
    m = rng.randint(1, 10)
    cl = [tuple(rng.choice([i, -i]) for _ in range(3) for i in [rng.randint(1, n)]) for _ in range(m)]
    # Fix tuple gen:
    cl = [tuple(rng.choice([k, -k]) for k in (rng.randint(1, n), rng.randint(1, n), rng.randint(1, n))) for _ in range(m)]
    test_cases.append((n, cl))

sat_cnt = unsat_cnt = 0
for n, cl in test_cases:
    s_ans = sat_brute(n, cl)
    vc, edges, _, _ = build_G_phi(n, cl)
    h_ans = has_hom_to_H(vc, edges)
    check(s_ans == h_ans, f"3-SAT mismatch n={n}, cl={cl}: sat={s_ans}, hom={h_ans}")
    if s_ans: sat_cnt += 1
    else: unsat_cnt += 1
print(f"Verified {len(test_cases)} 3-SAT instances end-to-end on 31-vertex (H, c_H): {sat_cnt} SAT, {unsat_cnt} UNSAT!")

# Sanity check: ensure we test a positive C6 and positive G1 against our checkers!
c6_adj = {i: {(i - 1) % 6, (i + 1) % 6} for i in range(6)}
check(has_induced_long_even_cycle(list(range(6)), c6_adj) is not None, "C6 detector broken!")
g1_adj = {i: set() for i in range(10)}
for a, b in [(0,1),(1,2),(2,3), (0,4),(4,5),(5,6), (0,7),(7,8),(8,9)]:
    g1_adj[a].add(b); g1_adj[b].add(a)
check(has_induced_G1(list(range(10)), g1_adj) is not None, "G1 detector broken!")

print()
if failures:
    print(f"OVERALL: FAIL ({len(failures)} failures)")
    sys.exit(1)
else:
    print("OVERALL: PASS (0 failures, zero floats)")
