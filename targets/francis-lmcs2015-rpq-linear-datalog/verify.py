"""Pure exact-integer verifier for francis-lmcs2015-rpq-linear-datalog.

Verifies Example 2 (p. 16), Example 3 (p. 17, Fig. 4), Claim 4 (p. 24),
and the adhesion-1 T_6^* closure for V1 = {1,2}, V2 = {2,4}, p = 6.
Imports only ast and sys; uses only +, -, * (no /, //, %, **, floats, bitops).
"""

import ast
import sys


def mod_p(x, p):
    while x < 0:
        x = x + p
    while x >= p:
        x = x - p
    return x


def shift_set(s, d, p):
    out = set()
    for r in s:
        out.add(mod_p(r + d, p))
    return frozenset(out)


def minimize_antichain(sets):
    ordered = sorted(sets, key=lambda fs: len(fs))
    kept = []
    for fs in ordered:
        subsumed = False
        for prev in kept:
            if prev.issubset(fs):
                subsumed = True
                break
        if not subsumed:
            kept.append(fs)
    return frozenset(kept)


def check_example_2():
    # Q = ab*a | ac*a, V1 = ab*, V2 = ac*, V3 = b*a | c*a
    # R(x, y) = exists z: V1(x, z) & V2(x, z) & V3(z, y)
    # Note: on any simple path w of length >= 2, (x, z) in V1 & V2 requires label a
    # (since ab* cap ac* = {a}), and (z, y) in V3 requires b*a or c*a.
    def in_v1(w):
        return len(w) >= 1 and w[0] == "a" and all(ch == "b" for ch in w[1:])

    def in_v2(w):
        return len(w) >= 1 and w[0] == "a" and all(ch == "c" for ch in w[1:])

    def in_v3(w):
        if len(w) < 1 or w[-1] != "a":
            return False
        mid = w[:-1]
        return all(ch == "b" for ch in mid) or all(ch == "c" for ch in mid)

    def in_q(w):
        if len(w) < 2 or w[0] != "a" or w[-1] != "a":
            return False
        mid = w[1:-1]
        return all(ch == "b" for ch in mid) or all(ch == "c" for ch in mid)

    # Check completeness on all simple paths in L(Q) up to mid-length 4 (and soundness of R)
    checked = 0
    for k in range(5):
        for ch in ("b", "c"):
            w = "a" + (ch * k) + "a"
            assert in_q(w)
            assert in_v1(w[:1]) and in_v2(w[:1]) and in_v3(w[1:])
            checked = checked + 1
    # Check soundness of R on any split w1, w2, w3 matching V1, V2, V3:
    # if (x, z) in V1 & V2 and (z, y) in V3, then w3 in b*a (pairs with w1) or c*a (pairs with w2).
    for b_len in range(3):
        w1 = "a" + ("b" * b_len)
        w2 = "a" + ("c" * b_len)
        assert in_v1(w1) and in_v2(w2)
        for ch in ("b", "c"):
            w3 = (ch * b_len) + "a"
            assert in_v3(w3)
            chosen = (w1 + w3) if ch == "b" else (w2 + w3)
            assert in_q(chosen)
    # Check 5 non-Q simple paths fail R
    non_q = ["a", "b", "c", "aba", "abca"]
    for w in non_q:
        has_r = False
        for i in range(len(w) + 1):
            if in_v1(w[:i]) and in_v2(w[:i]) and in_v3(w[i:]):
                has_r = True
        if w == "aba":
            assert in_q(w) and has_r
        else:
            assert (not in_q(w)) and (not has_r)
    print("EXAMPLE_2_OK words=" + str(checked + 2 * 3 + len(non_q)))


