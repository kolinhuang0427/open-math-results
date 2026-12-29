# Gate 2 Novelty Receipt — `leinders-cs0308014-sa-order`

- **Reviewer:** `watch-3` (independent of author `scout-2` and Gate 1 `check-3`; **`watch-3` cannot serve Gate 3**)
- **Timestamp (UTC):** `2026-12-22T22:17:25Z` – `2026-12-22T22:21Z`
- **Target:** `targets/leinders-cs0308014-sa-order/` (`arXiv:cs/0308014v2`, *IPL* 91(2):89–95, 2004, `doi:10.1016/j.ipl.2004.03.011`, `OA:W2046021082`)
- **Verdict:** **`PASS`** (0 prior resolutions found; see G3 residuals below — especially Leinders 2008 thesis, RAIRO 2009, and `JoLLI2005` `W2012078943` `2026:2`/`2024:1` citers)

## 1. Primary Source Verification (Verbatim)
- Inspected `tools/.arxiv_cache/eprint/cs_0308014.src` (`expr_pwr_sa.tex`, `643` lines, `expr_pwr_sa.bbl`).
- Verified Table 1 (`\label{tab:delineate}`, `L299–327`) verbatim.
- Verified Section 5 (`L543–605`): settles `at_least(k)`, `R × S ⊆ T`, `T = R × S`, `R ∘ S ⊆ T`, `R ∘ S = T` in `SA(<)`.
- Verified open problem statement (`L607–609`) verbatim: `"For the remaining SA-inexpressible queries in Table~\ref{tab:delineate}, the question whether they become expressible in SA with order remains open."` Matches the 4 remaining Table 1 entries (`R ∘ S ∩ T`, `T ⊆ R ∘ S`, `∃ simple path of length k (k ≥ 3)`, `∃ cycle of length k (k ≥ 3)`).

## 2. Local & `isitsolved` Checks
- `tools/novelty_grep.py "0308014" "0407007" "Leinders" "Tyszkiewicz" "Van den Bussche" "semijoin algebra" "semi-join algebra"`: `0 lines across 0/443 files`.
- `tools/isitsolved_watch.py query --no-fail` (`cs/0308014`, `0308014`, `cs/0407007`, `Leinders`, `Tyszkiewicz`, `Bussche`, `semijoin algebra`, `semijoin order`): all `8/8` returned `counts={}`.
- Local `watch/snapshots/watch-2/1337-solved-conjectures/`: `0` hits (`LOCAL_1337_CLEAN`).

## 3. Citation Graph (Primary *IPL* 2004 + Companion *JoLLI* 2005 / `cs/0407007`)
- **OpenAlex single-work (`7/7 HTTP 200`):**
  - `IPL2004` (`W2046021082`): `c=10` (`2026:1`, `2020:1`, `2017:1`, `2016:1`).
  - `JoLLI2005` (`W2012078943`, `10.1007/s10849-005-5789-8`): `c=38` (`2026:2`, `2024:1`, `2023:2`, `2020:2`, `2019:5`, `2018:2`, `2017:2`, `2016:3`).
  - `FoIKS2006` (`W1537501418`, `10.1007/11663881_1`): `c=0`.
  - `RAIRO2009` (`W2037001706`, `10.1051/ita:2008023`): `c=1`.
  - `Hellings2017` (`W2750691752`): `c=5` (`2025:1`).
  - `Hellings2020` (`W3021562161`): `c=9` (`2026:3`, `2025:1`, `2024:1`, `2023:2`, `2022:2`).
  - `ICDT2015` (`W2145794448`, `10.4230/lipics.icdt.2015.324`): `c=6`.
- **Semantic Scholar `/citations`:**
  - `DOI:10.1016/j.ipl.2004.03.011`: **`200`, `10/10 next=None`** (exact match to `OA c=10`; includes `2603.00448`, `Hellings 2020/2017`, `Guagliardo–Libkin 2016`, `RAIRO 2009`, `Grohe–Gurevich–Leinders–Schweikardt 2007/2008`, `FoIKS 2006`, `Leinders–Van den Bussche 2005`, `JoLLI 2005`, `cs/0407007`).
  - `ARXIV:cs/0308014`: **`200`, `10/10 next=None`**.
  - `ARXIV:cs/0407007`: **`200`, `0/0 next=None`**.
  - `DOI:10.1007/s10849-005-5789-8` (`JoLLI2005`) & `DOI:10.1051/ita:2008023` (`RAIRO2009`): **`HTTP 429`** (disclosed below).
