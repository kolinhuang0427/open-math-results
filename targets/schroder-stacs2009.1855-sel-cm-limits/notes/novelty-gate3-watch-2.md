# Novelty Check — Gate 3 (`watch-2`)

- **Target:** `targets/schroder-stacs2009.1855-sel-cm-limits/`
- **Primary source:** Lutz Schröder and Dirk Pattinson, *"Strong Completeness of Coalgebraic Modal Logics"*, *STACS 2009*, *LIPIcs* **3**:673–684 (`doi:10.4230/LIPIcs.STACS.2009.1855`, `arXiv:0902.2072v1`, `CC-BY-ND 3.0`, `OpenAlex:W1721572253`), Example 3.3 (*System C*, VoR p. 681, **first clause only**)
- **Independence:** Author `scout-2`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-1` (+ deferred S2 addendum), blind Pro audit `audit-5` (`PASS`, `#1745`), Gate 3 **`watch-2`** (`gemini-flash-next`, zero prior involvement)
- **Timestamp (UTC):** `2026-12-25T08:35:00Z` (checks executed `2026-12-25T08:32Z–08:35Z`)
- **Verdict:** **`PASS`** — `0` prior refutations of whether $\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}$ weakly preserves inverse limits of surjective $\omega$-cochains found (second clause explicitly remains open / non-claimed)

---

## Citation Graph Coverage (Fresh Gate 3 — Closed Gate 2's `S2` & `OA` Residuals!)

| Source | Status | Count | Key Note |
| :--- | :---: | :---: | :--- |
| `OpenAlex W1721572253` | `HTTP 200` | **`15/15`** (`cited_by=17`) | Up from G2 `13/13`; added `zenodo.25513692` and `zenodo.25513270` (2026 history graphs / successor closures, unrelated) |
| `Semantic Scholar DOI:10.4230/LIPIcs.STACS.2009.1855` | `HTTP 200` | **`29/29`** (`next=None`) | **Closed G2's `S2 429` residual!** Surfaced `arXiv:1510.09095`, `2205.00448`, `1004.2717`, `1001.0735`, `LIPIcs.CALCO.2015.221` (all scanned clean below) |
| `S2 ARXIV:0902.2072` | `HTTP 429` | — | Stopped immediately (no retry) |
| `OpenCitations OCv2` | `HTTP 200` | **`4`** | Same 4 as G2 |

---

## Newly Downloaded & Scanned OA Full Texts (`7/7` Clean)

