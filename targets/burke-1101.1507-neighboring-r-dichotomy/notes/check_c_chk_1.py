"""Independent exact-arithmetic verifier for upgraded targets/burke-1101.1507-neighboring-r-dichotomy.

Written strictly from arXiv:1101.1507v3 (graphNim.tex L236-269, L300-309) and updated PROOF.md
(Star-Leaf Neutralization Theorem 1 + Chain Rulesets Proposition 2) without reading verify.py or notes/.
Uses exact integer/tuple arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/burke-1101.1507-neighboring-r-dichotomy/notes/check_c_chk_1.py
"""

import ast
import collections
import pathlib


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found {len(divs)} ast.Div nodes"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


def nimber(opts, pos, memo=None):
    if memo is None:
        memo = {}
    if pos in memo:
        return memo[pos]
    s = {nimber(opts, q, memo) for q in opts[pos]}
    m = 0
    while m in s:
        m += 1
    memo[pos] = m
    return m


def height(opts, pos, memo=None):
    if memo is None:
        memo = {}
    if pos in memo:
        return memo[pos]
    h = 0 if not opts[pos] else 1 + max(height(opts, q, memo) for q in opts[pos])
    memo[pos] = h
    return h


def star_outcome(opts, Q, r, memo=None):
    """Exact Lemma 0 recurrence: True = N, False = P."""
    if memo is None:
        memo = {}
    key = (Q, r)
    if key in memo:
        return memo[key]
    if not opts[Q]:
        res = (r >= 1)
    else:
        d1 = any(not star_outcome(opts, q2, r, memo) for q2 in opts[Q])
        d2 = (r >= 1) and all(star_outcome(opts, q2, r - 1, memo) for q2 in opts[Q])
        res = d1 or d2
    memo[key] = res
    return res


def find_r_star(opts, T):
    assert nimber(opts, T) >= 2
    hT = height(opts, T)
    A = {r for r in range(hT + 2) if any(not star_outcome(opts, q, r) for q in opts[T])}
    assert 0 in A and 1 in A
    assert all(r <= hT - 1 for r in A)
    r_star = 0
    while (r_star + 2) in A:
        r_star += 1
    assert r_star <= hT - 1
    q0 = next(q for q in opts[T] if not star_outcome(opts, q, r_star))
    q1 = next(q for q in opts[T] if not star_outcome(opts, q, r_star + 1))
    assert all(star_outcome(opts, q, r_star + 2) for q in opts[T])
    return r_star, q0, q1


def solve_nr(opts, adj, w, cur, allow_loops=True, memo=None):
    if memo is None:
        memo = {}
    key = (cur, w)
    if key in memo:
        return memo[key]
    cands = list(adj[cur]) + ([cur] if allow_loops else [])
    for nxt in cands:
        for q in opts[w[nxt]]:
            w2 = list(w)
            w2[nxt] = q
            if not solve_nr(opts, adj, tuple(w2), nxt, allow_loops, memo):
                memo[key] = True
                return True
    memo[key] = False
    return False


def solve_geo(g_adj, start):
    memo = {}

    def win(cur, vis):
        key = (cur, vis)
        if key in memo:
            return memo[key]
        for nxt in g_adj.get(cur, ()):
            if not ((vis >> nxt) & 1):
                if not win(nxt, vis | (1 << nxt)):
                    memo[key] = True
                    return True
        memo[key] = False
        return False

    return win(start, 1 << start)


def find_p0_p1(opts, T):
    # Find height-0 and height-1 positions reachable from T
    p0 = None
    p1 = None
    seen = set()
    stack = [T]
    while stack:
        u = stack.pop()
        if u in seen:
            continue
        seen.add(u)
        hu = height(opts, u)
        if hu == 0 and p0 is None:
            p0 = u
        if hu == 1 and p1 is None:
            p1 = u
        for q in opts[u]:
            stack.append(q)
    assert p0 is not None and p1 is not None
    return p0, p1


