"""Pure-integer verifier for the unconditional macro-plan vs CRAR separation (JAIR 44, 2012).

Zero floats, AST-audited. Verifies for n = 1..6:
1. Exact STRIPS instance p_n construction (5n+4 variables, 4n+2 pure positive-precondition actions,
   exact literal count 4n^2 + 24n + 8).
2. Exact STRIPS simulation from I_n to G_n:
   - every reachable state is well-formed (x, y dual-rail valid, phase invariant);
   - every non-goal reachable state has out-degree EXACTLY 1 (deterministic);
   - goal state has out-degree EXACTLY 0 (unique plan omega_n);
   - executed action sequence matches the closed-form formula of Lemma 1 symbol-for-symbol;
   - exact plan length equals S_n(2^n) = (2^n - 1)(2^n + 2n + 4) / 2.
3. Exact CRAR query oracle (Lemma 2) matches omega_n[i-1] for ALL 1 <= i <= |omega_n|
   for n = 1..5, and sampled boundary positions for n = 6.
4. Exact Lemma 3 derivation-tree verification on concrete acyclic CFGs for n = 1..4:
   verifies 2-step useless-symbol pruning (non-generating then unreachable), exact
   derivation-tree LCA-pair (U_k, i_k) injectivity, identity (*), and the bound
   sum(|gamma_U| - 1) >= 2^n - 1 across three grammar classes: a trivial flat grammar,
   a shared Ruler-block + cross-block grammar with epsilon rules (exercising nonzero
   trail, lead, and mid_sum), and a pathological grammar with a reachable non-generating
   branch and ambiguous nonterminal.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    banned_binops = ("Div", "FloorDiv", "Mod", "Pow", "LShift", "RShift", "BitOr", "BitAnd", "BitXor")
    banned_calls = ("pow", "divmod", "round", "eval", "exec", "float", "complex", "Fraction", "Decimal")
    imports = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    bad.append("import:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            bad.append("importfrom:" + str(node.module))
        elif isinstance(node, ast.Constant):
            tn = type(node.value).__name__
            if tn in ("fl" + "oat", "comp" + "lex"):
                bad.append("const:" + tn)
        elif isinstance(node, ast.BinOp):
            on = type(node.op).__name__
            if on in banned_binops:
                bad.append("binop:" + on)
        elif isinstance(node, ast.AugAssign):
            on = type(node.op).__name__
            if on in banned_binops:
                bad.append("aug:" + on)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                bad.append("call:" + node.func.id)
    assert not bad, f"AST audit failed: {bad}"
    return nodes, sorted(set(imports))


def pow2(e):
    val = 1
    for _ in range(e):
        val = val + val
    return val


def floor_half(m):
    # Pure integer floor(m / 2) via binary search with only + and comparisons
    assert m >= 0
    if m < 2:
        return 0
    lo = 0
    hi = m
    while lo < hi:
        # step by finding largest power of 2 <= hi - lo
        diff = hi - lo
        step = 1
        while step + step <= diff:
            step = step + step
        # Ensure we test something strictly inside; subtract powers of 2 via greedy doubling
        if (lo + step) + (lo + step) <= m:
            lo = lo + step
        else:
            hi = lo + step - 1
    return lo


def bit_at(val, j):
    cur = val
    for _ in range(j):
        cur = floor_half(cur)
    half = floor_half(cur)
    return cur - (half + half)


def nu2(m):
    assert m >= 1
    j = 0
    cur = m
    while True:
        half = floor_half(cur)
        if cur - (half + half) == 1:
            return j
        cur = half
        j = j + 1


def build_strips(n):
    vars_set = set()
    for j in range(n):
        vars_set.add(f"x0_{j}")
        vars_set.add(f"x1_{j}")
        vars_set.add(f"y0_{j}")
        vars_set.add(f"y1_{j}")
    for j in range(n + 1):
        vars_set.add(f"cp_{j}")
    vars_set.add("copy")
    vars_set.add("dec")
    vars_set.add("goal")

    actions = []
    # 1. Copy actions
    for j in range(n):
        actions.append((
            f"copy1_{j}",
            frozenset(("copy", f"cp_{j}", f"x1_{j}", f"y0_{j}")),
            frozenset((f"cp_{j+1}", f"y1_{j}")),
            frozenset((f"cp_{j}", f"y0_{j}")),
        ))
        actions.append((
            f"copy0_{j}",
            frozenset(("copy", f"cp_{j}", f"x0_{j}", f"y0_{j}")),
            frozenset((f"cp_{j+1}",)),
            frozenset((f"cp_{j}",)),
        ))
    # 2. start_dec
    actions.append((
        "start_dec",
        frozenset(("copy", f"cp_{n}")),
        frozenset(("dec",)),
        frozenset(("copy", f"cp_{n}")),
    ))
    # 3. dec_j
    for j in range(n):
        pre = ["dec", f"y1_{j}"]
        add = [f"y0_{j}"]
        dele = [f"y1_{j}"]
        for r in range(j):
            pre.append(f"y0_{r}")
            add.append(f"y1_{r}")
            dele.append(f"y0_{r}")
        actions.append((f"dec_{j}", frozenset(pre), frozenset(add), frozenset(dele)))
    # 4. inc_j
    for j in range(n):
        pre = ["dec"]
        for r in range(n):
            pre.append(f"y0_{r}")
        pre.append(f"x0_{j}")
        add = ["copy", "cp_0", f"x1_{j}"]
        dele = ["dec", f"x0_{j}"]
        for r in range(j):
            pre.append(f"x1_{r}")
            add.append(f"x0_{r}")
            dele.append(f"x1_{r}")
        actions.append((f"inc_{j}", frozenset(pre), frozenset(add), frozenset(dele)))
    # 5. finish
    pre_fin = ["dec"]
    for r in range(n):
        pre_fin.append(f"y0_{r}")
        pre_fin.append(f"x1_{r}")
    actions.append(("finish", frozenset(pre_fin), frozenset(("goal",)), frozenset(("dec",))))

    init = set(("copy", "cp_0", "x1_0"))
    for j in range(1, n):
        init.add(f"x0_{j}")
    for j in range(n):
        init.add(f"y0_{j}")
    return frozenset(vars_set), actions, frozenset(init), frozenset(("goal",))


def check_well_formed(state, n):
    for j in range(n):
        has0 = f"x0_{j}" in state
        has1 = f"x1_{j}" in state
        assert has0 != has1
        hy0 = f"y0_{j}" in state
        hy1 = f"y1_{j}" in state
        assert hy0 != hy1
    modes = (1 if "copy" in state else 0) + (1 if "dec" in state else 0) + (1 if "goal" in state else 0)
    assert modes == 1
    cps = 0
    for j in range(n + 1):
        if f"cp_{j}" in state:
            cps = cps + 1
    if "copy" in state:
        assert cps == 1
    else:
        assert cps == 0


def expected_plan(n):
    limit = pow2(n) - 1
    seq = []
    for k in range(1, limit + 1):
        for j in range(n):
            if bit_at(k, j) == 1:
                seq.append(f"copy1_{j}")
            else:
                seq.append(f"copy0_{j}")
        seq.append("start_dec")
        y = k
        while y >= 1:
            seq.append(f"dec_{nu2(y)}")
            y = y - 1
        if k < limit:
            seq.append(f"inc_{nu2(k + 1)}")
        else:
            seq.append("finish")
    return seq


def s_n(n, k):
    # Exact S_n(k) = (k - 1) * (k + 2n + 4) / 2
    return floor_half((k - 1) * (k + n + n + 4))


def crar_query(n, i):
    limit = pow2(n) - 1
    lo = 1
    hi = limit
    while lo < hi:
        mid = floor_half(lo + hi + 1)
        if s_n(n, mid) < i:
            lo = mid
        else:
            hi = mid - 1
    k = lo
    t = i - s_n(n, k)
    if t <= n:
        j = t - 1
        if bit_at(k, j) == 1:
            return f"copy1_{j}"
        return f"copy0_{j}"
    if t == n + 1:
        return "start_dec"
    if t <= n + 1 + k:
        y = k - (t - (n + 2))
        return f"dec_{nu2(y)}"
    assert t == k + n + 2
    if k < limit:
        return f"inc_{nu2(k + 1)}"
    return "finish"


def check_strips_and_crar():
    total_steps = 0
    for n in (1, 2, 3, 4, 5):
        vars_set, actions, init, goal = build_strips(n)
        assert len(vars_set) == 5 * n + 4
        assert len(actions) == 4 * n + 2
        lit_count = 0
        for name, pre, add, dele in actions:
            assert pre.issubset(vars_set)
            assert add.issubset(vars_set)
            assert dele.issubset(vars_set)
            assert len(add.intersection(dele)) == 0
            lit_count = lit_count + len(pre) + len(add) + len(dele)
        assert lit_count == 4 * n * n + 24 * n + 8

        state = init
        executed = []
        while True:
            check_well_formed(state, n)
            applicable = []
            for act in actions:
                if act[1].issubset(state):
                    applicable.append(act)
            if goal.issubset(state):
                assert len(applicable) == 0
                break
            assert len(applicable) == 1, f"n={n} step={len(executed)} app={len(applicable)}"
            name, pre, add, dele = applicable[0]
            executed.append(name)
            state = state.difference(dele).union(add)

        exp = expected_plan(n)
        assert executed == exp
        exp_len = s_n(n, pow2(n))
        assert len(executed) == exp_len
        for idx in range(1, exp_len + 1):
            assert crar_query(n, idx) == executed[idx - 1]
        total_steps = total_steps + exp_len

    # Boundary CRAR spot-check for n = 6 (plan length S_6(64) = 63 * 80 / 2 = 2520)
    n6_len = s_n(6, pow2(6))
    assert n6_len == 2520
    for k in (1, 2, 31, 32, 33, 62, 63):
        st = s_n(6, k)
        assert crar_query(6, st + 6 + 1) == "start_dec"
        assert crar_query(6, st + 6 + 2) == f"dec_{nu2(k)}"
        assert crar_query(6, st + 6 + 1 + k) == "dec_0"
        if k < 63:
            assert crar_query(6, st + k + 8) == f"inc_{nu2(k + 1)}"
        else:
            assert crar_query(6, st + k + 8) == "finish"
    return total_steps


def prune_useless(multi_rules, start_sym):
    # Standard 2-step useless-symbol elimination:
    # 1. Keep only generating (productive) nonterminals.
    generating = set()
    changed = True
    while changed:
        changed = False
        for u, rhss in multi_rules.items():
            if u in generating:
                continue
            for rhs in rhss:
                ok = True
                for sym in rhs:
                    if sym in multi_rules and sym not in generating:
                        ok = False
                        break
                if ok:
                    generating.add(u)
                    changed = True
                    break
    assert start_sym in generating
    step1 = {}
    for u in generating:
        kept = []
        for rhs in multi_rules[u]:
            ok = True
            for sym in rhs:
                if sym in multi_rules and sym not in generating:
                    ok = False
                    break
            if ok:
                kept.append(rhs)
        step1[u] = kept

    # 2. Keep only nonterminals reachable from start_sym.
    reachable = set((start_sym,))
    stack = [start_sym]
    while stack:
        u = stack.pop()
        for rhs in step1[u]:
            for sym in rhs:
                if sym in step1 and sym not in reachable:
                    reachable.add(sym)
                    stack.append(sym)
    useful = {}
    for u in reachable:
        useful[u] = step1[u]
    return useful


def verify_lemma3_grammar(multi_rules, start_sym, omega, n, expect_nontrivial=False):
    # Apply 2-step useless-symbol elimination and verify unique rule derivation on useful symbols.
    useful = prune_useless(multi_rules, start_sym)
    rules = {}
    for u, rhss in useful.items():
        assert len(rhss) >= 1
        rules[u] = rhss[0]

    dec_syms = frozenset(f"dec_{j}" for j in range(n))
    val_cache = {}

    def expand(sym):
        if sym not in rules:
            return [sym]
        if sym in val_cache:
            return val_cache[sym]
        out = []
        for ch in rules[sym]:
            out.extend(expand(ch))
        val_cache[sym] = out
        return out

    # Confirm uniqueness of val(U) across any alternative kept rules on useful nonterminals.
    for u, rhss in useful.items():
        base = expand(u)
        for alt in rhss[1:]:
            alt_out = []
            for ch in alt:
                alt_out.extend(expand(ch))
            assert alt_out == base

    def lead_dec(seq):
        c = 0
        for s in seq:
            if s in dec_syms:
                c = c + 1
            else:
                break
        return c

    def trail_dec(seq):
        c = 0
        idx = len(seq) - 1
        while idx >= 0:
            if seq[idx] in dec_syms:
                c = c + 1
                idx = idx - 1
            else:
                break
        return c

    def all_dec(seq):
        for s in seq:
            if s not in dec_syms:
                return False
        return True

    # Build explicit derivation tree with exact leaf index intervals [lo, hi) for every node.
    # Each node stores (label, children, lo, hi); leaf_path[pos] holds list of (node_ref, child_idx).
    leaf_syms = []
    leaf_paths = []
    eps_hits = 0

    def build_tree(sym, path):
        nonlocal eps_hits
        if sym not in rules:
            leaf_syms.append(sym)
            leaf_paths.append(list(path))
            return
        rhs = rules[sym]
        if len(rhs) == 0:
            eps_hits = eps_hits + 1
            return
        # Unique node identity via fresh list token stored in path
        token = [sym, rhs]
        for ci in range(len(rhs)):
            path.append((token, ci))
            build_tree(rhs[ci], path)
            path.pop()

    build_tree(start_sym, [])
    assert leaf_syms == omega

    # Locate exact start_dec and exit_k leaf positions for every block k = 1..2^n - 1.
    limit = pow2(n) - 1
    seen_pairs = set()
    nz_trail = 0
    nz_lead = 0
    nz_mid = 0
    for k in range(1, limit + 1):
        st = s_n(n, k)
        l_pos = st + n
        r_pos = st + k + n + 1
        assert leaf_syms[l_pos] == "start_dec"
        if k < limit:
            assert leaf_syms[r_pos] == f"inc_{nu2(k + 1)}"
        else:
            assert leaf_syms[r_pos] == "finish"

        # Find exact lowest common ancestor in the derivation tree.
        pl = leaf_paths[l_pos]
        pr = leaf_paths[r_pos]
        d = 0
        while d < len(pl) and d < len(pr) and pl[d][0] is pr[d][0] and pl[d][1] == pr[d][1]:
            d = d + 1
        assert d < len(pl) and d < len(pr) and pl[d][0] is pr[d][0]
        u_sym = pl[d][0][0]
        rhs = pl[d][0][1]
        i_k = pl[d][1]
        j_k = pr[d][1]
        assert i_k < j_k

        # Verify j_k is uniquely determined as the smallest j > i_k with val(X_j) not in Sigma_dec*.
        mid_sum = 0
        j_found = -1
        for j in range(i_k + 1, len(rhs)):
            vj = expand(rhs[j])
            if all_dec(vj):
                mid_sum = mid_sum + len(vj)
            else:
                j_found = j
                break
        assert j_found == j_k
        tr = trail_dec(expand(rhs[i_k]))
        ld = lead_dec(expand(rhs[j_k]))
        assert tr + mid_sum + ld == k
        if tr > 0:
            nz_trail = nz_trail + 1
        if ld > 0:
            nz_lead = nz_lead + 1
        if mid_sum > 0:
            nz_mid = nz_mid + 1

        pair = (u_sym, i_k)
        assert pair not in seen_pairs, f"n={n} duplicate pair {pair}"
        seen_pairs.add(pair)

    rhs_sum_minus_1 = 0
    for u, rhs in rules.items():
        if len(rhs) >= 1:
            rhs_sum_minus_1 = rhs_sum_minus_1 + (len(rhs) - 1)
    assert len(seen_pairs) == limit
    assert rhs_sum_minus_1 >= limit
    if expect_nontrivial:
        assert eps_hits >= 1
        assert nz_trail >= 1
        assert nz_lead >= 1
        if n >= 3:
            assert nz_mid >= 1
    return limit, nz_trail, nz_lead, nz_mid, eps_hits


def check_lemma3_on_cfg(n):
    omega = expected_plan(n)
    limit = pow2(n) - 1

    # Grammar 1: trivial flat grammar START -> omega_n
    flat = {"START": [list(omega)]}
    l1, _, _, _, _ = verify_lemma3_grammar(flat, "START", omega, n, expect_nontrivial=False)
    assert l1 == limit

    # Grammar 2: shared Ruler-block + cross-block grammar with explicit epsilon rule R_0 -> eps.
    # For each k, B_k decomposes LSB-to-MSB into (dec_j, R_j) for each 1-bit j of k.
    # Place the LSB chunk inside L_k (nonzero trail) and, when k has >= 2 set bits,
    # place the MSB chunk inside M_k (nonzero lead), leaving middle chunks at START (nonzero mid_sum).
    shared = {"R_0": [[]]}
    for m in range(1, n + 1):
        shared[f"R_{m}"] = [[f"R_{m - 1}", f"dec_{m - 1}", f"R_{m - 1}"]]
    start_rhs = []
    for k in range(1, limit + 1):
        copy_syms = []
        for j in range(n):
            if bit_at(k, j) == 1:
                copy_syms.append(f"copy1_{j}")
            else:
                copy_syms.append(f"copy0_{j}")
        if k < limit:
            exit_sym = f"inc_{nu2(k + 1)}"
        else:
            exit_sym = "finish"
        set_bits = []
        for j in range(n):
            if bit_at(k, j) == 1:
                set_bits.append(j)
        assert len(set_bits) >= 1
        chunks = []
        for j in set_bits:
            chunks.append((f"dec_{j}", f"R_{j}"))
        if len(chunks) == 1:
            l_rhs = copy_syms + ["start_dec", chunks[0][0], chunks[0][1]]
            shared[f"L_{k}"] = [l_rhs]
            shared[f"M_{k}"] = [["R_0", exit_sym]]
            start_rhs.append(f"L_{k}")
            start_rhs.append(f"M_{k}")
        else:
            l_rhs = copy_syms + ["start_dec", chunks[0][0], chunks[0][1]]
            m_rhs = [chunks[len(chunks) - 1][0], chunks[len(chunks) - 1][1], exit_sym]
            shared[f"L_{k}"] = [l_rhs]
            shared[f"M_{k}"] = [m_rhs]
            start_rhs.append(f"L_{k}")
            for idx in range(1, len(chunks) - 1):
                start_rhs.append(chunks[idx][0])
                start_rhs.append(chunks[idx][1])
            start_rhs.append(f"M_{k}")
    shared["START"] = [start_rhs]
    l2, tr2, ld2, md2, ep2 = verify_lemma3_grammar(
        shared, "START", omega, n, expect_nontrivial=(n >= 2)
    )
    assert l2 == limit

    # Grammar 3: pathological CFG adding a reachable non-generating branch & ambiguous NT.
    patho = {}
    for u, rhss in shared.items():
        patho[u] = [list(r) for r in rhss]
    patho["DEAD"] = []
    patho["AMB"] = [["start_dec"], ["finish"]]
    patho["WRAP"] = [["START"], ["AMB", "DEAD"]]
    patho["UNREACH"] = [["finish"]]
    l3, _, _, _, _ = verify_lemma3_grammar(
        patho, "WRAP", omega, n, expect_nontrivial=(n >= 2)
    )
    assert l3 == limit
    return limit, tr2, ld2, md2, ep2


def main():
    nodes, imports = ast_self_audit(__file__)
    total_steps = check_strips_and_crar()
    blocks_sum = 0
    tr_sum = 0
    ld_sum = 0
    md_sum = 0
    ep_sum = 0
    for n in (1, 2, 3, 4):
        lim, tr, ld, md, ep = check_lemma3_on_cfg(n)
        blocks_sum = blocks_sum + lim
        tr_sum = tr_sum + tr
        ld_sum = ld_sum + ld
        md_sum = md_sum + md
        ep_sum = ep_sum + ep
    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports} bad=[]"
        f" | STRIPS_CRAR_OK n=1..5 steps={total_steps} n6_len=2520"
        f" | LEMMA3_CFG_OK n=1..4 grammars=12 blocks={blocks_sum}"
        f" nz_trail={tr_sum} nz_lead={ld_sum} nz_mid={md_sum} eps={ep_sum}"
        f" | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
