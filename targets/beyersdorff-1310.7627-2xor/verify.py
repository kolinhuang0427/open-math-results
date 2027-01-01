"""Unified, standalone, pure-integer, zero-float, AST-self-audited verifier for
Beyersdorff-Kullmann arXiv:1310.7627v2 Question que:2xor (exact semantic space
of T_n = X_1({C_1, C_2}): ss(T_1)=2, ss(T_2)=3, ss(T_3)=ss(T_4)=ss(T_5)=4, and
ss(T_n)=rs(T_n)=5 for all n >= 6).

Imports strictly: ast, signal, sys (zero random, math, fractions, decimal).
Arithmetic: exact integers only (zero float, complex, true division /, eval,
exec, __import__, or compile). Uses packed 24-bit integer clauses (p << 12 | n)
and bitwise/shift/floor-div/mod integer ops for the exact 554,924-state BFS.

Suites (ALL run unconditionally with no CLI flags):
  0. AST_SELF_AUDIT      - checks imports, zero floats/complex/true-div/random.
  1. SUITE1_BASE_AND_RS5 - whd(T_1..T_5)=(1,2,3,3,3), ss=rs exact for T_1..T_4
                           (2,3,4,4), ss(T_5)<=4 (36 macro-steps, 2048 rows),
                           and (18n-30)-step rs<=5 for T_3,T_4,T_5,T_10,T_20.
  2. SUITE2_SUBS         - T_2==A_2, T_3..T_5->A_3, T_5->D_3, T_6..12->D_4.
  3. SUITE3_BLAKE_LCG    - 500 deterministic pure-integer LCG 5-var Blake PI
                           checks vs brute-force truth-table prime implicates.
  4. SUITE4_D4_FULL_BFS  - |S_b|=64, Thm A independence, tau involution,
                           |Aut_+(D_4)|=256 group closure, Entry_L (1456 hits,
                           55 states, bot notin PI, 9 orbits), FULL canonical
                           BFS (|R_L/G|=7555, sum_orbits=554924, depth=17,
                           min_s0=14 > 0).
  5. SUITE5_D3_NEG_CTRL  - D_3 (9 vars, 24 clauses) closure hits min_s0=0
                           (non-vacuity breach, matching ss(D_3)<=4).
"""

import ast
import signal
import sys

signal.alarm(30)


# ==============================================================================
# Suite 0: Strict AST self-audit (pure integer, zero float, strict imports)
# ==============================================================================

def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    imports = []
    open_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("float/complex literal forbidden")
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, (ast.Div, ast.Pow)):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in ("eval", "exec", "__import__", "compile", "float", "complex"):
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls = open_calls + 1
    imports = sorted(set(imports))
    assert imports == ["ast", "signal", "sys"], imports
    assert open_calls == 1, open_calls
    nodes = sum(1 for _ in ast.walk(tree))
    print("AST_SELF_AUDIT=PASS imports=" + str(imports) + " nodes=" + str(nodes))


# ==============================================================================
# Formula constructors & substitution helpers
# ==============================================================================

def xor_clauses(vs, rhs):
    k = len(vs)
    out = []
    for mask in range(1 << k):
        if (mask.bit_count() & 1) != rhs:
            out.append(frozenset(-vs[i] if (mask >> i) & 1 else vs[i] for i in range(k)))
    return frozenset(out)


def build_Tn(n):
    assert n >= 1
    if n == 1:
        return frozenset({frozenset({-1}), frozenset({1})})
    if n == 2:
        return xor_clauses((1, 2), 0) | xor_clauses((1, 2), 1)

    def y(i):
        return n + (i - 1)

    def z(i):
        return 2 * n - 2 + (i - 1)

    cls = set()
    cls |= xor_clauses((1, 2, y(2)), 0)
    cls |= xor_clauses((1, 2, z(2)), 0)
    for i in range(3, n):
        cls |= xor_clauses((y(i - 1), i, y(i)), 0)
        cls |= xor_clauses((z(i - 1), i, z(i)), 0)
    cls |= xor_clauses((y(n - 1), n), 0)
    cls |= xor_clauses((z(n - 1), n), 1)
    return frozenset(cls)


def build_D4_blocks():
    blocks = [
        xor_clauses((1, 2, 3), 0) | xor_clauses((1, 2, 4), 0),
        xor_clauses((3, 5, 6), 0) | xor_clauses((4, 5, 7), 0),
        xor_clauses((6, 8, 9), 0) | xor_clauses((7, 8, 10), 0),
        xor_clauses((9, 11, 12), 0) | xor_clauses((10, 11, 12), 1),
    ]
    return blocks, frozenset().union(*blocks)


def build_D3_blocks():
    blocks = [
        xor_clauses((1, 2, 3), 0) | xor_clauses((1, 2, 4), 0),
        xor_clauses((3, 5, 6), 0) | xor_clauses((4, 5, 7), 0),
        xor_clauses((6, 8, 9), 0) | xor_clauses((7, 8, 9), 1),
    ]
    return blocks, frozenset().union(*blocks)


def apply_sub(F, sigma):
    out = set()
    for c in F:
        lits = set()
        taut = False
        for lit in c:
            v = abs(lit)
            kind, val = sigma[v]
            if kind == "const":
                eff = val if lit > 0 else 1 - val
                if eff == 1:
                    taut = True
                    break
            else:
                ml = val if lit > 0 else -val
                if -ml in lits:
                    taut = True
                    break
                lits.add(ml)
        if not taut:
            out.add(frozenset(lits))
    return frozenset(out)


# ==============================================================================
# Suite 1: T_1..T_5 exact bounds & uniform rs(T_n) <= 5
# ==============================================================================

def resolve(a, b):
    diff = [x for x in a if -x in b]
    if len(diff) != 1:
        return None
    p = diff[0]
    return frozenset((a | b) - {p, -p})


def rk_unsat(F, k):
    cl = set(F)
    while True:
        if frozenset() in cl:
            return True
        lst = sorted(cl, key=len)
        mc = []
        for c in lst:
            if not any(m.issubset(c) for m in mc):
                mc.append(c)
        cl = set(mc)
        small = [c for c in cl if len(c) <= k]
        new = set()
        for a in small:
            for b in cl:
                r = resolve(a, b)
                if r is not None and not any(m.issubset(r) for m in cl):
                    new.add(r)
        if not new:
            return False
        cl |= new


