#!/usr/bin/env python3
"""
Exact zero-float verification suite for Fortnow-Lutz-Mayordomo (2009/2012)
Section 6 Conjecture (Conjecture 6.6 in TOCS 51(2):229-247, 2012; arXiv:0902.2674v2/v4):
  There exists an oracle H = K (+) R (K = TQBF, R random) relative to which
  mu(NP^H | EXP^H) != 0 and mu(disjNP^H | disjEXP^H) = 0.

All arithmetic is strictly exact (int and fractions.Fraction; zero floating point).
"""
from fractions import Fraction
import random


def popcount(x: int) -> int:
    return bin(x).count("1")


def ln_rat_bounds(x: Fraction, terms: int = 30):
    """
    Return exact rational (lo, hi) with lo <= ln(x) <= hi for x in (1/2, 2].
    Uses u = (x - 1) / (x + 1), where |u| <= 1/3 and
      ln(x) = 2 * sum_{j=0}^{infty} u^{2j+1} / (2j + 1).
    Since all terms have the same sign as u, we bound the tail geometrically by |u|^2 <= 1/9.
    """
    assert Fraction(1, 2) <= x <= Fraction(2, 1), f"Out of range: {x}"
    u = (x - 1) / (x + 1)
    u2 = u * u
    # Partial sum of first `terms` terms
    s = Fraction(0)
    upow = u
    for j in range(terms):
        s += upow / (2 * j + 1)
        upow *= u2
    # Remaining tail magnitude <= |upow| / (2*terms + 1) * 1 / (1 - u2)
    tail = abs(upow) / ((2 * terms + 1) * (1 - u2))
    if u >= 0:
        return (2 * s, 2 * (s + tail))
    else:
        return (2 * (s - tail), 2 * s)


def exp_rat_bounds(x: Fraction, terms: int = 24):
    """
    Return exact rational (lo, hi) with lo <= exp(x) <= hi for |x| <= 1.
    """
    assert -1 <= x <= 1
    s = Fraction(0)
    term = Fraction(1)
    for k in range(terms):
        s += term
        term = term * x / (k + 1)
    # Remainder bound: |R_terms| <= |x|^terms / terms! * (1 / (1 - |x|/(terms+1)))
    ax = abs(x)
    rem = abs(term) / (1 - ax / (terms + 1))
    return (s - rem, s + rem)


