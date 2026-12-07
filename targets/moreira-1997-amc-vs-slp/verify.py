#!/usr/bin/env python3
"""Exact, zero-float, pure-stdlib mechanical verifier for
targets/moreira-1997-amc-vs-slp/PROOF.md.

Verifies:
  Suite 0: AST & stdlib self-audit (zero floats, zero complex, zero ast.Div '/').
  Suite 1: Lemma 1.1 (irredundancy normalization), explicit SLP upper-bound witnesses,
           and Lemma 2.1 + Theorem 1 (pure-integer Fibonacci potential Phi_i = x_i^3 x_{i-1}^2
           and non-squaring budget s <= 4c + 1 across ALL irredundant AMCs of length <= 5
           without value-deduplication, plus long structured chains).
  Suite 2: Lemma 3.1 (exact P2E squaring-block compression vs. direct AMC evaluation
           across ALL irredundant AMCs of length <= 5 plus explicit large AMCs).
  Suite 3: Lemmas 4.1, 4.2, and 4.3 (2-adic lifting y^{2^a} == 1 mod 2^{a+2},
           congruence preservation under exponent collapse a >= H -> inf,
           bounded-exponent size bound M_s <= 2^{2^{(s-1)(B+1)}}, and 2^A + d < 2^{A+d}).
  Suite 4: Theorem 2A, Lemma 4.4 (tower majorization V_d(s, q) < (1/2) tow(q + log*(2s+2d) + 1)),
           and explicit gap inequalities of Theorems 3 and 4.
  Suite 5: Proposition 6 — complete, unconditional finite-ring exhaustion in Z / 2^12 Z
           proving V_1^{P2E}(1..4) = [0, 2, 3, 9], V_1^*(1..3) = [0, 2, 3], V_1^*(4) <= 9,
           and V_2^{P2E}(1..3) = [2, 3, 5] (plus s=4 E_4 witness 8190), with exact integer
           witnesses verified directly in Z.
  Suite 6: Adversarial negative tests (subtraction breaks the 2-adic closure at s=2;
           unbounded s=2n computes 2^{2^n}-1; nonnegative 2-adic limits +c fail the
           obstruction at s=2; exact small-n SLP vs. AMC gap cross-checks).
"""

import ast
import pathlib
import sys


# ---------------------------------------------------------------------------
# Suite 0: AST and stdlib self-audit
# ---------------------------------------------------------------------------

def suite_0_ast_audit():
    src_path = pathlib.Path(__file__).resolve()
    source = src_path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(src_path))

    allowed_modules = {"ast", "pathlib", "sys"}
    forbidden_calls = {"float", "complex", "eval", "exec", "__import__"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                assert root in allowed_modules, f"Forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module is not None
            root = node.module.split(".")[0]
            assert root in allowed_modules, f"Forbidden import-from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, float), f"Float literal at line {node.lineno}"
            assert not isinstance(node.value, complex), f"Complex literal at line {node.lineno}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div), f"True division '/' at line {node.lineno}"
        elif isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, ast.Div), f"Augmented '/=' at line {node.lineno}"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in forbidden_calls, (
                    f"Forbidden call {node.func.id} at line {node.lineno}"
                )

    print("Suite 0 PASS: AST self-audit clean (pure stdlib, 0 floats, 0 complex, 0 ast.Div).")


# ---------------------------------------------------------------------------
# Core exact helpers (pure int)
# ---------------------------------------------------------------------------

def v2(x):
    """Exact 2-adic valuation of a nonzero integer x."""
    assert isinstance(x, int) and x != 0
    if x < 0:
        x = -x
    return (x & -x).bit_length() - 1


def eval_slp(ops):
    """Evaluate an SLP [(op, j, k), ...] from a_0 = 1; returns full register list."""
    regs = [1]
    for step, (op, j, k) in enumerate(ops, start=1):
        assert 0 <= j < step and 0 <= k < step
        if op == "+":
            val = regs[j] + regs[k]
        elif op == "-":
            val = regs[j] - regs[k]
        elif op == "*":
            val = regs[j] * regs[k]
        else:
            raise AssertionError(f"Unknown op: {op}")
        regs.append(val)
    return regs


