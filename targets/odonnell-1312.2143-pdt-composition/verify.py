"""Exact, pure-stdlib verifier for targets/odonnell-1312.2143-pdt-composition/PROOF.md.

Verifies all lemmas, theorems, exhaustive classifications, and sharpness/refutation
constructions using exact integer / Fraction arithmetic only (zero float, zero complex,
zero ast.Div, zero negative ast.Pow).
"""

import ast
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import random
import sys


# ---------------------------------------------------------------------------
# Core Boolean function utilities (exact integer bitmasks, no floats/Div)
# ---------------------------------------------------------------------------

def precompute_forms(n):
    """For each a in 0..2^n-1, bitmask of x in F_2^n with <a, x> = 1."""
    N = 1 << n
    masks = [0] * N
    for a in range(1, N):
        lb = a & -a
        prev = a ^ lb
        if prev == 0:
            bit = lb.bit_length() - 1
            m = 0
            for x in range(N):
                if (x >> bit) & 1:
                    m |= (1 << x)
            masks[a] = m
        else:
            masks[a] = masks[prev] ^ masks[lb]
    return masks


def make_tt(fn, n):
    tt = 0
    for x in range(1 << n):
        bits = [(x >> i) & 1 for i in range(n)]
        if fn(*bits):
            tt |= (1 << x)
    return tt


def compose_tt(f_tt, nf, g_tt, ng):
    N = nf * ng
    out = 0
    g_mask = (1 << ng) - 1
    for x in range(1 << N):
        fx = 0
        for i in range(nf):
            blk = (x >> (i * ng)) & g_mask
            if (g_tt >> blk) & 1:
                fx |= (1 << i)
        if (f_tt >> fx) & 1:
            out |= (1 << x)
    return out


def one_block_compose(fstar, nx, g_tt, ng):
    N = nx + ng
    out = 0
    xmask = (1 << nx) - 1
    for pt in range(1 << N):
        x = pt & xmask
        y = pt >> nx
        z = (g_tt >> y) & 1
        if (fstar >> (x | (z << nx))) & 1:
            out |= (1 << pt)
    return out


def deg2_exact(tt, n):
    """Exact F_2-polynomial degree via Mobius transform."""
    N = 1 << n
    b = [(tt >> x) & 1 for x in range(N)]
    h = 1
    while h < N:
        step = h << 1
        for i in range(0, N, step):
            for j in range(i, i + h):
                b[j + h] ^= b[j]
        h = step
    d = 0
    for s in range(N):
        if b[s]:
            w = s.bit_count()
            if w > d:
                d = w
    return d


def wht_int(tt, n):
    """Exact unnormalized Walsh-Hadamard transform: returns list a where f_hat(s) = a[s] / 2^n."""
    N = 1 << n
    a = [-1 if ((tt >> x) & 1) else 1 for x in range(N)]
    h = 1
    while h < N:
        step = h << 1
        for i in range(0, N, step):
            for j in range(i, i + h):
                u = a[j]
                v = a[j + h]
                a[j] = u + v
                a[j + h] = u - v
        h = step
    return a


def gran_and_degR(tt, n):
    """Exact Fourier granularity and real degree via integer WHT."""
    a = wht_int(tt, n)
    min_v2 = n
    degR = 0
    for s, val in enumerate(a):
        if val != 0:
            av = -val if val < 0 else val
            v2 = (av & -av).bit_length() - 1
            if v2 < min_v2:
                min_v2 = v2
            w = s.bit_count()
            if w > degR:
                degR = w
    return n - min_v2, degR


def dt_depth(tt, n):
    """Exact deterministic decision tree depth."""
    N = 1 << n
    all_mask = (1 << N) - 1
    vmask = [0] * n
    for i in range(n):
        m = 0
        for x in range(N):
            if (x >> i) & 1:
                m |= (1 << x)
        vmask[i] = m

    @lru_cache(maxsize=None)
    def solve(sub):
        ones = tt & sub
        if ones == 0 or ones == sub:
            return 0
        best = n
        for i in range(n):
            m1 = sub & vmask[i]
            m0 = sub ^ m1
            if not m0 or not m1:
                continue
            d0 = solve(m0)
            if d0 + 1 >= best:
                continue
            d1 = solve(m1)
            d = 1 + (d0 if d0 > d1 else d1)
            if d < best:
                best = d
        return best

    return solve(all_mask)


def cmin_exact(tt, n):
    """Exact minimum certificate complexity C_min[f]."""
    N = 1 << n
    all_mask = (1 << N) - 1
    if tt == 0 or tt == all_mask:
        return 0
    vmask = [0] * n
    for i in range(n):
        m = 0
        for x in range(N):
            if (x >> i) & 1:
                m |= (1 << x)
        vmask[i] = m

    @lru_cache(maxsize=None)
    def solve(sub):
        ones = tt & sub
        if ones == 0 or ones == sub:
            return 0
        best = n
        for i in range(n):
            m1 = sub & vmask[i]
            m0 = sub ^ m1
            if not m0 or not m1:
                continue
            c0 = solve(m0)
            if c0 + 1 < best:
                best = c0 + 1
                if best == 1:
                    return 1
            c1 = solve(m1)
            if c1 + 1 < best:
                best = c1 + 1
                if best == 1:
                    return 1
        return best

    return solve(all_mask)


def cert_at_x(tt, n, x0):
    """Exact certificate complexity C[f, x0]."""
    N = 1 << n
    target = (tt >> x0) & 1
    for k in range(n + 1):
        # Iterate over coordinate masks of popcount k
        for mask in range(1 << n):
            if mask.bit_count() != k:
                continue
            ok = True
            fixed_bits = x0 & mask
            for y in range(N):
                if (y & mask) == fixed_bits:
                    if ((tt >> y) & 1) != target:
                        ok = False
                        break
            if ok:
                return k
    return n


def pcmin_exact(tt, n, forms=None):
    """Exact parity kill number C_min^oplus[f]."""
    if forms is None:
        forms = precompute_forms(n)
    N = 1 << n
    all_mask = (1 << N) - 1
    if tt == 0 or tt == all_mask:
        return 0
    # Fast check for pcmin == 1
    for a in range(1, N):
        m1 = forms[a]
        m0 = all_mask ^ m1
        o1 = tt & m1
        if o1 == 0 or o1 == m1:
            return 1
        o0 = tt & m0
        if o0 == 0 or o0 == m0:
            return 1

    @lru_cache(maxsize=None)
    def can_kill(sub, k):
        ones = tt & sub
        if ones == 0 or ones == sub:
            return True
        if k == 0:
            return False
        seen = set()
        for a in range(1, N):
            m1 = sub & forms[a]
            m0 = sub ^ m1
            if not m0 or not m1:
                continue
            sk = m0 if m0 < m1 else m1
            if sk in seen:
                continue
            seen.add(sk)
            if can_kill(m0, k - 1) or can_kill(m1, k - 1):
                return True
        return False

    for k in range(2, n + 1):
        if can_kill(all_mask, k):
            return k
    return n


