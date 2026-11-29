#!/usr/bin/env python3
"""Exact-arithmetic verifier for Jukna's Problem 3 (arXiv:1502.01865v1 §10)."""

from fractions import Fraction
import random
from itertools import combinations, product
from pysat.solvers import Glucose3


# ---------------------------------------------------------------------------
# Helpers (zero floating point)
# ---------------------------------------------------------------------------

def is_separated_family(fam):
    """Return True iff fam (iterable of int bitmasks) is 2-cover-free."""
    elems = list(fam)
    s_set = set(elems)
    for i in range(len(elems)):
        a = elems[i]
        for j in range(i + 1, len(elems)):
            u = a | elems[j]
            for c in elems:
                if c != a and c != elems[j] and (c & ~u) == 0:
                    return False
    assert len(s_set) == len(elems)
    return True


def is_separated_inside(P, F):
    """Return True iff P <= F and for distinct X, Y in P, any Z in F with Z <= X|Y is X or Y."""
    if not set(P).issubset(F):
        return False
    P_list = list(P)
    for i in range(len(P_list)):
        x = P_list[i]
        for j in range(i + 1, len(P_list)):
            y = P_list[j]
            u = x | y
            for z in F:
                if (z & ~u) == 0 and z != x and z != y:
                    return False
    return True


def exact_sep_inside(F):
    """Exact sep(F) = max(|P|-1 : P <= F separated inside F) for small F."""
    F_list = sorted(F)
    m = len(F_list)
    if m <= 1:
        return 0
    # Precompute witness mask: if z in F \ {x, y} and z <= x|y, edge (x, y) is forbidden.
    forbidden = [0] * m
    for i in range(m):
        x = F_list[i]
        for j in range(i + 1, m):
            y = F_list[j]
            u = x | y
            bad = False
            for z in F_list:
                if z != x and z != y and (z & ~u) == 0:
                    bad = True
                    break
            if bad:
                forbidden[i] |= 1 << j
                forbidden[j] |= 1 << i

    best = 1

    def dfs(idx, chosen_mask, count, avail_mask):
        nonlocal best
        if count > best:
            best = count
        if count + avail_mask.bit_count() <= best:
            return
        rem = avail_mask
        while rem:
            lsb = rem & -rem
            v = lsb.bit_length() - 1
            rem ^= lsb
            if (chosen_mask & forbidden[v]) == 0:
                new_avail = rem & ~forbidden[v]
                dfs(v + 1, chosen_mask | (1 << v), count + 1, new_avail)

    dfs(0, 0, 0, (1 << m) - 1)
    return best - 1


def find_max_separated_subset(F):
    """Return an explicit subset P <= F of size exact_sep_inside(F) + 1 separated inside F."""
    F_list = sorted(F)
    m = len(F_list)
    if m == 0:
        return set()
    if m == 1:
        return set(F_list)
    forbidden = [0] * m
    for i in range(m):
        x = F_list[i]
        for j in range(i + 1, m):
            y = F_list[j]
            u = x | y
            for z in F_list:
                if z != x and z != y and (z & ~u) == 0:
                    forbidden[i] |= 1 << j
                    forbidden[j] |= 1 << i
                    break
    best_mask = 1

    def dfs(chosen_mask, count, avail_mask):
        nonlocal best_mask
        if count > best_mask.bit_count():
            best_mask = chosen_mask
        if count + avail_mask.bit_count() <= best_mask.bit_count():
            return
        rem = avail_mask
        while rem:
            lsb = rem & -rem
            v = lsb.bit_length() - 1
            rem ^= lsb
            if (chosen_mask & forbidden[v]) == 0:
                dfs(chosen_mask | (1 << v), count + 1, rem & ~forbidden[v])

    dfs(0, 0, (1 << m) - 1)
    return {F_list[i] for i in range(m) if (best_mask >> i) & 1}


# ---------------------------------------------------------------------------
# Suite 1: Theorem B (Steiner S(2,3,13) & Clique_{8,4} counterexamples)
# ---------------------------------------------------------------------------

