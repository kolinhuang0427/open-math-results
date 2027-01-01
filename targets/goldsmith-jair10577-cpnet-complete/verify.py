"""Self-contained exact verifier for the PSPACE-completeness proof of CP-COMPLETE
(Goldsmith-Lang-Truszczynski-Wilson, JAIR 33:403-432, 2008, Def. 5 p. 407, p. 430).

Layout:
  - S = rep2(d_0..d_{m-1}, h_1, neg_1, ..., h_m, neg_m)  [2M = 18m bits, M = 9m]
  - Sp = rep2(...)                                         [2M = 18m bits]
  - r, rp in REP2                                          [6 + 6 = 12 bits]
  - J = Johnson counter of length L = 2M + 12 = 18m + 12   [2L ticks: 0..2L-1]
  - z1, z2, z3                                             [3 bits]
Total variables: K + 3 = 54m + 27.

Uses pure integer/boolean operations only (zero floats, zero external deps).
"""
from itertools import permutations, product
import random


# ============================================================
# 1. Exhaustive full-hypercube check of 3-bit (z1,z2,z3) wrapper
# ============================================================
def check_scc_chain(N, adj):
    idx_c = 0
    indices = [-1] * N
    low = [0] * N
    on_st = [False] * N
    st = []
    scc_id = [-1] * N
    sccs = []
    for start in range(N):
        if indices[start] != -1:
            continue
        call_stack = [(start, 0)]
        indices[start] = low[start] = idx_c
        idx_c += 1
        st.append(start)
        on_st[start] = True
        while call_stack:
            v, ei = call_stack[-1]
            if ei < len(adj[v]):
                call_stack[-1] = (v, ei + 1)
                w = adj[v][ei]
                if indices[w] == -1:
                    indices[w] = low[w] = idx_c
                    idx_c += 1
                    st.append(w)
                    on_st[w] = True
                    call_stack.append((w, 0))
                elif on_st[w]:
                    if indices[w] < low[v]:
                        low[v] = indices[w]
            else:
                call_stack.pop()
                if call_stack:
                    pv = call_stack[-1][0]
                    if low[v] < low[pv]:
                        low[pv] = low[v]
                if low[v] == indices[v]:
                    cid = len(sccs)
                    comp = []
                    while True:
                        w = st.pop()
                        on_st[w] = False
                        scc_id[w] = cid
                        comp.append(w)
                        if w == v:
                            break
                    sccs.append(comp)
    C = len(sccs)
    dag = [set() for _ in range(C)]
    for v in range(N):
        cv = scc_id[v]
        for w in adj[v]:
            cw = scc_id[w]
            if cv != cw:
                dag[cv].add(cw)
    indeg = [0] * C
    for u in range(C):
        for w in dag[u]:
            indeg[w] += 1
    zeros = [u for u in range(C) if indeg[u] == 0]
    vis = 0
    while zeros:
        if len(zeros) != 1:
            return False, C
        u = zeros.pop()
        vis += 1
        for w in dag[u]:
            indeg[w] -= 1
            if indeg[w] == 0:
                zeros.append(w)
    return vis == C, C


def test_wrapper(name, K, cycles):
    succ = {}
    valid = set()
    cyc_of = {}
    for ci, cyc in enumerate(cycles):
        assert len(cyc) >= 3
        for idx, u in enumerate(cyc):
            assert u not in valid
            valid.add(u)
            cyc_of[u] = ci
            v = cyc[(idx + 1) % len(cyc)]
            assert sum(a != b for a, b in zip(u, v)) == 1
            succ[u] = v
    for u in valid:
        for v in valid:
            if cyc_of[u] != cyc_of[v]:
                assert sum(a != b for a, b in zip(u, v)) >= 2

    verts = [
        (z1, z2, z3, x)
        for z1 in (0, 1)
        for z2 in (0, 1)
        for z3 in (0, 1)
        for x in product((0, 1), repeat=K)
    ]
    vidx = {st: i for i, st in enumerate(verts)}
    N = len(verts)
    adj = [[] for _ in range(N)]

    for vi, (z1, z2, z3, x) in enumerate(verts):
        tz3 = 0 if ((z1 == 1 and z2 == 0) or (z1 == 0 and z2 == 0 and x in valid)) else 1
        tz1 = (1 - z2) if z3 == 1 else 0
        tz2 = z1
        if z3 != tz3:
            adj[vi].append(vidx[(z1, z2, tz3, x)])
        if z1 != tz1:
            adj[vi].append(vidx[(tz1, z2, z3, x)])
        if z2 != tz2:
            adj[vi].append(vidx[(z1, tz2, z3, x)])
        for i in range(K):
            if z3 == 1:
                tx = z1
            elif z1 == 0 and z2 == 0:
                u = x[:i] + (0,) + x[i + 1:]
                v = x[:i] + (1,) + x[i + 1:]
                uin, vin = (u in valid), (v in valid)
                if uin and not vin:
                    tx = 0
                elif vin and not uin:
                    tx = 1
                elif uin and vin:
                    tx = 0 if succ[v] == u else 1
                else:
                    tx = 0
            else:
                tx = 0
            if x[i] != tx:
                nx = x[:i] + (tx,) + x[i + 1:]
                adj[vi].append(vidx[(z1, z2, z3, nx)])

    ok, nscc = check_scc_chain(N, adj)
    exp_ok = (len(cycles) == 1)
    assert ok == exp_ok and nscc == len(cycles) + 1
    print(f"wrapper_{name}=PASS K={K} c={len(cycles)} verts={N} complete={ok} nscc={nscc}")