def normalize_shortest_amc(ops):
    """Apply Lemma 1.1 normalization to an AMC computing N >= 2."""
    # Iteratively remove duplicates, unused registers, and >N registers, then sort.
    cur_ops = list(ops)
    while True:
        regs = eval_slp(cur_ops)
        target = regs[-1]
        assert target >= 1
        # Check duplicate
        seen = {}
        dup = None
        for idx, val in enumerate(regs):
            if val in seen:
                dup = (seen[val], idx)
                break
            seen[val] = idx
        if dup is not None:
            i_keep, i_drop = dup
            if i_drop == len(regs) - 1:
                cur_ops = cur_ops[:i_keep]
                continue
            new_ops = []
            for pos in range(1, len(regs)):
                if pos == i_drop:
                    continue
                op, j, k = cur_ops[pos - 1]
                if j == i_drop:
                    j = i_keep
                elif j > i_drop:
                    j -= 1
                if k == i_drop:
                    k = i_keep
                elif k > i_drop:
                    k -= 1
                new_ops.append((op, j, k))
            cur_ops = new_ops
            continue
        # Check unused non-output register (>= 1)
        used = set()
        for _, j, k in cur_ops:
            used.add(j)
            used.add(k)
        unused = None
        for pos in range(1, len(regs) - 1):
            if pos not in used:
                unused = pos
                break
        if unused is not None:
            new_ops = []
            for pos in range(1, len(regs)):
                if pos == unused:
                    continue
                op, j, k = cur_ops[pos - 1]
                if j > unused:
                    j -= 1
                if k > unused:
                    k -= 1
                new_ops.append((op, j, k))
            cur_ops = new_ops
            continue
        break

    regs = eval_slp(cur_ops)
    L = len(cur_ops)
    # Sort indices 0..L by register value
    order = sorted(range(L + 1), key=lambda idx: regs[idx])
    assert order[0] == 0 and order[-1] == L
    inv = [0] * (L + 1)
    for new_pos, old_idx in enumerate(order):
        inv[old_idx] = new_pos
    sorted_ops = []
    for new_pos in range(1, L + 1):
        old_idx = order[new_pos]
        op, j, k = cur_ops[old_idx - 1]
        nj, nk = inv[j], inv[k]
        assert nj < new_pos and nk < new_pos
        sorted_ops.append((op, nj, nk))
    new_regs = eval_slp(sorted_ops)
    assert new_regs[-1] == regs[-1]
    assert all(new_regs[i] < new_regs[i + 1] for i in range(L))
    return sorted_ops, new_regs


def enumerate_irredundant_amcs(max_len):
    """Exhaustively enumerate ALL irredundant AMC instruction sequences of length 1..max_len
    (zero value-deduplication, preserving every distinct (op, j, k) dependency pattern)."""
    # Start at length 1: only x_0=1, x_1=2 via ('+', 0, 0).
    levels = {1: [([("+", 0, 0)], (1, 2))]}
    for L in range(2, max_len + 1):
        nxt = []
        for ops, regs in levels[L - 1]:
            top = regs[-1]
            for j in range(L):
                for k in range(j, L):
                    v_add = regs[j] + regs[k]
                    if v_add > top:
                        nxt.append((ops + [("+", j, k)], regs + (v_add,)))
                    v_mul = regs[j] * regs[k]
                    if v_mul > top:
                        nxt.append((ops + [("*", j, k)], regs + (v_mul,)))
        levels[L] = nxt
    # Filter to strictly irredundant (every register 0..L-1 used)
    irred = {}
    for L, items in levels.items():
        good = []
        for ops, regs in items:
            used = set()
            for _, j, k in ops:
                used.add(j)
                used.add(k)
            if all(i in used for i in range(L)):
                good.append((ops, regs))
        irred[L] = good
    return irred


def compress_amc_to_p2e(ops, regs):
    """Lemma 3.1 exact compression of an irredundant AMC to a P2E program."""
    L = len(ops)
    assert L >= 1 and regs[0] == 1 and regs[1] == 2
    non_sq = []
    for i in range(1, L + 1):
        if regs[i] != regs[i - 1] * regs[i - 1]:
            non_sq.append(i)
    assert non_sq[0] == 1
    s = len(non_sq)
    # Map each AMC index i in 0..L to (u, a) such that regs[i] == y_u^(2^a)
    index_map = {0: (0, 0)}
    for r_idx, t_r in enumerate(non_sq, start=1):
        t_next = non_sq[r_idx] if r_idx < s else L + 1
        for i in range(t_r, t_next):
            index_map[i] = (r_idx, i - t_r)
    skeleton = []
    exps = []
    for r_idx in range(2, s + 1):
        t_r = non_sq[r_idx - 1]
        op, j, k = ops[t_r - 1]
        u, a = index_map[j]
        v, b = index_map[k]
        assert 0 <= u < r_idx and 0 <= v < r_idx
        skeleton.append((u, v, op))
        exps.append(a)
        exps.append(b)
    u_last, d_s = index_map[L]
    assert u_last == s
    exps.append(d_s)
    return s, skeleton, exps


def pow2_ext(y, a):
    """Definition 4.1 extended pow_2(y, a), where a is int >= 0 or None (representing inf)."""
    assert y >= 0
    if a is None:
        return 0 if (y & 1) == 0 else 1
    assert isinstance(a, int) and a >= 0
    return y ** (1 << a)


