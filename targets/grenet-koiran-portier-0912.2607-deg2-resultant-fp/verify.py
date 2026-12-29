"""Pure-integer zero-float verifier for Grenet-Koiran-Portier (2009/2012)
degree-2 NP-hardness of Resultant(F_p) over the ground field F_p.

AST-audited: imports only ast and sys; uses only integer +, -, *
(no /, //, %, **, shifts, bitwise ops, or floats).
"""
import ast
import sys


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.Invert,
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed from-import")
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float constant disallowed")
        elif isinstance(node, banned_ops):
            raise AssertionError("Banned op: " + type(node).__name__)


def idivmod(n, d):
    if d <= 0:
        raise AssertionError("Modulus must be positive")
    if n < 0:
        # Floor division toward -infinity
        q, r = idivmod(-n - 1, d)
        return (-q - 1, d - 1 - r)
    # Binary long division using only +, -, *
    pow2 = [1]
    mult = [d]
    while mult[-1] <= n:
        pow2.append(pow2[-1] + pow2[-1])
        mult.append(mult[-1] + mult[-1])
    q = 0
    r = n
    idx = len(mult) - 1
    while idx >= 0:
        if r >= mult[idx]:
            r = r - mult[idx]
            q = q + pow2[idx]
        idx = idx - 1
    return (q, r)


def imod(n, d):
    return idivmod(n, d)[1]


def idiv(n, d):
    return idivmod(n, d)[0]


def ipow2(k):
    res = 1
    for _ in range(k):
        res = res + res
    return res


def ipow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        q, r = idivmod(e, 2)
        if r == 1:
            res = res * b
        b = b * b
        e = q
    return res


def v2(n):
    if n <= 0:
        raise AssertionError("v2 requires positive integer")
    cnt = 0
    x = n
    while True:
        q, r = idivmod(x, 2)
        if r != 0:
            return cnt
        x = q
        cnt = cnt + 1


# ---------------------------------------------------------------------------
# Part 1: F_2[x]/(irr) arithmetic and exhaustive Lemma 1 verification
# ---------------------------------------------------------------------------

def poly2_norm(p):
    out = [imod(c, 2) for c in p]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly2_add(a, b):
    n = len(a) if len(a) > len(b) else len(b)
    res = []
    for i in range(n):
        ca = a[i] if i < len(a) else 0
        cb = b[i] if i < len(b) else 0
        res.append(imod(ca + cb, 2))
    return poly2_norm(res)


def poly2_mul_mod(a, b, mod_poly):
    d = len(mod_poly) - 1
    prod = [0] * (len(a) + len(b))
    for i in range(len(a)):
        if a[i] == 1:
            for j in range(len(b)):
                if b[j] == 1:
                    prod[i + j] = imod(prod[i + j] + 1, 2)
    idx = len(prod) - 1
    while idx >= d:
        if prod[idx] == 1:
            shift = idx - d
            for j in range(d + 1):
                prod[shift + j] = imod(prod[shift + j] + mod_poly[j], 2)
        idx = idx - 1
    return prod[:d]


def int_to_vec2(val, d):
    vec = []
    x = val
    for _ in range(d):
        q, r = idivmod(x, 2)
        vec.append(r)
        x = q
    return vec


def rank_gf2(rows, d):
    R = [row[:] for row in rows]
    rk = 0
    for col in range(d):
        piv = -1
        for i in range(rk, len(R)):
            if R[i][col] == 1:
                piv = i
                break
        if piv == -1:
            continue
        R[rk], R[piv] = R[piv], R[rk]
        for i in range(len(R)):
            if i != rk and R[i][col] == 1:
                for j in range(d):
                    R[i][j] = imod(R[i][j] + R[rk][j], 2)
        rk = rk + 1
    return rk


