# Gate 3 Final Novelty Receipt — `borchert-1999-ep-no-complete-oracle`

- **Checked UTC:** `2026-12-12T00:18:30Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior resolutions, 0 competing claims across all checked sources for `EP` / `EP_{\le B}` / `FewP` / `ListP` lacking complete sets relative to a recursive oracle)
- **Exact Statement:** Borchert, Hemaspaandra & Rothe (`arXiv:cs/9907041v1` §5, ll. 2062–2064; *FCT 1999* `doi:10.1007/3-540-48321-7_9`; *LMS J. Comput. Math.* 3:281–304, 2000, `doi:10.1112/S146115700000022X`; prelim. `ECCC TR96-045`): recursive oracle $A$ relative to which no language in $\mathrm{EP}_{\le B}^A$ (for any $B \ge 1$, incl. $\mathrm{UP}^A$, $\mathrm{EP}^A = \mathrm{EP}_{\le 2}^A$, $\mathrm{EP}_k^A$), $\mathrm{FewP}^A$, or $\mathrm{ListP}^A$ (`notes/listp_extension.md`) is $\mathrm{UP}^A$-hard under $\le_{ctt}^{p,A}$ or $\le_{dtt}^{p,A}$ reductions (hence no $\le_m^{p,A}$-, $\le_{ctt}^{p,A}$-, or $\le_{dtt}^{p,A}$-complete sets).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files across `github/`, `discovered/`, `isitsolved/`, `lefttosolve/`, `hexagonmath/`, `papex/`, `eccc/`, `arxiv/`, `formal/`, `citations/`):**
   - Query 1: `"9907041" "146115700000022" "48321-7_9" "2404.19104" "TR96-045" "Borchert" "ListP" "FewP" "EP_k" "even-acceptance" "no complete sets" "complete sets for EP" "lacks complete"` -> `9 lines across 6/451 files in 5.80s` (all unrelated substring hits: `ListPoly.lean`, `MonadListPrimitivesParity.lean`, `AlignedListProbability.log`, `ClauseBound/Part/ListP.lean`, `ListPassages.lean`, `ExecWorklistProgram.lean`, `ListPolSat`, plus `watch-3` `sweep2_report.json` recording our own candidate query `cand-9907041`). **0 collisions.**
   - `watch/snapshots/github/` (Sweep 282, `2026-12-12T00:08Z`, 27/28 GitHub repos incl. `1337isnot1337/solved-conjectures`, `openai/math`, `trureturing`, `LuminaBench`, `formal-conjectures`, `mathlib4`, `open-math-agents`, `atlas-lean`, `ProgramComputer`): **0 hits**.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `9907041 Borchert Hemaspaandra Rothe ListP 2404.19104 "complete sets" "FewP"`
   - Result: `9907041` -> only `IIS-C-2421` (sibling `borchert-1999-ep-union-oracle`, our own repo); `ListP`/`2404.19104`/`FewP` -> `{}`; `Borchert`/`Hemaspaandra`/`Rothe`/`complete sets` -> unrelated hits (e.g. Hemaspaandra–Ramachandran–Zimand `IIS-C-2142`, Hemaspaandra–Rothe `IIS-C-2149`, Goldsmith–Ogihara–Rothe `IIS-C-2151`). **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Terms: `borchert`, `hemaspaandra`, `rothe`, `listp`, `fewp`, `9907041`, `tr96-045`, `complete set`, `smooth acceptance`, `2404.19104` -> `0` hits in both `details.json` and `eccc-2026-index.md`.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - Query: `'cat:cs.CC AND (abs:"complete sets" OR abs:"FewP" OR abs:"ListP" OR all:"9907041" OR all:"2404.19104")'` (`--max-results 10`) -> `24` total results; top recent `cs.CC` hit is `2612.10474v1` (Tayfun Pay, Dec 7 2026, *Beyond The Natural Range Of Unambiguous-SAT*, unrelated — checked HTML below).
5. **Citation Tracking (live Crossref / OpenCitations / OpenAlex; S2 returned HTTP 429):**
   - **`doi:10.1112/S146115700000022X` (*LMS J. Comput. Math.* 2000):** `Crossref=2`, `OpenCitations=2` (`10.1145/3652851`, `10.1007/978-0-387-35608-2_19`), `OpenAlex=13` (`W2005801770`, **11 citers fetched**):
     - Full HTML checked for **all 4** 2026 citers: `2612.10474v1` (`10` occurrences of `"complete set"` = *"complete set of satisfying truth assignments"*, `Borchert=1` ref `[BHR00]`), `2608.04484v1` (`Borchert=1` ref `[BHR00]`, 0 target hits), `2607.04048v1` (`Borchert=1` ref `[BHR00]`, 0 target hits), `2606.04406v1` (`Borchert=1` ref `[BHR00]`, 0 target hits).
     - Checked abstracts/titles of remaining 7: `2109.14764`/`LIPIcs.MFCS.2022.57`/`10.1145/3652851` (iterative constant-setting, abstract `complete=1`, `EP=0`), `1806.03501` (*An Overview Of Some Semantic And Syntactic Complexity Classes*, abstract `0` kw hits), `10.4086/toc.2015.v011a001` (Watson), `10.1007/978-0-387-35608-2_19` (Hemaspaandra–Torenvliet 2002), and LMS bibliography.
   - **`doi:10.1007/3-540-48321-7_9` (*FCT 1999*):** `Crossref=0`, `OpenCitations=0`, `OpenAlex=6` (`W1675266192`, all 6 fetched: journal version 2000, Hemaspaandra–Torenvliet 2004, 1999 thesis, 3 Rothe 2005 textbook chapters). **0 collisions.**
   - **`arXiv:2404.19104` (Dingel–Egidy–Glaßer, *MFCS 2024*):** `OpenAlex=1` (`W6929369182`). Note: Gate 2 (`watch-2`, `notes/novelty-gate2.md`) already checked S2 `2/2` citers (`2606.01242`, `2602.02294`) in full HTML with `0` hits for `EP`/`FewP`/`ListP`/`Borchert`.
6. **Live GitHub Search (`gh search`):**
   - `code '"9907041"'` -> our own sibling `open-math-results:targets/borchert-1999-ep-union-oracle` + unrelated numeric IDs.
   - `code '"TR96-045"'`, `code '"EP lacks complete"'`, `code '"Fermat" "EP" "complete"'` -> `0` hits.
   - `code '"2404.19104"'` -> `1` unrelated eval jsonl hit (`jmoongyu24/Papers-Please`).
7. **Web Search (`google_search`, 4 queries):**
   - `"TR96-045" OR "Borchert" "Hemaspaandra" "Rothe" "complete sets" "EP"`
   - `"Restrictive Acceptance Suffices for Equivalence Problems" "complete"`
   - `"oracle" "no" "FewP" "complete sets" OR "EP" "complete sets"`
   - `"ListP" "UP" "oracle" "complete" complexity`
   - Result: **0 prior resolutions** (nearest misses remain: Hemaspaandra–Jain 1993 *banishing robust Turing completeness* for `FewP`/`UP`, Köbler–Messner–Torán 1997/2003 optimal proof systems -> complete sets for `UP`/`FewP`, and Dingel–Egidy–Glaßer 2024 `arXiv:2404.19104` oracle with no `UP`-complete sets).

## Uncovered Gaps

- Semantic Scholar live API returned HTTP `429` during Gate 3 (Gate 2 verified `9/9` S2 citers of `cs/9907041` and `2/2` S2 citers of `2404.19104` ~22 minutes earlier).
- `2` of OpenAlex's `13` citers of `10.1112/S146115700000022X` were not returned by the `cites:` listing.
- Full body texts of pre-2024 papers (`1806.03501`, `10.1007/978-0-387-35608-2_19`, Rothe 2005 textbook chapters, `10.4086/toc.2015.v011a001`) and `14` remaining older results from the live arXiv query were not downloaded in full.
- Unpublished / non-indexed manuscripts and paywalled papers are outside scope.
