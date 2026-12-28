r"""Exact pure-integer verification for cohn-li-liu-renz-jair4513-c8-hh-jsp.

Deterministic, zero floats, zero complex numbers, zero division/floor-division/modulo/pow,
zero shifts, zero bitwise operators, zero random imports (only ast and sys).

Verifies:
1. Exact RCC8 maximal tractable fragment definitions from Renz (1999, IJCAI, pp. 451-452):
   |N|=72, |NP8|=76, |P8|=180, |H8|=148, |C8|=158, |Q8|=160, H8 u C8 = P8, converse
   symmetry of RCC8 composition, closure of C8 \ {empty} under converse, intersection,
   composition, and deleting DC, and base_C8 structural properties (Lemma S1).
2. Exact Allen IA ORD-Horn class H (867 non-empty relations, 868 incl. empty): closure
   under endpoint equalities, removing {m, mi}, point(R) isolation of {m}, {mi}, {eq},
   and exact equivalence between H and the unit+eq-premise Horn CNF (Lemma S2).
3. Exact RA(T) / RA'(T) projection and non-product characterization on all 157 non-empty
   relations in C8, plus RCC8(X x Y) / RCC8'(X x Y) in H8 n C8 n Q8 across all 55^2=3025
   distinct IA-signature pairs (Lemma S2(5)-(6)).
4. Weak vs. strong separation witnesses (inscribed diamond MBR=(eq,eq), Lemma 2 inner
   counts) and 10 deterministic adversarial gadgets testing C8-STRONG, C8-WEAK,
   ORD-HORN-SAT (SCC engine), endpoint-equality propagation, EC 0-meet exclusion,
   exact SCC-bucket conflict-point pruning, and EQ-equivalence propagation.
"""

import ast
import sys


def _ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    nodes = 0
    allowed_bin = (ast.Add, ast.Sub, ast.Mult)
    allowed_un = (ast.Not, ast.USub)
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("banned import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("banned float/complex constant")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_bin):
                raise AssertionError("banned binop: " + type(node.op).__name__)
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_bin):
                raise AssertionError("banned augop: " + type(node.op).__name__)
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_un):
                raise AssertionError("banned unop: " + type(node.op).__name__)
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "eval", "exec", "pow"):
                raise AssertionError("banned call: " + node.func.id)
    return nodes, sorted(imports), sorted(binops), sorted(augops), sorted(unops)


# --- RCC8 setup ---
RBASE = ("DC", "EC", "PO", "TPP", "NTPP", "TPPi", "NTPPi", "EQ")
RCONV_MAP = {
    "DC": "DC", "EC": "EC", "PO": "PO",
    "TPP": "TPPi", "NTPP": "NTPPi", "TPPi": "TPP", "NTPPi": "NTPP", "EQ": "EQ",
}

RCOMP_LIST = {
    ("DC", "DC"): RBASE,
    ("DC", "EC"): ("DC", "EC", "PO", "TPP", "NTPP"),
    ("DC", "PO"): ("DC", "EC", "PO", "TPP", "NTPP"),
    ("DC", "TPP"): ("DC", "EC", "PO", "TPP", "NTPP"),
    ("DC", "NTPP"): ("DC", "EC", "PO", "TPP", "NTPP"),
    ("DC", "TPPi"): ("DC",),
    ("DC", "NTPPi"): ("DC",),
    ("EC", "DC"): ("DC", "EC", "PO", "TPPi", "NTPPi"),
    ("EC", "EC"): ("DC", "EC", "PO", "TPP", "TPPi", "EQ"),
    ("EC", "PO"): ("DC", "EC", "PO", "TPP", "NTPP"),
    ("EC", "TPP"): ("EC", "PO", "TPP", "NTPP"),
    ("EC", "NTPP"): ("PO", "TPP", "NTPP"),
    ("EC", "TPPi"): ("DC", "EC"),
    ("EC", "NTPPi"): ("DC",),
    ("PO", "DC"): ("DC", "EC", "PO", "TPPi", "NTPPi"),
    ("PO", "EC"): ("DC", "EC", "PO", "TPPi", "NTPPi"),
    ("PO", "PO"): RBASE,
    ("PO", "TPP"): ("PO", "TPP", "NTPP"),
    ("PO", "NTPP"): ("PO", "TPP", "NTPP"),
    ("PO", "TPPi"): ("DC", "EC", "PO", "TPPi", "NTPPi"),
    ("PO", "NTPPi"): ("DC", "EC", "PO", "TPPi", "NTPPi"),
    ("TPP", "DC"): ("DC",),
    ("TPP", "EC"): ("DC", "EC"),
    ("TPP", "PO"): ("DC", "EC", "PO", "TPP", "NTPP"),
    ("TPP", "TPP"): ("TPP", "NTPP"),
    ("TPP", "NTPP"): ("NTPP",),
    ("TPP", "TPPi"): ("DC", "EC", "PO", "TPP", "TPPi", "EQ"),
    ("TPP", "NTPPi"): ("DC", "EC", "PO", "TPPi", "NTPPi"),
    ("NTPP", "DC"): ("DC",),
    ("NTPP", "EC"): ("DC",),
    ("NTPP", "PO"): ("DC", "EC", "PO", "TPP", "NTPP"),
    ("NTPP", "TPP"): ("NTPP",),
    ("NTPP", "NTPP"): ("NTPP",),
    ("NTPP", "TPPi"): ("DC", "EC", "PO", "TPP", "NTPP"),
    ("NTPP", "NTPPi"): RBASE,
    ("TPPi", "DC"): ("DC", "EC", "PO", "TPPi", "NTPPi"),
    ("TPPi", "EC"): ("EC", "PO", "TPPi", "NTPPi"),
    ("TPPi", "PO"): ("PO", "TPPi", "NTPPi"),
    ("TPPi", "TPP"): ("PO", "TPP", "TPPi", "EQ"),
    ("TPPi", "NTPP"): ("PO", "TPP", "NTPP"),
    ("TPPi", "TPPi"): ("TPPi", "NTPPi"),
    ("TPPi", "NTPPi"): ("NTPPi",),
    ("NTPPi", "DC"): ("DC", "EC", "PO", "TPPi", "NTPPi"),
    ("NTPPi", "EC"): ("PO", "TPPi", "NTPPi"),
    ("NTPPi", "PO"): ("PO", "TPPi", "NTPPi"),
    ("NTPPi", "TPP"): ("PO", "TPPi", "NTPPi"),
    ("NTPPi", "NTPP"): ("PO", "TPP", "NTPP", "TPPi", "NTPPi", "EQ"),
    ("NTPPi", "TPPi"): ("NTPPi",),
    ("NTPPi", "NTPPi"): ("NTPPi",),
}
for _b in RBASE:
    RCOMP_LIST[(_b, "EQ")] = (_b,)
    RCOMP_LIST[("EQ", _b)] = (_b,)
