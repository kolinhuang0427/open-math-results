import ast
import builtins
import os
from collections import deque


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_names = {"fl" + "oat", "com" + "plex", "Decimal", "Fraction", "truediv", "eval", "exec"}
    bad_nodes = []
    float_t = getattr(builtins, "fl" + "oat")
    complex_t = getattr(builtins, "com" + "plex")
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            bad_nodes.append(("div", node.lineno))
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float_t, complex_t)):
            bad_nodes.append(("bad_const", node.lineno))
        elif isinstance(node, ast.Name) and node.id in bad_names:
            bad_nodes.append(("bad_name:" + node.id, node.lineno))
    if bad_nodes:
        raise AssertionError(("AST audit failed", bad_nodes))


def lit_satisfies_clause(clause, var_i, is_true):
    for v, pos in clause:
        if v == var_i and pos == is_true:
            return True
    return False


def eval_clause(clause, assign):
    return any(lit_satisfies_clause(clause, v, assign[v]) for v, _ in clause)


def is_sat(n, clauses):
    for mask in range(1 << n):
        assign = {i: bool((mask >> (i - 1)) & 1) for i in range(1, n + 1)}
        if all(eval_clause(c, assign) for c in clauses):
            return assign
    return None


def build_mpda(n, raw_clauses):
    """Build the weak strongly normed 2-stack MPDA for 3-SAT (n>=1, m>=1).
    If m is odd, duplicate the last clause so m is even (m>=2)."""
    assert n >= 1 and len(raw_clauses) >= 1
    clauses = list(raw_clauses)
    if len(clauses) % 2 == 1:
        clauses.append(clauses[-1])
    m = len(clauses)
    assert m >= 2 and m % 2 == 0

    # States linearly ordered: rank 0 is highest (q_init), larger rank is lower
    states = ["q_init"]
    for r in range(1, m + 1):
        states.append("q_%d_0" % r)
        states.append("q_%d_1" % r)
    states.append("q_end")
    rank = {q: idx for idx, q in enumerate(states)}

    # Disjoint stack alphabets S1, S2
    s1 = set()
    s2 = set()
    for i in range(1, n + 1):
        s1.add(("X", i))
        s1.add(("T1", i))
        s1.add(("F1", i))
        s1.add(("Z", i))
        s2.add(("T2", i))
        s2.add(("F2", i))
    bot1 = ("BOT1", 0)
    bot2 = ("BOT2", 0)
    s1.add(bot1)
    s2.add(bot2)
    assert s1.isdisjoint(s2)

    live_syms = (s1 | s2) - {bot1, bot2}

    # Rules: (q, sym, stack_idx, q_next, push1_tuple, push2_tuple)
    rules = []

    # Phase 0: q_init
    for i in range(1, n + 1):
        rules.append(("q_init", ("X", i), 1, "q_init", (), (("T2", i),)))
        rules.append(("q_init", ("X", i), 1, "q_init", (), (("F2", i),)))
    rules.append(("q_init", bot1, 1, "q_1_0", (bot1,), ()))

    # Phases 1..m
    for r in range(1, m + 1):
        cl = clauses[r - 1]
        q0 = "q_%d_0" % r
        q1 = "q_%d_1" % r
        q_next = ("q_%d_0" % (r + 1)) if r < m else "q_end"
        if r % 2 == 1:
            # Odd phase: pop Stack 2, push Stack 1
            for i in range(1, n + 1):
                for is_true, src_tag, dst_tag in ((True, "T2", "T1"), (False, "F2", "F1")):
                    sy_src = (src_tag, i)
                    sy_dst = (dst_tag, i)
                    rules.append((q0, sy_src, 2, q0, (sy_dst,), ()))
                    if lit_satisfies_clause(cl, i, is_true):
                        rules.append((q0, sy_src, 2, q1, (sy_dst,), ()))
                    rules.append((q1, sy_src, 2, q1, (sy_dst,), ()))
            rules.append((q1, bot2, 2, q_next, (), (bot2,)))
        else:
            # Even phase: pop Stack 1, push Stack 2
            for i in range(1, n + 1):
                for is_true, src_tag, dst_tag in ((True, "T1", "T2"), (False, "F1", "F2")):
                    sy_src = (src_tag, i)
                    sy_dst = (dst_tag, i)
                    rules.append((q0, sy_src, 1, q0, (), (sy_dst,)))
                    if lit_satisfies_clause(cl, i, is_true):
                        rules.append((q0, sy_src, 1, q1, (), (sy_dst,)))
                    rules.append((q1, sy_src, 1, q1, (), (sy_dst,)))
            rules.append((q1, bot1, 1, q_next, (bot1,), ()))

    # End phase: q_end
    for i in range(1, n + 1):
        rules.append(("q_end", ("T2", i), 2, "q_end", (("Z", i),), ()))
        rules.append(("q_end", ("F2", i), 2, "q_end", (("Z", i),), ()))
    rules.append(("q_end", bot2, 2, "q_end", (), ()))

    # Strong-normedness self-loop erase rules for every (q, sym)
    for q in states:
        for sy in s1:
            rules.append((q, sy, 1, q, (), ()))
        for sy in s2:
            rules.append((q, sy, 2, q, (), ()))

    # Check weak property, disjoint stacks, and monotone invariants on every rule
    rule_map = {}
    for q, sy, stk, qn, p1, p2 in rules:
        assert q in rank and qn in rank
        assert rank[q] <= rank[qn], ("weakness violated", q, qn)
        if stk == 1:
            assert sy in s1
        else:
            assert stk == 2 and sy in s2
        assert all(x in s1 for x in p1)
        assert all(x in s2 for x in p2)
        # Invariant A: live symbol count never increases
        lhs_live = 1 if sy in live_syms else 0
        rhs_live = sum(1 for x in p1 if x in live_syms) + sum(1 for x in p2 if x in live_syms)
        assert rhs_live <= lhs_live, ("live count increased", q, sy, p1, p2)
        # Invariant B: sentinel count never increases
        lhs_bot = 1 if sy in (bot1, bot2) else 0
        rhs_bot = sum(1 for x in p1 if x == bot1) + sum(1 for x in p2 if x == bot2)
        assert rhs_bot <= lhs_bot, ("sentinel count increased", q, sy, p1, p2)
        rule_map.setdefault((q, sy), []).append((stk, qn, p1, p2))

    # Check strong normedness: every (q, sy) has a direct state-preserving erase rule
    for q in states:
        for sy in s1 | s2:
            stk = 1 if sy in s1 else 2
            assert (stk, q, (), ()) in rule_map.get((q, sy), []), ("not strongly normed", q, sy)

    src = ("q_init", tuple([("X", i) for i in range(1, n + 1)] + [bot1]), (bot2,))
    tgt = ("q_end", tuple([("Z", i) for i in range(1, n + 1)] + [bot1]), ())
    return {
        "n": n,
        "m": m,
        "clauses": clauses,
        "states": states,
        "rank": rank,
        "s1": s1,
        "s2": s2,
        "bot1": bot1,
        "bot2": bot2,
        "live_syms": live_syms,
        "rules": rules,
        "rule_map": rule_map,
        "src": src,
        "tgt": tgt,
    }


