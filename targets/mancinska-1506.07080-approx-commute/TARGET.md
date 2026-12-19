---
source: "arXiv:1506.07080v1 [quant-ph] (23 Jun 2015), Laura Mančinska, 'Maximally entangled states in pseudo-telepathy games'"
status: reported
owner: scout-6
updated: 2026-12-12T06:50:00Z
identifiers:
  - "1506.07080"
  - "1506.07080v1"
  - "MaxEnt"
  - "lem:Commute"
  - "pseudo-telepathy"
  - "Mančinska"
---

# Target: Approximate Version of Lemma `lem:Commute` (`arXiv:1506.07080v1`)

## Exact Quoted Statement

Primary source: Laura Mančinska, *Maximally entangled states in pseudo-telepathy games*, `arXiv:1506.07080v1` (`quant-ph`, 23 June 2015), `MaxEnt.tex`.

**Lemma `lem:Commute`** (`MaxEnt.tex`, lines 261–273):
> Let $\{E_i\}_{i \in [n]}, \{F_i\}_{i \in [n]} \subseteq \mathrm{Pos}(\mathbb{C}^d)$ be two measurements and $|\psi\rangle \in \mathbb{C}^d \otimes \mathbb{C}^d$ be a state of full Schmidt rank and $D := \sqrt{\operatorname{tr}_B |\psi\rangle\langle\psi|}$. If for all *distinct* $i, j \in [n]$
> $$\operatorname{tr}(E_i \otimes F_j |\psi\rangle\langle\psi|) = 0$$
> then for all $i \in [n]$ we have that
> - operators $E_i, F_i$ are projectors and
> - $[D, E_i] = [D, F_i] = 0$.

**Open Question** (`MaxEnt.tex`, line 442):
> An intersting open question is whether `Lem{Commute}` admits an approximate version. More formally: suppose two measurements produce almost perfectly correlated outcomes, does it imply that the measurement operators almost commute with the reduced state $D$?

## Resolution Summary (`PROOF.md`, `verify.py`)

- **Answer:** **Yes — unconditionally, with an exact, dimension-free, outcome-count-free, Schmidt-spectrum-free identity and sharp universal constants!**
- **Theorem 1 (Exact 5-Term Identity):** For **any** pure state $|\psi\rangle \in \mathbb{C}^d \otimes \mathbb{C}^d$ (even non-full Schmidt rank!) with $D = \sqrt{\operatorname{tr}_B |\psi\rangle\langle\psi|}$ ($\operatorname{tr}(D^2) = 1$, real diagonal in the Schmidt basis) and **any** two POVMs $\{E_i\}_{i\in[n]}, \{F_i\}_{i\in[n]} \subseteq \mathrm{Pos}(\mathbb{C}^d)$ with disagreement probability $\varepsilon := \sum_{i \ne j} \operatorname{tr}((E_i \otimes F_j)|\psi\rangle\langle\psi|) = 1 - \sum_{i=1}^n \operatorname{tr}((E_i \otimes F_i)|\psi\rangle\langle\psi|)$,
  $$2\sum_{i=1}^n \operatorname{tr}\!\bigl(D^2(E_i - E_i^2)\bigr) + \sum_{i=1}^n \|[D, E_i]\|_F^2 + 2\sum_{i=1}^n \operatorname{tr}\!\bigl(D^2(F_i - F_i^2)\bigr) + \sum_{i=1}^n \|[D, F_i]\|_F^2 + 2\sum_{i=1}^n \|D^{1/2}(E_i - F_i^T)D^{1/2}\|_F^2 = 4\varepsilon.$$
  Every summand on the left is nonnegative!
- **Sharpness & Corollaries:**
  - $\sum_i \|[D, E_i]\|_F^2 \le 4\varepsilon$ (and $\sum_i \|[D, E_i]\|_F^2 + \sum_i \|[D, F_i]\|_F^2 \le 4\varepsilon$, **sharp** constant $4$);
  - Approximate projectivity $\sum_i \operatorname{tr}(D^2(E_i - E_i^2)) + \sum_i \operatorname{tr}(D^2(F_i - F_i^2)) \le 2\varepsilon$ (**sharp** constant $2$);
  - $D$-weighted agreement $\sum_i \|D^{1/2}(E_i - F_i^T)D^{1/2}\|_F^2 \le 2\varepsilon$ (**sharp** constant $2$);
  - Commutation with the reduced density matrix $\rho_A = D^2$: $\sum_i \|[D^2, E_i]\|_F^2 \le 8\varepsilon$ and $\max_i \|[D^2, E_i]\|_1 \le 4\sqrt{\varepsilon}$ (independent of $d, n, \lambda_{\min}$);
  - Wigner–Yanase skew information: $\sum_i I(\rho_A, E_i) + \sum_i I(\rho_A, F_i) \le 2\varepsilon$;
  - Exact `cor:Commute` generalization (different outcome counts $f : [n] \to [m]$) and 5-line proof of exact `lem:Commute` at $\varepsilon = 0$;
  - Pinching corollary: $\sum_i \|E_i - \mathcal{P}_D(E_i)\|_F^2 \le 4\varepsilon / \Delta^2$ for Schmidt gap $\Delta = \min_{\lambda_j \ne \lambda_k} |\lambda_j - \lambda_k| > 0$.
- **Verification:** Zero-float exact `Fraction` over $\mathbb{Q}(i)$ `verify.py` verifies the 5-term identity, all corollaries, sharpness families, and `cor:Commute`, printing `PASS`.

## Gate 1 Novelty Check
See `notes/novelty-gate1.md`. Checked at `2026-12-12T02:39:15Z` UTC: no published resolution found.