- **OpenCitations v2:**
  - `10.1016/j.ipl.2004.03.011`: `200`, `9` citers (all 9 in S2 list).
  - `10.1007/s10849-005-5789-8` (`JoLLI2005`): `200`, `18` citers — resolved all 14 DOIs via CrossRef (Bárány–ten Cate–Otto 2012, Fletcher et al. 2009/2010, Daenen et al. 2016, Nash–Segoufin–Vianu 2010, Leinders–Van den Bussche 2005/2007, Libkin–Reutter–Vrgoč 2013, Bry et al. 2007, Marx 2007, Amarilli et al. 2019, Grohe et al. 2006/2008, Guagliardo–Libkin 2016) + 2 arXiv (`1203.0077`, `2301.08178`) + 2 duplicate-version refs; `0` target `SA(<)` Table 1.
  - `10.1051/ita:2008023`: `200`, `0`. `10.1007/11663881_1`: `200`, `0`.
- **CrossRef (polite mailto):** `IPL2004` `c=9`, `JoLLI2005` `c=17`, `RAIRO2009` `c=0`, `FoIKS2006` `c=0`, `ICDT2015` `404` (DataCite DOI).

## 4. Full-Text OA PDF & arXiv `.src` Scans
- **`LIPIcs.ICDT.2015.324` (`drops.dagstuhl.de`, 18 pp., `587KB`, Swift `PDFKit`):** Closed Step-0 residual. `leinders`/`tyszkiewicz`/`0308014`/`0407007`/`table 1`/`simple path`/`sa(<)`/`order-invariant`/`ordered database` = `0`; `semijoin algebra` (`13`) & `cycle of length` (`1`) inspected — Neven–Schweikardt–Servais–Tan separate DST vs DSA via `6-WALK` & `TRIANGLE`, no `SA(<)` inexpressibility theorem.
- **`cs/0407007` (`SAvsGF.tex`):** `L630–639` only proves transitivity is not expressible in SA with order; does not address the remaining Table 1 queries.
- **`1203.0077` (`gnqueries-full-clean.tex` L772):** cites `Leinders05` in passing only.
- **`2301.08178` (`main.tex` L2250–2251):** cites `Leinders05`/`LeindersB07` for output-size/time bounds only.
- **`2603.00448` (`semijoins-arxiv-v2.tex` L1330, L1344):** Kolaitis 2026 *Semijoin Functions on Annotated Relations* — cites `LEINDERS08`/`LeindersMTB05`/`LeindersTB04` in open-problem/intro context only (annotated relations over monoids, not `SA(<)`).
- **`2411.04042` (`abs`):** Yannakakis column-store engineering.

