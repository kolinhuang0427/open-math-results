"""Independent pure-integer verifier for erdelyi-1004.3659-fallback-control-params.

Zero floats, zero division, zero modulo, zero bit operations. AST self-audited.
"""

import ast
import itertools
import random


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_ops = (
        ast.Div, ast.FloorDiv, ast.Mod,
        ast.BitAnd, ast.BitOr, ast.BitXor, ast.LShift, ast.RShift, ast.Invert,
    )
    banned_names = {"float", "eval", "exec", "compile", "__import__", "divmod"}
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError("Float constant forbidden")
        if isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError("Banned BinOp: " + type(node.op).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            raise AssertionError("Banned AugAssign: " + type(node.op).__name__)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Invert):
            raise AssertionError("Banned UnaryOp Invert")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError("Banned Name: " + node.id)
    return count


def fv_winners(cands, votes):
    if not cands:
        return set()
    n = len(votes)
    if n == 0:
        return set(cands)
    cset = set(cands)
    filt = [[x for x in v if x in cset] for v in votes]
    for lvl in range(1, len(cands) + 1):
        sc = {x: 0 for x in cands}
        for v in filt:
            for x in v[:lvl]:
                sc[x] += 1
        maj = [x for x in cands if 2 * sc[x] > n]
        if len(maj) == 1:
            return set(maj)
        if len(maj) >= 2:
            mx = max(sc[x] for x in maj)
            return {x for x in maj if sc[x] == mx}
    sc = {x: 0 for x in cands}
    for v in filt:
        for x in v:
            sc[x] += 1
    mx = max(sc.values())
    return {x for x in cands if sc[x] == mx}


def has_k_multicolored_clique(parts, edges):
    k = len(parts)
    if any(not p for p in parts):
        return False
    eset = set()
    for u, v in edges:
        eset.add((u, v))
        eset.add((v, u))
    for choice in itertools.product(*parts):
        ok = True
        for a in range(k):
            for b in range(a + 1, k):
                if (choice[a], choice[b]) not in eset:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return True
    return False


def build_ccac_hardness(k, parts, edges):
    vpart = {}
    vlbl = {}
    for a, p in enumerate(parts):
        for idx, u in enumerate(p):
            vpart[u] = a
            vlbl[u] = idx + 1
    eab = {(a, b): [] for a in range(k) for b in range(a + 1, k)}
    for u, w in edges:
        a, b = vpart[u], vpart[w]
        if a > b:
            u, w, a, b = w, u, b, a
        eab[(a, b)].append((u, w))
    groups = [(("V", a), [("v", u) for u in parts[a]]) for a in range(k)]
    for a in range(k):
        for b in range(a + 1, k):
            groups.append((("E", a, b), [("e", a, b, u, w) for u, w in eab[(a, b)]]))
    kp = len(groups)
    assert 2 * kp == k * (k + 1)
    d_set = [x for _, lst in groups for x in lst]
    big_a = kp + 4 * (k - 1)
    i_lvl = 2 * kp + 1
    c = ("c",)
    er = [("er", r) for r in range(kp)]
    c_set = [c] + er
    dcnt = [0]

    def dummies(cnt):
        out = []
        for _ in range(cnt):
            dcnt[0] += 1
            g = ("g", dcnt[0])
            c_set.append(g)
            out.append(g)
        return out

    all_e = [x for tag, lst in groups if tag[0] == "E" for x in lst]
    votes = []
    for _ in range(big_a - 1):
        votes.append([c] + er + all_e)
    votes.append([c] + er)
    votes.append(dummies(i_lvl - 1) + [c])
    for r, (_, lst) in enumerate(groups):
        votes.append(dummies(i_lvl - 1) + lst + [er[r]])

    def kf_asc(x):
        if x[0] == "v":
            return (vlbl[x[1]], 0, 0, 0)
        return (vlbl[x[3]], 1, x[2], vlbl[x[4]])

    def kf_desc(x):
        t = kf_asc(x)
        return (-t[0], t[1], t[2], t[3])

    for a in range(k - 1):
        ga = [("v", u) for u in parts[a]]
        for b in range(a + 1, k):
            ga += [("e", a, b, u, w) for u, w in eab[(a, b)]]
        votes.append(dummies(i_lvl - 1) + sorted(ga, key=kf_asc))
        votes.append(dummies(i_lvl - 1) + sorted(ga, key=kf_desc))

    def ks_asc(x):
        if x[0] == "v":
            return (vlbl[x[1]], 0, 0, 0)
        return (vlbl[x[4]], 1, x[1], vlbl[x[3]])

    def ks_desc(x):
        t = ks_asc(x)
        return (-t[0], t[1], t[2], t[3])

    for b in range(1, k):
        hb = [("v", u) for u in parts[b]]
        for a in range(b):
            hb += [("e", a, b, u, w) for u, w in eab[(a, b)]]
        votes.append(dummies(i_lvl - 1) + sorted(hb, key=ks_asc))
        votes.append(dummies(i_lvl - 1) + sorted(hb, key=ks_desc))

    assert len(votes) == 2 * big_a + 1
    assert len(votes) == k * k + 9 * k - 7
    assert set(c_set).isdisjoint(set(d_set))
    return c_set, d_set, votes, c, kp, i_lvl, big_a