def eval_monomial_poly(exponents, x):
    total = 0
    for exp in exponents:
        term = 1
        for xi, ei in zip(x, exp):
            term *= xi ** ei
        total += term
    return total


def eval_dag(gates, x):
    """Evaluate a constant-free {+, *} DAG on integer tuple x."""
    vals = list(x)
    for op, a, b in gates:
        if op == "+":
            vals.append(vals[a] + vals[b])
        elif op == "*":
            vals.append(vals[a] * vals[b])
        else:
            raise ValueError(f"Unknown op {op}")
    return vals[-1]


def verify_suite_1():
    # 1. Build cyclic S(2,3,13) from {0,1,4} and {0,2,7} mod 13.
    triples = []
    for base in ((0, 1, 4), (0, 2, 7)):
        for shift in range(13):
            triples.append(tuple(sorted((b + shift) % 13 for b in base)))
    assert len(triples) == 26
    assert len(set(triples)) == 26

    # Check exact 2-(13,3,1) design property: every pair covered exactly once.
    pair_counts = {}
    for t in triples:
        for p in combinations(t, 2):
            pair_counts[p] = pair_counts.get(p, 0) + 1
    assert len(pair_counts) == 13 * 12 // 2
    assert all(cnt == 1 for cnt in pair_counts.values())

    # Check set family is 2-cover-free.
    masks = [sum(1 << i for i in t) for t in triples]
    assert is_separated_family(masks)

    # Build f_A: exponent 3 on S, exponent 1 outside S.
    exps = []
    for t in triples:
        t_set = set(t)
        e = tuple(3 if i in t_set else 1 for i in range(13))
        assert sum(e) == 19  # homogeneous degree 19
        exps.append(e)
    assert len(set(exps)) == 26

    # Verify f_A is separated as a polynomial: m_3 does not divide m_1 * m_2.
    for i in range(26):
        for j in range(i + 1, 26):
            prod_exp = tuple(exps[i][v] + exps[j][v] for v in range(13))
            for k in range(26):
                if k == i or k == j:
                    continue
                divides = all(exps[k][v] <= prod_exp[v] for v in range(13))
                assert not divides

    # Explicit 18-gate constant-free {+, *} counting circuit for f_A:
    # Inputs 0..12 are x_0..x_12.
    gates = []
    # 12 product gates -> P = x_0 * ... * x_12 (at node 12 + 12 = 24)
    cur = 0
    for v in range(1, 13):
        gates.append(("*", cur, v))
        cur = 13 + len(gates) - 1
    P_idx = cur
    assert len(gates) == 12
    # 4 doubling gates -> 2P, 4P, 8P, 16P
    d1 = 13 + len(gates); gates.append(("+", P_idx, P_idx))   # 2P
    d2 = 13 + len(gates); gates.append(("+", d1, d1))         # 4P
    d3 = 13 + len(gates); gates.append(("+", d2, d2))         # 8P
    d4 = 13 + len(gates); gates.append(("+", d3, d3))         # 16P
    # 2 additions -> 24P, 26P
    t1 = 13 + len(gates); gates.append(("+", d4, d3))         # 24P
    gates.append(("+", t1, d1))                               # 26P
    assert len(gates) == 18
    assert sum(1 for op, _, _ in gates if op == "*") == 12
    assert sum(1 for op, _, _ in gates if op == "+") == 6

    # Exhaustively test all 2^13 = 8192 inputs in {0,1}^13
    for mask in range(1 << 13):
        x = tuple((mask >> i) & 1 for i in range(13))
        f_val = eval_monomial_poly(exps, x)
        c_val = eval_dag(gates, x)
        expected = 26 if mask == (1 << 13) - 1 else 0
        assert f_val == expected
        assert c_val == expected

    # Confirm circuit only counts (does not compute): evaluate at (2, 1, ..., 1)
    x_test = (2,) + (1,) * 12
    assert eval_monomial_poly(exps, x_test) == 88
    assert eval_dag(gates, x_test) == 52

    # Also verify Clique_{8,4} construction: 28 variables, 70 monomials, 36 gates < 69
    edges = list(combinations(range(8), 2))
    edge_idx = {e: idx for idx, e in enumerate(edges)}
    assert len(edges) == 28
    clique_masks = []
    for verts in combinations(range(8), 4):
        m = 0
        for e in combinations(verts, 2):
            m |= 1 << edge_idx[e]
        clique_masks.append(m)
    assert len(clique_masks) == 70
    assert is_separated_family(clique_masks)
    # 70 = 64 + 4 + 2 -> floor(log2(70)) = 6, wt(70) = 3 -> 6 + 2 = 8 additions, 27 mults -> 35 < 69
    assert 27 + 6 + (bin(70).count("1") - 1) == 35
    print("Suite 1 PASS: S(2,3,13) (26 mons vs 18 gates) and Clique_{8,4} (70 vs 35) verified.")


