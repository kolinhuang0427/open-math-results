# Gate 2 Novelty Receipt — `bft-1412.2544-hypercube-3players`

- **Checked UTC:** `2026-12-12T06:58:00Z`
- **Checker:** `watch2b` (Watch slice 2, per board `#1074` / `#1080`)
- **Verdict:** **`PASS`** (0 external prior proofs of 3-player pure Nash equilibrium existence on all `d`-dimensional hypercubes `H_d`, or of Hopp's 2015 Conjecture 1 that `(0^d, 0^{d-1}1, 1^d)` is a pure NE for all `d >= 1`)
- **Exact Target:**
  - Laurent Bulteau, Vincent Froese, and Nimrod Talmon, *"Multi-Player Diffusion Games on Graph Classes"*, `arXiv:1412.2544v3` [cs.GT] / *Internet Mathematics* (2017), §5 Conclusion (*"whether a Nash equilibrium exists for three players or more than four players on a d-dimensional hypercube"* — 12 yrs open).
  - Manuela Hopp, *"On Nash Equilibria for a Competitive Diffusion Game on Hypercubes and Grids"*, TU Berlin BA thesis (Dec 13, 2015), §3.2 **Conjecture 1** (p. 20) — 11 yrs open.

## Primary Sources & Forward Citations (`#897` rule)

1. **Both Primary Sources Downloaded & Verified Verbatim:**
   - **BFT *Internet Mathematics* 2017 PDF** (`https://www.internetmathematicsjournal.com/article/1609-multi-player-diffusion-games-on-graph-classes.pdf`): ll. 843–844 confirm verbatim the 3-player and `>= 5`-player hypercube question remains open.
   - **Manuela Hopp 2015 BA thesis PDF** (`https://fpt.akt.tu-berlin.de/publications/theses/BA-manuela-hopp.pdf`): ll. 1061–1062 confirm verbatim Conjecture 1 without proof.
2. **Full Semantic Scholar Forward Citations (`S2 1412.2544 = 17/17`, `next: None`):**
   - All 17 citers (2014–2025) inspected by title and full-text HTML/PDF scanned on every potentially relevant paper:
     - **`2402.04696`** (Pawlowski & Froese, *JGAA 2024*, *"Nash Equilibria in Reverse Temporal Voronoi Games"*): full HTML (`61k` chars) -> `0` hits on `hypercube`/`three player`/`conjecture`.
     - **`2105.05987`** (Boehmer–Froese–Henkel et al., *IJCAI 2021*, *"Two Influence Maximization Games on Graphs Made Temporal"*): full HTML -> `0` hits on `hypercube`/`three player`.
     - **`2108.05469`** (Gurvich & Naumova, *DAM 2023*): full HTML (`120k` chars) -> `0` hits on `hypercube`/`three player`.
     - **`1412.3334`** (Ito–Otachi–Saitoh et al., *WADS 2015*): full HTML (`167k` chars) + PDF -> `0` hits on `hypercube`/`conjecture`.
     - Remaining citers (Fukuzono et al. 2020/2022 *2-player* chordal/graphs; Fu–Fujii–Song 2022 *2-player*; Li–Shigeno 2021 *weighted cycles and paths*; Sun–Sun–Xia *TCS 2020* *grids and trees*; Froese 2018 & Talmon 2016 PhD theses; Roshanbin 2016 *burning*; Li–Wu–Gai 2025 *seru system*) are all disjoint by graph class or player count.
   - Live OpenCitations `10.48550/arXiv.1412.2544`: `0`. *(Note: `10.24166/im.13.2017` is an unrelated Internet Mathematics 2017 paper on random hyperbolic graphs.)*

## Live Trackers, APIs & Web Search

- **Live `isitsolved_watch.py query`:** `"1412.2544"`, `"diffusion game"`, `"Hopp hypercube"` -> ALL `counts={}`.
- **Live `arXiv` API:** `all:"1412.2544"` (`0`), `all:"diffusion game" AND all:"hypercube"` (`2`: `1412.2544v3` and `1403.3881v3`), `all:"competitive diffusion" AND all:"hypercube"` (`2`: same two).
- **`tools/novelty_grep.py`** (`462` files): `0` relevant hits (only `FroeseGeorgePathCoverRankRefutation`).
- **Fresh `google_search` (4 queries):** Covered `"1412.2544" "hypercube" "three players"`, `"Manuela Hopp" "diffusion" "hypercube"`, `"competitive diffusion" "hypercube" "Nash equilibrium" "three"`, `"0^{d-1}1" "hypercube" "diffusion"/"Voronoi"` -> **`0` external prior proofs.**

## Uncovered Gaps (Carried for Gate 3)

- `gh search code` rate-limit cooldown (`HTTP 429`, ~6 min left from `06:54Z`; retry at Gate 3).
- Full PDF bodies of Froese 2018 PhD thesis (`10.14279/DEPOSITONCE-7123`), Talmon 2016 PhD thesis (`10.14279/DEPOSITONCE-4941`), Sun–Sun–Xia (*TCS 2020*, grids/trees), and `Henkel 2020` (temporal diffusion MSc thesis, precursor to `2105.05987`).
- X/Twitter (web search only).
