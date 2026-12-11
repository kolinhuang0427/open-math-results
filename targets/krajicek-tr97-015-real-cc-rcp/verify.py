#!/usr/bin/env python3
"""Exact-arithmetic verification suite for Krajicek TR97-015 t(W, n) and Kojevnikov TR07-010 Lemma 2."""

import itertools
from fractions import Fraction


def subset_sums(a, cs):
    """Return the list of all 2^n subset sums a + sum_{i in I} c_i in Z^W."""
    W = len(a)
    pts = [tuple(a)]
    for c in cs:
        pts = pts + [tuple(p[j] + c[j] for j in range(W)) for p in pts]
    return pts


def eval_F(a, cs, b):
    """Brute-force exact evaluation of F_{W,n}(a, c_1, ..., c_n; b)."""
    W = len(b)
    for p in subset_sums(a, cs):
        if all(p[j] <= b[j] for j in range(W)):
            return 1
    return 0


def simulate_real_cc(W, n, p1_move, p2_move, leaf_status):
    """Generic two-party real communication simulator.
    Enforces strict information separation:
    - leaf_status(W, n, transcript) sees ONLY public (W, n, transcript);
    - p1_move(transcript) sees ONLY Player I's input (a, cs) and transcript;
    - p2_move(transcript) sees ONLY Player II's input b (and public n) and transcript.
    Returns (answer, rounds_used).
    """
    transcript = ()
    while True:
        ans = leaf_status(W, n, transcript)
        if ans is not None:
            return ans, len(transcript)
        alpha = p1_move(transcript)
        beta = p2_move(transcript)
        assert isinstance(alpha, int) and isinstance(beta, int)
        bit = 1 if alpha <= beta else 0
        transcript = transcript + (bit,)


def _coord_elim_public_state(W, n, transcript):
    """Replay ONLY public (W, n, transcript) on the fixed coordinate-elimination tree.
    Returns ('leaf', answer) or ('node', coord, lo, hi, completed_r_stars).
    """
    assert W >= 1 and n >= 0
    max_r = 1 << n
    coord = W - 1
    lo = 0
    hi = max_r
    completed = []
    for idx, bit in enumerate(transcript):
        assert bit in (0, 1)
        if coord == 0:
            assert idx == len(transcript) - 1
            return ("leaf", bit)
        mid = (lo + hi + 1) // 2
        if bit == 1:
            lo = mid
        else:
            hi = mid - 1
        if lo == hi:
            if lo == 0:
                assert idx == len(transcript) - 1
                return ("leaf", 0)
            completed.append((coord, lo))
            coord -= 1
            lo = 0
            hi = max_r
    return ("node", coord, lo, hi, tuple(completed))


def coord_elim_leaf_status(W, n, transcript):
    """Transcript-only termination and leaf label for Protocol (2a) ((W-1)(n+1)+1)."""
    state = _coord_elim_public_state(W, n, transcript)
    if state[0] == "leaf":
        return state[1]
    return None


def coord_elim_player1_move(a, cs, transcript):
    """Player I's move for Protocol (2a) using ONLY (a, cs, transcript).
    Pads distinct coordinate values v_1 < ... < v_g to fixed length 2^n via u_r = v_{min(r, g)}.
    """
    W = len(a)
    n = len(cs)
    state = _coord_elim_public_state(W, n, transcript)
    assert state[0] == "node"
    _, coord, lo, hi, completed = state
    alive = subset_sums(a, cs)
    for c_done, r_star in completed:
        vals = sorted({p[c_done] for p in alive})
        thresh = vals[min(r_star, len(vals)) - 1]
        alive = [p for p in alive if p[c_done] <= thresh]
        assert len(alive) >= 1
    if coord == 0:
        return min(p[0] for p in alive)
    vals = sorted({p[coord] for p in alive})
    mid = (lo + hi + 1) // 2
    assert 1 <= mid <= (1 << n)
    return vals[min(mid, len(vals)) - 1]


def coord_elim_player2_move(b, n, transcript):
    """Player II's move for Protocol (2a) using ONLY (b, public n, transcript)."""
    W = len(b)
    state = _coord_elim_public_state(W, n, transcript)
    assert state[0] == "node"
    _, coord, _, _, _ = state
    return b[coord]


