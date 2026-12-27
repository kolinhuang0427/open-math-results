import ast
import sys


# =============================================================================
# 1. Pure-Integer AST Self-Audit (imports == ['ast', 'sys']; +, -, * only)
# =============================================================================

def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    found_imports = set()
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    banned = {"float", "complex", "pow", "round", "eval", "exec", "compile", "divmod"}
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                assert al.name in allowed_imports, al.name
                found_imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(nd, ast.Constant):
            assert not isinstance(nd.value, (float, complex)), repr(nd.value)
        elif isinstance(nd, (ast.BinOp, ast.AugAssign)):
            assert isinstance(nd.op, allowed_binops), type(nd.op).__name__
        elif isinstance(nd, ast.UnaryOp):
            assert isinstance(nd.op, allowed_unaryops), type(nd.op).__name__
        elif isinstance(nd, ast.Attribute):
            assert nd.attr != "open"
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name):
            assert nd.func.id not in banned, nd.func.id
            if nd.func.id == "open":
                open_calls = open_calls + 1
    assert found_imports == allowed_imports, sorted(found_imports)
    assert open_calls == 1, open_calls
    return nodes


# =============================================================================
# 2. Pure-Integer Arithmetic & Deterministic PRNG (+, -, * only)
# =============================================================================

def rem_pos(x, m):
    if x < 0 or m <= 0:
        raise AssertionError("rem_pos domain error")
    if x < m:
        return x
    powers = [m]
    cur = m
    while cur + cur <= x:
        cur = cur + cur
        powers.append(cur)
    idx = len(powers) - 1
    while idx >= 0:
        p = powers[idx]
        if x >= p:
            x = x - p
        idx = idx - 1
    return x


class DetRng:
    def __init__(self, seed):
        self.mod = 2147483647
        self.state = rem_pos(seed, self.mod)
        if self.state == 0:
            self.state = 1234567

    def next_int(self):
        self.state = rem_pos(48271 * self.state + 17, self.mod)
        return self.state

    def randrange(self, bound):
        return rem_pos(self.next_int(), bound)

    def randint(self, lo, hi):
        return lo + self.randrange(hi - lo + 1)

    def choice(self, seq):
        return seq[self.randrange(len(seq))]

    def shuffle(self, arr):
        i = len(arr) - 1
        while i > 0:
            j = self.randrange(i + 1)
            tmp = arr[i]
            arr[i] = arr[j]
            arr[j] = tmp
            i = i - 1


def binomial_table(n_max):
    # Exact Pascal triangle using only +
    tab = []
    for n in range(n_max + 1):
        row = [0] * (n + 1)
        row[0] = 1
        row[n] = 1
        for k in range(1, n):
            row[k] = tab[n - 1][k - 1] + tab[n - 1][k]
        tab.append(row)
    return tab


# =============================================================================
# 3. Term / Rewrite Primitives & Concrete Ground-Flat Oracle
# =============================================================================

def C(i):
    return ("C", i)


def V(name):
    return ("V", name)


def F(*args):
    return ("F", tuple(args))


def height(t):
    if t[0] == "C" or t[0] == "V":
        return 0
    best = 0
    for c in t[1]:
        hc = height(c)
        if hc > best:
            best = hc
    return 1 + best


def match_pat(pat, term, subst=None):
    if subst is None:
        subst = {}
    if pat[0] == "V":
        v = pat[1]
        if v in subst:
            return subst if subst[v] == term else None
        ns = dict(subst)
        ns[v] = term
        return ns
    if pat[0] == "C":
        return subst if (term[0] == "C" and term[1] == pat[1]) else None
    if term[0] != "F" or len(pat[1]) != len(term[1]):
        return None
    cur = subst
    for p, t in zip(pat[1], term[1]):
        cur = match_pat(p, t, cur)
        if cur is None:
            return None
    return cur


def apply_subst(pat, subst):
    if pat[0] == "V":
        return subst[pat[1]]
    if pat[0] == "C":
        return pat
    return ("F", tuple(apply_subst(c, subst) for c in pat[1]))


def one_step(term, rules):
    out = set()
    for l, r in rules:
        s = match_pat(l, term)
        if s is not None:
            out.add(apply_subst(r, s))
    if term[0] == "F":
        args = term[1]
        for i in range(len(args)):
            for nt in one_step(args[i], rules):
                out.add(("F", args[:i] + (nt,) + args[i + 1:]))
    return out


def e_closure(term, E, limit=150):
    seen = {term}
    q = [term]
    head = 0
    while head < len(q):
        u = q[head]
        head = head + 1
        for v in one_step(u, E):
            if v not in seen:
                seen.add(v)
                if len(seen) > limit:
                    return None
                q.append(v)
    return seen


def is_re_normal_form(term, R, E, nf_cache):
    if term in nf_cache:
        return nf_cache[term]
    ec = e_closure(term, E)
    if ec is None:
        return None
    res = True
    for u in ec:
        if one_step(u, R):
            res = False
            break
    for u in ec:
        nf_cache[u] = res
    return res


def one_step_innermost_R(term, R, E, nf_cache):
    if term[0] == "C":
        out = set()
        for l, r in R:
            s = match_pat(l, term)
            if s is not None:
                out.add(apply_subst(r, s))
        return out
    args = term[1]
    out = set()
    for i in range(len(args)):
        sub = one_step_innermost_R(args[i], R, E, nf_cache)
        if sub is None:
            return None
        for nt in sub:
            out.add(("F", args[:i] + (nt,) + args[i + 1:]))
    all_nf = True
    for a in args:
        chk = is_re_normal_form(a, R, E, nf_cache)
        if chk is None:
            return None
        if not chk:
            all_nf = False
            break
    if all_nf:
        for l, r in R:
            s = match_pat(l, term)
            if s is not None:
                out.add(apply_subst(r, s))
    return out


def has_r_edge_cycle(adj):
    # Iterative Tarjan SCC; returns True iff some R-edge (True, v) lies inside an SCC.
    idx_c = 0
    index = {}
    lowlink = {}
    on_stack = set()
    st = []
    comp_id = {}
    cid_c = 0
    for v in list(adj.keys()):
        if v in index:
            continue
        call_st = [(v, iter(adj[v]))]
        index[v] = idx_c
        lowlink[v] = idx_c
        idx_c = idx_c + 1
        st.append(v)
        on_stack.add(v)
        while call_st:
            u, it = call_st[-1]
            try:
                _, w = next(it)
                if w not in index:
                    index[w] = idx_c
                    lowlink[w] = idx_c
                    idx_c = idx_c + 1
                    st.append(w)
                    on_stack.add(w)
                    call_st.append((w, iter(adj[w])))
                elif w in on_stack:
                    if index[w] < lowlink[u]:
                        lowlink[u] = index[w]
            except StopIteration:
                if lowlink[u] == index[u]:
                    while True:
                        x = st.pop()
                        on_stack.remove(x)
                        comp_id[x] = cid_c
                        if x == u:
                            break
                    cid_c = cid_c + 1
                call_st.pop()
                if call_st:
                    parent = call_st[-1][0]
                    if lowlink[u] < lowlink[parent]:
                        lowlink[parent] = lowlink[u]
    for u, edges in adj.items():
        for is_R, v in edges:
            if is_R and comp_id[u] == comp_id[v]:
                return True
    return False


def concrete_terminating_from(start_terms, R, E, K, innermost=False, max_terms=650):
    nf_cache = {}
    h_bound = 1 + K
    adj = {}
    q = []
    head = 0
    for s in start_terms:
        if s not in adj:
            adj[s] = set()
            q.append(s)
    while head < len(q):
        u = q[head]
        head = head + 1
        if height(u) > h_bound:
            return False, False
        if len(adj) > max_terms:
            return None, True
        edges = set()
        for v in one_step(u, E):
            edges.add((False, v))
        if innermost:
            r_nxts = one_step_innermost_R(u, R, E, nf_cache)
            if r_nxts is None:
                return None, True
        else:
            r_nxts = one_step(u, R)
        for v in r_nxts:
            edges.add((True, v))
        adj[u] = edges
        for _, v in sorted(edges):
            if height(v) > h_bound:
                return False, False
            if v not in adj:
                adj[v] = set()
                q.append(v)
    return (not has_r_edge_cycle(adj)), False


def all_ground_flat_terms(K, m):
    res = [C(c) for c in range(K)]

    def gen(idx, cur):
        if idx == m:
            res.append(("F", tuple(cur)))
            return
        for c in range(K):
            cur.append(C(c))
            gen(idx + 1, cur)
            cur.pop()

    gen(0, [])
    return res


def compute_const_e_classes(E, K):
    e0 = [(l[1], r[1]) for (l, r) in E if l[0] == "C" and r[0] == "C"]
    e_class = {}
    for c in range(K):
        if c in e_class:
            continue
        comp = {c}
        q = [c]
        head = 0
        while head < len(q):
            u = q[head]
            head = head + 1
            for a, b in e0:
                if a == u and b not in comp:
                    comp.add(b)
                    q.append(b)
        fc = frozenset(comp)
        for u in comp:
            e_class[u] = fc
    all_classes = sorted(set(e_class.values()), key=lambda s: min(s))
    return e_class, all_classes


def all_nonempty_subsets(elems):
    elems = sorted(elems)
    res = [frozenset()]
    for x in elems:
        add = []
        for s in res:
            add.append(s.union({x}))
        res.extend(add)
    return res[1:]


# =============================================================================
# 4. Theorem 2.1: Direct Cartesian Factorization Check
# =============================================================================

def check_cartesian_factorization(R, E, K, m):
    reach = {}
    for c in range(K):
        start = C(c)
        seen = {start}
        q = [start]
        head = 0
        while head < len(q):
            u = q[head]
            head = head + 1
            if height(u) > K + 1 or len(seen) > 250:
                return None
            for v in one_step(u, R + E):
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        reach[c] = seen

    reach_S = {}
    for S in all_nonempty_subsets(range(K)):
        inter = None
        for c in S:
            inter = set(reach[c]) if inter is None else inter.intersection(reach[c])
        reach_S[S] = inter

    for c in range(K):
        f_tuples = {t[1] for t in reach[c] if t[0] == "F"}
        for tup in f_tuples:
            taus = []
            for u in tup:
                tau = frozenset(a for a in range(K) if u in reach[a])
                if not tau:
                    return "FAIL_NO_MARK"
                taus.append(tau)
            sets = [reach_S[t] for t in taus]

            def check_prod(idx, cur):
                if idx == m:
                    return tuple(cur) in f_tuples
                for x in sets[idx]:
                    cur.append(x)
                    if not check_prod(idx + 1, cur):
                        return False
                    cur.pop()
                return True

            if not check_prod(0, []):
                return "FAIL_NOT_RECT"
    return "OK"


