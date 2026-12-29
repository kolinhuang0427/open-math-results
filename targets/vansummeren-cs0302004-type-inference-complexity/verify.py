import ast
import sys
from collections import deque

# =====================================================================
# AST Self-Audit (enforces pure integer / discrete computation, no float)
# =====================================================================
def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module or "")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float/complex constant forbidden: {node.value}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError(f"{node.func.id} builtin forbidden")
        elif isinstance(node, ast.Div):
            raise AssertionError("True division '/' forbidden (use //)")
    allowed = {"ast", "sys", "collections"}
    extra = imports - allowed
    if extra:
        raise AssertionError(f"Unexpected imports: {sorted(extra)}")
    return nodes, sorted(imports)


# =====================================================================
# Pattern Representation
# Node kinds: ('eps',), ('sym', c), ('or', p1, p2), ('cat', p1, p2), ('star', p1)
# =====================================================================
EPS = ("eps",)
def SYM(c): return ("sym", c)
def OR(a, b): return ("or", a, b)
def CAT(a, b): return ("cat", a, b)
def STAR(a): return ("star", a)

def pat_size(p):
    k = p[0]
    if k in ("eps", "sym"):
        return 1
    if k == "star":
        return 1 + pat_size(p[1])
    return 1 + pat_size(p[1]) + pat_size(p[2])

def bindable_nodes(p, prefix=""):
    res = [prefix]
    k = p[0]
    if k in ("or", "cat"):
        res.extend(bindable_nodes(p[1], prefix + "1"))
        res.extend(bindable_nodes(p[2], prefix + "2"))
    return res

def pat_sub(p, addr):
    for ch in addr:
        if ch == "1":
            p = p[1]
        elif ch == "2":
            p = p[2]
        else:
            raise ValueError(addr)
    return p


# =====================================================================
# Standard Regex Language Membership (memoized on (pattern, word))
# =====================================================================
def lang_accepts(p, w, memo=None):
    if memo is None:
        memo = {}
    key = (p, w)
    if key in memo:
        return memo[key]
    k = p[0]
    if k == "eps":
        ans = (w == "")
    elif k == "sym":
        ans = (w == p[1])
    elif k == "or":
        ans = lang_accepts(p[1], w, memo) or lang_accepts(p[2], w, memo)
    elif k == "cat":
        ans = any(
            lang_accepts(p[1], w[:i], memo) and lang_accepts(p[2], w[i:], memo)
            for i in range(len(w) + 1)
        )
    elif k == "star":
        if w == "":
            ans = True
        else:
            ans = False
            for i in range(1, len(w) + 1):
                if lang_accepts(p[1], w[:i], memo) and lang_accepts(p, w[i:], memo):
                    ans = True
                    break
    else:
        raise ValueError(p)
    memo[key] = ans
    return ans


# =====================================================================
# Exact Vansummeren (cs/0302004, Fig. matching) Unique Matching Semantics
# Returns dict mapping each bindable node address -> str or None (undef)
# Returns None if w not in L(p).
# =====================================================================
def merge_or_left(v1, p2):
    out = {"": v1[""]}
    for n, val in v1.items():
        out["1" + n] = val
    for n in bindable_nodes(p2):
        out["2" + n] = None
    return out

def merge_or_right(p1, v2):
    out = {"": v2[""]}
    for n in bindable_nodes(p1):
        out["1" + n] = None
    for n, val in v2.items():
        out["2" + n] = val
    return out

def merge_cat(v1, v2):
    out = {"": v1[""] + v2[""]}
    for n, val in v1.items():
        out["1" + n] = val
    for n, val in v2.items():
        out["2" + n] = val
    return out

def match_cat_exact(p1, p2, w, memo):
    k1 = p1[0]
    if k1 == "eps":
        v2 = match_exact(p2, w, memo)
        if v2 is None:
            return None
        return ({"": ""}, v2)
    if k1 == "sym":
        if len(w) >= 1 and w[0] == p1[1]:
            v2 = match_exact(p2, w[1:], memo)
            if v2 is not None:
                return ({"": w[0]}, v2)
        return None
    if k1 == "or":
        # COr1
        r1 = match_cat_exact(p1[1], p2, w, memo)
        if r1 is not None:
            v1, v2 = r1
            return (merge_or_left(v1, p1[2]), v2)
        # COr2
        if not lang_accepts(CAT(p1[1], p2), w, memo):
            r2 = match_cat_exact(p1[2], p2, w, memo)
            if r2 is not None:
                v1, v2 = r2
                return (merge_or_right(p1[1], v1), v2)
        return None
    if k1 == "cat":
        # CCon: (a . b) . c -> a . (b . c)
        a, b = p1[1], p1[2]
        r = match_cat_exact(a, CAT(b, p2), w, memo)
        if r is None:
            return None
        v1, vw = r
        w1 = v1[""]
        w23 = vw[""]
        r2 = match_cat_exact(b, p2, w23, memo)
        assert r2 is not None
        v2, v3 = r2
        return (merge_cat(v1, v2), v3)
    if k1 == "star":
        # CKleene: longest w1 in L(p1) s.t. w2 in L(p2)
        for i in range(len(w), -1, -1):
            w1, w2 = w[:i], w[i:]
            if lang_accepts(p1, w1, memo) and lang_accepts(p2, w2, memo):
                v1 = {"": w1}
                v2 = match_exact(p2, w2, memo)
                return (v1, v2)
        return None
    raise ValueError(p1)

def match_exact(p, w, memo=None):
    if memo is None:
        memo = {}
    k = p[0]
    if k == "eps":
        return {"": ""} if w == "" else None
    if k == "sym":
        return {"": w} if w == p[1] else None
    if k == "star":
        return {"": w} if lang_accepts(p, w, memo) else None
    if k == "or":
        v1 = match_exact(p[1], w, memo)
        if v1 is not None:
            return merge_or_left(v1, p[2])
        v2 = match_exact(p[2], w, memo)
        if v2 is not None:
            return merge_or_right(p[1], v2)
        return None
    if k == "cat":
        r = match_cat_exact(p[1], p[2], w, memo)
        if r is None:
            return None
        return merge_cat(r[0], r[1])
    raise ValueError(p)


# =====================================================================
# Canonical Thompson NFA N_p (size <= 2 * |p|)
# States are integers 0 .. num_states-1; transitions: eps dict, sym dict.
# =====================================================================
class ThompsonNFA:
    def __init__(self, p):
        self.num_states = 0
        self.eps = {}   # q -> set of q'
        self.sym = {}   # (q, c) -> set of q'
        self.node_io = {}      # bindable addr -> (in_q, out_q)
        self.star_states = {}  # bindable star addr -> bitmask of states in N_v
        self.alphabet = set()
        self.root_in, self.root_out = self._build(p, "", True)
        assert self.num_states <= 2 * pat_size(p), (
            f"Thompson bound violated: {self.num_states} > 2*{pat_size(p)}"
        )
        # Precompute epsilon closures (forward and backward) as bitmasks
        n = self.num_states
        self.eclose_fwd = [0] * n
        self.eclose_bwd = [0] * n
        rev_eps = [set() for _ in range(n)]
        for u, vs in self.eps.items():
            for v in vs:
                rev_eps[v].add(u)
        for s in range(n):
            seen = {s}
            stk = [s]
            while stk:
                u = stk.pop()
                for v in self.eps.get(u, ()):
                    if v not in seen:
                        seen.add(v)
                        stk.append(v)
            m = 0
            for v in seen:
                m |= (1 << v)
            self.eclose_fwd[s] = m
        for s in range(n):
            seen = {s}
            stk = [s]
            while stk:
                u = stk.pop()
                for v in rev_eps[u]:
                    if v not in seen:
                        seen.add(v)
                        stk.append(v)
            m = 0
            for v in seen:
                m |= (1 << v)
            self.eclose_bwd[s] = m
        # Precompute per-(state, c) forward step and backward step bitmasks
        self.rev_sym = {}
        for (u, c), vs in self.sym.items():
            for v in vs:
                self.rev_sym.setdefault((v, c), set()).add(u)

    def _new_state(self):
        q = self.num_states
        self.num_states += 1
        return q

    def _add_eps(self, u, v):
        self.eps.setdefault(u, set()).add(v)

    def _add_sym(self, u, c, v):
        self.sym.setdefault((u, c), set()).add(v)
        self.alphabet.add(c)

    def _build(self, p, addr, is_bind):
        k = p[0]
        if k == "eps":
            s = self._new_state()
            t = self._new_state()
            self._add_eps(s, t)
        elif k == "sym":
            s = self._new_state()
            t = self._new_state()
            self._add_sym(s, p[1], t)
        elif k == "or":
            s = self._new_state()
            t = self._new_state()
            s1, t1 = self._build(p[1], addr + "1", is_bind)
            s2, t2 = self._build(p[2], addr + "2", is_bind)
            self._add_eps(s, s1)
            self._add_eps(s, s2)
            self._add_eps(t1, t)
            self._add_eps(t2, t)
        elif k == "cat":
            s1, t1 = self._build(p[1], addr + "1", is_bind)
            s2, t2 = self._build(p[2], addr + "2", is_bind)
            self._add_eps(t1, s2)
            s, t = s1, t2
        elif k == "star":
            before = self.num_states
            s = self._new_state()
            t = self._new_state()
            s1, t1 = self._build(p[1], addr + "1", False)
            after = self.num_states
            self._add_eps(s, t)
            self._add_eps(s, s1)
            self._add_eps(t1, s1)
            self._add_eps(t1, t)
            if is_bind:
                mask = 0
                for q in range(before, after):
                    mask |= (1 << q)
                self.star_states[addr] = mask
        else:
            raise ValueError(p)
        if is_bind:
            self.node_io[addr] = (s, t)
        return s, t

    def eclose_fwd_mask(self, mask):
        out = 0
        m = mask
        while m:
            lsb = m & -m
            q = lsb.bit_length() - 1
            out |= self.eclose_fwd[q]
            m ^= lsb
        return out

    def eclose_bwd_mask(self, mask):
        out = 0
        m = mask
        while m:
            lsb = m & -m
            q = lsb.bit_length() - 1
            out |= self.eclose_bwd[q]
            m ^= lsb
        return out

    def fwd_step(self, mask, c, restrict_mask):
        # mask is already forward-eclosed; return forward-eclosed next mask
        nxt = 0
        m = mask & restrict_mask
        while m:
            lsb = m & -m
            q = lsb.bit_length() - 1
            for q2 in self.sym.get((q, c), ()):
                nxt |= (1 << q2)
            m ^= lsb
        return self.eclose_fwd_mask(nxt) & restrict_mask

    def bwd_step(self, mask_after, c):
        # mask_after is backward-eclosed; return backward-eclosed mask_before
        pre = 0
        m = mask_after
        while m:
            lsb = m & -m
            q = lsb.bit_length() - 1
            for q1 in self.rev_sym.get((q, c), ()):
                pre |= (1 << q1)
            m ^= lsb
        return self.eclose_bwd_mask(pre)

    def reverse_dfa(self, alphabet):
        # Computes all reachable backward-eclosed P masks from P_final
        # and returns rev_trans[P_after][c] = P_before (unique!).
        p_final = self.eclose_bwd_mask(1 << self.root_out)
        seen = {p_final}
        q = deque([p_final])
        fwd_edges = {}  # (P_before, c) -> list of P_after
        while q:
            pa = q.popleft()
            for c in alphabet:
                pb = self.bwd_step(pa, c)
                fwd_edges.setdefault((pb, c), []).append(pa)
                if pb not in seen:
                    seen.add(pb)
                    q.append(pb)
        return p_final, seen, fwd_edges


