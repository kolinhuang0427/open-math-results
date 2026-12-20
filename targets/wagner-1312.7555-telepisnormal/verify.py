"""Pure-stdlib exact verifier for targets/wagner-1312.7555-telepisnormal.

Disproves Wagner's Conjecture 8 (arXiv:1312.7555v3; Discrete Math. 338:107-109,
2015, label telepisnormal): "For any diameter 2 graph G, we have c(G) = c_T(G)."

Constructs the 33-vertex, 153-edge split-apex Mycielskian G of GQ(2,2) = KG(6,2)
with apex coloring (a + b) mod 3 and checks:
  1. Simple undirected graph, |V|=33, |E|=153, degrees {12} on H, {7} on S, {7} on Z.
  2. Exact diameter 2 (non-complete, and every pair of vertices has distance <= 2).
  3. c_T(G) = 2:
       - no 1-trap (even no single cop c != r covers N[r]), so c_T(G) >= 2;
       - explicit 2-round winning strategy with 2 distinct cops never jumping on r,
         allowing the robber to remain stationary, catching every move in N[r].
  4. c(G) >= 3:
       - computes greatest fixed point (S_cop, S_rob) over all 561 unordered cop
         pairs (including coincident cops) and all 33 robber vertices, then
         independently verifies all four evasion-closure axioms in a single pass
         for both standard passive robber (N[r]) and active robber (N(r)).
  5. AST self-audit: zero floats, zero complex literals, zero ast.Div, zero
     ast.Pow/pow, pure stdlib imports only.
"""

import ast
import itertools
import os
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "itertools", "os", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    raise AssertionError(f"disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root not in allowed_imports:
                raise AssertionError(f"disallowed import-from: {node.module}")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"disallowed numeric literal: {node.value!r}")
        elif isinstance(node, ast.Div):
            raise AssertionError("disallowed ast.Div")
        elif isinstance(node, ast.Pow):
            raise AssertionError("disallowed ast.Pow")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("pow", "float", "complex"):
                raise AssertionError(f"disallowed call: {node.func.id}")
            if isinstance(node.func, ast.Attribute) and node.func.attr in ("pow",):
                raise AssertionError(f"disallowed method call: {node.func.attr}")


def build_graph():
    pairs6 = list(itertools.combinations(range(6), 2))
    assert len(pairs6) == 15
    colors = [(a + b) % 3 for a, b in pairs6]
    assert [colors.count(c) for c in range(3)] == [5, 5, 5]

    n = 33
    adj = [0] * n
    # H: 0..14 (KG(6,2))
    for i in range(15):
        a1, b1 = pairs6[i]
        for j in range(i + 1, 15):
            a2, b2 = pairs6[j]
            if a1 != a2 and a1 != b2 and b1 != a2 and b1 != b2:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
                # S: 15..29 (shadow s(i) adjacent to N_H(i), no edge i--s(i))
                adj[15 + i] |= 1 << j
                adj[j] |= 1 << (15 + i)
                adj[15 + j] |= 1 << i
                adj[i] |= 1 << (15 + j)

    # Z: 30, 31, 32 (triangle K_3, each shadow s(i) attached to apex 30 + colors[i])
    for i in range(15):
        ap = 30 + colors[i]
        adj[15 + i] |= 1 << ap
        adj[ap] |= 1 << (15 + i)
    for c1 in range(3):
        for c2 in range(c1 + 1, 3):
            adj[30 + c1] |= 1 << (30 + c2)
            adj[30 + c2] |= 1 << (30 + c1)

    return n, pairs6, colors, adj


def check_structure_and_diam2(n, adj):
    all_v = (1 << n) - 1
    edge_sum = 0
    for i in range(n):
        assert ((adj[i] >> i) & 1) == 0, f"self-loop at {i}"
        for j in range(n):
            assert ((adj[i] >> j) & 1) == ((adj[j] >> i) & 1), f"asymmetry {i},{j}"
        edge_sum += adj[i].bit_count()
    assert edge_sum == 2 * 153, f"expected 153 edges, got sum={edge_sum}"

    assert {adj[i].bit_count() for i in range(15)} == {12}
    assert {adj[i].bit_count() for i in range(15, 30)} == {7}
    assert {adj[i].bit_count() for i in range(30, 33)} == {7}

    # Not complete
    assert ((adj[0] >> 30) & 1) == 0
    # Every pair at distance <= 2
    for i in range(n):
        reach = (1 << i) | adj[i]
        mask = adj[i]
        while mask:
            lsb = mask & -mask
            u = lsb.bit_length() - 1
            reach |= adj[u]
            mask ^= lsb
        assert reach == all_v, f"vertex {i} cannot reach all vertices in <= 2 steps"


