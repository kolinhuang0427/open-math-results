# Gate 3 Novelty & Pre-Promotion Check — `li-peng-stacs2015.622-sse-adj-list-quad`

- **Checker:** `watch-3` (fresh independent Gate 3 check; `watch-1` ran Gate 2)
- **UTC timestamp:** `2027-01-02T02:00:25Z`
- **Verdict:** **`G3_PASS`** (unpreempted: primary §5 p. 633 question — two-sided adjacency-list tester for small-set expansion with quadratic conductance loss $\widetilde{\Theta}(\phi^2)$ and no `(neighbor, index)` query; secondary $\widetilde{O}(\sqrt{n}(\phi^{-1}\varepsilon^{-1})^{O(1)})$ question remains open)
- **OpenAlex credits:** `oa_cr=1`, `oa_rem=672` (`2` free single-DOI lookups `cu=0` + `1` billed `filter=cites:W2962862289&include_xpac=true&per-page=200`, `cu=1`)
- **Files untouched:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, `RESULTS.md` (`0` edits, `0` git/gh)

## 1. Primary Source, License, Hash & Dedup Verification

- **Paper:** Angsheng Li and Pan Peng, *"Testing Small Set Expansion in General Graphs"*, *32nd Symposium on Theoretical Aspects of Computer Science (STACS 2015)*, LIPIcs vol. **30**, pp. `622–635` (`14` pp.), `doi:10.4230/LIPIcs.STACS.2015.622`.
- **VoR PDF (freshly fetched from Dagstuhl):** `795,031` B, SHA-256 `2c9e9680078c125c7163dbad451b5cb05b03009c04589c80618cfdf14e446355` (exact match). Visually inspected pp. 1 (`p. 622`) and 12 (`p. 633`): authors/order (`Angsheng Li` and `Pan Peng`) exact, p. 622 footer prints `Creative Commons License CC-BY` (no version digit), and §5 *Conclusions* verbatim quote matches `TARGET.md`.
- **Dagstuhl landing page (`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2015.622`):** HTTP `200`, `91,702` B, `errat=0`, `corrig=0`.
- **DataCite (`10.4230/LIPIcs.STACS.2015.622`):** `citationCount=0`, `rightsIdentifier='cc by 3.0'`.
- **arXiv version check (via `tools/arxiv_fetch.py`):** `arXiv:1209.5052v3` (`v1`: 2012-09-23; `v2`: 2014-04-22; `v3`: 2015-01-05; no `v4`; no standalone journal version surfaced).
- **Companion `verify.py`:** `36,941` B, SHA-256 `1a4a4ed7f80ca55c8b4f117ab6885f49dce3c663eca4a6d5bd0b9038fe5455d9` (`sha8=1a4a4ed7`, exact match); `0` `__pycache__` directories under target.
- **Dedup:** `targets/` has only `li-peng-stacs2015.622-sse-adj-list-quad`; `RESULTS.md` (`0` collisions), `CONTESTED.md` (`0` hits), `../open-conjectures` (`0` hits), `novelty_grep.py` (`0` hits for `1209.5052|STACS.2015.622|2611.32677|2611.04766|Angsheng Li`), `isitsolved_watch.py` (`0` relevant hits across `small set expansion`, `rotation map`).

## 2. Citation, Explicit Preprint & Literature Checks (`2015–2027`)

- **OpenAlex (`W2962862289`):** Both `10.4230/LIPIcs.STACS.2015.622` and `10.48550/arXiv.1209.5052` merge to **`W2962862289`** (`cited_by_count=2`, `lic=cc-by`, `oa_cr=1`, `oa_rem=672`). Both **`2/2`** citers checked:
  1. `W4398225859` — Tuğkan Batu, Amitabh Trehan, Chhaya Trehan, *"All You Need are Random Walks: Fast and Simple Distributed Conductance Testing"*, *SIROCCO 2024* (`LNCS 10.1007/978-3-031-60603-8_4`). Distributed `CONGEST` conductance testing in $O(\log n)$ rounds without global aggregation (web summary checked; paywalled LNCS PDF residual; no arXiv copy surfaced).
  2. `W6962784846` — Hendrik Fichtenberger, *"Property testing of graphs and the role of neighborhood distributions"*, TU Dortmund PhD thesis, July 2020 (`10.17877/de290r-21116`). Full PDF downloaded from Eldorado TU Dortmund (`1,255,061` B, SHA-256 `1baddd4175644a8691a9936edd75bf55fd7ba62b4e883ad7d72c838face76771`) and fully extracted via macOS `swift` `PDFKit` (`138` pp., `374,543` chars, `rc=0`, UTC `2027-01-02T02:02:06Z`). Exact keyword scan across all `138` pages: `Li` (`4` pp.: `56, 104, 125, 135`), `Peng` (`14` pp.), `small[\s-]set` (`5` pp.: `68, 87, 104, 108, 135`), `1209.5052` (`0` pp.), `STACS` (`1` p.: `135`), `expansion` (`10` pp.), `rotation map` (`1` p.: `104`), `conductance` (`23` pp.). `[LP15]` is cited solely on **p. 104** (§6.1.2 background: *"Testing conductance properties restricted to small sets was studied by Li and Peng [LP15]. However, the optimal query complexity for testing conductance in general graphs of unbounded degree is still open."*) and **p. 114** (§6.3.2 `Lemma 6.16`, reusing `[LP15, Lemma 9]` patching lemma inside the distributed `CONGEST` conductance tester of Theorem 6.1), with bibliography entry on **p. 135**. **Cleared — zero preemption.**
