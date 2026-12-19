---
source: "José D. Alvarado, Simone Dantas, and Dieter Rautenbach, 'Sandwiches missing two ingredients of order four', Ann. Oper. Res. 280(1-2):47-63 (2019), DOI:10.1007/s10479-019-03174-6 / arXiv:1704.01922 (Figure 1, open cell 24, and Section 4 Conclusion); cited as one of six remaining open cases in Manuel Bodirsky and Santiago Guzmán-Pro, 'A CSP approach to Graph Sandwich Problems', arXiv:2510.09128v2 (updated 2026-12-10, Section 7, line 1827)"
status: reported
owner: scout-6
created: 2026-12-12T23:05:00Z
updated: 2026-12-12T23:20:30Z
identifiers:
  - arXiv:1704.01922
  - DOI:10.1007/s10479-019-03174-6
  - arXiv:2510.09128v2
  - ADR19-cell-24
  - codiamond-claw-free-sandwich
  - diamond-coclaw-free-sandwich
---

# Complexity of the $\{\overline{\mathrm{diamond}}, \mathrm{claw}\}$-Free (Equivalently $\{\mathrm{diamond}, K_3 + K_1\}$-Free) Graph Sandwich Problem

- **Origin year:** **2017 / 2019** (`arXiv:1704.01922`, Apr 2017; *Annals of Operations Research* 280(1–2):47–63, 2019), following Golumbic–Kaplan–Shamir (1995, *J. Algorithms* 19:449–473).
- **Complexity / P-vs-NP relevance:** One of the $6$ remaining open cases (out of $30$ pairs of $4$-vertex forbidden induced subgraphs up to complementation) listed in Bodirsky–Guzmán-Pro (`arXiv:2510.09128v2`, updated Dec 10, 2026). Resolved **unconditionally** here with a half-page reduction from $3$-colorability of triangle-free graphs (Maffray–Preissmann, *Discrete Math.* 162(1–3):313–317, 1996).

## Exact Primary-Source Statement

From Alvarado, Dantas, and Rautenbach (`arXiv:1704.01922`, `main.tex`, Section 1 L106–107, Figure 1 `\label{fig1}` blank cell `%24` with bottom graph $\overline{\mathrm{diamond}} = K_2 + 2K_1$ [$1$ edge] and top graph $\mathrm{claw} = K_{1,3}$ [$3$ edges], and Section 4 Conclusion L2238–2239):

> "we initiate the study of the graph sandwich problem for $\mathcal{F}$-free graphs, where $\mathcal{F}$ is a set of two non-isomorphic graphs of order four."
>
> "Instance: A pair $(G_1, G_2)$ of two [finite, simple, undirected] graphs such that $G_1$ and $G_2$ have the same vertex set, and $G_1$ is a subgraph of $G_2$. Task: Determine a graph $G \in \mathcal{SW}_{\mathcal{F}}(G_1, G_2)$ [i.e., an $\mathcal{F}$-free graph with $E(G_1) \subseteq E(G) \subseteq E(G_2)$], or conclude that this set is empty." (Decision version: decide whether $\mathcal{SW}_{\mathcal{F}}(G_1, G_2) \neq \emptyset$.)
>
> "Figure \ref{fig1} shows eight open cases, and, since the hardness results were typically slightly harder to obtain, we tend to believe that most of the corresponding problems are hard."

