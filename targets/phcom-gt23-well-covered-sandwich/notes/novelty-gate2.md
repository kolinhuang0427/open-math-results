# Gate 2 Novelty Receipt — `targets/phcom-gt23-well-covered-sandwich`

- **Checked UTC:** `2026-12-14T18:36:56Z` – `2026-12-14T18:37:53Z`
- **Checker:** `wch-1b`
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization establishing $\mathsf{\Sigma_2^p}$-completeness of `WELL-COVERED GRAPH SANDWICH` (`Schaefer TR06-011`, 2006; `Schaefer & Umans` `phcom.pdf` `[*GT23]`, p. 15) for unrestricted well-covered graphs found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "well-covered.*sandwich|well covered.*sandwich|gt23|tr06-011|113253|2510\.09128" RESULTS.md` → `0` hits on `well-covered` sandwich (only unrelated `bodirsky-2510.09128-sp-csp-undecidable` for hereditary $\mathcal{F}$-free graph sandwich CSPs).
   - `targets/` holds only `phcom-gt23-well-covered-sandwich` (unrelated `alvarado-2019-*-sandwich` targets are hereditary forbidden-subgraph sandwiches).
2. **Local snapshot corpus (`tools/novelty_grep.py`, `926` files):**
   - `"well-covered" "well covered" "GT23" "TR06-011" "113253" "2510.09128" "graph sandwich"` → `11` lines across `8` files, all unrelated (`truth-mines/well-covered-prisms-triangle-free`, `well-covered-cartesian-squares`, Brown–Cameron unimodality `1709.08236`, Levit–Mandrescu VWC `2611.01250`, `oeis-a113253`).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"well-covered sandwich"`, `"well-covered graph sandwich"`, `"graph sandwich Sigma"`, `"GT23"` → `counts={}` on all 4 queries.
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"well-covered" "sandwich"'`, `'"GT23" "well-covered"'`, `gh search issues '"well-covered" "sandwich"'` → all `[]`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `'(all:"well-covered" OR all:"well covered") AND all:"sandwich"'` → `0` results.
   - `'all:"graph sandwich" AND (all:"Sigma" OR all:"polynomial hierarchy" OR all:"PH" OR all:"complete")'` → `7` results (`2609.23458v2` $K_r-e$-free, `2609.12293v2` bicoloured-interval, `2510.09128v2` hereditary CSPs, `1704.01922v1`, `1104.2230v1`, `1009.3502v1`, `0811.4007v1`) — `0` hits on well-covered sandwich.
6. **Citation sweeps (OpenCitations + Semantic Scholar + Crossref):**
   - **Alves–Couto–Faria–Gravier–Klein–Souza *Discrete Math.* 346 (2023) (`10.1016/j.disc.2022.113253`):** OC `3/3` + S2 `3/3` (`10.1016/j.tcs.2025.115081` conflict-free spanning tree, `10.1016/j.ipl.2023.106419` / `arXiv:2208.08864` recognizing well-dominated graphs `coNP`-complete, `10.3390/sym16060663` $\gamma$-endowed graphs) — `0` hits on unrestricted well-covered graph sandwich.
   - **Alves et al. *LATIN 2020* (`10.1007/978-3-030-61792-9_46`):** OC `1/1` (`10.1007/978-3-030-89543-3_32`, Faria & Souza 2021 *On the Probe Problem for $(r, \ell)$-Well-Coveredness*, fixed $(r, \ell)$ only).
7. **Live Web Search (`google_search`, 4 queries):**
   - `"well-covered" "sandwich" "Sigma_2" OR "complete" OR "NP-complete" OR "complexity"`, `"well-covered graph sandwich"`, `"Schaefer" "GT23" "sandwich" "well-covered" solved OR complete`, `"graph sandwich" "Sigma_2^P-complete" OR "Sigma_2^p-complete" OR "Sigma_2-complete"` → `0` prior resolutions (`arXiv:2208.08864` only proves recognition is `coNP`-complete).

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC) — compensated via OC + S2.
- `https://hal.science/hal-03667189v1/document` (Alves et al. 2023 OA link) returned an HTML interstitial page rather than a raw PDF, and `TR06-011` / `10.1016/j.disc.2022.113253` VoR PDFs were not directly inspected (covered by abstract/metadata/citer sweep + `phcom` p. 15).
- Unindexed private preprints.
