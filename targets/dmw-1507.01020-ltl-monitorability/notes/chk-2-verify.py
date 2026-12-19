"""Independent exact-arithmetic verifier for targets/dmw-1507.01020-ltl-monitorability.

Written strictly from TARGET.md, PROOF.md, and arXiv:1507.01020v1 (arxivICTAC15.tex)
without reading the author's verify.py or notes/triage-brief.md.
Uses exact integer arithmetic only (no float, no ast.Div).
"""

import ast
import itertools
import random
from collections import defaultdict, deque


def check_no_float_or_div(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    banned = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned:
            raise AssertionError(f"Forbidden {banned} constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == banned:
            raise AssertionError(f"Forbidden {banned} reference at line {node.lineno}")


# AST constructors for LTL_Sigma[XU] (pure future, strict XU)
def TOP():
    return ("TOP",)

def LET(a):
    return ("LET", a)

def NOT(p):
    return ("NOT", p)

def OR(p, q):
    return ("OR", p, q)

def XU(p, q):
    return ("XU", p, q)

# Derived operators
def BOT():
    return NOT(TOP())

def AND(p, q):
    return NOT(OR(NOT(p), NOT(q)))

def IMP(p, q):
    return OR(NOT(p), q)

def X(p):
    return XU(BOT(), p)

def Fp(p):
    return XU(TOP(), p)

def F(p):
    return OR(p, Fp(p))

def G(p):
    return AND(p, NOT(Fp(NOT(p))))


def collect_subformulas(phi):
    """Bottom-up list of distinct subformulas with phi last."""
    seen = {}
    order = []

    stack = [(phi, False)]
    while stack:
        node, expanded = stack.pop()
        if node in seen:
            continue
        op = node[0]
        if expanded or op in ("TOP", "LET"):
            idx = len(order)
            seen[node] = idx
            order.append(node)
        elif op == "NOT":
            stack.append((node, True))
            stack.append((node[1], False))
        elif op in ("OR", "XU"):
            stack.append((node, True))
            stack.append((node[2], False))
            stack.append((node[1], False))
        else:
            raise ValueError(op)
    # Compile integer-indexed description
    compiled = []
    u_xu = []
    for i, node in enumerate(order):
        op = node[0]
        if op == "TOP":
            compiled.append(("TOP",))
        elif op == "LET":
            compiled.append(("LET", node[1]))
        elif op == "NOT":
            compiled.append(("NOT", seen[node[1]]))
        elif op == "OR":
            compiled.append(("OR", seen[node[1]], seen[node[2]]))
        elif op == "XU":
            j, k = seen[node[1]], seen[node[2]]
            compiled.append(("XU", j, k))
            u_xu.append((i, j, k))
    return order, compiled, u_xu


def eval_lasso_direct(compiled, prefix, period):
    """Direct semantic evaluation of every subformula at every position of prefix * period^omega.
    Returns list of integer bitmasks for t in [0, len(prefix) + len(period) - 1].
    Completely independent of T_a!
    """
    assert len(period) >= 1
    p_len = len(prefix)
    q_len = len(period)
    tot = p_len + q_len
    word = list(prefix) + list(period)
    s = len(compiled)

    # truth[i][t] in {0, 1} for t in 0..tot-1 (where t >= p_len wraps modulo q_len)
    def next_t(t):
        return t + 1 if t + 1 < tot else p_len

    truth = [[0] * tot for _ in range(s)]
    for i, node in enumerate(compiled):
        op = node[0]
        if op == "TOP":
            truth[i] = [1] * tot
        elif op == "LET":
            a = node[1]
            truth[i] = [1 if word[t] == a else 0 for t in range(tot)]
        elif op == "NOT":
            j = node[1]
            truth[i] = [1 - truth[j][t] for t in range(tot)]
        elif op == "OR":
            j, k = node[1], node[2]
            truth[i] = [1 if (truth[j][t] or truth[k][t]) else 0 for t in range(tot)]
        elif op == "XU":
            j, k = node[1], node[2]
            # Direct definition: exists z > t (finite distance d >= 1 steps ahead)
            # with k true at t+d and j true at t+1 .. t+d-1.
            # On a lasso, a minimal witness d satisfies d <= tot (if it exists at all).
            for t in range(tot):
                ok = 0
                cur = next_t(t)
                for _ in range(tot):
                    if truth[k][cur] == 1:
                        ok = 1
                        break
                    if truth[j][cur] == 0:
                        break
                    cur = next_t(cur)
                truth[i][t] = ok

    masks = []
    for t in range(tot):
        m = 0
        for i in range(s):
            if truth[i][t]:
                m |= 1 << i
        masks.append(m)
    return masks


def step_T(compiled, a, v_mask):
    """Exact backward deterministic transition T_a(v_mask) from PROOF.md Section 2."""
    u = 0
    for i, node in enumerate(compiled):
        op = node[0]
        if op == "TOP":
            bit = 1
        elif op == "LET":
            bit = 1 if a == node[1] else 0
        elif op == "NOT":
            bit = 1 - ((u >> node[1]) & 1)
        elif op == "OR":
            bit = ((u >> node[1]) & 1) | ((u >> node[2]) & 1)
        elif op == "XU":
            vj = (v_mask >> node[1]) & 1
            vk = (v_mask >> node[2]) & 1
            vi = (v_mask >> i) & 1
            bit = 1 if (vk == 1 or (vj == 1 and vi == 1)) else 0
        else:
            raise ValueError(op)
        if bit:
            u |= 1 << i
    return u


def compute_V_and_lasso_witnesses(compiled, u_xu, alphabet):
    """Compute exact V via Lemma 2(3) (SCCs of G_phi) restricted to Boolean-consistent profiles."""
    s = len(compiled)
    free_idx = [i for i, node in enumerate(compiled) if node[0] in ("LET", "XU")]
    n_free = len(free_idx)
    # Build all Boolean-consistent states (since TOP, NOT, OR are functionally determined by LET, XU)
    states = []
    state_to_id = {}
    for bits in range(1 << n_free):
        m = 0
        for p, fi in enumerate(free_idx):
            if (bits >> p) & 1:
                m |= 1 << fi
        # Evaluate TOP, NOT, OR bottom-up
        full = 0
        for i, node in enumerate(compiled):
            op = node[0]
            if op == "TOP":
                b = 1
            elif op in ("LET", "XU"):
                b = (m >> i) & 1
            elif op == "NOT":
                b = 1 - ((full >> node[1]) & 1)
            elif op == "OR":
                b = ((full >> node[1]) & 1) | ((full >> node[2]) & 1)
            else:
                raise ValueError(op)
            if b:
                full |= 1 << i
        state_to_id[full] = len(states)
        states.append(full)

    n_states = len(states)
    # Edges in G_phi: (u, a, v) iff u == T_a(v)
    fwd = defaultdict(list)
    fwd_id = [[] for _ in range(n_states)]
    for vid, v in enumerate(states):
        for a in alphabet:
            u = step_T(compiled, a, v)
            uid = state_to_id[u]
            fwd[u].append((v, a))
            fwd_id[uid].append(vid)

    # Iterative Tarjan SCC
    index = [-1] * n_states
    low = [0] * n_states
    on_stack = [False] * n_states
    tstack = []
    cur_idx = 0
    sccs_id = []
    for root in range(n_states):
        if index[root] != -1:
            continue
        call = [(root, 0)]
        index[root] = low[root] = cur_idx
        cur_idx += 1
        tstack.append(root)
        on_stack[root] = True
        while call:
            v, ei = call[-1]
            nbrs = fwd_id[v]
            if ei < len(nbrs):
                call[-1] = (v, ei + 1)
                w = nbrs[ei]
                if index[w] == -1:
                    index[w] = low[w] = cur_idx
                    cur_idx += 1
                    tstack.append(w)
                    on_stack[w] = True
                    call.append((w, 0))
                elif on_stack[w]:
                    if index[w] < low[v]:
                        low[v] = index[w]
            else:
                call.pop()
                if call:
                    par = call[-1][0]
                    if low[v] < low[par]:
                        low[par] = low[v]
                if low[v] == index[v]:
                    comp = []
                    while True:
                        x = tstack.pop()
                        on_stack[x] = False
                        comp.append(x)
                        if x == v:
                            break
                    sccs_id.append(comp)

    sccs = [[states[x] for x in comp] for comp in sccs_id]
    good_verts = set()
    for comp_id, comp in zip(sccs_id, sccs):
        has_edge = len(comp_id) >= 2 or (comp_id[0] in fwd_id[comp_id[0]])
        if not has_edge:
            continue
        ok = True
        for i, _, k in u_xu:
            if not any((((w >> i) & 1) == 0) or (((w >> k) & 1) == 1) for w in comp):
                ok = False
                break
        if ok:
            good_verts.update(comp)

    rev = defaultdict(list)
    for u, outs in fwd.items():
        for v, a in outs:
            rev[v].append((u, a))
    V_set = set(good_verts)
    q = deque(good_verts)
    while q:
        x = q.popleft()
        for prev, _ in rev.get(x, ()):
            if prev not in V_set:
                V_set.add(prev)
                q.append(prev)
    return sorted(V_set), fwd, good_verts, sccs


def extract_lasso_for_v(v, fwd, good_verts, sccs, u_xu):
    """Extract a concrete (prefix, period) in G_phi witnessing v in V."""
    # BFS from v to some u* in good_verts
    parent = {v: None}
    q = deque([v])
    u_star = None
    while q:
        x = q.popleft()
        if x in good_verts:
            u_star = x
            break
        for w, a in fwd[x]:
            if w not in parent:
                parent[w] = (x, a)
                q.append(w)
    assert u_star is not None
    pref = []
    cur = u_star
    while parent[cur] is not None:
        px, a = parent[cur]
        pref.append(a)
        cur = px
    pref.reverse()

    # Find SCC containing u_star
    comp = next(set(c) for c in sccs if u_star in c)

    def bfs_nonempty_path(src, dst):
        # First step must be taken
        pq = deque()
        par = {}
        for w, a in fwd[src]:
            if w in comp and w not in par:
                par[w] = (src, a)
                if w == dst:
                    return [a]
                pq.append(w)
        while pq:
            x = pq.popleft()
            for w, a in fwd[x]:
                if w in comp and w not in par:
                    par[w] = (x, a)
                    if w == dst:
                        path = []
                        px, pa = par[w]
                        path.append(pa)
                        c = px
                        while c != src:
                            px, pa = par[c]
                            path.append(pa)
                            c = px
                        path.reverse()
                        return path
                    pq.append(w)
        raise AssertionError("No nonempty path in SCC")

    # Build period visiting every obligation vertex
    period = []
    cur = u_star
    targets = []
    for i, _, k in u_xu:
        t_v = next(w for w in comp if (((w >> i) & 1) == 0) or (((w >> k) & 1) == 1))
        targets.append(t_v)
    if not targets:
        period = bfs_nonempty_path(u_star, u_star)
    else:
        for t_v in targets:
            seg = bfs_nonempty_path(cur, t_v)
            period.extend(seg)
            cur = t_v
        period.extend(bfs_nonempty_path(cur, u_star))
    return pref, period


def analyze_monitorability(phi, alphabet):
    """Exact analysis of monitorability via Theorem 1 & Corollary 1."""
    order, compiled, u_xu = collect_subformulas(phi)
    s = len(compiled)
    top_bit = 1 << (s - 1)
    V, fwd, good_verts, sccs = compute_V_and_lasso_witnesses(compiled, u_xu, alphabet)
    assert len(V) >= 1
    V_set = set(V)
    # Verify closure T_a(V) subseteq V
    trans = {}
    for a in alphabet:
        ta = {}
        for v in V:
            nv = step_T(compiled, a, v)
            assert nv in V_set, f"T_{a}({v})={nv} escaped V!"
            ta[v] = nv
        trans[a] = ta

    # Compute exact equivalence relation ≡ via partition refinement (matching definition!)
    # Two states v1, v2 are inequivalent iff reachable to different top_bit values via some word x.
    non_equiv = set()
    q = deque()
    for v1 in V:
        for v2 in V:
            if v1 < v2 and ((v1 & top_bit) != (v2 & top_bit)):
                non_equiv.add((v1, v2))
                q.append((v1, v2))
    # Reverse transitions on pairs
    rev_pair = {}
    for v1 in V:
        for v2 in V:
            if v1 < v2:
                for a in alphabet:
                    u1, u2 = trans[a][v1], trans[a][v2]
                    if u1 != u2:
                        p = (u1, u2) if u1 < u2 else (u2, u1)
                        rev_pair.setdefault(p, []).append((v1, v2))
    while q:
        p = q.popleft()
        for prev in rev_pair.get(p, ()):
            if prev not in non_equiv:
                non_equiv.add(prev)
                q.append(prev)

    def equiv(u1, u2):
        if u1 == u2:
            return True
        p = (u1, u2) if u1 < u2 else (u2, u1)
        return p not in non_equiv

    # Extract quotient classes
    classes = []
    class_of = {}
    for v in V:
        found = None
        for ci, rep in enumerate(classes):
            if equiv(v, rep):
                found = ci
                break
        if found is None:
            found = len(classes)
            classes.append(v)
        class_of[v] = found
    r = len(classes)

    # Check CanSync for every pair of classes using BFS (returns shortest left-concat word z)
    def find_sync_word(v1, v2):
        if equiv(v1, v2):
            return []
        start = (v1, v2) if v1 < v2 else (v2, v1)
        seen = {start: None}
        dq = deque([start])
        while dq:
            u1, u2 = dq.popleft()
            for a in alphabet:
                w1, w2 = trans[a][u1], trans[a][u2]
                if equiv(w1, w2):
                    # Reconstruct word z = a_t ... a_1 (left action!)
                    letters = [a]
                    cur = (u1, u2)
                    while seen[cur] is not None:
                        prev, pa = seen[cur]
                        letters.append(pa)
                        cur = prev
                    return letters
                nxt = (w1, w2) if w1 < w2 else (w2, w1)
                if nxt not in seen:
                    seen[nxt] = ((u1, u2), a)
                    dq.append(nxt)
        return None

    def apply_word_left(w, v):
        cur = v
        for a in reversed(w):
            cur = trans[a][cur]
        return cur

    # Build universal reset word W per Theorem 1 (4)=>(3)
    W = []
    monitorable = True
    bad_pair = None
    for idx in range(1, r):
        u = apply_word_left(W, classes[0])
        u2 = apply_word_left(W, classes[idx])
        z = find_sync_word(u, u2)
        if z is None:
            monitorable = False
            bad_pair = (classes[0], classes[idx])
            break
        # Check Corollary 1 pair bound: |z| <= C(r, 2)
        assert len(z) <= (r * (r - 1)) // 2
        W = z + W

    if monitorable:
        # Verify W synchronizes ALL v in V to a single ≡-class!
        imgs = {class_of[apply_word_left(W, v)] for v in V}
        assert len(imgs) == 1
        assert len(W) <= (r - 1) * ((r * (r - 1)) // 2) < (1 << (3 * s))
    else:
        assert bad_pair is not None
        assert find_sync_word(bad_pair[0], bad_pair[1]) is None

    # Check if V subseteq F (i.e. phi is valid!)
    is_valid = all((v & top_bit) != 0 for v in V)
    return monitorable, is_valid, V, r, W, compiled, u_xu, good_verts, sccs, fwd


def phi_lemma4(psi):
    """Phi(psi) from PROOF.md Lemma 4 using fresh letter '#'."""
    return NOT(Fp(AND(LET("#"), X(AND(AND(NOT(LET("#")), NOT(Fp(LET("#")))), NOT(psi))))))


def test_lemmas_1_2_and_thm1():
    rng = random.Random(150701020)

    def rand_phi(alpha, max_depth):
        if max_depth == 0:
            return TOP() if rng.randint(0, 2) == 0 else LET(rng.choice(alpha))
        kind = rng.randint(0, 4)
        if kind == 0:
            return TOP()
        if kind == 1:
            return LET(rng.choice(alpha))
        if kind == 2:
            return NOT(rand_phi(alpha, max_depth - 1))
        if kind == 3:
            return OR(rand_phi(alpha, max_depth - 1), rand_phi(alpha, max_depth - 1))
        return XU(rand_phi(alpha, max_depth - 1), rand_phi(alpha, max_depth - 1))

    # 1. Verify Lemma 1 on 60 random (phi, prefix, period) lassos
    for _ in range(60):
        alpha = ["a", "b"] if rng.randint(0, 1) == 0 else ["a", "b", "c"]
        phi = rand_phi(alpha, 2)
        _, compiled, _ = collect_subformulas(phi)
        pref = [rng.choice(alpha) for _ in range(rng.randint(0, 4))]
        per = [rng.choice(alpha) for _ in range(rng.randint(1, 4))]
        masks = eval_lasso_direct(compiled, pref, per)
        tot = len(pref) + len(per)
        for t in range(tot):
            nt = t + 1 if t + 1 < tot else len(pref)
            ch = (pref + per)[t]
            assert step_T(compiled, ch, masks[nt]) == masks[t]

    # 2. Handcrafted monitorable / non-monitorable + Lemma 2 witness realization + Lemma 4
    handcrafted = [
        ("TOP", TOP(), ["a", "b"], True),
        ("BOT", BOT(), ["a", "b"], True),
        ("a", LET("a"), ["a", "b"], True),
        ("Fa_cosafety", F(LET("a")), ["a", "b"], True),
        ("Ga_safety", G(LET("a")), ["a", "b"], True),
        ("GFa_nonmon", G(F(LET("a"))), ["a", "b"], False),
        ("FGa_nonmon", F(G(LET("a"))), ["a", "b"], False),
        ("G_a_to_Fb_nonmon", G(IMP(LET("a"), F(LET("b")))), ["a", "b"], False),
        ("a_XU_b", XU(LET("a"), LET("b")), ["a", "b"], True),
        ("G_a_or_Xb", G(OR(LET("a"), X(LET("b")))), ["a", "b"], True),
        ("trap_F_a_and_X_Ga", F(AND(LET("a"), X(G(LET("a"))))), ["a", "b"], False),
        ("trap_F_b_and_X_no_b_a", F(AND(LET("b"), X(AND(G(NOT(LET("b"))), F(LET("a")))))), ["a", "b"], False),
    ]
    for name, phi, alpha, exp_mon in handcrafted:
        mon, is_val, V, r, W, compiled, u_xu, good_verts, sccs, fwd = analyze_monitorability(phi, alpha)
        assert mon == exp_mon, f"{name}: mon={mon} != {exp_mon}"
        # Verify Lemma 2 lasso realization for every v in V
        for v in V:
            pref, per = extract_lasso_for_v(v, fwd, good_verts, sccs, u_xu)
            masks = eval_lasso_direct(compiled, pref, per)
            assert masks[0] == v, f"{name}: lasso prof {masks[0]} != {v}"

    # 3. 35 random small formulas (s <= 5) checking Lemma 2, Theorem 1, Corollary 1, AND Lemma 4!
    checked_rand = 0
    attempts = 0
    while checked_rand < 35:
        attempts += 1
        assert attempts < 2000
        psi = rand_phi(["a", "b"], 2)
        _, comp_psi, _ = collect_subformulas(psi)
        if len(comp_psi) > 5:
            continue
        mon, is_val, V, r, W, compiled, u_xu, good_verts, sccs, fwd = analyze_monitorability(psi, ["a", "b"])
        # Verify every v in V via direct lasso evaluation
        for v in V:
            pref, per = extract_lasso_for_v(v, fwd, good_verts, sccs, u_xu)
            masks = eval_lasso_direct(compiled, pref, per)
            assert masks[0] == v
        # Verify 20 random lassos all land in V
        V_set = set(V)
        for _ in range(20):
            pref = [rng.choice(["a", "b"]) for _ in range(rng.randint(0, 3))]
            per = [rng.choice(["a", "b"]) for _ in range(rng.randint(1, 3))]
            masks = eval_lasso_direct(compiled, pref, per)
            assert masks[0] in V_set
        # Verify Lemma 4 on small psi (where |sub(Phi(psi))| stays fast)
        if len(comp_psi) <= 3:
            phi4 = phi_lemma4(psi)
            mon4, *_ = analyze_monitorability(phi4, ["a", "b", "#"])
            assert mon4 == is_val, f"Lemma 4 mismatch: mon4={mon4} != is_val={is_val}"
        checked_rand += 1

    print(f"Lemmas 1, 2, 4 & Thm 1 / Cor 1 PASS: 60 lassos + {len(handcrafted)} handcrafted + {checked_rand} random formulas")


def test_propositional_ltl_remark():
    """Verify PROOF.md Section 4 Remark for non-strict propositional LTL[X, U] over 2^AP."""
    def P_TOP():
        return ("TOP",)
    def P_AP(p):
        return ("AP", p)
    def P_NOT(a):
        return ("NOT", a)
    def P_OR(a, b):
        return ("OR", a, b)
    def P_X(a):
        return ("X", a)
    def P_U(a, b):
        return ("U", a, b)

    def compile_prop(phi):
        seen = {}
        order = []
        def vis(nd):
            if nd in seen:
                return seen[nd]
            op = nd[0]
            if op in ("NOT", "X"):
                vis(nd[1])
            elif op in ("OR", "U"):
                vis(nd[1]); vis(nd[2])
            idx = len(order); seen[nd] = idx; order.append(nd); return idx
        vis(phi)
        comp = []
        for nd in order:
            op = nd[0]
            if op == "TOP": comp.append(("TOP",))
            elif op == "AP": comp.append(("AP", nd[1]))
            elif op == "NOT": comp.append(("NOT", seen[nd[1]]))
            elif op == "X": comp.append(("X", seen[nd[1]]))
            elif op == "OR": comp.append(("OR", seen[nd[1]], seen[nd[2]]))
            elif op == "U": comp.append(("U", seen[nd[1]], seen[nd[2]]))
        return comp

    def step_prop(comp, letter_bits, v):
        u = 0
        for i, nd in enumerate(comp):
            op = nd[0]
            if op == "TOP": bit = 1
            elif op == "AP": bit = (letter_bits >> nd[1]) & 1
            elif op == "NOT": bit = 1 - ((u >> nd[1]) & 1)
            elif op == "X": bit = (v >> nd[1]) & 1
            elif op == "OR": bit = ((u >> nd[1]) & 1) | ((u >> nd[2]) & 1)
            elif op == "U":
                uj = (u >> nd[1]) & 1
                uk = (u >> nd[2]) & 1
                vi = (v >> i) & 1
                bit = 1 if (uk == 1 or (uj == 1 and vi == 1)) else 0
            if bit: u |= 1 << i
        return u

    def eval_prop_lasso(comp, pref, per):
        p_len, q_len = len(pref), len(per)
        tot = p_len + q_len
        w = pref + per
        def nxt(t): return t + 1 if t + 1 < tot else p_len
        tr = [[0] * tot for _ in range(len(comp))]
        for i, nd in enumerate(comp):
            op = nd[0]
            if op == "TOP": tr[i] = [1] * tot
            elif op == "AP": tr[i] = [(w[t] >> nd[1]) & 1 for t in range(tot)]
            elif op == "NOT": tr[i] = [1 - tr[nd[1]][t] for t in range(tot)]
            elif op == "X": tr[i] = [tr[nd[1]][nxt(t)] for t in range(tot)]
            elif op == "OR": tr[i] = [tr[nd[1]][t] | tr[nd[2]][t] for t in range(tot)]
            elif op == "U":
                j, k = nd[1], nd[2]
                for t in range(tot):
                    ok = 0; cur = t
                    for _ in range(tot):
                        if tr[k][cur] == 1: ok = 1; break
                        if tr[j][cur] == 0: break
                        cur = nxt(cur)
                    tr[i][t] = ok
        return [sum((tr[i][t] << i) for i in range(len(comp))) for t in range(tot)]

    rng = random.Random(2026)
    formulas = [
        P_U(P_AP(0), P_AP(1)),
        P_X(P_U(P_AP(0), P_NOT(P_AP(1)))),
        P_U(P_X(P_AP(0)), P_U(P_AP(1), P_AP(0))),
    ]
    for phi in formulas:
        comp = compile_prop(phi)
        for _ in range(15):
            pref = [rng.randrange(4) for _ in range(rng.randint(0, 3))]
            per = [rng.randrange(4) for _ in range(rng.randint(1, 3))]
            ms = eval_prop_lasso(comp, pref, per)
            tot = len(pref) + len(per)
            for t in range(tot):
                nt = t + 1 if t + 1 < tot else len(pref)
                assert step_prop(comp, (pref + per)[t], ms[nt]) == ms[t]
    print("Propositional LTL[X,U] Remark PASS: 45 exact lasso checks for non-strict U and X")


def test_theorem2_tm_encoding():
    """Verify Theorem 2 Acc_x encoding on a concrete 2-state parity TM deciding odd # of 1s."""
    # States: q0 (even), q1 (odd), qacc (accept, absorbing), qrej (reject, absorbing)
    Lambda = ["0", "1", "B"]
    Q = ["q0", "q1", "qacc", "qrej"]
    delta = {}
    delta[("q0", "0")] = ("q0", "0", 1)
    delta[("q0", "1")] = ("q1", "1", 1)
    delta[("q0", "B")] = ("qrej", "B", 0)
    delta[("q1", "0")] = ("q1", "0", 1)
    delta[("q1", "1")] = ("q0", "1", 1)
    delta[("q1", "B")] = ("qacc", "B", 0)
    for c in Lambda:
        delta[("qacc", c)] = ("qacc", c, 0)
        delta[("qrej", c)] = ("qrej", c, 0)

    A = list(Lambda) + [(q, c) for q in Q for c in Lambda]
    Gamma = A + ["$"]

    def tau(u, v, w):
        qs = [sym for sym in (u, v, w) if isinstance(sym, tuple)]
        if len(qs) >= 2:
            return "B"
        if isinstance(u, tuple):
            qp, cp, d = delta[u]
            if d == 1:
                return (qp, v)
        if isinstance(w, tuple):
            qp, cp, d = delta[w]
            if d == -1:
                return (qp, v)
        if isinstance(v, tuple):
            qp, cp, d = delta[v]
            if d == 0:
                return (qp, cp)
            return cp
        return v

    def Xpow(k, f):
        res = f
        for _ in range(k):
            res = X(res)
        return res

    def balanced_and(items):
        if not items:
            return TOP()
        cur = list(items)
        while len(cur) > 1:
            nxt = []
            for i in range(0, len(cur), 2):
                if i + 1 < len(cur):
                    nxt.append(AND(cur[i], cur[i + 1]))
                else:
                    nxt.append(cur[i])
            cur = nxt
        return cur[0]

    def build_acc(x_str):
        m = len(x_str) + 3  # cell 0 = B, cells 1..n = x, cell n+1 = B, cell n+2 = B
        C0 = ["B", ("q0", x_str[0])] + list(x_str[1:]) + ["B", "B"]
        assert len(C0) == m
        # psi_init
        inner = LET("$")
        for sym in reversed(C0):
            inner = AND(LET(sym), X(inner))
        psi_init = AND(LET("$"), X(inner))
        # psi_per
        per_body = LET("$")
        for _ in range(m):
            per_body = AND(NOT(LET("$")), X(per_body))
        psi_per = G(IMP(LET("$"), X(per_body)))
        # psi_trans (balanced conjunction to avoid O(d^2) nested-tuple hashing)
        rules = []
        for u in Gamma:
            for v in A:
                for w in Gamma:
                    # Also skip unused symbols only? Keep ALL (u, v, w) in Gamma x A x Gamma!
                    rules.append(IMP(AND(LET(u), X(AND(LET(v), X(LET(w))))), Xpow(m + 2, LET(tau(u, v, w)))))
        psi_trans = G(balanced_and(rules))
        # psi_acc
        disj = BOT()
        for c in Lambda:
            disj = OR(disj, LET(("qacc", c))) if disj != BOT() else LET(("qacc", c))
        psi_acc = F(disj)
        acc = AND(AND(psi_init, psi_per), AND(psi_trans, psi_acc))
        return acc, m, C0

    # Evaluate on x = "1" (accepts!) and x = "0" (rejects!)
    for x_str, exp_acc in [("1", True), ("0", False)]:
        acc_phi, m, C0 = build_acc(x_str)
        _, comp, _ = collect_subformulas(acc_phi)
        # Build true run lasso: C0 -> C1 -> C2 (absorbing)
        def step_cfg(C):
            ext = ["$"] + C + ["$"]
            return [tau(ext[i], ext[i + 1], ext[i + 2]) for i in range(m)]
        C1 = step_cfg(C0)
        C2 = step_cfg(C1)
        assert step_cfg(C2) == C2  # absorbing!
        pref = ["$"] + C0 + ["$"] + C1
        per = ["$"] + C2
        top_mask = 1 << (len(comp) - 1)
        res = eval_lasso_direct(comp, pref, per)[0] & top_mask
        assert bool(res) == exp_acc, f"TM run x={x_str}: got {bool(res)}, exp {exp_acc}"
        # Test mutations on accepting run x="1":
        if exp_acc:
            # 1) Mutate C0
            bad_pref = list(pref); bad_pref[1] = "1"
            assert (eval_lasso_direct(comp, bad_pref, per)[0] & top_mask) == 0
            # 2) Break period (drop a symbol)
            bad_per = ["$"] + C2[:-1]
            assert (eval_lasso_direct(comp, pref, bad_per)[0] & top_mask) == 0
            # 3) Corrupt a transition (change C1 cell 1)
            bad_pref2 = list(pref); bad_pref2[m + 3] = "0"
            assert (eval_lasso_direct(comp, bad_pref2, per)[0] & top_mask) == 0
            # 4) Replace accepting state with rejecting state in C2
            bad_per2 = ["$" if ch == "$" else (("qrej", ch[1]) if isinstance(ch, tuple) else ch) for ch in per]
            assert (eval_lasso_direct(comp, pref, bad_per2)[0] & top_mask) == 0
    print("Theorem 2 TM Encoding PASS: Acc_x accepts true run, rejects 0-input & all 4 mutations")


def test_corollary2_eventual_liveness():
    """Verify Corollary 2 reduction monitorable(Phi) <=> NOT eventually_live(psi)."""
    Gamma = ["a", "b"]
    Sigma = [(g, b) for g in Gamma for b in (0, 1)]

    def lift_psi(node):
        op = node[0]
        if op == "TOP": return TOP()
        if op == "LET": return OR(LET((node[1], 0)), LET((node[1], 1)))
        if op == "NOT": return NOT(lift_psi(node[1]))
        if op == "OR": return OR(lift_psi(node[1]), lift_psi(node[2]))
        if op == "XU": return XU(lift_psi(node[1]), lift_psi(node[2]))
        raise ValueError(op)

    one = OR(LET(("a", 1)), LET(("b", 1)))
    gf_one = G(Fp(one))

    # Formula, expected eventually_live (has no forbidden factor)
    cases = [
        ("TOP", TOP(), True),
        ("BOT", BOT(), False),
        ("Fa_live", F(LET("a")), True),            # every w followed by a works!
        ("GFa_evlive", G(F(LET("a"))), True),      # every w can be preceded by eps, followed by a^omega
        ("Ga_not_evlive", G(LET("a")), False),     # 'b' is forbidden factor
        ("forbid_aa", G(IMP(LET("a"), X(LET("b")))), False),  # 'aa' is forbidden factor
        ("F_aa", F(AND(LET("a"), X(LET("a")))), True),        # every w works!
        ("a_XU_b", XU(LET("a"), LET("b")), True),             # prepend b -> satisfied immediately!
        ("not_Fb", NOT(F(LET("b"))), False),                  # 'b' is forbidden
    ]
    for name, psi, exp_evlive in cases:
        phi = AND(lift_psi(psi), gf_one)
        mon, *_ = analyze_monitorability(phi, Sigma)
        assert mon == (not exp_evlive), f"{name}: mon={mon} != not {exp_evlive}"
    print(f"Corollary 2 Eventual Liveness PASS: {len(cases)} exact reductions verified")


def main():
    check_no_float_or_div(__file__)
    test_lemmas_1_2_and_thm1()
    test_propositional_ltl_remark()
    test_theorem2_tm_encoding()
    test_corollary2_eventual_liveness()
    print("PASS")


if __name__ == "__main__":
    main()