# =============================================================================
# 5. Theorem A (Problem (a)): BFS Abstraction AND True Recursive-Oracle Solver
# =============================================================================

def solve_problem_a_bfs(R, E, K, m):
    _, all_classes = compute_const_e_classes(E, K)
    U_set = frozenset()
    const_reach = {}
    reach_tuples = {}
    nonempty_sets = set()

    def match_lhs_lazy(pat, S_fs):
        if pat[0] == "V":
            yield {pat[1]: S_fs}
            return
        if pat[0] == "C":
            d = pat[1]
            for c in S_fs:
                if d not in const_reach.get(c, set()):
                    return
            yield {}
            return
        cand_C = {tuple(frozenset() for _ in range(m))}
        for c in S_fs:
            rt = reach_tuples.get(c, set())
            if not rt:
                return
            nxt_set = set()
            for cur_C in cand_C:
                for tup in rt:
                    nt = tuple(cur_C[j].union(tup[j]) for j in range(m))
                    if all(x in nonempty_sets for x in nt):
                        nxt_set.add(nt)
            cand_C = nxt_set
            if not cand_C:
                return
        for C_tup in cand_C:
            def match_subs(j, cur_binds):
                if j == m:
                    yield cur_binds
                    return
                for b in match_lhs_lazy(pat[1][j], C_tup[j]):
                    nb = dict(cur_binds)
                    for v, vs in b.items():
                        nb[v] = nb[v].union(vs) if v in nb else vs
                    yield from match_subs(j + 1, nb)

            yield from match_subs(0, {})

    def root_edges_from_tuple(S_tup):
        for is_R, rules in ((True, R), (False, E)):
            for l, r in rules:
                if l[0] != "F":
                    continue

                def match_args(j, cur_binds):
                    if j == m:
                        yield cur_binds
                        return
                    for b in match_lhs_lazy(l[1][j], S_tup[j]):
                        nb = dict(cur_binds)
                        for v, vs in b.items():
                            nb[v] = nb[v].union(vs) if v in nb else vs
                        yield from match_args(j + 1, nb)

                for binds in match_args(0, {}):
                    ok = True
                    for vm in binds.values():
                        if vm not in nonempty_sets:
                            ok = False
                            break
                    if not ok:
                        continue
                    if r[0] == "C":
                        yield (is_R, ("C", r[1]))
                    elif r[0] == "V":
                        yield (is_R, ("COLLAPSE", binds[r[1]]))
                    else:
                        T_tup = []
                        for beta in r[1]:
                            if beta[0] == "C":
                                T_tup.append(frozenset([beta[1]]))
                            else:
                                T_tup.append(binds[beta[1]])
                        yield (is_R, ("F", tuple(T_tup)))

    def explore(start_nodes, U_cur, is_final=False):
        adj = {}
        q = []
        head = 0
        for sn in start_nodes:
            if sn not in adj:
                adj[sn] = set()
                q.append(sn)
        while head < len(q):
            u = q[head]
            head = head + 1
            edges = set()
            if u[0] == "C0":
                c = u[1]
                for l, r in E:
                    if l == C(c) and r[0] == "C":
                        edges.add((False, ("C0", r[1])))
                for l, r in R:
                    if l == C(c):
                        if r[0] == "C":
                            d = r[1]
                            if d not in U_cur:
                                return ("DEP_OUTSIDE", None)
                            edges.add((True, ("C", d)))
                        else:
                            T_tup = tuple(frozenset([b[1]]) for b in r[1])
                            for bs in T_tup:
                                if not bs.issubset(U_cur):
                                    return ("DEP_OUTSIDE", None)
                            edges.add((True, ("F", T_tup)))
            elif u[0] == "F":
                for is_R, tgt in root_edges_from_tuple(u[1]):
                    if tgt[0] == "C":
                        if not is_final and tgt[1] not in U_cur:
                            return ("DEP_OUTSIDE", None)
                        edges.add((is_R, tgt))
                    elif tgt[0] == "F":
                        if not is_final:
                            for bs in tgt[1]:
                                if not bs.issubset(U_cur):
                                    return ("DEP_OUTSIDE", None)
                        edges.add((is_R, tgt))
                    else:
                        edges.add((is_R, tgt))
            adj[u] = edges
            for _, v in edges:
                if v not in adj:
                    adj[v] = set()
                    q.append(v)
        if has_r_edge_cycle(adj):
            return ("CYCLE", None)
        return ("OK", adj)

    remaining = list(all_classes)
    while remaining:
        found_sink = None
        found_adj = None
        for cls in remaining:
            starts = [("C0", c) for c in cls]
            status, data = explore(starts, U_set, is_final=False)
            if status == "CYCLE":
                return False
            if status == "OK":
                found_sink = cls
                found_adj = data
                break
        if found_sink is None:
            return False

        c_reach_set = set(found_sink)
        t_reach_set = set()
        for node in found_adj.keys():
            if node[0] == "C":
                d = node[1]
                c_reach_set = c_reach_set.union(const_reach[d])
                t_reach_set = t_reach_set.union(reach_tuples[d])
            elif node[0] == "F":
                t_reach_set.add(node[1])
            elif node[0] == "COLLAPSE":
                B_x = node[1]
                b_list = sorted(B_x)
                inter_c = set(const_reach[b_list[0]])
                for b in b_list[1:]:
                    inter_c = inter_c.intersection(const_reach[b])
                c_reach_set = c_reach_set.union(inter_c)
                cur_tups = {tuple(frozenset() for _ in range(m))}
                for b in b_list:
                    nxt_tups = set()
                    for cur_T in cur_tups:
                        for tup in reach_tuples[b]:
                            nt = tuple(cur_T[j].union(tup[j]) for j in range(m))
                            if all(x in nonempty_sets for x in nt):
                                nxt_tups.add(nt)
                    cur_tups = nxt_tups
                    if not cur_tups:
                        break
                t_reach_set = t_reach_set.union(cur_tups)

        t_reach_set = {t for t in t_reach_set if all(x in nonempty_sets for x in t)}
        old_nonempty = set(nonempty_sets)
        U_new = U_set.union(found_sink)
        for c in found_sink:
            const_reach[c] = set(c_reach_set)
            reach_tuples[c] = set(t_reach_set)

        for S in all_nonempty_subsets(U_new):
            if S in nonempty_sets:
                continue
            cs = sorted(S)
            inter_c = set(const_reach[cs[0]])
            for c in cs[1:]:
                inter_c = inter_c.intersection(const_reach[c])
            if inter_c:
                nonempty_sets.add(S)
                continue
            cur_tups = {tuple(frozenset() for _ in range(m))}
            for c in cs:
                nxt_tups = set()
                for cur_T in cur_tups:
                    for tup in reach_tuples[c]:
                        nt = tuple(cur_T[j].union(tup[j]) for j in range(m))
                        if all(x in old_nonempty for x in nt):
                            nxt_tups.add(nt)
                cur_tups = nxt_tups
                if not cur_tups:
                    break
            if cur_tups:
                nonempty_sets.add(S)

        U_set = U_new
        remaining.remove(found_sink)

    flat_starts = []

    def gen_flat(idx, cur):
        if idx == m:
            flat_starts.append(("F", tuple(cur)))
            return
        for c in range(K):
            cur.append(frozenset([c]))
            gen_flat(idx + 1, cur)
            cur.pop()

    gen_flat(0, [])
    status, _ = explore(flat_starts, U_set, is_final=True)
    return status == "OK"


