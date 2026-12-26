"""Pure exact-integer verifier for Maňuch (DMTCS 4(2), 2001) Open Problem 2 (PROOF.md).

Imports only `ast` and `sys`. Uses strictly pure integer `+`, `-`, `*`, and unary `-`
(zero float/complex/Decimal/Fraction, zero `/`, `//`, `%`, `divmod`, `**`, `pow`,
`round`, shifts, or bitwise operators), verified by an internal AST self-audit.
"""

import ast
import sys


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unops = (ast.USub, ast.Not)
    banned_names = {
        "float", "complex", "Decimal", "Fraction", "divmod",
        "pow", "round", "eval", "exec", "compile", "__import__",
    }
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"Disallowed ImportFrom: {node.module}")
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), f"Banned constant: {node.value}"
        elif isinstance(node, ast.Name):
            assert node.id not in banned_names, f"Banned name: {node.id}"
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), f"Banned BinOp: {type(node.op).__name__}"
        elif isinstance(node, ast.AugAssign):
            raise AssertionError(f"Disallowed AugAssign: {type(node.op).__name__}")
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unops), f"Banned UnaryOp: {type(node.op).__name__}"
    return node_count


def mod_add(x, y, L):
    s = x + y
    while s >= L:
        s = s - L
    while s < 0:
        s = s + L
    return s


def mod_sub(x, y, L):
    d = x - y
    while d < 0:
        d = d + L
    while d >= L:
        d = d - L
    return d


def gcd_exact(a, b):
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a


def divides(m, n):
    rem = n
    while rem >= m:
        rem = rem - m
    return rem == 0


def build_func_cycles(L, fn):
    """Return (cycles, cyc_id_of_vertex, height_of_vertex) for functional map fn on 0..L-1."""
    state = [0] * L  # 0=unvisited, 1=visiting, 2=done
    cycles = []
    cyc_id = [-1] * L
    height = [-1] * L
    for start in range(L):
        if state[start] != 0:
            continue
        path = []
        pos = {}
        cur = start
        while state[cur] == 0:
            state[cur] = 1
            pos[cur] = len(path)
            path.append(cur)
            cur = fn[cur]
        if state[cur] == 1:
            idx = pos[cur]
            cid = len(cycles)
            cyc = tuple(path[idx:])
            cycles.append(cyc)
            for v in cyc:
                cyc_id[v] = cid
                height[v] = 0
            h = 1
            k = idx - 1
            while k >= 0:
                v = path[k]
                cyc_id[v] = cid
                height[v] = h
                h = h + 1
                k = k - 1
        else:
            cid = cyc_id[cur]
            h = height[cur] + 1
            k = len(path) - 1
            while k >= 0:
                v = path[k]
                cyc_id[v] = cid
                height[v] = h
                h = h + 1
                k = k - 1
        for v in path:
            state[v] = 2
    return cycles, cyc_id, height


def phi_table(L, a, k1, k2):
    return [mod_add(x, k1, L) if x < a else mod_add(x, k2, L) for x in range(L)]


def psi_table(L, a, k1, k2):
    return [mod_sub(x, k1, L) if x < a else mod_sub(x, k2, L) for x in range(L)]