# =====================================================================
# Single-Exponential Hyperautomaton M_{p, C}
# =====================================================================
class ContextNFA:
    def __init__(self, states, init, accept, trans, is_dfa=True):
        self.states = states
        self.init = set(init)
        self.accept = set(accept)
        self.trans = trans  # (q, c) -> set of q'
        self.is_dfa = is_dfa

def sigma_star_dfa(alphabet):
    trans = {(0, c): {0} for c in alphabet}
    return ContextNFA([0], {0}, {0}, trans, is_dfa=True)

def build_hyperautomaton(p, ctx, alphabet):
    nfa = ThompsonNFA(p)
    bns = bindable_nodes(p)
    stars = sorted(nfa.star_states.keys())
    star_idx = {s: i for i, s in enumerate(stars)}
    star_masks = [nfa.star_states[s] for s in stars]
    star_outs = [nfa.node_io[s][1] for s in stars]
    star_ins = [nfa.node_io[s][0] for s in stars]
    m_size = pat_size(p)
    s_size = len(ctx.states)

    p_final, all_p, p_fwd_edges = nfa.reverse_dfa(alphabet)

    # Precompute next AST action after exiting each bindable node
    # next_after_exit[addr] = ('enter', sib) or ('exit', parent) or ('DONE', '')
    next_after_exit = {}
    def fill_cont(node, addr, cont):
        next_after_exit[addr] = cont
        k = node[0]
        if k == "or":
            fill_cont(node[1], addr + "1", ("exit", addr))
            fill_cont(node[2], addr + "2", ("exit", addr))
        elif k == "cat":
            fill_cont(node[1], addr + "1", ("enter", addr + "2"))
            fill_cont(node[2], addr + "2", ("exit", addr))
    fill_cont(p, "", ("DONE", ""))

    # Build states by forward BFS from initial states
    # State tuple: (qc, addr, mode, P, A_union, ex_mask)
    # where mode in {'enter', 'star_run', 'exit', 'DONE'}
    # A_union is a single bitmask over Q_{N_p} (disjoint union of A_v for v in stars!)
    init_states = set()
    for qc in ctx.init:
        for P0 in all_p:
            if P0 & (1 << nfa.root_in):
                init_states.add((qc, "", "enter", P0, 0, 0))

    eps_adj = {}
    sym_adj = {}
    visited = set(init_states)
    queue = deque(init_states)

    def add_eps(u, v):
        eps_adj.setdefault(u, set()).add(v)
        if v not in visited:
            visited.add(v)
            queue.append(v)

    def add_sym(u, c, v):
        sym_adj.setdefault((u, c), set()).add(v)
        if v not in visited:
            visited.add(v)
            queue.append(v)

    def advance_A_and_check(A_union, ex_mask, c, P_next):
        new_A = 0
        for i in range(len(stars)):
            sub = A_union & star_masks[i]
            if sub:
                nxt = nfa.fwd_step(sub, c, star_masks[i])
                if (ex_mask & (1 << i)):
                    # Forbid out(v) in A'_v and out(v) in P'
                    if (nxt & (1 << star_outs[i])) and (P_next & (1 << star_outs[i])):
                        return None
                new_A |= nxt
        return new_A

    while queue:
        st = queue.popleft()
        qc, addr, mode, P, A_u, ex = st
        if mode == "DONE":
            # No more AST work; no transitions (must be at end of word)
            continue
        node = pat_sub(p, addr)
        k = node[0]
        if mode == "enter":
            if k == "eps":
                add_eps(st, (qc, addr, "exit", P, A_u, ex))
            elif k == "sym":
                c = node[1]
                for qc2 in ctx.trans.get((qc, c), ()):
                    for P2 in p_fwd_edges.get((P, c), ()):
                        A2 = advance_A_and_check(A_u, ex, c, P2)
                        if A2 is not None:
                            add_sym(st, c, (qc2, addr, "exit", P2, A2, ex))
            elif k == "or":
                # Branch 1 (unconditional)
                add_eps(st, (qc, addr + "1", "enter", P, A_u, ex))
                # Branch 2 iff in(addr+"1") not in P
                in1 = nfa.node_io[addr + "1"][0]
                if not (P & (1 << in1)):
                    add_eps(st, (qc, addr + "2", "enter", P, A_u, ex))
            elif k == "cat":
                add_eps(st, (qc, addr + "1", "enter", P, A_u, ex))
            elif k == "star":
                i = star_idx[addr]
                A_init = nfa.eclose_fwd_mask(1 << star_ins[i]) & star_masks[i]
                add_eps(st, (qc, addr, "star_run", P, A_u | A_init, ex))
            else:
                raise ValueError(k)
        elif mode == "star_run":
            i = star_idx[addr]
            # Option 1: consume a letter (staying in star_run)
            for c in alphabet:
                for qc2 in ctx.trans.get((qc, c), ()):
                    for P2 in p_fwd_edges.get((P, c), ()):
                        # Note: ex bit i is 0 here; we still advance A_i and check other exited stars!
                        A2 = advance_A_and_check(A_u, ex, c, P2)
                        if A2 is not None:
                            # Only stay in star_run if A2 still has active states for star i
                            if A2 & star_masks[i]:
                                add_sym(st, c, (qc2, addr, "star_run", P2, A2, ex))
            # Option 2: exit star if out(addr) in A_i and out(addr) in P
            if (A_u & (1 << star_outs[i])) and (P & (1 << star_outs[i])):
                add_eps(st, (qc, addr, "exit", P, A_u, ex | (1 << i)))
        elif mode == "exit":
            cmode, caddr = next_after_exit[addr]
            add_eps(st, (qc, caddr, cmode, P, A_u, ex))
        else:
            raise ValueError(mode)

    accept_states = {
        st for st in visited
        if st[2] == "DONE" and st[0] in ctx.accept and st[3] == p_final
    }

    # Trim to states reachable from init_states AND co-reachable to accept_states
    rev_adj = {}
    for u, vs in eps_adj.items():
        for v in vs:
            rev_adj.setdefault(v, set()).add(u)
    for (u, c), vs in sym_adj.items():
        for v in vs:
            rev_adj.setdefault(v, set()).add(u)
    co_reach = set(accept_states)
    rq = deque(accept_states)
    while rq:
        v = rq.popleft()
        for u in rev_adj.get(v, ()):
            if u not in co_reach:
                co_reach.add(u)
                rq.append(u)

    states = visited & co_reach
    inits = init_states & states
    accepts = accept_states & states
    t_eps = {u: (vs & states) for u, vs in eps_adj.items() if u in states and (vs & states)}
    t_sym = {(u, c): (vs & states) for (u, c), vs in sym_adj.items() if u in states and (vs & states)}

    # Check theoretical single-exponential bounds:
    #   |Q| <= s * (3*m + 1) * 2^(5*m)
    #   |E| <= s^2 * 3*m * |Sigma| * 2^(5*m) + 6 * s * m * 2^(5*m)
    bound = s_size * (3 * m_size + 1) * (1 << (5 * m_size))
    assert len(states) <= bound, f"State bound failed: {len(states)} > {bound}"
    num_eps = sum(len(vs) for vs in t_eps.values())
    num_sym = sum(len(vs) for vs in t_sym.values())
    edge_bound = (
        s_size * s_size * (3 * m_size) * len(alphabet) * (1 << (5 * m_size))
        + 6 * s_size * m_size * (1 << (5 * m_size))
    )
    assert num_eps + num_sym <= edge_bound, f"Edge bound failed: {num_eps + num_sym} > {edge_bound}"

    # Verify epsilon-acyclicity via Kahn's algorithm
    indeg = {u: 0 for u in states}
    for u, vs in t_eps.items():
        for v in vs:
            indeg[v] += 1
    kq = deque(u for u, d in indeg.items() if d == 0)
    popped = 0
    while kq:
        u = kq.popleft()
        popped += 1
        for v in t_eps.get(u, ()):
            indeg[v] -= 1
            if indeg[v] == 0:
                kq.append(v)
    assert popped == len(states), f"Epsilon cycle detected: {popped} != {len(states)}"

    # Build node triples f(n) = (Q_n, I_n, F_n) and verify entry/exit boundary & single-visit property
    all_out = {u: set(t_eps.get(u, ())) for u in states}
    for (u, _c), vs in t_sym.items():
        all_out[u].update(vs)
    f = {}
    for n in bns:
        Qn = {st for st in states if st[2] != "DONE" and (st[1] == n or st[1].startswith(n))}
        In = {st for st in Qn if st[1] == n and st[2] == "enter"}
        Fn = {st for st in Qn if st[1] == n and st[2] == "exit"}
        for u in states:
            for v in all_out[u]:
                if u not in Qn and v in Qn:
                    assert v in In, f"Edge enters Q_{n!r} outside I_n: {u} -> {v}"
                if u in Qn and v not in Qn:
                    assert u in Fn, f"Edge exits Q_{n!r} outside F_n: {u} -> {v}"
        # After leaving Q_n from F_n, no path outside Q_n can re-enter I_n
        outside_starts = [v for u in Fn for v in all_out[u] if v not in Qn]
        seen_out = set(outside_starts)
        oq = deque(outside_starts)
        while oq:
            u = oq.popleft()
            for v in all_out[u]:
                assert v not in Qn, f"Re-entry into Q_{n!r} after exit: {u} -> {v}"
                if v not in seen_out:
                    seen_out.add(v)
                    oq.append(v)
        f[n] = (Qn, In, Fn)

    return {
        "states": states,
        "init": inits,
        "accept": accepts,
        "eps": t_eps,
        "sym": t_sym,
        "f": f,
        "bns": bns,
        "nfa_states": nfa.num_states,
        "raw_states": len(visited),
        "bound": bound,
    }


