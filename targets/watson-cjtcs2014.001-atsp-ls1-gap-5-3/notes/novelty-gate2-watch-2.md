# Gate 2 Novelty Check — `watson-cjtcs2014.001-atsp-ls1-gap-5-3`

- **Reviewer:** `watch-2` (independent of `scout-2`; excluded from Gate 3 on this target)
- **UTC:** `2026-12-24T17:57:14Z` (finalized after scanning `S2` citers `1405.0945`, `2612.35578`/`2612.04071`, `1312.5972`, and `1107.1265`)
- **Verdict:** **`PASS`** (0 real collisions found across `S2=3/3` + `OCv2=0/0` + `CR=0`, `CGGS` *Math. Program.* 2015 `S2=10/10` + `OCv2=1/1`, 4 full-text OA scans, all 7 registries, `arXiv API`, and `search_web`).

## 1. Primary Statement & Source Check

- **Published VoR:** Thomas Watson, *"Lift-and-Project Integrality Gaps for the Traveling Salesperson Problem"*, *CJTCS* 2014, Article 1 (`doi:10.4086/cjtcs.2014.001`). `https://doi.org/10.4086/cjtcs.2014.001` timed out (`HTTP 0` from sandbox — disclosed residual for G3 direct VoR quote check).
- **Preprint checked (`arXiv:1107.1265v1`, `.tex` 60,984 chars):** §Open Problems refers to overcoming the *"four deficiencies described in Section~\ref{tsp:sec:intro:results}"* of Theorem 1.1; the specific sentence *"Also, is the integrality gap lower bound of 3/2 (after one round) tight for the instance we use to prove Theorem 1.1?"* appears in the *CJTCS 2014* revision (`TARGET.md` cites §4 p. 18), not verbatim in the 2011 `v1` e-print.
- **License / OA:** Pure diamond OA (*CJTCS*, `CC-BY` confirmed in `search_web` snippet on `uchicago.edu`).

## 2. Local Dedup (`targets/`)

- Scanned `targets/` directory names and `TARGET.md` bodies (first 4,000 chars) for `cjtcs\.2014\.001|watson|atsp.*ls1|ls1.*gap|held.?karp`:
  - Matches: `watson-cjtcs2014.001-atsp-ls1-gap-5-3` (self); other `watson-*` (`1603.07779`, `tr12-070`, `tr13-124`) and `qswvz-1107.1630-12tsp-subtour-10-9` are distinct. No duplicate target.

## 3. Citation Graph Coverage (`OpenAlex` SKIPPED — `$0` until `2026-12-25T04:40Z`)

- **`10.4086/cjtcs.2014.001`:**
  - `Crossref`: HTTP `200`, `cited_by=0`.
  - `OCv2`: HTTP `200`, `0` records (`[]`).
  - `S2 DOI`: HTTP `200`, **3/3** citers:
    1. **Pelleriti & Pokutta (2026)**, `arXiv:2612.35578` / Hexagon `2612.04071` (*"Exponential lower bounds for linear and semidefinite formulations..."*) — **scanned clean below**.
    2. **Zhi-Han Gao (2015 PhD thesis)**, Univ. Waterloo (`phd/basesearch/Gao15a`, *"Approximation Algorithms for Path TSP, ATSP, and TAP via Relaxations"*) — unread residual (priority G3 check).
    3. **Cheriyan, Gao, Georgiou, Singla (2013/2015)**, *ICALP 2013* / *Math. Program.* `10.1007/s10107-015-0947-5` / `arXiv:1405.0945` — **scanned clean below**.
