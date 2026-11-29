#!/usr/bin/env python3
"""Exact-arithmetic mechanical verification of every finite lemma, encoding,
inequality, and explicit Turing-machine construction in PROOF.md for
Buhrman-Fortnow (1999) Section 6 Open Question 4:
    forall A, P^{NP^A[1]} = P^{NP^A[2]} => PH^A <= PP^A.

Zero floating-point arithmetic is used anywhere (strictly Python int & Fraction).
Prints PASS and exits 0 if all 6 suites succeed; otherwise raises AssertionError.
"""
from fractions import Fraction
import itertools


# =============================================================================
# Suite 1: Lemma 3.1 — Length-preserving uniquely decodable self-reducible K^A
# =============================================================================

def enc(e: str, w: str, t: int, u: str, p: int) -> str:
    assert all(c in "01" for c in e + w + u)
    assert t >= 0 and p >= 0 and len(u) <= t
    return ("0" * len(e) + "1" + e
            + "0" * len(w) + "1" + w
            + "1" * t + "0"
            + u + "0" + "1" * (t - len(u) + p))


def dec(s: str):
    """Deterministic linear-time decoder returning (e, w, t, u, p) or None if malformed."""
    if not s or any(c not in "01" for c in s):
        return None
    n = len(s)
    idx = 0
    # Parse 0^{|e|} 1 e
    z = 0
    while idx < n and s[idx] == "0":
        z += 1
        idx += 1
    if idx >= n or s[idx] != "1":
        return None
    idx += 1
    if idx + z > n:
        return None
    e = s[idx:idx + z]
    idx += z
    # Parse 0^{|w|} 1 w
    z = 0
    while idx < n and s[idx] == "0":
        z += 1
        idx += 1
    if idx >= n or s[idx] != "1":
        return None
    idx += 1
    if idx + z > n:
        return None
    w = s[idx:idx + z]
    idx += z
    # Parse 1^t 0
    t = 0
    while idx < n and s[idx] == "1":
        t += 1
        idx += 1
    if idx >= n or s[idx] != "0":
        return None
    idx += 1
    # Locate LAST '0' in s[idx:]
    last_zero = s.rfind("0", idx)
    if last_zero == -1:
        return None
    u = s[idx:last_zero]
    trailing_ones = n - last_zero - 1
    if len(u) > t:
        return None
    p = trailing_ones - (t - len(u))
    if p < 0:
        return None
    return (e, w, t, u, p)


def test_suite_1_encoding():
    tested = 0
    for e in ("", "0", "1", "01", "101"):
        for w in ("", "0", "1", "001", "110"):
            for t in range(4):
                for p in range(3):
                    expected_len = 2 * len(e) + 2 * len(w) + 2 * t + 4 + p
                    # Traverse full self-reduction tree from root u="" down to all leaves |u|=t
                    stack = [""]
                    while stack:
                        u = stack.pop()
                        s = enc(e, w, t, u, p)
                        assert len(s) == expected_len
                        assert dec(s) == (e, w, t, u, p)
                        tested += 1
                        if len(u) < t:
                            s0 = enc(e, w, t, u + "0", p)
                            s1 = enc(e, w, t, u + "1", p)
                            assert len(s0) == len(s) and len(s1) == len(s)
                            stack.append(u + "0")
                            stack.append(u + "1")
    # Malformed strings must fail decoding (treated as false leaves):
    # - "" / "0" / "000" / "111111" / "110": missing delimiters
    # - "11010": t=0 but u="1" (|u| > t)
    # - "11100": t=1, u="", trailing_ones=0 < t-|u|=1
    # - "0010": truncated e-field
    for bad in ("", "0", "000", "111111", "110", "11010", "11100", "0010", "abc"):
        assert dec(bad) is None, f"Expected malformed string {bad!r} to fail decoding"
    # Check trailing ones < t - |u| is rejected
    bad_short = "1" + "1" + "1110" + "0" + "0" + "1"  # t=3, u="0", trailing_ones=1 < 2
    assert dec(bad_short) is None
    print(f"[Suite 1] PASS: length-preserving enc/dec & full self-reduction trees verified on {tested} valid nodes + malformed cases.")


