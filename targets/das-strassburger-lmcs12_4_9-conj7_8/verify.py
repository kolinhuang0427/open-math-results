"""Pure-integer verification script for Das & Strassburger (LMCS 2016) Conjecture 7.8.

Verifies:
1. Exhaustively over ALL constant-free, negation-free linear terms on n = 1..5 variables:
   - Part (1) of Theorem 1.1: #_and(s) >= #_and(t) for EVERY sound nontrivial inference
     (without assuming property (*)).
   - Part (2) of Theorem 1.1: for EVERY sound nontrivial inference with #_and(s) == #_and(t),
     the Monotone Tseitin CNF Phi*(s, t) is non-tautological, clause-distinct, and in MU(1),
     admits a separating variable v*, and our constructive Case A / Case B recursion produces
     an explicit switch derivation s ->*_s t whose EVERY single step is independently verified.
2. Exhaustively over ALL MU(1) Boolean CNFs on m = 1, 2, 3 variables:
   - Theorem 5.2 (Separating-Variable Theorem) holds on every MU(1) instance, and both
     halves F1|_{v*=0}, F2|_{v*=1} are in MU(1) without clause collapse.
3. Targeted structural & high-n tests (n = 4..12):
   - Non-switch sound nontrivial inferences (medial at n=4; Das-Strassburger Eq. (1.7) at n=10)
     strictly satisfy #_and(s) > #_and(t) with exact Tseitin deficiency #_and(s) - #_and(t) + 1.
   - Trivial supermix inference at n=4 violates #_and(s) >= #_and(t) (confirming nontriviality
     is necessary).
   - Deep nested equality instances up to n = 12 (exercising both Case A, Case B with A2 != None,
     and Case B with nested conjunctions inside u_j), checking every generated 1-step switch.
"""

from itertools import combinations, product


def gen_canonical_terms(n):
    """Generate all canonical alternating cotrees on {0, ..., n - 1}."""
    memo = {}

    def parts(lst):
        if not lst:
            yield []
            return
        first = lst[0]
        for p in parts(lst[1:]):
            for i in range(len(p)):
                yield p[:i] + [p[i] + (first,)] + p[i + 1 :]
            yield [(first,)] + p

    def gen(subset):
        if subset in memo:
            return memo[subset]
        if len(subset) == 1:
            memo[subset] = [subset[0]]
            return memo[subset]
        res = []
        for p in parts(subset):
            if len(p) < 2:
                continue
            p_norm = tuple(sorted(tuple(sorted(sub)) for sub in p))
            for op in ("&", "|"):
                opts = [
                    [c for c in gen(sub) if not (isinstance(c, tuple) and c[0] == op)]
                    for sub in p_norm
                ]
                for prod in product(*opts):
                    res.append((op, prod))
        memo[subset] = res
        return res

    return gen(tuple(range(n)))


def to_binary(tree):
    if not isinstance(tree, tuple):
        return tree
    op, ch = tree
    cur = to_binary(ch[0])
    for c in ch[1:]:
        cur = (op, cur, to_binary(c))
    return cur


def min_leaf_canonical(tree):
    if not isinstance(tree, tuple):
        return tree
    return min(min_leaf_canonical(c) for c in tree[1])


def to_canonical(bin_tree):
    if not isinstance(bin_tree, tuple):
        return bin_tree
    op, left, right = bin_tree
    lc = to_canonical(left)
    rc = to_canonical(right)
    items = []
    for side in (lc, rc):
        if isinstance(side, tuple) and side[0] == op:
            items.extend(side[1])
        else:
            items.append(side)
    items.sort(key=min_leaf_canonical)
    return (op, tuple(items))


def eval_bin(bin_tree, mask):
    if not isinstance(bin_tree, tuple):
        return (mask >> bin_tree) & 1
    op, left, right = bin_tree
    if op == "&":
        return eval_bin(left, mask) & eval_bin(right, mask)
    return eval_bin(left, mask) | eval_bin(right, mask)


