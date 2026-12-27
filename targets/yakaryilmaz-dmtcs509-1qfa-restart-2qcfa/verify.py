"""
Pure-integer exact verification suite for the resolution of
Yakaryilmaz & Say (DMTCS 12:4, 2010, doi:10.46298/dmtcs.509, Sec. 7 Q1-Q3).

Strictly uses exact integer arithmetic (+, -, * only; ZERO floats, ZERO /,
ZERO //, ZERO %, ZERO **, ZERO bitwise/shift ops, ZERO fractions/numpy),
enforced by a strict whitelist AST self-audit.

Verifies:
  1. Berkowitz division-free determinant over Z against direct Leibniz expansion.
  2. Q2 (1PFA^restart = 2PFA): exact constructive simulation via Tutte Directed
     Matrix-Tree + Closed Trap-Set Summation + Bounded-Pathwidth One-Way DP:
       (a) Explicit bounded-error 2PFA for L_eq = {a^n b^n} (exact cross-multiplied
           probabilities + stochasticity of every DP state/symbol transition).
       (b) 25 diverse 2PFAs with left/stay/right moves, self-loops, unreachable
           trap BSCCs, and reachable positive-probability looping states.
       (c) Exhaustive verification of the block-triangular trap-factorization
           identity det((I - P_U)^{u0 <- a}) = det((I - P_{U_halt})^{u0 <- a})
           * det(I - P_{T(w) minus T}) and det(I - P_R) >= 0 across ALL closed T.
  3. Q1-CT (2QCFA without proper quantum dark subspaces -> 1GFA -> unitary 1QFA^restart):
       (a) Complex Q[i] 2QCFAs (k=2, d=1, r=4) via exterior-algebra bordered-
           determinant 1GFA (exact integer identity).
       (b) Real 2QCFAs with classical traps (k=2 symmetric dim=3, d=2, r=6)
           via coherent closed trap-set summation + exterior-algebra 1GFA.
       (c) Purely rational orthogonal unitary dilation U_sigma in O(2D + m, Q)
           (exact integer orthogonality U^T U = Lambda^4 I, zero square roots)
           and exact 1QFA^restart single-round squared acceptance ratio.
  4. Q1 obstruction witness M_sweep:
       A 2-quantum-state, 2-classical-state 2QCFA halting w.p. 1 in 2|w|+3 steps
       from (s0, 0, |0>) with T_cl(w) = empty (all classical configurations
       except (s1, L-1) visited), yet possessing a word-dependent rotating 1D
       quantum dark subspace D_{s,i}(w) and exact integer det(Q I - T_w) == 0
       with explicit nonzero eigenvector T_w v = Q v for all tested w in {a, b}*.
"""

import ast
import itertools
import pathlib
import random


# ---------------------------------------------------------------------------
# 0. Strict whitelist AST self-audit: +, -, * only; ZERO floats/div/mod/pow/shifts/bitwise
# ---------------------------------------------------------------------------

def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "itertools", "pathlib", "random"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_augops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unops = (ast.Not, ast.USub)
    forbidden_calls = {"float", "complex", "round", "divmod", "pow", "eval", "exec", "open"}
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                assert root in allowed_imports, f"Disallowed import: {root}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed from-import")
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Float/complex literal: {node.value}"
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), f"Disallowed binop: {type(node.op)}"
        elif isinstance(node, ast.AugAssign):
            assert isinstance(node.op, allowed_augops), f"Disallowed augop: {type(node.op)}"
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unops), f"Disallowed unop: {type(node.op)}"
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in forbidden_calls, f"Forbidden call: {node.func.id}"
    return nodes


# ---------------------------------------------------------------------------
# 1. Division-free Berkowitz determinant over Z (+, -, * only)
# ---------------------------------------------------------------------------

def mat_vec_mul(M, v):
    n = len(M)
    out = [0] * n
    for i in range(n):
        s = 0
        row = M[i]
        for j in range(n):
            val = row[j]
            if val != 0:
                s += val * v[j]
        out[i] = s
    return out


def dot(u, v):
    s = 0
    for a, b in zip(u, v):
        s += a * b
    return s


def berkowitz_charpoly(A):
    """
    Returns coefficients [c_0, c_1, ..., c_n] of det(x I - A) = sum c_k x^{n-k}
    using ONLY integer +, -, *.
    """
    n = len(A)
    if n == 0:
        return [1]
    if n == 1:
        return [1, -A[0][0]]

    poly = [1, -A[n - 1][n - 1]]
    for start in range(n - 2, -1, -1):
        m = n - start
        a = A[start][start]
        R = [A[start][j] for j in range(start + 1, n)]
        C = [A[i][start] for i in range(start + 1, n)]
        M = [[A[i][j] for j in range(start + 1, n)] for i in range(start + 1, n)]

        col = [1, -a]
        vec = C
        for _ in range(m - 1):
            col.append(-dot(R, vec))
            vec = mat_vec_mul(M, vec)

        new_poly = [0] * (m + 1)
        for i in range(m + 1):
            s = 0
            j_max = i if i < m else m - 1
            for j in range(j_max + 1):
                s += col[i - j] * poly[j]
            new_poly[i] = s
        poly = new_poly
    return poly


def neg_one_pow(n):
    sign = 1
    for _ in range(n):
        sign = -sign
    return sign


def det_int(A):
    n = len(A)
    if n == 0:
        return 1
    p = berkowitz_charpoly(A)
    return neg_one_pow(n) * p[n]


def det_leibniz(A):
    n = len(A)
    total = 0
    for perm in itertools.permutations(range(n)):
        sign = 1
        for i in range(n):
            for j in range(i + 1, n):
                if perm[i] > perm[j]:
                    sign = -sign
        prod = 1
        for i in range(n):
            prod *= A[i][perm[i]]
        total += sign * prod
    return total


def test_berkowitz():
    rng = random.Random(7)
    for n in range(1, 6):
        for _ in range(5):
            A = [[rng.randint(-4, 4) for _ in range(n)] for _ in range(n)]
            assert det_int(A) == det_leibniz(A)


# ---------------------------------------------------------------------------
# 2. Q2 Verification: Exact 2PFA -> 1PFA^restart (Pure-Integer Arithmetic)
# ---------------------------------------------------------------------------

