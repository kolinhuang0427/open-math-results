"""Independent zero-float verifier for the quadratic (1/4)n^2 + (1/2)n - 7/4 lower bound
for binary synchronizing automata without involutions (arXiv:2508.15655v4 Item A8,
shattering Ananichev 2010's n + floor(n/2) - 2 bound) in
targets/volkov-2508.15655-a8-no-involutions/PROOF.md.

Written strictly from Item A8 and PROOF.md without reading the author's
verify.py or scratch notes. Pure int arithmetic (zero floats, zero ast.Div).
"""

from __future__ import annotations

import ast
from collections import deque
import random
import sys
from typing import List, Set, Tuple


def build_Im(m: int, r_pad: int = 0) -> Tuple[int, List[int], List[int]]:
    """States: 0..m-1 = T (-m..-1), m..2m-1 = C (0..m-1), 2m = s, 2m+1..2m+r_pad = q1..q_r."""
    assert m >= 3 and m % 2 == 1 and r_pad >= 0
    n = 2 * m + 1 + r_pad
    s = 2 * m
    da = [0] * n
    db = [0] * n
    for idx in range(2 * m):
        j = idx - m  # j in -m..m-1
        # b
        if j <= m - 2:
            db[idx] = (j + 1) + m
        else:
            db[idx] = 0 + m  # m-1 -> 0
        # a
        if j < 0:
            da[idx] = idx
        elif j <= m - 2:
            da[idx] = (j - m) + m
        else:
            da[idx] = s
    da[s] = s
    db[s] = s
    for i in range(1, r_pad + 1):
        qi = 2 * m + i
        tgt = 0 if i == 1 else qi - 1  # -m is index 0
        da[qi] = tgt
        db[qi] = tgt
    return n, da, db


def check_monoid_involution_free(n: int, da: List[int], db: List[int]) -> int:
    """BFS the entire transition monoid and verify q == f(f(q)) => q == f(q) for EVERY f, q."""
    id_t = tuple(range(n))
    seen: Set[Tuple[int, ...]] = {id_t}
    dq = deque([id_t])
    while dq:
        f = dq.popleft()
        for q in range(n):
            fq = f[q]
            if f[fq] == q:
                assert fq == q, f"involution found: q={q}, f(q)={fq}"
        for g in (da, db):
            fg = tuple(g[x] for x in f)
            if fg not in seen:
                seen.add(fg)
                dq.append(fg)
    return len(seen)


def check_window_lemma(m: int) -> None:
    n, da, db = build_Im(m, 0)
    s = 2 * m
    # Verify (Q \ {s}) * a * b^d == W_{min(d, m)}
    cur = {da[i] for i in range(n) if i != s and da[i] != s}
    assert cur == set(range(m))  # T = -m..-1 (indices 0..m-1)
    for d in range(m + 3):
        k = min(d, m)
        # W_k in shifted indices: [-m+k, k-1] + m = [k, m+k-1]
        assert cur == set(range(k, m + k))
        # Single element per fiber mod m
        res = [(idx - m) % m for idx in cur]
        assert len(res) == len(set(res)) == m
        cur = {db[i] for i in cur}


def check_phi_lipschitz(m: int, exhaustive_reachable: bool) -> int:
    n, da, db = build_Im(m, 0)
    s = 2 * m
    s_bit = 1 << s

    def phi(mask: int) -> int:
        non_s = mask & ~s_bit
        if non_s == 0:
            return 0
        # Fibers: r in 0..m-1 has r-m at idx=r, r at idx=r+m
        k_cnt = 0
        min_d = 2 * m
        for r in range(m):
            has_t = (non_s >> r) & 1
            has_c = (non_s >> (r + m)) & 1
            if has_t or has_c:
                k_cnt += 1
                dr = (2 * m - 1 - r) if has_t else (m - 1 - r)
                if dr < min_d:
                    min_d = dr
        return (k_cnt - 1) * (m + 2) + min_d + 1

    def step(mask: int, tr: List[int]) -> int:
        nxt = 0
        tmp = mask
        while tmp:
            lsb = tmp & -tmp
            i = lsb.bit_length() - 1
            tmp ^= lsb
            nxt |= 1 << tr[i]
        return nxt

    full = (1 << n) - 1
    assert phi(full) == m * m + 2 * m - 1
    assert phi(s_bit) == 0

    checked = 0
    if exhaustive_reachable:
        seen = {full}
        dq = deque([full])
        while dq:
            st = dq.popleft()
            fs = phi(st)
            sa = step(st, da)
            sb = step(st, db)
            assert phi(sa) >= fs - 1
            assert phi(sb) >= fs - 1
            checked += 1
            if sa not in seen:
                seen.add(sa)
                dq.append(sa)
            if sb not in seen:
                seen.add(sb)
                dq.append(sb)
    else:
        rng = random.Random(250815655 + m)
        for _ in range(5000):
            st = rng.randrange(1, 1 << n)
            fs = phi(st)
            assert phi(step(st, da)) >= fs - 1
            assert phi(step(st, db)) >= fs - 1
            checked += 1
    return checked


