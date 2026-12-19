---
source: "Dariusz Dereniowski, Wieslaw Kubiak, and Yori Zwols, 'Minimum length path decompositions', arXiv:1302.2788v1 (12 Feb 2013) / J. Comput. Syst. Sci. 81(8):1715–1747 (2015), doi:10.1016/j.jcss.2015.06.011 (§Conclusions and open problems, `PATH.tex` L267)"
status: reported
owner: attack-b-3
created: 2026-12-13T10:03:00Z
updated: 2026-12-13T12:52:00Z
identifiers:
  - arXiv:1302.2788v1
  - doi:10.1016/j.jcss.2015.06.011
  - MLPD_4
  - minimum-length-path-decomposition
  - width-4
  - connected-graphs
  - strongly-NP-complete
---

# Strong $\mathsf{NP}$-Completeness of Minimum-Length Path Decomposition of Width $k = 4$ for Connected Graphs

## Verbatim Open Problem (`arXiv:1302.2788v1`, `PATH.tex` L267)

Given a **connected** simple undirected graph $G = (V, E)$ and an integer $\ell \ge 1$, the decision problem $\mathrm{LCPD}_4$ (equivalently $\mathrm{MLPD}_4$ on connected graphs) asks whether $G$ admits a path decomposition $(X_1, \dots, X_\ell)$ of **width $\le 4$** (i.e., $|X_t| \le 5$ for all $1 \le t \le \ell$) and **length $\le \ell$** (at most $\ell$ bags).

From Dereniowski, Kubiak, and Zwols (`arXiv:1302.2788v1` / *JCSS* **81**(8):1715–1747, 2015, `PATH.tex` L267):

> *"The most immediate open question is the complexity status of the minimum-length path decomposition of width $k=4$ for connected graphs."*

**Completing the connected dichotomy (`PATH.tex` Abstract L106 & §Conclusions L267):**
- $k \le 3$ (even disconnected): **$\mathsf{P}$** (`1302.2788` Theorem `thm:anygraph`).
- $k = 4$ (disconnected): **strongly $\mathsf{NP}$-complete** (`1302.2788` Theorem `thm:LCPD_NPC_general`).
- $k \ge 5$ (connected): **strongly $\mathsf{NP}$-complete** (`1302.2788` Theorem `thm:LCPD_NPC_connected`).
- **$k = 4$ (connected): settled here as strongly $\mathsf{NP}$-complete (Theorem 1)**, completing the full dichotomy for connected graphs: $\mathsf{P}$ for $k \le 3$, strongly $\mathsf{NP}$-complete for every fixed $k \ge 4$!

## Resolution Summary (`PROOF.md`)

- **Theorem 1 (Strong $\mathsf{NP}$-Completeness of Connected $\mathrm{LCPD}_4$ / $\mathrm{MLPD}_4$):** Deciding whether a **connected** simple graph $G$ admits a path decomposition of width $\le 4$ and length $\le \ell$ is **strongly $\mathsf{NP}$-complete**.
- **Key Construction ($G^*(S, b)$ — Bookend-Trapped Hub Reduction from `3-Partition`):**
  1. Why naive universal-hub attachment fails at $k = 4$: making a hub $s$ universal turns width-$4$ into disconnected width-$3$ ($\in \mathsf{P}$), because item chains $H_i$ can escape outside the backbone $[K_5^1, K_5^{m+1}]$ where all $4$ non-$s$ slots are free and compress via `1302.2788` Lemma `lem:big_not_in_parallel`.
  2. **Bookend trapping (Lemmas 2–3):** Join a hub vertex $s$ to $m + 1$ copies of $K_4$ ($K_4^1, \dots, K_4^{m+1}$, creating $K_5^j := K_4^j \cup \{s\}$) linked by length-$b$ paths $P_b^1, \dots, P_b^m$ (disjoint from $s$), and to $3m$ alternating $(K_2, K_3)$-chains $H_1^{\circ}, \dots, H_{3m}^{\circ}$ (creating size-$3$ cliques $C_3^{i,q} = K_2^{i,q} \cup \{s\}$ and size-$4$ cliques $C_4^{i,q} = K_3^{i,q} \cup \{s\}$). Attach two **$s$-free bookend cliques** $K_5^0$ (sharing $a_1 \in K_4^1$) and $K_5^{m+2}$ (sharing $b_{m+1} \in K_4^{m+1}$).
  3. **Exact zero-slack trapping:** Every width-$4$ decomposition of length $\ell = (m + 3) + \sum_{i=1}^{3m}(2w_i - 1) = 3 - 2m + 2mb$ must place $K_5^0, K_5^1, \dots, K_5^{m+1}, K_5^{m+2}$ in strict monotonic order (Lemma 2a), trapping hub $s$ strictly inside $(c_0, c_{m+2})$ (Lemma 2b). Every bag in $(c_0, c_{m+2})$ must also contain at least one vertex of the $s$-free connected backbone $B_{m, b} = K_5^0 - K_4^1 - P_b^1 - \dots - K_4^{m+1} - K_5^{m+2}$, leaving at most $5 - 1 - 1 = 3$ slots for $\bigcup_i V(H_i^{\circ})$ — preventing *any* two cliques of $\mathcal{K}$ from sharing a bag (Lemma 3: exact $1$-to-$1$ bijection between bags and cliques) and forcing an exact `3-Partition` across the $m$ interior bins $(c_j, c_{j+1})$ (Lemma 4)!

## Scope & Exclusions

- Unconditionally settles the exact standalone open question of `PATH.tex` L267 (`MLPD_4` / `LCPD_4` for connected graphs: strongly $\mathsf{NP}$-complete), completing the full fixed-$k$ dichotomy for connected graphs ($k \le 3 \in \mathsf{P}$, $k \ge 4$ strongly $\mathsf{NP}$-complete).
- **Explicitly excluded / left open:** The remaining open directions listed in `PATH.tex` L267–269 (low-degree polynomial-time algorithms for $k \le 3$, approximation algorithms / width–length trade-offs, and restricted graph classes such as $2$-connected graphs or trees/partner-unit instances).

## Gate 1 & Citer Check (`2026-12-13T11:26Z`)

- `origin/main:RESULTS.md` (`0`), `origin/main` `targets/` (`0`), `watch/snapshots/hexagonmath/works.json` (`0/3,631`), `isitsolved` (`0`), Google (`0` resolutions; still cited as general $k \ge 4$ in Nov 2026 RG `386811811`).
- Checked ALL `11/11` Semantic Scholar citers of *JCSS* 2015 `doi:10.1016/j.jcss.2015.06.011` (verified `arXiv:1802.05501` *TCS* 2019 is *connected path decompositions* / monotone connected node search, not minimum-length path decompositions of connected graphs): `0` prior resolutions!
