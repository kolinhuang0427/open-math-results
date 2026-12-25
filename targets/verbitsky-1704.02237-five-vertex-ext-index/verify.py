"""Zero-float, division-free exhaustive verifier for:
Theorem: E[F] >= 4 (hence W*[F] >= 4, W[F] >= 4, D[F] >= 4)
for every finite simple graph F with |V(F)| >= 5.

Certifies three explicit EA_3 (2-e.c.) graphs:
  G1 = K_3 square K_3 (9 vertices)
  G2 = Circ(13, {1, 2, 4}) (13 vertices)
  G3 = C_5[C_5] (25 vertices)
and exhaustively checks all 34 isomorphism classes of 5-vertex simple graphs
(generated from all 1024 labeled graphs on 5 vertices).
"""

import ast
import itertools
import pathlib


def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    bad_types = frozenset({"fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion"})
    bad_mods = frozenset({"frac" + "tions", "deci" + "mal"})
    bad_names = bad_types | bad_mods | frozenset({"ev" + "al", "ex" + "ec", "comp" + "ile", "__imp" + "ort__"})
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"forbidden division op: {type(node).__name__}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_types:
            raise AssertionError(f"forbidden literal: {node.value}")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError(f"forbidden name: {node.id}")
        if isinstance(node, ast.Attribute) and node.attr in bad_names:
            raise AssertionError(f"forbidden attr: {node.attr}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in bad_mods:
                    raise AssertionError(f"forbidden import: {alias.name}")
        if isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in bad_mods:
                raise AssertionError(f"forbidden import-from: {node.module}")
            for alias in node.names:
                if alias.name in bad_names:
                    raise AssertionError(f"forbidden import-from name: {alias.name}")
    print("AST_SELF_AUDIT=PASS")


def check_simple_and_ea3(adj, n, name):
    """Verify adj is symmetric, irreflexive, and satisfies EA_3 (2-e.c.)."""
    assert len(adj) == n, f"{name}: bad size"
    full = (1 << n) - 1
    assert n >= 3, f"{name}: need n >= 3"
    for u in range(n):
        assert (adj[u] & ~full) == 0, f"{name}: out-of-range bit"
        assert ((adj[u] >> u) & 1) == 0, f"{name}: self-loop at {u}"
        for v in range(u + 1, n):
            uv = (adj[u] >> v) & 1
            vu = (adj[v] >> u) & 1
            assert uv == vu, f"{name}: asymmetric edge ({u}, {v})"
    for x in range(n):
        ax = adj[x]
        for y in range(x + 1, n):
            ay = adj[y]
            rest = full ^ ((1 << x) | (1 << y))
            assert (ax & ay & rest) != 0, f"{name}: miss (1,1) for ({x},{y})"
            assert (ax & ~ay & rest) != 0, f"{name}: miss (1,0) for ({x},{y})"
            assert (~ax & ay & rest) != 0, f"{name}: miss (0,1) for ({x},{y})"
            assert (~ax & ~ay & rest) != 0, f"{name}: miss (0,0) for ({x},{y})"


def canon_graph(edges, k):
    """Canonical sorted edge tuple over all k! vertex permutations."""
    best = None
    for p in itertools.permutations(range(k)):
        ne = tuple(sorted((p[u], p[v]) if p[u] < p[v] else (p[v], p[u]) for u, v in edges))
        if best is None or ne < best:
            best = ne
    return best


def edges_to_adj(edges, k):
    a = [0] * k
    for u, v in edges:
        a[u] |= 1 << v
        a[v] |= 1 << u
    return a


def contains_induced(host, n, pat, k):
    """Exact backtracking check whether k-vertex pat is an induced subgraph of n-vertex host."""
    chosen = [0] * k

    def rec(idx, used_mask):
        if idx == k:
            return True
        for v in range(n):
            if (used_mask >> v) & 1:
                continue
            ok = True
            av = host[v]
            pi = pat[idx]
            for j in range(idx):
                if ((av >> chosen[j]) & 1) != ((pi >> j) & 1):
                    ok = False
                    break
            if ok:
                chosen[idx] = v
                if rec(idx + 1, used_mask | (1 << v)):
                    return True
        return False

    return rec(0, 0)


def is_prime(adj, k):
    """Check whether k-vertex graph has no module M with 2 <= |M| <= k - 1."""
    for mask in range(1, 1 << k):
        sz = mask.bit_count()
        if sz < 2 or sz >= k:
            continue
        outside = ((1 << k) - 1) ^ mask
        reps = [v for v in range(k) if (mask >> v) & 1]
        sig0 = adj[reps[0]] & outside
        if all((adj[v] & outside) == sig0 for v in reps[1:]):
            return False
    return True


def build_g1_rook3():
    """G1 = K_3 square K_3 (9 vertices)."""
    n = 9
    coords = [(r, c) for r in range(3) for c in range(3)]
    adj = [0] * n
    for i in range(n):
        r1, c1 = coords[i]
        for j in range(n):
            if i == j:
                continue
            r2, c2 = coords[j]
            if r1 == r2 or c1 == c2:
                adj[i] |= 1 << j
    return adj


def build_g2_circ13():
    """G2 = Circ(13, {1, 2, 4}) (13 vertices)."""
    n = 13
    s = {1, 2, 4, 9, 11, 12}
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and ((i - j) % n) in s:
                adj[i] |= 1 << j
    return adj


def build_g3_c5_lex_c5():
    """G3 = C_5[C_5] (25 vertices)."""
    n = 25
    coords = [(i, j) for i in range(5) for j in range(5)]
    adj = [0] * n
    for u in range(n):
        i1, j1 = coords[u]
        for v in range(n):
            if u == v:
                continue
            i2, j2 = coords[v]
            di = (i1 - i2) % 5
            dj = (j1 - j2) % 5
            if di in (1, 4) or (di == 0 and dj in (1, 4)):
                adj[u] |= 1 << v
    return adj


def verify_circ25_equivalence(g3):
    """Verify G3 is isomorphic to Circ(25, {1, 4, 6, 9, 10, 11})."""
    n = 25
    s = {1, 4, 6, 9, 10, 11, 14, 15, 16, 19, 21, 24}
    circ = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and ((i - j) % n) in s:
                circ[i] |= 1 << j
    # Explicit bijection phi(t) = (t mod 5, q) where t = 5*q + r, mapped to (r, (2*q) mod 5)
    # Wait: verify C_5[C_5] via r = t mod 5, q = t - r (since 5*q' = t - r):
    # Actually map (i, j) in C_5[C_5] to t = (i + 5*j) mod 25? Check:
    # (i1 - i2) mod 5 in {1,4} => (t1 - t2) mod 5 in {1,4} => d in {1,4,6,9,11,14,16,19,21,24}.
    # i1 == i2 and (j1 - j2) mod 5 in {1,4} => t1 - t2 in {5, 20}!
    # Map j -> 2*j mod 5 so 5*(2*1)=10, 5*(2*4)=40≡15 (mod 25)!
    phi = {}
    for i in range(5):
        for j in range(5):
            phi[5 * i + j] = (i + 5 * ((2 * j) % 5)) % 25
    assert len(set(phi.values())) == 25
    for u in range(n):
        for v in range(n):
            assert ((g3[u] >> v) & 1) == ((circ[phi[u]] >> phi[v]) & 1)


def main():
    g1 = build_g1_rook3()
    g2 = build_g2_circ13()
    g3 = build_g3_c5_lex_c5()

    check_simple_and_ea3(g1, 9, "G1=K3[]K3")
    check_simple_and_ea3(g2, 13, "G2=Circ(13,{1,2,4})")
    check_simple_and_ea3(g3, 25, "G3=C5[C5]")
    verify_circ25_equivalence(g3)

    # Check exact EA_3 witnesses listed in PROOF.md for G2 (d in 1..6)
    s2 = {1, 2, 4, 9, 11, 12}
    g2_table = {
        1: (2, 4, 3, 6),
        2: (1, 9, 3, 5),
        3: (1, 9, 5, 6),
        4: (2, 1, 3, 7),
        5: (1, 2, 3, 8),
        6: (2, 1, 5, 3),
    }
    for d, (tt, tf, ft, ff) in g2_table.items():
        for z, want in [(tt, (True, True)), (tf, (True, False)), (ft, (False, True)), (ff, (False, False))]:
            assert z != 0 and z != d
            assert (z in s2, ((z - d) % 13) in s2) == want
    # Check G2 is self-complementary via x -> 5*x mod 13
    for u in range(13):
        for v in range(u + 1, 13):
            assert ((g2[u] >> v) & 1) == (1 - ((g2[(5 * u) % 13] >> ((5 * v) % 13)) & 1))

    # Check G1 is self-complementary via explicit bijection (r, c) -> (r + c, r - c) mod 3
    # (Edges in G1 iff dr=0 or dc=0 iff d(r+c) = ±d(r-c); non-edges iff dr!=0 and dc!=0 iff d(r+c)=0 or d(r-c)=0!)
    coords1 = [(r, c) for r in range(3) for c in range(3)]
    idx1 = {coords1[i]: i for i in range(9)}
    phi1 = [idx1[((r + c) % 3, (r - c) % 3)] for r, c in coords1]
    assert len(set(phi1)) == 9
    for u in range(9):
        for v in range(u + 1, 9):
            assert ((g1[u] >> v) & 1) == (1 - ((g1[phi1[u]] >> phi1[v]) & 1))

    # Enumerate ALL 34 non-isomorphic 5-vertex simple graphs
    pairs5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    iso5 = {}
    for mask in range(1 << 10):
        es = [pairs5[t] for t in range(10) if (mask >> t) & 1]
        c = canon_graph(es, 5)
        if c not in iso5:
            iso5[c] = edges_to_adj(es, 5)
    assert len(iso5) == 34, f"Expected 34 5-vertex classes, got {len(iso5)}"

    miss_g1 = []
    miss_g2 = []
    miss_g3 = []
    surv_g1 = []
    surv_all = []
    for c in sorted(iso5):
        pat = iso5[c]
        in1 = contains_induced(g1, 9, pat, 5)
        in2 = contains_induced(g2, 13, pat, 5)
        in3 = contains_induced(g3, 25, pat, 5)
        if not in1:
            miss_g1.append(c)
        else:
            surv_g1.append((c, pat))
        if not in2:
            miss_g2.append(c)
        if not in3:
            miss_g3.append(c)
        if in1 and in2 and in3:
            surv_all.append(c)

    assert len(miss_g1) == 29, f"Expected G1 misses 29, got {len(miss_g1)}"
    assert len(miss_g2) == 12, f"Expected G2 misses 12, got {len(miss_g2)}"
    assert len(miss_g3) == 7, f"Expected G3 misses 7, got {len(miss_g3)}"
    assert len(surv_g1) == 5, f"Expected 5 survivors in G1, got {len(surv_g1)}"
    assert len(surv_all) == 0, f"Graphs present in all 3: {surv_all}"

    # Verify the exact identities of the 5 survivors in G1:
    # C_4+K_1, bowtie, P_5, house, bull
    c4_k1 = canon_graph([(0, 1), (0, 2), (1, 3), (2, 3)], 5)
    bowtie = canon_graph([(0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4)], 5)
    p5 = canon_graph([(0, 1), (1, 2), (2, 3), (3, 4)], 5)
    house = canon_graph([(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4)], 5)
    bull = canon_graph([(0, 1), (1, 2), (0, 2), (0, 3), (1, 4)], 5)
    surv_set = {c for c, _ in surv_g1}
    assert surv_set == {c4_k1, bowtie, p5, house, bull}

    # Check G2 avoids C_4+K_1 and bowtie; G3 avoids P_5, house, bull (all prime & absent in C_5)
    assert c4_k1 in miss_g2 and bowtie in miss_g2
    assert p5 in miss_g3 and house in miss_g3 and bull in miss_g3
    for nm, g in [("P5", p5), ("house", house), ("bull", bull)]:
        assert is_prime(iso5[g], 5), f"{nm} should be prime"

    # Check G2 avoids C_4+K_1 and bowtie via direct enumeration of all C(12, 4) = 495 quadruples containing vertex 0
    # (valid by vertex-transitivity of G2)
    quad_count = 0
    for q in itertools.combinations(range(1, 13), 4):
        quad_count += 1
        vs = (0,) + q
        sub = [0] * 5
        for i in range(5):
            for j in range(i + 1, 5):
                if (g2[vs[i]] >> vs[j]) & 1:
                    sub[i] |= 1 << j
                    sub[j] |= 1 << i
        es = [(i, j) for i in range(5) for j in range(i + 1, 5) if (sub[i] >> j) & 1]
        cg = canon_graph(es, 5)
        assert cg != c4_k1 and cg != bowtie
    assert quad_count == 495

    # Check minimality of witness triple (every pair leaves survivors)
    surv_12 = [c for c in iso5 if contains_induced(g1, 9, iso5[c], 5) and contains_induced(g2, 13, iso5[c], 5)]
    surv_13 = [c for c in iso5 if contains_induced(g1, 9, iso5[c], 5) and contains_induced(g3, 25, iso5[c], 5)]
    surv_23 = [c for c in iso5 if contains_induced(g2, 13, iso5[c], 5) and contains_induced(g3, 25, iso5[c], 5)]
    assert len(surv_12) == 3 and len(surv_13) == 2 and len(surv_23) == 19

    # Check 4-vertexRemark: G1 misses 6 of 11 4-vertex classes
    pairs4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    iso4 = {}
    for mask in range(1 << 6):
        es = [pairs4[t] for t in range(6) if (mask >> t) & 1]
        c = canon_graph(es, 4)
        if c not in iso4:
            iso4[c] = edges_to_adj(es, 4)
    assert len(iso4) == 11
    miss4_g1 = [c for c in iso4 if not contains_induced(g1, 9, iso4[c], 4)]
    assert len(miss4_g1) == 6
    expected_miss4 = {
        canon_graph([], 4),
        canon_graph([(0, 1)], 4),
        canon_graph([(0, 1), (0, 2), (1, 2)], 4),
        canon_graph([(0, 1), (0, 2), (0, 3)], 4),
        canon_graph([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], 4),
        canon_graph([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 4),
    }
    assert set(miss4_g1) == expected_miss4

    # Check G4 (12 vertices) is EA_3 and C_4-free (hence its complement is EA_3 and 2K_2-free),
    # completing E[F] = W*[F] for all 11 4-vertex graphs and E[F] = 3 <=> W*[F] = 3 for all F with |V(F)| >= 2.
    g4 = [2634, 721, 1384, 1093, 1666, 2820, 15, 1298, 3236, 2099, 412, 801]
    check_simple_and_ea3(g4, 12, "G4=C4free-12")
    c4_pat = edges_to_adj([(0, 1), (0, 2), (1, 3), (2, 3)], 4)
    m2k2_pat = edges_to_adj([(0, 1), (2, 3)], 4)
    assert not contains_induced(g4, 12, c4_pat, 4), "G4 must be C_4-free"
    g4_comp = [((1 << 12) - 1) ^ (1 << u) ^ g4[u] for u in range(12)]
    check_simple_and_ea3(g4_comp, 12, "co-G4=2K2free-12")
    assert not contains_induced(g4_comp, 12, m2k2_pat, 4), "co-G4 must be 2K_2-free"

    print(f"G1=K3[]K3 EA_3 OK; self-comp OK; misses {len(miss_g1)}/34 (5-vert), {len(miss4_g1)}/11 (4-vert)")
    print(f"G2=Circ(13,{{1,2,4}}) EA_3 OK; self-comp (x->5x) OK; misses {len(miss_g2)}/34 (incl C4+K1, bowtie; 495-quadruple check OK)")
    print(f"G3=C5[C5]~=Circ(25,{{1,4,6,9,10,11}}) EA_3 OK; misses {len(miss_g3)}/34 (incl prime P5, house, bull)")
    print("G4 (12-vert) EA_3 & C4-free OK; co-G4 EA_3 & 2K2-free OK (E[C4]=E[2K2]=4)")
    print(f"Pairwise survivors: (1,2)={len(surv_12)}, (1,3)={len(surv_13)}, (2,3)={len(surv_23)}, (1,2,3)={len(surv_all)}")
    ast_self_audit()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
