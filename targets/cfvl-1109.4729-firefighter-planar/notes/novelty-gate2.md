# Gate 2 Novelty Receipt — `cfvl-1109.4729-firefighter-planar`

- **Timestamp (UTC):** `2026-12-13T11:37Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#932`: **ZERO prior `FPT` or `W[1]`-hardness resolutions of `Maximum k-Vertex Protection` (`MAXPROTECT`) on planar or apex-minor-free graphs** found across *JCSS* 2014 `10.1016/j.jcss.2014.03.001` [`CR=20, OC=20, S2=28`], *IPEC 2011* `10.1007/978-3-642-28050-4_2` [`CR=10, OC=12, S2=22`], *ISAAC 2011* `10.1007/978-3-642-25591-5_66` [`CR=5, OC=7, S2=11`], **`3/3` full-text arXiv HTML scans**, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,640`], `isitsolved`, `novelty_grep.py` [`328`], and web search!)
- **Exact statement checked:** Marek Cygan, Fedor V. Fomin, & Erik Jan van Leeuwen, *Parameterized Complexity of Firefighting Revisited*, `arXiv:1109.4729v1` (Sep 22, 2011) / *IPEC 2011* / merged *J. Comput. System Sci.* **80**(7):1285–1297 (2014, `doi:10.1016/j.jcss.2014.03.001`, `hal-01505557`), §4 Open Problem 1 (`conclusion.tex` L4–6): **`MAXPROTECT` is deterministically `FPT` on planar graphs (`2^{O(k^3 log k)} n^{O(1)}`) and every minor-closed class of bounded local treewidth (apex-minor-free graphs)**. *(Open Problems 2–3, non-minor-closed classes, single-exponential `2^{O(k)}`, and kernelization explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`11:34Z`), `novelty_grep.py` (`328` files; only `sweep301` `0/0` log), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,640` works):** `0` relevant hits.
2. **Exhaustive Citation Tracking (3 DOIs — ALL `28 + 22 + 11` S2 titles inspected!):**
   - `10.1016/j.jcss.2014.03.001` (*JCSS* 2014): `CR=20, OC=20, S2=28`.
   - `10.1007/978-3-642-28050-4_2` (*IPEC 2011*): `CR=10, OC=12, S2=22`.
   - `10.1007/978-3-642-25591-5_66` (*ISAAC 2011*): `CR=5, OC=7, S2=11`.
   - **Full-text HTML scanned (`3` highest-risk arXiv citers; `2101.10814` had no HTML):**
     - **`1705.10923`** (*Saving Critical Nodes with Firefighters is FPT*): `MAXPROTECT: 0, planar: 0, unbreakable: 0`.
     - **`1711.10227`** (*On Structural Parameterizations of Firefighting*): `MAXPROTECT: 0, planar: 0, unbreakable: 0`.
     - **`2203.15509`** (*Firefighter Problem with Minimum Budget*): `MAXPROTECT: 0, planar: 0`.
3. **GitHub Code Search (`gh api search/code`, `11:34Z`):** `"1109.4729"` (`14`, weekly arXiv / Erik Jan van Leeuwen's homepage / CLOCs / Quadrotor noise).
4. **Web Search (`google_search`, `11:34Z`):** 3 queries covering `MAXPROTECT / Maximum k-Vertex Protection planar FPT`, `1109.4729 Cygan Fomin van Leeuwen`, `firefighter planar graphs FPT saved/protected` -> `0` prior resolutions (`hal-01505557` confirms open).

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` returned secondary `429` (`retry after ~1317s`) on `"MAXPROTECT" "planar"` and `repo:open-goat/pequalnp-proofs "1109.4729"` at `11:34Z` (re-run at Gate 3 once cooldown clears; `watch-c-1` Sweep 301 already checked live `search/issues` `0/0`).
- `arxiv_fetch.py` returned no stdout for `1109.4729` (verified `1109.4729v1` `2011-09-22` locally); `2101.10814` PDF (no arXiv HTML), Elsevier-paywalled *JCSS* **80** final PDF (vs. `hal-01505557` & `1109.4729v1`), and non-arXiv items among the `28` S2 citers were not read cover-to-cover.
- `pequalnp.com` SPA internals, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