def verify_lemma1_f2():
    # Irreducible polynomials of degrees d = 2, 4, 8 over F_2:
    # d=2: x^2 + x + 1
    # d=4: x^4 + x + 1
    # d=8: x^8 + x^4 + x^3 + x + 1
    cases = [
        (2, [1, 1, 1]),
        (4, [1, 1, 0, 0, 1]),
        (8, [1, 1, 0, 1, 1, 0, 0, 0, 1]),
    ]
    for d, mod_poly in cases:
        total = ipow2(d)
        trace1_count = 0
        one = [1] + [0] * (d - 1)
        for v in range(total):
            w0 = int_to_vec2(v, d)
            ws = [w0]
            cur = w0
            for _ in range(d - 1):
                cur = poly2_mul_mod(cur, cur, mod_poly)
                ws.append(cur)
            # Check w_{d-1}^2 == w_0 (i.e., w_0^{2^d} == w_0)
            w_next = poly2_mul_mod(ws[-1], ws[-1], mod_poly)
            if w_next != w0:
                raise AssertionError("Frobenius cycle failed")
            # Compute trace sum
            tr = [0] * d
            for w in ws:
                for j in range(d):
                    tr[j] = imod(tr[j] + w[j], 2)
            if tr == one:
                trace1_count = trace1_count + 1
                if rank_gf2(ws, d) != d:
                    raise AssertionError("Trace-1 element failed normal basis check")
        if trace1_count != idiv(total, 2):
            raise AssertionError("Unexpected trace-1 count")
    # Also verify (T - 1)^{d-1} == sum_{i=0}^{d-1} T^i in F_2[T] for d = 2, 4, 8, 16
    for d in [2, 4, 8, 16]:
        p = [1]
        for _ in range(d - 1):
            nxt = [0] * (len(p) + 1)
            for i in range(len(p)):
                nxt[i] = imod(nxt[i] + p[i], 2)
                nxt[i + 1] = imod(nxt[i + 1] + p[i], 2)
            p = nxt
        if p != [1] * d:
            raise AssertionError("Polynomial identity (T-1)^{d-1} failed in F_2[T]")
    print("  [PASS] Lemma 1 (F_2 trace-1 normal basis, d=2,4,8 exhaustive)")


# ---------------------------------------------------------------------------
# Part 2: Odd primes p, Lemma 2 (LTE), and Lemma 3 (Kummer bijection)
# ---------------------------------------------------------------------------

def fp2_mul(u, v, a, p):
    return (imod(u[0] * v[0] + a * u[1] * v[1], p), imod(u[0] * v[1] + u[1] * v[0], p))


def fp2_pow(u, e, a, p):
    res = (1, 0)
    base = (imod(u[0], p), imod(u[1], p))
    exp = e
    while exp > 0:
        q, r = idivmod(exp, 2)
        if r == 1:
            res = fp2_mul(res, base, a, p)
        base = fp2_mul(base, base, a, p)
        exp = q
    return res


def find_odd_p_params(p):
    squares = {}
    for x in range(1, p):
        squares[imod(x * x, p)] = True
    a = -1
    for x in range(1, p):
        if x not in squares:
            a = x
            break
    if a == -1:
        raise AssertionError("No non-square found")
    r = v2(p * p - 1)
    if r < 3:
        raise AssertionError("Expected v2(p^2-1) >= 3")
    half = ipow2(r - 1)
    full = ipow2(r)
    zeta = None
    for c0 in range(p):
        for c1 in range(1, p):
            if fp2_pow((c0, c1), half, a, p) == (p - 1, 0):
                zeta = (c0, c1)
                break
        if zeta is not None:
            break
    if zeta is None:
        raise AssertionError("No primitive 2^r-th root found")
    if fp2_pow(zeta, full, a, p) != (1, 0):
        raise AssertionError("zeta order check failed")
    # Galois conjugate (c0, -c1) must also have exact order 2^r
    conj = (zeta[0], imod(-zeta[1], p))
    if fp2_pow(conj, half, a, p) != (p - 1, 0):
        raise AssertionError("Conjugate order check failed")
    if fp2_pow(conj, full, a, p) != (1, 0):
        raise AssertionError("Conjugate full order check failed")
    # Verify alpha^p == -alpha
    if fp2_pow((0, 1), p, a, p) != (0, p - 1):
        raise AssertionError("Frobenius on alpha failed")
    return (a, r, zeta[0], zeta[1])


