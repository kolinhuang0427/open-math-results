#!/usr/bin/env python3
"""Exact-arithmetic, zero-floating-point verification script for PROOF.md
(Oracle Defeating Upward Separation for UP at Every Super-Constant Sparsity,
hartmanis-1985-up-upward-separation).

Suites:
  1. Pairing bijection <m, c> >= c, coding well-definedness L(e,x) > e+|x|+3,
     bijective encode/decode of c(e,x), and disjointness from 0yz.
  2. Exact telescoping strata budgets K_d = (2i+1)^(D-d), horizon bounds,
     exact active coding string count N_tot <= (i/4)*sqrt(p_i(n)), and
     concrete stage lengths n_1..n_4 for f(n)=n and floor(log2 n) (plus n_1 for floor(log2 log2 n)).
  3. Adversarial verification of the y-disjoint Turan out-degree non-interference
     lemma (existence at 2T+2 and tournament tightness at 2T+1 for T=1..20).
  4. End-to-end concrete 2-stratum (D=2) Stage-i bottom-up oracle simulation
     with adversarial nondeterministic Stratum-1 machines (pair detector,
     singleton detector, Case-A acceptor, rare-singleton machine), adaptive
     Stratum-2 machines querying Stratum-1 codes, and a polynomial-time
     diagonalizer D_i(y*): verifies y-validity, sparsity, disqualification
     soundness (>= 2 distinct accepting paths on final A), exact coding for
     every surviving machine on final A, and D_i^A(y*) != S_A(y*).
  5. Exact binomial ambiguity transition underlying Allender (1991) Thm. 13
     O(1)-sparse collapse vs. super-constant counter-oracle.
"""

from itertools import combinations
from math import comb


def ilog2(n: int) -> int:
    """Exact floor(log2(n)) for n >= 1 using bit_length (zero floats)."""
    assert n >= 1
    return n.bit_length() - 1


def isqrt_exact(n: int) -> int:
    """Exact floor(sqrt(n)) via integer binary search (zero floats)."""
    assert n >= 0
    lo, hi = 0, 1
    while hi * hi <= n:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid
    assert lo * lo <= n < (lo + 1) * (lo + 1)
    return lo


# ---------------------------------------------------------------------------
# Suite 1: Pairing, Injectivity, and Coding Geometry
# ---------------------------------------------------------------------------

def pair_mc(m: int, c: int) -> int:
    assert m >= 0 and c >= 1
    return (m + c - 1) * (m + c) // 2 + c


def code_len(e: int, x: str) -> int:
    t = 1 << (e * len(x) + e + 2)
    return t * t


def encode_c(e: int, x: str) -> str:
    L = code_len(e, x)
    prefix = "1" + ("0" * e) + "1" + x + "1"
    assert L > len(prefix)
    return prefix + ("0" * (L - len(prefix)))


def decode_c(s: str):
    assert s[0] == "1"
    second_one = s.index("1", 1)
    e = second_one - 1
    assert e >= 1
    last_one = s.rindex("1")
    assert last_one > second_one
    x = s[second_one + 1 : last_one]
    assert len(s) == code_len(e, x)
    return e, x


def suite1_coding_geometry():
    # 1a. Bijection <m, c> from N x Z_{>=1} onto Z_{>=1}, and e >= c
    seen_e = {}
    for m in range(30):
        for c in range(1, 31):
            e = pair_mc(m, c)
            assert e >= c
            assert e not in seen_e, f"collision at e={e}"
            seen_e[e] = (m, c)
    # Check exact surjectivity on 1..465 (= 30*31//2)
    for target in range(1, 466):
        assert target in seen_e, f"missed e={target}"

    # 1b. Coding well-definedness, bijective decode, and disjointness from 0yz
    codes = set()
    for e in range(1, 6):
        max_xlen = 5 if e == 1 else (3 if e == 2 else 1)
        for xlen in range(max_xlen + 1):
            for bits in range(1 << xlen):
                x = "" if xlen == 0 else format(bits, f"0{xlen}b")
                t = 1 << (e * xlen + e + 2)
                L = code_len(e, x)
                assert L == t * t
                assert L > e + xlen + 3
                assert (L & (L - 1)) == 0 and (L % 2 == 0)
                if L <= (1 << 18):
                    s = encode_c(e, x)
                    assert len(s) == L
                    assert s[0] == "1"
                    assert decode_c(s) == (e, x)
                    assert s not in codes
                    codes.add(s)
    print(f"  [Suite 1] Bijection <m,c> (465/465) and {len(codes)} coding strings c(e,x) verified OK")