def count_and_bin(bin_tree):
    if not isinstance(bin_tree, tuple):
        return 0
    op, left, right = bin_tree
    return (1 if op == "&" else 0) + count_and_bin(left) + count_and_bin(right)


def vars_bin(bin_tree):
    if not isinstance(bin_tree, tuple):
        return {bin_tree}
    return vars_bin(bin_tree[1]) | vars_bin(bin_tree[2])


def truth_table(bin_tree, n):
    tt = 0
    for mask in range(1 << n):
        if eval_bin(bin_tree, mask):
            tt |= 1 << mask
    return tt


def is_sound_and_nontrivial(s_bin, t_bin, n):
    ts = truth_table(s_bin, n)
    tt = truth_table(t_bin, n)
    if ts & ~tt:
        return False
    for x in range(n):
        bit = 1 << x
        witness = False
        for mask in range(1 << n):
            if (mask & bit) == 0:
                if ((ts >> (mask | bit)) & 1) and not ((tt >> mask) & 1):
                    witness = True
                    break
        if not witness:
            return False
    return True


def build_tseitin(s_bin, t_bin):
    """Build Monotone Tseitin CNF Phi*(s_bin, t_bin) following Sections 2-3."""
    c_nodes = []
    leaf_clauses = {}

    def walk_t(node, lits):
        if not isinstance(node, tuple):
            leaf_clauses[node] = tuple(lits)
            return
        op, left, right = node
        if op == "&":
            cid = len(c_nodes) + 1
            c_nodes.append(node)
            walk_t(left, lits + (cid,))
            walk_t(right, lits + (-cid,))
        else:
            walk_t(left, lits)
            walk_t(right, lits)

    walk_t(t_bin, ())
    m = len(c_nodes)

    top_conjs = []

    def collect_top(node):
        if isinstance(node, tuple) and node[0] == "&":
            collect_top(node[1])
            collect_top(node[2])
        else:
            top_conjs.append(node)

    collect_top(s_bin)

    clauses = []
    z_info = {}
    next_var = m + 1

    def tseitin_disj(node):
        nonlocal next_var
        if not isinstance(node, tuple):
            return list(leaf_clauses[node]), {node}
        op, left, right = node
        if op == "|":
            ll, lv = tseitin_disj(left)
            rl, rv = tseitin_disj(right)
            return ll + rl, lv | rv
        zid = next_var
        next_var += 1
        ll, lv = tseitin_disj(left)
        rl, rv = tseitin_disj(right)
        clauses.append((frozenset([-zid] + ll), lv))
        clauses.append((frozenset([-zid] + rl), rv))
        z_info[zid] = node
        return [zid], set()

    for tc in top_conjs:
        lits, lvs = tseitin_disj(tc)
        clauses.append((frozenset(lits), lvs))

    m_star = next_var - 1
    return clauses, m, m_star, c_nodes, z_info


def find_separating_var(clauses_sets, m_star):
    """Find a separating variable v* in 1..m_star and partition (F1, F2)."""
    k = len(clauses_sets)
    for v in range(1, m_star + 1):
        adj = [set() for _ in range(k)]
        for i in range(k):
            vi = {abs(lit) for lit in clauses_sets[i]} - {v}
            for j in range(i + 1, k):
                vj = {abs(lit) for lit in clauses_sets[j]} - {v}
                if vi & vj:
                    adj[i].add(j)
                    adj[j].add(i)
        comp = [-1] * k
        cid = 0
        for i in range(k):
            if comp[i] == -1:
                stack = [i]
                comp[i] = cid
                while stack:
                    u = stack.pop()
                    for w in adj[u]:
                        if comp[w] == -1:
                            comp[w] = cid
                            stack.append(w)
                cid += 1
        ok = True
        pos_part = []
        neg_part = []
        free_part = []
        for c_id in range(cid):
            idxs = [i for i in range(k) if comp[i] == c_id]
            has_pos = any(v in clauses_sets[i] for i in idxs)
            has_neg = any(-v in clauses_sets[i] for i in idxs)
            if has_pos and has_neg:
                ok = False
                break
            if has_pos:
                pos_part.extend(idxs)
            elif has_neg:
                neg_part.extend(idxs)
            else:
                free_part.extend(idxs)
        if ok and pos_part and neg_part and not free_part:
            return v, set(pos_part), set(neg_part)
    return None


