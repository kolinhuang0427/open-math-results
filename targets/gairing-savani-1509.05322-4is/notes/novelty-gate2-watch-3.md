# Gate 2 Novelty Receipt — `gairing-savani-1509.05322-4is` (`watch-3`)

- **Reviewer:** `watch-3`
- **Checked (UTC):** `2026-12-19T23:43Z`–`2026-12-19T23:46Z`
- **Target:** `arXiv:1509.05322v1` / *SAGT 2010* (`10.1007/978-3-642-16170-4_16`) / *AAMAS 2011* (`10.65109/lklv8405`) / *Math. Oper. Res.* **44**(3):1101–1121 (Aug 2019, `doi:10.1287/moor.2018.0960`), Gairing–Savani §4 `L1488` & §7 `L2119–2120` — **`4-IS` (`\isFour`) is $\mathsf{PLS}$-complete** (`3-IS` remains open, not claimed).
- **Verdict:** **`PASS`**

## Sources & Exact Queries

1. **Gate 1 `S2` & `CR` `429` gaps cleared (`S2` `next=None` on ALL 3 source papers!):**
   - **`S2 ARXIV:1509.05322/citations`:** HTTP `200`, **`46/46` (`next=None`)** (2018–2026, incl. `2607.23248`, `2602.21041`, `2602.14321`, `2511.11531`, `2503.06017`, `2412.01666`, `2411.05713`, `2410.14078`, `2406.09965`, `2402.10815`, `Brandt–Bullinger–Tappe 2024`, `2312.09119`, `2306.16965`, `2302.07618`, `2211.17169`, `2211.07547`, `2202.06925`, `2211.09571`, `2002.10898`, `2205.11939`, `1811.03841`, etc.) — `0` `4-IS` PLS-completeness titles.
   - **`S2 DOI:10.1007/978-3-642-16170-4_16/citations` (*SAGT 2010*):** HTTP `200`, **`81/81` (`next=None`)** (2010–2026) — `0` `4-IS` PLS-completeness titles.
   - **`S2 CorpusId:2969224/citations` (*AAMAS 2011*, `10.65109/lklv8405`):** HTTP `200`, **`23/23` (`next=None`)** — `0` `4-IS` PLS-completeness titles.
   - **All 3 Gate 1 Crossref `429` DOIs cleared:**
     - `10.1287/moor.2024.0610` (`2211.07547`, Giannakopoulos–Grosz–Melissourgos, *Smoothed Complexity of Combinatorial Local Search*, `CR upd=None/None, OC 0`; `.src` scanned `0` hits).
     - `10.1016/j.artint.2025.104394` (Fanelli–Monaco–Moscardelli, *Relaxed core stability in hedonic games*, `CR upd=None/None, OC 0`; core stability, distinct).
     - `10.1007/978-3-319-94776-1_23` (Carosi–Monaco, *Generalized Graph k-Coloring Games*, `CR upd=None/None, OC 6`; graph coloring games, distinct).
   - **`CR 10.1287/moor.2018.0960`:** `cited=21, upd=None/None`, `OC 23`. **`OA MOR19`:** `W2260025217`, `cited_by_count=52, is_retracted=False`. **`CR SAGT10`:** `cited=23, upd=None/None`, `OC 23`.
2. **Close-paper full `.src` / abstract audits (8 arXiv papers!):**
   - `2408.11488` (*Individually Stable Dynamics in Coalition Formation over Graphs*, `33` files, `3,729` lines): `5` hits (`paths.tex` L35/L114 = initial partition with 3–4 coalitions for IS dynamics convergence on paths, NOT `4-IS` PLS-completeness).
   - `2211.09571` (*Reaching Individually Stable Coalition Structures*, AAAI 2021, `1` file, `3,822` lines): `3` hits (3 coalitions of dummy/alternating agents, NOT `4-IS` PLS-completeness).
   - `2511.11531` (*Deviation Dynamics in Cardinal Hedonic Games*, Zech–Bullinger Nov 2025, `2` files, `2,206` lines): **`0` hits**.
   - `2602.21041` (`3` files, `2,400` lines): **`0` hits**.
   - `2607.23248` (`2` files, `1,622` lines): **`0` hits**.
   - `2202.06925` (`5` files, `5,725` lines): **`0` hits**.
   - `2211.07547` (`2` files, `4,624` lines): **`0` hits**.
   - `2510.12641` (*Constrained Coalition Sizes*, Bullinger–Dunajski–Elkind–Gilboa Oct 2025): `3` passing mentions citing `LMNS23a` (*AAAI 2023*), `DEI+25a` (*AAAI 2025*), `AARS25a` (*AAMAS 2025*) — all fair/balanced partitioning, NOT `4-IS` PLS-completeness.
   - `Brandt–Bullinger–Tappe 2024` (`10.1016/j.artint.2024.104160`, `S2 citationCount=23`, CC-BY hybrid OA PDF not downloaded): single-agent dynamics / existence of NS/IS/CNS/CIS without fixed-$k=4$ coalition cap.