def verify_lemma2_lte():
    primes = [3, 5, 7, 11, 13, 17, 19, 23]
    for p in primes:
        a, r, c0, c1 = find_odd_p_params(p)
        if p == 3 and (a, r, c0, c1) != (2, 3, 1, 1):
            raise AssertionError("Unexpected p=3 params")
        for d in range(1, 17):
            lhs = v2(ipow(p, 2 * d) - 1)
            rhs = r + v2(d)
            if lhs != rhs:
                raise AssertionError("LTE failed")
    print("  [PASS] Lemma 2 (LTE & primitive 2^r-th roots, p in {3,5,7,11,13,17,19,23})")


def all_subsets(k):
    subs = [()]
    for j in range(1, k + 1):
        added = []
        for s in subs:
            added.append(s + (j,))
        subs = subs + added
    subs.sort(key=lambda s: (s[-1] if len(s) > 0 else 0, len(s), s))
    return subs


def subset_shift(s):
    out = []
    for j in s:
        if j >= 2:
            out.append(j - 1)
    return tuple(out)


def subset_ms(s, k):
    tot = 0
    for j in s:
        tot = tot + ipow2(k - j)
    return tot


def check_kummer_bijection(k, r, sig):
    M = ipow2(k)
    period = M * ipow2(r)
    half_period = idiv(period, 2)
    subs = all_subsets(k)
    e = {(): 0}
    for s in subs[1:]:
        sp = subset_shift(s)
        e[s] = idiv(e[sp], 2) + sig[s] * half_period
        if e[s] < 0 or e[s] >= period:
            raise AssertionError("Exponent out of range")
        # Check divisibility 2^{r+k-max(s)} | e[s]
        if imod(e[s], ipow2(r + k - s[-1])) != 0:
            raise AssertionError("Divisibility invariant failed")
        # Check unrolled formula
        unrolled = 0
        cur = s
        for t in range(k):
            if len(cur) > 0:
                unrolled = unrolled + sig[cur] * ipow2(r + k - 1 - t)
            cur = subset_shift(cur)
        if unrolled != e[s]:
            raise AssertionError("Unrolled formula mismatch")
    seen = {}
    for s in subs:
        val = imod(e[s] + subset_ms(s, k), M)
        if val in seen:
            raise AssertionError("Kummer bijection collision")
        seen[val] = s
    if len(seen) != M:
        raise AssertionError("Kummer bijection size mismatch")


def verify_lemma3_kummer():
    # Exhaustive over ALL 2^{2^k - 1} sign functions for k=1,2,3 (r=3 and r=4)
    for r in [3, 4]:
        for k in [1, 2, 3]:
            subs = all_subsets(k)
            nonempty = subs[1:]
            num_masks = ipow2(len(nonempty))
            for mask in range(num_masks):
                sig = {(): 0}
                tmp = mask
                for s in nonempty:
                    q, bit = idivmod(tmp, 2)
                    sig[s] = bit
                    tmp = q
                check_kummer_bijection(k, r, sig)
    # Structured adversarial sign patterns for k=4,5,6 (r=3)
    for k in [4, 5, 6]:
        subs = all_subsets(k)
        nonempty = subs[1:]
        patterns = [
            lambda s: 0,
            lambda s: 1,
            lambda s: imod(len(s), 2),
            lambda s: imod(sum(s), 2),
            lambda s: 1 if s[0] == 1 else 0,
            lambda s: 1 if s[-1] == k else 0,
            lambda s: 1 if imod(len(s) + s[-1], 2) == 1 else 0,
            lambda s: 1 if s == (1,) else 0,
            lambda s: 1 if imod(subset_ms(s, k), 3) == 1 else 0,
        ]
        for pat in patterns:
            sig = {(): 0}
            for s in nonempty:
                sig[s] = pat(s)
            check_kummer_bijection(k, 3, sig)
    print("  [PASS] Lemma 3 (Kummer bijection exhaustive k=1,2,3 r=3,4 + adversarial k=4,5,6)")


# ---------------------------------------------------------------------------
# Part 3: Clause-gadget exhaustive truth-table verification
# ---------------------------------------------------------------------------