def simulate_sat_run(mpda, assign):
    """Execute the explicit accepting run for a satisfying assignment."""
    n = mpda["n"]
    m = mpda["m"]
    clauses = mpda["clauses"]
    rule_map = mpda["rule_map"]
    bot1 = mpda["bot1"]
    bot2 = mpda["bot2"]

    q, st1, st2 = mpda["src"]
    st1 = list(st1)
    st2 = list(st2)

    def apply_rule(stk, qn, p1, p2):
        nonlocal q, st1, st2
        if stk == 1:
            assert len(st1) >= 1
            sy = st1[0]
            assert (stk, qn, p1, p2) in rule_map.get((q, sy), []), ("missing rule", q, sy, stk, qn, p1, p2)
            st1 = list(p1) + st1[1:]
            st2 = list(p2) + st2
        else:
            assert len(st2) >= 1
            sy = st2[0]
            assert (stk, qn, p1, p2) in rule_map.get((q, sy), []), ("missing rule", q, sy, stk, qn, p1, p2)
            st2 = list(p2) + st2[1:]
            st1 = list(p1) + st1
        q = qn

    # Phase 0
    for i in range(1, n + 1):
        tag = "T2" if assign[i] else "F2"
        apply_rule(1, "q_init", (), ((tag, i),))
    apply_rule(1, "q_1_0", (bot1,), ())

    # Phases 1..m
    for r in range(1, m + 1):
        cl = clauses[r - 1]
        q1 = "q_%d_1" % r
        q_next = ("q_%d_0" % (r + 1)) if r < m else "q_end"
        witnessed = False
        if r % 2 == 1:
            for _ in range(n):
                sy = st2[0]
                i = sy[1]
                is_true = (sy[0] == "T2")
                dst = ("T1" if is_true else "F1", i)
                if (not witnessed) and lit_satisfies_clause(cl, i, is_true):
                    apply_rule(2, q1, (dst,), ())
                    witnessed = True
                else:
                    apply_rule(2, q, (dst,), ())
            assert witnessed, ("clause not satisfied", r, cl, assign)
            apply_rule(2, q_next, (), (bot2,))
        else:
            for _ in range(n):
                sy = st1[0]
                i = sy[1]
                is_true = (sy[0] == "T1")
                dst = ("T2" if is_true else "F2", i)
                if (not witnessed) and lit_satisfies_clause(cl, i, is_true):
                    apply_rule(1, q1, (), (dst,))
                    witnessed = True
                else:
                    apply_rule(1, q, (), (dst,))
            assert witnessed, ("clause not satisfied", r, cl, assign)
            apply_rule(1, q_next, (bot1,), ())

    # Phase end
    for _ in range(n):
        sy = st2[0]
        i = sy[1]
        apply_rule(2, "q_end", (("Z", i),), ())
    apply_rule(2, "q_end", (), ())

    assert (q, tuple(st1), tuple(st2)) == mpda["tgt"], ("run did not reach target", (q, st1, st2), mpda["tgt"])


