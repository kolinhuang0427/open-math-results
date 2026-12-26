"""Pure exact-integer verifier for boker-henzinger-lmcs2014-nda-det-blowup.

Verifies:
  1. Shift-register lower-bound family B_{lam, K, l} across 6 configs (completeness,
     |Sigma| = K + l - 1 < m + n, exact gaps, finite and infinite Lemma 3.6 bounds).
  2. Exact Lemma 3.2 determinization state count for (lam=2, K=2, l=3).
  3. Theorem 1 suffix-cost residue identity and full BFS state-space saturation on
     Boker-Henzinger Fig. 1 (p. 8), a 3-state 2-NDA, exact 2m=lam^r boundary cases,
     negative fractional weights, m=1, and n=1.
  4. Theorem 3(2) 1-bit clamping shift register across 3 configs.
  5. Theorem 3(4) 3-state base-lam counter C_{lam, k} across 4 configs (m = 2*lam^2).
  6. Corollary 2(2) exact comparison showing Thm 1 bound < m^n at n = 64..1024.
Imports only ast and sys; uses only +, -, * (no /, //, %, **, floats, bitops).
"""

import ast
import sys


def pow_int(base, exp):
    out = 1
    for _ in range(exp):
        out = out * base
    return out


def build_shift_reg(lam, K, l):
    # States: 0 = q_in, 1 = q_0, 2 = q_1, ..., l+1 = q_l (total n = l + 2)
    n = l + 2
    M = pow_int(lam, l) * K
    # Alphabet: ("v", val) for val in 0..K-1, and ("d", j) for j in 2..l (state idx j+1)
    sigma = [("v", v) for v in range(K)] + [("d", j) for j in range(2, l + 1)]
    trans = {}
    all_w = set()
    for v in range(K):
        sym = ("v", v)
        trans[(0, sym)] = [(1, 0), (2, 0)]
        trans[(1, sym)] = [(1, 0), (2, 0)]
        trans[(2, sym)] = [(3, v)]
        for j in range(2, l):
            # q_j (state j+1) -> q_{j+1} (state j+2), weight 0
            trans[(j + 1, sym)] = [(j + 2, 0)]
        # q_l (state l+1) -> q_l (state l+1), weight 0
        trans[(l + 1, sym)] = [(l + 1, 0)]
    for j in range(2, l + 1):
        sym = ("d", j)
        trans[(0, sym)] = [(1, 0)]
        for i in range(0, l + 1):
            st = i + 1
            w = -M if i == j else 0
            trans[(st, sym)] = [(st, w)]
    for st in range(n):
        for sym in sigma:
            outs = trans[(st, sym)]
            assert len(outs) >= 1
            for _, w in outs:
                all_w.add(w)
    T = max(all_w) - min(all_w)
    return n, M, T, sigma, trans


def step_scaled_costs(lam, n, trans, cur_costs, sym):
    # cur_costs[q] represents lam^t * cost(q, u), None = unreachable (+inf).
    # One step computes lam^{t+1} * cost(d, u . sym) = min (lam * (cur_costs[q] + w)).
    # (Using 0-indexed discount sum sum_{i=0}^{|w|-1} w_i / lam^i:
    #  cost(d, u . sym) = cost(q, u) + w / lam^t => lam^{t+1}*cost = lam*(sc + w).)
    nxt = [None] * n
    for q in range(n):
        cq = cur_costs[q]
        if cq is None:
            continue
        for d, w in trans[(q, sym)]:
            cand = lam * (cq + w)
            if nxt[d] is None or cand < nxt[d]:
                nxt[d] = cand
    return nxt


def eval_word_scaled(lam, n, trans, word):
    costs = [None] * n
    costs[0] = 0
    for sym in word:
        costs = step_scaled_costs(lam, n, trans, costs, sym)
    return costs


def all_tuples(K, length):
    layer = [()]
    for _ in range(length):
        nxt = []
        for t in layer:
            for v in range(K):
                nxt.append(t + (v,))
        layer = nxt
    return layer


