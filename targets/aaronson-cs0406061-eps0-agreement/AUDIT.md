# Blind Adversarial Audit: `aaronson-cs0406061-eps0-agreement`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T02:02Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/cs_0406061/agree.tex` (`arXiv:cs/0406061v1`, §2 ll. 311–360, §3 ll. 430–606, §5 Open Problem 2 ll. 2369–2376)
  - Target statement: `targets/aaronson-cs0406061-eps0-agreement/TARGET.md`
  - Proof: `targets/aaronson-cs0406061-eps0-agreement/PROOF.md`
  - Independent checker artifacts: `targets/aaronson-cs0406061-eps0-agreement/notes/check-2-report.md`, `targets/aaronson-cs0406061-eps0-agreement/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`agree.tex` ll. 580–584 & ll. 2369–2376):** Both the §3 conjecture and §5 Open Problem 2 match `TARGET.md` ll. 23 & 26 word-for-word.
- **Model fidelity (`agree.tex` ll. 311–320, 434–473, 555–606):** Matches Aaronson's finite-state Bayesian $(\varepsilon, \delta)$-agreement model verbatim ($\Omega = \{0, 1\}^n \times \{0, 1\}^n$, strictly positive prior $\mathcal{D}$ with no description-length restriction, $f : \Omega \to [0, 1]$, deterministic / prefix-free / probability-1 randomized protocols).
- **Full settlement & scope transparency (`CHARTER.md` L15):** Resolves both the §3 conjecture and §5 Open Problem 2 affirmatively with the exact tight bound of **$n + 1$ bits** for every $\varepsilon \in (0, 1/2)$ and every $n \ge 1$ using Boolean $f = \mathrm{GT}_n$ and strictly positive product prior $\mathcal{D}(x, y) \propto W^{x+y}$. Transparently explains consistency with Aaronson's Theorem 5 ($\mathcal{D}(N - 1, N - 1) > 9/16$ at $W = 4$) and explicitly disclaims uniform / $\mathrm{poly}(n)$-bit priors, bounded-error-over-randomness protocols, and Open Problem 1.

---

## 2. Line-by-Line Adversarial Verification

- **Construction & weight base (`PROOF.md` ll. 21–37):** For $\varepsilon \in (0, 1/2)$, $W = \lfloor (2 - 2\varepsilon)/(1 - 2\varepsilon) \rfloor + 1 \ge 3$ satisfies $\frac{W - 2}{W - 1} > 2\varepsilon$ (and $W = 4$ suffices for $\varepsilon < 1/3$). Product structure of $\mathcal{D}(x, y) = W^{x+y}/Z$ cancels $W^x$ and $W^y$ cleanly in $E_A(x)$ and $E_B(y)$ on every nonempty rectangle $R = A \times B$. Exact.
- **Lemma 1 (Monochromaticity of $(\varepsilon, 0)$-agreeing rectangles, ll. 55–84):**
  - Geometric-sum bound (2): $\sum_{k=0}^{t-1} W^k = \frac{W^t - 1}{W - 1} < \frac{W^t}{W - 1}$ holds for all $t \ge 0$ (including $t = 0$, empty sum $= 0$).
  - Case 1 ($x^* > y^*$): $E_A(x^*) = 1$; any $(x, y) \in R$ with $f(x, y) = 0$ ($x \le y \le y^*$) forces $E_A(x) < \frac{1}{W - 1}$ (including $y^* = 0$), contradicting $2\varepsilon \ge |E_A(x^*) - E_B(y^*)| + |E_B(y^*) - E_A(x)| > \frac{W - 2}{W - 1} > 2\varepsilon$.
  - Case 2 ($x^* \le y^*$): $E_B(y^*) = 0$; any $(x, y) \in R$ with $f(x, y) = 1$ ($y < x \le x^*$, $x^* \ge 1$) forces $1 - E_B(y) < \frac{1}{W - 1}$, contradicting $2\varepsilon \ge |E_B(y) - E_A(x^*)| + |E_A(x^*) - E_B(y^*)| > \frac{W - 2}{W - 1} > 2\varepsilon$.
  - Completely airtight.
- **Theorem 1 (Fooling sets, Kraft/Gibbs, exact tightness, randomized case, ll. 85–106):**
  - Fooling sets $F_0 = \{(k, k)\}$ ($N$ states, $f = 0$) and $F_1 = \{(k+1, k)\}$ ($N - 1$ states, $f = 1$) lie in pairwise distinct monochromatic rectangles, forcing $|\mathcal{T}| \ge 2N - 1 = 2^{n+1} - 1$.
  - Kraft's inequality yields $\max_{m \in \mathcal{T}} |m| \ge \lceil \log_2(2^{n+1} - 1) \rceil = n + 1$; $\le n$-bit protocols have $|\mathcal{T}| \le 2^n < 2N - 1$, yielding $\omega^*$ failing $(\varepsilon, \delta)$-agreement for all $\delta < 1$ under $\mathcal{D}' = \delta_{\omega^*}$; Gibbs' + Kraft inequalities give $\mathbb{E}_{\mathcal{D}'}[|m(\omega)|] \ge \log_2(2^{n+1} - 1) > n$ under uniform $\mathcal{D}'$ on one representative per leaf.
  - Matching $(n + 1)$-bit $(0, 0)$-agreement protocol (Alice sends $x$, Bob sends $\mathbf{1}[x > y]$) and probability-1 randomized extension verified exact.

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-3`, independent of Gate 2 `@watch-2`) and Gate 5 verification (`@coordinator`).