def ccac_w1_member_check(c_set, d_set, votes, c, k):
    n = len(votes)
    if n == 0:
        return len(c_set) == 1
    c_only = [[x for x in v if x in c_set] for v in votes]
    pos_c = [{x: idx + 1 for idx, x in enumerate(v)} for v in c_only]
    tot_c = {x: sum(1 for v in c_only if x in v) for x in c_set}
    # Step 4 check
    if (
        all(2 * tot_c[x] <= n for x in c_set)
        and all(tot_c[x] < tot_c[c] for x in c_set if x != c)
    ):
        return True
    # Precompute pos_j(d) = 1 + |{x in C : x >_j d}|
    cset = set(c_set)
    pos_d = []
    for v in votes:
        seen_c = 0
        pd = {}
        for x in v:
            if x in cset:
                seen_c += 1
            else:
                pd[x] = seen_c + 1
        pos_d.append(pd)
    # Check k' = 0, 1 directly
    for kp in range(0, min(k, len(d_set), 1) + 1):
        for sub in itertools.combinations(d_set, kp):
            if fv_winners(c_set + list(sub), votes) == {c}:
                return True
    # k' >= 2 via Theorem 1.3 Multicolored Clique construction
    inf = 10 ** 9
    for kp in range(2, min(k, len(d_set)) + 1):
        for i_lvl in range(1, len(c_set) + kp + 1):
            p_set = [
                b for b in c_set
                if b != c and any(i_lvl - kp <= p.get(b, inf) <= i_lvl for p in pos_c)
            ]
            pset = set(p_set)
            outside = [b for b in c_set if b != c and b not in pset]
            if any(2 * sum(1 for p in pos_c if p.get(b, inf) < i_lvl - kp) > n for b in outside):
                continue
            sig_of = {}
            for d in d_set:
                sig = []
                for j in range(n):
                    pdj = pos_d[j].get(d, inf)
                    if pdj > i_lvl:
                        sig.append(0)
                    elif pdj < i_lvl - kp:
                        sig.append(kp + 2)
                    else:
                        sig.append(i_lvl + 1 - pdj)
                sig_of[d] = tuple(sig)
            present_sigs = sorted(set(sig_of.values()))
            by_sig = {s: [d for d in d_set if sig_of[d] == s] for s in present_sigs}
            # Only enumerate ordered tuples of signatures that actually exist in D
            for sig_tuple in itertools.product(present_sigs, repeat=kp):
                # Quick capacity check
                need = {}
                for s in sig_tuple:
                    need[s] = need.get(s, 0) + 1
                if any(len(by_sig[s]) < need[s] for s in need):
                    continue
                # Valid permutations per voter consistent with sig_tuple
                per_j_perms = []
                for j in range(n):
                    buckets = {}
                    for t in range(kp):
                        sv = sig_tuple[t][j]
                        buckets.setdefault(sv, []).append(t)
                    ordered_keys = sorted(buckets.keys(), reverse=True)
                    lists_per_key = [list(itertools.permutations(buckets[kv])) for kv in ordered_keys]
                    jperms = []
                    for combo in itertools.product(*lists_per_key):
                        order = [t for seg in combo for t in seg]
                        rank = [0] * kp
                        for rpos, t in enumerate(order):
                            rank[t] = rpos
                        jperms.append(rank)
                    per_j_perms.append(jperms)
                for pi_tuple in itertools.product(*per_j_perms):
                    # Compute exact scores at i_lvl - 1 and i_lvl from (sig_tuple, pi_tuple)
                    def score_c_cand(x):
                        im1 = 0
                        ii = 0
                        for j in range(n):
                            px = pos_c[j].get(x, inf)
                            if px > i_lvl:
                                continue
                            if px < i_lvl - kp:
                                im1 += 1
                                ii += 1
                            else:
                                thr = i_lvl + 1 - px
                                shift = sum(1 for t in range(kp) if sig_tuple[t][j] >= thr)
                                np = px + shift
                                if np <= i_lvl - 1:
                                    im1 += 1
                                if np <= i_lvl:
                                    ii += 1
                        return im1, ii

                    c_im1, c_i = score_c_cand(c)
                    if 2 * c_im1 > n or 2 * c_i <= n:
                        continue
                    ok_scores = True
                    for b in p_set:
                        b_im1, b_i = score_c_cand(b)
                        if 2 * b_im1 > n or b_i >= c_i:
                            ok_scores = False
                            break
                    if not ok_scores:
                        continue
                    for t in range(kp):
                        t_im1 = 0
                        t_i = 0
                        for j in range(n):
                            sv = sig_tuple[t][j]
                            if sv == 0:
                                continue
                            if sv == kp + 2:
                                t_im1 += 1
                                t_i += 1
                            else:
                                rj = pi_tuple[j][t]
                                np = (i_lvl + 1 - sv) + rj
                                if np <= i_lvl - 1:
                                    t_im1 += 1
                                if np <= i_lvl:
                                    t_i += 1
                        if 2 * t_im1 > n or t_i >= c_i:
                            ok_scores = False
                            break
                    if not ok_scores:
                        continue
                    # Build H^(alpha) and check kp-multicolored clique
                    pos_in_vote = [{x: idx for idx, x in enumerate(v)} for v in votes]
                    parts_h = [[(t, d) for d in by_sig[sig_tuple[t]]] for t in range(kp)]
                    edges_h = []
                    for t1 in range(kp):
                        for t2 in range(t1 + 1, kp):
                            for d1 in by_sig[sig_tuple[t1]]:
                                for d2 in by_sig[sig_tuple[t2]]:
                                    if d1 == d2:
                                        continue
                                    good = True
                                    for j in range(n):
                                        s1 = sig_tuple[t1][j]
                                        s2 = sig_tuple[t2][j]
                                        if s1 == s2 and 1 <= s1 <= kp + 1:
                                            if pi_tuple[j][t1] < pi_tuple[j][t2]:
                                                if pos_in_vote[j][d1] >= pos_in_vote[j][d2]:
                                                    good = False
                                                    break
                                            else:
                                                if pos_in_vote[j][d2] >= pos_in_vote[j][d1]:
                                                    good = False
                                                    break
                                    if good:
                                        edges_h.append(((t1, d1), (t2, d2)))
                    if has_k_multicolored_clique(parts_h, edges_h):
                        return True
    return False


