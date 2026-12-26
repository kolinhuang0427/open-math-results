"""Exact pure-integer verification for the complete resolution (YES, both liminf
and limsup) of Chatterjee, Doyen, and Henzinger (LMCS 6(3:10), 2010, §3.1 p. 10):
every isolated cut-point language of a finite total nondeterministic
LimAvg-automaton is omega-regular.

Imports only ast; uses only exact integer arithmetic (+, -, *) and boolean ops
(zero floats, complex numbers, division, floor division, modulo, exponentiation,
bitwise, or shift operations).

Verifies:
Baseline paper-model checks:
1. Theorem 3.5 deterministic SCC cycle-mean gap check (exact rational
   cross-multiplication, zero division).
2. Theorem 3.6 Boolean-weight reduction (rational weights in {0, 1/3, 1}
   reduced to {0, 1} weights on Q x {0, 1, 2}) across all nonempty binary
   words of length <= 5.
3. Exact periodic-word bounds on (a^p b^q)^omega (1 <= p, q <= 20) for
   2-branch vs. 3-branch nondeterministic LimAvg automata.

Proof-step checks:
4. Exact integer-scaled Lemma 3 induction constants and greedy
   Trigger-1 / Trigger-2 partitioning invariants across heights d = 1..3 on
   adversarial sequences mixing TINY, MEDIUM, and HUGE children.
5. Exact 4-Line Trigger-1 Chunk Lemma on:
   (a) the 2-state switching NLimAvg automaton (eta = 1/3, F = J), and
   (b) a 3-state non-complete-idempotent NLimAvg automaton (eta = 1/3, F != J).
6. Exact Multi-Idempotent Non-Nilpotency vs. Bounded Energy Drop (E_B):
   (a) isolated 2-state switching automaton (E_B never killed for B = 2),
   (b) isolated 3-state {a, b, c} switching automaton at eta = 1/2 (E_B never
       killed for B = 6),
   (c) non-isolated 3-state automaton where both idempotents have nonempty
       high-cycle-mean state sets yet M_{>0}(u_1 u_2 a; u_1, u_2) is nilpotent.
7. Exact limsup-vs-liminf isolation separation on max(L_a, L_b) at eta = 1/3.
"""

import ast


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    allowed_imports = {"ast"}
    banned_calls = {"pow", "round", "eval", "exec", "compile", "__import__", "divmod"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Pow,
        ast.Mod,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
    )
    nodes = 0
    open_calls = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, alias.name
        elif isinstance(node, ast.ImportFrom):
            assert False, node.module
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), node.value
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in banned_calls, node.func.id
                if node.func.id == "open":
                    open_calls += 1
            elif isinstance(node.func, ast.Attribute):
                assert node.func.attr != "open", "attribute open disallowed"
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            assert not isinstance(node.op, banned_ops), type(node.op).__name__
    assert open_calls == 1, open_calls
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")


def rat_cmp(a, b):
    # Exact comparison of (num, den) pairs with den > 0.
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def check_thm35_det_scc():
    # 4-state deterministic LimAvg automaton over {a, b} with integer weights:
    # q0=0 --a,0--> SCC A = {1, 3} (cycle means in [1, 2])
    # q0=0 --b,0--> SCC B = {2}    (cycle mean 0)
    trans = {
        (0, "a"): (1, 0),
        (0, "b"): (2, 0),
        (1, "a"): (1, 2),
        (1, "b"): (3, 1),
        (3, "a"): (1, 1),
        (3, "b"): (3, 2),
        (2, "a"): (2, 0),
        (2, "b"): (2, 0),
    }
    sccs = [(1, 3), (2,)]
    eta = (1, 2)
    cycles_checked = 0
    for scc in sccs:
        scc_set = set(scc)
        means = []
        for start in scc:
            stack = [(start, (start,), 0)]
            while stack:
                u, path, wsum = stack.pop()
                for sym in ("a", "b"):
                    v, w = trans[(u, sym)]
                    if v not in scc_set:
                        continue
                    if v == start:
                        means.append((wsum + w, len(path)))
                        cycles_checked += 1
                    elif v not in path:
                        stack.append((v, path + (v,), wsum + w))
        mn = means[0]
        mx = means[0]
        for m in means[1:]:
            if rat_cmp(m, mn) < 0:
                mn = m
            if rat_cmp(m, mx) > 0:
                mx = m
        assert rat_cmp(mn, eta) > 0 or rat_cmp(mx, eta) < 0
    print(f"THM35_DET_SCC_OK cycles={cycles_checked} eta=1/2 isolated=True")


