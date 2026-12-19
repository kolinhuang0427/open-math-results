"""Independent pure-integer zero-float verifier for targets/cgmpp-1611.04159-spoa-no-ties.

Written directly from PROOF.md and arXiv:1611.04159 (main.tex) BEFORE reading
finder's verify.py. Zero floats, zero `/`, pure stdlib int.
"""

import ast
import sys


def build_instance(k):
    """Build (jobs, M, S, w, a1, c) for I_k directly from PROOF.md §1."""
    assert k >= 2
    w = {h: 20 ** (h - 2) for h in range(2, k + 1)}
    S = sum(50 * w[h] for h in range(2, k + 1))
    a1 = {1: -2 * S - 26}
    for h in range(2, k + 1):
        a1[h] = a1[h - 1] - S - 18 * w[h]
    c = {2: 18}
    for h in range(3, k + 1):
        c[h] = 18 * w[h - 1]
    M = 10000 * k * k * S
    jobs = []
    for h in range(k, 1, -1):
        jobs.append(((h + 1) * M + a1[h], 50 * w[h]))
        jobs.append((20 * w[h], h * M + a1[h - 1] - c[h]))
        jobs.append((30 * w[h], h * M + a1[h - 1] + 6 * w[h]))
    jobs.append((M - S, M - S - 2))         # X
    jobs.append((2 * M - 2 * S - 5, M - S)) # Y
    assert len(jobs) == 3 * k - 1
    return jobs, M, S, w, a1, c


def solve_spe_exact(jobs, tie_mode, init_l1=0, init_l2=0):
    """Exact unpruned backward induction over full 2^n game tree.

    tie_mode:
      'M1'  -> break ties in favor of machine 0 (M1)
      'M2'  -> break ties in favor of machine 1 (M2)
      'MIN' -> break ties to minimize final makespan (adversarial against SPoA!)
      'MAX' -> break ties to maximize final makespan
    Returns (final_l1, final_l2, choice_bits, total_ties, on_path_ties).
    """
    n = len(jobs)
    total_ties = 0

    def rec(idx, l1, l2):
        nonlocal total_ties
        if idx == n:
            return l1, l2, ()
        p1, p2 = jobs[idx]
        r1 = rec(idx + 1, l1 + p1, l2)
        r2 = rec(idx + 1, l1, l2 + p2)
        c1 = r1[0]
        c2 = r2[1]
        if c1 < c2:
            return r1[0], r1[1], (0,) + r1[2]
        if c2 < c1:
            return r2[0], r2[1], (1,) + r2[2]
        total_ties += 1
        if tie_mode == "M1":
            return r1[0], r1[1], (0,) + r1[2]
        if tie_mode == "M2":
            return r2[0], r2[1], (1,) + r2[2]
        mk1 = max(r1[0], r1[1])
        mk2 = max(r2[0], r2[1])
        if tie_mode == "MIN":
            return (r1[0], r1[1], (0,) + r1[2]) if mk1 <= mk2 else (r2[0], r2[1], (1,) + r2[2])
        return (r1[0], r1[1], (0,) + r1[2]) if mk1 >= mk2 else (r2[0], r2[1], (1,) + r2[2])

    fl1, fl2, path = rec(0, init_l1, init_l2)
    return fl1, fl2, path, total_ties


def check_analytic_bounds(k):
    jobs, M, S, w, a1, c = build_instance(k)
    # All processing times strictly positive integers
    for p1, p2 in jobs:
        assert isinstance(p1, int) and isinstance(p2, int)
        assert p1 > 0 and p2 > 0
    # (F1)
    for h in range(2, k + 1):
        sig_prev = sum(50 * w[s] for s in range(2, h))
        assert sig_prev < 3 * w[h]
    # (F2)
    for h in range(2, k + 1):
        assert abs(a1[h]) < 2 * k * S
        assert abs(a1[h]) <= (k + 2) * S + 26
    pert_sum = (
        sum(abs(a1[h]) + 100 * w[h] + 2 * abs(a1[h - 1]) + c[h] + 6 * w[h] for h in range(2, k + 1))
        + 5 * S
        + 7
    )
    assert 2 * pert_sum < M
    # (F3) OPT <= M via explicit 0-M assignment + X->M1, Y->M2
    l1 = 0
    l2 = 0
    for j in range(k - 1):
        l2 += jobs[3 * j][1]
        l1 += jobs[3 * j + 1][0]
        l1 += jobs[3 * j + 2][0]
    l1 += jobs[-2][0]
    l2 += jobs[-1][1]
    assert l1 == M and l2 == M
    # Closed-form L1(h), L2(h) & Main Claim margin checks
    L2_k = (k + 2) * M + a1[k - 1] - c[k] - 50 * w[k] - S - 2
    assert abs(a1[k - 1] - c[k] - 50 * w[k] - S - 2) * 1000 < M
    assert 1000 * L2_k > (1000 * (k + 2) - 1) * M
    # Check c_{h-1} <= 18*w_{h-1} for all h >= 3 and L1(h) - L2(h-1) < 0
    for h in range(3, k + 1):
        assert c[h - 1] <= 18 * w[h - 1]
        L1_h = (h + 1) * M + S + a1[h] - 20 * w[h]
        L2_hm1 = (h + 1) * M + a1[h - 2] - c[h - 1] - 50 * w[h - 1] - S - 2
        assert L1_h - L2_hm1 == -728 * w[h - 1] + c[h - 1] + 2 < 0
    # Check L176 padding inequality: 10*(k+2-1/1000)*M / (10*M + 1) > k+2 - 1/500
    assert 10 * (1000 * (k + 2) - 1) * M > (500 * (k + 2) - 1) * 2 * (10 * M + 1)


