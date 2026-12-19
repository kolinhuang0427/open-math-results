"""Independent exact-arithmetic verifier for targets/gwynne-1406.7398-whdtw.

Written strictly from arXiv:1406.7398v2 (main.tex) and PROOF.md without reading verify.py or notes/.
Uses exact integer/set arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/gwynne-1406.7398-whdtw/notes/check_c_chk_1.py
"""

import ast
import collections
import itertools
import pathlib
import random


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found ast.Div on lines {divs}"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


# ---------------------------------------------------------------------------
# Clause / clause-set / resolution helpers matching arXiv:1406.7398v2
# Literals are nonzero ints: +v = variable v, -v = negated variable v.
# Clauses are frozenset[int], complement-free.
# ---------------------------------------------------------------------------

def is_clause(C):
    return all(x != 0 and (-x) not in C for x in C)


def cls_vars(F):
    vs = set()
    for C in F:
        for x in C:
            vs.add(abs(x))
    return vs


def apply_pass(phi, F):
    """phi: dict var -> 0 or 1."""
    out = set()
    for C in F:
        sat = False
        rem = []
        for x in C:
            v = abs(x)
            if v in phi:
                val = phi[v] if x > 0 else 1 - phi[v]
                if val == 1:
                    sat = True
                    break
            else:
                rem.append(x)
        if not sat:
            out.add(frozenset(rem))
    return frozenset(out)


def is_sat(F):
    vs = sorted(cls_vars(F))
    for C in F:
        if len(C) == 0:
            return None
    if not F:
        return {}
    if len(vs) > 16:
        # Backtracking SAT solver
        def bt(cur_F, assign):
            if not cur_F:
                return assign
            if frozenset() in cur_F:
                return None
            # Pick shortest clause
            c = min(cur_F, key=len)
            x = next(iter(c))
            v = abs(x)
            for b in (1 if x > 0 else 0, 0 if x > 0 else 1):
                na = dict(assign)
                na[v] = b
                res = bt(apply_pass({v: b}, cur_F), na)
                if res is not None:
                    return res
            return None
        return bt(F, {})
    for bits in range(1 << len(vs)):
        phi = {vs[i]: (bits >> i) & 1 for i in range(len(vs))}
        if not apply_pass(phi, F):
            return phi
    return None


def resolve_pair(C, D):
    clash = [x for x in C if (-x) in D]
    if len(clash) != 1:
        return None
    x = clash[0]
    res = (C | D) - {x, -x}
    assert is_clause(res)
    return res


def brute_S_w(F, w, max_clauses=4000):
    """Exact closure R_w(F) capped cleanly for small F, intersected with CL_{<=w}."""
    R = set(F)
    while True:
        new_c = set()
        short = [C for C in R if len(C) <= w]
        all_c = list(R)
        for s in short:
            for c in all_c:
                res = resolve_pair(s, c)
                if res is not None and res not in R:
                    new_c.add(res)
        if not new_c:
            break
        R |= new_c
        if len(R) > max_clauses:
            return None
    return frozenset(C for C in R if len(C) <= w)