def ccdc_fpt(c_set, votes, c, k):
    n = len(votes)
    if n == 0:
        return len(c_set) - 1 <= k
    tot = {x: sum(1 for v in votes if x in v) for x in c_set}
    if 2 * tot[c] <= n:
        must = [x for x in c_set if x != c and tot[x] >= tot[c]]
        if len(must) <= k and all(2 * tot[x] <= n for x in c_set if x not in must):
            return True
    inf = 10 ** 9
    for i_lvl in range(1, len(c_set) + 1):
        cur_c = list(c_set)
        kk = k
        ok = True
        while True:
            cset = set(cur_c)
            filt = [[x for x in v if x in cset] for v in votes]
            pos = [{x: idx + 1 for idx, x in enumerate(v)} for v in filt]
            bset = {x for x in cur_c if x != c and any(i_lvl - kk <= p.get(x, inf) <= i_lvl + kk for p in pos)}
            mand = [
                x for x in cur_c
                if x != c and x not in bset and 2 * sum(1 for p in pos if p.get(x, inf) < i_lvl - kk) > n
            ]
            if not mand:
                break
            if len(mand) > kk:
                ok = False
                break
            kk -= len(mand)
            mset = set(mand)
            cur_c = [x for x in cur_c if x not in mset]
        if not ok:
            continue
        cset = set(cur_c)
        filt = [[x for x in v if x in cset] for v in votes]
        pos = [{x: idx + 1 for idx, x in enumerate(v)} for v in filt]
        b_list = sorted(x for x in cur_c if x != c and any(i_lvl - kk <= p.get(x, inf) <= i_lvl + kk for p in pos))
        bset = set(b_list)
        outside = [x for x in cur_c if x != c and x not in bset]
        sig_cnt = {}
        for x in outside:
            s = tuple(1 if p.get(x, inf) < i_lvl - kk else 0 for p in pos)
            sig_cnt[s] = sig_cnt.get(s, 0) + 1
        sigs = list(sig_cnt.keys())
        for sz in range(0, min(kk, len(b_list)) + 1):
            for db in itertools.combinations(b_list, sz):
                dbset = set(db)
                rem_k = kk - sz

                def check_vec(cur):
                    sh_out = [sum(cur[t] for t in range(len(sigs)) if sigs[t][j]) for j in range(n)]

                    def newpos(x, j):
                        px = pos[j].get(x, inf)
                        if px < i_lvl - kk:
                            return i_lvl - 1
                        if px > i_lvl + kk:
                            return i_lvl + 1
                        sh_b = sum(1 for d in db if pos[j].get(d, inf) < px)
                        return px - sh_b - sh_out[j]

                    c_im1 = sum(1 for j in range(n) if newpos(c, j) <= i_lvl - 1)
                    c_i = sum(1 for j in range(n) if newpos(c, j) <= i_lvl)
                    if 2 * c_im1 > n or 2 * c_i <= n:
                        return False
                    for x in b_list:
                        if x in dbset:
                            continue
                        if 2 * sum(1 for j in range(n) if newpos(x, j) <= i_lvl - 1) > n:
                            return False
                        if sum(1 for j in range(n) if newpos(x, j) <= i_lvl) >= c_i:
                            return False
                    return True

                def enum_vec(idx, left, cur):
                    if idx == len(sigs):
                        return check_vec(cur)
                    cap = min(left, sig_cnt[sigs[idx]])
                    for val in range(cap + 1):
                        if enum_vec(idx + 1, left - val, cur + [val]):
                            return True
                    return False

                if enum_vec(0, rem_k, []):
                    return True
    return False


