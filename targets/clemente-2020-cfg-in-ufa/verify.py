#!/usr/bin/env python3
"""
Exact zero-float, zero-truediv verification script for targets/clemente-2020-cfg-in-ufa/PROOF.md:
  "Exact Complexity of CFG <= UFA and CFG <= k-AFA: PTIME-Completeness via Tensor-Span Saturation"

Implements verbatim every construction and algorithm from PROOF.md using ONLY exact integer arithmetic
(zero float literals, zero float() calls, zero ast.Div '/'):
  1. Lemma 1: Linear-time CFG binarization (arbitrary RHS lengths, eps-rules, unit rules, terminals in long RHS).
  2. Lemma 2: NFA trimming, DAG epsilon-elimination E_eps = sum_{j=0}^{q_t-1} M_eps^j, and uniform entry bound <= k.
  3. Section 3.2 & 3.4: Worklist block-diagonal tensor-span saturation with Bareiss (1968) exact fraction-free
     Gaussian elimination directly on the raw integer matrix H (asserting exact divisibility at every Bareiss step
     and Hadamard bit-length bound!) and constructive SLP counterexample witness extraction (Theorem 2).
  4. Tests:
     (T1) Exponential-DFA-gap UFA family A_k (q = k+1 states, minimal DFA 2^k states) x exponential-length CFGs
          (including long unbinarized rules) with exact SLP witness extraction & verification.
     (T2) Edge cases: empty L(G), empty L(A) (q_t = 0), eps in L(G) with/without eps in L(A), multiple initial/final
          states, non-trim states with unbounded ambiguity on unreachable cycles, self-loops, useless nonterminals.
     (T3) Explicit 2-ambiguous (2-AFA) and 3-ambiguous (3-AFA) non-UFA benchmarks where k=1 criterion fails
          but k=2 / k=3 tensor-span saturation succeeds and recovers exact rejecting witnesses.
     (T4) Randomized brute-force cross-checks for CFG <= k-AFA (k = 1, 2, 3, including epsilon-transitions)
          against exact word enumeration and exact path counting.
     (T5) Section 3.5: Exact verification of the binary-alphabet MCVP -> DCFG <= UFA ({1}) logspace reduction
          (checking LL(1)/DPDA determinism + truth equivalence across all 2^4 = 16 input assignments of a 4-input
          monotone circuit).
     (T6) Section 4 (Proposition 3): Exact integer verification of the doubly-exponential gap 1 - mu_{G_m}(L(A)) = 2^{-2^m}
          on the acyclic DCFG G_m and 2-state DFA A = {a,c}^* a {a,c}^*.
"""

from collections import deque
import math
import random


# ==============================================================================
# Exact integer matrix, Kronecker, and Bareiss fraction-free rank routines
# ==============================================================================


def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][t] * B[t][j] for t in range(n)) for j in range(n)] for i in range(n)]


def mat_add(A, B):
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]


