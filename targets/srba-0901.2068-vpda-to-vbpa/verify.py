import ast
import random
from collections import deque
from pathlib import Path


def compute_R(Q, Act_c, Act_r, Act_i, Gamma, rules):
    R = {(q, X): set() for q in Q for X in Gamma}
    changed = True
    while changed:
        changed = False
        for p, X, a, q, rhs in rules:
            if a in Act_r:
                if q not in R[(p, X)]:
                    R[(p, X)].add(q)
                    changed = True
            elif a in Act_i:
                (Y,) = rhs
                before = len(R[(p, X)])
                R[(p, X)].update(list(R[(q, Y)]))
                if len(R[(p, X)]) != before:
                    changed = True
            else:
                (Y, Z) = rhs
                before = len(R[(p, X)])
                for r in list(R[(q, Y)]):
                    R[(p, X)].update(list(R[(r, Z)]))
                if len(R[(p, X)]) != before:
                    changed = True
    return R


def build_post_star_nfa(Q, Act_c, Act_r, Act_i, Gamma, rules, p0, Z0):
    edges = {(p0, Z0, "ACC")}
    eps_edges = set()
    changed = True
    while changed:
        changed = False
        # (S4): if (q, u) in eps_edges and (u, Z, t) in edges, add (q, Z, t)
        for q, u in list(eps_edges):
            for s, Z, t in list(edges):
                if s == u and (q, Z, t) not in edges:
                    edges.add((q, Z, t))
                    changed = True
        for p, X, a, q, rhs in rules:
            tgts = [t for s, sym, t in list(edges) if s == p and sym == X]
            if not tgts:
                continue
            if a in Act_i:
                (Y,) = rhs
                for t in tgts:
                    if (q, Y, t) not in edges:
                        edges.add((q, Y, t))
                        changed = True
            elif a in Act_r:
                for t in tgts:
                    if (q, t) not in eps_edges:
                        eps_edges.add((q, t))
                        changed = True
            else:
                (Y, Z) = rhs
                mid = ("M", q, Y)
                if (q, Y, mid) not in edges:
                    edges.add((q, Y, mid))
                    changed = True
                for t in tgts:
                    if (mid, Z, t) not in edges:
                        edges.add((mid, Z, t))
                        changed = True
    return edges, eps_edges


def nfa_accepts_config(edges, q, stack):
    cur = {q}
    for sym in stack:
        nxt = set()
        for u in cur:
            for s, ch, t in edges:
                if s == u and ch == sym:
                    nxt.add(t)
        cur = nxt
        if not cur:
            return False
    return "ACC" in cur


def solve_vpda_summary(Q, Act_c, Act_r, Act_i, Gamma, rules):
    by_pxa = {}
    for p, X, a, q, rhs in rules:
        by_pxa.setdefault((p, X, a), []).append((q, rhs))
    all_pairs = frozenset((p, q) for p in Q for q in Q)
    S = {}

    def get_S(X, Y, F):
        key = (X, Y, F)
        if key not in S:
            S[key] = all_pairs
        return S[key]

    def step_op(X, Y, F):
        cur = S[(X, Y, F)]
        new = set()
        for p, q in cur:
            ok = True
            for a in Act_i:
                mp = by_pxa.get((p, X, a), [])
                mq = by_pxa.get((q, Y, a), [])
                if bool(mp) != bool(mq):
                    ok = False
                    break
                for p1, (X1,) in mp:
                    if not any((p1, q1) in get_S(X1, Y1, F) for q1, (Y1,) in mq):
                        ok = False
                        break
                if not ok:
                    break
                for q1, (Y1,) in mq:
                    if not any((p1, q1) in get_S(X1, Y1, F) for p1, (X1,) in mp):
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
            for a in Act_r:
                mp = by_pxa.get((p, X, a), [])
                mq = by_pxa.get((q, Y, a), [])
                if bool(mp) != bool(mq):
                    ok = False
                    break
                for p1, _ in mp:
                    if not any((p1, q1) in F for q1, _ in mq):
                        ok = False
                        break
                if not ok:
                    break
                for q1, _ in mq:
                    if not any((p1, q1) in F for p1, _ in mp):
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
            for a in Act_c:
                mp = by_pxa.get((p, X, a), [])
                mq = by_pxa.get((q, Y, a), [])
                if bool(mp) != bool(mq):
                    ok = False
                    break
                for p1, (X1, X2) in mp:
                    if not any(
                        (p1, q1) in get_S(X1, Y1, get_S(X2, Y2, F))
                        for q1, (Y1, Y2) in mq
                    ):
                        ok = False
                        break
                if not ok:
                    break
                for q1, (Y1, Y2) in mq:
                    if not any(
                        (p1, q1) in get_S(X1, Y1, get_S(X2, Y2, F))
                        for p1, (X1, X2) in mp
                    ):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                new.add((p, q))
        return frozenset(new)

    def compute_T(X, E):
        get_S(X, X, E)
        changed = True
        while changed:
            changed = False
            before_len = len(S)
            for k in list(S.keys()):
                nv = step_op(*k)
                if nv != S[k]:
                    S[k] = nv
                    changed = True
            if len(S) != before_len:
                changed = True
        return S[(X, X, E)]

    return compute_T


