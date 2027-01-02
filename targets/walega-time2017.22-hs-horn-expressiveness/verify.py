import ast
import signal
import sys

signal.alarm(30)

ALL_R = ("L", "Lb", "A", "Ab", "O", "Ob", "B", "Bb", "D", "Db", "E", "Eb", "U")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    banned_names = {
        "eval", "exec", "compile", "input", "__import__",
        "getattr", "setattr", "delattr", "globals", "locals", "vars",
        "breakpoint", "pow", "float", "complex", "random", "round",
        "bytes", "bytearray", "chr", "ord", "argv",
    }
    node_count = 0
    open_calls = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.ImportFrom):
            raise RuntimeError("AST audit failed: ImportFrom forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise RuntimeError("AST audit failed: import " + alias.name)
                if alias.asname is not None:
                    raise RuntimeError("AST audit failed: import alias forbidden")
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise RuntimeError("AST audit failed: forbidden operator " + type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise RuntimeError("AST audit failed: float/complex constant")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise RuntimeError("AST audit failed: banned name " + node.id)
        if isinstance(node, ast.Attribute) and node.attr == "argv":
            raise RuntimeError("AST audit failed: sys.argv forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open":
            open_calls += 1
    if open_calls != 1:
        raise RuntimeError("AST audit failed: expected exactly 1 open() call")
    return node_count


def rel_holds_refl(r, a, b, c, d):
    if r == "U":
        return True
    if r == "L":
        return b <= c
    if r == "Lb":
        return d <= a
    if r == "A":
        return b == c and c <= d
    if r == "Ab":
        return d == a and c <= d
    if r == "O":
        return a <= c and c <= b and b <= d
    if r == "Ob":
        return c <= a and a <= d and d <= b
    if r == "B":
        return a == c and d <= b
    if r == "Bb":
        return a == c and b <= d
    if r == "D":
        return a <= c and d <= b
    if r == "Db":
        return c <= a and b <= d
    if r == "E":
        return a <= c and b == d
    if r == "Eb":
        return c <= a and b == d
    raise ValueError("unknown relation " + r)


def rel_holds_irrefl(r, a, b, c, d):
    if r == "U":
        return True
    if r == "L":
        return b < c
    if r == "Lb":
        return d < a
    if r == "A":
        return b == c and c < d
    if r == "Ab":
        return d == a and c < d
    if r == "O":
        return a < c and c < b and b < d
    if r == "Ob":
        return c < a and a < d and d < b
    if r == "B":
        return a == c and d < b
    if r == "Bb":
        return a == c and b < d
    if r == "D":
        return a < c and d < b
    if r == "Db":
        return c < a and b < d
    if r == "E":
        return a < c and b == d
    if r == "Eb":
        return c < a and b == d
    raise ValueError("unknown relation " + r)


def witness_f1(a, b, mp, np, r):
    m, q = a
    n, rv = b
    if r == "U":
        if mp == np:
            return (mp, 0), (mp, 1)
        return (mp, 0), (np, 0)
    if r == "A":
        ap = b
        bp = (n, rv + 1) if np == n else (np, 0)
        return ap, bp
    if r == "Ab":
        bp = a
        ap = (m, q - 1) if mp == m else (mp, 0)
        return ap, bp
    if r == "L":
        if mp == n and np == n:
            return b, (n, rv + 1)
        if mp == n and np > n:
            return b, (np, 0)
        if mp > n and mp == np:
            return (mp, 0), (mp, 1)
        return (mp, 0), (np, 0)
    if r == "Lb":
        if mp == m and np == m:
            return (m, q - 1), a
        if mp < m and np == m:
            return (mp, 0), a
        if mp == np and np < m:
            return (mp, 0), (mp, 1)
        return (mp, 0), (np, 0)
    if r == "B":
        ap = a
        if np == n:
            bp = b
        elif np == m:
            bp = (m, q + 1)
        else:
            bp = (np, 0)
        return ap, bp
    if r == "Bb":
        ap = a
        bp = b if np == n else (np, 0)
        return ap, bp
    if r == "E":
        bp = b
        if mp == m:
            ap = a
        elif mp == n:
            ap = (n, rv - 1)
        else:
            ap = (mp, 0)
        return ap, bp
    if r == "Eb":
        bp = b
        ap = a if mp == m else (mp, 0)
        return ap, bp
    if r == "D":
        if mp < np:
            ap = a if mp == m else (mp, 0)
            bp = b if np == n else (np, 0)
            return ap, bp
        if m == n:
            return a, b
        if mp == m:
            return a, (m, q + 1)
        if mp == n:
            return (n, rv - 1), b
        return (mp, 0), (mp, 1)
    if r == "Db":
        ap = a if mp == m else (mp, 0)
        bp = b if np == n else (np, 0)
        return ap, bp
    if r == "O":
        if mp == np:
            if m == n:
                return a, b
            return (n, rv - 1), b
        if mp == m:
            ap = a
        elif mp == n:
            ap = b
        else:
            ap = (mp, 0)
        bp = b if np == n else (np, 0)
        return ap, bp
    if r == "Ob":
        if mp == np:
            if m == n:
                return a, b
            return a, (m, q + 1)
        ap = a if mp == m else (mp, 0)
        if np == n:
            bp = b
        elif np == m:
            bp = a
        else:
            bp = (np, 0)
        return ap, bp
    raise ValueError("unknown relation " + r)


def check_theorem1_f1():
    # Finite window of Z x_lex Q: m in {-2..2}, q in {-1..2};
    # source pairs use interior q, r in {0, 1} so q-1, r+1 stay inside {-1..2}.
    dom_src = [(m, q) for m in range(-2, 3) for q in (0, 1)]
    src_intervals = [(a, b) for a in dom_src for b in dom_src if a < b]
    tgt_intervals = [(m, n) for m in range(-2, 3) for n in range(m, 3)]

    surj_ok = 0
    for m, n in tgt_intervals:
        if m == n:
            ap, bp = (m, 0), (m, 1)
        else:
            ap, bp = (m, 0), (n, 0)
        assert ap < bp
        assert (ap[0], bp[0]) == (m, n)
        surj_ok += 1

    forth_ok = 0
    for a, b in src_intervals:
        for c, d in src_intervals:
            for r in ALL_R:
                if rel_holds_refl(r, a, b, c, d):
                    assert rel_holds_refl(r, a[0], b[0], c[0], d[0])
                    forth_ok += 1

    back_ok = 0
    for a, b in src_intervals:
        m, n = a[0], b[0]
        for mp, np in tgt_intervals:
            for r in ALL_R:
                if not rel_holds_refl(r, m, n, mp, np):
                    continue
                ap, bp = witness_f1(a, b, mp, np, r)
                assert ap < bp
                assert (ap[0], bp[0]) == (mp, np)
                assert rel_holds_refl(r, a, b, ap, bp)
                back_ok += 1
    return len(src_intervals), len(tgt_intervals), surj_ok, forth_ok, back_ok


def witness_lemma2(g, rep, x, y, mp, np, r):
    m = g[x]
    n = g[y]

    def lo(k):
        if k == m:
            return x
        if k == n:
            return y
        return rep[k]

    def hi(k):
        if k == n:
            return y
        if k == m:
            return x
        return rep[k]

    if r == "U":
        return rep[mp], rep[np]
    if r == "A":
        return y, hi(np)
    if r == "Ab":
        return lo(mp), x
    if r == "L":
        ap = y if mp == n else rep[mp]
        bp = y if np == n else rep[np]
        return ap, bp
    if r == "Lb":
        ap = x if mp == m else rep[mp]
        bp = x if np == m else rep[np]
        return ap, bp
    return lo(mp), hi(np)


def all_monotone_surjections(a, b):
    # All non-decreasing surjections g: {0..a-1} -> {0..b-1}
    if b == 1:
        return [(0,) * a]
    # Choose b-1 cut positions among a-1 gaps (strictly increasing)
    results = []

    def rec(pos, chosen):
        need = (b - 1) - len(chosen)
        if need == 0:
            g = []
            val = 0
            c_idx = 0
            for i in range(a):
                g.append(val)
                if c_idx < len(chosen) and i == chosen[c_idx]:
                    val += 1
                    c_idx += 1
            results.append(tuple(g))
            return
        for p in range(pos, a - need):
            chosen.append(p)
            rec(p + 1, chosen)
            chosen.pop()

    rec(0, [])
    return results


def verify_monotone_surjection(g, a, b):
    rep = {}
    for x in range(a):
        if g[x] not in rep:
            rep[g[x]] = x
    assert len(rep) == b
    dom_i = [(x, y) for x in range(a) for y in range(x, a)]
    tgt_i = [(m, n) for m in range(b) for n in range(m, b)]
    for m, n in tgt_i:
        ap, bp = (rep[m], rep[m]) if m == n else (rep[m], rep[n])
        assert ap <= bp and (g[ap], g[bp]) == (m, n)
    forth = 0
    for x, y in dom_i:
        for xp, yp in dom_i:
            for r in ALL_R:
                if rel_holds_refl(r, x, y, xp, yp):
                    assert rel_holds_refl(r, g[x], g[y], g[xp], g[yp])
                    forth += 1
    back = 0
    for x, y in dom_i:
        m, n = g[x], g[y]
        for mp, np in tgt_i:
            for r in ALL_R:
                if not rel_holds_refl(r, m, n, mp, np):
                    continue
                ap, bp = witness_lemma2(g, rep, x, y, mp, np, r)
                assert ap <= bp
                assert (g[ap], g[bp]) == (mp, np)
                assert rel_holds_refl(r, x, y, ap, bp)
                back += 1
    return forth, back


def check_lemma2_exhaustive():
    maps = 0
    total_forth = 0
    total_back = 0
    for a in range(1, 7):
        for b in range(1, a + 1):
            for g in all_monotone_surjections(a, b):
                f_cnt, b_cnt = verify_monotone_surjection(g, a, b)
                maps += 1
                total_forth += f_cnt
                total_back += b_cnt
    return maps, total_forth, total_back


def check_f2_f3_f0():
    # Concrete f2: finite proxy of Z + Z -> Z + N:
    # ({0} x {-2..2}) u ({1} x {-2..2}) (10 pts) -> ({0} x {-2..2}) u ({1} x {0..2}) (8 pts)
    g2 = (0, 1, 2, 3, 4, 5, 5, 5, 6, 7)
    f2_f, f2_b = verify_monotone_surjection(g2, 10, 8)

    # Concrete f3: Q proxy {-2..2} x {0, 1} (10 pts) -> Z {-2..2} (5 pts) via floor
    g3 = tuple(i >> 1 for i in range(10))
    f3_f, f3_b = verify_monotone_surjection(g3, 10, 5)

    # Concrete f0: I^-(Z {-2..2}) -> I^+({0}) via constant map
    dom_s = [(x, y) for x in range(-2, 3) for y in range(x + 1, 3)]
    for x, y in dom_s:
        if x == -2 or y == 2:
            continue
        for r in ALL_R:
            found = False
            for xp, yp in dom_s:
                if rel_holds_refl(r, x, y, xp, yp):
                    found = True
                    break
            assert found, "f0 failed Back for " + r
    return (f2_f, f2_b), (f3_f, f3_b)


def check_thm3_consistency():
    # Wałęga Thm 3: [E]p -> <A>p holds on all I^+({0,1,2}) valuations, fails on I^-({0,1,2}).
    pts = (0, 1, 2)
    i_plus = [(x, y) for x in pts for y in pts if x <= y]
    i_minus = [(x, y) for x in pts for y in pts if x < y]

    # Check I^+({0,1,2}) |= [E]p -> <A>p for ALL 2^6 = 64 valuations
    for mask in range(1 << len(i_plus)):
        for x, y in i_plus:
            all_e = True
            for idx2, (xp, yp) in enumerate(i_plus):
                if rel_holds_refl("E", x, y, xp, yp) and not ((mask >> idx2) & 1):
                    all_e = False
                    break
            if all_e:
                some_a = False
                for idx2, (xp, yp) in enumerate(i_plus):
                    if rel_holds_refl("A", x, y, xp, yp) and ((mask >> idx2) & 1):
                        some_a = True
                        break
                assert some_a

    # Check falsification on I^-({0,1,2}) at [0, 1] with V(p) = {[z, 1] : z >= 0}
    vp = {(z, y) for (z, y) in i_minus if y == 1 and z >= 0}
    all_e = all((xp, yp) in vp for (xp, yp) in i_minus if rel_holds_refl("E", 0, 1, xp, yp))
    some_a = any((xp, yp) in vp for (xp, yp) in i_minus if rel_holds_refl("A", 0, 1, xp, yp))
    assert all_e and (not some_a)
    return len(i_plus), len(i_minus)


def check_negative_controls():
    # 1. Non-monotone surjection g = (0, 1, 0) fails Forth for L: [1,1] rel_L [2,2], but [1,1] not rel_L [0,0]
    g_bad = (0, 1, 0)
    assert rel_holds_refl("L", 1, 1, 2, 2)
    assert not rel_holds_refl("L", g_bad[1], g_bad[1], g_bad[2], g_bad[2])

    # 2. Irreflexive semantics (<) breaks Forth for f1 on A:
    #    [(0,0),(0,1)] rel_A [(0,1),(0,2)] holds irreflexively,
    #    whereas [0,0] rel_A [0,0] fails irreflexively.
    assert rel_holds_refl("A", 0, 1, 1, 1)
    assert not rel_holds_irrefl("A", 0, 1, 1, 1)
    assert rel_holds_irrefl("A", (0, 0), (0, 1), (0, 1), (0, 2))
    assert not rel_holds_irrefl("A", 0, 0, 0, 0)
    return True


def main():
    ast_nodes = ast_self_audit()
    n_src, n_tgt, s1, f1_f, f1_b = check_theorem1_f1()
    maps, l2_f, l2_b = check_lemma2_exhaustive()
    (f2_f, f2_b), (f3_f, f3_b) = check_f2_f3_f0()
    ip, im = check_thm3_consistency()
    assert check_negative_controls()
    print("AST_OK nodes=" + str(ast_nodes))
    print("THM1_F1_OK src=" + str(n_src) + " tgt=" + str(n_tgt) + " surj=" + str(s1) + " forth=" + str(f1_f) + " back=" + str(f1_b))
    print("LEMMA2_EXHAUSTIVE_OK maps=" + str(maps) + " forth=" + str(l2_f) + " back=" + str(l2_b))
    print("CONCRETE_F2_F3_F0_OK f2=" + str((f2_f, f2_b)) + " f3=" + str((f3_f, f3_b)))
    print("THM3_CONSISTENCY_OK i_plus=" + str(ip) + " i_minus=" + str(im))
    print("NEG_CONTROLS_OK")
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