def check_shift_reg():
    configs = [
        (2, 2, 3),
        (2, 3, 3),
        (3, 2, 3),
        (3, 3, 3),
        (2, 2, 4),
        (2, 3, 4),
    ]
    total_tuples = 0
    sep_checks = 0
    for lam, K, l in configs:
        n, M, T, sigma, trans = build_shift_reg(lam, K, l)
        assert n == l + 2
        assert len(sigma) == K + l - 1
        assert len(sigma) < T + n, "alphabet must be strictly smaller than m + n"
        assert T == M + K - 1
        tuples = all_tuples(K, l - 1)
        gap_records = []
        for vt in tuples:
            word = [("v", 0)] + [("v", x) for x in vt]
            costs = eval_word_scaled(lam, n, trans, word)
            # Check A(u_v) = 0 and q_0, q_1 at 0
            fin = [c for c in costs if c is not None]
            best = min(fin)
            assert best == 0
            assert costs[1] == 0
            assert costs[2] == 0
            # Check exact gaps at q_2..q_l: gap(q_j) = lam^{j-1} * v_{l+1-j}
            gaps = {}
            for j in range(2, l + 1):
                exp_gap = pow_int(lam, j - 1) * vt[l - j]
                got_gap = costs[j + 1]
                assert got_gap == exp_gap, (lam, K, l, vt, j, got_gap, exp_gap)
                assert got_gap < M
                gaps[j] = got_gap
            # Check finite indifference on z = eps (already best=0) and
            # recovery on w = d_j: A(u_v d_j) == (gap(q_j) - M) / lam^l
            # (scaled by lam^{l+1}, step_scaled_costs gives lam*(gap(q_j) - M)).
            for j in range(2, l + 1):
                c_dj = step_scaled_costs(lam, n, trans, costs, ("d", j))
                best_dj = min(c for c in c_dj if c is not None)
                exp_dj = lam * (gaps[j] - M)
                assert best_dj == exp_dj, (lam, K, l, vt, j, best_dj, exp_dj)
                assert best_dj < 0
                # Also verify infinite-word dominance: (lam - 1)*gap(q_j) < M*lam
                assert (lam - 1) * gaps[j] < M * lam
            # Check A(u_v . 0) = 0 (infinite-word z = 0^omega step stays at 0)
            c_z = step_scaled_costs(lam, n, trans, costs, ("v", 0))
            assert min(c for c in c_z if c is not None) == 0
            gap_records.append((vt, gaps))
            total_tuples = total_tuples + 1
        # Check pairwise distinctness of all K^{l-1} tuples via Lemma 3.6 witness j
        for i in range(len(gap_records)):
            vi, gi = gap_records[i]
            for j_idx in range(i + 1, len(gap_records)):
                vj, gj = gap_records[j_idx]
                diff_r = None
                for r in range(l - 1):
                    if vi[r] != vj[r]:
                        diff_r = r
                        break
                assert diff_r is not None
                coord = l + 1 - (diff_r + 1)
                assert gi[coord] != gj[coord]
                sep_checks = sep_checks + 1
    print(
        "SHIFT_REG_OK configs="
        + str(len(configs))
        + " total_tuples="
        + str(total_tuples)
        + " sep_checks="
        + str(sep_checks)
    )


def check_det_count():
    lam, K, l = 2, 2, 3
    n, M, T, sigma, trans = build_shift_reg(lam, K, l)
    cap = 2 * T
    init = tuple([0] + [None] * (n - 1))
    seen = {init}
    queue = [init]
    while queue:
        g = queue.pop()
        for sym in sigma:
            nxt = [None] * n
            for q in range(n):
                gq = g[q]
                if gq is None:
                    continue
                for d, w in trans[(q, sym)]:
                    val = gq + w
                    if nxt[d] is None or val < nxt[d]:
                        nxt[d] = val
            c = min(v for v in nxt if v is not None)
            ng = tuple(
                None if (v is None or lam * (v - c) >= cap) else lam * (v - c)
                for v in nxt
            )
            if ng not in seen:
                seen.add(ng)
                queue.append(ng)
    min_req = pow_int(K, l - 1)
    assert len(seen) >= min_req
    print(
        "DET_CHECK_OK lam=2 K=2 l=3 det_states="
        + str(len(seen))
        + " min_required="
        + str(min_req)
    )


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    banned_calls = {"eval", "exec", "compile", "__import__", "float", "complex", "pow", "divmod", "round"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, "bad import: " + alias.name
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), "bad binop: " + type(node.op).__name__
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unaryops), "bad unaryop: " + type(node.op).__name__
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("non-int numeric constant forbidden")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, "banned call: " + node.func.id
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


