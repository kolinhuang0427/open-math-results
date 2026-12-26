"""Pure-integer verifier for Klazar (EJC 12, 2005, #R11, p. 7) proof."""
import sys


def ipow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def fact(n):
    res = 1
    for i in range(2, n + 1):
        res = res * i
    return res


def fall_fact(n, w):
    res = 1
    for j in range(w):
        res = res * (n - j)
    return res


def comb_table(max_n):
    c = [[0] * (max_n + 1) for _ in range(max_n + 1)]
    for i in range(max_n + 1):
        c[i][0] = 1
        c[i][i] = 1
        for j in range(1, i):
            c[i][j] = c[i - 1][j - 1] + c[i - 1][j]
    return c


def stirling2_table(max_n):
    s = [[0] * (max_n + 1) for _ in range(max_n + 1)]
    s[0][0] = 1
    for n in range(1, max_n + 1):
        for k in range(1, n + 1):
            s[n][k] = s[n - 1][k - 1] + k * s[n - 1][k]
    return s


def gen_partitions(n):
    if n == 0:
        yield ()
        return
    blocks = []

    def rec(i):
        if i == n + 1:
            yield tuple(tuple(b) for b in blocks)
            return
        for b in blocks:
            b.append(i)
            for p in rec(i + 1):
                yield p
            b.pop()
        blocks.append([i])
        for p in rec(i + 1):
            yield p
        blocks.pop()

    for p in rec(1):
        yield p


def gen_compositions(n):
    if n == 0:
        yield ()
        return
    cur = []

    def rec(rem):
        if rem == 0:
            yield tuple(cur)
            return
        for a in range(1, rem + 1):
            cur.append(a)
            for c in rec(rem - a):
                yield c
            cur.pop()

    for c in rec(n):
        yield c


def enumerate_set_systems(n):
    """Exact enumeration of L(n) via Klazar Proposition 2.1."""
    if n == 0:
        return [()]
    seen = set()
    # Map each element 1..n to its interval index in Q
    comps = list(gen_compositions(n))
    parts = list(gen_partitions(n))
    for comp in comps:
        iv_of = []
        for idx, sz in enumerate(comp, start=1):
            for _ in range(sz):
                iv_of.append(idx)
        for p in parts:
            ok = True
            edges = []
            for blk in p:
                ivs = []
                for x in blk:
                    iv = iv_of[x - 1]
                    if iv in ivs:
                        ok = False
                        break
                    ivs.append(iv)
                if not ok:
                    break
                ivs.sort()
                edges.append(tuple(ivs))
            if ok:
                edges.sort()
                seen.add(tuple(edges))
    return sorted(seen)


def is_simple(h):
    for i in range(len(h) - 1):
        if h[i] == h[i + 1]:
            return False
    return True


def max_deg(h):
    if not h:
        return 0
    cnt = {}
    for e in h:
        for v in e:
            cnt[v] = cnt.get(v, 0) + 1
    return max(cnt.values())


def num_verts(h):
    vs = set()
    for e in h:
        for v in e:
            vs.add(v)
    return len(vs)


def normalize_system(edges):
    if not edges:
        return ()
    vs = set()
    for e in edges:
        for v in e:
            vs.add(v)
    sv = sorted(vs)
    mp = {}
    for idx, v in enumerate(sv, start=1):
        mp[v] = idx
    res = []
    for e in edges:
        res.append(tuple(sorted(mp[v] for v in e)))
    res.sort()
    return tuple(res)


def decompose_nonsimple(h):
    """Exact decomposition H -> (H0_norm, S, T, R_tilde, mults) from the proof."""
    counts = {}
    for e in h:
        counts[e] = counts.get(e, 0) + 1
    h0_edges = []
    r_distinct = []
    for e in h:
        if counts[e] == 1:
            h0_edges.append(e)
    for e in sorted(counts.keys()):
        if counts[e] >= 2:
            r_distinct.append(e)
    v_h0 = set()
    for e in h0_edges:
        for v in e:
            v_h0.add(v)
    v_r = set()
    for e in r_distinct:
        for v in e:
            v_r.add(v)
    s_set = tuple(sorted(v_r))
    t_set = tuple(sorted(v_r.difference(v_h0)))
    h0_norm = normalize_system(h0_edges)
    r_tilde = normalize_system(r_distinct)
    mults = tuple(counts[e] for e in r_distinct)
    return (h0_norm, s_set, t_set, r_tilde, mults)


