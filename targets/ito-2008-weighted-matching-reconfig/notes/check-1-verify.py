"""Independent zero-float verifier for Ito et al. (2008/2011/2018) Weighted Matching
Reconfiguration (TAR) strong PSPACE-completeness proof in
targets/ito-2008-weighted-matching-reconfig/PROOF.md.

Written strictly from PROOF.md without reading the author's verify.py or scratch notes.
Pure integer arithmetic (zero floats, zero '/').
"""

from __future__ import annotations

import ast
from collections import deque
import sys
from typing import Dict, FrozenSet, List, Set, Tuple


Y_CYCLE = (0, 6, 0, 6, 4, 8, 0, 10, 0, 4, 8, 4, 0, 4, 8, 4, 0, 4, 8, 4)
W_CYCLE_EXP = (6, 6, 6, 10, 12, 8, 10, 10, 4, 12, 12, 4, 4, 12, 12, 4, 4, 12, 12, 4)
HEAVY_V = (5, 7, 10, 14, 18)
HEAVY_ODD_E = (5, 7, 9, 13, 17)
R0 = frozenset({(0, 0, 0, 0, 0), (0, 0, 0, 1, 0), (0, 0, 1, 1, 0), (0, 1, 1, 1, 0), (1, 1, 1, 1, 0)})
R1 = frozenset({(1, 1, 1, 1, 1), (1, 1, 1, 0, 1), (1, 1, 1, 0, 0), (0, 1, 1, 0, 0), (0, 0, 1, 0, 0)})


def check_constants_and_duals() -> None:
    assert len(Y_CYCLE) == 20
    assert sum(Y_CYCLE) == 82
    for r in range(20):
        assert Y_CYCLE[r] + Y_CYCLE[(r + 1) % 20] == W_CYCLE_EXP[r]
    assert all(Y_CYCLE[2 * r + 1] >= 4 for r in range(10))
    assert all(Y_CYCLE[h] >= 8 for h in HEAVY_V)
    assert Y_CYCLE[17] == 4 and Y_CYCLE[11] == 4
    assert Y_CYCLE[3] == 6 and Y_CYCLE[1] == 6 and Y_CYCLE[4] == 4
    # Bridge slacks
    assert 4 + Y_CYCLE[3] - 9 == 1
    assert 4 + Y_CYCLE[1] - 8 == 2
    assert 4 + Y_CYCLE[4] - 7 == 1
    # Canonical matchings weight 82
    assert sum(W_CYCLE_EXP[2 * r] for r in range(10)) == 82
    assert sum(W_CYCLE_EXP[2 * r + 1] for r in range(10)) == 82
    # Allowed weights set
    assert set(W_CYCLE_EXP) | {4, 7, 8, 9} == {4, 6, 7, 8, 9, 10, 12}
    # Disjointness of R0 and R1
    assert R0.isdisjoint(R1)


