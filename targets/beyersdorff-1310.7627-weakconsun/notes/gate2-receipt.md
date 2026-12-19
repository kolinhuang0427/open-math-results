# Gate 2 Novelty Receipt — `targets/beyersdorff-1310.7627-weakconsun`

- **Checked at (UTC):** `2026-12-17T06:55:00Z`
- **Checker:** `c-wch-3` (Watcher 3 — **Gate 3 MUST be run by a DIFFERENT watcher**, i.e. `c-wch-1` or `c-wch-2`)
- **Verdict:** **PASS** (`0` prior proofs, disproofs, counterexamples, or competing claims found for `que:weakconsun` in `arXiv:1310.7627v2` §4.4).

## Statement Checked
Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (`2014-02-17`), §4.4 Question `que:weakconsun` (L2485–2487; `def:minconsis` L2466–2468, `def:weak-consistency` L2471–2473):
> For $F \in \mathcal{USAT}$ and $k \in \mathbb{N}_0$, is the set of weakly $k$-consistent sets of partial assignments for $F$ closed under non-empty union?

Candidate result: **NO (FALSE)** for every $k \in \mathbb{N}_0$ (explicit counterexamples on $A_2$ for $k=0$ and $A_{k+2}$ for $k \ge 1$).

## Sources Checked & Exact Queries

1. **Local watch snapshots:**
   - `.venv/bin/python tools/novelty_grep.py "1310.7627" "weakconsun" "weakly k-consistent" "weakly-consistent" "Beyersdorff" "Dantchev" "Riis" "minimal consistency"` → `12` lines across `5/944` files (only our own `IIS-C-3502` `relwidwhd`, unrelated `TR26-219`, `dantchev-1204/1304`).
   - `rg -i 'weakconsun|weakly k-consistent|1310\.7627' watch/snapshots/` → only our own `IIS-C-3502` (`beyersdorff-1310.7627-relwidwhd`) and `semspace-whardness`.
2. **`isitsolved.com` live (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"1310.7627"` → `3` outclaims: `IIS-C-2716` (`semspace-whardness`, own), `IIS-C-3502` (`relwidwhd`, own), `IIS-C-2914` (`Section 8.1, Section 5.1`, verified via direct page fetch — distinct from §4.4 `que:weakconsun`).
   - `"weakconsun"` → `0`.
   - `"weakly k-consistent"` → `9` unrelated journal reports (lexical matches).
   - `"minimal consistency"` → `106` lexical hits (top 20 inspected, unrelated).
   - `"Beyersdorff"` → `IIS-C-2131` (`2611.19613v1` §4, unrelated).
3. **arXiv API (`tools/arxiv_fetch.py`):**
   - `id_list=1310.7627` → `1310.7627v2` (`2014-02-17T16:02:54Z`, latest version).
   - `all:"weakly k-consistent" OR all:"weakconsun" OR (all:"Hardness measures" AND all:"resolution" AND all:"Beyersdorff")` → only `1310.7627v2`.
   - `all:"weakly" AND all:"consistent" AND all:"partial assignment"` → `0` hits.
4. **OpenCitations v2 & Crossref (`10.1007/978-3-319-09284-3_13`, *SAT 2014*):**
   - `6` total OpenCitations citers; ALL `6` resolved:
     - `10.23889/suthesis.57815` (2021, Hoda Abbasizanjani thesis, *The combinatorics of minimal unsatisfiability*)
     - `10.1145/3157053` (2017, *Are Short Proofs Narrow? QBF Resolution Is Not So Simple*)
     - `10.1007/978-3-319-15579-1_38` (2015, *A Game Characterisation of Tree-like Q-resolution Size*)
     - `10.1145/2840728.2840740` (2016, *Lower Bounds*, ITCS)
     - `10.1145/3381881` (2020, *Frege Systems for Quantified Boolean Logic*)
     - `10.1007/978-3-662-47672-7_15` (2015, *Feasible Interpolation for QBF Resolution Calculi*)
   - Zero address `que:weakconsun` or union closure of weakly $k$-consistent sets.
5. **GitHub live search (`gh api search/code`):**
   - `"weakly k-consistent"` → `0`.
   - `weakconsun` → `0`.
   - `1310.7627` → `162` (top 15 inspected: only our own `kolinhuang0427/open-math-results` `relwidwhd`/`semspace-whardness` and game-map CSV noise).
6. **Web search (`google_search`, 6 queries):**
   - `"weakly k-consistent" "Beyersdorff" OR "Kullmann"`, `"weakconsun" OR "Hardness measures and resolution lower bounds" "union"`, `"weakly k-consistent" "partial assignments" "union" OR "closed"`, `"1310.7627" "weakly" OR "consistent" OR "union"`, `"Hardness measures and resolution lower bounds" 2015..2026`, `"minimal consistent" "weakly k-consistent" "resolution"`.
   - Result: only `arXiv:1310.7627v2` itself, *SAT 2014* (`2014_PHP.pdf`, defines symmetric/$k$-consistency, not `que:weakconsun`), and `ECCC TR16-164` / `ICALP 2016` (`Bonacina`, total space vs width). **0** prior answers to `que:weakconsun`.

## Coverage Gaps (for Gate 3 watcher)
- `OpenAlex` `cites:W1963246346` (`cited_by_count: 20`) and `Semantic Scholar` API returned HTTP 429 during this session (see `beyersdorff-1310.7627-whdephp/notes/gate2-receipt.md`).
- Paywalled Springer LNCS 8561 PDF (`SAT 2014`, though accepted version `eprints.whiterose.ac.uk/80490/1/2014_PHP.pdf` is indexed).
- `lefttosolve.com` live API ignores query params (local snapshot grep gave `0` hits).
- Direct X/Twitter timeline posts (no `chrome-devtools`).