def all_accepting_runs(Q, I, F, eps, sym, w, cap=None):
    # Returns all accepting runs [(state, pos), ...] on w (asserting epsilon-acyclicity)
    results = []
    def dfs(st, pos, path, eps_seen):
        if cap is not None and len(results) >= cap:
            return
        if pos == len(w) and st in F:
            results.append(list(path))
        # eps moves
        for nxt in eps.get(st, ()):
            if nxt in Q:
                assert nxt not in eps_seen, f"Epsilon cycle encountered at {nxt}"
                path.append((nxt, pos))
                dfs(nxt, pos, path, eps_seen | {nxt})
                path.pop()
        # sym moves
        if pos < len(w):
            for nxt in sym.get((st, w[pos]), ()):
                if nxt in Q:
                    path.append((nxt, pos + 1))
                    dfs(nxt, pos + 1, path, {nxt})
                    path.pop()

    for s0 in I:
        if s0 in Q:
            dfs(s0, 0, [(s0, 0)], {s0})
    return results

def run_bound(run, Qn):
    pos = [k for (st, k) in run if st in Qn]
    if not pos:
        return None
    return (min(pos), max(pos))

def gen_words(alphabet, max_len):
    res = [""]
    cur = [""]
    for _ in range(max_len):
        nxt = [w + c for w in cur for c in alphabet]
        res.extend(nxt)
        cur = nxt
    return res

def ctx_accepts(ctx, w):
    cur = set(ctx.init)
    for c in w:
        nxt = set()
        for q in cur:
            nxt |= ctx.trans.get((q, c), set())
        cur = nxt
    return bool(cur & ctx.accept)


# =====================================================================
# Verification 1: Hyperautomaton exactness, unambiguity, types
# =====================================================================
def run_hyperautomaton_suite():
    ab = ("a", "b")
    abc = ("a", "b", "c")
    ctx_ab = sigma_star_dfa(ab)
    ctx_abc = sigma_star_dfa(abc)

    # Context DFA: even number of 'a's
    ctx_even_a = ContextNFA(
        [0, 1], {0}, {0},
        {(0, "a"): {1}, (1, "a"): {0}, (0, "b"): {0}, (1, "b"): {1}},
        is_dfa=True,
    )
    # Context NFA (nondeterministic): contains "ab" as substring
    ctx_nfa_ab = ContextNFA(
        [0, 1, 2], {0}, {2},
        {(0, "a"): {0, 1}, (0, "b"): {0}, (1, "b"): {2}, (2, "a"): {2}, (2, "b"): {2}},
        is_dfa=False,
    )

    ctx_empty = ContextNFA([], set(), set(), {}, is_dfa=False)
    cases = [
        # (name, pattern, alphabet, ctx, max_len)
        ("empty-alpha", EPS, (), sigma_star_dfa(()), 0),
        ("empty-ctx", SYM("a"), ab, ctx_empty, 2),
        ("empty", EPS, ab, ctx_ab, 3),
        ("sym-a", SYM("a"), ab, ctx_ab, 3),
        ("vansummeren-cex", CAT(STAR(OR(SYM("a"), CAT(SYM("a"), SYM("b")))), OR(SYM("b"), EPS)), ab, ctx_ab, 5),
        ("greedy-overlap", CAT(STAR(SYM("a")), OR(SYM("a"), EPS)), ab, ctx_ab, 5),
        ("greedy-double-star", CAT(STAR(SYM("a")), CAT(STAR(SYM("a")), OR(SYM("a"), EPS))), ab, ctx_ab, 4),
        ("greedy-nullable-body", CAT(STAR(OR(SYM("a"), EPS)), OR(SYM("a"), EPS)), ab, ctx_ab, 4),
        ("or-first-match", OR(SYM("a"), OR(SYM("a"), SYM("b"))), ab, ctx_ab, 3),
        ("or-in-cat-left", CAT(OR(SYM("a"), CAT(SYM("a"), SYM("b"))), OR(SYM("b"), EPS)), ab, ctx_ab, 4),
        ("or-in-cat-nested", CAT(OR(CAT(SYM("a"), SYM("a")), SYM("a")), CAT(OR(SYM("a"), SYM("b")), STAR(SYM("b")))), ab, ctx_ab, 4),
        ("cat-left-assoc", CAT(CAT(SYM("a"), SYM("b")), SYM("a")), ab, ctx_ab, 4),
        ("cat-deep-left-assoc", CAT(CAT(CAT(OR(SYM("a"), EPS), OR(SYM("a"), SYM("b"))), STAR(SYM("b"))), OR(SYM("b"), EPS)), ab, ctx_ab, 4),
        ("star-nested-in-star", CAT(STAR(CAT(STAR(SYM("a")), SYM("b"))), OR(SYM("a"), SYM("b"))), ab, ctx_ab, 4),
        ("two-stars-alternating", CAT(STAR(OR(SYM("a"), CAT(SYM("a"), SYM("b")))), CAT(STAR(OR(SYM("b"), CAT(SYM("b"), SYM("a")))), OR(SYM("a"), EPS))), ab, ctx_ab, 4),
        ("or-of-stars-cat", CAT(OR(STAR(SYM("a")), STAR(OR(SYM("a"), SYM("b")))), CAT(OR(SYM("a"), EPS), OR(SYM("b"), EPS))), ab, ctx_ab, 4),
        ("even-a-context", CAT(STAR(OR(SYM("a"), CAT(SYM("a"), SYM("b")))), OR(SYM("b"), EPS)), ab, ctx_even_a, 5),
        ("nfa-ab-context", CAT(OR(STAR(SYM("a")), STAR(OR(SYM("a"), SYM("b")))), OR(SYM("b"), EPS)), ab, ctx_nfa_ab, 4),
        ("dead-branch-or", OR(SYM("a"), SYM("a")), ab, ctx_ab, 3),
        ("eps-cat-star", CAT(EPS, CAT(STAR(SYM("a")), CAT(EPS, OR(SYM("b"), EPS)))), ab, ctx_ab, 4),
        ("three-sym-or-cat", CAT(OR(SYM("a"), SYM("b")), CAT(STAR(OR(SYM("b"), SYM("c"))), OR(SYM("c"), SYM("a")))), abc, ctx_abc, 3),
        ("pspace-gadget-univ", OR(STAR(OR(SYM("a"), SYM("b"))), CAT(STAR(OR(SYM("a"), SYM("b"))), EPS)), ab, ctx_ab, 4),
        ("pspace-gadget-nonuniv", OR(CAT(SYM("a"), STAR(OR(SYM("a"), SYM("b")))), CAT(STAR(OR(SYM("a"), SYM("b"))), EPS)), ab, ctx_ab, 4),
    ]

    total_words = 0
    total_type_checks = 0
    max_states = 0
    for name, pat, alpha, ctx, max_len in cases:
        H = build_hyperautomaton(pat, ctx, alpha)
        if len(H["states"]) > max_states:
            max_states = len(H["states"])
        words = gen_words(alpha, max_len)
        memo = {}
        expected_types = {n: set() for n in H["bns"]}
        for w in words:
            total_words += 1
            in_ctx = ctx_accepts(ctx, w)
            V = match_exact(pat, w, memo) if in_ctx else None
            runs = all_accepting_runs(H["states"], H["init"], H["accept"], H["eps"], H["sym"], w)
            if V is None:
                assert len(runs) == 0, f"{name} word={w!r}: expected 0 runs, got {len(runs)}"
            else:
                if ctx.is_dfa:
                    assert len(runs) == 1, f"{name} word={w!r}: expected 1 run (unambiguous), got {len(runs)}"
                else:
                    assert len(runs) >= 1, f"{name} word={w!r}: expected >=1 run, got 0"
                # Verify submatch bindings on ALL accepting runs (not just runs[0])
                for tau in runs:
                    for n in H["bns"]:
                        Qn, In, Fn = H["f"][n]
                        b = run_bound(tau, Qn)
                        got = None if b is None else w[b[0]:b[1]]
                        assert got == V[n], f"{name} word={w!r} node={n!r}: got={got!r} != V={V[n]!r}"
                for n in H["bns"]:
                    if V[n] is not None:
                        expected_types[n].add(V[n])
        # Verify L(Q_n, I_n, F_n, delta_M) == type_n(p, C) on all words up to max_len
        for n in H["bns"]:
            Qn, In, Fn = H["f"][n]
            for w in words:
                total_type_checks += 1
                runs_n = all_accepting_runs(Qn, In, Fn, H["eps"], H["sym"], w)
                in_auto = len(runs_n) > 0
                in_exp = w in expected_types[n]
                if in_exp:
                    assert in_auto, f"{name} node={n!r} u={w!r}: missing from Q_n automaton"
                elif in_auto:
                    # Wait: a subword u of length <= max_len might come from a longer w' > max_len!
                    # Verify soundness by extending u via BFS in full H to a valid witness w' in C!
                    # Find one run on u in Q_n from q1 to q2, then BFS I -> q1 and q2 -> F.
                    r_u = runs_n[0]
                    q1, q2 = r_u[0][0], r_u[-1][0]
                    # BFS prefix I -> q1
                    def find_word(starts, target):
                        prev = {s: None for s in starts}
                        dq = deque(starts)
                        while dq:
                            x = dq.popleft()
                            if x == target:
                                chs = []
                                cur = x
                                while prev[cur] is not None:
                                    pnode, ch = prev[cur]
                                    chs.append(ch)
                                    cur = pnode
                                return "".join(reversed(chs))
                            for y in H["eps"].get(x, ()):
                                if y in H["states"] and y not in prev:
                                    prev[y] = (x, "")
                                    dq.append(y)
                            for c in alpha:
                                for y in H["sym"].get((x, c), ()):
                                    if y in H["states"] and y not in prev:
                                        prev[y] = (x, c)
                                        dq.append(y)
                        return None
                    pref = find_word(H["init"], q1)
                    # BFS suffix q2 -> accept
                    def find_suffix(start, targets):
                        prev = {start: None}
                        dq = deque([start])
                        while dq:
                            x = dq.popleft()
                            if x in targets:
                                chs = []
                                cur = x
                                while prev[cur] is not None:
                                    pnode, ch = prev[cur]
                                    chs.append(ch)
                                    cur = pnode
                                return "".join(reversed(chs))
                            for y in H["eps"].get(x, ()):
                                if y in H["states"] and y not in prev:
                                    prev[y] = (x, "")
                                    dq.append(y)
                            for c in alpha:
                                for y in H["sym"].get((x, c), ()):
                                    if y in H["states"] and y not in prev:
                                        prev[y] = (x, c)
                                        dq.append(y)
                        return None
                    suff = find_suffix(q2, H["accept"])
                    assert pref is not None and suff is not None
                    wit = pref + w + suff
                    assert ctx_accepts(ctx, wit), f"Witness {wit!r} not in C!"
                    Vw = match_exact(pat, wit, memo)
                    assert Vw is not None and Vw[n] == w, (
                        f"{name} node={n!r} u={w!r} wit={wit!r}: Vw={Vw}"
                    )
    return len(cases), total_words, total_type_checks, max_states


