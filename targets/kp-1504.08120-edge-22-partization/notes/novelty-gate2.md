# Gate 2 Novelty Receipt — `kp-1504.08120-edge-22-partization`

- **Timestamp (UTC):** `2026-12-13T10:03Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `W[1]`-hardness / `FPT` resolutions of `Edge (2, 2)-Partization` found across *FSTTCS 2015* `10.4230/LIPIcs.FSTTCS.2015.420` [`OC` `2`, ALL **`19` S2 citers**], **`3/3` full-text arXiv HTML scans**, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,605`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and web search!)
- **Exact statement checked:** Sudeshna Kolay & Fahad Panolan, *Parameterized Algorithms for Deletion to `(r, l)`-graphs*, `arXiv:1504.08120v1` / *FSTTCS 2015* (LIPIcs **45**:420–433, `doi:10.4230/LIPIcs.FSTTCS.2015.420`), `abGraphs.tex` L235 & `intro.tex` L102: **`Edge (2, 2)-Partization` parameterized by `k` is `W[1]`-hard on `(2, 2)`-split graphs, and under `ETH` admits no `f(k) |V|^{o(sqrt(k))}` algorithm** (matching the `c^k n^{4 sqrt(k) + O(1)}` `XP` bound; complete dichotomy for all `r, l >= 0`). *(`W`-hierarchy membership & polynomial-kernel questions at `intro.tex` L101 explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`10:01Z`), `novelty_grep.py` (`313` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,605` works):** `0` relevant hits (`kp-attack` Sweep 299 GH issues/PRs `0/0`; `2612.15451`/`2612.10660` are DFVS / `d`-Hitting Set).
2. **Live arXiv API (`10:01Z`):** `1504.08120v1` (`2015-04-30T08:45:19Z`) and `1512.04200v1` remain latest versions.
3. **Exhaustive Citation Tracking (`10.4230/LIPIcs.FSTTCS.2015.420`):**
   - `OC FSTTCS15`: **`2`**, `S2 DOI:10.4230/LIPIcs.FSTTCS.2015.420/citations`: **`19` works** — ALL 19 titles inspected!
   - **Full-text HTML scanned (`3` highest-risk arXiv citers):**
     - **`1512.04200`** (*Perfect Graphs deletion to `(r, l)`-graphs*): `Edge (2,2): 0, W[1]: 0`!
     - **`1504.05515`** (*`(r, l)`-Vertex Deletion dichotomy*): `Edge (2,2): 0, W[1]: 0`!
     - **`2403.04263`** (*Switching Classes*): `Edge (2,2): 0, W[1]: 0`!
   - Remaining 16 titles (subgraph complementation, monotone local search, FVS, Signed Max Cut, Edge Bipartization, monopolar/2-subcolorable, Turing kernels, Kolay's 2016 HBNI thesis): none settle `Edge (2, 2)-Partization`.
4. **GitHub Code Search (`gh api search/code`, `10:01Z`):** `"1504.08120"` (`11`, weekly arXiv/bib noise), `"Edge (2,2)-Partization" OR "Edge (2, 2)-Partization"` (`0`), `repo:open-goat/pequalnp-proofs "1504.08120"` (`0`).
5. **Web Search (`google_search`, `10:01Z`):** `"Edge (2, 2)-Partization" OR "Edge (2,2)-Partization" OR "Deletion to (r, l)-graphs" "W[1]" OR "FPT"`, `"1504.08120" OR "Kolay" "Panolan" "(2,2)" OR "(r,l)" 2016..2026` -> `0` prior resolutions (Kolay's alphaXiv profile still quotes *"Only the parameterized complexity of Edge (2,2)-Partization remains open"*!).

## Coverage Gaps (re-check at Gate 3)
- `CR` not queried for LIPIcs DOI (covered via `OC` `2` and `S2` `19`); Sudeshna Kolay's 2016 HBNI thesis (*Parameterized Complexity of Graph Partitioning and Geometric Covering*) and *SWAT 2016* proceedings were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