def dcdc_fpt(c_set, votes, c, k):
    n = len(votes)
    if n == 0:
        return len(c_set) >= 2
    if len(c_set) <= 1:
        return False
    tot = {x: sum(1 for v in votes if x in v) for x in c_set}
    if 2 * tot[c] <= n:
        must = [x for x in c_set if 2 * tot[x] > n]
        if len(must) <= k and any(x != c and x not in must and tot[x] >= tot[c] for x in c_set):
            return True
    pos = [{x: idx + 1 for idx, x in enumerate(v)} for v in votes]
    for b in c_set:
        if b == c:
            continue
        sig_cnt = {}
        for x in c_set:
            if x == c or x == b:
                continue
            s = tuple(
                (
                    1 if c in pos[j] and x in pos[j] and pos[j][x] < pos[j][c] else 0,
                    1 if b in pos[j] and x in pos[j] and pos[j][x] < pos[j][b] else 0,
                )
                for j in range(n)
            )
            sig_cnt[s] = sig_cnt.get(s, 0) + 1
        sigs = list(sig_cnt.keys())
        for i_lvl in range(1, len(c_set) + 1):
            def enum_vec(idx, left, cur):
                if idx == len(sigs):
                    sh_c = [sum(cur[t] for t in range(len(sigs)) if sigs[t][j][0]) for j in range(n)]
                    sh_b = [sum(cur[t] for t in range(len(sigs)) if sigs[t][j][1]) for j in range(n)]
                    c_im1 = sum(1 for j in range(n) if c in pos[j] and pos[j][c] - sh_c[j] <= i_lvl - 1)
                    c_i = sum(1 for j in range(n) if c in pos[j] and pos[j][c] - sh_c[j] <= i_lvl)
                    b_i = sum(1 for j in range(n) if b in pos[j] and pos[j][b] - sh_b[j] <= i_lvl)
                    return 2 * c_im1 <= n and 2 * b_i > n and b_i >= c_i
                cap = min(left, sig_cnt[sigs[idx]])
                for val in range(cap + 1):
                    if enum_vec(idx + 1, left - val, cur + [val]):
                        return True
                return False

            if enum_vec(0, k, []):
                return True
    return False