# =====================================================================
# Verification 2: Exponential Lower Bound Family {u # u : u in {0,1}^k}
# Size of r_k is O(k), fooling set has size 2^k.
# =====================================================================
def cat_list(ps):
    assert ps
    res = ps[-1]
    for x in reversed(ps[:-1]):
        res = CAT(x, res)
    return res

def or_list(ps):
    assert ps
    res = ps[-1]
    for x in reversed(ps[:-1]):
        res = OR(x, res)
    return res

def build_lower_bound_r(k):
    B = OR(SYM("0"), SYM("1"))
    Sig = OR(B, SYM("#"))
    SigStar = STAR(Sig)
    # 0 hashes or >= 2 hashes
    no_hash = STAR(B)
    two_hash = cat_list([SigStar, SYM("#"), SigStar, SYM("#"), SigStar])
    # wrong length before or after #
    lt_k = cat_list([OR(EPS, B)] * (k - 1)) if k >= 2 else EPS
    gt_k = cat_list([B] * (k + 1) + [STAR(B)])
    bad_left = cat_list([OR(lt_k, gt_k), SYM("#"), SigStar])
    bad_right = cat_list([SigStar, SYM("#"), OR(lt_k, gt_k)])
    # mismatch at distance k+1 (0 ... # ... 1 or 1 ... # ... 0)
    mid = [Sig] * k
    mm01 = cat_list([SigStar, SYM("0")] + mid + [SYM("1"), SigStar])
    mm10 = cat_list([SigStar, SYM("1")] + mid + [SYM("0"), SigStar])
    r_k = or_list([no_hash, two_hash, bad_left, bad_right, mm01, mm10])
    return r_k, OR(r_k, SigStar)

def verify_lower_bound():
    sizes = []
    for k in range(1, 4):
        r_k, p_k = build_lower_bound_r(k)
        sz = pat_size(p_k)
        if k >= 2:
            assert sz == 32 * k + 96, f"k={k}: {sz} != {32 * k + 96}"
        sizes.append((k, sz))
        # Check exactness on all words over {0,1,#} of length <= 2*k+1
        alpha = ("0", "1", "#")
        memo = {}
        # Check for k<=2 all words up to 2*k+1, and for k=3 all {0,1}^3 # {0,1}^3 plus samples
        if k <= 2:
            for w in gen_words(alpha, 2 * k + 1):
                V = match_exact(p_k, w, memo)
                is_uu = (len(w) == 2 * k + 1 and w[k] == "#" and w[:k] == w[k + 1:] and "#" not in w[:k])
                got_uu = (V["2"] is not None)
                assert got_uu == is_uu, f"k={k} w={w!r}: got={got_uu} exp={is_uu}"
        # Check full fooling set of size 2^k for all k=1,2,3
        bin_words = gen_words(("0", "1"), k)
        bin_words = [u for u in bin_words if len(u) == k]
        assert len(bin_words) == (1 << k)
        for u in bin_words:
            Vu = match_exact(p_k, u + "#" + u, memo)
            assert Vu["2"] == u + "#" + u
        for u in bin_words:
            for v in bin_words:
                if u != v:
                    Vuv = match_exact(p_k, u + "#" + v, memo)
                    assert Vuv["2"] is None
    # Also check binary encoding 0->00, 1->01, #->11 for k=2
    enc = {"0": "00", "1": "01", "#": "11"}
    B2 = OR(CAT(SYM("0"), SYM("0")), CAT(SYM("0"), SYM("1")))
    H2 = CAT(SYM("1"), SYM("1"))
    S2 = OR(B2, H2)
    S2s = STAR(S2)
    # Odd length or invalid pair 10
    bad_tok = or_list([
        CAT(S2s, OR(SYM("0"), SYM("1"))),
        cat_list([S2s, SYM("1"), SYM("0"), STAR(OR(SYM("0"), SYM("1")))]),
    ])
    k = 2
    lt_k = OR(EPS, B2)
    gt_k = cat_list([B2, B2, B2, STAR(B2)])
    rk_bin = or_list([
        bad_tok,
        STAR(B2),
        cat_list([S2s, H2, S2s, H2, S2s]),
        cat_list([OR(lt_k, gt_k), H2, S2s]),
        cat_list([S2s, H2, OR(lt_k, gt_k)]),
        cat_list([S2s, CAT(SYM("0"), SYM("0")), S2, S2, CAT(SYM("0"), SYM("1")), S2s]),
        cat_list([S2s, CAT(SYM("0"), SYM("1")), S2, S2, CAT(SYM("0"), SYM("0")), S2s]),
    ])
    pk_bin = OR(rk_bin, STAR(OR(SYM("0"), SYM("1"))))
    memo = {}
    u2 = ["00", "01", "10", "11"]
    def e(s): return "".join(enc[c] for c in s)
    for u in u2:
        assert match_exact(pk_bin, e(u + "#" + u), memo)["2"] == e(u + "#" + u)
        for v in u2:
            if u != v:
                assert match_exact(pk_bin, e(u + "#" + v), memo)["2"] is None
    # Exhaustive check of rk_bin complement on ALL 2,047 binary strings of lengths 0..10
    # using ThompsonNFA of rk_bin (since type_2(pk_bin, {0,1}^*) = {0,1}^* \ L(rk_bin)).
    nfa_rk_bin = ThompsonNFA(rk_bin)
    def nfa_accepts(tnfa, w):
        cur = tnfa.eclose_fwd[tnfa.root_in]
        all_mask = (1 << tnfa.num_states) - 1
        for ch in w:
            cur = tnfa.fwd_step(cur, ch, all_mask)
            if not cur:
                return False
        return bool(cur & (1 << tnfa.root_out))
    for bad in ["", "0", "1", "10", "100", "1010", "00110", "00111000", "0010110000", "0010101100"]:
        assert match_exact(pk_bin, bad, memo)["2"] is None
    bin_accepted = []
    all_bin_10 = gen_words(("0", "1"), 10)
    assert len(all_bin_10) == 2047
    for w in all_bin_10:
        if not nfa_accepts(nfa_rk_bin, w):
            bin_accepted.append(w)
    exp_bin = sorted(e(u + "#" + u) for u in u2)
    assert bin_accepted == exp_bin, f"bin_accepted={bin_accepted} != {exp_bin}"
    return sizes, pat_size(pk_bin), len(all_bin_10), len(bin_accepted)


