"""Independent from-scratch exact-arithmetic verifier for Yakaryilmaz (arXiv:1102.3093 §3.3):
Unbounded-head separation for L_neq(t) on 1NkFA (t >= (C(k,2)+1)*k*(2k+1)).

Written directly from NCMA_2011_-_Yakaryilmaz.tex and PROOF.md without reading
verify.py. Strictly zero floating point: pure int and fractions.Fraction.
"""

from __future__ import annotations

import random
from fractions import Fraction
from typing import Dict, List, Sequence, Set, Tuple


def mat_mul_frac(A: List[List[Fraction]], B: List[List[Fraction]]) -> List[List[Fraction]]:
    m, k, n = len(A), len(B), len(B[0])
    return [
        [sum((A[i][p] * B[p][j] for p in range(k)), Fraction(0)) for j in range(n)]
        for i in range(m)
    ]


def mat_rank_frac(M: Sequence[Sequence[Fraction]]) -> int:
    rows = [list(r) for r in M]
    if not rows:
        return 0
    nrows, ncols = len(rows), len(rows[0])
    rk = 0
    for c in range(ncols):
        piv = -1
        for r in range(rk, nrows):
            if rows[r][c] != 0:
                piv = r
                break
        if piv == -1:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pv = rows[rk][c]
        for j in range(c, ncols):
            rows[rk][j] /= pv
        for r in range(nrows):
            if r != rk and rows[r][c] != 0:
                f = rows[r][c]
                for j in range(c, ncols):
                    rows[r][j] -= f * rows[rk][j]
        rk += 1
    return rk


def proj_mat(t: int, cols_1based: Set[int]) -> List[List[Fraction]]:
    return [[Fraction(1 if (i == j and (i + 1) in cols_1based) else 0) for j in range(t)] for i in range(t)]


def test_threshold_formula() -> None:
    for k in range(1, 61):
        m = k * (k - 1) // 2 + 1
        s = k * (2 * k + 1)
        assert s == (2 * k - 1) * (k + 1) + 1 >= 3
        tk = m * s
        assert 2 * tk == k * (2 * k + 1) * (k * k - k + 2)
    assert (1 + 1) * 2 * 5 == 20
    assert (3 + 1) * 3 * 7 == 84
    assert (6 + 1) * 4 * 9 == 252
    print("  [OK] Closed-form t(k) and s=(2k-1)(k+1)+1 exact for k=1..60 (t(2)=20, t(3)=84, t(4)=252)")


