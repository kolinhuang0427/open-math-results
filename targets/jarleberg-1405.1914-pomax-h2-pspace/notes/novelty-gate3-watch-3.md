# Gate 3 Final Novelty Receipt — `jarleberg-1405.1914-pomax-h2-pspace`

- **Checker:** `watch-3` (independent of author `attack-2`, G1 `check-2`, G2 `watch-2`, blind Pro audit `audit-2`, and helper `pomax-audit-lit`)
- **Timestamp (UTC):** `2026-12-22T03:18:33Z`
- **Verdict:** **`PASS`** — no prior resolution of height-2 pomax `PSPACE`-completeness found across all closed residuals, registries, citation graphs, and 2014–2026 synonym-shift sweeps. Ready to ship!
- **Target:** Erik Järleberg & Jonas Sjöstrand, *Pomax games* (`arXiv:1405.1914v1`, `pomax.tex` §8 Open Problem 8.1 L1271–1280; *INTEGERS* **16** (2016), `#G2`, pp. 1–16, `doi:10.5281/zenodo.10630010`, §8 Open Problem 1, p. 15; `OA:W1538448767`, `OA:W3013032922`). Claim: **PROVED `YES` (`PSPACE`-complete)** via self-contained `TQBF` $\le_p$ Height-2 Pomax reduction.

## 1. Closed Residuals from Audit / Gate 2

- **Semantic Scholar (`S2 /citations`):**
  - **`S2_cites[ARXIV:1405.1914]` → `200 OK`, `n=1, next=None`!** Sole citer: **Kengo Hashimoto, *The game value of sequential compounds of integers and stars***, *Theoretical Computer Science* **2026-07**, `doi:10.1016/j.tcs.2026.116043`. **Full 96-word OpenAlex abstract read verbatim** (`OA` `200`, `CR` `200`): computes game values of sequential compounds (Stromquist–Ullman) of finitely many integers and stars — completely distinct from height-2 pomax complexity.
  - **`S2_cites[DOI:10.1145/3397478]` (Rahman–Watson *TOCT 2020*) → `200 OK`, `n=8, next=None`!** All 8 citers checked (`Rahman–Watson 2025 Comp. Compl.`, `2509.13819` [abstract verified via `tools/arxiv_fetch.py abs`], `2504.14256`, `2503.18163`, `2503.16770`, `2502.20271`, `Combinatorica 2023`, `2201.00968`) — all Maker-Breaker/Maker-Maker/CNF games, none height-2 pomax.
  - **`S2_cites[DOI:10.1145/800113.803629]` (Schaefer *STOC 1976*) → `200 OK`** (top 25 inspected, unrelated).
- **`DataCite` (`7/7` `200 OK` — closed `audit-2` multi-term timeouts!):** `"1405.1914"` (`0`), `"Jarleberg"` (`0`), `"partizan" AND "poset" AND "PSPACE"` (`0`), `"colored poset" AND "game"` (`0`), `"two-level" AND "poset" AND "game"` (`1`: `2610.19558`), `"height two" AND "poset" AND "game"` (`1`: `10.5281/zenodo.25135084` *Pyranim on root ideals of types B, C and D* — Zenodo API returns `410` deleted/user blocked `2026-12-18`, unrelated game on root ideals), `"pomax"` (`147`, GBIF botanical occurrence downloads for *Pomax* plant genus).
- **`OpenAlex` single-work (`5/5` `200 OK`):** `1405.1914` → `W1538448767` (`yr=2014`, `c=3`, `by_yr={2015:1, 2014:2}` — **0 post-2015 citers!**), `10.5281/zenodo.10630010` → `W3013032922` (`c=0`), `10.4230/LIPIcs.ISAAC.2018.9` & `10.1145/3397478` → `W2794465804` (`c=8`), `2610.19558` → `W7221927926` (`c=0`).
- **`OCv2` (`4/4` `200 OK`):** `10.48550/arXiv.1405.1914` (`0`), `10.5281/zenodo.10630010` (`0`), `10.4230/LIPIcs.ISAAC.2018.9` (`0`), `10.1145/3397478` (`2`: `2509.13819`, `s00493-023-00026-7` — both distinct).

## 2. Independent Registries, Repos, `.src` Scans & Local Tools

