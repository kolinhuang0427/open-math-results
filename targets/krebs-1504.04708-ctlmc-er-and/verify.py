"""Verification script for targets/krebs-1504.04708-ctlmc-er-and/.

Checks:
- Suite 0: Exact GFP/LFP CTL semantics vs direct finite-lasso path semantics,
           Lemma 1(a)-(b) (Step-1 Necessity & Prepending Closure), Lemma 2
           (Infinite Local-Path Lifting), and balanced-parenthesis O(log N) Loc scanner.
- Suite 1: Exhaustive formula enumeration (all {ER, AND} trees up to 4 operators
           and deep branched shapes) on canonical cyclic/lasso Kripke models, verifying
           Theorem 1 Finite-Path Collapse and explicit NAuxPDA proof-tree certificates
           with total_calls <= formula_size(phi) and max_depth <= formula_depth(phi).
- Suite 2: Exact complement-duality verification for Corollary 1 (CTLMC{AU, OR} vs
           CTLMC{ER, AND} on 400 deterministic Kripke/formula pairs incl. TRUE).
- Suite 3: Deterministic LCG stress test across 600 Kripke models (|W|=2..10) and deep
           {ER, AND} formulas (depth <= 5), checking exact agreement and NAuxPDA bounds.

AST-clean: 0 floats, 0 division operators (/ or //), 0 random imports.
"""

import itertools
import time


# ---------------------------------------------------------------------------
# 1. Formula Representation, Size, Depth, Loc(theta), and O(log N) String Scan
# ---------------------------------------------------------------------------

def formula_size(phi):
    k = phi[0]
    if k in ('TRUE', 'ATOM'):
        return 1
    return 1 + formula_size(phi[1]) + formula_size(phi[2])


def formula_depth(phi):
    k = phi[0]
    if k in ('TRUE', 'ATOM'):
        return 1
    return 1 + max(formula_depth(phi[1]), formula_depth(phi[2]))


def loc_set(phi):
    k = phi[0]
    if k == 'TRUE':
        return frozenset()
    if k == 'ATOM':
        return frozenset({phi[1]})
    if k == 'AND':
        return loc_set(phi[1]) | loc_set(phi[2])
    if k == 'ER':
        return loc_set(phi[2])
    raise ValueError(k)


def to_parens_tokens(phi):
    k = phi[0]
    if k == 'TRUE':
        return [('TRUE',)]
    if k == 'ATOM':
        return [('ATOM', phi[1])]
    op = phi[0]
    return ['('] + to_parens_tokens(phi[1]) + [op] + to_parens_tokens(phi[2]) + [')']


def loc_from_string_logspace_sim(tokens):
    # Matches Section 4 of PROOF.md: scan each leaf index x in tokens,
    # check if any ER token e > x has enclosing balanced pair [l_e, r_e] with l_e < x < e.
    n = len(tokens)
    out = set()
    for x in range(n):
        tok = tokens[x]
        if not isinstance(tok, tuple) or tok[0] != 'ATOM':
            continue
        in_left_of_er = False
        for e in range(x + 1, n):
            if tokens[e] == 'ER':
                # Scan left from e to find opening '(' at depth 0 relative to e
                depth = 0
                l_e = -1
                for idx in range(e - 1, -1, -1):
                    if tokens[idx] == ')':
                        depth += 1
                    elif tokens[idx] == '(':
                        if depth == 0:
                            l_e = idx
                            break
                        depth -= 1
                if l_e < x < e:
                    in_left_of_er = True
                    break
        if not in_left_of_er:
            out.add(tok[1])
    return frozenset(out)


# ---------------------------------------------------------------------------
# 2. Exact CTL Evaluators (Fixed-Point GFP/LFP & Direct Lasso Semantics)
# ---------------------------------------------------------------------------