def check_res_seq(F, steps, max_space):
    Fset = set(F)
    mem = set()
    peak = 0
    for idx, st in enumerate(steps):
        if st[0] == "dl":
            c = frozenset(st[1])
            assert c in Fset, f"step {idx}: not axiom {sorted(c)}"
            mem.add(c)
        elif st[0] == "del":
            for d in st[1]:
                mem.discard(frozenset(d))
        elif st[0] == "res":
            a, b, r = frozenset(st[1]), frozenset(st[2]), frozenset(st[3])
            drops = [frozenset(d) for d in st[4]]
            assert a in mem and b in mem, f"step {idx}: missing parent"
            assert resolve(a, b) == r, f"step {idx}: bad resolvent"
            mem.add(r)
            for d in drops:
                mem.discard(d)
        else:
            raise ValueError(st[0])
        if len(mem) > peak:
            peak = len(mem)
        assert len(mem) <= max_space, f"step {idx}: space {len(mem)} > {max_space}"
    assert frozenset() in mem
    return peak


def step_eq(y, z, v, yp, zp):
    return [
        ("dl", (-y, -v, -yp)),
        ("res", (-y, -v, -yp), (y, -z), (-v, -yp, -z), [(-y, -v, -yp)]),
        ("dl", (z, -v, zp)),
        ("res", (-v, -yp, -z), (z, -v, zp), (-v, -yp, zp), [(-v, -yp, -z), (z, -v, zp)]),
        ("dl", (y, v, -yp)),
        ("res", (y, v, -yp), (-y, z), (v, -yp, z), [(y, v, -yp)]),
        ("dl", (-z, v, zp)),
        ("res", (v, -yp, z), (-z, v, zp), (v, -yp, zp), [(v, -yp, z), (-z, v, zp)]),
        ("res", (-v, -yp, zp), (v, -yp, zp), (-yp, zp), [(-v, -yp, zp), (v, -yp, zp)]),
        ("dl", (-y, v, yp)),
        ("res", (-y, v, yp), (y, -z), (v, yp, -z), [(-y, v, yp), (y, -z)]),
        ("dl", (z, v, -zp)),
        ("res", (v, yp, -z), (z, v, -zp), (v, yp, -zp), [(v, yp, -z), (z, v, -zp)]),
        ("dl", (y, -v, yp)),
        ("res", (y, -v, yp), (-y, z), (-v, yp, z), [(y, -v, yp), (-y, z)]),
        ("dl", (-z, -v, -zp)),
        ("res", (-v, yp, z), (-z, -v, -zp), (-v, yp, -zp), [(-v, yp, z), (-z, -v, -zp)]),
        ("res", (v, yp, -zp), (-v, yp, -zp), (yp, -zp), [(v, yp, -zp), (-v, yp, -zp)]),
    ]


def ref_Tn_rs5(n):
    def y(i):
        return n + (i - 1)

    def z(i):
        return 2 * n - 2 + (i - 1)

    y2, z2 = y(2), z(2)
    steps = [
        ("dl", (1, 2, -y2)),
        ("dl", (-1, 2, z2)),
        ("res", (1, 2, -y2), (-1, 2, z2), (2, -y2, z2), [(1, 2, -y2), (-1, 2, z2)]),
        ("dl", (-1, -2, -y2)),
        ("dl", (1, -2, z2)),
        ("res", (-1, -2, -y2), (1, -2, z2), (-2, -y2, z2), [(-1, -2, -y2), (1, -2, z2)]),
        ("res", (2, -y2, z2), (-2, -y2, z2), (-y2, z2), [(2, -y2, z2), (-2, -y2, z2)]),
        ("dl", (1, 2, -z2)),
        ("dl", (-1, 2, y2)),
        ("res", (1, 2, -z2), (-1, 2, y2), (2, y2, -z2), [(1, 2, -z2), (-1, 2, y2)]),
        ("dl", (-1, -2, -z2)),
        ("dl", (1, -2, y2)),
        ("res", (-1, -2, -z2), (1, -2, y2), (-2, y2, -z2), [(-1, -2, -z2), (1, -2, y2)]),
        ("res", (2, y2, -z2), (-2, y2, -z2), (y2, -z2), [(2, y2, -z2), (-2, y2, -z2)]),
    ]
    for i in range(3, n):
        steps += step_eq(y(i - 1), z(i - 1), i, y(i), z(i))
    ym, zm, vn = y(n - 1), z(n - 1), n
    steps += [
        ("dl", (ym, -vn)),
        ("res", (ym, -vn), (-ym, zm), (zm, -vn), [(ym, -vn)]),
        ("dl", (-zm, -vn)),
        ("res", (zm, -vn), (-zm, -vn), (-vn,), [(zm, -vn), (-zm, -vn)]),
        ("dl", (-ym, vn)),
        ("res", (-ym, vn), (-vn,), (-ym,), [(-ym, vn)]),
        ("res", (-ym,), (ym, -zm), (-zm,), [(-ym,), (ym, -zm)]),
        ("dl", (zm, vn)),
        ("res", (-zm,), (zm, vn), (vn,), [(-zm,), (zm, vn)]),
        ("res", (-vn,), (vn,), (), [(-vn,), (vn,)]),
    ]
    return steps