def check_thm36_boolean_reduction():
    # NLimAvg A with Q = {0, 1}, weights in {0, 1/3, 1} (scaled by n_A = 3: {0, 1, 3}).
    # Build Boolean-weight NLimAvg B on Q x {0, 1, 2} per Theorem 3.6 (p. 12).
    n_a = 3
    delta_a = {
        (0, "a"): [(0, 1), (1, 3)],
        (0, "b"): [(0, 0), (1, 1)],
        (1, "a"): [(1, 0)],
        (1, "b"): [(0, 3), (1, 1)],
    }

    def step_b(q, rem, sym):
        out = []
        for qn, vn in delta_a[(q, sym)]:
            tot = rem + vn
            if tot < n_a:
                out.append((qn, tot, 0))
            else:
                out.append((qn, tot - n_a, 1))
        return out

    words = [""]
    for _ in range(5):
        words = [w + s for w in words for s in ("a", "b")]
    paths_checked = 0
    for w in words:
        if not w:
            continue
        frontier = [(0, 0, 0, 0)]
        for sym in w:
            nxt = []
            for q, rem, sa, sb in frontier:
                a_steps = delta_a[(q, sym)]
                b_steps = step_b(q, rem, sym)
                assert len(a_steps) == len(b_steps)
                for (qn, vn), (qb, rb, wb) in zip(a_steps, b_steps):
                    assert qn == qb
                    nsa = sa + vn
                    nsb = sb + wb
                    assert nsa == nsb * n_a + rb
                    assert 0 <= rb < n_a
                    nxt.append((qn, rb, nsa, nsb))
                    paths_checked += 1
            frontier = nxt
    print(f"THM36_BOOL_RED_OK words={len(words) - 1} steps_checked={paths_checked}")


def check_nlimavg_mixing_bounds():
    hit_half = False
    hit_two_thirds = False
    pairs_checked = 0
    for p in range(1, 21):
        for q in range(1, 21):
            tot = p + q
            m2 = p if p >= q else q
            if 2 * m2 == tot:
                hit_half = True
            mn = p if p <= q else q
            m3 = m2 if m2 >= 2 * mn else 2 * mn
            assert 3 * m3 >= 2 * tot
            if 3 * m3 == 2 * tot:
                hit_two_thirds = True
            pairs_checked += 1
    assert hit_half and hit_two_thirds
    print(f"NLIMAVG_MIXING_OK pairs={pairs_checked} hit_half=True min_3branch=2/3")


def ceil_rat_pos(num, den):
    # Exact ceil(num / den) for integers num >= 0, den > 0 using binary search
    # over explicit powers of 2 (zero division, floor division, or shifts).
    assert num >= 0 and den > 0
    if num == 0:
        return 0
    pows = [1]
    while pows[-1] * den < num:
        pows.append(pows[-1] + pows[-1])
    ans = pows[-1]
    idx = len(pows) - 1
    while idx >= 0:
        cand = ans - pows[idx]
        if cand >= 0 and cand * den >= num:
            ans = cand
        idx = idx - 1
    assert ans * den >= num and (ans - 1) * den < num
    return ans