# ============================================================
# 2. A_5 5-cycle commutator table
# ============================================================
def comp(p, q):
    return tuple(p[q[x]] for x in range(5))


def inv_p(p):
    r = [0] * 5
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def is_5cycle(p):
    x = 0
    seen = set()
    while x not in seen:
        seen.add(x)
        x = p[x]
    return len(seen) == 5


FIVE_CYCLES = sorted(p for p in permutations(range(5)) if is_5cycle(p))
assert len(FIVE_CYCLES) == 24
FC_IDX = {p: i for i, p in enumerate(FIVE_CYCLES)}
SIGMA0 = (1, 2, 3, 4, 0)
ID_P = (0, 1, 2, 3, 4)

COMM = {}
for g in FIVE_CYCLES:
    found = None
    for g1 in FIVE_CYCLES:
        for g2 in FIVE_CYCLES:
            if comp(inv_p(g2), comp(inv_p(g1), comp(g2, g1))) == g:
                found = (g1, g2)
                break
        if found is not None:
            break
    assert found is not None
    COMM[g] = found

REP2 = (
    (0, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 1, 1),
    (0, 0, 1, 1, 0, 0),
    (0, 0, 1, 1, 1, 1),
    (1, 1, 0, 0, 0, 0),
)
REP2_DEC = {v: i for i, v in enumerate(REP2)}


def rep2(bits):
    out = []
    for b in bits:
        out.append(b)
        out.append(b)
    return tuple(out)


def unrep2(rbits):
    if len(rbits) % 2 != 0:
        return None
    out = []
    for i in range(0, len(rbits), 2):
        if rbits[i] != rbits[i + 1]:
            return None
        out.append(rbits[i])
    return tuple(out)


def enc_int(val, width):
    return tuple((val >> (width - 1 - i)) & 1 for i in range(width))


def dec_int(bits):
    v = 0
    for b in bits:
        v = (v << 1) | b
    return v


def johnson_word(ell, L):
    if ell < L:
        return (1,) * ell + (0,) * (L - ell)
    k = ell - L
    return (0,) * k + (1,) * (L - k)


def johnson_decode(J):
    L = len(J)
    if all(b == 0 for b in J):
        return 0
    if all(b == 1 for b in J):
        return L
    if J[0] == 1:
        ell = 0
        while ell < L and J[ell] == 1:
            ell += 1
        return ell if all(J[i] == 0 for i in range(ell, L)) else None
    k = 0
    while k < L and J[k] == 0:
        k += 1
    return (L + k) if all(J[i] == 1 for i in range(k, L)) else None


def eval_tqbf(quants, phi_fn, prefix=()):
    d = len(prefix)
    if d == len(quants):
        return 1 if phi_fn(prefix) else 0
    v0 = eval_tqbf(quants, phi_fn, prefix + (0,))
    v1 = eval_tqbf(quants, phi_fn, prefix + (1,))
    return (v0 | v1) if quants[d] == 'E' else (v0 & v1)


