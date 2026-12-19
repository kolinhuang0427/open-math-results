#!/usr/bin/env python3
"""Independent zero-float exact verifier for ghr95-b41-sbdts-indeg1.

Written from scratch directly from GHR95 B.4.1 and PROOF.md without reading
the author's verify.py.

Pure Python stdlib (zero floating point).
Run with:
    .venv/bin/python -B -W error -u targets/ghr95-b41-sbdts-indeg1/notes/check-2-verify.py
"""

from collections import deque
import random
import sys


# --- Ground-truth greatest fixed point strong bisimulation ---
def gfp_bisim(
    n: int,
    trans: list[tuple[int, int, int]],
    state_lab: list[int] | None = None,
) -> set[tuple[int, int]]:
    out: list[dict[int, set[int]]] = [{} for _ in range(n)]
    for u, a, v in trans:
        out[u].setdefault(a, set()).add(v)
    rel = {
        (p, q)
        for p in range(n)
        for q in range(n)
        if state_lab is None or state_lab[p] == state_lab[q]
    }
    changed = True
    while changed:
        changed = False
        drop = set()
        for p, q in rel:
            if set(out[p].keys()) != set(out[q].keys()):
                drop.add((p, q))
                continue
            bad = False
            for a, tp in out[p].items():
                tq = out[q][a]
                if not all(any((t1, t2) in rel for t2 in tq) for t1 in tp):
                    bad = True
                    break
                if not all(any((t1, t2) in rel for t1 in tp) for t2 in tq):
                    bad = True
                    break
            if bad:
                drop.add((p, q))
        if drop:
            rel -= drop
            changed = True
    return rel


def check_theorem1() -> None:
    rng = random.Random(20261212)
    # 1. Partial deterministic characterization: enabled-set product BFS == gfp_bisim
    for _ in range(60):
        n = rng.randint(2, 8)
        sig = rng.randint(1, 3)
        trans = []
        delta: dict[tuple[int, int], int] = {}
        for u in range(n):
            for a in range(sig):
                if rng.random() < 0.65:
                    v = rng.randrange(n)
                    delta[(u, a)] = v
                    trans.append((u, a, v))
        bis = gfp_bisim(n, trans)
        for p in range(n):
            for q in range(n):
                # Product BFS checking en(s1) == en(s2)
                vis = {(p, q)}
                dq = deque([(p, q)])
                ok = True
                while dq:
                    s1, s2 = dq.popleft()
                    e1 = {a for a in range(sig) if (s1, a) in delta}
                    e2 = {a for a in range(sig) if (s2, a) in delta}
                    if e1 != e2:
                        ok = False
                        break
                    for a in e1:
                        nxt = (delta[(s1, a)], delta[(s2, a)])
                        if nxt not in vis:
                            vis.add(nxt)
                            dq.append(nxt)
                assert ok == ((p, q) in bis)

    # 2. co-STCON -> SBDTS_{|Sigma|=2} (with outdeg > 2 chain gadget + state-labeled total variant)
    for _ in range(40):
        n = rng.randint(2, 7)
        adj: list[list[int]] = [[] for _ in range(n)]
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.35:
                    adj[u].append(v)
        s, t = rng.sample(range(n), 2)
        # BFS reachability in G
        seen = {s}
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    dq.append(v)
        co_stcon = (t not in seen)

        # Out-degree <= 2 chain transformation + fresh sink t*
        nxt_id = n
        chain_edges: list[list[int]] = [[] for _ in range(n)]
        for u in range(n):
            nbs = adj[u]
            if len(nbs) <= 2:
                chain_edges[u] = nbs[:]
            else:
                cur = u
                for idx in range(len(nbs) - 2):
                    mid = nxt_id
                    nxt_id += 1
                    chain_edges.append([])
                    chain_edges[cur] = [nbs[idx], mid]
                    cur = mid
                chain_edges[cur] = [nbs[-2], nbs[-1]]
        t_star = nxt_id
        nxt_id += 1
        chain_edges.append([])
        # Redirect t's outgoing edge to t* (or chain from t to t*)
        chain_edges[t] = [t_star]
        m_v = nxt_id
        # Build partial deterministic LTS M on 2 * m_v states
        trans = []
        for u in range(m_v):
            if u == t_star:
                continue
            assert len(chain_edges[u]) <= 2
            for a, v in enumerate(chain_edges[u]):
                trans.append((u, a, v))
                trans.append((u + m_v, a, v + m_v))
        trans.append((t_star, 0, t_star))
        bis = gfp_bisim(2 * m_v, trans)
        assert ((s, s + m_v) in bis) == co_stcon

        # Total deterministic state-labeled variant (add dead sink d = 2*m_v)
        d_id = 2 * m_v
        tot_trans = list(trans)
        used = {(u, a) for u, a, _ in tot_trans}
        for u in range(2 * m_v + 1):
            for a in (0, 1):
                if (u, a) not in used:
                    tot_trans.append((u, a, d_id))
        slab = [1 if u == t_star else 0 for u in range(2 * m_v + 1)]
        bis_tot = gfp_bisim(2 * m_v + 1, tot_trans, slab)
        assert ((s, s + m_v) in bis_tot) == co_stcon

    # 3. ORD -> unary SBDTS_{|Sigma|=1}
    for n in range(2, 8):
        for s in range(n):
            for t in range(n):
                ord_yes = (s <= t)
                if s == t:
                    got = True
                elif s == n - 1:
                    got = False
                else:
                    tr = []
                    for u in range(n - 1):
                        tr.append((u, 0, u + 1))
                        if u != s:
                            tr.append((u + n, 0, u + 1 + n))
                    bis = gfp_bisim(2 * n, tr)
                    got = (t, t + n) in bis
                assert got == ord_yes

    print("CHECK 1 PASS: Thm 1 (60 partial-det LTSs, 40 co-STCON->SBDTS + total state-labeled, all ORD paths n=2..7)")