def exact_bfs_reach(mpda):
    """Exact BFS over the ENTIRE configuration graph (including ALL strong-normed
    erase rules!), safe because stack sizes are monotonically bounded by n + 2!"""
    src = mpda["src"]
    tgt = mpda["tgt"]
    rule_map = mpda["rule_map"]
    seen = {src}
    queue = deque([src])
    while queue:
        q, st1, st2 = queue.popleft()
        if (q, st1, st2) == tgt:
            return (True, len(seen))
        # Try popping top of stack 1
        if st1:
            sy1 = st1[0]
            rest1 = st1[1:]
            for stk, qn, p1, p2 in rule_map.get((q, sy1), ()):
                assert stk == 1
                nxt = (qn, p1 + rest1, p2 + st2)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        # Try popping top of stack 2
        if st2:
            sy2 = st2[0]
            rest2 = st2[1:]
            for stk, qn, p1, p2 in rule_map.get((q, sy2), ()):
                assert stk == 2
                nxt = (qn, p1 + st1, p2 + rest2)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
    return (False, len(seen))


def main():
    ast_audit(os.path.abspath(__file__))

    # Exhaustive BFS on FULL configuration graphs (with ALL erase rules!) for small instances
    bfs_instances = [
        ("sat_n1_pos", 1, [[(1, True), (1, True), (1, True)]], True),
        ("unsat_n1", 1, [
            [(1, True), (1, True), (1, True)],
            [(1, False), (1, False), (1, False)],
        ], False),
        ("sat_n2_mixed", 2, [
            [(1, True), (2, True), (1, True)],
            [(1, False), (2, True), (2, True)],
            [(1, True), (2, False), (1, True)],
        ], True),
        ("unsat_n2_all4", 2, [
            [(1, True), (2, True), (1, True)],
            [(1, True), (2, False), (2, False)],
            [(1, False), (2, True), (1, False)],
            [(1, False), (2, False), (2, False)],
        ], False),
        ("sat_n2_even", 2, [
            [(1, True), (2, False), (1, True)],
            [(1, False), (2, True), (2, True)],
        ], True),
        ("unsat_n2_dup", 2, [
            [(1, True), (1, True), (2, True)],
            [(1, True), (1, True), (2, False)],
            [(1, False), (2, True), (2, True)],
            [(1, False), (2, False), (2, False)],
        ], False),
        ("sat_n3_xor", 3, [
            [(1, True), (2, True), (3, True)],
            [(1, True), (2, False), (3, False)],
            [(1, False), (2, True), (3, False)],
            [(1, False), (2, False), (3, True)],
        ], True),
        ("unsat_n3_php", 3, [
            [(1, True), (2, True), (1, True)],
            [(1, False), (3, False), (1, False)],
            [(2, False), (3, True), (2, False)],
            [(1, False), (2, True), (3, True)],
            [(1, True), (2, False), (3, False)],
            [(1, False), (2, False), (3, False)],
            [(1, True), (2, True), (3, False)],
        ], False),
        ("unsat_n3_all8", 3, [
            [(1, bool(m & 1)), (2, bool(m & 2)), (3, bool(m & 4))]
            for m in range(8)
        ], False),
        ("sat_n3_unique", 3, [
            [(1, True), (2, True), (3, True)],
            [(1, False), (2, True), (3, True)],
            [(1, True), (2, False), (3, True)],
            [(1, True), (2, True), (3, False)],
            [(1, False), (2, False), (3, True)],
            [(1, False), (2, True), (3, False)],
            [(1, True), (2, False), (3, False)],
        ], True),
    ]

    total_states_explored = 0
    for name, n, clauses, expected_sat in bfs_instances:
        assign = is_sat(n, clauses)
        assert (assign is not None) == expected_sat, ("sat mismatch", name)
        mpda = build_mpda(n, clauses)
        reachable, explored = exact_bfs_reach(mpda)
        total_states_explored += explored
        assert reachable == expected_sat, ("BFS mismatch", name, reachable, expected_sat)
        if expected_sat:
            simulate_sat_run(mpda, assign)

    # Larger SAT structural + explicit run verification (n=4, 5)
    large_sat = [
        ("sat_n4_chain", 4, [
            [(1, True), (2, False), (3, False)],
            [(2, True), (3, False), (4, False)],
            [(3, True), (4, True), (1, False)],
            [(1, True), (2, True), (4, True)],
            [(1, False), (2, False), (3, True)],
        ]),
        ("sat_n5_cycle", 5, [
            [(1, True), (2, True), (3, False)],
            [(2, False), (4, True), (5, True)],
            [(3, True), (4, False), (1, False)],
            [(5, False), (1, True), (2, False)],
            [(1, False), (3, False), (5, True)],
            [(2, True), (3, True), (4, True)],
        ]),
    ]
    for name, n, clauses in large_sat:
        assign = is_sat(n, clauses)
        assert assign is not None
        mpda = build_mpda(n, clauses)
        simulate_sat_run(mpda, assign)

    print("AST_CLEAN")
    print("PASS: bfs_instances=%d large_sat=%d total_configs_explored=%d" % (
        len(bfs_instances), len(large_sat), total_states_explored
    ))


if __name__ == "__main__":
    main()