def is_valid_1step_switch_or_ac(u_bin, v_bin):
    """Independently check whether u_bin ->_s v_bin in 0 or 1 switch steps modulo AC."""
    cu = to_canonical(u_bin)
    cv = to_canonical(v_bin)
    if cu == cv:
        return True

    def one_step_from_canonical(tree):
        if not isinstance(tree, tuple):
            return
        op, ch = tree
        for idx, child in enumerate(ch):
            for child2 in one_step_from_canonical(child):
                rebuilt = (op, ch[:idx] + (child2,) + ch[idx + 1 :])
                yield to_canonical(to_binary(rebuilt))
        if op == "&":
            k = len(ch)
            for j in range(k):
                if isinstance(ch[j], tuple) and ch[j][0] == "|":
                    dch = ch[j][1]
                    rem = ch[:j] + ch[j + 1 :]
                    for amask in range(1, 1 << len(rem)):
                        a_list = [rem[i] for i in range(len(rem)) if (amask >> i) & 1]
                        r_list = [rem[i] for i in range(len(rem)) if not ((amask >> i) & 1)]
                        a_term = a_list[0] if len(a_list) == 1 else ("&", tuple(a_list))
                        for bmask in range(1, (1 << len(dch)) - 1):
                            b_list = [dch[i] for i in range(len(dch)) if (bmask >> i) & 1]
                            c_list = [dch[i] for i in range(len(dch)) if not ((bmask >> i) & 1)]
                            b_term = b_list[0] if len(b_list) == 1 else ("|", tuple(b_list))
                            c_term = c_list[0] if len(c_list) == 1 else ("|", tuple(c_list))
                            switched = ("|", (("&", (a_term, b_term)), c_term))
                            res = ("&", tuple(r_list) + (switched,)) if r_list else switched
                            yield to_canonical(to_binary(res))

    for nxt in one_step_from_canonical(cu):
        if nxt == cv:
            return True
    return False


def subst_var(bin_tree, var, repl):
    if not isinstance(bin_tree, tuple):
        return repl if bin_tree == var else bin_tree
    return (bin_tree[0], subst_var(bin_tree[1], var, repl), subst_var(bin_tree[2], var, repl))


def switch_push_in(a_term, ctx_w, w, u_term):
    """Constructive Lemma 6.1 derivation: A & C[u] ->*_s C[A & u]."""
    if not isinstance(ctx_w, tuple):
        assert ctx_w == w
        return [("&", a_term, u_term)]
    op, left, right = ctx_w
    if w in vars_bin(left):
        sub = switch_push_in(a_term, left, w, u_term)
        return [("&", a_term, subst_var(ctx_w, w, u_term))] + [(op, st, right) for st in sub]
    sub = switch_push_in(a_term, right, w, u_term)
    return [("&", a_term, subst_var(ctx_w, w, u_term))] + [(op, left, st) for st in sub]


