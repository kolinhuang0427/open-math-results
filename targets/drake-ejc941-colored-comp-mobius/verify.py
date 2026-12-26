"""Exact pure-integer verifier for Drake-Petersen (EJC 14, 2007, #R23) Mobius formula."""
import sys


def alt_sign(d):
    s = 1
    for _ in range(d):
        s = -s
    return s


def binom(n, k):
    if k < 0 or k > n or n < 0:
        return 0
    if k == 0 or k == n:
        return 1
    row = [1]
    for _ in range(n):
        nxt = [1]
        for i in range(len(row) - 1):
            nxt.append(row[i] + row[i + 1])
        nxt.append(1)
        row = nxt
    return row[k]


def ipow(base, exp):
    out = 1
    for _ in range(exp):
        out = out * base
    return out


def comp_rank(comp):
    tot = 0
    for _, s in comp:
        tot = tot + s
    return tot


def gen_comps(m, rk):
    if rk == 0:
        return [()]
    res = []

    def dfs(rem, cur):
        if rem == 0:
            res.append(tuple(cur))
            return
        for s in range(1, rem + 1):
            for c in range(m):
                cur.append((c, s))
                dfs(rem - s, cur)
                cur.pop()

    dfs(rk, [])
    return res


def covers_up_def(alpha, m):
    out = set()
    k = len(alpha)
    if k == 0:
        for c in range(m):
            out.add(((c, 1),))
        return out
    for j in range(k):
        cj, aj = alpha[j]
        pre = alpha[:j]
        suf = alpha[j + 1 :]
        out.add(pre + ((cj, aj + 1),) + suf)
        for h in range(aj):
            out.add(pre + ((cj, h + 1), (cj, aj - h)) + suf)
        for h in range(aj):
            for c2 in range(m):
                if c2 == cj:
                    continue
                if h == 0:
                    mid = ((c2, 1), (cj, aj))
                else:
                    mid = ((cj, h), (c2, 1), (cj, aj - h))
                out.add(pre + mid + suf)
    last_c = alpha[k - 1][0]
    for c2 in range(m):
        if c2 != last_c:
            out.add(alpha + ((c2, 1),))
    return out


def urn_moves(urns):
    nonempty = [i for i in range(len(urns)) if urns[i][1] > 0]
    out = []
    ne_len = len(nonempty)
    for pos in range(ne_len):
        i = nonempty[pos]
        ci, bi = urns[i]
        has_h = pos > 0
        has_j = pos + 1 < ne_len
        h = nonempty[pos - 1] if has_h else -1
        j = nonempty[pos + 1] if has_j else -1
        ch = urns[h][0] if has_h else -1
        bh = urns[h][1] if has_h else 0
        cj = urns[j][0] if has_j else -1
        bj = urns[j][1] if has_j else 0
        if bi >= 2 or (not has_h) or ch != ci:
            u = list(urns)
            u[i] = (ci, bi - 1) if bi > 1 else (-1, 0)
            out.append(((i + 1, 1), tuple(u)))
        if bi == 1 and has_h and has_j and ch == cj and ch != ci:
            u = list(urns)
            u[h] = (-1, 0)
            u[j] = (-1, 0)
            u[i] = (ch, bh + bj)
            out.append(((i + 1, 2), tuple(u)))
        if bi >= 2 and has_j and cj == ci:
            u = list(urns)
            u[j] = (-1, 0)
            u[i] = (ci, bi + bj - 1)
            out.append(((i + 1, 3), tuple(u)))
    return out


def norm_urns(urns):
    return tuple((c, b) for c, b in urns if b > 0)


def covers_down_urn(alpha):
    res = set()
    for _, nxt in urn_moves(alpha):
        res.add(norm_urns(nxt))
    return res


def all_below(top):
    seen = {top}
    q = [top]
    while q:
        x = q.pop()
        for y in covers_down_urn(x):
            if y not in seen:
                seen.add(y)
                q.append(y)
    return seen


def exact_mobius_all(top):
    below = all_below(top)
    rev = {x: [] for x in below}
    for x in below:
        for y in covers_down_urn(x):
            rev[y].append(x)
    above = {}

    def get_above(z):
        if z in above:
            return above[z]
        s = set()
        for p in rev[z]:
            s.add(p)
            for t in get_above(p):
                s.add(t)
        above[z] = s
        return s

    by_rank = sorted(below, key=lambda a: -comp_rank(a))
    mu = {top: 1}
    for z in by_rank:
        if z == top:
            continue
        tot = 0
        for t in get_above(z):
            tot = tot + mu[t]
        mu[z] = -tot
    return mu


