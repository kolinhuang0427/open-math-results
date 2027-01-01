"""Independent exact-arithmetic verifier for havet-nisse-dmtcs21-ear-decomp-dichotomy.

Directly implements both the confluent peeling algorithms (Theorem A undirected,
Theorem B directed) and independent exact brute-force backtracking {k}-ear /
{k}-handle decomposition solvers from PROOF.md (Sections 1-3), supporting simple
graphs, loopless multigraphs, simple digraphs, and loopless multidigraphs.
Zero floats, div, pow, random, or external libraries (imports: ast, signal only).

Checks:
  1. Suite 1: All named adversarial edge cases for k=3 simple, k=2 simple,
     k=2 multigraph, k=2 digraph, and k=3 digraph (n=0, singleton, self-loops,
     bowties, C_3+C_6 1-vertex, disjoint C_3+C_3, dangling P_3, C_3-bridge-C_3,
     parallel 3-ears, nested 3-ears, closed ear on internal vertex, K_4,
     2-vertex 4-parallel multigraph, non-SC directed sink/source trap,
     directed 2-cycles & 3-cycles, C_3+chord |E|=4).
  2. Suite 2: >= 200 deterministically generated undirected graphs (k=3, 4;
     simple graphs), checking 100% peeling == brute-force, reconstructing and
     axiom-checking every accepted {k}-ear-decomposition, and checking confluence
     under reversed vertex/edge traversal order.
  3. Suite 3: >= 100 deterministically generated loopless multigraphs (k=2),
     checking 100% peeling == brute-force, decomposition axioms, and confluence.
  4. Suite 4: >= 150 deterministically generated digraphs & multidigraphs
     (k=2, 3), checking 100% peeling == brute-force, handle axioms, and confluence.
"""

import ast
import signal


# ---------------------------------------------------------------------------
# Strict self-AST audit
# ---------------------------------------------------------------------------

def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "signal"}
    forbidden_calls = {"pow", "eval", "exec", "compile", "input", "__import__", "float", "complex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom: " + str(node.module))
        elif isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError("forbidden operator: " + type(node).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, ast.Attribute) and node.attr == "argv":
            raise AssertionError("forbidden sys.argv access")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
            if node.func.id == "open":
                if not node.args or not isinstance(node.args[0], ast.Name) or node.args[0].id not in {"__file__", "path"}:
                    raise AssertionError("forbidden open target")


# ---------------------------------------------------------------------------
# Deterministic integer LCG (zero random import)
# ---------------------------------------------------------------------------

class LCG:
    def __init__(self, seed):
        self.state = seed & 0x7FFFFFFF

    def next_int(self, bound):
        assert bound > 0
        self.state = (self.state * 1103515245 + 12345) & 0x7FFFFFFF
        return self.state % bound

    def choice(self, seq):
        return seq[self.next_int(len(seq))]


# ---------------------------------------------------------------------------
# Undirected representation: (n, edges) where edges is tuple of (u, v)
#   Edge ID is index eid in 0..len(edges)-1 (handles multigraphs & loops).
# ---------------------------------------------------------------------------

def undir_adj(n, edges, active_edges):
    adj = [[] for _ in range(n)]
    for eid in active_edges:
        u, v = edges[eid]
        adj[u].append((v, eid))
        if u != v:
            adj[v].append((u, eid))
    return adj


def undir_deg(n, edges, active_edges):
    deg = [0] * n
    for eid in active_edges:
        u, v = edges[eid]
        if u == v:
            deg[u] += 2
        else:
            deg[u] += 1
            deg[v] += 1
    return deg


def enumerate_undir_k_cycles(n, edges, k):
    """Enumerate all simple cycles of exact length k (as tuples of edge IDs)."""
    m = len(edges)
    adj = undir_adj(n, edges, range(m))
    found = set()
    cycles = []
    if k == 2:
        # Unordered pairs of distinct parallel edges
        for e1 in range(m):
            u1, v1 = edges[e1]
            if u1 == v1:
                continue
            pair = (u1, v1) if u1 < v1 else (v1, u1)
            for e2 in range(e1 + 1, m):
                u2, v2 = edges[e2]
                pair2 = (u2, v2) if u2 < v2 else (v2, u2)
                if pair == pair2:
                    key = (e1, e2)
                    found.add(key)
                    cycles.append((e1, e2))
        return cycles
    # k >= 3: start from smallest vertex of cycle to avoid rotational duplicates
    for start in range(n):
        def dfs(cur, prev_v, visited_v, used_e):
            depth = len(used_e)
            if depth == k - 1:
                for nxt, eid in adj[cur]:
                    if nxt == start and nxt != prev_v and eid not in used_e:
                        key = tuple(sorted(used_e + [eid]))
                        if key not in found:
                            found.add(key)
                            cycles.append(key)
                return
            for nxt, eid in adj[cur]:
                if nxt <= start or nxt in visited_v or eid in used_e:
                    continue
                visited_v.add(nxt)
                used_e.append(eid)
                dfs(nxt, cur, visited_v, used_e)
                used_e.pop()
                visited_v.remove(nxt)
        dfs(start, -1, {start}, [])
    return cycles


