"""Independent zero-float verifier for Volkov (2026) Item A6 / Szykuła-Vorel (2016)
binary Eulerian synchronizing automata for all even n = 4k >= 8 in
targets/volkov-2508.15655-binary-eulerian-even/PROOF.md.

Written strictly from primary definitions and PROOF.md without reading the author's
verify.py or scratch notes. Zero floats, zero '/'.
"""

from __future__ import annotations

import ast
from collections import deque
import sys
from typing import FrozenSet, List, Tuple


def delta_a(k: int, i: int) -> int:
    if i in (0, 1):
        return 0
    return 4 * k + 1 - i


def delta_b(k: int, i: int) -> int:
    if i <= 2 * k - 2:
        return 2 * k - i
    if i in (2 * k - 1, 2 * k):
        return 1
    return 6 * k - i


def inv_maps(k: int) -> Tuple[List[List[int]], List[List[int]]]:
    n = 4 * k
    inv_a: List[List[int]] = [[] for _ in range(n)]
    inv_b: List[List[int]] = [[] for _ in range(n)]
    for i in range(n):
        inv_a[delta_a(k, i)].append(i)
        inv_b[delta_b(k, i)].append(i)
    return inv_a, inv_b


def preimage(inv_m: List[List[int]], S: FrozenSet[int]) -> FrozenSet[int]:
    out = set()
    for q in S:
        out.update(inv_m[q])
    return frozenset(out)


def cyc_int(n: int, x: int, m: int) -> FrozenSet[int]:
    if m == 0:
        return frozenset()
    if m == n:
        return frozenset(range(n))
    return frozenset((x + d) % n for d in range(m))


def check_eulerian_sc_and_ba(k: int) -> None:
    n = 4 * k
    inv_a, inv_b = inv_maps(k)
    for q in range(n):
        assert len(inv_a[q]) + len(inv_b[q]) == 2
    assert inv_a[0] == [0, 1] and inv_a[1] == []
    assert inv_b[0] == [] and inv_b[1] == [2 * k - 1, 2 * k]
    for q in range(2, n):
        assert inv_a[q] == [(1 - q) % n]
        assert inv_b[q] == [(2 * k - q) % n]

    # Check ba formula
    for i in range(n):
        ba = delta_a(k, delta_b(k, i))
        if i <= 2 * k - 2:
            assert ba == i + 2 * k + 1
        elif i in (2 * k - 1, 2 * k):
            assert ba == 0
        else:
            assert ba == i - (2 * k - 1)
    for i in range(2 * k - 1):
        baba = delta_a(k, delta_b(k, delta_a(k, delta_b(k, i))))
        assert baba == i + 2

    # BFS forward & backward from 0
    seen_f = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for v in (delta_a(k, u), delta_b(k, u)):
            if v not in seen_f:
                seen_f.add(v)
                dq.append(v)
    assert len(seen_f) == n

    seen_r = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for v in inv_a[u] + inv_b[u]:
            if v not in seen_r:
                seen_r.add(v)
                dq.append(v)
    assert len(seen_r) == n


def check_lemma1(k: int) -> None:
    n = 4 * k
    inv_a, inv_b = inv_maps(k)
    for m in range(1, n):
        xm = (1 - m) % n
        ym = 1
        assert xm != ym
        for x in range(n):
            C = cyc_int(n, x, m)
            aC = preimage(inv_a, C)
            bC = preimage(inv_b, C)
            if x == xm:
                assert aC == cyc_int(n, 0, m + 1)
                assert bC == cyc_int(n, 2 * k + 1, m - 1)
            elif x == ym:
                assert bC == cyc_int(n, (2 * k - m) % n, m + 1)
                assert aC == cyc_int(n, (1 - m) % n, m - 1)
            else:
                fa = (2 - x - m) % n
                fb = (2 * k + 1 - x - m) % n
                assert aC == cyc_int(n, fa, m)
                assert bC == cyc_int(n, fb, m)


def pos_m(k: int, m: int, x: int) -> int:
    n = 4 * k
    assert 2 <= m <= n - 1
    cm = ((2 * k - 1) * (2 - m)) % n
    um = ((2 * k - 1) * x) % n
    if m % 2 == 0:
        assert cm == (m - 2) % n
        u0 = (m - 2) // 2
        tm = (um - u0) % n
    else:
        assert (cm + 1) % n == (2 * k + m - 1) % n
        u0 = ((cm + 1) % n) // 2
        tm = (u0 - um) % n
    if tm == 0:
        return 0
    if tm <= 2 * k:
        return 2 * tm - 1
    return 2 * (n - tm)


