# Gate 3 Novelty Audit — `mundhenk-stacs2011.368-superint-2var-mc` (`watch-4`)

- **UTC timestamp:** `2026-12-25T08:52Z`
- **Reviewer:** `watch-4` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and auditor `audit-2`; zero prior involvement)
- **Target:** Martin Mundhenk & Felix Weiß, *"The model checking problem for propositional intuitionistic logic with one variable is AC1-complete"*, *STACS 2011*, *LIPIcs* **9**:368–379 (`doi:10.4230/LIPIcs.STACS.2011.368`, `CC-BY-NC-ND 3.0`; `arXiv:1012.3828v1..v3`), §7 p. 378 (exact complexity of `MC` for 2-variable superintuitionistic logics between `CL` and `KC_2`, specifically `LC_2`; proved `NC^1`-complete for `LC_k`, all `L ⊇ LC`, all `BD_d`, and all `k`-tabular superintuitionistic logics; non-`k`-tabular logics between `KC_2` and `LC_2` left open).
- **Verdict:** **PASS** (`0` prior proofs of `NC^1`-completeness for `LC_2` / `BD_d` / `k`-tabular superintuitionistic logics found; **closes Gate 2's `OpenAlex` residual** [`STACS'11 0/0`, `arXiv:1012.3828 8/8`, `RP'10 10/10`, `CC'13 8/8`]; **`4` OA PDFs `PDFKit`-scanned clean** incl. `arXiv:1012.3828` [*Comput. Complex.* 2013], `BEATCS 2013` 41-page survey, `LMCS 8(2:3)2012`, and `arXiv:1504.04708`; all registries, `GitHub`, `arXiv API`, `novelty_grep` `0/672`, and 3 web queries clean; **journal-version & thesis residuals disclosed below**).

## 1. Journal-Extension Disclosure (for `TARGET.md` Metadata)
- `TARGET.md` line 12 states *"no paywalled journal extension"*; `OpenAlex` surfaced **`10.1007/s00037-013-0062-z`** (*Computational Complexity*, 2013, *"An AC¹-complete model checking problem for intuitionistic logic"*), whose OA version linked by OpenAlex is `arXiv:1012.3828v3` (`19` pp., `PDFKit`-scanned clean below — §6 Conclusion proves only `IPC_0`, `IPC_1`, and 1-variable superintuitionistic logics `NC^1`-complete, NOT `LC_2` / `BD_d` / `k`-tabular).

## 2. Local Dedup
- `tools/novelty_grep.py "STACS.2011.368" "1012.3828" "superintuitionistic" "LC_2" "KC_2" "BD_d"`: **`0` lines across `0/672` local files**.

## 3. Citation Graph Audit (Closes Gate 2 OpenAlex Residual)
- **`OpenAlex` (`HTTP 200`):**
  - `STACS'11` (`W2098830699`): `0/0`.
  - `arXiv:1012.3828` / `CC'13` (`W2072923153`): `cited_by_count=8`, **`8/8` returned**.
  - `RP'10` precursor (`W1510869908`, `10.1007/978-3-642-15349-5_10`): `cited_by_count=12`, **`10/10` returned**.
- **`OpenCitations v2`:** `HTTP 200`, `1` citation (`arxiv:1012.3828v1`).
- **`S2` (`ARXIV:1012.3828`):** **`HTTP 429`** (stopped immediately without retrying; G2 already got `S2 DOI: 1/1`).

## 4. Full-Text OA PDF Scans (`PDFKit`, `4` PDFs, `0` Hits on `LC_2` / `BD_d` / `k`-tabular `NC^1`-Completeness)
1. **`arXiv:1012.3828`** (`arx_1012_3828.pdf`, `517,636` B, `19` pp., journal version `10.1007/s00037-013-0062-z`) — `0` hits for `LC_2`, `KC_2`, `BD_d`/`bounded depth`, `locally tabular`/`k-tabular`; §6 Conclusion proves only `IPC_0`, `IPC_1`, and *one-variable* superintuitionistic logics. Clean.
2. **`BEATCS 2013`** (`beatcs13.pdf`, `606,423` B, `41` pp., Meier–Mundhenk–Müller–Vollmer, *Complexity of Model Checking for Logics over Kripke models*) — `0` hits for `LC_2`, `KC_2`, `BD_d`, `locally tabular`, `superintuitionistic`; §4 covers `IPC_0`, `IPC_1`, `IPC_2`, `KC_2`, `S4` only. Clean.
3. **`LMCS 8(2:3)2012`** (`lmcs8_3.pdf`, `373,534` B, `29` pp., Mundhenk–Weiß, *Intuitionistic implication makes model checking hard*) — `KC_2=14`, `0` hits for `LC_2`, `BD_d`, `locally tabular`. Clean.
4. **`arXiv:1504.04708`** (`arx_1504_04708.pdf`, `435,554` B, `37` pp., *The model checking fingerprints of CTL operators*) — `hits={}`. Clean.

## 5. Mandatory Registries, `GitHub`, `arXiv API` & Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `STACS.2011.368` `{}`, `superintuitionistic` `{}`; `Mundhenk` `4` unrelated (`IIS-C-3479`, `IIS-C-5702/5707/5708` — distinct `1107.1963` implicational fragments).
- **`hexagonmath.org` (`/api/v1/works`):** `STACS.2011.368` `0`, `1012.3828` `0`, `superintuitionistic` `0`, `Dummett logic model checking` `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `[]`.
- **`Zenodo`:** `"1012.3828"` `0`, `"STACS.2011.368"` `0`; `"superintuitionistic" "model checking"` `1,604` broad noise.
- **`Figshare`:** `'1012.3828'` `5` unrelated noise; `'superintuitionistic model checking'` `0`.
- **`DataCite`:** `STACS.2011.368` `0`; `1012.3828` & `superintuitionistic` timed out (disclosed residual).
- **`HAL`:** `"1012.3828"` `0`; `"superintuitionistic" "model checking"` `1` (`hal-00573610`, the STACS'11 deposit itself).
- **`GitHub` issues:** `"1012.3828"` `0`, `"STACS.2011.368"` `0`, `"superintuitionistic" "LC_2"` `0`.
- **`arXiv API` (`HTTP 200`):** `all:"superintuitionistic" AND all:"model checking"` `1` (`1012.3828v3`); `au:Mundhenk AND all:intuitionistic` `2` (`1107.1963v3`, `1012.3828v3`).
- **`search_web` (`3` fresh queries):** Mundhenk–Weiß `LC_2`/`KC_2` 2011–2026, `NC^1-complete` Dummett/Gödel/bounded-depth/locally-tabular model checking, `lefttosolve` `1012.3828`/`STACS.2011.368` — `0` prior resolutions.

## 6. Disclosed Residuals
1. **Unread thesis & paywalled/institutional citers:** **Felix Weiß (2013) PhD thesis**, *Die Komplexität der Formelauswertung in intuitionistischen Logiken* (`db-thueringen.de/receive/dbt_mods_00021840` — no direct PDF links exposed in static HTML, not bypassed; highest-priority residual to note), `10.1016/j.ipl.2015.01.003` (*primal logic with disjunction*), `10.1080/11663081.2021.1901560` (*complexity of S4.2*), `10.1007/978-3-642-15349-5_10` (*RP 2010* precursor), `10.15488/11353` (*Descriptive complexity of circuit-based counting classes*), `tel-01743857` (HAL), `MEICI 2019` / `ICMCS 2018` (RGPS meta-model), `TIME 2015`.
2. **Rate-limits / timeouts:** `S2 ARXIV:1012.3828` `HTTP 429` (stopped); `DataCite` timeouts on `1012.3828` and `superintuitionistic`; `ZN` `1,604` broad noise; `OA` `2/12` gap on `RP'10`.
3. `isitsolved.com` API cap limits apply.
