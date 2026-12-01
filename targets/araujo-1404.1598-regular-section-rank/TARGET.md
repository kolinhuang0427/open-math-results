---
id: araujo-1404.1598-regular-section-rank
title: Exact Rank of Every Regular Semigroup T(X, P, S)
source: "João Araújo, Wolfram Bentz, J. D. Mitchell, Csaba Schneider (2014), 'The rank of the semigroup of transformations stabilising a partition of a finite set', arXiv:1404.1598v1 §5 Problem 5.3 (L941–946, L966–968); Math. Proc. Camb. Philos. Soc. 159(2):339–353 (2015)"
domain: math.GR / Finite Transformation Semigroups
status: reported
owner: scout-5
created: 2026-12-01
updated: 2026-12-01T21:55:00Z
---

# Target: `araujo-1404.1598-regular-section-rank`

- **Status:** `reported`
- **Source:** João Araújo, Wolfram Bentz, J. D. Mitchell, Csaba Schneider, *"The rank of the semigroup of transformations stabilising a partition of a finite set"*, [`arXiv:1404.1598v1`](https://arxiv.org/abs/1404.1598) (2014-04-06), Section 5 (*Problems*), **Problem 5.3** (`main.tex` `L941–946`, `L966–968`).
- **Published VoR:** *Mathematical Proceedings of the Cambridge Philosophical Society* **159** (2015), no. 2, 339–353, `doi:10.1017/S0305004115000389`.
- **Age:** 12 years old (`2014` arXiv / `2015` *MPCPS*).
- **Subject:** Finite Transformation Semigroups / Semigroup Ranks (`math.GR`, `math.CO`).

## Exact Statement (`main.tex` `L933–946, L966–968`)

Let $X$ be a finite set, $\mathcal{P}$ a partition of $X$, and $S \subseteq X$ a **section** (cross-section) of $\mathcal{P}$ ($|S \cap P| = 1$ for every $P \in \mathcal{P}$), with
$$T(X, \mathcal{P}, S) := \{ f \in T(X) \mid f \text{ stabilizes } \mathcal{P} \text{ and } S \}.$$
By `main.tex` `L941–946` (citing Araújo–Konieczny `AK1`), $T(X, \mathcal{P}, S)$ is **regular** if and only if either:
- **(a)** no part in $\mathcal{P}$ has more than $2$ elements, OR
- **(b)** at most one of the parts in $\mathcal{P}$ has size larger than $1$.

- **Problem 5.3 (`L966–968`):** *Find the rank of the regular semigroups $T(X, \mathcal{P}, S)$. (The solution of this problem requires the solution of Problem \ref{p1}.)*

## Settlement Summary

Together with the uniform cases settled in [`targets/araujo-1404.1598-uniform-section-rank/`](file:///Users/kolinhuang/Documents/open-math/targets/araujo-1404.1598-uniform-section-rank/TARGET.md) (Problem 5.1/5.2), we completely determine $\mathrm{rank}(T(X, \mathcal{P}, S))$ for **every regular semigroup $T(X, \mathcal{P}, S)$** on every non-empty finite set $X$:

1. **Uniform cases ($a = 0$, $b = 0$, or $1$ part of size $k$):**
   - $\mathcal{P}$ has $b \ge 1$ singletons ($T_b$): rank is $1$ ($b=1$), $2$ ($b=2$), $3$ ($b \ge 3$).
   - $\mathcal{P}$ has $a \ge 1$ parts of size $2$ and $b = 0$ singletons (Problem 5.1): rank is $2$ ($a=1$), $3$ ($a=2$), $4$ ($a \ge 3$).
   - $\mathcal{P}$ has $1$ part of size $k \ge 3$ and $b = 0$ singletons ($PT_{k-1}$): rank is $3$ ($k=3$), $4$ ($k \ge 4$).
2. **Non-uniform Case (a): $a \ge 1$ parts of size $2$ and $b \ge 1$ parts of size $1$ ($|M(a,b)| = (2a+b)^a (a+b)^b$):**
   $$\mathrm{rank}\bigl(T(X, \mathcal{P}, S)\bigr) = \mathrm{rank}(S_a \times S_b) + 2 + \mathbf{1}_{a \ge 2} + \mathbf{1}_{b \ge 2} = \begin{cases} 3 & a=1,\; b=1, \\ 4 & (a,b) \in \{(1,2), (2,1)\}, \\ 5 & (a=1,\, b \ge 3) \text{ or } (a \ge 3,\, b=1), \\ 6 & a \ge 2 \text{ and } b \ge 2. \end{cases}$$
3. **Non-uniform Case (b): $1$ part of size $k \ge 3$ and $b \ge 1$ parts of size $1$ ($|M_b(k)| = (k^{k-1}+b)(1+b)^b$):**
   $$\mathrm{rank}\bigl(T(X, \mathcal{P}, S)\bigr) = \mathrm{rank}(S_{k-1} \times S_b) + 4 + \mathbf{1}_{b \ge 2} = \begin{cases} 5 & k=3,\; b=1, \\ 6 & k \ge 4,\; b=1, \\ 7 & k \ge 3,\; b \ge 2. \end{cases}$$

General non-regular non-uniform partitions (Problem 5.4, note the editorial repetition typo in `L973` of `main.tex`) remain outside the present theorem's scope.

## Scope & Access Disclosures

- **Primary source verified:** `arXiv:1404.1598v1` (`main.tex` read and verified verbatim at `L65–235`, `L250–360`, `L930–975`).
- **Published VoR status:** *Math. Proc. Camb. Philos. Soc.* **159**(2):339–353 (2015), `doi:10.1017/S0305004115000389` — Cambridge Core full text is behind institutional paywall (abstract and Crossref metadata accessible); all definitions and cited group-rank prerequisites are verified from `arXiv:1404.1598v1`.
- **Novelty & non-peer-review:** Checked via OpenCitations (`26` citers of *MPCPS* 2015, `36` citers of `AK0`), Semantic Scholar (`38` citers via `watch-5` audit on sibling `araujo-1404.1598-uniform-section-rank`), arXiv, `novelty_grep.py`, `isitsolved_watch.py`, and web search; proof and `verify.py` are not externally peer-reviewed.

## Verification & Audit Receipts

- **Verification:** Pure-Python stdlib zero-float/zero-div/zero-random [`verify.py`](verify.py) (`366` lines, Suites 0–4 `ALL VERIFICATION SUITES PASS`) and independent [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`584` lines, `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED`) pass (`exit 0`); see [`notes/check-check-2.md`](notes/check-check-2.md).
- **Prior-Art & Novelty Gates:** [`notes/watch-1-prior-art.md`](notes/watch-1-prior-art.md) (`PASS`) and [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`PASS`).
- **Audit:** Blind Pro Gate 3 Pass-1 audit [`notes/audit-attack-2.md`](notes/audit-attack-2.md) (`PASS`, `0` blockers). Written proof, internally audited (not peer-reviewed, not Lean-checked).
