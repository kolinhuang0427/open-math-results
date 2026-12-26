"""Zero-float pure-integer verifier for Wang & Shallit (E-JC 5, 1998, #R35):
Complete enumeration of Fibonacci minimal words of order n via a single
weighted Matrix-Tree determinant M(n) = 4 * det(L_tilde_n) = 4 * t(H_n, s).

Pure integer arithmetic only:
  - Uses the division-free Samuelson-Berkowitz determinant algorithm.
  - Zero float / complex / Decimal / Fraction / '/' / '//' / '**' / pow / round.
  - Zero '%', divmod, bit shifts, bitwise ops, eval, exec, compile, __import__.
  - Imports strictly ['ast', 'sys'].
"""

import ast
import sys


def fib(k):
    """F_1 = F_2 = 1, F_k = F_{k-1} + F_{k-2} for k > 2."""
    a, b = 1, 1
    for _ in range(k - 1):
        a, b = b, a + b
    return a


def pow2_int(k):
    """Exact 2^k via repeated doubling (no '**' or '<<')."""
    val = 1
    for _ in range(k):
        val = val + val
    return val


def exact_halve_pow2(val, k):
    """Exact division of val by 2^k using pure binary lifting (no '//' or '>>')."""
    target = pow2_int(k)
    if val == 0:
        return 0
    assert val > 0
    # Build powers of 2 times target
    pows = [target]
    mults = [1]
    while pows[-1] + pows[-1] <= val:
        pows.append(pows[-1] + pows[-1])
        mults.append(mults[-1] + mults[-1])
    rem = val
    q = 0
    for i in range(len(pows) - 1, -1, -1):
        if pows[i] <= rem:
            rem = rem - pows[i]
            q = q + mults[i]
    assert rem == 0, f"{val} not divisible by 2^{k}"
    return q


def gen_S(m):
    """All binary words of length m omitting '11' (empty word for m=0)."""
    out = []

    def rec(s):
        if len(s) == m:
            out.append(s)
            return
        rec(s + "0")
        if not s.endswith("1"):
            rec(s + "1")

    rec("")
    return out


def gen_all_binary(m):
    """All 2^m binary words of length m."""
    out = [""]
    for _ in range(m):
        nxt = []
        for s in out:
            nxt.append(s + "0")
            nxt.append(s + "1")
        out = nxt
    return out


def gen_Gn(n):
    verts = gen_S(n)
    vset = set(verts)
    adj = {}
    for v in verts:
        ch = []
        for b in ("0", "1"):
            nv = v[1:] + b
            if nv in vset and nv != v:
                ch.append(nv)
        adj[v] = ch
    return verts, adj


def x_val(v):
    """Forced vertex-visit count in Case 1 walks of G_n."""
    if v[0] == "0" and v[-1] == "0" and v.count("1") >= 2:
        return 2
    return 1


def det_berkowitz(A):
    """Division-free exact integer determinant via Samuelson-Berkowitz algorithm.
    For an m x m integer matrix A, returns det(A) using only +, -, *."""
    m = len(A)
    if m == 0:
        return 1
    if m == 1:
        return A[0][0]
    # poly stores coefficients [c_0, c_1, ..., c_k] of char poly det(tI - A_{0..k-1})
    # starting with [1] (degree 0), then [1, -a_{0,0}] for 1x1.
    # Actually Berkowitz computes p(t) = det(tI - A) = sum c_i t^{m-i}, so det(A) = (-1)^m c_m.
    poly = [1, -A[0][0]]
    for k in range(1, m):
        # Submatrix M = A[0..k-1][0..k-1], r = A[k][0..k-1], c = A[0..k-1][k], a = A[k][k].
        # Compute Toeplitz first column v = [1, -a, -r*c, -r*M*c, ..., -r*M^{k-1}*c].
        v = [1, -A[k][k]]
        cur = [A[i][k] for i in range(k)]  # M^0 * c
        for _ in range(k):
            dot = 0
            for j in range(k):
                dot = dot + A[k][j] * cur[j]
            v.append(-dot)
            # cur <- M * cur
            if len(v) < k + 2:
                nxt = []
                for i in range(k):
                    s = 0
                    row = A[i]
                    for j in range(k):
                        s = s + row[j] * cur[j]
                    nxt.append(s)
                cur = nxt
        # Multiply poly (len k+1) by Toeplitz-vector v (len k+2) -> new poly (len k+2)
        new_poly = [0] * (k + 2)
        for i in range(k + 2):
            s = 0
            for j in range(k + 1):
                if 0 <= i - j <= k + 1:
                    s = s + v[i - j] * poly[j]
            new_poly[i] = s
        poly = new_poly
    if len(poly) == 1:
        return poly[0]
    # Sign (-1)^m
    neg = False
    for _ in range(m):
        neg = not neg
    return -poly[m] if neg else poly[m]