def test_1_core_lemma_and_corollary3():
    """Exhaustively check Lemma 2 & Corollary 3 for all coprime 3 <= L <= 24."""
    checked = 0
    both_same_cycle = 0
    for L in range(3, 25):
        for a in range(1, L):
            for k1 in range(1, L):
                g1 = gcd_exact(k1, L)
                for k2 in range(1, L):
                    if k1 == k2:
                        continue
                    if gcd_exact(g1, k2) != 1:
                        continue
                    checked = checked + 1
                    phi = phi_table(L, a, k1, k2)
                    cycs, _, _ = build_func_cycles(L, phi)
                    c0_list = [i for i, c in enumerate(cycs) if 0 in c]
                    ca_list = [i for i, c in enumerate(cycs) if a in c]
                    if c0_list and ca_list:
                        assert c0_list[0] == ca_list[0], (L, a, k1, k2, cycs)
                        both_same_cycle = both_same_cycle + 1
                    # Verify Corollary 3 on psi = phi_{L, a, L-k1, L-k2}
                    psi = psi_table(L, a, k1, k2)
                    pcycs, _, _ = build_func_cycles(L, psi)
                    # Unique cycle intersecting {0, a}
                    star_idxs = [i for i, c in enumerate(pcycs) if (0 in c) or (a in c)]
                    assert len(star_idxs) == 1, (L, a, k1, k2, pcycs)
                    c_star = set(pcycs[star_idxs[0]])
                    c_star_lo = {x for x in c_star if x < a}
                    c_star_hi = {x for x in c_star if x >= a}
                    # Verify every cycle is C* + r (exact integer shift) without crossing a-1 or L-1
                    t = 0
                    cur = set(c_star)
                    found = [frozenset(cur)]
                    while (a - 1 not in cur) and (L - 1 not in cur):
                        t = t + 1
                        cur = {x + 1 for x in cur}
                        found.append(frozenset(cur))
                    assert len(found) == len(pcycs), (L, a, k1, k2, found, pcycs)
                    assert set(found) == {frozenset(c) for c in pcycs}, (L, a, k1, k2)
                    if c_star_lo and c_star_hi:
                        delta0 = min(c_star_hi) - min(c_star_lo)
                        for fc in found:
                            lo = [x for x in fc if x < a]
                            hi = [x for x in fc if x >= a]
                            assert lo and hi
                            assert min(hi) - min(lo) == delta0
    print(f"TEST_1_CORE_LEMMA_COR3=PASS checked={checked} both_0a_same_cycle={both_same_cycle}")


def test_2_noncoprime_case1_mechanism():
    """Verify Lemma 2's proof mechanism (Case I, y(x+1)=sigma(y(x)), M | gcd) for d >= 2."""
    disjoint_0a = 0
    for L in range(4, 21):
        for a in range(1, L):
            for k1 in range(1, L):
                g1 = gcd_exact(k1, L)
                for k2 in range(1, L):
                    if k1 == k2:
                        continue
                    d = gcd_exact(g1, k2)
                    if d == 1:
                        continue
                    phi = phi_table(L, a, k1, k2)
                    cycs, cyc_id, _ = build_func_cycles(L, phi)
                    c0_list = [i for i, c in enumerate(cycs) if 0 in c]
                    ca_list = [i for i, c in enumerate(cycs) if a in c]
                    if not (c0_list and ca_list) or c0_list[0] == ca_list[0]:
                        continue
                    disjoint_0a = disjoint_0a + 1
                    c0_id = c0_list[0]
                    ca_id = ca_list[0]
                    # Slide C0 right until hitting a-1 or L-1
                    cur0 = set(cycs[c0_id])
                    chain0 = [c0_id]
                    while (a - 1 not in cur0) and (L - 1 not in cur0):
                        cur0 = {mod_add(x, 1, L) for x in cur0}
                        cid = cyc_id[next(iter(cur0))]
                        chain0.append(cid)
                    cura = set(cycs[ca_id])
                    chaina = [ca_id]
                    while (a - 1 not in cura) and (L - 1 not in cura):
                        cura = {mod_add(x, 1, L) for x in cura}
                        cid = cyc_id[next(iter(cura))]
                        chaina.append(cid)
                    # Case II must NEVER occur; Case I must hold: a-1 in cur0, L-1 in cura
                    assert (a - 1 in cur0) and (L - 1 not in cur0), (L, a, k1, k2)
                    assert (L - 1 in cura) and (a - 1 not in cura), (L, a, k1, k2)
                    full_chain = chain0 + chaina
                    M = len(full_chain)
                    assert M == len(cycs) and len(set(full_chain)) == M
                    # Build sigma permutation on cycle IDs
                    sigma = {}
                    for idx in range(M):
                        nxt = idx + 1 if idx + 1 < M else 0
                        sigma[full_chain[idx]] = full_chain[nxt]
                    # Verify y((x+1) mod L) == sigma(y(x)) for ALL x in Z_L
                    for x in range(L):
                        assert cyc_id[mod_add(x, 1, L)] == sigma[cyc_id[x]]
                    assert M >= 2 and divides(M, d), (L, a, k1, k2, M, d)
    print(f"TEST_2_NONCOPRIME_CASE1=PASS disjoint_0a_cases={disjoint_0a}")


