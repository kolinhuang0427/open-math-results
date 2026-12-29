import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_attr = 0
    bad_names = 0
    banned_names = {
        "eval", "exec", "compile", "__import__", "float", "complex",
        "pow", "input", "breakpoint", "globals", "locals", "vars",
    }
    banned_attrs = {
        "system", "popen", "urlopen", "Request", "socket", "randint",
        "random", "sqrt", "exp", "log", "truediv",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module or "")
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                fconsts += 1
            elif isinstance(node.value, complex):
                cconsts += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id == "open":
                    open_calls += 1
                elif node.func.id in banned_names:
                    bad_names += 1
            elif isinstance(node.func, ast.Attribute):
                if node.func.attr in banned_attrs:
                    bad_attr += 1
    assert imports == {"ast", "sys"}, imports
    for forbidden in ("Div", "FloorDiv", "Mod", "Pow"):
        assert forbidden not in binops and forbidden not in augops, (
            forbidden, binops, augops
        )
    assert fconsts == 0 and cconsts == 0, (fconsts, cconsts)
    assert open_calls == 1 and bad_attr == 0 and bad_names == 0
    print(
        f"AST_SELF_AUDIT=PASS imports={sorted(imports)} "
        f"binops={sorted(binops)} augops={sorted(augops)} unops={sorted(unops)} "
        f"fconsts={fconsts} cconsts={cconsts} open_calls={open_calls} "
        f"bad_attr={bad_attr} bad_names={bad_names}"
    )


def fact(n):
    res = 1
    i = 2
    while i <= n:
        res *= i
        i += 1
    return res


def sigma(p, r):
    return p[1:r] + (p[0],) + p[r:]


def encode_u_k(x, n):
    idx = x.index(n)
    return (x[idx + 1:] + x[:idx], idx + 1)


def decode_u_k(u, k, n):
    if k == 1:
        return (n,) + u
    split = n - k
    return u[split:] + (n,) + u[:split]


def recycle_one(r, n):
    assert 2 <= r <= n - 1
    return [n, n] + [n - 1] * (r - 1) + [n] * (n - r - 1)


def recycle_seq(seq, n):
    out = []
    for r in seq:
        out.extend(recycle_one(r, n))
    return out


def rewind_seq(seq, k):
    assert len(seq) >= 2 and seq[-2] == k - 1 and seq[-1] == k - 1
    assert max(seq) == k - 1
    t_part = seq[:-2]
    out = t_part + [k - 1, k]
    c = 0
    while c < k - 2:
        out.extend(t_part + [k])
        c += 1
    out.extend(t_part + [k - 1, k])
    out.extend([k] * (k - 2))
    return out


def build_W(max_k):
    w = {2: [2, 2]}
    k = 3
    while k <= max_k:
        w[k] = rewind_seq(w[k - 1], k)
        k += 1
    return w


def build_C(max_k):
    c = {2: [2, 2]}
    k = 3
    while k <= max_k:
        c[k] = recycle_seq(c[k - 1], k)
        k += 1
    return c


def trace_ham(m, seq, allowed=None, start=None):
    if start is None:
        start = tuple(range(m, 0, -1))
    cur = start
    seen = set()
    out_r = {}
    in_r = {}
    path = []
    for r in seq:
        if allowed is not None:
            assert r in allowed
        if cur in seen:
            return (False, out_r, in_r, path, cur)
        seen.add(cur)
        path.append(cur)
        nxt = sigma(cur, r)
        out_r[cur] = r
        in_r[nxt] = r
        cur = nxt
    ok = (len(seq) == fact(m) and len(seen) == fact(m) and cur == start)
    return (ok, out_r, in_r, path, cur)


def iff_holds(m, out_r, in_r):
    for p, r in out_r.items():
        i = 2
        while i < r:
            y = sigma(p, i)
            if in_r[y] <= i:
                return False
            i += 1
    return True


def expected_a_s(k, s):
    if s == 0:
        return tuple(range(k, 0, -1))
    return (
        tuple(range(s - 1, 0, -1))
        + tuple(range(k, s + 1, -1))
        + (s, s + 1)
    )


def expected_m_s(k, s):
    return (
        tuple(range(s, 0, -1))
        + tuple(range(k, s + 1, -1))
        + (s + 1,)
    )


def check_lemma1(max_n):
    for n in range(3, max_n + 1):
        start = tuple(range(n - 1, 0, -1))
        if n <= 6:
            perms = []
            used = [False] * n
            buf = [0] * (n - 1)

            def gen(depth):
                if depth == n - 1:
                    perms.append(tuple(buf))
                    return
                val = 1
                while val <= n - 1:
                    if not used[val]:
                        used[val] = True
                        buf[depth] = val
                        gen(depth + 1)
                        used[val] = False
                    val += 1

            gen(0)
        else:
            perms = [start]
        for p in perms:
            for k in range(1, n + 1):
                x = decode_u_k(p, k, n)
                assert encode_u_k(x, n) == (p, k)
            for r in range(2, n):
                blk = recycle_one(r, n)
                assert len(blk) == n
                assert set(blk).issubset({n - 1, n})
                cur = (n,) + p
                got = []
                for step in blk:
                    got.append(encode_u_k(cur, n))
                    cur = sigma(cur, step)
                assert cur == (n,) + sigma(p, r)
                exp = [(p, 1), (p, n), (p, n - 1)]
                i = 2
                while i < r:
                    exp.append((sigma(p, i), n - i))
                    i += 1
                q = sigma(p, r)
                ell = 0
                while ell <= n - r - 2:
                    exp.append((q, n - r - ell))
                    ell += 1
                assert got == exp


