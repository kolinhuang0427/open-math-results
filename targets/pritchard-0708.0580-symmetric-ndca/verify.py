"""Pure-stdlib, zero-float, zero-div, zero-pow, zero-bitop verifier for pritchard-0708.0580-symmetric-ndca.

Checks:
1. Hardened AST self-audit: imports only ast/itertools/pathlib; bans float/complex literals,
   div/floordiv/mod/pow/shift/bitwise ops, and calls to float/complex/pow/divmod/round/eval/exec/compile/__import__/getattr/setattr/delattr.
2. Proposition 0 (|Q'| = |Q|^2 relational-composition Model E1 NDCA):
   - exact agreement on all full binary parse trees of lengths 1..4 for a non-symmetric 3-state NFA
     and for the symmetric NFA A_3^inf.
3. Lemma 1 (Moon-Moser bound f(G)^3 <= 3^m):
   - exhaustive check of exact maximal independent set count f(G) across all 1,100 labeled simple
     graphs on m = 0..5 vertices, plus x^3 <= 3^x (x = 1..50) and 27*(x+1)^3 < 81*x^3 (x = 3..50).
4. Theorem 1 (Existential NDCA disproof via L_r^inf, Models E2 & E1):
   - completeness and exact 3-clause reachability state-set invariant of A_r^inf (|Q| = r+2):
     exhaustive on r=2,3 (lengths 1..4) and r=4 (lengths 1..3), plus all length-1/2 words and
     sampled longer words for r=5,6;
   - exact pure-integer lower bounds 3^{|Q'|-1} >= binom(r, floor(r/2))^3 > 3^{r+1} for r=5..30
     (wins: r=5: 7<8, r=6: 8<10, r=8: 10<13, r=20: 22<35) and inductive step 8*next^3 >= 27*cur^3 for r=2..30;
   - matching Model E1 existential NDCA upper bounds:
     * r=4 (6 states via K_3 U K_2): exact agreement on ALL full binary parse trees of lengths 1..4;
     * r=5 (8 states via K_4 U K_3, matching lower bound 8 exactly): exact agreement on ALL 2,110
       full binary parse trees of lengths 1..3 plus monochromatic and mixed length-4 parse trees.
5. Theorem 2 (Exponential blowup for eq:kobe Models K1-K4 via L'_k):
   - exact reachability state-set invariant (delta(q_0, w) cap [k] == {i : a_i not in w},
     q_0 not in delta(q_0, w), q_dead in delta(q_0, w) <=> (k==1 or |alph(w)|>=2)) for BOTH A_k and tilde{A}_k:
     exhaustive on k=1,2,3 (lengths 1..4) and k=4 (lengths 1..3), plus full/reversed/single-missing/pair words for k=8,9,10;
   - exhaustive balanced-subtree check across all Catalan size profiles for k=3..10;
   - two-way swap injectivity (k=5) and exact permutation-contiguity counting (k=5, 6);
   - Pascal-triangle lower bounds for k=8..20 and induction ratio checks for k>=10;
   - exact Myhill-Nerode index computation on Sigma_k^+ confirming index == 2^k - 1 for k=1..6
     and 2^k - 1 > k + 2 for k=3..7.
6. Corollary 3 (Unary-alphabet exponential separation for Models K3-K4):
   - exact NFA language check (lengths 1..2P) and pairwise CRT distinguishability for (3,5) and (2,3,5).
"""

import ast
import itertools
from pathlib import Path