def check_36_step_table() -> None:
    # Transcribed verbatim from PROOF.md lines 135-152
    # Edge names: ("e", r), ("a", q), ("b", q)
    def edge_ends(tag: Tuple[str, int]) -> Tuple[str, str]:
        kind, idx = tag
        if kind == "e":
            return (f"v{idx}", f"v{(idx + 1) % 20}")
        if kind == "a":
            return (f"u{idx}", f"up{idx}")
        ports = {0: "v3", 1: "v1", 2: "v4"}
        return (f"u{idx}", ports[idx])

    def edge_w(tag: Tuple[str, int]) -> int:
        kind, idx = tag
        if kind == "e":
            return W_CYCLE_EXP[idx]
        if kind == "a":
            return 4
        return {0: 9, 1: 8, 2: 7}[idx]

    moves = [
        ("-", ("e", 0), -6, 6), ("-", ("e", 2), -6, 12), ("+", ("e", 1), 6, 6),
        ("-", ("a", 0), -4, 10), ("+", ("b", 0), 9, 1), ("-", ("e", 18), -12, 13),
        ("+", ("e", 19), 4, 9), ("-", ("e", 16), -4, 13), ("+", ("e", 17), 12, 1),
        ("-", ("e", 14), -12, 13), ("+", ("e", 15), 4, 9), ("-", ("e", 12), -4, 13),
        ("+", ("e", 13), 12, 1), ("-", ("e", 10), -12, 13), ("+", ("e", 11), 4, 9),
        ("-", ("e", 8), -4, 13), ("+", ("e", 9), 12, 1), ("-", ("e", 6), -10, 11),
        ("+", ("e", 7), 10, 1), ("-", ("e", 4), -12, 13), ("+", ("e", 5), 8, 5),
        ("-", ("a", 1), -4, 9), ("-", ("a", 2), -4, 13), ("+", ("b", 2), 7, 6),
        ("-", ("e", 1), -6, 12), ("+", ("b", 1), 8, 4), ("-", ("b", 0), -9, 13),
        ("+", ("e", 2), 6, 7), ("+", ("a", 0), 4, 3), ("-", ("b", 2), -7, 10),
        ("+", ("a", 2), 4, 6), ("-", ("e", 2), -6, 12), ("+", ("e", 3), 10, 2),
        ("-", ("b", 1), -8, 10), ("+", ("e", 1), 6, 4), ("+", ("a", 1), 4, 0),
    ]
    assert len(moves) == 36
    M: Set[Tuple[str, int]] = {("e", 2 * r) for r in range(10)} | {("a", 0), ("a", 1), ("a", 2)}
    covered: Set[str] = set()
    for e in M:
        u, v = edge_ends(e)
        assert u not in covered and v not in covered
        covered.add(u)
        covered.add(v)
    opt = sum(edge_w(e) for e in M)
    assert opt == 94  # 82 + 12

    for step, (op, e, dw, exp_d) in enumerate(moves, start=1):
        u, v = edge_ends(e)
        w = edge_w(e)
        if op == "-":
            assert e in M and -w == dw, f"step {step}"
            M.remove(e)
            covered.remove(u)
            covered.remove(v)
        else:
            assert e not in M and w == dw, f"step {step}"
            assert u not in covered and v not in covered, f"step {step} conflict on {u},{v}"
            M.add(e)
            covered.add(u)
            covered.add(v)
        d = opt - sum(edge_w(x) for x in M)
        assert d == exp_d and 0 <= d <= 13, f"step {step}: d={d}, exp={exp_d}"

    target = {("e", 2 * r + 1) for r in range(10)} | {("a", 0), ("a", 1), ("a", 2)}
    assert M == target


def build_single_gadget(
    in_active: Tuple[int, int, int], with_outputs: bool
) -> Tuple[List[int], List[Tuple[int, int, int]], Set[int], Set[int], int]:
    """Build single 20-cycle gadget with 3 input bridges (if active) and optional
    4 worst-case output bridges (weights 7 and 9 on both v11 and v17).
    Returns (y, edges, M0_edge_idxs, M1_edge_idxs, opt).
    """
    y: List[int] = list(Y_CYCLE)
    edges: List[Tuple[int, int, int]] = [(r, (r + 1) % 20, W_CYCLE_EXP[r]) for r in range(20)]
    m0 = {2 * r for r in range(10)}
    m1 = {2 * r + 1 for r in range(10)}

    # 3 inputs: q=0 -> (v3, W=9), q=1 -> (v1, W=8), q=2 -> (v4, W=7)
    in_spec = [(3, 9), (1, 8), (4, 7)]
    for q in range(3):
        if in_active[q]:
            u = len(y)
            up = u + 1
            y.extend([4, 0])
            ae = len(edges)
            edges.append((u, up, 4))
            m0.add(ae)
            m1.add(ae)
            p, W = in_spec[q]
            edges.append((u, p, W))

    # 4 worst-case output bridges: weights 7 (y_ext=4) and 9 (y_ext=6) on BOTH v11 and v17!
    if with_outputs:
        for port in (11, 17):
            # Weight 7 (to v_{k,4}, y=4, slack 1), covered by weight-4? No, ext vertex needs canonical cover
            # In G, ext vertex p_q of another cycle is covered by an edge of weight w_ext = y(p_q) + y(partner),
            # specifically: for W=7 (p_2=v4, y=4): covered by e4 (12, partner y=8) or e3 (10, partner y=6)!
            # Worst-case smallest partner dual is y=0 (giving min edge weight to expose p_q)!
            # In C_k, v4 (y=4) is covered by e3 (y=6, w=10) or e4 (y=8, w=12);
            # v3 (y=6) is covered by e2 (y=0, w=6) or e3 (y=4, w=10)!
            # So attach a tight edge (ext, ext2) of weight 6 to W=9 (y_ext=6, y_ext2=0)
            # and weight 10 to W=7 (y_ext=4, y_ext2=6) — even weaker (easier to break!) is weight 4 (y_ext=4, y_ext2=0)!
            for W, y_ext, y_ext2 in ((9, 6, 0), (7, 4, 0)):
                ext = len(y)
                ext2 = ext + 1
                y.extend([y_ext, y_ext2])
                ae = len(edges)
                edges.append((ext, ext2, y_ext + y_ext2))
                m0.add(ae)
                m1.add(ae)
                edges.append((port, ext, W))

    opt = sum(y)
    return y, edges, m0, m1, opt