def pdt_depth_exact(tt, n, forms=None):
    """Exact parity decision tree depth DT^oplus[f] for n <= 6."""
    if forms is None:
        forms = precompute_forms(n)
    N = 1 << n
    all_mask = (1 << N) - 1
    ones_all = tt & all_mask
    if ones_all == 0 or ones_all == all_mask:
        return 0

    def gran_sub(sub):
        sz = sub.bit_count()
        if sz <= 1:
            return -1
        ones = tt & sub
        if ones == 0 or ones == sub:
            return -1
        k = sz.bit_length() - 1
        x0 = (sub & -sub).bit_length() - 1
        span_pts = [0]
        rem = sub ^ (1 << x0)
        for _ in range(k):
            x = (rem & -rem).bit_length() - 1
            v = x ^ x0
            new_pts = [p ^ v for p in span_pts]
            for p in new_pts:
                rem &= ~(1 << (x0 ^ p))
            span_pts.extend(new_pts)
        a = [-1 if ((tt >> (x0 ^ p)) & 1) else 1 for p in span_pts]
        h = 1
        while h < sz:
            step = h << 1
            for i in range(0, sz, step):
                for j in range(i, i + h):
                    u = a[j]
                    v = a[j + h]
                    a[j] = u + v
                    a[j + h] = u - v
            h = step
        mv = k
        for val in a:
            if val != 0:
                av = -val if val < 0 else val
                v2 = (av & -av).bit_length() - 1
                if v2 < mv:
                    mv = v2
        return k - mv

    @lru_cache(maxsize=None)
    def can_depth(sub, d):
        ones = tt & sub
        if ones == 0 or ones == sub:
            return True
        if d == 0:
            return False
        sz = sub.bit_count()
        dim = sz.bit_length() - 1
        if d >= dim:
            return True
        gr = gran_sub(sub)
        if gr + 1 > d:
            return False
        if d == 1:
            return gr == 0
        seen = set()
        for a in range(1, N):
            m1 = sub & forms[a]
            m0 = sub ^ m1
            if not m0 or not m1:
                continue
            sk = m0 if m0 < m1 else m1
            if sk in seen:
                continue
            seen.add(sk)
            if can_depth(m0, d - 1) and can_depth(m1, d - 1):
                return True
        return False

    lb = gran_sub(all_mask) + 1
    for d in range(lb, n + 1):
        if can_depth(all_mask, d):
            return d
    return n


def updt_exact(tt, n, weights, forms=None):
    """Exact weighted UPDT_w[f] for n <= 5."""
    if forms is None:
        forms = precompute_forms(n)
    N = 1 << n
    all_mask = (1 << N) - 1
    if tt == 0 or tt == all_mask:
        return 0

    @lru_cache(maxsize=None)
    def solve(sub, E):
        ones = tt & sub
        if ones == 0 or ones == sub:
            return 0
        # Check if affine on sub using only variables in E
        a = E
        while a:
            m1 = sub & forms[a]
            if ones == m1 or ones == (sub ^ m1):
                return 1
            a = (a - 1) & E
        best = 10**9
        # Option 1: query a parity supported in E
        seen = set()
        a = E
        while a:
            m1 = sub & forms[a]
            m0 = sub ^ m1
            if m0 and m1:
                sk = m0 if m0 < m1 else m1
                if sk not in seen:
                    seen.add(sk)
                    c0 = solve(m0, E)
                    if 1 + c0 < best:
                        c1 = solve(m1, E)
                        c = 1 + (c0 if c0 > c1 else c1)
                        if c < best:
                            best = c
            a = (a - 1) & E
        # Option 2: unlock a variable not in E
        for i in range(n):
            if E & (1 << i):
                continue
            m1 = sub & forms[1 << i]
            if m1 == 0 or m1 == sub:
                continue
            if weights[i] >= best:
                continue
            c = weights[i] + solve(sub, E | (1 << i))
            if c < best:
                best = c
        return best

    return solve(all_mask, 0)


def find_minimal_rank1_pdl(tt, n, forms):
    """If DRank^{oplus-dt}(tt) <= 1, return minimal parity decision list [(alpha, a, c), ..., (alpha_r, c_r)].
    Returns [] if constant, or None if DRank >= 2."""
    N = 1 << n
    all_mask = (1 << N) - 1
    if tt == 0 or tt == all_mask:
        return []

    @lru_cache(maxsize=None)
    def solve(sub):
        ones = tt & sub
        if ones == 0 or ones == sub:
            return (0, ())
        best_len = n + 1
        best_list = None
        seen = set()
        for alpha in range(1, N):
            m1 = sub & forms[alpha]
            m0 = sub ^ m1
            if not m0 or not m1:
                continue
            sk = m0 if m0 < m1 else m1
            if sk in seen:
                continue
            seen.add(sk)
            o0 = tt & m0
            o1 = tt & m1
            c0_const = (o0 == 0 or o0 == m0)
            c1_const = (o1 == 0 or o1 == m1)
            if c0_const and c1_const:
                # Both leaves with opposite labels -> depth 1!
                c_r = 1 if (o0 == m0) else 0
                return (1, ((alpha, None, c_r),))
            if c0_const:
                res = solve(m1)
                if res is not None and 1 + res[0] < best_len:
                    c_leaf = 1 if (o0 == m0) else 0
                    best_len = 1 + res[0]
                    best_list = ((alpha, 0, c_leaf),) + res[1]
            elif c1_const:
                res = solve(m0)
                if res is not None and 1 + res[0] < best_len:
                    c_leaf = 1 if (o1 == m1) else 0
                    best_len = 1 + res[0]
                    best_list = ((alpha, 1, c_leaf),) + res[1]
        if best_list is None:
            return None
        return (best_len, best_list)

    res = solve(all_mask)
    return None if res is None else list(res[1])


# ---------------------------------------------------------------------------
# Suite 1: Lemma 3.1 (Affine Variable-Preserving Elimination)
# ---------------------------------------------------------------------------

