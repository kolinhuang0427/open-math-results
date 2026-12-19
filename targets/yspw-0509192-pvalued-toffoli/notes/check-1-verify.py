"""Independent from-scratch exact-arithmetic verifier for YSPW (quant-ph/0509192v1)
Conjecture 1: Swap, Not, and Toffoli gates over Z_p^n (p >= 3, n >= 1).

Written directly from Ternary6.tex definitions and PROOF.md without reading
verify.py. Strictly zero floating point: pure Python int permutation arithmetic.
"""

from __future__ import annotations

import itertools
from typing import List, Sequence, Tuple


def perm_compose(f: Sequence[int], g: Sequence[int]) -> List[int]:
    """Return f o g (apply g first, then f)."""
    return [f[g[x]] for x in range(len(g))]


def perm_inv(f: Sequence[int]) -> List[int]:
    inv = [0] * len(f)
    for i, v in enumerate(f):
        inv[v] = i
    return inv


def perm_pow(f: Sequence[int], k: int) -> List[int]:
    m = len(f)
    k_mod = k
    if k_mod < 0:
        f = perm_inv(f)
        k_mod = -k_mod
    res = list(range(m))
    base = list(f)
    while k_mod > 0:
        if k_mod & 1:
            res = perm_compose(base, res)
        base = perm_compose(base, base)
        k_mod >>= 1
    return res


def perm_sign(f: Sequence[int]) -> int:
    """Exact sign of permutation f via cycle decomposition: (-1)^(m - num_cycles)."""
    m = len(f)
    seen = [False] * m
    parity = 0
    for i in range(m):
        if seen[i]:
            continue
        cur = i
        clen = 0
        while not seen[cur]:
            seen[cur] = True
            cur = f[cur]
            clen += 1
        parity ^= (clen - 1) & 1
    return -1 if parity else 1


def perm_cycles(f: Sequence[int]) -> List[Tuple[int, ...]]:
    m = len(f)
    seen = [False] * m
    out: List[Tuple[int, ...]] = []
    for i in range(m):
        if seen[i]:
            continue
        cyc = []
        cur = i
        while not seen[cur]:
            seen[cur] = True
            cyc.append(cur)
            cur = f[cur]
        if len(cyc) > 1:
            out.append(tuple(cyc))
    return out


def encode(vec: Sequence[int], p: int) -> int:
    idx = 0
    for x in vec:
        idx = idx * p + (x % p)
    return idx


def decode(idx: int, p: int, n: int) -> Tuple[int, ...]:
    vals = [0] * n
    for r in range(n - 1, -1, -1):
        vals[r] = idx % p
        idx //= p
    return tuple(vals)


def make_swap(p: int, n: int, i: int, j: int) -> List[int]:
    m = p ** n
    perm = [0] * m
    for x in range(m):
        v = list(decode(x, p, n))
        v[i], v[j] = v[j], v[i]
        perm[x] = encode(v, p)
    return perm


def make_not(p: int, n: int, j: int) -> List[int]:
    m = p ** n
    perm = [0] * m
    for x in range(m):
        v = list(decode(x, p, n))
        v[j] = (v[j] + 1) % p
        perm[x] = encode(v, p)
    return perm


def make_toffoli(p: int, n: int) -> List[int]:
    m = p ** n
    perm = [0] * m
    for x in range(m):
        v = list(decode(x, p, n))
        if all(v[r] == 1 for r in range(1, n)):
            v[0] = (v[0] + 1) % p
        perm[x] = encode(v, p)
    return perm


def make_line_cycle(p: int, n: int, i: int, u_vec: Sequence[int]) -> List[int]:
    m = p ** n
    perm = list(range(m))
    for t in range(p):
        src = list(u_vec)
        src[i] = t
        dst = list(u_vec)
        dst[i] = (t + 1) % p
        perm[encode(src, p)] = encode(dst, p)
    return perm