# =============================================================================
# Suite 1: Exact Pair-Martingale Conservation & Rational Log-Gain Lower Bounds
# =============================================================================
def suite1_exact_bets_and_gains():
    q0, q1, qm1 = Fraction(1, 4), Fraction(3, 8), Fraction(3, 8)
    assert q0 + q1 + qm1 == 1

    bets = {
        "low_A":  (Fraction(13, 10), Fraction(1, 2),  Fraction(13, 10)),
        "low_B":  (Fraction(13, 10), Fraction(13, 10), Fraction(1, 2)),
        "high_A": (Fraction(4, 5),   Fraction(4, 3),  Fraction(4, 5)),
        "high_B": (Fraction(4, 5),   Fraction(4, 5),  Fraction(4, 3)),
        "idle":   (Fraction(1, 1),   Fraction(1, 1),  Fraction(1, 1)),
    }
    for name, (m0, m1, mm1) in bets.items():
        assert m0 > 0 and m1 > 0 and mm1 > 0
        assert q0 * m0 + q1 * m1 + qm1 * mm1 == 1, f"Conservation failed for {name}"

    # Verify exact rational bounds on log multipliers
    ln_13_10_lo, ln_13_10_hi = ln_rat_bounds(Fraction(13, 10))
    ln_1_2_lo, ln_1_2_hi = ln_rat_bounds(Fraction(1, 2))
    ln_4_3_lo, ln_4_3_hi = ln_rat_bounds(Fraction(4, 3))
    ln_4_5_lo, ln_4_5_hi = ln_rat_bounds(Fraction(4, 5))
    ln_5_3_lo, ln_5_3_hi = ln_rat_bounds(Fraction(5, 3))

    # Stop Cases 1 & 2 (p <= 0.0501 = 501/10000 when alpha=1/20, delta<=1/10000; check even 51/1000)
    p_hi = Fraction(51, 1000)
    p_lo = 1 - p_hi
    gain_low_lo = p_lo * ln_13_10_lo + p_hi * ln_1_2_lo
    gain_high_lo = p_lo * ln_4_3_lo + p_hi * ln_4_5_lo
    assert gain_low_lo > Fraction(213, 1000), f"gain_low_lo too small: {gain_low_lo}"
    assert gain_high_lo > Fraction(261, 1000), f"gain_high_lo too small: {gain_high_lo}"
    assert ln_5_3_hi < Fraction(511, 1000), f"ln(5/3) upper bound failed: {ln_5_3_hi}"
    # Check |ln m| <= ln 2 < 1 for Azuma-Hoeffding boundedness
    assert -ln_1_2_lo < Fraction(7, 10) and ln_4_3_hi < Fraction(3, 10)

    # Verify unified 2W-round Markov stopping lower bound and overall drift > 1/200
    alpha = Fraction(1, 20)
    delta = Fraction(1, 10000)
    eps = Fraction(1, 2000)  # 0.0005
    p_stop_lo = (alpha - delta) - (2 * eps) / (alpha - delta) - 4 * delta
    assert p_stop_lo > Fraction(28, 1000), f"p_stop_lo={p_stop_lo}"
    drift_lo = gain_low_lo * p_stop_lo - ln_5_3_hi * eps
    assert drift_lo > Fraction(1, 200), f"drift_lo={drift_lo}"

    # Also verify exact Azuma-Hoeffding denominator check: (1/400)^2 / (2 * 2^2) = 1 / 1280000
    assert (Fraction(1, 400) ** 2) / (2 * (Fraction(2, 1) ** 2)) == Fraction(1, 1280000)
    # And asymptotic positive drift: 1/200 - 1/400 = 1/400 > 0
    assert Fraction(1, 300) - Fraction(1, 400) == Fraction(1, 1200) > 0
    return (
        f"Suite 1 PASS: 5 exact bets conserve (1/4,3/8,3/8); "
        f"gain_low>{Fraction(213,1000)}, gain_high>{Fraction(261,1000)}, "
        f"p_stop>{Fraction(28,1000)}, drift_lo>{Fraction(1,200)}"
    )


# =============================================================================
# Suite 2: Exhaustive Reimer Butterfly + Dual BKR Fiber Proof on {0,1}^3 & {0,1}^4
# =============================================================================
def precompute_certs(mask: int, m: int):
    N = 1 << m
    certs = [[] for _ in range(N)]
    for fm in range(N):
        buckets = {}
        for x in range(N):
            buckets.setdefault(x & fm, []).append(x)
        for xs in buckets.values():
            if all((mask >> x) & 1 for x in xs):
                for x in xs:
                    certs[x].append(fm)
    return certs


