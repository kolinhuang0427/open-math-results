"""Pure-integer verifier for targets/feldman-tamir-jair2892-lpt-irmax-unbounded.

Verifies:
  1. AST self-audit: imports strictly limited to {'ast', 'sys'}; zero floats,
     complex literals, divisions ('/', '//'), modulo ('%'), exponentiation
     ('**'), bit-shifts ('<<', '>>'), divmod/pow/round/float/complex/eval/exec/
     compile/__import__/getattr/setattr/delattr (checked across BinOp, AugAssign,
     Call, Constant, and Name nodes).
  2. The 17-job concrete integer counterexample for m = 5 (sizes 100..104):
     non-increasing order, chronological LPT validity, pure NE, exact loads
     [404, 304, 304, 404, 304] -> [208, 403, 403, 303, 403], strict improvement
     for all 12 coalition members, exact cross-multiplied 404/208 > 9/5, and
     non-flower edge check.
  3. The unperturbed integer family (ties allowed) for m = 5..20 and
     N in {5, 100, 1000}.
  4. The strictly tie-free unique-LPT family I_{m,K} (strictly distinct positive
     integer job sizes, unique minimum-load machine at every step t >= m,
     exact (N, u, eps) load decomposition, uniform |eps| < u/50 bound, exact
     Phase 6/7/8 gap invariants, pure NE, strict profitability for every member
     of Gamma, cross-multiplied lower bounds against (m-1)K/(2K+2m-1) and
     (m-2)K/(2K+2m-1), and beating 2 - 1/m at K = 100*m for both staying
     (m >= 5) and migrating-only (m >= 6)).

No divisions, modulo, bit-shifts, or floating-point operations are used anywhere.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    bad_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift)
    bad_names = {
        "float",
        "complex",
        "round",
        "divmod",
        "pow",
        "eval",
        "exec",
        "compile",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
    }
    viols = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    viols.append(("import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            viols.append(("importfrom", node.lineno, node.module))
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                viols.append(("const", node.lineno, type(node.value).__name__))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, bad_ops):
            viols.append(("binop", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, bad_ops):
            viols.append(("augassign", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Name) and node.id in bad_names:
            viols.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in bad_names:
                viols.append(("call", node.lineno, node.func.id))
    assert not viols, f"AST_AUDIT_FAILED: {viols}"
    print("AST_SELF_AUDIT=PASS")


def check_ne(m, jobs, loads):
    for p, s, _ in jobs:
        for t in range(m):
            assert loads[t] + p >= loads[s], f"NE fail: p={p} {s}->{t} {loads}"


def check_profitability(jobs, loads, nloads, staying_in_gamma):
    mig_count = 0
    for idx, (p, s, sp) in enumerate(jobs):
        if s != sp:
            mig_count += 1
            assert nloads[sp] < loads[s], (
                f"Profit fail (mig) idx={idx} p={p} {s}->{sp}: "
                f"{loads[s]} -> {nloads[sp]}"
            )
        elif idx in staying_in_gamma:
            assert nloads[sp] < loads[s], (
                f"Profit fail (stay) idx={idx} p={p} {s}: "
                f"{loads[s]} -> {nloads[sp]}"
            )
    return mig_count


def check_non_flower(jobs, loads):
    mx = max(loads)
    hubs = {i for i in range(len(loads)) if loads[i] == mx}
    for hub in hubs:
        has_non_hub = False
        for _, s, sp in jobs:
            if s != sp and s != hub and sp != hub:
                has_non_hub = True
                break
        assert has_non_hub, f"Deviation obeyed flower structure around hub {hub}"


def verify_small_m5():
    m = 5
    # Exact 17-step chronological LPT order: (p, s, sp)
    jobs = [
        (104, 0, 0),  # step 1: stays in Gamma
        (104, 4, 0),  # step 2
        (103, 2, 2),  # step 3
        (103, 3, 4),  # step 4
        (102, 1, 3),  # step 5
        (102, 1, 1),  # step 6
        (101, 2, 3),  # step 7
        (101, 3, 1),  # step 8
        (100, 0, 1),  # step 9
        (100, 4, 4),  # step 10
        (100, 0, 4),  # step 11
        (100, 1, 1),  # step 12
        (100, 2, 2),  # step 13
        (100, 3, 2),  # step 14
        (100, 4, 3),  # step 15
        (100, 0, 4),  # step 16
        (100, 3, 2),  # step 17
    ]
    assert len(jobs) == 17
    for k in range(len(jobs) - 1):
        assert jobs[k][0] >= jobs[k + 1][0]
    loads = [0] * m
    for p, s, _ in jobs:
        assert loads[s] == min(loads)
        loads[s] += p
    assert loads == [404, 304, 304, 404, 304]
    nloads = [0] * m
    for p, _, sp in jobs:
        nloads[sp] += p
    assert nloads == [208, 403, 403, 303, 403]
    check_ne(m, jobs, loads)
    mig = check_profitability(jobs, loads, nloads, {0})
    assert mig == 11
    check_non_flower(jobs, loads)
    # 404 / 208 = 101 / 52 > 9 / 5
    assert 404 == 4 * 101 and 208 == 4 * 52
    assert 101 * 5 > 9 * 52
    print("SMALL_M5_EXACT_OK n=17 loads=[404,304,304,404,304]->[208,403,403,303,403] IR=101/52>9/5 mig=11")


def verify_unperturbed(m, N):
    assert m >= 5 and N >= 5
    a = m - 3
    B = m - 2
    R = m - 1
    C = m - 1
    jobs = []
    jobs.append((N + C, 0, 0))
    jobs.append((N + C, R, 0))
    jobs.append((N + C - 1, B, R))
    for i in range(2, a + 1):
        jobs.append((N + C - 1, i, i))
    jobs.append((N + C - 2, 1, 1))
    jobs.append((N + 2, 1, B))
    jobs.append((N + 1, B, 1))
    for i in range(2, a + 1):
        jobs.append((N + 1, i, B))
    for i in range(1, a):
        jobs.append((N, 0, i))
    jobs.append((N, 0, R))
    jobs.append((N, 0, R))
    jobs.append((N, R, B))
    for _ in range(m - 4):
        jobs.append((N, R, R))
    for i in range(2, a):
        jobs.append((N, B, i))
    jobs.append((N, B, a))
    jobs.append((N, B, a))
    for i in range(1, a + 1):
        for _ in range(m - 4):
            jobs.append((N, i, i))

    by_size = {}
    for idx, (p, s, sp) in enumerate(jobs):
        by_size.setdefault(p, []).append((idx, s, sp))
    loads = [0] * m
    for p in sorted(by_size.keys(), reverse=True):
        pool = list(by_size[p])
        while pool:
            mn = min(loads)
            pick = None
            for pos, (_, s, _) in enumerate(pool):
                if loads[s] == mn:
                    pick = pos
                    break
            assert pick is not None, f"LPT fail m={m} N={N} p={p} loads={loads}"
            _, s, _ = pool.pop(pick)
            loads[s] += p
    nloads = [0] * m
    for p, _, sp in jobs:
        nloads[sp] += p
    for i in range(m):
        exp = (m - 1) * N + C if i in (0, B) else (m - 2) * N + C
        assert loads[i] == exp
    assert nloads[0] == 2 * N + 2 * C
    assert nloads[B] == (m - 2) * N + C - 1
    for i in range(1, a + 1):
        assert nloads[i] == (m - 1) * N + C - 1
    assert nloads[R] == (m - 1) * N + C - 1
    check_ne(m, jobs, loads)
    check_profitability(jobs, loads, nloads, {0})
    check_non_flower(jobs, loads)
    assert len(jobs) == m * m - 2 * m + 2
    if N >= 100:
        # L0 / L0' > 2 - 1/m
        assert m * loads[0] > (2 * m - 1) * nloads[0]
    if m == 12 and N == 5:
        assert loads[0] == 66 and nloads[0] == 32 and loads[0] > 2 * nloads[0]


def verify_tie_free(m, K):
    assert m >= 5 and K >= m
    a = m - 3
    B = m - 2
    R = m - 1
    C = m - 1
    G = 4 * m * m + 100
    u = 100 * m * G
    N = K * u

    # Phase 1-6: (p, assigned_machine, target_machine)
    jobs = []
    # Phase 1: tier C
    jobs.append((N + C * u + G, 0, 0))
    jobs.append((N + C * u + G - 1, R, 0))
    # Phase 2: tier C - 1
    jobs.append((N + (C - 1) * u + G, B, R))
    for k, i in enumerate(range(2, a + 1)):
        jobs.append((N + (C - 1) * u + G - (k + 1) * (m + 1), i, i))
    # Phase 3: tier C - 2
    jobs.append((N + (C - 2) * u + G + m, 1, 1))
    # Phase 4: tier 2
    jobs.append((N + 2 * u + G + m - 1, 1, B))
    # Phase 5: tier 1
    for k, i in enumerate(range(a, 1, -1)):
        jobs.append((N + u + G - m - k, i, B))
    jobs.append((N + u + m + 1, B, 1))
    # Phase 6: tier 0 upper pair
    jobs.append((N + G + 1, R, B))
    jobs.append((N + 1, 0, R))

    assert len(jobs) == 2 * m
    loads = [0] * m
    for idx, (p, s, _) in enumerate(jobs):
        mn = min(loads)
        if idx < m:
            assert loads[s] == 0 and mn == 0
        else:
            assert loads.count(mn) == 1 and loads[s] == mn, (
                f"Tie/fail pre m={m} K={K} idx={idx} s={s} loads={loads}"
            )
        loads[s] += p

    # Exact Phase 6 ordering and gap check
    expected_pi = [0, B] + list(range(a, 1, -1)) + [R, 1]
    base6 = 2 * N + C * u
    exp_r = {
        0: G + 1,
        B: G + m + 1,
        R: 2 * G,
        1: 2 * G + 2 * m - 1,
    }
    for i in range(2, a + 1):
        exp_r[i] = 2 * G - 3 * m + 4 - (i - 2) * m
    for i in range(m):
        assert loads[i] == base6 + exp_r[i]
    for pos in range(m - 1):
        gap = loads[expected_pi[pos + 1]] - loads[expected_pi[pos]]
        assert gap >= m, f"Phase 6 gap fail m={m} pos={pos} gap={gap}"

    # Phase 7-8: unique-min greedy placement with target queues
    dests = {
        0: list(range(1, a)) + [R],
        B: list(range(2, a)) + [a, a],
        R: [R] * (m - 4),
    }
    for i in range(1, a + 1):
        dests[i] = [i] * (m - 4)

    total_p78 = (m - 4) * m + 2
    for k in range(1, total_p78 + 1):
        if k == (m - 4) * m + 1:
            # Start of Phase 8: check order pi and gap >= 4
            for pos in range(m - 1):
                gap = loads[expected_pi[pos + 1]] - loads[expected_pi[pos]]
                assert gap >= 4, f"Phase 8 gap fail m={m} pos={pos} gap={gap}"
        p = N - k
        mn = min(loads)
        assert loads.count(mn) == 1, f"Tie p78 m={m} K={K} k={k} loads={loads}"
        s = loads.index(mn)
        assert dests[s], f"Empty dest queue m={m} s={s} k={k}"
        sp = dests[s].pop(0)
        jobs.append((p, s, sp))
        loads[s] += p

    assert all(len(v) == 0 for v in dests.values())
    assert len(jobs) == m * m - 2 * m + 2

    # Strictly positive and strictly decreasing sizes
    for idx in range(len(jobs) - 1):
        assert jobs[idx][0] > jobs[idx + 1][0]
    assert jobs[-1][0] > 0

    nloads = [0] * m
    for p, _, sp in jobs:
        nloads[sp] += p

    # Exact (N, u, eps) checks and uniform |eps| < u / 50
    for i in range(m):
        if i in (0, B):
            base_s = (m - 1) * N + C * u
        else:
            base_s = (m - 2) * N + C * u
        eps_s = loads[i] - base_s
        if eps_s < 0:
            eps_s_abs = -eps_s
        else:
            eps_s_abs = eps_s
        assert 50 * eps_s_abs < u

        if i == 0:
            base_sp = 2 * N + 2 * C * u
            assert nloads[0] - base_sp == 2 * G - 1
        elif i == B:
            base_sp = (m - 2) * N + (m - 2) * u
        else:
            base_sp = (m - 1) * N + (m - 2) * u
        eps_sp = nloads[i] - base_sp
        if eps_sp < 0:
            eps_sp_abs = -eps_sp
        else:
            eps_sp_abs = eps_sp
        assert 50 * eps_sp_abs < u

    check_ne(m, jobs, loads)
    check_profitability(jobs, loads, nloads, {0})
    check_non_flower(jobs, loads)

    # Exact cross-multiplied theorem inequalities
    assert loads[0] > (m - 1) * K * u
    assert loads[R] > (m - 2) * K * u
    assert nloads[0] < (2 * K + 2 * m - 1) * u
    assert loads[0] * (2 * K + 2 * m - 1) > (m - 1) * K * nloads[0]
    assert loads[R] * (2 * K + 2 * m - 1) > (m - 2) * K * nloads[0]
    if K == 100 * m:
        assert m * loads[0] > (2 * m - 1) * nloads[0]
        if m >= 6:
            assert m * loads[R] > (2 * m - 1) * nloads[0]


def main():
    ast_self_audit(__file__)
    verify_small_m5()

    unpert_count = 0
    for m in range(5, 21):
        for N in (5, 100, 1000):
            verify_unperturbed(m, N)
            unpert_count += 1
    print(f"UNPERTURBED_FAMILY_OK instances={unpert_count} m=5..20")

    tf_count = 0
    for m in (5, 6, 7, 8, 9, 10, 12, 15, 20, 30):
        for K in (m, 10 * m, 100 * m):
            verify_tie_free(m, K)
            tf_count += 1
    print(f"TIE_FREE_UNIQUE_LPT_OK instances={tf_count} m=5..30")

    # Cross-multiply check for the algebraic threshold at K = 100*m:
    # m=5 staying: (m-1)*100*m / (202*m - 1) > (2*m - 1)/m
    for m in range(5, 200):
        assert m * (m - 1) * (100 * m) > (2 * m - 1) * (202 * m - 1)
        if m >= 6:
            assert m * (m - 2) * (100 * m) > (2 * m - 1) * (202 * m - 1)
    print("ALGEBRAIC_K100M_OK m=5..199")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    sys.exit(main())