def check_star(Q, Act_c, Act_r, Act_i, Gamma, rules, p0, Z0):
    R = compute_R(Q, Act_c, Act_r, Act_i, Gamma, rules)
    edges, _ = build_post_star_nfa(Q, Act_c, Act_r, Act_i, Gamma, rules, p0, Z0)
    rev = {}
    for s, sym, t in edges:
        rev.setdefault(t, []).append((sym, s))
    compute_T = solve_vpda_summary(Q, Act_c, Act_r, Act_i, Gamma, rules)
    all_eq = frozenset((a, b) for a in Q for b in Q)
    seen = {("ACC", all_eq)}
    q = deque([("ACC", all_eq)])
    while q:
        st, E = q.popleft()
        for sym, src in rev.get(st, []):
            if src in Q:
                rs = R[(src, sym)]
                for r1 in rs:
                    for r2 in rs:
                        if (r1, r2) not in E:
                            return False, (src, sym, r1, r2, E)
            E2 = compute_T(sym, E)
            nxt = (src, E2)
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return True, None


def build_vbpa_bisim(Q, Act_c, Act_r, Act_i, Gamma, rules):
    R = compute_R(Q, Act_c, Act_r, Act_i, Gamma, rules)
    seen = set()
    b_rules = []
    for p, X, a, q, rhs in rules:
        if a in Act_i:
            (Y,) = rhs
            r = ((p, X), a, ((q, Y),))
        elif a in Act_r:
            r = ((p, X), a, ())
        else:
            (Y, Z) = rhs
            r0 = min(R[(q, Y)]) if R[(q, Y)] else Q[0]
            r = ((p, X), a, ((q, Y), (r0, Z)))
        if r not in seen:
            seen.add(r)
            b_rules.append(r)
    return b_rules


def build_vbpa_trace(Q, Act_c, Act_r, Act_i, Gamma, rules, p0, Z0):
    BOT = "BOT"
    dum = Q[0]
    b_rules = []
    start_rules = []

    def add_rule(lhs, a, rhs):
        b_rules.append((lhs, a, rhs))
        if lhs[0] == p0 and lhs[1] == Z0:
            start_rules.append(("X0", a, rhs))

    for p, X, a, q, rhs in rules:
        if a in Act_i:
            (Y,) = rhs
            for r in list(Q) + [BOT]:
                add_rule((p, X, r), a, ((q, Y, r),))
        elif a in Act_r:
            add_rule((p, X, q), a, ())
        else:
            (Y, Z) = rhs
            for r in list(Q) + [BOT]:
                for s in Q:
                    add_rule((p, X, r), a, ((q, Y, s), (s, Z, r)))
            add_rule((p, X, BOT), a, ((q, Y, BOT), (dum, Z, BOT)))
    b_rules.extend(start_rules)
    return b_rules