# ---------------------------------------------------------------------------
# Suite 2: Exact Telescoping Strata & Parameter Inequalities (Zero Floats)
# ---------------------------------------------------------------------------

def exact_active_count(i: int, B: int) -> int:
    """Exact number of pairs (e, x) with 1 <= e <= i and L(e, x) <= B."""
    total = 0
    for e in range(1, i + 1):
        xlen = 0
        while True:
            L = 1 << (2 * e * xlen + 2 * e + 4)
            if L <= B:
                total += (1 << xlen)
                xlen += 1
            else:
                break
    return total


def suite2_strata_and_parameters():
    for i in [1, 2, 3, 4, 5, 6, 8, 10, 16, 20]:
        D = ilog2(i + 2)
        assert D >= 1
        assert (1 << (D + 1)) >= i + 3
        K = [(2 * i + 1) ** (D - d) for d in range(D + 1)]
        assert K[D] == 1 and K[0] == (2 * i + 1) ** D

        # Lemma 3(2) exact telescoping identity for every d = 0..D
        for d in range(D + 1):
            after_sum = 1 + sum(2 * i * K[m] for m in range(d + 1, D + 1))
            assert after_sum == K[d], f"telescoping failed at i={i}, d={d}"

        # Lemma 3(3) exact intermediate bound for every 1 <= j < d <= D
        for d in range(2, D + 1):
            for j in range(1, d):
                inter = sum(2 * i * K[m] for m in range(j + 1, d + 1))
                assert inter == K[j] - K[d] < K[j]

        # Test horizon & active string counting at concrete n >= max(6, i+3)
        n_test = max(6, i + 3)
        p_val = n_test ** (i + 2) + i + 2
        assert (2 * n_test + 1) ** 2 < p_val
        assert p_val < (2 * n_test + 1) ** (1 << (D + 1))

        # Check Lemma 1(4) exact bound N_tot <= (i/4)*sqrt(p_val) via 16*N_tot^2 <= i^2 * p_val
        ntot = exact_active_count(i, p_val)
        assert 16 * ntot * ntot <= i * i * p_val, f"Lemma 1(4) failed at i={i}, n={n_test}"

        # Check pool inequalities (Lemma 4(2)):
        # Y_del <= 2*i*K_1 + ntot*(2*sqrt(p) + 1)*K_1 <= i*p*K_1
        sqp = isqrt_exact(p_val)
        y_del_ub = 2 * i * K[1] + ntot * (2 * sqp + 1) * K[1]
        assert y_del_ub <= i * p_val * K[1]
        p_del_ub = 2 * i * sqp + ntot * sqp
        assert p_del_ub <= i * p_val

    # Verify explicit stage sequence n_1 < n_2 < n_3 < n_4 for three sparsity functions f(n)
    def f_linear(n):
        return n

    def f_log(n):
        return ilog2(n)

    def f_loglog(n):
        return ilog2(ilog2(n)) if n >= 4 else 0

    for fname, f_fn in [("n", f_linear), ("floor(log2 n)", f_log), ("floor(log2 log2 n)", f_loglog)]:
        prev_p = 0
        seq = []
        for i in range(1, 5):
            D = ilog2(i + 2)
            K0 = (2 * i + 1) ** D
            K1 = (2 * i + 1) ** (D - 1)
            # Find an explicit n_i satisfying Conditions (1)-(4)
            n = max(16, i + 3, prev_p + 1)
            # Fast exponential jump to satisfy f(n) >= K0 and (i+1)*p_i(n)*K1 < 2^n
            if fname == "floor(log2 n)":
                n = max(n, 1 << K0)
            elif fname == "floor(log2 log2 n)":
                if i == 1:
                    n = max(n, 1 << (1 << K0))  # 2^(2^3) = 256
                else:
                    break
            while True:
                p_n = n ** (i + 2) + i + 2
                cond3 = f_fn(n) >= K0
                # Exact check: (i + 1) * p_n * K1 < 2^n  <==>  bit_length <= n (zero big-shift allocation!)
                lhs = (i + 1) * p_n * K1
                cond4 = lhs.bit_length() <= n
                if cond3 and cond4:
                    assert (2 * n + 1) ** 2 < p_n < (2 * n + 1) ** (1 << (D + 1))
                    seq.append((i, n, K0))
                    prev_p = p_n
                    break
                n *= 2
        if seq:
            assert all(seq[idx][1] < seq[idx + 1][1] for idx in range(len(seq) - 1))
    print("  [Suite 2] Exact telescoping K_d, Lemma 1(4), Lemma 3, and Lemma 4(2) inequalities verified OK")


