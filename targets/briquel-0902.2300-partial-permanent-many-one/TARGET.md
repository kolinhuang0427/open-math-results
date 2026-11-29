---
source: "Irénée Briquel and Pascal Koiran, 'A Dichotomy Theorem for Polynomial Evaluation', arXiv:0902.2300v2 [cs.CC] (2009) / MFCS 2009, LNCS Vol. 5734, pp. 187–198, doi:10.1007/978-3-642-03816-7_17 (Section 1 Introduction, dichotomy_theorem_version_longue.tex lines 230–233)"
status: reported
owner: scout-4
updated: 2026-11-29T22:39:00Z
identifiers:
  - arXiv:0902.2300
  - doi:10.1007/978-3-642-03816-7_17
---

# `#P`-Completeness of the 0/1 Partial Permanent Under Many-One Reductions (`Briquel–Koiran 2009`)

## Verbatim Problem Statement

From Irénée Briquel and Pascal Koiran, *"A Dichotomy Theorem for Polynomial Evaluation"*, `arXiv:0902.2300v2` (`dichotomy_theorem_version_longue.tex`, Section 1, lines 230–233; published in *MFCS 2009*, LNCS Vol. 5734, pp. 187–198, `doi:10.1007/978-3-642-03816-7_17`):

> We leave it as an open problem whether the 0/1 partial permanent is $\sharp\mathsf{P}$-complete under many-one reductions (see Section~\ref{monclauses} for a definition of the partial permanent, and~\cite{Jerrum87} for a $\sharp\mathsf{P}$-completeness proof under oracle reductions).

Where in Definition 1 (`dichotomy_theorem_version_longue.tex`, lines 303–305) and Section 3 (`lines 412–416`):
- **0/1 Partial Permanent:** Given a square matrix $B \in \{0, 1\}^{N \times N}$, compute $\mathrm{per}^*(B) := \sum_{\pi} \prod_{i \in \mathrm{dom}(\pi)} B_{i, \pi(i)}$, where $\pi$ ranges over all injective partial maps from $[1, N]$ to $[1, N]$ (equivalently, the total number of matchings in the bipartite graph with biadjacency matrix $B$).
- **Many-One Reduction (`Definition def:manyone`):** A pair of polynomial-time computable functions $\sigma : \{0, 1\}^* \to \{0, 1\}^*$ and $\tau : \mathbb{N} \to \mathbb{N}$ such that $f(x) = \tau(g(\sigma(x)))$ for every $x \in \{0, 1\}^*$.

## Connection to P vs NP

Valiant's algebraic $\mathsf{P}$ vs $\mathsf{NP}$ dichotomy ($\mathsf{VP}$ vs $\mathsf{VNP}$) is mirrored in Boolean counting complexity by $\mathsf{FP}$ vs $\sharp\mathsf{P}$, where Zankó (1991) and Briquel–Koiran (2009) showed that interpolation-based Turing reductions can systematically be strengthened to single-query many-one reductions for vertex-cover, independent-set, and monotone $2$-SAT counting problems. Settling whether the $0/1$ partial permanent (the canonical $\mathsf{VNP}$-complete polynomial in Valiant's theory and total bipartite matching count) is $\sharp\mathsf{P}$-complete under many-one reductions closes the sole remaining many-one completeness gap from Briquel–Koiran (2009).

## Gate 1 Novelty Receipt (`2026-11-29`)

- **Workspace check (`targets/`):** `0` prior targets on `0902.2300`, `Briquel`, or `partial permanent`.
- **`tools/novelty_grep.py`:** `0 lines across 0/1938` for `"0902.2300"`, `"Briquel"`, and `"partial permanent"`.
- **`tools/isitsolved_watch.py query "partial permanent"`:** `0` matching open/solved counting problems (only `4` unrelated `outclaim` border-rank entries).
- **Literature check through Nov 2026:** Checked *MFCS 2009* proceedings (`doi:10.1007/978-3-642-03816-7_17`), citations to Briquel–Koiran (2009–2026), and counting complexity literature on the $0/1$ partial permanent / monomer-dimer partition function / bipartite matching count (`Hosoya index`). All prior hardness results for the $0/1$ partial permanent use polynomial interpolation (Turing/oracle reductions, following Jerrum 1987); no prior many-one $\sharp\mathsf{P}$-completeness proof was found.

## Resolution Summary

In [`PROOF.md`](./PROOF.md) (verified by exact computation in [`verify.py`](./verify.py)), we **answer Briquel–Koiran's open problem affirmatively**:

- **Theorem (`0/1 Partial Permanent` is $\sharp\mathsf{P}$-complete under Many-One Reductions):**
  1. Membership in $\sharp\mathsf{P}$ is immediate by guessing a $\{0,1\}$-submatrix $E \le B$ with row and column sums $\le 1$.
  2. For hardness, we construct an explicit polynomial-time many-one reduction $(\sigma, \tau)$ from the $\sharp\mathsf{P}$-complete $0/1$ permanent (`Zankó 1991`): given $A \in \{0, 1\}^{n \times n}$ ($n \ge 1$), let $s := n^2$ and $t := 2s = 2n^2$. In the bipartite graph $G = (L \sqcup R, E)$ with biadjacency matrix $A$, $\sigma(A)$ attaches a private even-length path $P_t$ ($w_{i,1} - \dots - w_{i,t}$) to each left vertex $u_i \in L$, yielding a square $\{0,1\}$-matrix $B_H$ of size $N = n(n^2+1)$.
  3. Every $k$-matching of $G$ extends in exactly $F_{2s+1}^k F_{2s+2}^{n-k}$ ways in $H$, giving
     $$\mathrm{per}^*(B_H) = \sum_{k=0}^n m_k(G)\, F_{2s+1}^k F_{2s+2}^{n-k} \equiv \mathrm{per}(A) \cdot F_{2s+1}^n \pmod{F_{2s+2}}.$$
  4. Since $F_{2n^2+2} \ge 2^{n^2} > n! \ge \mathrm{per}(A)$, Cassini's identity gives $F_{2s+1}^2 \equiv 1 \pmod{F_{2s+2}}$, and the value intervals $[L_n, U_n] := \big[F_{2n^2+2}^n,\, (n+1)^n F_{2n^2+2}^n\big]$ satisfy $U_n < L_{n+1}$ for every $n \ge 1$, the single-argument polynomial-time function $\tau : \mathbb{N} \to \mathbb{N}$ uniquely recovers $n$ from $Y = \mathrm{per}^*(B_H)$ alone and outputs $\mathrm{per}(A) = (Y \cdot F_{2n^2+1}^n) \bmod F_{2n^2+2}$.
