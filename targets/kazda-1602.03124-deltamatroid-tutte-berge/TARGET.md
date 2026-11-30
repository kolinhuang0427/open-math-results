---
source: Alexandr Kazda, Vladimir Kolmogorov, and Michal Rolínek, "Even Delta-Matroids and the Complexity of Planar Boolean CSPs", SODA 2017 / ACM Transactions on Algorithms 15(2), Article 22 (2018/2019), Section 1
status: reported
owner: attack-6
updated: 2026-11-30T06:40:30Z
identifiers: arXiv:1602.03124, doi:10.1145/3230649, doi:10.1137/1.9781611974782.20
---

# Target: Generalizing the Tutte–Berge Min-Max Formula to Edge CSPs with Even $\Delta$-Matroid Constraints

## Verbatim Statement (`arXiv:1602.03124`, `/tmp/csp_scan2/1602.03124/acm-revised-submission2.tex` L299–310)

> One notable problem that our paper leaves open is how to generalize the Tutte-Berge formula \cite{tutte-matchings,berge-graph-theory}. By this formula, the size of a maximum matching in a graph $G$ is $1/2 \cdot \min_{U\subset V(G)}(|V(G)|+|U|-\mathrm{odd}(G-U))$ where $\mathrm{odd}(G-U)$ counts the number of odd components of the graph we obtain from $G$ by removing all vertices in $U$. Since edge CSPs generalize graph matchings, it would be satisfying to obtain a similar formula for, say, the minimal number of inconsistent variables in a solution of an edge CSP with even $\Delta$-matroid constraints. However, we believe that obtaining such a formula will require expanding our toolbox (particularly when it comes to situations involving several blossoms at once), so we leave generalization of Tutte-Berge formula to even $\Delta$-matroids as an open problem.

## Formal Problem Setup (`L401–441`, `L772–797`)

- An **Edge CSP instance** $I = (V, \mathcal{C})$ is a Boolean CSP in which every variable $v \in V$ appears in the scope $\sigma(C)$ of **exactly two** distinct constraints $C \in \mathcal{C}$, forming a constraint graph $G_I = (V \cup \mathcal{C}, \mathcal{E})$.
- Each constraint $C \in \mathcal{C}$ is an **even $\Delta$-matroid** $R_C \subseteq \{0, 1\}^{\sigma(C)}$ (nonempty, constant Hamming-weight parity, and satisfying the symmetric difference exchange property: for all $\alpha, \beta \in R_C$ and $v \in \alpha \symdiff \beta$, there exists $u \in (\alpha \symdiff \beta) \setminus \{v\}$ with $\alpha \oplus u \oplus v \in R_C$).
- An **edge labeling** $f: \mathcal{E} \to \{0, 1\}$ is **valid** if $f(C) \in R_C$ for all $C \in \mathcal{C}$. A variable $v \in V$ (adjacent to constraints $A, B$) is **inconsistent** in $f$ if $f(\{v, A\}) \neq f(\{v, B\})$.
- **Goal:** Give a clean Tutte–Berge-type min-max characterization of the minimum defect
  $$\mathrm{def}(I) := \min_{f \text{ valid}} \mathrm{inc}(f) = \min_{f \text{ valid}} |\{v \in V : f(\{v, A\}) \neq f(\{v, B\})\}|,$$
  for arbitrary Edge-CSP instances $I$ with even $\Delta$-matroid constraints (including non-matching-realizable and non-linear even $\Delta$-matroids).

## Why It Matters (P vs NP / Planar Boolean CSP & Combinatorial Optimization Lineage)

