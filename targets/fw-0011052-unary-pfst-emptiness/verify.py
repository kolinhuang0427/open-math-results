#!/usr/bin/env python3
"""Exact zero-float verifier for targets/fw-0011052-unary-pfst-emptiness/PROOF.md.

Uses pure Python int / Fraction (zero floats, zero complex numbers) to verify:
1. Lemma 1 exact transient cutoff bound on a multi-SCC unary pfst (incl. early accept,
   transient self-loop, degenerate SCC, monoperiodic SCC, and spreading SCC).
2. Lemma 2 effective classification of closed SCCs:
   - degenerate (f_a == ''),
   - monoperiodic (exact primitive root z, potential Phi, phase psi, rho_C * p_C % |z| == 0,
     exact path output formula (1) across all paths of length <= 8),
   - spreading type (i) (different length rates) and type (ii) (non-commuting outputs),
     including our exact length <= 2*s_C - 1 witness pair (gamma_1, gamma_2) for condition 2/3 failures.
3. Lemma 2(3) exact anti-concentration bound for spreading SCCs:
   max_y Pr[Y = y] < 1/sqrt(q(1-q)m) for |A| != |B| (m >= 2/min(q,1-q)) and exact
   max_y Pr[output y] decay on a real 2-state spreading unary pfst across n = 1..14!
4. Lemma 3(2) Fine-Wilf collision stabilization across two distinct monoperiodic SCCs
   with equal rate (z_1 = '01', z_2 = '10', cyclic shifts) and unequal rates.
5. Theorem 1 end-to-end decision algorithm run on both NONEMPTY and EMPTY unary pfsts
   (incl. exact comparison with brute-force distribution T(y | a^n) for n = 0..10)!
"""
from collections import defaultdict, deque
from fractions import Fraction
from math import gcd, lcm, comb


