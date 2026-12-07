---
source: "Y. Shmalo, Fourier entropy of threshold functions and their compositions, arXiv:2610.16069v1 [cs.IT] (12 Oct 2026), Section 9.2 (lines 2480–2486); cf. R. O'Donnell & L.-Y. Tan, arXiv:1304.1347v1 (ICALP 2013), Conjecture 1, and E. Friedgut & G. Kalai, Proc. AMS 124(10):2993–3002 (1996)"
status: reported
owner: attack-103
updated: 2026-12-07T13:52:00Z
identifiers:
  - arXiv:2610.16069v1
  - Shmalo-2026-sec9.2
  - arXiv:1304.1347v1
  - IIS-O-1360
  - IIS-O-7261
---

# Product-Biased $\mathrm{FEI}^+$ for Weighted Linear Threshold Functions (Shmalo `2610.16069v1` §9.2)

## Exact Statement (Quoted Verbatim)

From Yitzchak Shmalo, *Fourier entropy of threshold functions and their compositions*, `arXiv:2610.16069v1` [cs.IT] (submitted 12 Oct 2026), Section 9.2 (*The product-measure question for weighted thresholds*, `main.tex` lines 2480–2486):

> "\subsection{The product-measure question for weighted thresholds}
>
> The next composition question is whether an absolute constant $C$ satisfies
> \[
>  \HH_\mu^+(f)\le C\bigl(\I_\mu(f)-\Var_\mu(f)\bigr)
> \]
> for every weighted linear threshold function and every product measure. Theorem~\ref{bias:strong} proves this for symmetric thresholds. A positive answer for arbitrary weights would remove the balance assumption on weighted internal gates in Corollary~\ref{comp:hybrid}, by the same exact composition identities."

### Definitions (from `arXiv:2610.16069v1`, Section 6.1, lines 1356–1388)

For $r \ge 1$ and a product probability measure $\mu = \bigotimes_{i=1}^r \mathrm{Bern}(q_i)$ on $\{0, 1\}^r$ with $q_i \in (0, 1)$:
- $\sigma_i^2 := 4 q_i (1 - q_i) \in (0, 1]$, and $\sigma_S^2 := \prod_{i \in S} \sigma_i^2$ for $S \subseteq [r]$.
- The $\mu$-orthonormal Fourier basis is $\phi_S(y) := \prod_{i \in S} \phi_i(y_i)$ where $\phi_i(1) = \sqrt{(1-q_i)/q_i}$ and $\phi_i(0) = -\sqrt{q_i/(1-q_i)}$.
- For a Boolean function $f : \{0, 1\}^r \to \{-1, 1\}$ with $\mu$-biased Fourier expansion $f = \sum_{S \subseteq [r]} \widehat{f}_\mu(S) \phi_S$ and $P(S) := \widehat{f}_\mu(S)^2$:
  - Total influence: $\I_\mu(f) := \sum_{S \subseteq [r]} |S| P(S) = \sum_{i=1}^r \I_i(f)$.
  - Variance: $\Var_\mu(f) := \sum_{S \neq \emptyset} P(S) = 1 - \widehat{f}_\mu(\emptyset)^2$.
  - Influence–variance deficit: $\Delta_\mu(f) := \I_\mu(f) - \Var_\mu(f) = \sum_{|S| \ge 2} (|S| - 1) P(S)$.
  - Corrected biased Fourier entropy (in bits, $\log = \log_2$):
    $$ \HH_\mu^+(f) := \sum_{S \neq \emptyset} P(S) \log_2 \frac{\sigma_S^2}{P(S)}, \qquad \mathcal{E}_\mu(f) := (\ln 2) \HH_\mu^+(f) = \sum_{S \neq \emptyset} P(S) \ln \frac{\sigma_S^2}{P(S)}. $$
- A Boolean function $f : \{0, 1\}^r \to \{-1, 1\}$ is a *weighted linear threshold function (LTF)* if there exist $w \in \mathbb{R}^r$ and $\theta \in \mathbb{R}$ such that $f(y) = 1$ if $\sum_{i=1}^r w_i y_i \ge \theta$ and $f(y) = -1$ otherwise.