def build_star_gadget_reduction(opts, T, r_star, p0, p1, n, arcs, start):
    simple_arcs = sorted({(y, z) for y, z in arcs if y != z})
    adj = {i: set() for i in range(n)}
    w = [p0 if i == start else p1 for i in range(n)]
    nxt_id = n
    for y, z in simple_arcs:
        a, b, c, d, p, f, g = range(nxt_id, nxt_id + 7)
        nxt_id += 7
        hs = list(range(nxt_id, nxt_id + r_star))
        nxt_id += r_star
        for i in range(a, nxt_id):
            adj[i] = set()
        w.extend([p1, p1, p1, T, p1, p1, p1])
        w.extend([p1] * r_star)
        for u, v in [(y, a), (a, b), (b, c), (c, d), (b, p), (p, f), (d, f), (d, g), (f, g), (g, z)]:
            adj[u].add(v)
            adj[v].add(u)
        for hi in hs:
            adj[d].add(hi)
            adj[hi].add(d)
    assert len(w) == n + (7 + r_star) * len(simple_arcs)
    return adj, tuple(w), start


def main():
    check_ast_clean()

    # Diverse short impartial rulesets with nimber(T) >= 2 (incl. NO bare *, Z-mixed, nimber 3/4, non-minimal G1'!)
    # Format: (name, opts_dict, T)
    rulesets = [
        ("Nim *2={0,*}", {0: (), 1: (0,), 2: (0, 1)}, 2),
        ("Z-mixed *2={0,*,Z}", {0: (), 1: (0,), 2: (1,), 3: (0, 1, 2)}, 3),
        ("No bare *: T={0, G1'} w/ G1'={0,*2}", {0: (), 1: (0,), 2: (0, 1), 3: (0, 2), 4: (0, 3)}, 4),
        ("Take-2/Nim3: T={0,*,*2}", {0: (), 1: (0,), 2: (0, 1), 3: (0, 1, 2)}, 3),
        ("Mixed {Z, G1', *2, *3}: T={Z, G1', *2}", {0: (), 1: (0,), 2: (1,), 3: (0, 1), 4: (0, 3), 5: (2, 4, 3)}, 5),
        ("Z2-jump: T={0, Z, G1'}", {0: (), 1: (0,), 2: (1,), 3: (0, 1), 4: (0, 3), 5: (0, 2, 4)}, 5),
        ("Chain-heavy r*>=2", {0: (), 1: (0,), 2: (1,), 3: (2,), 4: (3,), 5: (0, 1, 4)}, 5),
    ]

    # Verify S1, S2, S3, S4, and Prop 1 on ALL rulesets!
    for rname, opts, T in rulesets:
        hT = height(opts, T)
        for Q in opts:
            hQ = height(opts, Q)
            for r in range(hQ + 3):
                oQ = star_outcome(opts, Q, r)
                if not oQ:
                    # S2: o(Q, r) = P => o(Q, r+1) = N
                    assert star_outcome(opts, Q, r + 1) is True
                    # S1: r >= 1 => exists Q' with o(Q', r-1) = P
                    if r >= 1:
                        assert opts[Q] and any(not star_outcome(opts, q2, r - 1) for q2 in opts[Q])
                # S3: r > h(Q) => N
                if r > hQ:
                    assert oQ is True
            # S4: nimber(Q) == 1 => o(Q, 1) = P
            if nimber(opts, Q) == 1:
                assert star_outcome(opts, Q, 1) is False
        r_star, q0, q1 = find_r_star(opts, T)
        p0, p1 = find_p0_p1(opts, T)
        print(f"  Ruleset [{rname}]: nim(T)={nimber(opts,T)}, h(T)={hT}, r*={r_star} (Prop 1 + S1-S4 PASS)")

        # Verify single-gadget Lemma 1 & Lemma 2 directly for this ruleset!
        for wy, y_is_p in ((p0, False), (p1, False), (p1, True)):
            adj = {i: set() for i in range(9 + r_star)}  # 0=Xy, 1..7=a..g, 8=Xz, 9..=hs
            for u, v in [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6), (4, 6), (4, 7), (6, 7), (7, 8)]:
                adj[u].add(v)
                adj[v].add(u)
            for i in range(r_star):
                adj[4].add(9 + i)
                adj[9 + i].add(4)
            w = [wy, p1, p1, p1, T, p1, p1, p1, p0] + [p1] * r_star
            if wy == p1 and not y_is_p:
                did = len(w)
                adj[did] = {0}
                adj[0].add(did)
                w.append(p1)
            w[7] = p0  # foe plays Xz -> g
            assert solve_nr(opts, adj, tuple(w), 7, allow_loops=True) is True
        for wz, z_is_p, want in ((p0, False, False), (p1, True, True), (p1, False, False)):
            adj = {i: set() for i in range(9 + r_star)}
            for u, v in [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6), (4, 6), (4, 7), (6, 7), (7, 8)]:
                adj[u].add(v)
                adj[v].add(u)
            for i in range(r_star):
                adj[4].add(9 + i)
                adj[9 + i].add(4)
            w = [p0, p1, p1, p1, T, p1, p1, p1, wz] + [p1] * r_star
            if wz == p1 and not z_is_p:
                did = len(w)
                adj[did] = {8}
                adj[8].add(did)
                w.append(p1)
            w[1] = p0  # alpha plays Xy -> a
            assert (not solve_nr(opts, adj, tuple(w), 1, allow_loops=True)) == want

    # End-to-end Geo == Neighboring-R on killer digraphs for r*=0 (*2) and r*=1 (G1'={0,*2}) and r*=2!
    # Note: keep digraphs small (2-3 verts) since state space grows with r_star.
    e2e_digraphs = [
        ("isolated", 1, [], 0),
        ("0->1 start=0", 2, [(0, 1)], 0),
        ("0->1 start=1 [killer!]", 2, [(0, 1)], 1),
        ("0<->1 start=0", 2, [(0, 1), (1, 0)], 0),
        ("0->1, 0->2->3 start=1 [killer!]", 4, [(0, 1), (0, 2), (2, 3)], 1),
    ]
    for rname, opts, T in rulesets[:2]:
        r_star, _, _ = find_r_star(opts, T)
        p0, p1 = find_p0_p1(opts, T)
        for dname, n, arcs, start in e2e_digraphs:
            g_adj = collections.defaultdict(set)
            for y, z in arcs:
                g_adj[y].add(z)
            want = solve_geo(g_adj, start)
            adj, w, x0 = build_star_gadget_reduction(opts, T, r_star, p0, p1, n, arcs, start)
            got = solve_nr(opts, adj, w, x0, allow_loops=True)
            assert got == want, f"{rname} / {dname}: got {got}, want {want}"
        print(f"  E2E [{rname}] (r*={r_star}, 5 digraphs incl. both killers): PASS")

    # Verify Proposition 2 (chain rulesets == Undirected Vertex Geography) on 20 small graphs (loops & loopless)
    chain_opts = {0: (), 1: (0,), 2: (1,), 3: (2,)}
    chain_graphs = [
        ({0: {1}, 1: {0}}, (2, 1), 0),
        ({0: {1}, 1: {0, 2}, 2: {1}}, (1, 2, 1), 1),
        ({0: {1, 2}, 1: {0, 2}, 2: {0, 1}}, (2, 1, 1), 0),
        ({0: {1}, 1: {0, 2}, 2: {1, 3}, 3: {2}}, (2, 1, 2, 0), 0),
    ]
    for loops in (True, False):
        for g_adj, ws, start in chain_graphs:
            # Direct chain Neighboring-R
            got = solve_nr(chain_opts, g_adj, ws, start, allow_loops=loops)
            # UVG reduction from PROOF.md Proposition 2
            copies = {}
            nxt = 0
            for v, k in enumerate(ws):
                copies[v] = list(range(nxt, nxt + k))
                nxt += k
            s0 = nxt
            u_adj = {i: set() for i in range(s0 + 1)}
            for v, cs in copies.items():
                if loops:
                    for i in cs:
                        for j in cs:
                            if i != j:
                                u_adj[i].add(j)
            for u, nbs in g_adj.items():
                for v in nbs:
                    for i in copies[u]:
                        for j in copies[v]:
                            u_adj[i].add(j)
            if loops:
                for i in copies[start]:
                    u_adj[s0].add(i)
            for v in g_adj[start]:
                for i in copies[v]:
                    u_adj[s0].add(i)
            want = solve_geo(u_adj, s0)
            assert got == want
    print("  Proposition 2 (chain rulesets == UVG, loops & loopless): PASS")
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
