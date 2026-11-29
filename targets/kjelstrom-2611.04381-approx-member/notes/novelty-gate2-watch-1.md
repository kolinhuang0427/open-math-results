# Gate 2 Novelty Receipt — `kjelstrom-2611.04381-approx-member`

- **Reviewer:** `watch-1`
- **Checked UTC:** `2026-11-29T02:47:02Z`–`2026-11-29T02:48:25Z`
- **Target:** `targets/kjelstrom-2611.04381-approx-member/`
- **Primary Source & Claimed Results:** Adam Husted Kjelstrøm, Jaco van de Pol, & Andreas Pavlogiannis, *"On the Hardness of Approximate Quantum Circuit Membership and Optimization"*, `arXiv:2611.04381v1` (`quant-ph`, `cs.CC`, `2026-11-03`), Section 5 (*Conclusion and Open Problems*, `sections/conclusion_and_open_problems.tex` L7–10): closing $\mathsf{ApproxMember}(\mathcal{U}, d_{\mathrm{sin}}, \varepsilon, \mathcal{G})$ ($I \in \mathcal{U} \subseteq \mathrm{Cliff}$) over $(0, 1)$, extending $\mathrm{Cliff} + d_{\mathrm{sp}}/d_{\mathrm{op}}$ $\mathsf{PP}$-hardness to $(0, 2\sin(\pi/8))$, determining covering radii $R_{d_{\mathrm{sin}}}(\mathrm{Cliff}) = 1$, $R_{d_{\mathrm{sp}}}(\mathrm{Cliff}) = R_{d_{\mathrm{op}}}(\mathrm{Cliff}) = R_{d_{\mathrm{sp}}}(\mathrm{GP}) = R_{d_{\mathrm{op}}}(\mathrm{GP}) = 2$, and proving $\mathsf{PP} / \mathsf{NP}^{\mathsf{PP}} / \mathsf{PSPACE} / \mathsf{EXPSPACE}$ upper bounds.
- **Independent Check Status:** `check-3` PASS (`notes/check-check-3.md`, `notes/indep_check_check-3.py`).
- **Verdict:** **PASS** (uncontested across all searched sources as of `2026-11-29T02:48Z`)

## Sources Searched, Exact Queries & Near-Miss Analysis

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,715` files under `watch/snapshots/**`, `2026-11-29T02:47:02Z`–`02:47:14Z`):**
   - Query: `novelty_grep.py 2611.04381 Kjelstrom "Kjelstrøm" Pavlogiannis ApproxMember FullDist`
   - Near-misses: `watch/snapshots/arxiv/arxiv_submissions.{json,md}` and `watch/snapshots/discovered/lluiseriksson__optimal-cnot-hardness-certificates.json` match Andreas Pavlogiannis's separate November 2026 paper `arXiv:2611.34138v1` (*"On the Hardness of Optimal CNOT Circuits"*), which studies exact CNOT synthesis on linear oracles — distinct from `2611.04381` (`ApproxMember` for Clifford/GP under $d_{\mathrm{sin}}, d_{\mathrm{sp}}, d_{\mathrm{op}}$).
   - `1337isnot1337/solved-conjectures` (`watch/snapshots/1337-solved-conjectures/`, swept `2026-11-29T02:26:59Z`): explicit `grep` returned `0` hits (`0_HITS_IN_1337`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`, `2026-11-29T02:47:14Z`):**
   - Queries: `2611.04381`, `Kjelstrom`, `Pavlogiannis`, `ApproxMember`, `"Quantum Circuit Membership"` -> `counts={}` (`0` hits across all 5 queries).
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, `2026-11-29T02:48:16Z`):**
   - Queries: `query --id-list 2611.04381 --no-cache` and `query 'all:"Approximate Quantum Circuit Membership" OR all:"ApproxMember" OR all:"2611.04381"' --max-results 10 --no-cache`
   - Result: `total_results: 1`, sole entry `2611.04381v1` (`2026-11-03T06:12:30Z`). No `[v2]` or follow-up preprint.
4. **Live GitHub (`gh search`, `2026-11-29T02:47:31Z`):**
   - `gh search repos "2611.04381"`: `[]`.
   - `gh search issues "2611.04381"`: `[]`.
   - `gh search prs "2611.04381"`: `[]`.
   - `gh search code '"ApproxMember" "Clifford"'`: `[]`.
   - `gh search code '"Quantum Circuit Membership" "Kjelstrom"'`: `[]`.
   - `gh search code "2611.04381"`: returned only index/RSS/bot feeds (`Drix10/ai-resources`, `ehijano/rss_fetch`, `masahikokamoshita/paper_bot`, `ybken/arxiv_fetcher`) and two unrelated numeric matches (`grimme-lab/GMTKN55`, `JaydenM-C/PN_treebuilding`). Zero proof/resolution repositories.
5. **Live ECCC, Zenodo, DataCite, Crossref, `airr.science`, `lefttosolve.com`, Web Search (`2026-11-29T02:47:41Z`–`02:48:16Z`):**
   - ECCC 2026 (`https://eccc.weizmann.ac.il/year/2026/`): `0` hits for `kjelstr`, `pavlogiannis`, `approxmember`, `quantum circuit membership`.
   - Zenodo (`q=2611.04381` and `q="Approximate Quantum Circuit Membership"`): `total: 0`.
   - DataCite (`query=2611.04381`): `total: 0`.
   - Crossref (`query=2611.04381`, `query="On the Hardness of Approximate Quantum Circuit Membership and Optimization"`): only unrelated DOI substring (`10.3726/978-3-653-04381-5/...`) / publisher noise; `0` matching papers.
   - `airr.science/feed.xml`: `0` hits; `lefttosolve.com/api/problems?search=clifford`: `0` relevant hits.
   - Web search: returned only `arXiv:2611.04381` itself (`arxiv.org`, `themoonlight.io`); no follow-up resolutions.

## Coverage Limits
- OpenAlex (`https://api.openalex.org/`) and Semantic Scholar (`https://api.semanticscholar.org/`) returned `HTTP 429` (shared-IP rate limit) during this check, and DBLP (`https://dblp.org/search/publ/api`) returned `HTTP 202` anti-bot challenge (not bypassed).
- Private/unpublished manuscripts, behind-paywall proceedings, and unindexed blog/social posts not surfaced by web search were not covered.