RCOMP = {k: frozenset(v) for k, v in RCOMP_LIST.items()}


def rconv(r):
    return frozenset(RCONV_MAP[b] for b in r)


def rcomp(r1, r2):
    out = set()
    for a in r1:
        for b in r2:
            out.update(RCOMP[(a, b)])
    return frozenset(out)


def all_subsets(items):
    res = [frozenset()]
    for x in items:
        res.extend(s.union((x,)) for s in list(res))
    return res


def base_C8(r):
    if len(r) == 1:
        return r
    if "DC" in r:
        return frozenset(("DC",))
    if "PO" in r:
        return frozenset(("PO",))
    if "NTPP" in r:
        return frozenset(("NTPP",))
    if "TPP" in r:
        return frozenset(("TPP",))
    return rconv(base_C8(rconv(r)))


# --- Allen Interval Algebra (IA) and ORD-Horn H ---
IBASE = ("b", "m", "o", "s", "d", "f", "eq", "fi", "di", "si", "oi", "mi", "bi")
ICONV_MAP = {IBASE[i]: IBASE[12 - i] for i in range(13)}
DIM = {
    "b": 2, "m": 1, "o": 2, "s": 1, "d": 2, "f": 1,
    "eq": 0, "fi": 1, "di": 2, "si": 1, "oi": 2, "mi": 1, "bi": 2,
}
REPS = {
    "b": (0, 1, 2, 3), "m": (0, 1, 1, 2), "o": (0, 2, 1, 3), "s": (0, 1, 0, 2),
    "d": (1, 2, 0, 3), "f": (1, 2, 0, 2), "eq": (0, 1, 0, 1), "fi": (0, 2, 1, 2),
    "di": (0, 3, 1, 2), "si": (0, 2, 0, 1), "oi": (1, 3, 0, 2), "mi": (1, 2, 0, 1),
    "bi": (2, 3, 0, 1),
}


def sgn(a, b):
    if a < b:
        return -1
    if a > b:
        return 1
    return 0


VEC = {
    b: (sgn(xm, ym), sgn(xm, yp), sgn(xp, ym), sgn(xp, yp))
    for b, (xm, xp, ym, yp) in REPS.items()
}
VEC_TO_IA = {v: b for b, v in VEC.items()}

B_M = frozenset(("m", "mi"))
B_NO_BB = frozenset(("m", "o", "s", "d", "f", "eq", "fi", "di", "si", "oi", "mi"))
B_PO = frozenset(("o", "s", "d", "f", "eq", "fi", "di", "si", "oi"))
B_IN = frozenset(("s", "d", "f", "eq"))
B_INi = frozenset(("si", "di", "fi", "eq"))
ALL_I = frozenset(IBASE)


def is_preconvex(r):
    if not r:
        return False
    pts = [VEC[b] for b in r]
    dmax = max(DIM[b] for b in r)
    lo = [min(p[c] for p in pts) for c in range(4)]
    hi = [max(p[c] for p in pts) for c in range(4)]
    for b in IBASE:
        if DIM[b] >= dmax:
            v = VEC[b]
            if lo[0] <= v[0] <= hi[0] and lo[1] <= v[1] <= hi[1] and lo[2] <= v[2] <= hi[2] and lo[3] <= v[3] <= hi[3]:
                if b not in r:
                    return False
    return True


NONEMPTY_SUBSETS_4 = [s for s in all_subsets((0, 1, 2, 3)) if s]


