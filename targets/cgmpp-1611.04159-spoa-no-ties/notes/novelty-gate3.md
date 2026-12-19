# Gate 3 Novelty Receipt — `cgmpp-1611.04159-spoa-no-ties`

- **Timestamp (UTC):** `2026-12-13T07:33Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs of `SPoA(n) = Omega(n)` for two unrelated machines with zero tie-breaking assumptions found across all refreshed local/live sources after blind Pro audit PASS `#517`)
- **Exact statement checked:** Cong Chen, Paul Giessler, Akaki Mamageishvili, Matúš Mihalák, & Paolo Penna, *Sequential Solutions in Machine Scheduling Games*, `arXiv:1611.04159v4` / *WINE 2020* (`10.1007/978-3-030-64946-3_22`) / *J. Scheduling* **27**(4):363–373 (May 2024, `doi:10.1007/s10951-024-00810-3`), §3.2 `main.tex` L666–670 (`conj:SPOA`): **for two unrelated machines, `SPoA(n) = Omega(n)` with NO tie-breaking assumptions** (`SPoA(3k-1) >= k+2`, `SPoA(n) >= (n+5)/3 - 1/500` for all `n >= 5`).

## Fresh Gate 3 Checks Run (`2026-12-13T07:10Z–07:33Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:32Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1611.04159`, `cgmpp`, or `spoa`.
2. **Fresh Watch Sweeps (`#511`, `#512`, `#520` — `07:20Z–07:31Z`):** `watch-c-1` Sweep 294 (`31/31` GitHub repos OK + live `search/issues` `0/0` on `1611.04159`), `watch-c-2` (`3,592` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 9 (`1,975` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`07:32Z`):** `1611.04159v4` (`2020-09-08T07:24:41Z`) remains latest version.
4. **Citation graph refresh (`07:32Z`):** `CR JoS24` = **`0`**, `OC JoS24` = **`0`**, `S2 JoS24` = **`1`** (`2307.07174`), `OC WINE20` = **`1`** (all unchanged; HTML scans of `2009.03634v2` & `2307.07174` clean in Gate 2).
5. **GitHub Code Search (`gh api search/code`, `07:10Z–07:32Z`):** `"1611.04159" "SPoA"` (`1`: `vectorsss/LoopGT` — inspected, affine congestion routing, unrelated), `"1611.04159" "ties"` (`12`, `arXiv-stats`/`ASSERT-KTH`/`LoopGT`), `repo:open-goat/pequalnp-proofs "1611.04159"` (`0`), `"conj:SPOA"` (`0`), `"SPoA" "unrelated machines" "tie"` (`0`).
6. **Web Search (`google_search`, `07:10Z`):** Clean across all 3 queries; published *J. Scheduling* 2024 abstract/ProQuest snippet confirm tie-breaking remained assumed and the no-ties conjecture remained open.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Springer-paywalled full PDFs of *J. Scheduling* 2024 (`10.1007/s10951-024-00810-3`) and *WINE 2020* (`10.1007/978-3-030-64946-3_22`) were not read cover-to-cover.
- `S2 DOI:10.1007/978-3-030-64946-3_22/citations` returned `404` (covered via `OC` `1` + `ARXIV:1611.04159` + `DOI:10.1007/s10951-024-00810-3`).
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