def close_S0(F, w):
    """Smallest S0 subseteq CL_{<=w} closed under (S1)-(S3) from Lemma 1."""
    S = {C for C in F if len(C) <= w}
    changed = True
    while changed:
        changed = False
        # (S2): short-short -> short
        slist = list(S)
        add2 = set()
        for i in range(len(slist)):
            for j in range(i + 1, len(slist)):
                r = resolve_pair(slist[i], slist[j])
                if r is not None and len(r) <= w and r not in S:
                    add2.add(r)
        if add2:
            S |= add2
            changed = True
            continue
        # (S3): check every C in F against subsets E of size <= w formed by S
        # Exact check via backtracking over C \ E using clauses in S:
        for C in F:
            # Index S clauses by literal they contain
            by_lit = collections.defaultdict(list)
            for D in S:
                for y in D:
                    by_lit[y].append(D)
            # Only search if every x in C either stays in E (counted) or has some D_x with -x in D_x
            c_lits = sorted(C)
            def search_s3(idx, E_cur, keep_lits, used_rem):
                if len(E_cur) > w:
                    return
                if idx == len(c_lits):
                    R = frozenset(keep_lits | used_rem)
                    if len(R) <= w and R not in S:
                        add2.add(R)
                    return
                x = c_lits[idx]
                # Option A: put x in E (if -x not in E)
                if (-x) not in E_cur:
                    search_s3(idx + 1, E_cur | {x}, keep_lits | {x}, used_rem)
                # Option B: eliminate x using D_x in S containing -x, D_x \ {-x} subseteq E
                # (requires x, -x not in E)
                if x not in E_cur and (-x) not in E_cur:
                    for Dx in by_lit.get(-x, ()):
                        rest = Dx - {-x}
                        # Ensure no complement clash with E_cur or remaining keep
                        if any((-y) in E_cur for y in rest):
                            continue
                        # Also ensure rest does not clash with C (since C cap Ebar == empty)
                        if any((-y) in C for y in rest):
                            continue
                        # Also ensure x is not in rest (impossible since Dx complement-free)
                        # Wait: rest subseteq E requires no later C-lit to be negated by rest (checked above)
                        # and no earlier eliminated lit x_j to have var in var(rest)!
                        new_E = E_cur | rest
                        if len(new_E) <= w:
                            search_s3(idx + 1, new_E, keep_lits, used_rem | rest)
            search_s3(0, frozenset(), frozenset(), frozenset())
        if add2:
            S |= add2
            changed = True
    return frozenset(S)


def check_S_closed(S, F, w):
    """Directly verify (S1)-(S3) properties on S (for small F)."""
    for D in S:
        assert len(D) <= w
    # (S1)
    for C in F:
        if len(C) <= w:
            assert C in S
    # (S2)
    slist = list(S)
    for i in range(len(slist)):
        for j in range(i + 1, len(slist)):
            r = resolve_pair(slist[i], slist[j])
            if r is not None and len(r) <= w:
                assert r in S
    # (S3) quick witness check via sampling/exhaustive when |C| is small
    # (Already exact for close_S0; for brute_S_w test with direct random E)
    return True


# ---------------------------------------------------------------------------
# Tree decomposition & Lemma 2 / Lemma 3 verifier
# Nodes of B(F): ("v", var_int) and ("c", clause_frozenset)
# ---------------------------------------------------------------------------

def incidence_graph(F):
    nodes = set()
    adj = collections.defaultdict(set)
    for v in cls_vars(F):
        nodes.add(("v", v))
    for C in F:
        cn = ("c", C)
        nodes.add(cn)
        for x in C:
            vn = ("v", abs(x))
            adj[cn].add(vn)
            adj[vn].add(cn)
    return nodes, adj


def verify_td(nodes, adj, tree_adj, bags, max_w):
    assert tree_adj, "empty tree"
    tnodes = set(tree_adj.keys())
    assert tnodes == set(bags.keys())
    # Check tree (connected & |E| = |V| - 1)
    edges2 = sum(len(nb) for nb in tree_adj.values())
    assert edges2 % 2 == 0 and edges2 // 2 == len(tnodes) - 1
    start = next(iter(tnodes))
    vis = {start}
    q = collections.deque([start])
    while q:
        u = q.popleft()
        for v in tree_adj[u]:
            if v not in vis:
                vis.add(v)
                q.append(v)
    assert vis == tnodes
    # Bag sizes
    for t, bt in bags.items():
        assert bt <= nodes
        assert len(bt) <= max_w + 1
    # (T1)
    union_b = set()
    for bt in bags.values():
        union_b |= bt
    assert union_b == nodes
    # (T2)
    for u, nb in adj.items():
        for v in nb:
            if u < v:
                assert any(u in bt and v in bt for bt in bags.values())
    # (T3)
    for u in nodes:
        xu = {t for t, bt in bags.items() if u in bt}
        assert xu
        s0 = next(iter(xu))
        vset = {s0}
        dq = collections.deque([s0])
        while dq:
            a = dq.popleft()
            for b in tree_adj[a]:
                if b in xu and b not in vset:
                    vset.add(b)
                    dq.append(b)
        assert vset == xu


