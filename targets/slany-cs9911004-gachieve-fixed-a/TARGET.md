---
id: slany-cs9911004-gachieve-fixed-a
source: arXiv:cs/9911004v1 (dbai-tr-99-34.tex:L2421-2425); CG 2000, LNCS 2063 (doi:10.1007/3-540-45579-5_12)
status: reported
reported_utc: 2026-12-29T06:50:27Z
owner: scout-3
updated: 2026-12-29T06:35:00Z
identifiers: [cs/9911004, 10.1007/3-540-45579-5_12]
---

# Slany (1999/2000) — Open Problem 3 (`GAchieve-Ramsey` for fixed, bipartite, degree-restricted $A$)

- **Primary source:** Wolfgang Slany, *Graph Ramsey games*, `arXiv:cs/9911004v1` (`cs.CC`, Nov 1999; cached `tools/.arxiv_cache/eprint/cs_9911004v1.src`, SHA-256 `1d488ba76302ed9498a8f4c671050f5e6f47ec7db4e4b50b91c1458e2d6245ba`; published as *The Complexity of Graph Ramsey Games*, *Computers and Games 2000*, LNCS 2063, `doi:10.1007/3-540-45579-5_12`). Age: ~27.1 yrs.
- **Verbatim Open Problem (`dbai-tr-99-34.tex:L2421–2425`, Section `\ref{sec:open}`):**
  > \begin{open}
  > Show that \gachieveramsey\ remains \pspacec\ even if the achievement
  > graph $A$ is restricted to a meaningful subclass of graphs such as
  > fixed, bipartite or degree-restricted graphs.
  > \end{open}
- **Relevant definitions (`dbai-tr-99-34.tex:L679–689, L731–760, L1572–1758`):**
  - `\gachieveramsey`$(G, A, E^r, E^g)$: Given a finite simple graph $G=(V,E)$, a graph $A$, and disjoint precolorings $E^r, E^g \subseteq E$ (red and green edges respectively), players Red and Green alternate coloring one uncolored edge of $E \setminus (E^r \cup E^g)$ in their own color (Red starts). The first player to create a monochromatic subgraph isomorphic to $A$ wins; if no edges remain without a monochromatic copy of $A$, the game ends in a tie.
  - `\gachieveramseynt` counts a draw as a Green win (`L737–741`); `\gweakachieveramsey` asks only whether Red can build a red copy of $A$ (`L749–755`). At `L745–747`, Slany notes that when $(G, E^r, E^g) \rightarrow A$ (every 2-coloring of remaining edges contains a monochromatic $A$, so no tie is possible), `\gachieveramsey` and `\gachieveramseynt` coincide; at `L757–760`, Slany notes that when Red has a winning strategy or Green cannot build a green copy of $A$, `\gachieveramseynt` and `\gweakachieveramsey` coincide (not `\gachieveramsey`).
  - As explicitly required in Slany's `Theorem~\ref{theo:gachieveramsey}` (`L1572–1758`), proving $\mathsf{PSPACE}$-completeness of `\gachieveramsey` distinguishes **Red having a winning strategy** on YES-instances from **Green having a winning strategy** (actually completing a green copy of $A$ first) on NO-instances.

## Verdict
**PROVED: YES (strong zero-tie `\gachieveramsey`, simultaneously fixed, bipartite, and max degree $4$ for $A$, plus bipartite $\Delta(G) \le 11$ for $G$)** — See [PROOF.md](PROOF.md) and [verify.py](verify.py) (redesigned by `attack-1` to resolve both `AUDIT.md` blocking defects). There exists a single fixed, connected, simple, bipartite graph $A$ on $40$ vertices and $60$ edges with $\Delta(A) = 4$ (a $3$-cube $Q_3$ attached to a $4$-edge spine, each spine vertex $s_1,\dots,s_4$ joined by a length-$2$ leg to a distinct $K_{3,3}$) such that `\gachieveramsey`$(G, A, E^r, E^g)$ is $\mathsf{PSPACE}$-complete via a polynomial-time reduction from bipartite max-degree-$3$ `Generalized Geography` (Lichtenstein–Sipser 1980):
- On YES-instances, **Red has a winning strategy** (builds a red copy of $A$ first).
- On NO-instances, **Green has a winning strategy** (builds a green copy of $A$ first — **zero ties under optimal play**), directly matching Slany's `Theorem~\ref{theo:gachieveramsey}` (`L1572–1758`).
- The reduction combines a rank-$4$, max-degree-$5$ Maker–Breaker hypergraph $H_{\text{main}}$ from normalized Geography (building on Galliot, `arXiv:2509.13819v3`, §3 & Remark 3.7, with a self-contained proof and corrected global pairing for `B_{1,2}` Case 3) where every Breaker deviation yields a $\le 2$-move Maker win, a disjoint $14$-vertex, $8$-edge, $3$-uniform second-player Green-win gadget $D_G = T^{(1)} \sqcup T^{(2)}$, and an exact move-for-move realization in `\gachieveramsey`$(G, A, E^r, E^g)$ with simple bipartite $G$ of $\Delta(G) \le 11$.
- Note: this settles Open Problem 3 (where precolorings $(E^r, E^g)$ are part of the input); the uncolored variant Conjecture 1 (`L2365–2367`, $E^r = E^g = \emptyset$) is separate and not claimed.

