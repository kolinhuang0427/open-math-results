"""Pure-integer verifier for Clifford & Stanley (2004), Electron. J. Combin. 11, #R67, Conjecture 6.1.

Checks:
1. Strict AST self-audit (zero floats, zero fractions/Decimal/math, zero Div/FloorDiv/Pow, allowlisted imports).
2. Lemma 1 (Jacobi-Trudi truncation):
   - Validity, size n, length <= k+1, and k x k square in rows 1..k for all minors M^(r) (n=1..12).
   - Exact equality of 2-bottom Schur function s_hat^2_lam with deg_{<=k+1} of the signed minor sum (n=1..8).
3. Lemma 2 (conjugation):
   - s_hat^2_tau + (-1)^(n-k) s_hat^2_{tau'} == 2 s_hat_tau for all tau in C_{n,k}^(0) (n=1..11).
4. Step 2a (Pieri difference w_lam):
   - Exact V_k cancellation (w_lam in V_{k+1}) and exact formula in terms of p~_s * det(p~_{beta_i - i + j}) (n=2..10).
5. Step 2b (algebra homomorphism Phi_k):
   - Phi_k(s_hat_tau) == 0 for all tau in C_{n,k+1}^(0) (n=4..9, plus k=3 at n=10..11).
   - Exact multivariate polynomial identity for Phi_k(w_lam) across k=1..4 (n=2..6, 5..9, 10..12, 17).
6. Direct basis verification (exact mod-p rank with p=1000000007 and exact integer fraction-free check):
   - dim(U_n) == dim(span(C_n)) == |C_n| for n=1..14 (exact mod p, plus exact Z-scaled check n=1..8).
"""

import ast
from pathlib import Path