def is_primitive(word):
    L = len(word)
    for sh in range(1, L):
        if all(word[i] == word[mod_add(i, sh, L)] for i in range(L)):
            return False
    return True


def test_3_plaquette_and_adjacent_cuts():
    """Verify Lemma 3 (plaquette bijection & sign flip) and Lemma 4 (adjacent cuts q -> q+1)."""
    # Part A: Lemma 3 on all primitive binary words up to L = 12
    bin_checked = 0
    for L in range(3, 13):
        # Generate all binary words of length L starting with 0 (up to complement)
        words = [[0]]
        for _ in range(L - 1):
            nxt = []
            for w in words:
                nxt.append(w + [0])
                nxt.append(w + [1])
            words = nxt
        for w in words:
            if not is_primitive(w):
                continue
            for k1 in range(1, L):
                A = [i for i in range(L) if w[i] != w[mod_add(i, k1, L)]]
                minA = min(A)
                if minA == 0:
                    continue
                for k2 in range(1, L):
                    if k1 == k2:
                        continue
                    B = [j for j in range(L) if w[j] != w[mod_add(j, k2, L)]]
                    maxB = max(B)
                    if maxB >= minA:
                        continue
                    # Valid cuts a satisfy maxB < a <= minA
                    Aset = set(A)
                    Bset = set(B)
                    S = Aset.union(Bset)
                    for a in range(maxB + 1, minA + 1):
                        bin_checked = bin_checked + 1
                        psi = psi_table(L, a, k1, k2)
                        # Build Gamma explicitly from plaquette rule
                        gamma = {}
                        for u in A:
                            c1 = mod_add(u, k2, L)
                            c2 = mod_add(u, k1, L)
                            in1 = c1 in Aset
                            in2 = c2 in Bset
                            assert in1 != in2
                            gamma[u] = c1 if in1 else c2
                        for v in B:
                            c1 = mod_add(v, k1, L)
                            c2 = mod_add(v, k2, L)
                            in1 = c1 in Bset
                            in2 = c2 in Aset
                            assert in1 != in2
                            gamma[v] = c1 if in1 else c2
                        # Verify psi(gamma(x)) == x and bijection
                        assert set(gamma.values()) == S
                        for x in S:
                            assert psi[gamma[x]] == x
                        # Verify sign invariance on every cycle of psi|_S
                        seen = set()
                        for x in S:
                            if x in seen:
                                continue
                            cyc = []
                            cur = x
                            while cur not in seen:
                                seen.add(cur)
                                cyc.append(cur)
                                cur = psi[cur]
                            u_vals = {w[u] for u in cyc if u in Aset}
                            v_vals = {w[v] for v in cyc if v in Bset}
                            assert len(u_vals) == 1 and len(v_vals) == 1
                            assert next(iter(u_vals)) + next(iter(v_vals)) == 1

    # Part B: Lemma 4 adjacent-cut q-avoiding cycle & offset equality for 3 <= L' <= 16
    adj_checked = 0
    for Lp in range(3, 17):
        for k1p in range(1, Lp):
            g1 = gcd_exact(k1p, Lp)
            for k2p in range(1, Lp):
                if k1p == k2p or gcd_exact(g1, k2p) != 1:
                    continue
                for q in range(1, Lp - 1):
                    # Check if phi_{Lp, q, k1p, k2p} has >= 2 cycles AND psi has mixed cycles
                    phi_q = phi_table(Lp, q, k1p, k2p)
                    pcycs_q, _, _ = build_func_cycles(Lp, phi_q)
                    if len(pcycs_q) < 2:
                        continue
                    psi_q = psi_table(Lp, q, k1p, k2p)
                    cycs_q, _, _ = build_func_cycles(Lp, psi_q)
                    assert len(cycs_q) == len(pcycs_q) >= 2
                    # Require mixed cycles (as guaranteed by Step 1 of Lemma 4)
                    if not (any(x < q for x in cycs_q[0]) and any(x >= q for x in cycs_q[0])):
                        continue
                    adj_checked = adj_checked + 1
                    # Find a cycle avoiding q
                    avoid = [c for c in cycs_q if q not in c]
                    assert len(avoid) >= 1
                    c_av = avoid[0]
                    delta_q = min(x for x in c_av if x >= q) - min(x for x in c_av if x < q)
                    # Verify c_av is also a mixed cycle of psi_{Lp, q+1, k1p, k2p}
                    psi_q1 = psi_table(Lp, q + 1, k1p, k2p)
                    cycs_q1, _, _ = build_func_cycles(Lp, psi_q1)
                    assert frozenset(c_av) in {frozenset(c) for c in cycs_q1}
                    for c2 in cycs_q1:
                        delta_q1 = min(x for x in c2 if x >= q + 1) - min(x for x in c2 if x < q + 1)
                        assert delta_q1 == delta_q
    print(f"TEST_3_PLAQUETTE_AND_ADJCUT=PASS bin_checked={bin_checked} adj_checked={adj_checked}")