def suite_1_elimination():
    print("Running Suite 1: Lemma 3.1 (Affine Variable-Preserving Elimination)...")
    forms3 = precompute_forms(3)
    forms4 = precompute_forms(4)

    def check_lemma31(tt, n):
        N = 1 << n
        for beta in range(1, N):
            H0 = [y for y in range(N) if ((y & beta).bit_count() & 1) == 0]
            H1 = [y for y in range(N) if ((y & beta).bit_count() & 1) == 1]
            S0 = {y for y in H0 if (tt >> y) & 1}
            S1 = {y for y in H1 if (tt >> y) & 1}
            # Compute stabilizers K0, K1 inside beta^perp = H0
            K0 = {v for v in H0 if {y ^ v for y in S0} == S0}
            K1 = {v for v in H0 if {y ^ v for y in S1} == S1}
            assert len(K0) * 2 <= len(H0)
            assert len(K1) * 2 <= len(H0)
            assert 0 in K0 and 0 in K1
            assert len(K0 | K1) <= len(H0) - 1
            diff = [v for v in H0 if v not in K0 and v not in K1]
            assert len(diff) >= 1
            v2 = diff[0]
            p0 = next(y for y in H0 if ((tt >> y) & 1) != ((tt >> (y ^ v2)) & 1))
            p1 = next(y for y in H1 if ((tt >> y) & 1) != ((tt >> (y ^ v2)) & 1))
            v0 = p0
            v1 = p1 ^ p0
            c1 = (tt >> p0) & 1
            c2 = c1 ^ ((tt >> p1) & 1)
            for t in (0, 1):
                for z in (0, 1):
                    y = v0 ^ (v1 if t else 0) ^ (v2 if (z ^ c1 ^ (c2 & t)) else 0)
                    assert ((tt >> y) & 1) == z
                    assert ((y & beta).bit_count() & 1) == t

    cnt3 = 0
    for tt in range(256):
        if pcmin_exact(tt, 3, forms3) >= 2:
            cnt3 += 1
            check_lemma31(tt, 3)

    # Canonical 4-bit functions with pCmin >= 2
    f_sort = make_tt(lambda a, b, c, d: int((a <= b <= c <= d) or (a >= b >= c >= d)), 4)
    f_ip2 = make_tt(lambda a, b, c, d: (a & b) ^ (c & d), 4)
    f_tribes4 = make_tt(lambda a, b, c, d: (a | b) & (c | d), 4)
    f_andxor4 = make_tt(lambda a, b, c, d: (a & b) ^ c ^ d, 4)
    f_maj3_pad = make_tt(lambda a, b, c, d: int(a + b + c >= 2), 4)
    for name, tt in [
        ("SORT", f_sort), ("IP2", f_ip2), ("Tribes4", f_tribes4),
        ("AND_XOR4", f_andxor4), ("MAJ3_pad", f_maj3_pad)
    ]:
        assert pcmin_exact(tt, 4, forms4) >= 2, name
        check_lemma31(tt, 4)

    print(f"  PASS: All {cnt3} 3-bit functions (all 7 betas each) + 5 canonical 4-bit functions (all 15 betas each).")
    return cnt3


# ---------------------------------------------------------------------------
# Suite 2: Lemma 2.1, Lemma 3.2, and Proposition 3.3
# ---------------------------------------------------------------------------

def suite_2_lifting_and_mult():
    print("Running Suite 2: Lemma 2.1, Lemma 3.2, Proposition 3.3, and SORT^2 / MAJ3^2...")
    forms2 = precompute_forms(2)
    forms3 = precompute_forms(3)
    forms4 = precompute_forms(4)
    forms6 = precompute_forms(6)

    # Canonicalize 3-bit g with pCmin >= 2 under B_3 (permutations + bit flips)
    perms3 = list(permutations(range(3)))
    g3_reps = set()
    for tt in range(256):
        if pcmin_exact(tt, 3, forms3) < 2:
            continue
        best = tt
        for p in perms3:
            for flip in range(8):
                nt = 0
                for x in range(8):
                    nx = 0
                    for i in range(3):
                        if (((x >> p[i]) & 1) ^ ((flip >> i) & 1)):
                            nx |= (1 << i)
                    if (tt >> x) & 1:
                        nt |= (1 << nx)
                if nt < best:
                    best = nt
        g3_reps.add(best)
    g3_reps = sorted(g3_reps)

    f2_list = [
        ("DICT", 0b1010), ("XOR2", 0b0110), ("OR2", 0b1110), ("AND2", 0b1000), ("NIMP", 0b0010)
    ]
    checked = 0
    for fname, ft in f2_list:
        df = dt_depth(ft, 2)
        degf = deg2_exact(ft, 2)
        up1 = updt_exact(ft, 2, [1, 1], forms2)
        pcmf = pcmin_exact(ft, 2, forms2)
        assert up1 >= df + pcmf
        for gt in g3_reps:
            dg = dt_depth(gt, 3)
            degg = deg2_exact(gt, 3)
            comp = compose_tt(ft, 2, gt, 3)
            # Lemma 2.1 checks
            assert dt_depth(comp, 6) == df * dg
            assert deg2_exact(comp, 6) == degf * degg
            # Proposition 3.3 & Lemma 3.2 checks
            pdt_c = pdt_depth_exact(comp, 6, forms6)
            assert pdt_c >= up1 >= df + pcmf
            checked += 1

    # Exact SORT^2 and MAJ3^2 checks
    f_sort = make_tt(lambda a, b, c, d: int((a <= b <= c <= d) or (a >= b >= c >= d)), 4)
    f_maj3 = make_tt(lambda a, b, c: int(a + b + c >= 2), 3)
    assert dt_depth(f_sort, 4) == 3 and cmin_exact(f_sort, 4) == 3 and pcmin_exact(f_sort, 4, forms4) == 2
    assert updt_exact(f_sort, 4, [1, 1, 1, 1], forms4) == 5
    assert dt_depth(f_maj3, 3) == 3 and cmin_exact(f_maj3, 3) == 2 and pcmin_exact(f_maj3, 3, forms3) == 2
    assert updt_exact(f_maj3, 3, [1, 1, 1], forms3) == 5

    # Explicit depth-5 PDT for MAJ3 o MAJ3 verified on all 512 inputs + exact gran = 4 -> PDT = 5
    maj3_sq = compose_tt(f_maj3, 3, f_maj3, 3)
    gr_m2, _ = gran_and_degR(maj3_sq, 9)
    assert gr_m2 == 4  # Lemma 2.2(2) => DT^oplus >= 5
    for x in range(512):
        blks = [(x >> (3 * i)) & 7 for i in range(3)]
        q = 0
        # Reduce block 0 and block 1 to linear bits
        b0 = blks[0]
        q += 1
        l0 = (b0 & 1) if (((b0 >> 0) & 1) ^ ((b0 >> 1) & 1)) == 0 else ((b0 >> 2) & 1)
        b1 = blks[1]
        q += 1
        l1 = (b1 & 1) if (((b1 >> 0) & 1) ^ ((b1 >> 1) & 1)) == 0 else ((b1 >> 2) & 1)
        q += 1
        if l0 ^ l1 == 0:
            q += 1
            ans = l0
        else:
            b2 = blks[2]
            q += 1
            l2 = (b2 & 1) if (((b2 >> 0) & 1) ^ ((b2 >> 1) & 1)) == 0 else ((b2 >> 2) & 1)
            q += 1
            ans = l2
        assert q <= 5 and ans == ((maj3_sq >> x) & 1)

    # Explicit depth-5 PDT for SORT o SORT verified on all 2^16 = 65536 inputs
    def sort4(bits):
        a, b, c, d = bits
        return int((a <= b <= c <= d) or (a >= b >= c >= d))

    for x in range(1 << 16):
        blks = [[(x >> (4 * i + j)) & 1 for j in range(4)] for i in range(4)]
        true_val = sort4([sort4(blks[i]) for i in range(4)])
        q = 0
        # Block 0
        q += 1
        l0 = (1 ^ blks[0][0] ^ blks[0][1]) if (blks[0][0] ^ blks[0][2]) == 0 else (1 ^ blks[0][2] ^ blks[0][3])
        # Block 2
        q += 1
        l2 = (1 ^ blks[2][0] ^ blks[2][1]) if (blks[2][0] ^ blks[2][2]) == 0 else (1 ^ blks[2][2] ^ blks[2][3])
        # Compare l0 and l2
        q += 1
        if (l0 ^ l2) == 0:
            # Need 1 ^ l0 ^ g1
            q += 1
            l1 = (1 ^ blks[1][0] ^ blks[1][1]) if (blks[1][0] ^ blks[1][2]) == 0 else (1 ^ blks[1][2] ^ blks[1][3])
            q += 1
            ans = 1 ^ l0 ^ l1
        else:
            # Need 1 ^ l2 ^ g3
            q += 1
            l3 = (1 ^ blks[3][0] ^ blks[3][1]) if (blks[3][0] ^ blks[3][2]) == 0 else (1 ^ blks[3][2] ^ blks[3][3])
            q += 1
            ans = 1 ^ l2 ^ l3
        assert q == 5 and ans == true_val

    print(f"  PASS: {checked} 6-bit compositions (all {len(g3_reps)} B_3-reps with pCmin>=2), MAJ3^2 (512 inputs), SORT^2 (65536 inputs).")