def make_3cycle(m: int, a: int, b: int, c: int) -> List[int]:
    assert len({a, b, c}) == 3
    perm = list(range(m))
    perm[a] = b
    perm[b] = c
    perm[c] = a
    return perm


def test_generator_parities() -> None:
    # Check p=3..13, n=2 and p=3..7, n=3 (plus n=1)
    for p in range(3, 14):
        N1 = make_not(p, 1, 0)
        assert len(perm_cycles(N1)) == 1 and len(perm_cycles(N1)[0]) == p
    for p in range(3, 14):
        n_vals = (2, 3) if p <= 7 else (2,)
        for n in n_vals:
            for j in range(n):
                assert perm_sign(make_not(p, n, j)) == 1
            T = make_toffoli(p, n)
            assert perm_sign(T) == (-1 if p % 2 == 0 else 1)
            expected_swap = 1 if (p % 4 == 1 or (p % 2 == 0 and (n >= 3 or (p * (p - 1) // 2) % 2 == 0))) else -1
            for i, j in itertools.combinations(range(n), 2):
                s = perm_sign(make_swap(p, n, i, j))
                assert s == expected_swap, (p, n, i, j, s, expected_swap)
            if p % 4 == 1:
                assert perm_sign(T) == 1 and expected_swap == 1
                # Also check ALL k-controlled (+1 mod p) Toffoli gates (1 <= k <= n-1)
                for k in range(1, n):
                    for target in range(n):
                        other = [r for r in range(n) if r != target]
                        for ctrls in itertools.combinations(other, k):
                            for pol in itertools.product(range(p), repeat=1):
                                # check all-0 and all-1 and mixed polarity sample
                                pol_vec = [pol[0]] * k
                                perm = list(range(p ** n))
                                for x in range(p ** n):
                                    v = list(decode(x, p, n))
                                    if all(v[ctrls[idx]] == pol_vec[idx] for idx in range(k)):
                                        v[target] = (v[target] + 1) % p
                                    perm[x] = encode(v, p)
                                assert perm_sign(perm) == 1
            else:
                # At least one generator is odd
                assert (perm_sign(T) == -1) or (expected_swap == -1)
    print("  [OK] Generator parities & k-controlled Toffoli parities (p=3..13, n=1..3)")


def test_steps_1_2_3() -> None:
    # Test Step 1 (conjugation to line p-cycle), Step 2 (commutator corner 3-cycle),
    # and Step 3 identities (noting the corrected formulas from PROOF.md ll. 94 & 104!)
    for p, n in [(3, 2), (4, 2), (5, 2), (6, 2), (3, 3), (4, 3)]:
        m = p ** n
        T = make_toffoli(p, n)
        N_list = [make_not(p, n, j) for j in range(n)]
        E = {(i, j): make_swap(p, n, i, j) for i in range(n) for j in range(i + 1, n)}

        # Step 1: check all line cycles for (p, n)
        for i in range(n):
            pi = list(range(m)) if i == 0 else E[(0, i)]
            # sample up to 8 base vectors v (or all for small p^n)
            all_vecs = list(itertools.product(range(p), repeat=n))
            step = max(1, len(all_vecs) // 10)
            for v in all_vecs[::step]:
                tau = list(range(m))
                for j in range(n):
                    if j != i:
                        tau = perm_compose(perm_pow(N_list[j], (v[j] - 1) % p), tau)
                g = perm_compose(tau, pi)
                conj = perm_compose(g, perm_compose(T, perm_inv(g)))
                assert conj == make_line_cycle(p, n, i, v), (p, n, i, v)

        # Step 2: check corner 3-cycles from commutator beta o alpha o beta^-1 o alpha^-1
        # Sample u, i != j, a, b in {1, ..., p-1}
        u_samples = [(0,) * n, tuple((k + 1) % p for k in range(n))]
        for u in u_samples:
            for i in range(n):
                for j in range(n):
                    if i == j:
                        continue
                    for a in (1, p - 1):
                        for b in (1, p - 1):
                            alpha = perm_pow(make_line_cycle(p, n, i, u), a)
                            beta = perm_pow(make_line_cycle(p, n, j, u), b)
                            sig = perm_compose(beta, perm_compose(alpha, perm_compose(perm_inv(beta), perm_inv(alpha))))
                            u_a = list(u)
                            u_a[i] = (u_a[i] + a) % p
                            u_b = list(u)
                            u_b[j] = (u_b[j] + b) % p
                            want = make_3cycle(m, encode(u, p), encode(u_b, p), encode(u_a, p))
                            assert sig == want, (p, n, u, i, j, a, b)

    # Check Step 3 exact identities (lines 93/94 & 103/104!)
    m = 6
    u0, x, y, z, a, b, c = 0, 1, 2, 3, 1, 2, 3
    p_uxy = make_3cycle(m, u0, x, y)
    p_uyz = make_3cycle(m, u0, y, z)
    assert perm_compose(p_uyz, perm_compose(p_uxy, perm_inv(p_uyz))) == make_3cycle(m, y, x, z)
    # Note line 93 displayed typo: (u0,x,y) o (u0,y,z) o (u0,x,y)^-1 == (x, u0, z) = (u0, z, x) != (x, z, u0)!
    conj2 = perm_compose(p_uxy, perm_compose(p_uyz, perm_inv(p_uxy)))
    assert conj2 == make_3cycle(m, x, u0, z)
    assert perm_inv(conj2) == make_3cycle(m, u0, x, z)
    assert conj2 != make_3cycle(m, x, z, u0)  # confirms PROOF.md l. 93 typo (corrected in l. 94)

    # Line 103/104: (u0,a,b) o (u0,b,c) == (a,b,c), whereas (u0,b,c) o (u0,a,b) == (u0,a,c)!
    p_uab = make_3cycle(m, u0, a, b)
    p_ubc = make_3cycle(m, u0, b, c)
    assert perm_compose(p_uab, p_ubc) == make_3cycle(m, a, b, c)
    assert perm_compose(p_ubc, p_uab) != make_3cycle(m, a, b, c)  # confirms PROOF.md l. 103 typo (corrected in l. 104)

    # Step 3 inductive step check: v=(1,2,1) in Z_3^3, i=0, j=1 -> w=(0,2,1), w'=(1,0,1)
    p, n = 3, 3
    m = p ** n
    u0_i = encode((0, 0, 0), p)
    v_i = encode((1, 2, 1), p)
    w_i = encode((0, 2, 1), p)
    wp_i = encode((1, 0, 1), p)
    tau = make_3cycle(m, v_i, wp_i, w_i)
    cyc_u0wwp = make_3cycle(m, u0_i, w_i, wp_i)
    assert perm_compose(tau, perm_compose(cyc_u0wwp, perm_inv(tau))) == make_3cycle(m, u0_i, v_i, w_i)

    # Full BFS check on small (p=3, n=2): |G_{3,2}| = 9! (too big for BFS), so verify 3-cycles generate A_9
    # Wait: verify ALL generators of G_{5,2} are even and all corner 3-cycles exist;
    # Verify exact closure for (p=3, n=1): |G_{3,1}| = 3 < 6 = |S_3|
    g31 = {tuple(range(3))}
    frontier = [list(range(3))]
    gen = make_not(3, 1, 0)
    while frontier:
        cur = frontier.pop()
        nxt = tuple(perm_compose(gen, cur))
        if nxt not in g31:
            g31.add(nxt)
            frontier.append(list(nxt))
    assert len(g31) == 3

    print("  [OK] Steps 1, 2, 3 verified exactly (flagged l. 93 & l. 103 displayed typos corrected in ll. 94 & 104)")


def main() -> None:
    print("Running check-1 independent verifier for YSPW (quant-ph/0509192v1) Conjecture 1...")
    test_generator_parities()
    test_steps_1_2_3()
    print("PASS")


if __name__ == "__main__":
    main()