def solve_problem_a_recursive_oracle(R, E, K, m):
    """
    Exact recursive-oracle implementation matching Section 2 (Theorem 2.5):
    stores ONLY the stage order (C_1, ..., C_r) and K x K matrix CR[c][d] —
    NO stored reach_tuples[c] and NO stored nonempty_sets!
    All queries go through mutually recursive ReachTup(stage, c, T_tup) and NonEmpty(stage, S).
    """
    _, all_classes = compute_const_e_classes(E, K)
    stages = []          # list of frozenset C_1, ..., C_r (1-indexed via stages[s-1])
    U_prefix = [frozenset()]  # U_prefix[s] = C_1 U ... U C_s
    stage_of = {}        # c -> s (1..r)
    CR = {}              # c -> set of d with c ->*_{R/E} d

    # Memo caches strictly keyed by (r_cur, query) just to keep test runtime tiny while executing
    # the exact recursive oracle definitions (no stored tuple sets!).
    def graph_edges_at(stage_idx, u, U_cur, is_final):
        """
        Single-node successor oracle for H_{stage_idx}, calling ONLY stage <= stage_idx - 1!
        Returns ('DEP_OUTSIDE', None) or ('OK', set of (is_R, tgt)).
        """
        edges = set()
        if u[0] == "C0":
            c = u[1]
            for l, r in E:
                if l == C(c) and r[0] == "C":
                    edges.add((False, ("C0", r[1])))
            for l, r in R:
                if l == C(c):
                    if r[0] == "C":
                        if r[1] not in U_cur:
                            return ("DEP_OUTSIDE", None)
                        edges.add((True, ("C", r[1])))
                    else:
                        T_tup = tuple(frozenset([b[1]]) for b in r[1])
                        for bs in T_tup:
                            if not bs.issubset(U_cur):
                                return ("DEP_OUTSIDE", None)
                        edges.add((True, ("F", T_tup)))
            return ("OK", edges)
        if u[0] != "F":
            return ("OK", edges)

        S_tup = u[1]
        sub_stage = stage_idx - 1  # strictly lower stage!
        U_sub = U_cur
        # Enumerate all matching assignments {C_p} for every rule l -> r in R U E
        sub_nonempty_list = [s for s in all_nonempty_subsets(U_sub) if oracle_nonempty(sub_stage, s)]

        def match_pat_rec(pat, S_fs):
            if pat[0] == "V":
                yield {pat[1]: S_fs}
                return
            if pat[0] == "C":
                d = pat[1]
                for c in S_fs:
                    if d not in CR[c]:
                        return
                yield {}
                return
            # pat = ('F', subpats): guess C_tup = (C_1,...,C_m) of nonempty subsets of U_{max_stage-1}
            # such that for every c in S_fs, oracle_reachtup(stage_of[c], c, C_tup restricted) holds!
            max_st = 0
            for c in S_fs:
                if stage_of[c] > max_st:
                    max_st = stage_of[c]
            if max_st <= 1:
                return
            U_child = U_prefix[max_st - 1]
            child_cands = [s for s in sub_nonempty_list if s.issubset(U_child)]

            def gen_C_tup(idx, cur):
                if idx == m:
                    C_tup = tuple(cur)
                    for c in S_fs:
                        sc = stage_of[c]
                        U_sc_prev = U_prefix[sc - 1]
                        restr = tuple(C_tup[j].intersection(U_sc_prev) for j in range(m))
                        if any(len(x) == 0 for x in restr):
                            return
                        if not oracle_reachtup(sc, c, restr):
                            return

                    def match_subs(j, cur_binds):
                        if j == m:
                            yield cur_binds
                            return
                        for b in match_pat_rec(pat[1][j], C_tup[j]):
                            nb = dict(cur_binds)
                            for v, vs in b.items():
                                nb[v] = nb[v].union(vs) if v in nb else vs
                            yield from match_subs(j + 1, nb)

                    yield from match_subs(0, {})
                    return
                for cs in child_cands:
                    cur.append(cs)
                    yield from gen_C_tup(idx + 1, cur)
                    cur.pop()

            yield from gen_C_tup(0, [])

        for is_R, rules in ((True, R), (False, E)):
            for l, r in rules:
                if l[0] != "F":
                    continue

                def match_args(j, cur_binds):
                    if j == m:
                        yield cur_binds
                        return
                    for b in match_pat_rec(l[1][j], S_tup[j]):
                        nb = dict(cur_binds)
                        for v, vs in b.items():
                            nb[v] = nb[v].union(vs) if v in nb else vs
                        yield from match_args(j + 1, nb)

                for binds in match_args(0, {}):
                    ok = True
                    for vm in binds.values():
                        if not oracle_nonempty(sub_stage, vm):
                            ok = False
                            break
                    if not ok:
                        continue
                    if r[0] == "C":
                        if not is_final and r[1] not in U_cur:
                            return ("DEP_OUTSIDE", None)
                        edges.add((is_R, ("C", r[1])))
                    elif r[0] == "V":
                        edges.add((is_R, ("COLLAPSE", binds[r[1]])))
                    else:
                        T_tup = []
                        for beta in r[1]:
                            if beta[0] == "C":
                                if not is_final and beta[1] not in U_cur:
                                    return ("DEP_OUTSIDE", None)
                                T_tup.append(frozenset([beta[1]]))
                            else:
                                T_tup.append(binds[beta[1]])
                        edges.add((is_R, ("F", tuple(T_tup))))
        return ("OK", edges)

    def explore_H(stage_idx, start_nodes, U_cur, is_final):
        adj = {}
        q = []
        head = 0
        for sn in start_nodes:
            if sn not in adj:
                adj[sn] = set()
                q.append(sn)
        while head < len(q):
            u = q[head]
            head = head + 1
            st, edges = graph_edges_at(stage_idx, u, U_cur, is_final)
            if st == "DEP_OUTSIDE":
                return ("DEP_OUTSIDE", None)
            adj[u] = edges
            for _, v in edges:
                if v not in adj:
                    adj[v] = set()
                    q.append(v)
        if has_r_edge_cycle(adj):
            return ("CYCLE", None)
        return ("OK", adj)

    stage_adj_cache = {}
    ne_cache = {}
    rt_cache = {}

    def get_stage_adj(s):
        if s not in stage_adj_cache:
            starts = [("C0", c) for c in stages[s - 1]]
            st, adj = explore_H(s, starts, U_prefix[s - 1], is_final=False)
            assert st == "OK"
            stage_adj_cache[s] = adj
        return stage_adj_cache[s]

    def oracle_reachtup(s, c, T_tup):
        """Returns True iff constant c in U_s reaches some (D_1,...,D_m) with D_i <= T_tup[i]."""
        sc = stage_of[c]
        if sc <= 0:
            return False
        U_prev = U_prefix[sc - 1]
        T_r = tuple(T_tup[j].intersection(U_prev) for j in range(m))
        if any(len(x) == 0 for x in T_r):
            return False
        key = (sc, c, T_r)
        if key in rt_cache:
            return rt_cache[key]
        adj = get_stage_adj(sc)
        res = False
        # Way 1: direct ('F', D_tup) in adj with D_tup[j] <= T_r[j]
        for node in adj.keys():
            if node[0] == "F":
                D_tup = node[1]
                if all(D_tup[j].issubset(T_r[j]) for j in range(m)):
                    res = True
                    break
        # Way 2: through constant ('C', d) in adj
        if not res:
            for node in adj.keys():
                if node[0] == "C":
                    d = node[1]
                    if oracle_reachtup(stage_of[d], d, T_r):
                        res = True
                        break
        # Way 3: through ('COLLAPSE', B_x) in adj
        if not res:
            for node in adj.keys():
                if node[0] == "COLLAPSE":
                    B_x = node[1]
                    if all(oracle_reachtup(stage_of[b], b, T_r) for b in B_x):
                        res = True
                        break
        rt_cache[key] = res
        return res

    def oracle_nonempty(j, S_fs):
        """Returns True iff Reach(S_fs) != empty for S_fs <= U_j."""
        if j <= 0 or len(S_fs) == 0:
            return False
        if len(S_fs) == 1:
            return True
        key = (j, S_fs)
        if key in ne_cache:
            return ne_cache[key]
        cs = sorted(S_fs)
        # Check common constant
        inter_c = set(CR[cs[0]])
        for c in cs[1:]:
            inter_c = inter_c.intersection(CR[c])
        if inter_c:
            ne_cache[key] = True
            return True
        # Check common tuple over U_{j-1}
        if j <= 1:
            ne_cache[key] = False
            return False
        U_prev = U_prefix[j - 1]
        prev_ne = [s for s in all_nonempty_subsets(U_prev) if oracle_nonempty(j - 1, s)]
        res = False

        def search_T(idx, cur):
            nonlocal res
            if res:
                return
            if idx == m:
                T_tup = tuple(cur)
                if all(oracle_reachtup(stage_of[c], c, T_tup) for c in cs):
                    res = True
                return
            for s in prev_ne:
                cur.append(s)
                search_T(idx + 1, cur)
                cur.pop()
                if res:
                    return

        search_T(0, [])
        ne_cache[key] = res
        return res

    remaining = list(all_classes)
    while remaining:
        next_stage = len(stages) + 1
        U_prev = U_prefix[-1]
        found_sink = None
        found_adj = None
        for cls in remaining:
            starts = [("C0", c) for c in cls]
            st, adj = explore_H(next_stage, starts, U_prev, is_final=False)
            if st == "CYCLE":
                return False
            if st == "OK":
                found_sink = cls
                found_adj = adj
                break
        if found_sink is None:
            return False

        # Compute CR[c] for c in found_sink using only stage <= next_stage - 1
        c_reach = set(found_sink)
        for node in found_adj.keys():
            if node[0] == "C":
                c_reach = c_reach.union(CR[node[1]])
            elif node[0] == "COLLAPSE":
                b_list = sorted(node[1])
                inter_c = set(CR[b_list[0]])
                for b in b_list[1:]:
                    inter_c = inter_c.intersection(CR[b])
                c_reach = c_reach.union(inter_c)

        stages.append(found_sink)
        U_prefix.append(U_prev.union(found_sink))
        stage_adj_cache[next_stage] = found_adj
        for c in found_sink:
            stage_of[c] = next_stage
            CR[c] = set(c_reach)
        remaining.remove(found_sink)

    # Final check on all ground flat terms at stage = len(stages) + 1
    flat_starts = []

    def gen_flat(idx, cur):
        if idx == m:
            flat_starts.append(("F", tuple(cur)))
            return
        for c in range(K):
            cur.append(frozenset([c]))
            gen_flat(idx + 1, cur)
            cur.pop()

    gen_flat(0, [])
    st, _ = explore_H(len(stages) + 1, flat_starts, U_prefix[-1], is_final=True)
    return st == "OK"


# =============================================================================
# 6. Theorem C (Problem (c)): BFS Abstraction AND True Recursive CountAtLeast Solver
# =============================================================================

def canon_slots(slots):
    remap = {}
    next_id = {}
    out = []
    for s in slots:
        if s[0] == "C":
            out.append(s)
        else:
            _, tau, pid = s
            key = (tau, pid)
            if key not in remap:
                nid = next_id.get(tau, 0)
                remap[key] = nid
                next_id[tau] = nid + 1
            out.append(("P", tau, remap[key]))
    return ("F", tuple(out))


def match_flat_abs(lhs, slots):
    if lhs[0] != "F":
        return None
    subst = {}
    for p, s in zip(lhs[1], slots):
        if p[0] == "C":
            if s != p:
                return None
        else:
            v = p[1]
            if v in subst:
                if subst[v] != s:
                    return None
            else:
                subst[v] = s
    return subst


def apply_flat_abs(rhs, subst):
    if rhs[0] == "C":
        return ("C", rhs[1])
    if rhs[0] == "V":
        s = subst[rhs[1]]
        if s[0] == "C":
            return ("C", s[1])
        return ("COLLAPSE", s[1])
    slots = []
    for b in rhs[1]:
        if b[0] == "C":
            slots.append(b)
        else:
            slots.append(subst[b[1]])
    return canon_slots(slots)


def count_type_pebbles(slots, tau):
    return len({s[2] for s in slots if s[0] == "P" and s[1] == tau})


def pat_sort_key(pat):
    # Deterministic total order on canonical abstract patterns ('F', slots)
    out = []
    for s in pat[1]:
        if s[0] == "C":
            out.append((0, s[1], (), 0))
        else:
            out.append((1, 0, tuple(sorted(s[1])), s[2]))
    return tuple(out)


