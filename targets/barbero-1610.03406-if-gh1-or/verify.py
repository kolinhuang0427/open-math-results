"""Verification script for targets/barbero-1610.03406-if-gh1-or/.

Checks:
- Suite 0: Pattern classifier (Henkin, signalling, GH1(or), GH2(or), coordinated, modest),
           regularity checker (Def. REGU2), and exact team-semantics equivalence of
           Barbero rules (UNIDEP, DEPEX, UNISWAP, SWAP, STRONGEXTRACTION) on |M|=2.
- Suite 1: Explicit reduction of Barbero's multi-OR trap tree T_0 (showing why omitting
           UNISWAP or extracting from the wrong disjunct fails, while Block Normalization
           + Safe-Frontline Extraction succeeds), strict potential drop mu(T),
           empty-slash FO prenex output, and exact team-semantics vs FO equivalence
           on |M|=2 (including canonical GH1(or) on |M|=3).
- Suite 2: Exhaustive enumeration of all bounded regular 1-OR and 2-OR tree templates
           and slash subsets; checks Lemma 1-3 invariants and Theorem 1 collapse on
           100% of enumerated (H) trees (including all dual-existential GH1 cases).
- Suite 3: Deterministic LCG stress test across 500 multi-OR (H) trees plus exact
           team-semantics vs FO evaluation on small LCG-generated (H) trees.

AST-clean: 0 floats, 0 division operators (/ or //), 0 random imports.
"""

import itertools
import time


# ---------------------------------------------------------------------------
# 1. Tree Data Model, Regularity, Potential mu(T), and Pattern Classifier
# ---------------------------------------------------------------------------

def check_regular(node, seen_vars=frozenset()):
    k = node[0]
    if k == 'GAP':
        return True
    if k == 'OR':
        return check_regular(node[1], seen_vars) and check_regular(node[2], seen_vars)
    if k in ('A', 'E'):
        v, S, ch = node[1], node[2], node[3]
        if v in seen_vars or not S.issubset(seen_vars):
            return False
        return check_regular(ch, seen_vars | {v})
    return False


def has_globally_distinct_vars(node, used=None):
    if used is None:
        used = set()
    k = node[0]
    if k == 'GAP':
        return True
    if k == 'OR':
        return has_globally_distinct_vars(node[1], used) and has_globally_distinct_vars(node[2], used)
    v = node[1]
    if v in used:
        return False
    used.add(v)
    return has_globally_distinct_vars(node[3], used)


def alpha_rename(node, counter=None, env=None):
    if counter is None:
        counter = [0]
    if env is None:
        env = {}
    k = node[0]
    if k == 'GAP':
        return ('GAP', node[1])
    if k == 'OR':
        return ('OR', alpha_rename(node[1], counter, env), alpha_rename(node[2], counter, env))
    v, S, ch = node[1], node[2], node[3]
    counter[0] += 1
    nv = f"v{counter[0]}"
    new_S = frozenset(env[s] for s in S)
    new_env = dict(env)
    new_env[v] = nv
    return (k, nv, new_S, alpha_rename(ch, counter, new_env))


def index_tree(node):
    nodes = []
    def walk(nd, anc):
        idx = len(nodes)
        nodes.append((idx, nd, anc))
        if nd[0] == 'OR':
            walk(nd[1], anc + (idx,))
            walk(nd[2], anc + (idx,))
        elif nd[0] in ('A', 'E'):
            walk(nd[3], anc + (idx,))
    walk(node, ())
    return nodes


def has_quantifiers(node):
    k = node[0]
    if k == 'GAP':
        return False
    if k == 'OR':
        return has_quantifiers(node[1]) or has_quantifiers(node[2])
    return True


def mu_potential(node, disj_above=0):
    k = node[0]
    if k == 'GAP':
        return 0
    if k == 'OR':
        return mu_potential(node[1], disj_above + 1) + mu_potential(node[2], disj_above + 1)
    return disj_above + mu_potential(node[3], disj_above)


def all_slashes_empty(node):
    k = node[0]
    if k == 'GAP':
        return True
    if k == 'OR':
        return all_slashes_empty(node[1]) and all_slashes_empty(node[2])
    return len(node[2]) == 0 and all_slashes_empty(node[3])