def check_G_p_s_acyclic_and_mismatch(p):
    """For primitive word p of length L, check every 1 <= s < L:
    (1) Theorem 2 exact mismatch-pair equality on every 2-step path A(x)->B(y)->A(z);
    (2) Theorem 3 acyclicity of G(p, s) via Kahn's topological sort.
    """
    L = len(p)
    paths_checked = 0
    for s in range(1, L):
        a = L - s
        # Precompute edges A(x) -> B(y) and B(y) -> A(z)
        out_A = [[] for _ in range(L)]
        in_B = [[] for _ in range(L)]
        out_B = [[] for _ in range(L)]
        for x in range(L):
            for y in range(L):
                if y == mod_add(x, s, L):
                    continue
                if all(p[mod_add(x + s, j, L)] == p[mod_add(y, j, L)] for j in range(a)):
                    out_A[x].append(y)
                    in_B[y].append(x)
        for y in range(L):
            for z in range(L):
                if z == mod_sub(y, s, L):
                    continue
                if all(p[mod_add(y + a, j, L)] == p[mod_add(z, j, L)] for j in range(s)):
                    out_B[y].append(z)
        # Check Theorem 2 on every 2-step path A(x) -> B(y) -> A(z)
        for y in range(L):
            if not in_B[y] or not out_B[y]:
                continue
            w = [p[mod_add(y, j, L)] for j in range(L)]
            for x in in_B[y]:
                u0 = [p[mod_add(x, j, L)] for j in range(s)]
                u1 = w[a:]
                c_pair = None
                for j in range(s):
                    if u0[j] != u1[j]:
                        c_pair = (u0[j], u1[j])
                        break
                assert c_pair is not None
                for z in out_B[y]:
                    v0 = w[:a]
                    v1 = [p[mod_add(z + s, j, L)] for j in range(a)]
                    d_pair = None
                    for j in range(a):
                        if v0[j] != v1[j]:
                            d_pair = (v0[j], v1[j])
                            break
                    assert d_pair is not None
                    assert c_pair == d_pair, (p, s, x, y, z, c_pair, d_pair)
                    paths_checked = paths_checked + 1
        # Check acyclicity of G(p, s) via Kahn's algorithm on 2L vertices (0..L-1 = A, L..2L-1 = B)
        indeg = [0] * (2 * L)
        for x in range(L):
            for y in out_A[x]:
                indeg[L + y] = indeg[L + y] + 1
        for y in range(L):
            for z in out_B[y]:
                indeg[z] = indeg[z] + 1
        queue = [v for v in range(2 * L) if indeg[v] == 0]
        head = 0
        while head < len(queue):
            v = queue[head]
            head = head + 1
            if v < L:
                for y in out_A[v]:
                    indeg[L + y] = indeg[L + y] - 1
                    if indeg[L + y] == 0:
                        queue.append(L + y)
            else:
                y = v - L
                for z in out_B[y]:
                    indeg[z] = indeg[z] - 1
                    if indeg[z] == 0:
                        queue.append(z)
        assert head == 2 * L, f"Cycle detected in G({p}, {s})!"
    return paths_checked


