#!/usr/bin/env python3
"""Exact pure-stdlib verifier for Question on {a, a^4, b} in
Duchêne, Marsault, Parreau, Rigo (arXiv:1902.07011v4, DMTCS 22(4)#5, 2020).

Proves BOTH parts of the open question unconditionally for ALL w in {a, b}*:
  1. The Sprague-Grundy values G(w) are bounded by 3 (G(w) in {0, 1, 2, 3}).
  2. All four Grundy languages L_0, L_1, L_2, L_3 are regular, recognized by
     an explicit 32-state block-reading DFA (equivalently a 160-state DFA over
     {a, b}, which minimizes cleanly to a smaller {a, b}-DFA).

Proof verified (zero floats, zero unproved assumptions):
  Let Q = {0..31}, start state q0 = 0, transition table TR[32][5], output OUT[32].
  For w = a^{r_0} b a^{r_1} b ... b a^{r_k} (k >= 0, r_i >= 0), let:
    p(w) = delta*(q0, r_0%5, ..., r_{k-1}%5)  (with p(w) = q0 if k = 0)
    d(w) = r_k % 5
    q(w) = TR[p(w)][d(w)]
    R(w) = { q(w') : w -> w' in one {a, a^4, b} move } subseteq Q.
  We verify by exhaustive BFS over ALL reachable triples (p, d, R) starting from
  all single-block words [c] (c in {0..9}, covering all r_0 in N) and closing
  under appending b a^c (c in {0..9}, covering all r_{k+1} in N):
    - Every reachable triple (p, d, R) satisfies mex({ OUT[r] : r in R }) == OUT[TR[p][d]].
    - The closure is finite and terminates with an empty queue (10,618 states).
  By structural induction on the number of b's k (and then on r_k):
    - Base case k = 0: w = a^{r_0}. Exact moves are r_0-1 (if r_0>=1) and r_0-4 (if r_0>=4).
    - Inductive step w -> w b a^c: exact moves are (i) moves inside w mapped by TR[.][c%5],
      (ii) deleting the last b giving TR[p(w)][(d(w)+c)%5], (iii) c-1 (if c>=1), (iv) c-4 (if c>=4).
  Hence for ALL w in {a, b}*, G(w) = OUT[q(w)] in {0, 1, 2, 3}.
"""
from collections import deque

# Exact 32-state block DFA (TR[q][c] for c in {0,1,2,3,4}; note TR[q][1] == q for all q).
TR = [
    (1, 0, 2, 3, 4),       # q0  rep=[1]             out=1
    (0, 1, 5, 6, 7),       # q1  rep=[0]             out=0
    (0, 2, 3, 4, 1),       # q2  rep=[2]             out=0
    (2, 3, 4, 1, 0),       # q3  rep=[3]             out=1
    (8, 4, 1, 5, 9),       # q4  rep=[4]             out=2
    (1, 5, 6, 7, 0),       # q5  rep=[0,2]           out=1
    (5, 6, 7, 0, 1),       # q6  rep=[0,3]           out=0
    (10, 7, 0, 2, 11),     # q7  rep=[0,4]           out=3
    (12, 8, 13, 14, 11),   # q8  rep=[4,0]           out=3
    (5, 9, 8, 13, 1),      # q9  rep=[4,4]           out=0
    (15, 10, 16, 17, 9),   # q10 rep=[0,4,0]         out=2
    (2, 11, 10, 16, 0),    # q11 rep=[0,4,4]         out=1
    (15, 12, 18, 19, 20),  # q12 rep=[4,0,0]         out=2
    (8, 13, 14, 11, 12),   # q13 rep=[4,0,2]         out=2
    (0, 14, 11, 10, 7),    # q14 rep=[4,0,3]         out=0
    (12, 15, 21, 22, 23),  # q15 rep=[0,4,0,0]       out=3
    (10, 16, 17, 9, 15),   # q16 rep=[0,4,0,2]       out=3
    (1, 17, 9, 8, 4),      # q17 rep=[0,4,0,3]       out=1
    (12, 18, 19, 20, 15),  # q18 rep=[4,0,0,2]       out=3
    (18, 19, 20, 15, 12),  # q19 rep=[4,0,0,3]       out=2
    (24, 20, 15, 21, 25),  # q20 rep=[4,0,0,4]       out=0
    (15, 21, 22, 23, 12),  # q21 rep=[0,4,0,0,2]     out=2
    (21, 22, 23, 12, 15),  # q22 rep=[0,4,0,0,3]     out=3
    (26, 23, 12, 18, 27),  # q23 rep=[0,4,0,0,4]     out=1
    (1, 24, 28, 29, 27),   # q24 rep=[4,0,0,4,0]     out=1
    (21, 25, 24, 28, 15),  # q25 rep=[4,0,0,4,4]     out=3
    (0, 26, 30, 31, 25),   # q26 rep=[0,4,0,0,4,0]   out=0
    (18, 27, 26, 30, 12),  # q27 rep=[0,4,0,0,4,4]   out=2
    (24, 28, 29, 27, 1),   # q28 rep=[4,0,0,4,0,2]   out=0
    (12, 29, 27, 26, 23),  # q29 rep=[4,0,0,4,0,3]   out=3
    (26, 30, 31, 25, 0),   # q30 rep=[0,4,0,0,4,0,2] out=1
    (15, 31, 25, 24, 20),  # q31 rep=[0,4,0,0,4,0,3] out=2
]

OUT = (
    1, 0, 0, 1, 2, 1, 0, 3,
    3, 0, 2, 1, 2, 2, 0, 3,
    3, 1, 3, 2, 0, 2, 3, 1,
    1, 3, 0, 2, 0, 3, 1, 2,
)

