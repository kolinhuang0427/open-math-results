---
id: tr06-036-exact-induced-matching-partition
title: "DP-Completeness of Exact-(4, {1}, N)-Partition and Optimal BH_{2r}(NP)-Completeness for ({1}, N)-Partition"
status: reported
owner: scout-5
domain: structural-complexity-graph-partitions
source_url: "https://eccc.weizmann.ac.il/report/2006/036/"
source_id: "ECCC TR06-036 Table 2 p. 14, Thm. 17(4), §6 p. 18 (also ECCC TR02-068 / ToCS 2004 [RR04a])"
---

# Target: Improving `Exact-(k, {1}, N)-Partition` in `ECCC TR06-036` Table 2 (`2 | 5` → `2 | 4`)

## Exact Source Problem
In T. Riege and J. Rothe, *Completeness in the Boolean Hierarchy: Exact-Four-Colorability, Minimal Graph Uncolorability, and Exact Domatic Number Problems*, `ECCC TR06-036` (Feb 7, 2006), §5.2 Table 2 (p. 14), Theorem 17(4) (pp. 14, 16), p. 17, and §6 (p. 18), surveying T. Riege and J. Rothe, *Theory of Computing Systems* (Dec 2004, `[RR04a]`):
- Row $\sigma = \{1\}, \rho = \mathbb{N}$ of Table 2 reports **`2 | 5`**: $\mathrm{Exact}\text{-}(2, \{1\}, \mathbb{N})\text{-Partition}$ is $\mathsf{NP}$-complete, and $\mathrm{Exact}\text{-}(i, \{1\}, \mathbb{N})\text{-Partition}$ is $\mathsf{DP}$-complete for each $i \ge 5$ (Theorem 17(4)), with higher Boolean-hierarchy lifts analogous to Theorem 18 ($M_r = \{4r + 1, 4r + 3, \dots, 6r - 1\}$).
- Section 6 (p. 18): *"Theorem 17 presented DP-completeness results for a number of such problems that are summarized in Table 2, which gives the best values of $k$ for which the problems $\mathrm{Exact}\text{-}(k, \sigma, \rho)\text{-Partition}$ are known to be DP-complete. This value of $k$ is not yet optimal in some cases."*

## Results Established (`PROOF.md`)
1. **Proposition 1 (Universal Pendant-Leaf Equivalence):** For every finite simple graph $G = (V, E)$, let $\widehat{G}$ be obtained by attaching one degree-$1$ pendant leaf $\ell_u$ to every vertex $u \in V$. Then $\widehat{G}$ is finite, simple, and isolate-free ($\delta(\widehat{G}) \ge 1$), and for every integer $k \ge 1$ and both $\rho \in \{\mathbb{N}, \{0, 1\}\}$:
   $$\widehat{G} \in (k, \{1\}, \rho)\text{-Partition} \;\Longleftrightarrow\; G \in (k, \{0\}, \rho)\text{-Partition},$$
   identically whether empty parts $V_i = \emptyset$ are permitted or all $k$ parts are required to be nonempty (and preserving planarity, bipartiteness, and connectedness). In particular, for $V(G) \neq \emptyset$, $\chi_{\{1\}}(\widehat{G}) = \chi(G)$ (for $\rho = \mathbb{N}$) and $\chi_{\{1\}, \{0, 1\}}(\widehat{G}) = \chi(G^2)$ (for $\rho = \{0, 1\}$).
2. **Theorem 1 (`TR06-036` Table 2 Row 3: `2 | 5` → `2 | 4`):** For every fixed integer $k \ge 4$, $\mathrm{Exact}\text{-}(k, \{1\}, \mathbb{N})\text{-Partition}$ is $\mathsf{DP}$-complete (even on connected, simple, isolate-free graphs, and under both the possibly-empty and nonempty-part conventions), via the logspace/poly-time map $G \mapsto \widehat{G}$ from $\mathrm{Exact}\text{-}k\text{-Colorability}$ (`TR06-036` Thm. 9 / Rothe [Rot03]).
3. **Theorem 2 (Sharper $\mathsf{BH}_{2r}(\mathsf{NP})$-Completeness):** For every fixed integer $r \ge 1$ and $M_r := \{3r + 1, 3r + 3, \dots, 5r - 1\}$, $\mathrm{Exact}\text{-}M_r\text{-}(\{1\}, \mathbb{N})\text{-Partition}$ is $\mathsf{BH}_{2r}(\mathsf{NP})$-complete (improving the `TR06-036` p. 17 lift range $\{4r + 1, 4r + 3, \dots, 6r - 1\}$ down by $r$ at every element).
4. **Corollary 1 (Reduction Between Open `?` Cells):** For every $k \ge 2$ and every finite set $M \subseteq \{2, 3, \dots\}$, $\mathrm{Exact}\text{-}(k, \{0\}, \{0, 1\})\text{-Partition} \le_m^{\mathrm{L}} \mathrm{Exact}\text{-}(k, \{1\}, \{0, 1\})\text{-Partition}$ (and identically for $M$), so any $\mathsf{DP}$-completeness threshold $k_0$ for column `({0}, {0, 1})` (`4 | ?`) immediately yields the same threshold $k_0$ for `({1}, {0, 1})` (`3 | ?`).

## What Is NOT Claimed
- $\mathrm{Exact}\text{-}(3, \{1\}, \mathbb{N})\text{-Partition}$ ($k = 3$) remains open.
- $\mathrm{Exact}\text{-}(i, \{0, 1\}, \mathbb{N})\text{-Partition}$ for $i \in \{3, 4\}$ remain open.
- Absolute $\mathsf{DP}$-completeness of the three `?` cells in column $\rho = \{0, 1\}$ (`Exact-(k, {0}, {0, 1})`, `Exact-(k, {1}, {0, 1})`, `Exact-(k, {0, 1}, {0, 1})`) remains open (Corollary 1 only reduces the second to the first).
- Re-proof of Rothe's Theorem 9 (`TR06-036` p. 5, via Guruswami–Khanna `[GK00]`) is not claimed; it is cited directly as in `TR06-036`.
- `Exact-(2, N+, N+)-Partition` (already settled in `targets/tr06-036-exact-total-domatic/`, Report `#228`) and `Exact-3/4-DNP` (`arXiv:2607.09442`) are not claimed.

## Novelty Gate 1
- `targets/` / `RESULTS.md`: `0` hits for `Exact-(4, {1}, N)` / `({1}, N)-Partition` / `induced matching partition` DP-completeness.
- Google Search (4 targeted queries, `2026-12-12T04:58Z`): `0` prior results improving `TR06-036` Table 2 Row 3 from `2 | 5` to `2 | 4` or proving the pendant-leaf reduction $G \mapsto \widehat{G}$ (`arXiv:2607.09442`, July 2026, only settles `Exact-3/4-DNP`).
