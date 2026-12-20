#!/usr/bin/env python3
"""Exact zero-float verification of the polynomial-time Dubuc algorithm
for finding reset words of length <= (n-1)^2 in synchronizing circular DFAs.

Implements the exact algorithm of PROOF.md using pure integer arithmetic
(Bareiss fraction-free Gaussian elimination for rank testing, exact integer DP
and backward conditional-expectation selection for RecoverPositiveWord).
"""
import random
from fractions import Fraction


def apply_word_state(q, w, trans):
    for ch in w:
        q = trans[ch][q]
    return q


def apply_word_inv(S, w, trans):
    cur = set(S)
    for ch in reversed(w):
        g = trans[ch]
        cur = {q for q in range(len(g)) if g[q] in cur}
    return cur


def is_reset(w, trans, n):
    target = apply_word_state(0, w, trans)
    for q in range(1, n):
        if apply_word_state(q, w, trans) != target:
            return False
    return True


def is_circular_letter(g):
    n = len(g)
    seen = 0
    cur = 0
    while seen < n:
        cur = g[cur]
        seen += 1
        if cur == 0:
            break
    return seen == n and cur == 0


def find_circular_letter(trans):
    for ch, g in trans.items():
        if is_circular_letter(g):
            return ch
    return None


def is_synchronizing(n, trans):
    if n <= 1:
        return True
    alpha = list(trans.keys())
    for i in range(n):
        for j in range(i + 1, n):
            start = (i, j)
            stack = [start]
            vis = {start}
            found = False
            while stack:
                u, v = stack.pop()
                for ch in alpha:
                    nu, nv = trans[ch][u], trans[ch][v]
                    if nu == nv:
                        found = True
                        break
                    p = (nu, nv) if nu < nv else (nv, nu)
                    if p not in vis:
                        vis.add(p)
                        stack.append(p)
                if found:
                    break
            if not found:
                return False
    return True


def vec_mul_letter(v, g):
    n = len(v)
    res = [0] * n
    for i, val in enumerate(v):
        if val:
            res[g[i]] += val
    return res


def vec_shift_c(v, c_pow, h):
    """Apply [c]^h in O(n) using precomputed permutation c_pow[h][i] = i * c^h."""
    n = len(v)
    if h == 0:
        return list(v)
    p = c_pow[h % n]
    res = [0] * n
    for i, val in enumerate(v):
        if val:
            res[p[i]] += val
    return res


def vec_mul_word(v, w, trans):
    cur = list(v)
    for ch in w:
        cur = vec_mul_letter(cur, trans[ch])
    return cur


def u_vec(g):
    n = len(g)
    res = [-1] * n
    for tgt in g:
        res[tgt] += 1
    return res


def bareiss_rank(rows):
    """Exact rank over Q of an integer matrix via Bareiss fraction-free elimination."""
    if not rows:
        return 0
    m = len(rows)
    n = len(rows[0])
    A = [list(r) for r in rows]
    r = 0
    prev_pivot = 1
    for col in range(n):
        if r >= m:
            break
        piv_row = None
        for i in range(r, m):
            if A[i][col] != 0:
                piv_row = i
                break
        if piv_row is None:
            continue
        if piv_row != r:
            A[r], A[piv_row] = A[piv_row], A[r]
        piv = A[r][col]
        for i in range(r + 1, m):
            ai_col = A[i][col]
            for j in range(col + 1, n):
                num = piv * A[i][j] - ai_col * A[r][j]
                assert num % prev_pivot == 0, "Bareiss exact division failed!"
                A[i][j] = num // prev_pivot
            A[i][col] = 0
        prev_pivot = piv
        r += 1
    return r


def fraction_rank(rows):
    """Independent reference rank over Q using fractions.Fraction."""
    if not rows:
        return 0
    m = len(rows)
    n = len(rows[0])
    A = [[Fraction(x) for x in r] for r in rows]
    r = 0
    for col in range(n):
        if r >= m:
            break
        piv_row = None
        for i in range(r, m):
            if A[i][col] != 0:
                piv_row = i
                break
        if piv_row is None:
            continue
        A[r], A[piv_row] = A[piv_row], A[r]
        piv = A[r][col]
        for i in range(r + 1, m):
            if A[i][col] != 0:
                fac = A[i][col] / piv
                for j in range(col, n):
                    A[i][j] -= fac * A[r][j]
        r += 1
    return r