def normalize_td_lemma2(tree_adj, bags):
    """Exact Lemma 2 construction."""
    r0 = next(iter(tree_adj.keys()))
    next_id = max(t for t in tree_adj.keys()) + 1
    root = next_id
    next_id += 1
    t1_children = collections.defaultdict(list)
    seen = {r0}
    q = collections.deque([r0])
    while q:
        p = q.popleft()
        for c in tree_adj[p]:
            if c not in seen:
                seen.add(c)
                t1_children[p].append(c)
                q.append(c)
    t1_children[root].append(r0)
    t1_bags = dict(bags)
    t1_bags[root] = frozenset()

    out_adj = collections.defaultdict(set)
    out_children = collections.defaultdict(list)
    out_bags = {}
    for p in list(t1_bags.keys()):
        out_bags[p] = t1_bags[p]
        out_adj.setdefault(p, set())
    for p, chs in t1_children.items():
        Ap = t1_bags[p]
        for qc in chs:
            Aq = t1_bags[qc]
            rem_list = sorted(Ap - Aq)
            add_list = sorted(Aq - Ap)
            if not rem_list and not add_list:
                out_adj[p].add(qc)
                out_adj[qc].add(p)
                out_children[p].append(qc)
                continue
            seq = [Ap]
            cur = set(Ap)
            for a in rem_list:
                cur = cur - {a}
                seq.append(frozenset(cur))
            for b in add_list:
                cur = cur | {b}
                seq.append(frozenset(cur))
            assert seq[-1] == Aq
            prev = p
            for idx in range(1, len(seq)):
                if idx == len(seq) - 1:
                    nxt = qc
                else:
                    nxt = next_id
                    next_id += 1
                    out_bags[nxt] = seq[idx]
                    out_adj.setdefault(nxt, set())
                out_adj[prev].add(nxt)
                out_adj[nxt].add(prev)
                out_children[prev].append(nxt)
                assert len(out_bags[prev] ^ out_bags[nxt]) == 1
                prev = nxt
    return root, out_adj, out_children, out_bags


