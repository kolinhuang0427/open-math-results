---
title: Complete enumeration of Fibonacci minimal words of order n via a single weighted Matrix-Tree determinant
source: Ming-wei Wang and Jeffrey Shallit, On Minimal Words With Given Subword Complexity, Electron. J. Combin. 5 (1998), #R35, Section 0 (Introduction), p. 2
source_url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r35
vor_url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r35
vor_pdf_url: https://www.combinatorics.org/ojs/index.php/eljc/article/download/v5i1r35/pdf
identifiers: [doi:10.37236/1373, zbl:0898.68058]
license: open access (Electron. J. Combin.)
submitted: 1998-05-28
accepted: 1998-07-15
status: reported
owner: scout-1
outcome: proved
updated: 2026-12-26T02:18:00Z
---

# Complete enumeration of Fibonacci minimal words of order $n$ via a single weighted Matrix-Tree determinant

## Problem Statement

Ming-wei Wang and Jeffrey Shallit (*On Minimal Words With Given Subword Complexity*, *Electron. J. Combin.* **5** (1998), `#R35`, Section 0 (*Introduction*), p. 2) ask:

> "3. For each order how many minimal words are there?
>
> We show that the function $f(n)=F_{n+2}$ is feasible, give an algorithm that finds a minimal word of order $n$ for each $n$ and show that the length of a minimal word of order $n$ is $F_n+F_{n+2}$ for $n>1$. However, the question of a complete enumeration of all minimal words of order $n$ is still open. Here the $F_i$ are the Fibonacci numbers defined by $F_1 = F_2 = 1$ and $F_n = F_{n-1} + F_{n-2}$ for $n > 2$."

## Definitions

For a finite binary word $w$ over $\{0, 1\}$, let $P_w(m)$ be the number of distinct contiguous subwords (factors) of length $m$ occurring in $w$. Let $F_1 = F_2 = 1$ and $F_n = F_{n-1} + F_{n-2}$ for $n > 2$. A word $w$ possesses property $\mathcal{P}_{f(n)}$ for $f(m) = F_{m+2}$ if $P_w(m) = F_{m+2}$ for every $1 \le m \le n$ (since $f(1) = F_3 = 2$, the alphabet is necessarily binary, up to symbol renaming; following the paper, we work over $\{0, 1\}$). A *minimal word of order $n$* is a shortest word possessing $\mathcal{P}_{f(n)}$; its length is $2$ for $n = 1$ and $F_n + F_{n+2}$ for $n \ge 2$. Let $M(n)$ denote the exact number of minimal words of order $n$ over $\{0, 1\}$.

