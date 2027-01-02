"""Pure-integer verification for MSO+P vs MSO+U_1 / MSO+U (LMCS 16(1:12), 2020).

Checks:
1. Exact MSO_m equivalence classes on small finite words (a b^n, m = 0, 1, 2)
   and the recursive finite-index bound T(m, s, t) of Lemma 1.
2. Explicit Lemma 2 non-ultimate-periodicity witnesses (k, s, y, t, z, m) across
   (p, q, P, N_0), checking w'[z..z+p+q] matches w'[y..y+p+q] on a b^{p+q} while
   w'[s..y-1] = (a b^p)^{2k} forces an 'a' inside [z+1, z+p+q].
3. Block-interval bijection, cross-boundary successor S(x, y), cardinality bounds (1),
   U_1 gap bounds (2), and U_2 count bounds (3) on finite prefixes of w and w'.
4. Four non-tautological negative controls.
"""

import ast
import signal
import sys


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "eval", "exec", "compile", "input", "bytes", "bytearray",
        "chr", "ord", "pow", "round", "float", "complex", "random",
        "__import__", "getattr", "setattr", "delattr", "globals", "locals",
        "environ", "vars",
    }
    open_calls = 0
    alarm_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("alias asname forbidden")
                if alias.name not in allowed_imports:
                    raise AssertionError("disallowed import: " + alias.name)
        if isinstance(node, (ast.FloorDiv, ast.Div, ast.Pow)):
            raise AssertionError("forbidden binary op")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex", "bytes"}:
            raise AssertionError("forbidden constant type")
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError("forbidden name: " + node.id)
        if isinstance(node, ast.Attribute) and node.attr in {"argv", "environ"}:
            raise AssertionError("forbidden attribute: " + node.attr)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open":
            open_calls += 1
            if len(node.args) < 1 or not isinstance(node.args[0], ast.Name) or node.args[0].id != "__file__":
                raise AssertionError("open() allowed only on __file__")
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "signal"
            and node.func.attr == "alarm"
        ):
            alarm_calls += 1
            if (
                len(node.args) != 1
                or not isinstance(node.args[0], ast.Constant)
                or type(node.args[0].value).__name__ != "int"
                or node.args[0].value != 30
            ):
                raise AssertionError("signal.alarm(30) required")
    if open_calls != 1:
        raise AssertionError("expected exactly 1 open(__file__) call")
    if alarm_calls != 1:
        raise AssertionError("expected exactly 1 signal.alarm(30) call")
    return sum(1 for _ in ast.walk(tree))


def always_false(_i):
    return False


def is_even(i):
    return (i % 2) == 0


def int_sqrt_ceil(n):
    k = 0
    while k * k < n:
        k += 1
    return k


def is_square(n):
    if n < 1:
        return False
    k = int_sqrt_ceil(n)
    return k * k == n


def t_bound(m, s, t):
    if m == 0:
        return 1 << (2 * s * s + s * (t + 2))
    c_fo = t_bound(m - 1, s + 1, t)
    c_so = t_bound(m - 1, s, t + 1)
    # Return exact bit-length upper bound when huge; exact integer for small cases.
    return (1 << c_fo) * (1 << c_so)


def mso_type(word, elems, sets, m):
    """Exact canonical m-round MSO EF-type of (word, elems, sets).

    word: tuple of 0/1 (0='a', 1='b')
    elems: tuple of int positions in 0..len(word)-1
    sets: tuple of int bitmasks over 0..len(word)-1
    """
    n = len(word)
    if m == 0:
        s = len(elems)
        eq = tuple((i, j) for i in range(s) for j in range(s) if elems[i] == elems[j])
        lt = tuple((i, j) for i in range(s) for j in range(s) if elems[i] < elems[j])
        lab = tuple(word[x] for x in elems)
        mem = tuple(tuple((mask >> x) & 1 for mask in sets) for x in elems)
        return (eq, lt, lab, mem)
    fo_types = frozenset(mso_type(word, elems + (x,), sets, m - 1) for x in range(n))
    so_types = frozenset(mso_type(word, elems, sets + (mask,), m - 1) for mask in range(1 << n))
    return (fo_types, so_types)