def exact_2pfa_cramer_int(s, Q_den, trans_int, word):
    """
    Integer-scaled 2PFA where trans_int[(q, sym)] is a list of (target, weight_int)
    summing to Q_den, with target in {('ACC',), ('REJ',), ('MOVE', q2, d)}.
    Returns (D, Na, Nr, U_halt_set, T_w_set, adj_map, acc_w, rej_w) where:
      D = det(Q_den * I - P_{U_halt}) > 0,
      Na = det((Q_den * I - P_{U_halt})^{u0 <- acc_w}),
      Nr = det((Q_den * I - P_{U_halt})^{u0 <- rej_w}),
      so P_acc = Na / D and P_rej = Nr / D exactly.
    """
    tape = ["<"] + list(word) + [">"]
    L = len(tape)
    N = s * L

    def vid(q, pos):
        return pos * s + q

    adj = [{} for _ in range(N)]
    acc_w = [0] * N
    rej_w = [0] * N
    for pos, sym in enumerate(tape):
        for q in range(s):
            u = vid(q, pos)
            tot = 0
            for tgt, w in trans_int[(q, sym)]:
                assert w >= 0
                tot += w
                if w == 0:
                    continue
                if tgt == ("ACC",):
                    acc_w[u] += w
                elif tgt == ("REJ",):
                    rej_w[u] += w
                else:
                    _, q2, d = tgt
                    pos2 = pos + d
                    assert 0 <= pos2 < L
                    v = vid(q2, pos2)
                    adj[u][v] = adj[u].get(v, 0) + w
            assert tot == Q_den, (q, sym, tot, Q_den)

    radj = [[] for _ in range(N)]
    for u in range(N):
        for v, w in adj[u].items():
            if w > 0:
                radj[v].append(u)
    can_halt = [acc_w[u] > 0 or rej_w[u] > 0 for u in range(N)]
    stack = [u for u in range(N) if can_halt[u]]
    while stack:
        v = stack.pop()
        for u in radj[v]:
            if not can_halt[u]:
                can_halt[u] = True
                stack.append(u)

    if not can_halt[0]:
        return 0, 0, 0, set(), set(range(N)), adj, acc_w, rej_w

    uh = [u for u in range(N) if can_halt[u]]
    uh_set = set(uh)
    tw_set = set(range(N)) - uh_set
    idx = {u: i for i, u in enumerate(uh)}
    m = len(uh)

    A = [[Q_den if i == j else 0 for j in range(m)] for i in range(m)]
    for i, u in enumerate(uh):
        for v, w in adj[u].items():
            if v in idx:
                A[i][idx[v]] -= w

    D = det_int(A)
    assert D > 0

    col0 = idx[0]
    Aa = [row[:] for row in A]
    Ar = [row[:] for row in A]
    for i, u in enumerate(uh):
        Aa[i][col0] = acc_w[u]
        Ar[i][col0] = rej_w[u]
    Na = det_int(Aa)
    Nr = det_int(Ar)
    assert Na >= 0 and Nr >= 0 and Na + Nr <= D
    return D, Na, Nr, uh_set, tw_set, adj, acc_w, rej_w


def simulate_1pfa_restart_int(s, Q_den, trans_int, word):
    """
    Pure-integer simulation of the constructed strict real-time 1PFA^restart R.
    Every step scales probabilities by S_step = (2^s) * (Q_den^s) so all DP
    weights are exact nonnegative integers. Verifies exact stochasticity at
    every reachable (state, sym) and exact total probability conservation.
    """
    tape = ["<"] + list(word) + [">"]
    L = len(tape)
    pow_Q = [1]
    pow_2 = [1]
    for _ in range(s):
        pow_Q.append(pow_Q[-1] * Q_den)
        pow_2.append(2 * pow_2[-1])
    S_step = pow_2[s] * pow_Q[s]

    dist = {"INIT": 1}
    dead_mass = 0
    acc_mass = 0
    rej_mass = 0
    restart_mass = 0

    for pos, sym in enumerate(tape):
        q_edges = []
        for q in range(s):
            agg = {}
            for tgt, w in trans_int[(q, sym)]:
                if w > 0:
                    agg[tgt] = agg.get(tgt, 0) + w
            q_edges.append(list(agg.items()))

        has_halt = [any(tgt in (("ACC",), ("REJ",)) for tgt, _ in q_edges[q]) for q in range(s)]
        left_nbrs = [set(tgt[1] for tgt, _ in q_edges[q] if tgt[0] == "MOVE" and tgt[2] == -1) for q in range(s)]
        stay_nbrs = [set(tgt[1] for tgt, _ in q_edges[q] if tgt[0] == "MOVE" and tgt[2] == 0) for q in range(s)]
        right_nbrs = [set(tgt[1] for tgt, _ in q_edges[q] if tgt[0] == "MOVE" and tgt[2] == 1) for q in range(s)]

        next_dist = {}
        if pos == L - 1:
            restart_mass += dead_mass * S_step
            next_dead = 0
        else:
            next_dead = dead_mass * S_step

        for st, st_w in dist.items():
            if st == "INIT":
                T_prev = frozenset()
                req_T = frozenset()
                pi_prev = None
                tau_prev = ("V", 0)
            else:
                T_prev, req_T, pi_prev, tau_prev = st

            row_check_sum = 0

            for bits in itertools.product((0, 1), repeat=s):
                T_cur = frozenset(q for q in range(s) if bits[q])
                valid_T = True
                if pos == 0 and 0 in T_cur:
                    valid_T = False
                if valid_T and not req_T.issubset(T_cur):
                    valid_T = False
                req_T_next = set()
                if valid_T:
                    for q in T_cur:
                        if has_halt[q] or not stay_nbrs[q].issubset(T_cur) or not left_nbrs[q].issubset(T_prev):
                            valid_T = False
                            break
                        req_T_next.update(right_nbrs[q])

                if not valid_T:
                    w_branch = pow_Q[s]
                    row_check_sum += w_branch
                    if pos == L - 1:
                        restart_mass += st_w * w_branch
                    else:
                        next_dead += st_w * w_branch
                    continue

                req_T_next = frozenset(req_T_next)
                U_cur = [q for q in range(s) if q not in T_cur]
                pad_factor = pow_Q[len(T_cur)]

                def rec_edges(idx_u, chosen, prod_w):
                    nonlocal acc_mass, rej_mass, restart_mass, next_dead, row_check_sum
                    if idx_u == len(U_cur):
                        w_branch = prod_w * pad_factor
                        row_check_sum += w_branch

                        out_map = {}
                        for q, tgt in zip(U_cur, chosen):
                            if tgt in (("ACC",), ("REJ",)):
                                out_map[q] = tgt
                            else:
                                _, q2, d = tgt
                                if d == 1:
                                    out_map[q] = ("NEXT", q2)
                                elif d == 0:
                                    out_map[q] = ("LOOP",) if q2 in T_cur else ("CUR", q2)
                                else:
                                    if q2 in T_prev:
                                        out_map[q] = ("LOOP",)
                                    else:
                                        dest = pi_prev[q2]
                                        if dest[0] == "V":
                                            r2 = dest[1]
                                            out_map[q] = ("LOOP",) if r2 in T_cur else ("CUR", r2)
                                        else:
                                            out_map[q] = dest

                        resolved = {}
                        cyclic = False
                        for q in U_cur:
                            cur = q
                            seen = set()
                            while True:
                                if cur in resolved:
                                    res_dest = resolved[cur]
                                    break
                                if cur in seen:
                                    cyclic = True
                                    break
                                seen.add(cur)
                                nxt = out_map[cur]
                                if nxt[0] == "CUR":
                                    cur = nxt[1]
                                else:
                                    res_dest = nxt
                                    break
                            if cyclic:
                                break
                            for node in seen:
                                resolved[node] = res_dest

                        if cyclic:
                            if pos == L - 1:
                                restart_mass += st_w * w_branch
                            else:
                                next_dead += st_w * w_branch
                            return

                        pi_next = tuple(
                            None if q in T_cur else (
                                ("V", resolved[q][1]) if resolved[q][0] == "NEXT" else resolved[q]
                            )
                            for q in range(s)
                        )

                        if tau_prev[0] == "V":
                            r0 = tau_prev[1]
                            if r0 in T_cur:
                                tau_next = ("LOOP",)
                            else:
                                dest0 = resolved[r0]
                                tau_next = ("V", dest0[1]) if dest0[0] == "NEXT" else dest0
                        else:
                            tau_next = tau_prev

                        if pos == L - 1:
                            assert tau_next in (("ACC",), ("REJ",), ("LOOP",))
                            if tau_next == ("ACC",):
                                acc_mass += st_w * w_branch
                            elif tau_next == ("REJ",):
                                rej_mass += st_w * w_branch
                            else:
                                restart_mass += st_w * w_branch
                        else:
                            if tau_next == ("LOOP",):
                                next_dead += st_w * w_branch
                            else:
                                nst = (T_cur, req_T_next, pi_next, tau_next)
                                next_dist[nst] = next_dist.get(nst, 0) + st_w * w_branch
                        return

                    q = U_cur[idx_u]
                    for tgt, w in q_edges[q]:
                        chosen.append(tgt)
                        rec_edges(idx_u + 1, chosen, prod_w * w)
                        chosen.pop()

                rec_edges(0, [], 1)

            assert row_check_sum == S_step, (row_check_sum, S_step)

        dist = next_dist
        dead_mass = next_dead

    total_scale = 1
    for _ in range(L):
        total_scale *= S_step
    assert acc_mass + rej_mass + restart_mass == total_scale
    assert acc_mass + rej_mass > 0
    return acc_mass, rej_mass, restart_mass