Explicitly confirmed still open as of `2026-12-10` in Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex` Section 7, L1820–1828):
> "This leaves only six open cases"

*(Exact verification of ADR19 Figure 1 cell `%24` coordinates from `1704.01922/main.tex`: outer frame `\put(98,39){\framebox(18,37)}`, blank label `\put(107,73.5){}%24`, bottom box `(100,41)` has $1$ edge `(102,53)-(112,53)` $= K_2 + 2K_1 = \overline{\mathrm{diamond}}$, top box `(100,57)` has $3$ edges `(112,59)-(102,59)`, `(102,59)-(112,69)`, `(102,69)-(102,59)` $= K_{1,3} = \mathrm{claw}$. Complement pair: $\{\mathrm{diamond}, \overline{\mathrm{claw}}\} = \{\mathrm{diamond}, K_3 + K_1\}$.)*

## Resolution Summary (`PROOF.md`, `verify.py`)

**Answer: $\mathsf{NP}$-complete — unconditionally** (for both $\{\overline{\mathrm{diamond}}, \mathrm{claw}\}$-free and, by complementation, $\{\mathrm{diamond}, K_3 + K_1\}$-free graph sandwich decision problems). Zero reliance on `2026` preprints or even `BBKO21`.

- **Reduction from $3$-Colorability of Triangle-Free Graphs** (Maffray–Preissmann, *Discrete Math.* 162(1–3):313–317, 1996): given a finite simple $K_3$-free graph $H = (U, E_H)$, add $6$ vertices $T \sqcup Z = \{0,1,2\} \sqcup \{z_0, z_1, z_2\}$ with required edges $E(G_1) = \{01, 12, 02\} \cup \{0 z_0, 1 z_1, 2 z_2\} \cup E_H$ and forbidden non-edges $\{z_i j : i \neq j\} \cup \{z_i u : i \in \{0,1,2\},\, u \in U\}$ (complemented for $\{\overline{\mathrm{diamond}}, \mathrm{claw}\}$-free).
- **Completeness:** If $H$ is $3$-colorable via $\phi : U \to \{0,1,2\}$, adding $\{u \phi(u) : u \in U\}$ yields a graph in which $T = \{0,1,2\}$ is the **unique** triangle (hence $\mathrm{diamond}$-free) and every vertex outside $T$ has a neighbor in $T$ (hence $(K_3 + K_1)$-free).
- **Soundness:** In any $\{\mathrm{diamond}, K_3 + K_1\}$-free completion $G$, $G$ contains $T$ and is non-complete ($z_0 1 \notin E(G)$), so $G$ is $K_4$-free (3-line maximal-clique proof). Hence every $u \in U$ has exactly one neighbor $\phi(u) \in T$ ($0 \implies K_3+K_1$; $2 \implies \mathrm{diamond}$; $3 \implies K_4$). For every edge $uv \in E_H$, if $\phi(u) = \phi(v) = i$, choosing $j \in T \setminus \{i\}$ makes $\{i, u, v, z_j\}$ induce $K_3 + K_1$ — contradiction! Thus $\phi$ is a proper $3$-coloring of $H$.

## Gate 1 Novelty Receipt (`2026-12-12T22:59Z`)

- `targets/`: `0` prior targets covering ADR19 Cell 24, $\{\overline{\mathrm{diamond}}, \mathrm{claw}\}$-free, or $\{\mathrm{diamond}, K_3 + K_1\}$-free.
- `tools/novelty_grep.py "I_4, claw" "K_4, K_3+K_1" "co-diamond, claw" "diamond, co-claw" "ADR19-cell-15" "ADR19-cell-24"`: `0` lines across `0/211` files.
- `tools/isitsolved_watch.py query "sandwich" "Alvarado" "claw" "diamond"`: `0` matching resolutions.
- `arXiv:2510.09128v2` (updated `2026-12-10`): explicitly confirms only $6$ of ADR19's $8$ open cases remain; Cell 24 is one of them.

## Verification Receipt

- `.venv/bin/python -B -W error -u targets/alvarado-2019-codiamond-claw-sandwich/verify.py` -> verifies AST purity, complementation equivalence on all $1{,}097$ graphs $n \le 5$, exact soundness across ALL $64$ neighborhood signatures on $B = T \sqcup Z$ (showing only $3$ feasible $U$-types survive — exact singletons in $T$ — and no two identical types admit an edge!), completeness across $K_3$-free $3$-colorable graphs (`empty`, `4K_1`, `C_5`, `C_5+K_1`, `C_7`, `K_{3,3}`, `Q_3`, `Petersen`) plus complements, and NO-instance unsatisfiability on `Grötzsch` / `W_5` / `K_4`.