# =====================================================================
# Verification 3: PSPACE-hardness reduction p(r) = r | ({0,1}^* . eps)
# =====================================================================
def verify_pspace_reduction():
    ab = ("0", "1")
    SigStar = STAR(OR(SYM("0"), SYM("1")))
    tests = [
        ("univ-star", SigStar, True),
        ("univ-or", OR(EPS, CAT(OR(SYM("0"), SYM("1")), SigStar)), True),
        ("nonuniv-missing-1", STAR(SYM("0")), False),
        ("nonuniv-missing-00", OR(EPS, OR(SYM("0"), OR(SYM("1"), CAT(SYM("1"), SigStar)))), False),
    ]
    for name, r, is_univ in tests:
        p = OR(r, CAT(SigStar, EPS))
        memo = {}
        found = set()
        for w in gen_words(ab, 4):
            V = match_exact(p, w, memo)
            assert V is not None
            if V["22"] is not None:
                found.add(V["22"])
        exp = set() if is_univ else {""}
        assert found == exp, f"{name}: got={found}, exp={exp}"
    return len(tests)


# =====================================================================
# Verification 4: Theorem 4 — Algorithm 1 Realizations & Blowups
# =====================================================================
class EpsFreeNFA:
    def __init__(self, states, init, accept, trans):
        self.states = list(states)
        self.init = set(init)
        self.accept = set(accept)
        self.trans = trans  # (q, c) -> set of q'

    def accepts(self, w):
        cur = set(self.init)
        for ch in w:
            nxt = set()
            for q in cur:
                nxt.update(self.trans.get((q, ch), ()))
            cur = nxt
            if not cur:
                return False
        return bool(cur & self.accept)


class CompleteDFA:
    def __init__(self, states, init, accept, trans):
        self.states = list(states)
        self.init = init
        self.accept = set(accept)
        self.trans = trans  # (q, c) -> q'

    def accepts(self, w):
        q = self.init
        for ch in w:
            q = self.trans[(q, ch)]
        return q in self.accept


def le_pow2(x, exp):
    # Exact check: 0 <= x <= 2^exp without allocating 2^exp for huge exp
    if x <= 0:
        return True
    return (x - 1).bit_length() <= exp


def thompson_to_eps_free(tnfa, alpha):
    n = tnfa.num_states
    init = {tnfa.root_in}
    accept = {q for q in range(n) if tnfa.eclose_fwd[q] & (1 << tnfa.root_out)}
    trans = {}
    for q in range(n):
        ec = tnfa.eclose_fwd[q]
        for ch in alpha:
            dest = set()
            m = ec
            while m:
                lsb = m & -m
                q1 = lsb.bit_length() - 1
                dest.update(tnfa.sym.get((q1, ch), ()))
                m ^= lsb
            if dest:
                trans[(q, ch)] = dest
    return EpsFreeNFA(range(n), init, accept, trans)


def trim_eps_free(nfa, alpha):
    seen = set(nfa.init)
    dq = deque(nfa.init)
    while dq:
        q = dq.popleft()
        for ch in alpha:
            for q2 in nfa.trans.get((q, ch), ()):
                if q2 not in seen:
                    seen.add(q2)
                    dq.append(q2)
    rev = {}
    for (q, _ch), qs in nfa.trans.items():
        if q in seen:
            for q2 in qs:
                if q2 in seen:
                    rev.setdefault(q2, set()).add(q)
    co = set(nfa.accept & seen)
    dq = deque(co)
    while dq:
        q = dq.popleft()
        for q1 in rev.get(q, ()):
            if q1 not in co:
                co.add(q1)
                dq.append(q1)
    idx = {q: i for i, q in enumerate(sorted(co, key=str))}
    trans = {}
    for (q, ch), qs in nfa.trans.items():
        if q in idx:
            ds = {idx[q2] for q2 in qs if q2 in idx}
            if ds:
                trans[(idx[q], ch)] = ds
    return EpsFreeNFA(range(len(idx)), {idx[q] for q in nfa.init if q in idx}, {idx[q] for q in nfa.accept if q in idx}, trans)


def determinize_nfa(nfa, alpha):
    start = frozenset(nfa.init)
    s2i = {start: 0}
    dq = deque([start])
    trans = {}
    accept = set()
    while dq:
        S = dq.popleft()
        sid = s2i[S]
        if S & nfa.accept:
            accept.add(sid)
        for ch in alpha:
            nxt = set()
            for q in S:
                nxt.update(nfa.trans.get((q, ch), ()))
            fn = frozenset(nxt)
            if fn not in s2i:
                s2i[fn] = len(s2i)
                dq.append(fn)
            trans[(sid, ch)] = s2i[fn]
    return CompleteDFA(range(len(s2i)), 0, accept, trans)


def dfa_to_eps_free(dfa):
    return EpsFreeNFA(dfa.states, {dfa.init}, dfa.accept, {k: {v} for k, v in dfa.trans.items()})


def eps_free_product(n1, n2, alpha):
    starts = {(a, b) for a in n1.init for b in n2.init}
    seen = set(starts)
    dq = deque(starts)
    trans = {}
    while dq:
        a, b = dq.popleft()
        for ch in alpha:
            for a2 in n1.trans.get((a, ch), ()):
                for b2 in n2.trans.get((b, ch), ()):
                    st = (a2, b2)
                    trans.setdefault(((a, b), ch), set()).add(st)
                    if st not in seen:
                        seen.add(st)
                        dq.append(st)
    acc = {(a, b) for (a, b) in seen if a in n1.accept and b in n2.accept}
    return trim_eps_free(EpsFreeNFA(seen, starts, acc, trans), alpha)


def right_quotient_by_pat(nfa, pat2, alpha):
    n2 = thompson_to_eps_free(ThompsonNFA(pat2), alpha)
    # Build full reverse reachability in product of nfa and n2 to find all q with L(nfa, q) ∩ L(n2) != empty
    rev = {}
    for (q, ch), qs in nfa.trans.items():
        for (r, ch2), rs in n2.trans.items():
            if ch == ch2:
                for q2 in qs:
                    for r2 in rs:
                        rev.setdefault((q2, r2), set()).add((q, r))
    co = {(q, r) for q in nfa.accept for r in n2.accept}
    dq = deque(co)
    while dq:
        st = dq.popleft()
        for pr in rev.get(st, ()):
            if pr not in co:
                co.add(pr)
                dq.append(pr)
    r0 = next(iter(n2.init))
    new_acc = {q for q in nfa.states if (q, r0) in co}
    return EpsFreeNFA(nfa.states, nfa.init, new_acc, nfa.trans)


def left_quotient_by_sym(nfa, sym):
    new_init = set()
    for q in nfa.init:
        new_init.update(nfa.trans.get((q, sym), ()))
    return EpsFreeNFA(nfa.states, new_init, nfa.accept, nfa.trans)


def build_N_K(p1_star, p2, alpha, box):
    # Direct epsilon-free NFA N_K over alpha + (box,) for
    # K = {x box y : x in L(p1^*), y in L(p2), no w3 != eps, w4 with y=w3w4, xw3 in L(p1^*), w4 in L(p2)}
    n1 = ThompsonNFA(p1_star)
    n2 = ThompsonNFA(p2)
    m1_all = (1 << n1.num_states) - 1
    f0 = n1.eclose_fwd[n1.root_in]
    p_final, all_p, p_fwd = n2.reverse_dfa(alpha)
    start = ("pre", f0)
    seen = {start}
    dq = deque([start])
    trans = {}
    while dq:
        st = dq.popleft()
        if st[0] == "pre":
            F = st[1]
            for ch in alpha:
                F2 = n1.fwd_step(F, ch, m1_all)
                if F2:
                    nxt = ("pre", F2)
                    trans.setdefault((st, ch), set()).add(nxt)
                    if nxt not in seen:
                        seen.add(nxt)
                        dq.append(nxt)
            if F & (1 << n1.root_out):
                for P in all_p:
                    if P & (1 << n2.root_in):
                        nxt = ("post", F, P)
                        trans.setdefault((st, box), set()).add(nxt)
                        if nxt not in seen:
                            seen.add(nxt)
                            dq.append(nxt)
        else:
            _, F, P = st
            for ch in alpha:
                F2 = n1.fwd_step(F, ch, m1_all)
                for P2 in p_fwd.get((P, ch), ()):
                    if (F2 & (1 << n1.root_out)) and (P2 & (1 << n2.root_in)):
                        continue
                    nxt = ("post", F2, P2)
                    trans.setdefault((st, ch), set()).add(nxt)
                    if nxt not in seen:
                        seen.add(nxt)
                        dq.append(nxt)
    acc = {st for st in seen if st[0] == "post" and st[2] == p_final}
    return trim_eps_free(EpsFreeNFA(seen, {start}, acc, trans), alpha + (box,))


