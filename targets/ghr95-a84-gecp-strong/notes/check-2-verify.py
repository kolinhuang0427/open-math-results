"""Independent zero-float verifier for ghr95-a84-gecp-strong (GHR95 A.8.4 GECP).

Written strictly from:
  - GHR95 A.8.4 (pp. 187-188) & Def 9.1.4 (p. 102)
    (cross-checked via yancouto/p-completeness-compendium gepp.md)
  - targets/ghr95-a84-gecp-strong/PROOF.md

Does NOT read, import, or consult verify.py.
Exact int / Fraction arithmetic only (zero floating point).
"""

from fractions import Fraction
import random


# ---------------------------------------------------------------------------
# Check 1: Every analytic inequality in PROOF.md (exact Fraction)
# ---------------------------------------------------------------------------

def check_analytic_inequalities():
    for G in (100, 101, 150, 200, 500, 1000, 1000000):
        M = 1000 * G
        nu = M - 30
        w = 2000
        u = 10 * G
        d0 = 2 * G
        # Max(B) == 500 N^2 for N = 2G
        N = 2 * G
        assert M * d0 == 500 * N * N
        # Delta upper bound & right-block bound
        assert Fraction(43, 1) < Fraction(97, 100) * 45
        assert Fraction(1) + Fraction(25, 1000) * 2 + Fraction(2, 100000) * 45 <= Fraction(1051, 1000)
        assert Fraction(1051, 1000) < Fraction(12, 10)
        # Step A diagonal gaps
        assert Fraction(22) < Fraction(30)
        assert Fraction(30) - (Fraction(20) + Fraction(16, 10) + Fraction(3, 100)) > Fraction(83, 10)
        assert (Fraction(40) - Fraction(32, 10) - Fraction(3, 100)) - Fraction(30) > Fraction(67, 10)
        # Step A off-diag same col & later col
        assert w + 43 < M - 30
        assert max(w, u) + 43 < M
        assert (M - 30) * d0 - (M + Fraction(3, 100)) * (d0 - 1) > 939 * G
        assert Fraction(12, 10) < (M - 30) * (G + 1)
        # Step B Case 1
        assert Fraction(10 * G + 43, 1000 * G - 22) < Fraction(105, 10000)
        assert Fraction(2000) * Fraction(105, 10000) == Fraction(21)
        assert Fraction(21) < Fraction(215, 10)
        assert Fraction(2043, 1000 * G - 22) * Fraction(12, 10) < Fraction(25, 1000)
        assert Fraction(1957 * (10 * G - 43), 1000 * G + 1) > Fraction(184, 10)
        assert Fraction(2043 * (10 * G + 43), 1000 * G - 22) < Fraction(216, 10)
        # Step B Case 2
        assert Fraction(20 * G + 43, 1000 * G - 22) < Fraction(205, 10000)
        assert Fraction(1) - Fraction(205, 10000) > Fraction(97, 100)
        assert Fraction(12, 10) * Fraction(1, 1000 * G - 22) < Fraction(2, 100000)
        assert Fraction(43, 1000 * G - 22) < Fraction(5, 10000)
    print("  [1] All analytic inequalities in exact Fraction (G=100..10^6): PASS")


# ---------------------------------------------------------------------------
# Reduction from NANDCVP -> nonsingular integer B in Z^{2G x 2G}
# ---------------------------------------------------------------------------

def preprocess_and_eval(inputs, gates):
    """Apply PROOF.md L18-19 preprocessing (a_i < b_i, G >= 100) and evaluate."""
    norm_in = list(inputs)
    norm_gates = []  # (a, b) with a < b
    # Keep track of gate indices; shift gates after adding any fresh const-1 inputs
    # Collect repeated-input gates first
    extra_ones = []
    for idx, (a, b) in enumerate(gates):
        if a == b:
            extra_ones.append(idx)
    shift = len(extra_ones)
    n_orig = len(norm_in)
    # Build new inputs: orig inputs, then extra const-1 inputs, then dummy const-0 pad
    new_in = list(norm_in) + [1] * shift
    G1 = len(new_in) + len(gates)
    pad = max(0, 100 - G1)
    new_in.extend([0] * pad)
    total_shift = shift + pad
    n = len(new_in)
    extra_ptr = n_orig
    for idx, (a, b) in enumerate(gates):
        na = a if a < n_orig else (a + total_shift)
        nb = b if b < n_orig else (b + total_shift)
        if a == b:
            nb = extra_ptr
            extra_ptr += 1
        if na > nb:
            na, nb = nb, na
        assert 0 <= na < nb < n + idx
        norm_gates.append((na, nb))
    G = n + len(norm_gates)
    assert G >= 100
    # Evaluate
    vals = list(new_in)
    for a, b in norm_gates:
        vals.append(1 - (vals[a] & vals[b]))
    # Check fanout <= 2
    ch = [[] for _ in range(G)]
    for i_off, (a, b) in enumerate(norm_gates):
        gi = n + i_off
        ch[a].append(gi)
        ch[b].append(gi)
    for i in range(G):
        assert len(ch[i]) <= 2, f"Fanout > 2 at node {i}: {len(ch[i])}"
    return new_in, norm_gates, vals, ch