# --- Literal non-recursive 2-bit-frame heavy-light stack machine (Lemma 4) ---
def lemma4_tree_bisim(
    n: int,
    trans: list[tuple[int, int, int]],
    r1: int,
    r2: int,
    state_lab: list[int] | None = None,
) -> tuple[bool, int, int]:
    """Exact PROOF.md Lemma 4 machine returning (bisimilar, max_stack_depth, root_size)."""
    parent: dict[int, tuple[int, int]] = {}
    children: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for u, a, v in trans:
        assert v not in parent, "indeg > 1!"
        parent[v] = (u, a)
        children[u].append((a, v))
    for u in range(n):
        children[u].sort(key=lambda x: x[1])  # canonical Q order

    def tau_children(u: int, v: int) -> list[tuple[int, int]]:
        res = []
        for a1, u1 in children[u]:
            for a2, v1 in children[v]:
                if a1 == a2:
                    res.append((u1, v1))
        res.sort()
        return res

    # Subtree size s(u, v) via DFS (logspace in proof)
    size_cache: dict[tuple[int, int], int] = {}

    def sub_size(u: int, v: int) -> int:
        key = (u, v)
        if key not in size_cache:
            total = 1
            for u1, v1 in tau_children(u, v):
                total += sub_size(u1, v1)
            size_cache[key] = total
        return size_cache[key]

    def heavy(u: int, v: int) -> tuple[int, int] | None:
        ch = tau_children(u, v)
        if not ch:
            return None
        # Max size, tie-break lex (u', v')
        return min(ch, key=lambda p: (-sub_size(p[0], p[1]), p[0], p[1]))

    def is_heavy(up: int, vp: int, u: int, v: int) -> bool:
        return heavy(up, vp) == (u, v)

    # Exact registers: (u, v), hv, res, stack of 2-bit frames (c, old_hv)
    u, v = r1, r2
    hv = 0
    res = 0
    stack: list[tuple[int, int]] = []
    max_stack = 0
    mode = "DESCEND"
    c_phase = 0
    outer_idx = 0
    inner_idx = 0
    root_s = sub_size(r1, r2)

    def get_outer_list(uu: int, vv: int, c: int) -> list[tuple[int, int]]:
        return children[uu] if c == 0 else children[vv]

    def get_inner_list(uu: int, vv: int, c: int, lab: int) -> list[int]:
        lst = children[vv] if c == 0 else children[uu]
        return [w for a, w in lst if a == lab]

    steps = 0
    while True:
        steps += 1
        assert steps < 500000
        if mode == "DESCEND":
            h = heavy(u, v)
            if h is None:
                # Leaf: 1 iff en(u) == en(v) == empty (and label equal if state-labeled)
                ok = (not children[u]) and (not children[v])
                if ok and state_lab is not None:
                    ok = (state_lab[u] == state_lab[v])
                res = 1 if ok else 0
                mode = "ASCEND"
            else:
                u, v = h
        elif mode == "ASCEND":
            if (u, v) == (r1, r2):
                return bool(res), max_stack, root_s
            up, _ = parent[u]
            vp, _ = parent[v]
            if is_heavy(up, vp, u, v):
                hv = res
                u, v = up, vp
                if state_lab is not None and state_lab[u] != state_lab[v]:
                    res = 0
                    mode = "ASCEND"
                else:
                    mode = "SCAN"
                    c_phase = 0
                    outer_idx = 0
                    inner_idx = 0
            else:
                c_phase, old_hv = stack.pop()
                hv = old_hv
                # Reconstruct (outer_idx, inner_idx) uniquely from (c_phase, u, v)!
                o_list = get_outer_list(up, vp, c_phase)
                w_out = u if c_phase == 0 else v
                w_in = v if c_phase == 0 else u
                lab_o = parent[w_out][1]
                outer_idx = o_list.index((lab_o, w_out))
                in_list = get_inner_list(up, vp, c_phase, lab_o)
                inner_idx = in_list.index(w_in)
                u, v = up, vp
                if res == 1:
                    # Short-circuit current disjunction -> next outer clause
                    outer_idx += 1
                    inner_idx = 0
                    mode = "SCAN"
                else:
                    # Advance inner
                    inner_idx += 1
                    if inner_idx >= len(in_list):
                        res = 0
                        mode = "ASCEND"
                    else:
                        mode = "SCAN"
        elif mode == "SCAN":
            o_list = get_outer_list(u, v, c_phase)
            if outer_idx >= len(o_list):
                if c_phase == 0:
                    c_phase = 1
                    outer_idx = 0
                    inner_idx = 0
                else:
                    res = 1
                    mode = "ASCEND"
                continue
            lab_o, w_out = o_list[outer_idx]
            in_list = get_inner_list(u, v, c_phase, lab_o)
            if inner_idx >= len(in_list):
                res = 0
                mode = "ASCEND"
                continue
            w_in = in_list[inner_idx]
            u1, v1 = (w_out, w_in) if c_phase == 0 else (w_in, w_out)
            if is_heavy(u, v, u1, v1):
                if hv == 1:
                    outer_idx += 1
                    inner_idx = 0
                else:
                    inner_idx += 1
                    if inner_idx >= len(in_list):
                        res = 0
                        mode = "ASCEND"
            else:
                assert 2 * sub_size(u1, v1) < sub_size(u, v)
                stack.append((c_phase, hv))
                if len(stack) > max_stack:
                    max_stack = len(stack)
                u, v = u1, v1
                mode = "DESCEND"
        else:
            raise AssertionError(mode)