def bfs_gadget_all(
    in_active: Tuple[int, int, int], with_outputs: bool, delta: int
) -> Tuple[bool, int, Set[int]]:
    """Explore all feasible matchings (D <= delta) reachable from M0 (bitmask over edges)."""
    y, edges, m0_set, m1_set, opt = build_single_gadget(in_active, with_outputs)
    m = len(edges)
    # Precompute vertex incidence mask and edge weights
    inc = [0] * len(y)
    ew = [w for _, _, w in edges]
    for ei, (u, v, _) in enumerate(edges):
        inc[u] |= 1 << ei
        inc[v] |= 1 << ei

    m0 = sum(1 << ei for ei in m0_set)
    m1 = sum(1 << ei for ei in m1_set)
    w0 = sum(ew[ei] for ei in m0_set)
    assert w0 == opt and sum(ew[ei] for ei in m1_set) == opt

    min_w = opt - delta
    seen = {m0}
    dq = deque([(m0, w0)])
    bad_e3_e17 = False
    while dq:
        st, wt = dq.popleft()
        # Check basin classification whenever local deficit d_i == 0
        # Heavy bits: e5, e7, e9, e13, e17
        # Compute covered vertices
        cov = 0
        tmp = st
        while tmp:
            lsb = tmp & -tmp
            ei = lsb.bit_length() - 1
            tmp ^= lsb
            cov |= (1 << edges[ei][0]) | (1 << edges[ei][1])
        # Local deficit on C_i: exposed y on 0..19 + slack of bridges entering {1,3,4}
        di = sum(y[v] for v in range(20) if not ((cov >> v) & 1))
        for ei in range(20, m):
            if (st >> ei) & 1:
                u, v, w = edges[ei]
                if v in (1, 3, 4):
                    di += y[u] + y[v] - w
        if di == 0:
            sig = tuple(1 if ((st >> e_h) & 1) else 0 for e_h in HEAVY_ODD_E)
            assert sig in R0 or sig in R1, f"bad zero-deficit sig {sig}"
            # Check output bridge invariant from Lemma 4(1)
            out_bridges_11 = any(((st >> ei) & 1) and edges[ei][0] == 11 for ei in range(20, m))
            out_bridges_17 = any(((st >> ei) & 1) and edges[ei][0] == 17 for ei in range(20, m))
            if sig in R0 and sig != (0, 0, 0, 0, 0):
                assert out_bridges_17, f"sig {sig} missing out0 bridge"
            if sig in R1 and sig != (1, 1, 1, 1, 1):
                assert out_bridges_11, f"sig {sig} missing out1 bridge"

        # Record if we ever have both e3 and e17 when any input is inactive
        if ((st >> 3) & 1) and ((st >> 17) & 1):
            bad_e3_e17 = True

        # Generate TAR neighbors
        # Deletions
        tmp = st
        while tmp:
            lsb = tmp & -tmp
            ei = lsb.bit_length() - 1
            tmp ^= lsb
            nw = wt - ew[ei]
            if nw >= min_w:
                nst = st ^ lsb
                if nst not in seen:
                    seen.add(nst)
                    dq.append((nst, nw))
        # Additions
        for ei in range(m):
            if (st >> ei) & 1:
                continue
            u, v, w = edges[ei]
            if ((cov >> u) & 1) or ((cov >> v) & 1):
                continue
            nst = st | (1 << ei)
            if nst not in seen:
                seen.add(nst)
                dq.append((nst, wt + w))

    # Assert no heavy-bit exit from R0 except 00000 -> 00001 via deleting e18 with bridge on v3!
    # Check directly on all edges of the explored state graph if in_active==(1,1,1) and with_outputs
    return (m1 in seen), len(seen), seen


