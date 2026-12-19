"""
Zero-float exact verification suite for targets/backurs-indyk-2016-word-break/PROOF.md.

Verifies every quantitative inequality and structural lemma of the Las Vegas
O(n * m^{1/3 - eps} + m) Word Break algorithm (zero floating-point literals or calls):

  1. Exact Fraction verification of all 25 asymptotic exponents + all side constraints
     (plus the m > n^{1.55} BGL17 crossover and explicit saving margins) under:
       (a) Published WXXZ24 (SODA 2024, arXiv:2307.07970v2): omega <= 2.371552, alpha >= 0.321334
           => Las Vegas expected time O(n * m^{1/3 - 1/1600} + m).
       (b) Classical Strassen (1969) + Coppersmith (1982): omega <= 2.808, alpha >= 0.172
           => Las Vegas expected time O(n * m^{1/3 - 1/21000} + m).
       (c) Unrefereed corollary (OpenAI #379, Nov 2026): omega = 9/4, alpha = 1/2
           => Las Vegas expected time O(n * m^{1/3 - 1/1100} + m).
  2. Exhaustive adversarial test of the 10-Anchor Constant-Anchor Lemma on 400 strings:
     checks |A(W0)| <= 10, every anchor has smallest_period > p_max, and EVERY subinterval
     M0 = [L0, R0) of length >= q' with smallest_period > p_max contains an anchor in A(W0).
  3. Adversarial test of the LCE-grid maximal run finder against brute-force exact runs,
     <= 2 run coverage per character, <= 4 length->=q' runs intersecting any q'-block,
     exact Fine-Wilf period preservation for substrings of length >= q', and exact
     multiplicity bound <= ceil(q' / p_max) for non-run-covered words (200 strings).
  4. Exhaustive verification of the Cauchy-Schwarz / Jensen progress inequality:
     checks that for every pivot b0, 10-anchor extraction (using the injective size-2N
     timestamp array and clamped [u_L, u_R)) covers >= g(b0) remaining edges and average
     over all b0 satisfies E[Delta E_rem] >= |E_rem|^2 / (c_max^2 * |B| * |D_q'|)
     in exact Fraction arithmetic (80 adversarial instances).
  5. Exact simulation of the FULL macro-block + lem:closure + periodic-run (short/heavy/light) +
     Tier-1 (lem:batch in sample-ancestors & complete with C_g grouping) + E_rem1 + Tier-2 +
     G_sparse + BGL17 upmid/long + hitting-set domain coverage (R on [(k0-2)M, N)) +
     m^2-windowing + O(n) scale[i] witness reconstruction against textbook O(n^2) DP
     across 140 adversarial Word Break instances (including BGKL24 colored-walk instances,
     multi-scale hybrids, periodic+mutation strings, boundary/empty cases, and multi-window
     T_init propagation).
"""

from __future__ import annotations

import ast
import pathlib
import random
from collections import defaultdict
from fractions import Fraction


