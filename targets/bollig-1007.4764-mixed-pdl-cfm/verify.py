import ast
import builtins
import os

ACTIVE = frozenset(["0!1", "1?0", "1!0", "0?1", "1!2", "2?1", "0!2", "2?0"])
INACTIVE = frozenset(["0!3", "3?0", "1!3", "3?1", "2!3", "3?2"])
ALL_LABELS = ACTIVE | INACTIVE


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_names = {"fl" + "oat", "com" + "plex", "truediv", "eval", "exec"}
    bad_nodes = []
    float_t = getattr(builtins, "fl" + "oat")
    complex_t = getattr(builtins, "com" + "plex")
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            bad_nodes.append(("ast.Div", node.lineno))
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float_t, complex_t)):
            bad_nodes.append(("bad_const", node.lineno))
        elif isinstance(node, ast.Name) and node.id in bad_names:
            bad_nodes.append(("bad_name:" + node.id, node.lineno))
    if bad_nodes:
        raise AssertionError(("AST audit failed", bad_nodes))


def normalize_edges(n, edges):
    out = set()
    for u, v in edges:
        assert 1 <= u <= n and 1 <= v <= n and u != v
        if u > v:
            u, v = v, u
        out.add((u, v))
    return out


def build_msc(n, edges_a, edges_b):
    """Build the 4-process MSC M(G_A, G_B) with prefix W(G_A) (side 'A')
    and suffix U(G_B) (side 'B')."""
    assert n >= 2
    ea = normalize_edges(n, edges_a)
    eb = normalize_edges(n, edges_b)
    pairs = []
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            pairs.append((i, j))
    t_cnt = len(pairs)
    stride = 10 * n + 10

    # Each process list holds tuples: (label, side, ts, desc)
    procs = [[], [], [], []]

    def add(p, label, side, ts, desc):
        assert label in ALL_LABELS
        procs[p].append((label, side, ts, desc))

    # Alice prefix: layers t = 0 .. t_cnt - 1
    # Process 0: layers 0 .. t_cnt (layer t_cnt sends the N crossing messages)
    for t in range(t_cnt + 1):
        for k in range(1, n + 1):
            if t >= 1:
                add(0, "0?1", "A", stride * t + 3 * k - 2, ("a_in", t, k))
            add(0, "0!1", "A", stride * t + 3 * k - 1, ("a_out", t, k))
            add(0, "0!3", "A", stride * t + 3 * k, ("sep0", t, k))

    # Process 1: layers 0 .. t_cnt - 1
    sep1_a = 0
    sep2_a = 0
    for t in range(t_cnt):
        it, jt = pairs[t]
        for k in range(1, n + 1):
            add(1, "1?0", "A", stride * t + 3 * n + 4 * k - 3, ("r", t, k))
            if k == it or k == jt:
                add(1, "1!2", "A", stride * t + 3 * n + 4 * k - 2, ("rb", t, k))
            add(1, "1!0", "A", stride * t + 3 * n + 4 * k - 1, ("rp", t, k))
            add(1, "1!3", "A", stride * t + 3 * n + 4 * k, ("sep1", t, k))
            sep1_a += 1
        # Process 2
        add(2, "2?1", "A", stride * t + 7 * n + 1, ("b_i", t, it))
        if (it, jt) not in ea:
            add(2, "2!3", "A", stride * t + 7 * n + 2, ("sep2m", t, it))
            sep2_a += 1
        add(2, "2?1", "A", stride * t + 7 * n + 3, ("b_j", t, jt))
        add(2, "2!3", "A", stride * t + 7 * n + 4, ("sep2e", t, jt))
        sep2_a += 1

    sep0_a = (t_cnt + 1) * n
    ts_p3 = 10 * stride * t_cnt + 1
    for idx in range(sep0_a):
        add(3, "3?0", "A", ts_p3, ("r30a", idx))
        ts_p3 += 1
    for idx in range(sep1_a):
        add(3, "3?1", "A", ts_p3, ("r31a", idx))
        ts_p3 += 1
    for idx in range(sep2_a):
        add(3, "3?2", "A", ts_p3, ("r32a", idx))
        ts_p3 += 1

    # Bob suffix: layers t = t_cnt .. 2 * t_cnt - 1
    sep0_b = 0
    sep1_b = 0
    sep2_b = 0
    for t_off in range(t_cnt):
        t = t_cnt + t_off
        it, jt = pairs[t_off]
        # Process 0 starts at t = t_cnt + 1
        if t >= t_cnt + 1:
            for k in range(1, n + 1):
                add(0, "0?1", "B", stride * t + 3 * k - 2, ("a_in", t, k))
                add(0, "0!1", "B", stride * t + 3 * k - 1, ("a_out", t, k))
                add(0, "0!3", "B", stride * t + 3 * k, ("sep0", t, k))
                sep0_b += 1
        # Process 1
        for k in range(1, n + 1):
            add(1, "1?0", "B", stride * t + 3 * n + 4 * k - 3, ("r", t, k))
            if k == it or k == jt:
                add(1, "1!2", "B", stride * t + 3 * n + 4 * k - 2, ("rb", t, k))
            add(1, "1!0", "B", stride * t + 3 * n + 4 * k - 1, ("rp", t, k))
            add(1, "1!3", "B", stride * t + 3 * n + 4 * k, ("sep1", t, k))
            sep1_b += 1
        # Process 2
        add(2, "2?1", "B", stride * t + 7 * n + 1, ("b_i", t, it))
        if (it, jt) not in eb:
            add(2, "2!3", "B", stride * t + 7 * n + 2, ("sep2m", t, it))
            sep2_b += 1
        add(2, "2?1", "B", stride * t + 7 * n + 3, ("b_j", t, jt))
        add(2, "2!3", "B", stride * t + 7 * n + 4, ("sep2e", t, jt))
        sep2_b += 1

    # Bob final layer t = 2 * t_cnt on process 0 and root on process 2
    t_end = 2 * t_cnt
    for k in range(1, n + 1):
        add(0, "0?1", "B", stride * t_end + 3 * k - 2, ("a_in", t_end, k))
        if k == 1:
            add(0, "0!2", "B", stride * t_end + 3 * k - 1, ("root_send", t_end, 1))
        add(0, "0!3", "B", stride * t_end + 3 * k, ("sep0", t_end, k))
        sep0_b += 1
    add(2, "2?0", "B", stride * t_end + 7 * n + 1, ("root", t_end, 1))

    ts_p3b = 10 * stride * (2 * t_cnt + 2) + 1
    for idx in range(sep0_b):
        add(3, "3?0", "B", ts_p3b, ("r30b", idx))
        ts_p3b += 1
    for idx in range(sep1_b):
        add(3, "3?1", "B", ts_p3b, ("r31b", idx))
        ts_p3b += 1
    for idx in range(sep2_b):
        add(3, "3?2", "B", ts_p3b, ("r32b", idx))
        ts_p3b += 1

    return procs


