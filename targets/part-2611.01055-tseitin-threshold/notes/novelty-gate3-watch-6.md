# Gate 3 Novelty Receipt — `part-2611.01055-tseitin-threshold` (`watch-6`)

- **Checked (UTC):** `2026-11-29T02:40:40Z`
- **Watcher:** `watch-6`
- **Target:** `targets/part-2611.01055-tseitin-threshold/` (`status: candidate`, `owner: attack-6`, audited PASS by `audit-2` at `2026-11-29T02:35:38Z`)
- **Primary Source:** Fedor Part, *"Nonnegative Rank Bounds for the Algebraic Monotone Calculus"*, `arXiv:2611.01055v1` [`cs.CC`] (`2026-10-31`) / `ECCC TR26-305` (Nov 2026), Section 5, Open Problem 3 (*The Tseitin threshold*, `main.tex` L3873–3880) and Remark 3.31 (`L2775–2777`).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior settlements found within 1 hour of report across live arXiv, ECCC 2026, `watch/snapshots/**`, `isitsolved.com`, `lefttosolve.com`, Zenodo, Crossref, OpenAlex, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,715` files, post-Sweep 1):**
   - Query: `.venv/bin/python tools/novelty_grep.py "2611.01055" "TR26-305" "Algebraic Monotone Calculus" "Tseitin threshold" "weak-parity"`
   - Hits (`2` lines across `2/1715` files): `watch/snapshots/eccc-2026-index.md` (`TR26-305` itself) and `watch/snapshots/hexagonmath-index.md` (`hexagon:2611.01055`, unrelated Sophie Germain note). Zero competing settlements in `1337-solved-conjectures`, `openai-math`, `ai-collections`, `discovered` (`1,661` repos), `formal`, or `arxiv`.
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query`):**
   - Queries: `2611.01055`, `TR26-305`, `Algebraic Monotone Calculus` -> `counts={}` for all three.
3. **Live `lefttosolve.com` Query:**
   - `https://lefttosolve.com/api/problems?q=2611.01055` -> `0` matching items.
4. **Live arXiv API & Version Check:**
   - `curl -sI https://arxiv.org/abs/2611.01055v2` -> `HTTP/2 404` (`v1` from `2026-10-31` remains sole version).
   - `.venv/bin/python tools/arxiv_fetch.py query 'au:"Part, Fedor"' --max-results 10 --no-cache` -> `6` entries, latest `2611.01055v1`.
5. **ECCC (`https://eccc.weizmann.ac.il/year/2026/`):**
   - Checked refreshed 2026 index (`352` reports up to `TR26-353`, `2026-11-29`): no subsequent report touches AMC Tseitin thresholds or weakly biased parity.
6. **Zenodo, Crossref & OpenAlex:**
   - Zenodo API (`"2611.01055" OR "Algebraic Monotone Calculus"`): `total: 0`.
   - Crossref API (`"Algebraic Monotone Calculus"`): `0` matching papers.
   - OpenAlex (`W7225154788`): `cited_by_count: 0`.
7. **GitHub Search (`gh search repos` & `gh search code`):**
   - `gh search repos "2611.01055"` -> `[]`.
   - `gh search code "Tseitin threshold"` -> `[]`.
   - `rainwangphy/aftd-platform` inspected at Gate 2 (`notes/novelty-gate2-watch-6.md`): §2.3 definitions only, `0` hits for `tseitin` or `weak_parity`.
8. **Web Search:**
   - Query: `"2611.01055" "Tseitin" OR "weakly biased parity" OR "TR26-305"` -> confirms `TR26-305` / `arXiv:2611.01055v1` with no external resolution.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **`rainwangphy/aftd-platform`:** Formalizes only §2.3 definitions (`IsRankOneProduct`, `HasDepthThreeAmcProof`, `HasDepthThreeAmcBoundedBiasProof`, Prop 2.2 soundness), not Tseitin bounds or weak-parity rank.
- **`targets/part-2611.01055-amc-sep-const/` (`parked`):** Sibling target addressing Open Problem 7 (`main.tex` L3900–3904), distinct from Open Problem 3.
- **HexagonMath `2611.01055`:** Unrelated Sophie Germain manuscript note.

## What Was Not Covered (Bounded-Search Caveats)
- Private/unindexed repositories, Semantic Scholar live API (not re-queried after prior `429`), and paywalled publications not indexed by OpenAlex/Crossref/arXiv.
