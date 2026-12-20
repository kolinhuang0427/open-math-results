"""Exact integer verification for PLS-completeness of 4-IS (arXiv:1509.05322v1).

Pure Python stdlib, zero floats, zero division (ast.Div), zero random/math.
Run: .venv/bin/python -B -W error -u verify.py
"""

import ast
import pathlib


def is_stable_node(node, pos, adj, allowed_coalitions):
    """Return True iff node has no 4-IS-feasible strictly improving move."""
    cur = pos[node]
    cur_u = 0
    for nb, wt in adj[node].items():
        if pos[nb] == cur:
            cur_u += wt
    for target in allowed_coalitions:
        if target == cur:
            continue
        target_u = 0
        blocked = False
        for nb, wt in adj[node].items():
            if pos[nb] == target:
                if wt < 0:
                    blocked = True
                    break
                target_u += wt
        if not blocked and target_u > cur_u:
            return False
    return True


def add_edge(adj, u, v, wt):
    assert u != v, f"self-loop on {u}"
    assert wt != 0, f"zero-weight edge {u}-{v}"
    assert v not in adj[u], f"duplicate edge {u}-{v}"
    adj[u][v] = wt
    adj[v][u] = wt


def suite1_detectors():
    """Exhaustively check (d, e_g, f_g) and (d', e'_g, f'_g) across all 4^5 states each."""
    w = 100
    M = 10000 * (2 * w + 1000 * w)
    R = 100 * (2 * M + 1000 * w)
    for label, s_main, s_other, n_ap, n_d, n_e, n_f in [
        ("left", 2, 3, "ap", "d", "eg", "fg"),
        ("right", 3, 2, "bp", "dp", "egp", "fgp"),
    ]:
        nodes = ["s0", "s1", "s2", "s3", "c", n_ap, n_d, n_e, n_f]
        adj = {u: {} for u in nodes}
        for s_coal, s_name in [(0, "s0"), (1, "s1")]:
            add_edge(adj, n_d, s_name, R + 50 * w)
        add_edge(adj, n_d, f"s{s_main}", R + 65 * w)
        add_edge(adj, n_e, "s1", R + 10 * w)
        add_edge(adj, n_e, f"s{s_main}", R + 8 * w)
        add_edge(adj, n_f, "s0", R + 10 * w)
        add_edge(adj, n_f, f"s{s_main}", R + 8 * w)
        add_edge(adj, "c", n_d, 100 * w)
        add_edge(adj, n_d, n_e, 10 * w)
        add_edge(adj, n_d, n_f, 10 * w)
        add_edge(adj, n_ap, n_e, w)
        add_edge(adj, n_ap, n_f, w)
        checked = 0
        for c in range(4):
            for ap in range(4):
                for d in range(4):
                    for eg in range(4):
                        for fg in range(4):
                            pos = {"s0": 0, "s1": 1, "s2": 2, "s3": 3, "c": c, n_ap: ap, n_d: d, n_e: eg, n_f: fg}
                            st = (
                                is_stable_node(n_d, pos, adj, (0, 1, 2, 3))
                                and is_stable_node(n_e, pos, adj, (0, 1, 2, 3))
                                and is_stable_node(n_f, pos, adj, (0, 1, 2, 3))
                            )
                            checked += 1
                            if st:
                                expected = (s_main, s_main, s_main) if c in (2, 3) else (c, 1, 0)
                                assert (d, eg, fg) == expected, f"Suite1 {label} fail: c={c} ap={ap} got {(d,eg,fg)} exp {expected}"
        assert checked == 1024
    print("Suite 1 PASS: detector subsystems (left & right, 2048/2048 states exact)")


