import ast
import sys


def _ast_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    forbidden_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
    )
    forbidden_unaryops = (ast.Invert,)
    forbidden_calls = {"eval", "exec", "compile", "__import__", "float", "complex", "round"}
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name.split(".")[0])
                if alias.name.split(".")[0] not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden importfrom")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_binops):
            raise AssertionError("forbidden binop: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, forbidden_unaryops):
            raise AssertionError("forbidden unaryop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_binops):
            raise AssertionError("forbidden augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
    assert imports == allowed_imports, f"unexpected imports: {imports}"


# ---------------------------------------------------------------------------
# Canonical representation of A = FC(omega) x P({0, 1, 2})
#   FC(omega) element: (is_cof, sorted_tuple_of_nonneg_ints)
#     - is_cof == 0: finite set S
#     - is_cof == 1: cofinite set omega \ S
#   P({0, 1, 2}) element: sorted tuple of ints in {0, 1, 2}
# ---------------------------------------------------------------------------

ALL_B = (0, 1, 2)


def tup_union(a, b):
    res = []
    i = 0
    j = 0
    la = len(a)
    lb = len(b)
    while i < la and j < lb:
        if a[i] < b[j]:
            res.append(a[i])
            i += 1
        elif b[j] < a[i]:
            res.append(b[j])
            j += 1
        else:
            res.append(a[i])
            i += 1
            j += 1
    while i < la:
        res.append(a[i])
        i += 1
    while j < lb:
        res.append(b[j])
        j += 1
    return tuple(res)


def tup_inter(a, b):
    res = []
    i = 0
    j = 0
    la = len(a)
    lb = len(b)
    while i < la and j < lb:
        if a[i] < b[j]:
            i += 1
        elif b[j] < a[i]:
            j += 1
        else:
            res.append(a[i])
            i += 1
            j += 1
    return tuple(res)


def tup_diff(a, b):
    res = []
    i = 0
    j = 0
    la = len(a)
    lb = len(b)
    while i < la and j < lb:
        if a[i] < b[j]:
            res.append(a[i])
            i += 1
        elif b[j] < a[i]:
            j += 1
        else:
            i += 1
            j += 1
    while i < la:
        res.append(a[i])
        i += 1
    return tuple(res)


def fc_fin(vals):
    s = sorted(set(vals))
    for v in s:
        assert v >= 0
    return (0, tuple(s))


def fc_cof(excl):
    s = sorted(set(excl))
    for v in s:
        assert v >= 0
    return (1, tuple(s))


def fc_empty():
    return (0, ())


def fc_full():
    return (1, ())


def fc_is_empty(a):
    return a[0] == 0 and len(a[1]) == 0


def fc_is_cof(a):
    return a[0] == 1


def fc_neg(a):
    return (1 - a[0], a[1])


def fc_or(a, b):
    t1, s1 = a
    t2, s2 = b
    if t1 == 0 and t2 == 0:
        return (0, tup_union(s1, s2))
    if t1 == 1 and t2 == 1:
        return (1, tup_inter(s1, s2))
    if t1 == 1:
        return (1, tup_diff(s1, s2))
    return (1, tup_diff(s2, s1))


def fc_and(a, b):
    return fc_neg(fc_or(fc_neg(a), fc_neg(b)))


def fc_contains(a, k):
    if a[0] == 0:
        return k in a[1]
    return k not in a[1]


def fc_min(a):
    if fc_is_empty(a):
        return None
    if a[0] == 0:
        return a[1][0]
    k = 0
    while k in a[1]:
        k += 1
    return k


def fc_has_pos(a):
    if a[0] == 1:
        return True
    for v in a[1]:
        if v >= 1:
            return True
    return False


def fc_min_pos(a):
    if not fc_has_pos(a):
        return None
    if a[0] == 0:
        for v in a[1]:
            if v >= 1:
                return v
        raise AssertionError("unreachable")
    k = 1
    while k in a[1]:
        k += 1
    return k


def fc_add(a, b):
    if fc_is_empty(a) or fc_is_empty(b):
        return fc_empty()
    if a[0] == 0 and b[0] == 0:
        res = []
        for x in a[1]:
            for y in b[1]:
                res.append(x + y)
        return fc_fin(res)
    if a[0] == 0:
        a, b = b, a
    # a is cofinite, b is nonempty (finite or cofinite)
    mb = fc_min(b)
    if len(a[1]) == 0:
        ca = 0
    else:
        ca = a[1][-1] + 1
    # Every integer >= ca + mb belongs to a + b (as (n - mb) + mb).
    bound = ca + mb
    small_a = [x for x in range(bound) if fc_contains(a, x)]
    small_b = [y for y in range(bound) if fc_contains(b, y)]
    hit = set()
    for x in small_a:
        for y in small_b:
            s = x + y
            if s < bound:
                hit.add(s)
    excl = [k for k in range(bound) if k not in hit]
    return fc_cof(excl)


def shift_b_by_a(b, a):
    if len(b) == 0 or fc_is_empty(a):
        return ()
    res = ()
    if fc_contains(a, 0):
        res = tup_union(res, b)
    mp = fc_min_pos(a)
    if mp is not None:
        start = b[0] + mp
        tail = tuple([m for m in ALL_B if m >= start])
        res = tup_union(res, tail)
    return res


def el_neg(x):
    return (fc_neg(x[0]), tup_diff(ALL_B, x[1]))


def el_or(x, y):
    return (fc_or(x[0], y[0]), tup_union(x[1], y[1]))


def el_and(x, y):
    return (fc_and(x[0], y[0]), tup_inter(x[1], y[1]))


def el_le(x, y):
    return el_and(x, y) == x


def el_mul(x, y):
    a1, b1 = x
    a2, b2 = y
    a_out = fc_add(a1, a2)
    b_out = tup_union(shift_b_by_a(b1, a2), shift_b_by_a(b2, a1))
    if (fc_is_cof(a1) and fc_has_pos(a2)) or (fc_is_cof(a2) and fc_has_pos(a1)):
        b_out = ALL_B
    return (a_out, b_out)


BOT = (fc_empty(), ())
TOP = (fc_full(), ALL_B)
E = (fc_fin((0,)), ())


def c_op(x):
    return el_mul(x, TOP)


def c_closed_form(x):
    a, b = x
    if not fc_is_empty(a):
        n = fc_min(a)
        return (fc_cof(tuple(range(n))), ALL_B)
    if len(b) == 0:
        return BOT
    m = b[0]
    return (fc_empty(), tuple([k for k in ALL_B if k >= m]))


G = el_and(el_neg(el_mul(el_neg(E), el_neg(E))), el_neg(E))


def g_pow(n):
    r = E
    for _ in range(n):
        r = el_mul(r, G)
    return r


def check_algebra_axioms():
    assert G == (fc_fin((1,)), ()), f"unexpected G: {G}"
    for n in range(9):
        assert g_pow(n) == (fc_fin((n,)), ()), f"unexpected g^{n}"

    a_pool = [
        fc_empty(),
        fc_full(),
        fc_fin((0,)),
        fc_fin((1,)),
        fc_fin((2,)),
        fc_fin((0, 1)),
        fc_fin((0, 2)),
        fc_fin((1, 3)),
        fc_cof((0,)),
        fc_cof((1,)),
        fc_cof((0, 1)),
        fc_cof((0, 2)),
        fc_cof((1, 2, 3)),
    ]
    b_pool = [(), (0,), (1,), (2,), (0, 1), (0, 2), (1, 2), ALL_B]
    pool = [(a, b) for a in a_pool for b in b_pool]
    assert len(pool) == 104

    # Single-variable axioms + (3.6) + (3.9) + (3.10) + closed form of c(x)
    g_list = [g_pow(n) for n in range(9)]
    for x in pool:
        assert el_or(x, BOT) == x
        assert el_and(x, TOP) == x
        assert el_or(x, el_neg(x)) == TOP
        assert el_and(x, el_neg(x)) == BOT
        assert el_neg(el_neg(x)) == x
        assert el_or(x, x) == x
        assert el_and(x, x) == x
        assert el_mul(x, E) == x
        assert el_mul(x, BOT) == BOT
        assert c_op(x) == c_closed_form(x)
        # (3.10) c(x) = c(x ^ ~(x o ~e))
        rhs_310 = c_op(el_and(x, el_neg(el_mul(x, el_neg(E)))))
        assert c_op(x) == rhs_310, f"(3.10) failed at {x}"
        # (3.9) (x ^ g^n) o (~x ^ g^n) = bot
        for n in range(9):
            gn = g_list[n]
            assert el_mul(el_and(x, gn), el_and(el_neg(x), gn)) == BOT

    # (3.6) c(g^{n+1}) = ~(g^0 v ... v g^n)
    prefix = BOT
    for n in range(8):
        prefix = el_or(prefix, g_list[n])
        assert c_op(g_list[n + 1]) == el_neg(prefix), f"(3.6) failed at n={n}"

    # Two-variable axioms + (3.5) + (3.7) + (3.8)
    for x in pool:
        for y in pool:
            assert el_or(x, y) == el_or(y, x)
            assert el_and(x, y) == el_and(y, x)
            assert el_or(x, el_and(x, y)) == x
            assert el_and(x, el_or(x, y)) == x
            assert el_neg(el_or(x, y)) == el_and(el_neg(x), el_neg(y))
            assert el_neg(el_and(x, y)) == el_or(el_neg(x), el_neg(y))
            assert el_mul(x, y) == el_mul(y, x)
            # (3.5) e ^ (x o y) = e ^ x ^ y
            assert el_and(E, el_mul(x, y)) == el_and(E, el_and(x, y))
            # (3.7) c(c(x) ^ ~c(y)) ^ c(c(y) ^ ~c(x)) = bot
            t1 = c_op(el_and(c_op(x), el_neg(c_op(y))))
            t2 = c_op(el_and(c_op(y), el_neg(c_op(x))))
            assert el_and(t1, t2) == BOT
            # (3.8) g ^ (x o y) = [(e ^ x) o (g ^ y)] v [(g ^ x) o (e ^ y)]
            lhs_38 = el_and(G, el_mul(x, y))
            rhs_38 = el_or(
                el_mul(el_and(E, x), el_and(G, y)),
                el_mul(el_and(G, x), el_and(E, y)),
            )
            assert lhs_38 == rhs_38

    # Three-variable axioms: BA assoc/distrib + monoid assoc + additivity of o
    sub_a = [fc_empty(), fc_fin((0,)), fc_fin((1,)), fc_fin((0, 2)), fc_cof(()), fc_cof((0,)), fc_cof((1, 2))]
    sub_b = [(), (0,), (1,), (2,), (0, 2)]
    subpool = [(a, b) for a in sub_a for b in sub_b if (a, b) in pool]
    # 18-element diverse slice covering all regimes (fin/cof x empty/0/1/2/02)
    tri_pool = [
        (fc_empty(), ()),
        (fc_empty(), (0,)),
        (fc_empty(), (1,)),
        (fc_empty(), (2,)),
        (fc_empty(), (0, 2)),
        (fc_fin((0,)), ()),
        (fc_fin((0,)), (0,)),
        (fc_fin((1,)), ()),
        (fc_fin((1,)), (1,)),
        (fc_fin((2,)), ()),
        (fc_fin((0, 2)), (0, 2)),
        (fc_cof(()), ()),
        (fc_cof(()), (0,)),
        (fc_cof((0,)), ()),
        (fc_cof((0,)), (1,)),
        (fc_cof((0, 1)), ()),
        (fc_cof((0, 2)), (2,)),
        (fc_full(), ALL_B),
    ]
    assert len(tri_pool) == 18
    for x in tri_pool:
        for y in tri_pool:
            for z in tri_pool:
                assert el_or(el_or(x, y), z) == el_or(x, el_or(y, z))
                assert el_and(el_and(x, y), z) == el_and(x, el_and(y, z))
                assert el_and(x, el_or(y, z)) == el_or(el_and(x, y), el_and(x, z))
                assert el_or(x, el_and(y, z)) == el_and(el_or(x, y), el_or(x, z))
                assert el_mul(el_mul(x, y), z) == el_mul(x, el_mul(y, z))
                assert el_mul(x, el_or(y, z)) == el_or(el_mul(x, y), el_mul(x, z))

    # Subdirect irreducibility & congruence chain + no nonzero annihilator
    d = (fc_empty(), (2,))
    assert c_op(d) == d
    assert el_mul(G, d) == BOT
    assert el_mul(G, d) != d
    for x in pool:
        if x != BOT:
            assert el_le(d, c_op(x)), f"d not <= c(x) for {x}"
    chain = [
        BOT,
        (fc_empty(), (2,)),
        (fc_empty(), (1, 2)),
        (fc_empty(), (0, 1, 2)),
        (fc_cof((0, 1, 2)), ALL_B),
        (fc_cof((0, 1)), ALL_B),
        (fc_cof((0,)), ALL_B),
        TOP,
    ]
    for i in range(len(chain)):
        assert c_op(chain[i]) == chain[i]
        if i + 1 < len(chain):
            assert chain[i] != chain[i + 1]
            assert el_le(chain[i], chain[i + 1])

    # Refutation of (x o g) ^ (y o g) = (x ^ y) o g in A
    x_wit = (fc_empty(), (0,))
    y_wit = (fc_empty(), (1,))
    assert el_and(x_wit, y_wit) == BOT
    assert el_mul(x_wit, G) == (fc_empty(), (1, 2))
    assert el_mul(y_wit, G) == (fc_empty(), (2,))
    lhs_wit = el_and(el_mul(x_wit, G), el_mul(y_wit, G))
    rhs_wit = el_mul(el_and(x_wit, y_wit), G)
    assert lhs_wit == d
    assert rhs_wit == BOT
    assert lhs_wit != rhs_wit
    return len(pool), len(tri_pool), len(subpool)


# ---------------------------------------------------------------------------
# Relational monoid (M, R, 0) on bounded window M_W = {0..W} U {(-W)'..2'}
# ---------------------------------------------------------------------------

def r_pair(u, v):
    tu, vu = u
    tv, vv = v
    if tu == 0 and tv == 0:
        return ((0, vu + vv),)
    if tu == 1 and tv == 1:
        return ()
    if tu == 1:
        vu, vv = vv, vu
    # now u = (0, a) with a >= 0, v = (1, k) with k <= 2
    if vu == 0:
        return ((1, vv),)
    start = vv + vu
    if start > 2:
        return ()
    return tuple([(1, m) for m in range(start, 3)])


def r_prod(xs, ys):
    res = set()
    for u in xs:
        for v in ys:
            for z in r_pair(u, v):
                res.add(z)
    return tuple(sorted(res))


def check_relational_monoid():
    w_lim = 5
    m_win = [(0, a) for a in range(w_lim + 1)] + [(1, k) for k in range(-w_lim, 3)]
    zero = (0, 0)
    one = (0, 1)
    for u in m_win:
        assert r_pair(u, zero) == (u,)
        assert r_pair(zero, u) == (u,)
        for v in m_win:
            assert r_pair(u, v) == r_pair(v, u)
            p = r_pair(u, v)
            assert (zero in p) == (u == zero and v == zero)
            assert (one in p) == ((u == zero and v == one) or (u == one and v == zero))

    tri_checked = 0
    for u in m_win:
        for v in m_win:
            for w in m_win:
                w_sum = 0
                for el in (u, v, w):
                    if el[0] == 0:
                        w_sum += el[1]
                if w_sum <= w_lim:
                    lhs = r_prod(r_pair(u, v), (w,))
                    rhs = r_prod((u,), r_pair(v, w))
                    assert lhs == rhs, f"R assoc fail on {(u, v, w)}: {lhs} != {rhs}"
                    tri_checked += 1

    # Check iota(x) o iota(y) == iota(x o y) on window projections for finite & tail samples
    def iota_win(el, tail_min):
        a, b = el
        pts = set()
        for n in range(w_lim + 1):
            if fc_contains(a, n):
                pts.add((0, n))
        for k in b:
            pts.add((1, k))
        if fc_is_cof(a):
            for k in range(tail_min, 0):
                pts.add((1, k))
        return tuple(sorted(pts))

    tail_min = -w_lim - 3
    m_big = [(0, a) for a in range(w_lim + 1)] + [(1, k) for k in range(tail_min, 3)]
    e_win = ((0, 0),)
    e_bar_win = tuple([p for p in m_big if p != (0, 0)])
    eb_eb = r_prod(e_bar_win, e_bar_win)
    # In window 0..5 and -5..2, check g and closure match exactly
    g_win = tuple([p for p in e_bar_win if p not in eb_eb and (p[0] == 0 and p[1] <= 3 or p[0] == 1 and p[1] >= -w_lim)])
    assert g_win == ((0, 1),)
    # Check finite-part equality of iota(x) o iota(y) and iota(el_mul(x, y)) on {0..w_lim} U {-w_lim..2}
    def restrict(s):
        return tuple(sorted([p for p in s if (p[0] == 0 and p[1] <= w_lim) or (p[0] == 1 and p[1] >= -w_lim)]))

    samples = [
        (fc_empty(), ()),
        (fc_empty(), (0,)),
        (fc_empty(), (1,)),
        (fc_fin((0,)), ()),
        (fc_fin((1,)), ()),
        (fc_fin((0, 2)), (1,)),
        (fc_cof((0,)), ()),
        (fc_cof((0, 1)), (2,)),
        (fc_full(), ALL_B),
    ]
    for x in samples:
        for y in samples:
            # Skip pairs where a finite a1 + a2 needs elements > w_lim to determine cofinite?
            # Actually since a1, a2 only have elements/exclusions <= 2 and w_lim = 5, exact on {0..5} and {-5..2}!
            lhs = restrict(r_prod(iota_win(x, tail_min), iota_win(y, tail_min)))
            rhs = restrict(iota_win(el_mul(x, y), -w_lim))
            assert lhs == rhs, f"iota mismatch on {x}, {y}: {lhs} != {rhs}"

    # Verify witness directly in R on M_W
    assert r_prod(((1, 0),), ((0, 1),)) == ((1, 1), (1, 2))
    assert r_prod(((1, 1),), ((0, 1),)) == ((1, 2),)
    assert tup_inter(r_prod(((1, 0),), ((0, 1),)), r_prod(((1, 1),), ((0, 1),))) == ((1, 2),)
    return len(m_win), tri_checked


# ---------------------------------------------------------------------------
# Exhaustive verification of (3.5)-(3.10) and (x o g) ^ (y o g) = (x ^ y) o g
# in the finite algebras B_0, B_1, B_2, B_3, B_4
# ---------------------------------------------------------------------------

def check_bn():
    counts = []
    for n in range(5):
        size = 1
        for _ in range(n + 1):
            size = size * 2
        full = size - 1
        # Represent subset of {0..n} as tuple of 0/1 flags of length n+1
        elems = []
        for idx in range(size):
            # Convert idx to binary flags using repeated subtraction of powers of 2
            rem = idx
            bits = [0] * (n + 1)
            for b in range(n, -1, -1):
                p2 = 1
                for _ in range(b):
                    p2 = p2 * 2
                if rem >= p2:
                    bits[b] = 1
                    rem = rem - p2
            elems.append(tuple(bits))

        def b_neg(x):
            return tuple([1 - v for v in x])

        def b_or(x, y):
            return tuple([1 if (x[i] == 1 or y[i] == 1) else 0 for i in range(n + 1)])

        def b_and(x, y):
            return tuple([1 if (x[i] == 1 and y[i] == 1) else 0 for i in range(n + 1)])

        def b_mul(x, y):
            out = [0] * (n + 1)
            for i in range(n + 1):
                if x[i] == 1:
                    for j in range(n + 1):
                        if y[j] == 1 and i + j <= n:
                            out[i + j] = 1
            return tuple(out)

        bot = tuple([0] * (n + 1))
        top = tuple([1] * (n + 1))
        e_el = tuple([1 if i == 0 else 0 for i in range(n + 1)])
        g_el = b_and(b_neg(b_mul(b_neg(e_el), b_neg(e_el))), b_neg(e_el))

        def bc(x):
            return b_mul(x, top)

        # Verify (3.6) and (3.9) and (3.10) on B_n
        gp = [e_el]
        for _ in range(n + 2):
            gp.append(b_mul(gp[-1], g_el))
        pref = bot
        for k in range(n + 2):
            pref = b_or(pref, gp[k])
            assert bc(gp[k + 1]) == b_neg(pref)

        for x in elems:
            assert bc(x) == bc(b_and(x, b_neg(b_mul(x, b_neg(e_el)))))
            for k in range(n + 2):
                assert b_mul(b_and(x, gp[k]), b_and(b_neg(x), gp[k])) == bot

        pairs = 0
        for x in elems:
            for y in elems:
                # (3.5), (3.7), (3.8)
                assert b_and(e_el, b_mul(x, y)) == b_and(e_el, b_and(x, y))
                t1 = bc(b_and(bc(x), b_neg(bc(y))))
                t2 = bc(b_and(bc(y), b_neg(bc(x))))
                assert b_and(t1, t2) == bot
                lhs38 = b_and(g_el, b_mul(x, y))
                rhs38 = b_or(b_mul(b_and(e_el, x), b_and(g_el, y)), b_mul(b_and(g_el, x), b_and(e_el, y)))
                assert lhs38 == rhs38
                # Target identity (x o g) ^ (y o g) = (x ^ y) o g
                assert b_and(b_mul(x, g_el), b_mul(y, g_el)) == b_mul(b_and(x, y), g_el)
                pairs += 1
        assert full + 1 == size
        counts.append((n, size, pairs))
    return counts


def main():
    _ast_audit(__file__)
    npool, ntri, _ = check_algebra_axioms()
    nwin, rtri = check_relational_monoid()
    bn_counts = check_bn()
    print(f"A_POOL={npool} TRI_POOL={ntri} M_WIN={nwin} R_TRI={rtri} BN={bn_counts}")
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