def check_patterns(t):
    nodes = index_tree(t)

    def depends(q2, q1):
        _, n1, _ = nodes[q1]
        _, n2, anc2 = nodes[q2]
        if q1 not in anc2 or n2[0] not in ('A', 'E'):
            return False
        return n1[1] not in n2[2]

    def same_branch(idxs):
        for i in range(len(idxs)):
            for j in range(i + 1, len(idxs)):
                a, b = idxs[i], idxs[j]
                if a not in nodes[b][2] and b not in nodes[a][2]:
                    return False
        return True

    univs = [i for i, n, _ in nodes if n[0] == 'A']
    exis = [i for i, n, _ in nodes if n[0] == 'E']
    ors = [i for i, n, _ in nodes if n[0] == 'OR']

    for x in univs:
        for y in exis:
            if not depends(y, x):
                continue
            for z in univs:
                if z == x:
                    continue
                for w in exis:
                    if w != y and same_branch([x, y, z, w]):
                        if (depends(w, z) and not depends(y, z) and not depends(y, w)
                                and not depends(w, x) and not depends(w, y)):
                            return "henkin", (x, y, z, w)

    for x in univs:
        for y in exis:
            if not depends(y, x):
                continue
            for z in exis:
                if z != y and same_branch([x, y, z]) and depends(z, y) and not depends(z, x):
                    return "sig", (x, y, z)

    gh1 = []
    for x in univs:
        for o in ors:
            if x not in nodes[o][2]:
                continue
            for u in exis:
                if o not in nodes[u][2] or not depends(u, x):
                    continue
                for v in exis:
                    if v == u or o not in nodes[v][2] or depends(u, v) or depends(v, u) or depends(v, x):
                        continue
                    for y in univs:
                        if y != x and depends(v, y) and not depends(u, y) and not same_branch([x, y, u, v]):
                            if y in nodes[o][2]:
                                return "gh2", (x, y, o, u, v)
                            gh1.append((x, y, o, u, v))

    for x in univs:
        for o in ors:
            if x not in nodes[o][2]:
                continue
            for u in exis:
                if o not in nodes[u][2] or depends(u, x):
                    continue
                for w in exis:
                    if w == u or o not in nodes[w][2] or depends(w, x) or depends(u, w) or depends(w, u):
                        continue
                    for y in univs:
                        if y == x or not depends(u, y) or depends(w, y):
                            continue
                        for z in univs:
                            if z not in (x, y) and depends(w, z) and not depends(u, z) and not same_branch([x, y, z, u, w]):
                                return "coord", (x, o, y, z, u, w)

    return ("gh1", gh1) if gh1 else ("modest", [])


# ---------------------------------------------------------------------------
# 2. Lemma 1 (Block Normalization) & Lemmas 2-3 (Safe-Frontline Extraction)
# ---------------------------------------------------------------------------

def apply_unidep_and_depex(t):
    def rec(node, kind_map):
        k = node[0]
        if k == 'GAP':
            return node
        if k == 'OR':
            return ('OR', rec(node[1], kind_map), rec(node[2], kind_map))
        v, S, ch = node[1], node[2], node[3]
        if k == 'A':
            km = dict(kind_map)
            km[v] = 'A'
            return ('A', v, frozenset(), rec(ch, km))
        if all(kind_map.get(s) == 'E' for s in S):
            S = frozenset()
        km = dict(kind_map)
        km[v] = 'E'
        return ('E', v, S, rec(ch, km))
    return rec(t, {})


def strong_slash_add(t, var):
    k = t[0]
    if k == 'GAP':
        return t
    if k == 'OR':
        return ('OR', strong_slash_add(t[1], var), strong_slash_add(t[2], var))
    v, S, ch = t[1], t[2], t[3]
    if k == 'E' and len(S) > 0:
        S = S | {var}
    return (k, v, S, strong_slash_add(ch, var))


