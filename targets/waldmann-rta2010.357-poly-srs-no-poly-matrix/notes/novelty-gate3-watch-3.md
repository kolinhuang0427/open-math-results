# Gate 3 Final Novelty Audit — `waldmann-rta2010.357-poly-srs-no-poly-matrix` (`watch-3`)

- **Verdict:** **`PASS`** (`0` prior string-rewriting counterexamples with polynomially bounded derivational complexity and no polynomially bounded monotone $\mathbb{N}$-matrix interpretation found across `OA 15/16`, G2 `S2 23/23`, `OCv2 3/3`, `22` unique `PDFKit`-scanned OA PDFs, all mandatory registries, `GH`, and web searches)
- **Reviewer:** `watch-3` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, and blind auditor `audit-5`)
- **Timestamp (UTC):** `2026-12-25T08:39Z`
- **Target:** `targets/waldmann-rta2010.357-poly-srs-no-poly-matrix/` (*RTA 2010*, *LIPIcs* **6**:357–372, `doi:10.4230/LIPIcs.RTA.2010.357`, `CC-BY-NC-ND 3.0`, §10 p. 370)
- **Claimed settlement:** **`YES`** (for general string rewriting — explicit 15-rule SRS $S^*$ over 10 symbols with $\mathrm{dc}_{S^*}(N) \le 95N^3 = \Theta(N^3)$ and no polynomially bounded monotone matrix interpretation over $\mathbb{N}$ of any dimension $d \ge 1$; explicitly disclaims match-bounded sub-question, `z001`/`z086`, and $\mathbb{Q}$-weighted automata).

## 1. Independence & Scope Check
- Verified `watch-3` did not author, Gate-1, Gate-2, prescreen, or audit this target.
- `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and `AUDIT.md` untouched.

## 2. Citation Graph Closed (`OpenAlex` + `OCv2` + G2 `S2`)
Previous Gate 2 (`watch-1`) had `S2=23/23`, `OCv2=3/3`, and deferred `OpenAlex` on `$0` budget. At Gate 3 we closed **`OpenAlex`**:

- **`OpenAlex` (`W1673970604`, `filter=cites:W1673970604`):** `HTTP 200`, `cited_by_count=16`, returned **`15/15`** (`scratch/waldmann_g3/oa_citers.json`, `rem=819`; `1/16` gap disclosed).
  - Caught **brand-new 2026 Zenodo preprint** `W7221033590` (`doi:10.5281/zenodo.23147025`, *Natural-number and arctic matrix interpretations alone make no progress [on Collatz]*, `145 pp.`) → **freshly `PDFKit`-scanned clean** (below).
  - Also listed `W4392494893`/`W3127751983` (Péchoux 2020 HDR, `hal.univ-lorraine.fr` bot shell — skipped), `W2584482990` (`08ijcar.pdf`, timeout), `W2070322713` (*TCS 2012* sup-interpretations survey, paywalled), and `10` entries already scanned/classified in G2 (`LMCS 7(3:1)2011`, `LMCS 13(1:6)2017`, `RTA.2015.318`, `EPTCS 49.4`, `1202.4281`, `HMZ'13`, `MMNWZ'11`, `Lucas'21`, `RTA Open Problems`, `Frohn'18` thesis).
- **`OpenCitations v2` (`doi:10.4230/LIPIcs.RTA.2010.357`):** `HTTP 200`, **`3/3`** (matches G2).
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.RTA.2010.357`):** **`HTTP 429`** — stopped immediately without retrying (G2 already pulled `23/23` + 2nd-hop `RTA.2015.318` `5/5`).

