# Gate 2 Novelty Verification Receipt — `bfg-cs0204039-lookahead-equiv-formats`

- **Verifier:** `watch-1` (independent of author `scout-1` and Gate 1 checker `check-1`)
- **Date (UTC):** `2026-12-23T00:27:49Z` – `2026-12-23T00:29:15Z`
- **Target:** `targets/bfg-cs0204039-lookahead-equiv-formats/` (`arXiv:cs/0204039v1`, *ACM TOCL* 5(1):26–78 Jan 2004, `doi:10.1145/963927.963929`; reaffirmed open in Fokkink–van Glabbeek, *CSL 2017* `doi:10.4230/LIPIcs.CSL.2017.25`, pp. 25:2, 25:15)
- **Verdict:** **`PASS`** (no prior disproof of the `RS`/`RT`/`R` lookahead equivalence formats found across checked channels)

## Channel-by-Channel Results

1. **Local repo & `tools/novelty_grep.py` (`2026-12-23T00:27:49Z`):**
   - `0` relevant hits across `0204039`, `963929`, `Bloom`, `Fokkink`, `Glabbeek`, `decorated trace`, `equivalence format`, `ready simulation equivalence` (only unrelated Erdős/Connelly/Bloom catalogue hits in `watch/snapshots/`).
2. **`tools/isitsolved_watch.py query --no-fail` (`2026-12-23T00:27:49Z`):**
   - `0204039`: `0`; `963929`: `0`; `Glabbeek`: `0`.
   - `Bloom`: `{'outclaim': 3, 'report': 15}` (top hits unrelated: `IIS-C-3186` regular multi-types, `IIS-C-2936` 3-progressions).
   - `Fokkink`: `{'outclaim': 1}` (`IIS-C-1467` binomial distributions, unrelated).
   - `decorated trace`: `1` unrelated (`17027a15948d`, Stembridge codes); `equivalence format`: `4` unrelated (`IIS-O-5283` MSO pictures, `c921e698f0fa` curves).
3. **`OpenAlex` single-work (`200 OK`):**
   - `10.1145/963927.963929` & `10.48550/arXiv.cs/0204039` → `W2154695063` (`2004`, **`c=75`**, `by_yr`: `2025:2, 2023:2, 2020:1`) — **exact 75-for-75 match with `S2` `75/75`!**
   - `10.4230/LIPIcs.CSL.2017.25` → `W2759606100` (`2017`, `c=7`, `by_yr`: `2022:1` — see Residuals; `S2` returned `3/3`).
   - `10.1016/j.jlamp.2023.100929` (*JLAMP*'24 probabilistic SOS survey) → `W4388640038` (`c=4`, `2026:3, 2024:1`, `oa=None`).
   - `10.1007/s00236-019-00355-5` (*Acta Inform.*'20, Gazda–Fokkink–Massaro) → `W2994004239` (`c=11`, OA Springer PDF — scanned below!).
4. **`Semantic Scholar` (`200 OK`):**
   - **`DOI:10.1145/963927.963929`: `75/75, next=None`** (exact match with `OA c=75`; inspected all `2017–2026` citers: `2026` *IPL* `10.1016/j.ipl.2025.106596` random processes branching bisim., `2025` `2510.24206`, `2023` *JLAMP* `100929`, `2023` `2309.07304`, `2020` *TCS* `10.1016/j.tcs.2019.09.037`, `2019` *Acta Inform.* `00355-5`, `2019` `1908.06550`, `2019` `1912.05616`, `2019` `2402.00973`, `2018` `FACS`, `2018` `JCSS`, `2017` `1711.04240`, `2017` `1709.03245`, `2017` `CSL.2017.25`, `2017` `CONCUR.2017.15`, `2017` `1707.04124`, `2017` `1704.03160`, `2017` `1701.08330`).
   - **`DOI:10.4230/LIPIcs.CSL.2017.25`: `3/3, next=None`** (`Castiglioni–Tini 2020`, `1704.03160`, `1604.07530`).
5. **Full-text OA PDF & `.src` scans (independent of G1):**
   - **`10.1007/s00236-019-00355-5` (`ACTA2020`, 23 pp., 58,203 chars, PDFKit):** `0` hits on `lookahead`, `equivalence format`, `0204039`, `963929`; `2` background hits on `decorated trace` (bib ref `[7]`).
   - **`2510.24206.src` (`EPTCS 433.6`, 2025, *Unique Solutions of Guarded Recursive Equations*):** `13` hits — explicitly rules out lookahead throughout (*"Because of this I rule out lookahead in this paper"*).
   - **`1908.06550.src` (*Divide and Congruence III*, `I&C` 2019):** `5` hits — explicitly assumes `ntyft`/`ntyxt` without lookahead.
   - **`1704.03160.src` (`LICS` 2017, *Lean and full congruence formats for recursion*):** `4` hits — standard background definitions + bib citation to `CSL 2017`.
6. **`OCv2` / `CR` (`CSL 2017`):** `OCv2` `0`; `CR` `404` (LIPIcs metadata gap).
7. **`HexagonMath` (`200 OK`):** `0204039`/`Glabbeek`/`decorated trace` → `0`; `Fokkink` → `1` (`2612.03525`, search-and-rescue backjumping, unrelated).
8. **`Palomar CC0` (`200 OK`):** `0204039`/`Glabbeek`/`decorated trace` → `0`; `Fokkink` → `2` (`PALOMAR-2026-09-01-000012` golden family, `000008` morphic numbers — both unrelated).
9. **`ZN` / `DC` / `HAL` / `FS POST` (`200 OK`):** `ZN` `0`/`0`; `DC` (`0204039` 4 GBIF biodiversity downloads; `"equivalence format"` 2 TACAS'27 quantum-protocol artifacts); `HAL` `0`/`0`; `FS` `0` / `5` unrelated.
10. **`GH search/issues` (`200 OK`):** `0204039` `13` unrelated PRs; `ready simulation equivalence safe` `8,466` generic keyword matches (top 5 unrelated); `trureturing`/`1337isnot1337`/`LuminaBench`/`Toolbloxindex`/`aliromman/math` with `Glabbeek` → `0/0` across all 5 repos.
11. **`search_web` (`2` queries):** confirmed `10.1016/j.jlamp.2023.100929` (probabilistic SOS survey) and `10.1007/s00236-019-00355-5` (operator modal characterizations, full-text cleared above); no disproof of the `RS`/`RT`/`R` lookahead equivalence formats found.

## Residuals / Disclosures
- `OpenAlex filter=cites:` `HTTP 429` (`~2026-12-23T04:40Z`): `W2759606100` (`CSL 2017`) shows `c=7` (`2022:1`) vs `S2` `3/3`, so 4 older/unindexed citers of `CSL 2017` (incl. `2022:1`) were not enumerated directly via OA.
- Paywalled/unscanned non-arXiv citers (`10.1016/j.jlamp.2023.100929`, `10.1016/j.ipl.2025.106596`, `10.1016/j.tcs.2019.09.037`, older *TCS*/*ENTCS*/*Comput. J.* citers, *ACM TOCL*'04 VoR), `Bloom` tail entries in `isitsolved_watch.py`, and `DBLP` (Anubis PoW) were not full-text scanned.
- Temporary PDF/text files for `ACTA2020` in `/tmp/` were removed immediately after inspection.
