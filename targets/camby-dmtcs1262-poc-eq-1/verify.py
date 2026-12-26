# Pure-integer, AST-clean verifier for camby-dmtcs1262-poc-eq-1.
# Zero imports, zero floats, zero division/modulo/pow/bitwise/shifts.

def ipow2(e):
    r = 1
    i = 0
    while i < e:
        r = r + r
        i = i + 1
    return r

def int_div_mod_2(x):
    # Returns (q, r) with x = 2*q + r, r in {0, 1}, for x >= 0.
    q = 0
    r = x
    while r >= 2:
        chunk = 2
        mult = 1
        while chunk + chunk <= r:
            chunk = chunk + chunk
            mult = mult + mult
        r = r - chunk
        q = q + mult
    return q, r

def to_bits(x, n):
    bits = []
    cur = x
    i = 0
    while i < n:
        cur, b = int_div_mod_2(cur)
        bits.append(b)
        i = i + 1
    return bits

def build_adj(n, edges):
    adj = []
    i = 0
    while i < n:
        adj.append([0] * n)
        i = i + 1
    k = 0
    while k < len(edges):
        u, v = edges[k]
        if u == v:
            raise AssertionError("self-loop")
        if adj[u][v] == 1:
            raise AssertionError("parallel edge")
        adj[u][v] = 1
        adj[v][u] = 1
        k = k + 1
    return adj

def is_connected_subset(n, adj, mask_bits):
    start = -1
    count = 0
    i = 0
    while i < n:
        if mask_bits[i] == 1:
            if start == -1:
                start = i
            count = count + 1
        i = i + 1
    if count == 0:
        return True
    seen = [0] * n
    seen[start] = 1
    stack = [start]
    reached = 1
    while len(stack) > 0:
        u = stack.pop()
        v = 0
        while v < n:
            if adj[u][v] == 1 and mask_bits[v] == 1 and seen[v] == 0:
                seen[v] = 1
                reached = reached + 1
                stack.append(v)
            v = v + 1
    return reached == count

def is_connected_graph(n, adj):
    return is_connected_subset(n, adj, [1] * n)

def tau_and_tauc_exact(n, edges):
    adj = build_adj(n, edges)
    total = ipow2(n)
    t_min = n + 1
    tc_min = n + 1
    min_vc_conn = 0
    min_vc_total = 0
    m = 0
    while m < total:
        bits = to_bits(m, n)
        # Check vertex cover
        ok = True
        k = 0
        while k < len(edges):
            u, v = edges[k]
            if bits[u] == 0 and bits[v] == 0:
                ok = False
                break
            k = k + 1
        if ok:
            sz = 0
            i = 0
            while i < n:
                sz = sz + bits[i]
                i = i + 1
            conn = is_connected_subset(n, adj, bits)
            if sz < t_min:
                t_min = sz
                min_vc_total = 1
                min_vc_conn = 1 if conn else 0
            elif sz == t_min:
                min_vc_total = min_vc_total + 1
                if conn:
                    min_vc_conn = min_vc_conn + 1
            if conn and sz < tc_min:
                tc_min = sz
        m = m + 1
    return t_min, tc_min, min_vc_total, min_vc_conn

def max_indep_exact(n, edges):
    t_min, _, _, _ = tau_and_tauc_exact(n, edges)
    return n - t_min

def build_core_gadget(n, e1, e2):
    # Join G1 (0..n-1) and G2 (n..2n-1), plus path x-y-z (2n, 2n+1, 2n+2) with x universal to G1.
    es = list(e1)
    k = 0
    while k < len(e2):
        u, v = e2[k]
        es.append((u + n, v + n))
        k = k + 1
    u = 0
    while u < n:
        v = n
        while v < n + n:
            es.append((u, v))
            v = v + 1
        u = u + 1
    x = n + n
    y = x + 1
    z = x + 2
    u = 0
    while u < n:
        es.append((x, u))
        u = u + 1
    es.append((x, y))
    es.append((y, z))
    return n + n + 3, es

def build_padded_reduction(n1, e1, n2, e2):
    # Pads H1 -> G1 = H1 + K2 + (m - n1 + 2)*K1, H2 -> G2 = H2 + 2*K2 + (m - n2)*K1
    m = n1 if n1 >= n2 else n2
    N = m + 4
    G1_e = list(e1)
    G1_e.append((n1, n1 + 1))
    G2_e = list(e2)
    G2_e.append((n2, n2 + 1))
    G2_e.append((n2 + 2, n2 + 3))
    return build_core_gadget(N, G1_e, G2_e)

def verify_core_lemma():
    graphs = [
        [(0, 1)],                                       # K2 + 2K1 (tau=1)
        [(0, 1), (1, 2)],                               # P3 + K1  (tau=1)
        [(0, 1), (1, 2), (0, 2)],                       # K3 + K1  (tau=2)
        [(0, 1), (2, 3)],                               # 2K2      (tau=2)
        [(0, 1), (1, 2), (2, 3)],                       # P4       (tau=2)
        [(0, 1), (1, 2), (2, 3), (3, 0)],               # C4       (tau=2)
        [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)],       # K4 - e   (tau=2)
        [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], # K4     (tau=3)
    ]
    taus = []
    i = 0
    while i < len(graphs):
        t, _, _, _ = tau_and_tauc_exact(4, graphs[i])
        taus.append(t)
        i = i + 1

    checked = 0
    disc_witness_ok = False
    i = 0
    while i < len(graphs):
        j = 0
        while j < len(graphs):
            t1 = taus[i]
            t2 = taus[j]
            ng, eg = build_core_gadget(4, graphs[i], graphs[j])
            adj = build_adj(ng, eg)
            if not is_connected_graph(ng, adj):
                raise AssertionError("gadget not connected")
            tG, tcG, mv_tot, mv_conn = tau_and_tauc_exact(ng, eg)
            min_a = (t1 + 1) if (t1 + 1) <= t2 else t2
            min_b = t1 if t1 <= t2 else t2
            exp_tG = 4 + 1 + min_a
            exp_tcG = 4 + 2 + min_b
            if tG != exp_tG or tcG != exp_tcG:
                raise AssertionError("core formula mismatch")
            if (tcG == tG) != (t1 < t2):
                raise AssertionError("core IFF mismatch")
            if t1 >= t2 and tcG != tG + 1:
                raise AssertionError("gap != 1 when t1 >= t2")
            if i == 0 and j == 0:
                if mv_tot > 0 and mv_conn == 0 and tcG == tG + 1:
                    disc_witness_ok = True
            checked = checked + 1
            j = j + 1
        i = i + 1
    if not disc_witness_ok:
        raise AssertionError("disconnected min-VC witness missing")
    print("CORE_LEMMA_OK pairs=" + str(checked) + " min_vc_disconnected_witness=True")

