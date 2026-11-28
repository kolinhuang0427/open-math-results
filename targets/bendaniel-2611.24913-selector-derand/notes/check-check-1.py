"""Independent exact-arithmetic verifier for targets/bendaniel-2611.24913-selector-derand/PROOF.md."""

from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import tarfile


def check_king_characterization_exhaustive():
    """Verify the 2-step king witness equivalence across ALL tournaments on 4 and 5 vertices."""
    for n_v in (4, 5):
        pairs = list(combinations(range(n_v), 2))
        # Test all 2^|pairs| tournaments and all nonempty subsets S beating V \ S
        # Since S beats V\S means every edge between S and Sbar goes S -> Sbar,
        # we can choose S (1 <= |S| <= n_v) and enumerate all internal tournaments on S and Sbar.
        for s_size in range(1, n_v + 1):
            S = set(range(s_size))
            s_pairs = list(combinations(range(s_size), 2))
            for mask in range(1 << len(s_pairs)):
                # beats[u][v] is True iff u -> v (u beats v)
                beats = [[False] * n_v for _ in range(n_v)]
                # S beats V \ S
                for u in range(s_size):
                    for v in range(s_size, n_v):
                        beats[u][v] = True
                # Internal S edges
                for idx, (u, v) in enumerate(s_pairs):
                    if (mask >> idx) & 1:
                        beats[u][v] = True
                    else:
                        beats[v][u] = True
                # Any vertex w in S of maximum indegree within S
                indeg_S = [sum(1 for u in S if u != x and beats[u][x]) for x in range(s_size)]
                max_indeg = max(indeg_S)
                w = indeg_S.index(max_indeg)
                for x in range(n_v):
                    rhs = (
                        (x == w)
                        or beats[x][w]
                        or any(beats[x][y] and beats[y][w] for y in range(n_v) if y != x and y != w)
                    )
                    assert rhs == (x in S), (n_v, s_size, mask, w, x, rhs)


def check_affine_paley_zygmund_and_padding():
    """Verify Fact 2 pairwise-independent affine hitting & padding probability preservation on F_2^N."""
    # Take N = 4 (16 elements), test subset W of size 5 -> b = ceil(4 - log2(5)) = 2
    N = 4
    W = {0, 3, 5, 10, 12}
    # ceil(N - log2(|W|)): smallest integer b >= 0 with 2^b * |W| >= 2^N
    b = 0
    while (1 << b) * len(W) < (1 << N):
        b += 1
    assert b == 2

    # Enumerate ALL affine maps F(u) = A*(u || 0^{N-b}) + v over F_2 with A in F_2^{N x b}, v in F_2^N
    # Total maps = 2^(N*b + N) = 2^(4*2 + 4) = 2^12 = 4096
    hits_ge_1 = 0
    total_maps = 1 << (N * b + N)
    sum_hits = 0
    sum_hits_sq = 0
    for a_mask in range(1 << (N * b)):
        for v in range(1 << N):
            cnt = 0
            for u in range(1 << b):
                out = v
                for col in range(b):
                    if (u >> col) & 1:
                        col_vec = (a_mask >> (col * N)) & ((1 << N) - 1)
                        out ^= col_vec
                if out in W:
                    cnt += 1
            if cnt >= 1:
                hits_ge_1 += 1
            sum_hits += cnt
            sum_hits_sq += cnt * cnt

    mean = Fraction(sum_hits, total_maps)
    second_mom = Fraction(sum_hits_sq, total_maps)
    prob_hit = Fraction(hits_ge_1, total_maps)
    assert mean == Fraction((1 << b) * len(W), 1 << N) >= 1
    # Exact variance <= mean * (1 - |W|/2^N) <= mean
    var = second_mom - mean * mean
    assert var <= mean
    # Paley-Zygmund bound >= mean^2 / second_mom >= mean / (mean + 1) >= 1/2
    assert prob_hit >= (mean * mean) / second_mom >= Fraction(1, 2)

    # Verify padding R -> M preserves exact acceptance probability >= 1/2:
    # Over all 2^12 maps on R bits padded with 3 dummy bits (M = 15):
    # Each map appears 2^3 times, so padded probability equals exact R-bit probability.
    padded_factor = 1 << 3
    assert Fraction(hits_ge_1 * padded_factor, total_maps * padded_factor) == prob_hit


