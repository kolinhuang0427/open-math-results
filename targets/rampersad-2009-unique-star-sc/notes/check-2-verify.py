"""Independent zero-float verifier for rampersad-2009-unique-star-sc.

Written strictly from:
  - Rampersad, Ravikumar, Santean, Shallit, TR-20071222-1 (2007) / TCS 410 (2009),
    Definition 2 (L90-93), Theorem 3 (L940-1067), Section 7 (L1339-1342)
  - Gao, Moreira, Reis, Yu, arXiv:1509.03254v1 L1472-1474
  - targets/rampersad-2009-unique-star-sc/PROOF.md

Does NOT read, import, or consult verify.py or any author script in notes/.
Uses exact integer arithmetic only (zero floating point).
"""

from collections import deque
from itertools import product
from math import comb
import random


def oplus(a, b):
    s = a + b
    return s if s < 2 else 2


def U_formula(m, k):
    return 3 ** (m - 1) + (k + 2) * 3 ** (m - k - 1) - (2 ** (m - 1) + 2 ** (m - k - 1) - 2)


def missing_count(m, k):
    return sum(comb(m - 1, j) * (2 ** (m - 1 - j)) for j in range(m - k + 2, m))


def f_formula(m, k):
    return U_formula(m, k) - missing_count(m, k)


def S_k(v, F):
    total = 0
    for r in F:
        total += v[r]
        if total >= 2:
            return 2
    return total


def g_1(v):
    return sum(1 for r in range(1, len(v)) if v[r] == 1)


def is_sink_vec(v):
    return all(x != 1 for x in v)


def valid_S_set(m, k):
    F = set(range(m - k, m))
    S = set()
    S0 = set()
    for v in product((0, 1, 2), repeat=m):
        if is_sink_vec(v):
            continue
        sk = S_k(v, F)
        if v[0] >= sk:
            S0.add(v)
            if g_1(v) <= m - k + 1:
                S.add(v)
    return S, S0


# ---------------------------------------------------------------------------
# DFA helpers (complete DFAs with states 0..m-1, q0=0)
# ---------------------------------------------------------------------------

def moore_minimize_count(states, alphabet, delta, finals):
    """Exact Moore partition refinement on reachable states -> number of equivalence classes."""
    state_list = list(states)
    acc = frozenset(s for s in state_list if s in finals)
    rej = frozenset(s for s in state_list if s not in finals)
    parts = [p for p in (acc, rej) if p]
    while True:
        cls = {}
        for idx, p in enumerate(parts):
            for s in p:
                cls[s] = idx
        new_parts = []
        for p in parts:
            buckets = {}
            for s in p:
                sig = tuple(cls[delta(s, a)] for a in alphabet)
                buckets.setdefault(sig, []).append(s)
            for b in buckets.values():
                new_parts.append(frozenset(b))
        if len(new_parts) == len(parts):
            return len(new_parts)
        parts = new_parts


def build_B_transition(m, F_set, trans_func):
    """Return (step_B, is_final_B) implementing Theorem 3 DFA B."""
    INIT = "INIT"

    def step_B(state, a):
        f_a = trans_func(a)
        if state == INIT:
            out = [0] * m
            nxt = f_a[0]
            out[nxt] = oplus(out[nxt], 1)
            if nxt in F_set:
                out[0] = oplus(out[0], 1)
            return tuple(out)
        vprime = [0] * m
        for j in range(m):
            vj = state[j]
            if vj:
                r = f_a[j]
                vprime[r] = oplus(vprime[r], vj)
        sk = S_k(vprime, F_set)
        if sk:
            vprime[0] = oplus(vprime[0], sk)
        return tuple(vprime)

    def is_final_B(state):
        if state == INIT:
            return True
        return S_k(state, F_set) == 1

    return INIT, step_B, is_final_B


def reachable_and_min_B(m, F_set, alphabet, trans_func):
    INIT, step_B, is_final_B = build_B_transition(m, F_set, trans_func)
    seen = {INIT}
    q = deque([INIT])
    while q:
        s = q.popleft()
        for a in alphabet:
            ns = step_B(s, a)
            if ns not in seen:
                seen.add(ns)
                q.append(ns)
    finals = {s for s in seen if is_final_B(s)}
    # Verify exact invariant g_1(v) <= m - k + 1 and v_0 >= S_k(v) and v != 0
    k = len(F_set)
    for s in seen:
        if s == INIT:
            continue
        assert any(x > 0 for x in s), "Zero vector reached!"
        assert s[0] >= S_k(s, F_set), f"v_0 < S_k violated: {s}"
        assert g_1(s) <= m - k + 1, f"NEW INVARIANT VIOLATED: {s}, m={m}, k={k}"
    # Collapse sink vectors to one representative before Moore minimization (and also verify raw!)
    min_raw = moore_minimize_count(seen, alphabet, step_B, finals)
    return seen, finals, step_B, min_raw


