#!/usr/bin/env python3
"""
Exact zero-float, zero-truediv Python verification suite for
`targets/brzozowski-1103.2986-factor-free-syntactic/PROOF.md`.

Checks:
- Suite 1 (BLY12 formulas & generators): Exact (N_n, O_n) counts for n=5..12 and
  generator closure <H_ff(n)> == W_ff(n) at n=5, 6.
- Suite 2 (Base cases n=5, 6, 7): Exhaustive Round-1 1-step conflict-pairing upper
  bound and strict uniqueness of W_ff(n) (21 < 25, 125 < 150, 1145 < 1361).
- Suite 3 (Exhaustive n=8 verification): Checks Lemma 1, Lemma 3, all 10 Supercase 2
  subcases + all 3 Supercase 3 cases on all 33,888 elements of B_ff(8), verifies
  ts notin B_ff(8) for Supercase 3, unique_s == 16,968, bad_coexisting_pairs == 0
  across all colliding buckets under 2-generator closure, and all 20 uniqueness witnesses.
- Suite 4 (AST purity): Zero float constants and zero ast.Div (`/`) operators.
"""

import ast
import math
import pathlib
from fractions import Fraction


def compute_sp_exact(max_m, max_h):
    T = [[Fraction(0)] * (max_m + 1) for _ in range(max_h + 1)]
    T[0][1] = Fraction(1)
    for h in range(1, max_h + 1):
        E = [Fraction(0)] * max_m
        E[0] = Fraction(1)
        for k in range(1, max_m):
            s = Fraction(0)
            for j in range(1, k + 1):
                s += j * T[h - 1][j] * E[k - j]
            E[k] = s * Fraction(1, k)
        for m in range(1, max_m + 1):
            T[h][m] = E[m - 1]
    sp = [[0] * (max_h + 1) for _ in range(max_m + 1)]
    for m in range(1, max_m + 1):
        f = math.factorial(m - 1)
        for h in range(0, max_h + 1):
            val = T[h][m] * f
            assert val.denominator == 1
            sp[m][h] = int(val)
    return sp


def partitions(total, parts):
    if parts == 0:
        if total == 0:
            yield ()
        return
    if parts == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for rest in partitions(total - x, parts - 1):
            yield (x,) + rest


def suite1_formulas_and_generators():
    print("Suite 1: Exact B_ff(n), W_ff(n) counts (n=5..12) & H_ff(n) generator closure (n=5, 6)")
    sp = compute_sp_exact(14, 14)
    expected_bff = {5: 31, 6: 246, 7: 2585, 8: 33888, 9: 533549}
    for n in range(5, 13):
        Nn = 0
        for k in range(0, n - 2):
            num_parts = max(0, k - 1) + 1
            base_seq = math.comb(n - 3, k) * math.factorial(k)
            s_inner = 0
            for tup in partitions(n - k - 3, num_parts):
                r = tup[-1]
                rs = tup[:-1]
                denom = math.factorial(r) * math.prod(math.factorial(x) for x in rs)
                mult = math.factorial(n - k - 3) // denom
                term = mult * ((r + 2) ** r)
                for j_idx, rj in enumerate(rs):
                    term *= sp[rj + 1][j_idx + 1]
                s_inner += term
            Nn += base_seq * s_inner

        On = 1
        for k in range(2, n - 1):
            base_seq = math.comb(n - 3, k - 1) * math.factorial(k - 1)
            num_parts = (k - 1) + 1
            s_inner = 0
            for tup in partitions(n - k - 2, num_parts):
                r = tup[-1]
                rs = tup[:-1]
                denom = math.factorial(r) * math.prod(math.factorial(x) for x in rs)
                mult = math.factorial(n - k - 2) // denom
                term = mult * sp[r + 1][k]
                for j_idx, rj in enumerate(rs):
                    term *= sp[rj + 1][j_idx + 1]
                s_inner += term
            On += base_seq * s_inner

        wff = (n - 1) ** (n - 3) + (n - 3) * (2 ** (n - 3)) + 1
        bff = Nn + On
        if n in expected_bff:
            assert bff == expected_bff[n]
        assert wff <= bff
        print(f"  n={n:2d}: |B_ff|={bff} (N_n={Nn}, O_n={On}), |W_ff|={wff}")

    for n in (5, 6):
        acc = n - 2
        dead = n - 1
        gens = []
        a1 = list(range(n))
        a1[0] = dead
        a1[acc] = dead
        for i in range(1, n - 3):
            a1[i] = i + 1
        a1[n - 3] = 1
        gens.append(tuple(a1))

        a2 = list(range(n))
        a2[0] = dead
        a2[acc] = dead
        a2[1], a2[2] = 2, 1
        gens.append(tuple(a2))

        a3 = list(range(n))
        a3[0] = dead
        a3[acc] = dead
        a3[n - 3] = 1
        gens.append(tuple(a3))

        for i in range(1, n - 2):
            b = list(range(n))
            b[0] = dead
            b[acc] = dead
            b[i] = acc
            gens.append(tuple(b))

        for p in range(1, n - 2):
            for mask in range(1 << (n - 3)):
                t = [dead] * n
                t[0] = p
                any_acc = False
                for bit in range(n - 3):
                    if (mask >> bit) & 1:
                        t[1 + bit] = acc
                        any_acc = True
                if any_acc:
                    gens.append(tuple(t))

        closed = set(gens)
        q = list(gens)
        idx = 0
        while idx < len(q):
            x = q[idx]
            idx += 1
            for g in gens:
                for nxt in (tuple(g[x[i]] for i in range(n)), tuple(x[g[i]] for i in range(n))):
                    if nxt not in closed:
                        closed.add(nxt)
                        q.append(nxt)
        expected_wff = (n - 1) ** (n - 3) + (n - 3) * (2 ** (n - 3)) + 1
        assert len(closed) == expected_wff
    print("Suite 1 PASS")


