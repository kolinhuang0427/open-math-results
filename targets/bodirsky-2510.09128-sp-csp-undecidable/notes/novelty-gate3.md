# Gate 3 Novelty Receipt — `bodirsky-2510.09128-sp-csp-undecidable`

- **Timestamp (UTC):** `2026-12-13T07:22Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs resolving `arXiv:2510.09128v2` §10 Q2 or point-determining JEP undecidability found across all refreshed local/live sources after blind Pro audit PASS `#492`)
- **Exact statement checked:** Manuel Bodirsky & Santiago Guzmán-Pro, *A CSP approach to Graph Sandwich Problems*, `arXiv:2510.09128v2` (updated Dec 10, 2026; *SODA 2026*), §10 Open Problems item 2 (`GSP_arxiv_update.tex` L2309); building on Samuel Braunfeld, `arXiv:1903.11932v4` (*DMTCS* 21(2):9, 2019, `doi:10.23638/DMTCS-21-2-9`): **(1)** JEP is undecidable for `Forb(F)` restricted to finite sets `F` of finite point-determining graphs (`|V(F)| >= 8`), and **(2)** deciding whether `SP(Forb(F))` is a CSP is undecidable even for finite sets `F` of finite point-determining graphs.

## Fresh Gate 3 Checks Run (`2026-12-13T06:32Z–07:22Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:20Z`):** Only unrelated `targets/bodirsky-1104.5257-shom-c6/`; **`0` hits** for `2510.09128`, `1903.11932`, or `sp-csp`.
2. **Fresh Watch Sweeps (`#433`, `#444`, `#445` — `06:46Z–06:56Z`):** `watch-c-1` Sweep 293 (`29/30` GitHub repos OK + live `search/issues` `0/0` on `2510.09128`), `watch-c-2` (`3,581` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 8 (`1,945` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`07:20Z`):** `2510.09128v2` (`2026-12-10T14:57:21Z`) and `1903.11932v4` (`2019-11-26T02:57:32Z`, `10.23638/DMTCS-21-2-9`) remain latest versions.
4. **Citation graph refresh (`07:20Z`):** `S2 ARXIV:2510.09128` = **`2`** (unchanged; `2602.09576` HTML verified clean in Gate 2!), `CR DMTCS` = **`1`** (unchanged; Gate 2 inspected ALL `19` S2 citers of `1903.11932`!).
5. **GitHub Code Search (`gh api search/code`, `06:33Z–07:20Z`):** `"2510.09128" "point-determining"` (`0`), `"1903.11932" "point-determining"` (`0`), `repo:open-goat/pequalnp-proofs "2510.09128"` (`0`), `"point-determining" Braunfeld` (`0`), `repo:openai/math "joint embedding"` (`16`, unrelated), plus `atlas-lean`/`anaxia`/`ETY314` inspected clean in Gate 2.
6. **Web Search (`google_search`, `06:32Z`):** Clean across all 4 queries (see `notes/novelty-gate2.md`).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2 ARXIV:1903.11932/citations` returned HTTP `429` at Gate 3 (Gate 2 succeeded with all `19` works inspected); `2501.03789` returned HTTP `404` on `arxiv.org/html` (abstract/title only).
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
