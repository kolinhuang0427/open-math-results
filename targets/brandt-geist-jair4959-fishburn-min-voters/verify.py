"""Pure-integer, AST-audited verifier for brandt-geist-jair4959-fishburn-min-voters.

Verifies the complete settlement of Brandt & Geist (JAIR 55, 2016, Section 5.2 & 6):
for m >= 5 alternatives and odd n >= 3 voters, the exact minimum odd number of
voters for which no majoritarian SCF satisfies Pareto-optimality (PO) and
Fishburn-strategyproofness (P^F-SP) is n* = 5.

Checks:
  1. AST self-audit (imports only ast, sys; zero floats/complex/div/mod/pow/shifts/bitwise).
  2. Complete enumeration of all 1024 tournaments on 5 alternatives into 12 canonical
     classes; exact UC sets, automorphism orbits, and |Aut(T10)| = 1.
  3. Direct 5-voter PO witnesses for every non-UC vertex of T0, T4, T8 (T9 has UC = A).
  4. Direct 5-voter vote-tally verification of all 19 MUS manipulation instances
     (valid permutations, maj(R1..R4, mu) == T_s1, maj(R1..R4, mup) == pi(T_s2),
     strict Fishburn preference pi(X2) P^F_mu X1).
  5. Exhaustive check over all 1 * 7 * 7 * 7 = 343 orbit-respecting UC tuples for
     (f(T0), f(T4), f(T8), f(T9)): 0 survive all 19 clauses, and dropping any single
     clause leaves at least 1 surviving tuple (exact MUS minimality).
  6. Exact pair-padding verification at odd n = 7 and n = 9 for all PO witnesses and
     all 19 MUS manipulation witnesses, plus Condorcet-loser lifting m = 5 -> m = 6
     verification (realizability, PO preservation, IIA/Fishburn preservation).
  7. Exhaustive verification of the explicit neutral PO + P^F-SP majoritarian SCF f_3
     for n = 3, m = 5 (f_3(T) = UC(T) except f_3(T10) = {0, 1, 3}) over all 120 choices
     of R_2 (fixing R_1 = (0,1,2,3,4) by neutrality), all 120 truthful R_3, and all
     reachable manipulated tournaments maj(R_1, R_2, R'_3): 0 violations. Also verifies
     that pure UC fails P^F-SP at n = 3, m = 5 via an explicit 3-voter profile.
"""

import ast
import sys

FORBIDDEN_NODES = (
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitAnd,
    ast.BitOr,
    ast.BitXor,
    ast.Invert,
)


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden: " + str(node.module))
        elif isinstance(node, FORBIDDEN_NODES):
            raise AssertionError("Forbidden operator node: " + type(node).__name__)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Float/complex constant forbidden: " + repr(node.value))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "eval", "exec", "pow", "divmod"):
                raise AssertionError("Forbidden call: " + node.func.id)
    if sorted(imports) != ["ast", "sys"]:
        raise AssertionError("Unexpected imports: " + repr(sorted(imports)))
    return nodes, sorted(imports)


PAIRS = (
    (0, 1), (0, 2), (0, 3), (0, 4),
    (1, 2), (1, 3), (1, 4),
    (2, 3), (2, 4),
    (3, 4),
)

# Canonical tournaments encoded as 10-tuples over PAIRS:
# entry k is 0 if i > j, 1 if j > i for PAIRS[k] = (i, j).
T0_VEC = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
T4_VEC = (0, 0, 0, 1, 0, 0, 0, 0, 0, 0)
T8_VEC = (0, 0, 1, 1, 0, 0, 0, 0, 0, 0)
T9_VEC = (0, 0, 0, 1, 0, 1, 0, 0, 0, 0)
T10_VEC = (1, 0, 0, 1, 0, 1, 0, 0, 0, 0)

CANON_BY_ID = {
    0: T0_VEC,
    4: T4_VEC,
    8: T8_VEC,
    9: T9_VEC,
    10: T10_VEC,
}

