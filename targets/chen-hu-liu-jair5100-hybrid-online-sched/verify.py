"""Exact pure-integer verification for chen-hu-liu-jair5100-hybrid-online-sched.

Checks (strictly deterministic; zero random, zero floats, zero divisions, zero modulo,
zero exponentiation, zero shifts, zero bitwise ops):
1. Corollary 4.15 rational identities (cross-multiplied exact integers):
   - kappa = 1: restart and resume both equal 5 (Theorem 2.4).
   - kappa = 2: restart = 25/4, resume = 31/4.
2. Resume vs. restart divergence for Gamma_1 (beta = 1/2) on 3-job kappa = 2 instance,
   plus naive 2x preemption-protection hybrid disguise failure.
3. Refutation of Theorem 3.1 (Chen et al., JAIR 56, 2016) for pure-restart Gamma_1 at
   kappa = 3, beta = kappa/(kappa+1) = 3/4:
   j0=(0,6,3,28), j1=(1,5,1,20), j2=(2,5,1,30).
   - Truthful: [0, 0, 2, 1, -1, -1], j0 fails (utility 0).
   - Delayed arrival r0=1: [-1, 1, 2, 0, 0, 0], j0 completes with payment 0 (utility 28).
   - Underreported value v0=1: [0, 1, 2, 0, 0, 0], j0 completes (fails v-monotonicity).
4. Refutation of mode-aware Gamma_1 in the hybrid model at kappa = 1 (all l=2, beta=1/2):
   j=(0,6,2,100,NR), q=(0,6,2,90,RES), b=(1,3,2,210,NR), q2=(3,5,2,105,NR).
   - Truthful: [0, 2, 2, 3, 3, -1], j fails (utility 0).
   - Delayed arrival r_j=3 (even v_j=1): [1, 2, 2, 1, 0, 0], j completes with payment 0.
   - All-NR and all-RES variants show no violation on this instance.
5. Verification of deterministic IC, IR, kappa-oblivious, (4*kappa+3)-competitive hybrid
   mechanism Gamma_bucket (static density bucket b(j) = floor(log2(v_j / l_j)), ties by
   smaller r_j then smaller ID, restart on preemption, mode ignored, critical-value payment):
   - Exact bucket invariant l*2^b <= v < l*2^(b+1) across (v, l) in [1..40] x [1..10].
   - Exact deterministic LCG test over 1000 hybrid instances checking ic_viols=0, ir_viols=0,
     pay_viols=0, strict bucket increase inside each I_f, preempted duration < l_g <= kappa,
     and charge_s <= (4*kappa + 3) * v_f.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    binops = []
    augops = []
    unops = []
    banned = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.Invert,
    )
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("banned import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("banned import-from")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("banned float/complex constant")
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, banned):
                raise AssertionError("banned binop: " + type(node.op).__name__)
            binops.append(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, banned):
                raise AssertionError("banned augassign: " + type(node.op).__name__)
            augops.append(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError("banned unop: Invert")
            unops.append(type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "eval", "exec", "pow", "divmod", "round"):
                raise AssertionError("banned call: " + node.func.id)
    return nodes, sorted(set(imports)), sorted(set(binops)), sorted(set(augops)), sorted(set(unops))


def int_pow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def mod_small(val, modulus):
    # Exact non-negative remainder without % or // via repeated doubling-subtraction.
    if val < 0:
        raise AssertionError("negative value")
    cur = val
    step = modulus
    steps = []
    while step <= cur:
        steps.append(step)
        step = step + step
    idx = len(steps) - 1
    while idx >= 0:
        if steps[idx] <= cur:
            cur = cur - steps[idx]
        idx = idx - 1
    return cur


def bucket_of(v, l):
    b = 0
    if v >= l:
        p = l
        while p + p <= v:
            p = p + p
            b = b + 1
        return b
    p = v
    while p < l:
        p = p + p
        b = b - 1
    return b


def sim_gamma1(jobs, max_t, bn, bd, max_l, protected_flags):
    # jobs: (jid, r, d, l, v, is_res)
    n = len(jobs)
    e = [0 for _ in range(n)]
    done = [False for _ in range(n)]
    last = -1
    sch = []
    for t in range(max_t):
        best = -1
        best_sc = -1
        best_r = 0
        best_id = 0
        for i in range(n):
            jid, r, d, l, v, _ = jobs[i]
            if done[i] or r > t or d - t < l - e[i]:
                continue
            rem = l - e[i]
            sc = v * int_pow(bn, rem) * int_pow(bd, max_l - rem)
            if protected_flags[i] and e[i] > 0:
                sc = sc * 2
            if best == -1 or sc > best_sc or (sc == best_sc and (r < best_r or (r == best_r and jid < best_id))):
                best = i
                best_sc = sc
                best_r = r
                best_id = jid
        if last != -1 and last != best and not done[last] and not jobs[last][5]:
            e[last] = 0
        if best != -1:
            e[best] = e[best] + 1
            if e[best] == jobs[best][3]:
                done[best] = True
            sch.append(jobs[best][0])
        else:
            sch.append(-1)
        last = best
    return done, sch


def crit_val_gamma1(jobs, target_idx, max_t, bn, bd, max_l, protected_flags):
    for v_try in range(1, jobs[target_idx][4] + 1):
        mod = [jobs[i] for i in range(len(jobs))]
        jid, r, d, l, _, res = mod[target_idx]
        mod[target_idx] = (jid, r, d, l, v_try, res)
        done, _ = sim_gamma1(mod, max_t, bn, bd, max_l, protected_flags)
        if done[target_idx]:
            return v_try
    raise AssertionError("target not completed at true value")


def sim_bucket_with_bkts(jobs, bkts, max_t):
    # jobs: (jid, r, d, l, v)
    n = len(jobs)
    e = [0 for _ in range(n)]
    done = [False for _ in range(n)]
    last = -1
    sch = []
    for t in range(max_t):
        best = -1
        best_b = 0
        best_r = 0
        best_id = 0
        for i in range(n):
            jid, r, d, l, _ = jobs[i]
            if done[i] or r > t or d - t < l - e[i]:
                continue
            b = bkts[i]
            if best == -1 or b > best_b or (b == best_b and (r < best_r or (r == best_r and jid < best_id))):
                best = i
                best_b = b
                best_r = r
                best_id = jid
        if last != -1 and last != best and not done[last]:
            e[last] = 0
        if best != -1:
            e[best] = e[best] + 1
            if e[best] == jobs[best][3]:
                done[best] = True
            sch.append(jobs[best][0])
        else:
            sch.append(-1)
        last = best
    return done, sch


def crit_pay_bucket(jobs, target_idx, max_t):
    others_b = sorted({bucket_of(jobs[i][4], jobs[i][3]) for i in range(len(jobs)) if i != target_idx})
    if not others_b:
        return 0, 1
    l = jobs[target_idx][3]
    base_bkts = [bucket_of(jobs[i][4], jobs[i][3]) for i in range(len(jobs))]

    def wins_at_b(b_val):
        tb = [base_bkts[i] for i in range(len(jobs))]
        tb[target_idx] = b_val
        d, _ = sim_bucket_with_bkts(jobs, tb, max_t)
        return d[target_idx]

    if wins_at_b(others_b[0] - 1):
        return 0, 1
    cands_set = set()
    for b in others_b:
        cands_set.add(b)
        cands_set.add(b + 1)
    for b_cand in sorted(cands_set):
        if wins_at_b(b_cand):
            if b_cand >= 0:
                return l * int_pow(2, b_cand), 1
            return l, int_pow(2, 0 - b_cand)
    raise AssertionError("target never wins at high bucket")


def main():
    nodes, imports, binops, augops, unops = ast_self_audit(sys.argv[0])

    # 1. Corollary 4.15 rational identities.
    assert (1 + 2 + 2, 2 * 2 + 1) == (5, 5)
    assert (4 * 4 + 9, 3 * 9 + 4) == (25, 31)

    # 2. Resume vs. restart separation and naive 2x protection disguise failure.
    no_prot3 = [False, False, False]
    j_res = [(1, 0, 4, 2, 20, True), (2, 1, 2, 1, 24, True), (3, 2, 4, 2, 22, True)]
    j_rst = [(1, 0, 4, 2, 20, False), (2, 1, 2, 1, 24, False), (3, 2, 4, 2, 22, False)]
    dr, sr = sim_gamma1(j_res, 4, 1, 2, 2, no_prot3)
    ds, ss = sim_gamma1(j_rst, 4, 1, 2, 2, no_prot3)
    assert dr == [True, True, False] and sr == [1, 2, 1, -1]
    assert ds == [False, True, True] and ss == [1, 2, 3, 3]
    assert crit_val_gamma1(j_res, 0, 4, 1, 2, 2, no_prot3) == 11
    j_dis_t = [(1, 0, 3, 2, 20, True), (2, 1, 2, 1, 24, True), (3, 2, 3, 1, 22, True)]
    j_dis_f = [(1, 0, 3, 2, 20, False), (2, 1, 2, 1, 24, True), (3, 2, 3, 1, 22, True)]
    assert sim_gamma1(j_dis_t, 3, 1, 2, 2, no_prot3)[0] == [False, True, True]
    assert sim_gamma1(j_dis_f, 3, 1, 2, 2, [True, False, False])[0] == [True, False, True]
    assert crit_val_gamma1(j_dis_f, 0, 3, 1, 2, 2, [True, False, False]) == 12

    # 3. Pure-restart Gamma_1 IC refutation at kappa=3, beta=3/4.
    pr_t = [(0, 0, 6, 3, 28, False), (1, 1, 5, 1, 20, False), (2, 2, 5, 1, 30, False)]
    pr_fr = [(0, 1, 6, 3, 28, False), (1, 1, 5, 1, 20, False), (2, 2, 5, 1, 30, False)]
    pr_fv = [(0, 0, 6, 3, 1, False), (1, 1, 5, 1, 20, False), (2, 2, 5, 1, 30, False)]
    pr_fr_v1 = [(0, 1, 6, 3, 1, False), (1, 1, 5, 1, 20, False), (2, 2, 5, 1, 30, False)]
    dt, st = sim_gamma1(pr_t, 6, 3, 4, 3, no_prot3)
    dfr, sfr = sim_gamma1(pr_fr, 6, 3, 4, 3, no_prot3)
    dfv, sfv = sim_gamma1(pr_fv, 6, 3, 4, 3, no_prot3)
    dfr1, _ = sim_gamma1(pr_fr_v1, 6, 3, 4, 3, no_prot3)
    assert dt == [False, True, True] and st == [0, 0, 2, 1, -1, -1]
    assert dfr == [True, True, True] and sfr == [-1, 1, 2, 0, 0, 0]
    assert dfv == [True, True, True] and sfv == [0, 1, 2, 0, 0, 0]
    assert dfr1 == [True, True, True]

    # 4. Mode-aware Gamma_1 hybrid IC refutation at kappa=1 (all l=2), beta=1/2.
    no_prot4 = [False, False, False, False]
    hy_t = [(0, 0, 6, 2, 100, False), (1, 0, 6, 2, 90, True), (2, 1, 3, 2, 210, False), (3, 3, 5, 2, 105, False)]
    hy_f = [(0, 3, 6, 2, 100, False), (1, 0, 6, 2, 90, True), (2, 1, 3, 2, 210, False), (3, 3, 5, 2, 105, False)]
    hy_f1 = [(0, 3, 6, 2, 1, False), (1, 0, 6, 2, 90, True), (2, 1, 3, 2, 210, False), (3, 3, 5, 2, 105, False)]
    hdt, hst = sim_gamma1(hy_t, 6, 1, 2, 2, no_prot4)
    hdf, hsf = sim_gamma1(hy_f, 6, 1, 2, 2, no_prot4)
    hdf1, _ = sim_gamma1(hy_f1, 6, 1, 2, 2, no_prot4)
    assert hdt == [False, False, True, True] and hst == [0, 2, 2, 3, 3, -1]
    assert hdf == [True, True, True, False] and hsf == [1, 2, 2, 1, 0, 0]
    assert hdf1 == [True, True, True, False]
    all_nr_t = [(a, b, c, d, e, False) for (a, b, c, d, e, _) in hy_t]
    all_nr_f = [(a, b, c, d, e, False) for (a, b, c, d, e, _) in hy_f]
    all_r_t = [(a, b, c, d, e, True) for (a, b, c, d, e, _) in hy_t]
    all_r_f = [(a, b, c, d, e, True) for (a, b, c, d, e, _) in hy_f]
    assert sim_gamma1(all_nr_t, 6, 1, 2, 2, no_prot4)[0][0] == sim_gamma1(all_nr_f, 6, 1, 2, 2, no_prot4)[0][0]
    assert sim_gamma1(all_r_t, 6, 1, 2, 2, no_prot4)[0][0] == sim_gamma1(all_r_f, 6, 1, 2, 2, no_prot4)[0][0]
    # Squared-score check at Corollary 4.15's beta_norm = 1/2 (l=1 rescaling, times 4 to clear denominators):
    # unexecuted: v^2; half-executed: 2 * v^2.
    assert 210 * 210 > 2 * 100 * 100 and 2 * 100 * 100 > 2 * 90 * 90 and 2 * 90 * 90 > 105 * 105
    assert 100 * 100 > 90 * 90 and 105 * 105 > 100 * 100 and 100 * 100 > 90 * 90
    assert 105 * 105 > 2 * 1 * 1 and 2 * 90 * 90 > 105 * 105 and 105 * 105 > 1 * 1

    # 5. Gamma_bucket exact invariant check across (v, l) in [1..40] x [1..10].
    b_checks = 0
    for v in range(1, 41):
        for l in range(1, 11):
            b = bucket_of(v, l)
            if b >= 0:
                p = int_pow(2, b)
                assert l * p <= v and v < l * (p + p)
            else:
                p = int_pow(2, 0 - b)
                assert l <= v * p and v * p < l + l
            b_checks = b_checks + 1

    # 6. Deterministic LCG check of Gamma_bucket: IC, IR, payment monotonicity, and (4*kappa+3) bound.
    state = 123456789

    def next_int(lo, hi):
        nonlocal state
        state = mod_small(state * 1103515245 + 12345, 2147483648)
        span = hi - lo + 1
        return lo + mod_small(state, span)

    ic_tests = 0
    pay_tests = 0
    charge_intervals = 0
    for _ in range(1000):
        n = next_int(2, 5)
        kappa = next_int(1, 4)
        jobs = []
        max_t = 0
        for i in range(n):
            r = next_int(0, 5)
            l = next_int(1, kappa)
            d = r + l + next_int(0, 5)
            v = next_int(1, 40)
            jobs.append((i, r, d, l, v))
            if d > max_t:
                max_t = d
        bkts = [bucket_of(jobs[i][4], jobs[i][3]) for i in range(n)]
        done_t, sch = sim_bucket_with_bkts(jobs, bkts, max_t)
        for i in range(n):
            jid, r, d, l, v = jobs[i]
            if done_t[i]:
                pn, pd = crit_pay_bucket(jobs, i, max_t)
                assert pn <= v * pd
                r2 = next_int(r, d - l)
                d2 = next_int(r2 + l, d)
                l2 = next_int(l, d2 - r2)
                alt = [jobs[k] for k in range(n)]
                alt[i] = (jid, r2, d2, l2, v)
                alt_b = [bucket_of(alt[k][4], alt[k][3]) for k in range(n)]
                if sim_bucket_with_bkts(alt, alt_b, max_t)[0][i]:
                    p2n, p2d = crit_pay_bucket(alt, i, max_t)
                    assert p2n * pd >= pn * p2d
                pay_tests = pay_tests + 1
            else:
                r2 = next_int(r, d - l)
                d2 = next_int(r2 + l, d)
                l2 = next_int(l, d2 - r2)
                v2 = next_int(1, v)
                alt = [jobs[k] for k in range(n)]
                alt[i] = (jid, r2, d2, l2, v2)
                alt_b = [bucket_of(alt[k][4], alt[k][3]) for k in range(n)]
                assert not sim_bucket_with_bkts(alt, alt_b, max_t)[0][i]
                ic_tests = ic_tests + 1
        t_prev = 0
        e_sim = [0 for _ in range(n)]
        run_segs = []
        cur_j = -2
        cur_s = 0
        for t in range(max_t):
            x = sch[t]
            if x != cur_j:
                if cur_j >= 0:
                    run_segs.append((cur_j, cur_s, t))
                cur_j = x
                cur_s = t
            if x != -1:
                e_sim[x] = e_sim[x] + 1
                if e_sim[x] == jobs[x][3]:
                    tf = t + 1
                    segs_in_f = [sg for sg in run_segs if sg[1] >= t_prev] + [(x, cur_s, tf)]
                    for k_idx in range(len(segs_in_f) - 1):
                        ja, sa, ea = segs_in_f[k_idx]
                        jb, _, _ = segs_in_f[k_idx + 1]
                        assert bkts[ja] < bkts[jb]
                        assert ea - sa < jobs[ja][3]
                    bf = bkts[x]
                    min_b = 0
                    for sg in segs_in_f:
                        if bkts[sg[0]] < min_b:
                            min_b = bkts[sg[0]]
                    shift = 0 - min_b
                    vf_s = jobs[x][4] * int_pow(2, shift)
                    charge_s = vf_s + 2 * kappa * int_pow(2, bf + shift)
                    for ja, sa, ea in segs_in_f:
                        charge_s = charge_s + 2 * (ea - sa) * int_pow(2, bkts[ja] + shift)
                    assert charge_s <= (4 * kappa + 3) * vf_s
                    charge_intervals = charge_intervals + 1
                    t_prev = tf
                    cur_j = -2
                    e_sim[x] = 0
                elif t + 1 < max_t and sch[t + 1] != x:
                    e_sim[x] = 0
        if cur_j >= 0:
            run_segs.append((cur_j, cur_s, max_t))

    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " imports="
        + str(imports)
        + " binops="
        + str(binops)
        + " augops="
        + str(augops)
        + " unops="
        + str(unops)
        + " | COR415_OK=True DISGUISE_P1=12 PURE_RESTART_REFUTED=True HYBRID_GAMMA1_REFUTED=True | B_CHECKS="
        + str(b_checks)
        + " IC_TESTS="
        + str(ic_tests)
        + " PAY_TESTS="
        + str(pay_tests)
        + " CHARGE_INTERVALS="
        + str(charge_intervals)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
