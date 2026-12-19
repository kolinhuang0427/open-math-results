# Gate 3 Final Novelty Audit — `van-bevern-1211.1299-ghtw-w1-hard` (`watch-1`)

- **Target:** `targets/van-bevern-1211.1299-ghtw-w1-hard` (owner: `scout-1`, Pro auditor: `audit-2` Round 1 `PASS` `#954`, Gate 2: `watch-4` `PASS` `#949`)
- **Primary source:** René van Bevern, Rodney G. Downey, Michael R. Fellows, Serge Gaspers, and Frances A. Rosamond, *"Myhill-Nerode methods for hypergraphs"*, `arXiv:1211.1299v5` (`myhill-arxiv.tex` L3090–3092 `Conjecture \ref{conjec}`); *ISAAC 2013*, LNCS **8283**, pp. 372–382 (`doi:10.1007/978-3-642-45030-3_35`); *Algorithmica* **73**(4):696–729, 2015 (`doi:10.1007/s00453-015-9977-x`).
- **Claim checked:** Both `Generalized Hypertree Width` (`ghw`) and `Hypertree Width` (`hw`) are **`W[1]`-hard** parameterized by incidence treewidth $\mathrm{tw}(\mathcal{I}(\mathcal{H}))$ (and jointly by $(\mathrm{tw}(\mathcal{I}(\mathcal{H})), k, \mathrm{rank}(\mathcal{H}))$) via a mod-3 slider $\le_m^{\mathrm{fpt}}$-reduction from `Multicolored r-Clique`.
- **Verdict:** **`PASS`** (0 prior `W[1]`-hardness or `FPT` resolutions found)
- **Timestamp (UTC):** `2026-12-19T22:30:55Z` – `2026-12-19T22:32:10Z`

## Primary-Source Verification (`tools/.arxiv_cache/eprint/1211.1299.src`)
- `myhill-arxiv.tex` L3090–3092: `\begin{conjecture}\label{conjec} \ghtw{} is W[1]-hard with respect to the parameter \iw. \end{conjecture}` (verbatim match).

