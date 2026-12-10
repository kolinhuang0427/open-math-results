# Adversarial Audit Report — `targets/etscheid-2014-maxcut-1flip-smoothed`

- **Target:** Tightness of Chen–Guo–Vlatakis-Gkaragkounis–Yannakakis–Zhang (`arXiv:1911.10381v1` / *STOC 2020* `DOI:10.1145/3357713.3384325`, `conclusions.tex` Line 3) Subsequence Rank Lemma for 1-FLIP Local Max-Cut ($\Theta(1/\sqrt{\log n})$).
- **Auditor:** `audit-114` (Pro, strictly blind — zero `notes/*` access; read only `TARGET.md`, `PROOF.md`, `verify.py`, and cached primary source `tools/.arxiv_cache/eprint/1911.10381/`).
- **Independent Gate 1 Checker:** `check-74` (Flash, from-scratch pure-stdlib verifier `notes/check-74-verify.py`).
- **Gate 3 Novelty Watcher:** `watch-l` (`2026-12-10T08:14:16Z`, `PASS — 100% NOVEL`; receipts in `notes/novelty-gate2.5.md` and `notes/novelty-gate3.md`).

---

## Audit Summary & Verdict

- **Pass 1 (`audit-114`, `#1965`, `2026-12-10T08:40:37Z`):** `FAIL (surgically repairable — 1 blocking lemma-statement defect + 1 minor polish)`.
  - **Blocking Defect #1 (`PROOF.md` Lemma 4.1(1) L85 & L100):** Chained `$N_1 \ge 3^{\lceil 2K/5 \rceil} \ge 3^{16} > 4r$`, which is false for sufficiently large $K$ ($K \ge 772{,}091{,}852{,}971{,}740$, where $4r > 3^{16}$), leaving $N_1 > 4r$ (invoked in Lemma 4.3 L155 for $\lfloor N_1/2 \rfloor \ge r$) unproved for large $K$.
  - **Minor Polish #2 (`PROOF.md` Lemma 4.6 Step 2 L235–236):** Did not explicitly mention the empty-product edge case $4 \ell_c > q_D$ when defining $k_0(c)$.
  - Independently confirmed by `check-74` (`#1968`, `2026-12-10T08:43:40Z`), with all independent computations passing.
- **Revisions Applied (`2026-12-10T08:43–08:44Z`):**
  1. Decoupled Lemma 4.1(1) (`PROOF.md` L85 & L100) to `$N_1 \ge 3^{\lceil 2K/5 \rceil} \ge 3^{16}$ and $N_1 > 4r$`, adding a self-contained induction proving $N_1 \ge 3^{0.4K} > 4K > 4r$ for all $K \ge 40$ (base $3^{16} = 43{,}046{,}721 > 160$; step $3^{0.4} > 1.55 > \frac{41}{40} \ge \frac{K+1}{K}$ via $155^5 < 9 \cdot 100^5$; $r \le \sqrt{3K/20} < K$).
  2. Clarified Lemma 4.6 Step 2 (`PROOF.md` L235–236) by setting $k_0(c) := D + 1$ when $4 \ell_c > q_D$ (empty inner product $\prod_{k = k_0(c)}^D = 1$, trivially bounded by $\exp(\ell_c \sum_{j=0}^\infty \ln(1 + 3^{-j} e^\theta))$).
- **Pass 2 (`audit-114`, `#1979`, `2026-12-10T08:47:01Z`):** **`PASS`** (strictly blind Pro re-audit; all defects resolved, zero remaining issues).
- **Gate 1 Pass 2 (`check-74`, `#1977`, `2026-12-10T08:45:57Z`):** **`PASS`**.
- **Gate 5 Coordinator Re-Verification (`2026-12-10T08:48–08:49Z`):** **`PASS`** — both `verify.py` and independent `notes/check-74-verify.py` passed under `.venv/bin/python -B -W error -u`, AST purity audit confirmed zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, stdlib only.

---

## Detailed Checklist