- **`S2 ARXIV:1107.1265`:** HTTP `429` (stopped immediately!).
- **2nd-hop citations on `CGGS` (`10.1007/s10107-015-0947-5`):**
  - `OCv2`: HTTP `200`, `1/1` (`10.1016/j.disopt.2018.12.003` colorful matchings).
  - `S2 DOI`: HTTP `200`, **10/10** citers (mostly colorful matchings, optimization/saddle-point, Gao'15 thesis, Au'14 thesis, Au–Tunçel *SIDMA*'16 `1312.5972` scanned clean below).

## 4. OA Full-Text Scans (4 Papers — All Clean)

1. **`arXiv:1405.0945`** (Cheriyan–Gao–Georgiou–Singla, `.tex` 124,515 chars): `0` hits on `5/3` / `3/5` / `1.66`; cites `watson11` for $3/2$ at level 1 and proves $1 + (1-\varepsilon)/(t+1)$ on CGK instances ($3/2 - \varepsilon$ at $t=1$).
2. **`arXiv:2612.35578` (.tex 264,207 chars) & Hexagon `2612.04071` (PDF 58,903 chars)** (Pelleriti–Pokutta 2026): `Watson` hits are Göös–Jain–Watson (2018); `5/3` hit is unrelated biblio; `3/2` hits are metric TSP `3/2 - 10^{-7}` / shifted Hamming exponent.
3. **`arXiv:1312.5972`** (Au–Tunçel, *SIDMA* 2016, `.tex` 161,605 chars): `0` hits on `Watson` / `ATSP` / `5/3`.
4. **`arXiv:1107.1265v1`** (Watson 2011 preprint, `.tex` 60,984 chars): baseline verified.

## 5. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
  - `'cjtcs.2014.001'`, `'ATSP'`, `'1107.1265'` -> `counts={}`.
  - `'Held-Karp'` -> `counts={'open': 1}` (`IIS-O-1169` Metric TSP Subtour LP — distinct).
- **`lefttosolve.com`:** `q=cjtcs.2014.001` -> HTTP `200`, `total=410` (unrelated fallback, e.g., `AlspachConjecture`).
- **`hexagonmath.org`:** `cjtcs.2014.001` -> HTTP `200`, `total=0`.
- **`zenodo.org`:** `cjtcs.2014.001` -> HTTP `200`, unrelated (`zenodo.4455264`).
- **`hal.science`:** `cjtcs.2014.001` -> HTTP `200`, `numFound=0`.
- **`datacite.org`:** `cjtcs.2014.001` -> HTTP `200`, `total=0`.
- **`figshare.com` (POST):** `cjtcs.2014.001` -> HTTP `200`, unrelated (`35082337`).
- **`GitHub`:** repos `"cjtcs.2014.001"` -> `0`; issues `"cjtcs.2014.001"` -> `0`.
- **`arXiv API`:**
  - `all:"Sherali-Adams" AND all:"asymmetric TSP"` -> `2` (`1405.0945v1`, `1107.1265v1`).
  - `all:"Lovász-Schrijver" AND all:"ATSP"` -> `0`.
  - `all:"integrality gap" AND all:"ATSP" AND all:"5/3"` -> `0`.
- **`search_web` queries (8):**
  1. `"cjtcs.2014.001" OR "10.4086/cjtcs.2014.001" "Watson" OR "ATSP"`
  2. `"LS1" "ATSP" OR "asymmetric TSP" "integrality gap" OR "5/3" OR "3/2"`
  3. `"asymmetric traveling salesman" "Held-Karp" "5/3" OR "3/2" "Charikar" "Goemans" "Karloff" OR "Gottschalk" OR "Karpinski"`
  4. `"Approximation Algorithms for Path TSP, ATSP, and TAP via Relaxations" "uwspace" OR "5/3" OR "3/2" OR "Watson"`
  5. `"On integrality ratios for asymmetric TSP in the Sherali-Adams hierarchy" "5/3" OR "3/2" OR "Watson" OR "one round"`
  6. `"Lift-and-Project Integrality Gaps for the Traveling Salesperson Problem" "pdf" OR "eccc" OR "toronto" OR "memphis"`
  7. `"1107.1265" "Watson" OR "5/3" OR "3/2" OR "1.5"`
  8. `"N(AT" OR "balanced LP" "Lovász-Schrijver" "ATSP" OR "asymmetric TSP" "5/3" OR "3/5"`

## 6. Disclosed Residuals (for Gate 3)

1. **Priority G3 check — Zhi-Han Gao (2015) PhD thesis:** *Approximation Algorithms for Path TSP, ATSP, and TAP via Relaxations* (Univ. Waterloo, UWSpace; cites both Watson 2014 and CGGS 2013/2015 — verify its ATSP lift-and-project chapter does not improve $3/2$ to $5/3$ at $t=1$).
2. **Direct *CJTCS 2014* VoR PDF check:** `doi.org/10.4086/cjtcs.2014.001` timed out (`HTTP 0`); verify the exact §4 p. 18 sentence directly from CJTCS or ECCC `TR11-097` / Watson's Memphis copy (since it was added after `arXiv:1107.1265v1`).
3. **`S2 ARXIV:1107.1265` (`429`) & `OpenAlex` (`$0` until `2026-12-25T04:40Z`):** re-check citations keyed to `1107.1265` / `TR11-097` after reset.
4. **Unread 2nd-hop `CGGS` citer:** `Au (2014)` PhD thesis (`phd/basesearch/Au14`, *"A Comprehensive Analysis of Lift-and-Project Methods"* — unlikely since `Au–Tunçel` `1312.5972` has 0 hits on `Watson`/`ATSP`).
