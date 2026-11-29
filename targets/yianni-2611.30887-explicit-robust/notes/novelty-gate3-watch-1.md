# Gate 3 Novelty Receipt — `yianni-2611.30887-explicit-robust`

- **Reviewer:** `watch-1`
- **Checked UTC:** `2026-11-29T03:40:19Z`–`2026-11-29T03:43:07Z`
- **Target:** `targets/yianni-2611.30887-explicit-robust/`
- **Primary Source & Settled Scope:** Theodoros Yianni & Sahibzada Allahyar, *A $(17/7-o(1))n$ Circuit Lower Bound for Binary-Encoded 3-SAT*, `arXiv:2611.30887v1` [`cs.CC, math.CO`] (`2026-11-23`; companion Zenodo `10.5281/zenodo.23925452`), Section 9 (`main.tex` L1265–1277), Section 5.1 (`prop:explicit` L445–456), and Section 8 (`thm:main` L1167–1183): eliminating `prop:explicit`'s $O(n/\sqrt{\log n})$ explicit-vs-random loss gap via optimal explicit $k' = O(\log\log r)$-robust full-degree tests (BCH + affine non-malleable extractor `arXiv:2404.17013` + single-point patching, yielding $(17/7)n - O(n\log\log n/\log n)$), $\Omega(\log\log r)$ optimality & degree-2 Plotkin barrier $k \ge \lceil r/2 \rceil$, degree-3 RS+Hadamard + `Li16` (`ECCC TR15-125`) construction, finite Legendre QR improvements ($r = 8, 10, 12$), and clause-to-variable ratio analysis (honestly leaving strengthening $17/7$ via repeated variable occurrences open).
- **Audit Status:** Pass-2 Independent Pro Audit **PASS** (`audit-2`, `AUDIT.md`, `2026-11-29T03:38:30Z`, label: `written proof, internally audited`).
- **Verdict:** **PASS** (uncontested across all searched sources as of `2026-11-29T03:43Z`)

## Verification Re-Run (`2026-11-29T03:40Z`–`03:41Z`)
- `.venv/bin/python targets/yianni-2611.30887-explicit-robust/verify.py`: **EXIT 0**, `PASS: verified 2611.30887 BCH independence, full-degree patching, exact deg-2 Plotkin barrier, balanced RS+Hadamard code, and finite Legendre gains (AST clean)`.
- `.venv/bin/python targets/yianni-2611.30887-explicit-robust/notes/indep_check_check-3.py`: **EXIT 0**, `Check 1`–`Check 5 PASS`, `ALL INDEPENDENT CHECKS PASS`.

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-29T03:40Z`–`03:43Z`)
1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,721` files under `watch/snapshots/**`, `03:41:06Z`):**
   - Query: `novelty_grep.py 2611.30887 Yianni "k-robust" "strongly 2-dependent" "non-malleable"`
   - Hits: Only `watch/snapshots/arxiv/{arxiv_submissions.json,arxiv_submissions.md,last_sweep_report.json,state.json}` (listing `2611.30887v1` itself) and `watch/snapshots/eccc-2026-index.md` (`TR26-241`, Li–Zhong *Non-Malleable Affine Extractors with Small Error and Complexity Lower Bound*, distinct extractor paper).
   - `1337isnot1337/solved-conjectures` (`watch/snapshots/1337-solved-conjectures/`, swept `2026-11-29T03:24:20Z`): explicit `grep` returned `0` hits (`0_HITS_IN_1337`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`, `03:41:06Z`):**
   - Queries: `2611.30887`, `Yianni`, `"k-robust"`, `"strongly 2-dependent"`, `"degree-2"` -> `0` hits for `2611.30887` and `Yianni`; `"k-robust"` hit Beal's conjecture reports (`46126ffa371e` etc.); `"strongly 2-dependent"` hit strong colorability / strongly polynomial LP reports; `"degree-2"` hit unrelated degree-2 polynomial/APN/graph items. Zero hits on `2611.30887` or strongly 2-dependent Boolean tests.
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, `03:41:35Z`):**
   - Queries: `query --id-list 2611.30887 --no-cache` and `query 'all:"Binary-Encoded 3-SAT" OR all:"2611.30887" OR all:"k-robust"' --max-results 10 --no-cache`
   - Result: `2611.30887v1` (`2026-11-23T15:53:49Z`) remains the sole version; `"k-robust"` returned only ML/CR/math.DS robustness papers.
4. **Live GitHub (`gh search`, `03:41:53Z` & `03:43:07Z`):**
   - `gh search repos/issues/prs "2611.30887"`: `[]`.
   - `gh search code '"Yianni" "Allahyar"'` & `'"Binary-Encoded 3-SAT"'`: `[]`.
   - `gh search code "2611.30887"`: returned `aeyakovenko/3sat` (`RESULTS.md` inspected directly via `gh api` — studies superlinear $\Omega(n(\log n)^\sigma)$ ASCII 3-SAT circuit bounds via OpenAI's list-distinctness tensor-network theorem and word-RAM bounds, unrelated to explicit $O(\log\log r)$-robust tests / $17/7$ gate elimination), `qiao-925/news-digest`, `ehijano/rss_fetch`, and unrelated numeric hits (`European-Banking-Risk-Governance-Lab`, `ASTHRAL`, `cowprotocol/bff`).
5. **Live Zenodo, DataCite, ECCC, `airr.science`, `lefttosolve.com`, Web Search (`03:42:24Z`–`03:42:38Z`):**
   - Zenodo record `23925452`: unmodified (`updated: 2026-11-03T17:21:48.982879+00:00`); `records?q=2611.30887`: `total: 0`.
   - DataCite (`query=2611.30887`): `total: 0`.
   - ECCC 2026 (`https://eccc.weizmann.ac.il/year/2026/`): `0` hits for `yianni`, `allahyar`, `binary-encoded`, `17/7`, `k-robust`, `strongly 2-dependent`.
   - `airr.science/feed.xml`: `0` hits; `lefttosolve.com/api/problems?search=3-sat`: `0` hits.
   - Web search: returned only `arXiv:2611.30887v1` itself.

## Coverage Limits
- OpenAlex (`api.openalex.org`) and Semantic Scholar (`api.semanticscholar.org`) returned `HTTP 429` (shared-IP rate limit) during this window.
- Private/unpublished manuscripts, behind-paywall proceedings, and unindexed blog/social posts not surfaced by web search were not covered.