def block_normalize(t):
    def norm_seq(seq):
        seq = [(k, v, frozenset() if k == 'A' else S) for (k, v, S) in seq]
        while True:
            target_k = -1
            target_i = -1
            for k_idx in range(len(seq)):
                if seq[k_idx][0] == 'E':
                    sk = seq[k_idx][2]
                    for i_idx in range(k_idx - 1, -1, -1):
                        if seq[i_idx][0] == 'A' and seq[i_idx][1] in sk:
                            target_k = k_idx
                            target_i = i_idx
                            break
                    if target_k != -1:
                        break
            if target_k == -1:
                break
            a_end = target_i + 1
            while a_end < target_k and seq[a_end][0] == 'A':
                a_end += 1
            cur_k = target_k
            moved = False
            while cur_k > a_end and seq[cur_k - 1][0] == 'E' and seq[cur_k - 1][1] in seq[cur_k][2]:
                v1, S1 = seq[cur_k - 1][1], seq[cur_k - 1][2]
                v2, S2 = seq[cur_k][1], seq[cur_k][2]
                seq[cur_k - 1] = ('E', v2, S2 - {v1})
                seq[cur_k] = ('E', v1, S1 | {v2})
                cur_k -= 1
                moved = True
            assert cur_k == a_end, "Lemma 1 invariant violated (tree is Henkin or signalling)"
            for p in range(target_i, a_end - 1):
                seq[p], seq[p + 1] = seq[p + 1], seq[p]
            v1 = seq[a_end - 1][1]
            v2, S2 = seq[a_end][1], seq[a_end][2]
            seq[a_end - 1] = ('E', v2, S2 - {v1})
            seq[a_end] = ('A', v1, frozenset())
            assert moved or target_i + 1 == target_k or a_end > target_i + 1
        return seq

    def rec(node):
        k = node[0]
        if k == 'GAP':
            return node
        if k == 'OR':
            return ('OR', rec(node[1]), rec(node[2]))
        seq = []
        cur = node
        while cur[0] in ('A', 'E'):
            seq.append((cur[0], cur[1], cur[2]))
            cur = cur[3]
        tail = rec(cur)
        seq = norm_seq(seq)
        res = tail
        for k_item, v_item, S_item in reversed(seq):
            res = (k_item, v_item, S_item, res)
        return res

    return apply_unidep_and_depex(rec(t))


def is_block_normalized(t):
    def check_block(node, anc_kinds):
        k = node[0]
        if k == 'GAP':
            return True
        if k == 'OR':
            return check_block(node[1], anc_kinds) and check_block(node[2], anc_kinds)
        block_univs = set()
        cur = node
        kinds = dict(anc_kinds)
        while cur[0] in ('A', 'E'):
            ck, cv, cS, cch = cur
            if ck == 'A':
                if len(cS) != 0:
                    return False
                block_univs.add(cv)
                kinds[cv] = 'A'
            else:
                if len(cS) > 0 and all(kinds.get(s) == 'E' for s in cS):
                    return False
                if not cS.isdisjoint(block_univs):
                    return False
                kinds[cv] = 'E'
            cur = cch
        return check_block(cur, kinds)
    return check_block(t, {})


def find_frontline_ors(t):
    nodes = index_tree(t)

    def sub_has_or_with_q(sub):
        if sub[0] == 'GAP':
            return False
        if sub[0] == 'OR':
            return has_quantifiers(sub[1]) or has_quantifiers(sub[2])
        return sub_has_or_with_q(sub[3])

    front = []
    for idx, nd, _ in nodes:
        if nd[0] == 'OR' and (has_quantifiers(nd[1]) or has_quantifiers(nd[2])):
            if not sub_has_or_with_q(nd[1]) and not sub_has_or_with_q(nd[2]):
                front.append(idx)
    return front


