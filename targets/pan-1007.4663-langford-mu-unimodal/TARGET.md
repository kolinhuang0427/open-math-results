---
source: arXiv:1007.4663v1 (cs.DM; math.CO, 2010-07-27)
status: reported
reported_utc: 2026-12-29T15:13:00Z
owner: scout-5
updated: 2026-12-29T15:13:00Z
identifiers:
  - arXiv:1007.4663v1
---

# Target: Zan Pan (2010) Langford $\mu$-Sequence Unimodality Conjecture (`conj:mu`)

**Author:** Zan Pan (USTC)  
**Title:** *The Multiple Permutation Problem and Some Conjectures*  
**Venue:** `arXiv:1007.4663v1` (`cs.DM; math.CO`, submitted `2010-07-27`, unpublished preprint).  
**Age:** **16.4 yrs** from v1 `2010-07-27`.

## Verbatim Statement (`multiple_permutation.tex`, Section 4 *Other Topics*, L288–299, `\label{conj:mu}`)

```latex
\begin{conjecture}
 \label{conj:mu}
 Let $\mathcal{S}$ represent a solution to $(2,n)$ and $\mu_i$ denote the
 number of all integers $i$ satisfying $\theta_k\leqslant i\leqslant\theta_k+k+1$.
 We will call $\mu_1\,\mu_2\cdots\mu_{2n}$ the $\mu$-sequence of $\mathcal{S}$
 and it is easy to deduce that $\sum_{i=1}^{2n} \mu_i =\frac{1}{2}(n^2+5n)$.
 Show that there must exist $i \leqslant n$ such that $\mu_i=\lfloor
 \frac{1}{2}(n+3)\rfloor$, and $\mu_1<\mu_2\leqslant\cdots\leqslant
 \mu_{i-1}\leqslant\mu_i\geqslant\mu_{i+1}\geqslant\cdots\geqslant\mu_{2n-1}
 >\mu_{2n}$. In other words, $\mu$-sequence is an unimodal sequence with the weight
 $\frac{1}{2}(n^2+5n)$.
\end{conjecture}
```

Definitions (same file):
- A solution $\mathcal{S}$ to $(2, n)$ is a Langford pairing of $\{1, 2, \dots, n\}$: a sequence $(s_1, \dots, s_{2n})$ containing each $k \in \{1, \dots, n\}$ exactly twice, at 1-indexed positions $\theta_k$ and $\theta_k + k + 1$ (so exactly $k$ terms lie strictly between the two copies of $k$).
- For each $i \in \{1, \dots, 2n\}$, $\mu_i = |\{k \in \{1, \dots, n\} : \theta_k \le i \le \theta_k + k + 1\}|$. (Indeed $\sum_{i=1}^{2n} \mu_i = \sum_{k=1}^n (k+2) = \frac12(n^2+5n)$, uniquely confirming the closed interval $\le$.)

## Outcome Summary (Gate 1 `#1187` + Gate 2 `#1189` pre-cleared for `13:40Z+` Pro audit)

**FALSE (minimum possible order $n = 7$):**  
The Langford pairing $\mathcal{S} = (7, 3, 1, 6, 1, 3, 4, 5, 7, 2, 6, 4, 2, 5)$ for $(2, 7)$ has $\mu$-sequence
$$\mu = (1, 2, 3, 4, 4, 3, 3, 4, 4, 4, 4, 3, 2, 1),$$
which violates **both** unimodality ($4 > 3 < 4$ at indices $5, 6, 8$) **and** the claimed peak value ($\max_i \mu_i = 4 \ne \lfloor (7+3)/2 \rfloor = 5$).  
Moreover, for $n = 8$, $\mathcal{S}' = (8, 4, 5, 7, 2, 6, 4, 2, 5, 8, 3, 7, 6, 1, 3, 1)$ has $\mu = (1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 3, 3, 2, 2, 2, 1)$ with peak $6 > \lfloor (8+3)/2 \rfloor = 5$, and $\mathcal{S}'' = (8, 3, 7, 2, 6, 3, 2, 4, 5, 8, 7, 6, 4, 1, 5, 1)$ has non-unimodal $\mu = (1, 2, 3, 4, 5, 5, 4, 4, 5, 5, 4, 3, 2, 2, 2, 1)$.

## Gate 1 Novelty Receipt (`2026-12-21T09:05Z–09:08Z`)

- `tools/novelty_grep.py "1007.4663"` → `0` hits; `"Multiple Permutation Problem"` → `0` hits.
- `tools/isitsolved_watch.py query "multiple permutation"` → no matching entries (all hits unrelated permutation/sorting/code problems).
- `tools/arxiv_fetch.py abs 1007.4663` → `v1` (`2010-07-27`), `Comments: "LaTeX, 16 pages"`, no journal ref, no DOI.
- `tools/arxiv_fetch.py query 'all:"1007.4663" OR all:"Zan Pan" AND all:"permutation"'` → only `1007.4663v1`.
- GitHub API: `"1007.4663"` repos `0`, issues `0`, `"mu-sequence" "Langford"` repos `0`.
- Zenodo: `"1007.4663"` `0`, `"Multiple Permutation Problem"` `0`.
- Figshare: `"1007.4663"` returned 5 unrelated biomedical/social-science items.
- `search_web` (`"Zan Pan" "Multiple Permutation Problem" OR "mu-sequence" "unimodal" Langford OR "1007.4663" counterexample`) → no known disproof.
- Residuals for Gate 2: CrossRef returned `429`, S2/OA `429`.
