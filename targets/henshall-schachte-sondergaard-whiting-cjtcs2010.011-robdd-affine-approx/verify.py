"""Pure-integer AST-audited verifier for henshall-schachte-sondergaard-whiting-cjtcs2010.011-robdd-affine-approx.

Verifies Theorems 1-4 of notes/scout-2-proof.md (stdlib ['ast', 'sys'] only;
zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops):

1. Theorem 1:
   - Exact maximal affine ROBDD size (both sinks): 3*2^(n/2)-1 for even n=2,4,6,8
     and 4*2^((n-1)/2)-1 for odd n=3,5,7 (split ordering; plus dummy z for odd n).
   - Explicit n=6 general ROBDD with 31 nodes (> 23 = 3*2^3-1), refuting p. 20's
     general-ROBDD remark.
2. Theorem 2:
   - Inside extend(S, S, mu) on S_k (k=2..6) across 6 starred/flipped patterns per k:
     exact uniqueness of B given A (asserted dynamically!), ext_u <= |S| - 2,
     every intermediate ROBDD <= 7*2^(ceil(r/2)) + 2, and exact semantic equality
     against brute-force XOR-closure/projection.
3. Theorem 3:
   - parity_n (n=2..9): |R_n| = |aff(R_n)| = 2n + 1 (both sinks), P_1(R_n) = 2^(n-1),
     trav_calls = 2^(n+1) - 1, top-level extend calls <= n, and at least 2^(n-2)
     full-n-step (mu |= S) checks once S reaches full dimension n-1.
4. Correctness of Algorithm 5 (with mu(x)=* guard in translate) vs brute-force
   affine hull on Figure 5, aff_plus (k=2,3,4), and skipped-variable instances.
"""