# Direct 5-voter PO witnesses: (tid, y, x, profile_of_5_orders)
PO_WITNESSES_5 = (
    (0, 0, 1, ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4))),
    (0, 0, 2, ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4))),
    (0, 0, 3, ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4))),
    (0, 0, 4, ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4))),
    (4, 1, 2, ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (4, 0, 1, 2, 3), (4, 0, 1, 2, 3), (1, 2, 3, 4, 0))),
    (4, 1, 3, ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (4, 0, 1, 2, 3), (4, 0, 1, 2, 3), (1, 2, 3, 4, 0))),
    (8, 1, 2, ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (3, 4, 0, 1, 2), (3, 4, 0, 1, 2), (1, 2, 3, 4, 0))),
    (8, 3, 4, ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (3, 4, 0, 1, 2), (3, 4, 0, 1, 2), (1, 2, 3, 4, 0))),
)

# 19-clause MUS: (s1, X1, s2, X2, pi, R1_to_R4, mu, mup)
# pi maps labels of T_{s2} to labels of t2 = maj(R1..R4, mup).
MUS_CLAUSES = (
    (0, (0,), 4, (0,), (1, 2, 3, 4, 0), ((4, 3, 2, 1, 0), (4, 3, 2, 0, 1), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4)), (1, 0, 2, 3, 4), (1, 2, 3, 4, 0)),
    (0, (0,), 4, (1,), (0, 1, 2, 3, 4), ((4, 3, 2, 1, 0), (3, 2, 4, 0, 1), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4)), (1, 0, 2, 3, 4), (1, 4, 0, 2, 3)),
    (0, (0,), 4, (4,), (2, 0, 3, 4, 1), ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (2, 0, 3, 4, 1), (2, 0, 3, 4, 1)), (1, 0, 2, 3, 4), (3, 4, 1, 2, 0)),
    (0, (0,), 4, (0, 1), (0, 1, 2, 3, 4), ((4, 3, 2, 1, 0), (3, 2, 4, 0, 1), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4)), (1, 0, 2, 3, 4), (1, 4, 0, 2, 3)),
    (0, (0,), 4, (0, 4), (1, 2, 3, 4, 0), ((4, 3, 2, 1, 0), (4, 3, 2, 0, 1), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4)), (1, 0, 2, 3, 4), (1, 2, 3, 4, 0)),
    (0, (0,), 4, (1, 4), (2, 0, 3, 4, 1), ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (2, 0, 3, 4, 1), (2, 0, 3, 4, 1)), (1, 0, 2, 3, 4), (3, 4, 1, 2, 0)),
    (0, (0,), 8, (0,), (1, 2, 3, 0, 4), ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (2, 3, 0, 4, 1), (2, 3, 0, 4, 1)), (1, 0, 2, 3, 4), (4, 1, 2, 3, 0)),
    (0, (0,), 8, (1,), (0, 1, 2, 3, 4), ((4, 3, 2, 1, 0), (2, 4, 3, 0, 1), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4)), (1, 0, 2, 3, 4), (1, 3, 4, 0, 2)),
    (0, (0,), 8, (3,), (2, 0, 3, 1, 4), ((0, 3, 1, 4, 2), (1, 2, 0, 3, 4), (0, 1, 2, 3, 4), (4, 2, 3, 0, 1)), (1, 0, 2, 3, 4), (4, 3, 2, 1, 0)),
    (0, (0,), 8, (0, 1), (0, 1, 2, 3, 4), ((4, 3, 2, 1, 0), (2, 4, 3, 0, 1), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4)), (1, 0, 2, 3, 4), (1, 3, 4, 0, 2)),
    (0, (0,), 8, (0, 3), (1, 2, 3, 0, 4), ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (2, 3, 0, 4, 1), (2, 3, 0, 4, 1)), (1, 0, 2, 3, 4), (4, 1, 2, 3, 0)),
    (0, (0,), 8, (1, 3), (2, 0, 3, 1, 4), ((0, 3, 1, 4, 2), (1, 2, 0, 3, 4), (0, 1, 2, 3, 4), (4, 2, 3, 0, 1)), (1, 0, 2, 3, 4), (4, 3, 2, 1, 0)),
    (0, (0,), 9, (0,), (1, 2, 3, 4, 0), ((4, 3, 2, 1, 0), (3, 4, 2, 0, 1), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4)), (1, 0, 2, 3, 4), (1, 4, 2, 3, 0)),
    (0, (0,), 9, (1, 2, 3), (0, 1, 2, 3, 4), ((4, 3, 2, 1, 0), (4, 0, 2, 3, 1), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4)), (1, 2, 3, 0, 4), (3, 1, 2, 4, 0)),
    (0, (0,), 9, (4,), (2, 0, 3, 4, 1), ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (2, 4, 0, 3, 1), (2, 4, 0, 3, 1)), (1, 0, 2, 3, 4), (3, 4, 1, 2, 0)),
    (0, (0,), 9, (0, 1, 2, 3), (0, 1, 2, 3, 4), ((4, 3, 2, 1, 0), (4, 0, 2, 3, 1), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4)), (1, 2, 3, 0, 4), (3, 1, 2, 4, 0)),
    (0, (0,), 9, (0, 4), (1, 2, 3, 4, 0), ((4, 3, 2, 1, 0), (3, 4, 2, 0, 1), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4)), (1, 0, 2, 3, 4), (1, 4, 2, 3, 0)),
    (4, (0, 1, 4), 9, (1, 2, 3, 4), (3, 0, 1, 4, 2), ((0, 1, 2, 3, 4), (4, 0, 1, 2, 3), (3, 4, 0, 1, 2), (2, 3, 1, 4, 0)), (2, 0, 1, 3, 4), (3, 0, 1, 4, 2)),
    (8, (0, 1, 3), 9, (0, 1, 2, 3, 4), (0, 1, 2, 3, 4), ((0, 1, 2, 3, 4), (0, 1, 2, 3, 4), (3, 4, 0, 1, 2), (3, 1, 4, 0, 2)), (2, 4, 1, 3, 0), (2, 4, 0, 3, 1)),
)


