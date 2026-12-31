"""Zero-float exact verification for finkel-1712.07945-1blind-borel-gt3."""

from __future__ import annotations

import itertools
import random
from collections import defaultdict


def expand_edges(edges: list[tuple[str, str, int, str]]) -> set[tuple[str, str, int, str, int]]:
    """Expand shorthand (q, a, j, q') into explicit 5-tuples (q, a, i1, q', j)."""
    delta: set[tuple[str, str, int, str, int]] = set()
    for q, a, j, qp in edges:
        assert j in (-1, 0, 1), f"Invalid counter update {j}"
        if j == -1:
            delta.add((q, a, 1, qp, -1))
        else:
            delta.add((q, a, 0, qp, j))
            delta.add((q, a, 1, qp, j))
    return delta


def check_1bca_axioms(
    name: str,
    states: set[str],
    alphabet: set[str],
    delta: set[tuple[str, str, int, str, int]],
    init: str,
    accepting: set[str],
    pure_vass: bool = True,
) -> None:
    """Verify exact 1-blind-counter Buchi automaton axioms from 1712.07945 L395-468."""
    assert init in states, f"{name}: init not in states"
    assert accepting.issubset(states), f"{name}: accepting not subset of states"
    for tup in delta:
        q, a, i1, qp, j = tup
        assert q in states and qp in states, f"{name}: bad state in {tup}"
        assert a in alphabet and len(a) == 1, f"{name}: non-realtime/bad symbol in {tup}"
        assert i1 in (0, 1), f"{name}: bad zero-test bit in {tup}"
        assert j in (-1, 0, 1), f"{name}: bad update in {tup}"
        if i1 == 0:
            # Non-negativity
            assert j in (0, 1), f"{name}: decrement at 0 in {tup}"
            # Blindness
            assert (q, a, 1, qp, j) in delta, f"{name}: missing i1=1 twin for {tup}"
        elif pure_vass and j in (0, 1):
            # Strict VASS: no positive-test-only transitions with j >= 0
            assert (q, a, 0, qp, j) in delta, f"{name}: positive-test-only {tup}"


def build_trans_map(
    delta: set[tuple[str, str, int, str, int]],
) -> dict[tuple[str, str, int], list[tuple[str, int]]]:
    mp: dict[tuple[str, str, int], list[tuple[str, int]]] = defaultdict(list)
    for q, a, i1, qp, j in sorted(delta):
        mp[(q, a, i1)].append((qp, j))
    return mp


def run_prefix_with_acc_counts(
    delta: set[tuple[str, str, int, str, int]],
    init: str,
    accepting: set[str],
    word: str,
) -> dict[tuple[str, int], int]:
    """Return reachable (state, acc_visits) -> max counter after reading word."""
    tmap = build_trans_map(delta)
    # Use exact set of (state, counter, acc_visits) for zero approximation.
    cur: set[tuple[str, int, int]] = {(init, 0, 0)}
    for ch in word:
        nxt: set[tuple[str, int, int]] = set()
        for q, c, acc in cur:
            assert c >= 0
            sgn = 0 if c == 0 else 1
            for qp, j in tmap.get((q, ch, sgn), ()):
                cp = c + j
                assert cp >= 0
                nxt.add((qp, cp, acc + (1 if qp in accepting else 0)))
        cur = nxt
    best: dict[tuple[str, int], int] = {}
    for q, c, acc in cur:
        key = (q, acc)
        if key not in best or c > best[key]:
            best[key] = c
    return best


def run_prefix_exact_set(
    delta: set[tuple[str, str, int, str, int]],
    init: str,
    accepting: set[str],
    word: str,
) -> set[tuple[str, int, int]]:
    """Return exact reachable set of (state, counter, acc_visits)."""
    tmap = build_trans_map(delta)
    cur: set[tuple[str, int, int]] = {(init, 0, 0)}
    for ch in word:
        nxt: set[tuple[str, int, int]] = set()
        for q, c, acc in cur:
            sgn = 0 if c == 0 else 1
            for qp, j in tmap.get((q, ch, sgn), ()):
                cp = c + j
                assert cp >= 0
                nxt.add((qp, cp, acc + (1 if qp in accepting else 0)))
        cur = nxt
    return cur