# ---------------------------------------------------------------------------
# Suite 3: Theorem 2 (Product-State Composition for UPDT_lambda)
# ---------------------------------------------------------------------------

def suite_3_product_state_updt():
    print("Running Suite 3: Theorem 2 (Product-State Composition for UPDT_lambda)...")
    forms2 = precompute_forms(2)
    forms3 = precompute_forms(3)
    forms5 = precompute_forms(5)

    g3s = [
        ("MAJ3", make_tt(lambda a, b, c: int(a + b + c >= 2), 3)),
        ("IND1", make_tt(lambda s, a, b: b if s else a, 3)),
        ("AND_XOR", make_tt(lambda a, b, c: (a & b) ^ c, 3)),
        ("OR3", make_tt(lambda a, b, c: a | b | c, 3)),
        ("MUX_XOR", make_tt(lambda a, b, c: a | (b ^ c), 3)),
    ]
    f3s = [
        ("XOR3", make_tt(lambda a, b, c: a ^ b ^ c, 3)),
        ("OR3", make_tt(lambda a, b, c: a | b | c, 3)),
        ("MAJ3", make_tt(lambda a, b, c: int(a + b + c >= 2), 3)),
        ("IND1", make_tt(lambda s, a, b: b if s else a, 3)),
        ("IND1_swap", make_tt(lambda a, b, s: b if s else a, 3)),
        ("X1|X2X3", make_tt(lambda a, b, c: a | (b & c), 3)),
        ("MUX_XOR", make_tt(lambda a, b, c: a | (b ^ c), 3)),
        ("NAE3", make_tt(lambda a, b, c: int(not (a == b == c)), 3)),
    ]
    wsets = [(0, 0, 1), (1, 1, 1), (2, 3, 1), (0, 3, 2)]

    cnt = 0
    for gn, gt in g3s:
        dg = dt_depth(gt, 3)
        for fn, ft in f3s:
            comp = one_block_compose(ft, 2, gt, 3)
            for w0, w1, lam in wsets:
                lhs = updt_exact(comp, 5, [w0, w1, lam, lam, lam], forms5)
                rhs = updt_exact(ft, 3, [w0, w1, dg * lam], forms3)
                assert lhs >= rhs, (gn, fn, w0, w1, lam, lhs, rhs)
                cnt += 1

    # Also test 4-bit g (SORT, IP2, Tribes4) with 2-bit f* (N=5)
    g4s = [
        ("SORT", make_tt(lambda a, b, c, d: int((a <= b <= c <= d) or (a >= b >= c >= d)), 4)),
        ("IP2", make_tt(lambda a, b, c, d: (a & b) ^ (c & d), 4)),
        ("Tribes4", make_tt(lambda a, b, c, d: (a | b) & (c | d), 4)),
    ]
    for gn, gt in g4s:
        dg = dt_depth(gt, 4)
        for ft in (0b0110, 0b1110, 0b1000, 0b0010):
            comp = one_block_compose(ft, 1, gt, 4)
            for w0, lam in ((0, 1), (1, 1), (2, 2)):
                lhs = updt_exact(comp, 5, [w0, lam, lam, lam, lam], forms5)
                rhs = updt_exact(ft, 2, [w0, dg * lam], forms2)
                assert lhs >= rhs
                cnt += 1

    print(f"  PASS: {cnt} weighted one-block UPDT instances verified (zero violations).")


# ---------------------------------------------------------------------------
# Suite 4: Lemma 4.1, Lemma 4.2, and Proposition 4.3 (Exhaustive up to n=4)
# ---------------------------------------------------------------------------

