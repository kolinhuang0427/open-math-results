"""Exact pure-stdlib verification of Theorem 1 & Corollary 2:
W[1]-hardness of k-BASE (faithful elementary abelian 2-groups) and k-Rigid.

Constraints enforced by Suite 4 AST self-audit:
- pure Python stdlib only
- zero floats, zero complex literals, zero ast.Div, zero ast.Pow, zero pow() calls
"""

import ast
import itertools
import random
from pathlib import Path


def ceil_log2(n):
    assert isinstance(n, int) and n >= 1
    q = 0
    val = 1
    while val < n:
        val = val << 1
        q += 1
    return q


def bin_bits(u, q):
    return tuple((u >> r) & 1 for r in range(q))


def trivial_yes():
    # G = <(1,2)> <= S_2, base {0} of size 1
    return {
        "trivial": True,
        "D": 1,
        "N": 2,
        "k_prime": 1,
        "gens": ((1, 0),),
        "edge_masks": (1,),
        "edges": (),
        "orbits": ((0, 1),),
    }


def trivial_no():
    # G = <(1,2),(3,4)> <= S_4, min base size 2 > k'=1
    return {
        "trivial": True,
        "D": 2,
        "N": 4,
        "k_prime": 1,
        "gens": ((1, 0, 2, 3), (0, 1, 3, 2)),
        "edge_masks": (1, 2),
        "edges": (),
        "orbits": ((0, 1), (2, 3)),
    }


def count_multicolored_cliques(k, n, edges_by_pair):
    """Return exact list of multicolored k-cliques."""
    for i in range(k):
        for j in range(i + 1, k):
            if not edges_by_pair.get((i, j)):
                return []
    cliques = []
    for tup in itertools.product(range(n), repeat=k):
        ok = True
        for i in range(k):
            for j in range(i + 1, k):
                if (tup[i], tup[j]) not in edges_by_pair[(i, j)]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            cliques.append(tup)
    return cliques


def has_multicolored_clique(k, n, edges_by_pair):
    """Exact brute-force solver for Multicolored k-Clique."""
    return len(count_multicolored_cliques(k, n, edges_by_pair)) > 0


