#!/usr/bin/env python3
"""Exact zero-float verifier for lazorec-2203.00071-diam-psi-two."""

from collections import deque
from math import gcd


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def factor(n: int) -> dict[int, int]:
    f: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def psi_brute(n: int) -> int:
    """Exact sum of element orders in Z/nZ by direct definition."""
    return sum(n // gcd(n, k) for k in range(n))


def psi_formula(n: int) -> int:
    res = 1
    for p, a in factor(n).items():
        res *= (p ** (2 * a + 1) + 1) // (p + 1)
    return res


def divisors_gt1(n: int) -> list[int]:
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * (p ** e) for d in ds for e in range(a + 1)]
    return sorted(d for d in ds if d > 1)


def choose_bc(a: int) -> tuple[int, int]:
    assert a >= 2
    if a == 2:
        return (1, 2)
    if a in (3, 4):
        return (2, 3)
    for r in range(a + 1, 2 * a):
        if is_prime(r):
            c = (r - 1) // 2
            return (c - 1, c)
    raise AssertionError(f"Bertrand failed for a={a}")


def check_witness_no_common_neighbor(p: int, a: int, m: int) -> None:
    """Verify x = p^b * m and y = p^c have no common neighbor in psi_{C_{p^a * m}}."""
    assert is_prime(p) and a >= 2 and m > 1 and gcd(p, m) == 1
    b, c = choose_bc(a)
    n = (p ** a) * m
    x = (p ** b) * m
    y = p ** c
    assert x > 1 and y > 1 and n % x == 0 and n % y == 0
    assert x % y != 0 and y % x != 0
    px = psi_formula(x)
    py = psi_formula(y)
    for z in divisors_gt1(n):
        pz = psi_formula(z)
        adj_x = (x % z == 0 and px % pz == 0) or (z % x == 0 and pz % px == 0)
        adj_y = (y % z == 0 and py % pz == 0) or (z % y == 0 and pz % py == 0)
        assert not (adj_x and adj_y), f"Common neighbor {z} for n={n}, x={x}, y={y}"


def graph_diameter(n: int) -> int:
    """Returns exact diameter, or -1 if disconnected, or -2 if empty."""
    ds = divisors_gt1(n)
    if not ds:
        return -2
    ps = [psi_formula(d) for d in ds]
    k = len(ds)
    adj: list[list[int]] = [[] for _ in range(k)]
    for i in range(k):
        for j in range(i + 1, k):
            if ds[j] % ds[i] == 0 and ps[j] % ps[i] == 0:
                adj[i].append(j)
                adj[j].append(i)
    diam = 0
    for s in range(k):
        dist = [-1] * k
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        if any(d == -1 for d in dist):
            return -1
        diam = max(diam, max(dist))
    return diam


def main() -> None:
    # 1. Lemma 1: psi_formula matches brute-force sum of element orders for n = 1..200
    for n in range(1, 201):
        assert psi_brute(n) == psi_formula(n), f"Lemma 1 failed at n={n}"

    # 2. Lemma 2: gcd(psi(p^x), psi(p^y)) = (p^gcd(2x+1,2y+1)+1)/(p+1)
    for p in (2, 3, 5, 7, 11, 13):
        for x in range(0, 12):
            px = (p ** (2 * x + 1) + 1) // (p + 1)
            for y in range(0, 12):
                py = (p ** (2 * y + 1) + 1) // (p + 1)
                g = gcd(2 * x + 1, 2 * y + 1)
                expected = (p ** g + 1) // (p + 1)
                assert gcd(px, py) == expected, f"Lemma 2 failed at p={p}, x={x}, y={y}"
                assert (py % px == 0) == ((2 * y + 1) % (2 * x + 1) == 0)

    # 3. Lemma 3: exponent pair (b, c) for a = 2..1000
    for a in range(2, 1001):
        b, c = choose_bc(a)
        assert 1 <= b < c <= a
        assert is_prime(2 * c + 1)
        assert 3 * (2 * b + 1) > 2 * a + 1
        for t in range(1, b + 1):
            assert gcd(2 * t + 1, 2 * c + 1) == 1
        for u in range(c, a + 1):
            assert (2 * u + 1) % (2 * b + 1) != 0

    # 4. Step 1: prime powers p^a (a = 0..10) never have diameter 2
    for p in (2, 3, 5):
        for a in range(0, 11):
            d = graph_diameter(p ** a)
            assert d != 2, f"Prime power p^a={p}^{a} had diam=2"
        # Also verify explicit isolated vertex z for a >= 4
        for a in range(4, 30):
            qs = [q for q in range(a + 2, 2 * a + 2) if is_prime(q)]
            assert qs, f"No prime in ({a+1}, {2*a+1}]"
            q = qs[0]
            assert q % 2 == 1 and 3 * q > 2 * a + 1
            z = (q - 1) // 2
            assert 1 <= z <= a

    # 5. Step 2: check exact witness on all non-square-free n <= 600 with |pi(n)| >= 2,
    #    plus full graph diameter != 2 on all non-square-free n <= 600.
    non_sqfree_checked = 0
    for n in range(1, 601):
        fac = factor(n)
        if any(a >= 2 for a in fac.values()):
            non_sqfree_checked += 1
            d = graph_diameter(n)
            assert d != 2, f"COUNTEREXAMPLE at n={n}: diam={d}"
            if len(fac) >= 2:
                for p, a in fac.items():
                    if a >= 2:
                        check_witness_no_common_neighbor(p, a, n // (p ** a))

    # 6. Targeted larger prime-power + high-divisibility cases
    extra = [
        (2, 4, 5), (2, 4, 5 * 11), (2, 5, 3 * 5), (2, 6, 5 * 17),
        (3, 2, 19 * 197), (3, 4, 7 * 19), (3, 5, 5 * 7 * 19),
    ]
    for p, a, m in extra:
        check_witness_no_common_neighbor(p, a, m)

    # 7. Sanity check positive examples (square-free with >= 2 primes have diam = 2)
    for n in (6, 10, 15, 30, 210):
        assert graph_diameter(n) == 2, f"Expected diam=2 for square-free n={n}"

    print(f"ALL_CHECKS_PASSED (non_sqfree_checked={non_sqfree_checked}, a_range=2..1000, extra={len(extra)})")


if __name__ == "__main__":
    main()