def check_reset_word_and_bfs(m: int, do_bfs: bool) -> int:
    n, da, db = build_Im(m, 0)
    s = 2 * m
    # W = b^m (a b^{m+1})^{m-1} a
    w = "b" * m + ("a" + "b" * (m + 1)) * (m - 1) + "a"
    assert len(w) == m * m + 2 * m - 1
    assert 4 * len(w) == n * n + 2 * n - 7
    cur = set(range(n))
    for ch in w:
        tr = da if ch == "a" else db
        cur = {tr[i] for i in cur}
    assert cur == {s}

    if not do_bfs:
        return len(w)
    full = (1 << n) - 1
    seen = {full}
    dq = deque([(full, 0)])
    while dq:
        st, dist = dq.popleft()
        if st.bit_count() == 1:
            assert dist == m * m + 2 * m - 1
            return dist
        for tr in (da, db):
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

    # 1. Full transition-monoid involution-freeness on I_3 (n=7) and I_3^{(1)} (n=8)
    n3, da3, db3 = build_Im(3, 0)
    m3 = check_monoid_involution_free(n3, da3, db3)
    n3p, da3p, db3p = build_Im(3, 1)
    m3p = check_monoid_involution_free(n3p, da3p, db3p)

    # 2. Window lemma for odd m = 3..15
    for m in range(3, 16, 2):
        check_window_lemma(m)

    # 3. 1-Lipschitz potential Phi (exhaustive reachable m=3,5,7; 5,000 random m=9,11)
    phi_counts = {}
    for m in (3, 5, 7, 9, 11):
        phi_counts[m] = check_phi_lipschitz(m, exhaustive_reachable=(m <= 7))

    # 4. Reset word W for odd m = 3..41 (n=7..83) and exact BFS for m=3,5,7
    bfs_res = {}
    for m in range(3, 42, 2):
        rt = check_reset_word_and_bfs(m, do_bfs=(m <= 7))
        if m <= 7:
            bfs_res[2 * m + 1] = rt

    # 5. Corollary for ALL n = 7..40 (strictly beating Ananichev n + floor(n/2) - 2 and >= (n^2 - 4n - 4)/4)
    for n in range(7, 41):
        # Write n = 2m + 1 + r with m >= 3 odd and r in {0,1,2,3}
        found = None
        for r in range(4):
            rem = n - 1 - r
            if rem % 2 == 0:
                mc = rem // 2
                if mc >= 3 and mc % 2 == 1:
                    found = (mc, r)
                    break
        assert found is not None
        mc, r = found
        np, dap, dbp = build_Im(mc, r)
        assert np == n
        # Check b^r W resets I_m^{(r)} to {s}
        w_full = "b" * (r + mc) + ("a" + "b" * (mc + 1)) * (mc - 1) + "a"
        cur = set(range(n))
        for ch in w_full:
            tr = dap if ch == "a" else dbp
            cur = {tr[i] for i in cur}
        assert cur == {2 * mc}
        lb = mc * mc + 2 * mc - 1
        assert 4 * lb >= n * n - 4 * n - 4
        assert lb > n + (n // 2) - 2

    print(
        f"PASS: zero-float/zero-Div check OK; "
        f"monoid_sizes=(I3:{m3}, I3+1:{m3p}), "
        f"windows_m3..15=OK, phi={phi_counts}, "
        f"W_m3..41=OK, exact_bfs={bfs_res}, cor_n7..40=OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
