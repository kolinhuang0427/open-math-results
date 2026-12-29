"""Exact zero-float verifier for PROOF.md (arXiv:1302.3309v2).

Checks:
1. Structural properties of the 3-SAT -> Dec-Soc-Stable reduction:
   - |M| == |W| == N == 3*n + 3*m + 2
   - Mutual acceptability symmetry, non-empty acceptable lists, strict total orders
   - Master preference list agreement for ALL men (both acceptable and unacceptable suffixes)
   - Social graph G is simple, bipartite, connected, |E(G)| == |V(G)| - 1 (a tree),
     diameter <= 4 (== 4 when n >= 1 and m >= 1), and every edge of G is mutually acceptable
2. Forward and backward soundness on SAT and UNSAT 3-SAT formulas (including repeated
   variables/literals inside a clause and n=1, m=0/1/2), with EXHAUSTIVE enumeration over
   ALL individually rational perfect matchings (and ALL partial+perfect IR matchings for
   small instances).
3. Complete-list remark check: man-proposing Gale-Shapley produces a stable (hence socially
   stable) matching of size min(|M|, |W|) on random complete-list instances.
"""

from collections import deque
import itertools
import random


def reduce_3sat(n, clauses):
    """Build the exact Soc-Stable instance from PROOF.md."""
    m = len(clauses)
    men = []
    for i in range(1, n + 1):
        men.extend([f"m_x{i}", f"m_nx{i}", f"d_{i}"])
    for j in range(1, m + 1):
        men.extend([f"m_{j}a", f"m_{j}b", f"q_{j}"])
    men.extend(["z_M", "z_Mp"])

    women_w1_top = [f"w_x{i}" for i in range(1, n + 1)]
    women_w2 = [f"w_{j}_{t}" for j in range(1, m + 1) for t in (1, 2, 3)]
    women_w1_bot = [w for i in range(1, n + 1) for w in (f"wF_x{i}", f"wF_nx{i}")]
    women = ["z_Wp"] + women_w1_top + women_w2 + women_w1_bot + ["z_W"]
    master_list = list(women)
    master_rank = {w: idx for idx, w in enumerate(master_list)}

    def lit_name(lit):
        var, pos = lit
        return f"x{var}" if pos else f"nx{var}"

    # Acceptable sets for men
    acc_m = {}
    for i in range(1, n + 1):
        for pos in (True, False):
            lname = lit_name((i, pos))
            occ = [
                f"w_{j}_{t}"
                for j, cl in enumerate(clauses, start=1)
                for t, lit in enumerate(cl, start=1)
                if lit == (i, pos)
            ]
            acc_m[f"m_{lname}"] = [f"w_x{i}"] + occ + [f"wF_{lname}", "z_W"]
        acc_m[f"d_{i}"] = [f"wF_x{i}", f"wF_nx{i}", "z_W"]
    for j in range(1, m + 1):
        for tag in ("a", "b"):
            acc_m[f"m_{j}{tag}"] = [f"w_{j}_1", f"w_{j}_2", f"w_{j}_3", "z_W"]
        acc_m[f"q_{j}"] = [f"w_{j}_1", f"w_{j}_2", f"w_{j}_3", "z_W"]
    w1_all = women_w1_top + women_w1_bot
    acc_m["z_M"] = ["z_Wp"] + w1_all + ["z_W"]
    acc_m["z_Mp"] = ["z_W"]

    # Sort each man's acceptable and unacceptable women according to master_list
    pref_m = {}
    for man in men:
        aset = set(acc_m[man])
        acc_sorted = sorted(aset, key=lambda w: master_rank[w])
        unacc_sorted = sorted((w for w in women if w not in aset), key=lambda w: master_rank[w])
        pref_m[man] = acc_sorted + [man] + unacc_sorted

    # Acceptable lists for women
    acc_w = {}
    for i in range(1, n + 1):
        acc_w[f"w_x{i}"] = [f"m_x{i}", f"m_nx{i}", "z_M"]
        acc_w[f"wF_x{i}"] = [f"m_x{i}", f"d_{i}", "z_M"]
        acc_w[f"wF_nx{i}"] = [f"m_nx{i}", f"d_{i}", "z_M"]
    for j, cl in enumerate(clauses, start=1):
        for t, lit in enumerate(cl, start=1):
            lname = lit_name(lit)
            acc_w[f"w_{j}_{t}"] = [f"m_{j}a", f"m_{j}b", f"m_{lname}", f"q_{j}"]
    acc_w["z_Wp"] = ["z_M"]
    middle_men = [man for man in men if man not in ("z_M", "z_Mp")]
    acc_w["z_W"] = ["z_Mp"] + middle_men + ["z_M"]

    pref_w = {}
    for woman in women:
        alist = acc_w[woman]
        aset = set(alist)
        unacc = [man for man in men if man not in aset]
        pref_w[woman] = list(alist) + [woman] + unacc

    # Social graph edges (pairs (man, woman))
    edges_e1 = [
        (f"m_{lit_name(lit)}", f"w_{j}_{t}")
        for j, cl in enumerate(clauses, start=1)
        for t, lit in enumerate(cl, start=1)
    ]
    edges_e2 = [(man, "z_W") for man in men]
    edges_e3 = [("z_M", w) for w in w1_all]
    edges_e4 = [("z_M", "z_Wp")]
    edges = edges_e1 + edges_e2 + edges_e3 + edges_e4

    return {
        "n": n,
        "m": m,
        "N": 3 * n + 3 * m + 2,
        "clauses": clauses,
        "men": men,
        "women": women,
        "master_list": master_list,
        "pref_m": pref_m,
        "pref_w": pref_w,
        "acc_m": {man: set(v) for man, v in acc_m.items()},
        "acc_w": {w: set(v) for w, v in acc_w.items()},
        "edges": edges,
        "edge_parts": (edges_e1, edges_e2, edges_e3, edges_e4),
    }