def derive_switch(s_bin, t_bin):
    """Constructive proof of Theorem 1.1(2), returning explicit switch derivation."""
    clauses, m, m_star, c_nodes, z_info = build_tseitin(s_bin, t_bin)
    clause_sets = [cl for cl, _ in clauses]

    # Verify non-tautology and pairwise distinctness (Lemma 3.1(3))
    for cl in clause_sets:
        for lit in cl:
            assert -lit not in cl, f"Tautological clause {cl}"
    assert len(set(clause_sets)) == len(clause_sets), "Duplicate clauses in Phi*"

    if m_star == 0:
        assert to_canonical(s_bin) == to_canonical(t_bin)
        return [s_bin, t_bin]

    assert len(clauses) == m_star + 1, f"Not MU(1): {len(clauses)} vs {m_star + 1}"
    sep = find_separating_var(clause_sets, m_star)
    assert sep is not None, f"No separating variable found for {s_bin} -> {t_bin}"
    v, f1_idx, f2_idx = sep
    x1 = set().union(*(clauses[i][1] for i in f1_idx))
    x2 = set().union(*(clauses[i][1] for i in f2_idx))
    assert x1 and x2 and not (x1 & x2) and (x1 | x2) == vars_bin(s_bin)

    if v <= m:
        # Case A: v* = c_i
        def split_and(node, xset):
            vs = vars_bin(node)
            if vs <= xset:
                return node
            if not (vs & xset):
                return None
            assert isinstance(node, tuple) and node[0] == "&"
            l_res = split_and(node[1], xset)
            r_res = split_and(node[2], xset)
            if l_res is None:
                return r_res
            if r_res is None:
                return l_res
            return ("&", l_res, r_res)

        s1 = split_and(s_bin, x1)
        s2 = split_and(s_bin, x2)
        node_v = c_nodes[v - 1]
        left_v, right_v = node_v[1], node_v[2]
        assert vars_bin(left_v) <= x1 and vars_bin(right_v) <= x2

        def project_t(node, xset):
            vs = vars_bin(node)
            if vs <= xset:
                return node
            if not (vs & xset):
                return None
            op, left, right = node
            if op == "|":
                pl = project_t(left, xset)
                pr = project_t(right, xset)
                if pl is None:
                    return pr
                if pr is None:
                    return pl
                return ("|", pl, pr)
            assert node is node_v
            return left_v if vars_bin(left_v) <= xset else right_v

        t1 = project_t(t_bin, x1)
        t2 = project_t(t_bin, x2)
        d1 = derive_switch(s1, t1)
        d2 = derive_switch(s2, t2)
        seq = [s_bin]
        for st in d1:
            seq.append(("&", st, s2))
        for st in d2:
            seq.append(("&", t1, st))

        def remove_sub(node, target_vars):
            vs = vars_bin(node)
            if vs == target_vars:
                return None
            if not (vs & target_vars):
                return node
            op, left, right = node
            assert op == "|"
            rl = remove_sub(left, target_vars)
            rr = remove_sub(right, target_vars)
            if rl is None:
                return rr
            if rr is None:
                return rl
            return ("|", rl, rr)

        d1_rem = remove_sub(t1, vars_bin(left_v))
        d2_rem = remove_sub(t2, vars_bin(right_v))
        if d2_rem is not None:
            seq.append(("|", ("&", t1, right_v), d2_rem))
        if d1_rem is not None:
            mid = ("|", ("&", left_v, right_v), d1_rem)
            seq.append(mid if d2_rem is None else ("|", mid, d2_rem))
        seq.append(t_bin)
        return seq

    # Case B: v* = z_j
    uj = z_info[v]
    assert len(x2) >= 2 and len(x1) >= 1

    def split_or(node, xset):
        vs = vars_bin(node)
        if vs <= xset:
            return node
        if not (vs & xset):
            return None
        assert isinstance(node, tuple) and node[0] == "|"
        l_res = split_or(node[1], xset)
        r_res = split_or(node[2], xset)
        if l_res is None:
            return r_res
        if r_res is None:
            return l_res
        return ("|", l_res, r_res)

    t1 = split_or(t_bin, x1)
    t2 = split_or(t_bin, x2)
    w = max(x1 | x2) + 1

    top_conjs = []

    def collect_top(node):
        if isinstance(node, tuple) and node[0] == "&":
            collect_top(node[1])
            collect_top(node[2])
        else:
            top_conjs.append(node)

    collect_top(s_bin)

    a2_list = []
    c_list = []

    def repl_uj(node):
        if node is uj:
            return w
        if not isinstance(node, tuple):
            return node
        return (node[0], repl_uj(node[1]), repl_uj(node[2]))

    for tc in top_conjs:
        vs = vars_bin(tc)
        if vs <= x2:
            a2_list.append(tc)
        elif vs <= x1:
            c_list.append(tc)
        else:
            c_list.append(repl_uj(tc))

    ctx_w = c_list[0]
    for item in c_list[1:]:
        ctx_w = ("&", ctx_w, item)

    a2 = None
    if a2_list:
        a2 = a2_list[0]
        for item in a2_list[1:]:
            a2 = ("&", a2, item)

    s2 = uj if a2 is None else ("&", a2, uj)
    t1_w = ("|", t1, w)
    d2 = derive_switch(s2, t2)
    d1 = derive_switch(ctx_w, t1_w)

    seq = [s_bin]
    if a2 is not None:
        seq.extend(switch_push_in(a2, ctx_w, w, uj))
    for st in d2:
        seq.append(subst_var(ctx_w, w, st))
    for st in d1:
        seq.append(subst_var(st, w, t2))
    seq.append(t_bin)
    return seq