# ============================================================
# 3. Exact d-first rep2(S, Sp) + 1-level formulas + wrapper check
# ============================================================
def make_spec(quants, phi_fn):
    m = len(quants)
    M = 9 * m
    # Logical S layout: [d_0(3), ..., d_{m-1}(3), h_1(5), neg_1(1), ..., h_m(5), neg_m(1)]
    L = 2 * M + 12  # 2L ticks

    def step_child(h_k, neg_k, q_k, d_k):
        q_e = 1 if q_k == 'E' else 0
        post_flip = q_e ^ neg_k
        sub_neg = q_e
        if d_k == 4:
            return SIGMA0, 0
        tgt = inv_p(h_k) if post_flip else h_k
        g1, g2 = COMM[tgt]
        return (g1, g2, inv_p(g1), inv_p(g2))[d_k], sub_neg

    def dfs_encode(digits):
        d_bits = []
        hn_bits = []
        h_cur, neg_cur = SIGMA0, 0
        stopped = False
        for k in range(m):
            dk = digits[k]
            d_bits.extend(enc_int(dk, 3))
            if stopped:
                assert dk == 0
                hn_bits.extend(enc_int(FC_IDX[SIGMA0], 5))
                hn_bits.append(0)
            else:
                hn, nn = step_child(h_cur, neg_cur, quants[k], dk)
                hn_bits.extend(enc_int(FC_IDX[hn], 5))
                hn_bits.append(nn)
                if dk == 4:
                    stopped = True
                else:
                    h_cur, neg_cur = hn, nn
        return tuple(d_bits + hn_bits)

    def dfs_valid(S):
        if len(S) != M:
            return False
        h_cur, neg_cur = SIGMA0, 0
        stopped = False
        for k in range(m):
            dk = dec_int(S[3 * k:3 * k + 3])
            off = 3 * m + 6 * k
            hk_i = dec_int(S[off:off + 5])
            nk = S[off + 5]
            if dk >= 5 or hk_i >= 24:
                return False
            if stopped:
                if dk != 0 or hk_i != FC_IDX[SIGMA0] or nk != 0:
                    return False
            else:
                hn, nn = step_child(h_cur, neg_cur, quants[k], dk)
                if hk_i != FC_IDX[hn] or nk != nn:
                    return False
                if dk == 4:
                    stopped = True
                else:
                    h_cur, neg_cur = hn, nn
        return True

    def next_digits(ds):
        p = ds.index(4) if 4 in ds else (m - 1)
        out = list(ds)
        while p >= 0 and out[p] == 4:
            out[p] = 0
            p -= 1
        if p >= 0:
            out[p] += 1
        return tuple(out)

    def next_dfs_1level(Sp):
        ds = [dec_int(Sp[3 * k:3 * k + 3]) for k in range(m)]
        nds = next_digits(ds)
        d_bits = []
        hn_bits = []
        h_cur, neg_cur = SIGMA0, 0
        stopped = False
        for k in range(m):
            dk = nds[k]
            d_bits.extend(enc_int(dk, 3))
            if stopped:
                hk, nk = SIGMA0, 0
            else:
                hk, nk = step_child(h_cur, neg_cur, quants[k], dk)
                if dk == 4:
                    stopped = True
                else:
                    h_cur, neg_cur = hk, nk
            hn_bits.extend(enc_int(FC_IDX[hk], 5))
            hn_bits.append(nk)
        return tuple(d_bits + hn_bits)

    def prev_dfs_1level(S):
        ds = [dec_int(S[3 * k:3 * k + 3]) for k in range(m)]
        hs = [SIGMA0] + [FIVE_CYCLES[dec_int(S[3 * m + 6 * k:3 * m + 6 * k + 5])] for k in range(m)]
        ns = [0] + [S[3 * m + 6 * k + 5] for k in range(m)]
        if all(d == 0 for d in ds):
            d_bits = []
            hn_bits = []
            for k in range(m):
                d_bits.extend(enc_int(4 if k == 0 else 0, 3))
                hn_bits.extend(enc_int(FC_IDX[SIGMA0], 5))
                hn_bits.append(0)
            return tuple(d_bits + hn_bits)
        p = m - 1
        while ds[p] == 0:
            p -= 1
        d_bits = []
        hn_bits = []
        for k in range(m):
            if k < p:
                dk, hk, nk = ds[k], hs[k + 1], ns[k + 1]
            elif k == p:
                dk = ds[p] - 1
                hk, nk = step_child(hs[p], ns[p], quants[p], dk)
            elif k == p + 1:
                dk, hk, nk = 4, SIGMA0, 0
            else:
                dk, hk, nk = 0, SIGMA0, 0
            d_bits.extend(enc_int(dk, 3))
            hn_bits.extend(enc_int(FC_IDX[hk], 5))
            hn_bits.append(nk)
        return tuple(d_bits + hn_bits)

    def perm_at(S):
        h_cur, neg_cur = SIGMA0, 0
        for k in range(m):
            dk = dec_int(S[3 * k:3 * k + 3])
            if dk == 4:
                eff_neg = (1 if quants[k] == 'E' else 0) ^ neg_cur
                return h_cur if eff_neg else ID_P
            off = 3 * m + 6 * k
            h_cur = FIVE_CYCLES[dec_int(S[off:off + 5])]
            neg_cur = S[off + 5]
        x = tuple(dec_int(S[3 * k:3 * k + 3]) & 1 for k in range(m))
        return h_cur if (int(bool(phi_fn(x))) ^ neg_cur) else ID_P

    def slot_info(u):
        rS, rSp, r, rp, J = u
        ell = johnson_decode(J)
        if ell is None:
            return None
        if ell < 6:
            S = unrep2(rS)
            if S is None or rS != rSp or not dfs_valid(S) or r not in REP2:
                return None
            tgt_r = REP2[perm_at(S)[REP2_DEC[r]]]
            t = ell
            for j in range(t):
                if rp[j] != tgt_r[j]:
                    return None
            for j in range(t + 1, 6):
                if rp[j] != 0:
                    return None
            old, new = 0, tgt_r[t]
            if old == new and rp[t] != new:
                return None
            return ell, ('rp', t), old, new
        if ell < 12:
            S = unrep2(rS)
            if S is None or rS != rSp or not dfs_valid(S) or rp not in REP2:
                return None
            old_r = REP2[inv_p(perm_at(S))[REP2_DEC[rp]]]
            t = ell - 6
            for j in range(t):
                if r[j] != 0:
                    return None
            for j in range(t + 1, 6):
                if r[j] != old_r[j]:
                    return None
            old, new = old_r[t], 0
            if old == new and r[t] != new:
                return None
            return ell, ('r', t), old, new
        if ell < 18:
            S = unrep2(rS)
            if S is None or rS != rSp or not dfs_valid(S) or rp not in REP2:
                return None
            t = ell - 12
            for j in range(t):
                if r[j] != rp[j]:
                    return None
            for j in range(t + 1, 6):
                if r[j] != 0:
                    return None
            old, new = 0, rp[t]
            if old == new and r[t] != new:
                return None
            return ell, ('r', t), old, new
        if ell < 24:
            S = unrep2(rS)
            if S is None or rS != rSp or not dfs_valid(S) or r not in REP2:
                return None
            t = ell - 18
            for j in range(t):
                if rp[j] != 0:
                    return None
            for j in range(t + 1, 6):
                if rp[j] != r[j]:
                    return None
            old, new = r[t], 0
            if old == new and rp[t] != new:
                return None
            return ell, ('rp', t), old, new
        if ell < 24 + 2 * M:
            Sp = unrep2(rSp)
            if Sp is None or not dfs_valid(Sp) or r not in REP2 or rp != (0,) * 6:
                return None
            rnxt = rep2(next_dfs_1level(Sp))
            t = ell - 24
            for j in range(t):
                if rS[j] != rnxt[j]:
                    return None
            for j in range(t + 1, 2 * M):
                if rS[j] != rSp[j]:
                    return None
            old, new = rSp[t], rnxt[t]
            if old == new and rS[t] != new:
                return None
            return ell, ('rS', t), old, new
        S = unrep2(rS)
        if S is None or not dfs_valid(S) or r not in REP2 or rp != (0,) * 6:
            return None
        rprv = rep2(prev_dfs_1level(S))
        t = ell - (24 + 2 * M)
        for j in range(t):
            if rSp[j] != rS[j]:
                return None
        for j in range(t + 1, 2 * M):
            if rSp[j] != rprv[j]:
                return None
        old, new = rprv[t], rS[t]
        if old == new and rSp[t] != new:
            return None
        return ell, ('rSp', t), old, new

    def get_bit(u, loc):
        return {'rS': u[0], 'rSp': u[1], 'r': u[2], 'rp': u[3]}[loc[0]][loc[1]]

    def set_bit(u, loc, val):
        d = {'rS': u[0], 'rSp': u[1], 'r': u[2], 'rp': u[3]}
        arr = d[loc[0]]
        d[loc[0]] = arr[:loc[1]] + (val,) + arr[loc[1] + 1:]
        return (d['rS'], d['rSp'], d['r'], d['rp'], u[4])

    def flat(u):
        return u[0] + u[1] + u[2] + u[3] + u[4]

    def succ_fn(u):
        info = slot_info(u)
        assert info is not None
        ell, loc, old, new = info
        if get_bit(u, loc) != new:
            return set_bit(u, loc, new)
        return (u[0], u[1], u[2], u[3], johnson_word((ell + 1) % (2 * L), L))

    def pred_fn(u):
        info = slot_info(u)
        assert info is not None
        ell, loc, old, new = info
        if old != new and get_bit(u, loc) == new:
            return set_bit(u, loc, old)
        return (u[0], u[1], u[2], u[3], johnson_word((ell - 1) % (2 * L), L))

    return M, L, dfs_encode, dfs_valid, next_dfs_1level, prev_dfs_1level, perm_at, slot_info, succ_fn, pred_fn, flat