def relabel_gen_nfa(nfa_dict):
    old = sorted(nfa_dict["states"], key=str)
    mp = {q: i for i, q in enumerate(old)}
    eps = {}
    for u, vs in nfa_dict["eps"].items():
        if u in mp:
            ds = {mp[v] for v in vs if v in mp}
            if ds:
                eps[mp[u]] = ds
    sym = {}
    for (u, ch), vs in nfa_dict["sym"].items():
        if u in mp:
            ds = {mp[v] for v in vs if v in mp}
            if ds:
                sym[(mp[u], ch)] = ds
    f = {}
    for n, (Qn, In, Fn) in nfa_dict["f"].items():
        f[n] = ({mp[q] for q in Qn if q in mp}, {mp[q] for q in In if q in mp}, {mp[q] for q in Fn if q in mp})
    return {
        "states": set(range(len(old))),
        "init": {mp[q] for q in nfa_dict["init"] if q in mp},
        "accept": {mp[q] for q in nfa_dict["accept"] if q in mp},
        "eps": eps,
        "sym": sym,
        "f": f,
    }


def trim_gen_nfa(A):
    seen = set(A["init"])
    dq = deque(A["init"])
    while dq:
        u = dq.popleft()
        for v in A["eps"].get(u, ()):
            if v not in seen:
                seen.add(v); dq.append(v)
        for (x, _ch), vs in A["sym"].items():
            if x == u:
                for v in vs:
                    if v not in seen:
                        seen.add(v); dq.append(v)
    rev = {}
    for u, vs in A["eps"].items():
        if u in seen:
            for v in vs:
                if v in seen:
                    rev.setdefault(v, set()).add(u)
    for (u, _ch), vs in A["sym"].items():
        if u in seen:
            for v in vs:
                if v in seen:
                    rev.setdefault(v, set()).add(u)
    co = set(A["accept"] & seen)
    dq = deque(co)
    while dq:
        v = dq.popleft()
        for u in rev.get(v, ()):
            if u not in co:
                co.add(u); dq.append(u)
    return relabel_gen_nfa({
        "states": co,
        "init": A["init"] & co,
        "accept": A["accept"] & co,
        "eps": A["eps"],
        "sym": A["sym"],
        "f": A["f"],
    })


def alg1_run_nfa(p0, ctx, alpha):
    # Implements Vansummeren Algorithm 1 (uniquepatmatch.tex:940-980, with L977-980 fix)
    # using epsilon-free NFA contexts and the direct N_K construction (Theorem 4(a)).
    box = "#"
    assert box not in alpha
    alpha_box = alpha + (box,)
    m = pat_size(p0)
    s = len(ctx.states)
    n0 = EpsFreeNFA(ctx.states, ctx.init, ctx.accept, ctx.trans)
    log2_B = max(1, s * (1 << (m * (m + 1))))
    stats = {"calls": 0, "max_ctx": 0, "max_nk": 0}

    def H(p, nC, depth, is_transient=False):
        stats["calls"] += 1
        k = p[0]
        if not is_transient:
            assert pat_size(p) <= m
            assert 2 * depth <= m - 1
            assert len(nC.states) <= s * (1 << (m * (m - 1)))
        if len(nC.states) > stats["max_ctx"]:
            stats["max_ctx"] = len(nC.states)

        if k in ("eps", "sym", "star"):
            np = thompson_to_eps_free(ThompsonNFA(p), alpha)
            prod = eps_free_product(np, nC, alpha)
            assert len(prod.states) <= s * (1 << (m * (m + 1)))
            dfa = determinize_nfa(prod, alpha)
            assert le_pow2(len(dfa.states), log2_B)
            sym = {(q, ch): {q2} for (q, ch), q2 in dfa.trans.items()}
            qs = set(dfa.states)
            res = {"states": qs, "init": {dfa.init}, "accept": set(dfa.accept), "eps": {}, "sym": sym,
                   "f": {"": (qs, {dfa.init}, set(dfa.accept))}}
            return relabel_gen_nfa(res)

        if k == "or":
            p1, p2 = p[1], p[2]
            A1 = H(p1, nC, depth + 1)
            d1 = determinize_nfa(thompson_to_eps_free(ThompsonNFA(p1), alpha), alpha)
            comp1 = CompleteDFA(d1.states, d1.init, set(d1.states) - d1.accept, d1.trans)
            nC2 = eps_free_product(nC, dfa_to_eps_free(comp1), alpha)
            A2 = H(p2, nC2, depth + 1)
            qs = {(1, q) for q in A1["states"]} | {(2, q) for q in A2["states"]}
            init = {(1, q) for q in A1["init"]} | {(2, q) for q in A2["init"]}
            acc = {(1, q) for q in A1["accept"]} | {(2, q) for q in A2["accept"]}
            eps = {}
            for u, vs in A1["eps"].items(): eps[(1, u)] = {(1, v) for v in vs}
            for u, vs in A2["eps"].items(): eps[(2, u)] = {(2, v) for v in vs}
            sym = {}
            for (u, ch), vs in A1["sym"].items(): sym[((1, u), ch)] = {(1, v) for v in vs}
            for (u, ch), vs in A2["sym"].items(): sym[((2, u), ch)] = {(2, v) for v in vs}
            f = {"": (qs, init, acc)}
            for n, (Qn, In, Fn) in A1["f"].items():
                f["1" + n] = ({(1, q) for q in Qn}, {(1, q) for q in In}, {(1, q) for q in Fn})
            for n, (Qn, In, Fn) in A2["f"].items():
                f["2" + n] = ({(2, q) for q in Qn}, {(2, q) for q in In}, {(2, q) for q in Fn})
            res = relabel_gen_nfa({"states": qs, "init": init, "accept": acc, "eps": eps, "sym": sym, "f": f})
            assert le_pow2(len(res["states"]), m * (2 + log2_B))
            return res

        # k == "cat"
        p1, p2 = p[1], p[2]
        k1 = p1[0]
        if k1 in ("eps", "sym"):
            nC1 = right_quotient_by_pat(nC, p2, alpha)
            nC2 = nC if k1 == "eps" else left_quotient_by_sym(nC, p1[1])
            A1 = H(p1, nC1, depth + 1)
            A2 = H(p2, nC2, depth + 1)
            qs = {(1, q) for q in A1["states"]} | {(2, q) for q in A2["states"]}
            init = {(1, q) for q in A1["init"]}
            acc = {(2, q) for q in A2["accept"]}
            eps = {}
            for u, vs in A1["eps"].items(): eps[(1, u)] = {(1, v) for v in vs}
            for u, vs in A2["eps"].items(): eps[(2, u)] = {(2, v) for v in vs}
            for qf in A1["accept"]:
                eps.setdefault((1, qf), set()).update((2, qi) for qi in A2["init"])
            sym = {}
            for (u, ch), vs in A1["sym"].items(): sym[((1, u), ch)] = {(1, v) for v in vs}
            for (u, ch), vs in A2["sym"].items(): sym[((2, u), ch)] = {(2, v) for v in vs}
            f = {"": (qs, init, acc)}
            for n, (Qn, In, Fn) in A1["f"].items():
                f["1" + n] = ({(1, q) for q in Qn}, {(1, q) for q in In}, {(1, q) for q in Fn})
            for n, (Qn, In, Fn) in A2["f"].items():
                f["2" + n] = ({(2, q) for q in Qn}, {(2, q) for q in In}, {(2, q) for q in Fn})
            return relabel_gen_nfa({"states": qs, "init": init, "accept": acc, "eps": eps, "sym": sym, "f": f})

        if k1 == "star":
            nk = build_N_K(p1, p2, alpha, box)
            assert len(nk.states) <= (1 << (2 * m))
            if len(nk.states) > stats["max_nk"]:
                stats["max_nk"] = len(nk.states)
            # pi^{-1}(nC): add box self-loops
            pi_trans = {key: set(val) for key, val in nC.trans.items()}
            for q in nC.states:
                pi_trans[(q, box)] = {q}
            pi_nC = EpsFreeNFA(nC.states, nC.init, nC.accept, pi_trans)
            nI = eps_free_product(pi_nC, nk, alpha_box)
            assert len(nI.states) <= s * (1 << (m * (m + 1)))
            A_I = determinize_nfa(nI, alpha_box)
            assert le_pow2(len(A_I.states), log2_B)
            # A_T1 = A_I / ({box} . L(p2)) restricted to alpha
            n_t1 = right_quotient_by_pat(dfa_to_eps_free(A_I), CAT(SYM(box), p2), alpha_box)
            A_T1 = CompleteDFA(A_I.states, A_I.init, n_t1.accept, {(q, ch): A_I.trans[(q, ch)] for q in A_I.states for ch in alpha})
            # nC2 = (L(p1) . {box}) \ nI restricted to alpha
            n_pref = thompson_to_eps_free(ThompsonNFA(CAT(p1, SYM(box))), alpha_box)
            pstarts = {(q, r) for q in nI.init for r in n_pref.init}
            pseen = set(pstarts)
            pdq = deque(pstarts)
            while pdq:
                q, r = pdq.popleft()
                for ch in alpha_box:
                    for q2 in nI.trans.get((q, ch), ()):
                        for r2 in n_pref.trans.get((r, ch), ()):
                            if (q2, r2) not in pseen:
                                pseen.add((q2, r2)); pdq.append((q2, r2))
            c2_init = {q for (q, r) in pseen if r in n_pref.accept}
            c2_trans = {(q, ch): set(qs) for (q, ch), qs in nI.trans.items() if ch != box}
            nC2 = trim_eps_free(EpsFreeNFA(nI.states, c2_init, nI.accept, c2_trans), alpha)
            A2 = H(p2, nC2, depth + 1)
            # A = pi((A_T1 . A_box . A2) ∩ A_I)
            # A_box minimal DFA over alpha_box: states 0 (init), 1 (accept), 2 (dead)
            l_eps = {}
            l_sym = {}
            for q in A_T1.states:
                for ch in alpha:
                    l_sym[(("t", q), ch)] = {("t", A_T1.trans[(q, ch)])}
            for qf in A_T1.accept:
                l_eps.setdefault(("t", qf), set()).add(("b", 0))
            for ch in alpha_box:
                l_sym[(("b", 0), ch)] = {("b", 1 if ch == box else 2)}
                l_sym[(("b", 1), ch)] = {("b", 2)}
                l_sym[(("b", 2), ch)] = {("b", 2)}
            l_eps[("b", 1)] = {("r", qi) for qi in A2["init"]}
            for u, vs in A2["eps"].items(): l_eps[("r", u)] = {("r", v) for v in vs}
            for (u, ch), vs in A2["sym"].items(): l_sym[(("r", u), ch)] = {("r", v) for v in vs}
            raw_size = (len(A_T1.states) + 3 + len(A2["states"])) * len(A_I.states)
            assert le_pow2(raw_size, m * (2 + log2_B))
            # Reachable product with A_I, simultaneously applying pi (box -> eps)
            starts = {(("t", A_T1.init), A_I.init)}
            seen = set(starts)
            dq = deque(starts)
            p_eps = {}
            p_sym = {}
            while dq:
                u, qi = dq.popleft()
                for v in l_eps.get(u, ()):
                    st = (v, qi)
                    p_eps.setdefault((u, qi), set()).add(st)
                    if st not in seen:
                        seen.add(st); dq.append(st)
                for ch in alpha_box:
                    for v in l_sym.get((u, ch), ()):
                        st = (v, A_I.trans[(qi, ch)])
                        if ch == box:
                            p_eps.setdefault((u, qi), set()).add(st)
                        else:
                            p_sym.setdefault(((u, qi), ch), set()).add(st)
                        if st not in seen:
                            seen.add(st); dq.append(st)
            acc = {(u, qi) for (u, qi) in seen if u[0] == "r" and u[1] in A2["accept"] and qi in A_I.accept}
            f = {"": (seen, starts, acc)}
            f["1"] = (
                {(u, qi) for (u, qi) in seen if u[0] == "t"},
                {(u, qi) for (u, qi) in seen if u == ("t", A_T1.init)},
                {(u, qi) for (u, qi) in seen if u[0] == "t" and u[1] in A_T1.accept},
            )
            for n, (Qn, In, Fn) in A2["f"].items():
                f["2" + n] = (
                    {(u, qi) for (u, qi) in seen if u[0] == "r" and u[1] in Qn},
                    {(u, qi) for (u, qi) in seen if u[0] == "r" and u[1] in In},
                    {(u, qi) for (u, qi) in seen if u[0] == "r" and u[1] in Fn},
                )
            return trim_gen_nfa({"states": seen, "init": starts, "accept": acc, "eps": p_eps, "sym": p_sym, "f": f})

        if k1 == "cat":
            a, b = p1[1], p1[2]
            Ap = H(CAT(a, CAT(b, p2)), nC, depth)
            fp = Ap["f"]
            Q1 = fp["1"][0] | fp["21"][0]
            I1 = Q1 & Ap["init"]
            # Reverse reachability to accept in Ap
            co = set(Ap["accept"])
            dq = deque(co)
            rev = {}
            for u, vs in Ap["eps"].items():
                for v in vs: rev.setdefault(v, set()).add(u)
            for (u, _ch), vs in Ap["sym"].items():
                for v in vs: rev.setdefault(v, set()).add(u)
            while dq:
                v = dq.popleft()
                for u in rev.get(v, ()):
                    if u not in co:
                        co.add(u); dq.append(u)
            i22_co = fp["22"][1] & co
            # Backward epsilon-reachability to i22_co
            erev = {}
            for u, vs in Ap["eps"].items():
                for v in vs: erev.setdefault(v, set()).add(u)
            eco = set(i22_co)
            dq = deque(eco)
            while dq:
                v = dq.popleft()
                for u in erev.get(v, ()):
                    if u not in eco:
                        eco.add(u); dq.append(u)
            F1 = fp["21"][2] & eco
            f = {"": fp[""], "1": (Q1, I1, F1)}
            for n, val in fp.items():
                if n.startswith("22"): f["2" + n[2:]] = val
                elif n.startswith("1"): f["11" + n[1:]] = val
                elif n.startswith("21"): f["12" + n[2:]] = val
            return {"states": Ap["states"], "init": Ap["init"], "accept": Ap["accept"], "eps": Ap["eps"], "sym": Ap["sym"], "f": f}

        if k1 == "or":
            a, b = p1[1], p1[2]
            Ap = H(OR(CAT(a, p2), CAT(b, p2)), nC, depth, is_transient=True)
            fp = Ap["f"]
            def tup_or(t1, t2):
                return (t1[0] | t2[0], t1[1] | t2[1], t1[2] | t2[2])
            f = {"": fp[""], "1": tup_or(fp["11"], fp["21"]), "2": tup_or(fp["12"], fp["22"])}
            for n, val in fp.items():
                if n.startswith("11"): f["11" + n[2:]] = val
                elif n.startswith("21"): f["12" + n[2:]] = val
                elif n.startswith("12"):
                    f["2" + n[2:]] = tup_or(val, fp["22" + n[2:]])
            return {"states": Ap["states"], "init": Ap["init"], "accept": Ap["accept"], "eps": Ap["eps"], "sym": Ap["sym"], "f": f}

        raise ValueError(k1)

    A = H(p0, n0, 0)
    assert stats["calls"] <= (1 << m) + m, f"Calls {stats['calls']} > 2^{m}+{m}"
    return trim_gen_nfa(A), stats


