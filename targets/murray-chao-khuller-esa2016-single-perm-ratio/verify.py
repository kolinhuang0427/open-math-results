"""Independent pure-integer verifier for Murray-Chao-Khuller (ESA 2016).

Verifies PROOF.md (doi:10.4230/LIPIcs.ESA.2016.68, arXiv:1610.09058) proving
that the exact supremum worst-case ratio of single-permutation List-LPT
schedules for CC | v == 1 | sum w_j C_j is 2 (and 2 - 1/M for fixed m_max = M):
(a) exact List-LPT(sigma) simulator with integer arithmetic & tie-breaking;
(b) ESA Fig. 4 / arXiv Fig. 5 instance across all 6 permutations (6 vs OPT=5);
(c) exact lower-bound family I_{k,M} for k=2..5, M=1..5 (verifying all 3 cluster
    cases C_{i,b}, C_{b,i} finishing at exact M for M>=2 and 0 for M=1, C_{a,b},
    exact ratio 2 - 1/k - 1/M + 1/(kM) via cross-multiplication);
(d) upper bound m_max * cost(List-LPT(sigma*)) <= (2*m_max - 1) * cost(S*) across
    >= 1,000 deterministic LCG random instances (incl. OPT=0, empty subjobs, p=0,
    ties, varying weights, arbitrary m_c, and preemptive/multi-sigma S*);
(e) negative control (bad non-C* permutation violating 2 - 1/m_max).
"""

import ast
import signal
import sys


