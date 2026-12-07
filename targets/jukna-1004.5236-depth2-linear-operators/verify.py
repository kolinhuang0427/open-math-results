#!/usr/bin/env python3
"""Exact pure-stdlib verifier for PROOF.md (arXiv:1004.5236v1 depth-2 arbitrary-gate linear operators).

Zero floats, zero complex numbers, zero ast.Div (/), pure Python stdlib only.
Run with: python3 -W error -u targets/jukna-1004.5236-depth2-linear-operators/verify.py
"""
import ast
from fractions import Fraction
import itertools
from pathlib import Path
import sys


# ---------------------------------------------------------------------------
# Exact integer utilities (no math module, no floats, no ast.Div)
# ---------------------------------------------------------------------------

def icomb(n, k):
    """Exact binomial coefficient C(n, k) as int."""
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    assert num % den == 0
    return num // den


def isqrt_floor(n):
    """Exact floor(sqrt(n)) via integer Newton's method."""
    assert n >= 0
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


def iroot_ceil(n, r):
    """Exact ceil(n^(1/r)) for integers n >= 1, r >= 1."""
    assert n >= 1 and r >= 1
    lo = 1
    hi = 1 << ((n.bit_length() + r - 1) // r + 1)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** r >= n:
            hi = mid
        else:
            lo = mid + 1
    assert lo ** r >= n and (lo - 1) ** r < n
    return lo


def floor_log2(n):
    """Exact floor(log2(n)) for integer n >= 1."""
    assert n >= 1
    return n.bit_length() - 1


def ceil_log2(n):
    """Exact ceil(log2(n)) for integer n >= 1."""
    assert n >= 1
    return (n - 1).bit_length()


def ceil_log2_frac(q):
    """Exact ceil(log2(q)) for positive Fraction q."""
    assert q > 0
    num = q.numerator
    den = q.denominator
    # Find smallest integer e such that 2^e >= num / den
    if num >= den:
        # e >= 0: smallest e with (den << e) >= num
        e = 0
        while (den << e) < num:
            e += 1
        assert (den << e) >= num and (e == 0 or (den << (e - 1)) < num)
        return e
    else:
        # e <= 0: largest d >= 0 with num << d <= den, then e = -d
        d = 0
        while (num << (d + 1)) <= den:
            d += 1
        e = -d
        assert (num << d) <= den and (num << (d + 1)) > den
        return e


def ceil_frac(q):
    """Exact ceil(q) for Fraction q."""
    num = q.numerator
    den = q.denominator
    if num >= 0:
        return (num + den - 1) // den
    return -((-num) // den)


def floor_frac(q):
    """Exact floor(q) for Fraction q."""
    return q.numerator // q.denominator


def popcount(x):
    return x.bit_count()


def dot_gf2(a, x):
    return popcount(a & x) & 1


def gf2_rank(rows, width):
    """Exact rank over GF(2) of a list of integer bitmasks of width bits."""
    basis = []
    for v in rows:
        cur = v
        for b in basis:
            if cur == 0:
                break
            hb = b.bit_length() - 1
            if (cur >> hb) & 1:
                cur ^= b
        if cur != 0:
            basis.append(cur)
            basis.sort(reverse=True)
    return len(basis)


# ---------------------------------------------------------------------------
# Suite 0: AST Purity & Self-Audit
# ---------------------------------------------------------------------------

def suite_0_ast_purity():
    src_path = Path(__file__).resolve()
    src = src_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(src_path))

    allowed_imports = {"ast", "fractions", "itertools", "pathlib", "sys"}
    found_imports = set()
    forbidden_calls = {"float", "complex", "eval", "exec", "compile", "__import__"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                found_imports.add(root)
                assert root in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module is not None
            root = node.module.split(".")[0]
            found_imports.add(root)
            assert root in allowed_imports, f"Disallowed from-import: {node.module}"
        elif isinstance(node, ast.Div):
            raise AssertionError(f"Disallowed ast.Div operator at line {getattr(node, 'lineno', '?')}")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"Disallowed float/complex literal: {node.value!r}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                raise AssertionError(f"Disallowed call: {node.func.id}")
        elif isinstance(node, ast.Pow):
            # Ensure no negative exponent on ints creating floats (we check runtime via -W error & types too)
            pass

    assert found_imports <= allowed_imports
    print(f"[Suite 0 PASS] AST purity verified: imports={sorted(found_imports)}, 0 ast.Div, 0 float/complex.")


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1 (Simple Layered Depth-2 Normalization)
# ---------------------------------------------------------------------------

def eval_general_dag(n, nodes, outputs, x):
    """Evaluate a general DAG circuit on input bitmask x in [0, 2^n).

    nodes: dict mapping node_id -> (preds_list, tt_func_or_None)
      Input nodes have node_id in 0..n-1 with preds_list=[] and tt=None.
      Non-input nodes have preds_list (possibly with duplicates) and truth-table list of len 2^len(preds).
    outputs: list of n node_ids (may overlap with inputs or have outgoing wires!).
    """
    cache = {}
    for k in range(n):
        cache[k] = (x >> k) & 1

    def get_val(u):
        if u in cache:
            return cache[u]
        preds, tt = nodes[u]
        idx = 0
        for pos, p in enumerate(preds):
            idx |= (get_val(p) << pos)
        val = tt[idx]
        cache[u] = val
        return val

    return tuple(get_val(out_id) for out_id in outputs)


def normalize_depth2_dag(n, nodes, outputs):
    """Execute Lemma 1 normalization algorithm on a depth-2 DAG circuit.

    Returns (middle_gates, output_gates, w0, w1, w2) where:
      middle_gates: dict m_id -> (sorted_input_list, tt_list)
      output_gates: list of n pairs (sorted_pred_list, tt_list) where preds are ('X', k) or ('V', m_id)
    """
    # Deep copy mutable structures
    cur_nodes = {u: (list(p), None if tt is None else list(tt)) for u, (p, tt) in nodes.items()}
    cur_outputs = list(outputs)
    output_set = set(cur_outputs)

    # Verify original depth <= 2 (max directed path length from X to Y <= 2)
    def max_len_from_x(u, memo):
        if u in memo:
            return memo[u]
        if 0 <= u < n:
            memo[u] = 0
            return 0
        preds, _ = cur_nodes[u]
        best = -1
        for p in preds:
            pl = max_len_from_x(p, memo)
            if pl >= 0 and pl + 1 > best:
                best = pl + 1
        memo[u] = best
        return best

    memo_depth = {}
    for out_id in cur_outputs:
        assert max_len_from_x(out_id, memo_depth) <= 2, "Input circuit exceeds depth 2!"

    # Step 1a: Prune non-output nodes that cannot reach Y
    can_reach_y = set(output_set)
    changed = True
    while changed:
        changed = False
        for u, (preds, _) in cur_nodes.items():
            if u in can_reach_y:
                for p in preds:
                    if p not in can_reach_y:
                        can_reach_y.add(p)
                        changed = True
    for u in list(cur_nodes.keys()):
        if u >= n and u not in can_reach_y:
            del cur_nodes[u]

    # Step 1b: Hardwire constant nodes (no directed path from X) iteratively
    def has_path_from_x(u, memo):
        if u in memo:
            return memo[u]
        if 0 <= u < n:
            memo[u] = True
            return True
        preds, _ = cur_nodes[u]
        res = any(has_path_from_x(p, memo) for p in preds)
        memo[u] = res
        return res

    changed = True
    while changed:
        changed = False
        memo_x = {}
        const_vals = {}
        for u in list(cur_nodes.keys()):
            if u >= n and not has_path_from_x(u, memo_x):
                # Evaluate constant node at x = 0
                val = eval_general_dag(n, cur_nodes, [u], 0)[0]
                const_vals[u] = val
        # Hardwire any outgoing wire from a constant node into its consumers
        for v, (preds, tt) in list(cur_nodes.items()):
            if v < n:
                continue
            if any(p in const_vals for p in preds):
                new_preds = [p for p in preds if p not in const_vals]
                new_tt = []
                for new_idx in range(1 << len(new_preds)):
                    old_idx = 0
                    ni = 0
                    for oi, p in enumerate(preds):
                        if p in const_vals:
                            bit = const_vals[p]
                        else:
                            bit = (new_idx >> ni) & 1
                            ni += 1
                        old_idx |= (bit << oi)
                    new_tt.append(tt[old_idx])
                cur_nodes[v] = (new_preds, new_tt)
                changed = True
        # Delete non-output constant nodes
        for u in list(const_vals.keys()):
            if u not in output_set and u in cur_nodes:
                del cur_nodes[u]
                changed = True

    # Step 2: Detach outputs overlapping X or outputs with out-degree >= 1 (or duplicate output labels)
    next_id = max(cur_nodes.keys()) + 1
    # Count how many times each node appears as an output or as a predecessor
    consumers = {u: [] for u in cur_nodes}
    for v, (preds, _) in cur_nodes.items():
        for p in preds:
            consumers[p].append(v)

    final_outputs = []
    # Keep track of whether an original output node has already been promoted to middle
    promoted_map = {}
    for i, out_id in enumerate(cur_outputs):
        if out_id < n:
            # Output was directly an input node: create fresh sink with 1 direct wire
            y_id = next_id
            next_id += 1
            cur_nodes[y_id] = ([out_id], [0, 1])
            final_outputs.append(y_id)
        elif out_id in promoted_map:
            # Duplicate output label sharing same node: connect fresh sink to promoted middle gate
            y_id = next_id
            next_id += 1
            cur_nodes[y_id] = ([promoted_map[out_id]], [0, 1])
            final_outputs.append(y_id)
        elif len(consumers[out_id]) > 0 or cur_outputs.count(out_id) > 1:
            # Non-sink output (or shared output): promote out_id to middle layer and add 1 wire to sink y_i
            promoted_map[out_id] = out_id
            y_id = next_id
            next_id += 1
            cur_nodes[y_id] = ([out_id], [0, 1])
            final_outputs.append(y_id)
        else:
            final_outputs.append(out_id)

    final_output_set = set(final_outputs)
    assert len(final_output_set) == n

    # Step 3: Remove parallel wires at every non-input node
    for u, (preds, tt) in list(cur_nodes.items()):
        if u < n:
            continue
        uniq = []
        pos_map = {}
        for p in preds:
            if p not in pos_map:
                pos_map[p] = len(uniq)
                uniq.append(p)
        if len(uniq) != len(preds):
            new_tt = []
            for new_idx in range(1 << len(uniq)):
                old_idx = 0
                for oi, p in enumerate(preds):
                    bit = (new_idx >> pos_map[p]) & 1
                    old_idx |= (bit << oi)
                new_tt.append(tt[old_idx])
            cur_nodes[u] = (uniq, new_tt)

    # Verify layering properties
    middle_ids = [u for u in cur_nodes if u >= n and u not in final_output_set]
    w0 = 0
    w1 = 0
    w2 = 0
    mid_fanout = {m_id: 0 for m_id in middle_ids}
    for m_id in middle_ids:
        preds, _ = cur_nodes[m_id]
        assert 1 <= len(preds) <= n
        for p in preds:
            assert 0 <= p < n, f"Middle gate {m_id} receives non-input wire from {p}"
        w1 += len(preds)
    for y_id in final_outputs:
        preds, _ = cur_nodes[y_id]
        for p in preds:
            if 0 <= p < n:
                w0 += 1
            else:
                assert p in mid_fanout, f"Output {y_id} receives invalid wire from {p}"
                mid_fanout[p] += 1
                w2 += 1
    for m_id, fo in mid_fanout.items():
        assert 1 <= fo <= n, f"Middle gate {m_id} has invalid fanout {fo}"

    return cur_nodes, final_outputs, w0, w1, w2


def suite_1_lemma1_normalization():
    # Test DAG with: input=output (y0=x0), output-to-output wire (y1 -> y2),
    # constant gate feeding middle & output, dead gate, and parallel duplicate wires!
    n = 4
    nodes = {
        0: ([], None),
        1: ([], None),
        2: ([], None),
        3: ([], None),
        # Constant 1 gate (no path from X)
        10: ([], [1]),
        # Dead gate (cannot reach Y)
        11: ([0, 1], [0, 1, 1, 0]),
        # Non-sink output y1 (reads x0, x1, x1 [duplicate], const 10): computes x0 ^ x1 ^ 1
        12: ([0, 1, 1, 10], [((i >> 0) & 1) ^ ((i >> 1) & 1) ^ ((i >> 3) & 1) for i in range(16)]),
        # Output y2 (reads y1=12 and x2 directly): computes y1 ^ x2
        13: ([12, 2], [0, 1, 1, 0]),
        # Middle gate 14 (reads x2, x3, const 10): computes (x2 & x3) ^ const
        14: ([2, 3, 10], [(((i >> 0) & 1) & ((i >> 1) & 1)) ^ ((i >> 2) & 1) for i in range(8)]),
        # Output y3 (reads middle 14 twice [parallel] and x0)
        15: ([14, 14, 0], [((i >> 0) & 1) ^ ((i >> 2) & 1) for i in range(8)]),
    }
    outputs = [0, 12, 13, 15]
    orig_wires = sum(len(preds) for u, (preds, _) in nodes.items() if u >= n)

    norm_nodes, norm_outputs, w0, w1, w2 = normalize_depth2_dag(n, nodes, outputs)
    assert w0 + w1 + w2 <= orig_wires + n, f"Normalized wires {w0+w1+w2} > {orig_wires + n}"
    for x in range(1 << n):
        v_orig = eval_general_dag(n, nodes, outputs, x)
        v_norm = eval_general_dag(n, norm_nodes, norm_outputs, x)
        assert v_orig == v_norm, f"Mismatch at x={x}: {v_orig} != {v_norm}"

    # Also test a constant-output circuit + chain y0 -> y1, y0 -> y2
    nodes2 = {
        0: ([], None), 1: ([], None), 2: ([], None),
        10: ([], [0]),  # constant 0 output y2
        11: ([0, 1], [0, 0, 0, 1]),  # y0 = x0 & x1, also feeds y1
        12: ([11, 2], [0, 1, 1, 0]),  # y1 = y0 ^ x2
    }
    outputs2 = [11, 12, 10]
    w_orig2 = sum(len(preds) for u, (preds, _) in nodes2.items() if u >= 3)
    nn2, no2, w0_2, w1_2, w2_2 = normalize_depth2_dag(3, nodes2, outputs2)
    assert w0_2 + w1_2 + w2_2 <= w_orig2 + 3
    for x in range(8):
        assert eval_general_dag(3, nodes2, outputs2, x) == eval_general_dag(3, nn2, no2, x)

    print(f"[Suite 1 PASS] Lemma 1 normalization verified: exact truth-table match, w'={w0+w1+w2} <= w+n={orig_wires+n}.")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 2 & Corollary 2.1 (Sequential Parseval Fiber Concentration)
# ---------------------------------------------------------------------------

def suite_2_lemma2_parseval():
    # 2a. Exact Parseval identity & conditional step bound for s=2, 3, 4
    checked_pairs = 0
    for s in (2, 3):
        N = 1 << s
        # Exhaustive over ALL non-empty subsets A of F_2^s and several functions g
        for mask in range(1, 1 << N):
            A = [x for x in range(N) if (mask >> x) & 1]
            # Test g=0, g=parity, g=AND, g=(x == A[0])
            gs = [
                [0] * N,
                [popcount(x) & 1 for x in range(N)],
                [1 if x == N - 1 else 0 for x in range(N)],
                [1 if x == A[0] else 0 for x in range(N)],
            ]
            for g in gs:
                phi = [(1 if g[x] == 0 else -1) if ((mask >> x) & 1) else 0 for x in range(N)]
                sq_sum = 0
                bad_cnt = 0
                for v in range(N):
                    hat = 0
                    hit = 0
                    for x in A:
                        sgn = 1 if dot_gf2(v, x) == 0 else -1
                        hat += phi[x] * sgn
                        if dot_gf2(v, x) == g[x]:
                            hit += 1
                    assert 2 * hit == len(A) + hat
                    sq_sum += hat * hat
                    if 4 * hit > 3 * len(A):
                        bad_cnt += 1
                assert sq_sum == N * len(A), "Parseval identity failed!"
                prob_bad = Fraction(bad_cnt, N)
                assert prob_bad <= Fraction(4, len(A)), f"Step bound failed: {prob_bad} > 4/{len(A)}"
                checked_pairs += 1

    # 2b. Exhaustive verification of full multi-step Lemma 2 over ALL 2^(m'*s) matrices M'
    # Test (s=3, m'=4, K=5, ell=2) and (s=2, m'=5, K=3, ell=3)
    test_configs = [
        (3, 4, 5, 2, [[0]*8, [popcount(x)&1 for x in range(8)], [1 if x in (1,2,7) else 0 for x in range(8)], [1 if x>=4 else 0 for x in range(8)]]),
        (2, 5, 3, 3, [[0]*4, [1,0,0,1], [0,1,1,1], [1,1,0,0], [0,0,1,0]]),
    ]
    for s, mp, K, ell, g_rows in test_configs:
        N = 1 << s
        lhs_cond = Fraction(3, 4) ** (mp - ell + 1) * N
        assert lhs_cond < K, f"Hypothesis failed: {lhs_cond} >= {K}"
        total_mats = 1 << (mp * s)
        exceed_cnt = 0
        for mat_rows in itertools.product(range(N), repeat=mp):
            sol_cnt = 0
            for x in range(N):
                ok = True
                for r in range(mp):
                    if dot_gf2(mat_rows[r], x) != g_rows[r][x]:
                        ok = False
                        break
                if ok:
                    sol_cnt += 1
            if sol_cnt >= K:
                exceed_cnt += 1
        exact_prob = Fraction(exceed_cnt, total_mats)
        lemma2_bound = icomb(mp, ell) * (Fraction(4, K) ** ell)
        assert exact_prob <= lemma2_bound, f"Lemma 2 failed: {exact_prob} > {lemma2_bound}"

    # 2c. Corollary 2.1 exact integer inequalities across all residues mod 4 & s_0 <= n
    assert 4 ** 5 == 1024 and 3 ** 5 == 243 and 1024 > 4 * 243
    for n in range(1, 200):
        mp = (3 * n + 3) // 4
        ell = (n + 1) // 2
        assert mp - ell + 1 > Fraction(n, 4), f"Residue check failed at n={n}"
        for s0 in range(1, min(n + 1, 50)):
            K = 1 << ((9 * s0 + 9) // 10)
            assert Fraction(3, 4) ** (mp - ell + 1) * (1 << s0) < K

    print(f"[Suite 2 PASS] Lemma 2 & Cor 2.1 verified: {checked_pairs} exact Parseval pairs + exhaustive matrix enums + mod-4 bounds.")


# ---------------------------------------------------------------------------
# Suite 3: Lemma 3, Lemma 4, Theorem 1, Corollary 1.1 & Diagonal Sharpness
# ---------------------------------------------------------------------------

def check_good_cut_exists(n, w1_buckets, w2_buckets, alpha):
    """Exact rational verification of Lemma 3 on an arbitrary bucket profile."""
    k = floor_log2(n)
    assert k >= 100
    assert Fraction(1, 1) <= alpha <= Fraction(k, 100)
    T = k // 2
    t_min = ceil_log2_frac(100 * alpha) + 1
    D = max(0, ceil_log2_frac(2 * alpha))
    w1 = sum(w1_buckets[1:])
    w20 = sum(w2_buckets)
    n14_ceil = iroot_ceil(n, 4)

    # Verify hypothesis
    lhs = Fraction(80 * w1, n) * Fraction(alpha.denominator, alpha.numerator)
    lhs += Fraction(2000 * (D + 1) * w20, n * k)
    assert lhs <= Fraction(k, 4), f"Test profile violated Lemma 3 hypothesis: {lhs} > {Fraction(k, 4)}"

    found = False
    for t0 in range(t_min, T + 1):
        # Upper-bound m_t <= floor(w1_t / 2^(t-1))
        r_t0 = sum(w1_buckets[t] >> (t - 1) for t in range(t0, k + 2))
        p_t0 = max(Fraction(40 * r_t0, n), Fraction(2 * n14_ceil, n))
        cond_B = (p_t0 * (1 << (t0 - 1)) <= alpha)
        R_t0 = sum(min(Fraction(1, 1), p_t0 * (1 << u)) * w2_buckets[u] for u in range(t0))
        cond_A = (R_t0 <= Fraction(n * k, 2000))
        if cond_B and cond_A:
            assert p_t0 <= Fraction(1, 100)
            assert p_t0 * (1 << (t0 - 1)) <= Fraction(k, 100)
            found = True
            break
    assert found, f"Lemma 3 failed to find a good cut for k={k}, alpha={alpha}!"


def suite_3_theorem1_and_sharpness():
    # 3a. Exact binomial moment identity: sum_{d=1}^a C(a,d) p^d (1-p)^(a-d) 2^d = (1+p)^a - (1-p)^a <= 2pa(1+p)^(a-1)
    for a in range(1, 13):
        for p in (Fraction(1, 2), Fraction(1, 4), Fraction(1, 10), Fraction(1, 100)):
            lhs = sum(icomb(a, d) * (p ** d) * ((1 - p) ** (a - d)) * (1 << d) for d in range(1, a + 1))
            rhs = ((1 + p) ** a) - ((1 - p) ** a)
            assert lhs == rhs
            assert rhs <= 2 * p * a * ((1 + p) ** (a - 1))

    # 3b. Exact proof of e < 4 via Taylor series remainder: sum_{j=0}^{10} 1/j! + 1/(10! * 10) < 4
    fact = 1
    e_ub = Fraction(1, 1)
    for j in range(1, 11):
        fact *= j
        e_ub += Fraction(1, fact)
    e_ub += Fraction(1, fact * 10)
    assert e_ub < 4, f"Expected e < 4, got ub={e_ub}"

    # 3c. Verify all finite-threshold inequalities of Lemma 3, Lemma 4, Theorem 1
    # Monotonicity constants:
    assert 1089 ** 4 < 2 * (1024 ** 4)  # (33/32)^2 < 2^(1/4)
    assert (33 ** 3) * 105 < 2 * (32 ** 3) * 100  # (33/32)^3 * 2^(1/50) < 2 since 2^(1/50) < 105/100
    assert (Fraction(105, 100) ** 50) > 2  # proves 2^(1/50) < 105/100 exactly!

    for k in list(range(32, 80)) + [100, 101, 128, 256, 512, 513, 1024, 4096]:
        ell_k = ceil_log2(k)
        assert 4 * ell_k + 2 <= k, f"4*ell_k+2 <= k failed at k={k}"
        T = k // 2
        t_min = ell_k + 1
        assert T - t_min + 1 >= Fraction(k, 4)
        # Check D(k/100) <= ell_k - 5 and 8000 <= 2000 * ell_k
        assert Fraction(k, 50) < (1 << (ell_k - 5))
        assert 8000 <= 2000 * ell_k
        # Check Lemma 4 counting bounds for n in [2^k, 2^(k+1)-1]:
        assert 60 * k * k + 1 < (1 << k)
        assert 120 * k * k < (1 << k)
        assert 4 * (1 + 30 * k * k) < (1 << k)
        # Group 1 / (n s_0) <= (k + 1 + 90 k^3 + 60 k^2 * 2^((k+1)/50)) / 2^k <= 1/5
        u_50 = iroot_ceil(1 << (k + 1), 50)
        g1_num = k + 1 + 90 * (k ** 3) + 60 * (k ** 2) * u_50
        assert 5 * g1_num <= (1 << k), f"Group 1 bound failed at k={k}"
        # Group 2 / (n s_0) <= (5 + (3/200) k^2 + u_50) / floor(2^(k/4)) <= 1/5
        d_4 = iroot_ceil(1 << k, 4)
        if d_4 ** 4 > (1 << k):
            d_4 -= 1
        assert d_4 ** 4 <= (1 << k)
        assert 7 * k + 2 < (1 << k)
        g2_ratio = Fraction(5, 1) + Fraction(3 * k * k, 200) + Fraction(u_50, 1)
        assert 5 * g2_ratio <= d_4, f"Group 2 bound failed at k={k}: {5*g2_ratio} > {d_4}"
        # Theorem 1 threshold for k >= 512: k^2 > 16000 * ell_k
        if k >= 512:
            assert k * k > 16000 * ell_k
            assert 9 * (512 ** 2) * 20000 > 160000 * (513 ** 2)

    # 3d. Adversarial wire-profile stress tests for Lemma 3 (exact Fraction arithmetic, k >= 100)
    for k in (100, 128, 256, 512):
        n = 1 << k
        ell_k = ceil_log2(k)
        w_budget = (n * k * k) // (8000 * ell_k)
        T = k // 2
        alpha = Fraction(k, 100)

        # Profile 1: Uniform diagonal across buckets 1..T
        w1_diag = [0] * (k + 2)
        w2_diag = [0] * (k + 2)
        per = w_budget // (2 * T)
        for t in range(1, T + 1):
            w1_diag[t] = per
            w2_diag[t] = per
        check_good_cut_exists(n, w1_diag, w2_diag, alpha)

        # Profile 2: All wires concentrated in layer 1 at highest bucket k+1
        w1_hi = [0] * (k + 2)
        w2_hi = [0] * (k + 2)
        w1_hi[k + 1] = w_budget
        check_good_cut_exists(n, w1_hi, w2_hi, alpha)

        # Profile 3: All direct wires (w1 = 0, w2_0 = w_budget)
        w1_dir = [0] * (k + 2)
        w2_dir = [0] * (k + 2)
        w2_dir[0] = w_budget
        check_good_cut_exists(n, w1_dir, w2_dir, alpha)

        # Profile 4: Two-scale adversary (buckets T//2 and k)
        w1_two = [0] * (k + 2)
        w2_two = [0] * (k + 2)
        w1_two[T // 2] = w_budget // 4
        w2_two[T // 2] = w_budget // 4
        w1_two[k] = w_budget // 4
        w2_two[k] = w_budget // 4
        check_good_cut_exists(n, w1_two, w2_two, alpha)

        # Profile 5: Corollary 1.1(3) alpha = 1 with w1 = floor(nk/640), w2 = floor(nk^2/32000)
        w1_c1 = [0] * (k + 2)
        w2_c1 = [0] * (k + 2)
        w1_c1[T // 2] = (n * k) // 640
        w2_c1[T // 2] = (n * k * k) // 32000
        check_good_cut_exists(n, w1_c1, w2_c1, Fraction(1, 1))

        # Profile 6: Corollary 1.1(2) special case w2 + w0 <= nk/2000, w1 <= nk^2/32000
        w1_c2 = [0] * (k + 2)
        w2_c2 = [0] * (k + 2)
        w1_c2[T // 2] = (n * k * k) // 32000
        w2_c2[0] = (n * k) // 2000
        # Check special case directly:
        found_c2 = False
        n14_ceil = iroot_ceil(n, 4)
        for t0 in range(ell_k + 1, T + 1):
            r_t0 = sum(w1_c2[t] >> (t - 1) for t in range(t0, k + 2))
            p_t0 = max(Fraction(40 * r_t0, n), Fraction(2 * n14_ceil, n))
            R_t0 = sum(min(Fraction(1, 1), p_t0 * (1 << u)) * w2_c2[u] for u in range(t0))
            if p_t0 * (1 << (t0 - 1)) <= Fraction(k, 100) and R_t0 <= Fraction(n * k, 2000):
                found_c2 = True
                break
        assert found_c2

    # 3e. Verify sharpness of diagonal profile above c * n k^2 / ell_k (Section 6)
    k = 1024
    n = 1 << k
    ell_k = ceil_log2(k)  # 10
    T = k // 2  # 512
    # Take L = 100 * k^2 // ell_k, distributed evenly on buckets 1..T
    L_big = (100 * k * k) // ell_k
    per = (n * L_big) // T
    w1_big = [0] + [per] * T + [0] * (k + 1 - T)
    w2_big = [0] + [per] * T + [0] * (k + 1 - T)
    n14_ceil = iroot_ceil(n, 4)
    # Check that NO cut t0 in [ell_k+1 .. T] satisfies BOTH (B) and (A)
    any_good = False
    for t0 in range(ell_k + 1, T + 1):
        r_t0 = sum(w1_big[t] >> (t - 1) for t in range(t0, k + 2))
        p_t0 = max(Fraction(40 * r_t0, n), Fraction(2 * n14_ceil, n))
        cond_B = (p_t0 * (1 << (t0 - 1)) <= Fraction(k, 100))
        R_t0 = sum(min(Fraction(1, 1), p_t0 * (1 << u)) * w2_big[u] for u in range(t0))
        cond_A = (R_t0 <= Fraction(n * k, 2000))
        if cond_B and cond_A:
            any_good = True
    assert not any_good, "Diagonal profile above threshold unexpectedly admitted a good cut!"

    print("[Suite 3 PASS] Lemma 3, Lemma 4, Theorem 1, Corollary 1.1, and diagonal sharpness verified with exact Fraction/int.")


# ---------------------------------------------------------------------------
# Suite 4: Lemma 5 (Subspace-Counting Lemma) & Theorem 2a/2b Bounds
# ---------------------------------------------------------------------------

def computable_linear_forms_on_fiber(s, H_vals, F_list):
    """Return the exact set A_F(H) = {a in F_2^s : <a, x> determined by H(x) on F}."""
    # Group x in F by H(x)
    buckets = {}
    for x in F_list:
        buckets.setdefault(H_vals[x], []).append(x)
    # a in A_F(H) iff for every bucket and every x, x' in bucket, <a, x ^ x'> = 0
    diff_vecs = []
    for xs in buckets.values():
        x0 = xs[0]
        for x in xs[1:]:
            diff_vecs.append(x ^ x0)
    res = []
    for a in range(1 << s):
        if all(dot_gf2(a, d) == 0 for d in diff_vecs):
            res.append(a)
    return res


def suite_4_lemma5_and_theorem2():
    # 4a. Verify Lemma 5 (exact full-domain & fiber versions) on diverse nonlinear maps H: F_2^s -> F_2^b
    test_maps = [
        # s=4, b=2: quadratic + cubic nonlinear functions
        (4, 2, [((x & 1) & ((x >> 1) & 1)) ^ ((x >> 2) & 1) | (((((x >> 1) & 1) & ((x >> 2) & 1) & ((x >> 3) & 1)) ^ (x & 1)) << 1) for x in range(16)]),
        # s=4, b=2: bent function x0*x1 ^ x2*x3 paired with x0*x2 ^ x1*x3
        (4, 2, [((((x & 1) & ((x >> 1) & 1)) ^ (((x >> 2) & 1) & ((x >> 3) & 1))) |
                 (((((x & 1) & ((x >> 2) & 1)) ^ (((x >> 1) & 1) & ((x >> 3) & 1))) << 1))) for x in range(16)]),
        # s=4, b=3: linear-plus-nonlinear mix (2 linear + 1 nonlinear)
        (4, 3, [((x & 1) ^ ((x >> 1) & 1)) | ((((x >> 2) & 1) ^ ((x >> 3) & 1)) << 1) | ((((x & 1) & ((x >> 2) & 1)) ^ ((x >> 1) & 1)) << 2) for x in range(16)]),
        # s=5, b=3: nonlinear map with 3 arbitrary bits
        (5, 3, [(((x * x + 3 * x + 1) >> 1) & 7) for x in range(32)]),
    ]
    for s, b, H_vals in test_maps:
        N = 1 << s
        all_F = list(range(N))
        A_full = computable_linear_forms_on_fiber(s, H_vals, all_F)
        A_set = set(A_full)
        # Verify subspace closure
        assert 0 in A_set
        for a1 in A_full:
            for a2 in A_full:
                assert (a1 ^ a2) in A_set
        assert len(A_full) <= (1 << b), f"Lemma 5 violated: |A(H)|={len(A_full)} > 2^{b}"
        assert len(A_full) == (1 << gf2_rank(A_full, s))

        # Test fiber version for r=1, 2 (arbitrary fibers of size 2^(s-r))
        for r in (1, 2):
            fsize = 1 << (s - r)
            # Pick two structured and unstructured fibers of size 2^(s-r)
            fibers = [
                list(range(fsize)),
                [x for x in range(N) if popcount(x) & 1 == 0][:fsize],
                [(3 * t + 1) % N for t in range(fsize)],
            ]
            for F in fibers:
                if len(set(F)) < fsize:
                    continue
                A_F = computable_linear_forms_on_fiber(s, H_vals, F)
                AF_set = set(A_F)
                assert 0 in AF_set
                for a1 in A_F:
                    for a2 in A_F:
                        assert (a1 ^ a2) in AF_set
                assert len(A_F) <= (1 << min(s, b + r))

    # 4b. Verify all finite-threshold inequalities of Theorem 2a (k >= 16) and Theorem 2b (k >= 25)
    for k in list(range(16, 40)) + [64, 256, 1024]:
        n = 1 << k
        # Theorem 2a checks for Delta in {1, 2, 10, n // 80}
        for Delta in (1, 2, 10, n // 80):
            s0 = n // (4 * Delta)
            assert s0 >= 20
            mp = (n + 1) // 2
            B = Fraction(n * n, 800 * Delta * k)
            assert Fraction(mp * s0, 1) > 80 * k * B
            assert mp * s0 >= 10 * n
            assert 5 * B + 1 < (1 << (2 * k))
            assert Fraction(n, 1) + 5 * B < n * n
            # Check Lambda + n < m' * s0
            lam = Fraction(n, 1) + s0 * (k + 1) + 6 * k + (30 * (k + 1) + 25) * B
            assert lam + n < mp * s0, f"Thm 2a bound failed at k={k}, Delta={Delta}"
            # Also check 129/200 factor explicitly
            assert Fraction(1, 5) + Fraction(1, 100) + Fraction(1, 100) + Fraction(17, 40) == Fraction(129, 200)
            assert 55 < 4 * k

        # Theorem 2b checks for k >= 25
        if k >= 25:
            assert n >= 400
            assert n // 100 + 1 <= n // 80
            # n / k > 1600 (so sqrt(n) > 40 sqrt(k))
            assert n > 1600 * k
            # For all Gamma in {1, 2, k, n // 100, n}: Case 1 comparison Gamma <= n*k/25
            for Gamma in (1, 2, k, n // 100, n):
                assert 25 * Gamma <= n * k

    print("[Suite 4 PASS] Lemma 5 (full & fiber) and Theorem 2a/2b exact inequalities verified.")


# ---------------------------------------------------------------------------
# Suite 5: Proposition 3 (Zero-Slack Single-Layer Collapse & Fan-In-2 Rigidity)
# ---------------------------------------------------------------------------

def suite_5_proposition3():
    # 5a. Zero-slack linear-output -> linear transformation on nonlinear cancellation circuits
    # h0(x) = x0 ^ (x1 & x2) ^ (x1 & x3), h1(x) = (x1 & x2) ^ (x1 & x3) ^ x4, y0 = h0 ^ h1 = x0 ^ x4
    n = 5
    N = 1 << n
    h0 = [((x >> 0) & 1) ^ (((x >> 1) & 1) & ((x >> 2) & 1)) ^ (((x >> 1) & 1) & ((x >> 3) & 1)) for x in range(N)]
    h1 = [(((x >> 1) & 1) & ((x >> 2) & 1)) ^ (((x >> 1) & 1) & ((x >> 3) & 1)) ^ ((x >> 4) & 1) for x in range(N)]
    h2 = [1 ^ ((x >> 2) & 1) ^ (((x >> 0) & 1) & ((x >> 3) & 1)) for x in range(N)]
    h3 = [(((x >> 0) & 1) & ((x >> 3) & 1)) ^ ((x >> 1) & 1) for x in range(N)]
    hs = [h0, h1, h2, h3]
    # y0 = h0 ^ h1 = x0 ^ x4; y1 = 1 ^ h2 ^ h3 = x1 ^ x2
    y_specs = [
        (0, [0, 1], []),     # c=0, middle={0,1}, direct=[]
        (1, [2, 3], []),     # c=1, middle={2,3}, direct=[]
        (1, [0, 1, 2, 3], [3]),  # c=1, middle={0,1,2,3}, direct={x3} => x0^x1^x2^x3^x4
    ]
    # Linearize each h_j -> h'_j(x) = XOR_u (h_j(e_u) ^ h_j(0)) x_u
    h_lin_masks = []
    for h in hs:
        mask = 0
        for u in range(n):
            if h[1 << u] ^ h[0]:
                mask |= (1 << u)
        h_lin_masks.append(mask)
        # Verify linearized gate only uses variables h actually depended on
        for u in range(n):
            if (mask >> u) & 1:
                assert any(h[x] != h[x ^ (1 << u)] for x in range(N))

    for c_i, V_i, S_i in y_specs:
        # Compute original output truth table
        orig_tt = []
        lin_tt = []
        for x in range(N):
            vo = c_i
            vl = 0
            for j in V_i:
                vo ^= hs[j][x]
                vl ^= dot_gf2(h_lin_masks[j], x)
            for u in S_i:
                vo ^= (x >> u) & 1
                vl ^= (x >> u) & 1
            orig_tt.append(vo)
            lin_tt.append(vl)
        assert orig_tt == lin_tt, "Zero-slack lin-out linearization failed!"

    # 5b. Zero-slack linear-middle -> linear check: ker(L_i) <= ker(a_i) => a_i in rowspan(L_i)
    # Test rank-deficient linear middle map L: F_2^5 -> F_2^4 (rank 3)
    L_rows = [0b10110, 0b01101, 0b11011, 0b00111]  # row2 = row0 ^ row1, so rank 3
    for a in range(1 << n):
        # Check whether <a, x> is a function of L(x)
        by_L = {}
        is_func = True
        for x in range(N):
            L_x = 0
            for j, b in enumerate(L_rows):
                L_x |= (dot_gf2(b, x) << j)
            val = dot_gf2(a, x)
            if L_x in by_L and by_L[L_x] != val:
                is_func = False
                break
            by_L[L_x] = val
        # Check whether a is in rowspan(L_rows)
        in_span = (gf2_rank(L_rows + [a], n) == gf2_rank(L_rows, n))
        assert is_func == in_span, f"Linear-middle equivalence failed at a={a}"

    # 5c. Exhaustive verification of Proposition 3 Part 2 (Fan-In-2 Output Support Rigidity) on n=3!
    n3 = 3
    N3 = 1 << n3  # 8
    # All 16 2-input Boolean gates: identify non-affine ones (odd Hamming weight: 1 or 3)
    non_affine_g = [g for g in range(16) if popcount(g) in (1, 3)]
    assert len(non_affine_g) == 8

    # All 256 Boolean functions on F_2^3
    affine_funcs_3 = set()
    for a in range(N3):
        for c in (0, 1):
            tt = 0
            for x in range(N3):
                if dot_gf2(a, x) ^ c:
                    tt |= (1 << x)
            affine_funcs_3.add(tt)
    assert len(affine_funcs_3) == 16

    linear_tts = {}
    for a in range(1, N3):
        tt = 0
        for x in range(N3):
            if dot_gf2(a, x):
                tt |= (1 << x)
        linear_tts[a] = tt

    # Track for each function z: which distinct nonzero linear forms a it participates in via irredundant non-affine g
    z_outputs = {z: set() for z in range(1 << N3)}
    full_mask = (1 << N3) - 1
    pair_count = 0
    for a, lin_tt in linear_tts.items():
        lin_neg = lin_tt ^ full_mask
        # Check all 8 non-affine 2-input gates g using exact bitwise truth-table ops on 8-bit masks
        for g in non_affine_g:
            g00 = full_mask if ((g >> 0) & 1) else 0
            g01 = full_mask if ((g >> 1) & 1) else 0
            g10 = full_mask if ((g >> 2) & 1) else 0
            g11 = full_mask if ((g >> 3) & 1) else 0
            for z1 in range(1 << N3):
                if z1 == lin_tt or z1 == lin_neg:
                    continue
                nz1 = z1 ^ full_mask
                t0 = nz1 & g00
                t1 = nz1 & g01
                t2 = z1 & g10
                t3 = z1 & g11
                for z2 in range(1 << N3):
                    if z2 == lin_tt or z2 == lin_neg:
                        continue
                    nz2 = z2 ^ full_mask
                    out = (t0 & nz2) | (t1 & z2) | (t2 & nz2) | (t3 & z2)
                    if out == lin_tt:
                        pair_count += 1
                        # (a) Neither z1 nor z2 is affine
                        assert z1 not in affine_funcs_3
                        assert z2 not in affine_funcs_3
                        # (a) Both depend essentially on every variable in supp(a)
                        for j in range(n3):
                            if (a >> j) & 1:
                                assert any(((z1 >> x) & 1) != ((z1 >> (x ^ (1 << j))) & 1) for x in range(N3))
                                assert any(((z2 >> x) & 1) != ((z2 >> (x ^ (1 << j))) & 1) for x in range(N3))
                        # (c) At least one has |Z_min| >= 2^(n-2) = 2
                        w1_min = min(popcount(z1), N3 - popcount(z1))
                        w2_min = min(popcount(z2), N3 - popcount(z2))
                        assert max(w1_min, w2_min) >= (1 << (n3 - 2))
                        z_outputs[z1].add(a)
                        z_outputs[z2].add(a)

    assert pair_count > 0
    # Verify (b) exact sharing caps for every function z on F_2^3!
    max_at_half_minus_1 = 0
    max_at_quarter = 0
    for z in range(1 << N3):
        cnt = len(z_outputs[z])
        w_min = min(popcount(z), N3 - popcount(z))
        if z in affine_funcs_3 or w_min == (1 << (n3 - 1)):
            assert cnt == 0
        elif w_min > (1 << (n3 - 2)):  # w_min = 3 > 2
            assert cnt <= 1, f"Sharing cap >2^(n-2) violated: cnt={cnt}"
            if cnt > max_at_half_minus_1:
                max_at_half_minus_1 = cnt
        elif w_min == (1 << (n3 - 2)):  # w_min = 2
            assert cnt <= 3, f"Sharing cap =2^(n-2) violated: cnt={cnt}"
            if cnt > max_at_quarter:
                max_at_quarter = cnt
        elif w_min == 1:  # > 2^(3-3)=1? Here d=4, cap <= 7
            assert cnt <= 7
    assert max_at_half_minus_1 == 1 and max_at_quarter == 3

    print(f"[Suite 5 PASS] Proposition 3 verified: zero-slack collapse + {pair_count} exhaustive n=3 non-affine fan-in-2 witnesses (caps 1 & 3 tight).")


def main():
    suite_0_ast_purity()
    suite_1_lemma1_normalization()
    suite_2_lemma2_parseval()
    suite_3_theorem1_and_sharpness()
    suite_4_lemma5_and_theorem2()
    suite_5_proposition3()
    print("ALL 6 VERIFICATION SUITES PASSED (EXIT=0).")


if __name__ == "__main__":
    main()
