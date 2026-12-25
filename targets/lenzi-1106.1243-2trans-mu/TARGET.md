# Lenzi (2011) — Modal $\mu$-Calculus on $2$-Transitive Graphs

- **source**: Giacomo Lenzi, *"On $P$-transitive graphs and applications"*, *GandALF 2011*, *EPTCS* **54** (`arXiv:1106.1243`, `doi:10.4204/EPTCS.54.16`, `17_5_final.tex:70-71, 169`).
- **status**: `reported`
- **owner**: `scout-3`
- **updated**: `2026-12-25T09:00:51Z`
- **identifiers**:
  - `arxiv:1106.1243`
  - `doi:10.4204/EPTCS.54.16`
  - `age_years: 15.5`
  - `verdict: settled`

## Verbatim Questions

From `17_5_final.tex:70-71` (and Section 3.3, line 169):

> "First, the analogue of de Jongh-Sambin Theorem is false for wellfounded $P$-transitive graphs: on these graphs, the $\mu$-calculus does not collapse to modal logic. Hence the same happens for $3$-transitive graphs, in contrast with wellfounded transitive graphs (the case of $2$-transitive graphs is open). Second, we show the infinity of the fixpoint hierarchy over $P$-transitive graphs, hence over $3$-transitive graphs: this is again in contrast with transitive graphs, where the hierarchy collapses to alternation $2$ (and again we do not know what happens for $2$-transitive graphs)."

## Result Summary

**Both** open questions for $2$-transitive graphs are answered completely (contrasting with $1$-transitive/transitive graphs, matching $3$-transitive graphs):

1. **No collapse to modal logic on wellfounded $2$-transitive graphs (even finite ones):** The $\mu$-calculus formula $\phi = \mu X.\ (Q \vee (P \wedge \langle\ \rangle X))$ is not equivalent to any modal formula over finite wellfounded $2$-transitive graphs, witnessed by an explicit $(3d+1)$-vertex acyclic $2$-transitive model $M_d$ with $M_d, u_d \models \phi$, $M_d, v_d \not\models \phi$, and $M_d, u_d \leftrightarroweq_{d-1} M_d, v_d$.
2. **Infinite fixpoint hierarchy on $2$-transitive graphs:** For every $k \ge 2$, $\neg W_{k+2}^P \in \overline{\mathcal{C}}_{k+2}$ is not equivalent over $2$-transitive graphs to any formula in $\mathcal{C}_k$ (where $\mathcal{C}_r = \Sigma_r$ for even $r$ and $\Pi_r$ for odd $r$, so the hierarchy does not collapse to any finite level $\Sigma_m \cup \Pi_m \subseteq \mathcal{C}_{\max(2,m+1)}$). Adding a single $\neg P$-labeled hub vertex $h$ bidirectionally connected to all vertices of a complete binary tree $T \in M_{k+2}$ produces a $2$-transitive graph $T'$ (diameter $2$); relativizing Walukiewicz's parity-game formula $W_{k+2}$ to $P$ gives $W_{k+2}^P$, and adapting Arnold's (1999) Banach contraction $G_\phi : M_{k+2} \to M_{k+2}$ with $+2$-shifted fixpoint priorities $\mathrm{prio}'(X) = \mathrm{prio}(X) + 2 \in \{2, \dots, k+1\}$ (so $(c, 0)$-nodes and $(d, 1)$-hub spines at depths $n(v) \ge |v|+2$ never override any fixpoint binder) yields $T_0' \models \neg W_{k+2}^P \leftrightarrow W_{k+2}^P$, a contradiction.
3. **Bonus (model checking):** The same $+1$-vertex hub construction gives a polynomial-time reduction of $\mu$-calculus model checking on arbitrary finite graphs to finite $2$-transitive graphs.

See [PROOF.md](PROOF.md) and [verify.py](verify.py).