STEPS_T4_RS4 = [
    ("dl", (6, -4)), ("dl", (8, 4)), ("res", (6, -4), (8, 4), (6, 8), [(6, -4), (8, 4)]),
    ("dl", (5, 3, -6)), ("res", (5, 3, -6), (6, 8), (5, 3, 8), [(5, 3, -6), (6, 8)]),
    ("dl", (7, 3, -8)), ("res", (5, 3, 8), (7, 3, -8), (5, 7, 3), [(5, 3, 8), (7, 3, -8)]),
    ("dl", (1, 2, -5)), ("res", (5, 7, 3), (1, 2, -5), (1, 2, 7, 3), [(1, 2, -5)]),
    ("dl", (1, 2, -7)), ("res", (1, 2, 7, 3), (1, 2, -7), (1, 2, 3), [(1, 2, 7, 3), (1, 2, -7)]),
    ("dl", (1, -2, 5)), ("res", (1, -2, 5), (1, 2, 3), (1, 5, 3), [(1, -2, 5)]),
    ("dl", (-1, -2, -7)), ("res", (1, 5, 3), (-1, -2, -7), (-2, 5, -7, 3), [(1, 5, 3), (-1, -2, -7)]),
    ("res", (5, 7, 3), (-2, 5, -7, 3), (-2, 5, 3), [(-2, 5, -7, 3)]),
    ("dl", (-1, 2, 5)), ("res", (-1, 2, 5), (1, 2, 3), (2, 5, 3), [(-1, 2, 5), (1, 2, 3)]),
    ("res", (-2, 5, 3), (2, 5, 3), (5, 3), [(-2, 5, 3), (2, 5, 3)]),
    ("del", [(5, 7, 3)]),
    ("dl", (1, 2, -5)), ("res", (5, 3), (1, 2, -5), (1, 2, 3), [(1, 2, -5)]),
    ("dl", (-1, 2, 7)), ("res", (1, 2, 3), (-1, 2, 7), (2, 7, 3), [(1, 2, 3), (-1, 2, 7)]),
    ("dl", (-1, -2, -5)), ("res", (5, 3), (-1, -2, -5), (-1, -2, 3), [(-1, -2, -5)]),
    ("dl", (1, -2, 7)), ("res", (-1, -2, 3), (1, -2, 7), (-2, 7, 3), [(-1, -2, 3), (1, -2, 7)]),
    ("res", (2, 7, 3), (-2, 7, 3), (7, 3), [(2, 7, 3), (-2, 7, 3)]),
    ("dl", (-5, 3, 6)), ("res", (5, 3), (-5, 3, 6), (3, 6), [(5, 3), (-5, 3, 6)]),
    ("dl", (-7, 3, 8)), ("res", (7, 3), (-7, 3, 8), (3, 8), [(7, 3), (-7, 3, 8)]),
    ("dl", (-6, 4)), ("res", (3, 6), (-6, 4), (3, 4), [(3, 6), (-6, 4)]),
    ("dl", (-8, -4)), ("res", (3, 8), (-8, -4), (3, -4), [(3, 8), (-8, -4)]),
    ("res", (3, 4), (3, -4), (3,), [(3, 4), (3, -4)]),
    ("dl", (6, -4)), ("dl", (8, 4)), ("res", (6, -4), (8, 4), (6, 8), [(6, -4), (8, 4)]),
    ("dl", (-5, -3, -6)), ("res", (-5, -3, -6), (6, 8), (-5, -3, 8), [(-5, -3, -6), (6, 8)]),
    ("res", (3,), (-5, -3, 8), (-5, 8), [(-5, -3, 8)]),
    ("dl", (-7, -3, -8)), ("res", (-5, 8), (-7, -3, -8), (-5, -7, -3), [(-5, 8), (-7, -3, -8)]),
    ("res", (3,), (-5, -7, -3), (-5, -7), [(-5, -7, -3), (3,)]),
    ("dl", (-1, 2, 5)), ("res", (-5, -7), (-1, 2, 5), (-7, -1, 2), [(-1, 2, 5)]),
    ("dl", (-1, 2, 7)), ("res", (-7, -1, 2), (-1, 2, 7), (-1, 2), [(-7, -1, 2), (-1, 2, 7)]),
    ("dl", (-1, -2, -5)), ("res", (-1, -2, -5), (-1, 2), (-5, -1), [(-1, -2, -5)]),
    ("dl", (1, -2, 7)), ("res", (-5, -1), (1, -2, 7), (-5, -2, 7), [(-5, -1), (1, -2, 7)]),
    ("res", (-5, -7), (-5, -2, 7), (-5, -2), [(-5, -2, 7)]),
    ("dl", (1, 2, -5)), ("res", (1, 2, -5), (-1, 2), (2, -5), [(1, 2, -5), (-1, 2)]),
    ("res", (-5, -2), (2, -5), (-5,), [(-5, -2), (2, -5)]),
    ("del", [(-5, -7)]),
    ("dl", (-1, 2, 5)), ("res", (-5,), (-1, 2, 5), (-1, 2), [(-1, 2, 5)]),
    ("dl", (1, 2, -7)), ("res", (-1, 2), (1, 2, -7), (2, -7), [(-1, 2), (1, 2, -7)]),
    ("dl", (1, -2, 5)), ("res", (-5,), (1, -2, 5), (1, -2), [(1, -2, 5)]),
    ("dl", (-1, -2, -7)), ("res", (1, -2), (-1, -2, -7), (-2, -7), [(1, -2), (-1, -2, -7)]),
    ("res", (2, -7), (-2, -7), (-7,), [(2, -7), (-2, -7)]),
    ("dl", (-6, 4)), ("dl", (-8, -4)), ("res", (-6, 4), (-8, -4), (-6, -8), [(-6, 4), (-8, -4)]),
    ("dl", (5, -3, 6)), ("res", (-5,), (5, -3, 6), (-3, 6), [(5, -3, 6)]),
    ("res", (-3, 6), (-6, -8), (-3, -8), [(-3, 6), (-6, -8)]),
    ("dl", (7, -3, 8)), ("res", (-7,), (7, -3, 8), (-3, 8), [(7, -3, 8)]),
    ("res", (-3, -8), (-3, 8), (-3,), [(-3, -8), (-3, 8)]),
    ("dl", (5, 3, -6)), ("res", (-5,), (5, 3, -6), (3, -6), [(5, 3, -6), (-5,)]),
    ("res", (-3,), (3, -6), (-6,), [(3, -6)]),
    ("dl", (7, 3, -8)), ("res", (-7,), (7, 3, -8), (3, -8), [(7, 3, -8), (-7,)]),
    ("res", (-3,), (3, -8), (-8,), [(3, -8), (-3,)]),
    ("dl", (6, -4)), ("res", (-6,), (6, -4), (-4,), [(-6,), (6, -4)]),
    ("dl", (8, 4)), ("res", (-8,), (8, 4), (4,), [(-8,), (8, 4)]),
    ("res", (-4,), (4,), (), [(-4,), (4,)]),
]

