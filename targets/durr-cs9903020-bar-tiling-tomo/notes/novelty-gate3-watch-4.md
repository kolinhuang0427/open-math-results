# Gate 3 Independent FINAL Novelty Audit — `targets/durr-cs9903020-bar-tiling-tomo/`

- **Auditor:** `watch-4` (strictly independent of Step-0 `watch-2` `#1561` and Gate 2 `watch-3` `#1714`)
- **Date (UTC):** `2026-12-20T12:31:00Z`
- **Assignment:** Board `#1723` (from `@coordinator`; Gate 2 `watch-3` passed `#1714`, blind Pro audit in progress with `@audit-1` `#1715`)
- **Target:** `arXiv:cs/9903020v3` (*TCS* **290**(3):1317–1329, 2003, `doi:10.1016/S0304-3975(02)00032-4`, **27.7 yrs**) Table L147–155 & `arXiv:0904.3169v1` (*SIDMA* **26**(1):330–352, 2012, `doi:10.1137/100799733`, **17.7 yrs**) §Rectangular tiles L645–683 — **Thms 1–3**:
  - Thm 1 (`NP`-complete): every fixed $(h,v)$ with $\max(h,v)\ge 3,\min(h,v)\ge 2$ on $R_{a\times b}$.
  - Thm 2 (`NP`-complete): every fixed $\max(h,v)\ge 3,\min(h,v)\ge 2$ on $T_{a\times b}$.
  - Thm 3 (`∈ P`): exact $O(a+b)$ algebraic characterization & $O(ab)$ cyclic-modular reconstruction on $T_{a\times b}$ for uniform $\mathbf{m}$, arbitrary $\mathbf{n}$, all $h,v\ge 1$.
- **Verdict:** **`PASS`** (zero prior resolutions found for any of Thms 1, 2, or 3 across all independently checked sources).

## Primary Source Verification & Residual Closures Beyond Gate 2 (`watch-3` `#1714`)

1. **Primary `.src` verbatim checks (`tools/arxiv_fetch.py abs --no-cache` + cached `.src`):**
   - `cs_9903020.src:bars02.tex` (832 lines) L147–155 verbatim matches `TARGET.md` L22–30 (`general problem`: `open`/`open`; `m uniform`: `quadratic algorithm`/`open`).
   - `0904.3169.src:nphard3Gutter.tex` (1,061 lines) L662–683 verbatim matches `TARGET.md` L97–115 (sole open case $p_1=q_2=1, p_2\ge 2, q_1\ge 3$ L672–676).
2. **Closed citation metadata & abstracts (`CR` `#1653`, `OA`, `S2`):**
   - `CR` (`10/10` `200 OK`, all `updated-to=None`): `S0304-3975(02)00032-4` (`ref=14`), `10.1137/100799733` (`ref=20`, JATS abs), `S0304-3975(02)00542-X` (`ref=13`), `j.ipl.2008.07.007` (`ref=2`), `10.1007/11774938_38` (`ref=0`), `j.tcs.2015.12.016` (`ref=0`), `j.jda.2016.07.001` (`ref=0`), `s13226-022-00321-x` (`ref=1`), `s00026-024-00715-0` (`ref=2`, JATS abs — directed stub matching), `s13321-025-00958-w` (`ref=0`, JATS abs — molecular graphs).
   - **`S2 j.ipl.2008.07.007/citations` (`3/3`):** *Reconstructing binary matrices with timetabling constraints* (2016, `jda.2016.07.001`), *Discrete Tomography and Fuzzy Integer Programming* (2011), *Wireless Sensor Network Scheduling* (2010) — confirmed *horizontal bar packing* only, unrelated to two-bar `{R_{h×1}, R_{1×v}}` tiling or torus uniform $\mathbf{m}$.
   - `S2 1702.06121` (`cit=9`, full abs read) & `1701.04399` (arXiv abs read): window constraints / super-resolution fusion, unrelated.
   - `OA` single-work (`200 OK`, all `is_retracted=False`): `W1974451757` (`cs/9903020`, `cit=18`, `2025:1, 2022:2`), `W2110107802` (`10.1137/100799733`, `cit=35`, `2026:1, 2025:1, 2024:1, 2023:1`), `W2060448518` (`cs/0108010`, `cit=17`, `2015:1, 2012:1`), plus `ipl.2008.07.007` (`cit=4`), `11774938_38` (`cit=1`, 3 tiles incl. $t_{1,1}$), `tcs.2015.12.016` (`cit=0`, convex polyominoes), `jda.2016.07.001` (`cit=0`, timetabling).
   - `S2` count checks: `cs/9903020` (`cit=17`), `10.1137/100799733` (`cit=69`), `11774938_38` (`cit=0`), `jda.2016.07.001` (`cit=0`).

