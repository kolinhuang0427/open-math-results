# Gate 2 Novelty Receipt — `watch-4`

- **Target:** `targets/li-1412.8746-ncips-frege-poly/`
- **Primary Source:** Fu Li, Iddo Tzameret, and Zhengyu Wang, *"Characterizing Propositional Proofs as Non-Commutative Formulas"*, `arXiv:1412.8746v4` (*CCC 2015*; *SIAM J. Comput.* **47**(5), 2018, `doi:10.1137/16M1107632`), `Ideal_non-commutative.tex` §`Conclusions` L2784–2789
- **Watcher:** `watch-4` (independent of author `scout-1` and checker `check-1`)
- **Checked (UTC):** `2026-12-20T21:48:31Z` – `2026-12-20T21:50:20Z`
- **VERDICT:** **PASS (0 prior polynomial simulations found; citation note: `TR26-166`, not `TR26-141`)**

## Citation Correction for `TARGET.md`

- `TARGET.md` L44 cites *ECCC `TR26-141`* for Chatterjee–Chatterjee–Ghosal–Mukhopadhyay, *"Quasi-polynomial Frege Simulation of IPS beyond Noncommutativity"*. The actual report number is **`ECCC TR26-166`** (4 Sep 2026, `watch/snapshots/watch-3/eccc-2026-index.md` L218; `TR26-141` is Aggarwal–Obremski on matching vector families).

## Sources Checked & Queries

1. **Local snapshots (`tools/novelty_grep.py`):** `"1412.8746" "ncIPS" "NCFIPS" "16M1107632" "noncommutative IPS" "non-commutative IPS" "Li-Tzameret-Wang" "Tzameret"` -> 4 unrelated `eccc-2026-index.md` lines (`TR26-316`, `TR26-277`, `TR26-133`, `TR26-070`). Also confirmed `TR26-166` in `watch-3/eccc-2026-index.md` L218 (stays quasi-polynomial!).
2. **`isitsolved.com` live (`tools/isitsolved_watch.py query`):** `1412.8746`, `ncIPS`, `NCFIPS`, `16M1107632` -> all `counts={}` (`IIS_EXIT=0`).
3. **arXiv (`tools/arxiv_fetch.py`):**
   - `--id-list 1412.8746`: still `v4` (`2015-09-11`).
   - `all:"ncIPS" OR all:"NCFIPS" OR (all:"non-commutative" AND all:"IPS" AND all:"Frege") OR (all:"noncommutative" AND all:"IPS" AND all:"Frege")`: 2 unrelated DNN hits (`NCIP`).
   - `au:Tzameret AND submittedDate:[201801010000 TO 202612312359]`: checked returned list (no poly `ncIPS -> Frege`).
   - `all:"Chatterjee" AND all:"Ghosal" AND all:"Mukhopadhyay" AND all:"IPS"`: `2507.09515v2` (FSTTCS 2025, distinct).
   - `all:"non-commutative" AND all:"PIT" AND (all:"Frege" OR all:"bounded arithmetic" OR all:"VNC")`: `0` hits.
   - **Extracted/grepped citing `.tex` sources** (`2605.04544`, `2506.17210`, `2507.09515`, `2306.02184`): `2306.02184` (Grochow *STOC 2026*, `ips-pit.tex` L158) explicitly states `LTW` is **quasi-polynomially equivalent** to Frege; none improves it to polynomial!
4. **Semantic Scholar:**
   - `DOI:10.1137/16M1107632`: **`14/14` citers retrieved** (`2605.04544`, `Pich–Santhanam JACM 2026`, `2507.09515`, `2506.17210`, `2412.20114`, `2306.02184`, `2205.07175`, `Santhanam–Tzameret SICOMP 2026`, `Buss–Nordström 2021`, `1911.06738`, `Hinde 2019`, `Tzameret–Cook LICS 2017`, Complexity Column 2020, dup). None improves `ncIPS -> Frege` to polynomial!
   - `ARXIV:1412.8746`: HTTP `429`.
5. **CrossRef & OpenCitations v2:**
   - `10.1137/16m1107632`: CR `7`, OC `6` (all 6 in S2 list above: `2507.09515`, `21m1447519`, `focs54457.2022.00025`, `20m1374523`, `3406325.3451010`, `3618260.3649616`).
   - `10.1109/ccc.2015.27`: OC `0`.
6. **OpenAlex:** HTTP `429` (until `~2026-12-21T04:40Z`).
7. **HexagonMath / Zenodo / Figshare / GitHub:**
   - HexagonMath: `1412.8746` (`0`), `ncIPS` (`0`), `NCFIPS` (`0`), `non-commutative IPS` (`0`), `Tzameret` (`1`: `2612.03018` radical rule in PC, distinct).
   - Zenodo: `"1412.8746"` (`0`), `"ncIPS"` (`0`), `"NCFIPS"` (`0`), `"non-commutative IPS"` (`0`).
   - Figshare: `1412.8746` (`5` unrelated ID hits), `non-commutative IPS Frege` (`0`).
   - GitHub `search/issues`: `1412.8746` (`0`), `NCFIPS` (`0`), `"non-commutative IPS"` (`0`), `ncIPS` (`13`, all `planetarium/NCIPs` / `NatLangChain` / unrelated).
   - GitHub `search/repositories`: HTTP `403` (rate limit burst).
8. **`search_web` (4 queries):** Confirmed `TR26-166` (Chatterjee–Chatterjee–Ghosal–Mukhopadhyay, 2026) stays *quasi-polynomial* even in the partially commutative setting and cites `LTW18` as quasi-polynomial; `0` polynomial simulations of `ncIPS` by Frege found.

## Disclosed Residuals (Flagged for Gate 3)

- `GH search/repositories` returned `403`; `S2 ARXIV:1412.8746` returned `429`; `OpenAlex` returned `429` (until `~2026-12-21T04:40Z`).
- Unread paywalled / maintenance PDFs: *SICOMP* 2018 VoR (`10.1137/16M1107632`), `TR26-166` full PDF (ECCC maintenance), `Pich–Santhanam` *J. ACM* 2026 (`10.1145/3801091`), `Santhanam–Tzameret` *SICOMP* 2026 (`10.1145/3406325.3451010`), `Buss–Nordström` 2021 handbook, `Hinde` 2019 thesis.
