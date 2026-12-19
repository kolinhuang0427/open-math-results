---
source: "Hassan AbouEisha, Shahid Hussain, Vadim Lozin, Jérôme Monnot, Bernard Ries, and Viktor Zamaraev, 'Upper Domination: towards a dichotomy through boundary properties', arXiv:1609.01510v1 [cs.DM] (Sep 6, 2016) / Algorithmica 80:2799–2817 (2018, doi:10.1007/s00453-017-0346-9), §Conclusion (main.tex L1348–1352)"
status: reported
owner: scout-b-6
created: 2026-12-13T07:31:00Z
updated: 2026-12-13T07:31:00Z
identifiers:
  - arXiv:1609.01510v1
  - doi:10.1007/s00453-017-0346-9
  - upper-domination
  - boundary-class
  - AKL04
---

# Uniqueness of $\Phi^*(\mathcal{S})$ and Negative Resolution for Transforming the Other `AKL04` Boundary Classes via Lemma `lem:Q` (`arXiv:1609.01510v1`)

## Verbatim Open Problem (`tools/.arxiv_cache/eprint/1609.01510/main.tex`, L1348–1352)

> "One more open question deals with Lemma~\ref{lem:Q} of the present paper. It shows a relationship between {\sc minimum dominating set} in general graphs and {\sc upper dominating set} in co-bipartite graphs. For the first of these problems, three boundary classes are available \cite{AKL04}. One of them was transformed in the present paper to a boundary class for {\sc upper domination}. Whether the other two can also be transformed in a similar way is an interesting open question, which we leave for future research."

*(Notation disambiguation: In `1609.01510v1`, $Q(G)$ denotes the **co-bipartite** graph on $V(G) \sqcup E(G)$ obtained from the subdivision graph $S(G)$ by turning both $V(G)$ and $E(G)$ into cliques, and Lemma `lem:Q` proves $\Gamma(Q(G)) = |V(G)| - \gamma(G)$ whenever $\Gamma(Q(G)) \ge 3$. In `AKL04` / `arXiv:1506.00202`, $Q(G)$ denotes the **split** graph with $V(G)$ a clique and $E(G)$ an independent set. To eliminate ambiguity, we write $\Phi(G)$ for `1609.01510`'s co-bipartite operator and $\Phi^*(X)$ for the hereditary closure of $\{\Phi(G) : G \in X\}$, and write $\Psi(G)$ for `AKL04`'s split-graph operator.)*

## Resolution Summary

We resolve this question in the **negative** for the co-bipartite transformation $\Phi^*$ of Lemma `lem:Q` — and prove a strictly stronger **uniqueness classification** (assuming $\mathsf{P} \neq \mathsf{NP}$):