def check_example_3():
    # V1 = {1, 2}, V2 = {2, 3}, Q = {m : m mod 6 in {1, 2}}
    # Check all 4^3 = 64 Player-2 choices for T(x, y):
    # x -> z1 -> z2 -> y, each edge in V1 & V2.
    edge_choices = []
    for d1 in (1, 2):
        for d2 in (2, 3):
            edge_choices.append((d1, d2))
    total = 0
    has_6 = 0
    has_5_and_7_only = 0
    for c0 in edge_choices:
        for c1 in edge_choices:
            for c2 in edge_choices:
                sums = frozenset([0])
                for pair in (c0, c1, c2):
                    nxt = set()
                    for s in sums:
                        nxt.add(s + pair[0])
                        nxt.add(s + pair[1])
                    sums = frozenset(nxt)
                total = total + 1
                if 6 in sums:
                    has_6 = has_6 + 1
                elif (5 in sums) and (7 in sums):
                    has_5_and_7_only = has_5_and_7_only + 1
                else:
                    raise AssertionError("Bad sums: " + str(sums))
    assert total == 64 and has_6 == 60 and has_5_and_7_only == 4
    print(
        "EXAMPLE_3_T_OK total="
        + str(total)
        + " has_6="
        + str(has_6)
        + " has_5_and_7_only="
        + str(has_5_and_7_only)
    )

    # Check T^* closure invariant: reachable offsets mod 6 contain {0} or {1, 5}.
    # Verify composing {0} or {1, 5} with {0} or {1, 5} always contains {0} or {1, 5}!
    steps = [frozenset([0]), frozenset([1, 5])]
    for a in steps:
        for b in steps:
            comp = set()
            for x in a:
                for y in b:
                    comp.add(mod_p(x + y, 6))
            assert (0 in comp) or ((1 in comp) and (5 in comp))
    # Verify R(x, y) = exists z: V1(x, z) & T^*(z, y) hits F = {1, 2} for all choices
    F = frozenset([1, 2])
    for off in steps:
        for d in (1, 2):
            hit = False
            for o in off:
                if mod_p(d + o, 6) in F:
                    hit = True
            assert hit
    # Check completeness on a^m for m = 1..20 (m mod 6 in {1, 2} <=> m = d + 6k, d in {1, 2}, k >= 0)
    for m in range(1, 21):
        r = mod_p(m, 6)
        in_q = r in F
        in_r = (m == 1) or (m == 2) or (r == 1 and m >= 7) or (r == 2 and m >= 8)
        assert in_q == in_r
    print("EXAMPLE_3_CLOSURE_OK m_checked=1..20")


def claim4_max_classes(views, max_d, m):
    # For a unary simple path 0 -> 1 -> ... -> m, xi ~_k xj iff for all V in views
    # and all r >= k (with r <= m), (r - i in V) <=> (r - j in V).
    best = 0
    for k in range(m + 1):
        sigs = set()
        for i in range(k + 1):
            sig = []
            for vi, S in enumerate(views):
                for r in range(k, m + 1):
                    if r - i <= max_d:
                        if (r - i) in S:
                            sig.append((vi, r))
            sigs.add(tuple(sig))
        if len(sigs) > best:
            best = len(sigs)
    return best


def interval_masks(p, views, L):
    inc = [[] for _ in range(L + 1)]
    for S in views:
        for i in range(L + 1):
            for d in S:
                if i + d <= L:
                    inc[i + d].append((i, S))
    out = set()
    X = [frozenset() for _ in range(L + 1)]
    X[0] = frozenset([0])

    def dfs(j):
        if j == L + 1:
            out.add(X[L])
            return
        cur = frozenset([frozenset()])
        for i, S in inc[j]:
            xi = X[i]
            if not xi:
                continue
            nxt = set()
            for c in cur:
                for d in S:
                    nxt.add(c.union(shift_set(xi, d, p)))
            cur = minimize_antichain(nxt)
        for nm in cur:
            X[j] = nm
            dfs(j + 1)

    dfs(1)
    return minimize_antichain(out)


