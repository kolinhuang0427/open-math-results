"""Pure-stdlib exact verification for beyersdorff-lmcs2011-ctl-mc-posts-lattice.

Imports only ast and sys. Zero floats, division, modulo, exponentiation,
bitwise, or shift operations (uses exact set/frozenset/bool/int +, -, *).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
        ast.Invert,
        ast.LShift,
        ast.RShift,
    )
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, alias.name
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, node.module
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), node.value
        elif isinstance(node, banned_ops):
            raise AssertionError("banned operator: " + type(node).__name__)
        elif isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError("banned float name")
    return node_count


# ---------------------------------------------------------------------------
# Basic helpers (zero %, //, /, **, bitwise ops)
# ---------------------------------------------------------------------------

def is_even(k):
    x = k
    while x >= 2:
        x -= 2
    return x == 0


def mod2(k):
    return 0 if is_even(k) else 1


def xor_bool(a, b):
    return (a and not b) or (b and not a)


def popcount_tuple(t):
    c = 0
    for v in t:
        if v:
            c += 1
    return c


def all_bool_tuples(arity):
    res = [()]
    for _ in range(arity):
        nxt = []
        for t in res:
            nxt.append(t + (0,))
            nxt.append(t + (1,))
        res = nxt
    return res


def all_subsets_list(items):
    res = [()]
    for it in items:
        nxt = list(res)
        for s in res:
            nxt.append(s + (it,))
        res = nxt
    return [frozenset(s) for s in res]


class SmallRNG:
    """Tiny exact PRNG using exact subtraction only (modulus 257 * 251 = 64507)."""
    def __init__(self, seed):
        self.x = seed

    def step(self):
        # Polynomial step kept strictly < 64507
        y = self.x * 73 + 41
        while y >= 64507:
            y -= 64507
        self.x = y
        return y

    def pick(self, bound):
        v = self.step()
        while v >= bound * 1000:
            v -= bound * 1000
        while v >= bound * 100:
            v -= bound * 100
        while v >= bound * 10:
            v -= bound * 10
        while v >= bound:
            v -= bound
        return v


# ---------------------------------------------------------------------------
# CHECK 1: Post's lattice collapse & read-once generator realizations
# ---------------------------------------------------------------------------

def is_mono(f, arity):
    dom = all_bool_tuples(arity)
    for a in dom:
        for b in dom:
            le = True
            for i in range(arity):
                if a[i] > b[i]:
                    le = False
                    break
            if le and f(a) > f(b):
                return False
    return True


def is_affine(f, arity):
    dom = all_bool_tuples(arity)
    for a in dom:
        for b in dom:
            for c in dom:
                d = tuple(1 if xor_bool(xor_bool(a[i] == 1, b[i] == 1), c[i] == 1) else 0 for i in range(arity))
                lhs = f(d) == 1
                rhs = xor_bool(xor_bool(f(a) == 1, f(b) == 1), f(c) == 1)
                if lhs != rhs:
                    return False
    return True


def is_conj(f, arity):
    dom = all_bool_tuples(arity)
    ones = [a for a in dom if f(a) == 1]
    if len(ones) == 0 or len(ones) == len(dom):
        return True
    req = []
    for i in range(arity):
        if all(a[i] == 1 for a in ones):
            req.append(i)
    for a in dom:
        ok = all(a[i] == 1 for i in req)
        if (1 if ok else 0) != f(a):
            return False
    return True


def is_disj(f, arity):
    def df(a):
        na = tuple(1 - v for v in a)
        return 1 - f(na)
    return is_conj(df, arity)


def is_unary(f, arity):
    dom = all_bool_tuples(arity)
    deps = 0
    for i in range(arity):
        depends = False
        for a in dom:
            b = a[:i] + (1 - a[i],) + a[i + 1:]
            if f(a) != f(b):
                depends = True
                break
        if depends:
            deps += 1
    return deps <= 1


def classify_clone(gens):
    in_m = all(is_mono(f, n) for f, n in gens)
    in_l = all(is_affine(f, n) for f, n in gens)
    in_e = all(is_conj(f, n) for f, n in gens)
    in_v = all(is_disj(f, n) for f, n in gens)
    in_n = all(is_unary(f, n) for f, n in gens)
    if in_m and in_n:
        return "I"
    if in_n:
        return "N"
    if in_e:
        return "E"
    if in_v:
        return "V"
    if in_l:
        return "L"
    if in_m:
        return "M"
    return "BF"


def check_posts_lattice():
    f_not = lambda a: 1 - a[0]
    f_and = lambda a: 1 if (a[0] == 1 and a[1] == 1) else 0
    f_or = lambda a: 1 if (a[0] == 1 or a[1] == 1) else 0
    f_xor = lambda a: 1 if xor_bool(a[0] == 1, a[1] == 1) else 0
    f_eq = lambda a: 0 if xor_bool(a[0] == 1, a[1] == 1) else 1
    f_nand = lambda a: 1 - f_and(a)
    f_imp = lambda a: 1 if (a[0] == 0 or a[1] == 1) else 0
    f_sub = lambda a: 1 if (a[0] == 1 and a[1] == 0) else 0
    f_xor3 = lambda a: 1 if xor_bool(xor_bool(a[0] == 1, a[1] == 1), a[2] == 1) else 0
    f_nxor3 = lambda a: 1 - f_xor3(a)
    f_maj = lambda a: 1 if popcount_tuple(a) >= 2 else 0
    f_dmaj = lambda a: 1 if (a[0] + a[1] + (1 - a[2])) >= 2 else 0
    f_or_and = lambda a: 1 if (a[0] == 1 or (a[1] == 1 and a[2] == 1)) else 0
    f_and_or = lambda a: 1 if (a[0] == 1 and (a[1] == 1 or a[2] == 1)) else 0
    f_or_sub = lambda a: 1 if (a[0] == 1 or (a[1] == 1 and a[2] == 0)) else 0
    f_and_imp = lambda a: 1 if (a[0] == 1 and (a[1] == 0 or a[2] == 1)) else 0
    f_th23 = lambda a: 1 if popcount_tuple(a) >= 2 else 0
    f_dth23 = lambda a: 0 if (3 - popcount_tuple(a)) >= 2 else 1
    f_0 = lambda a: 0
    f_1 = lambda a: 1
    f_id = lambda a: a[0]

    expected = [
        ("BF", [(f_nand, 2)], "BF"),
        ("R0", [(f_and, 2), (f_xor, 2)], "BF"),
        ("R1", [(f_or, 2), (f_imp, 2)], "BF"),
        ("R2", [(f_and_imp, 3)], "BF"),
        ("D", [(f_dmaj, 3)], "BF"),
        ("D1", [(f_nxor3, 3)], "L"),
        ("D2", [(f_maj, 3)], "M"),
        ("M", [(f_and, 2), (f_or, 2), (f_0, 1), (f_1, 1)], "M"),
        ("M2", [(f_and, 2), (f_or, 2)], "M"),
        ("S0", [(f_imp, 2)], "BF"),
        ("S02", [(f_or_sub, 3)], "BF"),
        ("S01", [(f_or_and, 3), (f_1, 1)], "M"),
        ("S00", [(f_or_and, 3)], "M"),
        ("S1", [(f_sub, 2)], "BF"),
        ("S12", [(f_and_imp, 3)], "BF"),
        ("S11", [(f_and_or, 3), (f_0, 1)], "M"),
        ("S10", [(f_and_or, 3)], "M"),
        ("S0^2", [(f_or_and, 3), (f_th23, 3)], "M"),
        ("S1^2", [(f_and_or, 3), (f_dth23, 3)], "M"),
        ("L", [(f_xor, 2), (f_1, 1)], "L"),
        ("L0", [(f_xor, 2)], "L"),
        ("L1", [(f_eq, 2)], "L"),
        ("L2", [(f_xor3, 3)], "L"),
        ("L3", [(f_nxor3, 3)], "L"),
        ("V", [(f_or, 2), (f_0, 1), (f_1, 1)], "V"),
        ("V2", [(f_or, 2)], "V"),
        ("E", [(f_and, 2), (f_0, 1), (f_1, 1)], "E"),
        ("E2", [(f_and, 2)], "E"),
        ("N", [(f_not, 1), (f_0, 1)], "N"),
        ("N2", [(f_not, 1)], "N"),
        ("I", [(f_id, 1), (f_0, 1), (f_1, 1)], "I"),
        ("I2", [(f_id, 1)], "I"),
    ]
    for name, gens, want in expected:
        got = classify_clone(gens)
        assert got == want, (name, got, want)

    # Check read-once realizations of generators with constants {0, 1}
    for x in (0, 1):
        for y in (0, 1):
            assert f_xor3((x, y, 0)) == f_xor((x, y))
            assert f_nxor3((x, y, 1)) == f_xor((x, y))
            assert f_eq((f_eq((x, y)), 0)) == f_xor((x, y))
            assert f_maj((x, y, 0)) == f_and((x, y))
            assert f_maj((x, y, 1)) == f_or((x, y))
            assert f_or_and((0, x, y)) == f_and((x, y))
            assert f_or_and((x, y, 1)) == f_or((x, y))
            assert f_and_or((1, x, y)) == f_or((x, y))
            assert f_and_or((x, y, 0)) == f_and((x, y))
            # S02: x | (y & ~z)
            assert f_or_sub((0, 1, x)) == f_not((x,))
            assert f_or_sub((x, y, 0)) == f_or((x, y))
            assert f_or_sub((0, x, f_or_sub((0, 1, y)))) == f_and((x, y))
            # S12: x & (y -> z)
            assert f_and_imp((1, x, 0)) == f_not((x,))
            assert f_and_imp((x, 1, y)) == f_and((x, y))
            assert f_and_imp((1, f_and_imp((1, x, 0)), y)) == f_or((x, y))
            # D: dmaj(x, y, z) = maj(x, y, ~z)
            assert f_dmaj((0, 1, x)) == f_not((x,))
            assert f_dmaj((x, y, 1)) == f_and((x, y))
            assert f_dmaj((x, y, 0)) == f_or((x, y))
    return len(expected)


# ---------------------------------------------------------------------------
# Exact CTL semantics using Python frozensets (zero bitwise ops)
# ---------------------------------------------------------------------------

def make_ops(n, adj):
    all_w = frozenset(range(n))

    def EX(S):
        out = set()
        for u in range(n):
            for v in adj[u]:
                if v in S:
                    out.add(u)
                    break
        return frozenset(out)

    def AX(S):
        out = set()
        for u in range(n):
            if all(v in S for v in adj[u]):
                out.add(u)
        return frozenset(out)

    def EF(S):
        X = frozenset(S)
        while True:
            NX = X.union(EX(X))
            if NX == X:
                return X
            X = NX

    def AG(S):
        X = frozenset(S)
        while True:
            NX = X.intersection(AX(X))
            if NX == X:
                return X
            X = NX

    def AF(S):
        X = frozenset(S)
        while True:
            NX = X.union(AX(X))
            if NX == X:
                return X
            X = NX

    def EG(S):
        X = frozenset(S)
        while True:
            NX = X.intersection(EX(X))
            if NX == X:
                return X
            X = NX

    def EU(A, B):
        X = frozenset(B)
        while True:
            NX = X.union(A.intersection(EX(X)))
            if NX == X:
                return X
            X = NX

    def ER(A, B):
        X = all_w
        while True:
            NX = B.intersection(A.union(EX(X)))
            if NX == X:
                return X
            X = NX

    def AU(A, B):
        X = frozenset()
        while True:
            NX = B.union(A.intersection(AX(X)))
            if NX == X:
                return X
            X = NX

    def reach_from(u):
        vis = {u}
        q = [u]
        i = 0
        while i < len(q):
            x = q[i]
            i += 1
            for y in adj[x]:
                if y not in vis:
                    vis.add(y)
                    q.append(y)
        return frozenset(vis)

    def cyc_set(allowed):
        cyc = set()
        for v in allowed:
            vis = set()
            q = [y for y in adj[v] if y in allowed]
            for y in q:
                vis.add(y)
            i = 0
            while i < len(q):
                x = q[i]
                i += 1
                for y in adj[x]:
                    if y in allowed and y not in vis:
                        vis.add(y)
                        q.append(y)
            if v in vis:
                cyc.add(v)
        return frozenset(cyc)

    def sink_nodes():
        r = [reach_from(u) for u in range(n)]
        s = set()
        for u in range(n):
            if all(u in r[v] for v in r[u]):
                s.add(u)
        return frozenset(s)

    return {
        "all": all_w,
        "EX": EX,
        "AX": AX,
        "EF": EF,
        "AG": AG,
        "AF": AF,
        "EG": EG,
        "EU": EU,
        "ER": ER,
        "AU": AU,
        "reach": reach_from,
        "cyc": cyc_set,
        "sinks": sink_nodes,
    }


def make_diverse_models():
    rng = SmallRNG(1234)
    models = []
    # All 2-state total Kripke structures (3 * 3 = 9)
    opts2 = [(0,), (1,), (0, 1)]
    for a0 in opts2:
        for a1 in opts2:
            models.append((2, (a0, a1)))
    # Fixed structural multi-SCC / DAG / cycle / mixed graphs
    models.append((4, ((1, 2), (2,), (1, 3), (3,))))
    models.append((5, ((1, 2), (0, 3), (4,), (3,), (4,))))
    models.append((5, ((1,), (2,), (0, 3), (4,), (3,))))
    models.append((6, ((1, 2), (3,), (3, 4), (1, 5), (5,), (4,))))
    models.append((6, ((1, 2), (2, 3), (4,), (4,), (5,), (4,))))
    # 70 deterministic pseudo-random total graphs (4..6 states)
    for idx in range(70):
        n = 4 + rng.pick(3)
        kind = rng.pick(3)
        adj = []
        for u in range(n):
            row = []
            if kind == 0:
                for v in range(n):
                    if rng.pick(10) < 4:
                        row.append(v)
            elif kind == 1:
                for v in range(u + 1, n):
                    if rng.pick(10) < 5:
                        row.append(v)
                if not row:
                    row.append(u)
            else:
                cut = 1 + rng.pick(n - 1)
                for v in range(n):
                    if u < cut:
                        if rng.pick(10) < (6 if v < cut else 2):
                            row.append(v)
                    else:
                        if v >= cut and rng.pick(10) < 6:
                            row.append(v)
            if not row:
                row.append(rng.pick(n))
            adj.append(tuple(row))
        models.append((n, tuple(adj)))
    return models


# ---------------------------------------------------------------------------
# CHECK 2: Exact 25-element monoid of {F=EF, G=AG, f=AF, g=EG}
# ---------------------------------------------------------------------------

MONOID_RULES = [
    ("FF", "F"), ("Ff", "F"), ("GG", "G"), ("Gg", "G"),
    ("fF", "F"), ("ff", "f"), ("gG", "G"), ("gg", "g"),
    ("FgF", "gF"), ("GfG", "fG"),
    ("fGF", "GF"), ("fGf", "Gf"), ("fgF", "gF"), ("fgf", "gf"),
    ("gFG", "FG"), ("gFg", "Fg"), ("gfG", "fG"), ("gfg", "fg"),
    ("FGFG", "FG"), ("GFGF", "GF"),
]


def norm_m25(w):
    changed = True
    while changed:
        changed = False
        for lhs, rhs in MONOID_RULES:
            pos = w.find(lhs)
            if pos >= 0:
                w = w[:pos] + rhs + w[pos + len(lhs):]
                changed = True
                break
    return w


def check_monoid_25(models):
    # 1. Every rule strictly decreases length
    for lhs, rhs in MONOID_RULES:
        assert len(rhs) < len(lhs), (lhs, rhs)

    # 2. Local confluence: all critical pairs joinable
    cp_count = 0
    for l1, r1 in MONOID_RULES:
        for l2, r2 in MONOID_RULES:
            for i in range(len(l1)):
                if l1[i:].startswith(l2) and (l1 != l2 or i != 0):
                    cp_count += 1
                    w = l1[:i] + r2 + l1[i + len(l2):]
                    assert norm_m25(r1) == norm_m25(w), (l1, l2, w)
            lim = len(l1) if len(l1) < len(l2) else len(l2)
            for k in range(1, lim):
                if l1.endswith(l2[:k]):
                    cp_count += 1
                    w1 = r1 + l2[k:]
                    w2 = l1[:len(l1) - k] + r2
                    assert norm_m25(w1) == norm_m25(w2), (l1, l2, w1, w2)

    # 3. Closure yields exact 25 normal forms, max length 5
    irred = {""}
    q = [""]
    qi = 0
    while qi < len(q):
        w = q[qi]
        qi += 1
        for a in "FGfg":
            nw1 = norm_m25(a + w)
            if nw1 not in irred:
                irred.add(nw1)
                q.append(nw1)
            nw2 = norm_m25(w + a)
            if nw2 not in irred:
                irred.add(nw2)
                q.append(nw2)
    assert len(irred) == 25, len(irred)
    assert max(len(w) for w in irred) == 5

    # 4. Semantic check of all 20 rules AND pairwise distinctness of all 25 words
    op_map = {"F": "EF", "G": "AG", "f": "AF", "g": "EG"}
    rng = SmallRNG(2026)

    # Build deterministic (ops, S) suite
    suite = []
    for n, adj in models:
        ops = make_ops(n, adj)
        if n <= 3:
            Ss = all_subsets_list(list(range(n)))
        else:
            Ss = [frozenset(), ops["all"]]
            for _ in range(4):
                s = frozenset(u for u in range(n) if rng.pick(2) == 1)
                Ss.append(s)
        suite.append((ops, Ss))

    def apply_word(ops, S, w):
        cur = S
        i = len(w) - 1
        while i >= 0:
            cur = ops[op_map[w[i]]](cur)
            i -= 1
        return cur

    # Check all 20 rules semantically
    for lhs, rhs in MONOID_RULES:
        for ops, Ss in suite:
            for S in Ss:
                assert apply_word(ops, S, lhs) == apply_word(ops, S, rhs), (lhs, rhs)

    # Check all 25 normal forms are pairwise distinct
    sigs = set()
    for w in irred:
        sig = []
        for ops, Ss in suite:
            for S in Ss:
                sig.append(apply_word(ops, S, w))
        sigs.add(tuple(sig))
    assert len(sigs) == 25, len(sigs)
    return cp_count, len(irred), len(sigs)


# ---------------------------------------------------------------------------
# CHECK 3: Full 7,168-pair table, counts, monotonicity, duality
# ---------------------------------------------------------------------------

OPS = ("EX", "AX", "EF", "AF", "EG", "AG", "EU", "AU", "ER", "AR")
DUAL_OP = {
    "EX": "AX", "AX": "EX",
    "EF": "AG", "AG": "EF",
    "EG": "AF", "AF": "EG",
    "EU": "AR", "AR": "EU",
    "ER": "AU", "AU": "ER",
}
DUAL_CLONE = {"I": "I", "N": "N", "E": "V", "V": "E", "L": "L", "M": "M", "BF": "BF"}
ORDER = {"NC1": 1, "AC0": 1, "AC0[2]": 1, "NL": 2, "LOGCFL": 3, "OPEN(AC1-h,in-P)": 4, "P": 5}

E_P_TRIGGERS = (
    frozenset({"EU"}), frozenset({"AR"}), frozenset({"AU"}),
    frozenset({"EX", "AX"}), frozenset({"ER", "AX"}), frozenset({"EF", "AX"}),
    frozenset({"EG", "EX"}), frozenset({"ER", "EX"}), frozenset({"AG", "EX"}),
    frozenset({"AF", "EX"}), frozenset({"AF", "ER"}), frozenset({"AF", "EF"}),
    frozenset({"AF", "EG"}), frozenset({"EG", "AX"}),
)
I_P_TRIGGERS = (
    frozenset({"EU"}), frozenset({"AR"}),
    frozenset({"EX", "AX"}), frozenset({"EF", "AX"}), frozenset({"AG", "EX"}),
    frozenset({"AF", "EX"}), frozenset({"EG", "AX"}),
    frozenset({"AF", "ER"}), frozenset({"EG", "AU"}), frozenset({"AU", "ER"}),
    frozenset({"ER", "EX"}), frozenset({"AU", "AX"}),
    frozenset({"ER", "AX"}), frozenset({"AU", "EX"}),
)


def dual_set(T):
    return frozenset(DUAL_OP[o] for o in T)


def classify_pair(T, C):
    if not T:
        if C in ("BF", "M"):
            return "NC1"
        if C in ("L", "N"):
            return "AC0[2]"
        return "AC0"
    if C == "BF":
        return "P"
    if C == "M":
        if T.issubset({"EX", "EF"}) or T.issubset({"AX", "AG"}):
            return "LOGCFL"
        return "P"
    if C == "L":
        if T.issubset({"EF", "AG"}):
            return "OPEN(AC1-h,in-P)"
        return "P"
    if C == "N":
        if T.issubset({"EF", "AG", "EG", "AF"}):
            return "NL"
        return "P"
    if C == "V":
        return classify_pair(dual_set(T), "E")
    if C == "E":
        if any(p.issubset(T) for p in E_P_TRIGGERS):
            return "P"
        if (
            T.issubset({"AG", "EG"})
            or T.issubset({"AG", "AX"})
            or T.issubset({"AF", "AG", "AX"})
        ):
            return "NL"
        if T.issubset({"EX", "EF"}) or T.issubset({"AG", "ER", "EG", "EF"}):
            return "LOGCFL"
        raise AssertionError(("unclassified E", T))
    if C == "I":
        if any(p.issubset(T) for p in I_P_TRIGGERS):
            return "P"
        if T.issubset({"ER", "EF", "AG", "EG"}) and "ER" in T:
            return "LOGCFL"
        if T.issubset({"AU", "AG", "EF", "AF"}) and "AU" in T:
            return "LOGCFL"
        if (
            T.issubset({"EF", "AG", "EG", "AF"})
            or T.issubset({"EX", "EF", "EG"})
            or T.issubset({"AX", "AG", "AF"})
        ):
            return "NL"
        raise AssertionError(("unclassified I", T))
    raise AssertionError(C)


def check_full_table():
    clones = ("I", "N", "E", "V", "L", "M", "BF")
    all_T = all_subsets_list(OPS)
    assert len(all_T) == 1024
    table = {}
    counts = {}
    for T in all_T:
        for C in clones:
            cls = classify_pair(T, C)
            table[(T, C)] = cls
            if T:
                key = (C, cls)
                counts[key] = counts.get(key, 0) + 1
    assert counts[("BF", "P")] == 1023
    assert counts[("M", "P")] == 1017 and counts[("M", "LOGCFL")] == 6
    assert counts[("L", "P")] == 1020 and counts[("L", "OPEN(AC1-h,in-P)")] == 3
    assert counts[("N", "P")] == 1008 and counts[("N", "NL")] == 15
    assert counts[("E", "P")] == 1000 and counts[("E", "LOGCFL")] == 14 and counts[("E", "NL")] == 9
    assert counts[("V", "P")] == 1000 and counts[("V", "LOGCFL")] == 14 and counts[("V", "NL")] == 9
    assert counts[("I", "P")] == 984 and counts[("I", "LOGCFL")] == 16 and counts[("I", "NL")] == 23

    total_p = sum(v for (c, k), v in counts.items() if k == "P")
    total_lc = sum(v for (c, k), v in counts.items() if k == "LOGCFL")
    total_nl = sum(v for (c, k), v in counts.items() if k == "NL")
    total_op = sum(v for (c, k), v in counts.items() if k == "OPEN(AC1-h,in-P)")
    assert total_p == 7052 and total_lc == 50 and total_nl == 56 and total_op == 3
    assert total_p + total_lc + total_nl + total_op == 7161

    # Duality across all 7,168 pairs
    for T in all_T:
        for C in clones:
            assert table[(T, C)] == table[(dual_set(T), DUAL_CLONE[C])], (T, C)

    # Monotonicity in B (clone lattice edges) and in T (single-operator addition)
    edges = (
        ("I", "N"), ("I", "E"), ("I", "V"), ("I", "L"),
        ("E", "M"), ("V", "M"), ("N", "BF"), ("L", "BF"), ("M", "BF"),
    )
    for T in all_T:
        if not T:
            continue
        for c1, c2 in edges:
            assert ORDER[table[(T, c1)]] <= ORDER[table[(T, c2)]], (T, c1, c2)
        for o in OPS:
            if o not in T:
                T2 = T.union({o})
                for C in clones:
                    assert ORDER[table[(T, C)]] <= ORDER[table[(T2, C)]], (T, T2, C)
    return len(table), total_p, total_lc, total_nl, total_op


# ---------------------------------------------------------------------------
# CHECK 4: NL and LOGCFL identities & full Phase-1/Phase-2 evaluators
# ---------------------------------------------------------------------------

def eval_ast(ops, f):
    k = f[0]
    if k == "0":
        return frozenset()
    if k == "1":
        return ops["all"]
    if k == "p":
        return f[1]
    if k == "&":
        return eval_ast(ops, f[1]).intersection(eval_ast(ops, f[2]))
    if k == "EF":
        return ops["EF"](eval_ast(ops, f[1]))
    if k == "EG":
        return ops["EG"](eval_ast(ops, f[1]))
    if k == "AG":
        return ops["AG"](eval_ast(ops, f[1]))
    if k == "ER":
        return ops["ER"](eval_ast(ops, f[1]), eval_ast(ops, f[2]))
    raise AssertionError(k)


def norm_ag(f):
    k = f[0]
    if k in ("0", "1", "p"):
        return f
    if k == "&":
        return ("&", norm_ag(f[1]), norm_ag(f[2]))
    if k in ("EF", "EG"):
        return (k, norm_ag(f[1]))
    if k == "ER":
        return ("ER", norm_ag(f[1]), norm_ag(f[2]))
    g = f[1]
    gk = g[0]
    if gk in ("0", "1"):
        return g
    if gk == "p":
        return f
    if gk == "&":
        return ("&", norm_ag(("AG", g[1])), norm_ag(("AG", g[2])))
    if gk == "AG":
        return norm_ag(g)
    if gk == "EG":
        return norm_ag(("AG", g[1]))
    if gk == "ER":
        return norm_ag(("AG", g[2]))
    if gk == "EF":
        return ("AG", ("EF", norm_ag(g[1])))
    raise AssertionError(gk)


def pull_fn(f):
    k = f[0]
    if k in ("0", "1", "p", "EF"):
        return ("1",)
    if k == "AG":
        return f
    if k == "&":
        return ("&", pull_fn(f[1]), pull_fn(f[2]))
    if k == "EG":
        return pull_fn(f[1])
    if k == "ER":
        return pull_fn(f[2])
    raise AssertionError(k)


def rest_fn(f):
    k = f[0]
    if k in ("0", "1", "p", "EF"):
        return f
    if k == "AG":
        return ("1",)
    if k == "&":
        return ("&", rest_fn(f[1]), rest_fn(f[2]))
    if k == "EG":
        return ("EG", rest_fn(f[1]))
    if k == "ER":
        return ("ER", f[1], rest_fn(f[2]))
    raise AssertionError(k)


def at0_fn(f):
    k = f[0]
    if k in ("0", "1", "p"):
        return f
    if k == "EF":
        return ("1",)
    if k == "&":
        return ("&", at0_fn(f[1]), at0_fn(f[2]))
    if k == "EG":
        return at0_fn(f[1])
    if k == "ER":
        return at0_fn(f[2])
    raise AssertionError(("AG leaked into at0", f))


def atS_fn(f):
    k = f[0]
    if k in ("0", "1", "p"):
        return f
    if k in ("EF", "AG"):
        return ("1",)
    if k == "&":
        return ("&", atS_fn(f[1]), atS_fn(f[2]))
    if k == "EG":
        return atS_fn(f[1])
    if k == "ER":
        return atS_fn(f[2])
    raise AssertionError(k)


def eval_phase1(ops, f):
    def c1(g):
        k = g[0]
        if k == "0":
            return frozenset()
        if k == "1":
            return ops["all"]
        if k == "p":
            return g[1]
        if k == "&":
            return c1(g[1]).intersection(c1(g[2]))
        if k == "EF":
            return ops["EF"](c1(g[1]))
        if k == "AG":
            if g[1][0] == "p":
                return ops["AG"](g[1][1])
            assert g[1][0] == "EF"
            return ops["AG"](ops["EF"](c1(g[1][1])))
        if k == "EG":
            P = c1(pull_fn(g[1]))
            R = rest_fn(g[1])
            A0 = c1(at0_fn(R))
            CR = cr(R)
            C = ops["cyc"](A0)
            return P.intersection(ops["EU"](A0, C.intersection(CR)))
        if k == "ER":
            P = c1(pull_fn(g[2]))
            R = rest_fn(g[2])
            A0 = c1(at0_fn(R))
            CA = c1(g[1])
            CR = cr(R)
            C = ops["cyc"](A0)
            tgt = C.intersection(CR).union(A0.intersection(CA).intersection(CR))
            return P.intersection(ops["EU"](A0, tgt))
        raise AssertionError(k)

    def cr(r):
        k = r[0]
        if k == "0":
            return frozenset()
        if k == "1":
            return ops["all"]
        if k == "p":
            return r[1]
        if k == "&":
            return cr(r[1]).intersection(cr(r[2]))
        if k == "EF":
            return ops["EF"](c1(r[1]))
        if k == "EG":
            R = r[1]
            A0 = c1(at0_fn(R))
            CR = cr(R)
            C = ops["cyc"](A0)
            return ops["EU"](A0, C.intersection(CR))
        if k == "ER":
            R = r[2]
            A0 = c1(at0_fn(R))
            CA = c1(r[1])
            CR = cr(R)
            C = ops["cyc"](A0)
            tgt = C.intersection(CR).union(A0.intersection(CA).intersection(CR))
            return ops["EU"](A0, tgt)
        raise AssertionError(k)

    return c1(f)


def eval_phase2_in_scc(ops, adj, s0, f):
    """Exact Phase-2 check_S(s0, u, f) restricted to the sink SCC containing s0."""
    S_nodes = ops["reach"](s0)

    def cS(g):
        k = g[0]
        if k == "0":
            return frozenset()
        if k == "1":
            return S_nodes
        if k == "p":
            return g[1].intersection(S_nodes)
        if k == "AG":
            gk = g[1][0]
            if gk == "p":
                return S_nodes if S_nodes.issubset(g[1][1]) else frozenset()
            assert gk == "EF"
            return S_nodes if len(cS(g[1][1])) > 0 else frozenset()
        if k == "&":
            return cS(g[1]).intersection(cS(g[2]))
        if k == "EF":
            return S_nodes if len(cS(g[1])) > 0 else frozenset()
        if k == "EG":
            AS = cS(atS_fn(g[1]))
            CR = cS(g[1])
            C = ops["cyc"](AS)
            return ops["EU"](AS, C.intersection(CR)).intersection(S_nodes)
        if k == "ER":
            AS = cS(atS_fn(g[2]))
            CA = cS(g[1])
            CR = cS(g[2])
            C = ops["cyc"](AS)
            tgt = C.intersection(CR).union(AS.intersection(CA).intersection(CR))
            return ops["EU"](AS, tgt).intersection(S_nodes)
        raise AssertionError(k)

    return cS(f)


def rand_set(n, rng):
    return frozenset(u for u in range(n) if rng.pick(2) == 1)


def rand_ast(n, rng, dep):
    if dep == 0 or rng.pick(10) < 3:
        t = rng.pick(3)
        if t == 0:
            return ("0",)
        if t == 1:
            return ("1",)
        return ("p", rand_set(n, rng))
    t = rng.pick(5)
    if t == 0:
        return ("&", rand_ast(n, rng, dep - 1), rand_ast(n, rng, dep - 1))
    if t == 1:
        return ("EF", rand_ast(n, rng, dep - 1))
    if t == 2:
        return ("EG", rand_ast(n, rng, dep - 1))
    if t == 3:
        return ("AG", rand_ast(n, rng, dep - 1))
    return ("ER", rand_ast(n, rng, dep - 1), rand_ast(n, rng, dep - 1))


def check_nl_and_logcfl(models):
    rng = SmallRNG(31415)
    nl_checks = 0
    lc_checks = 0
    for n, adj in models:
        ops = make_ops(n, adj)
        EX, AX, EF, AG, EG, EU = ops["EX"], ops["AX"], ops["EF"], ops["AG"], ops["EG"], ops["EU"]
        # 1. {AG, EG, &} and {AG, AX, &} identities
        for _ in range(3):
            A = rand_set(n, rng)
            B = rand_set(n, rng)
            assert AG(A.intersection(B)) == AG(A).intersection(AG(B))
            assert AG(EG(A)) == AG(A)
            assert EG(A.intersection(EG(B))) == EG(A.intersection(B))
            assert EG(A.intersection(AG(B))) == EG(A).intersection(AG(B))
            assert AX(A.intersection(B)) == AX(A).intersection(AX(B))
            cur_l = A
            cur_r = AG(A)
            for _k in range(4):
                assert AG(cur_l) == cur_r
                cur_l = AX(cur_l)
                cur_r = AX(cur_r)
            # 2. {EG, EF, EX, |} 6-case characterization
            S = rand_set(n, rng)
            b = rand_set(n, rng)
            m = rng.pick(3)
            Bset = EG(b)
            for _i in range(m):
                Bset = EX(Bset)
            Ga = EF(rand_set(n, rng))
            eta = rand_set(n, rng)
            d = rng.pick(3)
            Esurv = EG(eta)
            for _i in range(d):
                Esurv = EX(Esurv)
            Ge = EF(Esurv)
            C = ops["cyc"](ops["all"])
            lhs = EG(S.union(Bset).union(Ga).union(Ge))
            rhs = (
                EG(S)
                .union(EU(S, Bset))
                .union(Ge)
                .union(EF(Ga.intersection(C)))
                .union(EF(Ga.intersection(EX(EG(S)))))
                .union(EF(Ga.intersection(EX(EU(S, Bset)))))
            )
            assert lhs == rhs
            # 3. {EF, EX} commutativity & collapse
            assert EF(EX(A)) == EX(EF(A))
            assert EF(EX(EF(A))) == EF(EX(A))
            nl_checks += 1
        # 4. {AG, ER, EG, EF, &, 0, 1} full norm/pull/rest/at0/Phase-1/Phase-2
        sinks = ops["sinks"]()
        for _ in range(3):
            f = rand_ast(n, rng, 3)
            fn = norm_ag(f)
            exact = eval_ast(ops, f)
            assert exact == eval_ast(ops, fn)
            assert exact == eval_ast(ops, pull_fn(fn)).intersection(eval_ast(ops, rest_fn(fn)))
            assert exact == eval_phase1(ops, fn)
            for s0 in sinks:
                S_nodes = ops["reach"](s0)
                assert exact.intersection(S_nodes) == eval_phase2_in_scc(ops, adj, s0, fn)
            lc_checks += 1
    # Explicit tricky nested case: AG EF on LEFT of ER inside AG EF, and inside EF!
    n, adj = models[12]
    ops = make_ops(n, adj)
    p = frozenset({0, 2})
    q = frozenset({1, 2, 3})
    r = frozenset({3, 4})
    tricky = (
        "ER",
        ("&", ("p", p), ("AG", ("EF", ("ER", ("AG", ("EF", ("p", r))), ("p", q))))),
        ("&", ("p", q), ("AG", ("EF", ("p", r)))),
    )
    fn = norm_ag(tricky)
    assert eval_ast(ops, tricky) == eval_phase1(ops, fn)
    for s0 in ops["sinks"]():
        assert eval_ast(ops, tricky).intersection(ops["reach"](s0)) == eval_phase2_in_scc(ops, adj, s0, fn)
    return nl_checks, lc_checks + 1


# ---------------------------------------------------------------------------
# CHECK 5: All P-hardness monotone-circuit gadgets
# ---------------------------------------------------------------------------

def build_mcvp(rng, n_inp, depth):
    """Build layered monotone circuit: L_0 inputs, L_1..L_d each AND and OR gates."""
    layers = [[(i, rng.pick(2)) for i in range(n_inp)]]
    nid = n_inp
    for _k in range(1, depth + 1):
        prev = layers[-1]
        m = 2 + rng.pick(3)
        cur = []
        for gi in range(m):
            a = prev[rng.pick(len(prev))]
            b = prev[rng.pick(len(prev))]
            kind = "AND" if is_even(gi) else "OR"
            val = (1 if (a[1] == 1 and b[1] == 1) else 0) if kind == "AND" else (1 if (a[1] == 1 or b[1] == 1) else 0)
            cur.append((nid, val, kind, a[0], b[0]))
            nid += 1
        layers.append(cur)
    return layers, nid


def check_p_hardness_gadgets():
    rng = SmallRNG(4242)
    trials = 15
    for _ in range(trials):
        n_inp = 2 + rng.pick(3)
        depth = 1 + rng.pick(4)
        layers, _ = build_mcvp(rng, n_inp, depth)

        # (A) {EX, AX, I_2} and {EF, AX, I_2} / {AG, EX, I_2}
        # Build explicit AND-then-OR sublayers per level k=1..depth
        adj_fa = [[0]]  # 0 = d_0
        val_fa = {}
        p_fa = set()
        prev_ids = []
        prev_vals = {}
        for i, v in layers[0]:
            nid = len(adj_fa)
            adj_fa.append([0])
            val_fa[nid] = v
            prev_ids.append(nid)
            prev_vals[nid] = v
            if v == 1:
                p_fa.add(nid)
        sub_layers = [(0, list(prev_ids))]
        for k in range(1, depth + 1):
            and_ids = []
            and_vals = {}
            for _j in range(3):
                a = prev_ids[rng.pick(len(prev_ids))]
                b = prev_ids[rng.pick(len(prev_ids))]
                y = len(adj_fa)
                adj_fa.append([a, b])
                v = 1 if (prev_vals[a] == 1 and prev_vals[b] == 1) else 0
                val_fa[y] = v
                and_ids.append(y)
                and_vals[y] = v
            or_ids = []
            or_vals = {}
            for _j in range(3):
                a = and_ids[rng.pick(len(and_ids))]
                b = and_ids[rng.pick(len(and_ids))]
                w = len(adj_fa)
                adj_fa.append([a, b, 0])
                v = 1 if (and_vals[a] == 1 or and_vals[b] == 1) else 0
                val_fa[w] = v
                or_ids.append(w)
                or_vals[w] = v
            sub_layers.append((k, and_ids + or_ids))
            prev_ids = or_ids
            prev_vals = or_vals
        ops_fa = make_ops(len(adj_fa), adj_fa)
        W = ops_fa["EF"](frozenset(p_fa))
        Wd = ops_fa["AG"](ops_fa["all"].difference(p_fa))
        for k, ids in sub_layers:
            if k > 0:
                W = ops_fa["EF"](ops_fa["AX"](W))
                Wd = ops_fa["AG"](ops_fa["EX"](Wd))
            assert Wd == ops_fa["all"].difference(W)
            for u in ids:
                assert (1 if u in W else 0) == val_fa[u]

        # (B) {AF, EX, I_2} (and dual {EG, AX, I_2})
        adj_ax = [[0]]
        p_ax = set()
        val_ax = {}
        prev = []
        for i, v in layers[0]:
            nid = len(adj_ax)
            adj_ax.append([0])
            val_ax[nid] = v
            prev.append(nid)
            if v == 1:
                p_ax.add(nid)
        gl_ax = [list(prev)]
        for k in range(1, depth + 1):
            cur = []
            for g in layers[k]:
                _, val, kind, ai, bi = g
                a = prev[ai - layers[k - 1][0][0]]
                b = prev[bi - layers[k - 1][0][0]]
                if kind == "AND":
                    u = len(adj_ax)
                    adj_ax.append([])
                    u1 = len(adj_ax)
                    adj_ax.append([a, 0])
                    u2 = len(adj_ax)
                    adj_ax.append([b, 0])
                    adj_ax[u] = [u1, u2]
                    val_ax[u] = val
                    cur.append(u)
                else:
                    w = len(adj_ax)
                    adj_ax.append([a, b, 0])
                    val_ax[w] = val
                    cur.append(w)
            gl_ax.append(cur)
            prev = cur
        ops_ax = make_ops(len(adj_ax), adj_ax)
        phi_ax = frozenset(p_ax)
        psi_gx = ops_ax["all"].difference(p_ax)
        for k in range(1, depth + 1):
            phi_ax = ops_ax["AF"](ops_ax["EX"](phi_ax))
            psi_gx = ops_ax["EG"](ops_ax["AX"](psi_gx))
            assert psi_gx == ops_ax["all"].difference(phi_ax)
            for u in gl_ax[k]:
                assert (1 if u in phi_ax else 0) == val_ax[u]

        # (C) {AF, ER, I_2}, {EG, AU, I_2}, {AU, ER, I_2}, {AF, EF, E_2}
        #     {AF, ER}: phi_k = AF(phi_{k-1} ER a_k)
        adj_ar = [[0]]
        p_ar = set()
        val_ar = {}
        or_at = [set()]
        prev = []
        for i, v in layers[0]:
            nid = len(adj_ar)
            adj_ar.append([0])
            val_ar[nid] = v
            prev.append(nid)
            if v == 1:
                p_ar.add(nid)
        gl_ar = [list(prev)]
        for k in range(1, depth + 1):
            cur = []
            ok = set()
            for g in layers[k]:
                _, val, kind, ai, bi = g
                a = prev[ai - layers[k - 1][0][0]]
                b = prev[bi - layers[k - 1][0][0]]
                nid = len(adj_ar)
                adj_ar.append([a, b])
                val_ar[nid] = val
                cur.append(nid)
                if kind == "OR":
                    ok.add(nid)
            gl_ar.append(cur)
            or_at.append(ok)
            prev = cur
        ops_ar = make_ops(len(adj_ar), adj_ar)
        phi_ar = frozenset(p_ar)
        for k in range(1, depth + 1):
            ak = frozenset(or_at[k].union(gl_ar[k - 1]))
            phi_ar = ops_ar["AF"](ops_ar["ER"](phi_ar, ak))
            for u in gl_ar[k]:
                assert (1 if u in phi_ar else 0) == val_ar[u]

        # (D) {AF, EG, E_2} via dual {EG, AF, V_2}: phi_k = AF(EG(a_k | phi_{k-1}))
        adj_ag = []
        p_ag = set()
        val_ag = {}
        or_ag = [set()]
        prev = []
        for i, v in layers[0]:
            nid = len(adj_ag)
            adj_ag.append([nid])
            val_ag[nid] = v
            prev.append(nid)
            if v == 1:
                p_ag.add(nid)
        gl_ag = [list(prev)]
        for k in range(1, depth + 1):
            cur = []
            ok = set()
            for g in layers[k]:
                _, val, kind, ai, bi = g
                a = prev[ai - layers[k - 1][0][0]]
                b = prev[bi - layers[k - 1][0][0]]
                nid = len(adj_ag)
                adj_ag.append([a, b])
                val_ag[nid] = val
                cur.append(nid)
                if kind == "OR":
                    ok.add(nid)
            gl_ag.append(cur)
            or_ag.append(ok)
            prev = cur
        ops_ag = make_ops(len(adj_ag), adj_ag)
        phi_ag = frozenset(p_ag)
        for k in range(1, depth + 1):
            phi_ag = ops_ag["AF"](ops_ag["EG"](phi_ag.union(or_ag[k])))
            for u in gl_ag[k]:
                assert (1 if u in phi_ag else 0) == val_ag[u]

        # (E) {ER, EX, I_2} (and dual {AU, AX, I_2}) with 2 atoms q_0, q_1 + false atom z
        adj_rx = [[0]]
        p_rx = set()
        val_rx = {}
        q_rx = {0: set(), 1: set()}
        prev = []
        for i, v in layers[0]:
            nid = len(adj_rx)
            adj_rx.append([0])
            val_rx[nid] = v
            prev.append(nid)
            q_rx[0].add(nid)
            if v == 1:
                p_rx.add(nid)
        gl_rx = [list(prev)]
        for k in range(1, depth + 1):
            cur = []
            par = mod2(k)
            for g in layers[k]:
                _, val, kind, ai, bi = g
                a = prev[ai - layers[k - 1][0][0]]
                b = prev[bi - layers[k - 1][0][0]]
                g1 = len(adj_rx)
                adj_rx.append([])
                g2 = len(adj_rx)
                adj_rx.append([])
                if kind == "AND":
                    adj_rx[g1] = [g2, a]
                    adj_rx[g2] = [g1, b]
                else:
                    adj_rx[g1] = [g2, a, b]
                    adj_rx[g2] = [g1, a, b]
                val_rx[g1] = val
                q_rx[par].add(g1)
                cur.append(g1)
            gl_rx.append(cur)
            prev = cur
        ops_rx = make_ops(len(adj_rx), adj_rx)
        empty = frozenset()
        psi_rx = frozenset(p_rx)
        for k in range(1, depth + 1):
            qk = frozenset(q_rx[mod2(k - 1)])
            psi_rx = ops_rx["ER"](empty, ops_rx["EX"](ops_rx["ER"](psi_rx, qk)))
            for u in gl_rx[k]:
                assert (1 if u in psi_rx else 0) == val_rx[u]

        # (F) {EG, EX, E_2}: phi_k = EG(q_{k mod 2} & EX(q_{1 - k mod 2} & phi_{k-1}))
        adj_gx = []
        p_gx = set()
        val_gx = {}
        qg = {0: set(), 1: set()}
        prev = []
        for i, v in layers[0]:
            nid = len(adj_gx)
            adj_gx.append([nid])
            val_gx[nid] = v
            prev.append(nid)
            qg[0].add(nid)
            if v == 1:
                p_gx.add(nid)
        gl_gx = [list(prev)]
        for k in range(1, depth + 1):
            cur = []
            par = mod2(k)
            for g in layers[k]:
                _, val, kind, ai, bi = g
                a = prev[ai - layers[k - 1][0][0]]
                b = prev[bi - layers[k - 1][0][0]]
                if kind == "AND":
                    u1 = len(adj_gx)
                    adj_gx.append([])
                    u2 = len(adj_gx)
                    adj_gx.append([])
                    adj_gx[u1] = [u2, a]
                    adj_gx[u2] = [u1, b]
                    qg[par].add(u1)
                    qg[par].add(u2)
                    val_gx[u1] = val
                    cur.append(u1)
                else:
                    w = len(adj_gx)
                    adj_gx.append([w, a, b])
                    qg[par].add(w)
                    val_gx[w] = val
                    cur.append(w)
            gl_gx.append(cur)
            prev = cur
        ops_gx = make_ops(len(adj_gx), adj_gx)
        phi_gx = frozenset(p_gx)
        for k in range(1, depth + 1):
            qc = frozenset(qg[mod2(k)])
            qnc = frozenset(qg[1 - mod2(k)])
            phi_gx = ops_gx["EG"](qc.intersection(ops_gx["EX"](qnc.intersection(phi_gx))))
            for u in gl_gx[k]:
                assert (1 if u in phi_gx else 0) == val_gx[u]

        # (G) {AF, EF, E_2}: phi_k = AF(a_k & EF(q_{k-1} & phi_{k-1}))
        # Reuse adj_ax graph (exact same topology!) with a_k = {u1, u2, w} and q_{k-1} = gl_ax[k-1]
        a_ef = {}
        for k in range(1, depth + 1):
            ak = set()
            for u in gl_ax[k]:
                if len(adj_ax[u]) == 2:
                    ak.add(adj_ax[u][0])
                    ak.add(adj_ax[u][1])
                else:
                    ak.add(u)
            a_ef[k] = frozenset(ak)
        phi_afef = frozenset(p_ax)
        for k in range(1, depth + 1):
            qk = frozenset(gl_ax[k - 1])
            phi_afef = ops_ax["AF"](a_ef[k].intersection(ops_ax["EF"](qk.intersection(phi_afef))))
            for u in gl_ax[k]:
                assert (1 if u in phi_afef else 0) == val_ax[u]

    # (H) Explicit {EX, AX, I_2} alternating check on layered alternating graph
    adj_ea = [[0], [1], [1, 0], [0], [2, 3], [2]]
    # layer 0: 0(false), 1(true)
    # layer 1 (EX): 2(true: reaches 1), 3(false: only reaches 0)
    # layer 2 (AX): 4(false: reaches 3), 5(true: only reaches 2)
    ops_ea = make_ops(6, adj_ea)
    p_ea = frozenset({1})
    f1 = ops_ea["EX"](p_ea)
    f2 = ops_ea["AX"](f1)
    assert 2 in f1 and 3 not in f1 and 4 not in f2 and 5 in f2
    return trials


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes) + " floats=0")

    n_clones = check_posts_lattice()
    print("CHECK_1_POSTS_LATTICE=PASS clones=" + str(n_clones))

    models = make_diverse_models()
    cp_cnt, m_sz, sig_sz = check_monoid_25(models)
    print("CHECK_2_MONOID_25=PASS critical_pairs=" + str(cp_cnt) + " size=" + str(m_sz) + " distinct_sigs=" + str(sig_sz))

    tbl_sz, tp, tlc, tnl, top = check_full_table()
    print(
        "CHECK_3_FULL_TABLE=PASS total=" + str(tbl_sz)
        + " P=" + str(tp) + " LOGCFL=" + str(tlc)
        + " NL=" + str(tnl) + " OPEN_L=" + str(top)
    )

    nl_c, lc_c = check_nl_and_logcfl(models)
    print("CHECK_4_NL_LOGCFL_ALGS=PASS nl_checks=" + str(nl_c) + " logcfl_checks=" + str(lc_c))

    gt = check_p_hardness_gadgets()
    print("CHECK_5_P_HARDNESS_GADGETS=PASS trials=" + str(gt) + " families=8")

    print("ALL_CHECKS_PASSED")
    print("PASS")


if __name__ == "__main__":
    main()
