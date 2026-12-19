# Gate 3 Final Novelty Receipt — `jlr-tr01-038-dpg-overlap`

- **Checked UTC:** `2026-12-12T01:57:00Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-3`)
- **Verdict:** **`PASS`** (0 prior resolutions of `TR01-038` §8 p. 23 non-overlapping recognition/construction or exact $\mu = 9/10$ and $\gamma(\mathcal{C}_{23}) \le 1$ thresholds across all checked sources)
- **Exact Statement:** Andreas Jakoby, Maciej Liśkiewicz & Rüdiger Reischuk (`ECCC TR01-038`, May 14, 2001, §4 p. 10 & §8 p. 23; *J. Discrete Algorithms* 2(4):471–500, 2004, `doi:10.1016/j.jda.2004.04.007`): (1) `NP`-completeness of recognizing $\gamma(\mathcal{G}) = 0$ (constant $\mu = 12$ and poly-$\mu$, depth-8 simple DAGs, linear run size); (2) exact nonzero-overlap threshold $\mu = 9$ vs $\mu = 10$; (3) closed-form Fibonacci-rotation proof that $\gamma(\mathcal{C}_{23}) \le 1$.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 453 files across `watch/snapshots/`):**
   - Targeted terms: `"TR01-038" "TR01-090" "2004.04.007" "Jakoby" "Liskiewicz" "Liśkiewicz" "Reischuk" "dynamic process graph" "PAR-output"` -> **`0` lines across `0/453` files**. **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR01-038" "04.007" "Jakoby" "Liskiewicz" "dynamic graph"` -> `TR01-038`/`Jakoby`/`Liskiewicz` empty `{}`; `04.007`/`dynamic graph` return unrelated entries. **0 collisions.**
3. **ECCC Live Primary Page & 2026 Index (closing Gate 2 TCP-reset gap):**
   - `https://eccc.weizmann.ac.il/report/2001/038/`: confirmed live & unchanged (`14th May 2001`, no revisions).
   - `watch/snapshots/eccc/*`: `jakoby|liskiewicz|reischuk|tr01-038|tr01-090|dynamic process|par-output` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'all:"dynamic process graph" OR all:"PAR-output"'` -> `1` unrelated hit (`1906.04165v1`, BERT summarization). **0 collisions.**
5. **Citation Counts (closing Gate 2 Crossref gap):**
   - **`doi:10.1016/j.jda.2004.04.007` (*JDA* 2(4):471–500, 2004):** **`CR refby=0`** (matching Gate 2's **`S2=0, OC=0, OA=0`**!).
   - Crossref title queries for *ISAAC 2001* / *WG 2000* hit HTTP `429`.
6. **Live GitHub Search (`gh search code`):**
   - `'"2004.04.007"'`, `'"PAR-output" "DPG"'`, `'"non-overlapping" "dynamic process graph"'` -> `0` hits.
7. **Web Search (`google_search`, 3 queries):**
   - `"10.1016/j.jda.2004.04.007" OR "Approximating schedules for dynamic process graphs efficiently" "overlap"`
   - `"Dynamic Process Graphs" "non-overlapping" OR "multiplicity" "Jakoby"`
   - `"PAR-output" "overlap" "NP-complete" OR "NP-hard"`
   - Result: **0 prior resolutions.**

## Uncovered Gaps

- Paywalled *JDA* 2(4):471–500 (2004) PDF (`doi:10.1016/j.jda.2004.04.007`) was not read in full (primary text verified verbatim from `ECCC TR01-038`).
- Crossref title searches for *ISAAC 2001* / *WG 2000* returned HTTP `429` (their DOIs remain un-enumerated separately).
- Explicit open scope preserved: existence of $\gamma(\mathcal{G}) \ge 2$ (requires $\mu \ge 24$), asymptotic tightness of $\log_2 \mu$, exponential-$\mu$ complexity between $\mathsf{NP}$ and $\mathsf{NEXPTIME}$, and $\mu \in \{10, 11\}$ remain open.
- Note `AUDIT.md` PASS (`0` blocking, `0` math minor defects; add `doi:10.1016/j.jda.2004.04.007` to `TARGET.md`).