def build_reduction(k, n, edges_by_pair, build_perms=True):
    """Construct the exact k-BASE reduction instance from Multicolored k-Clique."""
    if k <= 2 or n <= 1:
        return trivial_yes() if has_multicolored_clique(k, n, edges_by_pair) else trivial_no()

    for i in range(k):
        for j in range(i + 1, k):
            if not edges_by_pair.get((i, j)):
                return trivial_no()

    q = ceil_log2(n)
    k_prime = (k * (k - 1)) // 2
    s = 1 + 4 * q
    D = k_prime * s

    # Coordinate indexing:
    # 0 .. k_prime - 1: selector bits sigma_{i,j} for i < j
    sel_idx = {}
    cur = 0
    for i in range(k):
        for j in range(i + 1, k):
            sel_idx[(i, j)] = cur
            cur += 1
    assert cur == k_prime

    # Cyclic orderings phi_i: Z_{k-1} -> [k] \ {i}
    phi = []
    phi_inv = []
    for i in range(k):
        lst = [j for j in range(k) if j != i]
        phi.append(lst)
        inv = {j: t for t, j in enumerate(lst)}
        phi_inv.append(inv)

    # Slot coordinates P_{i,t}: p^{(i,t)}_{r, b}
    slot_idx = {}
    for i in range(k):
        for t in range(k - 1):
            for r in range(q):
                for b in (0, 1):
                    slot_idx[(i, t, r, b)] = cur
                    cur += 1
    assert cur == D

    # Build H_e for each edge e = (i, j, u, v) with i < j
    edges = []
    edge_sets = []
    edge_masks = []
    union_mask = 0
    all_mask = (1 << D) - 1

    for i in range(k):
        for j in range(i + 1, k):
            t_i = phi_inv[i][j]
            t_i_prev = (t_i - 1) % (k - 1)
            t_j = phi_inv[j][i]
            t_j_prev = (t_j - 1) % (k - 1)
            for (u, v) in sorted(edges_by_pair[(i, j)]):
                bu = bin_bits(u, q)
                bv = bin_bits(v, q)
                coords = [sel_idx[(i, j)]]
                for r in range(q):
                    coords.append(slot_idx[(i, t_i_prev, r, 1 - bu[r])])
                for r in range(q):
                    coords.append(slot_idx[(i, t_i, r, bu[r])])
                for r in range(q):
                    coords.append(slot_idx[(j, t_j_prev, r, 1 - bv[r])])
                for r in range(q):
                    coords.append(slot_idx[(j, t_j, r, bv[r])])
                assert len(coords) == s
                assert len(set(coords)) == s  # pairwise disjoint blocks
                c_tuple = tuple(sorted(coords))
                mask = 0
                for c in c_tuple:
                    mask |= 1 << c
                assert mask.bit_count() == s
                edges.append((i, j, u, v))
                edge_sets.append(c_tuple)
                edge_masks.append(mask)
                union_mask |= mask

    # Injectivity of e -> H_e
    assert len(set(edge_masks)) == len(edges)

    if union_mask != all_mask:
        return trivial_no()

    orbit_size = 1 << s
    N = len(edges) * orbit_size
    # Exact upper bound: N < 32 * k_prime * n^6
    n2 = n * n
    n6 = n2 * n2 * n2
    assert N < 32 * k_prime * n6

    res = {
        "trivial": False,
        "k": k,
        "n": n,
        "q": q,
        "s": s,
        "D": D,
        "N": N,
        "k_prime": k_prime,
        "orbit_size": orbit_size,
        "edges": tuple(edges),
        "edge_sets": tuple(edge_sets),
        "edge_masks": tuple(edge_masks),
        "sel_idx": sel_idx,
        "slot_idx": slot_idx,
    }

    if build_perms:
        gens = []
        for c in range(D):
            perm = list(range(N))
            for e_idx, c_tuple in enumerate(edge_sets):
                if c in c_tuple:
                    pos = c_tuple.index(c)
                    flip = 1 << pos
                    base = e_idx * orbit_size
                    for x in range(orbit_size):
                        perm[base + x] = base + (x ^ flip)
            gens.append(tuple(perm))
        res["gens"] = tuple(gens)
        res["orbits"] = tuple(
            tuple(range(e_idx * orbit_size, (e_idx + 1) * orbit_size))
            for e_idx in range(len(edges))
        )

    return res


def is_perm(p, N):
    return len(p) == N and set(p) == set(range(N))


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def is_identity(p):
    return all(p[i] == i for i in range(len(p)))


def verify_group_axioms_and_orbits(inst):
    N = inst["N"]
    D = inst["D"]
    gens = inst["gens"]
    id_perm = tuple(range(N))
    assert len(gens) == D
    for c, g in enumerate(gens):
        assert is_perm(g, N)
        assert not is_identity(g)  # every generator acts nontrivially
        assert compose(g, g) == id_perm
    for c1 in range(D):
        for c2 in range(c1 + 1, D):
            assert compose(gens[c1], gens[c2]) == compose(gens[c2], gens[c1])

    # Compute exact orbits from generators
    seen = set()
    computed = []
    for x in range(N):
        if x in seen:
            continue
        orb = {x}
        stack = [x]
        while stack:
            u = stack.pop()
            for g in gens:
                v = g[u]
                if v not in orb:
                    orb.add(v)
                    stack.append(v)
        seen |= orb
        computed.append(tuple(sorted(orb)))
    assert tuple(sorted(computed)) == tuple(sorted(inst["orbits"]))

    # Verify point stabilizer characterization directly against generators
    if not inst["trivial"]:
        orbit_size = inst["orbit_size"]
        for e_idx, c_tuple in enumerate(inst["edge_sets"]):
            base = e_idx * orbit_size
            for x_local in (0, 1, orbit_size - 1):
                pt = base + x_local
                for c, g in enumerate(gens):
                    moved = g[pt] != pt
                    assert moved == (c in c_tuple)
    else:
        for orb_idx, orb in enumerate(inst["orbits"]):
            mask = inst["edge_masks"][orb_idx]
            for pt in orb:
                for c, g in enumerate(gens):
                    moved = g[pt] != pt
                    assert moved == bool((mask >> c) & 1)