def mat_id(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = [[0] * (ca * cb) for _ in range(ra * rb)]
    for i in range(ra):
        for j in range(ca):
            aij = A[i][j]
            if aij == 0:
                continue
            for r in range(rb):
                row_out = out[i * rb + r]
                row_b = B[r]
                off = j * cb
                for c in range(cb):
                    row_out[off + c] = aij * row_b[c]
    return out


def kron_vec(u, v):
    return [a * b for a in u for b in v]


def block_tensor_lift(M, k):
    r"""Compute Psi_k(M) = ([1], M, M^{\otimes 2}, ..., M^{\otimes k})."""
    blocks = [[[1]]]
    cur = [[1]]
    for _ in range(1, k + 1):
        cur = kron(cur, M)
        blocks.append(cur)
    return blocks


def block_mul(B1, B2):
    return [mat_mul(a, b) for a, b in zip(B1, B2)]


def block_flatten(blocks):
    out = []
    for M in blocks:
        for row in M:
            out.extend(row)
    return out


def poly_coeffs_prod_1_to_k(k):
    """Exact integer coefficients c_0, ..., c_k of P_k(t) = prod_{r=1}^k (t - r)."""
    coeffs = [1]
    for r in range(1, k + 1):
        nxt = [0] * (len(coeffs) + 1)
        for d, c in enumerate(coeffs):
            nxt[d] -= r * c
            nxt[d + 1] += c
        coeffs = nxt
    return coeffs


def eval_linear_functional(blocks, u_pows, v_pows, poly_coeffs):
    r"""Evaluate ell_k(B) = sum_{d=0}^k c_d (u^{\otimes d})^T B_d (v')^{\otimes d}."""
    total = 0
    for M, ud, vd, cd in zip(blocks, u_pows, v_pows, poly_coeffs):
        dim = len(M)
        s = 0
        for i in range(dim):
            ui = ud[i]
            if ui == 0:
                continue
            row = M[i]
            for j in range(dim):
                vj = vd[j]
                if vj != 0:
                    s += ui * row[j] * vj
        total += cd * s
    return total


def bareiss_full_row_rank(rows, max_entry=None):
    """
    Exact Bareiss (1968) fraction-free Gaussian elimination on an m x N integer matrix.
    Returns True iff rank_Q(rows) == m (all rows linearly independent over Q).
    Asserts exact divisibility by prev_pivot at every Bareiss update step, and when
    max_entry is provided, asserts the exact Hadamard minor bound on every pivot and
    updated intermediate entry (using pure integer arithmetic).
    """
    m = len(rows)
    if m == 0:
        return True
    ncols = len(rows[0])
    if m > ncols:
        return False
    A = [list(r) for r in rows]
    if max_entry is not None:
        max_sq = max_entry * max_entry
        for row in A:
            for val in row:
                assert -max_entry <= val <= max_entry, f"Raw entry {val} exceeds max_entry={max_entry}!"
    prev_pivot = 1
    col_order = list(range(ncols))
    for r in range(m):
        # Find nonzero pivot in submatrix A[r..m-1, r..ncols-1]
        piv_r = None
        piv_c = None
        for rr in range(r, m):
            row_rr = A[rr]
            for cc in range(r, ncols):
                if row_rr[col_order[cc]] != 0:
                    piv_r = rr
                    piv_c = cc
                    break
            if piv_r is not None:
                break
        if piv_r is None:
            return False
        if piv_r != r:
            A[r], A[piv_r] = A[piv_r], A[r]
        if piv_c != r:
            col_order[r], col_order[piv_c] = col_order[piv_c], col_order[r]
        piv_val = A[r][col_order[r]]
        if max_entry is not None:
            s_piv = r + 1
            piv_bound_sq = (s_piv * max_sq) ** s_piv
            assert piv_val * piv_val <= piv_bound_sq, "Hadamard bound violated on Bareiss pivot!"
        # Bareiss update on remaining rows r+1 .. m-1 and columns r+1 .. ncols-1
        s_upd = r + 2
        upd_bound_sq = ((s_upd * max_sq) ** s_upd) if max_entry is not None else None
        for i in range(r + 1, m):
            ai_piv = A[i][col_order[r]]
            row_i = A[i]
            row_r = A[r]
            row_i[col_order[r]] = 0
            for cc in range(r + 1, ncols):
                col = col_order[cc]
                num = piv_val * row_i[col] - ai_piv * row_r[col]
                assert num % prev_pivot == 0, "Bareiss exact divisibility violated!"
                val = num // prev_pivot
                if upd_bound_sq is not None:
                    assert val * val <= upd_bound_sq, "Hadamard bound violated on Bareiss minor!"
                row_i[col] = val
        prev_pivot = piv_val
    return True


def vec_gcd(v):
    g = 0
    for x in v:
        if x != 0:
            g = math.gcd(g, abs(x))
            if g == 1:
                return 1
    return g


def in_span_int_incremental(basis_rows, basis_pivs, vec):
    """Fast incremental exact integer row reduction (zero floats, zero ast.Div)."""
    v = list(vec)
    for row, pcol in zip(basis_rows, basis_pivs):
        vp = v[pcol]
        if vp != 0:
            rp = row[pcol]
            g = math.gcd(abs(vp), abs(rp))
            a = rp // g
            b = vp // g
            v = [a * v[c] - b * row[c] for c in range(len(v))]
            gv = vec_gcd(v)
            if gv > 1:
                v = [x // gv for x in v]
    for c, val in enumerate(v):
        if val != 0:
            if val < 0:
                v = [-x for x in v]
            gv = vec_gcd(v)
            if gv > 1:
                v = [x // gv for x in v]
            return False, v, c
    return True, None, None


# ==============================================================================
# Lemma 1: Linear-time CFG binarization
# ==============================================================================


def binarize_cfg(nonterminals, terminals, start, general_rules):
    """
    Convert an arbitrary CFG G = (Sigma, N, S, R) where each rule is (lhs, tuple_of_symbols)
    into binarized G' = (Sigma, N', S, R') with rules of the form:
      X -> eps, X -> a, X -> Y, X -> Y Z.
    Returns (n_nt, nt_to_idx, rules_eps, rules_term, rules_unit, rules_bin) with start at index 0.
    """
    nt_set = set(nonterminals)
    term_set = set(terminals)
    assert start in nt_set
    assert nt_set.isdisjoint(term_set)

    ordered_nts = [start] + [x for x in nonterminals if x != start]
    nt_to_idx = {x: i for i, x in enumerate(ordered_nts)}

    def add_fresh(name):
        idx = len(ordered_nts)
        ordered_nts.append(name)
        nt_to_idx[name] = idx
        return idx

    term_nt = {}
    rules_eps = []
    rules_term = []
    rules_unit = []
    rules_bin = []

    def get_term_nt(a):
        if a not in term_nt:
            idx = add_fresh(f"__T_{a}")
            term_nt[a] = idx
            rules_term.append((idx, a))
        return term_nt[a]

    fresh_cnt = 0
    for lhs, rhs in general_rules:
        li = nt_to_idx[lhs]
        rlen = len(rhs)
        if rlen == 0:
            rules_eps.append(li)
        elif rlen == 1:
            sym = rhs[0]
            if sym in term_set:
                rules_term.append((li, sym))
            else:
                rules_unit.append((li, nt_to_idx[sym]))
        else:
            # Replace terminals in RHS of length >= 2 by T_a
            sym_ids = [get_term_nt(sym) if sym in term_set else nt_to_idx[sym] for sym in rhs]
            cur_lhs = li
            for pos in range(len(sym_ids) - 2):
                nxt_nt = add_fresh(f"__Z_{fresh_cnt}")
                fresh_cnt += 1
                rules_bin.append((cur_lhs, sym_ids[pos], nxt_nt))
                cur_lhs = nxt_nt
            rules_bin.append((cur_lhs, sym_ids[-2], sym_ids[-1]))

    return len(ordered_nts), nt_to_idx, rules_eps, rules_term, rules_unit, rules_bin


# ==============================================================================
# Lemma 2: Trimming, epsilon-elimination, and uniform entry bound <= k
# ==============================================================================


def trim_and_eliminate_eps_kafa(q, M_letters, M_eps, u, v, k):
    """Trim NFA A to reachable & co-reachable states, eliminate eps-transitions, verify <= k."""
    reach = {i for i in range(q) if u[i] > 0}
    all_mats = list(M_letters.values()) + ([M_eps] if M_eps is not None else [])
    ch = True
    while ch:
        ch = False
        for M in all_mats:
            for i in list(reach):
                for j in range(q):
                    if M[i][j] > 0 and j not in reach:
                        reach.add(j)
                        ch = True

    coreach = {i for i in range(q) if v[i] > 0}
    ch = True
    while ch:
        ch = False
        for M in all_mats:
            for j in list(coreach):
                for i in range(q):
                    if M[i][j] > 0 and i not in coreach:
                        coreach.add(i)
                        ch = True

    keep = sorted(reach & coreach)
    qt = len(keep)
    if qt == 0:
        return 0, {}, [], []

    M_let_t = {
        a: [[M[keep[i]][keep[j]] for j in range(qt)] for i in range(qt)]
        for a, M in M_letters.items()
    }
    ut = [u[keep[i]] for i in range(qt)]
    vt = [v[keep[i]] for i in range(qt)]

    if M_eps is None:
        return qt, M_let_t, ut, vt

    Me = [[M_eps[keep[i]][keep[j]] for j in range(qt)] for i in range(qt)]
    E = mat_id(qt)
    P = mat_id(qt)
    for _ in range(1, qt):
        P = mat_mul(P, Me)
        E = mat_add(E, P)
    P_next = mat_mul(P, Me)
    for row in P_next:
        for val in row:
            assert val == 0, "Trim k-AFA cannot contain a directed epsilon-cycle!"
    for row in E:
        for val in row:
            assert 0 <= val <= k, f"Trim {k}-AFA eps-closure entry {val} > k!"
    M_eff = {a: mat_mul(E, M) for a, M in M_let_t.items()}
    v_eff = [sum(E[i][j] * vt[j] for j in range(qt)) for i in range(qt)]
    for val in v_eff:
        assert 0 <= val <= k, f"Trim {k}-AFA v' entry {val} > k!"
    return qt, M_eff, ut, v_eff


# ==============================================================================
# Section 3.2: Worklist Tensor-Span Saturation Algorithm (with Bareiss cross-check)
# ==============================================================================


def cfg_subset_kafa_ptime(
    n_nt,
    rules_eps,
    rules_term,
    rules_unit,
    rules_bin,
    q,
    M_letters,
    u,
    v,
    k,
    M_eps=None,
    verify_bareiss=False,
):
    """
    Deterministic PTIME algorithm for CFG <= k-AFA (Theorem 1 & Theorem 2).
    Returns (is_included: bool, slp_witness_or_None, basis_sizes).
    When verify_bareiss=True, cross-checks every linear-independence test against
    exact Bareiss (1968) fraction-free Gaussian elimination directly on the raw matrix H!
    """
    qt, M_eff, ut, v_eff = trim_and_eliminate_eps_kafa(q, M_letters, M_eps, u, v, k)
    if qt == 0:
        # L(A) == empty -> decide L(X_0) == empty with explicit SLP witness
        slp_nodes = []
        nt_nid = {}
        work = deque()

        def mark_gen(i, desc):
            if i not in nt_nid:
                nid = len(slp_nodes)
                slp_nodes.append(desc)
                nt_nid[i] = nid
                work.append(i)

        unit_by_rhs = [[] for _ in range(n_nt)]
        for i, j in rules_unit:
            unit_by_rhs[j].append(i)
        bin_by_left = [[] for _ in range(n_nt)]
        bin_by_right = [[] for _ in range(n_nt)]
        for i, j, m in rules_bin:
            bin_by_left[j].append((i, m))
            bin_by_right[m].append((i, j))

        for i in rules_eps:
            mark_gen(i, ("eps",))
        for i, a in rules_term:
            mark_gen(i, ("term", a))
        while work:
            y = work.popleft()
            for x in unit_by_rhs[y]:
                mark_gen(x, ("copy", nt_nid[y]))
            for x, z in bin_by_left[y]:
                if z in nt_nid:
                    mark_gen(x, ("concat", nt_nid[y], nt_nid[z]))
            for x, z in bin_by_right[y]:
                if z in nt_nid:
                    mark_gen(x, ("concat", nt_nid[z], nt_nid[y]))
        if 0 in nt_nid:
            return False, (slp_nodes, nt_nid[0]), [0] * n_nt
        return True, None, [0] * n_nt

    u_pows = [[1]]
    v_pows = [[1]]
    for _ in range(1, k + 1):
        u_pows.append(kron_vec(u_pows[-1], ut))
        v_pows.append(kron_vec(v_pows[-1], v_eff))
    poly_coeffs = poly_coeffs_prod_1_to_k(k)

    unit_by_rhs = [[] for _ in range(n_nt)]
    for i, j in rules_unit:
        unit_by_rhs[j].append(i)
    bin_by_left = [[] for _ in range(n_nt)]
    bin_by_right = [[] for _ in range(n_nt)]
    for i, j, m in rules_bin:
        bin_by_left[j].append((i, m))
        bin_by_right[m].append((i, j))

    basis_items = [[] for _ in range(n_nt)]  # (blocks, nid)
    raw_vecs = [[] for _ in range(n_nt)]
    rref_rows = [[] for _ in range(n_nt)]
    rref_pivs = [[] for _ in range(n_nt)]
    slp_nodes = []
    work = deque()

    max_entry = k ** k
    N_k = sum(qt ** (2 * d) for d in range(k + 1))

    def try_insert(x, blocks, slp_desc):
        for M in blocks:
            for row in M:
                for val in row:
                    assert 0 <= val <= max_entry, f"Entry {val} > {max_entry} violates {k}-ambiguity!"
        vec = block_flatten(blocks)
        assert len(vec) == N_k
        inside, new_row, pcol = in_span_int_incremental(rref_rows[x], rref_pivs[x], vec)
        if verify_bareiss:
            bareiss_indep = bareiss_full_row_rank(raw_vecs[x] + [vec], max_entry=max_entry)
            assert bareiss_indep == (not inside), "Mismatch between Bareiss and incremental reduction!"
        if not inside:
            nid = len(slp_nodes)
            slp_nodes.append(slp_desc)
            basis_items[x].append((blocks, nid))
            raw_vecs[x].append(vec)
            rref_rows[x].append(new_row)
            rref_pivs[x].append(pcol)
            assert len(basis_items[x]) <= N_k
            work.append((x, blocks, nid))
            return True
        return False

    Iq_blocks = block_tensor_lift(mat_id(qt), k)
    letter_blocks = {a: block_tensor_lift(M, k) for a, M in M_eff.items()}

    for i in rules_eps:
        try_insert(i, Iq_blocks, ("eps",))
    for i, a in rules_term:
        try_insert(i, letter_blocks[a], ("term", a))

    while work:
        y, B, id_B = work.popleft()
        for x in unit_by_rhs[y]:
            try_insert(x, B, ("copy", id_B))
        for x, z in bin_by_left[y]:
            for C, id_C in list(basis_items[z]):
                try_insert(x, block_mul(B, C), ("concat", id_B, id_C))
        for x, z in bin_by_right[y]:
            for C, id_C in list(basis_items[z]):
                try_insert(x, block_mul(C, B), ("concat", id_C, id_B))

    assert len(slp_nodes) <= n_nt * N_k
    sizes = [len(b) for b in basis_items]
    for blocks, nid in basis_items[0]:
        val = eval_linear_functional(blocks, u_pows, v_pows, poly_coeffs)
        if val != 0:
            return False, (slp_nodes, nid), sizes
    return True, None, sizes


# ==============================================================================
# Helper routines for witness verification and brute-force cross-checks
# ==============================================================================


def slp_height_and_len(slp_nodes, nid):
    memo = {}

    def rec(u):
        if u in memo:
            return memo[u]
        node = slp_nodes[u]
        if node[0] == "eps":
            res = (1, 0)
        elif node[0] == "term":
            res = (1, 1)
        elif node[0] == "copy":
            h, ln = rec(node[1])
            res = (h + 1, ln)
        elif node[0] == "concat":
            h1, l1 = rec(node[1])
            h2, l2 = rec(node[2])
            res = (1 + max(h1, h2), l1 + l2)
        else:
            raise ValueError(node)
        memo[u] = res
        return res

    return rec(nid)


def expand_slp(slp_nodes, nid, max_len=20000):
    memo = {}

    def rec(u):
        if u in memo:
            return memo[u]
        node = slp_nodes[u]
        if node[0] == "eps":
            res = ""
        elif node[0] == "term":
            res = node[1]
        elif node[0] == "copy":
            res = rec(node[1])
        elif node[0] == "concat":
            s1 = rec(node[1])
            s2 = rec(node[2])
            if s1 is None or s2 is None or len(s1) + len(s2) > max_len:
                res = None
            else:
                res = s1 + s2
        else:
            raise ValueError(node)
        memo[u] = res
        return res

    return rec(nid)


def count_paths_nfa(w, q, M_let, M_eps, u, v, k_cap=1000):
    qt, M_eff, ut, v_eff = trim_and_eliminate_eps_kafa(q, M_let, M_eps, u, v, k=k_cap)
    if qt == 0:
        return 0
    vec = list(ut)
    for ch in w:
        M = M_eff[ch]
        vec = [sum(vec[i] * M[i][j] for i in range(qt)) for j in range(qt)]
    return sum(vec[i] * v_eff[i] for i in range(qt))


def is_k_ambiguous_exact_small(q, M_let, M_eps, u, v, k):
    """Exact verification of k-ambiguity via reachable matrix monoid BFS for small q."""
    try:
        qt, M_eff, ut, v_eff = trim_and_eliminate_eps_kafa(q, M_let, M_eps, u, v, k=k)
    except AssertionError:
        return False
    if qt == 0:
        return True
    seen = {tuple(tuple(r) for r in mat_id(qt))}
    queue = [mat_id(qt)]
    while queue:
        cur = queue.pop()
        acc = sum(ut[i] * cur[i][j] * v_eff[j] for i in range(qt) for j in range(qt))
        if acc > k:
            return False
        for M in M_eff.values():
            nxt = mat_mul(cur, M)
            for row in nxt:
                for val in row:
                    if val > k:
                        return False
            key = tuple(tuple(r) for r in nxt)
            if key not in seen:
                seen.add(key)
                if len(seen) > 800:
                    return False
                queue.append(nxt)
    return True


def brute_cfg_words(n_nt, r_eps, r_term, r_unit, r_bin, max_len):
    W = [set() for _ in range(n_nt)]
    for i in r_eps:
        W[i].add("")
    for i, a in r_term:
        W[i].add(a)
    ch = True
    while ch:
        ch = False
        for i, j in r_unit:
            for w in list(W[j]):
                if w not in W[i]:
                    W[i].add(w)
                    ch = True
        for i, j, m in r_bin:
            for w1 in list(W[j]):
                for w2 in list(W[m]):
                    if len(w1) + len(w2) <= max_len:
                        w = w1 + w2
                        if w not in W[i]:
                            W[i].add(w)
                            ch = True
    return W[0]


def cfg_derives_word(n_nt, r_eps, r_term, r_unit, r_bin, word):
    """Exact CYK + nullable/unit-closure membership test w in L(G') for binarized CFG G'."""
    nullable = set(r_eps)
    ch = True
    while ch:
        ch = False
        for x, y in r_unit:
            if y in nullable and x not in nullable:
                nullable.add(x)
                ch = True
        for x, y, z in r_bin:
            if y in nullable and z in nullable and x not in nullable:
                nullable.add(x)
                ch = True
    n = len(word)
    if n == 0:
        return 0 in nullable
    dp = [[set() for _ in range(n + 1)] for _ in range(n)]
    for length in range(1, n + 1):
        for i in range(n - length + 1):
            j = i + length
            cell = dp[i][j]
            if length == 1:
                ch_i = word[i]
                for x, a in r_term:
                    if a == ch_i:
                        cell.add(x)
            else:
                for mid in range(i + 1, j):
                    left = dp[i][mid]
                    right = dp[mid][j]
                    if left and right:
                        for x, y, z in r_bin:
                            if y in left and z in right:
                                cell.add(x)
            ch = True
            while ch:
                ch = False
                for x, y in r_unit:
                    if y in cell and x not in cell:
                        cell.add(x)
                        ch = True
                for x, y, z in r_bin:
                    if x not in cell and ((y in nullable and z in cell) or (y in cell and z in nullable)):
                        cell.add(x)
                        ch = True
    return 0 in dp[0][n]


# ==============================================================================
# Test Suite
# ==============================================================================


def test_t1_exponential_dfa_gap_ufa():
    print("=== T1. Exponential-DFA-gap UFA A_k (q=k+1, DFA=2^k) x Exponential-length CFG (with Bareiss check) ===")
    for k_pos in range(2, 7):
        q = k_pos + 1
        M0 = [[0] * q for _ in range(q)]
        M1 = [[0] * q for _ in range(q)]
        M0[0][0] = 1
        M1[0][0] = 1
        M1[0][1] = 1
        for j in range(1, k_pos):
            M0[j][j + 1] = 1
            M1[j][j + 1] = 1
        u = [1] + [0] * (q - 1)
        v = [0] * (q - 1) + [1]
        M_let = {"0": M0, "1": M1}

        # General unbinarized CFG (tests Lemma 1 binarization!):
        # S -> X5 '1' X0^{k_pos-1}, X0 -> '0' | '1', X_{i+1} -> X_i X_i (len 32 + k_pos)
        nts = ["S", "X0", "X1", "X2", "X3", "X4", "X5"]
        rules_yes = [
            ("X0", ("0",)),
            ("X0", ("1",)),
            ("X1", ("X0", "X0")),
            ("X2", ("X1", "X1")),
            ("X3", ("X2", "X2")),
            ("X4", ("X3", "X3")),
            ("X5", ("X4", "X4")),
            ("S", ("X5", "1") + ("X0",) * (k_pos - 1)),
        ]
        n_nt, _, r_eps, r_term, r_unit, r_bin = binarize_cfg(nts, ["0", "1"], "S", rules_yes)
        ok_yes, wit_yes, sz_yes = cfg_subset_kafa_ptime(
            n_nt, r_eps, r_term, r_unit, r_bin, q, M_let, u, v, k=1, verify_bareiss=(k_pos <= 4)
        )
        assert ok_yes is True and wit_yes is None

        # Add hidden rejecting family 0^{32} . '0' . {0,1}^{k_pos-1}
        nts2 = nts + ["Z0", "Z1", "Z2", "Z3", "Z4", "Z5"]
        rules_no = rules_yes + [
            ("Z0", ("0",)),
            ("Z1", ("Z0", "Z0")),
            ("Z2", ("Z1", "Z1")),
            ("Z3", ("Z2", "Z2")),
            ("Z4", ("Z3", "Z3")),
            ("Z5", ("Z4", "Z4")),
            ("S", ("Z5", "0") + ("X0",) * (k_pos - 1)),
        ]
        n_nt2, _, r_eps2, r_term2, r_unit2, r_bin2 = binarize_cfg(nts2, ["0", "1"], "S", rules_no)
        ok_no, wit_no, _ = cfg_subset_kafa_ptime(
            n_nt2, r_eps2, r_term2, r_unit2, r_bin2, q, M_let, u, v, k=1, verify_bareiss=(k_pos <= 4)
        )
        assert ok_no is False and wit_no is not None
        h_slp, ln_slp = slp_height_and_len(wit_no[0], wit_no[1])
        w_cex = expand_slp(wit_no[0], wit_no[1])
        assert w_cex is not None and len(w_cex) == 32 + k_pos and ln_slp == 32 + k_pos
        assert count_paths_nfa(w_cex, q, M_let, None, u, v) == 0
        print(
            f"  k_pos={k_pos} (q={q}, DFA=2^{k_pos}): YES={ok_yes} (max_dim={max(sz_yes)}), "
            f"NO={ok_no} (wit_len={ln_slp}, slp_h={h_slp}, paths=0)"
        )
    print("PASS: T1")


def test_t2_edge_cases():
    print("=== T2. Edge Cases (empty L(G), empty L(A), eps-handling, non-trim ambiguous garbage, Bareiss) ===")
    # 2a. Empty L(A) (q_t = 0) with non-trim states having an eps-cycle AND ambiguous transitions!
    q = 3
    M0 = [[1, 1, 0], [0, 1, 0], [0, 0, 1]]
    M1 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    Me = [[1, 0, 0], [0, 0, 0], [0, 0, 1]]  # eps self-loops on unreachable/non-coreachable states!
    u = [1, 0, 0]
    v = [0, 0, 1]  # state 2 is unreachable from 0 -> Q_trim = empty!
    # Empty CFG: S -> S S
    ok_empty, wit_empty, _ = cfg_subset_kafa_ptime(1, [], [], [], [(0, 0, 0)], q, {"0": M0, "1": M1}, u, v, k=1, M_eps=Me)
    assert ok_empty is True and wit_empty is None
    # Nonempty CFG: S -> 0 1
    n_nt, _, re, rt, ru, rb = binarize_cfg(["S"], ["0", "1"], "S", [("S", ("0", "1"))])
    ok_nonempty, wit_nonempty, _ = cfg_subset_kafa_ptime(n_nt, re, rt, ru, rb, q, {"0": M0, "1": M1}, u, v, k=1, M_eps=Me)
    assert ok_nonempty is False and expand_slp(wit_nonempty[0], wit_nonempty[1]) == "01"

    # 2b. eps in L(G) tested against trim UFA with eps-transitions:
    # A has 3 states: 0 --eps--> 1 --'0'--> 2, I={0}, F={2} (rejects eps, accepts "0")
    M0_b = [[0, 0, 0], [0, 0, 1], [0, 0, 0]]
    M1_b = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    Me_b = [[0, 1, 0], [0, 0, 0], [0, 0, 0]]
    u_b = [1, 0, 0]
    v_b = [0, 0, 1]
    # G1 = {"0"} <= L(A): YES
    ok1, _, _ = cfg_subset_kafa_ptime(1, [], [(0, "0")], [], [], 3, {"0": M0_b, "1": M1_b}, u_b, v_b, k=1, M_eps=Me_b, verify_bareiss=True)
    assert ok1 is True
    # G2 = {eps, "0"} not<= L(A): NO, witness = ""
    ok2, wit2, _ = cfg_subset_kafa_ptime(1, [0], [(0, "0")], [], [], 3, {"0": M0_b, "1": M1_b}, u_b, v_b, k=1, M_eps=Me_b, verify_bareiss=True)
    assert ok2 is False and expand_slp(wit2[0], wit2[1]) == ""
    # Now make state 1 also final (v_b2 = [0, 1, 1]) so eps is accepted via 0 --eps--> 1 (unique path!)
    v_b2 = [0, 1, 1]
    ok3, _, _ = cfg_subset_kafa_ptime(1, [0], [(0, "0")], [], [], 3, {"0": M0_b, "1": M1_b}, u_b, v_b2, k=1, M_eps=Me_b, verify_bareiss=True)
    assert ok3 is True

    # 2c. Non-trim UFA with an UNREACHABLE exponentially ambiguous cycle (trimmed cleanly by Lemma 2)
    # States 0,1 = trim UFA accepting 0^*; states 2,3 = unreachable 2-state complete clique!
    M0_c = [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]]
    M1_c = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]]
    u_c = [1, 0, 0, 0]
    v_c = [1, 0, 0, 1]  # states 2,3 are co-reachable but NOT reachable from u_c!
    # CFG generating 0^* (ambiguous grammar S -> eps | 0 | S S!)
    ok_c, _, _ = cfg_subset_kafa_ptime(1, [0], [(0, "0")], [], [(0, 0, 0)], 4, {"0": M0_c, "1": M1_c}, u_c, v_c, k=1, verify_bareiss=True)
    assert ok_c is True

    # 2d. Multiple initial states, multiple final states, self-loops, and useless nonterminals:
    # UFA accepting 0^+ U 1^+ (disjoint 2-component automaton: I={0,2}, F={1,3}, self-loops at 1 and 3)
    M0_d = [[0, 1, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    M1_d = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1], [0, 0, 0, 1]]
    u_d = [1, 0, 1, 0]
    v_d = [0, 1, 0, 1]
    n_d1, _, re_d1, rt_d1, ru_d1, rb_d1 = binarize_cfg(
        ["S", "A", "B", "U", "V"], ["0", "1"], "S",
        [
            ("S", ("A",)), ("S", ("B",)), ("S", ("V",)),
            ("A", ("0",)), ("A", ("A", "0")),
            ("B", ("1",)), ("B", ("B", "1")),
            ("U", ("U", "U")), ("V", ("0", "U")),  # useless nonterminals U, V
        ],
    )
    ok_d1, wit_d1, _ = cfg_subset_kafa_ptime(n_d1, re_d1, rt_d1, ru_d1, rb_d1, 4, {"0": M0_d, "1": M1_d}, u_d, v_d, k=1, verify_bareiss=True)
    assert ok_d1 is True and wit_d1 is None
    n_d2, _, re_d2, rt_d2, ru_d2, rb_d2 = binarize_cfg(
        ["S", "A", "B", "U", "V"], ["0", "1"], "S",
        [
            ("S", ("A",)), ("S", ("B",)), ("S", ("V",)), ("S", ("0", "1")),
            ("A", ("0",)), ("A", ("A", "0")),
            ("B", ("1",)), ("B", ("B", "1")),
            ("U", ("U", "U")), ("V", ("0", "U")),
        ],
    )
    ok_d2, wit_d2, _ = cfg_subset_kafa_ptime(n_d2, re_d2, rt_d2, ru_d2, rb_d2, 4, {"0": M0_d, "1": M1_d}, u_d, v_d, k=1, verify_bareiss=True)
    assert ok_d2 is False and expand_slp(wit_d2[0], wit_d2[1]) == "01"
    print("PASS: T2")