def rank_map(pref_list):
    return {x: idx for idx, x in enumerate(pref_list)}


def check_instance_structure(inst):
    n, m, N = inst["n"], inst["m"], inst["N"]
    men, women = inst["men"], inst["women"]
    men_set, women_set = set(men), set(women)
    assert len(men) == len(men_set) == N
    assert len(women) == len(women_set) == N
    assert men_set.isdisjoint(women_set)

    # Strict total orders, non-empty acceptable sets, master list agreement
    master_rank = rank_map(inst["master_list"])
    for man in men:
        p = inst["pref_m"][man]
        assert len(p) == len(women) + 1
        assert set(p) == women_set | {man}
        self_idx = p.index(man)
        acc = p[:self_idx]
        unacc = p[self_idx + 1 :]
        assert len(acc) >= 1
        assert set(acc) == inst["acc_m"][man]
        # Master list order on acceptable prefix AND unacceptable suffix
        assert [master_rank[w] for w in acc] == sorted(master_rank[w] for w in acc)
        assert [master_rank[w] for w in unacc] == sorted(master_rank[w] for w in unacc)

    for w in women:
        p = inst["pref_w"][w]
        assert len(p) == len(men) + 1
        assert set(p) == men_set | {w}
        self_idx = p.index(w)
        acc = p[:self_idx]
        assert len(acc) >= 1
        assert set(acc) == inst["acc_w"][w]

    # Mutual acceptability symmetry
    for man in men:
        for w in women:
            assert (w in inst["acc_m"][man]) == (man in inst["acc_w"][w])

    # Social graph checks: disjoint parts, simple, bipartite, tree, diameter, mutually acceptable
    e1, e2, e3, e4 = inst["edge_parts"]
    assert len(e1) == 3 * m
    assert len(e2) == N
    assert len(e3) == 3 * n
    assert len(e4) == 1
    parts = [set(e1), set(e2), set(e3), set(e4)]
    for i in range(4):
        for j in range(i + 1, 4):
            assert parts[i].isdisjoint(parts[j])
    edges = inst["edges"]
    assert len(edges) == len(set(edges)) == 2 * N - 1
    adj = {v: [] for v in men + women}
    for man, w in edges:
        assert man in men_set and w in women_set
        assert w in inst["acc_m"][man] and man in inst["acc_w"][w]
        adj[man].append(w)
        adj[w].append(man)

    # BFS connectivity and diameter
    def bfs_ecc(src):
        dist = {src: 0}
        q = deque([src])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        return dist

    d0 = bfs_ecc("z_W")
    assert len(d0) == 2 * N
    assert max(d0.values()) <= 2
    diam = max(max(bfs_ecc(v).values()) for v in men + women)
    assert diam <= 4
    if n >= 1 and m >= 1:
        assert diam == 4