def check_det_small():
    assert det_berkowitz([]) == 1
    assert det_berkowitz([[7]]) == 7
    assert det_berkowitz([[3, 5], [2, 9]]) == 17
    assert det_berkowitz([[1, 2, 3], [0, 4, 5], [1, 0, 6]]) == 22
    assert det_berkowitz([[2, -1, 0, 1], [1, 3, -2, 0], [0, 1, 4, -1], [-1, 0, 2, 3]]) == 120


def subword_complexity_ok(w, n, targets):
    for m in range(1, n + 1):
        seen = set()
        limit = len(w) - m + 1
        for i in range(limit):
            seen.add(w[i:i + m])
        if len(seen) != targets[m - 1]:
            return False
    return True


def check_brute_force():
    """Verify M(1)=2, M(2)=8, M(3)=4, M(4)=4, M(5)=8 directly on binary words."""
    # n = 1: all binary words of length 2 (and verify length 1 impossible)
    t1 = [fib(3)]
    assert all(not subword_complexity_ok(w, 1, t1) for w in gen_all_binary(1))
    w1 = [w for w in gen_all_binary(2) if subword_complexity_ok(w, 1, t1)]
    assert w1 == ["01", "10"]

    # n = 2: all binary words of length 4 (and verify length 3 impossible)
    t2 = [fib(3), fib(4)]
    assert all(not subword_complexity_ok(w, 2, t2) for w in gen_all_binary(3))
    w2 = [w for w in gen_all_binary(4) if subword_complexity_ok(w, 2, t2)]
    assert w2 == ["0010", "0011", "0100", "0110", "1001", "1011", "1100", "1101"]

    # n = 3: ALL 2^7 = 128 binary words of length 7 (confirms 00-free or 11-free!)
    t3 = [fib(3), fib(4), fib(5)]
    w3 = [w for w in gen_all_binary(7) if subword_complexity_ok(w, 3, t3)]
    assert len(w3) == 4
    assert sorted(w3) == ["0101110", "0111010", "1000101", "1010001"]

    # n = 4, 5: ALL 11-free words of length F_n + F_{n+2}, x2 for binary complement
    for n, expected_total in ((4, 4), (5, 8)):
        L = fib(n) + fib(n + 2)
        targets = [fib(m + 2) for m in range(1, n + 1)]
        found = []

        def rec(w):
            if len(w) == L:
                if subword_complexity_ok(w, n, targets):
                    found.append(w)
                return
            if len(w) >= n:
                seen_n = set()
                for i in range(len(w) - n + 1):
                    seen_n.add(w[i:i + n])
                if len(seen_n) + (L - len(w)) < targets[n - 1]:
                    return
            rec(w + "0")
            if not w.endswith("1"):
                rec(w + "1")

        rec("")
        assert len(found) + len(found) == expected_total
        # Verify exact split into Case 1 and Case 2 with exact reversal bijection
        s_v = "1" + "0" * (n - 1)
        t_v = "1" + "0" * (n - 2) + "1"
        c1 = {w for w in found if w[:n] == s_v and w[-n:] == t_v}
        c2 = {w for w in found if w[:n] == t_v and w[-n:] == "0" * (n - 1) + "1"}
        assert len(c1) + len(c2) == len(found)
        assert not c1.intersection(c2)
        assert {w[::-1] for w in c1} == c2


