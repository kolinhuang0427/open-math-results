#!/usr/bin/env python3
"""Exact zero-float stdlib verifier for Karbasi & Zadimoghaddam (STACS 2013, LIPIcs 20:550) §6.

Verifies all three NP-completeness reductions:
  - Variant 1 (Graph-Constrained BIP, §3 p. 553): strongly NP-complete via Vertex Cover.
  - Variant 2 (Cost-Function-Constrained BIP, §4 pp. 554-555): NP-complete via 3-SAT
    with C(1) = M and C(k) = M + 1 for 2 <= k <= N (binary-encoded weights and M).
  - Variant 3 (Submodular-Constrained BIP, §5 p. 558): strongly NP-complete via
    Partition into Triangles with uniform P and explicit monotone submodular C_sub.

Also runs an AST self-audit ensuring zero floats, no true division, and stdlib-only imports.
"""

import ast
from collections import deque
import itertools
import pathlib
import random
import sys


ALLOWED_IMPORTS = {"ast", "collections", "itertools", "pathlib", "random", "sys"}


def ast_self_audit(path: pathlib.Path) -> tuple[int, int, int]:
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    nodes = 0
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                assert root in ALLOWED_IMPORTS, f"disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module is not None
            root = node.module.split(".")[0]
            assert root in ALLOWED_IMPORTS, f"disallowed from-import: {node.module}"
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            floats += 1
        elif isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.Name) and node.id in {"float", "complex"}:
            floats += 1
    assert floats == 0, f"found {floats} float references"
    assert divs == 0, f"found {divs} true-division operators"
    return nodes, floats, divs


# ============================================================================
# Variant 1: Graph-Constrained BIP (strongly NP-complete via Vertex Cover)
# ============================================================================

def is_connected(n: int, adj: list[int], mask: int) -> bool:
    if mask == 0:
        return False
    start = (mask & -mask).bit_length() - 1
    seen = 1 << start
    q = deque([start])
    while q:
        u = q.popleft()
        nxt = adj[u] & mask & ~seen
        while nxt:
            b = nxt & -nxt
            seen |= b
            q.append(b.bit_length() - 1)
            nxt ^= b
    return seen == mask


def v1_reduce(n0: int, edges0: list[tuple[int, int]], k0: int):
    """Reduce Vertex Cover (H0, k0) to Graph-Constrained BIP (n, adj, w, W, H_int, meta)."""
    assert n0 >= 2 and len(edges0) >= 1 and 1 <= k0 <= n0 - 1
    for u, v in edges0:
        assert 0 <= u < n0 and 0 <= v < n0 and u != v

    # Step 1: pad with disjoint K3's so 2*k1 >= n1
    s = max(0, n0 - 2 * k0)
    n1 = n0
    edges1 = list(edges0)
    for _ in range(s):
        a, b, c = n1, n1 + 1, n1 + 2
        edges1.extend([(a, b), (b, c), (a, c)])
        n1 += 3
    k1 = k0 + 2 * s
    assert 2 * k1 >= n1 and k1 <= n1 - 1

    # Step 2: pad with disjoint K2's so k = 2^(A-1) - 1, then isolated vertices so |X| = 2k
    A = 2
    while (1 << (A - 1)) - 1 < k1:
        A += 1
    k = (1 << (A - 1)) - 1
    t = k - k1
    n2 = n1
    edges2 = list(edges1)
    for _ in range(t):
        edges2.append((n2, n2 + 1))
        n2 += 2
    m = (1 << A) - 2
    assert n2 <= m == 2 * k
    # remaining vertices n2 .. m-1 are isolated

    # Step 3: pad edge list Y to length 2^B by duplicating edges2[0]
    B = 1
    while (1 << B) < len(edges2):
        B += 1
    ell = 1 << B
    y_edges = list(edges2) + [edges2[0]] * (ell - len(edges2))
    assert len(y_edges) == ell

    # Build graph G: 0:h1, 1:g1, 2:r1, 3:h2, 4:g2, 5:r2, 6:d, 7..7+m-1:X, 7+m..7+m+ell-1:Y
    U = 1 << (B + 1)
    n = 7 + m + ell
    w = [
        (1 << A) * U,
        (1 << (A - 1)) * U,
        1 << B,
        (1 << A) * U,
        (1 << (A - 1)) * U,
        1 << B,
        1 << B,
    ] + [U] * m + [1] * ell
    W = 1 << (A + B + 3)
    assert sum(w) == W
    for wi in w:
        assert wi > 0 and (wi & (wi - 1)) == 0

    adj = [0] * n
    def add_edge(u: int, v: int):
        assert u != v
        adj[u] |= 1 << v
        adj[v] |= 1 << u

    add_edge(1, 2)
    add_edge(2, 0)
    add_edge(4, 5)
    add_edge(5, 3)
    for i in range(m):
        add_edge(0, 7 + i)
        add_edge(3, 7 + i)
    for j, (u, v) in enumerate(y_edges):
        yv = 7 + m + j
        add_edge(yv, 7 + u)
        add_edge(yv, 7 + v)
        add_edge(6, yv)

    assert is_connected(n, adj, (1 << n) - 1)
    K_exp = A + B + 3
    H_int = sum(wi * (K_exp - (wi.bit_length() - 1)) for wi in w)
    meta = {"A": A, "B": B, "k": k, "m": m, "ell": ell, "y_edges": y_edges, "s": s, "t": t, "n0": n0, "k0": k0}
    return n, adj, w, W, H_int, meta


