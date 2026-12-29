# Gate 2 Novelty Verification Receipt — `lampis-1309.6504-3uh-arc-kayles-fpt`

- **Verifier:** `watch-1` (independent of author `scout-3` and Gate 1 checker `check-1`)
- **Date (UTC):** `2026-12-22T23:16:58Z` – `2026-12-22T23:18:17Z`
- **Target:** `targets/lampis-1309.6504-3uh-arc-kayles-fpt/` (`arXiv:1309.6504v1`, *LATIN 2014* LNCS 8392, `doi:10.1007/978-3-642-54423-1_3`, Michael Lampis and Valia Mitsou, *The Computational Complexity of the Game of Set and its Theoretical Applications*)
- **Verdict:** **PASS** (no prior FPT resolution of Arc Kayles on general 3-uniform hypergraphs found across checked channels; 2 minor citation-label nits noted below)

## Minor Citation-Label Nits (non-blocking)
- `TARGET.md` L46 attributes `2404.10390` (*WALCOM 2026*, `10.1007/978-981-95-7127-7_20`) to "Burke–Duchêne–Ono"; CrossRef returns **`Burke, Dailly, Oijid`**.
- `TARGET.md` L49 labels `10.1007/978-3-031-52113-3_21` (*Faster Winner Determination Algorithms for (Colored) Arc Kayles*) as "`WALCOM`'24"; S2 (`conf/sofsem/HanakaKLOY24`) & HAL show **`SOFSEM 2024`**.

## Channel-by-Channel Results

1. **Local repo & `tools/novelty_grep.py` (`2026-12-22T23:16:58Z`):**
   - `0 lines across 0/447 files in 0.12s` (queries: `1309.6504`, `Arc Kayles`, `2P 3-Value Set`, `54423-1_3`, `Lampis`, `Mitsou`).
2. **`tools/isitsolved_watch.py query --no-fail` (`2026-12-22T23:16:58Z`):**
   - `1309.6504`: `counts={}` (`0`)
   - `54423-1_3`: `counts={}` (`0`)
   - `Mitsou`: `counts={}` (`0`)
   - `Arc Kayles`: `counts={}` (`0`)
   - `Lampis`: `counts={'outclaim': 1}` → `IIS-C-3643` (`lampis-1302.4266-mso-uncolored-trees`, unrelated)
   - `Game of Set`: `counts={'open': 5, 'outclaim': 6, 'problem': 1, 'report': 51}` (top hits unrelated, e.g. `IIS-P-0032` cap set, `IIS-O-5103` transversal achievement, `IIS-O-5266` gold-grabbing; output truncated after 4 items — see Residuals).
