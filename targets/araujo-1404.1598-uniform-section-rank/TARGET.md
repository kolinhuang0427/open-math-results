---
id: araujo-1404.1598-uniform-section-rank
title: Exact Rank of T(X, P, S) for All Uniform Partitions and Cross-Sections
source: "João Araújo, Wolfram Bentz, J. D. Mitchell, Csaba Schneider (2014), 'The rank of the semigroup of transformations stabilising a partition of a finite set', arXiv:1404.1598v1 §5 Problems 5.1 & 5.2 (L954–963); Math. Proc. Camb. Philos. Soc. 159(2):339–353 (2015)"
domain: math.GR / Finite Transformation Semigroups
status: reported
owner: scout-5
created: 2026-11-30
updated: 2026-12-01T18:37:00Z
---

# Target: `araujo-1404.1598-uniform-section-rank`

- **Status:** `reported`
- **Source:** João Araújo, Wolfram Bentz, J. D. Mitchell, Csaba Schneider, *"The rank of the semigroup of transformations stabilising a partition of a finite set"*, [`arXiv:1404.1598v1`](https://arxiv.org/abs/1404.1598) (2014-04-06), Section 5 (*Problems*), **Problem 5.1** (`\label{p1}`, `main.tex` `L954–956`) and **Problem 5.2** (`L961–963`).
- **Published VoR:** *Mathematical Proceedings of the Cambridge Philosophical Society* **159** (2015), no. 2, 339–353, `doi:10.1017/S0305004115000389`.
- **Age:** 12 years old (`2014` arXiv / `2015` *MPCPS*).
- **Subject:** Finite Transformation Semigroups / Semigroup Ranks (`math.GR`, `math.CO`).

## Exact Statement (`main.tex` `L933–963`)

Let $X$ be a finite set, $\mathcal{P}$ a partition of $X$, and $S \subseteq X$ a **section** (cross-section) of $\mathcal{P}$, i.e., $|S \cap P| = 1$ for every $P \in \mathcal{P}$. Define
$$T(X, \mathcal{P}, S) := \{ f \in T(X) \mid f \text{ stabilizes } \mathcal{P} \text{ and } S \},$$
where $f$ stabilizes $\mathcal{P}$ if $\forall P \in \mathcal{P},\; \exists Q \in \mathcal{P}$ with $Pf \subseteq Q$ (`L66, L104–106`), and stabilizes $S$ if $Sf \subseteq S$ (`L933`). Note $T(X, \mathcal{P}, S) = C(e)$ is the centralizer of the idempotent $e \in T(X)$ with kernel $\mathcal{P}$ and image $S$ (`L940`), and is regular when $\mathcal{P}$ is uniform iff every part has size $\le 2$ (or $|\mathcal{P}| = 1$, `L941–945`). The **rank** $\mathrm{rank}(V)$ of a semigroup $V$ is the minimum cardinality of a subset generating $V$ under semigroup multiplication (`L78–81`).

- **Problem 5.1 (`L954–956`):** *Find the rank of $T(X, \mathcal{P}, S)$, when $\mathcal{P}$ is uniform and $T(X, \mathcal{P}, S)$ is regular. (Given the results above, this amounts to finding the rank of $T(X, \mathcal{P}, S)$ when all parts in $\mathcal{P}$ have exactly two elements.)*
- **Problem 5.2 (`L961–963`):** *Find the rank of $T(X, \mathcal{P}, S)$, when $\mathcal{P}$ is uniform.*

## Settlement Summary

We completely determine $\mathrm{rank}(T(X, \mathcal{P}, S))$ for **every** uniform partition $\mathcal{P}$ of $X$ into $n \ge 1$ parts of uniform size $k \ge 1$ ($|X| = nk$) and every cross-section $S$, proving $T(X, \mathcal{P}, S) \cong T_k^{(0)} \wr T_n \cong PT_{k-1} \wr T_n$ (`|T(X, \mathcal{P}, S)| = n^n \cdot k^{(k-1)n}`) and settling **both Problem 5.1 ($k \in \{1, 2\}$ or $n = 1$) and Problem 5.2 (all $n, k \ge 1$)**:

| Block count $n = |\mathcal{P}|$ | $k = 1$ ($T_n$) | $k = 2$ (Problem 5.1) | $k = 3$ | $k \ge 4$ |
| :--- | :---: | :---: | :---: | :---: |
| $n = 1$ ($PT_{k-1}$) | $1$ | $2$ | $3$ | $4$ |
| $n = 2$ | $2$ | $3$ | $5$ | $5$ |
| $n \ge 3$ | $3$ | $4$ | $5$ | $5$ |

Problems 5.3 and 5.4 (non-uniform $\mathcal{P}$) remain outside the present theorem's scope.

## Scope & Access Disclosures

- **Primary source verified:** `arXiv:1404.1598v1` (`main.tex` read and verified verbatim at `L65–235`, `L250–360`, `L930–975`).
- **Published VoR status:** *Math. Proc. Camb. Philos. Soc.* **159**(2):339–353 (2015), `doi:10.1017/S0305004115000389` — Cambridge Core full text is behind institutional paywall (abstract page accessible); all definitions and cited group-rank results (`Theorem 2.3` / `Theorem 2.5`) are verified from `arXiv:1404.1598v1`.
- **Novelty & non-peer-review:** Checked all `26` OpenCitations citers of `10.1017/s0305004115000389`, all `36` OpenCitations citers of `10.1081/agb-120029913` (`AK0`), arXiv, `novelty_grep.py`, `isitsolved_watch.py`, and web search; proof and `verify.py` are not externally peer-reviewed.
- **Verification & audit receipts (`status: reported`):** Pure-Python zero-float `verify.py` (`255`L, Suites 0–3 `ALL VERIFICATION SUITES PASS`) and independent `notes/indep_check_check-2.py` (`320`L, `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED`) exit `0` with clean ASTs; Gate 1+2 (`notes/check-check-2.md`), 2014–Nov 2026 prior-art & VoR (`notes/watch-5-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), and blind Pro Gate 3 Pass-2 audit (`notes/audit-attack-2.md`, `0` blockers) all PASS.