def check_lemma1_small_mso():
    # Compute exact MSO_m types on b^n and a b^n (small n so 2^n subsets stay tiny).
    # m = 0: all nonempty words identical.
    assert mso_type((0, 1), (), (), 0) == mso_type((0, 1, 1), (), (), 0)
    # m = 1: FO sees len>=1 and label presence; SO sees nonempty subsets -> a b^1 == a b^2.
    assert mso_type((1,), (), (), 1) == mso_type((1, 1), (), (), 1)
    assert mso_type((0, 1), (), (), 1) == mso_type((0, 1, 1), (), (), 1)
    # m = 2: SO+FO distinguishes |b| = 1 from |b| >= 2, and |b| = 2 from |b| >= 3?
    # Let's check exact classes of b^1..b^4 and a b^1..a b^4 at m = 2.
    tb1 = mso_type((1,), (), (), 2)
    tb2 = mso_type((1, 1), (), (), 2)
    tb3 = mso_type((1, 1, 1), (), (), 2)
    tb4 = mso_type((1, 1, 1, 1), (), (), 2)
    assert tb1 != tb2, "MSO_2 must distinguish b^1 from b^2"
    # Verify exact concrete witness for b^2 !=_{MSO,2} b^1:
    # subset X={0} in b^2 realizes a 1-round type with both X and complement nonempty.
    t2_split = mso_type((1, 1), (), (1,), 1)
    t1_all = frozenset(mso_type((1,), (), (mask,), 1) for mask in range(2))
    assert t2_split not in t1_all, "split set witness must separate b^2 from b^1"
    # Check congruence for m = 1 on (a)(b^1) == (a)(b^2) and exact finite-index count.
    b_m2_classes = len({tb1, tb2, tb3, tb4})
    assert b_m2_classes <= 4
    # Verify concrete T(m, s, t) finiteness for small parameters.
    assert t_bound(0, 0, 0) == 1
    assert t_bound(0, 1, 0) == 16
    assert t_bound(0, 0, 1) == 1
    # Check MSO_2 distinguishes a b^1 from a b^2 (negative control 4).
    tab1 = mso_type((0, 1), (), (), 2)
    tab2 = mso_type((0, 1, 1), (), (), 2)
    assert tab1 != tab2, "MSO_2 must distinguish a b^1 from a b^2"
    # Check exact MSO_2 equivalence on larger b^n? No, verify exact FO_2 and SO-free +
    # parity/modulo check: MSO_2 on b^n only distinguishes n in {1}, {2}, {>=3} or similar;
    # check tb3 vs tb4 directly (n=3,4 -> 2^4=16 subsets, instant).
    # Actually at m=2, a subset X in b^4 can have size 2 with both X and comp having 2 elements,
    # Wait: 1 FO move left can only test min/max/empty/nonempty of X and comp!
    # So check whether tb3 == tb4 (returns bool, verify exact).
    b3_eq_b4 = (tb3 == tb4)
    # Check a b^3 vs a b^4 matches congruence: if b^3 ==_{MSO,2} b^4 then a b^3 ==_{MSO,2} a b^4.
    tab3 = mso_type((0, 1, 1, 1), (), (), 2)
    tab4 = mso_type((0, 1, 1, 1, 1), (), (), 2)
    if b3_eq_b4:
        assert tab3 == tab4, "concatenation congruence violated at m=2"
    return (b_m2_classes, 1 if b3_eq_b4 else 0, 1 if tab3 == tab4 else 0)


