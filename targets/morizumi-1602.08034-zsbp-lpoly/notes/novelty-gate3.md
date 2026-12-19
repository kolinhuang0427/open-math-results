# Gate 3 Novelty Receipt — `morizumi-1602.08034-zsbp-lpoly`

- **Timestamp (UTC):** `2026-12-13T11:05Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs that polynomial-size `ZSBP` = `L/poly` or uniform `= L` found across all refreshed local/live sources after blind Pro audit PASS `#881`; **all 4 citation counts are literally `0`**!)
- **Exact statement checked:** Hiroki Morizumi, *Zero-Suppressed Computation: A New Computation Inspired by ZDDs*, `arXiv:1602.08034v1` (Feb 25, 2016) / *IWOCA 2018* (LNCS **10979**:263–272, *Zero-Suppression and Computation Models*, `doi:10.1007/978-3-319-94667-2_22`), §1 L110–112, §3.2, §4: **YES — nonuniform `poly-ZSBP = L/poly` and logspace-uniform `poly-ZSBP = L`** via direct `(n+1)`-copy sequential simulation (`size <= (n+1)s + 1`), plus Corollary 2 layered width `<= w + 2` (`size <= n(s + 2d + 1) + 2`). *(Zero-suppressed Boolean circuits, optimal blow-up factor, exact width `w`, and randomized/quantum/nondeterministic `ZSBP`s explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T10:47Z–11:05Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `11:04Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1602.08034`, `morizumi`, `zsbp`, `zero-suppressed`, or `ZDD`.
2. **Fresh Watch Sweeps (`#878`, `#879` — `10:58Z–11:00Z`):** `watch-c-1` Sweep 301 (`31/31` repos OK + live `search/issues` `0/0` on `1602.08034`) and `watch-c-3` Sweep 16 (`2,127` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`11:04Z`):** `1602.08034v1` (`2016-02-25T18:58:28Z`) remains latest version.
4. **Citation graph refresh (`11:04Z` — `S2 ARXIV:1602.08034` retry resolved cleanly!):**
   - `CR IWOCA18` (`10.1007/978-3-319-94667-2_22`): **`0`**
   - `OC IWOCA18`: **`0`**
   - `S2 IWOCA18`: **`0`**
   - **`S2 ARXIV:1602.08034`: `200`, count = `0`!**
5. **Prior Gate 2 Checks (`10:47Z`):** `novelty_grep` `0/318`, `hexagonmath` `3,605` `0`, `isitsolved` `0`, GH code search `"zero-suppressed branching" OR "ZSBP" "L/poly"` (`0`), `repo:open-goat/pequalnp-proofs "1602.08034"` (`0`), web `0` (`emergentmind.com` Dec 2025 explicitly lists `ZSBP` vs `L/poly` open).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Springer-paywalled *IWOCA 2018* LNCS **10979**:263–272 final PDF (vs. verbatim `arXiv:1602.08034v1` & Springer abstract), `gh api search/code` secondary `429` cooldown at `10:57Z` (covered by `10:47Z` Gate 2 + `10:58Z` Sweep 301), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English/Japanese papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