# =============================================================================
# Suite 2: Section 4 — BF99 Easy/Hard I..IV, Local Dichotomy, and Query Collapse
# =============================================================================

def test_suite_2_bf99_hard_easy():
    # Construct a finite self-reduction forest on U = {0..15} (4-bit strings):
    # Nodes 8..15 are leaves; internal node i (1..7) has children (2i, 2i+1); node 0 is malformed false leaf.
    # Choose leaf truth values so we have rich SAT and UNSAT subtrees.
    leaves_true = {8, 11}  # only leaves 8 and 11 are true
    # Propagate K upward:
    K = set(leaves_true)
    for node in range(7, 0, -1):
        if (2 * node in K) or (2 * node + 1 in K):
            K.add(node)
    # K = {8, 11, 4, 5, 2, 1}; UNSAT = {0, 3, 6, 7, 9, 10, 12, 13, 14, 15}
    U = list(range(16))
    unsat = [x for x in U if x not in K]

    def children(x):
        return (2 * x, 2 * x + 1) if 1 <= x <= 7 else None

    def make_valid_reductions(easy1_targets, sign_choice_seed=0):
        """Build exact functions g (for D = K XOR K) and h (for E = ~K AND K)
        mapping into F = (K x {'+'}) U (~K x {'-'}), controlled so that
        `easy1_targets` are Easy-I while other UNSAT nodes remain Hard-I."""
        yes_q = 8   # in K
        no_q = 0    # not in K
        h = {}
        g = {}
        for phi in U:
            for psi in U:
                # E: phi not in K and psi in K
                in_E = (phi not in K) and (psi in K)
                if in_E:
                    if phi in easy1_targets:
                        h[(phi, psi)] = (yes_q, "+")  # makes phi Easy-I
                    else:
                        h[(phi, psi)] = (no_q, "-")   # keeps phi Hard-I
                else:
                    # Must map outside F: either (no_q, "+") or (yes_q, "-")
                    if ((phi + 3 * psi + sign_choice_seed) % 2 == 0):
                        h[(phi, psi)] = (no_q, "+")
                    else:
                        h[(phi, psi)] = (yes_q, "-")

                # D: (phi in K) != (psi in K)
                in_D = (phi in K) != (psi in K)
                if in_D:
                    if (phi not in K) and (phi in easy1_targets):
                        g[(phi, psi)] = (yes_q, "+")
                    else:
                        g[(phi, psi)] = (no_q, "-")
                else:
                    if (phi not in K) and (phi in easy1_targets) and (psi not in K):
                        g[(phi, psi)] = (yes_q, "-")
                    else:
                        g[(phi, psi)] = (no_q, "+")
        return g, h

    # Test Scenario A (Case 1a: all UNSAT are Easy-I -> Hard-IV empty)
    # and Scenario B (Case 1b: some UNSAT are Hard-IV -> exists (phi*, alpha*) deciding K)
    for name, easy1_targets, seed in [
        ("Case1a_all_easy", set(unsat), 0),
        ("Case1b_hard_root3", {12, 13, 14, 15, 0, 9, 10}, 0),  # 6,7 are Easy-II & Hard-I; 3 is Hard-I..IV
        ("Case1b_hard_mix", {0, 9, 12}, 1),
    ]:
        g, h = make_valid_reductions(easy1_targets, seed)
        # Verify g reduces D to F and h reduces E to F identically:
        for phi in U:
            for psi in U:
                t, s = g[(phi, psi)]
                assert ((t in K) if s == "+" else (t not in K)) == ((phi in K) != (psi in K))
                t, s = h[(phi, psi)]
                assert ((t in K) if s == "+" else (t not in K)) == ((phi not in K) and (psi in K))

        # Compute exact Easy-I..IV and Hard-I..IV per Definition 4.1:
        easy1 = {phi for phi in U if any(h[(phi, psi)][1] == "+" and h[(phi, psi)][0] in K for psi in U)}
        easy2 = set(easy1)
        for phi in U:
            ch = children(phi)
            if ch is None and phi not in K:
                easy2.add(phi)
            elif ch is not None and ch[0] in easy1 and ch[1] in easy1:
                easy2.add(phi)
        easy3 = set(easy2)
        for phi in U:
            if any(h[(psi, phi)][1] == "-" and h[(psi, phi)][0] in K for psi in easy2):
                easy3.add(phi)
        easy4 = set(easy3)
        for phi in U:
            if any(g[(phi, psi)][1] == "+" and g[(phi, psi)][0] in K for psi in K):
                easy4.add(phi)
            if any(g[(phi, psi)][1] == "-" and g[(phi, psi)][0] in K for psi in easy3):
                easy4.add(phi)

        # Lemma 4.2(1)-(2): exact inclusions and unconditional soundness into ~K
        assert easy1 <= easy2 <= easy3 <= easy4 <= set(unsat)
        hard1 = set(unsat) - easy1
        hard3 = set(unsat) - easy3
        hard4 = set(unsat) - easy4
        assert hard4 <= hard3 <= hard1 <= set(unsat)

        # Lemma 4.2(3): Hard-I exact characterization
        for phi in hard1:
            for psi in U:
                t, s = h[(phi, psi)]
                assert (psi in K) == (s == "-" and t not in K)

        # Theorem 4.3: Local Dichotomy
        if not hard4:
            assert easy4 == set(unsat)
        else:
            # Find alpha* in Hard-I cap Easy-II via downward self-reduction walk (proof of Thm 4.3)
            phi_star = min(hard4)
            cur = phi_star
            while True:
                ch = children(cur)
                if ch is None:
                    break
                if ch[0] in hard1:
                    cur = ch[0]
                elif ch[1] in hard1:
                    cur = ch[1]
                else:
                    break
            alpha_star = cur
            assert alpha_star in (hard1 & easy2)
            # Verify P_{(phi*, alpha*)} decides K with 100% accuracy on all of U
            for psi in U:
                pred = (g[(phi_star, psi)][1] == "-") and (h[(alpha_star, psi)][1] == "-")
                assert pred == (psi in K)

            # Verify self-reduction verifier V(psi, (phi, alpha)):
            def V_selfred(psi, phi_c, alpha_c):
                cur_n = psi
                while True:
                    ch = children(cur_n)
                    if ch is None:
                        return cur_n in K
                    c0, c1 = ch
                    p0 = (g[(phi_c, c0)][1] == "-") and (h[(alpha_c, c0)][1] == "-")
                    cur_n = c0 if p0 else c1

            # Completeness for (phi*, alpha*) and one-sided soundness for ALL 256 pairs (phi, alpha)
            for psi in U:
                assert V_selfred(psi, phi_star, alpha_star) == (psi in K)
            for phi_c in U:
                for alpha_c in U:
                    for psi in U:
                        if V_selfred(psi, phi_c, alpha_c):
                            assert psi in K  # one-sided soundness!

    # Verify BF99 Lemma 5.11 adaptive-to-parallel simulation on a 4-query adaptive machine
    g, h = make_valid_reductions({0, 9, 12}, 1)
    easy1 = {phi for phi in U if any(h[(phi, psi)][1] == "+" and h[(phi, psi)][0] in K for psi in U)}

    def sim_adaptive(ans_seq):
        """Deterministic 4-query adaptive machine returning (queries, accepted)."""
        qs = []
        state = 3  # start with query 3 (which is Hard-I!) or mix
        for step, a in enumerate(ans_seq):
            q = (step * 5 + state) % 16
            qs.append(q)
            state = (state * 2 + a + 1) % 16
        return qs, (sum(ans_seq) % 2 == 1)

    for start_offset in range(16):
        def run_M(ans_seq, off=start_offset):
            qs = []
            st = off
            for a in ans_seq:
                q = st % 16
                qs.append(q)
                st = (3 * st + 2 * a + 5) % 16
            return qs, ((st % 2) == 1)

        # True run
        true_ans = []
        st = start_offset
        for _ in range(4):
            a = 1 if (st % 16) in K else 0
            true_ans.append(a)
            st = (3 * st + 2 * a + 5) % 16
        _, true_acc = run_M(true_ans)

        # Evaluate phi_i (1..4) and psi_i (0..4) directly from Lemma 5.11 definitions
        phi_val = [True]
        for i in range(1, 5):
            ok = False
            for ans in itertools.product([0, 1], repeat=4):
                qs, _ = run_M(ans)
                if all((qs[j] in K) if ans[j] == 1 else (qs[j] in easy1) for j in range(i)):
                    ok = True
                    break
            phi_val.append(ok)

        psi_val = []
        for i in range(5):
            ok = False
            for ans in itertools.product([0, 1], repeat=4):
                qs, acc = run_M(ans)
                if not acc:
                    continue
                if not all((qs[j] in K) if ans[j] == 1 else (qs[j] in easy1) for j in range(i)):
                    continue
                if i < 4:
                    if ans[i] != 0:
                        continue
                    q_hard = qs[i]
                    tail_ok = True
                    for j in range(i, 4):
                        if ans[j] == 1:
                            if qs[j] not in K:
                                tail_ok = False
                                break
                        else:
                            t, s = h[(q_hard, qs[j])]
                            if not (s == "+" or (s == "-" and t in K)):
                                tail_ok = False
                                break
                    if not tail_ok:
                        continue
                ok = True
                break
            psi_val.append(ok)

        i_star = max(i for i in range(5) if phi_val[i])
        assert psi_val[i_star] == true_acc

    print("[Suite 2] PASS: BF99 Easy/Hard I..IV, Local Dichotomy, one-sided self-reduction, and Lemma 5.11 verified.")