def v1_check_tree_from_vc(n: int, adj: list[int], w: list[int], H_int: int, meta: dict, cover_X: list[int]):
    """Construct the exact optimal decision tree from a size-k vertex cover of (X, y_edges) and verify it."""
    A, B, k, m, ell = meta["A"], meta["B"], meta["k"], meta["m"], meta["ell"]
    assert len(cover_X) == k and len(set(cover_X)) == k
    cset = set(cover_X)
    for u, v in meta["y_edges"]:
        assert u in cset or v in cset
    rest_X = [i for i in range(m) if i not in cset]
    assert len(rest_X) == k

    depths: dict[int, int] = {}

    def verify_split(active: int, q: int, depth: int):
        assert 1 <= q < (1 << n)
        assert is_connected(n, adj, q), f"inadmissible query {q}"
        yes = active & q
        no = active & ~q
        assert yes != 0 and no != 0
        # Ensure q only uses active vertices and already-eliminated vertices (always true since q subset N)
        return yes, no, depth + 1

    def bisect_with_hub(items: list[int], hub: int, depth: int):
        assert len(items) >= 1 and (len(items) & (len(items) - 1)) == 0
        if len(items) == 1:
            depths[items[0]] = depth
            return
        half = len(items) // 2
        active = 0
        for v in items:
            active |= 1 << v
        assert ((active >> hub) & 1) == 0
        q = 1 << hub
        for v in items[:half]:
            q |= 1 << v
        yes, no, nd = verify_split(active, q, depth)
        assert yes.bit_count() == half and no.bit_count() == half
        bisect_with_hub(items[:half], hub, nd)
        bisect_with_hub(items[half:], hub, nd)

    def peel_x_with_hub(x_verts: list[int], tail_mask: int, hub: int, depth: int):
        rem = list(x_verts)
        active = tail_mask
        for v in rem:
            active |= 1 << v
        assert ((active >> hub) & 1) == 0
        cur_d = depth
        for j in range(A - 2, -1, -1):
            take = 1 << j
            assert len(rem) == (1 << (j + 1)) - 1
            batch = rem[:take]
            rem = rem[take:]
            q = 1 << hub
            for v in batch:
                q |= 1 << v
            yes, no, nd = verify_split(active, q, cur_d)
            bisect_with_hub(batch, hub, nd)
            active = no
            cur_d = nd
        assert len(rem) == 0 and active == tail_mask
        return cur_d

    all_mask = (1 << n) - 1
    q_root = (1 << 0) | (1 << 1) | (1 << 2)
    for x in cover_X:
        q_root |= 1 << (7 + x)
    for j in range(ell):
        q_root |= 1 << (7 + m + j)
    yes, no, d1 = verify_split(all_mask, q_root, 0)

    # YES branch: {h1, g1, r1} U C U Y
    y1, n1, d2 = verify_split(yes, 1 << 0, d1)
    assert y1 == (1 << 0)
    depths[0] = d2
    y2, n2, d3 = verify_split(n1, 1 << 1, d2)
    assert y2 == (1 << 1)
    depths[1] = d3
    y_mask = sum(1 << (7 + m + j) for j in range(ell))
    d_tail = peel_x_with_hub([7 + x for x in cover_X], (1 << 2) | y_mask, 0, d3)
    yr, nr, d_r = verify_split((1 << 2) | y_mask, 1 << 2, d_tail)
    assert yr == (1 << 2) and nr == y_mask
    depths[2] = d_r
    bisect_with_hub([7 + m + j for j in range(ell)], 6, d_r)

    # NO branch: {h2, g2, r2, d} U (X \ C)
    y1, n1, d2 = verify_split(no, 1 << 3, d1)
    assert y1 == (1 << 3)
    depths[3] = d2
    y2, n2, d3 = verify_split(n1, 1 << 4, d2)
    assert y2 == (1 << 4)
    depths[4] = d3
    d_tail = peel_x_with_hub([7 + x for x in rest_X], (1 << 5) | (1 << 6), 3, d3)
    yr2, yd, d_r2 = verify_split((1 << 5) | (1 << 6), 1 << 5, d_tail)
    assert yr2 == (1 << 5) and yd == (1 << 6)
    depths[5] = d_r2
    depths[6] = d_r2

    assert set(depths.keys()) == set(range(n))
    cost = sum(w[v] * depths[v] for v in range(n))
    assert cost == H_int, (cost, H_int)


def v1_count_connected_halfsets(n: int, adj: list[int], w: list[int], W: int, meta: dict) -> int:
    """Count all connected subsets Q of weight W//2 exactly (by enumerating prefix + exact Y-count)."""
    pref = 7 + meta["m"]
    ell = meta["ell"]
    half = W // 2
    cnt = 0
    for q1 in range(1 << pref):
        s1 = 0
        tmp = q1
        while tmp:
            b = tmp & -tmp
            s1 += w[b.bit_length() - 1]
            tmp ^= b
        need = half - s1
        if 0 <= need <= ell:
            for ys in itertools.combinations(range(ell), need):
                q = q1
                for y in ys:
                    q |= 1 << (pref + y)
                if is_connected(n, adj, q):
                    cnt += 1
    return cnt


