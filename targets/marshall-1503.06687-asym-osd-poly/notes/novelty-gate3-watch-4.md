# Gate 3 Novelty Audit — `marshall-1503.06687-asym-osd-poly` (`watch-4`)

- **UTC timestamp:** `2026-12-25T08:33Z`
- **Reviewer:** `watch-4` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, and auditor `audit-5`; zero prior involvement)
- **Target:** Andrew M. Marshall, Catherine Meadows, & Paliath Narendran, *"On Unification Modulo One-Sided Distributivity: Algorithms, Variants and Asymmetry"*, *LMCS* **11**(2:11) (June 19, 2015, `doi:10.2168/LMCS-11(2:11)2015`, `arXiv:1503.06687v2`), §"On Asymmetric Unification and One-Sided Distributivity" (VoR p. 37; `OSD_V3.tex` L2762–2778): polynomial-time decision algorithm for asymmetric unification modulo one-sided distributivity (proved `YES`, unitary, via `LP+`/AVL-SLP-compressed DAG unification + top-down reachability check).
- **Verdict:** **PASS** (`0` prior polynomial-time solutions found; **closes Gate 2's `OpenAlex` residual** [`W1570997565`, `3/3` citers — all 3 already full-text scanned clean in Gate 2] and **closes Gate 2's `DataCite` timeout** [`0`/`0`/`11` inspected clean]; all mandatory registries, `GitHub`, `arXiv API`, `novelty_grep` `0/672`, and web queries clean; residuals disclosed below).

## 1. Local Dedup
- `tools/novelty_grep.py "1503.06687" "LMCS-11(2:11)2015" "one-sided distributivity" "asymmetric unification" "Tidén–Arnborg" "Tiden-Arnborg"`: **`0` lines across `0/672` local files**.

## 2. Citation Graph Audit (Closes Gate 2 OpenAlex Residual)
- **`OpenAlex` (`HTTP 200`, `W1570997565`, `doi:10.2168/LMCS-11(2:11)2015`):** `cited_by_count=3`, **`3/3` returned**:
  1. `2026` Droste & Fülöp, *Free polynomial strong bimonoids* (`10.1142/s0218196726500232`, `arXiv:2511.00992`) — full-text scanned clean in G2 `watch-1`.
  2. `2021` *Terminating Non-disjoint Combined Unification* (`10.1007/978-3-030-68446-4_6`, `hal-02967029`) — full-text scanned clean in G2 `watch-1`.
  3. `2020` Eeralla & Lynch, *Bounded ACh unification* (`10.1017/s0960129520000183`, `arXiv:1811.05602`) — full-text scanned clean in G2 `watch-1`.
- **`OpenCitations v2`:** `HTTP 200`, `2` citations (items #2 and #3 above).
- **`S2`:** not re-queried (G2 `watch-1` got `S2 DOI: 3/3`, same 3 papers).

## 3. Mandatory Registries, `GitHub`, `arXiv API` & Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `1503.06687` `{}`; `one-sided distributivity` (`outclaim: 2, program: 1, report: 69`, top 20 unrelated noise); `asymmetric unification` (`report: 7`, unrelated noise).
- **`hexagonmath.org` (`/api/v1/works`):** `1503.06687` `0`, `one-sided distributivity` `0`, `asymmetric unification` `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `[]`.
- **`Zenodo`:** `"1503.06687"` `0`; `"asymmetric unification" "distributivity"` `131` noise (not inspected past count; G2 saw `2` cosmology hits).
- **`Figshare`:** `'1503.06687'` `5` unrelated noise; `'asymmetric unification one-sided distributivity'` `0`.
- **`DataCite` (closes G2 timeout!):** `1503.06687` `0`, `LMCS-11(2:11)2015` `0`, `"asymmetric unification"` **`11`** — all 11 inspected: `1503.06687` (target itself), `1706.05066` & `1907.00227` (both scanned clean in G2), and `8` unrelated (`SignEcho`, multimodal models, cosmology, axiomatic science).
- **`HAL`:** `"1503.06687"` `0`, `"one-sided distributivity" "asymmetric"` `0`.
- **`GitHub` issues:** `"1503.06687"` `0`; `"asymmetric unification" "distributivity"` `0`; `"1503.06687"` returned `1` PR — `BoundlessResearch/OpenProblems#538` (proposal on *two-sided* distributivity with multiplicative unit $D_{f,g} \cup U_f$, unrelated to asymmetric OSD).
- **`arXiv API` (`HTTP 200`):** `all:"1503.06687"` `0`; `all:"asymmetric unification" AND all:distributivity` `1` (`1503.06687v2`, target itself).
- **`search_web` (`2` fresh queries):** `lefttosolve` `1503.06687`/`one-sided distributivity`, asymmetric unification OSD 2020–2026 — `0` prior polynomial-time solutions.

## 4. Disclosed Residuals
1. Any unindexed *UNIF* workshop paper, TR, or thesis not captured by `OA` `3/3`, `S2` `3/3`, `OCv2` `2/2`, `CR` `2/2`, `DC`, `HAL`, `arXiv`, `GH`, or web queries.
2. `Zenodo` `"asymmetric unification" "distributivity"` returned `131` broad hits (uninspected tail).
3. `isitsolved.com` API cap limits apply.
