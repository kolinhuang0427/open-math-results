#!/usr/bin/env python3
"""Exact verification suite for Pighizzini (2012) 2NFA reversal hierarchy resolution."""

import itertools
import random
from collections import deque
from fractions import Fraction


def simulate_2nfa_bounded(Q, Sigma, delta, q0, F, w, max_rev):
    """Exact BFS over (pos, state, dir, rev_count) on |- w -| with right-endmarker acceptance."""
    tape = ["|-"] + list(w) + ["-|"]
    m = len(w)
    start = (1, q0, 1, 0)
    visited = {start}
    queue = [start]
    while queue:
        pos, q, d, rev = queue.pop()
        if pos == m + 1 and q in F:
            return True
        sym = tape[pos]
        for nq, mv in delta.get((q, sym), ()):
            npos = pos + mv
            if npos < 0 or npos > m + 1:
                continue
            if mv == 0 or mv == d:
                nd, nrev = d, rev
            else:
                nd, nrev = mv, rev + 1
            if nrev > max_rev:
                continue
            nxt = (npos, nq, nd, nrev)
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
    return False


def min_rev_2nfa(Q, Sigma, delta, q0, F, w):
    """Exact 0-1 BFS (Dijkstra with unit reversal weights) computing rev_min(w)."""
    tape = ["|-"] + list(w) + ["-|"]
    m = len(w)
    start = (1, q0, 1)
    dist = {start: 0}
    dq = deque([start])
    while dq:
        pos, q, d = dq.popleft()
        rev = dist[(pos, q, d)]
        if pos == m + 1 and q in F:
            return rev
        sym = tape[pos]
        for nq, mv in delta.get((q, sym), ()):
            npos = pos + mv
            if npos < 0 or npos > m + 1:
                continue
            if mv == 0 or mv == d:
                nd, w_edge = d, 0
            else:
                nd, w_edge = mv, 1
            nxt = (npos, nq, nd)
            cand = rev + w_edge
            if cand < dist.get(nxt, 10**18):
                dist[nxt] = cand
                if w_edge == 0:
                    dq.appendleft(nxt)
                else:
                    dq.append(nxt)
    return None


def build_1nfa_from_2nfa(Q, Sigma, delta, q0, F, k):
    """Construct single-start epsilon-free 1NFA N with <= (|Q|+2)^{k+1} states accepting L_k(M)."""
    n = len(Q)
    PRE, DONE = -1, -2

    def cell_paths(sym):
        exit0 = {(q, d): set() for q in Q for d in (1, -1)}
        exit1 = {(q, d): set() for q in Q for d in (1, -1)}
        acc0 = {(q, 1): False for q in Q}
        for q_in in Q:
            for d_in in (1, -1):
                vis = {q_in}
                stk = [q_in]
                while stk:
                    u = stk.pop()
                    if d_in == 1 and u in F:
                        acc0[(q_in, 1)] = True
                    for nq, mv in delta.get((u, sym), ()):
                        if mv == 0:
                            if nq not in vis:
                                vis.add(nq)
                                stk.append(nq)
                        elif mv == d_in:
                            exit0[(q_in, d_in)].add(nq)
                        else:
                            exit1[(q_in, d_in)].add(nq)
        return exit0, exit1, acc0

    e0_v, e1_v, _ = cell_paths("|-")
    e0_d, e1_d, acc_d = cell_paths("-|")
    sym_info = {a: cell_paths(a) for a in Sigma}

    def valid_boundary_0(s):
        if s[0] != q0:
            return False
        j = 1
        while j <= k:
            if s[j] == DONE:
                return False
            if s[j] == PRE:
                j += 1
                continue
            if j % 2 == 0 or j + 1 > k or s[j + 1] < 0:
                return False
            if s[j + 1] not in e1_v[(s[j], -1)]:
                return False
            j += 2
        return True

    def valid_boundary_m(s, j=0, accepted=False):
        if j > k:
            return accepted
        if accepted:
            return all(s[u] == PRE for u in range(j, k + 1))
        if s[j] == DONE:
            return valid_boundary_m(s, j + 1, False)
        if s[j] == PRE or j % 2 != 0:
            return False
        if acc_d[(s[j], 1)] and valid_boundary_m(s, j + 1, True):
            return True
        if j + 1 <= k and s[j + 1] >= 0 and s[j + 1] in e1_d[(s[j], 1)]:
            if valid_boundary_m(s, j + 2, False):
                return True
        return False

    all_init = [
        s
        for s in itertools.product(list(Q) + [PRE, DONE], repeat=k + 1)
        if valid_boundary_0(s)
    ]

    trans = {}
    reachable = set(all_init)
    queue = list(all_init)
    while queue:
        sp = queue.pop()
        for a in Sigma:
            e0_a, e1_a, _ = sym_info[a]
            outs = set()

            def gen(j, acc):
                if j > k:
                    outs.add(tuple(acc))
                    return
                u = sp[j]
                if u == DONE:
                    gen(j + 1, acc + [DONE])
                elif u == PRE:
                    gen(j + 1, acc + [PRE])
                    if j % 2 == 1 and j + 1 <= k and sp[j + 1] == PRE:
                        for q_in in Q:
                            for q_out in e1_a[(q_in, -1)]:
                                gen(j + 2, acc + [q_in, q_out])
                else:
                    if j % 2 == 0:
                        for q_out in e0_a[(u, 1)]:
                            gen(j + 1, acc + [q_out])
                        if j + 1 <= k and sp[j + 1] >= 0:
                            if sp[j + 1] in e1_a[(u, 1)]:
                                gen(j + 2, acc + [DONE, DONE])
                    else:
                        for q_in in Q:
                            if u in e0_a[(q_in, -1)]:
                                gen(j + 1, acc + [q_in])

            gen(0, [])
            trans[(sp, a)] = outs
            for sn in outs:
                if sn not in reachable:
                    reachable.add(sn)
                    queue.append(sn)

    accept = {s for s in reachable if valid_boundary_m(s)}
    # Merge initial states into a single start state `INIT`:
    START = ("INIT",)
    states = reachable | {START}
    for a in Sigma:
        merged = set()
        for s0 in all_init:
            merged.update(trans.get((s0, a), ()))
        trans[(START, a)] = merged
    if set(all_init) & accept:
        accept.add(START)
    assert len(states) <= (n + 2) ** (k + 1), f"State bound violated: {len(states)} > {(n+2)**(k+1)}"
    return states, START, accept, trans


