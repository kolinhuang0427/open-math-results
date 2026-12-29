"""Pure-integer zero-float verifier for goles-noual-dmtcs2762-circuit-schedule-classes."""

import ast
import sys


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_ops = (
        ast.Add,
        ast.Sub,
        ast.Mult,
        ast.UAdd,
        ast.USub,
        ast.Not,
        ast.And,
        ast.Or,
        ast.Eq,
        ast.NotEq,
        ast.Lt,
        ast.LtE,
        ast.Gt,
        ast.GtE,
        ast.In,
        ast.NotIn,
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float constant found")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("Disallowed operator: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, (ast.UAdd, ast.USub, ast.Not)):
                raise AssertionError("Disallowed unary op: " + type(node.op).__name__)
        elif isinstance(node, ast.BoolOp):
            if not isinstance(node.op, allowed_ops):
                raise AssertionError("Disallowed bool op")
        elif isinstance(node, ast.Compare):
            for op in node.ops:
                if not isinstance(op, allowed_ops):
                    raise AssertionError("Disallowed compare op: " + type(op).__name__)


def build_pascal(max_n):
    tri = [[0] * (max_n + 1) for _ in range(max_n + 1)]
    for n in range(max_n + 1):
        tri[n][0] = 1
        for k in range(1, n + 1):
            tri[n][k] = tri[n - 1][k - 1] + tri[n - 1][k]
    return tri


def comb(tri, n, k):
    if k < 0 or k > n:
        return 0
    return tri[n][k]


def alt_sign(d):
    s = 1
    for _ in range(d):
        s = -s
    return s


def pow2(e):
    val = 1
    for _ in range(e):
        val = val * 2
    return val


def next_idx(i, n):
    j = i + 1
    if j == n:
        return 0
    return j


def fubini(tri, n):
    # F_n = sum_{r=1}^n r! * S(n, r)
    s2 = [[0] * (n + 1) for _ in range(n + 1)]
    s2[0][0] = 1
    for i in range(1, n + 1):
        for r in range(1, i + 1):
            s2[i][r] = r * s2[i - 1][r] + s2[i - 1][r - 1]
    fact = 1
    total = 0
    for r in range(1, n + 1):
        fact = fact * r
        total = total + fact * s2[n][r]
    return total


def weights_w(tri, n):
    w = []
    for j in range(1, n + 1):
        acc = 0
        for r in range(j, n + 1):
            acc = acc + alt_sign(r - j) * comb(tri, r, j)
        w.append(acc)
    return w


def all_words_proper(n):
    words = []
    cur = [0] * n

    def rec(idx, ones):
        if idx == n:
            if ones < n:
                words.append(tuple(cur))
            return
        cur[idx] = 0
        rec(idx + 1, ones)
        cur[idx] = 1
        rec(idx + 1, ones + 1)

    rec(0, 0)
    return words


def all_supersets_proper(w):
    n = len(w)
    zeros = [i for i in range(n) if w[i] == 0]
    out = []
    cur = list(w)

    def rec(pos, ones):
        if pos == len(zeros):
            if ones < n:
                out.append(tuple(cur))
            return
        idx = zeros[pos]
        cur[idx] = 0
        rec(pos + 1, ones)
        cur[idx] = 1
        rec(pos + 1, ones + 1)

    base_ones = sum(w)
    rec(0, base_ones)
    return out


def path_component_sizes(t_word):
    n = len(t_word)
    # Every 0 marks the end of a directed path component.
    sizes = []
    first_zero = -1
    for i in range(n):
        if t_word[i] == 0:
            first_zero = i
            break
    if first_zero < 0:
        raise AssertionError("T must be a proper subset")
    length = 0
    for step in range(1, n + 1):
        idx = first_zero + step
        if idx >= n:
            idx = idx - n
        length = length + 1
        if t_word[idx] == 0:
            sizes.append(length)
            length = 0
    if sum(sizes) != n:
        raise AssertionError("Component sizes do not sum to n")
    return sizes


def theorem1_sr_and_size(tri, w):
    n = len(w)
    k = sum(w)
    supers = all_supersets_proper(w)
    ej = [0] * n
    for t_word in supers:
        sign = alt_sign(sum(t_word) - k)
        comp = path_component_sizes(t_word)
        for j in range(1, n + 1):
            prod = 1
            for c in comp:
                prod = prod * comb(tri, j, c)
            ej[j - 1] = ej[j - 1] + sign * prod
    sr = []
    for r in range(1, n + 1):
        val = 0
        for j in range(1, r + 1):
            val = val + alt_sign(r - j) * comb(tri, r, j) * ej[j - 1]
        sr.append(val)
    w_vec = weights_w(tri, n)
    total_w = 0
    for j in range(1, n + 1):
        total_w = total_w + w_vec[j - 1] * ej[j - 1]
    if total_w != sum(sr):
        raise AssertionError("Theorem 1 weight sum mismatch")
    return ej, sr, total_w