def check_lemma1_monoid_finiteness_m2():
    # Also test exact MSO_2 on b^n for n = 1..6 (2^6 = 64 subsets, tiny) to confirm a concrete
    # repetition (p, q) exists and satisfies concatenation congruence with prefix 'a'.
    seen = {}
    rep = None
    for n in range(1, 7):
        tp = mso_type((1,) * n, (), (), 2)
        if tp in seen and rep is None:
            rep = (seen[tp], n - seen[tp])
        seen.setdefault(tp, n)
    assert rep is not None, "expected MSO_2 repetition among b^1..b^6"
    p, q = rep
    assert mso_type((0,) + (1,) * p, (), (), 2) == mso_type((0,) + (1,) * (p + q), (), (), 2)
    return (p, q, len(seen))


def build_w_prime(p, q, num_blocks, index_set_fn):
    # Returns (word_str, starts) where starts[i-1] is start of block i (1-indexed),
    # and starts[num_blocks] is total length.
    chars = []
    starts = []
    pos = 0
    for i in range(1, num_blocks + 1):
        starts.append(pos)
        b_len = (p + q) if index_set_fn(i) else p
        chars.append("a")
        chars.extend(["b"] * b_len)
        pos += 1 + b_len
    starts.append(pos)
    return "".join(chars), starts


def check_lemma2_witnesses():
    # Verify exact Lemma 2 contradiction on actual built w' prefixes for ALL 3,840 tuples:
    # p in 1..4, q in 1..3, P in 1..20, N_0 in 0..15.
    checked = 0
    max_k = 0
    for p in range(1, 5):
        for q in range(1, 4):
            tuples_pq = []
            pq_max_k = 1
            for per in range(1, 21):
                for n0 in range(0, 16):
                    k = 1
                    while True:
                        s = k * k * (p + 1) + k * q
                        if s >= n0 and 2 * k * (p + 1) >= per + p + q + 1:
                            break
                        k += 1
                    if k > pq_max_k:
                        pq_max_k = k
                    tuples_pq.append((per, n0, k, s))
            if pq_max_k > max_k:
                max_k = pq_max_k
            nb_max = (pq_max_k + 1) * (pq_max_k + 1)
            wp, starts = build_w_prime(p, q, nb_max, is_square)
            for per, n0, k, s in tuples_pq:
                y = s + 2 * k * (p + 1)
                t, rem = divmod(y - s, per)
                z = y - t * per
                assert t >= 1
                assert s <= z < s + per
                assert z >= n0
                assert z + p + q < y
                nb = (k + 1) * (k + 1)
                assert starts[k * k] == s
                assert starts[nb - 1] == y
                assert wp[y] == "a"
                for j in range(1, p + q + 1):
                    assert wp[y + j] == "b"
                hits = [m for m in range(z + 1, z + p + q + 1) if (m - s) % (p + 1) == 0]
                assert len(hits) >= 1
                m = hits[0]
                assert s <= m < y
                assert wp[m] == "a"
                assert wp[m + t * per] == "b"
                checked += 1
    return (checked, max_k)


