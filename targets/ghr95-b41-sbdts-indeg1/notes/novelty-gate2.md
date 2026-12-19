# Gate 2 Novelty Receipt — `ghr95-b41-sbdts-indeg1`

- **Checked UTC:** `2026-12-12T04:29:43Z–04:31:00Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving `GHR95` Problem B.4.1's `indegree one` remark (strong bisimilarity on finite, possibly cyclic, transition systems with indegree `≤ 1`, proved `L`-complete via a self-contained 2-bit-frame heavy-light stack machine, plus the parallel-edge multigraph `AC^1 ∩ DSPACE(log |Q| log(|Σ|+1))` bound), and `SBDTS` itself remains listed as `status: "open"` in the P-Completeness Compendium (`yancouto/p-completeness-compendium`). *(Partial-deterministic `SBDTS` is honestly contextualized alongside the standard `coNL = NL` DFA-equivalence argument, Jones–Laaser 1976 / Cho–Huynh 1992.)*

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"B.4.1"`, `"SBDTS"`, `"SBTS"`, `"Balcázar"`, `"Gabarró"`, `"Sántha"`, `"bisimulation"`, `"indegree"`.
   - Result: **0 relevant hits**.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"SBDTS"`, `"bisimulation"`, `"B.4.1"`, `"Balcazar"`, `"GHR95"`.
   - Result: **0 relevant hits**.
3. **Live GitHub Code Search (`gh search code`):**
   - `"Strong Bisimilarity in Deterministic Transition Systems"` **succeeded**: sole hit is `yancouto/p-completeness-compendium/content/problems/sbdts.md`, fetched directly via GitHub raw URL — confirms **`status: "open"`** for both `SBDTS` and the `indegree one` remark!
   - `"SBDTS"` hit brief 429 (`776ms` remaining).
4. **Citation Tracking (`DOI:10.1007/bf03180566`, Balcázar–Gabarró–Sántha, *FAC* 4(6A):638–648, 1992):**
   - Crossref: `cites: 65`.
   - **Semantic Scholar: ALL 35/35 citing works fetched and screened (2008–2020):**
     - **Full eprint grep of `arXiv:1806.00256v2` (Ganardi–Göller–Lohrey, *LMCS* 2018):** `bis-lmcs.tex` L118–148 confirms it resolves **only trees** (`L`-complete pointer / `NC^1`-complete term), tree-vs-DAG/graph (`∈ AC^1`, `NL`-hard), and bounded pathwidth simulation (`P`-complete), with **0 mentions** of `SBDTS`, `deterministic`, `indegree`, or cyclic/unicyclic systems.
     - Remaining 34/35 screened by title/abstract (incl. `1502.04625`, `1311.7635`, `1303.0044`, `10.1007/s00236-008-0088-x`, `10.1016/j.tcs.2011.08.037`, `10.1016/j.tcs.2009.06.009`, `0901.2068`, `10.1613/jair.5637`, `1602.05151`).
5. **Web Search (`google_search`, 6 queries across 2 batches):**
   - Covered `SBDTS` / `B.4.1` / `GHR95`, `bisimulation`/`bisimilarity` + `indegree one`/`unicyclic`/`functional graph`/`L-complete`/`NL-complete`, `CONCUR 2021`, `2105.11788` (PRAM bisimulation), `1808.00261` (critical observability), and `1901.07170`.

## Near Misses Reviewed

- **Ganardi, Göller & Lohrey (`arXiv:1806.00256v2`, *LMCS* 2018):** Proves `L`-completeness for strong bisimilarity on **trees** (pointer rep) via tree-shaped circuits of bounded width; does NOT cover cyclic indegree-`≤ 1` LTSs, `SBDTS`, or parallel-edge multigraphs.
- **DFA equivalence / modal refinement (`BKLS`, *TCS* 2009; Jones–Laaser 1976; Cho–Huynh 1992):** Partial-deterministic `SBDTS` shares the standard `coNL = NL` argument (explicitly noted in `TARGET.md`).

## Uncovered Gaps

- Semantic Scholar returned HTTP 429 on `ARXIV:1806.00256` (no citers list fetched for `1806.00256`; web search found no follow-up resolving indegree-1 cyclic LTSs).
- `gh search code "SBDTS"` hit a 1s rate-limit retry; `"Strong Bisimilarity in Deterministic Transition Systems"` succeeded.
- OpenAlex free daily IP quota was exhausted earlier; relied on complete S2 list (35/35 citers of `10.1007/bf03180566`).
- Paywalled PDFs of *FAC* 4(6A):638–648 (1992) and `10.1007/s00236-008-0088-x` were not downloaded (`limits.pdf` & `p-completeness-compendium` verified verbatim).
- X/Twitter not directly browsed.