def build_B(new_in, norm_gates, ch):
    n = len(new_in)
    G = n + len(norm_gates)
    N = 2 * G
    M = 1000 * G
    nu = M - 30
    w = 2000
    u = 10 * G
    d = [(2 * G - j) if j < G else 1 for j in range(N)]
    A = [[0] * N for _ in range(N)]
    for i in range(G):
        A[2 * i][i] = -nu
        if i >= n or new_in[i] == 1:
            A[2 * i + 1][i] = M
        if i >= n:
            a, b = norm_gates[i - n]
            A[2 * i + 1][a] = w
            A[2 * i + 1][b] = w
        for c in ch[i]:
            A[2 * i + 1][c] = u
        A[2 * i + 1][G + i] = 1
    B = [[A[r][j] * d[j] for j in range(N)] for r in range(N)]
    max_b = max(abs(x) for row in B for x in row)
    assert max_b <= 500 * N * N
    return A, B, d, G, N, M, nu


def run_gecp_and_check_H(A0, B0, d, G, N, M, nu, new_in, norm_gates, vals):
    """Run exact Fraction GECP directly on B0 for steps k=0..G-1.

    Checks strict unique global maximum, zero column swaps, every clause of H(k),
    and exact pivot sign + initial row index at k = G - 1.
    """
    n = len(new_in)
    B = [[Fraction(x) for x in row] for row in B0]
    row_orig = list(range(N))
    col_orig = list(range(N))
    # Track Delta_k and s_k per original odd row 2i+1
    par = [set() if i < n else set(norm_gates[i - n]) for i in range(G)]
    Delta_k = [Fraction(0)] * G
    s_k = [0] * G
    par_seen = [0] * G
    min_gap = None

    for k in range(G):
        # Verify H(k) before pivot step k!
        # (1) uneliminated rows are {2i, 2i+1 : i >= k}
        rem_orig = set(row_orig[k:])
        exp_rem = set()
        for i in range(k, G):
            exp_rem.add(2 * i)
            exp_rem.add(2 * i + 1)
        assert exp_rem <= rem_orig
        # Check even rows & H(k)(3)-(5) for i >= k
        pos_of_orig = {row_orig[r]: r for r in range(k, N)}
        for i in range(k, G):
            re = pos_of_orig[2 * i]
            assert B[re][i] == -nu * d[i]
            assert all(B[re][j] == 0 for j in range(k, N) if j != i)
            ro = pos_of_orig[2 * i + 1]
            phi = sum(abs(B[ro][j] / d[j] - A0[2 * i + 1][j]) for j in range(k, G) if j != i)
            Rk = sum(abs(B[ro][j]) for j in range(G, N))
            assert phi + Fraction(97, 100) * Delta_k[i] <= Fraction(215, 10) * par_seen[i]
            assert Rk <= Fraction(1) + Fraction(25, 1000) * par_seen[i] + Fraction(2, 100000) * Delta_k[i]
            diag_A = B[ro][i] / d[i]
            assert abs(diag_A - (A0[2 * i + 1][i] - 20 * s_k[i])) <= Fraction(16, 10) * s_k[i] + Fraction(5, 10000) * Delta_k[i]

        # Find exact global maximum magnitude in B[k:, k:] (NO shortcut!)
        best_val = Fraction(-1)
        second_val = Fraction(-1)
        best_rc = None
        for r in range(k, N):
            br = B[r]
            for c in range(k, N):
                av = abs(br[c])
                if av > best_val:
                    second_val = best_val
                    best_val = av
                    best_rc = (r, c)
                elif av > second_val:
                    second_val = av
        gap = best_val - second_val
        assert gap > 0, f"TIE at step k={k}!"
        if min_gap is None or gap < min_gap:
            min_gap = gap
        pr, pc = best_rc
        assert pc == k, f"Column swap at k={k}: pc={pc}"
        orig_pr = row_orig[pr]
        exp_orig_pr = (2 * k + 1) if vals[k] == 1 else (2 * k)
        assert orig_pr == exp_orig_pr, f"Wrong pivot row at k={k}: got {orig_pr}, exp {exp_orig_pr}"
        piv_entry = B[pr][k]
        piv_unscaled = piv_entry / d[k]
        if vals[k] == 1:
            assert piv_entry > 0 and (M - 22) <= piv_unscaled <= (M + 1)
        else:
            assert piv_entry < 0 and piv_unscaled == -nu

        # Update Delta_k, s_k, par_seen BEFORE eliminating row pr
        if vals[k] == 1:
            for i in range(k + 1, G):
                if k in par[i]:
                    s_k[i] += 1
                    par_seen[i] += 1
                else:
                    ri = pos_of_orig[2 * i + 1]
                    e_ik = abs(B[ri][k] / d[k] - A0[2 * i + 1][k])
                    Delta_k[i] += e_ik

        # Swap row pr with k (zero col swap!)
        if pr != k:
            B[k], B[pr] = B[pr], B[k]
            row_orig[k], row_orig[pr] = row_orig[pr], row_orig[k]
        # Eliminate column k in rows k+1..N-1 (skip zero entries for speed!)
        bk = B[k]
        nz_cols = [c for c in range(k + 1, N) if bk[c] != 0]
        pv = bk[k]
        for r in range(k + 1, N):
            brk = B[r][k]
            if brk == 0:
                continue
            fac = brk / pv
            br = B[r]
            br[k] = Fraction(0)
            for c in nz_cols:
                br[c] -= fac * bk[c]

        # Check final step k = G - 1 output!
        if k == G - 1:
            if vals[G - 1] == 1:
                assert piv_entry > 0 and orig_pr == 2 * G - 1
            else:
                assert piv_entry < 0 and orig_pr == 2 * G - 2
    return min_gap