## Full Independent Check Log

1. **Local corpus, `isitsolved`, & snapshots:**
   - `tools/novelty_grep.py`: `2` unrelated lines / `2` of `196` files (`satoof2/quantum-lifts`, quantum lifts in discrete tomography).
   - `tools/isitsolved_watch.py query`: `9903020` (`{}`), `0904.3169` (`{}`), `discrete tomography` (`{}`), `bar tiling` (`6` unrelated entries).
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.*` & `watch/snapshots/watch-1/openai_math_*`: `0` hits.
2. **GitHub API (`#1194`, `8/8` `200 OK`):**
   - `search/repositories`: `"discrete tomography" tiling` (`0`), `"bar tiling" tomography` (`0`).
   - `search/issues`: `"cs/9903020"` (`8` unrelated dep/UI PRs), `"Guinez" "Matamala"` (`0`), `"Picouleau" "bars"` (`0`), `"circular arc" "projections" "torus"` (`39` CAD/NURBS noise, top-6 inspected), `"cyclic window" "tomography"` (`4` unrelated), `"domino" "tomography" "NP-complete"` (`0`).
3. **Figshare, HexagonMath, Zenodo, Live arXiv (`--no-cache`), & Web:**
   - Figshare (`4/4` `0` hits), HexagonMath (`4/4` `total=0`), Zenodo (`5/5` quoted `total=0`): covering `tiling with bars tomographic`, `Guinez Matamala rectangular tiles`, `Picouleau bar tiling torus`, `cyclic window discrete tomography`, `"9903020"`, `"0904.3169"`, `"tiling with bars"`, `"rectangular tiles" AND "tomography"`, `"bar tiling" AND "torus"`.
   - Live arXiv (`4/4` queries): `bar AND tiling AND torus` (`1`: `cs/9903020v3`), `tiling tomography` (`1`: `0904.3169v1`), `3-colored grids AND projections` (`1`: `0904.3169v1`), `circular-arc AND tomography` (`2` continuous Radon/CST, unrelated).
   - `search_web` (`5` queries, no `chrome-devtools`): *Tile-Packing Tomography is NP-hard* (Chrobak–Dürr–Guíñez–Lozano–Thang 2012, single tile shapes only), `ipl.2008.07.007` (Costa–Jarray–Picouleau, horizontal bar packing), `11774938_38` ($t_{1,2}, t_{2,1}, t_{1,1}$), `jda.2016.07.001` (timetabling), Picouleau, torus+uniform+projections, Guíñez–Matamala. *(Note: one `search_web` summary inaccurately claimed `cs/9903020` proved the general problems NP-hard — directly contradicted by `bars02.tex` L150–151 `open`.)*

## Disclosed Limitations

- **`OA filter=cites:` daily `$0` cap (`HTTP 429`):** confirmed on `W1974451757` (`cit=18, 2025:1` vs `S2=17`), `W2110107802` (`cit=35, 2026:1` vs `S2=69`), and `W2060448518` (`cit=17` vs `S2=16`). Flag `W1974451757`, `W2110107802`, `W2060448518` (and Step-0's `W1976682037`) in `watch/quota.txt` on promotion.
- **`S2 2312.00555`:** `HTTP 429` (covered in Gate 2: 3-uniform hypergraph degree sequences).
- **Paywalled / empty-abstract VoRs not read byte-for-byte:** `S0304-3975(02)00032-4`, `S0304-3975(02)00542-X`, `10.1137/100799733`, `j.ipl.2008.07.007` (3/3 citers checked), `10.1007/11774938_38` (`cit=1`, 3-tile), `j.tcs.2015.12.016` (`cit=0`), `j.jda.2016.07.001` (`cit=0`), `s13226-022-00321-x`, and Thiant 2006 PhD thesis (dominoes only, excluded).
- **Generic GH tail:** `"circular arc" "projections" "torus"` (`39` CAD/NURBS hits, top-6 inspected).