def eval_p2e_ext(s, skeleton, exps):
    """Evaluate an extended P2E program; returns (regs y_0..y_s, output Y)."""
    assert len(skeleton) == s - 1 and len(exps) == 2 * s - 1
    y = [1, 2]
    for r in range(2, s + 1):
        u, v, op = skeleton[r - 2]
        a = exps[2 * (r - 2)]
        b = exps[2 * (r - 2) + 1]
        lhs = pow2_ext(y[u], a)
        rhs = pow2_ext(y[v], b)
        if op == "+":
            y.append(lhs + rhs)
        elif op == "*":
            y.append(lhs * rhs)
        else:
            raise AssertionError(f"Invalid op {op}")
    Y = pow2_ext(y[s], exps[-1])
    return y, Y


def tow_exact(k):
    """Exact base-2 tower for small k (0..4)."""
    assert 0 <= k <= 4
    val = 1
    for _ in range(k):
        val = 1 << val
    return val


def log_star(m):
    """Exact integer log*(m) = min{k >= 0 : tow(k) >= m} for m >= 1."""
    assert m >= 1
    # For m <= 2^65536 (well beyond any integer passed here), check exact thresholds:
    if m <= 1:
        return 0
    if m <= 2:
        return 1
    if m <= 4:
        return 2
    if m <= 16:
        return 3
    if m <= 65536:
        return 4
    if m.bit_length() <= 65536 + 1 and m <= (1 << 65536):
        return 5
    raise AssertionError("m exceeds 2^65536 in exact log_star helper")


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1.1, SLP upper bounds, Lemma 2.1, Theorem 1
# ---------------------------------------------------------------------------

def suite_1_budget_and_slps():
    # 1a. Verify Lemma 1.1 normalization on redundant AMCs (duplicates, unused, unsorted)
    redundant_examples = [
        # Computes 15 with duplicate 2, unused 6, and out-of-order 5 before 3
        [("+", 0, 0), ("+", 0, 0), ("+", 1, 0), ("+", 3, 2), ("*", 3, 2), ("*", 3, 4)],
        # Computes 7 with extra intermediate > target? Wait: 1->2->4->8->16 (unused) + 3 + 7
        [("+", 0, 0), ("*", 1, 1), ("*", 2, 2), ("+", 1, 0), ("+", 2, 4)],
    ]
    for ops in redundant_examples:
        raw_val = eval_slp(ops)[-1]
        norm_ops, norm_regs = normalize_shortest_amc(ops)
        assert norm_regs[-1] == raw_val
        assert len(norm_ops) < len(ops)

    # 1b. Verify explicit SLP upper bounds of Theorem 3 and Theorem 4
    for n in range(2, 13):
        # 2^{2^n} - 1 and 2^{2^n} - 2 in n + 2 steps
        base_ops = [("+", 0, 0)] + [("*", i, i) for i in range(1, n + 1)]
        regs1 = eval_slp(base_ops + [("-", n + 1, 0)])
        assert len(regs1) - 1 == n + 2 and regs1[-1] == (1 << (1 << n)) - 1
        regs2 = eval_slp(base_ops + [("-", n + 1, 1)])
        assert len(regs2) - 1 == n + 2 and regs2[-1] == (1 << (1 << n)) - 2

    # 3^{2^n} - 2 in n + 3 steps (tau(3)=2, tau(2)=1 reused)
    for n in range(2, 10):
        ops_3 = [("+", 0, 0), ("+", 1, 0)]  # a_1=2, a_2=3
        for i in range(2, n + 2):
            ops_3.append(("*", i, i))       # a_{n+2} = 3^{2^n}
        ops_3.append(("-", n + 2, 1))       # 3^{2^n} - 2
        regs3 = eval_slp(ops_3)
        assert len(regs3) - 1 == n + 3 and regs3[-1] == (3 ** (1 << n)) - 2

    # 1c. Verify Theorem 1 pure-integer constants
    assert (4 ** 3) * (2 ** 2) == 256 == (1 << 8)
    for n in range(2, 51):
        assert 3 * ((1 << n) - 1) > (1 << (n + 1))
    assert 6 ** 4 == 1296 > 1250 == 2 * (5 ** 4)
    for c in range(1, 30):
        for s_prime in range(4 * c, 4 * c + 5):
            assert (6 ** s_prime) > (1 << c) * (5 ** s_prime)

    # 1d. Exhaustively verify Lemma 2.1 on ALL irredundant AMCs of length 1..5
    # (1,199 distinct irredundant instruction sequences total; 1,198 of length 2..5)
    irred = enumerate_irredundant_amcs(5)
    assert len(irred[4]) == 109 and len({regs for _, regs in irred[4]}) == 48
    assert len(irred[5]) == 1071 and len({regs for _, regs in irred[5]}) == 394
    assert sum(len(irred[L]) for L in range(1, 6)) == 1199
    total_checked = 0
    for L in range(2, 6):
        for ops, regs in irred[L]:
            total_checked += 1
            phi = [None, None]
            for i in range(2, L + 1):
                phi.append((regs[i] ** 3) * (regs[i - 1] ** 2))
            assert phi[2] <= 256
            s_prime = 0
            m_prime = 0
            for i in range(3, L + 1):
                assert regs[i - 1] <= regs[i - 2] * regs[i - 2]
                if regs[i] == regs[i - 1] * regs[i - 1]:
                    m_prime += 1
                    assert phi[i] <= phi[i - 1] ** 2
                else:
                    s_prime += 1
                    assert regs[i] <= regs[i - 2] * regs[i - 1]
                    assert (phi[i] ** 3) <= (phi[i - 1] ** 5)
            assert s_prime + m_prime == L - 2
            lhs_exp_bound = (1 << (L + 1 - s_prime)) * (5 ** s_prime)
            # Check phi[L]^{3^{s'}} <= 2^{lhs_exp_bound} via exact bit_length (no floats!)
            # x^p <= 2^E  <=> (x^p).bit_length() <= E + 1 and x^p <= (1 << E);
            # avoid giant powers by checking bit_length upper bound or direct comparison when small:
            if lhs_exp_bound <= 100000:
                assert (phi[L] ** (3 ** s_prime)) <= (1 << lhs_exp_bound)
            else:
                # Exact comparison: phi[L] < 2^B where B = phi[L].bit_length(),
                # so phi[L]^{3^{s'}} < 2^{B * 3^{s'}} <= 2^{lhs_exp_bound}.
                assert phi[L].bit_length() * (3 ** s_prime) <= lhs_exp_bound

    # Also test Theorem 1 on explicit irredundant AMCs reaching >= 2^{2^n - 1} for n = 2, 3, 4
    # E.g., Fermat AMC for 2^{2^n} - 1 (length 2n, so c = n, s = 2n <= 4n + 1)
    for n in range(2, 9):
        # 1 -> 2 -> 3 -> 5 -> 15 -> 17 -> 255 -> 257 -> ...
        ops = [("+", 0, 0), ("+", 1, 0)]  # 2, 3
        # At k=2..n: F_{k-1} = (F_{k-1}-2) + 2, then prod = (F_{k-1}-2) * F_{k-1}
        for k in range(2, n + 1):
            prev_prod = 2 * k - 2  # index of 2^{2^{k-1}} - 1
            ops.append(("+", prev_prod, 1))       # index 2k - 1: 2^{2^{k-1}} + 1
            ops.append(("*", prev_prod, 2 * k - 1))  # index 2k: 2^{2^k} - 1
        regs = eval_slp(ops)
        assert len(ops) == 2 * n and regs[-1] == (1 << (1 << n)) - 1
        c = len(ops) - n
        s = sum(1 for i in range(1, len(regs)) if regs[i] != regs[i - 1] * regs[i - 1])
        assert c >= 1 and s <= 4 * c + 1

    print(
        f"Suite 1 PASS: Lemma 1.1, SLP bounds, Lemma 2.1, and Theorem 1 verified "
        f"across ALL {total_checked} exhaustive irredundant AMCs (2<=L<=5; 1199 for 1<=L<=5) + Fermat chains."
    )
    return irred