def check_n6_walk_dfs_and_reversals():
    """Verify C(6)=16 directly by DFS on G_6 using only Sublemma 2.2's once-condition
    (z(v)=1 on V_0 U V_1 U V_6), and verify Case 1 <-> Case 2 reversal bijection."""
    n = 6
    verts, adj = gen_Gn(n)
    V = len(verts)
    vidx = {v: i for i, v in enumerate(verts)}
    adj_i = [[vidx[u] for u in adj[v]] for v in verts]
    s_v = "1" + "0" * (n - 1)
    t_v = "1" + "0" * (n - 2) + "1"
    e_v = "0" * (n - 1) + "1"
    once = [v[0] == "1" or v in ("0" * n, e_v) for v in verts]
    rem = fib(n) + fib(n + 2) - n

    def count_walks(start_v, end_v):
        si, ti = vidx[start_v], vidx[end_v]
        seen = [0] * V
        seen[si] = 1
        words = set()
        path = [start_v]

        def dfs(u, step, unvis):
            if step == rem:
                if u == ti and unvis == 0:
                    w = path[0] + "".join(p[-1] for p in path[1:])
                    words.add(w)
                return
            if rem - step < unvis:
                return
            for nxt in adj_i[u]:
                if seen[nxt] and once[nxt]:
                    continue
                nu = unvis - (1 if seen[nxt] == 0 else 0)
                seen[nxt] = seen[nxt] + 1
                path.append(verts[nxt])
                dfs(nxt, step + 1, nu)
                path.pop()
                seen[nxt] = seen[nxt] - 1

        dfs(si, 0, V - 1)
        return words

    c1 = count_walks(s_v, t_v)
    c2 = count_walks(t_v, e_v)
    assert len(c1) == 16
    assert not c1.intersection(c2)
    assert {w[::-1] for w in c1} == c2


def check_sublemma_2_2_bounds():
    """Verify Delta(a, b) >= 2 - n with equality iff a = n and b in {0, 1}."""
    for n in range(3, 16):
        eq_pairs = []
        for a in range(n + 1):
            for b in range(n):
                ma = a - 1 if a >= 1 else 0
                ind = 1 if (b == 0 and a >= 2) else 0
                delta = b - ma + ind
                assert delta >= 2 - n
                if delta == 2 - n:
                    eq_pairs.append((a, b))
        assert eq_pairs == [(n, 0), (n, 1)]
        # Verify y_1 = x_0 + [b>=1] - [a>=2] = 0 at (n, 0), contradicting y_1 >= 1
        assert 1 + 0 - 1 == 0
        # Verify y_1 = 1 at (n, 1)
        assert 1 + 1 - 1 == 1
        # Verify sum_{j=1}^{n-1} F_{j+1} = F_{n+2} - 2
        assert sum(fib(j + 1) for j in range(1, n)) == fib(n + 2) - 2


def check_x_formula():
    """Verify Sublemma 3.1 exact forced vertex visits x(v) for n = 3..11."""
    for n in range(3, 12):
        verts, adj = gen_Gn(n)
        vset = set(verts)
        s_v = "1" + "0" * (n - 1)
        t_v = "1" + "0" * (n - 2) + "1"
        z = {}
        for v in verts:
            if v[0] == "1":
                z[v] = 1
        z["0" * n] = 1
        z["0" * (n - 1) + "1"] = 1
        for j in range(n - 1, 1, -1):
            for v in verts:
                if v[0] == "0" and (len(v) - len(v.lstrip("0"))) == n - j:
                    out_sum = sum(z[c] - (1 if c == s_v else 0) for c in adj[v])
                    vp = "1" + v[1:]
                    sib = z[vp] if vp in vset else 0
                    if vp in vset:
                        assert vp != s_v and vp != t_v
                    z[v] = out_sum - sib
        for v in verts:
            assert z[v] == x_val(v), f"Mismatch at n={n}, v={v}"
        assert sum(z.values()) == fib(n) + fib(n + 2) - n + 1
        # Also verify |{x(v)=2}| = F_n - n + 1
        n_x2 = sum(1 for v in verts if x_val(v) == 2)
        assert n_x2 == fib(n) - n + 1


def build_Bn(n):
    return [w for w in gen_S(n - 1) if w[0] == "0" and w[-1] == "0" and w != "0" * (n - 1)]


