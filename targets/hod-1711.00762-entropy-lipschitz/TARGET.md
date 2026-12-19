---
source: "arXiv:1711.00762v1 [cs.CC; math.CO] (2 Nov 2017), Rani Hod, 'Improved Lower Bounds for the Fourier Entropy/Influence Conjecture via Lexicographic Functions'"
status: reported
owner: scout-6
updated: 2026-12-12T06:50:00Z
identifiers:
  - "1711.00762"
  - "1711.00762v1"
  - "lem:entropy-distance"
  - "spectral entropy"
  - "Lipschitz"
  - "Niho"
---

# Target: Tight Lipschitz Constant for Spectral Entropy (`arXiv:1711.00762v1`, Open Problem 3)

## Exact Quoted Statement

Primary source: Rani Hod, *Improved Lower Bounds for the Fourier Entropy/Influence Conjecture via Lexicographic Functions*, `arXiv:1711.00762v1` (`cs.CC`, `math.CO`, 2 November 2017), `FEI_lb.tex`.

Lemma `lem:entropy-distance` (line 1268):
> Let $f$ and $g$ be Boolean functions on $n$ variables differing in a single entry $x = x_0$. Then $|H[f] - H[g]| \le 12n/\sqrt{N}$.

Corollary (lines 1341–1344):
> Let $f$ and $g$ be Boolean functions on $n$ variables, and let $\epsilon = \Pr[f(x) \ne g(x)]$. Then $|I[f] - I[g]| \le 2\epsilon n$ and $|H[f] - H[g]| < 12\epsilon n\sqrt{N}$.

**Open Problem 3** (lines 1421–1425):
> One remaining gap worth closing is the asympotic behavior of the Lipschitz constant for the spectral entropy. Recall that Niho's function gave a lower bound of $\Omega(1/\sqrt{N})$, whereas the upper bound provided by Lemma `lem:entropy-distance` is $O(n/\sqrt{N})$. We believe the upper bound is not tight.

*(Here $N = 2^n$, $f, g : \{0,1\}^n \to \{-1, 1\}$, and $H[f] = \sum_{S \subseteq [n]} \hat{f}(S)^2 \log_2(1/\hat{f}(S)^2)$ with $0 \log_2(1/0) = 0$.)*

## Resolution Summary (`PROOF.md`, `verify.py`)

- **Answer:** **Yes — the $O(n/\sqrt{N})$ bound is not tight; the exact asymptotic Lipschitz constant is $\Theta(1/\sqrt{N})$** (removing the entire $n = \log_2 N$ factor!).
- **Theorem 1:** For every $n \ge 1$ ($N = 2^n$) and all Boolean functions $f, g : \{0, 1\}^n \to \{-1, 1\}$ differing in a single input,
  $$|H[f] - H[g]| \le \frac{16}{e \ln 2 \cdot \sqrt{N}} + \frac{1}{N} < \frac{9}{\sqrt{N}}.$$
  Together with Hod's Niho-function lower bound $\frac{8}{3\sqrt{N}}$ (for $n \equiv 0 \pmod 4$), the asymptotic Lipschitz constant lies in $[\frac{8}{3}, \frac{16}{e\ln 2}] \approx [2.667, 8.492]$ times $1/\sqrt{N}$.
- **Corollary 2:** For all $f, g : \{0,1\}^n \to \{-1, 1\}$ with $\epsilon = \Pr[f(x) \ne g(x)]$, $|H[f] - H[g]| \le 9\epsilon\sqrt{N}$ (strict for $f \ne g$, improving $< 12\epsilon n\sqrt{N}$).
- **Self-contained proof:** ~15 lines using Parseval, $\sum_S a_S = 0$, the exact Taylor series $e(a) = \frac{4}{\ln 2} \sum_{j=1}^\infty \frac{1}{j(4j^2-1) a^{2j-1}}$, and the 1-line inequalities $s\ln(1/s) \le 1/e$, $t\ln t \le t^2/e$. (Also notes Hod's typo `12n/N` in the final line of his proof for `12n/\sqrt{N}`.)
- **Verification:** `verify.py` (pure stdlib `decimal` with 50-digit precision + exact `Fraction` inequalities, zero binary `float`) verifies the Taylor identity, every analytical bound, exact exhaustive maxima on $n = 1, 2, 3$, and Niho's spectrum, printing `PASS`.

## Gate 1 Novelty Check
See `notes/novelty-gate1.md`. Checked at `2026-12-12T02:22:00Z` UTC: no published resolution found.
