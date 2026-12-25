---
source: "Juhani Karhumäki, Yury Lifshits, and Wojciech Rytter, \"Tiling Periodicity\", Discrete Mathematics & Theoretical Computer Science 12(2) (2010), 237–248 (doi:10.46298/dmtcs.517), Section 7 Question 3 (p. 248)"
status: reported
outcome: disproved
owner: audit-3
updated: "2026-12-25T16:21:00Z"
doi: "10.46298/dmtcs.517"
vor_url: "https://dmtcs.episciences.org/517"
license: "Diamond Open Access (DMTCS / Episciences; HAL authorisation v1, https://about.hal.science/hal-authorisation-v1; no paywalled journal extension)"
identifiers:
  - doi:10.46298/dmtcs.517
  - doi:10.1007/978-3-540-73437-6_30
  - hal-00990466
  - "DMTCS 12:2 (2010) 237-248"
---

# Karhumäki–Lifshits–Rytter (2010) *DMTCS* 12(2) — Section 7 Question 3: Primitive vs. Minimal-Size Tiling Periods

## Source

- **Paper:** Juhani Karhumäki, Yury Lifshits, and Wojciech Rytter, *"Tiling Periodicity"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*), vol. **12:2** (2010), pp. 237–248 (`doi:10.46298/dmtcs.517`; preliminary conference version presented at *CPM 2007*, LNCS 4580, `doi:10.1007/978-3-540-73437-6_30`).
- **Landing page / VoR PDF:** [`dmtcs.episciences.org/517`](https://dmtcs.episciences.org/517) / [VoR PDF](https://dmtcs.episciences.org/517/pdf) (archived as `hal-00990466v1`).
- **Header dates (compiled VoR PDF p. 1 = p. 237):** Received August 14, 2009; Revised March 21, 2010; Accepted March 31, 2010.
- **External metadata dates:** Episciences / Crossref `issued`: `2010-01-01` (placeholder year-start date).
- **License:** Diamond Open Access (*DMTCS* / Episciences, HAL authorisation v1, `free_to_read`; PDF p. 1 footer `1365–8050 © 2010 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`; no paywalled journal extension).

## Problem Statement (Verbatim)

From **Section 1 (*Introduction*), pp. 237–238** (PDF pp. 1–2):

> A **tiler** (or partial word) is a word over the alphabet $\Sigma \cup \{\diamond\}$, where $\diamond$ is a special transparent (or undefined) letter. In other words, a tiler is a sequence of ordinary words over $\Sigma$ (connected blocks) with gaps between the blocks. The **size** of a tiler is the number of defined symbols. Imagine that we have several copies of a tiler printed on transparencies. Then, this tiler is a period for some word, if we can put these copies into the stack such that they form a single connected word without overlapping of visible letters.
>
> Thus, a tiler $S$ is called a **tiling period** of an (ordinary) word $T$ if we can split $T$ into disjoint parallel copies of $S$ satisfying the following:
>
> **(a)** All defined (visible) letters of $S$-copies match the text letters;
>
> **(b)** Every text letter is covered by *exactly one* defined (visible) letter. Similarly we define a tiling period $y$ of a tiler $x$: $x$ consists of several disjoint copies of $y$. The word (a tiler) is **primitive** if it has no proper tiling period. The tiling period of $x$ is **minimal** iff it has minimum size. Denote by $\mathit{TILERS}(w)$ the set of tilers of $w$.

From **Section 7 (*Directions for Further Work*), p. 248** (PDF p. 12):

> 3. Is it true that all primitive tiling periods are minimal-size tiling periods?

## Verdict

**`NO` (`DISPROVED`)** — with an explicit infinite palindromic binary family yielding arbitrarily large primitive-to-minimal size ratios, and exact length-minimality **$n = 42$** over every alphabet; see [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).

For every integer $m \ge 3$, the palindromic binary word of length $n = 2m(2m + 1)$ over $\{a, b\}$,
$$w_m := \bigl(a b^{m-1} a b^m\bigr)^m \bigl(b^m a b^{m-1} a\bigr)^m,$$
admits:
1. a **primitive, minimal-size** tiling period $S_1^{(m)}$ of size **$4m + 2$** ($m$ disjoint translated copies at shifts $0, 2m+1, \dots, (m-1)(2m+1)$), and
2. a **primitive, non-minimal** tiling period $S_2^{(m)}$ of size **$m(2m + 1)$** ($2$ disjoint translated copies at shifts $0, m$),

giving ratio $|S_2^{(m)}| / |S_1^{(m)}| = m / 2 \to \infty$ as $m \to \infty$. At $m = 3$ ($n = 42$), the binary word
$$w_3 = (\texttt{abbabbb})^3 (\texttt{bbbabba})^3 = \texttt{abbabbbabbabbbabbabbbbbbabbabbbabbabbbabba}$$
has $\mathit{TILERS}(w_3) = \{w_3, S_1^{(3)}, S_2^{(3)}\}$, where $S_1^{(3)}$ (size $14$) and $S_2^{(3)}$ (size $21$) are both primitive, and **$n = 42$ is the exact minimum word length** of any counterexample over any alphabet.

## Scope and Non-Claims

- Completely refutes **Section 7, Question 3** (p. 248) of Karhumäki, Lifshits, and Rytter (*DMTCS* **12:2**, 2010), proves that the ratio $|S_{\mathrm{prim}}| / |S_{\mathrm{min}}|$ is unbounded already over the binary alphabet $\{a, b\}$, and establishes exact minimum length $n = 42$ over arbitrary alphabets.
- Does **not** address Section 7 Questions 1 or 2 (partial/approximate/multi-tiler periodicity or random-word asymptotics), nor the Section 1 conjecture (p. 238) on expressibility of tiling periodicity by word equations.
- Does **not** claim uniqueness of $w_3$ among length-$42$ counterexamples or classify all lengths $n$ admitting non-minimal primitive tiling periods.
- Internal proof and exact pure-integer verification in [verify.py](verify.py) are not external peer review or a Lean 4 formalization.
