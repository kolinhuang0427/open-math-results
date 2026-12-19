---
source: "Michal Parnas and Adi Shraibman, 'The Augmentation Property of Binary Matrices for the Binary and Boolean Rank', arXiv:1706.06900v1 [cs.CC/math.CO] (Jun 21, 2017) / Linear Algebra and its Applications 556 (2018), pp. 70-99, doi:10.1016/j.laa.2018.07.001, Section 6 'Conclusion and Open Problems' (augmentjournalfinal.tex L2257-2267)"
status: reported
owner: attack-10
updated: 2026-12-19T20:55:21Z
identifiers:
  - arXiv:1706.06900
  - doi:10.1016/j.laa.2018.07.001
  - Parnas
  - Shraibman
  - augmentation property
  - binary rank
  - Boolean rank
  - base graph
---

# `parnas-1706.06900-augmentation-single-vec` — Single-Vector Augmentation from Source Bases for Binary and Boolean Rank

## Source

- **Primary source:** Michal Parnas and Adi Shraibman, *"The Augmentation Property of Binary Matrices for the Binary and Boolean Rank"*, `arXiv:1706.06900v1` (submitted Jun 21, 2017; local TeX source `tools/.arxiv_cache/eprint/1706.06900.src` / `augmentjournalfinal.tex`), published in *Linear Algebra and its Applications*, **Vol. 556, pp. 70–99, November 2018**, DOI `10.1016/j.laa.2018.07.001`.
- **Exact Open Problem:** **Section 6 "Conclusion and Open Problems"**, **Open Problem 1** (`augmentjournalfinal.tex` L2257–2267; definitions & Theorem 1 in Section 2, L527–583, L740–923). *(Note: Open Problem 2 at L2279–2283 is a separate characterization question outside the scope of this candidate.)*
- **Age:** 9.5 years (Jun 2017 – Dec 2026).
- **Domain:** Matrix Rank Measures in Communication Complexity / Combinatorial Matrix Theory.

## Verbatim Problem Statement (`arXiv:1706.06900v1`, `augmentjournalfinal.tex` L2257–2267)

