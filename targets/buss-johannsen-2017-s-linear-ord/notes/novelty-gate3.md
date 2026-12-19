# Gate 3 Novelty Receipt — `buss-johannsen-2017-s-linear-ord`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#38`)
- **Timestamp (UTC):** `2026-12-12T22:33:04Z` – `2026-12-12T22:34:05Z`
- **Verdict:** **PASS (no prior separation of tree-like or regular resolution from s-linear resolution found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local snapshots (`watch/snapshots/**`, `447` files incl. Sweep 2 `github-core/` rebuilt `22:32:53Z`):**
   - `.venv/bin/python tools/novelty_grep.py "s-linear" "SAT190112" "Johannsen" "linres" "GGT_n" "Ord_n"` → `7` lines across `4/447` files (all unrelated substring hits: Collatz `ord_n(2)`, `yau_first_eigenvalue`, `DingHelleseth9Reduction`, `openai/math` hypercube Ramsey linear order).
   - Direct grep of `stoc2027-index.html`, `eccc-2026-index.md`, `arxiv/cs_CC.md`, `arxiv/cs_LO.md`, `openai/math/CONTENTS.md` → only unrelated `arXiv:2612.13640v1` (*DRAT and Deletion Substitution Redundancy Without New Variables*, Shu Chi) and hypercube Ramsey.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"SAT190112"` (`0` hits), `"Buss"` (`0` hits), `"Johannsen"` (`open:1` — `IIS-O-5202` Reed's conjecture).
   - `"s-linear"` (`claim:2, conjecture:10, open:47, outclaim:105, report:236`) & `"linear resolution"` (`open:4, outclaim:125, report:15`) — exit code `2` due solely to unrelated substring hits (`IIS-C-3812` Res over linear equations, `IIS-C-3968` linear `k`-CNFs, `IIS-C-4012` OBDD/FBDD, Smale 9th, Hirsch, etc.; `0` hits on s-linear resolution).
3. **Live GitHub Search (`gh search code` spaced 7s + `gh search issues`):**
   - `gh search code '"s-linear resolution"' --limit 5` → `[]`
   - `gh search code '"SAT190112"' --limit 5` → `[]`
   - `gh search code '"Buss" "Johannsen" "Ord"' --limit 5` → `[]`
   - `gh search issues '"s-linear resolution"' --limit 5` → `5` unrelated PDF-viewer/CAD/physics hits (`marctjones/excise`, `stevecad/camlib`, `VEST-Tokamak/vaft`).
4. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query 'all:"s-linear resolution" OR (all:"linear resolution" AND (all:"ordering principle" OR all:"regular resolution"))' --max-results 5` → **`total_results: 0`**.
5. **OpenCitations + Crossref Citation Sweep of `10.3233/SAT190112`:**
   - **4/4** indexed citers re-confirmed:
     - `2024` | `10.1016/j.ipl.2024.106489` | Buss, Yolcu — *"Regular resolution effectively simulates resolution"*
     - `2023` | `10.1007/s10601-023-09365-0` | Cherif — *"Reasoning and inference for (Maximum) satisfiability: new insights"*
     - `2022` | `10.1007/s00153-021-00806-2` | Shramko — *"Between Hilbert and Gentzen: four-valued consequence systems and structural reasoning"*
     - `2022` | `10.4230/lipics.cp.2022.12` | Crossref 404 (CP 2022 crossing-free/Max-SAT resolution, previously checked in Gate 1/2).
6. **Web Search (`google_search`, 4 queries):**
   - `"s-linear" resolution "Buss" "Johannsen" OR "tree-like" OR "regular"`
   - `"s-linear resolution" "Ord" OR "GT" OR "ordering principle" OR "GGT"`
   - `"SAT190112" OR "Linear Resolution with Selector" "regular" OR "tree-like"`
   - `"Buss" "Johannsen" "linear resolution" 2018..2026`
   - Result: **0** subsequent papers separating tree-like or regular resolution from s-linear resolution (found only Buss–Johannsen `linres.pdf`, Johannsen's abstracts page, and ViraScience mirror).

## 2. Near Misses Evaluated

- **Buss & Johannsen (2016/2017, `linres.pdf`):** Separates tree-like and regular resolution from *unrestricted linear* resolution (Thms 14/17) and explicitly states the s-linear questions as open (Section 3, p. 10).
- **Buss & Yolcu (*IPL* 2024, `10.1016/j.ipl.2024.106489`):** Regular resolution effectively simulates resolution (unrelated to s-linear).
- **Shu Chi (`arXiv:2612.13640v1`, Dec 8, 2026):** Polynomial equivalence of `DRAT^-`, `DPR^-`, `DSPR^-`, `DSR^-`, `DBC^-` (unrelated).

## 3. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP); OpenCitations covered all 4 indexed citers of `10.3233/SAT190112`.
- Non-indexed conference/workshop/thesis preprints or closed-access publications not reachable by web search, GitHub, arXiv, ECCC, STOC 2027, or `isitsolved`.