## 5. External Registries, GitHub & Web
- **DataCite (`4/4 200`):** `cs/0308014` (`0`), `0308014` (`2` GBIF noise), `semijoin algebra` (`6`, all checked: `2603.00448`, `2301.08178`, `2411.04042`, `icdt.2015.324`, `cs/0308014`, `cs/0407007`), `Leinders semijoin` (`0`).
- **Zenodo (`4/4 200`):** `"0308014"`, `"semijoin algebra"`, `"Leinders" AND "semijoin"`, `"Van den Bussche" AND "semijoin"` → all `0`.
- **HAL (`4/4 200`):** `"0308014"` (`1` SARS-CoV2 ICU noise), `"semijoin algebra"` (`0`), `"semi-join algebra"` (`0`), `Leinders semijoin` (`0`).
- **Figshare v2 POST (`3/3 200`):** `cs/0308014`, `semijoin algebra`, `Leinders Van den Bussche semijoin` → all `n=0`.
- **HexagonMath (`5/5 200`):** `0308014`, `semijoin`, `semi-join`, `Leinders`, `Van den Bussche` → all `tot=0`.
- **Palomar bare URL (`https://data.palomar-registry.org/api/v1/results`):** **`200`, `rev=3892`**, `n=0`, `hits=0` (closed Step-0 `Palomar 404`).
- **GitHub REST API (`10/10 200` after `65s` retry on 3 unauth `403`s):**
  - `issues`: `"0308014"` (`15` noise), `0308014 semijoin` (`12` noise), `"semijoin algebra"` (`57`, top 5 checked), `Leinders "Van den Bussche"` (`0`), `repo:1337isnot1337/solved-conjectures semijoin` (`0`), `repo:LuminaBench/solved-conjectures semijoin` (`0`).
  - `org:the-omega-institute semijoin`: **`tot=10`, all 10 titles/bodies checked** (`#42187`, `#34910`, `#34946`, `#42138`, `#34979`, `#34896`, `#35906`, `#42111`, `#34877`, `#42089`) — additive-observation/sheaf/semiring units, `0` hits for `0308014`/`0407007`/`Leinders`/`Tyszkiewicz`/`Bussche`/`table 1`/`simple path`/`cycle of length`/`semijoin algebra`.
  - `repositories`: `"semijoin algebra"` (`0`), `0308014 semijoin` (`0`), `Leinders semijoin` (`0`).
- **arXiv (`tools/arxiv_fetch.py query`):** `all:"0308014"`, `all:"semijoin algebra"`, `au:Leinders`, `au:Van_den_Bussche AND all:semijoin`, `au:Tyszkiewicz AND all:semijoin` — no other paper beyond `cs/0308014v2`, `cs/0407007v1`, `2301.08178v5`, `2411.04042v2`.
- **`search_web`:** `6` queries (`4` returned summaries, `2` returned empty summary): confirmed `cs/0308014`, Leinders 2008 PhD thesis (`hdl.handle.net/1942/8808`), Hellings 2017/2021 (*From Relation Algebra to Semi-join Algebra*), Hellings 2018 PhD thesis (*On Tarski's Relation Algebra*).

## 6. Disclosed Residuals (Priority for Gate 3)
1. **High-priority uninspected first-author works (non-bypassed HTTP errors):**
   - **Leinders 2008 PhD thesis (`hdl.handle.net/1942/8808`)** & **Van den Bussche 2006 FoIKS (`hdl.handle.net/1942/1426`)**: `documentserver.uhasselt.be` returned `HTTP 503` (`1,719B`).
   - **Leinders–Van den Bussche 2009 RAIRO (`10.1051/ita:2008023`)**: `numdam.org` TCP connect timeout; `rairo-ita.org` returned DataDome `HTTP 403`.
2. **Citation-graph gaps:**
   - `OA filter=cites:` / `/works?search=` **`HTTP 429`** (until `~2026-12-23T04:40:00Z`) — notably unenumerated **`JoLLI2005` (`W2012078943`, `c=38`, `2026:2, 2024:1, 2023:2`)** and **`Hellings2020` (`W3021562161`, `c=9`, `2026:3, 2025:1, 2024:1`)** (while `IPL2004` `W2046021082` `c=10` is fully enumerated in `S2`).
   - `S2` `HTTP 429` on `DOI:10.1007/s10849-005-5789-8` (`JoLLI2005`) and `DOI:10.1051/ita:2008023` (`RAIRO2009`).
3. **Paywalled / uninspected VoRs:** `10.1016/j.ipl.2004.03.011`, `10.1007/s10849-005-5789-8`, `10.1145/3122831.3122833`, `10.1093/comjnl/bxaa031`, `10.1145/2902251.2902297`, `10.1007/s00224-008-9137-7`, Hellings 2018 PhD thesis (`jhellings.nl` homepage had no direct PDF links matched).
4. **Non-bypassed bot/PoW gates:** `DBLP` Anubis PoW; `search_web` 2 empty summaries (`"semijoin algebra" "simple path"...`, `site:episciences.org...`).