def check_teleporting_cop_number_eq_2(n, colors, adj):
    closed = [adj[i] | (1 << i) for i in range(n)]
    all_v = (1 << n) - 1

    # Lower bound c_T(G) >= 2: no 1-trap (and no dominating vertex)
    max_single_cov = 0
    for r in range(n):
        for c in range(n):
            if c == r:
                continue
            cov_r = closed[r] & closed[c]
            if cov_r.bit_count() > max_single_cov:
                max_single_cov = cov_r.bit_count()
            assert (closed[r] & ~closed[c]) != 0, f"{r} is a 1-trap via {c}"

    # Verify explicit 2-round winning strategy from every starting vertex r0 in V:
    def move_for(r):
        if 15 <= r < 30:
            u = r - 15
            return (30 + colors[u], u)
        if r < 15:
            # First neighbor in H (exists since deg_H = 6)
            h_nbrs = adj[r] & ((1 << 15) - 1)
            assert h_nbrs != 0
            x = (h_nbrs & -h_nbrs).bit_length() - 1
            return (15 + x, 15 + r)
        c = r - 30
        return (30 + ((c + 1) % 3), 30 + ((c + 2) % 3))

    for r0 in range(n):
        a, b = move_for(r0)
        assert a != b, f"cops not distinct for {r0}"
        assert a != r0 and b != r0, f"cop jumped onto robber at {r0}"
        cov = closed[a] | closed[b]
        # Check open-neighborhood strength too: every r1 in N[r0] \ {a, b} is either
        # in N(a) | N(b) (caught immediately) or strictly in S (15..29) and caught in round 2.
        rem = closed[r0] & ~cov
        if 15 <= r0 < 30:
            assert rem == 0, f"shadow {r0} not caught in 1 round"
        else:
            # Verify any escaping r1 is in S and caught in round 2
            x = rem
            while x:
                lsb = x & -x
                r1 = lsb.bit_length() - 1
                x ^= lsb
                assert 15 <= r1 < 30, f"non-shadow escape {r1} from {r0}"
                a2, b2 = move_for(r1)
                assert a2 != b2 and a2 != r1 and b2 != r1
                assert (closed[r1] & ~(closed[a2] | closed[b2])) == 0
        # Also confirm strict open-neighborhood capture on the covered vertices
        open_or_on = adj[a] | adj[b] | (1 << a) | (1 << b)
        assert open_or_on == cov

    # Independent fixed-point confirmation of c_T(G) <= 2 (all distinct pairs)
    pairs = [(a, b, closed[a] | closed[b]) for a in range(n) for b in range(a + 1, n)]
    win = 0
    rounds = 0
    while win != all_v:
        rounds += 1
        new_win = win
        rem = all_v ^ win
        while rem:
            lsb = rem & -rem
            r = lsb.bit_length() - 1
            rem ^= lsb
            need = closed[r] & ~win
            for a, b, cov in pairs:
                if a != r and b != r and (need & ~cov) == 0:
                    new_win |= lsb
                    break
        assert new_win != win, "c_T fixed point stalled"
        win = new_win
    assert rounds == 2
    return max_single_cov, rounds


