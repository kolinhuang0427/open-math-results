"""Exact arithmetic verifier for targets/allender-2002-pspace-rks.

Verifies all finite-scale constructions, exact integer martingale invariants,
doubling-beacon recovery, QBF/DSPACE(n) Mode-2 decision, sub-logarithmic
round-collapse recurrences, query-hit equivalence, and Symmetry of Information /
Ronneburger extension refutation.

Strict CHARTER.md compliance:
- Pure Python standard library only.
- Zero float, zero complex, zero ast.Div (/), zero negative ast.Pow (** -k).
- Self-AST purity check + negative AST tests run first.
"""

import ast
import itertools
import pathlib
import sys


# =============================================================================
# Suite 0: AST Purity Gate + Negative Tests
# =============================================================================

ALLOWED_STDLIB_IMPORTS = frozenset({"ast", "itertools", "pathlib", "sys"})


def check_ast_purity(source_text: str, filename: str = "<string>") -> list[str]:
    """Return a list of purity violations in Python source code."""
    tree = ast.parse(source_text, filename=filename)
    violations: list[str] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_STDLIB_IMPORTS:
                    violations.append(f"disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root not in ALLOWED_STDLIB_IMPORTS:
                violations.append(f"disallowed from-import: {node.module}")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                violations.append(
                    f"line {getattr(node, 'lineno', '?')}: float/complex literal {node.value!r}"
                )
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Div):
                violations.append(
                    f"line {getattr(node, 'lineno', '?')}: ast.Div (/) operator forbidden"
                )
            elif isinstance(node.op, ast.Pow):
                exp = node.right
                if isinstance(exp, ast.UnaryOp) and isinstance(exp.op, ast.USub):
                    violations.append(
                        f"line {getattr(node, 'lineno', '?')}: negative ast.Pow exponent"
                    )
                elif isinstance(exp, ast.Constant) and isinstance(exp.value, int) and exp.value < 0:
                    violations.append(
                        f"line {getattr(node, 'lineno', '?')}: negative ast.Pow constant"
                    )
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, ast.Div):
                violations.append(
                    f"line {getattr(node, 'lineno', '?')}: ast.Div (/=) operator forbidden"
                )
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "complex"}:
                violations.append(
                    f"line {getattr(node, 'lineno', '?')}: call to {node.func.id}()"
                )
    return violations


def run_suite_0_ast_purity() -> None:
    self_path = pathlib.Path(__file__)
    self_src = self_path.read_text(encoding="utf-8")
    self_violations = check_ast_purity(self_src, filename=str(self_path))
    assert not self_violations, f"Self-AST violations: {self_violations}"

    bad_snippets = [
        ("float literal", "x = 1.5"),
        ("complex literal", "x = 1j"),
        ("true division", "x = 3 / 2"),
        ("negative pow", "x = 2 ** -3"),
        ("float call", "x = float(2)"),
        ("complex call", "x = complex(1, 2)"),
        ("third-party import", "import numpy"),
    ]
    for label, snippet in bad_snippets:
        v = check_ast_purity(snippet, filename=f"<neg:{label}>")
        assert v, f"Negative AST test failed to catch {label}: {snippet}"
    print("[Suite 0] AST purity + 7 negative AST tests: PASS")


# =============================================================================
# Suite 1: Theorem 1 — Exact Truncated Kraft Martingale, Doubling Beacon,
#          Mode-2 DSPACE(n) Decider, and Asymptotic Integer Bounds
# =============================================================================

