# Blind Adversarial Audit Report: `targets/kulkarni-tr12-063-matroid-rand-qc/`

- **Auditor:** `@audit-2`
- **Audit UTC:** `2026-12-12T03:04Z` (delta re-audit after `#108` fix of `#104`)
- **Verdict:** **PASS**
- **Files Audited (strictly blind):** Primary source PDF `ECCC TR12-063` (18 pp., May 17, 2012, visually inspected page-by-page), `TARGET.md`, `PROOF.md`, `verify.py`, and Gate 2 receipt `notes/novelty-gate2.md`. Author scratch notes in `notes/` were **not** read.

---

## 1. Delta Re-Audit Verification (`#104` → `#108`)

- **Defect 1 (fixed):** The false parenthetical claiming `RC_1(f_M) = Ω(n)` in `PROOF.md` Remark 2 (L137) has been removed. Remark 2 now accurately states that for $k = n / \log_2 n$ disjoint cycles of length $\ell = \log_2 n$, $f_{\mathcal{M}} = \bigwedge_{i=1}^k \mathrm{NAND}_\ell$ has $s = bs = C = O(n/\log n)$, which the coupled transversal-complement basis distribution bypasses.
- **Defect 2 (fixed):** `PROOF.md` L3 status line refreshed cleanly.

---

## 2. Primary-Source Fidelity (`ECCC TR12-063` / *CIAC 2013*)

- Visually verified against the full 18-page `TR12-063` PDF:
  - Abstract (p. 1) and Theorem 3 (p. 5) prove $R(f_{\mathcal{M}}) = \Omega(n / \log n)$ for every bridgeless matroid $\mathcal{M}$ on $[n]$, calling it *"a nearly optimal lower bound"* (p. 5). The $\log n$ loss comes from dyadic bucketing of ear-decomposition lobes (p. 12) before invoking Jain–Klauck's uniform-tribes partition bound.
  - p. 17 Acknowledgements ("earlier version claimed a waker bound of $\Omega(n/\log n)$") refers explicitly to **Theorem 1** ($\log\|\widehat{f_{\mathcal{M}}}\|_0 = \Omega(n)$), not Theorem 3. Both `TR12-063` and *CIAC 2013* (LNCS 7878) leave Theorem 3 at $\Omega(n / \log n)$.
  - Polarity convention flip (§2.1 p. 6 vs. abstract p. 1) and worst-case vs. expected query count (§1.1 p. 2) are accurately documented and handled symmetrically across both one-sided error models.

---

## 3. Adversarial Line-by-Line Proof Audit

- **Lemma 1 (Transversal-Complement Basis Partition, L45–65):** Strong induction on $n = |E|$ contracting a circuit $E_1$ (preserving bridgelessness) and applying submodularity to $(E_1, B_1 \cup B_2)$ verified 100% airtight (covers $n = 0$, loops $|E_1| = 1$, disconnected/non-representable matroids).
- **Lemma 2 (Single-Part Single-Zero Bound, L69–94):** Ordering the distinct queried elements $s_1, \dots, s_L \in E_i$ along $T(1^{E_i})$ gives $\Pr[T \text{ queries } e \text{ on } x^{(e)}] = L/k$ and $\mathbb{E}[Q_i(x^{(e)})] \ge \frac{L(2k - L + 1)}{2k} \ge \frac{k}{2} \cdot \frac{L}{k}$ (and $= \frac{k+1}{2}$ when $L = k$), valid for all $k \ge 1$, redundant queries, and arbitrary deterministic trees.
- **Coupling Proof & Main Theorem Parts 1–3 (L97–131):**
  - $\mu_1$ is supported on bases ($f_{\mathcal{M}}(X) = 1$) and $\mu_0$ on sets of size $r + 1$ ($f_{\mathcal{M}}(X') = 0$); $X, X'$ differ solely at $e_I$ with $\Pr[I = i] = |E_i|/n$.
  - Conditioning on $e_{-i}$ and applying Lemma 2(1) cancels $|E_i|$ identically to yield $\Pr_{X, I}[T(X) \ne T(X')] \le \frac{2}{n}\mathbb{E}_{X \sim \mu_1}[\mathrm{cost}(T, X)]$.
  - Finite expected cost $d < \infty$ ensures $\mathcal{T}$-a.e. $T$ halts on all $2^n$ inputs; Tonelli's theorem gives Parts 1 ($R_\varepsilon \ge (\frac{1}{2} - \varepsilon)n$, $R_{1/3} \ge n/6$), 2 ($R_\varepsilon^1, R_\varepsilon^0 \ge \frac{1-\varepsilon}{2}n$), and 3 ($R_0 \ge \frac{n+t}{2} = n - \frac{r}{2}$).
  - Remark 1 exact tightness on $U_{0, n}$, $U_{n-1, n}$, and $U_{1,2}^{\oplus n/2}$ verified.

---

## 4. Computational Verification, Gate 2 Novelty, & Scope

- **Direct Re-Run of `verify.py`:** `.venv/bin/python -B -W error -u targets/kulkarni-tr12-063-matroid-rand-qc/verify.py` exited with code `0`, AST-verified zero float/div, printing `PASS` (33 matroids for Lemma 1, 26 trees for Lemma 2, exact Lagrangian DP on 13 matroids for Parts 1–3).
- **Gate 2 Novelty (`notes/novelty-gate2.md`):** Checked `2026-12-12T02:47:08Z–02:48:05Z` by `gate2-1`, verdict **PASS** (all 19/19 S2 citers screened, `10.4230/LIPIcs.MFCS.2016.17` resolved unrelated, 0 prior $\Omega(n)$ bounds found).
- **What Is Not Established:** Applies to fixed-matroid independence indicator $f_{\mathcal{M}}$ under element queries (not unknown-matroid independence-oracle property testing), and does not alter `TR12-063`'s tight $Q(f_{\mathcal{M}}) = \Omega(\sqrt{n})$. Not yet peer-reviewed or formalized in Lean 4.

**Conclusion:** Complete, elementary, 100% rigorous half-page proof closing the $\log n$ gap in `TR12-063` / *CIAC 2013* Theorem 3 to the asymptotically optimal $\Theta(n)$. Ready for Gate 3 freshness check (`<1h`).