def bounded_bisim(Act_c, Act_r, Act_i, rules_a, start_a, rules_b, start_b, depth):
    ma = {}
    for p, X, a, q, rhs in rules_a:
        ma.setdefault((p, X, a), []).append((q, rhs))
    mb = {}
    for X, a, rhs in rules_b:
        mb.setdefault((X, a), []).append(rhs)
    all_acts = list(Act_c) + list(Act_r) + list(Act_i)
    memo = {}

    def wins(ca, cb, d):
        if d == 0:
            return True
        k = (ca, cb, d)
        if k in memo:
            return memo[k]
        p, sa = ca
        sb = cb
        if not sa or not sb:
            res = (not sa) and (not sb)
            memo[k] = res
            return res
        Xa, ra = sa[0], sa[1:]
        Xb, rb = sb[0], sb[1:]
        for a in all_acts:
            na = [(q, rhs + ra) for q, rhs in ma.get((p, Xa, a), [])]
            nb = [rhs + rb for rhs in mb.get((Xb, a), [])]
            if bool(na) != bool(nb):
                memo[k] = False
                return False
            for c1 in na:
                if not any(wins(c1, c2, d - 1) for c2 in nb):
                    memo[k] = False
                    return False
            for c2 in nb:
                if not any(wins(c1, c2, d - 1) for c1 in na):
                    memo[k] = False
                    return False
        memo[k] = True
        return True

    return wins(start_a, start_b, depth)


def bounded_traces(Act_c, Act_r, Act_i, rules, start, depth, is_vbpa):
    mp = {}
    if is_vbpa:
        for X, a, rhs in rules:
            mp.setdefault((X, a), []).append(rhs)
    else:
        for p, X, a, q, rhs in rules:
            mp.setdefault((p, X, a), []).append((q, rhs))
    all_acts = list(Act_c) + list(Act_r) + list(Act_i)
    traces = {()}
    frontier = {((), start)}
    for _ in range(depth):
        nf = set()
        for w, cfg in frontier:
            if is_vbpa:
                if not cfg:
                    continue
                X, rest = cfg[0], cfg[1:]
                for a in all_acts:
                    for rhs in mp.get((X, a), []):
                        nw = w + (a,)
                        traces.add(nw)
                        nf.add((nw, rhs + rest))
            else:
                p, st = cfg
                if not st:
                    continue
                X, rest = st[0], st[1:]
                for a in all_acts:
                    for q, rhs in mp.get((p, X, a), []):
                        nw = w + (a,)
                        traces.add(nw)
                        nf.add((nw, (q, rhs + rest)))
        frontier = nf
    return traces