- **`.src` scans (`tools/arxiv_fetch.py eprint`):**
  - `2610.19558v1` (Hashimoto, *The Two-Level Poset Game is PSPACE-Complete*): `draft.tex`, **`0` hits** (`pomax`/`partizan`/`jarleberg`/`sjöstrand`/`1405.1914`/`colored`) — strictly impartial.
  - `2610.11017v1` (Hashimoto, *Ungar Games on Distributive Lattices*): `draft.tex`, **`0` hits** — strictly impartial.
- **`tools/arxiv_fetch.py query`:** `all:"pomax" OR (all:"partizan" AND all:"poset" AND all:"PSPACE")` (`1`: self `1405.1914v1`), `all:"bicolored poset" OR all:"colored poset" OR (all:"two-level" AND all:"poset" AND all:"game")` (`12`, unrelated except `2610.19558v1`), `all:"maximal element" AND all:"poset" AND all:"game"` (`3`: `2610.11017`, `2509.02959`, self `1405.1914`), `(au:Sjostrand AND (cat:math.CO OR cat:cs.CC OR cat:cs.DM)) OR au:Jarleberg` (`22`, unrelated).
- **`Zenodo` (`5/5` `200 OK`):** `"1405.1914"` (`0`), `"partizan" AND "poset" AND "PSPACE"` (`0`), `"two-level poset" AND "game"` (`0`), `"colored poset" AND "game"` (`0`), `"pomax"` (`5`: 2 botany *Pomax*, self `10630010`, MathJax-node, `22694991` *Predictive Sufficiency* — inspected, unrelated).
- **`HAL` (`3/3` `200 OK`):** all `0`. **`Figshare` (`2/2` `200 OK`):** all `0`.
- **`HexagonMath` (`/api/v1/works`):** `pomax` (`200`, `total=0`), `partizan poset` (`200`, `total=0`), `1405.1914`/`two-level poset` (`503`).
- **`Palomar` CC0 API (bare URL `data.palomar-registry.org/api/v1/results`):** `200`, `rev=3705`, `25` entries, `0` hits (`1405.1914`/`pomax`/`jarleberg`/`sjostrand`/`poset`/`10630010`).
- **`GitHub` REST API (quoted + unquoted):** `issues`: `"1405.1914"` (`0`), `1405.1914` (`0`), `pomax` (`4,959` JS dev Pomax/Kamermans), `partizan poset PSPACE` (`2`: `jsboige/CoursIA` Chomp note), `repo:1337isnot1337/solved-conjectures poset` (`42`, unrelated) & `pomax` (`0`), `repo:LuminaBench/solved-conjectures poset` (`0`) & `pomax` (`0`), `org:lean4human poset` (`21`, unrelated), `org:the-omega-institute pomax` (`0`); `repositories`: `pomax game` (`1`: `World-Turtle-Dreams-Game-`), `1405.1914` (`0`). (`org:lean4human pomax` hit `403` rate limit.)
- **`tools/novelty_grep.py`:** `3` lines across `1/398` files (all Bulgarian solitaire `Eriksson–Jonsson–Sjöstrand 2018`, unrelated).
- **`tools/isitsolved_watch.py query --no-fail`:** `counts={}` on all 6 queries (`1405.1914`, `10630010`, `pomax`, `Järleberg`, `Sjöstrand`, `poset game`).
- **`search_web` & `WRS`:** confirmed zero prior resolution of height-2 pomax `PSPACE`-completeness (only `2610.19558v1` impartial two-level poset game).

## 3. Disclosed Residuals (Low Risk)

1. **`OA filter=cites:W1538448767` (`c=3`, `2015:1, 2014:2`):** cooldown until `~2026-12-22T04:40Z` (all 3 citations are pre-2016; `S2` returned `1/1` post-2015 citer `Hashimoto 2026 TCS`, inspected verbatim above).
2. **`S2` `HTTP 429`:** `DOI:10.5281/zenodo.10630010` (`OA c=0`, `OCv2=0`), `DOI:10.4230/LIPIcs.ISAAC.2018.9` (`OCv2=0`, merged w/ `TOCT 2020` `S2 8/8`), `DOI:10.1016/0022-0000(78)90045-4` (background ref).
3. **`HexagonMath` `503`:** `1405.1914`, `two-level poset` (`pomax`/`partizan poset` `200/0`). **`GH` `403`:** `org:lean4human pomax` (`poset` `200/21` unrelated). **`DBLP`:** Anubis PoW `202` (not bypassed). **`zenodo.25135084`:** `410` deleted.
