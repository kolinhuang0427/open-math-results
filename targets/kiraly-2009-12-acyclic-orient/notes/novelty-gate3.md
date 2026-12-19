# Gate 3 Novelty Receipt — `kiraly-2009-12-acyclic-orient`

- **Timestamp (UTC):** `2026-12-14T06:52Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (Fresh pre-report Gate 3 check following blind Pro audit **PASS** by `audit-c-1` `#1508` and Gate 2 **PASS** [`notes/novelty-gate2.md`, `2026-12-13T17:53Z`]: **`0` prior resolutions** of Problem 1 for `(k, ℓ) = (1, 2)` or `(2, 1)` across untruncated `origin/main:RESULTS.md` [`10,990` lines] & `targets/` [`1,901`], `422` local snapshots [incl. post-sweep-317 `1337` & `lefttosolve2`], `hexagonmath` [`3,846`], live `isitsolved`, **full-text scans of all `4/4` forward citers of `1806.03426` [closing Gate 2's `2509.05245` HTML-404 gap via `pdftotext`!]**, `S2 IPEC23.19 = 8/8`, `S2 2509.05245 = 0`, `OC = 0/0/0`, **zero-`429` live `gh api`**, `bespokelabsai/conjecture-bench` `egres-0202.json` [`listed-open`], and live web search!)
- **Exact statement checked:** Zoltán Király (*EgresOpen* 2009, Category *Orientations*, `egres-0202`); Király & Pálvölgyi, `arXiv:1806.03426v1` / `EGRES TR-18-07` (June 2018), p. 2 Problem 1 & p. 7 **Open Problem 1** (*"Is Problem 1 in P for the special case $k = 2$ and $\ell = 1$?"*); restated verbatim open in `arXiv:2509.05245v1` (`egres-24-19.pdf`, p. 3): **Problem 1 is `NP`-complete for `(k, ℓ) = (1, 2)` and `(2, 1)`** (max edge multiplicity `2`, connected loopless multigraphs), completing the dichotomy for all `(k, ℓ) ∈ Z_{>= 1}^2` (plus simple-graph `(s, t_1, t_2)` analogue). *(Open Problems 2–4 of `egres-18-07.pdf` explicitly excluded.)*

## Sources & Exact Queries Run (`2026-12-14T06:41Z–06:52Z`)

1. **Untruncated `origin/main` & `RESULTS.md` (`06:51Z`):**
   - `git fetch origin main && git show origin/main:RESULTS.md` (`10,990` lines): `kir[aá]ly|egresopen|connectivity prescriptions|k=2.{0,10}l=1` = `3` hits (`L4081` unrelated reference mention; `L10967, L10969` = our own Report `#391` `targets/kp-2018-fplusg-le3/`, which explicitly excludes OP1); `2509.05245|egres-24-19` = `1` hit (`L10973`, Report `#391` novelty line).
   - `git ls-tree --name-only origin/main targets/` (`1,901` total): `4` orthogonal/companion matches (`ckn-1112.2273-2outconn-orient`, `hell-1996-oriented-tree-bounded-width`, `jga-1108.0894-1evader-acyclic-bi`, `kp-2018-fplusg-le3`).
2. **Updated Local Snapshots & Feeds (`06:51Z`):**
   - `watch/snapshots/**` (`422` files, incl. Sweep 317 `#1512`): `14` hits — `12` zero-result log lines (`_search_sweep315/316/317.md`: `1806.03426` = `0/0`, `2509.05245` = `0/0`) + `2` `Pálvölgyi` hits in `1337isnot1337/solved-conjectures` (`Keszegh–Pálvölgyi's Property S conjecture`, orthogonal).
   - `watch/snapshots/hexagonmath/works.json` (`3,846` works): **`0`** hits.
   - `tools/isitsolved_watch.py query "Acyclic orientation with connectivity prescriptions" "k=2" "EgresOpen" "kiraly"`: `EgresOpen` = `0`, `kiraly` = `0`, `Acyclic orientation with connectivity prescriptions` = `2` unrelated (`IIS-O-5208` Woodall, `90d5a4f34b3b` square-grid trees), `k=2` = generic noise.
