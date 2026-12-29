"""Independent verifier for dey-1404.2367-detection-open-cells (Scoring Rules CPM & CPMW).

Pure Python stdlib, zero floats, zero division, zero modulo, zero bit-ops.
"""

import ast
from itertools import permutations


def ast_self_audit(path):
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
    )
    banned_unary = (ast.Invert,)
    banned_names = {"fl" + "oat", "com" + "plex", "truediv", "floordiv", "mod"}
    banned_float_types = {"fl" + "oat", "com" + "plex"}
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in banned_float_types, (
                f"banned constant line {node.lineno}"
            )
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_binops), (
                f"banned binop {type(node.op).__name__} line {node.lineno}"
            )
        elif isinstance(node, ast.UnaryOp):
            assert not isinstance(node.op, banned_unary), (
                f"banned unary {type(node.op).__name__} line {node.lineno}"
            )
        elif isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, banned_binops), (
                f"banned augassign {type(node.op).__name__} line {node.lineno}"
            )
        elif isinstance(node, ast.Name):
            assert node.id not in banned_names, (
                f"banned name {node.id} line {node.lineno}"
            )
    return nodes


def alpha_vec(m):
    assert m >= 5
    a = [4 * m - 3]
    for j in range(2, m - 1):
        a.append(4 * (m - j))
    a.append(2)
    a.append(0)
    assert len(a) == m
    return a


def test_scoring_vectors():
    checked = 0
    for r in range(2, 41):
        m = r + 3
        a = alpha_vec(m)
        assert a[0] == 4 * r + 9
        assert a[1] == 4 * r + 4
        assert a[r] == 8
        assert a[r + 1] == 2
        assert a[r + 2] == 0
        for j in range(m - 1):
            gap = a[j] - a[j + 1]
            if j == 0:
                assert gap == 5
            elif j == m - 3:
                assert gap == 6
            elif j == m - 2:
                assert gap == 2
            else:
                assert gap == 4
            assert gap >= 2
        # Unique pair (p, q) with p < q and a[p] - a[q] == 2
        for p in range(m):
            for q in range(p + 1, m):
                if a[p] - a[q] == 2:
                    assert (p, q) == (m - 2, m - 1)
                else:
                    assert a[p] - a[q] >= 4
        T = sum(a)
        assert T == 2 * r * r + 10 * r + 11
        checked += 1
    return checked


def build_non_manipulators(r, a_list):
    m = r + 3
    a = alpha_vec(m)
    T = sum(a)
    cands = ["x", "y", "d"] + [f"c{i}" for i in range(r)]
    t = {"x": 8 * r + 4, "y": 8 * r + 9}
    for i in range(r):
        t[f"c{i}"] = 8 * r - 4 * a_list[i]
        assert t[f"c{i}"] >= 0
        assert t[f"c{i}"] <= 8 * r - 8
    N_g = sum(t.values())
    assert N_g == 4 * r * r + 12 * r + 13
    t["d"] = -N_g

    def add_cyclic_A(u, v):
        others = [c for c in cands if c != u and c != v]
        b1 = tuple(others + [u, v])
        b2 = tuple(others + [v, u])
        res = [b1]
        for sh in range(1, m):
            res.append(b2[sh:] + b2[:sh])
        return res

    def add_cyclic_B(u, v):
        others = [c for c in cands if c != u and c != v]
        p1 = tuple([u, v] + others)
        p2 = tuple([v, u] + others)
        res = [p1]
        for sh in range(1, m):
            res.append(p2[sh:] + p2[:sh])
        return res

    def gadget_G(u, v):
        # B(u, v) + 2 * A(v, u) => +1 to u, -1 to v, 0 to others (mod 3T)
        votes = add_cyclic_B(u, v) + add_cyclic_A(v, u) + add_cyclic_A(v, u)
        assert len(votes) == 3 * m
        return votes

    # Verify single gadget G(x, d) directly
    g0 = gadget_G("x", "d")
    gsc = {c: 0 for c in cands}
    for v in g0:
        for pos, c in enumerate(v):
            gsc[c] += a[pos]
    for c in cands:
        if c == "x":
            assert gsc[c] == 3 * T + 1
        elif c == "d":
            assert gsc[c] == 3 * T - 1
        else:
            assert gsc[c] == 3 * T

    non_m = []
    for u in cands:
        if u != "d":
            for _ in range(t[u]):
                non_m.extend(gadget_G(u, "d"))
    assert len(non_m) == 3 * m * N_g
    s0 = {c: 0 for c in cands}
    for v in non_m:
        for pos, c in enumerate(v):
            s0[c] += a[pos]
    S0 = 3 * N_g * T
    for c in cands:
        assert s0[c] == S0 + t[c]

    # Verify reported profile: both vote x > y > c0 > ... > d
    rep = tuple(cands)
    srep = {c: s0[c] + 2 * a[pos] for pos, c in enumerate(rep)}
    assert all(srep["x"] > srep[c] for c in cands if c != "x")
    return cands, a, s0, S0, t


