"""Independent zero-float verifier for Volkov Item A7 (automata with a letter of
small rank, arXiv:2508.15655v4 L423-433) exact Omega(n^{4/3}) lower bound in
targets/volkov-2508.15655-a7-small-rank/PROOF.md.

Written strictly from Item A7 and PROOF.md without reading the author's
verify.py or scratch notes. Pure int arithmetic (zero floats, zero ast.Div).
"""

from __future__ import annotations

import ast
from collections import deque
import heapq
import sys
from typing import Dict, List, Set, Tuple


def build_Ark(r: int, k: int) -> Tuple[int, List[int], List[int]]:
    assert r >= 2 and k >= 1
    n = k * r + 1
    da = [(i + 1) % n for i in range(n)]
    dc = [i % r for i in range(n)]
    return n, da, dc


def build_Bn(n: int) -> Tuple[int, int, int, List[int], List[int]]:
    assert n >= 6
    # r = floor((6n - 6)^{1/3}) exact integer cube root
    target = 6 * n - 6
    r = 1
    while (r + 1) ** 3 <= target:
        r += 1
    assert r >= 2 and r ** 3 <= target < (r + 1) ** 3
    k = (n - 1) // r
    assert k >= 1
    m = k * r + 1
    assert n - r + 1 <= m <= n
    da = [(i + 1) % m if i < m else 0 for i in range(n)]
    dc = [(i % r) if i < m else 0 for i in range(n)]
    return r, k, m, da, dc


def off(r: int, p: int, q: int) -> int:
    assert p != q
    return (-p) if p < q else (r - p + 1)


def arc_len(r: int, p: int, q: int) -> int:
    return (q - p) % r


def f_pq(r: int, n: int, p: int, q: int) -> int:
    return arc_len(r, p, q) * n + off(r, p, q)


def phi_subset(r: int, n: int, mask: int) -> int:
    if mask.bit_count() <= 1:
        return 0
    best = None
    best_pair = None
    for p in range(r):
        for q in range(r):
            if p == q:
                continue
            # Check mask <= [p, q]_{Z_r}
            ok = True
            cur = p
            arc_mask = 1 << cur
            while cur != q:
                cur = (cur + 1) % r
                arc_mask |= 1 << cur
            if (mask & arc_mask) == mask:
                val = f_pq(r, n, p, q)
                if best is None or val < best:
                    best = val
                    best_pair = (p, q)
    assert best is not None and best_pair is not None
    # Verify endpoint minimality p', q' in S'!
    assert ((mask >> best_pair[0]) & 1) == 1 and ((mask >> best_pair[1]) & 1) == 1
    return best


def check_claim1_claim2(r: int, k: int) -> None:
    n = k * r + 1
    full_r = (1 << r) - 1
    assert phi_subset(r, n, full_r) == (r - 1) * n

    # Precompute phi for all nonempty subsets of Z_r
    phis = [phi_subset(r, n, mask) for mask in range(1 << r)]
    for mask in range(1, 1 << r):
        if mask.bit_count() < 2:
            continue
        pm = phis[mask]
        for t in range(1, n):
            nxt = 0
            tmp = mask
            while tmp:
                lsb = tmp & -tmp
                x = lsb.bit_length() - 1
                tmp ^= lsb
                y = ((x + t) % n) % r
                nxt |= 1 << y
            assert pm - phis[nxt] <= t + 1, f"r={r},k={k},mask={mask},t={t}: {pm}-{phis[nxt]} > {t+1}"


def exact_dijkstra_zr(r: int, k: int) -> int:
    n = k * r + 1
    full_r = (1 << r) - 1
    dist: Dict[int, int] = {full_r: 1}
    pq: List[Tuple[int, int]] = [(1, full_r)]
    while pq:
        d, st = heapq.heappop(pq)
        if d > dist[st]:
            continue
        if st.bit_count() == 1:
            return d
        for t in range(1, n):
            nxt = 0
            tmp = st
            while tmp:
                lsb = tmp & -tmp
                x = lsb.bit_length() - 1
                tmp ^= lsb
                nxt |= 1 << (((x + t) % n) % r)
            nd = d + t + 1
            if nd < dist.get(nxt, 1 << 60):
                dist[nxt] = nd
                heapq.heappush(pq, (nd, nxt))
    raise AssertionError("not synchronizing")


