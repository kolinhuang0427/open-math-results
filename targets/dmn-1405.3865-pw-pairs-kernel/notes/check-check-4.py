"""Independent pure-integer zero-float verifier for targets/dmn-1405.3865-pw-pairs-kernel.

Written directly from PROOF.md and arXiv:1405.3865v2 BEFORE reading finder's
verify.py. Pure int, AST-verified zero float and zero ast.Div.
"""

import ast
import itertools
import random


def random_poset(m, target_incomp, rng):
    """Build a valid strict partial order (as transitive adj bitmask: gt[a] bit b means a > b)."""
    perm = list(range(m))
    rng.shuffle(perm)
    # Start from linear order perm[0] > perm[1] > ... > perm[m-1], then delete random cover edges
    # Easier: build poset by picking random blocks of incomparable pairs along the linear order!
    gt = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            gt[perm[i]] |= 1 << perm[j]
    # Remove a few adjacent/local edges while preserving transitivity (delete cover edges from Hasse diagram)
    for _ in range(target_incomp):
        # Find pairs (a, b) with a > b and NO c with a > c > b (cover edges)
        covers = []
        for a in range(m):
            for b in range(m):
                if (gt[a] >> b) & 1:
                    if not any(((gt[a] >> c) & 1) and ((gt[c] >> b) & 1) for c in range(m)):
                        covers.append((a, b))
        if not covers:
            break
        a, b = rng.choice(covers)
        gt[a] ^= 1 << b
    # Compute incomparable unordered pairs
    incomp = []
    for a in range(m):
        for b in range(a + 1, m):
            if not ((gt[a] >> b) & 1) and not ((gt[b] >> a) & 1):
                incomp.append((a, b))
    return gt, incomp


def linear_extensions(verts, gt):
    """Enumerate all linear extensions of gt restricted to verts."""
    if not verts:
        return [()]
    vset = set(verts)
    out = []
    def bt(rem, acc):
        if not rem:
            out.append(tuple(acc))
            return
        for v in rem:
            # v can go next iff no w in rem has w > v
            if not any((gt[w] >> v) & 1 for w in rem if w != v):
                bt([w for w in rem if w != v], acc + [v])
    bt(list(verts), [])
    return out


def eval_rule_profile(rule, m, prof, p, unique_win, alpha_vec=None, cop_ab=None):
    n = len(prof)
    if rule == "scoring":
        sc = [0] * m
        for pi in prof:
            for r, c in enumerate(pi):
                sc[c] += alpha_vec[r]
        return all(sc[p] > sc[c] if unique_win else sc[p] >= sc[c] for c in range(m) if c != p)
    elif rule == "copeland":
        a_num, b_den = cop_ab
        sc = [0] * m
        for u in range(m):
            for w in range(u + 1, m):
                duw = 0
                for pi in prof:
                    if pi.index(u) < pi.index(w):
                        duw += 1
                    else:
                        duw -= 1
                if duw > 0:
                    sc[u] += b_den
                elif duw < 0:
                    sc[w] += b_den
                else:
                    sc[u] += a_num
                    sc[w] += a_num
        return all(sc[p] > sc[c] if unique_win else sc[p] >= sc[c] for c in range(m) if c != p)
    elif rule == "maximin":
        sc = [n + 1] * m
        for u in range(m):
            for w in range(m):
                if u == w:
                    continue
                cnt = sum(1 for pi in prof if pi.index(u) < pi.index(w))
                if cnt < sc[u]:
                    sc[u] = cnt
        return all(sc[p] > sc[c] if unique_win else sc[p] >= sc[c] for c in range(m) if c != p)
    elif rule in ("bucklin_pure", "bucklin_tie"):
        beta = [m + 1] * m
        bscore = [0] * m
        for c in range(m):
            cnt = 0
            for ell in range(1, m + 1):
                cnt += sum(1 for pi in prof if pi[ell - 1] == c)
                if 2 * cnt > n:
                    beta[c] = ell
                    bscore[c] = cnt
                    break
        for c in range(m):
            if c == p:
                continue
            if beta[c] < beta[p]:
                return False
            if beta[c] == beta[p]:
                if rule == "bucklin_pure":
                    if unique_win:
                        return False
                else:
                    if bscore[c] > bscore[p]:
                        return False
                    if unique_win and bscore[c] == bscore[p]:
                        return False
        return True
    raise ValueError(rule)


