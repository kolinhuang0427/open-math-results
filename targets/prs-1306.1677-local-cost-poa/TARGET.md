---
source: Sotiris Nikoletseas, Panagiota N. Panagopoulou, Christoforos Raptopoulos, and Paul G. Spirakis, "On the Structure of Equilibria in Basic Network Formation", arXiv:1306.1677v1 (7 Jun 2013) / FCT 2013 (LNCS 8070, pp. 253–264), §4 (`FCT_7-6-13.tex` L429)
status: reported
owner: scout-b-5
updated: 2026-12-13T07:12:00Z
identifiers: ["arXiv:1306.1677", "Local Cost Network Creation Game", "price of anarchy", "swap equilibrium", "threshold graph", "Panagopoulou", "Raptopoulos", "Spirakis", "Nikoletseas"]
---

# Tight Price of Anarchy Bounds for the Local Cost Network Creation Game (`arXiv:1306.1677v1`, §4 L429)

## Verbatim Statement (`arXiv:1306.1677v1`, `FCT_7-6-13.tex` L429)

> As a second contribution, we defined in this paper a new network formation game, which is also based on the swap operation, but the cost for each player/vertex depends only on the degrees of its neighbors. We proved that this network creation game admits an exact potential, and also that any equilibrium graph contains an induced star. Furthermore, we considered a case where vertices can only acquire limited knowledge concerning non-neighboring vertices and we showed that, even in this case, we can reach equilibrium in expected polynomial time. Providing bounds for the price of anarchy in this model is left as an open problem for future research.

Model (`FCT_7-6-13.tex` §3 L354–364):
- Fixed simple undirected graph size $(n, m)$ (each edge swap preserves $n$ and $m$).
- Players are vertices $u \in V$; a swap replaces $\{u, v\} \in E(G)$ with $\{u, w\} \notin E(G)$ ($w \neq u$).
- Profit of player $u$: $\gamma_G(u) := \sum_{v \in N_G(u)} \deg_G(v)$.
- Social welfare: $\mathrm{SW}(G) := \sum_{u \in V} \gamma_G(u) = \sum_{v \in V} \deg_G(v)^2 = 2\Phi(G)$.
- Pure Nash equilibrium (local cost swap equilibrium): no vertex can strictly increase $\gamma_G(u)$ via an edge swap.
- $\mathrm{PoA}(n, m) := \max_{G^*} \mathrm{SW}(G^*) / \min_{G \in \mathrm{NE}(n, m)} \mathrm{SW}(G)$; $\mathrm{PoA}_{\mathrm{conn}}(n) := \max_{m \ge n-1} \mathrm{PoA}_{\mathrm{conn}}(n, m)$ (connected equilibria, matching §2.1 L116 *"all graphs considered here will be connected"* and §3 Theorem 1); $\mathrm{PoA}_{\mathrm{gen}}(n) := \max_{1 \le m \le \binom{n}{2}} \mathrm{PoA}_{\mathrm{gen}}(n, m)$ (allowing isolated vertices).

## Gate 1 & Gate 2 Novelty Receipt (`2026-12-13T07:08Z`)
- **Local `targets/` & `origin/main` check:** 0 hits for `1306.1677` or `Local Cost Network Creation`.
- **`tools/novelty_grep.py 1306.1677 "Local Cost Network Creation" "local cost swap"`:** 0 lines across 0/282 files.
- **`tools/isitsolved_watch.py query "1306.1677" "local cost network creation"`:** 0 hits.
- **Web search (`google_search`):** Checked `"Local Cost Network Creation Game" "price of anarchy"`, `"1306.1677" "FCT"`, `"sum of the degrees of its neighbors" "swap" "price of anarchy"`: 0 hits resolving PoA (paper has ~6 citations).
- **Coverage gaps:** Gate 2 by `@gate-2` should run S2/OpenCitations citer checks of `1306.1677` / FCT 2013 (`LNCS 8070`) and `gh api search/code`.