def simulate_1nfa_single(start, accept, trans, w):
    cur = {start}
    for a in w:
        nxt = set()
        for s in cur:
            nxt.update(trans.get((s, a), ()))
        cur = nxt
        if not cur:
            return False
    return bool(cur & accept)


def verify_suite_1():
    random.seed(20261129)
    Sigma = ["a", "b"]
    checks = 0
    max_ratio = Fraction(0)
    for k in (0, 1, 2):
        n = 3 if k < 2 else 2
        Q = list(range(n))
        for _ in range(20):
            delta = {}
            for q in Q:
                for sym in Sigma + ["|-", "-|"]:
                    moves = [
                        (nq, mv)
                        for nq in Q
                        for mv in (-1, 0, 1)
                        if random.randrange(100) < 28
                    ]
                    delta[(q, sym)] = moves
            q0 = 0
            F = {random.randrange(n)}
            states, start, acc, trans = build_1nfa_from_2nfa(Q, Sigma, delta, q0, F, k)
            max_ratio = max(max_ratio, Fraction(len(states), (n + 2) ** (k + 1)))
            for length in range(6):
                for tup in itertools.product(Sigma, repeat=length):
                    w = "".join(tup)
                    r2 = simulate_2nfa_bounded(Q, Sigma, delta, q0, F, w, k)
                    r1 = simulate_1nfa_single(start, acc, trans, w)
                    assert r2 == r1, f"Mismatch k={k}, w={w!r}: 2NFA={r2}, 1NFA={r1}"
                    checks += 1
    return checks, max_ratio


def verify_suite_2():
    """Verify Theorem 2 unary (k+1)-reversal 2DFA U_{k,m} construction & exact reversal counts."""
    # Construct the strong (k+1)-reversal 2DFA (allowing either-endmarker acceptance)
    # for prime lists [2, 3], [2, 3, 5], [2, 3, 5, 7].
    cases = [
        (0, [2, 3]),      # P = 6, k+1 = 1 reversal, 2+5 = 7 states
        (1, [2, 3, 5]),   # P = 30, k+1 = 2 reversals, 2+10 = 12 states
        (2, [2, 3, 5, 7]) # P = 210, k+1 = 3 reversals, 2+17 = 19 states
    ]
    checked = 0
    for k, primes in cases:
        P = 1
        for p in primes:
            P *= p
        # Build explicit 2DFA transitions with either-endmarker acceptance:
        # States: (j, c) for j=0..k+1, c=0..p_j-1, plus ACC, REJ.
        delta = {}
        start = (0, 0)
        for j, pj in enumerate(primes):
            d = 1 if j % 2 == 0 else -1
            for c in range(pj):
                delta[((j, c), "a")] = ((j, (c + 1) % pj), d)
                end_sym = "-|" if d == 1 else "|-"
                opp_sym = "|-" if d == 1 else "-|"
                if c == 0:
                    if j == len(primes) - 1:
                        delta[((j, 0), end_sym)] = ("ACC", 0)
                    else:
                        # reverse onto adjacent real cell (or stay on endmarker if t=0; wait: if t=0 and we stay at |- then hit -|, handle t=0 cleanly!)
                        delta[((j, 0), end_sym)] = ((j + 1, 0), -d)
                else:
                    delta[((j, c), end_sym)] = ("REJ", 0)
                delta[((j, c), opp_sym)] = ("REJ", 0)

        # Simulate on a^t for t = 1..250 (and check t=0 separately or handle t=0 cleanly:
        # at pos=1 on a^0 (which is '-|'!) start state (0,0) sees '-|' immediately -> reverses to (1,0) at cell 0 ('|-') -> reverses to (2,0) at cell 1 ('-|') -> ... -> ACC!)
        max_t = max(250, P + 10)
        for t in range(max_t + 1):
            tape = ["|-"] + ["a"] * t + ["-|"]
            pos, st, d, rev = 1, start, 1, 0
            steps = 0
            while st not in ("ACC", "REJ"):
                nst, mv = delta[(st, tape[pos])]
                if mv != 0 and mv != d:
                    rev += 1
                    d = mv
                pos += mv
                st = nst
                steps += 1
                assert steps < 10000
            assert (st == "ACC") == (t % P == 0), f"Wrong decision k={k}, t={t}, P={P}"
            assert rev <= k + 1, f"Too many reversals: {rev} > {k+1}"
            checked += 1
    return checked