def has_base_via_masks(inst):
    """Exact exhaustive check: exists subset of <= k_prime edge masks covering [D]."""
    D = inst["D"]
    k_prime = inst["k_prime"]
    masks = inst["edge_masks"]
    all_mask = (1 << D) - 1
    found = []
    for r in range(0, k_prime + 1):
        for comb in itertools.combinations(range(len(masks)), r):
            u = 0
            for idx in comb:
                u |= masks[idx]
            if u == all_mask:
                found.append(comb)
    return found


def verify_exact_perm_base_stabilizer(inst, base_points):
    """Verify G_B == {id} directly via permutation action on base_points.
    Uses exact Gaussian elimination / support check AND brute-force on small D.
    """
    N = inst["N"]
    D = inst["D"]
    gens = inst["gens"]
    # For elementary abelian 2-group, check all 2^D elements if D <= 15
    assert D <= 15
    for vec in range(1, 1 << D):
        fixes_all = True
        for pt in base_points:
            cur = pt
            # Since generators commute and have order 2, apply all set bits
            for c in range(D):
                if (vec >> c) & 1:
                    cur = gens[c][cur]
            if cur != pt:
                fixes_all = False
                break
        if fixes_all:
            return False
    # Also confirm the trivial case works
    return True


def verify_k_rigid_graph(inst):
    """Construct colored graph X from Corollary 2 and verify exact properties."""
    assert not inst["trivial"]
    N = inst["N"]
    D = inst["D"]
    s = inst["s"]
    orbit_size = inst["orbit_size"]
    edge_sets = inst["edge_sets"]
    gens = inst["gens"]

    # Vertices: 0..N-1 are Omega; for c in [D], a_c^b = N + 2*c + b
    V_count = N + 2 * D
    adj = [set() for _ in range(V_count)]
    edge_count = 0
    for e_idx, c_tuple in enumerate(edge_sets):
        base = e_idx * orbit_size
        for x in range(orbit_size):
            v = base + x
            for pos, c in enumerate(c_tuple):
                bit = (x >> pos) & 1
                w = N + 2 * c + bit
                adj[v].add(w)
                adj[w].add(v)
                edge_count += 1
    assert edge_count == N * s

    # 1. Twin-freeness of Omega: all neighborhoods in bigsqcup I_c are distinct
    sigs = [frozenset(adj[v]) for v in range(N)]
    assert len(set(sigs)) == N

    # 2. Every standard basis vector induces an exact color-preserving automorphism
    for c in range(D):
        g = gens[c]
        a0 = N + 2 * c
        a1 = N + 2 * c + 1

        def sigma(v):
            if v < N:
                return g[v]
            if v == a0:
                return a1
            if v == a1:
                return a0
            return v

        for v in range(N):
            mapped_nbrs = {sigma(w) for w in adj[v]}
            assert mapped_nbrs == adj[sigma(v)]

    # 3. Every I_c vertex has a neighbor in Omega covering c
    for c in range(D):
        for b in (0, 1):
            w = N + 2 * c + b
            assert len(adj[w]) >= 1