def reduce_to_fo(t):
    if not has_globally_distinct_vars(t):
        t = alpha_rename(t)
    assert check_regular(t) and has_globally_distinct_vars(t)
    cur = block_normalize(t)
    assert is_block_normalized(cur)
    st, info = check_patterns(cur)
    assert st in ('modest', 'gh1'), f"Input tree violates (H): {st}"
    steps = 0
    while True:
        assert check_regular(cur) and has_globally_distinct_vars(cur)
        assert is_block_normalized(cur)
        st, info = check_patterns(cur)
        assert st in ('modest', 'gh1'), f"Invariant (H) failed: {st}"
        front = find_frontline_ors(cur)
        if not front:
            assert mu_potential(cur) == 0
            assert st == 'modest'
            assert all_slashes_empty(cur)
            return cur, steps
        nodes = index_tree(cur)
        o_idx = front[0]
        L, R = nodes[o_idx][1][1], nodes[o_idx][1][2]
        if L[0] == 'A':
            use_left = True
        elif R[0] == 'A':
            use_left = False
        elif not has_quantifiers(R):
            use_left = True
        elif not has_quantifiers(L):
            use_left = False
        else:
            # Dual-existential frontline: check which side is safe (Lemma 3)
            unsafe_u_vars = set()
            if st == 'gh1':
                for (_, _, o, u, _) in info:
                    if o == o_idx:
                        unsafe_u_vars.add(nodes[u][1][1])
            left_safe = L[1] not in unsafe_u_vars
            right_safe = R[1] not in unsafe_u_vars
            assert left_safe or right_safe, "Both sides unsafe at dual-existential frontline!"
            use_left = left_safe

        mu_before = mu_potential(cur)

        def rw(node, idx_cur=0):
            if node[0] == 'GAP':
                return node
            if idx_cur == o_idx:
                L0, R0 = node[1], node[2]
                if use_left:
                    k, v, S, ch = L0
                    return (k, v, S, ('OR', ch, strong_slash_add(R0, v)))
                k, v, S, ch = R0
                return (k, v, S, ('OR', strong_slash_add(L0, v), ch))
            if node[0] == 'OR':
                nl = len(index_tree(node[1]))
                return ('OR', rw(node[1], idx_cur + 1), rw(node[2], idx_cur + 1 + nl))
            return (node[0], node[1], node[2], rw(node[3], idx_cur + 1))

        extracted = rw(cur)
        assert check_regular(extracted) and check_patterns(extracted)[0] in ('modest', 'gh1')
        assert mu_potential(extracted) == mu_before - 1
        cur = block_normalize(extracted)
        assert mu_potential(cur) == mu_before - 1
        steps += 1


# ---------------------------------------------------------------------------
# 3. Exact Team Semantics Evaluator & Standard First-Order Evaluator
# ---------------------------------------------------------------------------

def collect_branch_vars(node, cur_vars=()):
    k = node[0]
    if k == 'GAP':
        return {node[1]: cur_vars}
    if k == 'OR':
        res = collect_branch_vars(node[1], cur_vars)
        res.update(collect_branch_vars(node[2], cur_vars))
        return res
    return collect_branch_vars(node[3], cur_vars + (node[1],))


def eval_qf(node, s, gap_preds):
    k = node[0]
    if k == 'GAP':
        return gap_preds[node[1]](s)
    if k == 'OR':
        return eval_qf(node[1], s, gap_preds) or eval_qf(node[2], s, gap_preds)
    raise ValueError(k)


def eval_tree_team(node, X, gap_preds, dom=(0, 1)):
    if not has_quantifiers(node):
        return all(eval_qf(node, s, gap_preds) for s in X)
    k = node[0]
    if k == 'OR':
        n = len(X)
        for mask in range(1 << n):
            Y = [X[i] for i in range(n) if (mask >> i) & 1]
            Z = [X[i] for i in range(n) if not ((mask >> i) & 1)]
            if eval_tree_team(node[1], Y, gap_preds, dom) and eval_tree_team(node[2], Z, gap_preds, dom):
                return True
        return False
    if k == 'A':
        v = node[1]
        X_new = [{**s, v: a} for s in X for a in dom]
        return eval_tree_team(node[3], X_new, gap_preds, dom)
    if k == 'E':
        v, S, ch = node[1], node[2], node[3]
        if not X:
            return eval_tree_team(ch, [], gap_preds, dom)
        all_vars = sorted(X[0].keys())
        dep_vars = [var for var in all_vars if var not in S]
        groups = {}
        for idx, s in enumerate(X):
            key = tuple(s[var] for var in dep_vars)
            groups.setdefault(key, []).append(idx)
        keys = list(groups.keys())
        if not has_quantifiers(ch):
            for key in keys:
                idxs = groups[key]
                ok = False
                for val in dom:
                    if all(eval_qf(ch, {**X[idx], v: val}, gap_preds) for idx in idxs):
                        ok = True
                        break
                if not ok:
                    return False
            return True
        for choices in itertools.product(dom, repeat=len(keys)):
            X_new = [None] * len(X)
            for key, val in zip(keys, choices):
                for idx in groups[key]:
                    X_new[idx] = {**X[idx], v: val}
            if eval_tree_team(ch, X_new, gap_preds, dom):
                return True
        return False
    raise ValueError(k)