def verify_suite_3():
    """Verify Theorem 3(c) 9-state 2NFA M_sqrt on all w in {a,b}^{<=9} and w_t=(a^t b)^t a^t."""
    Q = [
        "q_start", "q_A", "q_A_back", "q_A_fwd",
        "q_B0", "q_Bzig", "q_Bzag", "q_Badv", "q_Bend"
    ]
    F = {"q_A", "q_Bzig", "q_Bend"}
    delta = {}
    for sym in ("a", "b", "-|"):
        delta[("q_start", sym)] = [("q_A", 0), ("q_B0", 0), ("q_Bzig", 0)]
    delta[("q_A", "a")] = [("q_A", 1)]
    delta[("q_A", "b")] = [("q_A_back", -1)]
    for x in ("|-", "a", "b"):
        delta[("q_A_back", x)] = [("q_A_fwd", 1)]
    delta[("q_A_fwd", "b")] = [("q_A", 1)]

    delta[("q_B0", "a")] = [("q_B0", 1)]
    delta[("q_B0", "b")] = [("q_B0", 1), ("q_Bzig", 1)]
    delta[("q_Bzig", "a")] = [("q_Bzag", -1)]
    delta[("q_Bzig", "b")] = [("q_Bend", 1)]
    for x in ("|-", "a", "b"):
        delta[("q_Bzag", x)] = [("q_Badv", 1)]
    delta[("q_Badv", "a")] = [("q_Bzig", 1)]
    delta[("q_Bend", "a")] = [("q_Bend", 1)]
    delta[("q_Bend", "b")] = [("q_Bend", 1)]

    max_len_checked = 9
    total_words = 0
    for length in range(max_len_checked + 1):
        for tup in itertools.product(("a", "b"), repeat=length):
            w = "".join(tup)
            rmin = min_rev_2nfa(Q, ["a", "b"], delta, "q_start", F, w)
            assert rmin is not None, f"Rejected w={w!r}"
            k_b = w.count("b")
            blocks = [len(seg) for seg in w.split("b")]
            expected = 2 * min(k_b, min(blocks))
            assert rmin == expected, f"w={w!r}: got {rmin}, expected {expected}"
            assert rmin * rmin <= 4 * length, f"Exceeds 2*sqrt(m): {rmin}^2 > 4*{length}"
            total_words += 1

    # Also verify unbounded witnesses w_t = (a^t b)^t a^t for t=1..5:
    witness_revs = []
    for t in range(1, 6):
        wt = ("a" * t + "b") * t + ("a" * t)
        rmin = min_rev_2nfa(Q, ["a", "b"], delta, "q_start", F, wt)
        assert rmin == 2 * t, f"w_{t} rev_min={rmin} != {2*t}"
        witness_revs.append(rmin)
    return total_words, witness_revs


def main():
    c1, max_ratio = verify_suite_1()
    c2 = verify_suite_2()
    c3, w_revs = verify_suite_3()
    print(
        f"PASS: Suite 1 ({c1} 2NFA[k]==1NFA differential checks, max state ratio={max_ratio}<=1); "
        f"Suite 2 ({c2} U_{{k,m}} exact 2DFA runs k=0,1,2); "
        f"Suite 3 ({c3} words <=9 exact rev_min<=2*sqrt(m), witness w_1..5 rev_min={w_revs})."
    )


if __name__ == "__main__":
    main()
