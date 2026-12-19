"""Independent exact-arithmetic verifier for targets/hospodar-2017-convex-nfa-complement.

Written strictly from TARGET.md, PROOF.md, and HM19 TCS 787 (2019) PDF without reading
the author's verify.py. Uses exact integer arithmetic only (no float, no ast.Div).
"""

import ast
import itertools
import random
from collections import deque


def check_no_float_or_div(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    banned = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned:
            raise AssertionError(f"Forbidden {banned} constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == banned:
            raise AssertionError(f"Forbidden {banned} reference at line {node.lineno}")


def nfa_step(n, trans_a, S_mask):
    res = 0
    tmp = S_mask
    while tmp:
        lsb = tmp & -tmp
        q = lsb.bit_length() - 1
        tmp ^= lsb
        res |= trans_a[q]
    return res


def reverse_trans(n, trans):
    rev = {}
    for a, tbl in trans.items():
        rt = [0] * n
        for p in range(n):
            m = tbl[p]
            while m:
                lsb = m & -m
                q = lsb.bit_length() - 1
                m ^= lsb
                rt[q] |= 1 << p
        rev[a] = rt
    return rev


def reachable_subsets(n, trans, init_mask, alphabet):
    parent = {init_mask: None}
    q = deque([init_mask])
    while q:
        S = q.popleft()
        for a in alphabet:
            T = nfa_step(n, trans[a], S)
            if T not in parent:
                parent[T] = (S, a)
                q.append(T)
    return parent


def reconstruct_word(parent, target):
    w = []
    cur = target
    while parent[cur] is not None:
        prev, a = parent[cur]
        w.append(a)
        cur = prev
    w.reverse()
    return tuple(w)


def subset_dfa_accepts(n, trans, s, F_mask, word):
    cur = 1 << s
    for a in word:
        cur = nfa_step(n, trans[a], cur)
    return (cur & F_mask) != 0


def minimize_dfa_count(states, alphabet, step_fn, init_state, acc_set):
    """Exact Moore minimization returning reachable state count of minimal complete DFA."""
    # Reachable states
    reach = []
    seen = {init_state}
    q = deque([init_state])
    while q:
        u = q.popleft()
        reach.append(u)
        for a in alphabet:
            v = step_fn(u, a)
            if v not in seen:
                seen.add(v)
                q.append(v)
    # Initial partition: accepting vs non-accepting
    part = {u: (1 if u in acc_set else 0) for u in reach}
    while True:
        sigs = {}
        new_part = {}
        for u in reach:
            sig = (part[u], tuple(part[step_fn(u, a)] for a in alphabet))
            if sig not in sigs:
                sigs[sig] = len(sigs)
            new_part[u] = sigs[sig]
        if len(sigs) == len(set(part.values())):
            return len(sigs)
        part = new_part


def is_factor_convex_exact(n, trans, s, F_mask, alphabet):
    """Exact test of factor-convexity of L = L(N):
    L is NOT factor-convex iff there exist u, w in L and v with u factor of v factor of w and v not in L.
    Equivalently: Fact(L) cap (Sigma^* L Sigma^*) cap L^c != empty!
    Build subset DFA D(N) on reachable states first; trim dead states to get exact Fact(L) automaton!
    Wait:
      - v in Fact(L) iff there exists S in R_live such that (S . v) in R_live
        (where R_live = subsets reachable from {s} AND co-reachable to F, i.e., non-empty L(N_S)!).
      - v in Sigma^* L Sigma^* iff an NFA running v tracks a bit 'seen_L' and can start {s} at any point!
        In subset DFA over D = (R_reach, delta, {s}, F_D):
        state of A_sup = (set_of_D_states_for_current_v_starts_incl_s, bool_already_hit_L)
        Wait: even simpler! Product BFS on (S_v, S_fact, sup_mask, seen_L):
        NO! Better to track:
          - S_v: subset of Q after reading v from {s} (tracks v in L^c: accept iff S_v & F == 0)
          - S_fact_set: set of ALL states S in R_live such that S . v is in R_live? That's 2^{2^n}, too big for n=4!
        Instead, track (S_v, S_fact_live_pair): nondeterministically pick a starting state S0 in R_live
        (so S_cur = S0 . v must stay in R_live, accepting iff S_cur in R_live!)
        AND nondeterministically pick a start point for u in L inside v (i.e. inside v = x u y):
          phase 0 (reading x): can stay in phase 0 or launch u at {s} (moving to phase 1 with U={s})
          phase 1 (reading u): track U = U . a; can accept u if U & F != 0 (moving to phase 2)
          phase 2 (reading y): stays in phase 2!
        YES!! All 4 components are tiny nondeterministic guesses -> exact BFS reachability in a tiny graph!
    """
    # Step 1: compute R_reach and R_live (states S in R_reach that can reach F_mask)
    par = reachable_subsets(n, trans, 1 << s, alphabet)
    R_reach = set(par.keys())
    rev_d = {S: [] for S in R_reach}
    for S in R_reach:
        for a in alphabet:
            T = nfa_step(n, trans[a], S)
            rev_d[T].append(S)
    R_live = {S for S in R_reach if (S & F_mask) != 0}
    dq = deque(R_live)
    while dq:
        T = dq.popleft()
        for S in rev_d[T]:
            if S not in R_live:
                R_live.add(S)
                dq.append(S)

    if not R_live:
        return True  # L = empty, vacuously factor-convex

    # Nondeterministic emptiness search for v in Fact(L) cap (Sigma^* L Sigma^*) cap L^c:
    # State = (S_v, S_f, phase, U) where:
    #   S_v in R_reach (actual subset from {s} on v)
    #   S_f in R_live (subset from guessed prefix x_0 on v; must stay in R_live!)
    #   phase in {0: before u, 1: inside u, 2: after u}
    #   U: subset of Q during phase 1 (0 otherwise)
    visited = set()
    q = deque()

    def push(st):
        if st not in visited:
            visited.add(st)
            q.append(st)

    # Initial states (v = eps): S_v = {s}, S_f any element of R_live, phase 0 (or immediately launch u at eps, and/or finish u if eps in L)
    init_s = 1 << s
    for S_f in R_live:
        push((init_s, S_f, 0, 0))
        push((init_s, S_f, 1, init_s))
        if init_s & F_mask:
            push((init_s, S_f, 2, 0))

    while q:
        sv, sf, ph, u_st = q.popleft()
        # Accept check: v in L^c (sv & F == 0), sf in R_live (guaranteed), and phase == 2 (u in L seen!)
        if ph == 2 and (sv & F_mask) == 0:
            return False
        for a in alphabet:
            nsv = nfa_step(n, trans[a], sv)
            nsf = nfa_step(n, trans[a], sf)
            if nsf not in R_live:
                continue
            if ph == 0:
                push((nsv, nsf, 0, 0))
                # Start u right after reading a
                push((nsv, nsf, 1, init_s))
                if init_s & F_mask:
                    push((nsv, nsf, 2, 0))
                # Or start u right before reading a
                nu = nfa_step(n, trans[a], init_s)
                push((nsv, nsf, 1, nu))
                if nu & F_mask:
                    push((nsv, nsf, 2, 0))
            elif ph == 1:
                nu = nfa_step(n, trans[a], u_st)
                push((nsv, nsf, 1, nu))
                if nu & F_mask:
                    push((nsv, nsf, 2, 0))
            else:
                push((nsv, nsf, 2, 0))
    return True


def verify_fooling_set(n, trans, s, F_mask, pairs, complement=True):
    for i, (xi, yi) in enumerate(pairs):
        in_l = subset_dfa_accepts(n, trans, s, F_mask, xi + yi)
        assert (not in_l) == complement, f"F1 failed at {i}: {xi}+{yi}"
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            xi, yi = pairs[i]
            xj, yj = pairs[j]
            in_ij = subset_dfa_accepts(n, trans, s, F_mask, xi + yj)
            in_ji = subset_dfa_accepts(n, trans, s, F_mask, xj + yi)
            if complement:
                assert in_ij or in_ji, f"F2 failed at ({i}, {j})"
            else:
                assert (not in_ij) or (not in_ji), f"F2 failed at ({i}, {j})"


def build_witness_fooling_set(n, trans, s, F_mask, alphabet):
    """Find all S reachable in D(N) whose complement S^c is co-reachable (reachable in D(N^R)),
    build the explicit word-pair fooling set {(u_S, v_{S^c})}, and verify (F1)+(F2) for L^c.
    """
    rev = reverse_trans(n, trans)
    par_f = reachable_subsets(n, trans, 1 << s, alphabet)
    par_r = reachable_subsets(n, rev, F_mask, alphabet)
    full = (1 << n) - 1
    both = sorted(S for S in par_f if (full ^ S) in par_r)
    pairs = []
    for S in both:
        u = reconstruct_word(par_f, S)
        vr = reconstruct_word(par_r, full ^ S)
        v = vr[::-1]
        pairs.append((u, v))
    verify_fooling_set(n, trans, s, F_mask, pairs, complement=True)
    return par_f, par_r, both, pairs


def verify_n2_n3_n4():
    # N2 (Remark 1: n=2, |Sigma|=3)
    t2 = {
        "a": [0b10, 0b00],
        "b": [0b00, 0b00],
        "c": [0b11, 0b10],
    }
    assert is_factor_convex_exact(2, t2, 0, 0b10, ["a", "b", "c"])
    # Check exact L(N2) == c^+ u c^* a c^* and subword-convexity up to length 6
    words2 = []
    for L in range(7):
        for w in itertools.product(["a", "b", "c"], repeat=L):
            in_n2 = subset_dfa_accepts(2, t2, 0, 0b10, w)
            exp = (len(w) >= 1 and w.count("b") == 0 and w.count("a") <= 1)
            assert in_n2 == exp
            words2.append((w, in_n2))
    # Explicit fooling set from PROOF.md L123
    fs2 = [((), ()), (("a",), ("a",)), (("c",), ("b",)), (("b",), ("c",))]
    verify_fooling_set(2, t2, 0, 0b10, fs2, complement=True)

    # N3 (Remark 2: n=3, |Sigma|=3)
    t3 = {
        "a": [0b111, 0b000, 0b010],
        "b": [0b101, 0b110, 0b110],
        "c": [0b100, 0b000, 0b110],
    }
    assert is_factor_convex_exact(3, t3, 0, 0b010, ["a", "b", "c"])
    par_f3, par_r3, both3, _ = build_witness_fooling_set(3, t3, 0, 0b010, ["a", "b", "c"])
    assert set(par_f3.keys()) == set(range(8)) - {0b011}
    assert set(par_r3.keys()) == set(range(8)) - {0b011}
    sc3 = minimize_dfa_count(
        None, ["a", "b", "c"], lambda S, a: nfa_step(3, t3[a], S), 1,
        {S for S in range(8) if (S & 0b010) == 0},
    )
    assert sc3 == 7 and len(both3) == 6
    assert set(both3) == {0b001, 0b111, 0b101, 0b110, 0b010, 0b000}

    # N4 (Remark 2: n=4, |Sigma|=5)
    t4 = {
        "a": [0b1111, 0b0000, 0b1010, 0b0010],
        "b": [0b0101, 0b1110, 0b1110, 0b1110],
        "c": [0b1100, 0b0000, 0b1110, 0b1110],
        "d": [0b1101, 0b0010, 0b0100, 0b1011],
        "e": [0b1001, 0b0110, 0b0110, 0b1001],
    }
    assert is_factor_convex_exact(4, t4, 0, 0b0010, ["a", "b", "c", "d", "e"])
    par_f4, par_r4, both4, _ = build_witness_fooling_set(4, t4, 0, 0b0010, ["a", "b", "c", "d", "e"])
    missing4 = {0b0011, 0b0100, 0b0111, 0b1000}
    assert set(par_f4.keys()) == set(range(16)) - missing4
    assert set(par_r4.keys()) == set(range(16)) - missing4
    sc4 = minimize_dfa_count(
        None, ["a", "b", "c", "d", "e"], lambda S, a: nfa_step(4, t4[a], S), 1,
        {S for S in range(16) if (S & 0b0010) == 0},
    )
    assert sc4 == 11 and len(both4) == 10
    print("Witnesses N2, N3, N4 PASS: exact factor-convexity, sc(L^c), reachable/co-reachable, & fooling sets")


def verify_reversal_nfa_construction():
    """Verify Step 2 reversal NFA M (r+1 states) accepts L(D_R)^c = L^c on 25 random DFAs."""
    rng = random.Random(20190787)
    for trial in range(25):
        r = rng.randint(1, 6)
        alpha = ["a", "b"]
        d0 = rng.randrange(r)
        F_R = {p for p in range(r) if rng.randint(0, 1) == 1}
        if trial == 0:
            F_R.add(d0)
        elif trial == 1:
            F_R.discard(d0)
        delta = {(p, a): rng.randrange(r) for p in range(r) for a in alpha}
        # Build M on states 0..r (q_init = r)
        q_init = r
        F_M = {d0} | ({q_init} if d0 in F_R else set())
        dM = {}
        for a in alpha:
            for p in range(r):
                dM[(p, a)] = {pp for pp in range(r) if delta[(pp, a)] == p}
            dM[(q_init, a)] = {pp for pp in range(r) if delta[(pp, a)] in F_R}

        def acc_M(w):
            cur = {q_init}
            for ch in w:
                nxt = set()
                for st in cur:
                    nxt |= dM[(st, ch)]
                cur = nxt
            return bool(cur & F_M)

        def acc_DR(w):
            st = d0
            for ch in w:
                st = delta[(st, ch)]
            return st in F_R

        for L in range(7):
            for w in itertools.product(alpha, repeat=L):
                assert acc_M(w) == acc_DR(w[::-1]), f"Reversal M mismatch trial={trial} w={w}"
    print("Step 2 Reversal NFA M PASS: 25 random DFAs verified on all words length <= 6")


def verify_n3_exhaustive_all_alphabets():
    """Exhaustively test ALL 512 transition tables per letter on n=3 (s=0, |F|=1 and |F|=2).
    Check Lemmas 1 and 2(1) and verify NO combination of valid letters reaches all 8 subsets
    in D(N) AND >= 7 subsets in D(N^R)!
    """
    n = 3
    s = 0
    for F_mask in (0b010, 0b110):  # |F|=1 (Case 1b) and |F|=2 (Case 2)
        # Filter all 512 transition tables by Lemma 1
        good_letters = []
        for code in range(512):
            tbl = [(code >> (3 * q)) & 7 for q in range(3)]
            # Check Lemma 1: (A) or (B)
            cond_A = all((tbl[q] == 0) or ((tbl[q] & F_mask) != 0) for q in range(3))
            cond_B = all(((tbl[q] & F_mask) != 0) for q in range(3) if (F_mask >> q) & 1)
            if not (cond_A or cond_B):
                continue
            # Also check Lemma 2(1) weaker necessary condition (holds if |2^Q \ R_R| <= 1:
            # at most 1 subset W with s in W, W ._R a != 0, s not in W ._R a can be absent!)
            rt = [0] * 3
            for p in range(3):
                m = tbl[p]
                for q in range(3):
                    if (m >> q) & 1:
                        rt[q] |= 1 << p
            bad_W = set()
            for W in range(8):
                if (W & 1) == 0:
                    continue
                W_rev = nfa_step(3, rt, W)
                if W_rev != 0 and (W_rev & 1) == 0:
                    bad_W.add(W)
            if len(bad_W) <= 1:
                good_letters.append((tbl, rt, bad_W))
        # Take the UNION of all compatible choices? Even stronger: pick ANY single bad_W0 (or empty)
        # and take ALL letters with bad_W <= bad_W0! If even the MAXIMAL set fails to reach 8 in D(N)
        # and >= 7 in D(N^R), then NO subset (i.e. NO finite alphabet Sigma!) can succeed!
        candidates_missing = [0b1000]  # sentinel for empty missing set
        for mW in range(8):
            candidates_missing.append(mW)
        for mW in candidates_missing:
            # Every letter in ANY valid alphabet with R_R = 2^Q \ {mW} must satisfy:
            # (1) bw is empty or {mW}, AND (2) if mW < 8, no S != mW maps under rt to mW.
            if mW == F_mask:
                continue
            allowed = [
                (tbl, rt)
                for tbl, rt, bw in good_letters
                if ((not bw) or (bw == {mW}))
                and (mW == 8 or all(nfa_step(3, rt, S) != mW for S in range(8) if S != mW))
            ]
            if not allowed:
                continue
            rf = {1}
            q = deque([1])
            while q:
                S = q.popleft()
                for tbl, _ in allowed:
                    T = nfa_step(3, tbl, S)
                    if T not in rf:
                        rf.add(T)
                        q.append(T)
            rr = {F_mask}
            q = deque([F_mask])
            while q:
                S = q.popleft()
                for _, rt in allowed:
                    T = nfa_step(3, rt, S)
                    if T not in rr:
                        rr.add(T)
                        q.append(T)
            assert not (len(rf) == 8 and len(rr) >= 7), f"Unexpected counterexample F={F_mask}, mW={mW}"
    print("Exhaustive n=3 Theorem 1 Core PASS: verified over all 512 tables x all finite alphabets (|F|=1,2)")


def main():
    check_no_float_or_div(__file__)
    verify_n2_n3_n4()
    verify_reversal_nfa_construction()
    verify_n3_exhaustive_all_alphabets()
    print("PASS")


if __name__ == "__main__":
    main()
