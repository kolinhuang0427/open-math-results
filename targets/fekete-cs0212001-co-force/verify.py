#!/usr/bin/env python3
"""Pure-stdlib, zero-float, zero-div, AST-audited verifier for the
disproof of Conjecture co:force in Fekete, Fleischer, Fraenkel, and Schmitt,
arXiv:cs/0212001v1 (Theoretical Computer Science 313:377-392, 2004).

Verifies for the 11-vertex, 5-customer tree T:
  edges = (0,1),(0,2),(0,3),(1,4),(2,5),(3,6),(4,7),(5,8),(6,9),(7,10)
  V_C   = {4, 6, 8, 9, 10}
  v_I   = 1,  v_II = 5   (and also v_I = 7, v_II = 5)
under BOTH no-passing and passing rules:
  1. T is a tree (connected, acyclic, |E| = |V| - 1), V_C subset V, disjoint from starts.
  2. Exact backward-induction reachability solver proves neither Player I nor
     Player II can force a win or a tie (finite play ending with >= half of V_C).
  3. Independent explicit invariant-certificate verifier checks closed sets D_I
     (avoiding II winning or tying) and D_II (avoiding I winning or tying):
       - start state is in D_P,
       - every terminal state (rem empty) in D_P is a strict win for P,
       - every P-turn state in D_P has at least one legal move into D_P,
       - every opponent-turn state in D_P has ALL legal moves into D_P.
  4. Sanity check on Theorem th:q.wins (9 vertices, 3 customers, II wins from (0,0))
     and Theorem th:draw (10 vertices, 3 customers, forced draw from (0,0)) from
     arXiv:cs/0212001v1 (q.wins.eps and draw.eps).
  5. Prints key human-readable branch classifications along the 4-cycle draw loop.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.BitAnd, ast.BitOr, ast.BitXor, ast.LShift, ast.RShift)
    banned_calls = {"float", "complex", "pow", "divmod", "round", "eval", "exec", "compile", "__import__", "getattr", "setattr", "delattr"}
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, ("banned_import", alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(("banned_import_from", node.module))
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), ("banned_float_or_complex", node.value)
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_ops), ("banned_binop", type(node.op))
        elif isinstance(node, ast.AugAssign):
            raise AssertionError(("banned_augassign", type(node.op)))
        elif isinstance(node, ast.UnaryOp):
            assert not isinstance(node.op, ast.Invert), "banned_invert"
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, ("banned_call", node.func.id)
    return node_count


def is_tree(n, edges):
    if len(edges) != n - 1:
        return False
    adj = [set() for _ in range(n)]
    for a, b in edges:
        if a == b or a < 0 or b < 0 or a >= n or b >= n:
            return False
        if b in adj[a]:
            return False
        adj[a].add(b)
        adj[b].add(a)
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == n


def build_adj(n, edges, allow_pass):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    if allow_pass:
        for i in range(n):
            adj[i].add(i)
    return tuple(tuple(sorted(s)) for s in adj)


def all_subsets(items):
    subs = [frozenset()]
    for x in sorted(items):
        extra = [s.union({x}) for s in subs]
        subs = subs + extra
    by_size = {}
    for s in subs:
        sz = len(s)
        if sz not in by_size:
            by_size[sz] = []
        by_size[sz].append(s)
    return by_size


def step_state(rem, d, t, u1, u2, v):
    if v in rem:
        nrem = rem.difference({v})
        nd = d + 1 if t == 0 else d - 1
    else:
        nrem = rem
        nd = d
    if t == 0:
        return (1, v, u2, nrem, nd)
    return (0, u1, v, nrem, nd)


def solve_reachability(n, adj, custs, target_is_I, strict_win):
    """Return dict (rem, d) -> frozenset of (t, u1, u2) from which target player
    can force FINITE termination meeting the target (win if strict_win else win-or-tie)."""
    k = len(custs)
    by_size = all_subsets(custs)
    win = {}
    for sz in range(k + 1):
        cap = k - sz
        for rem in by_size[sz]:
            d = -cap
            while d <= cap:
                if sz == 0:
                    if target_is_I:
                        ok = (d > 0) if strict_win else (d >= 0)
                    else:
                        ok = (d < 0) if strict_win else (d <= 0)
                    if ok:
                        win[(rem, d)] = frozenset(
                            (t, u1, u2) for t in (0, 1) for u1 in range(n) for u2 in range(n)
                        )
                    else:
                        win[(rem, d)] = frozenset()
                    d = d + 2
                    continue
                states = []
                for t in (0, 1):
                    for u1 in range(n):
                        if u1 in rem:
                            continue
                        for u2 in range(n):
                            if u2 in rem:
                                continue
                            states.append((t, u1, u2))
                W = set()
                changed = True
                while changed:
                    changed = False
                    for s in states:
                        if s in W:
                            continue
                        t, u1, u2 = s
                        my_turn = (target_is_I and t == 0) or ((not target_is_I) and t == 1)
                        nbrs = adj[u1] if t == 0 else adj[u2]
                        if my_turn:
                            hit = False
                            for v in nbrs:
                                nt, nu1, nu2, nrem, nd = step_state(rem, d, t, u1, u2, v)
                                if nrem == rem:
                                    if (nt, nu1, nu2) in W:
                                        hit = True
                                        break
                                else:
                                    if (nt, nu1, nu2) in win[(nrem, nd)]:
                                        hit = True
                                        break
                            if hit:
                                W.add(s)
                                changed = True
                        else:
                            all_ok = True
                            for v in nbrs:
                                nt, nu1, nu2, nrem, nd = step_state(rem, d, t, u1, u2, v)
                                if nrem == rem:
                                    if (nt, nu1, nu2) not in W:
                                        all_ok = False
                                        break
                                else:
                                    if (nt, nu1, nu2) not in win[(nrem, nd)]:
                                        all_ok = False
                                        break
                            if all_ok:
                                W.add(s)
                                changed = True
                win[(rem, d)] = frozenset(W)
                d = d + 2
    return win


def extract_and_verify_invariant(n, adj, start_state, bad_win, my_t):
    """Build a closed strategy invariant D avoiding bad_win from start_state,
    then verify every closure axiom independently."""
    assert (start_state[0], start_state[1], start_state[2]) not in bad_win[(start_state[3], start_state[4])]
    D = {start_state}
    queue = [start_state]
    head = 0
    while head < len(queue):
        st = queue[head]
        head = head + 1
        t, u1, u2, rem, d = st
        if len(rem) == 0:
            continue
        nbrs = adj[u1] if t == 0 else adj[u2]
        safe_next = []
        for v in nbrs:
            nst = step_state(rem, d, t, u1, u2, v)
            if (nst[0], nst[1], nst[2]) not in bad_win[(nst[3], nst[4])]:
                safe_next.append(nst)
            elif t != my_t:
                raise AssertionError(("opponent_escapes_to_bad", st, nst))
        if t == my_t:
            assert len(safe_next) >= 1, ("no_safe_move", st)
            # Pick a single deterministic witness move (preferring keeping customers to keep D compact).
            safe_next.sort(key=lambda x: (-len(x[3]), x[1], x[2], x[4]))
            chosen = [safe_next[0]]
        else:
            chosen = safe_next
        for nst in chosen:
            if nst not in D:
                D.add(nst)
                queue.append(nst)

    # Independent closure verification (does NOT reference bad_win at all!).
    assert start_state in D
    term_wins = 0
    for st in D:
        t, u1, u2, rem, d = st
        assert u1 not in rem and u2 not in rem
        if len(rem) == 0:
            if my_t == 0:
                assert d > 0, ("bad_terminal_for_I", st)
            else:
                assert d < 0, ("bad_terminal_for_II", st)
            term_wins = term_wins + 1
            continue
        nbrs = adj[u1] if t == 0 else adj[u2]
        assert len(nbrs) >= 1
        if t == my_t:
            found = False
            for v in nbrs:
                if step_state(rem, d, t, u1, u2, v) in D:
                    found = True
                    break
            assert found, ("missing_P_move", st)
        else:
            for v in nbrs:
                assert step_state(rem, d, t, u1, u2, v) in D, ("uncovered_opp_move", st, v)
    return len(D), term_wins


def classify(wI_nt, wII_nt, wI_win, wII_win, t, u1, u2, rem, d):
    s = (t, u1, u2)
    key = (rem, d)
    if s in wI_win[key]:
        return "I_WIN"
    if s in wII_win[key]:
        return "II_WIN"
    if s in wI_nt[key]:
        return "I_TIE"
    if s in wII_nt[key]:
        return "II_TIE"
    return "DRAW"


def main():
    nodes = ast_self_audit(__file__)

    # Sanity check 1: Theorem th:q.wins (cs/0212001, q.wins.eps)
    e_qw = [(0, 1), (1, 3), (0, 2), (2, 4), (3, 5), (5, 6), (6, 4), (4, 8), (8, 7), (7, 3)]
    c_qw = frozenset([3, 6, 8])
    adj_qw = build_adj(9, e_qw, False)
    wII_qw = solve_reachability(9, adj_qw, c_qw, False, True)
    assert (0, 0, 0) in wII_qw[(c_qw, 0)], "sanity_q_wins_failed"

    # Sanity check 2: Theorem th:draw (cs/0212001, draw.eps)
    e_dr = e_qw + [(1, 9), (9, 2), (0, 9)]
    adj_dr = build_adj(10, e_dr, False)
    wI_dr = solve_reachability(10, adj_dr, c_qw, True, False)
    wII_dr = solve_reachability(10, adj_dr, c_qw, False, False)
    assert (0, 0, 0) not in wI_dr[(c_qw, 0)] and (0, 0, 0) not in wII_dr[(c_qw, 0)], "sanity_draw_failed"

    # Counterexample tree T to Conjecture co:force (arXiv:cs/0212001v1, final.tex:681-684)
    n = 11
    edges = [(0, 1), (0, 2), (0, 3), (1, 4), (2, 5), (3, 6), (4, 7), (5, 8), (6, 9), (7, 10)]
    custs = frozenset([4, 6, 8, 9, 10])
    assert is_tree(n, edges), "not_a_tree"
    assert custs.issubset(range(n))
    assert 1 not in custs and 5 not in custs and 7 not in custs and 2 not in custs

    summary = []
    for allow_pass in (False, True):
        adj = build_adj(n, edges, allow_pass)
        wI_nt = solve_reachability(n, adj, custs, True, False)
        wII_nt = solve_reachability(n, adj, custs, False, False)
        wI_win = solve_reachability(n, adj, custs, True, True)
        wII_win = solve_reachability(n, adj, custs, False, True)

        for vI, vII in ((1, 5), (7, 5)):
            start = (0, vI, vII, custs, 0)
            assert (0, vI, vII) not in wI_nt[(custs, 0)], ("I_forces_nonloss", allow_pass, vI, vII)
            assert (0, vI, vII) not in wII_nt[(custs, 0)], ("II_forces_nonloss", allow_pass, vI, vII)
            szI, twI = extract_and_verify_invariant(n, adj, start, wII_nt, 0)
            szII, twII = extract_and_verify_invariant(n, adj, start, wI_nt, 1)
            tag = "PASS" if allow_pass else "NOPASS"
            summary.append(f"{tag}({vI},{vII}):DI={szI}(w={twI})/DII={szII}(w={twII})")

        if not allow_pass:
            rem4 = custs.difference({4})
            checks = [
                ("start_1_5", 0, 1, 5, custs, 0, "DRAW"),
                ("I_1_to_0", 1, 0, 5, custs, 0, "II_WIN"),
                ("II_5_to_8", 0, 0, 8, custs.difference({8}), -1, "II_WIN"),
                ("I_1_to_4", 1, 4, 5, rem4, 1, "DRAW"),
                ("II_5_to_8_after_4", 0, 4, 8, rem4.difference({8}), 0, "I_WIN"),
                ("II_5_to_2_loop", 0, 4, 2, rem4, 1, "DRAW"),
                ("I_4_to_1", 1, 1, 2, rem4, 1, "II_WIN"),
                ("II_2_to_0_after_4_1", 0, 1, 0, rem4, 1, "II_WIN"),
                ("I_4_to_7", 1, 7, 2, rem4, 1, "DRAW"),
                ("II_2_to_0_after_4_7", 0, 7, 0, rem4, 1, "I_WIN"),
                ("II_2_to_5_after_4_7", 0, 7, 5, rem4, 1, "DRAW"),
                ("I_7_to_10", 1, 10, 5, rem4.difference({10}), 2, "II_WIN"),
                ("II_5_to_8_after_10", 0, 10, 8, rem4.difference({10, 8}), 1, "II_WIN"),
                ("II_5_to_2_after_10", 0, 10, 2, rem4.difference({10}), 2, "I_WIN"),
            ]
            seen_states = set()
            branches_ok = 0
            for name, t, u1, u2, rem, d, expected in checks:
                state_key = (t, u1, u2, rem, d)
                assert state_key not in seen_states, ("duplicate_branch", name)
                seen_states.add(state_key)
                got = classify(wI_nt, wII_nt, wI_win, wII_win, t, u1, u2, rem, d)
                assert got == expected, ("branch_mismatch", name, got, expected)
                branches_ok = branches_ok + 1
            branches_total = len(checks)
            # Confirm the 7 -> 4 move closes the 4-ply loop back to (II, 4, 5, rem4, 1)
            assert step_state(rem4, 1, 0, 7, 5, 4) == (1, 4, 5, rem4, 1)
        else:
            # Verify even-distance (dist=4) d=0 draw on T when passing is allowed
            assert (0, 2, 7) not in wI_nt[(custs, 0)] and (0, 2, 7) not in wII_nt[(custs, 0)]

    # Also record a second instance on the isomorphic spider T_2 ~= T (customer at center 0)
    edges2 = [(0, 1), (0, 4), (0, 7), (1, 2), (2, 3), (4, 5), (5, 6), (7, 8), (8, 9), (9, 10)]
    custs2 = frozenset([0, 3, 6, 8, 10])
    assert is_tree(n, edges2)
    assert custs2.issubset(range(n))
    assert 9 not in custs2 and 2 not in custs2
    adj2 = build_adj(n, edges2, False)
    wI_2 = solve_reachability(n, adj2, custs2, True, False)
    wII_2 = solve_reachability(n, adj2, custs2, False, False)
    assert (0, 9, 2) not in wI_2[(custs2, 0)] and (0, 9, 2) not in wII_2[(custs2, 0)]
    szI2, twI2 = extract_and_verify_invariant(n, adj2, (0, 9, 2, custs2, 0), wII_2, 0)
    szII2, twII2 = extract_and_verify_invariant(n, adj2, (0, 9, 2, custs2, 0), wI_2, 1)

    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} | SANITY=q.wins+draw:PASS | "
        + " | ".join(summary)
        + f" | T2_NOPASS(9,2):DI={szI2}(w={twI2})/DII={szII2}(w={twII2})"
        + f" | BRANCHES={branches_ok}/{branches_total} | ALL_CHECKS_PASSED"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