def verify_alg1_nfa_impl():
    ab = ("a", "b")
    ctx_ab = sigma_star_dfa(ab)
    ctx_even_a = ContextNFA(
        [0, 1], {0}, {0},
        {(0, "a"): {1}, (1, "a"): {0}, (0, "b"): {0}, (1, "b"): {1}},
        is_dfa=True,
    )
    ctx_nfa_ab = ContextNFA(
        [0, 1, 2], {0}, {2},
        {(0, "a"): {0, 1}, (0, "b"): {0}, (1, "b"): {2}, (2, "a"): {2}, (2, "b"): {2}},
        is_dfa=False,
    )
    ctx_empty = ContextNFA([], set(), set(), {}, is_dfa=False)
    cases = [
        ("empty-alpha", EPS, (), sigma_star_dfa(()), 0),
        ("empty-ctx", CAT(SYM("a"), SYM("b")), ab, ctx_empty, 2),
        ("greedy-a", CAT(STAR(SYM("a")), OR(SYM("a"), EPS)), ab, ctx_ab, 4),
        ("vansummeren-cex", CAT(STAR(OR(SYM("a"), CAT(SYM("a"), SYM("b")))), OR(SYM("b"), EPS)), ab, ctx_ab, 4),
        ("double-star", CAT(STAR(SYM("a")), CAT(STAR(SYM("a")), SYM("b"))), ab, ctx_ab, 4),
        ("ab2", CAT(OR(SYM("a"), SYM("b")), OR(SYM("a"), SYM("b"))), ab, ctx_ab, 3),
        ("left-assoc-or", CAT(CAT(OR(SYM("a"), SYM("b")), SYM("a")), SYM("b")), ab, ctx_ab, 3),
        ("even-a-star", CAT(STAR(SYM("a")), OR(SYM("b"), EPS)), ab, ctx_even_a, 4),
        ("nfa-ctx-or", CAT(OR(SYM("a"), SYM("b")), STAR(OR(SYM("a"), SYM("b")))), ab, ctx_nfa_ab, 3),
    ]
    total_calls = 0
    for name, pat, alpha, ctx, max_len in cases:
        A, stats = alg1_run_nfa(pat, ctx, alpha)
        total_calls += stats["calls"]
        bns = bindable_nodes(pat)
        memo = {}
        for w in gen_words(alpha, max_len):
            in_ctx = ctx_accepts(ctx, w)
            V = match_exact(pat, w, memo) if in_ctx else None
            runs = all_accepting_runs(A["states"], A["init"], A["accept"], A["eps"], A["sym"], w)
            if V is None:
                assert len(runs) == 0, f"alg1 {name} w={w!r}: expected 0 runs"
            else:
                if ctx.is_dfa:
                    assert len(runs) == 1, f"alg1 {name} w={w!r}: expected 1 run, got {len(runs)}"
                else:
                    assert len(runs) >= 1, f"alg1 {name} w={w!r}: expected >=1 run"
                for tau in runs:
                    for n in bns:
                        Qn, _, _ = A["f"][n]
                        b = run_bound(tau, Qn)
                        got = None if b is None else w[b[0]:b[1]]
                        assert got == V[n], f"alg1 {name} w={w!r} n={n!r}: {got!r} != {V[n]!r}"
    return len(cases), total_calls


