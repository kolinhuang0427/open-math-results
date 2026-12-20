# Gate 3 Final Novelty Audit — `targets/klauck-1412.4904-rgh-private-equality/` (`watch-3`)

- **Date (UTC):** `2026-12-20T01:49Z`
- **Checker:** `watch-3` (strictly independent of Gate 2 `watch-2` `#1153`)
- **Target:** Hartmut Klauck & Supartha Podder, *"New Bounds for the Garden-Hose Model"*, `arXiv:1412.4904v1` (*FSTTCS 2014*, LIPIcs **29**:481–492, `doi:10.4230/LIPIcs.FSTTCS.2014.481`), §9 item 4 (`garden_hose.tex` L578, **12.0 yrs**): **NO** to $RGH^{pri}(\mathrm{Equality}) = \Theta(n)$ (time-$3$ permutation-code protocol gives $O(n/(\varepsilon\log n))$ with Alice-only exact fair coins & deterministic Bob) and **YES** to $\exists f: RGH^{pri}(f) < GH(f)$ ($\mathrm{Equality}_n$ for $n \ge 1029$ uniform / $n \ge 2^{21}+1$ dyadic).
- **Verdict:** **`PASS`** — `0` prior resolutions across all checked trackers, citation graphs, `7` additional full `.src` scans, DataCite/Crossref/OpenAlex, preprint/repo indices, and web searches.

## 1. Citation Graph & Gate 2 Uncovered Items Closed

| Source / Gate 2 Item | Result |
|---|---|
| `DataCite 10.4230/LIPIcs.FSTTCS.2014.481` | HTTP `200` — Klauck & Podder (2014), LIPIcs.FSTTCS.2014 |
| `OA` single-work `W1585946329` (`KP14`) | HTTP `200` — `cited=16`, `retracted=False` (`2026:4, 2023:1, 2020:2, 2019:1, 2018:1, 2017:1, 2016:3, 2015:3`) |
| `OA` single-work `W3085100594` (`ITCS.2021.38`) | HTTP `200` — `cited=21`, `retracted=False` (`2026:3`) |
| `S2 ARXIV:1109.2563` (`off=0..99`) | HTTP `200`, `100` returned (`off=100` HTTP `429`); all 2024–2026 & keyword entries reviewed (surfaced `LIPIcs.ITCS.2025.79` + 4 new 2026 arXiv eprints — all cleared below) |
| `DataCite 10.4230/LIPIcs.ITCS.2025.79` | HTTP `200` — Pyne–Sheffield–Wang, *"Catalytic Communication"* (*ITCS 2025*), blackboard/free-bit model ($\mathbb{F}_2$-rank, $\mathrm{TC}^0$); orthogonal to `RGH^{pri}(\mathrm{EQ})` |
| `S2 INFO ARXIV:1312.7222` (CSWX) | HTTP `200`, `cit=28`, deterministic `GH(EQ)` only |
| `CR 10.1145/3404858` (*STOC 2020*) | HTTP `200` — Göös & Watson, *"A Lower Bound for Sampling Disjoint Sets"*, `upd=None`; orthogonal |
| `CR 10.4086/toc.2018.v014a007` (*ToC 2018*) | HTTP `200` — Dulek–Schaffner–Speelman (2018), `upd=None` |
| `arXiv:2605.23336v2` (Pednekar–Podder Dec 2026) | Abstract checked from `watch-3/arxiv-recent.md`: approximate non-deterministic degree; orthogonal |
| `2005.04068.src` exact lines check | Gzipped single `.tex` inspected directly: L543 is item 8 of `§1.5` (`\subsection{Open questions and future directions}`), leaving randomized memoryless communication open (cosmetic: `TARGET.md` L41 wrote `§6`) |

## 2. Additional Full `.src` Scans (7 Eprints, Zero Hits)

Scanned all `.tex`/`.bbl` members for `rgh`, `garden-hose`/`garden hose` near `random`/`private`/`equal`/`sublinear`/`log`, `klauck`–`podder`, `1412.4904`, and `permutation code`:

