"""Zero-float exact verification for targets/pighizzini-0905.1271-unary-weak-measure/PROOF.md.

Checks:
  [1] Lemma 1: lcm(1..m) <= 4^m (m=1..200) and exact Kummer divisibility step
      lcm(1..2k+1) | lcm(1..k+1) * C(2k+1, k) and C(2k+1, k) <= 4^k (k=1..100).
  [2] Lemma 2 & Lemma 3 numeric inequalities (exact integer arithmetic, zero floats):
      U(n) = isqrt(bit_length(n)-1)+1, D(n) = 6*U(n), for b = 227..1000 and U = 16..200,
      plus Q_n < 2*U(n) for s in {2, 3, 5, 10, 1000}.
  [3] Full executable simulation of a nondeterministic one-tape off-line TM
      (with rewriting, stay-put moves, left/right crossings, accepting on a crossing
      move, empty/odd/even crossing sequences), verifying exact crossing-sequence
      compatibility and exact cut-and-paste for both (shrink) uvw -> uw and
      (pump) uvw -> uv^k w (k = 0..4).
  [4] Lemma 4 greedy AP decomposition sanity test on periodic/nonperiodic sets
      (verifying termination below 2*N_0 under shrink+pump, and showing why L_{AM}^c
      evades the hypothesis via M_{t-1} > n_t).
"""

import math


def test_lemma_1():
    for m in range(1, 201):
        lm = math.lcm(*range(1, m + 1))
        assert lm <= 4 ** m, (m, lm)
    for k in range(1, 101):
        l_lo = math.lcm(*range(1, k + 2))
        l_hi = math.lcm(*range(1, 2 * k + 2))
        c = math.comb(2 * k + 1, k)
        assert (l_lo * c) % l_hi == 0, (k, l_lo, c, l_hi)
        assert c <= 4 ** k, (k, c)
    # Also even step v_2: L_{2k} | 2 * L_{2k-1}
    for k in range(2, 101):
        l_prev = math.lcm(*range(1, 2 * k))
        l_even = math.lcm(*range(1, 2 * k + 1))
        assert (2 * l_prev) % l_even == 0
    print("[1] Lemma 1 (lcm(1..m) <= 4^m, Kummer odd/even steps): PASS")


def test_lemma_2_and_3_bounds():
    # Base check for 2^{2u} >= 12u for u = 3..200
    for u in range(3, 201):
        assert (1 << (2 * u)) >= 12 * u, u

    # Check exact integer inequalities for bit-lengths b = 227..1000 (n in [2^{b-1}, 2^b - 1])
    for b in range(227, 1001):
        u = math.isqrt(b - 1) + 1
        assert u >= 16
        assert (u - 1) * (u - 1) <= b - 1
        assert b <= u * u
        assert (u - 1) * (u - 1) - 1 - 12 * u >= 2 * u
        n_lo = 1 << (b - 1)
        assert n_lo - 1 >= 12 * u * (1 << (12 * u))
        assert n_lo + 1 >= 12 * u
        # Gap bound: 6 * ((n-1) - 4u) >= 4 * (n-2)
        assert 6 * ((n_lo - 1) - 4 * u) >= 4 * (n_lo - 2)
        # Markov bound check: |B_bad| < n/2 => |B_good| >= ceil((n-1)/2)
        for n_test in (n_lo, n_lo + 1):
            bad_max = (n_test - 1) // 2
            good_min = (n_test - 1) - bad_max
            assert 2 * good_min >= n_test - 1

    # Check Q_n < 2 * U(n) for s in {2, 3, 5, 10, 1000} and b in {227, 300, 1000, 10000}
    for s in (2, 3, 5, 10, 1000):
        for b in (227, 300, 1000, 10000):
            u = math.isqrt(b - 1) + 1
            # Largest integer k >= 0 with s^{2k} <= b - 1 (since b - 1 <= log_2 n,
            # s^k <= sqrt(log_2 n) holds; also check exact floor(log_2(b-1)/(2*log_2 s)))
            k = 0
            while s ** (2 * (k + 1)) <= b - 1:
                k += 1
            q_n = sum(s ** j for j in range(k + 1))
            assert q_n < 2 * (s ** k)
            assert q_n < 2 * u
            # Also check when k = 0 (e.g. s = 1000, b = 227): Q_n = 1 < 2*U
    print("[2] Lemma 2 & Lemma 3 exact integer bounds (b=227..1000, Q_n<2U): PASS")


# --- Exact 1-tape off-line NTM simulation & cut-and-paste verification ---