def suite2_full_gadget():
    """Exhaustively check (a', b', c) over all imp, (a,b) in {0,1}^2, (a',b',c) in {0,1,2,3}^3."""
    w = 100
    M = 10000 * (2 * w + 1000 * w)
    R = 100 * (2 * M + 1000 * w)
    checked = 0
    stable_count = 0
    for ia in (0, 1):
        for ib in (0, 1):
            for a in (0, 1):
                for b in (0, 1):
                    # Build exact gadget graph including bias outputs qa1, qa2, qb1, qb2, qc
                    nodes = ["s0", "s1", "s2", "s3", "a", "b", "ap", "bp", "c", "d", "eg", "fg", "dp", "egp", "fgp", "qa1", "qa2", "qb1", "qb2", "qc"]
                    adj = {u: {} for u in nodes}
                    # Supernode restrictions for ap, bp, c
                    for j in (0, 1, 2):
                        add_edge(adj, "ap", f"s{j}", R)
                    for j in (0, 1, 3):
                        add_edge(adj, "bp", f"s{j}", R)
                    for j in (2, 3):
                        add_edge(adj, "c", f"s{j}", R)
                    # Veto edges
                    for u, v in [("a", "ap"), ("b", "bp"), ("c", "ap"), ("c", "bp")]:
                        add_edge(adj, u, v, -M)
                    # Payoff-mirroring & balancing edges
                    add_edge(adj, "a", "bp", 2 * w)
                    add_edge(adj, "b", "ap", 2 * w)
                    add_edge(adj, "ap", "bp", 2 * w)
                    add_edge(adj, "ap", "eg", w)
                    add_edge(adj, "ap", "fg", w)
                    add_edge(adj, "bp", "egp", w)
                    add_edge(adj, "bp", "fgp", w)
                    # Anti-trap edge
                    add_edge(adj, "c", "a", 1000 * w)
                    # Detector edges to c
                    add_edge(adj, "c", "d", 100 * w)
                    add_edge(adj, "c", "dp", 100 * w)
                    # Bias edges (weight eps=1)
                    add_edge(adj, "ap", "qa1", 1)
                    add_edge(adj, "ap", "qa2", 1)
                    add_edge(adj, "bp", "qb1", 1)
                    add_edge(adj, "bp", "qb2", 1)
                    add_edge(adj, "c", "qc", 1)

                    qa1 = 2 if ia == 1 else 0
                    qa2 = 2 if ia == 1 else 1
                    qb1 = 3 if ib == 1 else 0
                    qb2 = 3 if ib == 1 else 1
                    qc = 3 if ia == 1 else 2

                    found_here = 0
                    for ap in range(4):
                        for bp in range(4):
                            for c in range(4):
                                d, eg, fg = (2, 2, 2) if c in (2, 3) else (c, 1, 0)
                                dp, egp, fgp = (3, 3, 3) if c in (2, 3) else (c, 1, 0)
                                pos = {
                                    "s0": 0, "s1": 1, "s2": 2, "s3": 3,
                                    "a": a, "b": b, "ap": ap, "bp": bp, "c": c,
                                    "d": d, "eg": eg, "fg": fg,
                                    "dp": dp, "egp": egp, "fgp": fgp,
                                    "qa1": qa1, "qa2": qa2, "qb1": qb1, "qb2": qb2, "qc": qc,
                                }
                                st = (
                                    is_stable_node("ap", pos, adj, (0, 1, 2, 3))
                                    and is_stable_node("bp", pos, adj, (0, 1, 2, 3))
                                    and is_stable_node("c", pos, adj, (0, 1, 2, 3))
                                )
                                checked += 1
                                if st:
                                    found_here += 1
                                    stable_count += 1
                                    assert c in (2, 3), f"c forbidden: {(ia,ib,a,b,ap,bp,c)}"
                                    assert ap in (0, 1, 2), f"ap forbidden: {(ia,ib,a,b,ap,bp,c)}"
                                    assert bp in (0, 1, 3), f"bp forbidden: {(ia,ib,a,b,ap,bp,c)}"
                                    assert ap != a and ap != c and bp != b and bp != c, f"collision: {(ia,ib,a,b,ap,bp,c)}"
                                    alock = (ap == 1 - a)
                                    block = (bp == 1 - b)
                                    if (ia, ib) == (0, 0):
                                        assert alock and block, f"fail 00: {(a,b,ap,bp,c)}"
                                    elif (ia, ib) == (1, 0):
                                        assert (not alock) and ap == 2 and block, f"fail 10: {(a,b,ap,bp,c)}"
                                    elif (ia, ib) == (0, 1):
                                        assert alock and (not block) and bp == 3, f"fail 01: {(a,b,ap,bp,c)}"
                                    else:
                                        assert (alock != block), f"fail 11: {(a,b,ap,bp,c)}"
                                        assert (ap == 2 if not alock else bp == 3), f"fail 11 unlocked: {(a,b,ap,bp,c)}"
                    assert found_here >= 1, f"no stable state for {(ia,ib,a,b)}"
    assert checked == 1024
    print(f"Suite 2 PASS: 9-node 4-IS gadget ({checked}/{checked} states checked, {stable_count} stable, 0 bad)")