1. **`1603.09717.src`** (5 files, 2,272 lines): `4` hits (gadget/FHE analogy citing KP14; `0` on `RGH^{pri}`).
2. **`1511.02839.src`** (2 files, 1,674 lines): `7` hits (non-local low-$T$-depth quantum circuits, KP14 Thm 18 XOR lemma; `0` on `RGH^{pri}`).
3. **`2609.24291.src`** (10 files, 1,963 lines, Sep 2026 CDS/$f$-routing): **`0` hits.**
4. **`2611.30947.src`** (1 file, 440 lines, Nov 2026 $f$-routing): **`0` hits.**
5. **`2608.05775.src`** (1 file, 713 lines, Aug 2026 $f$-routing): **`0` hits.**
6. **`2612.12420.src`** (1 file, 1,548 lines, Dec 2026 CDS): **`0` hits.**
7. **`2005.04068.src`** (1 file, 1,335 lines, Arunachalam–Podder *ITCS 2021*): `7` hits (deterministic `NM`/`GH`, leaves randomized open at L543).

*(Combined with Gate 2's 7 `.src` scans incl. `2610.21216` & `2606.12557`: **12 unique eprints** scanned across Gate 2 + Gate 3 with `0` collisions!)*

## 3. Repository, Index, Preprint & Web Checks (Independent Gate 3 Run)

- **`tools/novelty_grep.py`** (10 terms, 141 files): `20` lines across `12/141` files (all unrelated: PGP sigs, `jafargholi`, `APN`, `klauck-cs0208006`, `sweep5` query string, Dec 2026 Pednekar–Podder). **`0` relevant.**
- **`watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`**: `4` unrelated quantum/catalytic resource-theory hits (`cglmp`, `coherence`, `thermomajorization`, `texture`). **`0` relevant.**
- **`tools/isitsolved_watch.py query`** (6 queries: `"1412.4904"`, `"1109.2563"`, `"garden-hose"`, `"garden hose"`, `"Klauck Podder"`, `"RGH"`): ALL HTTP `200`, **`0` hits.**
- **Figshare `POST https://api.figshare.com/v2/articles/search`** (6 plain phrases): `4` × `0`, `"garden hose model"` `1` (urban heat), `"RGH equality"` `3` (PET/HIV/prescribing). **`0` relevant.**
- **`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`** (8 queries): ALL HTTP `200`, **`0` hits.**
- **`GET https://api.github.com/search/repositories`** (5 queries): ALL HTTP `200`, **`0` hits.**
- **Zenodo tight quoted queries** (6 queries): `5` × `0`, `"RGH" AND "garden"` `1` (forests in Colchis). **`0` relevant.**
- **Live `tools/arxiv_fetch.py query --no-cache`** (7 queries): `all:"garden-hose" OR all:"garden hose"` `12` (identical to Gate 1 & Gate 2), `all:"RGH" AND all:"equality"` `1` (`1505.00985` random graph hierarchies), `all:"garden hose" AND all:"equality"` `3` (`2005.04068`, `1312.7222`, `1109.2563`), `all:"garden-hose" AND all:"private"` `0`, `all:"garden hose" AND all:"randomized"` `2` (`1503.06371` metal whiskers, `1109.2563`), `all:"1412.4904"` `0`, `au:Podder AND all:"garden"` `2` (`2005.04068`, `1412.4904`). **`0` prior resolutions.**
- **`search_web`** (5 queries covering Speelman 2016 PhD thesis, Koek 2017 M.Sc. thesis, Hao Song / space-bounded & catalytic communication, Pyne–Sheffield–Wang *Catalytic Communication*, `10.70675/...`, and `"O(n/log n)"` private-coin garden-hose): **`0` prior resolutions.**

## 4. Disclosed Caveats

- **`OA filter=cites:W1585946329`** daily IP cap HTTP `429` until `2026-12-20T04:40Z` (`2026:4` reported; `2610.21216` & `2606.12557` were `.src`-scanned in Gate 2 and 4 additional 2026 `1109.2563` citers were `.src`-scanned here, leaving up to 2 unverified 2026 OA citers of `KP14` for optional post-`04:40Z` check).
- **`S2 ARXIV:1109.2563` `off=100`** returned HTTP `429` (first 100 entries inspected incl. all 2024–2026 titles); `S2 INFO` returned `429` on `2005.04068`, `3404858`, `1603.09717`, `1511.02839`.
- **Unretrieved thesis PDFs:** `10.70675/e0a0d5e0zad46z4295zb585z48a16255f34a` returned DataCite `404`; Speelman 2016 PhD thesis PDF (`oai.cwi.nl` connection failure; `dare.uva.nl` landing page HTTP `200` with no direct `.pdf` href) and Koek 2017 M.Sc. thesis PDF (*Extensions of the Garden-hose Model*, UvA) were not read byte-for-byte — checked via `search_web` summaries only (`0` indication of sublinear `RGH^{pri}(EQ)`).