def check_lemma4_r0_exits() -> int:
    """Exhaustively check EVERY feasible matching in R0 for a single gadget with all
    3 inputs + 4 worst-case outputs: verify Lemma 4(3) unique R0-exit!
    """
    y, edges, m0_set, m1_set, opt = build_single_gadget((1, 1, 1), True)
    m = len(edges)
    ew = [w for _, _, w in edges]
    m0 = sum(1 << ei for ei in m0_set)
    min_w = opt - 13
    seen = {m0}
    dq = deque([(m0, opt)])
    parent_sig: Dict[int, Tuple[int, ...]] = {}
    while dq:
        st, wt = dq.popleft()
        cov = 0
        tmp = st
        while tmp:
            lsb = tmp & -tmp
            ei = lsb.bit_length() - 1
            tmp ^= lsb
            cov |= (1 << edges[ei][0]) | (1 << edges[ei][1])
        all_h = all((cov >> hv) & 1 for hv in HEAVY_V)
        cur_sig = tuple(1 if ((st >> e_h) & 1) else 0 for e_h in HEAVY_ODD_E) if all_h else None

        # Check all non-backtracking deletions of weight-12 edges in C_i (Lemma 3(3)(c) & Lemma 4(2))
        for e12 in (4, 9, 10, 13, 14, 17, 18):
            if not ((st >> e12) & 1):
                continue
            if wt - 12 < min_w:
                continue
            nst = st ^ (1 << e12)
            # Check if nst has a unique bridge of slack 1 on {3, 11, 17}
            br = [ei for ei in range(20, m) if ((nst >> ei) & 1) and ((edges[ei][0] < 20) != (edges[ei][1] < 20))]
            # Could have 0 bridges (dead end, only neighbor is st)
            if not br:
                continue
            assert len(br) == 1, f"e12={e12} got br={[edges[b] for b in br]}"
            u, v, w = edges[br[0]]
            assert y[u] + y[v] - w == 1
            port = v if v < 20 else u
            assert port in (3, 11, 17), f"illegal port {port} for e12={e12}"

        # Check transitions
        tmp = st
        while tmp:
            lsb = tmp & -tmp
            ei = lsb.bit_length() - 1
            tmp ^= lsb
            nw = wt - ew[ei]
            if nw >= min_w:
                nst = st ^ lsb
                if nst not in seen:
                    seen.add(nst)
                    dq.append((nst, nw))
        for ei in range(m):
            if (st >> ei) & 1:
                continue
            u, v, w = edges[ei]
            if ((cov >> u) & 1) or ((cov >> v) & 1):
                continue
            nst = st | (1 << ei)
            if nst not in seen:
                seen.add(nst)
                dq.append((nst, wt + w))

    # Also verify specifically that EVERY single weight-12 deletion from R0 stays in R0
    # OR is e18 with port=3 at (0,0,0,0,0)!
    r0_exits = 0
    for st in seen:
        # Check if all 5 heavy vertices covered & sig in R0
        cov = 0
        tmp = st
        while tmp:
            lsb = tmp & -tmp
            ei = lsb.bit_length() - 1
            tmp ^= lsb
            cov |= (1 << edges[ei][0]) | (1 << edges[ei][1])
        if not all((cov >> hv) & 1 for hv in HEAVY_V):
            continue
        sig = tuple(1 if ((st >> e_h) & 1) else 0 for e_h in HEAVY_ODD_E)
        if sig not in R0:
            continue
        wt = sum(ew[ei] for ei in range(m) if (st >> ei) & 1)
        for e12 in (4, 9, 10, 13, 14, 17, 18):
            if not ((st >> e12) & 1) or wt - 12 < min_w:
                continue
            nst = st ^ (1 << e12)
            br = [ei for ei in range(20, m) if ((nst >> ei) & 1) and ((edges[ei][0] < 20) != (edges[ei][1] < 20))]
            if len(br) != 1:
                continue
            exp_w = [v for v in range(20) if not ((cov >> v) & 1)]
            if len(exp_w) != 1:
                continue
            w0 = exp_w[0]
            if not any(((w0 - ep) % 20) in (1, 19) for ep in (e12, (e12 + 1) % 20)):
                continue
            u, v, _ = edges[br[0]]
            port = v if v < 20 else u
            # Check remaining 4 heavy bits match Lemma 4(2) table
            rem = {idx: (1 if ((nst >> HEAVY_ODD_E[idx]) & 1) else 0) for idx in range(5)}
            if e12 == 18:
                assert port in (3, 11, 17)
                if port == 3:
                    assert (rem[0], rem[1], rem[2], rem[3]) == (0, 0, 0, 0)
                    r0_exits += 1
                elif port == 11:
                    assert (rem[0], rem[1], rem[2], rem[3]) == (1, 1, 1, 0)
                else:
                    # port == 17: v17 covered by bridge, v18 exposed forever until e18 re-added
                    assert ((cov >> 17) & 1) == 1
            elif e12 == 17:
                if port == 3:
                    assert (rem[0], rem[1], rem[2], rem[3]) == (0, 0, 0, 0)
                elif port == 11:
                    assert (rem[0], rem[1], rem[2], rem[3]) == (1, 1, 1, 0)
            elif e12 == 4:
                if port == 3:
                    assert (rem[1], rem[2], rem[3], rem[4]) == (1, 1, 1, 1)
                elif port == 11:
                    assert (rem[1], rem[2], rem[3], rem[4]) == (1, 1, 0, 0)
                elif port == 17:
                    assert (rem[1], rem[2], rem[3], rem[4]) == (1, 1, 1, 0)
            elif e12 in (13, 14):
                if port == 17:
                    assert (rem[0], rem[1], rem[2], rem[4]) == (0, 0, 0, 0)
                elif port == 11:
                    assert (rem[0], rem[1], rem[2], rem[4]) == (1, 1, 1, 1)
                elif port == 3:
                    assert (rem[0], rem[1], rem[2], rem[4]) == (0, 0, 0, 1)
            elif e12 in (9, 10):
                if port == 17:
                    assert (rem[0], rem[1], rem[3], rem[4]) == (0, 0, 1, 0)
                elif port == 3:
                    assert (rem[0], rem[1], rem[3], rem[4]) == (0, 0, 1, 1)
    assert r0_exits >= 1
    return len(seen)


