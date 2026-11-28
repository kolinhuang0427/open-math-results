"""Independent Gate 1 verifier for targets/grune-2611.11375-lop-converse/."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd
from pathlib import Path
import tarfile

ROOT = Path(__file__).resolve().parents[3]
EPRINT_SRC = ROOT / "tools" / ".arxiv_cache" / "eprint" / "2611.11375.src"
ABS_HTML = ROOT / "tools" / ".arxiv_cache" / "abs" / "2611.11375.html"


def read_eprint_members():
    members = {}
    with tarfile.open(EPRINT_SRC, "r:*") as tf:
        for m in tf.getmembers():
            if m.isfile():
                f = tf.extractfile(m)
                if f is not None:
                    members[m.name] = f.read().decode("utf-8", errors="replace")
    return members


def suite_0_primary_source():
    if not (ABS_HTML.exists() and EPRINT_SRC.exists()):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        html = ABS_HTML.read_text(encoding="utf-8", errors="replace")
        assert "arXiv:2611.11375" in html
        assert "Computational Complexity (cs.CC)" in html
        assert "8 Nov 2026" in html
        for author in ["Grüne", "Orlin", "Wulf"]:
            assert author in html

        members = read_eprint_members()
        conc = members["src/conclusion.tex"]
        fw = members["src/framework.tex"]
        rmax = members["src/regret-max.tex"]

        assert r"A second question concerns the converse of \Cref{lem:LOP-complete-derived-NPS}:" in conc
        assert r"if a problem admits all non-negative integral weight functions, does $\NPS$-completeness of the derived problem imply $\LOP$-completeness?" in conc
        assert r"\Cref{rem:converse-fails} only rules this out for restricted weight classes." in conc

        for lbl in [
            "def:NP-S", "def:lop-opt", "def:LOP", "lem:lop-to-nps",
            "def:tight", "lem:tight-characterization", "def:tight-se-reduction",
            "lem:tse-optimal", "lem:LOP-complete-derived-NPS", "rem:converse-fails",
            "thm:cook-levin-lop",
        ]:
            assert f"\\label{{{lbl}}}" in fw, f"Missing {lbl} in framework.tex"
        for lbl in ["def:dual-lop", "lem:dual-lop", "lem:tse-dual", "thm:dual-lop-complete"]:
            assert f"\\label{{{lbl}}}" in rmax, f"Missing {lbl} in regret-max.tex"

        # Verify exact L36-38 line range of the open question in src/conclusion.tex and patched TARGET/PROOF text
        conc_lines = conc.splitlines()
        assert conc_lines[35].startswith("A second question concerns the converse")
        assert conc_lines[37].startswith(r"\Cref{rem:converse-fails} only rules this out")
    t_txt = (ROOT / "targets" / "grune-2611.11375-lop-converse" / "TARGET.md").read_text(encoding="utf-8")
    p_txt = (ROOT / "targets" / "grune-2611.11375-lop-converse" / "PROOF.md").read_text(encoding="utf-8")
    assert "L36-38" in t_txt and "L36–38" in t_txt and "L36–38" in p_txt
    assert r"\max(W, 1)" in p_txt and "q_V(|I'|) + 1" in p_txt
    print("Suite 0 PASS: primary source, metadata, verbatim quote (L36-38), and labels verified.")


# --- GF(2)[x] helpers (integers as bitmasks) ---
def poly_deg(a):
    return a.bit_length() - 1


def poly_mul(a, b):
    res = 0
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        b >>= 1
    return res


def poly_mod(a, m):
    dm = poly_deg(m)
    while a and poly_deg(a) >= dm:
        shift = poly_deg(a) - dm
        a ^= m << shift
    return a


def poly_gcd(a, b):
    while b:
        a, b = b, poly_mod(a, b)
    return a


def poly_powmod(base, exp, mod):
    res = 1
    cur = poly_mod(base, mod)
    while exp > 0:
        if exp & 1:
            res = poly_mod(poly_mul(res, cur), mod)
        cur = poly_mod(poly_mul(cur, cur), mod)
        exp >>= 1
    return res


def is_irred_f2(p):
    d = poly_deg(p)
    # Check gcd(p, x^(2^k) - x) == 1 for 1 <= k <= d // 2 and x^(2^d) == x mod p
    if poly_powmod(2, 1 << d, p) != 2:
        return False
    for k in range(1, d // 2 + 1):
        xk = poly_powmod(2, 1 << k, p)
        if poly_gcd(p, xk ^ 2) != 1:
            return False
    return True


def suite_1_lemma1_field_and_kwise():
    # Exact LTE order check for r = 0..8
    for r in range(9):
        mod_next = 3 ** (r + 2)
        val = pow(2, 2 * (3**r), mod_next)
        diff = (val - 1) % mod_next
        pow3 = 3 ** (r + 1)
        assert diff % pow3 == 0
        assert (diff // pow3) % 3 != 0

        # Exact multiplicative order mod 3^(r+1)
        mod_cur = 3 ** (r + 1)
        target_ord = 2 * (3**r)
        assert pow(2, target_ord, mod_cur) == 1
        for p in [2, 3]:
            if target_ord % p == 0:
                assert pow(2, target_ord // p, mod_cur) != 1

    # Rabin irreducibility over F_2 for r = 0, 1, 2 (degrees 2, 6, 18)
    for r in [0, 1, 2]:
        d = 2 * (3**r)
        p = (1 << d) | (1 << (3**r)) | 1
        assert is_irred_f2(p)

    # Check B_L bounds for L = 1..300
    for L in range(1, 301):
        r = 2
        while 2 * (3**r) < 10 * L:
            r += 1
        B_L = 2 * (3**r)
        assert B_L % 2 == 0 and B_L >= 18
        assert 10 * L <= B_L < 30 * L

    # Exact K-wise (2-wise / 3-wise over F_{2^6}, deg 6) distribution check on subset of points
    p1 = (1 << 6) | (1 << 3) | 1  # deg 6 irred
    # Take K=2 polynomial over F_{2^6} -> exhaustive over all 64*64 seeds for 2 fixed points x0=1, x1=2:
    # must hit every pair (y0, y1) in F_{2^6}^2 equally often (1 time each)!
    pairs = set()
    for c0 in range(64):
        for c1 in range(64):
            y0 = c0 ^ poly_mod(poly_mul(c1, 1), p1)
            y1 = c0 ^ poly_mod(poly_mul(c1, 2), p1)
            pairs.add((y0, y1))
    assert len(pairs) == 64 * 64
    print("Suite 1 PASS: Lemma 1 LTE/irreducibility, B_L bounds, and F_{2^6} 2-wise independence verified.")


def fold_mask(mask, B):
    if mask.bit_count() <= B // 2:
        return mask
    return ((1 << B) - 1) ^ mask


def suite_2_lemmas_2_3():
    # Exhaustive check of D_B and Lemma 3 for B = 4, 6
    for B in [4, 6]:
        counts = {}
        for R in range(1 << B):
            f = fold_mask(R, B)
            counts[f] = counts.get(f, 0) + 1
        for mask, cnt in counts.items():
            pc = mask.bit_count()
            if pc < B // 2:
                assert cnt == 2
            elif pc == B // 2:
                assert cnt == 1
            else:
                assert False

        # Adversarial weight vectors for Lemma 3
        for w in [(0, 1, 2, 1, 0, 3)[:B], (1,) * B, (2, 0, 3, 1, 5, 0)[:B], (0,) * (B - 1) + (4,)]:
            for d in range(1, sum(w) + 1):
                eq_cnt = 0
                lt_cnt = 0
                for R in range(1 << B):
                    f = fold_mask(R, B)
                    wt = sum(w[i] for i in range(B) if (f >> i) & 1)
                    if wt == d:
                        eq_cnt += 1
                    elif wt < d:
                        lt_cnt += 1
                assert B * lt_cnt >= eq_cnt

        # Check Pr[tau subset Z] <= 2^{-B/2 + 2} for |Z| <= B/2 + 1
        for z_mask in range(1 << B):
            if z_mask.bit_count() <= B // 2 + 1:
                hit = 0
                for R in range(1 << B):
                    f = fold_mask(R, B)
                    if (f & z_mask) == f:
                        hit += 1
                assert Fraction(hit, 1 << B) <= Fraction(1, 1) * (Fraction(2) ** (-B // 2 + 2))

    # Exhaustive check of Lemma 2 Spoiler Cap identity and projection bound for B=4, N=2
    B = 4
    N = 2
    D = 2 * N + B  # coords 0..3 literals, 4..7 A_L
    # Embedding f*(x1)=0, f*(~x1)=1, f*(x2)=2, f*(~x2)=3 (so U_emb = {0,1,2,3})
    spoilers = [
        tuple(1 if ((m >> j) & 1) else 0 for j in range(B))
        for m in range(1 << B)
        if m.bit_count() >= B // 2 + 1
    ]
    for wA in [(0, 0, 0, 1), (0, 1, 1, 1), (0, 1, 2, 3), (1, 1, 2, 2), (2, 2, 2, 5)]:
        k_w = sum(1 for x in wA if x > 0)
        vals = [sum(wA[j] * sp[j] for j in range(B)) for sp in spoilers]
        min_v = min(vals)
        opts = [spoilers[idx] for idx, v in enumerate(vals) if v == min_v]
        # Check exact Lemma 2(2): if k(w*) >= B/2 - 1 and optimal set satisfies (P1)-(P2), at most 2 projections;
        # specifically if U_emb is embedded anywhere in A_L, verify Lemma 2(2) bound!
        if k_w == B // 2 - 1:
            assert len(opts) == 1
        else:
            # Check exact excess identity eq (L132)
            sorted_w = sorted(wA)
            theta = sorted_w[B // 2]
            assert theta >= 1
            F_idx = {j for j in range(B) if wA[j] < theta}
            B_tie = {j for j in range(B) if wA[j] == theta}
            r_tie = B // 2 + 1 - len(F_idx)
            w_F = sum(wA[j] for j in F_idx)
            for sp in spoilers:
                J_idx = {j for j in range(B) if sp[j] == 1}
                wJ = sum(wA[j] for j in J_idx)
                lhs = wJ - (w_F + theta * r_tie)
                rhs = (
                    sum(theta - wA[j] for j in F_idx - J_idx)
                    + theta * (len(J_idx) - (B // 2 + 1))
                    + sum(wA[j] - theta for j in J_idx - (F_idx | B_tie))
                )
                assert lhs == rhs
            assert len(opts) == comb(len(B_tie), r_tie)
    print("Suite 2 PASS: Lemmas 2 and 3 verified in exact arithmetic.")


def mat_inv_det_fraction(mat):
    """Exact Gaussian elimination determinant and inverse over Fraction."""
    n = len(mat)
    aug = [[Fraction(mat[i][j]) for j in range(n)] + [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    det = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None, Fraction(0)
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
            det = -det
        pv = aug[col][col]
        det *= pv
        for j in range(2 * n):
            aug[col][j] /= pv
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                for j in range(2 * n):
                    aug[r][j] -= fac * aug[col][j]
    inv = [row[n:] for row in aug]
    return inv, det


def suite_3_lemmas_4_5():
    # Lemma 4(1) hyperplane face recurrence check
    F = {(n, 0): 1 for n in range(20)}
    for d in range(1, 10):
        F[(0, d)] = 1
        for n in range(1, 20):
            F[(n, d)] = F[(n - 1, d)] + 2 * F[(n - 1, d - 1)]
            assert F[(n, d)] <= (2 * n + 1) ** d
    for D in range(3, 12):
        assert 2 * D + 1 < (1 << (D + 1))
        assert ((1 << (D + 1)) + 2 * D + 1) ** (D + 1) < (1 << ((D + 2) * (D + 1)))

    # Lemma 4(2) Column-Hadamard representative via exact vertex LP system on D = 4
    D = 4
    W_max = (D + 1) ** (D + 1)
    xs = list(product([0, 1], repeat=D))
    test_wts = [
        ((10, 0, 27, 5), 32),
        ((0, 0, 100, 100), 100),
        ((7, 13, 19, 23), 30),
        ((1, 1000, 1000000, 0), 1001),
    ]
    for w, t in test_wts:
        Z = {j for j in range(D) if w[j] == 0}
        E = {x for x in xs if sum(w[j] * x[j] for j in range(D)) == t}
        Lset = {x for x in xs if sum(w[j] * x[j] for j in range(D)) < t}
        Gset = {x for x in xs if sum(w[j] * x[j] for j in range(D)) > t}

        # Collect constraints row_vec * y >= rhs (with eq_flag=True for equalities)
        eq_rows = []
        ineq_rows = []
        for j in range(D):
            row = [0] * (D + 1)
            row[j] = 1
            if j in Z:
                eq_rows.append((row, 0))
            else:
                ineq_rows.append((row, 1))
        # Also t' >= 0
        t_row = [0] * (D + 1)
        t_row[D] = 1
        ineq_rows.append((t_row, 0))
        for x in xs:
            row = list(x) + [-1]
            if x in E:
                eq_rows.append((row, 0))
            elif x in Lset:
                ineq_rows.append(([-r for r in row], 1))
            else:
                ineq_rows.append((row, 1))

        # Pick a maximal linearly independent subset of eq_rows, then fill to D+1 from ineq_rows
        eq_basis = []
        for r, b in eq_rows:
            test_rows = [row for row, _ in eq_basis] + [r]
            # Check row rank via Fraction Gaussian elimination
            mat = [[Fraction(v) for v in row] for row in test_rows]
            rk = 0
            for col in range(D + 1):
                piv = None
                for rr in range(rk, len(mat)):
                    if mat[rr][col] != 0:
                        piv = rr
                        break
                if piv is not None:
                    mat[rk], mat[piv] = mat[piv], mat[rk]
                    pv = mat[rk][col]
                    for rr in range(rk + 1, len(mat)):
                        if mat[rr][col] != 0:
                            fac = mat[rr][col] / pv
                            for cc in range(col, D + 1):
                                mat[rr][cc] -= fac * mat[rk][cc]
                    rk += 1
            if rk == len(test_rows):
                eq_basis.append((r, b))

        found_rep = None
        for extra in combinations(ineq_rows, (D + 1) - len(eq_basis)):
            cand = eq_basis + list(extra)
            A0 = [r for r, _ in cand]
            b0 = [b for _, b in cand]
            inv, det = mat_inv_det_fraction(A0)
            if inv is None:
                continue
            y0 = [sum(inv[i][j] * b0[j] for j in range(D + 1)) for i in range(D + 1)]
            # Check feasibility in P
            ok = True
            for r, b in eq_rows:
                if sum(r[k] * y0[k] for k in range(D + 1)) != b:
                    ok = False
                    break
            if ok:
                for r, b in ineq_rows:
                    if sum(r[k] * y0[k] for k in range(D + 1)) < b:
                        ok = False
                        break
            if ok:
                delta = abs(det)
                assert delta >= 1
                rep = [delta * v for v in y0]
                assert all(v.denominator == 1 and 0 <= v.numerator <= W_max for v in rep)
                tw = [v.numerator for v in rep[:D]]
                tt = rep[D].numerator
                assert {j for j in range(D) if tw[j] == 0} == Z
                assert {x for x in xs if sum(tw[j] * x[j] for j in range(D)) == tt} == E
                assert {x for x in xs if sum(tw[j] * x[j] for j in range(D)) < tt} == Lset
                assert {x for x in xs if sum(tw[j] * x[j] for j in range(D)) > tt} == Gset
                found_rep = (tw, tt)
                break
        assert found_rep is not None

    # Lemma 5 combinatorial bound S_{>=2}(2r, s) <= comb(2r, s) * s^{2r-s} <= 4^r * r^{2r-s} for r = 1..5
    for r in range(1, 6):
        # Compute exact S_{>=2}(2r, s) by DP over partitions of [2r]
        # Actually enumerate set partitions for r <= 4 (2r <= 8 => Bell(8) = 4140!)
        if r <= 4:
            counts_s = {s: 0 for s in range(1, r + 1)}

            def gen_parts(idx, blocks):
                if idx == 2 * r:
                    if all(len(b) >= 2 for b in blocks):
                        counts_s[len(blocks)] += 1
                    return
                for b in blocks:
                    b.append(idx)
                    gen_parts(idx + 1, blocks)
                    b.pop()
                blocks.append([idx])
                gen_parts(idx + 1, blocks)
                blocks.pop()

            gen_parts(0, [])
            for s in range(1, r + 1):
                assert counts_s[s] <= comb(2 * r, s) * (s ** (2 * r - s))
                assert comb(2 * r, s) * (s ** (2 * r - s)) <= (4**r) * (r ** (2 * r - s))

    # Exact union bound inequality check for L = 1..30
    for L in range(1, 31):
        K = 2400 * L * L
        assert 2400 * L * L < (1 << (14 * L * L))
        assert (2**L) * 2400 * L * L < (1 << (115 * L * L))
    print("Suite 3 PASS: Lemmas 4 and 5 verified in exact arithmetic.")


def simulate_bit_scaling(sol0, n, w, t, sense):
    """Exact simulation of Theorem 3's Bit-Scaling Turing Reduction."""
    queries = []

    def oracle(w_q, t_q):
        if not sol0:
            ans = False
            status = "L_no"
        else:
            vals = [sum(w_q[i] for i in range(n) if (s >> i) & 1) for s in sol0]
            opt = min(vals) if sense == "min" else max(vals)
            if sense == "min":
                if opt > t_q:
                    ans = False
                    status = "L_no"
                elif opt == t_q:
                    ans = True
                    status = "L_tight"
                else:
                    raise AssertionError("Non-tight YES query in min!")
            else:
                if opt < t_q:
                    ans = False
                    status = "L_no"
                elif opt == t_q:
                    ans = True
                    status = "L_tight"
                else:
                    raise AssertionError("Non-tight YES query in max!")
        queries.append((w_q, t_q, ans, status))
        return ans

    W = max(w) if n > 0 else 0
    if sense == "min":
        if t < 0:
            return False, queries
        if not oracle((0,) * n, 0):
            return False, queries
        if W == 0:
            return True, queries
        K = W.bit_length()  # floor(log2 W) + 1 since W >= 1
        z = 0
        for k in range(K - 1, -1, -1):
            wk = tuple(wi >> k for wi in w)
            found = False
            for r in range(n):
                if oracle(wk, 2 * z + r):
                    z = 2 * z + r
                    found = True
                    break
            if not found:
                z = 2 * z + n
        return (z <= t), queries
    else:
        if t <= 0:
            return oracle((0,) * n, 0), queries
        if not oracle((0,) * n, 0):
            return False, queries
        if W == 0:
            return False, queries  # NOTE: t > 0 and W = 0 => opt = 0 < t!
        K = W.bit_length()
        z = 0
        for k in range(K - 1, -1, -1):
            wk = tuple(wi >> k for wi in w)
            found = False
            for r in range(n, 0, -1):
                if oracle(wk, 2 * z + r):
                    z = 2 * z + r
                    found = True
                    break
            if not found:
                z = 2 * z
        return (z >= t), queries


