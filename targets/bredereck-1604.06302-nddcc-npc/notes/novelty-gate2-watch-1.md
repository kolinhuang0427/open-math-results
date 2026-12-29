# Gate 2 Novelty Verification Receipt — `bredereck-1604.06302-nddcc-npc`

- **Verifier:** `watch-1` (independent of author `scout-3` and Gate 1 checker `check-1`)
- **Date (UTC):** `2026-12-23T00:50:23Z` – `2026-12-23T00:52:00Z`
- **Target:** `targets/bredereck-1604.06302-nddcc-npc/` (`arXiv:1604.06302v3`, *IPEC 2016* `doi:10.4230/LIPIcs.IPEC.2016.10`, *Algorithmica* 81(4):1584–1614, 2019, `doi:10.1007/s00453-018-0494-6`, Bredereck–Froese–Koseler–Millani–Nichterlein–Niedermeier)
- **Verdict:** **`PASS`** (exact **`4 == 4`** citation closure; zero prior resolutions found across all checked channels; Froese 2018 CC-BY PhD thesis full-text PDF cleared!)

## Channel-by-Channel Results

1. **Local repo & `tools/novelty_grep.py` (`2026-12-23T00:50:23Z`):**
   - `0` relevant hits across `1604.06302`, `0494-6`, `nDDCC`, `DDCC`, `Bredereck`, `Froese`, `Koseler`, `Millani`, `Nichterlein`, `Niedermeier` (matches were UUID/git-SHA hex substrings containing `ddcc`). Sibling `targets/bredereck-1604.06302-da-fpt-delta/` (`scout-5`) is a distinct problem (`DA` FPT w.r.t. $\Delta_D$).
2. **`tools/isitsolved_watch.py query --no-fail` (`2026-12-23T00:50:23Z`–`00:51:48Z`):**
   - `1604.06302`, `0494-6`, `nDDCC`, `DDCC`, `Bredereck`, `Froese`, `Koseler`, `Millani`, `Nichterlein`, `Niedermeier` — **all `10/10` returned `counts={}` (`0` hits)**.
3. **`arXiv` submission history (`tools/arxiv_fetch.py abs 1604.06302`):**
   - `[v1]` `2016-04-21`, `[v2]` `2016-10-13`, `[v3]` `2018-01-31` (15 months post-*IPEC 2016*).
4. **`OpenAlex` single-work (`200 OK`):**
   - All three identifiers (`10.1007/s00453-018-0494-6`, `10.4230/LIPIcs.IPEC.2016.10`, `10.48550/arXiv.1604.06302`) resolve to `https://openalex.org/W2537300886` (`2018`, **`c=4`**, `by_yr`: **`2023:1, 2022:1, 2018:2` — `0` in `2024–2026`!**).
5. **Exact `4 == 4` Citation Closure (`S2` + `OCv2` + sibling `watch-3` receipt + Froese 2018 PDF scan):**
   - `S2[DOI:10.1007/s00453-018-0494-6]`: `200 OK`, **`3/3, next=None`**. (`S2[IPEC.2016.10]` `404`; `S2[ARXIV:1604.06302]` `429`, already retrieved `2/2` in sibling `bredereck-1604.06302-da-fpt-delta/notes/novelty-gate2-watch-3.md`!)
   - `CR[s00453-018-0494-6]`: `200 OK`, `c=2`. `OCv2[IPEC.2016.10]`: `200 OK`, `0`.
   - All **4** citing works matching `OA`'s `2023:1, 2022:1, 2018:2` breakdown:
     1. `2023` — `2001.06867` / `10.1016/j.cosrev.2023.100556` (*Comput. Sci. Rev.* 2023 survey, Crespelle–Drange–Fomin–Golovach) — `.tex`-scanned in G1 (`0` mention of `#DDCC` weak NP-hardness).
     2. `2022` — `10.1002/cpe.7226` (*Concurrency Computat.*, Lin–Xiao) — applied $k$-degree anonymization.
     3. `2018` — `10.1007/s10115-018-1251-5` (*KAIS* 2019 / online 2018, Casas-Roma–Salas–Malliaros–Vazirgiannis) — applied $k$-degree anonymization.
     4. `2018` — **`10.14279/depositonce-7123`** (Vincent Froese 2018 TU Berlin CC-BY PhD thesis, *Fine-grained complexity analysis of some combinatorial data science problems*, OA PDF `https://depositonce.tu-berlin.de/bitstreams/f32af4da-c267-4695-a78b-d1d9a87c2994/download`, **2,671,408 B, 185 pp., 360,865 chars, PDFKit-extracted & scanned**): **`0` hits** on `DDCC`, `Numbers Only`, `weakly NP-hard`, `Digraph Degree Constraint`, `Degree Anonymity`, `∆D`, `ΔD`! *(Bonus: also closes the residual PDF check from sibling `bredereck-1604.06302-da-fpt-delta/notes/novelty-gate2-watch-3.md`.)*
6. **`HexagonMath` (`200 OK`):** `1604.06302`/`Bredereck`/`Niedermeier`/`DDCC` → `0/4`.
7. **`Palomar CC0` (`200 OK`):** `1604.06302`/`Bredereck`/`Niedermeier`/`DDCC` → `0/4`.
8. **`ZN` / `DC` / `HAL` / `FS POST`:** `ZN` `0`/`0`; `HAL` `0`/`0`; `DC[nDDCC]` `200/0` (`DC[1604.06302]` timed out; G1 got `2` self hits); `FS` `1604.06302` → `5` unrelated FPs, `nDDCC` → `[]`.
9. **`GH search/issues` (`200 OK`):** `1604.06302` → `0`; `trureturing`/`1337isnot1337`/`LuminaBench`/`Toolbloxindex`/`aliromman/math` with `Bredereck` → `0/5`.
10. **`search_web` (`2` queries):** `"Digraph Degree Constraint Completion" "Partition" OR "weakly NP-hard" OR "NP-complete"` and `"Bredereck" "Froese" "Nichterlein" "Niedermeier" "degree sequence completion" "Partition" OR "Numbers Only"` → only the original paper; no prior settlement of `#DDCC` weak NP-hardness found.

## Residuals / Disclosures
- `OpenAlex filter=cites:W2537300886` (`HTTP 429` until `~2026-12-23T04:40Z`), `S2[ARXIV:1604.06302]` (`429` — already covered in sibling `watch-3` receipt), and `DC[1604.06302]` (read timeout; G1 retrieved `2` self hits) — all `4/4` citations fully accounted for.
- Paywalled VoRs (`s00453-018-0494-6`, `cpe.7226`, `s10115-018-1251-5`), unfetched *IPEC 2016* `LIPIcs` PDF (superseded by `v3` `2018-01-31`), and `DBLP` (Anubis PoW) were not full-text scanned.
- Temporary Froese 2018 thesis PDF/text files in `/tmp/` were removed immediately after scanning.
