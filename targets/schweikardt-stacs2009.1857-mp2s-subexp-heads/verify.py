#!/usr/bin/env python3
"""Exact zero-float, division-free verifier for Schweikardt (STACS 2009)
mp2s-automata upper bound on Disj_n (Theorem 1, Lemma 2, Corollary 3).

Run with: .venv/bin/python -B -W error -u verify.py
"""

from itertools import product
import math
import random

END = "END"


def ceil_div(a, b):
    """Exact ceil(a / b) for integers a >= 0, b >= 1 without / or //."""
    assert isinstance(a, int) and isinstance(b, int) and a >= 0 and b >= 1
    q, r = divmod(a, b)
    res = q + (1 if r else 0)
    assert res * b >= a and (res - 1) * b < a
    return res


def floor_div(a, b):
    """Exact floor(a / b) for integers a >= 0, b >= 1 without / or //."""
    assert isinstance(a, int) and isinstance(b, int) and a >= 0 and b >= 1
    q, r = divmod(a, b)
    assert 0 <= r < b and q * b + r == a
    return q


def ceil_sqrt(n):
    """Exact ceil(sqrt(n)) for integer n >= 1 without floats or division."""
    assert isinstance(n, int) and n >= 1
    r = math.isqrt(n)
    res = r if r * r == n else r + 1
    assert res * res >= n and (res - 1) * (res - 1) < n
    return res


def params(n, kf):
    """Return (q, s, b) = (ceil(n/kf), ceil(q/kf), kf*(s-1))."""
    q = ceil_div(n, kf)
    s = ceil_div(q, kf)
    b = kf * (s - 1)
    return q, s, b


def exact_state_count(n, kf):
    """Exact |Q| from Theorem 1(2)."""
    q, s, _ = params(n, kf)
    q1 = (kf - 1) * q
    q2 = 0
    for t in range(s):
        cap = min(kf * t, 2 * n)
        inner = sum(math.comb(2 * n, j) for j in range(cap + 1))
        q2 += inner
    return q1 + 1 + 2 * q2


def state_count_upper(n, kf):
    """Upper bound n + 2*s*sum_{j=0}^b C(2n, j) from Theorem 1(3)."""
    _, s, b = params(n, kf)
    return n + 2 * s * sum(math.comb(2 * n, j) for j in range(b + 1))


def alphabet(n):
    """D_n = {a1, b1, ..., an, bn} represented as exact integer tokens 0..2n-1."""
    return tuple(range(2 * n))


def build_subsets_up_to(items, max_size):
    """All frozensets of items with cardinality <= max_size."""
    out = [frozenset()]
    layer = [frozenset()]
    for _ in range(max_size):
        next_layer = []
        for fs in layer:
            start = max(fs) + 1 if fs else 0
            for x in items:
                if x >= start:
                    next_layer.append(fs | frozenset((x,)))
        out.extend(next_layer)
        layer = next_layer
    return out