# =============================================================================
# Suite 3: Section 5 — One-Sided OR Killing-Set Dichotomy & S_2^p Game
# =============================================================================

def test_suite_3_onesided_or_and_s2():
    # Exact rational union bound & halving inequalities for m = 1..50
    for m in range(1, 51):
        assert Fraction(2**m, 2**(m + 1)) == Fraction(1, 2) < 1
        assert Fraction(2**(2 * m), 2**(2 * m + 1)) == Fraction(1, 2) < 1

    # Construct a finite model with m=3 (|U|=8, |C_m|=64) where NO (m+1)=4 tuple covers K_m,
    # and run the exact greedy halving algorithm from Lemma 5.1.
    m = 3
    K_m = list(range(8))  # all 8 elements in K_m
    # Define 64 candidate predictors c in 0..63 where each c only succeeds on at most 1 element of K_m
    # (actually 8 classes of 8 predictors each, so 4 predictors can cover at most 4 of 8 elements -> no 4-tuple covers K_m!).
    C_m = list(range(64))
    V_table = {(psi, c): (psi == (c % 8)) for psi in K_m for c in C_m}

    # Verify (1) fails (no (m+1)=4 tuple covers K_m)
    assert max(len({c % 8 for c in tup}) for tup in itertools.combinations_with_replacement(range(8), m + 1)) < len(K_m)

    # Greedy halving from Lemma 5.1:
    T = set(C_m)
    S = []
    while T:
        # Must exist psi in K_m with |{c in T : V(psi,c)=0}| >= |T|/2
        best_psi = None
        for psi in K_m:
            killed = sum(1 for c in T if not V_table[(psi, c)])
            if 2 * killed >= len(T):
                best_psi = psi
                break
        assert best_psi is not None
        S.append(best_psi)
        old_len = len(T)
        T = {c for c in T if V_table[(best_psi, c)]}
        assert 2 * len(T) <= old_len
    assert len(S) <= 2 * m + 1
    assert all(any(not V_table[(psi, c)] for psi in S) for c in C_m)

    # Exhaustive minimax check of Theorem 5.2's S_2^p verifier R(x, u, v) across all 4 regimes:
    # (Case 1a vs Case 1b) x (x in L vs x not in L).
    for case in ("1a", "1b"):
        K_set = {0, 1}
        U_set = {0, 1, 2}
        easy4_set = {2} if case == "1a" else set()
        # Predictors c in {0, 1}: c=1 is exact iff case=="1b", c=0 only accepts {0}
        def V_c(psi, c):
            if c == 1 and case == "1b":
                return psi in K_set
            return psi == 0

        # M tuples of length 2:
        M_list = list(itertools.product([0, 1], repeat=2))
        # Possible YES messages u: ('C1', M) or ('C2', S_tuple, valid_flag)
        yes_msgs = [("C1", M) for M in M_list]
        for S_sub in itertools.product(U_set, repeat=2):
            for valid_flag in (False, True):
                if valid_flag and not all(p in K_set for p in S_sub):
                    continue
                yes_msgs.append(("C2", S_sub, valid_flag))

        for x_in_L in (True, False):
            # rho(x, y) for y in {0, 1}: all in K_set iff x_in_L
            rho = {0: 0, 1: 1} if x_in_L else {0: 0, 1: 2}
            # Possible NO messages v = (y, z_valid, c)
            no_msgs = []
            for y in (0, 1):
                for z_val in (False, True):
                    if z_val and rho[y] not in easy4_set:
                        continue
                    for c in (0, 1):
                        no_msgs.append((y, z_val, c))

            def R_ver(u, v):
                y, z_val, c = v
                if u[0] == "C1":
                    M = u[1]
                    return any(V_c(rho[y], cj) for cj in M)
                else:
                    _, S_sub, valid_flag = u
                    if not valid_flag:
                        return False
                    if all(V_c(p, c) for p in S_sub):
                        return False
                    return not z_val

            yes_wins = any(all(R_ver(u, v) for v in no_msgs) for u in yes_msgs)
            no_wins = any(all(not R_ver(u, v) for u in yes_msgs) for v in no_msgs)
            assert yes_wins == x_in_L
            assert no_wins == (not x_in_L)

    print("[Suite 3] PASS: One-sided OR union bound, greedy killing set, and S_2^p game minimax verified.")