def test_t3_k2_k3_explicit_separations():
    print("=== T3. Explicit 2-AFA and 3-AFA Mixed-Multiplicity Benchmarks (with Bareiss & k=1 failure checks) ===")
    # 2-AFA: A2 = D1 (contains '0') U D2 (starts with '0') -> 2 paths on 0{0,1}^*, 1 path on 1^+0{0,1}^*, 0 on 1^*
    q2 = 4
    M0_2 = [[0, 1, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 0, 1]]
    M1_2 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]]
    u2 = [1, 0, 1, 0]
    v2 = [0, 1, 0, 1]
    M_let2 = {"0": M0_2, "1": M1_2}
    assert count_paths_nfa("00", q2, M_let2, None, u2, v2) == 2
    assert count_paths_nfa("10", q2, M_let2, None, u2, v2) == 1
    assert count_paths_nfa("11", q2, M_let2, None, u2, v2) == 0

    # CFG YES: {0,1}^* 0 {0,1}^* (binarized)
    n_nt, _, re, rt, ru, rb = binarize_cfg(
        ["S", "T"], ["0", "1"], "S",
        [("S", ("T", "0", "T")), ("T", ()), ("T", ("0", "T")), ("T", ("1", "T"))]
    )
    # Explicitly verify k=1 criterion FAILS (falsely rejects a 2-path word) on 2-AFA A2!
    ok2_k1, wit2_k1, _ = cfg_subset_kafa_ptime(n_nt, re, rt, ru, rb, q2, M_let2, u2, v2, k=1, verify_bareiss=True)
    assert ok2_k1 is False and wit2_k1 is not None
    w_false2 = expand_slp(wit2_k1[0], wit2_k1[1])
    assert count_paths_nfa(w_false2, q2, M_let2, None, u2, v2) == 2

    ok2_y, wit2_y, sz2_y = cfg_subset_kafa_ptime(n_nt, re, rt, ru, rb, q2, M_let2, u2, v2, k=2, verify_bareiss=True)
    assert ok2_y is True and wit2_y is None

    # CFG NO: add 1^{16}
    n_nt2, _, re2, rt2, ru2, rb2 = binarize_cfg(
        ["S", "T", "O0", "O1", "O2", "O3", "O4"], ["0", "1"], "S",
        [
            ("S", ("T", "0", "T")), ("S", ("O4",)),
            ("T", ()), ("T", ("0", "T")), ("T", ("1", "T")),
            ("O0", ("1",)), ("O1", ("O0", "O0")), ("O2", ("O1", "O1")),
            ("O3", ("O2", "O2")), ("O4", ("O3", "O3")),
        ]
    )
    ok2_n, wit2_n, _ = cfg_subset_kafa_ptime(n_nt2, re2, rt2, ru2, rb2, q2, M_let2, u2, v2, k=2, verify_bareiss=True)
    assert ok2_n is False and expand_slp(wit2_n[0], wit2_n[1]) == "1" * 16

    # 3-AFA: A3 on 3 states with 3-way ambiguity via eps-transitions + 1-path and 2-path words:
    # State 0 (init) --'0'--> 1 (final), 0 --'0'--> 2 (final), 0 --eps--> 1 (final), 1 --'0'--> 2 (final), 1 --'1'--> 1 (final)
    q3 = 3
    M0_3 = [[0, 1, 1], [0, 0, 1], [0, 0, 0]]
    M1_3 = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
    Me_3 = [[0, 1, 0], [0, 0, 0], [0, 0, 0]]
    u3 = [1, 0, 0]
    v3 = [0, 1, 1]
    M_let3 = {"0": M0_3, "1": M1_3}
    assert is_k_ambiguous_exact_small(q3, M_let3, Me_3, u3, v3, k=3)
    assert count_paths_nfa("0", q3, M_let3, Me_3, u3, v3) == 3
    assert count_paths_nfa("00", q3, M_let3, Me_3, u3, v3) == 1
    assert count_paths_nfa("000", q3, M_let3, Me_3, u3, v3) == 0

    # CFG_3_yes: Exact L(A3) = 1^* U 0 1^* U 1^* 0 U 0 1^* 0
    n3y, _, re3y, rt3y, ru3y, rb3y = binarize_cfg(
        ["S", "O"], ["0", "1"], "S",
        [("O", ()), ("O", ("1", "O")), ("S", ("O",)), ("S", ("0", "O")), ("S", ("O", "0")), ("S", ("0", "O", "0"))]
    )
    # Explicitly verify k=1 FAILS (entry bound > 1) and k=2 FAILS (falsely rejects 3-path word) on 3-AFA A3!
    k1_raised = False
    try:
        cfg_subset_kafa_ptime(n3y, re3y, rt3y, ru3y, rb3y, q3, M_let3, u3, v3, k=1, M_eps=Me_3, verify_bareiss=True)
    except AssertionError:
        k1_raised = True
    assert k1_raised is True
    ok3_k2, wit3_k2, _ = cfg_subset_kafa_ptime(
        n3y, re3y, rt3y, ru3y, rb3y, q3, M_let3, u3, v3, k=2, M_eps=Me_3, verify_bareiss=True
    )
    assert ok3_k2 is False and wit3_k2 is not None
    w_false3 = expand_slp(wit3_k2[0], wit3_k2[1])
    assert count_paths_nfa(w_false3, q3, M_let3, Me_3, u3, v3) == 3

    ok3_y, wit3_y, sz3_y = cfg_subset_kafa_ptime(
        n3y, re3y, rt3y, ru3y, rb3y, q3, M_let3, u3, v3, k=3, M_eps=Me_3, verify_bareiss=True
    )
    assert ok3_y is True and wit3_y is None

    # CFG_3_no: add "101" (rejected!)
    n3n, _, re3n, rt3n, ru3n, rb3n = binarize_cfg(
        ["S", "O"], ["0", "1"], "S",
        [
            ("O", ()), ("O", ("1", "O")), ("S", ("O",)), ("S", ("0", "O")),
            ("S", ("O", "0")), ("S", ("0", "O", "0")), ("S", ("1", "0", "1")),
        ]
    )
    ok3_n, wit3_n, _ = cfg_subset_kafa_ptime(
        n3n, re3n, rt3n, ru3n, rb3n, q3, M_let3, u3, v3, k=3, M_eps=Me_3, verify_bareiss=True
    )
    assert ok3_n is False and expand_slp(wit3_n[0], wit3_n[1]) == "101"
    print(f"  2-AFA: k=1 falsely rejected '{w_false2}' (2 paths); k=2 YES={ok2_y} (max_dim={max(sz2_y)}), NO={ok2_n} (wit='1'*16)")
    print(f"  3-AFA (with eps): k=1 raised entry bound, k=2 falsely rejected '{w_false3}' (3 paths); k=3 YES={ok3_y} (max_dim={max(sz3_y)}), NO={ok3_n} (wit='101')")
    print("PASS: T3")


