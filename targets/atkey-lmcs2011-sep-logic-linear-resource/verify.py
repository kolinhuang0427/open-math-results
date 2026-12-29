import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    banned = {"float", "complex", "pow", "round", "eval", "exec", "compile", "divmod"}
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
                assert al.name in allowed_imports, al.name
                imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(nd, ast.Constant):
            if isinstance(nd.value, (float, complex)):
                fconsts = fconsts + 1
                raise AssertionError("float/complex constant disallowed")
        elif isinstance(nd, ast.BinOp):
            assert isinstance(nd.op, allowed_binops), type(nd.op).__name__
            binops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.AugAssign):
            assert isinstance(nd.op, allowed_binops), type(nd.op).__name__
            augops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.UnaryOp):
            assert isinstance(nd.op, allowed_unaryops), type(nd.op).__name__
            unops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.Attribute):
            assert nd.attr != "open"
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name):
            assert nd.func.id not in banned, nd.func.id
            if nd.func.id == "open":
                open_calls = open_calls + 1
    assert open_calls == 1
    assert fconsts == 0
    return (
        nodes,
        sorted(imports),
        sorted(binops),
        sorted(augops),
        sorted(unops),
        fconsts,
        open_calls,
    )


# Concrete heap representation: dict mapping (addr, field) -> val,
# where field in {0: 'data', 1: 'next'}, NULL = -1, addresses >= 0.
DATA = 0
NEXT = 1
NULL = -1


def heap_disjoint_union(h1, h2):
    for k in h1:
        if k in h2:
            return None
    out = dict(h1)
    for k in h2:
        out[k] = h2[k]
    return out


def heap_diff(h, sub):
    out = {}
    for k in h:
        if k not in sub:
            out[k] = h[k]
    return out


def lseg_exact_match(h, r, c, start, end):
    # Checks (h, r) |= lseg(c, start, end) by exact unique next-chain unfolding.
    visited = set()
    cur = start
    used = 0
    m = 0
    while cur != end:
        if cur == NULL or cur in visited:
            return False
        if (cur, DATA) not in h or (cur, NEXT) not in h:
            return False
        visited.add(cur)
        used = used + 2
        m = m + 1
        cur = h[(cur, NEXT)]
    if used != len(h):
        return False
    return c * m <= r


def lseg_subheap(h, start, end):
    # Finds unique minimal subheap of h witnessing lseg(0, start, end), or None if absent.
    visited = set()
    sub = {}
    cur = start
    m = 0
    while cur != end:
        if cur == NULL or cur in visited:
            return None
        if (cur, DATA) not in h or (cur, NEXT) not in h:
            return None
        visited.add(cur)
        sub[(cur, DATA)] = h[(cur, DATA)]
        sub[(cur, NEXT)] = h[(cur, NEXT)]
        m = m + 1
        cur = h[(cur, NEXT)]
    return sub, m


def list_nodes(h, start):
    res = lseg_subheap(h, start, NULL)
    if res is None:
        return None
    sub, _ = res
    nodes = []
    cur = start
    while cur != NULL:
        nodes.append(cur)
        cur = sub[(cur, NEXT)]
    return tuple(nodes)


def eval_in_list(h, v, a):
    # Exact semantics of InL(v, a) := exists d, w. lseg(0, v, a) * a.data|->d * a.next|->w * lseg(0, w, null) * top
    if a == NULL or (a, DATA) not in h or (a, NEXT) not in h:
        return False
    r1 = lseg_subheap(h, v, a)
    if r1 is None:
        return False
    sub1, _ = r1
    if (a, DATA) in sub1 or (a, NEXT) in sub1:
        return False
    w = h[(a, NEXT)]
    r2 = lseg_subheap(h, w, NULL)
    if r2 is None:
        return False
    sub2, _ = r2
    if (a, DATA) in sub2 or (a, NEXT) in sub2:
        return False
    for k in sub1:
        if k in sub2:
            return False
    return True


def eval_mem_multi(h, lists_roots, z, x):
    # Exact semantics of Mem_i(z, x) := exists e. (and_j not InL(u_j, e)) and (e.data|->x * e.next|->z * top)
    in_any_list = set()
    for root in lists_roots:
        for k in h:
            addr = k[0]
            if eval_in_list(h, root, addr):
                in_any_list.add(addr)
    for k in h:
        e = k[0]
        if e in in_any_list:
            continue
        if (e, DATA) in h and (e, NEXT) in h:
            if h[(e, DATA)] == x and h[(e, NEXT)] == z:
                return True
    return False


