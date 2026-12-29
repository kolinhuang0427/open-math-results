#!/usr/bin/env python3
"""Exact zero-float verifier for PROOF.md (arXiv:1401.3687v2, 3CNF hardness of 3 QBF games)."""

import ast
import itertools
import random
from pathlib import Path


def ast_audit_no_float(path: Path) -> list:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            bad.append(("float_const", node.lineno, node.value))
        elif isinstance(node, ast.Name) and node.id in {"Decimal", "math", "numpy", "scipy"}:
            bad.append(("bad_name", node.lineno, node.id))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            bad.append(("true_div", node.lineno))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in {"math", "decimal", "numpy", "scipy", "fractions"}:
                    bad.append(("bad_import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module in {"math", "decimal", "numpy", "scipy", "fractions"}:
                bad.append(("bad_import_from", node.lineno, node.module))
    return bad


def is_blatantly_false_cnf(clauses, assign):
    """A CNF formula is blatantly false iff some clause has all literals assigned False."""
    for cl in clauses:
        all_false = True
        for var, is_pos in cl:
            if var not in assign:
                all_false = False
                break
            val = assign[var]
            if (is_pos and val) or ((not is_pos) and (not val)):
                all_false = False
                break
        if all_false:
            return True
    return False


def eval_qbf(clauses, nvars):
    """Exact Q3SAT evaluator: exists x_0 forall x_1 ... Q_{n-1} x_{n-1} CNF."""
    def rec(k, assign):
        if k == nvars:
            for cl in clauses:
                if not any((assign[v] if pos else not assign[v]) for v, pos in cl):
                    return False
            return True
        if k % 2 == 0:
            assign[k] = False
            r0 = rec(k + 1, assign)
            if r0:
                del assign[k]
                return True
            assign[k] = True
            r1 = rec(k + 1, assign)
            del assign[k]
            return r1
        else:
            assign[k] = False
            r0 = rec(k + 1, assign)
            if not r0:
                del assign[k]
                return False
            assign[k] = True
            r1 = rec(k + 1, assign)
            del assign[k]
            return r1

    return rec(0, {})


def reduce_either_local_same_exact3(clauses, nvars):
    """Section 3.1 reduction: Q3SAT -> Either-Local-Same in exact 3CNF."""
    c = len(clauses)
    if c == 0:
        return [], 1
    n0 = (nvars + 1) // 2
    M = 2 * (n0 + 2 * c) + 1
    out = []
    for i, cl in enumerate(clauses):
        # Deduplicate literals and drop tautologies
        lit_map = {}
        taut = False
        for v, pos in cl:
            if v in lit_map and lit_map[v] != pos:
                taut = True
                break
            lit_map[v] = pos
        if taut:
            continue
        s_cl = sorted(lit_map.items(), key=lambda t: t[0])
        assert 1 <= len(s_cl) <= 3
        max_idx = s_cl[-1][0]
        if max_idx % 2 == 0:
            out.append(s_cl)
        else:
            zi = 2 * (n0 + i)
            wi = 2 * (n0 + c + i)
            assert zi % 2 == 0 and wi % 2 == 0 and max_idx < nvars <= zi < wi < M - 1
            if len(s_cl) == 3:
                l1, l2, l3 = s_cl
                out.append([l1, l2, (zi, True)])
                out.append([(zi, False), l3, (wi, True)])
                out.append([(zi, False), l3, (wi, False)])
            elif len(s_cl) == 2:
                l1, l2 = s_cl
                out.append([l1, l2, (wi, True)])
                out.append([l1, l2, (wi, False)])
            else:
                l1 = s_cl[0]
                out.append([l1, (zi, True), (wi, True)])
                out.append([l1, (zi, True), (wi, False)])
                out.append([l1, (zi, False), (wi, True)])
                out.append([l1, (zi, False), (wi, False)])
    return out, M


def win_either_local_same(clauses, m):
    """True iff first player (Even) wins Either-Local-Same on (clauses, 0..m-1).
    Optimization preserving exact minimax: unused variables don't affect clauses,
    so at an unused variable we only branch once (value True)."""
    used = {v for cl in clauses for v, _ in cl}

    def rec(k, assign):
        if k == m:
            return False  # current player has no move and loses
        vals = (True,) if k not in used else (False, True)
        for val in vals:
            assign[k] = val
            if not is_blatantly_false_cnf(clauses, assign):
                if not rec(k + 1, assign):
                    del assign[k]
                    return True
            del assign[k]
        return False

    return rec(0, {})


def win_either_local_same_bruteforce_no_opt(clauses, m):
    """Unoptimized exact minimax over all variables including unused ones."""
    def rec(k, assign):
        if k == m:
            return False
        for val in (False, True):
            assign[k] = val
            if not is_blatantly_false_cnf(clauses, assign):
                if not rec(k + 1, assign):
                    del assign[k]
                    return True
            del assign[k]
        return False

    return rec(0, {})


def reduce_snort_to_bpas(n, edges, color):
    """Section 4 reduction: Snort -> By-Player-Anywhere-Same (2CNF).
    color[v] in {'B', 'R', None}. Assumes no edge joins B to R."""
    for u, v in edges:
        assert not ((color[u] == "B" and color[v] == "R") or (color[u] == "R" and color[v] == "B"))
    adj = {v: set() for v in range(n)}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    clauses = []
    U = []
    for u in range(n):
        if color[u] is not None:
            continue
        has_b = any(color[w] == "B" for w in adj[u])
        has_r = any(color[w] == "R" for w in adj[u])
        if has_b and has_r:
            continue  # V_dead
        U.append(u)
        if has_b:
            clauses.append([(u, True)])
        elif has_r:
            clauses.append([(u, False)])
    U_set = set(U)
    for u, v in edges:
        if u in U_set and v in U_set:
            clauses.append([(u, True), (v, False)])
            clauses.append([(u, False), (v, True)])
    return clauses, U


def win_snort(n, edges, color):
    """True iff Blue (first player) wins Snort."""
    adj = {v: set() for v in range(n)}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    def rec(turn, col):
        opp = "R" if turn == "B" else "B"
        for u in range(n):
            if col[u] is None and all(col[w] != opp for w in adj[u]):
                col[u] = turn
                if not rec(opp, col):
                    col[u] = None
                    return True
                col[u] = None
        return False

    return rec("B", dict(color))


def win_bpas(clauses, U):
    """True iff True (first player) wins By-Player-Anywhere-Same."""
    def rec(turn_val, assign):
        for u in U:
            if u not in assign:
                assign[u] = turn_val
                if not is_blatantly_false_cnf(clauses, assign):
                    if not rec(not turn_val, assign):
                        del assign[u]
                        return True
                del assign[u]
        return False

    return rec(True, {})


def reduce_p2c_to_eas(n, edges, color):
    """Section 5 reduction: Proper 2-Coloring -> Either-Anywhere-Same (2CNF)."""
    for u, v in edges:
        assert not (color[u] is not None and color[u] == color[v])
    adj = {v: set() for v in range(n)}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    clauses = []
    U = []
    for u in range(n):
        if color[u] is not None:
            continue
        has_b = any(color[w] == "B" for w in adj[u])
        has_r = any(color[w] == "R" for w in adj[u])
        if has_b and has_r:
            continue  # V_dead
        U.append(u)
        if has_b:
            clauses.append([(u, False)])
        elif has_r:
            clauses.append([(u, True)])
    U_set = set(U)
    for u, v in edges:
        if u in U_set and v in U_set:
            clauses.append([(u, True), (v, True)])
            clauses.append([(u, False), (v, False)])
    return clauses, U


def win_p2c(n, edges, color):
    """True iff first player wins impartial Proper 2-Coloring."""
    adj = {v: set() for v in range(n)}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    def rec(col):
        for u in range(n):
            if col[u] is None:
                for c in ("B", "R"):
                    if all(col[w] != c for w in adj[u]):
                        col[u] = c
                        if not rec(col):
                            col[u] = None
                            return True
                        col[u] = None
        return False

    return rec(dict(color))


def win_eas(clauses, U):
    """True iff first player wins impartial Either-Anywhere-Same."""
    def rec(assign):
        for u in U:
            if u not in assign:
                for val in (False, True):
                    assign[u] = val
                    if not is_blatantly_false_cnf(clauses, assign):
                        if not rec(assign):
                            del assign[u]
                            return True
                    del assign[u]
        return False

    return rec({})


def eval_burke_l562_bf(x, y):
    """Exact blatantly-false predicate for Burke L562: (x & ~y) | (~x & y), x,y in {None, False, True}."""
    def bf_lit(v, pos):
        if v is None:
            return False
        return (not v) if pos else v

    def bf_and(a, b):
        return a or b

    def bf_or(a, b):
        return a and b

    return bf_or(bf_and(bf_lit(x, True), bf_lit(y, False)), bf_and(bf_lit(x, False), bf_lit(y, True)))


def suite_1_either_local_same():
    rng = random.Random(14013687)
    # 1a. Unoptimized brute-force check on tiny c=1,2 exact-3CNF (n=3, 4)
    bf_checked = 0
    for nvars, c in [(3, 0), (3, 1), (4, 1)]:
        for _ in range(8 if c > 0 else 1):
            cls = []
            for _j in range(c):
                vs = sorted(rng.sample(range(nvars), 3))
                cls.append([(v, rng.choice((False, True))) for v in vs])
            qbf_val = eval_qbf(cls, nvars)
            red_cls, M = reduce_either_local_same_exact3(cls, nvars)
            for cl in red_cls:
                assert len(cl) == 3
                assert len({v for v, _ in cl}) == 3
            assert M % 2 == 1
            els_val = win_either_local_same_bruteforce_no_opt(red_cls, M) if M <= 11 else win_either_local_same(red_cls, M)
            assert els_val == qbf_val, f"Mismatch n={nvars}, cls={cls}: qbf={qbf_val}, els={els_val}"
            bf_checked += 1

    # 1b. Random exact-3CNF Q3SAT instances (n=3,4,5, c=1..4) including all odd-ending clauses
    checked = 0
    wins = 0
    losses = 0
    for nvars in (3, 4, 5):
        for _ in range(40):
            c = rng.randint(1, 4)
            cls = []
            for _j in range(c):
                vs = sorted(rng.sample(range(nvars), 3))
                cls.append([(v, rng.choice((False, True))) for v in vs])
            qbf_val = eval_qbf(cls, nvars)
            red_cls, M = reduce_either_local_same_exact3(cls, nvars)
            for cl in red_cls:
                assert len(cl) == 3
                assert len({v for v, _ in cl}) == 3
            els_val = win_either_local_same(red_cls, M)
            assert els_val == qbf_val
            checked += 1
            if qbf_val:
                wins += 1
            else:
                losses += 1

    # 1c. Targeted remark check: 1-literal and 2-literal odd-ending clauses -> still exact 3CNF
    remark_cases = [
        (2, [[(1, True)]]),
        (2, [[(1, False)]]),
        (2, [[(0, True), (1, False)]]),
        (2, [[(0, True), (1, False)], [(0, False), (1, True)]]),
        (2, [[(0, True), (1, True)], [(0, True), (1, False)]]),
        (4, [[(1, True)], [(0, True), (3, False)]]),
    ]
    for nvars, cls in remark_cases:
        qbf_val = eval_qbf(cls, nvars)
        red_cls, M = reduce_either_local_same_exact3(cls, nvars)
        for cl in red_cls:
            assert len(cl) == 3 and len({v for v, _ in cl}) == 3
        els_val = win_either_local_same(red_cls, M)
        assert els_val == qbf_val
        checked += 1

    return bf_checked, checked, wins, losses


def suite_2_by_player_anywhere_same():
    rng = random.Random(20140115)
    checked = 0
    wins = 0
    for n in range(1, 6):
        for _ in range(25):
            edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.randint(0, 1)]
            # Random valid pre-coloring (no B-R edge)
            col = {u: None for u in range(n)}
            if rng.randint(0, 1):
                for u in rng.sample(range(n), rng.randint(1, min(2, n))):
                    c = rng.choice(("B", "R"))
                    opp = "R" if c == "B" else "B"
                    if all(col[w] != opp for a, b in edges for w in ([b] if a == u else ([a] if b == u else []))):
                        col[u] = c
            clauses, U = reduce_snort_to_bpas(n, edges, col)
            for cl in clauses:
                assert 1 <= len(cl) <= 2
            if all(v is None for v in col.values()):
                for cl in clauses:
                    assert len(cl) == 2 and len({v for v, _ in cl}) == 2
            w_s = win_snort(n, edges, col)
            w_b = win_bpas(clauses, U)
            assert w_s == w_b
            checked += 1
            if w_s:
                wins += 1
    # Explicit dual-neighbor (V_dead) graph check
    edges = [(0, 2), (1, 2), (2, 3)]
    col = {0: "B", 1: "R", 2: None, 3: None}
    clauses, U = reduce_snort_to_bpas(4, edges, col)
    assert U == [3]
    assert win_snort(4, edges, col) == win_bpas(clauses, U)
    checked += 1
    return checked, wins


def suite_3_either_anywhere_same():
    # 3a. Exact 3x3 truth table comparing Burke L562 vs 2CNF (x|y) & (~x|~y)
    pair = [[(0, True), (1, True)], [(0, False), (1, False)]]
    for vx, vy in itertools.product((None, False, True), repeat=2):
        assign = {}
        if vx is not None:
            assign[0] = vx
        if vy is not None:
            assign[1] = vy
        assert is_blatantly_false_cnf(pair, assign) == eval_burke_l562_bf(vx, vy)

    # 3b. Random Proper 2-Coloring instances with and without pre-coloring
    rng = random.Random(20141229)
    checked = 0
    wins = 0
    for n in range(1, 6):
        for _ in range(25):
            edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.randint(0, 1)]
            col = {u: None for u in range(n)}
            if rng.randint(0, 1):
                for u in rng.sample(range(n), rng.randint(1, min(2, n))):
                    c = rng.choice(("B", "R"))
                    if all(col[w] != c for a, b in edges for w in ([b] if a == u else ([a] if b == u else []))):
                        col[u] = c
            clauses, U = reduce_p2c_to_eas(n, edges, col)
            for cl in clauses:
                assert 1 <= len(cl) <= 2
            if all(v is None for v in col.values()):
                for cl in clauses:
                    assert len(cl) == 2 and len({v for v, _ in cl}) == 2
            w_p = win_p2c(n, edges, col)
            w_e = win_eas(clauses, U)
            assert w_p == w_e
            checked += 1
            if w_p:
                wins += 1
    # Explicit dual-neighbor (V_dead) graph check
    edges = [(0, 2), (1, 2), (2, 3)]
    col = {0: "B", 1: "R", 2: None, 3: None}
    clauses, U = reduce_p2c_to_eas(4, edges, col)
    assert U == [3]
    assert win_p2c(4, edges, col) == win_eas(clauses, U)
    checked += 1
    return checked, wins


def main():
    bad = ast_audit_no_float(Path(__file__))
    print("AST_BAD:", bad)
    assert not bad, f"AST audit failed: {bad}"

    bf, n1, w1, l1 = suite_1_either_local_same()
    print(f"Suite 1 PASS: Either-Local-Same exact-3CNF ({bf} tiny/unopt + {n1} instances, {w1}W/{l1}L + 6 size-1/2 remarks)")

    n2, w2 = suite_2_by_player_anywhere_same()
    print(f"Suite 2 PASS: By-Player-Anywhere-Same 2CNF<=3CNF ({n2} Snort graphs incl. pre-colored & V_dead, {w2}W)")

    n3, w3 = suite_3_either_anywhere_same()
    print(f"Suite 3 PASS: Either-Anywhere-Same 2CNF<=3CNF (9/9 L562 BF truth table + {n3} P2C graphs incl. pre-colored & V_dead, {w3}W)")

    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