def test_q2_freivalds_leq():
    """
    Explicit 4-state bounded-error 2PFA for L_eq = {w in {a, b}* : |w|_a = |w|_b}
    with denominator Q_den = 9 (accepts w.p. 3/5 on L_eq, rejects w.p. >= 10/19 outside).
    Verifies exact identity between 2PFA and constructed 1PFA^restart R.
    """
    s = 4
    Q_den = 9
    trans = {
        (0, "<"): [(("MOVE", 0, 1), 3), (("MOVE", 1, 1), 3), (("MOVE", 2, 1), 3)],
        (1, "<"): [(("MOVE", 0, 0), 9)],
        (2, "<"): [(("MOVE", 0, 0), 9)],
        (3, "<"): [(("MOVE", 0, 0), 9)],

        (0, "a"): [(("MOVE", 0, 1), 3), (("MOVE", 3, -1), 6)],
        (1, "a"): [(("MOVE", 1, 1), 1), (("MOVE", 3, -1), 8)],
        (2, "a"): [(("MOVE", 2, 1), 9)],
        (3, "a"): [(("MOVE", 3, -1), 9)],

        (0, "b"): [(("MOVE", 0, 1), 3), (("MOVE", 3, -1), 6)],
        (1, "b"): [(("MOVE", 1, 1), 9)],
        (2, "b"): [(("MOVE", 2, 1), 1), (("MOVE", 3, -1), 8)],
        (3, "b"): [(("MOVE", 3, -1), 9)],

        (0, ">"): [(("ACC",), 9)],
        (1, ">"): [(("REJ",), 3), (("MOVE", 3, -1), 6)],
        (2, ">"): [(("REJ",), 3), (("MOVE", 3, -1), 6)],
        (3, ">"): [(("MOVE", 3, -1), 9)],
    }

    words = ["", "a", "b", "ab", "aa", "bb", "aab", "abb", "aabb"]
    for w in words:
        D, Na, Nr, _, _, _, _, _ = exact_2pfa_cramer_int(s, Q_den, trans, w)
        assert Na + Nr == D
        m_a = w.count("a")
        m_b = w.count("b")
        if m_a == m_b:
            assert 5 * Na == 3 * D
        else:
            assert 19 * Nr >= 10 * D
        pa1, pr1, _ = simulate_1pfa_restart_int(s, Q_den, trans, w)
        assert pa1 * Nr == pr1 * Na
    return len(words)