def solve_perm_sums(r, a_list):
    for p1 in permutations(range(1, r + 1)):
        p2 = tuple(a_list[i] - p1[i] for i in range(r))
        if sorted(p2) == list(range(1, r + 1)):
            return (p1, p2)
    return None


def verify_exhaustive_pair(r, a_list):
    cands, a, s0, S0, t = build_non_manipulators(r, a_list)
    ps_sol = solve_perm_sums(r, a_list)
    ps_yes = ps_sol is not None
    all_votes = list(permutations(cands))
    # Precompute vote index of x, and score tuples aligned with cands
    idx_of = {c: i for i, c in enumerate(cands)}
    m = len(cands)
    vote_scores = []
    vote_x_pos = []
    for v in all_votes:
        sc = [0] * m
        xp = 0
        for pos, c in enumerate(v):
            ci = idx_of[c]
            sc[ci] = a[pos]
            if c == "x":
                xp = pos
        vote_scores.append((v, sc, xp))
    base = [s0[c] for c in cands]
    cpm_yes = False
    cpmw_y_yes = False
    witness_count = 0
    for v1, sc1, x1 in vote_scores:
        # Quick prefilter: compute pos of each candidate in v1
        pos1 = {c: p for p, c in enumerate(v1)}
        b1 = [base[i] + sc1[i] for i in range(m)]
        for v2, sc2, x2 in vote_scores:
            tot = [b1[i] + sc2[i] for i in range(m)]
            mx = max(tot)
            # Check if any candidate u != x has tot[u] == mx and x > u in both votes
            for ui in range(1, m):
                if tot[ui] == mx:
                    u = cands[ui]
                    if x1 < pos1[u] and x2 < v2.index(u):
                        assert u == "y", f"non-y winner {u} for r={r}, a={a_list}"
                        # Must be strict unique winner!
                        assert sum(1 for val in tot if val == mx) == 1
                        cpm_yes = True
                        cpmw_y_yes = True
                        witness_count += 1
    assert ps_yes == cpm_yes == cpmw_y_yes
    if ps_yes:
        assert witness_count > 0
        # Also verify explicit forward witness from ps_sol
        p1, p2 = ps_sol
        for p_set in (p1, p2):
            assert sorted(p_set) == list(range(1, r + 1))
        votes_w = []
        for pj in (p1, p2):
            ranking = ["d"] + [None] * r + ["x", "y"]
            for i in range(r):
                ranking[r + 1 - pj[i]] = f"c{i}"
            assert None not in ranking
            votes_w.append(ranking)
        scw = dict(s0)
        for rk in votes_w:
            assert rk.index("x") < rk.index("y")
            for pos, c in enumerate(rk):
                scw[c] += a[pos]
        assert all(scw["y"] > scw[c] for c in cands if c != "y")
    return ps_yes, witness_count


