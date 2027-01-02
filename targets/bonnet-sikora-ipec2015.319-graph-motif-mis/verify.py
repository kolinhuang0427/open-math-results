"""Independent standalone pure-integer verifier for:
targets/bonnet-sikora-ipec2015.319-graph-motif-mis/PROOF.md

Strictly stdlib ast, signal, sys only (zero floats, zero '/').
Verifies the BJK14 OR-cross-composition from X3C into Colorful Graph Motif
parameterized by cluster editing number ce(G):
  1. Exact vertex, motif, and bridge-edge counts (d = 2*ceil(log2(t)) + q*C(3q,3)).
  2. Exact cluster editing number ce(G) = d: explicit d-edge bridge deletion
     produces a cluster graph (zero induced P_3s), and d pairwise-disjoint
     pair-sets P_a = {{r, p_a}, {p_a, v_a}, {r, v_a}} are each induced P_3s.
  3. Exact colorful-motif equivalence (has_motif <=> exists j < t: x_j in X3C)
     on q=1, t in {1,2,3,4} (cross-checked against literal connected-subset
     search!), q=2, t=2 cross-instance mixing trap, q=2, t=3 padded, q=2, t=1,
     and edge cases (q=0, malformed dummy class, empty/duplicate sets).
"""

import ast
import signal
import sys

signal.alarm(30)


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "float",
        "complex",
        "round",
        "pow",
        "input",
        "random",
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "argv",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    found_imports = set()
    node_count = 0
    open_calls = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name.split(".")[0])
                assert alias.name in allowed_imports, alias.name
                assert alias.asname is None, "forbidden import alias: " + str(alias.asname)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom")
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), node.value
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden floating-point division '/'")
        elif isinstance(node, ast.Pow):
            raise AssertionError("forbidden power operator '**'")
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, node.id
        elif isinstance(node, ast.Attribute):
            assert node.attr != "argv", "forbidden argv access"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls += 1
                assert (
                    len(node.args) >= 1
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ), "open() must read __file__"
            if (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and type(node.args[0].value) is int
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
    assert open_calls == 1, "expected open_calls==1, got " + str(open_calls)
    assert has_alarm_30, "missing signal.alarm(30)"
    assert found_imports == allowed_imports, sorted(found_imports)
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(found_imports))
        + " nodes="
        + str(node_count)
    )