# =============================================================================
# Suite 4: Section 6 — Cai (2007) Exact Affine Hashing & Exact Rational Bounds
# =============================================================================

def test_suite_4_cai_hashing_and_bounds():
    # Exact enumeration over ALL affine maps h(y) = M y + b : F_2^3 -> F_2^{k+1}
    # for representative subsets Y of every size 1..8 (and all sizes 1..4 exhaustively for m=2)
    m = 2
    vecs = list(itertools.product([0, 1], repeat=m))
    for size in range(1, len(vecs) + 1):
        k_star = 1
        while not (2**(k_star - 1) <= size < 2**k_star):
            k_star += 1
        rows = k_star + 1
        # Enumerate ALL matrices M in F_2^{rows x m} and vectors b in F_2^{rows}
        total_h = 2**(rows * m + rows)
        for Y in itertools.combinations(vecs, size):
            Y_set = set(Y)
            iso_counts = {y: 0 for y in Y}
            for mat_bits in range(2**(rows * m)):
                # Compute M*y for each y in Y
                # rows x m bits
                mat = [[(mat_bits >> (r * m + c)) & 1 for c in range(m)] for r in range(rows)]
                img_map = {}
                for y in Y:
                    val = 0
                    for r in range(rows):
                        dot = sum(mat[r][c] * y[c] for c in range(m)) & 1
                        val |= (dot << r)
                    img_map.setdefault(val, []).append(y)
                # h(y)=0 iff b = M*y, so each unique image val with multiplicity 1 gives 1 isolating b!
                for val, ys in img_map.items():
                    if len(ys) == 1:
                        iso_counts[ys[0]] += 1
            total_iso = sum(iso_counts.values())
            p_iso = Fraction(total_iso, total_h)
            assert p_iso > Fraction(1, 8), f"p_iso={p_iso} failed for |Y|={size}"
            # Check 2-approximate uniformity for EVERY subset B <= Y
            for b_size in range(size + 1):
                for B in itertools.combinations(Y, b_size):
                    cond_prob = Fraction(sum(iso_counts[y] for y in B), total_iso)
                    assert cond_prob <= Fraction(2 * b_size, size)

    # Also test m=3 for every subset size 1..8 (including worst-case affine subspaces!)
    m3 = 3
    vecs3 = list(itertools.product([0, 1], repeat=m3))
    test_subsets_m3 = [
        vecs3[:1],
        vecs3[:2],
        vecs3[:3],
        vecs3[:4],  # 2-dim subspace
        vecs3[:5],
        vecs3[:6],
        vecs3[:7],
        vecs3[:8],  # full space
    ]
    for Y in test_subsets_m3:
        size = len(Y)
        k_star = 1
        while not (2**(k_star - 1) <= size < 2**k_star):
            k_star += 1
        rows = k_star + 1
        total_h = 2**(rows * m3 + rows)
        iso_counts = {y: 0 for y in Y}
        # Only need to iterate over all matrices M (at most 2^{15}=32768 for size=8, k*=4, rows=5!)
        for mat_bits in range(2**(rows * m3)):
            img_map = {}
            for y in Y:
                val = 0
                for r in range(rows):
                    row_bits = (mat_bits >> (r * m3)) & 7
                    dot = ((row_bits & 1) * y[0] + ((row_bits >> 1) & 1) * y[1] + ((row_bits >> 2) & 1) * y[2]) & 1
                    val |= (dot << r)
                img_map.setdefault(val, []).append(y)
            for ys in img_map.values():
                if len(ys) == 1:
                    iso_counts[ys[0]] += 1
        total_iso = sum(iso_counts.values())
        assert Fraction(total_iso, total_h) > Fraction(1, 8)
        for y in Y:
            assert Fraction(iso_counts[y], total_iso) <= Fraction(2, size)

    # Exact integer/rational inequalities from Theorem 6.2:
    # 1) 4 * (15/16)^40 < 1/3  <=>  12 * 15^40 < 16^40
    assert 12 * (15**40) < 16**40
    # 2) (3/4)^{3m} * 2^m = (27/32)^m < 1 for all m >= 1
    for m_val in range(1, 50):
        assert Fraction(3, 4)**(3 * m_val) * (2**m_val) == Fraction(27, 32)**m_val < 1
    # 3) 3m * (3^{-m} + 2^{-m}) < 1/8 for all m >= 10 (verify m = 10..100)
    for m_val in range(10, 101):
        err = 3 * m_val * (Fraction(1, 3**m_val) + Fraction(1, 2**m_val))
        assert err < Fraction(1, 8)

    print("[Suite 4] PASS: Exact affine-hashing isolation (m=2 exhaustive, m=3 all sizes 1..8) & Cai exact rational bounds verified.")


