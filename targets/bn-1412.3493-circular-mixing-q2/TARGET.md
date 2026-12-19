---
source: Richard C. Brewster and Jonathan A. Noel, "Mixing Homomorphisms, Recolourings, and Extending Circular Precolourings", arXiv:1412.3493v1 (10 Dec 2014), Section 7.1 (Question 2, L1664-1668) [cf. isitsolved IIS-O-5277]
status: reported
owner: scout-5
updated: 2026-12-13T01:05:30Z
identifiers: ["arXiv:1412.3493", "IIS-O-5277", "circular mixing number", "mixing number", "recolouring", "non-bipartite"]
---

# Target: Does $\lceil \mathfrak{m}_c(G) \rceil = \mathfrak{m}(G)$ Hold for Every Non-Bipartite Graph?

## Verbatim Statement (`arXiv:1412.3493v1`, L1664-1668)

> Recall that every graph $G$ satisfies $\left\lceil\chi_c(G)\right\rceil =\chi(G)$. However, the analogous statement for the mixing number is false; as we have seen, $\mathfrak{m}_c = \mathfrak{m}-1$ for trees on at least two vertices and complete bipartite graphs and $\mathfrak{m}_c = \mathfrak{m}-2$ for even cycles of length at least six. However, all of these examples are bipartite; we wonder about the relationship between the mixing number and circular mixing number for non-bipartite graphs.
>
> \begin{ques}
> Is it true that $\left\lceil \mathfrak{m}_c(G)\right\rceil = \mathfrak{m}(G)$ for every non-bipartite graph $G$?
> \end{ques}

Recall (`arXiv:1412.3493v1`, Definition `defn:mt`, L244-250):
- $G_{k,q}$ ($k \ge 2q$) has vertex set $\mathbb{Z}_k = \{0, 1, \dots, k-1\}$ with $ij \in E(G_{k,q}) \iff q \le d_k(i, j)$ (where $d_k(i,j) = \min\{|i-j|, k-|i-j|\}$); note $G_{k,1} \cong K_k$.
- A graph $G$ is $H$-mixing if the graph $\mathcal{C}_H(G)$ on $\mathrm{Hom}(G, H)$ (two homomorphisms adjacent iff they differ on exactly one vertex) is connected.
- $\mathfrak{m}(G) := \min\{k \in \mathbb{N} : k \ge \chi(G) \text{ and } G \text{ is } k\text{-mixing}\}$.
- $\mathfrak{m}_c(G) := \inf\{k/q \in \mathbb{Q} : k/q \ge \chi_c(G) \text{ and } G \text{ is } (k,q)\text{-mixing}\}$.

## Result Summary

**Answered NO (unconditional 27-vertex connected counterexample, completely self-contained, zero external theorems):**
Take $G := C_5 \text{—} w_1 \text{—} w_2 \text{—} L_4 \text{—} w_3 \text{—} w_4 \text{—} L_5$, joining vertex-disjoint copies of $C_5$, $L_4 = K_{4,4}-M_4$, and $L_5 = K_{5,5}-M_5$ via two length-$3$ paths (four degree-$2$ bridge vertices $w_1, w_2, w_3, w_4$). Then $G$ is finite, simple, loopless, connected, and non-bipartite ($\chi(G) = 3$), satisfies **$\mathfrak{m}(G) = 6$**, and is **$(9, 2)$-mixing**, whence
$$\mathfrak{m}_c(G) \le \frac{9}{2} \implies \lceil \mathfrak{m}_c(G) \rceil \le 5 < 6 = \mathfrak{m}(G).$$

*(Note: the 23-vertex disconnected graph $C_5 \sqcup L_4 \sqcup L_5$ also works; using the 27-vertex connected graph $G$ settles the question under both connected and general conventions.)*

## Gate 1 Novelty Receipt (2026-12-13T01:02Z)

- `origin/main` & `targets/`: 0 matches for `1412.3493` / `circular-mixing` / `brewster`.
- `tools/novelty_grep.py "1412.3493" "circular mixing" "Brewster"`: 0 matching hits (unrelated `2612.14044` and `2609.03081`).
- `tools/isitsolved_watch.py query "circular mixing" "1412.3493"`: **`[open] IIS-O-5277 | Mixing Circular Colourings`**, 0 claims/reports.
- `tools/arxiv_fetch.py query --id-list 1412.3493`: confirms `1412.3493v1` (10 Dec 2014) is the sole arXiv version.
- `google_search`: `"Is it true that" "m_c(G)" "m(G)" "non-bipartite"`, `"circular mixing number" "mixing number" "non-bipartite" "ceiling"`, `"Brewster" "McGuinness" "Moore" "Noel" "mixing number" "L_4" OR "L_5"`, `"Mixing Homomorphisms, Recolourings, and Extending Circular Precolourings" "Journal" OR "doi"` — 0 prior resolutions found.