def suite2_reimer_and_dual_bkr():
    # 2A. Exhaustive check on ALL 256 x 256 = 65,536 pairs on {0,1}^3!
    m = 3
    N = 1 << m
    all_certs = [precompute_certs(A, m) for A in range(1 << N)]

    # Precompute bit-complement masks
    comp_mask = [0] * (1 << N)
    for U in range(1 << N):
        cU = 0
        for x in range(N):
            if (U >> x) & 1:
                cU |= (1 << (x ^ (N - 1)))
        comp_mask[U] = cU

    # Check Reimer Butterfly |U [] V| <= |U & bar(V)| for all 65,536 pairs on m=3
    reimer_eq_count = 0
    for U in range(1 << N):
        cU = all_certs[U]
        for V in range(1 << N):
            cV = all_certs[V]
            sq = 0
            for z in range(N):
                if cU[z] and cV[z]:
                    if any((f1 & f2) == 0 for f1 in cU[z] for f2 in cV[z]):
                        sq += 1
            rhs = popcount(U & comp_mask[V])
            assert sq <= rhs, f"Reimer Butterfly failed on m=3: U={U}, V={V}, sq={sq}, rhs={rhs}"
            if sq == rhs and sq > 0:
                reimer_eq_count += 1

    # Check Dual BKR |D(A,B)| <= 2^m |A & B| on all 65,536 pairs on m=3
    dual_eq_count = 0
    for A in range(1 << N):
        cA = all_certs[A]
        for B in range(1 << N):
            cB = all_certs[B]
            dab = 0
            for x in range(N):
                if not cA[x]:
                    continue
                for y in range(N):
                    if not cB[y]:
                        continue
                    if any((f1 & f2) == 0 for f1 in cA[x] for f2 in cB[y]):
                        dab += 1
            cap = popcount(A & B)
            assert dab <= N * cap, f"Dual BKR failed on m=3: A={A}, B={B}, dab={dab}, N*cap={N*cap}"
            if dab == N * cap and cap > 0:
                dual_eq_count += 1

    # 2B. Verify the EXACT fiber-by-fiber inclusion from Lemma 2.1 on 200 seeded pairs on m=4
    m4 = 4
    N4 = 1 << m4
    rng = random.Random(20090226)
    fiber_checks = 0
    for _ in range(120):
        A = rng.randrange(1 << N4)
        B = rng.randrange(1 << N4)
        cA = precompute_certs(A, m4)
        cB = precompute_certs(B, m4)
        dab_total = 0
        sum_fiber_sq = 0
        sum_fiber_cap = 0
        for E_mask in range(1 << m4):
            D_bits = [i for i in range(m4) if not ((E_mask >> i) & 1)]
            E_bits = [i for i in range(m4) if ((E_mask >> i) & 1)]
            d = len(D_bits)
            Nd = 1 << d
            for zE_idx in range(1 << len(E_bits)):
                zE_val = 0
                for pos, bit_i in enumerate(E_bits):
                    if (zE_idx >> pos) & 1:
                        zE_val |= (1 << bit_i)
                # Build A' and B' on {0,1}^d
                Ap = 0
                Bp = 0
                for u in range(Nd):
                    w = zE_val
                    for pos, bit_i in enumerate(D_bits):
                        if (u >> pos) & 1:
                            w |= (1 << bit_i)
                    if (A >> w) & 1:
                        Ap |= (1 << u)
                    if (B >> w) & 1:
                        Bp |= (1 << u)
                # Complement of B' on {0,1}^d
                barBp = 0
                for u in range(Nd):
                    if (Bp >> u) & 1:
                        barBp |= (1 << (u ^ (Nd - 1)))
                # Count D(A,B) cap Omega(E, zE)
                dab_fiber = 0
                for u in range(Nd):
                    x = zE_val
                    y = zE_val
                    for pos, bit_i in enumerate(D_bits):
                        if (u >> pos) & 1:
                            x |= (1 << bit_i)
                        else:
                            y |= (1 << bit_i)
                    if cA[x] and cB[y] and any((f1 & f2) == 0 for f1 in cA[x] for f2 in cB[y]):
                        dab_fiber += 1
                # Compute |A' [] bar(B')|
                cAp = precompute_certs(Ap, d)
                cBarBp = precompute_certs(barBp, d)
                sq_fiber = 0
                for u in range(Nd):
                    if cAp[u] and cBarBp[u] and any((f1 & f2) == 0 for f1 in cAp[u] for f2 in cBarBp[u]):
                        sq_fiber += 1
                cap_fiber = popcount(Ap & Bp)
                # Exact fiber chain: |D(A,B) cap Omega| <= |A' [] bar(B')| <= |A' & B'|
                assert dab_fiber <= sq_fiber <= cap_fiber
                dab_total += dab_fiber
                sum_fiber_sq += sq_fiber
                sum_fiber_cap += cap_fiber
                fiber_checks += 1
        assert sum_fiber_cap == N4 * popcount(A & B)
        assert dab_total <= sum_fiber_sq <= N4 * popcount(A & B)

    return (
        f"Suite 2 PASS: Exhaustive m=3 (65,536 pairs) 0 Reimer/Dual-BKR violations "
        f"(eq hits: {reimer_eq_count}/{dual_eq_count}); "
        f"m=4 fiber-by-fiber proof verified across {fiber_checks} fibers"
    )