def verify_undir_ear_decomposition(n, edges, k, decomp):
    """Directly verify every axiom of a {k}-ear-decomposition (Section 1.1)."""
    m = len(edges)
    if m == 0:
        assert n == 1 and len(decomp) == 0
        return
    assert len(decomp) >= 1
    # Check H_1 is a cycle of length k
    h1 = decomp[0]
    assert len(h1) == k
    h1_deg = {}
    for eid in h1:
        u, v = edges[eid]
        assert u != v
        h1_deg[u] = h1_deg.get(u, 0) + 1
        h1_deg[v] = h1_deg.get(v, 0) + 1
    assert len(h1_deg) == k and all(d == 2 for d in h1_deg.values())
    # Verify H_1 is connected
    f_verts = set(h1_deg.keys())
    h1_adj = undir_adj(n, edges, h1)
    start_v = next(iter(f_verts))
    seen = {start_v}
    stack = [start_v]
    while stack:
        x = stack.pop()
        for y, _e in h1_adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    assert seen == f_verts

    f_edges = set(h1)
    assert len(f_edges) == k

    for step in range(1, len(decomp)):
        ear = decomp[step]
        assert len(ear) == k
        assert len(set(ear)) == k
        for eid in ear:
            assert eid not in f_edges
            u, v = edges[eid]
            assert u != v
        # Build local degree inside ear
        e_deg = {}
        e_adj = {}
        for eid in ear:
            u, v = edges[eid]
            e_deg[u] = e_deg.get(u, 0) + 1
            e_deg[v] = e_deg.get(v, 0) + 1
            e_adj.setdefault(u, []).append((v, eid))
            e_adj.setdefault(v, []).append((u, eid))
        e_verts = set(e_deg.keys())
        inter = e_verts & f_verts
        if len(inter) == 1:
            # Closed ear: must be a connected cycle of length k
            assert len(e_verts) == k
            assert all(d == 2 for d in e_deg.values())
            sv = next(iter(e_verts))
            sn = {sv}
            st = [sv]
            while st:
                x = st.pop()
                for y, _e in e_adj[x]:
                    if y not in sn:
                        sn.add(y)
                        st.append(y)
            assert sn == e_verts
        elif len(inter) == 2:
            # Open ear: must be a simple path with endpoints in F and k-1 internal verts outside F
            assert len(e_verts) == k + 1
            ends = sorted(inter)
            assert e_deg[ends[0]] == 1 and e_deg[ends[1]] == 1
            internal = e_verts - inter
            assert len(internal) == k - 1
            assert all(e_deg[v] == 2 for v in internal)
            # Walk from ends[0] to ends[1] covering all k edges
            cur = ends[0]
            prev_e = -1
            walked = 0
            while walked < k:
                nxt_list = [(y, eid) for (y, eid) in e_adj[cur] if eid != prev_e]
                assert len(nxt_list) == 1
                cur, prev_e = nxt_list[0]
                walked += 1
            assert cur == ends[1]
        else:
            raise AssertionError("invalid intersection with F: " + str(len(inter)))
        f_verts |= e_verts
        f_edges |= set(ear)

    assert len(f_edges) == m
    assert f_verts == set(range(n))