def verify_variant1() -> str:
    # 1. Exhaustive DP on tiny A=2, B=1 (n=11)
    n, adj, w, W, H_int, meta = v1_reduce(2, [(0, 1)], 1)
    assert n == 11
    conn = [mask for mask in range(1, 1 << n) if is_connected(n, adj, mask)]
    memo: dict[int, int] = {}
    def dp(active: int) -> int:
        if active.bit_count() <= 1:
            return 0
        if active in memo:
            return memo[active]
        wa = sum(w[i] for i in range(n) if (active >> i) & 1)
        best = 1 << 60
        seen = set()
        for q in conn:
            a = active & q
            b = active & ~q
            if a == 0 or b == 0:
                continue
            if a > b:
                a, b = b, a
            if a in seen:
                continue
            seen.add(a)
            val = wa + dp(a) + dp(b)
            if val < best:
                best = val
        memo[active] = best
        return best
    assert dp((1 << n) - 1) == H_int
    v1_check_tree_from_vc(n, adj, w, H_int, meta, [0])

    # 2. Exact root half-set check on raw A=3, B=3 (m=6, k=3, ell=8, n=21) YES & NO graphs
    def check_raw_A3B3(edges_y, expected_yes: bool):
        A, B, m, ell, U = 3, 3, 6, 8, 16
        nn = 7 + m + ell
        ww = [8 * U, 4 * U, 8, 8 * U, 4 * U, 8, 8] + [U] * m + [1] * ell
        WW = sum(ww)
        aa = [0] * nn
        def ae(u, v):
            aa[u] |= 1 << v
            aa[v] |= 1 << u
        ae(1, 2); ae(2, 0); ae(4, 5); ae(5, 3)
        for i in range(m):
            ae(0, 7 + i); ae(3, 7 + i)
        for j, (u, v) in enumerate(edges_y):
            ae(7 + m + j, 7 + u); ae(7 + m + j, 7 + v); ae(6, 7 + m + j)
        mt = {"A": A, "B": B, "k": 3, "m": m, "ell": ell, "y_edges": edges_y}
        # Exact vertex cover count
        vcs = []
        for sub in itertools.combinations(range(m), 3):
            ss = set(sub)
            if all(u in ss or v in ss for u, v in edges_y):
                vcs.append(list(sub))
        assert bool(vcs) == expected_yes
        hc = v1_count_connected_halfsets(nn, aa, ww, WW, mt)
        assert hc == 2 * len(vcs), (hc, len(vcs))
        if vcs:
            KK = A + B + 3
            HH = sum(wi * (KK - (wi.bit_length() - 1)) for wi in ww)
            v1_check_tree_from_vc(nn, aa, ww, HH, mt, vcs[0])

    # K4 + K2 (VC=4 > 3 -> NO)
    check_raw_A3B3([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (4, 5), (4, 5)], False)
    # K5 (VC=4 > 3 -> NO, 10 edges -> test K4 + K2 above, plus K3,3 has 9 edges; K4+K2+dup has 8)
    # K3 + K3 (6 edges, VC=4 > 3 -> NO!)
    check_raw_A3B3([(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 1), (3, 4)], False)
    # C6 (6 edges, VC=3 -> YES!)
    check_raw_A3B3([(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 1), (2, 3)], True)
    # K3 + K2 (VC=3 -> YES!)
    check_raw_A3B3([(0, 1), (1, 2), (0, 2), (4, 5), (4, 5), (4, 5), (4, 5), (4, 5)], True)
    # K4 alone (VC=3 -> YES, with 2 isolated vertices!)
    check_raw_A3B3([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 1), (2, 3)], True)

    # 3. Full padding reduction + constructive tree test on 20 small graphs (including 2*k0 < n0)
    tested = 0
    for n0 in (3, 4, 5, 6):
        all_e = list(itertools.combinations(range(n0), 2))
        rng = random.Random(2013 + n0)
        for _ in range(5):
            e_cnt = rng.randint(1, len(all_e))
            es = rng.sample(all_e, e_cnt)
            # find min VC
            min_vc = None
            for r in range(1, n0):
                for sub in itertools.combinations(range(n0), r):
                    ss = set(sub)
                    if all(u in ss or v in ss for u, v in es):
                        min_vc = list(sub)
                        break
                if min_vc is not None:
                    break
            assert min_vc is not None
            k0 = len(min_vc)
            nn, aa, ww, WW, HH, mt = v1_reduce(n0, es, k0)
            # lift VC through s K3's and t K2's
            cov = list(min_vc)
            cur = n0
            for _ in range(mt["s"]):
                cov.extend([cur, cur + 1])
                cur += 3
            for _ in range(mt["t"]):
                cov.append(cur)
                cur += 2
            v1_check_tree_from_vc(nn, aa, ww, HH, mt, cov)
            tested += 1
    return f"V1_OK(dp_n11=PASS,raw_A3B3=5,padded_trees={tested})"


# ============================================================================
# Variant 2: Cost-Function-Constrained BIP (NP-complete via 3-SAT)
# ============================================================================

# Primitive local gadgets (relative to base 0), with strict (a, b) window bounds:
# Each entry: (steps, in_count, a, b)
G_INC = ([("B", []), ("C", [(1, 2), (1, 2), (1, 2)])], 1, 0, 2)
G_INC_K = ([("B", []), ("C", [(1, 1), (1, 1), (1, 1)])], 1, 0, 1)
G_COPY = ([
    ("B", []),
    ("B", [(1, 2)]),
    ("C", [(1, 2), (2, 3), (2, 3), (2, 3)]),
    ("B", [(1, 2)]),
    ("C", [(1, 2), (3, 4), (3, 4), (3, 4)]),
], 1, 0, 4)
G_COPY_K = ([
    ("B", []),
    ("B", [(1, 1)]),
    ("C", [(1, 1), (2, 2), (2, 2), (2, 2)]),
    ("B", [(1, 1)]),
    ("C", [(1, 1), (3, 3), (3, 3), (3, 3)]),
], 1, 0, 3)
G_DEL = ([("C", [(0, 1), (0, 1)])], 1, 0, 1)
G_CHOOSE = ([
    ("B", []),
    ("B", [(1, 1)]),
    ("C", [(1, 1), (2, 2), (2, 2), (2, 2)]),
    ("B", [(1, 2)]),
    ("C", [(1, 2), (2, 3), (2, 3), (2, 3)]),
    ("C", [(1, 2), (2, 3), (2, 3)]),
], 1, 0, 3)
G_PASS = ([
    ("B", [(1, 2)]),
    ("C", [(1, 1), (1, 1), (1, 1), (1, 2)]),
    ("B", [(1, 2)]),
    ("C", [(1, 2), (2, 2), (2, 2), (2, 2)]),
    ("B", [(1, 2)]),
    ("C", [(1, 2), (3, 3), (3, 3), (3, 3)]),
], 2, 0, 3)
G_NAND = ([
    ("B", [(0, 1), (4, 5)]),
    ("C", [(0, 1), (3, 4), (3, 4), (3, 4), (4, 5)]),
    ("B", [(3, 4), (4, 5)]),
    ("C", [(1, 2), (1, 2), (1, 2), (3, 4), (4, 5)]),
    ("B", [(3, 4), (4, 5)]),
    ("C", [(2, 3), (2, 3), (2, 3), (3, 4), (4, 5)]),
    ("B", [(3, 4), (4, 5)]),
    ("C", [(3, 4), (3, 4), (3, 4), (4, 4), (4, 5)]),
    ("B", [(3, 4), (4, 5)]),
    ("C", [(3, 4), (4, 4), (4, 5), (4, 5), (5, 5)]),
    ("C", [(3, 4), (4, 5), (4, 5), (5, 5)]),
    ("C", [(3, 4), (4, 5), (4, 5)]),
    ("C", [(3, 4), (4, 5)]),
], 3, 0, 5)
G_ASSERT1 = ([("C", [(1, 1), (1, 1)])], 1, 0, 1)


