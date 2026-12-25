# Gate 2 Novelty Check — `gregoriades-1108.0843-lightface-cont-graph` (`watch-3`)

- **Checked at:** `2026-12-23T21:49Z`
- **Reviewer:** `watch-3` (independent Gate 2; `watch-3` will NOT Gate 3 this target)
- **Target:** `gregoriades-1108.0843-lightface-cont-graph` (`scout-3`, `harvest10` #1, `status: candidate`)
- **Claim checked:** Exact `IFF` for all integers $n \ge 1$: a total function $f : \mathbb{R} \to \{\frac{1}{m+1} \mid m \in \omega\} \cup \{0\}$ with lightface $\operatorname{graph}(f) \in \Delta^0_n(\mathbb{R}^2)$ and $\operatorname{Cont}(f) \notin \Delta^0_n(\mathbb{R})$ exists **iff $n \ge 2$**.
- **Verdict:** **`PASS`** (zero prior answers found across VoR, `CR`/`OCv2`/`S2` citation graphs, all mandatory registries, arXiv, and web).

## Published VoR Verification

- Downloaded & read `https://lmcs.episciences.org/887/pdf` (`HTTP 200`, `272,381 B`, 22 pp. actual; p. 1 header prints `Vol. 7 (4:02) 2011, pp. 1–42` — minor LMCS header typo; submitted Nov. 8, 2010, published Nov. 2, 2011; `doi:10.2168/LMCS-7(4:2)2011`; prelim *CCA 2010* / *EPTCS 24.13*, `arXiv:1006.0399`).
- **pp. 1–2, 19–22 read.** `Proposition 3.6` and `Question 2` (p. 21) match `TARGET.md` verbatim:
  > **Question 2.** *"In case we take $\Gamma$ to be the lightface $\Delta^0_n$ class for some small $n \in \omega$, it would be interesting to see whether one can construct a function $f$ which satisfies the first conclusion of the previous proposition and has the additional property that the graph of $f$ belongs to $\Gamma$."*

## Citation & Follow-Up Checks

- **Crossref (`CR`):**
  - `10.2168/lmcs-7(4:2)2011` → `2011-11-02`, `cites=1`.
  - `10.4204/eptcs.24.13` → `2010-06-03`, `cites=0`.
- **OpenCitations (`OCv2`):**
  - `10.2168/lmcs-7(4:2)2011` → `200`, `n=1` (`10.1016/j.apal.2011.12.030`, Ziegler 2012, already ref `[6]` in the paper).
  - `10.4204/eptcs.24.13` → `200`, `n=0`.
- **Semantic Scholar (`S2`):**
  - `10.2168/LMCS-7(4:2)2011` → `HTTP 200`, **`citationCount=6`** (all 6 inspected):
    1. `(2026)` Zhang & Pandey, *The Descriptive Complexity of Continuous Selections with Prescribed Hausdorff dimension of the Graph* (`arXiv:2611.31897`) — abstract read & web-checked: Hausdorff-continuous compact-valued multifunctions admitting continuous selections of graph Hausdorff dimension $\beta \in [1,2]$ are $\Sigma^1_1$-complete; distinct problem.
    2. `(2018)` *On Algebras with Effectful Iteration* (`arXiv:1911.06346`, `10.1007/978-3-030-00389-0_9`) — abstract read: ffg-Elgot algebras; unrelated.
    3. `(2016)` Petrakis, *Limit spaces with approximations* (`10.1016/j.apal.2016.04.013`, *APAL*) — title/metadata checked (`CR`); distinct.
    4. `(2012)` Ziegler, *Real computation with least discrete advice* (`10.1016/j.apal.2011.12.030`, *APAL*) — ref `[6]` in Gregoriades (2011).
    5. `(2011/2013)` Pauly & Ziegler, *Relative computability and uniform continuity of relations* (`arXiv:1105.3050`, `10.4115/JLA.2013.5.7`, *JLA*) — abstract read: Brattka–Hertling weak/uniform continuity for relatively computable relations; distinct.
    6. `(2012/2013)` Cenzer & Weber, *Effective Randomness of Unions and Intersections* (`10.1007/s00224-012-9416-1`, *TOCS*) — title/metadata checked (`CR`); distinct.
  - `10.4204/EPTCS.24.13` → `HTTP 200`, `citationCount=0`.
- **OpenAlex (`OA`):** held off until `~2026-12-24T04:40Z` (`429 Retry-After=76440` at `07:25Z`).

## Mandatory Registries & Exact Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):**
  - `query "Gregoriades"` → `0` hits.
  - `query "points of continuity"` → `open=7`, `outclaim=10`, `report=188` (top entries all unrelated: Chowla, Square Peg, Ivrii, Geneson, Pugh–Shub, Igusa, etc.).
  - `query "continuity"` → `open=45`, `outclaim=96`, `report=286` (top entries unrelated; `IIS-C-6014` is bisimulation distances).
- **`lefttosolve.com`:** `200`, `277,376 B`, hits `[]` (`gregoriades`, `1108.0843`, `points-of-continuity`, `points_of_continuity`).
- **`hexagonmath.org`:** `200`, `359,156 B`, hits `[]`.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,289 B`, hits `[]`.
- **Figshare (`POST /v2/articles/search`):**
  - `"1108.0843"` → `200`, `5` unrelated noise hits.
  - `Gregoriades continuity` → `200`, `0` hits.
- **Zenodo (`GET /api/records`):**
  - `"1108.0843"` → `200`, `total=0`.
  - `"Gregoriades"` (exact phrase) → `200`, `total=4` (`5224863` flatfish, `21212902` entrepreneurship, `14297331` `2010-09-16` weak exhaustiveness / strong uniform continuity, `1084210` requirements management — all unrelated/pre-2011).
  - Unquoted `Gregoriades continuity` → `32,021` (broad OR match; replaced by exact phrase check above).
- **DataCite (`GET /dois`):**
  - `"1108.0843"` → read timeout.
  - `Gregoriades "points of continuity"` → `200`, `total=2` (`10.48550/arxiv.1006.0399`, `10.48550/arxiv.1108.0843` only).
  - `"points of continuity" "multi-valued"` → `200`, `total=2` (same two).
- **HAL (`api.archives-ouvertes.fr`):**
  - `Gregoriades continuity`, `"points of continuity" "multi-valued"` → both `200`, `numFound=0`.
- **GitHub Issues (`api.github.com/search/issues`):**
  - `"1108.0843"`, `"Gregoriades" continuity` → both `200`, `total_count=0`.
- **arXiv API:**
  - `au:Gregoriades AND all:continuity` → `4` (`1108.0843v2`, `1006.0399v1`, `1707.07593v1` [abstract read: Baire property uniformity], `1410.1052v2` [abstract read: Decomposability Conjecture for Borel functions] — neither addresses Question 2).
  - `all:"points of continuity" AND all:"graph" AND all:"lightface"` → `0`.
  - `all:"1108.0843"` → `0`.
- **Web searches (9 targeted queries):**
  - `"Vassilios Gregoriades" "points of continuity" OR "continuity" "Delta" "graph"`
  - `"points of continuity" "Delta^0_n" OR "Delta^0_2" "graph" "lightface" OR "effective"`
  - `"descriptive set-theoretic complexity of the set of points of continuity" "Gregoriades"`
  - `"2611.31897" OR "The Descriptive Complexity of Continuous Selections with Prescribed Hausdorff dimension"`
  - `"Vassilios Gregoriades" "2012" OR ... OR "2020" "continuity"`
  - `"Gregoriades" "effective descriptive set theory" "multi-valued" OR "continuity"`
  - `"Thomae" "points of continuity" "Delta^0_2" OR "effective" "graph" "lightface"`
  - `"Gregoriades" "Question 2" OR "lightface" "graph" "continuity" "Brattka" OR "Pauly" OR "de Brecht"`
  - `"1006.0399" "Gregoriades" "continuity"`
  - Result: no prior answer to Question 2 surfaced.

## Disclosed Residuals for Gate 3

1. **OpenAlex (`OA`):** held off until `~2026-12-24T04:40Z`; re-check citing works for `10.2168/lmcs-7(4:2)2011` and `10.4204/eptcs.24.13` (note `S2` already expanded `6/6` and `0/0`).
2. **Unread full texts (metadata/abstracts only):** `Petrakis 2016` (*APAL*), `Cenzer & Weber 2012/2013` (*TOCS*), `Pauly & Ziegler 2011/2013` (*JLA*), `Zhang & Pandey 2026` (`2611.31897`), `Gregoriades 2014/2017` (`1410.1052`, `1707.07593`), and Gregoriades's PhD thesis / book (*Classes of Computable/Borel...*) — none indicate addressing Question 2 in title/abstract.
3. **Minor scope/citation note for G3:** `LMCS` VoR p. 1 header prints `pp. 1–42` (22 pp. actual); also verify during G1/G3 whether `Question 2`'s remark *"satisfies the first conclusion of the previous proposition"* treats $f : \mathbb{R} \to \{\frac{1}{m+1} \mid m \in \omega\} \cup \{0\}$ cleanly and that the standard lightface $\Delta^0_n(\mathbb{R}^2)$ graph coding matches Moschovakis [5] as cited in Remark 3.5.
