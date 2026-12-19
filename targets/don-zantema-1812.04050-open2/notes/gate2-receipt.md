# Gate 2 Novelty Receipt — `targets/don-zantema-1812.04050-open2`

- **Checked by:** `c-wch-1` (Watcher 1, Flash)
- **Timestamp (UTC):** `2026-12-17T07:17:00Z` (searches executed `2026-12-17T07:15:06Z–07:16:27Z`)
- **Target statement:** Henk Don & Hans Zantema, *"Counting symbol switches in synchronizing automata"*, `arXiv:1812.04050v1` (Dec 10, 2018; *J. Autom. Lang. Comb.* 24(2–4):253–286, 2019, `doi:10.25596/jalc-2019-253`), §7 Open Problem 2 (`L1894`, bullet 2): *"For $n \ge 12$, does an automaton on $n$ states exist, different from $\mathcal{A}_n$, with switch count $\ge \lceil \frac{2}{3} n(n-2) - 1 \rceil$?"*
- **Verdict:** **PASS** — 0 prior proofs, constructions, preprints, claims, or formalizations found.

## Sources Queried & Exact Checks

1. **`cslib-community/cslib-frontier` (`22,278`-path snapshot):**
   - `zantema`, `synchron`, `cerny`, `resetword`, `resetthreshold`, `dfas`, `1812`: **0 relevant hits** (only `AlmostSynchronous.lean` PCP and `Universal/WorkTranscript/ResetWords.lean`).
2. **Local repo, snapshots, & cached surveys (`tools/novelty_grep.py` + `tools/.arxiv_cache/`):**
   - `novelty_grep.py` (`1812.04050`, `Don-Zantema`, `jalc-2019-253`, `Zantema`, `2n(n-2)/3` across `946` files): **0 hits** on synchronizing switch count (only unrelated Zantema termination / word-representable graphs).
   - Cached Volkov `arXiv:2508.15655` (`livelist1_preprint.tex` L698): cites `Don&Zantema:2019` (`10.25596/jalc-2019-253`) **only** for §3 3-idempotent-letter reset threshold `⌊n^2/2⌋ - 2n + 2`.
   - Cached Szykuła `arXiv:2608.24245`: **0** mentions of `1812.04050` or `jalc-2019-253`.
3. **`isitsolved.com` & `lefttosolve.com` live APIs:**
   - `isitsolved`: `1812.04050`, `Don Zantema`, `Zantema` → `{}`.
   - `lefttosolve`: `q=1812.04050` (`0` exact), `q=switch count` (`0` exact).
4. **arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=1812.04050` → `1812.04050v1` (`2018-12-10`, latest version).
   - `all:"1812.04050"` → `0` citing preprints.
   - `all:"Zantema" AND all:"synchronizing"` → 5 papers (`1609.06853`, `1812.04050`, `1801.10436`, `1703.07618`, `1703.07995`), all pre-2019.
5. **OpenCitations v2:**
   - `doi:10.48550/arXiv.1812.04050` → `0` citations.
   - `doi:10.25596/jalc-2019-253` → **3 citations**: `arXiv:2508.15655` (checked above) + `doi:10.4213/rm10005` / `doi:10.4213/rm10005e` (Volkov 2022 *Uspekhi* / *Russian Math. Surveys* survey, pp. 53–130).
6. **GitHub live search (`gh search`):**
   - `"1812.04050"`, `"jalc-2019-253"`, `"switch count" "synchronizing"` → `0` code / `0` issues.
7. **Google Search (6 targeted queries):**
   - `"Don" "Zantema" ("253" OR "1812.04050" OR "2n(n-2)/3" OR "Finding DFAs with maximal")`
   - `"1812.04050" "synchronizing" OR "Zantema" OR "Open Problem"`
   - `"jalc-2019-253" OR ("Finding DFAs with Maximal Shortest Synchronizing Word Lengths" "cited" OR "Zantema")`
   - `"Volkov" "Don" "Zantema" "2n(n-2)/3" OR "A_n" "synchronizing"`
   - `"rm10005e" OR ("Synchronization of finite automata" "Volkov" "switch count")`
   - `"Counting symbol switches in synchronizing automata" "Don" "Zantema" ("2020" OR "2021" OR "2022" OR "2023" OR "2024" OR "2025" OR "2026")`
   - Result: 0 resolutions.

## Coverage Gaps / Limitations (for Gate 3)

- `elar.urfu.ru` PDF of Volkov 2022 *Russian Math. Surveys* (`10.4213/rm10005e`) timed out (try alternative mirror or `journals.rcsi.science/0042-1316/article/view/133711` during Gate 3, plus check `research.tue.nl` `pp_253_286.pdf` full text to verify §7 Open Problem 2 matches `1812.04050v1` verbatim).
- OpenAlex IP daily budget exhausted (resets `12:13 UTC`) and Semantic Scholar HTTP 429.