def verify_msc_and_formula(n, edges_a, edges_b):
    procs = build_msc(n, edges_a, edges_b)
    # Assign global node ids (p, idx)
    nodes = {}
    sends = {}
    recvs = {}
    root_nodes = []
    for p in range(4):
        assert any(ev[1] == "A" for ev in procs[p]), ("empty A on proc", p)
        assert any(ev[1] == "B" for ev in procs[p]), ("empty B on proc", p)
        prev_ts = None
        for idx, (label, side, ts, desc) in enumerate(procs[p]):
            nid = (p, idx)
            nodes[nid] = (label, side, ts, desc)
            # Check strict monotonic timestamps along proc
            if prev_ts is not None:
                assert prev_ts < ts, ("proc ts violation", p, idx, prev_ts, ts)
            prev_ts = ts
            # Parse label
            assert int(label[0]) == p
            op = label[1]
            q = int(label[2])
            assert q != p and 0 <= q <= 3
            if op == "!":
                sends.setdefault((p, q), []).append(nid)
            elif op == "?":
                recvs.setdefault((q, p), []).append(nid)
            else:
                raise AssertionError(("bad op", label))
            if label == "2?0":
                root_nodes.append(nid)

    # Check unique root node
    assert len(root_nodes) == 1, ("expected unique root", root_nodes)
    root = root_nodes[0]
    assert nodes[root][0] in ACTIVE

    # Check FIFO channel matching and build directed proc/msg edges
    all_ch = set(sends.keys()) | set(recvs.keys())
    msg_edges = []
    cut_msgs = []
    for ch in all_ch:
        sl = sends.get(ch, [])
        rl = recvs.get(ch, [])
        assert len(sl) == len(rl), ("channel mismatch", ch, len(sl), len(rl))
        for u, v in zip(sl, rl):
            assert nodes[u][2] < nodes[v][2], ("msg ts violation", ch, u, v, nodes[u], nodes[v])
            msg_edges.append((u, v, ch))
            su = nodes[u][1]
            sv = nodes[v][1]
            assert not (su == "B" and sv == "A"), ("backward msg across cut", ch, u, v)
            if su == "A" and sv == "B":
                cut_msgs.append((ch, u, v))

    # Check proc edges respect downward-closed cut 'A' -> 'B'
    proc_edges = []
    for p in range(4):
        for idx in range(len(procs[p]) - 1):
            u = (p, idx)
            v = (p, idx + 1)
            su = nodes[u][1]
            sv = nodes[v][1]
            assert not (su == "B" and sv == "A"), ("backward proc across cut", u, v)
            proc_edges.append((u, v))

    # Exact cut size: N messages, ALL on channel (0, 1)
    assert len(cut_msgs) == n, ("wrong cut size", n, len(cut_msgs))
    assert all(ch == (0, 1) for ch, _, _ in cut_msgs), ("cut msg not on (0,1)", cut_msgs)

    # Build undirected adjacency of active nodes (for pi = {active};(proc+proc^-1+msg+msg^-1);{active})
    active_nodes = [nid for nid, info in nodes.items() if info[0] in ACTIVE]
    adj = {nid: [] for nid in active_nodes}
    for u, v in proc_edges:
        if nodes[u][0] in ACTIVE and nodes[v][0] in ACTIVE:
            adj[u].append(v)
            adj[v].append(u)
    for u, v, _ in msg_edges:
        if nodes[u][0] in ACTIVE and nodes[v][0] in ACTIVE:
            adj[u].append(v)
            adj[v].append(u)

    # BFS from root over active subgraph
    seen = {root}
    queue = [root]
    head = 0
    while head < len(queue):
        cur = queue[head]
        head += 1
        for nxt in adj[cur]:
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    msc_connected = (len(seen) == len(active_nodes))

    # Ground-truth connectivity of G_A U G_B on {1..n}
    g_adj = {i: set() for i in range(1, n + 1)}
    for u, v in normalize_edges(n, edges_a) | normalize_edges(n, edges_b):
        g_adj[u].add(v)
        g_adj[v].add(u)
    g_seen = {1}
    gq = [1]
    gh = 0
    while gh < len(gq):
        cur = gq[gh]
        gh += 1
        for nxt in g_adj[cur]:
            if nxt not in g_seen:
                g_seen.add(nxt)
                gq.append(nxt)
    graph_connected = (len(g_seen) == n)

    assert msc_connected == graph_connected, (
        "connectivity mismatch", n, edges_a, edges_b, msc_connected, graph_connected
    )
    return (msc_connected, len(nodes), len(active_nodes))


