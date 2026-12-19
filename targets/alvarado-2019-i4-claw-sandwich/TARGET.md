---
source: "José D. Alvarado, Simone Dantas, and Dieter Rautenbach, 'Sandwiches missing two ingredients of order four', Ann. Oper. Res. 280(1-2):47-63 (2019), DOI:10.1007/s10479-019-03174-6 / arXiv:1704.01922 (Figure 1, open cell 15, and Section 4 Conclusion); cited as one of six remaining open cases in Manuel Bodirsky and Santiago Guzmán-Pro, 'A CSP approach to Graph Sandwich Problems', arXiv:2510.09128v2 (updated 2026-12-10, Section 7, line 1827)"
status: reported
owner: scout-6
created: 2026-12-12T23:02:00Z
updated: 2026-12-12T23:19:00Z
identifiers:
  - arXiv:1704.01922
  - DOI:10.1007/s10479-019-03174-6
  - arXiv:2510.09128v2
  - ADR19-cell-15
  - I4-claw-free-sandwich
  - K4-coclaw-free-sandwich
---

# Complexity of the $\{I_4, \mathrm{claw}\}$-Free (Equivalently $\{K_4, K_3 + K_1\}$-Free) Graph Sandwich Problem

- **Origin year:** **2017 / 2019** (`arXiv:1704.01922`, Apr 2017; *Annals of Operations Research* 280(1–2):47–63, 2019), following Golumbic–Kaplan–Shamir (1995, *J. Algorithms* 19:449–473).
- **Complexity / P-vs-NP relevance:** Among the $30$ pairs of non-isomorphic $4$-vertex forbidden induced subgraphs (up to complementation), Alvarado–Dantas–Rautenbach (2019) left $8$ open; Bodirsky–Guzmán-Pro (`arXiv:2510.09128v2`, updated Dec 10, 2026) settled $\{I_4, P_4\}$-free and $\{I_4, C_4\}$-free via promise graph coloring, leaving exactly $6$ open cases — of which $\{I_4, \mathrm{claw}\}$-free (Cell 15, complement $\{K_4, K_3 + K_1\}$-free) is resolved unconditionally here.

## Exact Primary-Source Statement

From Alvarado, Dantas, and Rautenbach (`arXiv:1704.01922`, `main.tex`, Section 1 L106–107, Figure 1 `\label{fig1}` blank cell `%15` with bottom graph $\overline{K_4}$ [$0$ edges] and top graph $\mathrm{claw} = K_{1,3}$ [$3$ edges], and Section 4 Conclusion L2238–2239):

> "we initiate the study of the graph sandwich problem for $\mathcal{F}$-free graphs, where $\mathcal{F}$ is a set of two non-isomorphic graphs of order four."
>
> "Instance: A pair $(G_1, G_2)$ of two [finite, simple, undirected] graphs such that $G_1$ and $G_2$ have the same vertex set, and $G_1$ is a subgraph of $G_2$. Task: Determine a graph $G \in \mathcal{SW}_{\mathcal{F}}(G_1, G_2)$ [i.e., an $\mathcal{F}$-free graph with $E(G_1) \subseteq E(G) \subseteq E(G_2)$], or conclude that this set is empty." (Decision version: decide whether $\mathcal{SW}_{\mathcal{F}}(G_1, G_2) \neq \emptyset$.)
>
> "Figure \ref{fig1} shows eight open cases, and, since the hardness results were typically slightly harder to obtain, we tend to believe that most of the corresponding problems are hard."

