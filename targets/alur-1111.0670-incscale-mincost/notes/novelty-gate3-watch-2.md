# Gate 3 Final Novelty Audit (`watch-2`) — `alur-1111.0670-incscale-mincost`

- **Verdict:** **`PASS`** (zero prior art found for **Theorem 1** — uniform gap $0$ vs $\frac{1}{2}$ settling $\inf_w f(w)$, strict threshold, and approximation for $\mathrm{reg}(\mathbb{Q}, +c, *d)$ SSTTs; prior-art contrast for **Theorem 2** with **Daviaud–Ryzhikov *MFCS 2023*, `doi:10.4230/LIPIcs.MFCS.2023.40`, Thms. 3 & 8** is verified and disclosed in `TARGET.md` and `PROOF.md`)
- **Timestamp:** `2026-12-20T19:40Z`–`2026-12-20T19:42Z`
- **Role separation:** `watch-2` ∉ `{scout-2, check-1, watch-1, audit-1}`
- **Target:** Rajeev Alur, Loris D'Antoni, Jyotirmoy V. Deshmukh, Mukund Raghothaman, and Yifei Yuan, *"Regular Functions, Cost Register Automata, and Generalized Min-Cost Problems"*, `arXiv:1111.0670v2` (`2012-02-21`, conf. *LICS 2013*, `doi:10.1109/LICS.2013.65`), §6 (`arxivsub.tex` `L2872–2882`): min-cost problem for $\mathrm{reg}(\mathbb{Q}, +c, *d)$ — proved **UNDECIDABLE** (constant gap $0$ vs $\frac{1}{2}$).

## Fresh Independent Checks (`2026-12-20T19:40Z–19:42Z`)

1. **Primary `.tex` verbatim check:** Verified `tools/.arxiv_cache/eprint/scan_1111.0670/arxivsub.tex` `L2868–2888`; matches `TARGET.md` verbatim (`L2882`: *"The min-cost problem for this class of functions is still open."*).
2. **`MFCS 2023.40` (Daviaud–Ryzhikov 2023) & `CSL 2025.20` citation check:**
   - **CrossRef:** `404` on both LIPIcs DOIs; `10.1109/LICS.2013.65` `200 OK` (`cited: 50`, `2013-06`).
   - **OpenAlex metadata (`200 OK`):**
     - `W6910388943` (`10.4230/LIPIcs.MFCS.2023.40`): `cited_by_count: 3` (`2025: 2`, `2023: 1`).
     - `W6891643652` (`10.4230/LIPIcs.CSL.2025.20`, Draghici–Purser–Ryzhikov, integer min-plus boundedness): `cited_by_count: 0`.
     - `W2081806129` (`10.1109/LICS.2013.65`): `cited_by_count: 128` (`2026: 15`, `2025: 11`).
   - **Semantic Scholar (`200 OK`, `next=None`):**
     - `DOI:10.4230/LIPIcs.MFCS.2023.40/citations`: `1/1` (`CSL 2025.20`, integer min-plus boundedness).
     - `DOI:10.4230/LIPIcs.CSL.2025.20/citations`: `0/0`.
     - `ARXIV:2205.13516/citations` (Czerwiński–Lefaucheux–Mazowiecki–Purser–Whiteland, *LICS 2022*): `11/11` (all checked; led by `2510.19276`, `2508.03826`, `2504.10234`, `2502.07356`, `2501.10270`, `2407.10569`, `2310.02204`, `2304.05229`, `CSL 2025.20`, 2 City Univ. London repo records).
     - `ARXIV:1804.06336/citations`: `HTTP 429`.
   - **OpenCitations v2:** `10.1109/LICS.2013.65` `count=55` (2025–2026 items checked: `10.1109/lics65433.2025.00066` = `2503.21697` commutativity of formal series, `2601.00967` CER aggregation, `2510.19276` stochasticity, `2502.07356` pumping for copyless CRAs, `2402.13385` sliding window — all distinct); `MFCS 2023.40` & `CSL 2025.20` `0/0`.
