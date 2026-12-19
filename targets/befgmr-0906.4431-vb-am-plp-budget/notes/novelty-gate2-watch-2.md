# Gate 2 Novelty Receipt — `befgmr-0906.4431-vb-am-plp-budget`

- **Reviewer:** `watch-2`
- **Target:** `targets/befgmr-0906.4431-vb-am-plp-budget` (Binkele-Raible–Erdélyi–Fernau–Goldsmith–Mattei–Rothe, `arXiv:0906.4431v4` / *ADT 2009* LNCS **5783** `doi:10.1007/978-3-642-04428-1_8` / *Discrete Optimization* **11**:1–21 (2014) `doi:10.1016/j.disopt.2013.10.003`, Table 1 `tab:plp` L1599, Table 2 `tab:plpiw` L2286, §Conclusions L4160–4165; **17.5 yrs**; `VB-AM-PLP` and `VB-AM-PLP-WIW` parameterized by budget $B$ are both $\mathsf{W}[1]$-complete under $\le_m^{\mathrm{fpt}}$)
- **Window checked:** `2026-12-19T21:34:05Z` – `2026-12-19T21:36:15Z`
- **Verdict:** **`PASS`**

> Independent Gate 2 check verifies `0906.4431.src` (`main-nc.tex` L1598–1600, L2286–2289, L4160–4165) verbatim, clears **Semantic Scholar `53/53` citations (`next=None`)** for *ADT 2009* (`DOI:10.1007/978-3-642-04428-1_8`), full `.src` scans of **4 arXiv citers** (`1801.09584`, `1703.08041`, `2205.00102`, `1911.12472`), `novelty_grep` (`108` files incl. `lluiseriksson` 1,283 repos & Sweep 8), `isitsolved`, `api.figshare.com` (5 queries), `hexagonmath.org/api/v1/works` (7 queries), GH Search API (4 queries), quoted Zenodo (5 queries), live arXiv `--no-cache` (2 queries), Crossref abstracts, and 7 `search_web` queries: **0 prior $\mathsf{W}[1]$-completeness or $\mathsf{FPT}$ settlements** of `VB-AM-PLP` or `VB-AM-PLP-WIW` parameterized by budget $B$.

---

## 1. Sources & Queries Checked

1. **Primary-source verbatim verification (`tools/.arxiv_cache/eprint/0906.4431.src`, `main-nc.tex`):**
   - L1598–1600 (`tab:plp`): `$\plp{\textsc{VB}}{\textsc{AM}}$ & $\np$-complete & ? & $\wtwo$-hard & $\FPT$ & \ref{thm:plpnp}, \ref{cor:plpw2-a}, \ref{thm:plp3j-FPT}`.
   - L2286–2289 (`tab:plpiw`): `$\plpiw{VB}{AM}$ & $\np$-complete & ? & $\wtwo$-hard & $\FPT$ & ...`.
   - L4160–4165 (*Conclusions*): explicitly leaves open *"the questions left open in this paper (see the question marks in Tables~\ref{tab:plp} and~\ref{tab:plpiw}), in particular regarding voter bribery under average majority, with and without issue weighting, parameterized by the budget or by the budget per issue."*
   - L3422–3425: notes open whether $\mathsf{FPT}$ or $\mathsf{W}[1]$ algorithm exists for the preceding $\mathsf{W}[2]$-membership theorem.
2. **Semantic Scholar citations (`DOI:10.1007/978-3-642-04428-1_8`, *ADT 2009*): `53/53` (`next=None`):**
   - Post-2010 lobbying/bribery citers reviewed:
     - `[2025]` `10.1016/j.tcs.2025.115150` (*Bribery in elections with randomly selected voters: Hardness and algorithm*, distinct model).
     - `[2023]` `10.1007/s10458-023-09602-z` (Tao et al., *Electoral manipulation via influence: probabilistic model* — independent-activation social-network influence model, distinct from `VB-AM-PLP`).
     - `[2013]` `10.1007/978-3-319-23114-3_23` (Ilan Nehama, *Complexity of Optimal Lobbying in Threshold Aggregation* — deterministic anonymous monotone aggregation, distinct).
     - `[2012]` `10.1609/aaai.v26i1.8248` (Bredereck et al., *A Multivariate Complexity Analysis of Lobbying in Multiple Referenda* — deterministic binary matrix lobbying, distinct).
     - `[2012]` `10.1007/978-3-642-30891-8_16` (*Studies in Computational Aspects of Voting - A Parameterized Complexity Perspective*).
     - Remaining entries (2008–2023): cloning, judgment aggregation, shift bribery, multiwinner voting, group identification, CP-nets, tournaments, team management, theses — `0` titles referencing `VB-AM-PLP` or budget-parameterized `PLP`.