def dcac_fpt(c_set, d_set, votes, c, k):
    n = len(votes)
    if n == 0:
        return len(c_set) >= 2 or (k >= 1 and len(d_set) >= 1)
    tot_c = {x: sum(1 for v in votes if x in v) for x in c_set}
    tot_d = {x: sum(1 for v in votes if x in v) for x in d_set}
    if all(2 * tot_c[x] <= n for x in c_set):
        if any(tot_c[x] >= tot_c[c] for x in c_set if x != c):
            return True
        if k >= 1 and any(tot_d[x] >= tot_c[c] and 2 * tot_d[x] <= n for x in d_set):
            return True

    def solve_b(c0, d0, b, k0):
        c0set = set(c0)
        d0set = set(d0)
        filt = [[x for x in v if x in c0set] for v in votes]
        pos = [{x: idx + 1 for idx, x in enumerate(v)} for v in filt]
        dpos = []
        for v in votes:
            seen_c = False
            seen_b = False
            dp = {}
            for x in v:
                if x == c:
                    seen_c = True
                elif x == b:
                    seen_b = True
                elif x in d0set:
                    dp[x] = (0 if seen_c or c not in pos[len(dpos)] else 1, 0 if seen_b or b not in pos[len(dpos)] else 1)
            dpos.append(dp)
        sig_cnt = {}
        for d in d0:
            s = tuple(dpos[j].get(d, (0, 0)) for j in range(n))
            sig_cnt[s] = sig_cnt.get(s, 0) + 1
        sigs = list(sig_cnt.keys())
        for i_lvl in range(1, len(c0) + k0 + 1):
            def enum_vec(idx, left, cur):
                if idx == len(sigs):
                    sh_c = [sum(cur[t] for t in range(len(sigs)) if sigs[t][j][0]) for j in range(n)]
                    sh_b = [sum(cur[t] for t in range(len(sigs)) if sigs[t][j][1]) for j in range(n)]
                    c_im1 = sum(1 for j in range(n) if c in pos[j] and pos[j][c] + sh_c[j] <= i_lvl - 1)
                    c_i = sum(1 for j in range(n) if c in pos[j] and pos[j][c] + sh_c[j] <= i_lvl)
                    b_i = sum(1 for j in range(n) if b in pos[j] and pos[j][b] + sh_b[j] <= i_lvl)
                    return 2 * c_im1 <= n and 2 * b_i > n and b_i >= c_i
                cap = min(left, sig_cnt[sigs[idx]])
                for val in range(cap + 1):
                    if enum_vec(idx + 1, left - val, cur + [val]):
                        return True
                return False

            if enum_vec(0, k0, []):
                return True
        return False

    for b in c_set:
        if b != c and solve_b(c_set, d_set, b, k):
            return True
    if k >= 1:
        for b in d_set:
            if solve_b(c_set + [b], [x for x in d_set if x != b], b, k - 1):
                return True
    return False


def ballot_types(c_set):
    out = []
    for t in range(len(c_set) + 1):
        for p in itertools.permutations(c_set, t):
            out.append(p)
    return out


def ccav_ilp_check(c_set, reg, unreg, c, k):
    m = len(c_set)
    types = ballot_types(c_set)
    n_cnt = {t: 0 for t in types}
    u_cnt = {t: 0 for t in types}
    for v in reg:
        n_cnt[tuple(v)] += 1
    for v in unreg:
        u_cnt[tuple(v)] += 1
    active = [t for t in types if u_cnt[t] > 0]
    a_ind = {}
    for t in types:
        for lvl in range(1, m + 1):
            top = set(t[:lvl])
            for x in c_set:
                a_ind[(t, x, lvl)] = 1 if x in top else 0
    caps = [range(u_cnt[t] + 1) for t in active]
    for vec in itertools.product(*caps):
        if sum(vec) > k:
            continue
        tot_n = len(reg) + sum(vec)
        if tot_n == 0:
            if m == 1:
                return True
            continue
        add_map = {active[idx]: vec[idx] for idx in range(len(active))}
        sc = {}
        for lvl in range(1, m + 1):
            for x in c_set:
                s = 0
                for t in types:
                    if a_ind[(t, x, lvl)]:
                        s += n_cnt[t] + add_map.get(t, 0)
                sc[(x, lvl)] = s
        # Levels 1..m
        for i_lvl in range(1, m + 1):
            if (
                all(2 * sc[(x, l)] <= tot_n for l in range(1, i_lvl) for x in c_set)
                and 2 * sc[(c, i_lvl)] >= tot_n + 1
                and all(sc[(x, i_lvl)] <= sc[(c, i_lvl)] - 1 for x in c_set if x != c)
            ):
                return True
        # Step 4
        if (
            all(2 * sc[(x, m)] <= tot_n for x in c_set)
            and all(sc[(x, m)] <= sc[(c, m)] - 1 for x in c_set if x != c)
        ):
            return True
    return False