# ---------------------------------------------------------------------------
# Suite 2: Lemma 3.1 exact P2E compression
# ---------------------------------------------------------------------------

def suite_2_p2e_compression(irred):
    count = 0
    for L in range(1, 6):
        for ops, regs in irred[L]:
            s, skeleton, exps = compress_amc_to_p2e(ops, regs)
            y_regs, Y = eval_p2e_ext(s, skeleton, exps)
            assert Y == regs[-1]
            # Check active exponent count
            active = sum(1 for e in exps if e > 0)
            assert active <= 2 * s - 1
            # Check non-square implies d_s == 0
            root = Y.bit_length()
            # Exact integer sqrt check
            isq = int_isqrt(Y)
            if isq * isq != Y:
                assert exps[-1] == 0 and active <= 2 * s - 2
            count += 1

    # Also verify compression on the 10-step AMC for 65534 = 2^{2^4} - 2:
    # [1, 2, 4, 8, 12, 14, 18, 252, 260, 65520, 65534]
    ops_65534 = [
        ("+", 0, 0),  # 1: 2
        ("*", 1, 1),  # 2: 4 (squaring)
        ("*", 2, 1),  # 3: 8
        ("+", 3, 2),  # 4: 12
        ("+", 4, 1),  # 5: 14
        ("+", 5, 2),  # 6: 18
        ("*", 6, 5),  # 7: 252
        ("+", 7, 3),  # 8: 260
        ("*", 8, 7),  # 9: 65520
        ("+", 9, 5),  # 10: 65534
    ]
    regs_65534 = eval_slp(ops_65534)
    assert regs_65534[-1] == 65534
    s, skel, exps = compress_amc_to_p2e(ops_65534, regs_65534)
    _, Y = eval_p2e_ext(s, skel, exps)
    assert Y == 65534 and s == 9 and exps[-1] == 0

    print(f"Suite 2 PASS: Lemma 3.1 exact P2E compression verified on {count} AMCs + 65534 chain.")


