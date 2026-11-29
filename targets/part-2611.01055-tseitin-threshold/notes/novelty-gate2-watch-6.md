# Gate 2 Novelty Receipt — `part-2611.01055-tseitin-threshold` (`watch-6`)

- **Checked (UTC):** `2026-11-29T02:30:35Z`
- **Watcher:** `watch-6`
- **Target:** `targets/part-2611.01055-tseitin-threshold/` (`status: candidate`, `owner: attack-6`)
- **Primary Source:** Fedor Part, *"Nonnegative Rank Bounds for the Algebraic Monotone Calculus"*, `arXiv:2611.01055v1` [`cs.CC`] (`2026-10-31`) / `ECCC TR26-305` (Nov 2026), Section 5, Open Problem 3 (*The Tseitin threshold*, `main.tex` L3873–3880).
- **Verdict:** **PASS (OPEN / NOVEL)** — `arXiv:2611.01055v1` / `ECCC TR26-305` has `0` citations and no follow-up resolutions across local snapshots, `isitsolved.com`, ECCC, arXiv, OpenAlex, GitHub (`aftd-platform` checked directly), or web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,690` files):**
   - Query: `.venv/bin/python tools/novelty_grep.py "2611.01055" "TR26-305" "Fedor Part" "Algebraic Monotone Calculus" "tseitin-threshold"`
   - Hits (`6` lines across `4/1690` files): `watch/snapshots/arxiv/citing_papers.{json,md}` (`OpenAlex cited_by=0; S2=0`), `watch/snapshots/eccc-2026-index.md` (`TR26-305`), and `watch/snapshots/hexagonmath-index.md` (unrelated historical note `hexagon:2611.01055` on Sophie Germain).
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query`):**
   - Queries: `Part`, `2611.01055`, `Tseitin` -> `2611.01055` (`counts={}`), `Tseitin` (`counts={}`), `Part` (`0` AMC hits).
3. **Live arXiv API (`tools/arxiv_fetch.py`):**
   - `query --id-list 2611.01055` and `query 'all:"Algebraic Monotone Calculus" OR all:"2611.01055"' --max-results 10`: sole result is `2611.01055v1` (`2026-10-31T15:52:02Z`).
4. **OpenAlex API:**
   - Queried `https://api.openalex.org/works?search=Nonnegative+Rank+Bounds+for+the+Algebraic+Monotone+Calculus`: returned `W7225154788` (`2026`, `cited_by_count: 0`).
5. **ECCC (`https://eccc.weizmann.ac.il/year/2026/`):**
   - Indexed all `352` 2026 reports through `TR26-353` (`2026-11-29`); `TR26-305` is Part's paper and no subsequent 2026 ECCC report addresses AMC Tseitin thresholds or weak-parity rank.
6. **GitHub Code Search & Direct File Inspection:**
   - `gh search code "2611.01055"` and `gh search code "TR26-305"` (`0` hits for `TR26-305`; `2611.01055` hits `cxy0714/research-news`, `ehijano/rss_fetch`, and `rainwangphy/aftd-platform`).
   - Directly inspected `rainwangphy/aftd-platform` (`DepthThreeAmcOfBoundedBias.lean`, `HasDepthThreeAmcBoundedBiasProof.lean`) and searched `repo:rainwangphy/aftd-platform` for `tseitin` and `weak_parity` (`0` hits): `aftd-platform` formalizes only Section 2.3 definitions and Prop 2.2 soundness from `2611.01055`, not Open Problem 3.
7. **Web Search:**
   - Query: `"2611.01055" OR "TR26-305" OR "Algebraic Monotone Calculus" "Tseitin"` -> only summarizes `arXiv:2611.01055v1` / `ECCC TR26-305`, with no follow-up resolutions.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **`rainwangphy/aftd-platform` (`lean/AFTD/Kb/Tcs/*.lean`):** Formalizes Section 2.3 AMC definitions (`IsRankOneProduct`, `HasDepthThreeAmcProof`, `HasDepthThreeAmcBoundedBiasProof`, `DepthThreeAmcSoundness`, `DepthThreeAmcOfBoundedBias`); contains zero Tseitin or weak-parity rank bounds.
- **`targets/part-2611.01055-amc-sep-const/` (`status: parked`):** Sibling target from the same paper addressing Open Problem 7 (`main.tex` L3900–3904), distinct from Open Problem 3 (`L3873–3880`).
- **HexagonMath `2611.01055`:** Unrelated Sophie Germain historical note sharing the numeric ID on `hexagonmath.org`.

## What Was Not Covered (Bounded-Search Caveats)
- Private/unindexed repositories, paywalled articles not yet indexed by OpenAlex/arXiv, and Semantic Scholar live API (not re-queried after `429` in `notes/novelty-attack.md`, covered via OpenAlex `cited_by: 0` + arXiv + ECCC).