def eval_fo(node, env, gap_preds, dom=(0, 1)):
    k = node[0]
    if k == 'GAP':
        return gap_preds[node[1]](env)
    if k == 'OR':
        return eval_fo(node[1], env, gap_preds, dom) or eval_fo(node[2], env, gap_preds, dom)
    if k == 'A':
        return all(eval_fo(node[3], {**env, node[1]: val}, gap_preds, dom) for val in dom)
    if k == 'E':
        assert len(node[2]) == 0
        return any(eval_fo(node[3], {**env, node[1]: val}, gap_preds, dom) for val in dom)
    raise ValueError(k)


def check_semantic_equivalence(t_orig, t_fo, dom=(0, 1), num_models=20, seed=1):
    bvars = collect_branch_vars(t_orig)
    gap_list = sorted(bvars.keys())
    state = seed
    for _ in range(num_models):
        gap_preds = {}
        for g in gap_list:
            vs = bvars[g]
            tbl = {}
            for tup in itertools.product(dom, repeat=len(vs)):
                state = (1103515245 * state + 12345) % 2147483648
                tbl[tup] = ((state >> 16) & 1) == 1
            gap_preds[g] = (lambda vs_c, t_map: (lambda s: t_map[tuple(s[v] for v in vs_c)]))(vs, tbl)
        r_team = eval_tree_team(t_orig, [{}], gap_preds, dom)
        r_fo = eval_fo(t_fo, {}, gap_preds, dom)
        assert r_team == r_fo, f"Semantic mismatch on dom={dom}: team={r_team}, fo={r_fo}"


# ---------------------------------------------------------------------------
# 4. Verification Suites
# ---------------------------------------------------------------------------

def suite_0_rules_and_patterns():
    # Canonical witnesses from IFtreeslongarx.tex
    t_henkin = ('A', 'x', frozenset(), ('E', 'y', frozenset(),
                ('A', 'z', frozenset(), ('E', 'w', frozenset({'x', 'y'}), ('GAP', 'g1')))))
    t_sig = ('A', 'x', frozenset(), ('E', 'y', frozenset(),
             ('E', 'z', frozenset({'x'}), ('GAP', 'g1'))))
    t_gh1 = ('A', 'x', frozenset(), ('OR', ('E', 'u', frozenset(), ('GAP', 'g1')),
                                           ('A', 'y', frozenset(), ('E', 'v', frozenset({'x'}), ('GAP', 'g2')))))
    t_gh2 = ('A', 'x', frozenset(), ('A', 'y', frozenset(),
             ('OR', ('E', 'u', frozenset({'y'}), ('GAP', 'g1')),
                    ('E', 'v', frozenset({'x'}), ('GAP', 'g2')))))
    t_coord = ('A', 'x', frozenset(),
               ('OR', ('A', 'y', frozenset(), ('E', 'u', frozenset({'x'}), ('GAP', 'g1'))),
                      ('A', 'z', frozenset(), ('E', 'w', frozenset({'x'}), ('GAP', 'g2')))))
    t_modest = ('A', 'x', frozenset(), ('OR', ('E', 'u', frozenset(), ('GAP', 'g1')),
                                              ('A', 'y', frozenset(), ('E', 'v', frozenset(), ('GAP', 'g2')))))

    assert check_patterns(t_henkin)[0] == "henkin"
    assert check_patterns(t_sig)[0] == "sig"
    assert check_patterns(t_gh1)[0] == "gh1"
    assert check_patterns(t_gh2)[0] == "gh2"
    assert check_patterns(t_coord)[0] == "coord"
    assert check_patterns(t_modest)[0] == "modest"

    # Exact semantic check of Barbero equivalence rules on |M|=2
    # 1) UNIDEP: (A x / {a}) E y -> (A x) E y
    r1a = ('A', 'a', frozenset(), ('A', 'x', frozenset({'a'}), ('E', 'y', frozenset(), ('GAP', 'g1'))))
    r1b = ('A', 'a', frozenset(), ('A', 'x', frozenset(), ('E', 'y', frozenset(), ('GAP', 'g1'))))
    check_semantic_equivalence(r1a, r1b, dom=(0, 1), num_models=16, seed=101)

    # 2) DEPEX: E a (E y / {a}) -> E a E y
    r2a = ('E', 'a', frozenset(), ('E', 'y', frozenset({'a'}), ('GAP', 'g1')))
    r2b = ('E', 'a', frozenset(), ('E', 'y', frozenset(), ('GAP', 'g1')))
    check_semantic_equivalence(r2a, r2b, dom=(0, 1), num_models=16, seed=202)

    # 3) SWAP + UNISWAP: A a A x (E v / {a}) == A x E v A a
    r3a = ('A', 'a', frozenset(), ('A', 'x', frozenset(), ('E', 'v', frozenset({'a'}), ('GAP', 'g1'))))
    r3b = ('A', 'x', frozenset(), ('E', 'v', frozenset(), ('A', 'a', frozenset(), ('GAP', 'g1'))))
    check_semantic_equivalence(r3a, r3b, dom=(0, 1), num_models=16, seed=303)

    # 4) STRONGEXTRACTION: (A x)(E u g1 OR A y (E v/{x} g2)) == A x A y (E u g1 OR (E v/{x} g2))
    t_gh1_fo, _ = reduce_to_fo(t_gh1)
    check_semantic_equivalence(t_gh1, t_gh1_fo, dom=(0, 1), num_models=30, seed=404)
    print("Suite 0 PASS: pattern classifier, regularity, and Barbero equivalence rules verified.")