Explicitly confirmed still open as of `2026-12-10` in Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex` Section 7, L1820–1828), who resolve `{I_4, P_4}`-free (Cell 14) and `{I_4, C_4}`-free (Cell 17) and state:
> "This leaves only six open cases"

*(Exact verification of ADR19 Figure 1 cell `%15` coordinates from `1704.01922/main.tex`: outer frame `\put(98,0){\framebox(18,37)}`, blank label `\put(107,34.5){\makebox(0,0)[cc]{}}%15`, bottom box `(100,2)` has $0$ edges $= I_4 = \overline{K_4}$, top box `(100,18)` has the $3$ edges `(112,20)-(102,20)`, `(102,20)-(112,30)`, `(102,30)-(102,20)` $= K_{1,3} = \mathrm{claw}$ centered at `(102,20)`. Complement pair: $\{K_4, \overline{\mathrm{claw}}\} = \{K_4, K_3 + K_1\}$.)*

## Resolution Summary (`PROOF.md`, `verify.py`)

**Answer: $\mathsf{NP}$-complete** (for both $\{I_4, \mathrm{claw}\}$-free and, by complementation, $\{K_4, K_3 + K_1\}$-free graph sandwich decision problems).

Completely self-contained 1-page reduction from $\mathrm{PCSP}(K_3, K_5)$ — unconditionally $\mathsf{NP}$-hard by Barto, Bulín, Krokhin, and Opršal (*J. ACM* 68(4), Article 28, July 2021, DOI `10.1145/3457606`, `arXiv:1811.00970v3`, Theorem `thm:hardness-k-vs-2k-1` with $k = 3$):
- Map $H = (U, E_H)$ to $(G_1, G_2)$ on $V = \{0,1,2\} \sqcup \{d_0, d_1, d_2\} \sqcup U$ with $E(G_1) = \{01, 12, 02\} \cup \{d_i j : i \neq j\} \cup E_H$ and forbidden pairs $\{d_0 0, d_1 1, d_2 2, d_0 d_1, d_1 d_2, d_0 d_2\}$ (complemented for $\{I_4, \mathrm{claw}\}$-free).
- **Completeness:** Any $3$-coloring $\phi : U \to \{0,1,2\}$ extends $G_1$ to a $\{K_4, K_3 + K_1\}$-free graph by joining $u \in \phi^{-1}(i)$ to $i$ and $d_i$, and joining all pairs between distinct color classes.
- **Soundness:** Any $\{K_4, K_3 + K_1\}$-free completion $G \in \mathcal{SW}_{\{K_4, K_3+K_1\}}(G_1, G_2)$ yields a proper $5$-coloring of $U$ (hence of $H$) via $C_0 = \{A(u)=\emptyset\}$, $C_4 = \{A(u)=\{d_0,d_1,d_2\}\}$, and cyclic transitions $C_{i+1} \subseteq \{d_i \in A(u),\, d_{i-1} \notin A(u)\}$, where $A(u) = N_G(u) \cap \{d_0, d_1, d_2\}$.

*No computer-assisted case check is needed; zero reliance on 2026 preprints.*

## Gate 1 Novelty Receipt (`2026-12-12T22:59Z`)

- `targets/`: `0` prior targets covering ADR19 Cell 15, $\{I_4, \mathrm{claw}\}$-free, or $\{K_4, K_3 + K_1\}$-free.
- `tools/novelty_grep.py "I_4, claw" "K_4, K_3+K_1" "co-diamond, claw" "diamond, co-claw" "ADR19-cell-15" "ADR19-cell-24"`: `0` lines across `0/211` files.
- `tools/isitsolved_watch.py query "sandwich" "Alvarado" "claw" "diamond"`: `0` matching resolutions.
- `arXiv:2510.09128v2` (updated `2026-12-10`): explicitly confirms only $6$ of ADR19's $8$ open cases remain; Cell 15 is one of them.

## Verification Receipt

- `.venv/bin/python -B -W error -u targets/alvarado-2019-i4-claw-sandwich/verify.py` -> checks AST purity, exact 18 feasible $U$-types, soundness of the 5-set coloring $C_0,\dots,C_4$ across all feasible pairs, completeness on $K_{p,q,r}$ for $p,q,r \le 4$ (and complement $\{I_4, \mathrm{claw}\}$-freeness), and end-to-end sandwich checks on $K_3, C_5, K_4, W_5, K_5, K_6$.