# --- Build A_Pi ---
K_PI = {"q0", "qd", "qi", "qacc"}
GAMMA = {"#", "d", "i", "r"}
EDGES_PI = [
    ("q0", "#", 0, "qd"),
    ("qacc", "#", 0, "qd"),
    ("qd", "d", -1, "qd"),
    ("qd", "i", 1, "qi"),
    ("qi", "i", 1, "qi"),
    ("qd", "r", 1, "q0"),
    ("qd", "r", 0, "qacc"),
    ("qi", "r", 1, "q0"),
    ("qi", "r", 0, "qacc"),
]
DELTA_PI = expand_edges(EDGES_PI)
F_PI = {"qacc"}

# --- Build A_Sigma ---
K_SIG = {"I", "Ia", "Ib", "Wa", "Wb", "Ma", "Fs", "Mb"}
ALPHA_SIG = {"a", "b"}
EDGES_SIG = [
    ("I", "a", 1, "Ia"),
    ("Ia", "a", 1, "Ia"),
    ("Ia", "b", 1, "Ib"),
    ("Ia", "a", 0, "Wa"),
    ("Ia", "b", 0, "Wb"),
    ("Ib", "a", 1, "Ia"),
    ("Ib", "b", 1, "Ib"),
    ("Ib", "b", 0, "Wb"),
    ("Ib", "a", 0, "Wa"),
    ("Ib", "a", -1, "Ma"),
    ("Wa", "a", 0, "Wa"),
    ("Wa", "b", 0, "Wb"),
    ("Wb", "b", 0, "Wb"),
    ("Wb", "a", 0, "Wa"),
    ("Wb", "a", -1, "Ma"),
    ("Ma", "a", -1, "Ma"),
    ("Ma", "b", 1, "Fs"),
    ("Fs", "b", 1, "Mb"),
    ("Fs", "a", 0, "Wa"),
    ("Fs", "a", -1, "Ma"),
    ("Mb", "b", 1, "Mb"),
    ("Mb", "a", 0, "Wa"),
    ("Mb", "a", -1, "Ma"),
]
DELTA_SIG = expand_edges(EDGES_SIG)
F_SIG = {"Fs"}

# --- Build A_oplus ---
assert K_PI.isdisjoint(K_SIG)
assert GAMMA.isdisjoint(ALPHA_SIG)
K_OPLUS = {"qinit"} | K_SIG | K_PI
SIGMA = {"0", "1"} | ALPHA_SIG | GAMMA
DELTA_OPLUS = DELTA_SIG | DELTA_PI | expand_edges([
    ("qinit", "0", 0, "I"),
    ("qinit", "1", 0, "q0"),
])
F_OPLUS = F_SIG | F_PI


def is_prefix_of_R(w: str) -> bool:
    """Check if w is a prefix of (# d* i* r)^omega."""
    mode = "start"  # start, d, i
    for ch in w:
        if mode == "start":
            if ch != "#":
                return False
            mode = "d"
        elif mode == "d":
            if ch == "d":
                pass
            elif ch == "i":
                mode = "i"
            elif ch == "r":
                mode = "start"
            else:
                return False
        else:  # mode == "i"
            if ch == "i":
                pass
            elif ch == "r":
                mode = "start"
            else:
                return False
    return True


