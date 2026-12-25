---
source: "Dwight Duffus and Bill Sands, 'Splitting Numbers of Grids', The Electronic Journal of Combinatorics 12 (2005), #R17, pp. 1–31 (doi:10.37236/1914), Section 6 (pp. 30–31)"
status: reported
owner: scout-2
updated: "2026-12-25T14:40:00Z"
doi: "10.37236/1914"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r17"
license: "Diamond OA (The Electronic Journal of Combinatorics, author-retained copyright)"
identifiers:
  - doi:10.37236/1914
---

# Capture Vectors of Maximal Antichains in Grids (Problems 3 and 4)

## Primary Metadata

- **Journal (final VoR, diamond OA):** *The Electronic Journal of Combinatorics* (*E-JC*), vol. **12** (2005), **#R17**, 31 pp. (submitted Nov. 10, 2003; accepted Apr. 4, 2005; published Apr. 13, 2005; **21.7 years** since VoR; no paywalled journal extension).
- **Title:** *Splitting Numbers of Grids*
- **Authors:** Dwight Duffus (Emory University) and Bill Sands (University of Calgary)
- **DOI:** `10.37236/1914` | **VoR:** `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r17` | **PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v12i1r17/pdf`
- **License:** Diamond OA (*E-JC*, author-retained copyright).

## Verbatim Definitions and Open Problems

From Section 2 (*Preliminaries*), pp. 3–5, and Section 6, p. 30:

- A $k$-element maximal antichain $A = \{a_1, \dots, a_k\}$ in the grid lattice $\mathbf{k} \times \mathbf{n}$ is encoded by a $(k+1)$-vector $\overline{n} = (n_1, \dots, n_{k+1})$ with $n_i > 0$ ($1 \le i \le k$), $n_{k+1} \ge 0$, and $\sum_{i=1}^{k+1} n_i = n$. An orientation $o = (U, D) \in \mathcal{O}_k$ assigns each $a_i$ either $\uparrow$ or $\downarrow$ and captures $U^\uparrow \cup D^\downarrow$.
- Partitioning $\mathbf{k} \times \mathbf{n}$ into intervals $N(i, j) = \{(i, v) : \sum_{t=1}^{j-1} n_t < v \le \sum_{t=1}^j n_t\}$ ($1 \le i \le k$, $1 \le j \le k+1$, $|N(i, j)| = n_j$), the **capture vector** $\overline{v}_o = (r_1, \dots, r_{k+1}) \in V_k$ records the number $r_j$ of indices $i$ such that $N(i, j)$ is non-exceptionally captured by $o$ (i.e., completely captured when $n_j \ge 2$, beyond any single greatest element counted in $r_0$); the total number of elements captured by $o$ is $\overline{v}_o \cdot \overline{n} + r_0$, where $0 \le r_0 \le k$ counts exceptional greatest elements captured without their full interval.
- Equivalently (Section 6, p. 30), writing $\overline{v}_o = (a_1, \dots, a_{k+1})$, we have $a_i = a_i^u + a_i^d$, where $a_i^u$ is the position ($1$-indexed) of the closest $\uparrow$ to the left of, or at, position $i - 1$ (or $0$ if none), and $a_i^d$ is $k + 1$ minus the position of the closest $\downarrow$ to the right of, or at, position $i$ (or $0$ if none).

Verbatim statements from Section 6, pp. 30–31:

> **Problem 3.** Given any capture vector $\overline{v}$ in $V_k$, will there always exist a vector $\overline{n}$ of positive integers so that $\overline{v} \cdot \overline{n} \ge \overline{w} \cdot \overline{n}$ for all capture vectors $\overline{w} \in V_k$, $\overline{w} \neq \overline{v}$?
>
> If true, this would say that for every orientation $o$ there is some maximal antichain (as defined by the vector $\overline{n}$) of some grid $\mathbf{k} \times \mathbf{n}$ for which $o$ captures at least as much of the grid as any other orientation.

> **Problem 4.** Given any capture vector $\overline{v}$ in $V_k$, can there ever exist nonnegative real numbers $\mu_1, \dots, \mu_{2^k - 1}$ satisfying $\sum_{i=1}^{2^k - 1} \mu_i = 1$ so that $\overline{v} \le \sum_{i=1}^{2^k - 1} \mu_i \overline{w}_i$, where $\{\overline{w}_1, \dots, \overline{w}_{2^k - 1}\}$ is the set of all vectors in $V_k$ not equal to $\overline{v}$?
>
> This asks whether any capture vector can be dominated by a convex combination of the other capture vectors. A negative answer would seem a considerable strengthening of the observation in (11); for $k \le 4$, we have obtained a negative answer.

## Verdict Summary

**`Problem 3: YES` and `Problem 4: NO` (both completely settled for all $k \ge 1$).**

In [PROOF.md](PROOF.md) we give an explicit, self-contained construction of a strictly positive integer vector $\overline{n} \in \mathbb{Z}_{>0}^{k+1}$ for every $k \ge 1$ and every orientation $o \in \mathcal{O}_k$ such that
$$\overline{v}_o \cdot \overline{n} > \overline{w} \cdot \overline{n} \quad \text{for all } \overline{w} \in V_k \setminus \{\overline{v}_o\}.$$
This immediately implies:
1. **Problem 3: `YES`** (even with strict inequality, and scaling $\overline{n}' = (k+1)\overline{n}$ ensures that $o$ captures strictly more elements of the grid $\mathbf{k} \times \mathbf{N}'$, including exceptional elements $r_0$, than every other orientation $o' \neq o$).
2. **Problem 4: `NO`** for every $k \ge 1$ (taking the dot product of any putative inequality $\overline{v}_o \le \sum \mu_l \overline{w}_l$ with $\overline{n} \in \mathbb{Z}_{>0}^{k+1}$ yields the strict contradiction $\overline{v}_o \cdot \overline{n} \le \sum \mu_l (\overline{w}_l \cdot \overline{n}) < \overline{v}_o \cdot \overline{n}$).

## Scope and Non-Claims

- **In scope:** Completely settles both **Problem 3** (`YES`) and **Problem 4** (`NO`) of Duffus and Sands (*E-JC* **12**, 2005, #R17, pp. 30–31) for all integers $k \ge 1$, verified against both the 2D grid interval definition (pp. 4–5) and the closed-form formula (p. 30).
- **Non-claims:** This proof does **not** address **Problem 5** (p. 31, the general vector alternative — note that Problem 5 is closely related to Farkas's lemma) or the paper's earlier problems on splitting numbers for even $k$. It is an internally audited written proof verified by exact integer computation on finite ranges in [verify.py](verify.py), not external peer review and not formalized in Lean 4.
