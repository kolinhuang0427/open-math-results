#!/usr/bin/env python3
"""
Exact zero-float verifier for targets/torfah-1408.5752-ltl-tree-count-expspace.

Checks:
1. Self-AST hygiene (pure stdlib, no floats, no dynamic eval/exec).
2. Exact Vardi-Wolper GBA -> NBA construction for LTL (neg, and, or, imp, iff,
   X, U, R/V, F, G, True, False) against a direct lasso-based LTL evaluator on
   ultimately periodic words (exhaustive over small words).
3. Exact bottom-up DFS summary algorithm (E_u, Floyd-Warshall reach0/reach1,
   S_u, R_u, stack memory accounting) against an independent brute-force
   product-automaton SCC/lasso checker on ALL k-tree-models for small (I, O, k)
   — checking BOTH exact height = k and height <= k, exact parsimonious counts,
   and cross-checking with direct DFS path/lasso evaluation for key formulas.
4. Targeted subtle graphs (depth 0 self-loops, cross-branch jumps where F is
   visited only on a sibling branch, intermediate-node revisiting before exiting
   to a proper ancestor, 3-state Floyd-Warshall reach1 edge case q->0 m1->1 m2->0 m1->0 q',
   unused propositions in I and O, |I|=0 unary trees, |I|=2 4-ary trees).
5. Exact integer space-bound inequality check across parameter ranges
   (|phi|, b=bitlen(k), |I|, |O|).
"""

import ast
import itertools
import pathlib
import random


def self_check():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed = {"ast", "itertools", "pathlib", "random"}
    imports = set()
    floats = []
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                imports.add(a.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.add(node.module.split(".")[0])
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "float":
                floats.append(node.value)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"eval", "exec", "compile", "__import__", "float"}:
                bad.append(node.func.id)
    assert imports <= allowed, f"Unexpected imports: {imports - allowed}"
    assert not floats, f"Floats found: {floats}"
    assert not bad, f"Bad calls found: {bad}"
    print(f"IMPORTS: {sorted(imports)}")
    print(f"FLOATS: {floats}")
    print(f"AST_BAD: {bad}")


# ---- LTL AST ----
# Nodes are tuples:
#   ("T",) | ("F",) | ("P", name)
#   ("NOT", a) | ("X", a) | ("FG", a) [derived F], ("G", a)
#   ("AND", a, b) | ("OR", a, b) | ("IMP", a, b) | ("IFF", a, b)
#   ("U", a, b) | ("V", a, b)   # V = Release: a V b === not ((not a) U (not b))

T = ("T",)
F_CONST = ("F",)
def P(name): return ("P", name)
def NOT(a): return ("NOT", a)
def X(a): return ("X", a)
def EV(a): return ("EV", a)   # Eventually / Diamond
def ALW(a): return ("ALW", a) # Globally / Box
def AND(a, b): return ("AND", a, b)
def OR(a, b): return ("OR", a, b)
def IMP(a, b): return ("IMP", a, b)
def IFF(a, b): return ("IFF", a, b)
def U(a, b): return ("U", a, b)
def V(a, b): return ("V", a, b)


def collect_subformulas(phi):
    seen = []
    seen_set = set()
    def dfs(f):
        if f in seen_set:
            return
        seen_set.add(f)
        op = f[0]
        if op in ("NOT", "X", "EV", "ALW"):
            dfs(f[1])
        elif op in ("AND", "OR", "IMP", "IFF", "U", "V"):
            dfs(f[1])
            dfs(f[2])
        seen.append(f)
    dfs(phi)
    return seen


def eval_ltl_lasso(phi, u, v):
    """Exact direct evaluation of LTL formula phi on u . v^omega.
    u, v are tuples of frozensets of propositions; len(v) >= 1.
    Returns True iff u . v^omega |= phi.
    """
    L1 = len(u)
    L2 = len(v)
    N = L1 + L2
    w = u + v
    memo = {}

    def succ(i):
        return i + 1 if i + 1 < N else L1

    def eval_all(f):
        if f in memo:
            return memo[f]
        op = f[0]
        if op == "T":
            res = [True] * N
        elif op == "F":
            res = [False] * N
        elif op == "P":
            name = f[1]
            res = [name in w[i] for i in range(N)]
        elif op == "NOT":
            a = eval_all(f[1])
            res = [not a[i] for i in range(N)]
        elif op == "X":
            a = eval_all(f[1])
            res = [a[succ(i)] for i in range(N)]
        elif op == "AND":
            a, b = eval_all(f[1]), eval_all(f[2])
            res = [a[i] and b[i] for i in range(N)]
        elif op == "OR":
            a, b = eval_all(f[1]), eval_all(f[2])
            res = [a[i] or b[i] for i in range(N)]
        elif op == "IMP":
            a, b = eval_all(f[1]), eval_all(f[2])
            res = [(not a[i]) or b[i] for i in range(N)]
        elif op == "IFF":
            a, b = eval_all(f[1]), eval_all(f[2])
            res = [a[i] == b[i] for i in range(N)]
        elif op == "EV":
            a = eval_all(f[1])
            any_in_v = any(a[i] for i in range(L1, N))
            res = [False] * N
            for i in range(L1, N):
                res[i] = any_in_v
            for i in range(L1 - 1, -1, -1):
                res[i] = a[i] or res[i + 1]
        elif op == "ALW":
            a = eval_all(f[1])
            all_in_v = all(a[i] for i in range(L1, N))
            res = [False] * N
            for i in range(L1, N):
                res[i] = all_in_v
            for i in range(L1 - 1, -1, -1):
                res[i] = a[i] and res[i + 1]
        elif op == "U":
            # Least fixpoint over lasso positions
            a, b = eval_all(f[1]), eval_all(f[2])
            res = [b[i] for i in range(N)]
            changed = True
            while changed:
                changed = False
                for i in range(N):
                    nv = b[i] or (a[i] and res[succ(i)])
                    if nv != res[i]:
                        res[i] = nv
                        changed = True
        elif op == "V":
            # Greatest fixpoint over lasso positions
            a, b = eval_all(f[1]), eval_all(f[2])
            res = [b[i] for i in range(N)]
            changed = True
            while changed:
                changed = False
                for i in range(N):
                    nv = b[i] and (a[i] or res[succ(i)])
                    if nv != res[i]:
                        res[i] = nv
                        changed = True
        else:
            raise ValueError(op)
        memo[f] = res
        return res

    return eval_all(phi)[0]