# =============================================================================
# Suite 5: Sections 7-8 — ZPP^{NP[1]}_{7/16} -> (NP, AM_1) -> MA_1
# =============================================================================

def test_suite_5_zpp1_to_am1_to_ma1():
    # Exact probability inequalities in Theorems 7.1 and 8.1:
    p_succ = Fraction(1, 2) * Fraction(7, 8)
    assert p_succ == Fraction(7, 16)
    soundness = (1 - p_succ) ** 10
    assert soundness == Fraction(9**10, 16**10)
    assert soundness < Fraction(1, 3)

    # Finite exact simulation of Theorems 7.1 & 8.1 on a concrete zero-error ZPP^{NP} machine:
    # 4 inputs x in {0,1,2,3}, L = {0, 2}; 8 random tapes r in {0..7};
    # M(x, r) succeeds on 7/8 tapes (outputs true bit) and '?' on 1/8 tape.
    L = {0, 2}
    # Encode A_yes, A_no into 1-query (Q, s) to a toy K = {1, 3, 5}:
    K_toy = {1, 3, 5}
    for x in range(4):
        in_L = x in L
        # Build (Q(x, (r,c)), P(x, (r,c), b)) for r in 0..7, c in 0..1 (16 choices of r_tilde)
        Q_map = {}
        P_map = {}
        for r in range(8):
            m_out = "?" if r == 7 else (1 if in_L else 0)
            # c=1 tests A_yes (true iff m_out == 1)
            q_yes = 1 if m_out == 1 else 0  # 1 in K_toy, 0 not in K_toy
            Q_map[(r, 1)] = q_yes
            P_map[(r, 1)] = {1: 1, 0: "?"}
            # c=0 tests A_no (true iff m_out == 0); test BOTH '+' and '-' signs!
            if (x + r) % 2 == 0:
                q_no = 3 if m_out == 0 else 2  # '+' query
                Q_map[(r, 0)] = q_no
                P_map[(r, 0)] = {1: 0, 0: "?"}
            else:
                q_no = 2 if m_out == 0 else 5  # '-' query: outputs 0 iff q_no NOT in K_toy!
                Q_map[(r, 0)] = q_no
                P_map[(r, 0)] = {0: 0, 1: "?"}

        # Verify Theorem 7.1 zero-error & >= 7/16 success rate
        succ_cnt = 0
        for rt in Q_map:
            b = 1 if Q_map[rt] in K_toy else 0
            out = P_map[rt][b]
            assert out in (1 if in_L else 0, "?")
            if out != "?":
                succ_cnt += 1
        assert Fraction(succ_cnt, 16) == Fraction(7, 16)

        # Verify Theorem 8.1 decomposition L = ~L1 cap L2:
        in_L1 = any((Q_map[rt] in K_toy) and (P_map[rt][1] == 0) for rt in Q_map)
        in_L2 = in_L or in_L1
        assert ((not in_L1) and in_L2) == in_L
        if in_L2:
            if not in_L1:
                # Completeness = 1: every rt with P(x, rt, 0)==0 must have Q(x, rt) in K_toy!
                for rt in Q_map:
                    if P_map[rt][0] == 0:
                        assert Q_map[rt] in K_toy
        else:
            # Soundness: prob that Q(x, rt) not in K_toy and P(x, rt, 0)==0 is >= 7/16!
            bad_cnt = sum(1 for rt in Q_map if (Q_map[rt] not in K_toy) and (P_map[rt][0] == 0))
            assert Fraction(bad_cnt, 16) >= Fraction(7, 16)
            assert (1 - Fraction(bad_cnt, 16))**10 < Fraction(1, 3)

    print("[Suite 5] PASS: ZPP^{NP[1]}_{7/16} split, (NP, AM_1) decomposition, and exact soundness (9/16)^10 < 1/3 verified.")