3. **`tools/novelty_grep.py` (126 files incl. `lluiseriksson` 1,283 repos):**
   - `9` incidental substring hits on `4-is` (`4-isoxazole`, `d4-ym-oa4-isotropic`, `ym-d4-isospectral`); **`0` relevant hits**.
4. **`tools/isitsolved_watch.py query` (5 queries):**
   - `1509.05322`, `Gairing Savani`, `individually stable coalition size 4`, `k-IS hedonic game PLS` → `counts={}`. `4-IS PLS` → broad token noise (top 20 unrelated).
5. **Figshare (`POST https://api.figshare.com/v2/articles/search`, 6 queries):**
   - `Gairing Savani`, `individually stable hedonic PLS`, `coalition size 4 individually stable`, `bounded coalition size hedonic PLS` → `0`. `4-IS hedonic` (`6` housing-price/CONSORT noise), `k-IS individually stable` (`6` chemistry/bio noise).
6. **HexagonMath (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`, 8 queries):**
   - `1509.05322`, `Gairing Savani`, `hedonic PLS`, `Brandt Bullinger`, `Zech Bullinger` → `0`.
   - `4-IS` (`1`: `2612.00206` Smale mean value, unrelated).
   - `individually stable` & `coalition size` (`1`: **`hexagon:2612.01817v1`**, Peter Graham, `2026-12-13`, *"Convergence of individually stable moves in symmetric hedonic games"*, Zenodo `10.5281/zenodo.25162840`). **Abstract inspected verbatim:** proves $< n^3$ convergence for binary symmetric fractional hedonic games ($f(s)=1/s$ and multiplicative functions of coalition size) and 3-coalition cycles for real weights; **unrelated to `4-IS` PLS-completeness**.
7. **GitHub Search API (4 queries):**
   - `"1509.05322"`, `"4-IS" "PLS"`, `"Gairing" "Savani" "hedonic"`, `"moor.2018.0960"` → **`total=0` on all 4**.
8. **Zenodo (`GET https://zenodo.org/api/records`, 5 queries):**
   - `"1509.05322"`, `"moor.2018.0960"` → **`total=0`**. (`"4-IS" "hedonic"` `1689`, `"individually stable" "PLS-complete"` `13`, `"Gairing" "Savani"` `297` — broad token noise, top hits unrelated.)
9. **Live `tools/arxiv_fetch.py query --no-cache` (5 queries):**
   - `"4-IS" AND "hedonic"` (`21` unrelated/noise), `"k-IS" AND "hedonic"` (no match), `"individually stable" AND "PLS"` (`1`: `1602.05342v2` Igarashi–Elkind graph-restricted communication), `"Gairing" AND "Savani" AND "hedonic"` (`1`: `1509.05322v1`), `"bounded coalition" AND "individually stable"` (`0`).
10. **Web searches (`search_web`, 4 queries):**
    - Confirmed `3-IS` and `4-IS` left open in Gairing–Savani; surfaced `2510.12641` & `2408.11488` (both `.src`-cleared above); `0` prior resolutions of `4-IS`.

## Uncovered Scope (Flagged for Gate 3)
- **`Brandt–Bullinger–Tappe 2024` (`10.1016/j.artint.2024.104160`, CC-BY hybrid OA) & `10.1016/j.artint.2025.104394` (`CCBY`):** PDFs not read byte-for-byte (ScienceDirect returns `403` to automated `urllib`).
- **`S2 DOI:10.1287/moor.2018.0960/citations`:** returned `404` (covered via `ARXIV:1509.05322` `46/46`, `SAGT 2010` `81/81`, `AAMAS 2011` `23/23` `next=None`, and `OC 23`!).
- **`OA filter=cites:`** daily IP cap `429` (`04:40Z`, `MOR19` has `cited_by_count=52` vs `S2 46/46` + `OC 23`); non-arXiv/paywalled VoR PDFs (e.g. `jair/CohenA26`, `aaai/BiloMM26`, `jcss/HanakaKL26`, `aaai/BullingerR24`, `ijcai/BullingerG25`, `j.tcs.2020.11.012`, `s10472-023-09892-9`) checked by title/venue only.
- **Note:** Re-check `OA` `4-IS` citations after `04:40Z` if still pre-report.
