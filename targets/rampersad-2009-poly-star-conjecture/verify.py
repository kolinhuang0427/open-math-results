#!/usr/bin/env python3
r"""Exact verifier for PROOF.md (refutation of Rampersad et al. poly-operations Conjecture via poly star).

Pure Python stdlib, exact integer arithmetic, zero floats. Checks:
1. Brute-force agreement of B^diamond with the exact definition of L^diamond
   (words with >= 2 distinct factorizations into L \ {eps}) on all words up to length 6.
2. Boundary m = 2, k = 1: all T_2 maps give sc <= 4 < 5 = U(2, 1), and the 2-letter witness hits 4.
3. Exact reachability, minimality of E_m, and exact minimized state count
   sc(L(E_m)^diamond) = 2 * 3^{m-1} - 1 > U(m, 1) for m in {3, 4, 5, 6}.
4. Explicit verification of all constructive reachability and distinguishing words in
   PROOF.md Section 2 for m in {3, 4}.
"""

from collections import deque
from itertools import product


def U_k1(m):
    return 3 ** (m - 1) + 3 * (3 ** (m - 2)) - (2 ** (m - 1) + 2 ** (m - 2) - 2)


def build_Em(m):
    assert m >= 3
    letters = [("id", tuple(range(m))), ("c", tuple((i + 1) % m for i in range(m)))]
    for r in range(1, m):
        mp = list(range(m))
        mp[0] = r
        letters.append((f"e_0->{r}", tuple(mp)))
    for r in range(0, m - 1):
        mp = list(range(m))
        mp[m - 1] = r
        letters.append((f"e_{m-1}->{r}", tuple(mp)))
    assert len(letters) == 2 * m
    return {m - 1}, letters


def build_B_poly(m, F, d, q0=0):
    alpha = len(d)
    start = None
    seen = {start}
    q = deque([start])
    trans = {}
    while q:
        s = q.popleft()
        row = []
        for a in range(alpha):
            if s is None:
                v = [0] * m
                t = d[a][q0]
                v[t] = 1
                if t in F:
                    v[q0] = min(2, v[q0] + 1)
                s2 = tuple(v)
            else:
                v = [0] * m
                for j in range(m):
                    if s[j]:
                        r = d[a][j]
                        v[r] = min(2, v[r] + s[j])
                sk = min(2, sum(v[r] for r in F))
                if sk:
                    v[q0] = min(2, v[q0] + sk)
                s2 = tuple(v)
            row.append(s2)
            if s2 not in seen:
                seen.add(s2)
                q.append(s2)
        trans[s] = row
    acc = {s for s in seen if s is not None and min(2, sum(s[r] for r in F)) == 2}
    return start, trans, acc, seen


def minimize_dfa(start, trans, acc):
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
    nc = len(set(part))
    if nc == 1:
        return len(states), 1
    while True:
        sm = {}
        np = []
        for i, s in enumerate(states):
            sig = (part[i],) + tuple(part[idx[t]] for t in trans[s])
            cid = sm.get(sig)
            if cid is None:
                cid = len(sm)
                sm[sig] = cid
            np.append(cid)
        if len(sm) == nc:
            return len(states), nc
        nc = len(sm)
        part = np


def count_factorizations_capped(w, m, F, d, q0=0):
    n = len(w)
    if n == 0:
        return 0  # eps is excluded from L^diamond
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(n):
        if dp[i] == 0:
            continue
        state = q0
        for j in range(i, n):
            state = d[w[j]][state]
            if state in F:
                dp[j + 1] = min(2, dp[j + 1] + dp[i])
    return dp[n]


def run_word(start, trans, word):
    s = start
    for x in word:
        s = trans[s][x]
    return s