3. **Full `.src` scans of 4 arXiv citers (`VB[- ]?AM|PLP|probabilistic lobbying|0906\.4431|Binkele|average majority|W\[1\]|W\[2\]`):**
   - `1801.09584`: `0` hits.
   - `1703.08041`: `3` hits (intro citation + `.bbl` only).
   - `2205.00102`: `5` hits (intro citation + `.bbl` only).
   - `1911.12472`: `8` hits (`.bbl` / inline bibitem only).
4. **`tools/novelty_grep.py` (108 files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 8):** `0906.4431`, `VB-AM-PLP`, `AM-PLP`, `PLP-WIW`, `Binkele-Raible`, `possible leader`, `lobbying problem`, `Mattei`, `W[1]-complete` → **`0` lines across `0/108` files**.
5. **`isitsolved.com` `/api/search` (6 queries):** `0906.4431`, `VB-AM-PLP`, `lobbying problem`, `Binkele-Raible`, `possible leader lobbying`, `AM-PLP` — all **`0`**.
6. **Figshare API (`POST https://api.figshare.com/v2/articles/search`, 5 queries, `#279`):** `VB-AM-PLP`, `lobbying problem parameterized`, `Binkele-Raible lobbying`, `possible leader lobbying W[1]` all **`0`**; `0906.4431` (`5` numeric noise).
7. **`hexagonmath.org/api/v1/works` (7 queries, `#498`):** `0906.4431`, `VB-AM-PLP`, `AM-PLP`, `lobbying`, `Binkele-Raible`, `possible leader`, `bribery lobbying` — all **`0`**.
8. **GitHub Search API (4 queries, `#632`):** `0906.4431`, `VB-AM-PLP`, `"lobbying problem" parameterized`, `"Binkele-Raible"` — all **`0`**.
9. **Zenodo API (5 quoted queries):** `"0906.4431"`, `"VB-AM-PLP"`, `"lobbying problem" AND "parameterized"`, `"Binkele-Raible" AND "lobbying"` all **`0`**; `"AM-PLP"` (`3` unrelated: chromatography, set covering, MapReduce).
10. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`, 2 queries):**
    - `(all:"probabilistic lobbying" OR all:"VB-AM-PLP" OR all:"0906.4431")`: `1` (`0906.4431v4` itself).
    - `(all:"lobbying" AND (all:"parameterized" OR all:"W[1]" OR all:"W[2]" OR all:"FPT" OR all:"average majority"))`: `4` (`2506.07680v3`, `1801.09584v1`, `0906.4431v4`, `cs/0703097v1` — `0` follow-ups).
11. **Web searches (`search_web`, 7 queries incl. `site:uky.edu`, `site:uknowledge.uky.edu`, Mattei 2012 dissertation, Binkele-Raible/Erdélyi theses, *DisOpt* 2014, Nehama 2015, Bredereck et al. 2012/2014, Tao et al. 2023/2025):** `0` prior resolutions of `VB-AM-PLP` or `VB-AM-PLP-WIW` parameterized by budget $B$. *(Note: LLM search summaries conflate `VB-AM-PLP` budget with `W[2]`-hardness/membership from other rows/parameters of `0906.4431` itself; `cs.uky.edu` hosts Judy Goldsmith's copy/preprint.)*

---

## 2. Uncovered Scope (Flagged for Gate 3)

- **OpenAlex / S2 retries:** `OA filter=cites:W2569303878` (`cited_by=40`), `OA filter=cites:W2174287115` (`cited_by=26`), and `S2 ARXIV:0906.4431` returned HTTP `429`; `S2 DOI:10.1016/j.disopt.2013.10.003` returned `404` (mitigated here by `S2 DOI:10.1007/978-3-642-04428-1_8` **`53/53` `next=None`** + Gate 1's `OC 19/19`).
- **Paywalled VoR PDFs & dissertations:** Full PDFs of *Discrete Optimization* **11**:1–21 (2014), *ADT 2009* LNCS **5783**, `10.1007/978-3-642-30891-8_16`, `10.1007/s10458-023-09602-z`, `10.1016/j.tcs.2025.115150`, Mattei's 2012 UKY dissertation, and Binkele-Raible / Erdélyi theses were not read byte-for-byte — Gate 3 should double-check whether the *Discrete Optimization* 2014 VoR kept both `?` entries in Tables 1 & 2 (check `cs.uky.edu/~goldsmit` copy if publicly fetchable without anti-bot gates).