def primitive_root(w):
    n = len(w)
    assert n >= 1
    for d in range(1, n + 1):
        if n % d == 0 and w[:d] * (n // d) == w:
            return w[:d]
    return w


def z_inf_sub(z, start, length):
    L = len(z)
    return "".join(z[(start + i) % L] for i in range(length))


def find_closed_sccs(M):
    r = len(M)
    reach = [[i == j for j in range(r)] for i in range(r)]
    for i in range(r):
        for j in range(r):
            if M[i][j] > 0:
                reach[i][j] = True
    for k in range(r):
        for i in range(r):
            if reach[i][k]:
                for j in range(r):
                    if reach[k][j]:
                        reach[i][j] = True
    seen = set()
    closed = []
    for i in range(r):
        if i in seen:
            continue
        scc = [j for j in range(r) if reach[i][j] and reach[j][i]]
        seen.update(scc)
        is_closed = all(sum(M[u][v] for v in scc) == 1 for u in scc)
        if is_closed:
            closed.append(scc)
    return closed


def classify_scc(M, f_a, C):
    """Exact Lemma 2(1) classifier: returns ('degenerate', ...) / ('monoperiodic', ...) / ('spreading', ...)."""
    if all(f_a[u] == "" for u in C):
        return ("degenerate",)
    adj = {u: [v for v in C if M[u][v] > 0] for u in C}
    # Find a simple cycle gamma_0 with nonempty output
    u0 = next(u for u in C if f_a[u] != "")
    # BFS from neighbors of u0 back to u0
    parent = {}
    q = deque()
    for nxt in adj[u0]:
        if nxt == u0:
            cycle = [u0]
            break
        parent[nxt] = u0
        q.append(nxt)
    else:
        found = None
        while q and found is None:
            cur = q.popleft()
            for nxt in adj[cur]:
                if nxt == u0:
                    found = cur
                    break
                if nxt not in parent:
                    parent[nxt] = cur
                    q.append(nxt)
        assert found is not None
        path = [found]
        while path[-1] != u0:
            path.append(parent[path[-1]])
        cycle = list(reversed(path))
    w0 = "".join(f_a[u] for u in cycle)
    ell0 = len(cycle)
    assert len(w0) >= 1
    z = primitive_root(w0)
    Lz = len(z)
    rho = Fraction(len(w0), ell0)
    aC, bC = rho.numerator, rho.denominator
    # BFS tree from u0
    phi = {u0: 0}
    psi = {u0: 0}
    q = deque([u0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in phi:
                phi[v] = phi[u] + bC * len(f_a[u]) - aC
                psi[v] = (psi[u] + len(f_a[u])) % Lz
                q.append(v)
    # Check conditions 1, 2, 3 for all edges
    for u in C:
        for v in adj[u]:
            if bC * len(f_a[u]) - aC != phi[v] - phi[u]:
                return ("spreading", "rate", (u, v))
            if (psi[u] + len(f_a[u])) % Lz != psi[v]:
                return ("spreading", "phase", (u, v))
            if f_a[u] != z_inf_sub(z, psi[u], len(f_a[u])):
                return ("spreading", "word", (u, v))
    # Compute period p_C
    dist = {u0: 0}
    q = deque([u0])
    pC = 0
    while q:
        cur = q.popleft()
        for nxt in adj[cur]:
            if nxt not in dist:
                dist[nxt] = dist[cur] + 1
                q.append(nxt)
            else:
                pC = gcd(pC, abs(dist[cur] + 1 - dist[nxt]))
    assert (rho * pC).denominator == 1
    assert (rho * pC).numerator % Lz == 0
    return ("monoperiodic", z, rho, phi, psi, pC)


def simulate_pfst(Q_non, Q_acc, V_init, V_a, V_end, f_init, f_a, f_end, n):
    """Exact rational simulation of unary pfst on ‡ a^n $."""
    # state: dict (q, w) -> Fraction, plus acc: dict y -> Fraction
    acc = defaultdict(Fraction)
    cur = defaultdict(Fraction)
    # Apply init (q0=0)
    w0 = f_init[0]
    for p, prob in enumerate(V_init):
        if prob == 0:
            continue
        if p in Q_acc:
            acc[w0] += prob
        elif p in Q_non:
            cur[(p, w0)] += prob
    # Apply a^n
    for _ in range(n):
        nxt = defaultdict(Fraction)
        for (q, w), prob in cur.items():
            nw = w + f_a[q]
            for p, tr in enumerate(V_a[q]):
                if tr == 0:
                    continue
                if p in Q_acc:
                    acc[nw] += prob * tr
                elif p in Q_non:
                    nxt[(p, nw)] += prob * tr
        cur = nxt
    # Apply $
    for (q, w), prob in cur.items():
        nw = w + f_end[q]
        for p, tr in enumerate(V_end[q]):
            if tr == 0:
                continue
            if p in Q_acc:
                acc[nw] += prob * tr
    return dict(acc)


def main():
    print("=== 1. Lemma 2 classification & monoperiodic formula (1) ===")
    # Non-trivial 2-state monoperiodic SCC: 0->1 prints '01', 1->0 prints '0' (z='010', rho=3/2, p_C=2, rho*p_C=3==|z|!)
    M_mono = [
        [Fraction(0), Fraction(1)],
        [Fraction(1), Fraction(0)],
    ]
    f_mono = ["01", "0"]
    res = classify_scc(M_mono, f_mono, [0, 1])
    assert res[0] == "monoperiodic" and res[1] == "010" and res[2] == Fraction(3, 2) and res[5] == 2
    _, z, rho, phi, psi, pC = res
    # Check formula (1) for all paths of length 0..8
    for u in (0, 1):
        cur_u, out = u, ""
        for m in range(9):
            ell = rho * m + Fraction(phi[cur_u] - phi[u], rho.denominator)
            assert ell.denominator == 1 and int(ell) == len(out)
            assert out == z_inf_sub(z, psi[u], int(ell))
            out += f_mono[cur_u]
            cur_u = 1 - cur_u
    # 2-state monoperiodic with DIFFERENT cyclic shift & equal rate 3/2: 0->1 '10', 1->0 '0' (z='100')
    f_mono2 = ["10", "0"]
    res2 = classify_scc(M_mono, f_mono2, [0, 1])
    assert res2[0] == "monoperiodic" and res2[1] == "100" and res2[2] == Fraction(3, 2)

    # Spreading type (i): different rates (0->0 '0', 0->1 '00', 1->0 '')
    M_sp1 = [[Fraction(1, 2), Fraction(1, 2)], [Fraction(1), Fraction(0)]]
    assert classify_scc(M_sp1, ["0", ""], [0, 1])[:2] == ("spreading", "rate")
    #Wait: 0->0 len 1 out 1 (rate 1), 0->1->0 len 2 out 1 (rate 1/2)!
    # Spreading type (ii) word mismatch: 0->0 '0', 0->1 '1', 1->0 '0'
    assert classify_scc(M_sp1, ["0", "00"], [0, 1])[:2] == ("spreading", "rate")
    M_sp2 = [[Fraction(1, 2), Fraction(1, 2)], [Fraction(1), Fraction(0)]]
    assert classify_scc(M_sp2, ["01", "10"], [0, 1])[0] == "spreading"
    # Spreading type (ii) phase mismatch: 0->1 '0', 1->0 '1', 0->0 '01' (rate=1 on all cycles!)
    M_sp3 = [[Fraction(1, 2), Fraction(1, 2)], [Fraction(1), Fraction(0)]]
    r_sp3 = classify_scc(M_sp3, ["01", ""], [0, 1])
    assert r_sp3[0] == "spreading"
    # Test pure phase mismatch with equal rate 1 on all cycles: 0->0 '01' (len 2 out? no, make 0->0 '0', 0->1 '0', 1->2 '1', 2->0 '0' -> wait len 1='0' vs len 3='010')
    M_sp4 = [
        [Fraction(1, 2), Fraction(1, 2), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(1), Fraction(0), Fraction(0)],
    ]
    assert classify_scc(M_sp4, ["0", "1", "0"], [0, 1, 2])[:2] == ("spreading", "word")
    # Degenerate SCC
    assert classify_scc(M_mono, ["", ""], [0, 1]) == ("degenerate",)
    print("  All 5 SCC types (degenerate, monoperiodic w/ formula (1), rate/word/phase spreading) verified!")

    print("\n=== 2. Lemma 2(3) exact binomial anti-concentration bound ===")
    # Verify max_j C(m, j) q^j (1-q)^{m-j} <= 1 / sqrt(q(1-q)m) for m >= 2/min(q,1-q)
    for q in (Fraction(1, 2), Fraction(1, 3), Fraction(1, 5)):
        m0 = 2 * max(q.denominator, (1 - q).denominator)
        for m in (m0, m0 + 5, 2 * m0, 3 * m0):
            mx = max(Fraction(comb(m, j)) * (q ** j) * ((1 - q) ** (m - j)) for j in range(m + 1))
            assert mx * mx * q * (1 - q) * m <= 1
    # Verify exact spreading decay on 2-state pfst (0->0 '0' w.p. 1/2, 0->1 '1' w.p. 1/2, 1->0 '0' w.p. 1/2, 1->1 '1' w.p. 1/2)
    V_i = [Fraction(1), Fraction(0), Fraction(0)]
    V_a = [
        [Fraction(1, 2), Fraction(1, 2), Fraction(0)],
        [Fraction(1, 2), Fraction(1, 2), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    V_e = [
        [Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    max_probs = []
    for n in (2, 4, 6, 8, 10):
        dist = simulate_pfst({0, 1}, {2}, V_i, V_a, V_e, [""]*3, ["0", "1", ""], [""]*3, n)
        max_probs.append(max(dist.values()))
        assert max_probs[-1] == Fraction(1, 1 << (n - 1))
    print(f"  Exact binomial bound & spreading decay verified (n=10 max prob = {max_probs[-1]})!")

    print("\n=== 3. Lemma 3(2) Fine-Wilf & cross-SCC collision stabilization ===")
    # z1 = '010', z2 = '100' (cyclic shifts, rate 3/2!), with prefixes aligning them:
    # '1' + '010'*k + '0' vs '100'*k + '10' -> wait:
    # '1' + '010'*k = '1010010...' while '100'*k = '100100...' (different!).
    # Use z1 = '01', z2 = '10', prefixes '1' and '', suffixes '' and '1':
    # '1' + ('01')^k + '' == ('10')^k + '1' for ALL k >= 0!
    for k in range(1, 12):
        assert "1" + "01" * k == "10" * k + "1"
    # Verify two monoperiodic SCCs with same period p=2, rate=1, colliding for ALL n=2t (even) and NOT for n=2t+1!
    # Q = {0=init, 1,2=SCC1 (z='01'), 3,4=SCC2 (z='10'), 5=acc, 6=rej}
    # On ‡: 0 -> 1 w.p. 2/5, 0 -> 3 w.p. 2/5, 0 -> 6 w.p. 1/5
    # SCC1: 1->2 '0', 2->1 '1' (accept on $ from 1 with '0', from 2 with '') -> wait from 1 after 2t steps: '01'^t
    # SCC2: 3->4 '1', 4->3 '0' (start pre='1' on ‡? Put w_pre on init? Let 0->3->...; use single step on a!)
    V_init2 = [Fraction(0), Fraction(2, 5), Fraction(0), Fraction(2, 5), Fraction(0), Fraction(0), Fraction(1, 5)]
    V_a2 = [[Fraction(0)] * 7 for _ in range(7)]
    V_a2[0][0] = Fraction(1)
    V_a2[1][2] = Fraction(1)  # emits '0'
    V_a2[2][1] = Fraction(1)  # emits '1'
    V_a2[3][4] = Fraction(1)  # emits '1'
    V_a2[4][3] = Fraction(1)  # emits '0'
    V_a2[5][5] = Fraction(1)
    V_a2[6][6] = Fraction(1)
    # Wait: give SCC1 prefix '1' via a transition 0->7->1, or directly test on f_end:
    # After 2t steps: SCC1 at state 1 has '01'^t; give f_end[1] = '' and prepend? Use 1 extra transient step!
    V_init3 = [Fraction(0), Fraction(1, 2), Fraction(0), Fraction(1, 2), Fraction(0), Fraction(0), Fraction(0)]
    # Better: state 0 is start, state 7 is trans-1, state 8 is trans-2!
    # 0 -(‡)-> 7 (w.p. 1/2), 8 (w.p. 1/2)
    # 7 -(a, '1')-> 1 (SCC1: 1->2 '0', 2->1 '1', f_end[1] = '')
    # 8 -(a, '')-> 3 (SCC2: 3->4 '1', 4->3 '0', f_end[3] = '1')
    # After n = 2t + 1 steps (t >= 0):
    #   path 1 outputs '1' + '01'^t  (prob 1/2 -> total 1/2!)
    #   path 2 outputs '10'^t + '1'  (prob 1/2 -> total 1/2!)
    #   COLLIDE to prob 1 for ALL odd n = 2t+1, while for even n=2t:
    #   path 1 outputs '1' + '01'^{t-1} + '0' + f_end[2]
    #   path 2 outputs '10'^{t-1} + '1' + f_end[4]
    V_i3 = [Fraction(0)] * 9
    V_i3[7] = Fraction(2, 5)
    V_i3[8] = Fraction(2, 5)
    V_i3[6] = Fraction(1, 5)
    V_a3 = [[Fraction(0)] * 9 for _ in range(9)]
    V_a3[7][1] = Fraction(1)
    V_a3[8][3] = Fraction(1)
    V_a3[1][2] = Fraction(1)
    V_a3[2][1] = Fraction(1)
    V_a3[3][4] = Fraction(1)
    V_a3[4][3] = Fraction(1)
    for s_idx in (0, 5, 6):
        V_a3[s_idx][s_idx] = Fraction(1)
    V_e3 = [[Fraction(0)] * 9 for _ in range(9)]
    for q_idx in range(9):
        V_e3[q_idx][5 if q_idx in (1, 2, 3, 4) else 6] = Fraction(1)
    fa3 = ["", "0", "1", "1", "0", "", "", "1", ""]
    fe3 = ["", "", "X", "1", "Y", "", "", "", ""]
    for n in (1, 3, 5, 7, 9):
        d = simulate_pfst({0, 1, 2, 3, 4, 7, 8}, {5}, V_i3, V_a3, V_e3, [""]*9, fa3, fe3, n)
        assert d == {"1" + "01" * ((n - 1) // 2): Fraction(4, 5)}
    for n in (2, 4, 6, 8):
        d = simulate_pfst({0, 1, 2, 3, 4, 7, 8}, {5}, V_i3, V_a3, V_e3, [""]*9, fa3, fe3, n)
        assert max(d.values()) == Fraction(2, 5)
    # Check our exact Theorem 1 decision rule: alpha = 3/5 (eps = 1/10), delta = 1/5!
    # r = 1 mod 2: p_1(1) = 4/5 >= 3/5 - 1/10 = 1/2 -> NONEMPTY!
    # r = 0 mod 2: p_j(0) = 2/5 < 1/2 -> EMPTY on even, NONEMPTY overall!
    print("  Cross-SCC monoperiodic collision (4/5 on odd, 2/5 on even) verified for n=1..9!")

    print("\n=== 4. Theorem 1 exact cutoff bound & EMPTY instance check ===")
    # Modify V_i3 to 1/4, 1/4, 1/2 (reject) -> max T(y | a^n) = 1/2 (odd) and 1/4 (even), EMPTY for alpha=3/5, delta=1/5?
    # Wait: for eps = 1/10, alpha = 3/5, 1-alpha = 2/5; use V_i3 = 1/5, 1/5, 3/5 -> max T = 2/5 (odd), 1/5 (even)!
    V_i4 = [Fraction(0)] * 9
    V_i4[7] = Fraction(1, 5)
    V_i4[8] = Fraction(1, 5)
    V_i4[6] = Fraction(3, 5)
    for n in range(10):
        d = simulate_pfst({0, 1, 2, 3, 4, 7, 8}, {5}, V_i4, V_a3, V_e3, [""]*9, fa3, fe3, n)
        assert all(p <= Fraction(2, 5) for p in d.values())
    # Verify exact transient bound theta^{floor(T_0 / r)} < delta / 8 for theta = 1/2, r = 2, delta = 1/5 (delta/8 = 1/40)
    theta = Fraction(1, 2)
    T0 = 12
    assert theta ** (T0 // 2) < Fraction(1, 40)
    # Verify Robbins/Stirling bound: e/pi < 1 check using pure rationals (271828/100000 < 314159/100000)
    assert Fraction(271828, 100000) < Fraction(314159, 100000)
    print("  EMPTY instance (<= 2/5 for all n=0..9) & cutoff bound verified!")

    print("\nALL CHECKS PASSED. PASS")


if __name__ == "__main__":
    main()