def solve_problem_c_bfs(R, E, K, m):
    B = m + m
    e_class, all_classes = compute_const_e_classes(E, K)
    const_lhs = {l[1] for (l, r) in R if l[0] == "C"}
    const_is_nf = {c: (not any(d in const_lhs for d in e_class[c])) for c in range(K)}

    # Enforce (A3) on flat R modulo E
    R_eff = []
    for l, r in R:
        if l[0] == "F":
            if any(a[0] == "C" and not const_is_nf[a[1]] for a in l[1]):
                continue
        R_eff.append((l, r))
    R = R_eff

    nf_classes = [cls for cls in all_classes if const_is_nf[min(cls)]]
    red_classes = [cls for cls in all_classes if not const_is_nf[min(cls)]]

    U_set = frozenset()
    cr_any = {}
    cr_plus = {}
    N_U = {}
    for cls in nf_classes:
        U_set = U_set.union(cls)
        for c in cls:
            cr_any[c] = set(cls)
            cr_plus[c] = set()

    def explore_G(start_nodes, U_cur, N_cur, crp_cur, is_final=False):
        adj = {}
        q = []
        head = 0
        for sn in start_nodes:
            if sn not in adj:
                adj[sn] = set()
                q.append(sn)
        while head < len(q):
            u = q[head]
            head = head + 1
            edges = set()
            if u[0] == "C0":
                c = u[1]
                for d in e_class[c]:
                    if d != c:
                        edges.add((False, ("C0", d)))
                for l, r in R:
                    if l == C(c):
                        if r[0] == "C":
                            if not is_final and r[1] not in U_cur:
                                return ("DEP_OUTSIDE", None)
                            edges.add((True, ("C", r[1])))
                        else:
                            if not is_final:
                                for s in r[1]:
                                    if s[1] not in U_cur:
                                        return ("DEP_OUTSIDE", None)
                            edges.add((True, canon_slots(r[1])))
            elif u[0] == "F":
                slots = u[1]
                for l, r in E:
                    if l[0] != "F":
                        continue
                    sub = match_flat_abs(l, slots)
                    if sub is not None:
                        tgt = apply_flat_abs(r, sub)
                        if not is_final and tgt[0] == "F":
                            for s in tgt[1]:
                                if s[0] == "C" and s[1] not in U_cur:
                                    return ("DEP_OUTSIDE", None)
                        edges.add((False, tgt))
                all_nf = True
                for i, s in enumerate(slots):
                    if s[0] == "C":
                        a = s[1]
                        for a2 in e_class[a]:
                            if a2 != a:
                                edges.add((False, canon_slots(slots[:i] + (C(a2),) + slots[i + 1:])))
                        if not const_is_nf[a]:
                            all_nf = False
                            for d in crp_cur[a]:
                                edges.add((True, canon_slots(slots[:i] + (C(d),) + slots[i + 1:])))
                            seen_p = set()
                            for s2 in slots:
                                if s2[0] == "P" and (a in s2[1]) and s2 not in seen_p:
                                    seen_p.add(s2)
                                    edges.add((True, canon_slots(slots[:i] + (s2,) + slots[i + 1:])))
                            for tau, cnt in N_cur.items():
                                if a in tau:
                                    cur_cnt = count_type_pebbles(slots, tau)
                                    if cur_cnt < cnt:
                                        edges.add((True, canon_slots(slots[:i] + (("P", tau, cur_cnt),) + slots[i + 1:])))
                if all_nf:
                    for l, r in R:
                        if l[0] != "F":
                            continue
                        sub = match_flat_abs(l, slots)
                        if sub is not None:
                            tgt = apply_flat_abs(r, sub)
                            if not is_final:
                                if tgt[0] == "C" and tgt[1] not in U_cur:
                                    return ("DEP_OUTSIDE", None)
                                if tgt[0] == "F":
                                    for s in tgt[1]:
                                        if s[0] == "C" and s[1] not in U_cur:
                                            return ("DEP_OUTSIDE", None)
                            edges.add((True, tgt))
            adj[u] = edges
            for _, v in edges:
                if v not in adj:
                    adj[v] = set()
                    q.append(v)
        if has_r_edge_cycle(adj):
            return ("CYCLE", None)
        return ("OK", adj)

    def full_reach_G(C_start, N_cur, crp_cur):
        seen = set()
        q = []
        head = 0
        for c in C_start:
            nd = ("C", c)
            seen.add(nd)
            q.append(nd)
        dir_F = set()
        coll_taus = set()
        while head < len(q):
            u = q[head]
            head = head + 1
            nxts = []
            if u[0] == "C":
                c = u[1]
                for d in e_class[c]:
                    nxts.append(("C", d))
                for l, r in R:
                    if l == C(c):
                        if r[0] == "C":
                            nxts.append(("C", r[1]))
                        else:
                            nxts.append(canon_slots(r[1]))
            elif u[0] == "F":
                dir_F.add(u)
                slots = u[1]
                for l, r in E:
                    if l[0] != "F":
                        continue
                    sub = match_flat_abs(l, slots)
                    if sub is not None:
                        nxts.append(apply_flat_abs(r, sub))
                all_nf = True
                for i, s in enumerate(slots):
                    if s[0] == "C":
                        a = s[1]
                        for a2 in e_class[a]:
                            if a2 != a:
                                nxts.append(canon_slots(slots[:i] + (C(a2),) + slots[i + 1:]))
                        if not const_is_nf[a]:
                            all_nf = False
                            for d in crp_cur[a]:
                                nxts.append(canon_slots(slots[:i] + (C(d),) + slots[i + 1:]))
                            seen_p = set()
                            for s2 in slots:
                                if s2[0] == "P" and (a in s2[1]) and s2 not in seen_p:
                                    seen_p.add(s2)
                                    nxts.append(canon_slots(slots[:i] + (s2,) + slots[i + 1:]))
                            for tau, cnt in N_cur.items():
                                if a in tau:
                                    cur_cnt = count_type_pebbles(slots, tau)
                                    if cur_cnt < cnt:
                                        nxts.append(canon_slots(slots[:i] + (("P", tau, cur_cnt),) + slots[i + 1:]))
                if all_nf:
                    for l, r in R:
                        if l[0] != "F":
                            continue
                        sub = match_flat_abs(l, slots)
                        if sub is not None:
                            nxts.append(apply_flat_abs(r, sub))
            elif u[0] == "COLLAPSE":
                coll_taus.add(u[1])
            for v in nxts:
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        return dir_F, coll_taus

    def e_orbit_pat(pat):
        seen = {pat}
        q = [pat]
        head = 0
        while head < len(q):
            u = q[head]
            head = head + 1
            slots = u[1]
            for l, r in E:
                if l[0] != "F":
                    continue
                sub = match_flat_abs(l, slots)
                if sub is not None:
                    tgt = apply_flat_abs(r, sub)
                    if tgt[0] == "F" and tgt not in seen:
                        seen.add(tgt)
                        q.append(tgt)
            for i, s in enumerate(slots):
                if s[0] == "C":
                    for a2 in e_class[s[1]]:
                        if a2 != s[1]:
                            nxt = canon_slots(slots[:i] + (C(a2),) + slots[i + 1:])
                            if nxt not in seen:
                                seen.add(nxt)
                                q.append(nxt)
        return frozenset(seen)

    def is_orbit_nf(orb):
        for u in orb:
            slots = u[1]
            for s in slots:
                if s[0] == "C" and not const_is_nf[s[1]]:
                    return False
            for l, r in R:
                if l[0] == "F" and match_flat_abs(l, slots) is not None:
                    return False
        return True

    def count_concrete_orbits(rep_pat, N_cur):
        slots = rep_pat[1]
        peb_by_tau = {}
        for s in slots:
            if s[0] == "P":
                peb_by_tau.setdefault(s[1], set()).add(s[2])
        for tau, pids in peb_by_tau.items():
            if N_cur.get(tau, 0) < len(pids):
                return 0
        for tau, pids in peb_by_tau.items():
            if len(pids) >= 1 and N_cur[tau] >= B:
                return B
        tau_list = sorted(peb_by_tau.keys(), key=lambda t: tuple(sorted(t)))
        assignments = [{}]
        for tau in tau_list:
            pids = sorted(peb_by_tau[tau])
            n_t = N_cur[tau]
            new_ass = []

            def gen_inj(idx, used, cur_map):
                if idx == len(pids):
                    for a in assignments:
                        na = dict(a)
                        na.update(cur_map)
                        new_ass.append(na)
                    return
                for tok in range(n_t):
                    if tok not in used:
                        used.add(tok)
                        cur_map[(tau, pids[idx])] = ("T", tau, tok)
                        gen_inj(idx + 1, used, cur_map)
                        del cur_map[(tau, pids[idx])]
                        used.remove(tok)

            gen_inj(0, set(), {})
            assignments = new_ass

        visited = set()
        orbits = 0
        for a in assignments:
            ctup = tuple(s if s[0] == "C" else a[(s[1], s[2])] for s in slots)
            if ctup in visited:
                continue
            orbits = orbits + 1
            if orbits >= B:
                return B
            q = [ctup]
            head = 0
            visited.add(ctup)
            while head < len(q):
                cur = q[head]
                head = head + 1
                for l, r in E:
                    if l[0] != "F":
                        continue
                    sub = match_flat_abs(l, cur)
                    if sub is not None and r[0] == "F":
                        nxt = tuple(b if b[0] == "C" else sub[b[1]] for b in r[1])
                        if nxt not in visited:
                            visited.add(nxt)
                            q.append(nxt)
                for i, s in enumerate(cur):
                    if s[0] == "C":
                        for a2 in e_class[s[1]]:
                            if a2 != s[1]:
                                nxt = cur[:i] + (C(a2),) + cur[i + 1:]
                                if nxt not in visited:
                                    visited.add(nxt)
                                    q.append(nxt)
        return orbits

    remaining = list(red_classes)
    stage_records = []
    while remaining:
        found_C = None
        found_adj = None
        for cls in remaining:
            starts = [("C0", c) for c in cls]
            st, adj = explore_G(starts, U_set, N_U, cr_plus, is_final=False)
            if st == "CYCLE":
                return False
            if st == "OK":
                found_C = cls
                found_adj = adj
                break
        if found_C is None:
            return False

        c_plus = set()
        for node in found_adj.keys():
            if node[0] == "C":
                c_plus = c_plus.union(cr_any[node[1]])
        c_any = set(found_C).union(c_plus)

        U_old = U_set
        N_old = dict(N_U)
        crp_old = {c: set(v) for c, v in cr_plus.items()}
        U_new = U_old.union(found_C)
        for c in found_C:
            cr_any[c] = set(c_any)
            cr_plus[c] = set(c_plus)
        stage_records.append((found_C, U_old, N_old, crp_old))

        all_irred_orbs = set()
        direct_per_stage = []
        coll_per_stage = []
        for C_j, U_prev, N_prev, crp_prev in stage_records:
            dF, _ = full_reach_G(C_j, N_old, crp_old)
            direct_per_stage.append(dF)
            for pat in dF:
                orb = e_orbit_pat(pat)
                if is_orbit_nf(orb):
                    all_irred_orbs.add(orb)
            _, ct = full_reach_G(C_j, N_prev, crp_prev)
            coll_per_stage.append(ct)

        N_new = {}
        for orb in all_irred_orbs:
            rep = min(orb, key=pat_sort_key)
            mult = count_concrete_orbits(rep, N_old)
            if mult == 0:
                continue
            T_cur = frozenset()
            for idx_j, (C_j, U_prev, _, _) in enumerate(stage_records):
                reached = bool(orb.intersection(direct_per_stage[idx_j]))
                if (not reached) and (T_cur.intersection(U_prev) in coll_per_stage[idx_j]):
                    reached = True
                if reached:
                    T_cur = T_cur.union(C_j)
            if T_cur:
                tot = N_new.get(T_cur, 0) + mult
                N_new[T_cur] = B if tot > B else tot

        U_set = U_new
        N_U = N_new
        remaining.remove(found_C)

    flat_starts = []

    def gen_flat(idx, cur):
        if idx == m:
            flat_starts.append(canon_slots(cur))
            return
        for c in range(K):
            cur.append(C(c))
            gen_flat(idx + 1, cur)
            cur.pop()

    gen_flat(0, [])
    st, _ = explore_G(flat_starts, U_set, N_U, cr_plus, is_final=True)
    return st == "OK"


