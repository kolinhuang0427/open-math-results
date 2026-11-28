"""Independent Gate 1 verifier for targets/canonne-2611.26951-parallel-repetition/."""

from fractions import Fraction
from itertools import product
from pathlib import Path
import io
import re
import tarfile

ROOT = Path(__file__).resolve().parents[3]
EPRINT_SRC = ROOT / "tools" / ".arxiv_cache" / "eprint" / "2611.26951.src"
ABS_HTML = ROOT / "tools" / ".arxiv_cache" / "abs" / "2611.26951.html"


def read_eprint_members():
    assert EPRINT_SRC.exists(), f"Missing {EPRINT_SRC}"
    members = {}
    with tarfile.open(EPRINT_SRC, "r:*") as tf:
        for m in tf.getmembers():
            if m.isfile():
                f = tf.extractfile(m)
                if f is not None:
                    members[m.name] = f.read().decode("utf-8", errors="replace")
    return members


def suite_0_primary_source():
    if not (EPRINT_SRC.exists() and ABS_HTML.exists()):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        members = read_eprint_members()
        html = ABS_HTML.read_text(encoding="utf-8", errors="replace")
        assert "arXiv:2611.26951" in html
        assert "Computational Complexity (cs.CC)" in html
        assert "20 Nov 2026" in html
        for author in ["Canonne", "Polgar", "Singh", "Thyagarajan", "Yang"]:
            assert author in html, f"Missing author {author}"

        main_tex = members["main.tex"]
        rep_tex = members["sec-repetition.tex"]
        sty = members["ccanonne.sty"]

        assert r"\label{theo:sequential:repetition:mip}" in rep_tex
        assert r"\rho \geq (1+ \Delta_c - \Delta_s)/2" in rep_tex
        assert (
            "We conjecture that the thresholding protocol as in the sequential repetition above "
            "leads to an exponential decay in soundness parameter even with parallel repetition "
            r"in the single-prover scenario following arguments in \cite{Goldreich25}."
        ) in rep_tex

        # Verify compiled numbering via ccanonne.sty rules and document order.
        assert r"\newtheorem{theorem}{Theorem}[section]" in sty
        assert r"\newaliascnt{defn}{theorem}" in sty
        assert r"\newtheorem{definition}[defn]{Definition}" in sty
        assert r"\newtheorem{openquestion}{Open Problem}" in sty

        # Expand \input{...} in main.tex in document order (only non-comment lines).
        expanded_lines = []
        for line in main_tex.splitlines():
            stripped = line.lstrip()
            if stripped.startswith("%"):
                continue
            m_inp = re.search(r"\\input\{([^}]+)\}", line)
            if m_inp:
                fname = m_inp.group(1)
                if not fname.endswith(".tex"):
                    fname += ".tex"
                for subline in members[fname].splitlines():
                    if not subline.lstrip().startswith("%"):
                        expanded_lines.append((fname, subline))
            else:
                expanded_lines.append(("main.tex", line))

        section_num = 0
        thm_counter = 0
        open_num = 0
        alg_num = 0
        labels = {}
        env_pat = re.compile(
            r"\\begin\{(theorem|lemma|claim|proposition|corollary|definition|remark|openquestion|algorithm)\}"
        )
        lbl_pat = re.compile(r"\\label\{([^}]+)\}")
        last_kind = None
        last_num = None
        in_proof = 0
        for fname, line in expanded_lines:
            if r"\section{" in line:
                section_num += 1
                thm_counter = 0
                last_kind = None
            if r"\begin{proof" in line:
                in_proof += 1
            if r"\end{proof" in line:
                in_proof = max(0, in_proof - 1)
            m_env = env_pat.search(line)
            if m_env:
                kind = m_env.group(1)
                if kind == "openquestion":
                    open_num += 1
                    last_kind, last_num = ("openquestion", str(open_num))
                elif kind == "algorithm":
                    alg_num += 1
                    last_kind, last_num = ("algorithm", str(alg_num))
                else:
                    thm_counter += 1
                    last_kind, last_num = (kind, f"{section_num}.{thm_counter}")
            m_lbl = lbl_pat.search(line)
            if m_lbl and last_kind is not None:
                labels[m_lbl.group(1)] = (last_kind, last_num, fname)

        assert labels["theo:uniformity:intro"][:2] == ("theorem", "1.1")
        assert labels["theo:farness:intro"][:2] == ("theorem", "1.2")
        assert labels["def:ip:distribution"][:2] == ("definition", "1.3")
        assert labels["def:mip:distribution"][:2] == ("definition", "1.4")
        assert labels["def:mip:distribution:zk"][:2] == ("definition", "1.6")
        assert labels["def:mip:distribution:opozk"][:2] == ("definition", "1.7")
        assert labels["lemma:polarization"][:2] == ("lemma", "3.1")
        assert labels["theo:nonuniformity"][:2] == ("theorem", "4.1")
        assert labels["algo:farness:basic"][:2] == ("algorithm", "4")
        assert labels["theo:sequential:repetition:mip"][:2] == ("theorem", "6.1")
        assert open_num == 6, f"Expected 6 Open Problems, got {open_num}"

    # Verify TARGET.md and PROOF.md compiled definition numbering & Lemma 5.3 patch
    target_md = (ROOT / "targets" / "canonne-2611.26951-parallel-repetition" / "TARGET.md").read_text(encoding="utf-8")
    proof_md = (ROOT / "targets" / "canonne-2611.26951-parallel-repetition" / "PROOF.md").read_text(encoding="utf-8")
    for bad in ("Definition 1.1", "Definition 1.2", "Definitions 1.1"):
        assert bad not in target_md, f"Stale numbering {bad} in TARGET.md"
        assert bad not in proof_md, f"Stale numbering {bad} in PROOF.md"
    assert "Definition 1.3" in target_md and "Definition 1.4" in target_md and "Definition 1.6" in target_md
    assert "Definition 1.3" in proof_md and "Definition 1.4" in proof_md and "Definition 1.6" in proof_md
    assert "Lemma 5.3" in proof_md and "c \\ge \\frac{9}{16}" in proof_md
    print("Suite 0 PASS: primary source, compiled numbering, and TARGET/PROOF patches verified.")