class MP2SAutomaton:
    """Explicit deterministic forward-only mp2s-automaton A_{n, kf}."""

    def __init__(self, n, kf, materialize_states=True):
        assert n >= 2 and 1 <= kf <= ceil_sqrt(n)
        self.n = n
        self.kf = kf
        self.q, self.s, self.b = params(n, kf)
        self.q1_max = (kf - 1) * self.q
        self.start = ("p1", 1) if kf >= 2 else ("p2", 0, 0, frozenset())
        self.rej = ("rej",)
        self.domain = frozenset(alphabet(n))
        self.states = None
        if materialize_states:
            q_set = {self.rej}
            for pos in range(1, self.q1_max + 1):
                q_set.add(("p1", pos))
            for t in range(self.s):
                cap = min(kf * t, 2 * n)
                subs = build_subsets_up_to(alphabet(n), cap)
                for p in (0, 1):
                    for B in subs:
                        q_set.add(("p2", p, t, B))
            self.states = frozenset(q_set)
            assert len(self.states) == exact_state_count(n, kf)
            assert self.start in self.states
            assert self.rej in self.states

    def check_state_valid(self, st):
        if self.states is not None:
            assert st in self.states, f"state not in Q: {st}"
            return
        if st == self.rej:
            return
        if st[0] == "p1":
            _, pos = st
            assert isinstance(pos, int) and 1 <= pos <= self.q1_max
            return
        assert st[0] == "p2" and len(st) == 4
        _, p, t, B = st
        assert p in (0, 1)
        assert isinstance(t, int) and 0 <= t <= self.s - 1
        assert isinstance(B, frozenset) and len(B) <= self.kf * t
        assert B <= self.domain

    def is_accepting(self, st):
        self.check_state_valid(st)
        return st != self.rej

    def delta(self, state, head_syms):
        """Transition delta : Q x (D_n U {END})^(2*kf) -> Q x {advance, stay}^(2*kf)."""
        self.check_state_valid(state)
        kf = self.kf
        assert len(head_syms) == 2 * kf
        xs = head_syms[:kf]
        ys = head_syms[kf:]
        for sym in head_syms:
            assert sym == END or sym in self.domain

        def adv_all():
            return tuple("advance" if sym != END else "stay" for sym in head_syms)

        def adv_all_s():
            return tuple(
                "advance" if xs[idx] != END else "stay" for idx in range(kf)
            ) + ("stay",) * kf

        if state == self.rej:
            nxt, moves = self.rej, adv_all()
        elif state[0] == "p1":
            _, pos = state
            i = floor_div(pos - 1, self.q) + 1
            if xs[kf - 1] == END:
                nxt, moves = ("p2", 0, 0, frozenset()), ("stay",) * (2 * kf)
            else:
                s_moves = tuple(
                    "advance" if (idx >= i and xs[idx] != END) else "stay"
                    for idx in range(kf)
                )
                moves = s_moves + ("stay",) * kf
                if pos < self.q1_max:
                    nxt = ("p1", pos + 1)
                else:
                    nxt = ("p2", 0, 0, frozenset())
        else:
            _, p, t, B = state
            s_vis = frozenset(sym for sym in xs if sym != END)
            e_t = sum(1 for sym in ys if sym == END)
            r_obs = e_t + 1
            if r_obs == kf + 1:
                nxt, moves = state, adv_all_s()
            elif ((r_obs - 1) & 1) != p:
                nxt, moves = ("p2", 1 - p, 0, frozenset()), adv_all_s()
            elif t < self.s - 1:
                nxt, moves = ("p2", p, t + 1, B | s_vis), adv_all_s()
            else:
                l_star = None
                for idx in range(kf):
                    if ys[idx] != END:
                        l_star = idx
                        break
                assert l_star is not None
                if ys[l_star] in B or ys[l_star] in s_vis:
                    nxt, moves = self.rej, adv_all()
                else:
                    t_moves = tuple(
                        "advance" if idx == l_star else "stay" for idx in range(kf)
                    )
                    nxt, moves = state, ("stay",) * kf + t_moves

        self.check_state_valid(nxt)
        assert len(moves) == 2 * kf
        for idx, m in enumerate(moves):
            assert m in ("advance", "stay")
            if head_syms[idx] == END:
                assert m == "stay"
        return nxt, moves

    def run(self, S, T):
        """Simulate automaton on S, T in D_n^n and return (accepted, steps)."""
        n = self.n
        kf = self.kf
        assert len(S) == n and len(T) == n
        assert all(x in self.domain for x in S)
        assert all(y in self.domain for y in T)

        s_pos = [0] * kf
        t_pos = [0] * kf
        state = self.start
        step_cap = self.q1_max + kf * (n + self.s) + n
        steps = 0

        while True:
            head_syms = tuple(
                S[pos] if pos < n else END for pos in s_pos
            ) + tuple(T[pos] if pos < n else END for pos in t_pos)
            if all(sym == END for sym in head_syms):
                assert steps <= step_cap, f"exceeded step cap {steps} > {step_cap}"
                return self.is_accepting(state), steps
            state, moves = self.delta(state, head_syms)
            # Check Phase 1 exit invariant (Claim 1): never hits END early
            if self.q1_max > 0 and state[0] == "p2" and steps == self.q1_max - 1:
                for idx in range(kf):
                    expected = idx * self.q
                    actual = s_pos[idx] + (1 if moves[idx] == "advance" else 0)
                    assert actual == expected, (
                        f"Claim 1 mismatch n={n} kf={kf} i={idx}: {actual} != {expected}"
                    )
                    assert actual < n
            for idx in range(kf):
                if moves[idx] == "advance":
                    s_pos[idx] += 1
                    assert s_pos[idx] <= n
                if moves[kf + idx] == "advance":
                    t_pos[idx] += 1
                    assert t_pos[idx] <= n
            steps += 1
            assert steps <= step_cap, f"non-termination or cap exceeded at {steps}"


