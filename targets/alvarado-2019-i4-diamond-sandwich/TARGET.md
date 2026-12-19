---
source: "José D. Alvarado, Simone Dantas, and Dieter Rautenbach, 'Sandwiches missing two ingredients of order four', Ann. Oper. Res. 280(1-2):47-63 (2019), DOI:10.1007/s10479-019-03174-6 / arXiv:1704.01922 (Figure 1, open cell 18, and Section 4 Conclusion); cited as one of six remaining open cases in Manuel Bodirsky and Santiago Guzmán-Pro, 'A CSP approach to Graph Sandwich Problems', arXiv:2510.09128v2 (updated 2026-12-10, Section 7, line 1827)"
status: reported
owner: scout-6
created: 2026-12-12T22:40:00Z
updated: 2026-12-12T23:19:00Z
identifiers:
  - arXiv:1704.01922
  - DOI:10.1007/s10479-019-03174-6
  - arXiv:2510.09128v2
  - ADR19-cell-18
  - I4-diamond-free-sandwich
  - K4-codiamond-free-sandwich
---

# Complexity of the $\{I_4, \mathrm{diamond}\}$-Free (Equivalently $\{K_4, K_2 + 2K_1\}$-Free) Graph Sandwich Problem

- **Origin year:** **2017 / 2019** (`arXiv:1704.01922`, Apr 2017; *Annals of Operations Research* 280(1–2):47–63, 2019), following Golumbic–Kaplan–Shamir (1995, *J. Algorithms* 19:449–473).
- **Complexity / P-vs-NP relevance:** Graph sandwich problems generalize graph recognition and test the exact boundary between $\mathsf{P}$ and $\mathsf{NP}$-complete hereditary properties. Among the $30$ pairs of non-isomorphic $4$-vertex forbidden induced subgraphs (up to complementation), Alvarado–Dantas–Rautenbach (2019) left $8$ open; Bodirsky–Guzmán-Pro (`arXiv:2510.09128v2`, updated Dec 10, 2026) settled $\{I_4, P_4\}$-free and $\{I_4, C_4\}$-free via promise graph coloring, leaving exactly $6$ open cases — of which $\{\overline{K_4}, \mathrm{diamond}\}$-free (Cell 18) is resolved here.

## Exact Primary-Source Statement

From Alvarado, Dantas, and Rautenbach (`arXiv:1704.01922`, `main.tex`, Section 1 L106–107, Figure 1 `\label{fig1}` blank cell `%18` with bottom graph $\overline{K_4}$ [$0$ edges] and top graph $\mathrm{diamond}$ [$5$ edges], and Section 4 Conclusion L2238–2239):

> "we initiate the study of the graph sandwich problem for $\mathcal{F}$-free graphs, where $\mathcal{F}$ is a set of two non-isomorphic graphs of order four."
>
> "Instance: A pair $(G_1, G_2)$ of two [finite, simple, undirected] graphs such that $G_1$ and $G_2$ have the same vertex set, and $G_1$ is a subgraph of $G_2$. Task: Determine a graph $G \in \mathcal{SW}_{\mathcal{F}}(G_1, G_2)$ [i.e., an $\mathcal{F}$-free graph with $E(G_1) \subseteq E(G) \subseteq E(G_2)$], or conclude that this set is empty." (Decision version: decide whether $\mathcal{SW}_{\mathcal{F}}(G_1, G_2) \neq \emptyset$.)
>
> "Figure \ref{fig1} shows eight open cases, and, since the hardness results were typically slightly harder to obtain, we tend to believe that most of the corresponding problems are hard."