def theorem2_ej_sr_size(tri, w, w_vec):
    n = len(w)
    ej = []
    for j in range(1, n + 1):
        mat = [[1 if a == b else 0 for b in range(j)] for a in range(j)]
        for bit in w:
            nxt = [[0] * j for _ in range(j)]
            if bit == 1:
                for a in range(j):
                    s = 0
                    for b in range(j):
                        nxt[a][b] = s
                        s = s + mat[a][b]
            else:
                for a in range(j):
                    s = 0
                    for b in range(j - 1, -1, -1):
                        s = s + mat[a][b]
                        nxt[a][b] = s
            mat = nxt
        tr = 0
        for a in range(j):
            tr = tr + mat[a][a]
        ej.append(tr)
    sr = []
    for r in range(1, n + 1):
        val = 0
        for j in range(1, r + 1):
            val = val + alt_sign(r - j) * comb(tri, r, j) * ej[j - 1]
        sr.append(val)
    total = 0
    for j in range(1, n + 1):
        total = total + w_vec[j - 1] * ej[j - 1]
    if total != sum(sr):
        raise AssertionError("Theorem 2 weight sum mismatch")
    return ej, sr, total


def brute_force_schedules(n):
    sr_map = {}
    schedules = []
    cur = [0] * n

    def rec(idx):
        if idx == n:
            mx = 0
            for v in cur:
                if v > mx:
                    mx = v
            r = mx + 1
            seen = [0] * r
            for v in cur:
                seen[v] = 1
            if sum(seen) == r:
                w = tuple(1 if cur[i] < cur[next_idx(i, n)] else 0 for i in range(n))
                if w not in sr_map:
                    sr_map[w] = [0] * n
                sr_map[w][r - 1] = sr_map[w][r - 1] + 1
                schedules.append((tuple(cur), w))
            return
        for v in range(n):
            cur[idx] = v
            rec(idx + 1)

    rec(0)
    return sr_map, schedules


def verify_goles_noual_prop31(n, schedules):
    # Verify Proposition 3.1(i): F_s == F_r iff inv(s) == inv(r) on canonical + and - circuits.
    configs = []
    cur = [0] * n

    def gen_cfg(idx):
        if idx == n:
            configs.append(tuple(cur))
            return
        cur[idx] = 0
        gen_cfg(idx + 1)
        cur[idx] = 1
        gen_cfg(idx + 1)

    gen_cfg(0)
    for is_neg in (False, True):
        by_inv = {}
        for s, w in schedules:
            # Compute sequential update order levels 0..n-1
            mx = 0
            for v in s:
                if v > mx:
                    mx = v
            transitions = []
            for x in configs:
                y = list(x)
                for level in range(mx + 1):
                    snap = list(y)
                    for i in range(n):
                        if s[i] == level:
                            prev = i - 1
                            if prev < 0:
                                prev = n - 1
                            val = snap[prev]
                            if is_neg and i == 0:
                                val = 1 - val
                            y[i] = val
                transitions.append(tuple(y))
            sig = tuple(transitions)
            if w in by_inv:
                if by_inv[w] != sig:
                    raise AssertionError("Same inv gave different dynamics")
            else:
                by_inv[w] = sig
        seen_sigs = {}
        for w, sig in by_inv.items():
            if sig in seen_sigs:
                raise AssertionError("Different inv gave identical dynamics")
            seen_sigs[sig] = w


def theorem3_consec_sr(tri, n, k):
    sr = [0] * n
    if k == 0:
        sr[0] = 1
        return sr
    for r in range(k + 1, n + 1):
        sr[r - 1] = comb(tri, r - 2, k - 1) * comb(tri, n - 1, r - 1)
    return sr


def theorem3_riordan(tri, m, k):
    if k == 0:
        return 1
    total = 0
    for i in range(m - k + 1):
        total = total + comb(tri, k + i - 1, i) * pow2(i)
    return total


def build_a112857(max_m):
    t = [[0] * (max_m + 1) for _ in range(max_m + 1)]
    for m in range(max_m + 1):
        t[m][0] = 1
        if m >= 1:
            t[m][m] = 1
        for k in range(1, m):
            t[m][k] = 2 * t[m - 1][k] + t[m - 1][k - 1]
    return t


