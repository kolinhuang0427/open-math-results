"""Pure-integer verification for Hancock, Pattinson & Ghani (LMCS 2009) §5 stream-processor equality."""
import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(nd, ast.Constant) and isinstance(nd.value, (float, complex)):
            fconsts = fconsts + 1
        elif isinstance(nd, ast.BinOp):
            binops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.AugAssign):
            augops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.UnaryOp):
            unops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) and nd.func.id == "open":
            open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"]
    assert set(binops).issubset({"Add", "Mult", "Sub"})
    assert sorted(augops) == []
    assert sorted(unops) == []
    assert fconsts == 0
    assert open_calls == 1
    return sorted(imports), sorted(binops), sorted(augops), sorted(unops), fconsts, open_calls, nodes


def eat_tab(tree, inp):
    idx = 0
    cur = tree
    while cur[0] == "Get":
        if idx >= len(inp):
            return None
        cur = cur[1][inp[idx]]
        idx = idx + 1
    return (cur[1], inp[idx:])


def eat_pab(aut, state, inp, max_out):
    out = []
    rem = inp
    cur_state = state
    for _ in range(max_out):
        res = eat_tab(aut[cur_state], rem)
        if res is None:
            break
        pair = res[0]
        rem = res[1]
        out.append(pair[0])
        cur_state = pair[1]
    return tuple(out)


def chi_step(mode, post_tree, pre_tree, post_aut, pre_aut):
    if mode == "lazy":
        if post_tree[0] == "Ret":
            c, pbc = post_tree[1]
            return ("Ret", (c, (pbc, pre_tree)))
        if pre_tree[0] == "Ret":
            b, pab = pre_tree[1]
            return chi_step(mode, post_tree[1][b], pre_aut[pab], post_aut, pre_aut)
        t0 = chi_step(mode, post_tree, pre_tree[1][0], post_aut, pre_aut)
        t1 = chi_step(mode, post_tree, pre_tree[1][1], post_aut, pre_aut)
        return ("Get", (t0, t1))
    if pre_tree[0] == "Get":
        t0 = chi_step(mode, post_tree, pre_tree[1][0], post_aut, pre_aut)
        t1 = chi_step(mode, post_tree, pre_tree[1][1], post_aut, pre_aut)
        return ("Get", (t0, t1))
    if post_tree[0] == "Get":
        b, pab = pre_tree[1]
        return chi_step(mode, post_tree[1][b], pre_aut[pab], post_aut, pre_aut)
    c, pbc = post_tree[1]
    return ("Ret", (c, (pbc, pre_tree)))


def eval_comp_tree(mode, tree, post_aut, pre_aut, inp, max_out):
    out = []
    rem = inp
    cur_tree = tree
    for _ in range(max_out):
        idx = 0
        t = cur_tree
        while t[0] == "Get":
            if idx >= len(rem):
                return tuple(out)
            t = t[1][rem[idx]]
            idx = idx + 1
        c, next_pair = t[1]
        out.append(c)
        rem = rem[idx:]
        pbc_state, pre_tree = next_pair
        cur_tree = chi_step(mode, post_aut[pbc_state], pre_tree, post_aut, pre_aut)
    return tuple(out)


def eat_pref(code_fn, prefix, k):
    """Bounded evaluator for raw code c(chunk, consumed_prefix) -> ('Ret', b) | ('Get',)."""
    pos = 0
    chunk = 0
    while True:
        tag = code_fn(chunk, prefix[:pos])
        if tag[0] == "Ret":
            if chunk == k:
                return tag[1]
            chunk = chunk + 1
        else:
            if pos >= len(prefix):
                return None
            pos = pos + 1


def all_streams(length):
    streams = [()]
    for _ in range(length):
        nxt = []
        for s in streams:
            nxt.append(s + (0,))
            nxt.append(s + (1,))
        streams = nxt
    return streams