def is_socially_stable(inst, matching_dict):
    """Check validity, individual rationality, and zero social blocking pairs."""
    men_set = set(inst["men"])
    women_set = set(inst["women"])
    for a, b in matching_dict.items():
        assert matching_dict.get(b) == a
        if a != b:
            assert (a in men_set and b in women_set) or (a in women_set and b in men_set)

    rm = {man: rank_map(inst["pref_m"][man]) for man in inst["men"]}
    rw = {w: rank_map(inst["pref_w"][w]) for w in inst["women"]}

    # Individual rationality
    for man in inst["men"]:
        partner = matching_dict.get(man, man)
        if partner != man and rm[man][partner] > rm[man][man]:
            return False, ("IR", man, partner)
    for w in inst["women"]:
        partner = matching_dict.get(w, w)
        if partner != w and rw[w][partner] > rw[w][w]:
            return False, ("IR", w, partner)

    # Social blocking pairs
    for man, w in inst["edges"]:
        pm = matching_dict.get(man, man)
        pw = matching_dict.get(w, w)
        if rm[man][w] < rm[man][pm] and rw[w][man] < rw[w][pw]:
            return False, ("BLOCK", man, w)

    return True, None


def eval_formula(clauses, assign):
    for cl in clauses:
        if not any(assign[var - 1] == pos for var, pos in cl):
            return False
    return True


def forward_matching(inst, assign):
    n, clauses = inst["n"], inst["clauses"]
    mu = {}

    def pair(man, w):
        assert man not in mu and w not in mu
        mu[man] = w
        mu[w] = man

    pair("z_M", "z_Wp")
    pair("z_Mp", "z_W")
    for i in range(1, n + 1):
        if assign[i - 1]:
            pair(f"m_x{i}", f"w_x{i}")
            pair(f"d_{i}", f"wF_x{i}")
            pair(f"m_nx{i}", f"wF_nx{i}")
        else:
            pair(f"m_nx{i}", f"w_x{i}")
            pair(f"d_{i}", f"wF_nx{i}")
            pair(f"m_x{i}", f"wF_x{i}")
    for j, cl in enumerate(clauses, start=1):
        t_star = next(t for t, (var, pos) in enumerate(cl, start=1) if assign[var - 1] == pos)
        others = [t for t in (1, 2, 3) if t != t_star]
        pair(f"q_{j}", f"w_{j}_{t_star}")
        pair(f"m_{j}a", f"w_{j}_{others[0]}")
        pair(f"m_{j}b", f"w_{j}_{others[1]}")
    return mu


def extract_assignment(inst, mu):
    return [mu[f"m_x{i}"] == f"w_x{i}" for i in range(1, inst["n"] + 1)]


def enumerate_perfect_ir_matchings(inst):
    """Exhaustively enumerate ALL individually rational perfect matchings via MRV backtracking."""
    men = inst["men"]
    opts = {man: sorted(inst["acc_m"][man]) for man in men}
    used_w = set()
    mu = {}
    results = []

    def backtrack(remaining):
        if not remaining:
            results.append(dict(mu))
            return
        best = None
        best_cands = None
        for man in remaining:
            cands = [w for w in opts[man] if w not in used_w]
            if not cands:
                return
            if best is None or len(cands) < len(best_cands):
                best = man
                best_cands = cands
        next_rem = [man for man in remaining if man != best]
        for w in best_cands:
            used_w.add(w)
            mu[best] = w
            mu[w] = best
            backtrack(next_rem)
            del mu[best]
            del mu[w]
            used_w.remove(w)

    backtrack(list(men))
    return results