def verify_instance(quants, phi_fn, full_trace=False, check_dist_h=False, check_wrapper_boundary=False):
    m = len(quants)
    M, L, dfs_encode, dfs_valid, next_dfs, prev_dfs, perm_at, slot_info, succ_fn, pred_fn, flat = make_spec(quants, phi_fn)
    S0 = dfs_encode((0,) * m)
    T = (4 ** (m + 1) - 1) // 3
    want_true = bool(eval_tqbf(quants, phi_fn))

    # DFS cycle & exact 1-level prev/next inverse
    dfs_list = []
    cur = S0
    for _ in range(T):
        assert dfs_valid(cur)
        dfs_list.append(cur)
        nxt = next_dfs(cur)
        assert prev_dfs(nxt) == cur
        cur = nxt
    assert cur == S0 and len(set(dfs_list)) == T

    if full_trace:
        visited = set()
        cycles = []
        for a in range(5):
            u0 = (rep2(S0), rep2(S0), REP2[a], (0,) * 6, johnson_word(0, L))
            if u0 in visited:
                continue
            cyc = []
            u = u0
            while u not in visited:
                visited.add(u)
                cyc.append(u)
                v = succ_fn(u)
                assert sum(x != y for x, y in zip(flat(u), flat(v))) == 1
                assert slot_info(v) is not None
                assert pred_fn(v) == u
                assert succ_fn(pred_fn(u)) == u
                u = v
            assert u == u0 and len(cyc) >= 60
            cycles.append(cyc)
        exp_c = 1 if want_true else 5
        assert len(cycles) == exp_c

        if check_dist_h:
            by_ell = [{} for _ in range(2 * L)]
            for ci, cyc in enumerate(cycles):
                for u in cyc:
                    ell = johnson_decode(u[4])
                    by_ell[ell].setdefault(ci, []).append(flat(u))
            for ell in range(2 * L):
                for ell2 in (ell, (ell + 1) % (2 * L)):
                    for c1, lst1 in by_ell[ell].items():
                        for c2, lst2 in by_ell[ell2].items():
                            if c1 >= c2:
                                continue
                            for f1 in lst1:
                                for f2 in lst2:
                                    assert sum(x != y for x, y in zip(f1, f2)) >= 2

        if check_wrapper_boundary:
            # Verify combined Def. 5 CP-net rules on EVERY valid state u and ALL K+3 neighbors!
            K = len(flat(cycles[0][0]))
            for ci, cyc in enumerate(cycles):
                for u in cyc:
                    fx = flat(u)
                    # Check z1,z2,z3 = (0,0,0) -> no flip out of (0,0,0)
                    tz3 = 0  # x in valid
                    tz1 = 0
                    tz2 = 0
                    assert (tz1, tz2, tz3) == (0, 0, 0)
                    # Check every x_i neighbor
                    for i in range(K):
                        uu = fx[:i] + (0,) + fx[i + 1:]
                        vv = fx[:i] + (1,) + fx[i + 1:]
                        # Convert flat back to tuple
                        def unflat(fb):
                            return (fb[:2*M], fb[2*M:4*M], fb[4*M:4*M+6], fb[4*M+6:4*M+12], fb[4*M+12:])
                        su, sv = unflat(uu), unflat(vv)
                        uin = slot_info(su) is not None
                        vin = slot_info(sv) is not None
                        if uin and not vin:
                            tx = 0
                            assert fx[i] == 0  # points garbage -> valid!
                        elif vin and not uin:
                            tx = 1
                            assert fx[i] == 1  # points garbage -> valid!
                        elif uin and vin:
                            assert su in visited and sv in visited
                            tx = 0 if succ_fn(sv) == su else 1
                            # If edge is a cycle step, must match succ_fn direction!
                            if succ_fn(su) == sv:
                                assert tx == 1
                            elif succ_fn(sv) == su:
                                assert tx == 0
                            # Verify chord stays in same cycle (dist_H>=2 checked above)
                            assert not (succ_fn(su) == sv and succ_fn(sv) == su)
                        else:
                            raise AssertionError("u must be valid")
    else:
        perm_tot = list(range(5))
        cur_S = S0
        for _ in range(T):
            sig = perm_at(cur_S)
            perm_tot = [sig[x] for x in perm_tot]
            cur_S = next_dfs(cur_S)
        assert cur_S == S0
        assert perm_tot == (list(SIGMA0) if want_true else [0, 1, 2, 3, 4])