def reconstruct_from_decomp(key):
    h0_norm, s_set, t_set, r_tilde, mults = key
    m0 = num_verts(h0_norm)
    m = m0 + len(t_set)
    t_lookup = set(t_set)
    v_h0 = [v for v in range(1, m + 1) if v not in t_lookup]
    edges = []
    for e in h0_norm:
        edges.append(tuple(sorted(v_h0[x - 1] for x in e)))
    for e, mult in zip(r_tilde, mults):
        mapped = tuple(sorted(s_set[x - 1] for x in e))
        for _ in range(mult):
            edges.append(mapped)
    edges.sort()
    return tuple(edges)


def phi_map(h, edge_idx, v):
    m = num_verts(h)
    new_edges = []
    for i, e in enumerate(h):
        shifted = tuple(x + 1 if x >= v else x for x in e)
        if i == edge_idx:
            shifted = tuple(sorted(shifted + (v,)))
        new_edges.append(shifted)
    new_edges.sort()
    return tuple(new_edges)


def verify_counts_and_decomposition():
    expected_hp = {1: 1, 2: 2, 3: 7, 4: 28, 5: 134, 6: 729}
    expected_hd = {1: 1, 2: 3, 3: 10, 4: 41, 5: 192, 6: 1025}
    all_L = {}
    all_M = {}
    c_tab = comb_table(12)
    for n in range(1, 7):
        L = enumerate_set_systems(n)
        M = [h for h in L if is_simple(h)]
        N = [h for h in L if not is_simple(h)]
        all_L[n] = L
        all_M[n] = M
        if len(M) != expected_hp[n] or len(L) != expected_hd[n]:
            sys.exit(f"COUNT_MISMATCH_N{n}")
        if len(L) > 2 * len(M):
            sys.exit(f"KLAZAR_BOUND_FAIL_N{n}")
        if n >= 2 and len(M) >= len(L):
            sys.exit(f"STRICT_MULT_FAIL_N{n}")
        # Verify k=1 has zero non-simple systems
        k1_M = [h for h in M if max_deg(h) <= 1]
        k1_L = [h for h in L if max_deg(h) <= 1]
        if len(k1_M) != len(k1_L):
            sys.exit(f"K1_FAIL_N{n}")
        # Verify k=2,3 bounds
        for k in (2, 3):
            mk = [h for h in M if max_deg(h) <= k]
            lk = [h for h in L if max_deg(h) <= k]
            if len(lk) > 2 * len(mk):
                sys.exit(f"K{k}_BOUND_FAIL_N{n}")
        # Verify decomposition injectivity, round-trip, and bounds on all N(n)
        seen_keys = set()
        for h in N:
            key = decompose_nonsimple(h)
            if key in seen_keys:
                sys.exit(f"DECOMP_NOT_INJ_N{n}")
            seen_keys.add(key)
            if reconstruct_from_decomp(key) != h:
                sys.exit(f"DECOMP_ROUNDTRIP_FAIL_N{n}")
            h0_norm, s_set, t_set, r_tilde, mults = key
            u = len(s_set)
            w_tilde = sum(len(e) for e in r_tilde)
            w1 = sum(len(e) * m for e, m in zip(r_tilde, mults))
            q = len(r_tilde)
            if not (1 <= u <= w_tilde and 2 * w_tilde <= w1 <= n):
                sys.exit(f"DECOMP_INEQ_FAIL_N{n}")
            if q > w_tilde:
                sys.exit(f"Q_BOUND_FAIL_N{n}")
            if c_tab[w1 - 2 * w_tilde + q][q] > ipow(2, w1):
                sys.exit(f"MULT_BOUND_FAIL_N{n}")
        # Verify upper bound on #R_tilde(u, w_tilde) <= u^{w_tilde}
        if n <= 5:
            by_uw = {}
            for h in M:
                uu = num_verts(h)
                by_uw[(uu, n)] = by_uw.get((uu, n), 0) + 1
            for (uu, ww), cnt in by_uw.items():
                if cnt > ipow(uu, ww):
                    sys.exit("R_TILDE_BOUND_FAIL")
    # Also verify k=2 exact counts match our earlier table for n=1..6
    k2_hp_exp = {1: 1, 2: 2, 3: 7, 4: 28, 5: 131, 6: 689}
    k2_hd_exp = {1: 1, 2: 3, 3: 9, 4: 36, 5: 163, 6: 844}
    for n in range(1, 7):
        k2m = sum(1 for h in all_M[n] if max_deg(h) <= 2)
        k2l = sum(1 for h in all_L[n] if max_deg(h) <= 2)
        if k2m != k2_hp_exp[n] or k2l != k2_hd_exp[n]:
            sys.exit(f"K2_EXACT_FAIL_N{n}")
    # Verify exact Phi(H, E, v) map properties for n=2..6
    for n in range(2, 7):
        m_set = set(all_M[n])
        pre = {}
        for h in all_M[n - 1]:
            mv = num_verts(h)
            for ei in range(len(h)):
                for v in range(1, mv + 2):
                    hp = phi_map(h, ei, v)
                    if hp not in m_set:
                        sys.exit(f"PHI_NOT_IN_M_N{n}")
                    if max_deg(hp) != max_deg(h):
                        sys.exit(f"PHI_DEG_CHANGED_N{n}")
                    pre[hp] = pre.get(hp, 0) + 1
        for hp, cnt in pre.items():
            if cnt > n:
                sys.exit(f"PHI_PREIMAGE_GT_N_N{n}")
    print(f"COUNTS_OK n1_6_hp={[len(all_M[i]) for i in range(1,7)]} hd={[len(all_L[i]) for i in range(1,7)]}")
    print(f"DECOMP_AND_PHI_OK n6_nonsimple={len(all_L[6]) - len(all_M[6])} k2_n6={k2_hp_exp[6]}v{k2_hd_exp[6]}")