def run_gecp_bareiss_and_check_H(A0, B0, d, G, N, M, nu, new_in, norm_gates, vals):
    """Exact fraction-free (Bareiss) integer GECP on B0 for steps k=0..G-1.

    Mathematically identical to exact rational GECP: after step k-1, true rational
    entry B^{(k)}[r, c] == B_ff[r][c] / prev_piv (asserting exact divisibility!).
    """
    n = len(new_in)
    B = [list(row) for row in B0]
    prev_piv = 1
    row_orig = list(range(N))
    par = [set() if i < n else set(norm_gates[i - n]) for i in range(G)]
    Delta_k = [Fraction(0)] * G
    s_k = [0] * G
    par_seen = [0] * G
    min_gap = None

    for k in range(G):
        # Verify H(k) before pivot step k (exact comparison avoiding huge Fraction gcds where possible:
        # multiply inequalities by abs(prev_piv) * d[j]!)
        abs_den = abs(prev_piv)
        sgn_den = 1 if prev_piv > 0 else -1
        pos_of_orig = {row_orig[r]: r for r in range(k, N)}
        for i in range(k, G):
            re = pos_of_orig[2 * i]
            assert B[re][i] == -nu * d[i] * prev_piv
            assert all(B[re][j] == 0 for j in range(k, N) if j != i)
            ro = pos_of_orig[2 * i + 1]
            # Exact integer check for phi_f: multiply each term by d_lcm? Simpler: only ~20 nonzero diffs,
            # use exact integer upper bound sum |diff|/(d[j]) via common factor D_scale = (2*G) * ... -> use Fraction only when diff!=0
            # Fast integer pre-check: sum |diff| / (G+1) <= ...; fall back to Fraction only if needed!
            row_a0 = A0[2 * i + 1]
            br = B[ro]
            sum_diff_abs = 0
            nz_diffs = []
            for j in range(k, G):
                if j == i:
                    continue
                diff_num = br[j] - row_a0[j] * d[j] * prev_piv
                if diff_num != 0:
                    ad = abs(diff_num)
                    sum_diff_abs += ad
                    nz_diffs.append((ad, d[j]))
            dk_f = Delta_k[i]
            rhs3_num = (215 * par_seen[i] * dk_f.denominator - 97 * dk_f.numerator)
            rhs3_den = 100 * dk_f.denominator
            # Fast sufficient check: sum_diff_abs / (abs_den * (G+1)) <= rhs3_num / rhs3_den
            if sum_diff_abs * rhs3_den > rhs3_num * abs_den * (G + 1):
                phi_f = sum((Fraction(ad, abs_den * dj) for ad, dj in nz_diffs), Fraction(0))
                assert phi_f + Fraction(97, 100) * dk_f <= Fraction(215, 10) * par_seen[i]
            Rk_num = sum(abs(br[j]) for j in range(G, N))
            assert Rk_num * 100000 * dk_f.denominator <= abs_den * ((100000 + 2500 * par_seen[i]) * dk_f.denominator + 2 * dk_f.numerator)
            diag_num = abs(br[i] - (row_a0[i] - 20 * s_k[i]) * d[i] * prev_piv)
            assert diag_num * 10000 * dk_f.denominator <= abs_den * d[i] * (16000 * s_k[i] * dk_f.denominator + 5 * dk_f.numerator)

        # Global max magnitude in B[k:, k:] (scaling by abs_den preserves exact ordering!)
        best_abs = -1
        second_abs = -1
        best_rc = None
        for r in range(k, N):
            br = B[r]
            for c in range(k, N):
                av = abs(br[c])
                if av > best_abs:
                    second_abs = best_abs
                    best_abs = av
                    best_rc = (r, c)
                elif av > second_abs:
                    second_abs = av
        assert best_abs > second_abs, f"TIE at step k={k}!"
        gap = Fraction(best_abs - second_abs, abs_den)
        if min_gap is None or gap < min_gap:
            min_gap = gap
        pr, pc = best_rc
        assert pc == k, f"Column swap at k={k}: pc={pc}"
        orig_pr = row_orig[pr]
        exp_orig_pr = (2 * k + 1) if vals[k] == 1 else (2 * k)
        assert orig_pr == exp_orig_pr
        piv_raw = B[pr][k]
        piv_sign = (1 if piv_raw > 0 else -1) * sgn_den
        if vals[k] == 1:
            assert piv_sign > 0
            assert (M - 22) * d[k] * abs_den <= abs(piv_raw) <= (M + 1) * d[k] * abs_den
        else:
            assert piv_sign < 0
            assert piv_raw == -nu * d[k] * prev_piv

        if vals[k] == 1:
            for i in range(k + 1, G):
                if k in par[i]:
                    s_k[i] += 1
                    par_seen[i] += 1
                else:
                    ri = pos_of_orig[2 * i + 1]
                    en = B[ri][k] - A0[2 * i + 1][k] * d[k] * prev_piv
                    if en != 0:
                        Delta_k[i] += Fraction(abs(en), abs_den * d[k])

        if pr != k:
            B[k], B[pr] = B[pr], B[k]
            row_orig[k], row_orig[pr] = row_orig[pr], row_orig[k]
        bk = B[k]
        pv = bk[k]
        for r in range(k + 1, N):
            br = B[r]
            brk = br[k]
            if brk == 0:
                for c in range(k + 1, N):
                    if br[c] != 0:
                        q, rem = divmod(pv * br[c], prev_piv)
                        assert rem == 0
                        br[c] = q
            else:
                br[k] = 0
                for c in range(k + 1, N):
                    q, rem = divmod(pv * br[c] - brk * bk[c], prev_piv)
                    assert rem == 0
                    br[c] = q
        prev_piv = pv
        if k == G - 1:
            if vals[G - 1] == 1:
                assert piv_sign > 0 and orig_pr == 2 * G - 1
            else:
                assert piv_sign < 0 and orig_pr == 2 * G - 2
    return min_gap