def check_ast_zero_float(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for top in tree.body:
        if isinstance(top, ast.FunctionDef) and top.name == "check_ast_zero_float":
            continue
        for node in ast.walk(top):
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                raise AssertionError(f"Float literal at line {node.lineno}")
            if isinstance(node, ast.Div):
                raise AssertionError(f"Division '/' at line {node.lineno}")
            if isinstance(node, ast.Name) and node.id == "float":
                raise AssertionError(f"'float' name at line {node.lineno}")


def main():
    check_ast_zero_float(__file__)

    # 1. Analytic checks for k = 2..50
    for k in range(2, 51):
        check_analytic_bounds(k)
    print("OK analytic bounds (F1)-(F3), Main Claim, and padding inequality for k=2..50")

    # 2. Exact full game-tree backward induction for k=2..6 (n=5..17) under ALL 4 tie modes!
    for k in range(2, 7):
        jobs, M, S, w, a1, c = build_instance(k)
        exp_path = (0, 1, 0) + (1, 0, 0) * (k - 2) + (1, 1)
        exp_l1 = (k + 1) * M + S + a1[k] - 20 * w[k]
        exp_l2 = (k + 2) * M + a1[k - 1] - c[k] - 50 * w[k] - S - 2
        for mode in ("M1", "M2", "MIN", "MAX"):
            fl1, fl2, path, ties = solve_spe_exact(jobs, mode)
            assert path == exp_path, f"k={k} mode={mode}: path mismatch"
            assert (fl1, fl2) == (exp_l1, exp_l2), f"k={k} mode={mode}: load mismatch"
            assert ties == 0, f"k={k} mode={mode}: found {ties} ties!"
        assert 1000 * max(exp_l1, exp_l2) > (1000 * (k + 2) - 1) * M
        print(f"OK full game-tree SPE k={k} (n={len(jobs)}, 2^{len(jobs)} leaves): ties=0 across M1/M2/MIN/MAX, ratio > {k+2}-1/1000")

    # 3. Exact padding I_{k, r} check for k=2..5, r=1,2 with adversarial tie-breaking!
    for k in range(2, 6):
        jobs, M, S, w, a1, c = build_instance(k)
        scaled = [(10 * p1, 10 * p2) for p1, p2 in jobs]
        exp_path_tail = (0, 1, 0) + (1, 0, 0) * (k - 2) + (1, 1)
        exp_l2_10 = 10 * ((k + 2) * M + a1[k - 1] - c[k] - 50 * w[k] - S - 2)
        for r in (1, 2):
            for d1 in range(r + 1):
                d2 = r - d1
                fl1, fl2, path, ties = solve_spe_exact(scaled, "MIN", init_l1=d1, init_l2=d2)
                assert path == exp_path_tail, f"I_{k},{r} ({d1},{d2}): path changed!"
                assert fl2 == exp_l2_10 + d2 and fl2 >= exp_l2_10
                assert ties == 0, f"I_{k},{r} ({d1},{d2}): found {ties} ties!"
                n = 3 * k - 1 + r
                # Check SPE / OPT >= (n+5)/3 - 1/500 with OPT <= 10M + 1
                # Cross-multiply by 3*500*(10M+1) = 1500*(10M+1):
                assert 1500 * fl2 >= (500 * (n + 5) - 3) * (10 * M + 1)
    print("OK padded I_{k,r} (k=2..5, r=1,2, all (d1,d2) splits): ties=0, exact path & ratio >= (n+5)/3-1/500")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