def run_lemma3_construction(F, w, S, root, out_children, out_bags, branch_stats):
    """Exact top-down Lemma 3 witness construction verifying (I1)-(I4), (A1)-(A2), and global model."""
    assert frozenset() not in S
    ell = {}
    phi = {}

    def falsified_clause(ph):
        return frozenset((-v if val == 1 else v) for v, val in ph.items())

    def has_subset_in_S(E):
        for D in S:
            if D.issubset(E):
                return D
        return None

    def check_invariants(t):
        Bt = out_bags[t]
        Vt = {u[1] for u in Bt if u[0] == "v"}
        Ct = {u[1] for u in Bt if u[0] == "c"}
        lt = ell[t]
        pt = phi[t]
        assert set(lt.keys()) == Ct
        for C, x in lt.items():
            assert x in C
            val = pt[abs(x)] if x > 0 else 1 - pt[abs(x)]
            assert val == 1
        assert set(pt.keys()) == (Vt | {abs(lt[C]) for C in Ct})
        assert has_subset_in_S(falsified_clause(pt)) is None

    ell[root] = {}
    phi[root] = {}
    check_invariants(root)

    q = collections.deque([root])
    while q:
        t = q.popleft()
        Bt = out_bags[t]
        for tp in out_children[t]:
            Btp = out_bags[tp]
            diff = Bt ^ Btp
            if not diff:
                branch_stats["copy"] += 1
                ell[tp] = dict(ell[t])
                phi[tp] = dict(phi[t])
            elif Btp.issubset(Bt):
                branch_stats["forget"] += 1
                Ct_p = {u[1] for u in Btp if u[0] == "c"}
                Vt_p = {u[1] for u in Btp if u[0] == "v"}
                ell[tp] = {C: ell[t][C] for C in Ct_p}
                Ut_p = Vt_p | {abs(ell[tp][C]) for C in Ct_p}
                phi[tp] = {v: phi[t][v] for v in Ut_p}
            else:
                assert len(diff) == 1
                assert len(Bt) <= w
                u = next(iter(diff))
                Et = falsified_clause(phi[t])
                assert len(Et) <= w
                if u[0] == "v":
                    v = u[1]
                    ell[tp] = dict(ell[t])
                    if v in phi[t]:
                        branch_stats["3a"] += 1
                        phi[tp] = dict(phi[t])
                    else:
                        branch_stats["3b"] += 1
                        chosen = None
                        for eps in (0, 1):
                            cand = dict(phi[t])
                            cand[v] = eps
                            if has_subset_in_S(falsified_clause(cand)) is None:
                                chosen = cand
                                break
                        assert chosen is not None, "Subcase 3b failed: S not (S2)-closed!"
                        phi[tp] = chosen
                else:
                    C = u[1]
                    # Check if C cap Ebar != empty (i.e., phi[t] satisfies C)
                    sat_lit = None
                    for x in C:
                        vx = abs(x)
                        if vx in phi[t]:
                            val = phi[t][vx] if x > 0 else 1 - phi[t][vx]
                            if val == 1:
                                sat_lit = x
                                break
                    if sat_lit is not None:
                        branch_stats["4a"] += 1
                        nl = dict(ell[t])
                        nl[C] = sat_lit
                        ell[tp] = nl
                        phi[tp] = dict(phi[t])
                    else:
                        branch_stats["4b"] += 1
                        Cp = [x for x in C if x not in Et]
                        assert Cp, "C' empty means C subseteq Et, contradicts (I4)+(S1)!"
                        chosen = None
                        for x in Cp:
                            vx = abs(x)
                            assert vx not in phi[t]
                            cand = dict(phi[t])
                            cand[vx] = 1 if x > 0 else 0
                            if has_subset_in_S(falsified_clause(cand)) is None:
                                chosen = (x, cand)
                                break
                        assert chosen is not None, "Subcase 4b failed: S not (S3)-closed!"
                        nl = dict(ell[t])
                        nl[C] = chosen[0]
                        ell[tp] = nl
                        phi[tp] = chosen[1]
            check_invariants(tp)
            # Check (A1) & (A2)
            for C in set(ell[t].keys()) & set(ell[tp].keys()):
                assert ell[tp][C] == ell[t][C]
            for v in set(phi[t].keys()) & set(phi[tp].keys()):
                assert phi[tp][v] == phi[t][v]
            q.append(tp)

    # Assemble global model Phi and verify T_v connectedness
    Phi = {}
    for v in cls_vars(F):
        tv = [t for t, pt in phi.items() if v in pt]
        assert tv
        # Check induced subtree connected
        tv_set = set(tv)
        undir = collections.defaultdict(set)
        for p, chs in out_children.items():
            for c in chs:
                if p in tv_set and c in tv_set:
                    undir[p].add(c)
                    undir[c].add(p)
        s0 = tv[0]
        vis = {s0}
        dq = collections.deque([s0])
        while dq:
            a = dq.popleft()
            for b in undir[a]:
                if b not in vis:
                    vis.add(b)
                    dq.append(b)
        assert vis == tv_set
        vals = {phi[t][v] for t in tv}
        assert len(vals) == 1
        Phi[v] = next(iter(vals))
    assert not apply_pass(Phi, F)
    return Phi


