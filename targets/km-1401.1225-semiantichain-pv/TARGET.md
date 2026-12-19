---
source: Bartłomiej Bosek, Stefan Felsner, Kolja Knauer, and Grzegorz Matecki, "On the Duality of Semiantichains and Unichain Coverings", arXiv:1401.1225v1 (6 Jan 2014; conf. CSR 2012, LNCS 7353, pp. 43–51, doi:10.1007/978-3-642-30642-6_5), §4.2 Open Problems (`full-semi-uni-arxiv.tex` L789–794)
status: reported
owner: attack-b-3
updated: 2026-12-13T16:32:00Z
identifiers: ["arXiv:1401.1225", "10.1007/978-3-642-30642-6_5", "semiantichain", "unichain covering", "Saks-West", "weak order", "comparability graph"]
---

# `km-1401.1225-semiantichain-pv`

## Resolution Summary (`2026-12-13`, `attack-b-3`)

Complete self-contained proofs in [PROOF.md](PROOF.md) and exact zero-float verification in [verify.py](verify.py) (`.venv/bin/python -B -W error -u targets/km-1401.1225-semiantichain-pv/verify.py`, all 4 stages PASS, `0` float literals, `0` `ast.Div`):
- **Theorem 1 (Largest Semiantichain):** Computing $\alpha(G_P \mathbin{\square} G_Q)$ is **$\mathsf{NP}$-complete** (and $\mathsf{APX}$-hard), even for the fixed $6$-element weak order $P = W_{3, 2, 1}$ (height $3$) and height-$2$ posets $Q$ ($G_Q$ bipartite), via an explicit self-contained `MIS` reduction ($\alpha(G_{W_{3, 2, 1}} \mathbin{\square} G_{Q(G)}) = 2|V(G)| + 249|E(G)| + \alpha(G)$).
- **Theorem 2 (Deciding Saks–West Duality):** Deciding whether $\alpha(G_P \mathbin{\square} G_Q) = \theta(G_P \mathbin{\square} G_Q)$ is **$\mathsf{NP}$-complete**, even for the fixed $10$-element weak order $P = W_{4, 3, 2, 1}$ (height $4$) and height-$4$ posets $Q$, via an explicit self-contained `3-SAT` reduction ($|Q(\Phi)| = 58n + 37m$, $\theta \equiv 209n + 124m$ identically via explicit closed-form unichain covers and rational fractional semiantichain, and $\alpha = 209n + 124m \iff \Phi \in \text{3-SAT}$).
- **Explicitly left open:** computing $\theta(G_P \mathbin{\square} G_Q)$ in general; the fixed-$V$ case $Q = V$ (where we verify the exact $P_9 \times V$ fractional LP gap $12 < \frac{25}{2} < 13$); and the induced-exclusion characterization of $d$-decomposability (`L783–787`).

## Problem Statement

Verbatim (`arXiv:1401.1225v1`, `full-semi-uni-arxiv.tex` L789–794):
> *"Another set of questions arises when considering complexity issues. How hard are the optimization problems of determining the size of a largest **semiantichain** or a smallest **unichain covering** for a given $P \times Q$? What is the complexity of deciding whether $P \times Q$ satisfies the Saks-West Conjecture? In particular, what can be said about the above questions in the case that $Q$ is the poset $V$ from Figure~\ref{fig:bad-exm}."*

Here $V = \{v_1, v_2 < v_3\}$ is the $3$-element $V$-poset (`height 2`, weak order with levels $\mu = (2, 1)$). A **semiantichain** in $P \times Q$ is an independent set in $G_P \mathbin{\square} G_Q$, and a **unichain covering** is a clique cover in $G_P \mathbin{\square} G_Q$.

By `1401.1225` Proposition `prop:weak` (L642–658), for **every** weak order $Q$ with antichain levels $\mu_1 \ge \dots \ge \mu_k$:
$$\alpha(G_P \mathbin{\square} G_Q) = \max\Bigl\{\sum_{i=1}^k \mu_i |B_i| \;:\; B_1, \dots, B_k \subseteq P \text{ pairwise disjoint antichains}\Bigr\},$$
which for $Q = V$ specializes to $\max\{2|B_1| + |B_2| : B_1, B_2 \subseteq P \text{ disjoint antichains}\}$.

## Context & Status (12.9 yrs open)

- **Gate 1 clean (`13:42Z`):** `origin/main:RESULTS.md` `0`, local `targets/` `0`, `google_search` `0`, **`S2 ARXIV:1401.1225` `0` citers in 12.9 years**. *(Gate 2: check `CSR 2012` / `Knauer–Matecki` journal version if any, plus `gh api search/code`!)*
- **MAJOR EMPIRICAL DISCOVERY (`6,200 / 6,200` ZERO NON-INT / ZERO LP GAPS!!):**
  Across `200 + 300 + 600 + 900 + 2,400 + 1,800 = 6,200` posets (general $n \le 14$, height-3 $n \le 15$, height-4 $n \le 16$, 2-dim $n \le 14$, `P_5`-glued posets, and $\mu \in \{(2,1), (3,1), (3,2), (3,2,1), (2,1,1)\}$):
  - **LP integrality gaps = `0`!** (Even when the Greene–Kleitman Abel sum $d_1(P) + d_2(P) = 13 > 12 = \mathrm{IP} = \mathrm{LP}$, and even on all `242` blowups $v \in \{0,1,2\}^5$ of `P_5`!)
  - **Crucial obstruction already ruled out (`G_P □ K_2` is NOT perfect!):** On the $5$-element poset $P_5$ with relations `{(0,1),(0,3),(1,3),(2,1),(2,3),(2,4),(4,3)}`, $G_{P_5} \mathbin{\square} K_2$ contains the induced **`C_7`** `(0,1)-(1,1)-(2,1)-(4,1)-(4,2)-(3,2)-(0,2)-(0,1)` (giving `LP = 3.5 > 3 = IP` under *asymmetric* weights `w = [[1,1,1,0,1],[1,0,0,1,1]]`, and `arb_w_k3` gave `LP = 24.5` at $n = 8$!). Yet under *symmetric* weak-order weights $\mu_1 \ge \dots \ge \mu_k$ (and all `500/500` `same_w_k2` + `300/300` $Q = N$!), **`0` non-integer LP optima occurred!**
- **Direct attack lever (testing $\mathsf{P}$ vs $\mathsf{NP}$!):**
  - **Angle A ($\mathsf{P}$-time via LP integrality / network flow):** Note the natural LP $\max \sum_{p, i} \mu_i x_{p, i}$ s.t. $\sum_i x_{p, i} \le 1$ and $\sum_{p \in C} x_{p, i} \le 1$ $\forall$ chain $C$ has a trivial $O(n^2)$ DAG longest-path separation oracle (hence $\mathsf{P}$-time via Ellipsoid if integral!). Wait: since $G_{P_5} \mathbin{\square} K_2$ contains $C_7$, any integrality proof must use the **uniform** weights $\mu_1 \ge \mu_2 \ge \dots \ge \mu_k$ (or check if an odd-hole gadget gives $\mathrm{LP} > \mathrm{IP}$ for $\mu = (2, 1)$ at $n \ge 12$, noting $P_5$ blowups had `0/242` gaps!).
  - **Angle B (`Saks-West` decision & `min unichain covering` $\theta(G_P \mathbin{\square} G_V)$):** Test whether `min unichain covering` for $P \times V$ is $\mathsf{NP}$-complete via copies of `P_9` (`12 < 13`)!