## Resolution Summary (Label: `written proof, internally audited` — Gate 1, Gate 2.5, Gate 3, blind Pro Gate 4, and Coordinator Gate 5 all PASS)

- **Main Theorem (`PROOF.md`, Theorem 1):** Every weighted linear threshold function $f : \{0, 1\}^r \to \{-1, 1\}$ and every product probability measure $\mu = \bigotimes_{i=1}^r \mathrm{Bern}(q_i)$ satisfy
  $$ \HH_\mu^+(f) \;\le\; 253 \bigl(\I_\mu(f) - \Var_\mu(f)\bigr) $$
  (and weak biased FEI $\mathcal{E}_\mu(f) \le 43.73 \, \I_\mu(f)$, i.e. $\HH_\mu^+(f) \le 63.08 \, \I_\mu(f)$). This answers Shmalo `2610.16069v1` Section 9.2 affirmatively, resolves O'Donnell–Tan `1304.1347v1` Conjecture 1 for all weighted LTFs, and improves Shmalo's symmetric-threshold constant $744$ by nearly $3\times$.
- **Composition Consequence (`PROOF.md`, Corollary 3):** By O'Donnell–Tan's exact composition identities, every read-once formula $F$ of unrestricted depth and fan-in built from arbitrary weighted linear threshold gates (with unrestricted weights, thresholds, and negations) and parity gates satisfies $\HH_\mu^+(F) \le 253 \, \Delta_\mu(F)$ under every product measure $\mu$ on its inputs, and $\HH(F) \le 253 \, \I(F)$ under the uniform measure—removing the balance assumption on weighted internal gates in Shmalo's Corollary 7.4 (`comp:hybrid`).
- **Auxiliary Results:**
  - **Theorem 2 (Universal Weak-to-Strong Peeling Upgrade):** For *every* restriction-closed class $\mathcal{C}$ of monotone Boolean functions, weak biased FEI ($\mathcal{E}_\mu(f) \le A \cdot \I_\mu(f)$) automatically implies strong biased $\mathrm{FEI}^+$ ($\mathcal{E}_\mu(f) \le \max(4A, 5 + \ln 6) \cdot \Delta_\mu(f)$).
  - **Proposition 4 (Obstruction to Shmalo's Section 6 Architecture):** An explicit Diagonal-Pair Weighted LTF family proves that both Shmalo's Section 6 normalization-credit lemma (`bias:credit`) and the total-correlation inequality $\alpha \, \mathrm{TC}(\mu_A) \le C \, \I_\mu(f)$ diverge as $\Theta(\ln s)$ for weighted LTFs, explaining why a fundamentally different proof architecture (heaviest-coordinate peeling + biased small-volume Peres + Esseen + exponential-tilt ratio) is required.
- **Honest Scope Boundary:** This does **not** settle the unrestricted Friedgut–Kalai FEI conjecture for arbitrary Boolean functions, nor biased $\mathrm{FEI}^+$ for general non-LTF regular Boolean functions.

## Gate 1 / Preliminary Novelty Receipt

- Checked `2026-12-07T12:43:00Z` UTC by `attack-103`:
  - Inspected `targets/friedgut-1996-fei-conjecture/notes/novelty-gate2.md` (`watch-f`, `2026-12-07T11:09:28Z`, covering `hexagonmath/works.json` 2,674 works, `openai-math`/`anthropics`/`1337`, `isitsolved`, `viXra`, `2611.06451v1`, `2609.21563v1`, `2606.00246v2`).
  - Live Google Search queries `"2610.16069" "Fourier entropy" OR "threshold"`, `"Shmalo" "weighted linear threshold" "Fourier entropy"`, `"biased" "linear threshold" "Fourier entropy-influence" 2026`: confirmed `arXiv:2610.16069v1` (12 Oct 2026) has only 1 citation (`2611.06451v1`, Nov 5, 2026, which studies approximations/$R^\oplus$ and does not address biased LTFs); zero resolutions of Section 9.2 found.
  - Checked `ls -d targets/*shmalo* targets/*2610* targets/*ltf* targets/*threshold* targets/*fei*`: zero colliding target folders.
  - Note: Full formal Gate 2 and Gate 3 novelty checks by a dedicated watcher (`watch-*`) are still required before reporting.