def mod_pure(a, b):
    # Exact remainder a mod b in 0..b-1 for any integer a and b > 0 (no % or //).
    r = a
    while r < 0:
        r = r + b
    while r >= b:
        r = r - b
    return r


def ceil_log_int(base, val):
    # Least r >= 1 such that base^r >= val (for base >= 2, val >= 1).
    r = 1
    p = base
    while p < val:
        p = p * base
        r = r + 1
    return r


def check_theorem1_suffix_bound():
    # Verify exact residue identity d*g_h = (C(j_h, v, h) - C_min(j*, v)) mod lam^r
    # and state bound on (1) Boker-Henzinger Fig. 1 (lam=3, n=2, d=3, m=9)
    # and (2) a 3-state lam=2 complete NDA (d=1, m=3).
    def verify_nda(name, lam, n, d, T, sigma, scaled_trans):
        # scaled_trans[(q, sym)] -> list of (dst, d*w)
        m = d * T
        r = ceil_log_int(lam, 2 * m)
        lam_r = pow_int(lam, r)
        assert lam_r >= 2 * m
        # Build all words of length r over sigma (only keep small cases)
        words_r = [()]
        for _ in range(r):
            nxt = []
            for w in words_r:
                for sym in sigma:
                    nxt.append(w + (sym,))
            words_r = nxt
        # Precompute C_tilde(j, v, h) for all v in Sigma^r
        c_table = {}
        for v in words_r:
            for j in range(n):
                cur = [None] * n
                cur[j] = 0
                for sym in v:
                    nxt = [None] * n
                    for p in range(n):
                        cp = cur[p]
                        if cp is None:
                            continue
                        for dst, sw in scaled_trans[(p, sym)]:
                            cand = lam * (cp + sw)
                            if nxt[dst] is None or cand < nxt[dst]:
                                nxt[dst] = cand
                    cur = nxt
                c_table[(j, v)] = cur
        # BFS over reachable states of D (storing scaled gaps d*g_h), and verify
        # every state reached by length >= r matches the exact residue formula.
        def step_gap(g, sym):
            nxt = [None] * n
            for p in range(n):
                gp = g[p]
                if gp is None:
                    continue
                for dst, sw in scaled_trans[(p, sym)]:
                    val = gp + sw
                    if nxt[dst] is None or val < nxt[dst]:
                        nxt[dst] = val
            c_min = min(v for v in nxt if v is not None)
            return tuple(
                None if (v is None or lam * (v - c_min) >= 2 * m) else lam * (v - c_min)
                for v in nxt
            )

        def step_k(k_vec, sym):
            nxt = [None] * n
            for p in range(n):
                kp = k_vec[p]
                if kp is None:
                    continue
                for dst, sw in scaled_trans[(p, sym)]:
                    cand = lam * (kp + sw)
                    if nxt[dst] is None or cand < nxt[dst]:
                        nxt[dst] = cand
            return nxt

        init_g = tuple([0] + [None] * (n - 1))
        init_k = [0] + [None] * (n - 1)
        # Phase 1: Full BFS saturation over all reachable states of D.
        seen_g = {init_g}
        queue = [init_g]
        head = 0
        while head < len(queue):
            g = queue[head]
            head = head + 1
            for sym in sigma:
                ng = step_gap(g, sym)
                if ng not in seen_g:
                    seen_g.add(ng)
                    queue.append(ng)
        # Phase 2: Exact residue check on all words of length r and r+1 (guaranteed non-vacuous
        # even when every reachable state is already discovered at depth < r).
        test_words = list(words_r)
        for v in words_r:
            for sym in sigma:
                test_words.append((sym,) + v)
        res_checks = 0
        for w in test_words:
            u = w[: len(w) - r]
            v = w[len(w) - r :]
            ku = init_k
            for sym in u:
                ku = step_k(ku, sym)
            kv = ku
            for sym in v:
                kv = step_k(kv, sym)
            g = init_g
            for sym in w:
                g = step_gap(g, sym)
            assert g in seen_g
            best_k = min(val for val in kv if val is not None)
            h_star = None
            j_star = None
            for h in range(n):
                if kv[h] == best_k:
                    h_star = h
                    break
            for j in range(n):
                if ku[j] is not None and c_table[(j, v)][h_star] is not None:
                    if lam_r * ku[j] + c_table[(j, v)][h_star] == best_k:
                        j_star = j
                        break
            assert j_star is not None
            c_min_jstar = min(val for val in c_table[(j_star, v)] if val is not None)
            assert c_table[(j_star, v)][h_star] == c_min_jstar
            for h in range(n):
                if g[h] is not None:
                    assert kv[h] - best_k == g[h]
                    jh = None
                    for j in range(n):
                        if ku[j] is not None and c_table[(j, v)][h] is not None:
                            if lam_r * ku[j] + c_table[(j, v)][h] == kv[h]:
                                jh = j
                                break
                    assert jh is not None
                    diff = c_table[(jh, v)][h] - c_min_jstar
                    assert mod_pure(diff, lam_r) == g[h]
                    res_checks = res_checks + 1
        # Verify Theorem 1 upper bound formula exceeds len(seen_g)
        short_sum = 0
        p_sig = 1
        for _ in range(r):
            short_sum = short_sum + p_sig
            p_sig = p_sig * len(sigma)
        bound = short_sum + p_sig * n * (pow_int(n + 1, n) - pow_int(n, n))
        assert len(seen_g) <= bound
        return res_checks, len(seen_g), bound

    # (1) Boker-Henzinger Fig. 1 (p. 8): lam=3, n=2, d=3, weights {-2,-1,0,1/3,1} -> scaled {-6,-3,0,1,3}, T=3, m=9
    fig1 = {
        (0, "a"): [(0, 0), (1, 1)],
        (0, "b"): [(0, -3), (1, 0)],
        (1, "a"): [(0, 3), (1, -6)],
        (1, "b"): [(0, 3)],
    }
    rc1, sg1, b1 = verify_nda("fig1", 3, 2, 3, 3, ["a", "b"], fig1)
    assert rc1 > 0 and sg1 == 5
    # (2) 3-state lam=2 complete NDA with weights {0, 1, 2, 3} (d=1, m=3, r=3)
    nda3 = {
        (0, "a"): [(0, 0), (1, 1)],
        (0, "b"): [(0, 0), (2, 2)],
        (1, "a"): [(1, 0), (2, 3)],
        (1, "b"): [(0, 1), (1, 2)],
        (2, "a"): [(0, 2), (2, 1)],
        (2, "b"): [(1, 0), (2, 3)],
    }
    rc2, sg2, b2 = verify_nda("nda3", 2, 3, 1, 3, ["a", "b"], nda3)
    assert rc2 > 0
    # (3) Boundary cases: exact 2m = lam^r, negative fractional weights, m=1, n=1
    bnd1 = {
        (0, "a"): [(0, 0), (1, 2)],
        (0, "b"): [(0, 2), (1, 0)],
        (1, "a"): [(0, 1), (1, 2)],
        (1, "b"): [(0, 0), (1, 2)],
    }
    rc_b1, sg_b1, _ = verify_nda("bnd_2m_eq_lamr", 2, 2, 1, 2, ["a", "b"], bnd1)
    negf = {
        (0, "a"): [(0, -1), (1, 2)],
        (0, "b"): [(0, 1), (1, -2)],
        (1, "a"): [(0, -2), (1, 1)],
        (1, "b"): [(0, 0), (1, -1)],
    }
    rc_nf, sg_nf, _ = verify_nda("neg_frac", 2, 2, 2, 2, ["a", "b"], negf)
    m1_nda = {
        (0, "a"): [(0, 0), (1, 1)],
        (0, "b"): [(0, 1), (1, 0)],
        (1, "a"): [(0, 0), (1, 1)],
        (1, "b"): [(1, 0)],
    }
    rc_m1, sg_m1, _ = verify_nda("m1", 2, 2, 1, 1, ["a", "b"], m1_nda)
    n1_nda = {(0, "a"): [(0, 0)], (0, "b"): [(0, 1)]}
    rc_n1, sg_n1, _ = verify_nda("n1", 2, 1, 1, 1, ["a", "b"], n1_nda)
    assert rc_b1 > 0 and rc_nf > 0 and rc_m1 > 0 and rc_n1 > 0 and sg_n1 == 1
    print(
        "THM1_SUFFIX_BOUND_OK fig1_res="
        + str(rc1)
        + " fig1_states="
        + str(sg1)
        + " nda3_res="
        + str(rc2)
        + " nda3_states="
        + str(sg2)
        + " boundary_ok=4"
    )