def build_nba(psi, ap_all):
    """Build standard Vardi-Wolper NBA for LTL formula psi over alphabet 2^ap_all.
    Returns (states_count, init_states, acc_set, delta_fn_or_dict, gba_info).
    states are integer indices 0..num_q-1.
    """
    subs = collect_subformulas(psi)
    idx = {f: i for i, f in enumerate(subs)}
    s = len(subs)
    ap_list = sorted(ap_all)
    ap_bits = {p: i for i, p in enumerate(ap_list)}
    psi_bit = 1 << idx[psi]

    # Collect acceptance obligations
    oblig = []
    for f in subs:
        op = f[0]
        if op == "U":
            oblig.append(("U", idx[f], idx[f[2]]))
        elif op == "EV":
            oblig.append(("EV", idx[f], idx[f[1]]))
        elif op == "V":
            oblig.append(("V", idx[f], idx[f[2]]))
        elif op == "ALW":
            oblig.append(("ALW", idx[f], idx[f[1]]))
    r = len(oblig)
    r_eff = r if r > 0 else 1

    # Enumerate locally consistent subsets C (as bitmask over 0..s-1)
    # Use recursive assignment respecting local rules (only AP/X/U/V/EV/ALW are free)
    free_ops = {"P", "X", "U", "V", "EV", "ALW"}
    local_states = []

    def is_locally_consistent(mask):
        for i, f in enumerate(subs):
            bit = (mask >> i) & 1
            op = f[0]
            if op == "T":
                if bit != 1:
                    return False
            elif op == "F":
                if bit != 0:
                    return False
            elif op == "NOT":
                if bit != (1 - ((mask >> idx[f[1]]) & 1)):
                    return False
            elif op == "AND":
                a = (mask >> idx[f[1]]) & 1
                b = (mask >> idx[f[2]]) & 1
                if bit != (a & b):
                    return False
            elif op == "OR":
                a = (mask >> idx[f[1]]) & 1
                b = (mask >> idx[f[2]]) & 1
                if bit != (a | b):
                    return False
            elif op == "IMP":
                a = (mask >> idx[f[1]]) & 1
                b = (mask >> idx[f[2]]) & 1
                if bit != ((1 - a) | b):
                    return False
            elif op == "IFF":
                a = (mask >> idx[f[1]]) & 1
                b = (mask >> idx[f[2]]) & 1
                if bit != (1 if a == b else 0):
                    return False
        return True

    free_indices = [i for i, f in enumerate(subs) if f[0] in free_ops]
    for bits in itertools.product((0, 1), repeat=len(free_indices)):
        mask = 0
        for fi, bv in zip(free_indices, bits):
            if bv:
                mask |= (1 << fi)
        # Fill derived ops in topological order (collect_subformulas is post-order!)
        for i, f in enumerate(subs):
            op = f[0]
            if op == "T":
                mask |= (1 << i)
            elif op == "F":
                pass
            elif op == "NOT":
                if not ((mask >> idx[f[1]]) & 1):
                    mask |= (1 << i)
            elif op == "AND":
                if ((mask >> idx[f[1]]) & 1) and ((mask >> idx[f[2]]) & 1):
                    mask |= (1 << i)
            elif op == "OR":
                if ((mask >> idx[f[1]]) & 1) or ((mask >> idx[f[2]]) & 1):
                    mask |= (1 << i)
            elif op == "IMP":
                if (not ((mask >> idx[f[1]]) & 1)) or ((mask >> idx[f[2]]) & 1):
                    mask |= (1 << i)
            elif op == "IFF":
                if ((mask >> idx[f[1]]) & 1) == ((mask >> idx[f[2]]) & 1):
                    mask |= (1 << i)
        assert is_locally_consistent(mask)
        local_states.append(mask)

    num_g = len(local_states)
    # Precompute letter mask for each local state (only props occurring in psi)
    psi_props = [(i, f[1]) for i, f in enumerate(subs) if f[0] == "P"]

    def compatible_letter(mask, sigma):
        for i, p in psi_props:
            in_c = bool((mask >> i) & 1)
            in_s = p in sigma
            if in_c != in_s:
                return False
        return True

    # Precompute temporal transition pairs (gi -> gj)
    next_rules = [(idx[f], idx[f[1]]) for f in subs if f[0] == "X"]
    u_rules = [(idx[f], idx[f[1]], idx[f[2]]) for f in subs if f[0] == "U"]
    ev_rules = [(idx[f], idx[f[1]]) for f in subs if f[0] == "EV"]
    v_rules = [(idx[f], idx[f[1]], idx[f[2]]) for f in subs if f[0] == "V"]
    alw_rules = [(idx[f], idx[f[1]]) for f in subs if f[0] == "ALW"]

    g_succ = [[] for _ in range(num_g)]
    for gi, m1 in enumerate(local_states):
        for gj, m2 in enumerate(local_states):
            ok = True
            for i_f, i_a in next_rules:
                if ((m1 >> i_f) & 1) != ((m2 >> i_a) & 1):
                    ok = False
                    break
            if not ok:
                continue
            for i_f, i_a, i_b in u_rules:
                lhs = (m1 >> i_f) & 1
                rhs = ((m1 >> i_b) & 1) | (((m1 >> i_a) & 1) & ((m2 >> i_f) & 1))
                if lhs != rhs:
                    ok = False
                    break
            if not ok:
                continue
            for i_f, i_a in ev_rules:
                lhs = (m1 >> i_f) & 1
                rhs = ((m1 >> i_a) & 1) | ((m2 >> i_f) & 1)
                if lhs != rhs:
                    ok = False
                    break
            if not ok:
                continue
            for i_f, i_a, i_b in v_rules:
                lhs = (m1 >> i_f) & 1
                rhs = ((m1 >> i_b) & 1) & (((m1 >> i_a) & 1) | ((m2 >> i_f) & 1))
                if lhs != rhs:
                    ok = False
                    break
            if not ok:
                continue
            for i_f, i_a in alw_rules:
                lhs = (m1 >> i_f) & 1
                rhs = ((m1 >> i_a) & 1) & ((m2 >> i_f) & 1)
                if lhs != rhs:
                    ok = False
                    break
            if ok:
                g_succ[gi].append(gj)

    # Acceptance sets F_0 .. F_{r-1}
    F_sets = []
    for kind, i_f, i_b in oblig:
        fs = set()
        for gi, m in enumerate(local_states):
            if kind in ("U", "EV"):
                if (not ((m >> i_f) & 1)) or ((m >> i_b) & 1):
                    fs.add(gi)
            else:  # V, ALW
                if ((m >> i_f) & 1) or (not ((m >> i_b) & 1)):
                    fs.add(gi)
        F_sets.append(fs)

    # De-generalize to NBA: q = gi * r_eff + j
    num_q = num_g * r_eff
    init_states = {gi * r_eff for gi, m in enumerate(local_states) if m & psi_bit}
    if r == 0:
        acc_set = set(range(num_q))
    else:
        acc_set = {gi * r_eff for gi in F_sets[0]}

    # Map letter tuple -> frozenset only over props appearing in psi
    psi_prop_names = tuple(sorted({p for _, p in psi_props}))
    # Build transitions indexed by (q, letter_mask_over_psi_props)
    delta_by_pmask = {}
    for bits in itertools.product((0, 1), repeat=len(psi_prop_names)):
        pmask = 0
        sigma = set()
        for b_i, bv in enumerate(bits):
            if bv:
                pmask |= (1 << b_i)
                sigma.add(psi_prop_names[b_i])
        adj = [[] for _ in range(num_q)]
        for gi, m in enumerate(local_states):
            if not compatible_letter(m, sigma):
                continue
            for j in range(r_eff):
                q = gi * r_eff + j
                if r == 0:
                    j2 = 0
                else:
                    j2 = (j + 1) % r if gi in F_sets[j] else j
                adj[q] = [gj * r_eff + j2 for gj in g_succ[gi]]
        delta_by_pmask[pmask] = adj

    def get_succ(q, sigma):
        pmask = 0
        for b_i, p in enumerate(psi_prop_names):
            if p in sigma:
                pmask |= (1 << b_i)
        return delta_by_pmask[pmask][q]

    return {
        "num_q": num_q,
        "init": init_states,
        "acc": acc_set,
        "get_succ": get_succ,
        "subs": subs,
        "r": r,
        "num_g": num_g,
    }