def eval_pow_pair(h, all_roots, p, u):
    # Checks Ext, Emp, Ins for (p, u) relative to all_roots (for Mem non-interference).
    vp = list_nodes(h, p)
    vu = list_nodes(h, u)
    if vp is None or vu is None:
        return False
    for a in vp:
        if a in vu:
            return False
    addrs = set()
    for k in h:
        addrs.add(k[0])
    for a in addrs:
        assert eval_in_list(h, p, a) == (a in vp)
        assert eval_in_list(h, u, a) == (a in vu)

    subsets = {}
    for z in vu:
        s = frozenset()
        for x in vp:
            if eval_mem_multi(h, all_roots, z, x):
                s = s.union((x,))
        subsets[z] = s

    # Extensionality
    for z1 in vu:
        for z2 in vu:
            if subsets[z1] == subsets[z2] and z1 != z2:
                return False
    # Empty set exists
    has_empty = False
    for z0 in vu:
        if len(subsets[z0]) == 0:
            has_empty = True
    if not has_empty:
        return False
    # Insertion closure
    for z in vu:
        for x in vp:
            target = subsets[z].union((x,))
            found = False
            for zp in vu:
                if subsets[zp] == target:
                    found = True
            if not found:
                return False
    return True


def make_list(start_addr, n):
    h = {}
    for i in range(n):
        a = start_addr + i
        h[(a, DATA)] = 0
        h[(a, NEXT)] = (start_addr + i + 1) if (i + 1 < n) else NULL
    head = start_addr if n > 0 else NULL
    return h, head, start_addr + n


def all_subsets(items):
    out = [frozenset()]
    for x in items:
        more = []
        for s in out:
            more.append(s.union((x,)))
        out = out + more
    return out


def build_powerset_extension(base_nodes, next_addr):
    subs = all_subsets(base_nodes)
    hu, u_head, cur = make_list(next_addr, len(subs))
    he = {}
    for i in range(len(subs)):
        z = next_addr + i
        for x in subs[i]:
            he[(cur, DATA)] = x
            he[(cur, NEXT)] = z
            cur = cur + 1
    h_ext = heap_disjoint_union(hu, he)
    assert h_ext is not None
    return h_ext, u_head, list_nodes(hu, u_head), cur