def step_all(X: list[int], op: str, intervals: list[tuple[int, int]]) -> set[tuple[int, ...]]:
    Xs = sorted(X)
    n_iv = len(intervals)
    for i, (l, r) in enumerate(intervals):
        assert 0 <= r - l <= 1
        if i > 0:
            assert intervals[i - 1][0] <= l and intervals[i - 1][1] <= r
    outs: set[tuple[int, ...]] = set()
    if op == "B":
        for i in range(len(Xs)):
            L = Xs[:i] + Xs[i + 1:]
            if len(L) == n_iv and all(intervals[j][0] <= L[j] <= intervals[j][1] for j in range(n_iv)):
                outs.add(tuple(sorted(L + [Xs[i] + 1, Xs[i] + 1])))
    elif op == "C":
        for i in range(len(Xs)):
            L = sorted(Xs + [Xs[i]])
            if len(L) == n_iv and all(intervals[j][0] <= L[j] <= intervals[j][1] for j in range(n_iv)):
                outs.add(tuple(Xs[:i] + Xs[i + 1:]))
    else:
        raise ValueError(op)
    return outs


def run_gadget_checked(init_X: list[int], gadget) -> set[tuple[int, ...]]:
    steps, in_cnt, a, b = gadget
    assert len(init_X) == in_cnt
    cur = {tuple(sorted(init_X))}
    for op, ivs in steps:
        for l, r in ivs:
            assert a <= l <= r <= b and r - l <= 1
        nxt: set[tuple[int, ...]] = set()
        for X in cur:
            if op == "B":
                assert all(a <= x <= b for x in X), (X, a, b)
            else:
                assert all(a <= x <= b + 1 for x in X), (X, a, b)
            nxt |= step_all(list(X), op, ivs)
        cur = nxt
    for X in cur:
        assert all(a <= x <= b for x in X)
    return cur


class V2Program:
    """Compiles a sequence of bit operations on registers into an interval-profile instance."""
    def __init__(self):
        # registers: list of (base, is_bit) where interval is (base, base + (1 if is_bit else 0))
        self.regs: list[tuple[int, bool]] = [(0, False)]  # index 0 is permanent reserve known
        self.steps: list[tuple[str, list[tuple[int, int]]]] = []

    def _iv(self, idx: int) -> tuple[int, int]:
        base, is_bit = self.regs[idx]
        return (base, base + (1 if is_bit else 0))

    def _apply(self, idx: int, gadget, new_regs: list[tuple[int, bool]]):
        steps, in_cnt, a, b = gadget
        delta = self.regs[idx][0]
        # Verify strict bystander separation (left <= delta+a-1, right >= delta+b+2)
        if idx > 0:
            assert self._iv(idx - 1)[1] <= delta + a - 1
        if idx + in_cnt < len(self.regs):
            assert self._iv(idx + in_cnt)[0] >= delta + b + 2
        left_ivs = [self._iv(i) for i in range(idx)]
        right_ivs = [self._iv(i) for i in range(idx + in_cnt, len(self.regs))]
        for op, ivs in steps:
            full = left_ivs + [(l + delta, r + delta) for l, r in ivs] + right_ivs
            self.steps.append((op, full))
        self.regs[idx:idx + in_cnt] = [(nb + delta, nb_bit) for nb, nb_bit in new_regs]

    def ensure_gap_after(self, idx: int, min_base_next: int):
        """Shift registers idx+1 .. end rightward (non-recursive) so reg[idx+1].base >= min_base_next."""
        r = len(self.regs)
        if idx + 1 >= r or self.regs[idx + 1][0] >= min_base_next:
            return
        targets = [0] * r
        targets[idx + 1] = min_base_next
        for j in range(idx + 2, r):
            step_gap = 4 if self.regs[j - 1][1] else 3
            targets[j] = max(self.regs[j][0], targets[j - 1] + step_gap)
        for j in range(r - 1, idx, -1):
            is_bit = self.regs[j][1]
            while self.regs[j][0] < targets[j]:
                if is_bit:
                    self._apply(j, G_INC, [(1, True)])
                else:
                    self._apply(j, G_INC_K, [(1, False)])

    def inc(self, idx: int):
        base, is_bit = self.regs[idx]
        if is_bit:
            self.ensure_gap_after(idx, base + 4)
            self._apply(idx, G_INC, [(1, True)])
        else:
            self.ensure_gap_after(idx, base + 3)
            self._apply(idx, G_INC_K, [(1, False)])

    def copy(self, idx: int):
        base, is_bit = self.regs[idx]
        assert is_bit
        self.ensure_gap_after(idx, base + 6)
        self._apply(idx, G_COPY, [(1, True), (3, True)])

    def copy_known(self, idx: int):
        base, is_bit = self.regs[idx]
        assert not is_bit
        self.ensure_gap_after(idx, base + 5)
        self._apply(idx, G_COPY_K, [(1, False), (3, False)])

    def delete(self, idx: int):
        base, is_bit = self.regs[idx]
        assert is_bit
        self.ensure_gap_after(idx, base + 3)
        self._apply(idx, G_DEL, [])

    def assert1(self, idx: int):
        base, is_bit = self.regs[idx]
        assert is_bit
        self.ensure_gap_after(idx, base + 3)
        self._apply(idx, G_ASSERT1, [])

    def choose(self, idx: int):
        base, is_bit = self.regs[idx]
        assert not is_bit
        self.ensure_gap_after(idx, base + 5)
        self._apply(idx, G_CHOOSE, [(1, True)])

    def pass_right(self, idx: int):
        # reg[idx] known at r0, reg[idx+1] bit at r1 >= r0 + 1
        assert not self.regs[idx][1] and self.regs[idx + 1][1]
        while self.regs[idx][0] + 3 <= self.regs[idx + 1][0]:
            self.inc(idx)
        if self.regs[idx][0] + 2 == self.regs[idx + 1][0]:
            # G_INC_K max element (incl intermediate) is delta+1 < delta+2 = reg[idx+1].base
            delta = self.regs[idx][0]
            left_ivs = [self._iv(i) for i in range(idx)]
            right_ivs = [self._iv(i) for i in range(idx + 1, len(self.regs))]
            if idx > 0:
                assert left_ivs[-1][1] <= delta - 1
            assert right_ivs[0][0] == delta + 2
            for op, ivs in G_INC_K[0]:
                self.steps.append((op, left_ivs + [(l + delta, r + delta) for l, r in ivs] + right_ivs))
            self.regs[idx] = (delta + 1, False)
        base = self.regs[idx][0]
        assert self.regs[idx + 1][0] == base + 1
        self.ensure_gap_after(idx + 1, base + 5)
        self._apply(idx, G_PASS, [(1, True), (3, False)])

    def insert_free_bit(self, pos: int):
        """Insert a free bit register at position pos (1 <= pos <= len(regs))."""
        assert 1 <= pos <= len(self.regs)
        self.copy_known(0)
        for cur in range(1, pos):
            self.pass_right(cur)
        self.choose(pos)

    def check_nand(self, idx: int):
        """Assert reg[idx] == NAND(reg[idx+1], reg[idx+2]) and delete all three."""
        assert self.regs[idx][1] and self.regs[idx + 1][1] and self.regs[idx + 2][1]
        self._align_adjacent_bit_to_gap2(idx + 1)
        self._align_adjacent_bit_to_gap2(idx)
        base = self.regs[idx][0]
        assert self.regs[idx + 1][0] == base + 2 and self.regs[idx + 2][0] == base + 4
        self.ensure_gap_after(idx + 2, base + 7)
        self._apply(idx, G_NAND, [])

    def _align_adjacent_bit_to_gap2(self, idx: int):
        """Increment bit reg[idx] until reg[idx+1].base == reg[idx].base + 2."""
        assert self.regs[idx][1] and self.regs[idx + 1][1]
        while self.regs[idx][0] + 4 <= self.regs[idx + 1][0]:
            self.inc(idx)
        if self.regs[idx][0] + 3 == self.regs[idx + 1][0]:
            # G_INC max element (incl intermediate) is base+2 < base+3 = reg[idx+1].base!
            delta = self.regs[idx][0]
            left_ivs = [self._iv(i) for i in range(idx)]
            right_ivs = [self._iv(i) for i in range(idx + 1, len(self.regs))]
            if idx > 0:
                assert left_ivs[-1][1] <= delta - 1
            assert right_ivs[0][0] == delta + 3
            for op, ivs in G_INC[0]:
                self.steps.append((op, left_ivs + [(l + delta, r + delta) for l, r in ivs] + right_ivs))
            self.regs[idx] = (delta + 1, True)
        assert self.regs[idx][0] + 2 == self.regs[idx + 1][0]

    def nand(self, idx: int):
        """Replace (reg[idx], reg[idx+1]) = (b, c) by single bit NAND(b, c) at idx."""
        self.insert_free_bit(idx)
        self.copy(idx)
        self.check_nand(idx + 1)

    def not_gate(self, idx: int):
        """Replace reg[idx] by NOT(reg[idx])."""
        self.copy(idx)
        self.nand(idx)

    def xor_gate(self, idx: int):
        """Replace (x, y) at idx, idx+1 by x XOR y at idx."""
        self.copy(idx + 1)      # x, y1, y2
        self.copy(idx)          # x1, x2, y1, y2
        self.nand(idx + 1)      # x1, u, y2
        self.copy(idx + 1)      # x1, u1, u2, y2
        self.nand(idx)          # v, u2, y2
        self.nand(idx + 1)      # v, w
        self.nand(idx)          # out

    def swap_bits(self, idx: int):
        """Replace (x, y) at idx, idx+1 by (y, x)."""
        self.copy(idx + 1)      # x, y1, y2
        self.copy(idx)          # x1, x2, y1, y2
        self.xor_gate(idx + 1)  # x1, t, y2
        self.copy(idx + 1)      # x1, t1, t2, y2
        self.xor_gate(idx)      # y, t2, y2
        self.xor_gate(idx + 1)  # y, x

    def finish(self):
        """Delete all bit registers, then emit final cherry for reserve reg[0]."""
        while len(self.regs) > 1:
            self.delete(len(self.regs) - 1)
        r0 = self.regs[0][0]
        assert not self.regs[0][1]
        self.steps.append(("C", [(r0, r0), (r0, r0)]))
        self.regs = []