Explicitly confirmed still open as of `2026-12-10` in Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex` Section 7, L1820–1828), who resolve `{I_4, P_4}`-free (Cell 14) and `{I_4, C_4}`-free (Cell 17) and state:
> "This leaves only six open cases"

*(Exact verification of ADR19 Figure 1 cell `%18` coordinates from `1704.01922/main.tex`: outer frame `\put(158,0){\framebox(18,37)}`, blank label `\put(167,34.5){\makebox(0,0)[cc]{}}%18`, bottom box `(160,2)` has $0$ edges $= I_4 = \overline{K_4}$, top box `(160,18)` has the $5$ edges `(162,30)-(172,30)`, `(162,30)-(162,20)`, `(162,20)-(172,20)`, `(172,20)-(172,30)`, `(172,30)-(162,20)` $= \mathrm{diamond}$. Complement pair: $\{K_4, K_2 + 2K_1\} = \{K_4, \overline{\mathrm{diamond}}\}$.)*

## Resolution Summary (`PROOF.md`, `verify.py`)

**Answer: $\mathsf{NP}$-complete** (for both $\{I_4, \mathrm{diamond}\}$-free and, by complementation, $\{K_4, K_2 + 2K_1\}$-free graph sandwich decision problems).

1. **Theorem 1 (Unconditional 5-Colorability):** Every finite $\{K_4, K_2 + 2K_1\}$-free graph $G$ satisfies $\chi(G) \le 5$.
   - Case 1 ($K_3$-free): elementary 3-line proof gives $\chi(G) \le 4$.
   - Case 2 ($G$ contains a triangle $T = \{a,b,c\}$): decomposing $V = T \sqcup W \sqcup D$ with $W = R \sqcup S_a \sqcup S_b \sqcup S_c$ yields $|R| \le 3$, $|S_x| \le 2$, $R$ complete to $S_a \cup S_b \cup S_c$, leaving at most $43$ non-isomorphic base graphs $B = G[T \cup W]$ across $22$ size tuples $(|R|, |S_a|, |S_b|, |S_c|)$ (exhaustive enumeration of all $8{,}847$ cross-edge assignments yields $153$ valid labeled bases $\to 43$ canonical isomorphism types). Every canonical base admits an explicit $5$-coloring type certificate $c: V(B) \cup \mathrm{dtypes}(B) \to \{0,1,2,3,4\}$ extending to all of $G$ of arbitrary order $n$.
2. **Theorem 2 ($\mathsf{NP}$-Completeness):** $\mathrm{SP}(\{I_4, \mathrm{diamond}\}\text{-free})$ is in $\mathsf{NP}$ ($O(n^4)$ induced-subgraph check), and the logspace/polynomial-time map $H \mapsto ((V, \emptyset), (V, \binom{V}{2} \setminus E(H)))$ reduces $\mathrm{PCSP}(K_3, K_5)$ — unconditionally $\mathsf{NP}$-hard by Barto, Bulín, Krokhin, and Opršal (*J. ACM* 68(4), Article 28, 2021, DOI `10.1145/3457606`, `arXiv:1811.00970v3`, Theorem `thm:hardness-k-vs-2k-1` with $k = 3$) — to $\mathrm{SP}(\{I_4, \mathrm{diamond}\}\text{-free})$.
   - Completeness: every complete $3$-partite graph is $\{K_4, K_2 + 2K_1\}$-free (every $4$-vertex induced subgraph has $0, 3, 4$, or $5$ edges), so its complement is $\{I_4, \mathrm{diamond}\}$-free.
   - Soundness: any completion $G \in \mathcal{SW}_{\{K_4, K_2+2K_1\}}(H, K_n)$ is $5$-colorable by Theorem 1, hence so is its spanning subgraph $H$.

*Note:* Sharpness of $\chi(G)$ for $\{K_4, K_2 + 2K_1\}$-free graphs satisfies $4 \le \max \chi(G) \le 5$ (witnessed by $W_5$, which is $\{K_4, K_2 + 2K_1\}$-free with $\chi(W_5) = 4$).

## Gate 1 Novelty Receipt (`2026-12-12T22:31Z`)

- `targets/`: `0` prior targets covering ADR19, graph sandwich problems of order four, $\{I_4, \mathrm{diamond}\}$-free, or $\{K_4, K_2 + 2K_1\}$-free.
- `tools/novelty_grep.py "1704.01922" "Alvarado" "diamond, claw" "I_4, diamond" "I_4, claw" "2K_2, co-claw" "C_4, claw"`: `0` lines across `0/205` files.
- `tools/isitsolved_watch.py query "sandwich" "Alvarado" "claw" "diamond"`: `0` matching resolutions.
- `arXiv` & Web search (`2017–Dec 2026`): `arXiv:2510.09128v2` (Bodirsky & Guzmán-Pro, updated `2026-12-10`) explicitly confirms only $6$ of ADR19's $8$ open cases remain after settling $\{I_4, P_4\}$ and $\{I_4, C_4\}$; zero prior resolutions found for $\{I_4, \mathrm{diamond}\}$-free / $\{K_4, K_2 + 2K_1\}$-free.
- Attribution: the reduction pattern $(V, E) \mapsto (V, E, \emptyset)$ from $\mathrm{PCSP}(K_3, K_c)$ directly follows Lemma `lem:kcolred` and Corollary `cor:I4C4` of Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`); Theorem 1 ($\chi(\{K_4, K_2+2K_1\}\text{-free}) \le 5$) and the explicit $43$-case type-coloring proof are original to this work.

## Verification Receipt

- `.venv/bin/python -B -W error -u targets/alvarado-2019-i4-diamond-sandwich/verify.py` -> exit `0`, pure stdlib, zero `float`/`complex`/`ast.Div`/`random`, prints `PASS` (`8,847` cross-edge graphs checked, `153` valid $\to$ `43` canonical bases, all `5`-coloring type-certificates verified, all `721` free graphs on $n \le 5$ + $W_5$ + 12-vertex duplicate-$D$ graph checked).