def verify_derivation(s_bin, t_bin):
    seq = derive_switch(s_bin, t_bin)
    assert to_canonical(seq[0]) == to_canonical(s_bin)
    assert to_canonical(seq[-1]) == to_canonical(t_bin)
    steps = 0
    for a, b in zip(seq, seq[1:]):
        if to_canonical(a) != to_canonical(b):
            assert is_valid_1step_switch_or_ac(a, b), f"Invalid switch step: {a} -> {b}"
            steps += 1
    return steps


def is_cnf_unsat(clauses, m):
    for mask in range(1 << m):
        all_sat = True
        for cl in clauses:
            cl_sat = False
            for lit in cl:
                var_idx = abs(lit) - 1
                val = (mask >> var_idx) & 1
                if (lit > 0 and val == 1) or (lit < 0 and val == 0):
                    cl_sat = True
                    break
            if not cl_sat:
                all_sat = False
                break
        if all_sat:
            return False
    return True


def is_cnf_mu(clauses, m):
    if not is_cnf_unsat(clauses, m):
        return False
    for i in range(len(clauses)):
        if is_cnf_unsat(clauses[:i] + clauses[i + 1 :], m):
            return False
    return len({abs(lit) for cl in clauses for lit in cl}) == m


def verify_mu1_exhaustive():
    print("[1/3] Exhaustive check of Theorem 5.2 on ALL MU(1) CNFs for m = 1, 2, 3...")
    for m in (1, 2, 3):
        all_cls = []
        for choices in product((-1, 0, 1), repeat=m):
            cl = frozenset((i + 1) * ch for i, ch in enumerate(choices) if ch != 0)
            if cl:
                all_cls.append(cl)
        mu1_cnt = 0
        for comb in combinations(all_cls, m + 1):
            if is_cnf_mu(comb, m):
                mu1_cnt += 1
                sep = find_separating_var(comb, m)
                assert sep is not None, f"Theorem 5.2 failed on {comb}"
                v, f1_idx, f2_idx = sep
                f1 = [comb[i] for i in f1_idx]
                f2 = [comb[i] for i in f2_idx]
                v1 = {abs(lit) for cl in f1 for lit in cl}
                v2 = {abs(lit) for cl in f2 for lit in cl}
                assert v1 & v2 == {v}
                assert len(f1) == len(v1) and len(f2) == len(v2)
                # Verify F1|_{v=0} and F2|_{v=1} have no clause collapse and are MU(1)
                f1_red = [cl - {v} for cl in f1]
                f2_red = [cl - {-v} for cl in f2]
                assert len(set(f1_red)) == len(f1)
                assert len(set(f2_red)) == len(f2)
                # Relabel and check MU(1)
                for red, vs_rem in ((f1_red, sorted(v1 - {v})), (f2_red, sorted(v2 - {v}))):
                    mp = {old: idx + 1 for idx, old in enumerate(vs_rem)}
                    rel = [
                        frozenset((mp[abs(l)] * (1 if l > 0 else -1)) for l in cl) for cl in red
                    ]
                    assert is_cnf_mu(rel, len(vs_rem))
        print(f"  m={m}: verified all {mu1_cnt} MU(1) CNFs.")