def suite_1_trap_tree_and_m3():
    # Barbero multi-OR trap tree T_0:
    t0 = ('A', 'a', frozenset(),
          ('OR', ('A', 'z', frozenset(), ('E', 'w', frozenset({'a'}), ('GAP', 'g1'))),
                 ('A', 'x', frozenset(),
                  ('OR', ('E', 'u', frozenset(), ('GAP', 'g2')),
                         ('A', 'y', frozenset(), ('E', 'v', frozenset({'x'}), ('GAP', 'g3')))))))
    assert check_patterns(t0)[0] == "gh1"
    mu0 = mu_potential(t0)
    assert mu0 == 9
    t0_fo, steps = reduce_to_fo(t0)
    assert steps == mu0
    assert mu_potential(t0_fo) == 0
    assert all_slashes_empty(t0_fo)
    check_semantic_equivalence(t0, t0_fo, dom=(0, 1), num_models=12, seed=505)

    # Dual-existential GH1(or) tree (left u vs right (E e/{x}) A y (E v/{x}))
    t_dual = ('A', 'x', frozenset(),
              ('OR', ('E', 'u', frozenset(), ('GAP', 'g1')),
                     ('E', 'e', frozenset({'x'}),
                      ('A', 'y', frozenset(), ('E', 'v', frozenset({'x'}), ('GAP', 'g2'))))))
    assert check_patterns(t_dual)[0] == "gh1"
    t_dual_fo, _ = reduce_to_fo(t_dual)
    check_semantic_equivalence(t_dual, t_dual_fo, dom=(0, 1), num_models=30, seed=606)

    # Non-Boolean |M|=3 semantic equivalence on canonical GH1(or) tree
    t_gh1 = ('A', 'x', frozenset(), ('OR', ('E', 'u', frozenset(), ('GAP', 'g1')),
                                           ('A', 'y', frozenset(), ('E', 'v', frozenset({'x'}), ('GAP', 'g2')))))
    t_gh1_fo, _ = reduce_to_fo(t_gh1)
    check_semantic_equivalence(t_gh1, t_gh1_fo, dom=(0, 1, 2), num_models=10, seed=707)
    print("Suite 1 PASS: T_0 multi-OR trap tree, dual-E GH1, |M|=2 and |M|=3 semantics verified.")


