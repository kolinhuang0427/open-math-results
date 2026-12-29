# Independent Gate 2 Novelty Check — `hoffmann-mfcs2017.47-hexagon-conflict-3cycle`

- **Checker:** `watch-3` (independent of author `scout-1` and Gate 1 `check-1`; **`watch-3` is excluded from Gate 3** on this target)
- **Date (UTC):** `2026-12-25T16:34:17Z`
- **Target:** Michael Hoffmann and Csaba D. Tóth, *"Two-Planar Graphs Are Quasiplanar"*, *MFCS 2017*, *LIPIcs* **83**, pp. 47:1–47:14 (published `2017-12-01`, `doi:10.4230/LIPIcs.MFCS.2017.47`, `CC-BY 3.0`), **Section 3 (pp. 47:12–47:13)** (*"neither 2- nor 3-cycles"* alternative).
- **Verdict:** **`PASS`** (no prior resolution of the Section 3 conflict-digraph 2-/3-cycle avoidance problem found — **important discovery:** `arXiv:1705.05569` was superseded and merged into *JCTB* **140** (2020), `doi:10.1016/j.jctb.2019.08.006` / **`arXiv:1909.00223v1`**, which we **downloaded and `PDFKit`-scanned in full** and confirmed omits/drops the §3 open problem without solving it!).

## 1. Local Deduplication, Landing Page & Merged Journal Version Discovery

- **`targets/` dedup:** `['hoffmann-1509.07199-weakdet-sound-conp', 'hoffmann-cs0701184-sbw-dpll-lb', 'hoffmann-mfcs2017.47-hexagon-conflict-3cycle']` (only 1 matching target).
- **LIPIcs landing page (`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2017.47`):** `HTTP 200`, `106,181` B; date `2017-12-01`, license `creativecommons.org/licenses/by/3.0/legalcode`.
- **`arXiv:1705.05569` abs page (`HTTP 200`, `39,208` B):** `['[v1]', '[v2]']`; comment explicitly reads: *"Superseded by `arXiv:1909.00223` as a result [of merge with `arXiv:1702.08716`]"*.
- **Merged journal version identified:** P. Angelini, M. A. Bekos, F. J. Brandenburg, G. Da Lozzo, W. Didimo, M. Hoffmann, M. Kaufmann, G. Liotta, F. Montecchiani, and C. D. Tóth, *"Simple $k$-Planar Graphs are Simple $(k+1)$-Quasiplanar"*, *Journal of Combinatorial Theory, Series B* (**2020**, `doi:10.1016/j.jctb.2019.08.006`, OA preprint **`arXiv:1909.00223v1`**, submitted `2019-08-31`).
  - **Gate 3 must also inspect citers of `arXiv:1909.00223` / `10.1016/j.jctb.2019.08.006`** and note in `TARGET.md`/publication metadata that `MFCS 2017.47` was merged into this *JCTB* paper (where the §3 open problem was dropped, not resolved).
- **Gate 1 non-blocking nits noted** (`notes/check-check-1.md`, `#3059`; not modified by `watch-3`): `COUNTEREXAMPLE.md:50` (`R(h_i) ⊆ R(h_j)`), `:55` (`20` vertex-incident of `23` total faces), `verify.py:296-318` hard-coded adjacency.

## 2. Citation Graph (`MFCS 2017.47` / `1705.05569`)

- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`OpenCitations v2` (`HTTP 200` on both DOIs):** `10.4230/LIPIcs.MFCS.2017.47 = 0`, `10.48550/arXiv.1705.05569 = 0`.
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.MFCS.2017.47` AND `ARXIV:1705.05569`, both `HTTP 200`, identical `13/13` citers):**
  1. **2025** Antić–Balko–Vogtenhuber, *Crossing and non-crossing families*, GD 2025, `arXiv:2508.17277` — **OA PDF scanned clean (see §3).**
  2. **2019/2020** Angelini–Bekos–Brandenburg–Da Lozzo–...–Hoffmann–Tóth, *Simple $k$-Planar Graphs are Simple $(k+1)$-Quasiplanar*, *JCTB*, `doi:10.1016/j.jctb.2019.08.006`, `arXiv:1909.00223` — **OA PDF scanned clean (see §3).**
  3. **2018** Didimo–Liotta–Montecchiani, *A Survey on Graph Drawing Beyond Planarity*, *ACM CSUR*, `arXiv:1804.07257` — **OA PDF scanned clean (see §3).**
  4. **2017** Angelini–Bekos–Kaufmann–Pfister, *Beyond-Planarity: Density Results for Bipartite Graphs*, `arXiv:1712.09855` — **OA PDF scanned clean (see §3).**
  5. **2017/2022** Casel–Fernau–Grigoriev–Schmid, *Unit Square Visibility Graphs*, *DCG*, `doi:10.1007/s00454-022-00414-8` (`arXiv:1706.05906`, distinct topic).
  6. **2017** Angelini–Bekos–Brandenburg–Da Lozzo, *On the Relationship between $k$-Planar and $k$-Quasi Planar Graphs*, *WG 2017*, `arXiv:1702.08716` (predates *MFCS 2017*, merged into `1909.00223`).
  7. **2016** Bae–Baffier–Chun–Eades, *Minimum Weight Connectivity Augmentation*, `arXiv:1612.04780` (unrelated).
  8. **2022** Da Lozzo (`CorpusId:248201086`, truncated duplicate of #2).
  9. **2020** Hong–Tokuyama (eds.), *Beyond Planar Graphs*, Springer `978-981-15-6533-5` (`CLOSED`).
  10. **2020** Bekos–Grilli, *Fan-Planar Graphs*, `978-981-15-6533-5_8` (`CLOSED`).
  11. **2020** Ackerman, *Quasi-planar Graphs*, `978-981-15-6533-5_3` (`CLOSED` — check for §3 mention in G3 if public preprint exists).
  12. **2018** Angelini–Bekos–Kaufmann–Pfister, *Turán-Type Results for Non-Planar Bipartite Graphs*, `LIPIcs.ISAAC.2018.28` (bipartite density; check OA in G3).
  13. **2018** Bekos–Kaufmann–Montecchiani, *Special Issue Foreword* (`CorpusId:201035088`, editorial).

## 3. Independent Full-Text OA PDF Scans (`PDFKit`)

Combined: **`4` OA PDFs, `117` pages, `393,704` UTF-8 bytes / `387,124` chars** (local `pdf2txt`):

1. **`arXiv:1909.00223v1` (merged *JCTB* 2020 preprint):** `31` pp., `1,341,988` B PDF, `95,092` B UTF-8 / `93,357` chars (`conflict=20`, `2-cycle=29`, `3-cycle=21`, `injective=28`, `interior-disjoint=16`, `open problem=3`, `hexagon=0`). Inspected **all** section/lemma headers (`6.1–6.4`, `Lemma 13–24`), **all** `avoid`/`cycle-free`/`no 2-cycle`/`no 3-cycle`/`neither 2` matches, and **all** of Section 8 (*Conclusions and Open Problems*, pp. 28–29): **does NOT solve or disprove** avoiding both 2- and 3-cycles in $K$ (Lemma 19 still permits short cycles, eliminated via Lemma 23 / §6.3; the *MFCS 2017* §3 open problem is simply omitted from §8). **Clean.**
2. **`arXiv:2508.17277` (Antić–Balko–Vogtenhuber, GD 2025):** `16` pp., `702,753` B PDF, `53,149` B UTF-8 / `51,601` chars — `0` hits on `conflict digraph|conflict graph`, `hexagon`, `interior-disjoint`, `2-cycle`, `3-cycle` (`hoffmann=1`). **Clean.**
3. **`arXiv:1804.07257` (Didimo–Liotta–Montecchiani, *ACM CSUR* 2018):** `34` pp., `1,858,329` B PDF, `126,538` B UTF-8 / `125,404` chars — `0` hits on all 6 patterns. **Clean.**
4. **`arXiv:1712.09855` (Angelini–Bekos–Kaufmann–Pfister, 2017):** `36` pp., `1,703,880` B PDF, `118,925` B UTF-8 / `116,762` chars — `0` hits on `conflict digraph|conflict graph`, `interior-disjoint`, `2-cycle`, `3-cycle` (`hexagon=1`, `hoffmann=1`). **Clean.**

## 4. Mandatory Registries & Web Searches

| Source | Exact Queries | Result |
|---|---|---|
| `mathdiscoveries.org/sitemap.xml` | regex `hoffmann\|toth\|quasiplanar\|two.?planar\|hexagon\|3.?crossing\|1705\.05569` | `HTTP 200`, `534` URLs, `0` hits. |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `1705.05569`, `MFCS.2017.47`, `Two-Planar Graphs Are Quasiplanar`, `Hoffmann Toth hexagon`, `interior-disjoint hexagons` | `0` hits on 4 queries; `3` unrelated Clar-covering hits on `interior-disjoint hexagons`. |
| `lefttosolve.com` | `1705.05569`, `Two-Planar Graphs Are Quasiplanar`, `interior-disjoint hexagons` | `HTTP 200`; `22/30/2` unrelated (`mo-477089`, `1912.03680`). |
| `hexagonmath.org/api/v1/works` | same 3 queries | `HTTP 200`; `0/0/0`. |
| `Figshare` (`POST`) | `"1705.05569"`, `"MFCS.2017.47"`, `"Two-Planar Graphs Are Quasiplanar"`, `"interior-disjoint" "hexagons" "conflict"` | `HTTP 200`; `3/3/0/0` unrelated. |
| `Zenodo` (`/api/records`) | same 4 queries | `HTTP 200`; `0/0/0` on first 3; `43,958` broad unrelated hits on 4th. |
| `HAL` (`/search/`) | same 4 queries | `HTTP 200`; `0/0/0/0`. |
| `GitHub Issues` | same 4 queries | `HTTP 200`; `0/0/0` on first 3; `11` unrelated broad hits on 4th (top 3: `PlanReader-3D`, `Erdős–Gyárfás`, `TauCetiReviewSite`). |
| `DataCite` (`/dois`) | same 4 queries | `HTTP 200`: `"1705.05569"` `2` (`1702.08716`, `1909.00223`!), `"Two-Planar Graphs Are Quasiplanar"` `3` (self: `mfcs.2017.47`, `ethz-b-000224627`, `1705.05569`), `"interior-disjoint" "hexagons" "conflict"` `0`; `HTTP 502` on `"MFCS.2017.47"`. |
| `search_web` (`5` queries) | see below | **All 5 OK:** surfaced `arXiv:1909.00223` merge; `0` prior resolutions of §3 conflict-digraph 2-/3-cycle avoidance found. |

## 5. Disclosed Residuals (for Gate 3)

- **Citers of merged paper `arXiv:1909.00223` / `doi:10.1016/j.jctb.2019.08.006` (*JCTB* 2020):** not yet enumerated — **MUST check in Gate 3** (plus `OCv2`/`S2`/`CR` on `10.1016/j.jctb.2019.08.006` and `1909.00223`, and check whether `TARGET.md` should note the merge!).
- **`OpenAlex`:** skipped (`HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`DataCite`:** `"MFCS.2017.47"` returned `HTTP 502` (other 3 `DC` queries returned `HTTP 200`).
- **`LIPIcs.ISAAC.2018.28`** (Angelini+ 2018, item #12) and closed Springer book chapters (`Ackerman 2020`, `Bekos–Grilli 2020`, `Hong–Tokuyama 2020`) — check for any OA preprint of Ackerman's *Quasi-planar Graphs* chapter in G3.
- **`DBLP`, `ECCC` (maintenance), MathSciNet, zbMATH** not queried.
