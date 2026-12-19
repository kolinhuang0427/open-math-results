# Gate 2 Novelty Receipt — `godsil-1511.01962-hadamard-qw`

- **Checked UTC:** `2026-12-12T03:04:10Z–03:06:00Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found proving the Godsil–Guo–Myklebust Hadamard graph conjecture (`arXiv:1511.01962v1` / *Electron. J. Combin.* 24(4) #P4.16, 2017, `DOI:10.37236/5982`, `main.tex` L234), i.e., that `S^+(U(X_H)^3)` has the same spectrum (and explicit closed-form `χ_S(t)`, diagonalizable over `ℂ`) for all Hadamard matrices `H` of every order `n = 4m ≥ 4`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1511.01962"`, `"Myklebust"`, `"Hadamard graph"`, `"U^3"`, `"S^+(U"`.
   - Result: **0 relevant hits** (only unrelated PDE `u^3-u`, Gowers `U^3`, and Willmore `u^3` hits).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1511.01962"`, `"Hadamard graph"`, `"quantum walk"`.
   - Result: **0 relevant hits**.
3. **arXiv (`tools/arxiv_fetch.py`):**
   - `all:"Emms" AND all:"Hadamard"` -> 0 results.
   - `all:"Godsil" AND all:"Guo" AND all:"Hadamard"` -> 0 results.
   - Metadata fetched for `2508.05871`, `2501.03683`, `2012.08390`, `1609.09118`, `1801.06209`.
   - **`2501.03683` eprint extracted and grepped** (`main.tex`/`main.bbl`/`ref.bib`): cites `godsil2015` only as background for SRGs / quantum walks; 0 mentions of Hadamard graphs or `S^+(U^3)`.
4. **Citation Tracking (Crossref resolved journal DOI `10.37236/5982`!):**
   - **Semantic Scholar: ALL 7/7 citing works of `10.37236/5982` fetched and screened (2016–2025):**
     1. `2025 | Clique complexes of strongly regular graphs, their eigenvalues, and cohomology groups` (`2508.05871`, Cioabă–Guo–Ji–Mim) — triangle-complex Laplacians & cohomology of SRGs.
     2. `2025 | Multiparticle quantum walks for distinguishing hard graphs` (`2501.03683`, Kasture et al.) — full eprint grepped above; unrelated.
     3. `2021 | The Ihara expression for the generalized weighted zeta function of a finite simple graph` (`10.1016/J.LAA.2021.06.008`) — zeta functions.
     4. `2020 | Switching for small strongly regular graphs` (`2012.08390`, Ihringer) — GM/WQH switching on SRGs.
     5. `2018 | Discrete Quantum Walks on Graphs and Digraphs` (`10.1017/9781009261692`, Godsil–Zhan book) — web check `"Discrete Quantum Walks on Graphs and Digraphs" "Hadamard graph" "U^3" OR "Emms"` returned 0 hits.
     6. `2018 | Phase Measurement of Quantum Walks: Application to Structure Theorem of the Positive Support of the Grover Walk` (`1801.06209`, Konno–Sato–Segawa, *E-JC* 26(2), 2019) — structure theorem for high girth `g > 2(n-1)` (Hadamard graphs have girth 4!).
     7. `2016 | Cycle Spaces of Digraphs` (`1609.09118`, Godsil–Guo) — digraph cycle spaces.
   - **Semantic Scholar: ALL 33/33 citing works of `10.37236/652` (Godsil–Guo 2011) fetched and screened (2011–2026):**
     - Includes `2026 | The spectra of the time evolution matrix of a bipartite walk on a bipartite graph` (`10.1007/s13226-026-01013-6`) and `10.1007/s40509-026-00385-y` (web check returned 0 hits with `"Hadamard"`), `2008.01224` (factoring Grover walks), `1910.12536`, `1708.03222`, `1103.0262` (Jamie Smith, pre-2015), etc. — none prove the Hadamard graph `S^+(U^3)` conjecture.
5. **Web Search (`google_search`, 10 queries across 3 batches):**
   - Covered `1511.01962`, `10.37236/5982`, `Godsil–Guo–Myklebust` (2017–2026), Krystal Guo's research page (`krystalguo.com/research.html`), Ghent 2023 lecture notes (`FGaF2023-complete-lecture-notes.pdf`, §2.1.4 notes only empirical `n = 16, 20, 24`!), `Emms` + `Hadamard`, `1801.06209`, `S+(U^3)`, Hanmeng Zhan's PhD thesis, and `10.1007/s13226-026-01013-6` / `s40509-026-00385-y`.

## Near Misses Reviewed

- **Krystal Guo / Ghent 2023 Lecture Notes (`FGaF2023-complete-lecture-notes.pdf`, §2.1.4):** States empirically *"For `n = 16, 20, 24`, there are multiple Hadamard graphs of order `n`, which are not distinguished by the spectrum [of] the Emms et al matrix"*, with no proof for general `n`.
- **Konno, Sato & Segawa (`arXiv:1801.06209` / *E-JC* 2019):** Structure theorem for `S^+(U^n)` assumes girth `g(G) > 2(n-1)` (so `g > 4` for `n = 3`), which excludes Hadamard graphs (bipartite, girth `4`).

## Uncovered Gaps

- `gh search code "1511.01962"` hit shared HTTP 429 cooldown (`try again in 1552s` at `03:04:13Z` — note GitHub search rate window reset extended). Local watch snapshots (632 files) and live `isitsolved.com` were queried.
- OpenAlex free daily IP budget was exhausted earlier; relied on complete S2 citer lists (`7/7` for `10.37236/5982` + `33/33` for `10.37236/652`).
- Paywalled 2026 Springer papers (`10.1007/s13226-026-01013-6`, `10.1007/s40509-026-00385-y`) and Godsil–Zhan (2018) book full text were not downloaded.
- X/Twitter not directly browsed.