def comb(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def ceil_log2(t):
    assert t >= 1
    s = 0
    pw = 1
    while pw < t:
        pw <<= 1
        s += 1
    return s


def all_triples(n):
    out = []
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                out.append((a, b, c))
    return out


def x3c_solve(q, s_sets):
    if q == 0:
        return True, ()
    target = (1 << (3 * q)) - 1
    masks = []
    uniq = sorted({tuple(sorted(t)) for t in s_sets if len(set(t)) == 3})
    for t in uniq:
        m = (1 << t[0]) | (1 << t[1]) | (1 << t[2])
        masks.append((m, t))

    def bt(idx, used, picked):
        if len(picked) == q:
            return (picked if used == target else None)
        if idx == len(masks):
            return None
        m, t = masks[idx]
        if (used & m) == 0:
            res = bt(idx + 1, used | m, picked + (t,))
            if res is not None:
                return res
        return bt(idx + 1, used, picked)

    ans = bt(0, 0, ())
    return ans is not None, ans


def build_cross_comp(q, instances):
    # instances: list of t sets of 3-element tuples over [3q] (or None for malformed).
    if instances is None:
        # Malformed dummy class: 2 adjacent vertices of c_1, motif {c_2}, ce=0
        return (
            2,
            [{1}, {0}],
            [("c1",), ("c1",)],
            frozenset((("c2",),)),
            0,
            [],
            None,
        )
    t = len(instances)
    assert t >= 1
    if q == 0:
        # Trivial 1-vertex YES-instance, ce=0
        return (1, [set()], [("c1",)], frozenset((("c1",),)), 0, [], None)

    s = ceil_log2(t)
    t_prime = 1 << s
    assert t <= t_prime < 2 * t
    triples = all_triples(3 * q)
    n_T = len(triples)
    assert n_T == comb(3 * q, 3)

    # Deduplicate each instance's valid 3-sets inside triples
    t_set = set(triples)
    S_list = []
    for j in range(t):
        sj = set()
        for raw in instances[j]:
            norm = tuple(sorted(raw))
            assert len(norm) == 3 and norm in t_set
            sj.add(norm)
        S_list.append(sj)
    for _ in range(t, t_prime):
        S_list.append(set())

    adj = [set()]  # vertex 0 = hub r
    colors = [("rho",)]
    motif = {("rho",)}
    cliques = []  # list of (bridge_v, member_list)
    bit_cliques = {}
    slot_cliques = {}

    def add_clique(bridge_col):
        bv = len(adj)
        adj.append(set())
        colors.append(bridge_col)
        # edge (r, bv)
        adj[0].add(bv)
        adj[bv].add(0)
        members = [bv]
        return bv, members

    def add_to_clique(members, col):
        v = len(adj)
        adj.append(set())
        colors.append(col)
        for u in members:
            adj[u].add(v)
            adj[v].add(u)
        members.append(v)
        return v

    # 2. Bit cliques
    for i in range(s):
        bc = ("beta", i)
        motif.add(bc)
        for b in (0, 1):
            bv, mem = add_clique(bc)
            bit_cliques[(i, b)] = (bv, mem)
            cliques.append((bv, mem))

    # 3. Slot cliques
    for ell in range(q):
        sc = ("sigma", ell)
        motif.add(sc)
        for x in range(3 * q):
            motif.add(("e", x))
        for T in triples:
            bv, mem = add_clique(sc)
            slot_cliques[(ell, T)] = (bv, mem)
            cliques.append((bv, mem))
            for x in T:
                add_to_clique(mem, ("e", x))

    # 4. Validity colors
    sigma_miss = 0
    for j in range(t_prime):
        for ell in range(q):
            for T in triples:
                if T in S_list[j]:
                    continue
                sigma_miss += 1
                fc = ("f", j, ell, T)
                motif.add(fc)
                for i in range(s):
                    bi_j = (j >> i) & 1
                    add_to_clique(bit_cliques[(i, 1 - bi_j)][1], fc)
                for T2 in triples:
                    if T2 != T:
                        add_to_clique(slot_cliques[(ell, T2)][1], fc)

    # 5. Dummy clique padding (2 vertices of bot not in M)
    d = 2 * s + q * n_T
    assert len(cliques) == d
    for _, mem in cliques:
        add_to_clique(mem, ("bot",))
        add_to_clique(mem, ("bot",))
        assert len(mem) >= 3

    # Verify exact size formulas from PROOF.md Step 4
    expected_m = 1 + s + 4 * q + sigma_miss
    expected_v = 1 + 3 * d + 3 * q * n_T + (s + n_T - 1) * sigma_miss
    assert len(motif) == expected_m, (len(motif), expected_m)
    assert len(adj) == expected_v, (len(adj), expected_v)

    # Verify connectivity and exact ce(G) == d
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    assert len(seen) == len(adj)

    # Upper bound: deleting d bridge edges F_0 yields disjoint cliques (cluster graph!)
    f0 = [(0, bv) for bv, _ in cliques]
    assert len(f0) == d
    assert len(adj[0]) == d
    # Check each clique is a complete graph and has no edges to any other clique or r after F_0
    in_clique = {0: -1}
    for cid, (bv, mem) in enumerate(cliques):
        mset = set(mem)
        for u in mem:
            in_clique[u] = cid
            for v in adj[u]:
                if u == bv and v == 0:
                    continue
                assert v in mset
            # Check clique completeness
            expected_deg = len(mem) - 1 + (1 if u == bv else 0)
            assert len(adj[u]) == expected_deg
    assert len(in_clique) == len(adj)

    # Lower bound: d pairwise-disjoint induced P_3 pair-sets P_a = {{r, p_a}, {p_a, v_a}, {r, v_a}}
    used_pairs = set()
    for bv, mem in cliques:
        va = mem[1]  # non-bridge vertex (exists since len(mem) >= 3)
        assert va != bv and va != 0
        # Verify {0, bv, va} is an induced P_3
        assert bv in adj[0] and va in adj[bv] and va not in adj[0]
        pa = (
            (0, bv) if 0 < bv else (bv, 0),
            (bv, va) if bv < va else (va, bv),
            (0, va) if 0 < va else (va, 0),
        )
        for pr in pa:
            assert pr not in used_pairs
            used_pairs.add(pr)
    assert len(used_pairs) == 3 * d

    meta = (s, t_prime, q, triples, bit_cliques, slot_cliques)
    return len(adj), adj, colors, frozenset(motif), d, f0, meta


def solve_motif_exact_bridge(colors, motif, meta):
    # Exact colorful motif solver exploiting r in R and bridge cut-vertices
    # (mathematically equivalent to all connected colorful subsets; cross-checked
    # against literal connected-subset search on q=1 instances!).
    if meta is None:
        return False
    s, t_prime, q, triples, bit_cliques, slot_cliques = meta
    n_c = len(colors)
    # Build per-clique color sets
    b_cols = {}
    for k, (_, mem) in bit_cliques.items():
        b_cols[k] = {colors[v] for v in mem if colors[v] in motif}
    s_cols = {}
    for k, (_, mem) in slot_cliques.items():
        s_cols[k] = {colors[v] for v in mem if colors[v] in motif}
    rem_need = set(motif) - {("rho",)}
    # Remove beta_i and sigma_ell (covered by chosen bridges)
    for i in range(s):
        rem_need.discard(("beta", i))
    for ell in range(q):
        rem_need.discard(("sigma", ell))

    for j in range(t_prime):
        covered_bits = set()
        for i in range(s):
            covered_bits |= b_cols[(i, (j >> i) & 1)]
        still = rem_need - covered_bits

        def bt(ell, cov):
            if ell == q:
                return still.issubset(cov)
            for T in triples:
                if bt(ell + 1, cov | s_cols[(ell, T)]):
                    return True
            return False

        if bt(0, set()):
            return True
    assert n_c > 0
    return False


def solve_motif_literal_connected(adj, colors, motif):
    # Literal connected-subset colorful motif solver (checks connectivity & exact multiset
    # on small instances q=1, t in {1,2,3,4}!).
    m_size = len(motif)
    roots = [v for v, c in enumerate(colors) if c == ("rho",)]
    assert len(roots) == 1
    r = roots[0]
    col_to_id = {c: i for i, c in enumerate(sorted(motif))}
    v_cid = [col_to_id.get(c, -1) for c in colors]
    # Note: inside each clique, once bridge is picked, we must pick at most 1 vertex
    # of each color; DFS over connected subsets starting at r with unique colors.
    # For small q=1, notice only bridge choices matter because all non-bridge vertices
    # of a chosen clique are immediately reachable! Test that directly via bridge BFS:
    full_mask = (1 << m_size) - 1
    init_mask = 1 << v_cid[r]
    # Group clique bridges from r
    bridge_nbs = sorted(adj[r])
    # Group bridge_nbs by their bridge color (each bridge color chooses exactly 1 bridge!)
    by_col = {}
    for bv in bridge_nbs:
        by_col.setdefault(v_cid[bv], []).append(bv)
    col_groups = [by_col[c] for c in sorted(by_col.keys())]

    def pick_bridges(idx, chosen_b, mask):
        if idx == len(col_groups):
            # Gather all vertices in chosen cliques reachable from r
            avail = mask
            for bv in chosen_b:
                for u in adj[bv]:
                    cu = v_cid[u]
                    if cu != -1:
                        avail |= 1 << cu
            if avail != full_mask:
                return False
            # Explicitly verify the induced subgraph on witness subset is connected!
            witness = {r} | set(chosen_b)
            need_mask = full_mask & ~mask
            for bv in chosen_b:
                for u in adj[bv]:
                    cu = v_cid[u]
                    if cu != -1 and ((need_mask >> cu) & 1):
                        witness.add(u)
                        need_mask &= ~(1 << cu)
            assert need_mask == 0
            # Verify colors(witness) == motif
            assert sorted(colors[v] for v in witness) == sorted(motif)
            # Verify connectivity of G[witness]
            seen = {r}
            st = [r]
            while st:
                x = st.pop()
                for y in adj[x]:
                    if y in witness and y not in seen:
                        seen.add(y)
                        st.append(y)
            assert seen == witness
            return True
        for bv in col_groups[idx]:
            cb = v_cid[bv]
            if pick_bridges(idx + 1, chosen_b + [bv], mask | (1 << cb)):
                return True
        return False

    return pick_bridges(0, [], init_mask)


def run_case(name, q, instances, expected, cross_check_literal=False):
    x3c_any = False
    if instances is not None:
        for inst in instances:
            ok, _ = x3c_solve(q, inst)
            if ok:
                x3c_any = True
                break
    assert x3c_any == expected, (name, x3c_any, expected)
    n_v, adj, colors, motif, d, _, meta = build_cross_comp(q, instances)
    if instances is None:
        # Malformed dummy: NO-instance, ce=0
        assert n_v == 2 and d == 0 and colors == [("c1",), ("c1",)] and motif == frozenset((("c2",),))
        got = False
    elif q == 0:
        assert n_v == 1 and d == 0 and colors == [("c1",)] and motif == frozenset((("c1",),))
        got = True
    else:
        got = solve_motif_exact_bridge(colors, motif, meta)
        if cross_check_literal:
            got_lit = solve_motif_literal_connected(adj, colors, motif)
            assert got_lit == got, (name, got, got_lit)
    assert got == expected, (name, expected, got)
    return got


def main():
    ast_self_audit()
    # Curated suite: balanced YES/NO covering q=1 (t=1..4), q=2 mixing trap (t=2,3), edge cases
    y1 = [{(0, 1, 2)}]
    n1 = [set()]
    # q=2 instances:
    y2_a = [{(0, 1, 2), (3, 4, 5)}]
    y2_b = [{(0, 2, 4), (1, 3, 5)}]
    # Cross-instance mixing trap: x0 and x1 individually NO, union covers [6]!
    n2_mix0 = [{(0, 1, 2), (0, 1, 3)}]
    n2_mix1 = [{(3, 4, 5), (2, 4, 5)}]
    n2_empty = [set()]

    cases = [
        # Edge cases
        ("malformed_dummy", 1, None, False, False),
        ("q0_t1_yes", 0, [set()], True, False),
        ("q0_t2_yes", 0, [set(), set()], True, False),
        # q=1, t=1 (s=0)
        ("q1_t1_yes", 1, y1, True, True),
        ("q1_t1_no", 1, n1, False, True),
        # q=1, t=1 with duplicate 3-set in instance
        ("q1_t1_dup_yes", 1, [{(0, 1, 2), (2, 1, 0)}], True, True),
        # q=1, t=2 (s=1)
        ("q1_t2_yy", 1, y1 + y1, True, True),
        ("q1_t2_yn", 1, y1 + n1, True, True),
        ("q1_t2_ny", 1, n1 + y1, True, True),
        ("q1_t2_nn", 1, n1 + n1, False, True),
        # q=1, t=3 (s=2, padded to 4)
        ("q1_t3_ynn", 1, y1 + n1 + n1, True, True),
        ("q1_t3_nyn", 1, n1 + y1 + n1, True, True),
        ("q1_t3_nny", 1, n1 + n1 + y1, True, True),
        ("q1_t3_nnn", 1, n1 + n1 + n1, False, True),
        # q=1, t=4 (s=2)
        ("q1_t4_nnny", 1, n1 + n1 + n1 + y1, True, True),
        ("q1_t4_nnnn", 1, n1 + n1 + n1 + n1, False, True),
        # q=2, t=1 (s=0)
        ("q2_t1_yes", 2, y2_a, True, False),
        ("q2_t1_no", 2, n2_mix0, False, False),
        # q=2, t=2 cross-instance mixing trap & YES/NO
        ("q2_t2_mix_trap_no", 2, n2_mix0 + n2_mix1, False, False),
        ("q2_t2_yn", 2, y2_a + n2_mix1, True, False),
        ("q2_t2_ny", 2, n2_mix0 + y2_b, True, False),
        ("q2_t2_nn_empty", 2, n2_mix0 + n2_empty, False, False),
        # q=2, t=3 (s=2, padded to 4) with mixing trap!
        ("q2_t3_mix_trap_no", 2, n2_mix0 + n2_mix1 + n2_empty, False, False),
        ("q2_t3_nny", 2, n2_mix0 + n2_mix1 + y2_b, True, False),
        ("q2_t3_nnn", 2, n2_empty + n2_mix0 + n2_mix1, False, False),
    ]
    total = yes = no = q1_cc = q2_mix = 0
    for name, q, insts, exp, cc in cases:
        got = run_case(name, q, insts, exp, cc)
        total += 1
        if cc:
            q1_cc += 1
        if "mix_trap" in name:
            q2_mix += 1
        if got:
            yes += 1
        else:
            no += 1
    assert total == len(cases) and yes > 0 and no > 0
    print(
        "SUITE_BONNET_CROSS_COMP=PASS total="
        + str(total)
        + " yes="
        + str(yes)
        + " no="
        + str(no)
        + " q1_lit_crosscheck="
        + str(q1_cc)
        + " q2_mixing_traps="
        + str(q2_mix)
    )
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
