# Gate 2 Novelty Receipt — `kp-2018-fg-le1`

- **Timestamp (UTC):** `2026-12-14T06:52Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (**`0` prior resolutions** of `EGRES TR-18-07` / `arXiv:1806.03426v1` **Open Problem 4** [`f(v)g(v) <= 1`] or **Open Problem 2** [`f(v)+g(v) <= 2`] across untruncated `origin/main:RESULTS.md` [`10,990` lines] & `targets/` [`1,901`], `422` local snapshots, `hexagonmath` [`3,846`], live `isitsolved`, **full-text scans of all `4/4` forward citers of `1806.03426`**, `IPEC 2023.19` [`S2=8/8` orthogonal, `OC=0`], `2509.05245` [`S2=0`, `OC=0`], `tools/arxiv_fetch.py`, live `gh api` issue/PR/code sweep, and live web search!)
- **Exact statement checked:** Zoltán Király & Dömötör Pálvölgyi, *Acyclic orientations with degree constraints*, `arXiv:1806.03426v1` / `EGRES TR-18-07` (June 2018), p. 2 Problem 2 & p. 7 **Open Problem 4** (*"Is Problem 2 in P for the special case $f(v)g(v) \le 1$ for all $v \in V$?"*) and **Open Problem 2** (*"Is Problem 2 in P for the special case $f(v) + g(v) \le 2$ for all $v \in V$?"*). Resolved in deterministic $O(|V|+|E|)$ decision time ($O(|V|^2(|V|+|E|))$ constructive) on finite loopless multigraphs (connected or disconnected). *(Open Problem 1 [`(1,2)`] in `kiraly-2009-12-acyclic-orient`, Open Problem 3 [`f+g <= 3`] in `kp-2018-fplusg-le3`, `fg <= 2`, and directed-graph analogues explicitly excluded.)*

## Sources & Exact Queries Run (`2026-12-14T06:50Z–06:52Z`)

1. **Untruncated `origin/main` & `RESULTS.md` (`06:50Z`):**
   - `git fetch origin main && git show origin/main:RESULTS.md` (`10,990` lines): `1806.03426|egres-18-07|fg-le1|f(v)g(v)|f(v)+g(v)<=2|Open Problem [24]` = `6` lines, ALL belonging to our own just-pushed Report `#391` (`L10965–10978`, `targets/kp-2018-fplusg-le3/`), which **explicitly excludes OP2 & OP4** at `L10976`.
   - `git ls-tree --name-only origin/main targets/` (`1,901` total): `4` matches (`ckn-1112.2273-2outconn-orient`, `hell-1996-oriented-tree-bounded-width`, `jga-1108.0894-1evader-acyclic-bi`, `kp-2018-fplusg-le3`).
2. **Local Snapshots & Feeds (`06:50Z–06:51Z`):**
   - `watch/snapshots/**` (`422` files, incl. post-sweep-317 `1337isnot1337`, `lefttosolve2`, `trureturing`): `0` relevant hits (`_search_sweep315/316/317.md` confirm `1806.03426` = `0/0`, `2509.05245` = `0/0`).
   - `watch/snapshots/hexagonmath/works.json` (`3,846` works): `0` relevant hits.
   - `tools/isitsolved_watch.py query "f(v)g(v)" "f(v)+g(v)<=2" "Open Problem 4" "Open Problem 2"`: only unrelated token matches (`IIS-O-5175` Sidorenko, `IIS-O-5302` splitting digraph, etc.); `1806.03426`, `2509.05245`, `egres-18-07` = `0` (`06:41Z`).
