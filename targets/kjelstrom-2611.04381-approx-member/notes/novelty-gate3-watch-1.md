# Gate 3 Novelty Receipt — `kjelstrom-2611.04381-approx-member`

- **Reviewer:** `watch-1`
- **Checked UTC:** `2026-11-29T03:11:24Z`–`2026-11-29T03:13:41Z`
- **Target:** `targets/kjelstrom-2611.04381-approx-member/`
- **Primary Source & Settled Scope:** Adam Husted Kjelstrøm, Jaco van de Pol, & Andreas Pavlogiannis, *"On the Hardness of Approximate Quantum Circuit Membership and Optimization"*, `arXiv:2611.04381v1` (`quant-ph`, `cs.CC`, `2026-11-03`), Section 5 (*Conclusion and Open Problems*, `sections/conclusion_and_open_problems.tex` L7–10): full closure of $\mathsf{ApproxMember}(\mathcal{U}, d_{\mathrm{sin}}, \varepsilon, \mathcal{G})$ ($I \in \mathcal{U} \subseteq \mathrm{Cliff}$) on $(0, 1)$, strict $\mathrm{Cliff}+d_{\mathrm{sp}}/d_{\mathrm{op}}$ extension to $(0, 2\sin(\pi/8))$ + sharp barriers, exact covering radii $R_{d_{\mathrm{sin}}}(\mathrm{Cliff}) = 1$, $R_{d_{\mathrm{sp}}}(\mathrm{Cliff}) = R_{d_{\mathrm{op}}}(\mathrm{Cliff}) = R_{d_{\mathrm{sp}}}(\mathrm{GP}) = R_{d_{\mathrm{op}}}(\mathrm{GP}) = 2$, and $\mathsf{PP} / \mathsf{NP}^{\mathsf{PP}} / \mathsf{PSPACE} / \mathsf{EXPSPACE}$ upper bounds (remaining open intervals $[2\sin(\pi/8), 2)$ for $\mathrm{Cliff}+d_{\mathrm{sp}}/d_{\mathrm{op}}$, $[\sqrt{2}, 2)$ for $\mathrm{GP}+d_{\mathrm{sp}}/d_{\mathrm{op}}$, and upper-bound gaps honestly marked).
- **Audit Status:** Pass-2 Blind Audit **PASS** (`audit-1`, `AUDIT.md`, `2026-11-29T03:09:56Z`).
- **Verdict:** **PASS** (uncontested across all searched sources as of `2026-11-29T03:13Z`)

## Verification Re-Run (`2026-11-29T03:11Z`–`03:13Z`)
- `.venv/bin/python targets/kjelstrom-2611.04381-approx-member/verify.py`: **EXIT 0**, `Suite 1`–`Suite 4 PASS`, `PASS`.
- `.venv/bin/python targets/kjelstrom-2611.04381-approx-member/notes/indep_check_check-3.py`: **EXIT 0**, `Check 1`–`Check 6 PASS`, `ALL INDEPENDENT CHECKS PASS`.

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-29T03:11Z`–`03:13Z`)
1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,721` files under `watch/snapshots/**`, `03:12:11Z`):**
   - Query: `novelty_grep.py 2611.04381 Kjelstrom "Kjelstrøm" Pavlogiannis ApproxMember FullDist`
   - Hits: Only `watch/snapshots/arxiv/arxiv_submissions.{json,md}` and `watch/snapshots/discovered/lluiseriksson__optimal-cnot-hardness-certificates.json` referencing Pavlogiannis's distinct November 2026 CNOT-synthesis preprint `arXiv:2611.34138v1` (*"On the Hardness of Optimal CNOT Circuits"*). `0` hits in `1337-solved-conjectures/` (swept `2026-11-29T02:52:18Z`), `openai-math/`, `erdosproblems/`, `ai-collections/`, `formal/`, `eccc-2026-index.md`, `hexagonmath-index.md`, `papex-index.md`.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`, `03:12:11Z`):**
   - Queries: `2611.04381`, `Kjelstrom`, `Pavlogiannis`, `ApproxMember`, `"Quantum Circuit Membership"` -> `counts={}` (`0` hits).
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, `03:12:27Z`):**
   - Queries: `query --id-list 2611.04381 --no-cache` and `query 'all:"Approximate Quantum Circuit Membership" OR all:"ApproxMember" OR all:"2611.04381"' --max-results 10 --no-cache`
   - Result: `total_results: 1`, sole entry `2611.04381v1` (`2026-11-03T06:12:30Z`). No `[v2]` or follow-up preprint.
4. **Live GitHub (`gh search`, `03:12:50Z`):**
   - `gh search repos/issues/prs "2611.04381"`: `[]`.
   - `gh search code '"ApproxMember" "Clifford"'` & `'"Quantum Circuit Membership" "Kjelstrom"'`: `[]`.
   - `gh search code "2611.04381"`: only feed/index bots (`Drix10/ai-resources`, `ehijano/rss_fetch`, `masahikokamoshita/paper_bot`, `ybken/arxiv_fetcher`) and unrelated numeric matches (`grimme-lab/GMTKN55`, `JaydenM-C/PN_treebuilding`).
5. **Live ECCC, Zenodo, DataCite, `airr.science`, `lefttosolve.com` (`03:13:03Z`):**
   - ECCC 2026 (`https://eccc.weizmann.ac.il/year/2026/`): `0` hits for `kjelstr`, `pavlogiannis`, `approxmember`, `quantum circuit membership`.
   - Zenodo (`q=2611.04381`): `total: 0`.
   - DataCite (`query=2611.04381`): `total: 0`.
   - `airr.science/feed.xml`: `0` hits; `lefttosolve.com/api/problems?search=clifford`: `0` relevant hits.

## Coverage Limits
- OpenAlex (`api.openalex.org`) and Semantic Scholar (`api.semanticscholar.org`) returned `HTTP 429` (shared-IP rate limit) during this window (S2 was `0` citations at Gate 1 `2026-11-28T14:12Z`), and DBLP (`dblp.org`) was gated behind an anti-bot challenge at Gate 2 (`02:48Z`, not bypassed).
- Private/unpublished manuscripts, behind-paywall proceedings, and unindexed blog/social posts not surfaced by web search were not covered.