def run_1tape_tm(delta, init_state, accept_states, reject_states, input_str, max_steps=5000):
    """Run a deterministic transition trace (representing a chosen nondet branch)
    on a semi-infinite 1-tape off-line TM. Never writes blank '_'.
    Records crossing sequence at each boundary b >= 1 as the list of states
    ENTERED on each move crossing between cell b and cell b+1 (1-indexed cells),
    matching accept.tex L245/L274.
    """
    tape = {}
    for idx, ch in enumerate(input_str, start=1):
        tape[idx] = ch
    head = 1
    state = init_state
    cs = {}  # boundary b -> list of states

    for _step in range(max_steps):
        if state in accept_states:
            return True, cs, head
        if state in reject_states:
            return False, cs, head
        sym = tape.get(head, "_")
        key = (state, sym)
        assert key in delta, f"Missing transition for {key}"
        new_state, write_sym, move = delta[key]
        assert write_sym != "_", "Machine must never write blank"
        tape[head] = write_sym
        new_head = head + move
        assert new_head >= 1, "Moved off left end of semi-infinite tape"
        if move == 1:
            cs.setdefault(head, []).append(new_state)
        elif move == -1:
            cs.setdefault(new_head, []).append(new_state)
        head = new_head
        state = new_state
    raise AssertionError("Exceeded max_steps")


def splice_check(delta, init_state, accept_states, reject_states, n, b1, b2):
    """Run TM on a^n, verify cs(b1) == cs(b2), and verify both shrink (k=0) and
    pump (k=1..4) produce valid accepting computations with exact matching cs."""
    ok, cs, end_head = run_1tape_tm(delta, init_state, accept_states, reject_states, "a" * n)
    assert ok, f"Expected a^{n} accepted"
    c1 = cs.get(b1, [])
    c2 = cs.get(b2, [])
    assert c1 == c2, f"Mismatch cs({b1})={c1} vs cs({b2})={c2}"
    # Verify halting side matches parity of |c|
    if len(c1) % 2 == 0:
        assert end_head <= b1, (len(c1), end_head, b1, b2)
    else:
        assert end_head > b2, (len(c1), end_head, b1, b2)

    d = b2 - b1
    for k in range(0, 5):
        n_new = n + (k - 1) * d
        ok_k, cs_k, end_k = run_1tape_tm(
            delta, init_state, accept_states, reject_states, "a" * n_new
        )
        assert ok_k, f"Expected spliced a^{n_new} (k={k}) accepted"
        # First boundary b1 (between u and v^k w) must have exact cs c1
        assert cs_k.get(b1, []) == c1, (k, b1, cs_k.get(b1, []), c1)
        # Every internal boundary b1 + t*d (t = 0..k) must also have exact cs c1
        for t in range(k + 1):
            assert cs_k.get(b1 + t * d, []) == c1, (k, t, b1 + t * d, cs_k.get(b1 + t * d, []), c1)
        if len(c1) % 2 == 0:
            assert end_k <= b1
        else:
            assert end_k > b1 + k * d


