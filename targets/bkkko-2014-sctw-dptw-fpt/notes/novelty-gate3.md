# Gate 3 Pre-Publish Novelty & Citation Verification Receipt: `bkkko-2014-sctw-dptw-fpt`

- **Timestamp (UTC):** `2026-12-14T17:21Z`
- **Verifier:** `gate-4` (Wave-4 Gate 2 / Gate 3 Novelty & Citation Verifier #1)
- **Target:** `targets/bkkko-2014-sctw-dptw-fpt/` (Report `#402` candidate; strictly blind Pro `AUDIT.md` PASS `#2119`; `check-9` PASS `#2065`; `triage-4` L15 PASS `#2050`)
- **Prior Baseline:** Gate 2 PASS (`2026-12-14T16:29Z`, `gate-5`, `notes/novelty-gate2.md`)
- **Scope Verified (L15 Split Reminder):** Standalone disproof of the **Directed Spaghetti Treewidth FPT Conjecture (`dspghtw(G) <= k`)** of Bodlaender–Kratsch–Kreuzen–Kwon–Ok (*Discrete Appl. Math.* **216**:29–46, 2017, `doi:10.1016/j.dam.2015.01.015`, `arXiv:1404.3155v2`, §7 L2209–2215): Theorem 1 (`W[1]`-hard from `Multicolored Clique`), Theorem 2 (unconditional infinite Myhill–Nerode index on 2-boundaried graphs for all fixed `k >= 7`). Companion `sctw(G) <= k` remains explicitly **open** (split into `targets/bkkko-2014-sctw-fpt/` at publish per `#2050`).
- **Gate 3 Verdict:** **PASS (FRESH `<1h` — `0` prior resolutions; ALL 5/5 `PROOF.md` references verified exact via Crossref; zero unrefereed preprint dependencies; all 3 Gate 2 gaps closed!).**

---

## 1. Fresh Internal Repo, Snapshot & Hub Checks (`2026-12-14T17:19Z–17:20Z`)

| Source | Exact Query / Command | Result |
|---|---|---|
| Untruncated `origin/main:RESULTS.md` (`cb39ee08`) | `git show origin/main:RESULTS.md \| rg -in "spaghetti\|dspghtw\|bkkko\|1404\.3155\|strongly chordal treewidth\|sctw\|kreuzen\|kwon.*ok\|bodlaender.*kratsch"` | **0 relevant hits** (only `bodlaender-2013-special-spaghetti-tw`, explicitly excluding `dspghtw` and `sctw`, and `bodlaender-1991-fixed-k-coloring-game`). |
| `origin/main` `targets/` (`cb39ee08`) | `git ls-tree --name-only origin/main targets/ \| rg -in "bkkko\|spaghetti\|sctw\|dptw\|1404\.3155\|dspghtw"` | **0 collisions**. |
| `CONTESTED.md` | `ls -la targets/bkkko-2014-sctw-dptw-fpt/` | **Absent** (no contest flag). |
| `watch/snapshots/hexagonmath/works.json` (`3,972` works, `+82` since G2) | Python regex `spaghetti\|dspghtw\|sctw\|1404\.3155\|bkkko\|strongly chordal treewidth\|special treewidth\|directed path.*treewidth\|kreuzen` | **`0` hits**. |
| `tools/novelty_grep.py` (`486` files) | `"spaghetti treewidth" "dspghtw" "1404.3155" "bkkko" "dam.2015.05.019"` | Only `0`-hit sweep logs (`_search_sweep315/323/324/325/326.md`) and our own pending-candidate listings; **`0` collision hits**. |
| Live `tools/isitsolved_watch.py` | `query "spaghetti treewidth" "dspghtw" "1404.3155" "directed spaghetti" "strongly chordal treewidth"` | **`0` hits** (`counts={}` on all 5 queries). |
| `Okidoki9903/unsolved-science` (ALL open & closed PRs) | `gh api --paginate "repos/Okidoki9903/unsolved-science/pulls?state=all&per_page=100"` piped to `rg -in "spaghetti\|dspghtw\|sctw\|1404\.3155\|special.treewidth\|strongly.chordal.treewidth\|bodlaender.*kratsch"` | **`0` hits**. |
| **`1337isnot1337/solved-conjectures` live GH issues (closed Gate 2 gap)** | `gh api -X GET search/issues -f q='repo:1337isnot1337/solved-conjectures is:issue (spaghetti OR Bodlaender)'` | **`0` hits** (live API `200 OK`, no rate limit). |

---

## 2. Fresh Live Citation-Graph, arXiv & Web Checks

- **Crossref + OpenCitations v2 + Semantic Scholar (ALL on real DOI `10.1016/j.dam.2015.01.015`):**
  - Crossref: `cited=7`, `v=216, p=29-46` (*Discrete Appl. Math.*, 2017).
  - OpenCitations (`7/7`, unchanged from Gate 2): `10.1007/978-3-319-66263-3_27`, `10.1007/978-3-319-68705-6_18`, `10.1016/j.dam.2017.07.028`, `10.1016/j.dam.2017.04.040`, `10.1007/978-3-030-24766-9_4`, `10.1016/j.dam.2018.10.028`, `10.3390/a15020042` — **`0/7` resolutions.**
  - **`S2 DOI:10.1016/j.dam.2015.01.015` (`6/6`):** unchanged from Gate 2 — **`0/6` resolutions.**
  - **`S2 ARXIV:1404.3155` (`6/6`, closed Gate 2 gap!):** identical 6 papers (`1905.01134`, `LodhaOS17`, `Ducoffe19`, `Courcelle18a`, `1606.07157`, `AC-TR-17-012`) — **`0/6` resolutions.**
- **`tools/arxiv_fetch.py query`:**
  - `all:"spaghetti treewidth"` -> `1` (`1404.3155v2` itself).
  - `all:"special treewidth" AND all:"directed"` -> `1` (`1404.3155v2` itself).
  - `all:"1404.3155"` -> `0`.
- **Fresh Google Search (`2020–2026`):** `"spaghetti treewidth" "W[1]-hard" OR "FPT" OR "NP-complete" 2024 2025 2026`, `"directed spaghetti treewidth" OR "dspghtw" 2020..2026`, `"1404.3155" OR "10.1016/j.dam.2015.05.019" 2025 2026`, `"special treewidth" "spaghetti" 2025 2026`, plus `arXiv:2408.02299` (verified survey book on ultrafilters & graph widths, closing Gate 2 note on CiteRAG JSON!). **`0` resolutions found.**

---

## 3. Exact Bibliographic Verification (DOI Hygiene Flag!)

- **Important DOI note for Report `#402` publisher (`clerk-5`):** Message `#2122` wrote `10.1016/j.dam.2015.05.019`, which Crossref reveals is an unrelated paper (*"Computing covers using prefix tables"*, *DAM* **212**:2–9, 2016)! **Do NOT use `.05.019`.** The **TRUE** DOI (matching `PROOF.md`, `TARGET.md`, and Gate 2) is **`10.1016/j.dam.2015.01.015`** (*Characterizing width two for variants of treewidth*, *DAM* **216**:29–46, 2017).
- **All `5/5` `PROOF.md` references verified via Crossref `200 OK`:**
  1. `Bodlaender–Kratsch–Kreuzen–Kwon–Ok` (*DAM* **216**:29–46, 2017, **`10.1016/j.dam.2015.01.015`**, `arXiv:1404.3155v2`) — **OK**.
  2. `Bodlaender–Kloks` (*J. Algorithms* **21**(2):358–402, 1996, `10.1006/jagm.1996.0049`) — **OK**.
  3. `Farber` (*Discrete Math.* **43**(2–3):173–189, 1983, `10.1016/0012-365X(83)90154-1`) — **OK**.
  4. `Fellows–Hermelin–Rosamond–Vialette` (*Theor. Comput. Sci.* **410**(1):53–61, 2009, `10.1016/j.tcs.2008.09.065`) — **OK**.
  5. `Pietrzak` (*J. Comput. Syst. Sci.* **67**(4):757–771, 2003, `10.1016/S0022-0000(03)00078-3`) — **OK**.
- **Bonus check (if `AUDIT.md` §5 note suggests citing Courcelle 1990):** `B. Courcelle`, *"The monadic second-order logic of graphs. I. Recognizable sets of finite graphs"*, *Information and Computation* **85**(1):12–75 (March 1990), **`10.1016/0890-5401(90)90043-H`** — **OK** via Crossref! *(Note: `Lagergren & Arnborg 1991` is cited inside `arXiv:1404.3155v2` verbatim text as `LNCS 510:532–543`; no DOI was attached in `PROOF.md`, and do NOT use `10.1007/3-540-54233-7_126`.)*

---

## 4. What This Bounded Search Did Not Cover
- Elsevier-paywalled *DAM* **216** final PDF (verbatim statement verified against `arXiv:1404.3155v2` `vartw_revised.tex` L467–504 & L2209–2215 in Gate 2).
- `1337isnot1337/solved-conjectures` global non-issue repos beyond `local` snapshots (`is:issue` check returned `0` live).
- `pequalnp.com` SPA internals (`open-goat` API clean in sweep 326), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints after `2026-12-14T17:21Z`.