def solve_problem_c_recursive_oracle(R, E, K, m):
    """
    Exact recursive-oracle CountAtLeast(j, tau, k) implementation matching Section 3 (Theorem 3.5):
    stores ONLY the stage list (C_1, ..., C_r) and K x K matrices cr_any, cr_plus —
    NO stored N_U tables!
    """
    B = m + m
    e_class, all_classes = compute_const_e_classes(E, K)
    const_lhs = {l[1] for (l, r) in R if l[0] == "C"}
    const_is_nf = {c: (not any(d in const_lhs for d in e_class[c])) for c in range(K)}

    R_eff = []
    for l, r in R:
        if l[0] == "F":
            if any(a[0] == "C" and not const_is_nf[a[1]] for a in l[1]):
                continue
        R_eff.append((l, r))
    R = R_eff

    nf_classes = [cls for cls in all_classes if const_is_nf[min(cls)]]
    red_classes = [cls for cls in all_classes if not const_is_nf[min(cls)]]

    U_0 = frozenset()
    cr_any = {}
    cr_plus = {}
    for cls in nf_classes:
        U_0 = U_0.union(cls)
        for c in cls:
            cr_any[c] = set(cls)
            cr_plus[c] = set()

    stages = []          # C_1, ..., C_r (reducible classes)
    U_prefix = [U_0]     # U_prefix[j] = U_0 U C_1 U ... U C_j
    cal_cache = {}       # memoize CountAtLeast(j, tau, k) (never stores tables across stages)

    def e_orbit_pat(pat):
        seen = {pat}
        q = [pat]
        head = 0
        while head < len(q):
            u = q[head]
            head = head + 1
            slots = u[1]
            for l, r in E:
                if l[0] != "F":
                    continue
                sub = match_flat_abs(l, slots)
                if sub is not None:
                    tgt = apply_flat_abs(r, sub)
                    if tgt[0] == "F" and tgt not in seen:
                        seen.add(tgt)
                        q.append(tgt)
            for i, s in enumerate(slots):
                if s[0] == "C":
                    for a2 in e_class[s[1]]:
                        if a2 != s[1]:
                            nxt = canon_slots(slots[:i] + (C(a2),) + slots[i + 1:])
                            if nxt not in seen:
                                seen.add(nxt)
                                q.append(nxt)
        return frozenset(seen)

    def is_orbit_nf(orb):
        for u in orb:
            slots = u[1]
            for s in slots:
                if s[0] == "C" and not const_is_nf[s[1]]:
                    return False
            for l, r in R:
                if l[0] == "F" and match_flat_abs(l, slots) is not None:
                    return False
        return True

    def explore_stage_G(j_prev, start_nodes, expand_const, is_final):
        """
        Explore G(U_{j_prev}, N_{j_prev}) where pebble validity queries ONLY oracle_count_at_least(j_prev, tau, t)!
        """
        U_cur = U_prefix[j_prev]
        cand_taus = all_nonempty_subsets(U_cur)
        adj = {}
        q = []
        head = 0
        for sn in start_nodes:
            if sn not in adj:
                adj[sn] = set()
                q.append(sn)
        while head < len(q):
            u = q[head]
            head = head + 1
            edges = set()
            if u[0] == "C0" or (expand_const and u[0] == "C"):
                c = u[1]
                tag = u[0]
                for d in e_class[c]:
                    if d != c:
                        edges.add((False, (tag, d)))
                for l, r in R:
                    if l == C(c):
                        if r[0] == "C":
                            if not is_final and not expand_const and r[1] not in U_cur:
                                return ("DEP_OUTSIDE", None)
                            edges.add((True, ("C", r[1])))
                        else:
                            if not is_final and not expand_const:
                                for s in r[1]:
                                    if s[1] not in U_cur:
                                        return ("DEP_OUTSIDE", None)
                            edges.add((True, canon_slots(r[1])))
            elif u[0] == "F":
                slots = u[1]
                for l, r in E:
                    if l[0] != "F":
                        continue
                    sub = match_flat_abs(l, slots)
                    if sub is not None:
                        tgt = apply_flat_abs(r, sub)
                        if not is_final and not expand_const and tgt[0] == "F":
                            for s in tgt[1]:
                                if s[0] == "C" and s[1] not in U_cur:
                                    return ("DEP_OUTSIDE", None)
                        edges.add((False, tgt))
                all_nf = True
                for i, s in enumerate(slots):
                    if s[0] == "C":
                        a = s[1]
                        for a2 in e_class[a]:
                            if a2 != a:
                                edges.add((False, canon_slots(slots[:i] + (C(a2),) + slots[i + 1:])))
                        if not const_is_nf[a]:
                            all_nf = False
                            for d in cr_plus[a]:
                                edges.add((True, canon_slots(slots[:i] + (C(d),) + slots[i + 1:])))
                            seen_p = set()
                            for s2 in slots:
                                if s2[0] == "P" and (a in s2[1]) and s2 not in seen_p:
                                    seen_p.add(s2)
                                    edges.add((True, canon_slots(slots[:i] + (s2,) + slots[i + 1:])))
                            for tau in cand_taus:
                                if a in tau:
                                    cur_cnt = count_type_pebbles(slots, tau)
                                    if oracle_count_at_least(j_prev, tau, cur_cnt + 1):
                                        edges.add((True, canon_slots(slots[:i] + (("P", tau, cur_cnt),) + slots[i + 1:])))
                if all_nf:
                    for l, r in R:
                        if l[0] != "F":
                            continue
                        sub = match_flat_abs(l, slots)
                        if sub is not None:
                            tgt = apply_flat_abs(r, sub)
                            if not is_final and not expand_const:
                                if tgt[0] == "C" and tgt[1] not in U_cur:
                                    return ("DEP_OUTSIDE", None)
                                if tgt[0] == "F":
                                    for s in tgt[1]:
                                        if s[0] == "C" and s[1] not in U_cur:
                                            return ("DEP_OUTSIDE", None)
                            edges.add((True, tgt))
            adj[u] = edges
            for _, v in edges:
                if v not in adj:
                    adj[v] = set()
                    q.append(v)
        if not expand_const and has_r_edge_cycle(adj):
            return ("CYCLE", None)
        return ("OK", adj)

    def count_orbits_rec(j_prev, rep_pat):
        slots = rep_pat[1]
        peb_by_tau = {}
        for s in slots:
            if s[0] == "P":
                peb_by_tau.setdefault(s[1], set()).add(s[2])
        for tau, pids in peb_by_tau.items():
            if not oracle_count_at_least(j_prev, tau, len(pids)):
                return 0
        for tau, pids in peb_by_tau.items():
            if len(pids) >= 1 and oracle_count_at_least(j_prev, tau, B):
                return B
        exact_n = {}
        for tau in peb_by_tau.keys():
            cnt = 0
            for t in range(1, B):
                if oracle_count_at_least(j_prev, tau, t):
                    cnt = t
                else:
                    break
            exact_n[tau] = cnt
        tau_list = sorted(peb_by_tau.keys(), key=lambda t: tuple(sorted(t)))
        assignments = [{}]
        for tau in tau_list:
            pids = sorted(peb_by_tau[tau])
            n_t = exact_n[tau]
            new_ass = []

            def gen_inj(idx, used, cur_map):
                if idx == len(pids):
                    for a in assignments:
                        na = dict(a)
                        na.update(cur_map)
                        new_ass.append(na)
                    return
                for tok in range(n_t):
                    if tok not in used:
                        used.add(tok)
                        cur_map[(tau, pids[idx])] = ("T", tau, tok)
                        gen_inj(idx + 1, used, cur_map)
                        del cur_map[(tau, pids[idx])]
                        used.remove(tok)

            gen_inj(0, set(), {})
            assignments = new_ass
        visited = set()
        orbits = 0
        for a in assignments:
            ctup = tuple(s if s[0] == "C" else a[(s[1], s[2])] for s in slots)
            if ctup in visited:
                continue
            orbits = orbits + 1
            if orbits >= B:
                return B
            q = [ctup]
            head = 0
            visited.add(ctup)
            while head < len(q):
                cur = q[head]
                head = head + 1
                for l, r in E:
                    if l[0] != "F":
                        continue
                    sub = match_flat_abs(l, cur)
                    if sub is not None and r[0] == "F":
                        nxt = tuple(b if b[0] == "C" else sub[b[1]] for b in r[1])
                        if nxt not in visited:
                            visited.add(nxt)
                            q.append(nxt)
                for i, s in enumerate(cur):
                    if s[0] == "C":
                        for a2 in e_class[s[1]]:
                            if a2 != s[1]:
                                nxt = cur[:i] + (C(a2),) + cur[i + 1:]
                                if nxt not in visited:
                                    visited.add(nxt)
                                    q.append(nxt)
        return orbits

    full_reach_cache = {}

    def get_full_reach(j_env, stage_i):
        key = (j_env, stage_i)
        if key not in full_reach_cache:
            starts = [("C", c) for c in stages[stage_i - 1]]
            _, adj = explore_stage_G(j_env, starts, expand_const=True, is_final=False)
            dF = {nd for nd in adj.keys() if nd[0] == "F"}
            ct = {nd[1] for nd in adj.keys() if nd[0] == "COLLAPSE"}
            full_reach_cache[key] = (dF, ct)
        return full_reach_cache[key]

    def oracle_count_at_least(j, tau, k):
        if j <= 0 or k > B:
            return False
        if k <= 0:
            return True
        key = (j, tau, k)
        if key in cal_cache:
            return cal_cache[key]
        # Collect all canonical irreducible orbits over U_{j-1} reachable from stages 1..j
        all_orbs = set()
        for i in range(1, j + 1):
            dF, _ = get_full_reach(j - 1, i)
            for pat in dF:
                orb = e_orbit_pat(pat)
                if is_orbit_nf(orb):
                    all_orbs.add(orb)
        total = 0
        for orb in all_orbs:
            rep = min(orb, key=pat_sort_key)
            # Compute ExactType(j, rep) via sequential loop i = 1..j
            T_cur = frozenset()
            for i in range(1, j + 1):
                dF_i, _ = get_full_reach(j - 1, i)
                reached = bool(orb.intersection(dF_i))
                if not reached:
                    _, ct_i = get_full_reach(i - 1, i)
                    if T_cur.intersection(U_prefix[i - 1]) in ct_i:
                        reached = True
                if reached:
                    T_cur = T_cur.union(stages[i - 1])
            if T_cur == tau:
                mult = count_orbits_rec(j - 1, rep)
                total = total + mult
                if total >= k:
                    cal_cache[key] = True
                    return True
        cal_cache[key] = False
        return False

    remaining = list(red_classes)
    while remaining:
        j_prev = len(stages)
        found_C = None
        found_adj = None
        for cls in remaining:
            starts = [("C0", c) for c in cls]
            st, adj = explore_stage_G(j_prev, starts, expand_const=False, is_final=False)
            if st == "CYCLE":
                return False
            if st == "OK":
                found_C = cls
                found_adj = adj
                break
        if found_C is None:
            return False

        c_plus = set()
        for node in found_adj.keys():
            if node[0] == "C":
                c_plus = c_plus.union(cr_any[node[1]])
        c_any = set(found_C).union(c_plus)
        for c in found_C:
            cr_any[c] = set(c_any)
            cr_plus[c] = set(c_plus)
        stages.append(found_C)
        U_prefix.append(U_prefix[-1].union(found_C))
        remaining.remove(found_C)

    flat_starts = []

    def gen_flat(idx, cur):
        if idx == m:
            flat_starts.append(canon_slots(cur))
            return
        for c in range(K):
            cur.append(C(c))
            gen_flat(idx + 1, cur)
            cur.pop()

    gen_flat(0, [])
    st, _ = explore_stage_G(len(stages), flat_starts, expand_const=False, is_final=True)
    return st == "OK"


