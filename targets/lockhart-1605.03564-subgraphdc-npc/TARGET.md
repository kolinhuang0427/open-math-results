---
source: "arXiv:1605.03564v1 [quant-ph] (2016) / Linear Algebra Appl. 619:264–327 (2021), doi:10.1016/j.laa.2021.02.014, Joshua Lockhart and Simone Severini, 'Combinatorial Entanglement'"
status: reported
owner: scout-6
updated: 2026-12-12T06:50:00Z
identifiers:
  - "1605.03564"
  - "1605.03564v1"
  - "Lockhart Severini"
  - "Combinatorial Entanglement"
  - "SingletonSubsetSum"
  - "SingletonMatrixSubsetSum"
  - "SubgraphDC"
  - "SubsetPPT"
  - "Crosses and Lassoes"
---

# Target: NP-Completeness of `SingletonSubsetSum`, `SingletonMatrixSubsetSum`, `SubgraphDC`, and `SubsetPPT` (`arXiv:1605.03564v1`)

## Exact Quoted Open Problems

Primary source: Joshua Lockhart and Simone Severini, *Combinatorial Entanglement*, `arXiv:1605.03564v1` (`quant-ph`, May 2016), `main.tex`, Appendix A, lines 1928–2002:

- **`SingletonSubsetSum` (L1928–1932):** Given a set of singleton setups $S$, does there exist a (nonempty) subset $R \subseteq S$ such that $\sum_{t \in R} t$ is complete?
- **`SingletonMatrixSubsetSum` (L1972–1979):** Given a set of singleton matrices $S$ (each having exactly four nonzero entries: two $+1$ and two $-1$ in a rectangular cross or lasso formation), does there exist a (nonempty) subset $R \subseteq S$ such that $\sum_{t \in R} t = M_0$?
- **`SubgraphDC` (L1985–1989):** Given a grid-labelled graph $G_l^{m,n}$, does $G_l^{m,n}$ have a (nonempty) subgraph that satisfies the degree criterion?
- **`SubsetPPT` (L1991–2000):** Given a finite set of pure quantum states $S = \{|\psi\rangle \in \mathbb{C}^m \otimes \mathbb{C}^n\}$, does there exist a (nonempty) subset $R \subseteq S$ such that $\rho_R := \frac{1}{|R|} \sum_{|\psi\rangle \in R} |\psi\rangle\langle\psi|$ satisfies $\rho_R^{\Gamma_A} \ge 0$?
- Closing line (L2001): *"Again, we leave the complexity classification of these decision problems open."*

*(Note: in all four problems, "subset" means nonempty subset, as $R = \emptyset$ would be vacuous / divide by zero in $\rho_R$. Also note we leave Appendix A.1's `Clearability` / `ContributionTableValidity` open for separate follow-up.)*

## Resolution Summary (`PROOF.md`, `verify.py`)

**Theorem 1:** `SingletonSubsetSum`, `SingletonMatrixSubsetSum`, and `SubgraphDC` are **$\mathsf{NP}$-complete** (even restricted to simple square grids $m = n$ containing only diagonal edges and **no criss-cross pairs**, i.e., no two matrices sharing the same $2 \times 2$ support), and `SubsetPPT` is **$\mathsf{NP}$-hard** (and its restriction to uniform mixtures of normalized graph-edge states $|\psi_e\rangle = \frac{1}{\sqrt{2}}(|r_1, c_1\rangle - |r_2, c_2\rangle)$ is **$\mathsf{NP}$-complete**).

**Proof:** A completely self-contained, linear-size ($m = n = 6q + 3t + 1$, $|S| = 14t + 15q - 1$) polynomial-time reduction from **Exact Cover by 3-Sets (`X3C`)** using a single telescoping bilinear bundle identity: for any $k \ge 2$, any $u_1, \dots, u_k \in U$, and fresh private rows $p_1, \dots, p_k$ and columns $q_1, \dots, q_k$, the $5k - 1$ distinct singleton matrices
- $A_a = (e_{u_a} - e_{p_a})(e_{u_a} - e_{q_a})^T$, $B_a = (e_{p_a} - e_0)(e_{u_a} - e_{q_a})^T$, $C_a = (e_{u_a} - e_{p_a})(e_{q_a} - e_0)^T$ ($1 \le a \le k$),
- $E_a = (e_{p_1} - e_{p_a})(e_{q_{a-1}} - e_{q_a})^T$, $F_a = (e_{p_a} - e_0)(e_{q_{a-1}} - e_0)^T$ ($2 \le a \le k$),
- $G = (e_{p_1} - e_0)(e_{q_k} - e_0)^T$,

have pairwise distinct $2 \times 2$ supports (zero duplicates, zero criss-crosses), enforce a single common indicator $y \in \{0, 1\}$ on all $5k - 1$ matrices via degree-2 opposite-sign private cells, and sum on $(\{0\} \cup U)^2$ to $y \sum_{a=1}^k (e_{u_a} - e_0)(e_{u_a} - e_0)^T$. Taking one positive bundle ($k = 3$) per triple $T_j \in \mathcal{T}$ and one negated master bundle ($k = 3q$) for $U$ reduces `X3C` exactly (and Hildebrand–Mancini–Severini's equivalence between PPT and the degree criterion — re-proved in 4 lines via Gershgorin's theorem — gives `SubsetPPT`).

## Gate 1 Novelty Check
See `notes/novelty-gate1.md`. Checked at `2026-12-12T04:00:00Z` UTC: no prior resolution found.