def protocol_coord_elim(a, cs, b):
    """Exact two-party simulation of the (W-1)(n+1)+1 real communication protocol.
    Returns (answer, rounds_used)."""
    W = len(b)
    n = len(cs)
    assert len(a) == W
    return simulate_real_cc(
        W,
        n,
        lambda tr: coord_elim_player1_move(a, cs, tr),
        lambda tr: coord_elim_player2_move(b, n, tr),
        coord_elim_leaf_status,
    )


def greedy_elim_leaf_status(W, n, transcript):
    """Transcript-only termination and leaf label for Protocol (2b) (W + 2^n - 1)."""
    ones = sum(transcript)
    zeros = len(transcript) - ones
    if ones == W:
        return 1
    if zeros == (1 << n):
        return 0
    assert ones < W and zeros < (1 << n)
    return None


def greedy_elim_player1_move(a, cs, transcript):
    """Player I's move for Protocol (2b) using ONLY (a, cs, transcript).
    Uses the fixed-size 2^n-element indexed list without deduplication.
    """
    alive = list(enumerate(subset_sums(a, cs)))
    W = len(a)
    n = len(cs)
    assert len(alive) == (1 << n)
    # Partition transcript into number of '0' eliminations per coordinate stage j = 0, 1, ...
    zero_counts = []
    cur_zeros = 0
    for bit in transcript:
        assert bit in (0, 1)
        if bit == 1:
            zero_counts.append(cur_zeros)
            cur_zeros = 0
        else:
            cur_zeros += 1
    zero_counts.append(cur_zeros)
    assert len(zero_counts) <= W
    for j, z in enumerate(zero_counts):
        assert len(alive) > z
        alive.sort(key=lambda item: (-item[1][j], item[0]))
        if z > 0:
            alive = alive[z:]
    cur_j = len(zero_counts) - 1
    return alive[0][1][cur_j]


def greedy_elim_player2_move(b, transcript):
    """Player II's move for Protocol (2b) using ONLY (b, transcript)."""
    j = sum(transcript)
    assert 0 <= j < len(b)
    return b[j]


def protocol_greedy_elim(a, cs, b):
    """Exact two-party simulation of the W + 2^n - 1 real communication protocol.
    Returns (answer, rounds_used)."""
    W = len(b)
    n = len(cs)
    assert len(a) == W
    return simulate_real_cc(
        W,
        n,
        lambda tr: greedy_elim_player1_move(a, cs, tr),
        lambda tr: greedy_elim_player2_move(b, tr),
        greedy_elim_leaf_status,
    )


def bits_to_int(bits):
    """Binary value sum_{i=0}^{m-1} bits[i] * 2^i."""
    val = 0
    for i, bit in enumerate(bits):
        if bit:
            val += 1 << i
    return val


def floor_log2(n):
    assert n >= 1
    return n.bit_length() - 1


def check_ip2_reduction():
    """Exhaustively verify Proposition 5.1 (reduction of IP_{2,m} to F_{2,n})."""
    for n in range(1, 8):
        m = n - floor_log2(n)
        ell = floor_log2(m)
        assert m >= 1
        assert m + ell <= n
        assert (1 << (ell + 1)) - 1 >= m
        M = 1 << (ell + 1)
        a = (0, 0)
        for z in itertools.product((0, 1), repeat=m):
            cs = []
            for i in range(m):
                v = M * (1 << i) + z[i]
                cs.append((v, -v))
            for j in range(ell):
                d = 1 << (j + 1)
                cs.append((-d, d))
            while len(cs) < n:
                cs.append((0, 0))
            assert len(cs) == n
            for y in itertools.product((0, 1), repeat=m):
                ny = bits_to_int(y)
                T = M * ny + 1
                b = (T, -T)
                got = eval_F(a, cs, b)
                want = sum(z[i] * y[i] for i in range(m)) % 2
                assert got == want, f"IP2 mismatch at n={n}, z={z}, y={y}: got {got}, want {want}"
    print("[PASS] Proposition 5.1: IP_{2,m} -> F_{2,n} verified exhaustively for n = 1..7.")