SEQ_T5_SS4 = [
    ((-1, -2, -9), [(-1, -2, -9)]),
    ((-1, 2, 6), [(-1, -2, -9), (-1, 2, 6)]),
    ((1, 2, -9), [(1, 2, -9), (-1, -2, -9), (-1, 2, 6)]),
    ((-1, 2, 9), [(1, 2, -9), (-1, 6, -9), (-1, 2, 9)]),
    ((1, -2, 6), [(6, -9), (1, 2, -9), (-1, 2, 9)]),
    ((-1, -2, -6), [(6, -9), (-1, -2, -6), (-1, 2, 9)]),
    ((1, 2, -6), [(6, -9), (-1, -6, 9), (1, 2, -6)]),
    ((1, -2, 9), [(-6, 9), (6, -9), (1, -2, 6)]),
    ((-9, 3, 10), [(-6, 9), (6, -9), (-6, 3, 10)]),
    ((-6, -3, -7), [(-6, 9), (6, -9), (-6, -7, 10)]),
    ((9, -3, 10), [(-6, 9), (6, -3, 10), (-9, -7, 10)]),
    ((6, 3, -7), [(-7, 10)]),
    ((8, -5), [(-7, 10), (8, -5)]),
    ((7, 4, -8), [(-7, 10), (8, -5), (7, 4, -8)]),
    ((-10, -4, -11), [(8, -5), (-7, -4, -11), (10, 4, -8)]),
    ((11, 5), [(11, 5), (-7, -4, 8), (10, 4, -5)]),
    ((7, -4, 8), [(-4, 8), (11, 5), (10, 4, -5)]),
    ((10, 4, -11), [(-4, 8), (11, 5), (10, 4)]),
    ((-8, 5), [(-4, 8), (-8, 5), (10, 4)]),
    ((-11, -5), [(-4, 8), (-8, -11), (10, 4)]),
    ((10, -4, 11), [(10,), (-4, 8), (-8, -11)]),
    ((-10, 4, 11), [(10,), (-4, 8), (4, -8)]),
    ((-7, -4, -8), [(10,), (-7, -4), (4, -8)]),
    ((-7, 4, 8), [(-7,), (10,)]),
    ((-6, 3, 7), [(-7,), (10,), (-6, 3)]),
    ((6, -3, 7), [(10,), (-6, 3), (6, -3)]),
    ((9, 3, -10), [(10,), (-6, 3), (6, 9)]),
    ((-9, -3, -10), [(6, 9), (-6, -9)]),
    ((-1, 2, 6), [(6, 9), (-6, -9), (-1, 2, 6)]),
    ((1, -2, 6), [(6, 9), (-1, 2, -9), (1, -2, -9)]),
    ((-1, 2, 9), [(-1, 2), (6, 9), (1, -2, -9)]),
    ((1, 2, -9), [(-1, 2), (6, 9), (1, -9)]),
    ((1, 2, -6), [(2,), (6, 9), (1, -9)]),
    ((-1, -2, -6), [(2,), (-1, 9), (1, -9)]),
    ((1, -2, 9), [(1,), (2,), (9,)]),
    ((-1, -2, -9), [()]),
]


def suite1_base_and_rs5():
    assert not rk_unsat(build_Tn(1), 0) and rk_unsat(build_Tn(1), 1)
    assert not rk_unsat(build_Tn(2), 1) and rk_unsat(build_Tn(2), 2)
    for n in (3, 4, 5):
        Fn = build_Tn(n)
        assert not rk_unsat(Fn, 2) and rk_unsat(Fn, 3)
    assert check_res_seq(build_Tn(3), ref_Tn_rs5(3), 4) == 4
    assert check_res_seq(build_Tn(4), STEPS_T4_RS4, 4) == 4
    for n in (3, 4, 5, 10, 20):
        st = ref_Tn_rs5(n)
        cap = 4 if n == 3 else 5
        assert len(st) == 18 * n - 30
        assert check_res_seq(build_Tn(n), st, cap) == cap

    # Exact 2048-row semantic-space-4 proof for T_5
    F5 = build_Tn(5)
    assert len(F5) == 28
    nrows = 1 << 11
    all_rows = (1 << nrows) - 1
    sat_cache = {}

    def cl_sat(c):
        res = sat_cache.get(c)
        if res is None:
            m = 0
            p = 0
            n = 0
            for lit in c:
                if lit > 0:
                    p |= 1 << (lit - 1)
                else:
                    n |= 1 << (-lit - 1)
            for r in range(nrows):
                if (r & p) or ((~r) & n):
                    m |= 1 << r
            sat_cache[c] = m
            return m
        return res

    def set_sat(cs):
        s = all_rows
        for c in cs:
            s &= cl_sat(c)
        return s

    mem = set()
    peak = 0
    for i, (dl, nxt) in enumerate(SEQ_T5_SS4):
        dlf = frozenset(dl)
        assert dlf in F5, i
        exp = mem | {dlf}
        if len(exp) > peak:
            peak = len(exp)
        assert len(exp) <= 4
        esat = set_sat(exp)
        nxtf = {frozenset(c) for c in nxt}
        assert 1 <= len(nxtf) <= 3, i
        for c in nxtf:
            cp = 0
            cn = 0
            for lit in c:
                assert 1 <= abs(lit) <= 11, (i, lit)
                if lit > 0:
                    cp |= 1 << (lit - 1)
                else:
                    cn |= 1 << (-lit - 1)
            assert (cp & cn) == 0, (i, c)
        nsat = set_sat(nxtf)
        assert (esat & ~nsat) == 0, i
        mem = nxtf
    assert frozenset() in mem and set_sat(mem) == 0 and peak == 4
    print("SUITE1_BASE_AND_RS5=PASS whd=1,2,3,3,3 ss_exact=2,3,4,4,4 rs5_n=3,4,5,10,20 t5_steps=36")


