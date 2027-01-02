---
status: reported
owner: scout-1
updated: "2027-01-02T04:40:04Z"
title: "Asymptotic Density Sum equals 1 for Leftmost-Outermost Upsilon-Normalisation in Lambda-Upsilon"
source: "Maciej Bendkowski, Towards the Average-Case Analysis of Substitution Resolution in lambda-Calculus, FSCD 2019, LIPIcs 131, pp. 7:1-7:21, Section 8, Conjecture (20), p. 7:15"
identifiers:
  doi: "10.4230/LIPIcs.FSCD.2019.7"
  arxiv: "1812.04452v1"
doi: "10.4230/LIPIcs.FSCD.2019.7"
arxiv: "1812.04452v1"
venue: "4th International Conference on Formal Structures for Computation and Deduction (FSCD 2019), LIPIcs 131, pp. 7:1-7:21"
year: 2019
license: "CC BY 3.0"
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSCD.2019.7"
vor_pdf_sha256: "dcb982704ff720f3232dd49ef489df94a1fe0e4b912aaa51d58e59775ce4df07"
problem_type: "proof"
---

# Asymptotic Density Sum $\sum_{k \ge 0} \mu_k = 1$ for Leftmost-Outermost $\upsilon$-Normalisation

## Problem Statement

From Maciej Bendkowski, *"Towards the Average-Case Analysis of Substitution Resolution in $\lambda$-Calculus"*, *4th International Conference on Formal Structures for Computation and Deduction (FSCD 2019)*, *LIPIcs* **131**, pp. `7:1–7:21` (`doi:10.4230/LIPIcs.FSCD.2019.7`, `CC BY 3.0`; VoR PDF SHA-256 `dcb982704ff720f3232dd49ef489df94a1fe0e4b912aaa51d58e59775ce4df07`), Section 8 (*Conclusions*, p. `7:15`, Conjecture (20), verbatim from the published PDF):

> "Conjecture. Let $\mu_k$ denote the asymptotic density of $\lambda\upsilon$-terms $\upsilon$-normalising in $k$ leftmost-outermost $\upsilon$-reduction steps, cf. Remark 6.7. Then, it holds
> $$\sum_{k \ge 0} \mu_k = 1. \tag{20}$$
> Consequently, the sequence $(X_n)_n$ of random variables corresponding to the number of $\upsilon$-reductions required to normalise a uniformly random $\lambda\upsilon$-term of size $n$ (i.e. the average-case cost of resolving all pending substitutions in a random $\lambda\upsilon$-term of size $n$) converges pointwise to a random variable $X$ satisfying $\mathbb{P}(X = k) := \mu_k$."

## Resolution Summary

- **Answer:** **Yes.** Under the paper's $\lambda\upsilon$-grammar (Figure 1a, p. `7:3`), $\upsilon$-rewriting rules without `(Beta)` (Figure 1b, p. `7:3`), and natural additive size notion (Figure 5, p. `7:11`), $\sum_{k \ge 0} \mu_k = 1$, and consequently $X_n$ converges to the discrete random variable $X$ with $\mathbb{P}(X = k) = \mu_k$ (both pointwise and in total variation).
- **Proof:** [PROOF.md](PROOF.md) gives a self-contained proof based on minimal erasing one-hole contexts $\mathcal{P}$ (contexts of sort `T` whose unique hole $\square$ sits as the immediate argument of the slash in a subterm $(S^r\underline{0})[\square/]$ with $r \ge 1$, with no strict ancestor of that subterm $(S^r\underline{0})[\square/]$ having the form $(S^{r'}\underline{0})[t/]$ with $r' \ge 1$ and $t$ containing $\square$):
  1. **Lemma 1 ($\star$-shielding step-invariance):** Every context $C \in \mathcal{P}$ shields its hole behind an `(RVar)`-redex across all 7 $\upsilon$-rules under leftmost-outermost reduction, so for every $\lambda\upsilon$-term $u$, $C[u]$ $\upsilon$-normalises in the exact same finite number of steps $k(C)$ as $C[\underline{0}]$ (and to the same normal form).
  2. **Lemma 2 (Exact context generating function):** The generating function $P(z) = \sum_{C \in \mathcal{P}} z^{|C|}$ has the exact closed form $P(z) = \frac{z^4}{z^4 + \sqrt{1 - 4z}}$, is analytic on $|z| < 1/4$ with non-negative coefficients, and satisfies $\sum_{C \in \mathcal{P}} 4^{-|C|} = \lim_{z \to (1/4)^-} P(z) = 1$.
  3. **Theorem 1 (Main result):** For each $B \ge 4$ and $n > 2B$, the sets $C[\mathcal{T}_{n - |C|}]$ ($C \in \mathcal{P}$, $|C| \le B$) are pairwise disjoint subsets of $\mathcal{T}_n$ contained in $\bigcup_{k \le K_B} \mathcal{L}(\mathcal{G}_k)$. Using $|T_{n - c}| / |T_n| = C_{n - c} / C_n \to 4^{-c}$, letting $n \to \infty$ and then $B \to \infty$ gives $1 \ge \sum_{k \ge 0} \mu_k \ge 1$.
- **Exact finite verification script:** [verify.py](verify.py) (SHA8 `f01a09ad`, `583` lines / `20937` bytes / `5705` AST nodes, deterministic, pure integer, imports strictly `{ast, signal, sys}`, `0` floor-division `//` ops, `signal.alarm(30)`, hardened AST self-audit). Exhaustively verifies term/substitution/context counts, the closed-form series $P(z)$ up to $z^{20}$, exact rational generating-function identities, $\star$-shielding step/NF invariance across all $98$ contexts of size $\le 8$ times $28$ terms ($2{,}744$ pairs), exact disjointness of $C[\mathcal{T}_{n-|C|}]$ for $B = 5, n = 11$ and $B = 6, n = 13$, exact enumeration of $G_0, G_1$ on $\mathcal{T}_1 \dots \mathcal{T}_6$, and $4$ non-tautological negative controls.

## Limitations & Unchecked Literature

- **Scope:** The theorem establishes $\sum_{k \ge 0} \mu_k = 1$ for the $\upsilon$-fragment (without `(Beta)`) under leftmost-outermost reduction and the natural additive size notion of Figure 5 (p. `7:11`). It does not compute a closed form for $\mu_k$ or for the tail rate of $1 - \sum_{k=0}^K \mu_k$ as $K \to \infty$, nor does it address the full $\lambda\upsilon$-calculus with `(Beta)`.
- **No machine-checked formalization or external peer review:** The written proof in [PROOF.md](PROOF.md) has been checked deterministically on small sizes by [verify.py](verify.py), but has not been formalized in a proof assistant or externally peer-reviewed.
- **Uninspected secondary sources:** Adjacent bibliographic checks could not inspect all third-party metadata endpoints; no follow-up resolving Conjecture (20) was identified in the author's papers or citing works inspected.