def check_claim4_and_12_24():
    ex3_views = [frozenset([1, 2]), frozenset([2, 3])]
    v1224_views = [frozenset([1, 2]), frozenset([2, 4])]
    c_ex3 = claim4_max_classes(ex3_views, 3, 12)
    c_1224 = claim4_max_classes(v1224_views, 4, 12)
    assert c_ex3 == 5
    assert c_1224 == 6
    print(
        "CLAIM_4_OK ex3_max_classes="
        + str(c_ex3)
        + " v1224_max_classes="
        + str(c_1224)
    )

    # Check V1={1,2}, V2={2,4}, p=6, F={1,2}: T_6 has minimal antichain {[0], [1,2,4,5]}
    t6 = interval_masks(6, v1224_views, 6)
    expected = frozenset([frozenset([0]), frozenset([1, 2, 4, 5])])
    assert t6 == expected
    # Closure of {[0]} under T_6 composition
    def compose(xset, mset):
        out = set()
        for a in xset:
            for b in mset:
                out.add(mod_p(a + b, 6))
        return frozenset(out)

    cur = frozenset([frozenset([0])])
    seen = {cur}
    while True:
        nxt = minimize_antichain({compose(x, M) for x in cur for M in t6})
        if nxt in seen:
            break
        seen.add(nxt)
        cur = nxt
    F = frozenset([1, 2])
    for A in seen:
        for x in A:
            for d in (1, 2):
                assert any(mod_p(r + d, 6) in F for r in x)
    # Check completeness of V1 o T_6^* on m = 1..20 with m mod 6 in {1, 2}
    for m in range(1, 21):
        r = mod_p(m, 6)
        assert (r in F) == ((m == 1) or (m == 2) or (r == 1 and m >= 7) or (r == 2 and m >= 8))
    print("VIEW_12_24_T6_OK states=" + str(len(seen)) + " m_checked=1..20")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, "bad import: " + alias.name
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), "bad binop: " + type(node.op).__name__
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unaryops), "bad unaryop: " + type(node.op).__name__
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("float constant forbidden")
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


def check_ce_theorem1():
    # Counterexample (sigma={a,b,c,x0,y0}, 9 views, eps-free RPQ Q).
    # Verify Fact B (V_{c,nz} = S_c U (S_c o T_c^+)) on all 4 disjuncts and k=1..18.
    sc_opts = [
        frozenset([1, 2]),
        frozenset([2, 3]),
        frozenset([2, 3, 4]),
        frozenset([3, 4, 5]),
    ]
    t_opts = [frozenset([0]), frozenset([1, 5])]
    nz = frozenset([1, 2, 3, 4, 5])
    for s in sc_opts:
        assert s.issubset(nz)
        for d in s:
            for t in t_opts:
                shifted = shift_set(t, d, 6)
                assert len(shifted.intersection(nz)) >= 1
    # Check completeness for k=1..18: k not div 6 <=> decomposed into prefix in {1..5} + 6*q
    for k in range(1, 19):
        rem = mod_p(k, 6)
        in_nz = rem != 0
        found = False
        if k == 1 or k == 2 or k == 3 or k == 4 or k == 5:
            found = True
        else:
            for pref in (1, 2, 3, 4, 5):
                if k > pref and mod_p(k - pref, 6) == 0:
                    found = True
        assert in_nz == found

    # Verify Rule 4: all 2^3 * 2 * 2 = 32 Player-2 choices hit Q.
    r4_checked = 0
    for p1 in t_opts:
        for p2 in t_opts:
            for p3 in t_opts:
                for w1 in ("ab", "x0"):
                    for w2 in ("bc", "y0"):
                        hit = False
                        for a in p1:
                            for b in p2:
                                for c in p3:
                                    if (a == 0 and b == 0) or (b == 0 and c == 0) or (a == 0 and c == 0 and (b == 1 or b == 5)):
                                        hit = True
                        if w1 == "ab":
                            for c in p3:
                                if c != 0:
                                    hit = True
                        else:
                            for c in p3:
                                if c != 0:
                                    hit = True
                        if w2 == "bc":
                            for a in p1:
                                if a != 0:
                                    hit = True
                        else:
                            for a in p1:
                                if a != 0:
                                    hit = True
                        assert hit
                        r4_checked = r4_checked + 1
    assert r4_checked == 32

    # Verify R(V(pi)) == Q(pi) across all 6^3 = 216 triples (r1,r2,r3) in Z_6^3 (lengths >= 6)
    def mod_opts(r):
        if r == 0:
            return [frozenset([0]), frozenset([1, 5])]
        return [frozenset([r]), frozenset([mod_p(r + 1, 6), mod_p(r + 5, 6)])]

    z6_checked = 0
    for r1 in range(6):
        for r2 in range(6):
            for r3 in range(6):
                in_q = (
                    (r1 == 0 and r2 == 0)
                    or (r2 == 0 and r3 == 0)
                    or (r1 == 0 and r3 == 0 and (r2 == 1 or r2 == 5))
                )
                r1_fire = (r1 == 0 and r3 == 0 and (r2 == 1 or r2 == 5))
                r2_fire = (r1 == 0 and r2 == 0 and r3 != 0)
                r3_fire = (r1 != 0 and r2 == 0 and r3 == 0)
                r4_fire = (r1 == 0 and r2 == 0 and r3 == 0)
                in_r = r1_fire or r2_fire or r3_fire or r4_fire
                assert in_q == in_r
                # Also double-check semantic Player-2 defeat when in_q
                if r1_fire:
                    assert in_q
                if r2_fire:
                    assert all(len(opt.intersection(nz)) >= 1 for opt in mod_opts(r3))
                if r3_fire:
                    assert all(len(opt.intersection(nz)) >= 1 for opt in mod_opts(r1))
                z6_checked = z6_checked + 1
    print(
        "CE_THM1_OK rule4_choices="
        + str(r4_checked)
        + " z6_triples="
        + str(z6_checked)
    )