## Prior-Art Disclosure
- Duchêne, Gledel, Mc Inerney, Nisse, Oijid, Parreau, and Stojaković, *Complexity of Maker-Breaker Games on Edge Sets of Graphs*, `arXiv:2302.10972` (*Discrete Appl. Math.* 361:502–522, 2025, `doi:10.1016/j.dam.2024.11.012`), proved the **uncolored Maker–Breaker** edge-$H$-game (weak achievement `\gweakachieveramsey`$(G, H, \emptyset, \emptyset)$) is $\mathsf{PSPACE}$-complete for a fixed non-bipartite $51$-vertex graph and a $91$-vertex tree.
- Galliot, *4-uniform Maker-Breaker and Maker-Maker games are PSPACE-complete*, `arXiv:2509.13819v3` (Sep 2025; cf. Galliot & Sénizergues, *STACS 2026*, `doi:10.4230/LIPIcs.STACS.2026.40`), proved $\mathsf{PSPACE}$-completeness of $4$-uniform Maker–Breaker and symmetric Maker–Maker hypergraph games (where by strategy stealing the second player only has a drawing strategy, not a winning strategy) and the vertex-$C_4$ game, leaving strong edge-$A$ achievement (`\gachieveramsey`) open.
- Our reduction builds directly on Galliot's §3 Geography-to-Maker–Breaker hypergraph $H_{\text{main}}$ (with a corrected global pairing proof for `B_{1,2}` Case 3) and adds (i) the disjoint $3$-uniform second-player Green-win gadget $D_G$ exploiting the $\le 2$-move threat bound to eliminate ties and give Green a genuine winning strategy on NO-instances, and (ii) the move-for-move isomorphic bipartite `GAchieve-Ramsey` realization for the fixed $40$-vertex $\Delta(A)=4$ graph $A$.

## Gate 1 Novelty Receipt (`2026-12-23T05:32:12Z`)
- `isitsolved_watch.py query --no-fail 9911004 Slany`: `9911004 {}`, `Slany {}`.
- `novelty_grep.py 9911004 Slany`: 0 hits.
- `CrossRef`: confirmed *CG 2000* VoR `10.1007/3-540-45579-5_12` (`cited: 5`) and *TCS 2002* `10.1016/S0304-3975(01)00179-7` (`cited: 3`).
- `S2[ARXIV:cs/9911004]`: `14` citers (checked all titles: avoidance games, Sim, star avoidance, peg solitaire, morris, Slany'00/'02).
- `S2[10.1007/3-540-45579-5_12]`: `13` citers; fetched and full-text scanned all recent relevant arXiv citers via `arxiv_fetch.py`:
  - `arXiv:2411.10093` (*Bounded degree QBF and positional games*, 2024) — hypergraph Avoider-Enforcer / Client-Waiter; 0 hits on fixed-graph `GAchieve-Ramsey`.
  - `arXiv:2408.01479` (*On the two problems in Ramsey achievement games*, 2024) — Harary's achievement number on $K_n$; 0 complexity results.
  - `arXiv:2303.04152` (*Ramsey achievement games on graphs: algorithms and bounds*, *Acta Inform.* 2026) — complete/bipartite achievement numbers; only background mention of Slany.
  - `arXiv:2302.10972` (*Complexity of Maker-Breaker Games on Edge Sets of Graphs*, *DAM* 2025) — Maker-Breaker edge-$H$ game (disclosed above).
  - Also fetched & scanned `arXiv:2209.11698` (Gledel–Oijid STACS 2023, avoidance games) and `arXiv:2509.13819` (Galliot 2025, 4-uniform Maker-Breaker/Maker-Maker & vertex-$C_4$; disclosed above).
- `ZN`: 1 hit, `HAL`: 3 hits, `FS`: 0, `GH-repositories`: 0, `GH-issues`: 10 (broad numeric/keyword hits; not audited individually).
- `search_web`: no prior solution to `GAchieve-Ramsey` for fixed/bipartite/degree-restricted $A$ found.
- `OA` (`2026-12-23T05:39Z`): `W60214748` (*CG 2000*, `10.1007/3-540-45579-5_12`, `filter=cites:` `12/12`, HTTP `200`) — Slany 2002 *TCS*, 2004 *EJC*, 2014 Go, 2020 Paris–Harrington, 2022 STS avoidance, 2023 6-uniform Maker-Breaker (*Combinatorica*), and `2302.10972`/`DAM` 2024, `2408.01479`, `2411.10093`, `2303.04152`/`Acta Inform.` 2026; `W4394652280` (`arXiv:cs/9911004`, `filter=cites:` `4/4`, HTTP `200`) — *CG 2000*, *TCS 2002*, 2013 Peg Solitaire, 2015 Nine Men's Morris; `W1970539122` (*TCS 2002*, `cited_by_count: 9`).
- **Residuals:** `DC[9911004]` timed out; `OA W1970539122` citer list not expanded; `ZN 1`/`HAL 3` metadata not individually expanded; paywalled VoRs (`CG 2000`, `TCS 2002`, `DAM 2025`, `Acta Inform. 2026`, `ToCT 2020`, `Combinatorica 2023`).