def peel_undir_from_seed(n, edges, k, seed_h1, reverse_order=False):
    """Exact Theorem A peeling from seed cycle H_1; returns decomp or None."""
    active_edges = set(range(len(edges)))
    h1_verts = set()
    for eid in seed_h1:
        h1_verts.add(edges[eid][0])
        h1_verts.add(edges[eid][1])
    active_verts = set(range(n))
    peeled = []

    while len(active_edges) > k:
        adj = undir_adj(n, edges, active_edges)
        deg = undir_deg(n, edges, active_edges)
        cand_verts = [v for v in active_verts if v not in h1_verts and deg[v] == 2]
        if reverse_order:
            cand_verts.reverse()
        visited = set()
        found_ear = None
        for start in cand_verts:
            if start in visited:
                continue
            visited.add(start)
            assert len(adj[start]) == 2
            (n1, e1), (n2, e2) = adj[start][0], adj[start][1]

            # Walk forward from (start, n1, e1)
            fwd_v = []
            fwd_e = [e1]
            cur_v = n1
            prev_e = e1
            closed_deg2_loop = False
            while cur_v not in h1_verts and deg[cur_v] == 2:
                if cur_v == start:
                    closed_deg2_loop = True
                    break
                visited.add(cur_v)
                fwd_v.append(cur_v)
                nxt_pairs = [(y, eid) for (y, eid) in adj[cur_v] if eid != prev_e]
                assert len(nxt_pairs) == 1
                nxt_v, nxt_e = nxt_pairs[0]
                fwd_e.append(nxt_e)
                cur_v = nxt_v
                prev_e = nxt_e
            if closed_deg2_loop:
                continue
            end_r = cur_v

            # Walk backward from (start, n2, e2)
            bwd_v = []
            bwd_e = [e2]
            cur_v = n2
            prev_e = e2
            while cur_v not in h1_verts and deg[cur_v] == 2:
                visited.add(cur_v)
                bwd_v.append(cur_v)
                nxt_pairs = [(y, eid) for (y, eid) in adj[cur_v] if eid != prev_e]
                assert len(nxt_pairs) == 1
                nxt_v, nxt_e = nxt_pairs[0]
                bwd_e.append(nxt_e)
                cur_v = nxt_v
                prev_e = nxt_e
            end_l = cur_v

            internal = list(reversed(bwd_v)) + [start] + fwd_v
            trail_e = list(reversed(bwd_e)) + fwd_e
            if len(trail_e) != k:
                continue
            # Condition (ii): deleting internal & trail_e leaves end_l and end_r with deg >= 1
            if end_l == end_r:
                if deg[end_l] < 3:
                    continue
            else:
                if deg[end_l] < 2 or deg[end_r] < 2:
                    continue
            found_ear = (internal, tuple(trail_e))
            break

        if found_ear is None:
            return None
        internal, trail_e = found_ear
        for eid in trail_e:
            active_edges.remove(eid)
        for v in internal:
            active_verts.remove(v)
        peeled.append(trail_e)

    if len(active_edges) == k and len(active_verts) == k and active_edges == set(seed_h1):
        decomp = [seed_h1] + list(reversed(peeled))
        verify_undir_ear_decomposition(n, edges, k, decomp)
        return decomp
    return None


def solve_undir_peeling(n, edges, k, reverse_order=False):
    """Exact Theorem A algorithm for fixed k >= 2."""
    m = len(edges)
    if m == 0:
        return [] if n == 1 else None
    if m % k != 0 or n < k or (n - k) % (k - 1) != 0:
        return None
    for u, v in edges:
        if u == v:
            return None
    seeds = enumerate_undir_k_cycles(n, edges, k)
    if reverse_order:
        seeds = list(reversed(seeds))
    for h1 in seeds:
        res = peel_undir_from_seed(n, edges, k, h1, reverse_order=reverse_order)
        if res is not None:
            return res
    return None


def solve_undir_bruteforce(n, edges, k):
    """Independent backtracking solver directly from Section 1.1 definition."""
    m = len(edges)
    if m == 0:
        return [] if n == 1 else None
    if m % k != 0 or n < k or (n - k) % (k - 1) != 0:
        return None
    for u, v in edges:
        if u == v:
            return None
    adj = undir_adj(n, edges, range(m))

    def bt(f_verts, f_edges, decomp):
        if len(f_edges) == m:
            if len(f_verts) == n:
                verify_undir_ear_decomposition(n, edges, k, decomp)
                return decomp
            return None
        # Choose a vertex u in F and enumerate all valid F-ears of length k starting at u
        found_ears = set()
        for u in sorted(f_verts):
            def walk(cur, depth, used_e, int_v):
                if depth == k:
                    if cur in f_verts:
                        key = tuple(sorted(used_e))
                        if key not in found_ears:
                            found_ears.add(key)
                    return
                for nxt, eid in adj[cur]:
                    if eid in f_edges or eid in used_e:
                        continue
                    if depth == k - 1:
                        if nxt in f_verts:
                            # Closed ear (nxt == u) or open ear (nxt != u); k>=2 and int_v ensure simple
                            walk(nxt, depth + 1, used_e + [eid], int_v)
                    else:
                        if nxt in f_verts or nxt in int_v:
                            continue
                        int_v.add(nxt)
                        walk(nxt, depth + 1, used_e + [eid], int_v)
                        int_v.remove(nxt)
            walk(u, 0, [], set())
        for ear in sorted(found_ears):
            new_v = set(f_verts)
            for eid in ear:
                new_v.add(edges[eid][0])
                new_v.add(edges[eid][1])
            res = bt(new_v, f_edges | set(ear), decomp + [ear])
            if res is not None:
                return res
        return None

    for h1 in enumerate_undir_k_cycles(n, edges, k):
        hv = set()
        for eid in h1:
            hv.add(edges[eid][0])
            hv.add(edges[eid][1])
        res = bt(hv, set(h1), [h1])
        if res is not None:
            return res
    return None


# ---------------------------------------------------------------------------
# Directed representation: (n, arcs) where arcs is tuple of (tail, head)
# ---------------------------------------------------------------------------

def dir_adj(n, arcs, active_arcs):
    out_a = [[] for _ in range(n)]
    in_a = [[] for _ in range(n)]
    for aid in active_arcs:
        u, v = arcs[aid]
        out_a[u].append((v, aid))
        in_a[v].append((u, aid))
    return out_a, in_a