def assert_zero_floats_in_self() -> None:
    """AST self-check ensuring zero float literals/calls and that every '/' has Fraction(...) on the left."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float constant found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"float() reference found at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            is_frac_left = (
                isinstance(node.left, ast.Call)
                and isinstance(node.left.func, ast.Name)
                and node.left.func.id == "Fraction"
            )
            if not is_frac_left:
                raise AssertionError(f"Non-Fraction-prefixed '/' division at line {node.lineno}")


def verify_all_exponents() -> None:
    """Exact Fraction verification of all 25 exponents, side constraints, and regime crossovers."""
    # Crossover for m > n^{1.55} (exact Fraction: 1/(31/20) + 1/3 = 91/93 < 1)
    gamma_cross = Fraction(31, 20)
    bgl_large_m_exp = Fraction(1, 1) / gamma_cross + Fraction(1, 3)
    assert bgl_large_m_exp == Fraction(91, 93) < 1

    configs = [
        (
            "WXXZ24 (published, SODA 2024)",
            Fraction(237156, 100000),  # omega' > 2.371552
            Fraction(32133, 100000),   # alpha' < 0.321334
            Fraction(4, 1000),         # delta
            Fraction(7, 1000),         # theta
            Fraction(7, 1000),         # eps1
            Fraction(24, 100),         # eps2
            Fraction(8, 100),          # t_e
            Fraction(8, 100),          # c_e
            Fraction(15, 100),         # r_e
            Fraction(1, 100000),       # eta0
            Fraction(1, 1600),         # claimed m-saving strictly below (1 - max_nq)/3
        ),
        (
            "Strassen (1969) + Coppersmith (1982)",
            Fraction(2808, 1000),      # omega' > log_2(7) < 2.80736
            Fraction(172, 1000),       # alpha' < 0.17227 (Coppersmith 1982)
            Fraction(3, 10000),        # delta
            Fraction(6, 10000),        # theta
            Fraction(6, 10000),        # eps1
            Fraction(65, 1000),        # eps2
            Fraction(25, 1000),        # t_e
            Fraction(25, 1000),        # c_e
            Fraction(35, 1000),        # r_e
            Fraction(1, 100000),       # eta0
            Fraction(1, 21000),        # claimed m-saving
        ),
        (
            "OpenAI #379 (Nov 2026, unrefereed remark)",
            Fraction(9, 4),            # omega = 9/4
            Fraction(1, 2),            # alpha = 1/2
            Fraction(6, 1000),         # delta
            Fraction(1, 100),          # theta
            Fraction(1, 100),          # eps1
            Fraction(28, 100),         # eps2
            Fraction(10, 100),         # t_e
            Fraction(10, 100),         # c_e
            Fraction(17, 100),         # r_e
            Fraction(1, 100000),       # eta0
            Fraction(1, 1100),         # claimed m-saving
        ),
    ]

    for name, omega, alpha, delta, theta, eps1, eps2, t_e, c_e, r_e, eta0, claimed_m_save in configs:
        gam = 3 - omega
        assert 0 < gam < 1
        assert 0 < alpha < 1
        assert 0 < delta < Fraction(1, 4)
        assert 0 < theta < 1
        assert 0 < eps1 < eps2 < 1
        assert t_e >= delta
        assert eps2 >= 2 * t_e, f"{name}: eps2 < 2*t_e"
        assert 0 < c_e < 1 - delta
        assert 0 < r_e < 1
        # Strict inequality r_e + t_e < alpha' * (1 - delta) ensures r_macro <= b0^{alpha'} for large m
        assert r_e + t_e < alpha * (1 - delta), f"{name}: r_e + t_e not < alpha*(1-delta)"
        # Ensure 4M << n when m <= n^{31/20}: (31/60)*(1 + t_e) < 1
        assert Fraction(31, 60) * (1 + t_e) < 1, f"{name}: M not o(n) at crossover"

        # 10-Anchor + Jensen template count exponents
        S1 = (1 + delta) * (eps1 + 2 * theta) + 3 * delta
        K1 = (1 + delta) * (eps1 + 3 * theta) + 3 * delta
        S2 = (1 + delta) * (eps2 + 2 * theta) + 3 * delta
        K2 = (1 + delta) * (eps2 + 3 * theta) + 3 * delta

        # Rectangular transitive closure bound: O(n * b0^{1+eta0} + n * r_macro^{1/alpha' + omega' - 2})
        short_closure_top = (1 - delta) * (1 + eta0)
        short_closure_base = (r_e + t_e) * (Fraction(1, 1) / alpha + omega - 2)
        short_closure_crude = (r_e + t_e) * (omega - 1) * (Fraction(1, 1) / alpha)
        assert short_closure_base <= short_closure_crude

        # 18 terms normalized by n * q (every exponent MUST be strictly < 1)
        nq_terms = {
            "01_short_fwd_AC": 1 - delta,
            "02_upmid_long_BGL17": 1 - Fraction(1, 2) * delta,
            "03_mid_per_fwd_FFT": (1 + delta) * (1 - theta),
            "04a_short_closure_top": short_closure_top,
            "04b_short_closure_base": short_closure_base,
            "05_mid_T1_anc_batch": (1 + delta) * (1 - gam) + K1 + r_e + t_e,
            "06_mid_T2_anc_batch": (1 + delta) * (1 - gam) + K2 + r_e + t_e,
            "07_upmid_T2_anc_batch": 1 - gam + eps2 + r_e + t_e - (1 + gam) * delta,
            "08_hper_anc_batch": (1 + t_e) * (1 - gam) + r_e + t_e,
            "09_sper_lper_anc": 1 - eps2 + r_e + t_e,
            "10_mid_sparse_anc": (1 + delta) * (1 - eps2) + r_e + t_e,
            "11_upmid_sparse_anc": 1 - eps2 + r_e + t_e,
            "12_rem1_fwd_scan": (1 + delta) * (1 - eps1),
            "13_compute_H": r_e + t_e,
            "14_T1_complete_scan": 1 + c_e - r_e + K1,
            "15_T1_complete_batch_c": 1 + delta + K1 - gam * c_e,
            "16_T1_complete_batch_t": 1 + (1 + gam) * delta + K1 - gam * t_e,
            "17_mid_anchor_search": S2 - (1 - delta) * (1 - theta),
            "18_upmid_anchor_search": eps2 - 1 - 3 * delta,
        }

        # 7 terms normalized by m = q^3 (every exponent MUST be strictly < 3)
        m_terms = {
            "19_mid_build_M": S2 + 2 * (1 + delta),
            "20_upmid_build_M": 2 + eps2,
            "21_hper_build_M": 2 + 2 * eps2 + t_e,
            "22_mid_T2_anc_pad": 1 + t_e + (1 + delta) * (omega - 1) + S2,
            "23_upmid_T2_anc_pad_lo": 3 - gam + t_e + eps2 - gam * delta,
            "24_upmid_T2_anc_pad_hi": 3 - gam + eps2 + (1 - gam) * t_e,
            "25_hper_anc_pad": 1 + 2 * eps2 + (1 + t_e) * (omega - 1),
        }

        worst_nq_k, worst_nq_v = max(nq_terms.items(), key=lambda kv: kv[1])
        worst_m_k, worst_m_v = max(m_terms.items(), key=lambda kv: kv[1])
        assert worst_nq_v < 1, f"{name}: nq term {worst_nq_k} = {worst_nq_v} >= 1"
        assert worst_m_v < 3, f"{name}: m term {worst_m_k} = {worst_m_v} >= 3"
        # Strict margin above claimed_m_save so polylog(m) is absorbed
        m_save_raw = Fraction(1, 3) * (1 - worst_nq_v)
        assert claimed_m_save < m_save_raw, f"{name}: claimed {claimed_m_save} not < raw {m_save_raw}"
        print(
            f"[PASS] {name}: max_nq={worst_nq_v} ({worst_nq_k}), "
            f"raw_m_save={m_save_raw} > claimed={claimed_m_save}, "
            f"max_m={worst_m_v} ({worst_m_k})"
        )

    # Also verify §7(3) general existence formula AND every intermediate chain inequality across 56 extreme (omega', alpha') corners
    corner_omegas = [
        (2001, 1000), (201, 100), (54, 25), (225, 100), (237, 100), (250, 100), (281, 100), (2999, 1000)
    ]
    corner_alphas = (1, 10, 17, 32, 50, 85, 99)
    for w_num, w_den in corner_omegas:
        for a_num in corner_alphas:
            om = Fraction(w_num, w_den)
            al = Fraction(a_num, 100)
            gm = 3 - om
            assert 0 < gm < 1 and 0 < al < 1
            te = min(Fraction(1, 10) * al, Fraction(1, 10) * gm)
            ce = te
            re = Fraction(3, 2) * te
            e2 = Fraction(26, 10) * te
            dl = Fraction(1, 100) * gm * te
            th = 2 * dl
            e1 = 2 * dl
            et = Fraction(1, 2) * dl
            s1 = (1 + dl) * (e1 + 2 * th) + 3 * dl
            k1 = (1 + dl) * (e1 + 3 * th) + 3 * dl
            s2 = (1 + dl) * (e2 + 2 * th) + 3 * dl
            k2 = (1 + dl) * (e2 + 3 * th) + 3 * dl

            # Side constraints & chain inequalities from PROOF.md §7(3)
            assert e2 > 2 * te
            assert re + te <= Fraction(1, 4) * al < al * (1 - dl)
            t04b = (re + te) * (Fraction(1, 1) / al + om - 2)
            assert t04b < Fraction(1, 4) * al * (Fraction(1, 1) / al + 1) < Fraction(1, 2) < 1
            assert Fraction(31, 60) * (1 + te) < Fraction(341, 600) < 1
            assert k1 < 12 * dl == Fraction(12, 100) * gm * te

            t05 = (1 + dl) * (1 - gm) + k1 + re + te
            t06 = (1 + dl) * (1 - gm) + k2 + re + te
            t07 = 1 - gm + e2 + re + te - (1 + gm) * dl
            t08 = (1 + te) * (1 - gm) + re + te
            t09 = 1 - e2 + re + te
            t10 = (1 + dl) * (1 - e2) + re + te
            t11 = 1 - e2 + re + te
            t14 = 1 + ce - re + k1
            t15 = 1 + dl + k1 - gm * ce
            t16 = 1 + (1 + gm) * dl + k1 - gm * te

            assert t14 < 1 - Fraction(38, 100) * te < 1
            assert max(t15, t16) < 1 - Fraction(86, 100) * gm * te < 1
            chain_05_08 = 1 - gm + Fraction(51, 10) * te + 12 * dl
            assert max(t05, t06, t07, t08) <= chain_05_08 <= 1 - Fraction(49, 100) * gm + Fraction(12, 1000) * gm * gm < 1 - Fraction(47, 100) * gm < 1
            assert max(t09, t10, t11) <= 1 - Fraction(1, 10) * te + dl < 1 - Fraction(9, 100) * te < 1

            nq_all = [
                1 - dl, 1 - Fraction(1, 2) * dl, (1 + dl) * (1 - th), (1 - dl) * (1 + et),
                t04b, t05, t06, t07, t08, t09, t10, t11,
                (1 + dl) * (1 - e1), re + te, t14, t15, t16,
                s2 - (1 - dl) * (1 - th), e2 - 1 - 3 * dl,
            ]
            m_all = [
                s2 + 2 * (1 + dl), 2 + e2, 2 + 2 * e2 + te,
                1 + te + (1 + dl) * (om - 1) + s2,
                3 - gm + te + e2 - gm * dl,
                3 - gm + e2 + (1 - gm) * te,
                1 + 2 * e2 + (1 + te) * (om - 1),
            ]
            t25 = m_all[-1]
            assert max(m_all) <= t25 == 3 - gm + (Fraction(72, 10) - gm) * te < 3 - Fraction(28, 100) * gm < 3
            assert max(nq_all) < 1 and max(m_all) < 3
    print("[PASS] General existence formula & every §7(3) chain inequality verified across all 56 extreme (omega', alpha') corners.")


def smallest_period(s: str) -> int:
    """Exact KMP prefix function => smallest period of nonempty string s."""
    n = len(s)
    if n == 0:
        return 0
    pi = [0] * n
    j = 0
    for i in range(1, n):
        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]
        if s[i] == s[j]:
            j += 1
        pi[i] = j
    return n - pi[-1]


def canonical_rotation(unit: str) -> tuple[str, int]:
    """Return (lexicographically minimal rotation P, offset base_off such that unit[i] == P[(base_off + i) % p])."""
    p = len(unit)
    rots = [unit[k:] + unit[:k] for k in range(p)]
    canon = min(rots)
    k = rots.index(canon)
    # canon[0] = unit[k], so unit[i] = canon[(i - k) % p]
    base_off = (-k) % p
    return canon, base_off


def find_maximal_runs_bruteforce(s: str, min_len: int, p_max: int) -> set[tuple[int, int, int]]:
    """Brute-force exact set of all maximal runs (a, b, p) with b-a >= min_len and smallest period p <= p_max."""
    n = len(s)
    out: set[tuple[int, int, int]] = set()
    for p in range(1, p_max + 1):
        i = 0
        while i < n:
            j = i + p
            while j < n and s[j] == s[j - p]:
                j += 1
            if j - i >= min_len and smallest_period(s[i:j]) == p:
                out.add((i, j, p))
            if j > i + p:
                i = j - p + 1
            else:
                i += 1
    return out


def find_maximal_runs_lce_grid(s: str, qp: int, p_max: int) -> set[tuple[int, int, int]]:
    """Exact zero-deduplication LCE-grid run finder (Lemma 4.1(2)) emitting kept runs iff a > xt - g."""
    assert qp % 4 == 0 and qp >= 8
    assert 1 <= p_max <= qp // 8
    n = len(s)
    g = qp // 4
    min_len = qp // 2
    emitted: list[tuple[int, int, int]] = []

    for xt in range(0, n - g + 1, g):
        kept_at_xt: list[tuple[int, int, int]] = []
        for p in range(1, p_max + 1):
            if xt + p >= n:
                break
            # Forward LCE(xt, xt + p)
            r = 0
            while xt + p + r < n and s[xt + r] == s[xt + p + r]:
                r += 1
            # Backward LCE(xt - 1, xt + p - 1)
            ell = 0
            while xt - 1 - ell >= 0 and s[xt - 1 - ell] == s[xt + p - 1 - ell]:
                ell += 1
            a = xt - ell
            b = xt + p + r
            if b - a >= min_len and b >= xt + g:
                # Check if contained in an earlier kept run at xt with strictly smaller period
                subsumed = False
                for a0, b0, p0 in kept_at_xt:
                    if a0 <= a and b <= b0 and p0 < p:
                        subsumed = True
                        break
                if not subsumed:
                    kept_at_xt.append((a, b, p))
                    assert len(kept_at_xt) <= 2, f"More than 2 kept runs at {xt}: {kept_at_xt}"
                    if a > xt - g:
                        emitted.append((a, b, p))
    out = set(emitted)
    assert len(emitted) == len(out), f"Duplicate run emitted without deduplication: {len(emitted)} vs {len(out)}"
    return out


def build_ten_anchors(W0: str, qp: int, p_max: int) -> list[tuple[int, int]]:
    """Exact implementation of the Constant-Anchor Lemma (at most 10 anchors for r in 0..4)."""
    assert len(W0) == 3 * qp
    assert qp % 2 == 0 and qp >= 16 and 1 <= p_max <= qp // 8
    h = qp // 2
    anchors: list[tuple[int, int]] = []
    for r in range(5):  # r in {0, 1, 2, 3, 4} suffices since L0 <= 6h - 2h = 4h
        pl = r * h
        pr = (r + 1) * h
        p_r = smallest_period(W0[pl:pr])
        if p_r > p_max:
            anchors.append((pl, pr))
        else:
            # Maximal extension [a_r, b_r) inside W0 with period p_r
            a_r = pl
            while a_r > 0 and W0[a_r - 1] == W0[a_r - 1 + p_r]:
                a_r -= 1
            b_r = pr
            while b_r < 3 * qp and W0[b_r] == W0[b_r - p_r]:
                b_r += 1
            if a_r > 0:
                anchors.append((a_r - 1, pr))
            if b_r < 3 * qp:
                anchors.append((pl, b_r + 1))
    assert len(anchors) <= 10
    return anchors


def test_ten_anchor_lemma() -> None:
    """Exhaustive adversarial verification of the Constant-Anchor Lemma on 400 strings."""
    rng = random.Random(20261219)
    total_intervals_checked = 0
    for trial in range(400):
        qp = rng.choice([16, 20, 24, 28, 32])
        p_max = rng.randint(1, qp // 8)
        mode = trial % 6
        if mode == 0:
            # Pure periodic run with 1 mutation at adversarial position
            per = rng.randint(1, p_max)
            unit = "".join(rng.choice("01") for _ in range(per))
            arr = list((unit * (3 * qp // per + 2))[: 3 * qp])
            arr[rng.randrange(3 * qp)] = "2"
            W0 = "".join(arr)
        elif mode == 1:
            # Two adjacent periodic runs with different periods
            p1 = rng.randint(1, p_max)
            p2 = rng.randint(1, p_max)
            u1 = "".join(rng.choice("01") for _ in range(p1))
            u2 = "".join(rng.choice("01") for _ in range(p2))
            cut = rng.randint(1, 3 * qp - 1)
            W0 = (u1 * (cut // p1 + 2))[:cut] + (u2 * ((3 * qp - cut) // p2 + 2))[: 3 * qp - cut]
        elif mode == 2:
            # Periodic with period slightly > p_max
            per = p_max + rng.randint(1, 4)
            unit = "".join(rng.choice("01") for _ in range(per))
            W0 = (unit * (3 * qp // per + 2))[: 3 * qp]
        elif mode == 3:
            # BGKL24 style 0^a 1 0^b 2 0^c
            arr = ["0"] * (3 * qp)
            for _ in range(rng.randint(1, 3)):
                arr[rng.randrange(3 * qp)] = rng.choice("12")
            W0 = "".join(arr)
        elif mode == 4:
            # Random binary string
            W0 = "".join(rng.choice("01") for _ in range(3 * qp))
        else:
            # Pure periodic (no breaks at all -> 0 anchors, 0 non-periodic intervals!)
            per = rng.randint(1, p_max)
            unit = "".join(rng.choice("01") for _ in range(per))
            W0 = (unit * (3 * qp // per + 2))[: 3 * qp]

        anchors = build_ten_anchors(W0, qp, p_max)
        # 1. Every anchor must have smallest_period > p_max
        for u, v in anchors:
            assert 0 <= u < v <= 3 * qp
            sp = smallest_period(W0[u:v])
            assert sp > p_max, f"Anchor [{u},{v}) has period {sp} <= {p_max} in {W0}"

        # 2. EXHAUSTIVE check over ALL subintervals [L0, R0) of length >= qp
        for L0 in range(0, 2 * qp + 1):
            for R0 in range(L0 + qp, 3 * qp + 1):
                if smallest_period(W0[L0:R0]) > p_max:
                    total_intervals_checked += 1
                    hit = any(L0 <= u and v <= R0 for u, v in anchors)
                    assert hit, f"Missed non-periodic interval [{L0},{R0}) in W0={W0}, anchors={anchors}"

    print(
        f"[PASS] Constant-Anchor Lemma (<=10 anchors) verified exhaustively on 400 adversarial strings "
        f"({total_intervals_checked} non-periodic intervals checked, 0 misses)."
    )


def test_lce_runs_overlap_and_multiplicity() -> None:
    """Verify LCE-grid run finder == brute-force exact runs, <=2 coverage, <=4 per block, period preservation, and multiplicity."""
    rng = random.Random(314159)
    for trial in range(200):
        qp = rng.choice([16, 20, 24, 28, 32])
        p_max = rng.randint(1, qp // 8)
        n = rng.randint(3 * qp, 6 * qp)
        parts = []
        while sum(len(x) for x in parts) < n:
            if rng.randrange(10) < 7:
                per = rng.randint(1, p_max + 2)
                unit = "".join(rng.choice("012") for _ in range(per))
                rep = rng.randint(2, qp // per + 3)
                parts.append((unit * rep)[: rng.randint(per, qp + 6)])
            else:
                parts.append("".join(rng.choice("012") for _ in range(rng.randint(1, 5))))
        s = "".join(parts)[:n]

        runs_bf = find_maximal_runs_bruteforce(s, qp // 2, p_max)
        runs_lce = find_maximal_runs_lce_grid(s, qp, p_max)
        assert runs_lce == runs_bf, f"Run finder mismatch: lce-bf={runs_lce - runs_bf}, bf-lce={runs_bf - runs_lce}"

        # <= 2 runs cover any character
        for pos in range(n):
            cov = [r for r in runs_lce if r[0] <= pos < r[1]]
            assert len(cov) <= 2

        # <= 4 runs of length >= qp have endpoints intersecting any qp-block (a < br and b >= bl)
        long_runs = [r for r in runs_lce if r[1] - r[0] >= qp]
        for b in range(n // qp):
            bl, br = b * qp, (b + 1) * qp
            inter = [r for r in long_runs if r[0] < br and r[1] >= bl]
            assert len(inter) <= 4

        # Fine-Wilf period preservation + canonical rotation uniqueness for substrings of length >= qp inside long_runs
        for a, rb, pR in long_runs:
            canon_R, base_off_R = canonical_rotation(s[a : a + pR])
            for _ in range(10):
                j = rng.randint(a, rb - qp)
                i = rng.randint(j + qp, min(rb, j + 2 * qp - 1))
                w = s[j:i]
                pw = smallest_period(w)
                assert pw == pR, f"Period mismatch {pw} != {pR} for {w} inside {s[a:rb]}"
                canon_w, base_off_w = canonical_rotation(w[:pw])
                assert canon_w == canon_R
                assert base_off_w == (base_off_R + j - a) % pR

        # Multiplicity bound for non-run-covered words starting in any qp-block
        c_max = (qp + p_max - 1) // p_max
        for b in range(n // qp):
            bl, br = b * qp, (b + 1) * qp
            counts: dict[str, int] = defaultdict(int)
            for j in range(bl, br):
                for i in range(j + qp, min(n + 1, j + 2 * qp)):
                    if not any(a <= j and i <= rb for a, rb, _ in long_runs):
                        counts[s[j:i]] += 1
            for w, cnt in counts.items():
                assert cnt <= c_max, f"Multiplicity {cnt} > c_max={c_max} for {w}"

    print("[PASS] LCE-grid run finder, <=2 coverage, <=4/block, period preservation, and multiplicity verified on 200 strings.")


def test_cauchy_schwarz_jensen_progress() -> None:
    """Exact Fraction test of the 10-Anchor pivot removal bound >= g(b0) and Cauchy-Schwarz average."""
    rng = random.Random(271828)
    for trial in range(80):
        qp = 16
        p_max = 2
        ell = rng.randint(4, 8)
        n = (ell + 3) * qp
        # Construct string with repeated blocks + periodic pieces + mutations
        motifs = ["".join(rng.choice("01") for _ in range(2 * qp)) for _ in range(3)]
        chunks = []
        while sum(len(x) for x in chunks) < n:
            m_str = list(rng.choice(motifs))
            if rng.randrange(3) == 0:
                m_str[rng.randrange(len(m_str))] = "2"
            chunks.append("".join(m_str))
        s = "".join(chunks)[:n]
        runs = find_maximal_runs_lce_grid(s, qp, p_max)
        long_runs = [r for r in runs if r[1] - r[0] >= qp]

        # Build a dictionary D_q' from substrings of s
        Dq: set[str] = set()
        for _ in range(40):
            j = rng.randrange(0, n - qp)
            i = rng.randint(j + qp, min(n, j + 2 * qp - 1))
            Dq.add(s[j:i])

        for o in (1, 2):
            # Remaining non-run-covered edges per block b in 0..ell-1
            rem_edges: dict[int, set[tuple[int, int]]] = defaultdict(set)
            N_H: dict[int, set[str]] = defaultdict(set)
            for b in range(ell):
                for j in range(b * qp, (b + 1) * qp):
                    for i in range(max((b + o) * qp, j + qp), min((b + o + 1) * qp, j + 2 * qp)):
                        if any(a <= j and i <= rb for a, rb, _ in long_runs):
                            continue
                        w = s[j:i]
                        if w in Dq:
                            rem_edges[b].add((j, i))
                            N_H[b].add(w)

            X_total = sum(len(rem_edges[b]) for b in range(ell))
            if X_total == 0:
                continue

            total_removed_over_all_pivots = 0
            # Global size-2*n timestamp array indexed by b1 * (2*qp) + (delta + qp) (Lemma 4.3)
            seen_ts = [0] * (2 * n)
            round_id = 0
            for b0 in range(ell):
                round_id += 1
                W0 = s[b0 * qp : (b0 + 3) * qp]
                anchors = build_ten_anchors(W0, qp, p_max)
                # Find all (b1, Delta) pairs discovered by anchors
                rects_by_b1: dict[int, list[tuple[int, int]]] = defaultdict(list)
                for u, v in anchors:
                    pat = W0[u:v]
                    start = 0
                    while True:
                        x = s.find(pat, start)
                        if x == -1:
                            break
                        start = x + 1
                        bx = x // qp
                        for b1 in (bx - 2, bx - 1, bx):
                            if 0 <= b1 < ell:
                                delta = u - (x - b1 * qp)
                                if -qp < delta < qp:
                                    ts_idx = b1 * (2 * qp) + (delta + qp)
                                    assert 0 <= ts_idx < 2 * n
                                    if seen_ts[ts_idx] == round_id:
                                        continue
                                    seen_ts[ts_idx] = round_id
                                    # Check anchor interval A_{b1, o} = [(b1+1)*qp - 1, (b1+o)*qp)
                                    a_l = (b1 + 1) * qp - 1
                                    a_r = (b1 + o) * qp
                                    ok = True
                                    for pos in range(a_l, a_r):
                                        pos0 = pos - b1 * qp + delta
                                        assert 0 <= pos0 < 3 * qp
                                        if s[pos] != W0[pos0]:
                                            ok = False
                                            break
                                    if not ok:
                                        continue
                                    lo_clamp = b1 * qp + max(0, -delta)
                                    hi_clamp = min((b1 + o + 1) * qp - 1, (b1 + 3) * qp - delta)
                                    uL = a_l
                                    while uL > lo_clamp and s[uL - 1] == W0[uL - 1 - b1 * qp + delta]:
                                        uL -= 1
                                    uR = a_r
                                    while uR < hi_clamp and s[uR] == W0[uR - b1 * qp + delta]:
                                        uR += 1
                                    assert lo_clamp <= uL <= a_l and a_r <= uR <= hi_clamp
                                    rects_by_b1[b1].append((uL, uR))

                # Count exact remaining edges covered by pivot b0
                removed = 0
                g_b0 = 0
                for b1 in range(ell):
                    g_b0 += len(N_H[b0] & N_H[b1])
                    for j1, i1 in rem_edges[b1]:
                        if any(uL <= j1 and i1 <= uR for uL, uR in rects_by_b1[b1]):
                            removed += 1
                assert removed >= g_b0, f"Pivot b0={b0} removed {removed} < g(b0)={g_b0}"
                total_removed_over_all_pivots += removed

            c_max = (qp + p_max - 1) // p_max
            lhs = Fraction(total_removed_over_all_pivots, ell)
            rhs = Fraction(X_total * X_total, c_max * c_max * ell * len(Dq))
            assert lhs >= rhs, f"Cauchy-Schwarz progress failed: {lhs} < {rhs}"

    print("[PASS] Exhaustive 10-Anchor pivot removal (>= g(b0)) & Cauchy-Schwarz exact Fraction inequality verified on 80 instances.")


def textbook_word_break(s: str, D: set[str], T_init: set[int] | None = None) -> set[int]:
    """Exact textbook O(n^2) Word Break DP starting from T_init (default {0})."""
    n = len(s)
    T = set(T_init) if T_init is not None else {0}
    for i in range(1, n + 1):
        if i in T:
            continue
        for j in range(i):
            if j in T and s[j:i] in D:
                T.add(i)
                break
    return T


def boolean_matmul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    """Exact Boolean matrix multiplication over {0, 1}."""
    r = len(A)
    k = len(B)
    c = len(B[0]) if k > 0 else 0
    out = [[0] * c for _ in range(r)]
    for i in range(r):
        Ai = A[i]
        Oi = out[i]
        for t in range(k):
            if Ai[t]:
                Bt = B[t]
                for j in range(c):
                    if Bt[j]:
                        Oi[j] = 1
    return out


def recursive_closure(E: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    """Exact implementation of Ce Jin's recursive lem:closure for strictly upper-triangular E."""
    n = len(E)
    if n == 0:
        return []
    k = len(B[0])
    if n == 1:
        return [row[:] for row in B]
    mid = n // 2
    E22 = [row[mid:] for row in E[mid:]]
    B2 = [row[:] for row in B[mid:]]
    Y2 = recursive_closure(E22, B2)

    E12 = [row[mid:] for row in E[:mid]]
    prod = boolean_matmul(E12, Y2)
    B1_new = [[B[i][j] | prod[i][j] for j in range(k)] for i in range(mid)]
    E11 = [row[:mid] for row in E[:mid]]
    Y1 = recursive_closure(E11, B1_new)
    return Y1 + Y2