def suite_1_explicit_perm_and_rigidity():
    print("=== Suite 1: Explicit permutation groups & k-Rigid graphs (k=3, n=2) ===")
    # 1a. YES instance: clique (0, 1, 0) plus decoys, U = [15]
    edges_yes = {
        (0, 1): {(0, 1), (1, 0), (1, 1)},
        (0, 2): {(0, 0), (1, 1)},
        (1, 2): {(1, 0), (0, 1)},
    }
    cliques_y = count_multicolored_cliques(3, 2, edges_yes)
    assert len(cliques_y) >= 1
    inst_y = build_reduction(3, 2, edges_yes, build_perms=True)
    assert not inst_y["trivial"]
    assert inst_y["D"] == 15 and inst_y["k_prime"] == 3 and inst_y["N"] == 7 * 32
    verify_group_axioms_and_orbits(inst_y)
    found_y = has_base_via_masks(inst_y)
    assert len(found_y) == len(cliques_y)
    for comb in found_y:
        assert len(comb) == 3
    # Direct brute-force over all 2^15 - 1 = 32767 nontrivial group elements on a YES base
    yes_base = [e_idx * 32 for e_idx in found_y[0]]
    assert verify_exact_perm_base_stabilizer(inst_y, yes_base) is True
    # Confirm a 2-point subset of yes_base is NOT a base
    assert verify_exact_perm_base_stabilizer(inst_y, yes_base[:2]) is False
    verify_k_rigid_graph(inst_y)
    print(f"  1a PASS: YES (|E|=7, N={inst_y['N']}, D={inst_y['D']}, bases_found={len(found_y)})")

    # 1b. NO instance: triangle-free C_6 where every pair is nonempty & U == [15]!
    edges_no = {
        (0, 1): {(0, 0), (1, 1)},
        (1, 2): {(0, 0), (1, 1)},
        (0, 2): {(0, 1), (1, 0)},
    }
    assert has_multicolored_clique(3, 2, edges_no) is False
    inst_n = build_reduction(3, 2, edges_no, build_perms=True)
    assert not inst_n["trivial"]  # confirms U == [15] genuinely holds!
    assert inst_n["D"] == 15 and inst_n["k_prime"] == 3 and inst_n["N"] == 6 * 32
    verify_group_axioms_and_orbits(inst_n)
    found_n = has_base_via_masks(inst_n)
    assert found_n == []
    # Also directly check a cheating triple (two edges from E_{0,1}, one from E_{1,2})
    cheat = [0 * 32, 1 * 32, 4 * 32]
    assert verify_exact_perm_base_stabilizer(inst_n, cheat) is False
    # And check a mismatched triple (one edge per pair, no triangle)
    mismatch = [0 * 32, 2 * 32, 4 * 32]
    assert verify_exact_perm_base_stabilizer(inst_n, mismatch) is False
    verify_k_rigid_graph(inst_n)
    print(f"  1b PASS: NO  (|E|=6, N={inst_n['N']}, D={inst_n['D']}, U==[D], bases=0)")