def lyndon_words(k_alpha, max_L):
    """Generate all Lyndon words (canonical primitive necklaces) over 0..k_alpha-1 of length 2..max_L."""
    res = []
    # Duval/FKM recursive generation of Lyndon words of length n
    for n in range(2, max_L + 1):
        w = [0] * (n + 1)

        def gen(t, p):
            if t > n:
                if p == n:
                    res.append(tuple(w[1:]))
            else:
                w[t] = w[t - p]
                gen(t + 1, p)
                for j in range(w[t - p] + 1, k_alpha):
                    w[t] = j
                    gen(t + 1, t)

        gen(1, 1)
    return res


def test_4_theorem2_and_theorem3():
    """Exhaustive Theorem 2 & Theorem 3 checks on binary (L<=13), ternary (L<=8), and universal free words (L<=16)."""
    bin_lyndons = lyndon_words(2, 13)
    bin_paths = 0
    for w in bin_lyndons:
        bin_paths = bin_paths + check_G_p_s_acyclic_and_mismatch(w)

    ter_lyndons = lyndon_words(3, 8)
    ter_paths = 0
    for w in ter_lyndons:
        ter_paths = ter_paths + check_G_p_s_acyclic_and_mismatch(w)

    # Universal free-word primitive solutions (arbitrary alphabet & arbitrary gcd >= 1) for L <= 16
    univ_checked = 0
    univ_gcd_ge2 = 0
    for L in range(3, 17):
        for a in range(1, L):
            for k1 in range(1, L):
                g1 = gcd_exact(k1, L)
                for k2 in range(1, L):
                    if k1 == k2:
                        continue
                    phi = phi_table(L, a, k1, k2)
                    cycs, cyc_id, _ = build_func_cycles(L, phi)
                    if len(cycs) < 2:
                        continue
                    w = cyc_id
                    if not is_primitive(w):
                        continue
                    A = [i for i in range(L) if w[i] != w[mod_add(i, k1, L)]]
                    B = [j for j in range(L) if w[j] != w[mod_add(j, k2, L)]]
                    if not A or not B:
                        continue
                    assert all(i >= a for i in A) and all(j < a for j in B)
                    p1 = min(A)
                    p2 = min(B)
                    c_pair = (w[mod_add(p1, k1, L)], w[p1])
                    d_pair = (w[p2], w[mod_add(p2, k2, L)])
                    assert c_pair == d_pair, (L, a, k1, k2, w, c_pair, d_pair)
                    univ_checked = univ_checked + 1
                    if gcd_exact(g1, k2) >= 2:
                        univ_gcd_ge2 = univ_gcd_ge2 + 1
    print(
        f"TEST_4_MISMATCH_AND_ACYCLIC=PASS bin_lyndons={len(bin_lyndons)} bin_paths={bin_paths} "
        f"ter_lyndons={len(ter_lyndons)} ter_paths={ter_paths} univ={univ_checked} univ_gcd_ge2={univ_gcd_ge2}"
    )