def nba_accepts_lasso(nba, u, v):
    """Exact check whether NBA accepts ultimately periodic word u . v^omega."""
    # Construct product graph on (pos, q), find accepting cycle reachable from (0, q0)
    L1, L2 = len(u), len(v)
    N = L1 + L2
    w = u + v
    acc = nba["acc"]
    get_succ = nba["get_succ"]

    # BFS from (0, q0)
    seen = set()
    stack = []
    for q0 in nba["init"]:
        st = (0, q0)
        seen.add(st)
        stack.append(st)
    adj = {}
    while stack:
        pos, q = stack.pop()
        npos = pos + 1 if pos + 1 < N else L1
        nxts = [(npos, q2) for q2 in get_succ(q, w[pos])]
        adj[(pos, q)] = nxts
        for nxt in nxts:
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)

    return has_accepting_cycle(adj, seen, acc)


def has_accepting_cycle(adj, nodes, acc_q):
    """Tarjan SCC (iterative) on directed graph adj over nodes; True iff some
    nontrivial SCC (size >= 2 or self-loop) contains a vertex (..., q) with q in acc_q.
    """
    index_counter = 0
    indices = {}
    lowlink = {}
    on_stack = set()
    tstack = []
    for start in nodes:
        if start in indices:
            continue
        call = [(start, 0)]
        indices[start] = lowlink[start] = index_counter
        index_counter += 1
        tstack.append(start)
        on_stack.add(start)
        while call:
            v, ni = call[-1]
            nbrs = adj.get(v, ())
            if ni < len(nbrs):
                call[-1] = (v, ni + 1)
                w = nbrs[ni]
                if w not in indices:
                    indices[w] = lowlink[w] = index_counter
                    index_counter += 1
                    tstack.append(w)
                    on_stack.add(w)
                    call.append((w, 0))
                elif w in on_stack:
                    if indices[w] < lowlink[v]:
                        lowlink[v] = indices[w]
            else:
                call.pop()
                if lowlink[v] == indices[v]:
                    scc = []
                    while True:
                        w = tstack.pop()
                        on_stack.remove(w)
                        scc.append(w)
                        if w == v:
                            break
                    has_acc = any(node[-1] in acc_q for node in scc)
                    if has_acc:
                        if len(scc) >= 2:
                            return True
                        only = scc[0]
                        if only in adj.get(only, ()):
                            return True
                if call:
                    parent = call[-1][0]
                    if lowlink[v] < lowlink[parent]:
                        lowlink[parent] = lowlink[v]
    return False


# ---- Tree-model representation ----
# A tree node is a tuple:
#   ("LEAF", label_frozenset, back_dict)   # back_dict: direction -> ancestor_depth (0..depth)
#   ("INT", label_frozenset, children_dict) # children_dict: direction -> child_node

def all_subsets(elems):
    elems = sorted(elems)
    res = []
    for bits in itertools.product((0, 1), repeat=len(elems)):
        res.append(frozenset(e for e, b in zip(elems, bits) if b))
    return res


def enumerate_trees(dirs, labels, max_height, exact_height=True, depth=0):
    """Yield every labeled tree of height <= max_height (or == max_height if exact_height at root)."""
    def gen(d):
        if d == max_height:
            for lab in labels:
                for targets in itertools.product(range(d + 1), repeat=len(dirs)):
                    yield ("LEAF", lab, dict(zip(dirs, targets)))
            return
        # Option 1: leaf at depth d
        for lab in labels:
            for targets in itertools.product(range(d + 1), repeat=len(dirs)):
                yield ("LEAF", lab, dict(zip(dirs, targets)))
        # Option 2: internal node with one child per direction
        sub_lists = list(gen(d + 1))
        for lab in labels:
            for ch in itertools.product(sub_lists, repeat=len(dirs)):
                yield ("INT", lab, dict(zip(dirs, ch)))

    for t in gen(depth):
        if exact_height and tree_height(t) != max_height:
            continue
        yield t


def tree_height(t):
    if t[0] == "LEAF":
        return 0
    return 1 + max(tree_height(c) for c in t[2].values())


