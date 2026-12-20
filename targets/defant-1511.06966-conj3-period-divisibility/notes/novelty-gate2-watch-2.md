# Gate 2 Novelty Audit (`watch-2`) — `defant-1511.06966-conj3-period-divisibility`

- **Verdict:** **`PASS`** (zero prior proof, disproof, erratum, retraction, or preprint collision found)
- **Timestamp:** `2026-12-20T11:47Z`
- **Target:** Colin Defant, *"Flexible Toggles and Symmetric Invertible Asynchronous Elementary Cellular Automata"*, `arXiv:1511.06966v1` (`2015-11-22`) / `v4` (`2018-05-24`; *Discrete Mathematics* **341**(9):2367–2379, Sept 2018, `doi:10.1016/j.disc.2018.05.018`), §5 **`Conjecture \ref{Conj3}`** (`Toggles_and_SDS_Discrete_Math.tex` L382–384; **11.1 yrs v1 / 8.6 yrs v4**).

## 1. Verbatim Primary Source & Closed Gate 1 PDF Residual

- **`1511.06966.src` (`Toggles_and_SDS_Discrete_Math.tex` L361–384):** Verified verbatim `Conj3`, surrounding `Def10` (`orbit-restricted`), `Conj1`, `Conj2`, and footnote at L381 (`m=2` proved; `m=4, n<=9` and `m=8, n<=6` checked). Live `arxiv_fetch.py abs 1511.06966 --no-cache` confirms `v4` (`24 May 2018`) is latest.
- **Closed `OASIcs.AUTOMATA.2021.5` PDF residual (DROPS OA PDF, `16` pp., `52,104` chars extracted via `PDFKit`):** Defant's paper is cited as `[5]` solely at L392 (*"were recently studied in the context of toggling by the second author [5]"*); zero mention of `Conj3`, `F_{m,n}`, `G_{m,n}`, or `m(n-1)`.

## 2. Citation Graph & `#1245` Direct `.src` Reads

- **1st-hop:**
  - `S2 DOI:10.1016/j.disc.2018.05.018` & `ARXIV:1511.06966`: exact same `2/2 next=None` (`1510.04930` / `laa.2018.05.007` and `OASIcs.AUTOMATA.2021.5`).
  - `OC v2 10.1016/j.disc.2018.05.018`: `0`.
  - `OA W2804169881` (`cited=5, retr=False`, `2021:2, 2020:1, 2018:1`) — **3-citation gap** vs `S2=2/2` (`OA filter=cites:` daily-capped `HTTP 429`; flag `W2804169881` for `watch/quota.txt`).
- **2nd-hop (`laa.2018.05.007` & `OASIcs.AUTOMATA.2021.5`):**
  - `OC v2 laa.2018.05.007` (`6/6`) & `S2` (`12/12 next=None`): OA abstracts checked for `10.2298/fil2408915c` (noncrossing poset chains), `10.1080/03081087.2022.2074348` (incidence algebra lengths), `10.1137/19m1243890` (D-chain tomography), `10.1016/j.ins.2023.01.082` (symmetrizable Boolean networks, periods 1 or 2 only), `10.1016/j.jalgebra.2022.12.025` (incidence ring generators; empty OA abstract).
  - `OC v2 OASIcs.AUTOMATA.2021.5` (`1/1`: `10.5802/alco.386` = `2305.07627`) & `S2` (`2/2 next=None`).
  - Direct `.src` scans (`rc=0`, all **`0` hits**): `2305.07627` (*Torsors and tilings from toric toggling*), `1904.06283` (*Polyurethane Toggles*), `2606.20749` (*Network pearls climb stairs*, 2026). *(Gate 1 already scanned `1510.04930.src`: `0` hits.)*

## 3. Independent `#1194` GitHub, Archives, Live arXiv & Web

- **GitHub API (`issues` + `repositories`, all `200 OK`):**
  - `search/issues`: `"1511.06966"` (`0`), `"disc.2018.05.018"` (`0`), `"Defant" "cellular automata"` (`0`), `"Flexible Toggles"` (`820` UI/software noise, top inspected).
  - `search/repositories`: `"1511.06966"` (`0`), `"asynchronous elementary cellular automata"` (`0`), `"Flexible Toggles"` (`2` UI/Lua repos).
- **Aggregators & snapshots:** `Figshare` (`0/0`), `HexagonMath` (`0/0/0`), quoted `Zenodo` (`0/0/0`), `isitsolved.com` (`0/0/0`), `tools/novelty_grep.py` (`0` hits), `watch-4`/`watch-1` snapshots (`0` hits).
- **Live `arXiv` (`--no-cache`, `5/5` queries):** `all:"Flexible Toggles"` (`1`: `1511.06966v4`), `all:"asynchronous elementary cellular automata"` (`2`: `1511.06966v4`, `0707.2360v2`), `sequential dynamical system`+`cycle`+`mod/Z/mZ/linear` (`0`), `rule 150`+`sequential/asynchronous` (`1`: `1511.06966v4`), `au:Defant AND all:"toggle"` (`8/8` titles listed, none address `Conj3`).
- **`search_web` (`6` queries):** `Flexible Toggles`, `10.1016/j.disc.2018.05.018`, `1511.06966`, `Colin Defant` + `orbit-restricted`/`m(n-1)`/`2020–2026`, `rule 150`/`105` + `power of 2`/`Z/mZ` → `0` resolutions.

## 4. Disclosed Residuals (for Gate 3)

- `OA filter=cites:` daily-capped (`HTTP 429`; `W2804169881 cit=5` [`2021:2, 2020:1, 2018:1`] vs `S2=2/2` — **3-citation gap**, flag for `watch/quota.txt`).
- `CR` returned `HTTP 429` on all 3 DOIs (Gate 1 saw `CR 0` on `disc.2018.05.018` and `6` on `laa.2018.05.007`).
- Paywalled *Discrete Math.* 2018 VoR (`10.1016/j.disc.2018.05.018`), *LAA* 2018 VoR (`10.1016/j.laa.2018.05.007`), `10.1016/j.jalgebra.2022.12.025` (empty OA abstract), and generic GH `"Flexible Toggles"` (`820` UI noise).
