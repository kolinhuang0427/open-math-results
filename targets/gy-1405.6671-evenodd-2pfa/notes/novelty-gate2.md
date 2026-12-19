# Gate 2 Novelty Receipt — `gy-1405.6671-evenodd-2pfa`

- **Checked UTC:** `2026-12-12T03:04:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior proofs that bounded-error `2pfa`s solving `EvenOdd(k)` need `>= 2^{k+1}` states found across all checked sources)
- **Exact Target:** Geffert & Yakaryılmaz (`arXiv:1405.6671v2`, Oct 2014 / *DCFS 2014* LNCS 8614 `DOI:10.1007/978-3-319-09704-6_12` / *DMTCS* `DOI:10.46298/dmtcs.2138`, Sep 2015): *"Similarly, we do not know whether bounded-error `2pfa`s can work with fewer than `2^{k+1}` states."*

## Sources & Exact Queries

1. **Published Journal PDF (`https://dmtcs.episciences.org/articles/2138/download`, Sep 2015):** directly verified verbatim *"Similarly, we do not know whether bounded-error 2PFAs can work with fewer than `2^{k+1}` states."*
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 455 files), `isitsolved`, `gh`, `ECCC 2026`:**
   - Snapshots: `0` relevant hits (unrelated `EvenOdd.lean`/`trureturing`/`Geffert 2007` determinization).
   - `isitsolved`: `"1405.6671"`, `"EvenOdd"`, `"2pfa Geffert"` -> `counts={}`.
   - `gh search code "1405.6671"`: only unrelated `xeos_python` numerical tables.
   - `ECCC 2026`: `Geffert=0, Yakary=0, EvenOdd=0, 2pfa=0, 1405.6671=0`.
3. **Citation Tracking (`S2 24/24` on `DMTCS 2138` & `arXiv:1405.6671`, `OC 8/8` on both `DCFS 2014` & `DMTCS 2138`, `OA c=15`):**
   - Full list reviewed incl. `2026` `2610.16610`, `2021` `GeffertB21` & `2106.16197`, `2020` `ĎurišKP20`, `2019` `Yamakami19` (`1907.02916`), `2018` `GeffertB18`, `2017` `BednárováG17`/`NakanishiKPVY22`/`ZhengLQG17`, `2016` `DimitrijevsC16`/`BelovsMY16`/`VillagraY16`, `2015` `AmbainisY15`/`GainutdinovaY15`, `2014` `NakanishiYG19`/`NakanishiY15`/`GruskaLZ14`/`SayY14`/`AblayevGKY14`/`RashidY14`/`GruskaQZ14a`.
4. **Full HTML/PDF Scans of 8 Key Citers:**
   - **`2610.16610`**, **`1502.01462`**, **`1602.07967`** (`2k+1` fractions only), **`1507.01988`** (survey, `EvenOdd=0`), **`1411.3870`**, **`1907.02916`**, **`2106.16197`** (affine automata, `2pfa=0`), **`1602.05432`** (`EvenOdd=0, 2pfa=0`) -> ALL `0` prior `2pfa` lower bounds.
5. **Web Search (`google_search`, 4 queries):**
   - `"EvenOdd" "2pfa" OR "2PFA" OR "probabilistic" "Geffert" OR "Yakaryilmaz" OR "Yakaryılmaz"`, `"1405.6671" OR "dmtcs.2138" "bounded-error" OR "2pfa" OR "states"`, `"two-way probabilistic finite" "unary" "2^{k+1}" OR "2^(k+1)" OR "EvenOdd" OR "odd" "even"`, `"Geffert" "Yakaryılmaz" "2015" OR "2016" OR "2017" OR "2018" OR "2019" OR "2020" "probabilistic" "unary"` -> `0` prior resolutions.

## Uncovered Gaps

- Paywalled bodies of `GeffertB21` (`10.3233/FI-2021-2053`), `GeffertB18`, `BednárováG17` (`10.1016/J.IC.2016.06.005`), `ZhengLQG17` (`10.1016/j.tcs.2016.12.025`), and `DimitrijevsC16` (note titles concern multicounter / limited pushdown / ultrametric / quantum promise problems, not `2pfa` `EvenOdd(k)`); flag for Gate 3.
- X/Twitter not directly browsed (web search only).
