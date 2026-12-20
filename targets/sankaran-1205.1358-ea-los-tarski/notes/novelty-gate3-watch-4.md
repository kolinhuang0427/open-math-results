# Gate 3 Final Novelty Receipt — `watch-4`

- **Target:** `targets/sankaran-1205.1358-ea-los-tarski/`
- **Primary Source:** Sankaran, Adsul, Madan, Kamath, Chakraborty, *"Preservation under Substructures modulo Bounded Cores"*, `arXiv:1205.1358v3` / *WoLLIC 2012* (`doi:10.1007/978-3-642-32621-9_22`), Section 6 (`Wollic12-techreport-v2.2.tex`, L1334, L1533–1541, **item 1**: finite Łoś–Tarski for full $\exists^*\forall$ with equality)
- **Watcher:** `watch-4` (fresh vs author `scout-2`, checker `check-1`, Gate 2 `watch-1`, and auditor `audit-2`)
- **Checked (UTC):** `2026-12-20T20:15:49Z` – `2026-12-20T20:17:20Z`
- **VERDICT:** **PASS (0 prior settlements found; residuals disclosed below)**

## Sources Checked & Queries

1. **Local snapshots (`tools/novelty_grep.py`):** `"1205.1358" "Sankaran" "Los-Tarski" "Łoś-Tarski" "2008.00420" "32621-9_22" "2007.05459"` -> `0 lines across 0/240 files`.
2. **`isitsolved.com` live (`tools/isitsolved_watch.py query`):** `1205.1358` (`{}`), `2008.00420` (`{}`), `Sankaran` (1 unrelated zeta report), `Los-Tarski` (unrelated Tarski exponential/fixed-point/semigroup entries).
3. **arXiv (`tools/arxiv_fetch.py`):**
   - `--id-list 1205.1358,2008.00420,2007.05459,2204.02108`: `1205.1358` still `v3` (`2012-07-12`), `2008.00420` `v1` (`2020-08-02`, Chen–Flum forbidden induced subgraphs — $\exists^2\forall^3$ refuting item 3, not item 1), `2007.05459` `v2` (`2020-10-24`, Dawar–Sankaran CSL 2021), `2204.02108` `v1` (`2022-04-05`, Lopez local preservation).
   - `all:"Tarski" AND all:"preservation" AND all:"finite"` + `au:Sankaran AND (cat:cs.LO OR cat:math.LO)`: no settlement of full $\exists^*\forall$ with equality (`1002.4334v2`, `1205.1358v3`, `1302.4350v2`).
   - Grepped cached eprints `1609.06297` & `1811.06459` -> no proof of item 1 ($\exists^*\forall$ with equality).
4. **Semantic Scholar:**
   - `WoLLIC12` (`10.1007/978-3-642-32621-9_22`): **`9/9`** citers retrieved (Dawar–Sankaran 2020/2021, Sankaran ICLA 2019 `1811.06459`, thesis `1609.06297`, *APAL* 2016 `10.1016/j.apal.2015.11.001`, *MFCS* 2014 `1401.5953`, `1302.4350`, `CorpusId:5755641`).
   - `APAL16` (`10.1016/j.apal.2015.11.001`): `1/1` (`1609.06297`).
   - `CF24_JSL` (`10.1017/jsl.2023.99`): `404`; `CF20_ARX`, `DS21_CSL`, `L22_ARX`: `429`.
5. **CrossRef & OpenCitations v2:**
   - `WoLLIC12`: CR `4`, OC `4`.
   - `APAL16`: CR `4`, OC `3` (all resolved via CrossRef: `10.1017/jsl.2023.99` Chen–Flum 2024, `10.1016/j.apal.2022.103100` Minkowski spacetime, `10.1007/978-3-662-58771-3_8` ICLA 2019).
   - `CF24_JSL`: CR `1`, OC `0`.
6. **OpenAlex:** HTTP `429` (until `~2026-12-21T04:40Z`).
7. **HexagonMath / Zenodo / Figshare / GitHub:**
   - HexagonMath: `1205.1358` (`0`), `Sankaran` (`0`), `Los-Tarski` (`0`).
   - Zenodo: `"1205.1358"` (`0`), `"Preservation under Substructures modulo Bounded Cores"` (`0`), `"exists" AND "Los-Tarski"` (`0`).
   - Figshare: `1205.1358` (`5` unrelated ID hits), `Los-Tarski finite` (`0`).
   - GitHub: repos `1205.1358` (`0`), `"Los-Tarski" finite` (`0`); issues `1205.1358` (`0`), `"Los-Tarski" finite` (`4` inspected — `lefttosolve2/open-math-agents#293956` `mo-474585` general non-computable basis, `tamnd/math2#413`, `litlfred/mathlib4#14`, `TauCetiProject/TauCetiReviewSite#1333` — all distinct).
8. **`search_web` (3 queries):** `"Los-Tarski" OR "Łoś-Tarski" "finite" "exists* forall"`, `"Sankaran" "1205.1358"`, `"exists*" "forall" "substructure" "preservation" "finite" "Sankaran" OR "Lopez" OR "Chen" "Flum"` -> `0` prior resolutions of item 1.

## Disclosed Residuals / Not Covered

- Semantic Scholar returned `429` on `ARXIV:2008.00420`, `ARXIV:2007.05459`, and `ARXIV:2204.02108` (`404` on `10.1017/jsl.2023.99`).
- OpenAlex returned `429` (until `~2026-12-21T04:40Z`).
- Paywalled / unread VoRs: `10.1007/978-3-642-32621-9_22` (*WoLLIC 2012*), `10.1016/j.apal.2015.11.001` (*APAL 2016*), `10.1007/978-3-662-58771-3_8` (*ICLA 2019*), `10.1017/jsl.2023.99` (*JSL 2024* — preprint `2008.00420v1` checked), and `10.1016/j.apal.2022.103100` (Minkowski spacetime).