def verify_alg1_abk_trace():
    # Exact Algorithm 1 context-DFA state-count trace on right- and left-associated (a|b)^k
    # under literal unminimized product intersection with minimal complete DFAs for complement(L(p1))
    # and size-preserving DFA left quotient {sigma} \ C (and right quotient C / L(p2)).
    def trace(p, ctx_sz, subs):
        k = p[0]
        if k in ("eps", "sym"):
            return (subs, ctx_sz)
        if k == "or":
            p1, p2 = p[1], p[2]
            # Minimize complete DFA for L(p1) over {a,b}
            d1 = determinize_nfa(thompson_to_eps_free(ThompsonNFA(p1), ("a", "b")), ("a", "b"))
            # Exact Hopcroft/partition minimization of d1
            P = [s for s in (set(d1.accept), set(d1.states) - set(d1.accept)) if s]
            changed = True
            while changed:
                changed = False
                s2b = {q: i for i, blk in enumerate(P) for q in blk}
                nxtP = []
                for blk in P:
                    groups = {}
                    for q in blk:
                        sig = (s2b[d1.trans[(q, "a")]], s2b[d1.trans[(q, "b")]])
                        groups.setdefault(sig, set()).add(q)
                    if len(groups) > 1:
                        changed = True
                    nxtP.extend(groups.values())
                P = nxtP
            comp_min_sz = len(P)
            r1 = trace(p1, ctx_sz, subs)
            r2 = trace(p2, ctx_sz * comp_min_sz, subs + 1)
            return (max(r1[0], r2[0]), max(r1[1], r2[1]))
        p1, p2 = p[1], p[2]
        if p1[0] in ("eps", "sym"):
            r1 = trace(p1, ctx_sz, subs)
            r2 = trace(p2, ctx_sz, subs)
            return (max(r1[0], r2[0]), max(r1[1], r2[1]))
        if p1[0] == "cat":
            return trace(CAT(p1[1], CAT(p1[2], p2)), ctx_sz, subs)
        if p1[0] == "or":
            return trace(OR(CAT(p1[1], p2), CAT(p1[2], p2)), ctx_sz, subs)
        raise ValueError(p1[0])

    out = []
    fact = 2  # 2!
    for k in range(1, 5):
        fact *= (k + 2)  # (k+2)!
        ab = OR(SYM("a"), SYM("b"))
        pr = ab
        pl = ab
        for _ in range(k - 1):
            pr = CAT(ab, pr)
            pl = CAT(pl, ab)
        sr, cr = trace(pr, 1, 0)
        sl, cl = trace(pl, 1, 0)
        exp = fact // 2
        assert sr == k and sl == k
        assert cr == exp and cl == exp, f"k={k}: got {(cr, cl)}, exp {exp}"
        out.append((k, sr, cr))
    return out


def verify_alg1_quotient_blowup():
    # Realizable single-step DFA blowup on p_1^* . p_2 = a^* . (0|1)^* over {a, 0, 1}:
    # C_n = {a^i v : 0 <= i < n, v in {0,1}^*, forall j == i (mod n) => v_j = 1}.
    # Both C_n and I = M(lambda, a^* . (0|1)^*, C_n) have exact (n^2 + n + 1)-state DFAs,
    # while C_2 = (a^* . {#}) \ I has minimal DFA size >= 2^n.
    box = "#"
    results = []
    for n in (2, 3, 4):
        dead = ("d",)
        states = [("q", i) for i in range(n)] + [("r", i, t) for i in range(n) for t in range(n)] + [dead]
        assert len(states) == n * n + n + 1

        # DFA for C_n over {a, 0, 1}
        t_C = {}
        for i in range(n):
            t_C[(("q", i), "a")] = ("q", i + 1) if i + 1 < n else dead
            t_C[(("q", i), "1")] = ("r", i, 1)
            t_C[(("q", i), "0")] = dead if i == 0 else ("r", i, 1)
            for t in range(n):
                nt = (t + 1) if (t + 1) < n else 0
                t_C[(("r", i, t), "a")] = dead
                t_C[(("r", i, t), "1")] = ("r", i, nt)
                t_C[(("r", i, t), "0")] = dead if t == i else ("r", i, nt)
        for ch in ("a", "0", "1"):
            t_C[(dead, ch)] = dead
        acc_C = {("q", i) for i in range(n)} | {("r", i, t) for i in range(n) for t in range(n)}
        D_C = CompleteDFA(states, ("q", 0), acc_C, t_C)

        # DFA for I over {a, 0, 1, #}
        t_I = {}
        for i in range(n):
            t_I[(("q", i), "a")] = ("q", i + 1) if i + 1 < n else dead
            t_I[(("q", i), box)] = ("r", i, 0)
            t_I[(("q", i), "0")] = dead
            t_I[(("q", i), "1")] = dead
            for t in range(n):
                nt = (t + 1) if (t + 1) < n else 0
                t_I[(("r", i, t), "a")] = dead
                t_I[(("r", i, t), box)] = dead
                t_I[(("r", i, t), "1")] = ("r", i, nt)
                t_I[(("r", i, t), "0")] = dead if t == i else ("r", i, nt)
        for ch in ("a", "0", "1", box):
            t_I[(dead, ch)] = dead
        acc_I = {("r", i, t) for i in range(n) for t in range(n)}
        D_I = CompleteDFA(states, ("q", 0), acc_I, t_I)

        def in_Cn_spec(w):
            i = 0
            while i < len(w) and w[i] == "a":
                i += 1
            if i >= n:
                return False
            v = w[i:]
            if any(ch not in ("0", "1") for ch in v):
                return False
            return all(v[j] == "1" for j in range(i, len(v), n))

        def in_I_spec(w):
            if w.count(box) != 1:
                return False
            x, y = w.split(box)
            if any(ch != "a" for ch in x) or any(ch not in ("0", "1") for ch in y):
                return False
            if not D_C.accepts(x + y):
                return False
            # Explicit longest-match predicate c(x, y) from Prop. prop:kleenecon
            for cut in range(1, len(y) + 1):
                w3, w4 = y[:cut], y[cut:]
                if all(ch == "a" for ch in x + w3) and all(ch in ("0", "1") for ch in w4):
                    return False
            return True

        check_len = 4 if n == 2 else 5
        for w in gen_words(("a", "0", "1"), check_len):
            assert D_C.accepts(w) == in_Cn_spec(w)
        if n in (2, 3):
            for w in gen_words(("a", "0", "1", box), check_len):
                assert D_I.accepts(w) == in_I_spec(w)
        else:
            for i in range(n + 1):
                for v in gen_words(("0", "1"), n):
                    w = "a" * i + box + v
                    assert D_I.accepts(w) == in_I_spec(w)
            for bad in ["", "a", "0", box + "a", "a" + box + box + "1", "0" + box + "1", "a0" + box + "1"]:
                assert not D_I.accepts(bad)

        # Compute C_2 = (a^* . {#}) \ I directly by NFA left quotient + subset construction on D_I
        i0_set = set()
        for i in range(n + 2):
            q = D_I.init
            for _ in range(i):
                q = D_I.trans[(q, "a")]
            q = D_I.trans[(q, box)]
            i0_set.add(q)
        nfa_C2 = EpsFreeNFA(states, i0_set, acc_I, {(q, ch): {D_I.trans[(q, ch)]} for q in states for ch in ("0", "1")})
        D_C2 = determinize_nfa(nfa_C2, ("0", "1"))

        # Check 2^n pairwise Myhill-Nerode inequivalent prefixes via explicit z^(i) = 0^i 1 0^(n-1-i)
        prefs = [w for w in gen_words(("0", "1"), n) if len(w) == n]
        suffs = ["0" * i + "1" + "0" * (n - 1 - i) for i in range(n)]
        sigs = {tuple(D_C2.accepts(x + z) for z in suffs) for x in prefs}
        assert len(sigs) == (1 << n), f"n={n}: got {len(sigs)} != {1 << n}"
        results.append((n, len(D_C.states), len(D_I.states), len(D_C2.states), len(sigs)))
    return results


def main():
    nodes, imports = ast_self_audit(__file__)
    cases, words, tchecks, max_st = run_hyperautomaton_suite()
    lb_sizes, lb_bin_sz, bin_tot, bin_acc = verify_lower_bound()
    ps_cases = verify_pspace_reduction()
    a1_cases, a1_calls = verify_alg1_nfa_impl()
    abk_trace = verify_alg1_abk_trace()
    q_blow = verify_alg1_quotient_blowup()
    print(f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports}")
    print(f"HYPERAUTO_SUITE={cases} WORDS={words} TYPE_CHECKS={tchecks} MAX_STATES={max_st}")
    print(f"LOWER_BOUND_SIZES={lb_sizes} BIN_K2_SIZE={lb_bin_sz} BIN_LEN10={bin_tot} BIN_ACC={bin_acc}")
    print(f"PSPACE_GADGET_CASES={ps_cases}")
    print(f"ALG1_NFA_CASES={a1_cases} ALG1_NFA_CALLS={a1_calls} ALG1_ABK_TRACE={abk_trace}")
    print(f"QUOTIENT_BLOWUP={q_blow}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