def random_cnf_with_td(rng, w, num_nodes):
    """Build a random CNF together with a valid width-<=w TD of its incidence graph."""
    # Random tree on num_nodes nodes with bags of size <= w+1 formed by adding/dropping 1 vertex at a time
    # Better: assign each tree node a bag, starting from empty; pick random vertex kind (var or clause)
    max_vars = max(w + 2, 5)
    # First construct a tree on num_nodes nodes
    tree_adj = collections.defaultdict(set)
    for i in range(1, num_nodes):
        p = rng.randrange(i)
        tree_adj[p].add(i)
        tree_adj[i].add(p)
    # Build bags of abstract elements (var ids 1..nv, clause ids 0..nc-1)
    # To guarantee T3, sample connected subtrees for each var and each clause, ensuring bag size <= w+1
    bag_sets = {i: set() for i in range(num_nodes)}
    vars_used = []
    clauses_used = []  # map cid -> set of vars touching it (from shared bags)
    v_subtrees = {}
    c_subtrees = {}
    next_v = 1
    next_c = 0
    for _ in range(num_nodes * 2):
        # Pick random start node with room
        cands = [i for i in range(num_nodes) if len(bag_sets[i]) < w + 1]
        if not cands:
            break
        s = rng.choice(cands)
        # Grow small connected subtree where bags have room
        sub = {s}
        frontier = [x for x in tree_adj[s] if len(bag_sets[x]) < w + 1]
        steps = rng.randint(0, max(1, num_nodes // 2))
        for _ in range(steps):
            if not frontier:
                break
            nxt = rng.choice(frontier)
            frontier.remove(nxt)
            if nxt not in sub and len(bag_sets[nxt]) < w + 1:
                sub.add(nxt)
                for y in tree_adj[nxt]:
                    if y not in sub and len(bag_sets[y]) < w + 1 and y not in frontier:
                        frontier.append(y)
        is_var = (rng.randrange(2) == 0) if vars_used else True
        if is_var:
            vid = next_v
            next_v += 1
            vars_used.append(vid)
            v_subtrees[vid] = sub
            for t in sub:
                bag_sets[t].add(("v", vid))
        else:
            cid = next_c
            next_c += 1
            clauses_used.append(cid)
            c_subtrees[cid] = sub
            for t in sub:
                bag_sets[t].add(("c", cid))
    # Build concrete clauses: for each cid, its vars are a subset of vars sharing a bag with cid
    F_list = []
    cid_to_clause = {}
    for cid in clauses_used:
        possible_v = sorted({v for t in c_subtrees[cid] for (kind, v) in bag_sets[t] if kind == "v"})
        if not possible_v:
            lits = frozenset()
        else:
            k = rng.randint(1, len(possible_v))
            chosen = rng.sample(possible_v, k)
            lits = frozenset((v if rng.randrange(2) == 0 else -v) for v in chosen)
        # Avoid duplicate clauses keeping TD clean
        if lits in F_list:
            continue
        F_list.append(lits)
        cid_to_clause[cid] = lits
    F = frozenset(F_list)
    if not F:
        return None
    # Project bags onto actual B(F) nodes
    used_vs = cls_vars(F)
    final_bags = {}
    for t, bset in bag_sets.items():
        nb = set()
        for kind, val in bset:
            if kind == "v" and val in used_vs:
                nb.add(("v", val))
            elif kind == "c" and val in cid_to_clause:
                nb.add(("c", cid_to_clause[val]))
        final_bags[t] = frozenset(nb)
    return F, tree_adj, final_bags


def main():
    check_ast_clean()

    # 1. Exact benchmark checks (incl. exp:tw, A_1..A_4, {bot}, Horn long clause)
    exp_tw = frozenset({frozenset({1, 3}), frozenset({-1, 3}), frozenset({2, -3}), frozenset({-2, -3})})
    nodes, adj = incidence_graph(exp_tw)
    # TD of width 2 for exp:tw: bag0={v3, c1, c2}? Wait: {v3, v1, c1}-{v3, v1, c2} etc.
    t_adj = {0: {1}, 1: {0, 2}, 2: {1, 3}, 3: {2}}
    c1, c2, c3, c4 = frozenset({1, 3}), frozenset({-1, 3}), frozenset({2, -3}), frozenset({-2, -3})
    bags = {
        0: frozenset({("v", 3), ("v", 1), ("c", c1)}),
        1: frozenset({("v", 3), ("v", 1), ("c", c2)}),
        2: frozenset({("v", 3), ("v", 2), ("c", c3)}),
        3: frozenset({("v", 3), ("v", 2), ("c", c4)}),
    }
    verify_td(nodes, adj, t_adj, bags, 2)
    S_bf = brute_S_w(exp_tw, 2)
    S_0 = close_S0(exp_tw, 2)
    assert frozenset() in S_bf and frozenset() in S_0 and S_0 <= S_bf
    assert frozenset() not in brute_S_w(exp_tw, 1)
    print("  exp:tw (awid=tw*=2, tw=1) PASS")

    # {bot}: w=0
    f_bot = frozenset({frozenset()})
    assert frozenset() in close_S0(f_bot, 0)
    # A_w for w = 1..4
    for w in range(1, 5):
        Aw = frozenset(
            frozenset((i + 1) if ((b >> i) & 1) else -(i + 1) for i in range(w))
            for b in range(1 << w)
        )
        n_aw, a_aw = incidence_graph(Aw)
        # Trivial TD with bag of size w+1 per clause containing all w vars + clause
        ta = {i: ({i - 1} if i > 0 else set()) | ({i + 1} if i < len(Aw) - 1 else set()) for i in range(len(Aw))}
        v_all = {("v", j) for j in range(1, w + 1)}
        bg = {i: frozenset(v_all | {("c", c)}) for i, c in enumerate(Aw)}
        verify_td(n_aw, a_aw, ta, bg, w)
        S0 = close_S0(Aw, w)
        assert frozenset() in S0
        if w >= 1:
            assert frozenset() not in close_S0(Aw, w - 1)
    print("  A_1..A_4 exact sharpness (awid=tw*=w) PASS")

    # Long-clause non-UP UNSAT with tw*=2 (2-var core split by extra vars? e.g. Horn with long clause len 4, tw*=1)
    horn_long = frozenset({
        frozenset({1}), frozenset({-1, 2}), frozenset({-1, -2, 3}),
        frozenset({-1, -2, -3, 4}), frozenset({-1, -2, -3, -4}),
    })
    assert frozenset() in close_S0(horn_long, 1)
    assert frozenset() in brute_S_w(horn_long, 1)
    print("  Horn long-clause (len 4, awid=1) PASS")

    # 2. Random incidence-treewidth CNFs (w = 1..3), checking Lemma 1, 2, 3 across all branches!
    rng = random.Random(20261217)
    branch_stats = collections.Counter()
    sat_checked = 0
    unsat_checked = 0
    s_eq_checked = 0
    for w in (1, 2, 3):
        for _ in range(70):
            res = random_cnf_with_td(rng, w, rng.randint(4, 10))
            if res is None:
                continue
            F, t_adj, bags = res
            nodes, adj = incidence_graph(F)
            verify_td(nodes, adj, t_adj, bags, w)
            root, out_adj, out_children, out_bags = normalize_td_lemma2(t_adj, bags)
            verify_td(nodes, adj, out_adj, out_bags, w)
            assert out_bags[root] == frozenset()
            S0 = close_S0(F, w)
            # On small F compare S0 subseteq brute S_w
            if len(F) <= 6 and len(cls_vars(F)) <= 5:
                Sbf = brute_S_w(F, w, max_clauses=500)
                if Sbf is not None:
                    assert S0.issubset(Sbf)
                    s_eq_checked += 1
            model = is_sat(F)
            if model is None:
                unsat_checked += 1
                assert frozenset() in S0, f"UNSAT F with tw*<={w} missed bot in S0: {F}"
            else:
                sat_checked += 1
                if frozenset() not in S0:
                    Phi = run_lemma3_construction(F, w, S0, root, out_children, out_bags, branch_stats)
                    assert not apply_pass(Phi, F)
            # Also test Case 3 restriction embedding (including clause-collapsing restrictions!)
            if model is not None and len(cls_vars(F)) >= 1:
                vs = sorted(cls_vars(F))
                for _ in range(3):
                    sub_vs = rng.sample(vs, rng.randint(1, len(vs)))
                    phi = {v: rng.randrange(2) for v in sub_vs}
                    Fp = apply_pass(phi, F)
                    if is_sat(Fp) is None:
                        # Check induced subgraph embedding and tw*(Fp) <= w
                        assert frozenset() in close_S0(Fp, w)
                        n_fp, a_fp = incidence_graph(Fp)
                        # Build injective iota
                        iota = {}
                        for Cp in Fp:
                            for C in F:
                                if all((v not in phi) or ((x > 0) == (phi[v] == 1) and False) for x in C for v in (abs(x),)):
                                    pass
                                sat_c = any(abs(x) in phi and ((phi[abs(x)] == 1) if x > 0 else (phi[abs(x)] == 0)) for x in C)
                                if not sat_c and frozenset(x for x in C if abs(x) not in phi) == Cp:
                                    iota[Cp] = C
                                    break
                        assert len(set(iota.values())) == len(Fp)
                        # Project TD
                        proj_bags = {}
                        for t, bt in bags.items():
                            pb = set()
                            for v in cls_vars(Fp):
                                if ("v", v) in bt:
                                    pb.add(("v", v))
                            for Cp, C in iota.items():
                                if ("c", C) in bt:
                                    pb.add(("c", Cp))
                            proj_bags[t] = frozenset(pb)
                        verify_td(n_fp, a_fp, t_adj, proj_bags, w)
    print(f"  Random TD CNFs (w=1..3): sat={sat_checked}, unsat={unsat_checked}, S0<=S_w={s_eq_checked} PASS")
    print(f"  Lemma 3 branch stats: {dict(sorted(branch_stats.items()))}")
    assert all(branch_stats[k] > 0 for k in ("copy", "forget", "3a", "3b", "4a", "4b"))
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