def suite_4_antipodal_and_rank1():
    print("Running Suite 4: Lemma 4.1 (Antipodal 2-Cube), Lemma 4.2, Proposition 4.3 (all n<=4)...")

    # --- Lemma 4.1: Exhaustive for k = 2, 3, 4 + sampled k = 5, 6 ---
    G_OR = {0b0110, 0b1001, 0b1000, 0b0111}   # XOR2, XNOR2, z1&z2, ~z1|~z2 on (00,10,01,11)
    G_AND = {0b0110, 0b1001, 0b1110, 0b0001}  # XOR2, XNOR2, z1|z2, ~z1&~z2 on (00,10,01,11)

    def check_antipodal_2cubes(tt, k):
        found_or = False
        found_and = False
        N = 1 << k
        for a in range(k):
            for b in range(a + 1, k):
                for u in range(N):
                    if (u & (1 << a)) or (u & (1 << b)):
                        continue
                    v00 = (tt >> u) & 1
                    v10 = (tt >> (u | (1 << a))) & 1
                    v01 = (tt >> (u | (1 << b))) & 1
                    v11 = (tt >> (u | (1 << a) | (1 << b))) & 1
                    pat = v00 | (v10 << 1) | (v01 << 2) | (v11 << 3)
                    if pat in G_OR:
                        found_or = True
                    if pat in G_AND:
                        found_and = True
                    if found_or and found_and:
                        return True
        return found_or and found_and

    antipodal_counts = {}
    for k in (2, 3, 4):
        half = 1 << (k - 1)
        all_flip = (1 << k) - 1
        cnt = 0
        # Pairs {x, x ^ all_flip} indexed by x with MSB 0 (0 .. half-1)
        for bits in range(1, (1 << half) - 1):  # skip all-0 and all-1 (constant)
            tt = 0
            for x in range(half):
                if (bits >> x) & 1:
                    tt |= (1 << x) | (1 << (x ^ all_flip))
            assert check_antipodal_2cubes(tt, k)
            cnt += 1
        antipodal_counts[k] = cnt

    rng = random.Random(20261210)
    for k in (5, 6):
        half = 1 << (k - 1)
        all_flip = (1 << k) - 1
        for _ in range(250):
            bits = rng.randrange(1, (1 << half) - 1)
            tt = 0
            for x in range(half):
                if (bits >> x) & 1:
                    tt |= (1 << x) | (1 << (x ^ all_flip))
            assert check_antipodal_2cubes(tt, k)

    # --- Lemma 4.2: Exact pCmin = 2 for all 6 target 4-bit gadgets + IP2 Fourier spectrum ---
    forms4 = precompute_forms(4)
    ip2 = make_tt(lambda u1, v1, u2, v2: (u1 & v1) ^ (u2 & v2), 4)
    and_or = make_tt(lambda u1, v1, u2, v2: (u1 | v1) & (u2 | v2), 4)
    or_and = make_tt(lambda u1, v1, u2, v2: (u1 & v1) | (u2 & v2), 4)
    for gname, gt in [
        ("IP2", ip2), ("~IP2", ip2 ^ 0xFFFF),
        ("AND2oOR2", and_or), ("~(AND2oOR2)", and_or ^ 0xFFFF),
        ("OR2oAND2", or_and), ("~(OR2oAND2)", or_and ^ 0xFFFF),
    ]:
        assert pcmin_exact(gt, 4, forms4) == 2, gname
    # Check exact Fourier coefficients of IP2 are +-1/4
    ip2_wht = wht_int(ip2, 4)
    for g_idx, val in enumerate(ip2_wht):
        expected = 4 if (((g_idx & 1) & ((g_idx >> 1) & 1)) ^ (((g_idx >> 2) & 1) & ((g_idx >> 3) & 1))) == 0 else -4
        assert val == expected
        assert Fraction(val, 16) in (Fraction(1, 4), Fraction(-1, 4))

    # --- Proposition 4.3: Exhaustive over ALL 256 3-bit and ALL 65536 4-bit functions ---
    forms3 = precompute_forms(3)
    or2 = 0b1110
    and2 = 0b1000

    stats = {}
    for n, forms in ((3, forms3), (4, forms4)):
        N = 1 << n
        rk1_nonaff = 0
        eq_dt = 0
        lt_dt = 0
        for tt in range(1 << N):
            d2 = deg2_exact(tt, n)
            if d2 <= 1:
                continue
            pdl = find_minimal_rank1_pdl(tt, n, forms)
            if pdl is None:
                continue
            rk1_nonaff += 1
            r = len(pdl)
            assert r == d2 and r >= 2
            alphas = [step[0] for step in pdl]
            # Verify linear independence of alphas
            span_prev = {0}
            for al in alphas[:-1]:
                assert al not in span_prev
                span_prev |= {s ^ al for s in span_prev}
            assert alphas[-1] not in span_prev
            # Verify Fourier spectrum on A = alpha_r + span(alpha_1..alpha_{r-1})
            wht = wht_int(tt, n)
            expected_abs = 1 << (n - (r - 1))
            A_set = [alphas[-1] ^ s for s in span_prev]
            for u in A_set:
                assert abs(wht[u]) == expected_abs
            gr, degR = gran_and_degR(tt, n)
            assert gr == r - 1
            W_mask = 0
            for al in alphas:
                W_mask |= al
            W_size = W_mask.bit_count()
            dt = dt_depth(tt, n)
            assert degR >= (W_size + 1) // 2 >= (dt + 1) // 2
            # Verify every q in W is essential
            for q in range(n):
                if (W_mask >> q) & 1:
                    ess = any(((tt >> x) & 1) != ((tt >> (x ^ (1 << q))) & 1) for x in range(N))
                    assert ess

            if d2 == dt:
                eq_dt += 1
            else:
                lt_dt += 1
                assert W_size > r
                # Find non-zero v in V^perp subset F_2^W
                v_found = None
                for v in range(1, N):
                    if (v & W_mask) != v:
                        continue
                    if all(((v & al).bit_count() & 1) == 0 for al in alphas):
                        v_found = v
                        break
                assert v_found is not None and v_found.bit_count() >= 2
                # Construct true unflipped antipodal subcube restriction h via x^circ (zeroed on supp(v))
                supp_v = [i for i in range(n) if (v_found >> i) & 1]
                q0 = supp_v[0]
                xstar = next(x for x in range(N) if ((tt >> x) & 1) != ((tt >> (x ^ (1 << q0))) & 1))
                xcirc = xstar & ~v_found
                k = len(supp_v)
                h_tt = 0
                for z in range(1 << k):
                    pt = xcirc
                    for idx, coord in enumerate(supp_v):
                        if (z >> idx) & 1:
                            pt |= (1 << coord)
                    if (tt >> pt) & 1:
                        h_tt |= (1 << z)
                assert h_tt != 0 and h_tt != (1 << (1 << k)) - 1
                all_flip_k = (1 << k) - 1
                for z in range(1 << k):
                    assert ((h_tt >> z) & 1) == ((h_tt >> (z ^ all_flip_k)) & 1)
                # Extract g_in polarity from c_{r-1} and explicitly build actual 2-dim affine subspace A_0 subset H_{r-2}
                c_rm1 = pdl[-2][2]
                g_in = or2 if c_rm1 == 1 else and2
                target_set = G_OR if c_rm1 == 1 else G_AND
                a_rm1_al, a_rm1_b, _ = pdl[-2]
                a_r_al, a_r_b, c_r = pdl[-1]
                H_rm2 = [
                    x for x in range(N)
                    if all((((x & al).bit_count() & 1) == (b ^ 1)) for al, b, _ in pdl[:-2])
                ]
                # Find 4 points p00, p10, p01, p11 forming a 2-dim affine subspace A_0 subset H_{r-2}
                # where (u_{r-1}, u_r) ranges over F_2^2 with p11 = p00 ^ p10 ^ p01
                def eval_u_rm1(x):
                    return ((x & a_rm1_al).bit_count() & 1) ^ a_rm1_b
                def eval_u_r(x):
                    return ((x & a_r_al).bit_count() & 1) ^ c_r
                pts_by_u = {(0, 0): [], (1, 0): [], (0, 1): [], (1, 1): []}
                for x in H_rm2:
                    pts_by_u[(eval_u_rm1(x), eval_u_r(x))].append(x)
                p00 = pts_by_u[(0, 0)][0]
                p10 = pts_by_u[(1, 0)][0]
                p01 = pts_by_u[(0, 1)][0]
                p11 = p00 ^ p10 ^ p01
                assert p11 in pts_by_u[(1, 1)]
                # Map (y1, y2) -> A_0 so f(A_0(y1, y2)) == g_in(y1, y2) identically
                if c_rm1 == 1:
                    A0_pts = [p10, p00, p11, p01]  # y1 = 1^u_{r-1}, y2 = u_r -> OR_2
                else:
                    A0_pts = [p00, p10, p01, p11]  # y1 = u_{r-1}, y2 = u_r -> AND_2
                for ybits in range(4):
                    assert ((tt >> A0_pts[ybits]) & 1) == ((g_in >> ybits) & 1)
                # Find actual unflipped 2-variable subcube restriction g_out in target_set inside h_tt (hence inside f)
                g_out_pat = None
                chosen_ab = None
                chosen_base = None
                for a in range(k):
                    for b in range(a + 1, k):
                        for u in range(1 << k):
                            if (u & (1 << a)) or (u & (1 << b)):
                                continue
                            v00 = (h_tt >> u) & 1
                            v10 = (h_tt >> (u | (1 << a))) & 1
                            v01 = (h_tt >> (u | (1 << b))) & 1
                            v11 = (h_tt >> (u | (1 << a) | (1 << b))) & 1
                            pat = v00 | (v10 << 1) | (v01 << 2) | (v11 << 3)
                            if pat in target_set:
                                g_out_pat = pat
                                chosen_ab = (supp_v[a], supp_v[b])
                                base_x = xcirc
                                for idx, coord in enumerate(supp_v):
                                    if (u >> idx) & 1:
                                        base_x |= (1 << coord)
                                chosen_base = base_x
                                break
                        if g_out_pat is not None:
                            break
                    if g_out_pat is not None:
                        break
                assert g_out_pat is not None
                ja, jb = chosen_ab
                # Verify chosen_base is an ACTUAL unflipped subcube restriction of f on (ja, jb)
                assert ((chosen_base >> ja) & 1) == 0 and ((chosen_base >> jb) & 1) == 0
                for b_a in (0, 1):
                    for b_b in (0, 1):
                        actual_x = chosen_base | (b_a << ja) | (b_b << jb)
                        assert ((tt >> actual_x) & 1) == ((g_out_pat >> (b_a | (b_b << 1))) & 1)
                # Directly evaluate ACTUAL f^{o 2} on the 4-dim affine subspace A subset (F_2^n)^n
                wit0 = next(x for x in range(N) if ((tt >> x) & 1) == 0)
                wit1 = next(x for x in range(N) if ((tt >> x) & 1) == 1)
                fixed_blocks = [wit1 if ((chosen_base >> t) & 1) else wit0 for t in range(n)]
                actual_comp4 = 0
                for bits4 in range(16):
                    y1_bits = bits4 & 3
                    y2_bits = (bits4 >> 2) & 3
                    outer_in = 0
                    for t in range(n):
                        if t == ja:
                            blk = A0_pts[y1_bits]
                        elif t == jb:
                            blk = A0_pts[y2_bits]
                        else:
                            blk = fixed_blocks[t]
                        if (tt >> blk) & 1:
                            outer_in |= (1 << t)
                    if (tt >> outer_in) & 1:
                        actual_comp4 |= (1 << bits4)
                assert actual_comp4 == compose_tt(g_out_pat, 2, g_in, 2)
                assert pcmin_exact(actual_comp4, 4, forms4) == 2
        stats[n] = (rk1_nonaff, eq_dt, lt_dt)

    print(
        f"  PASS: Antipodal 2-Cube ({antipodal_counts}, plus 500 sampled k=5,6); "
        f"Lemma 4.2 (all 6 gadgets); "
        f"Prop 4.3 n=3: {stats[3]} (rk1_nonaff, deg2==DT, deg2<DT), "
        f"n=4: {stats[4]} (100% verified)."
    )
    return stats


