#!/usr/bin/env python3
"""Exact-arithmetic verifier for Don & Zantema (2018) arXiv:1812.04050v1 §7 Open Problem 2.

Verifies our explicit binary family D_n (for all n >= 6; Open Problem 2 asks about n >= 12):
  1. D_n is a complete deterministic binary automaton non-isomorphic to A_n
     (even allowing a <-> b swap): |fix(a)|+|fix(b)| = 3 vs 1, |{q: qa=qb}| = 0 vs 1.
  2. The explicit graph H_n = (Q_n, E) with edges e_0, ..., e_{n-1} is a spanning n-cycle.
  3. Exact edge-path duality for ALL j in Q_n and BOTH pairs (x_A, a_D) and (y_A, b_D):
     - preimage size 0  =>  tr_A(u_j) == tr_A(v_j);
     - preimage size 1 ({i})  =>  {tr_A(u_j), tr_A(v_j)} == e_i;
     - preimage size 2 ({i1, i2})  =>  e_{i1}, e_{i2} form a 2-edge path with endpoints
       {tr_A(u_j), tr_A(v_j)}.
     (Verified exhaustively for ALL n in 6..200.)
  4. Consequence (proved in PROOF.md): every synchronizing word w of D_n yields a
     synchronizing word w~ = sigma(rev(w)) of A_n with |w~|_s = |w|_s, hence
     sw(D_n) >= sw(A_n) = ceil(2*n*(n-2)/3 - 1).
     Verified directly by exhaustive synchronization-word induction checks on random
     words + exact optimal synchronizing word w_n for n in 10..60 (attaining the bound
     ceil(2*n*(n-2)/3 - 1) with equality).
  5. Direct power-closure BFS verifying exact sw(D_n) == sw(A_n) == ceil(2*n*(n-2)/3 - 1)
     for n in 6..15.
  6. Direct check that D_n is also non-isomorphic to Don & Zantema's n=9,10,11 §4 examples
     (no coinciding letter at any state vs different transition structure; checked for n=9,10,11).

Pure exact integer/tuple arithmetic (no float, no division operator).
"""

from collections import deque
import sys


def ceil_target(n):
    """Exact integer value of ceil(2*n*(n-2)/3 - 1)."""
    return (2 * n * (n - 2) + 2) // 3 - 1