def build_M_k(n, b_list, k_bits):
    """Build exact edge-multiplicity matrix M[i][j] for G(k) including dummy edge t->s."""
    verts = gen_S(n)
    V = len(verts)
    vidx = {v: i for i, v in enumerate(verts)}
    vset = set(verts)
    s_v = "1" + "0" * (n - 1)
    t_v = "1" + "0" * (n - 2) + "1"
    s_i, t_i = vidx[s_v], vidx[t_v]
    kmap = {w: b for w, b in zip(b_list, k_bits)}
    M = [[0] * V for _ in range(V)]
    for w in gen_S(n - 1):
        if w == "0" * (n - 1):
            M[s_i][vidx["0" * n]] = M[s_i][vidx["0" * n]] + 1
            M[vidx["0" * n]][vidx["0" * (n - 1) + "1"]] = M[vidx["0" * n]][vidx["0" * (n - 1) + "1"]] + 1
        elif w == "0" * (n - 2) + "1":
            M[vidx["0" * (n - 1) + "1"]][vidx["0" * (n - 2) + "10"]] = (
                M[vidx["0" * (n - 1) + "1"]][vidx["0" * (n - 2) + "10"]] + 1
            )
        elif w[0] == "1":
            p = vidx["0" + w]
            for b in ("0", "1"):
                cv = w + b
                if cv in vset and cv != s_v:
                    M[p][vidx[cv]] = M[p][vidx[cv]] + x_val(cv)
                    assert x_val(cv) == 1
        elif w[-1] == "1":
            c = vidx[w + "0"]
            for a in ("0", "1"):
                pv = a + w
                if pv in vset:
                    M[vidx[pv]][c] = M[vidx[pv]][c] + x_val(pv)
                    assert x_val(pv) == 1
        else:
            p0, p1 = vidx["0" + w], vidx["1" + w]
            c0, c1 = vidx[w + "0"], vidx[w + "1"]
            xv = x_val("0" + w)
            assert xv == x_val(w + "0")
            k = kmap[w]
            M[p0][c0] = M[p0][c0] + (xv - 1 + k)
            M[p0][c1] = M[p0][c1] + (1 - k)
            M[p1][c0] = M[p1][c0] + (1 - k)
            M[p1][c1] = M[p1][c1] + k
    M[t_i][s_i] = M[t_i][s_i] + 1
    # Verify exact degree balance = x(v) and multiplicity strictly in {0, 1, 2}
    mult2 = 0
    for i in range(V):
        outd = sum(M[i])
        ind = sum(M[j][i] for j in range(V))
        assert outd == x_val(verts[i]) and ind == x_val(verts[i])
        for j in range(V):
            assert M[i][j] in (0, 1, 2)
            if M[i][j] == 2:
                mult2 = mult2 + 1
    return verts, s_i, M, mult2


def best_sum_contracted(n):
    """Exact BEST-theorem sum over all 2^{F_{n-1}-1} choices of k in {0,1}^{B_n}.
    Contracts degree-1 vertices (other than s) before calling Berkowitz so n=8 runs fast."""
    b_list = build_Bn(n)
    assert len(b_list) == fib(n - 1) - 1
    total_masks = pow2_int(len(b_list))
    total = 0
    for mask in range(total_masks):
        # Extract bits without '>>' or '&'
        bits = [0] * len(b_list)
        rem = mask
        for b in range(len(b_list) - 1, -1, -1):
            pb = pow2_int(b)
            if rem >= pb:
                bits[b] = 1
                rem = rem - pb
        assert rem == 0
        verts, s_i, M, mult2 = build_M_k(n, b_list, bits)
        # Verify mult2 matches #{w in B_n : x_w = 2 and k_w = 1}
        expected_mult2 = sum(1 for w, bit in zip(b_list, bits) if x_val("0" + w) == 2 and bit == 1)
        assert mult2 == expected_mult2
        V = len(verts)
        # Contract all x(v)=1 vertices except s_i
        active = {i for i, v in enumerate(verts) if i == s_i or x_val(v) == 2}
        out_dicts = [{} for _ in range(V)]
        for i in range(V):
            for j in range(V):
                if M[i][j]:
                    out_dicts[i][j] = M[i][j]
        visited_nonact = set()
        adj = {u: {} for u in active}
        for u in active:
            for v, m in out_dicts[u].items():
                cur = v
                while cur not in active:
                    visited_nonact.add(cur)
                    cur = next(iter(out_dicts[cur]))
                adj[u][cur] = adj[u].get(cur, 0) + m
        if len(visited_nonact) != V - len(active):
            # Disconnected cycle of x=1 vertices => zero spanning in-arborescences
            continue
        alist = sorted(active - {s_i})
        idx = {u: i for i, u in enumerate(alist)}
        m = len(alist)
        L = [[0] * m for _ in range(m)]
        for u in alist:
            i = idx[u]
            dsum = 0
            for v, w in adj[u].items():
                dsum = dsum + w
                if v in idx:
                    L[i][idx[v]] = L[i][idx[v]] - w
            L[i][i] = L[i][i] + dsum
        ts = det_berkowitz(L)
        if ts != 0:
            total = total + exact_halve_pow2(ts, mult2)
    return total


