# Gate 2 Novelty Receipt — `targets/buss-johannsen-2017-s-linear-ord`

- **Checked UTC:** `2026-12-12T22:20Z` – `2026-12-12T22:21Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing resolution of Buss & Johannsen (2016/2017, `DOI:10.3233/SAT190112`, §3 p. 10) Q1 (*"Does tree-like resolution simulate s-linear resolution?"*) or Q2 (*"Does regular resolution simulate s-linear resolution?"*) found across any checked source.

## Sources & Exact Queries

1. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 5 --max-total 40` across all `watch/snapshots/**`, incl. `github-core/`, `discovered/`, `isitsolved/`, `eccc/`, `hexagonmath/`, `arxiv/`, `papex/`, `lefttosolve/`, `formal/`, `citations/`):**
   - Terms: `"s-linear"`, `"Buss-Johannsen"`, `"Johannsen"`, `"SAT190112"`, `"10.3233/SAT190112"`, `"10.3233/sat190112"`, `"linear resolution"`, `"Ord_n"`, `"GGT_n"`, `"GT'"`, `"ordering principle"`, `"strictly linear"` -> `10` lines across `6/446` files; **0 hits on s-linear resolution**.
   - **Near-miss checked:** `watch/snapshots/hexagonmath/hexagonmath-index.md:1230` (`2612.00196`, Dave Goel, *Expanded Version of "Proof-Hierarchy Separations, Width Lifting, and Integer Coefficient Cliffs"*) -> fetched full abstract via `https://hexagonmath.org/api/v1/works/2612.00196`: concerns tree-like real linear resolution $w\text{-}\mathrm{Res}(\mathrm{lin}_{\mathbb{R}})$, orthogonal to s-linear propositional resolution.
2. **STOC 2027 index (`watch/snapshots/discovered/stoc2027-index.html`):**
   - `grep -iE "linear resolution|s-linear|johannsen|ordering principle|regular resolution"` -> `0` hits.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - `"SAT190112"`: `counts={}`.
   - `"Johannsen"`: 1 unrelated open hit (`IIS-O-5202`, Reed's $\omega, \Delta, \chi$ conjecture).
   - `"s-linear"`, `"linear resolution"`, `"Ord_n"`: unrelated hits (`strongly polynomial linear programming`, `Res(lin)`, `Erdős 70`, `rh-lean-roadmap`). Notice `s-linear` matched hyphenated words like `is-linear` / `linear`. Zero proof-complexity s-linear resolution hits.
4. **Live GitHub (`gh search code` & `gh search repos`):**
   - `gh search code '"s-linear resolution"'`: `0` hits.
   - `gh search code '"guarded ordering"'`: `0` hits.
   - `gh search code '"Buss" "Johannsen" "linear resolution"'`: `0` hits.
   - `gh search repos "s-linear resolution"`: `0` hits.
   - `gh search code "SAT190112"`: `2` hits in `Hawkar-usls/TOPA` (`config/spider_pattern_sets/janus-c023-gt-robustness-current-needs-v1.json` and `research/mathematics/p-vs-np/SPIDER-SILK/dossiers/SPIDER-N58-BOUND-DESTRUCTION-DOSSIER-v1.json`) — both inspected via `gh api`: bibliography entries referencing Buss & Johannsen (2016) itself, no resolution of Q1/Q2.
5. **Live arXiv (`tools/arxiv_fetch.py query`):**
   - `'all:"s-linear" AND (all:"resolution" OR all:"subsumption")'`: `total_results=2` (unrelated RWKV-7 CrossWKV paper `2504.14260v1`, etc.).
   - `'cat:cs.LO AND all:"ordering principle" AND all:"resolution"'`: `total_results=0`.
6. **Citations:**
   - **OpenCitations** (`https://opencitations.net/index/api/v1/citations/10.3233/sat190112`): same **4** citing DOIs (`10.1007/s10601-023-09365-0`, `10.4230/lipics.cp.2022.12`, `10.1007/s00153-021-00806-2`, `10.1016/j.ipl.2024.106489`), all previously cleared in Gate 1.
   - **OpenAlex** (`filter=cites:W2775125908`): HTTP 429 daily free budget exhausted (`retryAfter: 5956s`).
7. **Live Web Search (`google_search`, 8 queries):**
   - `"s-linear" resolution "regular" OR "tree-like" "Buss" OR "Johannsen"`
   - `"SAT190112" OR "10.3233/SAT190112" OR "Linear Resolution with" "Johannsen" "s-linear"`
   - `"s-linear resolution" ("ordering principle" OR "GT" OR "GGT" OR "Ord_n" OR "pebbling" OR "exponential separation")`
   - `"s-linear resolution" 2018..2026`
   - `"s-linear" ("Loveland" OR "subsumption condition") "resolution" ("regular" OR "tree-like" OR "GT" OR "ordering")`
   - `"model elimination" ("ordering principle" OR "guarded ordering" OR "regular resolution" OR "tree-like resolution") "exponential"`
   - `"cites:W2775125908" OR "On Linear Resolution" "Buss" "Johannsen" "citing" OR "cited by"`
   - `"SL-resolution" OR "ancestor resolution" ("regular resolution" OR "guarded ordering" OR "ordering principle")`
   - Result: only original Buss–Johannsen `linres.pdf` (LMU/UCSD), DBLP/ViraScience metadata, Kowalski–Kuehner 1971 / Loveland 1970, and Bonet–Buss–Johannsen / Beckmann–Johannsen / SAT 2020 lifting papers (none resolving s-linear vs tree-like or regular).

## Uncovered Scope

- OpenAlex (`W2775125908`) and Semantic Scholar APIs returned HTTP 429 (rate-limit / daily budget exhausted).
- Paywalled / unindexed literature (e.g., behind Springer/Elsevier/ACM without arXiv/DOI citation indexing) and private repos.
- Older SL-resolution / model-elimination literature predating Buss–Johannsen (1970s–2015) not indexed by the exact queries above (note: Buss & Johannsen 2016/2017 themselves state Q1 and Q2 open, referencing Loveland 1970 `[20]` and Zamov–Sharonov 1969 `[31]`, and Bonet–Galesi 2001 had only a flawed earlier claim for general linear resolution).