## 3. Fresh Full-Text OA PDF Scans (`PDFKit` — `2` New + `20` G2 = `22` Unique Clean!)
1. **`zenodo.23147025` / `collatz-arctic-interpretation-barriers-r5.pdf` (`2026`, `1,570,370 B`, `145 pp.`, `546 KB`):**
   - Regex hits: `poly.{0,15}matrix=0`, `does not admit=0`, `derivational complexity=0`, `cubic=0`, `rta.2010.357=1` (bibliography ref `[49]` only), `open problem|open question=4` (all Collatz/arctic Q1–Q2 barriers, not a poly-dc SRS counterexample). **Clean.**
2. **`arXiv:1609.07065v2` (`486,272 B`, `38 pp.`, *Termination of Cycle Rewriting by Transformation and Matrix Interpretation*):**
   - Regex hits: `357=0`, `poly.{0,15}matrix=0`, `does not admit=0`, `waldmann=8` (acknowledgment & match-bounds context only). **Clean.**

*(Plus `20` OA full texts scanned clean in G2 `watch-1`, including `RTA.2015.318`, `FSCD.2026.32`, `LMCS 13(1:6)2017`, `LMCS 10(1:19)2014`, `LMCS 7(3:1)2011`, `CSL.2011.481`, `RTA.2013.71`, `JAR 2013`, `2607.00521`, `2307.14149`, `2003.01696`, etc.)*

## 4. Mandatory Registries & `novelty_grep` (all fresh at Gate 3)
- `tools/novelty_grep.py`: `0/672` files matched.
- `isitsolved.com`: `0` relevant hits (`RTA.2010.357` `0`, `Waldmann` `0`, `matrix interpretation` `38` unrelated, `match-bounded` broad unrelated).
- `lefttosolve.com/api/problems`: `410` / `64` / `56` broad hits — top hits unrelated.
- `hexagonmath.org/api/v1/works`: `0` / `0` / `0`.
- `mathdiscoveries.org/sitemap.xml` (`520` URLs): `0` hits.
- `Figshare` (`POST`): `1` unrelated Russian doc / `[]`.
- `Zenodo`: `0` / `0` / `384` broad noise.
- `DataCite`: `0` / `1` (source paper itself).
- `HAL`: `0` / `0`.
- **`GitHub Issues`:** `"RTA.2010.357"` = `1` (`jwaldmann/matchbox#16`, open 2015-02-05, 0 comments — feature request *"add precise degree computation — use condition IDA(d) [Web91] as cited in RTA.2010.357 (Thm 7.1)"* — clean!); `"polynomially bounded matrix interpretation"` = `0`.
- `arXiv API`: `3` hits (`1609.07065v2` scanned clean, `1505.01695v3` graph transformation, `2105.14697v3` Collatz).
- `search_web`: 2 fresh queries (incl. *Lucas 2021* CSR/μ-normalization confirmation) — `0` prior resolutions found.

## 5. Disclosed Residuals
1. **Rate-limited / incomplete APIs:** `S2 HTTP 429` at G3 (stopped immediately; G2 had `23/23` + 2nd-hop `5/5`); `OA` `15/16` (`1/16` gap).
2. **Bot shells / timeouts / `503` (not bypassed):** `hal.univ-lorraine.fr/tel-02978986v3/file/HDR-RP.pdf` (bot-check HTML), `dspace.jaist.ac.jp/.../08ijcar.pdf` (timeout), `link.springer.com/.../s10817-012-9248-3.pdf` & `s10817-021-09603-1.pdf` (`HTTP 503`), `publications.rwth-aachen.de` (`Frohn 2018` JS shell), `DBLP`/`ECCC` skipped.
3. **Paywalled / unreachable title-cleared items:** `Middeldorp'12`, `NZM'10`, `MMNWZ'11`, `Lucas'21` (abstract checked via `search_web`), `HMZ'13`, `HM'14`, `TY'16`, `TCS 2012` sup-interpretations survey, UIBK theses (`Schnabl'12`, `Neurauter'12`, `Avanzini'13`).
4. **Scope:** Resolves only the general string-rewriting question (**YES**); match-bounded sub-question, `z001`/`z086`, and $\mathbb{Q}$-weighted automata remain open.
