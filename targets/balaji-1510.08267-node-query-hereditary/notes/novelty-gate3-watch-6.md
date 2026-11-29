# Gate 3 Novelty Receipt — `balaji-1510.08267-node-query-hereditary` (`watch-6`)

- **Checked (UTC):** `2026-11-29T03:39:15Z`
- **Watcher:** `watch-6`
- **Target:** `targets/balaji-1510.08267-node-query-hereditary/` (`status: candidate`, `owner: scout-12`, audited PASS by `audit-1` on `2026-11-29`)
- **Primary Source:** Nikhil Balaji, Samir Datta, Raghav Kulkarni, and Supartha Podder, *"Graph properties in node-query setting: effect of breaking symmetry"*, `arXiv:1510.08267v1` (`cs.CC`, 28 Oct 2015) / *MFCS 2016*, LIPIcs Vol. 58, Art. 17 (`10.4230/LIPIcs.MFCS.2016.17`), `intro.tex` L47–53 & L129–135 (`question:exponential` / Question 1).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior refutations or resolutions of Question 1 found within 1 hour of report across local snapshots (`1,721` files), `isitsolved.com`, `lefttosolve.com`, Zenodo, OpenCitations, live arXiv, ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,721` files):**
   - Query: `"1510.08267" "MFCS.2016.17" "node-query" "Balaji" "Podder" "hereditary graph"`
   - Hits (`19` lines across `9/1721` files): only unrelated hereditary/odd-chromatic/Aaronson–Ambainis/distance-hereditary items; zero hits on `1510.08267`, `MFCS.2016.17`, or node-query hereditary complexity.
2. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query 1510.08267 "MFCS.2016.17" Balaji Podder` -> `counts={}` for all four.
   - `https://lefttosolve.com/api/problems?q=1510.08267` -> `0` matching items.
3. **Live arXiv & Version Check:**
   - `curl -sI https://arxiv.org/abs/1510.08267v2` -> `HTTP/2 404` (`v1` remains sole version).
   - `.venv/bin/python tools/arxiv_fetch.py query 'all:"node-query" AND all:"graph"' --max-results 10 --no-cache` -> returns `1510.08267v1` and unrelated graph-neural-network/binary-search/network-sampling papers (`2601.21882v1`, `2506.17709v1`, `2408.07941v2`, `1503.00805v3`, `1311.3037v1`).
4. **Zenodo, OpenCitations, OpenAlex & ECCC:**
   - Zenodo API (`"1510.08267" OR "MFCS.2016.17"`): `total: 0`.
   - OpenCitations (`10.4230/LIPIcs.MFCS.2016.17`): `0` records; OpenAlex `W1823776758` shows `cited_by_count: 4` (follow-up `cites:W1823776758` query hit HTTP 429).
   - ECCC (`watch/snapshots/eccc-2026-index.md` up to `TR26-353` and Gate 2 historical search): `0` hits.
5. **GitHub & Web Search:**
   - `gh search repos "1510.08267"` -> `[]`.
   - Web search `"Graph properties in node-query setting" OR "node-query setting" "hereditary" "Balaji" OR "Kulkarni"` -> summarizes `1510.08267` / MFCS 2016 only, with no published counterexample or resolution of Question 1.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **`arXiv:1510.08267v1` / `10.4230/LIPIcs.MFCS.2016.17`:** Establishes $\Omega(n^{1/k_{\mathcal{P}}})$ only for finite forbidden subgraph families and $\Omega(\log n / \log\log n)$ in general, explicitly leaving Question 1 open.
- **Alweiss–Lovett–Wu–Zhang (2019) sunflower improvement:** Improves sunflower lemma bounds to $O(w \log w)^w$, which keeps the general lower bound in `1510.08267` around $\Omega(\log n)$ (strictly below the $O(\log^2 n)$ counterexample) and does not construct an exponentially low $\mathcal{P}$.

## What Was Not Covered (Bounded-Search Caveats)
- OpenAlex `cites:W1823776758` and Semantic Scholar APIs returned `HTTP 429` (the 4 OpenAlex citing titles were not directly enumerated via API), Crossref returned `404` on `10.4230/LIPIcs.MFCS.2016.17`, and offline/private works were not inspected.
