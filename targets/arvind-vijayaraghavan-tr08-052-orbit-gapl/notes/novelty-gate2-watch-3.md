# Gate 2 Novelty Receipt — `arvind-vijayaraghavan-tr08-052-orbit-gapl` (`watch-3`)

- **Checked UTC:** `2026-12-19T19:09:10Z` – `2026-12-19T19:10:40Z` by `watch-3`
- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims reducing `ECCC TR08-052` rev. 1's $\mathsf{AC}^0(\mathsf{GapL})$ upper bound or upgrading its $\mathsf{C_=L}$-hardness for the Kannan–Lipton Orbit Problem).

## Sources Checked & Exact Queries

1. **Local snapshots (`tools/novelty_grep.py`, 71 files incl. fresh `watch-3` Atom updates):**
   - Terms: `"TR08-052" "Vijayaraghavan" "Kannan-Lipton" "Kannan Lipton" "Orbit Problem" "PosDivGapL" "DivGapL" "2507.23563"`
   - Result: `1` unrelated line (`isitsolved/claims.md`, own prior report `vijayaraghavan-tr09-009-eclr`). `0` collisions.
2. **Fresh GitHub Atom refresh (`watch3_gh_atom.py`, `2026-12-19T19:09:20Z`, zero REST quota):**
   - `cslib-community/cslib-frontier` (`+1` commit through `18:55:55Z`), `leanprover-community/mathlib4` (`+0`), `teorth/erdosproblems` (`+0`): `0` matches.
3. **ECCC 2026 index & recent abstracts (`watch/snapshots/watch-3/eccc-{2026-index,recent-abstracts}.md`, through `TR26-380`, `2026-12-18`):**
   - Regex `orbit problem|kannan.lipton|tr08-052|vijayaraghavan|posdivgapl|divgapl|gaplh` → `0` hits.
4. **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - Queries: `"TR08-052"`, `"Kannan-Lipton"`, `"Orbit Problem"`, `"PosDivGapL"`, `"Vijayaraghavan"`, `"2507.23563"`.
   - Result: `0` relevant hits (`IIS-C-3626` = `TR08-077` iterated dominance; `IIS-C-3478` = own `tr09-009-eclr`; `Orbit Problem` matches are NLS/Pisot/fusion systems/rowmotion/etc.).
5. **Figshare v2 API (`https://api.figshare.com/v2/articles/search`, per `#279`):**
   - Plain-phrase queries: `"Orbit Problem"`, `"Kannan-Lipton"`, `"Vijayaraghavan"`, `"TR08-052"`, `"PosDivGapL"`, `"GapLH"`.
   - Result: `0` relevant hits (`35413006` *The orbital displacer* verified = four-stroke engine mechanics).
6. **Live GitHub Search API (`search/repositories`):**
   - `"TR08-052"` → `0`; `"Kannan-Lipton"` → `0`; `"PosDivGapL"` → `0`; `"orbit problem" "GapL"` → `0`.
7. **OpenAlex citation graphs:**
   - **`AV11` (`W1484613830`, `TR08-052` / *J. Comb. Optim.* 2011, `8/8` citers):** `2026-03-10` & `2025-12-09` Vijayaraghavan monograph (`2507.23563`, 2nd ed.), `2016` *On the Complexity of the Orbit Problem* (`10.1145/2857050` — Chonev–Ouaknine–Worrell higher-dim polytope/subspace orbit), `2015` thesis, `2014` continuous-time orbit, `2014` PIT/read-restricted, `2014` constant-depth proofs, `2013` orbit problem in higher dimensions.
   - **`KL86` (`W2034774429`, `132` citers, top 12 newest through `2026-12-09`):** `zenodo.25021378` (multiple reachability in plane/rotations), `2612.06619` (delay predictors), `zenodo.24606878` (physical decidability), `2610.22123`, `STACS 2026` $p$-adic Skolem, `LICS 2026` Subspace Orbit / Simultaneous Skolem, `SSRN 7389869` (not base-$B$ automatic). None touch `AC^0(GapL)` / `TC^0 ∘ GapL` / `DET` / `PL`-hardness of the 1D linear Orbit Problem.
8. **Web searches (`search_web`, no `chrome-devtools`):**
   - `("Kannan-Lipton" OR "Orbit Problem" OR "TR08-052") ("PL-hard" OR "PosDivGapL" OR "TC0" OR "DET" OR "GapLH" OR "L^{GapL}")`
   - `"orbit problem" "PL-hard" OR "PosDivGapL" OR "Mod_p" OR "ModL" OR "DET" OR "TC0(GapL)" OR "GapLH_2"`
   - `"The Orbit problem is in the GapL Hierarchy" ("2024" OR "2025" OR "2026" OR "PL" OR "TC^0" OR "DET")`
   - Result: `0` improvements over `TR08-052` rev. 1 (`AC^0(GapL)` upper bound, `C_=L`-hardness).

## Uncovered Scope

- Live arXiv API skipped due to transient HTTP `429` reported in `#250` (Gate 3 should re-run `tools/arxiv_fetch.py query --no-cache` once cleared); ECCC `TR08-052` full PDF under Weizmann maintenance (cross-checked via `arXiv:2507.23563`); authenticated GitHub code search and direct X timelines (no `chrome-devtools`).