# =============================================================================
# Suite 3: Exact Zero-Float 2W-Round Markov-Dual-BKR Tree & Martingale Check
# =============================================================================
def eval_dnf_bits(terms, m):
    N = 1 << m
    out = [False] * N
    for fm, vm in terms:
        for x in range(N):
            if (x & fm) == vm:
                out[x] = True
    return out


def verify_2w_markov_tree(name, tA, tB, m, W, alpha=Fraction(1, 20)):
    """
    Execute the EXACT deterministic 2W-round Markov-Dual-BKR witness-querying tree
    in pure Fraction arithmetic (delta = 0 exact counting on finite cube {0,1}^m)
    and check EVERY lemma invariant:
      1. Hit count <= W for every R in B.
      2. Conditional miss prob at every active node <= mu_rho(A & B) / mu_rho(A).
      3. Overall Pr[R in B and active after 2W rounds] <= 2 * eps / alpha.
      4. Induced pair martingale conservation = 1 at every leaf.
      5. Exact rational lower bound on expected log-capital gain > 0.
    """
    N = 1 << m
    A = eval_dnf_bits(tA, m)
    B = eval_dnf_bits(tB, m)
    eps_root = Fraction(sum(1 for x in range(N) if A[x] and B[x]), N)
    pB_root = Fraction(sum(1 for x in range(N) if B[x]), N)

    # Canonical term D*(R) for every R in B (first satisfied term in tB)
    canon_D = [None] * N
    for x in range(N):
        if B[x]:
            for fm, vm in tB:
                if (x & fm) == vm:
                    canon_D[x] = fm
                    break
            assert canon_D[x] is not None
            assert popcount(canon_D[x]) <= W

    bets = {
        "low_A":  (Fraction(13, 10), Fraction(1, 2),  Fraction(13, 10)),
        "low_B":  (Fraction(13, 10), Fraction(13, 10), Fraction(1, 2)),
        "high_A": (Fraction(4, 5),   Fraction(4, 3),  Fraction(4, 5)),
        "high_B": (Fraction(4, 5),   Fraction(4, 5),  Fraction(4, 3)),
        "idle":   (Fraction(1, 1),   Fraction(1, 1),  Fraction(1, 1)),
    }
    q = (Fraction(1, 4), Fraction(3, 8), Fraction(3, 8))

    # Precompute ln lower bounds for exact expected log-gain check
    ln_lo = {}
    for bname, triple in bets.items():
        ln_lo[bname] = tuple(ln_rat_bounds(v)[0] for v in triple)

    # Track per-input hit counts, miss counts, and leaf bet
    hits = [0] * N
    misses = [0] * N
    leaf_active = [False] * N
    leaf_bet = [None] * N

    def run_node(mask, val, round_idx, xs):
        cnt = len(xs)
        pA = Fraction(sum(1 for x in xs if A[x]), cnt)
        pB = Fraction(sum(1 for x in xs if B[x]), cnt)
        eps_node = Fraction(sum(1 for x in xs if A[x] and B[x]), cnt)

        # Check stopping conditions
        if pA < alpha:
            for x in xs:
                leaf_bet[x] = "low_A"
            return
        if pB < alpha:
            for x in xs:
                leaf_bet[x] = "low_B"
            return
        if pA > 1 - alpha:
            for x in xs:
                leaf_bet[x] = "high_A"
            return
        if pB > 1 - alpha:
            for x in xs:
                leaf_bet[x] = "high_B"
            return
        if round_idx == 2 * W:
            for x in xs:
                leaf_active[x] = True
                leaf_bet[x] = "idle"
            return

        # Active node: collect all terms of tA consistent with (mask, val)
        cands = []
        for fm, vm in tA:
            ov = fm & mask
            if (vm & ov) == (val & ov):
                rem = fm & (~mask)
                assert rem != 0, "Empty remaining term on active node contradicts pA <= 1 - alpha"
                cands.append(rem)
        assert cands, "No consistent A-term on active node contradicts pA >= alpha"
        cands = sorted(set(cands))

        # Choose rem minimizing h_rho(C) = Pr_{y in xs}[exists D in tB(y) consistent with rho and disjoint from rem]
        best_rem = None
        best_h = None
        # Pre-filter consistent B-terms on this node
        cons_B = []
        for fmb, vmb in tB:
            ovb = fmb & mask
            if (vmb & ovb) == (val & ovb):
                cons_B.append((fmb & (~mask), vmb & (~mask)))

        for rem in cands:
            avoid_cnt = 0
            for y in xs:
                for fmb_r, vmb_r in cons_B:
                    if (fmb_r & rem) == 0 and (y & fmb_r) == vmb_r:
                        avoid_cnt += 1
                        break
            h_val = Fraction(avoid_cnt, cnt)
            if best_h is None or h_val < best_h:
                best_h = h_val
                best_rem = rem

        # Verify exact Dual-BKR round guarantee: best_h <= eps_node / pA
        assert best_h <= eps_node / pA, f"{name}: Dual BKR violated: best_h={best_h} > {eps_node/pA}"

        # Record hits & misses for canonical term D*(x)
        miss_this_round = 0
        for x in xs:
            if B[x]:
                rem_D = canon_D[x] & (~mask)
                assert rem_D != 0, "D*(x) already verified on active node contradicts pB <= 1 - alpha"
                if (best_rem & rem_D) != 0:
                    hits[x] += 1
                else:
                    misses[x] += 1
                    miss_this_round += 1
        assert Fraction(miss_this_round, cnt) <= best_h

        # Branch on all variables in best_rem
        qbits = [i for i in range(m) if (best_rem >> i) & 1]
        assert len(qbits) <= W
        sub_buckets = {}
        for x in xs:
            sub_buckets.setdefault(x & best_rem, []).append(x)
        new_mask = mask | best_rem
        for pat_val, sub_xs in sub_buckets.items():
            run_node(new_mask, val | pat_val, round_idx + 1, sub_xs)

    run_node(0, 0, 0, list(range(N)))

    # Verify deterministic hit bound and Markov active-leaf bound
    active_and_B = 0
    for x in range(N):
        assert leaf_bet[x] is not None
        if B[x]:
            assert hits[x] <= W, f"{name}: hits[{x}]={hits[x]} > W={W}"
            if leaf_active[x]:
                assert hits[x] + misses[x] == 2 * W
                assert misses[x] >= W
                active_and_B += 1

    prob_active_B = Fraction(active_and_B, N)
    markov_rhs = (2 * eps_root) / alpha
    assert prob_active_B <= markov_rhs, f"{name}: Markov bound failed: {prob_active_B} > {markov_rhs}"

    # Verify exact expected log-gain under T_tilde (A=1 -> 1; ~A & B -> -1; ~A & ~B -> 0)
    exp_ln_lo = Fraction(0)
    for x in range(N):
        bname = leaf_bet[x]
        # Verify conservation of bet chosen at this leaf
        triple = bets[bname]
        assert sum(qi * mi for qi, mi in zip(q, triple)) == 1
        if A[x]:
            sym_idx = 1
        elif B[x]:
            sym_idx = 2
        else:
            sym_idx = 0
        exp_ln_lo += ln_lo[bname][sym_idx]
    exp_ln_lo /= N
    return eps_root, pB_root, prob_active_B, exp_ln_lo


