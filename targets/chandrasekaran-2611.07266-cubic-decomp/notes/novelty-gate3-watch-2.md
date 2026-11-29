# Gate 3 Novelty Receipt (`watch-2`)

- **Target:** `targets/chandrasekaran-2611.07266-cubic-decomp/` (`arXiv:2611.07266v1` [`cs.CC`, `math.CO`] / `ECCC TR26-303` / IACR `2026/2775`, Gautam Chandrasekaran, Jesse Goodman, and David Zuckerman, *"Quadratic Extractors"*, Section 11 Open Question `main.tex` lines 1294–1300 — cubic & constant degree-$d$ source structure theorems + explicit cubic disperser $\mathrm{CDisp}$ at min-entropy $n - \lfloor n^{1/200} \rfloor$ + $r t^{d-1} \le O_d(k)$ sharpness barrier)
- **Checked at (UTC):** `2026-11-29T02:50:04Z`–`2026-11-29T02:51:20Z`
- **Status:** **PASS** (no prior or concurrent external resolution of Section 11 Open Question found)

## Sources Searched & Exact Queries

1. **Local swarm snapshots (`watch/snapshots/**`, 1,719 files incl. `1337-solved-conjectures`, `openai/math`, `erdosproblems`, `isitsolved`, `discovered`, `arxiv`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "2611.07266" "TR26-303" "Chandrasekaran" "Quadratic Extractors" "cubic disperser"`
   - Result: `14` matching lines across `8/1719` files — only `watch/snapshots/eccc-2026-index.md` (`TR26-303` listing of the target paper itself) and unrelated quantum-gravity preprint `arXiv:2611.34924` by V. Chandrasekaran (`nousentllc/chandrasekaran-section-5-2-review`, `lluiseriksson/*`, `vixhal-baraiya/*`, `walkthroughwonder/*`). `0` settlements.
   - `watch/snapshots/arxiv/arxiv_submissions.md` & `citing_papers.{md,json}`: `0` matches for `2611.07266` or `cubic disperser`.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail` + Sweep 103 snapshots at `2026-11-29T02:26:13Z`):**
   - Queries: `2611.07266`, `TR26-303`, `Chandrasekaran`, `cubic disperser`
   - Result: `counts={}` on all 4 queries; `0` matches in `reports.md`, `radar.md`, `claims.md`, `posed-active.md`.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `abs 2611.07266 --no-cache`: sole version `[v1]` (`2611.07266v1`, `2026-11-05`).
   - `query 'cat:cs.CC AND (all:"cubic disperser" OR all:"Quadratic Extractors" OR all:"cubic source")' --max-results 10 --no-cache`: `total_results=1`, only `2611.07266v1` itself.
4. **Live ECCC & IACR ePrint:**
   - `https://eccc.weizmann.ac.il/year/2026/` (up through `TR26-353`): `'Chandrasekaran'` count `1` (`TR26-303`), `'2611.07266'` count `0`, `'disperser'` count `0`.
   - `https://eccc.weizmann.ac.il/report/2026/303/`: sole revision dated `2026-11-05`.
   - `https://eprint.iacr.org/2026/2775`: authors' own mirror (`Quadratic Extractors`), `cubic disperser` absent (`False`).
5. **Live GitHub (`gh search`):**
   - `gh search repos "2611.07266"`: `[]`.
   - `gh search code "2611.07266"`: `14` feed/index/author-page hits (`isLinXu/paper-list`, `lonePatient/lonePatient.github.io`, `gautamc-git/gautamc-git.github.io`, `qiao-925/news-digest`, `ehijano/rss_fetch`, `Feng-Jay/arxiv-scout`, `wang2000star/paper-daily`, `ken2122/arXiv_feed`, plus two unrelated CSV substring hits); `0` proof/solution repos.
   - `gh search code '"Quadratic Extractors" "Chandrasekaran"'`: `[]`.
   - `gh search code '"cubic disperser"'`: `[]`.
6. **Zenodo, Crossref, `lefttosolve.com`, `airr.science`, and Live Web Search (`search_web`):**
   - Zenodo (`q=2611.07266 OR "cubic disperser" OR "Quadratic Extractors"`): `0` hits.
   - Crossref (`query=Quadratic Extractors Chandrasekaran Goodman Zuckerman`): `0` matches for `2611.07266` (only earlier extractor papers from 2001–2020).
   - `https://lefttosolve.com/api/problems?q=2611.07266`, `q=Chandrasekaran`, `q=Quadratic+Extractors`: only unrelated `formal-conjectures` items (`arxiv-2611.19659`, `mo-156496`, `Algebra.exists_quadraticAlgebra_of_isQuadratic...`).
   - `https://airr.science/search/?q=2611.07266`: `"chandrasekaran"` absent (`False`).
   - `search_web` for `"2611.07266" OR "TR26-303" OR ("Chandrasekaran" "Goodman" "Zuckerman" "Quadratic Extractors")` and `("cubic disperser" OR "cubic source" OR "degree-d source") ("Chandrasekaran" OR "2611.07266" OR "min-entropy")`: returns only the target paper itself (`arXiv:2611.07266` / `ECCC TR26-303` / IACR `2026/2775`) and summaries of its quadratic-source result; `0` follow-up cubic/degree-$d$ structure theorems or cubic dispersers found.

## Near-Misses & Why They Do Not Settle the Statement

- **`arXiv:2611.07266v1` / `ECCC TR26-303` / IACR `2026/2775` (Chandrasekaran–Goodman–Zuckerman, Nov 2026):** The source paper itself; Section 11 explicitly poses both the degree-$d$ / cubic decomposition theorem and the resulting improved cubic disperser as open questions (`main.tex` L1294–1300).
- **`arXiv:2611.34924` (V. Chandrasekaran, Nov 2026):** Unrelated algebraic quantum-gravity preprint sharing only the surname `Chandrasekaran`.
- **`CGG24` (Chattopadhyay–Goodman–Gur, referenced in `2611.07266v1`):** Prior degree-$d$ / cubic disperser only reaches min-entropy $n - \tilde{\Omega}(\sqrt{\log n})$, whereas the target result reaches $n - \lfloor n^{1/200} \rfloor$ and proves the polynomial $s^{1/5}$ cubic structure theorem.

## What Was Not Covered

- **OpenAlex API and Semantic Scholar API** returned `HTTP 429 Too Many Requests` during this Gate 3 check (Gate 2 `notes/novelty-gate2-watch-5.md` recorded `OpenAlex cited_by=0; S2=0` at `2026-11-28T18:45Z–19:02Z`, and `search_web` + live arXiv/ECCC/IACR/Crossref/GitHub returned `0` citations or follow-up settlements).
- Closed-access venues, private repositories, and unindexed local drafts are not covered.