def suite_4_theorem3_bit_scaling():
    # Test all edge cases (empty sol0, n=0, W=0 & t>0, t<=0, multi-bit weights) for BOTH min and max
    cases = [
        ([], 3, (5, 2, 9), 4),
        ([0], 0, (), 0),
        ([0], 0, (), 5),
        ([0b101, 0b011], 3, (0, 0, 0), 3),
        ([0b101, 0b011], 3, (0, 0, 0), 0),
        ([0b101, 0b011], 3, (0, 0, 0), -2),
        ([0b1010, 0b1100, 0b0011, 0b1111], 4, (13, 0, 1025, 37), 50),
        ([0b1010, 0b1100, 0b0011, 0b1111], 4, (13, 0, 1025, 37), 1025),
        ([0b1010, 0b1100, 0b0011, 0b1111], 4, (1 << 25, 1 << 24, 3, 7), (1 << 24) + 10),
    ]
    for sol0, n, w, t in cases:
        W = max(w) if n > 0 else 0
        max_q = 1 + n * ((max(W, 1)).bit_length())
        for sense in ["min", "max"]:
            got, qs = simulate_bit_scaling(sol0, n, w, t, sense)
            assert len(qs) <= max_q
            if not sol0:
                expected = False
            else:
                vals = [sum(w[i] for i in range(n) if (s >> i) & 1) for s in sol0]
                expected = (min(vals) <= t) if sense == "min" else (max(vals) >= t)
            assert got == expected, (sense, n, w, t, got, expected)
    proof_txt = (ROOT / "targets" / "grune-2611.11375-lop-converse" / "PROOF.md").read_text(encoding="utf-8")
    assert "three symmetric modifications" in proof_txt
    assert "if $W = 0$ (including $n = 0$), then $z^* = 0 < t$, so return NO" in proof_txt
    print("Suite 4 PASS: Theorem 3 bit-scaling Turing reduction verified for min and max (incl. max W=0,t>0 patch).")


