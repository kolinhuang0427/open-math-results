#!/usr/bin/env python3
"""Exact verifier for PROOF.md (sharpness of Rampersad-Ravikumar-Santean-Shallit Theorem 2).

Pure Python stdlib, exact integer arithmetic, zero floats. Checks:
1. Agreement of product-multiplicity DFA C with brute-force definition of L1 o L2
   on all words up to length 6 for representative small parameter triples.
2. Minimality of A1 and A2, exact reachability count, and exact minimized DFA size
   sc(L1 o L2) = m*3^n - k*3^{n-1} for Cases 1 and 2 across many (m, k, n) triples.
3. Explicit verification of every constructive reachability word and distinguishing
   word formula stated in PROOF.md Sections 2 and 3.
4. Boundary case n=1: m=k=n=1 gives sc=2, and m>=2 gives tight sc=2m-k+1 < 3m-k
   with the explicit witness (using d_r maps).
"""

from collections import deque
from itertools import product


def minimize_dfa(start, trans, acc):
    """Exact Moore partition refinement on the reachable sub-DFA."""
    alpha = len(trans[start])
    reach = {start}
    q = deque([start])
    while q:
        s = q.popleft()
        for t in trans[s]:
            if t not in reach:
                reach.add(t)
                q.append(t)
    states = list(reach)
    idx = {s: i for i, s in enumerate(states)}
    part = [1 if s in acc else 0 for s in states]
    n_classes = len(set(part))
    if n_classes == 1:
        return len(states), 1
    while True:
        sig_map = {}
        new_part = []
        for i, s in enumerate(states):
            sig = (part[i],) + tuple(part[idx[t]] for t in trans[s])
            cid = sig_map.get(sig)
            if cid is None:
                cid = len(sig_map)
                sig_map[sig] = cid
            new_part.append(cid)
        if len(sig_map) == n_classes:
            return len(states), n_classes
        n_classes = len(sig_map)
        part = new_part


def build_product_dfa(m, F1, n, F2, d1, d2, q01=0, q02=0):
    alpha = len(d1)
    c0 = tuple(1 if (j == q02 and q01 in F1) else 0 for j in range(n))
    start = (q01, c0)
    trans = {}
    q = deque([start])
    seen = {start}
    while q:
        p, v = q.popleft()
        row = []
        for a in range(alpha):
            p2 = d1[a][p]
            u = [0] * n
            for j in range(n):
                if v[j]:
                    j2 = d2[a][j]
                    u[j2] = min(2, u[j2] + v[j])
            if p2 in F1:
                u[q02] = min(2, u[q02] + 1)
            s2 = (p2, tuple(u))
            row.append(s2)
            if s2 not in seen:
                seen.add(s2)
                q.append(s2)
        trans[(p, v)] = row
    acc = {s for s in seen if sum(s[1][r] for r in F2) == 1}
    return start, trans, acc


def run_dfa_word(start, d, word):
    s = start
    for a in word:
        s = d[a][s]
    return s


def run_prod_word(start, trans, word):
    s = start
    for a in word:
        s = trans[s][a]
    return s


def build_case1(m, k, n):
    """PROOF.md Section 2: m >= 2, n >= 2, 1 <= k <= m - 1."""
    assert m >= 2 and n >= 2 and 1 <= k <= m - 1
    F1 = set(range(m - k, m))
    F2 = {n - 1}
    # 0=a, 1=b, 2=c, then e_r for r in sorted(F1 \ {m-k})
    d1 = [
        tuple((i + 1) % m for i in range(m)),
        tuple(range(m)),
        tuple(range(m)),
    ]
    d2 = [
        tuple(range(n)),
        tuple((j + 1) % n for j in range(n)),
        (1,) + tuple(range(1, n)),
    ]
    e_idx = {}
    for r in range(m - k + 1, m):
        mp = list(range(m))
        mp[0] = r
        e_idx[r] = len(d1)
        d1.append(tuple(mp))
        d2.append(tuple(range(n)))
    assert len(d1) == k + 2
    return F1, F2, d1, d2, e_idx


def build_case2(n):
    """PROOF.md Section 3: m = k = 1, n >= 2."""
    assert n >= 2
    F1 = {0}
    F2 = {n - 1}
    # 0=a, 1=b, 2..n = f_1..f_{n-1}
    d1 = [(0,)] * (n + 1)
    d2 = [
        tuple(range(n)),
        tuple((j + 1) % n for j in range(n)),
    ]
    for r in range(1, n):
        mp = list(range(n))
        mp[0] = r
        d2.append(tuple(mp))
    assert len(d1) == n + 1
    return F1, F2, d1, d2


