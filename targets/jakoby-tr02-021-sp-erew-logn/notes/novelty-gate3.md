# Gate 3 Final Novelty Receipt — `jakoby-tr02-021-sp-erew-logn`

- **Checked UTC:** `2026-12-12T00:38:00Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior deterministic `O(log(n+m))`-time, `O(n+m)`-processor, `O(n+m)`-space EREW PRAM algorithms for directed two-terminal SP recognition/decomposition across all checked sources)
- **Exact Statement:** Andreas Jakoby, Maciej Liśkiewicz & Rüdiger Reischuk (`ECCC TR02-021`, submitted `2002-04-11`, §9 p. 27; *J. Algorithms* 60(2):85–114, 2006, `doi:10.1016/j.jalgor.2004.06.010`): deterministic EREW PRAM recognizing directed two-terminal series-parallel graphs (Def. 1) and constructing a binary SP-tree in $O(\log(n+m))$ time, $O(n+m)$ processors, $O(n+m)$ space ($O(\log n)$ time, $O(n)$ processors for simple SP graphs).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files across `watch/snapshots/` incl. Sweep 282 `github/` and `watch-3` Sweep 2 `discovered/`):**
   - Terms: `"TR02-021" "jalgor.2004.06.010" "Jakoby" "series-parallel" "EREW" "Eppstein" "open ear decomposition" "CHL01"` -> `8` lines across `4/451` files (all unrelated: `abs0luty/p-vs-np`, `trureturing` `SphereWedge`, Merino–Welsh counterexample, sibling `salamon-0904.4512-series-parallel-slowdown`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR02-021" "Jakoby" "series-parallel" "EREW"` -> `TR02-021`/`Jakoby`/`EREW` empty `{}`; `series-parallel` returns only unrelated open/report entries (`IIS-O-5013`, `5049`, `5037`, `5237`, `5208`, etc.). **0 collisions.**
3. **ECCC Live Primary Page & 2026 Index:**
   - `https://eccc.weizmann.ac.il/report/2002/021/`: confirmed unchanged (`11th April 2002`, no revisions).
   - `watch/snapshots/eccc/*` (369 reports through `TR26-370`): regex `jakoby|tr02-021|series-parallel|erew|pram` -> `1` unrelated hit (`TR26-270`). **0 collisions.**
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'all:"series-parallel" AND (all:EREW OR all:PRAM)'` -> `1` result (`arXiv:1410.4395v1`, Eikel–Scheideler–Setzer 2014, which explicitly cites $O(\log|E|\log^*|E|)$ time on an EREW PRAM with $O(|E|)$ processors). **0 collisions.**
5. **Citation Tracking (live Crossref / OpenCitations / OpenAlex):**
   - **`JLR06` (`doi:10.1016/j.jalgor.2004.06.010`):** `CR=14`, `OC=14`, `OA=19` (`W1535347174`, **18/19 fetched**): checked all 18 titles/years (`2021` integral generalized flows, `2020` cross-SP digraphs, `2020` `#2SAT`, `2017/2018` serial-parallel width, `2015` cactus/block, `2007–2012` logspace/surface-embedded reachability, etc.). **0 collisions.**
   - **`Epp92` (`W2054260295`):** `default.search:EREW` (**8/8 fetched**): `BF96`/`BF01` ($O(\log|E|\log^*|E|)$), `1410.4395` (2014), `ipps.1993` min-cost flow, 1998 scheduling, 2006 logspace SP shortest paths, 2021 binary fork-join. **0 collisions.**
   - **`BF96` (`W2104397737`):** `default.search:EREW` (**6/6 fetched**) and `publication_year:2015-2026` (**19/19 fetched**): checked all titles. **0 collisions.**
   - **`CHL01` erratum search:** OpenAlex search `Chong Han Lam spanning tree erratum` returned only unrelated biology hits (consistent with Gate 2 confirmation that `CHL01` *J. ACM* 2001 has no errata).
6. **Live GitHub Search (`gh search`):**
   - `code '"TR02-021"'`, `code '"series-parallel" "EREW" "O(log"'`, `repos '"series-parallel" "EREW" OR "PRAM"'` -> `0` hits.
7. **Web Search (`google_search`, 4 queries):**
   - `"series-parallel" "EREW" "O(log n)" OR "O(log m)" recognition OR decomposition`
   - `"parallel recognition" "series-parallel" "EREW"`
   - `"open ear decomposition" "EREW" "O(log n)" "processors"`
   - `"Bodlaender" "de Fluiter" "series parallel" "EREW"`
   - Result: **0 prior $O(\log(n+m))$-time, $O(n+m)$-processor EREW algorithms** (prior best remain Eppstein 1992 $O(\log^2 n)$ EREW / $O(\log n)$ CRCW, and Bodlaender–de Fluiter 1996/2001 $O(\log|E|\log^*|E|)$ EREW / $O(\log|E|)$ CRCW).

## Uncovered Gaps

- `1` of `19` OpenAlex citers of `JLR06` (`W1535347174`) and `13` of `40` returned entries of `Epp92 2018–2026` truncated only in stdout (filtered `EREW` pass got `8/8`).
- Full body text of non-OA paywalled papers (e.g., `10.1007/s004530010070` *Algorithmica* 2001, `10.1137/s0097539795289859` *SICOMP* 1998) was not downloaded in full (abstracts verified via Google snippets: $O(\log n \log^* n)$ EREW).
- Note `AUDIT.md` §3's 5 minor precision/editorial notes (e.g., draft `"Wait:"` prose, Prim 6/7 details).
