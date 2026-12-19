# Gate 3 Novelty Receipt — `madelaine-1303.0041-nl-in-l`

- **Timestamp (UTC):** `2026-12-13T07:13Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs placing all `NL` cases of `QCSP(C)` on partially reflexive cycles in deterministic logspace `L` found across all refreshed local/live sources after blind Pro audit PASS `#478`)
- **Exact statement checked:** Florent Madelaine & Barnaby Martin, *QCSP on partially reflexive cycles - the wavy line of tractability*, `arXiv:1303.0041v1` / *CSR 2013*, §8 `CSRcycles_final-ext.tex` L357 (first clause): *"Finally, we conjecture that none of the NL cases are NL-hard"* — proved unconditionally by showing every `NL` case (`C_{001}, C_{011}, C_{111}, C_{0000}, C_{0001}, C_{0011}, C_{0111}, C_{0^{2k}}, C_{0^{2k-1}1}, C_{0^{2i}1}, C_{0^{2i-1}11}`) belongs to **`L`**. *(Second clause on `PSPACE`-completeness of `prop:odds/evens/evens2` is explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T06:53Z–07:13Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:13Z`):** Only sibling `targets/martin-1103.6212-qcsp-trees-pspace/` (forests `PSPACE`-completeness); **`0` hits** for `1303.0041`, `madelaine`, or `nl-in-l`.
2. **Fresh Watch Sweeps (`#433`, `#444`, `#445` — `06:46Z–06:56Z`):** `watch-c-1` Sweep 293 (`29/30` GitHub repos OK + live `search/issues` `0/0` on `1303.0041`), `watch-c-2` (`3,581` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 8 (`1,945` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`07:13Z`):** `1303.0041v1` (`2013-02-28T23:18:19Z`) and `1103.6212v1` (`2011-03-31T15:33:37Z`) remain latest versions.
4. **Citation graph refresh (`07:13Z`):** `S2 1303.0041` = **`7`**, `S2 1103.6212` = **`15`**, `OC CP11` = **`8`** (all unchanged; all titles + HTML scans of `2610.17107`, `2106.13154`, `1501.04558` verified in Gate 2 -> `0` proofs of `L` membership).
5. **GitHub Code Search (`gh api search/code`, `06:54Z–07:13Z`):** `"1303.0041" "NL-hard"` (`1`: own `martin-1312.7605` Gate 2 receipt), `"1303.0041" "logspace"` (`3`: own receipt + `GDMC2024` + `ScholarsNet`), `repo:open-goat/pequalnp-proofs "1303.0041"` (`0`), `"partially reflexive cycles" "logspace"` (`5`, metadata/own receipt), `"QCSP" "partially reflexive" "NL-hard"` (`1`, own receipt).
6. **Fresh Web Search (`google_search`, `07:13Z`):** `"none of the NL cases are NL-hard" OR "1303.0041" "logspace" OR "in L"` (`0`), `"partially reflexive cycle" "QCSP" "L" "PSPACE" 2014..2026` (`0`).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `2106.13154` / `1501.04558` had `logspace: 1` (low risk given `0` hits for `1303.0041`/`partially reflexive cycle`/`NL-hard`).
- Paywalled/non-OA PDFs of *CSR 2013*, Martin (2017) Dagstuhl Follow-Ups 7, Madelaine–Secouard (2018), and Madelaine HDR (2012) were not read cover-to-cover.
- `pequalnp.com` SPA internals (API search of `open-goat/pequalnp-proofs` returned `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
