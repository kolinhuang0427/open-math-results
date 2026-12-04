"""Standalone exact integer/Fraction verifier for targets/masopust-1208.5002-dpda-alphabet-hierarchy.

Zero-float arithmetic (integers and fractions.Fraction only; zero truediv).
Verifies:
  1. Explicit construction of M_{m, n+1} for m in {2..5}, n in {1..4}:
     determinism, |Q| = m, |Gamma| = n+1, exact b^k a^r b^s slice membership
     across all k in {0..N-1}, r >= 1, and s around (N+1-k) + (k+1)r.
  2. Exact DPDA valley-pumping extractor (supporting arbitrary epsilon-moves
     and multi-symbol pushes) verifying Lemma 2 on M_{m, n+1} and on an
     adversarial DPDA with both epsilon-valley chains and period t_k = 2.
  3. Exhaustive verification that no (1, 1)-DPDA (single initial Z0, push length <= 3)
     accepts L_2 = {ba}, while a (1, 2)-DPDA accepts L_2.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product


class DPDA:
    def __init__(
        self,
        states: tuple[str, ...],
        sigma: tuple[str, ...],
        gamma: tuple[str, ...],
        delta: dict[tuple[str, str, str], tuple[str, tuple[str, ...]]],
        q0: str,
        z0: str,
        accept: set[str],
    ) -> None:
        self.states = states
        self.sigma = sigma
        self.gamma = gamma
        self.delta = delta
        self.q0 = q0
        self.z0 = z0
        self.accept = accept
        # Validate determinism (epsilon exclusivity)
        for q in states:
            for X in gamma:
                if (q, X, "") in delta:
                    for ch in sigma:
                        assert (q, X, ch) not in delta, f"Nondeterministic eps conflict at ({q}, {X}, {ch})"

    def step_eps(self, q: str, stack: list[str], max_steps: int = 200) -> tuple[str, list[str]] | None:
        steps = 0
        while stack and (q, stack[-1], "") in self.delta:
            top = stack.pop()
            nq, push = self.delta[(q, top, "")]
            q = nq
            stack.extend(push)
            steps += 1
            if steps > max_steps:
                return None
        return q, stack

    def accepts(self, word: str, max_eps: int = 200) -> bool:
        q = self.q0
        stack = [self.z0]
        res = self.step_eps(q, stack, max_eps)
        if res is None:
            return False
        q, stack = res
        for ch in word:
            if not stack:
                return False
            top = stack.pop()
            key = (q, top, ch)
            if key not in self.delta:
                return False
            q, push = self.delta[key]
            stack.extend(push)
            res = self.step_eps(q, stack, max_eps)
            if res is None:
                return False
            q, stack = res
        return (not stack) and (q in self.accept)


def build_witness_dpda(m: int, n_plus_1: int) -> tuple[DPDA, int]:
    assert m >= 2 and n_plus_1 >= 2
    N = m * n_plus_1 - 1
    Q = tuple(f"q{j}" for j in range(m))
    Gamma = tuple(f"X{l}" for l in range(n_plus_1))
    pairs = [(f"q{j}", "X0") for j in range(m - 1)]
    for l in range(1, n_plus_1):
        for j in range(m):
            pairs.append((f"q{j}", f"X{l}"))
    assert len(pairs) == N

    delta: dict[tuple[str, str, str], tuple[str, tuple[str, ...]]] = {}
    for k, (q, X) in enumerate(pairs):
        delta[(q, X, "a")] = (q, ("X0",) * (k + 1) + (X,))
        if k < m - 2:
            nq, nX = pairs[k + 1]
            delta[(q, X, "b")] = (nq, (nX,))
        elif k == m - 2:
            nq, nX = pairs[k + 1]
            delta[(q, X, "b")] = (nq, ("X0", "X1"))
        elif k < N - 1:
            nq, nX = pairs[k + 1]
            delta[(q, X, "b")] = (nq, (nX,))
        else:
            delta[(q, X, "b")] = (f"q{m-1}", ())
    delta[(f"q{m-1}", "X0", "b")] = (f"q{m-1}", ())

    dpda = DPDA(Q, ("a", "b"), Gamma, delta, "q0", "X0", {f"q{m-1}"})
    return dpda, N


def extract_valley_slope(dpda: DPDA, prefix: str, a_steps: int = 80) -> tuple[tuple[str, str], Fraction]:
    """Run dpda on prefix followed by a_steps copies of 'a', find recurring valley, and verify slope D/(t*p)."""
    q = dpda.q0
    stack = [dpda.z0]
    for ch in prefix:
        res = dpda.step_eps(q, stack)
        assert res is not None
        q, stack = res
        assert stack
        top = stack.pop()
        q, push = dpda.delta[(q, top, ch)]
        stack.extend(push)

    # Now trace atomic steps on a^a_steps
    trace: list[tuple[str, tuple[str, ...], int]] = []  # (state, stack, a_consumed)
    a_cnt = 0
    trace.append((q, tuple(stack), a_cnt))
    while a_cnt < a_steps:
        assert stack
        top = stack.pop()
        if (q, top, "") in dpda.delta:
            q, push = dpda.delta[(q, top, "")]
        else:
            q, push = dpda.delta[(q, top, "a")]
            a_cnt += 1
        stack.extend(push)
        trace.append((q, tuple(stack), a_cnt))

    # Approximate valleys on finite horizon (suffix strictly higher up to horizon - 10)
    limit = len(trace) - 10
    valleys = []
    for t in range(limit):
        ht = len(trace[t][1])
        if all(len(trace[tp][1]) > ht for tp in range(t + 1, len(trace))):
            valleys.append(t)
    assert len(valleys) >= 3

    seen: dict[tuple[str, str], int] = {}
    v1 = v2 = -1
    pair_star = ("", "")
    for v in valleys:
        st, stk, _ = trace[v]
        key = (st, stk[-1])
        if key in seen:
            v1, v2 = seen[key], v
            pair_star = key
            break
        seen[key] = v
    assert v1 != -1 and v2 > v1

    h1 = len(trace[v1][1])
    h2 = len(trace[v2][1])
    assert h2 > h1
    alpha = trace[v2][1][h1 - 1 : h2 - 1]
    assert trace[v2][1] == trace[v1][1][:-1] + alpha + (pair_star[1],)
    p = trace[v2][2] - trace[v1][2]
    assert p >= 1

    # Complete epsilon-chain from (q*, X*) to find (q_wait, beta)
    wq, wstk = pair_star[0], [pair_star[1]]
    res = dpda.step_eps(wq, wstk)
    assert res is not None
    wq, wstk = res
    beta = tuple(wstk)

    # Pop beta on 'b' to find q_enter
    cq, cstk = wq, list(beta)
    while cstk:
        res = dpda.step_eps(cq, cstk)
        assert res is not None
        cq, cstk = res
        if not cstk:
            break
        top = cstk.pop()
        cq, push = dpda.delta[(cq, top, "b")]
        cstk.extend(push)
    q_enter = cq

    # Build block-popping map f_k(q), d_k(q) for alpha on 'b'
    def pop_alpha(start_q: str) -> tuple[str, int]:
        cur_q, cur_stk, b_used = start_q, list(alpha), 0
        while cur_stk:
            res = dpda.step_eps(cur_q, cur_stk)
            assert res is not None
            cur_q, cur_stk = res
            if not cur_stk:
                break
            top = cur_stk.pop()
            cur_q, push = dpda.delta[(cur_q, top, "b")]
            cur_stk.extend(push)
            b_used += 1
        return cur_q, b_used

    orbit: list[tuple[str, int]] = []
    pos: dict[str, int] = {}
    cur = q_enter
    while cur not in pos:
        pos[cur] = len(orbit)
        nxt, d_b = pop_alpha(cur)
        orbit.append((cur, d_b))
        cur = nxt
    u0 = pos[cur]
    t_period = len(orbit) - u0
    D = sum(orbit[j][1] for j in range(u0, len(orbit)))
    return pair_star, Fraction(D, t_period * p)


def verify_witness_grid() -> None:
    for m in range(2, 6):
        for n in range(1, 5):
            dpda, N = build_witness_dpda(m, n + 1)
            assert len(dpda.states) == m
            assert len(dpda.gamma) == n + 1
            assert N == m * (n + 1) - 1 > m * n

            # Verify Lemma 1 on slice b^k a^r b^s
            for k in range(N):
                for r in range(1, 5):
                    target_s = (N + 1 - k) + (k + 1) * r
                    for s in range(0, target_s + 4):
                        w = "b" * k + "a" * r + "b" * s
                        assert dpda.accepts(w) == (s == target_s)

            # Verify Lemma 2 valley-pumping injects N distinct pairs with slopes 1..N
            seen_pairs = set()
            for k in range(N):
                pair_star, slope = extract_valley_slope(dpda, "b" * k, a_steps=30)
                assert slope == Fraction(k + 1)
                assert pair_star not in seen_pairs
                seen_pairs.add(pair_star)
            assert len(seen_pairs) == N
    print("CHECK 1 PASS: Witness M_{m, n+1} and exact Lemma 1 & Lemma 2 verified for m in 2..5, n in 1..4.")


def verify_adversarial_eps_and_period2() -> None:
    # Construct an adversarial DPDA with BOTH an epsilon-valley chain on 'a' AND a period-2
    # block-popping orbit on 'b': (q0, X, eps)->(q1, XX), (q1, X, a)->(q2, X), (q2, X, a)->(q0, X),
    # and period-2 on 'b': (q1, X, b)->(q2, ()), (q2, X, b)->(q2, Y), (q2, Y, b)->(q1, ()).
    Q = ("q0", "q1", "q2")
    delta2 = {
        ("q0", "X", ""): ("q1", ("X", "X")),
        ("q1", "X", "a"): ("q2", ("X",)),
        ("q2", "X", "a"): ("q0", ("X",)),
        ("q1", "X", "b"): ("q2", ()),
        ("q2", "X", "b"): ("q2", ("Y",)),
        ("q2", "Y", "b"): ("q1", ()),
    }
    adv = DPDA(Q, ("a", "b"), ("X", "Y"), delta2, "q0", "X", {"q1", "q2"})
    pair_star, slope = extract_valley_slope(adv, "", a_steps=40)
    assert pair_star == ("q0", "X")
    assert slope == Fraction(3, 4)  # D = 1 + 2 = 3, t_period = 2, p = 2 => 3/4!
    s_u2 = [s for s in range(1, 20) if adv.accepts("a" * 4 + "b" * s)]
    s_u4 = [s for s in range(1, 20) if adv.accepts("a" * 8 + "b" * s)]
    assert s_u2 == [6] and s_u4 == [9]

    # Also verify atomic-step pigeonhole (repaired Lemma 2 Step 3) on audit-5's 3-state
    # epsilon-dipping DPDA where input boundaries never dip to H=1 yet atomic steps repeat at H=1:
    eps_dip = DPDA(
        ("q0", "q1", "q2"),
        ("a", "b"),
        ("A", "B"),
        {
            ("q0", "A", ""): ("q1", ("A",) + ("B",) * 10),
            ("q1", "B", "a"): ("q2", ()),
            ("q2", "B", ""): ("q2", ()),
            ("q2", "A", ""): ("q0", ("A",)),
        },
        "q0",
        "A",
        {"q0"},
    )
    q, stk, r_cnt = eps_dip.q0, [eps_dip.z0], 0
    seen_ht1: dict[tuple[str, tuple[str, ...]], int] = {}
    repeated = None
    for _ in range(40):
        if len(stk) <= 1 and r_cnt >= 1:
            cfg = (q, tuple(stk))
            if cfg in seen_ht1:
                repeated = (seen_ht1[cfg], r_cnt, cfg)
                break
            seen_ht1[cfg] = r_cnt
        top = stk.pop()
        if (q, top, "") in eps_dip.delta:
            q, push = eps_dip.delta[(q, top, "")]
        else:
            q, push = eps_dip.delta[(q, top, "a")]
            r_cnt += 1
        stk.extend(push)
    assert repeated == (1, 2, ("q2", ("A",)))
    print("CHECK 2 PASS: Adversarial epsilon-valley + period-2 DPDA and atomic-step Step 3 verified.")


def verify_m1_base_case() -> None:
    # Verify (1, 2)-DPDA accepts {ba} and exhaustively check no (1, 1)-DPDA (single Z0, push <= 4) accepts {ba}.
    m12 = DPDA(
        ("q0",),
        ("a", "b"),
        ("X0", "X1"),
        {("q0", "X0", "b"): ("q0", ("X1",)), ("q0", "X1", "a"): ("q0", ())},
        "q0",
        "X0",
        {"q0"},
    )
    assert m12.accepts("ba")
    for w in ("", "a", "b", "aa", "ab", "bb", "baa", "bba", "bab"):
        assert not m12.accepts(w)

    # Check all (1, 1)-DPDAs with F={q0} and push strings of len <= 4
    pushes = [None] + [("Z",) * k for k in range(5)]
    for peps, pa, pb in product(pushes, repeat=3):
        if peps is not None and (pa is not None or pb is not None):
            continue
        delta = {}
        if peps is not None:
            delta[("q0", "Z", "")] = ("q0", peps)
        if pa is not None:
            delta[("q0", "Z", "a")] = ("q0", pa)
        if pb is not None:
            delta[("q0", "Z", "b")] = ("q0", pb)
        m11 = DPDA(("q0",), ("a", "b"), ("Z",), delta, "q0", "Z", {"q0"})
        # Cannot accept ONLY "ba"
        accepts_ba = m11.accepts("ba")
        if accepts_ba:
            # Must also accept either "", "b", "bba", etc.
            assert any(m11.accepts(w) for w in ("", "b", "a", "bba", "baa"))
    print("CHECK 3 PASS: Base case m=1, n=1 vs n=2 ({ba}) verified.")


def main() -> None:
    verify_witness_grid()
    verify_adversarial_eps_and_period2()
    verify_m1_base_case()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
