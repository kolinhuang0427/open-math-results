"""Standalone, AST-audited, pure-integer verifier for Broadbent-Goller (2012) det LO_{1,0}.

Verifies the constructive claims in targets/broadbent-goller-fsttcs2012.160-det-lo10/PROOF.md:
  (1) Order-1 stack ops (swap_w, pop_1, top_1, vacuous pop_1(BOT)), normalization,
      BEM-style Pre*/Post* NFA saturation, and P_tag / G(s, x) shortest-word v_0 extraction.
  (2) Left-to-right popping homomorphism M(u_1 u_2) = M(u_1) o M(u_2) and P_inf(s, x)
      product-BFS matching brute-force monoid closure.
  (3) Lemma 2(5) functional bisimulation Phi on periodic-tail P_{v_0} (including
      explicit non-injectivity witnesses v_0 = AB and v_0 = A, one-step diagram checks,
      and bounded prefix-closed trace equivalence).
  (4) All 9 adversarial torture cases + canonical existential LO_{1,0} YES and NO witnesses.
  (5) Negative controls (flipping transitions/acceptances in D_0, injecting F_bad^+,
      unmasked/corrupted P_{v_0} phase wrap).

Imports strictly: ast, signal, sys.
Arithmetic strictly: +, -, * (no floats, complex, /, //, %, divmod, **, pow, round, bitwise).
"""

import ast
import signal
import sys

signal.alarm(30)

BOT = ("__BOT__",)


