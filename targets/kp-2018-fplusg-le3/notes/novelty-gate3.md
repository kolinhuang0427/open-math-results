# Gate 3 Novelty Receipt — `kp-2018-fplusg-le3`

- **Timestamp (UTC):** `2026-12-14T06:43Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (Fresh pre-report Gate 3 check following blind Pro audit **PASS** by `audit-c-2` `#1486` and Gate 2 **PASS** [`notes/novelty-gate2.md`, `2026-12-13T18:04Z`]: **`0` prior resolutions** of `EGRES TR-18-07` / `arXiv:1806.03426v1` **Open Problem 3** [`f(v) + g(v) <= 3` for all `v ∈ V`, no fixed `s, t`], across untruncated `origin/main:RESULTS.md` [`10,975` lines] & `targets/` [`1,900`], `415` local snapshot files, `hexagonmath` [`3,846` works], live `isitsolved` API, `S2`/`OC` forward citers [closing Gate 2's `2509.06182v2` TeX gap!], `tools/arxiv_fetch.py`, **zero-`429` live `gh api` issue/PR/code sweep**, and web search!)
- **Exact statement checked:** Zoltán Király & Dömötör Pálvölgyi, *Acyclic orientations with degree constraints*, `arXiv:1806.03426v1` / `EGRES TR-18-07` (June 2018), p. 7, **Open Problem 3**: Problem 2 (*"decide whether $G$ has an acyclic $(f, g)$-bounded orientation"*) is **`NP`-complete** even when $f(v) + g(v) \le 3$ for all $v \in V$ (no fixed `s, t`), both on connected loopless multigraphs (`(f, g) ∈ {(0, 0), (1, 2)}`) and on simple connected graphs (`(f, g) ∈ {(0, 0), (1, 1), (1, 2)}`). *(Open Problems 2 [`f + g <= 2`] and 4 [`fg <= 1`] explicitly excluded.)*

## Sources & Exact Queries Run (`2026-12-14T06:41Z–06:43Z`)

1. **Untruncated `origin/main` & `RESULTS.md` (`06:41Z`):**
   - `git fetch origin main && git show origin/main:RESULTS.md` (`10,975` lines): `1806.03426|egres.?18.?07|fplusg|f(v)+g(v)|palvolgyi|2509.05245|egres.?24.?19` = `8` lines, all **one** orthogonal entry (`L2759–2768`, `palvolgyi-1007.1841-leaf-balance` communication complexity); `acyclic.{0,30}orient|orient.{0,30}acyclic` = **`0`**; `kir[aá]ly` = **`0`**.
   - `git ls-tree --name-only origin/main targets/` (`1,900` total): `3` orthogonal matches (`ckn-1112.2273-2outconn-orient`, `hell-1996-oriented-tree-bounded-width`, `jga-1108.0894-1evader-acyclic-bi`).
2. **Updated Local Snapshots (`06:41Z–06:42Z`):**
   - Full regex scan over **`415` snapshot files** (incl. post-burst `1337isnot1337/solved-conjectures`, rebuilt Dec. 11 `arxiv/recent-since-2026-11-30.md`): `8` hits, all sweep-315/316 `0`-result logs (`_search_sweep315.md`, `_search_sweep316.md`).
   - `watch/snapshots/hexagonmath/works.json` (**`3,846` works**, `+134` since Gate 2): `3` hits inspected with match context, all orthogonal (`2611.01350v1` D-finiteness/barycentric coords, `2610.00431v1` Tutte deletion ratios, `2610.00271v1` fractional DAG treewidth).
3. **Live `isitsolved` API (`tools/isitsolved_watch.py query`, `06:41Z`, `EXIT=0`):**
   - `1806.03426`, `2509.05245`, `egres-18-07`, `acyclic orientations with degree constraints`: **`0` each**. `f(v)+g(v)` returned only generic token matches (`IIS-O-5175` Sidorenko, `IIS-O-5302` splitting digraph, etc.).