def main():
    check_analytic_inequalities()

    rng = random.Random(20261213)
    cases = [
        ("NAND00", [0, 0], [(0, 1)]),
        ("NAND11", [1, 1], [(0, 1)]),
        ("NOT0", [0], [(0, 0)]),
        ("XOR01", [0, 1], [(0, 1), (0, 2), (2, 1), (3, 4)]),
        ("XOR11", [1, 1], [(0, 1), (0, 2), (2, 1), (3, 4)]),
    ]
    for t in range(4):
        n_in = rng.randint(15, 25)
        n_g = rng.randint(75, 85)
        inps = [rng.randint(0, 1) for _ in range(n_in)]
        fo = [0] * n_in
        gs = []
        for idx in range(n_g):
            lim = n_in + idx
            avail = [x for x in range(lim) if fo[x] < 2]
            if len(avail) >= 2:
                a, b = sorted(rng.sample(avail, 2))
            else:
                a = b = avail[0]
            fo[a] += 1
            if b != a:
                fo[b] += 1
            fo.append(0)
            gs.append((a, b))
        cases.append((f"rand_{t}", inps, gs))

    global_min_gap = None
    out_counts = {0: 0, 1: 0}
    for name, inps, gs in cases:
        new_in, norm_gates, vals, ch = preprocess_and_eval(inps, gs)
        A0, B0, d, G, N, M, nu = build_B(new_in, norm_gates, ch)
        gap = run_gecp_bareiss_and_check_H(A0, B0, d, G, N, M, nu, new_in, norm_gates, vals)
        if name == "XOR01":
            gap2 = run_gecp_and_check_H(A0, B0, d, G, N, M, nu, new_in, norm_gates, vals)
            assert gap == gap2
        print(f"    checked {name} (G={G}, out={vals[-1]}, min_gap>={gap.numerator // gap.denominator})", flush=True)
        if global_min_gap is None or gap < global_min_gap:
            global_min_gap = gap
        out_counts[vals[-1]] += 1
    print(f"  [2] Exact Bareiss GECP ({len(cases)} circuits) + direct Fraction GECP (XOR01), full H(k), outs={out_counts}, min_global_gap>={global_min_gap.numerator // global_min_gap.denominator}: PASS")
    print("PASS")


if __name__ == "__main__":
    main()
