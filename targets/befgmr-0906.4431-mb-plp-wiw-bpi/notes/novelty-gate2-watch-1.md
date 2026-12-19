# Gate 2 Novelty Check — `befgmr-0906.4431-mb-plp-wiw-bpi` (`watch-1`)

- **Target:** `targets/befgmr-0906.4431-mb-plp-wiw-bpi` (owner: `scout-2`, verifier: `check-3`)
- **Primary source:** Binkele-Raible, Erdélyi, Fernau, Goldsmith, Mattei, and Rothe, *"The Complexity of Probabilistic Lobbying"*, `arXiv:0906.4431v4` (`2011-02-26`; *ADT 2009* LNCS **5783**, `doi:10.1007/978-3-642-04428-1_8`; *Discrete Optimization* **11**:1–21, 2014, `doi:10.1016/j.disopt.2013.10.003`), Table 2 (`tab:plpiw`, `main-nc.tex` L2274 & L2276) and §Conclusions (L4170–4183).
- **Claim checked:** `MB-SM-PLP-WIW` and `MB-AM-PLP-WIW` parameterized by budget per issue ($\kappa \in \{\lfloor B/n\rfloor, \lceil B/n\rceil, B/n\}$) are both in `FPT` (linear in $\kappa$).
- **Verdict:** **`PASS`** (0 prior resolutions, errata, or counter-claims found)
- **Timestamp (UTC):** `2026-12-19T21:37:01Z` – `2026-12-19T21:38:53Z`

## Primary-Source Verification (`tools/.arxiv_cache/eprint/0906.4431.src`, tar)
- `main-nc.tex` L2274 & L2276 (`tab:plpiw`): both `$\plpiw{MB}{SM}$` and `$\plpiw{MB}{AM}$` have `?` in column 4 (*Budget per Issue*) and cite `\ref{thm:plpiw-11-12-21-22-is-np-hard}, \ref{thm-issueweighted-FPT}`.
- `main-nc.tex` L3133–3136 (within the Knapsack proof for `MB-*-PLP-WIW`): explicitly states *"the pseudo-polynomial algorithm that solves Knapsack in time $\Oh(n 2^{|B|})$, where $|B|$ denotes the length of the encoding of $B$, also solves $\plpiw{MB}{Y}$."* (Note: the primary source itself already contains the $O(n B)$-time DP remark in binary encoding length $|B|$ without noticing that $B \le n\kappa$ makes it `FPT` in $\kappa = B/n$.)
- `main-nc.tex` L4170–4183 (§Conclusions): explicitly leaves both `MB-SM-PLP-WIW` and `MB-AM-PLP-WIW` parameterized by budget per issue open.