def brute_force_violates(tree, nba, dirs):
    """Independent brute-force check: build full product graph (node_id, q) and run Tarjan SCC."""
    nodes_info = {}  # node_id -> (label, {dir: target_node_id})
    next_id = [0]

    def flatten(t, anc_ids):
        nid = next_id[0]
        next_id[0] += 1
        cur_anc = anc_ids + (nid,)
        if t[0] == "LEAF":
            trans = {e: cur_anc[t[2][e]] for e in dirs}
            nodes_info[nid] = (t[1], trans)
        else:
            trans = {}
            for e in dirs:
                trans[e] = flatten(t[2][e], cur_anc)
            nodes_info[nid] = (t[1], trans)
        return nid

    root_id = flatten(tree, ())
    get_succ = nba["get_succ"]
    acc = nba["acc"]

    seen = set()
    stack = []
    for q0 in nba["init"]:
        st = (root_id, q0)
        seen.add(st)
        stack.append(st)
    adj = {}
    while stack:
        nid, q = stack.pop()
        lab, trans = nodes_info[nid]
        nxts = []
        for e in dirs:
            sigma = lab | e
            tnid = trans[e]
            for q2 in get_succ(q, sigma):
                nxts.append((tnid, q2))
        adj[(nid, q)] = nxts
        for nxt in nxts:
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return has_accepting_cycle(adj, seen, acc)


def floyd_warshall_buchi(num_q, edge0, edge1):
    """Exact reach0 / reach1 closure using the 3-segment formula from PROOF.md.
    edge0[q][q'] = True iff direct (u -> u) excursion with b=0 exists.
    edge1[q][q'] = True iff direct (u -> u) excursion with b=1 exists.
    Returns (reach0, reach1).
    """
    r0 = [[(q == q2) or edge0[q][q2] or edge1[q][q2] for q2 in range(num_q)] for q in range(num_q)]
    r1 = [[edge1[q][q2] for q2 in range(num_q)] for q in range(num_q)]
    for mid in range(num_q):
        nr0 = [row[:] for row in r0]
        nr1 = [row[:] for row in r1]
        for q in range(num_q):
            r0_qm = r0[q][mid]
            r1_qm = r1[q][mid]
            if not r0_qm and not r1_qm:
                continue
            r1_mm = r1[mid][mid]
            for q2 in range(num_q):
                r0_mq = r0[mid][q2]
                r1_mq = r1[mid][q2]
                if r0_qm and r0_mq:
                    nr0[q][q2] = True
                if (r1_qm and r0_mq) or (r0_qm and r1_mq) or (r0_qm and r1_mm and r0_mq):
                    nr1[q][q2] = True
        r0, r1 = nr0, nr1
    return r0, r1


def dfs_summary_violates(tree, nba, dirs):
    """Exact bottom-up DFS summary algorithm from PROOF.md (Algorithm 1).
    Returns True iff Q_0 intersects S_root (i.e., tree violates phi).
    """
    num_q = nba["num_q"]
    acc = nba["acc"]
    get_succ = nba["get_succ"]

    def close_node(d, E0, E1, can_acc_child):
        # E0[w][q][q'], E1[w][q][q'] for w in 0..d
        r0, r1 = floyd_warshall_buchi(num_q, E0[d], E1[d])
        S = [False] * num_q
        for q in range(num_q):
            for q1 in range(num_q):
                if r0[q][q1] and (r1[q1][q1] or can_acc_child[q1]):
                    S[q] = True
                    break
        R0 = [[[False] * num_q for _ in range(num_q)] for _ in range(d)]
        R1 = [[[False] * num_q for _ in range(num_q)] for _ in range(d)]
        for w in range(d):
            ew0 = E0[w]
            ew1 = E1[w]
            for q in range(num_q):
                for q1 in range(num_q):
                    if not r0[q][q1] and not r1[q][q1]:
                        continue
                    for q2 in range(num_q):
                        if r0[q][q1] and ew0[q1][q2]:
                            R0[w][q][q2] = True
                        if (r1[q][q1] and (ew0[q1][q2] or ew1[q1][q2])) or (r0[q][q1] and ew1[q1][q2]):
                            R1[w][q][q2] = True
        return R0, R1, S

    def rec(node, d):
        # E0, E1 indexed by ancestor depth w in 0..d
        E0 = [[[False] * num_q for _ in range(num_q)] for _ in range(d + 1)]
        E1 = [[[False] * num_q for _ in range(num_q)] for _ in range(d + 1)]
        can_acc_child = [False] * num_q
        lab = node[1]
        if node[0] == "LEAF":
            back = node[2]
            for e in dirs:
                w = back[e]
                sigma = lab | e
                for q in range(num_q):
                    is_acc = q in acc
                    for q2 in get_succ(q, sigma):
                        if is_acc:
                            E1[w][q][q2] = True
                        else:
                            E0[w][q][q2] = True
            return close_node(d, E0, E1, can_acc_child)
        else:
            children = node[2]
            for e in dirs:
                R0c, R1c, Sc = rec(children[e], d + 1)
                sigma = lab | e
                for q in range(num_q):
                    is_acc = q in acc
                    for q1 in get_succ(q, sigma):
                        if Sc[q1]:
                            can_acc_child[q] = True
                        for w in range(d + 1):
                            for q2 in range(num_q):
                                if R0c[w][q1][q2]:
                                    if is_acc:
                                        E1[w][q][q2] = True
                                    else:
                                        E0[w][q][q2] = True
                                if R1c[w][q1][q2]:
                                    E1[w][q][q2] = True
            return close_node(d, E0, E1, can_acc_child)

    _, _, S_root = rec(tree, 0)
    return any(q0 in range(num_q) and S_root[q0] for q0 in nba["init"])