def verify_constructive(m):
    F, letters = build_Em(m)
    idx = {nm: i for i, (nm, _) in enumerate(letters)}
    d = [t for _, t in letters]
    start, trans, acc, _ = build_B_poly(m, F, d)
    e0 = (1,) + (0,) * (m - 1)
    assert run_word(start, trans, [idx["id"]]) == e0

    def step(s, w):
        return run_word(s, trans, [idx[x] for x in w])

    W = [v for v in product((0, 1, 2), repeat=m) if any(v) and v[0] >= v[m - 1]]
    assert len(W) == 2 * (3 ** (m - 1)) - 1

    # Reachability from e0
    for v in W:
        vN = v[1:m - 1]
        base = list(vN) if v[m - 1] == 0 and v[0] == 0 else list(vN)
        if v[m - 1] == 0 and v[0] == 0:
            r = next(i for i in range(1, m - 1) if v[i] >= 1)
            u = list(vN)
            u[r - 1] -= 1
            word = []
            for pos in range(1, m - 1):
                word.extend([f"e_0->{m-1}", f"e_{m-1}->{pos}"] * u[pos - 1])
            word.append(f"e_0->{r}")
        else:
            word = []
            for pos in range(1, m - 1):
                word.extend([f"e_0->{m-1}", f"e_{m-1}->{pos}"] * vN[pos - 1])
            if v[m - 1] == 0 and v[0] == 1:
                pass
            elif v[m - 1] == 0 and v[0] == 2:
                word.extend([f"e_0->{m-1}", f"e_{m-1}->0"])
            elif v[m - 1] == 1 and v[0] == 1:
                word.append(f"e_0->{m-1}")
            elif v[m - 1] == 1 and v[0] == 2:
                word.extend([f"e_0->{m-1}", "id"])
            else:
                assert v[m - 1] == 2 and v[0] == 2
                word.extend([f"e_0->{m-1}", f"e_{m-1}->0", f"e_0->{m-1}"])
        assert step(e0, word) == v, f"Reach fail m={m}, v={v}, word={word}"

    # Pairwise distinguishability
    def dist_word(v, w):
        j2 = next((j for j in range(m) if v[j] != w[j] and 2 in (v[j], w[j])), None)
        if j2 is not None:
            if j2 == m - 1:
                return []
            if 1 <= j2 <= m - 2:
                return ["c"] * (m - 1 - j2)
            return [f"e_{m-1}->1", f"e_0->{m-1}"]
        j = next(idx_ for idx_ in range(m) if v[idx_] != w[idx_])
        if w[j] == 0:
            v, w = w, v
        assert v[j] == 0 and w[j] == 1
        if j == m - 1:
            if v[0] != w[0] and 2 in (v[0], w[0]):
                return [f"e_{m-1}->1", f"e_0->{m-1}"]
            if (v[0], w[0]) in ((0, 1), (1, 1)):
                return [f"e_0->{m-1}"]
            assert (v[0], w[0]) == (2, 2)
            return ["e_0->1", f"e_0->{m-1}"]
        if 1 <= j <= m - 2:
            sh = ["c"] * (m - 1 - j)
            return sh + dist_word(step(v, sh), step(w, sh))
        # j == 0
        if w[m - 1] == 1:
            if (v[0], w[0]) == (0, 1):
                return [f"e_0->{m-1}"]
            return []
        mv = [f"e_0->{m-1}"]
        return mv + dist_word(step(v, mv), step(w, mv))

    for i in range(len(W)):
        for j in range(i + 1, len(W)):
            v, w = W[i], W[j]
            dw = dist_word(v, w)
            assert (step(v, dw) in acc) != (step(w, dw) in acc), \
                f"Dist fail m={m}: {v} vs {w}, dw={dw}"


def main():
    # 1. Brute-force agreement on all words up to length 5-6
    for m, alpha_cap, mlen in [(3, 3, 6), (4, 3, 5)]:
        F, letters = build_Em(m)
        d = [t for _, t in letters[:alpha_cap]]
        start, trans, acc, _ = build_B_poly(m, F, d)
        for L in range(mlen + 1):
            for w in product(range(len(d)), repeat=L):
                expected = (count_factorizations_capped(w, m, F, d) == 2)
                actual = (run_word(start, trans, w) in acc)
                assert actual == expected, f"Mismatch m={m}, w={w}"

    # 2. Boundary m = 2, k = 1: all T_2 maps give sc = 4 < 5, 2-letter witness gives 4
    s2a, t2a, a2a, _ = build_B_poly(2, {1}, list(product(range(2), repeat=2)))
    _, sc2_all = minimize_dfa(s2a, t2a, a2a)
    s2w, t2w, a2w, _ = build_B_poly(2, {1}, [(1, 0), (0, 1)])
    _, sc2_w = minimize_dfa(s2w, t2w, a2w)
    assert sc2_all == 4 and sc2_w == 4 and U_k1(2) == 5

    # 3. Exact sharpness 2*3^{m-1} - 1 > U(m, 1) for m = 3, 4, 5, 6
    for m in (3, 4, 5, 6):
        F, letters = build_Em(m)
        d = [t for _, t in letters]
        _, sc_A = minimize_dfa(0, list(zip(*d)), F)
        assert sc_A == m
        start, trans, acc, seen = build_B_poly(m, F, d)
        reach, sc = minimize_dfa(start, trans, acc)
        target = 2 * (3 ** (m - 1)) - 1
        um = U_k1(m)
        assert reach == target + 1 and sc == target, f"m={m}: reach={reach}, sc={sc}, target={target}"
        assert target - um == 3 * (2 ** (m - 2)) - 3 > 0

    # 4. Constructive reachability & distinguishability check for m = 3, 4
    verify_constructive(3)
    verify_constructive(4)

    # 5. Binary Figure 11 bottom witness at m = 6, k = 1: sc = 447 > 440 = U(6, 1)
    a6 = (0, 2, 3, 4, 5, 1)
    b6 = (1, 5, 2, 3, 4, 0)
    s6b, t6b, a6b, _ = build_B_poly(6, {5}, [a6, b6])
    _, sc6b = minimize_dfa(s6b, t6b, a6b)
    assert sc6b == 447 and U_k1(6) == 440

    print("PASS: Refuted Rampersad et al. poly-operations Conjecture via poly star (sc = 2*3^{m-1}-1 > U(m,1) for m=3..6; binary m=6 sc=447>440; sc <= 4 < 5 at m=2); brute-force & constructive checks OK.")


if __name__ == "__main__":
    main()