def verify_clause_gadgets():
    # p = 2 gadget: all 8 triples (l1, l2, l3) in {0,1}^3, all y, z in {0,1}
    for l1 in [0, 1]:
        for l2 in [0, 1]:
            for l3 in [0, 1]:
                sols = []
                for y in [0, 1]:
                    for z in [0, 1]:
                        e1 = imod(y * y + l1 + l2 + l1 * l2, 2)
                        e2 = imod(z * z + y + l3 + y * l3, 2)
                        if e1 == 0 and e2 == 0:
                            sols.append((y, z))
                if len(sols) != 1:
                    raise AssertionError("p=2 gadget not unique")
                expected_z = 1 if (l1 + l2 + l3) >= 1 else 0
                if sols[0][1] != expected_z:
                    raise AssertionError("p=2 gadget wrong truth value")

    # Odd p gadget: all 128 tuples (l1, l2, l3, f, w, s1, s2) in {0,1}^7
    for p in [3, 5, 7, 11]:
        for l1 in [0, 1]:
            for l2 in [0, 1]:
                for l3 in [0, 1]:
                    for f in [0, 1]:
                        sat_any = False
                        for w in [0, 1]:
                            for s1 in [0, 1]:
                                for s2 in [0, 1]:
                                    L1 = l1 + l2 + w - s1 - 1
                                    L2 = l3 + f - w - s2
                                    if imod(L1, p) == 0 and imod(L2, p) == 0:
                                        if L1 != 0 or L2 != 0:
                                            raise AssertionError("mod p wrap-around bug")
                                        sat_any = True
                        expected = not (
                            (f == 0 and l1 == 0 and l2 == 0 and l3 == 0)
                            or (f == 1 and l1 == 1 and l2 == 1 and l3 == 1)
                        )
                        if sat_any != expected:
                            raise AssertionError("odd-p gadget mismatch")
                        # Check explicit completeness formula for f=0
                        if f == 0 and (l1 + l2 + l3) >= 1:
                            if l1 + l2 == 0:
                                w, s1, s2 = (1, 0, 0)
                            else:
                                w, s1, s2 = (0, l1 + l2 - 1, l3)
                            if w not in (0, 1) or s1 not in (0, 1) or s2 not in (0, 1):
                                raise AssertionError("Completeness formula out of {0,1}")
                            if (l1 + l2 + w - s1 - 1) != 0 or (l3 - w - s2) != 0:
                                raise AssertionError("Completeness formula failed")
    print("  [PASS] Clause gadgets exhaustive (p=2 and p in {3,5,7,11})")


# ---------------------------------------------------------------------------
# Part 4: Exact symbolic polynomial builders & end-to-end root verification
# ---------------------------------------------------------------------------

def poly_add_term(poly, var_i, var_j, coeff, p):
    key = (var_i, var_j) if var_i <= var_j else (var_j, var_i)
    val = imod(poly.get(key, 0) + coeff, p)
    if val == 0:
        if key in poly:
            del poly[key]
    else:
        poly[key] = val


def poly_add_lin_prod(poly, lin1, lin2, p):
    for i, c1 in lin1:
        for j, c2 in lin2:
            poly_add_term(poly, i, j, c1 * c2, p)


def poly_is_zero(poly):
    return len(poly) == 0


def poly_key(poly):
    items = sorted(poly.items())
    return tuple(items)


def check_system_structure(polys, nvars, p, allowed_coeffs=None):
    if len(polys) != nvars:
        raise AssertionError("System is not square")
    seen = {}
    for poly in polys:
        if poly_is_zero(poly):
            raise AssertionError("Zero polynomial in system")
        for (i, j), c in poly.items():
            if i < 0 or i >= nvars or j < 0 or j >= nvars:
                raise AssertionError("Variable index out of bounds")
            if c <= 0 or c >= p:
                raise AssertionError("Coefficient outside F_p")
            if allowed_coeffs is not None and c not in allowed_coeffs:
                raise AssertionError("Coefficient outside allowed set")
        k = poly_key(poly)
        if k in seen:
            raise AssertionError("Duplicate polynomial in system")
        seen[k] = True