def build_M_tilde(n):
    """Uncontracted (F_{n+2}-1) x (F_{n+2}-1) integer matrix M_tilde_n from Step 5."""
    verts = gen_S(n)
    vset = set(verts)
    s_v = "1" + "0" * (n - 1)
    t_v = "1" + "0" * (n - 2) + "1"
    rlist = [v for v in verts if v != s_v]
    ridx = {v: i for i, v in enumerate(rlist)}
    m = len(rlist)
    assert m == fib(n + 2) - 1
    M = [[0] * m for _ in range(m)]
    for w in gen_S(n - 1):
        if w == "0" * (n - 1):
            i = ridx["0" * n]
            M[i][i] = 1
            M[i][ridx["0" * (n - 1) + "1"]] = -1
        elif w == "0" * (n - 2) + "1":
            i = ridx["0" * (n - 1) + "1"]
            M[i][i] = 1
            M[i][ridx["0" * (n - 2) + "10"]] = -1
        elif w[0] == "1":
            p = "0" + w
            i = ridx[p]
            dsum = 0
            for b in ("0", "1"):
                cv = w + b
                if cv in vset and cv != s_v:
                    dsum = dsum + 1
                    M[i][ridx[cv]] = M[i][ridx[cv]] - 1
            M[i][i] = M[i][i] + dsum
        elif w[-1] == "1":
            c = w + "0"
            for a in ("0", "1"):
                pv = a + w
                if pv in vset:
                    i = ridx[pv]
                    M[i][i] = 1
                    M[i][ridx[c]] = -1
        else:
            p0, p1 = "0" + w, "1" + w
            c0, c1 = w + "0", w + "1"
            xv = x_val(p0)
            i0, i1 = ridx[p0], ridx[p1]
            # Row p0: e_{p0} - e_{p1}
            M[i0][i0] = 1
            M[i0][i1] = -1
            # Row p1: (xv+1) e_{p1} - xv e_{c0} - e_{c1}
            M[i1][i1] = xv + 1
            M[i1][ridx[c0]] = M[i1][ridx[c0]] - xv
            M[i1][ridx[c1]] = M[i1][ridx[c1]] - 1
    # Row t: e_t (dummy edge t -> s, column s deleted)
    it = ridx[t_v]
    M[it][it] = 1
    return M


def build_Hn_and_L_tilde(n):
    """Build explicit loopless simple weighted digraph H_n (2F_n + 1 vertices, weights in {1, 2})
    and its 2F_n x 2F_n out-Laplacian minor L_tilde_n deleting s."""
    verts = gen_S(n)
    vset = set(verts)
    s_v = "1" + "0" * (n - 1)
    t_v = "1" + "0" * (n - 2) + "1"
    b_list = build_Bn(n)
    b_set = set(b_list)

    def rho(v):
        if v[0] == "0" and v[1:] in b_set:
            return "1" + v[1:]
        return v

    hverts = sorted({rho(v) for v in verts})
    assert len(hverts) == 2 * fib(n) + 1
    edges = {u: {} for u in hverts}

    def add_edge(u, v, wt):
        assert u != v, f"Self-loop in H_{n}: {u}"
        assert v not in edges[u], f"Parallel edge in H_{n}: {u} -> {v}"
        assert wt in (1, 2), f"Bad weight in H_{n}: {wt}"
        edges[u][v] = wt

    for w in gen_S(n - 1):
        if w == "0" * (n - 1):
            add_edge(s_v, "0" * n, 1)
            add_edge("0" * n, "0" * (n - 1) + "1", 1)
        elif w == "0" * (n - 2) + "1":
            add_edge("0" * (n - 1) + "1", rho("0" * (n - 2) + "10"), 1)
        elif w[0] == "1":
            p = "0" + w
            for b in ("0", "1"):
                cv = w + b
                if cv in vset and cv != s_v:
                    add_edge(p, rho(cv), 1)
        elif w[-1] == "1":
            c = w + "0"
            for a in ("0", "1"):
                pv = a + w
                if pv in vset:
                    add_edge(pv, rho(c), 1)
        else:
            p0 = "0" + w
            p1 = "1" + w
            add_edge(p1, rho(w + "0"), x_val(p0))
            add_edge(p1, rho(w + "1"), 1)
    add_edge(t_v, s_v, 1)

    rverts = [v for v in hverts if v != s_v]
    assert len(rverts) == 2 * fib(n)
    ridx = {v: i for i, v in enumerate(rverts)}
    m = len(rverts)
    L = [[0] * m for _ in range(m)]
    for u in rverts:
        i = ridx[u]
        dsum = 0
        for v, wt in edges[u].items():
            dsum = dsum + wt
            if v in ridx:
                L[i][ridx[v]] = L[i][ridx[v]] - wt
        L[i][i] = L[i][i] + dsum
    return hverts, edges, s_v, L