def gen_combos(seq, k):
    if k == 0:
        yield ()
        return
    n = len(seq)
    if k > n:
        return

    def rec(start, left, cur):
        if left == 0:
            yield tuple(cur)
            return
        limit = n - left + 1
        for idx in range(start, limit):
            cur.append(seq[idx])
            for rest in rec(idx + 1, left - 1, cur):
                yield rest
            cur.pop()

    for item in rec(0, k, []):
        yield item


def gen_subsets(seq):
    res = [[]]
    for x in seq:
        extra = [r + [x] for r in res]
        res.extend(extra)
    return res


def is_deletable(beta, j):
    return beta[j][1] == 1 and (j == 0 or beta[j - 1][0] != beta[j][0])


def theorem1_mobius(alpha, beta, require_adj=True, require_del=True, sub_w=True):
    k = len(beta)
    ell = len(alpha)
    rk_a = comp_rank(alpha)
    rk_b = comp_rank(beta)
    if rk_a > rk_b:
        return 0
    if ell == 0:
        if require_del:
            for j in range(k):
                if not is_deletable(beta, j):
                    return 0
        return alt_sign(rk_b)
    if require_del:
        del_idx = [j for j in range(k) if is_deletable(beta, j)]
        non_del = [j for j in range(k) if not is_deletable(beta, j)]
    else:
        del_idx = list(range(k))
        non_del = []
    total = 0
    for add in gen_subsets(del_idx):
        chosen = sorted(non_del + add)
        n = len(chosen)
        if n < ell:
            continue
        for cuts in gen_combos(list(range(1, n)), ell - 1):
            bounds = (0,) + cuts + (n,)
            prod = 1
            for r in range(ell):
                blk = chosen[bounds[r] : bounds[r + 1]]
                dr, ar = alpha[r]
                color_ok = True
                for i in blk:
                    if beta[i][0] != dr:
                        color_ok = False
                        break
                if not color_ok:
                    prod = 0
                    break
                u = 0
                w = 0
                adj_ok = True
                for s in range(len(blk) - 1):
                    if blk[s] + 1 < blk[s + 1]:
                        u = u + 1
                    else:
                        if require_adj and beta[blk[s]][1] < 2:
                            adj_ok = False
                            break
                        w = w + 1
                if not adj_ok:
                    prod = 0
                    break
                v = 0
                s_sum = 0
                for i in blk:
                    bi = beta[i][1]
                    s_sum = s_sum + bi
                    if bi >= 2:
                        v = v + 1
                excess = s_sum - ar
                top_k = excess - w if sub_w else excess
                term = binom(u + v, top_k)
                if term == 0:
                    prod = 0
                    break
                prod = prod * term
            total = total + prod
    return alt_sign(rk_b - rk_a) * total


def dec_chain_counts(top):
    counts = {}

    def dfs(urns, has_prev, prev_lab):
        n = norm_urns(urns)
        counts[n] = counts.get(n, 0) + 1
        for lab, nxt in urn_moves(urns):
            if (not has_prev) or lab < prev_lab:
                dfs(nxt, True, lab)

    dfs(top, False, (0, 0))
    return counts


def verify_covers_and_labels():
    checked = 0
    for m, max_rk in [(1, 6), (2, 5), (3, 4)]:
        layers = [{()}]
        for r in range(max_rk):
            nxt = set()
            for a in layers[-1]:
                for b in covers_up_def(a, m):
                    nxt.add(b)
            layers.append(nxt)
            expected = m * ipow(m + 1, r)
            if len(nxt) != expected:
                sys.exit("COUNT_FAIL")
        for r in range(max_rk):
            up_map = {a: covers_up_def(a, m) for a in layers[r]}
            for b in layers[r + 1]:
                exp_down = {a for a in layers[r] if b in up_map[a]}
                moves = urn_moves(b)
                got_list = [norm_urns(u) for _, u in moves]
                got_down = set(got_list)
                if len(got_list) != len(got_down):
                    sys.exit("LABEL_DUP_FAIL")
                if exp_down != got_down:
                    sys.exit("COVER_BIJ_FAIL")
                checked = checked + 1
    print(f"COVER_LABELS_OK tops={checked}")