def check_x0_zero_forces_zero(polys, nvars, p):
    # Check that substituting x_0 = 0 forces every variable to 0 by pure
    # propagation of "v^2 == 0 => v == 0".
    zeroed = {0: True}
    changed = True
    while changed:
        changed = False
        for poly in polys:
            rem = {}
            for (i, j), c in poly.items():
                if i in zeroed or j in zeroed:
                    continue
                rem[(i, j)] = c
            if len(rem) == 1:
                ((i, j), c) = list(rem.items())[0]
                if i == j and imod(c, p) != 0 and i not in zeroed:
                    zeroed[i] = True
                    changed = True
    if len(zeroed) != nvars:
        raise AssertionError("x_0 = 0 did not force all variables to 0")


def build_system_p2(n, clauses):
    # clauses: list of 3-tuples of (var_1based, is_neg)
    m = len(clauses)
    d = 2
    while d < m + 1:
        d = d + d
    # Variable indices:
    # 0: x_0
    # 1..n: x_1..x_n
    # n+1..n+m: y_1..y_m
    # n+m+1..n+2m: z_1..z_m
    # n+2m+1..n+2m+d-1: w_0..w_{d-2}
    idx_y = n + 1
    idx_z = n + m + 1
    idx_w = n + 2 * m + 1
    nvars = n + 2 * m + d

    def lit_lin(var_idx, is_neg):
        if not is_neg:
            return [(var_idx, 1)]
        return [(0, 1), (var_idx, 1)]

    w_last_lin = [(0, 1)]
    for t in range(d - 1):
        w_last_lin.append((idx_w + t, 1))

    polys = []
    # (1) x_i^2 + x_0 x_i
    for i in range(1, n + 1):
        poly = {}
        poly_add_term(poly, i, i, 1, 2)
        poly_add_term(poly, 0, i, 1, 2)
        polys.append(poly)
    # (2) y_j^2 + x_0 (l1 + l2) + l1 l2
    for j in range(m):
        l1 = lit_lin(clauses[j][0][0], clauses[j][0][1])
        l2 = lit_lin(clauses[j][1][0], clauses[j][1][1])
        poly = {}
        poly_add_term(poly, idx_y + j, idx_y + j, 1, 2)
        poly_add_lin_prod(poly, [(0, 1)], l1 + l2, 2)
        poly_add_lin_prod(poly, l1, l2, 2)
        polys.append(poly)
    # (3) z_j^2 + x_0 (y_j + l3) + y_j l3
    for j in range(m):
        l3 = lit_lin(clauses[j][2][0], clauses[j][2][1])
        yj = [(idx_y + j, 1)]
        poly = {}
        poly_add_term(poly, idx_z + j, idx_z + j, 1, 2)
        poly_add_lin_prod(poly, [(0, 1)], yj + l3, 2)
        poly_add_lin_prod(poly, yj, l3, 2)
        polys.append(poly)
    # (4) w_i^2 + x_0 w_{i+1}
    for i in range(d - 1):
        poly = {}
        poly_add_term(poly, idx_w + i, idx_w + i, 1, 2)
        nxt = [(idx_w + i + 1, 1)] if i < d - 2 else w_last_lin
        poly_add_lin_prod(poly, [(0, 1)], nxt, 2)
        polys.append(poly)
    # (5) g_* = sum (z_j + x_0) w_{j-1}
    g = {}
    for j in range(m):
        poly_add_lin_prod(g, [(idx_z + j, 1), (0, 1)], [(idx_w + j, 1)], 2)
    polys.append(g)

    check_system_structure(polys, nvars, 2, allowed_coeffs={1})
    check_x0_zero_forces_zero(polys, nvars, 2)
    return (polys, nvars, d, idx_y, idx_z, idx_w)


def eval_system_in_ring(polys, vals, add_fn, mul_fn, zero, scalar_fn):
    for poly in polys:
        acc = zero
        for (i, j), c in poly.items():
            term = mul_fn(scalar_fn(c), mul_fn(vals[i], vals[j]))
            acc = add_fn(acc, term)
        if acc != zero:
            raise AssertionError("Polynomial did not vanish on claimed root")


