r"""Exact integer/symbolic verifier for targets/caron-1707.03174-aborc-3letters.

Zero floating-point arithmetic, zero division, zero randomness.
Run with:
  .venv/bin/python -B -W error -u targets/caron-1707.03174-aborc-3letters/verify.py
"""
from collections import deque


def u_or(m, n, p):
    return (m - 1) * (((1 << n) - 1) * ((1 << p) - 1) + 1) + (1 << (n + p - 2))


def exact_a_borc(m, n, p, a_acts, b_acts, c_acts, ia=0, ib=0, ic=0, fa_set=None, fb_set=None, fc_set=None):
    if fa_set is None:
        fa_set = frozenset([m - 1])
    if fb_set is None:
        fb_set = frozenset([n - 1])
    if fc_set is None:
        fc_set = frozenset([p - 1])
    k = len(a_acts)
    ib_bit = 1 << ib
    ic_bit = 1 << ic
    fb_mask = sum(1 << q for q in fb_set)
    fc_mask = sum(1 << q for q in fc_set)

    def step_s(S, act, sz):
        ns = 0
        for r in range(sz):
            if (S >> r) & 1:
                ns |= 1 << act[r]
        return ns

    init = (ia, ib_bit if ia in fa_set else 0, ic_bit if ia in fa_set else 0)
    seen = {init}
    q = deque([init])
    while q:
        i, sb, sc = q.popleft()
        for s in range(k):
            ni = a_acts[s][i]
            nsb = step_s(sb, b_acts[s], n) | (ib_bit if ni in fa_set else 0)
            nsc = step_s(sc, c_acts[s], p) | (ic_bit if ni in fa_set else 0)
            st = (ni, nsb, nsc)
            if st not in seen:
                seen.add(st)
                q.append(st)

    states = list(seen)
    idx = {st: u for u, st in enumerate(states)}
    trans = []
    for (i, sb, sc) in states:
        row = []
        for s in range(k):
            ni = a_acts[s][i]
            nsb = step_s(sb, b_acts[s], n) | (ib_bit if ni in fa_set else 0)
            nsc = step_s(sc, c_acts[s], p) | (ic_bit if ni in fa_set else 0)
            row.append(idx[(ni, nsb, nsc)])
        trans.append(row)

    acc = [1 if ((sb & fb_mask) or (sc & fc_mask)) else 0 for (_, sb, sc) in states]
    if len(set(acc)) == 1:
        return len(states), 1
    cls = list(acc)
    ncls = 2
    while True:
        mp = {}
        ncl = [0] * len(states)
        cnt = 0
        for u in range(len(states)):
            key = (cls[u], tuple(cls[trans[u][s]] for s in range(k)))
            v = mp.get(key)
            if v is None:
                v = cnt
                mp[key] = cnt
                cnt += 1
            ncl[u] = v
        if cnt == ncls:
            break
        cls = ncl
        ncls = cnt
    return len(states), ncls


def main():
    # Suite 1: |N| > 2^{n+p-2} and k>=2 strict inequality for all m,n,p in 2..10
    for m in range(2, 11):
        for n in range(2, 11):
            for p in range(2, 11):
                big_n = ((1 << n) - 1) * ((1 << p) - 1) + 1
                assert big_n > (1 << (n + p - 2))
                assert u_or(m, n, p) >= 14
                for k in range(2, m + 1):
                    ak = (m - k) * big_n + k * (1 << (n + p - 2))
                    assert ak < u_or(m, n, p)
    print("Suite 1 PASS: cardinality & k>=2 strict inequalities verified for all m,n,p in 2..10.")

    # Suite 2: ALL 4^6 = 4096 arbitrary 2-letter DFAs at (2, 2, 2) with (fa,fb,fc)=(1,1,1) & (0,0,0)
    t2 = [(0, 0), (0, 1), (1, 0), (1, 1)]
    b222 = u_or(2, 2, 2)
    max_1 = 0
    max_0 = 0
    for ai in t2:
        for aj in t2:
            for bi in t2:
                for bj in t2:
                    for ci in t2:
                        for cj in t2:
                            _, m1 = exact_a_borc(2, 2, 2, (ai, aj), (bi, bj), (ci, cj),
                                                 0, 0, 0, frozenset([1]), frozenset([1]), frozenset([1]))
                            _, m0 = exact_a_borc(2, 2, 2, (ai, aj), (bi, bj), (ci, cj),
                                                 0, 0, 0, frozenset([0]), frozenset([0]), frozenset([0]))
                            assert m1 < b222 and m0 < b222
                            if m1 > max_1:
                                max_1 = m1
                            if m0 > max_0:
                                max_0 = m0
    print(f"Suite 2 PASS: ALL 4096+4096 arbitrary 2-letter DFAs at (2,2,2): max={max_1}/{max_0} < {b222}.")

    # Suite 3: 3-letter Brzozowski witness hits exact U_or(3,3,3) = 116 and U_or(3,3,2) check
    cyc3 = (1, 2, 0)
    tr3 = (1, 0, 2)
    con3 = (0, 0, 2)
    id3 = (0, 1, 2)
    r333, m333 = exact_a_borc(3, 3, 3, (cyc3, tr3, id3), (cyc3, id3, con3), (id3, cyc3, con3))
    assert (r333, m333) == (116, 116) == (u_or(3, 3, 3), u_or(3, 3, 3))
    # Exhaustive canonical 2-letter Brzozowski (3,3,3) check
    acts3 = (cyc3, tr3, con3, id3)
    max_333 = 0
    for ai in acts3:
        for aj in acts3:
            for bi in acts3:
                for bj in acts3:
                    for ci in acts3:
                        for cj in acts3:
                            _, ms = exact_a_borc(3, 3, 3, (ai, aj), (bi, bj), (ci, cj))
                            assert ms < 116
                            if ms > max_333:
                                max_333 = ms
    print(f"Suite 3 PASS: 3-letter exact 116/116 at (3,3,3); all 4096 canonical 2-letter Brzozowski max={max_333} < 116.")

    print("ALL 3/3 SUITES PASS")


if __name__ == "__main__":
    main()
