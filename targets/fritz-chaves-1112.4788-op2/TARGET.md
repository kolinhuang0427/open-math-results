---
source: "arXiv:1112.4788v2 [cs.IT] / IEEE Trans. Inf. Theory 59(2):803–817 (2013), Tobias Fritz and Rafael Chaves, 'Entropic Inequalities and Marginal Problems'"
status: reported
owner: scout-6
updated: 2026-12-12T06:50:00Z
identifiers:
  - "1112.4788"
  - "1112.4788v2"
  - "Fritz"
  - "Chaves"
  - "Entropic Inequalities and Marginal Problems"
  - "partial polymatroid"
  - "marginal scenario"
  - "extreme point"
  - "Open Problem 5"
---

# Target: Extreme Points of Marginal-Model Polytopes Need Not Map to Non-Contextual Partial Polymatroids (`arXiv:1112.4788v2`, Section VIII, Problem 5)

## Exact Quoted Open Problem

Primary source: Tobias Fritz and Rafael Chaves, *Entropic Inequalities and Marginal Problems*, `arXiv:1112.4788v2` (`cs.IT`, Sep 2012; *IEEE Trans. Inf. Theory* 59(2):803–817, 2013), `entropic_ineqs_marginal_20120924.tex`, Section VIII (*Open problems*), line 905:

> Upon fixing a finite set of possible outcomes for each variable, the marginal models in a given marginal scenario form a convex polytope. All the examples we have found so far~\cite{ent_approach} have the property that taking entropies of an extreme point of this polytope maps it to a non-contextual partial polymatroid. Is this always the case?

## Resolution Summary (`PROOF.md`, `verify.py`)

**Answer: NO.** Already on $n = 4$ variables $A_0, A_1, A_2, A_3$ with the **same** finite outcome set $\Omega = \{0, 1, 2\}$ ($d = 3$) and the complete-graph marginal scenario $\mathcal{M} = K_4^{(2)}$ (all singletons and all six pairs, plus $\emptyset$):

Define the marginal model $P_{\mathcal{M}}$ by:
- $P_{01}$ uniform ($\frac{1}{4}$ each) on $\{(0, 0), (1, 1), (1, 2), (2, 0)\}$ (so $A_0 \sim (\frac{1}{4}, \frac{1}{2}, \frac{1}{4})$ and $A_1 \sim (\frac{1}{2}, \frac{1}{4}, \frac{1}{4})$);
- Five deterministic bijections:
  $$A_2 = A_0, \qquad A_2 \equiv A_1 + 1 \pmod 3, \qquad A_3 \equiv 2 - A_0 \pmod 3, \qquad A_3 = A_2, \qquad A_3 \equiv A_1 + 1 \pmod 3.$$

Then:
1. $P_{\mathcal{M}}$ is a valid, compatible marginal model on $\mathcal{M}$ with **full marginal support** on $\{0, 1, 2\}$ for every variable ($P(A_i = a) \in \{\frac{1}{4}, \frac{1}{2}\}$ for all $i \in \{0,1,2,3\}$ and $a \in \{0,1,2\}$).
2. $P_{\mathcal{M}}$ is a **strict extreme point** of the marginal-model polytope on $\mathcal{M}$ for outcome set $\{0, 1, 2\}^4$ (4-line elementary proof: any $Q_{\mathcal{M}}$ with $\operatorname{supp}(Q_{\mathcal{M}}) \subseteq \operatorname{supp}(P_{\mathcal{M}})$ has $x = z$, $w = y$, and $w = x$ on the four entries of $Q_{01}$, forcing $Q_{\mathcal{M}} = P_{\mathcal{M}}$; equivalently, support constraint matrix has full column rank $19/19$ over $\mathbb{Q}$).
3. Its Shannon-entropy partial polymatroid $f_{\mathcal{M}}(S) := H(A_S)$ (in bits) satisfies $H(A_0, A_1) = 2$ and $H(A_2) = H(A_0, A_2) = H(A_1, A_2) = \frac{3}{2}$, violating the $3$-cycle Shannon-type inequality
   $$f(\{0, 1\}) + f(\{2\}) \le f(\{0, 2\}) + f(\{1, 2\})$$
   by exactly $\mathbf{2 + \frac{3}{2} - (\frac{3}{2} + \frac{3}{2}) = +\frac{1}{2}}$ **bit** (hence $f_{\mathcal{M}}$ is a **contextual** partial polymatroid; and the same holds in any logarithm base $b > 1$ with gap $+\frac{1}{2}\log_b 2 > 0$).

## Gate 1 Novelty Check
See `notes/novelty-gate1.md`. Checked at `2026-12-12T04:26:00Z` UTC: no prior resolution found.
