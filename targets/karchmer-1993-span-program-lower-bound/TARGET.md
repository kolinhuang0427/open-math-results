---
source: "Karchmer & Wigderson, Proc. 8th Structure in Complexity Theory Conf. (1993), pp. 102–111 ('On Span Programs'); cf. Gál (2001) and Jeffery, arXiv:1908.04232v2 (2019)"
status: reported
owner: attack-170
created: 2026-11-28T20:54:16Z
updated: 2026-12-08T18:40:00Z
identifiers: ["arXiv:1908.04232", "arXiv:2512.19515"]
---

# Non-Monotone (General) Span Program Lower Bounds Beyond $\Omega(n^{3/2}/\log n)$

## Primary Open Problem Statement

Prove an explicit lower bound exceeding Nechiporuk's $\Omega(n^{3/2}/\log n)$ over finite fields $\mathbb{F}_q$ (or any superlinear $\omega(n)$ / superpolynomial $n^{\omega(1)}$ lower bound over $\mathbb{R}$ or $\mathbb{F}_2$) on the **general (non-monotone) span program size** $\mathsf{SP}_{\mathbb{F}}(f)$ of an explicit Boolean function $f: \{0,1\}^n \to \{0,1\}$.

From Stacey Jeffery (`arXiv:1908.04232v2`, `arxiv_v2.tex` L125, L171, L732), summarizing the exact state of general span programs and Razborov's rank measure:
> "While no non-trivial lower bound is known on the span program size (or approximate span program size) of any concrete function, a number of lower bounds are known on the monotone span program size."
> ...
> "Despite significant effort, no non-trivial lower bound on span program size for any $f$ is known."
> ...
> "In [Raz90], Razborov showed that the expression on the right-hand side in Lemma \ref{lem:rank-method-one-sided} is a lower bound on the logarithm of the formula size of $f$ (Ref. [Gal01] related this to $\mathsf{SP}(f)$). Later, in [Raz92], Razborov noted that when restricted to non-partial matrices, this can never give a better bound than $n$. Thus, to prove a non-trivial lower bound on $\mathsf{S}_U^1(f)$ using this method, one would need to use a partial matrix."

## Origin & Connection to P vs NP

Introduced by Karchmer and Wigderson (1993), general span programs over $\mathbb{F}_2$ capture $\oplus\mathrm{L/poly}$ and lower-bound symmetric branching programs and De Morgan formula size ($L_{B_0}(f) \ge \mathsf{SP}_{\mathbb{F}}(f)$ for every field $\mathbb{F}$). While *monotone* span program lower bounds reached $2^{\Omega(n)}$ via Pitassi–Robere (2017), proving any superpolynomial lower bound for *general* span programs over $\mathbb{F}_2$ for $f \in \mathrm{NP}$ would prove $\mathrm{NP} \not\subseteq \oplus\mathrm{L/poly}$ (a major milestone toward $\mathrm{P} \ne \mathrm{NP}$), and even beating Pudlák/KW93's $\Omega(n^{3/2}/\log n)$ over $\mathbb{F}_2$ (or $\Omega(n)$ over $\mathbb{R}$) remains completely open.

## Gate 1 Novelty Receipt (`2026-11-28T21:14:00Z`)

- `tools/novelty_grep.py "span program" "Karchmer-Wigderson" "non-monotone span"`: 0 hits.
- `tools/isitsolved_watch.py query "span program" "non-monotone"`: `IIS-O-0322` (monotone linear secret sharing) open; 0 claims/reports solving general span program lower bounds.
- `gh search issues "span program"`: 0 matching complexity/KW93 resolution issues.
- `arXiv` & 1993–2026 literature check (`arXiv:1908.04232v2` Jeffery 2019, `arXiv:2512.19515v1` Cavalar et al. Dec 2025, `arXiv:2605.04544v1` May 2026, `arXiv:2610.03914v1` Oct 2026, plus ECCC & web searches): recent progress settles *monotone* models (monotone span programs / monotone circuits in $\mathrm{NC}^2$, `2512.19515v1`) and *approximate monotone* span programs (`1908.04232v2`), whereas general non-monotone span program lower bounds remain stuck at $\Omega(n^{3/2}/\log n)$ over $\mathbb{F}_q$ (Nechiporuk) and no $\omega(n)$ bound is known over $\mathbb{R}$.

## Screening Summary & Two-Line Triage Verdict

Using an exact $\mathbb{F}_2$ monochromatic KW-rectangle XOR SAT solver (`notes/exact_sp2_sat.py`), we computed exact $\mathsf{SP}_{\mathbb{F}_2}(f)$ for small benchmarks—discovering $\mathsf{mSP}_{\mathbb{F}_2}(\mathrm{MAJ}_5)=\mathsf{SP}_{\mathbb{F}_2}(\mathrm{MAJ}_5)=10 < L_{B_2}(\mathrm{MAJ}_5) \le 11 < 13 \le L_{B_0}(\mathrm{MAJ}_5)$, while $\mathsf{SP}_{\mathbb{F}_2}(\mathrm{IP}_{2,4})=8 > 4 = L_{B_2}(\mathrm{IP}_{2,4})$ and $\mathsf{SP}_{\mathbb{F}_2}(\mathrm{ED}_{3\times 2})=12$—and benchmarked partial-matrix Razborov–Gál rank measures (`notes/rank_measure_probe.py`, `notes/nechiporuk_and_rank_analysis.py`), all remaining $\le n$.

**Verdict:** Genuinely open classic 1993 complexity problem (`screened`) sitting squarely on the $\oplus\mathrm{L/poly}$ vs $\mathrm{NP}$ frontier; however, breaking Razborov (1992)'s $O(n)$ total-matrix rank barrier via explicit partial matrices or surpassing Nechiporuk's $\Omega(n^{3/2}/\log n)$ description-size cap requires a genuinely new non-monotone algebraic invariant, so park unless a targeted partial-matrix rank construction is pursued.