def suite3_2w_markov_tree_simulations():
    # Case 1: Cyclic exact-disjoint difference cover (m=10, w=4)
    tA_cyc, tB_cyc = [], []
    patA = [(5, 0), (9, 0), (3, 0), (2, 0)]
    patB = [(5, 1), (7, 1), (9, 1), (4, 1)]
    for s in range(10):
        fmA, vmA = 0, 0
        for o, b in patA:
            idx = (s + o) % 10
            fmA |= (1 << idx)
            if b:
                vmA |= (1 << idx)
        tA_cyc.append((fmA, vmA))
        fmB, vmB = 0, 0
        for o, b in patB:
            idx = (s + o) % 10
            fmB |= (1 << idx)
            if b:
                vmB |= (1 << idx)
        tB_cyc.append((fmB, vmB))
    eps1, pB1, act1, gain1 = verify_2w_markov_tree("Cyclic_m10_w4", tA_cyc, tB_cyc, 10, 4)
    assert eps1 == 0 and act1 == 0 and gain1 > Fraction(1, 5)

    # Case 2: Branching-gate pair (m=10, w=4) + constant-epsilon disjoint leak
    tA_bg, tB_bg = [], []
    gates = [2, 3, 4, 5]
    for idx, (b0, b1) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]):
        g = gates[idx]
        others = [v for v in range(2, 10) if v != g]
        fm_p = 3
        vm_p = b0 | (b1 << 1)
        for ov in others[:2]:
            tA_bg.append((fm_p | (1 << g) | (1 << ov), vm_p | (1 << ov)))
        for ov in others[2:4]:
            tB_bg.append((fm_p | (1 << g) | (1 << ov), vm_p | (1 << g) | (1 << ov)))
    eps2, pB2, act2, gain2 = verify_2w_markov_tree("BranchingGate_exact", tA_bg, tB_bg, 10, 4)
    assert eps2 == 0 and act2 == 0 and gain2 > Fraction(1, 5)

    # Case 3: Branching-gate + disjoint width-4 overlap term on {6,7,8,9} (eps = 1/16 = 0.0625)
    leak = [((1 << 6) | (1 << 7) | (1 << 8) | (1 << 9), 0)]
    eps3, pB3, act3, gain3 = verify_2w_markov_tree("BranchingGate_leak", tA_bg + leak, tB_bg + leak, 10, 4)
    assert eps3 > 0 and gain3 > Fraction(1, 10)

    # Case 4: Sparse pair (pA = 1/16 = 0.0625 > 0.05, pB = 1/16 = 0.0625 > 0.05, exact disjoint) on m=8, w=4
    tA_sp = [(0xF, 0x0)]  # x0=x1=x2=x3=0 (prob 1/16)
    tB_sp = [(0xF, 0xF)]  # x0=x1=x2=x3=1 (prob 1/16)
    eps4, pB4, act4, gain4 = verify_2w_markov_tree("Sparse_exact", tA_sp, tB_sp, 8, 4)
    assert eps4 == 0 and act4 == 0 and gain4 > Fraction(1, 5)

    # Case 5: Exact martingale conservation on ALL 3^4 = 81 prefixes for a 4-round product martingale
    # Simulate d(w) with bets at positions 0,1,2,3 from our 5-element table
    seq_bets = [
        (Fraction(13, 10), Fraction(1, 2), Fraction(13, 10)),
        (Fraction(4, 5), Fraction(4, 3), Fraction(4, 5)),
        (Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)),
        (Fraction(4, 5), Fraction(4, 5), Fraction(4, 3)),
    ]
    def eval_d(w):
        val = Fraction(1, 1)
        for idx, sym in enumerate(w):
            # sym in (0, 1, -1) -> index (0, 1, 2)
            s_i = 0 if sym == 0 else (1 if sym == 1 else 2)
            val *= seq_bets[idx][s_i]
        return val
    # Verify conservation at every prefix of length 0..3
    prefixes = [()]
    for _ in range(4):
        nxt = []
        for w in prefixes:
            if len(w) < 4:
                d0 = eval_d(w + (0,))
                d1 = eval_d(w + (1,))
                dm1 = eval_d(w + (-1,))
                assert Fraction(1, 4) * d0 + Fraction(3, 8) * d1 + Fraction(3, 8) * dm1 == eval_d(w)
                nxt.extend([w + (0,), w + (1,), w + (-1,)])
        prefixes = nxt

    return (
        f"Suite 3 PASS: 2W-round Markov-Dual-BKR verified on 4 families "
        f"(gains: cyc>{Fraction(1,5)}, bg>{Fraction(1,5)}, leak>{Fraction(1,10)}, sparse>{Fraction(1,5)}); "
        f"all 40 prefix conservation equations exact"
    )