Let $S_k$ be the set of binary words of length $k$ omitting `11` ($|S_k| = F_{k+2}$), and let $G_n$ be the word graph on $V(G_n) = S_n$ with directed edges $(aw, wb)$ for $a, b \in \{0, 1\}$ and $aw \ne wb$. For $n \ge 3$, let $s = 10^{n-1}$, $t = 10^{n-2}1$, and define the vertex multiplicity function
$$x(v) = \begin{cases} 2 & \text{if } v \text{ begins with } 0,\ \text{ends with } 0,\ \text{and contains at least two } 1\text{'s,} \\ 1 & \text{otherwise.} \end{cases}$$
Let $B_n = \{w \in S_{n-1} : w \text{ begins with } 0,\ \text{ends with } 0,\ w \ne 0^{n-1}\}$, which has cardinality $|B_n| = F_{n-1} - 1$. Form the loopless simple weighted directed graph $H_n$ on $V(H_n) = S_n \setminus \{0w : w \in B_n\}$ (cardinality $2F_n + 1$), with projection $\rho : S_n \to V(H_n)$ defined by $\rho(0w) = 1w$ for $w \in B_n$ and $\rho(v) = v$ otherwise, obtained from $G_n$ by adding the single edge $t \to s$ of weight $1$, deleting the edge $010^{n-2} \to s$, identifying each pair $\{0w, 1w\}$ ($w \in B_n$) into $1w$, and assigning edge weights:
- weight $1$ to $s \to 0^n$, $0^n \to 0^{n-1}1$, $0^{n-1}1 \to \rho(0^{n-2}10)$, $010^{n-2} \to t$, and $t \to s$;
- weight $x(wb) = 1$ to $0w \to \rho(wb)$ for $w \in S_{n-1}$ starting with `1` ($w \ne 10^{n-2}$, $wb \in S_n$);
- weight $x(aw) = 1$ to $aw \to \rho(w0)$ for $w \in S_{n-1}$ starting with `0` and ending with `1` ($w \ne 0^{n-2}1$, $aw \in S_n$);
- weights $x(0w)$ to $1w \to \rho(w0)$ and $1$ to $1w \to \rho(w1)$ for each $w \in B_n$.

(All edge weights of $H_n$ lie in $\{1, 2\}$.) Let $\widetilde{L}_n$ be the $2F_n \times 2F_n$ integer matrix obtained from the weighted out-degree Laplacian of $H_n$ by deleting the row and column of $s$.

## Result

We obtain a complete structural characterization and an exact, division-free single-determinant enumeration formula (with zero exponential summation) for $M(n)$ for every $n \ge 1$, proved self-containedly in [PROOF.md](PROOF.md) and checked by zero-float pure-integer computation in [verify.py](verify.py):

1. **Exact small values:** $M(1) = 2$ (`01`, `10`) and $M(2) = 8$ (`0010, 0011, 0100, 0110` and their binary complements).
2. **Exact structural characterization ($n \ge 3$):** Minimal words split into $4$ pairwise disjoint, equinumerous classes under binary complementation ($0 \leftrightarrow 1$) and word reversal. Every `11`-free minimal word corresponding to a complete walk from $s = 10^{n-1}$ to $t = 10^{n-2}1$ in $G_n$ has the *unique* forced vertex-visit multiplicity $x(v) \in \{1, 2\}$ defined above. Its edge multiplicities are parameterized bijectively by $k \in \{0, 1\}^{B_n}$ (an independent binary choice on each $2 \times 2$ block indexed by $w \in B_n$), yielding exact walk count $t(G_k, s) / 2^{\#\{w \in B_n : x(0w) = 2,\, k_w = 1\}}$ by BEST's theorem.
3. **Single-determinant enumeration theorem ($n \ge 3$):** By multilinearity of the exterior product, the sum over all $2^{F_{n-1}-1}$ choices of $k \in \{0, 1\}^{B_n}$ collapses *without division* to a single integer determinant:
   $$M(n) = 4 \det(\widetilde{L}_n) = 4 \, t(H_n, s),$$
   where $t(H_n, s)$ is the weighted number of spanning in-arborescences of $H_n$ rooted at $s$. Eliminating the out-degree-$1$ vertices of $H_n$ further reduces this to a single $(F_n - 2) \times (F_n - 2)$ integer determinant $\det(\widehat{K}_n)$. In particular, $M(n)$ is computable exactly in time polynomial in $|V(G_n)| = F_{n+2}$ (i.e., $O(F_n^3)$ arithmetic operations).

First exact values:

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $M(n)/4$ ($n \ge 3$) | — | — | $1$ | $1$ | $2$ | $16$ | $480$ | $496896$ | $30457672704$ | $5882877324631277568$ |
| $M(n)$ | $2$ | $8$ | $4$ | $4$ | $8$ | $64$ | $1920$ | $1987584$ | $121830690816$ | $23531509298525110272$ |

## Scope & Non-Claims

- Gives a complete characterization, exact single-determinant (weighted Matrix-Tree) formula, and polynomial-in-$F_n$ exact counting algorithm for all minimal words of order $n$ with respect to $f(m) = F_{m+2}$ over $\{0, 1\}$ for every $n \ge 1$.
- Does **not** yield a pure product/power closed-form expression comparable to de Bruijn's $2^{2^{n-1}-n}$; indeed, exact prime factorizations show large prime factors such as $647 \mid M(8)$ and $37987 \mid M(9)$ ($M(7)/4 = 2^5 \cdot 3 \cdot 5$, $M(8)/4 = 2^8 \cdot 3 \cdot 647$, $M(9)/4 = 2^{10} \cdot 3^3 \cdot 29 \cdot 37987$).
- Does **not** solve the general problem of feasible complexity functions $f$ other than $f(m) = F_{m+2}$.
- Internal verification uses pure-integer Python arithmetic (`verify.py`); it is not external peer review and not formalized in Lean 4.