def check_all_G3_ham_cycles():
    start = (3, 2, 1)
    cycles = []

    def dfs(cur, visited, seq):
        if len(seq) == 6:
            if cur == start:
                cycles.append(list(seq))
            return
        for r in (2, 3):
            nxt = sigma(cur, r)
            if len(seq) == 5:
                if nxt == start:
                    seq.append(r)
                    dfs(nxt, visited, seq)
                    seq.pop()
            elif nxt not in visited:
                visited.add(nxt)
                seq.append(r)
                dfs(nxt, visited, seq)
                seq.pop()
                visited.remove(nxt)

    dfs(start, {start}, [])
    yes_cnt = 0
    no_cnt = 0
    for seq in cycles:
        ok3, out3, in3, _, _ = trace_ham(3, seq, {2, 3})
        assert ok3
        pred = iff_holds(3, out3, in3)
        rec_ok, _, _, _, _ = trace_ham(4, recycle_seq(seq, 4), {3, 4})
        assert pred == rec_ok
        if pred:
            yes_cnt += 1
        else:
            no_cnt += 1
    return (len(cycles), yes_cnt, no_cnt)


def check_theorem_B(W, max_k):
    for k in range(2, max_k + 1):
        seq = W[k]
        assert len(seq) == fact(k)
        assert seq[-2] == k and seq[-1] == k
        ok, out_k, in_k, path, _ = trace_ham(k, seq, set(range(2, k + 1)))
        assert ok
        assert iff_holds(k, out_k, in_k)
        if k >= 3:
            prev_ok, out_prev, in_prev, q_path, _ = trace_ham(
                k - 1, W[k - 1], set(range(2, k))
            )
            assert prev_ok
            m = fact(k - 1) - 2
            pos = 0
            for s in range(k):
                a_s = expected_a_s(k, s)
                assert path[pos] == a_s
                row_len = m + 2 if (s == 0 or s == k - 1) else m + 1
                for t in range(row_len):
                    q_t = q_path[t]
                    beta_qt = tuple(a_s[k - c - 1] for c in q_t) + (s + 1,)
                    x = path[pos + t]
                    assert x == beta_qt
                    if t == 0:
                        assert in_k[x] == k
                    elif t <= m:
                        assert in_k[x] == in_prev[q_t]
                    else:
                        assert s == 0 or s == k - 1
                        assert in_k[x] == k - 1 == in_prev[q_t]
                    if t < m:
                        assert out_k[x] == out_prev[q_t]
                    elif t == m:
                        if s == 0 or s == k - 1:
                            assert out_k[x] == k - 1 == out_prev[q_t]
                        else:
                            assert out_k[x] == k
                    else:
                        assert out_k[x] == k
                pos += row_len
            idx = 0
            while idx < k - 2:
                s = k - 2 - idx
                x = path[pos + idx]
                assert x == expected_m_s(k, s)
                assert in_k[x] == k and out_k[x] == k
                idx += 1
            assert pos + k - 2 == len(path)


def main():
    ast_self_audit(__file__)
    check_lemma1(6)
    g3_total, g3_yes, g3_no = check_all_G3_ham_cycles()
    W = build_W(7)
    check_theorem_B(W, 7)

    # Check Conjecture 1 directly for n=3..8
    for n in range(3, 9):
        ok, _, _, _, _ = trace_ham(n, recycle_seq(W[n - 1], n), {n - 1, n})
        assert ok

    # Check paper's counterexample on G_4 (p. 807) from two distinct start vertices
    paper_s = [
        3, 3, 2, 3, 4, 2, 3, 4, 2, 3, 3, 4,
        4, 2, 3, 3, 2, 3, 4, 4, 4, 3, 4, 4,
    ]
    ok4, out4, in4, _, _ = trace_ham(4, paper_s, {2, 3, 4})
    assert ok4
    assert not iff_holds(4, out4, in4)
    assert out4[(3, 4, 2, 1)] == 4 and in4[(4, 2, 3, 1)] == 2
    assert sigma((3, 4, 2, 1), 3) == (4, 2, 3, 1)
    assert decode_u_k((4, 2, 3, 1), 2, 5) == (1, 5, 4, 2, 3)
    rec_ok, _, _, _, _ = trace_ham(5, recycle_seq(paper_s, 5), {4, 5})
    assert not rec_ok
    rec_ok_alt, _, _, _, _ = trace_ham(
        5, recycle_seq(paper_s, 5), {4, 5}, start=(1, 2, 3, 4, 5)
    )
    assert not rec_ok_alt
    cur_p = (5, 4, 3, 2, 1)
    seen_p = set()
    dups_p = []
    for r_p in recycle_seq(paper_s, 5):
        if cur_p in seen_p:
            dups_p.append(cur_p)
        seen_p.add(cur_p)
        cur_p = sigma(cur_p, r_p)
    assert len(dups_p) == 3 and (1, 5, 4, 2, 3) in dups_p

    # Check canonical recycle sequences C_{n-1} for n=3..7
    C = build_C(6)
    for n in range(3, 8):
        ok_c, out_c, in_c, _, _ = trace_ham(n - 1, C[n - 1], set(range(2, n)))
        assert ok_c and iff_holds(n - 1, out_c, in_c)
        ok_rc, _, _, _, _ = trace_ham(n, recycle_seq(C[n - 1], n), {n - 1, n})
        assert ok_rc

    print(
        f"SW12_VERIFY_OK lemma1_n=3..6 g3_cycles={g3_total}(yes={g3_yes},no={g3_no}) "
        f"thmB_k=2..7 conj1_n=3..8 paper_ce_dup=15423 paper_ce_alt=FAIL "
        f"canon_C_n=3..7 ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