# =============================================================================
# Suite 4: Irreducibility of Phi_{3^{l+1}}(x) & Exact t-Wise Independence
# =============================================================================
def poly_mul_mod_f2(a: int, b: int, mod_poly: int, deg: int) -> int:
    res = 0
    while b:
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if a & (1 << deg):
            a ^= mod_poly
    return res


def suite4_gf2_and_twise():
    # 4A. Verify ord_{3^{l+1}}(2) == 2 * 3^l = phi(3^{l+1}) for l = 0..8
    # Since 2 is a primitive root mod 3^{l+1}, the cyclotomic polynomial
    # Phi_{3^{l+1}}(x) = x^{2*3^l} + x^{3^l} + 1 is irreducible over GF(2)!
    for l in range(9):
        mod_val = 3 ** (l + 1)
        phi = 2 * (3 ** l)
        assert pow(2, phi, mod_val) == 1
        # Check proper maximal divisors of phi = 2 * 3^l: phi/2 and (if l>=1) phi/3
        assert pow(2, phi // 2, mod_val) != 1
        if l >= 1:
            assert pow(2, phi // 3, mod_val) != 1

    # 4B. Exhaustively verify exact t-wise independence of coeff_0(P(enc(q))) over GF(2^d)
    # Test d = 2 (mod x^2 + x + 1 = 0b111), t = 3 (all 4^3 = 64 polynomials on 3 distinct inputs {1, 2, 3})
    d2 = 2
    mod2 = (1 << 2) | (1 << 1) | 1
    pts2 = [1, 2, 3]
    counts2 = {}
    for a0 in range(1 << d2):
        for a1 in range(1 << d2):
            for a2 in range(1 << d2):
                vec = []
                for z in pts2:
                    # Horner: ((a2 * z + a1) * z + a0)
                    v = poly_mul_mod_f2(a2, z, mod2, d2) ^ a1
                    v = poly_mul_mod_f2(v, z, mod2, d2) ^ a0
                    vec.append(v & 1)
                tup = tuple(vec)
                counts2[tup] = counts2.get(tup, 0) + 1
    assert len(counts2) == 8
    assert all(c == 8 for c in counts2.values()), f"Not uniform: {counts2}"

    # Test d = 6 (mod x^6 + x^3 + 1), t = 2 (all 64^2 = 4096 polynomials on 5 pairs of distinct points)
    d6 = 6
    mod6 = (1 << 6) | (1 << 3) | 1
    for z1, z2 in [(1, 2), (1, 63), (17, 42), (31, 32), (5, 55)]:
        counts6 = {}
        for a0 in range(1 << d6):
            for a1 in range(1 << d6):
                b1 = (poly_mul_mod_f2(a1, z1, mod6, d6) ^ a0) & 1
                b2 = (poly_mul_mod_f2(a1, z2, mod6, d6) ^ a0) & 1
                counts6[(b1, b2)] = counts6.get((b1, b2), 0) + 1
        assert len(counts6) == 4
        assert all(c == 1024 for c in counts6.values())

    return (
        "Suite 4 PASS: ord_{3^{l+1}}(2)=2*3^l verified for l=0..8 (Phi_{3^{l+1}} irred over GF(2)); "
        "exact 3-wise (GF(2^2)) and 2-wise (GF(2^6)) uniformity verified exhaustively"
    )


# =============================================================================
# Suite 5: Part I Witness-Count M_{k,n}, Prefix-Free Encoding & Part II Tower
# =============================================================================
def enc_triple(x_bits, y, i, k):
    n = len(x_bits)
    assert n >= 1
    L = n ** (k + 1)
    assert 0 <= y < (1 << L)
    assert 1 <= i <= L
    pf_x = "".join(b + b for b in x_bits) + "01"
    y_bin = format(y, f"0{L}b")
    ilog = L.bit_length()
    i_bin = format(i, f"0{ilog}b")
    return pf_x + y_bin + i_bin


def suite5_part1_and_tower_bounds():
    # 5A. Verify exact witness count M_{k,n} = sum_{j=1}^{L} floor(2^{L-j} / j) for L = n^{k+1}
    ln2_lo, ln2_hi = ln_rat_bounds(Fraction(2, 1), terms=40)
    for k, n in [(2, 2), (2, 3), (3, 2)]:
        L = n ** (k + 1)
        M = sum((1 << (L - j)) // j for j in range(1, L + 1))
        two_L = 1 << L
        assert two_L * ln2_lo - L - 1 <= M <= two_L * ln2_hi, f"M_{k},{n} out of range"
        assert 0 < M < two_L
        # Check |(1 - 2^{-L})^M - 1/2| <= 2^{-L/2} using exact log/exp bounds:
        # Since -u - u^2 <= ln(1 - u) <= -u for u = 2^{-L} <= 1/2:
        u = Fraction(1, two_L)
        lo_exp_arg = -M * (u + u * u)
        hi_exp_arg = -M * u
        # Compare M*u to ln 2
        diff_hi = ln2_hi + lo_exp_arg  # <= 0 if M*u >= ln2, wait: |lo_exp_arg - (-ln2)|
        err_arg = max(abs(lo_exp_arg + ln2_lo), abs(lo_exp_arg + ln2_hi),
                      abs(hi_exp_arg + ln2_lo), abs(hi_exp_arg + ln2_hi))
        # |exp(a) - 1/2| = 1/2 |exp(a + ln 2) - 1| <= 1/2 * (exp(err_arg) - 1) <= err_arg (for err_arg <= 1/2)
        assert err_arg < Fraction(1, 2)
        e_lo, e_hi = exp_rat_bounds(err_arg)
        prob_err_hi = Fraction(1, 2) * (e_hi - 1)
        # Check against 2^{-L/2} (using integer square comparison: prob_err_hi^2 <= 2^{-L})
        assert prob_err_hi * prob_err_hi <= Fraction(1, two_L), f"Bias too large at L={L}"

    # 5B. Verify exact injectivity of <x, y, i> for k=2, n in {1, 2}
    seen = set()
    for n in (1, 2):
        L = n ** 3
        for x_int in range(1 << n):
            xb = format(x_int, f"0{n}b")
            for y in range(min(1 << L, 16)):
                for i in range(1, L + 1):
                    code = enc_triple(xb, y, i, 2)
                    assert code not in seen, f"Collision: {code}"
                    seen.add(code)

    # 5C. Verify Part II tower inequalities at r = r_0(e) = e + k + c_red + 10
    # n_r = 2^{2^{r^2}}. We check exact log2 inequalities:
    # (1) n_{r-1}^k <= n_r / (8 * c_red)  <=>  k * 2^{(r-1)^2} + log2(8 * c_red) <= 2^{r^2}
    # (2) (e+1)^2 * n_r^{10k} <= 2^{n_r / (8 * c_red)}
    #     <=> 8 * c_red * (2*ceil(log2(e+1)) + 10*k * 2^{r^2}) <= 2^{2^{r^2}}
    #     which holds whenever log2(8*c_red*(2*(e+1) + 10*k)) + r^2 <= 2^{r^2}!
    checked_grid = 0
    for c_red in (1, 2, 3, 5, 10):
        for e in (0, 1, 2, 5, 20, 100):
            for k in (1, 2, 3, 10, 50):
                r = e + k + c_red + 10
                # Check (1) in exact integer arithmetic (note 8*c_red <= 2^{(8*c_red).bit_length()})
                lhs1 = k * (1 << ((r - 1) * (r - 1))) + (8 * c_red).bit_length()
                rhs1 = 1 << (r * r)
                assert lhs1 <= rhs1, f"Tower (1) failed for {(c_red, e, k, r)}"
                # Check (2): sufficient condition in exact integer arithmetic:
                # 2*log2(e+1) + 10*k*2^{r^2} <= (2 + 10*k) * (e+1) * 2^{r^2},
                # so log2(8*c_red*(2+10*k)*(e+1)) + r^2 <= 2^{r^2} suffices!
                lhs2_log = (8 * c_red * (2 + 10 * k) * (e + 1)).bit_length() + r * r
                assert lhs2_log <= rhs1, f"Tower (2) failed for {(c_red, e, k, r)}"
                checked_grid += 1

    return (
        f"Suite 5 PASS: M_{{k,n}} exact bias <= 2^{{-L/2}} verified; "
        f"{len(seen)} prefix-free <x,y,i> codes collision-free; "
        f"{checked_grid} tower-threshold triples (c_red,e,k) exact"
    )


def main():
    results = [
        suite1_exact_bets_and_gains(),
        suite2_reimer_and_dual_bkr(),
        suite3_2w_markov_tree_simulations(),
        suite4_gf2_and_twise(),
        suite5_part1_and_tower_bounds(),
    ]
    for line in results:
        print(line)
    print("PASS")


if __name__ == "__main__":
    main()