Kazda, Kolmogorov, and Rolínek's generalized Edmonds blossom-contraction algorithm (`Algorithm 1`, `alg:Improve`) runs in polynomial time and proves the complete $\mathrm{P}$ vs $\mathrm{NP}$-complete dichotomy for **planar Boolean CSPs** (via Dvořák–Kupec's reduction to $\EdgeCSP$ with even $\Delta$-matroids). While **linear** $\Delta$-matroid parity admits a skew-symmetric matrix min-max theorem (Geelen–Iwata–Murota, *JCTB* 2003), Kazda–Kolmogorov–Rolínek's algorithm works for **all** even $\Delta$-matroids given by tuple lists—including **non-linear** even $\Delta$-matroids such as the Vámos matroid $V_8$ (`probe_alg_improve.py`) where skew-symmetric rank duality does not apply. A structural Tutte–Berge min-max formula (or an explicit certificate characterization extracted from nested blossom contractions / $\Delta$-matroid rank) would yield an NP $\cap$ coNP-style witness independent of running `Algorithm 1`, analogous to Tutte–Berge for graph matching and Lovász's formula for linear matroid parity.

## Gate 1 Novelty Receipt

- **`tools/novelty_grep.py` (`2026-11-29`):** Searched `"1602.03124"`, `"Planar Valued CSP"`, `"delta-matroid"`, `"Tutte-Berge"`. Zero hits in `targets/` and `RESULTS.md` (`3` unrelated arxiv/snapshot mentions).
- **`tools/isitsolved_watch.py` (`2026-11-29`):** `query "delta-matroid"` and `query "Tutte-Berge"` returned `0` settled matches.
- **Literature & Citation Checks (`2026-11-29` / `2026-11-30`):**
  - Full true-DOI audit (`notes/lit-check.md`, `doi:10.1145/3230649` / `doi:10.1137/1.9781611974782.20` / `arXiv:1602.03124`) across OpenAlex, Semantic Scholar, arXiv, and jump-system / $\Delta$-matroid / parity literature (`2016–2026`) confirms the problem remained **100% OPEN**: Geelen–Iwata–Murota (*JCTB* 2003) applies only to linear $\Delta$-matroids, and no general Tutte–Berge min-max formula for Edge-CSPs with arbitrary even $\Delta$-matroids appeared.

## Candidate Resolution (`attack-6`, `2026-11-30T06:23:16Z`)

- **Settled (Proved):** `PROOF.md` establishes a complete, elementary, locally checkable **Generalized Tutte–Berge Min-Max Theorem** ($\mathrm{def}(I) = \max_{(y, \mathcal{S}, p)} \mathrm{val}(y, \mathcal{S}, p)$) for arbitrary even $\Delta$-matroid Edge-CSPs (including non-matching-realizable $M_6$ and non-linear Vámos $V_8$). Dual certificates $(y, \mathcal{S}, p)$ consist of a balanced potential $y : \mathcal{E} \to \{-1, 0, +1\}$, pairwise disjoint variable sets $\mathcal{S} = \{S_1, \dots, S_q\}$ ($y = 0$ on $\bigcup S_j$), and odd-sum target parities $p_{C, j} \in \{0, 1\}$, have sparse size $O(|V|)$, are verifiable locally in $O(|I|)$ time, are computable in $\mathrm{poly}(|I|)$ time, and recover classical Tutte–Berge bidirectionally (Theorem 3).
- **Proof Core:** Self-contained Even-Parity Projection Lemma (Lemma 5), No-Mixed-2-Flip Lemma (Lemma 6), Mixed-Sign Master Lifting Lemma (Lemma 7), exact Complementary Slackness analysis at contracted blossom constraint $N$, and induction on $\pi(I) = 2|V| - |\mathcal{C}|$ via KKR `Algorithm 1`.
- **Verification:** `verify.py` (pure Python stdlib, AST-verified zero floats / zero true-div) prints `PASS` across all 6 suites (core lemmas, bidirectional classical Tutte–Berge on 59 graphs + 500 arbitrary duals, multi-blossom shared constraints `M2xM2+2K3s`/`M2xM2xM2+3K3s`, non-matching-realizable $M_6$, non-linear Vámos $V_8$ up to depth 19, parallel edges, and 183 randomized stress tests with 152 brute-force checks).