# =============================================================================
# 7. Random TRS Generators (Pure-Integer DetRng)
# =============================================================================

def random_rfrl_trs(rng, K, m, max_lhs_h, num_rules, with_E):
    vars_pool = ["x", "y", "z"]

    def rand_lhs(max_h, must_nonvar):
        if max_h == 0:
            if must_nonvar or rng.randrange(2) == 0:
                return C(rng.randrange(K))
            return V(rng.choice(vars_pool))
        r = rng.randrange(20)
        if (not must_nonvar) and r < 7:
            return V(rng.choice(vars_pool))
        if r < 11:
            return C(rng.randrange(K))
        return ("F", tuple(rand_lhs(max_h - 1, False) for _ in range(m)))

    def get_vars(t):
        if t[0] == "V":
            return {t[1]}
        if t[0] == "C":
            return set()
        s = set()
        for c in t[1]:
            s = s.union(get_vars(c))
        return s

    R = []
    for _ in range(num_rules):
        l = rand_lhs(max_lhs_h, True)
        vs = sorted(get_vars(l))
        kind = rng.randrange(20)
        if kind < 6:
            r = C(rng.randrange(K))
        elif kind < 9 and vs:
            r = V(rng.choice(vs))
        else:
            avail = list(vs)
            rng.shuffle(avail)
            args = []
            for _j in range(m):
                if avail and rng.randrange(5) < 3:
                    args.append(V(avail.pop()))
                else:
                    args.append(C(rng.randrange(K)))
            r = ("F", tuple(args))
        R.append((l, r))

    E = []
    if with_E:
        n_eq = rng.randrange(3)
        for _ in range(n_eq):
            if rng.randrange(5) < 2:
                a = rng.randrange(K)
                b = rng.randrange(K)
                if a != b:
                    E.append((C(a), C(b)))
                    E.append((C(b), C(a)))
            elif m == 2:
                if rng.randrange(2) == 0:
                    l = F(V("x"), V("y"))
                    r = F(V("y"), V("x"))
                    E.append((l, r))
                    E.append((r, l))
                else:
                    a = rng.randrange(K)
                    b = rng.randrange(K)
                    if a != b:
                        l = F(C(a), V("x"))
                        r = F(C(b), V("x"))
                        E.append((l, r))
                        E.append((r, l))
            elif m == 3:
                if rng.randrange(2) == 0:
                    l = F(V("x"), V("y"), V("z"))
                    r = F(V("y"), V("z"), V("x"))
                    E.append((l, r))
                    E.append((r, l))
                else:
                    a = rng.randrange(K)
                    b = rng.randrange(K)
                    if a != b:
                        l = F(C(a), V("x"), V("y"))
                        r = F(C(b), V("y"), V("x"))
                        E.append((l, r))
                        E.append((r, l))
    return R, E


def random_flat_trs(rng, K, m, num_rules, with_E):
    vars_pool = ["x", "y"]

    def rand_flat(must_nonvar, allowed_vars):
        if rng.randrange(20) < 7:
            return C(rng.randrange(K))
        if (not must_nonvar) and allowed_vars and rng.randrange(5) == 0:
            return V(rng.choice(allowed_vars))
        args = []
        for _ in range(m):
            if allowed_vars is None:
                if rng.randrange(20) < 11:
                    args.append(V(rng.choice(vars_pool)))
                else:
                    args.append(C(rng.randrange(K)))
            else:
                if allowed_vars and rng.randrange(5) < 3:
                    args.append(V(rng.choice(allowed_vars)))
                else:
                    args.append(C(rng.randrange(K)))
        return ("F", tuple(args))

    def get_vars(t):
        if t[0] == "V":
            return {t[1]}
        if t[0] == "C":
            return set()
        s = set()
        for c in t[1]:
            s = s.union(get_vars(c))
        return s

    R = []
    for _ in range(num_rules):
        l = rand_flat(True, None)
        vs = sorted(get_vars(l))
        r = rand_flat(False, vs)
        R.append((l, r))

    E = []
    if with_E:
        n_eq = rng.randrange(3)
        for _ in range(n_eq):
            if rng.randrange(5) < 2:
                a = rng.randrange(K)
                b = rng.randrange(K)
                if a != b:
                    E.append((C(a), C(b)))
                    E.append((C(b), C(a)))
            elif m == 2:
                if rng.randrange(2) == 0:
                    l = F(V("x"), V("y"))
                    r = F(V("y"), V("x"))
                    E.append((l, r))
                    E.append((r, l))
                else:
                    a = rng.randrange(K)
                    b = rng.randrange(K)
                    if a != b:
                        l = F(C(a), V("x"))
                        r = F(C(b), V("x"))
                        E.append((l, r))
                        E.append((r, l))
            elif m == 3:
                if rng.randrange(2) == 0:
                    l = F(V("x"), V("y"), V("z"))
                    r = F(V("y"), V("z"), V("x"))
                    E.append((l, r))
                    E.append((r, l))
                else:
                    a = rng.randrange(K)
                    b = rng.randrange(K)
                    if a != b:
                        l = F(C(a), V("x"), V("y"))
                        r = F(C(b), V("y"), V("x"))
                        E.append((l, r))
                        E.append((r, l))
    return R, E


# =============================================================================
# 8. Test Suites
# =============================================================================

def verify_cap_lemma():
    tab = binomial_table(24)
    checked = 0
    for m in range(1, 13):
        B = m + m
        for k in range(1, m + 1):
            assert tab[B][k] >= B, (m, k, tab[B][k])
            checked = checked + 1
    return checked


def verify_e_aware_step_a():
    # Demonstrate exact E-aware step a) on E = {f(x, y) <-> f(y, x)}:
    # Original shallow R: g(f(a, b)) -> d, k(f(b, a)) -> e (encoded via 3-ary f with tags)
    # Tags: 0=a, 1=b, 2=d, 3=e, 4=tag_f, 5=tag_g, 6=tag_k, 7=fresh_c1, 8=fresh_c2
    # Note: f(x, y, 4) <-> f(y, x, 4)
    E = [(F(V("x"), V("y"), C(4)), F(V("y"), V("x"), C(4)))]
    R_orig = [
        (F(F(C(0), C(1), C(4)), C(2), C(5)), C(2)),   # g(f(a,b)) -> d
        (F(F(C(1), C(0), C(4)), C(2), C(6)), C(3)),   # k(f(b,a)) -> e
    ]
    # Naive distinct constants c1=7, c2=8:
    R_naive = [
        (F(C(0), C(1), C(4)), C(7)),
        (F(C(1), C(0), C(4)), C(8)),
        (F(C(7), C(2), C(5)), C(2)),
        (F(C(8), C(2), C(6)), C(3)),
    ]
    # E-aware single constant c1=7 for E-class {f(a,b), f(b,a)}:
    R_eaware = [
        (F(C(0), C(1), C(4)), C(7)),
        (F(C(7), C(2), C(5)), C(2)),
        (F(C(7), C(2), C(6)), C(3)),
    ]
    # Check term w = k(c1) = f(7, 2, 6):
    # NF_{7 -> f(a,b)}(w) = k(f(a,b)) is R_orig/E-REDUCIBLE!
    w_orig = F(F(C(0), C(1), C(4)), C(2), C(6))
    w_flat = F(C(7), C(2), C(6))
    assert not is_re_normal_form(w_orig, R_orig, E, {})
    assert is_re_normal_form(w_flat, R_naive, E, {})       # naive breaks NF preservation!
    assert not is_re_normal_form(w_flat, R_eaware, E, {})  # E-aware preserves reducibility!
    return True


def verify_thm71_automata_instances():
    # Encode Barguno et al. Theorem 7.1 flat right-linear TRS for 2 small 2-state DFAs
    # over {a, b} with N = 1 (binary trees of height <= 1, words of length <= 2):
    # Instance 1 (intersecting): A1 accepts "ab", A2 accepts "ab" -> NON-TERMINATING (general & innermost)
    # Instance 2 (disjoint): A1 accepts "aa", A2 accepts "bb" -> TERMINATING (general & innermost)
    # Single 3-ary symbol f(x, y, tag): tag_f=0 (pair), tag_h=1 (eq check)
    # Constants: 0=tag_f, 1=tag_h, 2=a, 3=b, 4=c_start, 5=c1, 6=c2
    # A1(ab): c1 -> f(a, b, 0)
    # A2(ab): c2 -> f(a, b, 0)
    R_inter = [
        (C(4), F(C(5), C(6), C(1))),
        (F(V("x"), V("x"), C(1)), C(4)),
        (C(5), F(C(2), C(3), C(0))),
        (C(6), F(C(2), C(3), C(0))),
    ]
    R_disj = [
        (C(4), F(C(5), C(6), C(1))),
        (F(V("x"), V("x"), C(1)), C(4)),
        (C(5), F(C(2), C(2), C(0))),
        (C(6), F(C(3), C(3), C(0))),
    ]
    assert solve_problem_a_bfs(R_inter, [], 7, 3) is False
    assert solve_problem_a_recursive_oracle(R_inter, [], 7, 3) is False
    assert solve_problem_c_bfs(R_inter, [], 7, 3) is False
    assert solve_problem_c_recursive_oracle(R_inter, [], 7, 3) is False

    assert solve_problem_a_bfs(R_disj, [], 7, 3) is True
    assert solve_problem_a_recursive_oracle(R_disj, [], 7, 3) is True
    assert solve_problem_c_bfs(R_disj, [], 7, 3) is True
    assert solve_problem_c_recursive_oracle(R_disj, [], 7, 3) is True
    return 2