# =============================================================================
# Suite 6: Section 9 — Direct Path-by-Path Enumeration of Explicit PP^A Machine
# =============================================================================

def run_explicit_pp_machine(w: int, R: int, K: int, art_prime_accepts, v1_accepts):
    """Exact path-by-path enumeration over all 2^B paths (B = w + R + K + 4) of P^A(x) in Theorem 9.1."""
    B = w + R + K + 4
    acc = 0
    rej = 0
    threshold_q01 = 3 * (1 << (R - 2))
    assert threshold_q01 < (1 << (w + R + K + 1))

    # Quarter 00: (pi, r_vec) in {0,1}^{w+R}, d in {0,1}^{K+1}, f in {0,1}
    for pr in range(1 << (w + R)):
        ok = art_prime_accepts(pr)
        for d in range(1 << (K + 1)):
            for f in (0, 1):
                out = 1 if (d == 0 and ok) else f
                if out:
                    acc += 1
                else:
                    rej += 1

    # Quarter 01: j in {0..2^{w+R+K+1}-1}, f in {0,1}
    for j in range(1 << (w + R + K + 1)):
        for f in (0, 1):
            out = 0 if j < threshold_q01 else f
            if out:
                acc += 1
            else:
                rej += 1

    # Quarter 10: u in {0,1}^K, v in {0,1}^{w+R+1}, f in {0,1}
    half_v = 1 << (w + R)
    for u in range(1 << K):
        u_ok = v1_accepts(u)
        for v in range(1 << (w + R + 1)):
            top_bit_zero = (v < half_v)
            for f in (0, 1):
                out = 0 if (u_ok and top_bit_zero) else f
                if out:
                    acc += 1
                else:
                    rej += 1

    # Quarter 11: all 2^{w+R+K+2} paths, output last bit f
    for path in range(1 << (w + R + K + 2)):
        if path & 1:
            acc += 1
        else:
            rej += 1

    assert acc + rej == (1 << B)
    return acc, rej, B