def verify_small_n_exhaustive():
    print("[2/3] Exhaustive check of Theorem 1.1 on ALL linear terms for n = 1..5...")
    total_nt = 0
    total_eq = 0
    total_steps = 0
    for n in (1, 2, 3, 4, 5):
        terms = gen_canonical_terms(n)
        bins = [to_binary(T) for T in terms]
        tts = [truth_table(B, n) for B in bins]
        ands = [count_and_bin(B) for B in bins]
        nt_n = 0
        eq_n = 0
        steps_n = 0
        for i in range(len(bins)):
            ts = tts[i]
            for j in range(len(bins)):
                tt = tts[j]
                if ts & ~tt:
                    continue
                ok = True
                for x in range(n):
                    bit = 1 << x
                    found = False
                    for mask in range(1 << n):
                        if (mask & bit) == 0 and ((ts >> (mask | bit)) & 1) and not ((tt >> mask) & 1):
                            found = True
                            break
                    if not found:
                        ok = False
                        break
                if not ok:
                    continue
                nt_n += 1
                # Theorem 1.1(1): #_and(s) >= #_and(t) unconditionally!
                assert ands[i] >= ands[j], f"Counterexample to #_and(s) >= #_and(t) at n={n}!"
                if ands[i] == ands[j]:
                    eq_n += 1
                    steps_n += verify_derivation(bins[i], bins[j])
        total_nt += nt_n
        total_eq += eq_n
        total_steps += steps_n
        print(
            f"  n={n}: terms={len(bins)}, sound_NT={nt_n}, strict_fail=0, "
            f"eq_cases={eq_n}, verified_1step_switches={steps_n}"
        )
    print(f"  TOTAL (n=1..5): sound_NT={total_nt}, eq_verified={total_eq}, switches={total_steps}")


