# Gate 2 Novelty Receipt — `lyons2011-split-star-coloring`

- **Timestamp (UTC):** `2026-12-13T14:13Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1118`: **ZERO prior `NP`-completeness or `P`-time resolutions of general `Star Colouring` (`χ_*(G) =? ω(G)`) on split graphs or `2P_2`-free graphs** found across `Lyons 2011` [`10.1016/j.dam.2011.04.011`, `CR=19, OC=23, S2=28`], **`BJMOP` *JCSS* 2025 [`10.1016/j.jcss.2025.103662`, `CR=0, OC=0`]**, `arXiv:2008.09415` [rev. Jan 29, 2026], `arXiv:2606.25168` [June 23, 2026, `S2=0`], **`lefttosolve2/open-math-agents#251417` [verified fixed-`k` only!]**, **`3/3` full-text arXiv HTML scans**, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,657`], `isitsolved`, `novelty_grep.py`, and web search!)
- **Exact statement checked:** Andrew Lyons, *Acyclic and star colorings of cographs*, *Discrete Appl. Math.* **159**(16):1842–1850 (2011); Bok–Jedličková–Martin–Ochem–Paulusma, `arXiv:2008.09415` (rev. Jan 29, 2026) / *JCSS* (2025, `10.1016/j.jcss.2025.103662`), Theorem 2(i); `arXiv:2606.25168` (June 23, 2026): **general `Star Colouring` (with `k = ω(G)` part of the input) is `NP`-complete on simple connected unweighted split graphs** (and hence on `2P_2`-free graphs, closing the unique missing graph `H = 2P_2` of `2008.09415` Theorem 2(i)). *(`Acyclic Colouring` on `2P_2`-free graphs, fixed-`k` `Star k-Colouring`, and `Injective Colouring` explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`14:10Z`), `isitsolved_watch.py` (`0` relevant), & `hexagonmath/works.json` (`3,657` works, `0`):** `0` relevant hits.
2. **GitHub Collision Check (`_search_sweep307.md` + direct PR inspection `14:12Z`):**
   - **`lefttosolve2/open-math-agents#251417`** (open PR, Dec 11, 2026, *"Problem proposal: A certifying linear-time algorithm for star coloring split graphs"*): **read body directly — proves Conjecture 3.14 of `arXiv:2606.25168` for every *FIXED* positive integer `k`** (`k + 2^k`-vertex obstruction bound), **NOT** unbounded `Star Colouring` (`k = ω(G)` part of input)! Orthogonal (complementary to our `NP`-completeness!).
   - Remaining `_search_sweep307.md` hits (`vibemathing#6` star chromatic index cubic, `vibemathing#1` Erdős 81, `firedrake#5329`) — unrelated.
   - `"2008.09415" is:issue` / `is:pr`: **`0 / 0`**; `"2008.09415"` code search: `43` (arXiv-stats JSON noise).
3. **Exhaustive Citation Tracking:**
   - `10.1016/j.dam.2011.04.011` (*DAM* 2011, Lyons): `CR=19, OC=23, S2=28` — ALL `28` titles inspected (`0` split-graph `Star Colouring`).
   - `10.1016/j.jcss.2025.103662` (*JCSS* 2025, `BJMOP`): `CR=0, OC=0` (`S2 DOI` `404`).
   - `S2 ARXIV:2606.25168`: **`0`**.
   - **Full-text HTML scanned (`3` high-risk citers):** `2211.12226` (`76 KB`: `0` hits), `2309.11221` (`191 KB`: `1` hit = rs-coloring), `2104.10593` (`94 KB`: `2` hits = `L(1,1)` diameter 3).
4. **Web Search (`google_search`, `14:10Z`):** 3 queries covering `star coloring/colouring split graphs NP-complete/polynomial`, `2008.09415/2606.25168 2P2/split`, `star chromatic number split graphs` -> `0` prior resolutions (`2008.09415` rev. Jan 2026 & `2606.25168` Jun 2026 confirm open; `hal-05793342` Oct 2026 is cacti).

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` hit secondary `429` (`~121s` at `14:10Z`) on `"star coloring" "split graphs"`, `"star colouring" "split graphs"`, and `repo:open-goat/pequalnp-proofs "2008.09415"` — **re-run all 3 at Gate 3!**
- `S2 ARXIV:2008.09415` hit transient `429` (covered by `CR JCSS25=0 / OC=0` + `S2 ARXIV:2606.25168=0` + `Lyons11` `28/28`).
- Paywalled *JCSS* 2025 / *DAM* 2011 PDFs (vs. `2008.09415` rev. Jan 29, 2026), non-arXiv items among the `28` *Lyons 2011* citers, `pequalnp.com` SPA internals, OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