def is_consecutive(w):
    n = len(w)
    k = sum(w)
    if k == 0 or k == n - 1:
        return True
    runs = 0
    for i in range(n):
        prev = i - 1
        if prev < 0:
            prev = n - 1
        if w[i] == 1 and w[prev] == 0:
            runs = runs + 1
    return runs == 1


def verify_injection_block(a, b, c, j):
    mapped = 0
    for x in range(j):
        for y in range(j):
            seen = {}

            def rec_v(idx, seq):
                if idx == b:
                    for u0 in range(seq[-1] + 1):
                        rec_u(seq + [u0], 1)
                    return
                hi = x if idx == 0 else seq[-1]
                for v in range(hi + 1):
                    rec_v(idx + 1, seq + [v])

            def rec_u(seq, u_idx):
                nonlocal mapped
                if u_idx == a + c:
                    if seq[-1] >= y:
                        return
                    v = seq[:b]
                    u = seq[b:]
                    if v[0] <= u[a]:
                        p = u[: a + 1]
                        qr = v[:]
                        r_tail = u[a + 1 :]
                        case = 1
                    else:
                        p = u[1 : a + 1] + [v[0]]
                        qr = v[1:] + [u[0]]
                        r_tail = u[a + 1 :]
                        case = 2
                    out = tuple(p + qr + r_tail)
                    if x < p[0]:
                        raise AssertionError("x >= p_0 failed")
                    for i in range(a):
                        if not (p[i] < p[i + 1]):
                            raise AssertionError("p chain failed")
                    if p[-1] < qr[0]:
                        raise AssertionError("p_a >= q_1 failed")
                    for i in range(b - 1):
                        if qr[i] < qr[i + 1]:
                            raise AssertionError("q chain failed")
                    if c == 1:
                        if not (qr[-1] < y):
                            raise AssertionError("r_0 < y failed")
                    else:
                        if not (qr[-1] < r_tail[0]):
                            raise AssertionError("r_0 < r_1 failed")
                        for i in range(c - 2):
                            if not (r_tail[i] < r_tail[i + 1]):
                                raise AssertionError("r tail failed")
                        if not (r_tail[-1] < y):
                            raise AssertionError("r_{c-1} < y failed")
                    if sorted(out) != sorted(seq):
                        raise AssertionError("Multiset not preserved")
                    if case == 1 and not (p[0] <= qr[-1]):
                        raise AssertionError("Case 1 signature failed")
                    if case == 2 and not (p[0] > qr[-1]):
                        raise AssertionError("Case 2 signature failed")
                    if out in seen:
                        raise AssertionError("Injection collision")
                    seen[out] = 1
                    mapped = mapped + 1
                    return
                for uval in range(seq[-1] + 1, j):
                    rec_u(seq + [uval], u_idx + 1)

            rec_v(0, [])
    return mapped


def verify_reversal_sym(sr_by_word):
    for w, sr in sr_by_word.items():
        n = len(w)
        rev = tuple(w[n - 1 - i] for i in range(n))
        if sr_by_word[rev] != sr:
            raise AssertionError("Reversal symmetry failed")


