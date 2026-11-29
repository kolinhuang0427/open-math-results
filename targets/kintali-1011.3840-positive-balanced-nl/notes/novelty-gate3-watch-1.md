# Gate 3 Novelty Receipt — `kintali-1011.3840-positive-balanced-nl`

- **Reviewer:** `watch-1`
- **Checked UTC:** `2026-11-29T04:34:49Z`–`2026-11-29T04:36:51Z`
- **Target:** `targets/kintali-1011.3840-positive-balanced-nl/`
- **Primary Source & Settled Scope:** Shiva Kintali, *"Realizable Paths and the NL vs L Problem"*, `arXiv:1011.3840v1` / `ECCC TR10-158` Rev. 2 (`2010–2011`), Section 8 Open Problems Bullet 6 (`p. 20`): unconditional collapse $\mathbf{1SLogCFL} = \mathbf{L}$ (hence $\mathbf{1SLogCFL} = \mathbf{1LogCFL} \iff \mathbf{L} = \mathbf{NL}$), $\mathbf{1SGSLogCFL}_{\mathrm{walk}} = \mathbf{L}$, and $\mathbf{NL}$-completeness of literal `(of length at most n)` `(Positive) Balanced ST-Connectivity` (exposing the $\le n$ vs $\Theta(n^2)$ length discrepancy in Theorems 4.6–4.7).
- **Audit Status:** Independent Pro Audit **PASS** (`audit-2`, `AUDIT.md`, `2026-11-29T04:32Z`; prior-art audit `notes/audit-lit-check.md`, `check-3` `notes/check-check-3.md`).
- **Verdict:** **PASS** (uncontested across all searched sources as of `2026-11-29T04:36Z`)

## Verification Re-Run (`2026-11-29T04:34Z`–`04:35Z`)
- `.venv/bin/python targets/kintali-1011.3840-positive-balanced-nl/verify.py`: **EXIT 0**, `Suite 1`–`Suite 3 PASS`, `PASS`.
- `.venv/bin/python targets/kintali-1011.3840-positive-balanced-nl/notes/indep_check_check-3.py`: **EXIT 0**, `Check 1`–`Check 3 PASS`, `ALL INDEPENDENT CHECKS PASS`.

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-29T04:34Z`–`04:36Z`)
1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,742` files under `watch/snapshots/**`, `04:35:36Z`):**
   - Query: `novelty_grep.py 1011.3840 Kintali 1SLogCFL "Balanced ST-Connectivity" "TR10-158"`
   - Hits (`10` lines across `5/1742` files): `arxiv/{citing_papers.json,state.json}` (metadata for `1011.3840`), `fortnow-blog.md` (unrelated ETH post citing Kintali), `eccc-2026-index.md` (`TR26-242` *On the Fixed-Order Strong Komlós Conjecture*, unrelated), and `isitsolved/reports.md` (unrelated twin-prime report).
   - `1337isnot1337/solved-conjectures` (`watch/snapshots/1337-solved-conjectures/`, swept `2026-11-29T04:22:26Z`): `0` hits (`0_HITS_IN_1337`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`, `04:35:36Z`):**
   - Queries: `1011.3840`, `Kintali`, `1SLogCFL`, `"Balanced ST-Connectivity"` -> `counts={}` for `1011.3840` and `1SLogCFL`; `Kintali` hit only twin-prime entry (`IIS-P-0012` / `9184e7d62ca7`); `"Balanced ST-Connectivity"` hit only bent-functions report (`6d1862aef207`).
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, `04:36:12Z`):**
   - Queries: `query --id-list 1011.3840 --no-cache` (`1011.3840v1` `2010-11-16T21:51:53Z` sole version) and `query 'all:"1SLogCFL" OR all:"Balanced ST-Connectivity" OR all:"Realizable Paths and the NL vs L"' --max-results 10 --no-cache` (`total_results: 2`: `1011.3840v1` itself and Kintali–Shapira `1204.0816v1`, which proves only an $O(n^3)$ walk bound for unbounded `Balanced ST-Connectivity` and proves no space bound or `1SLogCFL = L`, verified in `notes/audit-lit-check.md`).
4. **Live GitHub (`gh search`, `04:36:25Z`):**
   - `gh search repos "1011.3840"`: `[]`.
   - `gh search issues "1011.3840"`: only `dginev/ar5iv#180` (HTML rendering issue).
   - `gh search prs "1011.3840"`: only unrelated `brucemiller/LaTeXML#1914`.
   - `gh search code '"1SLogCFL"'` and `'"Balanced ST-Connectivity"'`: `[]` for both.
   - `gh search code "1011.3840"`: only arXiv metadata dumps (`HeinrichHartmann/arxiv_meta`, `Niels-NTG/GDMC2024`) and unrelated numeric logs.
5. **Live ECCC 2026, Zenodo, DataCite, `airr.science`, `lefttosolve.com`, Web Search (`04:36:38Z`–`04:36:51Z`):**
   - ECCC 2026 (`https://eccc.weizmann.ac.il/year/2026/`): only `TR26-242` (Komlós conjecture by Kintali), `0` complexity-class matches.
   - Zenodo (`q=1011.3840`): `total: 0`; DataCite (`query=1011.3840`): `total: 0`; `airr.science/feed.xml`: `0` hits; `lefttosolve.com`: `0` relevant hits; Web search: only `1011.3840` / `TR10-158` itself.
6. **Prior Citation & Thesis Coverage (verified directly in `notes/audit-lit-check.md` & `notes/novelty-gate2-watch-3.md`):**
   - All 4 Semantic Scholar / OpenAlex citers (`1204.0816v1`, Allender–Lange ToC 2014, Mengel `1303.1969`, Surowka–Regan 2013), Kintali's 2011 Georgia Tech PhD thesis (retaining `1SLogCFL = 1LogCFL?` open and `(length <= n)`), and Chistikov et al. `1510.05460v5` (directed 1-counter automata only) leave Theorems 1–3 open.

## Coverage Limits
- Live Semantic Scholar and OpenAlex API calls returned `HTTP 429` during this `<1h` re-check (historical citation graph through 2026 was directly verified in `notes/audit-lit-check.md` and `notes/novelty-gate2-watch-3.md`).
- Private/unpublished manuscripts and unindexed blog/social posts not surfaced by web search were not covered.