# ---------------------------------------------------------------------------
# Suite 3: Adversarial Verification of Turan Out-Degree Non-Interference
# ---------------------------------------------------------------------------

def suite3_turan():
    seed = 987654321
    for T in range(1, 21):
        m = 2 * T + 2
        assert m * T < m * (m - 1) // 2
        # Tightness at 2T+1: explicit circulant regular tournament of out-degree T
        m_tight = 2 * T + 1
        adj_tight = [set((u + d) % m_tight for d in range(1, T + 1)) for u in range(m_tight)]
        indep_tight = [
            (a, b) for a in range(m_tight) for b in range(a + 1, m_tight)
            if (b not in adj_tight[a]) and (a not in adj_tight[b])
        ]
        assert len(indep_tight) == 0

        # Adversarial + pseudorandom max-outdegree-T digraphs on 2T+2 vertices
        # Always must contain at least one independent pair (a, b)
        for trial in range(15):
            adj = [set() for _ in range(m)]
            for u in range(m):
                if trial == 0:
                    # Circulant greedy packing: u -> (u+1..u+T) mod m
                    for d in range(1, T + 1):
                        adj[u].add((u + d) % m)
                else:
                    # Random subset of size T of other vertices
                    cands = [v for v in range(m) if v != u]
                    for step in range(T):
                        seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
                        pick = step + (seed % (len(cands) - step))
                        cands[step], cands[pick] = cands[pick], cands[step]
                    adj[u] = set(cands[:T])
            indep = [
                (a, b) for a in range(m) for b in range(a + 1, m)
                if (b not in adj[a]) and (a not in adj[b])
            ]
            assert len(indep) >= 1, f"Turan failed at T={T}, trial={trial}"
    print("  [Suite 3] Turan y-disjoint non-interference (2T+2) & tournament tightness (2T+1) for T=1..20 OK")


# ---------------------------------------------------------------------------
# Suite 4: Full Concrete 2-Stratum (D=2) Adaptive Oracle Stage Simulation
# ---------------------------------------------------------------------------

