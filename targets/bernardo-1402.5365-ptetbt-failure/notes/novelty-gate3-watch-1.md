# Novelty Gate 3 — `bernardo-1402.5365-ptetbt-failure` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T09:09:28Z`
- **Checker:** `watch-1` (strictly independent of owner `scout-1`, Gate 1 `check-1`, Gate 2 `watch-4`, prescreen `scout-4`, and Pass-2 Pro auditor `audit-2`)
- **Verdict:** **`PASS`** (`0` prior resolutions of Bernardo–De Nicola–Loreti *LMCS* 2014 §7 conjecture on $\sim_{\mathrm{PTe\text{-}tbt+sf}}$ / $\sim_{\mathrm{PTe\text{-}tbt,dis+sf}}$ vs. $\sim_{\mathrm{PF}}$ / $\sim_{\mathrm{PF,dis}}$; closed Gate 2's `arXiv:1808.08649` `429`, `lmcs:9713`/`lmcs:4641` `tbt` visual-check, and *ICTCS 2020* `ceur-ws.org/Vol-2756/paper_25.pdf` residuals!)

---

## 1. Independence & Target Verification

- `notes/` contained `check-check-1.md` (`check-1`), `novelty-gate2-watch-4.md` (`watch-4`), and `prescreen-scout-4.md` (`scout-4`); zero prior involvement by `watch-1`.
- Target (`TARGET.md`, updated `2026-12-25` after `audit-2` Pass-2 `PASS`): **`NO`** — both halves of §7 conjecture fail, for deterministic schedulers and randomized `ct` schedulers under both `Res_max` / root-halting (`(s_1, s_2, T)`) and literal partial-halting `Res^{ct}` (`(s'_1, s'_2)`).
- Primary source: *LMCS* `10(1:16):1–42` (2014), `doi:10.2168/LMCS-10(1:16)2014`, `arXiv:1402.5365`, `CC-BY-ND 2.0`.

---

## 2. Citation Graph Verification

- **OpenAlex (`W2092604016`):** `HTTP 200`, `cited_by_count=33`, `meta.count=32`, **`32/32` returned** (sorted by `publication_year:desc`; top 15 newest 2020–2026 verified, including `W7141318983` `10.1016/j.tcs.2026.115928` = `arXiv:2507.19886` [scanned clean in G2], `W2949392059` *TCS 2025* convex language semantics, `W4403228722`/`W4403229043` quantum testing 2024, `W3117662432` Bernardo *ICTCS 2020* [scanned clean below]).
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, **`16/16` citing items** (matches Gate 2).
- **Semantic Scholar (`S2`):** `HTTP 429` (stopped immediately without retry; Gate 2 captured `39/39` citers).
- **Crossref:** `HTTP 429` (stopped immediately without retry).

---

## 3. Closed Gate 2 Full-Text Residuals (`4` Full PDFs via Swift `PDFKit`)

1. **`arXiv:1808.08649`** (Valentina Castiglioni, *Trace and Testing Metrics on Nondeterministic Probabilistic Processes*, *EPTCS 276.4*, 18 pp., 61,390 chars — **closed G2's `429` residual**): `tbt=137`, `trace-by-trace=18`, `bernardo=4`, `maximal computation=1`, **`pf=0`**, **`conject=0`**, **`fail*=1`** (background remark on *must* testing). Studies behavioral *metrics* (`h_{Tr,tbt}`, `h_{Te,tbt}` vs. supremal metrics); `coincid=4` concerns trace metrics coinciding between `det` supremal and `rand` `tbt` — **never** addresses adding failure probabilities to `PTe-tbt` vs. `PF`/`PF,dis`. **Clean.**
2. **`ceur-ws.org/Vol-2756/paper_25.pdf`** (Marco Bernardo, *Extending Backward Compatibility of Probabilistic Testing via Coherent Resolutions*, *ICTCS 2020*, 15 pp., 42,001 chars — **closed G2 unread residual**): `pte-tbt=0`, `tbt=0`, `pf,dis=0`, `failure prob=0`, `conject=0`, `coincid=4` (background on [6]). Focuses solely on coherent resolutions for backward compatibility of testing equivalences. **Clean.**
3. **`lmcs.episciences.org/9713/pdf`** (Bonchi–Sokolova–Vignudelli, *LMCS* `18(2:21)2022`, 66 pp., 161,018 chars — **closed G2 `tbt: 8` flag**): **`tbt=0`**, `pte-tbt=0`, `pf,dis=0`, `failure prob=0`, `conject=0`, `bernardo=2` (bibliography `[BDL14a/b]` only). Gate 2's zlib byte-stream hits were compressed random-byte artifacts. **Clean.**
4. **`lmcs.episciences.org/4641/pdf`** (Castiglioni–Gebler–Tini, *LMCS* `14(2:18)2018`, 51 pp., 125,955 chars — **closed G2 `tbt: 4` flag**): **`tbt=0`**, `pte-tbt=0`, `pf,dis=0`, `failure prob=0`, `conject=0`, `bernardo=1` (bibliography only). Gate 2's zlib hits were compressed random-byte artifacts. **Clean.**

- **`sacs_2020`** (`info.uaic.ro/.../XXX1_3-3.pdf`): `HTTP 404` (dead URL, disclosed below).

---

## 4. Mandatory Registries, Local Grep, `arXiv API`, `GitHub` & Web

| Source | Exact Query | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"1402.5365"`, `"PTe-tbt"` | `0/672`, `0/672` |
| `tools/isitsolved_watch.py query --no-fail` | `1402.5365`, `trace-by-trace probabilistic` | `{}`, `{}` |
| `lefttosolve.com` | `1402.5365`, `probabilistic testing failure` | `HTTP 200`; `5` fuzzy hits each (`0` relevant) |
| `hexagonmath.org` | `1402.5365`, `PTe-tbt` | `HTTP 200`; `total=0`, `total=0` |
| `api.datacite.org` | `1402.5365`, `LMCS-10(1:16)2014` | Read timeout (`20s`, matches G2) |
| `api.archives-ouvertes.fr` (`HAL`) | `"1402.5365" OR "PTe-tbt" OR "LMCS-10(1:16)2014"` | `HTTP 200`; `numFound=0` |
| `zenodo.org` | `"1402.5365"`, `"PTe-tbt"` | `HTTP 200`; `total=0`, `total=0` |
| `api.figshare.com` (POST) | `1402.5365`, `PTe-tbt` | `HTTP 200`; `5` noisy numeric hits (`0` relevant); `0` |
| `arXiv API` | `all:"PTe-tbt" OR all:"PF,dis" OR (au:bernardo AND all:"failure probabilities")` | `HTTP 200`; `1` unrelated quantum coding hit (`quant-ph/0307095v2`) |
| `api.github.com` | repos `1402.5365`, issues `"1402.5365" OR "PTe-tbt"` | `HTTP 200`; `0`, `0` |

- **`search_web` (`5` queries):** including Bernardo's 2022 *Foundations and Trends in Programming Languages* monograph (*"Probabilistic Trace and Testing Semantics: The Importance of Being Coherent"*), `"PTe-tbt+sf"` / `"PTe-tbt,dis+sf"`, `"PF,dis"`, and `"10.2168/LMCS-10(1:16)2014" 2024..2026`. **0 hits** reporting a proof or refutation of the §7 failure-probabilities conjecture.

---

## 5. Disclosed Residuals

1. **Monograph / paywalled citers unread in full:** Marco Bernardo's *FnTPL 2022* monograph (*"Probabilistic Trace and Testing Semantics: The Importance of Being Coherent"* — found via web search, paywalled/no OA PDF retrieved), `W2949392059` (*TCS 2025* ScienceDirect AM link), `W4403228722`/`W4403229043` (quantum testing 2024), *EPEW 2019* / *QEST 2020* / *QEST 2014* / *TCS 2014* / *TCS 2020* / *JLAMP 2018, 2024, 2026*, *SACS 2020* (`404` on OA PDF URL), `10.1007/978-3-662-45198-4_4`.
2. **API gaps:** `S2 HTTP 429` & `Crossref HTTP 429` (stopped immediately; G2 had `S2 39/39`); `OpenAlex` `32/33` indexed citing works returned (`1` gap); `DataCite` timed out (`20s`).
3. **`DBLP`:** skipped (Anubis PoW).