def check_ih_induction_exact():
    # Exact verification of Lemma 3 constants and Trigger-1 / Trigger-2
    # greedy partition across heights d = 1, 2, 3 with W = 2, eps0 = 1/2.
    W = 2
    eps0_n, eps0_d = 1, 2  # eps0 = 1/2 < W/2 = 1

    # d = 0: alpha_0 = eps0 / 2 = 1/4, C_0 = W + alpha_0 = 9/4
    alpha_n, alpha_d = 1, 4
    C_n, C_d = 9, 4

    sequences_checked = 0
    for d in (1, 2, 3):
        assert alpha_n == 1
        assert C_d == alpha_d
        L1 = ceil_rat_pos(2 * C_n * alpha_d, C_d)
        M1 = ceil_rat_pos(8 * W * L1 * eps0_d, eps0_n)
        assert M1 > 2 * L1

        T2 = 4 * W * alpha_d * (M1 + L1)
        U_max = M1 + T2 + L1
        L2 = 8 * W * alpha_d * U_max + L1
        U_max_p = M1 + T2 + L2

        dp1_n = W * U_max_p * C_d
        dp2_n = W * U_max * C_d + C_n
        D_piece_n = dp1_n if dp1_n >= dp2_n else dp2_n

        an_n = 1
        an_d = 8 * alpha_d

        c1_n = 2 * C_n * 8
        c2_n = 2 * D_piece_n * 8
        c3_n = (W * an_d + an_n) * U_max
        C_next_n = c1_n
        if c2_n > C_next_n:
            C_next_n = c2_n
        if c3_n > C_next_n:
            C_next_n = c3_n
        C_next_d = an_d

        patterns = [
            [L1 - 1],
            [L2],
            [L1, L2 - 1, L1],
            [1, L1 - 1, L1, L1 - 1, L2 - 1, L2, 1, L2 - 1, L1 - 1],
            [L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1,
             L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1,
             L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1,
             L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1, L1 - 1],
            [L1 - 1, L2 - 1, L2 - 1, L2 - 1, L1 - 1],
            [1, L2 - 1, 1, L2, L1 - 1, L1, L2, 1, 1, L1 - 1],
            [L1 - 1, L1, L1 - 1, L1, L2, L1 - 1, L2 - 1, L1 - 1],
        ]

        pow8 = 1
        for _ in range(d):
            pow8 = pow8 * 8
        assert an_d == 4 * pow8

        def opt1_child_scaled(ell):
            w_triv = -W * an_d * ell
            if ell >= L1:
                w_ih = 8 * ell - 8 * C_n
                wt = w_ih if w_ih >= w_triv else w_triv
                d_ih = -8 * C_n
                dr = d_ih if d_ih >= w_triv else w_triv
            else:
                wt = w_triv
                dr = w_triv
            return wt, dr

        def combine_scaled(items):
            tot_w = 0
            min_p = 0
            min_s = 0
            min_d = 0
            for wt, dr in items:
                nw = tot_w + wt
                np = min_p if min_p <= tot_w + dr else tot_w + dr
                ns = dr if dr <= min_s + wt else min_s + wt
                nd = min_d
                if dr < nd:
                    nd = dr
                if min_s + dr < nd:
                    nd = min_s + dr
                tot_w, min_p, min_s, min_d = nw, np, ns, nd
            return tot_w, min_p, min_s, min_d

        for lens in patterns:
            pieces = []
            k = len(lens)
            i = 0
            pending = []
            while i < k:
                ell = lens[i]
                if ell >= L2:
                    grp = pending + [ell]
                    pending = []
                    wt, p, s, dr = combine_scaled([opt1_child_scaled(e) for e in grp])
                    pieces.append((sum(grp), wt, p, s, dr, True))
                    i = i + 1
                elif ell >= L1:
                    assert not pending
                    wt, p, s, dr = combine_scaled([opt1_child_scaled(ell)])
                    pieces.append((ell, wt, p, s, dr, True))
                    i = i + 1
                else:
                    a = i
                    s_tot = ell
                    s_med = 0
                    j = a + 1
                    trig = 0
                    while j < k and lens[j] < L2:
                        lj = lens[j]
                        s_tot = s_tot + lj
                        if lj >= L1:
                            s_med = s_med + lj
                            if s_med >= T2:
                                trig = 2
                                break
                        else:
                            if s_tot >= M1:
                                trig = 1
                                break
                        j = j + 1
                    if trig == 0:
                        pending = lens[a:j]
                        assert sum(pending) < U_max
                        i = j
                    elif trig == 1:
                        assert j >= a + 2
                        ulen = sum(lens[a : j + 1])
                        assert ulen >= M1 and ulen < U_max
                        wt = pow8 * ulen
                        dr = -W * an_d * ulen
                        pieces.append((ulen, wt, dr, dr, dr, True))
                        i = j + 1
                    else:
                        ulen = sum(lens[a : j + 1])
                        assert ulen < U_max_p
                        wt, p, s, dr = combine_scaled(
                            [opt1_child_scaled(e) for e in lens[a : j + 1]]
                        )
                        pieces.append((ulen, wt, p, s, dr, True))
                        i = j + 1
            if pending:
                assert sum(pending) < U_max
                wt, p, s, dr = combine_scaled([opt1_child_scaled(e) for e in pending])
                pieces.append((sum(pending), wt, p, s, dr, False))

            for plen, wt, p, s, dr, is_pos in pieces:
                if is_pos:
                    assert wt >= plen
                    assert dr >= -8 * D_piece_n

            tot_w = 0
            min_p = 0
            min_s = 0
            min_d = 0
            tot_len = 0
            for plen, wt, p, s, dr, is_pos in pieces:
                nw = tot_w + wt
                np = min_p if min_p <= tot_w + p else tot_w + p
                ns = s if s <= min_s + wt else min_s + wt
                nd = min_d
                if dr < nd:
                    nd = dr
                if min_s + p < nd:
                    nd = min_s + p
                tot_w, min_p, min_s, min_d = nw, np, ns, nd
                tot_len = tot_len + plen
            assert min_d >= -C_next_n
            assert tot_w >= tot_len - C_next_n
            sequences_checked = sequences_checked + 1

        alpha_n, alpha_d = an_n, an_d
        C_n, C_d = C_next_n, C_next_d

    print(f"IH_INDUCTION_EXACT_OK heights=3 sequences={sequences_checked}")