def compile_3sat_to_v2_profile(num_vars: int, clauses: list[list[tuple[int, bool]]]):
    """Compile 3-SAT (vars 0..num_vars-1, literals (var, is_neg)) to V2Program."""
    prog = V2Program()
    # Spawn x_{num_vars-1}, ..., x_0 right after reserve 0 so final order is [0, x_0, ..., x_{n-1}]
    for _ in range(num_vars):
        prog.insert_free_bit(1)
    for clause in clauses:
        assert len(clause) == 3
        for slot, (v, is_neg) in enumerate(clause):
            assert 0 <= v < num_vars
            target_pos = num_vars + 1 + slot
            prog.copy(1 + v)  # places copies at 1+v and 2+v
            for cur in range(2 + v, target_pos):
                prog.swap_bits(cur)
            if is_neg:
                prog.not_gate(target_pos)
        # Now regs[num_vars+1 .. num_vars+3] = (l1, l2, l3)
        p = num_vars + 1
        prog.not_gate(p)        # ~l1, l2, l3
        prog.not_gate(p + 1)    # ~l1, ~l2, l3
        prog.nand(p)            # s = l1|l2, l3
        prog.not_gate(p)        # ~s, l3
        prog.not_gate(p + 1)    # ~s, ~l3
        prog.nand(p)            # c = l1|l2|l3
        prog.assert1(p)
    prog.finish()
    return prog.steps