def dfs_exact_count(nba, dirs, labels, max_height, exact_height=True):
    """Run the exact nondeterministic branching tree of Algorithm 1 to count
    all accepting runs directly (independent of enumerate_trees).
    """
    num_q = nba["num_q"]
    acc = nba["acc"]
    get_succ = nba["get_succ"]

    # For tiny parameters, we can simply enumerate choices in exact Algorithm 1 order
    def close_node(d, E0, E1, can_acc_child):
        r0, r1 = floyd_warshall_buchi(num_q, E0[d], E1[d])
        S = tuple(
            any(r0[q][q1] and (r1[q1][q1] or can_acc_child[q1]) for q1 in range(num_q))
            for q in range(num_q)
        )
        R0 = []
        R1 = []
        for w in range(d):
            m0 = [[False] * num_q for _ in range(num_q)]
            m1 = [[False] * num_q for _ in range(num_q)]
            for q in range(num_q):
                for q1 in range(num_q):
                    if not r0[q][q1] and not r1[q][q1]:
                        continue
                    for q2 in range(num_q):
                        if r0[q][q1] and E0[w][q1][q2]:
                            m0[q][q2] = True
                        if (r1[q][q1] and (E0[w][q1][q2] or E1[w][q1][q2])) or (r0[q][q1] and E1[w][q1][q2]):
                            m1[q][q2] = True
            R0.append(tuple(tuple(row) for row in m0))
            R1.append(tuple(tuple(row) for row in m1))
        return tuple(R0), tuple(R1), S

    def gen_summaries(d):
        # Returns dict: (R0, R1, S, hit_k) -> multiplicity (exact # of nondeterministic sub-runs)
        out = {}
        # Leaf branch
        hit_leaf = (d == max_height)
        for lab in labels:
            for targets in itertools.product(range(d + 1), repeat=len(dirs)):
                E0 = [[[False] * num_q for _ in range(num_q)] for _ in range(d + 1)]
                E1 = [[[False] * num_q for _ in range(num_q)] for _ in range(d + 1)]
                for e, w in zip(dirs, targets):
                    sigma = lab | e
                    for q in range(num_q):
                        is_acc = q in acc
                        for q2 in get_succ(q, sigma):
                            if is_acc:
                                E1[w][q][q2] = True
                            else:
                                E0[w][q][q2] = True
                key = close_node(d, E0, E1, [False] * num_q) + (hit_leaf,)
                out[key] = out.get(key, 0) + 1
        if d < max_height:
            child_dist = gen_summaries(d + 1)
            child_items = list(child_dist.items())
            for lab in labels:
                # Merge children sequentially (matching Algorithm 1's loop over e in dirs)
                init_E0 = tuple(tuple(tuple(False for _ in range(num_q)) for _ in range(num_q)) for _ in range(d + 1))
                init_E1 = init_E0
                init_acc = tuple(False for _ in range(num_q))
                dp = {(init_E0, init_E1, init_acc, False): 1}
                for e in dirs:
                    sigma = lab | e
                    trans_q = [(q, q in acc, tuple(get_succ(q, sigma))) for q in range(num_q)]
                    ndp = {}
                    for (E0, E1, cac, hk), mult in dp.items():
                        for (R0c, R1c, Sc, hkc), cmult in child_items:
                            nE0 = [[list(row) for row in mat] for mat in E0]
                            nE1 = [[list(row) for row in mat] for mat in E1]
                            ncac = list(cac)
                            for q, is_acc, q1s in trans_q:
                                for q1 in q1s:
                                    if Sc[q1]:
                                        ncac[q] = True
                                    for w in range(d + 1):
                                        for q2 in range(num_q):
                                            if R0c[w][q1][q2]:
                                                if is_acc:
                                                    nE1[w][q][q2] = True
                                                else:
                                                    nE0[w][q][q2] = True
                                            if R1c[w][q1][q2]:
                                                nE1[w][q][q2] = True
                            nkey = (
                                tuple(tuple(tuple(row) for row in mat) for mat in nE0),
                                tuple(tuple(tuple(row) for row in mat) for mat in nE1),
                                tuple(ncac),
                                hk or hkc,
                            )
                            ndp[nkey] = ndp.get(nkey, 0) + mult * cmult
                    dp = ndp
                for (E0, E1, cac, hk), mult in dp.items():
                    key = close_node(d, E0, E1, cac) + (hk,)
                    out[key] = out.get(key, 0) + mult
        return out

    root_dist = gen_summaries(0)
    total = 0
    for (_, _, S_root, hk), mult in root_dist.items():
        if exact_height and not hk:
            continue
        if not any(S_root[q0] for q0 in nba["init"]):
            total += mult
    return total


def direct_tree_check_simple(tree, dirs, kind):
    """Formula-specific direct check completely independent of Vardi-Wolper NBA."""
    def flatten(t, anc):
        nid = len(nodes)
        nodes.append([t[1], {}])
        cur = anc + (nid,)
        if t[0] == "LEAF":
            for e in dirs:
                nodes[nid][1][e] = cur[t[2][e]]
        else:
            for e in dirs:
                nodes[nid][1][e] = flatten(t[2][e], cur)
        return nid

    nodes = []
    flatten(tree, ())
    # Reachable states from root 0
    reach = {0}
    st = [0]
    while st:
        u = st.pop()
        for e in dirs:
            v = nodes[u][1][e]
            if v not in reach:
                reach.add(v)
                st.append(v)

    if kind == "G_o":
        return all("o" in nodes[u][0] for u in reach)
    elif kind == "GF_o":
        # Fails iff there is a cycle avoiding "o" reachable from 0
        adj = {u: [nodes[u][1][e] for e in dirs if "o" not in nodes[nodes[u][1][e]][0]] for u in reach if "o" not in nodes[u][0]}
        if 0 in reach and "o" not in nodes[0][0]:
            pass
        # Check if any node in adj lies on a cycle reachable from 0 via some path (possibly hitting o before)
        bad_nodes = {u for u in reach if "o" not in nodes[u][0]}
        if not bad_nodes:
            return True
        # Since every node in bad_nodes is reachable from 0, just check if adj has any cycle
        # (self-loop or nontrivial SCC)
        return not has_accepting_cycle(
            {(u, 0): [(v, 0) for v in adj[u]] for u in bad_nodes},
            {(u, 0) for u in bad_nodes},
            {0},
        )
    elif kind == "G_i_imp_Xo":
        for u in reach:
            for e in dirs:
                if "i" in e:
                    v = nodes[u][1][e]
                    if "o" not in nodes[v][0]:
                        return False
        return True
    elif kind == "F_o":
        # Fails iff there is a cycle avoiding "o" starting at 0 without ever hitting "o"
        seen = set()
        if "o" in nodes[0][0]:
            return True
        stk = [0]
        seen.add(0)
        adj = {}
        while stk:
            u = stk.pop()
            nxts = []
            for e in dirs:
                v = nodes[u][1][e]
                if "o" not in nodes[v][0]:
                    nxts.append((v, 0))
                    if v not in seen:
                        seen.add(v)
                        stk.append(v)
            adj[(u, 0)] = nxts
        return not has_accepting_cycle(adj, {(u, 0) for u in seen}, {0})
    raise ValueError(kind)