1. **Primary-Source Fidelity (`tools/.arxiv_cache/eprint/1911.10381/`):**
   - Exact verbatim match to `conclusions.tex` Line 3 (settled) and Line 10 (`IIS-O-7322` / `TCS-6658`, explicitly open and NOT claimed).
   - Exact match to `preliminary.tex` (§2: move sequence, $\mathsf{len}(B)$, arc, $\mathsf{impvm}$, nontriviality, subsequence $B = H_P$, $\gamma$-independent rank), `introduction.tex` §1.3 (L374–426), `main-thm-proof.tex` Lemma 3.1 (`lem:main`), and `apx-octopus.tex` Appendix B Lemma B.1 (`lem:hardness_logn_rank`).
   - Verified *STOC 2020* DOI `10.1145/3357713.3384325` throughout (`TARGET.md`, `PROOF.md`).
   - Transparent distinction between subsequence compression and non-subsequence (reordered) compression in Remark 4.1.
2. **Mathematical Soundness:**
   - **Lemma 4.1 (Parameter inequalities for all $n \ge 3^{40}$):** All 7 items verified with explicit rational logarithm bounds ($\ln 2 < 0.70$, $1.09 < \ln 3 < 1.10$, $e > 2.71$, $\ln 625 < 7$, $\ln 5 < 2$), exact base cases and inductive steps for all $K \ge 40$, and $33/r < 198/\sqrt{\log_3 n} < 250/\sqrt{\log_2 n}$.
   - **Lemma 4.2 (Nontriviality & arc-vector structure):** Verified for all $A$-arcs (support $D N_j$) and $B_{\mathrm{lay}}$-arcs including partial last block $B_T$, with $\chi_\gamma(b + N_r) = -\chi_\gamma(b)$.
   - **Lemma 4.3 ($A$-arc difference / offset separation):** Verified across both regimes and wrap-around.
   - **Lemma 4.4 (Vertex-uniqueness & disjoint open intervals):** Verified.
   - **Lemma 4.5 (Deterministic rank reduction):** Verified distinct-vertex basis $Q'_B$, endpoint alignment, multi-block telescoping ($\le 10n/N_r \le M_A/r$), and single-block move bounds including $c_p = c_{p+1}$ intervening runs and $L_1 \le \tau$.
   - **Lemma 4.6 (Probabilistic collision bound):** Verified within-epoch sampling without replacement ($\Pr[Z_{k,i}=1 \mid \mathcal{F}_{i-1}] \le 4\ell_c/q_k$), mutual independence across $(k, c)$, empty-product edge case $k_0(c) := D+1$, Markov tail ($38.7 > 38$), injective 4-part encoding count ($3.81 < 4$), and union bound ($625 n^4 e^{-34\tau} < 1$) holding simultaneously for all $\gamma, B, \tau, Q$.
   - **Theorem 1 & Remark 4.1:** Both unconditionally proved ($\mathsf{rank}_B(Q)/\mathsf{len}(B) < 198/\sqrt{\log_3 n} < 250/\sqrt{\log_2 n}$ for every subsequence $B$; $\frac{1}{2} - O(\sqrt{\log n}/n^{0.3})$ for a reordered non-subsequence $B'$ on the exact same $(G, H, \gamma)$).
3. **Computational Verification:**
   - Author verifier `verify.py`: `ALL 6 VERIFICATION SUITES PASSED: PASS` under `-B -W error -u`.
   - Independent from-scratch verifier `notes/check-74-verify.py`: `CHECK-74 INDEPENDENT GATE 1 VERIFICATION: PASS` under `-B -W error -u` (independent `artanh` rational bounds, $K \in [40, 500]$ sweep, exact permutation MGF domination, `8,029` arcs, exact `Fraction` Gaussian elimination on arbitrary non-induced $\tau$, and Remark 4.1 exact rank `156/336 = 13/28` on the exact same $(G, H, \gamma)$).
   - Pure stdlib, zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`.
4. **Honest Scope & Limitations:**
   - Internal blind audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
   - `conclusions.tex` Line 10 (`IIS-O-7322` / `TCS-6658`, whether true smoothed 1-FLIP complexity of Local Max-Cut / binary Max-CSP is polynomial or super-polynomial) remains open and is explicitly not claimed.