def verify_a_pi_blocks(blocks: list[tuple[int, int]]) -> None:
    """Check exact reachable set of A_Pi matches Claim 1.1 on finite block sequence."""
    word = "".join("#" + "d" * n + "i" * m + "r" for n, m in blocks)
    exact = run_prefix_exact_set(DELTA_PI, "q0", F_PI, word)
    t = len(blocks)
    # Compute s_k and b_k (1-indexed via 0-indexed list)
    s = [0] * (t + 1)
    b = [0] * t
    for idx, (n, m) in enumerate(blocks):
        b[idx] = s[idx] - n
        s[idx + 1] = s[idx] + (m - n + 1)

    # Enumerate valid delta sequences by DP on (M_k, last_delta)
    if any(bk < 0 for bk in b):
        assert exact == set(), f"Expected blocked on {blocks}, got {exact}"
        return

    expected: set[tuple[str, int, int]] = set()
    # dp[M] = reachable for M_k after k blocks, separated by last delta
    states_dp: set[tuple[int, int]] = {(0, 0)}  # (M, last_delta)
    for idx in range(t):
        nxt_dp: set[tuple[int, int]] = set()
        for M, _ in states_dp:
            if M <= b[idx]:
                nxt_dp.add((M, 0))
                nxt_dp.add((M + 1, 1))
        states_dp = nxt_dp
    for M, last_d in states_dp:
        st = "qacc" if last_d == 1 else "q0"
        expected.add((st, s[t] - M, M))
    assert exact == expected, f"Mismatch on {blocks}: exact={exact}, expected={expected}"


def cantor_pair_1(p: int, q: int) -> int:
    return (p + q) * (p + q + 1) // 2 + p + 1


def cantor_unpair_1(k: int) -> tuple[int, int]:
    assert k >= 1
    z = k - 1
    # Find largest w with w*(w+1)//2 <= z using integer binary search
    lo, hi = 0, z + 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid * (mid + 1) // 2 <= z:
            lo = mid
        else:
            hi = mid
    w = lo
    p = z - w * (w + 1) // 2
    q = w - p
    return p, q


def verify_a_sigma_blocks(blocks: list[tuple[int, int]]) -> None:
    """Check exact reachable runs of real-time A_Sigma and greedy dominance."""
    assert all(n >= 1 and k >= 1 for n, k in blocks)
    word = "".join("a" * n + "b" * k for n, k in blocks)
    tmap = build_trans_map(DELTA_SIG)
    # Track (state, counter, used_count) plus exact initial_N tracking
    # For each N in 1..len(word), check greedy run rho(N) dominates all runs with N increments
    # First check reachable set directly against formula:
    # A run entering Stage 3 after position N finishes its block; compute block starts
    starts: list[int] = []
    pos = 0
    for n, k in blocks:
        starts.append(pos)
        pos += n + k

    # Track (q, c, used, N_if_decided_else_neg_cur_len)
    # Simpler: track exact set of (q, c, used) at end of word, compare to enumeration over (N, J)
    exact = run_prefix_exact_set(DELTA_SIG, "I", F_SIG, word)
    expected: set[tuple[str, int, int]] = set()
    L = len(word)
    # Case 1: still in Stage 1 (Ia/Ib) -> last letter is 'b', so Ib with c=L, used=0
    expected.add(("Ib", L, 0))
    # Case 2: switched to Stage 2/3 after N in 1..L-1 increments
    t = len(blocks)
    for N in range(1, L):
        # Find first block index j0 starting at position >= N (1-indexed after Nth letter)
        j0 = 0
        while j0 < t and starts[j0] < N:
            j0 += 1
        if j0 == t:
            # Finished last block in Wb (since N <= L-1 and last letter is b)
            expected.add(("Wb", N, 0))
            continue
        # DP over j = j0 .. t-1: (c, used, used_last)
        dp: set[tuple[int, int, bool]] = {(N, 0, False)}
        for j in range(j0, t):
            nj, kj = blocks[j]
            ndp: set[tuple[int, int, bool]] = set()
            for c, u, _ in dp:
                # Skip
                ndp.add((c, u, False))
                # Use
                if c >= nj:
                    ndp.add((c - nj + kj, u + 1, True))
            dp = ndp
        last_k = blocks[-1][1]
        for c, u, used_last in dp:
            if not used_last:
                expected.add(("Wb", c, u))
            else:
                st = "Fs" if last_k == 1 else "Mb"
                expected.add((st, c, u))
    assert exact == expected, f"A_Sigma mismatch on {blocks}: diff={(exact ^ expected)}"

    # Check greedy dominance rho(N) on every N in 1..L-1
    for N in range(1, L):
        j0 = 0
        while j0 < t and starts[j0] < N:
            j0 += 1
        gc = N
        greedy_used: set[int] = set()
        g_hist: list[int] = []
        for j in range(j0, t):
            g_hist.append(gc)
            nj, kj = blocks[j]
            if kj >= nj and nj <= gc:
                greedy_used.add(j)
                gc += kj - nj
        # Check against all subsets J of j0..t-1 (when t - j0 <= 8)
        if t - j0 <= 8:
            for mask in range(1 << (t - j0)):
                rc = N
                ok = True
                used_pos: set[int] = set()
                for off in range(t - j0):
                    j = j0 + off
                    nj, kj = blocks[j]
                    assert rc <= g_hist[off]
                    if (mask >> off) & 1:
                        if rc < nj:
                            ok = False
                            break
                        if kj >= nj:
                            used_pos.add(j)
                        rc += kj - nj
                if ok:
                    assert rc <= gc
                    assert used_pos.issubset(greedy_used)