def check_theorem2_and_lemma4() -> None:
    rng = random.Random(777888)
    # 1. Test 150 random indegree-<=1 LTSs (cycles + attached trees + repeated labels + state labels)
    for trial in range(150):
        n = rng.randint(2, 12)
        sig = rng.randint(1, 3)
        # Build random indegree-<=1 graph: pick <=1 incoming edge per vertex from a smaller vertex or cycle!
        trans: list[tuple[int, int, int]] = []
        # Create 0..2 disjoint cycles
        cur = 0
        cyc_count = rng.randint(0, 2)
        for _ in range(cyc_count):
            if cur >= n:
                break
            clen = rng.randint(1, min(4, n - cur))
            for i in range(clen):
                u = cur + i
                v = cur + ((i + 1) % clen)
                trans.append((u, rng.randrange(sig), v))
            cur += clen
        # Attach remaining vertices as tree nodes (parent in 0..v-1)
        for v in range(cur, n):
            if v > 0 and rng.random() < 0.88:
                u = rng.randrange(v)
                trans.append((u, rng.randrange(sig), v))
        slab = [rng.randrange(2) for _ in range(n)] if (trial % 3 == 0) else None
        bis = gfp_bisim(n, trans, slab)

        # Build pred map for Lemma 2(4)
        pred: dict[int, tuple[int, int]] = {}
        out: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for u, a, v in trans:
            assert v not in pred
            pred[v] = (u, a)
            out[u].append((a, v))

        def cyc_info(s: int) -> tuple[bool, int]:
            v = s
            for step in range(1, n + 1):
                if v not in pred:
                    return False, 0
                v = pred[v][0]
                if v == s:
                    return True, step
            return False, 0

        # Test Theorem 2 decision algorithm on 3 random pairs (p, q)
        for _ in range(3):
            p, q = rng.randrange(n), rng.randrange(n)
            pc, l1 = cyc_info(p)
            qc, l2 = cyc_info(q)
            if pc != qc:
                got = False
            elif not pc:
                got, ms, rs = lemma4_tree_bisim(n, trans, p, q, slab)
                assert ms <= rs.bit_length() - 1
            else:
                # Cycle step Lemma 3
                u, v = p, q
                got = True
                for _k in range(l1 * l2):
                    if slab is not None and slab[u] != slab[v]:
                        got = False
                        break
                    nu, au = next((w, a) for a, w in out[u] if cyc_info(w)[0])
                    nv, av = next((w, a) for a, w in out[v] if cyc_info(w)[0])
                    if au != av:
                        got = False
                        break
                    tu = [(a, w) for a, w in out[u] if w != nu]
                    tv = [(a, w) for a, w in out[v] if w != nv]
                    ok_all = True
                    for a1, t1 in tu:
                        if not any(lemma4_tree_bisim(n, trans, t1, t2, slab)[0] for a2, t2 in tv if a2 == a1):
                            ok_all = False
                            break
                    if ok_all:
                        for a2, t2 in tv:
                            if not any(lemma4_tree_bisim(n, trans, t1, t2, slab)[0] for a1, t1 in tu if a1 == a2):
                                ok_all = False
                                break
                    if not ok_all:
                        got = False
                        break
                    u, v = nu, nv
            assert got == ((p, q) in bis), f"Mismatch trial {trial} ({p},{q}): got={got}, bf={(p,q) in bis}"

    # 2. co-DCA -> SBTS_{indeg=outdeg=1, |Sigma|=2} on 25 random permutations
    for _ in range(25):
        n = rng.randint(2, 7)
        pi = list(range(n))
        rng.shuffle(pi)
        # Find cycle id for each vertex
        cid = [-1] * n
        cnum = 0
        for i in range(n):
            if cid[i] == -1:
                x = i
                while cid[x] == -1:
                    cid[x] = cnum
                    x = pi[x]
                cnum += 1
        for s, t in [(rng.randrange(n), rng.randrange(n)) for _ in range(4)]:
            codca = (cid[s] != cid[t])
            if s == t:
                got = False
            else:
                tr = []
                for i in range(n):
                    tr.append((i, 1 if i == t else 0, pi[i]))
                    tr.append((i + n, 0, pi[i] + n))
                # Verify indeg == outdeg == 1
                ind = [0] * (2 * n)
                outd = [0] * (2 * n)
                for u, _, v in tr:
                    outd[u] += 1
                    ind[v] += 1
                assert all(x == 1 for x in ind) and all(x == 1 for x in outd)
                bis = gfp_bisim(2 * n, tr)
                got = (s, s + n) in bis
            assert got == codca

    print("CHECK 2 PASS: Lemmas 2-4 & Thm 2 verified on 150 random indeg<=1 LTSs (2-bit heavy-light stack <= floor(log2 s)) + 25 co-DCA perms")