def verify_adversarial_examples():
    # Example 1: eps-into-mid edge MUST be propagated in post* to catch (*) violation
    Q1 = (0, 1, 2, 3, 4, 5)
    G1 = ("Z", "Y", "W")
    Ac1, Ar1, Ai1 = ("c",), ("r",), ("a", "b")
    R1 = [
        (0, "Z", "c", 1, ("Y", "Z")),
        (1, "Y", "r", 2, ()),
        (2, "Z", "c", 3, ("W", "Z")),
        (3, "W", "r", 4, ()),
        (3, "W", "r", 5, ()),
        (4, "Z", "a", 4, ("Z",)),
        (5, "Z", "b", 5, ("Z",)),
    ]
    edges, _ = build_post_star_nfa(Q1, Ac1, Ar1, Ai1, G1, R1, 0, "Z")
    assert nfa_accepts_config(edges, 2, ("Z",))
    assert nfa_accepts_config(edges, 3, ("W", "Z"))
    ok1, wit1 = check_star(Q1, Ac1, Ar1, Ai1, G1, R1, 0, "Z")
    assert not ok1 and wit1[0] == 3 and wit1[1] == "W"

    # Example 2: deterministic v1CA that is NOT bisimilar to any vBPA,
    # YET IS trace-equivalent to its triple-construction vBPA!
    Q2 = (0, 1, 2)
    G2 = ("I", "Z")
    Ac2, Ar2, Ai2 = ("c",), ("r1", "r2"), ("a", "b")
    R2 = [
        (0, "Z", "c", 0, ("I", "Z")),
        (0, "I", "c", 0, ("I", "I")),
        (0, "I", "r1", 1, ()),
        (0, "I", "r2", 2, ()),
        (1, "I", "r1", 1, ()),
        (2, "I", "r2", 2, ()),
        (1, "Z", "a", 1, ("Z",)),
        (2, "Z", "b", 2, ("Z",)),
    ]
    ok2, _ = check_star(Q2, Ac2, Ar2, Ai2, G2, R2, 0, "Z")
    assert not ok2
    tr_b = build_vbpa_trace(Q2, Ac2, Ar2, Ai2, G2, R2, 0, "Z")
    t_a = bounded_traces(Ac2, Ar2, Ai2, R2, (0, ("Z",)), 6, False)
    t_b = bounded_traces(Ac2, Ar2, Ai2, tr_b, ("X0",), 6, True)
    assert t_a == t_b

    # Example 3: v1CA with genuine period-2 E(I^k Z): E0={{0},{1},{2,3}}, E1={{0},{2},{1,3}}, E2=E0
    Q3 = (0, 1, 2, 3)
    G3 = ("I", "Z")
    Ac3, Ar3, Ai3 = ("c",), ("r",), ("a",)
    R3 = [
        (0, "Z", "c", 0, ("I", "Z")),
        (0, "I", "c", 0, ("I", "I")),
        (0, "I", "r", 1, ()),
        (0, "I", "r", 2, ()),
        (1, "I", "r", 2, ()),
        (2, "I", "r", 1, ()),
        (3, "I", "r", 3, ()),
        (1, "Z", "a", 1, ("Z",)),
    ]
    compute_T = solve_vpda_summary(Q3, Ac3, Ar3, Ai3, G3, R3)
    all_eq = frozenset((p, q) for p in Q3 for q in Q3)
    E0 = compute_T("Z", all_eq)
    assert (2, 3) in E0 and (1, 2) not in E0 and (1, 3) not in E0
    E1 = compute_T("I", E0)
    assert (1, 3) in E1 and (2, 3) not in E1 and E1 != E0
    E2 = compute_T("I", E1)
    assert E2 == E0
    ok3, _ = check_star(Q3, Ac3, Ar3, Ai3, G3, R3, 0, "Z")
    assert not ok3

    # Example 4: v1CA where R(0, I) = {1, 2} and 1(k) ~ 2(k) for ALL k >= 0 (YES case!)
    R4 = [
        (0, "Z", "c", 0, ("I", "Z")),
        (0, "I", "c", 0, ("I", "I")),
        (0, "I", "r", 1, ()),
        (0, "I", "r", 2, ()),
        (1, "I", "r", 2, ()),
        (2, "I", "r", 1, ()),
        (1, "Z", "a", 1, ("Z",)),
        (2, "Z", "a", 2, ("Z",)),
    ]
    ok4, _ = check_star(Q3, Ac3, Ar3, Ai3, G3, R4, 0, "Z")
    assert ok4
    br4 = build_vbpa_bisim(Q3, Ac3, Ar3, Ai3, G3, R4)
    assert len(br4) == 7 and len(br4) < len(set(R4))
    assert bounded_bisim(Ac3, Ar3, Ai3, R4, (0, ("Z",)), br4, ((0, "Z"),), 8)

    # Regression 5 (AUDIT Defect 1, direct 5-rule solve_vpda_summary lazy-fixpoint test):
    Q5 = (0, 1)
    G5 = ("A", "B", "C")
    Ac5, Ar5, Ai5 = ("c",), ("r",), ("i",)
    R5 = [
        (0, "A", "c", 0, ("B", "C")),
        (1, "A", "c", 1, ("B", "C")),
        (0, "B", "r", 0, ()),
        (1, "B", "r", 1, ()),
        (0, "C", "i", 0, ("C",)),
    ]
    ct5 = solve_vpda_summary(Q5, Ac5, Ar5, Ai5, G5, R5)
    all5 = frozenset((a, b) for a in Q5 for b in Q5)
    assert ct5("A", all5) == frozenset({(0, 0), (1, 1)})

    # Regression 6 (AUDIT Defect 1, end-to-end 22-rule deterministic check_star NO-instance):
    Q6 = (0, 1)
    G6 = ("Z0", "D", "A", "K1", "K2", "K3", "K4", "K5", "K6", "P", "R", "S")
    Ac6, Ar6, Ai6 = ("c",), ("r",), ("i",)
    R6 = [
        (0, "Z0", "c", 0, ("D", "A")),
        (1, "Z0", "c", 1, ("D", "A")),
        (0, "D", "r", 0, ()),
        (0, "D", "r", 1, ()),
        (1, "D", "r", 0, ()),
        (0, "S", "i", 0, ("S",)),
    ]
    for q in Q6:
        R6.append((q, "A", "c", q, ("K1", "P")))
        for j in range(1, 6):
            R6.append((q, f"K{j}", "c", q, (f"K{j + 1}", "P")))
        R6.append((q, "K6", "c", q, ("R", "S")))
        R6.append((q, "R", "r", q, ()))
    assert len(R6) == 22
    ok6, wit6 = check_star(Q6, Ac6, Ar6, Ai6, G6, R6, 0, "Z0")
    assert not ok6 and wit6[0] == 0 and wit6[1] == "D" and {wit6[2], wit6[3]} == {0, 1}
    br6 = build_vbpa_bisim(Q6, Ac6, Ar6, Ai6, G6, R6)
    assert not bounded_bisim(Ac6, Ar6, Ai6, R6, (0, ("Z0",)), br6, ((0, "Z0"),), 11)
    return len(t_a)