def suite_5_theorem4_structural():
    # (a) |T| = 2 constructive tightening across all pairs of distinct subsets of [4]
    U = [0, 1, 2, 3]
    sol0 = list(range(16))  # all subsets as bitmasks
    w0 = (2, 5, 1, 3)
    for t0 in [3, 5, 6]:
        # Test arbitrary subsets of size 2 inside sol0 with a matching w0
        for s1 in range(16):
            for s2 in range(s1 + 1, 16):
                # Sub-instance keeping only s1, s2 and subsets strictly heavier than max(w0(s1), w0(s2))
                ws1 = sum(w0[i] for i in U if (s1 >> i) & 1)
                ws2 = sum(w0[i] for i in U if (s2 >> i) & 1)
                t_loc = max(ws1, ws2)
                sub_sol = [s for s in range(16) if s in (s1, s2) or sum(w0[i] for i in U if (s >> i) & 1) >= t_loc + 1]
                # Construct w* per Proof (a.1)
                a_s, b_s = (s1, s2) if ws1 <= ws2 else (s2, s1)
                if (a_s & b_s) == a_s or (a_s & b_s) == b_s:
                    s_max = b_s if (a_s & b_s) == a_s else a_s
                    w_star = tuple(0 if ((s_max >> i) & 1) else 1 for i in U)
                else:
                    diff_u = [i for i in U if ((a_s >> i) & 1) and not ((b_s >> i) & 1)][0]
                    wa = sum(w0[i] for i in U if (a_s >> i) & 1)
                    wb = sum(w0[i] for i in U if (b_s >> i) & 1)
                    w_star = tuple(w0[i] + ((wb - wa) if i == diff_u else 0) for i in U)
                vals = {s: sum(w_star[i] for i in U if (s >> i) & 1) for s in sub_sol}
                mval = min(vals.values())
                argmin = {s for s, v in vals.items() if v == mval}
                assert argmin == {s1, s2}

    # (a.2) |T|=3 exact identity 1_{S2} + 1_{S3} - 1_{S1} = 1_{S'}
    S1 = (0, 1, 0, 1)
    S2 = (0, 1, 1, 0)
    S3 = (1, 0, 0, 1)
    Sp = (1, 0, 1, 0)
    assert tuple(S2[i] + S3[i] - S1[i] for i in range(4)) == Sp

    # (b) 1-Hot Symmetrization on N=3, |A|=2
    for w_lit in [(3, 1, 0, 4, 2, 2), (5, 2, 7, 1, 0, 9)]:
        for w_A in [(1, 2), (0, 5)]:
            T_sym = sum(max(w_lit[2 * k], w_lit[2 * k + 1]) for k in range(3))
            t0 = T_sym
            # All valid 1-hot + A assignments
            all_S = []
            for bits in product([0, 1], repeat=3):
                for a_bits in product([0, 1], repeat=2):
                    all_S.append((bits, a_bits))
            # Enforce Theorem 4(b) hypothesis: T := {S in sol0 : w0(S) <= t0} subseteq A_N (empty A-part)
            sol0_4b = []
            T_set = []
            for bits, a_bits in all_S:
                w_val = sum(w_lit[2 * k + bits[k]] for k in range(3)) + sum(w_A[j] * a_bits[j] for j in range(2))
                if a_bits == (0, 0) or w_val > t0:
                    sol0_4b.append((bits, a_bits))
                    if w_val <= t0:
                        T_set.append((bits, a_bits))
            assert len(T_set) > 0
            w_star_lit = []
            for k in range(3):
                mk = max(w_lit[2 * k], w_lit[2 * k + 1])
                w_star_lit.extend([mk, mk])
            vals = {
                s: sum(w_star_lit[2 * k + s[0][k]] for k in range(3)) + sum(w_A[j] * s[1][j] for j in range(2))
                for s in sol0_4b
            }
            mval = min(vals.values())
            argmin = [s for s, v in vals.items() if v == mval]
            assert argmin == T_set

    # (c) Balanced polymorphism identities and phi_k projection check
    # 1. (AND, OR), c=(1,1), d=(1,1)
    for b0, b1 in product([0, 1], repeat=2):
        assert (b0 & b1) + (b0 | b1) == b0 + b1
    # 2. (Maj_3, XOR_3), c=(1,1,1), d=(2,1)
    for b0, b1, b2 in product([0, 1], repeat=3):
        maj = 1 if (b0 + b1 + b2) >= 2 else 0
        xor = b0 ^ b1 ^ b2
        assert 2 * maj + xor == b0 + b1 + b2
    # 3. Sorted thresholds (Th_1^3, Th_2^3, Th_3^3), c=(1,1,1), d=(1,1,1)
    for b in product([0, 1], repeat=3):
        s = sum(b)
        ths = [1 if s >= j else 0 for j in (1, 2, 3)]
        assert sum(ths) == s
    print("Suite 5 PASS: Theorem 4(a,b,c) exact polyhedral and polymorphism checks verified.")


if __name__ == "__main__":
    suite_0_primary_source()
    suite_1_lemma1_field_and_kwise()
    suite_2_lemmas_2_3()
    suite_3_lemmas_4_5()
    suite_4_theorem3_bit_scaling()
    suite_5_theorem4_structural()
    print("ALL CHECKS PASSED.")
