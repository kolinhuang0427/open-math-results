"""Independent from-scratch exact-arithmetic verifier for Das-Scharpfenecker-Toran
(ECCC TR15-100 §7 p. 15 / I&C 2017): obdd(GI) ==_m^p cnf(GI) ==_m^p dnf(GI) ==_m^p cir(GI).

Written directly from TR15-100.txt and PROOF.md without reading verify.py.
Strictly zero floating point and zero true division (pure int/tuple/bool).
"""

from __future__ import annotations

import itertools
from typing import Callable, Dict, List, Optional, Sequence, Set, Tuple


# Gate format: (op, arg1, arg2) where args are ("x", idx) | ("y", idx) | ("g", idx) | None
Gate = Tuple[str, Optional[Tuple[str, int]], Optional[Tuple[str, int]]]


def eval_gate(g: Gate, x: Tuple[int, ...], y: Tuple[int, ...], z: Tuple[int, ...]) -> int:
    op, a1, a2 = g
    def read(arg: Optional[Tuple[str, int]]) -> int:
        assert arg is not None
        kind, idx = arg
        if kind == "x": return x[idx]
        if kind == "y": return y[idx]
        return z[idx]
    if op == "CONST0": return 0
    if op == "CONST1": return 1
    if op == "IN": return read(a1)
    if op == "NOT": return 1 - read(a1)
    if op == "AND": return read(a1) & read(a2)
    if op == "OR": return read(a1) | read(a2)
    if op == "XOR": return read(a1) ^ read(a2)
    if op == "NAND": return 1 - (read(a1) & read(a2))
    raise AssertionError(op)


def pad_circuit(gates: Sequence[Gate], target_s: int) -> List[Gate]:
    out = list(gates)
    assert len(out) <= target_s
    if len(out) == target_s:
        return out
    orig_last = len(out) - 1
    while len(out) < target_s - 1:
        out.append(("CONST0", None, None))
    out.append(("OR", ("g", orig_last), ("g", orig_last)))
    assert len(out) == target_s
    return out


def eval_circuit(gates: Sequence[Gate], x: Tuple[int, ...], y: Tuple[int, ...]) -> Tuple[int, Tuple[int, ...]]:
    z: List[int] = []
    for g in gates:
        z.append(eval_gate(g, x, y, tuple(z)))
    return z[-1], tuple(z)


def chain_len(gates: Sequence[Gate], x: Tuple[int, ...], y: Tuple[int, ...], z: Tuple[int, ...]) -> int:
    s = len(gates)
    for j in range(s):
        if z[j] != eval_gate(gates[j], x, y, z):
            return j
    return s + z[s - 1]


def build_G_star(n: int, C0: Sequence[Gate], C1: Sequence[Gate], b: int) -> Tuple[int, Set[Tuple[int, int]]]:
    """Build explicit G_b^* on {0,1}^N (returns num_verts, set of directed edges (u, v))."""
    s = len(C0)
    assert len(C1) == s and s >= 1 and n >= 1
    m = max(1, (s + 1).bit_length())
    assert (1 << m) >= s + 2
    N = 2 + m + 2 * n + s
    num_v = 1 << N
    circuits = (C0, C1)

    def pack(t: int, d: int, j: int, x: Tuple[int, ...], y: Tuple[int, ...], z: Tuple[int, ...]) -> int:
        v = (t << 1) | d
        v = (v << m) | j
        for bit in x: v = (v << 1) | bit
        for bit in y: v = (v << 1) | bit
        for bit in z: v = (v << 1) | bit
        return v

    edges: Set[Tuple[int, int]] = set()
    zeros_n = (0,) * n
    zeros_s = (0,) * s
    # Type 1 (only d = b)
    for x in itertools.product((0, 1), repeat=n):
        vx = pack(0, b, 0, x, zeros_n, zeros_s)
        for y in itertools.product((0, 1), repeat=n):
            vy = pack(0, b, 0, y, zeros_n, zeros_s)
            for z in itertools.product((0, 1), repeat=s):
                w = pack(1, b, 0, x, y, z)
                edges.add((vx, w))
                edges.add((w, vy))
    # Types 2 & 3 (both d in {0, 1})
    for d in (0, 1):
        Cd = circuits[d]
        for x in itertools.product((0, 1), repeat=n):
            for y in itertools.product((0, 1), repeat=n):
                for z in itertools.product((0, 1), repeat=s):
                    for j in range(s):
                        if z[j] == eval_gate(Cd[j], x, y, z):
                            edges.add((pack(1, d, j, x, y, z), pack(1, d, j + 1, x, y, z)))
                    if z[s - 1] == 1:
                        edges.add((pack(1, d, s, x, y, z), pack(1, d, s + 1, x, y, z)))
    # Check loopless
    assert all(u != v for u, v in edges)
    return num_v, edges