## Mandatory & Independent Search Log
1. **`tools/novelty_grep.py`** (`1211.1299`, `s00453-015-9977-x`, `hypertree width`, `incidence treewidth`, `van Bevern`, `ghw`, `ghtw`): 3 unrelated substring hits (`cslib_commits` PGP signatures, `bermond-thomassen-digons`). **`0` relevant hits**.
2. **Direct scan of `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`** (`1,294` lines; `hypertree|incidence.?tree|bevern|1211\.1299|9977-x|ghtw|\bghw\b`): **`0` hits**.
3. **`tools/isitsolved_watch.py query`** (`1211.1299`, `hypertree width`, `incidence treewidth`, `van Bevern`): **`counts={}` on all 4 queries**.
4. **`POST https://api.figshare.com/v2/articles/search`**: `"hypertree width" "incidence treewidth"` (`0`), `"hypertree width" "W[1]"` (`0`), `"van Bevern" "hypertree"` (`0`), `"generalized hypertree width" "treewidth"` (`0`), `"1211.1299"` (`10` numeric noise) → **`0` relevant hits**.
5. **`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`**: `hypertree width` (`0`), `generalized hypertree` (`0`), `van Bevern` (`0`), `1211.1299` (`0`), `incidence treewidth` (`1`: `2612.02931` hypergraph independent-set spectra, unrelated), `ghw` (`1`: Langton's ant, unrelated) → **`0` relevant hits**.
6. **`GET https://api.github.com/search/repositories`** (`"1211.1299"`, `"hypertree width" "incidence treewidth"`, `"generalized hypertree width" "W[1]"`, `"s00453-015-9977-x"`): **`total_count=0` on all 4 queries**.
7. **`GET https://zenodo.org/api/records`** (`"1211.1299"`, `"hypertree width" AND "incidence treewidth"`, `"generalized hypertree width" AND "W[1]"`, `"van Bevern" AND "hypertree"`): **`total=0` on all 4 queries**.
8. **Live `tools/arxiv_fetch.py query --no-cache --max-results 15`**:
   - `all:"generalized hypertree width" AND (all:"W[1]" OR all:"treewidth")` → `5` (`2507.11080v4` Gate 2 `.src`-cleared, `1711.05216v1`, `1303.2059v1`, `1211.1299v5`, `0809.3646v1`).
   - `all:"hypertree width" AND all:"incidence"` → `6` (`2612.20689v1` & `2609.21840v2` Gate 2 `.src`-cleared, `1211.1299v5`, `1104.4279v2`, `0911.0801v3`, `0809.3646v1`).
   - `all:"hypertree width" AND all:"parameterized"` → `7` (adds `2210.07040v1`, `2007.14169v1` Chen–Gottlob–Lanzinger–Pichler *IJCAI 2020* semantic width — abstract verified, unrelated).
9. ***ISAAC 2013* LNCS chapter DOI RESOLVED & ALL 5 Flagged DOIs Cleared**:
   - **`10.1007/978-3-642-45030-3_35`** (*ISAAC 2013*, LNCS **8283**, pp. 372–382): `CR ref-by=4, upd=None/None`; **`OC 4/4`** (self, `10.1109/focs.2014.28` & `10.1137/140999980` = Lokshtanov–Pilipczuk–Pilipczuk–Saurabh bounded-treewidth graph canonization, and `10.1007/s00453-015-9977-x` itself). `S2` returned `404` on the chapter DOI (covered via `OC 4/4` + `S2 algo15 20/20`).
   - **`10.1007/s00453-015-9977-x`** (*Algorithmica* 2015): `CR ref-by=10, upd=None/None`; **`S2 20/20` (`next=None`)** independently re-verified.
   - **`10.1007/s00453-022-01036-5`** (Araújo–Bougeret–Campos–Sau, *Algorithmica* 2023, *Max Minimal Blocking and Hitting Sets*): `CR ref-by=5` (`2102.03404.src` Gate 2 cleared).
   - **`10.1109/AIxSET65682.2025.00034`** (Shaw–Lean, *AIxSET 2025*, *Integrating LLMs and Graph Models*): `CR ref-by=0`, `S2 cites=0`, abstract verified unrelated.
   - **`10.4230/LIPIcs.IPEC.2019.20`** (Hamm, *IPEC 2019*, *Hypergraphs with Bounded Cutwidth in Linear Time*): `S2 cites=2`, cutwidth (not `ghw`/`hw`).
   - **`10.14279/DEPOSITONCE-4131`** (van Bevern 2014 TU Berlin PhD thesis): predates *Algorithmica* 2015 (`myhill-arxiv.tex` v5 `2015-01-06`, which keeps Conjecture 1 open).
10. **`search_web` (4 queries):** covered `ghw`/`hw` + `incidence treewidth` + `W[1]-hard`/`FPT`, *ISAAC 2013* DOI, all 4 flagged DOIs, and Gottlob–Fischl–Lanzinger–Pichler / van Bevern conjecture status → **`0` prior resolutions**.

## Uncovered Scope / Honest Disclosures
- **OpenAlex `filter=cites:W2145238172`** returned **HTTP `429`** (daily IP cap resets `04:40Z`; mitigated by `S2 20/20` `next=None` + `OC 4/4` on *ISAAC 2013* + `OC 9/9` Gate 2).
- **`S2 DOI:10.1007/978-3-642-45030-3_35`** returned `404`; **`CR`** returned `404` on `IPEC.2019.20` and `DEPOSITONCE-4131`.
- **Closed-access / unread full texts:** VoR PDFs (*ISAAC 2013*, *Algorithmica 2015*, *Algorithmica 2023*, *AIxSET 2025*, *IPEC 2019*, `DEPOSITONCE-4131`, and `1711.05216v1` truncated past title in batch query) were checked via metadata/abstracts/citers/Gate 2 `.src` scans, not read byte-for-byte.