# ---------------------------------------------------------------------------
# Suite 5: Theorem 3 (Tightness f_n, Separation gbar_n, Refutation F_m)
# ---------------------------------------------------------------------------

def suite_5_tightness_and_refutation():
    print("Running Suite 5: Theorem 3 (Tightness f_n, Separation gbar_n, Refutation F_m)...")

    # --- Part (1): f_n(x_1..x_n) = x_1 | (x_2 ^ ... ^ x_n) ---
    def eval_fn(n, bits):
        p = 0
        for b in bits[1:]:
            p ^= b
        return bits[0] | p

    def eval_fn_power_true(n, k, bits):
        if k == 1:
            return eval_fn(n, bits)
        sub_len = n ** (k - 1)
        vals = [eval_fn_power_true(n, k - 1, bits[i * sub_len:(i + 1) * sub_len]) for i in range(n)]
        return eval_fn(n, vals)

    def reduce_fn_power_to_affine(n, k, bits):
        """Simulates the affine-reducing PDT of depth L(k) = (n^k - 1)//(n - 1);
        returns (affine_val, queries_used_to_reduce_to_affine, is_constant)."""
        if k == 1:
            # Query x_1 (1 query)
            if bits[0] == 1:
                return (1, 1, True)
            p = 0
            for b in bits[1:]:
                p ^= b
            return (p, 1, False)
        sub_len = n ** (k - 1)
        q = 0
        val0, q0, is_c0 = reduce_fn_power_to_affine(n, k - 1, bits[0:sub_len])
        q += q0
        # Query A_1 if not already constant (actually upper bound always pays <= 1)
        if not is_c0:
            q += 1
        if val0 == 1:
            return (1, q, True)
        # Sequentially reduce blocks 2..n to affine forms and XOR them (no extra query!)
        xor_val = 0
        all_const = True
        for i in range(1, n):
            vi, qi, is_ci = reduce_fn_power_to_affine(n, k - 1, bits[i * sub_len:(i + 1) * sub_len])
            q += qi
            xor_val ^= vi
            if not is_ci:
                all_const = False
        return (xor_val, q, all_const)

    for n in (2, 3, 4, 5):
        fn_tt = make_tt(lambda *xs: eval_fn(len(xs), xs), n)
        assert dt_depth(fn_tt, n) == n
        assert cmin_exact(fn_tt, n) == 1
        assert pdt_depth_exact(fn_tt, n) == 2
        wht = wht_int(fn_tt, n)
        assert wht[(1 << n) - 1] == (1 << (n - 1))  # f_hat(1^n) = 1/2

    # Exhaustive check on f_2^2 (4 bits), f_2^3 (8 bits), f_3^2 (9 bits)
    for n, k in ((2, 2), (2, 3), (3, 2)):
        N = n ** k
        target_depth = (n ** k - 1) // (n - 1) + 1
        tt = 0
        max_q = 0
        for x in range(1 << N):
            bits = [(x >> i) & 1 for i in range(N)]
            tv = eval_fn_power_true(n, k, bits)
            if tv:
                tt |= (1 << x)
            val, q_red, is_c = reduce_fn_power_to_affine(n, k, bits)
            total_q = q_red + (0 if is_c else 1)
            assert val == tv
            if total_q > max_q:
                max_q = total_q
        assert max_q <= target_depth
        gr, _ = gran_and_degR(tt, N)
        assert gr == target_depth - 1  # Matches upper bound EXACTLY!

    # Sampled check on f_3^3 (27 bits) and f_4^2 (16 bits)
    rng = random.Random(314159)
    for n, k in ((3, 3), (4, 2)):
        N = n ** k
        target_depth = (n ** k - 1) // (n - 1) + 1
        for _ in range(500):
            bits = [rng.randrange(2) for _ in range(N)]
            tv = eval_fn_power_true(n, k, bits)
            val, q_red, is_c = reduce_fn_power_to_affine(n, k, bits)
            assert val == tv and (q_red + (0 if is_c else 1)) <= target_depth

    # --- Part (2): gbar_n(x_1..x_n) = x_1 & ~x_2 & ... & ~x_{n-3} & EQ_3(x_{n-2}, x_{n-1}, x_n) ---
    for n in (5, 6, 7):
        def gbar_fn(*xs):
            if xs[0] != 1:
                return 0
            for b in xs[1:len(xs) - 3]:
                if b != 0:
                    return 0
            a, b, c = xs[-3], xs[-2], xs[-1]
            return int(a == b == c)

        gt = make_tt(gbar_fn, n)
        assert (gt & 1) == 0  # gbar_n(0^n) = 0
        assert ((gt >> ((1 << n) - 1)) & 1) == 0  # gbar_n(1^n) = 0
        assert cert_at_x(gt, n, 0) == 1
        assert cert_at_x(gt, n, (1 << n) - 1) == 1
        assert cmin_exact(gt, n) == 1
        assert deg2_exact(gt, n) == n - 1
        assert dt_depth(gt, n) == n
        # Verify rank-1 PDL of length n - 1 exists
        # (Checking explicitly via the PDL from PROOF.md on all 2^n inputs)
        for x in range(1 << n):
            bits = [(x >> i) & 1 for i in range(n)]
            if bits[0] == 0:
                out = 0
            elif any(bits[i] == 1 for i in range(1, n - 3)):
                out = 0
            elif (bits[-3] ^ bits[-2]) == 1:
                out = 0
            else:
                out = 1 ^ bits[-3] ^ bits[-1]
            assert out == ((gt >> x) & 1)
        # Verify explicit 4-dim affine restriction of gbar_n^2 has pCmin == 2:
        # Inner A_0: fix x_1=1, x_2=..=x_{n-3}=0, x_{n-2}=0 -> gbar_n = ~x_{n-1} & ~x_n (aff. equiv AND_2)
        # Outer: fix x_1=1, x_2=..=x_{n-3}=0, x_{n-2}=0 -> ~x_{n-1} & ~x_n;
        # Wait: fix x_{n-2}=1 -> x_{n-1} & x_n; fix x_{n-2}=0 -> ~x_{n-1} & ~x_n!
        # Composing g_out(z1, z2) = ~z1 & ~z2 with g_in(u, v) = u & v gives ~(u1&v1) & ~(u2&v2)?
        # Wait: let's check both! g_in(u, v) = ~u & ~v (= 1 only at (0,0)), g_out(z1, z2) = ~z1 & ~z2:
        # g_out(g_in(u1, v1), g_in(u2, v2)) = ~( ~u1 & ~v1 ) & ~( ~u2 & ~v2 ) = (u1 | v1) & (u2 | v2) = AND_2 o OR_2!
        # Let's verify this directly on gbar_n o gbar_n!
        # Fixed blocks: block 0 needs gbar_n = 1 (take y_one = (1, 0..0, 0, 0, 0)), blocks 1..n-3 need gbar_n = 0 (take 0^n),
        # block n-3 (i.e. x_{n-2}) needs gbar_n = 0 (take 0^n), and blocks n-2, n-1 vary over A_0 = {(1, 0..0, 0, u, v)}!
        y_one = [1] + [0] * (n - 1)
        y_zero = [0] * n
        assert gbar_fn(*y_one) == 1 and gbar_fn(*y_zero) == 0
        restr_tt = 0
        for pt in range(16):
            u1, v1, u2, v2 = (pt >> 0) & 1, (pt >> 1) & 1, (pt >> 2) & 1, (pt >> 3) & 1
            b_u1 = [1] + [0] * (n - 3) + [u1, v1]
            b_u2 = [1] + [0] * (n - 3) + [u2, v2]
            outer_in = [gbar_fn(*y_one)] + [gbar_fn(*y_zero)] * (n - 4) + [gbar_fn(*y_zero), gbar_fn(*b_u1), gbar_fn(*b_u2)]
            if gbar_fn(*outer_in):
                restr_tt |= (1 << pt)
        assert pcmin_exact(restr_tt, 4) == 2

    # --- Part (3): F_m(s, x_1..x_{2m}, y_1..y_m) and F_m o MAJ_3 ---
    def eval_Fm(m, s, xs, ys):
        if s == 0:
            p = 0
            for b in xs:
                p ^= b
            return p
        return int(any(ys))

    def maj3(a, b, c):
        return int(a + b + c >= 2)

    for m in (2, 3):
        n_vars = 1 + 3 * m
        Fm_tt = 0
        for pt in range(1 << n_vars):
            s_bit = pt & 1
            xs = [(pt >> (1 + i)) & 1 for i in range(2 * m)]
            ys = [(pt >> (1 + 2 * m + j)) & 1 for j in range(m)]
            if eval_Fm(m, s_bit, xs, ys):
                Fm_tt |= (1 << pt)
        # Check exact Fourier coeff on (1, 0^{2m}, 1^m) = -2^{-m}
        wht = wht_int(Fm_tt, n_vars)
        target_char = 1 | (((1 << m) - 1) << (1 + 2 * m))
        # f_hat = wht / 2^{n_vars} = -1 / 2^m  <=>  wht == -(2^{n_vars - m}) = -(2^{2m + 1})
        assert wht[target_char] == -(1 << (n_vars - m))
        gr, _ = gran_and_degR(Fm_tt, n_vars)
        assert gr == m  # => DT^oplus[F_m] >= m + 1 (and trivial tree has depth m + 1)
        # Exhaustively verify C_min^oplus[F_m] == 2 across ALL 2^{n_vars} - 1 non-zero parities
        all_mask = (1 << (1 << n_vars)) - 1
        forms_Fm = precompute_forms(n_vars)
        for a in range(1, 1 << n_vars):
            m1 = forms_Fm[a]
            m0 = all_mask ^ m1
            o1 = Fm_tt & m1
            o0 = Fm_tt & m0
            assert o1 != 0 and o1 != m1
            assert o0 != 0 and o0 != m0
        if m == 2:
            assert dt_depth(Fm_tt, n_vars) == 2 * m + 1
        # Simulate depth-(2m + 3) PDT for F_m o MAJ_3 on 2000 inputs
        for trial in range(2000):
            # Mix adversarial (s_blk=0, s_blk=1, all-0 y, etc.) and pseudorandom inputs
            if trial < 200:
                s_blk = (0, 0, 0) if (trial % 2 == 0) else (1, 1, 1)
                x_blks = [(rng.randrange(2), rng.randrange(2), rng.randrange(2)) for _ in range(2 * m)]
                y_blks = [(0, 0, 0) for _ in range(m)]
            else:
                s_blk = (rng.randrange(2), rng.randrange(2), rng.randrange(2))
                x_blks = [(rng.randrange(2), rng.randrange(2), rng.randrange(2)) for _ in range(2 * m)]
                y_blks = [(rng.randrange(2), rng.randrange(2), rng.randrange(2)) for _ in range(m)]
            true_v = eval_Fm(
                m,
                maj3(*s_blk),
                [maj3(*b) for b in x_blks],
                [maj3(*b) for b in y_blks],
            )
            # Run explicit PDT
            q = 0
            q += 1
            s_val = s_blk[0] if (s_blk[0] ^ s_blk[1]) == 0 else s_blk[2]
            q += 1  # query s_val
            if s_val == 0:
                acc = 0
                for b in x_blks:
                    q += 1
                    li = b[0] if (b[0] ^ b[1]) == 0 else b[2]
                    acc ^= li
                q += 1  # single parity query XOR of all li
                ans = acc
            else:
                ans = 0
                for b in y_blks:
                    q += 1
                    lj = b[0] if (b[0] ^ b[1]) == 0 else b[2]
                    q += 1
                    if lj == 1:
                        ans = 1
                        break
            assert ans == true_v and q <= 2 * m + 3
        assert (2 * m + 3) < (2 * m + 1) + (m + 1)  # 2m + 3 < 3m + 2

    print("  PASS: Tightness f_n (n=2..5, exact f_2^2, f_2^3, f_3^2), separation gbar_n (n=5,6,7), refutation F_m (m=2,3).")