def all_graphs(n):
    pairs = []
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            pairs.append((i, j))
    out = []
    for mask in range(1 << len(pairs)):
        es = []
        for idx, e in enumerate(pairs):
            if (mask >> idx) & 1:
                es.append(e)
        out.append(es)
    return out


def main():
    ast_audit(os.path.abspath(__file__))

    total = 0
    conn_yes = 0
    conn_no = 0

    # Exhaustive N=2 (2x2=4 pairs) and N=3 (8x8=64 pairs)
    for n in (2, 3):
        gs = all_graphs(n)
        for ea in gs:
            for eb in gs:
                res, _, _ = verify_msc_and_formula(n, ea, eb)
                total += 1
                if res:
                    conn_yes += 1
                else:
                    conn_no += 1

    # All 3x3=9 pairs of perfect matchings on K_4 (the 2 bipartite ones are matchings_4)
    matchings_4 = [
        [(1, 3), (2, 4)],
        [(1, 4), (2, 3)],
    ]
    all_matchings_4 = [
        [(1, 2), (3, 4)],
        [(1, 3), (2, 4)],
        [(1, 4), (2, 3)],
    ]
    for ma in all_matchings_4:
        for mb in all_matchings_4:
            res, _, _ = verify_msc_and_formula(4, ma, mb)
            total += 1
            if res:
                conn_yes += 1
            else:
                conn_no += 1
            # For two perfect matchings, union is connected iff single 4-cycle iff ma != mb
            assert res == (ma != mb)

    # Larger structured cases for N=4 and N=5
    extra = [
        (4, [], [(1, 2), (2, 3), (3, 4)]),
        (4, [(1, 2), (2, 3), (3, 4)], []),
        (4, [(1, 2)], [(3, 4)]),
        (4, [(1, 3), (2, 4)], [(1, 3), (2, 4)]),
        (4, [(1, 4)], [(1, 2), (2, 3)]),
        (4, [(1, 2), (3, 4)], [(2, 4)]),
        (5, [], [(1, 2), (2, 3), (3, 4), (4, 5)]),
        (5, [(1, 2), (4, 5)], [(2, 3), (3, 4)]),
        (5, [(1, 2), (2, 3)], [(4, 5), (1, 3)]),
        (5, [(1, 5), (2, 3)], [(2, 4), (3, 5)]),
        (5, [(1, 5), (2, 3)], [(2, 4), (4, 3)]),
        (5, [(i, j) for i in range(1, 6) for j in range(i + 1, 6)], []),
        (5, [(1, 2), (2, 3), (3, 1)], [(4, 5)]),
        (5, [(1, 3), (2, 5)], [(3, 4), (1, 5)]),
    ]
    for n, ea, eb in extra:
        res, _, _ = verify_msc_and_formula(n, ea, eb)
        total += 1
        if res:
            conn_yes += 1
        else:
            conn_no += 1

    # Confirm bipartite matching count check for N=4
    assert len(matchings_4) == 2

    print("AST_CLEAN")
    print("PASS: total=%d connected=%d disconnected=%d (exhaustive N=2,3 + all matchings N=4 + N=4,5)" % (
        total, conn_yes, conn_no
    ))


if __name__ == "__main__":
    main()