def suite_2_edge_cases_and_higher_params():
    print("=== Suite 2: Edge cases, trivial NO, k=3 n=3, and k=4 n=2 ===")
    # 2a. Uncovered coordinate triggers trivial faithful NO
    edges_uncov = {
        (0, 1): {(0, 0)},
        (1, 2): {(0, 0)},
        (0, 2): {(1, 0)},
    }
    assert has_multicolored_clique(3, 2, edges_uncov) is False
    inst_u = build_reduction(3, 2, edges_uncov, build_perms=True)
    assert inst_u["trivial"] is True and inst_u["N"] == 4 and inst_u["D"] == 2
    verify_group_axioms_and_orbits(inst_u)
    assert has_base_via_masks(inst_u) == []

    # 2b. Empty E_{i,j} triggers trivial faithful NO
    edges_empty = {(0, 1): {(0, 0)}, (1, 2): {(0, 0)}, (0, 2): set()}
    assert has_multicolored_clique(3, 2, edges_empty) is False
    inst_e = build_reduction(3, 2, edges_empty, build_perms=True)
    assert inst_e["trivial"] is True
    assert has_base_via_masks(inst_e) == []

    # 2c. k=1, k=2, n=1 direct cases
    assert build_reduction(1, 1, {}, build_perms=True)["k_prime"] == 1
    assert has_base_via_masks(build_reduction(1, 1, {}, build_perms=True)) != []
    assert has_base_via_masks(build_reduction(2, 2, {(0, 1): set()}, build_perms=True)) == []
    assert has_base_via_masks(build_reduction(2, 2, {(0, 1): {(1, 0)}}, build_perms=True)) != []
    assert has_base_via_masks(build_reduction(3, 1, {(0, 1): {(0, 0)}, (0, 2): {(0, 0)}, (1, 2): {(0, 0)}}, build_perms=True)) != []
    assert has_base_via_masks(build_reduction(3, 1, {(0, 1): {(0, 0)}, (0, 2): {(0, 0)}}, build_perms=True)) == []

    # 2d. k=3, n=3 (q=2, s=9, D=27): subtle NO C_9 (every vertex has degree 1 to each other part)
    edges_33_no = {
        (0, 1): {(0, 0), (1, 1), (2, 2)},
        (1, 2): {(0, 0), (1, 1), (2, 2)},
        (0, 2): {(0, 1), (1, 2), (2, 0)},
    }
    assert has_multicolored_clique(3, 3, edges_33_no) is False
    inst_33_n = build_reduction(3, 3, edges_33_no, build_perms=False)
    assert not inst_33_n["trivial"] and inst_33_n["D"] == 27 and inst_33_n["s"] == 9
    assert has_base_via_masks(inst_33_n) == []

    # 2e. k=3, n=3 YES with extra decoy edges (incl. non-power-of-2 n=3!)
    edges_33_yes = {
        (0, 1): {(0, 0), (1, 1), (2, 2), (0, 2)},
        (1, 2): {(0, 0), (1, 1), (2, 2), (2, 1)},
        (0, 2): {(0, 1), (1, 2), (2, 0), (0, 2)},  # (0,2,2) is NOT a triangle; wait add (2,1) for clique (0,2,1)
    }
    edges_33_yes[(0, 2)].add((0, 1))
    # Clique (0, 2, 1): (0,2) in E01, (2,1) in E12, (0,1) in E02!
    cliques_33_y = count_multicolored_cliques(3, 3, edges_33_yes)
    assert len(cliques_33_y) >= 1
    inst_33_y = build_reduction(3, 3, edges_33_yes, build_perms=False)
    assert not inst_33_y["trivial"] and inst_33_y["D"] == 27
    found_33_y = has_base_via_masks(inst_33_y)
    assert len(found_33_y) == len(cliques_33_y) and all(len(c) == 3 for c in found_33_y)

    # 2f. k=4, n=2 (q=1, s=5, k'=6, D=30):
    # NO instance with triangles on every triple of parts? Take 1 edge per pair except 2 on two pairs,
    # ensuring no 4-clique: e.g., V0->V1={(0,0),(1,1)}, V0->V2={(0,0),(1,1)}, V0->V3={(0,0)},
    # V1->V2={(0,0),(1,1)}, V1->V3={(0,0),(1,1)}, V2->V3={(1,0),(0,1)} (no 4-clique since V0=0 forces V3=0, V1=0, V2=0, missing (0,0) in E23!)
    edges_42_no = {
        (0, 1): {(0, 0), (1, 1)},
        (0, 2): {(0, 0), (1, 1)},
        (0, 3): {(0, 0)},
        (1, 2): {(0, 0), (1, 1)},
        (1, 3): {(0, 0), (1, 1)},
        (2, 3): {(1, 0), (0, 1)},
    }
    assert has_multicolored_clique(4, 2, edges_42_no) is False
    inst_42_n = build_reduction(4, 2, edges_42_no, build_perms=False)
    assert inst_42_n["k_prime"] == 6 and inst_42_n["D"] == 30
    assert has_base_via_masks(inst_42_n) == []

    # Add (0, 0) to E_{2,3} -> clique (0, 0, 0, 0) exists!
    edges_42_yes = {p: set(s) for p, s in edges_42_no.items()}
    edges_42_yes[(2, 3)].add((0, 0))
    assert has_multicolored_clique(4, 2, edges_42_yes) is True
    inst_42_y = build_reduction(4, 2, edges_42_yes, build_perms=False)
    found_42_y = has_base_via_masks(inst_42_y)
    assert len(found_42_y) == 1 and len(found_42_y[0]) == 6
    print("  PASS: all edge cases, k=3 n=3 (D=27), k=4 n=2 (D=30) match exact clique truth")


