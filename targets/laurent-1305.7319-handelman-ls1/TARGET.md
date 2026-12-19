---
id: laurent-1305.7319-handelman-ls1
source: arXiv:1305.7319v2 (math.OC, math.CO) — Monique Laurent & Zhao Sun, "Handelman's hierarchy for the maximum stable set problem" (9 Oct 2013; §5.2 L1658 & §6 L1715)
title: "Exact level-3 equivalence p_han^(3)(G,w) = sa^(3)(G,w) = ls^(1)(G,w) = oh(G,w), SA^(3)(G) = N(FR(G)) = OH(G), sharpness at t=4, and tw(G) <= 2 => rk(G,w) <= 3"
status: reported
origin: swarm-scout-2
---

# Target: Exact Link Between Handelman's Hierarchy and Lovász–Schrijver's Hierarchy at Level 3 (`arXiv:1305.7319v2` §5.2 L1658)

## Primary Source Statement (verbatim from `tools/.arxiv_cache/eprint/1305.7319/*.tex`)
- §5.2, lines 1655–1658:
  > *"We did some computational tests for the graphs $K_4$, $W_5$ and $G_k$ ($k=2,3,4,5$) with different weight functions; in all cases we observe that both bounds coincide, i.e., $\mathrm{ls}^{(1)}(G,w) = p_{\mathrm{han}}^{(3)}(G,w)$ holds. Understanding the exact link between the two hierarchies of Handelman and of Lovász-Schrijver is an interesting open question."*
- §5.1, lines 1593–1599:
  > $\mathrm{sa}^{(t)}(G,w) = \min\{\lambda : \lambda - w^T x \in H_t + \langle x_i x_j : ij \in E \rangle_t + \mathcal{I}\}$, satisfying $\mathrm{sa}^{(t)}(G,w) \le p_{\mathrm{han}}^{(t)}(G,w)$.
- §3, lines 616–627:
  > Condition `(\ref{wedge0})`: $w_{ij} \ge \min\{w_i, w_j\}$ for all $ij \in E$; stronger condition `(\ref{wedge1})`: $w_{ij} \ge \max\{w_i, w_j\}$ for all $ij \in E$.
- §6, line 1715 (related open question, partially resolved here for $\mathrm{tw}(G) \le 2$):
  > *"Another interesting open question is whether the Handelman rank is upper bounded in terms [of] the tree-width of the graph."*

## Exact Resolution (`PROOF.md`)
We give a completely self-contained proof establishing the exact four-way equivalence at order $t = 3$ for **every** finite simple graph $G = (V, E)$, **every** node weights $w \in \mathbb{R}_+^V$, and **every** edge weights satisfying the weakest condition `(\ref{wedge0})` ($w_{ij} \ge \min\{w_i, w_j\}$):
1. **Theorem 1 (Metric Shrinking Lemma):** Closed-form `clip_d` operation on the metric polytope $\mathrm{MET}_{n+1}$ reducing any pair $y_{ab} > 0$ to $0$ while setting $y'_a = y_a - y_{ab}$, preserving $y'_k = y_k$ ($k \ne a$) and $y'_{ij} = y_{ij}$ ($i, j \ne a$), and satisfying $y'_{ak} \le y_{ak}$ for all $k \notin \{a, b\}$.
2. **Theorem 2 (Exact Level-3 Equivalence):** For every finite simple graph $G$, every $w \in \mathbb{R}^V$, and every edge weights $w_{ij} \ge \max\{0, \min\{w_i, w_j\}\}$ (in particular all `(\ref{wedge0})` weights for $w \in \mathbb{R}_+^V$),
   $$p_{\mathrm{han}}^{(3)}(G, w) = \mathrm{sa}^{(3)}(G, w) = \mathrm{ls}^{(1)}(G, w) = \max_{x \in \mathrm{OH}(G)} w^T x.$$
   Moreover, the three polytopes coincide identically:
   $$\mathrm{SA}^{(3)}(G) = N(\mathrm{FR}(G)) = \mathrm{OH}(G),$$
   where $\mathrm{OH}(G) := \{x \in [0, 1]^V : x_i + x_j \le 1\ \forall ij \in E,\ \sum_{i \in C} x_i \le (|C|-1)/2\ \forall \text{ odd cycle } C \subseteq G\}$ is the odd-cycle polytope.
   (Proved self-containedly via our 8-line Barahona-type single-edge metric-extension lemma + 3-line Lovász–Schrijver odd-cycle bound + Theorem 1.)
3. **Corollary (Treewidth $\le 2$ Weighted Handelman Rank):** Every graph $G$ with $\mathrm{tw}(G) \le 2$ (series-parallel / $K_4$-minor-free) satisfies $\mathrm{rk}(G, w) \le 3$ for every $w \in \mathbb{R}_+^V$ and every `(\ref{wedge0})` edge weighting (since $\mathrm{OH}(G) = \mathrm{ST}(G)$).
4. **Theorem 3 (Sharpness / Exact Boundary at $t = 4$ and for Hypergraphs):**
   - For $t = 4$, the equality $p_{\mathrm{han}}^{(t)}(G, w) = \mathrm{sa}^{(t)}(G, w)$ **fails** under `(\ref{wedge0})`: on the 6-vertex graph $G = K_5 + p(2)$ ($0\text{--}4$ forming $K_5$, vertex $5$ adjacent to $0, 1$) with $w = (1, 1, 1, 1, 1, 1/4)$ and $w_{ij} = \min\{w_i, w_j\}$,
     $$p_{\mathrm{han}}^{(4)}(G, w) = \frac{11}{8} = 1.375 > \frac{43}{32} = 1.34375 = \mathrm{sa}^{(4)}(G, w).$$
   - For mixed 2/3-uniform hypergraphs, $p_{\mathrm{han}}^{(3)}(H, w) = \mathrm{sa}^{(3)}(H, w)$ **fails** even under `(\ref{wedge1})` and unit weights $w = \mathbf{1}$: on $H_2 = \{\{0,1\}, \{0,2,3\}, \{1,2,3\}\}$, $p_{\mathrm{han}}^{(3)}(H_2, \mathbf{1}) = 7/3 > 2 = \mathrm{sa}^{(3)}(H_2, \mathbf{1})$.

## What Is Not Established Here
- General $t \ge 4$: whether $p_{\mathrm{han}}^{(t)}(G, w) = \mathrm{sa}^{(t)}(G, w)$ holds for all graphs under the stronger condition `(\ref{wedge1})` ($w_{ij} \ge \max\{w_i, w_j\}$) or for unweighted $w = \mathbf{1}$.
- General treewidth bound (`1305.7319v2` §6 L1715) for $\mathrm{tw}(G) \ge 3$ (note that if $p_{\mathrm{han}}^{(t)}(G, w) = \mathrm{sa}^{(t)}(G, w)$ holds for graphs under `(\ref{wedge1})`, then the junction-tree theorem $\mathrm{SA}^{(k+1)}(G) = \mathrm{ST}(G)$ for $\mathrm{tw}(G) \le k$ immediately implies $\mathrm{rk}(G, w) \le \mathrm{tw}(G) + 1$).
- Exact relation between $N^r(\mathrm{FR}(G))$ and $p_{\mathrm{han}}^{(r+2)}(G, w)$ for $r \ge 2$ (beyond `arXiv:1305.7319v2` §5.2's shift-by-2 observation).
