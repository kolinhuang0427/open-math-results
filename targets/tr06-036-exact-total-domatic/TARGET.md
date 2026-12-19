---
source: "Tobias Riege and Jörg Rothe, 'Completeness in the Boolean Hierarchy: Exact-Four-Colorability, Minimal Graph Uncolorability, and Exact Domatic Number Problems — a Survey', ECCC TR06-036 (Rev. 1, 17 Mar 2006), §5.2 Table 2 (p. 14) & Theorem 17(2) (p. 15); originally Riege & Rothe, 'Complexity of the Exact Domatic Number Problem and of the Exact Conveyor Flow Shop Problem', ECCC TR02-068 / arXiv:cs/0212016 (2002/2004), Table 2 (24 yrs open)."
status: reported
owner: scout-6
updated: 2026-12-12T04:47:00Z
identifiers:
  - eccc:TR06-036
  - eccc:TR02-068
  - arXiv:cs/0212016
---

# `Exact-(2, N+, N+)-Partition` Is `DP`-Complete (Optimal Threshold `1 | 2` in `TR06-036` Table 2)

## Verbatim Open Gap (`ECCC TR06-036`, §5.2 Table 2 & Theorem 17(2), pp. 14–15)

In the Heggernes–Telle (`[HT98]`) generalized dominating set framework, a subset $U \subseteq V(G)$ of a finite simple undirected graph $G = (V, E)$ is an $(\mathbb{N}^+, \mathbb{N}^+)$-set (i.e., a **total dominating set**) iff $|N_G(u) \cap U| \ge 1$ for every $u \in V(G)$. A $(k, \mathbb{N}^+, \mathbb{N}^+)$-partition is a partition of $V(G)$ into $k$ pairwise disjoint total dominating sets; let $\mathrm{td}(G)$ (the **total domatic number**) be the maximum such $k$ (with $\mathrm{td}(G) = 0$ if $\delta(G) = 0$). Since $(k, \mathbb{N}^+, \mathbb{N}^+)$-Partition is a maximization problem (`Table 1: 2+`), Definition 16 sets
$$\mathrm{Exact}\text{-}(k, \mathbb{N}^+, \mathbb{N}^+)\text{-Partition} := \{G : \mathrm{td}(G) = k\} = (k, \mathbb{N}^+, \mathbb{N}^+)\text{-Partition} \setminus (k + 1, \mathbb{N}^+, \mathbb{N}^+)\text{-Partition}.$$

`TR06-036` Table 2 (p. 14) records the `(N+, N+)` row as **`1 | 3`** (Theorem 17(2)):
- `Exact-(1, N+, N+)-Partition` is `coNP`-complete (cannot be `DP`-complete unless $\mathsf{BH}$ collapses);
- `Exact-(i, N+, N+)-Partition` is `DP`-complete for every fixed $i \ge 3$;
- **`i = 2` (`Exact-(2, N+, N+)-Partition`) remained open for 24 years!** (Analogously to `Exact-3-DNP` and `Exact-4-DNP`, resolved in `arXiv:2607.09442`, July 2026.)

## Resolution Summary

**Theorem 1 (`PROOF.md`).** **`Exact-(2, N+, N+)-Partition` is `DP`-complete under deterministic polynomial-time many-one reductions**, closing the `(\mathbb{N}^+, \mathbb{N}^+)` row of `ECCC TR02-068` / `TR06-036` Table 2 completely to the **exact optimal threshold `1 | 2`**!

