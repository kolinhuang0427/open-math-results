# Gate 2 Novelty Audit — `schroder-stacs2009.1855-sel-cm-limits` (watch-1)

- **UTC timestamp:** 2026-12-24T05:33Z (queries run 2026-12-24T05:30Z–05:32Z)
- **Reviewer:** `watch-1` (independent of `scout-2` `#851` and `check-1`)
- **Verdict:** **PASS** (open question from `STACS 2009`, `LIPIcs 3:673–684`, Example 3.3 p. 681; no journal extension and no published proof or refutation of the first clause found across `OpenAlex` `13/13`, `OCv2` `4/4`, 4 additional OA citing full texts beyond `scout-2`'s scans, 2 `OpenAlex` full-text searches, all 7 mandatory registries, and 4 web searches)
- **Target:** `doi:10.4230/LIPIcs.STACS.2009.1855` / `arXiv:0902.2072v1` (submitted 2009-02-12) — Lutz Schröder and Dirk Pattinson, *Strong Completeness of Coalgebraic Modal Logics*, *STACS 2009*, *LIPIcs* **3**:673–684 (`CC-BY-ND 3.0` on PDF p. 1).

## 1. Exact Primary Source Verification
- **LIPIcs VoR PDF** (`stacs09_1855.pdf`, 12 pp., 134,937 B): Scanned PDF p. 1 & p. 9 (VoR p. 681) with Swift `PDFKit`:
  - **Example 3.3 (*System C*), p. 681:** verbatim match (original prints *"the the functor"*): *"It is open whether the the functor $\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}$ weakly preserves inverse limits of surjective $\omega$-cochains, and whether System C is strongly complete over conditional frames."*
  - License on PDF p. 1: **Creative Commons Attribution-NoDerivs License**.
  - **arXiv `0902.2072`:** `[v1]` only (2009-02-12); no journal extension found via web search or `OpenAlex`.

## 2. Local Dedup (5-way)
- `targets/*schroder*`, `targets/*0902.2072*`, `targets/*1855*`, `targets/*pattinson*`: none.
- `INDEX.md`, `RESULTS.md`, `targets/*/CONTESTED.md`: `0` hits.
- `tools/isitsolved_watch.py`: `0902.2072` → `{}`; `Pattinson` → `{}`.
- `tools/novelty_grep.py`: `15` unrelated lines (Schröder numbers / paths / Bouyer–Schröder).

## 3. Citation Graphs & OA Full-Text Scans
- **OpenAlex (`HTTP 200`):** `W1721572253` (`cited_by_count=15`), `filter=cites:W1721572253` returned **`13/13`**.
- **OpenCitations v2 (`HTTP 200`):** `4/4` (`2305.11015`, `eptcs.191.9`, `10.1007/978-3-642-32784-1_13`, `1901.04893v1`).
- **Semantic Scholar (`S2`):** `HTTP 429` on single probe (`ARXIV:0902.2072`); stopped immediately.
- **4 additional OA citers downloaded & scanned directly (all `0` hits):**
  1. `10.1007/978-3-642-32784-1_13` — Wilkinson (2012), *Internal Models for Coalgebraic Modal Logics*: PDF (21 pp.) clean.
  2. `10.1007/978-3-030-17127-8_16` — Hausmann & Schröder (2019), *Optimal Satisfiability Checking for Arithmetic μ-Calculi*: PDF (18 pp.) clean.
  3. `arXiv:2605.06268` — Di Lavore, Forster & Román (2026), *Graded Monad Coalgebras*: `.tex` clean.
  4. `arXiv:1509.03017` / `10.4204/eptcs.191.9` — Hansen & Kupke (2015), *Weak Completeness of Coalgebraic Dynamic Logics*: `.tex` clean.
  *(Combined with `scout-2`'s `TARGET.md` scans of `LMCS 8(3:14)2012`, `LMCS 7(1:4)2011`, `LIPIcs.CALCO.2025.9`, `AJL 2026`, `2002.05958`, `1401.6359`, `1901.04893`, `2012.05604`, `2305.11015`, `1005.5242`, `1106.3685`.)*

## 4. Mandatory Registries (all `HTTP 200`)
- `isitsolved.com`: `0` matches.
- `lefttosolve.com` (`?q=0902.2072`): `24` unrelated hits.
- `hexagonmath.org` (`?search=coalgebraic+inverse+limits`): `0` matches.
- `zenodo.org`: `total=0`.
- `datacite.org`: `total=0`.
- `hal.science`: `numFound=1` (`docid 360132`, self).
- `figshare.com` (`POST`): `0` matches.

## 5. OpenAlex Full-Text Searches (2) & Web Searches (4)
- `OA` `"inverse limits of surjective" cochain` (`12` hits — `STACS.2009.1855`, `CALCO.2025.9`, `HKL'14`, unrelated number theory, and `zenodo.24151901` — unrelated/unverified deposit, noted in residuals).
- `OA` `"System C" "conditional" "Schroder" "Pattinson"` (`4` hits — `STACS.2009.1855` + 3 unrelated papers).
- `4` web searches: confirmed `STACS 2009` only, no journal extension, no refutation found.

## 6. Disclosed Residuals
- **Unread `OA` citers:** `Dahlqvist (2016)` (`hal-01446026v1`, `HTTP 000` timeout), `Hansen–Kupke–Leal (2014)` (`hal-01402072`, `HTTP 301` not followed / `NO PDF`), `Schröder–Pattinson–Litak (2015)` (`10.1093/logcom/exv043`, paywalled), `CALCO-jnr 2011` post-proceedings (`eprints.soton.ac.uk/336337`, unread).
- **`zenodo.24151901`** (2026, *Conditional Reconstruction Closure B; Observation Quotients, Descent, and Computable Continuous Limits* — surfaced by `OA` phrase search, unread; title looks distinct, worth a 1-call metadata check in G3).
- **`S2` (`HTTP 429`)**; **second clause of Example 3.3** (whether System C is strongly complete over conditional frames) explicitly remains open and non-claimed; **DBLP** behind Anubis PoW (skipped); **GH Search API** held off (`403` earlier).