def check_prop3_parallel_contraction() -> None:
    """Verify Proposition 3 AC^0-per-round rake+shortcut contraction on parallel-edge multigraph trees."""
    rng = random.Random(555666)
    for _ in range(80):
        n = rng.randint(2, 12)
        sig = rng.randint(2, 6)
        # Random multigraph out-forest (<=1 distinct in-neighbor, possibly parallel labeled edges!)
        parent: dict[int, int] = {}
        edge_labs: dict[tuple[int, int], set[int]] = {}
        children: list[list[int]] = [[] for _ in range(n)]
        trans: list[tuple[int, int, int]] = []
        for v in range(1, n):
            if rng.random() < 0.85:
                u = rng.randrange(v)
                parent[v] = u
                children[u].append(v)
                k_par = rng.randint(1, min(3, sig))
                labs = set(rng.sample(range(sig), k_par))
                edge_labs[(u, v)] = labs
                for a in labs:
                    trans.append((u, a, v))
        bis = gfp_bisim(n, trans)
        r1, r2 = rng.sample(range(n), 2)

        # Build product forest F on Q x Q
        # Child edge (u,v) -> (u',v') iff u' child of u, v' child of v, A(u,u') cap A(v,v') nonempty
        nodes = [(u, v) for u in range(n) for v in range(n)]
        f_ch: dict[tuple[int, int], list[tuple[int, int]]] = {}
        for u, v in nodes:
            lst = []
            for u1 in children[u]:
                for v1 in children[v]:
                    if edge_labs[(u, u1)] & edge_labs[(v, v1)]:
                        lst.append((u1, v1))
            f_ch[(u, v)] = lst

        def eval_phi(u: int, v: int, vals: dict[tuple[int, int], int]) -> int:
            # Forth
            for u1 in children[u]:
                for a in edge_labs[(u, u1)]:
                    if not any(a in edge_labs[(v, v1)] and vals[(u1, v1)] == 1 for v1 in children[v]):
                        return 0
            # Back
            for v1 in children[v]:
                for a in edge_labs[(v, v1)]:
                    if not any(a in edge_labs[(u, u1)] and vals[(u1, v1)] == 1 for u1 in children[u]):
                        return 0
            return 1

        # State per node: ("const", b) or ("slots", dict[child -> (target_or_None, g in {0,1,'id'})])
        state: dict[tuple[int, int], tuple] = {
            nd: ("slots", {c: (c, "id") for c in f_ch[nd]}) for nd in nodes
        }

        def reachable_live(root: tuple[int, int]) -> set[tuple[int, int]]:
            if state[root][0] == "const":
                return set()
            vis = {root}
            dq = deque([root])
            while dq:
                x = dq.popleft()
                if state[x][0] == "const":
                    continue
                for tgt, g in state[x][1].values():
                    if tgt is not None and g == "id" and state[tgt][0] != "const" and tgt not in vis:
                        vis.add(tgt)
                        dq.append(tgt)
            return vis

        v_prev = reachable_live((r1, r2))
        max_rounds = len(v_prev).bit_length() if v_prev else 0
        rnd = 0
        while state[(r1, r2)][0] != "const":
            rnd += 1
            # Step 1: Classify
            unary_tgt: dict[tuple[int, int], tuple[int, int]] = {}
            new_const: dict[tuple[int, int], int] = {}
            for nd in nodes:
                if state[nd][0] == "const":
                    continue
                slots = state[nd][1]
                live = [c for c, (tgt, g) in slots.items() if tgt is not None and g == "id"]
                if not live:
                    val_map = {c: slots[c][1] for c in slots}
                    new_const[nd] = eval_phi(nd[0], nd[1], val_map)
                elif len(live) == 1:
                    c_live = live[0]
                    y = slots[c_live][0]
                    vm0 = {c: (0 if c == c_live else slots[c][1]) for c in slots}
                    vm1 = {c: (1 if c == c_live else slots[c][1]) for c in slots}
                    v0 = eval_phi(nd[0], nd[1], vm0)
                    v1 = eval_phi(nd[0], nd[1], vm1)
                    if v0 == v1:
                        new_const[nd] = v0
                    else:
                        assert v0 == 0 and v1 == 1
                        unary_tgt[nd] = y
            # Commit constants
            for nd, b in new_const.items():
                state[nd] = ("const", b)
            # Step 2: Shortcut
            for nd in nodes:
                if state[nd][0] == "const":
                    continue
                old_s = state[nd][1]
                ns = {}
                for c, (tgt, g) in old_s.items():
                    if tgt is None or g != "id":
                        ns[c] = (tgt, g)
                    elif tgt in new_const:
                        ns[c] = (None, new_const[tgt])
                    elif tgt in unary_tgt:
                        z = unary_tgt[tgt]
                        if z in new_const:
                            ns[c] = (None, new_const[z])
                        else:
                            ns[c] = (z, "id")
                    else:
                        ns[c] = (tgt, "id")
                state[nd] = ("slots", ns)
            v_cur = reachable_live((r1, r2))
            assert len(v_cur) <= len(v_prev) // 2, f"Round {rnd}: {len(v_cur)} > {len(v_prev)//2}"
            v_prev = v_cur

        assert rnd <= max_rounds
        got = bool(state[(r1, r2)][1])
        assert got == ((r1, r2) in bis)

    print("CHECK 3 PASS: Prop 3 AC^0-per-round contraction (|V_{r+1}| <= floor(|V_r|/2)) verified on 80 parallel-edge multigraphs")


def main() -> int:
    check_theorem1()
    check_theorem2_and_lemma4()
    check_prop3_parallel_contraction()
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