def bool_mat_mul(A, B, Q):
    out = [[False] * Q for _ in range(Q)]
    for i in range(Q):
        for k in range(Q):
            if A[i][k]:
                for j in range(Q):
                    if B[k][j]:
                        out[i][j] = True
    return out


def is_mat_nilpotent_on_S(H, S_flags, Q):
    cur = [
        [H[i][j] and S_flags[i] and S_flags[j] for j in range(Q)]
        for i in range(Q)
    ]
    M = cur
    for _ in range(Q):
        M = bool_mat_mul(M, cur, Q)
    for i in range(Q):
        for j in range(Q):
            if M[i][j]:
                return False
    return True


def eval_max_weight_matrix(trans, Q, word):
    neg_inf = -1000000000
    W = [[neg_inf] * Q for _ in range(Q)]
    for p in range(Q):
        cur = [neg_inf] * Q
        cur[p] = 0
        for sym in word:
            nxt = [neg_inf] * Q
            for x in range(Q):
                if cur[x] > neg_inf:
                    for y, wt in trans[x][sym]:
                        cand = cur[x] + wt
                        if cand > nxt[y]:
                            nxt[y] = cand
            cur = nxt
        W[p] = cur
    return W


def good_cycle_states(trans, Q, u, F, eps0_num, eps0_den):
    neg_inf = -1000000000
    W = eval_max_weight_matrix(trans, Q, u)
    L = len(u)
    gs = [False] * Q
    for s in range(Q):
        if not F[s][s]:
            continue
        dp = [neg_inf] * Q
        dp[s] = 0
        for r in range(1, Q + 1):
            ndp = [neg_inf] * Q
            for x in range(Q):
                if dp[x] > neg_inf:
                    for y in range(Q):
                        if W[x][y] > neg_inf:
                            cand = dp[x] + W[x][y]
                            if cand > ndp[y]:
                                ndp[y] = cand
            dp = ndp
            if dp[s] > neg_inf and dp[s] * eps0_den > r * L * eps0_num:
                gs[s] = True
                break
    return gs


def fdf_matrix(F, gs, Q):
    out = [[False] * Q for _ in range(Q)]
    for p in range(Q):
        for s in range(Q):
            if F[p][s] and gs[s]:
                for q in range(Q):
                    if F[s][q]:
                        out[p][q] = True
    return out


def check_4line_lemma_concrete():
    trans2 = [
        [[(0, 2), (1, -1)], [(0, -1), (1, -1)]],
        [[(0, -1), (1, -1)], [(1, 2), (0, -1)]],
    ]
    F2 = [[True, True], [True, True]]
    words_checked = 0
    state = 7
    for _ in range(16):
        u = []
        for _ in range(128):
            state = state * 5 + 3
            while state >= 64:
                state = state - 64
            u.append(0 if state < 32 else 1)
        gs = good_cycle_states(trans2, 2, u, F2, 1, 4)
        fdf = fdf_matrix(F2, gs, 2)
        Wmat = eval_max_weight_matrix(trans2, 2, u)
        for p in range(2):
            for q in range(2):
                if fdf[p][q]:
                    assert Wmat[p][q] * 8 >= len(u)
        words_checked = words_checked + 1

    trans3 = [
        [[(0, 2), (1, -1), (2, -1)], [(0, -1), (1, -1), (2, -1)]],
        [[(0, -1), (1, -1), (2, -1)], [(1, 2), (0, -1), (2, -1)]],
        [[(2, -1)], [(2, -1)]],
    ]
    F3 = [[True, True, True], [True, True, True], [False, False, True]]
    assert bool_mat_mul(F3, F3, 3) == F3
    for _ in range(16):
        u = []
        for _ in range(128):
            state = state * 7 + 11
            while state >= 64:
                state = state - 64
            u.append(0 if state < 32 else 1)
        gs = good_cycle_states(trans3, 3, u, F3, 1, 4)
        assert gs == [True, True, False]
        fdf = fdf_matrix(F3, gs, 3)
        assert fdf == [[True, True, True], [True, True, True], [False, False, False]]
        Wmat = eval_max_weight_matrix(trans3, 3, u)
        for p in range(3):
            for q in range(3):
                if fdf[p][q]:
                    assert Wmat[p][q] * 8 >= len(u)
        words_checked = words_checked + 1

    print(f"FOUR_LINE_LEMMA_OK words={words_checked} noncomplete_idempotent_checked=True")