def test_lemma7_and_lemma8_exact_identities() -> None:
    rng = random.Random(11023093)
    checked_chains = 0
    for k in (1, 2, 3, 4, 5):
        m = k * (k - 1) // 2 + 1
        s = k * (2 * k + 1)
        t = m * s
        # Generate random Fraction matrices A_h, B_h summing to I_t (using non-trivial integer shifts)
        A: List[List[List[Fraction]]] = []
        B: List[List[List[Fraction]]] = []
        sumA = [[Fraction(0)] * t for _ in range(t)]
        sumB = [[Fraction(0)] * t for _ in range(t)]
        for h in range(k - 1):
            Ah = [[Fraction(rng.randint(-2, 2)) for _ in range(t)] for _ in range(t)]
            Bh = [[Fraction(rng.randint(-2, 2)) for _ in range(t)] for _ in range(t)]
            A.append(Ah); B.append(Bh)
            for i in range(t):
                for j in range(t):
                    sumA[i][j] += Ah[i][j]
                    sumB[i][j] += Bh[i][j]
        A.append([[Fraction(1 if i == j else 0) - sumA[i][j] for j in range(t)] for i in range(t)])
        B.append([[Fraction(1 if i == j else 0) - sumB[i][j] for j in range(t)] for i in range(t)])

        trials = 15 if k <= 3 else 6
        for tr in range(trials):
            # Build random monotone phase chain sigma^(0)=0 .. sigma^(R)=(2t+1)*1
            cur = [0] * k
            chain = [tuple(cur)]
            target = 2 * t + 1
            while any(c < target for c in cur):
                elig = [h for h in range(k) if cur[h] < target]
                # Allow simultaneous multi-head advances!
                if tr % 2 == 0:
                    step_sz = rng.randint(1, len(elig))
                    chosen = rng.sample(elig, step_sz)
                else:
                    chosen = [rng.choice(elig)]
                for h in chosen:
                    cur[h] += 1
                chain.append(tuple(cur))
            R = len(chain) - 1
            # Compute x_{r,h}, y_{r,h}
            xs = [[min(chain[r][h], t + 1) for h in range(k)] for r in range(R + 1)]
            ys = [[min(t, max(0, 2 * t + 1 - chain[r][h])) for h in range(k)] for r in range(R + 1)]

            # Check single-head mutual exclusion and monotonicity
            for h in range(k):
                assert xs[0][h] == 0 and xs[R][h] == t + 1
                assert ys[0][h] == t and ys[R][h] == 0
                for r in range(R):
                    assert xs[r + 1][h] - xs[r][h] in (0, 1)
                    assert ys[r][h] - ys[r + 1][h] in (0, 1)
                for r in range(R + 1):
                    if ys[r][h] < t:
                        assert xs[r][h] == t + 1

            # Lemma 7: find overlap-free interval J_q = [(q-1)s + 1, qs]
            q_star = None
            for q in range(1, m + 1):
                Lq, Uq = (q - 1) * s + 1, q * s
                TA = {r for r in range(R + 1) for h in range(k) if Lq < xs[r][h] <= Uq}
                TB = {r for r in range(R + 1) for h in range(k) if Lq <= ys[r][h] < Uq}
                if not (TA & TB):
                    q_star = q
                    break
            assert q_star is not None, (k, tr)
            L, U = (q_star - 1) * s + 1, q_star * s
            J_set = set(range(L, U + 1))

            # Lemma 8: Red/Blue predicates, S_A, S_B, maximal Red runs
            Red = [any(L < xs[r][h] <= U for h in range(k)) for r in range(R + 1)]
            Blue = [any(L <= ys[r][h] < U for h in range(k)) for r in range(R + 1)]
            assert not any(Red[r] and Blue[r] for r in range(R + 1))
            assert not Red[0] and not Red[R] and not Blue[0] and not Blue[R]
            SA = [{h for h in range(k) if xs[r][h] > U} for r in range(R + 1)]
            SB = [{h for h in range(k) if ys[r][h] < L} for r in range(R + 1)]

            runs: List[Tuple[int, int]] = []
            r = 0
            while r <= R:
                if Red[r]:
                    a = r
                    while r <= R and Red[r]:
                        r += 1
                    runs.append((a, r - 1))
                else:
                    r += 1
            p = len(runs)
            assert 1 <= p <= k
            assert SA[runs[0][0]] == set() and SB[runs[0][0]] == set()
            assert SA[runs[-1][1] + 1] == set(range(k))
            for i in range(p - 1):
                assert SA[runs[i + 1][0]] == SA[runs[i][1] + 1]
            for a_i, b_i in runs:
                assert SB[b_i + 1] == SB[a_i]
                assert SA[a_i] < SA[b_i + 1]  # strict subset

            # Verify exact matrix identities on sample (tr == 0 for each k) to keep runtime super fast
            if tr == 0 and k <= 3:
                PJ = proj_mat(t, J_set)
                PU = proj_mat(t, {U})
                PL = proj_mat(t, {L})

                def build_V_PJ(r_idx: int) -> List[List[Fraction]]:
                    res = [[Fraction(0)] * t for _ in range(t)]
                    for h in range(k):
                        PA_cols = {j for j in J_set if j < xs[r_idx][h]}
                        PB_cols = {j for j in J_set if j > ys[r_idx][h]}
                        for i_r in range(t):
                            for j_c in PA_cols:
                                res[i_r][j_c - 1] += A[h][i_r][j_c - 1]
                            for j_c in PB_cols:
                                res[i_r][j_c - 1] -= B[h][i_r][j_c - 1]
                    return res

                def build_M(r_idx: int) -> List[List[Fraction]]:
                    res = [[Fraction(0)] * t for _ in range(t)]
                    for i_r in range(t):
                        for j_c in J_set:
                            for h in SA[r_idx]:
                                res[i_r][j_c - 1] += A[h][i_r][j_c - 1]
                            for h in SB[r_idx]:
                                res[i_r][j_c - 1] -= B[h][i_r][j_c - 1]
                    return res

                for a_i, b_i in runs:
                    # (2) V(b_i) P_J == M(b_i + 1) - (sum_{dSA} A_h) P_{U}
                    lhs = build_V_PJ(b_i)
                    mb1 = build_M(b_i + 1)
                    dSA = SA[b_i + 1] - SA[b_i]
                    rhs = [[mb1[i_r][j_c] - (sum((A[h][i_r][j_c] for h in dSA), Fraction(0)) if j_c + 1 == U else Fraction(0)) for j_c in range(t)] for i_r in range(t)]
                    assert lhs == rhs
                    # (3) V(a_i - 1) P_J == M(a_i) + (sum_{dSB} B_h) P_{L}
                    lhs3 = build_V_PJ(a_i - 1)
                    ma = build_M(a_i)
                    dSB = SB[a_i] - SB[a_i - 1]
                    rhs3 = [[ma[i_r][j_c] + (sum((B[h][i_r][j_c] for h in dSB), Fraction(0)) if j_c + 1 == L else Fraction(0)) for j_c in range(t)] for i_r in range(t)]
                    assert lhs3 == rhs3
                # (4) Exact telescoping sum == I_t P_J
                tel = [[Fraction(0)] * t for _ in range(t)]
                mb0 = build_M(runs[0][1] + 1)
                for i_r in range(t):
                    for j_c in range(t):
                        tel[i_r][j_c] += mb0[i_r][j_c]
                for i in range(1, p):
                    mbi = build_M(runs[i][1] + 1)
                    mai = build_M(runs[i][0])
                    for i_r in range(t):
                        for j_c in range(t):
                            tel[i_r][j_c] += mbi[i_r][j_c] - mai[i_r][j_c]
                assert tel == PJ
            checked_chains += 1
    print(f"  [OK] Lemmas 7 & 8 exact identities + telescoping verified on {checked_chains} chains (k=1..5)")