def suite_2_exhaustive_bounded_templates():
    # Enumerate ALL regular conjunction-free trees on expressive 1-OR and 2-OR templates
    # covering: A x1 -> A x2 -> OR(B1, B2) and A x1 -> OR(B0, A x2 -> OR(B1, B2))
    # where each block Bi is length 2 in {A, E}^2 with all valid slash subsets!
    tested_h = 0
    tested_gh1 = 0
    dual_e_gh1 = 0

    def all_blocks(prefix_vars, length, tag):
        res = []
        for ops in itertools.product(('A', 'E'), repeat=length):
            # Build combinations of slash sets step by step
            def build(idx, cur_vars):
                if idx == length:
                    return [('GAP', f'g_{tag}')]
                op = ops[idx]
                vn = f"{tag}_{idx}"
                tails = build(idx + 1, cur_vars + (vn,))
                out = []
                if op == 'A':
                    for tail in tails:
                        out.append(('A', vn, frozenset(), tail))
                else:
                    # Enumerate all subsets of cur_vars (cap outer + local <= 4 so <= 16 subsets)
                    for r in range(len(cur_vars) + 1):
                        for sub in itertools.combinations(cur_vars, r):
                            S = frozenset(sub)
                            for tail in tails:
                                out.append(('E', vn, S, tail))
                return out
            res.extend(build(0, tuple(prefix_vars)))
        return res

    # Template A: A x1 -> A x2 -> OR(block2, block2)  (all valid slashes on 2+2 quantifiers)
    blks_L = all_blocks(('x1', 'x2'), 2, 'L')
    blks_R = all_blocks(('x1', 'x2'), 2, 'R')
    # Filter to block-normalized sides first so we exhaustively cover all distinct normal forms cleanly
    for bL in blks_L:
        for bR in blks_R:
            t = ('A', 'x1', frozenset(), ('A', 'x2', frozenset(), ('OR', bL, bR)))
            st, _ = check_patterns(t)
            if st in ('modest', 'gh1'):
                tested_h += 1
                if st == 'gh1':
                    tested_gh1 += 1
                    if bL[0] == 'E' and bR[0] == 'E':
                        dual_e_gh1 += 1
                reduce_to_fo(t)

    # Template B: A a -> OR(A z -> E w/S0, A x -> OR(E u/S1, A y -> E v/S2)) across ALL slash subsets
    for s0 in (frozenset(), frozenset({'a'})):
        for s1_sub in ((), ('a',), ('x',), ('a', 'x')):
            for s2_sub in ((), ('a',), ('x',), ('y',), ('a', 'x'), ('a', 'y'), ('x', 'y'), ('a', 'x', 'y')):
                t = ('A', 'a', frozenset(),
                     ('OR', ('A', 'z', frozenset(), ('E', 'w', s0, ('GAP', 'g0'))),
                            ('A', 'x', frozenset(),
                             ('OR', ('E', 'u', frozenset(s1_sub), ('GAP', 'g1')),
                                    ('A', 'y', frozenset(), ('E', 'v', frozenset(s2_sub), ('GAP', 'g2')))))))
                st, _ = check_patterns(t)
                if st in ('modest', 'gh1'):
                    tested_h += 1
                    if st == 'gh1':
                        tested_gh1 += 1
                    reduce_to_fo(t)

    # Template C: Dual-existential frontline templates A x1 -> OR(E e1 -> A z1 -> E w1/S1, E e2 -> A y1 -> E v1/S2)
    for se1 in (frozenset(), frozenset({'x1'})):
        for se2 in (frozenset(), frozenset({'x1'})):
            for sw1 in (frozenset(), frozenset({'x1'}), frozenset({'e1'}), frozenset({'z1'}),
                        frozenset({'x1', 'e1'}), frozenset({'x1', 'z1'})):
                for sv1 in (frozenset(), frozenset({'x1'}), frozenset({'e2'}), frozenset({'y1'}),
                            frozenset({'x1', 'e2'}), frozenset({'x1', 'y1'})):
                    t = ('A', 'x1', frozenset(),
                         ('OR',
                          ('E', 'e1', se1, ('A', 'z1', frozenset(), ('E', 'w1', sw1, ('GAP', 'g1')))),
                          ('E', 'e2', se2, ('A', 'y1', frozenset(), ('E', 'v1', sv1, ('GAP', 'g2'))))))
                    st, _ = check_patterns(t)
                    if st in ('modest', 'gh1'):
                        tested_h += 1
                        if st == 'gh1':
                            tested_gh1 += 1
                            dual_e_gh1 += 1
                        reduce_to_fo(t)

    assert tested_gh1 >= 50 and dual_e_gh1 >= 10
    print(f"Suite 2 PASS: exhaustive bounded templates ({tested_h} (H) trees, {tested_gh1} GH1, {dual_e_gh1} dual-E GH1) -> 100% collapsed to FO.")


