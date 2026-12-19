# Gate 2 Novelty Receipt — `lockhart-1605.03564-subgraphdc-npc`

- **Checked UTC:** `2026-12-12T04:05:09Z–04:06:00Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving the complexity of `SingletonSubsetSum`, `SingletonMatrixSubsetSum`, `SubgraphDC`, or `SubsetPPT` from Lockhart & Severini, *"Combinatorial Entanglement"* (`arXiv:1605.03564v1`, May 2016; published in *Linear Algebra and its Applications* 619:264–327, 2021, `DOI:10.1016/j.laa.2021.02.014`, Appendix A L1928–2002).

## Sources & Exact Queries

1. **Journal Version Check (`DOI:10.1016/j.laa.2021.02.014`, *LAA* 619:264–327, Feb 2021):**
   - Confirmed via Crossref + Semantic Scholar (`paperId: 6463306a44574f42a6db3158c16acc9ce9fdfb1f`): same authors & title; S2 abstract retains verbatim: *"propose various computational problems for these objects, whose complexity remains an open problem."*
   - Note: `TARGET.md` should consider noting the published *LAA* 619:264–327 (2021) citation alongside `arXiv:1605.03564v1`.
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1605.03564"`, `"Combinatorial Entanglement"`, `"SubgraphDC"`, `"SingletonSubsetSum"`, `"SingletonMatrixSubsetSum"`, `"SubsetPPT"`, `"Lockhart"`.
   - Result: **0 lines across 0/632 files**.
3. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1605.03564"`, `"combinatorial entanglement"`, `"SubgraphDC"`, `"SubsetPPT"`, `"Lockhart"`, `"Severini"`.
   - Result: **0 hits** (`{}`).
4. **Citation Tracking (`DOI:10.1016/j.laa.2021.02.014` AND `DOI:10.1103/PhysRevA.97.062340`, *PRA* 97 062340, 2018):**
   - **S2 (`10.1016/j.laa.2021.02.014` / `1605.03564`): ALL 4/4 citing works fetched and screened (2017–2026):**
     1. `2609.20698` (Sep 2026, *Multinegativity and single-letter formulas for asymptotic entanglement*) — abstract verified, unrelated (`k`-multinegativity hierarchy).
     2. `2409.07300` (*Quantum* 2025, *Graphical Framework for Non-Gaussian Quantum States*) — abstract verified, unrelated.
     3. `10.1007/s10773-019-04259-5` (*Permutation Symmetric Hypergraph States*) — unrelated.
     4. `1705.00808` (*Zero discord quantum states arising from weighted digraphs*) — abstract verified, unrelated.
   - **S2 (`10.1103/PhysRevA.97.062340`, Lockhart–Gühne–Severini 2018): ALL 12/12 citing works fetched and screened (2017–2026)** (Crossref `cites: 16`) — incl. `2509.07086`, `2402.12966` (abstracts verified, unrelated), `2307.10727`, `2211.03813`, `2209.15267`, `2205.11405`, `2106.03977`, `1809.04202`, `10.1016/j.endm.2017.07.041` (*ENDM* 61:819–825, 2017). None resolves `SubgraphDC` / `SingletonSubsetSum` / `SingletonMatrixSubsetSum` / `SubsetPPT`.
5. **Web Search (`google_search`, 8 queries across 2 batches):**
   - Covered `1605.03564`, `Combinatorial Entanglement`, `SubgraphDC`, `SingletonSubsetSum`, `SingletonMatrixSubsetSum`, `SubsetPPT`, `10.1016/j.laa.2021.02.014`, `10.1103/PhysRevA.97.062340`, `10.1016/j.endm.2017.07.041`, Joshua Lockhart's Google Scholar/homepage, and `grid-labelled graphs` + `NP-complete`/`NP-hard`/`X3C`.

## Near Misses Reviewed

- **Lockhart, Gühne & Severini (*PRA* 97, 062340, 2018 / `arXiv:1705.09261`):** Studies range criterion & graph surgery for separability of grid states; notes *separability* hardness is open and does NOT address Appendix A's `SingletonSubsetSum` / `SingletonMatrixSubsetSum` / `SubgraphDC` / `SubsetPPT`.
- **Hildebrand, Mancini & Severini (*MSCS* 18, 2008):** Proves equivalence of the degree criterion and PPT for normalized graph Laplacians; does NOT consider the subset/subgraph decision problems.

## Uncovered Gaps

- Paywalled full PDF of *LAA* 619:264–327 (2021) was not downloaded (confirmed `cites: 0` Crossref / `4` S2 and matching abstract; `1605.03564v1` has the exact Appendix A statements).
- `gh search code` was in shared HTTP 429 cooldown (`~636s` reset at `03:59:01Z`, clears `~04:10Z`); local watch snapshots (632 files) and live `isitsolved.com` were queried.
- OpenAlex free daily IP quota was exhausted earlier; relied on complete S2 lists (`4/4` on `LAA 2021`, `12/12` on `PRA 2018`).
- X/Twitter not directly browsed.