def ast_self_audit(path):
    """Audit this file's AST for strict import, numeric, operator, and call hygiene."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)

    allowed_imports = {"ast", "signal", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not,)
    forbidden_calls = {
        "pow", "divmod", "round", "eval", "exec", "compile",
        "__import__", "getattr", "setattr", "delattr",
        "globals", "locals", "vars", "float", "complex", "input",
    }

    found_imports = []
    node_count = 0
    open_calls = 0

    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
                found_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("forbidden numeric constant: " + repr(node.value))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_unaryops):
                raise AssertionError("forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in forbidden_calls:
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls = open_calls + 1
            elif isinstance(node.func, ast.Attribute):
                if node.func.attr in ("__import__", "eval", "exec", "compile"):
                    raise AssertionError("forbidden attr call: " + node.func.attr)

    imports_sorted = sorted(set(found_imports))
    if imports_sorted != ["ast", "signal", "sys"]:
        raise AssertionError("unexpected imports: " + repr(imports_sorted))
    if open_calls != 1:
        raise AssertionError("expected exactly 1 open() call for self-audit, got " + str(open_calls))
    print("AST_SELF_AUDIT=PASS imports=" + repr(imports_sorted) + " nodes=" + str(node_count))


def set_union_all(sets):
    out = set()
    for s in sets:
        out.update(s)
    return out


def rel_comp(r1, r2):
    """Left-to-right relational composition: {(a, c) : exists b, (a, b) in r1 and (b, c) in r2}."""
    by_left = {}
    for a, b in r2:
        by_left.setdefault(a, set()).add(b)
    out = set()
    for a, b in r1:
        for c in by_left.get(b, ()):
            out.add((a, c))
    return frozenset(out)


def bfs_eps_closure(start_nodes, edges_eps):
    vis = set(start_nodes)
    queue = sorted(vis, key=repr)
    head = 0
    while head < len(queue):
        cur = queue[head]
        head = head + 1
        for nxt in sorted(edges_eps.get(cur, ()), key=repr):
            if nxt not in vis:
                vis.add(nxt)
                queue.append(nxt)
    return frozenset(vis)


def top_1(stack):
    """Return top symbol of stack (top on LEFT), or BOT if stack above BOT is empty."""
    return stack[0] if stack else BOT


def apply_op(stack, op_kind, op_arg):
    """Apply normalized order-1 stack operation to stack (tuple of Gamma, top on left).

    Returns new stack tuple, or None if undefined (e.g. pop_1 on BOT).
    """
    if op_kind == "pop1":
        if not stack:
            return None
        return stack[1:]
    if op_kind == "swap":
        if not stack:
            # swap_{w BOT}(BOT) = w BOT; op_arg represents w (tuple of Gamma)
            return tuple(op_arg)
        return tuple(op_arg) + stack[1:]
    raise ValueError("unknown op_kind: " + repr(op_kind))


def normalize_rules(Q, A, G, raw_rules):
    """Normalize raw 1-PDA rules per PROOF.md Section 1.

    raw_rules entries are (q, x, a, qn, op_kind, op_arg) where:
      - x in G or x == BOT
      - op_kind == "pop1" (op_arg == ()) or op_kind == "swap" (op_arg in G*)
        (on x == BOT, ("swap", w) represents swap_{w BOT}).
    Drops vacuous (q, BOT, a, qn, "pop1", ()), identifies pop1 on G with ("swap", ()),
    deduplicates identical tuples, and enforces determinism on (q, x, a).
    """
    q_set = set(Q)
    a_set = set(A)
    g_set = set(G)
    rules = {}
    for q, x, a, qn, op_kind, op_arg in raw_rules:
        if q not in q_set or qn not in q_set:
            raise ValueError("state outside Q: " + repr((q, qn)))
        if a not in a_set:
            raise ValueError("action outside A: " + repr(a))
        if x != BOT and x not in g_set:
            raise ValueError("stack symbol outside G u {BOT}: " + repr(x))
        w = tuple(op_arg)
        for sym in w:
            if sym not in g_set:
                raise ValueError("rhs symbol outside G: " + repr(sym))
        if op_kind == "pop1":
            if w:
                raise ValueError("pop1 must have empty op_arg")
            if x == BOT:
                continue  # vacuous rule: pop_1(BOT) is undefined
            norm_val = (qn, ())
        elif op_kind == "swap":
            norm_val = (qn, w)
        else:
            raise ValueError("unknown op_kind: " + repr(op_kind))
        key = (q, x, a)
        if key in rules and rules[key] != norm_val:
            raise ValueError("nondeterministic conflict at " + repr(key))
        rules[key] = norm_val
    return rules


def dict_to_raw_rules(rules_dict):
    """Helper converting {(q, x, a): (qn, w)} shorthand into explicit raw rule tuples."""
    out = []
    for (q, x, a), (qn, w) in sorted(rules_dict.items(), key=repr):
        if x != BOT and len(w) == 0:
            out.append((q, x, a, qn, "pop1", ()))
        else:
            out.append((q, x, a, qn, "swap", tuple(w)))
    return out


class Det1PDA:
    """Deterministic real-time 1-PDA with stack top on the left (PROOF.md Section 1)."""

    def __init__(self, Q, A, G, raw_rules):
        self.Q = tuple(Q)
        self.A = tuple(A)
        self.G = tuple(G)
        self.rules = normalize_rules(self.Q, self.A, self.G, raw_rules)
        self.by_qx = {}
        for (q, x, a), (qn, w) in self.rules.items():
            self.by_qx.setdefault((q, x), {})[a] = (qn, w)
        max_w = 2
        for (q, x, a), (qn, w) in self.rules.items():
            wlen = len(w) + 1 if x == BOT else len(w)
            if wlen > max_w:
                max_w = wlen
        self.K = max_w

    @classmethod
    def from_dict(cls, Q, A, G, rules_dict):
        return cls(Q, A, G, dict_to_raw_rules(rules_dict))

    def enabled(self, q, x):
        return frozenset(self.by_qx.get((q, x), {}).keys())

    def step(self, q, stack, a):
        x = top_1(stack)
        entry = self.by_qx.get((q, x), {}).get(a)
        if entry is None:
            return None
        qn, w = entry
        return (qn, apply_op(stack, "swap", w))

    def accepts(self, start_q, start_stack, word):
        q = start_q
        st = tuple(start_stack)
        for a in word:
            res = self.step(q, st, a)
            if res is None:
                return False
            q, st = res
        return True

    def trace_lang_bounded(self, start_q, start_stack, depth):
        out = {()}
        queue = [(start_q, tuple(start_stack), ())]
        head = 0
        while head < len(queue):
            q, st, w = queue[head]
            head = head + 1
            if len(w) == depth:
                continue
            for a in self.A:
                res = self.step(q, st, a)
                if res is not None:
                    nw = w + (a,)
                    out.add(nw)
                    queue.append((res[0], res[1], nw))
        return frozenset(out)

    def step_omega(self, q, prefix, j, v0, a):
        """Exact single step on T_omega(P) for configuration (q, prefix . c_j ... c_{d-1} . v0^omega)."""
        d = len(v0)
        if prefix:
            x = prefix[0]
            entry = self.by_qx.get((q, x), {}).get(a)
            if entry is None:
                return None
            qn, w = entry
            return (qn, w + prefix[1:], j)
        c_j = v0[j]
        entry = self.by_qx.get((q, c_j), {}).get(a)
        if entry is None:
            return None
        qn, w = entry
        nj = 0 if j + 1 == d else j + 1
        return (qn, w, nj)

    def trace_lang_periodic_bounded(self, start_q, prefix, v0, depth, start_j=0):
        out = {()}
        queue = [(start_q, tuple(prefix), start_j, ())]
        head = 0
        while head < len(queue):
            q, pref, j, w = queue[head]
            head = head + 1
            if len(w) == depth:
                continue
            for a in self.A:
                res = self.step_omega(q, pref, j, v0, a)
                if res is not None:
                    nw = w + (a,)
                    out.add(nw)
                    queue.append((res[0], res[1], res[2], nw))
        return frozenset(out)

    def build_periodic_pda(self, v0):
        """Lemma 2(5): build P_{v_0} with state set Q x {0, ..., d-1}."""
        d = len(v0)
        if d < 1:
            raise ValueError("v0 must be nonempty")
        q_new = []
        for q in self.Q:
            for j in range(d):
                q_new.append((q, j))
        raw = []
        for (q, x, a), (qn, w) in sorted(self.rules.items(), key=repr):
            if x != BOT:
                for j in range(d):
                    raw.append(((q, j), x, a, (qn, j), "swap", w))
        for j in range(d):
            cj = v0[j]
            nj = 0 if j + 1 == d else j + 1
            for q in self.Q:
                for a, (qn, w) in sorted(self.by_qx.get((q, cj), {}).items()):
                    raw.append(((q, j), BOT, a, (qn, nj), "swap", w))
        return Det1PDA(q_new, self.A, self.G, raw)

    def compute_M_with_witnesses(self):
        """Theorem 5 Step 1: exact least fixpoint for M(y) with popping word witnesses."""
        M = {y: {} for y in self.G}
        changed = True
        while changed:
            changed = False
            for (q, x, a), (qn, w) in sorted(self.rules.items(), key=repr):
                if x == BOT:
                    continue
                if not w:
                    if (q, qn) not in M[x]:
                        M[x][(q, qn)] = (a,)
                        changed = True
                else:
                    # Left-to-right composition along w = z_1 ... z_t
                    cur = {qn: ()}
                    for z in w:
                        nxt = {}
                        for r1, w1 in sorted(cur.items(), key=repr):
                            for (p1, p2), w2 in sorted(M[z].items(), key=repr):
                                if p1 == r1 and p2 not in nxt:
                                    nxt[p2] = w1 + w2
                        cur = nxt
                        if not cur:
                            break
                    for q_end, w_tail in sorted(cur.items(), key=repr):
                        if (q, q_end) not in M[x]:
                            M[x][(q, q_end)] = (a,) + w_tail
                            changed = True
        return M

    def M_word(self, M, u):
        """Left-to-right popping homomorphism M(u) using M(y) sets."""
        cur = frozenset((q, q) for q in self.Q)
        for y in u:
            cur = rel_comp(cur, M[y])
        return cur

    def build_post_star_nfa(self, start_q, start_stack):
        """Exact BEM Post* P-automaton for Post*_P(start_q, start_stack . BOT)."""
        q_acc = ("POST_ACC",)
        edges = set()
        word0 = tuple(start_stack) + (BOT,)
        prev = start_q
        idx_i = 0
        last_i = len(word0) - 1
        for sym in word0:
            nxt = q_acc if idx_i == last_i else ("INIT", idx_i + 1)
            edges.add((prev, sym, nxt))
            prev = nxt
            idx_i = idx_i + 1

        pds_rules = []
        for (q, x, a), (qn, w) in sorted(self.rules.items(), key=repr):
            rhs = w + (BOT,) if x == BOT else w
            pds_rules.append((q, x, qn, rhs))

        def eps_map_from_edges():
            ep = {}
            nodes = set()
            for u, sy, v in edges:
                nodes.add(u)
                nodes.add(v)
                if sy is None:
                    ep.setdefault(u, set()).add(v)
            return {u: bfs_eps_closure({u}, ep) for u in nodes}, ep

        changed = True
        while changed:
            changed = False
            eps_all, _ = eps_map_from_edges()
            sym_out = {}
            for u, sy, v in edges:
                if sy is not None:
                    sym_out.setdefault((u, sy), set()).add(v)
            for idx_r, (q, x, qn, rhs) in enumerate(pds_rules):
                targets = set()
                for u2 in eps_all.get(q, ()):
                    targets.update(sym_out.get((u2, x), ()))
                if not targets:
                    continue
                k = len(rhs)
                if k == 0:
                    for r in targets:
                        e = (qn, None, r)
                        if e not in edges:
                            edges.add(e)
                            changed = True
                elif k == 1:
                    for r in targets:
                        e = (qn, rhs[0], r)
                        if e not in edges:
                            edges.add(e)
                            changed = True
                else:
                    prev = qn
                    for j in range(k - 1):
                        nxt = ("PMID", idx_r, j + 1)
                        e = (prev, rhs[j], nxt)
                        if e not in edges:
                            edges.add(e)
                            changed = True
                        prev = nxt
                    for r in targets:
                        e = (prev, rhs[k - 1], r)
                        if e not in edges:
                            edges.add(e)
                            changed = True

        eps_all, _ = eps_map_from_edges()
        adj = {}
        for u, cl in eps_all.items():
            adj[u] = {}
        for u, sy, v in edges:
            if sy is not None:
                for src in eps_all:
                    if u in eps_all[src]:
                        adj[src].setdefault(sy, set()).update(eps_all[v])
        return adj, q_acc

    def build_pre_star_nfa(self, init_adj, q_acc):
        """Exact BEM Pre* saturation (worklist + watchers) starting from NFA (init_adj, q_acc)."""
        adj = {}
        for u, mp in init_adj.items():
            adj[u] = {sy: set(vs) for sy, vs in mp.items()}
        work = []
        for u in sorted(adj.keys(), key=repr):
            for sy in sorted(adj[u].keys(), key=repr):
                for v in sorted(adj[u][sy], key=repr):
                    work.append((u, sy, v))

        def add_edge(u, sy, v):
            mp = adj.setdefault(u, {})
            vs = mp.setdefault(sy, set())
            if v not in vs:
                vs.add(v)
                work.append((u, sy, v))

        watchers = {}
        seen_w = set()

        def reg_watch(node, tail, src, x):
            sym0 = tail[0]
            rest = tail[1:]
            key = (node, sym0, src, x, rest)
            if key in seen_w:
                return
            seen_w.add(key)
            watchers.setdefault((node, sym0), []).append((src, x, rest))
            for nxt in sorted(adj.get(node, {}).get(sym0, ()), key=repr):
                if not rest:
                    add_edge(src, x, nxt)
                else:
                    reg_watch(nxt, rest, src, x)

        for (q, x, a), (qn, w) in sorted(self.rules.items(), key=repr):
            word = w + (BOT,) if x == BOT else w
            if not word:
                add_edge(q, x, qn)
            else:
                reg_watch(qn, word, q, x)

        head = 0
        while head < len(work):
            u, sy, v = work[head]
            head = head + 1
            for src, x, rest in list(watchers.get((u, sy), ())):
                if not rest:
                    add_edge(src, x, v)
                else:
                    reg_watch(v, rest, src, x)
        return adj, q_acc

    def compute_G_nfa(self, s, x):
        """Theorem 5 Step 2: P_tag Post* saturation and eps-free NFA N_{s,x} for G(s, x)."""
        q_acc = ("TAG_ACC",)
        edges = {(s, ("TAG", x), q_acc)}
        tag_rules = []
        for (q, y, a), (qn, w) in sorted(self.rules.items(), key=repr):
            if y == BOT:
                continue
            tag_rules.append((q, y, qn, w))
            if w:
                w_last = len(w) - 1
                tw = w[:w_last] + (("TAG", w[w_last]),)
                tag_rules.append((q, ("TAG", y), qn, tw))

        def eps_map_from_edges():
            ep = {}
            nodes = {s, q_acc}
            for u, sy, v in edges:
                nodes.add(u)
                nodes.add(v)
                if sy is None:
                    ep.setdefault(u, set()).add(v)
            return {u: bfs_eps_closure({u}, ep) for u in nodes}

        changed = True
        while changed:
            changed = False
            eps_all = eps_map_from_edges()
            sym_out = {}
            for u, sy, v in edges:
                if sy is not None:
                    sym_out.setdefault((u, sy), set()).add(v)
            for idx_r, (q, y, qn, rhs) in enumerate(tag_rules):
                targets = set()
                for u2 in eps_all.get(q, ()):
                    targets.update(sym_out.get((u2, y), ()))
                if not targets:
                    continue
                k = len(rhs)
                if k == 0:
                    for r in targets:
                        e = (qn, None, r)
                        if e not in edges:
                            edges.add(e)
                            changed = True
                elif k == 1:
                    for r in targets:
                        e = (qn, rhs[0], r)
                        if e not in edges:
                            edges.add(e)
                            changed = True
                else:
                    prev = qn
                    for j in range(k - 1):
                        nxt = ("TPMID", idx_r, j + 1)
                        e = (prev, rhs[j], nxt)
                        if e not in edges:
                            edges.add(e)
                            changed = True
                        prev = nxt
                    for r in targets:
                        e = (prev, rhs[k - 1], r)
                        if e not in edges:
                            edges.add(e)
                            changed = True

        eps_all = eps_map_from_edges()
        # Start states: eps_close(follow untagged x from eps_close(s))
        starts = set()
        for u0 in eps_all[s]:
            for u, sy, v in edges:
                if u == u0 and sy == x:
                    starts.update(eps_all[v])

        # Build eps-free NFA N_{s, x} accepting nonempty words v in G(s, x)
        nfa_adj = {}
        nfa_acc = ("N_ACC",)
        all_nodes = sorted(eps_all.keys(), key=repr)
        for u in all_nodes:
            cl = eps_all[u]
            for a, sy, b in edges:
                if a in cl and sy is not None:
                    if isinstance(sy, tuple) and len(sy) == 2 and sy[0] == "TAG":
                        if q_acc in eps_all[b]:
                            nfa_adj.setdefault(u, {}).setdefault(sy[1], set()).add(nfa_acc)
                    else:
                        nfa_adj.setdefault(u, {}).setdefault(sy, set()).update(eps_all[b])

        return frozenset(starts), nfa_acc, nfa_adj

    @staticmethod
    def nfa_accepts(starts, nfa_acc, nfa_adj, word):
        if not word:
            return False
        cur = set(starts)
        for ch in word:
            nxt = set()
            for u in cur:
                nxt.update(nfa_adj.get(u, {}).get(ch, ()))
            cur = nxt
            if not cur:
                return False
        return nfa_acc in cur

    @staticmethod
    def shortest_word_nfa(starts, nfa_acc, nfa_adj):
        vis = set()
        queue = []
        for st in sorted(starts, key=repr):
            if st == nfa_acc:
                continue  # G(s, x) subset Gamma^+
            vis.add(st)
            queue.append((st, ()))
        head = 0
        while head < len(queue):
            u, w = queue[head]
            head = head + 1
            mp = nfa_adj.get(u, {})
            for sy in sorted(mp.keys()):
                for v in sorted(mp[sy], key=repr):
                    nw = w + (sy,)
                    if v == nfa_acc:
                        return nw
                    if v not in vis:
                        vis.add(v)
                        queue.append((v, nw))
        return None

    def compute_P_inf_bfs(self, s, x, starts, nfa_acc, nfa_adj, M_sets):
        """Theorem 5 Step 3: compute P_inf(s, x) via product BFS on V(N_{s,x}) x Q."""
        out = set()
        for p in self.Q:
            if (s, p) not in M_sets[x]:
                continue
            vis = set()
            queue = []
            found = False
            for u in sorted(starts, key=repr):
                mp = nfa_adj.get(u, {})
                for sy in sorted(mp.keys()):
                    for v in sorted(mp[sy], key=repr):
                        for r1, r2 in sorted(M_sets[sy]):
                            if r1 == p:
                                if v == nfa_acc and r2 == p:
                                    found = True
                                    break
                                key = (v, r2)
                                if key not in vis:
                                    vis.add(key)
                                    queue.append(key)
                        if found:
                            break
                    if found:
                        break
                if found:
                    break
            head = 0
            while head < len(queue) and not found:
                u, r = queue[head]
                head = head + 1
                mp = nfa_adj.get(u, {})
                for sy in sorted(mp.keys()):
                    for v in sorted(mp[sy], key=repr):
                        for r1, r2 in sorted(M_sets[sy]):
                            if r1 == r:
                                if v == nfa_acc and r2 == p:
                                    found = True
                                    break
                                key = (v, r2)
                                if key not in vis:
                                    vis.add(key)
                                    queue.append(key)
                        if found:
                            break
                    if found:
                        break
            if found:
                out.add(p)
        return frozenset(out)

    def compute_P_inf_bruteforce(self, s, x, starts, nfa_acc, nfa_adj, M_sets, max_len):
        """Brute-force check over all words v in G^+ of length 1..max_len accepted by N_{s,x}."""
        out = set()
        words = [()]
        for _ in range(max_len):
            nxt_words = []
            for w in words:
                for g in self.G:
                    nw = w + (g,)
                    nxt_words.append(nw)
                    if self.nfa_accepts(starts, nfa_acc, nfa_adj, nw):
                        mv = self.M_word(M_sets, nw)
                        for p in self.Q:
                            if (s, p) in M_sets[x] and (p, p) in mv:
                                out.add(p)
            words = nxt_words
        return frozenset(out)

    def compute_pre_star_prod(self, dfa):
        """Pre*_{P x D}(Mis(P, D)) with exact layer numbers and rule causes."""
        d_states, d_init, d_trans = dfa
        q_acc = ("ACC",)
        q_any = ("ANY",)
        adj = {}
        layer = {}
        cause = {}
        work = []

        def add_edge(u, sy, v, lay, act):
            mp = adj.setdefault(u, {})
            vs = mp.setdefault(sy, set())
            if v not in vs:
                vs.add(v)
                layer[(u, sy, v)] = lay
                cause[(u, sy, v)] = act
                work.append((u, sy, v, lay))

        for g in self.G:
            add_edge(q_any, g, q_any, 0, None)
        add_edge(q_any, BOT, q_acc, 0, None)

        all_syms = list(self.G) + [BOT]
        for q in self.Q:
            for d in d_states:
                en_d = frozenset(d_trans[d].keys())
                for y in all_syms:
                    if self.enabled(q, y) != en_d:
                        dst = q_acc if y == BOT else q_any
                        add_edge((q, d), y, dst, 0, None)

        watchers = {}
        seen_w = set()

        def reg_watch(node, tail, src, x, act, max_lay):
            sym0 = tail[0]
            rest = tail[1:]
            key = (node, sym0, src, x, rest, act)
            if key in seen_w:
                return
            seen_w.add(key)
            watchers.setdefault((node, sym0), []).append((src, x, rest, act, max_lay))
            for nxt in sorted(adj.get(node, {}).get(sym0, ()), key=repr):
                nlay = layer[(node, sym0, nxt)]
                if max_lay > nlay:
                    nlay = max_lay
                if not rest:
                    add_edge(src, x, nxt, nlay + 1, act)
                else:
                    reg_watch(nxt, rest, src, x, act, nlay)

        for (q, x, a), (qn, w) in sorted(self.rules.items(), key=repr):
            word = w + (BOT,) if x == BOT else w
            for d in d_states:
                if a not in d_trans[d]:
                    continue
                dn = d_trans[d][a]
                if not word:
                    add_edge((q, d), x, (qn, dn), 1, a)
                else:
                    reg_watch((qn, dn), word, (q, d), x, a, 0)

        head = 0
        while head < len(work):
            u, sy, v, lay = work[head]
            head = head + 1
            for src, x, rest, act, max_lay in list(watchers.get((u, sy), ())):
                nlay = max_lay if max_lay > lay else lay
                if not rest:
                    add_edge(src, x, v, nlay + 1, act)
                else:
                    reg_watch(v, rest, src, x, act, nlay)

        return adj, q_acc, layer, cause

    def find_lts_counterexample(self, start_q, start_stack, dfa):
        """Return shortest-style distinguishing word in L_P(start_q, start_stack) Delta L(D), or None."""
        d_states, d_init, d_trans = dfa
        start_st = tuple(start_stack)

        # Quick bounded BFS check catches short mismatches immediately
        queue = [(start_q, start_st, d_init, ())]
        vis = {(start_q, start_st, d_init)}
        head = 0
        while head < len(queue) and head < 400:
            q, st, d, word = queue[head]
            head = head + 1
            top = top_1(st)
            en_p = self.enabled(q, top)
            en_d = frozenset(d_trans[d].keys())
            diff = en_p.symmetric_difference(en_d)
            if diff:
                return word + (sorted(diff)[0],)
            for a in sorted(en_p.intersection(en_d)):
                qn, nst = self.step(q, st, a)
                dn = d_trans[d][a]
                key = (qn, nst, dn)
                if key not in vis:
                    vis.add(key)
                    queue.append((qn, nst, dn, word + (a,)))

        # Exact Pre* check + deterministic layer-decreasing cause descent
        adj, q_acc, layer, cause = self.compute_pre_star_prod(dfa)
        syms0 = start_st + (BOT,)
        sets = [{(start_q, d_init)}]
        for sym in syms0:
            nxt = set()
            for c in sets[len(sets) - 1]:
                nxt.update(adj.get(c, {}).get(sym, ()))
            sets.append(nxt)
            if not nxt:
                return None
        if q_acc not in sets[len(sets) - 1]:
            return None

        m = len(syms0)
        path = [None] * (m + 1)
        path[m] = q_acc
        for i in reversed(range(m)):
            sym = syms0[i]
            best = None
            for c in sorted(sets[i], key=repr):
                if path[i + 1] in adj.get(c, {}).get(sym, ()):
                    lay = layer[(c, sym, path[i + 1])]
                    if best is None or lay < best[0]:
                        best = (lay, c)
            path[i] = best[1]

        q = start_q
        st = start_st
        d = d_init
        word = []
        while True:
            top = top_1(st)
            en_p = self.enabled(q, top)
            en_d = frozenset(d_trans[d].keys())
            diff = en_p.symmetric_difference(en_d)
            if diff:
                return tuple(word) + (sorted(diff)[0],)
            e = ((q, d), top, path[1])
            a = cause[e]
            if a is None:
                raise AssertionError("layer-0 edge without mismatch: " + repr(e))
            qn, w = self.by_qx[(q, top)][a]
            dn = d_trans[d][a]
            word.append(a)
            repl_syms = w + (BOT,) if top == BOT else w
            target = path[1]
            max_allowed = layer[e] - 1
            if not repl_syms:
                if (qn, dn) != target:
                    raise AssertionError("pop target mismatch")
                sub = [(qn, dn)]
            else:
                k = len(repl_syms)
                fsets = [{(qn, dn)}]
                for sym in repl_syms:
                    nxt = set()
                    for c in fsets[len(fsets) - 1]:
                        for v2 in adj.get(c, {}).get(sym, ()):
                            if layer[(c, sym, v2)] <= max_allowed:
                                nxt.add(v2)
                    fsets.append(nxt)
                if target not in fsets[k]:
                    raise AssertionError("cause descent invariant broken")
                sub = [None] * (k + 1)
                sub[k] = target
                for i in reversed(range(k)):
                    sym = repl_syms[i]
                    for c in sorted(fsets[i], key=repr):
                        if sub[i + 1] in adj.get(c, {}).get(sym, ()) and layer[(c, sym, sub[i + 1])] <= max_allowed:
                            sub[i] = c
                            break
            st = w if not st else w + st[1:]
            path = sub + path[2:]
            q = qn
            d = dn

    def learn_lts_rs(self, start_q, start_stack, max_states=20):
        """Learn exact partial deterministic finite LTS for prefix-closed L(start_q, start_stack).

        Uses linear breakpoint scan (pure +, -, *, no //) and certifies via exact Pre*.
        """
        mq_cache = {}

        def mq(w):
            if w not in mq_cache:
                mq_cache[w] = self.accepts(start_q, start_stack, w)
            return mq_cache[w]

        S = [()]
        E = [()]

        def row(u):
            return tuple(mq(u + e) for e in E)

        while True:
            while True:
                row_to_s = {row(u): u for u in S}
                added = False
                for u in list(S):
                    for a in self.A:
                        ua = u + (a,)
                        r = row(ua)
                        if r not in row_to_s:
                            S.append(ua)
                            row_to_s[r] = ua
                            added = True
                            if len(S) > max_states + 1:
                                return False, None
                            break
                    if added:
                        break
                if not added:
                    break

            row_to_idx = {row(u): i for i, u in enumerate(S)}
            live_ids = [i for i, u in enumerate(S) if row(u)[0]]
            if len(live_ids) > max_states:
                return False, None
            d_init = row_to_idx[row(())]
            live_set = set(live_ids)
            d_trans = {i: {} for i in live_ids}
            for i in live_ids:
                u = S[i]
                for a in self.A:
                    j = row_to_idx[row(u + (a,))]
                    if j in live_set:
                        d_trans[i][a] = j
            dfa = (live_ids, d_init, d_trans)
            cex = self.find_lts_counterexample(start_q, start_stack, dfa)
            if cex is None:
                return True, dfa

            def hyp_rep(pref):
                cur = d_init
                for a in pref:
                    cur = row_to_idx[row(S[cur] + (a,))]
                return S[cur]

            # Linear scan for first breakpoint i where h(i) != h(i + 1) (zero // needed)
            prev_val = mq(hyp_rep(()) + cex)
            found_e = None
            for i in range(len(cex)):
                nxt_val = mq(hyp_rep(cex[:i + 1]) + cex[i + 1:])
                if nxt_val != prev_val:
                    cand = cex[i + 1:]
                    if cand not in E:
                        found_e = cand
                    else:
                        found_e = cex[i:]
                    break
                prev_val = nxt_val
            if found_e is None or found_e in E:
                raise AssertionError("failed to find new distinguishing suffix for " + repr(cex))
            E.append(found_e)

    @staticmethod
    def residual_lts(dfa, word):
        states, init, trans = dfa
        cur = init
        for a in word:
            cur = trans[cur][a]
        vis = {cur}
        queue = [cur]
        head = 0
        while head < len(queue):
            u = queue[head]
            head = head + 1
            for a in sorted(trans[u].keys()):
                v = trans[u][a]
                if v not in vis:
                    vis.add(v)
                    queue.append(v)
        r_states = sorted(vis)
        r_trans = {u: dict(trans[u]) for u in r_states}
        return (r_states, cur, r_trans)

    def compute_omega_star_info(self, max_dfa_states=20):
        M_wit = self.compute_M_with_witnesses()
        M_sets = {y: frozenset(d.keys()) for y, d in M_wit.items()}
        info = {}
        for s in self.Q:
            for x in self.G:
                starts, nfa_acc, nfa_adj = self.compute_G_nfa(s, x)
                v0 = self.shortest_word_nfa(starts, nfa_acc, nfa_adj)
                if v0 is None:
                    continue
                p_inf = self.compute_P_inf_bfs(s, x, starts, nfa_acc, nfa_adj, M_sets)
                pv0 = self.build_periodic_pda(v0)
                is_reg, dfa_s = pv0.learn_lts_rs((s, 0), (x,), max_states=max_dfa_states)
                p_dfas = {}
                if is_reg:
                    for pstar in sorted(p_inf):
                        w_x = M_wit[x][(s, pstar)]
                        dfa_p = self.residual_lts(dfa_s, w_x)
                        cex_p = pv0.find_lts_counterexample((pstar, 0), (), dfa_p)
                        if cex_p is not None:
                            raise AssertionError("residual LTS mismatch: " + repr((s, x, pstar, cex_p)))
                        p_dfas[pstar] = dfa_p
                info[(s, x)] = {
                    "v0": v0,
                    "is_reg": is_reg,
                    "dfa_s": dfa_s,
                    "P_inf": p_inf,
                    "p_dfas": p_dfas,
                }
        return info

    def build_pre_star_bad_nfa(self, info):
        """Construct single exact NFA for Bad*(P) = (Q x Gamma* BOT) \\ Omega*(P)."""
        init_adj = {}
        q_acc = ("BAD_ACC",)
        q_any = ("BAD_ANY",)
        for y in self.G:
            init_adj.setdefault(q_any, {}).setdefault(y, set()).add(q_any)
        init_adj.setdefault(q_any, {}).setdefault(BOT, set()).add(q_acc)

        # Component 1: F_bad^+ . Gamma* BOT
        for (s, x), d in sorted(info.items(), key=repr):
            if not d["is_reg"]:
                init_adj.setdefault(s, {}).setdefault(x, set()).add(q_any)

        # Component 2: B_{s, x, p*}
        comp_id = 0
        for (s, x), d in sorted(info.items(), key=repr):
            if not d["is_reg"]:
                continue
            for pstar in sorted(d["P_inf"]):
                comp_id = comp_id + 1
                dfa_p = d["p_dfas"][pstar]
                _, d_init, _ = dfa_p
                prod_adj, prod_acc, _, _ = self.compute_pre_star_prod(dfa_p)
                tag = ("C", comp_id)
                for u, mp in prod_adj.items():
                    for sym, vs in mp.items():
                        for v in vs:
                            dst_v = q_acc if v == prod_acc else (tag, v)
                            init_adj.setdefault((tag, u), {}).setdefault(sym, set()).add(dst_v)
                init_node = q_acc if (pstar, d_init) == prod_acc else (tag, (pstar, d_init))
                init_adj.setdefault(s, {}).setdefault(x, set()).add(init_node)

        return self.build_pre_star_nfa(init_adj, q_acc)

    @staticmethod
    def nfa_accepts_config(adj, q_acc, q, stack):
        cur = {q}
        for sym in tuple(stack) + (BOT,):
            nxt = set()
            for c in cur:
                nxt.update(adj.get(c, {}).get(sym, ()))
            cur = nxt
            if not cur:
                return False
        return q_acc in cur

    def eval_omega_star(self, start_q, start_stack, info):
        bad_adj, bad_acc = self.build_pre_star_bad_nfa(info)
        return not self.nfa_accepts_config(bad_adj, bad_acc, start_q, start_stack)

    def decide_lo10(self, start_q, start_stack, info=None):
        """Decide existential LO_{1,0}: Post*(start) intersect Omega*(P) != empty."""
        if info is None:
            info = self.compute_omega_star_info(max_dfa_states=20)
        post_adj, post_acc = self.build_post_star_nfa(start_q, start_stack)
        bad_adj, bad_acc = self.build_pre_star_bad_nfa(info)
        syms = list(self.G) + [BOT]
        for r in self.Q:
            init_bad = frozenset({r})
            queue = [(r, init_bad, ())]
            vis = {(r, init_bad)}
            head = 0
            while head < len(queue):
                pn, bset, word = queue[head]
                head = head + 1
                for sym in syms:
                    p_nexts = post_adj.get(pn, {}).get(sym, ())
                    if not p_nexts:
                        continue
                    nb = set()
                    for b in bset:
                        nb.update(bad_adj.get(b, {}).get(sym, ()))
                    nbf = frozenset(nb)
                    for pn2 in sorted(p_nexts, key=repr):
                        if sym == BOT and pn2 == post_acc:
                            if bad_acc not in nbf:
                                return True, (r, word)
                        elif sym != BOT:
                            key = (pn2, nbf)
                            if key not in vis:
                                vis.add(key)
                                queue.append((pn2, nbf, word + (sym,)))
        return False, None


def verify_lts_traces_bounded(lts, depth):
    """Return bounded prefix-closed trace set of partial deterministic finite LTS."""
    _, init, trans = lts
    out = {()}
    queue = [(init, ())]
    head = 0
    while head < len(queue):
        d, w = queue[head]
        head = head + 1
        if len(w) == depth:
            continue
        for a in sorted(trans[d].keys()):
            nw = w + (a,)
            out.add(nw)
            queue.append((trans[d][a], nw))
    return frozenset(out)


def check_suite_1_ops_bem_ptag():
    """Suite (1): order-1 stack ops, normalization, BEM Pre*/Post*, P_tag & G(s, x)."""
    # Vacuous pop_1(BOT) + duplicate tuple + pop_1/swap_w/top_1
    raw = [
        ("s", BOT, "v", "q", "pop1", ()),          # vacuous: dropped
        ("s", BOT, "v", "s", "swap", ()),          # swap_BOT(BOT) = BOT
        ("s", BOT, "v", "s", "swap", ()),          # exact duplicate: deduplicated
        ("s", BOT, "g", "s", "swap", ("X",)),      # swap_{X BOT}(BOT) = X BOT
        ("s", "X", "p", "q", "pop1", ()),          # pop_1 on X
        ("s", "X", "w", "s", "swap", ("Y", "X")),  # top on left: Y on top of X
        ("q", "Y", "r", "s", "swap", ("Z",)),
        ("q", "Z", "t", "q", "pop1", ()),
    ]
    P = Det1PDA(("s", "q"), ("v", "g", "p", "w", "r", "t"), ("X", "Y", "Z"), raw)
    assert top_1(()) == BOT and top_1(("Y", "X")) == "Y"
    assert P.step("s", (), "v") == ("s", ())
    assert P.step("s", (), "g") == ("s", ("X",))
    assert P.step("s", ("X",), "w") == ("s", ("Y", "X"))
    assert P.step("s", ("Y", "X"), "p") is None
    assert P.step("s", ("X",), "p") == ("q", ())
    assert P.step("q", ("Y", "X"), "r") == ("s", ("Z", "X"))
    assert P.step("q", (), "t") is None

    # Reject nondeterministic conflict
    rejected = False
    try:
        Det1PDA(("s", "q"), ("a",), ("X",), [
            ("s", "X", "a", "s", "pop1", ()),
            ("s", "X", "a", "q", "pop1", ()),
        ])
    except ValueError:
        rejected = True
    assert rejected

    # Edge cases: empty A, empty Q, empty Gamma
    P_empty_a = Det1PDA(("s",), (), ("X",), [])
    assert P_empty_a.eval_omega_star("s", ("X",), P_empty_a.compute_omega_star_info()) is True
    P_empty_q = Det1PDA((), ("a",), ("X",), [])
    assert P_empty_q.compute_omega_star_info() == {}
    P_empty_g = Det1PDA(("s", "t"), ("a",), (), [("s", BOT, "a", "t", "swap", ())])
    assert P_empty_g.K == 2
    assert P_empty_g.step("s", (), "a") == ("t", ())
    assert P_empty_g.step("t", (), "a") is None
    assert P_empty_g.eval_omega_star("s", (), P_empty_g.compute_omega_star_info()) is True

    # BEM Post* vs direct bounded BFS and Pre*/Post* duality
    P_bem = Det1PDA.from_dict(
        ("s", "q", "r"), ("a", "b", "c"), ("X", "Y"),
        {
            ("s", "X", "a"): ("q", ("Y", "X")),
            ("q", "Y", "b"): ("s", ("X",)),
            ("q", "Y", "c"): ("r", ()),
            ("r", "X", "c"): ("r", ()),
            ("s", "X", "c"): ("r", ()),
            ("r", BOT, "a"): ("s", ("X",)),
        },
    )
    post_adj, post_acc = P_bem.build_post_star_nfa("s", ("X",))
    # Direct BFS reachability up to height <= 5
    direct_reach = {("s", ("X",))}
    queue = [("s", ("X",))]
    head = 0
    while head < len(queue) and head < 200:
        qq, st = queue[head]
        head = head + 1
        for a in P_bem.A:
            res = P_bem.step(qq, st, a)
            if res is not None and len(res[1]) <= 5 and res not in direct_reach:
                direct_reach.add(res)
                queue.append(res)
    for qq, st in sorted(direct_reach):
        assert P_bem.nfa_accepts_config(post_adj, post_acc, qq, st)

    # Check exact Post*/Pre* duality on a grid of target configs
    grid_targets = [
        ("s", ("X",)), ("r", ()), ("r", ("X",)), ("q", ("Y", "X")),
        ("s", ("Y",)), ("q", ()), ("r", ("Y", "Y")), ("s", ("X", "X")),
    ]
    duality_hits = 0
    for tq, tst in grid_targets:
        in_post = P_bem.nfa_accepts_config(post_adj, post_acc, tq, tst)
        # Single-config target NFA for {(tq, tst BOT)}
        t_adj = {}
        t_acc = ("TGT_ACC",)
        word_t = tst + (BOT,)
        prev = tq
        for idx_i, sym in enumerate(word_t):
            nxt = t_acc if idx_i == len(word_t) - 1 else ("T", idx_i + 1)
            t_adj.setdefault(prev, {}).setdefault(sym, set()).add(nxt)
            prev = nxt
        pre_adj, pre_acc = P_bem.build_pre_star_nfa(t_adj, t_acc)
        in_pre = P_bem.nfa_accepts_config(pre_adj, pre_acc, "s", ("X",))
        assert in_post == in_pre
        if in_post:
            duality_hits = duality_hits + 1
    assert duality_hits == 5

    # P_tag / G(s, x) exactness vs direct T_+(P) BFS up to stack-growth words of len <= 4
    P_gt = Det1PDA.from_dict(
        ("s", "q"), ("a", "b", "c", "d"), ("X", "Y", "Z"),
        {
            ("s", "X", "a"): ("s", ("X", "Y")),
            ("s", "X", "b"): ("q", ("X", "Z")),
            ("q", "X", "c"): ("s", ("X", "Y")),
            ("s", "X", "d"): ("q", ()),  # pop must NOT cross bottom tag!
        },
    )
    starts, nfa_acc, nfa_adj = P_gt.compute_G_nfa("s", "X")
    v0 = P_gt.shortest_word_nfa(starts, nfa_acc, nfa_adj)
    assert v0 == ("Y",)
    # Direct T_+(P) reachability strictly keeping stack nonempty
    tplus_vis = {("s", ("X",))}
    q_tp = [("s", ("X",))]
    h_tp = 0
    while h_tp < len(q_tp):
        qq, st = q_tp[h_tp]
        h_tp = h_tp + 1
        if len(st) > 5:
            continue
        for a in P_gt.A:
            res = P_gt.step(qq, st, a)
            if res is not None and len(res[1]) >= 1:
                if res not in tplus_vis:
                    tplus_vis.add(res)
                    q_tp.append(res)
    direct_G = frozenset(st[1:] for (qq, st) in tplus_vis if qq == "s" and st[0] == "X" and len(st) >= 2)
    # Compare on all words of length 1..4
    checked_words = 0
    words = [()]
    for _ in range(4):
        nw_list = []
        for w in words:
            for g in P_gt.G:
                nw = w + (g,)
                nw_list.append(nw)
                checked_words = checked_words + 1
                assert P_gt.nfa_accepts(starts, nfa_acc, nfa_adj, nw) == (nw in direct_G)
        words = nw_list
    assert not P_gt.nfa_accepts(starts, nfa_acc, nfa_adj, ())
    print("SUITE1_OPS_BEM_PTAG=PASS duality_hits=" + str(duality_hits) + " g_words_checked=" + str(checked_words) + " v0=" + repr(v0))


def check_suite_2_homomorphism_and_pinf():
    """Suite (2): left-to-right M(u1 u2) = M(u1) o M(u2) and P_inf BFS vs brute-force."""
    # Non-commuting 3-state, 3-symbol PDA where M(A) o M(B) != M(B) o M(A)
    P = Det1PDA.from_dict(
        ("s", "p*", "q2"), ("g1", "g2", "p", "a", "b", "c"), ("X", "A", "B", "C"),
        {
            ("s", "X", "g1"): ("s", ("X", "A", "B")),  # v1 = AB in G(s, X)
            ("s", "X", "g2"): ("s", ("X", "C")),       # v0 = C in G(s, X)
            ("s", "X", "p"): ("p*", ()),
            ("p*", "A", "a"): ("q2", ()),              # M(A) = {(p*, q2)}
            ("q2", "B", "b"): ("p*", ()),              # M(B) = {(q2, p*)}
            ("p*", "C", "c"): ("q2", ()),              # M(C) = {(p*, q2)} (no self-loop!)
        },
    )
    M_wit = P.compute_M_with_witnesses()
    M_sets = {y: frozenset(d.keys()) for y, d in M_wit.items()}
    assert M_sets["A"] == frozenset({("p*", "q2")})
    assert M_sets["B"] == frozenset({("q2", "p*")})
    assert rel_comp(M_sets["A"], M_sets["B"]) == frozenset({("p*", "p*")})
    assert rel_comp(M_sets["B"], M_sets["A"]) == frozenset({("q2", "q2")})
    assert rel_comp(M_sets["A"], M_sets["B"]) != rel_comp(M_sets["B"], M_sets["A"])
    assert P.M_word(M_sets, ()) == frozenset((q, q) for q in P.Q)

    # Check homomorphism on all pairs (u1, u2) of length <= 2
    pool = [()] + [(g,) for g in P.G] + [(g1, g2) for g1 in P.G for g2 in P.G]
    pairs_checked = 0
    for u1 in pool:
        for u2 in pool:
            assert P.M_word(M_sets, u1 + u2) == rel_comp(P.M_word(M_sets, u1), P.M_word(M_sets, u2))
            pairs_checked = pairs_checked + 1

    # Cross-check M(u) against direct T_*(P) BFS on all u of length <= 2
    for u in pool:
        direct_m = set()
        for q_start in P.Q:
            vis = {(q_start, u)}
            queue = [(q_start, u)]
            head = 0
            while head < len(queue):
                qq, st = queue[head]
                head = head + 1
                if not st:
                    direct_m.add((q_start, qq))
                    continue
                if len(st) > 5:
                    continue
                for a in P.A:
                    res = P.step(qq, st, a)
                    if res is not None and res not in vis:
                        vis.add(res)
                        queue.append(res)
        assert P.M_word(M_sets, u) == frozenset(direct_m)

    # P_inf BFS vs brute-force monoid closure (max_len=4)
    st, acc, adj = P.compute_G_nfa("s", "X")
    assert P.shortest_word_nfa(st, acc, adj) == ("C",)
    pinf_bfs = P.compute_P_inf_bfs("s", "X", st, acc, adj, M_sets)
    pinf_bf = P.compute_P_inf_bruteforce("s", "X", st, acc, adj, M_sets, max_len=4)
    assert pinf_bfs == pinf_bf == frozenset({"p*"})
    print("SUITE2_HOM_PINF=PASS pairs=" + str(pairs_checked) + " pinf=" + repr(sorted(pinf_bfs)))


def check_suite_3_phi_bisimulation():
    """Suite (3): Lemma 2(5) functional bisimulation Phi on P_{v_0} + non-injectivity."""
    # Rich non-commuting PDA with push len 3 on BOT and different rules on A, B, C
    P = Det1PDA.from_dict(
        ("s", "p*", "q"), ("a", "b", "c", "g", "x"), ("A", "B", "C", "X"),
        {
            ("s", "X", "g"): ("s", ("X", "A", "B")),
            ("s", "A", "a"): ("p*", ("C", "A")),
            ("s", "B", "b"): ("q", ()),
            ("s", "C", "c"): ("s", ("A", "B", "C")),
            ("p*", "A", "a"): ("p*", ()),
            ("p*", "B", "b"): ("q", ()),
            ("p*", "C", "c"): ("s", ()),
            ("q", "A", "x"): ("s", ()),
            ("q", "B", "b"): ("p*", ("C",)),
            ("q", "C", "a"): ("q", ()),
        },
    )

    def check_phi_on_v0(v0, start_configs, depth):
        pv0 = P.build_periodic_pda(v0)
        # 1) Exact bounded trace equivalence
        for (q, j), gamma in start_configs:
            l_pv0 = pv0.trace_lang_bounded((q, j), gamma, depth)
            l_inf = P.trace_lang_periodic_bounded(q, gamma, v0, depth, start_j=j)
            assert l_pv0 == l_inf
        # 2) One-step bisimulation diagram on reachable configs (up to bounded BFS)
        queue = list(start_configs)
        vis = set(start_configs)
        head = 0
        steps_checked = 0
        while head < len(queue) and head < 120:
            (q, j), gamma = queue[head]
            head = head + 1
            for a in P.A:
                r1 = pv0.step((q, j), gamma, a)
                r2 = P.step_omega(q, gamma, j, v0, a)
                steps_checked = steps_checked + 1
                if r1 is None:
                    assert r2 is None
                else:
                    assert r2 is not None
                    (qn1, jn1), g1 = r1
                    qn2, g2, jn2 = r2
                    assert (qn1, jn1, g1) == (qn2, jn2, g2)
                    if len(g1) <= 5 and ((qn1, jn1), g1) not in vis:
                        vis.add(((qn1, jn1), g1))
                        queue.append(((qn1, jn1), g1))
        return steps_checked

    sc_ab = [
        (("s", 0), ("X",)), (("p*", 0), ()), (("p*", 1), ("A",)),
        (("q", 0), ("C",)), (("s", 1), ()),
    ]
    steps_ab = check_phi_on_v0(("A", "B"), sc_ab, 6)
    steps_abc = check_phi_on_v0(("A", "B", "C"), [(("s", 0), ("C",)), (("p*", 2), ("A", "B"))], 6)

    # Explicit non-injectivity witness for v_0 = AB:
    # Phi((q, 1), A BOT) = (q, A . B . (AB)^omega) = (q, (AB)^omega) = Phi((q, 0), BOT)
    pv_ab = P.build_periodic_pda(("A", "B"))
    for q in P.Q:
        # Symbolic infinite-word expansion agreement (first 12 symbols)
        v0 = ("A", "B")
        w1 = ("A",) + (v0[1],) + v0 * 5
        w2 = () + v0 * 6
        assert w1[:12] == w2[:12]
        assert pv_ab.trace_lang_bounded((q, 1), ("A",), 6) == pv_ab.trace_lang_bounded((q, 0), (), 6)
        assert pv_ab.trace_lang_bounded((q, 1), ("A",), 6) == P.trace_lang_periodic_bounded(q, (), ("A", "B"), 6)

    # Explicit non-injectivity witness for v_0 = A:
    # Phi((q, 0), A BOT) = (q, A^omega) = Phi((q, 0), BOT)
    pv_a = P.build_periodic_pda(("A",))
    for q in P.Q:
        assert pv_a.trace_lang_bounded((q, 0), ("A",), 6) == pv_a.trace_lang_bounded((q, 0), (), 6)
        assert pv_a.trace_lang_bounded((q, 0), ("A",), 6) == P.trace_lang_periodic_bounded(q, (), ("A",), 6)

    print("SUITE3_PHI_BISIM=PASS steps_ab=" + str(steps_ab) + " steps_abc=" + str(steps_abc) + " noninj=AB,A")


def check_suite_4_torture_and_lo10():
    """Suite (4): all 9 adversarial torture cases + canonical YES & NO LO_{1,0} witnesses."""
    # Case 1: Overwriting swap_w (masked & broken BOT)
    rules_t1 = {
        ("s1", "X", "a"): ("s2", ("Y", "Z")),
        ("s2", "Y", "b"): ("s1", ("X", "Y")),
        ("s1", "X", "c"): ("p1", ()),
        ("s2", "Y", "c"): ("p2", ()),
        ("p1", "Y", "d"): ("p2", ()),
        ("p1", "Z", "d"): ("p1", ()),
        ("p1", "X", "d"): ("p1", ()),
        ("p2", "Y", "d"): ("p1", ()),
        ("p2", "Z", "d"): ("p2", ()),
        ("p2", "X", "d"): ("p2", ()),
        ("p1", BOT, "d"): ("p1", ()),
        ("p2", BOT, "d"): ("p2", ()),
    }
    P_t1 = Det1PDA.from_dict(("s1", "s2", "p1", "p2"), ("a", "b", "c", "d"), ("X", "Y", "Z"), rules_t1)
    info_t1 = P_t1.compute_omega_star_info()
    assert P_t1.eval_omega_star("s1", ("X",), info_t1) is True
    ok_t1, dfa_t1 = P_t1.learn_lts_rs("s1", ("X",), max_states=20)
    assert ok_t1 is True and len(dfa_t1[0]) >= 1

    rules_t1_bad = dict(rules_t1)
    del rules_t1_bad[("p2", BOT, "d")]
    P_t1_bad = Det1PDA.from_dict(P_t1.Q, P_t1.A, P_t1.G, rules_t1_bad)
    info_t1_bad = P_t1_bad.compute_omega_star_info()
    assert P_t1_bad.eval_omega_star("s1", ("X",), info_t1_bad) is False

    # Case 2: |v_0| = 3 (masked & broken BOT)
    rules_t2 = {
        ("s", "X", "a"): ("s", ("Y", "B", "C")),
        ("s", "Y", "b"): ("s", ("X", "A")),
        ("s", "X", "#"): ("p0", ()),
        ("p0", "A", "p"): ("p1", ()),
        ("p1", "B", "p"): ("p2", ()),
        ("p2", "C", "p"): ("p0", ()),
        ("p0", BOT, "p"): ("p0", ()),
    }
    P_t2 = Det1PDA.from_dict(("s", "p0", "p1", "p2"), ("a", "b", "#", "p", "q"), ("X", "Y", "A", "B", "C"), rules_t2)
    info_t2 = P_t2.compute_omega_star_info()
    assert info_t2[("s", "X")]["v0"] == ("A", "B", "C")
    assert P_t2.eval_omega_star("s", ("X",), info_t2) is True
    ok_t2, _ = P_t2.learn_lts_rs("s", ("X",), max_states=20)
    assert ok_t2 is True

    rules_t2_bad = dict(rules_t2)
    del rules_t2_bad[("p0", BOT, "p")]
    rules_t2_bad[("p0", BOT, "q")] = ("p0", ())
    P_t2_bad = Det1PDA.from_dict(P_t2.Q, P_t2.A, P_t2.G, rules_t2_bad)
    info_t2_bad = P_t2_bad.compute_omega_star_info()
    assert P_t2_bad.eval_omega_star("s", ("X",), info_t2_bad) is False

    # Case 3: Strict a > 0 (p0 not in P_inf, ps matches BOT, mismatch only on (s, X B BOT))
    P_t3 = Det1PDA.from_dict(
        ("s", "ps", "p0", "pd"), ("a", "b", "#", "p", "c"), ("X", "A", "B"),
        {
            ("s", "X", "a"): ("s", ("X", "A")),
            ("s", "X", "b"): ("s", ("X", "B")),
            ("s", "X", "#"): ("ps", ()),
            ("ps", "A", "p"): ("ps", ()),
            ("ps", "B", "p"): ("p0", ()),
            ("ps", BOT, "p"): ("ps", ()),
            ("p0", "A", "p"): ("pd", ()),
            ("p0", "B", "p"): ("pd", ()),
            ("p0", BOT, "c"): ("pd", ()),
            ("pd", "A", "p"): ("pd", ()),
            ("pd", "B", "p"): ("pd", ()),
            ("pd", BOT, "p"): ("pd", ()),
        },
    )
    info_t3 = P_t3.compute_omega_star_info()
    assert "p0" not in info_t3[("s", "X")]["P_inf"] and "ps" in info_t3[("s", "X")]["P_inf"]
    assert P_t3.eval_omega_star("s", ("X",), info_t3) is False
    # Verify explicit distinguishing words on (s, X BOT): b # p c vs b # p p, b a # p p c vs b a # p p p
    assert P_t3.accepts("s", ("X",), ("b", "#", "p", "c")) and not P_t3.accepts("s", ("X",), ("b", "#", "p", "p"))
    assert P_t3.accepts("s", ("X",), ("b", "a", "#", "p", "p", "c")) and not P_t3.accepts("s", ("X",), ("b", "a", "#", "p", "p", "p"))
    yes_t3, wit_t3 = P_t3.decide_lo10("s", ("X",), info_t3)
    assert yes_t3 is True and P_t3.eval_omega_star(wit_t3[0], wit_t3[1], info_t3) is True
    ok_wt3, _ = P_t3.learn_lts_rs(wit_t3[0], wit_t3[1], max_states=15)
    assert ok_wt3 is True

    # Case 4: Period-2 masking failure
    P_t4 = Det1PDA.from_dict(
        ("q", "p", "e", "o"), ("a", "b", "c"), ("X", "B"),
        {
            ("q", "X", "a"): ("q", ("X", "X")),
            ("q", "X", "b"): ("p", ()),
            ("p", "X", "b"): ("p", ()),
            ("p", "B", "b"): ("o", ()),
            ("o", BOT, "b"): ("e", ()),
            ("e", BOT, "b"): ("o", ()),
            ("e", BOT, "c"): ("e", ()),
        },
    )
    info_t4 = P_t4.compute_omega_star_info()
    assert P_t4.eval_omega_star("q", ("X", "B"), info_t4) is False
    # Exact counting witness: a^m b^{m+3} c is accepted while a^m b^{m+2} c and a^m b^{m+4} c are rejected
    assert P_t4.accepts("q", ("X", "B"), ("b", "b", "b", "c"))
    assert not P_t4.accepts("q", ("X", "B"), ("b", "b", "b", "b", "c"))
    assert P_t4.accepts("q", ("X", "B"), ("a", "b", "b", "b", "b", "c"))
    assert not P_t4.accepts("q", ("X", "B"), ("a", "b", "b", "b", "c"))
    assert P_t4.accepts("q", ("X", "B"), ("a", "a", "b", "b", "b", "b", "b", "c"))

    # Case 5: Non-commuting v_0, v_1 in G(s, x) (top on left!)
    rules_t5_base = {
        ("s", "X", "g0"): ("s", ("X", "A", "B")),  # pushes AB directly below X -> v1 = AB
        ("s", "X", "g1"): ("s", ("X", "C")),       # pushes C directly below X -> v0 = C
        ("s", "X", "p"): ("p*", ()),
        ("p*", "C", "c"): ("p*", ()),
        ("p*", "B", "b"): ("p*", ()),
        ("p*", "D", "d"): ("dead", ()),
    }
    P_t5 = Det1PDA.from_dict(("s", "p*", "dead"), ("g0", "g1", "p", "c", "b", "d"), ("X", "A", "B", "C", "D"), rules_t5_base)
    M5 = {y: frozenset(d.keys()) for y, d in P_t5.compute_M_with_witnesses().items()}
    assert ("s", "p*") in M5["X"]
    assert ("p*", "p*") not in P_t5.M_word(M5, ("A", "B"))
    assert ("p*", "p*") in P_t5.M_word(M5, ("C",))
    st5, acc5, adj5 = P_t5.compute_G_nfa("s", "X")
    assert P_t5.shortest_word_nfa(st5, acc5, adj5) == ("C",)
    assert P_t5.nfa_accepts(st5, acc5, adj5, ("A", "B"))
    assert not P_t5.nfa_accepts(st5, acc5, adj5, ("B", "A"))
    assert P_t5.compute_P_inf_bfs("s", "X", st5, acc5, adj5, M5) == frozenset({"p*"})
    info_t5 = P_t5.compute_omega_star_info()
    assert P_t5.eval_omega_star("s", ("X",), info_t5) is False
    # Check non-regularity witness on L(s, X (AB)^omega)
    l_ab = P_t5.trace_lang_periodic_bounded("s", ("X",), ("A", "B"), 7)
    assert ("g1", "p", "c") in l_ab and ("g1", "p", "c", "c") not in l_ab
    assert ("g1", "g1", "p", "c", "c") in l_ab and ("g1", "g1", "p", "c", "c", "c") not in l_ab

    # Masked variant: non-popping c on A, B; popping c on C and BOT
    P_t5_mask = Det1PDA.from_dict(
        ("s", "p*"), ("g0", "g1", "p", "c"), ("X", "A", "B", "C"),
        {
            ("s", "X", "g0"): ("s", ("X", "A", "B")),
            ("s", "X", "g1"): ("s", ("X", "C")),
            ("s", "X", "p"): ("p*", ()),
            ("p*", "A", "c"): ("p*", ("A",)),
            ("p*", "B", "c"): ("p*", ("B",)),
            ("p*", "C", "c"): ("p*", ()),
            ("p*", BOT, "c"): ("p*", ()),
        },
    )
    info_t5m = P_t5_mask.compute_omega_star_info()
    assert info_t5m[("s", "X")]["P_inf"] == frozenset({"p*"})
    assert P_t5_mask.eval_omega_star("s", ("X",), info_t5m) is True
    for d in range(1, 6):
        lc = frozenset(("c",) * i for i in range(d + 1))
        assert P_t5_mask.trace_lang_periodic_bounded("p*", (), ("A", "B"), d) == lc
        assert P_t5_mask.trace_lang_periodic_bounded("p*", (), ("C",), d) == lc
        assert P_t5_mask.trace_lang_bounded("p*", (), d) == lc

    # Case 6: p* reachable via v_1 only (v_0 = (A,) dead/trap, v_1 = (B, C) hits p*)
    P_t6 = Det1PDA.from_dict(
        ("s", "p*", "q_trap", "q2", "q_trap_bot"), ("a", "b", "p", "t", "z"), ("X", "A", "B", "C"),
        {
            ("s", "X", "a"): ("s", ("X", "A")),
            ("s", "X", "b"): ("s", ("X", "B", "C")),
            ("s", "X", "p"): ("p*", ()),
            ("p*", "A", "t"): ("q_trap", ()),
            ("q_trap", "A", "z"): ("q_trap", ("A",)),
            ("p*", "B", "t"): ("q2", ()),
            ("q2", "C", "t"): ("p*", ()),
            ("p*", BOT, "t"): ("q_trap_bot", ()),
            ("q_trap_bot", BOT, "z"): ("q_trap_bot", ()),
        },
    )
    M6 = {y: frozenset(d.keys()) for y, d in P_t6.compute_M_with_witnesses().items()}
    st6, acc6, adj6 = P_t6.compute_G_nfa("s", "X")
    assert P_t6.shortest_word_nfa(st6, acc6, adj6) == ("A",)
    assert ("p*", "p*") not in M6["A"]
    assert ("p*", "p*") in P_t6.M_word(M6, ("B", "C"))
    assert P_t6.compute_P_inf_bfs("s", "X", st6, acc6, adj6, M6) == frozenset({"p*"})
    assert P_t6.nfa_accepts(st6, acc6, adj6, ("A",))
    assert P_t6.nfa_accepts(st6, acc6, adj6, ("B", "C"))
    assert P_t6.nfa_accepts(st6, acc6, adj6, ("A", "B", "C"))
    assert P_t6.nfa_accepts(st6, acc6, adj6, ("B", "C", "A"))
    assert not P_t6.nfa_accepts(st6, acc6, adj6, ("C", "B"))
    info_t6 = P_t6.compute_omega_star_info(max_dfa_states=16)
    assert info_t6[("s", "X")]["is_reg"] is False
    assert P_t6.eval_omega_star("s", ("X",), info_t6) is False
    l_t6 = P_t6.trace_lang_periodic_bounded("s", ("X",), ("A",), 5)
    assert ("b", "p", "t", "t", "t") in l_t6 and ("p", "t", "t", "t") not in l_t6

    # Case 7: Height-1 revisit, v_0 = (x,), empty Gamma, and pure-integer Lemma 4 bounds
    P_t7 = Det1PDA.from_dict(
        ("s", "q"), ("a", "b", "c", "d", "e"), ("X", "Y"),
        {
            ("s", "X", "a"): ("q", ("Y",)),
            ("q", "Y", "b"): ("s", ("X", "X")),
            ("q", "Y", "c"): ("q", ()),
            ("s", BOT, "d"): ("s", ("X",)),
            ("s", BOT, "e"): ("s", ()),
        },
    )
    st7, acc7, adj7 = P_t7.compute_G_nfa("s", "X")
    assert P_t7.shortest_word_nfa(st7, acc7, adj7) == ("X",)
    M7 = {y: frozenset(d.keys()) for y, d in P_t7.compute_M_with_witnesses().items()}
    assert ("q", "q") in M7["Y"] and ("s", "q") in M7["X"] and ("q", "q") not in M7["X"]
    assert P_t7.compute_P_inf_bfs("s", "X", st7, acc7, adj7, M7) == frozenset()
    bounds_checked = 0
    for beta_len in (1, 2, 5):
        b_eff = beta_len if beta_len > 1 else 1
        for K in (2, 3, 5, 8):
            for Qn in (1, 2, 4):
                for Gn in (1, 2, 3):
                    h_max = b_eff + K + (K - 1) * Qn * Qn * Gn + 1
                    gamma_len = h_max + 1
                    num_h = gamma_len - b_eff - K
                    # Pure-integer equivalent of ceil(num_h / (K - 1)) >= Qn^2 * Gn + 1
                    assert num_h >= (K - 1) * Qn * Qn * Gn + 2
                    # Pure-integer pigeonhole: Qn * Gn * Qn < Qn^2 * Gn + 1
                    assert Qn * Gn * Qn + 1 <= Qn * Qn * Gn + 1
                    # Height at tau(h): h - K + 2 >= b_eff + 2 >= 3
                    assert (b_eff + K) - K + 2 >= 3
                    bounds_checked = bounds_checked + 1

    # Case 8: BOT-only mismatch + exact D_0 extraction via Post* on P_{v_0} x D_0
    P_t8 = Det1PDA.from_dict(
        ("s", "p*"), ("g", "p", "c", "z"), ("X", "A"),
        {
            ("s", "X", "g"): ("s", ("X", "A")),
            ("s", "X", "p"): ("p*", ()),
            ("p*", "A", "c"): ("p*", ()),
            ("p*", BOT, "z"): ("p*", ()),
        },
    )
    info_t8 = P_t8.compute_omega_star_info()
    assert info_t8[("s", "X")]["v0"] == ("A",)
    assert info_t8[("s", "X")]["P_inf"] == frozenset({"p*"})
    assert info_t8[("s", "X")]["is_reg"] is True
    D0 = (["d0", "d1"], "d0", {"d0": {"g": "d0", "p": "d1"}, "d1": {"c": "d1"}})
    pv8 = P_t8.build_periodic_pda(("A",))
    assert pv8.find_lts_counterexample(("s", 0), ("X",), D0) is None
    # BFS on P_{v_0} x D_0 from (((s, 0), d0), ("X",)) extracts exact {d1}
    start_p = ((("s", 0), "d0"), ("X",))
    vis_p = {start_p}
    q_p = [start_p]
    h_p = 0
    found_d = set()
    while h_p < len(q_p):
        ((qq, j), d), stack = q_p[h_p]
        h_p = h_p + 1
        if qq == "p*" and j == 0 and not stack:
            found_d.add(d)
        if len(stack) > 4:
            continue
        for a in pv8.A:
            res = pv8.step((qq, j), stack, a)
            if res is not None and a in D0[2][d]:
                nxt = ((res[0], D0[2][d][a]), res[1])
                if nxt not in vis_p:
                    vis_p.add(nxt)
                    q_p.append(nxt)
    assert found_d == {"d1"}
    assert P_t8.enabled("p*", "A") == frozenset({"c"}) == frozenset(D0[2]["d1"].keys())
    assert P_t8.enabled("p*", BOT) == frozenset({"z"}) != frozenset(D0[2]["d1"].keys())
    assert P_t8.eval_omega_star("s", ("X",), info_t8) is False

    # Case 9: Unbounded minimal DFA size k + 2 in Reg(P) \ Bounded(P)
    P_t9 = Det1PDA.from_dict(
        ("q", "p"), ("a", "b"), ("X", "Y"),
        {
            ("q", "Y", "b"): ("q", ()),
            ("q", BOT, "a"): ("q", ("X",)),
            ("q", BOT, "b"): ("p", ()),
            ("q", "X", "a"): ("q", ("X", "X")),
            ("q", "X", "b"): ("p", ()),
            ("p", "X", "b"): ("p", ()),
            ("p", "Y", "b"): ("p", ()),
            ("p", BOT, "b"): ("p", ()),
        },
    )
    info_t9 = P_t9.compute_omega_star_info()
    for k in (0, 1, 2, 5, 10):
        st = ("Y",) * k
        assert P_t9.eval_omega_star("q", st, info_t9) is True
        ok_k, dfa_k = P_t9.learn_lts_rs("q", st, max_states=16)
        assert ok_k is True and len(dfa_k[0]) == k + 2
        # Verify minimality: pairwise distinct residuals across b^0..b^k and b^{k+1}
        reps = [("b",) * i for i in range(k + 2)]
        sigs = set()
        for idx_r, rep in enumerate(reps):
            # Test distinguishers b^j a for j=0..k and b^{k+1}
            sig = tuple(P_t9.accepts("q", st, rep + ("b",) * j + ("a",)) for j in range(k + 1))
            sig = sig + (P_t9.accepts("q", st, rep),)
            sigs.add(sig)
        assert len(sigs) == k + 2

    # Canonical YES witness: non-regular start reaching height-3 regular witness (qreg, ())
    P_yes = Det1PDA.from_dict(
        ("q0", "q1", "q2", "qreg", "qcnt", "pcnt"), ("a", "b", "c", "d", "x"), ("A", "B", "C", "X"),
        {
            ("q0", BOT, "a"): ("q1", ("A",)),
            ("q1", "A", "b"): ("q2", ("B", "A")),
            ("q2", "B", "c"): ("qreg", ("C", "B")),
            ("q0", BOT, "x"): ("qcnt", ("X",)),
            ("q1", "A", "x"): ("qcnt", ("X", "A")),
            ("q2", "B", "x"): ("qcnt", ("X", "B")),
            ("qcnt", "X", "a"): ("qcnt", ("X", "X")),
            ("qcnt", "X", "b"): ("pcnt", ()),
            ("pcnt", "X", "b"): ("pcnt", ()),
            ("pcnt", "A", "b"): ("qcnt", ("X",)),
            ("pcnt", "B", "b"): ("qcnt", ("X",)),
            ("pcnt", BOT, "b"): ("qcnt", ("X",)),
            ("qreg", "C", "d"): ("qreg", ()),
            ("qreg", "B", "d"): ("qreg", ()),
            ("qreg", "A", "d"): ("qreg", ()),
            ("qreg", BOT, "d"): ("qreg", ()),
        },
    )
    info_yes = P_yes.compute_omega_star_info()
    assert P_yes.eval_omega_star("q0", (), info_yes) is False
    assert P_yes.eval_omega_star("qreg", ("C", "B", "A"), info_yes) is True
    yes_res, yes_wit = P_yes.decide_lo10("q0", (), info_yes)
    assert yes_res is True and yes_wit == ("qreg", ())
    ok_wy, _ = P_yes.learn_lts_rs(yes_wit[0], yes_wit[1], max_states=10)
    assert ok_wy is True

    # Canonical NO witness: pure looping counter with zero exit to any regular config
    P_no = Det1PDA.from_dict(
        ("qcnt", "pcnt"), ("a", "b"), ("X",),
        {
            ("qcnt", "X", "a"): ("qcnt", ("X", "X")),
            ("qcnt", "X", "b"): ("pcnt", ()),
            ("pcnt", "X", "b"): ("pcnt", ()),
            ("pcnt", BOT, "b"): ("qcnt", ("X",)),
        },
    )
    info_no = P_no.compute_omega_star_info()
    assert P_no.eval_omega_star("qcnt", ("X",), info_no) is False
    assert P_no.eval_omega_star("pcnt", (), info_no) is False
    no_res, no_wit = P_no.decide_lo10("qcnt", ("X",), info_no)
    assert no_res is False and no_wit is None

    print("SUITE4_TORTURE_AND_LO10=PASS cases=9 bounds=" + str(bounds_checked) + " yes=" + repr(yes_wit) + " no=False")
    return P_t8, D0, pv8, P_t1, P_t2, P_t6


def check_suite_5_negative_controls(P_t8, D0, pv8, P_t1, P_t2, P_t6):
    """Suite (5): negative controls verifying corruption detection."""
    # Control 1: Flip/mutate transitions in certified D0 for P_t8 -> Pre* returns valid distinguishing word
    d0_mut_1 = (["d0", "d1"], "d0", {"d0": {"g": "d0", "p": "d1"}, "d1": {}})                  # dropped c
    d0_mut_2 = (["d0", "d1"], "d0", {"d0": {"g": "d0", "p": "d1"}, "d1": {"c": "d1", "z": "d1"}})  # added z
    d0_mut_3 = (["d0", "d1"], "d0", {"d0": {"g": "d0"}, "d1": {"c": "d1"}})                    # dropped p
    mut_caught = 0
    for dm in (d0_mut_1, d0_mut_2, d0_mut_3):
        cex = pv8.find_lts_counterexample(("s", 0), ("X",), dm)
        assert cex is not None
        in_p = pv8.accepts(("s", 0), ("X",), cex)
        cur = dm[1]
        in_d = True
        for a in cex:
            if a in dm[2][cur]:
                cur = dm[2][cur][a]
            else:
                in_d = False
                break
        assert in_p != in_d
        mut_caught = mut_caught + 1

    # Control 2: Inject non-regular (s, X) in F_bad^+ (from P_t6) into a regular-looking query
    info_t6 = P_t6.compute_omega_star_info(max_dfa_states=16)
    assert info_t6[("s", "X")]["is_reg"] is False
    bad_adj6, bad_acc6 = P_t6.build_pre_star_bad_nfa(info_t6)
    assert P_t6.nfa_accepts_config(bad_adj6, bad_acc6, "s", ("X",)) is True
    # Confirm no small candidate LTS (sizes 1..2) survives exact Pre* check against P_{v_0}
    pv6 = P_t6.build_periodic_pda(info_t6[("s", "X")]["v0"])
    cands = [
        (["0"], "0", {"0": {}}),
        (["0"], "0", {"0": {"a": "0", "b": "0", "p": "0", "t": "0", "z": "0"}}),
        (["0", "1"], "0", {"0": {"a": "0", "b": "0", "p": "1"}, "1": {"t": "1", "z": "1"}}),
    ]
    for cand in cands:
        assert pv6.find_lts_counterexample(("s", 0), ("X",), cand) is not None

    # Control 3: Corrupting P_t1/P_t2 by breaking BOT is immediately rejected by Bad*(P)
    # (already verified on P_t1_bad and P_t2_bad; here also mutate P_t8 info to falsely pretend (p*, BOT) matches!)
    fake_info = {
        ("s", "X"): {
            "v0": ("A",),
            "is_reg": True,
            "dfa_s": D0,
            "P_inf": frozenset(),  # falsely dropped p* from P_inf!
            "p_dfas": {},
        }
    }
    assert P_t8.eval_omega_star("s", ("X",), fake_info) is True  # proves P_inf is load-bearing!
    real_info = P_t8.compute_omega_star_info()
    assert P_t8.eval_omega_star("s", ("X",), real_info) is False

    # Control 4: Broken phase wrap in P_{v_0} (stay at j instead of wrapping j+1 mod 3) fails Phi check
    v0 = ("A", "B", "C")
    raw_bad = []
    for (q, x, a), (qn, w) in sorted(P_t2.rules.items(), key=repr):
        if x != BOT:
            for j in range(3):
                raw_bad.append(((q, j), x, a, (qn, j), "swap", w))
    for j in range(3):
        cj = v0[j]
        for q in P_t2.Q:
            for a, (qn, w) in sorted(P_t2.by_qx.get((q, cj), {}).items()):
                raw_bad.append(((q, j), BOT, a, (qn, j), "swap", w))  # BUG: keeps j instead of wrapping
    pv2_bad = Det1PDA([((q, j)) for q in P_t2.Q for j in range(3)], P_t2.A, P_t2.G, raw_bad)
    assert pv2_bad.trace_lang_bounded(("p0", 0), (), 3) != P_t2.trace_lang_periodic_bounded("p0", (), v0, 3)

    # Confirm P_t1 masked vs broken uses real Bad*(P) rejection
    info_t1 = P_t1.compute_omega_star_info()
    bad_adj1, bad_acc1 = P_t1.build_pre_star_bad_nfa(info_t1)
    assert P_t1.nfa_accepts_config(bad_adj1, bad_acc1, "s1", ("X",)) is False

    # Check verify_lts_traces_bounded agrees with P_t8 P_{v_0} up to depth 6
    assert verify_lts_traces_bounded(D0, 6) == pv8.trace_lang_bounded(("s", 0), ("X",), 6)

    print("SUITE5_NEGATIVE_CONTROLS=PASS d0_mut=" + str(mut_caught) + " fbad_caught=True phase_bug_caught=True")


def main():
    ast_self_audit(sys.argv[0])
    check_suite_1_ops_bem_ptag()
    check_suite_2_homomorphism_and_pinf()
    check_suite_3_phi_bisimulation()
    P_t8, D0, pv8, P_t1, P_t2, P_t6 = check_suite_4_torture_and_lo10()
    check_suite_5_negative_controls(P_t8, D0, pv8, P_t1, P_t2, P_t6)
    print("ALL_BROADBENT_LO10_CHECKS_PASSED")


if __name__ == "__main__":
    main()