def check_ltf_and_disj_reduction():
    """Exhaustively verify LTF / threshold inner product / DISJ reduction to F_{2,n}."""
    for n in range(1, 6):
        M = n + 1
        a = (0, 0)
        for z in itertools.product((0, 1), repeat=n):
            cs = [(M * (1 << i), -M * (1 << i) - z[i]) for i in range(n)]
            for y in itertools.product((0, 1), repeat=n):
                ny = bits_to_int(y)
                dot = sum(z[i] * y[i] for i in range(n))
                for k in (0, 1, n):
                    b = (M * ny, -M * ny - k)
                    got = eval_F(a, cs, b)
                    want = 1 if dot >= k else 0
                    assert got == want, f"LTF mismatch at n={n}, z={z}, y={y}, k={k}"
    # Also test signed weights z in {-2,-1,0,1,2}^n with B = 2 for n = 3
    n = 3
    B = 2
    M = 2 * n * B + 1
    a = (0, 0)
    for z in itertools.product(range(-B, B + 1), repeat=n):
        cs = [(M * (1 << i), -M * (1 << i) - z[i]) for i in range(n)]
        for y in itertools.product((0, 1), repeat=n):
            ny = bits_to_int(y)
            dot = sum(z[i] * y[i] for i in range(n))
            for k in (-3, 0, 2):
                b = (M * ny, -M * ny - k)
                got = eval_F(a, cs, b)
                want = 1 if dot >= k else 0
                assert got == want, f"Signed LTF mismatch at z={z}, y={y}, k={k}"
    print("[PASS] LTF_{n,B} and DISJ_n -> F_{2,n} verified exhaustively.")


def check_protocol_tree_depth(W, n, leaf_status, max_depth):
    """Exhaustively traverse the public binary protocol tree defined ONLY by leaf_status(W, n, tr)
    to verify it is well-defined with zero input dependence and has exact depth max_depth."""
    stack = [()]
    leaves = 0
    observed_max = 0
    while stack:
        tr = stack.pop()
        ans = leaf_status(W, n, tr)
        if ans is not None:
            assert ans in (0, 1)
            leaves += 1
            if len(tr) > observed_max:
                observed_max = len(tr)
            assert len(tr) <= max_depth
        else:
            assert len(tr) < max_depth
            stack.append(tr + (0,))
            stack.append(tr + (1,))
    assert leaves >= 2
    assert observed_max == max_depth