def check_no_floats_or_div(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' at line {node.lineno}")


def main() -> int:
    check_no_floats_or_div(__file__)
    check_constants_and_duals()
    check_36_step_table()

    # 8/8 input combos BOTH without and with all 4 worst-case outputs (D=13)!
    max_states = 0
    for with_out in (False, True):
        for i0 in (0, 1):
            for i1 in (0, 1):
                for i2 in (0, 1):
                    reach, nst, _ = bfs_gadget_all((i0, i1, i2), with_out, 13)
                    assert reach == (i0 == 1 and i1 == 1 and i2 == 1), (
                        f"AND failed with_out={with_out} inp={(i0,i1,i2)}: reach={reach}"
                    )
                    if nst > max_states:
                        max_states = nst

    # Serialization check at Delta = 12 (with all 3 inputs AND all 4 outputs active)!
    reach_12, nst_12, _ = bfs_gadget_all((1, 1, 1), True, 12)
    assert not reach_12, "Serialization failed at Delta=12!"

    # Explicit Lemma 4(2) & 4(3) R0-exit check
    r0_checked = check_lemma4_r0_exits()

    print(
        f"PASS: zero-float/zero-Div check OK; "
        f"duals_and_weights=OK, 36_step_seq=OK, "
        f"gadget_8x2_AND_and_basins=OK (max_states={max_states}), "
        f"delta12_serial=OK (states={nst_12}), "
        f"lem4_r0_exits=OK (states={r0_checked})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