def enumerate_dir_k_cycles(n, arcs, k):
    """Enumerate all simple directed cycles of exact length k."""
    out_a, _in_a = dir_adj(n, arcs, range(len(arcs)))
    found = set()
    cycles = []
    for start in range(n):
        def dfs(cur, visited_v, used_a):
            depth = len(used_a)
            if depth == k - 1:
                for nxt, aid in out_a[cur]:
                    if nxt == start and aid not in used_a:
                        key = tuple(sorted(used_a + [aid]))
                        if key not in found:
                            found.add(key)
                            cycles.append(key)
                return
            for nxt, aid in out_a[cur]:
                if nxt <= start or nxt in visited_v or aid in used_a:
                    continue
                visited_v.add(nxt)
                used_a.append(aid)
                dfs(nxt, visited_v, used_a)
                used_a.pop()
                visited_v.remove(nxt)
        dfs(start, {start}, [])
    return cycles


def verify_dir_handle_decomposition(n, arcs, k, decomp):
    """Directly verify every axiom of a {k}-handle-decomposition (Section 1.2)."""
    m = len(arcs)
    if m == 0:
        assert n == 1 and len(decomp) == 0
        return
    assert len(decomp) >= 1
    h1 = decomp[0]
    assert len(h1) == k
    h1_out = {}
    h1_in = {}
    for aid in h1:
        u, v = arcs[aid]
        assert u != v
        h1_out[u] = h1_out.get(u, 0) + 1
        h1_in[v] = h1_in.get(v, 0) + 1
    f_verts = set(h1_out.keys()) | set(h1_in.keys())
    assert len(f_verts) == k
    assert all(h1_out.get(v, 0) == 1 and h1_in.get(v, 0) == 1 for v in f_verts)
    out_h1, _in_h1 = dir_adj(n, arcs, h1)
    sv = next(iter(f_verts))
    cur = sv
    for _ in range(k):
        assert len(out_h1[cur]) == 1
        cur = out_h1[cur][0][0]
    assert cur == sv

    f_arcs = set(h1)
    for step in range(1, len(decomp)):
        h = decomp[step]
        assert len(h) == k and len(set(h)) == k
        h_out = {}
        h_in = {}
        out_h = {}
        for aid in h:
            assert aid not in f_arcs
            u, v = arcs[aid]
            assert u != v
            h_out[u] = h_out.get(u, 0) + 1
            h_in[v] = h_in.get(v, 0) + 1
            out_h.setdefault(u, []).append((v, aid))
        h_verts = set(h_out.keys()) | set(h_in.keys())
        inter = h_verts & f_verts
        if len(inter) == 1:
            # Closed directed k-cycle
            assert len(h_verts) == k
            assert all(h_out.get(v, 0) == 1 and h_in.get(v, 0) == 1 for v in h_verts)
            start = next(iter(inter))
            cur = start
            for _ in range(k):
                assert len(out_h[cur]) == 1
                cur = out_h[cur][0][0]
            assert cur == start
        elif len(inter) == 2:
            # Open directed k-path from start in inter to end in inter
            assert len(h_verts) == k + 1
            starts = [v for v in inter if h_out.get(v, 0) == 1 and h_in.get(v, 0) == 0]
            ends = [v for v in inter if h_out.get(v, 0) == 0 and h_in.get(v, 0) == 1]
            assert len(starts) == 1 and len(ends) == 1
            internal = h_verts - inter
            assert len(internal) == k - 1
            assert all(h_out.get(v, 0) == 1 and h_in.get(v, 0) == 1 for v in internal)
            cur = starts[0]
            for _ in range(k):
                assert len(out_h[cur]) == 1
                cur = out_h[cur][0][0]
            assert cur == ends[0]
        else:
            raise AssertionError("invalid handle intersection with F: " + str(len(inter)))
        f_verts |= h_verts
        f_arcs |= set(h)

    assert len(f_arcs) == m
    assert f_verts == set(range(n))


