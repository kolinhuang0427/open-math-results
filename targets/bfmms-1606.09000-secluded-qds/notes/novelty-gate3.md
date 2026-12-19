# Gate 3 Novelty Receipt — `bfmms-1606.09000-secluded-qds`

- **Timestamp (UTC):** `2026-12-13T10:00Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `W[1]`-hardness / `FPT` resolutions of `Small p-Secluded q-Dominating Set` with `2p > q` parameterized by `ell` found across all refreshed local/live sources after blind Pro audit PASS `#763`)
- **Exact statement checked:** René van Bevern, Till Fluschnik, George B. Mertzios, Hendrik Molter, Manuel Sorge, & Ondřej Suchý, *The parameterized complexity of finding secluded solutions to some classical optimization problems on graphs*, `arXiv:1606.09000v5` / *IPEC 2016* / *Discrete Optim.* **30**:20–40 (2018, `doi:10.1016/j.disopt.2018.05.002`), Table 1 (`L317`) & `sec:summary`: **`Small p-Secluded q-Dominating Set` parameterized by `ell` is `W[1]`-hard for every fixed pair `1 <= p < q`** (in particular all `2p > q`, starting at `p = 2, q = 3`, ruling out `FPT` unless `FPT = W[1]`). *(`W[1]`-membership, `XP` status, and other Table 1 `?` cells explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T09:35Z–10:00Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `09:58Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1606.09000`, `secluded`, `bfmms`, or `q-Dominating`.
2. **Fresh Watch Sweeps (`#724`, `#726`, `#727` — `09:27Z–09:32Z`; `09:55Z` sweeps in progress):** `0` collisions across `31/31` repos, `3,605` `hexagonmath` works, `2,056` `WATCHLIST.md` URLs.
3. **Live arXiv API (`09:58Z`):** `1606.09000v5` (`2018-05-22`, `10.1016/j.disopt.2018.05.002`), `2603.22818v2` (`2026-04-04`), and `2502.06048v2` (`2025-12-15`, `doi:10.4230/LIPIcs.ISAAC.2025.53`) remain latest versions (both HTMLs verified `0/0` for `q-dominat`/`p-secluded` in Gate 2).
4. **Citation graph refresh (`09:58Z`):** `CR DO18` = **`9`**, `OC DO18` = **`12`**, `S2 DO18` = **`7`** (all unchanged; ALL `7` S2 titles + `2/2` HTML scans verified clean in Gate 2!).
5. **GitHub Code Search (`gh api search/code`, `09:35Z–09:58Z`):** `"10.1016/j.disopt.2018.05.002"` (`2`, `IRSurvey` & `GDMC2024`), `"p-Secluded" "q-Dominating"` (`0`), `repo:open-goat/pequalnp-proofs "1606.09000"` (`0`).
6. **Web Search (`google_search`, `09:35Z`):** Clean (`0` prior resolutions).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Elsevier-paywalled *Disc. Opt.* **30**:20–40 final PDF (vs. verbatim `arXiv:1606.09000v5` & author `Jour_secluded.pdf` snippet) and the 5 remaining `OC` citers beyond `S2`'s `7` were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