def verify_cl_axioms():
    checked = 0
    for m, max_rk in [(1, 6), (2, 5), (3, 4)]:
        for rk in range(max_rk + 1):
            for top in gen_comps(m, rk):
                inc = {}

                def dfs_inc(u, has_prev, prev_lab, labs):
                    n = norm_urns(u)
                    inc.setdefault(n, []).append(labs)
                    for lab, nxt in urn_moves(u):
                        if (not has_prev) or lab >= prev_lab:
                            dfs_inc(nxt, True, lab, labs + (lab,))

                dfs_inc(top, False, (0, 0), ())
                below = all_below(top)
                if set(inc.keys()) != below:
                    sys.exit("CL_MISSING_FAIL")
                for bot in below:
                    if len(inc[bot]) != 1:
                        sys.exit("CL_MULTI_FAIL")
                checked = checked + len(below)
    # Extra higher-rank stress tops (verify unique inc chain and lex-min on selected)
    stress = [
        ((0, 3), (0, 2), (0, 2), (0, 2)),
        ((0, 2), (1, 1), (0, 2), (1, 1), (0, 2)),
        ((0, 2), (0, 1), (1, 1), (0, 1), (1, 1), (0, 1), (2, 1), (0, 1)),
        ((0, 2), (0, 1), (1, 1), (0, 1), (1, 1), (0, 1), (2, 1), (1, 1), (0, 1)),
    ]
    stress_cnt = 0
    for top in stress:
        inc = {}

        def dfs_s(u, has_prev, prev_lab, labs):
            n = norm_urns(u)
            inc.setdefault(n, []).append(labs)
            for lab, nxt in urn_moves(u):
                if (not has_prev) or lab >= prev_lab:
                    dfs_s(nxt, True, lab, labs + (lab,))

        dfs_s(top, False, (0, 0), ())
        below = all_below(top)
        if set(inc.keys()) != below:
            sys.exit("CL_STRESS_MISSING_FAIL")
        for bot in below:
            if len(inc[bot]) != 1:
                sys.exit("CL_STRESS_MULTI_FAIL")
        stress_cnt = stress_cnt + len(below)
    # Verify inc[0] == lex-min chain exhaustively for m=2 rk<=5 (3125 intervals)
    lm_cnt = 0
    for rk in range(6):
        for top in gen_comps(2, rk):
            all_c = {}

            def dfs_all(u, labs):
                n = norm_urns(u)
                all_c.setdefault(n, []).append(labs)
                for lab, nxt in urn_moves(u):
                    dfs_all(nxt, labs + (lab,))

            dfs_all(top, ())
            for bot, clist in all_c.items():
                lm = min(clist)
                inc_c = [l for l in clist if all(l[i] <= l[i + 1] for i in range(len(l) - 1))]
                if len(inc_c) != 1 or inc_c[0] != lm:
                    sys.exit("CL_LEXMIN_FAIL")
                lm_cnt = lm_cnt + 1
    print(f"CL_AXIOMS_OK intervals={checked} stress={stress_cnt} lexmin_m2={lm_cnt}")


def verify_theorem1_direct():
    total = 0
    dec_match = 0
    for m, max_rk in [(1, 7), (2, 5), (3, 4)]:
        for rk in range(max_rk + 1):
            for beta in gen_comps(m, rk):
                mu = exact_mobius_all(beta)
                dcounts = dec_chain_counts(beta)
                for alpha, exact_val in mu.items():
                    pred = theorem1_mobius(alpha, beta)
                    if pred != exact_val:
                        sys.exit("THM1_DIRECT_FAIL")
                    d_pred = alt_sign(rk - comp_rank(alpha)) * dcounts.get(alpha, 0)
                    if d_pred != exact_val:
                        sys.exit("DEC_CHAIN_FAIL")
                    total = total + 1
                    dec_match = dec_match + 1
    bigger = [
        ((0, 2), (1, 1), (0, 1), (1, 1), (0, 2)),
        ((0, 1), (1, 1), (0, 2), (1, 1), (0, 1), (1, 1)),
        ((0, 2), (1, 1), (2, 1), (0, 1), (1, 1), (0, 1)),
        ((0, 2), (0, 1), (1, 1), (2, 1), (0, 2)),
        ((0, 1), (1, 1), (2, 1), (3, 1), (0, 1), (1, 1)),
        ((0, 3), (1, 1), (0, 2), (0, 2)),
    ]
    big_cnt = 0
    for beta in bigger:
        mu = exact_mobius_all(beta)
        for alpha, exact_val in mu.items():
            if theorem1_mobius(alpha, beta) != exact_val:
                sys.exit("THM1_BIG_FAIL")
            big_cnt = big_cnt + 1
    nc_cnt = 0
    for m, max_rk in [(2, 4), (3, 3)]:
        comps = []
        for rk in range(max_rk + 1):
            comps.extend(gen_comps(m, rk))
        bmap = {b: all_below(b) for b in comps}
        for b in comps:
            for a in comps:
                if a in bmap[b]:
                    continue
                if theorem1_mobius(a, b) != 0:
                    sys.exit("THM1_NONCOMP_FAIL")
                nc_cnt = nc_cnt + 1
    print(f"THM1_DIRECT_OK exact={total} dec={dec_match} bigger={big_cnt} noncomp={nc_cnt}")


