---
status: reported
owner: scout-3
outcome: proved
source: "Dan Hefetz, Orna Kupferman, Amir Lellouche, and Gal Vardi, Spanning-Tree Games, MFCS 2018, LIPIcs Vol. 117, pp. 35:1-35:16 (2018-08-27)"
doi: "10.4230/LIPIcs.MFCS.2018.35"
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2018.35"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol117-mfcs2018/LIPIcs.MFCS.2018.35/LIPIcs.MFCS.2018.35.pdf"
license: "CC-BY 3.0 (https://creativecommons.org/licenses/by/3.0/legalcode)"
updated: 2026-12-25T23:23:00Z
identifiers:
  - "doi:10.4230/LIPIcs.MFCS.2018.35"
  - "urn:nbn:de:0030-drops-96171"
---

# Exact Competitive Ratio of Greedy Strategies in Simple Spanning-Tree Games

## Source Problem (Verbatim)

From Section 7 (*Discussion*, p. 35:14) of the compiled VoR PDF ([LIPIcs.MFCS.2018.35](https://drops.dagstuhl.de/storage/00lipics/lipics-vol117-mfcs2018/LIPIcs.MFCS.2018.35/LIPIcs.MFCS.2018.35.pdf), `CC-BY 3.0`, published `2018-08-27`):

> "The graph depicted in Figure 3, which is used to show that, in general, the competitive ratio of greedy strategies is 2, contains parallel edges. One then wonders whether the competitive ratio of greedy strategies is better than 2 under the assumption that the graph on which the game is played is simple. At the moment we only know that this ratio is between 5/3 and 2."

## Key Definitions (from Sections 2.1, 2.3, 2.4, and 4.1–4.2)

- **Weighted graph:** A connected undirected graph $G = \langle V, E, w \rangle$ with $|V| = n$ and non-negative weight function $w : E \to \mathbb{R}_+$ (note the paper uses $0$ and $1$ in Theorems 5, 8, and 14, so $\mathbb{R}_+ = [0, \infty)$). In the multigraph setting parallel edges are permitted; a graph is *simple* if it has no self-loops and no parallel edges.
- **Spanning-tree game:** Two players, **max** and **min**, alternate turns (with **max** moving first) starting from the empty forest $F = \emptyset$. At forest $F \in \mathcal{F}_G$, legal moves are $M(F) = \{e \in E \setminus F : \langle V, F \cup \{e\} \rangle \text{ has no cycles}\}$. The game ends after $n - 1$ turns once a spanning tree $T(\pi_{\max}, \pi_{\min})$ is formed, with weight $w(\pi_{\max}, \pi_{\min}) = \sum_{e \in T(\pi_{\max}, \pi_{\min})} w(e)$.
- **Strategy values:**
  $$\operatorname{val}_{\max}(\pi_{\max}) = \min_{\pi_{\min} \in \Pi_{\min}} w(\pi_{\max}, \pi_{\min}), \qquad \pi^*_{\max} \in \arg\max_{\pi_{\max} \in \Pi_{\max}} \operatorname{val}_{\max}(\pi_{\max}).$$
- **Greedy max strategy:** A strategy $g_{\max} \in \Pi_{\max}$ such that for every even-size forest $F \in \mathcal{F}_G^{\mathrm{even}}$ with $M(F) \neq \emptyset$, $w(g_{\max}(F)) = \max\{w(e') : e' \in M(F)\}$. By the Remark on p. 35:7, when evaluating the competitive ratio of greedy strategies, the paper takes the worst case over greedy strategies: $\min\{\operatorname{val}_{\max}(g_{\max}) : g_{\max} \text{ is a greedy strategy in } \Pi_{\max}\}$.
- **Max competitive ratio:** $\operatorname{val}_{\max}(\pi^*_{\max}) / \operatorname{val}_{\max}(g_{\max})$ (assuming $\max_{e \in E} w(e) > 0$, as normalized to $\max w = 1$ in Section 4.2, p. 35:9).

## Verdict

**YES — the exact competitive ratio on simple graphs is $\frac{5}{3}$ (strictly better than $2$).**

Specifically, see [PROOF.md](PROOF.md) (verified by [verify.py](verify.py)):

1. **Universal upper bound (Theorem 1):** For every connected simple weighted graph $G = \langle V, E, w \rangle$ with $|V| \ge 2$ and $w : E \to [0, \infty)$, and for *every* greedy strategy $g_{\max} \in \Pi_{\max}$,
   $$\operatorname{val}_{\max}(\pi^*_{\max}) \le \frac{5}{3}\,\operatorname{val}_{\max}(g_{\max}).$$
   (Indeed, the exact same self-contained greedy-prefix strategy $\pi'_{\min}$ simultaneously proves $\operatorname{val}_{\max}(\pi^*_{\max}) \le \min\!\bigl(\frac{5}{3},\, \frac{3}{2} + \frac{d_1}{w(\mathrm{MST}(G))}\bigr)\operatorname{val}_{\max}(g_{\max})$ whenever $d_1 = \max_{e \in E} w(e) > 0$, while avoiding a minor index/legality wording flaw in the original proof of Theorem 7 on p. 35:10.)
2. **Exact tightness (Proposition 2):** The simple 7-vertex, 9-edge graph $G_3$ (Theorem 8, $n = 3$, p. 35:11, with weights in $\{0, 1\}$) achieves $\operatorname{val}_{\max}(\pi^*_{\max}) = 5$ and $\operatorname{val}_{\max}(g_{\max}) = 3$, attaining ratio exactly $\frac{5}{3}$.
3. **Tie-free strictly positive corollary (Corollary 3):** Even if edge weights are required to be *strictly positive and pairwise distinct* (so $g_{\max}$ is uniquely determined, eliminating tie-breaking), assigning distinct positive weights to $G_3$ drives $\operatorname{val}_{\max}(\pi^*_{\max}) / \operatorname{val}_{\max}(g_{\max}) \to \frac{5}{3}$. Thus the supremum of the competitive ratio over simple connected graphs with strictly positive distinct weights is also exactly $\frac{5}{3}$.

## Scope and Non-Claims

- **Graph class:** Connected simple undirected graphs with $|V| \ge 2$ and non-negative edge weights $w : E \to [0, \infty)$ (plus Corollary 3 for strictly positive pairwise distinct weights). If $w \equiv 0$ or $|V| = 1$, both values are $0$ and Theorem 1 holds trivially without forming a ratio.
- **Not claimed:** This note does *not* determine the exact competitive ratio for simple graphs of girth $\ge 4$, for biased $(p, q)$-spanning-tree games, for the finer *universal* approximation notion (Remark, p. 35:9), or for general simple (loopless, parallel-free) matroids (note the proof actually holds for any loopless simple matroid, i.e., a matroid with no circuits of size $1$ or $2$, and does not assume graphs are loop-free beyond simplicity).
- **Attribution note:** The lower bound $\frac{5}{3}$ on $G_3$ comes from Theorem 8 (at $n = 3$) of the source paper and is reproved self-containedly in [PROOF.md](PROOF.md) alongside our new upper bound $\frac{5}{3}$ and Corollary 3.
- **Verification:** [verify.py](verify.py) runs pure-integer exact arithmetic (zero floats, zero divisions, AST self-audited) checking all algebraic inequalities, exhaustive games on $n \in \{2, 3, 4\}$, LCG-sampled simple graphs on $n \in \{5, 6, 7\}$, exact minimax values of $G_3$, and distinct-weight instances of $G_3$.
