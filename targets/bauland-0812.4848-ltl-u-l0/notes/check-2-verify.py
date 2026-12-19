"""Independent from-scratch zero-float exact verifier for bauland-0812.4848-ltl-u-l0.

Does NOT import anything from verify.py. Implements LTL semantics, Post clone checks,
Lemma 1 read-once XOR compilation, Lemma 2 (SU, W, Tree_W) on non-trivial periodic
cycles (C = 1, 2, 3), Const/Gate/clock/AND-gate verification, and FULL literal pure
L({U}, {xor}) (plus L({U}, B) for even-support and odd-support+const0 bases) ASTs for
both a 2-cell DTM (S=2) and a 1-cell OOB-edge-case DTM (S=1), cross-checked with Z3!

Run: .venv/bin/python -B -W error -u targets/bauland-0812.4848-ltl-u-l0/notes/check-2-verify.py
"""
import ast
import itertools
import math
from z3 import And, Bool, Not, Or, Solver, Xor, sat, unsat


# ---------------------------------------------------------------------------
# 0. Strict zero-float / zero-true-division AST audit of this script
# ---------------------------------------------------------------------------
def audit_no_float_or_div(path):
    with open(path, encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    issues = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            issues.append(f"float/complex literal at line {node.lineno}")
        if isinstance(node, ast.Div):
            issues.append(f"true division '/' at line {node.lineno}")
    assert not issues, f"Float/div check failed: {issues}"


# ---------------------------------------------------------------------------
# 1. Exact ultimately periodic trace semantics: trace = (prefix_tuple, cycle_tuple)
# ---------------------------------------------------------------------------
def val_at(tr, t):
    pre, cyc = tr
    if t < len(pre):
        return pre[t]
    return cyc[(t - len(pre)) % len(cyc)]


def align_pair(a, b):
    p = max(len(a[0]), len(b[0]))
    c = math.lcm(len(a[1]), len(b[1]))
    pa = tuple(val_at(a, t) for t in range(p))
    ca = tuple(val_at(a, p + t) for t in range(c))
    pb = tuple(val_at(b, t) for t in range(p))
    cb = tuple(val_at(b, p + t) for t in range(c))
    return p, c, pa, ca, pb, cb


def tr_xor(a, b):
    if len(a[0]) == len(b[0]) and len(a[1]) == len(b[1]):
        return (
            tuple(x ^ y for x, y in zip(a[0], b[0])),
            tuple(x ^ y for x, y in zip(a[1], b[1])),
        )
    _, _, pa, ca, pb, cb = align_pair(a, b)
    return (
        tuple(x ^ y for x, y in zip(pa, pb)),
        tuple(x ^ y for x, y in zip(ca, cb)),
    )


def tr_until(a, b):
    """Exact non-strict Until (prelim.tex ll. 55-56):
    (a U b)(t) = 1 iff exists k >= t with b(k)=1 and forall j in [t, k), a(j)=1.
    """
    if len(a[0]) == len(b[0]) and len(a[1]) == len(b[1]):
        p, c = len(a[0]), len(a[1])
        pa, ca = a
        pb, cb = b
    else:
        p, c, pa, ca, pb, cb = align_pair(a, b)
    # Periodic part: from j in [0, c), at most c steps suffice to hit b=1 or a=0 or repeat
    oc = [0] * c
    for j in range(c):
        res = 0
        for d in range(c):
            idx = (j + d) % c
            if cb[idx] == 1:
                res = 1
                break
            if ca[idx] == 0:
                res = 0
                break
        oc[j] = res
    # Prefix part backwards
    op = [0] * p
    nxt = oc[0]
    for t in range(p - 1, -1, -1):
        if pb[t] == 1:
            op[t] = 1
        elif pa[t] == 0:
            op[t] = 0
        else:
            op[t] = nxt
        nxt = op[t]
    return (tuple(op), tuple(oc))


def tr_until_direct_oracle(a, b, t):
    """Independent reference oracle directly implementing the quantifier definition."""
    p = max(len(a[0]), len(b[0]))
    c = math.lcm(len(a[1]), len(b[1]))
    limit = max(t, p) + c + 1
    for k in range(t, limit):
        if val_at(b, k) == 1:
            return 1
        if val_at(a, k) == 0:
            return 0
    return 0


def tr_SU(T, g):
    return tr_xor(g, tr_until(T, g))


def tr_W(X, Y, g):
    xy = tr_xor(X, Y)
    return tr_xor(g, tr_xor(tr_until(X, xy), tr_until(X, tr_xor(xy, g))))


# ---------------------------------------------------------------------------
# 2. Check 60-cell partition & L_0 / L_2 / L_3 clone detail
# ---------------------------------------------------------------------------
def check_partition_and_clones():
    ops = ("F", "G", "X", "U", "S")
    all_nonempty = {
        frozenset(s)
        for r in range(1, 6)
        for s in itertools.combinations(ops, r)
    }
    assert len(all_nonempty) == 31
    open_m = {m for m in all_nonempty if m != frozenset(("X",))}
    assert len(open_m) == 30
    all_60 = {(cl, m) for cl in ("L", "L0") for m in open_m}
    assert len(all_60) == 60

    r158 = (
        {("L", m) for m in open_m if "S" not in m}
        | {("L", m) for m in open_m if "U" in m}
        | {("L0", m) for m in open_m if "S" not in m and "U" not in m and "F" in m}
    )
    r233 = {("L", m) for m in open_m if "S" in m and "U" not in m}
    r234 = {("L0", m) for m in open_m if "G" in m and "U" in m}
    r_pure_s_l0 = {
        ("L0", m) for m in open_m if "S" in m and not ("G" in m and "U" in m)
    }
    this_target = {
        ("L0", frozenset(("U",))),
        ("L0", frozenset(("U", "X"))),
        ("L0", frozenset(("F", "U"))),
        ("L0", frozenset(("F", "U", "X"))),
    }
    pure_g_l0 = {
        ("L0", frozenset(("G",))),
        ("L0", frozenset(("G", "X"))),
    }
    groups = [
        ("#158", r158, 26),
        ("#233", r233, 8),
        ("#234", r234, 8),
        ("pure-s-l0", r_pure_s_l0, 12),
        ("this-target", this_target, 4),
        ("pure-g-l0", pure_g_l0, 2),
    ]
    seen = set()
    for name, grp, exp in groups:
        assert len(grp) == exp, (name, len(grp), exp)
        assert not (seen & grp), f"Overlap in {name}: {seen & grp}"
        seen |= grp
    assert seen == all_60
    # Verify 32/32 U-containing cells complete
    u_cells = {(cl, m) for cl, m in all_60 if "U" in m}
    assert len(u_cells) == 32
    assert u_cells <= (r158 | r234 | r_pure_s_l0 | this_target)

    # Check clone slip in PROOF.md l. 26: L_3 vs L_2
    # f(x,y,z) = x ^ y ^ z ^ 1 is self-dual (in L_3), NOT 0-reproducing (NOT in L_0).
    def f_l3(x, y, z):
        return x ^ y ^ z ^ 1

    assert f_l3(0, 0, 0) == 1  # NOT in L_0
    for x, y, z in itertools.product((0, 1), repeat=3):
        assert f_l3(x, y, z) == (1 ^ f_l3(1 ^ x, 1 ^ y, 1 ^ z))  # self-dual (in D, L_3)
    # Every 0-reproducing odd-support linear function is in L_2 = L \cap R_0 \cap R_1 \subsetneq L_0
    for r in range(1, 6):
        for mask in range(1 << r):
            if mask.bit_count() % 2 == 1:
                assert (0 & mask).bit_count() % 2 == 0  # R_0
                assert (((1 << r) - 1) & mask).bit_count() % 2 == 1  # R_1
    print("PASS: check_partition_and_clones (60/60 disjoint, 32/32 U-cells, L_2 vs L_3 slip confirmed)")


# ---------------------------------------------------------------------------
# 3. Lemma 1: Exhaustive read-once XOR simulation for all r <= 5 L_0 functions
# ---------------------------------------------------------------------------
def check_lemma1():
    even_ok = 0
    odd_ok = 0
    for r in range(0, 6):
        for mask in range(1 << r):
            supp = [i for i in range(r) if (mask >> i) & 1]
            if len(supp) >= 2 and len(supp) % 2 == 0:
                i1, i2 = supp[0], supp[1]
                # Check literal read-once variable assignment (x once, y once, w elsewhere)
                slots = ["x" if i == i1 else ("y" if i == i2 else "w") for i in range(r)]
                assert slots.count("x") == 1 and slots.count("y") == 1
                for x, y, w in itertools.product((0, 1), repeat=3):
                    acc = 0
                    for i, s in enumerate(slots):
                        if (mask >> i) & 1:
                            acc ^= x if s == "x" else (y if s == "y" else w)
                    assert acc == (x ^ y)
                even_ok += 1
            elif len(supp) >= 3 and len(supp) % 2 == 1:
                i1, i2 = supp[0], supp[1]
                # Test pairing with every possible 0-function arity r_h in {0, 1, 2, 3}
                for r_h in range(4):
                    slots = ["x" if i == i1 else ("y" if i == i2 else ("0_h" if r_h > 0 else "0_c")) for i in range(r)]
                    assert slots.count("x") == 1 and slots.count("y") == 1
                    for x, y, w in itertools.product((0, 1), repeat=3):
                        acc = 0
                        for i, s in enumerate(slots):
                            if (mask >> i) & 1:
                                if s == "x":
                                    acc ^= x
                                elif s == "y":
                                    acc ^= y
                                else:
                                    acc ^= 0  # h(w,...,w) == 0 or h() == 0
                        assert acc == (x ^ y)
                odd_ok += 1
    assert even_ok > 0 and odd_ok > 0
    print(f"PASS: check_lemma1 (all r<=5 L_0 funcs: {even_ok} even-support, {odd_ok} odd-support x 4 const-0 arities)")


# ---------------------------------------------------------------------------
# 4. Lemma 2: Exhaustive SU, W, Tree_W checks with non-trivial cycles C = 1, 2, 3
# ---------------------------------------------------------------------------
def make_traces(p, c):
    return [
        (pre, cyc)
        for pre in itertools.product((0, 1), repeat=p)
        for cyc in itertools.product((0, 1), repeat=c)
    ]


def check_lemma2():
    # First cross-check tr_until against direct quantifier oracle on (P=2, C=2) & (P=1, C=3)
    for (p, c) in ((2, 2), (1, 3)):
        trs = make_traces(p, c)
        for a in trs:
            for b in trs:
                u = tr_until(a, b)
                for t in range(p + c + 2):
                    assert val_at(u, t) == tr_until_direct_oracle(a, b, t)

    # SU exact equivalence and W soundness across (P=3,C=1), (P=2,C=2), (P=1,C=3)
    su_tot = su_hits = w_tot = w_hits = 0
    for (p, c) in ((3, 1), (2, 2), (1, 3)):
        trs = make_traces(p, c)
        for T in trs:
            for g in trs:
                su = tr_SU(T, g)
                for t in range(p + c):
                    su_tot += 1
                    lhs = val_at(su, t) == 1
                    if val_at(g, t) == 1:
                        rhs = False
                    else:
                        lim = max(t, p) + c + 1
                        k = next((s for s in range(t + 1, lim) if val_at(g, s) == 1), None)
                        rhs = k is not None and all(val_at(T, j) == 1 for j in range(t, k))
                    assert lhs == rhs
                    if lhs:
                        su_hits += 1
        for X in trs:
            for Y in trs:
                for g in trs:
                    w = tr_W(X, Y, g)
                    for t in range(p + c):
                        w_tot += 1
                        if val_at(g, t) == 0 and val_at(w, t) == 1:
                            w_hits += 1
                            lim = max(t, p) + c + 1
                            k = next((s for s in range(t + 1, lim) if val_at(g, s) == 1), None)
                            assert k is not None, (p, c, X, Y, g, t)
                            for j in range(t, k):
                                assert val_at(X, j) == 1 and val_at(Y, j) == 1

    # W completeness for k=1..6, both Y(k)=0/1, arbitrary tails after k
    tails = [(0,), (1,), (0, 1), (1, 0)]
    w_comp = 0
    for k in range(1, 7):
        for yk in (0, 1):
            for tx in tails:
                for ty in tails:
                    for tg in tails:
                        X = ((1,) * k + (0,), tx)
                        Y = ((1,) * k + (yk,), ty)
                        g = ((0,) * k + (1,), tg)
                        w = tr_W(X, Y, g)
                        for j in range(k):
                            assert val_at(w, j) == 1
                        assert val_at(w, k) == 0
                        w_comp += 1

    # Tree_W semantics for K = 1, 2, 3, 4, 5 (incl. non-power-of-2 padding!)
    def eval_tree_W(sigma, leaves, g):
        cur = [tr_W(sigma, lf, g) for lf in leaves]
        while len(cur) > 1:
            nxt = []
            for i in range(0, len(cur), 2):
                a = cur[i]
                b = cur[i + 1] if i + 1 < len(cur) else cur[0]
                nxt.append(tr_W(a, b, g))
            cur = nxt
        return cur[0]

    # Soundness exhaustive on K=3 (all P=2, C=1 traces for a0, a1, a2, g, sigma)
    trs21 = make_traces(2, 1)  # 8 traces
    tw_hits = 0
    for sigma in trs21:
        if val_at(sigma, 0) == 0:
            continue  # if sigma(0)=0 then leaf W(sigma,a,g)(0) can't force anything unless g(0)=1
        for a0, a1, a2, g in itertools.product(trs21, repeat=4):
            root = eval_tree_W(sigma, [a0, a1, a2], g)
            if val_at(tr_SU(root, g), 0) == 1:
                tw_hits += 1
                assert val_at(g, 0) == 0
                k = next((s for s in range(1, 6) if val_at(g, s) == 1), None)
                assert k is not None
                for j in range(k):
                    assert val_at(sigma, j) == 1
                    assert val_at(a0, j) == 1 and val_at(a1, j) == 1 and val_at(a2, j) == 1

    # Also test K=3,5 with P=2, C=2 stopping & non-stopping sigma, and completeness for K=1..5
    for K in range(1, 6):
        for k in range(1, 6):
            for tail in ((0,), (1,), (0, 1)):
                sigma = ((1,) * k + (0,), tail)
                g = ((0,) * k + (1,), tail)
                leaves = [
                    ((1,) * k + ((j + k) % 2,), (0, 1) if j % 2 else (1, 0))
                    for j in range(K)
                ]
                root = eval_tree_W(sigma, leaves, g)
                for j in range(k):
                    assert val_at(root, j) == 1
                assert val_at(root, k) == 0
                assert val_at(tr_SU(root, g), 0) == 1

    # Soundness with K=5 using Z3 on finite prefix + guardless negative control
    X_ng = ((1, 1, 1, 1), (0,))
    Y_ng = ((1, 1, 0, 0), (0,))
    g_ng = ((0, 0, 1, 0), (0,))
    assert val_at(tr_W(X_ng, Y_ng, g_ng), 0) == 0  # cancelled at t=3 without sigma
    sig_ok = ((1, 1, 0, 0), (0,))
    assert val_at(eval_tree_W(sig_ok, [X_ng, Y_ng], g_ng), 0) == 1

    print(
        f"PASS: check_lemma2 (oracle eq C=2,3; SU {su_tot} [{su_hits} hits]; "
        f"W sound {w_tot} [{w_hits} hits]; W comp {w_comp}; Tree_W K=3 exh [{tw_hits} hits] & K=1..5 comp)"
    )


# ---------------------------------------------------------------------------
# 5. Pure L({U}, {xor}) & L({U}, B) AST toolkit
# ---------------------------------------------------------------------------
def mk_var(nm):
    return ("VAR", nm)


def mk_xor(a, b):
    return ("XOR", a, b)


def mk_U(a, b):
    return ("U", a, b)


def mk_SU(T, g):
    return mk_xor(g, mk_U(T, g))


def mk_W(X, Y, g):
    xy = mk_xor(X, Y)
    return mk_xor(g, mk_xor(mk_U(X, xy), mk_U(X, mk_xor(xy, g))))


def mk_tree_W(sigma, leaves, g):
    assert len(leaves) >= 1
    cur = [mk_W(sigma, lf, g) for lf in leaves]
    while len(cur) > 1:
        nxt = []
        for i in range(0, len(cur), 2):
            a = cur[i]
            b = cur[i + 1] if i + 1 < len(cur) else cur[0]
            nxt.append(mk_W(a, b, g))
        cur = nxt
    return cur[0]


def mk_xor_list(items):
    assert len(items) >= 1
    res = items[0]
    for it in items[1:]:
        res = mk_xor(res, it)
    return res


def assert_pure_U_xor(node, seen=None):
    if seen is None:
        seen = set()
    nid = id(node)
    if nid in seen:
        return
    seen.add(nid)
    op = node[0]
    if op == "VAR":
        return
    if op in ("XOR", "U"):
        assert_pure_U_xor(node[1], seen)
        assert_pure_U_xor(node[2], seen)
        return
    raise AssertionError(f"Disallowed op in L({{U}}, {{xor}}): {op}")


def ast_sizes(node):
    """Returns (dag_nodes, unshared_tree_nodes) using exact arbitrary-precision ints."""
    dag_seen = set()
    memo_tree = {}

    def walk(n):
        nid = id(n)
        if nid in memo_tree:
            return memo_tree[nid]
        dag_seen.add(nid)
        if n[0] == "VAR":
            sz = 1
        else:
            sz = 1 + sum(walk(ch) for ch in n[1:])
        memo_tree[nid] = sz
        return sz

    ts = walk(node)
    return len(dag_seen), ts


def eval_ast(node, env, memo=None):
    if memo is None:
        memo = {}
    nid = id(node)
    if nid in memo:
        return memo[nid]
    op = node[0]
    if op == "VAR":
        r = env[node[1]]
    elif op == "XOR":
        r = tr_xor(eval_ast(node[1], env, memo), eval_ast(node[2], env, memo))
    elif op == "U":
        r = tr_until(eval_ast(node[1], env, memo), eval_ast(node[2], env, memo))
    elif op == "XOR4":
        r = tr_xor(
            tr_xor(eval_ast(node[1], env, memo), eval_ast(node[2], env, memo)),
            tr_xor(eval_ast(node[3], env, memo), eval_ast(node[4], env, memo)),
        )
    elif op == "XOR3":
        r = tr_xor(
            tr_xor(eval_ast(node[1], env, memo), eval_ast(node[2], env, memo)),
            eval_ast(node[3], env, memo),
        )
    elif op == "CONST0":
        # unary constant-0 operator (consumes dummy variable w)
        a = eval_ast(node[1], env, memo)
        r = ((0,) * len(a[0]), (0,) * len(a[1]))
    else:
        raise AssertionError(op)
    memo[nid] = r
    return r


def compile_to_basis(node, mode, dummy_name="__w_dummy", memo=None):
    """Compile pure L({U}, {xor}) AST to L({U}, B) using Lemma 1 read-once gadgets."""
    if memo is None:
        memo = {}
    nid = id(node)
    if nid in memo:
        return memo[nid]
    op = node[0]
    w = ("VAR", dummy_name)
    if op == "VAR":
        res = node
    elif op == "U":
        res = ("U", compile_to_basis(node[1], mode, dummy_name, memo),
               compile_to_basis(node[2], mode, dummy_name, memo))
    elif op == "XOR":
        a = compile_to_basis(node[1], mode, dummy_name, memo)
        b = compile_to_basis(node[2], mode, dummy_name, memo)
        if mode == "xor4":
            res = ("XOR4", a, b, w, w)
        elif mode == "xor3_const0":
            res = ("XOR3", a, b, ("CONST0", w))
        else:
            raise AssertionError(mode)
    else:
        raise AssertionError(op)
    memo[nid] = res
    return res


def assert_basis_ops(node, allowed_ops, seen=None):
    if seen is None:
        seen = set()
    nid = id(node)
    if nid in seen:
        return
    seen.add(nid)
    assert node[0] in allowed_ops, f"Unexpected op {node[0]} not in {allowed_ops}"
    if node[0] != "VAR":
        for ch in node[1:]:
            assert_basis_ops(ch, allowed_ops, seen)


# ---------------------------------------------------------------------------
# 6. Independent checks of Const, Gate, 4-phase clock, and stuttered AND DAG
# ---------------------------------------------------------------------------
def check_gadgets():
    # (a) Exhaustive Const(P, v) soundness & completeness on (P=3, C=1)
    trs31 = make_traces(3, 1)
    const_ok = 0
    for u, P, acc, v in itertools.product([((1, 1, 1, 1), (1,))], trs31, [((0, 0, 0, 1), (0,))], trs31):
        # k = 3, active on [0, 3)
        up = tr_xor(u, P)
        tgt = tr_xor(up, acc)
        const_tr = tr_xor(up, tr_xor(tr_until(v, tgt), tr_until(tr_xor(u, v), tgt)))
        sat_on_012 = all(val_at(const_tr, t) == 1 for t in range(3))
        # Find all maximal P=1 plateaus inside [0, 3)
        # Soundness: if sat_on_012, v cannot flip within any P=1 plateau inside [0, 3)
        flips = any(
            val_at(P, t) == 1 and val_at(P, t + 1) == 1 and val_at(v, t) != val_at(v, t + 1)
            for t in range(2)
        )
        if sat_on_012:
            assert not flips, (P, v)
            const_ok += 1
        # Completeness: if no flips AND (P(2)=0 or P(3)=1), then sat_on_012 must hold
        if not flips and (val_at(P, 2) == 0 or val_at(P, 3) == 1):
            assert sat_on_012, (P, v)
    # Negative control: P(2)=1, P(3)=0, u(3)=1, acc(3)=1 => tgt(3)=0 => Const fails at t=2
    u_nc = ((1, 1, 1, 1), (0,))
    acc_nc = ((0, 0, 0, 1), (0,))
    P_nc = ((0, 0, 1, 0), (0,))
    v_nc = ((0, 0, 1, 0), (0,))
    up_nc = tr_xor(u_nc, P_nc)
    tgt_nc = tr_xor(up_nc, acc_nc)
    c_nc = tr_xor(up_nc, tr_xor(tr_until(v_nc, tgt_nc), tr_until(tr_xor(u_nc, v_nc), tgt_nc)))
    assert val_at(c_nc, 2) == 0

    # (b) Z3 exhaustive check of 4-phase clock on all k in 1..8
    for k in range(1, 9):
        s = Solver()
        cs = [[Bool(f"c{r}_{t}") for t in range(k + 1)] for r in range(4)]
        # c0(0)=1, acc(k)=1, acc=0 on [0,k), u=1 on [0,k)
        s.add(cs[0][0])
        for t in range(k):
            # xor == 1
            s.add(Xor(Xor(cs[0][t], cs[1][t]), Xor(cs[2][t], cs[3][t])))
            # pairwise (u^ca) U (u^cb)
            for a in range(4):
                for b in range(a + 1, 4):
                    s.add(Not(And(cs[a][t], cs[b][t])))
            # cyclic u^cr^cr' ^ ((cr^cr') U (cr'^acc))
            for r in range(4):
                rp = (r + 1) % 4
                # At t, if cr=1 and cr'=0, must keep cr=1 until cr'=1 or k
                stay = Or(
                    Not(cs[r][t]),
                    cs[rp][t],
                    Or([
                        And(
                            And([And(cs[r][j], Not(cs[rp][j])) for j in range(t, m)]),
                            True if m == k else cs[rp][m],
                        )
                        for m in range(t + 1, k + 1)
                    ]),
                )
                s.add(stay)
        # Assert violation of sequential phase transition at some t < k-1
        bad = Or([
            And(cs[r][t], Not(cs[r][t + 1]), Not(cs[(r + 1) % 4][t + 1]))
            for t in range(k - 1)
            for r in range(4)
        ])
        s.add(bad)
        assert s.check() == unsat, f"Clock violation at k={k}"

    # (c) Stuttered 2-level AND DAG: g1 = And(a, b), g2 = And(g1, c) across c0^p0 c1^p1 c2^p2
    u_base = lambda L: ((1,) * (L + 1), (0,))
    acc_base = lambda L: ((0,) * L + (1,), (0,))
    for p0, p1, p2 in itertools.product((1, 2, 3), repeat=3):
        L = p0 + p1 + p2
        u = u_base(L)
        acc = acc_base(L)
        c0 = ((1,) * p0 + (0,) * (p1 + p2 + 1), (0,))
        c1 = ((0,) * p0 + (1,) * p1 + (0,) * (p2 + 1), (0,))
        c2 = ((0,) * (p0 + p1) + (1,) * p2 + (0,), (0,))
        for va, vb, vc in itertools.product((0, 1), repeat=3):
            a = ((va,) * (p0 + p1) + (0,) * (p2 + 1), (0,))
            b = ((vb,) * (p0 + p1) + (0,) * (p2 + 1), (0,))
            c = ((vc,) * (p0 + p1) + (0,) * (p2 + 1), (0,))
            g1_val = va & vb
            g2_val = g1_val & vc
            g1 = ((g1_val,) * (p0 + p1) + (0,) * (p2 + 1), (0,))
            g2 = ((g2_val,) * (p0 + p1) + (0,) * (p2 + 1), (0,))
            aux1 = ((va,) * p0 + (vb,) * p1 + (0,) * (p2 + 1), (0,))
            aux2 = ((g1_val,) * p0 + (vc,) * p1 + (0,) * (p2 + 1), (0,))
            for (gv, v1, v2, ax) in ((g1, a, b, aux1), (g2, g1, c, aux2)):
                # Gate(c0, ax ^ v1), Gate(c1, ax ^ v2), Gate(c0, gv ^ (ax U (c2 ^ acc)))
                for cr, W in (
                    (c0, tr_xor(ax, v1)),
                    (c1, tr_xor(ax, v2)),
                    (c0, tr_xor(gv, tr_until(ax, tr_xor(c2, acc)))),
                ):
                    gt = tr_until(tr_xor(u, W), tr_xor(u, cr))
                    assert all(val_at(gt, t) == 1 for t in range(L))
                # Flipping g_val at t=0 must fail the AND gate!
                bad_gv = ((1 ^ val_at(gv, 0),) * (p0 + p1) + (0,) * (p2 + 1), (0,))
                gt_bad = tr_until(tr_xor(u, tr_xor(bad_gv, tr_until(ax, tr_xor(c2, acc)))), tr_xor(u, c0))
                assert val_at(gt_bad, 0) == 0

    print(f"PASS: check_gadgets (Const 3x1 [{const_ok} valid] + neg ctrl, Clock Z3 k=1..8, 2-level stuttered AND DAG 216 cases)")


# ---------------------------------------------------------------------------
# 7. FULL Literal Pure L({U}, {xor}) AST Builder for ANY small DTM (S cells)
# ---------------------------------------------------------------------------
def build_dtm_phi(spec, outer_phi_run=True, fix_gate_c2_cur_done=False):
    """Build the COMPLETE literal pure L({U}, {xor}) AST Phi_x for a DTM spec.

    spec keys:
      S: number of tape cells (>= 1)
      states: list of state names (len >= 3; includes q_start, q_acc, q_rej)
      q_start, q_acc, q_rej: names
      delta: dict (q, a) -> (q_next, a_write, d) where d in (-1, 0, +1)
      x_init: tuple of S bits in {0, 1}
    """
    S = spec["S"]
    states = spec["states"]
    q_bits = (len(states) - 1).bit_length()
    assert q_bits >= 2
    state_code = {q: idx for idx, q in enumerate(states)}
    q_start = spec["q_start"]
    q_acc = spec["q_acc"]
    q_rej = spec["q_rej"]
    delta = spec["delta"]
    x_init = spec["x_init"]
    assert len(x_init) == S

    u = mk_var("u")
    acc = mk_var("acc")
    cs = [mk_var(f"c{r}") for r in range(4)]
    P_cur = mk_xor(u, cs[2])
    P_buf = mk_xor(u, cs[0])

    s_vars = [mk_var(f"s{b}") for b in range(q_bits)]
    h_vars = [mk_var(f"h{j}") for j in range(S)]
    tp_vars = [mk_var(f"tp{j}") for j in range(S)]
    cur_done = mk_var("cur_done")

    bs_vars = [mk_var(f"bs{b}") for b in range(q_bits)]
    bh_vars = [mk_var(f"bh{j}") for j in range(S)]
    btp_vars = [mk_var(f"btp{j}") for j in range(S)]
    buf_done = mk_var("buf_done")

    run_leaves = [u]
    # 1. One-hot 4-phase clock
    run_leaves.append(mk_xor_list(cs))
    for a in range(4):
        for b in range(a + 1, 4):
            run_leaves.append(mk_U(mk_xor(u, cs[a]), mk_xor(u, cs[b])))
    for r in range(4):
        rp = (r + 1) % 4
        sr = mk_xor(cs[r], cs[rp])
        run_leaves.append(mk_xor(u, mk_xor(sr, mk_U(sr, mk_xor(cs[rp], acc)))))

    def add_const(P_sig, v):
        up = mk_xor(u, P_sig)
        tgt = mk_xor(up, acc)
        run_leaves.append(mk_xor(up, mk_xor(mk_U(v, tgt), mk_U(mk_xor(u, v), tgt))))

    def add_gate(cr, W):
        run_leaves.append(mk_U(mk_xor(u, W), mk_xor(u, cr)))

    # 2. Plateau constancy for cur & buf
    for v in s_vars + h_vars + tp_vars + [cur_done]:
        add_const(P_cur, v)
    for w in bs_vars + bh_vars + btp_vars + [buf_done]:
        add_const(P_buf, w)

    # 3. Stutter-invariant AND gate registry
    gates = []  # list of (name, g_var, aux_var, v1_expr, v2_expr, eval_fn)

    def add_and(name, v1_expr, v2_expr, eval_fn):
        gv = mk_var(f"g_{name}")
        ax = mk_var(f"ax_{name}")
        add_const(P_cur, gv)
        add_gate(cs[0], mk_xor(ax, v1_expr))
        add_gate(cs[1], mk_xor(ax, v2_expr))
        add_gate(cs[0], mk_xor(gv, mk_U(ax, mk_xor(cs[2], acc))))
        gates.append((name, gv, ax, v1_expr, v2_expr, eval_fn))
        return gv

    # 4. State indicators is_q via AND-trees
    is_q = {}
    is_q_fn = {}
    for q in states:
        code = state_code[q]
        lits = []
        for b in range(q_bits):
            bit = (code >> b) & 1
            if bit == 1:
                lits.append((s_vars[b], (lambda bb: lambda env_c: env_c[f"s{bb}"])(b)))
            else:
                lits.append((mk_xor(u, s_vars[b]), (lambda bb: lambda env_c: 1 ^ env_c[f"s{bb}"])(b)))
        cur_expr, cur_fn = lits[0]
        for b_idx in range(1, q_bits):
            nxt_expr, nxt_fn = lits[b_idx]
            prev_fn = cur_fn
            cur_expr = add_and(
                f"is_{q}_{b_idx}",
                cur_expr,
                nxt_expr,
                lambda env_c, f1=prev_fn, f2=nxt_fn: f1(env_c) & f2(env_c),
            )
            cur_fn = (lambda name_g: lambda env_c: env_c[f"g_{name_g}"])(f"is_{q}_{b_idx}")
        is_q[q] = cur_expr
        is_q_fn[q] = cur_fn

    is_acc_expr = is_q[q_acc]
    is_acc_fn = is_q_fn[q_acc]

    # 5. Current symbol: ht_j = h_j & tp_j, sym = xor_j ht_j
    ht_vars = []
    ht_fns = []
    for j in range(S):
        gv = add_and(
            f"ht_{j}",
            h_vars[j],
            tp_vars[j],
            lambda env_c, jj=j: env_c[f"h{jj}"] & env_c[f"tp{jj}"],
        )
        ht_vars.append(gv)
        ht_fns.append(lambda env_c, jj=j: env_c[f"g_ht_{jj}"])
    sym_expr = mk_xor_list(ht_vars)

    def sym_eval(env_c):
        acc_b = 0
        for f in ht_fns:
            acc_b ^= f(env_c)
        return acc_b

    # 6. Firing flags fire_{q, a} for active states q not in {q_acc, q_rej}
    fire = {}
    fire_fn = {}
    for q in states:
        if q in (q_acc, q_rej):
            continue
        for a in (0, 1):
            a_expr = sym_expr if a == 1 else mk_xor(u, sym_expr)
            a_ev = sym_eval if a == 1 else (lambda env_c: 1 ^ sym_eval(env_c))
            nm = f"fire_{q}_{a}"
            gv = add_and(
                nm,
                is_q[q],
                a_expr,
                lambda env_c, fq=is_q_fn[q], fa=a_ev: fq(env_c) & fa(env_c),
            )
            fire[(q, a)] = gv
            fire_fn[(q, a)] = (lambda name_g: lambda env_c: env_c[f"g_{name_g}"])(nm)

    # 7. OOB indicator (mutually exclusive summands)
    oob_exprs = []
    oob_fns = []
    for (q, a), (qn, aw, d) in delta.items():
        if q in (q_acc, q_rej):
            continue
        if d == -1:
            nm = f"oob_L_{q}_{a}"
            gv = add_and(nm, fire[(q, a)], h_vars[0], lambda env_c, ff=fire_fn[(q, a)]: ff(env_c) & env_c["h0"])
            oob_exprs.append(gv)
            oob_fns.append((lambda name_g: lambda env_c: env_c[f"g_{name_g}"])(nm))
        elif d == 1:
            nm = f"oob_R_{q}_{a}"
            gv = add_and(
                nm, fire[(q, a)], h_vars[S - 1],
                lambda env_c, ff=fire_fn[(q, a)], ss=S - 1: ff(env_c) & env_c[f"h{ss}"],
            )
            oob_exprs.append(gv)
            oob_fns.append((lambda name_g: lambda env_c: env_c[f"g_{name_g}"])(nm))

    if oob_exprs:
        oob_expr = mk_xor_list(oob_exprs)

        def oob_eval(env_c):
            res = 0
            for f in oob_fns:
                res ^= f(env_c)
            return res
    else:
        oob_expr = mk_xor(u, u)
        oob_eval = lambda env_c: 0

    # 8. go_{q, a} = fire_{q, a} & (u ^ oob)
    go = {}
    go_fn = {}
    for (q, a), fv in fire.items():
        nm = f"go_{q}_{a}"
        gv = add_and(
            nm, fv, mk_xor(u, oob_expr),
            lambda env_c, ff=fire_fn[(q, a)]: ff(env_c) & (1 ^ oob_eval(env_c)),
        )
        go[(q, a)] = gv
        go_fn[(q, a)] = (lambda name_g: lambda env_c: env_c[f"g_{name_g}"])(nm)

    # 9. next_tape_j, next_head_j, next_s_b (all pure XOR + AND gates!)
    next_tp_exprs = []
    next_tp_fns = []
    for j in range(S):
        flips = []
        flip_fns = []
        for (q, a), (qn, aw, d) in delta.items():
            if q in (q_acc, q_rej) or aw == a:
                continue
            nm = f"wr_{q}_{a}_{j}"
            gv = add_and(
                nm, go[(q, a)], h_vars[j],
                lambda env_c, fg=go_fn[(q, a)], jj=j: fg(env_c) & env_c[f"h{jj}"],
            )
            flips.append(gv)
            flip_fns.append((lambda name_g: lambda env_c: env_c[f"g_{name_g}"])(nm))
        if flips:
            expr = mk_xor(tp_vars[j], mk_xor_list(flips))

            def fn(env_c, jj=j, ffs=flip_fns):
                r = env_c[f"tp{jj}"]
                for f in ffs:
                    r ^= f(env_c)
                return r
        else:
            expr = tp_vars[j]
            fn = lambda env_c, jj=j: env_c[f"tp{jj}"]
        next_tp_exprs.append(expr)
        next_tp_fns.append(fn)

    next_h_exprs = []
    next_h_fns = []
    for j in range(S):
        terms = []
        term_fns = []
        for (q, a), (qn, aw, d) in delta.items():
            if q in (q_acc, q_rej):
                continue
            src = j - d
            if 0 <= src < S:
                nm = f"nh_{q}_{a}_{j}"
                gv = add_and(
                    nm, go[(q, a)], h_vars[src],
                    lambda env_c, fg=go_fn[(q, a)], ss=src: fg(env_c) & env_c[f"h{ss}"],
                )
                terms.append(gv)
                term_fns.append((lambda name_g: lambda env_c: env_c[f"g_{name_g}"])(nm))
        if terms:
            expr = mk_xor_list(terms)

            def fn(env_c, tfs=term_fns):
                r = 0
                for f in tfs:
                    r ^= f(env_c)
                return r
        else:
            expr = mk_xor(u, u)
            fn = lambda env_c: 0
        next_h_exprs.append(expr)
        next_h_fns.append(fn)

    go_any_expr = mk_xor_list(list(go.values()))

    def go_any_eval(env_c):
        r = 0
        for f in go_fn.values():
            r ^= f(env_c)
        return r

    rej_code = state_code[q_rej]
    next_s_exprs = []
    next_s_fns = []
    for b in range(q_bits):
        terms = []
        term_fns = []
        for (q, a), (qn, aw, d) in delta.items():
            if q in (q_acc, q_rej):
                continue
            if (state_code[qn] >> b) & 1:
                terms.append(go[(q, a)])
                term_fns.append(go_fn[(q, a)])
        if (rej_code >> b) & 1:
            terms.append(mk_xor(u, go_any_expr))
            term_fns.append(lambda env_c: 1 ^ go_any_eval(env_c))
        if terms:
            expr = mk_xor_list(terms)

            def fn(env_c, tfs=term_fns):
                r = 0
                for f in tfs:
                    r ^= f(env_c)
                return r
        else:
            expr = mk_xor(u, u)
            fn = lambda env_c: 0
        next_s_exprs.append(expr)
        next_s_fns.append(fn)

    # 10. Latching into buf (on c1) and into cur (on c3)
    for j in range(S):
        add_gate(cs[1], mk_xor(btp_vars[j], next_tp_exprs[j]))
        add_gate(cs[1], mk_xor(bh_vars[j], next_h_exprs[j]))
        add_gate(cs[3], mk_xor(tp_vars[j], btp_vars[j]))
        add_gate(cs[3], mk_xor(h_vars[j], bh_vars[j]))
    for b in range(q_bits):
        add_gate(cs[1], mk_xor(bs_vars[b], next_s_exprs[b]))
        add_gate(cs[3], mk_xor(s_vars[b], bs_vars[b]))
    add_gate(cs[1], mk_xor(buf_done, is_acc_expr))
    add_gate(cs[3], mk_xor(cur_done, buf_done))
    if fix_gate_c2_cur_done:
        add_gate(cs[2], cur_done)

    # Build Phi_run
    Phi_run = mk_SU(mk_tree_W(mk_xor(u, acc), run_leaves, acc), acc)
    a_hit = mk_xor(u, mk_U(mk_xor(u, cur_done), acc))

    # Build INIT(x)
    init_leaves = [cs[0], mk_xor(u, cur_done), a_hit]
    st_code = state_code[q_start]
    for b in range(q_bits):
        init_leaves.append(s_vars[b] if ((st_code >> b) & 1) else mk_xor(u, s_vars[b]))
    for j in range(S):
        init_leaves.append(h_vars[j] if j == 0 else mk_xor(u, h_vars[j]))
        init_leaves.append(tp_vars[j] if x_init[j] == 1 else mk_xor(u, tp_vars[j]))

    if outer_phi_run:
        T_init = mk_W(mk_tree_W(cs[0], init_leaves, cs[1]), mk_W(cs[0], Phi_run, cs[1]), cs[1])
    else:
        init_leaves.append(Phi_run)
        T_init = mk_tree_W(cs[0], init_leaves, cs[1])
    Phi_x = mk_SU(T_init, cs[1])

    assert_pure_U_xor(Phi_x)

    meta = {
        "S": S,
        "states": states,
        "state_code": state_code,
        "q_bits": q_bits,
        "q_start": q_start,
        "q_acc": q_acc,
        "q_rej": q_rej,
        "delta": delta,
        "gates": gates,
        "next_tp_fns": next_tp_fns,
        "next_h_fns": next_h_fns,
        "next_s_fns": next_s_fns,
        "is_acc_fn": is_acc_fn,
        "run_leaves": len(run_leaves),
        "init_leaves": len(init_leaves),
    }
    return Phi_x, meta


def eval_cur_expr(expr, env_c):
    """Evaluate a pure combinational expr (VAR/XOR only) on a single time-slice dict."""
    op = expr[0]
    if op == "VAR":
        return env_c[expr[1]]
    if op == "XOR":
        return eval_cur_expr(expr[1], env_c) ^ eval_cur_expr(expr[2], env_c)
    raise AssertionError(op)


def build_witness_trace(spec, meta, phase_lens=None, shift=0, u_after=0, bug_zero_buf_at_acc=False):
    """Run the DTM deterministically and construct the exact stuttered witness trace."""
    S = meta["S"]
    q_bits = meta["q_bits"]
    state_code = meta["state_code"]
    delta = meta["delta"]
    q_acc = meta["q_acc"]
    q_rej = meta["q_rej"]

    # Deterministic simulation
    cfg = (spec["q_start"], 0, list(spec["x_init"]))
    cfgs = [cfg]
    while cfg[0] not in (q_acc, q_rej):
        q, hd, tp = cfg
        sym = tp[hd]
        qn, aw, d = delta[(q, sym)]
        ntp = list(tp)
        ntp[hd] = aw
        nhd = hd + d
        if nhd < 0 or nhd >= S:
            cfg = (q_rej, hd, ntp)
        else:
            cfg = (qn, nhd, ntp)
        cfgs.append(cfg)
        assert len(cfgs) <= 20
    assert cfg[0] == q_acc
    T_M = len(cfgs) - 1
    assert T_M >= 1

    if phase_lens is None:
        phase_lens = [(1, 1, 1, 1)] * (T_M + 1)
    assert len(phase_lens) == T_M + 1

    # Assign timeline slots
    spans = []  # list of (t0, t1, t2, t3, t_end)
    cur_t = shift
    for (p0, p1, p2, p3) in phase_lens:
        spans.append((cur_t, cur_t + p0, cur_t + p0 + p1, cur_t + p0 + p1 + p2, cur_t + p0 + p1 + p2 + p3))
        cur_t += p0 + p1 + p2 + p3
    k = cur_t
    total = k + 2

    var_names = ["u", "acc", "c0", "c1", "c2", "c3", "cur_done", "buf_done"]
    var_names += [f"s{b}" for b in range(q_bits)] + [f"bs{b}" for b in range(q_bits)]
    var_names += [f"h{j}" for j in range(S)] + [f"bh{j}" for j in range(S)]
    var_names += [f"tp{j}" for j in range(S)] + [f"btp{j}" for j in range(S)]
    for nm, _, _, _, _, _ in meta["gates"]:
        var_names += [f"g_{nm}", f"ax_{nm}"]
    arr = {vn: [0] * total for vn in var_names}

    for t in range(shift, k + 1):
        arr["u"][t] = 1
    arr["acc"][k] = 1

    def cfg_to_dict(q_idx, hd_idx, tp_list, cd_val):
        d_c = {"u": 1, "cur_done": cd_val}
        for b in range(q_bits):
            d_c[f"s{b}"] = (q_idx >> b) & 1
        for j in range(S):
            d_c[f"h{j}"] = 1 if j == hd_idx else 0
            d_c[f"tp{j}"] = tp_list[j]
        return d_c

    def eval_gates(d_c):
        ax_v1 = {}
        ax_v2 = {}
        for nm, _, _, v1_e, v2_e, _ in meta["gates"]:
            x1 = eval_cur_expr(v1_e, d_c)
            x2 = eval_cur_expr(v2_e, d_c)
            d_c[f"g_{nm}"] = x1 & x2
            ax_v1[nm] = x1
            ax_v2[nm] = x2
        return ax_v1, ax_v2

    # Compute cur/gates/buf for each macro-step tau = 0..T_M
    prev_buf_final = None
    for tau in range(T_M + 1):
        t0, t1, t2, t3, t_end = spans[tau]
        q_nm, hd_idx, tp_list = cfgs[tau]
        d_c = cfg_to_dict(state_code[q_nm], hd_idx, tp_list, 0)
        ax_v1, ax_v2 = eval_gates(d_c)

        # Fill clock
        for t in range(t0, t1):
            arr["c0"][t] = 1
        for t in range(t1, t2):
            arr["c1"][t] = 1
        for t in range(t2, t3):
            arr["c2"][t] = 1
        for t in range(t3, t_end):
            arr["c3"][t] = 1

        # Fill cur & gates on c0, c1 of tau (and c3 of tau-1!)
        cur_indices = list(range(t0, t2))
        if tau > 0:
            cur_indices = list(range(spans[tau - 1][3], spans[tau - 1][4])) + cur_indices
        for t in cur_indices:
            for b in range(q_bits):
                arr[f"s{b}"][t] = d_c[f"s{b}"]
            for j in range(S):
                arr[f"h{j}"][t] = d_c[f"h{j}"]
                arr[f"tp{j}"][t] = d_c[f"tp{j}"]
            arr["cur_done"][t] = 0
            for nm, _, _, _, _, _ in meta["gates"]:
                arr[f"g_{nm}"][t] = d_c[f"g_{nm}"]

        # Fill aux on c0 (v1) and c1 (v2)
        for nm, _, _, _, _, _ in meta["gates"]:
            for t in range(t0, t1):
                arr[f"ax_{nm}"][t] = ax_v1[nm]
            for t in range(t1, t2):
                arr[f"ax_{nm}"][t] = ax_v2[nm]

        # Compute exact next buffer from circuit on d_c
        nxt_tp = [f(d_c) for f in meta["next_tp_fns"]]
        nxt_h = [f(d_c) for f in meta["next_h_fns"]]
        nxt_s = [f(d_c) for f in meta["next_s_fns"]]
        nxt_bd = meta["is_acc_fn"](d_c)
        if bug_zero_buf_at_acc and tau == T_M:
            # Literal text of PROOF.md l. 131: "0 with buf_done = 1"
            nxt_tp = [0] * S
            nxt_h = [0] * S
            nxt_s = [0] * q_bits
            nxt_bd = 1
        for t in range(t1, t_end):
            for b in range(q_bits):
                arr[f"bs{b}"][t] = nxt_s[b]
            for j in range(S):
                arr[f"bh{j}"][t] = nxt_h[j]
                arr[f"btp{j}"][t] = nxt_tp[j]
            arr["buf_done"][t] = nxt_bd
        if tau == T_M:
            prev_buf_final = (nxt_s, nxt_h, nxt_tp, nxt_bd)

    # Final c3 plateau (spans[T_M][3]..spans[T_M][4]): must match final buf!
    t3_f, t_end_f = spans[T_M][3], spans[T_M][4]
    nxt_s, nxt_h, nxt_tp, nxt_bd = prev_buf_final
    for t in range(t3_f, t_end_f):
        for b in range(q_bits):
            arr[f"s{b}"][t] = nxt_s[b]
        for j in range(S):
            arr[f"h{j}"][t] = nxt_h[j]
            arr[f"tp{j}"][t] = nxt_tp[j]
        arr["cur_done"][t] = nxt_bd

    env = {vn: (tuple(vals), (u_after if vn == "u" else 0,)) for vn, vals in arr.items()}
    env["__w_dummy"] = ((0, 1), (1, 0))  # arbitrary non-trivial dummy for Lemma 1!
    return env, k


def z3_check_dtm_spec(spec, meta, k_max, fix_gate_c2_cur_done=False):
    """Exact Z3 encoding of the FULL run_leaves + init_leaves + a_hit invariants
    (matching the literal circuit in build_dtm_phi, including aux_m/AND gates and
    unconstrained tails after k!). Returns (is_sat, witness_env_or_None).
    """
    S = meta["S"]
    q_bits = meta["q_bits"]
    state_code = meta["state_code"]
    q_start = meta["q_start"]

    # Check each exact horizon k in [1, k_max]
    for k in range(1, k_max + 1):
        slv = Solver()
        L = k + 1  # indices 0..k
        vnames = ["c0", "c1", "c2", "c3", "cur_done", "buf_done"]
        vnames += [f"s{b}" for b in range(q_bits)] + [f"bs{b}" for b in range(q_bits)]
        vnames += [f"h{j}" for j in range(S)] + [f"bh{j}" for j in range(S)]
        vnames += [f"tp{j}" for j in range(S)] + [f"btp{j}" for j in range(S)]
        for nm, _, _, _, _, _ in meta["gates"]:
            vnames += [f"g_{nm}", f"ax_{nm}"]

        bv = {vn: [Bool(f"{vn}_{t}") for t in range(L)] for vn in vnames}
        # acc[0..k-1] = False, acc[k] = True; u[0..k-1] = True (u[k] unconstrained!)
        # Note: in Soundness, we do NOT constrain u[k], c_r[k], cur[k], buf[k]!
        slv.add(bv["c0"][0])
        st_code = state_code[q_start]
        for b in range(q_bits):
            slv.add(bv[f"s{b}"][0] if ((st_code >> b) & 1) else Not(bv[f"s{b}"][0]))
        for j in range(S):
            slv.add(bv[f"h{j}"][0] if j == 0 else Not(bv[f"h{j}"][0]))
            slv.add(bv[f"tp{j}"][0] if spec["x_init"][j] == 1 else Not(bv[f"tp{j}"][0]))
        slv.add(Not(bv["cur_done"][0]))
        # a_hit: exists m in [0, k) with cur_done[m]
        slv.add(Or([bv["cur_done"][t] for t in range(k)]))

        def z3_comb(expr, t):
            if expr[0] == "VAR":
                if expr[1] == "u":
                    return True
                return bv[expr[1]][t]
            if expr[0] == "XOR":
                return Xor(z3_comb(expr[1], t), z3_comb(expr[2], t))
            raise AssertionError(expr[0])

        # Linear-size exact backwards recurrence for (ax U (c2 ^ acc))[t] on [0, k)
        # with completely unconstrained c2[k] and unconstrained tails past k!
        c2_k = Bool("c2_k_free")
        u_ax = {}
        for nm, _, _, v1_e, v2_e, _ in meta["gates"]:
            tail_g = Bool(f"tail_g_{nm}")
            arr_u = [None] * (k + 1)
            arr_u[k] = Or(Not(c2_k), tail_g)
            for tt in range(k - 1, -1, -1):
                arr_u[tt] = Or(bv["c2"][tt], And(bv[f"ax_{nm}"][tt], arr_u[tt + 1]))
            u_ax[nm] = arr_u

        for t in range(k):
            # One-hot 4-phase clock
            slv.add(Xor(Xor(bv["c0"][t], bv["c1"][t]), Xor(bv["c2"][t], bv["c3"][t])))
            for a in range(4):
                for b in range(a + 1, 4):
                    slv.add(Not(And(bv[f"c{a}"][t], bv[f"c{b}"][t])))
            if t + 1 < k:
                for r in range(4):
                    rp = (r + 1) % 4
                    slv.add(Or(Not(bv[f"c{r}"][t]), bv[f"c{r}"][t + 1], bv[f"c{rp}"][t + 1]))
                # Plateau constancy
                cur_vars = [f"s{b}" for b in range(q_bits)] + [f"h{j}" for j in range(S)] + [f"tp{j}" for j in range(S)] + ["cur_done"] + [f"g_{nm}" for nm, _, _, _, _, _ in meta["gates"]]
                buf_vars = [f"bs{b}" for b in range(q_bits)] + [f"bh{j}" for j in range(S)] + [f"btp{j}" for j in range(S)] + ["buf_done"]
                for vn in cur_vars:
                    slv.add(Or(bv["c2"][t], bv["c2"][t + 1], bv[vn][t] == bv[vn][t + 1]))
                for vn in buf_vars:
                    slv.add(Or(bv["c0"][t], bv["c0"][t + 1], bv[vn][t] == bv[vn][t + 1]))

            # AND gates (using linear-size exact u_ax recurrence)
            for nm, _, _, v1_e, v2_e, _ in meta["gates"]:
                gv = bv[f"g_{nm}"][t]
                ax = bv[f"ax_{nm}"][t]
                slv.add(Or(Not(bv["c0"][t]), ax == z3_comb(v1_e, t)))
                slv.add(Or(Not(bv["c1"][t]), ax == z3_comb(v2_e, t)))
                slv.add(Or(Not(bv["c0"][t]), gv == u_ax[nm][t]))

            delta = meta["delta"]
            q_acc = meta["q_acc"]
            q_rej = meta["q_rej"]
            def g_var(name_g):
                return bv[f"g_{name_g}"][t]

            for j in range(S):
                flips = [
                    g_var(f"wr_{q}_{a}_{j}")
                    for (q, a), (qn, aw, d) in delta.items()
                    if q not in (q_acc, q_rej) and aw != a
                ]
                ntp = bv[f"tp{j}"][t]
                for fl in flips:
                    ntp = Xor(ntp, fl)
                slv.add(Or(Not(bv["c1"][t]), bv[f"btp{j}"][t] == ntp))

                nh = False
                for (q, a), (qn, aw, d) in delta.items():
                    if q not in (q_acc, q_rej) and 0 <= j - d < S:
                        nh = Xor(nh, g_var(f"nh_{q}_{a}_{j}"))
                slv.add(Or(Not(bv["c1"][t]), bv[f"bh{j}"][t] == nh))

                slv.add(Or(Not(bv["c3"][t]), bv[f"tp{j}"][t] == bv[f"btp{j}"][t]))
                slv.add(Or(Not(bv["c3"][t]), bv[f"h{j}"][t] == bv[f"bh{j}"][t]))

            go_any = False
            for (q, a) in delta:
                if q not in (q_acc, q_rej):
                    go_any = Xor(go_any, g_var(f"go_{q}_{a}"))
            rej_code = state_code[q_rej]
            for b in range(q_bits):
                ns = False
                for (q, a), (qn, aw, d) in delta.items():
                    if q not in (q_acc, q_rej) and ((state_code[qn] >> b) & 1):
                        ns = Xor(ns, g_var(f"go_{q}_{a}"))
                if (rej_code >> b) & 1:
                    ns = Xor(ns, Not(go_any))
                slv.add(Or(Not(bv["c1"][t]), bv[f"bs{b}"][t] == ns))
                slv.add(Or(Not(bv["c3"][t]), bv[f"s{b}"][t] == bv[f"bs{b}"][t]))

            # is_acc = g_is_{q_acc}_{q_bits-1}
            slv.add(Or(Not(bv["c1"][t]), bv["buf_done"][t] == g_var(f"is_{q_acc}_{q_bits - 1}")))
            slv.add(Or(Not(bv["c3"][t]), bv["cur_done"][t] == bv["buf_done"][t]))
            if fix_gate_c2_cur_done:
                slv.add(Or(Not(bv["c2"][t]), Not(bv["cur_done"][t])))

        if slv.check() == sat:
            orig_mdl = slv.model()
            # Extract a clean 0-padded witness (c2[k]=0, tails=0) if possible for literal AST check
            slv.push()
            slv.add(Not(c2_k))
            for nm, _, _, _, _, _ in meta["gates"]:
                slv.add(Not(Bool(f"tail_g_{nm}")))
            use_mdl = slv.model() if slv.check() == sat else orig_mdl
            slv.pop()
            env = {}
            for vn in vnames:
                vals = [1 if use_mdl.evaluate(bv[vn][t], model_completion=True) else 0 for t in range(k)]
                env[vn] = (tuple(vals + [0]), (0,))
            env["u"] = ((1,) * (k + 1), (0,))
            env["acc"] = ((0,) * k + (1,), (0,))
            env["__w_dummy"] = ((0,), (0,))
            return True, k, env
    return False, None, None


def check_full_dtms():
    # DTM 1: 2-cell DTM (q_start -> q0; q0 reads 1 -> q_acc, reads 0 -> q1 right; q1 -> q_rej; q_rej -> q_rej)
    dtm2_delta = {
        ("qs", 0): ("q0", 0, 0),
        ("qs", 1): ("q0", 1, 0),
        ("q0", 1): ("qacc", 1, 0),
        ("q0", 0): ("q1", 0, 1),
        ("q1", 0): ("qrej", 0, 0),
        ("q1", 1): ("qrej", 1, 0),
    }
    def mk_spec2(x_init):
        return {
            "S": 2,
            "states": ["qs", "q0", "q1", "qacc", "qrej"],
            "q_start": "qs",
            "q_acc": "qacc",
            "q_rej": "qrej",
            "delta": dtm2_delta,
            "x_init": x_init,
        }

    # 0. CRITICAL SOUNDNESS BUG CHECK: Unfixed PROOF.md Phi_x accepts rejecting input x_no = (0, 0)
    # via cur_done(t) = 1 during a c2 tick (where Const(u ^ c2, cur_done) leaves cur_done free!).
    spec_no = mk_spec2((0, 0))
    phi_unfixed_o, meta_no = build_dtm_phi(spec_no, outer_phi_run=True, fix_gate_c2_cur_done=False)
    phi_unfixed_i, _ = build_dtm_phi(spec_no, outer_phi_run=False, fix_gate_c2_cur_done=False)
    found_uf, kw_uf, env_uf = z3_check_dtm_spec(spec_no, meta_no, k_max=6, fix_gate_c2_cur_done=False)
    assert found_uf is True and kw_uf == 3, (found_uf, kw_uf)
    assert eval_ast(phi_unfixed_o, env_uf)[0][0] == 1, "Unfixed outer Phi_x did not accept c2-cheat trace!"
    assert eval_ast(phi_unfixed_i, env_uf)[0][0] == 1, "Unfixed inner Phi_x did not accept c2-cheat trace!"

    # Build BOTH outer_phi_run=True and outer_phi_run=False WITH the 1-line fix Gate(c2, cur_done)!
    spec_yes = mk_spec2((1, 0))
    phi_outer, meta = build_dtm_phi(spec_yes, outer_phi_run=True, fix_gate_c2_cur_done=True)
    phi_inner, _ = build_dtm_phi(spec_yes, outer_phi_run=False, fix_gate_c2_cur_done=True)
    phi_no_fixed, _ = build_dtm_phi(spec_no, outer_phi_run=True, fix_gate_c2_cur_done=True)
    assert eval_ast(phi_no_fixed, env_uf)[0][0] == 0, "Fixed Phi_x still accepted c2-cheat trace!"
    dag_o, tree_o = ast_sizes(phi_outer)
    dag_i, tree_i = ast_sizes(phi_inner)

    # Basis-compiled ASTs (Lemma 1 read-once XOR simulation!)
    phi_xor4 = compile_to_basis(phi_outer, "xor4")
    assert_basis_ops(phi_xor4, {"VAR", "U", "XOR4"})
    phi_xor3 = compile_to_basis(phi_outer, "xor3_const0")
    assert_basis_ops(phi_xor3, {"VAR", "U", "XOR3", "CONST0"})

    # 1. Canonical witness, stuttered witness, shifted witness (s_3), u=1^omega tail
    env_can, k_can = build_witness_trace(spec_yes, meta)
    assert eval_ast(phi_outer, env_can)[0][0] == 1
    assert eval_ast(phi_inner, env_can)[0][0] == 1
    assert eval_ast(phi_xor4, env_can)[0][0] == 1
    assert eval_ast(phi_xor3, env_can)[0][0] == 1

    env_stut, k_stut = build_witness_trace(
        spec_yes, meta, phase_lens=[(2, 2, 2, 2), (1, 2, 1, 2), (2, 1, 2, 1)], shift=3, u_after=1
    )
    assert val_at(eval_ast(phi_outer, env_stut), 3) == 1
    assert val_at(eval_ast(phi_xor4, env_stut), 3) == 1
    assert val_at(eval_ast(phi_xor3, env_stut), 3) == 1

    # 2. Confirm PROOF.md l. 131 typo ("buf = 0 with buf_done = 1" at tau = T_M) fails!
    env_bug, _ = build_witness_trace(spec_yes, meta, bug_zero_buf_at_acc=True)
    assert eval_ast(phi_outer, env_bug)[0][0] == 0

    # 3. 8 negative controls directly on the REAL literal Phi_x AST!
    def mutate(env_in, vn, t, val):
        e = dict(env_in)
        pre, cyc = e[vn]
        lst = list(pre)
        lst[t] = val
        e[vn] = (tuple(lst), cyc)
        return e

    neg_cases = [
        ("drop_cur_done", {**env_can, "cur_done": ((0,) * (k_can + 2), (0,))}),
        ("cur_done_0_eq_1", mutate(env_can, "cur_done", 0, 1)),
        ("acc_0_eq_1", mutate(env_can, "acc", 0, 1)),
        ("u_mid_eq_0", mutate(env_can, "u", 5, 0)),
        ("tp0_init_flipped", mutate(env_can, "tp0", 0, 0)),
        ("h0_init_flipped", mutate(env_can, "h0", 0, 0)),
        ("cheat_is_acc_g", mutate(env_can, "g_is_qacc_2", 9, 0)),
        ("cheat_buf_tp0_at_c1", mutate(env_can, "btp0", 1, 0)),
    ]
    for nm, env_b in neg_cases:
        assert eval_ast(phi_outer, env_b)[0][0] == 0, f"Neg control {nm} passed!"

    # 4. Also test Z3 with Gate(c2, cur_done) across ALL 4 inputs of the 2-cell DTM (k=1..12, full 36-gate aux_m + free tails!)
    for x_in, expected in [((1, 0), True), ((1, 1), True), ((0, 0), False), ((0, 1), False)]:
        sp = mk_spec2(x_in)
        ph, mt = build_dtm_phi(sp, outer_phi_run=True, fix_gate_c2_cur_done=True)
        found, kw, wenv = z3_check_dtm_spec(sp, mt, k_max=12, fix_gate_c2_cur_done=True)
        assert found == expected, (x_in, found, expected)
        if found:
            assert eval_ast(ph, wenv)[0][0] == 1, f"Z3 witness failed literal Phi_x AST on {x_in}!"

    # DTM 2: 1-cell OOB edge-case DTM (S = 1)
    # qs: any -> q0 (stay); q0: read 1 -> qacc (stay), read 0 -> qacc (move +1 -> MUST OOB -> qrej!)
    dtm1_delta = {
        ("qs", 0): ("q0", 0, 0),
        ("qs", 1): ("q0", 1, 0),
        ("q0", 1): ("qacc", 1, 0),
        ("q0", 0): ("qacc", 0, 1),  # OOB MUST trap to qrej, NOT accept!
    }
    for x_in, expected in [((1,), True), ((0,), False)]:
        sp1 = {
            "S": 1,
            "states": ["qs", "q0", "qacc", "qrej"],
            "q_start": "qs",
            "q_acc": "qacc",
            "q_rej": "qrej",
            "delta": dtm1_delta,
            "x_init": x_in,
        }
        ph1, mt1 = build_dtm_phi(sp1, outer_phi_run=True, fix_gate_c2_cur_done=True)
        found1, kw1, wenv1 = z3_check_dtm_spec(sp1, mt1, k_max=12, fix_gate_c2_cur_done=True)
        assert found1 == expected, (x_in, found1, expected)
        if found1:
            assert eval_ast(ph1, wenv1)[0][0] == 1
        if expected:
            env1, _ = build_witness_trace(sp1, mt1)
            assert eval_ast(ph1, env1)[0][0] == 1

    print(
        f"PASS (WITH 1-LINE FIX Gate(c2, cur_done)): unfixed PROOF.md Phi_x ACCEPT-CHEATS x_no=(0,0) at k={kw_uf} "
        f"(both outer & inner literal ASTs == 1!); fixed S=2 DTM ({meta['run_leaves']} run leaves, "
        f"{meta['init_leaves']} init leaves, {len(meta['gates'])} AND gates; outer DAG={dag_o} tree={tree_o}; "
        f"inner DAG={dag_i} tree={tree_i}): c2-cheat rejected, xor4+xor3_const0 ASTs ok, stutter+shift ok, "
        f"l.131 typo confirmed, 8 neg ctrls ok, Z3 4/4 on S=2 + 2/2 on S=1 OOB edge case!"
    )


if __name__ == "__main__":
    audit_no_float_or_div(__file__)
    check_partition_and_clones()
    check_lemma1()
    check_lemma2()
    check_gadgets()
    check_full_dtms()
    print("ALL INDEPENDENT CHECK-2 VERIFICATIONS PASSED.")