def verify_corollaries():
    # Corollary 1 (Prop 4.2): lower intervals
    c1 = 0
    for m, max_rk in [(1, 6), (2, 5), (3, 4)]:
        for rk in range(max_rk + 1):
            for beta in gen_comps(m, rk):
                all_ones_alt = True
                for j in range(len(beta)):
                    if beta[j][1] != 1:
                        all_ones_alt = False
                        break
                    if j > 0 and beta[j - 1][0] == beta[j][0]:
                        all_ones_alt = False
                        break
                exp = alt_sign(rk) if all_ones_alt else 0
                got = theorem1_mobius((), beta)
                if got != exp:
                    sys.exit("COR1_FAIL")
                c1 = c1 + 1
    # Corollary 2 (Prop 4.3 generalization): omega_n for n=1..7, a=1..n
    c2 = 0
    for n in range(1, 8):
        w = []
        for idx in range(2 * n - 1):
            col = 0 if (idx == 0 or w[-1][0] == 1) else 1
            w.append((col, 1))
        w = tuple(w)
        for a in range(1, n + 1):
            exp_sum = 0
            for t in range(a, n + 1):
                exp_sum = exp_sum + binom(n, t) * binom(t - 1, a - 1)
            exp = alt_sign(a - 1) * exp_sum
            got = theorem1_mobius(((0, a),), w)
            if got != exp:
                sys.exit("COR2_FAIL")
            if a == 1 and got != ipow(2, n) - 1:
                sys.exit("PROP43_FAIL")
            if a == 2 and got != -((n - 2) * ipow(2, n - 1) + 1):
                sys.exit("COR2_A2_FAIL")
            c2 = c2 + 1
    # m=1 binary subword order spot checks
    spots = [
        (((0, 2),), ((0, 4),), 0),
        (((0, 1),), ((0, 2), (0, 2)), -1),
        (((0, 1), (0, 1)), ((0, 2), (0, 1), (0, 2)), -1),
        (((0, 1),), ((0, 2), (0, 1), (0, 2)), 0),
        (((0, 2),), ((0, 2), (0, 2)), 2),
        (((0, 2),), ((0, 3), (0, 3)), 0),
        (((0, 3),), ((0, 3), (0, 3)), -1),
        (((0, 1), (0, 1)), ((0, 1), (0, 1), (0, 2)), 1),
    ]
    for a, b, exp in spots:
        if theorem1_mobius(a, b) != exp:
            sys.exit("M1_SPOT_FAIL")
    print(f"COROLLARIES_OK cor1={c1} cor2={c2} m1_spots={len(spots)}")


def verify_negative_mutations():
    # Dropping adjacency condition (b_{i_s} >= 2) miscomputes mu((1), (2,1,2)) (true=0)
    m_adj = theorem1_mobius(((0, 1),), ((0, 2), (0, 1), (0, 2)), require_adj=False)
    # Dropping deletability condition miscomputes mu((1), (2,1,2)) (true=0)
    m_del = theorem1_mobius(((0, 1),), ((0, 2), (0, 1), (0, 2)), require_del=False)
    # Dropping w(B_r) shift miscomputes mu((2), (2,2)) (true=2)
    m_subw = theorem1_mobius(((0, 2),), ((0, 2), (0, 2)), sub_w=False)
    if m_adj == 0 or m_del == 0 or m_subw == 2:
        sys.exit("MUTATION_DID_NOT_TRIGGER")
    print(f"NEG_MUTATIONS_OK no_adj={m_adj} no_del={m_del} no_subw={m_subw}")


def main():
    verify_covers_and_labels()
    verify_cl_axioms()
    verify_theorem1_direct()
    verify_corollaries()
    verify_negative_mutations()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