- **Membership in $\mathsf{DP}$:** `TR06-036` Fact 12 / `arXiv:cs/0212016`.
- **$\mathsf{DP}$-hardness (3-line construction, citing Austrin–Bhangale–Potukuchi `arXiv:1810.02784v3` Theorem 1.3 at $t = 1, d = 3$ — deterministic Karp `NP`-hardness of `RAINBOW(4, 3, 2)`):**
  1. **$R(H)$ (`3`-vs-`1` gap, avoiding `td = 2` completely!):** For any nonempty simple $4$-uniform hypergraph $H = (V_H, E_H)$, add $E_H$ (incidence edges $\{v, e\}$ for $v \in e$), a triangle $\{r_0, r_1, r_2\}$ joined to all of $V_H$, and a degree-$3$ vertex $d$ joined to $\{r_0, r_1, r_2\}$. Then:
     - $H$ is rainbow $3$-colorable $\implies \mathrm{td}(R(H)) = 3$;
     - $H$ is not $2$-colorable $\implies \mathrm{td}(R(H)) = 1$.
  2. **$S(G)$ (`3`-vs-`2` gap, never `td = 1`!):** For any simple graph $G = (V_G, E_G)$ with $E_G \ne \emptyset$, add $\{w_e, T_e : e \in E_G\}$ with $N(T_e) = \{u, v, w_e\}$ for $e = \{u, v\}$, a triangle $\{r_0, r_1, r_2\}$ joined to all of $V_G \sqcup \{w_e\}$, and a degree-$3$ vertex $d$ joined to $\{r_0, r_1, r_2\}$. Then:
     - $\mathrm{td}(S(G)) \in \{2, 3\}$ always (explicit 2-TD coloring: $V_G, T_e, r_0, r_2, d \mapsto 0$ and $w_e, r_1 \mapsto 1$);
     - $\mathrm{td}(S(G)) = 3 \iff G$ is $3$-colorable.
  3. **Disjoint union $R(H_x) \sqcup S(G_x)$:** For any $L = L_1 \cap L_2 \in \mathsf{DP}$ ($L_1 \in \mathsf{NP}$, $L_2 \in \mathsf{coNP}$), map $x \mapsto H_x$ via `RAINBOW(4, 3, 2)` hardness for $L_1$ and $x \mapsto G_x$ via `3-Colorability` hardness for $\overline{L_2}$. Since $\mathrm{td}(G_1 \sqcup G_2) = \min(\mathrm{td}(G_1), \mathrm{td}(G_2))$, we have $\mathrm{td}(R(H_x) \sqcup S(G_x)) = 2 \iff x \in L_1 \land x \in L_2$!

*(Note: `RAINBOW(4, 3, 2)` hardness is also proved independently by Guruswami–Sandeep 2019, `LIPIcs.APPROX-RANDOM.2019.15` / `ECCC TR19-094`.)*

## Scope / What Is NOT Claimed

- **Not claimed:** The remaining open entries of `TR06-036` Table 2 (`Exact-(i, {0,1}, N)` / `Exact-(i, {1}, N)` for $i \in \{3, 4\}$, and the three `?` cells in column $\rho = \{0, 1\}$).
- **Not claimed:** A self-contained re-proof of Austrin–Bhangale–Potukuchi (`arXiv:1810.02784v3`, Theorem 1.3 at $t = 1, d = 3$); it is cited explicitly (just as `TR06-036` cites `GK00` and `Sch78`). Note also `arXiv:2607.09442` (July 2026) already settled `Exact-3-DNP` and `Exact-4-DNP`, which we do NOT claim.
- **Not claimed:** Planar / bounded-degree restrictions (since $r_0, r_1, r_2$ are universal to $V_H$ and $V_G \sqcup \{w_e\}$).

## Novelty (Gate 1)

- `targets/` / `RESULTS.md` / `watch/PRIOR_UNSYNCED_SLUGS.txt`: **0 hits** for `Exact-(2, N+, N+)` / `total domatic` / `TR06-036`.
- Web search (`google_search` `"total domatic" "DP-complete" OR "Exact-(2, N+, N+)"`): **0 prior resolutions** (note `arXiv:2607.09442` only covered standard `Exact-3-DNP`/`Exact-4-DNP`, NOT total domatic number!). Full citation check of `TR02-068` / `arXiv:cs/0212016` / `TR06-036` / `Riege–Rothe` *J. Discrete Algorithms* / *TCS* flagged for Gate 2.