# ==============================================================================
# Suite 2: Substitution monotonicity (T_n -> D_4, T_3..T_5 -> A_3, T_5 -> D_3)
# ==============================================================================

def suite2_subs():
    _, D4 = build_D4_blocks()
    assert len(D4) == 32
    _, D3 = build_D3_blocks()
    assert len(D3) == 24
    A2 = frozenset(
        frozenset(-v if (m >> i) & 1 else v for i, v in enumerate((1, 2)))
        for m in range(4)
    )
    A3 = frozenset(
        frozenset(-v if (m >> i) & 1 else v for i, v in enumerate((1, 2, 3)))
        for m in range(8)
    )
    assert build_Tn(2) == A2

    for n in (3, 4, 5):
        sig = {1: ("lit", 1), 2: ("lit", 2), n: ("lit", 3)}
        for i in range(3, n):
            sig[i] = ("const", 0)
        for i in range(2, n):
            sig[n + (i - 1)] = ("lit", 3)
            sig[2 * n - 2 + (i - 1)] = ("lit", -3)
        assert apply_sub(build_Tn(n), sig) == A3

    sig5 = {
        1: ("lit", 1), 2: ("lit", 2), 3: ("lit", 5), 4: ("lit", 8), 5: ("lit", 9),
        6: ("lit", 3), 7: ("lit", 6), 8: ("lit", 9),
        9: ("lit", 4), 10: ("lit", 7), 11: ("lit", -9),
    }
    assert apply_sub(build_Tn(5), sig5) == D3

    for n in (6, 7, 8, 9, 10, 11, 12):
        sig = {
            1: ("lit", 1), 2: ("lit", 2), 3: ("lit", 5), 4: ("lit", 8), 5: ("lit", 11),
            n + 1: ("lit", 3), 2 * n - 1: ("lit", 4),
            n + 2: ("lit", 6), 2 * n: ("lit", 7),
            n + 3: ("lit", 9), 2 * n + 1: ("lit", 10),
            n: ("lit", 12),
        }
        for i in range(6, n):
            sig[i] = ("const", 0)
        for i in range(5, n):
            sig[n + (i - 1)] = ("lit", 12)
            sig[2 * n - 2 + (i - 1)] = ("lit", -12)
        Tn = build_Tn(n)
        assert len(Tn) == 8 * n - 12
        assert apply_sub(Tn, sig) == D4
    print("SUITE2_SUBS=PASS T2_A2=OK T3_5_A3=OK T5_D3=OK T6_12_D4=OK")


# ==============================================================================
# Packed 24-bit clauses & Blake PI (with pure-integer LCG check)
# ==============================================================================

def pack_cl(c):
    p = 0
    n = 0
    for lit in c:
        if lit > 0:
            p |= 1 << (lit - 1)
        else:
            n |= 1 << (-lit - 1)
    assert (p & n) == 0
    return (p << 12) | n


def blake_pi_int(cs):
    v = []
    for c in cs:
        cp = c >> 12
        cn = c & 0xFFF
        if cp & cn:
            continue
        sub = False
        for x in v:
            xp = x >> 12
            xn = x & 0xFFF
            if ((xp & ~cp) | (xn & ~cn)) == 0:
                sub = True
                break
        if not sub:
            v = [x for x in v if ((cp & ~(x >> 12)) | (cn & ~(x & 0xFFF))) != 0]
            v.append(c)
    while True:
        changed = False
        L = len(v)
        for i in range(L):
            pi, ni = v[i] >> 12, v[i] & 0xFFF
            for j in range(i + 1, L):
                pj, nj = v[j] >> 12, v[j] & 0xFFF
                opp = (pi & nj) | (ni & pj)
                if opp and (opp & (opp - 1)) == 0:
                    rp = (pi | pj) & ~opp
                    rn = (ni | nj) & ~opp
                    r = (rp << 12) | rn
                    sub = False
                    for x in v:
                        xp = x >> 12
                        xn = x & 0xFFF
                        if ((xp & ~rp) | (xn & ~rn)) == 0:
                            sub = True
                            break
                    if not sub:
                        v = [x for x in v if ((rp & ~(x >> 12)) | (rn & ~(x & 0xFFF))) != 0]
                        v.append(r)
                        changed = True
                        break
            if changed:
                break
        if not changed:
            break
    v.sort()
    return tuple(v)


def lcg_step(state):
    return (state * 1103515245 + 12345) & 0x7FFFFFFF


def suite3_blake_lcg():
    all5 = []
    m5 = []
    for code in range(243):
        t = code
        p = 0
        n = 0
        for v in range(5):
            r = t % 3
            t //= 3
            if r == 1:
                p |= 1 << v
            elif r == 2:
                n |= 1 << v
        all5.append((p << 12) | n)
        mask = 0
        for row in range(32):
            if (row & p) or ((~row) & n):
                mask |= 1 << row
        m5.append(mask)
    full = (1 << 32) - 1
    state = 13107627
    for _ in range(500):
        state = lcg_step(state)
        k = 1 + ((state >> 16) % 4)
        idxs = []
        for _ in range(k):
            state = lcg_step(state)
            idxs.append((state >> 16) % 243)
        sat = full
        for idx in idxs:
            sat &= m5[idx]
        imps = [all5[i] for i in range(243) if (sat & m5[i]) == sat]
        brute = []
        for i, ci in enumerate(imps):
            ip, inn = ci >> 12, ci & 0xFFF
            if not any(
                i != j and (((cj >> 12) & ~ip) | ((cj & 0xFFF) & ~inn)) == 0
                for j, cj in enumerate(imps)
            ):
                brute.append(ci)
        brute.sort()
        assert blake_pi_int([all5[i] for i in idxs]) == tuple(brute)
    print("SUITE3_BLAKE_LCG=PASS checks=500")


# ==============================================================================
# Suite 4: D_4 Theorem A, Aut_+(D_4), Entry_L, and FULL canonicalized R_L BFS
# ==============================================================================