def ccdv_ilp_check(c_set, reg, c, k):
    m = len(c_set)
    types = ballot_types(c_set)
    n_cnt = {t: 0 for t in types}
    for v in reg:
        n_cnt[tuple(v)] += 1
    active = [t for t in types if n_cnt[t] > 0]
    a_ind = {}
    for t in types:
        for lvl in range(1, m + 1):
            top = set(t[:lvl])
            for x in c_set:
                a_ind[(t, x, lvl)] = 1 if x in top else 0
    caps = [range(n_cnt[t] + 1) for t in active]
    for vec in itertools.product(*caps):
        if sum(vec) > k:
            continue
        tot_n = len(reg) - sum(vec)
        if tot_n == 0:
            if m == 1:
                return True
            continue
        del_map = {active[idx]: vec[idx] for idx in range(len(active))}
        sc = {}
        for lvl in range(1, m + 1):
            for x in c_set:
                s = 0
                for t in types:
                    if a_ind[(t, x, lvl)]:
                        s += n_cnt[t] - del_map.get(t, 0)
                sc[(x, lvl)] = s
        for i_lvl in range(1, m + 1):
            if (
                all(2 * sc[(x, l)] <= tot_n for l in range(1, i_lvl) for x in c_set)
                and 2 * sc[(c, i_lvl)] >= tot_n + 1
                and all(sc[(x, i_lvl)] <= sc[(c, i_lvl)] - 1 for x in c_set if x != c)
            ):
                return True
        if (
            all(2 * sc[(x, m)] <= tot_n for x in c_set)
            and all(sc[(x, m)] <= sc[(c, m)] - 1 for x in c_set if x != c)
        ):
            return True
    return False


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    # 1. Verify parameter formulas for k=2..50
    for k in range(2, 51):
        kp = 0
        for r in range(1, k + 1):
            kp += r
        assert 2 * kp == k * (k + 1)
        big_a = kp + 4 * (k - 1)
        n = 2 * big_a + 1
        assert n == k * k + 9 * k - 7
        assert big_a >= 7 > 5
        assert kp >= 3
    print("PARAM_FORMULAS_OK k=2..50")

    # 2. Verify T(m) <= 3 * m! for m=1..10
    fact = 1
    tm = 1  # T(0) = 1
    for m in range(1, 11):
        fact *= m
        tm = m * tm + 1
        # Check exact sum formula via direct recurrence: sum_{t=0}^m m!/(m-t)! = 1 + m*T(m-1)
        check = 0
        for t in range(m + 1):
            p = 1
            for j in range(m - t + 1, m + 1):
                p *= j
            check += p
        assert tm == check
        assert tm <= 3 * fact
    print("BALLOT_TYPE_BOUND_OK m=1..10")

    # 3. Exhaustive check of FV-CCAC W[1]-hardness reduction on 8 instances
    hard_cases = [
        ("k2_yes", 2, [[0, 1], [2, 3]], [(0, 2), (1, 3)], True),
        ("k2_no_empty_e", 2, [[0, 1], [2, 3]], [], False),
        ("k2_no_empty_part", 2, [[0, 1], []], [], False),
        ("k2_asym_yes", 2, [[0], [1, 2, 3]], [(0, 3)], True),
        ("k3_yes", 3, [[0, 1], [2, 3], [4, 5]], [(0, 2), (2, 4), (0, 4), (1, 2), (3, 4)], True),
        ("k3_no_missing1", 3, [[0, 1], [2, 3], [4, 5]], [(0, 2), (2, 4), (1, 4), (1, 3), (3, 5), (0, 5)], False),
        ("k3_no_empty_e13", 3, [[0, 1], [2, 3], [4, 5]], [(0, 2), (1, 3), (2, 4), (3, 5)], False),
        ("k3_asym_yes", 3, [[0, 1, 2], [3], [4, 5]], [(1, 3), (3, 5), (1, 5), (0, 4)], True),
    ]
    for name, k, parts, edges, expected in hard_cases:
        c_set, d_set, votes, c, kp, i_lvl, big_a = build_ccac_hardness(k, parts, edges)
        assert expected == has_k_multicolored_clique(parts, edges)
        got = False
        for sz in range(kp + 1):
            for sub in itertools.combinations(d_set, sz):
                if fv_winners(c_set + list(sub), votes) == {c}:
                    got = True
                    break
            if got:
                break
        assert got == expected, "CCAC hardness mismatch: " + name
    print("CCAC_HARDNESS_OK cases=" + str(len(hard_cases)))

    # 4. Differential check of FV-CCAC W[1]-membership reduction (40 seeded trials)
    rng = random.Random(10043659)
    for trial in range(40):
        m = rng.randint(1, 4)
        dsz = rng.randint(0, 4)
        n = rng.randint(0, 4)
        k = rng.randint(0, 3)
        c_set = list(range(m))
        d_set = list(range(m, m + dsz))
        allc = c_set + d_set
        votes = [rng.sample(allc, rng.randint(0, len(allc))) for _ in range(n)]
        c = 0
        bf = any(
            fv_winners(c_set + list(sub), votes) == {c}
            for sz in range(min(k, dsz) + 1)
            for sub in itertools.combinations(d_set, sz)
        )
        red = ccac_w1_member_check(c_set, d_set, votes, c, k)
        assert bf == red, "CCAC membership mismatch trial=" + str(trial)
    print("CCAC_W1_MEMBER_OK trials=40")

    # 5. Differential check of CCDC, DCDC, DCAC FPT(k, n) algorithms (100 seeded trials)
    for trial in range(100):
        m = rng.randint(1, 5)
        dsz = rng.randint(0, 3)
        n = rng.randint(0, 4)
        k = rng.randint(0, 3)
        c_set = list(range(m))
        d_set = list(range(m, m + dsz))
        allc = c_set + d_set
        votes = [rng.sample(allc, rng.randint(0, len(allc))) for _ in range(n)]
        c = 0
        cset = set(c_set)
        v_c = [[x for x in v if x in cset] for v in votes]
        bf_ccdc = any(
            fv_winners([x for x in c_set if x not in sub], v_c) == {c}
            for sz in range(min(k, m - 1) + 1)
            for sub in itertools.combinations(c_set[1:], sz)
        )
        assert bf_ccdc == ccdc_fpt(c_set, v_c, c, k), "CCDC mismatch trial=" + str(trial)
        bf_dcdc = any(
            fv_winners([x for x in c_set if x not in sub], v_c) != {c}
            for sz in range(min(k, m - 1) + 1)
            for sub in itertools.combinations(c_set[1:], sz)
        )
        assert bf_dcdc == dcdc_fpt(c_set, v_c, c, k), "DCDC mismatch trial=" + str(trial)
        bf_dcac = any(
            fv_winners(c_set + list(sub), votes) != {c}
            for sz in range(min(k, dsz) + 1)
            for sub in itertools.combinations(d_set, sz)
        )
        assert bf_dcac == dcac_fpt(c_set, d_set, votes, c, k), "DCAC mismatch trial=" + str(trial)
    print("CCDC_DCDC_DCAC_OK trials=100")

    # 6. Differential check of CCAV and CCDV ILP formulations (60 seeded trials)
    for trial in range(60):
        m = rng.randint(1, 3)
        n_reg = rng.randint(0, 5)
        n_unreg = rng.randint(0, 4)
        k = rng.randint(0, 3)
        c_set = list(range(m))
        reg = [rng.sample(c_set, rng.randint(0, m)) for _ in range(n_reg)]
        unreg = [rng.sample(c_set, rng.randint(0, m)) for _ in range(n_unreg)]
        c = 0
        bf_ccav = any(
            fv_winners(c_set, reg + [unreg[idx] for idx in sub]) == {c}
            for sz in range(min(k, n_unreg) + 1)
            for sub in itertools.combinations(range(n_unreg), sz)
        )
        assert bf_ccav == ccav_ilp_check(c_set, reg, unreg, c, k), "CCAV mismatch trial=" + str(trial)
        bf_ccdv = any(
            fv_winners(c_set, [reg[idx] for idx in range(n_reg) if idx not in sub]) == {c}
            for sz in range(min(k, n_reg) + 1)
            for sub in itertools.combinations(range(n_reg), sz)
        )
        assert bf_ccdv == ccdv_ilp_check(c_set, reg, c, k), "CCDV mismatch trial=" + str(trial)
    print("CCAV_CCDV_ILP_OK trials=60")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