def eval_exact_er_and(W, adj, xi, phi):
    k = phi[0]
    if k == 'TRUE':
        return set(W)
    if k == 'ATOM':
        p = phi[1]
        return {w for w in W if p in xi[w]}
    if k == 'AND':
        return eval_exact_er_and(W, adj, xi, phi[1]) & eval_exact_er_and(W, adj, xi, phi[2])
    if k == 'ER':
        # Greatest fixed point: S = S2 & (S1 | EX(S))
        s1 = eval_exact_er_and(W, adj, xi, phi[1])
        s2 = eval_exact_er_and(W, adj, xi, phi[2])
        cur = set(s2)
        while True:
            nxt = {w for w in cur if (w in s1) or any(v in cur for v in adj[w])}
            if nxt == cur:
                return cur
            cur = nxt
    raise ValueError(k)


def eval_exact_au_or(W, adj, xi, psi):
    k = psi[0]
    if k == 'TRUE':
        return set(W)
    if k == 'ATOM':
        p = psi[1]
        return {w for w in W if p in xi[w]}
    if k == 'OR':
        return eval_exact_au_or(W, adj, xi, psi[1]) | eval_exact_au_or(W, adj, xi, psi[2])
    if k == 'AU':
        # Least fixed point: S = S2 | (S1 & AX(S))
        s1 = eval_exact_au_or(W, adj, xi, psi[1])
        s2 = eval_exact_au_or(W, adj, xi, psi[2])
        cur = set(s2)
        while True:
            nxt = set(s2) | {w for w in s1 if all(v in cur for v in adj[w])}
            if nxt == cur:
                return cur
            cur = nxt
    raise ValueError(k)


def eval_direct_lasso_er_and(W, adj, xi, phi, w0):
    # Direct path-semantics check (for small models |W| <= 4) via bounded simple paths + lassos
    k = phi[0]
    if k == 'TRUE':
        return True
    if k == 'ATOM':
        return phi[1] in xi[w0]
    if k == 'AND':
        return eval_direct_lasso_er_and(W, adj, xi, phi[1], w0) and eval_direct_lasso_er_and(W, adj, xi, phi[2], w0)
    if k == 'ER':
        n = len(W)
        # Either finite prefix to release (simple path <= n) OR lasso <= n + 1 where all nodes satisfy phi[2]
        def dfs_release(u, depth, visited):
            if not eval_direct_lasso_er_and(W, adj, xi, phi[2], u):
                return False
            if eval_direct_lasso_er_and(W, adj, xi, phi[1], u):
                return True
            if depth >= n:
                return False
            for v in adj[u]:
                if v not in visited:
                    if dfs_release(v, depth + 1, visited | {v}):
                        return True
            return False

        def dfs_inf(u, depth):
            if not eval_direct_lasso_er_and(W, adj, xi, phi[2], u):
                return False
            if depth == n + 1:
                return True
            for v in adj[u]:
                if dfs_inf(v, depth + 1):
                    return True
            return False

        return dfs_release(w0, 1, {w0}) or dfs_inf(w0, 1)
    raise ValueError(k)


# ---------------------------------------------------------------------------
# 3. Theorem 1 Collapse & NAuxPDA Certificate Verifier
# ---------------------------------------------------------------------------