def peel_dir_from_seed(n, arcs, k, seed_h1, reverse_order=False):
    """Exact Theorem B directed peeling from seed directed k-cycle H_1."""
    active_arcs = set(range(len(arcs)))
    h1_verts = set()
    for aid in seed_h1:
        h1_verts.add(arcs[aid][0])
        h1_verts.add(arcs[aid][1])
    active_verts = set(range(n))
    peeled = []

    while len(active_arcs) > k:
        out_a, in_a = dir_adj(n, arcs, active_arcs)
        cand_verts = [
            v for v in active_verts
            if v not in h1_verts and len(out_a[v]) == 1 and len(in_a[v]) == 1
        ]
        if reverse_order:
            cand_verts.reverse()
        visited = set()
        found_h = None
        for start in cand_verts:
            if start in visited:
                continue
            visited.add(start)

            # Walk forward along unique outgoing arc
            fwd_v = []
            fwd_a = []
            cur_v = start
            closed_loop = False
            while True:
                nxt_v, aid = out_a[cur_v][0]
                fwd_a.append(aid)
                if nxt_v == start:
                    closed_loop = True
                    break
                if nxt_v in h1_verts or not (len(out_a[nxt_v]) == 1 and len(in_a[nxt_v]) == 1):
                    end_r = nxt_v
                    break
                visited.add(nxt_v)
                fwd_v.append(nxt_v)
                cur_v = nxt_v
            if closed_loop:
                continue

            # Walk backward along unique incoming arc
            bwd_v = []
            bwd_a = []
            cur_v = start
            while True:
                prv_v, aid = in_a[cur_v][0]
                bwd_a.append(aid)
                if prv_v in h1_verts or not (len(out_a[prv_v]) == 1 and len(in_a[prv_v]) == 1):
                    end_l = prv_v
                    break
                visited.add(prv_v)
                bwd_v.append(prv_v)
                cur_v = prv_v

            internal = list(reversed(bwd_v)) + [start] + fwd_v
            trail_a = list(reversed(bwd_a)) + fwd_a
            if len(trail_a) != k:
                continue
            # Condition (ii): after deleting internal & trail_a, end_l and end_r keep total deg >= 1
            tot_l = len(out_a[end_l]) + len(in_a[end_l])
            tot_r = len(out_a[end_r]) + len(in_a[end_r])
            if end_l == end_r:
                if tot_l < 3:
                    continue
            else:
                if tot_l < 2 or tot_r < 2:
                    continue
            found_h = (internal, tuple(trail_a))
            break

        if found_h is None:
            return None
        internal, trail_a = found_h
        for aid in trail_a:
            active_arcs.remove(aid)
        for v in internal:
            active_verts.remove(v)
        peeled.append(trail_a)

    if len(active_arcs) == k and len(active_verts) == k and active_arcs == set(seed_h1):
        decomp = [seed_h1] + list(reversed(peeled))
        verify_dir_handle_decomposition(n, arcs, k, decomp)
        return decomp
    return None


def solve_dir_peeling(n, arcs, k, reverse_order=False):
    m = len(arcs)
    if m == 0:
        return [] if n == 1 else None
    if m % k != 0 or n < k or (n - k) % (k - 1) != 0:
        return None
    for u, v in arcs:
        if u == v:
            return None
    seeds = enumerate_dir_k_cycles(n, arcs, k)
    if reverse_order:
        seeds = list(reversed(seeds))
    for h1 in seeds:
        res = peel_dir_from_seed(n, arcs, k, h1, reverse_order=reverse_order)
        if res is not None:
            return res
    return None


def solve_dir_bruteforce(n, arcs, k):
    m = len(arcs)
    if m == 0:
        return [] if n == 1 else None
    if m % k != 0 or n < k or (n - k) % (k - 1) != 0:
        return None
    for u, v in arcs:
        if u == v:
            return None
    out_a, _in_a = dir_adj(n, arcs, range(m))

    def bt(f_verts, f_arcs, decomp):
        if len(f_arcs) == m:
            if len(f_verts) == n:
                verify_dir_handle_decomposition(n, arcs, k, decomp)
                return decomp
            return None
        found_h = set()
        for u in sorted(f_verts):
            def walk(cur, depth, used_a, int_v):
                for nxt, aid in out_a[cur]:
                    if aid in f_arcs or aid in used_a:
                        continue
                    if depth == k - 1:
                        if nxt in f_verts:
                            key = tuple(sorted(used_a + [aid]))
                            if key not in found_h:
                                found_h.add(key)
                    else:
                        if nxt in f_verts or nxt in int_v:
                            continue
                        int_v.add(nxt)
                        walk(nxt, depth + 1, used_a + [aid], int_v)
                        int_v.remove(nxt)
            walk(u, 0, [], set())
        for h in sorted(found_h):
            new_v = set(f_verts)
            for aid in h:
                new_v.add(arcs[aid][0])
                new_v.add(arcs[aid][1])
            res = bt(new_v, f_arcs | set(h), decomp + [h])
            if res is not None:
                return res
        return None

    for h1 in enumerate_dir_k_cycles(n, arcs, k):
        hv = set()
        for aid in h1:
            hv.add(arcs[aid][0])
            hv.add(arcs[aid][1])
        res = bt(hv, set(h1), [h1])
        if res is not None:
            return res
    return None


# ---------------------------------------------------------------------------
# Cross-check helper (peeling fwd == peeling rev == brute-force)
# ---------------------------------------------------------------------------

def xcheck_undir(n, edges, k, expected=None):
    pf = solve_undir_peeling(n, edges, k, reverse_order=False)
    pr = solve_undir_peeling(n, edges, k, reverse_order=True)
    bf = solve_undir_bruteforce(n, edges, k)
    res_pf = pf is not None
    res_pr = pr is not None
    res_bf = bf is not None
    assert res_pf == res_pr == res_bf, (
        "undir mismatch k=" + str(k) + " n=" + str(n) + " edges=" + str(edges)
        + " pf=" + str(res_pf) + " pr=" + str(res_pr) + " bf=" + str(res_bf)
    )
    if expected is not None:
        assert res_pf == expected, "unexpected undir result for " + str(edges)
    return res_pf


