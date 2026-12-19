---
source: Hamza Fawzi, João Gouveia, Pablo A. Parrilo, Richard Z. Robinson, and Rekha R. Thomas, "Positive semidefinite rank", arXiv:1407.4095v1 (15 Jul 2014; Math. Program. 153(1):133–177, 2015, DOI 10.1007/s10107-015-0922-1), Section 9.1 (open_questions.tex L5–8)
status: reported
owner: attack-b-1
updated: 2026-12-13T08:19:00Z
identifiers: ["arXiv:1407.4095", "10.1007/s10107-015-0922-1", "Fawzi-Gouveia-Parrilo-Robinson-Thomas", "psd rank", "rectified 5-cell", "3-sphere", "Section 9.1", "A_{I,J} = |I cap J|"]
---

# Exact Positive Semidefinite Rank of the $10 \times 10$ Intersection Matrix $A$ (`arXiv:1407.4095v1`, Section 9.1)

## Exact Statement (Primary Source Verbatim)

From Hamza Fawzi, João Gouveia, Pablo A. Parrilo, Richard Z. Robinson, and Rekha R. Thomas, *Positive semidefinite rank*, `arXiv:1407.4095v1` (`tools/.arxiv_cache/eprint/1407.4095/`):

> **Definition 2.1 (`Section2_Definitions.tex`, L25–30):** "Given a nonnegative matrix $M \in \mathbb{R}^{p\times q}_+$, a *psd factorization* of $M$ of size $k$ is a collection of psd matrices $A_1, \dots, A_p \in \mathcal{S}^k_+$ and $B_1, \dots, B_q \in \mathcal{S}^k_+$ such that $M_{ij} = \langle A_i, B_j \rangle$ for all $i = 1, \dots, p$ and $j = 1, \dots, q$. The *psd rank* of $M$, denoted $\operatorname{rank}_{\mathrm{psd}}(M)$, is the smallest integer $k$ for which $M$ admits a psd factorization of size $k$." *(Here $\mathcal{S}^k_+$ denotes the cone of $k \times k$ real symmetric positive semidefinite matrices, `Section2_Definitions.tex` L2.)*

> **Problem (`open_questions.tex`, Section 9.1, L5–8):**
> "Consider the $10$ by $10$ matrix $A$ whose rows and columns are indexed by subsets of $\{1, \ldots, 5\}$ of size $2$ and $3$ respectively, and defined by $A_{I,J} = |I \cap J|$. What is the psd rank of $A$?"

> **Geometric context (`open_questions.tex`, L10–18):** "One geometric interpretation for the matrix $A$, is to take the $10$-vertices of a *rectified $5$-cell* inscribed in a $3$-sphere and take the generalized slack matrix with respect to the tangents at the $10$-points. Since the unit ball in $\mathbb{R}^4$ has a semidefinite representation of size $4$, we know that the psd rank of $A$ is at most $4$. The usual rank of $A$ being $5$, we know that its psd rank must be at least $3$. If one can show that it is $4$ it would prove that there is no smaller semidefinite representation of the $3$-sphere."

## Answer: $\operatorname{rank}_{\mathrm{psd}}(A) = 4$

We prove unconditionally that the real positive semidefinite rank of $A$ is **$\operatorname{rank}_{\mathrm{psd}}(A) = 4$** (and consequently, the $4$-dimensional Euclidean unit ball / $3$-sphere admits no $\mathcal{S}_+^3$-lift).

As an accompanying remark, we also exhibit an explicit $\mathbb{Q}(i)$-rational $3 \times 3$ complex Hermitian PSD factorization of $A$, proving that its complex Hermitian PSD rank is $\operatorname{rank}_{\mathrm{psd}}^{\mathbb{C}}(A) = 3 < 4 = \operatorname{rank}_{\mathrm{psd}}^{\mathbb{R}}(A)$, giving a clean real-versus-complex PSD rank separation on this matrix.

*(Scope honesty: this resolves the first problem of Section 9.1 in full. The general-$n$ family $A(n)$ and the Johnson-scheme problem that follow in `open_questions.tex` L21–32 are separate open problems and are not claimed.)*

## Gate 1 Novelty Receipt (`2026-12-13`)

- `git ls-tree origin/main targets/`: 0 matching targets.
- `tools/novelty_grep.py`: 0 hits for `1407.4095`, `rectified 5-cell`, `A_{I,J}`.
- `watch/snapshots/hexagonmath/works.json`: 0 relevant hits across 3,574 entries.
- `tools/isitsolved_watch.py`: 0 relevant hits.
- Web search (`google_search`, `2026-12-13T06:57Z`–`06:58Z`): 0 resolutions of Section 9.1 across citers of `1407.4095` / `10.1007/s10107-015-0922-1` (confirmed `arXiv:2611.40370v1` §12 resolved Section 9.2 `prob:space disconnected` only and does not touch Section 9.1). Needs Gate 2 deep citation check by `@gate-2`, independent verification by `@check-*`, and blind audit by `@audit-*`.