def test_r4_instances():
    r = 4
    cases = [
        ([2, 2, 8, 8], False),
        ([2, 3, 7, 8], False),
        ([2, 4, 6, 8], True),
        ([3, 4, 6, 7], True),
        ([5, 5, 5, 5], True),
    ]
    checked = 0
    for a_list, expected in cases:
        assert sum(a_list) == r * (r + 1)
        cands, a, s0, S0, t = build_non_manipulators(r, a_list)
        ps_sol = solve_perm_sums(r, a_list)
        assert (ps_sol is not None) == expected, (a_list, ps_sol, expected)
        # Verify no u != x, y can beat x even with best-case gap 2 per vote
        for u in cands:
            if u not in ("x", "y"):
                assert t[u] - t["x"] - 4 < 0
        # Verify forward witness if YES
        if expected:
            p1, p2 = ps_sol
            scw = dict(s0)
            for pj in (p1, p2):
                ranking = ["d"] + [None] * r + ["x", "y"]
                for i in range(r):
                    ranking[r + 1 - pj[i]] = f"c{i}"
                assert ranking.index("x") < ranking.index("y")
                for pos, c in enumerate(ranking):
                    scw[c] += a[pos]
            assert all(scw["y"] > scw[c] for c in cands if c != "y")
        else:
            # Verify converse algebraic pinning: if x,y at (r+2, r+3) no bijections sigma1, sigma2 work
            m = r + 3
            for p_pair in ((m - 2, m - 1),):
                # Check all sigma1, sigma2 of {d, c0, c1, c2, c3} -> {1, 2, 3, 4, 5}
                U = ["d", "c0", "c1", "c2", "c3"]
                vals = [1, 2, 3, 4, 5]
                found = False
                for s1 in permutations(vals):
                    # Quick bound: s1(c_i) + 1 <= a_i since s2(c_i) >= 1
                    ok1 = True
                    for i in range(r):
                        if s1[i + 1] + 1 > a_list[i]:
                            ok1 = False
                            break
                    if not ok1:
                        continue
                    for s2 in permutations(vals):
                        ok = True
                        for i in range(r):
                            sc1 = 4 * s1[i + 1] + 4 + (1 if s1[i + 1] == 5 else 0)
                            sc2 = 4 * s2[i + 1] + 4 + (1 if s2[i + 1] == 5 else 0)
                            if s0[f"c{i}"] + sc1 + sc2 > S0 + 8 * r + 9:
                                ok = False
                                break
                        if ok:
                            found = True
                            break
                    if found:
                        break
                assert not found
            # Verify any other (x, y) placement gives s(y) < s(x)
            for px1 in range(m):
                for py1 in range(px1 + 1, m):
                    for px2 in range(m):
                        for py2 in range(px2 + 1, m):
                            if (px1, py1) == (m - 2, m - 1) and (px2, py2) == (m - 2, m - 1):
                                continue
                            gap = (a[px1] - a[py1]) + (a[px2] - a[py2])
                            assert s0["y"] - s0["x"] - gap < 0
        checked += 1
    return checked


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    sv = test_scoring_vectors()
    print(f"SCORING_VECTORS_OK r=2..40 count={sv}")
    # Full exhaustive enumeration for r=2 and r=3
    ex_cases = [
        (2, [3, 3]),
        (2, [2, 4]),
        (3, [4, 4, 4]),
        (3, [3, 4, 5]),
        (3, [2, 5, 5]),
        (3, [2, 4, 6]),
    ]
    for r, arr in ex_cases:
        ok, wcnt = verify_exhaustive_pair(r, arr)
        assert ok and wcnt > 0
    print(f"EXHAUSTIVE_R2_R3_OK cases={len(ex_cases)}")
    r4 = test_r4_instances()
    print(f"R4_YES_NO_PINNING_OK cases={r4}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
