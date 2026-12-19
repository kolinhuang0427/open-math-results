# Gate 2 Novelty Receipt (`watch2-2`) — `margulies-1311.4066-pfaffian-swap`

- **Checked UTC:** `2026-12-17T18:05:45Z` – `2026-12-17T18:07:00Z`
- **Watcher:** `watch2-2`
- **Verdict:** **PASS (CLEAR — NOVEL)**

## Target & Claimed Result Checked
- **Primary Source:** Susan Margulies and Jason Morton, *"Polynomial-time Solvable #CSP Problems via Algebraic Models and Pfaffian Circuits"*, `arXiv:1311.4066v1` (2013), §4 (`sec_swap`, `thm_cnot12_br`, `ex_const`), §5 (`def_decomp_gcg`), and §6 (Open Question 3).
- **Claimed Resolution (`PROOF.md`):** **NO** finite planar bipartite Pfaffian tensor contraction network fragment under heterogeneous invertible $\mathrm{GL}(2,\mathbb{C})$ basis changes can simulate $\mathrm{SWAP}$ (nor fix the dangling wires of `CNOT12_br` in Theorem 4.4 / Example 4.5 to $\langle 1|$ and $\langle 0|$).

## Gate 2 Checks Executed
1. **Local Watch Snapshots (`tools/novelty_grep.py` across `watch/snapshots/**`, 125 files):**
   - Queried `"1311.4066"`, `"Margulies"`, `"CNOT12_br"`, `"Pfaffian"`: **0 competing hits** (`TR26-337` is graph Pfaffian recognition in `coRP`; `TR26-287` is permanent lower bounds; `openai/math` Barnette / `1337` Johnson & Erdős–Gyárfás / `cslib-frontier` `Pfaffian.lean` / `2612.21942` hyperpfaffians are all unrelated).
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query 1311.4066 Margulies matchgate Pfaffian`):**
   - `1311.4066`: 0 hits; `matchgate`: 0 hits; `Margulies`: only Margulis group conjectures; `Pfaffian`: only unrelated Cooperstein/Jacobi/Schur Q/Smale 4th/4D spacecraft hits.
3. **GitHub Search (`gh search repos` / `gh search issues`):**
   - Queried `"1311.4066"`, `"Pfaffian circuits"`, `"list-colour-mixing"` etc.: **0** matching repos or issues for `1311.4066` / `Pfaffian circuits`.
4. **Web Search (`google_search`):**
   - Queried `"1311.4066" "SWAP" OR "Pfaffian" OR "matchgate"`, `"Margulies" "Morton" "Pfaffian" "SWAP" OR "planar"`, `"Pfaffian" "SWAP" "GL(2" OR "matchgate" "heterogeneous" OR "dangling"`:
   - Near miss verified distinct: Gesmundo–Landsberg–Morton (`arXiv:1510.01541v2`, 2015, *Relaxing Planarity Restrictions on Pfaffian Circuits*) only proved `SWAP` is not in the $\mathrm{SL}(2,\mathbb{C})^4$ orbit closure of a *single* Pfaffian (co)gate and studied orthogonal-complement replacement of one cogate, without proving impossibility for multi-gate/multi-cogate planar bipartite Pfaffian tensor contraction network fragments under heterogeneous $\mathrm{GL}(2,\mathbb{C})$ basis changes.
   - `2025` *ISAAC* (`LIPIcs.ISAAC.2025.50`, Matchgate Signatures Under Variable Permutations) and `2024` *Phys. Rev. Res.* (`Matchgate shadows`, `2D quon language`) are unrelated to `1311.4066` §4/§6 Q3.

## Coverage Gaps
- Semantic Scholar API returned HTTP 429; paywalled articles or unpublished theses not indexed by Google Search, `gh search`, arXiv, ECCC, HexagonMath, Papex, or `isitsolved.com` as of `2026-12-17T18:07Z`.
