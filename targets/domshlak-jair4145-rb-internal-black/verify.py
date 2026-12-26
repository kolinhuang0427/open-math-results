"""Pure-integer verification script for domshlak-jair4145-rb-internal-black.

Verifies:
1. AST self-audit (zero floats, zero div/mod/pow/shifts/bitwise ops).
2. Lemma 1 (SCS_2 -> MSCS_4* via f(0)=02, f(1)=13): stutter-freeness,
   initial-symbol != 2, erasing morphisms pi and rho, exact optimal-length
   relation opt_MSCS4(f(S)) == 2 * opt_SCS2(S) on small families, and a
   stutter-present example explaining why stutter-freeness is necessary.
3. Lemma 2 (stutter-free run-length compression preserving subsequences).
4. Theorem 1 (Pi_4) and Theorem 2 (Pi_bin) structural checks: DAG,
   internal black nodes, exact in-degrees, explicit verified tree
   decompositions (tw == 2 for Pi_4, tw <= 4 for Pi_bin), symmetric
   invertibility, binary domains (all in Pi_bin, all red in Pi_4),
   |D^+(v)| (M-unfoldable), |PR_v| == 1 (prevail decomposable), unary
   unit-cost operators, and even-weight Hamming-distance-2 code in {0,1}^3.
5. Exact optimal RB plan costs via full RB state-space BFS for both Pi_4
   and Pi_bin, matching 1 + L + 2*opt_SCS2(S) and 1 + L + 4*opt_SCS2(S),
   plus explicit forward plan simulation and length-bound checks.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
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
    )
    banned_augops = banned_binops
    banned_calls = {"float", "complex", "pow", "divmod", "round", "eval", "exec"}
    allowed_imports = {"ast", "sys"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, "Disallowed import: " + alias.name
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), "Float/complex constant"
        if isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_binops), "Banned BinOp"
        if isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, banned_augops), "Banned AugAssign"
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in banned_calls, "Banned call: " + node.func.id
            elif isinstance(node.func, ast.Attribute):
                assert node.func.attr not in banned_calls, "Banned attr: " + node.func.attr
    return nodes


# ---------------------------------------------------------------------------
# Morphisms and subsequence utilities
# ---------------------------------------------------------------------------

def morph_f(w):
    out = []
    for ch in w:
        if ch == 0:
            out.append(0)
            out.append(2)
        elif ch == 1:
            out.append(1)
            out.append(3)
        else:
            raise AssertionError("Non-binary symbol")
    return tuple(out)


def morph_pi(u):
    return tuple(ch for ch in u if ch == 0 or ch == 1)


def morph_rho(u):
    out = []
    for ch in u:
        if ch == 2:
            out.append(0)
        elif ch == 3:
            out.append(1)
    return tuple(out)


def is_subseq(sub, sup):
    i = 0
    n = len(sub)
    for ch in sup:
        if i < n and ch == sub[i]:
            i = i + 1
    return i == n


def is_stutter_free(seq):
    for i in range(1, len(seq)):
        if seq[i] == seq[i - 1]:
            return False
    return True


def compress_runs(seq):
    out = []
    for ch in seq:
        if not out or out[-1] != ch:
            out.append(ch)
    return tuple(out)


def all_words(alphabet, max_len, min_len=0):
    res = []
    layer = [()]
    if min_len == 0:
        res.append(())
    for length in range(1, max_len + 1):
        nxt = []
        for w in layer:
            for a in alphabet:
                nw = w + (a,)
                nxt.append(nw)
                if length >= min_len:
                    res.append(nw)
        layer = nxt
    return res


def brute_opt_scs(words, alphabet, max_len):
    for length in range(0, max_len + 1):
        layer = [()]
        for _ in range(length):
            nxt = []
            for w in layer:
                for a in alphabet:
                    nxt.append(w + (a,))
            layer = nxt
        for cand in layer:
            ok = True
            for target in words:
                if not is_subseq(target, cand):
                    ok = False
                    break
            if ok:
                return length, cand
    return -1, None


def dp_opt_mscs4(words, start_sym):
    """Exact BFS shortest sequence over {0,1,2,3} from start_sym matching all words."""
    targets = tuple(tuple(w) for w in words)
    goal = tuple(len(w) for w in targets)
    init = tuple(0 for _ in targets)
    init_state = (start_sym, init)
    if init == goal:
        return 0, ()
    seen = {init_state}
    queue = [(init_state, ())]
    head = 0
    while head < len(queue):
        (cur, pos), path = queue[head]
        head = head + 1
        for nxt_sym in (0, 1, 2, 3):
            if nxt_sym == cur:
                continue
            npos = []
            for idx in range(len(targets)):
                p = pos[idx]
                if p < goal[idx] and targets[idx][p] == nxt_sym:
                    npos.append(p + 1)
                else:
                    npos.append(p)
            npos_t = tuple(npos)
            npath = path + (nxt_sym,)
            if npos_t == goal:
                return len(npath), npath
            nstate = (nxt_sym, npos_t)
            if nstate not in seen:
                seen.add(nstate)
                queue.append((nstate, npath))
    raise AssertionError("Unreachable goal in dp_opt_mscs4")


def check_lemma1_and_lemma2():
    # Check f(w) properties on all nonempty binary words of length 1..6.
    bin_words = all_words((0, 1), 6, min_len=1)
    for w in bin_words:
        fw = morph_f(w)
        assert len(fw) == 2 * len(w)
        assert is_stutter_free(fw)
        assert fw[0] == 0 or fw[0] == 1
        assert morph_pi(fw) == w
        assert morph_rho(fw) == w

    # Check |pi(u)| + |rho(u)| == |u| and subsequence preservation on {0,1,2,3}^0..4.
    quad_words = all_words((0, 1, 2, 3), 4, min_len=0)
    proj_checks = 0
    for u in quad_words:
        pu = morph_pi(u)
        ru = morph_rho(u)
        assert len(pu) + len(ru) == len(u)
        proj_checks = proj_checks + 1
        for w in ((0,), (1,), (0, 1), (1, 0), (0, 0), (1, 1)):
            if is_subseq(morph_f(w), u):
                assert is_subseq(w, pu)
                assert is_subseq(w, ru)

    # Check Lemma 2 on all sequences x_0=2, x_1..x_5 in {0,1,2,3}.
    comp_checks = 0
    sub_targets = ((0,), (1,), (3,), (0, 1), (1, 2), (0, 2), (1, 3), (0, 2, 0), (1, 3, 0))
    for tail in all_words((0, 1, 2, 3), 5, min_len=0):
        x = (2,) + tail
        y = compress_runs(x)
        assert y[0] == 2
        assert is_stutter_free(y)
        assert len(y) - 1 <= len(tail)
        u_comp = y[1:]
        for w in sub_targets:
            if is_subseq(w, x):
                assert is_subseq(w, u_comp)
        comp_checks = comp_checks + 1

    # Check exact optimal-length equality opt_MSCS4(f(S)) == 2 * opt_SCS2(S)
    # on a comprehensive family of binary word sets.
    families = [
        ((0,),),
        ((1,),),
        ((0, 0),),
        ((1, 1),),
        ((0, 1),),
        ((0,), (1,)),
        ((0, 1), (1, 0)),
        ((0, 0), (1, 1)),
        ((0, 1), (1, 1)),
        ((0, 0), (0, 1), (1, 0)),
        ((0, 1, 0), (1, 0, 1)),
        ((0, 0, 1), (1, 0, 0)),
        ((0, 1, 1), (1, 1, 0)),
        ((0, 1), (1, 0), (0, 0), (1, 1)),
    ]
    for fam in families:
        opt2, wit2 = brute_opt_scs(fam, (0, 1), 6)
        assert opt2 >= 1
        ffam = tuple(morph_f(w) for w in fam)
        opt4, wit4 = dp_opt_mscs4(ffam, 2)
        assert opt4 == 2 * opt2, (fam, opt2, opt4)
        # Forward witness f(wit2) matches exact optimal length and is stutter-free.
        fwit = morph_f(wit2)
        assert len(fwit) == opt4
        assert is_stutter_free(fwit) and fwit[0] != 2
        for u_j in ffam:
            assert is_subseq(u_j, fwit)
        # Backward projections yield common supersequences of length <= opt2.
        p4 = morph_pi(wit4)
        r4 = morph_rho(wit4)
        for w in fam:
            assert is_subseq(w, p4) and is_subseq(w, r4)
        assert len(p4) <= opt2 or len(r4) <= opt2

    # Check backward inequality for all u of length <= 2*opt2 - 1 on ((0,1),(1,0)) (opt2=3).
    small_fam = ((0, 1), (1, 0))
    f_small = tuple(morph_f(w) for w in small_fam)
    for u in all_words((0, 1, 2, 3), 5, min_len=0):
        assert not (is_subseq(f_small[0], u) and is_subseq(f_small[1], u))

    # Sanity check: for stutter-present word (0, 0), stutter-free MSCS from 2 costs 3
    # (2 -> 0 -> 1 -> 0), whereas under RB semantics b stays at 0 and fires both
    # set actions in a single visit (only 1 move 2 -> 0, total RB cost 1 + 2 + 1 = 4 < 6).
    stutter_opt, _ = dp_opt_mscs4(((0, 0),), 2)
    assert stutter_opt == 3
    t_stutter = {
        "vars_r": ("r0", "v_0_0", "v_0_1"),
        "vars_b": ("b",),
        "domains": {"r0": (0, 1), "b": (0, 1, 2, 3), "v_0_0": (0, 1), "v_0_1": (0, 1)},
        "init": {"r0": 0, "b": 2, "v_0_0": 0, "v_0_1": 0},
        "goal": {"r0": 1, "v_0_0": 1, "v_0_1": 1},
        "actions": (
            ("init", (("r0", 0),), (("r0", 1),), 1),
            ("move_2_0", (("r0", 1), ("b", 2)), (("b", 0),), 1),
            ("move_0_1", (("r0", 1), ("b", 0)), (("b", 1),), 1),
            ("move_1_0", (("r0", 1), ("b", 1)), (("b", 0),), 1),
            ("set_0_0", (("b", 0), ("v_0_0", 0)), (("v_0_0", 1),), 1),
            ("set_0_1", (("v_0_0", 1), ("b", 0), ("v_0_1", 0)), (("v_0_1", 1),), 1),
        ),
    }
    assert rb_bfs_opt(t_stutter) == 4

    return len(bin_words), proj_checks, comp_checks, len(families)


# ---------------------------------------------------------------------------
# Red-Black planning task representation and exact structural verification
# ---------------------------------------------------------------------------

CODE = {
    0: (0, 0, 0),
    1: (0, 1, 1),
    2: (1, 0, 1),
    3: (1, 1, 0),
}
INV_CODE = {v: k for k, v in CODE.items()}


def hamming(a, b):
    d = 0
    for i in range(len(a)):
        if a[i] != b[i]:
            d = d + 1
    return d


def build_pi4(u_words):
    assert len(u_words) >= 1
    for u in u_words:
        assert len(u) >= 1 and is_stutter_free(u) and u[0] != 2
    vars_r = ["r0"]
    vars_b = ["b"]
    domains = {"r0": (0, 1), "b": (0, 1, 2, 3)}
    init = {"r0": 0, "b": 2}
    goal = {"r0": 1}
    actions = [("init", (("r0", 0),), (("r0", 1),), 1)]
    for x in (0, 1, 2, 3):
        for y in (0, 1, 2, 3):
            if x != y:
                actions.append(
                    ("move_" + str(x) + "_" + str(y), (("r0", 1), ("b", x)), (("b", y),), 1)
                )
    for j in range(len(u_words)):
        u = u_words[j]
        for h in range(len(u)):
            vname = "v_" + str(j) + "_" + str(h)
            vars_r.append(vname)
            domains[vname] = (0, 1)
            init[vname] = 0
            goal[vname] = 1
            if h == 0:
                pre = (("b", u[h]), (vname, 0))
            else:
                prev = "v_" + str(j) + "_" + str(h - 1)
                pre = ((prev, 1), ("b", u[h]), (vname, 0))
            actions.append(("set_" + str(j) + "_" + str(h), pre, ((vname, 1),), 1))
    # Explicit tree decomposition.
    bags = [("B0", frozenset(("r0", "b")))]
    t_edges = []
    for j in range(len(u_words)):
        u = u_words[j]
        for h in range(len(u)):
            bname = "B_" + str(j) + "_" + str(h)
            if h == 0:
                bags.append((bname, frozenset(("b", "v_" + str(j) + "_0"))))
                t_edges.append(("B0", bname))
            else:
                vprev = "v_" + str(j) + "_" + str(h - 1)
                vcur = "v_" + str(j) + "_" + str(h)
                bags.append((bname, frozenset(("b", vprev, vcur))))
                t_edges.append(("B_" + str(j) + "_" + str(h - 1), bname))
    return {
        "vars_r": tuple(vars_r),
        "vars_b": tuple(vars_b),
        "domains": domains,
        "init": init,
        "goal": goal,
        "actions": tuple(actions),
        "bags": bags,
        "t_edges": t_edges,
    }


def build_pibin(u_words):
    assert len(u_words) >= 1
    for u in u_words:
        assert len(u) >= 1 and is_stutter_free(u) and u[0] != 2
    vars_r = ["r0"]
    vars_b = ["b1", "b2", "b3"]
    domains = {"r0": (0, 1), "b1": (0, 1), "b2": (0, 1), "b3": (0, 1)}
    init = {"r0": 0, "b1": CODE[2][0], "b2": CODE[2][1], "b3": CODE[2][2]}
    goal = {"r0": 1}
    actions = [("init", (("r0", 0),), (("r0", 1),), 1)]
    for i in (1, 2, 3):
        bn = "b" + str(i)
        actions.append(("flip_" + str(i) + "_0", (("r0", 1), (bn, 0)), ((bn, 1),), 1))
        actions.append(("flip_" + str(i) + "_1", (("r0", 1), (bn, 1)), ((bn, 0),), 1))
    for j in range(len(u_words)):
        u = u_words[j]
        for h in range(len(u)):
            vname = "v_" + str(j) + "_" + str(h)
            vars_r.append(vname)
            domains[vname] = (0, 1)
            init[vname] = 0
            goal[vname] = 1
            cv = CODE[u[h]]
            pre_list = [("b1", cv[0]), ("b2", cv[1]), ("b3", cv[2]), (vname, 0)]
            if h >= 1:
                prev = "v_" + str(j) + "_" + str(h - 1)
                pre_list = [(prev, 1)] + pre_list
            actions.append(("set_" + str(j) + "_" + str(h), tuple(pre_list), ((vname, 1),), 1))
    bags = [("B0", frozenset(("r0", "b1", "b2", "b3")))]
    t_edges = []
    for j in range(len(u_words)):
        u = u_words[j]
        for h in range(len(u)):
            bname = "B_" + str(j) + "_" + str(h)
            if h == 0:
                bags.append((bname, frozenset(("b1", "b2", "b3", "v_" + str(j) + "_0"))))
                t_edges.append(("B0", bname))
            else:
                vprev = "v_" + str(j) + "_" + str(h - 1)
                vcur = "v_" + str(j) + "_" + str(h)
                bags.append((bname, frozenset(("b1", "b2", "b3", vprev, vcur))))
                t_edges.append(("B_" + str(j) + "_" + str(h - 1), bname))
    return {
        "vars_r": tuple(vars_r),
        "vars_b": tuple(vars_b),
        "domains": domains,
        "init": init,
        "goal": goal,
        "actions": tuple(actions),
        "bags": bags,
        "t_edges": t_edges,
    }


def verify_tree_decomposition(all_vars, cg_edges, bags, t_edges):
    bag_map = dict(bags)
    assert len(bag_map) == len(bags)
    adj = {name: set() for name, _ in bags}
    for u, v in t_edges:
        adj[u].add(v)
        adj[v].add(u)
    # Check tree (connected and |E| == |V| - 1).
    assert len(t_edges) + 1 == len(bags)
    root = bags[0][0]
    visited = {root}
    q = [root]
    head = 0
    while head < len(q):
        cur = q[head]
        head = head + 1
        for nxt in adj[cur]:
            if nxt not in visited:
                visited.add(nxt)
                q.append(nxt)
    assert len(visited) == len(bags)
    # Check every edge covered.
    for u, v in cg_edges:
        covered = False
        for _, bset in bags:
            if u in bset and v in bset:
                covered = True
                break
        assert covered, ("Uncovered edge", u, v)
    # Check every variable induces a non-empty connected subtree.
    for var in all_vars:
        v_bags = {name for name, bset in bags if var in bset}
        assert len(v_bags) >= 1
        start = sorted(v_bags)[0]
        seen = {start}
        qq = [start]
        hh = 0
        while hh < len(qq):
            cur = qq[hh]
            hh = hh + 1
            for nxt in adj[cur]:
                if nxt in v_bags and nxt not in seen:
                    seen.add(nxt)
                    qq.append(nxt)
        assert seen == v_bags, ("Disconnected bag set for", var)
    max_sz = 0
    for _, bset in bags:
        if len(bset) > max_sz:
            max_sz = len(bset)
    return max_sz - 1


def count_effective_domain(task, var):
    """Exact |D^+(var)| per Definition 2 (reachable subsets containing I[var])."""
    dom = task["domains"][var]
    iv = task["init"][var]
    adj = {d: set() for d in dom}
    for _, pre, eff, _ in task["actions"]:
        eff_d = dict(eff)
        if var not in eff_d:
            continue
        dst = eff_d[var]
        pre_d = dict(pre)
        if var in pre_d:
            adj[pre_d[var]].add(dst)
        else:
            for d in dom:
                adj[d].add(dst)
    # Enumerate all nonempty subsets containing iv and verify reachability inside subset.
    subsets = [frozenset((iv,))]
    for d in dom:
        if d == iv:
            continue
        nxt = []
        for s in subsets:
            nxt.append(s)
            nxt.append(s.union((d,)))
        subsets = nxt
    count = 0
    for s in subsets:
        seen = {iv}
        q = [iv]
        head = 0
        while head < len(q):
            cur = q[head]
            head = head + 1
            for nb in adj[cur]:
                if nb in s and nb not in seen:
                    seen.add(nb)
                    q.append(nb)
        if seen == s:
            count = count + 1
    return count


def verify_structure(task, expected_vb, expected_max_indeg, expected_tw_ub, all_binary):
    vr = set(task["vars_r"])
    vb = set(task["vars_b"])
    assert vr.isdisjoint(vb)
    all_vars = tuple(task["vars_r"] + task["vars_b"])
    assert len(vb) == expected_vb
    if all_binary:
        for v in all_vars:
            assert len(task["domains"][v]) == 2
    else:
        for v in task["vars_r"]:
            assert len(task["domains"][v]) == 2
        assert len(task["domains"][task["vars_b"][0]]) == 4

    # Unary, unit-cost, and build causal graph + PR_v + black action signatures.
    cg_edges = set()
    indeg = {v: set() for v in all_vars}
    outdeg = {v: set() for v in all_vars}
    pr_sets = {v: set() for v in all_vars}
    b_sigs = {v: set() for v in vb}
    for _, pre, eff, cost in task["actions"]:
        assert cost == 1
        assert len(eff) == 1
        ev, ed = eff[0]
        pre_map = dict(pre)
        prevail = tuple(sorted((k, val) for k, val in pre if k != ev))
        pr_sets[ev].add(prevail)
        if ev in vb:
            assert ev in pre_map
            b_sigs[ev].add((pre_map[ev], ed, prevail, cost))
        for pv, _ in pre:
            if pv != ev:
                cg_edges.add((pv, ev))
                indeg[ev].add(pv)
                outdeg[pv].add(ev)

    # Check DAG via Kahn topological sort.
    rem_in = {v: set(indeg[v]) for v in all_vars}
    ready = sorted(v for v in all_vars if not rem_in[v])
    topo = []
    while ready:
        cur = ready.pop(0)
        topo.append(cur)
        for nxt in sorted(outdeg[cur]):
            rem_in[nxt].remove(cur)
            if not rem_in[nxt]:
                ready.append(nxt)
    assert len(topo) == len(all_vars), "CG is not a DAG"

    # Check every black node is internal and symmetrically invertible.
    for v in vb:
        assert len(indeg[v]) >= 1 and len(outdeg[v]) >= 1
        for x, y, prevail, cost in b_sigs[v]:
            assert (y, x, prevail, cost) in b_sigs[v]

    # Check in-degree and PR_v == 1.
    max_in = max(len(indeg[v]) for v in all_vars)
    assert max_in == expected_max_indeg
    for v in all_vars:
        assert len(pr_sets[v]) == 1

    # Check tree decomposition width.
    tw = verify_tree_decomposition(all_vars, cg_edges, task["bags"], task["t_edges"])
    assert tw <= expected_tw_ub

    # Check effective domain sizes.
    eff_sizes = {}
    for v in all_vars:
        es = count_effective_domain(task, v)
        eff_sizes[v] = es
        if len(task["domains"][v]) == 2:
            assert es == 2
        else:
            assert es == 8
    return tw, max_in, len(all_vars), len(task["actions"])


def rb_initial_state(task):
    vr = task["vars_r"]
    vb = task["vars_b"]
    init = task["init"]
    sr = tuple(frozenset((init[v],)) for v in vr)
    sb = tuple(init[v] for v in vb)
    return (sr, sb)


def rb_apply(task, state, action, r_idx, b_idx):
    sr, sb = state
    _, pre, eff, _ = action
    for pv, pval in pre:
        if pv in r_idx:
            if pval not in sr[r_idx[pv]]:
                return None
        else:
            if sb[b_idx[pv]] != pval:
                return None
    nsr = list(sr)
    nsb = list(sb)
    for ev, eval_ in eff:
        if ev in r_idx:
            idx = r_idx[ev]
            nsr[idx] = nsr[idx].union((eval_,))
        else:
            nsb[b_idx[ev]] = eval_
    return (tuple(nsr), tuple(nsb))


def rb_is_goal(task, state, r_idx, b_idx):
    sr, sb = state
    for gv, gval in task["goal"].items():
        if gv in r_idx:
            if gval not in sr[r_idx[gv]]:
                return False
        else:
            if sb[b_idx[gv]] != gval:
                return False
    return True


def rb_bfs_opt(task):
    """Exact optimal RB plan cost via BFS on the unmodified unit-cost RB state space."""
    r_idx = {v: i for i, v in enumerate(task["vars_r"])}
    b_idx = {v: i for i, v in enumerate(task["vars_b"])}
    s0 = rb_initial_state(task)
    if rb_is_goal(task, s0, r_idx, b_idx):
        return 0
    seen = {s0}
    queue = [(s0, 0)]
    head = 0
    while head < len(queue):
        cur, dist = queue[head]
        head = head + 1
        for act in task["actions"]:
            nxt = rb_apply(task, cur, act, r_idx, b_idx)
            if nxt is None or nxt in seen:
                continue
            if rb_is_goal(task, nxt, r_idx, b_idx):
                return dist + 1
            seen.add(nxt)
            queue.append((nxt, dist + 1))
    raise AssertionError("Goal unreachable in RB task")


def simulate_forward_pi4(task, u_words, superseq):
    act_map = {a[0]: a for a in task["actions"]}
    r_idx = {v: i for i, v in enumerate(task["vars_r"])}
    b_idx = {v: i for i, v in enumerate(task["vars_b"])}
    state = rb_initial_state(task)
    pos = [0 for _ in u_words]
    seq = ["init"]
    state = rb_apply(task, state, act_map["init"], r_idx, b_idx)
    assert state is not None
    cur = 2
    for sym in superseq:
        assert sym != cur
        an = "move_" + str(cur) + "_" + str(sym)
        seq.append(an)
        state = rb_apply(task, state, act_map[an], r_idx, b_idx)
        assert state is not None
        cur = sym
        for j in range(len(u_words)):
            while pos[j] < len(u_words[j]) and u_words[j][pos[j]] == sym:
                sn = "set_" + str(j) + "_" + str(pos[j])
                seq.append(sn)
                state = rb_apply(task, state, act_map[sn], r_idx, b_idx)
                assert state is not None
                pos[j] = pos[j] + 1
    assert rb_is_goal(task, state, r_idx, b_idx)
    total_l = sum(len(u) for u in u_words)
    assert len(seq) == 1 + total_l + len(superseq)
    assert len(seq) <= 1 + 2 * total_l
    return len(seq)


def simulate_forward_pibin(task, u_words, superseq):
    act_map = {a[0]: a for a in task["actions"]}
    r_idx = {v: i for i, v in enumerate(task["vars_r"])}
    b_idx = {v: i for i, v in enumerate(task["vars_b"])}
    state = rb_initial_state(task)
    pos = [0 for _ in u_words]
    seq = ["init"]
    state = rb_apply(task, state, act_map["init"], r_idx, b_idx)
    assert state is not None
    cur = 2
    for sym in superseq:
        assert sym != cur
        c_old = CODE[cur]
        c_new = CODE[sym]
        flips = 0
        for i in range(3):
            if c_old[i] != c_new[i]:
                fn = "flip_" + str(i + 1) + "_" + str(c_old[i])
                seq.append(fn)
                state = rb_apply(task, state, act_map[fn], r_idx, b_idx)
                assert state is not None
                flips = flips + 1
        assert flips == 2
        cur = sym
        for j in range(len(u_words)):
            while pos[j] < len(u_words[j]) and u_words[j][pos[j]] == sym:
                sn = "set_" + str(j) + "_" + str(pos[j])
                seq.append(sn)
                state = rb_apply(task, state, act_map[sn], r_idx, b_idx)
                assert state is not None
                pos[j] = pos[j] + 1
    assert rb_is_goal(task, state, r_idx, b_idx)
    total_l = sum(len(u) for u in u_words)
    assert len(seq) == 1 + total_l + 2 * len(superseq)
    assert len(seq) <= 1 + 3 * total_l
    return len(seq)


def check_code_distances():
    pairs = 0
    for x in (0, 1, 2, 3):
        for y in (0, 1, 2, 3):
            if x != y:
                assert hamming(CODE[x], CODE[y]) == 2
                pairs = pairs + 1
    assert pairs == 12
    # Check triangle inequality over all triples in {0,1}^3.
    vecs = all_words((0, 1), 3, min_len=3)
    triples = 0
    for a in vecs:
        for b in vecs:
            for c in vecs:
                assert hamming(a, c) <= hamming(a, b) + hamming(b, c)
                triples = triples + 1
    return pairs, triples


def check_rb_tasks():
    # Instances small enough for full unmodified RB state-space BFS.
    bfs_instances = [
        ((0,),),
        ((1,),),
        ((0,), (1,)),
        ((0, 0),),
        ((1, 1),),
        ((0, 1),),
        ((0, 1), (1, 0)),
        ((0, 0), (1, 1)),
    ]
    checked_4 = 0
    checked_bin = 0
    for fam in bfs_instances:
        opt2, wit2 = brute_opt_scs(fam, (0, 1), 5)
        u_words = tuple(morph_f(w) for w in fam)
        fwit = morph_f(wit2)
        total_l = sum(len(u) for u in u_words)

        t4 = build_pi4(u_words)
        tw4, in4, _, _ = verify_structure(t4, 1, 2, 2, all_binary=False)
        assert tw4 == 2 and in4 == 2
        sim4 = simulate_forward_pi4(t4, u_words, fwit)
        opt4_rb = rb_bfs_opt(t4)
        assert opt4_rb == 1 + total_l + 2 * opt2, (fam, opt4_rb, total_l, opt2)
        assert sim4 == opt4_rb
        checked_4 = checked_4 + 1

        tb = build_pibin(u_words)
        twb, inb, _, _ = verify_structure(tb, 3, 4, 4, all_binary=True)
        assert twb <= 4 and inb == 4
        simb = simulate_forward_pibin(tb, u_words, fwit)
        optb_rb = rb_bfs_opt(tb)
        assert optb_rb == 1 + total_l + 4 * opt2, (fam, optb_rb, total_l, opt2)
        assert simb == optb_rb
        checked_bin = checked_bin + 1

    # Larger structural + forward-simulation checks (beyond small BFS).
    larger = [
        ((0, 1, 0), (1, 0, 1)),
        ((0, 0, 1), (1, 0, 0), (0, 1, 1)),
        ((0, 1), (1, 0), (0, 0), (1, 1)),
    ]
    for fam in larger:
        opt2, wit2 = brute_opt_scs(fam, (0, 1), 6)
        u_words = tuple(morph_f(w) for w in fam)
        fwit = morph_f(wit2)
        t4 = build_pi4(u_words)
        verify_structure(t4, 1, 2, 2, all_binary=False)
        assert simulate_forward_pi4(t4, u_words, fwit) == 1 + sum(len(u) for u in u_words) + 2 * opt2
        tb = build_pibin(u_words)
        verify_structure(tb, 3, 4, 4, all_binary=True)
        assert simulate_forward_pibin(tb, u_words, fwit) == 1 + sum(len(u) for u in u_words) + 4 * opt2

    return checked_4, checked_bin, len(larger)


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    nb, np_, nc, nf = check_lemma1_and_lemma2()
    print(
        "LEMMA1_LEMMA2_OK bin_words="
        + str(nb)
        + " proj_checks="
        + str(np_)
        + " comp_checks="
        + str(nc)
        + " families="
        + str(nf)
    )

    pairs, triples = check_code_distances()
    print("EVEN_CODE_OK pairs=" + str(pairs) + " triangle_triples=" + str(triples))

    c4, cb, cl = check_rb_tasks()
    print(
        "RB_EXACT_BFS_OK pi4="
        + str(c4)
        + " pibin="
        + str(cb)
        + " larger_struct_sim="
        + str(cl)
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