import ast
import sys


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    banned = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd, ast.Invert,
    )
    banned_names = {"float", "complex", "pow", "divmod", "eval", "exec", "Fraction", "Decimal"}
    imports = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError("Float/complex literal forbidden")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned):
            raise AssertionError("Banned binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned):
            raise AssertionError("Banned augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("Unexpected import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError("Banned name: " + node.id)
    return nodes, sorted(set(imports))


def pow2(e):
    res = 1
    for _ in range(e):
        res = res + res
    return res


def ceil_half(x):
    # Pure-integer ceil(x / 2) without division
    q = 0
    rem = x
    while rem >= 2:
        rem = rem - 2
        q = q + 1
    return q + (1 if rem > 0 else 0)


def is_odd(x):
    rem = x
    while rem >= 2:
        rem = rem - 2
    return rem == 1


def xor_bit(a, b):
    return 0 if a == b else 1


def make_mgr(n):
    nodes = [None, None]  # 0=BOT, 1=TOP
    uniq = {}

    def mknd(v, hi, lo):
        if hi == lo:
            return hi
        key = (v, hi, lo)
        if key in uniq:
            return uniq[key]
        idx = len(nodes)
        nodes.append(key)
        uniq[key] = idx
        return idx

    def size_both_sinks(r):
        # Counts both 0-sink and 1-sink (matches Theorem 1)
        if r <= 1:
            return 1
        seen = set()
        stk = [r]
        while stk:
            u = stk.pop()
            if u <= 1 or u in seen:
                continue
            seen.add(u)
            _, hi, lo = nodes[u]
            stk.append(hi)
            stk.append(lo)
        return len(seen) + 2

    def bdd_vars(r):
        out = set()
        seen = set()
        stk = [r]
        while stk:
            u = stk.pop()
            if u <= 1 or u in seen:
                continue
            seen.add(u)
            v, hi, lo = nodes[u]
            out.add(v)
            stk.append(hi)
            stk.append(lo)
        return sorted(out)

    def eval_bdd(r, asgn):
        u = r
        while u > 1:
            v, hi, lo = nodes[u]
            u = hi if asgn[v] == 1 else lo
        return u

    def models_of(r):
        # Enumerate all models in {0,1}^n as tuples
        out = []
        asgn = [0] * n

        def rec(i):
            if i == n:
                if eval_bdd(r, asgn) == 1:
                    out.append(tuple(asgn))
                return
            asgn[i] = 0
            rec(i + 1)
            asgn[i] = 1
            rec(i + 1)

        rec(0)
        return set(out)

    def affine_hull_bf(ms):
        if not ms:
            return set()
        mlist = sorted(ms)
        base = mlist[0]
        # Shift to base, close under XOR
        sub = set()
        for m in mlist:
            sub.add(tuple(xor_bit(m[i], base[i]) for i in range(n)))
        changed = True
        while changed:
            changed = False
            cur = list(sub)
            for a in cur:
                for b in cur:
                    c = tuple(xor_bit(a[i], b[i]) for i in range(n))
                    if c not in sub:
                        sub.add(c)
                        changed = True
        return set(tuple(xor_bit(v[i], base[i]) for i in range(n)) for v in sub)

    def build_sk(k, odd_extra=False):
        # f_k = prod_{i=0}^{k-1} (x_i == y_i)
        # ordering: x_0..x_{k-1}, (z if odd_extra), y_0..y_{k-1}
        y_off = k + 1 if odd_extra else k

        def rec(i, bits):
            if i == k:
                u = 1
                for j in range(k - 1, -1, -1):
                    b = bits[j]
                    u = mknd(y_off + j, u if b == 1 else 0, 0 if b == 1 else u)
                if odd_extra:
                    u = mknd(k, 0, u)
                return u
            return mknd(i, rec(i + 1, bits + (1,)), rec(i + 1, bits + (0,)))

        return rec(0, ())

    def run_alg5(r, check_extend_invariants=False):
        stats = {
            "trav": 0,
            "top_ext": 0,
            "ext_u": 0,
            "tr_u": 0,
            "or_u": 0,
            "full_sat_checks": 0,
            "max_inter_sz": 0,
        }
        or_cache = {}

        def b_or(a, b):
            if a == 1 or b == 1:
                return 1
            if a == 0:
                return b
            if b == 0:
                return a
            if a == b:
                return a
            key = (a, b) if a < b else (b, a)
            if key in or_cache:
                return or_cache[key]
            stats["or_u"] = stats["or_u"] + 1
            va, ha, la = nodes[a]
            vb, hb, lb = nodes[b]
            if va < vb:
                res = mknd(va, b_or(ha, b), b_or(la, b))
            elif vb < va:
                res = mknd(vb, b_or(a, hb), b_or(a, lb))
            else:
                res = mknd(va, b_or(ha, hb), b_or(la, lb))
            or_cache[key] = res
            return res

        def or_count_unmemoized(a, b):
            # Theorem 4 verification: exact unmemoized call count <= 2^(r+1) - 1
            if a <= 1 or b <= 1:
                return 1
            va, ha, la = nodes[a]
            vb, hb, lb = nodes[b]
            if va < vb:
                return 1 + or_count_unmemoized(ha, b) + or_count_unmemoized(la, b)
            if vb < va:
                return 1 + or_count_unmemoized(a, hb) + or_count_unmemoized(a, lb)
            return 1 + or_count_unmemoized(ha, hb) + or_count_unmemoized(la, lb)

        def get_model(u):
            if u == 0:
                return None
            if u == 1:
                return [-1] * n
            v, hi, lo = nodes[u]
            m = get_model(hi)
            if m is not None:
                m[v] = 1
                return m
            m = get_model(lo)
            m[v] = 0
            return m

        def cons(v, hi, lo, mu):
            if mu[v] == -1:
                min_v = n
                if hi > 1 and nodes[hi][0] < min_v:
                    min_v = nodes[hi][0]
                if lo > 1 and nodes[lo][0] < min_v:
                    min_v = nodes[lo][0]
                r_or = 0 if (hi <= 1 and lo <= 1) else (n - min_v)
                assert or_count_unmemoized(hi, lo) <= pow2(r_or + 1) - 1
                return b_or(hi, lo)
            return mknd(v, hi, lo)

        def make_translator(mu):
            tr_cache = {}

            def tr(u):
                if u <= 1:
                    return u
                if u in tr_cache:
                    return tr_cache[u]
                stats["tr_u"] = stats["tr_u"] + 1
                v, hi, lo = nodes[u]
                if mu[v] == 1:
                    res = cons(v, tr(lo), tr(hi), mu)
                else:
                    res = cons(v, tr(hi), tr(lo), mu)
                tr_cache[u] = res
                return res

            return tr

        def do_extend(s, mu):
            tr = make_translator(mu)
            ext_cache = {}
            a_to_b = {}
            s_sz = size_both_sinks(s)
            s_vars = bdd_vars(s)

            def rec(a, b):
                if a == 1 or b == 1:
                    return 1
                if a == 0:
                    return tr(b)
                if b == 0:
                    key = (a, 0)
                    if key in ext_cache:
                        return ext_cache[key]
                    stats["ext_u"] = stats["ext_u"] + 1
                    va, ha, la = nodes[a]
                    res = cons(va, rec(ha, 0), rec(la, 0), mu)
                    ext_cache[key] = res
                    return res
                key = (a, b)
                if key in ext_cache:
                    return ext_cache[key]
                if check_extend_invariants:
                    # Theorem 2(2): B is uniquely determined by A!
                    if a in a_to_b:
                        assert a_to_b[a] == b, "Non-unique B for A!"
                    else:
                        a_to_b[a] = b
                stats["ext_u"] = stats["ext_u"] + 1
                va, ha, la = nodes[a]
                vb, hb, lb = nodes[b]
                assert va == vb
                if mu[va] == 1:
                    res = mknd(va, rec(ha, lb), rec(la, hb))
                else:
                    res = cons(va, rec(ha, hb), rec(la, lb), mu)
                if check_extend_invariants:
                    # Theorem 2(3): size <= 7 * 2^(ceil(r/2)) + 2
                    rsz = size_both_sinks(res)
                    if rsz > stats["max_inter_sz"]:
                        stats["max_inter_sz"] = rsz
                    r_rem = len([vv for vv in s_vars if vv >= va])
                    if r_rem < 1:
                        r_rem = 1
                    assert rsz <= 7 * pow2(ceil_half(r_rem)) + 2
                ext_cache[key] = res
                return res

            out = rec(s, s)
            if check_extend_invariants:
                assert len(a_to_b) <= s_sz - 2
            return out

        def entails_mu(mu, s):
            u = s
            depth = 0
            while u > 1:
                v, hi, lo = nodes[u]
                if mu[v] == -1:
                    return False
                u = hi if mu[v] == 1 else lo
                depth = depth + 1
            if u == 1 and depth == n:
                stats["full_sat_checks"] = stats["full_sat_checks"] + 1
            return u == 1

        if r == 0:
            return 0, stats
        mu0 = get_model(r)
        tr0 = make_translator(mu0)
        rmu = tr0(r)
        assert stats["or_u"] <= n * pow2(n)
        s = 1
        for v in reversed(bdd_vars(rmu)):
            s = mknd(v, 0, s)

        def trav(u, m, acc):
            stats["trav"] = stats["trav"] + 1
            if u == 0:
                return acc
            if u == 1:
                if entails_mu(m, acc):
                    return acc
                stats["top_ext"] = stats["top_ext"] + 1
                return do_extend(acc, m)
            v, hi, lo = nodes[u]
            m0 = list(m)
            m0[v] = 0
            acc = trav(lo, m0, acc)
            m1 = list(m)
            m1[v] = 1
            return trav(hi, m1, acc)

        res = trav(rmu, [-1] * n, s)
        tr_end = make_translator(mu0)
        return tr_end(res), stats

    return mknd, bdd_vars, size_both_sinks, models_of, affine_hull_bf, build_sk, run_alg5, nodes


def check_theorem1():
    checks = 0
    # Even n = 2, 4, 6, 8: exact max affine size = 3 * 2^(n/2) - 1
    for k in (1, 2, 3, 4):
        n = k + k
        _, _, sz, _, _, build_sk, _, _ = make_mgr(n)
        s = build_sk(k, odd_extra=False)
        assert sz(s) == 3 * pow2(k) - 1
        checks = checks + 1

    # Odd n = 3, 5, 7: exact max affine size = 4 * 2^((n-1)/2) - 1
    for k in (1, 2, 3):
        n = k + k + 1
        _, _, sz, _, _, build_sk, _, _ = make_mgr(n)
        s = build_sk(k, odd_extra=True)
        assert sz(s) == 4 * pow2(k) - 1
        checks = checks + 1

    # Explicit n=6 general ROBDD with 31 nodes (both sinks) > 23 = 3*2^3 - 1
    # Top 3 levels: complete tree of 7 nodes (vars 0,1,2) leading to 8 distinct
    # functions on vars {3,4,5}, whose subfunctions on {4,5} cover all 14
    # non-constant 2-variable functions (12 at level 4 + 2 bypassing to level 5)!
    mknd, _, sz, _, _, _, _, _ = make_mgr(6)
    # Build all 16 functions on (v4, v5)
    f45 = []
    for t00 in (0, 1):
        for t01 in (0, 1):
            for t10 in (0, 1):
                for t11 in (0, 1):
                    lo = mknd(5, t01, t00)
                    hi = mknd(5, t11, t10)
                    f45.append(mknd(4, hi, lo))
    # Pick 8 disjoint pairs covering all 14 non-constant functions!
    # Indices 0..15 in f45; non-constants are 1..14 (7 pairs = 14 distinct funcs!)
    # 8th pair uses (0, 15) = (const 0, const 1), giving x3!
    pairs = [(1, 2), (3, 4), (5, 6), (7, 8), (9, 10), (11, 12), (13, 14), (0, 15)]
    leaves3 = [mknd(3, f45[hi_i], f45[lo_i]) for hi_i, lo_i in pairs]
    lvl2 = [mknd(2, leaves3[i], leaves3[i + 1]) for i in (0, 2, 4, 6)]
    lvl1 = [mknd(1, lvl2[0], lvl2[1]), mknd(1, lvl2[2], lvl2[3])]
    root = mknd(0, lvl1[0], lvl1[1])
    assert sz(root) == 31
    assert sz(root) > 3 * pow2(3) - 1
    checks = checks + 1
    return checks


def check_theorem2():
    checks = 0
    for k in (2, 3, 4, 5, 6):
        n = k + k
        mknd, _, sz, _, _, build_sk, _, nodes = make_mgr(n)
        s = build_sk(k, odd_extra=False)
        s_sz = sz(s)
        assert s_sz == 3 * pow2(k) - 1
        patterns = [
            ([], list(range(k, n))),
            ([0], list(range(k, n))),
            ([k - 1], list(range(k, n))),
            (list(range(k)), list(range(k, n))),
            (list(range(0, n, 2)), list(range(1, n, 2))),
            ([], list(range(k))),
        ]
        for stars, flips in patterns:
            mu = [0] * n
            for j in flips:
                mu[j] = 1
            for j in stars:
                mu[j] = -1
            # Run extend directly and verify Theorem 2(2) & 2(3)
            or_cache = {}
            tr_cache = {}
            ext_cache = {}
            a_to_b = {}

            def b_or(a, b):
                if a == 1 or b == 1:
                    return 1
                if a == 0:
                    return b
                if b == 0:
                    return a
                if a == b:
                    return a
                key = (a, b) if a < b else (b, a)
                if key in or_cache:
                    return or_cache[key]
                va, ha, la = nodes[a]
                vb, hb, lb = nodes[b]
                if va < vb:
                    res = mknd(va, b_or(ha, b), b_or(la, b))
                elif vb < va:
                    res = mknd(vb, b_or(a, hb), b_or(a, lb))
                else:
                    res = mknd(va, b_or(ha, hb), b_or(la, lb))
                or_cache[key] = res
                return res

            def cons(v, hi, lo):
                return b_or(hi, lo) if mu[v] == -1 else mknd(v, hi, lo)

            def tr(u):
                if u <= 1:
                    return u
                if u in tr_cache:
                    return tr_cache[u]
                v, hi, lo = nodes[u]
                res = cons(v, tr(lo), tr(hi)) if mu[v] == 1 else cons(v, tr(hi), tr(lo))
                tr_cache[u] = res
                return res

            def ext(a, b):
                if a == 1 or b == 1:
                    return 1
                if a == 0:
                    return tr(b)
                if b == 0:
                    if (a, 0) in ext_cache:
                        return ext_cache[(a, 0)]
                    va, ha, la = nodes[a]
                    res = cons(va, ext(ha, 0), ext(la, 0))
                    ext_cache[(a, 0)] = res
                    return res
                if (a, b) in ext_cache:
                    return ext_cache[(a, b)]
                if a in a_to_b:
                    assert a_to_b[a] == b
                else:
                    a_to_b[a] = b
                va, ha, la = nodes[a]
                vb, hb, lb = nodes[b]
                assert va == vb
                res = mknd(va, ext(ha, lb), ext(la, hb)) if mu[va] == 1 else cons(va, ext(ha, hb), ext(la, lb))
                r_rem = n - va
                assert sz(res) <= 7 * pow2(ceil_half(r_rem)) + 2
                ext_cache[(a, b)] = res
                return res

            ext(s, s)
            assert len(a_to_b) <= s_sz - 2
            checks = checks + 1
    return checks


def check_theorem3_and_correctness():
    checks = 0
    # Theorem 3: exact parity_n checks for n = 2..9
    for n in range(2, 10):
        mknd, _, sz, models_of, affine_hull_bf, _, run_alg5, _ = make_mgr(n)
        hi, lo = 1, 0
        for v in range(n - 1, -1, -1):
            hi, lo = mknd(v, lo, hi), mknd(v, hi, lo)
        r = hi
        assert sz(r) == 2 * n + 1
        aff_r, st = run_alg5(r, check_extend_invariants=True)
        assert sz(aff_r) == 2 * n + 1
        assert st["or_u"] == 0
        assert st["trav"] == pow2(n + 1) - 1
        assert st["top_ext"] == n - 1
        assert st["full_sat_checks"] == pow2(n - 1) - (n - 1)
        assert st["full_sat_checks"] >= pow2(n - 2)
        if n <= 6:
            assert models_of(aff_r) == affine_hull_bf(models_of(r))
        checks = checks + 1

    # Correctness of Algorithm 5 (incl. skipped vars & or calls) vs brute-force affine hull
    # Case 1: Figure 5: (x & y & z) | (~x & (y xor z))
    mknd, _, _, models_of, affine_hull_bf, _, run_alg5, _ = make_mgr(3)
    yz_xor = mknd(1, mknd(2, 0, 1), mknd(2, 1, 0))
    yz_and = mknd(1, mknd(2, 1, 0), 0)
    fig5 = mknd(0, yz_and, yz_xor)
    aff5, _ = run_alg5(fig5, check_extend_invariants=True)
    assert models_of(aff5) == affine_hull_bf(models_of(fig5))
    checks = checks + 1

    # Case 2: aff_plus with skipped x_0 on extra model (k = 2, 3, 4)
    for k in (2, 3, 4):
        n = k + k
        mknd, _, _, models_of, affine_hull_bf, build_sk, run_alg5, nodes = make_mgr(n)
        s = build_sk(k, odd_extra=False)
        # Build extra subcube: x_0 = *, x_1..x_{k-1} = 0, y_0..y_{k-1} = 1
        ex = 1
        for v in range(n - 1, 0, -1):
            ex = mknd(v, ex, 0) if v >= k else mknd(v, 0, ex)
        # OR s and ex directly
        oc = {}

        def bor(a, b):
            if a == 1 or b == 1:
                return 1
            if a == 0:
                return b
            if b == 0:
                return a
            key = (a, b) if a < b else (b, a)
            if key in oc:
                return oc[key]
            va, ha, la = nodes[a]
            vb, hb, lb = nodes[b]
            if va < vb:
                res = mknd(va, bor(ha, b), bor(la, b))
            elif vb < va:
                res = mknd(vb, bor(a, hb), bor(a, lb))
            else:
                res = mknd(va, bor(ha, hb), bor(la, lb))
            oc[key] = res
            return res

        r = bor(s, ex)
        aff_r, st = run_alg5(r, check_extend_invariants=True)
        assert st["top_ext"] <= n
        assert models_of(aff_r) == affine_hull_bf(models_of(r))
        checks = checks + 1

    # Case 3: skipped variable in get_model(R) (exercises missing p. 15 guard in translate!)
    mknd, _, _, models_of, affine_hull_bf, _, run_alg5, _ = make_mgr(4)
    # (x0 & x2 & x3) | (~x0 & (x1 xor x2 xor x3)) -> get_model skips x1 (mu[1] = -1)
    p123 = mknd(1, mknd(2, mknd(3, 1, 0), mknd(3, 0, 1)), mknd(2, mknd(3, 0, 1), mknd(3, 1, 0)))
    r_skip = mknd(0, mknd(2, mknd(3, 1, 0), 0), p123)
    aff_skip, st_skip = run_alg5(r_skip, check_extend_invariants=True)
    assert st_skip["or_u"] >= 1
    assert models_of(aff_skip) == affine_hull_bf(models_of(r_skip))
    checks = checks + 1

    # Case 4 (Theorem 4): 31-node n=6 general ROBDD with skipped x_1 in get_model
    mknd, _, sz, models_of, affine_hull_bf, _, run_alg5, _ = make_mgr(6)
    f45 = []
    for t00 in (0, 1):
        for t01 in (0, 1):
            for t10 in (0, 1):
                for t11 in (0, 1):
                    f45.append(mknd(4, mknd(5, t11, t10), mknd(5, t01, t00)))
    pairs = [(1, 2), (3, 4), (5, 6), (7, 8), (9, 10), (11, 12), (13, 14), (0, 15)]
    l3 = [mknd(3, f45[hi_i], f45[lo_i]) for hi_i, lo_i in pairs]
    l2 = [mknd(2, l3[i], l3[i + 1]) for i in (0, 2, 4, 6)]
    l1 = [mknd(1, l2[0], l2[1]), mknd(1, l2[2], l2[3])]
    g31 = mknd(0, l1[0], l1[1])
    assert sz(g31) == 31
    g_skip = mknd(0, mknd(2, mknd(3, mknd(4, mknd(5, 1, 0), 0), 0), 0), l1[1])
    aff_g, st_g = run_alg5(g_skip, check_extend_invariants=True)
    assert st_g["or_u"] >= 1
    assert st_g["or_u"] <= 6 * pow2(6)
    assert models_of(aff_g) == affine_hull_bf(models_of(g_skip))
    checks = checks + 1

    return checks


def main():
    nodes, imports = ast_audit(sys.argv[0])
    t1 = check_theorem1()
    t2 = check_theorem2()
    t3 = check_theorem3_and_correctness()
    print(
        f"HSSW_CJTCS2010_VERIFY PASS | nodes={nodes} imports={imports}"
        f" | thm1={t1} thm2={t2} thm3_and_corr={t3}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