def verify_handcrafted_a():
    cases = [
        # 1. Unpack-and-merge near-cycle (terminating)
        ("unpack_merge_term", [
            (C(0), F(C(1), C(2), C(3))),
            (C(0), C(2)),
            (C(1), C(2)),
            (F(F(V("x"), C(2), C(3)), V("y"), C(4)), F(V("x"), C(0), C(5))),
            (F(V("x"), V("x"), C(5)), F(V("x"), C(2), C(4))),
        ], [], 6, 3, True),
        # 2. Unpack-and-merge with self-cycle on c1 (non-terminating)
        ("unpack_merge_nonterm", [
            (C(0), F(C(1), C(2), C(3))),
            (C(0), C(2)),
            (C(1), C(2)),
            (C(1), F(C(1), C(2), C(3))),
            (F(F(V("x"), C(2), C(3)), V("y"), C(4)), F(V("x"), C(0), C(5))),
            (F(V("x"), V("x"), C(5)), F(V("x"), C(2), C(4))),
        ], [], 6, 3, False),
        # 3. Depth-2 E-step cycle (non-terminating)
        ("depth2_E_cycle", [
            (C(0), F(C(1), C(2))),
            (F(F(C(2), C(1)), C(3)), F(C(0), C(3))),
        ], [(F(V("x"), V("y")), F(V("y"), V("x")))], 4, 2, False),
        # 4. Same without E (terminating)
        ("depth2_noE_term", [
            (C(0), F(C(1), C(2))),
            (F(F(C(2), C(1)), C(3)), F(C(0), C(3))),
        ], [], 4, 2, True),
        # 5. Height-3 non-left-linear LHS + collapsing (non-terminating)
        ("height3_nll_collapse_nonterm", [
            (C(0), F(C(1), C(2))),
            (C(1), F(C(2), C(3))),
            (C(2), C(3)),
            (F(F(V("x"), V("y")), V("y")), V("x")),
            (F(F(F(V("x"), V("x")), V("y")), V("z")), F(C(0), C(1))),
        ], [], 4, 2, False),
        # 6. Height-3 non-left-linear LHS + collapsing (terminating)
        ("height3_nll_collapse_term", [
            (C(0), F(C(1), C(2))),
            (C(1), F(C(2), C(3))),
            (C(2), C(4)),
            (F(F(V("x"), V("y")), V("y")), V("x")),
            (F(F(F(V("x"), V("x")), V("y")), V("z")), F(C(0), C(1))),
        ], [], 5, 2, True),
        # 7. Constant-swapping E-hijack (non-terminating)
        ("E_hijack_general_nonterm", [
            (C(0), C(1)), (C(1), C(2)), (F(C(3), C(2)), F(C(0), C(2))),
        ], [
            (F(C(1), V("x")), F(C(3), V("x"))),
            (F(C(3), V("x")), F(C(1), V("x"))),
        ], 4, 2, False),
        # 8. Collapsing rule feeding non-left-linear cycle (non-terminating)
        ("collapse_into_cycle_nonterm", [
            (C(0), F(C(1), C(2))),
            (F(V("x"), C(2)), V("x")),
            (C(1), F(C(3), C(3))),
            (F(V("x"), V("x")), F(C(0), C(0))),
        ], [], 4, 2, False),
    ]
    for name, R, E, K, m, expected in cases:
        ans_bfs = solve_problem_a_bfs(R, E, K, m)
        assert ans_bfs == expected, (name, ans_bfs, expected)
        if K <= 5 and m == 2:
            ans_rec = solve_problem_a_recursive_oracle(R, E, K, m)
            assert ans_rec == expected, (name, "rec", ans_rec, expected)
        conc, lim = concrete_terminating_from(all_ground_flat_terms(K, m), R, E, K, innermost=False, max_terms=1200)
        if not lim:
            assert conc == expected, (name, "conc", conc, expected)
    return len(cases)


def verify_handcrafted_c():
    E_swap = [(F(V("x"), V("y"), V("z")), F(V("y"), V("x"), V("z")))]
    R_2a = [
        (C(4), F(C(0), C(0), C(0))),
        (C(4), F(C(1), C(1), C(0))),
        (C(5), F(C(4), C(4), C(1))),
        (F(V("x"), V("x"), C(1)), C(3)),
        (C(6), F(C(5), C(5), C(2))),
        (F(V("x"), V("x"), C(2)), C(3)),
        (F(C(3), V("x"), C(2)), C(3)),
        (C(8), F(C(0), C(0), C(0))),
        (C(9), F(C(1), C(1), C(0))),
        (C(10), F(C(2), C(2), C(0))),
        (C(11), F(C(8), C(9), C(1))),
        (C(12), F(C(8), C(10), C(1))),
        (C(7), F(C(11), C(12), C(2))),
        (C(13), F(C(6), C(7), C(3))),
        (F(V("x"), V("x"), C(3)), C(13)),
    ]
    R_2b = R_2a + [(C(4), F(C(2), C(2), C(0)))]
    cases = [
        # 1. Intermediate-constant E-hijack under innermost R/E
        ("E_hijack_innermost_nonterm", [
            (C(0), C(1)), (C(1), C(2)), (F(C(3), C(2)), F(C(0), C(2))),
        ], [
            (F(C(1), V("x")), F(C(3), V("x"))),
            (F(C(3), V("x")), F(C(1), V("x"))),
        ], 4, 2, False),
        # 2. Orbit cap boundary: C(2,2)=1 -> terminating
        ("orbit_cap_2_term", R_2a, E_swap, 14, 3, True),
        # 3. Orbit cap boundary: C(3,2)=3 -> non-terminating
        ("orbit_cap_3_nonterm", R_2b, E_swap, 14, 3, False),
        # 4. Duplicating flat rule (disjoint -> terminating)
        ("dup_disjoint_term", [
            (C(1), C(2)), (C(1), C(3)),
            (C(0), F(C(2), C(3), C(7))),
            (C(4), F(C(1), C(5), C(8))),
            (F(V("x"), C(5), C(8)), F(V("x"), V("x"), C(7))),
            (C(6), F(C(0), C(4), C(9))),
            (F(V("x"), V("x"), C(9)), C(6)),
        ], [], 10, 3, True),
        # 5. Duplicating flat rule (intersecting -> non-terminating)
        ("dup_intersect_nonterm", [
            (C(1), C(2)), (C(1), C(3)),
            (C(0), F(C(2), C(2), C(7))),
            (C(4), F(C(1), C(5), C(8))),
            (F(V("x"), C(5), C(8)), F(V("x"), V("x"), C(7))),
            (C(6), F(C(0), C(4), C(9))),
            (F(V("x"), V("x"), C(9)), C(6)),
        ], [], 10, 3, False),
        # 6. Multi-stage collapsing under innermost
        ("multi_stage_collapse_nonterm", [
            (C(0), F(C(1), C(2))),
            (C(3), F(C(0), C(4))),
            (F(V("x"), C(4)), V("x")),
            (C(5), F(C(3), C(6))),
            (F(V("x"), C(6)), V("x")),
            (C(7), F(C(0), C(5))),
            (F(V("x"), V("x")), C(7)),
        ], [], 8, 2, False),
    ]
    for name, R, E, K, m, expected in cases:
        ans_bfs = solve_problem_c_bfs(R, E, K, m)
        assert ans_bfs == expected, (name, ans_bfs, expected)
        if K <= 5:
            ans_rec = solve_problem_c_recursive_oracle(R, E, K, m)
            assert ans_rec == expected, (name, "rec", ans_rec, expected)
        starts = [C(13)] if K == 14 else ([C(6)] if K == 10 else all_ground_flat_terms(K, m))
        conc, lim = concrete_terminating_from(starts, R, E, K, innermost=True, max_terms=1200)
        if not lim:
            assert conc == expected, (name, "conc", conc, expected)
    return len(cases)


def verify_problem_b_obstruction():
    # Explicit 4-schema right-flat right-linear innermost TRS showing naive Cartesian Factorization fails:
    # Single 3-ary f(x, y, tag): tags 0=tree_p, 1=tag_g, 2=tag_h, 3=tag_out; leaves 4=0, 5=1; dead=6;
    # gen_1=7 -> 4 | 5; gen_0=8 -> f(7, 7, 0) [4 distinct height-1 trees T_1..T_4 all with identical type {8}!];
    # c=9 -> f(8, 8, 1); guard f(x, x, 1) -> 6; unpack f(f(x, y, 1), 4, 2) -> f(x, y, 3);
    # Start s = f(9, 4, 2) = h(c): innermost-reaches f(T_i, T_j, 3) iff T_i != T_j (12 pairs, NOT 4x4=16)!
    R = [
        (C(7), C(4)),
        (C(7), C(5)),
        (C(8), F(C(7), C(7), C(0))),
        (C(9), F(C(8), C(8), C(1))),
        (F(V("x"), V("x"), C(1)), C(6)),
        (F(F(V("x"), V("y"), C(1)), C(4), C(2)), F(V("x"), V("y"), C(3))),
    ]
    nf_cache = {}
    start = F(C(9), C(4), C(2))
    seen = {start}
    q = [start]
    head = 0
    while head < len(q):
        u = q[head]
        head = head + 1
        for v in one_step_innermost_R(u, R, [], nf_cache):
            if v not in seen:
                seen.add(v)
                q.append(v)
    out_pairs = {(t[1][0], t[1][1]) for t in seen if t[0] == "F" and t[1][2] == C(3)}
    # All 4 trees in NF(gen_0) have IDENTICAL constant type {8}
    gen_nfs = {F(C(a), C(b), C(0)) for a in (4, 5) for b in (4, 5)}
    assert len(gen_nfs) == 4
    expected_pairs = {(t1, t2) for t1 in gen_nfs for t2 in gen_nfs if t1 != t2}
    assert out_pairs == expected_pairs
    assert len(out_pairs) == 12
    # Every diagonal pair (t, t) is missing even though all 4 trees share the exact same constant type {8}!
    for t in gen_nfs:
        assert (t, t) not in out_pairs
    return len(out_pairs)