def full_algorithm_simulation(
    s: str,
    D: set[str],
    b0: int,
    q_hi: int,
    M: int,
    c_group: int,
    rng: random.Random,
    T_init: set[int] | None = None,
    start_pos: int = 0,
) -> set[int]:
    """
    Exact end-to-end simulation of the full decomposed Word Break algorithm in PROOF.md:
      - 4M sentinel padding on left & right
      - D_short (< b0): forward AC + backward recursive lem:closure on b0-blocks
      - D_mid ([b0, q_hi)): LCE-grid runs (short/heavy/light), 10-Anchor Tier-1 & Tier-2,
        u_eff = min(u*, a_min) exact uncovered enumeration E_rem1 & G_sparse,
        lem:sample-ancestors backward batching + lem:complete C_g-grouped forward batching
      - D_upmid ([q_hi, 4M)): backward runs + Tier-2 + G_sparse, forward BGL17
      - D_long (>= 4M): BGL17 Jump-Query at multiples of q'/4
    Returns exact reachable subset T intersect [0, len(s)].
    """
    assert b0 >= 1 and (b0 & (b0 - 1)) == 0
    assert q_hi >= b0 and (q_hi & (q_hi - 1)) == 0
    assert M >= q_hi and (M & (M - 1)) == 0

    orig_n = len(s)
    # Pad left by 4M (plus alignment so start_pos maps to an exact multiple of 4M)
    pad_l = 4 * M + ((-start_pos) % (4 * M))
    shift = pad_l
    rem_r = (-(shift + orig_n)) % (4 * M)
    pad_r = rem_r + 8 * M
    sp = "#" * pad_l + s + "#" * pad_r
    N = len(sp)
    assert N % (4 * M) == 0
    num_macro = N // M

    # Filter out empty string and partition D into exact dyadic scales
    D_clean = {w for w in D if len(w) >= 1 and "#" not in w}
    D_short = {w for w in D_clean if len(w) < b0}
    D_by_qp: dict[int, set[str]] = defaultdict(set)
    for w in D_clean:
        if len(w) >= b0:
            qp = 1 << (len(w).bit_length() - 1)
            D_by_qp[qp].add(w)

    mid_scales = [qp for qp in sorted(D_by_qp) if b0 <= qp < q_hi]
    upmid_scales = [qp for qp in sorted(D_by_qp) if q_hi <= qp <= 2 * M]
    long_scales = [qp for qp in sorted(D_by_qp) if qp >= 4 * M]

    # Preprocess each mid and upmid dyadic scale
    scale_data = {}
    for qp in mid_scales + upmid_scales:
        Dq = D_by_qp[qp]
        is_mid = qp < q_hi
        p_max = max(1, qp // 8) if qp >= 16 else 1
        if qp >= 16:
            runs_all = find_maximal_runs_lce_grid(sp, qp, p_max)
        else:
            runs_all = find_maximal_runs_bruteforce(sp, max(2, qp // 2), p_max)
        long_runs = sorted(r for r in runs_all if r[1] - r[0] >= qp)

        # Build canonical periodic lookup table L_{P, alpha}
        L_table: dict[tuple[str, int], set[int]] = defaultdict(set)
        W_count: dict[str, int] = defaultdict(int)
        for w in Dq:
            pw = smallest_period(w)
            if pw <= p_max:
                canon, base_off = canonical_rotation(w[:pw])
                L_table[(canon, base_off)].add(len(w))
                W_count[canon] += 1

        # Partition periodic runs into short / heavy-long / light-long (exercise all 3 branches!)
        p_short_cut = max(1, p_max // 2)
        heavy_cut = 2
        heavy_P = {P for P, cnt in W_count.items() if len(P) > p_short_cut and cnt >= heavy_cut}
        # Precompute phase-shifted template matrices M_P for heavy P
        M_heavy: dict[str, list[list[int]]] = {}
        for P in heavy_P:
            p = len(P)
            mat = [[0] * (4 * qp) for _ in range(4 * qp)]
            for u in range(4 * qp):
                alpha = u % p
                for d in L_table.get((P, alpha), ()):
                    if u + d < 4 * qp:
                        mat[u][u + d] = 1
            M_heavy[P] = mat

        # Compute a_min[i] for each i in 0..N
        a_min = [i for i in range(N + 1)]
        for a, rb, _ in long_runs:
            for i in range(a + 1, rb + 1):
                if a < a_min[i]:
                    a_min[i] = a

        # Non-adaptive random pivot extraction using Constant-Anchor Lemma (Tier 1 & Tier 2)
        ell = N // qp
        tier_data = {}
        for o in (1, 2):
            seen_ts = [0] * (2 * N)
            round_counter = 0

            def extract_pivots(num_rounds: int, prev_u_star: dict[tuple[int, int], int]):
                nonlocal round_counter
                u_star = dict(prev_u_star)
                templates: list[tuple[int, list[list[int]], dict[int, list[tuple[int, int, int]]]]] = []
                # Pick random pivots inside B = {0, ..., ell - 3} overlapping real string
                lo_b = max(0, (shift // qp) - 1)
                hi_b = min(ell - 3, ((shift + orig_n) // qp) + 1)
                if hi_b < lo_b:
                    return templates, u_star
                for _ in range(num_rounds):
                    round_counter += 1
                    b0_piv = rng.randint(lo_b, hi_b)
                    assert 0 <= b0_piv <= ell - 3
                    W0 = sp[b0_piv * qp : (b0_piv + 3) * qp]
                    if qp >= 16:
                        anchors = build_ten_anchors(W0, qp, p_max)
                    else:
                        anchors = [(0, qp)]
                    # Build (3qp+1) x (3qp+1) template matrix M_a
                    M_a = [[0] * (3 * qp + 1) for _ in range(3 * qp + 1)]
                    for u0 in range(3 * qp):
                        for v0 in range(u0 + qp, min(3 * qp + 1, u0 + 2 * qp)):
                            if W0[u0:v0] in Dq:
                                M_a[u0][v0] = 1
                    rects_by_b: dict[int, list[tuple[int, int, int]]] = defaultdict(list)
                    for u, v in anchors:
                        pat = W0[u:v]
                        pos_search = 0
                        while True:
                            x = sp.find(pat, pos_search)
                            if x == -1:
                                break
                            pos_search = x + 1
                            bx = x // qp
                            for b1 in (bx - 2, bx - 1, bx):
                                if 0 <= b1 <= ell - 3:
                                    delta = u - (x - b1 * qp)
                                    if -qp < delta < qp:
                                        ts_idx = b1 * (2 * qp) + (delta + qp)
                                        assert 0 <= ts_idx < 2 * N
                                        if seen_ts[ts_idx] == round_counter:
                                            continue
                                        seen_ts[ts_idx] = round_counter
                                        a_l = (b1 + 1) * qp - 1
                                        a_r = (b1 + o) * qp
                                        ok = True
                                        for pos in range(a_l, a_r):
                                            pos0 = pos - b1 * qp + delta
                                            assert 0 <= pos0 < 3 * qp
                                            if sp[pos] != W0[pos0]:
                                                ok = False
                                                break
                                        if not ok:
                                            continue
                                        lo_clamp = b1 * qp + max(0, -delta)
                                        hi_clamp = min((b1 + o + 1) * qp - 1, (b1 + 3) * qp - delta)
                                        uL = a_l
                                        while uL > lo_clamp and sp[uL - 1] == W0[uL - 1 - b1 * qp + delta]:
                                            uL -= 1
                                        uR = a_r
                                        while uR < hi_clamp and sp[uR] == W0[uR - b1 * qp + delta]:
                                            uR += 1
                                        rects_by_b[b1].append((uL, uR, delta))
                                        for ii in range((b1 + o) * qp, uR + 1):
                                            prev = u_star.get((b1, ii), (b1 + 1) * qp)
                                            if uL < prev:
                                                u_star[(b1, ii)] = uL
                    templates.append((b0_piv, M_a, rects_by_b))
                return templates, u_star

            if is_mid:
                T1_tpls, u_star_1 = extract_pivots(2, {})
                # Enumerate exact E_rem1 using u_eff = min(u_star_1, a_min)
                E_rem1: list[tuple[int, int]] = []
                for b in range(ell - o):
                    for i in range((b + o) * qp, (b + o + 1) * qp):
                        u_eff = min(u_star_1.get((b, i), (b + 1) * qp), a_min[i])
                        for j in range(b * qp, u_eff):
                            if qp <= i - j < 2 * qp and sp[j:i] in Dq:
                                E_rem1.append((j, i))
                T2_tpls, u_star_2 = extract_pivots(2, u_star_1)
                # Filter E_rem1 by j < u_star_2 to get G_sparse
                G_sparse: list[tuple[int, int]] = []
                for j, i in E_rem1:
                    b = j // qp
                    if j < u_star_2.get((b, i), (b + 1) * qp):
                        G_sparse.append((j, i))
                tier_data[o] = (T1_tpls, T2_tpls, E_rem1, G_sparse)
            else:
                T2_tpls, u_star_2 = extract_pivots(2, {})
                G_sparse = []
                for b in range(ell - o):
                    for i in range((b + o) * qp, (b + o + 1) * qp):
                        u_eff = min(u_star_2.get((b, i), (b + 1) * qp), a_min[i])
                        for j in range(b * qp, u_eff):
                            if qp <= i - j < 2 * qp and sp[j:i] in Dq:
                                G_sparse.append((j, i))
                tier_data[o] = ([], T2_tpls, [], G_sparse)

        # Index G_sparse by right endpoint i for backward propagation
        sparse_in: dict[int, list[int]] = defaultdict(list)
        rem1_out: dict[int, list[int]] = defaultdict(list)
        for o in (1, 2):
            _, _, E_rem1, G_sparse = tier_data[o]
            for j, i in G_sparse:
                sparse_in[i].append(j)
            for j, i in E_rem1:
                rem1_out[j].append(i)

        scale_data[qp] = (p_max, p_short_cut, long_runs, L_table, heavy_P, M_heavy, tier_data, sparse_in, rem1_out)

    # Active macro-blocks: start at k0 = (shift + start_pos) // M (k0 >= 4 since shift >= 4*M)
    k0 = (shift + start_pos) // M
    assert (shift + start_pos) % M == 0 and k0 >= 4
    k_end = min(num_macro, (shift + orig_n) // M + 1)

    # Sample R independently on [(k0 - 2)*M, N) (matching PROOF.md §6.1, including lookback for k = k0)
    R_by_macro: dict[int, list[int]] = {}
    R_set: set[int] = set()
    for k in range(k0 - 2, k_end):
        Rk = [v for v in range(k * M, (k + 1) * M) if rng.randrange(3) == 0]
        R_set.update(Rk)
        if k >= k0:
            R_by_macro[k] = Rk

    # ------------------------------------------------------------------
    # PHASE 1: lem:sample-ancestors (synchronized backward pass over all k in [k0, k_end))
    # ------------------------------------------------------------------
    # Y[k] has rows indexed 0..5M-1 representing [(k-4)M, (k+1)M), columns indexed by R_by_macro[k]
    Y: dict[int, list[list[int]]] = {}
    for k in range(k0, k_end):
        rk = len(R_by_macro[k])
        mat = [[0] * rk for _ in range(5 * M)]
        base = (k - 4) * M
        for col, v in enumerate(R_by_macro[k]):
            mat[v - base][col] = 1
        Y[k] = mat

    # Helper: propagate all E_{qp} edges ending in q'-block starting at block_start_k for each k
    def propagate_scale_backward(qp: int, block_starts: dict[int, int], clip_to_Bk: bool = False) -> None:
        _, p_short_cut, long_runs, L_table, heavy_P, M_heavy, tier_data, sparse_in, _ = scale_data[qp]
        for o in (1, 2):
            T1_tpls, T2_tpls, _, _ = tier_data[o]
            all_tpls = T1_tpls + T2_tpls
            # 1. Templates (batched via lem:batch per template a)
            for _, M_a, rects_by_b in all_tpls:
                # Collect columns across all k where block b = (block_start_k // qp) - o is covered
                col_meta = []
                B_cols: list[list[int]] = []
                for k, bs in block_starts.items():
                    rk = len(R_by_macro[k])
                    if rk == 0:
                        continue
                    b_right = bs // qp
                    b = b_right - o
                    if b not in rects_by_b:
                        continue
                    base_k = (k - 4) * M
                    for uL, uR, delta in rects_by_b[b]:
                        for col in range(rk):
                            vec = [0] * (3 * qp + 1)
                            for i in range(bs, min(bs + qp, uR + 1)):
                                if clip_to_Bk and not (k * M <= i < (k + 1) * M):
                                    continue
                                if Y[k][i - base_k][col]:
                                    v0 = i - b * qp + delta
                                    if 0 <= v0 <= 3 * qp:
                                        vec[v0] = 1
                            B_cols.append(vec)
                            col_meta.append((k, b, uL, delta, col))
                if B_cols:
                    # Transpose B_cols to (3qp+1) x P, multiply by M_a
                    P = len(B_cols)
                    B_mat = [[B_cols[c][r] for c in range(P)] for r in range(3 * qp + 1)]
                    res = boolean_matmul(M_a, B_mat)
                    for c_idx, (k, b, uL, delta, col) in enumerate(col_meta):
                        base_k = (k - 4) * M
                        for j in range(uL, (b + 1) * qp):
                            if j < base_k:
                                continue
                            u0 = j - b * qp + delta
                            if 0 <= u0 <= 3 * qp and res[u0][c_idx]:
                                Y[k][j - base_k][col] = 1

            # 2. Periodic runs (short FFT / heavy M_P / light direct)
            # Group heavy-P runs across all k for batched M_P multiplication
            heavy_cols: dict[str, tuple[list[list[int]], list[tuple[int, int, int, int, int, int]]]] = defaultdict(lambda: ([], []))
            for k, bs in block_starts.items():
                rk = len(R_by_macro[k])
                if rk == 0:
                    continue
                base_k = (k - 4) * M
                b = (bs // qp) - o
                ib_lo, ib_hi = bs, bs + qp
                jb_lo, jb_hi = b * qp, (b + 1) * qp
                for a_r, b_r, p_r in long_runs:
                    if not (a_r < ib_hi and b_r >= ib_lo):
                        continue
                    canon, base_off = canonical_rotation(sp[a_r : a_r + p_r])
                    if p_r <= p_short_cut:
                        # Short period: residue-class backward convolution
                        for col in range(rk):
                            for j in range(max(jb_lo, a_r, base_k), min(jb_hi, b_r)):
                                alpha = (base_off + j - a_r) % p_r
                                for d in L_table.get((canon, alpha), ()):
                                    i = j + d
                                    if ib_lo <= i < ib_hi and i <= b_r:
                                        if clip_to_Bk and not (k * M <= i < (k + 1) * M):
                                            continue
                                        if Y[k][i - base_k][col]:
                                            Y[k][j - base_k][col] = 1
                                            break
                    elif canon in heavy_P:
                        # Heavy long period: phase-shifted M_P batching
                        phi = (base_off + jb_lo - a_r) % p_r
                        cols_list, meta_list = heavy_cols[canon]
                        for col in range(rk):
                            vec = [0] * (4 * qp)
                            for i in range(max(ib_lo, a_r), min(ib_hi, b_r + 1)):
                                if clip_to_Bk and not (k * M <= i < (k + 1) * M):
                                    continue
                                if Y[k][i - base_k][col]:
                                    ti = phi + (i - jb_lo)
                                    if 0 <= ti < 4 * qp:
                                        vec[ti] = 1
                            cols_list.append(vec)
                            meta_list.append((k, jb_lo, jb_hi, a_r, b_r, phi, col))
                    else:
                        # Light long period: direct scan
                        for col in range(rk):
                            for j in range(max(jb_lo, a_r, base_k), min(jb_hi, b_r)):
                                alpha = (base_off + j - a_r) % p_r
                                for d in L_table.get((canon, alpha), ()):
                                    i = j + d
                                    if ib_lo <= i < ib_hi and i <= b_r:
                                        if clip_to_Bk and not (k * M <= i < (k + 1) * M):
                                            continue
                                        if Y[k][i - base_k][col]:
                                            Y[k][j - base_k][col] = 1
                                            break

            for canon, (cols_list, meta_list) in heavy_cols.items():
                if not cols_list:
                    continue
                P_cnt = len(cols_list)
                B_mat = [[cols_list[c][r] for c in range(P_cnt)] for r in range(4 * qp)]
                res = boolean_matmul(M_heavy[canon], B_mat)
                for c_idx, (k, jb_lo, jb_hi, a_r, b_r, phi, col) in enumerate(meta_list):
                    base_k = (k - 4) * M
                    for j in range(max(jb_lo, a_r, base_k), min(jb_hi, b_r)):
                        tj = phi + (j - jb_lo)
                        if 0 <= tj < 4 * qp and res[tj][c_idx]:
                            Y[k][j - base_k][col] = 1

        # 3. Sparse edges G_sparse ending in block_starts[k]
        for k, bs in block_starts.items():
            rk = len(R_by_macro[k])
            if rk == 0:
                continue
            base_k = (k - 4) * M
            for i in range(bs, bs + qp):
                if clip_to_Bk and not (k * M <= i < (k + 1) * M):
                    continue
                for j in sparse_in.get(i, ()):
                    if j >= base_k:
                        for col in range(rk):
                            if Y[k][i - base_k][col]:
                                Y[k][j - base_k][col] = 1

    # Synchronized right-to-left b0-block sweep inside every macro-block k
    num_b0 = M // b0
    for s_idx in range(num_b0 - 1, -1, -1):
        # Step A: finalize J_{k, s_idx} via lem:closure (E_short internal) + cross-block E_short
        for k in range(k0, k_end):
            rk = len(R_by_macro[k])
            if rk == 0:
                continue
            base_k = (k - 4) * M
            jl = k * M + s_idx * b0
            jr = jl + b0
            # Build strictly upper-triangular E_{k, s}
            E_int = [[0] * b0 for _ in range(b0)]
            for u in range(b0):
                for v in range(u + 1, b0):
                    if sp[jl + u : jl + v] in D_short:
                        E_int[u][v] = 1
            B_sub = [Y[k][jl + u - base_k][:] for u in range(b0)]
            Y_fin = recursive_closure(E_int, B_sub)
            for u in range(b0):
                Y[k][jl + u - base_k] = Y_fin[u]
            # Propagate cross-block E_short from J_{k, s} into J_{k, s-1}
            jl_prev = jl - b0
            E_cross = [[0] * b0 for _ in range(b0)]
            for u in range(b0):
                for v in range(b0):
                    d_len = (jl + v) - (jl_prev + u)
                    if 1 <= d_len < b0 and sp[jl_prev + u : jl + v] in D_short:
                        E_cross[u][v] = 1
            prod_cross = boolean_matmul(E_cross, Y_fin)
            for u in range(b0):
                row_idx = jl_prev + u - base_k
                for col in range(rk):
                    if prod_cross[u][col]:
                        Y[k][row_idx][col] = 1

        # Step B: propagate all scales qp in [b0, M/2] dividing s_idx * b0
        for qp in mid_scales + upmid_scales:
            if qp <= M // 2 and (s_idx * b0) % qp == 0:
                starts = {k: k * M + s_idx * b0 for k in range(k0, k_end)}
                propagate_scale_backward(qp, starts, clip_to_Bk=False)

    # After s_idx = 0 finishes, propagate qp = M and qp = 2M once
    for qp in upmid_scales:
        if qp == M:
            starts = {k: k * M for k in range(k0, k_end)}
            propagate_scale_backward(qp, starts, clip_to_Bk=False)
        elif qp == 2 * M:
            starts = {k: (k // 2) * (2 * M) for k in range(k0, k_end)}
            propagate_scale_backward(qp, starts, clip_to_Bk=True)

    # DIRECT BIT-FOR-BIT ASSERTION OF lem:sample-ancestors AGAINST BRUTE-FORCE BACKWARD BFS ON G_{<4M}^{(k)}!
    for k in range(k0, k_end):
        rk = len(R_by_macro[k])
        if rk == 0:
            continue
        base_k = (k - 4) * M
        bk_lo = k * M
        bk_hi = (k + 1) * M
        # Build exact backward adjacency list of G_{<4M}^{(k)} (edges of length < 4M ending in B_k)
        in_adj: dict[int, list[int]] = defaultdict(list)
        for i in range(bk_lo, bk_hi):
            for j in range(max(base_k, i - 4 * M + 1), i):
                if sp[j:i] in D_clean:
                    in_adj[i].append(j)
        for col, v in enumerate(R_by_macro[k]):
            # Exact backward BFS from v in G_{<4M}^{(k)}
            exact_anc: set[int] = {v}
            stack = [v]
            while stack:
                cur = stack.pop()
                if bk_lo <= cur < bk_hi:
                    for prev_u in in_adj.get(cur, ()):
                        if prev_u not in exact_anc:
                            exact_anc.add(prev_u)
                            if bk_lo <= prev_u < bk_hi:
                                stack.append(prev_u)
            got_anc = {base_k + row for row in range(5 * M) if Y[k][row][col]}
            assert got_anc == exact_anc, (
                f"Y[k] MISMATCH at macro-block k={k}, v={v}, M={M}: "
                f"missing={sorted(exact_anc - got_anc)[:10]}, extra={sorted(got_anc - exact_anc)[:10]}"
            )

    # ------------------------------------------------------------------
    # PHASE 2: Forward sweep across macro-blocks k = k0 .. k_end - 1
    # ------------------------------------------------------------------
    T: set[int] = set()
    T_long: set[int] = set()
    scale_map: dict[int, int] = {}
    long_scale_map: dict[int, int] = {}

    def add_T(v: int, qp_val: int) -> None:
        if v not in T:
            T.add(v)
            if v > shift:
                scale_map[v] = qp_val

    def add_T_long(v: int, qp_val: int) -> None:
        if v not in T_long:
            T_long.add(v)
            long_scale_map[v] = qp_val

    if T_init is None:
        T.add(shift)
    else:
        for idx in T_init:
            T.add(shift + idx)

    # Pre-run D_long Jump-Queries for all multiples x <= k0 * M of qp // 4
    for qp in long_scales:
        Dq = D_by_qp[qp]
        step = qp // 4
        for x in range(0, k0 * M + 1, step):
            S_q = [j for j in range(max(0, x - 2 * qp + 1), x + 1) if j in T]
            for j in S_q:
                for i in range(max(x + 1, j + qp), min(N + 1, x + 2 * qp + 1, j + 2 * qp)):
                    if sp[j:i] in Dq:
                        add_T_long(i, qp)

    # Pre-run short/mid/upmid jumps starting strictly before k0 * M (only needed when start_pos > 0)
    if start_pos > 0:
        for j in sorted(v for v in T if v < k0 * M):
            for i in range(j + 1, min(N + 1, j + 4 * M)):
                if sp[j:i] in D_clean:
                    add_T(i, 1 << ((i - j).bit_length() - 1))

    H_by_macro: dict[int, set[int]] = {}
    reachable_R_by_macro: dict[int, set[int]] = {}

    for k in range(k0, k_end):
        bk_lo = k * M
        bk_hi = (k + 1) * M
        base_k = (k - 4) * M
        X_init_k = {w for w in range(base_k, bk_lo) if w in T} | {w for w in range(bk_lo, bk_hi) if w in T_long}
        if bk_lo in T:
            X_init_k.add(bk_lo)

        # Compute H inside B_k via S_v intersect X_init_k (lem:compute-H) + already-known R intersect T before bk_lo
        H_k: set[int] = set()
        H_scale: dict[int, int] = {}
        reachable_R_in_k: list[int] = []
        for col, v in enumerate(R_by_macro[k]):
            if any(Y[k][w - base_k][col] for w in X_init_k):
                reachable_R_in_k.append(v)
        reachable_R_by_macro[k] = set(reachable_R_in_k)
        # Also include sampled vertices in [bk_lo - 2*q_hi, bk_lo) that are in T
        active_R = [j for j in range(max(0, bk_lo - 2 * q_hi), bk_lo) if j in R_set and j in T] + reachable_R_in_k
        for j in active_R:
            for qp in mid_scales:
                Dq = D_by_qp[qp]
                for i in range(j + qp, min(N + 1, j + 2 * qp)):
                    if bk_lo <= i < bk_hi and sp[j:i] in Dq:
                        H_k.add(i)
                        if i not in H_scale:
                            H_scale[i] = qp
        H_by_macro[k] = H_k

        # Initialize T inside B_k with T_long union H_k
        for w in range(bk_lo, bk_hi):
            if w in T_long:
                add_T(w, long_scale_map[w])
        for w in H_k:
            add_T(w, H_scale[w])

        # Precompute Tier-1 lem:complete group lists L_j for B_k using exact Boolean MM per (a, group g)
        L_lists: dict[int, list[tuple[int, int, int, int, int, int, int, list[list[int]], list[int]]]] = defaultdict(list)
        for qp in mid_scales:
            _, _, _, _, _, _, tier_data, _, _ = scale_data[qp]
            for o in (1, 2):
                T1_tpls, _, _, _ = tier_data[o]
                # Partition template columns 0..3qp into groups of size <= c_group
                groups = [list(range(g0, min(3 * qp + 1, g0 + c_group))) for g0 in range(0, 3 * qp + 1, c_group)]
                b_right_lo = bk_lo // qp
                b_right_hi = bk_hi // qp
                for _, M_a, rects_by_b in T1_tpls:
                    occ_list = []
                    for b_right in range(b_right_lo, b_right_hi):
                        b = b_right - o
                        if b in rects_by_b:
                            for uL, uR, delta in rects_by_b[b]:
                                occ_list.append((b, b_right, uL, uR, delta))
                    if not occ_list:
                        continue
                    P_a = len(occ_list)
                    for C_g in groups:
                        # Submatrix M_a[:, C_g] of size (3qp+1) x |C_g|
                        M_sub = [[M_a[u0][v0] for v0 in C_g] for u0 in range(3 * qp + 1)]
                        D_mat = [[0] * P_a for _ in range(len(C_g))]
                        for p_idx, (b, b_right, uL, uR, delta) in enumerate(occ_list):
                            ilo = b_right * qp
                            active_v0 = {
                                i - b * qp + delta
                                for i in range(ilo, uR + 1)
                                if i not in H_k
                            }
                            for gi, v0 in enumerate(C_g):
                                if v0 in active_v0:
                                    D_mat[gi][p_idx] = 1
                        out_mat = boolean_matmul(M_sub, D_mat)
                        for p_idx, (b, b_right, uL, uR, delta) in enumerate(occ_list):
                            ilo = b_right * qp
                            for j in range(uL, (b + 1) * qp):
                                u0 = j - b * qp + delta
                                if 0 <= u0 <= 3 * qp and out_mat[u0][p_idx]:
                                    L_lists[j].append((qp, b, uL, ilo, uR, delta, u0, M_a, C_g))

        # First scan L_lists for already-known j in T before bk_lo
        for j in range(max(0, bk_lo - 2 * q_hi), bk_lo):
            if j in T:
                for qp, b, uL, ilo, uR, delta, u0, M_a, C_g in L_lists.get(j, ()):
                    for v0 in C_g:
                        if M_a[u0][v0]:
                            i = v0 + b * qp - delta
                            if ilo <= i <= uR:
                                add_T(i, qp)

        # Sequential left-to-right sweep x = bk_lo .. bk_hi - 1
        for x in range(bk_lo, bk_hi):
            if x in T:
                # 1. D_short edges out of x
                for i in range(x + 1, min(N + 1, x + b0)):
                    if sp[x:i] in D_short:
                        add_T(i, 1 << ((i - x).bit_length() - 1))
                # 2. Tier-1 group scans L_lists[x]
                for qp, b, uL, ilo, uR, delta, u0, M_a, C_g in L_lists.get(x, ()):
                    for v0 in C_g:
                        if M_a[u0][v0]:
                            i = v0 + b * qp - delta
                            if ilo <= i <= uR:
                                add_T(i, qp)
                # 3. E_rem1 (Tier-2 + G_sparse) direct scan out of x
                for qp in mid_scales:
                    _, _, _, _, _, _, _, _, rem1_out = scale_data[qp]
                    for i in rem1_out.get(x, ()):
                        add_T(i, qp)

            # 4. D_mid periodic runs at multiples x of qp
            for qp in mid_scales:
                if x % qp == 0:
                    _, _, long_runs, L_table, _, _, _, _, _ = scale_data[qp]
                    for a_r, b_r, p_r in long_runs:
                        if a_r <= x < b_r:
                            canon, base_off = canonical_rotation(sp[a_r : a_r + p_r])
                            for j in range(max(a_r, x - 2 * qp + 1), x + 1):
                                if j in T:
                                    alpha = (base_off + j - a_r) % p_r
                                    for d in L_table.get((canon, alpha), ()):
                                        if j + d <= b_r and j + d > x:
                                            add_T(j + d, qp)

            # 5. D_upmid BGL17 Jump-Queries at multiples x of qp
            for qp in upmid_scales:
                if x % qp == 0:
                    Dq = D_by_qp[qp]
                    for j in range(max(0, x - 2 * qp + 1), x + 1):
                        if j in T:
                            for i in range(max(x + 1, j + qp), min(N + 1, x + 2 * qp + 1, j + 2 * qp)):
                                if sp[j:i] in Dq:
                                    add_T(i, qp)

            # 6. D_long BGL17 Jump-Queries at multiples x of qp // 4 (populates T_long for future macro-blocks!)
            for qp in long_scales:
                if x % (qp // 4) == 0:
                    Dq = D_by_qp[qp]
                    for j in range(max(0, x - 2 * qp + 1), x + 1):
                        if j in T:
                            for i in range(max(x + 1, j + qp), min(N + 1, x + 2 * qp + 1, j + 2 * qp)):
                                if sp[j:i] in Dq:
                                    add_T_long(i, qp)

    # DIRECT ASSERTION OF HITTING-SET DOMAIN & COVERAGE INVARIANT (PROOF.md §6.1 / §6.3, incl. start_pos > 0!)
    for k in range(k0, k_end):
        bk_lo = k * M
        bk_hi = (k + 1) * M
        assert reachable_R_by_macro[k] == {v for v in R_by_macro[k] if v in T}, (
            f"lem:compute-H reachable_R mismatch at k={k}"
        )
        for qp in mid_scales:
            Dq = D_by_qp[qp]
            _, _, _, _, _, _, tier_data, _, _ = scale_data[qp]
            b_right_lo = bk_lo // qp
            b_right_hi = bk_hi // qp
            for o in (1, 2):
                T1_tpls, _, _, _ = tier_data[o]
                for _, _, rects_by_b in T1_tpls:
                    for b_right in range(b_right_lo, b_right_hi):
                        b = b_right - o
                        for uL, uR, _ in rects_by_b.get(b, ()):
                            for j in range(uL, (b + 1) * qp):
                                if j not in T:
                                    continue
                                for i in range(max(b_right * qp, j + qp), min(uR + 1, j + 2 * qp)):
                                    if sp[j:i] in Dq:
                                        assert j >= (k0 - 2) * M, (
                                            f"Tier-1 tail j={j} outside sampled domain [{(k0 - 2) * M}, {N})"
                                        )
                                        if j in R_set:
                                            assert i in H_by_macro[k], (
                                                f"Hitting-set miss: sampled j={j} in T has Tier-1 edge to i={i} not in H_{k}"
                                            )

    T_out = {v - shift for v in T if shift <= v <= shift + orig_n}
    scale_out = {v - shift: qv for v, qv in scale_map.items() if shift < v <= shift + orig_n}
    return T_out, scale_out


def reconstruct_witness_via_rev_trie(s: str, D: set[str], T: set[int], scale_map: dict[int, int]) -> list[str]:
    """Exact implementation of §6.3 O(n) witness reconstruction using a reversed trie of D and scale[i]."""
    # Build reversed trie T_rev of D
    children: list[dict[str, int]] = [{}]
    marked: list[bool] = [False]
    for w in D:
        if not w:
            continue
        u = 0
        for ch in reversed(w):
            nxt = children[u].get(ch)
            if nxt is None:
                nxt = len(children)
                children[u][ch] = nxt
                children.append({})
                marked.append(False)
            u = nxt
        marked[u] = True

    n = len(s)
    assert n in T
    words_rev: list[str] = []
    total_steps = 0
    i = n
    while i > 0:
        qp = scale_map[i]
        u = 0
        found_d = -1
        max_d = min(i, 2 * qp - 1)
        for d in range(1, max_d + 1):
            total_steps += 1
            ch = s[i - d]
            nxt = children[u].get(ch)
            if nxt is None:
                break
            u = nxt
            if d >= qp and marked[u] and (i - d) in T:
                found_d = d
                break
        assert found_d >= qp, f"Witness reconstruction failed at i={i}, qp={qp}"
        words_rev.append(s[i - found_d : i])
        i -= found_d
    assert total_steps <= 2 * n, f"Witness reconstruction exceeded 2n steps: {total_steps} > {2 * n}"
    words_rev.reverse()
    assert "".join(words_rev) == s and all(w in D for w in words_rev)
    return words_rev


def test_end_to_end_full_algorithm() -> None:
    """Verify full macro-block + lem:closure + periodic + 10-Anchor + lem:complete + windowing + witness reconstruction on 140 cases."""
    rng = random.Random(202612)
    yes_reconstructed = 0
    for case in range(120):
        mode = case % 6
        if mode == 0:
            # BGKL24 colored-walk instance
            nv = rng.randint(4, 6)
            steps = rng.randint(4, 7)
            E1 = {(rng.randrange(nv), rng.randrange(nv)) for _ in range(nv * 2)}
            E2 = {(rng.randrange(nv), rng.randrange(nv)) for _ in range(nv * 2)}
            seq = [rng.choice("12") for _ in range(steps)]
            s_idx = rng.randrange(nv)
            t_idx = rng.randrange(nv)
            s = "0" * s_idx + ("0" * nv).join(seq) + "0" * (nv - t_idx)
            D = {"0" * u + "1" + "0" * (nv - v) for u, v in E1} | {
                "0" * u + "2" + "0" * (nv - v) for u, v in E2
            }
            b0, q_hi, M, c_group = 4, 8, 8, 2
        elif mode == 1:
            # Multi-scale short + mid + upmid + long hybrid
            n = rng.randint(48, 72)
            s = "".join(rng.choice("01") for _ in range(n))
            D = set()
            for _ in range(45):
                ln = rng.randint(1, min(n, 40))
                pos = rng.randint(0, n - ln)
                D.add(s[pos : pos + ln])
            b0, q_hi, M, c_group = 4, 8, 8, 3
        elif mode == 2:
            # Periodic runs + mutations + dense words exercising short/heavy/light periods
            unit = rng.choice(["0", "01", "001", "0110"])
            s = (unit * 25)[: rng.randint(50, 75)]
            arr = list(s)
            for _ in range(rng.randint(0, 4)):
                arr[rng.randrange(len(arr))] = "2"
            s = "".join(arr)
            D = set()
            for _ in range(60):
                ln = rng.randint(1, min(len(s), 42))
                pos = rng.randint(0, len(s) - ln)
                D.add(s[pos : pos + ln])
            b0, q_hi, M, c_group = 4, 8, 8, 2
        elif mode == 3:
            # All 4 regimes active simultaneously: b0=4, q_hi=8, M=16 (D_short <4, D_mid [4,8), D_upmid [8,64) incl. qp=8,16=M,32=2M, D_long >=64)!
            n = 112
            motif = "00001000000020001000"
            s = "".join(rng.choice([motif, motif[1:] + "0", "0" + motif[:-1]]) for _ in range(6))[:n]
            D = set()
            for _ in range(70):
                ln = rng.randint(1, min(n, 80))
                pos = rng.randint(0, n - ln)
                D.add(s[pos : pos + ln])
            b0, q_hi, M, c_group = 4, 8, 16, 3
        elif mode == 4:
            # Exercise 10-Anchor lemma directly inside D_mid (qp=16, Tier-1 + Tier-2 + lem:complete + heavy/light periods)!
            n = 112
            motif = "00001000000020001000"
            s = "".join(rng.choice([motif, motif[1:] + "0", "0" + motif[:-1]]) for _ in range(6))[:n]
            D = set()
            for _ in range(70):
                ln = rng.randint(1, min(n, 48))
                pos = rng.randint(0, n - ln)
                D.add(s[pos : pos + ln])
            b0, q_hi, M, c_group = 16, 32, 32, 4
        else:
            # Edge cases: empty D, unsolvable, single chars, exact length boundaries
            n = rng.randint(1, 40)
            s = "".join(rng.choice("ab") for _ in range(n))
            D = {rng.choice("ab") * rng.randint(1, 20) for _ in range(rng.randint(0, 15))}
            b0, q_hi, M, c_group = 4, 8, 8, 2

        got, scale_got = full_algorithm_simulation(s, D, b0, q_hi, M, c_group, rng)
        exp = textbook_word_break(s, D)
        assert got == exp, f"MISMATCH case={case} mode={mode}: got={sorted(got)} exp={sorted(exp)}"
        if len(s) in got:
            reconstruct_witness_via_rev_trie(s, D, got, scale_got)
            yes_reconstructed += 1

    # Additional 20 multi-window T_init propagation tests (simulating the n > 2 m^2 windowing regime)
    for wcase in range(20):
        n = 96
        max_len = 16
        chunk = 24
        s = "".join(rng.choice("01") for _ in range(n))
        D = set()
        for _ in range(50):
            ln = rng.randint(1, max_len)
            pos = rng.randint(0, n - ln)
            D.add(s[pos : pos + ln])

        # Run windowed propagation with overlap max_len
        T_global: set[int] = {0}
        scale_global: dict[int, int] = {}
        for start in range(0, n, chunk):
            win_l = max(0, start - max_len)
            win_r = min(n, start + chunk)
            s_win = s[win_l:win_r]
            T_init_win = {v - win_l for v in T_global if win_l <= v <= start}
            T_win, scale_win = full_algorithm_simulation(
                s_win, D, b0=4, q_hi=8, M=8, c_group=2, rng=rng, T_init=T_init_win, start_pos=start - win_l
            )
            for v in T_win:
                gv = win_l + v
                if gv not in T_global:
                    T_global.add(gv)
                    if v in scale_win:
                        scale_global[gv] = scale_win[v]
        exp = textbook_word_break(s, D)
        assert T_global == exp, f"WINDOW MISMATCH wcase={wcase}: got={sorted(T_global)} exp={sorted(exp)}"
        if n in T_global:
            reconstruct_witness_via_rev_trie(s, D, T_global, scale_global)
            yes_reconstructed += 1

    print(
        f"[PASS] Full end-to-end macro-block + bit-for-bit Y[k] BFS + hitting-set domain/coverage + "
        f"lem:closure + periodic + 10-Anchor + lem:complete + windowing + O(n) witness reconstruction "
        f"({yes_reconstructed} YES partitions reconstructed in <=2n trie steps) verified on 140/140 cases."
    )


if __name__ == "__main__":
    assert_zero_floats_in_self()
    verify_all_exponents()
    test_ten_anchor_lemma()
    test_lce_runs_overlap_and_multiplicity()
    test_cauchy_schwarz_jensen_progress()
    test_end_to_end_full_algorithm()
    print("PASS")