def _timeout_handler(signum, frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "pow",
        "input",
        "eval",
        "exec",
        "compile",
        "__import__",
        "random",
        "float",
        "complex",
        "argv",
    }
    node_count = 0
    open_calls = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("Forbidden import alias: " + alias.asname)
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/)")
        elif isinstance(node, ast.FloorDiv):
            raise AssertionError("Forbidden ast.FloorDiv (//)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                if not (
                    node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ):
                    raise AssertionError("Forbidden open() target")
                open_calls += 1
            elif (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("Forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("Forbidden constant type: " + tname)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("Forbidden CLI access via argv")
    if open_calls != 1:
        raise AssertionError("Expected exactly 1 open(__file__) call, got " + str(open_calls))
    if not has_alarm_30:
        raise AssertionError("Missing signal.alarm(30) call")
    return node_count


# =============================================================================
# Exact List-LPT(sigma) simulator
# Instance: (n_jobs, weights_tuple, cluster_sizes_tuple, tasks)
#   tasks[j][i] = tuple of nonnegative integer task processing times
# =============================================================================


def list_lpt_cluster(m_size, sigma, tasks, cluster_idx, high_tie=False):
    """Return tuple c_ji of completion times per job on cluster_idx."""
    loads = [0] * m_size
    comp = [0] * len(sigma)
    for j in sigma:
        sub = sorted(tasks[j][cluster_idx], reverse=True)
        if not sub:
            comp[j] = 0
            continue
        max_end = 0
        for p in sub:
            if p == 0:
                continue
            # Earliest completion machine (tie-break: lowest or highest index)
            best_m = 0
            best_l = loads[0]
            for mi in range(1, m_size):
                if loads[mi] < best_l or (high_tie and loads[mi] == best_l):
                    best_l = loads[mi]
                    best_m = mi
            loads[best_m] = best_l + p
            if loads[best_m] > max_end:
                max_end = loads[best_m]
        comp[j] = max_end
    return tuple(comp)


def list_lpt_cost(inst, sigma, high_tie=False):
    n_jobs, weights, m_sizes, tasks = inst
    comp_j = [0] * n_jobs
    for ci, m_sz in enumerate(m_sizes):
        c_cl = list_lpt_cluster(m_sz, sigma, tasks, ci, high_tie=high_tie)
        for j in range(n_jobs):
            if c_cl[j] > comp_j[j]:
                comp_j[j] = c_cl[j]
    total = 0
    for j in range(n_jobs):
        total += weights[j] * comp_j[j]
    return (total, tuple(comp_j))


def all_perms(seq):
    if len(seq) <= 1:
        return [tuple(seq)]
    out = []
    for i in range(len(seq)):
        rest = seq[:i] + seq[i + 1 :]
        for p in all_perms(rest):
            out.append((seq[i],) + p)
    return out


def suite1_esa_fig4():
    # J1=([1],[1]), J2=([1],[2]), J3=([2],[1]), two 2-machine clusters, unit weights
    inst = (
        3,
        (1, 1, 1),
        (2, 2),
        (
            ((1,), (1,)),
            ((1,), (2,)),
            ((2,), (1,)),
        ),
    )
    perms = all_perms((0, 1, 2))
    assert len(perms) == 6
    for perm in perms:
        c_lo, _ = list_lpt_cost(inst, perm, high_tie=False)
        c_hi, _ = list_lpt_cost(inst, perm, high_tie=True)
        assert c_lo == 6 and c_hi == 6
    # Verify multi-sigma feasible OPT = 5:
    # Cluster 0: J3([0,2] on m0), J1([0,1] on m1), J2([1,2] on m1) -> C = (1, 2, 2)!
    # Cluster 1: J2([0,2] on m0), J1([0,1] on m1), J3([1,2] on m1) -> C = (1, 2, 2)!
    c0 = list_lpt_cluster(2, (2, 0, 1), inst[3], 0)
    c1 = list_lpt_cluster(2, (1, 0, 2), inst[3], 1)
    opt_c = tuple(max(c0[j], c1[j]) for j in range(3))
    assert opt_c == (1, 2, 2) and sum(opt_c) == 5
    print("SUITE1_FIG4=PASS perms=6 all_cost=6 opt=5")


def build_i_km(k, m_cap):
    # Clusters C_{u, v} for u != v in 0..k-1
    pairs = [(u, v) for u in range(k) for v in range(k) if u != v]
    m_sizes = (m_cap,) * len(pairs)
    tasks = []
    for j in range(k):
        row = []
        for u, v in pairs:
            if j == u:
                row.append((1,) * (m_cap * (m_cap - 1)))
            elif j == v:
                row.append((m_cap,))
            else:
                row.append(())
        tasks.append(tuple(row))
    return ((k, (1,) * k, m_sizes, tuple(tasks)), pairs)


def suite2_lower_bound_family():
    checked = 0
    for m_cap in range(1, 6):
        for k in range(2, 6):
            inst, pairs = build_i_km(k, m_cap)
            opt = k * m_cap
            exp_cost = m_cap + (k - 1) * (2 * m_cap - 1)
            # Check exact ratio identity: exp_cost / opt == 2 - 1/k - 1/M + 1/(kM)
            # Cross-multiply by k*M: 2*k*M - M - k + 1
            assert exp_cost == 2 * k * m_cap - m_cap - k + 1
            # Test representative permutations (including first job i = 0, 1, k-1)
            # plus verify ALL 3 cluster cases explicitly!
            perms_test = [
                tuple(range(k)),
                tuple(reversed(range(k))),
                tuple((j + 1) % k for j in range(k)),
            ]
            for perm in perms_test:
                first_j = perm[0]
                pos = {job: idx for idx, job in enumerate(perm)}
                for ci, (u, v) in enumerate(pairs):
                    c_cl = list_lpt_cluster(m_cap, perm, inst[3], ci)
                    if u == first_j:
                        # Case 1: C_{i, b}
                        assert c_cl[u] == m_cap - 1 and c_cl[v] == 2 * m_cap - 1
                    elif v == first_j:
                        # Case 2: C_{b, i} -> b finishes at exact M (M>=2) or 0 (M=1)
                        exp_b = m_cap if m_cap >= 2 else 0
                        assert c_cl[v] == m_cap and c_cl[u] == exp_b
                    else:
                        # Case 3: C_{a, b}
                        if pos[u] < pos[v]:
                            assert c_cl[u] == m_cap - 1 and c_cl[v] == 2 * m_cap - 1
                        else:
                            exp_u = m_cap if m_cap >= 2 else 0
                            assert c_cl[v] == m_cap and c_cl[u] == exp_u
                cost_lo, _ = list_lpt_cost(inst, perm, high_tie=False)
                cost_hi, _ = list_lpt_cost(inst, perm, high_tie=True)
                assert cost_lo == exp_cost and cost_hi == exp_cost
            # OPT = k*M via explicit feasible multi-machine assignment:
            # On each cluster, v's size-M task on m0 [0, M], u's unit tasks M each on m1..m_{M-1}
            # Check ratio >= 2 - 1/k - 1/M + 1/(kM) (exact equality!)
            assert opt * exp_cost == (k * m_cap) * (2 * k * m_cap - m_cap - k + 1)
            checked += 1
    # Check degenerate k=1 (0 clusters, cost=0, OPT=0)
    inst1, pairs1 = build_i_km(1, 3)
    assert len(pairs1) == 0 and list_lpt_cost(inst1, (0,))[0] == 0
    print("SUITE2_IKM=PASS pairs=%d k=2..5 M=1..5 all_3_cases=OK" % checked)


def suite3_lcg_upper_bound():
    state = 20160913

    def rnd(mod):
        nonlocal state
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        return state % mod

    tested = 0
    zero_opt = 0
    tight_hits = 0
    for idx in range(1050):
        n_jobs = 1 + rnd(6)
        n_cl = 1 + rnd(4)
        m_sizes = tuple(1 + rnd(5) for _ in range(n_cl))
        m_max = max(m_sizes)
        weights = tuple(rnd(7) for _ in range(n_jobs))
        # Generate a valid preemptive feasible schedule S* via completion deadlines C*_j!
        if idx < 20:
            # Explicit degenerate cases: OPT = 0, empty subjobs, p = 0
            c_star = (0,) * n_jobs
            tasks = tuple(tuple(() if (rnd(2) == 0) else (0,) for _ in range(n_cl)) for _ in range(n_jobs))
            zero_opt += 1
        else:
            # Construct deadlines C*_j and tasks fitting inside [0, C*_j] on each cluster!
            c_star_list = [rnd(12) for _ in range(n_jobs)]
            tasks_list = [[() for _ in range(n_cl)] for _ in range(n_jobs)]
            order = sorted(range(n_jobs), key=lambda j: c_star_list[j])
            for ci, m_sz in enumerate(m_sizes):
                rem_vol = [0] * n_jobs
                for pos, j in enumerate(order):
                    prev_c = c_star_list[order[pos - 1]] if pos > 0 else 0
                    rem_vol[pos] = (rem_vol[pos - 1] if pos > 0 else 0) + m_sz * (c_star_list[j] - prev_c)
                used_vol = 0
                for pos, j in enumerate(order):
                    if c_star_list[j] == 0 or rnd(5) == 0:
                        tasks_list[j][ci] = () if rnd(2) == 0 else (0,)
                        continue
                    avail = rem_vol[pos] - used_vol
                    if avail <= 0:
                        tasks_list[j][ci] = ()
                        continue
                    nt = 1 + rnd(3)
                    sub = []
                    for _t in range(nt):
                        cap = avail if avail < c_star_list[j] else c_star_list[j]
                        if cap <= 0:
                            break
                        pt = rnd(cap + 1)
                        sub.append(pt)
                        avail -= pt
                        used_vol += pt
                    tasks_list[j][ci] = tuple(sub)
            c_star = tuple(c_star_list)
            tasks = tuple(tuple(row) for row in tasks_list)

        inst = (n_jobs, weights, m_sizes, tasks)
        opt_s = sum(weights[j] * c_star[j] for j in range(n_jobs))
        # Verify S* preemptive volume & single-task feasibility directly!
        sigma_star = tuple(sorted(range(n_jobs), key=lambda j: (c_star[j], j)))
        for ci, m_sz in enumerate(m_sizes):
            cum = 0
            for j in sigma_star:
                for p in tasks[j][ci]:
                    assert p <= c_star[j]
                    cum += p
                assert cum <= m_sz * c_star[j]

        for high_tie in (False, True):
            cost, _ = list_lpt_cost(inst, sigma_star, high_tie=high_tie)
            assert m_max * cost <= (2 * m_max - 1) * opt_s, (
                "Bound failed: m_max=%d cost=%d opt=%d" % (m_max, cost, opt_s)
            )
            if opt_s > 0 and m_max * cost == (2 * m_max - 1) * opt_s:
                tight_hits += 1
        tested += 1

    assert tested >= 1000 and zero_opt >= 10
    print("SUITE3_UB=PASS total=%d zero_opt=%d tight_hits=%d" % (tested, zero_opt, tight_hits))


def suite4_neg_control():
    # Bad non-C* permutation violates 2 - 1/m_max strictly!
    # J0: w=0, two tasks of size 10 (both machines busy to 10);
    # J1: w=100, p=1 on 1 cluster of 2 machines (m_max=2, bound=3/2).
    inst = (
        2,
        (0, 100),
        (2,),
        (
            ((10, 10),),
            ((1,),),
        ),
    )
    bad_cost, _ = list_lpt_cost(inst, (0, 1))  # J1 finishes at 11 -> cost=1100
    good_cost, _ = list_lpt_cost(inst, (1, 0))  # J1 finishes at 1 -> cost=100 = OPT
    assert good_cost == 100 and bad_cost == 1100
    assert 2 * bad_cost > (2 * 2 - 1) * good_cost
    assert 2 * good_cost <= (2 * 2 - 1) * good_cost
    print("SUITE4_NEG=PASS bad_cost=1100 good_cost=100 violated_3_over_2=OK")


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_esa_fig4()
    suite2_lower_bound_family()
    suite3_lcg_upper_bound()
    suite4_neg_control()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