def check_psi1_and_psi2_witnesses():
    # Psi_1: exact threshold r = 2^n for n = 0, 1, 2, 3 (|H| = 2n).
    psi1_thresholds = []
    for n in (0, 1, 2, 3):
        hp, p_head, cur = make_list(0, n)
        assert len(hp) == 2 * n
        assert lseg_exact_match(hp, 0, 0, p_head, NULL)
        p_nodes = list_nodes(hp, p_head)
        h_ext, u_head, u_nodes, _ = build_powerset_extension(p_nodes, cur)
        h_tot = heap_disjoint_union(hp, h_ext)
        assert h_tot is not None
        assert lseg_subheap(h_ext, u_head, NULL) is not None
        assert eval_pow_pair(h_tot, (p_head, u_head), p_head, u_head)
        expected = 1
        for _ in range(n):
            expected = expected * 2
        assert len(u_nodes) == expected
        r_low = expected - 1
        sub_p, _ = lseg_subheap(h_tot, p_head, NULL)
        rem = heap_diff(h_tot, sub_p)
        sub_u, _ = lseg_subheap(rem, u_head, NULL)
        assert lseg_exact_match(sub_p, 0, 0, p_head, NULL)
        assert not lseg_exact_match(sub_u, r_low, 1, u_head, NULL)
        assert lseg_exact_match(sub_u, expected, 1, u_head, NULL)
        psi1_thresholds.append((n, len(hp), expected))

    # Malicious/invalid candidate heaps for n = 1, 2 (plus junk edges on valid witness)
    bad_rejected = 0
    hp1, p1, cur1 = make_list(0, 1)
    hu_a, ua, ca = make_list(cur1, 1)
    he_a = {(ca, DATA): 0, (ca, NEXT): ua}
    ha = heap_disjoint_union(hp1, heap_disjoint_union(hu_a, he_a))
    assert not eval_pow_pair(ha, (p1, ua), p1, ua)
    bad_rejected = bad_rejected + 1

    hu_b, ub, _ = make_list(cur1, 2)
    hb = heap_disjoint_union(hp1, hu_b)
    assert not eval_pow_pair(hb, (p1, ub), p1, ub)
    bad_rejected = bad_rejected + 1

    hu_c, uc, _ = make_list(cur1, 1)
    hc = heap_disjoint_union(hp1, hu_c)
    assert not eval_pow_pair(hc, (p1, uc), p1, uc)
    bad_rejected = bad_rejected + 1

    hext_ok, u_ok, un_ok, c_ok = build_powerset_extension((0,), cur1)
    hext_junk = heap_disjoint_union(
        hext_ok,
        {(c_ok, DATA): 0, (c_ok, NEXT): u_ok + 1, (c_ok + 1, DATA): 999, (c_ok + 1, NEXT): 999},
    )
    h_junk = heap_disjoint_union(hp1, hext_junk)
    assert eval_pow_pair(h_junk, (p1, u_ok), p1, u_ok)
    assert len(un_ok) == 2
    bad_rejected = bad_rejected + 1

    hp2, p2, cur2 = make_list(0, 2)
    hu_e, ue, ce = make_list(cur2, 3)
    he_e = {(ce, DATA): 0, (ce, NEXT): ue + 1, (ce + 1, DATA): 1, (ce + 1, NEXT): ue + 2}
    he_tot = heap_disjoint_union(hp2, heap_disjoint_union(hu_e, he_e))
    assert not eval_pow_pair(he_tot, (p2, ue), p2, ue)
    bad_rejected = bad_rejected + 1

    # Also test a disjoint cycle outside V(p), V(u) doesn't pollute InL
    h_cyc = heap_disjoint_union(
        h_junk, {(c_ok + 2, DATA): 0, (c_ok + 2, NEXT): c_ok + 2}
    )
    assert eval_pow_pair(h_cyc, (p1, u_ok), p1, u_ok)
    bad_rejected = bad_rejected + 1

    # Psi_2 (iterated powerset tower_2(n) = 2^(2^n)) for n = 0 (threshold 2) and n = 1 (threshold 4)
    psi2_thresholds = []
    for n in (0, 1):
        hp, p_head, cur = make_list(0, n)
        p_nodes = list_nodes(hp, p_head)
        h_ext1, u1_head, u1_nodes, cur = build_powerset_extension(p_nodes, cur)
        h_ext2, u2_head, u2_nodes, cur = build_powerset_extension(u1_nodes, cur)
        h_tot = heap_disjoint_union(hp, heap_disjoint_union(h_ext1, h_ext2))
        assert h_tot is not None
        roots = (p_head, u1_head, u2_head)
        assert eval_pow_pair(h_tot, roots, p_head, u1_head)
        assert eval_pow_pair(h_tot, roots, u1_head, u2_head)
        inner = 1
        for _ in range(n):
            inner = inner * 2
        expected = 1
        for _ in range(inner):
            expected = expected * 2
        assert len(u2_nodes) == expected
        sub_p, _ = lseg_subheap(h_tot, p_head, NULL)
        rem = heap_diff(h_tot, sub_p)
        sub_u2, _ = lseg_subheap(rem, u2_head, NULL)
        assert not lseg_exact_match(sub_u2, expected - 1, 1, u2_head, NULL)
        assert lseg_exact_match(sub_u2, expected, 1, u2_head, NULL)
        psi2_thresholds.append((n, len(hp), expected))

    return psi1_thresholds, bad_rejected, psi2_thresholds


# Exact AST evaluator for the magic-wand-free deep assertion logic over (H, r) with finite V.
def eval_wf(ast_node, env, h, r):
    tag = ast_node[0]
    if tag == "top":
        return True
    if tag == "eq":
        return env[ast_node[1]] == env[ast_node[2]]
    if tag == "neq":
        return env[ast_node[1]] != env[ast_node[2]]
    if tag == "emp":
        return len(h) == 0
    if tag == "pointsto":
        return len(h) == 1 and h.get((env[ast_node[1]], ast_node[2])) == env[ast_node[3]]
    if tag == "res":
        return len(h) == 0 and ast_node[1] <= r
    if tag == "lseg":
        return lseg_exact_match(h, r, ast_node[1], env[ast_node[2]], env[ast_node[3]])
    if tag == "and":
        return eval_wf(ast_node[1], env, h, r) and eval_wf(ast_node[2], env, h, r)
    if tag == "or":
        return eval_wf(ast_node[1], env, h, r) or eval_wf(ast_node[2], env, h, r)
    if tag == "imp":
        r_hi = env["__R_MAX__"]
        for rp in range(r, r_hi + 1):
            if eval_wf(ast_node[1], env, h, rp) and not eval_wf(ast_node[2], env, h, rp):
                return False
        return True
    if tag == "forall":
        var = ast_node[1]
        for a in env["__DOM__"]:
            env2 = dict(env)
            env2[var] = a
            if not eval_wf(ast_node[2], env2, h, r):
                return False
        return True
    if tag == "exists":
        var = ast_node[1]
        for a in env["__DOM__"]:
            env2 = dict(env)
            env2[var] = a
            if eval_wf(ast_node[2], env2, h, r):
                return True
        return False
    if tag == "sep":
        keys = list(h.keys())
        for sub_keys in all_subsets(keys):
            h1 = {}
            h2 = {}
            for k in keys:
                if k in sub_keys:
                    h1[k] = h[k]
                else:
                    h2[k] = h[k]
            for r1 in range(r + 1):
                r2 = r - r1
                if eval_wf(ast_node[1], env, h1, r1) and eval_wf(ast_node[2], env, h2, r2):
                    return True
        return False
    raise AssertionError(tag)


