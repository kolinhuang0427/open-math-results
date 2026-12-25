---
status: reported
owner: scout-2
outcome: proved
source: "R. Milson, Composition sum identities related to the distribution of coordinate values in a discrete simplex, The Electronic Journal of Combinatorics 7 (2000), #R20, pp. 1–14"
doi: "10.37236/1498"
identifiers:
  - "doi:10.37236/1498"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r20"
license: "Diamond OA (author-retained copyright, E-JC; zero paywalled journal extension)"
updated: "2026-12-25T22:52:30Z"
---

# Milson (2000) — Conjecture 6.1 (Distinct Coordinates in Discrete Order Simplices)

## Source and Publication Metadata

- **Paper:** R. Milson, *"Composition sum identities related to the distribution of coordinate values in a discrete simplex."*, *The Electronic Journal of Combinatorics* **7** (2000), `#R20`, pp. 1–14.
- **DOI:** `10.37236/1498`
- **VoR URL:** `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r20` (PDF: `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v7i1r20/pdf`, 14 pp.)
- **Dates (VoR PDF p. 1 verbatim):** `Submitted: March 27, 2000; Accepted: April 13, 2000`.
- **Dates (OJS metadata):** `citation_date: 2000/04/13`, `DC.Date.created: 2000-04-13` (with `DC.Date.issued: 2000-01-01` year placeholder and `DC.Date.dateSubmitted: 2012-01-17` OJS migration stamp).
- **License:** Diamond OA (*E-JC* author-retained copyright; pre-March 31, 2018 publication release agreement granting *E-JC* an irrevocable royalty-free publication/distribution/archiving license; zero paywalled journal extension).

## Exact Target Statement

For integers $N \ge 1$ and $n \ge N$, the paper defines the discrete order simplex (p. 2 for $N = 3$; p. 12 for $N = 5$)

$$S^N(n) := \{(x_1, x_2, \dots, x_N) \in \mathbb{N}^N : 0 \le x_1 < x_2 < \dots < x_N \le n\},$$

where $\mathbb{N} = \{0, 1, 2, \dots\}$. (Indeed, on p. 12 the number of points in $S^5(n)$ with $x_3 = j + 1$ is given as $\binom{j+1}{2}\binom{n-j-1}{2}$.)

On p. 13, Section 6 reads verbatim:

> **Conjecture 6.1.** *Let $N$ be a natural number greater than $2$ and $d$ a natural number strictly less than $N/2 - 1$. Let $n \ge N$ be another natural number. For every sufficiently small cardinality $l$, there are more $l$-element subsets of $S^N(n)$ with distinct $x_{d+1}$ coordinates, than there are $l$-element subsets with distinct $x_d$ coordinates.*

*(The nontrivial range of $l$ starts at $l = 2$, since for $l = 1$ both counts equal $|S^N(n)| = \binom{n+1}{N}$.)*

## Verdict

**`YES` (`PROVED`)** — in fact, for **all** integers $N > 2$, **all** integers $1 \le d < N/2$ (strictly stronger than $d < N/2 - 1$), and **all** integers $n \ge N$:

1. For $l = 2$ (and hence for every $n \ge N$ with explicit threshold $l_0(N, d, n) \ge 2$), the number of $2$-element subsets of $S^N(n)$ with distinct $x_{d+1}$-coordinates is strictly greater than the number with distinct $x_d$-coordinates:
   $$e_2(m_{d+1}) - e_2(m_d) = \frac{1}{2}\bigl(p_2(m_d) - p_2(m_{d+1})\bigr) \ge (N - 2d)\binom{n + N - 1}{2N - 1} > 0.$$
2. Moreover, setting $a = d - 1$, $b = N - d$, and $k = n - N + 1 \ge 1$, the strict inequality $e_l(m_{d+1}) > e_l(m_d)$ holds for **every** integer $l$ with $2 \le l \le l_0(N, d, n)$, where $l_0(N, d, n) = 2$ if $n < 2N - 1$ and
   $$l_0(N, d, n) := \max\!\left(2,\; \left\lfloor \sqrt{\frac{8(N - 2d)\,(a!\, b!)^2}{2^{2N - 2}\,(2N - 1)!}\,(n - N + 1)} \right\rfloor\right)$$
   for $n \ge 2N - 1$; in particular, $l_0(N, d, n) = \Theta_{N, d}(\sqrt{n}) \to \infty$ as $n \to \infty$ (so for every fixed $l \ge 2$, the strict inequality holds for all sufficiently large $n$).

See [PROOF.md](PROOF.md) for the complete self-contained proof (reducing $p_2(m_d) - p_2(m_{d+1})$ via Chu–Vandermonde to the coefficientwise nonnegativity of $P_a(x) P_b(x) - P_{a+1}(x) P_{b-1}(x) = 2x(P_a Q_{b-1} - Q_a P_{b-1})$, proved from $\mathrm{TP}_2(\mathbb{Z}_{\ge 0}[x])$ total positivity of a tridiagonal Pascal-square transfer matrix and Cauchy–Binet, followed by second-order Bonferroni bounds for $l \ge 3$) and [verify.py](verify.py) for the zero-float exact verification script.

## Scope and Non-Claims

- We prove Conjecture 6.1 strictly for every integer $l$ in $[2, l_0(N, d, n)]$, where $l_0(N, d, n) \ge 2$ for all $n \ge N$ and $l_0(N, d, n) = \Theta_{N, d}(\sqrt{n}) \to \infty$ as $n \to \infty$ (for fixed $N, d$). This settles both the literal reading ($\exists l_0(N,d,n) \ge 2$ such that the inequality holds for all $2 \le l \le l_0$) and the fixed-$l$ asymptotic reading (for every fixed $l \ge 2$, the inequality holds for all sufficiently large $n$).
- We do **not** prove the stronger global statement that $e_l(m_{d+1}) > e_l(m_d)$ holds for **all** $l \in \{2, \dots, n - N + 2\}$ (as Milson proved for $N = 3$ in Theorem 1.1), nor do we address the sparse-coordinate remark on p. 13 or the bijective question for Theorem 5.1 on p. 14.
- Note that the proof also works verbatim under the shifted $1$-indexed convention $1 \le x_1 < \dots < x_N \le n$ (which simply replaces $n$ by $n - 1$, yielding $k = n - N \ge 1$ for $n \ge N + 1$).