def test_t4_randomized_bruteforce():
    print("=== T4. Randomized Brute-Force Cross-Checks for CFG <= k-AFA (k=1, 2, 3, incl. epsilon-transitions) ===")
    rng = random.Random(314159)
    for k_amb in (1, 2, 3):
        tested = 0
        yes_c = 0
        no_c = 0
        eps_c = 0
        bareiss_c = 0
        target = 50 if k_amb <= 2 else 20
        for attempt in range(4000):
            if tested >= target:
                break
            q = 3 if k_amb <= 2 else 2
            prob_pct = 35 if k_amb == 1 else 45
            M0 = [[1 if rng.randrange(100) < prob_pct else 0 for _ in range(q)] for _ in range(q)]
            M1 = [[1 if rng.randrange(100) < prob_pct else 0 for _ in range(q)] for _ in range(q)]
            use_eps = (attempt % 2 == 0)
            Me = None
            if use_eps:
                Me = [[1 if (j > i and rng.randrange(100) < 35) else 0 for j in range(q)] for i in range(q)]
            u = [1 if rng.randrange(100) < 50 else 0 for _ in range(q)]
            v = [1 if rng.randrange(100) < 50 else 0 for _ in range(q)]
            if not any(u) or not any(v):
                continue
            M_let = {"0": M0, "1": M1}
            if not is_k_ambiguous_exact_small(q, M_let, Me, u, v, k_amb):
                continue
            n_nt = rng.randint(2, 3)
            r_eps = [i for i in range(n_nt) if rng.randrange(100) < 25]
            r_term = [(i, a) for i in range(n_nt) for a in ("0", "1") if rng.randrange(100) < 40]
            r_unit = [(i, j) for i in range(n_nt) for j in range(n_nt) if i != j and rng.randrange(100) < 20]
            r_bin = [(i, j, m) for i in range(n_nt) for j in range(n_nt) for m in range(n_nt) if rng.randrange(100) < 15]

            do_bareiss = (tested < 10) if k_amb <= 2 else (tested < 5)
            ans, wit, _ = cfg_subset_kafa_ptime(
                n_nt, r_eps, r_term, r_unit, r_bin, q, M_let, u, v, k_amb, M_eps=Me, verify_bareiss=do_bareiss
            )
            if do_bareiss:
                bareiss_c += 1
            words = brute_cfg_words(n_nt, r_eps, r_term, r_unit, r_bin, 7)
            brute_ok = all(count_paths_nfa(w, q, M_let, Me, u, v, k_cap=k_amb) >= 1 for w in words)
            if ans:
                assert brute_ok, f"FALSE POSITIVE for k={k_amb}!"
                yes_c += 1
            else:
                no_c += 1
                assert wit is not None
                w_cex = expand_slp(wit[0], wit[1], max_len=5000)
                if w_cex is not None:
                    assert count_paths_nfa(w_cex, q, M_let, Me, u, v, k_cap=k_amb) == 0, "Invalid SLP witness!"
                    if len(w_cex) <= 7:
                        assert w_cex in words, "SLP witness not in L(G) (len <= 7)!"
                    elif len(w_cex) <= 100:
                        assert cfg_derives_word(n_nt, r_eps, r_term, r_unit, r_bin, w_cex), "SLP witness not in L(G)!"
            if use_eps:
                eps_c += 1
            tested += 1
        print(f"  k={k_amb}-AFA: tested={tested} (eps={eps_c}, bareiss_checked={bareiss_c}, YES={yes_c}, NO={no_c}) -- 0 mismatches!")
    print("PASS: T4")