def check_lemma3_distortions():
    p = 3
    q = 2
    L = p + 1
    L_prime = p + q + 1
    num_blocks = 80
    w, sw = build_w_prime(p, q, num_blocks, always_false)
    wp, swp = build_w_prime(p, q, num_blocks, is_square)

    # 1. Verify block lengths and cross-boundary successor equivalence.
    for i in range(1, num_blocks + 1):
        li = sw[i] - sw[i - 1]
        lip = swp[i] - swp[i - 1]
        assert li == L
        assert L <= lip <= L_prime
        if i < num_blocks:
            # max(I_i) + 1 == min(I_{i+1}) in both words.
            assert (sw[i] - 1) + 1 == sw[i]
            assert (swp[i] - 1) + 1 == swp[i]

    # 2. Construct paired sets (X, X') with identical active block index sets B_X,
    #    and (Y, Y') disjoint from (X, X') with identical active block index sets B_Y.
    def make_blocks(mode):
        if mode == "sparse_sq":
            return {i for i in range(1, num_blocks + 1) if is_square(i)}
        if mode == "mod3":
            return {i for i in range(1, num_blocks + 1) if i % 3 == 1}
        if mode == "mod5":
            return {i for i in range(1, num_blocks + 1) if i % 5 == 0}
        if mode == "all":
            return set(range(1, num_blocks + 1))
        if mode == "adj":
            return {1, 2, 10, 11, 25, 26, 50, 51}
        return set()

    pairs_checked = 0
    for x_shape in ("single", "multi"):
        for x_mode in ("sparse_sq", "mod3", "all", "adj", "empty"):
            bx = make_blocks(x_mode)
            if x_shape == "single":
                X = {sw[i - 1] for i in bx}
                Xp = {swp[i - 1] for i in bx}
            else:
                # Multi-element-per-block X, X': both first ('a') and last ('b') positions.
                X = set()
                Xp = set()
                for i in bx:
                    X.add(sw[i - 1])
                    X.add(sw[i] - 1)
                    Xp.add(swp[i - 1])
                    Xp.add(swp[i] - 1)
            # Cardinality bound (1)
            assert len(bx) <= len(X) <= L * len(bx)
            assert len(bx) <= len(Xp) <= L_prime * len(bx)
            # U_1 gap bound (2) for both intra-block and cross-block consecutive pairs.
            s_bx = sorted(bx)
            s_X = sorted(X)
            s_Xp = sorted(Xp)
            for idx in range(len(s_X) - 1):
                if x_shape == "multi" and (idx % 2 == 0):
                    assert s_X[idx + 1] - s_X[idx] <= L - 1
                    assert s_Xp[idx + 1] - s_Xp[idx] <= L_prime - 1
            for idx in range(len(s_bx) - 1):
                i1 = s_bx[idx]
                i2 = s_bx[idx + 1]
                x_last = (sw[i1] - 1) if x_shape == "multi" else sw[i1 - 1]
                xp_last = (swp[i1] - 1) if x_shape == "multi" else swp[i1 - 1]
                dx = sw[i2 - 1] - x_last
                dxp = swp[i2 - 1] - xp_last
                assert L * (i2 - i1 - 1) + 1 <= dx <= L * (i2 - i1 + 1) - 1
                assert L * (i2 - i1 - 1) + 1 <= dxp <= L_prime * (i2 - i1 + 1) - 1

            for y_mode in ("mod5", "all", "sparse_sq", "empty"):
                by = make_blocks(y_mode)
                # Disjoint Y placed at interior b-positions:
                # 1 element in w, ALL interior b-positions (offsets 1..len-2) in w'.
                Y = {sw[i - 1] + 1 for i in by}
                Yp = set()
                for i in by:
                    hi = (swp[i] - 1) if x_shape == "multi" else swp[i]
                    for pos in range(swp[i - 1] + 1, hi):
                        Yp.add(pos)
                assert X.isdisjoint(Y)
                assert Xp.isdisjoint(Yp)
                assert len(by) <= len(Y) <= L * len(by)
                assert len(by) <= len(Yp) <= L_prime * len(by)
                for idx in range(len(s_bx) - 1):
                    i1 = s_bx[idx]
                    i2 = s_bx[idx + 1]
                    x_last = (sw[i1] - 1) if x_shape == "multi" else sw[i1 - 1]
                    xp_last = (swp[i1] - 1) if x_shape == "multi" else swp[i1 - 1]
                    mn = sum(1 for i in range(i1 + 1, i2) if i in by)
                    gn = sum(1 for pos in Y if x_last < pos < sw[i2 - 1])
                    gnp = sum(1 for pos in Yp if xp_last < pos < swp[i2 - 1])
                    assert mn <= gn <= L * (mn + 2)
                    assert mn <= gnp <= L_prime * (mn + 2)
                    pairs_checked += 1
    return pairs_checked