def xcheck_dir(n, arcs, k, expected=None):
    pf = solve_dir_peeling(n, arcs, k, reverse_order=False)
    pr = solve_dir_peeling(n, arcs, k, reverse_order=True)
    bf = solve_dir_bruteforce(n, arcs, k)
    res_pf = pf is not None
    res_pr = pr is not None
    res_bf = bf is not None
    assert res_pf == res_pr == res_bf, (
        "dir mismatch k=" + str(k) + " n=" + str(n) + " arcs=" + str(arcs)
        + " pf=" + str(res_pf) + " pr=" + str(res_pr) + " bf=" + str(res_bf)
    )
    if expected is not None:
        assert res_pf == expected, "unexpected dir result for " + str(arcs)
    return res_pf


# ---------------------------------------------------------------------------
# Suite 1: Named adversarial edge cases
# ---------------------------------------------------------------------------

def suite1_adversarial():
    # Undirected k = 3 simple
    undir_k3 = (
        (0, (), False),                                                      # n=0 empty graph
        (1, (), True),                                                       # singleton
        (1, ((0, 0),), False),                                               # single loop
        (3, ((0, 1), (1, 2), (2, 0), (0, 0)), False),                        # C_3 + loop
        (5, ((0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)), True),         # bowtie C_3 + C_3
        (8, ((0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 0)), False),  # C_3 + C_6 1v
        (6, ((0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)), False),        # disjoint C_3 + C_3
        (5, ((0, 1), (1, 2), (2, 0), (0, 3), (3, 4)), False),                # C_3 + dangling P_3 (m=5)
        (6, ((0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 5), (5, 3), (3, 0), (0, 4)), False),  # C_3-bridge-C_3
        (7, ((0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 1), (0, 5), (5, 6), (6, 1)), True),   # parallel 3-ears
        (7, ((0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 1), (3, 5), (5, 6), (6, 4)), True),   # nested 3-ears
        (7, ((0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 1), (3, 5), (5, 6), (6, 3)), True),   # closed ear on internal
        (4, ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)), False),        # K_4 (m=6, n=4 != 3+2)
        (4, ((0, 1), (1, 2), (2, 0), (0, 3)), False),                        # C_3 + chord/leaf (m=4)
    )
    for n, edges, exp in undir_k3:
        xcheck_undir(n, edges, 3, expected=exp)

    # Undirected k = 2 simple (trivial: singleton only!)
    xcheck_undir(0, (), 2, expected=False)
    xcheck_undir(1, (), 2, expected=True)
    xcheck_undir(3, ((0, 1), (1, 2), (2, 0)), 2, expected=False)

    # Undirected k = 2 loopless multigraph
    multi_k2 = (
        (0, (), False),
        (1, (), True),
        (2, ((0, 1), (0, 1)), True),                                         # single 2-cycle
        (2, ((0, 1), (0, 1), (0, 1), (0, 1)), False),                        # 2v 4-parallel (n=2 != 2+1, no 2-ear!)
        (3, ((0, 1), (0, 1), (1, 2), (1, 2)), True),                         # bowtie of 2-cycles
        (3, ((0, 1), (0, 1), (0, 2), (2, 1)), True),                         # 2-cycle + open 2-ear
        (3, ((0, 1), (0, 1), (0, 2), (2, 0)), True),                         # 2-cycle + closed 2-ear
        (3, ((0, 1), (0, 1), (1, 2), (1, 2), (2, 2)), False),                # with self-loop
        (3, ((0, 1), (1, 2), (2, 0), (0, 1)), True),                         # C_2 + open 2-ear (0-2-1)
        (4, ((0, 1), (0, 1), (2, 3), (2, 3)), False),                        # disjoint 2-cycles
        (5, ((0, 1), (0, 1), (0, 2), (2, 3), (3, 4), (4, 0)), False),        # C_2 + C_4 sharing 1v
    )
    for n, edges, exp in multi_k2:
        xcheck_undir(n, edges, 2, expected=exp)

    # Directed k = 2
    dir_k2 = (
        (0, (), False),
        (1, (), True),
        (1, ((0, 0),), False),                                               # directed self-loop
        (2, ((0, 1), (1, 0)), True),                                         # directed 2-cycle
        (3, ((0, 1), (1, 0), (0, 2), (2, 1)), True),                         # 2-cycle + open 2-handle
        (3, ((0, 1), (1, 0), (0, 2), (2, 0)), True),                         # 2-cycle + closed 2-handle
        (3, ((0, 1), (1, 0), (2, 0), (2, 1)), False),                        # non-SC source trap!
        (3, ((0, 1), (1, 0), (0, 2), (1, 2)), False),                        # non-SC sink trap!
        (4, ((0, 1), (1, 0), (2, 3), (3, 2)), False),                        # disjoint 2-cycles
    )
    for n, arcs, exp in dir_k2:
        xcheck_dir(n, arcs, 2, expected=exp)

    # Directed k = 3
    dir_k3 = (
        (3, ((0, 1), (1, 2), (2, 0)), True),
        (3, ((0, 1), (1, 2), (2, 0), (0, 0)), False),                        # directed self-loop
        (5, ((0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)), True),         # closed 3-handle
        (5, ((0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 2)), True),         # open 3-handle
        (5, ((0, 1), (1, 2), (2, 0), (3, 4), (4, 0), (3, 1)), False),        # non-SC source 3
        (6, ((0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)), False),        # disjoint 3-cycles
        (7, ((0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 1), (3, 5), (5, 6), (6, 4)), True),  # nested
    )
    for n, arcs, exp in dir_k3:
        xcheck_dir(n, arcs, 3, expected=exp)

    return len(undir_k3) + 3 + len(multi_k2) + len(dir_k2) + len(dir_k3)


