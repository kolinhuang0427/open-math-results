import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    banned = []
    banned_bin = (
        "Div",
        "FloorDiv",
        "Mod",
        "Pow",
        "LShift",
        "RShift",
        "BitOr",
        "BitXor",
        "BitAnd",
    )
    banned_calls = (
        "eval",
        "exec",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
        "compile",
        "globals",
        "locals",
        "vars",
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            banned.append(("ImportFrom", str(node.module)))
        elif isinstance(node, ast.BinOp):
            op = type(node.op).__name__
            binops.add(op)
            if op in banned_bin:
                banned.append(("BinOp", op))
        elif isinstance(node, ast.AugAssign):
            op = type(node.op).__name__
            augops.add(op)
            if op in banned_bin:
                banned.append(("AugAssign", op))
        elif isinstance(node, ast.UnaryOp):
            op = type(node.op).__name__
            unops.add(op)
            if op == "Invert":
                banned.append(("UnaryOp", op))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                fconsts = fconsts + 1
                banned.append(("Float", node.value))
            elif isinstance(node.value, complex):
                cconsts = cconsts + 1
                banned.append(("Complex", node.value))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id == "open":
                    open_calls = open_calls + 1
                elif node.func.id in banned_calls:
                    banned.append(("Call", node.func.id))
            elif isinstance(node.func, ast.Attribute) and node.func.attr == "open":
                banned.append(("AttrOpen", node.func.attr))
    assert sorted(set(imports)) == ["ast", "sys"], f"bad imports: {imports}"
    assert fconsts == 0 and cconsts == 0
    assert open_calls == 1, f"bad open_calls: {open_calls}"
    assert not banned, f"banned AST nodes: {banned}"
    return (
        f"AST_SELF_AUDIT=PASS imports={sorted(set(imports))} "
        f"binops={sorted(binops)} augops={sorted(augops)} unops={sorted(unops)} "
        f"fconsts={fconsts} cconsts={cconsts} open_calls={open_calls} "
        f"nodes={sum(1 for _ in ast.walk(tree))}"
    )


def rem4(n):
    r = n
    while r >= 4:
        r = r - 4
    return r


def pow4(k):
    res = 1
    for _ in range(k):
        res = res * 4
    return res


def apply_g(seq, g):
    out = []
    for c in seq:
        out.extend(g[c])
    return out


def factors_of(seq, L):
    fs = set()
    for i in range(len(seq) - L + 1):
        fs.add(seq[i : i + L])
    return fs


def max_len_per(seq, p):
    mx = 0
    cur = 0
    for i in range(len(seq) - p):
        if seq[i] == seq[i + p]:
            cur = cur + 1
            if cur > mx:
                mx = cur
        else:
            cur = 0
    return p + mx


def p_h_formula(n):
    if n == 1:
        return 4
    if n == 2:
        return 12
    if n == 3:
        return 28
    if n == 4:
        return 44
    if n == 5:
        return 60
    k = 1
    while pow4(k + 1) + 1 < n:
        k = k + 1
    pk = pow4(k)
    if n <= 2 * pk:
        return 20 * n - 4 * pk - 24
    if n <= 3 * pk + 2:
        return 16 * n + 4 * pk - 24
    return 12 * n + 16 * pk - 16


def h_a_formula(m):
    if m <= 4:
        return 4
    k = 1
    while pow4(k + 1) < m:
        k = k + 1
    pk = pow4(k)
    if m <= 2 * pk - 1:
        return 8
    return 4


def h_b_formula(m):
    if m == 1:
        return 4
    if m <= 5:
        return 12
    k = 1
    while pow4(k + 1) < m:
        k = k + 1
    pk = pow4(k)
    if m <= 3 * pk + 1:
        return 12
    return 8


def w_rs_counts(w, pair_id, m):
    ext = {}
    for i in range(len(w) - m):
        f = w[i : i + m]
        if f not in ext:
            ext[f] = set()
        ext[f].add(w[i + m])
    tA = 0
    tB = 0
    for v in ext.values():
        pids = {pair_id[x] for x in v}
        has_same = len(v) > len(pids)
        has_cross = len(pids) > 1
        if has_same:
            tA = tA + 1
        if has_cross:
            tB = tB + 1
    return tA, tB


def q_counts(w, h, pair_id, m):
    ext = {}
    for i in range(len(w) - m):
        key = (h[w[i]],) + w[i + 1 : i + m]
        if key not in ext:
            ext[key] = set()
        ext[key].add(w[i + m])
    qA = 0
    qB = 0
    max_same_pairs = 0
    for v in ext.values():
        by_pid = {}
        for x in v:
            pid = pair_id[x]
            if pid not in by_pid:
                by_pid[pid] = set()
            by_pid[pid].add(x)
        n_same = 0
        for xs in by_pid.values():
            if len(xs) >= 2:
                n_same = n_same + 1
        if n_same > max_same_pairs:
            max_same_pairs = n_same
        qA = qA + n_same
        if len(by_pid) >= 2:
            qB = qB + 1
    return qA, qB, max_same_pairs


def h_rs_breakdown(s, h_mods5, m):
    ext = {}
    for i in range(len(s) - m):
        u = s[i : i + m]
        if u not in ext:
            ext[u] = set()
        ext[u].add(s[i + m])
    hA = 0
    hB = 0
    max_deg = 0
    for u, v in ext.items():
        if len(v) > max_deg:
            max_deg = len(v)
        if len(v) > 1:
            assert len(v) == 2, (m, u, v)
            s_res = next(iter(h_mods5[u[:5]]))
            e_res = rem4(s_res + m - 1)
            if e_res == 2:
                hA = hA + 1
            elif e_res == 3:
                hB = hB + 1
            else:
                raise AssertionError(f"unexpected end residue {e_res} at m={m}")
    return hA, hB, max_deg


def main():
    audit_line = ast_self_audit(__file__)
    print(audit_line)

    # Theorem 10 (Seebold 2007, DMTCS 9:2, p. 224):
    # letters 1..8 represent omega_1..omega_8; coding 0=u, 1=bar_u, 2=r, 3=bar_r.
    g = {
        1: (3, 1, 2, 7),
        2: (3, 1, 2, 8),
        3: (1, 3, 4, 5),
        4: (1, 3, 4, 6),
        5: (8, 6, 5, 3),
        6: (8, 6, 5, 4),
        7: (6, 8, 7, 1),
        8: (6, 8, 7, 2),
    }
    h = {1: 0, 2: 3, 3: 2, 4: 1, 5: 2, 6: 1, 7: 0, 8: 3}
    sig = {1: 3, 2: 4, 3: 1, 4: 2, 5: 7, 6: 8, 7: 5, 8: 6}
    rho = {0: 2, 2: 0, 1: 3, 3: 1}
    pair_id = {1: 0, 2: 0, 3: 1, 4: 1, 5: 2, 6: 2, 7: 3, 8: 3}

    # 1. Morphism symmetries, injectivity, pair preservation, and 2-cycles
    phi = {}
    for x in range(1, 9):
        assert g[sig[x]] == tuple(sig[c] for c in g[x])
        assert h[sig[x]] == rho[h[x]]
        assert h[g[x][3]] == h[x]
        phi[x] = tuple(h[c] for c in g[x])

    # Suffix injectivity (8 distinct images)
    assert len({g[x][3] for x in range(1, 9)}) == 8
    assert len({g[x][2:4] for x in range(1, 9)}) == 8
    assert len({g[x][1:4] for x in range(1, 9)}) == 8
    assert len(set(g.values())) == 8
    assert len({phi[x][2:4] for x in range(1, 9)}) == 8
    assert len({phi[x][1:4] for x in range(1, 9)}) == 8
    assert len(set(phi.values())) == 8

    # Prefix coding h(g(x)[r]) for r in {0, 1, 2} determines pair_id(x) uniquely
    for r in (0, 1, 2):
        for x in range(1, 9):
            for y in range(1, 9):
                assert (h[g[x][r]] == h[g[y][r]]) == (pair_id[x] == pair_id[y])

    # PAIR_PRESERVED_ALL_R and same-pair preservation at position 3
    for r in range(4):
        for x in range(1, 9):
            for y in range(1, 9):
                assert (pair_id[g[x][r]] == pair_id[g[y][r]]) == (pair_id[x] == pair_id[y])
    for t in range(1, 5):
        assert pair_id[g[2 * t - 1][3]] == pair_id[g[2 * t][3]]
        assert g[2 * t - 1][3] != g[2 * t][3]
        assert h[g[2 * t - 1][3]] != h[g[2 * t][3]]

    # 2-cycles for witness family: gamma'(7)[3]=1, gamma'(1)[3]=7 and gamma'(1)[0]=3, gamma'(3)[0]=1
    assert g[7][3] == 1 and g[1][3] == 7 and h[1] == 0 and h[7] == 0
    assert g[1][0] == 3 and g[3][0] == 1 and h[1] != h[3]

    # 2. Exact F_2(W) closure, F_2(g^2(1)) subset f2, exact F_3(W), sync_w4, sync_h5
    f2 = {(1, 3)}
    while True:
        nf = set(f2)
        for a, b in f2:
            ww = g[a] + g[b]
            for i in range(len(ww) - 1):
                nf.add((ww[i], ww[i + 1]))
        if nf == f2:
            break
        f2 = nf
    assert len(f2) == 24
    nf_g = set()
    for a, b in f2:
        ww = g[a] + g[b]
        for i in range(len(ww) - 1):
            nf_g.add((ww[i], ww[i + 1]))
    assert nf_g == f2
    assert {(sig[a], sig[b]) for (a, b) in f2} == f2

    g2_1 = tuple(apply_g(g[1], g))
    assert g2_1[0] == 1 and (1, 3) in factors_of(g2_1, 2)
    assert factors_of(g2_1, 2).issubset(f2)

    w_mods4 = {}
    h_mods5 = {}
    f3 = set()
    for a, b in f2:
        ww = g[a] + g[b]
        hh = phi[a] + phi[b]
        for i in range(len(ww) - 2):
            f3.add(ww[i : i + 3])
        for r in range(4):
            wf = ww[r : r + 4]
            if wf not in w_mods4:
                w_mods4[wf] = set()
            w_mods4[wf].add(r)
            hf = hh[r : r + 5]
            if hf not in h_mods5:
                h_mods5[hf] = set()
            h_mods5[hf].add(r)
    assert len(f3) == 40
    assert len(w_mods4) == 56 and all(len(v) == 1 for v in w_mods4.values())
    assert len(h_mods5) == 60 and all(len(v) == 1 for v in h_mods5.values())

    # TYPE_B_EXT_PAIRS == 2 for all 8 letters
    for x in range(1, 9):
        ext_pids = {pair_id[b] for (a, b) in f2 if a == x}
        assert len(ext_pids) == 2

    # Base case k=0 of P(k): no (x, x, z) in F_3(W) with pair_id(z) == pair_id(x)
    bad_xxz = sum(1 for (a, b, c) in f3 if a == b and pair_id[c] == pair_id[a])
    assert bad_xxz == 0

    # 3. Build exact prefix of length 4^9 = 262144 (F_2, F_3 stabilize at k=5, len=1024)
    w_list = [1]
    for k in range(1, 10):
        w_list = apply_g(w_list, g)
        if k == 4:
            g4_1 = tuple(w_list)
        if k == 5:
            wt5 = tuple(w_list)
            assert len(wt5) == 1024
            assert factors_of(wt5, 2) == f2
            assert factors_of(wt5, 3) == f3
    w = tuple(w_list)
    assert len(w) == pow4(9)
    s = tuple(h[c] for c in w)
    w64 = w[:65536]
    s64 = s[:65536]
    assert factors_of(w64, 2) == f2 and factors_of(w64, 3) == f3

    # Check exact p_H(n) on 4^9 = 262144 prefix for n = 1..270 (covers k=1,2,3,4 transitions)
    alpha = ("u", "U", "r", "R")
    s_str = "".join(alpha[c] for c in s)
    for n in range(1, 271):
        cnt = len(factors_of(s_str, n))
        assert cnt == p_h_formula(n), f"p_H mismatch at n={n}: {cnt} vs {p_h_formula(n)}"

    # 4. Exact F_4 and F_5 collision lemma for (h(a_0), a_1, ..., a_{m-1})
    f4_col = {}
    for i in range(len(w64) - 3):
        f = w64[i : i + 4]
        key = (h[f[0]],) + f[1:]
        if key not in f4_col:
            f4_col[key] = set()
        f4_col[key].add((rem4(i), f[0]))
    f4_multi = {k: sorted(v) for k, v in f4_col.items() if len(v) > 1}
    f4_non_res3 = {k: v for k, v in f4_multi.items() if any(res != 3 for res, _ in v)}
    assert len(f4_multi) == 12 and len(f4_non_res3) == 4
    assert sorted(f4_non_res3.keys()) == [
        (0, 2, 8, 6),
        (1, 5, 3, 1),
        (2, 4, 6, 8),
        (3, 7, 1, 3),
    ]

    f5_col = {}
    for i in range(len(w64) - 4):
        f = w64[i : i + 5]
        key = (h[f[0]],) + f[1:]
        if key not in f5_col:
            f5_col[key] = set()
        f5_col[key].add((rem4(i), f[0]))
    f5_multi = {k: sorted(v) for k, v in f5_col.items() if len(v) > 1}
    f5_non_res3 = {k: v for k, v in f5_multi.items() if any(res != 3 for res, _ in v)}
    assert len(f5_multi) == 12 and len(f5_non_res3) == 0

    # 5. Exact base cases and finite checks for t_A, t_B, q_A, q_B, h_A, h_B, and d^+(u) = 2
    tA1, tB1 = w_rs_counts(w64, pair_id, 1)
    tA2, tB2 = w_rs_counts(w64, pair_id, 2)
    tA3, tB3 = w_rs_counts(w64, pair_id, 3)
    tA4, tB4 = w_rs_counts(w64, pair_id, 4)
    assert (tA1, tB1) == (8, 8)
    assert (tA2, tB2) == (4, 12)
    assert (tA3, tB3) == (4, 12)
    assert (tA4, tB4) == (8, 8)

    qA_bases = []
    qB_bases = []
    for j in range(1, 5):
        qAj, qBj, max_sp = q_counts(w64, h, pair_id, j)
        assert max_sp <= 1, (j, max_sp)
        qA_bases.append(qAj)
        qB_bases.append(qBj)
    assert qA_bases == [4, 4, 4, 4], qA_bases
    assert qB_bases == [4, 12, 12, 12], qB_bases
    # Extra boundary checks for q_B at 5, 13, 14..16, 49, 53
    assert q_counts(w64, h, pair_id, 5)[1] == 12
    assert q_counts(w64, h, pair_id, 13)[1] == 12
    assert [q_counts(w64, h, pair_id, j)[1] for j in (14, 15, 16)] == [8, 8, 8]
    assert q_counts(w64, h, pair_id, 49)[1] == 12
    assert q_counts(w64, h, pair_id, 53)[1] == 8
    # Extra boundary checks for q_A at 5..8, 16, 17
    assert [q_counts(w64, h, pair_id, j)[0] for j in (5, 6, 7, 8)] == [8, 8, 8, 4]
    assert q_counts(w64, h, pair_id, 16)[0] == 4
    assert q_counts(w64, h, pair_id, 17)[0] == 8

    # Verify h_A, h_B, and d^+(u) = 2 for all H-RS factors of length m = 5..68
    for m in range(5, 69):
        hA, hB, max_deg = h_rs_breakdown(s64, h_mods5, m)
        assert max_deg == 2, (m, max_deg)
        assert hA == h_a_formula(m), (m, hA, h_a_formula(m))
        assert hB == h_b_formula(m), (m, hB, h_b_formula(m))

    # 6. Theorem 2 finite checks: witness (7, 1, 1, 3), L_W(1..8), L_H(1..8), squares in p=1..260
    f4_g4 = factors_of(g4_1, 4)
    assert (7, 1, 1, 3) in f4_g4
    wit_idx = -1
    for i in range(len(g4_1) - 3):
        if g4_1[i : i + 4] == (7, 1, 1, 3):
            wit_idx = i
            break
    assert wit_idx >= 0

    seq = [7, 1, 1, 3]
    wit_ok = 0
    for k in range(6):
        hs = [h[c] for c in seq]
        pk = pow4(k)
        assert hs[pk - 1] == hs[2 * pk - 1]
        assert hs[pk : 2 * pk] == hs[2 * pk : 3 * pk]
        assert hs[2 * pk] != hs[3 * pk]
        wit_ok = wit_ok + 1
        seq = apply_g(seq, g)

    w_lens = [max_len_per(w64, p) for p in range(1, 9)]
    h_lens = [max_len_per(s64, p) for p in range(1, 9)]
    assert w_lens == [2, 3, 4, 8, 8, 7, 8, 12], w_lens
    assert h_lens == [3, 3, 4, 9, 9, 7, 9, 12], h_lens
    for p in (3, 5, 6, 7, 8):
        assert w_lens[p - 1] <= 2 * p - 2
    for p in (2, 3, 5, 6, 7, 8):
        assert h_lens[p - 1] < 2 * p

    sq_pers = []
    pow4_lens = []
    for p in range(1, 261):
        lp = max_len_per(s64, p)
        if lp >= 2 * p:
            sq_pers.append(p)
        if p in (1, 4, 16, 64, 256):
            pow4_lens.append(lp)
        if p >= 2:
            if p == 4:
                assert lp * 4 == 9 * p
            else:
                assert lp * 4 < 9 * p
    assert sq_pers == [1, 4, 16, 64, 256], sq_pers
    assert pow4_lens == [3, 9, 33, 129, 513], pow4_lens

    print(
        f"DMTCS416_VERIFY_OK f2=24 f3=40 sync_w4=56 sync_h5=60 "
        f"f4_multi=12(non_res3=4) f5_multi=12(non_res3=0) "
        f"p_h_1_270=EXACT(p257={p_h_formula(257)},p270={p_h_formula(270)}) "
        f"rs_5_68=EXACT(d+=2) qA_1_4={qA_bases} qB_1_4={qB_bases} "
        f"bad_xxz=0 wit_7113_at={wit_idx}(k0_5={wit_ok}/6) "
        f"w_lens={w_lens} h_lens={h_lens} "
        f"sq_pers={sq_pers} pow4_lens={pow4_lens} max_nonunary=9/4(p=4)"
    )
    sys.exit(0)


if __name__ == "__main__":
    main()
