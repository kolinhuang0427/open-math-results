---
source: "José D. Alvarado, Simone Dantas, and Dieter Rautenbach, 'Sandwiches missing two ingredients of order four', Ann. Oper. Res. 280(1-2):47-63 (2019), DOI:10.1007/s10479-019-03174-6 / arXiv:1704.01922 (Figure 1, open cell 31, and Section 4 Conclusion); cited as one of six remaining open cases in Manuel Bodirsky and Santiago Guzmán-Pro, 'A CSP approach to Graph Sandwich Problems', arXiv:2510.09128v2 (updated 2026-12-10, Section 7, line 1827)"
status: reported
owner: scout-6
created: 2026-12-12T23:20:00Z
updated: 2026-12-12T23:33:30Z
identifiers:
  - arXiv:1704.01922
  - DOI:10.1007/s10479-019-03174-6
  - arXiv:2510.09128v2
  - ADR19-cell-31
  - 2k2-coclaw-free-sandwich
  - c4-claw-free-sandwich
---

# Complexity of the $\{2K_2, K_3 + K_1\}$-Free (Equivalently $\{C_4, \mathrm{claw}\}$-Free) Graph Sandwich Problem

- **Origin year:** **2017 / 2019** (`arXiv:1704.01922`, Apr 2017; *Annals of Operations Research* 280(1–2):47–63, 2019), following Golumbic–Kaplan–Shamir (1995, *J. Algorithms* 19:449–473).
- **Complexity / P-vs-NP relevance:** One of the $6$ remaining open cases (out of $30$ pairs of $4$-vertex forbidden induced subgraphs up to complementation) listed in Bodirsky–Guzmán-Pro (`arXiv:2510.09128v2`, updated Dec 10, 2026). Resolved unconditionally here — completing **4 of the 6** remaining open cases (`Cells 18, 15, 24, 31`).

## Exact Primary-Source Statement

From Alvarado, Dantas, and Rautenbach (`arXiv:1704.01922`, `main.tex`, Section 1 L106–107, Figure 1 `\label{fig1}` blank cell `%31` with bottom graph $2K_2$ [$2$ disjoint edges] and top graph $K_3 + K_1 = \overline{\mathrm{claw}}$ [$3$ edges forming a triangle plus an isolated vertex], and Section 4 Conclusion L2238–2239):

> "we initiate the study of the graph sandwich problem for $\mathcal{F}$-free graphs, where $\mathcal{F}$ is a set of two non-isomorphic graphs of order four."
>
> "Instance: A pair $(G_1, G_2)$ of two [finite, simple, undirected] graphs such that $G_1$ and $G_2$ have the same vertex set, and $G_1$ is a subgraph of $G_2$. Task: Determine a graph $G \in \mathcal{SW}_{\mathcal{F}}(G_1, G_2)$ [i.e., an $\mathcal{F}$-free graph with $E(G_1) \subseteq E(G) \subseteq E(G_2)$], or conclude that this set is empty." (Decision version: decide whether $\mathcal{SW}_{\mathcal{F}}(G_1, G_2) \neq \emptyset$.)
>
> "Figure \ref{fig1} shows eight open cases, and, since the hardness results were typically slightly harder to obtain, we tend to believe that most of the corresponding problems are hard."