def build_K_hat(hverts, edges, s_v):
    """Eliminate the initial out-degree-1 vertices of H_n (each verified to have unique
    edge weight 1) to obtain the (F_n - 2) x (F_n - 2) integer matrix K_hat_n."""
    active = {u for u in hverts if u == s_v or len(edges[u]) >= 2}
    for u in hverts:
        if u not in active:
            assert len(edges[u]) == 1
            _, wt_u = next(iter(edges[u].items()))
            assert wt_u == 1, f"Unexpected non-unit weight {wt_u} on out-deg-1 vertex {u}"
    tadj = {u: {} for u in active}
    for u in active:
        for v, wt in edges[u].items():
            cur = v
            steps = 0
            while cur not in active:
                cur = next(iter(edges[cur]))
                steps = steps + 1
                assert steps <= len(hverts), "Pure out-deg-1 cycle detected"
            tadj[u][cur] = tadj[u].get(cur, 0) + wt
    alist = sorted(active - {s_v})
    idx = {u: i for i, u in enumerate(alist)}
    m = len(alist)
    K = [[0] * m for _ in range(m)]
    for u in alist:
        i = idx[u]
        dsum = 0
        for v, wt in tadj[u].items():
            dsum = dsum + wt
            if v in idx:
                K[i][idx[v]] = K[i][idx[v]] - wt
        K[i][i] = K[i][i] + dsum
    return K


def is_prime(p):
    if p < 2:
        return False
    d = 2
    while d * d <= p:
        # Check divisibility without '%': use repeated doubling subtraction? No, binary lifting!
        q_rem = p
        pows = [d]
        while pows[-1] + pows[-1] <= q_rem:
            pows.append(pows[-1] + pows[-1])
        for i in range(len(pows) - 1, -1, -1):
            if pows[i] <= q_rem:
                q_rem = q_rem - pows[i]
        if q_rem == 0:
            return False
        d = d + 1 if d == 2 else d + 2
    return True


def check_factorizations():
    assert pow2_int(5) * 3 * 5 == 480
    assert pow2_int(8) * 3 * 647 == 496896
    assert pow2_int(10) * 27 * 29 * 37987 == 30457672704
    assert is_prime(647)
    assert is_prime(29)
    assert is_prime(37987)


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    banned_names = {"float", "complex", "Decimal", "Fraction", "round", "eval", "exec", "compile", "__import__", "pow"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod, ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                imports.append(a.name)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module)
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned name {node.id} at line {node.lineno}")
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"Float/complex literal at line {node.lineno}")
        elif isinstance(node, banned_ops):
            raise AssertionError(f"Banned operator {type(node).__name__} at line {node.lineno}")
    assert sorted(set(imports)) == ["ast", "sys"], f"Unexpected imports: {imports}"


def main():
    ast_self_audit(__file__)
    check_det_small()
    check_brute_force()
    check_n6_walk_dfs_and_reversals()
    check_sublemma_2_2_bounds()
    check_x_formula()
    check_factorizations()

    expected = {
        3: 1,
        4: 1,
        5: 2,
        6: 16,
        7: 480,
        8: 496896,
        9: 30457672704,
        10: 5882877324631277568,
    }

    for n in range(3, 11):
        hverts, edges, s_v, L_tilde = build_Hn_and_L_tilde(n)
        K_hat = build_K_hat(hverts, edges, s_v)
        assert len(K_hat) == fib(n) - 2
        dk = det_berkowitz(K_hat)
        assert dk == expected[n], f"K_hat mismatch at n={n}: {dk} != {expected[n]}"
        if n <= 9:
            dl = det_berkowitz(L_tilde)
            assert dl == expected[n], f"L_tilde mismatch at n={n}: {dl} != {expected[n]}"
        if n <= 8:
            M_tilde = build_M_tilde(n)
            dm = det_berkowitz(M_tilde)
            assert dm == expected[n], f"M_tilde mismatch at n={n}: {dm} != {expected[n]}"
            bs = best_sum_contracted(n)
            assert bs == expected[n], f"BEST sum mismatch at n={n}: {bs} != {expected[n]}"
        print(f"n={n:2d}: C(n)={dk}  M(n)={4 * dk}  |V(H_n)|={len(hverts)}  dim(K_hat)={len(K_hat)}")

    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
