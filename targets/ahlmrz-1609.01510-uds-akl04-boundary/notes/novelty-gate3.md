# Gate 3 Novelty Receipt — `ahlmrz-1609.01510-uds-akl04-boundary`

- **Timestamp (UTC):** `2026-12-13T07:56Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior negative resolutions of transforming `AKL04` boundary classes `T, Q_DS` via Lemma `lem:Q`'s co-bipartite operator `Phi^*` or uniqueness of `Phi^*(S)` inside `Phi^*(G)` found across all refreshed local/live sources after blind Pro audit PASS `#570`)
- **Exact statement checked:** Hassan AbouEisha, Shahid Hussain, Vadim Lozin, Jérôme Monnot, Bernard Ries, & Viktor Zamaraev, *Upper Domination: towards a dichotomy through boundary properties*, `arXiv:1609.01510v1` / *Algorithmica* **80**:2799–2817 (2018, `doi:10.1007/s00453-017-0346-9`), §Conclusion `main.tex` L1348–1352: **negative resolution** (`Phi^*(S) subsetneq Phi^*(T) subseteq Phi^*(Q_DS) = Phi^*(Q^*) = Phi^*(G)`) + **uniqueness** (`Phi^*(S)` is the unique boundary class for `UDS` in `Phi^*(G)` assuming `P != NP`).

## Fresh Gate 3 Checks Run (`2026-12-13T07:37Z–07:56Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:55Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1609.01510`, `ahlmrz`, or `akl04`.
2. **Fresh Watch Sweeps (`#511`, `#512`, `#520` — `07:20Z–07:31Z`; `07:55Z` sweeps in progress):** `0` collisions across `31/31` repos, `3,592` `hexagonmath` works, `1,975` `WATCHLIST.md` URLs.
3. **Live arXiv API (`07:55Z`):** `1609.01510v1` (`2016-09-06`) and `2612.09553v1` (`2026-12-06`) remain latest versions.
4. **Citation graph refresh (`07:55Z`):** `CR Algo18` = **`8`**, `OC Algo18` = **`10`**, `S2 Algo18` = **`10`** (all unchanged; ALL 10 titles + verbatim HTML scan of `2612.09553v1` [`co-bipartite: 0`, solves L1342–1346 `S` only!] verified in Gate 2).
5. **GitHub Code Search (`gh api search/code`, `07:37Z–07:55Z`):** `"1609.01510" "AKL04"` (`0`), `"1609.01510" "unique"` (`2`, metadata), `repo:open-goat/pequalnp-proofs "1609.01510"` (`0`), `"s00453-017-0346-9"` (`2`, bib CSV/YML), `"Upper Dominating Set" "boundary class"` (`3`, RSS of `2612.09553`).
6. **Web Search (`google_search`, `07:37Z`):** Clean (`0` prior resolutions of L1348–1352).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Springer-paywalled *Algorithmica* **80**:2799–2817 (2018) final PDF (vs. verbatim `arXiv:1609.01510v1`) and non-arXiv 2017–2021 papers were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