def in_bff(t, n):
    acc = n - 2
    dead = n - 1
    cur = list(t)
    for _ in range(n):
        c0 = cur[0]
        if c0 != dead:
            for i in range(1, dead):
                if cur[i] == c0:
                    return False
            if c0 == acc:
                for i in range(1, acc):
                    if cur[i] != dead:
                        return False
        cur = [t[cur[i]] for i in range(n)]
    return True


def suite2_base_cases_n5_n6_n7():
    print("Suite 2: Exhaustive base-case upper bound & strict uniqueness for n=5, 6, 7")
    expected_bounds = {5: (31, 25, 21), 6: (246, 150, 125), 7: (2585, 1361, 1145)}
    for n in (5, 6, 7):
        acc = n - 2
        dead = n - 1
        B = n - 1
        D = n - 2
        mult = [B ** i for i in range(D)]
        space = B ** D
        bff_flag = bytearray(space)
        wff_flag = bytearray(space)
        all_t = [None] * space
        valid = []
        for idx in range(space):
            t_list = []
            tmp = idx
            for _ in range(D):
                t_list.append((tmp % B) + 1)
                tmp //= B
            t_list.append(dead)
            t_list.append(dead)
            t = tuple(t_list)
            all_t[idx] = t
            if in_bff(t, n):
                bff_flag[idx] = 1
                valid.append(idx)
                is_wbf = (
                    (t[0] == dead)
                    or (t[0] == acc and all(t[i] != acc for i in range(1, acc)))
                    or (1 <= t[0] <= n - 3 and all(t[i] in (acc, dead) for i in range(1, acc)))
                )
                is_wff = (
                    (t[0] == dead)
                    or (t[0] == acc and all(t[i] == dead for i in range(1, n)))
                    or (1 <= t[0] <= n - 3 and all(t[i] in (acc, dead) for i in range(1, acc)))
                )
                assert is_wbf == is_wff
                if is_wff:
                    wff_flag[idx] = 1

        V = len(valid)
        wff_cnt = sum(wff_flag[idx] for idx in valid)
        compat1_rows = [0] * V
        for i in range(V):
            ti = all_t[valid[i]]
            row = 0
            for j in range(i, V):
                tj = all_t[valid[j]]
                c1 = 0
                for k in range(D):
                    c1 += (tj[ti[k]] - 1) * mult[k]
                if not bff_flag[c1]:
                    continue
                c2 = 0
                for k in range(D):
                    c2 += (ti[tj[k]] - 1) * mult[k]
                if not bff_flag[c2]:
                    continue
                row |= (1 << j)
            compat1_rows[i] = row
        for i in range(V):
            r = compat1_rows[i]
            for j in range(i + 1, V):
                if (r >> j) & 1:
                    compat1_rows[j] |= (1 << i)

        max_b = 0
        for u in range(V):
            if wff_flag[valid[u]]:
                continue
            nbr_mask = compat1_rows[u] & ~(1 << u)
            rem = nbr_mask
            pairs = 0
            while rem:
                lsb = rem & -rem
                a = lsb.bit_length() - 1
                rem ^= lsb
                non_a = rem & ~compat1_rows[a]
                if non_a:
                    lsb2 = non_a & -non_a
                    rem ^= lsb2
                    pairs += 1
            b = 1 + nbr_mask.bit_count() - pairs
            if b > max_b:
                max_b = b
        assert (V, wff_cnt, max_b) == expected_bounds[n]
        assert max_b < wff_cnt
        print(f"  n={n}: |B_ff|={V}, |W_ff|={wff_cnt}, Round-1 max_bound={max_b} < {wff_cnt}: PASS")
    print("Suite 2 PASS")


