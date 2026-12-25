import ast
from collections import deque
from pathlib import Path


def set_unf(edges, initial_traces):
    """Exact Definition 3 set-based unfolding.
    edges: dict mapping label -> set of (u, v) pairs
    initial_traces: iterable of (v, frozenset_V0) with v in V0
    Returns (vertices, labeled_edges_dict).
    """
    verts = set()
    q = deque()
    for v, v0 in initial_traces:
        fs = frozenset(v0)
        assert v in fs
        node = (v, fs)
        if node not in verts:
            verts.add(node)
            q.append(node)
    out_edges = {lbl: set() for lbl in edges}
    while q:
        v, v0 = q.popleft()
        for lbl, epairs in edges.items():
            for src, dst in epairs:
                if src == v:
                    nv0 = v0 | frozenset((dst,))
                    nxt = (dst, nv0)
                    out_edges[lbl].add(((v, v0), nxt))
                    if nxt not in verts:
                        verts.add(nxt)
                        q.append(nxt)
    return verts, out_edges


def check_invariants(verts, out_edges):
    # Check Lemma 2.1(1) and (2)
    rev_adj = {u: set() for u in verts}
    for v, v0 in verts:
        assert v in v0
    for epairs in out_edges.values():
        for u, w in epairs:
            assert u[1].issubset(w[1])
            assert len(w[1] - u[1]) <= 1
            assert w[1] == u[1] | frozenset((w[0],))
            rev_adj[w].add(u)
    # Check Lemma 2.1(3) finite ancestor cone bound |Anc(u)| <= |W0| * 2^|W0|
    for u in verts:
        anc = {u}
        q = deque([u])
        while q:
            cur = q.popleft()
            for p in rev_adj[cur]:
                if p not in anc:
                    anc.add(p)
                    q.append(p)
        w0 = u[1]
        for x in anc:
            assert x[1].issubset(w0)
            assert x[0] in w0
        assert len(anc) <= len(w0) * (1 << len(w0))


def verify_cycles_corollary_2_2():
    # For m = 2..5, SetUnf_0(C_m) is strictly larger than C_m (size 2*m - 1 > m)
    for m in range(2, 6):
        edges = {"S": {(i, (i + 1) % m) for i in range(m)}}
        verts, out_edges = set_unf(edges, [(0, frozenset((0,)))])
        check_invariants(verts, out_edges)
        assert len(verts) == 2 * m - 1
        assert len(verts) > m
        # Check vertex (0, {0}) has no incoming edge (not strongly connected)
        start = (0, frozenset((0,)))
        incoming = [u for u, w in out_edges["S"] if w == start]
        assert not incoming


def verify_fim_truncated():
    # Truncated Z on {-2, -1, 0, 1, 2} with S and Sbar (Schulz Example 4)
    dom = [-2, -1, 0, 1, 2]
    edges = {
        "S": {(i, i + 1) for i in dom if i + 1 in dom},
        "Sbar": {(i, i - 1) for i in dom if i - 1 in dom},
    }
    verts, out_edges = set_unf(edges, [(0, frozenset((0,)))])
    check_invariants(verts, out_edges)
    # Exact count of (x, [a..b]) with -2 <= a <= x <= b <= 2 and a <= 0 <= b
    expected = 0
    for a in range(-2, 1):
        for b in range(0, 3):
            for x in range(a, b + 1):
                expected += 1
    assert len(verts) == expected
    return expected


def verify_diamond_nonmerge_and_sharpness():
    # In SetUnf_{(0,0)}(N^2_+ truncated to 2x2), (1,1) splits into two distinct traces
    edges_2 = {
        "S1": {((0, 0), (1, 0)), ((0, 1), (1, 1))},
        "S2": {((0, 0), (0, 1)), ((1, 0), (1, 1))},
    }
    verts, out_edges = set_unf(edges_2, [((0, 0), frozenset(((0, 0),)))])
    check_invariants(verts, out_edges)
    top_right = [u for u in verts if u[0] == (1, 1)]
    assert len(top_right) == 2

    # Verify sharpness construction G_k for k = 2, 3, 4: |W0| = k^2 - 1
    for k in (2, 3, 4):
        vk = [(x, y) for x in range(k) for y in range(k)]
        ek = {
            "S1": {((x, y), (x + 1, y)) for x in range(k - 1) for y in range(k)},
            "S2": {((x, y), (x, y + 1)) for x in range(k) for y in range(k - 1)},
        }
        w0 = frozenset(p for p in vk if p != (k - 1, k - 1))
        assert len(w0) == k * k - 1
        verts_k, out_k = set_unf(ek, [((0, 0), w0)])
        check_invariants(verts_k, out_k)
        assert len(verts_k) == k * k
        # Confirm exact isomorphism to G_k (via projection onto first coordinate)
        proj_map = {}
        for u in verts_k:
            assert u[0] not in proj_map
            proj_map[u[0]] = u
        for lbl in ("S1", "S2"):
            assert len(out_k[lbl]) == len(ek[lbl])
            for a, b in ek[lbl]:
                assert (proj_map[a], proj_map[b]) in out_k[lbl]
    return k * k - 1


def verify_exhaustive_no_2x2_grid_for_w0_le_2():
    # Exhaustive check of Lemma 2.3(1) for k = 2:
    # No SetUnf_I(G) with |W0| <= 2 at iota(0,0) = (v0, W0) can contain an injective
    # unlabeled 2x2 directed square (0,0)->(1,0)->(1,1) and (0,0)->(0,1)->(1,1).
    # By monotonicity, all 4 vertices have first coords in a subset of size <= 3
    # (specifically W_{1,1} = W0 U {v10, v11} = W0 U {v01, v11}, so at most 3 distinct
    # vertices from V can appear among {v00, v10, v01, v11}).
    # Up to relabeling, W0 U {v10, v01, v11} has size <= 2 + 3 = 5, so 5 vertex labels
    # {0,1,2,3,4} cover all possible tuples with v00 in W0 and |W0| <= 2:
    checked = 0
    for w0_mask in range(1, 32):
        w0 = frozenset(i for i in range(5) if (w0_mask >> i) & 1)
        if len(w0) > 2:
            continue
        for v00 in w0:
            for v10 in range(5):
                w10 = w0 | frozenset((v10,))
                u10 = (v10, w10)
                for v01 in range(5):
                    w01 = w0 | frozenset((v01,))
                    u01 = (v01, w01)
                    for v11 in range(5):
                        w11_a = w10 | frozenset((v11,))
                        w11_b = w01 | frozenset((v11,))
                        checked += 1
                        if w11_a != w11_b:
                            continue
                        u00 = (v00, w0)
                        u11 = (v11, w11_a)
                        assert len({u00, u10, u01, u11}) < 4
    return checked


def audit_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    divs = []
    float_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            floats.append(node.value)
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs.append(node.lineno)
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in ("float", "complex")
        ):
            float_calls.append(node.lineno)
    assert not floats and not divs and not float_calls, (floats, divs, float_calls)
    return "clean"


def main():
    verify_cycles_corollary_2_2()
    fim_cnt = verify_fim_truncated()
    sharp_w0 = verify_diamond_nonmerge_and_sharpness()
    ex_checked = verify_exhaustive_no_2x2_grid_for_w0_le_2()
    ast_status = audit_ast()
    print(
        f"PASS cycles=2..5 fim_trunc={fim_cnt} sharp_k4_w0={sharp_w0} "
        f"ex_2x2_checked={ex_checked} ast={ast_status}"
    )


if __name__ == "__main__":
    main()