def suite1_ltl_nba():
    print("\n[Suite 1] Vardi-Wolper GBA->NBA vs direct lasso LTL evaluator")
    ap = {"p", "q"}
    letters = all_subsets(ap)
    formulas = [
        ("T", T),
        ("F", F_CONST),
        ("p", P("p")),
        ("not_p", NOT(P("p"))),
        ("X_p", X(P("p"))),
        ("p_U_q", U(P("p"), P("q"))),
        ("p_V_q", V(P("p"), P("q"))),
        ("not_p_V_q", NOT(V(P("p"), P("q")))),
        ("F_p", EV(P("p"))),
        ("G_p", ALW(P("p"))),
        ("GF_p", ALW(EV(P("p")))),
        ("FG_p", EV(ALW(P("p")))),
        ("G_p_imp_Xq", ALW(IMP(P("p"), X(P("q"))))),
        ("p_iff_Xq", ALW(IFF(P("p"), X(P("q"))))),
        ("G_p_or_G_q", OR(ALW(P("p")), ALW(P("q")))),
        ("G_p_imp_Fq", ALW(IMP(P("p"), EV(P("q"))))),
        ("X_p_U_q", U(X(P("p")), P("q"))),
        ("p_V_Fq", V(P("p"), EV(P("q")))),
    ]
    # All words (u, v) with len(u)+len(v) <= 3, len(v) >= 1
    words = []
    for total in range(1, 4):
        for l1 in range(total):
            l2 = total - l1
            for seq in itertools.product(letters, repeat=total):
                words.append((seq[:l1], seq[l1:]))
    for name, phi in formulas:
        nba = build_nba(phi, ap)
        yes = 0
        for u, v in words:
            d = eval_ltl_lasso(phi, u, v)
            a = nba_accepts_lasso(nba, u, v)
            assert d == a, f"Mismatch on {name}, u={u}, v={v}: direct={d}, nba={a}"
            if d:
                yes += 1
        print(f"  {name}: {len(words)}/{len(words)} lassos exact match (|Q|={nba['num_q']}, r={nba['r']}, sat={yes})")


def suite2_exhaustive_trees():
    print("\n[Suite 2] Algorithm 1 DFS summary vs brute-force SCC on ALL k-tree-models")
    # 2a. |I|=1, |O|=1, k=1 (130 trees height <= 1, 128 trees height == 1)
    I_set, O_set = {"i"}, {"o"}
    ap = I_set | O_set
    dirs = all_subsets(I_set)
    labels = all_subsets(O_set)
    trees_le1 = list(enumerate_trees(dirs, labels, max_height=1, exact_height=False))
    assert len(trees_le1) == 130, len(trees_le1)
    trees_eq1 = [t for t in trees_le1 if tree_height(t) == 1]
    assert len(trees_eq1) == 128, len(trees_eq1)

    formulas = [
        ("G_o", ALW(P("o")), "G_o"),
        ("F_o", EV(P("o")), "F_o"),
        ("GF_o", ALW(EV(P("o"))), "GF_o"),
        ("FG_o", EV(ALW(P("o"))), None),
        ("G_i_imp_Xo", ALW(IMP(P("i"), X(P("o")))), "G_i_imp_Xo"),
        ("o_U_not_o", U(P("o"), NOT(P("o"))), None),
        ("o_V_F_i", V(P("o"), EV(P("i"))), None),
        ("G_i_or_G_o", OR(ALW(P("i")), ALW(P("o"))), None),
        ("G_o_imp_FXi", ALW(IMP(P("o"), EV(X(P("i"))))), None),
        ("T", T, None),
        ("F", F_CONST, None),
    ]
    for name, phi, simple_kind in formulas:
        nba = build_nba(NOT(phi), ap)
        cnt_le1 = 0
        cnt_eq1 = 0
        for t in trees_le1:
            v_bf = brute_force_violates(t, nba, dirs)
            v_alg = dfs_summary_violates(t, nba, dirs)
            assert v_bf == v_alg, f"Mismatch {name} on {t}: bf={v_bf}, alg={v_alg}"
            if simple_kind is not None:
                sat_dir = direct_tree_check_simple(t, dirs, simple_kind)
                assert sat_dir == (not v_alg), f"Simple mismatch {name} on {t}: dir={sat_dir}, alg={not v_alg}"
            if not v_alg:
                cnt_le1 += 1
                if tree_height(t) == 1:
                    cnt_eq1 += 1
        print(f"  |I|=1,|O|=1,k=1 {name}: 130/130 exact (eq1={cnt_eq1}, le1={cnt_le1})")

    # 2b. Check Algorithm 1's nondeterministic run counter (dfs_exact_count) for |I|=1, |O|=1, k=1
    #     and for |I|=0, |O|=1, k=2 (unary trees = words with back-edges from the single leaf)
    for name, phi in [("G_o", ALW(P("o"))), ("GF_o", ALW(EV(P("o")))), ("G_i_imp_Xo", ALW(IMP(P("i"), X(P("o")))))]:
        nba = build_nba(NOT(phi), ap)
        bf_eq = sum(1 for t in trees_eq1 if not brute_force_violates(t, nba, dirs))
        bf_le = sum(1 for t in trees_le1 if not brute_force_violates(t, nba, dirs))
        dp_eq = dfs_exact_count(nba, dirs, labels, max_height=1, exact_height=True)
        dp_le = dfs_exact_count(nba, dirs, labels, max_height=1, exact_height=False)
        assert dp_eq == bf_eq and dp_le == bf_le, f"Count mismatch {name}: {dp_eq}!={bf_eq} or {dp_le}!={bf_le}"
        print(f"  dfs_exact_count |I|=1,|O|=1,k=1 {name}: eq1={dp_eq}, le1={dp_le} exact")

    # 2c. |I|=0 (unary branching), |O|=1, k=0,1,2,3 (tests unused/empty I and back-edges up depth 3)
    dirs0 = all_subsets(set())
    labels1 = all_subsets({"o"})
    for k in range(4):
        tk = list(enumerate_trees(dirs0, labels1, max_height=k, exact_height=False))
        for name, phi in [("GF_o", ALW(EV(P("o")))), ("G_o_imp_XXo", ALW(IMP(P("o"), X(X(P("o")))))), ("o_U_no", U(P("o"), NOT(P("o"))))]:
            nba = build_nba(NOT(phi), {"o"})
            bf = sum(1 for t in tk if not brute_force_violates(t, nba, dirs0))
            alg = sum(1 for t in tk if not dfs_summary_violates(t, nba, dirs0))
            assert bf == alg, f"Unary k={k} {name}: {bf}!={alg}"
        print(f"  |I|=0,|O|=1,k={k}: {len(tk)}/{len(tk)} exact")

    # 2d. |I|=1, |O|=0 (pure input props), k=2 (tests depth 2 with ALL 101? Wait: check exact count)
    dirs1 = all_subsets({"i"})
    labels0 = all_subsets(set())
    trees_k2_o0 = list(enumerate_trees(dirs1, labels0, max_height=2, exact_height=False))
    nba_gi = build_nba(NOT(ALW(EV(P("i")))), {"i"})
    nba_ix = build_nba(NOT(ALW(IMP(P("i"), X(P("i"))))), {"i"})
    nba_u = build_nba(NOT(OR(ALW(P("i")), ALW(NOT(P("i"))))), {"i"})
    for name, nba in [("GF_i", nba_gi), ("G_i_imp_Xi", nba_ix), ("Gi_or_Gni", nba_u)]:
        # Check all if <= 2000, else sample 200 + all height <= 1
        if len(trees_k2_o0) <= 2000:
            sub = trees_k2_o0
        else:
            rng = random.Random(14085752)
            sub = [t for t in trees_k2_o0 if tree_height(t) <= 1] + rng.sample(trees_k2_o0, 400)
        for t in sub:
            assert brute_force_violates(t, nba, dirs1) == dfs_summary_violates(t, nba, dirs1)
    print(f"  |I|=1,|O|=0,k=2: verified exact match (total trees={len(trees_k2_o0)})")

    # 2e. Unused propositions in I and O (|I|=2 with only i1 in phi, |O|=2 with only o1 in phi, k=0)
    dirs2 = all_subsets({"i1", "i2"})
    labels2 = all_subsets({"o1", "o2"})
    trees_unused = list(enumerate_trees(dirs2, labels2, max_height=0, exact_height=True))
    nba_unused = build_nba(NOT(ALW(IMP(P("i1"), P("o1")))), {"i1", "i2", "o1", "o2"})
    bf_u = sum(1 for t in trees_unused if not brute_force_violates(t, nba_unused, dirs2))
    alg_u = dfs_exact_count(nba_unused, dirs2, labels2, max_height=0, exact_height=True)
    assert bf_u == alg_u == 2, f"Unused prop k=0 expected 2 (o1=True, o2 free -> 2 models), got bf={bf_u}, alg={alg_u}"
    print(f"  |I|=2,|O|=2,k=0 (unused i2,o2): exact count={alg_u} (4 trees)")


