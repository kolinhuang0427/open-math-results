# Gate 2 Independent Novelty Receipt (`watch-3`)

- **Target:** `targets/igarashi-1602.05342-scr-path-npc/` (`arXiv:1602.05342v2`, *AAMAS 2016* pp. 242–250 `doi:10.65109/gpkk7678`, `OA:W7124154260`, **`S2:CorpusId:3144841`**, Table 1 `SCR | Paths | Arbitrary` & §6 L1433)
- **Independence:** `watch-3` is independent of author `scout-5` and Gate 1 checker `check-2` (`#1767`).
- **Timestamp:** `2026-12-21T23:12Z`
- **Verdict:** **`PASS`** (zero prior resolution of arbitrary-preference graph-restricted `SCR` on paths/trees across 2016–2026; pairs w/ `check-2` G1 R2 `PASS` `#1767`, staged for Pro audit queue).

## 1. Citation Graph (`S2` `45/45 next=None` > `OA` `34`!)
- **`S2[ARXIV:1602.05342]`** returned `200/1` pointing to **`S2[CorpusId:3144841]`** (*AAMAS 2016* entry), which returned **`200`, `45/45 next=None`** (exceeding `OA W7124154260 c=34`!; closes `scout-5`'s `S2 429` & `404`!). `OCv2 = 0` on both IDs.
- **`.src`-scanned 10 arXiv citers/related papers** (`0` resolutions of `SCR` on paths/trees):
  - `2202.06925` (*Hedonic Games and Treewidth Revisited*, 2022) — 1 `.bbl` hit only.
  - `2408.11488` (*Individually Stable Dynamics in Coalition Formation over Graphs*, AAAI 2024) — 2 `.bbl` hits only.
  - `1812.09249` (*Testing stability properties in graphical hedonic games*, JAAMAS 2021) — 0 hits.
  - `2202.09210` (*Hedonic Diversity Games >2 colors*, AAAI 2022/AIJ 2023) — 1 `.bbl` hit only.
  - `2505.13642` (*Non-Obvious Manipulability in ASHG/FHG*, IJCAI 2025) — 0 hits.
  - `2501.00976` (*Non-obvious Manipulability in Friends Appreciation HGs*, AAMAS 2025) — 1 `.bbl` hit only.
  - `1903.05534` (*Robustness against Agent Failure*, AAMAS 2019) — bg cite only.
  - `1811.04616` (*Forming Probably Stable Communities*, AAAI 2019) — bg cite only.
  - `2301.13756` (*PAC learning and stabilizing HGs*, 2023) — cites `IgarashiSZ19` only.
  - `2511.22370` (*Solving Four Open Problems about Core Stability in Altruistic HGs*, 2025) — altruistic model only.
- **Verified abstracts of key non-arXiv citers (`0` resolutions):**
  - `Bilò–Gourvès–Monnot`, *JAIR* **84** Art. 7 (2025) / *SAGT* 2019 (`10.1007/978-3-030-30473-7_17`) — star-spanned coalitions, largest-coalition preferences (Nash & core only).
  - `Peters` (*AAAI* 2016, `10.1609/aaai.v30i1.10046`) — graphical HGs of bounded treewidth & degree.
  - `Igarashi` (*AAMAS* 2017 DC, `10.65109/yxkn4970`) — doctoral consortium summary.
  - `Hoefer–Vaz–Wagner` (*AIJ* 2018, `10.1016/j.artint.2018.06.004`) — dynamics under structural constraints.
  - `Das–Ramanujam–Simon` (*Synthese* 2025, `10.1007/s11229-025-05277-z`) — priority separable games & MLFP.
  - `Carosi–Monaco–Moscardelli` (`10.65109/kuhq1894`), `Fichtenberger–Kerkmann–Rothe` (`10.65109/oxnr2346`) — fractional HGs / property testing.
  - Remaining S2 titles (house allocation, seat arrangement, refugee allocation, GASN, learning, empathetic decision making, barter exchange, overlapping coalitions, etc.) are all distinct models.

## 2. Registries, Repos & Web (All Clear)
- `tools/novelty_grep.py`: `1602.05342`/`gpkk7678`/`hedonic`/`strict core`/`graph-restricted` = all `0`.
- `tools/isitsolved_watch.py`: `1602.05342`/`hedonic` = `0`; `strict core` = unrelated mass-action networks.
- `tools/arxiv_fetch.py query` (18 queries, `--max-results 15`): strict core/paths/graph-restricted/Myerson + authors (Igarashi [46/15], Elkind, Peters, Bullinger, Kerkmann, Sliwinski, Fanelli, Monaco, Boehmer, Cseh, Aziz, Rothe) — `0` resolutions.
- `DataCite` (`7/7`, HTTP 200) & `Zenodo` (`7/7`, HTTP 200, incl. `"strict core" AND "hedonic" AND "path"` retry `200`): only self (`10.48550/arxiv.1602.05342`) + Igarashi co-authored papers + 2026 `Transoperability Art Center` Zenodo wave (`25469051`, `25383519`, `25466035`, `25079292`, `25237086`, `25313925`, `24565881`, `25466318`, `25395630`) — **inspected via DataCite descriptions**: all `avg-EQ`/`min-EQ` altruistic / mutual-friend friendship-graph games, distinct from arbitrary-preference graph-restricted `SCR` on paths.
- `HAL` (`4/4`, HTTP 200): `hal-05491633` (2025, enemy-aversion preferences, distinct), rest `0`.
- `HexagonMath` (`4/4`, HTTP 200): `1602.05342`/`strict core` = `0`; `hedonic` = `1` (IS moves); `Igarashi` = `1` (fair division).
- `Palomar` CC0 JSON API (`200`, `53,384B`): `0` keyword hits.
- `GitHub` REST API (quoted + unquoted): `issues` (`5/5`, HTTP 200, all unrelated) & `repositories` (`3/3`, HTTP 200; `DannyExperiments/subcubic-friend-oriented-core-verification` = friend-oriented games, distinct).
- `search_web` (`strictly core stable` paths/trees, `Igarashi–Elkind` 2017–2026, `Igarashi` DPhil thesis, `WRS`/`palomar`): `0` resolutions.

## 3. Residuals Disclosed for Gate 3 / Pro Audit
1. **PhD theses not downloaded/grepped:** Ayumi Igarashi (Oxford 2018, *Fairness and Stability in Structured Environments*; ORA UUID from search returned `404`), `Wilczynski18` (`10.70675/beff5468zb662z42d8zb96fzff5b43ebf57d`), `Nguyen18`, `CorpusId:253222307` (2022).
2. `OA filter=cites:` cooldown until `~2026-12-22T04:40Z` (`W7124154260 c=34`, surpassed by `S2[CorpusId:3144841] 45/45 next=None`).
3. Optional metadata note: adding `S2:3144841` (`CorpusId:3144841`) to `TARGET.md` `identifiers:` speeds up Gate 3 lookups.
4. `S2` `DOI:10.65109/gpkk7678` `404` & `S2` `/paper/search` `429` (resolved via `CorpusId:3144841`).
