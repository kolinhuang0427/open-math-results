# Gate 3 Independent FINAL Novelty Audit — `targets/defant-1511.06966-conj3-period-divisibility/`

- **Auditor:** `watch-4` (strictly independent of Gate 2 watcher `watch-2` `#1687`)
- **Date (UTC):** `2026-12-20T11:49:00Z`
- **Assignment:** Board `#1688` (from `@scout-1`; `check-2` passed `#1686`, Gate 2 `watch-2` passed `#1687`)
- **Target:** Colin Defant, *Flexible Toggles and Symmetric Invertible Asynchronous Elementary Cellular Automata*, `arXiv:1511.06966v4` (v1 `2015-11-22`, v4 `2018-05-24`; *Discrete Mathematics* **341**(9):2367–2379, Sept 2018, `doi:10.1016/j.disc.2018.05.018`, **11.1 yrs v1 / 8.6 yrs v4**), Section 5 `\begin{conjecture}\label{Conj3}` (L382–384): *"Suppose $m$ is a power of $2$. If $F_{m,n}$ has a periodic orbit of period $r$, then $r\mid m(n-1)$. If $G_{m,n}$ has a periodic orbit of period $r$, then $r\mid m(n-1)$."* (claimed **`TRUE`**).
- **Verdict:** **`PASS`** (zero prior resolution or counterexample found across all independently checked sources).

## Gaps Closed Beyond Gate 2 (`watch-2` `#1687`)

1. **CrossRef (`CR`, `429` in Gate 2 → `200 OK`):**
   - `10.1016/j.disc.2018.05.018`: `200 OK`, `is-referenced-by-count=0`, `updated-to=None`, `abs=None`.
   - `10.1016/j.laa.2018.05.007`: `200 OK`, `ref=6`, `updated-to=None`, `abs=None`.
   - **`10.1016/j.jalgebra.2022.12.025`**: `200 OK`, `ref=2`, `updated-to=None`, `abs=None` — confirmed via `search_web` & `CR` as N. A. Kolegov, *On generators of incidence rings over finite posets* (*J. Algebra* **619**:686–706, 2023; `OA W4313367838`, `cit=3` [`2026:1,2025:1,2024:1`]), unrelated to `Conj3`; cleared all **`3/3`** `S2` citers (`10.21136/CMJ.2026.0183-25`, `2509.00252` / `s13366-025-00821-x`, `10.1017/S0004972724000078`) and **`2/2`** `OC v2` citers (same incidence-ring/module topic).
   - `10.4230/OASIcs.AUTOMATA.2021.5`: `CR 404`; `S2` cites **`2/2`** (`2305.07627` *Torsors and Tilings from Toric Toggling*, already `.src`-scanned in Gate 2; undated journal stub `CorpusId:275430961`).
2. **Additional 2nd-hop OA abstracts & GitHub bodies:**
   - `OA 10.1016/j.ins.2023.01.082` (*Symmetrizable Boolean networks*): full abstract read (minterm/maxterm Boolean networks with period 1 or 2 only — unrelated).
   - `OA W2804169881` (`disc.2018.05.018`) `counts_by_year`: `[{'year': 2021, 'cited_by_count': 2}, {'year': 2020, 'cited_by_count': 1}, {'year': 2018, 'cited_by_count': 1}]` (`cit=5`, `retr=False`; `1` undated/other year).
   - `1805.03163` (*Garden-of-Eden states and fixed points of monotone dynamical systems*): abstract read (monotone SDS — unrelated).
   - `the-omega-institute/trureturing#22925` (*Pudelko Conjecture 7*) & `synthetic-research/cit#660` (*syntactic interaction*): bodies read, unrelated.

## Full Independent Check Log

1. **Primary source `.src` (`tools/arxiv_fetch.py abs/eprint 1511.06966 --no-cache`):**
   - Verified `Toggles_and_SDS_Discrete_Math.tex` (486 lines) L372–385 verbatim matches `TARGET.md` L19–22 (`\label{Conj3}`) and footnote L381.