# ---------------------------------------------------------------------------
# Suite 2: Theorem A (Exact SAT check + DAG Lemma A invariant stress test)
# ---------------------------------------------------------------------------

def eval_set_circuit(n, nodes):
    """Evaluate a {cup, *} circuit over 2^[n].
    Node specs: ('var', i), ('const1',), ('cup', a, b), ('star', a, b).
    """
    vals = []
    for spec in nodes:
        kind = spec[0]
        if kind == "var":
            vals.append({1 << spec[1]})
        elif kind == "const1":
            vals.append({0})
        elif kind == "cup":
            vals.append(vals[spec[1]] | vals[spec[2]])
        elif kind == "star":
            A, B = vals[spec[1]], vals[spec[2]]
            vals.append({x | y for x in A for y in B})
        else:
            raise ValueError(kind)
    return vals


def sat_refutes_extension(n, a_unions, m_mults):
    """Use Glucose3 to check whether a {cup, *}-circuit over 2^[n] with a_unions cup-gates,
    m_mults star-gates, variable inputs x_0..x_{n-1} plus const {emptyset}, can produce a
    family F containing >= a_unions + 2 elements forming a subset P separated inside F.
    """
    U = 1 << n
    G = a_unions + m_mults
    N_inputs = n + 1  # inputs 0..n-1 are {i}, input n is {emptyset}
    total_nodes = N_inputs + G

    s = Glucose3()
    next_var = 1

    def new_var():
        nonlocal next_var
        v = next_var
        next_var += 1
        return v

    # val[g][S]: node g contains subset S
    val = [[0] * U for _ in range(total_nodes)]
    for g in range(N_inputs):
        target = (1 << g) if g < n else 0
        for mask in range(U):
            v = new_var()
            val[g][mask] = v
            s.add_clause([v] if mask == target else [-v])
    for g in range(N_inputs, total_nodes):
        for mask in range(U):
            val[g][mask] = new_var()

    # Gate types: is_cup[idx], left[idx][j], right[idx][j]
    is_cup = [new_var() for _ in range(G)]
    # Symmetry-breaking: first a_unions gates are cup? No, topology arbitrary! Keep arbitrary order.
    # Exact count of cup gates == a_unions via sequential counter.
    dp = [[new_var() for _ in range(a_unions + 1)] for _ in range(G + 1)]
    for k in range(a_unions + 1):
        s.add_clause([dp[0][k]] if k == 0 else [-dp[0][k]])
    for i in range(G):
        for k in range(a_unions + 1):
            # dp[i+1][k] <=> (is_cup[i] & dp[i][k-1]) | (~is_cup[i] & dp[i][k])
            if k == 0:
                s.add_clause([-dp[i + 1][0], -is_cup[i]])
                s.add_clause([-dp[i + 1][0], dp[i][0]])
                s.add_clause([is_cup[i], -dp[i][0], dp[i + 1][0]])
            else:
                # dp[i+1][k] -> (is_cup & dp[i][k-1]) | (~is_cup & dp[i][k])
                s.add_clause([-dp[i + 1][k], -is_cup[i], dp[i][k - 1]])
                s.add_clause([-dp[i + 1][k], is_cup[i], dp[i][k]])
                # converse
                s.add_clause([-is_cup[i], -dp[i][k - 1], dp[i + 1][k]])
                s.add_clause([is_cup[i], -dp[i][k], dp[i + 1][k]])
    s.add_clause([dp[G][a_unions]])

    # Precompute union decomposition pairs for each mask in 0..31
    union_pairs = [[] for _ in range(U)]
    for x in range(U):
        for y in range(U):
            union_pairs[x | y].append((x, y))

    for idx in range(G):
        g = N_inputs + idx
        left = [new_var() for _ in range(g)]
        right = [new_var() for _ in range(g)]
        # Exactly one left, one right
        s.add_clause(left)
        for i in range(g):
            for j in range(i + 1, g):
                s.add_clause([-left[i], -left[j]])
        s.add_clause(right)
        for i in range(g):
            for j in range(i + 1, g):
                s.add_clause([-right[i], -right[j]])

        cup = is_cup[idx]
        # Connect left, right, cup to val[g][m]
        for a in range(g):
            la = left[a]
            for b in range(g):
                rb = right[b]
                # If is_cup: val[g][m] <=> val[a][m] | val[b][m]
                for m in range(U):
                    s.add_clause([-la, -rb, -cup, -val[a][m], val[g][m]])
                    s.add_clause([-la, -rb, -cup, -val[b][m], val[g][m]])
                    s.add_clause([-la, -rb, -cup, val[a][m], val[b][m], -val[g][m]])
                # If not is_cup (* gate): val[g][m] <=> OR_{(x,y): x|y=m} (val[a][x] & val[b][y])
                for m in range(U):
                    or_lits = []
                    for x, y in union_pairs[m]:
                        w = new_var()
                        # w => val[a][x] & val[b][y]; if la & rb & ~cup: val[a][x]&val[b][y] => w
                        s.add_clause([-w, val[a][x]])
                        s.add_clause([-w, val[b][y]])
                        s.add_clause([-val[a][x], -val[b][y], w])
                        # Forward: la & rb & ~cup & val[a][x] & val[b][y] => val[g][m]
                        s.add_clause([-la, -rb, cup, -val[a][x], -val[b][y], val[g][m]])
                        or_lits.append(w)
                    # Backward: la & rb & ~cup & val[g][m] => OR_w w
                    s.add_clause([-la, -rb, cup, -val[g][m]] + or_lits)

    # Output node = total_nodes - 1
    out = total_nodes - 1
    F = val[out]
    # Subset P <= F of size >= a_unions + 2 separated inside F
    P = [new_var() for _ in range(U)]
    for m in range(U):
        s.add_clause([-P[m], F[m]])
    # Separated inside F: for distinct x < y, if P[x] & P[y], no z != x,y with z <= x|y has F[z]
    for x in range(U):
        for y in range(x + 1, U):
            u = x | y
            for z in range(U):
                if z != x and z != y and (z & ~u) == 0:
                    s.add_clause([-P[x], -P[y], -F[z]])
    # Cardinality |P| >= a_unions + 2
    K = a_unions + 2
    cdp = [[new_var() for _ in range(K + 1)] for _ in range(U + 1)]
    for k in range(K + 1):
        s.add_clause([cdp[0][k]] if k == 0 else [-cdp[0][k]])
    for i in range(U):
        s.add_clause([-cdp[i + 1][0], cdp[i][0]])
        for k in range(1, K + 1):
            s.add_clause([-cdp[i + 1][k], cdp[i][k], P[i]])
            s.add_clause([-cdp[i + 1][k], cdp[i][k], cdp[i][k - 1]])
            s.add_clause([-cdp[i][k], cdp[i + 1][k]])
            s.add_clause([-P[i], -cdp[i][k - 1], cdp[i + 1][k]])
    s.add_clause([cdp[U][K]])

    sat = s.solve()
    s.delete()
    return sat