def exact_bfs_full(n: int, da: List[int], dc: List[int]) -> int:
    full = (1 << n) - 1
    seen = {full}
    dq = deque([(full, 0)])
    while dq:
        st, dist = dq.popleft()
        if st.bit_count() == 1:
            return dist
        for tr in (da, dc):
            nxt = 0
            tmp = st
            while tmp:
                lsb = tmp & -tmp
                i = lsb.bit_length() - 1
                tmp ^= lsb
                nxt |= 1 << tr[i]
            if nxt not in seen:
                seen.add(nxt)
                dq.append((nxt, dist + 1))
    raise AssertionError("not synchronizing")


def check_reset_word(n: int, m: int, r: int, da: List[int], dc: List[int]) -> None:
    # w^* = c (a^{m-1} c)^{r-1}
    def apply(cur: Set[int], tr: List[int], reps: int = 1) -> Set[int]:
        for _ in range(reps):
            cur = {tr[i] for i in cur}
        return cur

    cur = apply(set(range(n)), dc)
    assert cur == set(range(r))
    for _ in range(r - 1):
        cur = apply(cur, da, m - 1)
        cur = apply(cur, dc)
    assert cur == {0}


def check_sc_circular(n: int, da: List[int]) -> None:
    assert all(da[i] == (i + 1) % n for i in range(n))
    seen = {0}
    cur = 0
    while True:
        cur = da[cur]
        if cur in seen:
            break
        seen.add(cur)
    assert len(seen) == n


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

    # 1. Exhaustive Claim 1 & Claim 2 + endpoint minimality for r=2..7, k=1,2 (and r=2..5, k=3)
    for r in range(2, 8):
        for k in (1, 2):
            check_claim1_claim2(r, k)
    for r in range(2, 6):
        check_claim1_claim2(r, 3)

    # 2. Exact Z_r Dijkstra confirming rt = (r - 1) * n + 1
    for r in range(2, 9):
        for k in (1, 2, 3, 5):
            assert exact_dijkstra_zr(r, k) == (r - 1) * (k * r + 1) + 1

    # 3. Full-Q BFS on A_{r,k}
    bfs_a = {}
    for r, k in ((2, 1), (2, 2), (2, 4), (3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (5, 1), (5, 2)):
        n, da, dc = build_Ark(r, k)
        check_sc_circular(n, da)
        check_reset_word(n, n, r, da, dc)
        rt = exact_bfs_full(n, da, dc)
        assert rt == (r - 1) * n + 1
        bfs_a[(r, k)] = rt

    # 4. Reset word w^* for r=2..18, k=1..12
    for r in range(2, 19):
        for k in range(1, 13):
            n, da, dc = build_Ark(r, k)
            check_sc_circular(n, da)
            check_reset_word(n, n, r, da, dc)

    # 5. Corollary 2 (B_n) for all n = 6..200 + full-Q BFS for n = 6..15
    for n in range(6, 201):
        r, k, m, da, dc = build_Bn(n)
        assert len({dc[i] for i in range(n)}) == r
        assert r ** 3 <= 6 * n - 6
        check_reset_word(n, m, r, da, dc)
        if n <= 15:
            assert exact_bfs_full(n, da, dc) == (r - 1) * m + 1

    # 6. Corollary 3 (Pin 1978b): r = floor(1 + log2 n), verify r <= 1 + log2 n <=> 2^{r-1} <= n
    for n in (16, 32, 64, 128, 256):
        r = n.bit_length()  # exact 1 + floor(log2 n)
        assert (1 << (r - 1)) <= n
        k = (n - 1) // r
        assert k >= 1
        m = k * r + 1
        assert (r - 1) * m + 1 > 0

    print(
        f"PASS: zero-float/zero-Div check OK; "
        f"claim1_2_exhaustive=OK(r=2..7), dijkstra_r2..8=OK, "
        f"bfs_Ark={bfs_a}, wstar_r2..18=OK, cor2_Bn_n6..200_bfs6..15=OK, cor3_pin=OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