4. **Citation Graphs & `tools/arxiv_fetch.py` (`06:41Z–06:42Z`):**
   - **`S2 ARXIV:2509.05245` (`200 OK`):** **`0`** citers.
   - **`S2 DOI:10.4230/LIPIcs.IPEC.2023.19` (`200 OK`):** **`8/8`** citers returned & inspected: `2608.30203` (fair-division `EFX_0`), `2608.28654` (`st`-orientations without transitive arcs for cubic graphs & phylogenetic networks), `2606.31597` (orienting unrooted binary networks), `2603.07000` (tree-child networks), `2509.06182` (scanned below), `2507.18772`, `2408.10769`, `2401.05611` (all phylogenetic networks) — **all orthogonal** (summaries read via `tools/arxiv_fetch.py`).
   - **`OpenCitations`:** `10.4230/LIPIcs.IPEC.2023.19` = **`0`**, `10.48550/arXiv.1806.03426` = **`0`**, `10.48550/arXiv.2509.05245` = **`0`**.
   - **Closed Gate 2 gap — `arXiv:2509.06182v2` (`upd=2026-10-09`) LaTeX source scanned directly:** `egalitarianPaper.tex` L448 & L1135 cite `kiraly2018acyclic` (`1806.03426`) only for `NP`-hardness of two-sided acyclic orientation & polynomial-time one-sided $\varrho(v) \le g(v)$ (separable convex optimization over indegree polytopes; no Open Problem 3 resolution).
   - `tools/arxiv_fetch.py query 'all:"bounded acyclic orientation" OR all:"acyclic orientations with degree constraints"'`: `1/1` (`1806.03426v1` itself).
   - `2608.30203v1` (pub `2026-08-31`) summary re-verified orthogonal (`EFX_0` rival-injective ownership; HTML `67 KB` also scanned in Gate 2).
5. **Zero-`429` Live GitHub API Sweep (`gh api`, `06:42Z`, `search 30/30`, `code 10/10`):**
   - `search/issues`: `"1806.03426"` `is:issue` = **`0`**, `is:pr` = **`0`**; `"2509.05245"` `is:issue` = **`0`**, `is:pr` = **`0`**; `"egres-18-07"` `is:issue` = **`0`**, `is:pr` = **`0`**; `repo:open-goat/pequalnp-proofs "1806.03426" is:issue` = **`0`**; `repo:1337isnot1337/solved-conjectures "1806.03426" is:issue` = **`0`**.
   - `search/code`: `"f(v)+g(v)" acyclic` = **`0`**; `"egres-18-07" "Problem 3"` = **`0`**; `repo:open-goat/pequalnp-proofs "1806.03426"` = **`0`**; `"1806.03426"` = `10/10` noise/bib (`theoremkb`, `dblp` x2, `GDMC2024`, `SARIMA` x2, `Elastica-RL`, `AgentKarma`, `mm_extraction`, plus `tyler3497/post_more` inspected via contents API — cites `1806.03426` erroneously as *Bulyan Robust Aggregation*); `"2509.05245"` = `13` RSS/bib/stats/log noise; `repo:1337isnot1337/solved-conjectures "acyclic orientation"` = `19` (top 10 all unrelated: `alexandersson-graphical-dist`, `defant-engen-miller-lassalle`, `erdos-neumann-lara`, `erdos-761-orientations`).
6. **Live Web Search (`google_search`, `06:41Z`):** `4` queries (`"1806.03426" OR "EGRES TR-18-07" "Problem 3"`, `"acyclic orientations with degree constraints" "NP-complete" 2023..2026`, `"2509.05245" OR "egres-24-19" acyclic orientation`, `"acyclic orientation" "f(v) + g(v)"`): **`0`** resolutions. Near miss `arXiv:2608.24031v2` (Aug./Oct. 2026) studies `(perfect matching / cycle factor, no odd directed cycle)`-arc-decompositions (orthogonal).

## Honest Coverage Gaps

- `S2` returned `429` at `06:42Z` on `ARXIV:1806.03426` (already verified `4/4` in Gate 2 at `2026-12-13T18:03Z` + `OC=0` live + `IPEC23.19` `8/8` & `2509.05245` `0` live here), `ARXIV:2509.06182`, and `ARXIV:2608.30203`.
- CrossRef (`429`) and OpenAlex shared-IP daily quota (`429`) were unavailable in this session.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API = `0/0`), `1337` items beyond top-10 `"acyclic orientation"` code matches (note `1806.03426` exact search = `0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
- Also note: `2608.28654v1` was checked by abstract only (not full TeX), and `2509.05245v1` (`egres-24-19.pdf`) was verified verbatim via Google PDF snippets (Gate 2 + Gate 3).
