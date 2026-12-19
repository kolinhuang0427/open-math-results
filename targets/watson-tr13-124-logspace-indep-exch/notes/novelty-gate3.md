# Gate 3 Independent Novelty Receipt — `watson-tr13-124-logspace-indep-exch`

- **Checked UTC:** `2026-12-12T06:31:30Z`
- **Checker:** `watch2b` (independent of Gate 2 `watch3b` `#1012`!)
- **Verdict:** **`PASS`** (0 external prior proofs settling `LOGSPACE-FULLY-INDEPENDENT` or `LOGSPACE-EXCHANGEABLE` as `C_=L`-complete, nor `PANOPTIC-STATS` on logspace samplers)
- **Exact Target:** Thomas Watson, *"The Complexity of Deciding Statistical Properties of Samplable Distributions"*, `ECCC TR13-124` (Sept. 2013) / *STACS 2014* (`doi:10.4230/LIPIcs.STACS.2014.663`) / *Theory of Computing* **11**(1):1–34 (March 12, 2015, **`doi:10.4086/toc.2015.v011a001`**), §2.2 (p. 6) & §7 (p. 27) — 13 yrs open.

## Independent Checks & Closed Gate 2 Gap

1. **CLOSED Gate 2 `TR16-170` PDF gap:** Downloaded Thomas Watson's full author PDF `https://www.cs.memphis.edu/~twwtson1/papers/dst.pdf` (`234 KB`, *"Communication Complexity of Statistical Distance"*, *LATIN 2018* / *TOCT 2020*, `TR16-170`) and ran `pdftotext` + `grep`: cites `v011a001` only once in the bibliography (l. 781), with **`0` hits** on `logspace`, `exchangeab`, `full independen`, `C=L`, `C_=L`, `panoptic`, or `statistical properties`.
2. **Primary Source & Author Homepage (through Dec 2026):**
   - Verified `tools/.eccc_cache/watson_v011a001.txt` ll. 266–267 verbatim (*"the complexities of deciding full independence and exchangeability remain open"*) and `https://theoryofcomputing.org/articles/v011a001/` (no erratum/addendum; published March 12, 2015).
   - Verified `https://www.cs.memphis.edu/~twwtson1/` live: 2025–2026 papers are `ftq.pdf` (Preprint 2026, fault-tolerant query complexity), `mbg.pdf` (TOCS 2026, 6-uniform Maker-Breaker), and `sds.pdf` (CC 2025, sampling disjoint sets) — zero follow-up on logspace samplers.
3. **Live Forward Citations (`S2` + `OpenCitations`):**
   - Live Semantic Scholar `DOI:10.4086/toc.2015.v011a001/citations?limit=100`: **`2/2`** (`next: None`): Yupan Liu (*STACS 2026*, `arXiv:2601.03734`, full HTML scanned in `#1012` -> `0` hits) and Thomas Watson (`TR16-170`, `dst.pdf` full PDF scanned above -> `0` hits).
   - Live OpenCitations: `ToC = 1` (`10.1145/3170708`), `STACS = 0`. (`S2 STACS` `404`; `OA_cites_STACS` `W2808186111` & `OA_cites_ToC` `W2280059905` returned `HTTP 429`.)
4. **Live `gh`, `isitsolved`, `arXiv` API, `novelty_grep.py`:**
   - Live `gh search code`: `"TR13-124"`, `"v011a001"`, `"STACS.2014.663"`, `"LOGSPACE-EXCHANGEABLE"` -> ALL `[]`.
   - Live `isitsolved_watch.py query`: `"TR13-124"`, `"v011a001"`, `"exchangeability logspace"` -> ALL `counts={}`.
   - Live `arXiv` API: `all:"TR13-124"` (`0`), `all:"LOGSPACE-EXCHANGEABLE" OR all:"LOGSPACE-FULLY-INDEPENDENT"` (`0`), `all:"samplable distributions" AND all:"logspace" AND all:"independence"` (`0`), `au:Watson AND (exchangeability OR full independence OR samplable)` (`10`, all unrelated physics/ML).
   - `tools/novelty_grep.py` (`462` files): only `sweep13_report.json` recording `"TR13-124": []`.
5. **Fresh `google_search` (4 targeted cross-field queries):**
   - Covered `"Communication Complexity of Statistical Distance" "Thomas Watson"`, full paper title, `"C_=L"/"C=L"` + probabilistic/weighted automata/`ROBP` + independence/exchangeable, `"deciding" "exchangeability"/"full independence"` + branching program/logspace/HMM/automata -> **`0` external prior proofs.**

## Remaining Uncovered Gaps (Disclose in `RESULTS.md`)

- `OA_cites_STACS` (`W2808186111`, `cited_by_count: 2`; `OA` list endpoint `HTTP 429`, `S2_STACS` `404`; likely the same 2 citers as `W2280059905` = `S2_ToC = 2/2`).
- Direct X/Twitter browsing (covered only via `google_search`).