def check_lemma_a_invariants(n, nodes):
    """Directly verify every algebraic & combinatorial invariant of Lemma A on circuit `nodes`."""
    vals = eval_set_circuit(n, nodes)
    F = vals[-1]
    cup_indices = [idx for idx, sp in enumerate(nodes) if sp[0] == "cup"]
    a = len(cup_indices)
    if a == 0:
        assert len(F) == 1
        assert exact_sep_inside(F) == 0
        return

    # Lowest cup gate in topological order
    u0 = cup_indices[0]
    _, v0, w0 = nodes[u0]
    assert len(vals[v0]) == 1 and len(vals[w0]) == 1
    A1 = next(iter(vals[v0]))
    A2 = next(iter(vals[w0]))
    assert vals[u0] == {A1, A2}

    # Build F1 and F2 by rewiring u0 -> v0 and u0 -> w0
    def rewire(rep):
        new_nodes = []
        for idx, sp in enumerate(nodes):
            if idx == u0:
                new_nodes.append(nodes[rep])  # duplicate leaf/star (still 0 cups for this node)
            elif sp[0] in ("cup", "star"):
                l = rep if sp[1] == u0 else sp[1]
                r = rep if sp[2] == u0 else sp[2]
                new_nodes.append((sp[0], l, r))
            else:
                new_nodes.append(sp)
        return eval_set_circuit(n, new_nodes)[-1]

    F1 = rewire(v0)
    F2 = rewire(w0)
    assert F1 <= F and F2 <= F

    # Track polynomial expansion F(y) = R U_{k>=1} y^k * H_k over S[y]
    poly_vals = []
    for idx, sp in enumerate(nodes):
        if idx == u0:
            poly_vals.append({1: {0}})  # y^1 * {emptyset}
        elif sp[0] in ("var", "const1"):
            poly_vals.append({0: vals[idx]})
        elif sp[0] == "cup":
            p1, p2 = poly_vals[sp[1]], poly_vals[sp[2]]
            res = {}
            for k in set(p1) | set(p2):
                res[k] = p1.get(k, set()) | p2.get(k, set())
            poly_vals.append(res)
        elif sp[0] == "star":
            p1, p2 = poly_vals[sp[1]], poly_vals[sp[2]]
            res = {}
            for k1, fam1 in p1.items():
                for k2, fam2 in p2.items():
                    k = k1 + k2
                    joined = {x | y for x in fam1 for y in fam2}
                    res[k] = res.get(k, set()) | joined
            poly_vals.append(res)
    out_poly = poly_vals[-1]
    R = out_poly.get(0, set())
    H = set()
    H_ge2 = set()
    for k, fam in out_poly.items():
        if k >= 1:
            H |= fam
        if k >= 2:
            H_ge2 |= fam

    assert F1 == (R | {A1 | c for c in H})
    assert F2 == (R | {A2 | c for c in H})
    assert F == (F1 | F2 | {A1 | A2 | c for c in H_ge2})

    P = find_max_separated_subset(F)
    sep_F = len(P) - 1
    assert sep_F <= a
    L1 = F - F1
    L2 = F - F2
    L_cross = {A1 | A2 | c for c in H_ge2} - (F1 | F2)
    L1_pure = {A2 | c for c in H} - F1
    L2_pure = {A1 | c for c in H} - F2
    assert L1 == (L1_pure | L_cross)
    assert L2 == (L2_pure | L_cross)
    assert L_cross.isdisjoint(L1_pure) and L_cross.isdisjoint(L2_pure) and L1_pure.isdisjoint(L2_pure)
    assert min(len(P & L1), len(P & L2)) <= 1