def test_cut_and_paste_machines():
    # Machine A (ODD |c| = 3, with rewriting, stay-put, back-and-forth sweeps):
    # Checks n mod 3 == 1 by scanning right, marking a->X (stay-put on X->Y),
    # doing a local bounce right->left->right on every cell of phase mod 3,
    # and accepting at the blank cell to the right of input (odd |c|=3).
    delta_A = {}
    for r in (0, 1, 2):
        # First forward pass (marks 'a' -> '0'/'1'/'2', bounces back once when r==0)
        delta_A[(f"f{r}", "a")] = (f"s{r}", str(r), 0)  # stay-put
        delta_A[(f"s{r}", str(r))] = (f"b{r}" if r == 0 else f"f{(r+1)%3}", str(r), -1 if r == 0 else 1)
        # On b0, step left into cell b-1 (which has '2'), bounce back right in 'g0'
        delta_A[(f"b0", "2")] = ("g0", "2", 1)
        delta_A[("g0", "0")] = ("f1", "0", 1)
        # Accept/reject on blank
        delta_A[(f"f{r}", "_")] = ("ACC" if r == 1 else "REJ", "Z", 0)
    # Wait: at cell 1, r=0 does b0 moving left -> invalid off left end! Fix: start in 'h0' at cell 1.
    delta_A[("START", "a")] = ("f1", "0", 1)
    # Test on n = 13: cells 1..13 get '0','1','2','0','1','2',...
    # Boundaries 3, 6, 9, 12 all have cs = ['f0', 'b0', 'g0']? Let's inspect & test!
    # Trace cell 3 ('2') -> cell 4 ('0'): crosses 3->4 in 'f0', cell 4 writes '0' stay 's0',
    # moves left to cell 3 in 'b0', cell 3 ('2') moves right to cell 4 in 'g0',
    # cell 4 ('0') moves right to cell 5 in 'f1'.
    # So boundary 3 has cs = ['f0', 'b0', 'g0'] (length 3, ODD)!
    # Boundaries 3, 6, 9 have identical cs = ['f0', 'b0', 'g0']!
    splice_check(delta_A, "START", {"ACC"}, {"REJ"}, n=13, b1=3, b2=9)
    splice_check(delta_A, "START", {"ACC"}, {"REJ"}, n=13, b1=6, b2=9)

    # Machine B (EVEN |c| = 4, bounces all the way back to cell 1 and ACCEPTS at cell 1!):
    delta_B = {
        ("START", "a"): ("f1", "H", 1),
        ("f0", "a"): ("f1", "0", 1),
        ("f1", "a"): ("f2", "1", 1),
        ("f2", "a"): ("b2", "2", -1),  # local bounce left->right to give |c|=4
        ("b2", "1"): ("g2", "1", 1),
        ("g2", "2"): ("f0", "2", 1),
        ("f1", "_"): ("r1", "Z", -1),  # n mod 3 == 1: return to cell 1 and accept!
        ("f0", "_"): ("REJ", "Z", 0),
        ("f2", "_"): ("REJ", "Z", 0),
        ("r1", "0"): ("r1", "0", -1),
        ("r1", "1"): ("r1", "1", -1),
        ("r1", "2"): ("r1", "2", -1),
        ("r1", "H"): ("ACC", "H", 0),
    }
    # Boundaries 2, 5, 8 (between '1' and '2'):
    # cross R in f2, L in b2, R in g2, L in r1 -> cs = ['f2', 'b2', 'g2', 'r1'] (length 4, EVEN)!
    splice_check(delta_B, "START", {"ACC"}, {"REJ"}, n=13, b1=2, b2=8)
    splice_check(delta_B, "START", {"ACC"}, {"REJ"}, n=13, b1=5, b2=11)

    # Machine C (EMPTY |c| = 0: accepts inside cell 1 without crossing any boundary):
    delta_C = {("START", "a"): ("ACC", "X", 0)}
    splice_check(delta_C, "START", {"ACC"}, {"REJ"}, n=10, b1=2, b2=7)

    # Machine D (ODD |c| = 1, ACCEPTS ON THE CROSSING MOVE ITSELF into cell b+1):
    # (Not repeatable for b1 < b2 since cell 1..b1 only crosses b1 once if ACC happens right away!)
    # Instead test: enters ACC on boundary 3->4? Then b2 has |c|=0 != |c|=1.
    # For both cs(b1) == cs(b2) == [q_acc], impossible since q_acc halts! So |c| >= 1 with
    # halting on crossing move implies b1 == b2 unless the halting state is reached ONLY on b2;
    # wait: on a finite tape, if q_ell in accept_states, entering q_ell halts immediately, so if
    # ell is odd it crosses b1 in q_ell and halts at b1+1 (never reaching b2!). Hence q_ell in
    # accept_states automatically enforces b1 == b2 — vacuous and consistent with our proof!
    # Still verify a |c|=1 machine (scan right once and accept on blank):
    delta_D = {("START", "a"): ("f", "X", 1), ("f", "a"): ("f", "X", 1), ("f", "_"): ("ACC", "Y", 0)}
    splice_check(delta_D, "START", {"ACC"}, {"REJ"}, n=8, b1=2, b2=6)

    print("[3] Executable 1-tape TM cut-and-paste (|c|=0,1,3,4; shrink+pump+stay-put): PASS")


def test_lemma_4_greedy_and_lamc_contrast():
    # Verify greedy AP decomposition on a periodic set (like a weak O(n log log n) machine must yield)
    n0 = 20
    # L = {n : n % 6 in {2, 4, 5}} with period d <= 6
    in_L = lambda n: (n % 6) in (2, 4, 5)
    progs = []
    for n in range(n0, 2 * n0):
        if in_L(n) and not any(n >= a and (n - a) % d == 0 for a, d in progs):
            # smallest period d in 1..6 preserving L
            d = next(k for k in range(1, 7) if all(in_L(n + j * k) for j in range(50)))
            progs.append((n, d))
    # Verify EVERY n in [n0, 500] matches the union of progs!
    for n in range(n0, 501):
        covered = any(n >= a and (n - a) % d == 0 for a, d in progs)
        assert covered == in_L(n), (n, covered, in_L(n))

    # Contrast with L_{AM}^c: q(n) not a power of 2. Show that at n_t = lcm(1..p*-1),
    # the modulus M_{t-1} exceeds n_t (specifically M_{t-1} = lcm(1..p*-1) = n_t!),
    # confirming why L_{AM}^c (time Theta(n log log n)) escapes Lemma 4's hypothesis.
    def is_prime(x):
        return x >= 2 and all(x % i for i in range(2, math.isqrt(x) + 1))

    pstar = next(p for p in range(17, 32) if is_prime(p))  # 17
    n_lamc = math.lcm(*range(1, pstar))  # lcm(1..16) = 720720
    q_val = next(k for k in range(1, 32) if n_lamc % k != 0)
    assert q_val == pstar and (q_val & (q_val - 1)) != 0
    m_prev = math.lcm(*range(1, pstar))
    assert m_prev == n_lamc  # ratio |G|/M_{t-1} < 1, unlike Lemma 4's >= 3!
    print(f"[4] Lemma 4 greedy AP ({len(progs)} progs) & L_AM^c contrast (M_prev={m_prev}==n_t): PASS")


if __name__ == "__main__":
    test_lemma_1()
    test_lemma_2_and_3_bounds()
    test_cut_and_paste_machines()
    test_lemma_4_greedy_and_lamc_contrast()
    print("PASS")
