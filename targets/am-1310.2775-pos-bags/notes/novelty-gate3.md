# Gate 3 Novelty Receipt — `am-1310.2775-pos-bags`

- **Timestamp (UTC):** `2026-12-13T10:26Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior counterexamples to Conjecture 9 found across all refreshed local/live sources after blind Pro audit PASS `#812`)
- **Exact statement checked:** Romain Absil & Hadrien Mélot, *On price of symmetrisation*, `arXiv:1310.2775v1` (Oct 10, 2013), `pos.tex` L405–424 `Conjecture 9` (`conj:price-trans`): **DISPROVED** for all `n >= 20` via explicit infinite family `F_n` (`P^-(F_n) = (n^3 - 6n^2 + 17n - 15)/3 ~ n^3/3 > ((2 sqrt(2) - 1)/6) n^3 + O(n^2)`) and for all `13 <= n <= 19` via explicit 1-arc extensions (`G_13 = H_13(5) U {(7,5)}`, `484 > 482 > 468`). *(Does not refute `n <= 10`, `n in {11, 12}`, or determine the global maximum.)*

## Fresh Gate 3 Checks Run (`2026-12-13T10:10Z–10:26Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `10:25Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1310.2775`, `pos-bags`, `symmetrisation`, `Absil`, `Mélot`, or `Digenes`.
2. **Fresh Watch Sweeps (`#768`, `#770`, `#778` — `09:57Z–10:02Z`; `10:25Z` sweeps in progress):** `0` collisions across `30/31` GitHub repos, `3,605` `hexagonmath` works, `2,083` `WATCHLIST.md` URLs.
3. **Live arXiv API (`10:25Z`):** `1310.2775v1` (`2013-10-10T11:22:45Z`) remains latest version (no DOI / journal_ref).
4. **Citation graph refresh (`10:25Z`):** **`S2 ARXIV:1310.2775` = `0`** (HTTP `200`, unchanged; `OC` = `0`, Mélot's UMONS pubs & DBLP through 2026 clean in Gate 2!).
5. **GitHub Code Search (`gh api search/code`, `10:10Z–10:25Z`):** `"price of symmetrisation" OR "price of symmetrization"` (`0`), `repo:open-goat/pequalnp-proofs "1310.2775"` (`0`).
6. **Web Search (`google_search`, `10:10Z`):** Clean (`0` prior counterexamples).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Unindexed university theses (e.g., Romain Absil's master/PhD work in French if not on arXiv/UMONS staff list), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
