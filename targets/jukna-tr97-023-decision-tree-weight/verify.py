#!/usr/bin/env python3
"""
Exact zero-float, zero-complex, zero-ast.Div verification suite for
targets/jukna-tr97-023-decision-tree-weight/PROOF.md:
Affirmative settlement of Jukna-Razborov-Savicky-Wegener (ECCC TR97-023 §4)
and Jukna (2012, Research Problem 14.33), plus Corollary 1 (constructive DNF-CNF
equivalence / counterexample finder) and Theorem 2 (m^{O(log m)} simulation of
Hitting formulas by tree-like resolution, answering arXiv:2302.06241v2 §4.1 L1265).

Pure Python stdlib only (ast, fractions.Fraction, pathlib.Path).
Enforces zero floats, zero complex numbers, and zero ast.Div ('/') via AST audit.
"""

import ast
from fractions import Fraction
from pathlib import Path


# ---------------------------------------------------------------------------
# [1/7] AST Self-Audit: strictly zero floats, zero complex, zero ast.Div
# ---------------------------------------------------------------------------
def check_1_ast_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_modules = {
        "math",
        "cmath",
        "numpy",
        "scipy",
        "decimal",
        "random",
        "statistics",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"Forbidden numeric literal at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div ('/') at line {getattr(node, 'lineno', '?')}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_modules:
                    raise AssertionError(f"Forbidden import at line {node.lineno}: {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden_modules:
                raise AssertionError(f"Forbidden import-from at line {node.lineno}: {node.module}")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            raise AssertionError(f"Forbidden builtin '{node.id}' at line {node.lineno}")
    print("[1/7] AST self-audit: PASS (0 floats, 0 complex, 0 ast.Div, pure stdlib)", flush=True)


# ---------------------------------------------------------------------------
# Exact integer helpers (gcd, lcm, certified log2 intervals, M-th root bounds)
# ---------------------------------------------------------------------------
def igcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def ilcm(a: int, b: int) -> int:
    return (a // igcd(a, b)) * b


def lcg_next(state: int) -> int:
    return (1103515245 * state + 12345) & 0x7FFFFFFF


def exact_log2_floor(k: int, scale: int) -> int:
    """
    Return exact integer L = floor(scale * log2(k)), certified by
      2^L <= k^scale < 2^(L + 1).
    Works for all integers k >= 1, scale >= 1.
    """
    assert k >= 1 and scale >= 1
    target = pow(k, scale)
    L = target.bit_length() - 1
    assert (1 << L) <= target < (1 << (L + 1))
    return L


def exact_ceil_inv_mth_root(Q: int, D: int, M: int) -> int:
    """
    Return the smallest integer P >= 0 such that Q^M <= P^M * D,
    certifying D^(-1/M) <= P / Q in pure integer arithmetic.
    """
    assert Q >= 1 and D >= 1 and M >= 1
    if D == 1:
        return Q
    qm = pow(Q, M)
    lo = 0
    hi = Q
    while lo < hi:
        mid = (lo + hi) >> 1
        if pow(mid, M) * D >= qm:
            hi = mid
        else:
            lo = mid + 1
    assert pow(lo, M) * D >= qm
    if lo > 0:
        assert pow(lo - 1, M) * D < qm
    return lo


def exact_strict_floor_inv_mth_root(Q: int, D: int, M: int) -> int:
    """
    Return the largest integer L >= 0 such that L^M * D < Q^M (strict),
    certifying L / Q < D^(-1/M) in pure integer arithmetic.
    """
    assert Q >= 1 and D >= 1 and M >= 1
    qm = pow(Q, M)
    lo = 0
    hi = Q
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if pow(mid, M) * D < qm:
            lo = mid
        else:
            hi = mid - 1
    assert pow(lo, M) * D < qm
    return lo


def certify_psi_bound(leaves: int, s: int, t: int, scale: int = 32) -> None:
    """
    Certify leaves <= Psi(s, t) <= 2^{2 * log2(s + t)^2} using exact integers.
    Since L_x / scale <= log2(x), certifying
      leaves^(scale^2) <= 2^(2 * L_{2s} * L_{2t})
    and (for N = s + t >= 2)
      leaves^(scale^2) <= 2^(2 * L_N^2)
    gives a 100% sound exact integer proof of Theorem 1's bounds.
    """
    if s == 0 or t == 0:
        assert leaves <= 1
        return
    L2s = exact_log2_floor(2 * s, scale)
    L2t = exact_log2_floor(2 * t, scale)
    LN = exact_log2_floor(s + t, scale)
    # Check AM-GM in exact integer log-floor form (up to scale): 4*s*t <= (s+t)^2
    assert 4 * s * t <= (s + t) * (s + t)
    # Use log2(leaves) <= ceil(scale^2 * log2(leaves)) / scale^2
    # Equivalent exact integer check: leaves^(scale^2) <= 2^(2 * L2s * L2t)
    # To keep integer sizes tiny, check via exact_log2_floor with small scale if needed:
    # Note: leaves <= 2^k iff (leaves - 1).bit_length() <= k (for leaves >= 1).
    # Even simpler: check leaves^scale <= 2^(floor(2 * L2s * L2t / scale))!
    exp_asym = (2 * L2s * L2t) // scale
    exp_sym = (2 * LN * LN) // scale
    lhs = pow(leaves, scale)
    assert lhs <= (1 << exp_asym), f"Asym bound failed: leaves={leaves}, s={s}, t={t}"
    assert lhs <= (1 << exp_sym), f"Sym bound failed: leaves={leaves}, N={s + t}"


def certify_hitting_bound(leaves: int, m: int, scale: int = 32) -> None:
    """Certify leaves <= Phi_H(m) = 2^{log2(2m)^2} (1 if m=1) in pure integers."""
    if m == 1:
        assert leaves <= 1
        return
    L2m = exact_log2_floor(2 * m, scale)
    exp_h = (L2m * L2m) // scale
    assert pow(leaves, scale) <= (1 << exp_h), f"Hitting bound failed: leaves={leaves}, m={m}"


# ---------------------------------------------------------------------------
# [2/7] Exact Rational/Integer Certification of Analytic & Algebraic Lemmas
# ---------------------------------------------------------------------------
def check_2_analytic_lemmas() -> None:
    # 2a. Verify 1 - z <= 2^{-z} on dense rational grid z = k/Q (Q = 64, k = 0..63):
    #     Equivalent exact integer inequality: (Q - k)^Q * 2^k <= Q^Q.
    Q_grid = 64
    for k in range(Q_grid):
        lhs = pow(Q_grid - k, Q_grid) * (1 << k)
        rhs = pow(Q_grid, Q_grid)
        assert lhs <= rhs, f"Failed 1 - z <= 2^(-z) at k={k}/{Q_grid}"

    # 2b. Verify 2 < sum_{j=0}^4 1/j! = 65/24 (elementary proof that e > 2).
    fact = 1
    e_lb = Fraction(0, 1)
    for j in range(5):
        if j > 0:
            fact *= j
        e_lb += Fraction(1, fact)
    assert e_lb == Fraction(65, 24) and e_lb > 2

    # 2c. Verify 2*m <= 2^m for all m = 2..200 (used in Theorem 2 / Hitting split lemma).
    for m in range(2, 201):
        assert 2 * m <= (1 << m)

    # 2d. Verify exact algebraic identity 2(ab - a'b') = (a - a')(b + b') + (b - b')(a + a')
    #     on rational tuples, and exact AM-GM (2s)(2t) <= (s + t)^2 on 1 <= s, t <= 100.
    for a_num in range(1, 7):
        for b_num in range(1, 7):
            a = Fraction(a_num, 3)
            b = Fraction(b_num, 3)
            ap = Fraction(a_num - 1, 3)
            bp = Fraction(b_num - 1, 3)
            assert 2 * (a * b - ap * bp) == (a - ap) * (b + bp) + (b - bp) * (a + ap)
    for s in range(1, 101):
        for t in range(1, 101):
            assert 4 * s * t <= (s + t) * (s + t)

    # 2e. Exhaustive certified rational-interval verification of Lemma 2:
    #     log2 Psi(s, t) - log2 Psi(s', t') >= q * log2(2s) + p * log2(2t)
    #     for all 1 <= s, t <= 20 and all 0 <= s' <= s, 0 <= t' <= t.
    B = 200
    log_lo = {k: exact_log2_floor(k, B) for k in range(1, 41)}  # L/B <= log2(k) < (L+1)/B
    checked_pairs = 0
    for s in range(1, 21):
        for t in range(1, 21):
            a_lo, a_hi = Fraction(log_lo[2 * s], B), Fraction(log_lo[2 * s] + 1, B)
            b_lo, b_hi = Fraction(log_lo[2 * t], B), Fraction(log_lo[2 * t] + 1, B)
            for sp in range(0, s + 1):
                for tp in range(0, t + 1):
                    checked_pairs += 1
                    if sp == s and tp == t:
                        continue
                    p = Fraction(s - sp, s)
                    q = Fraction(t - tp, t)
                    if sp == 0 or tp == 0:
                        # Case 1: exact proof q*a + p*b <= 2*a*b holds with strict margin
                        # whenever p + q < 2 or a + b < 2*a*b; check exact boundary too!
                        if s == 1 and t == 1:
                            # a = b = 1 exactly; 2*a*b = 2 >= q + p
                            assert q + p <= 2
                        else:
                            # Use exact lower bound on 2*a*b - q*a - p*b = (2*a - p)*b - q*a?
                            # Better: check on exact log2(2s), log2(2t) intervals (exact when power of 2)
                            a_e_lo = Fraction(exact_log2_floor(2 * s, 1), 1) if (2 * s & (2 * s - 1)) == 0 else a_lo
                            a_e_hi = a_e_lo if (2 * s & (2 * s - 1)) == 0 else a_hi
                            b_e_lo = Fraction(exact_log2_floor(2 * t, 1), 1) if (2 * t & (2 * t - 1)) == 0 else b_lo
                            b_e_hi = b_e_lo if (2 * t & (2 * t - 1)) == 0 else b_hi
                            lhs_lb = 2 * a_e_lo * b_e_lo
                            rhs_ub = q * a_e_hi + p * b_e_hi
                            assert lhs_lb >= rhs_ub, (s, t, sp, tp, lhs_lb, rhs_ub)
                    else:
                        ap_hi = Fraction(log_lo[2 * sp] + 1, B)
                        bp_hi = Fraction(log_lo[2 * tp] + 1, B)
                        if (2 * sp & (2 * sp - 1)) == 0:
                            ap_hi = Fraction(exact_log2_floor(2 * sp, 1), 1)
                        if (2 * tp & (2 * tp - 1)) == 0:
                            bp_hi = Fraction(exact_log2_floor(2 * tp, 1), 1)
                        a_e_lo = Fraction(exact_log2_floor(2 * s, 1), 1) if (2 * s & (2 * s - 1)) == 0 else a_lo
                        a_e_hi = a_e_lo if (2 * s & (2 * s - 1)) == 0 else a_hi
                        b_e_lo = Fraction(exact_log2_floor(2 * t, 1), 1) if (2 * t & (2 * t - 1)) == 0 else b_lo
                        b_e_hi = b_e_lo if (2 * t & (2 * t - 1)) == 0 else b_hi
                        lhs_lb = 2 * (a_e_lo * b_e_lo - ap_hi * bp_hi)
                        rhs_ub = q * a_e_hi + p * b_e_hi
                        assert lhs_lb >= rhs_ub, (s, t, sp, tp, lhs_lb, rhs_ub)

    print(
        f"[2/7] Exact analytic & Lemma 2 checks: PASS (grid Q={Q_grid}, 2m<=2^m up to 200, "
        f"{checked_pairs} Lemma-2 tuples certified)",
        flush=True,
    )


# ---------------------------------------------------------------------------
# DNF / Decision Tree Engine (100% Exact Zero-Float Integer Certification)
# ---------------------------------------------------------------------------
def prune_dnf(terms: list[tuple[int, int]]) -> tuple[list[tuple[int, int]], bool]:
    """Delete contradictory terms; return (pruned_terms, contains_empty_term)."""
    out: list[tuple[int, int]] = []
    for pos, neg in terms:
        if pos & neg:
            continue
        if pos == 0 and neg == 0:
            return ([(0, 0)], True)
        out.append((pos, neg))
    return (out, False)


def restrict_dnf(terms: list[tuple[int, int]], var_idx: int, val: int) -> list[tuple[int, int]]:
    bit = 1 << var_idx
    out: list[tuple[int, int]] = []
    if val == 0:
        for pos, neg in terms:
            if pos & bit:
                continue
            out.append((pos, neg & ~bit))
    else:
        for pos, neg in terms:
            if neg & bit:
                continue
            out.append((pos & ~bit, neg))
    return out


def certify_miracle_var_exact(
    D: list[tuple[int, int]], E: list[tuple[int, int]], n_vars: int
) -> tuple[int, tuple[int, int, int]]:
    """
    Find a variable i in [0..n_vars-1] with an exact integer certificate (P0, P1, Q)
    proving:
      (2s)^{-q_i^+} (2t)^{-p_i^+} <= P0 / Q,
      (2s)^{-q_i^-} (2t)^{-p_i^-} <= P1 / Q,
      P0 + P1 <= Q.
    Returns (var_idx, (P0, P1, Q)). Raises AssertionError if no variable certifies <= 1.
    """
    s = len(D)
    t = len(E)
    M = ilcm(s, t)
    ms = M // s
    mt = M // t
    Q = 1 << 24

    # Only scan variables that actually appear in D or E (invariant to dummy variables!)
    active_mask = 0
    for pos, neg in D:
        active_mask |= pos | neg
    for pos, neg in E:
        active_mask |= pos | neg

    mask = active_mask
    best_choice = None
    best_sum = Q + 1
    while mask:
        bit = mask & -mask
        mask ^= bit
        i = bit.bit_length() - 1
        a = sum(1 for pos, _ in D if pos & bit)  # p_i^+ * s
        c = sum(1 for _, neg in D if neg & bit)  # p_i^- * s
        b = sum(1 for pos, _ in E if pos & bit)  # q_i^+ * t
        d = sum(1 for _, neg in E if neg & bit)  # q_i^- * t
        if (a == 0 and b == 0) or (c == 0 and d == 0):
            continue
        D0 = pow(2 * s, b * mt) * pow(2 * t, a * ms)
        D1 = pow(2 * s, d * mt) * pow(2 * t, c * ms)
        P0 = exact_ceil_inv_mth_root(Q, D0, M)
        P1 = exact_ceil_inv_mth_root(Q, D1, M)
        if P0 + P1 < best_sum:
            best_sum = P0 + P1
            best_choice = (i, (P0, P1, Q))

    if best_choice is not None and best_sum <= Q:
        return best_choice

    # Retry with higher precision Q = 2^64 in case of near-tight margin
    Q_hi = 1 << 64
    mask = active_mask
    while mask:
        bit = mask & -mask
        mask ^= bit
        i = bit.bit_length() - 1
        a = sum(1 for pos, _ in D if pos & bit)
        c = sum(1 for _, neg in D if neg & bit)
        b = sum(1 for pos, _ in E if pos & bit)
        d = sum(1 for _, neg in E if neg & bit)
        if (a == 0 and b == 0) or (c == 0 and d == 0):
            continue
        D0 = pow(2 * s, b * mt) * pow(2 * t, a * ms)
        D1 = pow(2 * s, d * mt) * pow(2 * t, c * ms)
        P0 = exact_ceil_inv_mth_root(Q_hi, D0, M)
        P1 = exact_ceil_inv_mth_root(Q_hi, D1, M)
        if P0 + P1 <= Q_hi:
            return (i, (P0, P1, Q_hi))

    raise AssertionError(f"No variable satisfied exact Lemma 1 certificate (s={s}, t={t})")


def build_certified_dt(
    D: list[tuple[int, int]], E: list[tuple[int, int]], n_vars: int
) -> tuple[tuple, int, int]:
    """
    Construct a deterministic decision tree from (D, E) using exact Lemma 1 certificates.
    Returns (tree, leaf_count, certified_nodes).
    """
    D_p, d_true = prune_dnf(D)
    E_p, e_true = prune_dnf(E)
    if d_true or len(E_p) == 0:
        assert not e_true
        return (("leaf", 1), 1, 0)
    if e_true or len(D_p) == 0:
        return (("leaf", 0), 1, 0)

    s, t = len(D_p), len(E_p)
    var_idx, (P0, P1, Q) = certify_miracle_var_exact(D_p, E_p, n_vars)
    assert P0 + P1 <= Q

    D0 = restrict_dnf(D_p, var_idx, 0)
    E0 = restrict_dnf(E_p, var_idx, 0)
    D1 = restrict_dnf(D_p, var_idx, 1)
    E1 = restrict_dnf(E_p, var_idx, 1)
    assert len(D0) + len(E0) < s + t
    assert len(D1) + len(E1) < s + t

    t0, l0, c0 = build_certified_dt(D0, E0, n_vars)
    t1, l1, c1 = build_certified_dt(D1, E1, n_vars)
    leaves = l0 + l1
    certify_psi_bound(leaves, s, t)
    return (("node", var_idx, t0, t1), leaves, 1 + c0 + c1)


def eval_dt(tree: tuple, x: int) -> int:
    while tree[0] == "node":
        _, v, left, right = tree
        tree = right if ((x >> v) & 1) else left
    return tree[1]


def tt_to_prime_dnf(tt: int, n: int) -> list[tuple[int, int]]:
    """Compute all prime implicants of truth table tt on n variables."""
    ones = {x for x in range(1 << n) if (tt >> x) & 1}
    if not ones:
        return []
    if len(ones) == (1 << n):
        return [(0, 0)]
    current = {((1 << n) - 1, x) for x in ones}
    primes: set[tuple[int, int]] = set()
    while current:
        next_level: set[tuple[int, int]] = set()
        used: set[tuple[int, int]] = set()
        by_care: dict[int, set[int]] = {}
        for cm, vm in current:
            by_care.setdefault(cm, set()).add(vm)
        for cm, vms in by_care.items():
            for vm in vms:
                rem = cm & ~vm
                while rem:
                    bit = rem & -rem
                    rem ^= bit
                    other = vm | bit
                    if other in vms:
                        used.add((cm, vm))
                        used.add((cm, other))
                        next_level.add((cm ^ bit, vm))
        for item in current:
            if item not in used:
                primes.add(item)
        current = next_level
    return [(vm, cm & ~vm) for cm, vm in sorted(primes)]


def compose_dnf(
    D_out: list[tuple[int, int]],
    E_out: list[tuple[int, int]],
    D_in: list[tuple[int, int]],
    E_in: list[tuple[int, int]],
    n_in: int,
) -> tuple[list[tuple[int, int]], list[tuple[int, int]]]:
    def expand(terms_out: list[tuple[int, int]]) -> list[tuple[int, int]]:
        res: list[tuple[int, int]] = []
        for pos, neg in terms_out:
            factors = []
            mask = pos | neg
            while mask:
                bit = mask & -mask
                mask ^= bit
                idx = bit.bit_length() - 1
                shift = idx * n_in
                src = D_in if (pos & bit) else E_in
                factors.append([(p << shift, q << shift) for p, q in src])
            cur = [(0, 0)]
            for fac in factors:
                cur = [(p1 | p2, q1 | q2) for p1, q1 in cur for p2, q2 in fac]
            res.extend(cur)
        return res

    return expand(D_out), expand(E_out)


# ---------------------------------------------------------------------------
# [3/7] Exhaustive n = 3 Certification (all 256 Boolean functions)
# ---------------------------------------------------------------------------
def check_3_exhaustive_n3() -> None:
    total_nodes = 0
    max_leaves = 0
    for tt in range(256):
        D = tt_to_prime_dnf(tt, 3)
        E = tt_to_prime_dnf(255 ^ tt, 3)
        tree, leaves, cert_nodes = build_certified_dt(D, E, 3)
        total_nodes += cert_nodes
        if leaves > max_leaves:
            max_leaves = leaves
        for x in range(8):
            assert eval_dt(tree, x) == ((tt >> x) & 1)
    print(
        f"[3/7] Exhaustive n=3 (256/256 functions): PASS "
        f"(max leaves={max_leaves}, {total_nodes} exact Lemma-1 nodes certified)",
        flush=True,
    )


# ---------------------------------------------------------------------------
# [4/7] Deterministic-LCG n = 4, 5, Symmetric Functions, & Kushilevitz (n = 6)
# ---------------------------------------------------------------------------
def check_4_random_symmetric_kushilevitz() -> None:
    state = 20261207
    tested = 0
    total_nodes = 0

    # 4a. Deterministic-LCG n = 4 (300 functions) and n = 5 (40 functions)
    for n, count in [(4, 300), (5, 40)]:
        full = (1 << (1 << n)) - 1
        for _ in range(count):
            tt = 0
            chunks = (1 << n) // 16
            for c in range(chunks):
                state = lcg_next(state)
                tt |= ((state >> 8) & 0xFFFF) << (16 * c)
            tt &= full
            D = tt_to_prime_dnf(tt, n)
            E = tt_to_prime_dnf(full ^ tt, n)
            tree, leaves, cert_nodes = build_certified_dt(D, E, n)
            total_nodes += cert_nodes
            tested += 1
            for x in range(1 << n):
                assert eval_dt(tree, x) == ((tt >> x) & 1)

    # 4b. All 32 symmetric functions on n = 4 and all 64 symmetric functions on n = 5
    sym_cnt = 0
    for n in (4, 5):
        full = (1 << (1 << n)) - 1
        for spec in range(1 << (n + 1)):
            tt = 0
            for x in range(1 << n):
                if (spec >> x.bit_count()) & 1:
                    tt |= 1 << x
            D = tt_to_prime_dnf(tt, n)
            E = tt_to_prime_dnf(full ^ tt, n)
            tree, leaves, cert_nodes = build_certified_dt(D, E, n)
            total_nodes += cert_nodes
            sym_cnt += 1
            for x in range(1 << n):
                assert eval_dt(tree, x) == ((tt >> x) & 1)

    # 4c. Kushilevitz 6-variable function (deg=3, s=bs=6)
    triples = [
        (0, 1, 2), (1, 2, 3), (2, 3, 4), (3, 4, 0), (4, 0, 1),
        (0, 2, 5), (1, 3, 5), (2, 4, 5), (3, 0, 5), (4, 1, 5),
    ]
    tt_k = 0
    for x in range(64):
        b = [(x >> i) & 1 for i in range(6)]
        s1 = sum(b)
        s2 = sum(b[i] * b[j] for i in range(6) for j in range(i + 1, 6))
        s3 = sum(b[i] * b[j] * b[k] for i, j, k in triples)
        val = s1 - s2 + s3
        assert val in (0, 1)
        if val:
            tt_k |= 1 << x
    D_k = tt_to_prime_dnf(tt_k, 6)
    E_k = tt_to_prime_dnf(((1 << 64) - 1) ^ tt_k, 6)
    tree_k, leaves_k, cert_k = build_certified_dt(D_k, E_k, 6)
    for x in range(64):
        assert eval_dt(tree_k, x) == ((tt_k >> x) & 1)
    total_nodes += cert_k

    print(
        f"[4/7] Random n=4,5 ({tested}) + Symmetric n=4,5 ({sym_cnt}) + Kushilevitz(n=6, "
        f"s={len(D_k)}, t={len(E_k)}, leaves={leaves_k}): PASS ({total_nodes} exact nodes)",
        flush=True,
    )


# ---------------------------------------------------------------------------
# [5/7] Classical Hard Families: Iterated NAND_2 (h=1..4), Iterated Maj_3, Tribes
# ---------------------------------------------------------------------------
def eval_iter_nand(x: int, h: int) -> int:
    if h == 0:
        return x & 1
    half = 1 << (h - 1)
    lo = eval_iter_nand(x & ((1 << half) - 1), h - 1)
    hi = eval_iter_nand(x >> half, h - 1)
    return 0 if (lo == 1 and hi == 1) else 1


def eval_maj3_iter(x: int, h: int) -> int:
    if h == 0:
        return x & 1
    w = pow(3, h - 1)
    mask = (1 << w) - 1
    a = eval_maj3_iter(x & mask, h - 1)
    b = eval_maj3_iter((x >> w) & mask, h - 1)
    c = eval_maj3_iter((x >> (2 * w)) & mask, h - 1)
    return 1 if (a + b + c) >= 2 else 0


def exact_fourier_l1_iter_nand(h: int) -> Fraction:
    """
    Exact Fraction computation of the Fourier L1-norm ||G_h^||_1 of Iterated NAND_2
    on {-1, +1}^{2^h} (using True=-1, False=+1, where NAND(u,v) = (-1 - u - v + uv)/2).
    For read-once G_h = NAND(G_{h-1}^(1), G_{h-1}^(2)):
      c_0(h) = (-1 - 2 c_0 + c_0^2) / 2,
      L1_nonempty(h) = (2 * |1 - c_0| * L1_ne + L1_ne^2) / 2?
    Verify directly by exact Walsh-Hadamard transform for h=1..3 (n=2,4,8)
    and exact closed-form recursion checked against WHT!
    """
    # Exact recurrence for c_0 = G_h^(empty) and S = sum_{A != empty} |G_h^(A)|:
    # Since G_h = (-1 - G_L - G_R + G_L * G_R) / 2:
    #   empty coeff: (-1 - 2 c_0 + c_0^2) / 2
    #   nonempty subset A subseteq L (A != empty): coeff = (-1 + c_0)/2 * G_L^(A)
    #   nonempty subset B subseteq R (B != empty): coeff = (-1 + c_0)/2 * G_R^(B)
    #   both A != empty, B != empty: coeff = (1/2) * G_L^(A) * G_R^(B)
    # Therefore S_new = |c_0 - 1| * S + (1/2) * S^2!
    c0 = Fraction(0, 1)
    S = Fraction(1, 1)  # G_0(x) = x has c0=0, S=1
    for _ in range(h):
        c0_new = Fraction(-1, 2) - c0 + (c0 * c0) * Fraction(1, 2)
        S_new = abs(c0 - 1) * S + (S * S) * Fraction(1, 2)
        c0, S = c0_new, S_new
    return abs(c0) + S


def check_5_hard_families() -> None:
    # 5a. Iterated NAND_2 for h = 1..4 (n = 2, 4, 8, 16)
    D: list[tuple[int, int]] = [(1, 0)]
    E: list[tuple[int, int]] = [(0, 1)]
    nv = 1
    nand_summary = []
    for h in range(1, 5):
        D_new = [(p, q) for p, q in E] + [(p << nv, q << nv) for p, q in E]
        E_new = [(p1 | (p2 << nv), q1 | (q2 << nv)) for p1, q1 in D for p2, q2 in D]
        D, E, nv = D_new, E_new, 2 * nv
        tree, leaves, _ = build_certified_dt(D, E, nv)
        # Verify exact semantic agreement on ALL 2^nv inputs (up to 65536 for h=4!)
        for x in range(1 << nv):
            assert eval_dt(tree, x) == eval_iter_nand(x, h)
        # Verify Fourier L1 lower bound (TR97-023 / Jukna Theorem 14.34)
        l1 = exact_fourier_l1_iter_nand(h)
        assert Fraction(leaves, 1) >= l1
        # Cross-check exact WHT for h <= 3
        if h <= 3:
            N_pts = 1 << nv
            vals = [Fraction(-1 if eval_iter_nand(x, h) else 1, 1) for x in range(N_pts)]
            # Fast Walsh-Hadamard transform in exact Fraction
            step = 1
            while step < N_pts:
                for start in range(0, N_pts, step << 1):
                    for j in range(start, start + step):
                        u, v = vals[j], vals[j + step]
                        vals[j] = u + v
                        vals[j + step] = u - v
                step <<= 1
            wht_l1 = sum(abs(v) for v in vals) * Fraction(1, N_pts)
            assert wht_l1 == l1
        nand_summary.append(f"h={h}(n={nv},N={len(D)+len(E)},L={leaves},L1={l1})")

    # 5b. Iterated Maj_3 for h = 1, 2 (n = 3, 9)
    D_m = [(0b011, 0), (0b101, 0), (0b110, 0)]
    E_m = [(0, 0b011), (0, 0b101), (0, 0b110)]
    D_c, E_c, nv_c = D_m, E_m, 3
    for h in (1, 2):
        if h == 2:
            D_c, E_c = compose_dnf(D_m, E_m, D_c, E_c, nv_c)
            nv_c *= 3
        tree_m, leaves_m, _ = build_certified_dt(D_c, E_c, nv_c)
        for x in range(1 << nv_c):
            assert eval_dt(tree_m, x) == eval_maj3_iter(x, h)

    # 5c. Asymmetric Tribes(m, w)
    for m, w in [(2, 8), (3, 5), (5, 2)]:
        nv_t = m * w
        D_t = [(((1 << w) - 1) << (r * w), 0) for r in range(m)]
        E_t = [(0, 0)]
        for r in range(m):
            E_t = [(0, q | (1 << (r * w + j))) for _, q in E_t for j in range(w)]
        tree_t, leaves_t, _ = build_certified_dt(D_t, E_t, nv_t)
        # Verify on all 2^(m*w) inputs when m*w <= 16
        if nv_t <= 16:
            for x in range(1 << nv_t):
                expected = 1 if any(((x >> (r * w)) & ((1 << w) - 1)) == ((1 << w) - 1) for r in range(m)) else 0
                assert eval_dt(tree_t, x) == expected

    print(
        "[5/7] Hard families (Iterated NAND h=1..4 + exact WHT L1, Maj_3 h=1..2, Tribes): PASS "
        f"[{', '.join(nand_summary)}]",
        flush=True,
    )


# ---------------------------------------------------------------------------
# [6/7] Edge Cases, Dummy-Variable Invariance, & Corollary 1 Counterexample Finder
# ---------------------------------------------------------------------------
def eval_dnf(terms: list[tuple[int, int]], x: int) -> int:
    for pos, neg in terms:
        if (x & pos) == pos and (x & neg) == 0:
            return 1
    return 0


def find_counterexample_cond_exp(
    D: list[tuple[int, int]], E: list[tuple[int, int]], n_vars: int
) -> int:
    """
    Exact Fraction derandomization of Corollary 1:
    Given disjoint DNFs (D, E) where NO variable satisfies Lemma 1 (1),
    construct exact Fraction biases alpha_i = R_i / Q with alpha_i < a_i and 1 - alpha_i < b_i,
    verify E[sum T_r + sum S_j] < 1 exactly, and fix x_0..x_{n-1} by conditional expectations
    to produce an exact witness x* with D(x*) = E(x*) = 0.
    """
    s, t = len(D), len(E)
    M = ilcm(s, t)
    ms, mt = M // s, M // t
    Q = 1 << 24

    alphas: list[Fraction] = []
    for i in range(n_vars):
        bit = 1 << i
        a = sum(1 for pos, _ in D if pos & bit)
        c = sum(1 for _, neg in D if neg & bit)
        b = sum(1 for pos, _ in E if pos & bit)
        d = sum(1 for _, neg in E if neg & bit)
        D_a = pow(2 * s, d * mt) * pow(2 * t, c * ms)  # a_i = D_a^(-1/M)
        D_b = pow(2 * s, b * mt) * pow(2 * t, a * ms)  # b_i = D_b^(-1/M)
        La = exact_strict_floor_inv_mth_root(Q, D_a, M)
        Lb = exact_strict_floor_inv_mth_root(Q, D_b, M)
        # Since a_i + b_i > 1, for sufficient Q we have La + Lb >= Q; pick R in [Q - Lb, La]
        assert La + Lb >= Q, f"Need larger Q at var {i}"
        R = (La + (Q - Lb)) >> 1
        assert 0 < R < Q and R <= La and (Q - R) <= Lb
        alphas.append(Fraction(R, Q))

    def cond_expectation(fixed_mask: int, fixed_val: int) -> Fraction:
        tot = Fraction(0, 1)
        for terms in (D, E):
            for pos, neg in terms:
                if (pos & fixed_mask & ~fixed_val) or (neg & fixed_mask & fixed_val):
                    continue
                prob = Fraction(1, 1)
                rem_p = pos & ~fixed_mask
                while rem_p:
                    bit = rem_p & -rem_p
                    rem_p ^= bit
                    prob *= alphas[bit.bit_length() - 1]
                rem_n = neg & ~fixed_mask
                while rem_n:
                    bit = rem_n & -rem_n
                    rem_n ^= bit
                    prob *= Fraction(1, 1) - alphas[bit.bit_length() - 1]
                tot += prob
        return tot

    e0 = cond_expectation(0, 0)
    assert e0 < Fraction(1, 1), f"Expected < 1, got {e0}"
    fm = 0
    fv = 0
    for i in range(n_vars):
        bit = 1 << i
        val0 = cond_expectation(fm | bit, fv)
        val1 = cond_expectation(fm | bit, fv | bit)
        assert (Fraction(1, 1) - alphas[i]) * val0 + alphas[i] * val1 == e0
        if val0 <= val1:
            e0 = val0
        else:
            fv |= bit
            e0 = val1
        fm |= bit
    assert e0 == Fraction(0, 1)
    assert eval_dnf(D, fv) == 0 and eval_dnf(E, fv) == 0
    return fv


def check_6_edge_cases_and_corollary1() -> None:
    # 6a. Constant functions for n = 0, 1, 3
    for nv in (0, 1, 3):
        t0, l0, _ = build_certified_dt([], [(0, 0)], nv)
        assert l0 == 1 and t0 == ("leaf", 0)
        t1, l1, _ = build_certified_dt([(0, 0)], [], nv)
        assert l1 == 1 and t1 == ("leaf", 1)

    # 6b. Contradictory terms, duplicate terms, and 100 dummy variables on Maj_3
    D_base = [(0b011, 0), (0b101, 0), (0b110, 0)]
    E_base = [(0, 0b011), (0, 0b101), (0, 0b110)]
    _, l_base, _ = build_certified_dt(D_base, E_base, 3)
    # Add 100 dummy variables (vars 3..102), plus contradictory terms and duplicates
    D_noisy = D_base + [(0b011, 0), (1 << 50, 1 << 50), (0b101 | (1 << 99), 1 << 99)]
    E_noisy = E_base + [(0, 0b110), (1 << 77, 1 << 77)]
    tree_noisy, l_noisy, _ = build_certified_dt(D_noisy, E_noisy, 103)
    assert l_noisy == l_base, f"Dummy-variable invariance broken: {l_noisy} vs {l_base}"
    for x in range(8):
        assert eval_dt(tree_noisy, x) == eval_maj3_iter(x, 1)
        # Also test with arbitrary high bits set on dummy variables
        assert eval_dt(tree_noisy, x | (1 << 50) | (1 << 102)) == eval_maj3_iter(x, 1)

    # 6c. Corollary 1 counterexample test: k x k all-1 rows vs all-0 columns (k = 3, 4)
    #     Disjoint (every row hits every column), NOT covering (identity matrix uncovered),
    #     and every variable has p_i^+ = 1/k, q_i^- = 1/k, p_i^- = q_i^+ = 0, so
    #     (2k)^(-1/k) + (2k)^(-1/k) = 2 * (2k)^(-1/k) > 1 for k >= 3!
    for k in (3, 4):
        nv = k * k
        D_mat = []
        for r in range(k):
            mask = 0
            for c in range(k):
                mask |= 1 << (r * k + c)
            D_mat.append((mask, 0))
        E_mat = []
        for c in range(k):
            mask = 0
            for r in range(k):
                mask |= 1 << (r * k + c)
            E_mat.append((0, mask))
        witness = find_counterexample_cond_exp(D_mat, E_mat, nv)
        assert eval_dnf(D_mat, witness) == 0 and eval_dnf(E_mat, witness) == 0

    print(
        "[6/7] Edge cases (n=0..3 constants, contradictory/dup pruning, n=103 dummy invariance) "
        "& Corollary 1 exact Fraction counterexample finder (k=3,4): PASS",
        flush=True,
    )


# ---------------------------------------------------------------------------
# [7/7] Theorem 2: Unsatisfiable Hitting Formulas -> Tree-Like Resolution
# ---------------------------------------------------------------------------
def verify_hitting_partition(terms: list[tuple[int, int]], n_vars: int) -> None:
    """Verify terms (negations of clauses) form an exact subcube partition of {0,1}^n."""
    m = len(terms)
    assert m >= 1
    for i in range(m):
        p1, n1 = terms[i]
        assert (p1 & n1) == 0
        for j in range(i + 1, m):
            p2, n2 = terms[j]
            assert ((p1 & n2) | (n1 & p2)) != 0, f"Terms {i}, {j} do not conflict!"
    # Exact count check: sum 2^{n - |T_r|} == 2^n
    cov = sum(1 << (n_vars - (p.bit_count() + q.bit_count())) for p, q in terms)
    assert cov == (1 << n_vars), f"Not a full partition: {cov} != {1 << n_vars}"


def certify_hitting_var_exact(
    terms: list[tuple[int, int]], n_vars: int
) -> tuple[int, tuple[int, int, int]]:
    m = len(terms)
    Q = 1 << 24
    active_mask = 0
    for pos, neg in terms:
        active_mask |= pos | neg

    for Q_try in (Q, 1 << 64):
        mask = active_mask
        best_choice = None
        best_sum = Q_try + 1
        while mask:
            bit = mask & -mask
            mask ^= bit
            i = bit.bit_length() - 1
            a = sum(1 for pos, _ in terms if pos & bit)
            c = sum(1 for _, neg in terms if neg & bit)
            if a == 0 or c == 0:
                continue
            D0 = pow(2 * m, a)
            D1 = pow(2 * m, c)
            P0 = exact_ceil_inv_mth_root(Q_try, D0, m)
            P1 = exact_ceil_inv_mth_root(Q_try, D1, m)
            if P0 + P1 < best_sum:
                best_sum = P0 + P1
                best_choice = (i, (P0, P1, Q_try))
        if best_choice is not None and best_sum <= Q_try:
            return best_choice
    raise AssertionError(f"Hitting split lemma failed for m={m}")


def build_hitting_search_dt(
    indexed_terms: list[tuple[int, tuple[int, int]]], n_vars: int
) -> tuple[tuple, int]:
    """
    Build search decision tree for unsatisfiable hitting formula represented as
    list of (orig_clause_id, (pos_mask, neg_mask)) of falsifying terms T_r = ~C_r.
    Returns (tree, leaves).
    """
    m = len(indexed_terms)
    assert m >= 1
    if m == 1:
        cid, (p, q) = indexed_terms[0]
        assert p == 0 and q == 0
        return (("leaf", cid), 1)
    terms_only = [t for _, t in indexed_terms]
    var_idx, (P0, P1, Q) = certify_hitting_var_exact(terms_only, n_vars)
    assert P0 + P1 <= Q
    bit = 1 << var_idx
    left_terms = [(cid, (p, q & ~bit)) for cid, (p, q) in indexed_terms if not (p & bit)]
    right_terms = [(cid, (p & ~bit, q)) for cid, (p, q) in indexed_terms if not (q & bit)]
    assert 1 <= len(left_terms) < m and 1 <= len(right_terms) < m
    t0, l0 = build_hitting_search_dt(left_terms, n_vars)
    t1, l1 = build_hitting_search_dt(right_terms, n_vars)
    leaves = l0 + l1
    certify_hitting_bound(leaves, m)
    return (("node", var_idx, t0, t1), leaves)


def dt_to_tl_res_and_verify(
    tree: tuple, orig_terms: list[tuple[int, int]]
) -> tuple[tuple[int, int], int]:
    """
    Convert a Search(H) decision tree bottom-up into a tree-like resolution refutation,
    verifying every resolution step and returning (derived_clause, node_count).
    A clause C is stored as (pos_lits, neg_lits); recall C_r = ~T_r so
    C_r has pos_lits = T_r.neg and neg_lits = T_r.pos.
    """
    if tree[0] == "leaf":
        cid = tree[1]
        t_pos, t_neg = orig_terms[cid]
        return ((t_neg, t_pos), 1)
    _, v, left, right = tree
    bit = 1 << v
    (c0_p, c0_n), sz0 = dt_to_tl_res_and_verify(left, orig_terms)
    (c1_p, c1_n), sz1 = dt_to_tl_res_and_verify(right, orig_terms)
    # On left branch (x_v = 0), clause C0 is falsified, so C0 cannot contain ~x_v (neg bit),
    # and may contain +x_v (pos bit). If it does not contain +x_v, reuse C0 directly!
    assert (c0_n & bit) == 0
    assert (c1_p & bit) == 0
    if (c0_p & bit) == 0:
        return ((c0_p, c0_n), sz0)
    if (c1_n & bit) == 0:
        return ((c1_p, c1_n), sz1)
    # Resolve (c0_p, c0_n) [has +x_v] and (c1_p, c1_n) [has -x_v] on x_v
    res_p = (c0_p & ~bit) | c1_p
    res_n = c0_n | (c1_n & ~bit)
    assert (res_p & res_n) == 0  # non-tautological resolvent
    return ((res_p, res_n), sz0 + sz1 + 1)


def parse_subcube_strs(strs: list[str]) -> list[tuple[int, int]]:
    out = []
    for s in strs:
        p, q = 0, 0
        for i, ch in enumerate(s):
            if ch == "1":
                p |= 1 << i
            elif ch == "0":
                q |= 1 << i
            elif ch != "*":
                raise ValueError(ch)
        out.append((p, q))
    return out


def check_7_hitting_to_tl_res() -> None:
    # 7a. Classic 3-cube irreducible 5-clause windmill hitting formula (no variable in every clause!)
    windmill_3 = parse_subcube_strs(["00*", "1*0", "*11", "010", "101"])
    # 7b. Twisted 4-cube irreducible 9-clause hitting formula (split 00* into 000*/0010/0011? Better: twist!)
    #     Construct exact 4-cube irreducible partition:
    #     Start from 0 + windmill_3 and 1 + rotated windmill_3, then merge/twist!
    w3_a = ["00*", "1*0", "*11", "010", "101"]
    w3_b = ["11*", "0*1", "*00", "101", "010"]
    # Replace shared (010, 101) with *010, *101 (removing x_0 from them -> 8 clauses in 4D, irreducible!)
    irred_4 = parse_subcube_strs(
        ["000*", "01*0", "0*11", "111*", "10*1", "1*00", "*010", "*101"]
    )
    # 7c. Composed hitting formula: windmill_3 o XOR_2 (n = 6, every literal replaced by 2 terms of XOR_2)
    xor_1 = [(0b01, 0b10), (0b10, 0b01)]
    xor_0 = [(0b00, 0b11), (0b11, 0b00)]
    windmill_xor = []
    for pos, neg in windmill_3:
        factors = []
        for idx in range(3):
            bit = 1 << idx
            shift = 2 * idx
            if pos & bit:
                factors.append([(p << shift, q << shift) for p, q in xor_1])
            elif neg & bit:
                factors.append([(p << shift, q << shift) for p, q in xor_0])
        cur = [(0, 0)]
        for fac in factors:
            cur = [(p1 | p2, q1 | q2) for p1, q1 in cur for p2, q2 in fac]
        windmill_xor.extend(cur)

    # 7d. 5-variable twisted partition built by lifting irred_4 with a twist on x_4
    irred_5 = parse_subcube_strs(
        [
            "000*0", "01*00", "0*110", "111*0", "10*10", "1*000",
            "000*1", "01*01", "0*111", "111*1", "10*11", "1*001",
            "*010*", "*101*",
        ]
    )

    cases = [
        ("windmill_3", windmill_3, 3),
        ("irred_4", irred_4, 4),
        ("irred_5", irred_5, 5),
        ("windmill_3_o_XOR2", windmill_xor, 6),
    ]
    summary = []
    for name, terms, nv in cases:
        verify_hitting_partition(terms, nv)
        indexed = list(enumerate(terms))
        tree, leaves = build_hitting_search_dt(indexed, nv)
        # Verify Search(H) correctness on all 2^nv inputs
        for x in range(1 << nv):
            cid = eval_dt(tree, x)
            p, q = terms[cid]
            assert (x & p) == p and (x & q) == 0
        # Reconstruct and verify tree-like resolution refutation deriving empty clause (0, 0)
        derived, res_nodes = dt_to_tl_res_and_verify(tree, terms)
        assert derived == (0, 0), f"Did not derive empty clause: {derived}"
        assert res_nodes <= 2 * leaves - 1
        summary.append(f"{name}(m={len(terms)},L={leaves},res={res_nodes})")

    print(f"[7/7] Theorem 2 Hitting -> tl-Res certification: PASS [{', '.join(summary)}]", flush=True)


def main() -> None:
    check_1_ast_audit()
    check_2_analytic_lemmas()
    check_3_exhaustive_n3()
    check_4_random_symmetric_kushilevitz()
    check_5_hard_families()
    check_6_edge_cases_and_corollary1()
    check_7_hitting_to_tl_res()
    print("PASS")


if __name__ == "__main__":
    main()