def check_lemma2(k: int) -> None:
    n = 4 * k
    assert ((2 * k - 1) * (2 * k - 1)) % n == 1
    for m in range(2, n):
        p_map = [pos_m(k, m, x) for x in range(n)]
        assert sorted(p_map) == list(range(n))
        inv_p = [0] * n
        for x, p in enumerate(p_map):
            inv_p[p] = x

        def fa(x: int) -> int:
            return (2 - x - m) % n

        def fb(x: int) -> int:
            return (2 * k + 1 - x - m) % n

        for x in range(n):
            assert abs(p_map[fa(x)] - p_map[x]) <= 1
            assert abs(p_map[fb(x)] - p_map[x]) <= 1

        for r in range(n - 1):
            xr, xr1 = inv_p[r], inv_p[r + 1]
            if (m + r) % 2 == 0:
                assert fb(xr) == xr1 and fb(xr1) == xr
            else:
                assert fa(xr) == xr1 and fa(xr1) == xr

        for end_r in (0, n - 1):
            xe = inv_p[end_r]
            if m % 2 == 0:
                assert fa(xe) == xe
            else:
                assert fb(xe) == xe

        # Portal coordinates
        Am = 0
        Bm = (2 * k + 1 - m) % n
        xm = (1 - m) % n
        ym = 1
        got = (p_map[Am], p_map[Bm], p_map[xm], p_map[ym])
        if m % 2 == 0:
            exp = (m - 2, m - 1, 4 * k - m, 4 * k - 1 - m)
        elif m <= 2 * k - 1:
            exp = (2 * k - 2 + m, 2 * k - 1 + m, 2 * k - m, 2 * k - 1 - m)
        elif m == 2 * k + 1:
            exp = (0, 0, 4 * k - 1, 4 * k - 2)
        else:
            exp = (m - 2 * k - 2, m - 2 * k - 1, 6 * k - m, 6 * k - 1 - m)
        assert got == exp, f"k={k} m={m}: got={got} != exp={exp}"


def build_D_and_F(k: int) -> Tuple[List[int], List[int], List[int]]:
    n = 4 * k
    Delta = [0] * n
    for m in range(2, n):
        if m <= 2 * k and m % 2 == 0:
            Delta[m] = 4 * k + 2 - 2 * m
        elif m <= 2 * k - 1 and m % 2 == 1:
            Delta[m] = 2 * m
        elif m == 2 * k + 1:
            Delta[m] = 4 * k - 1
        elif m <= 4 * k - 2 and m % 2 == 0:
            Delta[m] = 2 * m - 4 * k
        else:
            Delta[m] = 8 * k + 2 - 2 * m

    D = [0] * (n + 1)
    D[2] = 1
    D[3] = 4 * k - 2
    assert D[3] == D[2] + Delta[2] - 1
    for m in range(3, n):
        D[m + 1] = D[m] + Delta[m]
    assert D[n] == 8 * k * k - 3 == (n * n - 6) // 2 == (n * n - 5) // 2

    F = [0] * n
    for m in range(2, n):
        if m in (2 * k, n - 1):
            F[m] = D[m + 1] - 1
        else:
            F[m] = D[m + 1]
    return Delta, D, F


def phi(k: int, D: List[int], F: List[int], x: int, m: int) -> int:
    n = 4 * k
    if m == 1:
        return 0
    if m == n:
        return D[n]
    p = pos_m(k, m, x)
    Dm, Fm = D[m], F[m]
    if m == 2:
        if p <= 1:
            return 1
        if p <= n - 3:
            return p
        return D[3]
    if m <= 2 * k and m % 2 == 0:
        if p <= m - 2:
            return Dm
        if p <= n - 1 - m:
            return Dm + p - (m - 2)
        return Fm
    if m <= 2 * k - 1 and m % 2 == 1:
        if p >= 2 * k - 1 + m:
            return Dm
        if p >= 2 * k - m:
            return Dm + (2 * k - 1 + m) - p
        return Fm
    if m == 2 * k + 1:
        if p <= n - 2:
            return Dm + p
        return Fm
    if m <= 4 * k - 2 and m % 2 == 0:
        if p >= m - 1:
            return Dm
        if p >= n - m:
            return Dm + (m - 1) - p
        return Fm
    # odd m in [2k+3, 4k-1]
    if p <= m - 2 * k - 2:
        return Dm
    if p <= 6 * k - 1 - m:
        return Dm + p - (m - 2 * k - 2)
    return Fm


def check_lemma3(k: int) -> None:
    n = 4 * k
    _, D, F = build_D_and_F(k)
    for m in range(1, n):
        xm = (1 - m) % n
        ym = 1
        for x in range(n):
            cur = phi(k, D, F, x, m)
            if x == xm:
                targets = [(0, m + 1), (2 * k + 1, m - 1)]
            elif x == ym:
                targets = [((2 * k - m) % n, m + 1), ((1 - m) % n, m - 1)]
            else:
                targets = [((2 - x - m) % n, m), ((2 * k + 1 - x - m) % n, m)]
            for nx, nm in targets:
                if nm == 0:
                    continue
                nxt = phi(k, D, F, nx, nm)
                assert nxt - cur <= 1, f"k={k} ({x},{m})->({nx},{nm}): {cur}->{nxt}"


