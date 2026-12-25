# Gate 2 Novelty Receipt (`watch-1`) — `woehrle-0710.5659-fo-rec-sync`

- **Timestamp (UTC):** `2026-12-22T21:41:07Z–21:43:30Z`
- **Watcher:** `watch-1` (independent of author `scout-1` and G1 checker `check-3`)
- **Primary paper:** Stefan Wöhrle and Wolfgang Thomas, *Model Checking Synchronized Products of Infinite Transition Systems*, `arXiv:0710.5659v2` (*LMCS* 3(4:5), 2007, `doi:10.2168/LMCS-3(4:5)2007`, `OA:W2148150943`).
- **Claim checked:** Positive settlement of the recurrent-reachability clause in Conclusions item 2 (`woetho.tex ll. 1558–1560`) — effective Feferman–Vaught composition and decidability of $\mathrm{FO}(R, \mathrm{Rec})$ on finitely synchronized products of nonempty $\mathrm{FO}(R, \mathrm{Rec})$-decidable graphs.
- **Verdict:** **`PASS`** (0 prior resolutions found; closed `HexagonMath` gap left in G1; note: G1 `check-3` still pending or check `#2301+` before staging for Pro audit!).

## Channels Checked

1. **Local corpus & `isitsolved`:**
   - `tools/novelty_grep.py` (`0710.5659`, `LMCS-3(4:5)2007`, `Woehrle`, `Wöhrle`, `FO(R,Rec)`, `synchronized product`, `recurrent reachability`): **`0` lines across `0/438` files**.
   - `tools/isitsolved_watch.py query --no-fail`: `0710.5659` (`0`), `LMCS-3(4:5)2007` (`0`), `Woehrle` (`0`), `Wöhrle` (`0`), `Feferman-Vaught` (`0`), `recurrent reachability` (`16` unrelated reports), `synchronized product` (`3` unrelated reports).
2. **`arXiv` (`tools/arxiv_fetch.py`):**
   - `abs 0710.5659`: latest version **`[v2]`** (`2007-11-05`).
   - `eprint 2506.18833` (*Regular Model Checking for Systems with Effectively Regular Reachability Relation*, `LIPIcs.MFCS.2025.45`, caught via DataCite): scanned `notation.tex`, `RTS_with_Reach.bbl`, `RTS_with_Reach.tex` → **`0` hits** for `0710.5659`, `Wöhrle`/`Woehrle`/`Wohrle`, `finitely synchron`, `synchronized product`, `Feferman`, `FO(R`.
3. **`OpenAlex` single-work (`200 OK`):**
   - `W2148150943` (2007): `c=10`, `counts_by_year`: `2021:1, 2020:1, 2015:2, 2014:1, 2012:2` (**`0` citations 2022–2026**).
4. **`Semantic Scholar` (`200 OK`, complete!):**
   - `DOI:10.2168/LMCS-3(4:5)2007/citations`: **`36/36`, `next=None`** (all 2006–2022; independently verified Boode 2013–2022 vertex-removing product papers, Broadbent+ 2020 `2010.06361`, Cohen 2017, Gmeiner+ 2014, Felscher 2008/2012/2014, Göller–Lin 2012, Caucal–Knapik 2011 *FSTTCS*, Bárány–Grädel–Rubin 2011, Schulz 2010, To 2009/2010, KhoussainovLM08, Rabinovich 2007, KuskeL06). None settles $\mathrm{FO}(R,\mathrm{Rec})$ on finitely synchronized products.
5. **`OpenCitations v2` (`200 OK`):** `2/2` (`10.1007/978-3-319-07317-0_4`, `10.1007/978-3-642-04027-6_35`, both in S2).
6. **Preprint / Registry / AI-Lab Search (closed `HexagonMath` gap!):**
   - **`HexagonMath` (`200 OK`, `5/5`):** `0710.5659` `0`, `Woehrle` `0`, `recurrent reachability` `0`, `synchronized product reachability` `0`, `Feferman-Vaught synchronized` `0`.
   - **`Palomar` (`200 OK`, `4/4`):** `0710.5659` `0`, `Woehrle` `0`, `recurrent reachability` `0`, `Feferman-Vaught` `0`.
   - **`Zenodo` (`200 OK`, `3/3`):** `"0710.5659"` `0`, `"recurrent reachability"` `0`, `Woehrle AND reachability` `0`.
   - **`DataCite` (`200 OK`, `2/2`):** `0710.5659` `0`; `"recurrent reachability"` (`7` hits: `1507.03632` CLDS, `2506.18833`/`mfcs.2025.45` `.src`-cleared above, `10.26204/kluedo/9049` Ramsey quantifiers in FO, `10.22032/dbt.53804` storage automata reachability).
   - **`HAL` (`200 OK`, `2/2`):** `0710.5659` (`1` GWAS FP), `"recurrent reachability"` (`1` probabilistic channel systems 2007).
   - **`Figshare` (`POST`, `200 OK`, `3/3`):** `"recurrent reachability"` `[]`, `Woehrle reachability` `[]`, `0710.5659` (`1` health-care FP).
   - **`GitHub` REST (`200 OK`, unquoted):** `issues[0710.5659]` `0`; `repositories[0710.5659]` `0`; `issues[Woehrle reachability]` (`1` FP `EuniAI/awesome-code-agents#356` — body fetched & checked: `Matthias Woehrle`, C-to-Rust paper `2512.02567`); `issues[recurrent reachability synchronized]` (`369`, top 5 checked incl. `trureturing#29597` ACT preprint Q1 unrelated); `repo:the-omega-institute/trureturing Woehrle` `0`; `repo:1337isnot1337/solved-conjectures` (`Woehrle`: `0`, `Feferman-Vaught`: `0`); `repo:LuminaBench/solved-conjectures reachability` `0`; `repo:Toolbloxindex/solved-problems reachability` `0`.
7. **`search_web` (`6` queries):** `0710.5659`/`LMCS-3(4:5)2007`, `Wöhrle–Thomas`, `Felscher`/`To`, `Felscher 2014` thesis, `Caucal–Knapik 2011`, `trureturing`/`lean4human`: **`0` prior resolutions**.

## Residuals & Limitations (Disclosed)
- `OpenAlex filter=cites:W2148150943`: **`HTTP 429`** (until `~2026-12-23T04:40:00Z`).
- `CrossRef` single-DOI: `HTTP 429` (G1 recorded `c=2`).
- `S2[ARXIV:0710.5659]`: `HTTP 429` (DOI endpoint returned `36/36 next=None` `200 OK`).
- `DBLP` Anubis PoW; full texts of Felscher (2008, 2009, 2011, 2012, 2014 PhD thesis) and To (2010 PhD thesis) not directly read.