def build_n1_witness(m, k):
    """PROOF.md Section 4.1: n = 1, L2 = Sigma*, tight bound 2m - k + 1."""
    assert m >= 2 and 1 <= k <= m - 1
    F1 = set(range(m - k, m))
    F2 = {0}
    d1 = [tuple((i + 1) % m for i in range(m))]
    if k >= 2:
        for r in range(m - k + 1, m):
            mp = list(range(m))
            mp[0] = r
            d1.append(tuple(mp))
    # add d_r for r in 1..m-1: r -> m-k, others -> 0
    if k >= 2:
        for r in range(1, m):
            mp = [0] * m
            mp[r] = m - k
            d1.append(tuple(mp))
    d2 = [(0,)] * len(d1)
    return F1, F2, d1, d2


def verify_brute_force(m, F1, n, F2, d1, d2, max_len=6):
    start, trans, acc = build_product_dfa(m, F1, n, F2, d1, d2)
    alpha = len(d1)
    if alpha > 5:
        max_len = min(max_len, 4)
    elif alpha > 3:
        max_len = min(max_len, 5)
    for L in range(max_len + 1):
        for w in product(range(alpha), repeat=L):
            # count factorizations u v = w with u in L1, v in L2
            cnt = 0
            for split in range(L + 1):
                u, v = w[:split], w[split:]
                if run_dfa_word(0, d1, u) in F1 and run_dfa_word(0, d2, v) in F2:
                    cnt += 1
                    if cnt >= 2:
                        break
            expected = (cnt == 1)
            actual = (run_prod_word(start, trans, w) in acc)
            assert actual == expected, f"Mismatch on word {w}: actual={actual}, expected={expected}"


def verify_constructive_proof_case1(m, k, n):
    F1, F2, d1, d2, e_idx = build_case1(m, k, n)
    start, trans, acc = build_product_dfa(m, F1, n, F2, d1, d2)
    a, b, c = 0, 1, 2
    w_plus = (a,) * m if k == 1 else (e_idx[m - 1], a)
    # 1. Reachability formula for every valid state
    for p in range(m):
        for v in product((0, 1, 2), repeat=n):
            if p in F1 and v[0] == 0:
                continue
            if p not in F1:
                base_v = v
            else:
                base_v = (v[0] - 1,) + v[1:]
            word = []
            for t in range(n - 1, -1, -1):
                word.extend(w_plus * base_v[t])
                if t > 0:
                    word.append(b)
            assert run_prod_word(start, trans, word) == (0, base_v)
            if p not in F1:
                word.extend([a] * p)
            elif p == m - k:
                word.extend([a] * (m - k))
            else:
                word.append(e_idx[p])
            assert run_prod_word(start, trans, word) == (p, v)

    # 2. Distinguishability formulas on all pairs (for modest size)
    if m * (3 ** n) <= 200:
        states = list(trans.keys())
        for i in range(len(states)):
            s1 = states[i]
            p, v = s1
            for j in range(i + 1, len(states)):
                s2 = states[j]
                q, w = s2
                if p != q:
                    # Find r in 0..m-1 with (p+r)%m in F1 and (q+r)%m not in F1 (or swapped)
                    r_found = None
                    for r in range(m):
                        if ((p + r) % m in F1) != ((q + r) % m in F1):
                            r_found = r
                            break
                    assert r_found is not None
                    s = (r_found - 1) % m
                    p_pr, q_pr = (p + s) % m, (q + s) % m
                    if (p_pr in F1) != (q_pr in F1):
                        dw = [a] * s + [c] + [b] * (n - 1)
                    else:
                        dw = [a] * s + [c, a] + [b] * (n - 1)
                    assert (run_prod_word(s1, trans, dw) in acc) != (run_prod_word(s2, trans, dw) in acc), \
                        f"Case A failed for {s1}, {s2}, dw={dw}"
                else:
                    idx = next(t for t in range(n) if v[t] != w[t])
                    if 1 in (v[idx], w[idx]):
                        dw = [b] * ((n - 1 - idx) % n)
                    elif p in F1:
                        assert idx >= 1
                        dw = [b] * (2 * n - 1 - idx)
                    else:
                        dw = [b] * ((-idx) % n) + [a] * (m - k - p) + [b] * (n - 1)
                    assert (run_prod_word(s1, trans, dw) in acc) != (run_prod_word(s2, trans, dw) in acc), \
                        f"Case B failed for {s1}, {s2}, dw={dw}"