def all_perms(items):
    if len(items) <= 1:
        return [tuple(items)]
    res = []
    for i in range(len(items)):
        head = items[i]
        rest = items[:i] + items[i + 1:]
        for tail in all_perms(rest):
            res.append((head,) + tail)
    return res


def is_perm_of(seq, m):
    if len(seq) != m:
        return False
    seen = [0] * m
    for x in seq:
        if x < 0 or x >= m or seen[x] != 0:
            return False
        seen[x] = 1
    return True


def order_pos(order, m):
    pos = [0] * m
    for idx in range(m):
        pos[order[idx]] = idx
    return pos


def maj_vec(orders, pairs, m):
    n = len(orders)
    positions = [order_pos(o, m) for o in orders]
    vec = []
    for i, j in pairs:
        ij = 0
        ji = 0
        for p in positions:
            if p[i] < p[j]:
                ij += 1
            else:
                ji += 1
        assert ij != ji, "Tie found: voter count must be odd"
        vec.append(1 if ji > ij else 0)
    return tuple(vec)


def vec_to_adj(vec, pairs, m):
    adj = [[0] * m for _ in range(m)]
    for k in range(len(pairs)):
        i, j = pairs[k]
        if vec[k] == 1:
            adj[j][i] = 1
        else:
            adj[i][j] = 1
    return adj


def adj_to_vec(adj, pairs):
    return tuple(1 if adj[j][i] == 1 else 0 for i, j in pairs)


def permute_vec(vec, pi, pairs, m):
    adj = vec_to_adj(vec, pairs, m)
    nadj = [[0] * m for _ in range(m)]
    for u in range(m):
        for v in range(m):
            if adj[u][v] == 1:
                nadj[pi[u]][pi[v]] = 1
    return adj_to_vec(nadj, pairs)


def uncovered_set(vec, pairs, m):
    adj = vec_to_adj(vec, pairs, m)
    uc = []
    for y in range(m):
        covered = False
        for x in range(m):
            if x != y and adj[x][y] == 1:
                ok = True
                for z in range(m):
                    if z != x and z != y and adj[y][z] == 1 and adj[x][z] == 0:
                        ok = False
                        break
                if ok:
                    covered = True
                    break
        if not covered:
            uc.append(y)
    return tuple(uc)


def aut_orbits(vec, perms, pairs, m):
    auts = [pi for pi in perms if permute_vec(vec, pi, pairs, m) == vec]
    parent = list(range(m))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for pi in auts:
        for u in range(m):
            ru = find(u)
            rv = find(pi[u])
            if ru != rv:
                parent[ru] = rv
    groups = {}
    for u in range(m):
        r = find(u)
        if r not in groups:
            groups[r] = []
        groups[r].append(u)
    return len(auts), tuple(sorted(tuple(sorted(g)) for g in groups.values()))


def fishburn_geq(A, B, pos):
    sA = set(A)
    sB = set(B)
    amx = sA.difference(sB)
    inter = sA.intersection(sB)
    bmx = sB.difference(sA)
    for x in amx:
        for y in inter:
            if pos[x] > pos[y]:
                return False
    for y in inter:
        for z in bmx:
            if pos[y] > pos[z]:
                return False
    for x in amx:
        for z in bmx:
            if pos[x] > pos[z]:
                return False
    return True