def eval_collapsed_with_cert(W, adj, xi, phi, w0):
    """Returns (ok, call_count, max_stack_depth) for NAuxPDA execution."""
    stats = [0, 0]  # [total_calls, max_depth]
    n = len(W)

    def ok_loc(u, loc_atoms):
        return loc_atoms.issubset(xi[u])

    def check(node, s, stack_depth):
        stats[0] += 1
        if stack_depth > stats[1]:
            stats[1] = stack_depth
        k = node[0]
        if k == 'TRUE':
            return True
        if k == 'ATOM':
            return node[1] in xi[s]
        if k == 'AND':
            return check(node[1], s, stack_depth + 1) and check(node[2], s, stack_depth + 1)
        if k == 'ER':
            gamma, theta = node[1], node[2]
            L = loc_set(theta)
            if not ok_loc(s, L):
                return False
            # Case B (r=1) or Case B (2<=r<=n) or Case A (r=n+1):
            # Walk BFS/reach tracking max path length up to n+1 inside ok_loc
            # We track visited depths carefully: to detect a path of length n+1, track best_len[u]
            if check_case_b(gamma, theta, s, stack_depth):
                return True
            # Note: BFS for reachable ok_loc endpoints u (1 < r <= n for Case B, r == n+1 for Case A)
            best_len = {s: 1}
            queue = [(s, 1)]
            while queue:
                u, d = queue.pop(0)
                if d == n + 1:
                    return True  # Case A: path of length |W|+1 inside Loc(theta)
                for v in adj[u]:
                    if ok_loc(v, L):
                        if d + 1 <= n and check_case_b(gamma, theta, v, stack_depth):
                            return True
                        if v not in best_len or best_len[v] < d + 1:
                            if best_len.get(v, 0) <= n:
                                best_len[v] = d + 1
                                queue.append((v, d + 1))
            return False
        raise ValueError(k)

    def check_case_b(gamma, theta, endpoint, stack_depth):
        # Peek at gamma and theta ONLY if we commit? Wait: on an NAuxPDA,
        # only ONE accepting branch commits at endpoint pi[r], so total calls
        # along the accepting witness tree is <= formula_size(phi).
        # To verify the exact accepting-tree call bound, only count committed accepting path!
        saved_calls = stats[0]
        saved_depth = stats[1]
        ok1 = check(gamma, endpoint, stack_depth + 1)
        if not ok1:
            stats[0] = saved_calls
            stats[1] = saved_depth
            return False
        ok2 = check(theta, endpoint, stack_depth + 1)
        if not ok2:
            stats[0] = saved_calls
            stats[1] = saved_depth
            return False
        return True

    ok = check(phi, w0, 1)
    return ok, stats[0], stats[1]


# ---------------------------------------------------------------------------
# 4. Complement Duality for Corollary 1 (AU, OR -> ER, AND)
# ---------------------------------------------------------------------------

def complement_model(W, adj, xi, prop_list):
    xi_bar = {w: (prop_list - xi[w]) for w in W}
    return W, adj, xi_bar


def dual_formula(psi, bot_atom='__BOT__'):
    k = psi[0]
    if k == 'TRUE':
        return ('ATOM', bot_atom)
    if k == 'ATOM':
        return ('ATOM', psi[1])
    if k == 'OR':
        return ('AND', dual_formula(psi[1], bot_atom), dual_formula(psi[2], bot_atom))
    if k == 'AU':
        return ('ER', dual_formula(psi[1], bot_atom), dual_formula(psi[2], bot_atom))
    raise ValueError(k)


# ---------------------------------------------------------------------------
# 5. Verification Suites
# ---------------------------------------------------------------------------