def max_partial_ir_matching_check(inst):
    """Exhaustively verify all partial+perfect IR matchings on very small instances."""
    men = inst["men"]
    opts = {man: sorted(inst["acc_m"][man]) for man in men}
    used_w = set()
    mu = {}
    best_ss = 0
    count_total = 0

    def backtrack(idx, size):
        nonlocal best_ss, count_total
        if idx == len(men):
            count_total += 1
            if size >= best_ss:
                ok, _ = is_socially_stable(inst, mu)
                if ok and size > best_ss:
                    best_ss = size
            return
        man = men[idx]
        backtrack(idx + 1, size)
        for w in opts[man]:
            if w not in used_w:
                used_w.add(w)
                mu[man] = w
                mu[w] = man
                backtrack(idx + 1, size + 1)
                del mu[man]
                del mu[w]
                used_w.remove(w)

    backtrack(0, 0)
    return best_ss, count_total


def gale_shapley(men, women, pref_m, pref_w):
    rw = {w: rank_map(pref_w[w]) for w in women}
    nxt = {man: 0 for man in men}
    partner_w = {}
    partner_m = {}
    free = deque(men)
    while free:
        man = free.popleft()
        while nxt[man] < len(pref_m[man]):
            w = pref_m[man][nxt[man]]
            nxt[man] += 1
            if w == man:
                break
            if rw[w][man] > rw[w][w]:
                continue
            cur = partner_w.get(w)
            if cur is None:
                partner_w[w] = man
                partner_m[man] = w
                break
            elif rw[w][man] < rw[w][cur]:
                partner_w[w] = man
                partner_m[man] = w
                del partner_m[cur]
                free.append(cur)
                break
    mu = {}
    for man, w in partner_m.items():
        mu[man] = w
        mu[w] = man
    return mu


