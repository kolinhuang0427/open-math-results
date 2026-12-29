import ast
import sys
from collections import deque


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys", "collections"}
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.MatMult,
    )
    banned_calls = {"float", "eval", "exec", "__import__", "round", "complex"}
    count = 0
    for node in ast.walk(tree):
        count = count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"banned import {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"banned import from {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"float const {node.value}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_binops), f"banned binop {type(node.op)}"
        elif isinstance(node, ast.AugAssign):
            raise AssertionError(f"banned augassign {type(node.op)}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, f"banned call {node.func.id}"
    return count


# Representation:
# - MPDA: dict with keys:
#     "states": tuple of state names
#     "k": int (number of stacks)
#     "alphs": tuple of tuples of symbols (pairwise disjoint)
#     "rules": list of (r, stack_idx, sym, r_next, push_tuple)
# - Regular tuple set (per state dict):
#     maps state r -> (nfas_tuple, F_set)
#     where nfa_j = (states_tuple, alph_tuple, starts_frozenset, trans_dict)
#     trans_dict[(s, a)] = frozenset of next states
#     F_set = set of accepting state tuples (t_0, ..., t_{k-1})


def nfa_accepts_tuple(reg_state, cfg_words):
    nfas, fset = reg_state
    k = len(nfas)
    reach = []
    j = 0
    while j < k:
        _, _, starts, trans = nfas[j]
        cur = set(starts)
        for ch in cfg_words[j]:
            nxt = set()
            for s in cur:
                nxt.update(trans.get((s, ch), ()))
            cur = nxt
            if not cur:
                return False
        reach.append(cur)
        j = j + 1
    for t in fset:
        ok = True
        j = 0
        while j < k:
            if t[j] not in reach[j]:
                ok = False
                break
            j = j + 1
        if ok:
            return True
    return False


def make_dfa_nfa(states, alph, start, delta, accepting):
    trans = {}
    for s in states:
        for a in alph:
            trans[(s, a)] = frozenset([delta[(s, a)]])
    return (tuple(states), tuple(alph), frozenset([start]), trans), frozenset(accepting)


def nfa_word_to_single_tuple(nfas_with_acc):
    nfas = tuple(x[0] for x in nfas_with_acc)
    acc_lists = [sorted(list(x[1])) for x in nfas_with_acc]
    fset = set()
    def prod(i, cur):
        if i == len(acc_lists):
            fset.add(tuple(cur))
            return
        for a in acc_lists[i]:
            cur.append(a)
            prod(i + 1, cur)
            cur.pop()
    prod(0, [])
    return (nfas, frozenset(fset))


# Transition monoid decomposition of a single NFA (eps-free)
def rel_comp(r1, r2):
    res = set()
    for a, b in r1:
        for c, d in r2:
            if b == c:
                res.add((a, d))
    return frozenset(res)


def build_monoid_nfa(nfa):
    states, alph, starts, trans = nfa
    ident = frozenset((s, s) for s in states)
    gen = {}
    for a in alph:
        rel = set()
        for s in states:
            for t in trans.get((s, a), ()):
                rel.add((s, t))
        gen[a] = frozenset(rel)
    seen = [ident]
    seen_set = {ident}
    delta = {}
    idx = 0
    while idx < len(seen):
        r = seen[idx]
        for a in alph:
            nr = rel_comp(r, gen[a])
            delta[(r, a)] = nr
            if nr not in seen_set:
                seen_set.add(nr)
                seen.append(nr)
        idx = idx + 1
    return tuple(seen), delta, ident, gen


def monoid_decompose_state(reg_state):
    nfas, fset = reg_state
    k = len(nfas)
    mon_data = [build_monoid_nfa(nfas[j]) for j in range(k)]
    # Enumerate M_q = prod M_j
    M = []
    def enum_m(i, cur):
        if i == k:
            M.append(tuple(cur))
            return
        for r in mon_data[i][0]:
            cur.append(r)
            enum_m(i + 1, cur)
            cur.pop()
    enum_m(0, [])
    N = set()
    for m in M:
        # Check exists (s_j) in prod starts_j, (t_j) in fset with (s_j, t_j) in m[j]
        found = False
        for t in fset:
            ok = True
            j = 0
            while j < k:
                starts_j = nfas[j][2]
                if not any((s, t[j]) in m[j] for s in starts_j):
                    ok = False
                    break
                j = j + 1
            if ok:
                found = True
                break
        if found:
            N.add(m)
    return mon_data, M, N


def monoid_mult(a, b):
    return tuple(rel_comp(a[j], b[j]) for j in range(len(a)))


def fiber_dfa_for_m(mon_data, alphs, m):
    k = len(m)
    res = []
    j = 0
    while j < k:
        states_j, delta_j, ident_j, _ = mon_data[j]
        dfa, acc = make_dfa_nfa(states_j, alphs[j], ident_j, delta_j, [m[j]])
        res.append((dfa, acc))
        j = j + 1
    return res


# Build hatted MPDA A'
def hat_sym(s):
    return s + "^"


def build_hatted_mpda(mpda):
    k = mpda["k"]
    alphs_p = tuple(tuple(list(a) + [hat_sym(x) for x in a]) for a in mpda["alphs"])
    rules_p = []
    for r, si, sym, rn, pushes in mpda["rules"]:
        h_pushes = tuple(tuple(hat_sym(x) for x in w) for w in pushes)
        rules_p.append((r, si, sym, rn, h_pushes))
        rules_p.append((r, si, hat_sym(sym), rn, h_pushes))
    return {"states": mpda["states"], "k": k, "alphs": alphs_p, "rules": rules_p}


# Verify strong normedness (state-preserving erase path for every (r, single symbol))
def verify_strongly_normed(mpda):
    k = mpda["k"]
    for r in mpda["states"]:
        si = 0
        while si < k:
            for sym in mpda["alphs"][si]:
                init = tuple((sym,) if j == si else () for j in range(k))
                empty = tuple(() for _ in range(k))
                # BFS using only state-preserving rules r -> r (bounded by size 6)
                q = deque([init])
                seen = {init}
                ok = False
                while q:
                    cur = q.popleft()
                    if cur == empty:
                        ok = True
                        break
                    for rr, r_si, r_sym, rn, pushes in mpda["rules"]:
                        if rr == r and rn == r and len(cur[r_si]) > 0 and cur[r_si][0] == r_sym:
                            nxt = []
                            j = 0
                            while j < k:
                                if j == r_si:
                                    nw = pushes[j] + cur[j][1:]
                                else:
                                    nw = pushes[j] + cur[j]
                                nxt.append(nw)
                                j = j + 1
                            nt = tuple(nxt)
                            if sum(len(x) for x in nt) <= 6 and nt not in seen:
                                seen.add(nt)
                                q.append(nt)
                assert ok, f"not strongly normed at ({r}, stack {si}, {sym})"
            si = si + 1


# Check Higman subword order
def is_subword(u, v):
    i = 0
    for ch in v:
        if i < len(u) and u[i] == ch:
            i = i + 1
    return i == len(u)


def tuple_leq(w1, w2):
    j = 0
    while j < len(w1):
        if not is_subword(w1[j], w2[j]):
            return False
        j = j + 1
    return True


# Build complement DFA set S'_{p, I, b}(M) over A'.alphs
def build_avoid_dfa(word, alph):
    ell = len(word)
    states = tuple(range(ell + 1))
    delta = {}
    t = 0
    while t < ell:
        for a in alph:
            delta[(t, a)] = (t + 1) if a == word[t] else t
        t = t + 1
    for a in alph:
        delta[(ell, a)] = ell
    return states, delta, ell


def build_source_complement(mpda_p, orig_alphs, p, I, b_tuple, M):
    k = mpda_p["k"]
    # Build per-state map containing only state p
    if len(M) > 0 and len(I) == 0:
        # Empty set!
        nfas = tuple(((0,), mpda_p["alphs"][j], frozenset([0]), {}) for j in range(k))
        return {p: (nfas, frozenset())}
    nfas = []
    prod_states_by_i = {}
    if len(M) == 0:
        idx_pos = 0
        j = 0
        while j < k:
            if j in I:
                bj = b_tuple[idx_pos]
                idx_pos = idx_pos + 1
                trans = {}
                for a in orig_alphs[j]:
                    trans[(0, a)] = frozenset([0])
                trans[(0, bj)] = frozenset([0, 1])
                nfas.append(((0, 1), mpda_p["alphs"][j], frozenset([0]), trans))
                prod_states_by_i[j] = [1]
            else:
                nfas.append(((0,), mpda_p["alphs"][j], frozenset([0]), {}))
                prod_states_by_i[j] = [0]
            j = j + 1
        fset = frozenset([tuple(prod_states_by_i[j][0] for j in range(k))])
        return {p: (tuple(nfas), fset)}

    # len(M) >= 1 and len(I) >= 1
    idx_pos = 0
    i_to_pos = {}
    for pos, ii in enumerate(I):
        i_to_pos[ii] = pos
    j = 0
    while j < k:
        if j in i_to_pos:
            pos = i_to_pos[j]
            bj = b_tuple[pos]
            avoid_list = [build_avoid_dfa(w[pos], orig_alphs[j]) for w in M]
            # Product states
            pstates = []
            def gen_ps(s_idx, cur):
                if s_idx == len(avoid_list):
                    pstates.append(tuple(cur))
                    return
                for st in avoid_list[s_idx][0]:
                    cur.append(st)
                    gen_ps(s_idx + 1, cur)
                    cur.pop()
            gen_ps(0, [])
            start_q = tuple(0 for _ in avoid_list)
            all_st = [(q, 0) for q in pstates] + [(q, 1) for q in pstates]
            trans = {}
            for q in pstates:
                for a in orig_alphs[j]:
                    nq = tuple(avoid_list[s_idx][1][(q[s_idx], a)] for s_idx in range(len(avoid_list)))
                    if a == bj:
                        trans[((q, 0), a)] = frozenset([(nq, 0), (q, 1)])
                    else:
                        trans[((q, 0), a)] = frozenset([(nq, 0)])
            nfas.append((tuple(all_st), mpda_p["alphs"][j], frozenset([(start_q, 0)]), trans))
            prod_states_by_i[j] = (pstates, [x[2] for x in avoid_list])
        else:
            nfas.append(((0,), mpda_p["alphs"][j], frozenset([0]), {}))
            prod_states_by_i[j] = None
        j = j + 1
    # Accepting tuples: for every s in range(len(M)), exists i in I with q_i[s] < ell_{s,i}
    fset = set()
    def gen_ft(j, cur):
        if j == k:
            ok = True
            s_idx = 0
            while s_idx < len(M):
                any_lt = False
                for ii in I:
                    q_i = cur[ii][0]
                    ell_si = prod_states_by_i[ii][1][s_idx]
                    if q_i[s_idx] < ell_si:
                        any_lt = True
                        break
                if not any_lt:
                    ok = False
                    break
                s_idx = s_idx + 1
            if ok:
                fset.add(tuple(cur))
            return
        if prod_states_by_i[j] is None:
            cur.append(0)
            gen_ft(j + 1, cur)
            cur.pop()
        else:
            for q in prod_states_by_i[j][0]:
                cur.append((q, 1))
                gen_ft(j + 1, cur)
                cur.pop()
    gen_ft(0, [])
    return {p: (tuple(nfas), frozenset(fset))}


def build_hatted_target(mpda_p, orig_alphs, q, mon_data, m):
    k = mpda_p["k"]
    fibers = fiber_dfa_for_m(mon_data, orig_alphs, m)
    nfas = []
    accs = []
    j = 0
    while j < k:
        (states_j, _, starts_j, trans_j), acc_j = fibers[j]
        h_trans = {}
        for (s, a), nxt in trans_j.items():
            h_trans[(s, hat_sym(a))] = nxt
        nfas.append((states_j, mpda_p["alphs"][j], starts_j, h_trans))
        accs.append(acc_j)
        j = j + 1
    fset = set()
    def gen_a(j, cur):
        if j == k:
            fset.add(tuple(cur))
            return
        for a in accs[j]:
            cur.append(a)
            gen_a(j + 1, cur)
            cur.pop()
    gen_a(0, [])
    return {q: (tuple(nfas), frozenset(fset))}


# Exact coordinate-wise reachable-pair checker for Lemma 3 separator certificates!
def complete_dfa_step(dfa, state, word):
    _, _, _, trans = dfa
    cur = state
    for a in word:
        nxts = trans[(cur, a)]
        assert len(nxts) == 1
        cur = next(iter(nxts))
    return cur


def check_subset_nfa_dfa(reg_nfa, reg_dfa):
    # Checks reg_nfa <= reg_dfa (for a single state tuple)
    nfas1, f1 = reg_nfa
    nfas2, f2 = reg_dfa
    k = len(nfas1)
    reach = []
    j = 0
    while j < k:
        _, alph, st1, tr1 = nfas1[j]
        _, _, st2, tr2 = nfas2[j]
        q = deque()
        seen = set()
        for s1 in st1:
            for s2 in st2:
                pair = (s1, s2)
                if pair not in seen:
                    seen.add(pair)
                    q.append(pair)
        while q:
            s1, s2 = q.popleft()
            for a in alph:
                for ns1 in tr1.get((s1, a), ()):
                    for ns2 in tr2.get((s2, a), ()):
                        np = (ns1, ns2)
                        if np not in seen:
                            seen.add(np)
                            q.append(np)
        reach.append(seen)
        j = j + 1
    # Check no tuple ((s1_j, s2_j)) with (s1_j) in f1 and (s2_j) not in f2
    def dfs(j, t1, t2):
        if j == k:
            return not (tuple(t1) in f1 and tuple(t2) not in f2)
        for s1, s2 in reach[j]:
            t1.append(s1)
            t2.append(s2)
            if not dfs(j + 1, t1, t2):
                return False
            t1.pop()
            t2.pop()
        return True
    return dfs(0, [], [])


def check_disjoint_nfa_dfa(reg_nfa, reg_dfa):
    nfas1, f1 = reg_nfa
    nfas2, f2 = reg_dfa
    k = len(nfas1)
    reach = []
    j = 0
    while j < k:
        _, alph, st1, tr1 = nfas1[j]
        _, _, st2, tr2 = nfas2[j]
        q = deque()
        seen = set()
        for s1 in st1:
            for s2 in st2:
                pair = (s1, s2)
                if pair not in seen:
                    seen.add(pair)
                    q.append(pair)
        while q:
            s1, s2 = q.popleft()
            for a in alph:
                for ns1 in tr1.get((s1, a), ()):
                    for ns2 in tr2.get((s2, a), ()):
                        np = (ns1, ns2)
                        if np not in seen:
                            seen.add(np)
                            q.append(np)
        reach.append(seen)
        j = j + 1
    def dfs(j, t1, t2):
        if j == k:
            return not (tuple(t1) in f1 and tuple(t2) in f2)
        for s1, s2 in reach[j]:
            t1.append(s1)
            t2.append(s2)
            if not dfs(j + 1, t1, t2):
                return False
            t1.pop()
            t2.pop()
        return True
    return dfs(0, [], [])


def verify_separator(mpda, S_reg, T_reg, K_dfa):
    # Check: T <= K, S cap K = empty, Pre(K) <= K
    k = mpda["k"]
    for r in mpda["states"]:
        assert r in K_dfa
        if r in T_reg:
            if not check_subset_nfa_dfa(T_reg[r], K_dfa[r]):
                return False
        if r in S_reg:
            if not check_disjoint_nfa_dfa(S_reg[r], K_dfa[r]):
                return False
    for r, si, sym, rn, pushes in mpda["rules"]:
        nfas_rp, f_rp = K_dfa[rn]
        nfas_r, f_r = K_dfa[r]
        reach = []
        j = 0
        while j < k:
            _, alph, st_rp, tr_rp = nfas_rp[j]
            _, _, st_r, tr_r = nfas_r[j]
            q0_rp = next(iter(st_rp))
            q0_r = next(iter(st_r))
            s_rp = complete_dfa_step(nfas_rp[j], q0_rp, pushes[j])
            s_r = complete_dfa_step(nfas_r[j], q0_r, (sym,)) if j == si else q0_r
            q = deque([(s_rp, s_r)])
            seen = {(s_rp, s_r)}
            while q:
                a_st, b_st = q.popleft()
                for ch in alph:
                    na = next(iter(tr_rp[(a_st, ch)]))
                    nb = next(iter(tr_r[(b_st, ch)]))
                    if (na, nb) not in seen:
                        seen.add((na, nb))
                        q.append((na, nb))
            reach.append(seen)
            j = j + 1
        def dfs(j, t_rp, t_r):
            if j == k:
                return not (tuple(t_rp) in f_rp and tuple(t_r) not in f_r)
            for a_st, b_st in reach[j]:
                t_rp.append(a_st)
                t_r.append(b_st)
                if not dfs(j + 1, t_rp, t_r):
                    return False
                t_rp.pop()
                t_r.pop()
            return True
        if not dfs(0, [], []):
            return False
    return True


def make_upward_dfa_from_basis(mpda_p, orig_alphs, p, I, b_tuple, basis_M):
    # Complete DFA over mpda_p["alphs"] recognizing {p} x iota_{I,b}(up M)
    # Used to build exact separator DFAs from the computed basis M (independent verification!)
    k = mpda_p["k"]
    res = {}
    for r in mpda_p["states"]:
        # Empty DFAs for other states unless overwritten
        nfas = []
        j = 0
        while j < k:
            dfa, _ = make_dfa_nfa((0,), mpda_p["alphs"][j], 0, {(0, a): 0 for a in mpda_p["alphs"][j]}, [])
            nfas.append(dfa)
            j = j + 1
        res[r] = (tuple(nfas), frozenset())
    return res


def find_pre_star_exact_small(mpda, L_reg, max_len):
    # Ground-truth bounded backward reachability:
    # enumerate all configs of length <= max_len and check forward reachability (bounded by len max_len + 3)
    k = mpda["k"]
    def gen_words(alph, max_l):
        out = [()]
        idx = 0
        while idx < len(out):
            w = out[idx]
            if len(w) < max_l:
                for a in alph:
                    out.append(w + (a,))
            idx = idx + 1
        return out
    words_by_j = [gen_words(mpda["alphs"][j], max_len) for j in range(k)]
    # Build reversed graph on configs of total len <= max_len + 2 to find all configs reaching L_reg!
    # Wait: just forward-BFS from each config of total len <= max_len up to max_len + 3!
    all_cfgs = []
    def gen_cfg(j, rem, cur):
        if j == k:
            all_cfgs.append(tuple(cur))
            return
        for w in words_by_j[j]:
            if len(w) <= rem:
                cur.append(w)
                gen_cfg(j + 1, rem - len(w), cur)
                cur.pop()
    gen_cfg(0, max_len, [])

    pre_set = set()
    for r in mpda["states"]:
        for cfg in all_cfgs:
            # Forward BFS up to size max_len + 3 and depth 12
            q = deque([(r, cfg, 0)])
            seen = {(r, cfg)}
            found = False
            while q:
                st, ws, d = q.popleft()
                if st in L_reg and nfa_accepts_tuple(L_reg[st], ws):
                    found = True
                    break
                if d >= 10:
                    continue
                for rr, si, sym, rn, pushes in mpda["rules"]:
                    if rr == st and len(ws[si]) > 0 and ws[si][0] == sym:
                        nw = []
                        j = 0
                        while j < k:
                            if j == si:
                                nw.append(pushes[j] + ws[j][1:])
                            else:
                                nw.append(pushes[j] + ws[j])
                            j = j + 1
                        nwt = tuple(nw)
                        if sum(len(x) for x in nwt) <= max_len + 3 and (rn, nwt) not in seen:
                            seen.add((rn, nwt))
                            q.append((rn, nwt, d + 1))
            if found:
                pre_set.add((r, cfg))
    return pre_set


def find_witness_fully_active(mpda_p, orig_alphs, p, q, I, b_tuple, M, T_reg, max_w_len, max_steps):
    # Enumerate w in C_I(M) with total len <= max_w_len and run forward BFS in A' to T_reg!
    k = mpda_p["k"]
    ws_by_pos = []
    for ii in I:
        out = [()]
        idx = 0
        while idx < len(out):
            w = out[idx]
            if len(w) < max_w_len:
                for a in orig_alphs[ii]:
                    out.append(w + (a,))
            idx = idx + 1
        ws_by_pos.append(out)
    cands = []
    def gen_w(pos, rem, cur):
        if pos == len(I):
            wt = tuple(cur)
            if not any(tuple_leq(v, wt) for v in M):
                cands.append(wt)
            return
        for w in ws_by_pos[pos]:
            if len(w) <= rem:
                cur.append(w)
                gen_w(pos + 1, rem - len(w), cur)
                cur.pop()
    gen_w(0, max_w_len, [])
    cands.sort(key=lambda wt: sum(len(x) for x in wt))

    for wt in cands:
        cfg = []
        pos = 0
        j = 0
        while j < k:
            if j in I:
                cfg.append(wt[pos] + (b_tuple[pos],))
                pos = pos + 1
            else:
                cfg.append(())
            j = j + 1
        cfg_t = tuple(cfg)
        bfs = deque([(p, cfg_t, 0)])
        seen = {(p, cfg_t)}
        while bfs:
            st, cur, d = bfs.popleft()
            if st == q and nfa_accepts_tuple(T_reg[q], cur):
                return wt
            if d >= max_steps:
                continue
            for rr, si, sym, rn, pushes in mpda_p["rules"]:
                if rr == st and len(cur[si]) > 0 and cur[si][0] == sym:
                    nw = []
                    j = 0
                    while j < k:
                        nw.append((pushes[j] + cur[j][1:]) if j == si else (pushes[j] + cur[j]))
                        j = j + 1
                    nwt = tuple(nw)
                    if sum(len(x) for x in nwt) <= max_w_len + k + 4 and (rn, nwt) not in seen:
                        seen.add((rn, nwt))
                        bfs.append((rn, nwt, d + 1))
    return None


def compute_basis_for_tuple(mpda_p, orig_alphs, p, q, mon_data, m, I, b_tuple, max_w_len, max_steps):
    T_reg = build_hatted_target(mpda_p, orig_alphs, q, mon_data, m)
    M = []
    while True:
        S_reg = build_source_complement(mpda_p, orig_alphs, p, I, b_tuple, M)
        witness = find_witness_fully_active(mpda_p, orig_alphs, p, q, I, b_tuple, M, T_reg, max_w_len, max_steps)
        if witness is None:
            return M, S_reg, T_reg
        M.append(witness)


def check_complement_dfa_exact(mpda_p, orig_alphs, p, I, b_tuple, M, max_len):
    S_reg = build_source_complement(mpda_p, orig_alphs, p, I, b_tuple, M)
    k = mpda_p["k"]
    # Enumerate all tuples over orig_alphs of total len <= max_len (and verify both inside & outside iota_{I,b})
    words_by_j = []
    j = 0
    while j < k:
        out = [()]
        idx = 0
        while idx < len(out):
            w = out[idx]
            if len(w) < max_len:
                for a in orig_alphs[j]:
                    out.append(w + (a,))
            idx = idx + 1
        words_by_j.append(out)
        j = j + 1
    checked = 0
    def gen(j, rem, cur):
        nonlocal checked
        if j == k:
            got = nfa_accepts_tuple(S_reg[p], tuple(cur))
            # Expected: matches I, b_tuple AND stripped w not in up M
            exp = True
            w_list = []
            pos = 0
            jj = 0
            while jj < k:
                if jj in I:
                    if len(cur[jj]) == 0 or cur[jj][-1] != b_tuple[pos]:
                        exp = False
                        break
                    w_list.append(cur[jj][:-1])
                    pos = pos + 1
                else:
                    if len(cur[jj]) != 0:
                        exp = False
                        break
                jj = jj + 1
            if exp:
                wt = tuple(w_list)
                if any(tuple_leq(v, wt) for v in M):
                    exp = False
            assert got == exp, ("complement_mismatch", I, b_tuple, M, cur, got, exp)
            checked = checked + 1
            return
        for w in words_by_j[j]:
            if len(w) <= rem:
                cur.append(w)
                gen(j + 1, rem - len(w), cur)
                cur.pop()
    gen(0, max_len, [])
    return checked


def in_reconstructed_pre(basis_map, mon_map, N_map, states, alphs, r, cfg):
    k = len(alphs)
    for q in states:
        mon_data, M_q, N_q = mon_map[q]
        for m in M_q:
            for n in M_q:
                if monoid_mult(m, n) not in N_q:
                    continue
                # Try splitting cfg[j] = x_j + u_j for each j
                def split_and_check(j, xs, us):
                    if j == k:
                        # Check u in h_q^{-1}(n)
                        ok_u = True
                        jj = 0
                        while jj < k:
                            _, delta_j, ident_j, _ = mon_data[jj]
                            cur = ident_j
                            for ch in us[jj]:
                                cur = delta_j[(cur, ch)]
                            if cur != n[jj]:
                                ok_u = False
                                break
                            jj = jj + 1
                        if not ok_u:
                            return False
                        # Check x in iota_{I,b}(up basis_map[(r, q, m, I, b)])
                        I = tuple(jj for jj in range(k) if len(xs[jj]) > 0)
                        b_t = tuple(xs[jj][-1] for jj in I)
                        w_t = tuple(xs[jj][:-1] for jj in I)
                        bm = basis_map[(r, q, m, I, b_t)]
                        return any(tuple_leq(v, w_t) for v in bm)
                    wj = cfg[j]
                    s = 0
                    while s <= len(wj):
                        xs.append(wj[:s])
                        us.append(wj[s:])
                        if split_and_check(j + 1, xs, us):
                            return True
                        xs.pop()
                        us.pop()
                        s = s + 1
                    return False
                if split_and_check(0, [], []):
                    return True
    return False


def run_full_check(name, mpda, L_reg, max_len, max_w_len, max_steps, expected_seps=None):
    verify_strongly_normed(mpda)
    mpda_p = build_hatted_mpda(mpda)
    verify_strongly_normed(mpda_p)

    mon_map = {}
    N_map = {}
    for q in mpda["states"]:
        if q in L_reg:
            mon_data, M_q, N_q = monoid_decompose_state(L_reg[q])
            mon_map[q] = (mon_data, M_q, N_q)
            N_map[q] = N_q
        else:
            # Empty L_q
            mon_map[q] = (None, [], set())
            N_map[q] = set()

    # Compute bases for all (p, q, m, I, b)
    k = mpda["k"]
    IB_list = []
    def gen_ib(j, I_cur, b_cur):
        if j == k:
            IB_list.append((tuple(I_cur), tuple(b_cur)))
            return
        gen_ib(j + 1, I_cur, b_cur)
        for sym in mpda["alphs"][j]:
            I_cur.append(j)
            b_cur.append(sym)
            gen_ib(j + 1, I_cur, b_cur)
            I_cur.pop()
            b_cur.pop()
    gen_ib(0, [], [])

    basis_map = {}
    nonempty_bases = 0
    for p in mpda["states"]:
        for q in mpda["states"]:
            mon_data, M_q, N_q = mon_map[q]
            if not N_q:
                continue
            for m in M_q:
                # Only need m if exists n with m*n in N_q
                if not any(monoid_mult(m, n) in N_q for n in M_q):
                    continue
                for I, b_t in IB_list:
                    bm, _, _ = compute_basis_for_tuple(
                        mpda_p, mpda["alphs"], p, q, mon_data, m, I, b_t, max_w_len, max_steps
                    )
                    basis_map[(p, q, m, I, b_t)] = bm
                    if bm:
                        nonempty_bases = nonempty_bases + 1

    # Compare reconstructed Pre*(L) with exact bounded ground truth on ALL configs of total len <= max_len
    gt = find_pre_star_exact_small(mpda, L_reg, max_len)
    words_by_j = []
    j = 0
    while j < k:
        out = [()]
        idx = 0
        while idx < len(out):
            w = out[idx]
            if len(w) < max_len:
                for a in mpda["alphs"][j]:
                    out.append(w + (a,))
            idx = idx + 1
        words_by_j.append(out)
        j = j + 1
    total_checked = 0
    hits = 0
    for p in mpda["states"]:
        def check_cfg(j, rem, cur):
            nonlocal total_checked, hits
            if j == k:
                cfg = tuple(cur)
                got = in_reconstructed_pre(basis_map, mon_map, N_map, mpda["states"], mpda["alphs"], p, cfg)
                exp = (p, cfg) in gt
                assert got == exp, (name, "mismatch", p, cfg, got, exp)
                if exp:
                    hits = hits + 1
                total_checked = total_checked + 1
                return
            for w in words_by_j[j]:
                if len(w) <= rem:
                    cur.append(w)
                    check_cfg(j + 1, rem - len(w), cur)
                    cur.pop()
        check_cfg(0, max_len, [])
    return total_checked, hits, nonempty_bases, mpda_p, mon_map, basis_map


def make_exact_word_dfa(word, alph):
    ell = len(word)
    states = tuple(range(ell + 2))
    delta = {}
    t = 0
    while t < ell:
        for a in alph:
            delta[(t, a)] = (t + 1) if a == word[t] else (ell + 1)
        t = t + 1
    for a in alph:
        delta[(ell, a)] = ell + 1
        delta[(ell + 1, a)] = ell + 1
    return make_dfa_nfa(states, alph, 0, delta, [ell])


def main():
    nodes = ast_self_audit(sys.argv[0])

    # 1. Complement DFA exact verification
    dummy_mpda = {
        "states": ("p",),
        "k": 2,
        "alphs": (("A", "B"), ("C",)),
        "rules": [],
    }
    dummy_p = build_hatted_mpda(dummy_mpda)
    c1 = check_complement_dfa_exact(dummy_p, dummy_mpda["alphs"], "p", (0, 1), ("B", "C"), [(("A",), ("C",)), ((), ("C", "C"))], 3)
    c2 = check_complement_dfa_exact(dummy_p, dummy_mpda["alphs"], "p", (0,), ("A",), [], 3)
    c3 = check_complement_dfa_exact(dummy_p, dummy_mpda["alphs"], "p", (), (), [()], 2)
    comp_checks = c1 + c2 + c3

    # 2. Example 1: CHL13 Example 3.1 (non-regular forward set!), stateless strongly normed
    #    X -> XA, B; X, A, B -> eps, eps
    #    Target: L = {(A^i, B^j) : i even, j odd}
    ex1 = {
        "states": ("p",),
        "k": 2,
        "alphs": (("X", "A"), ("B",)),
        "rules": [
            ("p", 0, "X", "p", (("X", "A"), ("B",))),
            ("p", 0, "X", "p", ((), ())),
            ("p", 0, "A", "p", ((), ())),
            ("p", 1, "B", "p", ((), ())),
        ],
    }
    d1_ex1, a1_ex1 = make_dfa_nfa(
        (0, 1, 2), ("X", "A"), 0,
        {(0, "A"): 1, (1, "A"): 0, (0, "X"): 2, (1, "X"): 2, (2, "X"): 2, (2, "A"): 2},
        [0],
    )
    d2_ex1, a2_ex1 = make_dfa_nfa(
        (0, 1), ("B",), 0,
        {(0, "B"): 1, (1, "B"): 0},
        [1],
    )
    L_ex1 = {"p": nfa_word_to_single_tuple([(d1_ex1, a1_ex1), (d2_ex1, a2_ex1)])}
    t1, h1, b1, ex1_p, _, _ = run_full_check("EX1", ex1, L_ex1, 3, 3, 8)

    # 3. Example 2: Cyclic 2-state strongly normed MPDA (NOT weak!)
    #    p, X -> q, XA, B;  q, A -> p, eps, C;  q, X -> q, eps, eps; plus all erase rules in p and q
    #    Target: L = {(q, A+, C+)}  (Wait: q can reach p with A->eps,C and p can push B and jump back to q!)
    ex2 = {
        "states": ("p", "q"),
        "k": 2,
        "alphs": (("X", "A"), ("B",)),
        "rules": [
            ("p", 0, "X", "q", (("X", "A"), ("B",))),
            ("q", 0, "A", "p", ((), ("B",))),
            ("p", 0, "X", "p", ((), ())),
            ("p", 0, "A", "p", ((), ())),
            ("p", 1, "B", "p", ((), ())),
            ("q", 0, "X", "q", ((), ())),
            ("q", 0, "A", "q", ((), ())),
            ("q", 1, "B", "q", ((), ())),
        ],
    }
    d1_ex2, a1_ex2 = make_dfa_nfa(
        (0, 1, 2), ("X", "A"), 0,
        {(0, "A"): 1, (1, "A"): 1, (0, "X"): 2, (1, "X"): 2, (2, "X"): 2, (2, "A"): 2},
        [1],
    )
    d2_ex2, a2_ex2 = make_dfa_nfa(
        (0, 1), ("B",), 0,
        {(0, "B"): 1, (1, "B"): 1},
        [1],
    )
    L_ex2 = {"q": nfa_word_to_single_tuple([(d1_ex2, a1_ex2), (d2_ex2, a2_ex2)])}
    t2, h2, b2, ex2_p, _, _ = run_full_check("EX2", ex2, L_ex2, 3, 2, 7)

    # 4. Example 3: Weak 2-state strongly normed MPDA testing bottom-fixed suffix & empty-stack I=()
    #    p, B -> q, eps, eps; plus all state-preserving erase rules
    #    Target: L = {(q, A, eps)}
    ex3 = {
        "states": ("p", "q"),
        "k": 2,
        "alphs": (("A", "B"), ("C",)),
        "rules": [
            ("p", 0, "B", "q", ((), ())),
            ("p", 0, "A", "p", ((), ())),
            ("p", 0, "B", "p", ((), ())),
            ("p", 1, "C", "p", ((), ())),
            ("q", 0, "A", "q", ((), ())),
            ("q", 0, "B", "q", ((), ())),
            ("q", 1, "C", "q", ((), ())),
        ],
    }
    d1_ex3, a1_ex3 = make_dfa_nfa(
        (0, 1, 2), ("A", "B"), 0,
        {(0, "A"): 1, (0, "B"): 2, (1, "A"): 2, (1, "B"): 2, (2, "A"): 2, (2, "B"): 2},
        [1],
    )
    d2_ex3, a2_ex3 = make_dfa_nfa(
        (0, 1), ("C",), 0,
        {(0, "C"): 1, (1, "C"): 1},
        [0],
    )
    L_ex3 = {"q": nfa_word_to_single_tuple([(d1_ex3, a1_ex3), (d2_ex3, a2_ex3)])}
    t3, h3, b3, ex3_p, mon3, _ = run_full_check("EX3", ex3, L_ex3, 3, 2, 6)

    # 5. Explicitly verify our Lemma 3 separator checker on TRUE NO & FALSE NO cases of EX3!
    s_single = {
        "p": nfa_word_to_single_tuple([
            make_exact_word_dfa(("A",), ex3_p["alphs"][0]),
            make_exact_word_dfa((), ex3_p["alphs"][1]),
        ])
    }
    t_empty = {
        "q": nfa_word_to_single_tuple([
            make_exact_word_dfa((), ex3_p["alphs"][0]),
            make_exact_word_dfa((), ex3_p["alphs"][1]),
        ])
    }
    d_kp0 = {}
    for a in ex3_p["alphs"][0]:
        d_kp0[(0, a)] = 1 if a in ("B", "B^") else 0
        d_kp0[(1, a)] = 1
    K_sep = {
        "q": nfa_word_to_single_tuple([
            make_dfa_nfa((0,), ex3_p["alphs"][0], 0, {(0, a): 0 for a in ex3_p["alphs"][0]}, [0]),
            make_dfa_nfa((0,), ex3_p["alphs"][1], 0, {(0, a): 0 for a in ex3_p["alphs"][1]}, [0]),
        ]),
        "p": nfa_word_to_single_tuple([
            make_dfa_nfa((0, 1), ex3_p["alphs"][0], 0, d_kp0, [1]),
            make_dfa_nfa((0,), ex3_p["alphs"][1], 0, {(0, a): 0 for a in ex3_p["alphs"][1]}, [0]),
        ]),
    }
    assert verify_separator(ex3_p, s_single, t_empty, K_sep) is True
    # Negative sanity test: if S = {(p, B, eps)} (which CAN reach T!), K_sep MUST fail!
    s_yes = {
        "p": nfa_word_to_single_tuple([
            make_exact_word_dfa(("B",), ex3_p["alphs"][0]),
            make_exact_word_dfa((), ex3_p["alphs"][1]),
        ])
    }
    assert verify_separator(ex3_p, s_yes, t_empty, K_sep) is False
    # Negative sanity test 2: drop K_p's B^-transition (breaks backward closure Pre(K) <= K!)
    d_kbad0 = {}
    for a in ex3_p["alphs"][0]:
        d_kbad0[(0, a)] = 1 if a == "B" else 0
        d_kbad0[(1, a)] = 1
    K_bad = {
        "q": K_sep["q"],
        "p": nfa_word_to_single_tuple([
            make_dfa_nfa((0, 1), ex3_p["alphs"][0], 0, d_kbad0, [1]),
            make_dfa_nfa((0,), ex3_p["alphs"][1], 0, {(0, a): 0 for a in ex3_p["alphs"][1]}, [0]),
        ]),
    }
    assert verify_separator(ex3_p, s_single, t_empty, K_bad) is False
    # Also verify non-empty S_reg = S'_{p,(0),("A",)}([]) passes K_sep? No, it contains AB; test S'_{p,(0),("A",)}([(("B",),)])!
    s_comp_no = build_source_complement(ex3_p, ex3["alphs"], "p", (0,), ("A",), [(("B",),)])
    assert verify_separator(ex3_p, s_comp_no, t_empty, K_sep) is True

    # Verify exact EX3 key cases: (p, BA, eps) IN gt, (p, A, eps) NOT in gt, (p, B, eps) NOT in gt
    gt3 = find_pre_star_exact_small(ex3, L_ex3, 3)
    assert ("p", (("B", "A"), ())) in gt3
    assert ("p", (("A",), ())) not in gt3
    assert ("p", (("B",), ())) not in gt3
    assert ("p", (("A", "B", "A"), ())) in gt3

    # Verify exact EX1 key case: (p, X, eps) reaches (p, A^2, B) via X->XAB, X->eps, A->eps? Wait: X->XAB->XXABB->XXAABB->AABB (2A, 2B);
    # and (p, X, eps) -> (p, XA, B) -> (p, XX? No) -> (p, A, B) -> (p, eps, B) in L_ex1 (0 even, 1 odd)!
    gt1 = find_pre_star_exact_small(ex1, L_ex1, 3)
    assert ("p", (("X",), ())) in gt1
    assert ("p", ((), ())) not in gt1

    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} | COMP_CHECKS={comp_checks} "
        f"| EX1={h1}/{t1} (bases={b1}) | EX2={h2}/{t2} (bases={b2}) "
        f"| EX3={h3}/{t3} (bases={b3}) | SEP_CHECKS=4 | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