def suite3_logic_network():
    """Exhaustively check Lemma 1 (base NOR gate) and Lemma 2 (all 5 domain shifters)."""
    R = 1000000
    # 1. Base NOR gate at level l=1 (sigma_1=27) and l=2 (sigma_2=2187)
    nor_checked = 0
    for ell in (1, 2):
        sig = 3 ** (4 * ell - 1)
        ext_cap = 27 if ell == 1 else 2 * sig
        # Test external load on y concentrated at coalition 0 or at coalition 1
        for ext_pos in (0, 1):
            nodes = ["s0", "s1", "s2", "s3", "u", "v", "w", "x", "y", "ext"]
            adj = {n: {} for n in nodes}
            for j in (1, 2):
                add_edge(adj, "w", f"s{j}", R + (27 * sig if j == 2 else 0))
            for j in (0, 2):
                add_edge(adj, "x", f"s{j}", R + (9 * sig if j == 0 else 0))
            for j in (0, 1):
                add_edge(adj, "y", f"s{j}", R + (3 * sig if j == 1 else 0))
            add_edge(adj, "u", "w", 81 * sig)
            add_edge(adj, "v", "w", 81 * sig)
            add_edge(adj, "w", "x", 27 * sig)
            add_edge(adj, "x", "y", 9 * sig)
            add_edge(adj, "y", "ext", ext_cap)
            for u in (0, 1):
                for v in (0, 1):
                    found = 0
                    for w in range(4):
                        for x in range(4):
                            for y in range(4):
                                pos = {"s0": 0, "s1": 1, "s2": 2, "s3": 3, "u": u, "v": v, "w": w, "x": x, "y": y, "ext": ext_pos}
                                st = (
                                    is_stable_node("w", pos, adj, (0, 1, 2, 3))
                                    and is_stable_node("x", pos, adj, (0, 1, 2, 3))
                                    and is_stable_node("y", pos, adj, (0, 1, 2, 3))
                                )
                                nor_checked += 1
                                if st:
                                    found += 1
                                    exp = 1 if (u == 0 and v == 0) else 0
                                    assert (w in (1, 2) and x in (0, 2) and y == exp), f"NOR fail l={ell} {(u,v,ext_pos,w,x,y)}"
                    assert found >= 1
    # 2. Check NOT gate (single input u=v with weight 81*sig)
    for ell in (1, 2):
        sig = 3 ** (4 * ell - 1)
        ext_cap = 27 if ell == 1 else 2 * sig
        for ext_pos in (0, 1):
            nodes = ["s0", "s1", "s2", "s3", "u", "w", "x", "y", "ext"]
            adj = {n: {} for n in nodes}
            for j in (1, 2):
                add_edge(adj, "w", f"s{j}", R + (27 * sig if j == 2 else 0))
            for j in (0, 2):
                add_edge(adj, "x", f"s{j}", R + (9 * sig if j == 0 else 0))
            for j in (0, 1):
                add_edge(adj, "y", f"s{j}", R + (3 * sig if j == 1 else 0))
            add_edge(adj, "u", "w", 81 * sig)
            add_edge(adj, "w", "x", 27 * sig)
            add_edge(adj, "x", "y", 9 * sig)
            add_edge(adj, "y", "ext", ext_cap)
            for u in (0, 1):
                found = 0
                for w in range(4):
                    for x in range(4):
                        for y in range(4):
                            pos = {"s0": 0, "s1": 1, "s2": 2, "s3": 3, "u": u, "w": w, "x": x, "y": y, "ext": ext_pos}
                            if (
                                is_stable_node("w", pos, adj, (0, 1, 2, 3))
                                and is_stable_node("x", pos, adj, (0, 1, 2, 3))
                                and is_stable_node("y", pos, adj, (0, 1, 2, 3))
                            ):
                                found += 1
                                assert y == 1 - u
                assert found >= 1
    # 3. Domain shifters for all 5 pairs: (0,2), (0,3) [1-node] and (1,2), (1,3), (2,3) [2-node]
    sh_checked = 0
    for y0, y1 in ((0, 2), (0, 3)):
        for ext_pos in (0, 1, 2, 3):
            nodes = ["s0", "s1", "s2", "s3", "y", "q", "ext"]
            adj = {n: {} for n in nodes}
            add_edge(adj, "q", "s0", R)
            add_edge(adj, "q", f"s{y1}", R + 9)
            add_edge(adj, "y", "q", 27)
            add_edge(adj, "q", "ext", 1)
            for y in (0, 1):
                found = 0
                for q in range(4):
                    pos = {"s0": 0, "s1": 1, "s2": 2, "s3": 3, "y": y, "q": q, "ext": ext_pos}
                    sh_checked += 1
                    if is_stable_node("q", pos, adj, (0, 1, 2, 3)):
                        found += 1
                        assert q == (y1 if y == 1 else y0), f"1-shifter fail {(y0,y1,y,q,ext_pos)}"
                assert found == 1
    for y0, y1 in ((1, 2), (1, 3), (2, 3)):
        for ext_pos in (0, 1, 2, 3):
            nodes = ["s0", "s1", "s2", "s3", "y", "p", "q", "ext"]
            adj = {n: {} for n in nodes}
            add_edge(adj, "p", "s0", R)
            add_edge(adj, "p", f"s{y1}", R + 9)
            add_edge(adj, "q", f"s{y0}", R + 3)
            add_edge(adj, "q", f"s{y1}", R)
            add_edge(adj, "y", "p", 27)
            add_edge(adj, "p", "q", 9)
            add_edge(adj, "q", "ext", 1)
            for y in (0, 1):
                found = 0
                for p in range(4):
                    for q in range(4):
                        pos = {"s0": 0, "s1": 1, "s2": 2, "s3": 3, "y": y, "p": p, "q": q, "ext": ext_pos}
                        sh_checked += 1
                        if is_stable_node("p", pos, adj, (0, 1, 2, 3)) and is_stable_node("q", pos, adj, (0, 1, 2, 3)):
                            found += 1
                            assert q == (y1 if y == 1 else y0), f"2-shifter fail {(y0,y1,y,p,q,ext_pos)}"
                assert found == 1
    print(f"Suite 3 PASS: NOR/NOT gates ({nor_checked} states) + all 5 domain shifters ({sh_checked} states)")


