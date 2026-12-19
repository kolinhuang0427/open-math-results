# Gate 3 Novelty Receipt — `dmn-1405.3865-pw-pairs-kernel`

- **Timestamp (UTC):** `2026-12-13T11:55Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior polynomial kernels for `Possible Winner` parameterized by total incomparable pairs `s` found across all refreshed local/live sources after blind Pro audit PASS `#961`)
- **Exact statement checked:** Palash Dey, Neeldhara Misra, & Y. Narahari, *Kernelization Complexity of Possible Winner and Coalitional Manipulation Problems in Voting*, `arXiv:1405.3865v2` (Feb 15, 2015) / *AAMAS 2015* / *Theor. Comput. Sci.* (2016, `doi:10.1016/j.tcs.2015.12.023`), §Conclusion and Future Work (L886–891): **polynomial kernels for `Possible Winner` parameterized by total incomparable pairs `s`** across all pure poly-weight uniform integer scoring rules (incl. `Borda`, `k-approval`, `k-veto`, `(2,1,...,1,0)`, `Plurality`, `Veto`), `Copeland^alpha` (fixed rational `alpha in [0,1]`), `Maximin`, and simplified `Bucklin` (plus `O(s^2)`/`O(s^4)`-bit compressions for non-pure poly-weight scoring & tie-broken `Bucklin`). *(`Ranked Pairs`, super-polynomial-bit weights, direct reduction-rule kernels, and optimal degree explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T11:34Z–11:55Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `11:53Z`):** `0` relevant hits in `origin/main:targets/` or `origin/main:RESULTS.md`.
2. **Fresh Watch Sweeps (`#923`, `#924`, `#929` — `11:26Z–11:31Z`; `11:55Z` sweeps imminent):** `0` collisions across `31/31` repos, `3,640` `hexagonmath` works, `2,145` `WATCHLIST.md` URLs.
3. **Citation graph refresh (`11:53Z`):** `CR TCS16` = **`14`**, `OC TCS16` = **`15`**, `S2 TCS16` = **`26`** (all unchanged; ALL `26` S2 titles + **`4/4` HTML scans** incl. 811 KB Dey thesis `1703.08041` verified clean in Gate 2!).
4. **Prior Gate 2 Checks (`11:34Z`):** `novelty_grep` `0/328`, `isitsolved` `0` relevant, `hexagonmath` `3,640` `0`, web `0` (`phd-dey.pdf` TOC confirms no kernel chapter by `s`), Gate 1 `search/issues` `0`.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `gh api search/code` remained in secondary `429` cooldown (`retry in 206s` at `11:53Z`, covered by Gate 1 `search/issues = 0` + Sweep 302 `31/31` repos).
- Elsevier-paywalled *TCS* 2016 final PDF (vs. verbatim `1405.3865v2`), non-arXiv items among the `26` S2 citers, `pequalnp.com` SPA internals, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