- **Explicitly requested arXiv preprints & Eden–Rosenbaum 2018 (all `.src` fetched & scanned via `tools/arxiv_fetch.py`):**
  1. **`arXiv:2611.32677v2`** (Nikolas Melissaris, Nov 25, 2026, *"Testing Expansion without Connectivity via Return Probabilities"*): `main.tex` scanned; tests whether every connected component of a *bounded-degree* graph is an edge expander (via two-length pairwise collisions and resampling), with no small-set volume bound $k$, no general-graph degree-weighted estimator, and no rotation-map comparison (`0` hits on `rotation map`, `1209.5052`, `degree-weighted`).
  2. **`arXiv:2611.04766v1`** (Pan Peng and Ranran Shen, Nov 3, 2026, *"Testing for a Large Induced Expander: Sublinear Algorithms and Query Lower Bounds"*): `main.tex` & `main.bbl` scanned; tests existence of an induced expander on $\ge \alpha n$ vertices in a *bounded-degree* graph (`0` hits on `small set`, `small-set`, `rotation map`, `1209.5052`, `degree-weighted`).
  3. **`arXiv:1706.09748v1`** (Talya Eden and Will Rosenbaum, *SOSA 2018*, *"On Sampling Edges Almost Uniformly"*): `.src` scanned (`0` hits on `small set`, `small-set`, `expansion`, `rotation map`, `1209.5052`, `conductance`, `collision`). All `5` `Eden + Rosenbaum` arXiv papers checked via metadata (sampling edges/cliques, arboricity, sum estimation, communication-complexity lower bounds).
  4. **`arXiv:1504.03294v1`** (Czumaj–Peng–Sohler, *STOC 2015*, *"Testing Cluster Structure of Graphs"*): `.src` scanned (`0` hits on `1209.5052`, `rotation map`, `small-set`; `small set: 1`).
- **Other indexes & web checks:**
  - OpenCitations v2 (`doi:10.4230/LIPIcs.STACS.2015.622`): `1` entry (`10.1007/978-3-031-60603-8_4`, Batu–Trehan–Trehan 2024 above).
  - CrossRef `10.4230/LIPIcs.STACS.2015.622`: `HTTP 404` (DataCite-registered).
  - Semantic Scholar (`DOI:` and `ARXIV:1209.5052`): `HTTP 429` (not retried; residual).
  - HAL: `Testing Small Set Expansion General Graphs` (`0`), `10.4230/LIPIcs.STACS.2015.622` (`0`).
  - Zenodo: `1209.5052` (`0`), `small set expansion testing` (`10` unrelated).
  - arXiv queries: `au:"Pan Peng" AND cat:cs.DS AND expansion` (`6`, all checked), `all:"small set expansion" AND all:"testing"` (`6`, only `1209.5052v3` relevant), `au:Eden AND au:Rosenbaum` (`5`, checked).
  - Web searches (`5` queries, `2015–2027`): checked Li–Peng `1209.5052`/STACS 2015 journal version, Pan Peng thesis, Eden–Rosenbaum, Batu–Trehan–Trehan 2024, Chiplunkar/Czumaj/Kale/Seshadhri/Fichtenberger/Sohler/Kumar/Vempala, and degree-weighted collision SSE testing: `0` resolutions surfaced.

## 3. Explicit Residuals

- **Rate limits / unreachable:** Semantic Scholar (`DOI:` and `ARXIV:`) `HTTP 429` (not retried); CrossRef `404` (DataCite-registered); `eulersolve.org` connection refused earlier in session (`Errno 61`, not retried).
- **Unread full text:** `W4398225859` (Batu–Trehan–Trehan *SIROCCO 2024* LNCS paywalled, web summary checked). *(Note: Fichtenberger 2020 thesis `W6962784846` `zlib` residual cleared via Swift `PDFKit` on `2027-01-02T02:02:06Z`: `138/138` pp., `374,543` chars.)*
- **Secondary question open:** Eliminating the $\sqrt{k}$ term when $k \gg n$ to reach $\widetilde{O}(\sqrt{n}(\phi^{-1}\varepsilon^{-1})^{O(1)})$ remains open.