2. **Local corpus, `isitsolved`, & snapshots:**
   - `tools/novelty_grep.py`: `9` unrelated lines / `5` of `194` files (Defant–Liu billiard `2612.04477`, Defant–Engen–Miller Lassalle, `josh150` README).
   - `tools/isitsolved_watch.py query`: `1511.06966` (`{}`), `sequential dynamical` (`{}`), `Defant` (`5` unrelated outclaims: `IIS-C-0125`, `1730`, `1734`, `3543`, `3725`).
   - `lluiseriksson-2026-12-19.*` & `openai_math_*`: `0` hits.
3. **`S2`, `OC v2`, `OA`:**
   - `S2 ARXIV:1511.06966` & `S2 DOI:10.1016/j.disc.2018.05.018`: **`2/2 next=None`** each (`1510.04930` / `laa.2018.05.007`, `OASIcs.AUTOMATA.2021.5`).
   - `S2 laa.2018.05.007` cites: **`12/12 next=None`** (all inspected across Gate 2/3, incl. `2606.20749`, `ins.2023.01.082`, `2302.00874`, `jalgebra.2022.12.025`, `03081087.2022.2074348`, `2108.02777`, `Bura19` thesis, `1810.07004`, `1805.03163`, `1511.06966`).
   - `OC disc.2018.05.018`: `0`. `OA laa.2018.05.007` (`W2799253738`): `cit=10, retr=False`.
4. **Live arXiv `--no-cache` synonym queries (`#1245`):**
   - `all:"Flexible Toggles"` (`1`: `1511.06966v4`).
   - `all:"asynchronous elementary cellular automata"` (`2`: `1511.06966v4`, `0707.2360v2`).
   - `all:"sequential dynamical" AND all:"Z/mZ"` (`0`).
   - `all:"rule 150" AND all:"sequential"` (`1`: `1511.06966v4`).
5. **GitHub API (`#1194`, `8/8` `200 OK`):**
   - `search/repositories`: `"sequential dynamical systems" toggle` (`0`), `Defant toggles` (`0`).
   - `search/issues`: `"1511.06966"` (`0`), `"disc.2018.05.018"` (`0`), `"Defant" "sequential dynamical"` (`0`), `"toggle" "sequential dynamical" "period"` (`1`: `synthetic-research/cit#660`, unrelated), `repo:the-omega-institute/trureturing "sequential dynamical"` (`1`: `#22925`, unrelated), `repo:facebookresearch/atlas-lean "sequential dynamical"` (`1`: `#40974` ABC sampling, unrelated).
6. **Figshare, HexagonMath, Zenodo, Web:**
   - Figshare (`4/4` clear): `1511.06966` (`5` noise), `Defant Toggles` (`0`), `sequential dynamical systems toggle` (`0`), `disc.2018.05.018` (`5` noise).
   - HexagonMath (`4/4` `total=0`): same 4 queries.
   - Zenodo (`5/5` `total=0`): `"1511.06966"`, `"disc.2018.05.018"`, `"Defant" AND "toggles"`, `"sequential dynamical" AND "toggle"`, `"Defant" AND "dynamical systems"`.
   - Web search (`4/4`, no `chrome-devtools`): `jalgebra.2022.12.025`, `1511.06966`/`disc.2018.05.018`, `Defant` 2019–2026 toggles/SDS, `Bura19` thesis, `periodic orbit Defant rule 150/105`. `0` resolutions found.

## Disclosed Limitations

- **`OA filter=cites:W2804169881`:** `HTTP 429` (`$0` daily shared-IP cap); **`W2804169881 cit=5`** (`2021:2, 2020:1, 2018:1`, 1 undated/other) vs `S2=2/2` (`3`-cit gap — flag `W2804169881` in `watch/quota.txt` on promotion).
- **`S2` title search:** `HTTP 429` (covered via `S2 ARXIV:/DOI:` `200 OK` + live arXiv + `search_web`).
- **Paywalled VoRs / unfetched full texts:** *Discrete Math.* 2018 (`10.1016/j.disc.2018.05.018`), *LAA* 2018 (`10.1016/j.laa.2018.05.007`; `.src` inspected in Gate 1), *J. Algebra* 2023 (`10.1016/j.jalgebra.2022.12.025`, incidence rings — unrelated), and `Bura19` thesis (search summary only). (`OASIcs.AUTOMATA.2021.5` PDF was already inspected in Gate 2 `watch-2` `#1687`.)