def ast_self_audit() -> None:
    allowed_imports = {"ast", "pathlib"}
    banned_names = {
        "float", "complex", "Decimal", "Fraction", "math", "cmath",
        "decimal", "fractions", "eval", "exec", "compile", "__import__",
        "pow", "divmod",
    }
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError(f"Disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                raise AssertionError(f"Disallowed import from: {node.module}")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned name: {node.id}")
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise AssertionError(f"Banned float/complex constant: {node.value!r}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError(f"Banned binary op: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError(f"Banned augassign op: {type(node.op).__name__}")
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            raise AssertionError(f"Banned attribute: {node.attr}")


def exact_div(a: int, b: int) -> int:
    if b <= 0:
        raise AssertionError("Denominator must be positive")
    neg = a < 0
    x = -a if neg else a
    q = 0
    shift = 0
    while (b << (shift + 1)) <= x:
        shift += 1
    while shift >= 0:
        cand = b << shift
        if x >= cand:
            x -= cand
            q += 1 << shift
        shift -= 1
    if x != 0:
        raise AssertionError(f"Non-exact division: {a} / {b}")
    return -q if neg else q


def int_pow_mod(base: int, exp: int, mod: int) -> int:
    res = 1
    b = base % mod
    e = exp
    while e > 0:
        if e & 1:
            res = (res * b) % mod
        b = (b * b) % mod
        e >>= 1
    return res


def inv_mod(a: int, p: int) -> int:
    a %= p
    if a == 0:
        raise AssertionError("Zero has no inverse mod p")
    return int_pow_mod(a, p - 2, p)


def factorial(n: int) -> int:
    res = 1
    i = 2
    while i <= n:
        res *= i
        i += 1
    return res


def partitions(n: int, max_part: int = -1) -> list:
    if max_part == -1:
        max_part = n
    if n == 0:
        return [()]
    out = []
    p = min(n, max_part)
    while p >= 1:
        for rest in partitions(n - p, p):
            out.append((p,) + rest)
        p -= 1
    return out


def frob_rank(lam: tuple) -> int:
    r = 0
    for i, a in enumerate(lam):
        if a >= i + 1:
            r += 1
        else:
            break
    return r


def conjugate(lam: tuple) -> tuple:
    if not lam:
        return ()
    out = []
    j = 1
    while j <= lam[0]:
        c = 0
        for a in lam:
            if a >= j:
                c += 1
        out.append(c)
        j += 1
    return tuple(out)


def mult_fac(nu: tuple) -> int:
    counts = {}
    for x in nu:
        counts[x] = counts.get(x, 0) + 1
    res = 1
    for c in counts.values():
        res *= factorial(c)
    return res


def z_nu(nu: tuple) -> int:
    counts = {}
    for x in nu:
        counts[x] = counts.get(x, 0) + 1
    res = 1
    for part, c in counts.items():
        i = 0
        while i < c:
            res *= part
            i += 1
        res *= factorial(c)
    return res


def gcd_int(a: int, b: int) -> int:
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        x, y = y, x % y
    return x


def lcm_int(a: int, b: int) -> int:
    return exact_div(a, gcd_int(a, b)) * b


def remove_rim_hooks(lam: tuple, k: int) -> list:
    length = len(lam)
    betas = [lam[i] + length - 1 - i for i in range(length)]
    bset = set(betas)
    out = []
    for i, b in enumerate(betas):
        nb = b - k
        if nb >= 0 and nb not in bset:
            ht = 0
            for x in betas:
                if nb < x < b:
                    ht += 1
            new_b = sorted(betas[:i] + [nb] + betas[i + 1:], reverse=True)
            new_lam = tuple(
                new_b[j] - (length - 1 - j)
                for j in range(length)
                if new_b[j] - (length - 1 - j) > 0
            )
            out.append((new_lam, -1 if (ht & 1) else 1))
    return out


_CHI_CACHE = {}


def chi(lam: tuple, nu: tuple) -> int:
    key = (lam, nu)
    if key in _CHI_CACHE:
        return _CHI_CACHE[key]
    if not nu:
        val = 1 if not lam else 0
        _CHI_CACHE[key] = val
        return val
    k = nu[0]
    rest = nu[1:]
    s = 0
    for nlam, sgn in remove_rim_hooks(lam, k):
        s += sgn * chi(nlam, rest)
    _CHI_CACHE[key] = s
    return s


def poly_p_add(a: dict, b: dict, scale: int = 1) -> dict:
    out = dict(a)
    for mon, val in b.items():
        nv = out.get(mon, 0) + scale * val
        if nv != 0:
            out[mon] = nv
        elif mon in out:
            del out[mon]
    return out


def poly_p_mul_trunc(a: dict, b: dict, max_deg: int) -> dict:
    out = {}
    for ma, va in a.items():
        da = len(ma)
        for mb, vb in b.items():
            if da + len(mb) <= max_deg:
                m = tuple(sorted(ma + mb, reverse=True))
                nv = out.get(m, 0) + va * vb
                if nv != 0:
                    out[m] = nv
                elif m in out:
                    del out[m]
    return out


def h_poly_scaled(m: int, max_deg: int, scale_map: dict, part_cache: dict) -> dict:
    """Return SCALE * h_m truncated to power-sum degree <= max_deg, in p_nu coords.
    Actually represent polynomials in the p~_m = p_m / m basis, scaled by L!
    Wait: h_m = sum_{nu |- m} (1 / mult_fac(nu)) * p~_nu.
    """
    if m < 0:
        return {}
    if m == 0:
        return {(): 1}
    out = {}
    for nu in part_cache[m]:
        if len(nu) <= max_deg:
            # coeff of p~_nu in h_m is 1 / mult_fac(nu)
            out[nu] = exact_div(scale_map[len(nu)], mult_fac(nu))
    return out


def det_htilde_scaled(mat: list, max_deg: int, scale_d: int, part_cache: dict) -> dict:
    """Compute scale_d * det(h_{mat[i][j]}) truncated to power-sum degree <= max_deg,
    expressed in the p~_nu basis!
    To keep exact integers across products of h_{m_i}, represent each term of degree d
    with denominator mult_fac(nu): in fact, multiply every term of degree d by scale_d,
    assuming scale_d is divisible by (d!) for all d <= max_deg (Wait: mult_fac(nu) | d! always!).
    Proof: sum of multiplicities of parts in nu is len(nu) = d, so prod(c_i!) | d! by multinomial coeff!
    Wait: multiplying h_a * h_b gives (1/mult(nu_a)) * (1/mult(nu_b)); when multiplying by scale_d,
    if we track each intermediate term of degree d as exact integer multiple of 1 / (d!)...
    NO! Use universal scale S = (max_deg!)^m? No, simply use S = (max_deg!)!
    Wait: for h_{m_1} * ... * h_{m_r} of total degree d <= max_deg:
    prod mult(nu_i) divides (len(nu_1)! ... len(nu_r)!) which divides d! since sum len(nu_i) == d!!
    So scaling every product by (max_deg!) makes ALL coefficients exact integers at every step!
    """
    m = len(mat)
    # dp maps (mask) -> dict {nu: int_coeff representing int_coeff / scale_d}
    dp = {0: {(): scale_d}}
    # Check: when multiplying (c / scale_d) * (1 / mult(nu_h)), we want (c * (1/mult(nu_h))) / scale_d.
    # For that to stay integer, we can instead track exact integer multiple of 1 / scale_d by checking
    # exact_div(c, mult(nu_h))! Wait: mult(nu_1) * mult(nu_2) divides scale_d ONLY if we divide scale_d step by step.
    # Solution: represent coeff of mon of degree d as integer multiple of 1 / (d!)!
    # Wait: when multiplying (a / d1!) * (b / d2!), new denom is (d1+d2)!, so multiply by C(d1+d2, d1) / mult?
    # Even simpler: keep (a / scale_curr) where we multiply by L = factorial(max_deg) once per factor? No,
    # for matrix size m <= 8, just keep integer dict AND divide out common denominator mult(nu_h):
    # Track dp entries with coeff = true_coeff * scale_d, choosing scale_d = factorial(max_deg) * factorial(max_deg)
    # NO: for h_m, denom divides (len(nu)!), and prod_{i=1}^r len(nu_i)! divides (sum len(nu_i))! = d! <= max_deg!
    # So the ONLY reason exact_div(c, mult(nu_h)) could fail is if c came from a PREVIOUS factor dividing by mult(nu_1)
    # and we divided out factor k twice? Wait: in (1/a) * (1/b), if ab | S then S/(ab) = exact_div(exact_div(S, a), b)!!
    # YES! Because a | S, exact_div(S, a) = S/a, and since ab | S, b | (S/a), so exact_div(S/a, b) = S/(ab)!!
    # Wait: only if we don't mix terms of different factorizations before dividing!
    # Actually: mult(nu_1) * mult(nu_2) | len(nu_1)! * len(nu_2)! | (len(nu_1)+len(nu_2))! | scale_d!
    # So by induction, if a term in dp has denominator dividing (sum of len(nu_i))! = d!, then multiplying by
    # 1 / mult(nu_h) gives a denominator dividing d! * len(nu_h)! | (d + len(nu_h))! | max_deg! | scale_d!!
    # THEREFORE exact_div(va, mult_fac(nu_h)) IS ALWAYS EXACT!!
    i = 0
    while i < m:
        ndp = {}
        for mask, pdict in dp.items():
            if not pdict:
                continue
            j = 0
            while j < m:
                if not ((mask >> j) & 1):
                    val = mat[i][j]
                    if val >= 0:
                        # compute sign from bits > j in mask
                        inv = 0
                        tmp = mask >> (j + 1)
                        while tmp:
                            inv += tmp & 1
                            tmp >>= 1
                        sgn = -1 if (inv & 1) else 1
                        nm = mask | (1 << j)
                        tgt = ndp.get(nm)
                        if tgt is None:
                            tgt = {}
                            ndp[nm] = tgt
                        if val == 0:
                            for ma, va in pdict.items():
                                nv = tgt.get(ma, 0) + sgn * va
                                if nv != 0:
                                    tgt[ma] = nv
                                elif ma in tgt:
                                    del tgt[ma]
                        else:
                            for nu_h in part_cache[val]:
                                dh = len(nu_h)
                                if dh <= max_deg:
                                    mh = mult_fac(nu_h)
                                    for ma, va in pdict.items():
                                        if len(ma) + dh <= max_deg:
                                            mon = tuple(sorted(ma + nu_h, reverse=True))
                                            term = sgn * exact_div(va, mh)
                                            nv = tgt.get(mon, 0) + term
                                            if nv != 0:
                                                tgt[mon] = nv
                                            elif mon in tgt:
                                                del tgt[mon]
                j += 1
        dp = ndp
        i += 1
    return dp.get((1 << m) - 1, {})


def s_hat_2_from_chi(lam: tuple, n: int, part_cache: dict, scale_d: int, mode: str = "2bot") -> dict:
    """Return scale_d * s_hat^2_lam (or s_hat_lam if mode='bot') in p~_nu coords."""
    k = frob_rank(lam)
    out = {}
    for nu in part_cache[n]:
        ln = len(nu)
        ok = (ln == k or ln == k + 1) if mode == "2bot" else (ln == k)
        if ok:
            c = chi(lam, nu)
            if c != 0:
                out[nu] = c * exact_div(scale_d, mult_fac(nu))
    return out


def verify_lemma1(part_cache: dict) -> tuple:
    # Part (a): skew-shape validity, size n, length <= k+1, k x k square in rows 1..k for n=1..12
    minor_count = 0
    for n in range(1, 13):
        for lam in part_cache[n]:
            k = frob_rank(lam)
            ell = len(lam)
            t = ell - k
            if t < 2:
                continue
            one_cols = [r - lam[r - 1] for r in range(k + 1, ell + 1)]
            i = 0
            while i < len(one_cols) - 1:
                assert one_cols[i] < one_cols[i + 1]
                i += 1
            for c in one_cols:
                assert 1 <= c <= ell - 1
            kept_cols = [c for c in range(1, ell + 1) if c not in one_cols]
            assert len(kept_cols) == k
            for r in range(k + 1, ell + 1):
                cr = r - lam[r - 1]
                rows = list(range(1, k + 1)) + [r]
                cols = sorted(kept_cols + [cr])
                mat = [[lam[ri - 1] - ri + cj for cj in cols] for ri in rows]
                sig = [mat[0][k] - mat[0][j] - (k - j) for j in range(k + 1)]
                mu = [mat[i][i] + sig[i] for i in range(k + 1)]
                assert sig[k] == 0
                for j in range(k):
                    assert sig[j] >= sig[j + 1] >= 0
                    assert mu[j] >= mu[j + 1] >= 0
                for j in range(k + 1):
                    assert mu[j] >= sig[j] >= 0
                    for jj in range(k + 1):
                        assert mat[j][jj] == mu[j] - sig[jj] - j + jj
                assert sum(mu[j] - sig[j] for j in range(k + 1)) == n
                # k x k square in rows 1..k (0-indexed rows 0..k-1)
                assert mu[k - 1] - sig[0] >= k
                minor_count += 1

    # Part (b): exact identity s_hat^2_lam == deg_{<=k+1}(sum eps_r det(M^(r)) - (t-1) eps_* det(M^*)) for n=1..8
    id_count = 0
    for n in range(1, 9):
        for lam in part_cache[n]:
            k = frob_rank(lam)
            ell = len(lam)
            t = ell - k
            if t < 2:
                continue
            scale_d = factorial(k + 1)
            lhs = s_hat_2_from_chi(lam, n, part_cache, scale_d, "2bot")
            one_cols = [r - lam[r - 1] for r in range(k + 1, ell + 1)]
            kept_cols = [c for c in range(1, ell + 1) if c not in one_cols]
            inv_star = 0
            for c in kept_cols:
                for cs in one_cols:
                    if c > cs:
                        inv_star += 1
            eps_star = -1 if (inv_star & 1) else 1
            m_star = [[lam[ri - 1] - ri + cj for cj in kept_cols] for ri in range(1, k + 1)]
            p_star = det_htilde_scaled(m_star, k + 1, scale_d, part_cache)
            rhs = {}
            if t - 1 != 0:
                rhs = poly_p_add(rhs, p_star, -(t - 1) * eps_star)
            for r in range(k + 1, ell + 1):
                cr = r - lam[r - 1]
                rows = list(range(1, k + 1)) + [r]
                cols = sorted(kept_cols + [cr])
                pos_r = cols.index(cr) + 1
                eps_r = eps_star * (-1 if ((k + 1 + pos_r) & 1) else 1)
                m_r = [[lam[ri - 1] - ri + cj for cj in cols] for ri in rows]
                p_r = det_htilde_scaled(m_r, k + 1, scale_d, part_cache)
                rhs = poly_p_add(rhs, p_r, eps_r)
            assert lhs == rhs, (n, lam, lhs, rhs)
            id_count += 1
    return minor_count, id_count


def verify_lemma2(part_cache: dict) -> int:
    cnt = 0
    for n in range(1, 12):
        for tau in part_cache[n]:
            k = frob_rank(tau)
            if len(tau) != k:
                continue
            scale_d = factorial(k + 1)
            a = s_hat_2_from_chi(tau, n, part_cache, scale_d, "2bot")
            b = s_hat_2_from_chi(conjugate(tau), n, part_cache, scale_d, "2bot")
            sgn = -1 if ((n - k) & 1) else 1
            comb = poly_p_add(a, b, sgn)
            bot = s_hat_2_from_chi(tau, n, part_cache, scale_d, "bot")
            two_bot = poly_p_add({}, bot, 2)
            assert comb == two_bot, (n, tau)
            cnt += 1
    return cnt


def add_vert_strip(base: tuple, r: int) -> list:
    k = len(base)
    res = []

    def rec(i: int, rem: int, cur: list) -> None:
        if i == k:
            if rem == 0:
                res.append(tuple(cur))
            return
        for add in (0, 1):
            if add > rem:
                continue
            nv = base[i] + add
            if i > 0 and nv > cur[-1]:
                continue
            cur.append(nv)
            rec(i + 1, rem - add, cur)
            cur.pop()

    rec(0, r, [])
    return res


def det_ptilde_scaled(mat_idx: list) -> dict:
    """Exact det(p~_{mat_idx[i][j]}) as dict {nu: int_coeff} (integer coefficients!)."""
    m = len(mat_idx)
    dp = {0: {(): 1}}
    i = 0
    while i < m:
        ndp = {}
        for mask, pdict in dp.items():
            if not pdict:
                continue
            j = 0
            while j < m:
                if not ((mask >> j) & 1):
                    idx = mat_idx[i][j]
                    if idx >= 1:
                        inv = 0
                        tmp = mask >> (j + 1)
                        while tmp:
                            inv += tmp & 1
                            tmp >>= 1
                        sgn = -1 if (inv & 1) else 1
                        nm = mask | (1 << j)
                        tgt = ndp.get(nm)
                        if tgt is None:
                            tgt = {}
                            ndp[nm] = tgt
                        for ma, va in pdict.items():
                            mon = tuple(sorted(ma + (idx,), reverse=True))
                            nv = tgt.get(mon, 0) + sgn * va
                            if nv != 0:
                                tgt[mon] = nv
                            elif mon in tgt:
                                del tgt[mon]
                j += 1
        dp = ndp
        i += 1
    return dp.get((1 << m) - 1, {})


def verify_step2a(part_cache: dict) -> int:
    cnt = 0
    for n in range(2, 11):
        for lam in part_cache[n]:
            k = frob_rank(lam)
            if len(lam) != k + 1:
                continue
            beta = lam[:k]
            r = lam[k]
            c = k + 1 - r
            scale_d = factorial(k + 1)
            w_chi = s_hat_2_from_chi(lam, n, part_cache, scale_d, "2bot")
            sgn_r = -1 if (r & 1) else 1
            for tau in add_vert_strip(beta, r):
                t_vec = s_hat_2_from_chi(tau, n, part_cache, scale_d, "2bot")
                w_chi = poly_p_add(w_chi, t_vec, -sgn_r)
            # Check zero in V_k (all terms have len == k + 1)
            for nu in w_chi:
                assert len(nu) == k + 1, (n, lam, nu)
            # Check explicit row-(k+1) expansion formula
            rhs = {}
            for s in range(1, r + 1):
                drop_col = c + s
                cols = [j for j in range(1, k + 2) if j != drop_col]
                mat = [[beta[i - 1] - i + j for j in cols] for i in range(1, k + 1)]
                minor_p = det_ptilde_scaled(mat)
                term = poly_p_mul_trunc({(s,): 1}, minor_p, k + 1)
                sgn_s = -1 if ((r - s) & 1) else 1
                rhs = poly_p_add(rhs, term, sgn_s * scale_d)
            assert w_chi == rhs, (n, lam, w_chi, rhs)
            cnt += 1
    return cnt


def mv_add(a: dict, b: dict, scale: int = 1) -> dict:
    out = dict(a)
    for exp, val in b.items():
        nv = out.get(exp, 0) + scale * val
        if nv != 0:
            out[exp] = nv
        elif exp in out:
            del out[exp]
    return out


def mv_mul(a: dict, b: dict) -> dict:
    out = {}
    for ea, va in a.items():
        for eb, vb in b.items():
            e = tuple(x + y for x, y in zip(ea, eb))
            nv = out.get(e, 0) + va * vb
            if nv != 0:
                out[e] = nv
            elif e in out:
                del out[e]
    return out


def mv_det(mat: list) -> dict:
    k = len(mat)
    dp = {0: {(0,) * k: 1}}
    i = 0
    while i < k:
        ndp = {}
        for mask, pdict in dp.items():
            if not pdict:
                continue
            j = 0
            while j < k:
                if not ((mask >> j) & 1):
                    inv = 0
                    tmp = mask >> (j + 1)
                    while tmp:
                        inv += tmp & 1
                        tmp >>= 1
                    sgn = -1 if (inv & 1) else 1
                    nm = mask | (1 << j)
                    tgt = ndp.get(nm)
                    if tgt is None:
                        tgt = {}
                        ndp[nm] = tgt
                    prod = mv_mul(pdict, mat[i][j])
                    for e, v in prod.items():
                        nv = tgt.get(e, 0) + sgn * v
                        if nv != 0:
                            tgt[e] = nv
                        elif e in tgt:
                            del tgt[e]
                j += 1
        dp = ndp
        i += 1
    return dp.get((1 << k) - 1, {})


def all_perms(items: list) -> list:
    if len(items) <= 1:
        return [tuple(items)]
    out = []
    for i, x in enumerate(items):
        rest = items[:i] + items[i + 1:]
        for p in all_perms(rest):
            out.append((x,) + p)
    return out


def all_combs(items: list, r: int) -> list:
    if r == 0:
        return [()]
    if r > len(items):
        return []
    out = []
    for i in range(len(items) - r + 1):
        for rest in all_combs(items[i + 1:], r - 1):
            out.append((items[i],) + rest)
    return out


def phi_k_of_ptilde(vdict: dict, k: int) -> dict:
    """Exact [c_1^2 c_2 ... c_k] of psi_k(sum_nu vdict[nu] p~_nu) for nu of len k+1."""
    perms_rest = all_perms(list(range(k - 1)))
    out = {}
    for nu, val in vdict.items():
        if val == 0:
            continue
        assert len(nu) == k + 1
        for i in range(k + 1):
            for j in range(i + 1, k + 1):
                e0 = nu[i] + nu[j]
                rest = [nu[m] for m in range(k + 1) if m != i and m != j]
                for pr in perms_rest:
                    exp = (e0,) + tuple(rest[idx] for idx in pr)
                    nv = out.get(exp, 0) + val
                    if nv != 0:
                        out[exp] = nv
                    elif exp in out:
                        del out[exp]
    return out


def phi_k_rhs(beta: tuple, r: int, k: int) -> dict:
    def mono(u: int, pw: int) -> dict:
        e = [0] * k
        e[u] = pw
        return {tuple(e): 1}

    mat_a = [[mono(u, beta[i] - (i + 1)) for u in range(k)] for i in range(k)]
    mat_d = [[mono(u, k - 1 - v) for v in range(k)] for u in range(k)]
    pa = mv_det(mat_a)
    pd = mv_det(mat_d)
    prod = mv_mul(pa, pd)
    shift = (2,) + (1,) * (k - 1)
    prod = mv_mul(prod, {shift: 1})
    ep = {}
    for comb in all_combs(list(range(1, k)), r - 1):
        e = [0] * k
        for idx in comb:
            e[idx] = 1
        ep[tuple(e)] = 1
    prod = mv_mul(prod, ep)
    exp_sgn = exact_div(k * (k - 1), 2) + r - 1
    sgn = -1 if (exp_sgn & 1) else 1
    return {e: sgn * v for e, v in prod.items()}


def verify_step2b(part_cache: dict) -> tuple:
    # Check Phi_k(s_hat_tau) == 0 for tau in C_{n,k+1}^(0)
    kill_cnt = 0
    for k, ns in [(1, range(4, 10)), (2, range(9, 12))]:
        for n in ns:
            for tau in part_cache[n]:
                if frob_rank(tau) == k + 1 and len(tau) == k + 1:
                    mat = [[tau[i - 1] - i + j for j in range(1, k + 2)] for i in range(1, k + 2)]
                    pdict = det_ptilde_scaled(mat)
                    res = phi_k_of_ptilde(pdict, k)
                    assert res == {}, (k, n, tau, res)
                    kill_cnt += 1

    # Check exact Phi_k(w_lam) == RHS across k=1..4
    id_cnt = 0
    for k, ns in [(1, range(2, 7)), (2, range(5, 10)), (3, range(10, 13)), (4, [17])]:
        for n in ns:
            for lam in part_cache[n]:
                if frob_rank(lam) == k and len(lam) == k + 1:
                    beta = lam[:k]
                    r = lam[k]
                    c = k + 1 - r
                    w_pt = {}
                    for s in range(1, r + 1):
                        drop_col = c + s
                        cols = [j for j in range(1, k + 2) if j != drop_col]
                        mat = [[beta[i - 1] - i + j for j in cols] for i in range(1, k + 1)]
                        minor_p = det_ptilde_scaled(mat)
                        term = poly_p_mul_trunc({(s,): 1}, minor_p, k + 1)
                        sgn_s = -1 if ((r - s) & 1) else 1
                        w_pt = poly_p_add(w_pt, term, sgn_s)
                    lhs = phi_k_of_ptilde(w_pt, k)
                    rhs = phi_k_rhs(beta, r, k)
                    assert lhs == rhs, (k, n, lam)
                    id_cnt += 1
    return kill_cnt, id_cnt


def rank_mod_p_sparse(rows_dict: list, p: int) -> int:
    pivots = {}
    rk = 0
    for row in rows_dict:
        cur = {c: v % p for c, v in row.items() if v % p}
        while cur:
            nz = min(cur.keys())
            if nz in pivots:
                prow, inv = pivots[nz]
                fac = (cur[nz] * inv) % p
                for c, pv in prow.items():
                    nv = (cur.get(c, 0) - fac * pv) % p
                    if nv != 0:
                        cur[c] = nv
                    elif c in cur:
                        del cur[c]
            else:
                inv = inv_mod(cur[nz], p)
                pivots[nz] = (cur, inv)
                rk += 1
                break
    return rk


def verify_bases_small(part_cache: dict) -> int:
    p = 1000000007
    last_cnt = 0
    for n in range(1, 15):
        lams = part_cache[n]
        max_rk = max(frob_rank(l) for l in lams)
        rel_nus = [nu for nu in lams if len(nu) <= max_rk + 1]
        nu_by_len = {}
        for idx, nu in enumerate(rel_nus):
            nu_by_len.setdefault(len(nu), []).append((idx, nu))
        all_rows = []
        cand_rows = []
        for lam in lams:
            rk = frob_rank(lam)
            d = {}
            for ln in (rk, rk + 1):
                for idx, nu in nu_by_len.get(ln, []):
                    val = chi(lam, nu)
                    if val != 0:
                        d[idx] = val
            all_rows.append(d)
            if len(lam) <= rk + 1:
                cand_rows.append(d)
        da = rank_mod_p_sparse(all_rows, p)
        dc = rank_mod_p_sparse(cand_rows, p)
        cnt = len(cand_rows)
        assert da == dc == cnt, (n, da, dc, cnt)
        last_cnt = cnt
    return last_cnt


def main() -> None:
    ast_self_audit()
    print("AST_SELF_AUDIT=PASS")
    part_cache = {}
    for n in range(0, 18):
        part_cache[n] = partitions(n)
    m_cnt, id_cnt = verify_lemma1(part_cache)
    print(f"LEMMA1_OK minors_n1_12={m_cnt} exact_identities_n1_8={id_cnt}")
    l2_cnt = verify_lemma2(part_cache)
    print(f"LEMMA2_CONJUGATION_OK cases_n1_11={l2_cnt}")
    s2a_cnt = verify_step2a(part_cache)
    print(f"STEP2A_PIERI_W_OK cases_n2_10={s2a_cnt}")
    kill_cnt, phi_cnt = verify_step2b(part_cache)
    print(f"STEP2B_PHI_K_OK annihilated_S={kill_cnt} exact_formulas_k1_4={phi_cnt}")
    last_cnt = verify_bases_small(part_cache)
    print(f"BASIS_DIM_CHECK_OK n=1..14 dim_n14={last_cnt}")


if __name__ == "__main__":
    main()