def verify_count_orbits_restricted_lexmin():
    # Direct verification of the fixed Step 4 CountOrbits Savitch lex-min predicate
    # (PROOF.md Section 3, Def. 3.3 / Lemma 3.4):
    # Count concrete tuples t matching canonical abstract rep alpha that are lex-smallest
    # AMONG all tuples t' in [t]_E THAT ALSO MATCH alpha (NOT the full concrete E-orbit).
    def canon_tuple(t, const_set):
        # Map constants to ('C', val); map non-constant tokens (100 + tok_id) to first-appearance ('P', pid)
        pid_map = {}
        nxt = 0
        out = []
        for x in t:
            if x in const_set:
                out.append(("C", x))
            else:
                if x not in pid_map:
                    pid_map[x] = nxt
                    nxt = nxt + 1
                out.append(("P", pid_map[x]))
        return tuple(out)

    def e_neighbors(t, root_swaps, const_swaps):
        # Root flat E-steps (given as (lhs_const_pos, lhs_const_val, rhs_const_pos, rhs_const_val, perm))
        # plus depth-1 constant E-steps (swap a constant with an E-equivalent constant).
        res = set()
        for lc_pos, lc_val, rc_pos, rc_val, perm in root_swaps:
            if lc_pos < 0 or t[lc_pos] == lc_val:
                nt = [t[perm[i]] for i in range(len(t))]
                if rc_pos >= 0:
                    nt[rc_pos] = rc_val
                res.add(tuple(nt))
        for i in range(len(t)):
            for a, b in const_swaps:
                if t[i] == a:
                    nt = list(t)
                    nt[i] = b
                    res.add(tuple(nt))
                elif t[i] == b:
                    nt = list(t)
                    nt[i] = a
                    res.add(tuple(nt))
        return res

    def savitch_e_reach(src, dst, depth, root_swaps, const_swaps, universe):
        # Pure E-only Savitch reachability (zero BFS visited set, exact depth halving)
        if src == dst:
            return True
        if depth == 0:
            return dst in e_neighbors(src, root_swaps, const_swaps)
        for mid in universe:
            if savitch_e_reach(src, mid, depth - 1, root_swaps, const_swaps, universe):
                if savitch_e_reach(mid, dst, depth - 1, root_swaps, const_swaps, universe):
                    return True
        return False

    def bfs_e_orbits(matching, root_swaps, const_swaps):
        seen_all = set()
        orbits = 0
        for start in matching:
            if start in seen_all:
                continue
            orbits = orbits + 1
            comp = {start}
            q = [start]
            h = 0
            while h < len(q):
                u = q[h]
                h = h + 1
                for v in e_neighbors(u, root_swaps, const_swaps):
                    if v not in comp:
                        comp.add(v)
                        q.append(v)
            seen_all = seen_all.union(comp)
        return orbits

    def check_case(tokens, const_set, root_swaps, const_swaps, alpha_star, sav_depth):
        vals = sorted(list(tokens) + list(const_set))
        universe = [(a, b, c) for a in vals for b in vals for c in vals]
        matching = sorted([t for t in universe if canon_tuple(t, const_set) == alpha_star])
        # Buggy full-orbit lex-min count: rejects t if ANY t' < t in [t]_E exists (even off alpha_star)
        buggy = 0
        fixed = 0
        for t in matching:
            has_smaller_any = False
            has_smaller_alpha = False
            for tp in universe:
                if tp < t and savitch_e_reach(t, tp, sav_depth, root_swaps, const_swaps, universe):
                    has_smaller_any = True
                    if canon_tuple(tp, const_set) == alpha_star:
                        has_smaller_alpha = True
                        break
            if not has_smaller_any:
                buggy = buggy + 1
            if not has_smaller_alpha:
                fixed = fixed + 1
        truth = bfs_e_orbits(matching, root_swaps, const_swaps)
        return buggy, fixed, truth

    # Case 1: 3-cycle f(x,y,z) <-> f(y,z,x) (one pebble type, n_sigma=2 -> tokens 100, 101)
    # Abstract orbit: {(P0,P0,P1), (P0,P1,P0), (P0,P1,P1)}; alpha* = (P0,P0,P1).
    # Concrete orbits: {(100,100,101),(100,101,100),(101,100,100)} and {(101,101,100),(101,100,101),(100,101,101)}.
    swaps_cyc = [(-1, -1, -1, -1, (1, 2, 0)), (-1, -1, -1, -1, (2, 0, 1))]
    c1_b, c1_f, c1_t = check_case(
        (100, 101),
        set(),
        swaps_cyc,
        [],
        (("P", 0), ("P", 0), ("P", 1)),
        2,
    )
    assert c1_b == 1 and c1_f == 2 and c1_t == 2, (c1_b, c1_f, c1_t)

    # Case 2: E_bug = {f(x,y,a) <-> f(y,x,b)} with a=1 < b=14, tokens 100, 101.
    # Abstract orbit: {(P0,P1,C1), (P0,P1,C14)}; alpha* = (P0,P1,C1).
    # Concrete orbits: {(100,101,1),(101,100,14)} and {(101,100,1),(100,101,14)}.
    swaps_ebug = [(2, 1, 2, 14, (1, 0, 2)), (2, 14, 2, 1, (1, 0, 2))]
    c2_b, c2_f, c2_t = check_case(
        (100, 101),
        {1, 14},
        swaps_ebug,
        [],
        (("P", 0), ("P", 1), ("C", 1)),
        1,
    )
    assert c2_b == 1 and c2_f == 2 and c2_t == 2, (c2_b, c2_f, c2_t)

    # Case 3: Combined constant-swapping + swap monster {a <-> b, f(a,x,y) <-> f(b,y,x)},
    # a=1 < b=14, tokens 100, 101; alpha* = (C1, P0, P1) -> single concrete orbit.
    swaps_mon = [(0, 1, 0, 14, (0, 2, 1)), (0, 14, 0, 1, (0, 2, 1))]
    c3_b, c3_f, c3_t = check_case(
        (100, 101),
        {1, 14},
        swaps_mon,
        [(1, 14)],
        (("C", 1), ("P", 0), ("P", 1)),
        2,
    )
    assert c3_f == 1 and c3_t == 1, (c3_b, c3_f, c3_t)
    return (c1_b, c1_f, c1_t), (c2_b, c2_f, c2_t), (c3_f, c3_t)


def main():
    nodes = ast_self_audit(sys.argv[0])
    cap_checks = verify_cap_lemma()
    assert verify_e_aware_step_a()
    thm71_n = verify_thm71_automata_instances()
    hc_a = verify_handcrafted_a()
    hc_c = verify_handcrafted_c()
    ob_pairs = verify_problem_b_obstruction()
    lm_c1, lm_c2, lm_c3 = verify_count_orbits_restricted_lexmin()

    rng = DetRng(20261226)

    # 1. Direct Cartesian Factorization Theorem checks (150 random RFRL TRSs with E)
    cf_ok = 0
    for trial in range(250):
        R, E = random_rfrl_trs(rng, K=4, m=2, max_lhs_h=2, num_rules=rng.randint(3, 6), with_E=(rem_pos(trial, 2) == 0))
        res = check_cartesian_factorization(R, E, 4, 2)
        if res == "OK":
            cf_ok = cf_ok + 1
        elif res is not None:
            raise AssertionError("Cartesian factorization failed: " + str(res))
    assert cf_ok >= 60, cf_ok

    # 2. Problem (a): 300 random RFRL TRSs (m in {2, 3}, LHS height <= 3, with/without E)
    ag_a = 0
    rec_a = 0
    for trial in range(300):
        m = 2 if trial < 200 else 3
        K = 4 if m == 2 else 3
        max_h = 3 if trial < 120 else 2
        R, E = random_rfrl_trs(rng, K=K, m=m, max_lhs_h=max_h, num_rules=rng.randint(3, 7), with_E=(rem_pos(trial, 2) == 0))
        ans_bfs = solve_problem_a_bfs(R, E, K, m)
        conc, lim = concrete_terminating_from(all_ground_flat_terms(K, m), R, E, K, innermost=False, max_terms=650)
        if not lim:
            assert ans_bfs == conc, ("a_bfs_vs_conc", trial, ans_bfs, conc)
            ag_a = ag_a + 1
        # Cross-check true recursive-oracle solver on 30 small instances (K=3, m=2)
        if trial < 30:
            R_s, E_s = random_rfrl_trs(rng, K=3, m=2, max_lhs_h=2, num_rules=rng.randint(3, 6), with_E=(rem_pos(trial, 2) == 0))
            b_s = solve_problem_a_bfs(R_s, E_s, 3, 2)
            r_s = solve_problem_a_recursive_oracle(R_s, E_s, 3, 2)
            assert b_s == r_s, ("a_rec_vs_bfs", trial, b_s, r_s)
            c_s, l_s = concrete_terminating_from(all_ground_flat_terms(3, 2), R_s, E_s, 3, innermost=False, max_terms=650)
            if not l_s:
                assert r_s == c_s, ("a_rec_vs_conc", trial, r_s, c_s)
            rec_a = rec_a + 1

    # 3. Problem (c): 300 random flat TRSs (m in {2, 3}, duplicating, collapsing, rich permutative E)
    ag_c = 0
    rec_c = 0
    for trial in range(300):
        m = 2 if trial < 200 else 3
        K = 4 if m == 2 else 3
        R, E = random_flat_trs(rng, K=K, m=m, num_rules=rng.randint(3, 7), with_E=(rem_pos(trial, 2) == 0))
        ans_bfs = solve_problem_c_bfs(R, E, K, m)
        conc, lim = concrete_terminating_from(all_ground_flat_terms(K, m), R, E, K, innermost=True, max_terms=650)
        if not lim:
            assert ans_bfs == conc, ("c_bfs_vs_conc", trial, ans_bfs, conc)
            ag_c = ag_c + 1
        # Cross-check true recursive CountAtLeast oracle on 25 small instances (K=3, m=2)
        if trial < 25:
            R_s, E_s = random_flat_trs(rng, K=3, m=2, num_rules=rng.randint(3, 6), with_E=(rem_pos(trial, 2) == 0))
            b_s = solve_problem_c_bfs(R_s, E_s, 3, 2)
            r_s = solve_problem_c_recursive_oracle(R_s, E_s, 3, 2)
            assert b_s == r_s, ("c_rec_vs_bfs", trial, b_s, r_s)
            c_s, l_s = concrete_terminating_from(all_ground_flat_terms(3, 2), R_s, E_s, 3, innermost=True, max_terms=650)
            if not l_s:
                assert r_s == c_s, ("c_rec_vs_conc", trial, r_s, c_s)
            rec_c = rec_c + 1

    print("AST_SELF_AUDIT=PASS imports=['ast', 'sys'] nodes=" + str(nodes))
    print("CAP_LEMMA_OK pairs_checked=" + str(cap_checks))
    print("E_AWARE_STEP_A_OK=PASS thm71_instances=" + str(thm71_n))
    print("PROBLEM_A_OK cartesian_fact_ok=" + str(cf_ok) + " handcrafted=" + str(hc_a) + " fuzz_agree=" + str(ag_a) + " recursive_oracle_agree=" + str(rec_a))
    print("PROBLEM_C_OK handcrafted=" + str(hc_c) + " fuzz_agree=" + str(ag_c) + " recursive_oracle_agree=" + str(rec_c))
    print("COUNT_ORBITS_LEXMIN_OK cases=3 three_cycle=" + str(lm_c1) + " e_bug=" + str(lm_c2) + " monster=" + str(lm_c3))
    print("PROBLEM_B_OBSTRUCTION_OK off_diagonal_pairs=" + str(ob_pairs) + " of 16")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