def suite4_end_to_end_oep():
    """Compile a concrete non-indifferent OneEnemyPartyAffiliation* instance to 4-IS and test adversarial starts."""
    # Instance G0 on {a, b, r}:
    #   neg edge: (a, b) = -5
    #   pos edges: (a, r) = +2, (b, r) = +4
    # Check non-indifference for ALL 8 partitions in {0,1}^3:
    #   - a sees r (2) and b (-5): sums are {2, -5, -3, 0}... wait: a=0, b=1, r=0 gives 2 vs -5;
    #     if r=0, b=1: a's utility at 0 is +2, at 1 is -5 (diff 7 != 0).
    #     If r=0, b=0: a's utility at 0 is -3, at 1 is 0 (diff 3 != 0).
    #   - b sees r (4) and a (-5): diff in {9, 1} (never 0!).
    #   - r sees a (2) and b (4): diff in {6, 2} (never 0!).
    # Each node has <= 1 negative edge!
    # Local optima of G0:
    #   - (a=0, b=1, r=1): a gets -5 vs +2 -> a wants 1! (NOT stable)
    #   - (a=1, b=0, r=0): a gets -5 vs +2 -> NOT stable
    #   - (a=0, b=1, r=0): a: 2 > -5, b: 0 > -1, r: 2 < 4 -> r wants 1! (NOT stable)
    #   - (a=1, b=1, r=1): a: -3 < 0 -> a wants 0! (NOT stable)
    #   - (a=0, b=1, r=1) -> a wants 1 -> (a=1, b=1, r=1) -> a wants 0. Wait: b: -1 < 0 -> b wants 0!
    #     Check (a=0, b=1, r=0): no, r wants 1. Check (a=0, b=0, r=0): a=-3<0, b=-1<0, r=6>0.
    #     Check (a=1, b=0, r=0): a=-5<2, b=4>-5, r=4>2.
    #     Wait: if a=0, b=1, r=1: a gets -5 at 1, +2 at 0! (So a stays at 0!)
    #     Check b at 1 (with a=0, r=1): b gets +4 at 1, -5 at 0! (b stays at 1!)
    #     Check r at 1 (with a=0, b=1): r gets +4 at 1, +2 at 0! (r stays at 1!)
    #   So {(0, 1, 1), (1, 0, 0)} are the EXACT local optima of G0!
    # Check imp_a(a, b, r) and imp_b(a, b, r) directly as exact layered NOR circuits!
    #   imp_a = 1 iff (a == b == r) or (a == b and a != r?):
    #     u_a(a) = 2[a==r] - 5[a==b],  u_a(1-a) = 2[a!=r] - 5[a!=b].
    #     u_a(1-a) > u_a(a) <=> 2(1-2[a==r]) - 5(1-2[a==b]) > 0 <=> 10[a==b] - 4[a==r] - 3 > 0 <=> a == b!
    #   imp_b:
    #     u_b(1-b) > u_b(b) <=> 10[a==b] - 8[b==r] - 1 > 0 <=> (a == b and b != r)!
    # Exact layered fan-in-2 NOR circuit (depth L=2):
    #   Level 2 (compute eq(a,b) and neq(b,r) — note eq(x,y) = NOR(NOR(x,y), x?); wait use 2 levels):
    #     Even simpler, express as 2-level NOR using explicit truth table:
    #       Let na = NOR(a, a), nb = NOR(b, b), nr = NOR(r, r) [level 3]
    #       ab1 = NOR(a, b) (=1 iff 0,0), ab2 = NOR(na, nb) (=1 iff 1,1) [level 2]
    #       n_imp_a = NOR(ab1, ab2) (=1 iff a!=b) -> imp_a = NOR(n_imp_a, n_imp_a) [level 1 -> wait 4 levels!]
    #     Just use level 3: g_ab0 = NOR(a, b) [1 iff a=0,b=0], g_ab1 = NOR(na, nb) [1 iff a=1,b=1],
    #     Actually evaluate directly via our Lemma 1 & 2 NOR circuit with L=4!
    # Verify truth tables first:
    def imp_a_fn(a, b, r):
        ua = 2 * (1 if a == r else 0) - 5 * (1 if a == b else 0)
        ua_flip = 2 * (1 if a != r else 0) - 5 * (1 if a != b else 0)
        assert ua != ua_flip
        return 1 if ua_flip > ua else 0

    def imp_b_fn(a, b, r):
        ub = 6 * (1 if b == r else 0) - 5 * (1 if a == b else 0)
        ub_flip = 6 * (1 if b != r else 0) - 5 * (1 if a != b else 0)
        assert ub != ub_flip
        return 1 if ub_flip > ub else 0

    for a in (0, 1):
        for b in (0, 1):
            for r in (0, 1):
                assert imp_a_fn(a, b, r) == (1 if a == b else 0)
                assert imp_b_fn(a, b, r) == (1 if b != r else 0)

    # Build strict fan-out-<=1 (V0) / fan-out-<=2 (internal gates) NOR DAG with topological leveling!
    dag_gates = []  # list of (name, u_name, v_name)

    def add_gate(name, u, v):
        dag_gates.append((name, u, v))
        return name

    # Binary NOT-copy trees so each input in V0 has fan-out == 1 and every internal gate has fan-out <= 2
    na = add_gate("na", "a", "a")
    a_c1 = add_gate("a_c1", na, na)
    nb_1 = add_gate("nb_1", "b", "b")
    b_1 = add_gate("b_1", nb_1, nb_1)
    nb_a = add_gate("nb_a", b_1, b_1)
    b_2 = add_gate("b_2", nb_1, nb_1)
    nb_b = add_gate("nb_b", b_2, b_2)
    nr = add_gate("nr", "r", "r")
    r_c1 = add_gate("r_c1", nr, nr)
    # Compute ab0 = (a=0,b=0), ab1 = (a=1,b=1), br0 = (b=0,r=1), br1 = (b=1,r=0)
    ab0 = add_gate("ab0", a_c1, b_1)
    ab1 = add_gate("ab1", na, nb_a)
    br0 = add_gate("br0", b_2, nr)
    br1 = add_gate("br1", nb_b, r_c1)
    # n_ia = NOR(ab0, ab1) [1 iff a!=b], b_eq_r = NOR(br0, br1) [1 iff b==r]
    n_ia = add_gate("n_ia", ab0, ab1)
    b_eq_r = add_gate("b_eq_r", br0, br1)
    # Expand fan-out of n_ia (3 outputs needed) via 2-gate copy tree
    n_ia_1 = add_gate("n_ia_1", n_ia, n_ia)
    n_ia_buf = add_gate("n_ia_buf", n_ia_1, n_ia_1)
    # 5 distinct sink output gates (level 1, fan-out 0 into gates, 1 into shifter)
    ia_1 = add_gate("ia_1", n_ia, n_ia)
    ia_2 = add_gate("ia_2", n_ia_buf, n_ia_buf)
    ia_3 = add_gate("ia_3", n_ia_buf, n_ia_buf)
    ib_1 = add_gate("ib_1", b_eq_r, b_eq_r)
    ib_2 = add_gate("ib_2", b_eq_r, b_eq_r)
    output_names = (ia_1, ia_2, ia_3, ib_1, ib_2)

    # Check strict fan-out limits and compute topological levels (outputs at level 1)
    children = {g[0]: [] for g in dag_gates}
    for v0 in ("a", "b", "r"):
        children[v0] = []
    for gname, u, v in dag_gates:
        children[u].append(gname)
        if v != u:
            children[v].append(gname)
    for v0 in ("a", "b", "r"):
        assert len(children[v0]) <= 1, f"V0 fan-out > 1 on {v0}: {children[v0]}"
    for gname, _, _ in dag_gates:
        if gname in output_names:
            assert len(children[gname]) == 0
        else:
            assert len(children[gname]) <= 2, f"gate fan-out > 2 on {gname}: {children[gname]}"

    level = {nm: 1 for nm in output_names}
    for gname, _, _ in reversed(dag_gates):
        if gname not in level:
            level[gname] = 1 + max(level[ch] for ch in children[gname])
    L = max(level.values())
    sig_L = 3 ** (4 * L - 1)
    K = 10 * 81 * sig_L
    W0 = 5 + 2 + 6
    W_sc = 2 * K * W0
    M = 10000 * (W_sc + K)
    R = 100 * (2 * M + 1000 * W_sc + K)
    w = 5 * K

    nodes = ["s0", "s1", "s2", "s3", "a", "b", "r", "ap", "bp", "c", "d", "eg", "fg", "dp", "egp", "fgp"]
    adj = {u: {} for u in nodes}
    # Supernode clique (-H)
    n_est = 150
    H = 100 * (n_est * R + 1)
    for i in range(4):
        for j in range(i + 1, 4):
            add_edge(adj, f"s{i}", f"s{j}", -H)
    # Original allowed sets and positive edges
    for v in ("a", "b", "r"):
        add_edge(adj, v, "s0", R)
        add_edge(adj, v, "s1", R)
    add_edge(adj, "a", "r", 2 * K * 2)
    add_edge(adj, "b", "r", 2 * K * 6)

    # 9-node gadget for (a, b) with parameter w = 5*K
    for j in (0, 1, 2):
        add_edge(adj, "ap", f"s{j}", R)
        add_edge(adj, "d", f"s{j}", R + (65 * w if j == 2 else 50 * w))
    for j in (0, 1, 3):
        add_edge(adj, "bp", f"s{j}", R)
        add_edge(adj, "dp", f"s{j}", R + (65 * w if j == 3 else 50 * w))
    for j in (2, 3):
        add_edge(adj, "c", f"s{j}", R)
    for j, wt in ((1, 10 * w), (2, 8 * w)):
        add_edge(adj, "eg", f"s{j}", R + wt)
    for j, wt in ((0, 10 * w), (2, 8 * w)):
        add_edge(adj, "fg", f"s{j}", R + wt)
    for j, wt in ((1, 10 * w), (3, 8 * w)):
        add_edge(adj, "egp", f"s{j}", R + wt)
    for j, wt in ((0, 10 * w), (3, 8 * w)):
        add_edge(adj, "fgp", f"s{j}", R + wt)
    for u, v in [("a", "ap"), ("b", "bp"), ("c", "ap"), ("c", "bp")]:
        add_edge(adj, u, v, -M)
    add_edge(adj, "a", "bp", 2 * w)
    add_edge(adj, "b", "ap", 2 * w)
    add_edge(adj, "ap", "bp", 2 * w)
    add_edge(adj, "ap", "eg", w)
    add_edge(adj, "ap", "fg", w)
    add_edge(adj, "bp", "egp", w)
    add_edge(adj, "bp", "fgp", w)
    add_edge(adj, "c", "a", 1000 * w)
    add_edge(adj, "c", "d", 100 * w)
    add_edge(adj, "c", "dp", 100 * w)
    add_edge(adj, "d", "eg", 10 * w)
    add_edge(adj, "d", "fg", 10 * w)
    add_edge(adj, "dp", "egp", 10 * w)
    add_edge(adj, "dp", "fgp", 10 * w)

    # Helper to attach a base NOR gate (or NOT gate when u==v)
    gate_out = {"a": "a", "b": "b", "r": "r"}

    def attach_nor(ell, u, v, gid):
        sig = 3 ** (4 * ell - 1)
        wn, xn, yn = f"w_{gid}", f"x_{gid}", f"y_{gid}"
        for z in (wn, xn, yn):
            nodes.append(z)
            adj[z] = {}
        add_edge(adj, wn, "s1", R)
        add_edge(adj, wn, "s2", R + 27 * sig)
        add_edge(adj, xn, "s0", R + 9 * sig)
        add_edge(adj, xn, "s2", R)
        add_edge(adj, yn, "s0", R)
        add_edge(adj, yn, "s1", R + 3 * sig)
        if u == v:
            add_edge(adj, u, wn, 81 * sig)
        else:
            add_edge(adj, u, wn, 81 * sig)
            add_edge(adj, v, wn, 81 * sig)
        add_edge(adj, wn, xn, 27 * sig)
        add_edge(adj, xn, yn, 9 * sig)
        return yn

    def attach_shifter(y, y0, y1, target, tag):
        if y0 == 0:
            q = f"q_{tag}"
            nodes.append(q); adj[q] = {}
            add_edge(adj, q, "s0", R)
            add_edge(adj, q, f"s{y1}", R + 9)
            add_edge(adj, y, q, 27)
            add_edge(adj, q, target, 1)
        else:
            p, q = f"p_{tag}", f"q_{tag}"
            nodes.extend([p, q]); adj[p] = {}; adj[q] = {}
            add_edge(adj, p, "s0", R)
            add_edge(adj, p, f"s{y1}", R + 9)
            add_edge(adj, q, f"s{y0}", R + 3)
            add_edge(adj, q, f"s{y1}", R)
            add_edge(adj, y, p, 27)
            add_edge(adj, p, q, 9)
            add_edge(adj, q, target, 1)

    for gname, u, v in dag_gates:
        gate_out[gname] = attach_nor(level[gname], gate_out[u], gate_out[v], gname)

    # Verify exact Lemma 1 external-weight bound <= 2*sigma_ell on every gate output and <= K/10 on every V0 input
    for gname, _, _ in dag_gates:
        ell = level[gname]
        sig = 3 ** (4 * ell - 1)
        ext_wt = sum(81 * (3 ** (4 * level[ch] - 1)) for ch in children[gname])
        if gname in output_names:
            assert ext_wt == 0
        else:
            assert ext_wt <= 2 * sig, f"ext_wt exceeded on {gname}: {ext_wt} > {2 * sig}"
    for v0 in ("a", "b", "r"):
        ext_wt = sum(81 * (3 ** (4 * level[ch] - 1)) for ch in children[v0])
        assert ext_wt <= 81 * sig_L and 10 * 81 * sig_L == K
    assert len(nodes) < n_est

    attach_shifter(gate_out[ia_1], 0, 2, "ap", "a1")
    attach_shifter(gate_out[ia_2], 1, 2, "ap", "a2")
    attach_shifter(gate_out[ia_3], 2, 3, "c", "c")
    attach_shifter(gate_out[ib_1], 0, 3, "bp", "b1")
    attach_shifter(gate_out[ib_2], 1, 3, "bp", "b2")

    # Verify simple graph, symmetry, nonzero integer weights
    for u in nodes:
        assert u not in adj[u]
        for v, wt in adj[u].items():
            assert type(wt) is int and wt != 0
            assert adj[v][u] == wt

    # Run deterministic 4-IS local improvement from 7 adversarial starting partitions
    # (including Audit Bug 2 config (a=0, b=1, c=1, ap=2, bp=0) and supernode collision)
    starts = [
        {"a": 0, "b": 0, "r": 0, "ap": 2, "bp": 3, "c": 1, "d": 2, "eg": 2, "fg": 2, "dp": 3, "egp": 3, "fgp": 3},
        {"a": 1, "b": 1, "r": 1, "ap": 2, "bp": 3, "c": 0, "d": 0, "eg": 1, "fg": 0, "dp": 0, "egp": 1, "fgp": 0},
        {"a": 0, "b": 1, "r": 0, "ap": 3, "bp": 2, "c": 0, "d": 2, "eg": 1, "fg": 2, "dp": 2, "egp": 1, "fgp": 3},
        {"a": 2, "b": 3, "r": 2, "ap": 0, "bp": 1, "c": 2, "d": 3, "eg": 0, "fg": 3, "dp": 1, "egp": 0, "fgp": 1},
        {"a": 0, "b": 0, "r": 1, "ap": 1, "bp": 1, "c": 2, "d": 2, "eg": 2, "fg": 2, "dp": 3, "egp": 3, "fgp": 3},
        {"a": 1, "b": 1, "r": 0, "ap": 0, "bp": 0, "c": 3, "d": 2, "eg": 2, "fg": 2, "dp": 3, "egp": 3, "fgp": 3},
        {"a": 0, "b": 1, "r": 0, "ap": 2, "bp": 0, "c": 1, "d": 1, "eg": 1, "fg": 0, "dp": 1, "egp": 1, "fgp": 0},
    ]
    reached = []
    for idx, init_map in enumerate(starts):
        pos = {u: 0 for u in nodes}
        pos["s0"], pos["s1"], pos["s2"], pos["s3"] = 0, 1, 2, 3
        for k, v in init_map.items():
            pos[k] = v
        # Also test moving a supernode from collision on start #5
        if idx == 5:
            pos["s3"] = 0
        steps = 0
        while True:
            moved = False
            for u in nodes:
                cur = pos[u]
                cur_u = sum(wt for nb, wt in adj[u].items() if pos[nb] == cur)
                for target in (0, 1, 2, 3):
                    if target == cur:
                        continue
                    blocked = False
                    tu = 0
                    for nb, wt in adj[u].items():
                        if pos[nb] == target:
                            if wt < 0:
                                blocked = True
                                break
                            tu += wt
                    if not blocked and tu > cur_u:
                        pos[u] = target
                        moved = True
                        steps += 1
                        break
                if moved:
                    break
            if not moved:
                break
        # Relabel coalitions so s_j is at j
        s_map = {pos[f"s{j}"]: j for j in range(4)}
        assert len(s_map) == 4, f"supernodes collided on start {idx}"
        pi = (s_map[pos["a"]], s_map[pos["b"]], s_map[pos["r"]])
        assert pi in ((0, 1, 1), (1, 0, 0)), f"start {idx} reached non-optimal {pi}!"
        assert s_map[pos["c"]] in (2, 3)
        reached.append((pi, steps))
    print(f"Suite 4 PASS: end-to-end {len(nodes)}-node strict-fanout 4-IS DAG (L={L}, 7/7 adversarial starts -> G0 local optima: {reached})")


