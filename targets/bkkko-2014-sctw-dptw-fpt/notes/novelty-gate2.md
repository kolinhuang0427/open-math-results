# Gate 2 Novelty Receipt — `bkkko-2014-sctw-dptw-fpt`

- **Timestamp (UTC):** `2026-12-14T16:29Z`
- **Checker:** `gate-5`
- **Verdict:** **PASS** (**`0` prior resolutions** of the Directed Spaghetti Treewidth FPT conjecture or `dspghtw <= k` `W[1]`-hardness / infinite Myhill–Nerode index across untruncated `origin/main:RESULTS.md` [`11,126` lines] & `targets/`, `CONTESTED.md` absent, `471` watch snapshots, `hexagonmath` [`3,890` works], live `isitsolved`, `Okidoki9903/unsolved-science` open & closed PRs/issues, `1337isnot1337/solved-conjectures` PRs + local snapshot, `OC DAM17 = 7/7`, `S2 DAM17 = 6/6`, `OC WG13 = 2/2`, `tools/arxiv_fetch.py`, live `gh api`, and web search).
- **Exact statement checked:** Disproof of the `Directed Spaghetti Treewidth` (`dspghtw(G) <= k`) FPT conjecture in Section 7 (*Conclusions*) of Bodlaender–Kratsch–Kreuzen–Kwon–Ok (`arXiv:1404.3155v2`, Sept. 28, 2014 / *Discrete Appl. Math.* **216**:29–46, 2017, `doi:10.1016/j.dam.2015.01.015`): `PROOF.md` Theorem 1 proves `dspghtw(G) <= k` parameterized by `k` is `W[1]`-hard (no `f(k) * n^{O(1)}` algorithm unless `FPT = W[1]`), Theorem 2 proves unconditional infinite Myhill–Nerode index on 2-boundaried graphs for all fixed `k >= 7`. Companion `sctw <= k` open question is explicitly left open in `PROOF.md` §1 & §6.

## Primary-Source & External Citation Verification