# ---------------------------------------------------------------------------
# Random generators (fixed integer LCG) for Suites 2, 3, 4
# ---------------------------------------------------------------------------

def gen_undir_yes(rng, k, num_ears, simple):
    """Build a genuine {k}-ear-decomposable graph."""
    edges = [(i, (i + 1) % k) for i in range(k)]
    f_verts = list(range(k))
    next_v = k
    for _ in range(num_ears - 1):
        closed = rng.next_int(3) == 0
        u = rng.choice(f_verts)
        if closed:
            v = u
        else:
            v = rng.choice([x for x in f_verts if x != u])
        internals = [next_v + i for i in range(k - 1)]
        next_v += k - 1
        seq = [u] + internals + [v]
        for i in range(k):
            e = (seq[i], seq[i + 1])
            if simple:
                assert e[0] != e[1]
            edges.append(e)
        f_verts.extend(internals)
    # Shuffle edges & relabel vertices randomly
    perm = list(range(next_v))
    for i in range(next_v - 1, 0, -1):
        j = rng.next_int(i + 1)
        perm[i], perm[j] = perm[j], perm[i]
    re_edges = []
    for u, v in edges:
        a, b = perm[u], perm[v]
        if rng.next_int(2) == 0:
            a, b = b, a
        re_edges.append((a, b))
    for i in range(len(re_edges) - 1, 0, -1):
        j = rng.next_int(i + 1)
        re_edges[i], re_edges[j] = re_edges[j], re_edges[i]
    return next_v, tuple(re_edges)


def gen_undir_no_candidate(rng, k, simple):
    """Build tricky graphs with exact arithmetic n = k + (p-1)(k-1), m = p*k (mostly NO)."""
    p = 2 + rng.next_int(3)
    n = k + (p - 1) * (k - 1)
    m = p * k
    if rng.next_int(3) == 0:
        # Mutate a YES graph by rewiring one edge (keeps exact (n, m)!)
        n2, es = gen_undir_yes(rng, k, p, simple)
        elist = list(es)
        idx = rng.next_int(len(elist))
        for _ in range(10):
            u = rng.next_int(n2)
            v = rng.next_int(n2)
            if u == v:
                continue
            if simple and any((a == u and b == v) or (a == v and b == u) for a, b in elist):
                continue
            elist[idx] = (u, v)
            break
        return n2, tuple(elist)
    # Otherwise random graph/multigraph with exact (n, m)
    elist = []
    seen = set()
    tries = 0
    while len(elist) < m and tries < 200:
        tries += 1
        u = rng.next_int(n)
        v = rng.next_int(n)
        if u == v:
            continue
        key = (u, v) if u < v else (v, u)
        if simple and key in seen:
            continue
        seen.add(key)
        elist.append((u, v))
    if len(elist) < m:
        return gen_undir_yes(rng, k, p, simple)
    return n, tuple(elist)


def gen_dir_yes(rng, k, num_handles):
    arcs = [(i, (i + 1) % k) for i in range(k)]
    f_verts = list(range(k))
    next_v = k
    for _ in range(num_handles - 1):
        closed = rng.next_int(3) == 0
        u = rng.choice(f_verts)
        v = u if closed else rng.choice([x for x in f_verts if x != u])
        internals = [next_v + i for i in range(k - 1)]
        next_v += k - 1
        seq = [u] + internals + [v]
        for i in range(k):
            arcs.append((seq[i], seq[i + 1]))
        f_verts.extend(internals)
    perm = list(range(next_v))
    for i in range(next_v - 1, 0, -1):
        j = rng.next_int(i + 1)
        perm[i], perm[j] = perm[j], perm[i]
    re_arcs = [(perm[u], perm[v]) for u, v in arcs]
    for i in range(len(re_arcs) - 1, 0, -1):
        j = rng.next_int(i + 1)
        re_arcs[i], re_arcs[j] = re_arcs[j], re_arcs[i]
    return next_v, tuple(re_arcs)