def bound_wf(ast_node):
    tag = ast_node[0]
    if tag in ("top", "eq", "neq", "emp", "pointsto"):
        return 0, 0
    if tag == "res":
        return 0, ast_node[1]
    if tag == "lseg":
        return ast_node[1], 0
    if tag in ("and", "or", "imp"):
        c1, d1 = bound_wf(ast_node[1])
        c2, d2 = bound_wf(ast_node[2])
        return max(c1, c2), max(d1, d2)
    if tag in ("forall", "exists"):
        return bound_wf(ast_node[2])
    if tag == "sep":
        c1, d1 = bound_wf(ast_node[1])
        c2, d2 = bound_wf(ast_node[2])
        return max(c1, c2), d1 + d2
    raise AssertionError(tag)


def check_wand_free_linear_bound():
    bot = ("neq", "null", "null")
    f_lseg2 = ("lseg", 2, "p", "null")
    f_lseg1_r3 = ("sep", ("lseg", 1, "p", "null"), ("res", 3))
    f_imp = ("imp", f_lseg2, f_lseg1_r3)
    f_neg_res = ("imp", ("sep", ("res", 1), ("top",)), bot)
    f_sep_pair = ("sep", ("lseg", 1, "p", "null"), ("sep", ("res", 2), ("top",)))
    f_and_imp = ("and", ("lseg", 1, "p", "null"), f_imp)
    f_q_pt = (
        "exists",
        "x",
        ("sep", ("pointsto", "x", DATA, "zero"), ("sep", ("lseg", 1, "p", "null"), ("top",))),
    )
    f_fa_lseg = (
        "forall",
        "x",
        ("imp", ("lseg", 1, "x", "null"), ("sep", ("res", 2), ("top",))),
    )
    formulas = (f_lseg2, f_lseg1_r3, f_imp, f_neg_res, f_sep_pair, f_and_imp, f_q_pt, f_fa_lseg)

    checked = 0
    for n in (0, 1, 2):
        h, p_head, _ = make_list(0, n)
        dom = (NULL,) + tuple(range(n))
        for phi in formulas:
            c, d = bound_wf(phi)
            b = c * len(h) + d
            r_max = b + 4
            env = {"p": p_head, "null": NULL, "zero": 0, "__R_MAX__": r_max, "__DOM__": dom}
            val_b = eval_wf(phi, env, h, b)
            prev = eval_wf(phi, env, h, 0)
            for r in range(1, r_max + 1):
                cur = eval_wf(phi, env, h, r)
                if prev:
                    assert cur
                if r >= b:
                    assert cur == val_b
                prev = cur
                checked = checked + 1
        env0 = {"p": p_head, "null": NULL, "zero": 0, "__R_MAX__": 8, "__DOM__": dom}
        for r in range(9):
            assert not eval_wf(f_neg_res, env0, h, r)

    # One extra n = 3 check without sep-enumeration blowup (only non-nested sep formulas)
    h3, p3, _ = make_list(0, 3)
    env3 = {"p": p3, "null": NULL, "zero": 0, "__R_MAX__": 12, "__DOM__": (NULL, 0, 1, 2)}
    c, d = bound_wf(f_lseg2)
    b = c * len(h3) + d
    assert not eval_wf(f_lseg2, env3, h3, 5)
    assert eval_wf(f_lseg2, env3, h3, 6)
    assert eval_wf(f_lseg2, env3, h3, b)
    checked = checked + 3
    return checked


def main():
    nodes, imports, binops, augops, unops, fconsts, open_calls = ast_self_audit(sys.argv[0])
    psi1, bad, psi2 = check_psi1_and_psi2_witnesses()
    wf_checks = check_wand_free_linear_bound()
    print(
        f"AST_SELF_AUDIT=PASS imports={imports} binops={binops} augops={augops} "
        f"unops={unops} fconsts={fconsts} open_calls={open_calls} nodes={nodes}"
    )
    print(f"PSI1_EXP_OK thresholds={psi1} bad_and_junk_cases={bad}")
    print(f"PSI2_TOWER_OK thresholds={psi2}")
    print(f"WAND_FREE_LINEAR_OK eval_checks={wf_checks}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