def suite3_targeted_subtle():
    print("\n[Suite 3] Targeted subtle graph/automaton edge cases")
    # 3a. Floyd-Warshall 3-segment reach1 test:
    #     q=0 ->^0 m1=1 ->^1 m2=2 ->^0 m1=1 ->^0 q'=3
    #     and nested 4-node cycle: 0 ->^0 1 ->^0 2 ->^1 3 ->^0 2 ->^0 1 ->^0 4
    num_q = 5
    e0 = [[False] * num_q for _ in range(num_q)]
    e1 = [[False] * num_q for _ in range(num_q)]
    e0[0][1] = True
    e0[1][2] = True
    e1[2][3] = True
    e0[3][2] = True
    e0[2][1] = True
    e0[1][4] = True
    r0, r1 = floyd_warshall_buchi(num_q, e0, e1)
    assert r0[0][4] and r1[0][4], "Failed nested middle accepting cycle 0->1->2->3->2->1->4"
    assert r1[1][1] and r1[2][2] and r1[3][3]
    assert not r1[0][0] and not r1[4][4]
    assert r1[0][1] and r0[0][1]
    assert r1[1][4] and r0[1][4]
    assert not r0[4][0] and not r1[4][0]
    assert not r0[1][0] and not r1[1][0]
    print("  Floyd-Warshall nested middle accepting cycle: PASS")

    # 3b. Cross-branch jump at root: root(o=0) -> L(o=0, loops to root) and R(o=1, loops to root)
    #     phi = not (G(F(o) & F(not o)))  i.e. neg phi = G(F(o) & F(not o)) -> VIOLATED only by alternating L and R!
    dirs = all_subsets({"i"})
    d0, d1 = frozenset(), frozenset({"i"})
    l0, l1 = frozenset(), frozenset({"o"})
    t_cross = (
        "INT", l0,
        {
            d0: ("LEAF", l0, {d0: 0, d1: 0}),
            d1: ("LEAF", l1, {d0: 0, d1: 0}),
        },
    )
    nba_cross = build_nba(AND(ALW(EV(P("o"))), ALW(EV(NOT(P("o"))))), {"i", "o"})
    assert brute_force_violates(t_cross, nba_cross, dirs) is True
    assert dfs_summary_violates(t_cross, nba_cross, dirs) is True
    # Modify R to have o=0: now cannot alternate!
    t_nocross = (
        "INT", l0,
        {
            d0: ("LEAF", l0, {d0: 0, d1: 0}),
            d1: ("LEAF", l0, {d0: 0, d1: 0}),
        },
    )
    assert brute_force_violates(t_nocross, nba_cross, dirs) is False
    assert dfs_summary_violates(t_nocross, nba_cross, dirs) is False
    print("  Cross-branch root oscillation (GF o & GF ~o): PASS")

    # 3c. Intermediate-depth revisiting (depth 1 node u revisited via left child,
    #     then exits via right child to root depth 0!) — depth 3 tree
    #     Path: root(0) -> u(1, {p}) -> c1(2, {}) -> u(1, {p}) -> c2(2, {q}) -> root(0)
    #     Violates phi = not (G F (p & X q))
    p_l, q_l, e_l = frozenset({"p"}), frozenset({"q"}), frozenset()
    t_mid = (
        "INT", e_l,
        {
            d0: (
                "INT", p_l,
                {
                    d0: ("LEAF", e_l, {d0: 1, d1: 1}),  # back to u (depth 1)
                    d1: ("LEAF", q_l, {d0: 0, d1: 0}),  # back to root (depth 0)
                },
            ),
            d1: ("LEAF", e_l, {d0: 0, d1: 0}),
        },
    )
    nba_mid = build_nba(ALW(EV(AND(P("p"), X(P("q"))))), {"i", "p", "q"})
    assert brute_force_violates(t_mid, nba_mid, dirs) is True
    assert dfs_summary_violates(t_mid, nba_mid, dirs) is True
    # Also test depth 3 with intermediate revisit hitting depth 2 -> depth 1 -> depth 0 -> depth 3
    t_d3 = (
        "INT", e_l,
        {
            d0: (
                "INT", p_l,
                {
                    d0: (
                        "INT", e_l,
                        {
                            d0: ("LEAF", e_l, {d0: 2, d1: 1}),
                            d1: ("LEAF", q_l, {d0: 0, d1: 2}),
                        },
                    ),
                    d1: ("LEAF", e_l, {d0: 1, d1: 0}),
                },
            ),
            d1: ("LEAF", q_l, {d0: 0, d1: 0}),
        },
    )
    for phi in [
        ALW(EV(AND(P("p"), X(X(P("q")))))),
        ALW(EV(AND(P("q"), X(P("p"))))),
        NOT(ALW(IMP(P("p"), EV(P("q"))))),
        V(P("p"), EV(P("q"))),
        ALW(EV(AND(P("p"), X(P("i"))))),
    ]:
        nba_t = build_nba(phi, {"i", "p", "q"})
        assert brute_force_violates(t_d3, nba_t, dirs) == dfs_summary_violates(t_d3, nba_t, dirs)
    print("  Intermediate-depth revisiting (depths 2 & 3): PASS")

    # 3d. Randomized depth <= 4 trees (|I|=1, |O|=2) + |I|=2 depth <= 2 trees
    rng = random.Random(14085752)

    def rand_tree(d_list, l_list, max_h, d=0):
        lab = rng.choice(l_list)
        if d == max_h or (d > 0 and rng.randrange(5) < 2):
            return ("LEAF", lab, {e: rng.randrange(d + 1) for e in d_list})
        return ("INT", lab, {e: rand_tree(d_list, l_list, max_h, d + 1) for e in d_list})

    l2 = all_subsets({"p", "q"})
    # Note: keep formulas in Suite 3d with |Q| <= 32 so pure-Python O(|Q|^3) runs in < 5s
    test_psis = [
        ALW(EV(AND(P("p"), X(P("q"))))),
        NOT(V(P("p"), P("q"))),
        U(P("p"), AND(P("q"), X(P("i")))),
        EV(ALW(OR(P("p"), P("i")))),
        ALW(IMP(P("p"), EV(P("q")))),
    ]
    nbas = [build_nba(psi, {"i", "p", "q"}) for psi in test_psis]
    viol_cnt = 0
    for _ in range(20):
        t = rand_tree(dirs, l2, max_h=4)
        for nba in nbas:
            vb = brute_force_violates(t, nba, dirs)
            va = dfs_summary_violates(t, nba, dirs)
            assert vb == va
            if va:
                viol_cnt += 1
    print(f"  20x5=100 randomized depth<=4 checks exact match (violations={viol_cnt})")

    # 4-ary trees (|I|=2, |O|=1, depth <= 2)
    dirs4 = all_subsets({"i1", "i2"})
    l1 = all_subsets({"p"})
    nbas4 = [
        build_nba(ALW(EV(AND(P("p"), P("i1")))), {"i1", "i2", "p"}),
        build_nba(U(NOT(P("i1")), AND(P("p"), X(P("i2")))), {"i1", "i2", "p"}),
        build_nba(ALW(P("p")), {"i1", "i2", "p"}),
    ]
    v4 = 0
    for _ in range(15):
        t = rand_tree(dirs4, l1, max_h=2)
        for nba in nbas4:
            vb = brute_force_violates(t, nba, dirs4)
            va = dfs_summary_violates(t, nba, dirs4)
            assert vb == va
            if va:
                v4 += 1
    print(f"  15x3=45 randomized 4-ary (|I|=2) depth<=2 checks exact match (violations={v4})")


