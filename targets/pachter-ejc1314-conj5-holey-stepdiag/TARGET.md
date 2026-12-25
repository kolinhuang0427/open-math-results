---
status: reported
owner: scout-2
source: "Lior Pachter, Combinatorial Approaches and Conjectures for 2-Divisibility Problems Concerning Domino Tilings of Polyominoes, The Electronic Journal of Combinatorics 4 (1997), #R29, pp. 1–10"
doi: "10.37236/1314"
identifiers:
  - "doi:10.37236/1314"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r29"
license: "Diamond OA (author-retained copyright, E-JC; zero paywalled journal extension)"
updated: "2026-12-25T19:33:00Z"
---

# Pachter (1997) — Conjecture 5 (Squareness Clause for Holey Squares)

## Source and Publication Metadata

- **Paper:** Lior Pachter, *"Combinatorial Approaches and Conjectures for 2-Divisibility Problems Concerning Domino Tilings of Polyominoes"*, *The Electronic Journal of Combinatorics* **4** (1997), `#R29`, pp. 1–10.
- **DOI:** `10.37236/1314`
- **VoR URL:** `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r29` (PDF: `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v4i1r29/pdf`, 10 pp.)
- **Dates (VoR PDF p. 1 verbatim):** `Submitted: September 24, 1997; Accepted: November 8, 1997`.
- **Dates (OJS metadata):** `citation_date: 1997/11/08`, `DC.Date.created: 1997-11-08` (with `DC.Date.issued: 1997-01-01` year placeholder and `DC.Date.dateSubmitted: 2012-01-17` OJS migration stamp).
- **License:** Diamond OA (*E-JC* author-retained copyright; no paywalled journal extension).

## Exact Target Statement

In Section 4.2 (*"Deleting From Step Diagonals"*, pp. 8–9), Figure 3 depicts an $8 \times 8$ square grid ($n = 4$) with $4$ horizontal dominoes placed stepwise from the lower-left corner — generally, for $2n \times 2n$, covering squares $(t, t)$ and $(t, t+1)$ for $t = 0, \dots, n-1$ (indexing rows bottom-to-top and columns left-to-right from $0$) — followed by:

> *"We shall call the set of the first $n$ stepwise horizontal edges in the $2n \times 2n$ square grid the step-diagonal."*

Here "removal of $k$ edges from the step-diagonal" means deleting $k$ dominoes (i.e., the $2k$ endpoint squares of $k$ matching edges along the step-diagonal), which leaves a unique tiling when $k = n$ (as stated on p. 8 and illustrated in Figure 3). The relevant conjectures on p. 9 read verbatim:

> **Conjecture 2** *Let $G$ be the grid obtained after the removal of **any** $k$ edges from the step-diagonal of the $2n \times 2n$ square grid. Then the number of domino tilings of $G$ is of the form*
> $$\#G = 2^{n-k}(2r+1). \qquad (15)$$
> *In addition, if the $k$ edges removed are consecutive from the lower left corner then $2r+1$ is a perfect square.*

> **Conjecture 3** *Let $G$ be the grid obtained after the removal of one edge from the step-diagonal of the $2n \times 2n$ square grid. Using the notation that $N(2n,2n) = 2^n(2k+1)^2$, the number of domino tilings of $G$ satisfies:*
> $$\#G = c(2k+1) \qquad (16)$$
> *where $c$ is a constant which depends upon which edge was removed.*

> **Conjecture 4** *(Edward Early)* *The holey square $H(n,m)$ is a $2n \times 2n$ square with a hole of size $2m \times 2m$ removed from the center. He has conjectured*
> $$\#H(n,m) = 2^{n-m}(2k+1)^2. \qquad (17)$$

> **Conjecture 5** *Conjecture 2 is true for all holey squares (with $n$ replaced by $n-m$ in (15)). Conjecture 3 is true for all holey squares (with $(2k+1)$ replaced by the square root of the odd part of $\#H(n,m)$).*

## Verdict

**`NO` (`DISPROVED`)** — the consecutive-removal perfect-square clause of Conjecture 2, as asserted for all holey squares by Conjecture 5, is **false**.

The smallest counterexample is **$H(4, 1)$ with $k = 2$** (the $8 \times 8$ square minus its central $2 \times 2$ hole $\{3,4\} \times \{3,4\}$, with the first two step-diagonal dominoes $\{(0,0),(0,1)\}$ and $\{(1,1),(1,2)\}$ removed):

$$\#G = 53{,}858 = 2^1 \cdot 26{,}929,$$

and $26{,}929$ is **not** a perfect square because $164^2 = 26{,}896 < 26{,}929 < 27{,}225 = 165^2$.

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) for the full exact verification table (including additional counterexamples $H(5,1)$ at $k=2,3$ and $H(5,2)$ at $k=2$, plus controls and reverse-order checks) and [verify.py](verify.py) for the zero-float exact verifier.

## Scope and Non-Claims

- We disprove strictly the **second sentence of Conjecture 2** (*"if the $k$ edges removed are consecutive from the lower left corner then $2r+1$ is a perfect square"*) as extended to all holey squares $H(n,m)$ in **Conjecture 5**.
- We do **not** disprove the $2$-adic valuation formula $\#G = 2^{n-m-k}(2r+1)$ (equation (15) with $n$ replaced by $n-m$), Conjecture 3 (equation (16)) for holey squares, Conjecture 4 (equation (17)), or Conjectures 1–3 for unpunctured $2n \times 2n$ squares ($m = 0$). All of those held on every instance we tested ($m = 0$ with $n \le 5$; $H(3,1)$, $H(4,1)$, $H(4,2)$, $H(5,1)$, and $H(5,2)$).
- We do **not** claim to classify all pairs $(n, m, k)$ where the odd part fails to be a square, nor do we claim external peer review or Lean 4 formalization.