def check_1bit_shift_reg():
    # Theorem 3(2): weights {-lam^2, 0, 1}, |Sigma|=n, >= 2^{n-2} states.
    configs = [(2, 4), (2, 5), (3, 4)]
    total_vecs = 0
    sep_ok = 0
    for lam, n in configs:
        lam2 = lam * lam
        sigma = ["a", "b"] + [("d", j) for j in range(1, n - 1)]
        assert len(sigma) == n
        trans = {}
        for sym in ("a", "b"):
            w1 = 0 if sym == "a" else 1
            trans[(0, sym)] = [(1, 0), (2, w1)]
            edges_q0 = [(1, 0), (2, w1)]
            for j in range(2, n - 1):
                edges_q0.append((j + 1, 1))
            trans[(1, sym)] = edges_q0
            for i in range(1, n - 2):
                trans[(i + 1, sym)] = [(i + 2, 0)]
            trans[(n - 1, sym)] = [(1, 0)]
        for j in range(1, n - 1):
            sym = ("d", j)
            trans[(0, sym)] = [(1, 0)]
            for i in range(0, n - 1):
                w = -lam2 if i == j else 0
                trans[(i + 1, sym)] = [(i + 1, w)]
        # Verify completeness
        for st in range(n):
            for sym in sigma:
                assert len(trans[(st, sym)]) >= 1
        # Verify all 2^{n-2} bit tuples
        bit_tuples = all_tuples(2, n - 2)
        recs = []
        for bt in bit_tuples:
            word = ["a"] + ["a" if b == 0 else "b" for b in bt]
            costs = eval_word_scaled(lam, n, trans, word)
            assert min(c for c in costs if c is not None) == 0
            assert costs[1] == 0
            gaps = {}
            for j in range(1, n - 1):
                exp = lam * bt[n - 2 - j]
                assert costs[j + 1] == exp
                gaps[j] = exp
                # Finite d_j recovery
                cd = step_scaled_costs(lam, n, trans, costs, ("d", j))
                best_cd = min(c for c in cd if c is not None)
                assert best_cd == lam * (exp - lam2)
                assert best_cd < 0
                # Infinite d_j^omega dominance (even with 1/lam first step):
                # lam - lam^2/(lam-1) < 0 <=> (lam-1)*lam < lam^2
                assert (lam - 1) * exp < lam2
            cz = step_scaled_costs(lam, n, trans, costs, "a")
            assert min(c for c in cz if c is not None) == 0
            recs.append((bt, gaps))
            total_vecs = total_vecs + 1
        for i in range(len(recs)):
            bi, gi = recs[i]
            for j_idx in range(i + 1, len(recs)):
                bj, gj = recs[j_idx]
                for s in range(n - 2):
                    if bi[s] != bj[s]:
                        coord = n - 2 - s
                        assert gi[coord] != gj[coord]
                        sep_ok = sep_ok + 1
                        break
    print(
        "ONEBIT_SHIFT_REG_OK configs="
        + str(len(configs))
        + " total_vecs="
        + str(total_vecs)
        + " sep_checks="
        + str(sep_ok)
    )