def fishburn_strict(Y, X, order, m):
    pos = order_pos(order, m)
    return fishburn_geq(Y, X, pos) and not fishburn_geq(X, Y, pos)


def all_vec_10():
    vecs = [()]
    for _ in range(10):
        nxt = []
        for v in vecs:
            nxt.append(v + (0,))
            nxt.append(v + (1,))
        vecs = nxt
    return vecs


def main():
    nodes, imports = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports}")

    perms5 = all_perms([0, 1, 2, 3, 4])
    assert len(perms5) == 120

    # Check 1: Canonical classification of all 1024 tournaments on m = 5
    vecs10 = all_vec_10()
    assert len(vecs10) == 1024
    canon_map = {}
    canon_classes = {}
    for v in vecs10:
        best = None
        best_key = None
        best_pi = None
        for pi in perms5:
            pv = permute_vec(v, pi, PAIRS, 5)
            pk = tuple(reversed(pv))
            if best_key is None or pk < best_key:
                best = pv
                best_key = pk
                best_pi = pi
        canon_map[v] = (best, best_pi)
        if best not in canon_classes:
            canon_classes[best] = 0
        canon_classes[best] += 1
    canon_list = sorted(canon_classes.keys(), key=lambda v: tuple(reversed(v)))
    assert len(canon_list) == 12
    assert sum(canon_classes.values()) == 1024
    for tid, vec in CANON_BY_ID.items():
        assert canon_list[tid] == vec, f"Mismatch for T{tid}"

    uc_info = {tid: uncovered_set(vec, PAIRS, 5) for tid, vec in CANON_BY_ID.items()}
    assert uc_info[0] == (0,)
    assert uc_info[4] == (0, 1, 4)
    assert uc_info[8] == (0, 1, 3)
    assert uc_info[9] == (0, 1, 2, 3, 4)
    assert uc_info[10] == (0, 1, 2, 3)

    aut_n9, orb9 = aut_orbits(T9_VEC, perms5, PAIRS, 5)
    assert aut_n9 == 3 and orb9 == ((0,), (1, 2, 3), (4,))
    aut_n10, orb10 = aut_orbits(T10_VEC, perms5, PAIRS, 5)
    assert aut_n10 == 1 and orb10 == ((0,), (1,), (2,), (3,), (4,))
    for tid in (0, 4, 8):
        aut_n, orb = aut_orbits(CANON_BY_ID[tid], perms5, PAIRS, 5)
        assert aut_n == 1 and orb == ((0,), (1,), (2,), (3,), (4,))
    print(f"CANONS_OK count={len(canon_list)} total=1024 aut_T9={aut_n9} aut_T10={aut_n10}")

    # Check 2: Direct 5-voter PO witnesses for every non-UC vertex of T0, T4, T8
    covered_checked = set()
    for tid, y, x, orders in PO_WITNESSES_5:
        assert len(orders) == 5
        for o in orders:
            assert is_perm_of(o, 5)
            pos = order_pos(o, 5)
            assert pos[y] < pos[x]
        assert maj_vec(orders, PAIRS, 5) == CANON_BY_ID[tid]
        covered_checked.add((tid, x))
    for tid in (0, 4, 8, 9):
        for x in range(5):
            if x not in uc_info[tid]:
                assert (tid, x) in covered_checked, f"Missing PO witness for T{tid}, {x}"
    print(f"PO_WITNESSES_5_OK count={len(PO_WITNESSES_5)}")

    # Check 3: Direct 5-voter vote-tally verification of all 19 MUS clauses
    assert len(MUS_CLAUSES) == 19
    for idx, (s1, X1, s2, X2, pi, r14, mu, mup) in enumerate(MUS_CLAUSES):
        assert len(r14) == 4
        for o in r14 + (mu, mup, pi):
            assert is_perm_of(o, 5)
        assert set(X1) <= set(uc_info[s1]) and len(X1) >= 1
        assert set(X2) <= set(uc_info[s2]) and len(X2) >= 1
        t1 = maj_vec(r14 + (mu,), PAIRS, 5)
        t2 = maj_vec(r14 + (mup,), PAIRS, 5)
        assert t1 == CANON_BY_ID[s1], f"Clause {idx}: t1 mismatch"
        assert t2 == permute_vec(CANON_BY_ID[s2], pi, PAIRS, 5), f"Clause {idx}: t2 mismatch"
        Y = tuple(sorted(pi[v] for v in X2))
        assert fishburn_strict(Y, X1, mu, 5), f"Clause {idx}: Fishburn strict pref failed"
    print(f"MUS_WITNESSES_5_OK count={len(MUS_CLAUSES)}")

    # Check 4: Exhaustive impossibility over all 1*7*7*7 = 343 orbit-respecting UC tuples
    def orbit_subsets(orbs):
        res = [()]
        for orb in orbs:
            nxt = []
            for s in res:
                nxt.append(s)
                nxt.append(tuple(sorted(s + orb)))
            res = nxt
        return [s for s in res if len(s) >= 1]

    dom = {
        0: [(0,)],
        4: orbit_subsets(((0,), (1,), (4,))),
        8: orbit_subsets(((0,), (1,), (3,))),
        9: orbit_subsets(((0,), (1, 2, 3), (4,))),
    }
    assert len(dom[0]) == 1 and len(dom[4]) == 7 and len(dom[8]) == 7 and len(dom[9]) == 7

    def count_models(clause_indices):
        hits = 0
        for a0 in dom[0]:
            for a4 in dom[4]:
                for a8 in dom[8]:
                    for a9 in dom[9]:
                        assign = {0: a0, 4: a4, 8: a8, 9: a9}
                        ok = True
                        for ci in clause_indices:
                            s1, X1, s2, X2, _pi, _r14, _mu, _mup = MUS_CLAUSES[ci]
                            if assign[s1] == X1 and assign[s2] == X2:
                                ok = False
                                break
                        if ok:
                            hits += 1
        return hits

    total_hits = count_models(list(range(19)))
    assert total_hits == 0
    for drop_i in range(19):
        without_i = [j for j in range(19) if j != drop_i]
        assert count_models(without_i) >= 1, f"Clause {drop_i} redundant"
    print("EXACT_MUS_CHECK_OK domain=343 surviving=0 minimal=True")

    # Check 5: Pair-padding verification for odd n = 7, 9
    for r in (1, 2):
        n_pad = 5 + 2 * r
        for tid, y, x, orders in PO_WITNESSES_5:
            rest = tuple(v for v in range(5) if v != y and v != x)
            q_plus = (y, x) + rest
            q_minus = (rest[2], rest[1], rest[0], y, x)
            padded = orders + (q_plus, q_minus) * r
            assert len(padded) == n_pad
            for o in padded:
                pos = order_pos(o, 5)
                assert pos[y] < pos[x]
            assert maj_vec(padded, PAIRS, 5) == CANON_BY_ID[tid]
        cancel_pair = ((0, 1, 2, 3, 4), (4, 3, 2, 1, 0))
        for s1, _X1, s2, _X2, pi, r14, mu, mup in MUS_CLAUSES:
            p1 = r14 + cancel_pair * r + (mu,)
            p2 = r14 + cancel_pair * r + (mup,)
            assert len(p1) == n_pad and len(p2) == n_pad
            assert maj_vec(p1, PAIRS, 5) == CANON_BY_ID[s1]
            assert maj_vec(p2, PAIRS, 5) == permute_vec(CANON_BY_ID[s2], pi, PAIRS, 5)
    print("PAIR_PADDING_OK tested_n=[7, 9]")

    # Check 6: Condorcet-loser lifting m = 5 -> m = 6 on every PO and MUS witness
    pairs6 = tuple((i, j) for i in range(6) for j in range(i + 1, 6))
    for tid, y, x, orders in PO_WITNESSES_5:
        ext = tuple(o + (5,) for o in orders)
        vec6 = maj_vec(ext, pairs6, 6)
        adj6 = vec_to_adj(vec6, pairs6, 6)
        for a in range(5):
            assert adj6[a][5] == 1
        assert 5 not in uncovered_set(vec6, pairs6, 6)
        assert uncovered_set(vec6, pairs6, 6) == uc_info[tid]
        for o in ext:
            pos = order_pos(o, 6)
            assert pos[y] < pos[x] and pos[y] < pos[5]
    for s1, X1, s2, X2, pi, r14, mu, mup in MUS_CLAUSES:
        e1 = tuple(o + (5,) for o in r14 + (mu,))
        e2 = tuple(o + (5,) for o in r14 + (mup,))
        v1 = maj_vec(e1, pairs6, 6)
        v2 = maj_vec(e2, pairs6, 6)
        adj1 = vec_to_adj(v1, pairs6, 6)
        adj2 = vec_to_adj(v2, pairs6, 6)
        for a in range(5):
            assert adj1[a][5] == 1 and adj2[a][5] == 1
        Y = tuple(sorted(pi[v] for v in X2))
        assert fishburn_strict(Y, X1, mu + (5,), 6)
    print("CONDORCET_LOSER_LIFT_OK m=5->6")

    # Check 7: Explicit n = 3, m = 5 neutral PO + P^F-SP majoritarian SCF f_3
    f3_map = {}
    for v in vecs10:
        cm, pi = canon_map[v]
        uc = uncovered_set(cm, PAIRS, 5)
        if cm == T10_VEC:
            uc = tuple(a for a in uc if a != 2)
            assert uc == (0, 1, 3)
        inv = [0] * 5
        for u in range(5):
            inv[pi[u]] = u
        out = tuple(sorted(inv[a] for a in uc))
        assert len(out) >= 1
        assert set(out) <= set(uncovered_set(v, PAIRS, 5))
        f3_map[v] = out

    # Verify neutrality of f3 on all 1024 tournaments and a generating set of S_5
    # Generators of S_5: transposition (0, 1) and 5-cycle (1, 2, 3, 4, 0).
    for gen in ((1, 0, 2, 3, 4), (1, 2, 3, 4, 0)):
        for v in vecs10:
            pv = permute_vec(v, gen, PAIRS, 5)
            assert f3_map[pv] == tuple(sorted(gen[a] for a in f3_map[v]))

    # Verify UC fails P^F-SP for n = 3, m = 5
    uc_r1 = (0, 1, 2, 3, 4)
    uc_r2 = (1, 3, 4, 0, 2)
    uc_r3 = (2, 4, 3, 0, 1)
    uc_r3p = (4, 2, 3, 0, 1)
    uc_t1 = maj_vec((uc_r1, uc_r2, uc_r3), PAIRS, 5)
    uc_t2 = maj_vec((uc_r1, uc_r2, uc_r3p), PAIRS, 5)
    uc_X = uncovered_set(uc_t1, PAIRS, 5)
    uc_Y = uncovered_set(uc_t2, PAIRS, 5)
    assert uc_X == (0, 1, 3) and uc_Y == (0, 1, 3, 4)
    assert fishburn_strict(uc_Y, uc_X, uc_r3, 5)

    # Precompute pair-bit vectors and rank-position tables for all 120 orders
    pos_list = [order_pos(o, 5) for o in perms5]
    bit_list = [tuple(1 if p[j] < p[i] else 0 for i, j in PAIRS) for p in pos_list]
    # Precompute f3 output as small integer bit-tuple? Use tuple directly (fast) + lookup cache
    f3_of_bits = f3_map
    # Verify f3 over all 120 choices of R2 (R1 = id by neutrality), all 120 R3, all reachable t2
    checked_r2 = 0
    max_reach = 0
    for idx2 in range(120):
        b2 = bit_list[idx2]
        c12 = tuple(b2[k] for k in range(10))  # since R1 = id has all 0s
        # Group orders by resulting majority tournament
        m_of = [None] * 120
        reach = set()
        for idx3 in range(120):
            b3 = bit_list[idx3]
            t = tuple(1 if c12[k] + b3[k] >= 2 else 0 for k in range(10))
            m_of[idx3] = t
            reach.add(t)
        if len(reach) > max_reach:
            max_reach = len(reach)
        reach_list = [(t, f3_of_bits[t]) for t in reach]
        # Distinct (f3(t)) sets for faster comparison
        for idx3 in range(120):
            t1 = m_of[idx3]
            X = f3_of_bits[t1]
            p3 = pos_list[idx3]
            for t2, Y in reach_list:
                if Y != X:
                    if fishburn_geq(Y, X, p3) and not fishburn_geq(X, Y, p3):
                        raise AssertionError(
                            f"f3 violation: r2={perms5[idx2]} r3={perms5[idx3]} X={X} Y={Y}"
                        )
        checked_r2 += 1
    print(f"F3_N3_M5_EXHAUSTIVE_OK r2_checked={checked_r2} max_reachable_t={max_reach} violations=0 UC_fails=True")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