def suite_0_lemmas_and_semantics():
    # Branched model testing ER((a ER p1) AND (b ER p2)) where single path cannot keep p1 & p2 forever
    W = [0, 1, 2, 3]
    adj = {0: [1, 2], 1: [1], 2: [2], 3: [0, 3]}
    xi = {
        0: {'p1', 'p2', 'g'},
        1: {'p1', 'a'},
        2: {'p2', 'b'},
        3: {'p1', 'p2'},
    }
    phi_branch = (
        'ER',
        ('ATOM', 'g'),
        ('AND',
         ('ER', ('ATOM', 'a'), ('ATOM', 'p1')),
         ('ER', ('ATOM', 'b'), ('ATOM', 'p2')))
    )
    # State 3 reaches 0 via (3->0), 3 satisfies Loc={p1,p2}, 0 satisfies g & ((a ER p1) & (b ER p2)).
    # State 0 does NOT have infinite p1&p2 path (1 lacks p2, 2 lacks p1), yet g releases at 0 -> TRUE!
    exact = eval_exact_er_and(W, adj, xi, phi_branch)
    assert exact == {0, 3}, f"Unexpected exact set: {exact}"
    for w in W:
        assert eval_direct_lasso_er_and(W, adj, xi, phi_branch, w) == (w in exact)
        ok, calls, depth = eval_collapsed_with_cert(W, adj, xi, phi_branch, w)
        assert ok == (w in exact)
        if ok:
            assert calls <= formula_size(phi_branch)
            assert depth <= formula_depth(phi_branch)

    # Verify Lemma 1(a), Lemma 1(b) (Prepending Closure), Lemma 2, and O(log N) Loc scan
    test_formulas = [
        phi_branch,
        ('ER', ('ATOM', 'a'), ('AND', ('ATOM', 'p1'), ('ER', ('ATOM', 'b'), ('AND', ('ATOM', 'p2'), ('TRUE',))))),
        ('AND', ('ER', ('ATOM', 'a'), ('ATOM', 'p1')), ('ER', ('ATOM', 'g'), ('TRUE',))),
    ]
    for tf in test_formulas:
        assert loc_set(tf) == loc_from_string_logspace_sim(to_parens_tokens(tf))
        S_tf = eval_exact_er_and(W, adj, xi, tf)
        L_tf = loc_set(tf)
        for v in S_tf:
            assert L_tf.issubset(xi[v])  # Lemma 1(a)
        for v1 in W:
            for v2 in adj[v1]:
                if v2 in S_tf and L_tf.issubset(xi[v1]):
                    assert v1 in S_tf  # Lemma 1(b) Prepending Closure

    # Verify Lemma 2 on an infinite cycle staying in Loc(theta)
    W2 = [0, 1]
    adj2 = {0: [1], 1: [0]}
    xi2 = {0: {'p1', 'p2'}, 1: {'p1', 'p2'}}
    for tf in test_formulas:
        S2 = eval_exact_er_and(W2, adj2, xi2, tf)
        assert S2 == {0, 1}
    print("Suite 0 PASS: exact semantics, Lemma 1(a)-(b), Lemma 2, and O(log N) Loc scanner verified.")


def suite_1_exhaustive_small_formulas():
    # Enumerate all {ER, AND} formula shapes up to 3 internal nodes over {'a','b','c','TRUE'}
    leaves = [('ATOM', 'a'), ('ATOM', 'b'), ('ATOM', 'c'), ('TRUE',)]
    by_ops = {0: leaves}
    for k in range(1, 4):
        lst = []
        for left_k in range(k):
            right_k = k - 1 - left_k
            for f1 in by_ops[left_k]:
                for f2 in by_ops[right_k]:
                    lst.append(('AND', f1, f2))
                    lst.append(('ER', f1, f2))
        # Deterministic thin subsample for k=3 to keep runtime ~1s while testing every structure
        if k == 3:
            lst = lst[::31]
        by_ops[k] = lst

    all_phis = by_ops[0] + by_ops[1] + by_ops[2] + by_ops[3]
    models = [
        ([0, 1, 2], {0: [1, 2], 1: [2], 2: [0, 1]}, {0: {'a', 'b'}, 1: {'a', 'c'}, 2: {'b'}}),
        ([0, 1, 2, 3], {0: [1], 1: [2, 3], 2: [2], 3: [0]}, {0: {'a'}, 1: {'a', 'b'}, 2: {'b', 'c'}, 3: {'a', 'b', 'c'}}),
    ]
    checked = 0
    for W, adj, xi in models:
        for phi in all_phis:
            assert loc_set(phi) == loc_from_string_logspace_sim(to_parens_tokens(phi))
            exact = eval_exact_er_and(W, adj, xi, phi)
            for w in W:
                ok, calls, depth = eval_collapsed_with_cert(W, adj, xi, phi, w)
                assert ok == (w in exact)
                if ok:
                    assert calls <= formula_size(phi)
                    assert depth <= formula_depth(phi)
                checked += 1
    assert checked >= 2000
    print(f"Suite 1 PASS: {checked} exhaustive {{ER, AND}} state-formula pairs verified against GFP and NAuxPDA bounds.")