def is_independent(basis_vecs, v):
    return bareiss_rank(basis_vecs + [v]) > len(basis_vecs)


def precompute_c_powers(c_perm):
    n = len(c_perm)
    c_pow = [list(range(n))]
    for _ in range(1, n):
        prev = c_pow[-1]
        c_pow.append([c_perm[prev[i]] for i in range(n)])
    return c_pow


def recover_positive_word(n, trans, c, c_pow, f, r, w, S_set, uf, stats=None):
    assert 0 <= r <= n - 2
    assert len(w) <= n - 2
    if r == 0:
        for h0 in range(n):
            vh = vec_shift_c(uf, c_pow, h0)
            if sum(vh[i] for i in S_set) > 0:
                res = (f,) + (c,) * h0
                assert len(res) <= n
                assert len(apply_word_inv(S_set, res, trans)) > len(S_set)
                if stats is not None:
                    stats['rec_r0'] += 1
                return res
        raise AssertionError("r=0 recovery failed!")

    # Factor w = c^{t0} g1 c^{t1} ... gr c^{tr}
    gs = []
    ts = []
    cnt = 0
    for ch in w:
        if ch == c:
            cnt += 1
        else:
            ts.append(cnt)
            gs.append(ch)
            cnt = 0
    ts.append(cnt)
    assert len(gs) == r
    B_r = n - 1 - r
    assert sum(ts) < B_r

    # Exact integer DP: V_j(B) = sum_{h0+...+hj <= B} uf[c^{h0} g1 ... gj c^{hj}]
    V = []
    row0 = []
    acc = [0] * n
    for B in range(B_r + 1):
        term = vec_shift_c(uf, c_pow, B)
        acc = [acc[i] + term[i] for i in range(n)]
        row0.append(acc)
    V.append(row0)
    max_entry = max(abs(x) for x in row0[-1])
    for j in range(1, r):
        gj = trans[gs[j - 1]]
        prev = V[j - 1]
        rowj = []
        for B in range(B_r + 1):
            z = vec_mul_letter(prev[0], gj)
            for m in range(1, B + 1):
                z = vec_shift_c(z, c_pow, 1)
                tmp = vec_mul_letter(prev[m], gj)
                z = [z[i] + tmp[i] for i in range(n)]
            rowj.append(z)
            me = max(abs(x) for x in z)
            if me > max_entry:
                max_entry = me
        V.append(rowj)
    # Check bit-size bound from PROOF.md Section 5: |entry| <= (n-1) * 2^n
    assert max_entry <= (n - 1) * (1 << n)

    # Backward deterministic conditional-expectation selection
    q = [1 if i in S_set else 0 for i in range(n)]
    B_cur = B_r
    mode = 'zero'
    h_star = [None] * (r + 1)
    for j in range(r, -1, -1):
        vals = []
        if j >= 1:
            gj = trans[gs[j - 1]]
            for h in range(B_cur + 1):
                vec = vec_shift_c(vec_mul_letter(V[j - 1][B_cur - h], gj), c_pow, h)
                vals.append(sum(vec[i] * q[i] for i in range(n)))
        else:
            for h in range(B_cur + 1):
                vec = vec_shift_c(uf, c_pow, h)
                vals.append(sum(vec[i] * q[i] for i in range(n)))
        if mode == 'zero':
            assert sum(vals) == 0, f"Zero invariant violated at j={j}: sum={sum(vals)}"
        else:
            assert sum(vals) > 0, f"Pos invariant violated at j={j}: sum={sum(vals)}"
        pos = [h for h, val in enumerate(vals) if val > 0]
        if pos:
            chosen = pos[0]
            mode = 'pos'
        else:
            assert mode == 'zero' and all(val == 0 for val in vals)
            assert j >= 1, "Reached j=0 with all zeros!"
            chosen = ts[j]
            assert 0 <= chosen <= B_cur
        h_star[j] = chosen
        B_cur -= chosen
        if j >= 1:
            step_w = (gs[j - 1],) + (c,) * chosen
            q = [q[apply_word_state(i, step_w, trans)] for i in range(n)]

    assert mode == 'pos'
    assert sum(h_star) <= B_r
    w_res = (c,) * h_star[0]
    for i in range(1, r + 1):
        w_res += (gs[i - 1],) + (c,) * h_star[i]
    full_w = (f,) + w_res
    assert len(full_w) <= n
    assert len(apply_word_inv(S_set, full_w, trans)) > len(S_set)
    if stats is not None:
        stats['rec_by_r'][r] = stats['rec_by_r'].get(r, 0) + 1
        stats['max_rec_r'] = max(stats['max_rec_r'], r)
    return full_w