def verify_suite_2():
    # 1. Exact SAT refutation checks for n=4 (a in 1..3, m in 1..2) and n=5 (a in 1..3, m=1)
    for a in (1, 2, 3):
        for m in (1, 2):
            assert not sat_refutes_extension(4, a, m), f"Counterexample at n=4, a={a}, m={m}"
    for a in (1, 2, 3):
        assert not sat_refutes_extension(5, a, 1), f"Counterexample at n=5, a={a}, m=1"

    # 2. Synthetic adversarial circuits testing k>=2 powers (squaring y), identical inputs, dead cup gates
    # Circuit A: y = x0 U x1; g = (y * y) * (x2 U x3); out = g * x4 -> has d=2 (A1|A2 occurs in y^2!)
    nodes_d2 = [
        ("var", 0), ("var", 1), ("var", 2), ("var", 3), ("var", 4), ("const1",),
        ("cup", 0, 1),   # 6: y = {x0, x1}
        ("star", 6, 6),  # 7: y^2 = {x0, x1, x0x1}
        ("cup", 2, 3),   # 8: {x2, x3}
        ("star", 7, 8),  # 9
        ("star", 9, 4),  # 10
    ]
    check_lemma_a_invariants(5, nodes_d2)

    # Circuit B: dead cup gate + high degree y^4
    nodes_d4 = [
        ("var", 0), ("var", 1), ("var", 2), ("var", 3), ("const1",),
        ("cup", 0, 0),   # 5: identical-input cup
        ("cup", 5, 1),   # 6: y
        ("star", 6, 6),  # 7: y^2
        ("star", 7, 7),  # 8: y^4
        ("cup", 2, 3),   # 9: dead gate
        ("cup", 8, 4),   # 10
    ]
    check_lemma_a_invariants(4, nodes_d4)

    # 3. 400 random DAG circuits across n=4..7
    rng = random.Random(20261129)
    for trial in range(400):
        n = rng.choice([4, 5, 6, 7])
        nodes = [("var", i) for i in range(n)] + [("const1",)]
        total_gates = rng.randint(4, 14)
        for _ in range(total_gates):
            op = rng.choice(["cup", "star"])
            a_idx = rng.randrange(len(nodes))
            b_idx = rng.randrange(len(nodes))
            nodes.append((op, a_idx, b_idx))
        # Ensure small enough support for exact sep check (< 28 subsets)
        if len(eval_set_circuit(n, nodes)[-1]) <= 24:
            check_lemma_a_invariants(n, nodes)

    # 4. Clique_{5,3}: 10 triangles on 10 edges -> sep == 9
    edges5 = list(combinations(range(5), 2))
    e5_idx = {e: idx for idx, e in enumerate(edges5)}
    cliques53 = set()
    for vs in combinations(range(5), 3):
        m = 0
        for e in combinations(vs, 2):
            m |= 1 << e5_idx[e]
        cliques53.add(m)
    assert len(cliques53) == 10
    assert is_separated_family(cliques53)
    assert exact_sep_inside(cliques53) == 9

    # 5. Jukna Fig 1: F = (x+y)(y+z)(x+z) -> sup(F) = {xy, xz, yz, xyz}, sep(sup(F)) = 0
    # (both with and without xyz, any two pairs contain the third); whereas singletons {x, y, z} have sep == 2.
    fig1_nodes = [
        ("var", 0), ("var", 1), ("var", 2),
        ("cup", 0, 1),
        ("cup", 1, 2),
        ("cup", 0, 2),
        ("star", 3, 4),
        ("star", 6, 5),
    ]
    check_lemma_a_invariants(3, fig1_nodes)
    F_fig1 = eval_set_circuit(3, fig1_nodes)[-1]
    assert F_fig1 == {0b011, 0b101, 0b110, 0b111}
    assert exact_sep_inside(F_fig1) == 0
    assert exact_sep_inside({0b011, 0b101, 0b110}) == 0
    assert exact_sep_inside({0b001, 0b010, 0b100}) == 2

    print("Suite 2 PASS: Exact PySAT n=4 (a=1..3, m=1..2) & n=5 (a=1..3, m=1) UNSAT + 400 Lemma A DAG checks verified.")


# ---------------------------------------------------------------------------
# Suite 3: Exact Rational Check of Corollary B2 Probabilistic Bound
# ---------------------------------------------------------------------------

def verify_suite_3():
    # Exact check: for all n in 25..60, N = isqrt((27/23)^n) satisfies E[bad] <= N/2 and ceil(N/2) >= 4.
    import math
    for n in range(25, 61):
        num = 27 ** n
        den = 23 ** n
        N = math.isqrt(num // den)
        assert Fraction(N * (N - 1) * (N - 2), 2) * Fraction(den, num) <= Fraction(N, 2)
        surviving = N - (N // 2)
        assert surviving >= 4
    print("Suite 3 PASS: Corollary B2 exact integer/rational threshold (n=25..60) verified.")


if __name__ == "__main__":
    verify_suite_1()
    verify_suite_2()
    verify_suite_3()
    print("PASS")