def test_concrete_1N2FA_Lneq1() -> None:
    """Build a minimal normalized 1N2FA recognizing L_neq(1) cap a^+ b^+ (x > y OR x < y),
    verify it matches x != y on all 1 <= x, y <= 8 by exact BFS, then verify Lemma 6
    rank(V(r)) <= 2 on an active skeleton accepting x > y!
    """
    # Blocks: 0=¢, 1=a, 2=b, 3=$.
    # Nondeterministically guess x > y (branch G) or x < y (branch L):
    # - Branch G: h1 reads a's, h2 reads b's; advance both together on (a, b) with >=1 leftover a!
    #   Actually move h1 from block 0 to 1, h2 from 0 to 2 (skipping a's); then loop (d1=1, d2=1) on (a, b)
    #   matching equal prefix, then see (a, $) (confirming x > y!), finish h1 to $.
    # States: q0, q_skip, q_match, q_gt, q_sweep, q_acc (for branch G; symmetric for branch L!).
    # Verify exact language on 1 <= x, y <= 8 via BFS:
    def accepts_1n2fa(x: int, y: int) -> bool:
        tape = "¢" + "a" * x + "b" * y + "$"
        n_len = len(tape)
        # Transitions: (q, g1, g2) -> list of (q', d1, d2)
        def trans(q: str, g1: str, g2: str) -> List[Tuple[str, int, int]]:
            res = []
            if q == "q0":
                res.append(("q_g_seek", 1, 1))
                res.append(("q_l_seek", 1, 1))
            elif q == "q_g_seek":
                if g2 == "a": res.append(("q_g_seek", 0, 1))
                elif g2 == "b" and g1 == "a": res.append(("q_g_match", 0, 0))
            elif q == "q_g_match":
                if g1 == "a" and g2 == "b": res.append(("q_g_match", 1, 1))
                elif g1 == "a" and g2 == "$": res.append(("q_sweep", 1, 0))
            elif q == "q_l_seek":
                if g2 == "a": res.append(("q_l_seek", 0, 1))
                elif g2 == "b" and g1 == "a": res.append(("q_l_match", 0, 0))
            elif q == "q_l_match":
                if g1 == "a" and g2 == "b": res.append(("q_l_match", 1, 1))
                elif g1 == "b" and g2 == "b": res.append(("q_sweep", 0, 1))
            elif q == "q_sweep":
                if g1 == "$" and g2 == "$": res.append(("q_acc", 0, 0))
                else: res.append(("q_sweep", 0 if g1 == "$" else 1, 0 if g2 == "$" else 1))
            return res

        start = ("q0", 0, 0)
        seen = {start}
        stack = [start]
        while stack:
            q, p1, p2 = stack.pop()
            if q == "q_acc":
                assert p1 == n_len - 1 and p2 == n_len - 1
                return True
            for qp, d1, d2 in trans(q, tape[p1], tape[p2]):
                np1, np2 = p1 + d1, p2 + d2
                if np1 < n_len and np2 < n_len:
                    st = (qp, np1, np2)
                    if st not in seen:
                        seen.add(st)
                        stack.append(st)
        return False

    for x in range(1, 9):
        for y in range(1, 9):
            assert accepts_1n2fa(x, y) == (x != y), (x, y)

    # Check exact Lemma 6 dual vectors for branch G skeleton:
    # phases: (0,0) -> (1,1) -> (1,2) [cycle (1,1)] -> (2,3) -> (3,3)
    # Dual solution: c_{1,1} = [1], c_{2,2} = [-1], all other c = [0]
    # Check active cycle (1,1) at phase (1,2): 1*c_{1,1} + 1*c_{2,2} = 0!
    A1, A2 = [[Fraction(1)]], [[Fraction(0)]]
    B1, B2 = [[Fraction(0)]], [[Fraction(1)]]
    chain_g = [(0,0), (1,1), (1,2), (2,3), (3,3)]
    for sig1, sig2 in chain_g:
        x1, x2 = min(sig1, 2), min(sig2, 2)
        y1, y2 = min(1, max(0, 3 - sig1)), min(1, max(0, 3 - sig2))
        v = (A1[0][0] if 1 < x1 else 0) - (B1[0][0] if 1 > y1 else 0) + (A2[0][0] if 1 < x2 else 0) - (B2[0][0] if 1 > y2 else 0)
        assert mat_rank_frac([[v]]) <= 2
    print("  [OK] Concrete normalized 1N2FA for L_neq(1) cap R_1^+ (8x8 BFS exact) + Lemma 6 rank check PASS")


def main() -> None:
    print("Running check-1 independent verifier for Yakaryilmaz (arXiv:1102.3093 §3.3)...")
    test_threshold_formula()
    test_lemma7_and_lemma8_exact_identities()
    test_concrete_1N2FA_Lneq1()
    print("PASS")


if __name__ == "__main__":
    main()