# ---------------------------------------------------------------------------
# D_{m,k} witness DFA
# ---------------------------------------------------------------------------

def make_Dmk(m, k):
    assert m >= 2 and 1 <= k <= m - 1
    F_set = set(range(m - k, m))
    alphabet = [("id",), ("c",)] + [("e", i, j) for i in range(m) for j in range(m) if i != j]

    def trans_func(a):
        if a[0] == "id":
            return tuple(range(m))
        if a[0] == "c":
            return tuple((i + 1) % m for i in range(m))
        _, i, j = a
        arr = list(range(m))
        arr[i] = j
        return tuple(arr)

    # Check minimality and reachability of D_{m,k}
    seen_d = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for a in alphabet:
            nu = trans_func(a)[u]
            if nu not in seen_d:
                seen_d.add(nu)
                q.append(nu)
    assert len(seen_d) == m
    assert moore_minimize_count(range(m), alphabet, lambda s, a: trans_func(a)[s], F_set) == m
    return F_set, alphabet, trans_func


# ---------------------------------------------------------------------------
# Brute-force L(A)^\circ checker (independent of B!)
# ---------------------------------------------------------------------------

def accept_A(word, trans_func, F_set):
    st = 0
    for a in word:
        st = trans_func(a)[st]
    return st in F_set


def in_unique_star_bruteforce(word, trans_func, F_set):
    """Exact DP counting factorizations into L(A) \\ {eps}, capped at 2."""
    n = len(word)
    if n == 0:
        return True
    ways = [0] * (n + 1)
    ways[0] = 1
    for i in range(1, n + 1):
        total = 0
        for j in range(i):
            if ways[j] and accept_A(word[j:i], trans_func, F_set):
                total += ways[j]
                if total >= 2:
                    total = 2
                    break
        ways[i] = total
    return ways[n] == 1


def check_B_matches_bruteforce(m, k, sub_alpha, max_len):
    F_set, _, trans_func = make_Dmk(m, k)
    INIT, step_B, is_final_B = build_B_transition(m, F_set, trans_func)
    count = 0
    for length in range(0, max_len + 1):
        for w in product(sub_alpha, repeat=length):
            st = INIT
            for a in w:
                st = step_B(st, a)
            got = is_final_B(st)
            exp = in_unique_star_bruteforce(w, trans_func, F_set)
            assert got == exp, f"Mismatch (m={m},k={k}) w={w}: B={got}, brute={exp}"
            count += 1
    return count


# ---------------------------------------------------------------------------
# Constructive reachability & distinguishability check (PROOF.md Sec 2.1-2.2)
# ---------------------------------------------------------------------------

def run_word(step_B, s, word):
    cur = s
    for a in word:
        cur = step_B(cur, a)
    return cur


