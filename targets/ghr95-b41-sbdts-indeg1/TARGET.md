# `GHR95 B.4.1` — Strong Bisimilarity in Deterministic and Indegree-One Transition Systems

- **status**: reported

## Source

- **Primary reference:** Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, *Limits to Parallel Computation: P-Completeness Theory*, Oxford University Press, 1995, Appendix B, **Problem B.4.1 (`SBDTS`, pp. 227–228)**, citing:
  - C. Àlvarez, J. L. Balcázar, J. Gabarró, and M. Santha, *"Parallel complexity in the design and analysis of concurrent systems"*, in *PARLE '91*, LNCS 506, 1991.
  - J. L. Balcázar, J. Gabarró, and M. Sántha, *"Deciding bisimilarity is P-complete"*, *Formal Aspects of Computing* 4(6A):638–648, 1992.
- **Age:** 34 years (1992–2026); 31 years in Greenlaw–Hoover–Ruzzo (1995).
- **Related resolved results:** General nondeterministic strong bisimilarity (`SBTS`, `GHR95` Problem A.7.10) is `P`-complete (Balcázar–Gabarró–Sántha 1992). Strong bisimilarity on **trees** (a strict subclass of indegree-$\le 1$ LTSs) was proved `L`-complete (pointer representation) and `NC^1`-complete (term representation) by Ganardi, Göller, and Lohrey (*LMCS* 2018, `arXiv:1806.00256v2`, conf. 2016), leaving both deterministic (`SBDTS`) and cyclic indegree-one transition systems untouched.

## Verbatim Problem Statement (`GHR95`, pp. 227–228)

> **B.4.1 Strong Bisimilarity in Deterministic Transition Systems (SBDTS)**
>
> **Given:** An encoding of a finite labeled deterministic transition system $N$, and two designated states $p$ and $q$. A *finite labeled transition system* is a triple $M = \langle Q, \Sigma, T \rangle$, where $Q$ is a finite set of states, $\Sigma$ is a finite alphabet, and $T \subseteq Q \times \Sigma \times Q$ is the set of transitions. The system is *deterministic* if for each $a \in \Sigma$ and $q' \in Q$ there is a unique triple in $T$, $(q', a, p')$ where $p' \in Q$. A relation $S \subseteq Q \times Q$ is a *strong bisimulation* of $M$ if $(s_1, s_2) \in S$ implies for all $x \in \Sigma$ that:
> 1. whenever $(s_1, x, t_1) \in T$, then for some state $t_2$, $(s_2, x, t_2) \in T$ and $(t_1, t_2) \in S$; and
> 2. whenever $(s_2, x, t_2) \in T$, then for some state $t_1$, $(s_1, x, t_1) \in T$ and $(t_1, t_2) \in S$.
>
> The *strong bisimulation relation* is defined as the union of all strong bisimulations of $M$.
>
> **Problem:** Are $p$ and $q$ strongly bisimilar? That is, is $(p, q)$ in the strong bisimulation relation of $N$?
>
> **Remarks:** The problem is `P`-complete if the system is allowed to be nondeterministic [23], see Problem A.7.10. The complexity of the problem is also open if states are restricted to have indegree one [23].

*(Note: Both the literal "total deterministic" reading and the standard "partial deterministic" reading — at most one triple $(q', a, p') \in T$ for each $(q', a)$ — are resolved completely in `PROOF.md`, as are both `indeg(q) ≤ 1` and `indeg(q) = 1` for arbitrary nondeterministic transition systems.)*

## Main Results (`PROOF.md`)

1. **Theorem 1 (`SBDTS`, partial deterministic — standard reading):** Deciding strong bisimilarity in a finite partial deterministic LTS is **$\mathsf{NL}$-complete** under $\mathsf{AC}^0$ / logspace many-one reductions, even for binary alphabet $|\Sigma| = 2$. For unary alphabet $|\Sigma| = 1$, it is **$\mathsf{L}$-complete** (under $\mathsf{AC}^0$ reductions from `ORD`).
2. **Remark 1 (`SBDTS`, literal total deterministic reading, and state-labeled version):** If every $(q', a) \in Q \times \Sigma$ has a unique outgoing transition and states are unlabeled, then $S = Q \times Q$ is a strong bisimulation, so every instance is a YES-instance ($\in \mathsf{AC}^0$). If states also carry labels $\lambda : Q \to \Gamma$, the exact same proof gives $\mathsf{NL}$-completeness even for total deterministic LTSs with $|\Sigma| = |\Gamma| = 2$.
3. **Theorem 2 (`SBTS` with indegree $\le 1$, `GHR95` B.4.1 Remark / `[BGS92]`):** Deciding strong bisimilarity in a finite (possibly nondeterministic) LTS $M = (Q, \Sigma, T)$ with transition indegree $\mathrm{indeg}(q) := |\{(s, a, q) \in T\}| \le 1$ for every $q \in Q$ is **$\mathsf{L}$-complete** (with a completely self-contained $O(\log |Q| + \log |\Sigma|)$-space algorithm using a 2-bit-per-light-edge heavy-light recursion stack for the tree subroutine — no black boxes!). It remains **$\mathsf{L}$-complete** (under $\mathsf{NC}^1$ many-one reductions from $\mathsf{co}\text{-}\mathsf{DCA}$) when restricted to $\mathrm{indeg}(q) = \mathrm{outdeg}(q) = 1$ for every $q \in Q$ and $|\Sigma| = 2$ (and with arbitrary state labels $\lambda : Q \to \Gamma$).
4. **Proposition 3 (Parallel-edge multigraph variant):** If indegree counts distinct in-neighbors $|\{s \in Q : \exists a \in \Sigma,\, (s, a, q) \in T\}| \le 1$ (allowing parallel edges with distinct labels between the same ordered pair of states), the problem is $\mathsf{L}$-complete for any fixed alphabet $|\Sigma| = O(1)$ and is $\mathsf{L}$-hard and in $\mathsf{AC}^1 \cap \mathsf{DSPACE}(\log |Q| \cdot \log(|\Sigma|+1)) \subseteq \mathsf{NC}^2$ for arbitrary unbounded $\Sigma$.

## Gate 1 Novelty Check (2026-12-12)

- `ls targets/`: 0 existing entries matching `ghr`, `bisim`, `sbdts`, `b41`, `b.4.1`, `balcazar`, or `greenlaw`.
- `tools/novelty_grep.py`: `# 0 lines across 0/632 files in 3.62s` for `SBDTS`, `SE1DTS`, `2OWPP`, etc.
- `tools/isitsolved_watch.py`: 0 hits for `SBDTS` / `SE1DTS`.
- `arXiv:1806.00256v2` (Ganardi–Göller–Lohrey, *LMCS* 2018): explicitly only treats trees, tree-vs-DAG/graph, and bounded pathwidth (zero mention of `deterministic`, `indegree`, `unicyclic`, or `SBDTS`).
- Web search (1992–2026): 0 papers resolving `GHR95` B.4.1's `indegree one` remark; partial-deterministic `SBDTS` is $\mathsf{NL}$-complete by the standard $\mathsf{coNL}=\mathsf{NL}$ argument (analogous to DFA equivalence, Jones–Laaser 1976 / Cho–Huynh 1992).
