---
source: arXiv:1211.2627v4 (JAIR 58:297-337, 2017; AAAI 2013; COMSOC 2012)
status: reported
owner: scout-5
updated: 2026-12-25T13:28:00Z
identifiers:
  - arXiv:1211.2627v4
  - arXiv:1211.2627v1
  - doi:10.1613/jair.5210
  - doi:10.1609/aaai.v27i1.8608
  - oa:W2953094977
  - oa:W2153793916
vor_url: "https://jair.org/index.php/jair/article/view/11045"
license: "©2017 AI Access Foundation. All rights reserved. (Diamond OA on jair.org)"
---

# Candidate Partition Single-Peaked Consistency

- **Authors:** Gábor Erdélyi, Martin Lackner, Andreas Pfandler
- **Title:** *Computational Aspects of Nearly Single-Peaked Electorates*
- **Source versions & venues:**
  - *Journal of Artificial Intelligence Research (JAIR)* **58**:297–337 (2017), `doi:10.1613/jair.5210`, diamond OA (`https://jair.org/index.php/jair/article/view/11045`, direct PDF `https://jair.org/index.php/jair/article/download/11045/26219`, 41 pp.; final journal VoR with no later journal version); `arXiv:1211.2627v1` (2012-11-12) through `v4` (2017-07-21).
  - Earlier short versions: *AAAI 2013* (`doi:10.1609/aaai.v27i1.8608`) and *COMSOC 2012*.
- **Age:** 14.1 years from `arXiv:1211.2627v1` (2012-11-12); 9.4 years from *JAIR 2017* / `v4`.

## Exact Primary Statement (*JAIR* 58, 2017)

- **Definition 2.1 (Sec. 2, p. 300 — Single-peaked vote & profile):**
  Let an *axis* $A$ be a total order on $C$ denoted by $>$, and let $\succ$ be a vote with top-ranked candidate $c$. The vote $\succ$ is *single-peaked with respect to $A$* if for any $x, y \in C$, either $x > y > c$ or $c > y > x$ implies $c \succ y \succ x$. A preference profile $\mathcal{P}$ is *single-peaked with respect to $A$* iff each vote in $\mathcal{P}$ is single-peaked with respect to $A$, and *single-peaked consistent* if such an axis $A$ exists. (Profile restriction $\mathcal{P}[C']$ and axis restriction $A[C']$ are defined immediately below on p. 300.)

- **Definition 3.9 (Sec. 3, p. 305 — $k$-Candidate Partition):**
  Let $C_1, \ldots, C_{k+1}$ be a partition of $C$. A profile $\mathcal{P}$ is *$k$-candidate partition single-peaked with respect to an axis $A$ and $C_1, \ldots, C_{k+1}$* if $\mathcal{P}[C_1], \ldots, \mathcal{P}[C_{k+1}]$ are single-peaked with respect to $A$ (i.e., $A[C_i]$). It is *$k$-candidate partition single-peaked consistent* if such an axis $A$ and partition $C_1, \ldots, C_{k+1}$ exist. Let $\mathit{CP}(\mathcal{P})$ denote the smallest such $k$. (Example 1 continued on p. 305 uses $C_1 = \{a, e\}, C_2 = \{b, c, d\}$ for $\mathit{CP}(\mathcal{P}) = 1$.)

- **Decision Problems (Sec. 3, p. 307):**
  - *X Single-Peaked Consistency:* Given an election $E = (C, \mathcal{P})$ and a positive integer $k$; Question: Is $\mathcal{P}$ $k$-X single-peaked consistent?
  - *X Single-Peaked Evaluation:* Additionally given an axis $A$ (and, for Candidate Partition, a partition of $C$); Question: Is $\mathcal{P}$ $k$-X single-peaked with respect to $A$?
  *(Note: Footnote 2 on p. 307 writes $C_1, \ldots, C_k$ as a minor off-by-1 typo; Definition 3.9, Example 1 on p. 305, and Proposition 6.22 on p. 330 all use $C_1, \ldots, C_{k+1}$. Our proof follows Definition 3.9 and is invariant under the $k \leftrightarrow k + 1$ shift.)*

- **Open problem statement & summary table (Sec. 7, p. 330; Table 2, p. 331):**
  > *"An obvious direction for future work is to determine the complexity of Candidate Partition Single-Peaked Consistency."*
  Table 2 (p. 331) row: `k-Candidate Partition | open | in P (Prop. 6.22)`.

- **Supporting lemmas cited from *JAIR* 58:**
  - **Lemma 4.1 (p. 307):** If $\mathcal{P}$ contains $\succ : c_1 \ldots c_m$ and its reverse $\overline{\succ}$, then $\mathcal{P}$ is single-peaked only with respect to $c_1 > \cdots > c_m$ or its reverse (or not at all).
  - **Lemma 4.2 (p. 307):** $\mathcal{P}$ is not single-peaked with respect to $A$ iff there exist $\succ \in \mathcal{P}$ and $c_i, c_j, c_k \in C$ with $c_i > c_j > c_k$ on $A$, $c_i \succ c_j$, and $c_k \succ c_j$.
  - **Proposition 6.22 (p. 330):** *Candidate Partition Single-Peaked Evaluation* is solvable in $O(n \cdot m)$ time given $(A, C_1, \ldots, C_{k+1})$.

## Result Summary

**PROVED `NP`-complete** (already for **$|\mathcal{P}| = 4$ pairwise distinct voters**, and identically under both a shared axis $A$ as in Definition 3.9 and independent per-part axes $A_1, \ldots, A_{k+1}$, and under both nonempty and possibly-empty partitions) via a polynomial-time reduction from **$K$-Coverable Permutation** (*Min Monotone Subsequence Partition* / cochromatic number of permutation graphs; K. W. Wagner, *Elektron. Informationsverarb. Kybernet.* **20**(12):633–639, 1984; also cited in D. Wärn, `arXiv:2102.10328v1`, Sec. 1 p. 1 & Ref. 8 p. 11, and Heggernes, Kratsch, Lokshtanov, Raman & Saurabh, *Inf. Comput.* **231**:109–116, 2013).

- **Scope & Non-Claims:** Settles variable-$k$ *Candidate Partition Single-Peaked Consistency* (Sec. 7 p. 330, Table 2 p. 331, where $k$ is part of the input). Does **not** settle fixed-$k$ consistency with unbounded voter count $|\mathcal{P}|$ (on our 4-vote image family, fixed $k$ is FPT by Heggernes et al. 2013). Verification script checks finite instances; not external peer review and not formalized in Lean 4.
- **Files:** [PROOF.md](PROOF.md) and [verify.py](verify.py).