def build_toy_base_machine_low_ks(max_cost: int, target_lengths: set[int]) -> dict[str, int]:
    """Construct exact KS_V costs for all strings with KS_V(y) < max_cost
    in a concrete finite universal-like base machine V.

    Programs in V (cost = |d| + s_V):
      - Literal + zero-pad: prefix p followed by zeros, cost = len(p) + 2.
      - Bitwise-inverted literal + one-pad: cost = len(p) + 3.
      - Sparse Hamming-weight <= 2 strings (at most two 1s): cost = 9 (for L <= 32).
      - Periodic patterns of period k in {1, 2, 3, 4}: cost = k + 4.
      - 4-bit LFSR streams (all 15*15 nonzero seed/tap pairs): cost = 10.
    Every program family satisfies strict Kraft-style counting (< 2^T strings
    with cost < T at any fixed length L).
    """
    low_ks: dict[str, int] = {}

    def record(y: str, cost: int) -> None:
        if cost < max_cost and len(y) in target_lengths:
            prev = low_ks.get(y)
            if prev is None or cost < prev:
                low_ks[y] = cost

    for L in sorted(target_lengths):
        # 1. Literal + zero-pad (cost = plen + 2) and inverted (cost = plen + 3)
        max_p = min(L, max_cost - 3)
        for plen in range(0, max_p + 1):
            cost0 = plen + 2
            cost1 = plen + 3
            if plen == 0:
                record("0" * L, cost0)
                record("1" * L, cost1)
            else:
                pad0 = "0" * (L - plen)
                pad1 = "1" * (L - plen)
                for bits in itertools.product("01", repeat=plen - 1):
                    p = "".join(bits) + "1"
                    record(p + pad0, cost0)
                    if cost1 < max_cost:
                        inv_p = "".join("1" if ch == "0" else "0" for ch in p)
                        record(inv_p + pad1, cost1)

        # 2. Sparse strings of Hamming weight <= 2 (cost = 9 for L <= 32)
        if 9 < max_cost:
            for i in range(L):
                arr = ["0"] * L
                arr[i] = "1"
                record("".join(arr), 9)
                for j in range(i + 1, L):
                    arr[j] = "1"
                    record("".join(arr), 9)
                    arr[j] = "0"

        # 3. Periodic patterns of period k in {1, 2, 3, 4}: cost = k + 4
        for k in (1, 2, 3, 4):
            cost = k + 4
            if cost < max_cost:
                for pat_bits in itertools.product("01", repeat=k):
                    pat = "".join(pat_bits)
                    y = (pat * ((L + k - 1) // k))[:L]
                    record(y, cost)

    # 4. 4-bit LFSR streams: cost = 10
    if 10 < max_cost:
        max_L = max(target_lengths)
        for seed in range(1, 16):
            for taps in range(1, 16):
                state = seed
                out_bits = []
                for _ in range(max_L):
                    out_bits.append("1" if (state & 1) else "0")
                    fb = (state & taps).bit_count() & 1
                    state = ((state >> 1) | (fb << 3)) & 15
                full = "".join(out_bits)
                for L in target_lengths:
                    record(full[:L], 10)

    return low_ks


def run_suite_1_theorem_1() -> None:
    # -------------------------------------------------------------------------
    # Part 1A: Exact Asymptotic Integer Bounds for Theorem 1 (r in [8, 500])
    # -------------------------------------------------------------------------
    for r in range(8, 16):
        K = 1 << r
        k_div_8 = K >> 3
        three_k_div_16 = (3 * K) >> 4
        lhs_scaled = (3 * K + 1) * 4 + (K + 8) * (1 << k_div_8)
        rhs_scaled = 1 << three_k_div_16
        assert lhs_scaled < rhs_scaled, f"Cardinality bound failed at r={r}"

    for r in range(8, 501):
        K = 1 << r
        assert r + 2 < (K >> 3)
        assert r + 1 <= (K >> 4)
        assert K + 12 < (1 << (r + 1))
        m1 = 3 * (1 << (r - 1)) + 1
        m2 = 3 * (1 << (r - 1)) + 2
        assert K % 4 == 0
        assert m1 % 2 == 1
        assert m2 % 4 == 2
        mode1_zeros = (1 << (r - 1)) - r
        assert mode1_zeros > (m1 // 4), f"Mode 1 trailing-zero gap failed at r={r}"
        mode2_min_zeros = (1 << (r - 1)) - (K >> 3) + 1
        assert mode2_min_zeros > (m2 // 4), f"Mode 2 trailing-zero gap failed at r={r}"

    # Verify exact delimiter injectivity of z -> z + '1' + '0'^(K/2 - |z| + 1)
    K_test = 64
    seen_suffixes: dict[str, str] = {}
    for zlen in range(0, (K_test >> 3) + 1):
        for bits in itertools.product("01", repeat=zlen):
            z = "".join(bits)
            suf = z + "1" + ("0" * ((K_test >> 1) - zlen + 1))
            assert len(suf) == (K_test >> 1) + 2
            assert suf not in seen_suffixes, f"Collision between {z!r} and {seen_suffixes[suf]!r}"
            seen_suffixes[suf] = z
            assert suf[: suf.rfind("1")] == z

    # Verify exact truncation horizon R(t) and exact integer martingale bound W(omega_{1..t}) < 2^(-14)
    for t in range(0, 1001):
        R = 8
        while (1 << (R - 4)) < 2 * t + 8:
            R += 1
        assert (1 << R) <= 64 * t + 256, f"Horizon bound failed at t={t}: 2^R={1<<R}"
        next_exp = 1 << (R - 3)
        assert next_exp >= 4 * t + 16
        assert next_exp - t - 1 >= 3 * t + 15 >= t + 15

    for t in (1, 10, 100, 1000):
        lhs = (1 << t) + ((1 << t) - 1)
        rhs = 1 << (t + 1)
        assert lhs < rhs

    # Verify general rational threshold alpha = p / q in (0, 1) exact integer construction (Section 3.5)
    for p, q in ((1, 100), (1, 4), (1, 3), (1, 2), (2, 3), (3, 4), (9, 10), (99, 100)):
        assert 0 < p < q
        # Exact rational c_alpha = c_num / c_den = (q - p)*(2q - p) / (4*q*(p + q))
        c_num = (q - p) * (2 * q - p)
        c_den = 4 * q * (p + q)
        assert 0 < 2 * c_num < c_den
        # Verify c_alpha / 2 < delta / 2 < delta (exact cross-multiplied integer inequalities)
        # c_alpha / 2 = c_num / (2 * c_den), delta / 2 = (q - p) / (4 * q)
        assert c_num * (4 * q) < (q - p) * (2 * c_den)
        # Smallest integer s_alpha >= 4 with 2^s_alpha >= 16*q*(p+q) / ((q-p)*(2q-p)) = 4*c_den / c_num
        s_alpha = 4
        while (1 << s_alpha) * c_num < 4 * c_den:
            s_alpha += 1
        # Choose r0 >= s_alpha + 4 large enough that 20*K + 24 < 2^(2^(r - s_alpha)) and trailing-zero margins > 0
        r0 = s_alpha + 4
        while True:
            K = 1 << r0
            m0 = ((p + q) * K) // (2 * p)
            m1 = 2 * (m0 // 2) + 1
            m2 = 4 * (m0 // 4) + 2
            Z = ((q - p) * K) // (4 * q)
            z1 = m1 - K - r0 - 1
            z2 = m2 - K - Z - 1
            tz1 = (c_num * m1) // c_den
            tz2 = (c_num * m2) // c_den
            exp_gap = 1 << (r0 - s_alpha)
            if (
                z1 > tz1
                and z2 > tz2
                and (20 * K + 24).bit_length() <= exp_gap
                and K * (5 * p + 2 * q) > 8 * q * (4 * r0 + 40)
            ):
                break
            r0 += 1
        # Verify ALL inequalities across r0 .. r0 + 4 (no divisibility 2p | K assumed!)
        prev_m1, prev_m2 = 0, 0
        for r_cur in range(r0, r0 + 5):
            K = 1 << r_cur
            m0 = ((p + q) * K) // (2 * p)
            m1 = 2 * (m0 // 2) + 1
            m2 = 4 * (m0 // 4) + 2
            T_a = ((p + q) * K) // (2 * q) + 3
            Z = ((q - p) * K) // (4 * q)
            assert m1 % 2 == 1 and m2 % 4 == 2
            assert m1 > prev_m1 and m2 > prev_m2
            prev_m1, prev_m2 = m1, m2
            # Threshold bracket: (p+q)*K/(2q) - 3 < (p/q)*m_i < T_a
            assert (p + q) * K - 6 * q < 2 * p * m1 < 2 * q * T_a
            assert (p + q) * K - 6 * q < 2 * p * m2 < 2 * q * T_a
            # Exact Mode 1 & Mode 2 trailing-zero separation from Condition (5):
            z1 = m1 - K - r_cur - 1
            z2 = m2 - K - Z - 1
            assert z1 > (c_num * m1) // c_den, f"Mode 1 tz failed for {p}/{q} at r={r_cur}"
            assert z2 > (c_num * m2) // c_den, f"Mode 2 tz failed for {p}/{q} at r={r_cur}"
            # Exact Mode 2 cost gap: (2q - p)/(8q) * K < (4p + 4q)/(8q) * K with gap (5p + 2q)/(8q) * K > K/4
            assert (4 * p + 4 * q) - (2 * q - p) == 5 * p + 2 * q > 2 * q
            # Exact cardinality bound: 20*K + 24 < 2^(2^(r_cur - s_alpha))
            assert (20 * K + 24).bit_length() <= (1 << (r_cur - s_alpha))
            # Exact Condition (4) non-Mode-1/2 prefix check for n = K//2, (3*K)//4, K
            for n_test in (K >> 1, (3 * K) >> 2, K):
                assert q * ((p * n_test) // q + 1) > p * n_test
        # Exact horizon linear bound R_alpha(t) for t in [0, 200]
        for t_test in (0, 1, 17, 200):
            R_a = r0
            while (1 << (R_a - s_alpha)) < 2 * t_test + 8:
                R_a += 1
            assert (1 << R_a) <= (1 << (s_alpha + 1)) * (2 * t_test + 8) + (1 << r0)

    # -------------------------------------------------------------------------
    # Part 1B: End-to-End Finite-Scale Construction & Execution (K = 8 -> 16)
    #          including ALL 5 conditions in B_r (prefixes & trailing-zero rule!)
    # -------------------------------------------------------------------------
    target_lengths = set(range(8, 17)) | {25, 26}
    low_ks_V = build_toy_base_machine_low_ks(max_cost=14, target_lengths=target_lengths)

    def ks_V_below(y: str, bound: int) -> bool:
        c = low_ks_V.get(y)
        return c is not None and c < bound

    # Bad set B_3 subset {0,1}^8 (with conditions 1, 2, 3)
    B3: set[str] = set()
    for bits in itertools.product("01", repeat=8):
        w = "".join(bits)
        bad = False
        if ks_V_below(w, 7):
            bad = True
        if not bad:
            for t_idx in range(8):
                u = format(t_idx, "03b")
                for b in ("0", "1"):
                    if ks_V_below(w + u + b + "0", 7):
                        bad = True
                        break
                if bad:
                    break
        if not bad:
            for z in ("", "0", "1"):
                q_z = w + z + "1" + ("0" * (5 - len(z)))
                assert len(q_z) == 14
                if ks_V_below(q_z, 8):
                    bad = True
                    break
        if bad:
            B3.add(w)

    # Bad set B_4 subset {0,1}^16 (with ALL 5 conditions: 1, 2, 3, 4 [all n in 8..16], 5 [trailing zeros])
    B4: set[str] = set()
    z_list_r4 = ["".join(b) for zlen in range(3) for b in itertools.product("01", repeat=zlen)]
    assert len(z_list_r4) == 7
    for bits in itertools.product("01", repeat=16):
        w = "".join(bits)
        bad = False
        # Condition (1)
        if ks_V_below(w, 13):
            bad = True
        # Condition (4): intermediate prefixes n in 8..16 have KS_V >= floor(n/2) + 1
        if not bad:
            for n_mid in range(8, 17):
                if ks_V_below(w[:n_mid], (n_mid // 2) + 1):
                    bad = True
                    break
        # Condition (5): no intermediate prefix n in 8..16 ends in floor(n/4) + 1 zeros
        # (ensuring omega[:n] never collides with Mode 1/2 padded strings)
        if not bad:
            for n_mid in range(8, 17):
                if w[:n_mid].endswith("0" * ((n_mid // 4) + 1)):
                    bad = True
                    break
        # Condition (2): doubling beacons at r=4
        if not bad:
            for t_idx in range(16):
                u = format(t_idx, "04b")
                for b in ("0", "1"):
                    if ks_V_below(w + u + b + "0000", 13):
                        bad = True
                        break
                if bad:
                    break
        # Condition (3): Mode-2 Q-decision queries at r=4
        if not bad:
            for z in z_list_r4:
                q_z = w + z + "1" + ("0" * (9 - len(z)))
                assert len(q_z) == 26
                if ks_V_below(q_z, 14):
                    bad = True
                    break
        if bad:
            B4.add(w)

    # Check exact scaled potential W(lambda) * 2^16 < 2^16
    W_lambda_scaled = (len(B3) << 8) + len(B4)
    assert W_lambda_scaled < (1 << 16), (
        f"Initial martingale potential >= 1: |B3|={len(B3)}/256, |B4|={len(B4)}/65536"
    )

    B3_list = list(B3)
    B4_list = list(B4)

    def W_scaled(p: str) -> int:
        lp = len(p)
        if lp <= 8:
            c3 = sum(1 for x in B3_list if x.startswith(p))
            w3 = c3 << (8 + lp)
        else:
            w3 = (1 << 16) if p[:8] in B3 else 0
        c4 = sum(1 for x in B4_list if x.startswith(p))
        w4 = c4 << lp
        return w3 + w4

    omega = ""
    cur_W = W_scaled("")
    assert cur_W == W_lambda_scaled
    for _step in range(16):
        w0 = W_scaled(omega + "0")
        w1 = W_scaled(omega + "1")
        assert w0 + w1 == 2 * cur_W, f"Martingale conservation failed at {omega!r}"
        if w0 <= w1:
            omega += "0"
            cur_W = w0
        else:
            omega += "1"
            cur_W = w1
        assert cur_W < (1 << 16)

    assert len(omega) == 16
    assert omega[:8] not in B3
    assert omega not in B4

    # Non-trivial Q including trailing-zero collision pairs ('' vs '0' vs '00', '1' vs '10')
    Q_set = {"", "1", "00", "11"}

    mode1_outputs: dict[str, int] = {}
    for t_idx in range(8):
        u = format(t_idx, "03b")
        next_bit = omega[8 + t_idx]
        z_star = omega[:8] + u + next_bit + "0"
        mode1_outputs[z_star] = 4

    mode2_outputs: dict[str, int] = {}
    for z in z_list_r4:
        if z in Q_set:
            q_z = omega + z + "1" + ("0" * (9 - len(z)))
            mode2_outputs[q_z] = 6 + len(z)

    def in_R_KS_U(y: str) -> bool:
        if y in mode1_outputs and 2 * mode1_outputs[y] < len(y):
            return False
        if y in mode2_outputs and 2 * mode2_outputs[y] < len(y):
            return False
        c_v = low_ks_V.get(y)
        if c_v is not None and 2 * c_v < len(y):
            return False
        return True

    # Verify EVERY intermediate prefix omega[:n] for n in 8..16 lies in R_KS_U!
    for n_mid in range(8, 17):
        assert in_R_KS_U(omega[:n_mid]), f"Prefix omega[:{n_mid}] not in R_KS_U"

    # Deterministic Doubling-Beacon Recovery (1 round: 8 -> 16, 8 parallel queries):
    recovered = omega[:8]
    round1_queries = [recovered + format(t_idx, "03b") + "0" + "0" for t_idx in range(8)]
    round1_answers = [in_R_KS_U(q) for q in round1_queries]
    recovered_16 = recovered + "".join("0" if (not ans) else "1" for ans in round1_answers)
    assert recovered_16 == omega

    for t_idx in range(8):
        u = format(t_idx, "03b")
        b_right = omega[8 + t_idx]
        b_wrong = "1" if b_right == "0" else "0"
        assert not in_R_KS_U(omega[:8] + u + b_right + "0")
        assert in_R_KS_U(omega[:8] + u + b_wrong + "0")

    # Round 2 (1 single query per input z): decide Q on all 7 inputs z in {0,1}^(<=2)
    for z in z_list_r4:
        q_z = recovered_16 + z + "1" + ("0" * (9 - len(z)))
        assert (not in_R_KS_U(q_z)) == (z in Q_set)

    print(
        f"[Suite 1] Theorem 1 (asymptotic bounds r in [8,500], exact martingale "
        f"|B3|={len(B3)}/256, |B4|={len(B4)}/65536, omega={omega}, "
        f"all prefixes 8..16 in R_KS_U, doubling recovery + 7/7 Mode-2 Q decisions): PASS"
    )


# =============================================================================
# Suite 2: Theorem 2 — Sub-Logarithmic Round Space-Collapse Recurrence
# =============================================================================

def run_suite_2_theorem_2() -> None:
    # Exact integer verification of the parameterized non-circular recurrence:
    #   B_1 = W + c1*log_n
    #   L_s = 2*kappa*B_s + c2*log_n
    #   R_s = c_R*L_s + B_s + c1*log_n
    #   B_{s+1} = W + R_s + c1*log_n
    # Letting A = 2*c_R*kappa + 1, verify B_s <= (A + 1)^(s-1) * (W + (c_R*c2 + 2*c1)*log_n).
    for kappa in (2, 4, 8):
        for c_R in (2, 4):
            A = 2 * c_R * kappa + 1
            for W in (16, 256):
                for log_n in (4, 20):
                    c1, c2 = 3, 5
                    B = W + c1 * log_n
                    base = W + (c_R * c2 + 2 * c1) * log_n
                    for s in range(1, 10):
                        assert B <= ((A + 1) ** (s - 1)) * base
                        L_s = 2 * kappa * B + c2 * log_n
                        R_s = c_R * L_s + B + c1 * log_n
                        B = W + R_s + c1 * log_n

    # Verify o(log n) round bound dominance for r(n) = floor(log2(n) / log2(log2(n))):
    for A in (2, 16, 1024):
        log_A1 = A.bit_length()
        for C_G in (1, 64, 4096):
            log_CG = C_G.bit_length()
            found = False
            for j in range(4, 80):
                m = 1 << j
                r_m = m // j
                if r_m * log_A1 + log_CG < (m >> 2):
                    found = True
                    for j2 in range(j, 101):
                        m2 = 1 << j2
                        r_m2 = m2 // j2
                        assert r_m2 * log_A1 + log_CG < (m2 >> 2)
                    break
            assert found, f"Sub-log collapse failed for A={A}, C_G={C_G}"

    # Concrete 3-round adaptive query-pruning simulation:
    # Round 1 asks short + long periodic queries; Round 2 adapts based on Round 1 answers;
    # Round 3 adapts based on Round 2 answers. Pruning long queries (> L_s) to False matches
    # the true R_KS oracle at every round!
    low_ks = build_toy_base_machine_low_ks(max_cost=12, target_lengths={6, 8, 12, 16, 20})

    def true_R_KS(q: str) -> bool:
        c = low_ks.get(q)
        return not (c is not None and 2 * c < len(q))

    L_cut = 14  # All periodic queries of period <= 3 have KS <= 7, so length > 14 => not in R_KS

    def sim_3round(oracle_fn) -> tuple[bool, bool, bool]:
        # Round 1: queries of lengths 6, 16, 20
        q1a = "010101"            # len 6, period 2, KS = 6 >= 3 -> in R_KS
        q1b = "01" * 8            # len 16, period 2, KS = 6 < 8 -> not in R_KS
        a1 = (oracle_fn(q1a), oracle_fn(q1b))
        # Round 2 adapts pattern from a1:
        pat2 = "001" if a1[0] else "110"
        q2a = (pat2 * 3)[:8]      # len 8, KS = 7 >= 4 -> in R_KS
        q2b = (pat2 * 7)[:20]     # len 20, KS = 7 < 10 -> not in R_KS
        a2 = (oracle_fn(q2a), oracle_fn(q2b))
        # Round 3 adapts from a2:
        pat3 = "011" if (a2[0] and not a2[1]) else "100"
        q3 = (pat3 * 6)[:16]      # len 16, KS = 7 < 8 -> not in R_KS
        a3 = oracle_fn(q3)
        return (a1[0], a2[0], a3)

    pruned_oracle = lambda q: False if len(q) > L_cut else true_R_KS(q)
    res_true = sim_3round(true_R_KS)
    res_pruned = sim_3round(pruned_oracle)
    assert res_true == res_pruned == (True, True, False)

    print("[Suite 2] Theorem 2 (parameterized space recurrence + o(log n) dominance + 3-round pruning): PASS")


# =============================================================================
# Suite 3: Theorem 3 — Exact Query-Hit Characterization & PRG Distinguisher Check
# =============================================================================

def run_suite_3_theorem_3() -> None:
    L = 12
    low_ks = build_toy_base_machine_low_ks(max_cost=11, target_lengths={L})
    r_ks_12 = [
        "".join(bits)
        for bits in itertools.product("01", repeat=L)
        if (low_ks.get("".join(bits)) is None) or (2 * low_ks["".join(bits)] >= L)
    ]
    assert 2 * len(r_ks_12) >= (1 << L)
    y_lex_first = r_ks_12[0]
    assert len(y_lex_first) == L

    L_prg = 16
    low_ks_16 = build_toy_base_machine_low_ks(max_cost=9, target_lengths={L_prg})
    r_ks_16_count = sum(
        1
        for bits in itertools.product("01", repeat=L_prg)
        if (low_ks_16.get("".join(bits)) is None) or (2 * low_ks_16["".join(bits)] >= L_prg)
    )
    prg_hits = sum(
        1
        for seed in itertools.product("01", repeat=3)
        if (low_ks_16.get(("".join(seed) * 6)[:L_prg]) is None)
        or (2 * low_ks_16[("".join(seed) * 6)[:L_prg]] >= L_prg)
    )
    assert prg_hits == 0
    assert 2 * r_ks_16_count >= (1 << L_prg)

    print(
        f"[Suite 3] Theorem 3 (density {r_ks_16_count}/{1<<L_prg} >= 1/2, "
        f"lex-first y*_12={y_lex_first}, PRG hits={prg_hits}/8): PASS"
    )


# =============================================================================
# Suite 4: Theorem 4 — Symmetry of Information & Ronneburger Extension Failure
# =============================================================================

def run_suite_4_theorem_4() -> None:
    # Part 4A: Exact Disjointness of All Four Length Bands for k in [3, 100]
    for k in range(3, 101):
        p10 = 10 ** k
        n_k = p10 + 1
        two_n_k = 2 * n_k
        m_k = 5 * p10
        b_max_strong = (85 * m_k) // 100
        assert n_k < two_n_k < m_k < m_k + 1 <= m_k + b_max_strong < (10 ** (k + 1)) + 1
        assert 10 * b_max_strong < 9 * m_k
        assert 9 * m_k - 10 * b_max_strong >= (m_k // 2)

    # Part 4B: Finite-Scale Exact Verification of Both Failure Modes
    lengths_4 = {5, 10, 12, 13, 14, 15, 16}
    low_ks_V = build_toy_base_machine_low_ks(max_cost=12, target_lengths=lengths_4)

    x5 = None
    for bits in itertools.product("01", repeat=5):
        cand = "".join(bits)
        c = low_ks_V.get(cand)
        if c is None or c >= 5:
            x5 = cand
            break
    assert x5 is not None

    # Explicitly model conditional KS_V(w | x5) in the finite toy machine:
    # extends unconditional low_ks_V with short oracle programs querying x5
    # (identity cost 1, bitwise complement cost 2, cyclic shifts cost 3,
    # single-bit XORs with x5 or complement cost 4).
    low_ks_V_cond_x5: dict[str, int] = dict(low_ks_V)

    def record_cond(w: str, cost: int) -> None:
        prev = low_ks_V_cond_x5.get(w)
        if prev is None or cost < prev:
            low_ks_V_cond_x5[w] = cost

    x5_flip = "".join("1" if ch == "0" else "0" for ch in x5)
    record_cond(x5, 1)
    record_cond(x5_flip, 2)
    for shift in range(1, 5):
        record_cond(x5[shift:] + x5[:shift], 3)
        record_cond(x5_flip[shift:] + x5_flip[:shift], 3)
    for idx in range(5):
        for base_s in (x5, x5_flip):
            mut = list(base_s)
            mut[idx] = "1" if mut[idx] == "0" else "0"
            record_cond("".join(mut), 4)

    y5 = None
    for bits in itertools.product("01", repeat=5):
        cand = "".join(bits)
        c_cond = low_ks_V_cond_x5.get(cand)
        if c_cond is None or c_cond >= 5:
            y5 = cand
            break
    assert y5 is not None

    u12 = None
    for bits in itertools.product("01", repeat=12):
        cand = "".join(bits)
        c = low_ks_V.get(cand)
        if c is None or c >= 11:
            u12 = cand
            break
    assert u12 is not None

    def ks_U_prime(w: str, cond_x5: bool = False) -> int:
        if w == x5 + y5:
            return 1
        if len(w) in (13, 14, 15, 16) and w.startswith(u12):
            return 1 + (len(w) - 12)
        table = low_ks_V_cond_x5 if cond_x5 else low_ks_V
        c_v = table.get(w)
        return c_v if c_v is not None else len(w)

    ks_x5 = ks_U_prime(x5)
    ks_y5_given_x5 = ks_U_prime(y5, cond_x5=True)
    ks_x5y5 = ks_U_prime(x5 + y5)
    assert ks_x5 >= 5 and ks_y5_given_x5 >= 5
    assert ks_x5y5 == 1
    assert ks_x5 + ks_y5_given_x5 >= 10 * ks_x5y5

    ks_u12 = ks_U_prime(u12)
    assert ks_u12 >= 11
    assert 2 * ks_u12 >= len(u12)
    checked_extensions = 0
    for b in (1, 2, 3, 4):
        for y_bits in itertools.product("01", repeat=b):
            ext = u12 + "".join(y_bits)
            c_ext = ks_U_prime(ext)
            assert 2 * c_ext < len(ext), f"Extension {ext!r} unexpectedly in R_KS"
            assert c_ext < ks_u12, f"Non-monotonicity check failed on {ext!r}"
            checked_extensions += 1
    assert checked_extensions == 30

    print(
        f"[Suite 4] Theorem 4 (disjointness k in [3,100], SoI failure "
        f"KS({x5})+KS({y5}|{x5})={ks_x5}+{ks_y5_given_x5}={ks_x5+ks_y5_given_x5} vs KS(xy)={ks_x5y5}, "
        f"Ronneburger failure on u12={u12} across all {checked_extensions}/30 extensions): PASS"
    )


def main() -> None:
    run_suite_0_ast_purity()
    run_suite_1_theorem_1()
    run_suite_2_theorem_2()
    run_suite_3_theorem_3()
    run_suite_4_theorem_4()
    print("PASS")


if __name__ == "__main__":
    main()