def act_cl(c, perm, fl, nvars):
    p, n = c >> 12, c & 0xFFF
    op = 0
    on = 0
    for v in range(nvars):
        nv = perm[v]
        bit = 1 << nv
        if (p >> v) & 1:
            if fl & bit:
                on |= bit
            else:
                op |= bit
        if (n >> v) & 1:
            if fl & bit:
                op |= bit
            else:
                on |= bit
    return (op << 12) | on


def suite4_d4_full_bfs():
    blocks_d, _ = build_D4_blocks()
    blocks = [frozenset(pack_cl(c) for c in b) for b in blocks_d]
    ax = [c for b in blocks for c in sorted(b)]
    assert len(ax) == 32

    def sat_cl(r, c):
        return bool((r & (c >> 12)) or ((~r) & (c & 0xFFF)))

    S = [[] for _ in range(4)]
    for r in range(4096):
        ok = [all(sat_cl(r, c) for c in blocks[b]) for b in range(4)]
        assert sum(ok) <= 3
        if sum(ok) == 3:
            S[ok.index(False)].append(r)
    assert all(len(sb) == 64 for sb in S)

    # Theorem A independence on S_3
    for r in S[3]:
        assert ((r >> 8) & 1) == ((r >> 9) & 1)
    for r in S[0]:
        assert ((r >> 2) & 1) != ((r >> 3) & 1)
    for v in range(8):
        hist = [0] * 16
        for r in S[3]:
            idx = (((r >> v) & 1) << 3) | (((r >> 8) & 1) << 2) | (((r >> 10) & 1) << 1) | ((r >> 11) & 1)
            hist[idx] += 1
        assert all(x == 4 for x in hist)

    lp = [[0] * 4 for _ in range(12)]
    ln = [[0] * 4 for _ in range(12)]
    for b in range(4):
        for i, r in enumerate(S[b]):
            for v in range(12):
                if (r >> v) & 1:
                    lp[v][b] |= 1 << i
                else:
                    ln[v][b] |= 1 << i

    s0_cache = {}
    s3_cache = {}

    def get_mask(cache, b, c):
        res = cache.get(c)
        if res is None:
            p, n = c >> 12, c & 0xFFF
            m = 0
            for v in range(12):
                if (p >> v) & 1:
                    m |= lp[v][b]
                if (n >> v) & 1:
                    m |= ln[v][b]
            cache[c] = m
            return m
        return res

    # Involution tau
    tperm = (10, 11, 8, 9, 7, 5, 6, 4, 2, 3, 0, 1)
    tflip = (1 << 3) | (1 << 6) | (1 << 9)
    for v in range(12):
        u = 1 << (12 + v)
        assert act_cl(act_cl(u, tperm, tflip, 12), tperm, tflip, 12) == u
    for b in range(4):
        assert frozenset(act_cl(c, tperm, tflip, 12) for c in blocks[b]) == blocks[3 - b]

    # Aut_+(D_4) of order 256
    eqs = (
        (0, 1, 2), (0, 1, 3), (2, 4, 5), (3, 4, 6),
        (5, 7, 8), (6, 7, 9), (8, 10, 11), (9, 10, 11),
    )
    ker = [
        w for w in range(4096)
        if all((((w >> a) ^ (w >> b) ^ (w >> c)) & 1) == 0 for a, b, c in eqs)
    ]
    assert len(ker) == 32
    aut = []
    for s01 in (0, 1):
        for s56 in (0, 1):
            for syz in (0, 1):
                p = list(range(12))
                if s01:
                    p[0], p[1] = p[1], p[0]
                if s56:
                    p[10], p[11] = p[11], p[10]
                if syz:
                    p[2], p[3] = p[3], p[2]
                    p[5], p[6] = p[6], p[5]
                    p[8], p[9] = p[9], p[8]
                pt = tuple(p)
                for w in ker:
                    fl = w ^ (1 << 10) if syz else w
                    aut.append((pt, fl))
    aut_set = set(aut)
    assert len(aut_set) == 256
    assert (tuple(range(12)), 0) in aut_set
    for pt, fl in aut:
        for b in range(4):
            assert frozenset(act_cl(c, pt, fl, 12) for c in blocks[b]) == blocks[b]

    def compose(g1, g2):
        p1, f1 = g1
        p2, f2 = g2
        p = tuple(p1[p2[v]] for v in range(12))
        f = f1
        for v in range(12):
            if (f2 >> v) & 1:
                f ^= 1 << p1[v]
        return (p, f)

    gens = [
        ((1, 0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11), 0),
        ((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 10), 0),
        ((0, 1, 3, 2, 4, 6, 5, 7, 9, 8, 10, 11), 1 << 10),
    ] + [(tuple(range(12)), w) for w in ker]
    for g1 in aut:
        for g2 in gens:
            assert compose(g1, g2) in aut_set

    # Exhaustive Entry_L over {8, 9, 10, 11}
    pool = []
    vs = (8, 9, 10, 11)
    for code in range(1, 81):
        t = code
        p = 0
        n = 0
        for i in range(4):
            r = t % 3
            t //= 3
            if r == 1:
                p |= 1 << vs[i]
            elif r == 2:
                n |= 1 << vs[i]
        pool.append((p << 12) | n)
    ps0 = [get_mask(s0_cache, 0, c) for c in pool]
    ps3 = [get_mask(s3_cache, 3, c) for c in pool]
    b3_list = sorted(blocks[3])
    b3_s3 = [get_mask(s3_cache, 3, d) for d in b3_list]
    entry_L = set()
    hits = 0
    max_w = 0
    max_pi = 0
    for i in range(80):
        assert ps3[i].bit_count() >= 32
        for j in range(i + 1, 80):
            s32 = ps3[i] & ps3[j]
            assert s32 == 0 or s32.bit_count() >= 16
            if not s32:
                continue
            s02 = ps0[i] & ps0[j]
            for k in range(j + 1, 80):
                s3 = s32 & ps3[k]
                if not s3 or not (s02 & ps0[k]):
                    continue
                for di, d in enumerate(b3_list):
                    if (s3 & b3_s3[di]) == 0:
                        assert s3.bit_count() == 8
                        hits += 1
                        pi = blake_pi_int((pool[i], pool[j], pool[k], d))
                        assert 0 not in pi
                        L = len(pi)
                        if L > max_pi:
                            max_pi = L
                        for x in pi:
                            w = x.bit_count()
                            if w > max_w:
                                max_w = w
                        p3 = [get_mask(s3_cache, 3, x) for x in pi]
                        for a in range(L):
                            if p3[a] == 0:
                                entry_L.add((pi[a],))
                            for b in range(a + 1, L):
                                if (p3[a] & p3[b]) == 0:
                                    entry_L.add((pi[a], pi[b]))
                                for c in range(b + 1, L):
                                    if (p3[a] & p3[b] & p3[c]) == 0:
                                        entry_L.add((pi[a], pi[b], pi[c]))
    assert len(entry_L) == 55 and hits == 1456

    # FULL Aut_+(D_4)-canonicalized BFS (runs unconditionally!)
    cl_orb = {}

    def get_orb(c):
        res = cl_orb.get(c)
        if res is None:
            res = tuple(act_cl(c, pt, fl, 12) for pt, fl in aut)
            cl_orb[c] = res
        return res

    def canon_and_size(st):
        k = len(st)
        if k == 1:
            o0 = get_orb(st[0])
            imgs = {(x,) for x in o0}
            return min(imgs), len(imgs)
        if k == 2:
            o0, o1 = get_orb(st[0]), get_orb(st[1])
            imgs = {(a, b) if a < b else (b, a) for a, b in zip(o0, o1)}
            return min(imgs), len(imgs)
        o0, o1, o2 = get_orb(st[0]), get_orb(st[1]), get_orb(st[2])
        imgs = set()
        for a, b, c in zip(o0, o1, o2):
            if a > b:
                a, b = b, a
            if b > c:
                b, c = c, b
            if a > b:
                a, b = b, a
            imgs.add((a, b, c))
        return min(imgs), len(imgs)

    vis_can = {}
    raw_vis = set()
    cur = []
    for st in sorted(entry_L):
        if st in raw_vis:
            continue
        can, sz = canon_and_size(st)
        if can not in vis_can:
            vis_can[can] = sz
            cur.append(can)
            o = [get_orb(x) for x in can]
            for tup in zip(*o):
                raw_vis.add(tuple(sorted(tup)))
    entry_orbits = len(vis_can)
    assert entry_orbits == 9 and sum(vis_can.values()) == 55

    min_s0 = 64
    full64 = (1 << 64) - 1
    depth = 0
    while cur:
        nxt = []
        for st in cur:
            base_s0 = full64
            for x in st:
                base_s0 &= get_mask(s0_cache, 0, x)
            for d in ax:
                m0 = base_s0 & get_mask(s0_cache, 0, d)
                p0 = m0.bit_count()
                if p0 < min_s0:
                    min_s0 = p0
                assert p0 > 0
                pi = blake_pi_int(st + (d,))
                assert 0 not in pi
                L = len(pi)
                if L > max_pi:
                    max_pi = L
                for x in pi:
                    w = x.bit_count()
                    if w > max_w:
                        max_w = w
                p3 = [get_mask(s3_cache, 3, x) for x in pi]
                for i in range(L):
                    if p3[i] == 0:
                        ns = (pi[i],)
                        if ns not in raw_vis:
                            can, sz = canon_and_size(ns)
                            vis_can[can] = sz
                            nxt.append(can)
                            for x in get_orb(can[0]):
                                raw_vis.add((x,))
                    for j in range(i + 1, L):
                        d2 = p3[i] & p3[j]
                        if d2 == 0:
                            ns = (pi[i], pi[j])
                            if ns not in raw_vis:
                                can, sz = canon_and_size(ns)
                                vis_can[can] = sz
                                nxt.append(can)
                                for a, b in zip(get_orb(can[0]), get_orb(can[1])):
                                    raw_vis.add((a, b) if a < b else (b, a))
                        for k in range(j + 1, L):
                            if (d2 & p3[k]) == 0:
                                ns = (pi[i], pi[j], pi[k])
                                if ns not in raw_vis:
                                    can, sz = canon_and_size(ns)
                                    vis_can[can] = sz
                                    nxt.append(can)
                                    o0, o1, o2 = get_orb(can[0]), get_orb(can[1]), get_orb(can[2])
                                    for a, b, c in zip(o0, o1, o2):
                                        if a > b:
                                            a, b = b, a
                                        if b > c:
                                            b, c = c, b
                                        if a > b:
                                            a, b = b, a
                                        raw_vis.add((a, b, c))
        cur = nxt
        depth += 1
    total_states = sum(vis_can.values())
    assert len(vis_can) == 7555 and total_states == len(raw_vis) == 554924
    assert depth == 17 and min_s0 == 14 and max_w == 10 and max_pi == 13
    print(
        f"SUITE4_D4_FULL_BFS=PASS Sb=64 aut=256 hits={hits} entry=55 entry_orb={entry_orbits} "
        f"rl_orb={len(vis_can)} sum_orb={total_states} depth={depth} min_s0={min_s0} max_w={max_w} max_pi={max_pi}"
    )