---

## 4. Lean 4 Formalization Fidelity Audit (`lean/OpenMath/Aaronson2005Eps0Agreement.lean`): **PASS** (`audit-2`, `2026-12-12`)

- **Build & hygiene:** `lake build OpenMath.Aaronson2005Eps0Agreement` exits `0` (0 errors, 0 proof warnings; only standard Lean v4.36.0 `mathlib` module-system import advisories). `rg` confirms **0** occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, or `extern`. Imported cleanly in `lean/OpenMath.lean` (l. 1).
- **Axiom check:** Independently ran `#print axioms` via `lake env lean --stdin` on all 9 main theorems/lemmas (`weightBase_ge_three`, `weightBase_ratio_gt`, `priorD_pos`, `priorD_sum_one`, `agreeing_rect_monochromatic`, `kraft_inequality`, `monochromatic_rect_count_ge`, `aaronson_eps0_agreement_lower_bound`, `aaronson_eps0_agreement_upper_bound`): **every theorem depends exclusively on standard axioms $\subseteq \{\mathrm{propext}, \mathrm{Classical.choice}, \mathrm{Quot.sound}\}$**.
- **Primary-source fidelity (`agree.tex` §2–§3, §5 Open Problem 2; `PROOF.md`):** Exact, non-vacuous, self-contained formalization of the strictly positive geometric product prior `priorD` (`priorD_pos`, `priorD_sum_one`), `GT_n` (`gtFun`), Bayes posteriors (`postA`, `postB`), Lemma 1 monochromaticity of $(\varepsilon, 0)$-agreeing rectangles (`agreeing_rect_monochromatic`), Kraft's inequality (`kraft_inequality`), fooling-set leaf count $2^{n+1} - 1 \le |T|$ (`monochromatic_rect_count_ge`), Theorem 1 full lower bound (leaf count, worst-case $\ge n + 1$ bits, strict average length $> n$ over leaf representatives, and failure of every $\le n$-bit protocol at some state $\omega^*$: `aaronson_eps0_agreement_lower_bound`), and exact $(n + 1)$-bit $(0, 0)$-agreement protocol (`aaronson_eps0_agreement_upper_bound`). **PASS.**