def suite5_weight_bounds():
    """Verify explicit global weight hierarchy inequalities across parameter grid."""
    for n0 in (2, 10, 50, 200):
        for m_neg in (0, 1, 25, 100):
            for L in (1, 5, 20):
                for W0 in (1, 100, 10 ** 12):
                    sig_L = 3 ** (4 * L - 1)
                    K = 10 * 81 * sig_L
                    W_sc = 2 * K * W0
                    M = 10000 * (W_sc + K)
                    R = 100 * (2 * M + 1000 * W_sc + K)
                    n_prime = n0 + 4 + 9 * m_neg + 100 * n0
                    H = 100 * (n_prime * R + 1)
                    assert 2 * K > 81 * sig_L
                    assert M > 1200 * (K * W0) + 2
                    assert R > M + 1001 * W_sc + 81 * sig_L
                    assert R > 285 * (K * W0) + 2
                    assert R > 6 * (K * W0) + 2
                    assert H > 2 * n_prime * R
                    if L >= 2:
                        sig_lm1 = 3 ** (4 * (L - 1) - 1)
                        assert 2 * 81 * sig_lm1 == 2 * sig_L
                        assert 3 * sig_L > 2 * sig_L
                        assert 9 * sig_L > 5 * sig_L
    print("Suite 5 PASS: explicit weight hierarchy inequalities verified across 144 parameter combos")


def suite6_ast_clean():
    """Verify this script contains zero float literals, zero ast.Div, and zero math/random imports."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), f"forbidden ast.Div at line {node.lineno}"
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, float), f"forbidden float at line {node.lineno}"
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name not in ("math", "random", "fractions", "decimal"), f"forbidden import {alias.name}"
        if isinstance(node, ast.ImportFrom):
            assert node.module not in ("math", "random", "fractions", "decimal"), f"forbidden import from {node.module}"
    print("Suite 6 PASS: AST clean (zero float, zero ast.Div, zero math/random)")


if __name__ == "__main__":
    suite1_detectors()
    suite2_full_gadget()
    suite3_logic_network()
    suite4_end_to_end_oep()
    suite5_weight_bounds()
    suite6_ast_clean()
    print("ALL 6 SUITES PASSED")