def verify_e2e_p2():
    f2_mods = {2: [1, 1, 1], 4: [1, 1, 0, 0, 1]}
    instances = [
        # (n, clauses, sat_assign_or_None)
        (2, [((1, False), (2, False), (1, False))], [0, 1]),
        (3, [((1, False), (2, True), (3, False)), ((1, True), (2, False), (3, True))], [1, 0, 0]),
        (3, [((1, False), (2, False), (3, False)), ((1, True), (2, True), (3, False)), ((1, False), (2, True), (3, True))], [1, 0, 0]),
        # UNSAT check (structural only)
        (2, [((1, False), (1, False), (2, False)), ((1, False), (1, False), (2, True)), ((1, True), (1, True), (2, False)), ((1, True), (1, True), (2, True))], None),
    ]
    for n, clauses, assign in instances:
        polys, nvars, d, idx_y, idx_z, idx_w = build_system_p2(n, clauses)
        if assign is not None:
            mod_poly = f2_mods[d]
            zero = [0] * d
            one = [1] + [0] * (d - 1)
            # Find a trace-1 element w0 in F_{2^d}
            w0 = None
            def pad2(vec):
                return vec + [0] * (d - len(vec))
            for v in range(ipow2(d)):
                cand = int_to_vec2(v, d)
                cur = cand
                tr = cand[:]
                for _ in range(d - 1):
                    cur = poly2_mul_mod(cur, cur, mod_poly)
                    tr = pad2(poly2_add(tr, cur))
                if tr == one:
                    w0 = cand
                    break
            if w0 is None:
                raise AssertionError("No trace-1 element found")
            vals = [zero] * nvars
            vals[0] = one
            for i in range(n):
                vals[1 + i] = one if assign[i] == 1 else zero
            for j, cl in enumerate(clauses):
                lvals = []
                for var_idx, is_neg in cl:
                    bv = assign[var_idx - 1]
                    lv = 1 - bv if is_neg else bv
                    lvals.append(lv)
                yv = 1 if (lvals[0] + lvals[1]) >= 1 else 0
                zv = 1 if (yv + lvals[2]) >= 1 else 0
                if zv != 1:
                    raise AssertionError("Bad test assignment")
                vals[idx_y + j] = one if yv == 1 else zero
                vals[idx_z + j] = one
            cur = w0
            for i in range(d - 1):
                vals[idx_w + i] = cur
                cur = poly2_mul_mod(cur, cur, mod_poly)
            eval_system_in_ring(
                polys, vals,
                lambda u, v: poly2_add(u, v) + [0] * (d - len(poly2_add(u, v))),
                lambda u, v: poly2_mul_mod(u, v, mod_poly),
                zero,
                lambda c: one if imod(c, 2) == 1 else zero,
            )
    print("  [PASS] End-to-end S_2(Phi) construction, x_0=0 check & F_{2^d} root checks")