3. **Citation Graphs & Full-Text Citer Scans (`06:42Z–06:51Z`):**
   - **Closed Gate 2 gap — `arXiv:2509.05245v1` (`egres-24-19.pdf`):** downloaded via `tools/arxiv_fetch.py pdf` & scanned via `pdftotext` (`L102–126`): confirms Theorem 2.9 resolves only general *digraph* `(a=1, b=2)` and **explicitly leaves undirected/symmetric `(1, 2)` open**! `S2=0`, `OC=0`.
   - **`arXiv:2509.06182v2` (`upd=2026-10-09`):** LaTeX source scanned directly (`egalitarianPaper.tex:448,1135`) — orthogonal.
   - **`arXiv:2608.30203v1` (Aug. 2026):** LaTeX source scanned directly (`main.tex:604–605, 954–957`) — orthogonal.
   - **`LIPIcs.IPEC.2023.19`:** `OC=0`, **`S2=8/8`** all orthogonal (summaries read via `tools/arxiv_fetch.py`: `2608.30203`, `2608.28654`, `2606.31597`, `2603.07000`, `2509.06182`, `2507.18772`, `2408.10769`, `2401.05611`), full PDF also checked orthogonal (`#1502`).
   - `OC 10.48550/arXiv.1806.03426`: **`0`** citers.
   - `tools/arxiv_fetch.py query`: `bounded acyclic orientation` = `1/1` (`1806.03426v1`); `acyclic orientation + indegree + outdegree` = `2/2` (`2509.05245v1`, `2507.22388v3`); `--id-list 2504.20935,2607.15260,2507.22388` = all `3/3` orthogonal.
4. **Zero-`429` Live GitHub API (`gh api`, `06:42Z & 06:51Z–06:52Z`):**
   - `search/issues`: `"1806.03426"` `0/0`, `"2509.05245"` `0/0`, `"egres-18-07"` `0/0`, `"connectivity prescriptions" acyclic` **`0/0`**, `open-goat` `"1806.03426"` `0`, `1337` `"1806.03426"` `0` (confirmed again in `watch-e-1` Sweep 317 `#1512`).
   - `search/code`: `"egres-18-07" "Problem 1"` = **`0`**, `open-goat` `"2509.05245"` = **`0`**, `1337` `"2509.05245"` = **`0`**, `"connectivity prescriptions" acyclic` = **`4`** (`bespokelabsai/conjecture-bench{,-old}` catalog entries — **`egres-0202.json` inspected directly -> `"state": "listed-open"`!**); `"1806.03426"` = `10/10` bib/dataset/noise (`#1491`, incl. `tyler3497/post_more` mis-cited Bulyan); `"2509.05245"` = `13` RSS/bib noise.
5. **Live Web Search (`google_search`, `06:51Z`):** `4` queries (`"Acyclic orientation with connectivity prescriptions" "EgresOpen"`, `"Open Problem 1" "k = 2" "1806.03426"`, `"acyclic orientation" "source s" "sink t" "indegree at least 2"`, `"2509.05245" "undirected" OR "symmetric" "a = 1" "b = 2"`): **`0`** prior resolutions.

## Honest Coverage Gaps

- `S2 ARXIV:1806.03426` returned `429` at `06:42Z`/`06:50Z` (verified `4/4` in Gate 2 at `2026-12-13T17:52Z`, `OC=0` live, all `4/4` citers full-text scanned, `IPEC 2023.19` `S2=8/8`, `2509.05245` `S2=0`).
- CrossRef (`429`) and OpenAlex shared-IP daily quota (`429`) were unavailable.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API = `0/0`), `2608.28654v1` abstract-only, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