def verify_constructive_words(m, k):
    F_set, _, trans_func = make_Dmk(m, k)
    F_list = list(range(m - k, m))
    N_list = list(range(1, m - k))
    t_star = m - 1
    INIT, step_B, is_final_B = build_B_transition(m, F_set, trans_func)
    S, _ = valid_S_set(m, k)

    # --- 2.1 Reachability ---
    def reach_word(v):
        v0 = v[0]
        v_F = tuple(v[r] for r in F_list)
        sk = S_k(v, F_set)
        if sk == 0:
            if v0 == 1:
                w = [("id",)]
                for r in N_list:
                    for _ in range(v[r]):
                        w += [("e", 0, t_star), ("e", t_star, r)]
                return w
            if v0 == 2:
                base = (1,) + v[1:]
                return reach_word(base) + [("e", 0, t_star), ("e", t_star, 0)]
            # v0 == 0
            r = next(x for x in N_list if v[x] >= 1)
            base = list(v)
            base[0] = 1
            base[r] -= 1
            return reach_word(tuple(base)) + [("e", 0, r)]
        if sk == 1:
            t = next(x for x in F_list if v[x] == 1)
            base = [1] + list(v[1:])
            for x in F_list:
                base[x] = 0
            w = reach_word(tuple(base)) + [("e", 0, t)]
            if v0 == 2:
                w += [("id",)]
            return w
        # sk == 2
        twos = [r for r in range(1, m) if v[r] == 2]
        if twos:
            t = twos[0]
            vp = list(v)
            vp[t] = 0
            return reach_word(tuple(vp)) + [("e", 0, t)]
        A = [r for r in N_list if v[r] == 1]
        B = [r for r in F_list if v[r] == 1]
        N_minus_A = [r for r in N_list if v[r] == 0]
        if len(B) - 1 <= len(N_minus_A):
            t1 = B[0]
            S_sub = N_minus_A[:len(B) - 1]
            start = [0] * m
            start[0] = 1
            for r in A + S_sub:
                start[r] = 1
            start[t1] = 1
            w = reach_word(tuple(start))
            for j, bj in zip(S_sub, B[1:]):
                w.append(("e", j, bj))
            return w
        assert len(B) - 2 == len(N_minus_A)
        t1, t2 = B[0], B[1]
        start = [0] * m
        start[0] = 1
        for r in N_list:
            start[r] = 1
        start[t1] = 1
        w = reach_word(tuple(start)) + [("e", 0, t2)]
        for j, bj in zip(N_minus_A, B[2:]):
            w.append(("e", j, bj))
        return w

    for v in S:
        w = reach_word(v)
        got = run_word(step_B, INIT, w)
        assert got == v, f"Reachability word failed for (m={m},k={k}) v={v}: got {got}"
    # Sink reachable
    sink_st = run_word(step_B, INIT, [("id",), ("e", 0, t_star), ("e", t_star, 0)])
    assert is_sink_vec(sink_st)

    # --- 2.2 Distinguishability ---
    def dist_from_sink(v):
        if v == INIT:
            return []
        j = next(idx for idx in range(m) if v[idx] == 1)
        if j in F_set:
            return [("e", r, 0) for r in F_list if r != j]
        if j >= 1:
            return [("e", r, 0) for r in F_list] + [("e", j, t_star)]
        if S_k(v, F_set) == 1:
            return []
        return [("e", 0, t_star)]

    def dist_pair(v, w):
        if v == INIT:
            return [] if S_k(w, F_set) != 1 else [("id",)]
        if w == INIT:
            return dist_pair(w, v)
        if is_sink_vec(v):
            return dist_from_sink(w)
        if is_sink_vec(w):
            return dist_from_sink(v)
        # Both in S
        j = next(idx for idx in range(m) if v[idx] != w[idx])
        if 1 in (v[j], w[j]):
            if j in F_set:
                return [("e", r, 0) for r in F_list if r != j]
            if j >= 1:
                return [("e", r, 0) for r in F_list] + [("e", j, t_star)]
            # j == 0
            if w[0] == 1:
                v, w = w, v
            sv, sw = S_k(v, F_set), S_k(w, F_set)
            if sv != sw and 1 in (sv, sw):
                return []
            if w[0] == 0:
                return [("e", 0, t_star)]
            if sv == 0:
                return [("e", 0, t_star)]
            # w[0] == 2, sv == sw == 1
            tv = next(r for r in F_list if v[r] == 1)
            tw = next(r for r in F_list if w[r] == 1)
            if tv != tw:
                return [("e", r, 0) for r in F_list if r != tv]
            t = tv
            if m == 2:
                return [("c",)]
            if k == 1:
                return [("e", t_star, 1), ("e", 0, t_star)]
            tp = next(r for r in F_list if r != t)
            return [("e", 0, tp), ("e", t, 0)]
        # Case 2: {v[j], w[j]} == {0, 2}
        if v[j] == 2:
            v, w = w, v
        i = next(idx for idx in range(m) if v[idx] == 1)
        if w[i] != 1:
            return dist_pair(v, w) if False else (
                [("e", r, 0) for r in F_list if r != i] if i in F_set else
                [("e", r, 0) for r in F_list] + [("e", i, t_star)] if i >= 1 else
                ([("e", 0, t_star)] if S_k(v, F_set) == S_k(w, F_set) else [])
            )
        let = ("e", i, j)
        vp = step_B(v, let)
        wp = step_B(w, let)
        return [let] + dist_pair(vp, wp)

    all_states = [INIT, sink_st] + sorted(S)
    # Check all pairs for small sizes, or full S for (m,k) up to (5,4)
    checked = 0
    for idx in range(len(all_states)):
        s1 = all_states[idx]
        for idx2 in range(idx + 1, len(all_states)):
            s2 = all_states[idx2]
            if is_sink_vec(s1) if s1 != INIT else False:
                if is_sink_vec(s2) if s2 != INIT else False:
                    continue
            w = dist_pair(s1, s2)
            r1 = is_final_B(run_word(step_B, s1, w))
            r2 = is_final_B(run_word(step_B, s2, w))
            assert r1 != r2, f"Distinguish failed (m={m},k={k}): s1={s1}, s2={s2}, w={w}"
            checked += 1
    return len(S), checked