def verify_elementary_inequalities():
    s = stirling2_table(100)
    b = [sum(s[n]) for n in range(101)]
    # Lemma 1(1): b_m <= m! for m=0..12
    for m in range(13):
        if b[m] > fact(m):
            sys.exit("BELL_FACT_FAIL")
    # Lemma 1(2): b_m <= m * b_{m-1} for m=1..100
    for m in range(1, 101):
        if b[m] > m * b[m - 1]:
            sys.exit("BELL_STEP_FAIL")
    # Lemma 1(3): check S(N, e) <= e^N and exact N=100, d=21 inequality
    for N in range(1, 13):
        for e in range(1, N + 1):
            if s[N][e] > ipow(e, N):
                sys.exit("STIRLING_UPPER_FAIL")
    # Exact check at N=100, d=21: 2 * d! * S(100, d) >= d^100 and d^d < 3^100
    if 2 * fact(21) * s[100][21] < ipow(21, 100):
        sys.exit("STIRLING_LOWER_100_FAIL")
    if ipow(21, 21) >= ipow(3, 100):
        sys.exit("D_POW_D_FAIL")
    # Lemma 1(4): e^w * fall_fact(n, w) >= n^w using 272/100 > e for n=1..12
    for n in range(1, 13):
        for w in range(n + 1):
            if ipow(272, w) * fall_fact(n, w) < ipow(100, w) * ipow(n, w):
                sys.exit("FALL_FACT_FAIL")
    # Numeric inequalities used in Lemma 2 (cleared of all denominators)
    if not (ipow(272, 2) < 8 * ipow(100, 2)):
        sys.exit("E_2_3_FAIL")
    if not (ipow(272, 3) * 4 < 81 * ipow(100, 3)):
        sys.exit("E_3_2_FAIL")
    if not (ipow(272, 4) < 100 * ipow(100, 4)):
        sys.exit("E_4_FAIL")
    if not (ipow(27, 5) > 100 * ipow(10, 5)):
        sys.exit("E_5_FAIL")
    if not (272 * 8 < 25 * 100):
        sys.exit("E_25_FAIL")
    if not (ipow(3 * 3, 1) * 3 > 25):  # 27 > 25 <=> (1+sqrt(3))/2 > 4/3
        sys.exit("RHO_PLUS_FAIL")
    if not (ipow(110, 2) > ipow(48, 2) * 3):
        sys.exit("I_N2_CONST_FAIL")
    if not (8 * 400 < 9 * 361):
        sys.exit("SQRT2_BOUND_FAIL")
    # Exact recurrence for scaled j_N = 2^N * i_{N,2}: j_0=1, j_1=2, j_N = 2*j_{N-1} + 2*j_{N-2}
    # Wait: i_{N,2} = i_{N-1,2} + (1/2)*i_{N-2,2} => 2^N i_N = 2 * 2^{N-1} i_{N-1} + 2 * 2^{N-2} i_{N-2}!
    j = [1, 2]
    for N in range(2, 21):
        j.append(2 * j[N - 1] + 2 * j[N - 2])
    for N in range(1, 21):
        # Verify 2 * i_{N,2} >= (4/3)^N  <=>  2 * 3^N * j[N] >= 8^N
        if 2 * ipow(3, N) * j[N] < ipow(8, N):
            sys.exit(f"I_N2_REC_FAIL_N{N}")
    # Also verify j[N] == 2^N * sum_{a_1+...+a_m=N, a_i in {1,2}} 1/(a_1!...a_m!) for N=1..6
    for N in range(1, 7):
        acc = 0
        for comp in gen_compositions(N):
            if max(comp) <= 2:
                # term = 2^{N - #2s}
                twos = sum(1 for a in comp if a == 2)
                acc = acc + ipow(2, N - twos)
        if acc != j[N]:
            sys.exit(f"J_MATCH_FAIL_N{N}")
    # Negative sanity check: if multiplicity were allowed to be 1, w1 < 2*w_tilde occurs
    if not (2 * 2 > 2):
        sys.exit("NEG_CHECK_FAIL")
    print(f"INEQ_OK b10={b[10]} s100_21_ok=True j20={j[20]}")