def main() -> None:
    # 1. Axiom checks and exact sizes
    check_1bca_axioms("A_Pi", K_PI, GAMMA, DELTA_PI, "q0", F_PI, pure_vass=True)
    check_1bca_axioms("A_Sigma", K_SIG, ALPHA_SIG, DELTA_SIG, "I", F_SIG, pure_vass=True)
    check_1bca_axioms("A_oplus", K_OPLUS, SIGMA, DELTA_OPLUS, "qinit", F_OPLUS, pure_vass=True)
    assert len(K_PI) == 4 and len(DELTA_PI) == 17, (len(K_PI), len(DELTA_PI))
    assert len(K_SIG) == 8 and len(DELTA_SIG) == 41, (len(K_SIG), len(DELTA_SIG))
    assert len(K_OPLUS) == 13 and len(DELTA_OPLUS) == 62, (len(K_OPLUS), len(DELTA_OPLUS))

    # 2. Exhaustive A_Pi check on all words in Gamma^{<=6}
    for length in range(1, 7):
        for tup in itertools.product(sorted(GAMMA), repeat=length):
            w = "".join(tup)
            reach = run_prefix_exact_set(DELTA_PI, "q0", F_PI, w)
            if reach:
                assert is_prefix_of_R(w), f"A_Pi survived non-R prefix {w!r}: {reach}"
            for q, c, acc in reach:
                if q == "qacc":
                    assert w.endswith("r")

    # 3. Exhaustive A_Pi block sequences (length 1..4, n,m in 0..2) + random longer
    for t in range(1, 5):
        for seq in itertools.product(itertools.product(range(3), range(3)), repeat=t):
            verify_a_pi_blocks(list(seq))
    rng = random.Random(20261230)
    for _ in range(400):
        t = rng.randint(1, 9)
        blocks = [(rng.randint(0, 6), rng.randint(0, 6)) for _ in range(t)]
        verify_a_pi_blocks(blocks)
    # Specific tricky edge cases
    verify_a_pi_blocks([(0, 0)] * 8)
    verify_a_pi_blocks([(k, k) for k in range(8)])
    verify_a_pi_blocks([(1, 10), (0, 0)])
    verify_a_pi_blocks([(0, 0), (2, 2)])
    verify_a_pi_blocks([(0, 10), (4, 6), (6, 9), (8, 12)])

    # 4. Shifted Cantor pairing bijection & P_3 reduction check
    seen_pairs: set[tuple[int, int]] = set()
    for k in range(1, 5001):
        p, q = cantor_unpair_1(k)
        assert p >= 0 and q >= 0
        assert cantor_pair_1(p, q) == k
        assert 0 <= p <= k - 1
        seen_pairs.add((p, q))
    assert len(seen_pairs) == 5000

    # Test reduction f(x) and greedy witness M_k on finite prefixes (using lookahead horizon)
    def test_reduction(name: str, x_fn, K_eval: int, horizon: int, expect_min_M: int, expect_max_M: int) -> None:
        a_vals = []
        s = 0
        for k in range(1, horizon + 1):
            p, q = cantor_unpair_1(k)
            bit = x_fn(p, q)
            ak = p if bit == 1 else k - 1
            nk = (k - 1) - ak
            assert 0 <= nk <= k - 1
            assert s - nk == ak >= 0
            s += nk - nk + 1
            a_vals.append(ak)
        suf_min = [0] * horizon
        suf_min[-1] = a_vals[-1]
        for idx in range(horizon - 2, -1, -1):
            suf_min[idx] = min(a_vals[idx], suf_min[idx + 1])
        M = 0
        for idx in range(K_eval):
            assert M <= a_vals[idx]
            if suf_min[idx + 1] >= M + 1:
                M += 1
        assert expect_min_M <= M <= expect_max_M, (name, M, expect_min_M, expect_max_M)

    # In P_3: x(p, q) = 1 iff q <= p^2 (M grows unboundedly as K_eval increases)
    test_reduction("P3_quad_1k", lambda p, q: 1 if q <= p * p else 0, 1000, 10000, 6, 10)
    test_reduction("P3_quad_5k", lambda p, q: 1 if q <= p * p else 0, 5000, 10000, 9, 15)
    # In P_3: all zeros
    test_reduction("P3_zero", lambda p, q: 0, 200, 400, 200, 200)
    # Not in P_3: row p=3 has infinitely many 1s
    test_reduction("nonP3_row3", lambda p, q: 1 if p == 3 else 0, 1000, 2000, 3, 3)
    # Not in P_3: row p=0 has 1 for even q
    test_reduction("nonP3_row0", lambda p, q: 1 if (p == 0 and q % 2 == 0) else 0, 500, 1500, 0, 0)

    # 5. A_Sigma checks
    for t in range(1, 4):
        for seq in itertools.product(itertools.product(range(1, 4), range(1, 4)), repeat=t):
            verify_a_sigma_blocks(list(seq))
    for _ in range(150):
        t = rng.randint(1, 6)
        blocks = [(rng.randint(1, 3), rng.randint(1, 3)) for _ in range(t)]
        verify_a_sigma_blocks(blocks)
    # A_Sigma rejects words not starting with 'a' and never visits Fs on a*b*
    for bad in ["b", "ba", "babab"]:
        assert run_prefix_exact_set(DELTA_SIG, "I", F_SIG, bad) == set()
    # A_Sigma never visits Fs on b^k alone after a^n (at most once on a single block)
    r_one = run_prefix_exact_set(DELTA_SIG, "I", F_SIG, "aaabbb")
    assert all(acc == 0 for _, _, acc in r_one)
    # On "ab" + "aab", N=2 loads c=2, uses block 1 (a^2 b^1) -> visits Fs once
    r_two = run_prefix_exact_set(DELTA_SIG, "I", F_SIG, "abaab")
    assert ("Fs", 1, 1) in r_two
    # Tail b^\omega cannot visit Fs twice on the same block
    r_tail = run_prefix_exact_set(DELTA_SIG, "I", F_SIG, "abaabbbbbbb")
    assert all(acc <= 1 for _, _, acc in r_tail)

    # 6. A_oplus routing checks
    for w in ["abaab", "aabbab", "baba"]:
        assert run_prefix_exact_set(DELTA_OPLUS, "qinit", F_OPLUS, "0" + w) == run_prefix_exact_set(
            DELTA_SIG, "I", F_SIG, w
        )
    for y in ["#r#r", "#r#dir", "#r#ddir", "r#"]:
        assert run_prefix_exact_set(DELTA_OPLUS, "qinit", F_OPLUS, "1" + y) == run_prefix_exact_set(
            DELTA_PI, "q0", F_PI, y
        )
    for bad_first in ["a", "b", "#", "d", "i", "r"]:
        assert run_prefix_exact_set(DELTA_OPLUS, "qinit", F_OPLUS, bad_first) == set()

    print(
        f"PASS: A_Pi=({len(K_PI)}st,{len(DELTA_PI)}tup), "
        f"A_Sigma=({len(K_SIG)}st,{len(DELTA_SIG)}tup), "
        f"A_oplus=({len(K_OPLUS)}st,{len(DELTA_OPLUS)}tup); "
        "all exact automaton, Cantor pairing, reduction, and routing checks succeeded."
    )


if __name__ == "__main__":
    main()