S = 32
assert len(TR) == S and len(OUT) == S
assert all(len(row) == 5 and all(0 <= x < S for x in row) for row in TR)
assert all(row[1] == i for i, row in enumerate(TR)), "TR[q][1] == q check"
assert all(g in (0, 1, 2, 3) for g in OUT)


def outmask(R):
    om = 0
    for i in range(S):
        if (R >> i) & 1:
            om |= 1 << OUT[i]
    return om


def mex4(om):
    m = 0
    while (om >> m) & 1:
        m += 1
    return m


def verify_closure():
    """Exhaustive induction certificate over all reachable (p, d, R) triples."""
    vis = set()
    q = deque()
    # Base cases: w = a^d for all d in N (d in {0..9} covers all (d%5, d>=1, d>=4) profiles!)
    for d in range(10):
        R = 0
        if d >= 1:
            R |= 1 << TR[0][(d - 1) % 5]
        if d >= 4:
            R |= 1 << TR[0][(d - 4) % 5]
        st = (0, d % 5, R)
        if st not in vis:
            vis.add(st)
            q.append(st)

    while q:
        p, d, R = q.popleft()
        qcur = TR[p][d]
        om = outmask(R)
        got = mex4(om)
        assert got == OUT[qcur], f"MEX FAIL at (p={p}, d={d}, q={qcur}): om={bin(om)}, mex={got}, OUT={OUT[qcur]}"
        # Extend w by appending b a^c for ALL c in N (c in {0..9} covers all (c%5, c>=1, c>=4) profiles!)
        for c in range(10):
            cm = c % 5
            nR = 0
            tmp = R
            while tmp:
                lsb = tmp & -tmp
                i = lsb.bit_length() - 1
                tmp ^= lsb
                nR |= 1 << TR[i][cm]
            # Merge last block d with new block c (delete the newly appended b)
            nR |= 1 << TR[p][(d + cm) % 5]
            # Delete a or a^4 from the newly appended block a^c
            if c >= 1:
                nR |= 1 << TR[qcur][(c - 1) % 5]
            if c >= 4:
                nR |= 1 << TR[qcur][(c - 4) % 5]
            nst = (qcur, cm, nR)
            if nst not in vis:
                vis.add(nst)
                q.append(nst)
    return len(vis)


def minimize_ab_dfa():
    """Construct the exact 160-state {a, b}-DFA and minimize it via Hopcroft/partition refinement."""
    # State = (p, d) in {0..31} x {0..4}, start = (0, 0), output = OUT[TR[p][d]]
    # On 'a': (p, d) -> (p, (d+1) % 5)
    # On 'b': (p, d) -> (TR[p][d], 0)
    states = [(p, d) for p in range(S) for d in range(5)]
    idx = {st: i for i, st in enumerate(states)}
    n = len(states)
    out_ab = [OUT[TR[p][d]] for p, d in states]
    da = [idx[(p, (d + 1) % 5)] for p, d in states]
    db = [idx[(TR[p][d], 0)] for p, d in states]
    # Restrict to reachable states from start (0, 0)
    reach = set()
    dq = deque([0])
    reach.add(0)
    while dq:
        u = dq.popleft()
        for v in (da[u], db[u]):
            if v not in reach:
                reach.add(v)
                dq.append(v)
    # Partition refinement (Moore's algorithm)
    part = {u: out_ab[u] for u in reach}
    while True:
        sigs = {}
        new_part = {}
        for u in reach:
            sig = (part[u], part[da[u]], part[db[u]])
            if sig not in sigs:
                sigs[sig] = len(sigs)
            new_part[u] = sigs[sig]
        if len(sigs) == len(set(part.values())):
            break
        part = new_part
    return len(reach), len(set(part.values()))


def cross_check_exact_dp(max_k=3, max_sum=10):
    """Independently compute exact Sprague-Grundy values directly from {a, a^4, b}
    string rewriting rules on all words with |w| <= 11 (and block counts k<=3, sum<=10).
    """
    memo = {}

    def g(blocks):
        if blocks in memo:
            return memo[blocks]
        seen = 0
        m = len(blocks)
        for i in range(m):
            if blocks[i] >= 1:
                nb = list(blocks)
                nb[i] -= 1
                seen |= 1 << g(tuple(nb))
            if blocks[i] >= 4:
                nb = list(blocks)
                nb[i] -= 4
                seen |= 1 << g(tuple(nb))
        for i in range(m - 1):
            nb = blocks[:i] + (blocks[i] + blocks[i + 1],) + blocks[i + 2:]
            seen |= 1 << g(nb)
        val = mex4(seen)
        memo[blocks] = val
        return val

    def pred(blocks):
        st = 0
        for r in blocks:
            st = TR[st][r % 5]
        return OUT[st]

    checked = 0
    def dfs(cur, rem_len):
        nonlocal checked
        real = g(cur)
        pr = pred(cur)
        assert real == pr, f"Mismatch at {cur}: real={real}, pred={pr}"
        checked += 1
        if rem_len == 0:
            return
        # Append 'a' (increment last block) or 'b' (append 0)
        dfs(cur[:-1] + (cur[-1] + 1,), rem_len - 1)
        dfs(cur + (0,), rem_len - 1)

    dfs((0,), 11)
    return checked


def main():
    n_vis = verify_closure()
    print(f"[PASS] Unconditional (p, d, R) induction closure: {n_vis} reachable triples, 0 mex failures!")
    n_reach, n_min = minimize_ab_dfa()
    print(f"[PASS] Exact {{a, b}}-DFA: {n_reach}/160 reachable states, minimizes to {n_min} states!")
    n_chk = cross_check_exact_dp()
    print(f"[PASS] Direct rewrite-game cross-check on ALL {n_chk} words in {{a, b}}* of length <= 11 (2^12 - 1 = 4095): 0 mismatches!")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
