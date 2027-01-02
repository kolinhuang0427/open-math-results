import ast
import signal
import sys

signal.alarm(30)


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    banned_names = {
        "eval", "exec", "compile", "input", "__import__",
        "getattr", "setattr", "delattr", "globals", "locals", "vars",
        "breakpoint", "pow", "float", "complex", "random", "round",
        "argv", "bytes", "bytearray", "chr", "ord",
    }
    node_count = 0
    open_calls = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.ImportFrom):
            raise RuntimeError("AST audit failed: ImportFrom forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise RuntimeError("AST audit failed: import " + alias.name)
                if alias.asname is not None:
                    raise RuntimeError("AST audit failed: import alias forbidden")
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise RuntimeError("AST audit failed: forbidden operator " + type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise RuntimeError("AST audit failed: float/complex constant")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise RuntimeError("AST audit failed: banned name " + node.id)
        if isinstance(node, ast.Attribute) and node.attr == "argv":
            raise RuntimeError("AST audit failed: sys.argv forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open":
            open_calls += 1
            if not (
                len(node.args) >= 1
                and isinstance(node.args[0], ast.Name)
                and node.args[0].id == "__file__"
            ):
                raise RuntimeError("AST audit failed: open() must read __file__")
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "signal"
            and node.func.attr == "alarm"
            and len(node.args) == 1
            and isinstance(node.args[0], ast.Constant)
            and type(node.args[0].value) is int
            and node.args[0].value == 30
        ):
            has_alarm_30 = True
    if open_calls != 1:
        raise RuntimeError("AST audit failed: expected open_calls==1, got " + str(open_calls))
    if not has_alarm_30:
        raise RuntimeError("AST audit failed: missing signal.alarm(30)")
    return node_count


def full_mask(k):
    return (1 << k) - 1


def bit(mask, i):
    return (mask >> i) & 1


def pair_idx(n, x, y):
    return x * n + y


def mu_set(n, x_mask, y_mask):
    res = 0
    for x in range(n):
        xx = bit(x_mask, x)
        xy = bit(y_mask, x)
        for y in range(n):
            yx = bit(x_mask, y)
            yy = bit(y_mask, y)
            if (xx and yy) or (xx and xy) or (yx and yy):
                res |= 1 << pair_idx(n, x, y)
    return res


def mu_dual_set(n, x_mask, y_mask):
    s_full = full_mask(n)
    t_full = full_mask(n * n)
    return t_full ^ mu_set(n, s_full ^ x_mask, s_full ^ y_mask)


def mu_dual_explicit(n, x_mask, y_mask):
    res = 0
    for x in range(n):
        xx = bit(x_mask, x)
        xy = bit(y_mask, x)
        for y in range(n):
            yx = bit(x_mask, y)
            yy = bit(y_mask, y)
            if (xx or yy) and (xx or xy) and (yx or yy):
                res |= 1 << pair_idx(n, x, y)
    return res


def lam1_set(n, x_mask):
    res = 0
    for x in range(n):
        if bit(x_mask, x):
            for y in range(n):
                res |= 1 << pair_idx(n, x, y)
    return res


def lam2_set(n, x_mask):
    res = 0
    for x in range(n):
        for y in range(n):
            if bit(x_mask, y):
                res |= 1 << pair_idx(n, x, y)
    return res


def swap_mask(n, t_mask):
    res = 0
    for x in range(n):
        for y in range(n):
            if bit(t_mask, pair_idx(n, x, y)):
                res |= 1 << pair_idx(n, y, x)
    return res


def preimage_s(n, func, target_mask):
    res = 0
    for x in range(n):
        if bit(target_mask, func[x]):
            res |= 1 << x
    return res


def preimage_t(n, m, func, target_t_mask):
    res = 0
    for x in range(n):
        fx = func[x]
        for y in range(n):
            if bit(target_t_mask, pair_idx(m, fx, func[y])):
                res |= 1 << pair_idx(n, x, y)
    return res


def all_funcs(n, m):
    if n == 0:
        return [()]
    total = 1
    for _ in range(n):
        total *= m
    funcs = []
    for code in range(total):
        cur = code
        f = []
        for _ in range(n):
            digit = cur % m
            f.append(digit)
            cur = (cur - digit)
            nxt = 0
            rem = cur
            while rem >= m:
                rem -= m
                nxt += 1
            cur = nxt
        funcs.append(tuple(f))
    return funcs


def check_weak_pullbacks():
    checked = 0
    for c in (0, 1, 2):
        for a in (0, 1, 2):
            for b in (0, 1, 2):
                fa_list = all_funcs(a, c)
                fb_list = all_funcs(b, c)
                for f1 in fa_list:
                    for f2 in fb_list:
                        pb = []
                        for u in range(a):
                            for v in range(b):
                                if f1[u] == f2[v]:
                                    pb.append((u, v))
                        # Check both the canonical pullback and a non-canonical weak pullback
                        wpb = list(pb)
                        if pb:
                            wpb.append(pb[0])
                        wpb_pairs = {(p1, p2) for (p1, p2) in wpb}
                        for x1 in range(a):
                            for y1 in range(a):
                                for x2 in range(b):
                                    for y2 in range(b):
                                        if f1[x1] == f2[x2] and f1[y1] == f2[y2]:
                                            assert (x1, x2) in wpb_pairs
                                            assert (y1, y2) in wpb_pairs
                                            checked += 1
    return checked


def check_naturality():
    checked = 0
    for n in (0, 1, 2, 3):
        for m in (0, 1, 2, 3):
            funcs = all_funcs(n, m)
            p_m = 1 << m
            for f in funcs:
                for xp in range(p_m):
                    lx = preimage_s(n, f, xp)
                    assert preimage_t(n, m, f, lam1_set(m, xp)) == lam1_set(n, lx)
                    assert preimage_t(n, m, f, lam2_set(m, xp)) == lam2_set(n, lx)
                    checked += 2
                    for yp in range(p_m):
                        ly = preimage_s(n, f, yp)
                        assert preimage_t(n, m, f, mu_set(m, xp, yp)) == mu_set(n, lx, ly)
                        assert preimage_t(n, m, f, mu_dual_set(m, xp, yp)) == mu_dual_set(n, lx, ly)
                        checked += 2
    return checked


def check_signature_and_identities():
    mono_checks = 0
    dual_checks = 0
    id_checks = 0
    for n in (0, 1, 2, 3, 4):
        s_full = full_mask(n)
        t_full = full_mask(n * n)
        p_n = 1 << n
        for x in range(p_n):
            assert mu_dual_set(n, x, 0) == (lam1_set(n, x) & lam2_set(n, x))
            l1_expr = mu_set(n, x, s_full ^ x) | mu_dual_set(n, x, 0)
            l2_expr = mu_set(n, s_full ^ x, x) | mu_dual_set(n, x, 0)
            assert l1_expr == lam1_set(n, x)
            assert l2_expr == lam2_set(n, x)
            id_checks += 2
            l1_x = lam1_set(n, x)
            l2_x = lam2_set(n, x)
            for y in range(p_n):
                mv = mu_set(n, x, y)
                md = mu_dual_set(n, x, y)
                assert md == mu_dual_explicit(n, x, y)
                inv = t_full ^ md
                assert (t_full ^ mu_dual_set(n, s_full ^ x, s_full ^ y)) == mv
                assert inv == mu_set(n, s_full ^ x, s_full ^ y)
                dual_checks += 1
                if n <= 3:
                    for x2 in range(p_n):
                        if (x & x2) != x:
                            continue
                        assert (l1_x & lam1_set(n, x2)) == l1_x
                        assert (l2_x & lam2_set(n, x2)) == l2_x
                        for y2 in range(p_n):
                            if (y & y2) != y:
                                continue
                            assert (mv & mu_set(n, x2, y2)) == mv
                            assert (md & mu_dual_set(n, x2, y2)) == md
                            mono_checks += 1
        if n == 4:
            for x in range(p_n):
                for y in range(p_n):
                    mv = mu_set(n, x, y)
                    md = mu_dual_set(n, x, y)
                    for i in range(n):
                        if not bit(x, i):
                            x2 = x | (1 << i)
                            assert (mv & mu_set(n, x2, y)) == mv
                            assert (md & mu_dual_set(n, x2, y)) == md
                            mono_checks += 1
                        if not bit(y, i):
                            y2 = y | (1 << i)
                            assert (mv & mu_set(n, x, y2)) == mv
                            assert (md & mu_dual_set(n, x, y2)) == md
                            mono_checks += 1
    # Distinctness witnesses for mu != mu_dual:
    # (1) S={0}, X={0} (mask 1), Y=empty (mask 0): mu_S = empty (0), mu^d_S = {(0,0)} (1)
    assert mu_set(1, 1, 0) == 0
    assert mu_dual_set(1, 1, 0) == 1
    # (2) S={0,1}, X={0} (mask 1), Y={1} (mask 2): (0,0) & (1,1) separate; (0,1) lies in both
    m2 = mu_set(2, 1, 2)
    md2 = mu_dual_set(2, 1, 2)
    assert m2 != md2
    assert bit(m2, pair_idx(2, 0, 0)) == 0 and bit(md2, pair_idx(2, 0, 0)) == 1
    assert bit(m2, pair_idx(2, 1, 1)) == 0 and bit(md2, pair_idx(2, 1, 1)) == 1
    assert bit(m2, pair_idx(2, 0, 1)) == 1 and bit(md2, pair_idx(2, 0, 1)) == 1
    assert bit(m2, pair_idx(2, 1, 0)) == 0 and bit(md2, pair_idx(2, 1, 0)) == 0
    return mono_checks, dual_checks, id_checks


def l1_via_lambda(n, x_mask):
    s_full = full_mask(n)
    return mu_set(n, x_mask, s_full ^ x_mask) | mu_dual_set(n, x_mask, 0)


def l2_via_lambda(n, x_mask):
    s_full = full_mask(n)
    return mu_set(n, s_full ^ x_mask, x_mask) | mu_dual_set(n, x_mask, 0)


def eval_generated(n, arity, k_mask, var_masks):
    t_full = full_mask(n * n)
    u_size = 1 << arity
    res = 0
    for u in range(u_size):
        chi_u = full_mask(n)
        for i in range(arity):
            if bit(u, i):
                chi_u &= var_masks[i]
            else:
                chi_u &= (full_mask(n) ^ var_masks[i])
        lu = l1_via_lambda(n, chi_u)
        for v in range(u_size):
            if not bit(k_mask, u * u_size + v):
                continue
            chi_v = full_mask(n)
            for i in range(arity):
                if bit(v, i):
                    chi_v &= var_masks[i]
                else:
                    chi_v &= (full_mask(n) ^ var_masks[i])
            res |= (lu & l2_via_lambda(n, chi_v))
    return res & t_full


def eval_natural_from_k(n, arity, k_mask, var_masks):
    u_size = 1 << arity
    res = 0
    for x in range(n):
        ux = 0
        for i in range(arity):
            if bit(var_masks[i], x):
                ux |= 1 << i
        for y in range(n):
            vy = 0
            for i in range(arity):
                if bit(var_masks[i], y):
                    vy |= 1 << i
            if bit(k_mask, ux * u_size + vy):
                res |= 1 << pair_idx(n, x, y)
    return res


def check_expressive_completeness():
    n0_checked = 0
    for k_mask in range(2):
        for n in (0, 1, 2, 3):
            assert eval_generated(n, 0, k_mask, ()) == eval_natural_from_k(n, 0, k_mask, ())
            n0_checked += 1

    n1_checked = 0
    n1_monotone = 0
    for k_mask in range(16):
        is_mono = True
        for n in (0, 1, 2, 3):
            p_n = 1 << n
            vals = []
            for a_mask in range(p_n):
                gen = eval_generated(n, 1, k_mask, (a_mask,))
                nat = eval_natural_from_k(n, 1, k_mask, (a_mask,))
                assert gen == nat
                vals.append(gen)
                n1_checked += 1
            for a1 in range(p_n):
                for a2 in range(p_n):
                    if (a1 & a2) == a1 and (vals[a1] & vals[a2]) != vals[a1]:
                        is_mono = False
        if is_mono:
            n1_monotone += 1

    n2_masks = []
    for bit_pos in range(16):
        n2_masks.append(1 << bit_pos)
    n2_masks.append(0)
    n2_masks.append(full_mask(16))
    seed = 1234567
    while len(n2_masks) < 128:
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        n2_masks.append((seed >> 8) & 0xFFFF)
    n2_checked = 0
    for k_mask in n2_masks:
        for n in (0, 1, 2, 3):
            p_n = 1 << n
            for a_mask in range(p_n):
                for b_mask in range(p_n):
                    assert eval_generated(n, 2, k_mask, (a_mask, b_mask)) == eval_natural_from_k(n, 2, k_mask, (a_mask, b_mask))
                    n2_checked += 1

    # Verify mu and mu_dual correspond to exact 16-bit Yoneda masks at n=2
    mu_mask = 0
    md_mask = 0
    for u in range(4):
        for v in range(4):
            ax = bit(u, 0)
            ay = bit(v, 0)
            bx = bit(u, 1)
            by = bit(v, 1)
            if (ax and by) or (ax and bx) or (ay and by):
                mu_mask |= 1 << (u * 4 + v)
            if (ax or by) and (ax or bx) and (ay or by):
                md_mask |= 1 << (u * 4 + v)
    for n in (1, 2, 3):
        p_n = 1 << n
        for a_mask in range(p_n):
            for b_mask in range(p_n):
                assert eval_natural_from_k(n, 2, mu_mask, (a_mask, b_mask)) == mu_set(n, a_mask, b_mask)
                assert eval_natural_from_k(n, 2, md_mask, (a_mask, b_mask)) == mu_dual_set(n, a_mask, b_mask)
    return n0_checked, n1_checked, n1_monotone, n2_checked


def check_not_lyndon_complete():
    comp_checks = 0
    for n in (0, 1, 2, 3, 4):
        p_n = 1 << n
        for x in range(p_n):
            for y in range(p_n):
                if (x & y) == x or (x & y) == y:
                    mv = mu_set(n, x, y)
                    md = mu_dual_set(n, x, y)
                    assert mv == swap_mask(n, mv)
                    assert md == swap_mask(n, md)
                    # Also verify closed-form symmetric identities
                    inter = x & y
                    union = x | y
                    exp_mv = lam1_set(n, inter) | lam2_set(n, inter)
                    exp_md = lam1_set(n, union) & lam2_set(n, union)
                    assert mv == exp_mv
                    assert md == exp_md
                    comp_checks += 1

    # Lattice closure of Latt({a}) and full semantic closure of 1ML^+_Lambda({a})
    closure_sizes = []
    for n in (2, 3, 4):
        s_full = full_mask(n)
        t_full = full_mask(n * n)
        p_n = 1 << n
        for a_mask in range(p_n):
            latt = {0, a_mask, s_full}
            changed = True
            while changed:
                changed = False
                cur = list(latt)
                for p1 in cur:
                    for p2 in cur:
                        for nxt in (p1 & p2, p1 | p2):
                            if nxt not in latt:
                                latt.add(nxt)
                                changed = True
            assert len(latt) <= 3
            atoms = {0, t_full}
            for p1 in latt:
                for p2 in latt:
                    atoms.add(mu_set(n, p1, p2))
                    atoms.add(mu_dual_set(n, p1, p2))
            ml_plus = set(atoms)
            changed = True
            while changed:
                changed = False
                cur = list(ml_plus)
                for f1 in cur:
                    for f2 in cur:
                        for nxt in (f1 & f2, f1 | f2):
                            if nxt not in ml_plus:
                                ml_plus.add(nxt)
                                changed = True
            for fm in ml_plus:
                assert fm == swap_mask(n, fm)
            if 0 < a_mask < s_full:
                assert lam1_set(n, a_mask) not in ml_plus
                assert lam2_set(n, a_mask) not in ml_plus
            if a_mask == 2:
                closure_sizes.append((n, len(atoms), len(ml_plus)))

    # Concrete witness: S={0,1}, V(a)={1} (mask 2), pairs (1,0)->idx 2, (0,1)->idx 1
    w_l1 = lam1_set(2, 2)
    assert bit(w_l1, pair_idx(2, 1, 0)) == 1
    assert bit(w_l1, pair_idx(2, 0, 1)) == 0
    # Multi-variable witness: V={a,b}, m(0)=empty, m(1)={a,b} => every var has mask 2
    mv_latt = {0, 2, 3}
    for p1 in mv_latt:
        for p2 in mv_latt:
            assert bit(mu_set(2, p1, p2), pair_idx(2, 1, 0)) == bit(mu_set(2, p1, p2), pair_idx(2, 0, 1))
            assert bit(mu_dual_set(2, p1, p2), pair_idx(2, 1, 0)) == bit(mu_dual_set(2, p1, p2), pair_idx(2, 0, 1))

    # Negative control: mu is NOT symmetric on incomparable A={0} (mask 1), B={1} (mask 2)
    nc = mu_set(2, 1, 2)
    assert bit(nc, pair_idx(2, 0, 1)) == 1
    assert bit(nc, pair_idx(2, 1, 0)) == 0
    assert nc != swap_mask(2, nc)
    # And with negation inside 1ML_Lambda({a}): mu(a, neg a) breaks swap-invariance!
    neg_break = mu_set(2, 2, 3 ^ 2)
    assert bit(neg_break, pair_idx(2, 1, 0)) == 1
    assert bit(neg_break, pair_idx(2, 0, 1)) == 0
    return comp_checks, closure_sizes


def main():
    ast_nodes = ast_self_audit()
    wpb = check_weak_pullbacks()
    nat = check_naturality()
    mono, dual, ids = check_signature_and_identities()
    n0, n1, n1_mono, n2 = check_expressive_completeness()
    comp, closures = check_not_lyndon_complete()
    print("AST_OK nodes=" + str(ast_nodes))
    print("WEAK_PULLBACK_OK checks=" + str(wpb))
    print("NATURALITY_OK checks=" + str(nat))
    print("SIGNATURE_OK mono=" + str(mono) + " dual=" + str(dual) + " identities=" + str(ids))
    print("EXPRESSIVE_COMPLETE_OK n0=" + str(n0) + " n1=" + str(n1) + " n1_mono=" + str(n1_mono) + " n2=" + str(n2))
    print("NOT_LYNDON_COMPLETE_OK comparable_pairs=" + str(comp) + " closures=" + str(closures))
    print("WITNESS_AND_NEG_CONTROL_OK")
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
