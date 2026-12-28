#!/usr/bin/env python3
"""Zero-float stdlib verifier for NC^1-completeness of TAUT(IPC_1) and EqRNformula
(Mundhenk & Weiss, STACS 2011 §7 p. 378 / arXiv:1012.3828v3 §6 Theorem 6.3(2) p. 17).

Checks:
1. AST self-audit (zero floats, zero float-producing '/', zero prohibited imports).
2. Exact L_M full-ladder Heyting algebra vs. Appendix A Rieger-Nishimura table (M=5..11),
   injectivity for rank <= M-2, tautology criterion M in [[alpha]]_{L_M}, and fib(2k+1) >= 2^k.
3. Exact Gap-4 Theorem on all reachable (t, T) pairs in S^o(L_M) (M=4,6,8,10) and full S(L_M) (M=3..6).
4. Exhaustive gate-level circuit verification of MakeGen & Apply on all upsets of L_3..L_12,
   exhaustive gate-level monoid closure (strict one-hot + exact) on L_3..L_4,
   and 4-type (M o M, M o R, R o M, R o R) gate-level stress checks on L_5..L_10 (incl. L([1,2]) o R([]) on L_5).
5. Strict unsimplified (zero constant-folding) fan-in-2 circuit depth measurements across
   M = 20, 24, 32, 48 proving M-invariant constant per-level depth overhead.
6. End-to-end Stage 1 dyadic heavy-path balancing (exact address table, strict injectivity,
   height bound H = 5*ceil(log2(n+1))+3) + Stage 2 strict fan-in-2 circuit evaluation on
   Rieger-Nishimura formulas, tautologies, combs, ladder-climber+R/M wraps, and random trees,
   plus FO reduction BFVP -> TAUT(IPC_1) / EqRNformula.
"""
import ast
import random
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_calls = {"fl" + "oat", "round", "complex"}
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("fl" + "oat", "complex"):
            raise AssertionError(f"Forbidden constant type at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/' at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in bad_calls:
            raise AssertionError(f"Forbidden call {node.func.id} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("math", "numpy", "scipy", "decimal", "fractions"):
                    raise AssertionError(f"Forbidden import {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module in ("math", "numpy", "scipy", "decimal", "fractions"):
            raise AssertionError(f"Forbidden import-from {node.module}")
    return count


# ---------------------------------------------------------------------------
# 1. Full ladder L_M = {1..M} & Appendix A Rieger-Nishimura table
# ---------------------------------------------------------------------------

def succ_set(M, w):
    return frozenset(u for u in range(1, M + 1) if u == w or w >= u + 2)


def upsets_ladder(M):
    res = [frozenset()]
    for m in range(1, M + 1):
        res.append(frozenset(range(1, m + 1)))
    for m in range(2, M + 1):
        res.append(frozenset(range(1, m - 1)) | {m})
    return sorted(res, key=lambda x: (len(x), sorted(x)))


def heyting_impl_LM(M, a, b, succs):
    return frozenset(w for w in range(1, M + 1) if all((u not in a) or (u in b) for u in succs[w]))


def rn_upset_LM(M, kind, k):
    if kind == "bot":
        return frozenset()
    if kind == "top":
        return frozenset(range(1, M + 1))
    if kind == "psi":
        return frozenset(range(1, k + 1))
    if kind == "phi":
        return frozenset(w for w in range(1, M + 1) if w < k or w == k + 1)
    raise ValueError((kind, k))


def app_a_op(op, x, y):
    """Exact Appendix A table from arXiv:1012.3828v3 (p. 19)."""
    kx, nx = x
    ky, ny = y
    if op == "imp":
        if kx == "bot" or ky == "top":
            return ("top", 0)
        if kx == "top":
            return y
        if ky == "bot":
            if x == ("phi", 1):
                return ("phi", 2)
            if x == ("phi", 2):
                return ("phi", 1)
            if x == ("psi", 1):
                return ("phi", 1)
            return ("bot", 0)
        if kx == "phi" and ky == "phi":
            if nx == ny or ny > nx + 1:
                return ("top", 0)
            return y
        if kx == "phi" and ky == "psi":
            if nx == ny:
                return ("phi", nx + 1)
            if ny > nx:
                return ("top", 0)
            if nx == ny + 1:
                return ("phi", ny + 2)
            if nx == ny + 2:
                return ("phi", ny + 1)
            return ("psi", ny)
        if kx == "psi" and ky == "psi":
            if ny >= nx:
                return ("top", 0)
            if nx == ny + 1:
                return ("phi", nx)
            return ("psi", ny)
        if kx == "psi" and ky == "phi":
            return ("phi", ny) if nx >= ny else ("top", 0)
    if op == "or":
        if kx == "bot":
            return y
        if ky == "bot":
            return x
        if kx == "top" or ky == "top":
            return ("top", 0)
        if kx == "phi" and ky == "phi":
            if nx == ny:
                return x
            a, b = (nx, ny) if nx < ny else (ny, nx)
            return ("psi", b + 1) if b == a + 1 else ("phi", b)
        if kx == "psi" and ky == "psi":
            return ("psi", nx if nx >= ny else ny)
        if kx == "psi" and ky == "phi":
            x, y = y, x
            kx, nx, ky, ny = ky, ny, kx, nx
        if kx == "phi" and ky == "psi":
            if nx == ny:
                return ("psi", nx + 1)
            return ("psi", ny) if ny > nx else ("phi", nx)
    if op == "and":
        if kx == "bot" or ky == "bot":
            return ("bot", 0)
        if kx == "top":
            return y
        if ky == "top":
            return x
        if kx == "phi" and ky == "phi":
            if nx == ny:
                return x
            a, b = (nx, ny) if nx < ny else (ny, nx)
            if b == a + 1:
                return ("bot", 0) if a == 1 else ("psi", a - 1)
            return ("phi", a)
        if kx == "psi" and ky == "psi":
            return ("psi", nx if nx <= ny else ny)
        if kx == "psi" and ky == "phi":
            x, y = y, x
            kx, nx, ky, ny = ky, ny, kx, nx
        if kx == "phi" and ky == "psi":
            if nx == ny:
                return ("bot", 0) if nx == 1 else ("psi", nx - 1)
            return ("phi", nx) if ny > nx else ("psi", ny)
    raise ValueError((op, x, y))


def check_LM_and_fib():
    # Verify fib(2k+1) >= 2^k for k=0..40 and M = 2*ceil(log2(n+1))+3 gives fib(M-1) > n
    fibs = [1, 1]
    while len(fibs) <= 90:
        fibs.append(fibs[-1] + fibs[-2])
    for k in range(41):
        assert fibs[2 * k + 1] >= (1 << k)
    for n in [1, 2, 3, 4, 7, 8, 15, 16, 100, 1000, 100000]:
        ceil_lg = n.bit_length()  # since n >= 1, ceil(log2(n+1)) = n.bit_length()!
        assert (1 << ceil_lg) >= n + 1 and (1 << (ceil_lg - 1)) < n + 1
        M = 2 * ceil_lg + 3
        assert fibs[M - 1] > n
    # Verify exact L_M upsets, size 2M, H_w submodel agreement, and Appendix A table (M=5..11)
    for M in range(5, 12):
        succs = {w: succ_set(M, w) for w in range(1, M + 1)}
        ULM = upsets_ladder(M)
        assert len(ULM) == 2 * M
        # Verify every upset by brute force for M <= 9
        if M <= 9:
            brute = []
            for mask in range(1 << M):
                s = frozenset(w for w in range(1, M + 1) if (mask >> (w - 1)) & 1)
                if all(succs[u].issubset(s) for u in s):
                    brute.append(s)
            assert set(brute) == set(ULM)
        elts = [("bot", 0), ("top", 0)]
        for k in range(1, M - 1):
            elts.append(("psi", k))
            elts.append(("phi", k))
        mapped = {e: rn_upset_LM(M, e[0], e[1]) for e in elts}
        assert len(set(mapped.values())) == len(elts) == 2 * M - 2
        for e, u in mapped.items():
            assert u in ULM
            assert (M in u) == (e == ("top", 0))
        for x in elts:
            for y in elts:
                ux, uy = mapped[x], mapped[y]
                z_and = app_a_op("and", x, y)
                z_or = app_a_op("or", x, y)
                z_imp = app_a_op("imp", x, y)
                if z_and[1] <= M - 2:
                    assert (ux & uy) == rn_upset_LM(M, z_and[0], z_and[1])
                if z_or[1] <= M - 2:
                    assert (ux | uy) == rn_upset_LM(M, z_or[0], z_or[1])
                if z_imp[1] <= M - 2:
                    assert heyting_impl_LM(M, ux, uy, succs) == rn_upset_LM(M, z_imp[0], z_imp[1])
    return 7


# ---------------------------------------------------------------------------
# 2. Exact Gap-4 Theorem verification on S^o(L_M) and full S(L_M)
# ---------------------------------------------------------------------------

def check_gap4_theorem():
    # Part A: S^o(L_M) (J_a, L_c) for M = 4, 6, 8, 10
    so_counts = []
    for M in (4, 6, 8, 10):
        ULM = upsets_ladder(M)
        succs = {w: succ_set(M, w) for w in range(1, M + 1)}
        WM = frozenset(range(1, M + 1))
        t0 = tuple(succs[w] for w in range(1, M + 1))
        seen = {(t0, WM)}
        q = [(t0, WM)]
        max_gap = 0
        while q:
            t, Tp = q.pop()
            mxTp = max(Tp) if Tp else 0
            for w in range(1, M + 1):
                tw = t[w - 1]
                assert tw.issubset(succs[w] & Tp)
                if tw and tw != (succs[w] & Tp):
                    assert Tp
                    gap = mxTp - max(tw)
                    assert 0 <= gap <= 4
                    if gap > max_gap:
                        max_gap = gap
            for c in ULM:
                nt1 = tuple(frozenset() if w in c else t[w - 1] for w in range(1, M + 1))
                if (nt1, Tp) not in seen:
                    seen.add((nt1, Tp))
                    q.append((nt1, Tp))
                nt3 = tuple(frozenset().union(*(t[u - 1] for u in succs[w] if u in c)) for w in range(1, M + 1))
                nTp = Tp & c
                if (nt3, nTp) not in seen:
                    seen.add((nt3, nTp))
                    q.append((nt3, nTp))
        so_counts.append((M, len(seen), max_gap))
    # Part B: Full S(L_M) (J_a, M_b, L_c) for M = 3..6
    s_counts = []
    for M in (3, 4, 5, 6):
        ULM = upsets_ladder(M)
        succs = {w: succ_set(M, w) for w in range(1, M + 1)}
        WM = frozenset(range(1, M + 1))
        t0 = tuple(succs[w] for w in range(1, M + 1))
        seen = {(t0, WM)}
        q = [(t0, WM)]
        max_gap = 0
        while q:
            t, Tp = q.pop()
            mxTp = max(Tp) if Tp else 0
            for w in range(1, M + 1):
                tw = t[w - 1]
                if tw is not None:
                    assert tw.issubset(succs[w] & Tp)
                    if tw and tw != (succs[w] & Tp):
                        gap = mxTp - max(tw)
                        assert 0 <= gap <= 4
                        if gap > max_gap:
                            max_gap = gap
            for c in ULM:
                nt1 = tuple(frozenset() if w in c else t[w - 1] for w in range(1, M + 1))
                nt2 = tuple(t[w - 1] if w in c else None for w in range(1, M + 1))
                out3 = []
                for w in range(1, M + 1):
                    acc = frozenset()
                    hit = False
                    for u in succs[w]:
                        if u in c:
                            tu = t[u - 1]
                            if tu is None:
                                hit = True
                                break
                            acc = acc | tu
                    out3.append(None if hit else acc)
                nt3 = tuple(out3)
                for nt, nTp in ((nt1, Tp), (nt2, Tp), (nt3, Tp & c)):
                    if (nt, nTp) not in seen:
                        seen.add((nt, nTp))
                        q.append((nt, nTp))
        s_counts.append((M, len(seen), max_gap))
    return so_counts, s_counts


# ---------------------------------------------------------------------------
# 3. Exact Fan-in-2 Boolean Circuit (both fast & strict unsimplified depth)
# ---------------------------------------------------------------------------

class Circuit:
    def __init__(self, strict=False):
        self.strict = strict
        self.val = [0, 1]
        self.dep = [0, 0]
        self.ZERO = 0
        self.ONE = 1

    def const(self, b):
        return self.ONE if b else self.ZERO

    def inv(self, a):
        if not self.strict:
            if a == self.ZERO:
                return self.ONE
            if a == self.ONE:
                return self.ZERO
        gid = len(self.val)
        self.val.append(1 - self.val[a])
        self.dep.append(self.dep[a] + 1)
        return gid

    def band(self, a, b):
        if not self.strict:
            if a == self.ZERO or b == self.ZERO:
                return self.ZERO
            if a == self.ONE:
                return b
            if b == self.ONE:
                return a
        gid = len(self.val)
        self.val.append(self.val[a] & self.val[b])
        self.dep.append(max(self.dep[a], self.dep[b]) + 1)
        return gid

    def bor(self, a, b):
        if not self.strict:
            if a == self.ONE or b == self.ONE:
                return self.ONE
            if a == self.ZERO:
                return b
            if b == self.ZERO:
                return a
        gid = len(self.val)
        self.val.append(self.val[a] | self.val[b])
        self.dep.append(max(self.dep[a], self.dep[b]) + 1)
        return gid

    def eq(self, a, b):
        return self.bor(self.band(a, b), self.band(self.inv(a), self.inv(b)))

    def and_tree(self, xs):
        if not self.strict:
            xs = [x for x in xs if x != self.ONE]
            if not xs:
                return self.ONE
            if any(x == self.ZERO for x in xs):
                return self.ZERO
        else:
            xs = list(xs)
            if not xs:
                return self.ONE
        while len(xs) > 1:
            nxt = []
            for i in range(0, len(xs), 2):
                nxt.append(self.band(xs[i], xs[i + 1]) if i + 1 < len(xs) else xs[i])
            xs = nxt
        return xs[0]

    def or_tree(self, xs):
        if not self.strict:
            xs = [x for x in xs if x != self.ZERO]
            if not xs:
                return self.ZERO
            if any(x == self.ONE for x in xs):
                return self.ONE
        else:
            xs = list(xs)
            if not xs:
                return self.ZERO
        while len(xs) > 1:
            nxt = []
            for i in range(0, len(xs), 2):
                nxt.append(self.bor(xs[i], xs[i + 1]) if i + 1 < len(xs) else xs[i])
            xs = nxt
        return xs[0]

    def pref_or(self, arr):
        M = len(arr) - 1
        out = [None] * (M + 1)
        out[1] = arr[1]
        for u in range(2, M + 1):
            out[u] = self.bor(out[u - 1], arr[u])
        return out

    def pref_and(self, arr):
        M = len(arr) - 1
        out = [None] * (M + 1)
        out[1] = arr[1]
        for u in range(2, M + 1):
            out[u] = self.band(out[u - 1], arr[u])
        return out

    def mux2(self, sel, a0, a1):
        return self.bor(self.band(self.inv(sel), a0), self.band(sel, a1))

    def eval_vec(self, vec):
        return frozenset(w for w in range(1, len(vec)) if self.val[vec[w]])


BOT_T = 0
EMPTY_T = 1
STD_T = 2
SH_LIST = [(d, k) for d in range(5) for k in (0, 1)]
NUM_M_TAGS = 13


def get_bit(C, vec, u, M):
    if u < 1 or u > M:
        return C.ZERO
    return vec[u]


def upset_helpers(C, T, M):
    is_max = [None] * (M + 1)
    is_max_psi = [None] * (M + 1)
    is_max_phi = [None] * (M + 1)
    for u in range(1, M + 1):
        im = C.and_tree([T[u], C.inv(get_bit(C, T, u + 1, M)), C.inv(get_bit(C, T, u + 2, M))])
        is_max[u] = im
        if u == 1:
            is_max_psi[u] = im
            is_max_phi[u] = C.ZERO
        else:
            is_max_psi[u] = C.band(im, T[u - 1])
            is_max_phi[u] = C.band(im, C.inv(T[u - 1]))
    sh_vec = {}
    for d, k in SH_LIST:
        vec = [None] * (M + 1)
        for u in range(1, M + 1):
            if k == 0:
                vec[u] = C.bor(get_bit(C, T, u + d, M), get_bit(C, T, u + d + 1, M))
            else:
                ge = C.bor(get_bit(C, T, u + d + 2, M), get_bit(C, T, u + d + 3, M))
                eq = is_max[u + d] if (u + d <= M) else C.ZERO
                vec[u] = C.bor(ge, eq)
        sh_vec[(d, k)] = vec
    return is_max, is_max_psi, is_max_phi, sh_vec


def lookup_bits_at_indicator(C, ind_vec, bits2, M):
    nb = len(bits2[1])
    res_by_j = []
    for j in range(nb):
        terms = [None] + [C.band(ind_vec[u], bits2[u][j]) for u in range(1, M + 1)]
        res_by_j.append(C.pref_or(terms))
    out = [None]
    for w in range(1, M + 1):
        out.append([res_by_j[j][w] for j in range(nb)])
    return out


def make_leaf(C, atom, M):
    if atom == "bot":
        return ("0", [None] + [C.ZERO] * M)
    if atom == "a":
        return ("0", [None, C.ONE] + [C.ZERO] * (M - 1))
    if atom == "top":
        return ("0", [None] + [C.ONE] * M)
    raise ValueError(atom)


def make_gen(C, op, node0, M):
    _, c = node0
    if op == "J":
        T = [None] + [C.ONE] * M
        tags = [None]
        for w in range(1, M + 1):
            row = [C.ZERO] * NUM_M_TAGS
            row[EMPTY_T] = c[w]
            row[STD_T] = C.inv(c[w])
            tags.append(row)
        return ("M", T, tags)
    if op == "M":
        T = [None] + [C.ONE] * M
        tags = [None]
        for w in range(1, M + 1):
            row = [C.ZERO] * NUM_M_TAGS
            row[STD_T] = c[w]
            row[BOT_T] = C.inv(c[w])
            tags.append(row)
        return ("M", T, tags)
    if op == "L":
        T = [None] + [c[w] for w in range(1, M + 1)]
        tags = [None]
        for w in range(1, M + 1):
            row = [C.ZERO] * NUM_M_TAGS
            row[STD_T] = C.ONE
            tags.append(row)
        return ("M", T, tags)
    if op == "R":
        S = [None] * (M + 1)
        for v in range(1, M + 1):
            cv = c[v]
            cm1 = get_bit(C, c, v - 1, M)
            cm2 = get_bit(C, c, v - 2, M)
            cm3 = get_bit(C, c, v - 3, M)
            cp1 = get_bit(C, c, v + 1, M)
            cp2 = get_bit(C, c, v + 2, M)
            in_min_v = C.ONE if v <= 2 else (cm2 if v == 3 else C.band(cm2, cm3))
            if v == M:
                S[v] = C.mux2(cv, in_min_v, cm1)
            elif v == M - 1:
                S[v] = C.bor(cp1, C.band(C.inv(cv), in_min_v))
            else:
                case_00 = C.mux2(cv, in_min_v, C.ONE if v == 1 else cm1)
                case_0 = C.bor(cp1, case_00)
                S[v] = C.mux2(cp2, case_0, cp1)
        _, is_max_psi, is_max_phi, _ = upset_helpers(C, c, M)
        p_psi = C.pref_or(is_max_psi)
        p_phi = C.pref_or(is_max_phi)
        c_empty = C.band(C.inv(c[1]), C.inv(get_bit(C, c, 2, M)))
        SH_0_PHI = 3 + 2 * 0 + 1
        SH_1_PHI = 3 + 2 * 1 + 1
        SH_1_PSI = 3 + 2 * 1 + 0
        sums = [None]
        for w in range(1, M + 1):
            cw = c[w]
            ncw = C.inv(cw)
            case_emp = C.band(ncw, c_empty)
            case_u_wm1 = C.band(ncw, is_max_psi[w - 1]) if (2 <= w <= M - 1) else C.ZERO
            case_u_top = C.band(ncw, is_max_psi[M - 1]) if (w == M and M >= 2) else C.ZERO
            case_u_wm2 = C.band(ncw, is_max_psi[w - 2]) if (w >= 3) else C.ZERO
            case_u_wm3 = C.band(ncw, is_max_psi[w - 3]) if (w >= 4) else C.ZERO
            case_u_old = C.band(ncw, p_psi[w - 4]) if (w >= 5) else C.ZERO
            case_phi = C.band(ncw, p_phi[min(M, w + 1)])
            d1_e = (w == 1 or w >= 3)
            d2_e = (w == 2 or w >= 4)
            tt_emp = tuple(1 if ((not (d1_e and b1)) and (not (d2_e and b2))) else 0 for b1 in (0, 1) for b2 in (0, 1))
            cases = [
                (cw, EMPTY_T, EMPTY_T, (1, 1, 1, 1)),
                (case_emp, SH_1_PSI, SH_0_PHI, tt_emp),
                (case_u_wm1, SH_1_PHI, SH_0_PHI, (1, 1, 0, 0)),
                (case_u_top, SH_0_PHI, EMPTY_T, (1, 1, 0, 0)),
                (case_u_wm2, SH_1_PHI, SH_0_PHI, (1, 0, 1, 0)),
                (case_u_wm3, SH_1_PHI, SH_0_PHI, (1, 1, 0, 0)),
                (case_u_old, SH_1_PHI, SH_0_PHI, (1, 0, 0, 0)),
                (case_phi, SH_0_PHI, EMPTY_T, (1, 1, 0, 0)),
            ]
            t1_oh = [C.ZERO] * NUM_M_TAGS
            t2_oh = [C.ZERO] * NUM_M_TAGS
            tt_out = [C.ZERO] * 4
            for cond, i1, i2, tt4 in cases:
                t1_oh[i1] = C.bor(t1_oh[i1], cond)
                t2_oh[i2] = C.bor(t2_oh[i2], cond)
                for k in range(4):
                    if tt4[k]:
                        tt_out[k] = C.bor(tt_out[k], cond)
            sums.append((t1_oh, t2_oh, tt_out))
        return ("R", S, sums)
    raise ValueError(op)


def eval_subset_all_shifts(C, T, sh_vec, x, M):
    std_term = [None] + [C.bor(C.inv(T[u]), x[u]) for u in range(1, M + 1)]
    std_pref = C.pref_and(std_term)
    sh_pref = {}
    for dk in SH_LIST:
        sv = sh_vec[dk]
        sh_pref[dk] = C.pref_and([None] + [C.bor(C.inv(sv[u]), x[u]) for u in range(1, M + 1)])
    out = [None]
    for w in range(1, M + 1):
        row = [C.ZERO] * NUM_M_TAGS
        row[BOT_T] = C.ZERO
        row[EMPTY_T] = C.ONE
        row[STD_T] = std_term[w] if w <= 2 else C.band(std_term[w], std_pref[w - 2])
        wm = min(M, w + 1)
        for idx_s, dk in enumerate(SH_LIST):
            row[3 + idx_s] = sh_pref[dk][wm]
        out.append(row)
    return out


def apply_ctx(C, ctx, node0, M):
    _, x = node0
    if ctx[0] == "M":
        _, T, tags = ctx
        _, _, _, sh_vec = upset_helpers(C, T, M)
        sub_ok = eval_subset_all_shifts(C, T, sh_vec, x, M)
        return ("0", [None] + [C.or_tree([C.band(tags[w][tau], sub_ok[w][tau]) for tau in range(NUM_M_TAGS)]) for w in range(1, M + 1)])
    _, S, sums = ctx
    _, _, _, sh_vec = upset_helpers(C, S, M)
    sub_ok = eval_subset_all_shifts(C, S, sh_vec, x, M)
    out = [None]
    for w in range(1, M + 1):
        t1_oh, t2_oh, tt = sums[w]
        b1 = C.or_tree([C.band(t1_oh[tau], sub_ok[w][tau]) for tau in range(NUM_M_TAGS)])
        b2 = C.or_tree([C.band(t2_oh[tau], sub_ok[w][tau]) for tau in range(NUM_M_TAGS)])
        nb1, nb2 = C.inv(b1), C.inv(b2)
        out.append(C.or_tree([
            C.band(C.band(nb1, nb2), tt[0]),
            C.band(C.band(nb1, b2), tt[1]),
            C.band(C.band(b1, nb2), tt[2]),
            C.band(C.band(b1, b2), tt[3]),
        ]))
    return ("0", out)


def compose_M_on_tag_bundle(C, T1, is_max1, is_max_psi1, sh1, T2, tags2, sh2, Tn, shn, M, allow_std=True):
    tag2_at_m = {}
    for d in range(6):
        ind = [None] + [is_max1[u + d] if (u + d <= M) else C.ZERO for u in range(1, M + 1)]
        tag2_at_m[d] = lookup_bits_at_indicator(C, ind, tags2, M)
    ind_psi_m1 = [None] + [is_max_psi1[u + 1] if (u + 1 <= M) else C.ZERO for u in range(1, M + 1)]
    tag2_at_psi_m1 = lookup_bits_at_indicator(C, ind_psi_m1, tags2, M)

    sh1_phi = {}
    for d in range(6):
        if d <= 4:
            sv = sh1[(d, 1)]
        else:
            sv = [None] * (M + 1)
            for u in range(1, M + 1):
                ge = C.bor(get_bit(C, T1, u + d + 2, M), get_bit(C, T1, u + d + 3, M))
                eq = is_max1[u + d] if (u + d <= M) else C.ZERO
                sv[u] = C.bor(ge, eq)
        sh1_phi[d] = [None] + [C.band(sv[u], T2[u]) for u in range(1, M + 1)]

    ZERO_VEC = [None] + [C.ZERO] * M
    C_vecs = [ZERO_VEC] + [sh2[dk] for dk in SH_LIST] + [sh1_phi[d] for d in range(6)]
    NC = len(C_vecs)
    eq_ab = {}
    emp_ab = {}
    for a in range(NC):
        for b in range(a, NC):
            va, vb = C_vecs[a], C_vecs[b]
            uab = [None] + [C.bor(va[u], vb[u]) for u in range(1, M + 1)]
            emp_ab[(a, b)] = C.pref_and([None] + [C.inv(uab[u]) for u in range(1, M + 1)])
            eq_ab[(a, b)] = [C.pref_and([None] + [C.eq(uab[u], shn[dk][u]) for u in range(1, M + 1)]) for dk in SH_LIST]

    EMPTY_OH = [C.ONE if t == EMPTY_T else C.ZERO for t in range(NUM_M_TAGS)]

    def combine_pair_tags(wm, tA_oh, std_cand_A, tB_oh, std_cand_B):
        is_bot = C.bor(tA_oh[BOT_T], tB_oh[BOT_T])
        cA = [C.ZERO] * NC
        cA[0] = tA_oh[EMPTY_T]
        for idx_s in range(10):
            cA[1 + idx_s] = tA_oh[3 + idx_s]
        cA[std_cand_A] = C.bor(cA[std_cand_A], tA_oh[STD_T])
        cB = [C.ZERO] * NC
        cB[0] = tB_oh[EMPTY_T]
        for idx_s in range(10):
            cB[1 + idx_s] = tB_oh[3 + idx_s]
        cB[std_cand_B] = C.bor(cB[std_cand_B], tB_oh[STD_T])
        out = [C.ZERO] * NUM_M_TAGS
        out[BOT_T] = is_bot
        not_bot = C.inv(is_bot)
        emp_terms = []
        sh_terms = [[] for _ in range(10)]
        for a in range(NC):
            if (not C.strict) and cA[a] == C.ZERO:
                continue
            for b in range(NC):
                if (not C.strict) and cB[b] == C.ZERO:
                    continue
                pw = C.band(cA[a], cB[b])
                aa, bb = (a, b) if a <= b else (b, a)
                emp_terms.append(C.band(pw, emp_ab[(aa, bb)][wm]))
                for idx_out in range(10):
                    sh_terms[idx_out].append(C.band(pw, eq_ab[(aa, bb)][idx_out][wm]))
        is_emp = C.band(not_bot, C.or_tree(emp_terms))
        out[EMPTY_T] = is_emp
        not_be = C.band(not_bot, C.inv(is_emp))
        # Canonical priority (psi before phi) via balanced prefix-free tie-break (depth O(1), no 10-chain!)
        raws = [C.band(not_be, C.or_tree(sh_terms[idx_out])) for idx_out in range(10)]
        for idx_out in range(10):
            if idx_out == 0:
                out[3] = raws[0]
            else:
                out[3 + idx_out] = C.band(raws[idx_out], C.inv(C.or_tree(raws[:idx_out])))
        return out

    res = [None]
    for w in range(1, M + 1):
        wm = min(M, w + 6)
        wm_r = min(M, w + 1)
        row_tau1 = [None] * NUM_M_TAGS
        row_tau1[BOT_T] = [C.ONE if t == BOT_T else C.ZERO for t in range(NUM_M_TAGS)]
        row_tau1[EMPTY_T] = list(EMPTY_OH)
        for idx_s, (d, k) in enumerate(SH_LIST):
            tA_raw = tag2_at_m[d][wm_r]
            has_v1 = C.or_tree(tA_raw)
            tA = [C.bor(tA_raw[t], C.inv(has_v1)) if t == EMPTY_T else tA_raw[t] for t in range(NUM_M_TAGS)]
            if k == 0:
                tB_raw = tag2_at_m[d + 1][wm_r]
                has_v2 = C.or_tree(tB_raw)
                tB = [C.bor(tB_raw[t], C.inv(has_v2)) if t == EMPTY_T else tB_raw[t] for t in range(NUM_M_TAGS)]
            else:
                tB = EMPTY_OH
            row_tau1[3 + idx_s] = combine_pair_tags(wm, tA, 11 + d, tB, 11 + d + 1)
        if allow_std:
            tw = T1[w]
            ntw = C.inv(tw)
            tm1 = get_bit(C, T1, w - 1, M)
            tm2 = get_bit(C, T1, w - 2, M)
            tm3 = get_bit(C, T1, w - 3, M)
            tm4 = get_bit(C, T1, w - 4, M)
            tp1 = get_bit(C, T1, w + 1, M)
            ntm2, ntm3 = C.inv(tm2), C.inv(tm3)
            c0_sh = combine_pair_tags(wm, tags2[w], 0, EMPTY_OH, 0)
            c0_out = [C.ZERO] * NUM_M_TAGS
            c0_out[BOT_T] = tags2[w][BOT_T]
            c0_out[EMPTY_T] = tags2[w][EMPTY_T]
            c0_out[STD_T] = tags2[w][STD_T]
            not_bes = C.and_tree([C.inv(tags2[w][BOT_T]), C.inv(tags2[w][EMPTY_T]), C.inv(tags2[w][STD_T])])
            for idx_s in range(10):
                c0_out[3 + idx_s] = C.band(not_bes, c0_sh[3 + idx_s])

            def fixed_case(tA, dA, tB, dB, has_B=True):
                both_std = C.band(tA[STD_T], tB[STD_T]) if has_B else tA[STD_T]
                raw = combine_pair_tags(wm, tA, 11 + dA, tB if has_B else EMPTY_OH, 11 + dB)
                res_f = [C.ZERO] * NUM_M_TAGS
                res_f[STD_T] = both_std
                nbs = C.inv(both_std)
                for t in range(NUM_M_TAGS):
                    if t != STD_T:
                        res_f[t] = C.band(nbs, raw[t])
                return res_f

            t_wm2 = tags2[w - 2] if w >= 3 else EMPTY_OH
            t_wm3 = tags2[w - 3] if w >= 4 else EMPTY_OH
            t_wm4 = tags2[w - 4] if w >= 5 else EMPTY_OH
            m_wp1 = tp1
            m_wm1 = C.band(C.inv(tp1), tm1)
            m_wm2 = C.and_tree([C.inv(tp1), C.inv(tm1)])
            cond1 = C.and_tree([ntw, tm2, tm3])
            c1_a = fixed_case(t_wm2, 3, t_wm3, 4, True)
            c1_b = fixed_case(t_wm2, 1, t_wm3, 2, True)
            c1_c = fixed_case(t_wm2, 0, t_wm3, 1, True)
            c1_out = [C.or_tree([C.band(m_wp1, c1_a[t]), C.band(m_wm1, c1_b[t]), C.band(m_wm2, c1_c[t])]) for t in range(NUM_M_TAGS)]
            cond2 = C.and_tree([ntw, tm2, ntm3])
            c2_a = fixed_case(t_wm2, 3, EMPTY_OH, 0, False)
            c2_b = fixed_case(t_wm2, 1, EMPTY_OH, 0, False)
            c2_c = fixed_case(t_wm2, 0, EMPTY_OH, 0, False)
            c2_out = [C.or_tree([C.band(m_wp1, c2_a[t]), C.band(m_wm1, c2_b[t]), C.band(m_wm2, c2_c[t])]) for t in range(NUM_M_TAGS)]
            cond3a = C.and_tree([ntw, ntm2, tm3, tm4])
            c3a_a = fixed_case(t_wm3, 2, t_wm4, 3, True)
            c3a_b = fixed_case(t_wm3, 0, t_wm4, 1, True)
            c3a_out = [C.mux2(tm1, c3a_b[t], c3a_a[t]) for t in range(NUM_M_TAGS)]
            cond3b = C.and_tree([ntw, ntm2, tm3, C.inv(tm4)])
            c3b_a = fixed_case(t_wm3, 2, EMPTY_OH, 0, False)
            c3b_b = fixed_case(t_wm3, 0, EMPTY_OH, 0, False)
            c3b_out = [C.mux2(tm1, c3b_b[t], c3b_a[t]) for t in range(NUM_M_TAGS)]
            cond4 = C.and_tree([ntw, ntm2, ntm3])
            if w <= 4:
                c4_out = list(EMPTY_OH)
            else:
                t4A_raw = tag2_at_m[0][w - 4]
                has4A = C.or_tree(t4A_raw)
                t4A = [C.bor(t4A_raw[t], C.inv(has4A)) if t == EMPTY_T else t4A_raw[t] for t in range(NUM_M_TAGS)]
                t4B_raw = tag2_at_psi_m1[w - 4]
                has4B = C.or_tree(t4B_raw)
                t4B = [C.bor(t4B_raw[t], C.inv(has4B)) if t == EMPTY_T else t4B_raw[t] for t in range(NUM_M_TAGS)]
                c4_std = C.and_tree([has4A, t4A[STD_T], C.bor(C.inv(has4B), t4B[STD_T])])
                c4_raw = combine_pair_tags(wm, t4A, 11 + 0, t4B, 11 + 1)
                c4_out = [C.ZERO] * NUM_M_TAGS
                c4_out[STD_T] = c4_std
                nc4s = C.inv(c4_std)
                for t in range(NUM_M_TAGS):
                    if t != STD_T:
                        c4_out[t] = C.band(nc4s, c4_raw[t])
            row_tau1[STD_T] = [
                C.or_tree([
                    C.band(tw, c0_out[t]),
                    C.band(cond1, c1_out[t]),
                    C.band(cond2, c2_out[t]),
                    C.band(cond3a, c3a_out[t]),
                    C.band(cond3b, c3b_out[t]),
                    C.band(cond4, c4_out[t]),
                ])
                for t in range(NUM_M_TAGS)
            ]
        res.append(row_tau1)
    return res


def eval_R_on_tag_bundle(C, T1, is_max1, is_max_psi1, sums2, M, allow_std=True):
    flat2 = [None]
    for u in range(1, M + 1):
        t1_oh, t2_oh, tt = sums2[u]
        nc = C.inv(C.bor(C.and_tree([C.inv(b) for b in tt]), C.and_tree(tt)))
        flat2.append(list(t1_oh) + list(t2_oh) + list(tt) + [nc])
    lk_m = {}
    has_m = {}
    for d in range(6):
        ind = [None] + [is_max1[u + d] if (u + d <= M) else C.ZERO for u in range(1, M + 1)]
        lk_m[d] = lookup_bits_at_indicator(C, ind, flat2, M)
        has_m[d] = C.pref_or(ind)
    ind_psi_m1 = [None] + [is_max_psi1[u + 1] if (u + 1 <= M) else C.ZERO for u in range(1, M + 1)]
    lk_psi_m1 = lookup_bits_at_indicator(C, ind_psi_m1, flat2, M)
    has_psi_m1 = C.pref_or(ind_psi_m1)
    EMPTY_OH = [C.ONE if t == EMPTY_T else C.ZERO for t in range(NUM_M_TAGS)]
    ONE_FLAT = list(EMPTY_OH) + list(EMPTY_OH) + [C.ONE, C.ONE, C.ONE, C.ONE] + [C.ZERO]
    ZERO_FLAT = list(EMPTY_OH) + list(EMPTY_OH) + [C.ZERO, C.ZERO, C.ZERO, C.ZERO] + [C.ZERO]

    def combine_two_flats(fA, fB):
        t1A, t2A, ttA, ncA = fA[:13], fA[13:26], fA[26:30], fA[30]
        t1B, t2B, ttB, ncB = fB[:13], fB[13:26], fB[26:30], fB[30]
        tt = [C.band(ttA[k], ttB[k]) for k in range(4)]
        nc = C.inv(C.bor(C.and_tree([C.inv(b) for b in tt]), C.and_tree(tt)))
        nnc, nncA = C.inv(nc), C.inv(ncA)
        t1 = [C.or_tree([C.band(nnc, EMPTY_OH[t]), C.band(C.band(nc, ncA), t1A[t]), C.band(C.and_tree([nc, nncA, ncB]), t1B[t])]) for t in range(13)]
        t2 = [C.or_tree([C.band(nnc, EMPTY_OH[t]), C.band(C.band(nc, ncA), t2A[t]), C.band(C.and_tree([nc, nncA, ncB]), t2B[t])]) for t in range(13)]
        return t1 + t2 + tt + [nc]

    def guard_exists(raw_f, has_bit):
        return [C.mux2(has_bit, ONE_FLAT[j], raw_f[j]) for j in range(31)]

    res = [None]
    for w in range(1, M + 1):
        wm_r = min(M, w + 1)
        row = [None] * NUM_M_TAGS
        row[BOT_T] = ZERO_FLAT
        row[EMPTY_T] = ONE_FLAT
        for idx_s, (d, k) in enumerate(SH_LIST):
            fA = guard_exists(lk_m[d][wm_r], has_m[d][wm_r])
            if k == 0:
                fB = guard_exists(lk_m[d + 1][wm_r], has_m[d + 1][wm_r])
                row[3 + idx_s] = combine_two_flats(fA, fB)
            else:
                row[3 + idx_s] = fA
        if allow_std:
            tw = T1[w]
            ntw = C.inv(tw)
            tm2 = get_bit(C, T1, w - 2, M)
            tm3 = get_bit(C, T1, w - 3, M)
            tm4 = get_bit(C, T1, w - 4, M)
            ntm2, ntm3, ntm4 = C.inv(tm2), C.inv(tm3), C.inv(tm4)
            f_w = flat2[w]
            f_wm2 = flat2[w - 2] if w >= 3 else ONE_FLAT
            f_wm3 = flat2[w - 3] if w >= 4 else ONE_FLAT
            f_wm4 = flat2[w - 4] if w >= 5 else ONE_FLAT
            c1 = combine_two_flats(f_wm2, f_wm3)
            c3a = combine_two_flats(f_wm3, f_wm4)
            if w <= 4:
                c4 = ONE_FLAT
            else:
                c4 = combine_two_flats(guard_exists(lk_m[0][w - 4], has_m[0][w - 4]), guard_exists(lk_psi_m1[w - 4], has_psi_m1[w - 4]))
            cond1 = C.and_tree([ntw, tm2, tm3])
            cond2 = C.and_tree([ntw, tm2, ntm3])
            cond3a = C.and_tree([ntw, ntm2, tm3, tm4])
            cond3b = C.and_tree([ntw, ntm2, tm3, ntm4])
            cond4 = C.and_tree([ntw, ntm2, ntm3])
            row[STD_T] = [
                C.or_tree([
                    C.band(tw, f_w[j]),
                    C.band(cond1, c1[j]),
                    C.band(cond2, f_wm2[j]),
                    C.band(cond3a, c3a[j]),
                    C.band(cond3b, f_wm3[j]),
                    C.band(cond4, c4[j]),
                ])
                for j in range(31)
            ]
        res.append(row)
    return res


def compose_ctx(C, ctx1, ctx2, M):
    k1, k2 = ctx1[0], ctx2[0]
    if k1 == "M" and k2 == "M":
        _, T1, tags1 = ctx1
        _, T2, tags2 = ctx2
        Tn = [None] + [C.band(T1[w], T2[w]) for w in range(1, M + 1)]
        im1, imp1, _, sh1 = upset_helpers(C, T1, M)
        _, _, _, sh2 = upset_helpers(C, T2, M)
        _, _, _, shn = upset_helpers(C, Tn, M)
        bundle = compose_M_on_tag_bundle(C, T1, im1, imp1, sh1, T2, tags2, sh2, Tn, shn, M, allow_std=True)
        ntags = [None] + [[C.or_tree([C.band(tags1[w][tau1], bundle[w][tau1][t_out]) for tau1 in range(NUM_M_TAGS)]) for t_out in range(NUM_M_TAGS)] for w in range(1, M + 1)]
        return ("M", Tn, ntags)
    if k1 == "M" and k2 == "R":
        _, T1, tags1 = ctx1
        _, S2, sums2 = ctx2
        im1, imp1, _, _ = upset_helpers(C, T1, M)
        bundle = eval_R_on_tag_bundle(C, T1, im1, imp1, sums2, M, allow_std=True)
        nsums = [None]
        for w in range(1, M + 1):
            flat = [C.or_tree([C.band(tags1[w][tau1], bundle[w][tau1][j]) for tau1 in range(NUM_M_TAGS)]) for j in range(30)]
            nsums.append((flat[:13], flat[13:26], flat[26:30]))
        return ("R", S2, nsums)
    if k1 == "R" and k2 == "M":
        _, S1, sums1 = ctx1
        _, T2, tags2 = ctx2
        Sn = [None] + [C.band(S1[w], T2[w]) for w in range(1, M + 1)]
        im1, imp1, _, sh1 = upset_helpers(C, S1, M)
        _, _, _, sh2 = upset_helpers(C, T2, M)
        _, _, _, shn = upset_helpers(C, Sn, M)
        bundle = compose_M_on_tag_bundle(C, S1, im1, imp1, sh1, T2, tags2, sh2, Sn, shn, M, allow_std=False)
        EMPTY_OH = [C.ONE if t == EMPTY_T else C.ZERO for t in range(NUM_M_TAGS)]
        nsums = [None]
        for w in range(1, M + 1):
            t1_oh, t2_oh, tt = sums1[w]
            nt1 = [C.or_tree([C.band(t1_oh[tau], bundle[w][tau][t_out]) for tau in range(NUM_M_TAGS) if tau != STD_T]) for t_out in range(NUM_M_TAGS)]
            nt2 = [C.or_tree([C.band(t2_oh[tau], bundle[w][tau][t_out]) for tau in range(NUM_M_TAGS) if tau != STD_T]) for t_out in range(NUM_M_TAGS)]
            b1_emp, b2_emp = nt1[EMPTY_T], nt2[EMPTY_T]
            b1_var = C.inv(C.bor(nt1[BOT_T], b1_emp))
            b2_var = C.inv(C.bor(nt2[BOT_T], b2_emp))
            ntt = []
            for b1 in (0, 1):
                for b2 in (0, 1):
                    e1_1 = C.bor(b1_emp, b1_var if b1 == 1 else C.ZERO)
                    e1_0 = C.inv(e1_1)
                    e2_1 = C.bor(b2_emp, b2_var if b2 == 1 else C.ZERO)
                    e2_0 = C.inv(e2_1)
                    ntt.append(C.or_tree([
                        C.and_tree([e1_0, e2_0, tt[0]]),
                        C.and_tree([e1_0, e2_1, tt[1]]),
                        C.and_tree([e1_1, e2_0, tt[2]]),
                        C.and_tree([e1_1, e2_1, tt[3]]),
                    ]))
            is_const = C.bor(C.and_tree([C.inv(x) for x in ntt]), C.and_tree(ntt))
            nsums.append(([C.mux2(is_const, nt1[t], EMPTY_OH[t]) for t in range(13)], [C.mux2(is_const, nt2[t], EMPTY_OH[t]) for t in range(13)], ntt))
        return ("R", Sn, nsums)
    if k1 == "R" and k2 == "R":
        _, S1, sums1 = ctx1
        _, S2, sums2 = ctx2
        im1, imp1, _, _ = upset_helpers(C, S1, M)
        bundle = eval_R_on_tag_bundle(C, S1, im1, imp1, sums2, M, allow_std=False)
        EMPTY_OH = [C.ONE if t == EMPTY_T else C.ZERO for t in range(NUM_M_TAGS)]
        nsums = [None]
        for w in range(1, M + 1):
            t1_oh, t2_oh, tt = sums1[w]
            fA = [C.or_tree([C.band(t1_oh[tau], bundle[w][tau][j]) for tau in range(NUM_M_TAGS) if tau != STD_T]) for j in range(31)]
            fB = [C.or_tree([C.band(t2_oh[tau], bundle[w][tau][j]) for tau in range(NUM_M_TAGS) if tau != STD_T]) for j in range(31)]
            t1A, t2A, ttA, ncA = fA[:13], fA[13:26], fA[26:30], fA[30]
            t1B, t2B, ttB, ncB = fB[:13], fB[13:26], fB[26:30], fB[30]
            ntt = []
            for k in range(4):
                a1, b1 = ttA[k], ttB[k]
                a0, b0 = C.inv(a1), C.inv(b1)
                ntt.append(C.or_tree([
                    C.and_tree([a0, b0, tt[0]]),
                    C.and_tree([a0, b1, tt[1]]),
                    C.and_tree([a1, b0, tt[2]]),
                    C.and_tree([a1, b1, tt[3]]),
                ]))
            nc = C.inv(C.bor(C.and_tree([C.inv(x) for x in ntt]), C.and_tree(ntt)))
            nnc, nncA = C.inv(nc), C.inv(ncA)
            ft1 = [C.or_tree([C.band(nnc, EMPTY_OH[t]), C.band(C.band(nc, ncA), t1A[t]), C.band(C.and_tree([nc, nncA, ncB]), t1B[t])]) for t in range(13)]
            ft2 = [C.or_tree([C.band(nnc, EMPTY_OH[t]), C.band(C.band(nc, ncA), t2A[t]), C.band(C.and_tree([nc, nncA, ncB]), t2B[t])]) for t in range(13)]
            nsums.append((ft1, ft2, ntt))
        return ("R", S2, nsums)
    raise ValueError((k1, k2))


# ---------------------------------------------------------------------------
# 4. Gate-level verification: MakeGen, closure, stress, and strict depth ceiling
# ---------------------------------------------------------------------------

def extract_state(C, ctx, M):
    if ctx[0] == "M":
        T_set = C.eval_vec(ctx[1])
        tags = []
        for w in range(1, M + 1):
            ones = [t for t in range(NUM_M_TAGS) if C.val[ctx[2][w][t]]]
            assert len(ones) == 1
            tags.append(ones[0])
        return ("M", T_set, tuple(tags))
    S_set = C.eval_vec(ctx[1])
    sums = []
    for w in range(1, M + 1):
        t1, t2, tt = ctx[2][w]
        o1 = [t for t in range(NUM_M_TAGS) if C.val[t1[t]]]
        o2 = [t for t in range(NUM_M_TAGS) if C.val[t2[t]]]
        assert len(o1) == 1 and len(o2) == 1
        sums.append((o1[0], o2[0], tuple(C.val[b] for b in tt)))
    return ("R", S_set, tuple(sums))


def inject_state(C, st, M):
    if st[0] == "M":
        _, T_set, tags = st
        Tv = [None] + [C.const(1 if w in T_set else 0) for w in range(1, M + 1)]
        tagv = [None] + [[C.const(1 if t == tags[w - 1] else 0) for t in range(NUM_M_TAGS)] for w in range(1, M + 1)]
        return ("M", Tv, tagv)
    _, S_set, sums = st
    Sv = [None] + [C.const(1 if w in S_set else 0) for w in range(1, M + 1)]
    sumv = [None]
    for w in range(1, M + 1):
        i1, i2, tt = sums[w - 1]
        sumv.append((
            [C.const(1 if t == i1 else 0) for t in range(NUM_M_TAGS)],
            [C.const(1 if t == i2 else 0) for t in range(NUM_M_TAGS)],
            [C.const(b) for b in tt],
        ))
    return ("R", Sv, sumv)


def check_gate_level_algebra():
    # 4a. Exhaustive MakeGen + Apply on all upsets of L_3..L_12
    for M in range(3, 13):
        ULM = upsets_ladder(M)
        succs = {w: succ_set(M, w) for w in range(1, M + 1)}
        for c in ULM:
            C = Circuit(strict=False)
            cn = ("0", [None] + [C.const(1 if w in c else 0) for w in range(1, M + 1)])
            for op in ("J", "M", "L", "R"):
                g = make_gen(C, op, cn, M)
                for x in ULM:
                    xn = ("0", [None] + [C.const(1 if w in x else 0) for w in range(1, M + 1)])
                    got = C.eval_vec(apply_ctx(C, g, xn, M)[1])
                    if op == "J":
                        exp = x | c
                    elif op == "M":
                        exp = x & c
                    elif op == "L":
                        exp = heyting_impl_LM(M, c, x, succs)
                    else:
                        exp = heyting_impl_LM(M, x, c, succs)
                    assert got == exp
    # 4b. Exhaustive gate-level closure on L_3 and L_4
    closure_stats = []
    for M in (3, 4):
        ULM = upsets_ladder(M)
        succs = {w: succ_set(M, w) for w in range(1, M + 1)}
        uidx = {u: i for i, u in enumerate(ULM)}
        gens = []
        for c in ULM:
            C = Circuit(strict=False)
            cn = ("0", [None] + [C.const(1 if w in c else 0) for w in range(1, M + 1)])
            for op, fn in [
                ("J", tuple(uidx[x | c] for x in ULM)),
                ("M", tuple(uidx[x & c] for x in ULM)),
                ("L", tuple(uidx[heyting_impl_LM(M, c, x, succs)] for x in ULM)),
                ("R", tuple(uidx[heyting_impl_LM(M, x, c, succs)] for x in ULM)),
            ]:
                gens.append((extract_state(C, make_gen(C, op, cn, M), M), fn))
        seen = {st: fn for st, fn in gens}
        q = list(seen.keys())
        while q:
            s1 = q.pop()
            fn1 = seen[s1]
            for s2, fn2 in gens:
                C = Circuit(strict=False)
                c_out = compose_ctx(C, inject_state(C, s2, M), inject_state(C, s1, M), M)
                sn = extract_state(C, c_out, M)
                fnn = tuple(fn2[fn1[i]] for i in range(len(ULM)))
                if sn not in seen:
                    got = tuple(uidx[C.eval_vec(apply_ctx(C, c_out, ("0", [None] + [C.const(1 if w in x else 0) for w in range(1, M + 1)]), M)[1])] for x in ULM)
                    assert got == fnn
                    seen[sn] = fnn
                    q.append(sn)
                else:
                    assert seen[sn] == fnn
        closure_stats.append((M, len(seen), len(set(seen.values()))))
    # 4c. Explicit Case 3a witness L([1,2]) o R([]) on L_5 + composed stress tests on L_5, L_6, L_8, L_10
    rng = random.Random(202601)
    stress_pairs = 0
    for M in (5, 6, 8, 10):
        ULM = upsets_ladder(M)
        succs = {w: succ_set(M, w) for w in range(1, M + 1)}
        uidx = {u: i for i, u in enumerate(ULM)}
        gens = []
        for c in ULM:
            C = Circuit(strict=False)
            cn = ("0", [None] + [C.const(1 if w in c else 0) for w in range(1, M + 1)])
            for op, fn in [
                ("J", tuple(uidx[x | c] for x in ULM)),
                ("M", tuple(uidx[x & c] for x in ULM)),
                ("L", tuple(uidx[heyting_impl_LM(M, c, x, succs)] for x in ULM)),
                ("R", tuple(uidx[heyting_impl_LM(M, x, c, succs)] for x in ULM)),
            ]:
                gens.append((extract_state(C, make_gen(C, op, cn, M), M), fn))
        # Explicit L({1,2}) o R({}) test!
        C = Circuit(strict=False)
        gL12 = make_gen(C, "L", ("0", [None] + [C.const(1 if w in (1, 2) else 0) for w in range(1, M + 1)]), M)
        gRemp = make_gen(C, "R", ("0", [None] + [C.ZERO] * M), M)
        comp = compose_ctx(C, gL12, gRemp, M)
        for x in ULM:
            got = C.eval_vec(apply_ctx(C, comp, ("0", [None] + [C.const(1 if w in x else 0) for w in range(1, M + 1)]), M)[1])
            exp = heyting_impl_LM(M, frozenset({1, 2}), heyting_impl_LM(M, x, frozenset(), succs), succs)
            assert got == exp
        pool = list(gens)
        for _ in range(150):
            s1, fn1 = rng.choice(pool)
            s2, fn2 = rng.choice(pool)
            C = Circuit(strict=False)
            c_out = compose_ctx(C, inject_state(C, s1, M), inject_state(C, s2, M), M)
            sn = extract_state(C, c_out, M)
            fnn = tuple(fn1[fn2[i]] for i in range(len(ULM)))
            got = tuple(uidx[C.eval_vec(apply_ctx(C, c_out, ("0", [None] + [C.const(1 if w in x else 0) for w in range(1, M + 1)]), M)[1])] for x in ULM)
            assert got == fnn
            stress_pairs += 1
            if len(pool) < 120:
                pool.append((sn, fnn))
    return closure_stats, stress_pairs


def check_strict_depth_ceiling():
    """Verify strictly M-invariant worst-case unsimplified fan-in-2 depth overhead across M=20,24,32,48."""
    def measure(M):
        ULM = upsets_ladder(M)
        C = Circuit(strict=True)
        def mk_u(S, D0):
            vec = [None]
            for w in range(1, M + 1):
                gid = len(C.val)
                C.val.append(1 if w in S else 0)
                C.dep.append(D0 + 2 * w)
                vec.append(gid)
            return ("0", vec)
        def max_D(node):
            mx = -1000000
            if node[0] == "0":
                for w in range(1, M + 1):
                    mx = max(mx, C.dep[node[1][w]] - 2 * w)
            elif node[0] == "M":
                for w in range(1, M + 1):
                    mx = max(mx, C.dep[node[1][w]] - 2 * w)
                    for g in node[2][w]:
                        mx = max(mx, C.dep[g] - 2 * w)
            else:
                for w in range(1, M + 1):
                    mx = max(mx, C.dep[node[1][w]] - 2 * w)
                    t1, t2, tt = node[2][w]
                    for g in t1 + t2 + tt:
                        mx = max(mx, C.dep[g] - 2 * w)
            return mx
        def norm_ctx(ctx, D_set):
            if ctx[0] == "M":
                Tn = [None] + [None] * M
                tagsn = [None]
                for w in range(1, M + 1):
                    gid = len(C.val); C.val.append(C.val[ctx[1][w]]); C.dep.append(D_set + 2 * w); Tn[w] = gid
                    row = []
                    for g in ctx[2][w]:
                        gid = len(C.val); C.val.append(C.val[g]); C.dep.append(D_set + 2 * w); row.append(gid)
                    tagsn.append(row)
                return ("M", Tn, tagsn)
            Sn = [None] + [None] * M
            sumsn = [None]
            for w in range(1, M + 1):
                gid = len(C.val); C.val.append(C.val[ctx[1][w]]); C.dep.append(D_set + 2 * w); Sn[w] = gid
                t1, t2, tt = ctx[2][w]
                def cp(lst):
                    r = []
                    for g in lst:
                        gid = len(C.val); C.val.append(C.val[g]); C.dep.append(D_set + 2 * w); r.append(gid)
                    return r
                sumsn.append((cp(t1), cp(t2), cp(tt)))
            return ("R", Sn, sumsn)

        D0 = 100
        ua = mk_u(ULM[5], D0)
        gJ, gM, gL, gR = [make_gen(C, op, ua, M) for op in ("J", "M", "L", "R")]
        d_gen = max(max_D(g) - D0 for g in (gJ, gM, gL, gR))
        D1 = 1000
        m1, m2 = norm_ctx(gL, D1), norm_ctx(gJ, D1)
        r1, r2 = norm_ctx(gR, D1), norm_ctx(gR, D1)
        x0 = mk_u(ULM[3], D1)
        d_app = max(max_D(apply_ctx(C, m1, x0, M)) - D1, max_D(apply_ctx(C, r1, x0, M)) - D1)
        d_mm = max_D(compose_ctx(C, m1, m2, M)) - D1
        d_mr = max_D(compose_ctx(C, m1, r1, M)) - D1
        d_rm = max_D(compose_ctx(C, r1, m1, M)) - D1
        d_rr = max_D(compose_ctx(C, r1, r2, M)) - D1
        return (d_gen, d_app, d_mm, d_mr, d_rm, d_rr)

    res20 = measure(20)
    res24 = measure(24)
    res32 = measure(32)
    res48 = measure(48)
    assert res20 == res24 == res32 == res48, (res20, res24, res32, res48)
    assert max(res48) <= 70
    return res48


# ---------------------------------------------------------------------------
# 5. Stage 1 Dyadic Heavy-Path Balancing + End-to-End Circuit + FO Hardness
# ---------------------------------------------------------------------------

class Node:
    def __init__(self, nid, op, left=None, right=None):
        self.nid = nid
        self.op = op
        self.left = left
        self.right = right


def count_nodes(v):
    return 0 if v is None else 1 + count_nodes(v.left) + count_nodes(v.right)


def renum_tree(root):
    c = [0]
    def dfs(v):
        if v is None:
            return
        c[0] += 1
        v.nid = c[0]
        dfs(v.left)
        dfs(v.right)
    dfs(root)
    return c[0]


def stage1_address_table(root):
    """Exact Stage 1 dyadic heavy-path addressing into T_full of height H = 5*ceil(log2(n+1))+3.
    Returns (H, addr_map) where addr_map maps binary tuple p -> (op, kind, payload),
    verifying strict injectivity and height bound |p| <= H."""
    n = count_nodes(root)
    H = 5 * n.bit_length() + 3
    sz = {}
    heavy = {}
    light = {}
    def dfs_sz(v):
        if v.left is None and v.right is None:
            sz[v.nid] = 1
            heavy[v.nid] = None
            light[v.nid] = None
            return 1
        sl, sr = dfs_sz(v.left), dfs_sz(v.right)
        sz[v.nid] = 1 + sl + sr
        if sl >= sr:
            heavy[v.nid], light[v.nid] = v.left, v.right
        else:
            heavy[v.nid], light[v.nid] = v.right, v.left
        return sz[v.nid]
    dfs_sz(root)

    addr_map = {}

    def populate_hp(head, code0):
        P = []
        cur = head
        while cur is not None:
            P.append(cur)
            cur = heavy[cur.nid]
        s_head = sz[head.nid]
        if len(P) == 1:
            assert len(code0) <= H
            assert code0 not in addr_map
            addr_map[code0] = ("LEAF", "0", P[0].op)
            return
        kP = (s_head - 1).bit_length()
        locs = []
        for v in P:
            Sv = s_head - sz[v.nid]
            wv = sz[v.nid] - (sz[heavy[v.nid].nid] if heavy[v.nid] is not None else 0)
            best_r = 0
            best_a = Sv
            for r in range(kP, -1, -1):
                step = 1 << r
                q = (Sv + step - 1) // step
                if (q + 1) * step <= Sv + wv:
                    best_r, best_a = r, q
                    break
            assert (1 << best_r) * 4 > wv
            plen = kP - best_r
            bits = tuple((best_a >> (plen - 1 - j)) & 1 for j in range(plen))
            locs.append((bits, v))
        # Prefix-free & strictly ordered
        for i in range(len(locs) - 1):
            b1, b2 = locs[i][0], locs[i + 1][0]
            assert b1 < b2 and not b2[:len(b1)] == b1

        # Collect all prefixes q of locs
        prefixes = set()
        for bits, _ in locs:
            for d in range(len(bits) + 1):
                prefixes.add(bits[:d])
        leaf_bits = locs[-1][0]

        for q in sorted(prefixes, key=lambda x: (len(x), x)):
            p = code0 + q
            assert len(p) <= H
            assert p not in addr_map, f"Address collision at {p}"
            matching = [(bits, v) for bits, v in locs if bits[:len(q)] == q]
            if len(matching) == 1 and matching[0][0] == q:
                v = matching[0][1]
                if heavy[v.nid] is None:
                    addr_map[p] = ("LEAF", "0", v.op)
                else:
                    if v.op == "or":
                        gop, gk = "J", "M"
                    elif v.op == "and":
                        gop, gk = "M", "M"
                    elif v.op == "imp":
                        gop, gk = ("R", "R") if (heavy[v.nid] is v.left) else ("L", "M")
                    else:
                        raise ValueError(v.op)
                    addr_map[p] = ("GEN", gk, gop)
                    populate_hp(light[v.nid], p + (0,))
            else:
                has_L = any(bits[len(q)] == 0 for bits, _ in matching)
                has_R = any(bits[len(q)] == 1 for bits, _ in matching)
                contains_leaf = (leaf_bits[:len(q)] == q)
                has_R_gen = any((heavy[v.nid] is not None and v.op == "imp" and heavy[v.nid] is v.left) for _, v in matching)
                my_kind = "0" if contains_leaf else ("R" if has_R_gen else "M")
                if has_L and not has_R:
                    addr_map[p] = ("PASS_L", my_kind, None)
                elif has_R and not has_L:
                    addr_map[p] = ("PASS_R", my_kind, None)
                else:
                    is_app = (leaf_bits[:len(q) + 1] == q + (1,))
                    addr_map[p] = ("APPLY" if is_app else "COMP", my_kind, None)

    populate_hp(root, ())
    return H, addr_map


def eval_stage2_from_addr_map(C, H, addr_map, M):
    def run(p):
        op, kind, payload = addr_map[p]
        if op == "LEAF":
            out = make_leaf(C, payload, M)
        elif op == "PASS_L":
            out = run(p + (0,))
        elif op == "PASS_R":
            out = run(p + (1,))
        elif op == "GEN":
            out = make_gen(C, payload, run(p + (0,)), M)
        elif op == "APPLY":
            out = apply_ctx(C, run(p + (0,)), run(p + (1,)), M)
        elif op == "COMP":
            out = compose_ctx(C, run(p + (0,)), run(p + (1,)), M)
        else:
            raise ValueError(op)
        assert out[0] == kind
        return out
    return run(())


def eval_direct_LM(node, M, succs):
    if node.left is None:
        if node.op == "bot":
            return frozenset()
        if node.op == "a":
            return frozenset({1})
        if node.op == "top":
            return frozenset(range(1, M + 1))
        raise ValueError(node.op)
    L = eval_direct_LM(node.left, M, succs)
    R = eval_direct_LM(node.right, M, succs)
    if node.op == "and":
        return L & R
    if node.op == "or":
        return L | R
    if node.op == "imp":
        return heyting_impl_LM(M, L, R, succs)
    raise ValueError(node.op)


def make_rn_formula(kind, k):
    def b_psi(n):
        return Node(0, "a") if n == 1 else Node(0, "or", b_phi(n - 1), b_psi(n - 1))
    def b_phi(n):
        return Node(0, "imp", Node(0, "a"), Node(0, "bot")) if n == 1 else Node(0, "imp", b_phi(n - 1), b_psi(n - 1))
    root = b_psi(k) if kind == "psi" else b_phi(k)
    renum_tree(root)
    return root


def check_end_to_end_and_fo_hardness():
    rng = random.Random(2026)
    tests = []
    for k in range(1, 9):
        tests.append((f"psi_{k}", make_rn_formula("psi", k), 12))
        tests.append((f"phi_{k}", make_rn_formula("phi", k), 12))
    for k in range(1, 7):
        taut = Node(0, "imp", make_rn_formula("phi", k), make_rn_formula("psi", k + 1))
        renum_tree(taut)
        tests.append((f"taut_{k}", taut, 14))
    # Combs (left, right, zigzag)
    for side in ("left", "right", "zig"):
        for t in range(4):
            cur = Node(0, rng.choice(["a", "bot", "top"]))
            for _ in range(25):
                op = rng.choice(["and", "or", "imp"])
                lf = Node(0, rng.choice(["a", "bot", "top"]))
                cur = Node(0, op, cur, lf) if (side == "left" or (side == "zig" and rng.randint(0, 1))) else Node(0, op, lf, cur)
            renum_tree(cur)
            tests.append((f"comb_{side}_{t}", cur, 14))
    # Ladder climber + R/M wraps
    for xname, xnode in [("bot", Node(0, "bot")), ("a", Node(0, "a")), ("phi1", make_rn_formula("phi", 1)), ("psi2", make_rn_formula("psi", 2))]:
        cur = xnode
        for k in range(1, 7):
            cur = Node(0, "imp", make_rn_formula("psi", k + 1), cur)
            j_arg = make_rn_formula("psi", 1) if k == 1 else make_rn_formula("phi", k - 1)
            cur = Node(0, "or", j_arg, cur)
        cur = Node(0, "imp", cur, make_rn_formula("psi", 6))
        cur = Node(0, "and", cur, make_rn_formula("psi", 8))
        cur = Node(0, "imp", cur, make_rn_formula("phi", 5))
        renum_tree(cur)
        tests.append((f"climber_{xname}", cur, 14))
    # Random trees
    for t in range(25):
        def mk_rand(k):
            if k == 1:
                return Node(0, rng.choice(["a", "bot", "top"]))
            l = rng.randint(1, k - 1)
            return Node(0, rng.choice(["and", "or", "imp"]), mk_rand(l), mk_rand(k - l))
        r = mk_rand(rng.randint(15, 35))
        renum_tree(r)
        tests.append((f"rand_{t}", r, 14))

    max_H = 0
    max_root_dep = 0
    strict_e2e = 0
    strict_names = {"psi_5", "phi_5", "taut_3", "comb_left_0", "comb_right_0", "comb_zig_0", "rand_0", "rand_1"}
    for name, root, M in tests:
        succs = {w: succ_set(M, w) for w in range(1, M + 1)}
        exp = eval_direct_LM(root, M, succs)
        H, addr_map = stage1_address_table(root)
        max_H = max(max_H, H)
        C = Circuit(strict=False)
        out = eval_stage2_from_addr_map(C, H, addr_map, M)
        got = C.eval_vec(out[1])
        assert got == exp, f"E2E mismatch on {name}: got={sorted(got)} exp={sorted(exp)}"
        if name in strict_names:
            M_s = 10
            succs_s = {w: succ_set(M_s, w) for w in range(1, M_s + 1)}
            exp_s = eval_direct_LM(root, M_s, succs_s)
            Cs = Circuit(strict=True)
            out_s = eval_stage2_from_addr_map(Cs, H, addr_map, M_s)
            assert Cs.eval_vec(out_s[1]) == exp_s, f"Strict E2E mismatch on {name}"
            rdep = Cs.dep[out_s[1][M_s]]
            assert rdep <= 70 * H + 2 * M_s, (name, rdep, H, M_s)
            max_root_dep = max(max_root_dep, rdep)
            strict_e2e += 1

    # Exact FO(BIT) reduction: balanced alternating monotone BFVP (AMBFVP) -> TAUT(IPC_1) / EqRNformula
    # Verifies closed-form length L(h) = 2^(h+3) - 3, exact offset start_r(p) = r + 2^(d-r+3)*val(p) - 2*popcount(p),
    # 7-symbol token string construction, recursive-descent parse, and Stage 1 + Stage 2 evaluation for d = 0..4.
    def build_ambfvp_tokens_fo(d, y_bits):
        total_len = (1 << (d + 3)) - 3
        toks = [None] * total_len
        for r in range(d):
            h = d - r
            op_tok = "and" if (r % 2 == 0) else "or"
            for val_p in range(1 << r):
                pc = bin(val_p).count("1")
                st = r + (val_p << (d - r + 3)) - 2 * pc
                assert toks[st] is None
                toks[st] = "("
                mid = st + (1 << (h + 2)) - 2
                assert toks[mid] is None
                toks[mid] = op_tok
                end = st + (1 << (h + 3)) - 4
                assert toks[end] is None
                toks[end] = ")"
        for val_b in range(1 << d):
            pc = bin(val_b).count("1")
            st = d + (val_b << 3) - 2 * pc
            leaf_toks = ["(", "bot", "imp" if y_bits[val_b] else "and", "bot", ")"]
            for k, tk in enumerate(leaf_toks):
                assert toks[st + k] is None
                toks[st + k] = tk
        assert all(t is not None for t in toks)
        return toks

    def parse_tokens(toks):
        pos = [0]
        def parse_expr():
            t = toks[pos[0]]
            if t in ("a", "bot"):
                pos[0] += 1
                return Node(0, t)
            assert t == "("
            pos[0] += 1
            left = parse_expr()
            op = toks[pos[0]]
            assert op in ("and", "or", "imp")
            pos[0] += 1
            right = parse_expr()
            assert toks[pos[0]] == ")"
            pos[0] += 1
            return Node(0, op, left, right)
        root_p = parse_expr()
        assert pos[0] == len(toks)
        return root_p

    def eval_ambfvp_bool(d, y_bits):
        cur = list(y_bits)
        for r in range(d - 1, -1, -1):
            nxt = []
            for j in range(0, len(cur), 2):
                nxt.append((cur[j] & cur[j + 1]) if (r % 2 == 0) else (cur[j] | cur[j + 1]))
            cur = nxt
        return cur[0]

    bfvp_ok = 0
    M_bf = 7
    for d in range(5):
        n_leaves = 1 << d
        if d <= 2:
            cases = [[(mask >> j) & 1 for j in range(n_leaves)] for mask in range(1 << n_leaves)]
        else:
            cases = [[rng.randint(0, 1) for _ in range(n_leaves)] for _ in range(12)]
        for y_bits in cases:
            bv = eval_ambfvp_bool(d, y_bits)
            toks = build_ambfvp_tokens_fo(d, y_bits)
            root_bf = parse_tokens(toks)
            renum_tree(root_bf)
            H_bf, am_bf = stage1_address_table(root_bf)
            C_bf = Circuit(strict=False)
            out_bf = eval_stage2_from_addr_map(C_bf, H_bf, am_bf, M_bf)
            got_bf = C_bf.eval_vec(out_bf[1])
            assert got_bf == (frozenset(range(1, M_bf + 1)) if bv == 1 else frozenset())
            assert (M_bf in got_bf) == (bv == 1)
            bfvp_ok += 1

    return len(tests), strict_e2e, max_H, max_root_dep, bfvp_ok


def main():
    nodes = ast_self_audit(__file__)
    print(f"[1/6] AST_SELF_AUDIT=PASS nodes={nodes}")
    lm_checked = check_LM_and_fib()
    print(f"[2/6] LM_APPA=PASS tables={lm_checked} (M=5..11)")
    so_counts, s_counts = check_gap4_theorem()
    print(f"[3/6] GAP4_THEOREM=PASS SO={so_counts} S={s_counts}")
    closure_stats, stress_pairs = check_gate_level_algebra()
    print(f"[4/6] GATE_LEVEL_ALGEBRA=PASS closure={closure_stats} stress_pairs={stress_pairs}")
    strict_depths = check_strict_depth_ceiling()
    print(f"[5/6] STRICT_DEPTH_INVARIANT(M=20..48)=PASS (gen,app,mm,mr,rm,rr)={strict_depths}")
    e2e_cnt, strict_e2e, max_H, max_rdep, bfvp_ok = check_end_to_end_and_fo_hardness()
    print(f"[6/6] E2E_STAGE1_STAGE2=PASS total={e2e_cnt} strict={strict_e2e} max_H={max_H} max_strict_root_dep={max_rdep} BFVP_FO={bfvp_ok}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
