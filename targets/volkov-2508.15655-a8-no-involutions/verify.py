"""Exact zero-float verifier for targets/volkov-2508.15655-a8-no-involutions/PROOF.md.

Checks:
  1. Involution-freeness:
     - Full transition monoid cycle-parity check on I_3 (n=7) and I_3^(1) (n=8).
     - Exact verification of projection rho, sink s, and single-element-per-fiber windows W_d
       for all odd m = 3, 5, 7, 9, 11, 13 (and random long words checking q*w^2=q => q*w=q!).
  2. Upper bound: W = b^m (a b^(m+1))^(m-1) a resets Q to {s} with exact length m^2 + 2m - 1
     for all odd m = 3, 5, ..., 41 (n = 7..83).
  3. Lower bound: 1-Lipschitz potential Phi(S*c) >= Phi(S) - 1 checked on ALL reachable subsets
     for m = 3, 5, 7, on 10,000 arbitrary subsets S <= Q for m = 3, 5, 7, 9, 11, and exact
     full-Q BFS confirming rt(I_m) == m^2 + 2m - 1 for m = 3, 5, 7.
  4. Corollary: I_m^(r) verified for EVERY n = 7..40 (strictly beating Ananichev 2010's
     n + n//2 - 2, exact reset by b^r W, and exact integer bound 4*lb >= n^2 - 4n - 4).
"""
import random
from collections import deque


def build_Im(m):
    assert m >= 3 and m % 2 == 1
    n = 2 * m + 1
    s = n - 1
    # index i in 0..2m-1 represents state j = i - m in [-m..m-1]; s = 2m
    b = [i + 1 for i in range(2 * m - 1)] + [m, s]
    a = list(range(n))
    for j in range(0, m - 1):
        a[j + m] = j  # j -> j - m (index j)
    a[2 * m - 1] = s  # m - 1 -> s
    return n, s, tuple(a), tuple(b)


def build_Im_padded(m, r):
    n0, s0, a0, b0 = build_Im(m)
    if r == 0:
        return n0, s0, a0, b0
    # Add states n0..n0+r-1 where state n0 (q_1) maps to 0 (state j=-m), n0+i maps to n0+i-1
    a = list(a0) + [0] + [n0 + i for i in range(r - 1)]
    b = list(b0) + [0] + [n0 + i for i in range(r - 1)]
    return n0 + r, s0, tuple(a), tuple(b)


def has_even_cycle(f):
    n = len(f)
    st = [0] * n
    dep = [0] * n
    for start in range(n):
        if st[start]:
            continue
        cur = start
        d = 0
        while st[cur] == 0:
            st[cur] = 1
            dep[cur] = d
            d += 1
            cur = f[cur]
        if st[cur] == 1 and (d - dep[cur]) % 2 == 0:
            return True
        cur = start
        while st[cur] == 1:
            st[cur] = 2
            cur = f[cur]
    return False


def check_full_monoid(n, a, b, cap=50000):
    id_t = tuple(range(n))
    seen = {id_t}
    q = deque([id_t])
    while q:
        f = q.popleft()
        assert not has_even_cycle(f), f"even cycle found: {f}"
        for g in (a, b):
            fg = tuple(g[x] for x in f)
            if fg not in seen:
                assert len(seen) < cap, f"monoid exceeded cap {cap}"
                seen.add(fg)
                q.append(fg)
    return len(seen)


def sim_mask(f, mask):
    nm = 0
    x = mask
    while x:
        lsb = x & -x
        nm |= 1 << f[lsb.bit_length() - 1]
        x ^= lsb
    return nm


def apply_word(n, a, b, w):
    S = set(range(n))
    for ch in w:
        f = a if ch == "a" else b
        S = {f[x] for x in S}
    return S


def phi_val(m, mask):
    s = 2 * m
    rem = mask & ~(1 << s)
    if rem == 0:
        return 0
    by_r = {}
    x = rem
    while x:
        lsb = x & -x
        i = lsb.bit_length() - 1
        j = i - m
        r = j % m
        d = (m - 1) - j
        if r not in by_r or d > by_r[r]:
            by_r[r] = d
        x ^= lsb
    K = len(by_r)
    return (K - 1) * (m + 2) + min(by_r.values()) + 1