def raw_possible_winner(rule, m, votes_gt, p, unique_win, alpha_vec=None, cop_ab=None):
    all_exts = [linear_extensions(list(range(m)), gt) for gt in votes_gt]
    for prof in itertools.product(*all_exts):
        if eval_rule_profile(rule, m, prof, p, unique_win, alpha_vec, cop_ab):
            return True
    return False


def compress_and_eval(rule, m, votes_gt, votes_incomp, p, unique_win, alpha_vec=None, cop_ab=None):
    """Exact implementation of PROOF.md §2–§3 with zero access to C\\U or V_comp during eval."""
    n = len(votes_gt)
    inc_idx = [j for j in range(n) if votes_incomp[j]]
    comp_idx = [j for j in range(n) if not votes_incomp[j]]
    q = len(inc_idx)
    U_list = []
    pos_j = []
    P_j = []
    sub_gt = []
    for j in inc_idx:
        gt = votes_gt[j]
        uj = sorted({a for a, b in votes_incomp[j]} | {b for a, b in votes_incomp[j]})
        uj_set = set(uj)
        pj_map = {}
        for c in range(m):
            if c not in uj_set:
                pj_map[c] = 1 + sum(1 for d in range(m) if (gt[d] >> c) & 1)
        taken = set(pj_map.values())
        rem_pos = [r for r in range(1, m + 1) if r not in taken]
        assert len(rem_pos) == len(uj)
        U_list.append(uj)
        pos_j.append(pj_map)
        P_j.append(rem_pos)
        sub_gt.append({a: (gt[a] & sum(1 << b for b in uj)) for a in uj})

    s_tot = sum(len(votes_incomp[j]) for j in inc_idx)
    U = sorted({p} | {u for uj in U_list for u in uj})
    U_set = set(U)
    CU = [c for c in range(m) if c not in U_set]
    assert len(U) <= 2 * s_tot + 1
    assert sum(len(uj) for uj in U_list) <= 2 * s_tot

    # Precompute full global pos map for complete votes
    comp_pos = []
    for j in comp_idx:
        gt = votes_gt[j]
        comp_pos.append({c: 1 + sum(1 for d in range(m) if (gt[d] >> c) & 1) for c in range(m)})

    # Build rule summary (strictly forgetting CU and V_comp!)
    taus_all = [linear_extensions(U_list[t], sub_gt[t]) for t in range(q)]

    if rule == "scoring":
        s_fix = {}
        for c in range(m):
            val = sum(alpha_vec[comp_pos[t][c] - 1] for t in range(len(comp_idx)))
            for idx_t in range(q):
                if c not in U_list[idx_t]:
                    val += alpha_vec[pos_j[idx_t][c] - 1]
            s_fix[c] = val
        def_u = {u: s_fix[u] - s_fix[p] for u in U}
        m_fix = max(s_fix[c] - s_fix[p] for c in CU) if CU else None
        pos_wt = [[alpha_vec[r - 1] for r in P_j[t]] for t in range(q)]
        # Evaluator uses ONLY def_u, m_fix, pos_wt, taus_all, U, U_list, p
        for taus in itertools.product(*taus_all):
            fin = dict(def_u)
            for t in range(q):
                for rk, u in enumerate(taus[t]):
                    fin[u] += pos_wt[t][rk]
            ok = all(fin[p] > fin[u] if unique_win else fin[p] >= fin[u] for u in U if u != p)
            if ok and m_fix is not None:
                ok = (fin[p] > m_fix) if unique_win else (fin[p] >= m_fix)
            if ok:
                return True
        return False

    elif rule == "copeland":
        a_num, b_den = cop_ab
        def fixed_margin(x, y):
            dm = 0
            for j in range(n):
                if (votes_gt[j][x] >> y) & 1:
                    dm += 1
                elif (votes_gt[j][y] >> x) & 1:
                    dm -= 1
            return dm
        d_fix = {(u, w): fixed_margin(u, w) for u in U for w in U if u != w}
        c_fix = {}
        for x in range(m):
            sc = 0
            for y in CU:
                if x == y:
                    continue
                dm = fixed_margin(x, y)
                sc += b_den if dm > 0 else (a_num if dm == 0 else 0)
            c_fix[x] = sc
        m_fix = None
        if CU:
            # Exact Copeland score of each c in CU (invariant!)
            cu_scores = []
            for c in CU:
                sc = c_fix[c]
                for u in U:
                    dm = fixed_margin(c, u)
                    sc += b_den if dm > 0 else (a_num if dm == 0 else 0)
                cu_scores.append(sc)
            m_fix = max(cu_scores)
        c_fix_u = {u: c_fix[u] for u in U}
        incomp_pairs = [set(votes_incomp[inc_idx[t]]) for t in range(q)]
        # Eval using only d_fix, c_fix_u, m_fix, U, incomp_pairs, taus_all, p
        for taus in itertools.product(*taus_all):
            fin = dict(c_fix_u)
            for idx_u, u in enumerate(U):
                for w in U[idx_u + 1 :]:
                    dm = d_fix[(u, w)]
                    for t in range(q):
                        if (u, w) in incomp_pairs[t] or (w, u) in incomp_pairs[t]:
                            dm += 1 if taus[t].index(u) < taus[t].index(w) else -1
                    if dm > 0:
                        fin[u] += b_den
                    elif dm < 0:
                        fin[w] += b_den
                    else:
                        fin[u] += a_num
                        fin[w] += a_num
            ok = all(fin[p] > fin[u] if unique_win else fin[p] >= fin[u] for u in U if u != p)
            if ok and m_fix is not None:
                ok = (fin[p] > m_fix) if unique_win else (fin[p] >= m_fix)
            if ok:
                return True
        return False

    elif rule == "maximin":
        def fixed_N(x, y):
            return sum(1 for j in range(n) if (votes_gt[j][x] >> y) & 1)
        n_fix = {(u, w): fixed_N(u, w) for u in U for w in U if u != w}
        m_fix_u = {u: (min(fixed_N(u, c) for c in CU) if CU else n + 1) for u in U}
        m_fix = None
        if CU:
            m_fix = max(min(fixed_N(c, d) for d in range(m) if d != c) for c in CU)
        incomp_pairs = [set(votes_incomp[inc_idx[t]]) for t in range(q)]
        for taus in itertools.product(*taus_all):
            fin = {}
            for u in U:
                val = m_fix_u[u]
                for w in U:
                    if u == w:
                        continue
                    nw = n_fix[(u, w)]
                    for t in range(q):
                        if (u, w) in incomp_pairs[t] or (w, u) in incomp_pairs[t]:
                            if taus[t].index(u) < taus[t].index(w):
                                nw += 1
                    if nw < val:
                        val = nw
                fin[u] = val
            ok = all(fin[p] > fin[u] if unique_win else fin[p] >= fin[u] for u in U if u != p)
            if ok and m_fix is not None:
                ok = (fin[p] > m_fix) if unique_win else (fin[p] >= m_fix)
            if ok:
                return True
        return False

    elif rule in ("bucklin_pure", "bucklin_tie"):
        def bfix(x, ell):
            cnt = sum(1 for t in range(len(comp_idx)) if comp_pos[t][x] <= ell)
            for t in range(q):
                if x not in U_list[t] and pos_j[t][x] <= ell:
                    cnt += 1
            return cnt
        # Compute exact invariant Bucklin stats for CU
        lstar_fix = m + 1
        m_fix_tie = 0
        if CU:
            cu_stats = []
            for c in CU:
                bc = m + 1
                sc = 0
                for ell in range(1, m + 1):
                    val = bfix(c, ell)
                    if 2 * val > n:
                        bc, sc = ell, val
                        break
                cu_stats.append((bc, sc))
            lstar_fix = min(bc for bc, _ in cu_stats)
            m_fix_tie = max(sc for bc, sc in cu_stats if bc == lstar_fix)
        rcrit_set = {r for pj in P_j for r in pj}
        for u in U:
            for h in range(q + 1):
                for ell in range(1, m + 1):
                    if 2 * (bfix(u, ell) + h) > n:
                        rcrit_set.add(ell)
                        break
        if lstar_fix <= m:
            rcrit_set.add(lstar_fix)
        rcrit = sorted(rcrit_set)
        R = len(rcrit)
        assert R <= 2 * s_tot + (2 * s_tot + 1) * (s_tot + 1) + 1
        r_idx = {ell: k for k, ell in enumerate(rcrit)}
        b_table = {u: [bfix(u, ell) for ell in rcrit] for u in U}
        iota = [[r_idx[r] for r in P_j[t]] for t in range(q)]
        lfix_idx = r_idx[lstar_fix] if lstar_fix <= m else R
        # Evaluate using strictly compressed table!
        for taus in itertools.product(*taus_all):
            beta = {}
            bsc = {}
            for u in U:
                bu = R
                su = 0
                for k in range(R):
                    hv = 0
                    for t in range(q):
                        if u in U_list[t]:
                            rk = taus[t].index(u)
                            if iota[t][rk] <= k:
                                hv += 1
                    val = b_table[u][k] + hv
                    if 2 * val > n:
                        bu, su = k, val
                        break
                beta[u] = bu
                bsc[u] = su
            ok = True
            for u in U:
                if u == p:
                    continue
                if beta[u] < beta[p]:
                    ok = False
                    break
                if beta[u] == beta[p]:
                    if rule == "bucklin_pure":
                        if unique_win:
                            ok = False
                            break
                    else:
                        if bsc[u] > bsc[p] or (unique_win and bsc[u] == bsc[p]):
                            ok = False
                            break
            if ok and CU:
                if lfix_idx < beta[p]:
                    ok = False
                elif lfix_idx == beta[p]:
                    if rule == "bucklin_pure":
                        if unique_win:
                            ok = False
                    else:
                        if m_fix_tie > bsc[p] or (unique_win and m_fix_tie == bsc[p]):
                            ok = False
            if ok:
                return True
        return False

    raise ValueError(rule)


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    rng = random.Random(14053865)
    rules = [
        ("scoring", "borda", None, None),
        ("scoring", "2app", None, None),
        ("scoring", "2veto", None, None),
        ("copeland", "cop13", None, (1, 3)),
        ("copeland", "cop0", None, (0, 1)),
        ("copeland", "cop1", None, (1, 1)),
        ("maximin", "maximin", None, None),
        ("bucklin_pure", "bucklin_pure", None, None),
        ("bucklin_tie", "bucklin_tie", None, None),
    ]
    for rtype, rname, _, cab in rules:
        yes = no = 0
        for tr in range(40):
            m = rng.randint(5, 7)
            n = rng.randint(3, 6)
            p = rng.randrange(m)
            unique_win = (tr % 2 == 1)
            if rname == "borda":
                avec = [m - 1 - r for r in range(m)]
            elif rname == "2app":
                avec = [1, 1] + [0] * (m - 2)
            elif rname == "2veto":
                avec = [1] * (m - 2) + [0, 0]
            else:
                avec = None
            votes_gt = []
            votes_inc = []
            s_left = 4
            for _ in range(n):
                del_k = rng.randint(0, min(2, s_left))
                gt, inc = random_poset(m, del_k, rng)
                if len(inc) > s_left:
                    # keep complete
                    gt, inc = random_poset(m, 0, rng)
                s_left -= len(inc)
                votes_gt.append(gt)
                votes_inc.append(inc)
            if sum(len(x) for x in votes_inc) == 0:
                gt, inc = random_poset(m, 1, rng)
                votes_gt[0], votes_inc[0] = gt, inc
            want = raw_possible_winner(rtype, m, votes_gt, p, unique_win, avec, cab)
            got = compress_and_eval(rtype, m, votes_gt, votes_inc, p, unique_win, avec, cab)
            assert got == want, f"Mismatch {rname} tr={tr}: got={got}, want={want}"
            if got:
                yes += 1
            else:
                no += 1
        print(f"OK {rname:12s}: 40/40 exact match (YES={yes}, NO={no}, co+unique)")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