def suite_1_structure_and_sat_unsat():
    formulas = [
        ("empty_0_0", 0, [], True),
        ("var1_cl0", 1, [], True),
        ("var1_sat_dup", 1, [[(1, True), (1, True), (1, True)]], True),
        ("var1_taut_both", 1, [[(1, True), (1, False), (1, True)]], True),
        ("var1_unsat", 1, [[(1, True), (1, True), (1, True)], [(1, False), (1, False), (1, False)]], True),
        ("var2_unsat_4", 2, [
            [(1, True), (2, True), (1, True)],
            [(1, True), (2, False), (2, False)],
            [(1, False), (2, True), (2, True)],
            [(1, False), (2, False), (1, False)],
        ], True),
        ("var2_sat_3", 2, [
            [(1, True), (2, True), (1, True)],
            [(1, True), (2, False), (2, False)],
            [(1, False), (2, True), (1, False)],
        ], True),
        ("var3_sat", 3, [
            [(1, True), (2, False), (3, True)],
            [(1, False), (2, False), (3, False)],
            [(1, True), (2, True), (3, False)],
            [(1, False), (2, True), (3, True)],
            [(1, True), (2, True), (3, True)],
            [(1, False), (2, False), (3, True)],
            [(1, True), (2, False), (3, False)],
        ], False),
        ("var3_unsat_8", 3, [
            [(1, b1), (2, b2), (3, b3)]
            for b1 in (True, False)
            for b2 in (True, False)
            for b3 in (True, False)
        ], False),
        ("var4_sat_random", 4, [
            [(1, True), (2, True), (3, False)],
            [(2, False), (3, False), (4, True)],
            [(1, False), (3, True), (4, False)],
            [(1, True), (2, False), (4, False)],
            [(1, False), (2, True), (3, True)],
            [(2, True), (3, False), (4, False)],
            [(1, True), (3, True), (4, True)],
        ], False),
    ]

    for name, n, clauses, do_exhaustive in formulas:
        inst = reduce_3sat(n, clauses)
        check_instance_structure(inst)

        sat_assigns = [
            list(a) for a in itertools.product((False, True), repeat=n)
            if eval_formula(clauses, a)
        ]
        for a in sat_assigns:
            mu = forward_matching(inst, a)
            assert len(mu) == 2 * inst["N"]
            ok, reason = is_socially_stable(inst, mu)
            assert ok, (name, a, reason)
            ext = extract_assignment(inst, mu)
            assert ext == a

        if do_exhaustive:
            all_perf = enumerate_perfect_ir_matchings(inst)
            ss_perf = [mu for mu in all_perf if is_socially_stable(inst, mu)[0]]
            if sat_assigns:
                assert len(ss_perf) >= 1, (name, "expected perfect SS matching")
                for mu in ss_perf:
                    ext = extract_assignment(inst, mu)
                    assert eval_formula(clauses, ext), (name, ext, mu)
            else:
                assert len(ss_perf) == 0, (name, "unexpected perfect SS matching", ss_perf[0])
            print(f"  [PASS] {name}: N={inst['N']} sat={len(sat_assigns)} ir_perf={len(all_perf)} ss_perf={len(ss_perf)}")
        else:
            var_choices = list(itertools.product((False, True), repeat=n))
            m_cl = len(clauses)
            if m_cl <= 8:
                ss_count = 0
                for a in var_choices:
                    if eval_formula(clauses, list(a)):
                        mu = forward_matching(inst, list(a))
                        ok, _ = is_socially_stable(inst, mu)
                        assert ok
                        ss_count += 1
                    else:
                        bad_j = next(
                            j for j, cl in enumerate(clauses, start=1)
                            if not any(a[var - 1] == pos for var, pos in cl)
                        )
                        for t_star in (1, 2, 3):
                            mu = {}
                            mu["z_M"], mu["z_Wp"] = "z_Wp", "z_M"
                            mu["z_Mp"], mu["z_W"] = "z_W", "z_Mp"
                            for i in range(1, n + 1):
                                if a[i - 1]:
                                    mu[f"m_x{i}"], mu[f"w_x{i}"] = f"w_x{i}", f"m_x{i}"
                                    mu[f"d_{i}"], mu[f"wF_x{i}"] = f"wF_x{i}", f"d_{i}"
                                    mu[f"m_nx{i}"], mu[f"wF_nx{i}"] = f"wF_nx{i}", f"m_nx{i}"
                                else:
                                    mu[f"m_nx{i}"], mu[f"w_x{i}"] = f"w_x{i}", f"m_nx{i}"
                                    mu[f"d_{i}"], mu[f"wF_nx{i}"] = f"wF_nx{i}", f"d_{i}"
                                    mu[f"m_x{i}"], mu[f"wF_x{i}"] = f"wF_x{i}", f"m_x{i}"
                            for j, cl in enumerate(clauses, start=1):
                                ts = t_star if j == bad_j else 1
                                others = [t for t in (1, 2, 3) if t != ts]
                                mu[f"q_{j}"], mu[f"w_{j}_{ts}"] = f"w_{j}_{ts}", f"q_{j}"
                                mu[f"m_{j}a"], mu[f"w_{j}_{others[0]}"] = f"w_{j}_{others[0]}", f"m_{j}a"
                                mu[f"m_{j}b"], mu[f"w_{j}_{others[1]}"] = f"w_{j}_{others[1]}", f"m_{j}b"
                            ok, reason = is_socially_stable(inst, mu)
                            assert not ok and reason[0] == "BLOCK", (name, a, bad_j, t_star, reason)
                assert (ss_count > 0) == (len(sat_assigns) > 0)
            print(f"  [PASS] {name}: N={inst['N']} sat={len(sat_assigns)} (all forward/block checks ok)")

    inst_small = reduce_3sat(1, [])
    best_ss, total_ir = max_partial_ir_matching_check(inst_small)
    assert best_ss == inst_small["N"] == 5
    print(f"  [PASS] partial_exhaustive_1_0: total_ir_matchings={total_ir} max_ss_pairs={best_ss}")