def ast_self_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename="verify.py")
    allowed_imports = {"ast", "itertools", "pathlib"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
    )
    banned_unary = (ast.Invert,)
    banned_calls = {
        "float",
        "complex",
        "pow",
        "divmod",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
    }
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                raise AssertionError("disallowed import-from: " + str(node.module))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("float/complex constant disallowed: " + repr(node.value))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError("disallowed binop: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, banned_unary):
            raise AssertionError("disallowed unaryop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            raise AssertionError("disallowed augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                raise AssertionError("disallowed call: " + node.func.id)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


def ipow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def floor_div_2(r):
    m = 0
    while 2 * (m + 1) <= r:
        m += 1
    return m


def ceil_div_3(k):
    m = 0
    while 3 * m < k:
        m += 1
    return m


def floor_2k_div_3(k):
    m = 0
    while 3 * (m + 1) <= 2 * k:
        m += 1
    return m


def ceil_quot(num, den):
    q = 0
    while q * den < num:
        q += 1
    if q * den < num:
        raise AssertionError("ceil_quot failed")
    if q > 0 and (q - 1) * den >= num:
        raise AssertionError("ceil_quot not minimal")
    return q


def pascal_table(max_k):
    tab = [[1]]
    for n in range(1, max_k + 1):
        row = [1]
        prev = tab[n - 1]
        for j in range(1, n):
            row.append(prev[j - 1] + prev[j])
        row.append(1)
        tab.append(row)
    return tab


def run_nfa_states(start, delta, word):
    cur = {start}
    for ch in word:
        nxt = set()
        for q in cur:
            nxt.update(delta[(q, ch)])
        cur = nxt
    return cur


def gen_all_binary_trees(word):
    """Yield every full binary parse tree over a nonempty tuple word."""
    n = len(word)
    if n == 1:
        yield word[0]
        return
    for split in range(1, n):
        for tl in gen_all_binary_trees(word[:split]):
            for tr in gen_all_binary_trees(word[split:]):
                yield (tl, tr)


def eval_ndca_tree(alpha, comb, tree):
    if not isinstance(tree, tuple):
        return alpha[tree]
    sl = eval_ndca_tree(alpha, comb, tree[0])
    sr = eval_ndca_tree(alpha, comb, tree[1])
    out = set()
    for ql in sl:
        for qr in sr:
            out.update(comb.get((ql, qr), ()))
    return frozenset(out)


# =========================================================================
# Proposition 0: |Q'| = |Q|^2 relational-composition Model E1 NDCA
# =========================================================================
def build_relcomp_ndca(n_states, alphabet, start, delta, accept):
    alpha = {}
    for ch in alphabet:
        s = set()
        for p in range(n_states):
            for q in delta[(p, ch)]:
                s.add((p, q))
        alpha[ch] = frozenset(s)
    comb = {}
    for p in range(n_states):
        for q in range(n_states):
            for s in range(n_states):
                comb[((p, q), (q, s))] = frozenset([(p, s)])
    f_acc = frozenset((start, qf) for qf in accept)
    return alpha, comb, f_acc


def build_nfa_Lr_inf(r):
    # Alphabet: subsets of {1..r} of size floor(r/2), indexed 0..N-1
    half = floor_div_2(r)
    subsets = [frozenset(c) for c in itertools.combinations(range(1, r + 1), half)]
    # States: 0 = q_0, 1..r = q_1..q_r, r+1 = q_acc
    n_states = r + 2
    q_acc = r + 1
    delta = {}
    for sym_idx, X in enumerate(subsets):
        delta[(0, sym_idx)] = frozenset({0}.union(X))
        for i in range(1, r + 1):
            if i in X:
                delta[(i, sym_idx)] = frozenset({i})
            else:
                delta[(i, sym_idx)] = frozenset({i, q_acc})
        delta[(q_acc, sym_idx)] = frozenset({q_acc})
    # Verify completeness
    for q in range(n_states):
        for sym_idx in range(len(subsets)):
            if not delta[(q, sym_idx)]:
                raise AssertionError("A_r^inf incomplete")
    return subsets, n_states, 0, delta, frozenset({q_acc})


def verify_prop0_relcomp():
    checked_trees = 0
    # 1. Non-symmetric 3-state NFA over {0, 1}
    delta_ns = {
        (0, 0): frozenset({0, 1}),
        (0, 1): frozenset({0}),
        (1, 0): frozenset({2}),
        (1, 1): frozenset({1}),
        (2, 0): frozenset(),
        (2, 1): frozenset({2}),
    }
    acc_ns = frozenset({2})
    alpha, comb, f_acc = build_relcomp_ndca(3, [0, 1], 0, delta_ns, acc_ns)
    for length in range(1, 5):
        for w in itertools.product((0, 1), repeat=length):
            want = not run_nfa_states(0, delta_ns, w).isdisjoint(acc_ns)
            for t in gen_all_binary_trees(w):
                got = not eval_ndca_tree(alpha, comb, t).isdisjoint(f_acc)
                if got != want:
                    raise AssertionError("Prop 0 mismatch on non-sym NFA")
                checked_trees += 1

    # 2. Symmetric NFA A_3^inf (5 states, 3 symbols)
    subsets, ns, st, dl, acc = build_nfa_Lr_inf(3)
    alpha2, comb2, f_acc2 = build_relcomp_ndca(ns, range(len(subsets)), st, dl, acc)
    for length in range(1, 5):
        for w in itertools.product(range(len(subsets)), repeat=length):
            want = len(set(w)) >= 2
            for t in gen_all_binary_trees(w):
                got = not eval_ndca_tree(alpha2, comb2, t).isdisjoint(f_acc2)
                if got != want:
                    raise AssertionError("Prop 0 mismatch on A_3^inf")
                checked_trees += 1
    print("PROP0_RELCOMP=PASS trees=" + str(checked_trees))


# =========================================================================
# Lemma 1: Moon-Moser bound f(G)^3 <= 3^m (exhaustive m=0..5 + arithmetic)
# =========================================================================
def count_mis(m, adj):
    # adj[v] is set of neighbors of v in 0..m-1
    verts = list(range(m))
    mis_cnt = 0
    for r in range(m + 1):
        for comb in itertools.combinations(verts, r):
            iset = set(comb)
            indep = True
            for u in comb:
                if not adj[u].isdisjoint(iset):
                    indep = False
                    break
            if not indep:
                continue
            # Check maximality: every v not in iset has a neighbor in iset
            maximal = True
            for v in verts:
                if v not in iset and adj[v].isdisjoint(iset):
                    maximal = False
                    break
            if maximal:
                mis_cnt += 1
    return mis_cnt


def verify_lemma1_moon_moser():
    # Pure-integer check x^3 <= 3^x for x=1..50 and 27*(x+1)^3 < 81*x^3 for x=3..50
    for x in range(1, 51):
        if x * x * x > ipow(3, x):
            raise AssertionError("x^3 <= 3^x failed at x=" + str(x))
        if x >= 3 and not (27 * (x + 1) * (x + 1) * (x + 1) < 81 * x * x * x):
            raise AssertionError("inductive inequality failed at x=" + str(x))

    # Exhaustive check over ALL 2^{binom(m, 2)} labeled simple graphs for m=0..5
    graphs_checked = 0
    max_by_m = []
    for m in range(6):
        edges = list(itertools.combinations(range(m), 2))
        n_edges = len(edges)
        pow3 = ipow(3, m)
        best = 0
        for bits in itertools.product((0, 1), repeat=n_edges):
            adj = [set() for _ in range(m)]
            for idx, b in enumerate(bits):
                if b == 1:
                    u, v = edges[idx]
                    adj[u].add(v)
                    adj[v].add(u)
            f = count_mis(m, adj)
            if f * f * f > pow3:
                raise AssertionError("Moon-Moser violated at m=" + str(m))
            if f > best:
                best = f
            graphs_checked += 1
        max_by_m.append((m, best))
    if max_by_m != [(0, 1), (1, 1), (2, 2), (3, 3), (4, 4), (5, 6)]:
        raise AssertionError("unexpected exact Moon-Moser maxima: " + str(max_by_m))
    print("LEMMA1_MOON_MOSER=PASS graphs=" + str(graphs_checked) + " max_mis=" + str(max_by_m))


# =========================================================================
# Theorem 1: Existential NDCA disproof via L_r^inf (Models E2 & E1)
# =========================================================================
def verify_thm1_nfa_and_bounds():
    # 1. Verify exact 3-clause reachability state-set invariant of A_r^inf
    state_checks = 0
    for r, max_len in [(2, 4), (3, 4), (4, 3)]:
        subsets, ns, st, dl, acc = build_nfa_Lr_inf(r)
        q_acc = r + 1
        for length in range(1, max_len + 1):
            for w in itertools.product(range(len(subsets)), repeat=length):
                reached = run_nfa_states(st, dl, w)
                union_x = set()
                for sym_idx in w:
                    union_x.update(subsets[sym_idx])
                want_acc = len(set(w)) >= 2
                expected = {0}.union(union_x)
                if want_acc:
                    expected.add(q_acc)
                if reached != expected:
                    raise AssertionError("A_r^inf state invariant failed r=" + str(r) + " w=" + str(w))
                state_checks += 1

    # Also check ALL length-1 and length-2 words + sampled longer words for r=5 (10 syms) and r=6 (20 syms)
    for r in (5, 6):
        subsets, ns, st, dl, acc = build_nfa_Lr_inf(r)
        q_acc = r + 1
        n_sym = len(subsets)
        for a in range(n_sym):
            for w in ((a,), (a, a), (a, a, a)):
                reached = run_nfa_states(st, dl, w)
                expected = {0}.union(subsets[a])
                if reached != expected:
                    raise AssertionError("A_r^inf mono check failed r=" + str(r))
                state_checks += 1
            for b in range(n_sym):
                if a != b:
                    for w in ((a, b), (a, a, b), (a, b, a)):
                        reached = run_nfa_states(st, dl, w)
                        expected = {0}.union(subsets[a]).union(subsets[b]).union({q_acc})
                        if reached != expected:
                            raise AssertionError("A_r^inf pair check failed r=" + str(r))
                        state_checks += 1

    # 2. Pure-integer Moon-Moser lower bounds 3^{|Q'|-1} >= binom(r, floor(r/2))^3 > 3^{r+1} for r=5..30
    tab = pascal_table(31)
    wins = []
    for r in range(2, 31):
        cur = tab[r][floor_div_2(r)]
        nxt = tab[r + 1][floor_div_2(r + 1)]
        # Verify inductive ratio 8 * nxt^3 >= 27 * cur^3 (so nxt^3 > 3 * cur^3)
        if 8 * nxt * nxt * nxt < 27 * cur * cur * cur:
            raise AssertionError("Theorem 1 inductive ratio failed at r=" + str(r))
        if r >= 5:
            cur3 = cur * cur * cur
            if not (cur3 > ipow(3, r + 1)):
                raise AssertionError("binom^3 > 3^{r+1} failed at r=" + str(r))
            # Find exact minimal m >= 0 with 3^m >= cur^3
            m_lb = 0
            p3 = 1
            while p3 < cur3:
                p3 = p3 * 3
                m_lb += 1
            q_lb = m_lb + 1
            nfa_sz = r + 2
            if q_lb <= nfa_sz:
                raise AssertionError("Theorem 1 failed to beat NFA at r=" + str(r))
            if r >= 8 and m_lb <= nfa_sz:
                raise AssertionError("expected m_lb > nfa_sz even without F' at r=" + str(r))
            if r in (5, 6, 8, 10, 15, 20, 30):
                wins.append((r, cur, nfa_sz, q_lb))

    # 3. Verify matching Model E1 existential NDCA upper bounds (r=4: 6 states via K_3 U K_2; r=5: 8 states via K_4 U K_3)
    def build_clique_ndca(n_syms, dims):
        # dims = tuple of clique sizes (s_1, ..., s_d) with prod >= n_syms
        codes = list(itertools.product(*[range(s) for s in dims]))
        if len(codes) < n_syms:
            raise AssertionError("clique product too small")
        q_acc = ("ACC", 0)
        states = set()
        for j, s in enumerate(dims):
            for a in range(s):
                states.add((j, a))
        states.add(q_acc)
        alpha = {}
        for sym in range(n_syms):
            code = codes[sym]
            alpha[sym] = frozenset((j, code[j]) for j in range(len(dims)))
        comb = {}
        for j, s in enumerate(dims):
            for a in range(s):
                comb[((j, a), (j, a))] = frozenset([(j, a)])
                for b in range(s):
                    if a != b:
                        comb[((j, a), (j, b))] = frozenset([q_acc])
        for q in states:
            comb[(q_acc, q)] = frozenset([q_acc])
            comb[(q, q_acc)] = frozenset([q_acc])
        return len(states), alpha, comb, frozenset([q_acc])

    ub_trees = 0
    # r=4: N=6, K_3 U K_2 -> 6 states; check ALL full binary parse trees of lengths 1..4
    sz4, a4, c4, f4 = build_clique_ndca(6, (3, 2))
    if sz4 != 6:
        raise AssertionError("expected 6 states for r=4")
    for length in range(1, 5):
        for w in itertools.product(range(6), repeat=length):
            want = len(set(w)) >= 2
            for t in gen_all_binary_trees(w):
                got = not eval_ndca_tree(a4, c4, t).isdisjoint(f4)
                if got != want:
                    raise AssertionError("r=4 matching E1 NDCA mismatch")
                ub_trees += 1

    # r=5: N=10, K_4 U K_3 -> 8 states (exact match to lower bound 8!); check ALL 2,110 parse trees of lengths 1..3 + length-4 checks
    sz5, a5, c5, f5 = build_clique_ndca(10, (4, 3))
    if sz5 != 8:
        raise AssertionError("expected 8 states for r=5")
    for length in range(1, 4):
        for w in itertools.product(range(10), repeat=length):
            want = len(set(w)) >= 2
            for t in gen_all_binary_trees(w):
                got = not eval_ndca_tree(a5, c5, t).isdisjoint(f5)
                if got != want:
                    raise AssertionError("r=5 matching E1 NDCA mismatch")
                ub_trees += 1
    # Length-4 monochromatic and mixed checks for r=5
    for sym in range(10):
        w = (sym, sym, sym, sym)
        for t in gen_all_binary_trees(w):
            if not eval_ndca_tree(a5, c5, t).isdisjoint(f5):
                raise AssertionError("r=5 mono length-4 accepted")
            ub_trees += 1
        other = 0 if sym != 0 else 1
        for w in ((sym, sym, sym, other), (sym, other, sym, sym), (sym, sym, other, other)):
            for t in gen_all_binary_trees(w):
                if eval_ndca_tree(a5, c5, t).isdisjoint(f5):
                    raise AssertionError("r=5 mixed length-4 rejected")
                ub_trees += 1

    print(
        "THM1_EXISTENTIAL=PASS state_checks=" + str(state_checks)
        + " ub_trees=" + str(ub_trees)
        + " wins=" + str(wins)
    )


# =========================================================================
# Theorem 2: Exponential blowup for eq:kobe Models K1-K4 via L'_k
# =========================================================================
def build_nfa_Lprime(k, complete=False):
    # States: 0 = q_0, 1..k = q_1..q_k, (k+1 = q_dead if complete)
    n_states = (k + 2) if complete else (k + 1)
    accept = frozenset(range(1, k + 1))
    delta = {}
    for q in range(n_states):
        for j in range(k):
            if q == 0:
                nxt = {i for i in range(1, k + 1) if i != j + 1}
                if complete and not nxt:
                    nxt = {k + 1}
            elif q <= k:
                if q == j + 1:
                    nxt = {k + 1} if complete else set()
                else:
                    nxt = {q}
            else:
                nxt = {k + 1}
            if complete and not nxt:
                raise AssertionError("incomplete transition")
            delta[(q, j)] = frozenset(nxt)
    return n_states, 0, delta, accept


def verify_thm2_nfa_and_mn():
    checked = 0
    # Exhaustive exact reachability state-set invariant check on k=1,2,3 (lengths 1..4) and k=4 (lengths 1..3)
    for k, max_len in [(1, 4), (2, 4), (3, 4), (4, 3)]:
        for complete in (False, True):
            ns, st, dl, acc = build_nfa_Lprime(k, complete)
            expected_ns = k + 2 if complete else k + 1
            if ns != expected_ns:
                raise AssertionError("unexpected state count")
            for length in range(1, max_len + 1):
                for w in itertools.product(range(k), repeat=length):
                    reached = run_nfa_states(st, dl, w)
                    present = set(w)
                    expected = {i for i in range(1, k + 1) if (i - 1) not in present}
                    if complete and (k == 1 or len(present) >= 2):
                        expected.add(k + 1)
                    if reached != expected:
                        raise AssertionError("L'_k state invariant mismatch k=" + str(k) + " w=" + str(w))
                    got_acc = not reached.isdisjoint(acc)
                    want_acc = len(present) < k
                    if got_acc != want_acc:
                        raise AssertionError("L'_k accept mismatch")
                    checked += 1

    # Exact reachability state-set invariant check for BOTH A_k and tilde{A}_k on k=8, 9, 10
    for k in (8, 9, 10):
        for complete in (False, True):
            ns, st, dl, acc = build_nfa_Lprime(k, complete)
            w_all = tuple(range(k))
            test_words = [w_all, tuple(reversed(w_all)), (0,), (0, 0), (0, 1)]
            for miss in range(k):
                test_words.append(tuple(j for j in range(k) if j != miss))
            for w in test_words:
                reached = run_nfa_states(st, dl, w)
                present = set(w)
                expected = {i for i in range(1, k + 1) if (i - 1) not in present}
                if complete and len(present) >= 2:
                    expected.add(k + 1)
                if reached != expected:
                    raise AssertionError("L'_k high-k state invariant mismatch k=" + str(k))
                checked += 1

    # Exact Myhill-Nerode index computation on Sigma_k^+ for L'_k (k=1..6):
    # Each nonempty subset S <= [k] determines a unique right-congruence signature
    # over nonempty suffixes T <= [k] (plus empty suffix eps for membership in L'_k):
    # w_S * w_T in L'_k <=> (S U T) != [k].
    mn_indices = []
    for k in range(1, 7):
        all_nonempty = []
        for r in range(1, k + 1):
            for c in itertools.combinations(range(k), r):
                all_nonempty.append(frozenset(c))
        # Also include empty suffix (testing membership of w_S itself)
        suffixes = [frozenset()] + all_nonempty
        sigs = set()
        for S in all_nonempty:
            sig = tuple(len(S.union(T)) < k for T in suffixes)
            sigs.add(sig)
        want_idx = ipow(2, k) - 1
        if len(sigs) != want_idx:
            raise AssertionError("Myhill-Nerode index mismatch at k=" + str(k))
        mn_indices.append((k, len(sigs)))
    print("THM2_NFA_AND_MN=PASS state_checks=" + str(checked) + " mn_indices=" + str(mn_indices))


def gen_tree_sizes(k):
    memo = {1: {(1,)}}
    for n in range(2, k + 1):
        res = set()
        for left in range(1, n):
            right = n - left
            for ls in memo[left]:
                for rs in memo[right]:
                    merged = tuple(sorted(set(ls).union(rs).union({n})))
                    res.add(merged)
        memo[n] = res
    return memo[k]


def verify_thm2_comb_and_bounds():
    # Balanced-subtree claim across all Catalan size profiles for k=3..10
    total_profiles = 0
    for k in range(3, 11):
        lo = ceil_div_3(k)
        hi = floor_2k_div_3(k)
        if k - hi != lo:
            raise AssertionError("k - floor(2k/3) == ceil(k/3) failed")
        profiles = gen_tree_sizes(k)
        for prof in profiles:
            if not any(lo <= t <= hi for t in prof):
                raise AssertionError("no balanced subtree for k=" + str(k))
            total_profiles += 1

    # Two-way swap injectivity on k=5
    k = 5
    universe = frozenset(range(k))
    subs = [frozenset(c) for r in range(k + 1) for c in itertools.combinations(range(k), r)]
    pairs = 0
    for S in subs:
        for T in subs:
            both_full = (
                ((universe.difference(S)).union(T) == universe)
                and ((universe.difference(T)).union(S) == universe)
            )
            if both_full != (S == T):
                raise AssertionError("swap injectivity mismatch")
            pairs += 1

    # Exact permutation-contiguity counting for k=5, 6
    facts = [1]
    for i in range(1, 8):
        facts.append(facts[i - 1] * i)
    cont_checks = 0
    for kc in (5, 6):
        lo = ceil_div_3(kc)
        hi = floor_2k_div_3(kc)
        perms = list(itertools.permutations(range(kc)))
        for t in range(lo, hi + 1):
            target = frozenset(range(t))
            cnt = 0
            for p in perms:
                for start in range(kc - t + 1):
                    if frozenset(p[start:start + t]) == target:
                        cnt += 1
                        break
            expected = (kc - t + 1) * facts[t] * facts[kc - t]
            if cnt != expected:
                raise AssertionError("contiguity count mismatch")
            cont_checks += 1

    # Pascal-triangle lower bounds for k=8..20 and induction ratios
    tab = pascal_table(20)
    wins = []
    for k in range(8, 21):
        lo = ceil_div_3(k)
        hi = floor_2k_div_3(k)
        lb = None
        for t in range(lo, hi + 1):
            val = ceil_quot(tab[k][t], k - t + 1)
            if lb is None or val < lb:
                lb = val
        if lb <= k + 1:
            raise AssertionError("expected lb > k+1 for k=" + str(k))
        if k >= 9 and lb <= k + 2:
            raise AssertionError("expected lb > k+2 for k=" + str(k))
        if k in (8, 9, 10, 12, 16, 20):
            wins.append((k, k + 1, k + 2, lb))
    if not (tab[10][4] > 10 * 12):
        raise AssertionError("induction base failed")
    for m in range(1, 20):
        if 2 * (3 * m + 1) < 3 * (m + 1):
            raise AssertionError("Case B ratio failed")
        if 2 * (3 * m + 2) < 3 * (2 * m + 1):
            raise AssertionError("Case A1 ratio failed")
        if 2 * (3 * m + 3) < 3 * (2 * m + 2):
            raise AssertionError("Case A2 ratio failed")
    if not (2 * 11 * 13 < 3 * 10 * 12):
        raise AssertionError("poly growth bound failed")
    for k in range(10, 40):
        if (k + 1) * (k + 3) * 120 > k * (k + 2) * 143:
            raise AssertionError("poly ratio monotonicity failed")
    for k in range(3, 8):
        if ipow(2, k) - 1 <= k + 2:
            raise AssertionError("Part 3 bound failed")

    print(
        "THM2_COMB_AND_BOUNDS=PASS profiles=" + str(total_profiles)
        + " swap_pairs=" + str(pairs)
        + " cont_checks=" + str(cont_checks)
        + " wins=" + str(wins)
    )


def mod_exact(n, p):
    r = n
    while r >= p:
        r -= p
    return r


def verify_cor3_unary():
    for primes in [(3, 5), (2, 3, 5)]:
        P = 1
        sum_p = 0
        for p in primes:
            P = P * p
            sum_p += p
        nfa_size = 1 + sum_p
        if P <= nfa_size:
            raise AssertionError("expected P > nfa_size")
        offsets = []
        off = 1
        for p in primes:
            offsets.append(off)
            off += p
        accept = frozenset(offsets)
        delta = {}
        delta[(0, 0)] = frozenset(offsets[i] + mod_exact(1, primes[i]) for i in range(len(primes)))
        for i, p in enumerate(primes):
            for r in range(p):
                delta[(offsets[i] + r, 0)] = frozenset([offsets[i] + mod_exact(r + 1, p)])
        for n in range(1, P + P + 1):
            got = not run_nfa_states(0, delta, (0,) * n).isdisjoint(accept)
            want = any(mod_exact(n, p) == 0 for p in primes)
            if got != want:
                raise AssertionError("unary NFA mismatch")
        for x in range(1, P + 1):
            for y in range(x + 1, P + 1):
                found_d = False
                for d in range(1, P + 1):
                    in_x = any(mod_exact(x + d, p) == 0 for p in primes)
                    in_y = any(mod_exact(y + d, p) == 0 for p in primes)
                    if in_x and (not in_y):
                        found_d = True
                        break
                if not found_d:
                    raise AssertionError("unary CRT distinguishability failed")
    print("COR3_UNARY=PASS (3,5):9<15 (2,3,5):11<30")


def main():
    ast_self_audit()
    verify_prop0_relcomp()
    verify_lemma1_moon_moser()
    verify_thm1_nfa_and_bounds()
    verify_thm2_nfa_and_mn()
    verify_thm2_comb_and_bounds()
    verify_cor3_unary()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