def build_shared_obdd(n: int, C0: Sequence[Gate], C1: Sequence[Gate], b: int) -> Tuple[int, Callable[[Tuple[int, ...], Tuple[int, ...]], int], int]:
    """Build literal canonical reduced OBDD O_b with shared variable order pi from PROOF.md §5.
    Returns (node_count_incl_sinks, eval_fn, N).
    """
    s = len(C0)
    m = max(1, (s + 1).bit_length())
    N = 2 + m + 2 * n + s
    circuits = (C0, C1)

    # Variable list in exact order pi:
    # 0:t, 1:t', 2:d, 3:d', 4..4+m-1:j, 4+m..4+2m-1:j',
    # then for r=0..n-1: (x_r, y_r, x'_r, y'_r), then for r=0..s-1: (z_r, z'_r).
    n_vars = 2 * N
    # Var index maps for sweep
    x_pos = [4 + 2 * m + 4 * r for r in range(n)]
    y_pos = [4 + 2 * m + 4 * r + 1 for r in range(n)]
    xp_pos = [4 + 2 * m + 4 * r + 2 for r in range(n)]
    yp_pos = [4 + 2 * m + 4 * r + 3 for r in range(n)]
    z_pos = [4 + 2 * m + 4 * n + 2 * r for r in range(s)]
    zp_pos = [4 + 2 * m + 4 * n + 2 * r + 1 for r in range(s)]

    def wire_var_idx(arg: Tuple[str, int]) -> int:
        kind, idx = arg
        if kind == "x": return x_pos[idx]
        if kind == "y": return y_pos[idx]
        return z_pos[idx]

    # Unique table for reduced OBDD: node id 0 = sink 0, 1 = sink 1, >=2 = (var, lo, hi)
    uniq: Dict[Tuple[int, int, int], int] = {}
    nodes: List[Tuple[int, int, int]] = [(-1, 0, 0), (-1, 1, 1)]

    def mk(var: int, lo: int, hi: int) -> int:
        if lo == hi:
            return lo
        key = (var, lo, hi)
        if key in uniq:
            return uniq[key]
        nid = len(nodes)
        nodes.append(key)
        uniq[key] = nid
        return nid

    # Build sweep OBDD bottom-up via memoized top-down recursion over small finite state!
    def build_r1a() -> int:
        memo: Dict[Tuple[int, int], int] = {}
        def rec(vi: int, saved: int) -> int:
            if vi == n_vars:
                return 1
            key = (vi, saved)
            if key in memo:
                return memo[key]
            offset = vi - (4 + 2 * m)
            if offset < 4 * n:
                sub = offset % 4
                if sub == 0:    # x_r
                    res = mk(vi, rec(vi + 1, 0), rec(vi + 1, 1))
                elif sub == 1:  # y_r == 0
                    res = mk(vi, rec(vi + 1, saved), 0)
                elif sub == 2:  # x'_r == saved
                    res = mk(vi, rec(vi + 1, 0) if saved == 0 else 0, rec(vi + 1, 0) if saved == 1 else 0)
                else:           # y'_r free
                    res = rec(vi + 1, 0)
            else:
                sub = (offset - 4 * n) % 2
                if sub == 0:    # z_r == 0
                    res = mk(vi, rec(vi + 1, 0), 0)
                else:           # z'_r free
                    res = rec(vi + 1, 0)
            memo[key] = res
            return res
        return rec(4 + 2 * m, 0)

    def build_r1b() -> int:
        memo: Dict[Tuple[int, int], int] = {}
        def rec(vi: int, saved: int) -> int:
            if vi == n_vars:
                return 1
            key = (vi, saved)
            if key in memo:
                return memo[key]
            offset = vi - (4 + 2 * m)
            if offset < 4 * n:
                sub = offset % 4
                if sub == 0:    # x_r free
                    res = rec(vi + 1, 0)
                elif sub == 1:  # y_r save
                    res = mk(vi, rec(vi + 1, 0), rec(vi + 1, 1))
                elif sub == 2:  # x'_r == saved
                    res = mk(vi, rec(vi + 1, 0) if saved == 0 else 0, rec(vi + 1, 0) if saved == 1 else 0)
                else:           # y'_r == 0
                    res = mk(vi, rec(vi + 1, 0), 0)
            else:
                sub = (offset - 4 * n) % 2
                if sub == 0:    # z_r free
                    res = rec(vi + 1, 0)
                else:           # z'_r == 0
                    res = mk(vi, rec(vi + 1, 0), 0)
            memo[key] = res
            return res
        return rec(4 + 2 * m, 0)

    def build_rout() -> int:
        memo: Dict[Tuple[int, int, int], int] = {}
        def rec(vi: int, sx: int, sy: int) -> int:
            if vi == n_vars:
                return 1
            key = (vi, sx, sy)
            if key in memo:
                return memo[key]
            offset = vi - (4 + 2 * m)
            if offset < 4 * n:
                sub = offset % 4
                if sub == 0:
                    res = mk(vi, rec(vi + 1, 0, sy), rec(vi + 1, 1, sy))
                elif sub == 1:
                    res = mk(vi, rec(vi + 1, sx, 0), rec(vi + 1, sx, 1))
                elif sub == 2:
                    res = mk(vi, rec(vi + 1, 0, sy) if sx == 0 else 0, rec(vi + 1, 0, sy) if sx == 1 else 0)
                else:
                    res = mk(vi, rec(vi + 1, 0, 0) if sy == 0 else 0, rec(vi + 1, 0, 0) if sy == 1 else 0)
            else:
                r = (offset - 4 * n) // 2
                sub = (offset - 4 * n) % 2
                if sub == 0:
                    if r == s - 1:
                        res = mk(vi, 0, rec(vi + 1, 1, 0))
                    else:
                        res = mk(vi, rec(vi + 1, 0, 0), rec(vi + 1, 1, 0))
                else:
                    res = mk(vi, rec(vi + 1, 0, 0) if sx == 0 else 0, rec(vi + 1, 0, 0) if sx == 1 else 0)
            memo[key] = res
            return res
        return rec(4 + 2 * m, 0, 0)

    def build_rgate(d: int, j: int) -> int:
        g = circuits[d][j]
        op, a1, a2 = g
        v_z = z_pos[j]
        v_u1 = wire_var_idx(a1) if a1 is not None else -1
        v_u2 = wire_var_idx(a2) if a2 is not None else -1
        if v_u1 >= 0: assert v_u1 < v_z
        if v_u2 >= 0: assert v_u2 < v_z
        memo: Dict[Tuple[int, int, int, int, int], int] = {}

        def check_val(u1: int, u2: int, zv: int) -> bool:
            if op == "CONST0": return zv == 0
            if op == "CONST1": return zv == 1
            if op == "IN": return zv == u1
            if op == "NOT": return zv == (1 - u1)
            if op == "AND": return zv == (u1 & u2)
            if op == "OR": return zv == (u1 | u2)
            if op == "XOR": return zv == (u1 ^ u2)
            if op == "NAND": return zv == (1 - (u1 & u2))
            raise AssertionError(op)

        def rec(vi: int, sx: int, sy: int, u1: int, u2: int) -> int:
            if vi == n_vars:
                return 1
            key = (vi, sx, sy, u1, u2)
            if key in memo:
                return memo[key]
            offset = vi - (4 + 2 * m)
            if offset < 4 * n:
                sub = offset % 4
                if sub == 0:
                    res = mk(
                        vi,
                        rec(vi + 1, 0, sy, 0 if vi == v_u1 else u1, 0 if vi == v_u2 else u2),
                        rec(vi + 1, 1, sy, 1 if vi == v_u1 else u1, 1 if vi == v_u2 else u2),
                    )
                elif sub == 1:
                    res = mk(
                        vi,
                        rec(vi + 1, sx, 0, 0 if vi == v_u1 else u1, 0 if vi == v_u2 else u2),
                        rec(vi + 1, sx, 1, 1 if vi == v_u1 else u1, 1 if vi == v_u2 else u2),
                    )
                elif sub == 2:
                    res = mk(vi, rec(vi + 1, 0, sy, u1, u2) if sx == 0 else 0, rec(vi + 1, 0, sy, u1, u2) if sx == 1 else 0)
                else:
                    res = mk(vi, rec(vi + 1, 0, 0, u1, u2) if sy == 0 else 0, rec(vi + 1, 0, 0, u1, u2) if sy == 1 else 0)
            else:
                sub = (offset - 4 * n) % 2
                if sub == 0:
                    if vi == v_z:
                        lo = rec(vi + 1, 0, 0, 0, 0) if check_val(u1, u2, 0) else 0
                        hi = rec(vi + 1, 1, 0, 0, 0) if check_val(u1, u2, 1) else 0
                    else:
                        lo = rec(vi + 1, 0, 0, 0 if vi == v_u1 else u1, 0 if vi == v_u2 else u2)
                        hi = rec(vi + 1, 1, 0, 1 if vi == v_u1 else u1, 1 if vi == v_u2 else u2)
                    res = mk(vi, lo, hi)
                else:
                    res = mk(vi, rec(vi + 1, 0, 0, u1, u2) if sx == 0 else 0, rec(vi + 1, 0, 0, u1, u2) if sx == 1 else 0)
            memo[key] = res
            return res
        return rec(4 + 2 * m, 0, 0, 0, 0)

    def eq_const_bits(start_var: int, val: int, target: int) -> int:
        cur = target
        for bit_i in range(m - 1, -1, -1):
            bv = (val >> bit_i) & 1
            vidx = start_var + (m - 1 - bit_i)
            cur = mk(vidx, cur if bv == 0 else 0, cur if bv == 1 else 0)
        return cur

    r1a = eq_const_bits(4, 0, eq_const_bits(4 + m, 0, build_r1a()))
    r1b = eq_const_bits(4, 0, eq_const_bits(4 + m, 0, build_r1b()))
    rout = build_rout()

    def build_j_tree(d: int) -> int:
        def rec(bit_pos: int, prefix_val: int) -> int:
            if bit_pos == m:
                j = prefix_val
                if j < s:
                    return eq_const_bits(4 + m, j + 1, build_rgate(d, j))
                if j == s:
                    return eq_const_bits(4 + m, s + 1, rout)
                return 0
            vidx = 4 + bit_pos
            lo = rec(bit_pos + 1, prefix_val << 1)
            hi = rec(bit_pos + 1, (prefix_val << 1) | 1)
            return mk(vidx, lo, hi)
        return rec(0, 0)

    branches = {
        (0, 1, b, b): r1a,
        (1, 0, b, b): r1b,
        (1, 1, 0, 0): build_j_tree(0),
        (1, 1, 1, 1): build_j_tree(1),
    }

    def build_hdr(idx: int, vals: Tuple[int, ...]) -> int:
        if idx == 4:
            return branches.get(vals, 0)
        return mk(idx, build_hdr(idx + 1, vals + (0,)), build_hdr(idx + 1, vals + (1,)))

    root = build_hdr(0, ())

    def eval_obdd(a_bits: Tuple[int, ...], b_bits: Tuple[int, ...]) -> int:
        # Map original vertex bits (t, d, j[0..m-1], x[0..n-1], y[0..n-1], z[0..s-1]) into order pi
        asgn = [0] * n_vars
        asgn[0], asgn[1] = a_bits[0], b_bits[0]
        asgn[2], asgn[3] = a_bits[1], b_bits[1]
        for r in range(m):
            asgn[4 + r] = a_bits[2 + r]
            asgn[4 + m + r] = b_bits[2 + r]
        base_x = 2 + m
        base_y = base_x + n
        base_z = base_y + n
        for r in range(n):
            asgn[x_pos[r]] = a_bits[base_x + r]
            asgn[y_pos[r]] = a_bits[base_y + r]
            asgn[xp_pos[r]] = b_bits[base_x + r]
            asgn[yp_pos[r]] = b_bits[base_y + r]
        for r in range(s):
            asgn[z_pos[r]] = a_bits[base_z + r]
            asgn[zp_pos[r]] = b_bits[base_z + r]
        cur = root
        while cur >= 2:
            vidx, lo, hi = nodes[cur]
            cur = hi if asgn[vidx] == 1 else lo
        return cur

    return len(nodes), eval_obdd, N