def suite3_exhaustive_n8():
    print("Suite 3: Exhaustive n=8 verification of Lemmas 1 & 3, Theorem 1 (phi), and Theorem 2 (witnesses)")
    n = 8
    acc = 6
    dead = 7
    B = 7
    D = 6
    QM = (1, 2, 3, 4, 5)
    mult = [B ** i for i in range(D)]
    space = B ** D  # 117649

    bff_flag = bytearray(space)
    wff_flag = bytearray(space)
    all_t = [None] * space
    bff_idx = []

    for idx in range(space):
        t0 = (idx % 7) + 1
        tmp = idx // 7
        t1 = (tmp % 7) + 1
        tmp //= 7
        t2 = (tmp % 7) + 1
        tmp //= 7
        t3 = (tmp % 7) + 1
        tmp //= 7
        t4 = (tmp % 7) + 1
        tmp //= 7
        t5 = (tmp % 7) + 1
        t = (t0, t1, t2, t3, t4, t5, 7, 7)
        all_t[idx] = t

        # Fast B_ff(8) check
        c0, c1, c2, c3, c4, c5 = t0, t1, t2, t3, t4, t5
        ok = True
        for _ in range(8):
            if c0 != 7:
                if c0 == c1 or c0 == c2 or c0 == c3 or c0 == c4 or c0 == c5 or c0 == 6:
                    if c0 == 6:
                        if c1 != 7 or c2 != 7 or c3 != 7 or c4 != 7 or c5 != 7:
                            ok = False
                            break
                    else:
                        ok = False
                        break
            c0, c1, c2, c3, c4, c5 = t[c0], t[c1], t[c2], t[c3], t[c4], t[c5]
        if ok:
            bff_flag[idx] = 1
            bff_idx.append(idx)
            is_wbf = (
                (t0 == 7)
                or (t0 == 6 and t1 != 6 and t2 != 6 and t3 != 6 and t4 != 6 and t5 != 6)
                or (1 <= t0 <= 5 and t1 >= 6 and t2 >= 6 and t3 >= 6 and t4 >= 6 and t5 >= 6)
            )
            is_wff = (
                (t0 == 7)
                or (t0 == 6 and t1 == 7 and t2 == 7 and t3 == 7 and t4 == 7 and t5 == 7)
                or (1 <= t0 <= 5 and t1 >= 6 and t2 >= 6 and t3 >= 6 and t4 >= 6 and t5 >= 6)
            )
            assert is_wbf == is_wff
            if is_wff:
                wff_flag[idx] = 1

    def encode(s):
        return (
            (s[0] - 1)
            + (s[1] - 1) * 7
            + (s[2] - 1) * 49
            + (s[3] - 1) * 343
            + (s[4] - 1) * 2401
            + (s[5] - 1) * 16807
        )

    def comp_idx(a, b):
        ta = all_t[a]
        tb = all_t[b]
        return (
            (tb[ta[0]] - 1)
            + (tb[ta[1]] - 1) * 7
            + (tb[ta[2]] - 1) * 49
            + (tb[ta[3]] - 1) * 343
            + (tb[ta[4]] - 1) * 2401
            + (tb[ta[5]] - 1) * 16807
        )

    def cycle_states(t):
        cs = set()
        for q in QM:
            cur = q
            path = []
            while cur < 6 and cur not in path:
                path.append(cur)
                cur = t[cur]
            if cur in path:
                pos = path.index(cur)
                if len(path) - pos >= 2:
                    cs.update(path[pos:])
        return sorted(cs)

    def indeg(t, q):
        c = 0
        for x in range(8):
            if t[x] == q:
                c += 1
        return c

    buckets = {}
    sup2_cnt = 0
    sup3_cnt = 0
    c35 = 0
    c322 = 0
    c323 = 0

    for idx in bff_idx:
        if wff_flag[idx]:
            cas = 0
            sidx = idx
        else:
            t = all_t[idx]
            p = t[0]
            x = p
            k = 0
            while t[x] < 6:
                x = t[x]
                k += 1
            s = list(t)
            s[0] = dead
            if t[x] == dead:
                sup2_cnt += 1
                cs = cycle_states(t)
                if cs:
                    r = cs[0]
                    s[p] = r
                    cur = p
                    for _ in range(1, k + 1):
                        nxt = t[cur]
                        s[nxt] = cur
                        cur = nxt
                    cas = 1
                elif k >= 1:
                    s[p] = p
                    cur = p
                    for _ in range(1, k + 1):
                        nxt = t[cur]
                        s[nxt] = cur
                        cur = nxt
                    cas = 2
                else:
                    fp1 = [q for q in QM if t[q] == q and indeg(t, q) == 1]
                    if len(fp1) >= 2:
                        f1, f2 = fp1[0], fp1[1]
                        s[f1] = f2
                        s[f2] = f1
                        s[p] = f2
                        cas = 3
                    else:
                        best_ell = -1
                        best_x = -1
                        for q in QM:
                            if indeg(t, q) == 0 and t[q] != q and t[q] < 6:
                                cur = q
                                ell = 0
                                while True:
                                    nxt = t[cur]
                                    if nxt == cur or nxt >= 6:
                                        break
                                    cur = nxt
                                    ell += 1
                                if ell > best_ell or (ell == best_ell and q < best_x):
                                    best_ell = ell
                                    best_x = q
                        if best_x != -1:
                            x0, ell = best_x, best_ell
                            xt = [x0]
                            for _ in range(ell + 1):
                                xt.append(t[xt[-1]])
                            if ell >= 2 and xt[ell + 1] == dead:
                                s[p] = xt[ell]
                                cas = 4
                            elif ell == 1 and xt[2] == dead and indeg(t, xt[1]) > 1:
                                y = min(q for q in range(8) if q != x0 and t[q] == xt[1])
                                s[p] = y
                                s[xt[1]] = x0
                                s[x0] = y
                                cas = 5
                            elif ell == 1 and xt[2] == dead and indeg(t, xt[1]) == 1:
                                s[p] = x0
                                s[xt[1]] = x0
                                s[x0] = acc if p < xt[1] else dead
                                cas = 6
                            elif xt[ell + 1] == acc:
                                s[p] = acc
                                cas = 7
                            else:
                                s[p] = xt[ell]
                                cas = 8
                        else:
                            f = [q for q in QM if t[q] == q][0]
                            rs = [q for q in QM if q != p and t[q] == dead]
                            if len(rs) >= 2:
                                s[p] = f
                                for pos, r_ in enumerate(rs):
                                    s[r_] = rs[(pos + 1) % len(rs)]
                                cas = 9
                            else:
                                qs = [q for q in QM if t[q] == acc]
                                assert len(qs) >= 2
                                s[p] = f
                                for pos, q_ in enumerate(qs):
                                    s[q_] = qs[pos - 1]
                                cas = 10
            else:
                sup3_cnt += 1
                assert not cycle_states(t)
                for q in QM:
                    assert t[q] != q
                    cur = q
                    for _ in range(k + 2):
                        cur = t[cur]
                    assert cur == dead
                if k >= 1:
                    s[p] = acc
                    cur = p
                    for _ in range(1, k + 1):
                        nxt = t[cur]
                        s[nxt] = cur
                        cur = nxt
                    cas = 11
                    c35 += 1
                else:
                    x0 = min(q for q in QM if t[q] < 6)
                    z = t[x0]
                    assert t[z] == dead and indeg(t, x0) == 0
                    if indeg(t, z) >= 2:
                        y = min(q for q in QM if q != x0 and t[q] == z)
                        s[x0] = z
                        s[z] = y
                        s[y] = x0
                        s[p] = y
                        cas = 12
                        c322 += 1
                    else:
                        s[p] = x0
                        s[z] = x0
                        s[x0] = z
                        cas = 13
                        c323 += 1
            sidx = encode(s)
            assert wff_flag[sidx] == 1
            if cas >= 11:
                assert bff_flag[comp_idx(idx, sidx)] == 0
        buckets.setdefault(sidx, []).append((cas, idx))

    def compatible(a, b):
        q = [a, b]
        seen = {a, b}
        pos = 0
        while pos < len(q):
            cur = q[pos]
            pos += 1
            for g in (a, b):
                c1 = comp_idx(cur, g)
                if not bff_flag[c1]:
                    return False
                if c1 not in seen:
                    seen.add(c1)
                    q.append(c1)
                c2 = comp_idx(g, cur)
                if not bff_flag[c2]:
                    return False
                if c2 not in seen:
                    seen.add(c2)
                    q.append(c2)
        return True

    bad_pairs = 0
    for lst in buckets.values():
        m = len(lst)
        if m <= 1:
            continue
        for i in range(m):
            for j in range(i + 1, m):
                if compatible(lst[i][1], lst[j][1]):
                    bad_pairs += 1

    assert len(bff_idx) == 33888
    assert len(buckets) == 16968
    assert sup2_cnt == 12940 and sup3_cnt == 3980
    assert (c35, c322, c323) == (3540, 140, 300)
    assert bad_pairs == 0

    witness_checks = 0
    for p1 in QM:
        for p2 in QM:
            if p1 == p2:
                continue
            rem = [q for q in QM if q != p1 and q != p2]
            r1, r2, r3 = rem[0], rem[1], rem[2]
            sw = list(range(8))
            sw[0] = dead
            sw[acc] = dead
            sw[dead] = dead
            sw[p1] = p2
            sw[r1] = p2
            sw[r2] = r3
            sw[r3] = r2
            sw_idx = encode(sw)
            assert wff_flag[sw_idx] == 1
            assert buckets[sw_idx] == [(0, sw_idx)]
            witness_checks += 1
    assert witness_checks == 20
    print(
        f"  n=8: |B_ff|={len(bff_idx)}, unique_s={len(buckets)}, "
        f"Sup2={sup2_cnt}, Sup3={sup3_cnt} (3.5:{c35}, 3.2.2:{c322}, 3.2.3:{c323}), "
        f"bad_coexisting_pairs={bad_pairs}, witness_checks={witness_checks}: PASS"
    )
    print("Suite 3 PASS")


def suite4_ast_purity():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = [
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    truedivs = [
        ast.dump(node)
        for node in ast.walk(tree)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)
    ] + [
        ast.dump(node)
        for node in ast.walk(tree)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div)
    ]
    assert floats == [], f"Found floats: {floats}"
    assert truedivs == [], f"Found truediv: {truedivs}"
    print(f"Suite 4: AST purity check (floats={floats}, truedivs={truedivs}): PASS")


def main():
    suite1_formulas_and_generators()
    suite2_base_cases_n5_n6_n7()
    suite3_exhaustive_n8()
    suite4_ast_purity()
    print("PASS")


if __name__ == "__main__":
    main()