def verify_random_suite():
    rng = random.Random(20090126)
    Q = (0, 1, 2)
    Gamma = ("A", "B")
    Act_c, Act_r, Act_i = ("c",), ("r1", "r2"), ("i",)
    all_acts = Act_c + Act_r + Act_i
    yes_cnt = 0
    no_cnt = 0
    trace_checks = 0
    post_checks = 0
    for trial in range(250):
        rules = []
        for p in Q:
            for X in Gamma:
                for a in all_acts:
                    if rng.randrange(100) < 35:
                        for _ in range(rng.randint(1, 2)):
                            q = rng.choice(Q)
                            if a in Act_c:
                                rhs = (rng.choice(Gamma), rng.choice(Gamma))
                            elif a in Act_r:
                                rhs = ()
                            else:
                                rhs = (rng.choice(Gamma),)
                            rules.append((p, X, a, q, rhs))
        ok, _ = check_star(Q, Act_c, Act_r, Act_i, Gamma, rules, 0, "A")
        if ok:
            yes_cnt += 1
            br = build_vbpa_bisim(Q, Act_c, Act_r, Act_i, Gamma, rules)
            assert len(br) <= len(set(rules))
            assert bounded_bisim(
                Act_c, Act_r, Act_i, rules, (0, ("A",)), br, ((0, "A"),), 7
            ), trial
        else:
            no_cnt += 1
        # Check post* soundness/completeness against BFS up to depth 4 on first 40 trials
        if trial < 40:
            edges, _ = build_post_star_nfa(Q, Act_c, Act_r, Act_i, Gamma, rules, 0, "A")
            by_px = {}
            for p, X, a, q, rhs in rules:
                by_px.setdefault((p, X), []).append((q, rhs))
            seen = {(0, ("A",))}
            front = {(0, ("A",))}
            for _ in range(4):
                nf = set()
                for p, st in front:
                    if not st:
                        continue
                    for q, rhs in by_px.get((p, st[0]), []):
                        nc = (q, rhs + st[1:])
                        if nc not in seen:
                            seen.add(nc)
                            nf.add(nc)
                front = nf
            for p, st in seen:
                if st:
                    assert nfa_accepts_config(edges, p, st), (trial, p, st)
            post_checks += 1
        # Check trace-equivalence triple construction on first 40 trials (depth 4)
        if trial < 40:
            tr_b = build_vbpa_trace(Q, Act_c, Act_r, Act_i, Gamma, rules, 0, "A")
            ta = bounded_traces(Act_c, Act_r, Act_i, rules, (0, ("A",)), 4, False)
            tb = bounded_traces(Act_c, Act_r, Act_i, tr_b, ("X0",), 4, True)
            assert ta == tb, (trial, ta ^ tb)
            trace_checks += 1
    return yes_cnt, no_cnt, post_checks, trace_checks


def audit_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    divs = []
    float_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            floats.append(node.value)
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs.append(node.lineno)
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in ("float", "complex")
        ):
            float_calls.append(node.lineno)
    assert not floats and not divs and not float_calls, (floats, divs, float_calls)
    return "clean"


def main():
    ex2_traces = verify_adversarial_examples()
    yes_cnt, no_cnt, post_checks, trace_checks = verify_random_suite()
    ast_status = audit_ast()
    print(
        f"PASS adv=6 ex2_traces={ex2_traces} rand_total={yes_cnt + no_cnt} "
        f"rand_yes={yes_cnt} rand_no={no_cnt} post_star_bfs={post_checks} "
        f"trace_univ={trace_checks} ast={ast_status}"
    )


if __name__ == "__main__":
    main()