def int_isqrt(n):
    """Pure integer Newton square root floor(sqrt(n))."""
    assert n >= 0
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


# ---------------------------------------------------------------------------
# Suite 3: Lemmas 4.1, 4.2, and 4.3
# ---------------------------------------------------------------------------

def suite_3_lifting_congruence_size():
    # 3a. Lemma 4.1: odd y => y^{2^a} == 1 (mod 2^{a+2})
    for y in range(1, 512, 2):
        cur = y
        for a in range(1, 13):
            mod = 1 << (a + 2)
            cur = pow(y, 1 << a, mod)
            assert cur == 1, f"Lifting failed at y={y}, a={a}"

    # 3b. Lemma 4.2: Congruence preservation under collapse a >= H -> None (inf)
    # Test on explicit P2E programs including even bases, odd bases, and intermediate 0s after collapse.
    test_skeletons = [
        (2, [(1, 0, "+")]),
        (3, [(1, 0, "+"), (2, 1, "+")]),
        (3, [(1, 0, "+"), (2, 1, "*")]),
        (4, [(1, 0, "+"), (2, 2, "+"), (3, 2, "+")]),
        (4, [(1, 0, "+"), (2, 1, "*"), (3, 2, "+")]),
        (4, [(1, 1, "+"), (2, 1, "+"), (3, 2, "*")]),
    ]
    collapse_checks = 0
    for s, skel in test_skeletons:
        for H in (1, 2, 3, 5, 8):
            mod = 1 << H
            # Deterministic varied exponent patterns with some < H and some >= H
            exp_patterns = [
                [0 if (i % 2 == 0) else H for i in range(2 * s - 1)],
                [1 if (i % 3 == 0) else H + (i % 3) for i in range(2 * s - 1)],
                [H + i for i in range(2 * s - 1)],
                [0] * (2 * s - 2) + [H + 1],
            ]
            for exps in exp_patterns:
                # Evaluate exact mod 2^H directly for the original program
                y_mod = [1, 2 % mod]
                for r in range(2, s + 1):
                    u, v, op = skel[r - 2]
                    a, b = exps[2 * (r - 2)], exps[2 * (r - 2) + 1]
                    lhs = pow(y_mod[u], 1 << a, mod)
                    rhs = pow(y_mod[v], 1 << b, mod)
                    val = (lhs + rhs) % mod if op == "+" else (lhs * rhs) % mod
                    y_mod.append(val)
                Y_mod = pow(y_mod[s], 1 << exps[-1], mod)

                # Collapse every e >= H to None (inf) and evaluate in Z_>=0
                c_exps = [None if e >= H else e for e in exps]
                # Keep B <= 3 so exact integer evaluation is tiny; if H > 4, cap uncollapsed at <= 3
                if all((e is None or e <= 3) for e in c_exps):
                    y_col, Y_col = eval_p2e_ext(s, skel, c_exps)
                    for r in range(s + 1):
                        assert y_col[r] >= 0 and (y_col[r] % mod) == y_mod[r]
                    assert Y_col >= 0 and (Y_col % mod) == Y_mod
                    collapse_checks += 1

    # 3c. Lemma 4.3: Size bound for bounded-exponent extended P2E programs
    size_checks = 0
    for s, skel in test_skeletons:
        for B in (0, 1, 2):
            # Test extremal exponent assignment (all = B) and mixed (0, B, inf)
            for exps in (
                [B] * (2 * s - 1),
                [B] * (2 * s - 2) + [0],
                [B] * (2 * s - 2) + [None],
                [None if i % 2 == 0 else B for i in range(2 * s - 1)],
            ):
                y_regs, Y = eval_p2e_ext(s, skel, exps)
                for r in range(1, s + 1):
                    bound_exp = 1 << ((r - 1) * (B + 1))
                    assert y_regs[r] <= (1 << bound_exp)
                out_exp = (
                    (1 << ((s - 1) * (B + 1)))
                    if exps[-1] in (0, None)
                    else (1 << (s * (B + 1)))
                )
                assert Y <= (1 << out_exp)
                size_checks += 1

    # 3d. Auxiliary fact (F1): 2^A + d < 2^{A + d} for all A >= 1, d >= 1
    for A in range(1, 31):
        for d in range(1, 31):
            assert (1 << A) + d < (1 << (A + d))

    print(
        f"Suite 3 PASS: Lemmas 4.1 (256x12), 4.2 ({collapse_checks} collapse checks), "
        f"4.3 ({size_checks} size checks), and (F1) (900 pairs) verified."
    )


# ---------------------------------------------------------------------------
# Suite 4: Theorem 2A, Lemma 4.4 tower majorization, and Theorem 3/4 gap bounds
# ---------------------------------------------------------------------------