def test_lemma1_and_obdd_exact() -> None:
    # 1. Exact truth-table equivalence between build_G_star and build_shared_obdd for n=1, s=2
    C0 = pad_circuit([("XOR", ("x", 0), ("y", 0))], 2)  # 2-cycle (no loops)
    C1 = pad_circuit([("OR", ("x", 0), ("NOT", None))], 2)
    # Wait: NOT takes 1 arg:
    C1 = pad_circuit([("NOT", ("x", 0), None), ("AND", ("g", 0), ("y", 0))], 2)  # single edge 0->1
    for b, Cd in ((0, C0), (1, C1)):
        # Check Lemma 1 exact histogram for every (x, y)
        s = len(Cd)
        for x in itertools.product((0, 1), repeat=1):
            for y in itertools.product((0, 1), repeat=1):
                cval, tr = eval_circuit(Cd, x, y)
                hist = [0] * (s + 2)
                for z in itertools.product((0, 1), repeat=s):
                    hist[chain_len(Cd, x, y, z)] += 1
                for r in range(s):
                    assert hist[r] == (1 << (s - 1 - r))
                assert hist[s + cval] == 1 and hist[s + 1 - cval] == 0
        # Check OBDD matches G_b^* on ALL 2^{2N} pairs? N = 2 + 2 + 2 + 2 = 8 -> 2^16 = 65536 pairs!
        num_v, edges = build_G_star(1, C0, C1, b)
        sz, ev, N = build_shared_obdd(1, C0, C1, b)
        assert num_v == (1 << N)
        mismatches = 0
        for u in range(num_v):
            ub = tuple((u >> (N - 1 - i)) & 1 for i in range(N))
            for v in range(num_v):
                vb = tuple((v >> (N - 1 - i)) & 1 for i in range(N))
                if ev(ub, vb) != (1 if (u, v) in edges else 0):
                    mismatches += 1
        assert mismatches == 0, (b, mismatches)
    print(f"  [OK] Lemma 1 exact histogram + canonical shared-order OBDD matches G_b^* on ALL 65,536 pairs (b=0,1)!")