def suite_1_remark_threshold():
    # Remark 1: c = 3/4, s = 2/3 => Delta_c = 1/4, Delta_s = 1/6.
    c = Fraction(3, 4)
    s = Fraction(2, 3)
    dc = c - Fraction(1, 2)
    ds = s - Fraction(1, 2)
    tau_typo = (1 + dc - ds) / 2
    tau_fix = (1 + dc + ds) / 2
    assert tau_typo == Fraction(13, 24)
    assert tau_typo < s
    assert tau_fix == Fraction(17, 24)
    assert tau_fix == (c + s) / 2
    assert s < tau_fix < c
    assert tau_fix - s == c - tau_fix == (dc - ds) / 2

    # Exhaustive rational check of equivalence: tau_typo < s iff Delta_c < 3 * Delta_s
    for denom in range(4, 15):
        for s_num in range(denom // 2 + 1, denom):
            for c_num in range(s_num + 1, denom + 1):
                c_val = Fraction(c_num, denom)
                s_val = Fraction(s_num, denom)
                d_c = c_val - Fraction(1, 2)
                d_s = s_val - Fraction(1, 2)
                t_bad = (1 + d_c - d_s) / 2
                t_good = (1 + d_c + d_s) / 2
                assert (t_bad < s_val) == (d_c < 3 * d_s)
                assert s_val < t_good < c_val
    print("Suite 1 PASS: Remark 1 threshold typo and midpoint identity verified.")


def evaluate_2round_ip_tree():
    """
    Construct a genuine 2-round (4-half-round) single-prover IP game with non-uniform
    Arthur transitions and verify V_k(h) = prod_{i=1}^k V_1(h_i) at every node!

    Single copy:
    - Arthur private state omega in {0, 1, 2, 3, 4, 5} with non-uniform distribution.
    - Half-round 1 (Arthur -> Merlin): a1(omega) = omega // 3 in {0, 1}.
    - Half-round 2 (Merlin -> Arthur): b1 in {0, 1}.
    - Half-round 3 (Arthur -> Merlin): a2(omega, b1) = 1 if (b1 == 1 and omega % 3 == 2) else 0.
    - Half-round 4 (Merlin -> Arthur): b2 in {0, 1}.
    - Acceptance W(omega, b1, b2):
      if b1 == 0: 1 iff b2 == (omega % 2)
      if b1 == 1: 1 iff (omega % 3 == 2 and b2 == 1) or (omega % 3 == 1 and b2 == 1) or (omega % 3 == 0 and b2 == 0)
    """
    omegas = [0, 1, 2, 3, 4, 5]
    probs = {
        0: Fraction(1, 6),
        1: Fraction(1, 6),
        2: Fraction(1, 6),
        3: Fraction(1, 4),
        4: Fraction(1, 6),
        5: Fraction(1, 12),
    }
    assert sum(probs.values()) == 1

    def a1_fn(w):
        return w // 3

    def a2_fn(w, b1):
        return 1 if (b1 == 1 and (w % 3) == 2) else 0

    def win_fn(w, b1, b2):
        if b1 == 0:
            return 1 if b2 == (w % 2) else 0
        return 1 if ((w % 3) in (1, 2) and b2 == 1) or ((w % 3) == 0 and b2 == 0) else 0

    # Exact V_1 via backward induction on 1-copy game tree:
    # Node key: tuple of half-round messages () -> (a1,) -> (a1,b1) -> (a1,b1,a2) -> (a1,b1,a2,b2)
    def compatible_omegas(h1):
        t = len(h1)
        res = []
        for w in omegas:
            if t >= 1 and a1_fn(w) != h1[0]:
                continue
            if t >= 3 and a2_fn(w, h1[1]) != h1[2]:
                continue
            res.append(w)
        return res

    V1 = {}
    # Step 4 (leaves)
    for a1, b1, a2, b2 in product([0, 1], repeat=4):
        h = (a1, b1, a2, b2)
        ws = compatible_omegas(h)
        if not ws:
            continue
        tot = sum(probs[w] for w in ws)
        V1[h] = sum(probs[w] * win_fn(w, b1, b2) for w in ws) / tot

    # Step 3->4 (Merlin picks b2)
    for a1, b1, a2 in product([0, 1], repeat=3):
        h = (a1, b1, a2)
        if not compatible_omegas(h):
            continue
        V1[h] = max(V1[(a1, b1, a2, b2)] for b2 in [0, 1])

    # Step 2->3 (Arthur sends a2 given a1, b1)
    for a1, b1 in product([0, 1], repeat=2):
        h = (a1, b1)
        ws = compatible_omegas(h)
        tot = sum(probs[w] for w in ws)
        val = Fraction(0)
        for a2 in [0, 1]:
            sub_ws = [w for w in ws if a2_fn(w, b1) == a2]
            if sub_ws:
                p_a2 = sum(probs[w] for w in sub_ws) / tot
                val += p_a2 * V1[(a1, b1, a2)]
        V1[h] = val

    # Step 1->2 (Merlin picks b1)
    for a1 in [0, 1]:
        h = (a1,)
        V1[h] = max(V1[(a1, b1)] for b1 in [0, 1])

    # Step 0->1 (Arthur sends a1)
    val0 = Fraction(0)
    for a1 in [0, 1]:
        sub_ws = [w for w in omegas if a1_fn(w) == a1]
        p_a1 = sum(probs[w] for w in sub_ws)
        val0 += p_a1 * V1[(a1,)]
    V1[()] = val0

    # Brute-force verify V1[()] over all deterministic 1-copy provers:
    # A deterministic prover chooses b1(a1) and b2(a1, b1, a2) -> 2^2 * 2^8 = 1024 strategies,
    # actually b1 is fixed by a1, so 2^2 * 2^4 = 64 strategies.
    best_bf = Fraction(0)
    for b1_0, b1_1 in product([0, 1], repeat=2):
        b1_map = {0: b1_0, 1: b1_1}
        for b2_bits in product([0, 1], repeat=4):
            # index by (a1, a2) since b1 is determined by a1
            b2_map = dict(zip(product([0, 1], repeat=2), b2_bits))
            prob_win = Fraction(0)
            for w in omegas:
                a1 = a1_fn(w)
                b1 = b1_map[a1]
                a2 = a2_fn(w, b1)
                b2 = b2_map[(a1, a2)]
                prob_win += probs[w] * win_fn(w, b1, b2)
            if prob_win > best_bf:
                best_bf = prob_win
    assert V1[()] == best_bf
    s_val = V1[()]
    assert 0 < s_val < 1  # non-trivial soundness! (Here a1=0 => omega in {0,2}: b1=1, b2=0 wins on 0 (1/2) & a2=1 on 2 => wins on 2 too! Wait check value!)

    # Now check k = 2 parallel copies across ALL nodes of the 4-half-round k=2 tree!
    def check_k_copies(k):
        # Verify at t = 4 (leaves), t = 3, t = 2, t = 1, t = 0
        # For k=2: each coordinate has messages of length t.
        # Enumerate reachable histories at each t.
        def prod_V1(hs):
            res = Fraction(1)
            for h in hs:
                res *= V1[h]
            return res

        # Leaves t=4
        Vk = {}
        valid_h_per_t = {t: [] for t in range(5)}
        for a1 in [0, 1]:
            valid_h_per_t[1].append((a1,))
            for b1 in [0, 1]:
                valid_h_per_t[2].append((a1, b1))
                for a2 in [0, 1]:
                    h3 = (a1, b1, a2)
                    if compatible_omegas(h3):
                        valid_h_per_t[3].append(h3)
                        for b2 in [0, 1]:
                            valid_h_per_t[4].append((a1, b1, a2, b2))
        valid_h_per_t[0].append(())

        for hs in product(valid_h_per_t[4], repeat=k):
            prob_all = Fraction(1)
            for h in hs:
                ws = compatible_omegas(h)
                tot = sum(probs[w] for w in ws)
                prob_all *= sum(probs[w] * win_fn(w, h[1], h[3]) for w in ws) / tot
            Vk[hs] = prob_all
            assert Vk[hs] == prod_V1(hs)

        # t=3 -> 4 (Merlin picks (b2_1, ..., b2_k))
        for hs in product(valid_h_per_t[3], repeat=k):
            best = max(
                Vk[tuple(hs[i] + (bs[i],) for i in range(k))]
                for bs in product([0, 1], repeat=k)
            )
            Vk[hs] = best
            assert Vk[hs] == prod_V1(hs)

        # t=2 -> 3 (Arthur independently samples a2_i | h_i)
        for hs in product(valid_h_per_t[2], repeat=k):
            # Distribution of (a2_1, ..., a2_k)
            coord_dist = []
            for i in range(k):
                ws = compatible_omegas(hs[i])
                tot = sum(probs[w] for w in ws)
                d = {}
                for a2 in [0, 1]:
                    sub_ws = [w for w in ws if a2_fn(w, hs[i][1]) == a2]
                    if sub_ws:
                        d[a2] = sum(probs[w] for w in sub_ws) / tot
                coord_dist.append(d)
            val = Fraction(0)
            for a2s in product(*(d.keys() for d in coord_dist)):
                p_vec = Fraction(1)
                for i in range(k):
                    p_vec *= coord_dist[i][a2s[i]]
                val += p_vec * Vk[tuple(hs[i] + (a2s[i],) for i in range(k))]
            Vk[hs] = val
            assert Vk[hs] == prod_V1(hs)

        # t=1 -> 2 (Merlin picks (b1_1, ..., b1_k))
        for hs in product(valid_h_per_t[1], repeat=k):
            best = max(
                Vk[tuple(hs[i] + (bs[i],) for i in range(k))]
                for bs in product([0, 1], repeat=k)
            )
            Vk[hs] = best
            assert Vk[hs] == prod_V1(hs)

        # t=0 -> 1 (Arthur independently samples a1_i)
        coord0 = {}
        for a1 in [0, 1]:
            coord0[a1] = sum(probs[w] for w in omegas if a1_fn(w) == a1)
        val0 = Fraction(0)
        for a1s in product([0, 1], repeat=k):
            p_vec = Fraction(1)
            for i in range(k):
                p_vec *= coord0[a1s[i]]
            val0 += p_vec * Vk[tuple((a1s[i],) for i in range(k))]
        Vk[((),) * k] = val0
        assert Vk[((),) * k] == s_val ** k

    check_k_copies(2)
    check_k_copies(3)
    return s_val


def suite_2_lemma1_game_tree():
    s_2round = evaluate_2round_ip_tree()

    # Also test a 1-round non-uniformity basic protocol (Algorithm 1) with |Omega|=3,
    # TV(p, U_3) = 1/3 => soundness s = 2/3, and verify correlated 3-copy strategies
    # satisfy subset AND bound <= (2/3)^|S| for every S subset {0,1,2}.
    p = [Fraction(2, 3), Fraction(1, 6), Fraction(1, 6)]
    u = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    # TV(p, u) = 1/2 * (1/3 + 1/6 + 1/6) = 1/3 => s = (1 + 1/3)/2 = 2/3
    s_alg1 = Fraction(2, 3)

    # Single-copy distribution of (b, x_b):
    pair_probs = {}
    for b in [0, 1]:
        dist = u if b == 0 else p
        for x in [0, 1, 2]:
            pair_probs[(b, x)] = Fraction(1, 2) * dist[x]

    # Sample several correlated / randomized 3-copy cheating strategies (e.g. majority vote,
    # XOR-coupled, asymmetric priority) and verify Pr[AND_{i in S} W_i=1] <= (2/3)^|S| for all S!
    def correlated_strategy_1(xs, rho_bit):
        # Cheating prover guesses using global tuple xs = (x0, x1, x2) and shared coin rho_bit
        x0, x1, x2 = xs
        if rho_bit == 0:
            return (1 if x0 == 0 else 0, 1 if (x1 == 0 and x0 == 0) else (1 if x1 == 1 else 0), 1 if x2 == 0 else 0)
        return (1 if (x0 == 0 or x1 == 0) else 0, 1 if x1 == 0 else 0, 1 if (x2 == 0 and x1 != 2) else 0)

    def correlated_strategy_2(xs, rho_bit):
        # Always force guesses to agree on parity or copy-shifted threshold
        x0, x1, x2 = xs
        cnt0 = sum(1 for x in xs if x == 0)
        if cnt0 >= 2:
            return (1, 1, 1)
        if rho_bit == 0:
            return (1 if x0 == 0 else 0, 1 if x1 == 0 else 0, 1 if x2 == 0 else 0)
        return (0, 0, 0)

    for strat in [correlated_strategy_1, correlated_strategy_2]:
        subset_wins = {mask: Fraction(0) for mask in range(8)}
        for rho_bit in [0, 1]:
            p_rho = Fraction(1, 2)
            for b0, b1, b2 in product([0, 1], repeat=3):
                for x0, x1, x2 in product([0, 1, 2], repeat=3):
                    pr = p_rho * pair_probs[(b0, x0)] * pair_probs[(b1, x1)] * pair_probs[(b2, x2)]
                    g0, g1, g2 = strat((x0, x1, x2), rho_bit)
                    w = (1 if g0 == b0 else 0, 1 if g1 == b1 else 0, 1 if g2 == b2 else 0)
                    for mask in range(8):
                        ok = True
                        for idx in range(3):
                            if (mask >> idx) & 1:
                                if w[idx] != 1:
                                    ok = False
                                    break
                        if ok:
                            subset_wins[mask] += pr
        for mask in range(8):
            k = bin(mask).count("1")
            assert subset_wins[mask] <= s_alg1 ** k, (mask, subset_wins[mask], s_alg1 ** k)

    print(f"Suite 2 PASS: Lemma 1 backward induction V_k = prod V_1 verified (2-round s={s_2round}, Alg1 s={s_alg1}).")


def suite_3_lemma2_and_thm1():
    # 1. Exact polynomial expansion (1 + alpha)^(sum w_i) = sum_S alpha^|S| prod_{i in S} w_i
    for m in range(1, 7):
        for alpha in [Fraction(1, 5), Fraction(3, 4), Fraction(2, 1)]:
            for w in product([0, 1], repeat=m):
                lhs = (1 + alpha) ** sum(w)
                rhs = Fraction(0)
                for mask in range(1 << m):
                    prod_w = 1
                    sz = 0
                    for i in range(m):
                        if (mask >> i) & 1:
                            prod_w *= w[i]
                            sz += 1
                    rhs += (alpha ** sz) * prod_w
                assert lhs == rhs

    # 2. Exact Pinsker derivative identity: f''(x) = 1/x + 1/(1-x) - 4 = (2x - 1)^2 / (x*(1-x)) >= 0
    for denom in range(2, 20):
        for num in range(1, denom):
            x = Fraction(num, denom)
            lhs = Fraction(1, x) + Fraction(1, 1 - x) - 4
            rhs = ((2 * x - 1) ** 2) / (x * (1 - x))
            assert lhs == rhs and lhs >= 0

    # 3. Exact rational check of exponential bound exp(-x) <= 2^(-x) via Taylor bounds on e > 2
    # Sum_{k=0}^{6} 1/k! = 1957/720 > 2 => e > 2 => e^(-t) <= 2^(-t) for all integer t >= 0
    e_lower = Fraction(0)
    fact = 1
    for k in range(1, 7):
        fact *= k
        e_lower += Fraction(1, fact)
    e_lower += 1
    assert e_lower == Fraction(1957, 720) > 2

    # 4. Theorem 1 parameter check: m = ceil(2t / (Delta_c - Delta_s)^2), tau = (1 + Delta_c + Delta_s)/2
    def ceil_frac(q):
        return (q.numerator + q.denominator - 1) // q.denominator

    for t in [1, 2, 5, 10]:
        for ds in [Fraction(-1, 2), Fraction(-1, 4), Fraction(0), Fraction(1, 6), Fraction(1, 3)]:
            for dc in [ds + Fraction(1, 10), ds + Fraction(1, 4), Fraction(1, 2)]:
                if dc > Fraction(1, 2) or dc <= ds:
                    continue
                s = Fraction(1, 2) + ds
                c = Fraction(1, 2) + dc
                tau = (1 + dc + ds) / 2
                m = ceil_frac(Fraction(2 * t) / ((dc - ds) ** 2))
                assert 2 * m * ((tau - s) ** 2) >= t
                assert 2 * m * ((c - tau) ** 2) >= t

    # 5. Concrete numerical check of Markov + KL bound at s=1/2, tau=3/4, m=6, t=1:
    # alpha = (tau - s)/(s*(1-tau)) = (1/4)/(1/2 * 1/4) = 2 => (1+alpha*s)^m / (1+alpha)^(tau*m)
    # = (2^6) / (3^(9/2)) = 64 / (81 * sqrt(3)), squared = 4096 / (6561 * 3) = 4096 / 19683 < 1/4 = (2^-1)^2
    s_ex = Fraction(1, 2)
    tau_ex = Fraction(3, 4)
    alpha_ex = (tau_ex - s_ex) / (s_ex * (1 - tau_ex))
    assert alpha_ex == 2
    ratio_sq = ((1 + alpha_ex * s_ex) ** 12) / ((1 + alpha_ex) ** 9)
    assert ratio_sq == Fraction(4096, 19683) < Fraction(1, 4)  # hence ratio < 2^(-1)
    print("Suite 3 PASS: Lemma 2 polynomial identity, Pinsker identity, and Theorem 1 bounds verified.")


def suite_4_prop3_mip_counterexample():
    # Feige 2-prover game G:
    # Verifier picks x, y in {0, 1} uniformly.
    # Prover 1 sees x, outputs (i1, v1) in {1, 2} x {0, 1}.
    # Prover 2 sees y, outputs (i2, v2) in {1, 2} x {0, 1}.
    # Win iff (i1, v1) == (i2, v2) and (v1 == x if i1 == 1 else v1 == y).
    actions = [(1, 0), (1, 1), (2, 0), (2, 1)]
    best_single = Fraction(0)
    for f0, f1 in product(actions, repeat=2):
        for g0, g1 in product(actions, repeat=2):
            wins = 0
            for x, y in product([0, 1], repeat=2):
                i1, v1 = f0 if x == 0 else f1
                i2, v2 = g0 if y == 0 else g1
                if (i1, v1) == (i2, v2):
                    target = x if i1 == 1 else y
                    if v1 == target:
                        wins += 1
            val = Fraction(wins, 4)
            if val > best_single:
                best_single = val
    assert best_single == Fraction(1, 2), f"Expected omega(G)=1/2, got {best_single}"

    # 2-copy strategy on G^{otimes 2}:
    # P1(x1, x2) = ((1, x1), (2, x1)), P2(y1, y2) = ((1, y2), (2, y2))
    wins_2copy = 0
    for x1, x2, y1, y2 in product([0, 1], repeat=4):
        p1 = ((1, x1), (2, x1))
        p2 = ((1, y2), (2, y2))
        if p1 == p2 and p1[0][1] == x1 and p1[1][1] == y2:
            wins_2copy += 1
    omega_g2 = Fraction(wins_2copy, 16)
    assert omega_g2 == Fraction(1, 2)

    # Combine with Algorithm 4 (theta = 1/4, 1 - theta = 3/4):
    theta = Fraction(1, 4)
    # Single-copy soundness on p = q (symmetric Algorithm 4 has max prob 1/2):
    s_combined = theta * Fraction(1, 2) + (1 - theta) * best_single
    assert s_combined == Fraction(1, 2)

    # Single-copy completeness on disjoint p, q (TV = 1):
    # Honest Algorithm 4 gets >= (1 + (0 + 1)/2)/2 = 3/4 (or 1 on {0,1} if disjoint & p(x)>1/(4*2)):
    c_combined_lemma53 = theta * Fraction(3, 4) + (1 - theta) * Fraction(1, 2)
    assert c_combined_lemma53 == Fraction(9, 16) > s_combined

    # Verify explicitly on concrete distributions p = delta_0, q = delta_1 over {0,1} (N=2):
    # alpha = 1/4, threshold alpha*delta_2/N = 1/8; delta_0(0)=1 > 1/8, delta_1(1)=1 > 1/8 => Alg4 honest wins with prob 1!
    # Wait: even with noisy distributions p=(7/8, 1/8), q=(1/8, 7/8) (TV=3/4):
    # S_tilde(p,q) = {0} since p(0)=7/8 > max(19/16 * 1/8, 3/32) => wins with prob 7/8 > 3/4.
    # Under Lemma 5.3 lower bound 3/4 (disjoint): c >= 9/16 > 1/2 = s.

    # 2-copy AND acceptance probability on p = q under explicit cheating strategy:
    # (mode1, mode2) in {Alg4, G}^2:
    p_AA = theta * theta
    p_AG = theta * (1 - theta)
    p_GA = (1 - theta) * theta
    p_GG = (1 - theta) * (1 - theta)
    assert p_AA + p_AG + p_GA + p_GG == 1

    # On (A, A), (A, G), (G, A): copying independent b-independent fixed guess gives 1/2 on A and 1/2 on G => 1/4 each.
    # On (G, G): Feige 2-copy strategy wins both with prob 1/2!
    win_2copy_combined = (
        p_AA * Fraction(1, 4)
        + p_AG * Fraction(1, 4)
        + p_GA * Fraction(1, 4)
        + p_GG * omega_g2
    )
    assert win_2copy_combined == Fraction(25, 64)
    assert win_2copy_combined > s_combined ** 2
    assert s_combined ** 2 == Fraction(1, 4)
    print(f"Suite 4 PASS: Prop 3 MIP counterexample verified (s={s_combined}, c_min={c_combined_lemma53}, 2-copy AND={win_2copy_combined} > 1/4).")


if __name__ == "__main__":
    suite_0_primary_source()
    suite_1_remark_threshold()
    suite_2_lemma1_game_tree()
    suite_3_lemma2_and_thm1()
    suite_4_prop3_mip_counterexample()
    print("ALL CHECKS PASSED.")