def main():
    ast_info = ast_self_audit(sys.argv[0])
    streams = all_streams(5)
    assert len(streams) == 32

    # 1. T_A B and P_AB non-uniqueness + lazy/greedy composition (§2.1, §3.1, §4.1)
    t_const0 = ("Ret", 0)
    t_const0_read = ("Get", (("Ret", 0), ("Ret", 0)))
    assert t_const0 != t_const0_read
    for s in streams:
        r1 = eat_tab(t_const0, s)
        r2 = eat_tab(t_const0_read, s)
        assert r1[0] == r2[0] == 0 and len(r1[1]) == len(r2[1]) + 1

    id_direct = {0: ("Get", (("Ret", (0, 0)), ("Ret", (1, 0))))}
    id_lookahead = {
        0: (
            "Get",
            (
                ("Get", (("Ret", (0, 1)), ("Ret", (0, 2)))),
                ("Get", (("Ret", (1, 1)), ("Ret", (1, 2)))),
            ),
        ),
        1: ("Get", (("Ret", (0, 1)), ("Ret", (0, 2)))),
        2: ("Get", (("Ret", (1, 1)), ("Ret", (1, 2)))),
    }
    assert id_direct[0] != id_lookahead[0]
    for s in streams:
        assert eat_pab(id_direct, 0, s, 4) == eat_pab(id_lookahead, 0, s, 4) == s[:4]

    const0 = {0: ("Ret", (0, 0))}
    lazy_tree = chi_step("lazy", const0[0], id_direct[0], const0, id_direct)
    greedy_tree = chi_step("greedy", const0[0], id_direct[0], const0, id_direct)
    assert lazy_tree[0] == "Ret" and greedy_tree[0] == "Get"
    for s in streams:
        ol = eval_comp_tree("lazy", lazy_tree, const0, id_direct, s, 4)
        og = eval_comp_tree("greedy", greedy_tree, const0, id_direct, s, 4)
        assert ol == og == (0, 0, 0, 0)
    assert eval_comp_tree("lazy", lazy_tree, const0, id_direct, (), 1) == (0,)
    assert eval_comp_tree("greedy", greedy_tree, const0, id_direct, (), 1) == ()

    flip = {0: ("Get", (("Ret", (1, 0)), ("Ret", (0, 0))))}
    fl_lazy = chi_step("lazy", flip[0], flip[0], flip, flip)
    fl_greedy = chi_step("greedy", flip[0], flip[0], flip, flip)
    for s in streams:
        assert eval_comp_tree("lazy", fl_lazy, flip, flip, s, 5) == s
        assert eval_comp_tree("greedy", fl_greedy, flip, flip, s, 5) == s[:4]

    # 2. Dense-set kernel agreement & finite disagreement witness (Theorem A1)
    def id_dir_c(chunk, seen):
        return ("Get",) if len(seen) <= chunk else ("Ret", seen[chunk])

    def id_look_c(chunk, seen):
        return ("Get",) if len(seen) <= chunk + 1 else ("Ret", seen[chunk])

    def flip_c(chunk, seen):
        return ("Get",) if len(seen) <= chunk else ("Ret", 1 - seen[chunk])

    for s in streams:
        for k in range(4):
            v1 = eat_pref(id_dir_c, s, k)
            v2 = eat_pref(id_look_c, s, k)
            assert v1 is not None and v2 is not None and v1 == v2
    assert eat_pref(id_dir_c, (0,), 0) == 0 and eat_pref(flip_c, (0,), 0) == 1

    # 3. Pi^0_1 reductions p_i (Baire) and p'_i (Cantor) from not-HALT (Theorem A2)
    def q0_c(chunk, seen):
        return ("Ret", 0)

    def make_baire_pm(halt_step):
        def pm(chunk, seen):
            if len(seen) == chunk:
                return ("Get",)
            if len(seen) == chunk + 1 and halt_step is not None and seen[chunk] >= halt_step:
                return ("Ret", 1)
            return ("Ret", 0)
        return pm

    def make_cantor_pm(halt_step):
        def pm(chunk, seen):
            if halt_step is not None and chunk >= halt_step:
                return ("Ret", 1)
            return ("Ret", 0)
        return pm

    pm_div = make_baire_pm(None)
    pm_halt = make_baire_pm(4)
    for a in range(10):
        assert eat_pref(pm_div, (a,), 0) == eat_pref(q0_c, (a,), 0) == 0
    assert eat_pref(pm_halt, (3,), 0) == 0 and eat_pref(pm_halt, (4,), 0) == 1

    cp_div = make_cantor_pm(None)
    cp_halt = make_cantor_pm(4)
    for k in range(8):
        assert eat_pref(cp_div, (), k) == eat_pref(q0_c, (), k) == 0
    assert eat_pref(cp_halt, (), 3) == 0 and eat_pref(cp_halt, (), 4) == 1

    # 4. Pi^1_1 membership reduction c_T from WF (Theorem B1)
    def ct_wf(chunk, seen):
        if chunk == 0 and len(seen) < 2:
            return ("Get",)
        return ("Ret", 0)

    def ct_inf(chunk, seen):
        if chunk == 0 and all(b == 0 for b in seen):
            return ("Get",)
        return ("Ret", 0)

    for s in all_streams(2):
        assert eat_pref(ct_wf, s, 0) == 0
    assert eat_pref(ct_inf, (0, 0, 0, 0, 0), 0) is None
    assert eat_pref(ct_inf, (1,), 0) == 0

    # 5. Pi^0_2 Cantor membership reduction d_e from TOT (Theorem B2, Konig witness)
    def make_cantor_tot(halt_times):
        def de(chunk, seen):
            t = halt_times[chunk] if chunk < len(halt_times) else 0
            if t is not None and len(seen) >= t:
                return ("Ret", 0)
            return ("Get",)
        return de

    de_tot = make_cantor_tot((2, 3))
    de_nontot = make_cantor_tot((2, None))
    for s in all_streams(3):
        assert eat_pref(de_tot, s, 1) == 0
    for s in all_streams(6):
        assert eat_pref(de_nontot, s, 1) is None

    print(
        f"AST_SELF_AUDIT=PASS imports={ast_info[0]} binops={ast_info[1]} augops={ast_info[2]} "
        f"unops={ast_info[3]} fconsts={ast_info[4]} open_calls={ast_info[5]} nodes={ast_info[6]}"
    )
    print(
        "CLEAN_GHP09_STREAM_PROC_EQ_OK streams=32 pi01_witness=True wf_sep=True cantor_pi02=True | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
    sys.exit(0)