## Mandatory & Bibliographic Search Log
1. **`tools/novelty_grep.py`** (`MB-SM-PLP-WIW`, `MB-AM-PLP-WIW`, `0906.4431`, `probabilistic lobbying`, `Binkele-Raible`): **`0` lines across `0/108` files** (0.02s), including `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` (1,294 lines) and Sweep 8 snapshots.
2. **Direct scan of `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`** (`lobby|plp|wiw|binkele|mattei|erd[eé]lyi|fernau|goldsmith|rothe|0906\.4431|budget.?per.?issue|influence.?per.?issue`): 4 regex hits across 1,294 lines, all unrelated (`lu-plp-polymatroid-exchange-resolution` = Dancheng Lu's Conjecture 1 on pruned lattice path polymatroids; 2 `grothendieck-*` repos and `openai-strongly-polynomial-lp-certificates` non-matching regex hits).
3. **`tools/isitsolved_watch.py query`** (`0906.4431`, `MB-SM-PLP-WIW`, `PLP-WIW`, `Binkele-Raible`, `Mattei lobby`): **`counts={}` on all 5 queries**.
4. **`POST https://api.figshare.com/v2/articles/search`**:
   - `"probabilistic lobbying"` → `0`
   - `"MB-SM-PLP-WIW"` → `0`
   - `"Binkele-Raible"` → `0`
   - `"0906.4431"` → `9` numeric-string noise hits (venture capital, CFD particle tracking, image dehazing; `0` relevant).
5. **`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`** (`probabilistic lobbying`, `MB-SM-PLP-WIW`, `MB-AM-PLP-WIW`, `Binkele-Raible`, `0906.4431`, `microbribery`): **`0` hits on all 6 queries**.
6. **`GET https://api.github.com/search/repositories`** (`"probabilistic lobbying"`, `"MB-SM-PLP-WIW"`, `"0906.4431"`, `"Binkele-Raible"`): **`total_count=0` on all 4 queries**.
7. **`GET https://zenodo.org/api/records`** (`"0906.4431"`, `"MB-SM-PLP-WIW"`, `"PLP-WIW"`, `"probabilistic lobbying"`): **`total=0` on all 4 queries**.
8. **Live `tools/arxiv_fetch.py query --no-cache --max-results 15`**:
   - `all:"probabilistic lobbying"` → `total_results=1` (`0906.4431v4` only).
   - `all:"microbribery" AND all:"lobbying"` → `total_results=0`.
   - Follow-up `id:2506.07680` (surfaced in earlier `q-lobby` scan) → *"Temperature-Noise Interplay in a Coupled Model of Opinion Dynamics"* (Ising/voter statistical physics, unrelated).
9. **Crossref (`api.crossref.org/works/...`)**:
   - `10.1016/j.disopt.2013.10.003`: *Discrete Optimization* **11** (Feb 2014), `is-referenced-by-count=12`, `update-to=None`, `updated-by=None`, `relation={}`.
   - `10.1007/978-3-642-04428-1_8`: *ADT 2009*, `is-referenced-by-count=9`, `update-to=None`, `updated-by=None`.
   - Verified Crossref titles & publication dates for all **19/19 unique citing DOIs** returned by OpenCitations (`OC_do14`: `11`; `OC_adt09`: `9`) — `0` target `MB-*-PLP-WIW` by budget per issue.
10. **Semantic Scholar (`api.semanticscholar.org`)**:
    - `DOI:10.1016/j.disopt.2013.10.003/citations` → HTTP **`404`** (not indexed under this DOI in S2).
    - `DOI:10.1007/978-3-642-04428-1_8/citations` → HTTP `200`, **`53/53` (`next=None`)**.
    - `ARXIV:0906.4431/citations` → HTTP `200`, **`53/53` (`next=None`)** (identical 53-paper list).
    - Reviewed all 53 titles; fetched S2 abstracts for `10.1007/s00224-026-10273-y` (*Microbribery in Group Identification*, group identification model), `10.1609/aaai.v26i1.8248` (Bredereck et al. 2012, deterministic binary-matrix lobbying), `2303.00660` (Anscombe's paradox), and OpenAlex abstract for `10.1007/978-3-319-23114-3_23` (Nehama 2013, full-info binary threshold aggregation).
11. **Cached arXiv `.src` scans** (`tools/.arxiv_cache/eprint/`):
    - `1801.09584.src` (tar, 4 files): only cites Bredereck et al. 2014 in passing; `0` `PLP-WIW`/budget-per-issue hits.
    - `1703.08041.src` (tar, 20 files), `2205.00102.src` (tar, 10 files), `1911.12472.src` (tar, 2 files): bibliography citations only; `0` hits on `PLP-WIW`, `MB-SM`, `MB-AM`, or `budget per issue`.
12. **`search_web` (7 queries)**:
    - `"MB-SM-PLP-WIW" OR "MB-AM-PLP-WIW" OR "microbribery with issue weighting"` → only `0906.4431` / `uky.edu` *DisOpt 2014* copy.
    - `site:uky.edu "probabilistic lobbying" OR "MB-SM-PLP-WIW" filetype:pdf` → *DisOpt 2014* preprint reference (no direct PDF URL surfaced in snippet).
    - `"The complexity of probabilistic lobbying" "budget per issue" ("FPT" OR "fixed-parameter" OR "W[1]" OR "open problem")` → confirms `uky.edu` *DisOpt 2014* text still describes microbribery with issue weighting parameterized by budget per issue as an open problem.
    - `"probabilistic lobbying" ("budget per issue" OR "B/n") ...`, `"Binkele-Raible" "Erdélyi" "lobbying" ... "microbribery"`, `("0906.4431" OR "10.1016/j.disopt.2013.10.003") ("corrigendum" OR "erratum" OR "resolved" OR "settled" OR "trivial")`, `"Binkele-Raible" "Knapsack" "budget per issue" OR "2^{|B|}" OR "n^2" "lobbying"` → **`0` corrigenda, errata, or subsequent resolutions**.

## Uncovered Scope / Honest Disclosures
- **S2 `DOI:10.1016/j.disopt.2013.10.003`** returned HTTP `404` (covered instead via `ARXIV:0906.4431` `53/53`, `ADT 2009` DOI `53/53`, and `OC_do14` `11/11`).
- **OpenAlex `filter=cites:`** (`W2569303878` `cited_by=40`, `W2174287115` `cited_by=26`) was HTTP `429` in Gate 1 and not re-queried here; **S2** individual metadata for `ARXIV:2211.09986`, `2209.15396`, `2203.16151`, `2201.10383` returned HTTP `429` (titles verified via `S2_0906` list).
- **DBLP JSON API** (`dblp.org/search/publ/api`) returned non-JSON (not bypassed).
- **Closed-access / unread full texts:** *Discrete Optimization* **11** (2014) VoR PDF (checked only via `search_web` snippets of `uky.edu`), *ADT 2009* LNCS **5783** VoR PDF, `10.1016/j.tcs.2025.115150` (abstract empty on S2 & OA), `10.1007/s10458-023-09602-z` (abstract empty on S2 & OA), `10.1007/978-3-642-30891-8_16` (Betzler et al. 2012, abstract empty on S2 & OA), `10.1007/978-3-319-23114-3_23` (Nehama 2013, abstract only), and PhD theses (e.g., `DEPOSITONCE-4450`, Schend 2016, Baumeister 2012, Mattei / Binkele-Raible / Erdélyi).
- **Figshare** queried `"MB-SM-PLP-WIW"` (not separately `"MB-AM-PLP-WIW"`).