def test_5_example4_and_splicing():
    """Verify Maňuch Example 4 (X={baa, aba, aab}, rc=2<3) and Proposition 1 non-periodic splicing."""
    p = (1, 0, 0)  # b=1, a=0: p^(0)=baa, p^(1)=aab, p^(2)=aba
    L = 3
    # Verify G(baa, s) is acyclic for all 1 <= s < 3 (0 two-step paths)
    paths = check_G_p_s_acyclic_and_mismatch(p)
    assert paths == 0
    # Example 4 periodic factorizations of (baa aba)^Z = (aab aba)^Z:
    # F1 = (p^(0) p^(2))^Z (cuts at 0, 3, 6, ...), F2 = (p^(1) p^(2))^Z (cuts at 2, 5, 8, ...), shift s = 2.
    a_seq = [0, 2]
    b_seq = [1, 2]
    s_ex4 = 2
    for t in range(2):
        at = a_seq[t]
        bt = b_seq[t]
        at1 = a_seq[1 - t]
        # (R1) length L-s = 1
        for j in range(L - s_ex4):
            assert p[mod_add(at + s_ex4, j, L)] == p[mod_add(bt, j, L)]
        # (R2) length s = 2
        for j in range(s_ex4):
            assert p[mod_add(bt + L - s_ex4, j, L)] == p[mod_add(at1, j, L)]
    # Here delta_0 = (b_0 - a_0 - s) mod 3 = 2 != 0,
    # while gamma_0 = (a_1 - b_0 + s) mod 3 = 0 with b_1 = 2 != 1 = b_0.
    delta_0 = mod_sub(b_seq[0], mod_add(a_seq[0], s_ex4, L), L)
    gamma_0 = mod_add(mod_sub(a_seq[1], b_seq[0], L), s_ex4, L)
    assert delta_0 == 2 and gamma_0 == 0 and b_seq[1] != b_seq[0]
    # Construct spliced word window [-12, 12) for gamma_0 = 0:
    # Left half (n < 0): (p^(b_0))^-N = (aab)^-N; Right half (n >= 0): (p^(b_1) p^(b_0))^N = (aba aab)^N.
    p_b0 = [p[mod_add(b_seq[0], j, L)] for j in range(L)]  # aab = [0, 0, 1]
    p_b1 = [p[mod_add(b_seq[1], j, L)] for j in range(L)]  # aba = [0, 1, 0]
    p_a0 = [p[mod_add(a_seq[0], j, L)] for j in range(L)]  # baa = [1, 0, 0]
    p_a1 = [p[mod_add(a_seq[1], j, L)] for j in range(L)]  # aba = [0, 1, 0]
    X_set = {tuple(p_a0), tuple(p_a1), tuple(p_b0)}
    # Window indexed by -12..11 (offset +12)
    win = []
    for n in range(-4, 4):
        if n < 0:
            win.extend(p_b0)
        else:
            win.extend(p_b1 if (n == 0 or n == 2) else p_b0)
    # Check G1 cuts at multiples of 3: every length-3 block in X_set
    for idx in range(0, 24, 3):
        assert tuple(win[idx:idx + 3]) in X_set
    # Check G2 cuts shifted by L - s_ex4 = 1 (positions 1, 4, 7, ..., 19): every length-3 block in X_set
    for idx in range(1, 22, 3):
        assert tuple(win[idx:idx + 3]) in X_set
    # Check spliced word is NOT 3-periodic across splice (win[9:12] = aab != aba = win[12:15])
    assert win[9:12] == p_b0 and win[12:15] == p_b1 and p_b0 != p_b1
    print("TEST_5_EXAMPLE4_SPLICING=PASS delta0=2 gamma0=0 splice_verified=True")


def main():
    nodes = ast_self_audit()
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    test_1_core_lemma_and_corollary3()
    test_2_noncoprime_case1_mechanism()
    test_3_plaquette_and_adjacent_cuts()
    test_4_theorem2_and_theorem3()
    test_5_example4_and_splicing()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