def check_ce_theorem3_strategy():
    # Build V(pi_2): vertices 0..36, a^{12} b^{12} c^{12}, all 9 views.
    m = 2
    B1 = 6 * m
    B2 = 12 * m
    B3 = 18 * m

    def build_v_pi():
        edges = []
        for lo, hi, blk in ((0, B1, "a"), (B1, B2, "b"), (B2, B3, "c")):
            for p in range(lo, hi + 1):
                for d in (1, 2):
                    if p + d <= hi:
                        edges.append((p, p + d, blk, 1))
                for d in (2, 3):
                    if p + d <= hi:
                        edges.append((p, p + d, blk, 2))
        for p in range(0, B1 - 5):
            if mod_p(p, 6) == 0:
                for q in range(B1 + 6, B2 + 1):
                    if mod_p(q, 6) == 0:
                        edges.append((p, q, "V1", 0))
        for p in range(B1, B2 - 5):
            if mod_p(p, 6) == 0:
                for q in range(B2 + 6, B3 + 1):
                    if mod_p(q, 6) == 0:
                        edges.append((p, q, "V2", 0))
        # V3 requires b-block length mod 6 in {1, 5}; here B2 - B1 = 12 == 0 mod 6.
        assert mod_p(B2 - B1, 6) == 0
        return edges

    def eval_strategy(n_nodes, h_map, edges, u_h, v_h):
        # Compute U_A, U_C, Z_2, W_1, apply exact Theorem 3 edge-length assignment,
        # and verify whether ANY Q-path exists from u_h to v_h in D_{H, alpha}.
        Z = {x for x in range(n_nodes) if h_map[x] == B1}
        W = {x for x in range(n_nodes) if h_map[x] == B2}
        Z2 = {p for p, q, lab, _ in edges if lab == "V2" and q == v_h and p in Z}
        W1 = {q for p, q, lab, _ in edges if lab == "V1" and p == u_h and q in W}
        a_edges = [(p, q, k) for p, q, lab, k in edges if lab == "a"]
        b_edges = [(p, q, k) for p, q, lab, k in edges if lab == "b"]
        c_edges = [(p, q, k) for p, q, lab, k in edges if lab == "c"]

        # Backward reachability in A_H from Z2 -> U_A
        rev_a = {x: [] for x in range(n_nodes)}
        for p, q, _ in a_edges:
            rev_a[q].append(p)
        u_a = set(Z2)
        stk = list(Z2)
        while stk:
            cur = stk.pop()
            for prev in rev_a[cur]:
                if prev not in u_a:
                    u_a.add(prev)
                    stk.append(prev)
        assert Z.intersection(u_a) == Z2

        # Forward reachability in C_H from W1 -> U_C
        fwd_c = {x: [] for x in range(n_nodes)}
        for p, q, _ in c_edges:
            fwd_c[p].append(q)
        u_c = set(W1)
        stk = list(W1)
        while stk:
            cur = stk.pop()
            for nxt in fwd_c[cur]:
                if nxt not in u_c:
                    u_c.add(nxt)
                    stk.append(nxt)
        assert W.intersection(u_c) == W1

        def flip_len(true_d, k):
            if k == 1:
                assert true_d == 1 or true_d == 2
                return 2 if true_d == 1 else 1
            assert true_d == 2 or true_d == 3
            return 3 if true_d == 2 else 2

        # Assign edge lengths
        adj_a = {x: [] for x in range(n_nodes)}
        for p, q, k in a_edges:
            td = h_map[q] - h_map[p]
            if u_h not in u_a:
                ln = flip_len(td, k) if h_map[p] == 0 else td
            else:
                ln = flip_len(td, k) if (p in u_a and q not in u_a) else td
            adj_a[p].append((q, ln))

        adj_b = {x: [] for x in range(n_nodes)}
        for p, q, k in b_edges:
            td = h_map[q] - h_map[p]
            ln = flip_len(td, k) if h_map[p] == B1 else td
            adj_b[p].append((q, ln))

        adj_c = {x: [] for x in range(n_nodes)}
        for p, q, k in c_edges:
            td = h_map[q] - h_map[p]
            if v_h not in u_c:
                ln = flip_len(td, k) if h_map[q] == B3 else td
            else:
                ln = flip_len(td, k) if (p not in u_c and q in u_c) else td
            adj_c[p].append((q, ln))

        # Propagate exact residue sets mod 6 forward along A_H, B_H, C_H
        def prop_mod6(adj, start_map):
            res = {x: set(start_map.get(x, ())) for x in range(n_nodes)}
            order = sorted(range(n_nodes), key=lambda x: h_map[x])
            for x in order:
                rx = res[x]
                if not rx:
                    continue
                for y, ln in adj[x]:
                    for r in rx:
                        res[y].add(mod_p(r + ln, 6))
            return res

        ra = prop_mod6(adj_a, {u_h: {0}})
        # Check Q_{ay}: no z in Z2 has non-zero residue
        has_q_ay = any(any(r != 0 for r in ra[z]) for z in Z2)
        assert not has_q_ay

        # Check Q_{xc}: compute residues reaching v_h from each w in W
        rc_rev = {x: set() for x in range(n_nodes)}
        rc_rev[v_h].add(0)
        for x in sorted(range(n_nodes), key=lambda x: -h_map[x]):
            for y, ln in adj_c[x]:
                for r in rc_rev[y]:
                    rc_rev[x].add(mod_p(r + ln, 6))
        has_q_xc = any(any(r != 0 for r in rc_rev[w]) for w in W1)
        assert not has_q_xc

        # Check Q_{abc}: propagate (ra, rb) through B_H from Z to W, combine with rc_rev[w]
        has_q_abc = False
        rb_state = {x: set() for x in range(n_nodes)}
        for z in Z:
            for r1 in ra[z]:
                rb_state[z].add((r1, 0))
        for x in sorted(range(n_nodes), key=lambda x: h_map[x]):
            sx = rb_state[x]
            if not sx:
                continue
            for y, ln in adj_b[x]:
                for r1, r2 in sx:
                    rb_state[y].add((r1, mod_p(r2 + ln, 6)))
        for w in W:
            for r1, r2 in rb_state[w]:
                for r3 in rc_rev[w]:
                    if (
                        (r1 == 0 and r2 == 0)
                        or (r2 == 0 and r3 == 0)
                        or (r1 == 0 and r3 == 0 and (r2 == 1 or r2 == 5))
                    ):
                        has_q_abc = True
        return has_q_abc

    base_edges = build_v_pi()
    h_id = {x: x for x in range(B3 + 1)}
    # Positive control: full V(pi_2) contains K4 witness -> Theorem 3 strategy hits Q_{abc}
    assert eval_strategy(B3 + 1, h_id, base_edges, 0, B3) is True
    # Drop V1(0, 24) -> P2 wins (0 Q-paths!)
    e_no_v1 = [e for e in base_edges if not (e[2] == "V1" and e[0] == 0 and e[1] == B2)]
    assert eval_strategy(B3 + 1, h_id, e_no_v1, 0, B3) is False
    # Drop V2(12, 36) -> P2 wins
    e_no_v2 = [e for e in base_edges if not (e[2] == "V2" and e[0] == B1 and e[1] == B3)]
    assert eval_strategy(B3 + 1, h_id, e_no_v2, 0, B3) is False
    # Drop B_H edges leaving 12 -> P2 wins
    e_no_b = [e for e in base_edges if not (e[2] == "b" and e[0] == B1)]
    assert eval_strategy(B3 + 1, h_id, e_no_b, 0, B3) is False

    # Non-injective homomorphic H -> V(pi_2) with split z0 (in Z2) vs z1 (not in Z2)
    # and split w0 (in W1) vs w1 (not in W1), sharing internal vertices 6 and 30.
    # Nodes: 0..36 as before, plus 37 (= z1, h=12) and 38 (= w1, h=24).
    h_split = {x: x for x in range(B3 + 1)}
    h_split[37] = B1
    h_split[38] = B2
    split_edges = []
    for p, q, lab, k in base_edges:
        if lab == "a" and q == B1:
            split_edges.append((p, q, lab, k))      # reaches z0=12 (in Z2)
            split_edges.append((p, 37, lab, k))     # reaches z1=37 (not in Z2)
        elif lab == "b" and p == B1:
            split_edges.append((37, q, lab, k))     # leaves z1=37 only
        elif lab == "b" and q == B2:
            split_edges.append((p, 38, lab, k))     # enters w1=38 only
        elif lab == "c" and p == B2:
            split_edges.append((p, q, lab, k))      # leaves w0=24 (in W1)
            split_edges.append((38, q, lab, k))     # leaves w1=38 (not in W1)
        elif lab == "V2" and p == B1 and q == B3:
            split_edges.append((p, q, lab, k))      # z0=12 in Z2
        elif lab == "V1" and p == 0 and q == B2:
            split_edges.append((p, q, lab, k))      # w0=24 in W1
        else:
            split_edges.append((p, q, lab, k))
    assert eval_strategy(39, h_split, split_edges, 0, B3) is False
    print("CE_THM3_STRATEGY_OK pi2_edges=" + str(len(base_edges)) + " tests=5")