def check_wk_and_stages(k: int) -> None:
    n = 4 * k
    inv_a, inv_b = inv_maps(k)

    # Exact backward stage words v_2..v_{4k-1}
    V = "b" + ("ab" * (2 * k - 2)) + "b"  # v_2 = b (ab)^{2k-2} b = (ba)^{2k-2} bb
    assert V == "ba" * (2 * k - 2) + "bb"
    for j in range(1, k):
        # v_{2j+1} = (ba)^{2j+1}
        V += "ba" * (2 * j + 1)
        # v_{2j+2} = (ba)^{2k - 2(j+1)} bb
        V += "ba" * (2 * k - 2 * (j + 1)) + "bb"
    # v_{2k+1} = (ab)^{2k-1} b
    V += "ab" * (2 * k - 1) + "b"
    for j in range(1, k):
        # v_{2k+2j} = (ba)^{2j}
        V += "ba" * (2 * j)
        # v_{2k+2j+1} = (ba)^{2k-1-2j} bb
        V += "ba" * (2 * k - 1 - 2 * j) + "bb"

    V_formula = (
        ("ba" * (2 * k - 2) + "bb")
        + ("ba" * (2 * k - 1) + "bb") * (k - 2)
        + ("ba" * (2 * k - 1) + "b")
        + ("ba" * (2 * k - 1) + "bb") * k
    )
    assert V == V_formula

    wk = (
        ("bb" + "ab" * (2 * k - 1)) * k
        + ("b" + "ab" * (2 * k - 1))
        + ("bb" + "ab" * (2 * k - 1)) * (k - 2)
        + ("bb" + "ab" * (2 * k - 2))
    )
    assert V[::-1] == wk
    assert len(wk) == 8 * k * k - 3 == (n * n - 6) // 2

    # Trace backward V on cyclic interval ({1}, length 1) -> Q
    x, m = 1, 1
    for ch in V:
        assert m >= 1
        xm = (1 - m) % n
        ym = 1
        if ch == "a":
            if x == xm:
                x, m = 0, m + 1
            elif x == ym:
                x, m = (1 - m) % n, m - 1
            else:
                x = (2 - x - m) % n
        else:
            if x == xm:
                x, m = 2 * k + 1, m - 1
            elif x == ym:
                x, m = (2 * k - m) % n, m + 1
            else:
                x = (2 * k + 1 - x - m) % n
    assert m == n

    # Trace forward wk on full state set Q -> {1}
    cur = set(range(n))
    for ch in wk:
        fn = delta_a if ch == "a" else delta_b
        cur = {fn(k, i) for i in cur}
    assert cur == {1}, f"k={k}: wk reset to {cur}"


def exact_rt_backward_bfs(k: int) -> int:
    """Exact reset threshold via full backward BFS over cyclic intervals (exact = power set)."""
    n = 4 * k
    inv_a, inv_b = inv_maps(k)
    full = (1 << n) - 1
    seen = set()
    dq = deque()
    for q in range(n):
        st = 1 << q
        seen.add(st)
        dq.append((st, 0))
    while dq:
        st, dist = dq.popleft()
        if st == full:
            return dist
        for inv_m in (inv_a, inv_b):
            nxt = 0
            tmp = st
            while tmp:
                lsb = tmp & -tmp
                q = lsb.bit_length() - 1
                tmp ^= lsb
                for p in inv_m[q]:
                    nxt |= 1 << p
            if nxt != 0 and nxt not in seen:
                seen.add(nxt)
                dq.append((nxt, dist + 1))
    raise AssertionError("not synchronizing")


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

    for k in range(2, 16):
        check_eulerian_sc_and_ba(k)
    for k in range(2, 8):
        check_lemma1(k)
    for k in range(2, 13):
        check_lemma2(k)
        check_lemma3(k)
    for k in range(2, 21):
        check_wk_and_stages(k)

    # Exact backward BFS for n = 8, 12, 16, 20
    bfs_res = {}
    for k in (2, 3, 4, 5):
        rt = exact_rt_backward_bfs(k)
        assert rt == 8 * k * k - 3
        bfs_res[4 * k] = rt

    # Verify Gusev (2011) strict gap for n = 4k, k = 2..50
    for k in range(2, 51):
        n = 4 * k
        assert (n * n - 6) // 2 - (n * n - 3 * n + 4) // 2 == (3 * n - 10) // 2 > 0

    print(
        f"PASS: zero-float/zero-Div check OK; "
        f"eulerian_sc=k2..15, lem1=k2..7, lem2_3=k2..12, "
        f"wk_stages=k2..20(n=8..80), exact_bfs={bfs_res}, gusev_gap=k2..50"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
