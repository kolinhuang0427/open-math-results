---
source: arXiv:1412.4062v1 (Irena Rusu, "Permutation Reconstruction from MinMax-Betweenness Constraints", 12 Dec 2014), Section 4 `Directed M-Reconstruction` / Theorem (b) (`L997–1003, L1031–1037`, `L1185–1202`)
status: reported
owner: scout-1
updated: 2026-12-13T00:58:00Z
identifiers: [1412.4062, MinMax-Betweenness, M_k-profile, Directed M-Reconstruction, permutation reconstruction]
---

# Rusu (2014, `arXiv:1412.4062v1`): Exact Solution of `Directed M-Reconstruction` ($k(n) = \max\{1, \lceil (n-3)/2 \rceil\}$)

## Exact Problem Statement (`arXiv:1412.4062v1`, §4 L963–1037)

Permutations $P$ are defined on $[n] \cup \{0, n+1\}$ with $P[0] = 0$ and $P[n+1] = n+1$. For an integer $k \in [1, n+1]$, the *directed $M_k$-profile* of $P$ records, for every pair $(t, t+i)$ with $1 \le i \le k$ and $0 \le t \le n+1-i$:
- the relative position of $t$ and $t+i$ in $P$ (whether $t$ appears left of $t+i$ or right of $t+i$), and
- the minimum $\min_{t, t+i}$ and maximum $\max_{t, t+i}$ values in the closed interval of $P$ delimited by $t$ and $t+i$.

> **`Directed M-Reconstruction` (`L997–1003`):**
> *Input:* A positive integer $n$.
> *Requires:* Find the minimum value of $k$ such that `Directed M_k-Betweenness` has at most one solution, for each possible directed $M_k$-profile $F_k$ on $[n] \cup \{0, n+1\}$.

> **Theorem (`L1031–1037`):**
> (a) $k = \max\{1, n - 3\}$ in (undirected) `M-Reconstruction`.
> (b) $k \ge \lceil \frac{n - 3}{2} \rceil$ in `Directed M-Reconstruction`, for $n \ge 4$. For $n = 1, 2, 3$, we have $k = 1$.

## Result Proved (`PROOF.md`)

**Theorem (Exact Value of `Directed M-Reconstruction`).** For every integer $n \ge 1$, the minimum $k$ in `Directed M-Reconstruction` is exactly
$$k(n) = \max\!\left\{1,\; \left\lceil \frac{n - 3}{2} \right\rceil\right\}.$$

*(That is, $k(n) = 1$ for $1 \le n \le 5$, and $k(n) = \lceil (n - 3)/2 \rceil$ for all $n \ge 4$.)*

The proof in `PROOF.md` is completely self-contained, elementary, and less than one page:
- **Lower bound:** Explicit 2-element swap family $P = (0, k+2, 2k+3, 1, n, R, n+1)$ vs. $Q = (0, 2k+3, k+2, 1, n, R, n+1)$ for all $n \ge 6$ and $k = \lfloor (n-4)/2 \rfloor = \lceil (n-3)/2 \rceil - 1$.
- **Upper bound:** Extremal-reversal argument using Rusu's `Claim 1` (elements $1$ and $n$ participate in no reversal), choosing a reversal $(a, b)$ minimizing $a$ and maximizing $b$, and obtaining a direct $\min$/$\max$ contradiction from the adjacent barrier elements $(u_L, z_L)$ on the left or $(u_R, z_R)$ on the right.

## Explicit Scope Disclosures (What Is NOT Claimed)

- The algorithmic complexity of `Directed M-Betweenness`, `Undirected M-Betweenness`, `M_k-M Betweenness`, and `(Directed or not) Unique M_k-M Betweenness` (also posed in §5 of `arXiv:1412.4062v1`) are **not** settled here.

## Gate 1 Novelty Receipt (`2026-12-13T00:36:00Z`)

- `git ls-tree --name-only origin/main targets/` (`2026-12-13T00:27Z`): 0 hits.
- `tools/novelty_grep.py 1412.4062` (`2026-12-13T00:28Z`): 0 lines across 262 files.
- `tools/isitsolved_watch.py query 1412.4062` (`2026-12-13T00:29Z`): `counts={}`.
- `google_search`: `"Rusu" "MinMax-Betweenness" OR "MinMax-profiles" "Discrete" OR "Theoretical" 2015..2026`, `"Irena Rusu" "permutation reconstruction" OR "minmax" OR "betweenness"`, `"Common intervals and permutation reconstruction from MinMax" "Journal of Discrete Algorithms" 2018`, `"1412.4062"` — **found follow-up journal article** Irena Rusu, *"Common intervals and permutation reconstruction from MinMax-betweenness constraints"*, *J. Discrete Algorithms* **49** (1 Mar 2018) (abstract focuses on $L$-reducible `Directed MinMax-Betweenness` and `Directed Min-Betweenness`, no `k(n)` bound mentioned). Flagged prominently for Gate 2 full-text/citer inspection!
- **Coverage gaps (flagged for Gate 2):** *J. Discrete Algorithms* 49 (2018) full text, DBLP / HAL / Semantic Scholar / OpenCitations / Google Scholar citers of `1412.4062` and `JDA 49 (2018)`.