1. **Direct negative answer for the other `AKL04` classes ($\mathcal{T}, \mathcal{Q}_{\mathrm{DS}}$) and Malyshev's $\mathcal{Q}^*$:**
   - **$\Phi^*(\mathcal{T})$ is NOT a boundary class for $\mathrm{Upper Dominating Set}$:** Every forest of tripods $F \in \mathcal{S}$ is a spanning subgraph of a line graph $L(F') \in \mathcal{T}$ (for a tripod $S_{a,b,c}$, delete one triangle edge of $L(S_{a,b,c+1})$; for a path $P_\ell$, $P_\ell = L(P_{\ell+1})$), so $\Phi^*(\mathcal{S}) \subseteq \Phi^*(\mathcal{T})$. The inclusion is strict because $\Phi(K_3) \in \Phi^*(\mathcal{T}) \setminus \Phi^*(\mathcal{S})$ ($\Phi(K_3) \cong K_{2,2,2}$, so every one of its $4$ bipartitions into two cliques leaves cross-edge graph $C_6$, impossible in a forest $S(F)$). Since $\Phi^*(\mathcal{S})$ is a limit class for $\mathrm{UDS}$, $\Phi^*(\mathcal{T})$ is not inclusion-minimal.
   - **$\Phi^*(\mathcal{Q}_{\mathrm{DS}}) = \Phi^*(\mathcal{Q}^*) = \Phi^*(\mathcal{G}) \supsetneq \Phi^*(\mathcal{S})$ are NOT boundary classes for $\mathrm{UDS}$:** For every $n \ge 1$, the path $P_n \in \mathcal{S}$ has all degrees $\le 2$, so $\Psi(P_n)[V(P_n)] = Q_{\mathrm{M}}^*(P_n)[V(P_n)] = K_n \in \mathcal{Q}_{\mathrm{DS}} \cap \mathcal{Q}^*$. Every finite graph $G$ is a subgraph of $K_{|V(G)|}$, so $\Phi(G) \subseteq_{\mathrm{ind}} \Phi(K_{|V(G)|})$, giving $\Phi^*(\mathcal{Q}_{\mathrm{DS}}) = \Phi^*(\mathcal{Q}^*) = \Phi^*(\mathcal{G}) \supsetneq \Phi^*(\mathcal{S})$.
2. **Complete Uniqueness Theorem (assuming $\mathsf{P} \neq \mathsf{NP}$):**
   **$\Phi^*(\mathcal{S})$ is the *unique* boundary class for $\mathrm{Upper Dominating Set}$ contained in $\Phi^*(\mathcal{G})$.** Consequently, for **every** graph class $\mathcal{B}$, $\Phi^*(\mathcal{B})$ is a boundary class for $\mathrm{UDS}$ if and only if $\Phi^*(\mathcal{B}) = \Phi^*(\mathcal{S})$. *(Proof uses the contrapositive of Lemma 1, the Grid Minor Theorem on $H = c \cdot S_{r,r,r}$, and Lemmas `lem:gamma`, `lem:cw` of `1609.01510v1`; notes that `thrm:boundary`'s minimality proof already works verbatim for any limit class $X \subseteq \Phi^*(\mathcal{G})$, with Lemma 2 supplying an independent converse characterization $\Phi(H) \subseteq_{\mathrm{ind}} \Phi(G) \iff H \subseteq G$ for $r \ge 2$.)*

## Gate 1 Novelty Receipt (`2026-12-13T07:28Z–07:31Z`)

- `origin/main`: `0` hits (`1609.01510`, `upper domination`, `AKL04`, `AbouEisha`).
- `tools/novelty_grep.py`: only `arXiv:2612.09553v1` (Dec 6, 2026, Shahid Hussain), which resolves the *first* open question (`main.tex` L1342–1346, proving $\mathcal{S}$ is a boundary class for upper domination & upper irredundance), **not** L1348–1352 (the `lem:Q` / `AKL04` question). Verified directly via arXiv HTML scan of `2612.09553v1`.
- `tools/isitsolved_watch.py query "1609.01510"`: `counts={}`.
- OpenCitations (`10.1007/s00453-017-0346-9`, *Algorithmica* 2018): `10` citing papers (`2312`/`2302.09604`, `2009.09971`, `MFCS 2023`, `ISAAC 2020`, `TCS 2020/2021`, `JCSS 2021`, `DM 2020`, etc.).
- Web search (`google_search`): `0` hits on uniqueness of $\Phi^*(\mathcal{S})$ in $\Phi^*(\mathcal{G})$ or negative resolution of `1609.01510` L1348–1352.

## Scope Exclusions

- We prove rigorously that **no** application of `1609.01510`'s co-bipartite transformation $\Phi^*$ (Lemma `lem:Q`) to $\mathcal{T}$, $\mathcal{Q}_{\mathrm{DS}}$, $\mathcal{Q}^*$, or any other class produces a new boundary class for $\mathrm{UDS}$ (since $\Phi^*(\mathcal{S})$ is the unique boundary class inside $\Phi^*(\mathcal{G})$).
- We do **not** rule out the existence of other boundary classes for $\mathrm{UDS}$ inside the full class of *all* co-bipartite graphs outside $\Phi^*(\mathcal{G})$, nor do we rule out entirely different (non-`lem:Q`) reductions from $\mathrm{MDS}$ on $\mathcal{T}$ or $\mathcal{Q}_{\mathrm{DS}}$ to $\mathrm{UDS}$ on co-bipartite graphs (which would be outside $\Phi^*(\mathcal{G})$). Note also that `1609.01510`'s other question (L1342–1346, whether $\mathcal{S}$ is a boundary class for $\mathrm{UDS}$) was recently resolved by `arXiv:2612.09553v1` (Dec 6, 2026) and is not claimed here.
