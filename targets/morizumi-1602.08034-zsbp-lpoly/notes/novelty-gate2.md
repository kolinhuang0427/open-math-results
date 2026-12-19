# Gate 2 Novelty Receipt — `morizumi-1602.08034-zsbp-lpoly`

- **Timestamp (UTC):** `2026-12-13T10:49Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#854`: **ZERO prior proofs that polynomial-size `ZSBP` = `L/poly` (or uniform `= L`)** found across *IWOCA 2018* `10.1007/978-3-319-94667-2_22` [`CR` `0`, `OC` `0`, `S2` `0`], `origin/main` & `RESULTS.md`, `hexagonmath` [`3,605`], `isitsolved`, `novelty_grep.py` [`318` files], live arXiv `1602.08034v1`, `gh api search/code`, and web search!)
- **Exact statement checked:** Hiroki Morizumi, *Zero-Suppressed Computation: A New Computation Inspired by ZDDs*, `arXiv:1602.08034v1` (Feb 25, 2016) / *IWOCA 2018* (LNCS **10979**:263–272, *Zero-Suppression and Computation Models*, `doi:10.1007/978-3-319-94667-2_22`), §1 L110–112, §3.2, §4: **YES — nonuniform polynomial-size `ZSBP` = `L/poly` and logspace-uniform polynomial-size `ZSBP` = `L`** via direct `(n+1)`-copy sequential simulation (`size <= (n+1)s + 1`), plus Corollary 2 layered width `<= w + 2`. *(Zero-suppressed Boolean circuits, optimal blow-up factor, exact width `w`, and randomized/quantum/nondeterministic `ZSBP`s explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`10:47Z`), `novelty_grep.py` (`0/318`), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,605` works):** `0` relevant hits (`isitsolved` `zero-suppressed` matches are unrelated prose).
2. **Live arXiv API (`10:47Z`):** `1602.08034v1` (`2016-02-25T18:58:28Z`) remains latest version.
3. **Citation Tracking (`10.1007/978-3-319-94667-2_22`):**
   - `CR IWOCA18`: **`0`**, `OC IWOCA18`: **`0`**, `S2 IWOCA18`: **`0`**!
4. **GitHub Code Search (`gh api search/code`, `10:47Z`):** `"1602.08034"` (`10`, weekly arXiv/bib/GDMC2024/FX noise), `"zero-suppressed branching" OR "ZSBP" "L/poly"` (`0`), `repo:open-goat/pequalnp-proofs "1602.08034"` (`0`).
5. **Web Search (`google_search`, `10:47Z`):** 3 queries covering `Zero-Suppressed Computation Morizumi/ZSBP/L/poly`, `1602.08034`, `unordered ZDD branching program L/poly/logspace` -> `0` prior resolutions (`emergentmind.com` Dec 2025 explicitly notes `ZSBP` connections to `L/poly` remain open!).

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:1602.08034/citations` returned HTTP `429` (covered via `CR`/`OC`/`S2` on `10.1007/978-3-319-94667-2_22` = `0`/`0`/`0`); retry `S2 ARXIV:1602.08034` at Gate 3.
- Springer-paywalled *IWOCA 2018* LNCS **10979**:263–272 final PDF (vs. verbatim `arXiv:1602.08034v1` & Springer abstract), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English/Japanese papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