def find_extending_word(n, trans, c, c_pow, S, stats=None):
    S_set = set(S)
    alpha = list(trans.keys())
    non_c = [a for a in alpha if a != c]
    u_vecs = {f: u_vec(trans[f]) for f in alpha}
    # Verify exact l1 bound from PROOF.md Section 1
    for f, uv in u_vecs.items():
        assert sum(abs(x) for x in uv) <= 2 * (n - 1)
    basis = {f: [] for f in alpha}  # list of (word_tuple, int_vec)
    stab = {f: False for f in alpha}

    for r in range(n - 1):
        for f in alpha:
            if stab[f]:
                continue
            uf = u_vecs[f]
            if r == 0:
                if all(x == 0 for x in uf):
                    stab[f] = True
                    continue
                b_vecs = []
                delta = []
                for h in range(n):
                    vh = vec_shift_c(uf, c_pow, h)
                    if is_independent(b_vecs, vh):
                        b_vecs.append(vh)
                        basis[f].append(((c,) * h, vh))
                        delta.append(((c,) * h, vh))
                    else:
                        break
                assert len(basis[f]) >= 1
                assert all(len(ww) <= len(basis[f]) - 1 for ww, _ in delta)
            else:
                prev_basis = list(basis[f])
                prev_vecs = [v for _, v in prev_basis]
                prev_dim = len(prev_vecs)
                tmp_vecs = list(prev_vecs)
                for _, bv in prev_basis:
                    for g in non_c:
                        vg = vec_mul_letter(bv, trans[g])
                        for h in range(n):
                            vh = vec_shift_c(vg, c_pow, h)
                            if is_independent(tmp_vecs, vh):
                                tmp_vecs.append(vh)
                dim_r = len(tmp_vecs)
                d_r = dim_r - prev_dim
                if d_r == 0:
                    stab[f] = True
                    continue
                b_vecs = list(prev_vecs)
                delta = []
                for bw, bv in prev_basis:
                    for g in non_c:
                        vg = vec_mul_letter(bv, trans[g])
                        for h in range(d_r):
                            vh = vec_shift_c(vg, c_pow, h)
                            if is_independent(b_vecs, vh):
                                ww = bw + (g,) + (c,) * h
                                assert len(ww) <= dim_r - 1 <= n - 2
                                assert sum(1 for ch in ww if ch != c) == r
                                b_vecs.append(vh)
                                basis[f].append((ww, vh))
                                delta.append((ww, vh))
                assert len(b_vecs) == dim_r

            for ww, vv in delta:
                val = sum(vv[i] for i in S_set)
                if val > 0:
                    res = (f,) + ww
                    assert len(res) <= n
                    assert len(apply_word_inv(S_set, res, trans)) > len(S_set)
                    if stats is not None:
                        stats['direct'] += 1
                        stats['max_r'] = max(stats['max_r'], r)
                    return res
                if val < 0:
                    if stats is not None:
                        stats['max_r'] = max(stats['max_r'], r)
                    return recover_positive_word(n, trans, c, c_pow, f, r, ww, S_set, uf, stats)

    raise AssertionError("No extending word found (automaton not synchronizing?)")