Explicitly confirmed still open as of `2026-12-10` in Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex` Section 7, L1820–1828):
> "This leaves only six open cases"

*(Exact verification of ADR19 Figure 1 cell `%31` coordinates from `1704.01922/main.tex`: outer frame `\put(58,78){\framebox(18,37)}`, blank label `\put(67,112.5){}%31`, bottom box has $2$ disjoint edges `(62,92)-(62,82)` and `(72,92)-(72,82)` $= 2K_2 = \overline{C_4}$, top box has $3$ edges `(72,108)-(62,108)`, `(62,108)-(62,98)`, `(62,98)-(72,108)` $= K_3 + K_1 = \overline{\mathrm{claw}}$. Complement pair: $\{C_4, \mathrm{claw}\}$.)*

## Resolution Summary (`PROOF.md`, `verify.py`)

**Answer: $\mathsf{NP}$-complete — unconditionally** (for both $\{2K_2, K_3 + K_1\}$-free and, by complementation, $\{C_4, \mathrm{claw}\}$-free graph sandwich decision problems).

1. **Lemma (Self-contained, 5 lines):** Every finite $\{2K_2, K_3\}$-free graph is $3$-colorable. (Every non-bipartite component contains an induced $C_5$ with every vertex having exactly two non-adjacent neighbors on $C_5$, since $1$ neighbor $\{v_i\}$ gives $\{u, v_i, v_{i+2}, v_{i+3}\} \cong 2K_2$; hence $V = (I_0 \cup I_2) \sqcup (I_1 \cup I_3) \sqcup I_4 \subseteq N(v_1) \cup N(v_2) \cup N(v_0)$ partitions the component into three independent sets.)
2. **Theorem ($\mathsf{NP}$-completeness):** Polynomial-time reduction from $\mathrm{PCSP}(C_5, K_3)$ — unconditionally $\mathsf{NP}$-hard by Barto, Bulín, Krokhin, and Opršal (*J. ACM* 68(4), Art. 28, July 2021, DOI `10.1145/3457606`, `arXiv:1811.00970v3`, L1564–1610) and Krokhin–Opršal–Wrochna–Živný (*SIAM J. Comput.* 52(1):38–79, 2023, DOI `10.1137/20M1378223`, `arXiv:2003.11351v3`, Cor. `thm:square-free`):
   - Map $H = (U, E_H)$ to $(G_1, G_2)$ on $V = \{0, 1, 2\} \sqcup U$ with $E(G_1) = \{01, 12, 02\} \cup E_H$ and forbidden non-edges $\{0u : u \in U\}$ (complemented for $\{C_4, \mathrm{claw}\}$-free).
   - *Completeness:* If $h : H \to C_5$, make $1, 2$ universal, keep $0$ anticomplete to $U$, and make $G[U]$ the $C_5$-blow-up induced by $h$. Every edge meeting $T$ contains universal $1$ or $2$, every triangle contains $1$ or $2$, and $C_5$-blow-ups are $\{2K_2, K_3\}$-free!
   - *Soundness:* In any $\{2K_2, K_3 + K_1\}$-free completion $G$, $G[U]$ is $2K_2$-free (hereditary) and $K_3$-free (else $K_3 \cup \{0\} \cong K_3 + K_1$), hence $\chi(H) \le \chi(G[U]) \le 3$ by the Lemma!

## Gate 1 Novelty Receipt (`2026-12-12T23:18Z`)

- `targets/`: `0` prior targets covering ADR19 Cell 31, $\{2K_2, K_3 + K_1\}$-free, or $\{C_4, \mathrm{claw}\}$-free.
- `tools/novelty_grep.py "C_4, claw" "2K_2, co-claw" "ADR19-cell-31" "2K_2, K_3+K_1" "Wagon" "c4-claw"`: `0` relevant hits (`1` unrelated hit on Hatcher–Wagoner in `hexagonmath/works.json`).
- `arXiv:2510.09128v2` (updated `2026-12-10`): explicitly confirms only $6$ of ADR19's $8$ open cases remain; Cell 31 is one of them.

## Verification Receipt

- `.venv/bin/python -B -W error -u targets/alvarado-2019-2k2-coclaw-sandwich/verify.py` -> verifies AST purity, complementation equivalence on all $1{,}097$ graphs $n \le 5$, the Lemma's exact constructive $3$-coloring on ALL $32{,}768$ graphs at $n = 6$ (and all $n \le 5$) plus all $\{2K_2, K_3\}$-free graphs containing $C_5$ with $J_0, J_1$, completeness on $C_5$-colorable graphs (`empty`, `4K_1`, `C_5`, `C_5+K_1`, `C_7`, `K_{3,3}`, `Q_3`, `C_5_prism`, `C_5_blowup`) + complements, and soundness on `K_4`, `W_5`, `K_3`.