def check_predictive_dpda_and_simulate(nts, terminals, start, rules):
    """
    Programmatically verify LL(1) / predictive DPDA determinism of G_C (PROOF.md Section 3.5)
    and return an exact deterministic empty-stack DPDA simulator dpda_accepts(word).
    """
    nt_set = set(nts)
    term_set = set(terminals)
    by_lhs = {x: [] for x in nts}
    for lhs, rhs in rules:
        assert lhs in nt_set and len(rhs) >= 1, "Invalid or epsilon production in G_C!"
        by_lhs[lhs].append(rhs)

    eps_moves = {}   # X -> rhs (nonterminal-leading single eps-move)
    read_moves = {}  # X -> {term: remaining_rhs}
    eps_edges = {x: [] for x in nts}

    for x, prods in by_lhs.items():
        if len(prods) == 0:
            read_moves[x] = {}
        elif len(prods) == 1 and prods[0][0] in nt_set:
            # Unique eps-move (AND gate), no input-reading move
            eps_moves[x] = prods[0]
            for sym in prods[0]:
                if sym in nt_set:
                    eps_edges[x].append(sym)
        else:
            # Every production must start with a distinct terminal (no eps-move)
            table = {}
            for rhs in prods:
                lead = rhs[0]
                assert lead in term_set, f"Mixed nonterminal/terminal rules for {x} violate LL(1)/DPDA determinism!"
                assert lead not in table, f"Duplicate leading terminal '{lead}' for {x} violates LL(1)/DPDA determinism!"
                table[lead] = rhs[1:]
            read_moves[x] = table

    # Verify acyclicity of eps-move dependency graph (so DPDA never loops on eps)
    color = {x: 0 for x in nts}  # 0=unvisited, 1=visiting, 2=done

    def dfs(u):
        color[u] = 1
        for v in eps_edges[u]:
            assert color[v] != 1, "Cycle in DPDA epsilon-moves!"
            if color[v] == 0:
                dfs(v)
        color[u] = 2

    for x in nts:
        if color[x] == 0:
            dfs(x)

    def dpda_accepts(word):
        stack = [start]
        pos = 0
        n = len(word)
        while stack:
            top = stack.pop()
            if top in term_set:
                if pos >= n or word[pos] != top:
                    return False
                pos += 1
            elif top in eps_moves:
                for sym in reversed(eps_moves[top]):
                    stack.append(sym)
            else:
                if pos >= n:
                    return False
                ch = word[pos]
                tbl = read_moves[top]
                if ch not in tbl:
                    return False
                pos += 1
                for sym in reversed(tbl[ch]):
                    stack.append(sym)
        return pos == n

    return dpda_accepts