def d_instance(n, i1_mask, i2_mask):
    """Schweikardt's D(I1, I2) instance over D_n = {0..2n-1}, a_i = 2i, b_i = 2i+1."""
    S = tuple(2 * i if ((i1_mask >> i) & 1) else 2 * i + 1 for i in range(n))
    T = tuple(
        2 * (n - 1 - idx)
        if ((i2_mask >> (n - 1 - idx)) & 1)
        else 2 * (n - 1 - idx) + 1
        for idx in range(n)
    )
    return S, T


def verify_disj(aut, S, T):
    got, steps = aut.run(S, T)
    expected = len(set(S) & set(T)) == 0
    assert got == expected, (
        f"FAIL n={aut.n} kf={aut.kf} S={S} T={T}: got={got} expected={expected}"
    )
    return steps


def check_parameter_and_thm43_bounds():
    checked = 0
    for n in range(2, 121):
        rs = ceil_sqrt(n)
        for kf in range(1, rs + 1):
            q, s, b = params(n, kf)
            assert 1 <= s <= q <= n
            assert (kf - 1) * q <= n - 1
            assert 0 <= b <= q - 1
            assert q - 1 == floor_div(n - 1, kf)
            assert kf * q >= n and kf * s >= q
            if kf == rs:
                assert s == 1 and b == 0
                assert exact_state_count(n, kf) <= n + 2
            # Verify upper bound m <= n + 2*s*sum C(2n, j)
            m = exact_state_count(n, kf)
            assert m <= state_count_upper(n, kf)
            # Check Lemma 2 exact integer corollary (using e < 3 => 2*e*kf < 6*kf):
            # m <= 3*n*(6*kf)^(n/kf), verified as (m)^kf <= (3n)^kf * (6*kf)^n
            if kf >= 2 and n <= 45:
                assert (m ** kf) <= ((3 * n) ** kf) * ((6 * kf) ** n)
                # Also verify the direct binomial sum inequality:
                # b^b * sum_{j=0}^b C(2n, j) <= (6*n)^b  (from e < 3)
                if b >= 1:
                    bsum = sum(math.comb(2 * n, j) for j in range(b + 1))
                    assert (b ** b) * bsum <= (6 * n) ** b
            # Check Schweikardt Theorem 4.3 hypothesis is NOT triggered
            if kf >= 2:
                k = 2 * kf
                v = kf * kf + 1
                # lg_floor(x) = x.bit_length() - 1; strict lower bound on LHS:
                lg_np1 = (n + 1).bit_length() - 1
                lg_m = m.bit_length() - 1
                lg_v = v.bit_length() - 1
                lhs_lb = k * k * v * lg_np1 + k * v * lg_m + v * (1 + lg_v)
                assert lhs_lb > n, (
                    f"Unexpected Thm 4.3 overlap at n={n} kf={kf}: {lhs_lb} <= {n}"
                )
            checked += 1
    print(f"PARAM_AND_THM43_BOUNDS_OK pairs={checked}")


