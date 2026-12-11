from fractions import Fraction
import itertools


def f_zero():
    return Fraction(0, 1)


def f_one():
    return Fraction(1, 1)


def f_div(a, b):
    assert b != 0
    return a * Fraction(b.denominator, b.numerator)


def f_pow(x, e):
    res = f_one()
    base = x
    k = e
    while k > 0:
        if k & 1:
            res = res * base
        base = base * base
        k >>= 1
    return res


def eye(n):
    return [
        [f_one() if i == j else f_zero() for j in range(n)]
        for i in range(n)
    ]


def zeros(m, n):
    return [[f_zero() for _ in range(n)] for _ in range(m)]


def mat_T(A):
    if not A:
        return []
    m = len(A)
    n = len(A[0])
    return [[A[i][j] for i in range(m)] for j in range(n)]


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_mul(A, B):
    m = len(A)
    k = len(B)
    n = len(B[0])
    return [
        [sum((A[i][t] * B[t][j] for t in range(k)), f_zero()) for j in range(n)]
        for i in range(m)
    ]


def mat_vec(A, v):
    return [
        sum((A[i][j] * v[j] for j in range(len(v))), f_zero())
        for i in range(len(A))
    ]


def vec_dot(u, v):
    return sum((u[i] * v[i] for i in range(len(u))), f_zero())


def vec_add(u, v):
    return [u[i] + v[i] for i in range(len(u))]


def mat_trace(A):
    return sum((A[i][i] for i in range(len(A))), f_zero())


def is_zero_mat(A):
    return all(x == 0 for row in A for x in row)


def is_sym(A):
    n = len(A)
    return all(A[i][j] == A[j][i] for i in range(n) for j in range(n))