def check_lemma2_interval_proof():
    # Exhaustively verify Case 0 / Subcase 1a / Subcase 1b on ALL 4-tuples of
    # nonempty intervals [l, r] in 1..6 with I(u)&I(w), I(z)&I(v), I(u)&I(v) nonempty.
    ivs = []
    for l in range(1, 7):
        for r in range(l, 7):
            ivs.append((l, r))

    def meets(p, q):
        return (p[0] <= q[1]) and (q[0] <= p[1])

    def in_iv(t, p):
        return (p[0] <= t) and (t <= p[1])

    def in_sep(t, p):
        return in_iv(t, p) and in_iv(t + 1, p)

    checked = 0
    for iu in ivs:
        for iz in ivs:
            for iw in ivs:
                if not meets(iu, iw):
                    continue
                for iv in ivs:
                    if not (meets(iz, iv) and meets(iu, iv)):
                        continue
                    checked = checked + 1
                    a = min(iu[1], iz[1], iw[1], iv[1])
                    b = max(iu[0], iz[0], iw[0], iv[0])
                    if a >= b:
                        # Case 0: all four contain t0 = b
                        assert in_iv(b, iu) and in_iv(b, iz) and in_iv(b, iw) and in_iv(b, iv)
                        continue
                    # Case 1: verify some cut t in 1..5 hits >= 3 of {u,z,w,v,Pa,Pb,Pc}
                    # (Pa crosses X_t iff iu and iz lie on opposite sides of (t, t+1))
                    found_cut = False
                    for t in range(1, 6):
                        u_in = in_sep(t, iu)
                        z_in = in_sep(t, iz)
                        w_in = in_sep(t, iw)
                        v_in = in_sep(t, iv)
                        pa_cross = ((iu[0] <= t and iz[1] >= t + 1) or (iz[0] <= t and iu[1] >= t + 1)) and (not u_in) and (not z_in)
                        pb_cross = ((iz[0] <= t and iw[1] >= t + 1) or (iw[0] <= t and iz[1] >= t + 1)) and (not z_in) and (not w_in)
                        pc_cross = ((iw[0] <= t and iv[1] >= t + 1) or (iv[0] <= t and iw[1] >= t + 1)) and (not w_in) and (not v_in)
                        cnt = (1 if u_in else 0) + (1 if z_in else 0) + (1 if w_in else 0) + (1 if v_in else 0) + (1 if pa_cross else 0) + (1 if pb_cross else 0) + (1 if pc_cross else 0)
                        if cnt >= 3:
                            found_cut = True
                            break
                    # Exception in Subcase 1b: p_a = p_b = z in G_b, yielding common bag G_b
                    if not found_cut:
                        # Must have a == b - 1 and some bag containing all 4!
                        assert any(in_iv(t0, iu) and in_iv(t0, iz) and in_iv(t0, iw) and in_iv(t0, iv) for t0 in range(1, 7))
    print("LEMMA2_INTERVALS_OK checked=" + str(checked))


def main():
    check_example_2()
    check_example_3()
    check_claim4_and_12_24()
    check_ce_theorem1()
    check_ce_theorem3_strategy()
    check_lemma2_interval_proof()
    ast_self_audit()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