def gen_dir_no_candidate(rng, k, simple):
    p = 2 + rng.next_int(3)
    n = k + (p - 1) * (k - 1)
    m = p * k
    if rng.next_int(2) == 0:
        # Reverse a single arc in a YES digraph (preserves n, m; often breaks SC/handles!)
        n2, acs = gen_dir_yes(rng, k, p)
        alist = list(acs)
        idx = rng.next_int(len(alist))
        u, v = alist[idx]
        if not (simple and (v, u) in alist):
            alist[idx] = (v, u)
        return n2, tuple(alist)
    alist = []
    seen = set()
    tries = 0
    while len(alist) < m and tries < 200:
        tries += 1
        u = rng.next_int(n)
        v = rng.next_int(n)
        if u == v:
            continue
        if simple and (u, v) in seen:
            continue
        seen.add((u, v))
        alist.append((u, v))
    if len(alist) < m:
        return gen_dir_yes(rng, k, p)
    return n, tuple(alist)


def suite2_undir_random():
    rng = LCG(20270101)
    yes_cnt = 0
    no_cnt = 0
    # k = 3: 60 YES + 60 candidate (mostly NO)
    for _ in range(60):
        n, es = gen_undir_yes(rng, 3, 2 + rng.next_int(3), simple=True)
        assert xcheck_undir(n, es, 3) is True
        yes_cnt += 1
    for _ in range(60):
        n, es = gen_undir_no_candidate(rng, 3, simple=True)
        if xcheck_undir(n, es, 3):
            yes_cnt += 1
        else:
            no_cnt += 1
    # k = 4: 50 YES + 50 candidate
    for _ in range(50):
        n, es = gen_undir_yes(rng, 4, 2 + rng.next_int(2), simple=True)
        assert xcheck_undir(n, es, 4) is True
        yes_cnt += 1
    for _ in range(50):
        n, es = gen_undir_no_candidate(rng, 4, simple=True)
        if xcheck_undir(n, es, 4):
            yes_cnt += 1
        else:
            no_cnt += 1
    assert yes_cnt + no_cnt >= 200 and no_cnt > 0
    return yes_cnt, no_cnt


def suite3_multigraph_k2():
    rng = LCG(13579246)
    yes_cnt = 0
    no_cnt = 0
    for _ in range(60):
        n, es = gen_undir_yes(rng, 2, 2 + rng.next_int(3), simple=False)
        assert xcheck_undir(n, es, 2) is True
        yes_cnt += 1
    for _ in range(60):
        n, es = gen_undir_no_candidate(rng, 2, simple=False)
        if xcheck_undir(n, es, 2):
            yes_cnt += 1
        else:
            no_cnt += 1
    assert yes_cnt + no_cnt >= 100 and no_cnt > 0
    return yes_cnt, no_cnt


def suite4_digraph_random():
    rng = LCG(24681357)
    yes_cnt = 0
    no_cnt = 0
    # k = 2 (multidigraphs allowed)
    for _ in range(45):
        n, acs = gen_dir_yes(rng, 2, 2 + rng.next_int(3))
        assert xcheck_dir(n, acs, 2) is True
        yes_cnt += 1
    for _ in range(45):
        n, acs = gen_dir_no_candidate(rng, 2, simple=False)
        if xcheck_dir(n, acs, 2):
            yes_cnt += 1
        else:
            no_cnt += 1
    # k = 3 (simple digraphs + multidigraphs)
    for _ in range(45):
        n, acs = gen_dir_yes(rng, 3, 2 + rng.next_int(2))
        assert xcheck_dir(n, acs, 3) is True
        yes_cnt += 1
    for _ in range(45):
        n, acs = gen_dir_no_candidate(rng, 3, simple=(rng.next_int(2) == 0))
        if xcheck_dir(n, acs, 3):
            yes_cnt += 1
        else:
            no_cnt += 1
    assert yes_cnt + no_cnt >= 150 and no_cnt > 0
    return yes_cnt, no_cnt


def main():
    if hasattr(signal, "SIGALRM"):
        signal.alarm(30)
    ast_audit(__file__)
    n_adv = suite1_adversarial()
    print("SUITE1_ADV=PASS cases=" + str(n_adv))
    uy, un = suite2_undir_random()
    print("SUITE2_UNDIR_K34=PASS yes=" + str(uy) + " no=" + str(un) + " confluence=OK")
    my, mn = suite3_multigraph_k2()
    print("SUITE3_MULTI_K2=PASS yes=" + str(my) + " no=" + str(mn) + " confluence=OK")
    dy, dn = suite4_digraph_random()
    print("SUITE4_DIR_K23=PASS yes=" + str(dy) + " no=" + str(dn) + " confluence=OK")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