def test_q2_random_and_trap_factorization():
    """
    Tests 25 diverse 2PFAs (with stay-put, self-loops, unreachable trap BSCCs,
    and reachable positive-probability loops) and exhaustively verifies the
    block-triangular trap-factorization identity across ALL 2^N subsets T.
    """
    rng = random.Random(2026)
    Q_den = 12
    tested = 0
    loop_cases = 0

    s_toggle = 2
    for trial in range(25):
        s = s_toggle
        s_toggle = 3 if s_toggle == 2 else 2
        force_unreach_trap = (trial in (1, 4, 7, 10, 13, 16, 19, 22))
        force_reach_loop = (trial in (2, 5, 8, 11, 14, 17, 20, 23))
        trans = {}
        for sym in ["<", "a", "b", ">"]:
            dirs = [0, 1] if sym == "<" else ([-1, 0] if sym == ">" else [-1, 0, 1])
            for q in range(s):
                if force_unreach_trap and q == s - 1 and sym in ("a", "b"):
                    trans[(q, sym)] = [(("MOVE", s - 1, 0), Q_den)]
                    continue
                if force_reach_loop and q == s - 1:
                    trans[(q, sym)] = [(("MOVE", s - 1, 0), Q_den)]
                    continue
                opts = [("ACC",), ("REJ",)] + [("MOVE", q2, d) for q2 in range(s) for d in dirs]
                if force_unreach_trap and q < s - 1:
                    opts = [o for o in opts if not (o[0] == "MOVE" and o[1] == s - 1)]
                chosen = rng.sample(opts, k=3)
                w1 = rng.randint(1, 5)
                w2 = rng.randint(1, 5)
                w3 = Q_den - w1 - w2
                trans[(q, sym)] = [(chosen[0], w1), (chosen[1], w2), (chosen[2], w3)]

        for word in ["", "a", "b", "ab", "ba", "aba"]:
            D, Na, Nr, uh_set, tw_set, adj, acc_w, rej_w = exact_2pfa_cramer_int(s, Q_den, trans, word)
            if Na + Nr == 0:
                continue
            if Na + Nr < D:
                loop_cases += 1
            pa1, pr1, _ = simulate_1pfa_restart_int(s, Q_den, trans, word)
            assert pa1 * Nr == pr1 * Na, (trial, word, pa1, pr1, Na, Nr)

            if tw_set and len(uh_set) + len(tw_set) <= 9 and word == "a":
                N = s * (len(word) + 2)
                closed_count = 0
                sum_factor = 0
                for bits in itertools.product((0, 1), repeat=N):
                    T_set = {u for u in range(N) if bits[u]}
                    if 0 in T_set:
                        continue
                    is_closed = True
                    for u in T_set:
                        if acc_w[u] > 0 or rej_w[u] > 0:
                            is_closed = False
                            break
                        for v, w in adj[u].items():
                            if w > 0 and v not in T_set:
                                is_closed = False
                                break
                        if not is_closed:
                            break
                    if not is_closed:
                        continue
                    closed_count += 1
                    assert T_set.issubset(tw_set)
                    U_list = sorted(set(range(N)) - T_set)
                    R_list = sorted(tw_set - T_set)
                    uidx = {u: i for i, u in enumerate(U_list)}
                    mU = len(U_list)
                    AU = [[Q_den if i == j else 0 for j in range(mU)] for i in range(mU)]
                    for i, u in enumerate(U_list):
                        for v, w in adj[u].items():
                            if v in uidx:
                                AU[i][uidx[v]] -= w
                    AUa = [row[:] for row in AU]
                    AUr = [row[:] for row in AU]
                    c0 = uidx[0]
                    for i, u in enumerate(U_list):
                        AUa[i][c0] = acc_w[u]
                        AUr[i][c0] = rej_w[u]
                    det_Ua = det_int(AUa)
                    det_Ur = det_int(AUr)

                    mR = len(R_list)
                    ridx = {u: i for i, u in enumerate(R_list)}
                    AR = [[Q_den if i == j else 0 for j in range(mR)] for i in range(mR)]
                    for i, u in enumerate(R_list):
                        for v, w in adj[u].items():
                            if v in ridx:
                                AR[i][ridx[v]] -= w
                    det_R = det_int(AR)
                    assert det_R >= 0
                    assert det_Ua == Na * det_R
                    assert det_Ur == Nr * det_R
                    sum_factor += det_R
                assert closed_count >= 1
                assert sum_factor >= 1
            tested += 1

    assert loop_cases >= 15, f"Expected >= 15 positive-looping cases, got {loop_cases}"
    return tested, loop_cases


# ---------------------------------------------------------------------------
# 3. Q1-CT Verification: 2QCFA -> Exterior-Algebra 1GFA -> Rational Unitary 1QFA^restart
# ---------------------------------------------------------------------------

def c_mul(z1, z2):
    return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])


def c_add(z1, z2):
    return (z1[0] + z2[0], z1[1] + z2[1])


def c_conj(z):
    return (z[0], -z[1])


def mat2_mul_c(X, Y):
    res = [[(0, 0), (0, 0)], [(0, 0), (0, 0)]]
    for i in range(2):
        for j in range(2):
            s = (0, 0)
            for k in range(2):
                s = c_add(s, c_mul(X[i][k], Y[k][j]))
            res[i][j] = s
    return res


def mat2_dag_c(X):
    return [[c_conj(X[j][i]) for j in range(2)] for i in range(2)]


BASIS_H2 = [
    [[(1, 0), (0, 0)], [(0, 0), (0, 0)]],
    [[(0, 0), (0, 0)], [(0, 0), (1, 0)]],
    [[(0, 0), (1, 0)], [(1, 0), (0, 0)]],
    [[(0, 0), (0, -1)], [(0, 1), (0, 0)]],
]


def herm_to_vec_int(H):
    assert H[0][0][1] == 0 and H[1][1][1] == 0
    assert H[0][1][0] == H[1][0][0] and H[0][1][1] == -H[1][0][1]
    return [H[0][0][0], H[1][1][0], H[0][1][0], -H[0][1][1]]


def kraus_superop_4x4_int(K):
    Kd = mat2_dag_c(K)
    M = [[0] * 4 for _ in range(4)]
    for j in range(4):
        Y = mat2_mul_c(mat2_mul_c(K, BASIS_H2[j]), Kd)
        col = herm_to_vec_int(Y)
        for i in range(4):
            M[i][j] = col[i]
    return M


def kraus_trace_func_4_int(K):
    M = kraus_superop_4x4_int(K)
    return [M[0][j] + M[1][j] for j in range(4)]


def wedge_col_int(form_dict, col_vec):
    out = {}
    for basis, coeff in form_dict.items():
        if coeff == 0:
            continue
        for idx, val in col_vec:
            if idx in basis:
                continue
            neg = False
            for b in basis:
                if b > idx:
                    neg = not neg
            nb = tuple(sorted(basis + (idx,)))
            c = coeff * val
            if neg:
                c = -c
            nv = out.get(nb, 0) + c
            if nv == 0:
                out.pop(nb, None)
            else:
                out[nb] = nv
    return out


def exterior_step_int(r, Q_scale, state_dict, C_mat, B_mat, A_mat, h_vec):
    cur = {}
    for basis, coeff in state_dict.items():
        nb = tuple(3 * r if x == 2 * r else x for x in basis)
        cur[nb] = coeff

    for c in range(r):
        col_vec = []
        for row in range(r):
            v = -C_mat[row][c]
            if v != 0:
                col_vec.append((row, v))
        for row in range(r):
            v = (Q_scale if row == c else 0) - B_mat[row][c]
            if v != 0:
                col_vec.append((r + row, v))
        for row in range(r):
            v = -A_mat[row][c]
            if v != 0:
                col_vec.append((2 * r + row, v))
        if h_vec[c] != 0:
            col_vec.append((3 * r, h_vec[c]))
        cur = wedge_col_int(cur, col_vec)
        if not cur:
            return {}

    prefix = tuple(range(r))
    nxt = {}
    for basis, coeff in cur.items():
        if basis[:r] == prefix:
            rem = tuple(x - r for x in basis[r:])
            nxt[rem] = coeff
    return nxt


def compute_bordered_det_1gfa_int(r, Q_scale, blocks, z0, h_vecs):
    state = {}
    prefix = tuple(range(r))
    for row in range(r):
        if z0[row] != 0:
            state[prefix + (r + row,)] = -z0[row]
    for i, (C_i, B_i, A_i) in enumerate(blocks):
        state = exterior_step_int(r, Q_scale, state, C_i, B_i, A_i, h_vecs[i])
    return state.get(tuple(range(r)) + (2 * r,), 0)