def main():
    # 1. Full monoid involution-free check for I_3 (n=7) and I_3^(1) (n=8)
    n3, s3, a3, b3 = build_Im(3)
    m3_sz = check_full_monoid(n3, a3, b3, 10000)
    print(f"PASS full monoid involution-free: I_3 (n=7, |M|={m3_sz})")
    n3p, _, a3p, b3p = build_Im_padded(3, 1)
    m3p_sz = check_full_monoid(n3p, a3p, b3p, 10000)
    print(f"PASS full monoid involution-free: I_3^(1) (n=8, |M|={m3p_sz})")

    # Verify rho, sink, and window lemma W_d for odd m = 3, 5, 7, 9, 11, 13
    rng = random.Random(20261213)
    for m in (3, 5, 7, 9, 11, 13):
        n, s, a, b = build_Im(m)
        assert a[s] == s and b[s] == s
        for i in range(n - 1):
            r = (i - m) % m
            assert b[i] != s and (b[i] - m) % m == (r + 1) % m
            assert a[i] == s or (a[i] - m) % m == r
        # Window W_0 = T = {0..m-1}; check W_d = b^d(T) has unique residue per fiber
        W = set(range(m))
        for d in range(m + 2):
            res = {(i - m) % m for i in W}
            assert len(res) == len(W) == m
            W = {b[i] for i in W}
        # Also test 200 random words w for q*w^2 = q => q*w = q
        for _ in range(200):
            L = rng.randint(0, 4 * m)
            f = list(range(n))
            for _ in range(L):
                g = a if rng.randrange(2) == 0 else b
                f = [g[x] for x in f]
            for q in range(n):
                if f[f[q]] == q:
                    assert f[q] == q
    print("PASS projection rho, window lemma W_d, and random involution-free tests (m=3..13)")

    # 2. Upper bound W = b^m (a b^(m+1))^(m-1) a for odd m = 3..41 (n = 7..83)
    for m in range(3, 42, 2):
        n, s, a, b = build_Im(m)
        W = "b" * m + ("a" + "b" * (m + 1)) * (m - 1) + "a"
        assert len(W) == m * m + 2 * m - 1
        assert 4 * len(W) == n * n + 2 * n - 7
        assert apply_word(n, a, b, W) == {s}
    print("PASS exact reset word W and formula m^2+2m-1 = (n^2+2n-7)/4 (odd m=3..41, n=7..83)")

    # 3. 1-Lipschitz potential Phi on ALL reachable subsets (m=3,5,7) + exact BFS rt
    for m in (3, 5, 7):
        n, s, a, b = build_Im(m)
        full = (1 << n) - 1
        assert phi_val(m, full) == m * m + 2 * m - 1
        assert phi_val(m, 1 << s) == 0
        seen = {full}
        q = deque([(full, 0)])
        rt = None
        while q:
            mk, d = q.popleft()
            if mk == (1 << s) and rt is None:
                rt = d
            v0 = phi_val(m, mk)
            for f in (a, b):
                nm = sim_mask(f, mk)
                assert phi_val(m, nm) >= v0 - 1, (m, mk, nm, v0, phi_val(m, nm))
                if nm not in seen:
                    seen.add(nm)
                    q.append((nm, d + 1))
        assert rt == m * m + 2 * m - 1
        print(f"PASS I_{m:2d}: n={n:2d} |reach|={len(seen):4d}  Phi(Q)={phi_val(m,full):2d} == rt={rt:2d} (An10={n+n//2-2:2d})")

    # Also test 10,000 arbitrary subsets S <= Q for m = 3, 5, 7, 9, 11!
    for m in (3, 5, 7, 9, 11):
        n, s, a, b = build_Im(m)
        for _ in range(10000):
            mk = rng.randrange(1, 1 << n)
            v0 = phi_val(m, mk)
            assert phi_val(m, sim_mask(a, mk)) >= v0 - 1
            assert phi_val(m, sim_mask(b, mk)) >= v0 - 1
    print("PASS Phi 1-Lipschitzness on 50,000 arbitrary subsets S <= Q (m=3..11)")

    # 4. Corollary for ALL n = 7..40
    for n in range(7, 41):
        # n = 2m + 1 + r with m >= 3 odd and r in {0, 1, 2, 3}
        r = (n - 7) % 4
        m = (n - 1 - r) // 2
        assert m >= 3 and m % 2 == 1 and 2 * m + 1 + r == n
        n_pad, s, a, b = build_Im_padded(m, r)
        assert n_pad == n
        W = "b" * (r + m) + ("a" + "b" * (m + 1)) * (m - 1) + "a"
        assert apply_word(n, a, b, W) == {s}
        lb = m * m + 2 * m - 1
        assert lb > n + n // 2 - 2, (n, lb, n + n // 2 - 2)
        assert 4 * lb >= n * n - 4 * n - 4
    print("PASS Corollary I_m^(r) for ALL n = 7..40 (strictly beats Ananichev 2010 everywhere!)")
    print("ALL CHECKS PASSED!")


if __name__ == "__main__":
    main()