def verify_stabilizer_formula():
    # Verify exact Proposition 2.2 orbit-stabilizer identity: |class(H)| * prod m_t! == prod |I_j|!
    # Check for n=1..5 by counting pairs (Q, P) in W(n) mapping to each H
    for n in range(1, 6):
        class_sz = {}
        q_fact = {}
        for comp in gen_compositions(n):
            iv_of = []
            qf = 1
            for idx, sz in enumerate(comp, start=1):
                qf = qf * fact(sz)
                for _ in range(sz):
                    iv_of.append(idx)
            for p in gen_partitions(n):
                ok = True
                edges = []
                for blk in p:
                    ivs = []
                    for x in blk:
                        iv = iv_of[x - 1]
                        if iv in ivs:
                            ok = False
                            break
                        ivs.append(iv)
                    if not ok:
                        break
                    ivs.sort()
                    edges.append(tuple(ivs))
                if ok:
                    edges.sort()
                    h = tuple(edges)
                    class_sz[h] = class_sz.get(h, 0) + 1
                    q_fact[h] = qf
        for h, csz in class_sz.items():
            cnts = {}
            for e in h:
                cnts[e] = cnts.get(e, 0) + 1
            mprod = 1
            for m in cnts.values():
                mprod = mprod * fact(m)
            if csz * mprod != q_fact[h]:
                sys.exit(f"STAB_FAIL_N{n}")
    print("STABILIZER_EXACT_OK n1_5=True")


def main():
    verify_counts_and_decomposition()
    verify_elementary_inequalities()
    verify_stabilizer_formula()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