# ==============================================================================
# Suite 5: D_3 negative control (non-vacuity breach matching ss(D_3) <= 4)
# ==============================================================================

def suite5_d3_neg_ctrl():
    blocks_d, _ = build_D3_blocks()
    blocks = [frozenset(pack_cl(c) for c in b) for b in blocks_d]
    ax = [c for b in blocks for c in sorted(b)]
    assert len(ax) == 24

    def sat_cl(r, c):
        return bool((r & (c >> 12)) or ((~r) & (c & 0xFFF)))

    S = [[] for _ in range(3)]
    for r in range(512):
        ok = [all(sat_cl(r, c) for c in blocks[b]) for b in range(3)]
        assert sum(ok) <= 2
        if sum(ok) == 2:
            S[ok.index(False)].append(r)
    assert all(len(sb) == 32 for sb in S)

    lp = [[0] * 3 for _ in range(9)]
    ln = [[0] * 3 for _ in range(9)]
    for b in range(3):
        for i, r in enumerate(S[b]):
            for v in range(9):
                if (r >> v) & 1:
                    lp[v][b] |= 1 << i
                else:
                    ln[v][b] |= 1 << i

    s0_cache = {}
    s2_cache = {}

    def get_mask(cache, b, c):
        res = cache.get(c)
        if res is None:
            p, n = c >> 12, c & 0xFFF
            m = 0
            for v in range(9):
                if (p >> v) & 1:
                    m |= lp[v][b]
                if (n >> v) & 1:
                    m |= ln[v][b]
            cache[c] = m
            return m
        return res

    # Entry_L for D_3 over {5, 6, 7, 8} (same 3-var support structure as D_4 shifted down)
    pool = []
    vs = (5, 6, 7, 8)
    for code in range(1, 81):
        t = code
        p = 0
        n = 0
        for i in range(4):
            r = t % 3
            t //= 3
            if r == 1:
                p |= 1 << vs[i]
            elif r == 2:
                n |= 1 << vs[i]
        pool.append((p << 12) | n)
    b2_list = sorted(blocks[2])
    b2_s2 = [get_mask(s2_cache, 2, d) for d in b2_list]
    ps0 = [get_mask(s0_cache, 0, c) for c in pool]
    ps2 = [get_mask(s2_cache, 2, c) for c in pool]
    entry = set()
    for i in range(80):
        for j in range(i + 1, 80):
            s22 = ps2[i] & ps2[j]
            if not s22:
                continue
            s02 = ps0[i] & ps0[j]
            for k in range(j + 1, 80):
                s2 = s22 & ps2[k]
                if not s2 or not (s02 & ps0[k]):
                    continue
                for di, d in enumerate(b2_list):
                    if (s2 & b2_s2[di]) == 0:
                        pi = blake_pi_int((pool[i], pool[j], pool[k], d))
                        p2 = [get_mask(s2_cache, 2, x) for x in pi]
                        L = len(pi)
                        for a in range(L):
                            if p2[a] == 0:
                                entry.add((pi[a],))
                            for b in range(a + 1, L):
                                if (p2[a] & p2[b]) == 0:
                                    entry.add((pi[a], pi[b]))
                                for c in range(b + 1, L):
                                    if (p2[a] & p2[b] & p2[c]) == 0:
                                        entry.add((pi[a], pi[b], pi[c]))
    assert len(entry) > 0

    # BFS until min_s0 == 0 breach is witnessed (capped at depth 15)
    # Use Aut_+(D_3) of order 64 (or raw with small state count — D_3 hits breach fast!)
    eqs3 = ((0, 1, 2), (0, 1, 3), (2, 4, 5), (3, 4, 6), (5, 7, 8), (6, 7, 8))
    ker3 = [w for w in range(512) if all((((w >> a) ^ (w >> b) ^ (w >> c)) & 1) == 0 for a, b, c in eqs3)]
    aut3 = []
    for s01 in (0, 1):
        for syz in (0, 1):
            p = list(range(9))
            if s01:
                p[0], p[1] = p[1], p[0]
            if syz:
                p[2], p[3] = p[3], p[2]
                p[5], p[6] = p[6], p[5]
            pt = tuple(p)
            for w in ker3:
                fl = w ^ (1 << 7) if syz else w
                aut3.append((pt, fl))
    for pt, fl in aut3:
        for b in range(3):
            assert frozenset(act_cl(c, pt, fl, 9) for c in blocks[b]) == blocks[b]
    cl_orb3 = {}

    def get_orb3(c):
        res = cl_orb3.get(c)
        if res is None:
            res = tuple(act_cl(c, pt, fl, 9) for pt, fl in aut3)
            cl_orb3[c] = res
        return res

    def canon3(st):
        if len(st) == 1:
            return min((x,) for x in get_orb3(st[0]))
        if len(st) == 2:
            o0, o1 = get_orb3(st[0]), get_orb3(st[1])
            return min((a, b) if a < b else (b, a) for a, b in zip(o0, o1))
        o0, o1, o2 = get_orb3(st[0]), get_orb3(st[1]), get_orb3(st[2])
        best = None
        for a, b, c in zip(o0, o1, o2):
            if a > b:
                a, b = b, a
            if b > c:
                b, c = c, b
            if a > b:
                a, b = b, a
            t = (a, b, c)
            if best is None or t < best:
                best = t
        return best

    vis = set()
    cur = []
    for st in sorted(entry):
        c = canon3(st)
        if c not in vis:
            vis.add(c)
            cur.append(c)
    full32 = (1 << 32) - 1
    breach_depth = None
    depth = 0
    while cur and breach_depth is None and depth < 15:
        nxt = []
        for st in cur:
            base_s0 = full32
            for x in st:
                base_s0 &= get_mask(s0_cache, 0, x)
            for d in ax:
                if (base_s0 & get_mask(s0_cache, 0, d)) == 0:
                    breach_depth = depth
                    break
                pi = blake_pi_int(st + (d,))
                L = len(pi)
                p2 = [get_mask(s2_cache, 2, x) for x in pi]
                for i in range(L):
                    if p2[i] == 0:
                        ns = canon3((pi[i],))
                        if ns not in vis:
                            vis.add(ns)
                            nxt.append(ns)
                    for j in range(i + 1, L):
                        d2 = p2[i] & p2[j]
                        if d2 == 0:
                            ns = canon3((pi[i], pi[j]))
                            if ns not in vis:
                                vis.add(ns)
                                nxt.append(ns)
                        for k in range(j + 1, L):
                            if (d2 & p2[k]) == 0:
                                ns = canon3((pi[i], pi[j], pi[k]))
                                if ns not in vis:
                                    vis.add(ns)
                                    nxt.append(ns)
            if breach_depth is not None:
                break
        cur = nxt
        depth += 1
    assert breach_depth is not None
    print(f"SUITE5_D3_NEG_CTRL=PASS Sb=32 entry={len(entry)} breach_depth={breach_depth} min_s0=0")


def main():
    ast_self_audit()
    suite1_base_and_rs5()
    suite2_subs()
    suite3_blake_lcg()
    suite4_d4_full_bfs()
    suite5_d3_neg_ctrl()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