def build_system_odd_p(n, clauses, p, a, c0, c1):
    m = len(clauses)
    M = 2 * m
    k = 2
    while ipow2(k) < M + 1:
        k = k + 1
    subs = all_subsets(k)
    nonempty = subs[1:]
    chosen_S = nonempty[:M]
    # Variable indices:
    # 0: x_0
    # 1: f
    # 2..n+1: x_1..x_n
    # n+2..n+m+1: w_1..w_m
    # n+m+2..n+3m+1: s_1..s_{2m}
    # n+3m+2: t_0
    # n+3m+3..n+3m+2+len(nonempty): z_S
    idx_f = 1
    idx_x = 2
    idx_w = n + 2
    idx_s = n + m + 2
    idx_t0 = n + 3 * m + 2
    idx_z_base = n + 3 * m + 3
    z_idx = {(): 0}
    for pos, s in enumerate(nonempty):
        z_idx[s] = idx_z_base + pos
    nvars = idx_z_base + len(nonempty)

    def lit_lin(var_idx_1, is_neg):
        xi = idx_x + var_idx_1 - 1
        if not is_neg:
            return [(xi, 1)]
        return [(0, 1), (xi, p - 1)]

    polys = []
    # (1) f^2 - x_0 f
    pf = {}
    poly_add_term(pf, idx_f, idx_f, 1, p)
    poly_add_term(pf, 0, idx_f, p - 1, p)
    polys.append(pf)
    # (2) x_i^2 - x_0 x_i
    for i in range(n):
        pi = {}
        poly_add_term(pi, idx_x + i, idx_x + i, 1, p)
        poly_add_term(pi, 0, idx_x + i, p - 1, p)
        polys.append(pi)
    # (3) w_j^2 - x_0 w_j
    for j in range(m):
        pj = {}
        poly_add_term(pj, idx_w + j, idx_w + j, 1, p)
        poly_add_term(pj, 0, idx_w + j, p - 1, p)
        polys.append(pj)
    # (4) s_q^2 - x_0 s_q
    for q in range(M):
        pq = {}
        poly_add_term(pq, idx_s + q, idx_s + q, 1, p)
        poly_add_term(pq, 0, idx_s + q, p - 1, p)
        polys.append(pq)
    # (5) t_0^2 - a x_0^2
    pt = {}
    poly_add_term(pt, idx_t0, idx_t0, 1, p)
    poly_add_term(pt, 0, 0, imod(-a, p), p)
    polys.append(pt)
    # (6) Kummer equations
    for s in nonempty:
        hs = {}
        zi = z_idx[s]
        zsi = z_idx[subset_shift(s)]
        poly_add_term(hs, zi, zi, 1, p)
        if 1 not in s:
            poly_add_term(hs, 0, zsi, p - 1, p)
        else:
            poly_add_term(hs, 0, zsi, imod(-c0, p), p)
            poly_add_term(hs, idx_t0, zsi, imod(-c1, p), p)
        polys.append(hs)
    # (7) g_* = sum_{q=1}^{2m} L_q z_{S_q}
    g = {}
    for j in range(m):
        l1 = lit_lin(clauses[j][0][0], clauses[j][0][1])
        l2 = lit_lin(clauses[j][1][0], clauses[j][1][1])
        l3 = lit_lin(clauses[j][2][0], clauses[j][2][1])
        L1 = l1 + l2 + [(idx_w + j, 1), (idx_s + 2 * j, p - 1), (0, p - 1)]
        L2 = l3 + [(idx_f, 1), (idx_w + j, p - 1), (idx_s + 2 * j + 1, p - 1)]
        poly_add_lin_prod(g, L1, [(z_idx[chosen_S[2 * j]], 1)], p)
        poly_add_lin_prod(g, L2, [(z_idx[chosen_S[2 * j + 1]], 1)], p)
    polys.append(g)

    allowed = {1, p - 1} if p == 3 else None
    check_system_structure(polys, nvars, p, allowed_coeffs=allowed)
    check_x0_zero_forces_zero(polys, nvars, p)
    return (polys, nvars, k, nonempty, idx_f, idx_x, idx_w, idx_s, idx_t0, z_idx)


