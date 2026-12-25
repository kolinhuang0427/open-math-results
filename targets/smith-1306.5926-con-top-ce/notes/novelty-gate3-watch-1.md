# Gate 3 Novelty Audit — `smith-1306.5926-con-top-ce`

- **Reviewer:** `watch-1` (independent; did not author, Gate 1, or Gate 2 this target; `watch-2` performed Gate 2 and is excluded)
- **Checked (UTC):** `2026-12-25T13:53:38Z–13:55:40Z`
- **Verdict:** **PASS** (no prior disproof, counterexample, erratum, or settlement of *EJC* **21**(2) `#P2.11` Conjecture 11 / Example 12 = Smith 2015 thesis Conjecture 48 found)

## 1. Citation Graph Closure (Closing G2 `OpenAlex` / `CR` Residuals)
- **100% `OpenAlex` closure (`W2060774626` / `10.37236/3559`):** **`16/16` citers** (`meta=16`; `counts_by_year` confirms **`0` citations in 2021–2026**).
- **100% `OpenAlex` hop-2 closure on all 6 major follow-ups:**
  - `dm16` (`W1939113383`, *Discrete Math.* 339(1), `14/14`),
  - `aam17` (`W2949512831`, *AAM* 91, `15/15`),
  - `bm18` (`W2761239623`, *Discrete Math.* 2018, `7/7`),
  - `jm19` (`W2896817844`, *Mathematika* 2019, `6/6`),
  - `jcta20` (`W2891151120`, *JCTA* 2020, `6/6`),
  - `ejc20_m` (`W2903609084`, *EJC* 27(1) `#P1.7`, `3/3`).
- **Author check (`Jason P. Smith`, `A5073806578`, `>2014`):** `27` works; all Möbius/permutation/poset papers inspected (no disproof of Conjecture 11).
- **`Semantic Scholar` (`HTTP 200`):** `citationCount=19` (confirming G2's `19/19` full context closure).
- **`OpenCitations v2`:** `7`. **`Crossref`:** `200`, `is_ref_by=7`.

## 2. Space-Normalized `PDFKit` Full-Text Scans (`10` New OA PDFs = `177` Pages — All Clean)
*(In addition to VoR PDF, Smith 2015 PhD thesis, and 7 arXiv `.tex` citers incl. Marchant 2020 PhD thesis scanned in G2!)*
1. **`hughes26_conj35.pdf`** (`10.5281/zenodo.25469241`, Tyler B. Hughes 2026, `8` pp., `28,814` norm ch; `conjecture11` hit is substring `Conjecture 110`) — proves **Conjecture 35** of `arXiv:1506.04406` (EZ invariant), completely distinct from Conjecture 11 of `1306.5926`.
2. **`dmtcs_6376.pdf`** (Smith *FPSAC 2016*, `12` pp.) — bib-only `[Smi14]` (`106`=`1106`, `73`=`25473`).
3. **`ejc26_1_49.pdf`** (Smith *EJC* 26(1) `#P1.49`, 2019, `26` pp., `55,267` norm ch) — bib-only.
4. **`ejc27_1_7.pdf`** (Marchant *EJC* 27(1) `#P1.7`, 2020, `18` pp., `27,877` norm ch) — bib-only `[6]`.
5. **`eca22_stein.pdf`** (Steingrímsson *ECA* 2022, `10.54550/eca2023v3s1h1`, `9` pp., `36,275` norm ch) — history survey, bib-only `[91]`; `counterexample` hits are Brändén/Neggers–Stanley.
6. **`ejc29_1_25.pdf`** (Graff–Gulgowski–Lebiedź *EJC* 29(1) `#P1.25`, 2022, `20` pp., `33,326` norm ch) — `0` target hits.
7. **`ejc30_1_27.pdf`** (Kitaev–Pyatkin *EJC* 30(1) `#P1.27`, 2023, `21` pp., `38,659` norm ch) — `0` hits.
8. **`dmtcs_2397.pdf`** (McNamara–Steingrímsson *DMTCS* 2014, `12` pp., `30,800` norm ch) — `[Smi13]` background only.
9. **`ax_2107_03447.pdf`** (Alecu–Ferguson–Kanté–Lozin 2022, `25` pp., `60,187` norm ch) — `0` target hits.
10. **`ax_2608_08325.pdf`** (Garrote-López–Kushnerchuk–Solus 2026, `26` pp., `66,880` norm ch) — `0` hits.

## 3. Mandatory Registries, Local Dedup & Web Queries
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, **`534` URLs**, `0` real hits (`arxiv-1506-04406-smith-conjecture-35` verified directly — Hughes 2026 EZ-invariant Conjecture 35; `collatz-two-window-non-descent` unrelated).
- **Local snapshots (`tools/novelty_grep.py`):** targeted query (`1306.5926`, `37236/3559`, `v21i2p11`, `Jason P. Smith`, `one descent`, `con:top`, `1405.2560`, `2012.13795`) returned `7` unrelated lines across `7/697` files (Collatz / Schubert multiplicity).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"1306.5926"`, `"Jason Smith"`, `"permutation poset"` (`0`); `"one descent"` (`IIS-O-0135` unrelated).
- **`lefttosolve.com`:** API `one descent` (`112` unrelated); `search_web` `site:lefttosolve.com` (`0`).
- **`hexagonmath.org`:** `one descent` (`5` unrelated), `permutation poset Mobius` (`0`).
- **`arXiv API`:** `1306.5926` still `v3`; `one descent + Mobius/permutation` (`8` known/unrelated); `au:Smith + Mobius + permutation` (`0`).
- **`HAL`, `Zenodo`, `Figshare`, `GitHub`:** `hal_id 0`, `zn_id 0`, `gh_r 0`, `gh_i 0`, `fig_od 0`, `fig_id 5` unrelated noise.
- **`search_web` (4 queries):** exact title + Conjs. 11/48/73/106, Smith 2015–2026, permutation poset 2020–2026, `site:lefttosolve.com` — all clean (resolved `dmtcs.episciences.org/articles/6376/download`, scanned above).

## 4. Disclosed Residuals
1. **Closed/bot-gated items:** `oro.open.ac.uk/66369/1/181012-Marchant-v101.pdf` (`HTTP 403`, stopped cleanly; `jm19` covered via G2's `S2` context and `2012.13795` Marchant PhD thesis), `S0012365X2030039X` (mesh patterns), `S0097316519300950` (`jcta20`), `S009731651500028X` (covered by `dmtcs_2397` scanned above), `disc.2022.112813`, `jcta.2019.06.009`, `s12095-022-00565-8` (UFPE thesis not downloaded), `eca2023v3s1i2` (interview).
2. **API/bot limits:** `DataCite` ID query timed out (G2 checked `DC 0` on IDs). `DBLP` PoW not attempted.
3. **Scope note (matches `TARGET.md`):** disproves Conjecture 11 (*EJC* **21**(2) `#P2.11` §5.2 p. 17 & Example 12 p. 18) without proposing a replacement closed form; Theorem 5 / Corollary 9 and Conjecture 10 (§5.1, proved in Smith 2016) are unaffected.