def exact_2qcfa_cramer_int(r, Q_scale, blocks, z0, a_vecs, r_vecs):
    L = len(blocks)
    N = r * L
    M = [[Q_scale if i == j else 0 for j in range(N)] for i in range(N)]
    for i, (C_i, B_i, A_i) in enumerate(blocks):
        for row in range(r):
            for col in range(r):
                if i > 0:
                    M[(i - 1) * r + row][i * r + col] -= C_i[row][col]
                M[i * r + row][i * r + col] -= B_i[row][col]
                if i < L - 1:
                    M[(i + 1) * r + row][i * r + col] -= A_i[row][col]
    D = det_int(M)

    def bordered(h_vecs):
        B = [row[:] + [0] for row in M]
        for row in range(r):
            B[row][N] = -z0[row]
        last_row = [h_vecs[i][c] for i in range(L) for c in range(r)] + [0]
        B.append(last_row)
        return det_int(B)

    return D, bordered(a_vecs), bordered(r_vecs)


def test_q1_complex_2qcfa_1gfa():
    U_list = [
        [[(3, 0), (-4, 0)], [(4, 0), (3, 0)]],
        [[(0, 3), (4, 0)], [(4, 0), (0, 3)]],
        [[(5, 0), (0, 0)], [(0, 0), (0, 5)]],
        [[(3, 0), (0, 4)], [(0, 4), (3, 0)]],
    ]
    for U in U_list:
        P = mat2_mul_c(mat2_dag_c(U), U)
        assert P == [[(25, 0), (0, 0)], [(0, 0), (25, 0)]]

    Q_scale = 625
    rng = random.Random(314)
    z0 = [1, 0, 0, 0]
    tested = 0

    for trial in range(10):
        sd = {}
        for sym in ["<", "a", "b", ">"]:
            dirs = [0, 1] if sym == "<" else ([-1, 0] if sym == ">" else [-1, 0, 1])
            actions = [("ACC",), ("REJ",)] + [("MOVE", d) for d in dirs]
            ws = [2, 2, 2, 2, 3]
            C = [[0] * 4 for _ in range(4)]
            B = [[0] * 4 for _ in range(4)]
            A = [[0] * 4 for _ in range(4)]
            avec = [0] * 4
            rvec = [0] * 4
            for w in ws:
                act = rng.choice(actions)
                U = rng.choice(U_list)
                K = [[(U[i][j][0] * w, U[i][j][1] * w) for j in range(2)] for i in range(2)]
                if act == ("ACC",):
                    tf = kraus_trace_func_4_int(K)
                    avec = [avec[j] + tf[j] for j in range(4)]
                elif act == ("REJ",):
                    tf = kraus_trace_func_4_int(K)
                    rvec = [rvec[j] + tf[j] for j in range(4)]
                else:
                    M4 = kraus_superop_4x4_int(K)
                    d = act[1]
                    target = C if d == -1 else (B if d == 0 else A)
                    for i in range(4):
                        for j in range(4):
                            target[i][j] += M4[i][j]
            sd[sym] = (C, B, A, avec, rvec)

        for word in ["", "a", "b", "ab"]:
            tape = ["<"] + list(word) + [">"]
            blocks = [(sd[s][0], sd[s][1], sd[s][2]) for s in tape]
            avecs = [sd[s][3] for s in tape]
            rvecs = [sd[s][4] for s in tape]
            D, Na_ex, Nr_ex = exact_2qcfa_cramer_int(4, Q_scale, blocks, z0, avecs, rvecs)
            assert D > 0
            assert Na_ex + Nr_ex == D
            Na_1gfa = compute_bordered_det_1gfa_int(4, Q_scale, blocks, z0, avecs)
            Nr_1gfa = compute_bordered_det_1gfa_int(4, Q_scale, blocks, z0, rvecs)
            assert Na_1gfa == Na_ex
            assert Nr_1gfa == Nr_ex
            tested += 1
    return tested