def main():
    # 1. Exact algebraic identities & counting (m = 2..14, all 1 <= k <= m - 1)
    print("=== [1] Algebraic formulas & Theorem 3 counting ===")
    for m in range(2, 15):
        for k in range(1, m):
            # Verify decomposition from PROOF.md L56-60
            s0 = 3 ** (m - k) - 2 ** (m - k)
            s1 = 2 * k * 3 ** (m - k - 1)
            s2 = (3 ** k - k - 1) * 3 ** (m - k - 1) - (2 ** k - 1) * 2 ** (m - k - 1)
            assert 2 + s0 + s1 + s2 == U_formula(m, k)
            miss = missing_count(m, k)
            if k <= 2:
                assert miss == 0
            else:
                assert m >= 4 and miss > 0
            if k == m - 1:
                assert 16 * f_formula(m, k) == 16 * (m + 2) + (m - 1) * (m + 2) * (2 ** m)
        if m in (4, 5, 6, 7, 8):
            print(f"  (m={m}, k={m-1}): f={f_formula(m, m-1)} < U={U_formula(m, m-1)} (gap={missing_count(m, m-1)})")
    print("  Algebraic formulas (m=2..14, all k): PASS")

    # 2. Brute-force L(A)^\circ equivalence
    print("=== [2] Brute-force L(A)^o vs DFA B ===")
    bf_cases = [
        (2, 1, [("id",), ("c",), ("e", 0, 1)], 7),
        (3, 1, [("id",), ("c",), ("e", 0, 2)], 6),
        (3, 2, [("id",), ("c",), ("e", 0, 1), ("e", 1, 2)], 5),
        (4, 3, [("id",), ("c",), ("e", 0, 1), ("e", 2, 0)], 5),
    ]
    total_w = 0
    for m, k, alpha, mlen in bf_cases:
        total_w += check_B_matches_bruteforce(m, k, alpha, mlen)
    print(f"  Brute-force L(A)^o checked on {total_w} words: PASS")

    # 3. Exact D_{m,k} reachability, set equality, and Moore minimization
    print("=== [3] Exact D_{m,k} reachability & Moore minimization ===")
    test_pairs = [(m, k) for m in range(2, 7) for k in range(1, m)] + [(7, 6)]
    for m, k in test_pairs:
        F_set, alpha, tf = make_Dmk(m, k)
        seen, finals, step_B, min_raw = reachable_and_min_B(m, F_set, alpha, tf)
        S, S0 = valid_S_set(m, k)
        assert len(S0) + 2 == U_formula(m, k)
        assert len(S) + 2 == f_formula(m, k)
        non_sink_seen = {s for s in seen if s != "INIT" and not is_sink_vec(s)}
        sink_seen = {s for s in seen if s != "INIT" and is_sink_vec(s)}
        assert non_sink_seen == S, f"Exact S mismatch for ({m},{k})"
        assert len(sink_seen) >= 1, f"Sink not reached for ({m},{k})"
        assert min_raw == f_formula(m, k), f"Min size mismatch ({m},{k}): {min_raw} != {f_formula(m,k)}"
    print(f"  D_{{m,k}} ({len(test_pairs)} pairs: m=2..6 all k + (7,6)): EXACT S & min==f(m,k): PASS")

    # 4. Full transformation monoid T_4 (all 256 functions) for m=4, k=1,2,3 + T_3 (27 funcs)
    print("=== [4] Exhaustive full transformation monoid checks (T_2, T_3, T_4) ===")
    for m in (2, 3, 4):
        all_funcs = list(product(range(m), repeat=m))
        for k in range(1, m):
            F_set = set(range(m - k, m))
            seen, _, _, min_raw = reachable_and_min_B(m, F_set, all_funcs, lambda f: f)
            assert min_raw == f_formula(m, k), f"T_{m} k={k}: {min_raw} != {f_formula(m,k)}"
            # Check strict gap for (4,3)
            if (m, k) == (4, 3):
                assert min_raw == 24 < 25 == U_formula(4, 3)
                assert (2, 1, 1, 1) not in seen
    # Also random complete DFAs for m=5, k=3,4 and m=6, k=5 (20 each)
    rng = random.Random(20261212)
    for m, k in [(5, 3), (5, 4), (6, 4), (6, 5)]:
        F_set = set(range(m - k, m))
        for _ in range(20):
            funcs = [tuple(rng.randrange(m) for _ in range(m)) for _ in range(5)]
            _, _, _, min_raw = reachable_and_min_B(m, F_set, range(len(funcs)), lambda i, fs=funcs: fs[i])
            assert min_raw <= f_formula(m, k)
    print("  T_2 (4), T_3 (27), T_4 (256) exact + 80 random DFAs: PASS")

    # 5. Constructive reachability & distinguishability words from PROOF.md Sec 2.1-2.2
    print("=== [5] Constructive words (PROOF.md Sec 2.1-2.2) ===")
    total_pairs = 0
    for m, k in [(2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (4, 3), (5, 3), (5, 4)]:
        ns, np = verify_constructive_words(m, k)
        total_pairs += np
    print(f"  All reachability & {total_pairs} pairwise distinguishing words verified: PASS")
    print("PASS")


if __name__ == "__main__":
    main()