def suite_2_random_3sat_and_exhaustive_check():
    rng = random.Random(13023309)
    for trial in range(25):
        n = rng.randint(1, 5)
        m = rng.randint(1, 10)
        clauses = [
            [(rng.randint(1, n), rng.randrange(2) == 1) for _ in range(3)]
            for _ in range(m)
        ]
        inst = reduce_3sat(n, clauses)
        check_instance_structure(inst)
        sat = [list(a) for a in itertools.product((False, True), repeat=n) if eval_formula(clauses, a)]
        if sat:
            mu = forward_matching(inst, sat[0])
            assert len(mu) == 2 * inst["N"]
            ok, reason = is_socially_stable(inst, mu)
            assert ok, (trial, reason)
            assert extract_assignment(inst, mu) == sat[0]
        elif n == 1 and m <= 3:
            perf = enumerate_perfect_ir_matchings(inst)
            assert all(not is_socially_stable(inst, mu)[0] for mu in perf)

    checked = 0
    for trial in range(30):
        n, m = 2, 2
        clauses = [
            [(rng.randint(1, n), rng.randrange(2) == 1) for _ in range(3)]
            for _ in range(m)
        ]
        inst = reduce_3sat(n, clauses)
        check_instance_structure(inst)
        perf = enumerate_perfect_ir_matchings(inst)
        for mu in perf:
            assert mu["z_M"] == "z_Wp" and mu["z_Mp"] == "z_W"
            m1 = {"m_x1", "m_nx1", "d_1", "m_x2", "m_nx2", "d_2"}
            w1 = {"w_x1", "wF_x1", "wF_nx1", "w_x2", "wF_x2", "wF_nx2"}
            assert all(mu[u] in w1 for u in m1)
            ok, _ = is_socially_stable(inst, mu)
            if ok:
                assert eval_formula(clauses, extract_assignment(inst, mu))
        has_ss = any(is_socially_stable(inst, mu)[0] for mu in perf)
        has_sat = any(eval_formula(clauses, a) for a in itertools.product((False, True), repeat=n))
        assert has_ss == has_sat
        checked += len(perf)
    print(f"  [PASS] random_3sat: 25 structured + 30 exhaustive (2-var,2-cl, {checked} IR perf matchings)")


def suite_3_complete_lists_remark():
    rng = random.Random(20130223)
    for trial in range(20):
        nm = rng.randint(1, 8)
        nw = rng.randint(1, 8)
        men = [f"m{i}" for i in range(nm)]
        women = [f"w{j}" for j in range(nw)]
        pref_m = {}
        pref_w = {}
        for man in men:
            ws = list(women)
            rng.shuffle(ws)
            pref_m[man] = ws + [man]
        for w in women:
            ms = list(men)
            rng.shuffle(ms)
            pref_w[w] = ms + [w]
        mu = gale_shapley(men, women, pref_m, pref_w)
        matched_pairs = len(mu) // 2
        assert matched_pairs == min(nm, nw)
        rm = {man: rank_map(pref_m[man]) for man in men}
        rw = {w: rank_map(pref_w[w]) for w in women}
        for man in men:
            pm = mu.get(man, man)
            for w in women:
                pw = mu.get(w, w)
                assert not (rm[man][w] < rm[man][pm] and rw[w][man] < rw[w][pw])
    print("  [PASS] complete_lists_remark: 20 random complete instances achieve min(|M|,|W|) with 0 blocking pairs")


def main():
    print("Suite 1: Structure, SAT/UNSAT exhaustive, partial-matching exhaustive")
    suite_1_structure_and_sat_unsat()
    print("Suite 2: Random 3-SAT & exhaustive 2-var block-separation checks")
    suite_2_random_3sat_and_exhaustive_check()
    print("Suite 3: Complete-lists remark (Gale-Shapley attains min(|M|,|W|))")
    suite_3_complete_lists_remark()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