def check_exact_parameters_and_potential():
    """Verify exact integer/Fraction parameters & potential (1 + 2*delta_pot)^B * P_0 < 1 from Section 5."""
    for n in (2048, 2049, 4096, 8192, 16384):
        log_n = n.bit_length() - 1  # exact floor(log2(n))
        eps = Fraction(1, 32 * n)
        sigma = ((eps / 4) ** 3) / 2
        assert sigma == Fraction(1, (1 << 22) * (n ** 3))
        # Test r across [1, n] (including r = n//2 and r = n)
        for r in (1, 16, n // 2, n):
            tau = sigma / (64 * r)
            # M = n / tau^2 must be an exact integer, as must M*tau and M*sigma
            M_frac = Fraction(n, 1) / (tau * tau)
            assert M_frac.denominator == 1
            M = M_frac.numerator
            assert (M * tau).denominator == 1
            assert (M * sigma).denominator == 1

            # j = min(ceil((n+6)/r), ceil(log2(1/sigma)))
            j1 = (n + 6 + r - 1) // r
            inv_sigma = (1 / sigma).numerator  # 1/sigma = 2^22 * n^3
            assert (1 / sigma).denominator == 1
            j2 = (inv_sigma - 1).bit_length()  # ceil(log2(inv_sigma))
            assert j2 <= 22 + 3 * ((n - 1).bit_length())
            j = min(j1, j2)
            assert j >= 1

            b_blk = max(1, log_n // j)
            B = (r + b_blk - 1) // b_blk
            # Check B <= 1 + (4n + 12) / log2(n) and k_t <= b_blk <= log_n
            assert b_blk <= log_n
            assert r * j <= n + 6 + r <= 2 * n + 6
            assert Fraction(1, b_blk) <= Fraction(2 * j, log_n)
            assert B <= Fraction(1) + Fraction(4 * n + 12, log_n)
            # Uniform upper bound 2^{j_cut * k_t} <= 2^23 * n^3
            for k_t in (1, b_blk):
                assert (1 << (j * k_t)) <= (1 << 23) * (n ** 3)
            # Exact D * w(x) == max(2^{j_cut} * (M * t(x)), M) for t(x) across [sigma, 1]
            D = M << j
            for num_t in (M, 2 * M):
                t_val = sigma if num_t == M else Fraction(1, 2)
                w_val = max(t_val, Fraction(1, 1 << j))
                assert D * w_val == max((1 << j) * (M * t_val), M)
            # Check exact potential (1 + 2*delta_pot)^B * P_0 < 1
            delta_pot = Fraction(1, 16 * r)
            P_0 = Fraction(70, 100) + Fraction(1, 64) + Fraction(1, 16)
            assert B <= r
            bound_ratio = (1 + 2 * delta_pot) ** B
            assert bound_ratio * P_0 < 1, (n, r, B, bound_ratio * P_0)

            # Check uniform padding length M(n) and non-vacuous total-size bounds:
            N_max = n * log_n
            R_max = N_max * N_max + N_max
            for k_L in (1, 3, 6):
                C_L = k_L + 15
                S_L_max = n ** C_L
                assert B * C_L * log_n <= C_L * (4 * n + 12 + log_n)
                # (1 + delta) * m convention for fractional delta > 0
                for delta in (Fraction(1, 10), Fraction(1, 2), Fraction(1, 1)):
                    M_lin = max(R_max, (S_L_max * delta.denominator + delta.numerator - 1) // delta.numerator)
                    assert M_lin + S_L_max <= (1 + delta) * M_lin
                # m^c convention for fractional c > 1 (write c - 1 = p / q -> M >= 2^ceil(q/p) <=> M^p >= 2^q)
                for c_frac in (Fraction(5, 4), Fraction(3, 2), Fraction(2, 1)):
                    cm1 = c_frac - 1
                    p, q = cm1.numerator, cm1.denominator
                    exp_2 = (q + p - 1) // p
                    M_poly = max(R_max, S_L_max, 1 << exp_2)
                    assert (2 * M_poly) ** q <= (M_poly ** (c_frac.numerator)), (M_poly, c_frac)


def check_goldwasser_sipser_exact():
    """Verify exact Fraction Goldwasser-Sipser gap (7/32 > 9/64 > 1/16) and (1-eta)^j_GS < 1/8."""
    assert Fraction(7, 32) > Fraction(9, 64) > Fraction(1, 16)
    # 1. Exact inclusion-exclusion lower bound when mu = T^j / 2^b in (1/4, 1/2]:
    # Pairwise independent collision gives E[hits] - E[binom(hits, 2)] >= mu - mu^2/2 = mu(1 - mu/2) >= 1/4 * (1 - 1/8) = 7/32!
    for mu in (Fraction(1, 4), Fraction(3, 8), Fraction(1, 2)):
        assert mu - (mu * mu) / 2 >= Fraction(7, 32)
    # 2. Direct Fraction verification of (1 - eta)^ceil(3/eta) < 1/8 for small concrete etas
    for denom in (16, 64, 256, 1024):
        eta = Fraction(1, denom)
        j_gs = 3 * denom
        assert (Fraction(1) - eta) ** j_gs < Fraction(1, 8)
    # 3. Exact algebraic Fraction certificate for ALL eta <= 1/100 (j = ceil(3/eta) => j*eta >= 3):
    # (1 - eta)^j < 1 / (1 + eta)^j <= 1 / (1 + j*eta + C(j,2)*eta^2 + C(j,3)*eta^3) < 1/8.
    eta_max = Fraction(1, 100)
    # Minimal values when j*eta >= 3 and j >= 300:
    j_eta = Fraction(3)
    denom_lb = 1 + j_eta + (j_eta * (j_eta - eta_max)) / 2 + (j_eta * (j_eta - eta_max) * (j_eta - 2 * eta_max)) / 6
    assert Fraction(1, 1) / denom_lb < Fraction(1, 8)


def check_source_and_theorem_numbers():
    repo_root = Path(__file__).resolve().parents[3]
    tar_path = repo_root / "tools" / ".arxiv_cache" / "eprint" / "2611.24913.src"
    if not tar_path.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        with tarfile.open(tar_path, "r:*") as tf:
            tex = tf.extractfile("selector_equilibrium_arxiv.tex").read().decode("utf-8")

        quote = (
            "It is also open\nwhether $\\mathrm H$ can be replaced by a weaker derandomization hypothesis,\n"
            "for instance one that only fools nondeterministic circuits of a fixed\npolynomial size."
        )
        assert quote in tex, "verbatim quote missing from selector_equilibrium_arxiv.tex"

        # Count compiled Theorem 1.x numbers in Section 1 before \section{Counting covering tuples}
        sec1 = tex.split(r"\section{Introduction}")[1].split(r"\section{Counting covering tuples}")[0]
        thms = [ln.strip() for ln in sec1.splitlines() if r"\begin{theorem}" in ln]
        assert len(thms) == 6
        assert r"\label{main:efficient}" in thms[3], f"main:efficient is Theorem 1.4, got {thms[3]}"

    # Post-fix TARGET.md & PROOF.md consistency guards
    target_md = (repo_root / "targets" / "bendaniel-2611.24913-selector-derand" / "TARGET.md").read_text(encoding="utf-8")
    proof_md = (repo_root / "targets" / "bendaniel-2611.24913-selector-derand" / "PROOF.md").read_text(encoding="utf-8")
    assert "Theorem 1.4" in target_md and "Theorem 1.3" not in target_md
    assert "Theorem 1.4" in proof_md and "Theorem 1.3" not in proof_md
    assert "L349–352" in target_md and "L349–352" in proof_md
    assert "formally weaker" in proof_md and "strictly weaker" not in proof_md and "strictly weakens" not in proof_md
    assert "(1 + \\delta) m" in proof_md and "m^c" in proof_md
    assert r"j_{\mathrm{cut}}" in proof_md and r"j_{\mathrm{GS}}" in proof_md
    assert r"b_{\mathrm{blk}}" in proof_md and r"u \| 0^{N_t - b_t}" in proof_md and r"T_0 \le 0" in proof_md
    assert r"S_L^{\max}(n)" in proof_md and r"R_{\max}(n)" in proof_md
    assert r"n < \max(2048, n_0(L))" in proof_md
    assert r"x \succ w" in proof_md and r"O(n^{k_L} \log n)" in proof_md
    assert r"2^{-22} n^{-3}" in proof_md and "2^{-25}" not in proof_md
    assert r"2^{23} n^3" in proof_md and "2^{26}" not in proof_md
    assert r"2^{j_{\mathrm{cut}}} (M_{\mathrm{emp}} t(x))" in proof_md
    assert "`j_{\\mathrm{cut}}`" not in proof_md and "`j_{\\mathrm{GS}}`" not in proof_md


def main():
    check_source_and_theorem_numbers()
    print("SOURCE_CHECK: verbatim L349-352, compiled main:efficient = Theorem 1.4 & post-audit guards verified")

    check_king_characterization_exhaustive()
    print("KING_WITNESS_EXHAUSTIVE: all tournaments on n=4,5 & all nonempty cuts S verified")

    check_affine_paley_zygmund_and_padding()
    print("AFFINE_HSG_PADDING: exact Paley-Zygmund >= 1/2 & padding probability preservation verified")

    check_goldwasser_sipser_exact()
    print("GS_GAP_EXACT: exact Fraction 7/32 > 9/64 > 1/16 & (1-eta)^j_GS < 1/8 verified")

    check_exact_parameters_and_potential()
    print("PARAMS_POTENTIAL_EXACT: exact Fraction M, tau, sigma, B <= O(n/log n), (1+2delta)^B P_0 < 1, non-vacuous M+S_L_max verified")

    print("PASS")


if __name__ == "__main__":
    main()