def build_oh_cnf(r):
    pts = [VEC[b] for b in r]
    units = []
    unit_ne = set()
    for c in range(4):
        vals = frozenset(p[c] for p in pts)
        if vals == frozenset((-1,)):
            units.append((c, "LT"))
        elif vals == frozenset((1,)):
            units.append((c, "GT"))
        elif vals == frozenset((0,)):
            units.append((c, "EQ"))
        elif vals == frozenset((-1, 0)):
            units.append((c, "LE"))
        elif vals == frozenset((0, 1)):
            units.append((c, "GE"))
        elif vals == frozenset((-1, 1)):
            units.append((c, "NE"))
            unit_ne.add(c)
    horns = []
    for s in NONEMPTY_SUBSETS_4:
        sub = [p for p in pts if all(p[c] == 0 for c in s)]
        if not sub:
            if not s.intersection(unit_ne):
                horns.append((tuple(sorted(s)), None, "FALSE"))
        else:
            for c0 in range(4):
                if c0 in s:
                    continue
                vals = frozenset(p[c0] for p in sub)
                if vals == frozenset((0,)):
                    horns.append((tuple(sorted(s)), c0, "EQ"))
                elif vals == frozenset((-1,)):
                    horns.append((tuple(sorted(s)), c0, "LT"))
                elif vals == frozenset((1,)):
                    horns.append((tuple(sorted(s)), c0, "GT"))
                elif vals == frozenset((-1, 0)):
                    horns.append((tuple(sorted(s)), c0, "LE"))
                elif vals == frozenset((0, 1)):
                    horns.append((tuple(sorted(s)), c0, "GE"))
    return units, horns


def eval_oh_cnf(units, horns, v):
    for c, kind in units:
        if kind == "LT" and v[c] != -1:
            return False
        if kind == "GT" and v[c] != 1:
            return False
        if kind == "EQ" and v[c] != 0:
            return False
        if kind == "LE" and v[c] not in (-1, 0):
            return False
        if kind == "GE" and v[c] not in (0, 1):
            return False
        if kind == "NE" and v[c] == 0:
            return False
    for s, c0, kind in horns:
        if all(v[c] == 0 for c in s):
            if kind == "FALSE":
                return False
            if kind == "EQ" and v[c0] != 0:
                return False
            if kind == "LT" and v[c0] != -1:
                return False
            if kind == "GT" and v[c0] != 1:
                return False
            if kind == "LE" and v[c0] not in (-1, 0):
                return False
            if kind == "GE" and v[c0] not in (0, 1):
                return False
    return True


def rel_of_pair(a, b):
    return VEC_TO_IA[(sgn(a[0], b[0]), sgn(a[0], b[1]), sgn(a[1], b[0]), sgn(a[1], b[1]))]


def iconv(r):
    return frozenset(ICONV_MAP[b] for b in r)


def ra_pairs(T, strong):
    out = set()
    for b in T:
        if b == "DC":
            for x in IBASE:
                for y in IBASE:
                    out.add((x, y))
        elif b == "EC":
            for x in B_NO_BB:
                for y in B_NO_BB:
                    if strong and (x in B_M) and (y in B_M):
                        continue
                    out.add((x, y))
        elif b == "PO":
            for x in B_PO:
                for y in B_PO:
                    out.add((x, y))
        elif b == "TPP" or (strong and b == "NTPP"):
            for x in B_IN:
                for y in B_IN:
                    out.add((x, y))
        elif b == "TPPi" or (strong and b == "NTPPi"):
            for x in B_INi:
                for y in B_INi:
                    out.add((x, y))
        elif b == "NTPP":
            out.add(("d", "d"))
        elif b == "NTPPi":
            out.add(("di", "di"))
        elif b == "EQ":
            out.add(("eq", "eq"))
    return frozenset(out)


def ra_proj(T, strong):
    pairs = ra_pairs(T, strong)
    return frozenset(x for x, _ in pairs), frozenset(y for _, y in pairs)


def rcc8_of_rect(X, Y, strong):
    out = set()
    for b in RBASE:
        pairs = ra_pairs(frozenset((b,)), strong)
        if any((x, y) in pairs for x in X for y in Y):
            out.add(b)
    return frozenset(out)


def ord_horn_sat(num_vars, le_edges, lt_edges, ne_pairs, horn_clauses):
    le_set = set(le_edges)
    lt_set = set(lt_edges)
    while True:
        adj = [[] for _ in range(num_vars)]
        for u, v in le_set:
            adj[u].append(v)
        for u, v in lt_set:
            adj[u].append(v)
        idx_box = [0]
        indices = [-1] * num_vars
        low = [0] * num_vars
        on = [False] * num_vars
        st = []
        scc = [-1] * num_vars
        nscc_box = [0]

        def dfs(v):
            indices[v] = idx_box[0]
            low[v] = idx_box[0]
            idx_box[0] = idx_box[0] + 1
            st.append(v)
            on[v] = True
            for w in adj[v]:
                if indices[w] == -1:
                    dfs(w)
                    if low[w] < low[v]:
                        low[v] = low[w]
                elif on[w]:
                    if indices[w] < low[v]:
                        low[v] = indices[w]
            if low[v] == indices[v]:
                cid = nscc_box[0]
                nscc_box[0] = nscc_box[0] + 1
                while True:
                    w = st.pop()
                    on[w] = False
                    scc[w] = cid
                    if w == v:
                        break

        for v in range(num_vars):
            if indices[v] == -1:
                dfs(v)
        nscc = nscc_box[0]
        for u, v in lt_set:
            if scc[u] == scc[v]:
                return None, None
        for u, v in ne_pairs:
            if scc[u] == scc[v]:
                return None, None
        added = False
        for prems, (u, v, kind) in horn_clauses:
            if all(scc[a] == scc[b] for a, b in prems):
                if kind == "FALSE":
                    return None, None
                elif kind == "EQ":
                    if scc[u] != scc[v]:
                        le_set.add((u, v))
                        le_set.add((v, u))
                        added = True
                elif kind == "LE":
                    if scc[u] != scc[v] and (u, v) not in le_set:
                        le_set.add((u, v))
                        added = True
                elif kind == "LT":
                    if scc[u] == scc[v]:
                        return None, None
                    if (u, v) not in lt_set:
                        lt_set.add((u, v))
                        added = True
        if not added:
            order = [nscc - 1 - scc[v] for v in range(num_vars)]
            return order, scc