def test_t5_mcvp_hardness_reduction():
    print("=== T5. Section 3.5: Binary-Alphabet MCVP -> DCFG <= UFA ({1}) Logspace Reduction ===")
    # 4-input monotone circuit: g5 = (x1 AND x2), g6 = (x3 OR x4), g7 = (g5 OR x3), g8 = (g6 AND g7)
    # Fixed 2-state trim UFA A_1 accepting {1}:
    M0_a1 = [[0, 0], [0, 0]]
    M1_a1 = [[0, 1], [0, 0]]
    u_a1 = [1, 0]
    v_a1 = [0, 1]
    M_a1 = {"0": M0_a1, "1": M1_a1}

    # Precompute all 511 binary words of length <= 8 for exhaustive DPDA-vs-CFG equivalence check
    all_bin_words = [""]
    for ln in range(1, 9):
        for mask in range(1 << ln):
            all_bin_words.append("".join("1" if ((mask >> b) & 1) else "0" for b in range(ln)))

    for bits in range(16):
        x1 = (bits >> 0) & 1
        x2 = (bits >> 1) & 1
        x3 = (bits >> 2) & 1
        x4 = (bits >> 3) & 1
        g5 = x1 & x2
        g6 = x3 | x4
        g7 = g5 | x3
        g8 = g6 & g7

        nts = ["S", "X1", "X2", "X3", "X4", "X5", "X6", "X7", "X8"]
        rules = [("S", ("0", "X8"))]
        for idx, val in enumerate([x1, x2, x3, x4], start=1):
            if val == 1:
                rules.append((f"X{idx}", ("0",)))
        rules.append(("X5", ("X1", "X2")))
        rules.append(("X6", ("0", "X3")))
        rules.append(("X6", ("1", "X4")))
        rules.append(("X7", ("0", "X5")))
        rules.append(("X7", ("1", "X3")))
        rules.append(("X8", ("X6", "X7")))

        # Programmatically check LL(1) / DPDA determinism and build exact DPDA simulator
        dpda_accepts = check_predictive_dpda_and_simulate(nts, ["0", "1"], "S", rules)

        n_nt, _, re, rt, ru, rb = binarize_cfg(nts, ["0", "1"], "S", rules)
        cfg_words_le8 = brute_cfg_words(n_nt, re, rt, ru, rb, 8)
        for w_test in all_bin_words:
            assert dpda_accepts(w_test) == (w_test in cfg_words_le8), f"DPDA-vs-CFG mismatch on '{w_test}'!"

        included, wit, _ = cfg_subset_kafa_ptime(n_nt, re, rt, ru, rb, 2, M_a1, u_a1, v_a1, k=1, verify_bareiss=True)
        expected_included = (g8 == 0)
        assert included == expected_included, f"Mismatch on bits={bits:04b}: got {included}, expected {expected_included}"
        if not included:
            w = expand_slp(wit[0], wit[1])
            assert w is not None and w.startswith("0") and dpda_accepts(w)
            assert count_paths_nfa(w, 2, M_a1, None, u_a1, v_a1) == 0
    print("  All 16/16 monotone circuit assignments verified LL(1)/DPDA determinism, DPDA==CFG on all 511 words (len<=8), and L(G_C) <= {1} <=> val(g_out) == 0!")
    print("PASS: T5")


