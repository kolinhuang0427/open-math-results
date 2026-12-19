# Gate 3 Novelty Receipt — `kss-1611.05656-tree-se`

- **Timestamp (UTC):** `2026-12-13T07:03Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs that no tree on `n >= 6` vertices is a swap equilibrium under extreme vertex destruction found across all refreshed local/live sources after blind Pro v2 audit PASS `#452`)
- **Exact statement checked:** Lasse Kliemann, Elmira Shirazi Sheykhdarabadi, & Anand Srivastav, *Swap Equilibria under Link and Vertex Destruction*, `arXiv:1611.05656v1` / *Games* **8**(1):14 (2017, `doi:10.3390/g8010014`), §1 L200–207 / §2.2 Conjecture (ii): **no tree on `n >= 6` vertices is a swap equilibrium under extreme vertex destruction** (`P_n` unique tree SE for `n in {3, 4, 5}`).

## Fresh Gate 3 Checks Run (`2026-12-13T06:33Z–07:03Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:02Z`):** `0` hits for `1611.05656`, `kss`, `tree-se`, `swap equilibrium`, or `vertex destruction`.
2. **Fresh Watch Sweeps (`#433`, `#444`, `#445` — `06:46Z–06:56Z`):** `watch-c-1` Sweep 293 (`29/30` GitHub repos OK + live `search/issues` `0/0` on `1611.05656`), `watch-c-2` (`3,581` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 8 (`1,945` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`07:02Z`):** `1611.05656v1` (`2016-11-17T12:36:00Z`) remains latest version.
4. **Citation graph refresh (`07:02Z`):** `OpenCitations g8010014` (`10.3390/g8010014`) = `0`, `Crossref g8010014` = `0` (prior Gate 2 `S2 ARXIV:1611.05656/citations` = `4`, both arXiv citers HTML-scanned with `0` hits for `max-sep`/`tree SE`).
5. **GitHub Code Search (`gh api search/code`, `06:34Z–07:02Z`):** `"1611.05656" "tree"` (`1`: `GDMC2024/cs.GT-2016.json`), `"Swap Equilibria under Link and Vertex Destruction"` (`1`: `GDMC2024/cs.GT-2016.json`), `"swap equilibrium" "vertex destruction"` (`0`), `"max-sep" Kliemann` (`0`), `repo:openai/math "vertex destruction"` (`0`).
6. **Fresh Web Search (`google_search`, `07:02Z`):** `"Swap Equilibria under Link and Vertex Destruction" "no tree" OR "Conjecture" 2018..2026` -> `0` results.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2 ARXIV:1611.05656/citations` returned HTTP `429` at Gate 3 (Gate 2 succeeded with `4` works, all inspected).
- Non-arXiv Kiel dissertations (`macau.uni-kiel.de`), `pequalnp.com` / `open-goat/pequalnp-proofs` internals, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