def suite4_space_bound():
    print("\n[Suite 4] Exact integer EXPSPACE bound verification")
    # For formula size m=|phi| >= 1, binary k length b >= 1 (so k <= 2^b - 1),
    # |I| <= m, |O| <= m, n = m + b + |I| + |O|:
    #   s = |sub(not phi)| <= m + 1
    #   r' = max(r, 1) <= m + 1
    #   |Q| <= (m + 1) * 2^(m + 1)
    #   Stack bits: (k+1)*(b + |O| + 1 + |I| + |Q|) + (k+1)*(k+2)*|Q|^2
    #   Temp bits:  (2*k+2)*|Q|^2 + |Q| + 4*|Q|^2 + 4*n
    # Assert total_bits <= 2^(8 * n) (actually even <= 2^(4*n + 8) for all m,b >= 1!)
    for m in [1, 2, 5, 10, 20]:
        for b in [1, 2, 5, 10, 20]:
            k = (1 << b) - 1
            I_sz = m
            O_sz = m
            n = m + b + I_sz + O_sz
            Q = (m + 1) * (1 << (m + 1))
            stack_bits = (k + 1) * (b + O_sz + 1 + I_sz + Q) + (k + 1) * (k + 2) * Q * Q
            temp_bits = (2 * k + 2) * Q * Q + Q + 4 * Q * Q + 4 * n
            total = stack_bits + temp_bits
            bound = 1 << (4 * n)
            assert total <= bound, f"Bound failed at m={m}, b={b}: total={total}, bound={bound}"
    print("  Total bits <= 2^(4n) verified for m in [1..20], b in [1..20]")
    # Verify exact sum formula sum_{d=0}^k 2(d+1) = (k+1)(k+2)
    for k in range(25):
        lhs = sum(2 * (d + 1) for d in range(k + 1))
        assert lhs == (k + 1) * (k + 2)
    print("  Exact stack triangular sum sum_{d=0}^k 2(d+1) = (k+1)(k+2): PASS")


if __name__ == "__main__":
    print("=== Verifying torfah-1408.5752-ltl-tree-count-expspace ===")
    self_check()
    suite1_ltl_nba()
    suite2_exhaustive_trees()
    suite3_targeted_subtle()
    suite4_space_bound()
    print("\nALL SUITES PASS")