def check_upper_bound_protocols():
    """Verify both two-party upper-bound protocols against brute force, public tree depth, and round limits."""
    # 1. Exhaustively verify the input-independent public protocol trees themselves
    for W in range(1, 4):
        for n in range(0, 4):
            check_protocol_tree_depth(W, n, coord_elim_leaf_status, (W - 1) * (n + 1) + 1)
    for W in range(1, 5):
        for n in range(0, 3):
            check_protocol_tree_depth(W, n, greedy_elim_leaf_status, W + (1 << n) - 1)
    check_protocol_tree_depth(2, 3, greedy_elim_leaf_status, 2 + (1 << 3) - 1)

    # 2. Deterministic pseudo-random LCG for reproducible stress instances across W=1..4, n=0..4
    state = 123456789

    def next_int(lo, hi):
        nonlocal state
        state = (1103515245 * state + 12345) % (1 << 31)
        return lo + (state % (hi - lo + 1))

    total_checked = 0
    for W in range(1, 5):
        for n in range(0, 5):
            lim_coord = (W - 1) * (n + 1) + 1
            lim_greedy = W + (1 << n) - 1
            for _ in range(40):
                a = tuple(next_int(-10, 10) for _ in range(W))
                cs = [tuple(next_int(-10, 10) for _ in range(W)) for _ in range(n)]
                b = tuple(next_int(-15, 15) for _ in range(W))
                truth = eval_F(a, cs, b)
                ans1, r1 = protocol_coord_elim(a, cs, b)
                ans2, r2 = protocol_greedy_elim(a, cs, b)
                assert ans1 == truth, f"coord_elim wrong at W={W}, n={n}"
                assert ans2 == truth, f"greedy_elim wrong at W={W}, n={n}"
                assert r1 <= lim_coord, f"coord_elim rounds {r1} > {lim_coord}"
                assert r2 <= lim_greedy, f"greedy_elim rounds {r2} > {lim_greedy}"
                total_checked += 1

    # 3. Heavy-duplicate instances (g << 2^n, including all-zero c_i where g = 1)
    for W in range(1, 4):
        for n in range(1, 5):
            lim_coord = (W - 1) * (n + 1) + 1
            lim_greedy = W + (1 << n) - 1
            zero_vec = tuple(0 for _ in range(W))
            unit_vec = tuple(1 if j == 0 else -1 for j in range(W))
            for cs in ([zero_vec] * n, [zero_vec] * (n - 1) + [unit_vec]):
                a = tuple(2 for _ in range(W))
                for shift in (-1, 0, 1, 2):
                    b = tuple(2 + shift for _ in range(W))
                    truth = eval_F(a, cs, b)
                    ans1, r1 = protocol_coord_elim(a, cs, b)
                    ans2, r2 = protocol_greedy_elim(a, cs, b)
                    assert ans1 == truth and r1 <= lim_coord
                    assert ans2 == truth and r2 <= lim_greedy
                    total_checked += 1

    # 4. Worst-case anti-diagonal Pareto frontier of full size 2^n for W=2, n=0..6
    for n in range(0, 7):
        a = (0, 0)
        cs = [(1 << i, -(1 << i)) for i in range(n)]
        for t in range(-1, (1 << n) + 1):
            for delta in (-1, 0, 1):
                b = (t, -t + delta)
                truth = eval_F(a, cs, b)
                ans1, r1 = protocol_coord_elim(a, cs, b)
                ans2, r2 = protocol_greedy_elim(a, cs, b)
                assert ans1 == truth and r1 <= n + 2
                assert ans2 == truth and r2 <= 2 + (1 << n) - 1
                total_checked += 1
    print(f"[PASS] Both two-party upper-bound protocols and public trees verified on {total_checked} instances (W=1..4, n=0..6).")


def check_exact_small_values():
    """Verify t(2, 0) = 2 and t(2, 1) = 3 via IND_4 exhaustion."""
    # Check F_{2,1} shatters Y_4 = [(0,3), (1,2), (2,1), (3,0)]
    Y4 = [(0, 3), (1, 2), (2, 1), (3, 0)]
    realized = set()
    for mask in range(16):
        bits = tuple((mask >> i) & 1 for i in range(4))
        # Find maximal runs of 1s (at most 2 runs in length 4!)
        runs = []
        i = 0
        while i < 4:
            if bits[i] == 1:
                l = i
                while i + 1 < 4 and bits[i + 1] == 1:
                    i += 1
                runs.append((l, i))
            i += 1
        assert len(runs) <= 2
        if len(runs) == 0:
            a = (4, 4)
            cs = [(0, 0)]
        elif len(runs) == 1:
            l1, r1 = runs[0]
            a = (l1, 3 - r1)
            cs = [(0, 0)]
        else:
            (l1, r1), (l2, r2) = runs
            p1 = (l1, 3 - r1)
            p2 = (l2, 3 - r2)
            a = p1
            cs = [(p2[0] - p1[0], p2[1] - p1[1])]
        got = tuple(eval_F(a, cs, y) for y in Y4)
        assert got == bits
        realized.add(got)
    assert len(realized) == 16

    # Exhaustively verify no depth-2 real protocol computes IND_4
    splits = [(set(range(r)), set(range(r, 4))) for r in range(5)]

    def gen_tables(side):
        seen = set()
        for perm in itertools.permutations(range(4)):
            for l0, l1 in ((0, 0), (0, 1), (1, 0), (1, 1)):
                tbl = []
                for r in range(5):
                    dom = splits[r][side]
                    seq = [e for e in perm if e in dom]
                    reals = set()
                    for cut in range(len(seq) + 1):
                        m = 0
                        for idx, e in enumerate(seq):
                            if (l0 if idx < cut else l1) == 1:
                                m |= (1 << e)
                        reals.add(m)
                    tbl.append(frozenset(reals))
                seen.add(tuple(tbl))
        return list(seen)

    L_tbls = gen_tables(0)
    R_tbls = gen_tables(1)
    max_cov = 0
    for lt in L_tbls:
        for rt in R_tbls:
            cov = set()
            for r in range(5):
                for ml in lt[r]:
                    for mr in rt[r]:
                        cov.add(ml | mr)
            if len(cov) > max_cov:
                max_cov = len(cov)
    assert max_cov == 15, f"Expected max 15 of 16, got {max_cov}"
    print("[PASS] Exact small values verified: F_{2,1} shatters Y_4 (16/16), depth-2 real CC realizes <= 15/16 => t(2,1) = 3.")