def mat_inv(A):
    n = len(A)
    M = [A[i][:] + [f_one() if i == j else f_zero() for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = None
        for row in range(col, n):
            if M[row][col] != 0:
                piv = row
                break
        assert piv is not None, "Singular matrix"
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        inv_pv = Fraction(pv.denominator, pv.numerator)
        M[col] = [x * inv_pv for x in M[col]]
        for row in range(n):
            if row != col and M[row][col] != 0:
                f = M[row][col]
                M[row] = [M[row][j] - f * M[col][j] for j in range(2 * n)]
    return [M[i][n:] for i in range(n)]


def det_exact(A):
    n = len(A)
    if n == 0:
        return f_one()
    M = [row[:] for row in A]
    sign = f_one()
    det = f_one()
    for col in range(n):
        piv = None
        for row in range(col, n):
            if M[row][col] != 0:
                piv = row
                break
        if piv is None:
            return f_zero()
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
            sign = -sign
        pv = M[col][col]
        det = det * pv
        inv_pv = Fraction(pv.denominator, pv.numerator)
        for row in range(col + 1, n):
            if M[row][col] != 0:
                f = M[row][col] * inv_pv
                for j in range(col + 1, n):
                    M[row][j] = M[row][j] - f * M[col][j]
    return sign * det


def is_pos_def(A):
    assert is_sym(A), "Matrix must be symmetric"
    n = len(A)
    for k in range(1, n + 1):
        sub = [A[i][:k] for i in range(k)]
        if det_exact(sub) <= 0:
            return False
    return True


def is_pos_semidef(A):
    assert is_sym(A), "Matrix must be symmetric"
    n = len(A)
    # Exact symmetric LDL^T / principal-minor test via simultaneous row-col pivoting
    M = [row[:] for row in A]
    for k in range(n):
        # Check diagonal entries in remaining submatrix
        piv = None
        for i in range(k, n):
            if M[i][i] < 0:
                return False
            if M[i][i] > 0 and piv is None:
                piv = i
        if piv is None:
            # All remaining diagonals are 0; must be identically 0 to be PSD
            for i in range(k, n):
                for j in range(k, n):
                    if M[i][j] != 0:
                        return False
            return True
        if piv != k:
            M[k], M[piv] = M[piv], M[k]
            for row in M:
                row[k], row[piv] = row[piv], row[k]
        pv = M[k][k]
        inv_pv = Fraction(pv.denominator, pv.numerator)
        for i in range(k + 1, n):
            f = M[i][k] * inv_pv
            for j in range(k + 1, n):
                M[i][j] = M[i][j] - f * M[k][j]
        for i in range(k + 1, n):
            M[i][k] = f_zero()
            M[k][i] = f_zero()
    return True


def proj_onto_cols(cols, dim):
    if not cols:
        return zeros(dim, dim)
    U = mat_T(cols)  # dim x k
    UT = cols        # k x dim
    G = mat_mul(UT, U)
    assert is_pos_def(G), "Spanning columns must be linearly independent"
    Ginv = mat_inv(G)
    return mat_mul(mat_mul(U, Ginv), UT)


# =====================================================================
# SUITE 1: Lemma 5.2 (Universal Chain-DFA 1QFA Theorem)
# =====================================================================

def build_exact_chain_1qfa(r, transitions, delta=None):
    if r == 0:
        # Depth-0 chain DFA: 1 non-halting state
        ops = {}
        for sym, tr in transitions.items():
            assert len(tr) == 1 and tr[0] in (0, -1)
            if tr[0] == 0:
                ops[sym] = ([[f_one()]], [[f_zero()]])
            else:
                ops[sym] = ([[f_zero()]], [[f_one()]])
        return [f_one()], f_one(), ops, [[f_one()]], [f_one()], Fraction(1, 2)

    if delta is None:
        delta = Fraction(1, 50 * r * r)
    dim = r + 1
    eps = [f_pow(delta, (1 << r) - (1 << (r - j))) for j in range(dim)]
    # Verify convexity identity: eps[j]^2 / eps[i] <= delta * eps[r] for all 0 <= i < j <= r
    for i in range(dim):
        for j in range(i + 1, dim):
            assert f_div(eps[j] * eps[j], eps[i]) <= delta * eps[r]
            assert f_div(eps[j], eps[i]) <= delta

    v = [[eps[m] if m >= j else f_zero() for m in range(dim)] for j in range(dim)]
    I_dim = eye(dim)
    ops = {}
    for sym, tr in transitions.items():
        assert len(tr) == dim
        S = [j for j in range(dim) if tr[j] == j]
        A = [j for j in range(dim) if tr[j] == j + 1]
        R = [j for j in range(dim) if tr[j] == -1]
        assert len(S) + len(A) + len(R) == dim
        assert r not in A

        P_H = proj_onto_cols([v[j] for j in S], dim)
        Q_H = mat_sub(I_dim, P_H)
        P_SA = proj_onto_cols([v[j] for j in S + A], dim)
        P_Rperp = mat_sub(I_dim, P_SA)

        # Orthogonal projection and disjointness checks
        assert is_sym(P_H) and is_zero_mat(mat_sub(mat_mul(P_H, P_H), P_H))
        assert is_sym(P_Rperp) and is_zero_mat(mat_sub(mat_mul(P_Rperp, P_Rperp), P_Rperp))
        assert is_zero_mat(mat_mul(P_H, P_Rperp))

        if A:
            X_cols = [mat_vec(Q_H, v[j]) for j in A]
            Y_cols = [mat_vec(Q_H, v[j + 1]) for j in A]
            X = mat_T(X_cols)
            Y = mat_T(Y_cols)
            XTX = mat_mul(X_cols, X)
            YTY = mat_mul(Y_cols, Y)
            assert is_pos_def(XTX)
            # Exact contraction I - B^T B > 0 on A_eff <=> X^T X - Y^T Y > 0
            assert is_pos_def(mat_sub(XTX, YTY)), f"B not strict contraction on {sym}"
            B = mat_mul(mat_mul(Y, mat_inv(XTX)), X_cols)
        else:
            B = zeros(dim, dim)

        assert is_zero_mat(mat_mul(P_H, B))
        assert is_zero_mat(mat_mul(B, P_H))
        assert is_zero_mat(mat_mul(B, P_Rperp))

        W = mat_add(P_H, mat_mul(B, Q_H))
        assert is_zero_mat(mat_mul(W, P_Rperp))
        # Exact isometry condition: I - W^T W - P_Rperp >= 0
        assert is_pos_semidef(mat_sub(mat_sub(I_dim, mat_mul(mat_T(W), W)), P_Rperp))

        # Exact self-loop and zero-reject-leak identities
        for j in S:
            assert mat_vec(W, v[j]) == v[j]
            assert all(x == 0 for x in mat_vec(P_Rperp, v[j]))
        for j in A:
            assert all(x == 0 for x in mat_vec(P_Rperp, v[j]))

        ops[sym] = (W, P_Rperp)

    P_prev = proj_onto_cols([v[j] for j in range(r)], dim)
    P_acc_end = mat_sub(I_dim, P_prev)
    assert is_sym(P_acc_end) and is_zero_mat(mat_sub(mat_mul(P_acc_end, P_acc_end), P_acc_end))
    for j in range(r):
        assert all(x == 0 for x in mat_vec(P_acc_end, v[j]))

    v0_norm2 = vec_dot(v[0], v[0])
    eta_r = Fraction(1, 8) * eps[r] * eps[r]
    return v[0], v0_norm2, ops, P_acc_end, eps, eta_r


def eval_exact_chain_1qfa(v0, v0_norm2, ops, P_acc_end, stream, accept_at_end=True):
    psi = v0[:]
    bias_scaled = f_zero()
    for sym in stream:
        W, P_R = ops[sym]
        psi_R = mat_vec(P_R, psi)
        bias_scaled = bias_scaled - vec_dot(psi_R, psi_R)
        psi = mat_vec(W, psi)
    if accept_at_end:
        psi_acc = mat_vec(P_acc_end, psi)
        pa = vec_dot(psi_acc, psi_acc)
        pr = vec_dot(psi, psi) - pa
        bias_scaled = bias_scaled + pa - pr
    else:
        bias_scaled = bias_scaled - vec_dot(psi, psi)
    delta_p = f_div(bias_scaled, Fraction(2, 1) * v0_norm2)
    p_acc = Fraction(1, 2) + delta_p
    p_rej = Fraction(1, 2) - delta_p
    assert p_acc + p_rej == f_one()
    assert f_zero() <= p_acc <= f_one()
    assert f_zero() <= p_rej <= f_one()
    return p_acc, p_rej


def run_chain_dfa(r, transitions, s):
    st = 0
    for ch in s:
        if st == -1:
            return False
        st = transitions[ch][st]
    return st == r


def suite1_chain_dfas():
    cases = [
        (
            "0*1+0+ (r=2)",
            2,
            ["0", "1"],
            {"0": [0, 2, 2], "1": [1, 1, -1]},
            Fraction(1, 20),
            6,
            ["000001111100000", "0001110001000111", "111111111111111", "000000000000000"],
        ),
        (
            "L_bad = {b,c}*a{a,c}*b{a,b}* (r=2)",
            2,
            ["a", "b", "c"],
            {"a": [1, 1, 2], "b": [0, 2, 2], "c": [0, 1, -1]},
            Fraction(1, 20),
            5,
            ["cbcbcbacacacababbaba", "cbcbcbacacacababbabc", "bbbbccccaaaaaccccaaa"],
        ),
        (
            "Adversarial depth-3 chain (consec advances + mid-rejects)",
            3,
            ["a", "b", "c", "d"],
            {
                "a": [1, 2, 3, -1],
                "b": [0, 1, 2, 3],
                "c": [0, -1, 2, 3],
                "d": [1, 1, -1, 3],
            },
            Fraction(1, 450),  # exact Lemma 5.2 formula delta = 1 / (50 * r^2)
            4,
            ["bbbbbdaabbbbbbccbbbb", "bbbbbdaabbbbbbccbbba", "bbbbbadbbbccbbba", "bbbbbbbdbbbbbb"],
        ),
    ]
    for name, r, alph, tr, delta, max_len, long_words in cases:
        v0, v0_n2, ops, P_acc, eps, eta_r = build_exact_chain_1qfa(r, tr, delta)
        tested = 0
        min_gap = f_one()
        for L in range(max_len + 1):
            for tup in itertools.product(alph, repeat=L):
                s = "".join(tup)
                in_L = run_chain_dfa(r, tr, s)
                pa, pr = eval_exact_chain_1qfa(v0, v0_n2, ops, P_acc, s)
                gap = (pa - Fraction(1, 2)) if in_L else (pr - Fraction(1, 2))
                assert gap >= eta_r, f"{name} failed gap on {s}: {gap} < {eta_r}"
                if gap < min_gap:
                    min_gap = gap
                tested += 1
        for s in long_words:
            in_L = run_chain_dfa(r, tr, s)
            pa, pr = eval_exact_chain_1qfa(v0, v0_n2, ops, P_acc, s)
            gap = (pa - Fraction(1, 2)) if in_L else (pr - Fraction(1, 2))
            assert gap >= eta_r, f"{name} failed long word {s}: {gap} < {eta_r}"
            tested += 1
        print(f"[OK] Suite 1 ({name}): {tested} strings verified, all gaps >= eta_r = (1/8)*eps_r^2")


# =====================================================================
# SUITE 2: Theorem C (End-to-End 1-Query Eraser-Witness Protocol for ER)
# =====================================================================

def compute_sccs(states, alphabet, delta_fn):
    # Kosaraju's algorithm for deterministic SCCs
    adj = {q: [delta_fn(q, a) for a in alphabet] for q in states}
    radj = {q: [] for q in states}
    for q in states:
        for nxt in adj[q]:
            radj[nxt].append(q)
    visited = set()
    order = []

    def dfs1(u):
        visited.add(u)
        for v in adj[u]:
            if v not in visited:
                dfs1(v)
        order.append(u)

    for q in states:
        if q not in visited:
            dfs1(q)

    visited.clear()
    sccs = []

    def dfs2(u, comp):
        visited.add(u)
        comp.append(u)
        for v in radj[u]:
            if v not in visited:
                dfs2(v, comp)

    for q in reversed(order):
        if q not in visited:
            comp = []
            dfs2(q, comp)
            comp.sort()
            sccs.append(tuple(comp))
    return sccs


def is_in_ER(states, alphabet, delta_fn):
    sccs = compute_sccs(states, alphabet, delta_fn)
    for C in sccs:
        C_set = set(C)
        for a in alphabet:
            seen = set()
            for q in C:
                nxt = delta_fn(q, a)
                if nxt in C_set:
                    if nxt in seen:
                        return False, sccs
                    seen.add(nxt)
    return True, sccs


def build_theorem_C_protocol(states, alphabet, delta_fn, s0, F_set, delta_override=None):
    ok, sccs = is_in_ER(states, alphabet, delta_fn)
    assert ok, "DFA not in ER"
    scc_of = {}
    for idx, C in enumerate(sccs):
        for q in C:
            scc_of[q] = idx
    c0_idx = scc_of[s0]

    # Extend each SCC partial injection to a bijection pi_{C, sigma}
    pi_map = {}
    for idx, C in enumerate(sccs):
        C_set = set(C)
        for a in alphabet:
            mapping = {}
            used = set()
            unmapped = []
            for q in C:
                nxt = delta_fn(q, a)
                if nxt in C_set:
                    mapping[q] = nxt
                    used.add(nxt)
                else:
                    unmapped.append(q)
            remaining = [q for q in C if q not in used]
            assert len(unmapped) == len(remaining)
            for q, tgt in zip(unmapped, remaining):
                mapping[q] = tgt
            # Verify exact bijection on C
            assert set(mapping.values()) == C_set
            pi_map[(idx, a)] = mapping

    # Enumerate all simple SCC paths starting from c0_idx and all witnesses W
    # Edge list between distinct SCCs
    scc_edges = {}
    for idx, C in enumerate(sccs):
        C_set = set(C)
        for q in C:
            for a in alphabet:
                nxt = delta_fn(q, a)
                if nxt not in C_set:
                    nxt_idx = scc_of[nxt]
                    scc_edges.setdefault((idx, nxt_idx), []).append((q, a, nxt))

    witnesses = []

    def enum_paths(path_sccs, path_edges):
        r = len(path_edges)
        if r == 0:
            witnesses.append((tuple(path_sccs), (), ()))
        else:
            for g_tuple in itertools.product(*(sccs[c] for c in path_sccs[1:])):
                witnesses.append((tuple(path_sccs), tuple(path_edges), g_tuple))
        last = path_sccs[-1]
        for nxt_idx in range(len(sccs)):
            if nxt_idx not in path_sccs and (last, nxt_idx) in scc_edges:
                for edge in scc_edges[(last, nxt_idx)]:
                    enum_paths(path_sccs + [nxt_idx], path_edges + [edge])

    enum_paths([c0_idx], [])
    K = len(witnesses)
    R_max = max(len(W[1]) for W in witnesses)
    if R_max == 0:
        eta_uniform = Fraction(1, 2)
    else:
        d_unif = delta_override if delta_override is not None else Fraction(1, 50 * R_max * R_max)
        eps_R = f_pow(d_unif, (1 << R_max) - 1)
        eta_uniform = Fraction(1, 8) * eps_R * eps_R

    # Build the 0-query 1QFA M_W for each witness W
    machines = []
    for W in witnesses:
        path_sccs, path_edges, g_tail = W
        r = len(path_edges)
        g_vec = (s0,) + g_tail
        G_W = list(itertools.product(*(sccs[c] for c in path_sccs)))
        # Build chain transitions over G_W x alphabet
        tr = {}
        for u_vec in G_W:
            for a in alphabet:
                u_next = tuple(pi_map[(path_sccs[j], a)][u_vec[j]] for j in range(r + 1))
                row = []
                for j in range(r + 1):
                    c_idx = path_sccs[j]
                    nxt_state = delta_fn(u_vec[j], a)
                    if nxt_state in sccs[c_idx]:
                        row.append(j)
                    elif (
                        j < r
                        and u_vec[j] == path_edges[j][0]
                        and a == path_edges[j][1]
                        and u_next[j + 1] == path_edges[j][2]
                    ):
                        row.append(j + 1)
                    else:
                        row.append(-1)
                tr[(u_vec, a)] = row
        d_use = (delta_override if (delta_override is not None and r > 0) else None)
        v0, v0_n2, ops, P_acc, eps, eta_r = build_exact_chain_1qfa(r, tr, d_use)
        assert eta_r >= eta_uniform
        machines.append((W, g_vec, tr, v0, v0_n2, ops, P_acc))

    theta = f_div(eta_uniform, Fraction(2 * K, 1))
    return witnesses, machines, pi_map, eta_uniform, theta


def run_dfa_general(delta_fn, s0, F_set, s):
    q = s0
    for ch in s:
        q = delta_fn(q, ch)
    return q in F_set


def eval_witness_machine(machine, pi_map, F_set, s):
    W, g_vec, tr, v0, v0_n2, ops, P_acc = machine
    path_sccs, path_edges, _ = W
    r = len(path_edges)
    u = g_vec
    stream = []
    for ch in s:
        stream.append((u, ch))
        u = tuple(pi_map[(path_sccs[j], ch)][u[j]] for j in range(r + 1))
    in_L_W = run_chain_dfa(r, tr, stream) and (u[r] in F_set)
    pa, pr = eval_exact_chain_1qfa(v0, v0_n2, ops, P_acc, stream, accept_at_end=(u[r] in F_set))
    return in_L_W, pa, pr


def suite2_theorem_C_ER_protocols():
    # Example 1: Odd = {0^m 1 z : |z|_0 odd} over {0, 1}
    # States: 0 (s0), 1 (s1, even 0s after 1), 2 (t1, odd 0s after 1, accepting)
    def delta_odd(q, a):
        if q == 0:
            return 0 if a == "0" else 1
        if q == 1:
            return 2 if a == "0" else 1
        return 1 if a == "0" else 2

    # Example 2: H_2 (2-stage chain of 2-state permutation SCCs over {0, 1})
    # s0=0 -> {s1=1, t1=2} -> {s2=3, t2=4}; accepting = {4}
    # Naive eraser protocol uses 2 queries; Theorem C collapses it to 1 query!
    def delta_H2(q, a):
        if q == 0:
            return 0 if a == "0" else 1
        if q == 1:
            return 2 if a == "0" else 1
        if q == 2:
            return 1 if a == "0" else 3
        if q == 3:
            return 4 if a == "0" else 3
        return 3 if a == "0" else 4

    # Verify Zero is NOT in ER (Lemma 2.5)
    def delta_zero(q, a):
        return 1 if a == "0" else 0

    ok_zero, _ = is_in_ER([0, 1], ["0", "1"], delta_zero)
    assert not ok_zero, "Zero must NOT be in ER"
    ok_odd, _ = is_in_ER([0, 1, 2], ["0", "1"], delta_odd)
    assert ok_odd, "Odd must be in ER"
    ok_h2, _ = is_in_ER([0, 1, 2, 3, 4], ["0", "1"], delta_H2)
    assert ok_h2, "H_2 must be in ER"

    for name, states, delta_fn, s0, F_set, d_ov, max_len in [
        ("Odd (depth 1)", [0, 1, 2], delta_odd, 0, {2}, Fraction(1, 50), 6),
        ("H_2 (depth 2, naive 2-query -> 1-query collapse)", [0, 1, 2, 3, 4], delta_H2, 0, {4}, Fraction(1, 20), 7),
    ]:
        witnesses, machines, pi_map, eta, theta = build_theorem_C_protocol(
            states, ["0", "1"], delta_fn, s0, F_set, delta_override=d_ov
        )
        K = len(witnesses)
        inv_K = Fraction(1, K)
        target_gap = theta  # eta / (2K)
        tested = 0
        for L in range(max_len + 1):
            for tup in itertools.product(["0", "1"], repeat=L):
                s = "".join(tup)
                in_L = run_dfa_general(delta_fn, s0, F_set, s)
                valid_W = []
                probs = []
                for idx, m in enumerate(machines):
                    in_LW, pa, pr = eval_witness_machine(m, pi_map, F_set, s)
                    if in_LW:
                        valid_W.append(idx)
                        assert pa >= Fraction(1, 2) + eta
                    else:
                        assert pr >= Fraction(1, 2) + eta
                    probs.append((pa, pr))
                # Verify exact witness equivalence L = union_W L_W (and uniqueness!)
                if in_L:
                    assert len(valid_W) == 1, f"{name}: expected unique witness on {s}, got {len(valid_W)}"
                    w_star = valid_W[0]
                    # Honest 1-query prover erases ONLY a_{w_star}
                    p_acc_hon = inv_K * probs[w_star][0] + Fraction(K - 1, K) * (Fraction(1, 2) - theta)
                    assert p_acc_hon >= Fraction(1, 2) + target_gap
                else:
                    assert len(valid_W) == 0, f"{name}: false witness on {s}"
                    # Soundness against ALL extreme cheating prover erasure profiles p_W in {0, 1}
                    # (Since total p_rej is affine in (p_1, ..., p_K) in [0,1]^K, minimum occurs at an extreme point!)
                    # Minimum rejection probability over all p_W in [0, 1]:
                    p_rej_min = f_zero()
                    for idx in range(K):
                        # At p_W = 0: rej = 1/2 + theta; at p_W = 1: rej = probs[idx][1] >= 1/2 + eta
                        p_rej_min = p_rej_min + inv_K * min(Fraction(1, 2) + theta, probs[idx][1])
                    assert p_rej_min >= Fraction(1, 2) + target_gap
                tested += 1
        print(f"[OK] Suite 2 ({name}, K={K} witnesses): {tested} strings verified, exact 1-query completeness & soundness >= 1/2 + eta/(2K)")


# =====================================================================
# SUITE 3: Theorem B (Exact Degree-k Phase Decomposition & Trace Absorber)
# =====================================================================

def suite3_theorem_B_phase_and_absorber():
    # Construct a genuine rational orthogonal 2-interaction-bounded 1qfa verifier V
    # with quantum superposition (Pythagorean 3/5, 4/5 rotation) and destructive interference!
    # Alphabet Sigma = {"0", "1"}
    # Communication alphabet Gamma = {"#", "a"} (index 0="#", 1="a")
    # States Q = {q0, q1, q2, q3, qacc, qrej} (Qnon={0,1,2,3}, Qacc={4}, Qrej={5}), dim(V)=6, dim(M)=2, D=12.
    # Basis index in V x M: 2*q + g (g=0 for "#", g=1 for "a").
    # Evolution:
    # - At cent: |q0, #> -> (3/5)|q0, #> + (4/5)|q1, a>  (QUERY 1 on branch q1; 0-query on branch q0!)
    # - Prover P (2014-committed, 2-cell private tape in {0, 1, 2}):
    #     Step 1: swaps |a, 0> <-> |#, 1> (erases query 1 into fresh tape state 1, leaving |#, 0> fixed!)
    #     Step 2: swaps |a, 0> <-> |#, 2> and |a, 1> <-> |#, 2>? No, must be unitary:
    #             swaps |a, 0> <-> |#, 2> and |a, 1> <-> |#, 3> (private tape dim 4: states 0,1,2,3!).
    #     Step >=3: identity!
    # - Verifier V_0:
    #     |q0, #> -> (3/5)|q0, #> + (4/5)|q2, a>   (branch q0 makes Query 1)
    #     |q1, #> -> (4/5)|q1, #> + (3/5)|q2, a>   (branch q1 makes Query 2!)
    #     |q2, #> -> |q3, #>                       (NO more queries from q2, q3!)
    #     |q3, #> -> |q3, #>
    #     |q, a>  -> |qrej, #>                     (un-erased query immediately halts!)
    # - Verifier V_1:
    #     |q0, #> -> |q1, #>  (wait: must be orthogonal to |q1, #> -> ...!)
    #     Let's define V_0, V_1 as exact 12x12 rational orthogonal matrices!
    D = 12
    c3 = Fraction(3, 5)
    c4 = Fraction(4, 5)

    def idx(q, g):
        return 2 * q + g

    def check_orthogonal(U):
        assert is_zero_mat(mat_sub(mat_mul(mat_T(U), U), eye(len(U)))), "Not orthogonal"

    # Build V_cent: rotates |q0,#> (0) and |q1,a> (3) by (3/5, 4/5)
    V_cent = eye(D)
    i0, i1 = idx(0, 0), idx(1, 1)
    V_cent[i0][i0] = c3
    V_cent[i1][i0] = c4
    V_cent[i0][i1] = -c4
    V_cent[i1][i1] = c3
    check_orthogonal(V_cent)

    # Build V_0:
    # - Rotate |q0,#> (0) and |q2,a> (5) by (3/5, 4/5) -> q0 can make Query 1 into q2,a!
    # - Rotate |q1,#> (2) and |q3,a> (7) by (4/5, 3/5) -> q1 (which already made Query 1) can make Query 2 into q3,a!
    # - |q2,#> (4) -> |q2,#> (4), |q3,#> (6) -> |q3,#> (6): NO further queries!
    # - Remaining non-blank |q0,a>(1), |q1,a>(3), |q4,a>(9), |q5,a>(11) swap with halting states |qrej,#>(10) etc.
    V_0 = eye(D)
    a0, a1 = idx(0, 0), idx(2, 1)
    V_0[a0][a0], V_0[a1][a0], V_0[a0][a1], V_0[a1][a1] = c3, c4, -c4, c3
    b0, b1 = idx(1, 0), idx(3, 1)
    V_0[b0][b0], V_0[b1][b0], V_0[b0][b1], V_0[b1][b1] = c4, c3, -c3, c4
    # Swap |q1,a>(3) <-> |qrej,#>(10) so un-erased query halts!
    V_0[3][3] = V_0[10][10] = f_zero()
    V_0[3][10] = V_0[10][3] = f_one()
    check_orthogonal(V_0)

    # Build V_1:
    # - Mixes |q2,#>(4) and |q3,#>(6) by (3/5, 4/5) (interfering branches in non-query subspace!)
    # - Rotates |q0,#>(0) and |qrej,#>(10) by (4/5, 3/5) (halting decay!)
    # - Rotates |q1,#>(2) and |qacc,#>(8) by (3/5, 4/5) (halting decay!)
    V_1 = eye(D)
    V_1[4][4], V_1[6][4], V_1[4][6], V_1[6][6] = c3, c4, -c4, c3
    V_1[0][0], V_1[10][0], V_1[0][10], V_1[10][10] = c4, c3, -c3, c4
    V_1[2][2], V_1[8][2], V_1[2][8], V_1[8][8] = c3, c4, -c4, c3
    check_orthogonal(V_1)

    # Projectors E_non (q in {0,1,2,3}), Pi_blank (g=0), Pi_query (g=1)
    E_non = zeros(D, D)
    Pi_blank = zeros(D, D)
    Pi_query = zeros(D, D)
    for q in range(6):
        for g in range(2):
            k = idx(q, g)
            if q < 4:
                E_non[k][k] = f_one()
            if g == 0:
                Pi_blank[k][k] = f_one()
            else:
                Pi_query[k][k] = f_one()

    # Verify exact Trace Absorber identities (Lemma 4.2) on V_0, V_1!
    K_map = {"0": mat_mul(Pi_blank, mat_mul(E_non, V_0)), "1": mat_mul(Pi_blank, mat_mul(E_non, V_1))}
    J_map = {"0": mat_mul(Pi_query, mat_mul(E_non, V_0)), "1": mat_mul(Pi_query, mat_mul(E_non, V_1))}
    T_map = {"0": mat_mul(E_non, V_0), "1": mat_mul(E_non, V_1)}

    def compute_KM_T(word):
        K_cur = eye(D)
        T_cur = eye(D)
        M_cur = zeros(D, D)
        for ch in word:
            JK = mat_mul(J_map[ch], K_cur)
            M_cur = mat_add(M_cur, mat_mul(mat_T(JK), JK))
            K_cur = mat_mul(K_map[ch], K_cur)
            T_cur = mat_mul(T_map[ch], T_cur)
        return K_cur, M_cur, T_cur

    I_D = eye(D)
    test_pairs = [("0", "1"), ("01", "00"), ("10", "01"), ("001", "101")]
    for u, v in test_pairs:
        Ku, Mu, Tu = compute_KM_T(u)
        Kv, Mv, Tv = compute_KM_T(v)
        Kuv, Muv, Tuv = compute_KM_T(u + v)
        # Check M_{uv} == M_u + K_u^T M_v K_u
        rhs = mat_add(Mu, mat_mul(mat_mul(mat_T(Ku), Mv), Ku))
        assert is_zero_mat(mat_sub(Muv, rhs))
        # Check 0 <= M_u <= I_D and monotonicity tr(M_u) <= tr(M_{uv}) <= D
        assert is_pos_semidef(Mu) and is_pos_semidef(mat_sub(I_D, Mu))
        assert f_zero() <= mat_trace(Mu) <= mat_trace(Muv) <= Fraction(D, 1)
        # Check 0 <= T_{uv}^T T_{uv} <= T_u^T T_u <= I_D
        TuTTu = mat_mul(mat_T(Tu), Tu)
        TuvTTuv = mat_mul(mat_T(Tuv), Tuv)
        assert is_pos_semidef(TuvTTuv)
        assert is_pos_semidef(mat_sub(TuTTu, TuvTTuv))
        assert is_pos_semidef(mat_sub(I_D, TuTTu))
        assert f_zero() <= mat_trace(TuvTTuv) <= mat_trace(TuTTu) <= Fraction(D, 1)

    # Now verify Exact Degree-k Phase Decomposition (Lemma 4.1) on input x = "010" with k = 2!
    # Private tape P has dimension P_dim = 4 (basis states 0, 1, 2, 3; initial state 0 = #^inf).
    # Global space: V (6) x M (2) x P (4) = dim 48. Index: 4*(2*q + g) + p.
    P_dim = 4
    G_dim = D * P_dim

    def gidx(q, g, p):
        return P_dim * (2 * q + g) + p

    def lift_V(A_D):
        # A_D tensor I_P
        R = zeros(G_dim, G_dim)
        for i in range(D):
            for j in range(D):
                if A_D[i][j] != 0:
                    for p in range(P_dim):
                        R[P_dim * i + p][P_dim * j + p] = A_D[i][j]
        return R

    def lift_P(U_MP):
        # I_V tensor U_MP (U_MP is 8x8 indexed by 4*g + p)
        R = zeros(G_dim, G_dim)
        for q in range(6):
            for g1 in range(2):
                for p1 in range(P_dim):
                    for g2 in range(2):
                        for p2 in range(P_dim):
                            val = U_MP[P_dim * g1 + p1][P_dim * g2 + p2]
                            if val != 0:
                                R[gidx(q, g1, p1)][gidx(q, g2, p2)] = val
        return R

    # Build 2014-committed prover operations U_P1, U_P2, U_P3 on M (2) x P (4) = dim 8:
    # Step 1 (S_0 = {0}): swaps (a, 0) <-> (#, 1); fixes (#, 0)!
    U_P1 = eye(2 * P_dim)
    U_P1[4 + 0][4 + 0] = U_P1[0 + 1][0 + 1] = f_zero()
    U_P1[4 + 0][0 + 1] = U_P1[0 + 1][4 + 0] = f_one()
    check_orthogonal(U_P1)
    assert U_P1[0][0] == f_one()  # (C-2014) on S_0={0}

    # Step 2 (S_1 = {0, 1}): swaps (a, 0) <-> (#, 2) and (a, 1) <-> (#, 3); fixes (#, 0) and (#, 1)!
    U_P2 = eye(2 * P_dim)
    for p_in, p_out in [(0, 2), (1, 3)]:
        U_P2[4 + p_in][4 + p_in] = U_P2[p_out][p_out] = f_zero()
        U_P2[4 + p_in][p_out] = U_P2[p_out][4 + p_in] = f_one()
    check_orthogonal(U_P2)
    assert U_P2[0][0] == f_one() and U_P2[1][1] == f_one()  # (C-2014) on S_1={0,1}

    # Step 3, 4: identity (also (C-2014)!)
    U_P3 = eye(2 * P_dim)
    U_P4 = eye(2 * P_dim)

    V_steps = [lift_V(mat_mul(E_non, V_cent)), lift_V(mat_mul(E_non, V_0)), lift_V(mat_mul(E_non, V_1)), lift_V(mat_mul(E_non, V_0))]
    P_steps = [lift_P(U_P1), lift_P(U_P2), lift_P(U_P3), lift_P(U_P4)]
    L_blank = lift_V(Pi_blank)
    L_query = lift_V(Pi_query)

    # Track polynomial coefficients Psi[r] for r = 0, 1, 2, 3, 4 (degree up to 4)
    max_deg = 4
    Psi = [[f_zero() for _ in range(G_dim)] for _ in range(max_deg + 1)]
    Psi[0][gidx(0, 0, 0)] = f_one()

    for t in range(4):
        # Verifier move
        Psi_odd = [mat_vec(V_steps[t], Psi[r]) for r in range(max_deg + 1)]
        # Verify Exact Degree-2 Truncation: Pi_q |Psi_{2t-1, r}> == 0 for all r >= 2!
        for r in range(2, max_deg + 1):
            q_part = mat_vec(L_query, Psi_odd[r])
            assert all(x == 0 for x in q_part), f"Nonzero query at degree r={r}, step t={t}"
        # Verify Parseval norm bound: sum_r ||Psi_{2t-1, r}||^2 <= 1
        norm_sum_odd = sum((vec_dot(Psi_odd[r], Psi_odd[r]) for r in range(max_deg + 1)), f_zero())
        assert norm_sum_odd <= f_one()

        # Prover move: Psi_even[r] = U_P (Pi_# Psi_odd[r] + Pi_q Psi_odd[r-1])
        Psi_even = []
        for r in range(max_deg + 1):
            b_part = mat_vec(L_blank, Psi_odd[r])
            q_prev = mat_vec(L_query, Psi_odd[r - 1]) if r >= 1 else [f_zero() for _ in range(G_dim)]
            Psi_even.append(mat_vec(P_steps[t], vec_add(b_part, q_prev)))
        # Verify exact truncation: Psi_even[r] == 0 for all r > 2!
        for r in range(3, max_deg + 1):
            assert all(x == 0 for x in Psi_even[r])
        norm_sum_even = sum((vec_dot(Psi_even[r], Psi_even[r]) for r in range(max_deg + 1)), f_zero())
        assert norm_sum_even <= f_one()
        Psi = Psi_even

    # Verify exact reconstruction at z = 1 matches direct simulation of (P, V) on "010"
    phi_direct = [f_zero() for _ in range(G_dim)]
    phi_direct[gidx(0, 0, 0)] = f_one()
    for t in range(4):
        phi_direct = mat_vec(P_steps[t], mat_vec(V_steps[t], phi_direct))
    phi_recon = [sum((Psi[r][i] for r in range(3)), f_zero()) for i in range(G_dim)]
    assert phi_direct == phi_recon
    # Also verify non-triviality: degrees 0, 1, 2 are ALL nonzero!
    assert vec_dot(Psi[0], Psi[0]) > 0
    assert vec_dot(Psi[1], Psi[1]) > 0
    assert vec_dot(Psi[2], Psi[2]) > 0
    print("[OK] Suite 3 (Theorem B): Exact Degree-2 Phase Decomposition, Parseval bound, and Trace Absorber matrix identities verified")


# =====================================================================
# SUITE 4: Lemma 3.1 (Powers-Stormer Inequality on Non-Commuting Rational PSD Matrices)
# =====================================================================

def suite4_powers_stormer():
    # Construct non-commuting rational PSD matrices A, B where X = A - B has rational eigenbasis!
    # Orthogonal matrix Q = (1/5) * [[3, -4], [4, 3]]
    Q = [
        [Fraction(3, 5), Fraction(-4, 5)],
        [Fraction(4, 5), Fraction(3, 5)],
    ]
    QT = mat_T(Q)
    assert is_zero_mat(mat_sub(mat_mul(QT, Q), eye(2)))

    # Pick X = Q diag(lambda1, lambda2) Q^T with lambda1 > 0, lambda2 < 0
    # and pick any rational PSD B (non-commuting with Q!) such that A = B + X is PSD!
    # E.g. X = Q diag(2, -1) Q^T, B = [[5, 1], [1, 4]] (PSD, non-commuting with X!)
    D_X = [[Fraction(2, 1), f_zero()], [f_zero(), Fraction(-1, 1)]]
    X = mat_mul(mat_mul(Q, D_X), QT)
    B = [[Fraction(5, 1), Fraction(1, 1)], [Fraction(1, 1), Fraction(4, 1)]]
    A = mat_add(B, X)
    assert is_pos_def(A) and is_pos_def(B)
    # Confirm A and B do NOT commute!
    assert not is_zero_mat(mat_sub(mat_mul(A, B), mat_mul(B, A)))

    # Exact sign matrix S = P_+ - P_- = Q diag(1, -1) Q^T
    S = mat_mul(mat_mul(Q, [[f_one(), f_zero()], [f_zero(), -f_one()]]), QT)
    # Verify algebraic identity A^2 - B^2 == (1/2)((A+B)X + X(A+B))
    A2_m_B2 = mat_sub(mat_mul(A, A), mat_mul(B, B))
    ApB = mat_add(A, B)
    rhs = mat_add(mat_mul(ApB, X), mat_mul(X, ApB))
    rhs_half = [[Fraction(1, 2) * val for val in row] for row in rhs]
    assert is_zero_mat(mat_sub(A2_m_B2, rhs_half))

    # Verify tr(S (A^2 - B^2)) == tr((A+B)|X|) >= tr(X^2) == ||A - B||_2^2
    abs_X = mat_mul(mat_mul(Q, [[Fraction(2, 1), f_zero()], [f_zero(), f_one()]]), QT)
    lhs_tr = mat_trace(mat_mul(S, A2_m_B2))
    mid_tr = mat_trace(mat_mul(ApB, abs_X))
    hs_sq = mat_trace(mat_mul(X, X))
    assert lhs_tr == mid_tr
    assert mid_tr >= hs_sq
    print(f"[OK] Suite 4 (Lemma 3.1 Powers-Stormer): tr(S(A^2-B^2)) = {lhs_tr} >= ||A-B||_2^2 = {hs_sq} on non-commuting PSD matrices")


def main():
    suite1_chain_dfas()
    suite2_theorem_C_ER_protocols()
    suite3_theorem_B_phase_and_absorber()
    suite4_powers_stormer()
    print("PASS")


if __name__ == "__main__":
    main()