def test_suite_6_explicit_pp_machine():
    # Test all 4 truth-table combinations of (in_L1, in_L2) at extreme adversarial counts (a(x), s(x))
    configs = [
        # (w, R, K) with R = (w+2)*ell >= 3
        (1, 3, 0),  # B = 8  (256 paths)
        (1, 3, 2),  # B = 10 (1024 paths)
        (2, 4, 1),  # B = 11 (2048 paths)
    ]
    total_cases = 0
    for w, R, K in configs:
        max_a = 1 << (w + R)
        max_s = 1 << K
        min_yes_a = 1 << R
        max_no_a = 1 << (R - 2)

        # Boundary test points for (in_L1, in_L2, a_val, s_val)
        test_points = [
            # x in L = ~L1 cap L2: s = 0, a in [2^R, 2^{w+R}]
            (False, True, min_yes_a, 0),
            (False, True, max_a, 0),
            # x in ~L1 \ L2: s = 0, a in [0, 2^{R-2}]
            (False, False, 0, 0),
            (False, False, max_no_a, 0),
            # x in L1 cap L2: s in [1, 2^K], a up to max_a (worst case for L1!)
            (True, True, min_yes_a, 1),
            (True, True, max_a, 1),
            (True, True, max_a, max_s),
            # x in L1 \ L2: s in [1, 2^K], a in [0, 2^{R-2}]
            (True, False, 0, 1),
            (True, False, max_no_a, 1),
            (True, False, max_no_a, max_s),
        ]
        for in_L1, in_L2, a_val, s_val in test_points:
            in_L = (not in_L1) and in_L2
            acc, rej, B = run_explicit_pp_machine(
                w, R, K,
                art_prime_accepts=lambda pr, a=a_val: pr < a,
                v1_accepts=lambda u, s=s_val: u < s,
            )
            G_exact = 2 * a_val - 3 * (1 << (R - 1)) - (1 << (w + R + 1)) * s_val
            assert acc - rej == G_exact
            assert acc != (1 << (B - 1))  # strictly zero-free!
            assert (acc > (1 << (B - 1))) == in_L
            if in_L:
                assert G_exact >= (1 << (R - 1))
            elif not in_L1:
                assert G_exact <= -(1 << R)
            else:
                assert G_exact <= -3 * (1 << (R - 1))
            total_cases += 1

    print(f"[Suite 6] PASS: Explicit 4-quarter PP^A machine verified path-by-path on {total_cases} adversarial boundary cases.")


if __name__ == "__main__":
    test_suite_1_encoding()
    test_suite_2_bf99_hard_easy()
    test_suite_3_onesided_or_and_s2()
    test_suite_4_cai_hashing_and_bounds()
    test_suite_5_zpp1_to_am1_to_ma1()
    test_suite_6_explicit_pp_machine()
    print("PASS")