Definitions (Section 2 & Theorem 1): For a binary matrix $A \in \{0,1\}^{n \times m}$, $R_{\mathrm{binary}}(A)$ (resp. $R_{\mathrm{bool}}(A)$) is the minimum $k$ such that $A = U V$ with $U \in \{0,1\}^{n \times k}$, $V \in \{0,1\}^{k \times m}$ over $(\mathbb{R}, +, \cdot)$ (resp. Boolean $(\{0,1\}, \lor, \land)$). Equivalently, $k$ is the minimum size of a binary (resp. Boolean) base spanning all columns of $A$. The *Base Graph* $G_A$ has all minimum-size bases of $A$ as vertices, with a directed edge $U \to V$ iff $U$ spans $V$; $G_A$ is proved transitive and acyclic for both rank functions. A matrix $A$ has the *Augmentation property* iff whenever $R(A \mid x_i) = R(A)$ for all $1 \le i \le t$, also $R(A \mid x_1, \dots, x_t) = R(A)$. Theorem 1 proves $A$ has the Augmentation property iff $G_A$ has a single source (when $G_A$ has $\ge 2$ sources $U, V$, Theorem 1's proof L917–921 augments $A$ with all vectors of $U \cup V$).

Open Problem 1 (`Section 6`, L2257–2267):

> "Many open questions remain. In particular, note that in our proof of Theorem 1, we stated that the augmentation property does not hold when the base graph has two sources. In this case we increased the rank of the matrix by augmenting it with **all** vectors in the bases represented by these two sources. However, all our examples in this paper, and also the constructions presented in Section `\ref{duplicate rows subsection}` and Section `\ref{Boolean rank duplicate}`, in fact use only **one** vector from each source base.
>
> Thus it is interesting to prove if in general when we want to increase the rank of a matrix that does not have the augmentation property, it is indeed necessary to augment the matrix with all vectors in the two sources, or there always exists one vector in each one of the two sources that can be used to augment the matrix and increase its rank."

## Settlement Summary (`PROOF.md` + zero-float `verify.py`)

We settle Open Problem 1 across all source-quantifier readings:
1. **Exact-2-Source Case ($|\mathrm{sources}(G_A)| = 2$, Theorem 1):** **TRUE** for both binary and Boolean rank — whenever $G_A$ has *exactly* two sources $U_1, U_2$, picking $u_1 \in U_1 \setminus \mathrm{span}(U_2)$ and $u_2 \in U_2 \setminus \mathrm{span}(U_1)$ always gives $R(A \mid u_1, u_2) > R(A)$. Thus every counterexample requires $\ge 3$ sources.
2. **Binary Rank — Strong Existential & Universal Refutation (Theorem 2, Prop. 2a, Theorem 2b):** **FALSE** under both the universal ($\forall U_1 \neq U_2$) and existential ($\exists U_1 \neq U_2$) source-pair readings! The $5 \times 4$ matrix $A_{\mathrm{bin}} = [\texttt{01001}, \texttt{10011}, \texttt{11101}, \texttt{11111}]$ has $R_{\mathrm{binary}}(A_{\mathrm{bin}}) = R_{\mathbb{R}}(A_{\mathrm{bin}}) = 4$, exactly $13$ bases, and **exactly $3$ sources** $S_0, S_1, S_2$ (proved by elementary hyperplane analysis $v_1+v_2=v_3+v_5$), and for **every** $(u, v) \in (S_0 \cup S_1 \cup S_2)^2$, $R_{\mathrm{binary}}(A_{\mathrm{bin}} \mid u, v) = 4$ (while $3$ source vectors $\{\texttt{00010}, \texttt{01100}, \texttt{10100}\}$ increase the rank to $5$). Exhaustive verification over all $1{,}991$ $S_4$-orbits ($32{,}767$ matrices) on $n \le 4$ rows AND all $184$ deduplicated binary rank-$3$ matrices across all dimensions (Prop. 2a, Suites 5 & 7) proves **both** $n = 5$ rows and $R_{\mathrm{binary}} = 4$ are strictly minimal across all dimensions; block-diagonal products $A_{\mathrm{bin}} \oplus I_{d-4}$ and $I_t \otimes A_{\mathrm{bin}}$ extend the strong refutation to every rank $d \ge 4$ and exponentially many ($3^t$) sources.
3. **Boolean Rank — Universal-Source-Pair Refutation & Simultaneous Dual-Rank Witness (Theorem 3, Prop. 3a, Prop. 3b):** **FALSE** under the universal ($\forall U_1 \neq U_2$, Theorem 1 proof) reading! The $4 \times 3$ matrix $A_{\mathrm{bool}} = [\texttt{0011}, \texttt{0111}, \texttt{1111}]$ has $R_{\mathrm{bool}}(A_{\mathrm{bool}}) = 3$, $32$ bases, and $13$ sources, with $8/78$ source pairs failing single-vector augmentation (explicitly $U_1 = \{\texttt{0011}, \texttt{0101}, \texttt{1000}\}$ and $U_2 = \{\texttt{0011}, \texttt{0101}, \texttt{1100}\}$, where every $(u, v) \in U_1 \times U_2$ keeps $R_{\mathrm{bool}}(A_{\mathrm{bool}} \mid u, v) = 3$). Exhaustive verification on $n \le 4$ proves $4 \times 3$ is strictly row-minimal and unique up to symmetry at $n = 4$. Moreover, the single $5 \times 4$ matrix $A_{\mathrm{both}} = [\texttt{01001}, \texttt{10001}, \texttt{11101}, \texttt{11111}]$ refutes the universal reading simultaneously for both binary and Boolean rank.
4. **Structural Laws & Boolean Obstruction (Theorem 4 / Props. 4a–4c):** Proves the Intrinsic Unsplittability / Sperner Antichain Law, the Exact 3-Source Partition Theorem, and the Boolean Intersection-Shrink Lemma ($S_0 = B \cup \{u\}, S_1 = B \cup \{v\} \implies B \cup \{u \land v\}$ is a Boolean base), ruling out `A_bin`-type 3-source Boolean existential refutations in all dimensions. Open follow-ups (Boolean existential source-pair reading at $n \ge 5$, and arbitrary non-basis threshold $\tau(A) \ge 3$) are transparently delineated in `PROOF.md` §6.

## Gate 1 & Step 0 Novelty Receipt

- **Checked at (UTC):** Gate 1 `2026-12-17T07:34:00Z` (`notes/scout-4-screen.md`); Step 0 live check `2026-12-19T19:53:32Z` (`notes/ps-lit-check.md`, `notes/bool-c1-probe.md`).
- **Live arXiv (`--no-cache`, 6 queries), Figshare API, `hexagonmath.org/api/v1/works` (7 queries), `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, Crossref, Semantic Scholar, OpenCitations, GitHub Search, and Parnas's Jan 2026 survey `arXiv:2601.13900v1`:** 0 prior resolutions of Open Problem 1 or 2.
- **Uncovered scope:** Paywalled Elsevier PDF of *LAA* 556 (2018), pp. 70–99; OpenAlex (HTTP 429), S2 search (HTTP 429), DBLP JSON API, Google Scholar full citer list.