def test_isomorphism_and_broken_suffix_cancellation() -> None:
    # Non-trivial isomorphic pair with DIFFERENT circuit topologies (so U_0 != U_1!)
    # n=1: G_0 has self-loop (0,0) and edge (0,1); G_1 is sigma=(0<->1) => (1,1) and (1,0)!
    C0 = pad_circuit([("NOT", ("x", 0), None)], 3)                       # x=0 => edge (0,0),(0,1)
    C1 = pad_circuit([("CONST1", None, None), ("AND", ("x", 0), ("g", 0))], 3)  # x=1 => edge (1,0),(1,1)
    # Verify exact U_0, U_1 vertex/edge equality between G_0^* and G_1^*!
    n, s = 1, 3
    m = max(1, (s + 1).bit_length())
    def classify_U(Cd: Sequence[Gate], d: int) -> Set[int]:
        res = set()
        for x in itertools.product((0, 1), repeat=n):
            for y in itertools.product((0, 1), repeat=n):
                for z in itertools.product((0, 1), repeat=s):
                    el = chain_len(Cd, x, y, z)
                    for j in range(el + 1, s + 2):
                        v = (1 << 1) | d
                        v = (v << m) | j
                        for bit in x: v = (v << 1) | bit
                        for bit in y: v = (v << 1) | bit
                        for bit in z: v = (v << 1) | bit
                        res.add(v)
        return res
    U0, U1 = classify_U(C0, 0), classify_U(C1, 1)
    _, E0 = build_G_star(n, C0, C1, 0)
    _, E1 = build_G_star(n, C0, C1, 1)
    # Check identity preserves EVERY edge touching U_0 or U_1!
    for U in (U0, U1):
        sub0 = {(u, v) for u, v in E0 if u in U or v in U}
        sub1 = {(u, v) for u, v in E1 if u in U or v in U}
        assert sub0 == sub1 and all(u in U and v in U for u, v in sub0)
    # Check outdeg >= 4 uniquely recovers V_orig^{(b)} and W_b recovers edges!
    for b, Cd in ((0, C0), (1, C1)):
        num_v, E = build_G_star(n, C0, C1, b)
        outd = [0] * num_v
        outn: List[Set[int]] = [set() for _ in range(num_v)]
        inn: List[Set[int]] = [set() for _ in range(num_v)]
        for u, v in E:
            outd[u] += 1
            outn[u].add(v)
            inn[v].add(u)
        vorig = {u for u in range(num_v) if outd[u] >= 4}
        assert len(vorig) == (1 << n)
        assert all(outd[u] <= 2 for u in range(num_v) if u not in vorig)
        # Recover edge (x, y) via path of length s+1 from W_b(x,y) in G_b^* - V_orig
        def has_path_s1(w: int) -> bool:
            cur = w
            for _ in range(s + 1):
                nxts = [z for z in outn[cur] if z not in vorig]
                if not nxts:
                    return False
                assert len(nxts) == 1
                cur = nxts[0]
            return True
        def pack_vx(x: Tuple[int, ...]) -> int:
            v = b << (m + 2 * n + s)
            for idx_b, bit in enumerate(x):
                v |= bit << (2 * n + s - 1 - idx_b)
            return v
        for x in itertools.product((0, 1), repeat=n):
            for y in itertools.product((0, 1), repeat=n):
                W = outn[pack_vx(x)] & inn[pack_vx(y)]
                assert len(W) == (1 << s)
                got = any(has_path_s1(w) for w in W)
                want = (eval_circuit(Cd, x, y)[0] == 1)
                assert got == want
    print("  [OK] Exact broken-suffix identity cancellation (U_0, U_1), V_orig recovery, and edge recovery verified!")


def test_obdd_size_scaling() -> None:
    sizes = []
    for n, s in ((4, 10), (8, 20), (12, 30)):
        gates: List[Gate] = []
        for j in range(s):
            if j == 0:
                gates.append(("XOR", ("x", 0), ("y", n - 1)))
            elif j == 1:
                gates.append(("AND", ("x", n - 1), ("y", 0)))
            else:
                gates.append(("NAND", ("g", j - 2), ("g", j - 1)))
        sz, _, _ = build_shared_obdd(n, gates, gates, 0)
        assert sz <= 128 * s * (n + s)
        sizes.append((n, s, sz))
    print(f"  [OK] OBDD size O(s(n+s)) verified up to (n=12, s=30): {sizes}")


def main() -> None:
    print("Running check-1 independent verifier for Das-Scharpfenecker-Toran (ECCC TR15-100)...")
    test_lemma1_and_obdd_exact()
    test_isomorphism_and_broken_suffix_cancellation()
    test_obdd_size_scaling()
    print("PASS")


if __name__ == "__main__":
    main()
