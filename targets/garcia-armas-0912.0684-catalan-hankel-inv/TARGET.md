---
source: arXiv:0912.0684v2 (submitted 2009-12-03, revised 2012-03-23)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  - arXiv:0912.0684v2
  - arXiv:0912.0684v1
  - doi:10.48550/arXiv.0912.0684
  - OA:W1733313782
  - S2:6900f2846eae7b589d2c52c96ff1e0efe73d2be2
---

# Target: `garcia-armas-0912.0684-catalan-hankel-inv`

## Primary Statement (Verbatim)

Source: Mario Garcia-Armas, *"A Common Formula for Certain Generalized Hankel Transforms"*, `arXiv:0912.0684v2` (submitted Dec 3, 2009 [17.0 yrs]; revised Mar 23, 2012 [14.7 yrs]; arXiv comment: `"10 pages. Not for publication"`), single `.tex` source file (`0912.0684.src`):

- **Section 1, equation `(1.1)` (`\label{Matrix_H_n_k}`, L35–43):**
  > Given a sequence $(a_n)_{n=0}^{\infty}$, we consider the doubly-indexed sequence of Hankel matrices $H_n^{(k)}$, $n=1,2,\ldots$, $k=0,1,\ldots$, defined by
  > $$H_n^{(k)} = \begin{pmatrix} a_k & a_{k+1} & a_{k+2} & \cdots & a_{k+n-1} \\ a_{k+1} & a_{k+2} & a_{k+3} & \cdots & a_{k+n} \\ a_{k+2} & a_{k+3} & a_{k+4} & \cdots & a_{k+n+1} \\ \vdots & \vdots & \vdots & \ddots & \vdots \\ a_{k+n-1} & a_{k+n} & a_{k+n+1} & \cdots & a_{k+2n-2} \end{pmatrix}.$$

- **Section 3.1, Conjecture 3.9 (shared counter `\newtheorem{Theorem}{Theorem}[section]` and `\newtheorem{Conjecture}[Theorem]{Conjecture}` at L4–13; items in Section 3 are 3.1–3.6 Examples/Remark, 3.7 Corollary, 3.8 Remark, 3.9 Conjecture; L370–372):**
  > **Conjecture 3.9.** Let $(a_n)_{n=0}^{\infty}$ be the sequence of the reciprocals of Catalan numbers, or the sequence of the reciprocals of even central binomial coefficients. Then, the Hankel matrices $H_n^{(k)}$ associated to $(a_n)$ have inverses whose entries are all integers.

Immediately preceding Conjecture 3.9 (L355–366), the paper explicitly defines $a_n = (n+1)\binom{2n}{n}^{-1}$ (reciprocals of Catalan numbers) and $a_n = \binom{2n}{n}^{-1}$ (reciprocals of even central binomial coefficients) and states their generalized Hankel determinants $d_n^{(k)} = \det H_n^{(k)}$ for general $k$.

## Result Summary

**DISPROVED (`FALSE`)** unconditionally for the reciprocal Catalan sequence $a_m = 1/C_m = (m+1)\binom{2m}{m}^{-1}$:
- Smallest counterexample: $n = 2$, $k = 2$:
  $$H_2^{(2)} = \begin{pmatrix} 1/2 & 1/5 \\ 1/5 & 1/14 \end{pmatrix}, \qquad \bigl(H_2^{(2)}\bigr)^{-1} = \begin{pmatrix} -50/3 & 140/3 \\ 140/3 & -350/3 \end{pmatrix} \notin \mathbb{Z}^{2\times 2}.$$
- **Complete $n = 2$ characterization (Theorem 2 in `PROOF.md`):** For every integer $k \ge 0$,
  $$\bigl(H_2^{(k)}\bigr)^{-1} = \frac{1}{3}\begin{pmatrix} -C_k(k+3)(2k+1) & 2C_k(2k+1)(2k+3) \\ 2C_k(2k+1)(2k+3) & -2C_{k+1}(2k+1)(2k+3) \end{pmatrix}.$$
  Consequently, $(H_2^{(k)})^{-1} \notin \mathbb{Z}^{2\times 2}$ **if and only if** $k + 1 = \sum_{i \in S} 3^i$ for some nonempty finite set $S \subset \mathbb{Z}_{\ge 1}$ (e.g., $k = 2, 8, 11, 26, 29, 35, 38, \dots$, including $k = 3^r - 1$ for all $r \ge 1$), in which case **all four entries** have exact $3$-adic valuation $-1$.

**Scope note (non-claims):**
- Conjecture 3.9 asserts integrality of $(H_n^{(k)})^{-1}$ for all $n \ge 1$, $k \ge 0$, and both named sequences; our counterexample refutes the exact statement unconditionally.
- The $k = 0$ reciprocal Catalan subcase was separately proved by T. M. Richardson (`arXiv:2005.08939`, 2020), which does not treat $k \ge 1$ or cite `0912.0684`.
- We make no claim on the reciprocal Catalan subcase restricted to $k = 1$ (observed integral for $n \le 12$) nor on the reciprocal even central binomial subcase (observed integral for $n \le 9, k \le 12$ and $n \le 12, k \le 4$ and $n = 4, k \le 299$ on diagonals; $n = 2$ proved integral for all $k \ge 0$).

## Gate 1 Novelty Receipt (`2026-12-20`)

- **Local dedup:** `targets/` and `RESULTS.md` checked (`0` matches for `0912.0684` or Garcia-Armas; note `richardson-math9905079-filbert-binomial-int` concerns Filbert/binomial matrices and its Gate 3 note checked `0912.0684.src` with `0` hits).
- **arXiv refresh (`--no-cache`):** `tools/arxiv_fetch.py abs 0912.0684 --no-cache` and `eprint 0912.0684 --no-cache` confirmed `v2` (2012-03-23) is latest; Conjecture 3.9 verbatim at L370–372.
- **Citation / API checks:**
  - OpenAlex single-work `W1733313782`: `cited_by_count = 0` (`publication_year = 2009`, arXiv). (Note: `OA filter=cites:` daily IP `HTTP 429` active.)
  - Semantic Scholar `ARXIV:0912.0684`: `citationCount = 0`, `citations = []`.
  - OpenCitations v2 `doi:10.48550/arXiv.0912.0684`: `[]`.
  - GitHub (`#1194`): `repositories?q=0912.0684` `0`, `issues?q=0912.0684` `0`, `repositories?q=catalan+hankel+inverse` `0`, `issues?q=Garcia+Armas+Hankel` `4` (all orthogonal: finite-field Hankel counts & Anzis staircase Schur).
  - Figshare POST `reciprocals of Catalan Hankel`: `0`.
  - Zenodo `"0912.0684"`: `0`; `"reciprocals of Catalan"`: `0`.
  - HexagonMath single-keyword (`#1870`, reading `d["works"]`): `Garcia-Armas` `0`, `reciprocal` `20` (no Hankel/Catalan match), `Hankel` `20` (no reciprocal Catalan/central binomial match).
  - `tools/novelty_grep.py` & `tools/isitsolved_watch.py query`: `0` hits for `0912.0684` / `reciprocals of Catalan Hankel`.
  - `search_web`: checked `"0912.0684"`, `"Garcia-Armas" "Sethuraman" "Hankel"`, `"Conjecture 3.9" "0912.0684"`, and Richardson `arXiv:2005.08939` (`eprint --no-cache` inspected: `0` mentions of `0912.0684`, Garcia-Armas, or $k > 0$ shifts) — `0` prior disproofs found.
- **Residual note:** `0912.0684v2` carries the arXiv comment `"10 pages. Not for publication"`; no published journal version was found.
