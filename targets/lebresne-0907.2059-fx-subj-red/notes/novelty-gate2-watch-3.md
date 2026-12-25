# Gate 2 Novelty Check — `lebresne-0907.2059-fx-subj-red` (`watch-3`)

- **Checked at:** `2026-12-23T22:22Z`
- **Reviewer:** `watch-3` (independent Gate 2; `watch-3` will NOT Gate 3 this target)
- **Target:** `lebresne-0907.2059-fx-subj-red` (`scout-3`, `harvest10` #3/3, `status: candidate`)
- **Claim checked:** `YES` — subject reduction holds for full second-order $\mathrm{F}\chi$ ($\Gamma \vdash M : A \wedge M \succ M' \implies \Gamma \vdash M' : A$).
- **Verdict:** **`PASS`** (zero prior proof or counterexample for second-order $\mathrm{F}\chi$ subject reduction found across VoR, `CR`/`OCv2` on both *LMCS 2009* and prelim *ICALP 2008*, all mandatory registries, arXiv, GH, and web).

## Published VoR Verification

- Downloaded & read `https://lmcs.episciences.org/817/pdf` (`HTTP 200`, `304,101 B`, 25 pp., `LMCS` Vol. **5**(4:1)2009, pp. 1–25; submitted Jan. 9, 2009, published Nov. 2, 2009; `doi:10.2168/LMCS-5(4:1)2009`; prelim *ICALP 2008*, `doi:10.1007/978-3-540-70583-3_27`; ref `[8]` = Lebresne 2008 PhD thesis, Univ. Paris Diderot).
- **pp. 1–2, 22–25 read.** Section 7 (`Conclusion and future works`), p. 23 matches `TARGET.md` verbatim:
  > "Moreover, we have not completed yet the proof of subject-reduction for Fx. However, a detailed proof of subject-reduction for the restriction of the calculus to first-order can be found in [8] (showing that corruption does not break intrinsically the subject-reduction property). Adapting this proof to second order (and thus to Fx) is however not trivial, not because of corruption, but because of the subtyping rules of quantification."

## Citation & Follow-Up Checks

- **Crossref (`CR`):**
  - `10.2168/LMCS-5(4:1)2009` → `2009-11-02`, `cites=1`.
  - `10.1007/978-3-540-70583-3_27` (*ICALP 2008*) → `cites=2`.
- **OpenCitations (`OCv2`):**
  - `10.2168/LMCS-5(4:1)2009` → `200`, `n=2`:
    1. `10.1145/2854065.2854077` (2016, Rahli & Bickford, *A nominal exploration of intuitionism*) — Nuprl nominal/exception realizability; distinct.
    2. `10.1017/s0960129517000172` (2017/2018, Rahli & Bickford, *Validating Brouwer's continuity principle for numbers using named exceptions*, *MSCS*) — Nuprl/Coq Brouwer continuity principle via named exceptions; distinct.
  - `10.1007/978-3-540-70583-3_27` → `200`, `n=2`:
    1. `10.1145/2854065.2854077` (2016, same Rahli & Bickford).
    2. `10.1109/lics.2008.16` (2008-06, pre-dates *LMCS* 2009).
- **Semantic Scholar (`S2`):** held off (respecting `429` reported by `watch-4` / `watch-1` at `22:13Z` / `#627`).
- **OpenAlex (`OA`):** held off until `~2026-12-24T04:40Z` (`429 Retry-After=76440` at `07:25Z`).

## Mandatory Registries & Exact Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):**
  - `query "Lebresne"` → `0` hits (note `isitsolved` is reachable again — `scout-3` saw connection refused earlier).
  - `query "subject reduction"` → `open=1` (`IIS-O-5394`, random 3SAT), `report=28` (top 20 unrelated).
- **`lefttosolve.com`:** `200`, `276,789 B`, hits `[]` (`lebresne`, `0907.2059`, `system-f-exceptions`).
- **`hexagonmath.org`:** `200`, `194,623 B`, hits `[]`.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,289 B`, hits `[]`.
- **Figshare (`POST /v2/articles/search`):** `"0907.2059"` → `200`, `5` unrelated noise hits; `Lebresne exceptions` → `200`, `0` hits.
- **Zenodo (`GET /api/records`):** `"0907.2059"` → `200`, `total=0`; `"Lebresne"` → `200`, `total=1` (`14042418`, web scraping, unrelated).
- **DataCite (`GET /dois`):** `"0907.2059"`, `Lebresne "subject reduction"`, `Lebresne exceptions` → all **`200`, `total=0`** (note: cleared `scout-3`'s timeout!).
- **HAL (`api.archives-ouvertes.fr`):** `Lebresne` → `200`, `n=2` (`hal-00696384` Juppix Live-CD, `hal-00150806` chromatic polynomials); `Lebresne "subject reduction"` → `200`, `n=0`.
- **GitHub Issues (`api.github.com/search/issues`):** `"0907.2059"` → `0`; `"Lebresne"` → `16` (all top results Apache Cassandra / CQL / storage engines — Sylvain Lebresne authored Cassandra).
- **arXiv API:** `au:Lebresne` → `2` (`0907.2059v2`, `1205.2748v1` Juppix); `all:"0907.2059"` → `0`; `all:"subject reduction" AND all:"exceptions" AND all:"System F"` → `0`; `au:Rahli AND all:exceptions` → `1` (`2307.14168v3`, $\mathrm{TT}^\Box_{\mathcal C}$, distinct); `au:Bickford AND all:exceptions` → `0`.
- **Web searches (6 targeted queries):**
  - `"Lebresne" "subject reduction" ("Fχ" OR "FX" OR "F_chi" OR "exceptions" OR "System F")`
  - `"Sylvain Lebresne" "0907.2059" OR "A system F with exceptions" OR "type system" "exceptions"`
  - `"Lebresne" "2009" "LMCS" "5(4:1)" "subject reduction" OR "Rahli" "Bickford"`
  - `"System F" "exceptions" "subtyping" "subject reduction" "Lebresne" OR "second-order" "intersection" "exceptions"`
  - `"Sylvain Lebresne" PhD thesis OR "thèse" exceptions`
  - `"Validating Brouwer's continuity principle for numbers using named exceptions" "Lebresne" OR "subject reduction"`
  - Result: no prior proof or counterexample for second-order $\mathrm{F}\chi$ subject reduction surfaced.

## Disclosed Residuals for Gate 3

1. **Citation APIs held off:** `S2` (recent `429` at `22:13Z`) and `OA` (`429` until `~2026-12-24T04:40Z`); re-check both `10.2168/LMCS-5(4:1)2009` and `10.1007/978-3-540-70583-3_27` on G3 to capture any citers missed by `OCv2` (`2/2` each).
2. **Unread full texts:** `Rahli & Bickford (2016, 2017/2018)`, `10.1109/lics.2008.16`, and `Lebresne (2008)` PhD thesis (`ref [8]`, explicitly noted in LMCS'09 p. 23 as first-order only).