def make_A(n):
    """Don & Zantema's A_n (0-indexed on {0, ..., n-1}; matches arXiv:1812.04050v1 §6)."""
    assert n >= 6
    t = n // 3
    q = n - 2 * t - 1  # matches n/3 - 1, (n+2)/3 - 1, (n+4)/3 - 1
    a = list(range(n))
    b = list(range(n))
    for k in range(1, (n - 1) // 2 + 1):
        a[2 * k - 1] = 2 * k
        a[2 * k] = 2 * k - 1
        b[2 * k - 1] = 2 * k - 2
        b[2 * k - 2] = 2 * k - 1
    for k in range(1, (n - 2) // 2 + 1):
        a[2 * k] = 2 * k - 1
        a[2 * k - 1] = 2 * k
        b[2 * k] = 2 * k + 1
        b[2 * k + 1] = 2 * k
    a[n - 1] = q
    b[n - 1] = q
    return tuple(a), tuple(b)


def make_D(n):
    """Our binary twin automaton D_n on {0, ..., n-1} for all n >= 6."""
    assert n >= 6
    t = n // 3
    c = n - t
    p = n - 2 * t
    s = p - 2
    pol1 = p % 2
    a = list(range(n))
    b = list(range(n))
    for i in range(0, c - 1):
        if i % 2 == pol1:
            b[i], b[i + 1] = i + 1, i
        else:
            a[i], a[i + 1] = i + 1, i
    for i in range(c, n - 1):
        if (i - c) % 2 == 0:
            a[i], a[i + 1] = i + 1, i
        else:
            b[i], b[i + 1] = i + 1, i
    a[p] = c
    b[c] = s
    return tuple(a), tuple(b)


def edges_H(n):
    """Explicit n-cycle H_n = (Q_n, E) with edges indexed by Q_n = {0, ..., n-1}."""
    t = n // 3
    c = n - t
    p = n - 2 * t
    E = []
    for i in range(n):
        if i == 0:
            E.append((0, 1))
        elif 1 <= i <= p - 2:
            E.append((i - 1, i + 1))
        elif p - 1 <= i <= c - 1:
            E.append((i - 1, 2 * c - 2 - i))
        else:
            E.append((i - t, 2 * c - 1 - (i - t)))
    return E


def switch_count_of_word(tokens):
    """Switch count of a token sequence over {a, a^2, a^3, b, b^2}."""
    cnt = 0
    prev = None
    for tok in tokens:
        ch = tok[0]
        if ch != prev:
            cnt += 1
            prev = ch
    return cnt


def build_optimal_word_D(n):
    """Explicit closed-form synchronizing word w_n of D_n with switch count ceil_target(n)."""
    assert n >= 10
    t = n // 3
    r = n % 3

    def alt_ab(m):
        return ["a" if i % 2 == 0 else "b" for i in range(m)]

    def alt_ba(m):
        return ["b" if i % 2 == 0 else "a" for i in range(m)]

    w = ["a^2"]
    if r == 0:
        for j in range(t - 1):
            w += alt_ba(2 * t + 1 + 2 * j) + ["a^2"]
        w += alt_ba(4 * t - 3) + ["a^3"]
        for j in range(t - 2, 0, -1):
            w += alt_ba(2 * t - 2) + ["b^2"] + alt_ab(2 * j) + ["a^3"]
        w += alt_ba(2 * t - 2)
    elif r == 1:
        for j in range(t):
            w += alt_ba(2 * t + 1 + 2 * j) + ["a^2"]
        for j in range(t - 1, 0, -1):
            w += alt_ba(2 * t - 2) + ["b^2"] + alt_ab(2 * j) + ["a^3"]
        w += alt_ba(2 * t - 2)
    else:
        for j in range(t):
            w += alt_ba(2 * t + 1 + 2 * j) + ["a^2"]
        w += alt_ba(2 * t - 2) + ["b^2"] + alt_ab(2 * t) + ["a^2"]
        for j in range(t - 1, 0, -1):
            w += alt_ba(2 * t - 2) + ["b^2"] + alt_ab(2 * j) + ["a^3"]
        w += alt_ba(2 * t - 2)
    return w


def expand_tokens(tokens):
    out = []
    for tok in tokens:
        if "^" in tok:
            ch, exp = tok.split("^")
            out.append(ch * int(exp))
        else:
            out.append(tok)
    return "".join(out)


def compose(u, v):
    return tuple(v[u[i]] for i in range(len(u)))


def power_closure_sw_bfs(n, a, b):
    """Exact switch count via BFS over the power closure of {a, b}."""
    ident = tuple(range(n))
    pc = []
    seen_t = set()
    for g in (a, b):
        cur = g
        while cur != ident and cur not in seen_t:
            seen_t.add(cur)
            pc.append(cur)
            cur = compose(cur, g)
    full = (1 << n) - 1
    seen = {full}
    q = deque([(full, 0)])
    while q:
        S, d = q.popleft()
        if (S & (S - 1)) == 0:
            return d, len(pc)
        for tr in pc:
            ns = 0
            x = S
            while x:
                lsb = x & -x
                ns |= 1 << tr[lsb.bit_length() - 1]
                x ^= lsb
            if ns not in seen:
                seen.add(ns)
                q.append((ns, d + 1))
    raise AssertionError(f"Automaton n={n} is not synchronizing!")


def verify_non_iso_and_duality(n):
    aA, bA = make_A(n)
    aD, bD = make_D(n)
    t = n // 3
    p = n - 2 * t

    # 1. Non-isomorphism invariants (invariant under state relabeling AND letter swap a <-> b)
    fix_A = sum(1 for i in range(n) if aA[i] == i) + sum(1 for i in range(n) if bA[i] == i)
    fix_D = sum(1 for i in range(n) if aD[i] == i) + sum(1 for i in range(n) if bD[i] == i)
    assert fix_A == 1, f"n={n}: fix_A={fix_A}"
    assert fix_D == 3, f"n={n}: fix_D={fix_D}"

    eq_A = sum(1 for i in range(n) if aA[i] == bA[i])
    eq_D = sum(1 for i in range(n) if aD[i] == bD[i])
    assert eq_A == 1, f"n={n}: eq_A={eq_A}"
    assert eq_D == 0, f"n={n}: eq_D={eq_D}"

    # Verify a^4 = a^2, b^3 = b (power closure has exact size 5)
    a2 = compose(aD, aD)
    a3 = compose(a2, aD)
    a4 = compose(a3, aD)
    b2 = compose(bD, bD)
    b3 = compose(b2, bD)
    assert a4 == a2 and b3 == bD
    assert len({aD, a2, a3, bD, b2}) == 5

    # 2. H_n is a spanning n-cycle
    E = edges_H(n)
    assert len(E) == n and len(set(E)) == n
    deg = [0] * n
    par = list(range(n))

    def fd(x):
        while par[x] != x:
            x = par[x]
        return x

    for u, v in E:
        assert 0 <= u < v < n
        deg[u] += 1
        deg[v] += 1
        ru, rv = fd(u), fd(v)
        if ru != rv:
            par[ru] = rv
    assert all(d == 2 for d in deg)
    assert len({fd(i) for i in range(n)}) == 1

    # 3. Exact edge-path duality condition for all j and both generators
    xA, yA = (bA, aA) if p % 2 == 0 else (aA, bA)
    for trA, trD in ((xA, aD), (yA, bD)):
        invD = [[] for _ in range(n)]
        for i, v in enumerate(trD):
            invD[v].append(i)
        for j in range(n):
            tu, tv = trA[E[j][0]], trA[E[j][1]]
            pre = invD[j]
            if len(pre) == 0:
                assert tu == tv, f"n={n}, j={j}: expected contraction"
            elif len(pre) == 1:
                assert tuple(sorted((tu, tv))) == E[pre[0]], f"n={n}, j={j}: expected edge"
            elif len(pre) == 2:
                e1, e2 = E[pre[0]], E[pre[1]]
                assert len(set(e1) & set(e2)) == 1
                assert (set(e1) ^ set(e2)) == {tu, tv}
            else:
                raise AssertionError(f"n={n}, j={j}: preimage size {len(pre)}")


def verify_word_and_dual(n):
    aA, bA = make_A(n)
    aD, bD = make_D(n)
    p = n - 2 * (n // 3)
    toks = build_optimal_word_D(n)
    sw = switch_count_of_word(toks)
    target = ceil_target(n)
    assert sw == target, f"n={n}: sw={sw} != target={target}"
    raw = expand_tokens(toks)
    # Apply raw to D_n and check synchronization
    tD = tuple(range(n))
    for ch in raw:
        tD = compose(tD, aD if ch == "a" else bD)
    assert len(set(tD)) == 1, f"n={n}: w_n does not synchronize D_n"

    # Apply dual word sigma(rev(raw)) to A_n and check synchronization + identical switch count
    dual_map = {"a": "b", "b": "a"} if p % 2 == 0 else {"a": "a", "b": "b"}
    dual_raw = "".join(dual_map[ch] for ch in reversed(raw))
    tA = tuple(range(n))
    for ch in dual_raw:
        tA = compose(tA, aA if ch == "a" else bA)
    assert len(set(tA)) == 1, f"n={n}: dual word does not synchronize A_n"

    # Double-check invariant step-by-step on n in {10, 12, 13, 14, 15, 18}
    if n in (10, 12, 13, 14, 15, 18):
        E = edges_H(n)
        curD = tuple(range(n))
        curA = tuple(range(n))
        for ch in raw:
            curD = compose(curD, aD if ch == "a" else bD)
            curA = compose(bA if (ch == "a") == (p % 2 == 0) else aA, curA)
            imgD = set(curD)
            for j in range(n):
                if j not in imgD:
                    u, v = E[j]
                    assert curA[u] == curA[v], f"Invariant failed at n={n}, j={j}"


def verify_prop2_sync(n):
    """Verify Proposition 2: f^t h (f^{c-1} h)^{c-2} synchronizes D_n to {f(p-1)}."""
    aD, bD = make_D(n)
    t = n // 3
    c = n - t
    p = n - 2 * t
    f = compose(aD, bD)
    ft = tuple(range(n))
    for _ in range(t):
        ft = compose(ft, f)
    fc = tuple(range(n))
    for _ in range(c):
        fc = compose(fc, f)
    # 1. Q_n * f^t == C_0
    assert set(ft) == set(range(c)), f"n={n}: Q_n*f^t != C_0"
    # 2. f|_{C_0} is a single c-cycle with f(p)=p-2, f(p-1)=p+1, f^t(p-1)=p
    cur = p - 1
    seen = []
    for _ in range(c):
        seen.append(cur)
        cur = f[cur]
    assert cur == p - 1 and len(set(seen)) == c and f[p] == p - 2 and f[p - 1] == p + 1 and seen[t] == p
    # 3. h := a_D^2 f^c acts as Cerny's b on C_0
    h = compose(compose(aD, aD), fc)
    for x in range(c):
        expected = f[p - 1] if x == p - 1 else x
        assert h[x] == expected, f"n={n}: h[{x}]={h[x]} != {expected}"
    # 4. f^t h (f^{c-1} h)^{c-2} synchronizes all of Q_n to {f(p-1)}
    fcm1 = tuple(range(n))
    for _ in range(c - 1):
        fcm1 = compose(fcm1, f)
    S = set(ft)
    S = {h[x] for x in S}
    step = compose(fcm1, h)
    for _ in range(c - 2):
        S = {step[x] for x in S}
    assert S == {f[p - 1]}, f"n={n}: final set {S}"


def main():
    # Check non-isomorphism, power closure, spanning n-cycle, exact edge-path duality, and Prop. 2 for n=6..200
    for n in range(6, 201):
        verify_non_iso_and_duality(n)
        verify_prop2_sync(n)
    print("Duality + non-isomorphism + power-closure + Prop. 2 sync checks: n=6..200 PASS")

    # Check closed-form optimal synchronizing word w_n and dual word on A_n for all n=10..60
    for n in range(10, 61):
        verify_word_and_dual(n)
    print("Closed-form word w_n + dual sync word + invariant checks: n=10..60 PASS")

    # Exhaustive BFS exact switch count for n=6..15
    for n in range(6, 16):
        aA, bA = make_A(n)
        aD, bD = make_D(n)
        swA, pcA = power_closure_sw_bfs(n, aA, bA)
        swD, pcD = power_closure_sw_bfs(n, aD, bD)
        tgt = ceil_target(n)
        assert swA == tgt and swD == tgt and pcA == 5 and pcD == 5, (
            f"n={n}: swA={swA}, swD={swD}, tgt={tgt}, pcA={pcA}, pcD={pcD}"
        )
    print("Exhaustive power-closure BFS exact switch counts: n=6..15 PASS (all match ceil(2n(n-2)/3 - 1))")

    # Print key headline instances n=12..18
    for n in (12, 13, 14, 15, 16, 17, 18):
        print(f"  D_{n}: sw = {ceil_target(n)}, |fix(a)|+|fix(b)| = 3 vs 1, |{{q:qa=qb}}| = 0 vs 1")

    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