def check_base_lam_counter():
    # Theorem 3(4): 3-state complete lam-NDA C_{lam, k} with m = 2*lam^2, k = m - lam + 1,
    # |Sigma| = lam + 2 < m + 4, yielding >= ceil(k/lam) > sqrt(m) distinct DDA states.
    configs = [2, 3, 4, 5]
    total_vals = 0
    for lam in configs:
        m = 2 * lam * lam
        k = m - lam + 1
        sigma = ["a", "d"] + [("v", v) for v in range(lam)]
        assert len(sigma) == lam + 2 and len(sigma) < m + 4
        trans = {
            (0, "a"): [(1, 0), (2, 0)],
            (1, "a"): [(1, 0)],
            (2, "a"): [(2, 0)],
            (0, "d"): [(1, 0)],
            (1, "d"): [(1, 0)],
            (2, "d"): [(2, -k)],
        }
        for v in range(lam):
            sym = ("v", v)
            trans[(0, sym)] = [(1, 0)]
            trans[(1, sym)] = [(1, 0)]
            trans[(2, sym)] = [(2, v)]
        for st in range(3):
            for sym in sigma:
                assert len(trans[(st, sym)]) >= 1
        # Exact upper limit x_max = floor((k - 1) / lam) via pure subtraction.
        x_lim = 0
        rem = k - 1
        while rem >= lam:
            rem = rem - lam
            x_lim = x_lim + 1
        count_x = x_lim + 1
        assert count_x * lam >= k and (count_x - 1) * lam < k
        # Verify count_x > sqrt(m) <=> count_x^2 > m.
        assert count_x * count_x > m
        seen_gaps = set()
        for x in range(count_x):
            # Convert x to base-lam digits via pure subtraction.
            digits = []
            tmp = x
            if tmp == 0:
                digits = []
            else:
                while tmp > 0:
                    q = 0
                    r = tmp
                    while r >= lam:
                        r = r - lam
                        q = q + 1
                    digits.append(r)
                    tmp = q
                digits.reverse()
            word = ["a"] + [("v", d) for d in digits]
            costs = eval_word_scaled(lam, 3, trans, word)
            assert costs[1] == 0
            assert costs[2] == lam * x
            assert costs[2] < k
            assert costs[2] not in seen_gaps
            seen_gaps.add(costs[2])
            cd = step_scaled_costs(lam, 3, trans, costs, "d")
            best_cd = min(c for c in cd if c is not None)
            assert best_cd == lam * (lam * x - k)
            assert best_cd < 0
            # Infinite d^omega dominance under 0-indexed convention: (lam-1)*lam*x < lam*k
            assert (lam - 1) * (lam * x) < lam * k
            total_vals = total_vals + 1
        assert len(seen_gaps) == count_x
    print(
        "BASE_LAM_COUNTER_OK configs="
        + str(len(configs))
        + " total_vals="
        + str(total_vals)
    )


def check_corollary2_refutation():
    # Verify exact integer inequality: Thm 1 bound < m^n for lam=2, m=2^{sqrt(n)}, c=2.
    # Compare log2 upper bounds via pure integer powers:
    # (2*(m+n))^r * (1 + n*(n+1)^n) < m^n
    checks = [(16, 4), (64, 8), (100, 10), (256, 16), (1024, 32)]
    strict_wins = 0
    for n, sq in checks:
        m = pow_int(2, sq)
        r = ceil_log_int(2, 2 * m)
        assert r == sq + 1
        sig = 2 * (m + n)
        lhs = pow_int(sig, r) * (2 + n * pow_int(n + 1, n))
        rhs = pow_int(m, n)
        if n >= 64:
            assert lhs < rhs
            strict_wins = strict_wins + 1
    print(
        "COROLLARY2_REFUTATION_OK n_checked="
        + str(len(checks))
        + " strict_below_mn="
        + str(strict_wins)
    )


def main():
    check_shift_reg()
    check_det_count()
    check_theorem1_suffix_bound()
    check_1bit_shift_reg()
    check_base_lam_counter()
    check_corollary2_refutation()
    ast_self_audit()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
