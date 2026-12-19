# Gate 3 Novelty Receipt — `fawzi-1407.4095-prob9.1`

- **Timestamp (UTC):** `2026-12-13T08:15Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior resolutions of `rank_psd^R(A) = 4` / non-`S_+^3`-liftability of `B^4` / `rank_psd^C(A) = 3` found across all refreshed local/live sources after blind Pro audit PASS `#599`)
- **Exact statement checked:** Hamza Fawzi, João Gouveia, Pablo A. Parrilo, Richard Z. Robinson, & Rekha R. Thomas, *Positive semidefinite rank*, `arXiv:1407.4095v1` / *Math. Program.* **153**(1):133–177 (2015, `doi:10.1007/s10107-015-0922-1`), §9.1 (`open_questions.tex` L5–18): exact real symmetric PSD rank of the `10 x 10` intersection matrix `A_{I,J} = |I cap J|` (`|I|=2, |J|=3` in `[5]`) — proved **`rank_psd^R(A) = 4`** (no `S_+^3`-lift of `B^4` / 3-sphere), plus bonus remark **`rank_psd^C(A) = 3 < 4`**. *(General-`n` `A(n)` and Johnson-scheme problems in L21–32 excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T07:42Z–08:15Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `08:14Z`):** Only unrelated `maubach-2611.03057-prob9`; **`0` hits** for `fawzi`, `1407.4095`, or `psd-rank`.
2. **Fresh Watch Sweeps (`#578`, `#580`, `#582` — `07:56Z–07:59Z`):** `watch-c-1` Sweep 295 (`31/31` GitHub repos OK), `watch-c-2` (`3,592` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 10 (`1,993` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`08:14Z`):** `1407.4095v1` (`2014-07-15T18:56:01Z`, `10.1007/s10107-015-0922-1`) and `2611.40370v1` (`2026-11-30`) remain latest versions.
4. **Citation graph refresh (`08:14Z`):** `CR MP15` = **`74`**, `OC MP15` = **`74`**, `S2 MP15` = **`113`** (all unchanged; ALL 113 titles + **`22/22` full-text arXiv HTML scans** incl. `2611.40370` [Problem `12.92` only] verified `0` hits in Gate 2!).
5. **GitHub Code Search (`gh api search/code`, `07:42Z–08:14Z`):** `"1407.4095" "3-sphere"` (`0`), `"rectified 5-cell" "psd"` (`0`), `repo:open-goat/pequalnp-proofs "1407.4095"` (`0`), `"psd rank" "10 x 10" OR "10x10"` (`0`), `repo:openai/math "psd rank"` (`7`, matching-PSD only).
6. **Fresh Web Search (`google_search`, `08:14Z`):** `"A strengthened Barvinok-Pataki bound on SDP rank" OR "Component-Wise Squared Factorization" "psd rank" "10" OR "ball" OR "3-sphere"` (algorithmic CSF & `2607.04875` only), `"positive semidefinite rank" "3-sphere" OR "rectified 5-cell" OR "S_+^3"` (`0` resolutions).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Springer-paywalled *Math. Program.* **153**(1):133–177 final PDF (vs. verbatim `arXiv:1407.4095v1`) and non-arXiv items in the `113` S2 citers (e.g., *A strengthened Barvinok-Pataki bound on SDP rank* 2021, *Component-Wise Squared Factorization* 2024) were not read cover-to-cover.
- `"real" "complex" "psd rank" "3" "4"` GH code search (`454` total, top 5 inspected in Gate 2).
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