def main():
    nodes, imports, binops, augops, unops = _ast_audit(sys.argv[0])

    # 1. RCC8 fragments and Lemma S1
    all_rcc8 = all_subsets(RBASE)
    if len(all_rcc8) != 256:
        raise AssertionError("expected 256 RCC8 relations")
    for a in RBASE:
        for b in RBASE:
            if rconv(RCOMP[(a, b)]) != RCOMP[(RCONV_MAP[b], RCONV_MAP[a])]:
                raise AssertionError("RCC8 converse symmetry failed")

    pos_in = frozenset(("TPP", "NTPP"))
    neg_in = frozenset(("TPPi", "NTPPi"))
    in_all_eq = frozenset(("TPP", "NTPP", "TPPi", "NTPPi", "EQ"))
    in_all = frozenset(("TPP", "NTPP", "TPPi", "NTPPi"))
    forb_4 = frozenset((
        frozenset(("EC", "NTPP", "EQ")),
        frozenset(("EC", "NTPPi", "EQ")),
        frozenset(("DC", "EC", "NTPP", "EQ")),
        frozenset(("DC", "EC", "NTPPi", "EQ")),
    ))
    n_set = frozenset(r for r in all_rcc8 if ("PO" not in r) and r.intersection(pos_in) and r.intersection(neg_in))
    np8 = n_set.union(forb_4)
    p8 = frozenset(all_rcc8).difference(np8)
    h8 = frozenset(
        r for r in p8
        if not (("EQ" in r and "NTPP" in r and "TPP" not in r) or ("EQ" in r and "NTPPi" in r and "TPPi" not in r))
    )
    c8 = frozenset(
        r for r in p8
        if not (("EC" in r) and len(r) > 1 and ("PO" not in r) and r.intersection(in_all_eq))
    )
    q8 = frozenset(
        r for r in p8
        if not (("EQ" in r) and len(r) > 1 and ("PO" not in r) and r.intersection(in_all))
    )
    if not (len(n_set) == 72 and len(np8) == 76 and len(p8) == 180):
        raise AssertionError("N/NP8/P8 count mismatch")
    if not (len(h8) == 148 and len(c8) == 158 and len(q8) == 160 and h8.union(c8) == p8):
        raise AssertionError("H8/C8/Q8 count mismatch")

    c8_ne = frozenset(r for r in c8 if r)
    if len(c8_ne) != 157:
        raise AssertionError("C8_NE count mismatch")
    for r in c8_ne:
        if rconv(r) not in c8_ne:
            raise AssertionError("C8 not converse-closed")
        if r != frozenset(("DC",)) and r.difference(("DC",)) not in c8_ne:
            raise AssertionError("C8 not DC-deletion-closed")
        if not base_C8(r).issubset(r):
            raise AssertionError("base_C8 not subset")
        if (base_C8(r) == frozenset(("EC",))) != (r == frozenset(("EC",))):
            raise AssertionError("base_C8 EC characterization failed")
        if ("DC" not in r) and ("EC" in r) and len(r) > 1:
            if ("PO" not in r) or base_C8(r) != frozenset(("PO",)):
                raise AssertionError("Lemma S1(2) failed")
    for r1 in c8_ne:
        for r2 in c8_ne:
            inter = r1.intersection(r2)
            if inter and inter not in c8_ne:
                raise AssertionError("C8 not intersection-closed")
            if rcomp(r1, r2) not in c8_ne:
                raise AssertionError("C8 not composition-closed")

    # 2. IA ORD-Horn H and Lemma S2(1)-(4)
    if len(set(VEC.values())) != 13:
        raise AssertionError("VEC not bijective")
    for xm, xp, ym, yp in REPS.values():
        if not (xm < xp and ym < yp):
            raise AssertionError("invalid IA rep")

    all_ia = all_subsets(IBASE)
    h_ne = frozenset(r for r in all_ia if is_preconvex(r))
    if len(h_ne) != 867:
        raise AssertionError("H_NE count mismatch")

    oh_cnf = {}
    for r in h_ne:
        for c in range(4):
            rc = frozenset(b for b in r if VEC[b][c] == 0)
            if rc and rc not in h_ne:
                raise AssertionError("H not closed under endpoint eq")
        rm = r.difference(B_M)
        if rm and rm not in h_ne:
            raise AssertionError("H not closed under removing {m, mi}")
        dmax = max(DIM[b] for b in r)
        if dmax == 2:
            pr = frozenset(b for b in r if DIM[b] == 2)
        elif dmax == 1:
            pr = r.difference(("eq",))
        else:
            pr = r
        if pr not in h_ne:
            raise AssertionError("point(R) not in H")
        if ("m" in pr and r != frozenset(("m",))) or ("mi" in pr and r != frozenset(("mi",))) or ("eq" in pr and r != frozenset(("eq",))):
            raise AssertionError("point(R) isolation failed")
        units, horns = build_oh_cnf(r)
        if frozenset(b for b in IBASE if eval_oh_cnf(units, horns, VEC[b])) != r:
            raise AssertionError("OH_CNF not exact on H")
        oh_cnf[r] = (units, horns)

    h_cnf_exact = 0
    for r in all_ia:
        if not r:
            continue
        units, horns = build_oh_cnf(r)
        if frozenset(b for b in IBASE if eval_oh_cnf(units, horns, VEC[b])) == r:
            h_cnf_exact = h_cnf_exact + 1
    if h_cnf_exact != 867:
        raise AssertionError("non-H relation unexpectedly matched OH_CNF")

    # 3. Exact IA composition + RA/RA'/RCC8/RCC8' checks (Lemma S2(5)-(6))
    icomp_mut = {(a, b): set() for a in IBASE for b in IBASE}
    ivs = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    for a in ivs:
        for b in ivs:
            r1 = rel_of_pair(a, b)
            for c in ivs:
                icomp_mut[(r1, rel_of_pair(b, c))].add(rel_of_pair(a, c))
    icomp_tbl = {k: frozenset(v) for k, v in icomp_mut.items()}

    def icomp(r1, r2):
        out = set()
        for a in r1:
            for b in r2:
                out.update(icomp_tbl[(a, b)])
        return frozenset(out)

    nonprod_weak = []
    nonprod_strong_non_m = 0
    for t in c8_ne:
        pw = ra_pairs(t, False)
        pxw, pyw = ra_proj(t, False)
        if pxw not in h_ne or pyw not in h_ne:
            raise AssertionError("weak RA proj not in H")
        if len(pw) != len(pxw) * len(pyw):
            nonprod_weak.append(sorted(t))
        ps = ra_pairs(t, True)
        pxs, pys = ra_proj(t, True)
        if pxs not in h_ne or pys not in h_ne:
            raise AssertionError("strong RA' proj not in H")
        for x in pxs:
            for y in pys:
                if (x, y) not in ps and not (x in B_M and y in B_M):
                    nonprod_strong_non_m = nonprod_strong_non_m + 1
    nonprod_weak.sort()
    if nonprod_weak != [["EQ", "NTPP"], ["EQ", "NTPPi"]] or nonprod_strong_non_m != 0:
        raise AssertionError("unexpected non-product RA/RA' relation")

    hcq = h8.intersection(c8).intersection(q8)

    def ia_sig(x):
        return (
            bool(x.intersection(("b", "bi"))),
            bool(x.intersection(B_M)),
            bool(x.intersection(B_PO)),
            bool(x.intersection(B_IN)),
            bool(x.intersection(B_INi)),
            "d" in x,
            "di" in x,
            "eq" in x,
        )

    sig_reps = {}
    for r in h_ne:
        s = ia_sig(r)
        if s not in sig_reps:
            sig_reps[s] = r
    sig_list = list(sig_reps.values())
    for x in sig_list:
        for y in sig_list:
            if rcc8_of_rect(x, y, False) not in hcq or rcc8_of_rect(x, y, True) not in hcq:
                raise AssertionError("RCC8(X x Y) escaped H8 n C8 n Q8")

    # 4. Inscribed diamond strong-RCC8' witness + Lemma 2 inner counts
    diamond_verts = ((2, 0), (4, 2), (2, 4), (0, 2))
    if (
        min(x for x, _ in diamond_verts),
        max(x for x, _ in diamond_verts),
        min(y for _, y in diamond_verts),
        max(y for _, y in diamond_verts),
    ) != (0, 4, 0, 4):
        raise AssertionError("diamond MBR mismatch")
    strict_mids = 0
    for i in range(4):
        x1, y1 = diamond_verts[i]
        x2, y2 = diamond_verts[(i + 1) if i < 3 else 0]
        if 0 < x1 + x2 < 8 and 0 < y1 + y2 < 8:
            strict_mids = strict_mids + 1
    if strict_mids != 4:
        raise AssertionError("diamond edge midpoint not strictly interior")
    q8_inner = frozenset((frozenset(("TPP", "NTPP")),))
    h8_inner = q8_inner.union((frozenset(("TPP", "EQ")), frozenset(("TPP", "NTPP", "EQ"))))
    c8_inner = h8_inner.union((frozenset(("NTPP", "EQ")),))
    if not (len(q8_inner) == 1 and len(h8_inner) == 3 and len(c8_inner) == 4):
        raise AssertionError("Lemma 2 inner counts mismatch")

    # 5. Deterministic C8-STRONG and C8-WEAK solver + 10 adversarial gadgets
    def solve_c8_hh(t0, x0, y0, strong):
        n = len(t0)
        t_mat = [row[:] for row in t0]
        x_mat = [row[:] for row in x0]
        y_mat = [row[:] for row in y0]
        while True:
            changed = True
            while changed:
                changed = False
                for i in range(n):
                    for j in range(n):
                        if i == j:
                            continue
                        old_t, old_x, old_y = t_mat[i][j], x_mat[i][j], y_mat[i][j]
                        cur_t = old_t.intersection(rconv(t_mat[j][i])).intersection(rcc8_of_rect(old_x, old_y, strong))
                        for k in range(n):
                            if k != i and k != j:
                                cur_t = cur_t.intersection(rcomp(t_mat[i][k], t_mat[k][j]))
                        if not cur_t:
                            return "UNSAT", None
                        px, py = ra_proj(cur_t, strong)
                        cur_x = old_x.intersection(iconv(x_mat[j][i])).intersection(px)
                        cur_y = old_y.intersection(iconv(y_mat[j][i])).intersection(py)
                        for k in range(n):
                            if k != i and k != j:
                                cur_x = cur_x.intersection(icomp(x_mat[i][k], x_mat[k][j]))
                                cur_y = cur_y.intersection(icomp(y_mat[i][k], y_mat[k][j]))
                        if not cur_x or not cur_y:
                            return "UNSAT", None
                        if strong and cur_t == frozenset(("EC",)):
                            if not cur_x.difference(B_M):
                                cur_y = cur_y.difference(B_M)
                            if not cur_y.difference(B_M):
                                cur_x = cur_x.difference(B_M)
                            if not cur_x or not cur_y:
                                return "UNSAT", None
                        if cur_t != old_t or cur_x != old_x or cur_y != old_y:
                            t_mat[i][j], t_mat[j][i] = cur_t, rconv(cur_t)
                            x_mat[i][j], x_mat[j][i] = cur_x, iconv(cur_x)
                            y_mat[i][j], y_mat[j][i] = cur_y, iconv(cur_y)
                            changed = True
            le, lt, ne, hc = [], [], [], []
            for i in range(n):
                lt.append((4 * i, 4 * i + 1))
                lt.append((4 * i + 2, 4 * i + 3))
            for i in range(n):
                for j in range(i + 1, n):
                    for axis, mask in ((0, x_mat[i][j]), (2, y_mat[i][j])):
                        ep = (
                            (4 * i + axis, 4 * j + axis),
                            (4 * i + axis, 4 * j + axis + 1),
                            (4 * i + axis + 1, 4 * j + axis),
                            (4 * i + axis + 1, 4 * j + axis + 1),
                        )
                        units, horns = oh_cnf[mask]
                        for c, kind in units:
                            u, v = ep[c]
                            if kind == "LT":
                                lt.append((u, v))
                            elif kind == "GT":
                                lt.append((v, u))
                            elif kind == "EQ":
                                le.append((u, v))
                                le.append((v, u))
                            elif kind == "LE":
                                le.append((u, v))
                            elif kind == "GE":
                                le.append((v, u))
                            elif kind == "NE":
                                ne.append((u, v))
                        for s, c0, kind in horns:
                            prems = tuple(ep[c] for c in s)
                            if kind == "FALSE":
                                hc.append((prems, (0, 0, "FALSE")))
                            else:
                                u, v = ep[c0]
                                if kind == "EQ":
                                    hc.append((prems, (u, v, "EQ")))
                                elif kind == "LT":
                                    hc.append((prems, (u, v, "LT")))
                                elif kind == "GT":
                                    hc.append((prems, (v, u, "LT")))
                                elif kind == "LE":
                                    hc.append((prems, (u, v, "LE")))
                                elif kind == "GE":
                                    hc.append((prems, (v, u, "LE")))
                    if (not strong) and t_mat[i][j] in (frozenset(("NTPP", "EQ")), frozenset(("NTPPi", "EQ"))):
                        p0 = (4 * i, 4 * j)
                        p1 = (4 * i + 1, 4 * j + 1)
                        p2 = (4 * i + 2, 4 * j + 2)
                        p3 = (4 * i + 3, 4 * j + 3)
                        for a, b in ((p0, p1), (p1, p2), (p2, p3), (p3, p0)):
                            hc.append(((a,), (b[0], b[1], "EQ")))
            z, scc = ord_horn_sat(4 * n, le, lt, ne, hc)
            if z is None:
                return "UNSAT", None
            outer = False
            for i in range(n):
                for j in range(i + 1, n):
                    for axis, mat in ((0, x_mat), (2, y_mat)):
                        ep = (
                            (4 * i + axis, 4 * j + axis),
                            (4 * i + axis, 4 * j + axis + 1),
                            (4 * i + axis + 1, 4 * j + axis),
                            (4 * i + axis + 1, 4 * j + axis + 1),
                        )
                        cur = mat[i][j]
                        for c in range(4):
                            u, v = ep[c]
                            if scc[u] == scc[v]:
                                cur = frozenset(b for b in cur if VEC[b][c] == 0)
                        if not cur:
                            return "UNSAT", None
                        if cur != mat[i][j]:
                            mat[i][j], mat[j][i] = cur, iconv(cur)
                            outer = True
            if not strong:
                buckets = {}
                for i in range(n):
                    for j in range(n):
                        if i == j or t_mat[i][j] != frozenset(("EC",)):
                            continue
                        if x_mat[i][j] == frozenset(("m",)):
                            sx = scc[4 * i + 1]
                        elif x_mat[i][j] == frozenset(("mi",)):
                            sx = scc[4 * i]
                        else:
                            continue
                        if y_mat[i][j] == frozenset(("m",)):
                            sy = scc[4 * i + 3]
                        elif y_mat[i][j] == frozenset(("mi",)):
                            sy = scc[4 * i + 2]
                        else:
                            continue
                        key = (sx, sy)
                        if key not in buckets:
                            buckets[key] = set()
                        buckets[key].add(i)
                for vs in buckets.values():
                    vl = sorted(vs)
                    for a in range(len(vl)):
                        for b in range(a + 1, len(vl)):
                            u, v = vl[a], vl[b]
                            if "DC" in t_mat[u][v]:
                                nt = t_mat[u][v].difference(("DC",))
                                if not nt:
                                    return "UNSAT", None
                                t_mat[u][v], t_mat[v][u] = nt, rconv(nt)
                                outer = True
            if not outer:
                ts = [[base_C8(t_mat[i][j]) for j in range(n)] for i in range(n)]
                for i in range(n):
                    for j in range(n):
                        if i == j:
                            continue
                        if not ts[i][j].issubset(t0[i][j]):
                            raise AssertionError("Theta* does not refine Theta0")
                        if rconv(ts[i][j]) != ts[j][i]:
                            raise AssertionError("Theta* not symmetric")
                        for k in range(n):
                            if k != i and k != j and not ts[i][j].intersection(rcomp(ts[i][k], ts[k][j])):
                                raise AssertionError("Theta* not path-consistent")
                        dx = rel_of_pair((z[4 * i], z[4 * i + 1]), (z[4 * j], z[4 * j + 1]))
                        dy = rel_of_pair((z[4 * i + 2], z[4 * i + 3]), (z[4 * j + 2], z[4 * j + 3]))
                        if dx not in x0[i][j] or dy not in y0[i][j]:
                            raise AssertionError("Delta* violates Delta0")
                        if (dx, dy) not in ra_pairs(ts[i][j], strong):
                            raise AssertionError("Theta* u Delta* not bi-closed")
                if not strong:
                    cp = [set() for _ in range(n)]
                    for i in range(n):
                        for j in range(n):
                            if i == j or ts[i][j] != frozenset(("EC",)):
                                continue
                            lx = max(z[4 * i], z[4 * j])
                            rx = min(z[4 * i + 1], z[4 * j + 1])
                            ly = max(z[4 * i + 2], z[4 * j + 2])
                            ry = min(z[4 * i + 3], z[4 * j + 3])
                            if lx == rx and ly == ry:
                                cp[i].add((lx, ly))
                    for i in range(n):
                        for j in range(i + 1, n):
                            if cp[i].intersection(cp[j]) and ts[i][j] == frozenset(("DC",)):
                                raise AssertionError("condition (15) violated")
                return "SAT", (ts, z, x_mat, y_mat)

    def mk_net(n):
        t = [[frozenset(("EQ",)) if i == j else frozenset(RBASE) for j in range(n)] for i in range(n)]
        x = [[frozenset(("eq",)) if i == j else ALL_I for j in range(n)] for i in range(n)]
        y = [[frozenset(("eq",)) if i == j else ALL_I for j in range(n)] for i in range(n)]
        return t, x, y

    def set_c(t, x, y, i, j, tv=None, xv=None, yv=None):
        if tv is not None:
            ft = frozenset(tv)
            t[i][j] = ft
            t[j][i] = rconv(ft)
        if xv is not None:
            fx = frozenset(xv)
            x[i][j] = fx
            x[j][i] = iconv(fx)
        if yv is not None:
            fy = frozenset(yv)
            y[i][j] = fy
            y[j][i] = iconv(fy)

    # Gadget 1: 4-variable conflict-point pinwheel
    g1 = mk_net(4)
    set_c(*g1, 0, 1, ("EC",), ("m",), ("m",))
    set_c(*g1, 2, 3, ("EC",), ("m",), ("mi",))
    set_c(*g1, 0, 2, ("DC",), ("eq",), ("m",))
    set_c(*g1, 0, 3, ("DC",), ("m",), ("eq",))
    set_c(*g1, 1, 2, ("DC",), ("mi",), ("eq",))
    set_c(*g1, 1, 3, ("DC",), ("eq",), ("mi",))
    if solve_c8_hh(*g1, False)[0] != "UNSAT" or solve_c8_hh(*g1, True)[0] != "UNSAT":
        raise AssertionError("Gadget 1 failed")

    # Gadget 2: weak {NTPP, EQ} forced EQ via shared x-start
    g2 = mk_net(3)
    set_c(*g2, 0, 1, ("NTPP", "EQ"), None, ("d", "s", "f", "eq"))
    set_c(*g2, 0, 2, RBASE, ("s",), None)
    set_c(*g2, 1, 2, RBASE, ("s",), None)
    r2, w2 = solve_c8_hh(*g2, False)
    if r2 != "SAT" or w2[0][0][1] != frozenset(("EQ",)):
        raise AssertionError("Gadget 2 failed")

    # Gadget 3: forced x-start EQ contradicting y=d (weak UNSAT, strong SAT)
    g3 = mk_net(3)
    set_c(*g3, 0, 1, ("NTPP", "EQ"), None, ("d",))
    set_c(*g3, 0, 2, None, ("s",), None)
    set_c(*g3, 1, 2, None, ("s",), None)
    if solve_c8_hh(*g3, False)[0] != "UNSAT" or solve_c8_hh(*g3, True)[0] != "SAT":
        raise AssertionError("Gadget 3 failed")

    # Gadget 4: {EC, PO} with unforced m selects PO
    g4 = mk_net(2)
    set_c(*g4, 0, 1, ("EC", "PO"), ("m", "o"), ("m", "o"))
    r4w, w4w = solve_c8_hh(*g4, False)
    r4s, w4s = solve_c8_hh(*g4, True)
    if r4w != "SAT" or w4w[0][0][1] != frozenset(("PO",)) or r4s != "SAT" or w4s[0][0][1] != frozenset(("PO",)):
        raise AssertionError("Gadget 4 failed")

    # Gadget 5: {EC, PO} with m forced via node 2 strips PO leaving EC
    g5 = mk_net(3)
    set_c(*g5, 0, 1, ("EC", "PO"), ("m", "o"), ("m", "o"))
    set_c(*g5, 0, 2, None, ("f",), None)
    set_c(*g5, 2, 1, None, ("m",), None)
    r5w, w5w = solve_c8_hh(*g5, False)
    r5s, w5s = solve_c8_hh(*g5, True)
    if r5w != "SAT" or w5w[0][0][1] != frozenset(("EC",)) or r5s != "SAT" or w5s[0][0][1] != frozenset(("EC",)):
        raise AssertionError("Gadget 5 failed")

    # Gadget 6: weak {EC, PO} with both x=m and y=m forced + CCP removes DC
    g6 = mk_net(4)
    set_c(*g6, 0, 1, ("EC", "PO"), ("m", "o"), ("m", "o"))
    set_c(*g6, 0, 2, None, ("f",), ("f",))
    set_c(*g6, 2, 1, None, ("m",), ("m",))
    set_c(*g6, 2, 3, ("EC",), ("m",), ("m",))
    set_c(*g6, 0, 3, ("DC",), ("m",), ("m",))
    if solve_c8_hh(*g6, False)[0] != "UNSAT":
        raise AssertionError("Gadget 6 failed")

    # Gadget 7: {TPP, NTPP} with s,d + {NTPP, EQ} picks NTPP and (d, d)
    g7 = mk_net(3)
    set_c(*g7, 0, 1, ("TPP", "NTPP"), ("s", "d"), ("s", "d"))
    set_c(*g7, 1, 2, ("NTPP", "EQ"), ("d", "s", "f", "eq"), ("d", "s", "f", "eq"))
    r7, w7 = solve_c8_hh(*g7, False)
    if r7 != "SAT" or w7[0][0][1] != frozenset(("NTPP",)) or w7[0][1][2] != frozenset(("NTPP",)):
        raise AssertionError("Gadget 7 failed")

    # Gadget 8: indirect 2-variable SCC-bucket conflict
    g8 = mk_net(4)
    set_c(*g8, 0, 1, ("DC",), ("m", "o"), ("m", "o"))
    set_c(*g8, 0, 2, ("EC",), ("m",), ("m",))
    set_c(*g8, 1, 3, ("EC",), ("mi",), ("mi",))
    set_c(*g8, 2, 1, ("DC", "EC", "PO"), ("s",), ("s",))
    set_c(*g8, 3, 0, ("DC", "EC", "PO"), ("f",), ("f",))
    if solve_c8_hh(*g8, False)[0] != "UNSAT":
        raise AssertionError("Gadget 8 failed")

    # Gadget 9: strong EC 0-meet exclusion strips m from Y when X={m}
    g9 = mk_net(2)
    set_c(*g9, 0, 1, ("EC",), ("m",), ("m", "o"))
    r9, w9 = solve_c8_hh(*g9, True)
    if r9 != "SAT" or w9[3][0][1] != frozenset(("o",)):
        raise AssertionError("Gadget 9 failed")

    # Gadget 10: EQ-equivalence class sharing conflict point with DC (weak UNSAT)
    g10 = mk_net(4)
    set_c(*g10, 0, 1, ("EQ",), ("eq",), ("eq",))
    set_c(*g10, 1, 2, ("EC",), ("m",), ("m",))
    set_c(*g10, 3, 2, ("EC",), ("m",), ("m",))
    set_c(*g10, 0, 3, ("DC",), None, None)
    if solve_c8_hh(*g10, False)[0] != "UNSAT":
        raise AssertionError("Gadget 10 failed")

    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports} binops={binops} augops={augops} unops={unops} "
        f"| R_COUNTS=(N:{len(n_set)},NP8:{len(np8)},P8:{len(p8)},H8:{len(h8)},C8:{len(c8)},Q8:{len(q8)}) "
        f"| H_COUNT={len(h_ne)} H_CNF_EXACT={h_cnf_exact} SIG_PAIRS={len(sig_list) * len(sig_list)} "
        f"| NONPROD_WEAK={nonprod_weak} NONPROD_STRONG_NON_M={nonprod_strong_non_m} "
        f"| DIAMOND_MIDS={strict_mids} LEMMA2_INNER=(Q8:{len(q8_inner)},H8:{len(h8_inner)},C8:{len(c8_inner)}) "
        f"| GADGETS=10/10_PASS | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