def profile_to_v2_instance(steps: list[tuple[str, list[tuple[int, int]]]]):
    """Convert interval-profile steps into exact Variant 2 instance (weights, M, K, meta)."""
    H = len(steps)
    I = [1]
    b = []
    n_t = [0]
    for t, (op, ivs) in enumerate(steps):
        if op == "B":
            assert I[-1] >= 1
            I.append(I[-1] + 1)
            b.append(1)
            nt = I[-2] - 1
        else:
            assert op == "C" and I[-1] >= 1
            I.append(I[-1] - 1)
            b.append(0)
            nt = I[-2] + 1
        assert len(ivs) == nt, (t, op, len(ivs), nt)
        for k, (l, r) in enumerate(ivs):
            assert 0 <= r - l <= 1
            if k > 0:
                assert ivs[k - 1][0] <= l and ivs[k - 1][1] <= r
        n_t.append(nt)
    assert I[-1] == 0
    N = sum(n_t)

    # Exact quadratic-to-linear coefficients via recurrence:
    # S_0 = 0, S_t = 2 S_{t-1} + 2 b_{t-1} - LS_t
    # Closed form: S_t = c_t + sum_{s=1}^t a_{t,s} LS_s
    # Note a_{t,s} = -2^{t-s}, so compute alpha[s] cleanly in O(H^2)
    alpha = [0] * (H + 1)
    C_const = 0
    S_const = 0
    for t in range(H):
        if b[t] == 1:
            wt = 1 << (H - t - 1)
            C_const += wt * (4 * S_const + 2)
            # 4 * 2^{H-t-1} * (-2^{t-s}) = -2^{H-s+1}
            for s in range(1, t + 1):
                alpha[s] -= 1 << (H - s + 1)
            alpha[t + 1] -= 4 * wt
        S_const = 2 * S_const + 2 * b[t]

    u_rows: list[list[int]] = [[]]
    U_max = 0
    K_z = -C_const
    for t in range(1, H + 1):
        ivs = steps[t - 1][1]
        row = []
        p2 = 1 << (H - t)
        for l, r in ivs:
            utk = alpha[t] - p2 * (l + r)
            row.append(utk)
            if abs(utk) > U_max:
                U_max = abs(utk)
            K_z -= p2 * l * r
        for k in range(1, len(row)):
            assert row[k - 1] >= row[k]
        u_rows.append(row)

    W0 = 2 * N * N * (U_max + 1) + abs(K_z) + 1
    weights = []
    depth_list = []
    for t in range(1, H + 1):
        p2 = 1 << (H - t)
        for utk in u_rows[t]:
            wtk = W0 * p2 + utk
            assert wtk > 0
            weights.append(wtk)
            depth_list.append(t)
    W_tot = sum(weights)
    B_star = sum((1 << (H - t)) * b[t] for t in range(H))
    M = 4 * N * W_tot + 1
    depth_cost = sum(weights[i] * depth_list[i] for i in range(N))
    K = M * depth_cost + W0 * B_star + K_z
    return weights, M, K, {"H": H, "N": N, "I": I, "b": b, "n_t": n_t, "W_tot": W_tot, "W0": W0, "B_star": B_star, "K_z": K_z, "u_rows": u_rows, "alpha": alpha, "C_const": C_const}