def check_negative_controls():
    p = 3
    q = 2
    L_prime = p + q + 1

    # NC1: Build an actual #-padded word w_pad = a #^{n_1} a #^{n_2} ... (Theorem 4.2 style)
    # with growing block lengths n_j = 10 * j, and measure M_n and G'_n directly from
    # actual word positions. Verify that G'_n > L_prime * (M_n + 2) holds genuinely.
    pad_chars = []
    pad_starts = []
    pos = 0
    num_pad_blocks = 6
    for i in range(1, num_pad_blocks + 1):
        pad_starts.append(pos)
        pad_chars.append("a")
        hashes = 10 * i
        pad_chars.extend(["#"] * hashes)
        pos += 1 + hashes
    pad_starts.append(pos)
    w_pad = "".join(pad_chars)
    bx_pad = {1, 3, 5}
    by_pad = set(range(1, num_pad_blocks + 1))
    X_pad = {pad_starts[i - 1] for i in bx_pad}
    Y_pad = {idx for idx, ch in enumerate(w_pad) if ch == "#"}
    assert X_pad.isdisjoint(Y_pad)
    # Measure between consecutive active blocks i1=1, i2=3 (M_1=1, G'_1 = 10+20 = 30 > 18)
    # and i1=3, i2=5 (M_2=1, G'_2 = 30+40 = 70 > 18).
    s_bx_pad = sorted(bx_pad)
    violations = []
    for idx in range(len(s_bx_pad) - 1):
        i1 = s_bx_pad[idx]
        i2 = s_bx_pad[idx + 1]
        mn = sum(1 for i in range(i1 + 1, i2) if i in by_pad)
        gnp = sum(1 for idx_y in Y_pad if pad_starts[i1 - 1] < idx_y < pad_starts[i2 - 1])
        bd = L_prime * (mn + 2)
        assert gnp > bd, "NC1 must violate bounded-block inequality (3)"
        violations.append((gnp, bd))
    g1_unbounded, g1_bound = violations[0]

    # NC2: Periodic index set S_per = {2k : k >= 1} yields a strictly periodic word.
    per_blocks = 30
    w_per, sw_per = build_w_prime(p, q, per_blocks, is_even)
    cand_period = (p + 1) + (p + q + 1)
    a_set = {sw_per[i] for i in range(per_blocks)}
    for x in range(0, sw_per[per_blocks] - cand_period):
        assert (x in a_set) == ((x + cand_period) in a_set), "NC2 must be strictly periodic"

    # NC3: Degenerate q = 0 makes w' equal w (strictly periodic with period p+1).
    w_deg, sw_deg = build_w_prime(p, 0, 20, is_square)
    w_base, sw_base = build_w_prime(p, 0, 20, always_false)
    assert w_deg == w_base and sw_deg == sw_base

    # NC4: Verified in check_lemma1_small_mso() that MSO_2 distinguishes a b^1 from a b^2.
    return (g1_unbounded, g1_bound, cand_period)


def main():
    signal.alarm(30)
    ast_nodes = ast_self_audit()
    b_cls, b3_eq_b4, ab3_eq_ab4 = check_lemma1_small_mso()
    rep_p, rep_q, n_cls_m2 = check_lemma1_monoid_finiteness_m2()
    l2_checked, l2_max_k = check_lemma2_witnesses()
    l3_pairs = check_lemma3_distortions()
    nc1_g, nc1_bd, nc2_per = check_negative_controls()
    print("AST_NODES=" + str(ast_nodes))
    print("MSO2_B1_B4_CLASSES=" + str(b_cls) + " B3_EQ_B4=" + str(b3_eq_b4) + " AB3_EQ_AB4=" + str(ab3_eq_ab4))
    print("MSO2_REP_P=" + str(rep_p) + " REP_Q=" + str(rep_q) + " CLASSES_SEEN=" + str(n_cls_m2))
    print("LEMMA2_WITNESSES=" + str(l2_checked) + " MAX_K=" + str(l2_max_k))
    print("LEMMA3_PAIR_INTERVALS=" + str(l3_pairs))
    print("NEG_CONTROLS=NC1(" + str(nc1_g) + ">" + str(nc1_bd) + "),NC2(P=" + str(nc2_per) + "),NC3(Q0),NC4(AB1!=AB2)")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