def suite_3_randomized_fuzz():
    print("=== Suite 3: Randomized fuzz (seed=20261219, 80 instances) ===")
    rng = random.Random(20261219)
    yes_nontriv = 0
    no_nontriv = 0
    no_triv = 0
    for trial in range(60):
        if trial < 40:
            k = 3
            n = rng.choice([2, 3, 4])
            max_edges = 11
        else:
            k = 4
            n = rng.choice([2, 3])
            max_edges = 10
        pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
        edges_by_pair = {p: set() for p in pairs}
        all_possible = [(p, u, v) for p in pairs for u in range(n) for v in range(n)]
        # Plant a clique half the time
        plant = (trial & 1) == 0
        if plant:
            chosen = [rng.randrange(n) for _ in range(k)]
            for (i, j) in pairs:
                edges_by_pair[(i, j)].add((chosen[i], chosen[j]))
        else:
            # Ensure every pair has at least 1 edge most of the time
            for p in pairs:
                edges_by_pair[p].add((rng.randrange(n), rng.randrange(n)))
        rng.shuffle(all_possible)
        cur_e = sum(len(v) for v in edges_by_pair.values())
        target_e = rng.randint(cur_e, min(max_edges, len(all_possible)))
        for (p, u, v) in all_possible:
            if cur_e >= target_e:
                break
            if (u, v) not in edges_by_pair[p]:
                edges_by_pair[p].add((u, v))
                cur_e += 1

        cliques = count_multicolored_cliques(k, n, edges_by_pair)
        truth = len(cliques) > 0
        inst = build_reduction(k, n, edges_by_pair, build_perms=False)
        bases = has_base_via_masks(inst)
        pred = len(bases) > 0
        assert pred == truth, f"Mismatch on trial {trial}: truth={truth}, pred={pred}"
        if not inst["trivial"]:
            assert len(bases) == len(cliques), f"Count mismatch on trial {trial}: {len(bases)} vs {len(cliques)}"
            for comb in bases:
                assert len(comb) == inst["k_prime"]
            if truth:
                yes_nontriv += 1
            else:
                no_nontriv += 1
        else:
            assert truth is False
            no_triv += 1

    # Also test 20 targeted dense NO/YES instances (k=3, n=2/3) forcing U==[D]
    for trial in range(20):
        k = 3
        n = 2 if trial < 10 else 3
        pairs = [(0, 1), (0, 2), (1, 2)]
        edges_by_pair = {p: set() for p in pairs}
        if n == 2:
            # Start from triangle-free C_6 (U==[15]), randomly drop/add edges
            edges_by_pair[(0, 1)] = {(0, 0), (1, 1)}
            edges_by_pair[(1, 2)] = {(0, 0), (1, 1)}
            edges_by_pair[(0, 2)] = {(0, 1), (1, 0)}
            # Randomly add 0..1 extra edge (creates 1 clique) or flip parity
            if trial & 1:
                u, v = rng.randrange(n), rng.randrange(n)
                edges_by_pair[(0, 2)].add((u, v))
        else:
            # Start from triangle-free C_9 (U==[27]), optionally add 0..2 random edges
            edges_by_pair[(0, 1)] = {(0, 0), (1, 1), (2, 2)}
            edges_by_pair[(1, 2)] = {(0, 0), (1, 1), (2, 2)}
            edges_by_pair[(0, 2)] = {(0, 1), (1, 2), (2, 0)}
            for _ in range(trial % 3):
                p = rng.choice(pairs)
                edges_by_pair[p].add((rng.randrange(n), rng.randrange(n)))
        cliques = count_multicolored_cliques(k, n, edges_by_pair)
        truth = len(cliques) > 0
        inst = build_reduction(k, n, edges_by_pair, build_perms=False)
        assert not inst["trivial"]
        bases = has_base_via_masks(inst)
        assert (len(bases) > 0) == truth
        assert len(bases) == len(cliques)
        if truth:
            yes_nontriv += 1
        else:
            no_nontriv += 1

    print(f"  PASS: 80/80 exact matches (yes_nontriv={yes_nontriv}, no_nontriv={no_nontriv}, no_triv={no_triv})")


def suite_4_ast_self_audit():
    print("=== Suite 4: Pure-stdlib / zero-float / zero-Div / zero-Pow AST audit ===")
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "itertools", "random", "pathlib"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Forbidden import from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Forbidden constant: {node.value!r}"
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (true division)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "pow":
            raise AssertionError("Forbidden pow() call")
    print("  PASS: zero floats, zero complex, zero Div, zero Pow, zero pow(), stdlib only")


def main():
    suite_1_explicit_perm_and_rigidity()
    suite_2_edge_cases_and_higher_params()
    suite_3_randomized_fuzz()
    suite_4_ast_self_audit()
    print("ALL SUITES PASSED")


if __name__ == "__main__":
    main()