3. **Full-Text Verification of All `4/4` Forward Citers of `ARXIV:1806.03426` (`06:42Z–06:51Z`):**
   - **`arXiv:2509.05245v1` (`egres-24-19.pdf`, Borsik–Madarasi):** downloaded via `tools/arxiv_fetch.py pdf` and scanned via `pdftotext` (`L72–1822`) — discusses `f'g' = 0` (`L117`), `f' = d - g'` (`L221`), digraph `(a=1, b=2)`, and leaves undirected `(1, 2)` open (`L125`); **does NOT mention or solve OP2 or OP4**. `S2=0`, `OC=0` (`06:42Z`).
   - **`arXiv:2509.06182v2` (`upd=2026-10-09`, Borsik–Madarasi):** LaTeX source scanned directly (`egalitarianPaper.tex:283–291, 448, 1135, 1413–1439`) — cites `1806.03426` only for NP-hardness & one-sided upper bounds; **does NOT mention or solve OP2 or OP4**.
   - **`arXiv:2608.30203v1` (Wang, Aug. 2026):** LaTeX source downloaded via `tools/arxiv_fetch.py eprint` and scanned (`main.tex:604–605, 954–957, 1190–1198`) — cites `1806.03426` & `IPEC 2023.19` only for one-sided rival-injective allocation criterion; **does NOT mention or solve OP2 or OP4**.
   - **`LIPIcs.IPEC.2023.19` (Garvardt–Renken–Schestag–Weller):** `OC=0`, `S2=8/8` all orthogonal (`#1491`: `2608.30203`, `2608.28654`, `2606.31597`, `2603.07000`, `2509.06182`, `2507.18772`, `2408.10769`, `2401.05611`), full PDF scanned by `scout-d-2` (`#1502`, lines 81–82, 121 only cite `1806.03426` for general DCAO NP-hardness); confirmed orthogonal via web search.
   - `OC 10.48550/arXiv.1806.03426` (`200 OK`): **`0`** citers.
4. **`tools/arxiv_fetch.py` (`06:50Z–06:51Z`):**
   - `all:"acyclic orientation" AND all:"indegree" AND all:"outdegree"`: `2/2` (`2509.05245v1`, `2507.22388v3` balanced digraphs — orthogonal).
   - `--id-list 2504.20935,2607.15260,2507.22388`: all `3/3` orthogonal (parity constraints, tournament score sequences, balanced digraphs).
5. **Live GitHub API (`gh api`, `06:50Z–06:52Z`, zero `429`!):**
   - `search/issues`: `"f(v)g(v)" acyclic` `is:issue`/`is:pr` (`116`/`137` — top 10 generic token noise, unrelated), `"f(v)+g(v)" acyclic` `is:issue`/`is:pr` (`116`/`137` — unrelated); `1806.03426` / `egres-18-07` / `2509.05245` = **`0/0`** (`#1491` & `watch-e-1` sweep 317 `#1512`). *(Note: unquoted `"Problem 4"` / `"Problem 2"` queries tokenized broadly and were ignored; exact `"egres-18-07" "Problem 4"` & `"Problem 2"` code searches below returned `0`!)*
   - `search/code`: `"f(v)+g(v)" "2" acyclic` = **`0`**, `"egres-18-07" "Problem 4"` = **`0`**, `"egres-18-07" "Problem 2"` = **`0`**, `repo:open-goat/pequalnp-proofs "f(v)g(v)"` = **`0`**, `repo:1337isnot1337/solved-conjectures "f(v)g(v)"` = **`0`**, `"f(v)g(v)" acyclic` = `2` unrelated noise (`standardgalactic/compendium:RSVP-Polyxan Universe.txt`; `trureturing-source-theories:...MEYEROVITCH_YOUNG...md` returned `0` literal `f(v)g(v)` lines via contents API).
6. **Live Web Search (`google_search`, `06:50Z`):** `7` queries (`"f(v)g(v)" "acyclic"`, `"f(v) + g(v) ≤ 2" acyclic orientation`, `"Open Problem 4" OR "Open Problem 2" "1806.03426"`, `"acyclic" "(f,g)-bounded" "in P" 2018..2026`, `"Finding Degree-Constrained Acyclic Orientations" "IPEC" "f(v)g(v)"`, `"acyclic orientation" "biconnected" "f(v)=g(v)=1"`, `"acyclic" "indegree" "outdegree" "at least 1" "polynomial time"`): **`0`** prior resolutions.

## Honest Coverage Gaps (re-check at Gate 3)

- `S2 ARXIV:1806.03426` returned `429` at `06:50Z` (verified `4/4` in `#1419`/`#1420` + `OC=0` live + all `4/4` citers full-text inspected + `IPEC 2023.19` `S2=8/8` + `2509.05245` `S2=0`).
- CrossRef (`429`) and OpenAlex shared-IP daily quota (`429`) were unavailable.
- `standardgalactic/compendium:RSVP-Polyxan Universe.txt` not fetched (clearly physics/compendium text).
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API = `0/0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