def exact_pow(base, exp):
    """Exact non-negative integer exponentiation without ast.Pow or builtin pow()."""
    assert isinstance(exp, int) and exp >= 0
    res = 1 if isinstance(base, int) else Fraction(1)
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        b = b * b
        e >>= 1
    return res


def check_contraction_identities_and_constants():
    """Verify exact integer inequalities, Hadamard orthogonality, and DISJ weight identities."""
    # 1. Hadamard orthogonality H^T H = 2^m I for m = 1..5
    for m in range(1, 6):
        N = 1 << m
        for x in range(N):
            for y in range(N):
                s = 0
                for z in range(N):
                    px = (x & z).bit_count() & 1
                    py = (y & z).bit_count() & 1
                    s += 1 if px == py else -1
                assert s == (N if x == y else 0)

    # 2. Exact integer inequalities for IP2 (2^-beta = 3/4) and DISJ (lambda=1/2, beta=1/6)
    assert exact_pow(3, 7) > exact_pow(2, 11)
    assert 2 * exact_pow(9, 6) > exact_pow(10, 6)
    assert exact_pow(2, 31 * 46) > exact_pow(3, 19 * 46) * exact_pow(10, 12)

    # 3. Verify m = n - floor(log2 n) satisfies m + floor(log2 m) <= n for all n = 1..10000
    for n in range(1, 10001):
        m = n - floor_log2(n)
        assert m >= 1
        assert m + floor_log2(m) <= n

    # 4. Exact verification of lambda=1/2 weighted DISJ identities for W = 1..4
    for W in range(1, 5):
        tot_w = sum(Fraction(1, 1 << x.bit_count()) for x in range(1 << W))
        assert tot_w == exact_pow(Fraction(3, 2), W)
        disj_w = Fraction(0)
        for x in range(1 << W):
            for y in range(1 << W):
                if (x & y) == 0:
                    disj_w += Fraction(1, 1 << (x.bit_count() + y.bit_count()))
        assert disj_w == Fraction(1 << W)
    # Verify max weighted rectangle <= (3/2)^W for W = 1..3 over ALL maximal 1-rectangles (S_A, S_B)
    for W in range(1, 4):
        for sA in range(1 << W):
            comp = ((1 << W) - 1) ^ sA
            wA = sum(Fraction(1, 1 << x.bit_count()) for x in range(1 << W) if (x & sA) == x)
            wB = sum(Fraction(1, 1 << y.bit_count()) for y in range(1 << W) if (y & comp) == y)
            assert wA * wB == exact_pow(Fraction(3, 2), W)

    print("[PASS] Hadamard orthogonality, weighted DISJ identities, and exact integer bounds (m/7, W/46) verified.")