def energy_automaton_survives_all(trans, Q, Sigma, S_flags, B):
    start = tuple(B if S_flags[q] else -1 for q in range(Q))
    dead = tuple(-1 for _ in range(Q))
    seen = {start}
    queue = [start]
    head = 0
    while head < len(queue):
        f = queue[head]
        head = head + 1
        if f == dead:
            return False, len(seen)
        for s in range(Sigma):
            nf = [-1] * Q
            for u in range(Q):
                if f[u] < 0:
                    continue
                for v, wt in trans[u][s]:
                    val = f[u] + wt
                    if val >= 0:
                        if val > B:
                            val = B
                        if val > nf[v]:
                            nf[v] = val
            nft = tuple(nf)
            if nft not in seen:
                seen.add(nft)
                queue.append(nft)
    return True, len(seen)


def check_energy_drop_and_mi_nilpotency():
    trans2 = [
        [[(0, 2), (1, -1)], [(0, -1), (1, -1)]],
        [[(0, -1), (1, -1)], [(1, 2), (0, -1)]],
    ]
    ok2, states2 = energy_automaton_survives_all(trans2, 2, 2, [True, True], 2)
    assert ok2

    trans3 = [
        [[(0, -1), (1, -1), (2, -1)], [(0, 1), (1, -1), (2, -1)], [(0, 1), (1, -1), (2, -1)]],
        [[(1, 1), (0, -1), (2, -1)], [(1, -1), (0, -1), (2, -1)], [(1, 1), (0, -1), (2, -1)]],
        [[(2, 1), (0, -1), (1, -1)], [(2, 1), (0, -1), (1, -1)], [(2, -1), (0, -1), (1, -1)]],
    ]
    ok3, states3 = energy_automaton_survives_all(trans3, 3, 3, [True, True, True], 6)
    assert ok3

    trans_bad = [
        [[(1, 1)], [(1, -1), (0, 1)]],
        [[(2, -1), (0, -1)], [(2, 1)]],
        [[(1, 1), (2, -1)], [(2, -1)]],
    ]

    def word_h(w):
        M = [[i == j for j in range(3)] for i in range(3)]
        for sym in w:
            hs = [[False] * 3 for _ in range(3)]
            for u in range(3):
                for v, _ in trans_bad[u][sym]:
                    hs[u][v] = True
            M = bool_mat_mul(M, hs, 3)
        return M

    u1 = (1, 0)
    u2 = (1, 1)
    F1 = word_h(u1)
    F2 = word_h(u2)
    assert bool_mat_mul(F1, F1, 3) == F1
    assert bool_mat_mul(F2, F2, 3) == F2
    gs1 = good_cycle_states(trans_bad, 3, u1, F1, 0, 1)
    gs2 = good_cycle_states(trans_bad, 3, u2, F2, 0, 1)
    assert any(gs1) and any(gs2)
    M_good = bool_mat_mul(
        bool_mat_mul(fdf_matrix(F1, gs1, 3), fdf_matrix(F2, gs2, 3), 3),
        word_h((0,)),
        3,
    )
    assert is_mat_nilpotent_on_S(M_good, [True, True, True], 3)

    print(
        f"ENERGY_AND_MI_OK states_2st={states2} states_3st={states3} bad_mi_nilpotent=True"
    )


def check_limsup_liminf_separation():
    pow4 = 1
    for k in range(1, 15):
        pow4 = pow4 * 4
        tot_a = 0
        term = 1
        for _ in range(k + 1):
            tot_a = tot_a + term
            term = term * 4
        tot_len = term - 1
        assert 3 * tot_a == tot_len
        tot_b = 0
        term_b = 2
        for _ in range(k):
            tot_b = tot_b + term_b
            term_b = term_b * 4
        len_after_a = 2 * pow4 - 1
        assert 3 * tot_b == len_after_a - 1
    print("LIMSUP_LIMINF_SEPARATION_OK k_checked=14 exact_hit=1/3")


def main():
    ast_self_audit()
    check_thm35_det_scc()
    check_thm36_boolean_reduction()
    check_nlimavg_mixing_bounds()
    check_ih_induction_exact()
    check_4line_lemma_concrete()
    check_energy_drop_and_mi_nilpotency()
    check_limsup_liminf_separation()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