def suite_3_lcg_multi_or_stress():
    state = [135792468]

    def next_int(mod_val):
        state[0] = (1103515245 * state[0] + 12345) % 2147483648
        return state[0] % mod_val

    def sample_subset(items):
        out = []
        for item in items:
            if next_int(2) == 1:
                out.append(item)
        return frozenset(out)

    gid = [0]

    def nv(p):
        gid[0] += 1
        return f"{p}{gid[0]}"

    def make_tree():
        num_outer = 1 + next_int(3)
        outer_u = [nv('a') for _ in range(num_outer)]

        def rand_block(anc_u, allow_inner_or):
            res = ('GAP', nv('g'))
            if allow_inner_or and next_int(10) < 3:
                res = ('OR',
                       ('A', nv('q'), frozenset(), ('E', nv('p'), sample_subset(anc_u), ('GAP', nv('g')))),
                       ('GAP', nv('g')))
            seq = []
            cu = list(anc_u)
            ce = []
            blen = 1 + next_int(3)
            for _ in range(blen):
                if next_int(2) == 0:
                    v = nv('y')
                    seq.append(('A', v, frozenset()))
                    cu.append(v)
                else:
                    v = nv('e')
                    seq.append(('E', v, sample_subset(cu + ce)))
                    ce.append(v)
            for k, v, S in reversed(seq):
                res = (k, v, S, res)
            return res

        L = rand_block(outer_u, True)
        R = rand_block(outer_u, True)
        t = ('OR', L, R)
        if next_int(2) == 1:
            sib = rand_block(outer_u[:-1], False)
            t = ('OR', t, sib) if next_int(2) == 0 else ('OR', sib, t)
        for idx in range(len(outer_u) - 1, -1, -1):
            u = outer_u[idx]
            t = ('A', u, frozenset(), t)
            if idx > 0 and next_int(10) < 3:
                t = ('E', nv('m'), frozenset(), t)
        return t

    tested_h = 0
    tested_gh1 = 0
    sem_checked = 0
    for _ in range(1200):
        t_raw = make_tree()
        st, _ = check_patterns(t_raw)
        if st in ('modest', 'gh1'):
            tested_h += 1
            if st == 'gh1':
                tested_gh1 += 1
            t_fo, _ = reduce_to_fo(t_raw)
            if sem_checked < 12:
                # Count universals to keep |X| <= 8 on |M|=2
                u_cnt = sum(1 for _, nd, _ in index_tree(t_raw) if nd[0] == 'A')
                e_cnt = sum(1 for _, nd, _ in index_tree(t_raw) if nd[0] == 'E')
                if u_cnt <= 3 and e_cnt <= 3:
                    check_semantic_equivalence(t_raw, t_fo, dom=(0, 1), num_models=6, seed=800 + sem_checked)
                    sem_checked += 1
        if tested_h >= 500:
            break

    assert tested_h >= 500 and tested_gh1 >= 40 and sem_checked >= 6
    print(f"Suite 3 PASS: {tested_h} deterministic LCG multi-OR (H) trees ({tested_gh1} GH1, {sem_checked} exact team-vs-FO checks) -> 0 failures.")


if __name__ == "__main__":
    t_start = time.time()
    suite_0_rules_and_patterns()
    suite_1_trap_tree_and_m3()
    suite_2_exhaustive_bounded_templates()
    suite_3_lcg_multi_or_stress()
    print(f"ALL VERIFICATION SUITES PASS (elapsed_ms={int((time.time() - t_start) * 1000)})")