def check_cop_number_ge_3(n, adj, rob_must_move):
    closed = [adj[i] | (1 << i) for i in range(n)]
    rob_moves = adj if rob_must_move else closed
    all_v = (1 << n) - 1

    # All unordered cop pairs (a, b) with 0 <= a <= b < n (allows coincident cops)
    p_list = [(a, b) for a in range(n) for b in range(a, n)]
    num_p = len(p_list)
    assert num_p == 561
    pid = {p: i for i, p in enumerate(p_list)}

    c_moves = []
    for a, b in p_list:
        na = []
        mask = closed[a]
        while mask:
            lsb = mask & -mask
            na.append(lsb.bit_length() - 1)
            mask ^= lsb
        nb = []
        mask = closed[b]
        while mask:
            lsb = mask & -mask
            nb.append(lsb.bit_length() - 1)
            mask ^= lsb
        dst = set()
        for u in na:
            for v in nb:
                dst.add(pid[(u, v) if u <= v else (v, u)])
        c_moves.append(tuple(sorted(dst)))

    # Greatest fixed point for robber evasion:
    #   safe_cop[p] = {r : r not in N[p] and forall p' in M_C(p), r in safe_rob[p']}
    #   safe_rob[p] = {r : r not in {a,b} and exists r' in M_R(r) with r' in safe_cop[p]}
    # Equivalently compute least fixed point of cop-winning sets win_cop, win_rob.
    win_rob = [(1 << a) | (1 << b) for a, b in p_list]
    win_cop = [closed[a] | closed[b] for a, b in p_list]
    iters = 0
    changed = True
    while changed:
        iters += 1
        changed = False
        for p in range(num_p):
            wc = win_cop[p]
            new_wr = win_rob[p]
            rem = all_v ^ new_wr
            while rem:
                lsb = rem & -rem
                r = lsb.bit_length() - 1
                rem ^= lsb
                if (rob_moves[r] & ~wc) == 0:
                    new_wr |= lsb
            if new_wr != win_rob[p]:
                win_rob[p] = new_wr
                changed = True
        for p in range(num_p):
            new_wc = win_cop[p]
            for p2 in c_moves[p]:
                new_wc |= win_rob[p2]
            if new_wc != win_cop[p]:
                win_cop[p] = new_wc
                changed = True

    safe_cop = [all_v ^ wc for wc in win_cop]
    safe_rob = [all_v ^ wr for wr in win_rob]

    # Independent single-pass verification of all 4 closure axioms on (safe_cop, safe_rob)
    min_safe = n + 1
    tot_safe_cop = 0
    tot_safe_rob = 0
    for p, (a, b) in enumerate(p_list):
        sc = safe_cop[p]
        sr = safe_rob[p]
        cnt_sc = sc.bit_count()
        tot_safe_cop += cnt_sc
        tot_safe_rob += sr.bit_count()
        # Axiom 4: every initial cop pair admits a safe robber starting vertex
        assert cnt_sc >= 1, f"cop pair {(a, b)} has no safe robber start"
        if cnt_sc < min_safe:
            min_safe = cnt_sc
        # Axiom 1: safe_cop[p] is disjoint from closed[a] | closed[b]
        assert (sc & (closed[a] | closed[b])) == 0, f"axiom 1 failed at {(a, b)}"
        # Axiom 2: for every legal cop move p' in M_C(p), safe_cop[p] <= safe_rob[p']
        for p2 in c_moves[p]:
            assert (sc & ~safe_rob[p2]) == 0, f"axiom 2 failed at {p} -> {p2}"
        # Axiom 3: safe_rob[p] excludes {a, b} and every r in safe_rob[p] has r' in M_R(r) cap safe_cop[p]
        assert (sr & ((1 << a) | (1 << b))) == 0, f"axiom 3a failed at {(a, b)}"
        mask = sr
        while mask:
            lsb = mask & -mask
            r = lsb.bit_length() - 1
            mask ^= lsb
            assert (rob_moves[r] & sc) != 0, f"axiom 3b failed at {(a, b)}, r={r}"

    return iters, min_safe, tot_safe_cop, tot_safe_rob, num_p * n


def main():
    ast_self_audit(os.path.abspath(__file__))
    n, pairs6, colors, adj = build_graph()
    check_structure_and_diam2(n, adj)
    max_single_cov, ct_rounds = check_teleporting_cop_number_eq_2(n, colors, adj)
    res_passive = check_cop_number_ge_3(n, adj, rob_must_move=False)
    res_active = check_cop_number_ge_3(n, adj, rob_must_move=True)

    print("AST self-audit: PASS (pure stdlib, zero float/complex/Div/Pow/pow)")
    print(f"Graph G: n={n}, edges=153, deg(H)=12, deg(S)=7, deg(Z)=7, diam(G)=2")
    print(f"Colors (a+b mod 3): counts={[colors.count(c) for c in range(3)]}")
    print(f"c_T(G) = 2: no 1-trap (max |N[r] cap N[c]| = {max_single_cov}), explicit win in {ct_rounds} rounds")
    print(
        f"c(G) >= 3 [passive N[r]]: iters={res_passive[0]}, min_safe={res_passive[1]}, "
        f"|S_cop|={res_passive[2]}/{res_passive[4]}, |S_rob|={res_passive[3]}/{res_passive[4]}"
    )
    print(
        f"c(G) >= 3 [active  N(r)]: iters={res_active[0]}, min_safe={res_active[1]}, "
        f"|S_cop|={res_active[2]}/{res_active[4]}, |S_rob|={res_active[3]}/{res_active[4]}"
    )
    print("DISPROVED: arXiv:1312.7555v3 Conjecture 8 (telepisnormal) -- c_T(G) = 2 < 3 <= c(G)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