def verify_padded_reduction():
    # Test full padding (m=1 -> N=5 -> |V(G)|=13 -> 8192 subsets; includes empty graph!)
    cases = [
        (0, [], 0, []),             # tau 0 <= 0 -> YES
        (1, [], 1, []),             # tau 0 <= 0 -> YES
        (0, [], 1, []),             # tau 0 <= 0 -> YES
        (2, [(0, 1)], 1, []),       # tau 1 <= 0 -> NO (wait: m=2 -> N=6 -> 2^15=32768)
    ]
    # Note: keep first 3 at m<=1 and 1 at m=2 to stay fast (<2s)
    idx = 0
    while idx < len(cases):
        n1, e1, n2, e2 = cases[idx]
        t1, _, _, _ = tau_and_tauc_exact(n1, e1)
        t2, _, _, _ = tau_and_tauc_exact(n2, e2)
        ng, eg = build_padded_reduction(n1, e1, n2, e2)
        tG, tcG, _, _ = tau_and_tauc_exact(ng, eg)
        if (tcG == tG) != (t1 <= t2):
            raise AssertionError("padded reduction mismatch")
        idx = idx + 1
    print("PADDED_REDUCTION_OK pairs=" + str(len(cases)))

def verify_np_chain_identity():
    # Verify monotonicity and exact max-true index t(x) = 2*s_star + acc for m=0..3
    cases = 0
    m = 0
    while m <= 3:
        s_star = 0
        while s_star <= m:
            acc = 0
            while acc <= 1:
                # Truth values of phi_1 .. phi_{2m+2}
                vals = []
                i = 1
                while i <= m + m + 2:
                    # Determine whether i is 2k+1 (odd) or 2k+2 (even)
                    k, rem = int_div_mod_2(i - 1)
                    if rem == 0:
                        # i = 2k + 1: phi_{2k+1}: (s_star >= k+1) or (s_star == k and acc == 1)
                        v = 1 if (s_star >= k + 1 or (s_star == k and acc == 1)) else 0
                    else:
                        # i = 2k + 2: phi_{2k+2}: s_star >= k+1
                        v = 1 if (s_star >= k + 1) else 0
                    vals.append(v)
                    i = i + 1
                # Check monotonicity: vals[j+1] <= vals[j]
                j = 0
                while j + 1 < len(vals):
                    if vals[j + 1] > vals[j]:
                        raise AssertionError("non-monotonic chain")
                    j = j + 1
                # Count odd-indexed (0-based even) and even-indexed (0-based odd) true entries
                odd_cnt = 0
                even_cnt = 0
                max_idx = 0
                j = 0
                while j < len(vals):
                    if vals[j] == 1:
                        max_idx = j + 1
                        _, r = int_div_mod_2(j)
                        if r == 0:
                            odd_cnt = odd_cnt + 1
                        else:
                            even_cnt = even_cnt + 1
                    j = j + 1
                if max_idx != s_star + s_star + acc:
                    raise AssertionError("max_idx mismatch")
                if odd_cnt - even_cnt != acc:
                    raise AssertionError("odd_cnt - even_cnt mismatch")
                cases = cases + 1
                acc = acc + 1
            s_star = s_star + 1
        m = m + 1
    print("NP_CHAIN_OK cases=" + str(cases))

def verify_f_gadget():
    # s = 2 clauses:
    # SAT: (v1 v v1 v v1) & (v1 v v1 v v1) -> 2 triangles (0,1,2) and (3,4,5), no conflict edges
    # Join with I_{s-1} = I_1 = {6} -> 7 vertices!
    sat_H = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]
    sat_F = list(sat_H)
    u = 0
    while u < 6:
        sat_F.append((u, 6))
        u = u + 1
    # UNSAT: (v1 v v1 v v1) & (~v1 v ~v1 v ~v1) -> 2 triangles + full K_{3,3} conflict edges!
    unsat_H = list(sat_H)
    a = 0
    while a < 3:
        b = 3
        while b < 6:
            unsat_H.append((a, b))
            b = b + 1
        a = a + 1
    unsat_F = list(unsat_H)
    u = 0
    while u < 6:
        unsat_F.append((u, 6))
        u = u + 1
    a_sat = max_indep_exact(7, sat_F)
    a_unsat = max_indep_exact(7, unsat_F)
    if a_sat != 2 or a_unsat != 1:
        raise AssertionError("F gadget alpha mismatch")
    print("F_GADGET_OK sat_alpha=" + str(a_sat) + " unsat_alpha=" + str(a_unsat))

def main():
    verify_core_lemma()
    verify_padded_reduction()
    verify_np_chain_identity()
    verify_f_gadget()
    print("ALL_CHECKS_PASSED")

main()