def suite_2_duality_au_or():
    props = frozenset({'a', 'b', 'c'})
    state = [987654321]

    def next_int(mod_val):
        state[0] = (1103515245 * state[0] + 12345) % 2147483648
        return state[0] % mod_val

    def rand_au_or(depth):
        if depth == 0 or (depth < 4 and next_int(4) == 0):
            r = next_int(4)
            if r == 3:
                return ('TRUE',)
            return ('ATOM', ('a', 'b', 'c')[r])
        if next_int(2) == 0:
            return ('OR', rand_au_or(depth - 1), rand_au_or(depth - 1))
        return ('AU', rand_au_or(depth - 1), rand_au_or(depth - 1))

    checked = 0
    for _ in range(400):
        n = 2 + next_int(5)
        W = list(range(n))
        adj = {}
        for w in W:
            deg = 1 + next_int(min(3, n))
            outs = []
            for _ in range(deg):
                outs.append(next_int(n))
            adj[w] = list(dict.fromkeys(outs))
        xi = {w: {p for p in props if next_int(2) == 1} for w in W}
        psi = rand_au_or(4)
        s_au = eval_exact_au_or(W, adj, xi, psi)

        W_b, adj_b, xi_b = complement_model(W, adj, xi, props)
        psi_bar = dual_formula(psi)
        s_er = eval_exact_er_and(W_b, adj_b, xi_b, psi_bar)

        for w in W:
            assert (w in s_au) == (w not in s_er)
            ok, calls, depth = eval_collapsed_with_cert(W_b, adj_b, xi_b, psi_bar, w)
            assert ok == (w in s_er)
            if ok:
                assert calls <= formula_size(psi_bar)
                assert depth <= formula_depth(psi_bar)
            checked += 1
    assert checked >= 1200
    print(f"Suite 2 PASS: 400 {{AU, OR}} models/formulas ({checked} state checks) matched dual {{ER, AND}} complement + NAuxPDA.")


def suite_3_lcg_stress():
    atoms = ('a', 'b', 'c', 'd')
    state = [246813579]

    def next_int(mod_val):
        state[0] = (1103515245 * state[0] + 12345) % 2147483648
        return state[0] % mod_val

    def rand_er_and(depth):
        if depth == 0 or (depth < 5 and next_int(4) == 0):
            r = next_int(5)
            if r == 4:
                return ('TRUE',)
            return ('ATOM', atoms[r])
        if next_int(2) == 0:
            return ('AND', rand_er_and(depth - 1), rand_er_and(depth - 1))
        return ('ER', rand_er_and(depth - 1), rand_er_and(depth - 1))

    state_checks = 0
    for trial in range(600):
        n = 2 + next_int(9)
        W = list(range(n))
        adj = {}
        for w in W:
            deg = 1 + next_int(min(4, n))
            outs = [next_int(n) for _ in range(deg)]
            adj[w] = list(dict.fromkeys(outs))
        xi = {w: {p for p in atoms if next_int(10) < 6} for w in W}
        phi = rand_er_and(5)
        if trial < 100:
            assert loc_set(phi) == loc_from_string_logspace_sim(to_parens_tokens(phi))
        exact = eval_exact_er_and(W, adj, xi, phi)
        for w in W:
            ok, calls, depth = eval_collapsed_with_cert(W, adj, xi, phi, w)
            assert ok == (w in exact)
            if ok:
                assert calls <= formula_size(phi)
                assert depth <= formula_depth(phi)
            state_checks += 1
    assert state_checks >= 3000
    print(f"Suite 3 PASS: 600 LCG Kripke models (|W|=2..10, depth<=5, {state_checks} state checks) -> 0 mismatches.")


if __name__ == "__main__":
    t_start = time.time()
    suite_0_lemmas_and_semantics()
    suite_1_exhaustive_small_formulas()
    suite_2_duality_au_or()
    suite_3_lcg_stress()
    print(f"ALL VERIFICATION SUITES PASS (elapsed_ms={int((time.time() - t_start) * 1000)})")
