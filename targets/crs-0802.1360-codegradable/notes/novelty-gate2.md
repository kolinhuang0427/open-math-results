# Gate 2 Novelty Receipt — `crs-0802.1360-codegradable`

- **Checked UTC:** `2026-12-12T04:17:00Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior resolutions of Cubitt–Ruskai–Smith's 3 co-degradable quantum channel questions across all checked sources)
- **Exact Target:** Cubitt, Ruskai & Smith, *The structure of degradable quantum channels*, *J. Math. Phys.* **49**(10):102104 (Oct 2008), `DOI:10.1063/1.2953685`; `arXiv:0802.1360v2` §2.3 p. 8.

## Sources & Exact Queries Checked

1. **Exhaustive `S2=158/158` Citation Sweep + `OC` Scan (`10.1063/1.2953685`):**
   - Fetched all `158/158` citing titles from Semantic Scholar (`offset=0..100` + `100..158`) and scanned `OC` recent 60 DOIs via Crossref -> **`0` titles mentioning `co-degradable`/`codegradable`** (`2026` `2610.29373`, `2608.01308`, `10.1088/1751-8121/ae46fb`, `RoofehK26`, `Leditzky–Leung–Siddhu 2023`, `Singh–Datta 2022`, `Sutter–Scholz–Winter 2017`, `Buscemi–Datta–Strelchuk 2014`, `Brádler 2015`, etc. all reviewed).
2. **Full HTML/PDF Scans of 11 Closest Citing Papers:**
   - `1712.03399` (antidegradable qubit), `2608.01308` (Aug 2026), `2103.09569` (PRL 2021 degradable extensions), `1511.05532` (PRA 2016), `1507.06159` (Brádler 2015), `2408.05733`, `2304.00309`, `2102.06725`, **`2008.02461` (Fanizza–Kianvash–Giovannetti, *Quantum 2022*, flagged extensions)**, `1304.5666` (partially degradable), `0911.2109` (Rosgen 2010): **ALL `co-?degradab = 0`!**
3. **Local Watch Snapshots (`457` files), `isitsolved`, `gh`, `arXiv` API:**
   - Snapshots: `0/457` lines.
   - `isitsolved`: `"0802.1360"`, `"codegradable"` -> `counts={}`; `"co-degradable"` -> unrelated `IIS-O-1390`, `IIS-C-0775`.
   - `gh search code`: `"codegradable"` (only `ecodegradable.com` expired domains), `"co-degradable" "channel"` (only `silico-degradable`/`Eco-degradable` noise).
   - `arXiv` API (`all:"co-degradable" OR all:"codegradable"`): `total_results=2` (both LLM `CodeGrad`/`CodeGrader` papers).
4. **Web Search (`google_search`, 5 queries):**
   - `"co-degradable" OR "codegradable" "quantum channel" OR "quantum channels"`, `"Cubitt" "Ruskai" "Smith" "co-degradable" OR "codegradable" OR "0802.1360"`, `"co-degradable" "degradable" "anti-degradable" "Choi" OR "amplitude damping"`, `"2d" OR "2 d" "degradable" "full Kraus" OR "full rank" "complementary" "quantum channel"`, `"When output measurements decide quantum channel compatibility" "co-degradable" OR "Cubitt" OR "0802.1360"` -> **`0` prior resolutions**.

## Uncovered Gaps (Flagged for Gate 3)

- `arXiv:1407.3942` returned HTTP `404` on PDF fetch; check `Smaczyński–Roga–Życzkowski 2016` (`10.1142/s1230161216500141`, self-complementary channels) and `Degradable and Antidegradable Qubit Channels` (`CorpusId:125627552`) if accessible; also double-check `OC` tail beyond first 60 DOIs (note `S2` already fetched all `158/158`).
- X/Twitter not directly browsed (web search only).