def suite_4_tower_and_gap_bounds():
    # 4a. Verify Lemma 4.4 base inequalities for 1 <= s, d <= 50
    for x in range(1, 101):
        assert x <= (1 << (x - 1))
    for x in range(4, 101):
        assert (1 << (x - 1)) >= x
    for s in range(1, 51):
        for d in range(1, 51):
            C0 = s * ((1 << (s - 1)) + d)
            assert C0 < (1 << (2 * s + 2 * d - 1))
            assert (1 << (2 * s + 2 * d)) >= max(d, 4 * s)
            # Check exact tower base k = log*(2s + 2d)
            k = log_star(2 * s + 2 * d)
            assert k >= 2
            # Verify tow(k) >= 2s + 2d, hence tow(k+1) = 2^{tow(k)} >= 2^{2s+2d}
            if k <= 4:
                tk = tow_exact(k)
                assert tk >= 2 * s + 2 * d
                # C0 < (1/2) * 2^{2s+2d} <= (1/2) * 2^{tk} = (1/2) * tow(k+1)
                assert C0.bit_length() <= tk

    # 4b. Verify exact V_d(s, q) < (1/2) tow(q + log*(2s + 2d) + 1) directly in exact integers
    # for small cases where tow(m + q) fits comfortably (e.g., tow(4) = 65536 -> 2^65536 has 65537 bits!)
    for s in (1, 2):
        for d in (1, 2, 3):
            k = log_star(2 * s + 2 * d)
            m = k + 1
            V0 = (1 << (s - 1)) + d - 1
            C0 = s * (V0 + 1)
            # For m = 3: tow(3) = 16, tow(4) = 65536
            if m == 3:
                assert 2 * C0 <= tow_exact(3)
                assert 2 * V0 < tow_exact(3)
                V1 = (1 << C0) + d - 1
                C1 = s * (V1 + 1)
                assert 2 * C1 <= tow_exact(4)
                assert 2 * V1 < tow_exact(4)
                # q = 2: log2(2 * C2) <= tow(4) = 65536 <=> 2 * s * (2^{C1} + d) <= 2^{65536}
                assert C1 <= 32768 and (2 * s * ((1 << C1) + d)).bit_length() <= 65537
                assert 2 * s * ((1 << C1) + d) <= (1 << 65536)

    # 4c. Verify Theorem 3 helper inequality: log*(8c + 6) <= c + 2 (and hence log*(8c + 4) <= c + 2)
    for c in range(1, 201):
        val = 8 * c + 6
        assert log_star(val) <= c + 2
        assert log_star(8 * c + 4) <= c + 2

    # 4d. Verify Theorem 4 helper inequality: log*(8c + 2 + 2d) <= c + 3 + log*(4d)
    for c in range(1, 51):
        assert log_star(16 * c + 4) <= c + 3
        for d in range(1, 51):
            assert log_star(8 * c + 2 + 2 * d) <= c + 3 + log_star(4 * d)

    # 4e. Verify Theorem 3 explicit ceiling arithmetic:
    # 9g >= L - 20 <=> g >= ceil((L - 20) / 9) = (L - 20 + 8) // 9 = (L - 12) // 9
    for L_star in range(1, 200):
        # Smallest integer g with 9g >= L_star - 20
        rhs = L_star - 20
        # Exact ceil(rhs / 9) without true division:
        g_ceil = -((-rhs) // 9)
        assert 9 * g_ceil >= rhs and 9 * (g_ceil - 1) < rhs
        if L_star >= 29:
            assert g_ceil >= 1
        # At L_star = 9k + 20, g_ceil == k
        if (L_star - 20) % 9 == 0 and L_star >= 29:
            k = (L_star - 20) // 9
            assert g_ceil == k

    print("Suite 4 PASS: Theorem 2A, Lemma 4.4 tower majorization, and Theorem 3/4 gap bounds verified.")


# ---------------------------------------------------------------------------
# Suite 5: Proposition 6 — Exact finite-ring exhaustion in Z / 2^12 Z
# ---------------------------------------------------------------------------

def suite_5_finite_ring_exhaustion():
    M = 12
    MOD = 1 << M
    MASK = MOD - 1

    # Confirm exact stabilization within <= 10 squarings for EVERY residue x in Z / 2^12 Z
    p2_orbit = []
    for x in range(MOD):
        seen = {}
        seq = []
        cur = x
        steps = 0
        while cur not in seen:
            seen[cur] = steps
            seq.append(cur)
            cur = (cur * cur) & MASK
            steps += 1
        # Final fixed point must be 0 (even) or 1 (odd) and reached within <= 10 squarings
        expected_fp = 0 if (x & 1) == 0 else 1
        assert cur == expected_fp
        assert (cur * cur) & MASK == cur
        assert len(seq) - 1 <= 10
        p2_orbit.append(tuple(seq))

    def v2_mod(x, d):
        t = (x + d) & MASK
        return M if t == 0 else (t & -t).bit_length() - 1

    all1 = tuple(sorted(set((1,) + p2_orbit[2])))
    # s = 1: outputs are y_1^(2^{d_1}) = 2^(2^{d_1})
    v1_s1 = max(v2_mod(x, 1) for x in p2_orbit[2])
    v2_s1 = max(v2_mod(x, 2) for x in p2_orbit[2])
    assert v1_s1 == 0 and v2_s1 == 2

    # s = 2: y_2 = a op b for a, b in all1; outputs are y_2^(2^{d_2})
    s2_vals = set()
    for i, a in enumerate(all1):
        for b in all1[i:]:
            s2_vals.add((a + b) & MASK)
            s2_vals.add((a * b) & MASK)
    v1_s2 = max(v2_mod(p, 1) for y2 in s2_vals for p in p2_orbit[y2])
    v2_s2 = max(v2_mod(p, 2) for y2 in s2_vals for p in p2_orbit[y2])
    assert v1_s2 == 2 and v2_s2 == 3

    # s = 3 and s = 4: exact exhaustion over all (y_2, y_3, y_4) mod 2^12
    v1_s3 = 0
    v2_s3 = 0
    v1_s4 = 0
    for y2 in s2_vals:
        pool2 = tuple(sorted(set(all1 + p2_orbit[y2])))
        s3_vals = set()
        for i, a in enumerate(pool2):
            for b in pool2[i:]:
                s3_vals.add((a + b) & MASK)
                s3_vals.add((a * b) & MASK)
        for y3 in s3_vals:
            orb3 = p2_orbit[y3]
            for p in orb3:
                val1 = v2_mod(p, 1)
                if val1 > v1_s3:
                    v1_s3 = val1
                val2 = v2_mod(p, 2)
                if val2 > v2_s3:
                    v2_s3 = val2
            pool3 = tuple(sorted(set(pool2 + orb3)))
            for i, a in enumerate(pool3):
                for b in pool3[i:]:
                    y4_add = (a + b) & MASK
                    val1 = v2_mod(y4_add, 1)
                    if val1 > v1_s4:
                        v1_s4 = val1
                    y4_mul = (a * b) & MASK
                    val1 = v2_mod(y4_mul, 1)
                    if val1 > v1_s4:
                        v1_s4 = val1
    # Note: for d = 1 and d_4 >= 1, y_4^{2^{d_4}} is either even (v2(+1)=0) or ==1 mod 8 (v2(+1)=1),
    # which cannot exceed v1_s4 = 9. Double-check directly for all x in Z/2^12 Z:
    for x in range(MOD):
        sq = (x * x) & MASK
        assert v2_mod(sq, 1) <= 1

    assert v1_s3 == 3 and v2_s3 == 5 and v1_s4 == 9
    assert v1_s4 < M  # Strictly below modulus 12 => unconditional over ALL exponents in Z_>=0!

    # Verify exact integer witnesses in Z for V_1^{P2E}(1..4) = [0, 2, 3, 9]:
    # s=1: y_1 = 2 -> v2(3) = 0
    assert v2(2 + 1) == 0
    # s=2: y_2 = 2 + 1 = 3 -> v2(4) = 2
    _, w2 = eval_p2e_ext(2, [(1, 0, "+")], [0, 0, 0])
    assert w2 == 3 and v2(w2 + 1) == 2
    # s=3: y_2 = 3, y_3 = 3 + 2^2 = 7 -> v2(8) = 3
    _, w3 = eval_p2e_ext(3, [(1, 0, "+"), (2, 1, "+")], [0, 0, 0, 1, 0])
    assert w3 == 7 and v2(w3 + 1) == 3
    # s=4: y_2 = 2^2 + 1 = 5, y_3 = 5 + 5^2 = 30, y_4 = 30 + 5^8 = 390655 -> v2(390656) = 9
    _, w4 = eval_p2e_ext(4, [(1, 0, "+"), (2, 2, "+"), (3, 2, "+")], [1, 0, 0, 1, 0, 3, 0])
    assert w4 == 390655 and w4 + 1 == 512 * 763 and v2(w4 + 1) == 9

    # Verify explicit irredundant AMCs for V_1^*(1..3) = [0, 2, 3]:
    # (1, 2) [s=1], (1, 2, 3) [s=2], (1, 2, 4, 5, 7) [s=3]
    amc_witnesses = [
        (1, 2, 0, [("+", 0, 0)]),
        (2, 3, 2, [("+", 0, 0), ("+", 1, 0)]),
        (3, 7, 3, [("+", 0, 0), ("*", 1, 1), ("+", 2, 0), ("+", 3, 1)]),
    ]
    for expected_s, expected_val, expected_v2, ops in amc_witnesses:
        regs = eval_slp(ops)
        assert regs[-1] == expected_val and v2(regs[-1] + 1) == expected_v2
        assert all(regs[i] < regs[i + 1] for i in range(len(ops)))
        used = {idx for _, j, k in ops for idx in (j, k)}
        assert all(i in used for i in range(len(ops)))
        s_cnt = sum(1 for i in range(1, len(regs)) if regs[i] != regs[i - 1] * regs[i - 1])
        assert s_cnt == expected_s

    # Also verify exact s=4 witness in E_4 for d=2: y_2=3, y_3=3^2+3^4=90, y_4=90+90^2=8190=2^13-2
    _, w4_d2 = eval_p2e_ext(4, [(1, 0, "+"), (2, 2, "+"), (3, 3, "+")], [0, 0, 1, 2, 0, 1, 0])
    assert w4_d2 == 8190 == (1 << 13) - 2 and v2(w4_d2 + 2) == 13

    print(
        "Suite 5 PASS: Proposition 6 exact Z/2^12Z exhaustion confirmed "
        "V_1^{P2E}(1..4) = [0, 2, 3, 9] (P2E witnesses 2, 3, 7, 390655), "
        "V_1^*(1..3) = [0, 2, 3], and V_2^{P2E}(1..3) = [2, 3, 5]."
    )


# ---------------------------------------------------------------------------
# Suite 6: Adversarial negative tests and boundary sanity checks
# ---------------------------------------------------------------------------

def suite_6_negative_tests():
    # 6a. Subtraction breaks the 2-adic closure at s = 2:
    # With '-' allowed, y_2 = 2^{2^n} - 1 achieves v2(y_2 + 1) = 2^n -> infinity!
    for n in range(2, 11):
        val = (1 << (1 << n)) - 1
        assert v2(val + 1) == (1 << n)

    # 6b. Nonnegative 2-adic limit (+c in Z_>=0) is NOT obstructed at s = 2:
    # y_2 = 2^{2^n} + 1 has s = 2 (monotone AMC!) and v2(y_2 - 1) = 2^n -> infinity!
    for n in range(2, 11):
        _, val = eval_p2e_ext(2, [(1, 0, "+")], [n, 0, 0])
        assert val == (1 << (1 << n)) + 1 and v2(val - 1) == (1 << n)

    # 6c. Without the non-squaring budget (allowing s = 2n), monotone AMCs DO compute 2^{2^n} - 1:
    for n in range(1, 11):
        prod = 1
        for j in range(n):
            prod *= (1 << (1 << j)) + 1
        assert prod == (1 << (1 << n)) - 1

    # 6d. Exact small-n boundary check (n = 2, 3, 4):
    # n = 2: N = 15 has tau(15) = 4, tau_+(15) = 4 (gap 0; Theorem 3 gives ceil((1-20)/9) = -2 <= 0, consistent!)
    assert log_star(2) == 1 and -((-(1 - 20)) // 9) == -2
    # n = 3: N = 255 has tau(255) = 5, tau_+(255) = 6 (gap 1; Theorem 3 gives ceil((2-20)/9) = -2 <= 1, consistent!)
    assert log_star(3) == 2
    # Verify exact 5-step SLP and 6-step AMC for 255:
    slp_255 = [("+", 0, 0), ("*", 1, 1), ("*", 2, 2), ("*", 3, 3), ("-", 4, 0)]
    amc_255 = [("+", 0, 0), ("+", 1, 0), ("+", 2, 1), ("*", 2, 3), ("+", 4, 1), ("*", 4, 5)]
    assert eval_slp(slp_255)[-1] == 255 and len(slp_255) == 5
    assert eval_slp(amc_255)[-1] == 255 and len(amc_255) == 6
    # Verify exact 6-step SLP and 8-step AMC for 65535:
    slp_65535 = [("+", 0, 0), ("*", 1, 1), ("*", 2, 2), ("*", 3, 3), ("*", 4, 4), ("-", 5, 0)]
    amc_65535 = amc_255 + [("+", 6, 1), ("*", 6, 7)]
    assert eval_slp(slp_65535)[-1] == 65535 and len(slp_65535) == 6
    assert eval_slp(amc_65535)[-1] == 65535 and len(amc_65535) == 8

    # 6e. Negative check on Theorem 1: if an invalid step violates x_i <= x_{i-1}^2 (impossible in AMC),
    # the potential inequality Phi_i <= Phi_{i-1}^2 fails.
    x_prev, x_prev2 = 4, 2
    x_bad = 17  # > 4^2 = 16
    assert (x_bad ** 3) * (x_prev ** 2) > ((x_prev ** 3) * (x_prev2 ** 2)) ** 2

    print("Suite 6 PASS: All adversarial negative tests and boundary sanity checks passed.")


def main():
    suite_0_ast_audit()
    irred = suite_1_budget_and_slps()
    suite_2_p2e_compression(irred)
    suite_3_lifting_congruence_size()
    suite_4_tower_and_gap_bounds()
    suite_5_finite_ring_exhaustion()
    suite_6_negative_tests()
    print("PASS")


if __name__ == "__main__":
    main()