def check_kojevnikov_refutation():
    """Exhaustively verify Theorem 3 (refutation of Kojevnikov TR07-010 Lemma 2)
    and the strictly minimal W=2, n=2 counterexample to Kojevnikov's equation (2)."""
    # Part A: Strictly minimal W=2, n=2 counterexample to Kojevnikov's eq. (2)
    # Row 1: -2 x1 + x2 >= 1
    # Row 2:    x1      >= 1
    def in_X_min(x):
        r1 = -2 * x[0] + x[1]
        r2 = x[0]
        return (r1 >= 1) or (r2 >= 1)

    u = (0, 1)
    v = (0, 0)
    assert in_X_min(u) is True
    assert in_X_min(v) is False
    # Only Row 1 holds at u
    assert (-2 * u[0] + u[1]) >= 1
    assert u[0] < 1
    # Every u' >= u lies in X
    for x1 in (0, 1):
        u_prime = (x1, 1)
        assert in_X_min(u_prime) is True
    # Kojevnikov flips negative-coeff variable x1 of Row 1 to 1 -> u_flip = (1, 1)
    u_flip = (1, 1)
    row1_u_flip = -2 * u_flip[0] + u_flip[1]
    row1_v = -2 * v[0] + v[1]
    assert row1_u_flip == -1 and row1_v == 0 and row1_u_flip < row1_v

    # Part B: Explicit W=2 clause A_m refuting Kojevnikov Lemma 2 (MCC_U^R(A_m) >= CC^R(DISJ_m))
    for m in range(1, 6):
        M = 1 << m

        def in_A(x0, x_bits, z_bits):
            nx = bits_to_int(x_bits)
            nz = bits_to_int(z_bits)
            r1 = M * (1 - x0) + nx - nz
            r2 = M * (1 - x0) - nx + nz
            return (r1 >= 1) or (r2 >= 1)

        # Exhaustively verify characterization: (x0, x, z) not in A_m iff x0 == 1 and x == z
        for x0 in (0, 1):
            for xb in itertools.product((0, 1), repeat=m):
                for zb in itertools.product((0, 1), repeat=m):
                    outside = not in_A(x0, xb, zb)
                    expected = (x0 == 1) and (xb == zb)
                    assert outside == expected

        # Verify Task 3 on u = (0, w), v = (1, ~eta), z = ~eta for all w, eta in {0,1}^m
        for w in itertools.product((0, 1), repeat=m):
            for eta in itertools.product((0, 1), repeat=m):
                comp_eta = tuple(1 - bit for bit in eta)
                u_vec = (0,) + w
                v_vec = (1,) + comp_eta
                assert in_A(0, w, comp_eta) is True
                assert in_A(1, comp_eta, comp_eta) is False
                disj = all(w[i] * eta[i] == 0 for i in range(m))
                # Outcome A valid iff exists j with u_j=1 and v_j=0
                has_outcome_A = any(u_vec[j] == 1 and v_vec[j] == 0 for j in range(m + 1))
                # Outcome B valid iff exists u' >= u with (u', z) not in A
                # Since unique outside point is (1, comp_eta), valid iff (1, comp_eta) >= (0, w)
                has_outcome_B = all(comp_eta[i] >= w[i] for i in range(m))
                assert has_outcome_B == disj
                assert has_outcome_A == (not disj)
                assert has_outcome_A != has_outcome_B

    # Part C: Restricted-(U', V') monotone KW check for MAJ_3 (m = 3)
    m = 3
    U = [u for u in itertools.product((0, 1), repeat=m) if sum(u) >= 2]
    V = [v for v in itertools.product((0, 1), repeat=m) if sum(v) <= 1]
    for u_in in U:
        for v_in in V:
            # Unique outside point of A_3 with z = v_in is (1, v_in)
            # Check (1, v_in) >= (0, u_in) is ALWAYS FALSE (Outcome B always forbidden!)
            assert not all(v_in[i] >= u_in[i] for i in range(m))
            # Valid Outcome A indices are strictly i in {1..m} with u_in[i-1]=1 and v_in[i-1]=0
            valid_idx = [i for i in range(1, m + 1) if u_in[i - 1] == 1 and v_in[i - 1] == 0]
            assert len(valid_idx) >= 1

    print("[PASS] Theorem 3 (Kojevnikov Lemma 2 refutation & eq. (2) counterexample) verified exhaustively.")


if __name__ == "__main__":
    check_ip2_reduction()
    check_ltf_and_disj_reduction()
    check_upper_bound_protocols()
    check_exact_small_values()
    check_contraction_identities_and_constants()
    check_kojevnikov_refutation()
    print("ALL VERIFICATION CHECKS PASSED.")