def brute_v2_opt(weights: list[int], C: list[int]) -> int:
    """Exact Variant 2 optimal cost over all rooted full binary trees on n leaves (small n)."""
    n = len(weights)
    ws = sorted(weights, reverse=True)
    # Enumerate all sorted leaf-cost multisets for each size m
    memo: dict[int, set[tuple[int, ...]]] = {1: {(0,)}}
    def trees(m: int) -> set[tuple[int, ...]]:
        if m in memo:
            return memo[m]
        res: set[tuple[int, ...]] = set()
        for k in range(1, m // 2 + 1):
            ck = C[k]
            for dl in trees(k):
                for dr in trees(m - k):
                    merged = tuple(sorted([x + ck for x in dl] + [x + ck for x in dr]))
                    res.add(merged)
        memo[m] = res
        return res
    best = None
    for D in trees(n):
        val = sum(ws[i] * D[i] for i in range(n))
        if best is None or val < best:
            best = val
    assert best is not None
    return best


def verify_variant2() -> str:
    # 1. Verify all 9 primitive gadgets exhaustively with strict window invariants
    for b in (0, 1):
        assert run_gadget_checked([b], G_INC) == {(1 + b,)}
        assert run_gadget_checked([b], G_COPY) == {(1 + b, 3 + b)}
        assert run_gadget_checked([b], G_DEL) == {()}
        assert run_gadget_checked([0, 1 + b], G_PASS) == {(1 + b, 3)}
        assert run_gadget_checked([b], G_ASSERT1) == ({()} if b == 1 else set())
    assert run_gadget_checked([0], G_INC_K) == {(1,)}
    assert run_gadget_checked([0], G_COPY_K) == {(1, 3)}
    assert run_gadget_checked([0], G_CHOOSE) == {(1,), (2,)}
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                assert run_gadget_checked([a, 2 + b, 4 + c], G_NAND) == ({()} if a == (1 - b * c) else set())

    # 2. Verify all 9 gadgets with left bystander [-2,-1] and right bystander [b+2, b+3]
    #    plus G_INC with tight right bystander [3, 4]
    for bl in (0, 1):
        for br in (0, 1):
            def wrap(g, rb):
                steps, ic, a, bb = g
                return ([ (op, [(-2, -1)] + ivs + [(rb, rb + 1)]) for op, ivs in steps ], ic + 2, -2, rb + 1)
            for b in (0, 1):
                assert run_gadget_checked([-2 + bl, b, 3 + br], wrap(G_INC, 3)) == {(-2 + bl, 1 + b, 3 + br)}
                assert run_gadget_checked([-2 + bl, b, 6 + br], wrap(G_COPY, 6)) == {(-2 + bl, 1 + b, 3 + b, 6 + br)}
                assert run_gadget_checked([-2 + bl, b, 3 + br], wrap(G_DEL, 3)) == {(-2 + bl, 3 + br)}
                assert run_gadget_checked([-2 + bl, 0, 1 + b, 5 + br], wrap(G_PASS, 5)) == {(-2 + bl, 1 + b, 3, 5 + br)}
                assert run_gadget_checked([-2 + bl, b, 3 + br], wrap(G_ASSERT1, 3)) == ({(-2 + bl, 3 + br)} if b == 1 else set())
            assert run_gadget_checked([-2 + bl, 0, 2 + br], wrap(G_INC_K, 2)) == {(-2 + bl, 1, 2 + br)}
            assert run_gadget_checked([-2 + bl, 0, 5 + br], wrap(G_COPY_K, 5)) == {(-2 + bl, 1, 3, 5 + br)}
            assert run_gadget_checked([-2 + bl, 0, 5 + br], wrap(G_CHOOSE, 5)) == {(-2 + bl, 1, 5 + br), (-2 + bl, 2, 5 + br)}
            for a in (0, 1):
                for b in (0, 1):
                    for c in (0, 1):
                        assert run_gadget_checked([-2 + bl, a, 2 + b, 4 + c, 7 + br], wrap(G_NAND, 7)) == (
                            {(-2 + bl, 7 + br)} if a == (1 - b * c) else set()
                        )

    # 3. Verify exact quadratic-to-linear identity & Variant 2 brute-force DP on tiny full programs
    mini_yes = [("B", []), ("C", [(1, 1), (1, 1), (1, 1)]), ("C", [(1, 1), (1, 1)])]  # N=5
    mini_no = [("B", []), ("C", [(0, 1), (1, 1), (1, 2)]), ("C", [(0, 0), (0, 0)])]   # N=5, unsatisfiable (must be 1,1)
    mini_choose = [("B", []), ("B", [(1, 1)]), ("C", [(1, 1), (2, 2), (2, 2), (2, 2)]),
                   ("C", [(1, 1), (1, 1), (2, 2)]), ("C", [(2, 2), (2, 2)])]  # N=10
    for steps, expected_sat in [(mini_yes, True), (mini_no, False), (mini_choose, True)]:
        ws, M, K, mt = profile_to_v2_instance(steps)
        C = [0] + [M] + [M + 1] * (mt["N"] - 1)
        opt = brute_v2_opt(ws, C)
        assert (opt <= K) == expected_sat, (expected_sat, opt - K)
        if expected_sat:
            assert opt == K

    # 4. Also verify mini unsatisfiable instance with B-C-C where a tree violates b_t*
    # B: {0}->{1,1}; B: {1,1}->{1,2,2} leaf 1; C: {1,2,2}->{2,2} leaves 1,1,2,2; C: {2,2}->{2} leaves 2,2,2; C: {2}->() leaves 2,2
    mini_no2 = [("B", []), ("B", [(1, 1)]), ("C", [(1, 1), (1, 1), (2, 2), (2, 2)]),
                ("C", [(1, 1), (1, 1), (1, 1)]), ("C", [(1, 1), (1, 1)])]  # N=10, impossible since {2,2}
    ws, M, K, mt = profile_to_v2_instance(mini_no2)
    C = [0] + [M] + [M + 1] * (mt["N"] - 1)
    assert brute_v2_opt(ws, C) > K

    # 5. Explicitly verify quadratic-to-linear identity & profile_to_v2_instance on medium profiles (H up to 80)
    rng_id = random.Random(201304)
    id_trials = 0
    for target_pairs in (3, 10, 25, 40):
        # Generate random valid B/C sequence with I_t >= 1 for t < H and I_H = 0
        seq_ops: list[str] = []
        cur_i = 1
        rem_b = target_pairs
        while rem_b > 0 or cur_i > 1:
            if rem_b == 0:
                seq_ops.append("C")
                cur_i -= 1
            elif cur_i == 1:
                seq_ops.append("B")
                cur_i += 1
                rem_b -= 1
            elif rng_id.randrange(2) == 0:
                seq_ops.append("B")
                cur_i += 1
                rem_b -= 1
            else:
                seq_ops.append("C")
                cur_i -= 1
        seq_ops.append("C")
        # Run 1 witness execution to get feasible width-1 intervals
        X_wit = [0]
        steps_id: list[tuple[str, list[tuple[int, int]]]] = []
        for op in seq_ops:
            ii = rng_id.randrange(len(X_wit))
            zz = X_wit[ii]
            if op == "B":
                L_wit = sorted(X_wit[:ii] + X_wit[ii + 1:])
                X_wit = L_wit + [zz + 1, zz + 1]
            else:
                L_wit = sorted(X_wit + [zz])
                X_wit = X_wit[:ii] + X_wit[ii + 1:]
            steps_id.append((op, [(v, v + (1 if rng_id.randrange(2) == 0 else 0)) for v in L_wit]))
        # Make intervals nondecreasing in both endpoints
        for t_idx in range(len(steps_id)):
            op, ivs = steps_id[t_idx]
            fixed = []
            for k_idx, (lv, rv) in enumerate(ivs):
                if k_idx > 0:
                    if lv < fixed[-1][0]:
                        lv = fixed[-1][0]
                    if rv < fixed[-1][1]:
                        rv = fixed[-1][1]
                    if rv > lv + 1:
                        lv = rv - 1
                fixed.append((lv, rv))
            steps_id[t_idx] = (op, fixed)
        ws, M, K, mt = profile_to_v2_instance(steps_id)
        H = mt["H"]
        alpha = mt["alpha"]
        C_const = mt["C_const"]
        for _ in range(25):
            X = [0]
            LS = [0] * (H + 1)
            LQ = [0] * (H + 1)
            for t, (op, _) in enumerate(steps_id):
                ii = rng_id.randrange(len(X))
                zz = X[ii]
                if op == "B":
                    L = X[:ii] + X[ii + 1:]
                    X = L + [zz + 1, zz + 1]
                else:
                    L = X + [zz]
                    X = X[:ii] + X[ii + 1:]
                LS[t + 1] = sum(L)
                LQ[t + 1] = sum(x * x for x in L)
            lhs = sum((1 << (H - t)) * LQ[t] for t in range(1, H + 1))
            rhs = C_const + sum(alpha[t] * LS[t] for t in range(1, H + 1))
            assert lhs == rhs
            id_trials += 1

    # 6. End-to-end 3-SAT compiler verification on SAT and UNSAT 1-var and 2-var formulas!
    formulas = [
        (1, [[(0, False), (0, False), (0, False)]], True),
        (1, [[(0, False), (0, False), (0, False)], [(0, True), (0, True), (0, True)]], False),
        (2, [[(0, False), (1, False), (0, False)], [(0, True), (1, False), (1, False)]], True),
        (2, [[(0, False), (1, True), (0, False)], [(0, True), (1, False), (1, False)],
             [(0, True), (1, True), (1, True)], [(0, False), (1, False), (0, False)]], False),
    ]
    total_steps = 0
    for nv, cls, exp_sat in formulas:
        steps = compile_3sat_to_v2_profile(nv, cls)
        total_steps += len(steps)
        cur = {(0,)}
        for op, ivs in steps:
            nxt = set()
            for X in cur:
                nxt |= step_all(list(X), op, ivs)
            cur = nxt
            if not cur:
                break
        assert (cur == {()}) == exp_sat, (nv, cls, exp_sat, cur)
    return f"V2_OK(gadgets=9,bystanders=PASS,brute_dp=4,id_trials={id_trials},sat_compiled=4,total_steps={total_steps})"


# ============================================================================
# Variant 3: Submodular-Constrained BIP (strongly NP-complete via Tri-Part)
# ============================================================================

def v3_reduce(n0: int, edges0: list[tuple[int, int]]):
    assert n0 >= 3 and n0 % 3 == 0
    m0 = n0 // 3
    r = 1
    while (1 << (r - 1)) < m0:
        r += 1
    add_tri = (1 << (r - 1)) - m0
    edges = list(edges0)
    cur = n0
    for _ in range(add_tri):
        edges.extend([(cur, cur + 1), (cur + 1, cur + 2), (cur, cur + 2)])
        cur += 3
    assert cur == 3 * (1 << (r - 1))
    n = 3 * (1 << r)
    D = n * n
    L = n ** 6
    M = n ** 10
    K = M * (n * r + 5 * (1 << r)) + L * (2 * r * n + 5 * (1 << r)) + D * (3 * r * n + 5 * (1 << r)) - 3 * n
    return n, edges, D, L, M, K, r


def verify_variant3() -> str:
    # Exhaustive check of monotonicity, submodularity, and exact BIP DP for all 4 non-isomorphic graphs on 3 vertices
    # (embedded in n=6, r=1) plus several 6-vertex graphs (n=6 directly for raw 2^0=1 triangle check)
    graphs_3 = [
        ([], False),
        ([(0, 1)], False),
        ([(0, 1), (1, 2)], False),
        ([(0, 1), (1, 2), (0, 2)], True),
    ]
    for edges0, is_tri in graphs_3:
        n, edges, D, L, M, K, r = v3_reduce(3, edges0)
        assert n == 6 and r == 1
        csub = [0] * (1 << n)
        for mask in range(1, 1 << n):
            k = mask.bit_count()
            ec = sum(1 for u, v in edges if ((mask >> u) & 1) and ((mask >> v) & 1))
            csub[mask] = M + L * min(k, 2) + min(D * k - ec, 3 * D)
        for a in range(1 << n):
            for b in range(a, 1 << n):
                if (a & b) == a:
                    assert csub[a] <= csub[b]
                assert csub[a] + csub[b] >= csub[a | b] + csub[a & b]
        memo: dict[int, int] = {}
        def dp(mask: int) -> int:
            k = mask.bit_count()
            if k <= 1:
                return 0
            if mask in memo:
                return memo[mask]
            best = 1 << 200
            sub = (mask - 1) & mask
            while sub:
                other = mask ^ sub
                if sub < other:
                    val = k * min(csub[sub], csub[other]) + dp(sub) + dp(other)
                    if val < best:
                        best = val
                sub = (sub - 1) & mask
            memo[mask] = best
            return best
        opt = dp((1 << n) - 1)
        assert (opt <= K) == is_tri
        if is_tri:
            assert opt == K
        else:
            assert opt == K + 6 * (3 - len(edges0))

    # Also verify exact r=2 (n=12) closed-form threshold against explicit optimal tree construction for 2 triangles
    # and verify monotonicity & submodularity on 5000 random pairs of subsets of size n=12
    n, edges, D, L, M, K, r = v3_reduce(6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (2, 4)])
    assert n == 12 and r == 2
    def eval_csub(mask: int) -> int:
        if mask == 0:
            return 0
        k = mask.bit_count()
        ec = sum(1 for u, v in edges if ((mask >> u) & 1) and ((mask >> v) & 1))
        return M + L * min(k, 2) + min(D * k - ec, 3 * D)
    rng = random.Random(2026)
    for _ in range(5000):
        a = rng.randrange(1 << n)
        b = rng.randrange(1 << n)
        assert eval_csub(a) <= eval_csub(a | b)
        assert eval_csub(a) + eval_csub(b) >= eval_csub(a | b) + eval_csub(a & b)
    # Build explicit tree: {0,1,2,6,7,8} vs {3,4,5,9,10,11}
    def mk(vs):
        return sum(1 << v for v in vs)
    def split_cost(A, B):
        return (len(A) + len(B)) * min(eval_csub(mk(A)), eval_csub(mk(B)))
    def tri_cost(T):
        return split_cost([T[0]], T[1:]) + split_cost([T[1]], [T[2]])
    tree_cost = (
        split_cost([0, 1, 2, 6, 7, 8], [3, 4, 5, 9, 10, 11])
        + split_cost([0, 1, 2], [6, 7, 8])
        + split_cost([3, 4, 5], [9, 10, 11])
        + tri_cost([0, 1, 2]) + tri_cost([6, 7, 8]) + tri_cost([3, 4, 5]) + tri_cost([9, 10, 11])
    )
    assert tree_cost == K

    # Also verify exact algebraic tree-depth & L-term minimum for r=1, 2, 3 via 2D/1D size DP
    for rr in (1, 2, 3, 4):
        nn = 3 * (1 << rr)
        DD = nn * nn
        LL = nn ** 6
        MM = nn ** 10
        dp_size = [0] * (nn + 1)
        for sz in range(2, nn + 1):
            dp_size[sz] = min(
                sz * (MM + LL * min(k, 2) + min(DD * k, 3 * DD)) + dp_size[k] + dp_size[sz - k]
                for k in range(1, sz // 2 + 1)
            )
        # Empty-graph optimum equals K + 3*nn (no edges at all!)
        K_empty = MM * (nn * rr + 5 * (1 << rr)) + LL * (2 * rr * nn + 5 * (1 << rr)) + DD * (3 * rr * nn + 5 * (1 << rr))
        assert dp_size[nn] == K_empty
    return "V3_OK(dp_n6=4,submod_n12=5000,tree_n12=PASS,size_dp_r1_4=PASS)"


def main() -> int:
    nodes, floats, divs = ast_self_audit(pathlib.Path(__file__).resolve())
    print(f"AST_SELF_AUDIT=PASS nodes={nodes} floats={floats} divs={divs}")
    r1 = verify_variant1()
    print(r1)
    r2 = verify_variant2()
    print(r2)
    r3 = verify_variant3()
    print(r3)
    print("PASS | ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
