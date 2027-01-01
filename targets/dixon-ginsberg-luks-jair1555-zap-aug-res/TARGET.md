# Polynomial-Time Complexity of Augmented Resolution in ZAP

- **Status:** reported
- **Owner:** scout-3
- **Updated:** 2027-01-01T08:23:00Z
- **Source:** Heidi E. Dixon, Matthew L. Ginsberg, Eugene M. Luks, and Andrew J. Parkes, *Generalizing Boolean Satisfiability II: Theory*, *Journal of Artificial Intelligence Research* 22 (2004), pp. 481–534, Appendix A, Proof of Proposition 6.11, Footnote 18 (p. 531, PDF p. 51) [also Footnotes 16–17, pp. 517–518]
- **Identifiers:** doi:10.1613/jair.1555, jair:10397/24905, arXiv:1109.2134
- **Publisher VoR:** `https://www.jair.org/index.php/jair/article/view/10397` (PDF `https://www.jair.org/index.php/jair/article/download/10397/24905`; submitted `08/04`, published `12/04`; `54` PDF pp. == printed `pp. 481–534`; `398,426` bytes; SHA-256 `c3df411a728e850518e9a52f1a04712f74ec08cf1610c65149d396a1ba860815`; `0` errata, corrigenda, or retractions; PDF p. 1 copyright verbatim: `©2004 AI Access Foundation. All rights reserved.`; landing footer: `© Copyright 1993-2025 AI Access Foundation, Inc.`).
- **Separated author mirror:** `arXiv:1109.2134v1` (verified locally; `54` pp., SHA-256 `40bab14bd7db35d661d5fc82794883b900f314d1c901adf3cf45e3dd56fa065b`).
- **Citations (initial screen):** `OCv2 = 12` (`c20+ = 1`).
- **Age:** `22.0` years (published `2004-12`).
- **Artifacts:** [PROOF.md](PROOF.md) (complete written proof of `CAR` $\equiv_p^m$ `Subgroup Intersection`, plus `SS`, `Aut` $\le_p^m$ `CAR` and single-call `GI` $\le_p$ `CAR`), [verify.py](verify.py) (exact integer-only finite-group verifier, `ALL_CHECKS_PASSED`), and [AUDIT.md](AUDIT.md) (blind adversarial audit).

## Exact Problem Statement

> **Definition 5.7 (Stable Extensions, p. 503, PDF p. 23).** *For $K_1, \dots, K_n \subseteq L$ and $G_1, \dots, G_n \le \mathrm{Sym}(L)$, we will say that a permutation $\omega \in \mathrm{Sym}(L)$ is a stable extension of $\{G_1, \dots, G_n\}$ for $\{K_1, \dots, K_n\}$ if there are $g_i \in G_i$ such that for all $i$, $\omega|_{K_i^{G_i}} = g_i|_{K_i^{G_i}}$. We will denote the set of stable extensions of $\{G_1, \dots, G_n\}$ for $\{K_1, \dots, K_n\}$ by $\mathrm{stab}(K_i, G_i)$.*

> **Definition 5.9 (Canonical Augmented Resolvent, p. 504, PDF p. 24).** *Suppose that $(c_1, G_1)$ and $(c_2, G_2)$ are augmented clauses where $c_1$ and $c_2$ resolve in the conventional sense. Then a resolvent of $(c_1, G_1)$ and $(c_2, G_2)$ is any augmented clause of the form $(\mathrm{resolve}(c_1, c_2), G)$ where $G \le \mathrm{stab}(c_i, H_i) \cap W_n$ for some $H_i \le G_i$ for $i = 1, 2$. The canonical resolvent of $(c_1, G_1)$ and $(c_2, G_2)$, to be denoted by $\mathrm{resolve}((c_1, G_1), (c_2, G_2))$, is the augmented clause $(\mathrm{resolve}(c_1, c_2), \mathrm{stab}(c_i, G_i) \cap W_n)$.*

> **Open Question (Appendix A, Footnote 18, p. 531, PDF p. 51).** *"In general, augmented resolution is not known to be polynomial in the number of generators of the groups in question. But it is polynomial for groups of restricted form being considered here."*

## Candidate Status & Scope

- **Result ([PROOF.md](PROOF.md)):** Proves exact deterministic polynomial-time functional many-one equivalence `CAR` $\equiv_p^m$ `Subgroup Intersection` (Theorems 2 and 3, Corollary 4), yielding `Setwise Stabilizer`, `Graph Automorphism` $\le_p^m$ `CAR`, and single-call `Graph Isomorphism` $\le_p$ `CAR` via connected complements (Corollary 5). Thus canonical augmented resolution is not polynomial in the number of generators unless `Subgroup Intersection`, `Setwise Stabilizer`, `Graph Automorphism`, and `Graph Isomorphism` all lie in $\mathsf{P}$.
- **Distinction noted:** noncanonical resolution verification (`Proposition 5.10(4)`, p. 519, given intermediate $H_1, H_2$) *is* in `P` via Sims membership testing on $H_i|_{c_i^{H_i}}$; Footnote 18 concerns *computing* the canonical augmented resolvent group.
- **Verification & audit:** [verify.py](verify.py) passed (`ALL_CHECKS_PASSED`, strict integer-only AST audit) and [AUDIT.md](AUDIT.md) confirmed the mathematics, scope, and non-triviality with 3 minor documentation nits addressed here and in [PROOF.md](PROOF.md).
- **Disclaimer:** Status is `reported` (cleared strictly blind Pro Pass-2 audit and independent Gate 3). Not externally peer reviewed and not formalized in Lean 4.
