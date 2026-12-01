"""Exact integer verification for bienvenu-1310.5133-w2r-ex-nihilo."""

import ast
import pathlib


def run_suite_0() -> None:
    """AST self-audit: zero floats, zero division ops, zero random imports."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    lines = len(src.splitlines())
    floats = []
    divs = []
    randoms = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats.append(node.lineno)
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            divs.append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Mod)):
            divs.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if "random" in alias.name:
                    randoms.append(node.lineno)
        elif isinstance(node, ast.ImportFrom) and node.module and "random" in node.module:
            randoms.append(node.lineno)
    assert not floats, f"Floats found on lines: {floats}"
    assert not divs, f"Division/mod ops found on lines: {divs}"
    assert not randoms, f"Random imports found on lines: {randoms}"
    print(f"[Suite 0] AST audit PASS (lines={lines}, floats=0, divs=0, random=0)")


def interleave_bits(alpha: str, beta: str) -> str:
    """Return bitwise interleaving alpha (+) beta for equal-length bitstrings."""
    assert len(alpha) == len(beta)
    out = []
    for a_bit, b_bit in zip(alpha, beta):
        out.append(a_bit)
        out.append(b_bit)
    return "".join(out)


def all_strings(length: int) -> list[str]:
    """Generate all binary strings of exact length."""
    res = [""]
    for _ in range(length):
        res = [s + b for s in res for b in ("0", "1")]
    return res


def k_changed(k_hist: list[str], u: int, s: int, t_max: int) -> bool:
    """Check if K_t[:u] != K_s[:u] for some t in (s, t_max]."""
    ref = k_hist[s][:u]
    for t in range(s + 1, min(t_max + 1, len(k_hist))):
        if k_hist[t][:u] != ref:
            return True
    return False


def in_s_m_L(
    spec: tuple[int, int, int, str] | None,
    k_hist: list[str],
    alpha: str,
    beta: str,
    L: int,
) -> bool:
    """Exact finite evaluation of clopen membership (alpha x beta) <= S_{m, L}."""
    assert len(alpha) == L and len(beta) == L
    if spec is None:
        return True
    n, s, u, sigma = spec
    req_len = max(n + 1, len(sigma))
    if L < req_len:
        return False
    if k_changed(k_hist, u, s, s + L):
        return True
    banned_a = ("0" * n) + "1"
    in_banned = alpha.startswith(banned_a) and beta.startswith(sigma)
    return not in_banned


def run_suite_1() -> None:
    """Verify finite Phi construction, monotonicity, compatibility, and semi-measure laws."""
    # Mock non-decreasing approximation K_s (mind-change on bit 0 at t=2, stabilizes at t>=2)
    k_hist = [
        "0000",  # s=0
        "0000",  # s=1
        "1000",  # s=2: bit 0 changes!
        "1000",  # s=3
        "1010",  # s=4: bit 2 changes!
        "1010",  # s=5
        "1010",  # s=6
        "1010",  # s=7
        "1010",  # s=8
        "1010",  # s=9
    ]
    # Specs for m = 0..4:
    # m=0: false oracle prediction at s=0, u=1 (invalidated at t=2), banning sigma="01" for n=0
    # m=1: true prediction at s=2, u=2 (K_t[:2]="10" forever), banning sigma="0" for n=0
    # m=2: true prediction at s=4, u=3 (K_t[:3]="101" forever), banning sigma="01" for n=1
    # m=3: None (non-halting W computation -> S_{3,L} = full space)
    # m=4: true prediction at s=4, u=3, banning sigma="010" for n=2
    specs: list[tuple[int, int, int, str] | None] = [
        (0, 0, 1, "01"),
        (0, 2, 2, "0"),
        (1, 4, 3, "01"),
        None,
        (2, 4, 3, "010"),
    ]

    # Check monotonicity S_{m, L} <= S_{m, L+1} across L = 1..5
    for m_idx, spec in enumerate(specs):
        for L in range(1, 5):
            for alpha in all_strings(L):
                for beta in all_strings(L):
                    if in_s_m_L(spec, k_hist, alpha, beta, L):
                        for a_ext in ("0", "1"):
                            for b_ext in ("0", "1"):
                                assert in_s_m_L(
                                    spec, k_hist, alpha + a_ext, beta + b_ext, L + 1
                                ), f"Monotonicity failed for m={m_idx}, L={L}"

    # Build finite enumeration of Phi up to L_max = 5
    L_max = 5
    phi_pairs: set[tuple[str, str]] = {("", "")}
    for L in range(1, L_max + 1):
        for alpha in all_strings(L):
            for beta in all_strings(L):
                eta = interleave_bits(alpha, beta)
                for ell in range(1, min(L, len(specs)) + 1):
                    ok = True
                    for m_idx in range(ell):
                        if not in_s_m_L(specs[m_idx], k_hist, alpha, beta, L):
                            ok = False
                            break
                    if ok:
                        phi_pairs.add((eta, beta[:ell]))

    # Check Turing-functional prefix compatibility for all pairs in phi_pairs
    # Group outputs by input eta; for any eta2 extending eta1, max outputs must be comparable
    by_eta: dict[str, str] = {}
    for eta, tau in phi_pairs:
        prev = by_eta.get(eta, "")
        assert prev.startswith(tau) or tau.startswith(prev)
        if len(tau) > len(prev):
            by_eta[eta] = tau
    for eta in by_eta:
        cur = by_eta[eta]
        for p_len in range(0, len(eta), 2):
            anc = by_eta.get(eta[:p_len])
            if anc is not None:
                assert cur.startswith(anc) or anc.startswith(cur), (
                    f"Compatibility failed: ({eta[:p_len]},{anc}) vs ({eta},{cur})"
                )

    # Check scaled semi-measure laws at resolution L_max (denominator = 2^(2*L_max))
    # Precompute maximal output for each input x_str in 2^(2*L_max)
    inputs_2L = [
        interleave_bits(a, b) for a in all_strings(L_max) for b in all_strings(L_max)
    ]
    max_outs: list[str] = []
    for x_str in inputs_2L:
        best = ""
        for p_len in range(0, len(x_str) + 1, 2):
            cand = by_eta.get(x_str[:p_len], "")
            if len(cand) > len(best):
                best = cand
        max_outs.append(best)

    def rho_scaled(tau: str) -> int:
        return sum(1 for out in max_outs if out.startswith(tau))

    total_mass = 1 << (2 * L_max)
    assert rho_scaled("") == total_mass
    for tau_len in range(0, 4):
        for tau in all_strings(tau_len):
            r_t = rho_scaled(tau)
            r_0 = rho_scaled(tau + "0")
            r_1 = rho_scaled(tau + "1")
            assert r_t >= r_0 + r_1, f"Super-additivity failed at tau={tau}"

    # Check false prediction m=0 cleared by L=2 (t=2 in (0, 2]), so A="10000", B="01010" is NOT blocked by m=0,
    # only blocked by m=1 (sigma="0", n=0) -> max output length < 2 (only ell=1 allowed if m=0 passes!)
    # Specifically: at L=2, s=0, s+L=2 -> m=0 returns True, m=1 returns False for alpha="10", beta="01"
    assert in_s_m_L(specs[0], k_hist, "10000", "01010", 5) is True
    assert in_s_m_L(specs[1], k_hist, "10000", "01010", 5) is False
    # Check A = 0^5 survives all true bans and produces full length-5 output
    eta_zero = interleave_bits("00000", "01010")
    max_len_zero = max(
        len(tau) for eta, tau in phi_pairs if eta_zero.startswith(eta)
    )
    assert max_len_zero == 5
    # Check A = "00100" (in [[0^2 1]]), B = "01010" (matches m=4 sigma="010") stalls before ell=5
    eta_trap = interleave_bits("00100", "01010")
    max_len_trap = max(
        len(tau) for eta, tau in phi_pairs if eta_trap.startswith(eta)
    )
    assert max_len_trap == 4
    print("[Suite 1] Phi construction, compatibility, super-additivity, domain behavior PASS")


def run_suite_2() -> None:
    """Verify exact integer Fubini disintegration and slice-positivity counts."""
    for N in range(0, 7):
        num_subsets = 1 << (N + 1)
        alpha_all = all_strings(N + 1)
        # Iterate over all subsets J <= {0, ..., N} representing which V_{n+2} contain B
        for mask in range(num_subsets):
            hit_indices = [n for n in range(N + 1) if (mask >> n) & 1]
            surviving = 0
            for alpha in alpha_all:
                blocked = False
                for n in hit_indices:
                    if alpha.startswith(("0" * n) + "1"):
                        blocked = True
                        break
                if not blocked:
                    surviving += 1
            expected = (1 << (N + 1)) - sum(1 << (N - n) for n in hit_indices)
            assert surviving == expected
            if mask == num_subsets - 1:
                # Only 0^(N+1) survives when all n <= N are hit
                assert surviving == 1
            else:
                # Missing even one n leaves >= 1 surviving string (in fact >= 2^(N-n) >= 1)
                assert surviving >= 2

    # Check exact discrete Fubini identity on (2^L x 2^L) with arbitrary Borel-like finite mask D_L
    L = 4
    alphas = all_strings(L)
    betas = all_strings(L)
    # Define D_L via hit pattern depending on beta
    d_set: set[tuple[str, str]] = set()
    slice_counts: dict[str, int] = {}
    for beta in betas:
        cnt = 0
        for alpha in alphas:
            blocked = False
            for n in range(L):
                if ((int(beta, 2) >> n) & 1) and alpha.startswith(("0" * n) + "1"):
                    blocked = True
                    break
            if not blocked:
                d_set.add((alpha, beta))
                cnt += 1
        slice_counts[beta] = cnt

    for tau_len in range(0, L + 1):
        for tau in all_strings(tau_len):
            lhs = sum(1 for (_, b) in d_set if b.startswith(tau))
            rhs = sum(slice_counts[b] for b in betas if b.startswith(tau))
            assert lhs == rhs
    print("[Suite 2] Exact integer disintegration and slice-positivity PASS")


def run_suite_3() -> None:
    """Verify dead-end elimination (Case B2 Konig tree) and 0^w (+) Y_0 ML-test capture."""
    # Tree T_0 <= 2^{<=5} closed under prefixes, containing infinite branch (1^inf)
    # and dead-end branch (0010 stops at depth 4, outputting wrong value 0 on dead-end leaf).
    # True path outputs b = 1 at depth 3; dead end vanishes by depth t = 5!
    t_0 = {
        "",
        "0", "00", "001", "0010",  # dead end at depth 4
        "1", "11", "111", "1110", "1111", "11100", "11101", "11110", "11111",
    }
    # Verify prefix closure
    for node in list(t_0):
        for p in range(len(node)):
            assert node[:p] in t_0

    def sim_phi(sigma: str) -> tuple[bool, int]:
        if len(sigma) >= 4 and sigma == "0010":
            return (True, 0)  # dead-end outputs wrong bit 0
        if len(sigma) >= 3 and sigma.startswith("111"):
            return (True, 1)  # true path outputs b = 1
        return (False, 0)

    def t_prime(b_val: int, depth: int) -> list[str]:
        bad = []
        for node in sorted(t_0):
            if len(node) == depth:
                halted, out = sim_phi(node)
                if (not halted) or (out != b_val):
                    bad.append(node)
        return bad

    # At depth 4, dead-end "0010" is still present in t_prime(1, 4), so neither b=0 nor b=1 clears
    assert len(t_prime(1, 4)) == 1 and t_prime(1, 4)[0] == "0010"
    assert len(t_prime(0, 4)) >= 1
    # At depth 5, dead-end has disappeared -> t_prime(1, 5) == [] while t_prime(0, 5) != []
    assert t_prime(1, 5) == []
    assert len(t_prime(0, 5)) == 4

    # Verify explicit Martin-Lof test T_k capturing 0^w (+) Y_0 has exact count 2^k out of 2^{2k}
    for k in range(1, 7):
        strs = all_strings(2 * k)
        captured = [s for s in strs if all(s[2 * j] == "0" for j in range(k))]
        assert len(captured) == (1 << k)
        assert len(strs) == (1 << (2 * k))
        # Also verify 0^k (+) y is captured for every y in 2^k
        for y_bits in all_strings(k):
            assert interleave_bits("0" * k, y_bits) in captured

    print("[Suite 3] Konig dead-end elimination and 0^w (+) Y_0 ML-test capture PASS")


if __name__ == "__main__":
    run_suite_0()
    run_suite_1()
    run_suite_2()
    run_suite_3()
    print("ALL VERIFICATION SUITES PASS")