def circular_reset(n, trans, stats=None):
    assert is_synchronizing(n, trans)
    if n == 1:
        return ()
    c = find_circular_letter(trans)
    assert c is not None, "Automaton is not circular!"
    c_pow = precompute_c_powers(trans[c])

    # Step 3: find non-permutation letter f0 and state q with |q f0^{-1}| >= 2
    init = None
    for f0, g in trans.items():
        buckets = {}
        for q, tgt in enumerate(g):
            buckets.setdefault(tgt, set()).add(q)
        for tgt, pre in buckets.items():
            if len(pre) >= 2:
                init = ((f0,), pre, tgt)
                break
        if init is not None:
            break
    assert init is not None
    w_res, S, target = init
    steps = 0
    while len(S) < n:
        v = find_extending_word(n, trans, c, c_pow, S, stats)
        assert 1 <= len(v) <= n
        S_next = apply_word_inv(S, v, trans)
        assert len(S_next) > len(S)
        S = S_next
        w_res = v + w_res
        steps += 1
    assert steps <= n - 2
    assert len(w_res) <= (n - 1) ** 2
    assert is_reset(w_res, trans, n)
    assert all(apply_word_state(q, w_res, trans) == target for q in range(n))
    return w_res


def cerny(n):
    return {
        'a': [(i + 1) % n for i in range(n)],
        'b': [1 if i == 0 else i for i in range(n)],
    }