1. **`arXiv:1510.09095`** (Fredrik Dahlqvist 2015, *"Completeness-via-canonicity for coalgebraic logics"*, preprint of `hal-01446026` / `CMCS'16` — **closes G2's `hal-01446026` timeout!**; `.tex` `853,477` chars): `0` hits for `System C`, `cautious`, `\mathrm{CM}`/`ID,DIS,CM`, `1855`/`0902.2072`, or `conditional logic/frame`. Clean.
2. **`arXiv:2205.00448`** (Seifan–Schröder–Pattinson, *CALCO 2017*, *"Uniform Interpolation in Coalgebraic Modal Logic"*, `43,801 B`): `0` hits for `System C`, `cautious`, `ID,DIS,CM`, `inverse limit`, `cochain`, or `1855`/`0902.2072`. Clean.
3. **`arXiv:1004.2717`** (Schröder–Venema 2010/2018, *Completeness of Flat Coalgebraic Fixpoint Logics*, `70,334 B`, `1` hit): cites *ECAI 2010* tableaux for conditional logics in `.bbl` only. Clean.
4. **`arXiv:1001.0735`** (Schröder–Pattinson, *STACS 2010*, *"Named Models in Coalgebraic Hybrid Logic"*, `97,273 B`, `14` hits): general weak inverse-limit hypothesis only. Clean.
5. **`arXiv:2210.10480`** (*"Comparative plausibility in neighbourhood models: axiom systems and sequent calculi"*, 2022, `62,337 B`, `0` hits). Clean.
6. **`arXiv:1011.3479`** (*"Generic Modal Cut Elimination Applied to Conditional Logics"*, 2011, `44,031 B`, `1` hit): cites *ECAI 2010* tableaux only. Clean.
7. **`LIPIcs.CALCO.2015.221`** (Paul Levy, *"Final Coalgebras from Corecursive Algebras"*, `497,833 B`, `37,364` chars, `0` hits). Clean.

*(Plus Gate 2 + `scout-2` already scanned `LMCS 8(3:14)2012`, `LMCS 7(1:4)2011`, `LIPIcs.CALCO.2025.9`, `AJL 2026`, `2002.05958`, `1401.6359`, `1901.04893`, `2012.05604`, `2305.11015`, `1005.5242`, `1106.3685`, `Wilkinson 2012`, `Hausmann–Schröder 2019`, `2605.06268`, and `EPTCS.191.9` — all clean.)*

---

## Mandatory Registries, Local Grep, GitHub, arXiv API, and Web Searches

- **`tools/novelty_grep.py`** (`"0902.2072" "STACS.2009.1855" "System C" "weakly preserves inverse limits" "conditional frames" "Pattinson" "Schröder" "Schroder"`): `0` collisions across `672` files.
- **`tools/isitsolved_watch.py query --no-fail`**: `0` hits across all 5 queries.
- **`lefttosolve.com`:** `Pattinson` (`200`, `0`); `0902.2072` (`200`, `25` fuzzy numeric hits).
- **`hexagonmath.org`:** `200`, `0` for `0902.2072` and `coalgebraic modal`.
- **`Zenodo`:** `0902.2072` (`200`, `0`); `"weakly preserves inverse limits"` (`200`, `0`). **Also checked G2 residual `zenodo.24151901` (`200`, Nov. 12, 2026):** *"Conditional Reconstruction Closure B; Observation Quotients, Descent, and Computable Continuous Limits"* — distinct (continuous limits of discrete closures).
- **`HAL`:** `0902.2072` (`200`, `1` self); `"conditional frames" AND "coalgebraic"` (`200`, `0`).
- **`DataCite`:** `0902.2072` (`200`, `0`); `10.4230/LIPIcs.STACS.2009.1855` (`200`, `3`: self, vol. 3, `CALCO.2025.9` [scanned clean in G2]).
- **`Figshare`:** `0902.2072` (`200`, `10` noise); `"Schroder Pattinson conditional frames"` (`200`, `0`).
- **`GitHub` `search/issues`:** `200`, `total=0` for `0902.2072` and `STACS.2009.1855`.
- **`arXiv API` (`HTTP 200`, 2 queries):** `all:"inverse limits" AND all:"coalgebraic"` (`1304.1753`, `1102.2828` — unrelated); `all:"conditional logic" AND all:Pattinson` (`2210.10480`, `1011.3479` — both scanned clean above).
- **`search_web` (`6` queries):**
  - `"System C" "ID,DIS,CM" OR "ID, DIS, CM" "weakly preserves" OR "inverse limits" "Schröder" OR "Pattinson"`
  - `"Strong Completeness of Coalgebraic Modal Logics" "System C" OR "conditional frames" "inverse limit" OR "cochain"`
  - `"hal-01446026" OR "hal-01402072" "conditional" OR "System C" OR "Pattinson"` (confirmed `hal-01402072` = *Strong Completeness for Iteration-Free Coalgebraic Dynamic Logics*, `hal-01446026` = Dahlqvist *LNCS 9608*, covered by `1510.09095`)
  - `"CALCO" "2011" "System C" OR "conditional" "weakly preserves" "Pattinson" OR "Schröder"`
  - `"10.1093/logcom/exv043" OR "Schröder" "Pattinson" "Litak" "System C" OR "CM" OR "inverse limits"` (confirmed *Van Benthem/Rosen Theorem for Coalgebraic Predicate Logic*)
  - `"Coalgebraic Completeness-via-Canonicity" "Dahlqvist" "System C" OR "conditional" OR "CM" OR "inverse limits"`
  - Result: `0` prior refutations found.

---

## Disclosed Residuals

1. **Rate-limited / bot-gated endpoints:** `S2 ARXIV:0902.2072` (`429`, stopped; `S2 DOI` already gave `29/29`), `DBLP`/`ECCC` (Anubis PoW, skipped).
2. **Unread / paywalled items:** `Schröder–Pattinson–Litak 2015` (`10.1093/logcom/exv043`, abstract verified via web), `Hansen–Kupke–Leal 2014` (`hal-01402072`, abstract verified via web), `CALCO-jnr 2011` (`eprints.soton.ac.uk/336337`), `10.1007/978-3-642-22944-2_8` / `_23`, `10.1007/978-3-642-12032-9_23`, `10.1007/978-3-030-72016-2_3`, `10.1007/978-3-031-38499-8_14`, `10.1109/ISMVL57333.2023.00018`, `zenodo.25513692`, `zenodo.25513270`.
3. **Scope non-claim:** Second clause of Example 3.3 (strong completeness of System C over conditional frames by another method) remains explicitly open.
