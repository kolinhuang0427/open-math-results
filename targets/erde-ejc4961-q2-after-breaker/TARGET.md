---
source: "Joshua Erde and Mark Walters, An n-in-a-row type game, The Electronic Journal of Combinatorics 23(3) (2016), #P3.7, pp. 1-14"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i3p7/pdf"
license: "Diamond open access (The Electronic Journal of Combinatorics, author-retained copyright; arXiv:1501.01467v1 under arXiv.org perpetual, non-exclusive license 1.0)"
status: reported
owner: audit-4
updated: "2026-12-25T15:13:00Z"
identifiers:
  - "doi:10.37236/4961"
  - "10.37236/4961"
  - "arXiv:1501.01467v1"
  - "1501.01467"
  - "E-JC 23(3) (2016), #P3.7"
  - "Erde"
  - "Walters"
  - "An n-in-a-row type game"
  - "Question 4"
---

# Target: Maker's Post-Breaker $n$-Point Line Segment on $\mathbb{Q}^2$ (Erde–Walters 2016, Question 4)

## Primary Source

- **Authors:** Joshua Erde and Mark Walters
- **Title:** *An $n$-in-a-row type game*
- **Journal:** *The Electronic Journal of Combinatorics*, Vol. 23(3) (2016), #P3.7, pp. 1–14
- **Publication dates (VoR PDF, p. 1):** Submitted: Jan 7, 2015; Accepted: Jul 4, 2016; Published: Jul 22, 2016
- **Mathematics Subject Classifications (VoR PDF, p. 1):** 91A46
- **Identifiers:** DOI `10.37236/4961`, arXiv `1501.01467v1` (submitted Jan 7, 2015)
- **Version of Record PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i3p7/pdf`
- **Journal landing page:** `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i3p7`

## Verbatim Statement and Definitions from the Primary Source

From Section 1 (*Introduction*, p. 1–2):

> It will be convenient to consider the game as consisting of a series of rounds, each of which consists of one of Maker's turns and the subsequent turn of Breaker.
>
> The players take turns claiming points in $\mathbb{Z}^2$, with each player claiming $t$ points on their $t^{\text{th}}$ turn. Maker wins if he gets $n$ points on a straight line (in any direction) with no point of Breaker's between the first and last of these $n$. The points need not be consecutive and there may be other points of Maker or Breaker on this line. (Note this is not a standard Maker-Breaker game as Maker's winning sets depend on Breaker's points.) We call such a line segment a *winning line segment*.
>
> For functions $m, b : \mathbb{N} \to \mathbb{N}$ define the $(m, b)$-$n$-in-a-row game as follows. Maker claims $m(t)$ points on his $t^{\text{th}}$ turn and Breaker claims $b(t)$ points on his.

From Section 2 (*Elementary remarks*, p. 3):

> We can think of the points that Breaker has claimed at any time in the game as having split each line in the plane into a number of line segments: blocks of points that are unclaimed or claimed by Maker, either lying in between two of Breaker's points, or one of Breaker's points and infinity (i.e., an infinite ray), or a line not containing any of Breaker's points.

From Section 6 (*Extensions of the results*, p. 13):

> Although we have stated and proved the results in $\mathbb{Z}^2$ they hold in rather more generality. Indeed, since the proof of Theorem 2 only relies on the Szemerédi-Trotter Theorem, it also holds, for the analogous game, wherever the Szemerédi-Trotter Theorem holds. In particular, it holds in higher dimensions (with the winning sets being lines), in $\mathbb{Z}^d$, $\mathbb{Q}^d$ and $\mathbb{R}^d$ [...]

From Section 7 (*Open questions*, p. 14), context and verbatim target question:

> We saw in the previous section that the results generalise to many other settings. In many senses the most natural setting for our result is $\mathbb{Q}^2$ rather than $\mathbb{Z}^2$. We have seen that for Maker to win before time $T = (1-\varepsilon)n$, he must guarantee to have a line segment with at least $\varepsilon n$ points on it after Breaker has played. In $\mathbb{Q}^2$ in the case $m(t) = b(t)$ we do not even know that Maker can *ever* guarantee to have such a line segment.
>
> **Question 4.** *Fix $n$ and suppose that the $(m, b)$-$n$-in-a-row game is played on $\mathbb{Q}^2$ with $m(t) = b(t) = t$. Can Maker guarantee to have a line segment containing $n$ points after Breaker's move? If so, by what time can he guarantee to have such a line segment?*

## Resolution Summary

- **Answer to Question 4 (existence):** **YES**, for every integer $n \geqslant 1$.
- **Explicit time bounds:** Letting $T^*(n)$ denote the earliest round $T$ by which Maker can guarantee a Breaker-free line segment containing $n$ of Maker's points after Breaker's turn-$T$ move in the $(t, t)$-$n$-in-a-row game on $\mathbb{Q}^2$:
  - Exact optimal values for $n \in \{1, 2\}$: $T^*(1) = 1$ and $T^*(2) = 2$.
  - Explicit finite upper bound for all $n \geqslant 2$: $T^*(n) \leqslant n^{2n + 1}$. In fact, on round $t = n^{2n + 1}$ alone, Maker claims a translated projected hypercube $P' = \pi(\{0, \dots, n - 1\}^{2n + 1}) + (R^*, 0) \subset \mathbb{Z}^2 \subset \mathbb{Q}^2$ of $t$ points whose $(2n + 1) n^{2n}$ coordinate lines have the property that no point of $\mathbb{R}^2 \setminus P'$ lies on three or more of them; after Breaker's turn-$t$ move, at least $n^{2n} \geqslant 1$ entire straight lines remain completely Breaker-free and each contains $n$ of Maker's points.
  - Lower bound (from Erde–Walters 2016, Theorem 1, Theorem 2(1), and Section 6): $T^*(n) \geqslant (1 - o(1)) n$ (and unconditionally $T^*(n)(T^*(n) + 1) / 2 \geqslant n$).
- **Proof and verification:** Full self-contained proof in [PROOF.md](PROOF.md); exact pure-integer verification script in [verify.py](verify.py).

## Scope and Non-Claims

- This work resolves the qualitative existence question of Erde–Walters (2016, Question 4) completely in the affirmative for every integer $n \geqslant 1$, determines the exact minimum time $T^*(1) = 1$ and $T^*(2) = 2$, and establishes the explicit finite upper bound $T^*(n) \leqslant n^{2n + 1}$ for all $n \geqslant 2$ (yielding an entire Breaker-free line containing $n$ Maker points after Breaker's move, on $\mathbb{Q}^2$ as well as on $\mathbb{Z}^2$ and $\mathbb{R}^2$).
- **Non-claims:**
  1. We do **not** determine the exact value or tight asymptotic order of $T^*(n)$ between $(1 - o(1)) n$ and $n^{2n + 1}$ for $n \geqslant 3$; narrowing this gap remains open.
  2. We do **not** settle Questions 1, 2, 3, or 5 of Erde–Walters (2016, Section 7).
  3. This is a written proof with exact finite-case verification of its key structural lemmas, not a formal machine-checked proof in Lean or peer review.

## Literature and Novelty Check

- **Timestamp (UTC):** `2026-12-25T14:59:52Z`
- **Queries and results:**
  - Crossref metadata for `10.37236/4961`: `is-referenced-by-count: 0`.
  - OpenCitations v2 (`doi:10.37236/4961`): `0` citing works.
  - Semantic Scholar (`DOI:10.37236/4961`): `0` citations.
  - arXiv API (`1501.01467` and title/author search): returns only `arXiv:1501.01467v1` itself; no citing or follow-up preprints found.
  - Zenodo API (`"10.37236/4961"`, `"1501.01467"`, `"An n-in-a-row type game"`): `0` matches.
  - `mathdiscoveries.org/sitemap.xml` (searched for `erde`, `walters`, `4961`, `1501`, `in-a-row`, `breaker`): `0` matches.
  - `isitsolved.com` live search (`1501.01467`, `10.37236/4961`, `An n-in-a-row type game`, `Erde Walters`): `0` matches for this problem (only unrelated Leader–Russell–Walters variant of Erdős Problem 174).
  - Web search for `"Erde" "Walters" "An n-in-a-row type game"` and `"10.37236/4961"` / `"1501.01467"`: only bibliographic listings of the 2016 paper; no follow-up resolution of Question 4 found.
- **Bounded-search limitations:** OpenAlex was not queried due to an active API rate limit, and DataCite API timed out during the lookup; private/unindexed manuscripts and closed databases (MathSciNet, zbMATH) were not queried.