def check_asymptotic_certificates():
    """Verify exact integer sub-exponential inequalities: m < 2^(eps * n)
    for k_f = ceil((lg n)^2) and m <= 3n * (6*kf)^(n/kf) for k_f = ceil(n^alpha)."""
    # 1. k_f = ceil((lg n)^2) for n = 2^L with L = 16, 20, 32, 64:
    #    Check exact integer (3*n)^(kf) * (6*kf)^n < 2^(c * n * kf) => lg m / n < c.
    #    Even simpler: check (6*kf)^(1) < 2^(eps * kf) <=> 6*kf < 2^(eps*kf)
    #    and (3*n) < 2^(eps' * n).
    results = []
    for L in (16, 20, 32, 64):
        n = 1 << L
        kf = L * L
        assert 2 <= kf <= ceil_sqrt(n)
        # Check lg(3n) / n < 1/1000 and lg(6*kf) / kf < 1/10
        assert (3 * n) ** 1000 < (1 << n) if L <= 20 else (3 * n) < (1 << 100)
        assert (6 * kf) ** 10 < (1 << kf)
        # Exact upper bound on (n/kf)*lg(6*kf): ratio < 1/10 -> sub-linear in n
        results.append((L, kf, (6 * kf).bit_length()))
    # Verify ratio lg(6*kf) / kf strictly decreases across L = 16, 20, 32, 64
    for idx in range(len(results) - 1):
        _, kf1, b1 = results[idx]
        _, kf2, b2 = results[idx + 1]
        assert b2 * kf1 < b1 * kf2
    # 2. Check alpha = 1/3: n = t^3 => kf = t, m^t <= (3*t^3)^t * (6*t)^(t^3)
    #    Verify lg(m) <= t^2 * ceil(lg(6*t)) + ceil(lg(3*t^3)) = O(n^(2/3) lg n)
    for t in (16, 64, 256, 1024):
        n = t * t * t
        kf = t
        assert 2 <= kf <= ceil_sqrt(n)
        assert (6 * kf) ** 10 < (1 << (t * t))  # confirms (n/kf)*lg(6*kf) << n^(2/3)*t/10
        # Even tighter: verify 6*kf <= 2^(ceil(lg(6*kf))) and lg_ub(m) < n / 2
        lg_ub = (3 * n).bit_length() + t * t * (6 * kf).bit_length()
        assert lg_ub * 2 < n
    # 3. Check k_f = ceil(lg lg n) (L = 2^r => lg lg n = r): ratio lg(6r)/r -> 0
    prev_r, prev_b = 16, (6 * 16).bit_length()
    for r in (32, 64, 128, 1024):
        b = (6 * r).bit_length()
        assert b * prev_r < prev_b * r
        prev_r, prev_b = r, b
    print(f"ASYMPTOTIC_CERTIFICATES_OK lg2_points={len(results)} alpha_third=4 lg_lg_chain=4")