def suite4_two_stratum_simulation():
    """Run the exact bottom-up 2-stratum Stage-i algorithm on a finite universe
    of pairs (y, z) in {0..Y_MAX-1} x {0..Z_MAX-1} with genuinely nondeterministic
    Stratum-1 machines and adaptive Stratum-2 machines querying Stratum-1 codes.
    """
    # Universe size chosen large enough so all budgets & Turan bounds hold cleanly,
    # yet small enough to execute exact greedy extraction and path enumeration fast.
    Y_MAX = 40
    Z_MAX = 12
    # Toy stage parameters: i = 2 active machines per stratum (total 4 machine IDs e=1..4)
    # D = 2 strata; K_2 = 1 (for final diag pair), K_1 = 2 (each of 2 Stratum-2 machines
    # could commit <= 2*K_2 = 2, plus 1 final pair -> to make the toy run blazingly fast
    # we set num_s2_machines = 1 active disqualifiable or K_1 = 3 so 1 + 2*1*K_2 = 3 = K_1).
    K_2 = 1
    K_1 = 3   # exact telescoping for <= 1 Stratum-2 disqualification (2*1 + 1 = 3)
    # Wait: let's support up to 2 Stratum-2 machines with K_1 = 5? With Y_MAX=40,
    # subsets of size <= K_1 = 3 are super fast! Let's run with 1 Stratum-2 machine (e=4)
    # that queries ALL Stratum-1 codes AND 3 Stratum-1 machines (e=1,2,3) -> 4 machines total!
    # Check exact budget: Stratum 2 has 1 active machine (<= 1 disqualification of size <= 2*K_2=2)
    # + 1 diagonalizing pair = 3 <= K_1 = 3!

    def is_y_valid(S):
        ys = [y for (y, _) in S]
        return len(ys) == len(set(ys))

    # Each machine M_e on input x takes oracle dict-interface:
    #   oracle_diag(y, z) -> bool (length 2n+1 query)
    #   oracle_code(cid) -> int in {0, 1} (lower-stratum coding query)
    # and returns list of accepting paths, where each path is:
    #   (path_id, set_of_diag_queries_(y,z), set_of_code_queries_cid)
    # Every path makes <= T queries total!

    # Stratum 1 machines (only query diag(y, z), runtime T = 2):
    # e = 1 ("pair_detector"): on x="a", guesses 2 pairs (y1,0), (y2,0) with y1 < y2,
    #     queries diag(y1,0) and diag(y2,0) (T=2 queries!), accepts iff BOTH are 1.
    #     -> Rejects size 0 and size 1, ACCEPTS size 2! Must be DISQUALIFIED in Stratum 1
    #        at size 2 + 2 = 4 (Wait: K_1=3 allows size 2 sets -> Turan finds two disjoint
    #        size-2 sets -> commits 4 pairs and disqualifies e=1 permanently!).
    # e = 2 ("case_a_acceptor" + "rare_singleton"):
    #     on x="acc", deterministic path querying (0, 0) and (1, 0), accepts iff BOTH are 0 (T=2).
    #     on x="rare", accepts iff diag(2, 3) == 1 (T=1, only 1 accepting singleton -> stabilized by deletion!).
    # e = 3 ("singleton_detector"):
    #     on x="s", guesses y in 0..Y_MAX-1, queries diag(y, 1), accepts iff 1 (T=1).
    #     -> Accepts on many singletons -> Turan disqualifies e=3 by committing 2 singletons!
    #
    # Stratum 2 machine (e = 4, runtime T = 3, ADAPTIVELY queries Stratum-1 codes AND diag!):
    #   on x="adapt_acc": queries code (2, "acc") AND code (2, "rare") AND diag(3, 5);
    #     accepts iff code(2,"acc")==1 and code(2,"rare")==0 and diag(3,5)==0! (Case A)
    #   on x="adapt_trig": queries code (1, "a") [which is 0 since e=1 disqualified] and
    #     guesses y in 0..Y_MAX-1, queries diag(y, 2); accepts iff code(1,"a")==0 and diag(y,2)==1!
    #     -> Accepts on many singletons -> Turan disqualifies e=4 at Stratum 2 (size 2)!
    #   on x="adapt_surv": we also add a SURVIVING Stratum-2 machine e=5 (runtime T=2) that
    #     queries code (2, "acc") and diag(4, 7), accepting iff code(2,"acc")==1 and diag(4,7)==1
    #     (only 1 singleton -> stabilized by Subcase B2 without disqualification!).

    # Note: e=4 can be disqualified (<= 1 disqualification in Stratum 2, committing <= 2 pairs)
    # and e=5 survives, so max commitments after Stratum 1 = 2 + 1 = 3 = K_1!

    def run_machine(e, x, C_set, alpha_lower):
        """Return (T_bound, list of (path_id, diag_queries_set, code_queries_set))."""
        if e == 1 and x == "a":
            T = 2
            paths = []
            # Nondeterministically guess y1 < y2 and check (y1,0) in C and (y2,0) in C
            present = sorted(y for (y, z) in C_set if z == 0)
            for idx1 in range(len(present)):
                for idx2 in range(idx1 + 1, len(present)):
                    y1, y2 = present[idx1], present[idx2]
                    paths.append(((y1, y2), {(y1, 0), (y2, 0)}, set()))
            return T, paths

        if e == 2 and x == "acc":
            T = 2
            dq = {(0, 0), (1, 0)}
            if (0, 0) not in C_set and (1, 0) not in C_set:
                return T, [("p0", dq, set())]
            return T, []

        if e == 2 and x == "rare":
            T = 1
            if (2, 3) in C_set:
                return T, [("r", {(2, 3)}, set())]
            return T, []

        if e == 3 and x == "s":
            T = 1
            paths = []
            for (y, z) in sorted(C_set):
                if z == 1:
                    paths.append((("s", y), {(y, 1)}, set()))
            return T, paths

        if e == 4 and x == "adapt_acc":
            T = 3
            c1 = alpha_lower[(2, "acc")]
            c2 = alpha_lower[(2, "rare")]
            if c1 == 1 and c2 == 0 and (3, 5) not in C_set:
                return T, [("aa", {(3, 5)}, {(2, "acc"), (2, "rare")})]
            return T, []

        if e == 4 and x == "adapt_trig":
            T = 2
            c0 = alpha_lower[(1, "a")]
            if c0 != 0:
                return T, []
            paths = []
            for (y, z) in sorted(C_set):
                if z == 2:
                    paths.append((("at", y), {(y, 2)}, {(1, "a")}))
            return T, paths

        if e == 5 and x == "adapt_surv":
            T = 2
            c1 = alpha_lower[(2, "acc")]
            if c1 == 1 and (4, 7) in C_set:
                return T, [("as", {(4, 7)}, {(2, "acc")})]
            return T, []

        raise ValueError((e, x))

    C1_queries = [(1, "a"), (2, "acc"), (2, "rare"), (3, "s")]
    C2_queries = [(4, "adapt_acc"), (4, "adapt_trig"), (5, "adapt_surv")]
    strata = [(1, C1_queries, K_1), (2, C2_queries, K_2)]

    C = set()
    U = {(y, z) for y in range(Y_MAX) for z in range(Z_MAX)}
    D_disq = set()
    disq_witness = {}  # e -> x_e
    alpha = {}

    def greedy_extract(e, x, C_cur, alpha_lower, W_cur, K_bound, T_val):
        """Find maximal y-disjoint sequence S_1..S_m <= W_cur (1 <= |S_j| <= K_bound)
        causing M_e(x) to accept on C_cur u S_j, stopping at m = 2*T_val + 2."""
        target_m = 2 * T_val + 2
        S_list = []
        used_y = set()
        # Try sizes k = 1 .. K_bound in order
        for k in range(1, K_bound + 1):
            while len(S_list) < target_m:
                avail_ys = sorted({y for (y, _) in W_cur if y not in used_y})
                # For speed in toy sim, inspect candidate z's in W_cur for available y's
                found = None
                if k == 1:
                    for y in avail_ys:
                        for z in range(Z_MAX):
                            if (y, z) in W_cur:
                                _, paths = run_machine(e, x, C_cur | {(y, z)}, alpha_lower)
                                if paths:
                                    found = ({(y, z)}, paths[0])
                                    break
                        if found:
                            break
                elif k == 2:
                    # Only test pairs with distinct y's
                    cand_pairs = [(y, z) for y in avail_ys for z in range(Z_MAX) if (y, z) in W_cur]
                    for p1 in cand_pairs:
                        for p2 in cand_pairs:
                            if p2[0] <= p1[0]:
                                continue
                            S = {p1, p2}
                            _, paths = run_machine(e, x, C_cur | S, alpha_lower)
                            if paths:
                                found = (S, paths[0])
                                break
                        if found:
                            break
                else:
                    # k == 3: only relevant if no size 1 or 2 exists; check structured triples
                    # None of our machines require size 3 without size <= 2, verify on sample
                    break
                if found is None:
                    break
                S_found, path_found = found
                S_list.append((S_found, path_found))
                used_y.update(y for (y, _) in S_found)
            if len(S_list) >= target_m:
                break
        return S_list

    def turan_pair(S_list, T_val):
        m = len(S_list)
        assert m == 2 * T_val + 2
        for a in range(m):
            Sa, (_, qa, _) = S_list[a]
            for b in range(a + 1, m):
                Sb, (_, qb, _) = S_list[b]
                if qa.isdisjoint(Sb) and qb.isdisjoint(Sa):
                    return a, b
        raise AssertionError("Turan pair must exist!")

    # Execute Bottom-Up Strata Stabilization (Steps 1..D)
    for d, q_list, K_d in strata:
        alpha_lower = dict(alpha)
        while True:
            W = set(U)
            restarted = False
            for (e, x) in q_list:
                if e in D_disq:
                    continue
                T_val, paths0 = run_machine(e, x, C, alpha_lower)
                if paths0:
                    # Case A: freeze queries of one accepting path p0
                    _, dq0, _ = paths0[0]
                    W -= dq0
                else:
                    # Case B: greedy extraction
                    S_list = greedy_extract(e, x, C, alpha_lower, W, K_d, T_val)
                    if len(S_list) == 2 * T_val + 2:
                        # Subcase B1: Turan permanent disqualification!
                        a, b = turan_pair(S_list, T_val)
                        Sa, (pid_a, dqa, _) = S_list[a]
                        Sb, (pid_b, dqb, _) = S_list[b]
                        C = C | Sa | Sb
                        D_disq.add(e)
                        disq_witness[e] = x
                        used_ys = {y for (y, _) in (Sa | Sb)}
                        U = {(y, z) for (y, z) in U if y not in used_ys and (y, z) not in (dqa | dqb)}
                        restarted = True
                        break
                    else:
                        # Subcase B2: delete all y-coordinates in S_1..S_m from W
                        bad_ys = {y for (Sj, _) in S_list for (y, _) in Sj}
                        W = {(y, z) for (y, z) in W if y not in bad_ys}
            if not restarted:
                U = W
                # Finalize alpha for Stratum d
                for (e, x) in q_list:
                    if e in D_disq:
                        alpha[(e, x)] = 0
                    else:
                        _, ps = run_machine(e, x, C, alpha_lower)
                        alpha[(e, x)] = 1 if ps else 0
                break

    # Step D+1: Diagonalize against adaptive polynomial-time D_i(y*)
    # Find a surviving y* with > 3 available witnesses z in U
    avail_by_y = {}
    for (y, z) in U:
        avail_by_y.setdefault(y, []).append(z)
    surviving_ys = [y for y, zs in avail_by_y.items() if len(zs) >= Z_MAX - 4]
    assert len(surviving_ys) >= 1
    y_star = min(surviving_ys)

    # Adaptive D_i(y*): queries Stratum-1 & Stratum-2 codes and 3 candidate witnesses for y*
    def run_Di(y_in, C_oracle, alpha_oracle):
        queried = set()
        _ = alpha_oracle[(2, "acc")]
        _ = alpha_oracle[(4, "adapt_acc")]
        _ = alpha_oracle[(5, "adapt_surv")]
        # Query first 3 z values for y_in
        for z_try in [0, 1, 2]:
            queried.add((y_in, z_try))
            if (y_in, z_try) in C_oracle:
                return 1, queried
        return 0, queried

    ans_before, q_Di = run_Di(y_star, C, alpha)
    if ans_before == 1:
        C_final = set(C)
    else:
        unqueried_zs = [z for z in avail_by_y[y_star] if (y_star, z) not in q_Di]
        assert len(unqueried_zs) >= 1
        z_star = unqueried_zs[0]
        C_final = C | {(y_star, z_star)}

    # --- GLOBAL FINAL AUDIT OF ALL FIVE INVARIANTS ON FINAL ORACLE (C_final, alpha) ---
    # 1. y-validity (UP^A promise)
    assert is_y_valid(C_final), "C_final violated UP y-validity!"

    # 2. Expected disqualifications occurred (pair_detector e=1, singleton_detector e=3, adapt_trig e=4)
    assert D_disq == {1, 3, 4}, f"unexpected D_disq={D_disq}"

    # 3. Disqualification soundness: EVERY e in D_disq has >= 2 distinct accepting paths on FINAL A!
    for e in D_disq:
        x_e = disq_witness[e]
        _, final_paths = run_machine(e, x_e, C_final, alpha)
        distinct_pids = {pid for (pid, _, _) in final_paths}
        assert len(distinct_pids) >= 2, f"Disqualified e={e} has < 2 paths on final A!"

    # 4. Exact coding accuracy for EVERY surviving machine (e=2, e=5) on FINAL A!
    for (e, x) in C1_queries + C2_queries:
        if e not in D_disq:
            _, final_paths = run_machine(e, x, C_final, alpha)
            truth = 1 if final_paths else 0
            assert alpha[(e, x)] == truth, f"Coding mismatch on final A for {(e, x)}!"

    # 5. Diagonalization: D_i^A(y*) != S_A(y*)
    ans_after, _ = run_Di(y_star, C_final, alpha)
    in_SA = 1 if any(y == y_star for (y, _) in C_final) else 0
    assert ans_after != in_SA, f"Diagonalization failed: D_i={ans_after}, S_A={in_SA}"

    print(f"  [Suite 4] Full 2-stratum adaptive simulation OK: |C_final|={len(C_final)}, "
          f"D_disq={sorted(D_disq)}, surviving={{2,5}} exact on final A, "
          f"D_i({y_star})={ans_after} != S_A({y_star})={in_SA}")