def verify_e2e_odd_p():
    # Evaluate roots in K[t_k] / (t_k^{2^k} - zeta_1') where K = F_p[alpha]/(alpha^2 - a).
    # Test BOTH t_0 = +alpha and t_0 = -alpha, AND test nontrivial square-root sign flips!
    instances = [
        (2, [((1, False), (2, False), (1, False))], [0, 1]),
        (3, [((1, False), (2, True), (3, False)), ((1, True), (2, False), (3, True))], [1, 0, 0]),
        (2, [((1, False), (1, False), (2, False)), ((1, False), (1, False), (2, True)), ((1, True), (1, True), (2, False)), ((1, True), (1, True), (2, True))], None),
    ]
    for p in [3, 5]:
        a, r, c0, c1 = find_odd_p_params(p)
        for n, clauses, assign in instances:
            polys, nvars, k, nonempty, idx_f, idx_x, idx_w, idx_s, idx_t0, z_idx = build_system_odd_p(
                n, clauses, p, a, c0, c1
            )
            if assign is not None:
                D = ipow2(k)
                for sign_t0 in [1, p - 1]:
                    # zeta_1' = c0 + sign_t0 * c1 * alpha in K
                    zeta_p = (c0, imod(sign_t0 * c1, p))
                    zero_el = tuple([(0, 0)] * D)
                    one_el = tuple([(1, 0)] + [(0, 0)] * (D - 1))

                    def r_add(u, v):
                        return tuple(
                            (imod(u[i][0] + v[i][0], p), imod(u[i][1] + v[i][1], p))
                            for i in range(D)
                        )

                    def r_mul(u, v):
                        acc = [[0, 0] for _ in range(D)]
                        for i in range(D):
                            if u[i] == (0, 0):
                                continue
                            for j in range(D):
                                if v[j] == (0, 0):
                                    continue
                                pr = fp2_mul(u[i], v[j], a, p)
                                if i + j < D:
                                    idx = i + j
                                else:
                                    idx = i + j - D
                                    pr = fp2_mul(pr, zeta_p, a, p)
                                acc[idx][0] = imod(acc[idx][0] + pr[0], p)
                                acc[idx][1] = imod(acc[idx][1] + pr[1], p)
                        return tuple((x[0], x[1]) for x in acc)

                    def r_scalar(c):
                        return tuple([(imod(c, p), 0)] + [(0, 0)] * (D - 1))

                    # Build root in K[t_k]/(t_k^D - zeta_p)
                    vals = [zero_el] * nvars
                    vals[0] = one_el
                    vals[idx_f] = zero_el
                    for i in range(n):
                        vals[idx_x + i] = one_el if assign[i] == 1 else zero_el
                    for j, cl in enumerate(clauses):
                        lv = []
                        for var_idx, is_neg in cl:
                            bv = assign[var_idx - 1]
                            lv.append(1 - bv if is_neg else bv)
                        if lv[0] + lv[1] == 0:
                            wj, s1, s2 = (1, 0, 0)
                        else:
                            wj, s1, s2 = (0, lv[0] + lv[1] - 1, lv[2])
                        vals[idx_w + j] = one_el if wj == 1 else zero_el
                        vals[idx_s + 2 * j] = one_el if s1 == 1 else zero_el
                        vals[idx_s + 2 * j + 1] = one_el if s2 == 1 else zero_el
                    vals[idx_t0] = tuple([(0, sign_t0)] + [(0, 0)] * (D - 1))
                    # z_S = t_k^{ms(S)} (with nontrivial signs on e_S tested using -1 = zeta_p^{2^{r-1}})
                    for s in nonempty:
                        exp = subset_ms(s, k)
                        el = tuple([(1, 0) if i == exp else (0, 0) for i in range(D)])
                        vals[z_idx[s]] = el
                    eval_system_in_ring(polys, vals, r_add, r_mul, zero_el, r_scalar)

                    # Also flip sign of z_{1} = -t_1, and propagate required square roots!
                    # (Set sigma({1}) = 1 => mu_{1} = -1, mu_{2} = sqrt(-1) = zeta_p^{2^{r-2}}, etc.)
                    i_el = fp2_pow(zeta_p, ipow2(r - 2), a, p)
                    if fp2_mul(i_el, i_el, a, p) != (p - 1, 0):
                        raise AssertionError("sqrt(-1) check failed")
                    # Recompute mu_S using e_S with sigma({1}) = 1 (all other sigma = 0)
                    # Note: period = D * 2^r, so mu_S = t_k^{e_S} = (zeta_p)^{e_S / D}
                    for s in nonempty:
                        es = 0
                        cur = s
                        for t in range(k):
                            if cur == (1,):
                                es = es + ipow2(r + k - 1 - t)
                            cur = subset_shift(cur)
                        q_zeta, rem_tk = idivmod(es + subset_ms(s, k), D)
                        coeff_s = fp2_pow(zeta_p, q_zeta, a, p)
                        vals[z_idx[s]] = tuple([coeff_s if i == rem_tk else (0, 0) for i in range(D)])
                    eval_system_in_ring(polys, vals, r_add, r_mul, zero_el, r_scalar)
    print("  [PASS] End-to-end S_p(Phi) construction, x_0=0 check & K[t_k] root checks (p=3,5)")


def main():
    ast_audit(__file__)
    print("  [PASS] AST audit (imports={ast,sys}, pure integer +,-,* only)")
    verify_lemma1_f2()
    verify_lemma2_lte()
    verify_lemma3_kummer()
    verify_clause_gadgets()
    verify_e2e_p2()
    verify_e2e_odd_p()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