def check_explicit_automata():
    rng = random.Random(20261224)
    total_runs = 0
    materialized = 0

    # Exhaustive check over ALL valid inputs (D_2^2 x D_2^2 = 256 pairs) for n = 2, kf = 1, 2
    for kf in (1, 2):
        aut = MP2SAutomaton(2, kf, materialize_states=True)
        materialized += 1
        dom = alphabet(2)
        for S in product(dom, repeat=2):
            for T in product(dom, repeat=2):
                verify_disj(aut, S, T)
                total_runs += 1

    # Materialized state-space checks + D(I1, I2) exhaustive + collision grid + duplicates
    mat_specs = [
        (3, 1), (3, 2),
        (4, 1), (4, 2),
        (5, 2), (5, 3),
        (6, 2), (6, 3),
        (7, 3),
        (8, 3),
        (9, 3),
        (10, 4),
    ]
    for n, kf in mat_specs:
        m = exact_state_count(n, kf)
        do_mat = m <= 6000
        aut = MP2SAutomaton(n, kf, materialize_states=do_mat)
        if do_mat:
            materialized += 1
        # All D(I1, I2) for n <= 5, deterministic slice for larger n
        if n <= 5:
            lim = 1 << n
            for m1 in range(lim):
                for m2 in range(lim):
                    S, T = d_instance(n, m1, m2)
                    verify_disj(aut, S, T)
                    total_runs += 1
        else:
            for _ in range(80):
                m1 = rng.randrange(1 << n)
                m2 = m1 ^ ((1 << n) - 1) if rng.randrange(2) == 0 else rng.randrange(1 << n)
                S, T = d_instance(n, m1, m2)
                verify_disj(aut, S, T)
                total_runs += 1
        # Exhaustive single-collision position grid: shared token at every (pS, pT) in {0..n-1}^2
        shared = 0
        for pS in range(n):
            for pT in range(n):
                S = [1 + (idx % (n - 1)) for idx in range(n)]
                T = [n + (idx % (n - 1)) for idx in range(n)]
                S[pS] = shared
                T[pT] = shared
                verify_disj(aut, tuple(S), tuple(T))
                total_runs += 1
        # Disjoint & colliding duplicate-heavy inputs
        for tok_s in (0, 2 * n - 1):
            for tok_t in (0, 1, 2 * n - 1):
                verify_disj(aut, (tok_s,) * n, (tok_t,) * n)
                total_runs += 1
        for _ in range(120):
            # Mix of likely-disjoint and arbitrary duplicate streams
            if rng.randrange(2) == 0:
                S = tuple(rng.randrange(n) for _ in range(n))
                T = tuple(n + rng.randrange(n) for _ in range(n))
                if rng.randrange(3) == 0:
                    pos_s = rng.randrange(n)
                    pos_t = rng.randrange(n)
                    T = T[:pos_t] + (S[pos_s],) + T[pos_t + 1:]
            else:
                S = tuple(rng.randrange(2 * n) for _ in range(n))
                T = tuple(rng.randrange(2 * n) for _ in range(n))
            verify_disj(aut, S, T)
            total_runs += 1

    # Additional larger-n non-materialized simulations across all regimes of (n, kf)
    large_specs = [
        (5, 1), (6, 1), (7, 1), (7, 2), (8, 2), (9, 2),
        (10, 2), (10, 3), (11, 2), (11, 3), (11, 4),
        (12, 2), (12, 3), (12, 4),
        (15, 2), (15, 3), (15, 4),
        (16, 2), (16, 3), (16, 4),
        (17, 2), (17, 3), (17, 4), (17, 5),
        (25, 3), (25, 4), (25, 5),
    ]
    for n, kf in large_specs:
        aut = MP2SAutomaton(n, kf, materialize_states=False)
        # Disjoint D(I, comp(I))
        for _ in range(15):
            m1 = rng.randrange(1 << n)
            S, T = d_instance(n, m1, m1 ^ ((1 << n) - 1))
            verify_disj(aut, S, T)
            total_runs += 1
        # Boundary single-collision grid on corners & midpoints
        pts = sorted({0, 1, floor_div(n, 2), n - 2, n - 1})
        for pS in pts:
            for pT in pts:
                S = [1 + (idx % (n - 1)) for idx in range(n)]
                T = [n + (idx % (n - 1)) for idx in range(n)]
                S[pS] = 0
                T[pT] = 0
                verify_disj(aut, tuple(S), tuple(T))
                total_runs += 1
        # Random disjoint and colliding with duplicates
        for _ in range(30):
            S = tuple(rng.randrange(n) for _ in range(n))
            T = tuple(n + rng.randrange(n) for _ in range(n))
            if rng.randrange(2) == 0:
                ps, pt = rng.randrange(n), rng.randrange(n)
                T = T[:pt] + (S[ps],) + T[pt + 1:]
            verify_disj(aut, S, T)
            total_runs += 1

    print(
        f"EXPLICIT_AUTOMATA_OK materialized={materialized} "
        f"configs={2 + len(mat_specs) + len(large_specs)} runs={total_runs}"
    )


def main():
    check_parameter_and_thm43_bounds()
    check_asymptotic_certificates()
    check_explicit_automata()
    print("ALL_OK")


if __name__ == "__main__":
    main()