def test_q1_classical_traps_coherent_sum():
    def sym2_superop(K):
        a, b = K[0]
        c, d = K[1]
        return [
            [a * a, b * b, 2 * a * b],
            [c * c, d * d, 2 * c * d],
            [a * c, b * d, a * d + b * c],
        ]

    def sym2_trace(K):
        M = sym2_superop(K)
        return [M[0][j] + M[1][j] for j in range(3)]

    O1 = [[3, -4], [4, 3]]
    O2 = [[4, 3], [-3, 4]]
    O3 = [[5, 0], [0, -5]]
    Q_scale = 625

    def scale_k(O, w):
        return [[O[i][j] * w for j in range(2)] for i in range(2)]

    def build_sym(spec0, trap_dirs):
        assert sum(w * w for _, w, _ in spec0) == 25
        assert sum(w * w for _, w, _ in trap_dirs) == 25
        C = [[0] * 6 for _ in range(6)]
        B = [[0] * 6 for _ in range(6)]
        A = [[0] * 6 for _ in range(6)]
        avec = [0] * 6
        rvec = [0] * 6
        for tgt, w, O in spec0:
            K = scale_k(O, w)
            if tgt == ("ACC",):
                tf = sym2_trace(K)
                for j in range(3):
                    avec[j] += tf[j]
            elif tgt == ("REJ",):
                tf = sym2_trace(K)
                for j in range(3):
                    rvec[j] += tf[j]
            else:
                _, q2, d = tgt
                M3 = sym2_superop(K)
                mat = C if d == -1 else (B if d == 0 else A)
                for i in range(3):
                    for j in range(3):
                        mat[3 * q2 + i][j] += M3[i][j]
        for d, w, O in trap_dirs:
            M3_trap = sym2_superop(scale_k(O, w))
            mat = C if d == -1 else (B if d == 0 else A)
            for i in range(3):
                for j in range(3):
                    mat[3 + i][3 + j] += M3_trap[i][j]
        return C, B, A, avec, rvec

    sd = {
        "<": build_sym(
            [(("MOVE", 0, 1), 3, O1), (("MOVE", 1, 1), 2, O2), (("ACC",), 2, O1), (("REJ",), 2, O3), (("MOVE", 0, 0), 2, O2)],
            [(0, 3, O1), (1, 4, O2)],
        ),
        "a": build_sym(
            [(("MOVE", 0, 1), 2, O2), (("MOVE", 0, -1), 2, O1), (("MOVE", 1, -1), 2, O3), (("ACC",), 3, O1), (("REJ",), 2, O2)],
            [(-1, 3, O2), (1, 4, O1)],
        ),
        "b": build_sym(
            [(("MOVE", 0, 1), 3, O1), (("MOVE", 0, -1), 2, O3), (("MOVE", 1, 1), 2, O2), (("ACC",), 2, O2), (("REJ",), 2, O1)],
            [(0, 3, O3), (-1, 4, O1)],
        ),
        ">": build_sym(
            [(("MOVE", 0, -1), 2, O2), (("MOVE", 1, -1), 2, O1), (("ACC",), 3, O3), (("REJ",), 2, O1), (("MOVE", 0, 0), 2, O2)],
            [(-1, 3, O1), (0, 4, O2)],
        ),
    }

    z0_full = [1, 0, 0, 0, 0, 0]
    z0_s0 = [1, 0, 0]
    tested = 0

    for word in ["", "a", "b", "ab"]:
        tape = ["<"] + list(word) + [">"]
        L = len(tape)
        blocks_full = [(sd[s][0], sd[s][1], sd[s][2]) for s in tape]
        avecs_full = [sd[s][3] for s in tape]
        rvecs_full = [sd[s][4] for s in tape]
        D_full, Na_full, Nr_full = exact_2qcfa_cramer_int(6, Q_scale, blocks_full, z0_full, avecs_full, rvecs_full)
        assert D_full == 0 and Na_full == 0 and Nr_full == 0

        blocks_u = [
            ([[sd[s][0][i][j] for j in range(3)] for i in range(3)],
             [[sd[s][1][i][j] for j in range(3)] for i in range(3)],
             [[sd[s][2][i][j] for j in range(3)] for i in range(3)])
            for s in tape
        ]
        avecs_u = [sd[s][3][:3] for s in tape]
        rvecs_u = [sd[s][4][:3] for s in tape]
        D_u, Na_u, Nr_u = exact_2qcfa_cramer_int(3, Q_scale, blocks_u, z0_s0, avecs_u, rvecs_u)
        assert D_u > 0 and Na_u > 0 and Nr_u > 0 and Na_u + Nr_u < D_u

        # 3. Single-pass strictly one-way linear 1GFA computing
        #      tilde_Na(w) = sum_{T classically closed, (0,0) not in T} Q^{3|T|} N_a(T; w)
        #    State at boundary i: dict[(T_prev_mask, req_cur_mask) -> exterior_form_dict].
        #    Crucially, for s in T_cur we ONLY replace columns of s with Q_scale * e_s
        #    (leaving ALL rows of columns s in U_cur unmodified -> block-lower-triangular!).
        #    Wait: check closedness of T locally using classical adjacency of nonzero Kraus blocks!
        def run_trap_sum_1gfa(use_acc):
            # Precompute classical transition adjacency per symbol
            # Classical states are {0, 1}; state s has edge to (s2, d) if corresponding 3x3 block is nonzero.
            def block_nonzero(mat, r0, c0):
                for rr in range(3):
                    for cc in range(3):
                        if mat[r0 + rr][c0 + cc] != 0:
                            return True
                return False

            def vec_nonzero(vec, c0):
                return any(vec[c0 + cc] != 0 for cc in range(3))

            init_form = {}
            prefix = tuple(range(6))
            for row in range(6):
                if z0_full[row] != 0:
                    init_form[prefix + (6 + row,)] = -z0_full[row]
            # State keyed by (T_prev_tuple, req_cur_tuple) of 0/1 flags
            dp = {((0, 0), (0, 0)): init_form}

            for pos, sym in enumerate(tape):
                C0, B0, A0, av0, rv0 = sd[sym]
                h0 = av0 if use_acc else rv0
                has_halt = [vec_nonzero(av0, 3 * s_id) or vec_nonzero(rv0, 3 * s_id) for s_id in range(2)]
                left_nb = [{s2 for s2 in range(2) if block_nonzero(C0, 3 * s2, 3 * s1)} for s1 in range(2)]
                stay_nb = [{s2 for s2 in range(2) if block_nonzero(B0, 3 * s2, 3 * s1)} for s1 in range(2)]
                right_nb = [{s2 for s2 in range(2) if block_nonzero(A0, 3 * s2, 3 * s1)} for s1 in range(2)]

                nxt_dp = {}
                for (T_prev_t, req_t), form_dict in dp.items():
                    T_prev = {q for q in range(2) if T_prev_t[q]}
                    req_set = {q for q in range(2) if req_t[q]}
                    for T_cur_t in itertools.product((0, 1), repeat=2):
                        T_cur = {q for q in range(2) if T_cur_t[q]}
                        if pos == 0 and 0 in T_cur:
                            continue
                        if not req_set.issubset(T_cur):
                            continue
                        ok_T = True
                        req_next = set()
                        for q in T_cur:
                            if has_halt[q] or not stay_nb[q].issubset(T_cur) or not left_nb[q].issubset(T_prev):
                                ok_T = False
                                break
                            req_next.update(right_nb[q])
                        if not ok_T:
                            continue
                        req_next_t = tuple(1 if q in req_next else 0 for q in range(2))

                        # Build modified column-block i: ONLY columns belonging to s in T_cur
                        # become Q_scale * e_{s, alpha} (C=0, B=0 -> Q_scale*I - B = Q_scale*I, A=0, h=0)!
                        # Columns belonging to s in U_cur are 100% UNMODIFIED (including off-diagonal rows into T)!
                        C_i = [[0 if T_cur_t[0 if c < 3 else 1] else C0[r][c] for c in range(6)] for r in range(6)]
                        B_i = [[0 if T_cur_t[0 if c < 3 else 1] else B0[r][c] for c in range(6)] for r in range(6)]
                        A_i = [[0 if T_cur_t[0 if c < 3 else 1] else A0[r][c] for c in range(6)] for r in range(6)]
                        h_i = [0 if T_cur_t[0 if c < 3 else 1] else h0[c] for c in range(6)]

                        out_form = exterior_step_int(6, Q_scale, form_dict, C_i, B_i, A_i, h_i)
                        if not out_form:
                            continue
                        key = (T_cur_t, req_next_t)
                        if key not in nxt_dp:
                            nxt_dp[key] = out_form
                        else:
                            acc_f = nxt_dp[key]
                            for bk, bv in out_form.items():
                                nv = acc_f.get(bk, 0) + bv
                                if nv == 0:
                                    acc_f.pop(bk, None)
                                else:
                                    acc_f[bk] = nv
                dp = nxt_dp

            final_key = tuple(range(6)) + (12,)
            return sum(f.get(final_key, 0) for (t_t, req_t), f in dp.items() if req_t == (0, 0))

        sum_Na = run_trap_sum_1gfa(True)
        sum_Nr = run_trap_sum_1gfa(False)
        assert sum_Na > 0 and sum_Nr > 0
        assert sum_Na * Nr_u == sum_Nr * Na_u
        tested += 1
    return tested


def four_squares(n):
    assert n >= 0
    lim = 0
    while (lim + 1) * (lim + 1) <= n:
        lim += 1
    for a in range(lim, -1, -1):
        rem1 = n - a * a
        for b in range(a, -1, -1):
            if b * b > rem1:
                continue
            rem2 = rem1 - b * b
            for c in range(b, -1, -1):
                if c * c > rem2:
                    continue
                rem3 = rem2 - c * c
                d = 0
                while (d + 1) * (d + 1) <= rem3:
                    d += 1
                if d <= c and d * d == rem3:
                    assert a * a + b * b + c * c + d * d == n
                    return (a, b, c, d)
    raise AssertionError(f"Lagrange failed for {n}")