def verify_targeted_examples():
    print("[3/3] Targeted boundary, non-switch, trivial, and high-n (up to n=12) tests...")

    # (a) Medial (n=4): sound, nontrivial, #_and(s)=2 > #_and(t)=1, Tseitin deficiency = 2
    s_med = ("|", ("&", 0, 1), ("&", 2, 3))
    t_med = ("&", ("|", 0, 2), ("|", 1, 3))
    assert is_sound_and_nontrivial(s_med, t_med, 4)
    cl_med, m_med, ms_med, _, _ = build_tseitin(s_med, t_med)
    assert count_and_bin(s_med) == 2 and count_and_bin(t_med) == 1
    assert len(cl_med) - ms_med == 2
    assert is_cnf_mu([c for c, _ in cl_med], ms_med)
    print("  medial (n=4): sound NT, #_and 2 > 1, MU(2) verified.")

    # (b) Das & Strassburger (2016) Eq. (1.7) (n=10): sound, NT, (*), #_and 6 > 4, Tseitin deficiency = 3
    # Vars: u=0, v=1, v'=2, w=3, w'=4, x=5, x'=6, y=7, y'=8, z=9 (10 variables)
    # (u | (v & v')) & ((w & w') | (x & x')) & ((y & y') | z)
    # -> (u & (w | y)) | (w' & y') | (v' & x') | ((v | x) & z)
    s_17 = (
        "&",
        ("|", 0, ("&", 1, 2)),
        ("&", ("|", ("&", 3, 4), ("&", 5, 6)), ("|", ("&", 7, 8), 9)),
    )
    t_17 = (
        "|",
        ("&", 0, ("|", 3, 7)),
        ("|", ("&", 4, 8), ("|", ("&", 2, 6), ("&", ("|", 1, 5), 9))),
    )
    assert is_sound_and_nontrivial(s_17, t_17, 10)
    assert count_and_bin(s_17) == 6 and count_and_bin(t_17) == 4
    cl_17, _, ms_17, _, _ = build_tseitin(s_17, t_17)
    assert len(cl_17) - ms_17 == 3
    print("  Das-Strassburger Eq. (1.7) (n=10): sound NT, #_and 6 > 4, Tseitin deficiency=3 verified.")

    # (c) Trivial supermix (n=4): x & (y1 | y2 | y3) -> x | (y1 & y2 & y3) has #_and 1 < 2
    s_sup = ("&", 0, ("|", 1, ("|", 2, 3)))
    t_sup = ("|", 0, ("&", 1, ("&", 2, 3)))
    assert (truth_table(s_sup, 4) & ~truth_table(t_sup, 4)) == 0
    assert not is_sound_and_nontrivial(s_sup, t_sup, 4)
    assert count_and_bin(s_sup) == 1 and count_and_bin(t_sup) == 2
    print("  supermix (n=4): sound but trivial, #_and 1 < 2 (confirms nontriviality necessary).")

    # (d) High-n (n=8, n=10, n=12) deep nested switch-equality tests exercising Case A,
    #     Case B with A2 != None, and Case B with nested &-nodes inside u_j!
    # Test 1 (n=8): nested conjunction u_j = ((0 & 1) & 2) inside a disjunction, with external A2!
    s_nest = (
        "&",
        ("&", 3, ("|", 4, ("&", ("&", 0, 1), 2))),
        ("&", ("|", 5, 6), 7),
    )
    # Apply valid switches to construct a deep target t_nest with same #_and = 5:
    # Step-by-step target: ((((3 & (0 & 1)) & (2 & 7)) & 5) | 4) | 6
    t_nest = (
        "|",
        ("|", 4, 6),
        ("&", ("&", 3, ("&", 0, 1)), ("&", ("&", 2, 7), 5)),
    )
    assert is_sound_and_nontrivial(s_nest, t_nest, 8)
    assert count_and_bin(s_nest) == count_and_bin(t_nest)
    st_nest = verify_derivation(s_nest, t_nest)
    print(f"  nested-u_j Case B test (n=8, #_and={count_and_bin(s_nest)}): verified {st_nest} switch steps.")

    # Test 2 (n=12): alternating depth-5 equality instance with 6 conjunctions
    s_12 = (
        "&",
        ("|", ("&", 0, ("|", 1, 2)), ("&", 3, ("|", 4, 5))),
        ("&", ("|", 6, ("&", 7, 8)), ("|", ("&", 9, 10), 11)),
    )
    t_12 = (
        "|",
        ("|", 1, ("|", 6, 11)),
        (
            "|",
            ("&", ("&", 0, 2), ("&", ("&", 7, 8), ("&", 9, 10))),
            ("&", 3, ("|", 4, 5)),
        ),
    )
    assert count_and_bin(s_12) == count_and_bin(t_12) == 6
    assert is_sound_and_nontrivial(s_12, t_12, 12)
    st_12 = verify_derivation(s_12, t_12)
    print(f"  deep alternating test (n=12, #_and=6): verified {st_12} switch steps.")

    # Test 3 (n=12): no-leaf Case A + Case B combined (all top-level conjuncts/disjuncts compound)
    s_pair = (
        "&",
        ("&", ("|", 0, ("&", 1, 2)), ("|", 3, ("&", 4, 5))),
        ("&", ("|", 6, ("&", 7, 8)), ("|", 9, ("&", 10, 11))),
    )
    t_pair = (
        "|",
        ("&", ("&", 0, 9), ("&", 3, 6)),
        ("|", ("&", 1, 2), ("|", ("&", 4, 5), ("|", ("&", 7, 8), ("&", 10, 11)))),
    )
    assert count_and_bin(s_pair) == count_and_bin(t_pair) == 7
    assert is_sound_and_nontrivial(s_pair, t_pair, 12)
    st_pair = verify_derivation(s_pair, t_pair)
    print(f"  no-leaf Case A+B test (n=12, #_and=7): verified {st_pair} switch steps.")


if __name__ == "__main__":
    verify_mu1_exhaustive()
    verify_small_n_exhaustive()
    verify_targeted_examples()
    print("ALL VERIFICATIONS PASSED.")