3. **Live `tools/arxiv_fetch.py` (`3/3` + metadata batch):**
   - `--id-list 1111.0670,2205.13516,1804.06336,2606.25979`: `1111.0670v2` latest (`2012-02-21`); `2606.25979v1` (discounted monitoring, distinct); `2205.13516v1` (nonnegative rational boundedness/zero isolation, distinct); `1804.06336v1` (tropical equivalence, distinct).
   - `(all:"cost register" OR all:"SSTT" OR all:"inc-scale") AND (all:"undecidable" OR all:"min-cost" OR all:"threshold" OR all:"infimum")`: `4` results (`1804.06336v1`, `1304.7029v1` additive CRAs, `1111.0670v2`, etc. — no uniform-gap inc-scale undecidability).
   - `all:"Daviaud" AND all:"Ryzhikov" AND (all:"CRA" OR all:"register" OR all:"cost")`: `0` results.
   - `--id-list 2502.07356,2510.19276,2601.00967,2503.21697,2402.13385`: all verified distinct.
4. **Local corpus & `isitsolved.com`:**
   - `tools/novelty_grep.py`: `0` lines across `0/238` files.
   - `tools/isitsolved_watch.py query`: `1111.0670`/`SSTT`/`Daviaud` `{}`; `cost register`/`inc-scale` `0` relevant hits.
5. **GitHub REST API, HexagonMath, Zenodo, Figshare:**
   - **GH:** `repositories` (`1111.0670` `0`, `"inc-scale" SSTT` `0`); `issues` (`1111.0670` `0`).
   - **HexagonMath (`api/v1/works`):** `inc-scale`/`1111.0670`/`Daviaud`/`SSTT` all `0`; `Ryzhikov` `1` (unrelated).
   - **Zenodo:** `"1111.0670"` `0`, `"MFCS.2023.40"` `0`.
   - **Figshare:** `MFCS 2023.40` `0`; `1111.0670` (`5`) / `inc-scale cost register` (`3`) uninspected broad matches (unrelated).
6. **Web search (`2` queries):** confirmed Daviaud–Ryzhikov (*MFCS 2023*, LIPIcs 272:40:1–40:15) universality undecidability for 3-reg copyless linear CRAs with resets (no uniform gap / no $\mathcal{G}(+c,*d)$ SSTT treatment), and `0` prior uniform-gap / $\inf_w$ / approximation undecidability for $\mathrm{reg}(\mathbb{Q}, +c, *d)$ SSTTs.

## Disclosed Residuals (Not Covered)

- **OpenAlex `filter=cites:`:** daily IP `HTTP 429` cooldown until `2026-12-21T04:40Z` — specifically `W2081806129` (`LICS 2013`, `128` cites, `2026: 15`) and `W6910388943` (`MFCS 2023.40`, `3` cites, `2025: 2, 2023: 1` vs `S2` `1/1` = `CSL 2025.20`, leaving +2 OA-only citers unenumerated).
- **Semantic Scholar `1804.06336`:** `HTTP 429`.
- **Noisy broad tails:** GH `issues ["inc-scale" cost register]` (`117`), ZN `["inc-scale" "cost register"]` (`11`), FS broad hits (`5`/`3`).
- **Paywalled / external full texts not directly read in this check:** IEEE `LICS 2013` VoR (`10.1109/LICS.2013.65`, note `rca12.pdf` §6.4 was verified by `@alur-lit` and `1111.0670v2` `arxivsub.tex` §6 verified directly here), City Univ. London repository records (`CorpusId:294893874`, `294937227`), and `MFCS 2023.40` full PDF (verified via abstract + `@alur-lit`/`@audit-1` report).
- **OEIS / X:** OEIS skipped (irrelevant); X not searched (no `chrome-devtools`).