def main():
    ast_audit(__file__)
    tri = build_pascal(20)
    a112 = build_a112857(12)

    # 1. Check n = 1 edge case
    w1 = weights_w(tri, 1)
    _, sr1, sz1 = theorem1_sr_and_size(tri, (0,))
    _, sr2, sz2 = theorem2_ej_sr_size(tri, (0,), w1)
    if sr1 != [1] or sr2 != [1] or sz1 != 1 or sz2 != 1 or fubini(tri, 1) != 1:
        raise AssertionError("n=1 failed")

    # 2. Check brute force + Proposition 3.1 (n=2..4) + Theorems 1, 2, 3, 4 for n=2..5
    for n in range(2, 6):
        bf_map, schedules = brute_force_schedules(n)
        if n <= 4:
            verify_goles_noual_prop31(n, schedules)
        words = all_words_proper(n)
        w_vec = weights_w(tri, n)
        if len(bf_map) != len(words):
            raise AssertionError("Class count mismatch")
        total = 0
        for w in words:
            ej1, sr1, sz1 = theorem1_sr_and_size(tri, w)
            ej2, sr2, sz2 = theorem2_ej_sr_size(tri, w, w_vec)
            if ej1 != ej2 or sr1 != sr2 or sz1 != sz2:
                raise AssertionError("Thm 1 vs Thm 2 mismatch")
            if bf_map[w] != sr1:
                raise AssertionError("Brute force mismatch")
            k = sum(w)
            cs = theorem3_consec_sr(tri, n, k)
            for r in range(n):
                if sr1[r] < cs[r]:
                    raise AssertionError("Thm 4(1) failed")
            if is_consecutive(w):
                if sr1 != cs or sz1 != a112[n - 1][k]:
                    raise AssertionError("Thm 3 failed")
            else:
                if sz1 <= a112[n - 1][k]:
                    raise AssertionError("Thm 4(2) strictness failed")
            total = total + sz1
        if total != fubini(tri, n):
            raise AssertionError("Fubini sum mismatch")
        verify_reversal_sym(bf_map)

    # 3. Check n = 6, 7 across ALL 2^n - 1 classes (Thm 1 == Thm 2, Fubini sum, Thm 3, Thm 4, Corollary)
    for n in (6, 7):
        words = all_words_proper(n)
        w_vec = weights_w(tri, n)
        sr_by_word = {}
        total = 0
        for w in words:
            ej1, sr1, sz1 = theorem1_sr_and_size(tri, w)
            ej2, sr2, sz2 = theorem2_ej_sr_size(tri, w, w_vec)
            if ej1 != ej2 or sr1 != sr2 or sz1 != sz2:
                raise AssertionError("Thm 1 vs Thm 2 mismatch at n=" + str(n))
            sr_by_word[w] = sr1
            k = sum(w)
            cs = theorem3_consec_sr(tri, n, k)
            for r in range(n):
                if sr1[r] < cs[r]:
                    raise AssertionError("Thm 4(1) failed at n=" + str(n))
            if is_consecutive(w):
                if sr1 != cs or sz1 != a112[n - 1][k]:
                    raise AssertionError("Thm 3 failed at n=" + str(n))
            else:
                if sz1 <= a112[n - 1][k]:
                    raise AssertionError("Thm 4(2) strictness failed at n=" + str(n))
            if 1 <= k <= n - 1:
                lb = comb(tri, n - 2, k - 1) * pow2(n - k - 1)
                if sz1 < lb:
                    raise AssertionError("Thm 4(3) lb failed")
            if 1 <= k <= n - 2:
                if sz1 < 2 * n - 3:
                    raise AssertionError("Thm 4(3) 2n-3 failed")
            total = total + sz1
        if total != fubini(tri, n):
            raise AssertionError("Fubini sum mismatch at n=" + str(n))
        verify_reversal_sym(sr_by_word)

    # 4. Check Theorem 3 (consec closed forms + recurrence + Thm 2) for n=2..10
    for n in range(2, 11):
        w_vec = weights_w(tri, n)
        for k in range(n):
            w = (0,) * (n - k) + (1,) * k
            _, sr2, sz2 = theorem2_ej_sr_size(tri, w, w_vec)
            cs = theorem3_consec_sr(tri, n, k)
            rv = theorem3_riordan(tri, n - 1, k)
            av = a112[n - 1][k]
            if sr2 != cs or sz2 != sum(cs) or sz2 != rv or sz2 != av:
                raise AssertionError("Thm 3 extended mismatch")
            if k == 1 and sz2 != pow2(n - 1) - 1:
                raise AssertionError("k=1 special case failed")
            if n >= 3 and k == n - 2 and sz2 != 2 * n - 3:
                raise AssertionError("k=n-2 special case failed")
            if k == n - 1 and sz2 != 1:
                raise AssertionError("k=n-1 special case failed")

    # 5. Check known sample values reported in PROOF.md table
    checks = [
        ((0, 1, 0, 1), 11),
        ((0, 0, 1, 0, 1), 45),
        ((0, 1, 0, 1, 1), 23),
        ((0, 0, 1, 0, 0, 1), 189),
        ((0, 0, 0, 1, 0, 1), 145),
        ((0, 0, 1, 0, 1, 1), 127),
        ((0, 1, 0, 0, 1, 1), 127),
        ((0, 1, 0, 1, 0, 1), 289),
        ((0, 1, 0, 1, 1, 1), 39),
        ((0, 1, 1, 0, 1, 1), 61),
    ]
    for w, expected in checks:
        w_vec = weights_w(tri, len(w))
        _, _, sz = theorem2_ej_sr_size(tri, w, w_vec)
        if sz != expected:
            raise AssertionError("Table check failed for " + str(w))

    # 6. Exhaustively verify the multiset-preserving injection Phi from Theorem 4
    total_mapped = 0
    for a in (1, 2, 3):
        for b in (1, 2, 3):
            for c in (1, 2, 3):
                if a + b + c <= 6:
                    total_mapped = total_mapped + verify_injection_block(a, b, c, 4)
    if total_mapped <= 0:
        raise AssertionError("No injection cases checked")

    print("ALL_CHECKS_PASSED")
    print("injection_paths_verified=" + str(total_mapped))
    print("fubini_1_to_7=" + str([fubini(tri, n) for n in range(1, 8)]))


if __name__ == "__main__":
    main()