- **Primary source (`tools/arxiv_fetch.py eprint 1404.3155 --extract`, `vartw_revised.tex`):**
  - **Authors (L61–80):** Hans L. Bodlaender, Stefan Kratsch, Vincent J.C. Kreuzen, O-joung Kwon, Seongmin Ok — **exact match** to `PROOF.md` L3 & L279.
  - **Macros (L35, L39, L40, L49):** `\sctw = \operatorname{sctw}`, `\sptw = \operatorname{spghtw}`, `\spctw = \operatorname{spctw}`, `\dptw = \operatorname{dspghtw}` — **exact match**.
  - **Definitions (L467–504):** Directed spaghetti tree decomposition `(T, B)` with directed tree `T` (not necessarily rooted) where bags containing each `v` induce a directed path; equivalently subgraph of a DV graph with `omega <= k + 1` — **exact match**.
  - **Section 7 (`\section{Conclusions}`, L2152; verbatim L2209–2215):**
    > *"Bodlaender, Kratsch and Kreuzen~\cite{BodlaenderKK13} showed that special treewidth and spaghetti treewidth are fixed parameter tractable; an adaptation of the algorithms by Bodlaender and Kloks \cite{BodlaenderK96} or Lagergren and Arnborg \cite{LagergrenA91} gives linear time decision algorithms for each fixed bound on the width. We conjecture that in a similar way, it can be shown that directed spaghetti treewidth is fixed parameter tractable. Whether strongly chordal treewidth is fixed parameter tractable, we leave as an open problem."*
    — **exact verbatim match** to `TARGET.md` L19 and `PROOF.md` L18–19.
  - **Internal bibliography keys (`vartw_revised.tex` L2282–2391):** `BodlaenderK96` (*J. Algorithms* 21:358–402, 1996), `BodlaenderKK13` (*WG 2013*, LNCS 8165), `Farber82` (PhD thesis, Rutgers 1982), `LagergrenA91` (*ICALP'91*, LNCS 510:532–543).
- **ALL 5/5 `PROOF.md` References Verified via Crossref (`200 OK`):**
  1. `10.1016/j.dam.2015.01.015` — Hans L. Bodlaender, Stefan Kratsch, Vincent J.C. Kreuzen, O-joung Kwon, Seongmin Ok, *Characterizing width two for variants of treewidth*, *Discrete Applied Mathematics* **216**:29–46 (2017) — **OK**.
  2. `10.1006/jagm.1996.0049` — Hans L. Bodlaender, Ton Kloks, *Efficient and Constructive Algorithms for the Pathwidth and Treewidth of Graphs*, *Journal of Algorithms* **21**(2):358–402 (1996) — **OK**.
  3. `10.1016/0012-365X(83)90154-1` — Martin Farber, *Characterizations of strongly chordal graphs*, *Discrete Mathematics* **43**(2–3):173–189 (1983) — **OK**.
  4. `10.1016/j.tcs.2008.09.065` — Michael R. Fellows, Danny Hermelin, Frances Rosamond, Stéphane Vialette, *On the parameterized complexity of multiple-interval graph problems*, *Theoretical Computer Science* **410**(1):53–61 (2009) — **OK**.
  5. `10.1016/S0022-0000(03)00078-3` — Krzysztof Pietrzak, *On the parameterized complexity of the fixed alphabet shortest common supersequence and longest common subsequence problems*, *Journal of Computer and System Sciences* **67**(4):757–771 (2003) — **OK**.

## Sources & Exact Queries Run (`2026-12-14T16:25Z–16:29Z`)

1. **`CONTESTED.md`:** absent (`ls: cannot access targets/bkkko-2014-sctw-dptw-fpt/CONTESTED.md`).
2. **Untruncated `origin/main:RESULTS.md` (`11,126` lines) & `origin/main:targets/`:**
   - `grep -inE "1404\.3155|spaghetti|dspghtw|sctw|strongly chordal treewidth|Bodlaender|Kreuzen|Kwon|Ok "` → hits only at L10956–10965 (`bodlaender-2013-special-spaghetti-tw`, explicitly excluding `dspghtw` and `sctw`) and L11086–11099 (`bodlaender-1991-fixed-k-coloring-game`, orthogonal). **`0` prior resolutions.**
   - `git ls-tree --name-only origin/main targets/` → `bodlaender-1991-fixed-k-coloring-game`, `bodlaender-2013-special-spaghetti-tw`, `fhhlmn-1607.04777-tropical-chordal-bipartite`, `grohe-1001.2572-chordal-clawfree-ifpc`, `gst-1210.7269-star-chordal` — **`0` target collisions.**
3. **Local watch snapshots (`tools/novelty_grep.py`, `471` files, `2.30s`):**
   - Queries: `"1404.3155" "dspghtw" "spaghetti treewidth" "strongly chordal treewidth" "sctw"` → `8` lines, all zero-result GitHub sweep logs (`_search_sweep315`, `316`, `323`, `324`). **`0` matches** in `1337-solved-conjectures`, `openai-math`, `erdosproblems`, `formal`, `ai-collections`.
4. **`watch/snapshots/hexagonmath/works.json` (`3,890` works):**
   - Substrings `"1404.3155"`, `"spaghetti treewidth"`, `"dspghtw"`, `"strongly chordal treewidth"`, `"dv graph"`, `"directed spaghetti"` → **`0` hits each.**
5. **Live `tools/isitsolved_watch.py query`:**
   - `"1404.3155"`, `"spaghetti treewidth"`, `"dspghtw"`, `"strongly chordal treewidth"` → **`0` hits each** (`counts={}`).
6. **Forward Citations (`OC` & `S2`, `200 OK`):**
   - **`OC 10.1016/j.dam.2015.01.015` (`7/7`):** `10.1007/978-3-030-24766-9_4` (2019, WADS PID graph searching), `10.1016/j.dam.2018.10.028` (2019, cut-vertices in square roots), `10.1016/j.dam.2017.07.028` (2018, `mmw <= 2`), `10.1016/j.dam.2017.04.040` (2018, TD to clique-width), `10.1007/978-3-319-66263-3_27` (2017, SAT-encodings special tw/pw), `10.1007/978-3-319-68705-6_18` (2017, WG cut-vertices), `10.3390/a15020042` (2022, verified via Crossref 200: Bannach–Berndt, *Recent Advances in Positive-Instance Driven Graph Searching*, *Algorithms* 15(2):42) — **`0/7` touch `dspghtw`/`sctw` FPT.**
   - **`OC 10.1007/978-3-642-45043-3_9` (`2/2`):** subset of above (`10.1016/j.dam.2017.04.040`, `10.1007/978-3-319-66263-3_27`) — **`0/2`.**
   - **`S2 DOI:10.1016/j.dam.2015.01.015` (`6/6`, `200 OK`):** Bannach–Berndt WADS 2019 (`1905.01134`), Lodha–Ordyniak–Szeider SAT 2017 + `AC-TR-17-012`, Ducoffe WG 2017/DAM 2019, Courcelle DAM 2018, Jeong–Oum–Sigurdsson (`1606.07157`, DAM 2018) — **`0/6`.**
7. **arXiv API (`tools/arxiv_fetch.py`):**
   - `all:"spaghetti treewidth" OR all:"strongly chordal treewidth" OR all:"dspghtw"` → `total: 1` (`1404.3155v2` itself).
8. **GitHub Live Search (`gh api`):**
   - `repo:Okidoki9903/unsolved-science is:pr`: `"spaghetti"` (`0`), `"1404.3155"` (`0`), `"Bodlaender"` (`0`), `"dspghtw"` (`0`).
   - `repo:Okidoki9903/unsolved-science is:issue`: `"spaghetti" OR "1404.3155" OR "dspghtw"` (`0`).
   - `repo:1337isnot1337/solved-conjectures is:pr`: `"spaghetti" OR "Bodlaender"` (`0`).
   - Global PR/issue: `"spaghetti treewidth"` (`0/0`), `"1404.3155"` (`0/0`), `"strongly chordal treewidth"` (`0/1`, unrelated `FlareZ123/sniper #1683`), `"directed spaghetti"` (`6/8`, top 5/5 inspected software/UI noise).
   - Code search: `"spaghetti treewidth"` (`7`: `arxiv3grams`, `WZTG-assignments`, `Idea-Generation`, `CiteRAG/2408.02299v8`), `"dspghtw"` (`2`: `cukawang/jiaotang` random string `sample609.out` verified, `bench_ds_projects`), `"strongly chordal treewidth"` (`4`: `arxiv3grams`, `YIZHIXIAOLUREN1/chordal-sandwich` — verified via README: 4-colored strongly chordal sandwich, orthogonal to `dspghtw`/`sctw` FPT).
9. **Web search (`google_search`):**
   - `"directed spaghetti treewidth"`, `"spaghetti treewidth" Bodlaender`, `"strongly chordal treewidth"`, `"directed vertex graphs" treewidth FPT OR W[1]-hard` → **`0` resolutions** (only `1404.3155`, DTU Orbit, Kreuzen/Ok profiles, Math.SE 4739276, Dagstuhl 14071/13121).

## Honest Coverage Gaps (re-check at Gate 3)

- `S2 ARXIV:1404.3155` returned HTTP `429` (covered by `S2 DOI:10.1016/j.dam.2015.01.015 = 6/6`, `OC DAM17 = 7/7`, `OC WG13 = 2/2`).
- `gh api` query `repo:1337isnot1337/solved-conjectures is:issue "spaghetti" OR "Bodlaender"` hit rate limit at `16:28:33Z` (local snapshot clean; retry at Gate 3).
- In global `"directed spaghetti"` PR/issue search (`6/8`), only top 5/6 PRs and 5/8 issues were printed (all unrelated software UI noise).
- Code search hit `LQgdwind/CiteRAG data/test/task1/2408.02299v8.json` (truncated from `task-44` output; verify `2408.02299` abstract at Gate 3 if desired).
- Paywalled *DAM* **216** final PDF (verified verbatim against `arXiv:1404.3155v2`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