def test_rational_unitary_dilation():
    D = 3
    M_mats = {
        "<": [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
        "a": [[2, -1, 1], [1, 1, -2], [0, 2, 1]],
        "b": [[1, 2, 0], [-1, 1, 1], [2, 0, -1]],
    }
    F_end = [[1, -2, 1], [2, 1, -1]]

    c_off_map = {}
    max_diag = 0
    for key, mat in list(M_mats.items()) + [("$", F_end)]:
        rows_n = len(mat)
        G = [[sum(mat[r][i] * mat[r][j] for r in range(rows_n)) for j in range(D)] for i in range(D)]
        c_rows = []
        diag = [G[i][i] for i in range(D)]
        for i in range(D):
            for j in range(i + 1, D):
                gij = G[i][j]
                if gij != 0:
                    row = [0] * D
                    row[i] = 1
                    row[j] = -gij
                    c_rows.append(row)
                    diag[i] += 1
                    diag[j] += gij * gij
        c_off_map[key] = (c_rows, diag)
        for d_val in diag:
            if d_val > max_diag:
                max_diag = d_val

    Lam = 1
    while Lam * Lam < max_diag:
        Lam += 1
    Lam2 = Lam * Lam
    Lam4 = Lam2 * Lam2

    m_rows = 3 + 4 * D
    U_unitaries = {}
    for sym in ["<", "a", "b"]:
        M = M_mats[sym]
        c_rows, diag = c_off_map[sym]
        C = [r[:] for r in c_rows]
        while len(C) < 3:
            C.append([0] * D)
        for i in range(D):
            xs = four_squares(Lam2 - diag[i])
            for x in xs:
                row = [0] * D
                row[i] = x
                C.append(row)
        assert len(C) == m_rows
        K = M + C
        for i in range(D):
            for j in range(D):
                val = sum(K[r][i] * K[r][j] for r in range(D + m_rows))
                assert val == (Lam2 if i == j else 0)

        N_core = 2 * D + m_rows
        H = D + m_rows
        U = [[0] * (N_core + 2) for _ in range(N_core + 2)]
        for r in range(H):
            for c in range(D):
                U[r][c] = Lam * K[r][c]
            for c in range(H):
                kkt = sum(K[r][t] * K[c][t] for t in range(D))
                U[r][D + c] = (Lam2 if r == c else 0) - kkt
        for r in range(D):
            for c in range(H):
                U[H + r][D + c] = Lam * K[c][r]
        U[N_core][N_core] = Lam2
        U[N_core + 1][N_core + 1] = Lam2

        N_tot = N_core + 2
        for i in range(N_tot):
            for j in range(N_tot):
                val = sum(U[r][i] * U[r][j] for r in range(N_tot))
                assert val == (Lam4 if i == j else 0)
        U_unitaries[sym] = U

    c_rows, diag = c_off_map["$"]
    C_end = [r[:] for r in c_rows]
    while len(C_end) < 3:
        C_end.append([0] * D)
    for i in range(D):
        xs = four_squares(Lam2 - diag[i])
        for x in xs:
            row = [0] * D
            row[i] = x
            C_end.append(row)
    H_end = D + m_rows + 2
    K_end = C_end + [[0] * D for _ in range(D)] + F_end
    assert len(K_end) == H_end
    for i in range(D):
        for j in range(D):
            val = sum(K_end[r][i] * K_end[r][j] for r in range(H_end))
            assert val == (Lam2 if i == j else 0)

    N_tot = D + H_end
    U_end = [[0] * N_tot for _ in range(N_tot)]
    for r in range(D):
        for c in range(H_end):
            U_end[r][D + c] = Lam * K_end[c][r]
    for r in range(H_end):
        for c in range(D):
            U_end[D + r][c] = Lam * K_end[r][c]
        for c in range(H_end):
            kkt = sum(K_end[r][t] * K_end[c][t] for t in range(D))
            U_end[D + r][D + c] = (Lam2 if r == c else 0) - kkt

    for i in range(N_tot):
        for j in range(N_tot):
            val = sum(U_end[r][i] * U_end[r][j] for r in range(N_tot))
            assert val == (Lam4 if i == j else 0)

    for word in ["", "a", "b", "ab", "ba", "aba"]:
        v = [1, 0, 0]
        for sym in ["<"] + list(word):
            v = mat_vec_mul(M_mats[sym], v)
        Na = dot(F_end[0], v)
        Nr = dot(F_end[1], v)

        psi = [0] * N_tot
        psi[0] = 1
        for sym in ["<"] + list(word):
            psi = mat_vec_mul(U_unitaries[sym], psi)
            assert psi[N_tot - 2] == 0 and psi[N_tot - 1] == 0
            for j in range(D, N_tot):
                psi[j] = 0
        psi = mat_vec_mul(U_end, psi)
        for j in range(D):
            assert psi[j] == 0
        amp_acc = psi[N_tot - 2]
        amp_rej = psi[N_tot - 1]
        p_acc_scaled = amp_acc * amp_acc
        p_rej_scaled = amp_rej * amp_rej
        assert p_acc_scaled * (Nr * Nr) == p_rej_scaled * (Na * Na)
        assert p_acc_scaled + p_rej_scaled > 0
    return N_tot, Lam


# ---------------------------------------------------------------------------
# 4. Q1 Obstruction Witness M_sweep
# ---------------------------------------------------------------------------

def test_q1_dark_subspace_witness():
    def sym2_superop(K):
        a, b = K[0]
        c, d = K[1]
        return [
            [a * a, b * b, 2 * a * b],
            [c * c, d * d, 2 * c * d],
            [a * c, b * d, a * d + b * c],
        ]

    Q_scale = 25
    I5 = [[5, 0], [0, 5]]
    Oa = [[3, -4], [4, 3]]
    Ob = [[4, -3], [3, 4]]
    OaT = [[3, 4], [-4, 3]]
    ObT = [[4, 3], [-3, 4]]
    P1 = [[0, 0], [0, 5]]

    M_I = sym2_superop(I5)
    M_Oa = sym2_superop(Oa)
    M_Ob = sym2_superop(Ob)
    M_OaT = sym2_superop(OaT)
    M_ObT = sym2_superop(ObT)
    M_P1 = sym2_superop(P1)

    dark_at_cell1 = {}

    for word in ["", "a", "b", "ab", "ba"]:
        tape = ["<"] + list(word) + [">"]
        L = len(tape)
        r = 6
        N = r * L
        T_mat = [[0] * N for _ in range(N)]

        def add_block(src_pos, src_s, dst_pos, dst_s, M3):
            sr0 = src_pos * r + src_s * 3
            dr0 = dst_pos * r + dst_s * 3
            for i in range(3):
                for j in range(3):
                    T_mat[dr0 + i][sr0 + j] += M3[i][j]

        add_block(0, 0, 1, 0, M_I)
        add_block(0, 1, 1, 0, M_P1)
        add_block(L - 1, 0, L - 2, 1, M_I)
        add_block(L - 1, 1, L - 2, 1, M_I)
        for i in range(1, L - 1):
            sym = tape[i]
            add_block(i, 0, i + 1, 0, M_Oa if sym == "a" else M_Ob)
            add_block(i, 1, i - 1, 1, M_OaT if sym == "a" else M_ObT)

        v = [0] * N
        v[0] = 1
        steps = 2 * len(word) + 2
        scale_pow = 1
        for _ in range(steps):
            v = mat_vec_mul(T_mat, v)
            scale_pow *= Q_scale
        for idx_k in range(N):
            if idx_k == 3:
                assert v[idx_k] == scale_pow
            else:
                assert v[idx_k] == 0
        v_after = mat_vec_mul(T_mat, v)
        assert all(x == 0 for x in v_after)

        A_mat = [[(Q_scale if i == j else 0) - T_mat[i][j] for j in range(N)] for i in range(N)]
        assert det_int(A_mat) == 0

        cycle_len = 2 * L - 2
        v_cur = [0] * N
        v_cur[4] = 1
        orbit = [v_cur]
        for _ in range(cycle_len - 1):
            v_cur = mat_vec_mul(T_mat, v_cur)
            orbit.append(v_cur)
        v_dark = [0] * N
        pow_q = 1
        for t in range(cycle_len - 1, -1, -1):
            orb = orbit[t]
            for idx_k in range(N):
                v_dark[idx_k] += orb[idx_k] * pow_q
            pow_q *= Q_scale
        assert any(x != 0 for x in v_dark)
        Tv = mat_vec_mul(T_mat, v_dark)
        assert Tv == [Q_scale * x for x in v_dark]

        if word in ("a", "b"):
            dark_at_cell1[word] = v_dark[2 * r : 2 * r + 3]

    da = dark_at_cell1["a"]
    db = dark_at_cell1["b"]
    assert da[0] * db[1] != da[1] * db[0]


def compute_unbordered_det_1gfa_int(r, Q_scale, blocks):
    """Unbordered exterior-algebra sweep in /\\^r(R^r_prev + R^r_cur) computing +det(Q I - T_w)."""
    state = {tuple(range(r)): 1}
    for C_i, B_i, A_i in blocks:
        cur = dict(state)
        for c in range(r):
            col_vec = []
            for row in range(r):
                v = -C_i[row][c]
                if v != 0:
                    col_vec.append((row, v))
            for row in range(r):
                v = (Q_scale if row == c else 0) - B_i[row][c]
                if v != 0:
                    col_vec.append((r + row, v))
            for row in range(r):
                v = -A_i[row][c]
                if v != 0:
                    col_vec.append((2 * r + row, v))
            cur = wedge_col_int(cur, col_vec)
            if not cur:
                return 0
        prefix = tuple(range(r))
        nxt = {}
        for basis, coeff in cur.items():
            if basis[:r] == prefix:
                rem = tuple(x - r for x in basis[r:])
                nxt[rem] = coeff
        state = nxt
    return state.get(tuple(range(r)), 0)


def test_q1_odd_r_sign_and_unbordered_D():
    """
    Regression check for odd r = d k^2 (r=1, k=1, d=1):
    Verifies that per-step (-1)^r scaling eliminates the (-1)^{rL} sign flip on
    odd-length words and matches the unbordered 1GFA D_tilde(w) = +det(Q I - T_w) > 0,
    so N_a_tilde(w) - lambda * D_tilde(w) has the exact right sign on ALL |w|.
    """
    Q_scale = 3
    # Move right w.p. 0 on < (stay/acc/rej only -> wait: move right w.p. 1 on <,a,b; at > acc 2/3, rej 1/3).
    z0 = [1]
    sd = {
        "<": ([[0]], [[0]], [[3]], [0], [0]),
        "a": ([[0]], [[0]], [[3]], [0], [0]),
        "b": ([[0]], [[0]], [[3]], [0], [0]),
        ">": ([[0]], [[0]], [[0]], [2], [1]),
    }
    checked = 0
    for word in ["", "a", "ab", "aba"]:
        tape = ["<"] + list(word) + [">"]
        L = len(tape)
        blocks = [(sd[s][0], sd[s][1], sd[s][2]) for s in tape]
        avecs = [sd[s][3] for s in tape]
        rvecs = [sd[s][4] for s in tape]
        D_ex, Na_ex, Nr_ex = exact_2qcfa_cramer_int(1, Q_scale, blocks, z0, avecs, rvecs)
        assert D_ex > 0 and 3 * Na_ex == 2 * D_ex and 3 * Nr_ex == D_ex

        raw_Na = compute_bordered_det_1gfa_int(1, Q_scale, blocks, z0, avecs)
        raw_Nr = compute_bordered_det_1gfa_int(1, Q_scale, blocks, z0, rvecs)
        step_sign = neg_one_pow(1 * L)
        adj_Na = step_sign * raw_Na
        adj_Nr = step_sign * raw_Nr
        D_unb = compute_unbordered_det_1gfa_int(1, Q_scale, blocks)
        assert D_unb == D_ex and D_unb > 0
        assert adj_Na == Na_ex and adj_Nr == Nr_ex
        # At cutpoint lambda = 1/2 (cross-multiplied by 2): 2*adj_Na - D_unb > 0 for ALL |w|!
        assert 2 * adj_Na - D_unb > 0
        # Verify unadjusted raw_Na actually flipped sign on odd L (|w| in {1, 3})!
        if step_sign == -1:
            assert 2 * raw_Na - D_unb < 0
        checked += 1
    return checked


if __name__ == "__main__":
    nodes = ast_self_audit()
    test_berkowitz()
    n_leq = test_q2_freivalds_leq()
    n_rand, n_loop = test_q2_random_and_trap_factorization()
    n_q1c = test_q1_complex_2qcfa_1gfa()
    n_q1t = test_q1_classical_traps_coherent_sum()
    n_oddr = test_q1_odd_r_sign_and_unbordered_D()
    n_tot_u, lam_u = test_rational_unitary_dilation()
    test_q1_dark_subspace_witness()
    print(
        f"CLEAN_YAKARYILMAZ_DMTCS509_OK "
        f"nodes={nodes} q2_leq={n_leq} q2_rand={n_rand} q2_loop={n_loop} "
        f"q1_complex={n_q1c} q1_traps={n_q1t} q1_oddr={n_oddr} "
        f"rat_unitary_dim={n_tot_u} lam={lam_u}"
    )