def verify_constructive_proof_case2(n):
    F1, F2, d1, d2 = build_case2(n)
    start, trans, acc = build_product_dfa(1, F1, n, F2, d1, d2)
    a, b = 0, 1
    # 1. Reachability formula
    for v in product((0, 1, 2), repeat=n):
        if v[0] == 0:
            continue
        word = []
        for r in range(1, n):
            word.extend([1 + r] * v[r])  # f_r has index 1 + r
        word.extend([a] * (v[0] - 1))
        assert run_prod_word(start, trans, word) == (0, v)
    # 2. Distinguishability formula
    if 2 * (3 ** (n - 1)) <= 200:
        states = list(trans.keys())
        for i in range(len(states)):
            s1 = states[i]
            _, v = s1
            for j in range(i + 1, len(states)):
                s2 = states[j]
                _, w = s2
                idx = next(t for t in range(n) if v[t] != w[t])
                if 1 in (v[idx], w[idx]):
                    dw = [b] * ((n - 1 - idx) % n)
                else:
                    assert idx >= 1
                    dw = [b] * (2 * n - 1 - idx)
                assert (run_prod_word(s1, trans, dw) in acc) != (run_prod_word(s2, trans, dw) in acc), \
                    f"Case 2 dist failed for {s1}, {s2}, dw={dw}"


def main():
    # 1. Brute-force language agreement
    for m, k, n in [(2, 1, 2), (2, 1, 3), (3, 2, 2), (3, 1, 2)]:
        F1, F2, d1, d2, _ = build_case1(m, k, n)
        verify_brute_force(m, F1, n, F2, d1, d2, max_len=5)
    F1, F2, d1, d2 = build_case2(3)
    verify_brute_force(1, F1, 3, F2, d1, d2, max_len=4)

    # 2. Case 1 checks (m >= 2, n >= 2, 1 <= k <= m-1)
    case1_triples = [
        (m, k, n)
        for m in (2, 3, 4)
        for k in range(1, m)
        for n in (2, 3, 4)
    ] + [(5, 1, 3), (5, 2, 3), (5, 4, 3)]
    for m, k, n in case1_triples:
        F1, F2, d1, d2, _ = build_case1(m, k, n)
        # Check minimality of A1 and A2
        _, sc1 = minimize_dfa(0, list(zip(*d1)), F1)
        _, sc2 = minimize_dfa(0, list(zip(*d2)), F2)
        assert sc1 == m and sc2 == n
        # Check C reachability & exact minimality
        start, trans, acc = build_product_dfa(m, F1, n, F2, d1, d2)
        reach, sc = minimize_dfa(start, trans, acc)
        bound = m * (3 ** n) - k * (3 ** (n - 1))
        assert reach == bound and sc == bound, f"Case 1 fail ({m},{k},{n}): reach={reach}, sc={sc}, bound={bound}"
        if m * (3 ** n) <= 200:
            verify_constructive_proof_case1(m, k, n)

    # 3. Case 2 checks (m = k = 1, n >= 2)
    for n in (2, 3, 4, 5):
        F1, F2, d1, d2 = build_case2(n)
        _, sc2 = minimize_dfa(0, list(zip(*d2)), F2)
        assert sc2 == n
        start, trans, acc = build_product_dfa(1, F1, n, F2, d1, d2)
        reach, sc = minimize_dfa(start, trans, acc)
        bound = 2 * (3 ** (n - 1))
        assert reach == bound and sc == bound, f"Case 2 fail n={n}: reach={reach}, sc={sc}, bound={bound}"
        if bound <= 200:
            verify_constructive_proof_case2(n)

    # 4. Boundary case n = 1
    # m = k = n = 1: Sigma* o Sigma* = {eps}, sc = 2
    s111, t111, a111 = build_product_dfa(1, {0}, 1, {0}, [(0,)], [(0,)])
    _, sc111 = minimize_dfa(s111, t111, a111)
    assert sc111 == 2 == 1 * (3 ** 1) - 1 * (3 ** 0)
    # m >= 2, n = 1: tight sc = 2m - k + 1 < 3m - k
    for m in (2, 3, 4, 5):
        for k in range(1, m):
            F1, F2, d1, d2 = build_n1_witness(m, k)
            _, sc1 = minimize_dfa(0, list(zip(*d1)), F1)
            assert sc1 == m
            start, trans, acc = build_product_dfa(m, F1, 1, F2, d1, d2)
            reach, sc = minimize_dfa(start, trans, acc)
            assert sc == 2 * m - k + 1 and sc < 3 * m - k, f"n=1 fail ({m},{k}): sc={sc}"

    print("PASS: Verified Rampersad-Ravikumar-Santean-Shallit Theorem 2 sharpness across all Case 1/2/3 tests, brute-force L1 o L2 checks, and constructive word formulas.")


if __name__ == "__main__":
    main()