def main():
    stats = {'direct': 0, 'rec_r0': 0, 'rec_by_r': {}, 'max_r': -1, 'max_rec_r': -1}

    # 1. Cross-check Bareiss exact rank vs Fraction Gaussian elimination
    rng = random.Random(20261220)
    for _ in range(80):
        m = rng.randint(1, 10)
        n = rng.randint(1, 10)
        if rng.random() < 0.5:
            # Low-rank integer matrix
            rk_src = rng.randint(1, min(m, n))
            base = [[rng.randint(-5, 5) for _ in range(n)] for _ in range(rk_src)]
            mat = []
            for _i in range(m):
                coeffs = [rng.randint(-3, 3) for _ in range(rk_src)]
                mat.append([sum(coeffs[t] * base[t][j] for t in range(rk_src)) for j in range(n)])
        else:
            mat = [[rng.randint(-9, 9) for _ in range(n)] for _ in range(m)]
        assert bareiss_rank(mat) == fraction_rank(mat)
    print("CHECK 1: Bareiss rank == Fraction rank (80 random matrices) OK")

    # 2. Edge cases n = 1, n = 2, and ALL binary circular DFAs for n = 2 and n = 3
    w1 = circular_reset(1, {'a': [0]}, stats)
    assert w1 == () and len(w1) == 0
    cnt2 = 0
    for b0 in range(2):
        for b1 in range(2):
            tr = {'a': [1, 0], 'b': [b0, b1]}
            if is_synchronizing(2, tr):
                w = circular_reset(2, tr, stats)
                assert len(w) <= 1
                cnt2 += 1
    cnt3 = 0
    for b0 in range(3):
        for b1 in range(3):
            for b2 in range(3):
                tr = {'a': [1, 2, 0], 'b': [b0, b1, b2]}
                if is_synchronizing(3, tr):
                    w = circular_reset(3, tr, stats)
                    assert len(w) <= 4
                    cnt3 += 1
    print(f"CHECK 2: n=1 plus exhaustive binary circular n=2 ({cnt2} sync) & n=3 ({cnt3} sync) OK")

    # 3. Cerny family C_n for n = 2..16
    for n in range(2, 17):
        w = circular_reset(n, cerny(n), stats)
        assert len(w) <= (n - 1) ** 2
    print(f"CHECK 3: Cerny family n=2..16 OK (stats={stats})")

    # 4. Concrete r = 2 case-3 recovery witness (n = 8, ternary)
    tr_r2 = {
        'a': [(i + 1) % 8 for i in range(8)],
        'b': [0, 2, 0, 2, 4, 6, 4, 6],
        'p': [6, 1, 2, 3, 4, 5, 0, 7],
    }
    st_r2 = {'direct': 0, 'rec_r0': 0, 'rec_by_r': {}, 'max_r': -1, 'max_rec_r': -1}
    w_r2 = circular_reset(8, tr_r2, st_r2)
    assert len(w_r2) <= 49 and st_r2['rec_by_r'].get(2, 0) >= 1
    print(f"CHECK 4: Concrete r=2 recovery witness OK (len={len(w_r2)}, stats={st_r2})")

    # 5. Random & structured circular DFAs (incl. composite n, perms, parallel letters, rank n-1)
    tested_rand = 0
    for trial in range(350):
        n = rng.choice([4, 5, 6, 8, 9, 10, 12, 14, 15, 16])
        k = rng.choice([2, 3, 4])
        tr = {'a': [(i + 1) % n for i in range(n)]}
        for j in range(1, k):
            kind = rng.random()
            if kind < 0.25 and j == k - 1:
                # Duplicate letter or extra permutation
                if rng.random() < 0.3:
                    tr[chr(ord('a') + j)] = list(tr['a'])
                else:
                    p = list(range(n))
                    rng.shuffle(p)
                    tr[chr(ord('a') + j)] = p
            elif kind < 0.7:
                # Rank n-1 letter
                g = list(range(n))
                rng.shuffle(g)
                u, v = rng.sample(range(n), 2)
                g[u] = g[v]
                tr[chr(ord('a') + j)] = g
            else:
                tr[chr(ord('a') + j)] = [rng.randrange(n) for _ in range(n)]
        if not is_synchronizing(n, tr):
            continue
        circular_reset(n, tr, stats)
        tested_rand += 1
    print(f"CHECK 5: Random/structured circular DFAs ({tested_rand} sync) OK (stats={stats})")

    # 6. Direct verification of Lemma 3 (zero-sum simplex identity & DP == brute force)
    lem3_checks = 0
    for n in [5, 6, 7, 8]:
        a = [(i + 1) % n for i in range(n)]
        c_pow = precompute_c_powers(a)
        b = [rng.randrange(n) for _ in range(n)]
        p = [rng.randrange(n) for _ in range(n)]
        tr = {'a': a, 'b': b, 'p': p}
        uf = u_vec(b)
        for r in range(min(5, n)):
            # Compute L_{r-1}(b) basis independently
            l_basis = []
            if r >= 1:
                layer = []
                for h in range(n):
                    vh = vec_shift_c(uf, c_pow, h)
                    if is_independent(l_basis, vh):
                        l_basis.append(vh)
                        layer.append(vh)
                for _step in range(r - 1):
                    nxt = []
                    for lv in layer:
                        for g_ch in ['b', 'p']:
                            vg = vec_mul_letter(lv, tr[g_ch])
                            for h in range(n):
                                vh = vec_shift_c(vg, c_pow, h)
                                if is_independent(l_basis, vh):
                                    l_basis.append(vh)
                                    nxt.append(vh)
                    layer = nxt
            # Test both non-c and c letters in gs (verifies Lemma 3 handles g_i = c too!)
            gs = [rng.choice(['a', 'b', 'p']) for _ in range(r)]
            B_r = n - 1 - r
            # Compute sum via Horner DP
            row = [None] * (B_r + 1)
            acc = [0] * n
            for B in range(B_r + 1):
                term = vec_shift_c(uf, c_pow, B)
                acc = [acc[i] + term[i] for i in range(n)]
                row[B] = acc
            for j in range(1, r + 1):
                gj = tr[gs[j - 1]]
                new_row = []
                for B in range(B_r + 1):
                    z = vec_mul_letter(row[0], gj)
                    for m in range(1, B + 1):
                        z = vec_shift_c(z, c_pow, 1)
                        tmp = vec_mul_letter(row[m], gj)
                        z = [z[i] + tmp[i] for i in range(n)]
                    new_row.append(z)
                row = new_row
            total = row[B_r]
            assert not is_independent(l_basis, total), f"Lemma 3 failed n={n} r={r} gs={gs}"
            if r <= 3:
                brute = [0] * n
                def rec(idx, rem, cur_v):
                    if idx == r:
                        for h in range(rem + 1):
                            vv = vec_shift_c(cur_v, c_pow, h)
                            for i in range(n):
                                brute[i] += vv[i]
                        return
                    for h in range(rem + 1):
                        rec(idx + 1, rem - h, vec_mul_letter(vec_shift_c(cur_v, c_pow, h), tr[gs[idx]]))
                rec(0, B_r, uf)
                assert brute == total
            lem3_checks += 1
    print(f"CHECK 6: Lemma 3 zero-sum & DP==brute ({lem3_checks} cases, incl. g_i=c) OK")

    print(f"SUMMARY: direct={stats['direct']} rec_r0={stats['rec_r0']} rec_by_r={stats['rec_by_r']} max_r={stats['max_r']} max_rec_r={stats['max_rec_r']}")
    print("PASS")


if __name__ == '__main__':
    main()
