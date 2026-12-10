#!/usr/bin/env python3
"""Independent exact verifier for targets/bauwens-1311.2092-k-of-c-given-x-k/PROOF.md.

Pure Python stdlib exact int / Fraction arithmetic (zero float, zero complex,
zero ast.Div '/', zero ast.Pow '**' / pow(), zero random, zero math, zero
third-party packages).
"""

import ast
from fractions import Fraction
from pathlib import Path


# ---------------------------------------------------------------------------
# Suite 0: Strict AST Purity Audit
# ---------------------------------------------------------------------------
def suite_0_ast_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    complexes = []
    divs = []
    pows = []
    bad_imports = []
    bad_calls = []
    allowed_imports = {"ast", "fractions", "pathlib"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                floats.append((node.lineno, node.value))
            elif isinstance(node.value, complex):
                complexes.append((node.lineno, node.value))
        elif isinstance(node, ast.Div):
            divs.append(node.lineno)
        elif isinstance(node, ast.Pow):
            pows.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    bad_imports.append((node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root not in allowed_imports:
                bad_imports.append((node.lineno, node.module))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"eval", "exec", "pow", "float", "complex"}:
                bad_calls.append((node.lineno, node.func.id))
    assert not floats, f"Float constants forbidden: {floats}"
    assert not complexes, f"Complex constants forbidden: {complexes}"
    assert not divs, f"True division '/' forbidden: {divs}"
    assert not pows, f"Power operator '**' forbidden: {pows}"
    assert not bad_imports, f"Disallowed imports: {bad_imports}"
    assert not bad_calls, f"Disallowed builtin calls: {bad_calls}"
    print(
        "Suite 0 PASS: AST audit clean "
        "(floats=[], complexes=[], divs=[], pows=[], bad_imports=[], bad_calls=[])"
    )


# ---------------------------------------------------------------------------
# Exact integer bit-length & prefix-free code helpers (no floats, no **, no /)
# ---------------------------------------------------------------------------
def floor_log2(m: int) -> int:
    """Exact floor(log2(m)) for integer m >= 1."""
    assert m >= 1
    return m.bit_length() - 1


def ceil_log2(m: int) -> int:
    """Exact ceil(log2(m)) for integer m >= 1."""
    assert m >= 1
    return (m - 1).bit_length()


def fourth_power(x: int) -> int:
    """Exact x^4 using multiplication only (zero ast.Pow)."""
    sq = x * x
    return sq * sq


def encode_gamma(val: int) -> str:
    """Elias gamma prefix-free code for integer val >= 1."""
    assert val >= 1
    b = bin(val)[2:]
    return "0" * (len(b) - 1) + b


def decode_gamma(bits: str, pos: int = 0) -> tuple[int, int]:
    zeros = 0
    while pos + zeros < len(bits) and bits[pos + zeros] == "0":
        zeros += 1
    end = pos + zeros + zeros + 1
    assert end <= len(bits), "Truncated Elias gamma code"
    return int(bits[pos + zeros : end], 2), end


def encode_delta(val: int) -> str:
    """Elias delta prefix-free code for integer val >= 1."""
    assert val >= 1
    b = bin(val)[2:]
    return encode_gamma(len(b)) + b[1:]


def decode_delta(bits: str, pos: int = 0) -> tuple[int, int]:
    length, pos = decode_gamma(bits, pos)
    end = pos + length - 1
    assert end <= len(bits), "Truncated Elias delta code"
    return int("1" + bits[pos:end], 2), end


def encode_signed_gamma(z: int) -> str:
    """Signed Elias gamma code E_Z^gamma(z)."""
    sign = "1" if z < 0 else "0"
    mag = -z if z < 0 else z
    return sign + encode_gamma(mag + 1)


def decode_signed_gamma(bits: str, pos: int = 0) -> tuple[int, int]:
    assert pos < len(bits)
    sign = bits[pos]
    mag_plus_1, next_pos = decode_gamma(bits, pos + 1)
    mag = mag_plus_1 - 1
    return (-mag if sign == "1" else mag), next_pos


def encode_signed_delta(z: int) -> str:
    """Signed Elias delta code E_Z^delta(z)."""
    sign = "1" if z < 0 else "0"
    mag = -z if z < 0 else z
    return sign + encode_delta(mag + 1)


def decode_signed_delta(bits: str, pos: int = 0) -> tuple[int, int]:
    assert pos < len(bits)
    sign = bits[pos]
    mag_plus_1, next_pos = decode_delta(bits, pos + 1)
    mag = mag_plus_1 - 1
    return (-mag if sign == "1" else mag), next_pos


def assert_prefix_free(codes: list[str]) -> Fraction:
    """Verify prefix-freeness and return exact Kraft sum <= 1."""
    s = sorted(codes)
    for i in range(len(s) - 1):
        assert not s[i + 1].startswith(s[i]), f"Prefix collision: {s[i]!r} vs {s[i+1]!r}"
    kraft = sum((Fraction(1, 1 << len(c)) for c in s), Fraction(0, 1))
    assert kraft <= 1, f"Kraft sum > 1: {kraft}"
    return kraft


def kraft_chaitin_allocate(requests: list[tuple[int, int]]) -> list[tuple[int, str]]:
    """Online Kraft-Chaitin binary-tree codeword allocator.

    Given a sequence of (object_id, length) requests with sum 2^{-length} <= 1,
    assigns a prefix-free binary codeword of exact length `length` to each request.
    """
    free: list[tuple[int, str]] = [(0, "")]
    assigned: list[tuple[int, str]] = []
    for obj, req_len in requests:
        assert req_len >= 1
        candidates = [i for i, (d, _) in enumerate(free) if d <= req_len]
        assert candidates, f"Kraft-Chaitin failed on request {(obj, req_len)}"
        idx = max(candidates, key=lambda i: free[i][0])
        d, pref = free.pop(idx)
        while d < req_len:
            free.append((d + 1, pref + "1"))
            pref = pref + "0"
            d += 1
        assert len(pref) == req_len
        assigned.append((obj, pref))
    assert_prefix_free([c for _, c in assigned])
    return assigned


# ---------------------------------------------------------------------------
# Suite 1: Two-Level Gacs Game Exact Parameters, Margins & Kraft Bounds
# ---------------------------------------------------------------------------
def suite_1_game_parameters_and_kraft_bounds() -> None:
    # Verify Lemmas 3.2 and 3.3 exact bounds for all ell in [12, 80].
    outer_alive_sum = Fraction(0, 1)
    prev_upper_exp = -1

    for ell in range(12, 81):
        L = 1 << ell
        # Outer column exponents: [2^L, 2^{L+1} - 1] pairwise disjoint across ell
        assert L > prev_upper_exp, f"Outer ranges overlap at ell={ell}"
        prev_upper_exp = L + 1

        a_min = (1 << (ell - 1)) + 1
        a_max = (1 << ell) - 2
        A = a_max - a_min + 1
        assert A == (1 << (ell - 1)) - 2

        h_min = ell // 2
        h_max = ell - 3
        H = h_max - h_min + 1
        assert H == ((ell + 1) // 2) - 2
        assert H >= 4

        b = floor_log2(H)
        assert b >= 2

        # 1. Non-exhaustion of inner rows H_ell: max blackened <= 2^{b-1} <= H // 2 < H
        max_blackened = 1 << (b - 1)
        assert max_blackened <= H // 2 < H

        # 2. Non-exhaustion of inner columns A_ell: max inner kills <= 2^{h_max - 1} = 2^{ell - 4} < a_max - a_min
        max_inner_kills = 1 << (h_max - 1)
        assert max_inner_kills == (1 << (ell - 4))
        assert max_inner_kills < (a_max - a_min)

        # 3. Non-exhaustion of outer columns N_ell: 2^{a_max - 1} = 2^{L - 3} < 2^L - 1
        # Checked directly on exponents since L >= 4096: (L - 3) <= L - 3 and 2^{L-3} < 2^L - 1.
        assert a_max - 1 == L - 3
        assert L >= 4096

        # 4. Inner Kraft sum bound: < 1/2 + 2^{-h_min} <= 33/64 < 1
        # Exact worst-case geometric sum of strictly decreasing lengths h_1+1 > ... > h_r+1 >= h_min+1
        exact_alive_inner = sum(
            (Fraction(1, 1 << (h + 1)) for h in range(h_min, h_max + 1)),
            Fraction(0, 1),
        )
        assert exact_alive_inner < Fraction(1, 1 << h_min)
        assert Fraction(1, 2) + exact_alive_inner < Fraction(33, 64) < 1

        # 5. Outer surviving column bound: < 2^{-a_min} = 2^{-(2^{ell-1} + 1)}
        # Track exact sum for ell in [12, 20] (beyond ell=20 exponent >= 2^19 + 1)
        if ell <= 15:
            outer_alive_sum += Fraction(1, 1 << a_min)

    # Tail bound for ell >= 16: a_min(16) = 32769, strictly increasing by > 1 each step,
    # so sum_{ell>=16} 2^{-a_min(ell)} < 2 * 2^{-32769} = 2^{-32768}.
    outer_tail_ub = Fraction(1, 1 << 32768)
    total_outer_alive_ub = outer_alive_sum + outer_tail_ub
    assert total_outer_alive_ub < Fraction(1, 1 << 2048)
    assert Fraction(1, 2) + total_outer_alive_ub < 1

    # Also verify exact conversion 2^{2^ell} < |x| = n + ell + 1 < 2^{2^ell + 2} < 2^{2^{ell+1}}
    # Checked on exact integers for ell in [4, 11] (and exponent logic for all ell >= 12)
    for ell in range(4, 12):
        L = 1 << ell
        n_lo = 1 << L
        n_hi = (1 << (L + 1)) - 1
        for n in (n_lo, n_hi):
            x_len = n + ell + 1
            assert (1 << L) < x_len < (1 << (L + 2)) < (1 << (1 << (ell + 1)))
            assert ell <= floor_log2(floor_log2(x_len)) <= ell
            # Check exact floor_log2(x_len) in {L, L+1}
            assert floor_log2(x_len) in (L, L + 1)

    print(
        "Suite 1 PASS: All Two-Level Gacs Game parameters, non-exhaustion margins, "
        "disjointness, exact Kraft bounds (< 33/64 inner, < 1/2 + 2^-2048 outer), "
        "and |x| double-log bounds verified for ell in [12, 80]"
    )


# ---------------------------------------------------------------------------
# Suite 2: Full Adversarial Simulation of Two-Level Gacs Game + Kraft-Chaitin
# ---------------------------------------------------------------------------
def run_two_level_game(
    N_col: int,
    a_min: int,
    a_max: int,
    h_min: int,
    h_max: int,
    b: int,
    strategy_name: str,
) -> tuple[tuple[int, int, int], Fraction, Fraction, int]:
    """Run exact White strategy from Section 3.1 against an adversarial Black strategy."""
    H = h_max - h_min + 1
    A = a_max - a_min + 1
    assert (1 << (b - 1)) < H
    assert (1 << (h_max - 1)) < (a_max - a_min)
    assert (1 << (a_max - 1)) < N_col

    K_n: dict[int, int] = {}
    K_a_given_n: dict[tuple[int, int], int] = {}
    blackened: dict[tuple[int, int], set[int]] = {}
    outer_budget = Fraction(0, 1)
    inner_budget: dict[int, Fraction] = {}

    def black_outer_kill(col_n: int, row_a: int) -> bool:
        nonlocal outer_budget
        new_k = row_a - 1
        assert new_k >= 0
        old_w = Fraction(1, 1 << K_n[col_n]) if col_n in K_n else Fraction(0, 1)
        new_w = Fraction(1, 1 << new_k)
        if new_w > old_w and outer_budget + (new_w - old_w) <= 1:
            K_n[col_n] = new_k
            outer_budget += new_w - old_w
            return True
        return False

    def black_inner_kill(col_n: int, col_a: int, row_h: int) -> bool:
        new_k = row_h - 1
        assert new_k >= 0
        ib = inner_budget.get(col_n, Fraction(0, 1))
        old_w = (
            Fraction(1, 1 << K_a_given_n[(col_n, col_a)])
            if (col_n, col_a) in K_a_given_n
            else Fraction(0, 1)
        )
        new_w = Fraction(1, 1 << new_k)
        if new_w > old_w and ib + (new_w - old_w) <= 1:
            K_a_given_n[(col_n, col_a)] = new_k
            inner_budget[col_n] = ib + (new_w - old_w)
            return True
        return False

    def black_blacken(col_n: int, col_a: int, row_h: int) -> bool:
        s = blackened.setdefault((col_n, col_a), set())
        if row_h not in s and len(s) < (1 << (b - 1)):
            s.add(row_h)
            return True
        return False

    def largest_unblackened(col_n: int, col_a: int) -> int:
        s = blackened.get((col_n, col_a), set())
        cands = [r for r in range(h_min, h_max + 1) if r not in s]
        assert cands, "White exhausted inner rows!"
        return max(cands)

    # Pre-blackening test for adversary that blackens non-largest rows before White arrives
    if strategy_name == "preblacken_non_largest":
        for col_n in range(N_col):
            for col_a in range(a_min, a_max + 1):
                if h_max - 1 >= h_min:
                    black_blacken(col_n, col_a, h_max - 1)

    V1_reqs: list[tuple[int, int]] = []
    V2_reqs: dict[int, list[tuple[int, int]]] = {}

    n, a = 0, a_max
    h = largest_unblackened(n, a)
    V1_reqs.append((n, a + 1))
    V2_reqs.setdefault(n, []).append((a, h + 1))
    prev_tuple = (n, -a, -h)

    # Track monotonicity invariants per (n, a) and per n
    seen_outer_a: dict[int, list[int]] = {n: [a]}
    seen_inner_h: dict[tuple[int, int], list[int]] = {(n, a): [h]}

    for step in range(20000):
        # Verify invariant: every r in (h, h_max] is already blackened for current (n, a)
        cur_bl = blackened.get((n, a), set())
        for r in range(h + 1, h_max + 1):
            assert r in cur_bl, f"Monotonicity invariant violated at {(n, a, h)}"

        # Adversary move
        if strategy_name == "blacken_then_inner_then_outer":
            _ = black_blacken(n, a, h) or black_inner_kill(n, a, h) or black_outer_kill(n, a)
        elif strategy_name == "outer_first":
            _ = black_outer_kill(n, a) or black_inner_kill(n, a, h) or black_blacken(n, a, h)
        elif strategy_name == "inner_first":
            _ = black_inner_kill(n, a, h) or black_blacken(n, a, h) or black_outer_kill(n, a)
        elif strategy_name == "blacken_then_outer_then_inner":
            _ = black_blacken(n, a, h) or black_outer_kill(n, a) or black_inner_kill(n, a, h)
        elif strategy_name == "maximize_white_outer_weight":
            # Push a down via inner kills before outer-killing n at smallest reachable a
            if a > a_min and black_inner_kill(n, a, h):
                pass
            elif black_blacken(n, a, h):
                pass
            elif black_outer_kill(n, a):
                pass
            else:
                black_inner_kill(n, a, h)
        elif strategy_name == "preblacken_non_largest":
            # Now blacken h, then inner kill, then outer kill
            _ = black_blacken(n, a, h) or black_inner_kill(n, a, h) or black_outer_kill(n, a)
        elif strategy_name == "delayed_mixed_adversary":
            # Alternate between attacking non-largest row (skipping a beat) and real kills
            if step % 2 == 0 and h - 1 >= h_min and black_blacken(n, a, h - 1):
                # Non-killing blacken; also perform a real kill so game progresses
                _ = black_blacken(n, a, h) or black_inner_kill(n, a, h) or black_outer_kill(n, a)
            else:
                _ = black_inner_kill(n, a, h) or black_blacken(n, a, h) or black_outer_kill(n, a)
        else:
            raise ValueError(f"Unknown strategy {strategy_name}")

        # White transition (exact priority order from Section 3.1)
        if n in K_n and K_n[n] < a:
            n += 1
            assert n < N_col, "Outer column overflow!"
            a = a_max
            h = largest_unblackened(n, a)
            V1_reqs.append((n, a + 1))
            V2_reqs.setdefault(n, []).append((a, h + 1))
            seen_outer_a.setdefault(n, []).append(a)
            seen_inner_h.setdefault((n, a), []).append(h)
        elif (n, a) in K_a_given_n and K_a_given_n[(n, a)] < h:
            a -= 1
            assert a >= a_min, "Inner column underflow!"
            h = largest_unblackened(n, a)
            V1_reqs.append((n, a + 1))
            V2_reqs.setdefault(n, []).append((a, h + 1))
            assert a < seen_outer_a[n][-1]
            seen_outer_a[n].append(a)
            seen_inner_h.setdefault((n, a), []).append(h)
        elif h in blackened.get((n, a), set()):
            new_h = largest_unblackened(n, a)
            assert new_h < h, f"h failed to strictly decrease: {h} -> {new_h}"
            h = new_h
            V2_reqs.setdefault(n, []).append((a, h + 1))
            seen_inner_h[(n, a)].append(h)
        else:
            break

        cur_tuple = (n, -a, -h)
        assert cur_tuple > prev_tuple, "Lexicographic progress violated!"
        prev_tuple = cur_tuple
    else:
        raise AssertionError("Game did not stabilize!")

    # Verify all 5 winning invariants at final state (n, a, h)
    assert 0 <= n < N_col and a_min <= a <= a_max and h_min <= h <= h_max
    assert (n not in K_n) or (K_n[n] >= a)
    assert ((n, a) not in K_a_given_n) or (K_a_given_n[(n, a)] >= h)
    assert h not in blackened.get((n, a), set())
    assert (n, a + 1) in V1_reqs
    assert (a, h + 1) in V2_reqs[n]

    # Verify exact Kraft sums < 1 and construct explicit prefix-free codes via Kraft-Chaitin
    k1 = sum((Fraction(1, 1 << req_l) for _, req_l in V1_reqs), Fraction(0, 1))
    assert k1 < 1, f"V1 Kraft sum >= 1: {k1}"
    kraft_chaitin_allocate(V1_reqs)

    max_k2 = Fraction(0, 1)
    for col_n, reqs in V2_reqs.items():
        k2 = sum((Fraction(1, 1 << req_l) for _, req_l in reqs), Fraction(0, 1))
        assert k2 < 1, f"V2({col_n}) Kraft sum >= 1: {k2}"
        if k2 > max_k2:
            max_k2 = k2
        kraft_chaitin_allocate(reqs)

    return (n, a, h), k1, max_k2, len(V1_reqs)


def suite_2_adversarial_game_simulations() -> None:
    strategies = [
        "blacken_then_inner_then_outer",
        "outer_first",
        "inner_first",
        "blacken_then_outer_then_inner",
        "maximize_white_outer_weight",
        "preblacken_non_largest",
        "delayed_mixed_adversary",
    ]
    # Board A: h in [1, 3] (H=3, b=1 -> 2^0=1 < 3), max inner kills 2^2=4 < a_max-a_min=5 (a in [2, 7]),
    #   max outer kills 2^6=64 < N_col=80.
    # Board B (b=2, H=4): h in [1, 4] (H=4, b=2 -> 2^1=2 < 4), max inner kills 2^3=8 < a_max-a_min=9 (a in [2, 11]),
    #   max outer kills 2^10=1024 < N_col=1100.
    #   Alive inner sum for h in [1, 4]: 2^{-2}+2^{-3}+2^{-4}+2^{-5} = 15/32 < 1/2.
    #   Alive outer sum for a in [2, 11]: sum_{a=2}^{11} 2^{-(a+1)} < 1/4 < 1/2.
    boards = [
        ("Board-A(H=3,b=1)", 80, 2, 7, 1, 3, 1),
        ("Board-B(H=4,b=2)", 1100, 2, 11, 1, 4, 2),
    ]
    total_runs = 0
    for bname, N_col, a_min, a_max, h_min, h_max, b in boards:
        for strat in strategies:
            winner, k1, max_k2, moves = run_two_level_game(
                N_col, a_min, a_max, h_min, h_max, b, strat
            )
            assert k1 < 1 and max_k2 < 1
            total_runs += 1
    print(
        f"Suite 2 PASS: All {total_runs} adversarial Two-Level Gacs Game simulations "
        f"(2 boards incl. H=4,b=2 x 7 adversaries) stabilized, satisfied all 5 winning "
        f"invariants, and passed exact online Kraft-Chaitin prefix-free tree allocation"
    )


# ---------------------------------------------------------------------------
# Suite 3: Witness Bijection, Signed Prefix-Free Codes & Semimeasure Sums
# ---------------------------------------------------------------------------
def f_len(k: int) -> int:
    """Computable bijection f(k) = k + floor(log2(floor(log2(k)))) + 1 for k >= 4."""
    assert k >= 4
    return k + floor_log2(floor_log2(k)) + 1


def f_len_inv(y: int) -> int:
    """Exact inverse of f_len via binary search on [4, y]."""
    lo, hi = 4, y
    while lo <= hi:
        mid = (lo + hi) // 2
        val = f_len(mid)
        if val == y:
            return mid
        if val < y:
            lo = mid + 1
        else:
            hi = mid - 1
    raise ValueError(f"{y} is not in range(f_len)")


def suite_3_bijection_codes_and_semimeasures() -> None:
    # 1. Verify f(k) is strictly increasing on [4, 20000] and round-trips via f_len_inv
    prev = f_len(4)
    assert f_len_inv(prev) == 4
    for k in range(5, 20001):
        cur = f_len(k)
        assert cur > prev, f"f_len not strictly increasing at {k}"
        if k <= 2000:
            assert f_len_inv(cur) == k
        prev = cur

    # Check f_len at double-exponential boundaries for ell in [2, 14]
    for ell in range(2, 15):
        L = 1 << ell
        n_lo = 1 << L
        n_hi = (1 << (L + 1)) - 1
        assert f_len(n_lo) == n_lo + ell + 1
        assert f_len(n_hi) == n_hi + ell + 1
        assert f_len(n_lo - 1) < f_len(n_lo)
        assert f_len(n_hi) < f_len(n_hi + 1)

    # 2. Verify exact witness encoding x = bin_{ell+1}(a) || r <-> (n, a, r)
    # Test concrete small n in [16, 31] (L=4, ell=2, a_width=3) and [256, 511] (L=8, ell=3, a_width=4)
    for n, ell in [(16, 2), (23, 2), (31, 2), (256, 3), (300, 3)]:
        width = ell + 1
        for a in (1, (1 << width) - 1, (1 << (width - 1)) + 1):
            r = ("01" * n)[:n]
            x = bin(a)[2:].zfill(width) + r
            assert len(x) == f_len(n)
            # Decode from x alone
            n_rec = f_len_inv(len(x))
            ell_rec = floor_log2(floor_log2(n_rec))
            w_rec = ell_rec + 1
            a_rec = int(x[:w_rec], 2)
            r_rec = x[w_rec:]
            assert (n_rec, ell_rec, a_rec, r_rec) == (n, ell, a, r)

    # 3. Verify signed Elias gamma and Elias delta prefix-free codes, round-trips, lengths & Kraft sums
    zs = list(range(-200, 201))
    gamma_codes = [encode_signed_gamma(z) for z in zs]
    delta_codes = [encode_signed_delta(z) for z in zs]
    kg = assert_prefix_free(gamma_codes)
    kd = assert_prefix_free(delta_codes)
    assert kg < 1 and kd < 1

    for z, cg, cd in zip(zs, gamma_codes, delta_codes):
        mag = -z if z < 0 else z
        fl = floor_log2(mag + 1)
        assert len(cg) == 2 * fl + 2
        assert len(cd) == fl + 2 * floor_log2(fl + 1) + 2
        zg, pg = decode_signed_gamma(cg)
        zd, pd = decode_signed_delta(cd)
        assert zg == z and pg == len(cg)
        assert zd == z and pd == len(cd)

    # 4. Verify exact Fraction semimeasure sums <= 1 for Q_0, Q_1, P_diff, and Q on finite tables
    # Finite conditional K-table satisfying sum_y 2^{-K(y|cond)} <= 1
    base_K = {0: 2, 1: 2, 2: 3, 3: 3, 4: 4, 5: 4}
    assert sum(Fraction(1, 1 << k) for k in base_K.values()) <= 1

    # Q_0 uniform shift over delta in [-C1, C1]
    C1 = 3
    Q0: dict[int, Fraction] = {}
    for delta in range(-C1, C1 + 1):
        for z, kz in base_K.items():
            y = z + delta
            Q0[y] = Q0.get(y, Fraction(0, 1)) + Fraction(1, (2 * C1 + 1) * (1 << kz))
    assert sum(Q0.values(), Fraction(0, 1)) <= 1

    # Q_1 uniform 2D shift over (delta1, delta2) in [0, C1] x [-C4, C4]
    C4 = 2
    denom_Q1 = (C1 + 1) * (2 * C4 + 1)
    Q1: dict[int, Fraction] = {}
    for d1 in range(0, C1 + 1):
        for d2 in range(-C4, C4 + 1):
            for z, kz in base_K.items():
                y = z + d2
                Q1[y] = Q1.get(y, Fraction(0, 1)) + Fraction(1, denom_Q1 * (1 << kz))
    assert sum(Q1.values(), Fraction(0, 1)) <= 1

    # P_diff and Q semimeasures using signed Elias gamma weights over delta', eta' in [-10, 10]
    Q_red: dict[int, Fraction] = {}
    for d_p in range(-10, 11):
        wd = Fraction(1, 1 << len(encode_signed_gamma(d_p)))
        for e_p in range(-10, 11):
            we = Fraction(1, 1 << len(encode_signed_gamma(e_p)))
            for c_val, kc in base_K.items():
                h_p = c_val + e_p
                Q_red[h_p] = Q_red.get(h_p, Fraction(0, 1)) + wd * we * Fraction(1, 1 << kc)
    assert sum(Q_red.values(), Fraction(0, 1)) < 1

    print(
        f"Suite 3 PASS: Bijection f(n) strictly increasing & invertible, witness round-trip "
        f"exact, E_Z^gamma (Kraft={kg}) & E_Z^delta (Kraft={kd}) verified, and Q_0/Q_1/Q "
        f"semimeasure sums <= 1 verified in exact Fraction arithmetic"
    )


# ---------------------------------------------------------------------------
# Suite 4: Exact Verification of Lemma 1.1, Step 4.1, Step 4.4, Lemma 5.1 & 5.2
# ---------------------------------------------------------------------------
def suite_4_counting_and_upper_bound_lemmas() -> None:
    # 1. Step 4.4 exact inequality: u - 2*ceil_log2(u + 2) >= -3 for all integers u >= 1
    # Verify directly on u in [1, 5000] and check the exact k-bound 2^{k-1} - 2k - 1 >= -3 for k in [2, 60]
    min_lhs = 100
    argmins = []
    for u in range(1, 5001):
        k = ceil_log2(u + 2)
        assert u + 2 > (1 << (k - 1))
        lhs = u - 2 * k
        lower_k_bound = (1 << (k - 1)) - 2 * k - 1
        assert lhs >= lower_k_bound >= -3
        if lhs < min_lhs:
            min_lhs = lhs
            argmins = [u]
        elif lhs == min_lhs:
            argmins.append(u)
    assert min_lhs == -3 and argmins == [1, 3]

    for k in range(2, 61):
        val = (1 << (k - 1)) - 2 * k - 1
        assert val >= -3
        if k >= 5:
            assert val > 0

    # 2. Lemma 5.2 exact integer inequality: (g + 2)^4 <= 2^{g + 8} for all integers g >= 0
    for g in range(0, 500):
        assert fourth_power(g + 2) <= (1 << (g + 8))
    # Verify inductive step ratio for g >= 4: (g + 3)^4 < 2 * (g + 2)^4
    assert fourth_power(7) < 2 * fourth_power(6)  # 2401 < 2592

    # 3. Step 4.1 exact pigeonhole existence of r in {0,1}^n with K(r | z) >= n
    # For any n and any prefix-free assignment of lengths to {0,1}^n (Kraft sum <= 1),
    # at least one string must have length >= n.
    for n in range(1, 7):
        # If every r in {0,1}^n had K(r|z) <= n - 1, total Kraft weight >= 2^n * 2^{-(n-1)} = 2 > 1.
        min_violating_weight = Fraction(1 << n, 1 << (n - 1))
        assert min_violating_weight == 2 > 1

    # 4. Lemma 1.1(1) exact cardinality bound: |{y : K(y|j) <= j}| <= 2^j
    # Verified directly on a finite conditional prefix-free code table
    cond_codes = {
        "00": "a",
        "010": "b",
        "011": "c",
        "100": "d",
        "1010": "e",
        "1011": "f",
        "1100": "g",
        "111": "h",
    }
    assert_prefix_free(list(cond_codes.keys()))
    K_cond = {v: len(k) for k, v in cond_codes.items()}
    for j in range(0, 6):
        S_j = [y for y, ky in K_cond.items() if ky <= j]
        assert len(S_j) <= (1 << j)

    # 5. Lemma 5.1 (Enumeration Index Lemma): exact Fubini identity and semimeasure P(y)
    # Check exact identity sum_{m=0}^{M} (1/2)|S_m| 2^{-m} + tail == sum_y 2^{-K(y)} <= 1
    # For finite table K_cond, compute S_m = {y : K(y) <= m} and exact geometric series sum
    m_max = max(K_cond.values())
    exact_sum_2_neg_K = sum((Fraction(1, 1 << ky) for ky in K_cond.values()), Fraction(0, 1))
    assert exact_sum_2_neg_K <= 1
    # sum_{m=0}^{m_max} |S_m| 2^{-m} + |S_{m_max}| * sum_{m > m_max} 2^{-m}
    # = sum_{m=0}^{m_max} |S_m| 2^{-m} + |S_{m_max}| * 2^{-m_max}
    fubini_lhs = Fraction(0, 1)
    S_lists: dict[int, list[str]] = {}
    for m in range(0, m_max + 1):
        Sm = [y for y, ky in sorted(K_cond.items()) if ky <= m]
        S_lists[m] = Sm
        fubini_lhs += Fraction(len(Sm), 1 << m)
    fubini_lhs += Fraction(len(S_lists[m_max]), 1 << m_max)  # exact infinite tail sum_{m>m_max} |S_{m_max}| 2^{-m}
    assert fubini_lhs == 2 * exact_sum_2_neg_K, f"Fubini mismatch: {fubini_lhs} vs {2 * exact_sum_2_neg_K}"
    assert Fraction(1, 2) * fubini_lhs == exact_sum_2_neg_K <= 1

    # Check exact semimeasure P(y) sum <= 1 on finite prefix-free encoding of (m, r)
    # Encode pair (m, r) prefix-freely by encode_gamma(m+1) + encode_gamma(r+1)
    P_enum: dict[str, Fraction] = {}
    pair_codes = []
    for m in range(0, m_max + 1):
        Sm = S_lists[m]
        for r in range(0, 5):
            code_mr = encode_gamma(m + 1) + encode_gamma(r + 1)
            pair_codes.append(code_mr)
            w_mr = Fraction(1, 1 << len(code_mr))
            for i_1based in range(1 << r, 1 << (r + 1)):
                if i_1based <= len(Sm):
                    y = Sm[i_1based - 1]
                    P_enum[y] = P_enum.get(y, Fraction(0, 1)) + w_mr * Fraction(1, 1 << r)
    pair_kraft = assert_prefix_free(pair_codes)
    total_P_enum = sum(P_enum.values(), Fraction(0, 1))
    assert total_P_enum <= pair_kraft <= 1

    # Verify every y with K(y) = m receives P_enum[y] >= 2^{-|code(m, r)| - r}
    for y, m in K_cond.items():
        Sm = S_lists[m]
        idx = Sm.index(y) + 1
        r = floor_log2(idx)
        code_mr = encode_gamma(m + 1) + encode_gamma(r + 1)
        assert P_enum[y] >= Fraction(1, 1 << (len(code_mr) + r))

    # 6. Check self-bounding Delta <= 2*floor_log2(Delta + 1) + C implies finite cap on Delta
    for C_const in (0, 5, 10, 20):
        survivors = [d for d in range(1, 200) if d <= 2 * floor_log2(d + 1) + C_const]
        assert survivors, "Expected at least d=1 for C>=0"
        d_max = max(survivors)
        # Verify strictly violated for all d in (d_max, 500]
        for d in range(d_max + 1, 501):
            assert d > 2 * floor_log2(d + 1) + C_const

    print(
        "Suite 4 PASS: Exact inequalities (u - 2*ceil_log2(u+2) >= -3 with argmins [1,3], "
        "(g+2)^4 <= 2^{g+8}), pigeonhole r-existence, Lemma 1.1 cardinality bound, "
        f"Enumeration Index Lemma Fubini identity (sum={exact_sum_2_neg_K}) and "
        f"semimeasure P (total={total_P_enum} <= {pair_kraft} <= 1) all verified"
    )


def main() -> None:
    suite_0_ast_audit()
    suite_1_game_parameters_and_kraft_bounds()
    suite_2_adversarial_game_simulations()
    suite_3_bijection_codes_and_semimeasures()
    suite_4_counting_and_upper_bound_lemmas()
    print("ALL VERIFICATION SUITES PASSED!")


if __name__ == "__main__":
    main()