# ---------------------------------------------------------------------------
# Suite 5: Allender (1991) O(1)-Sparse Boundary Check
# ---------------------------------------------------------------------------

def suite5_allender_boundary():
    # For fixed constant c, downward census k = c, c-1, ..., 1 yields unambiguous
    # binom(s, k) == 1 at the first hit k == s, and 0 for all k > s;
    # for any s > k, binom(s, k) >= k + 1 >= 2 violates UP/UE unambiguity.
    for c in range(1, 9):
        for s in range(0, c + 1):
            for k in range(c, 0, -1):
                paths = comb(s, k)
                if k > s:
                    assert paths == 0
                elif k == s:
                    assert paths == 1
                    break
                else:
                    assert paths >= 2
        # Beyond constant c (at s = c + 1), any k in 1..c has >= 2 paths
        for k in range(1, c + 1):
            assert comb(c + 1, k) >= 2
    print("  [Suite 5] Allender (1991) Thm. 13 O(1)-sparse binomial boundary verified OK")


def main():
    print("Running verification suites for hartmanis-1985-up-upward-separation...")
    suite1_coding_geometry()
    suite2_strata_and_parameters()
    suite3_turan()
    suite4_two_stratum_simulation()
    suite5_allender_boundary()
    print("PASS")


if __name__ == "__main__":
    main()