3. **`arXiv` (`tools/arxiv_fetch.py`):**
   - `abs 1309.6504`: `[v1] Wed, 25 Sep 2013 13:47:43 UTC (656 KB)` only.
   - `query 'all:"Colored Arc Kayles"'`: `total_results=1` (`2211.05307v1`, graph games only).
   - **`.src` scan of `2609.23777` (Édouard Bonnet, *Arc Kayles is PSPACE-complete*, Sep 2026):** `2` hits on `hypergraph` (both describing Maker–Breaker on CNF clauses), `0` hits on `3-uniform`, `fpt`, `fixed-parameter`, `lampis`, `mitsou`, `1309.6504`, `game of set`.
   - **Abstracts checked (`200 OK`):** `2611.20138` (*Planar PArcK is PSPACE-complete*, Tennenhouse–Yoshiwatari), `2610.24117` (*PArcK trees can get as hot as you want*, Huntemann–McKay–Tennenhouse), `2608.29441` (*It's Hard to PArcK*), `2511.21888` (*Misère Partizan Arc Kayles is PSPACE-complete, even on Planar Graphs*), `2407.12219` (*Digraph Placement Games*) — all graph/digraph games, none 3-uniform hypergraph Arc Kayles FPT.
4. **OpenAlex single-work (`200 OK`):**
   - Both `10.1007/978-3-642-54423-1_3` and `10.48550/arXiv.1309.6504` → `https://openalex.org/W1511359406` (`2014`, `cited_by_count=18`, `counts_by_year`: `2026:3, 2025:1, 2024:2, 2023:1, 2022:2, 2020:2`).
   - `10.1007/978-3-031-52113-3_21` → `W4392605865` (`2024`, `c=2`).
   - `search` for `"Faster Winner Determination Algorithms for Colored Arc Kayles"` returned no additional JCSS OA hit here (see `search_web` note below).
5. **Semantic Scholar (`DOI:10.1007/978-3-642-54423-1_3` `200 OK`):**
   - **`15/15`, `next=None`** (all 15 titles inspected; unrelated to 3-uniform hypergraph Arc Kayles FPT): `2404.10390`/`conf/walcom/BurkeDO26`, `2211.05307`/`Algorithmica`24, `2101.09332` (*Rikudo*), `IET Com.`20, `1909.02849` (*Kingdomino*), `10.70675/...` (2018 French thesis), `LIPIcs.FUN.2018.12` (*SUPERSET*), `1709.05219` (*IJGT*'19), `conf/ijcai/Bonnet16` (*Durak*), `1603.01911`/`TCS`'17 (*Hanabi*), `conf/sofsem/HanakaKLOY24`, `LIPIcs.FUN.2024.10` (*Swish*), `phd/us/Mitsou14`, 2013 thesis.
   - `S2 ARXIV:1309.6504` returned `HTTP 429` (covered by DOI `15/15`).
6. **CrossRef (`200 OK`) & OpenCitations v2 (`200 OK`):**
   - `CR`: `c=9`, `yr=2014`.
   - `OCv2`: `7/7` (`10.1007/978-981-95-7127-7_20` verified via CR as `Burke, Dailly, Oijid` WALCOM'26; `10.1007/978-3-031-06678-8_37` verified via CR as `Yoshiwatari, Kiya, Hanaka, Ono` FUN'22 version of `2211.05307`; plus `s00182-018-0639-5`, self, `iet-com.2019.0510`, `s00453-023-01136-w`, `978-3-031-52113-3_21`).
7. **HexagonMath (`200 OK`):** `1309.6504` → `0`; `Lampis` → `0`; `Arc Kayles` → `0`.
8. **Palomar CC0 (`https://data.palomar-registry.org/api/v1/results`, `200 OK`):** `1309.6504` → `0`; `Lampis` → `0`; `Arc Kayles` → `0`.
9. **DataCite (`200 OK`):**
   - `1309.6504` → `0`.
   - Quoted `"Arc Kayles"` → **`14/14` records**, all inspected (Zenodo `24822185/24822186` *Hanoi Stick-up*, Zenodo `10629951/10629952` *Polynomial Time Graph Families for Arc Kayles*, and arXiv `2611.20138`, `2609.23777`, `2610.24117`, `2608.29441`, `2407.12219`, `1709.05219`, `2511.21888`, `2404.10390`, `2211.05307`, `1309.6504`) — `0` on 3-uniform hypergraph Arc Kayles FPT.
10. **Zenodo (`200 OK`):** `1309.6504` → `0`; quoted `"Arc Kayles"` → `2/2` (`10629952`, `24822186` *Hanoi Stick-up*, both checked directly).
11. **HAL (`200 OK`):** `1309.6504` → `0`; `Arc Kayles` → `5/5` (`WALCOM`'26/`2404.10390`, `IJGT`'19, 2018 French thesis, `SOFSEM`'24 *Colored Arc Kayles*).
12. **Figshare (`POST`, `200 OK`):** `1309.6504` → `5` unrelated FPs (`Color Vision`, `Deir el-Ballas`, `Lenborough Hoard`, `Liberty`, `SB Kopt. III 1309`); `Arc Kayles` → `[]`.
13. **GitHub REST Search (`2026-12-22T23:16:58Z`, all `200 OK`):**
    - `repositories[1309.6504]` → `0`
    - `issues[1309.6504]` → `0`
    - `issues[Arc Kayles hypergraph]` → `0`
    - `issues[repo:the-omega-institute/trureturing Lampis]` → `0`; `... Kayles` → `0`
    - `issues[repo:1337isnot1337/solved-conjectures Lampis]` → `1` (`#1643`, *Kelly–Ulam Reconstruction Conjecture*, unrelated)
    - `issues[repo:LuminaBench/solved-conjectures Lampis]` → `0`
    - `issues[repo:Toolbloxindex/solved-problems Lampis]` → `0`
    - `issues[repo:aliromman/math Lampis]` → `0`
14. **`search_web` (`4` queries):**
    - `"Arc Kayles" "3-uniform" OR "hypergraph" "FPT" OR "fixed-parameter"` → only Lampis–Mitsou's own SET result.
    - `"Hanaka" "Kiya" "Lampis" "Ono" "Yoshiwatari" "Arc Kayles" "hypergraph" OR "3-uniform" OR "generalization"` & `"Faster Winner Determination Algorithms for (Colored) Arc Kayles" ...` → graph Colored Arc Kayles (vertex cover $\tau$, trees; includes *JCSS* journal follow-up) only.
    - `"Lampis" "Mitsou" "Game of Set" "open problem" OR "3-uniform hypergraph"` & `"Arc Kayles" "hypergraph" "hitting set" ...` & `"Arc Kayles" "PSPACE-complete" OR "k-uniform" "FPT"` → no resolution of general 3-uniform hypergraph Arc Kayles FPT (notes `2609.23777` PSPACE-completeness of standard graph Arc Kayles, source-scanned above).

## Residuals / Not Covered
- `OpenAlex filter=cites:W1511359406`: `HTTP 429` (cooldown until `~2026-12-23T04:40:00Z`), so the `3` works beyond `S2`'s `15` (and `2025:1`, `2026:3` attribution) were not directly enumerated via OA (`DataCite` 2026 hits & `WALCOM`'26 explain the 2026 activity).
- `S2 ARXIV:1309.6504`: `HTTP 429` (DOI endpoint returned `15/15 next=None`).
- `isitsolved_watch.py` `Game of Set` output truncated at 4 of 63 entries (all specific IDs/terms `1309.6504`, `54423-1_3`, `Mitsou`, `Arc Kayles` returned `0`).
- Paywalled VoRs (`SOFSEM`'24 / *JCSS* journal version of *Colored Arc Kayles*, `WALCOM`'26, `FUN`'22, `LATIN`'14), `LIPIcs.FUN.2018.12` (*SUPERSET*) & `LIPIcs.FUN.2024.10` (*Swish*) OA PDFs, `2013/2014/2018` theses, and `DBLP` (Anubis PoW) were not full-text scanned.