def test_t6_proposition3_esy13_gap():
    print("=== T6. Proposition 3: Doubly-Exponential Measure Gap 1 - mu_{G_m}(L(A)) = 2^{-2^m} on 2-State DFA ===")
    # A_a = 2-state trim DFA accepting {a,c}^* a {a,c}^*, A_c = {a,c}^* c {a,c}^*
    Ma = [[0, 1], [0, 1]]
    Mc = [[1, 0], [0, 1]]
    u = [1, 0]
    v = [0, 1]
    M_let_a = {"a": Ma, "c": Mc}
    M_let_c = {"a": Mc, "c": Ma}
    for m in range(1, 7):
        nts = [f"X{i}" for i in range(m, -1, -1)]
        rules = [("X0", ("a",)), ("X0", ("c",))] + [(f"X{i+1}", (f"X{i}", f"X{i}")) for i in range(m)]
        n_nt, _, re, rt, ru, rb = binarize_cfg(nts, ["a", "c"], f"X{m}", rules)
        inc_a, wit_a, sz = cfg_subset_kafa_ptime(n_nt, re, rt, ru, rb, 2, M_let_a, u, v, k=1, verify_bareiss=True)
        assert inc_a is False
        w_cex_a = expand_slp(wit_a[0], wit_a[1])
        expected_len = 1 << m
        assert w_cex_a == "c" * expected_len

        inc_c, wit_c, _ = cfg_subset_kafa_ptime(n_nt, re, rt, ru, rb, 2, M_let_c, u, v, k=1, verify_bareiss=True)
        assert inc_c is False
        assert expand_slp(wit_c[0], wit_c[1]) == "a" * expected_len

        # Non-tautological exact grammar-product DP counting total words and accepted words in L(G_m):
        # Since G_m is unambiguous, C_0 = M_a + M_c and C_{i+1} = C_i^2 counts words by DFA state transition.
        C = mat_add(Ma, Mc)
        for _ in range(m):
            C = mat_mul(C, C)
        total_words = sum(u[i] * C[i][j] for i in range(2) for j in range(2))
        accepted_words = sum(u[i] * C[i][j] * v[j] for i in range(2) for j in range(2))
        missing_words = total_words - accepted_words
        assert total_words == (1 << expected_len)
        assert missing_words == 1
        print(f"  m={m}: |L(G_m)| = 2^{expected_len}, missing = {missing_words} (gap = 2^(-{expected_len})), witness = 'c'^{expected_len}, max_dim={max(sz)}")
    print("PASS: T6")


def main():
    test_t1_exponential_dfa_gap_ufa()
    test_t2_edge_cases()
    test_t3_k2_k3_explicit_separations()
    test_t4_randomized_bruteforce()
    test_t5_mcvp_hardness_reduction()
    test_t6_proposition3_esy13_gap()
    print("ALL CFG <= k-AFA VERIFICATION CHECKS PASSED")


if __name__ == "__main__":
    main()
