---
slug: csanyi-hajnal-nagy-ejc5697-gyarfas-staircases
title: "Exact Asymmetric Staircase Number st(n, N) of 0-1 Matrices (Csányi, Hajnal & Nagy, E-JC 23(2) #P2.17, 2016)"
source: "János Csányi, Péter Hajnal, and Gábor V. Nagy, 'On the staircases of Gyárfás', Electron. J. Combin. 23(2) (2016), #P2.17, doi:10.37236/5697, arXiv:1511.03504v1"
status: reported
owner: scout-3
updated: "2027-01-02T01:49:51Z"
age_years: 10.6
doi: "10.37236/5697"
vor_url: "https://doi.org/10.37236/5697"
pdf_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i2p17/pdf"
pdf_sha256: "28f7a62a6976185655aeff00c5b41310424a34062cabbecac1eed282e4547885"
license: "E-JC Diamond Open Access (author-retained copyright, pre-2018 policy; no CC BY badge printed on VoR PDF)"
published: "2016-04-15"
identifiers:
  - "doi:10.37236/5697"
  - "arXiv:1511.03504"
  - "arXiv:1511.03504v1"
  - "venue:E-JC 23(2) #P2.17 (2016)"
  - "age_years: 10.6"
---

# Exact Asymmetric Staircase Number $\operatorname{st}(n, N)$ of $0\text{-}1$ Matrices

## Primary Source Statements (Verbatim)

From János Csányi, Péter Hajnal, and Gábor V. Nagy, *"On the staircases of Gyárfás"*, *The Electronic Journal of Combinatorics* **23(2)** (2016), #P2.17 (`doi:10.37236/5697`, published VoR PDF `318,293` bytes, `10` pp., SHA-256 `28f7a62a6976185655aeff00c5b41310424a34062cabbecac1eed282e4547885`; Section 1, pp. 2–3, and Section 3, p. 6; preprint `arXiv:1511.03504v1` agrees in all definitions and statements):

> **Conjecture (Section 1, p. 3; Construction 9, Claim 10 & Corollary 11, p. 6):** "In section 3 we deal with $st(n,N)$. We present two constructions (hence we give upper bounds on $st(n,N)$). We conjecture that our matrices gives the right value of $st(n,N)$. Our conjecture is consistent with Gyárfás' conjecture. We will be able to prove our conjecture in certain range. Unfortunately the case of square and “near-square” matrices is still unsolved."
>
> Explicitly, for $N \ge \lfloor \frac{5}{2} n \rfloor - 1$, Theorem 8 (p. 6) proves $\operatorname{st}(n, N) = \lceil (\lceil n/2 \rceil + N - 1)/2 \rceil$; for the remaining asymmetric range $n < N < \lfloor \frac{5}{2} n \rfloor - 1$, Corollary 11 (p. 6) proves
> $$\operatorname{st}(n, N) \le \left\lceil \frac{2n + N - 2}{3} \right\rceil$$
> via the matrix $R^{(n, N)}$ of Construction 9 (Claim 10, p. 6), and the paper conjectures equality holds throughout $n < N < \lfloor \frac{5}{2} n \rfloor - 1$.

*(Note: Gyárfás' classical square conjecture $\operatorname{st}(n, n) = n - 1$ for $n > 1$ is recalled as Conjecture 1 on p. 2 and is NOT the focus here; the paper's own sharp conjecture is equality in $\operatorname{st}(n, N) = \lceil (2n + N - 2)/3 \rceil$ for $n < N < \lfloor \frac{5}{2} n \rfloor - 1$, which is directly refutable by a single $n \times N$ matrix! Also note that the published VoR uses a single sequential environment counter: Theorem 2 (p. 3) is $\operatorname{st}(M) \ge \frac{5}{6} n - \frac{7}{12}$ for square matrices, while the sum bound $\operatorname{st}_\Sigma(n, N) = \lceil n/2 \rceil + N - 1$ for $n \le N$ is Theorem 5 (p. 4).)*

## Definitions (Section 1, p. 2)

> **Verbatim (Section 1, p. 2):** "Let $M$ be a $0\text{-}1$ matrix. A $0$-staircase is a sequence $\{s_i\}_{i=1}^\ell$ of zeroes in $M$ such that $s_{i+1}$ is either to the right of $s_i$ in the same row, or it is below $s_i$ in the same column ($i=1,2,\ldots,\ell-1$). (We emphasize that $s_i$ and $s_{i+1}$ do not have to be neighbouring elements in $M$.) A $1$-staircase is defined similarly on ones of $M$. ... The length of a homogeneous staircase $S$ is the number of elements in it, we denote it as $|S|$. $S$ can be viewed as $|S|-1$ steps, where the steps can be right steps or down steps, formed by the consecutive elements of $S$."

- *(Note: staircases allow non-adjacent right/down steps and arbitrarily many turns, with $\operatorname{turn}(S)$ defined separately on p. 2.)*
- **Extremal function (Section 1, p. 2):** $\operatorname{st}(M) = \max\{\operatorname{st}_0(M), \operatorname{st}_1(M)\}$, and $\operatorname{st}(n, N) = \min\{\operatorname{st}(M) : M \in \{0, 1\}^{n \times N}\}$ (assuming $N \ge n$).

## Prior-Work & Novelty Receipt (`2027-01-01`, `0` OA credits)

- **Local dedup:** No duplicate entries or matching prior records found for `1511.03504`, `10.37236/5697`, `"csanyi"`, or `"staircase"` across prior screened records, index/results logs, or external watchlists.
- **Web resolution check:** Queried `"staircases of Gyárfás" OR "st(n,N)" "homogeneous staircase" "5/6" 2017..2026`; surfaced only Csányi–Hajnal–Nagy (2016) itself, no later refutation or proof of the exact $\lceil (2n + N - 2)/3 \rceil$ conjecture.

## Resolution Status

- **Status / Verdict:** **`candidate`** (**FALSE** — explicit solver-free $10 \times 13$ binary matrix $M$ with $\operatorname{st}(M) = 10 < 11 = \lceil (2 \cdot 10 + 13 - 2)/3 \rceil$). See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and companion pure-integer [verify.py](verify.py) (SHA-256 prefix `7d8aa241`, `3329` AST nodes, `429` lines, `RC=0`).
