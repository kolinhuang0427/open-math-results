# Gate 3 Novelty Receipt — `madelaine-1303.0041-conj-lemgen`

- **Timestamp (UTC):** `2026-12-13T07:26Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs or counterexamples for Conjecture `lem:gen` on the explicit edge gadget `E_m` found across all refreshed local/live sources after blind Pro audit PASS `#503`)
- **Exact statement checked:** Florent Madelaine & Barnaby Martin, *QCSP on partially reflexive cycles - the wavy line of tractability*, `arXiv:1303.0041v1` / *CSR 2013*, §8 `CSRcycles_final-ext.tex` L351–354 (Conjecture `lem:gen`): for every `m >= 4`, non-surjective homomorphism `f : C_{1^m} -> C_{1^m}` on copy `m` of `E_m`, and `(i, j) in [m]^2`, `f_{ij}` (`x -> i, y -> j`) extends to a homomorphism `E_m -> C_{1^m}`.

## Fresh Gate 3 Checks Run (`2026-12-13T06:37Z–07:26Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:25Z`):** Only sibling `targets/madelaine-1303.0041-nl-in-l/` (`NL` cases in `L`, separate problem); **`0` hits** for `lemgen` / Conjecture `lem:gen`.
2. **Fresh Watch Sweeps (`#433`, `#444`, `#445` — `06:46Z–06:56Z`):** `watch-c-1` Sweep 293 (`29/30` GitHub repos OK + live `search/issues` `0/0` on `1303.0041`), `watch-c-2` (`3,581` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 8 (`1,945` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`07:25Z`):** `1303.0041v1` (`2013-02-28T23:18:19Z`) remains latest version.
4. **Citation graph refresh (`07:25Z`):** `S2 ARXIV:1303.0041/citations` = **`7`** (unchanged; all 7 inspected in Gate 2 -> `0` hits on `lem:gen` / `E_m`).
5. **GitHub Code Search (`gh api search/code`, `06:38Z–07:25Z`):** `"lem:gen" "1303.0041"` (`0`), `"1303.0041" "non-surjective"` (`0`), `repo:open-goat/pequalnp-proofs "1303.0041"` (`0`), `"Madelaine" "lem:gen"` (`1` unrelated test fixture).
6. **Fresh Web Search (`google_search`, `07:25Z`):** `"lem:gen" "reflexive cycle" OR "Madelaine" OR "1303.0041"` (`0`), `"2206.11390" "1303.0041" OR "Madelaine" OR "E_m"` (`0`).

## Near Miss (Distinct Statement — Disclose in `RESULTS.md`!)
- **Larivière–Larose–Pazmiño Pullas (`arXiv:2206.11390v2`, *Algebra Universalis* 2023, `10.1007/s00012-023-00834-4`):** Independently proves `QCSP(C_{1^m})` is `PSPACE`-complete for all `m >= 4` (via Słupecki theorem), with `0` references to `1303.0041`, `Madelaine`, `E_m`, or `lem:gen`.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Paywalled/non-OA PDFs of *CSR 2013*, Martin (2017) Dagstuhl Follow-Ups 7, and Madelaine–Secouard (2018) were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