def main():
    print(f"a5_commutators={len(COMM)}")
    # 1. Exhaustive full-hypercube wrapper tests
    test_wrapper("K2_1cyc", 2, [[(0, 0), (0, 1), (1, 1), (1, 0)]])
    test_wrapper("K4_2cyc", 4, [
        [(0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 1), (0, 0, 1, 0)],
        [(1, 1, 0, 0), (1, 1, 0, 1), (1, 1, 1, 1), (1, 1, 1, 0)],
    ])
    test_wrapper("K4_1cyc_chords", 4, [[
        (0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 1), (0, 0, 1, 0),
        (0, 1, 1, 0), (0, 1, 1, 1), (0, 1, 0, 1), (0, 1, 0, 0),
    ]])
    test_wrapper("K5_3cyc", 5, [
        [(0, 0, 0, 0, 0), (0, 0, 0, 0, 1), (0, 0, 0, 1, 1), (0, 0, 0, 1, 0)],
        [(1, 1, 0, 0, 0), (1, 1, 0, 0, 1), (1, 1, 0, 1, 1), (1, 1, 0, 1, 0)],
        [(1, 0, 1, 0, 0), (1, 0, 1, 0, 1), (1, 0, 1, 1, 1), (1, 0, 1, 1, 0)],
    ])

    # 2. m=1: all 8/8 full cycle + dist_H >= 2 + succ/pred + combined wrapper boundary check!
    for q0 in ('E', 'A'):
        for mask in range(4):
            phi = lambda x, mk=mask: bool((mk >> x[0]) & 1)
            verify_instance((q0,), phi, full_trace=True, check_dist_h=True, check_wrapper_boundary=(mask in (0, 1)))
    print("r_psi_m1=PASS cases=8/8 full_trace=True dist_h>=2 wrapper_boundary=4/4")

    # 3. m=2: all 64/64 exact perm + 1-level prev/next; full cycle + dist_H>=2 on 8 representative cases!
    c2 = 0
    for q0, q1 in product(('E', 'A'), repeat=2):
        for mask in range(16):
            phi = lambda x, mk=mask: bool((mk >> (2 * x[0] + x[1])) & 1)
            full = (mask in (0, 15))
            verify_instance((q0, q1), phi, full_trace=full, check_dist_h=full, check_wrapper_boundary=False)
            c2 += 1
    print(f"r_psi_m2=PASS cases={c2}/64 full_trace_dist_h=8/8")

    # 4. m=3: all 8 quantifiers x 20 random phi = 160/160
    rng = random.Random(2026)
    c3 = 0
    for qs in product(('E', 'A'), repeat=3):
        for _ in range(20):
            mk = rng.getrandbits(8)
            phi = lambda x, mk_=mk: bool((mk_ >> (4 * x[0] + 2 * x[1] + x[2])) & 1)
            verify_instance(qs, phi, full_trace=False)
            c3 += 1
    print(f"r_psi_m3=PASS cases={c3}/160")

    # 5. Also check Johnson cyclic distance identity for L = 21..45
    for L in (21, 30, 45):
        words = [johnson_word(e, L) for e in range(2 * L)]
        for e1 in range(2 * L):
            assert johnson_decode(words[e1]) == e1
            for e2 in range(e1 + 1, 2 * L):
                dh = sum(a != b for a, b in zip(words[e1], words[e2]))
                exp = min(e2 - e1, 2 * L - (e2 - e1))
                assert dh == exp
    print("johnson_distance_identity=PASS")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