# ---------------------------------------------------------------------------
# Suite 6: Self-AST Purity Audit
# ---------------------------------------------------------------------------

def suite_6_ast_purity():
    print("Running Suite 6: AST Purity Audit...")
    src_path = Path(__file__).resolve()
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    allowed_imports = {"ast", "fractions", "functools", "itertools", "pathlib", "random", "sys"}
    forbidden_type_names = {"fl" + "oat", "comp" + "lex"}
    forbidden_calls = forbidden_type_names | {"eval", "exec", "compile", "__import__"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module is not None and node.module.split(".")[0] in allowed_imports, f"Disallowed import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in forbidden_type_names, f"Forbidden constant: {node.value!r}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div), "Forbidden ast.Div operator"
            if isinstance(node.op, ast.Pow):
                # Ensure exponent is not negative
                if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                    raise AssertionError("Negative ast.Pow exponent")
                if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                    raise AssertionError("Negative ast.Pow exponent")
        elif isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, ast.Div), "Forbidden /= operator"
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_calls, f"Forbidden identifier: {node.id}"

    print("  PASS: Pure stdlib only; zero float, zero complex, zero ast.Div, zero negative ast.Pow.")


def main():
    suite_1_elimination()
    suite_2_lifting_and_mult()
    suite_3_product_state_updt()
    suite_4_antipodal_and_rank1()
    suite_5_tightness_and_refutation()
    suite_6_ast_purity()
    print("\nALL 6 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
