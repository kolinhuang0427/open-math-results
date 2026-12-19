# Gate 3 Final Novelty Receipt — `bkm-tr12-090-autoint2-const-alpha`

- **Checked UTC:** `2026-12-12T01:54:15Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior resolutions of constant-alphabet `AutoInt_2(X)` across cyclic/abelian/commutative/finite-prime/aperiodic-commutative pseudovarieties across all checked sources)
- **Exact Statement:** Blondin, Krebs & McKenzie (`ECCC TR12-090` §5 p. 20; *CSR 2012* `doi:10.1007/978-3-642-30642-6_4`; *Comput. Complex.* 2014 online / 25 (2016) print, `doi:10.1007/s00037-014-0089-9`): for every constant $s = |\Sigma| \ge 2$, `NP`-completeness of `AutoInt_2(Cyclic/Abelian/Commutative)`, `L`/`AC^0` collapse for finite $\Pi(X)$ and aperiodic commutative monoids, and `PSPACE`-completeness of `AutoInt_{1,2}(All monoids)`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 453 files across `watch/snapshots/`):**
   - Terms: `"TR12-090" "0089-9" "30642-6_4" "Blondin" "Krebs" "McKenzie" "AutoInt" "automata intersection"` -> `9` unrelated lines (`Krebs` Rydberg atoms, `Raz–McKenzie`, `Krebs 1504.04708`, `GKM TR05-136`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR12-090" "0089-9" "Blondin" "AutoInt" "automata intersection"` -> four empty `{}`; `0089-9` returns unrelated `RM(1,9)` hits. **0 collisions.**
3. **ECCC Live Primary Page & 2026 Index:**
   - `https://eccc.weizmann.ac.il/report/2012/090/`: confirmed unchanged (`2nd July 2012`, no revisions).
   - `watch/snapshots/eccc/*`: `blondin|krebs|autoint|tr12-090|0089-9|few final states|intersection.*automata` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`) + Full HTML Verification:**
   - `'(all:AutoInt OR all:"intersection non-emptiness") AND (all:cyclic OR all:abelian OR all:commutative OR all:Blondin)'` -> `2` hits:
     - **`arXiv:2206.11756v2` (`Lohrey–Rosowski–Zetzsche`, *J. Algebra* 2025 `10.1016/j.jalgebra.2025.03.011`, full HTML `len=101,334`):** cites `BKM` in intro only; `two final|2 final=0`, `cyclic.*final` is unrelated (`finally ... acyclic`).
     - **`arXiv:2108.05244v1` (`Fernau–Hoffmann–Wehar`, full HTML `len=127,151`):** `blondin|TR12-090|AutoInt|few final=0`, `two final|2 final=0`, `cyclic.*final` is unrelated (`final states and initial tails`).
5. **Citation Counts & Closing Gate 2 Gaps:**
   - **`doi:10.1007/s00037-014-0089-9`:** `CR=6`, `OC=4` (unchanged since Gate 2, which resolved `OC 4/4` and `CSR 2012` `OC 2/2`). `OA cites:W2130671965` still returned HTTP `429`. Note `S2` lists `journals/cc/BlondinKM16` (volume 25, 2016) alongside 2014 online publication — verify exact volume/year wording in `RESULTS.md` (`TR12-090` §5 & `BKM-cc14.pdf` both match verbatim!).
   - **`Blondin (2012)` M.Sc. thesis:** summarized by Blondin himself on `cstheory.stackexchange.com/questions/28054` (Jan 2015) as the `BKM` results plus tree-shaped DFAs — does not resolve constant-alphabet `AutoInt_2(X)`.
   - **`Radionova–Okhotin (2024)` (`10.1007/978-3-031-71112-1_22`):** empty OA abstract (paywalled).
6. **Live GitHub Search (`gh search code`):**
   - `'"TR12-090" "AutoInt"'`, `'"s00037-014-0089-9"'`, `'"AutoInt_2" "cyclic"'` -> `0` hits.
7. **Web Search (`google_search`, 4 queries):**
   - `"The Complexity of Intersecting Finite Automata Having Few Final States" "binary" OR "constant alphabet" OR "AutoInt"`
   - `"Michael Blondin" "AutoInt" OR "few final states" OR "intersection" "alphabet"`
   - `"Lohrey" "Rosowski" "Zetzsche" "10.1016/j.jalgebra.2025.03.011" OR "intersection" "cyclic"`
   - `"Radionova" "Okhotin" "Decision Problems for Reversible and Permutation Automata" "intersection" "final"`
   - Result: **0 prior resolutions.**

## Uncovered Gaps

- `OA cites:W2130671965` returned HTTP `429` (`11` non-OC citers beyond Gate 2's `4/4` OC list remain unlisted).
- Paywalled `Radionova–Okhotin (2024)` (`10.1007/978-3-031-71112-1_22`) has an empty OA abstract and was not read in full.
- Residual scope caveats: `PS_1(∪_2 Z_2^d)` (settled in `BKM-cc14`), non-commutative aperiodic monoids, and non-abelian finite-exponent groups at constant $|\Sigma| \ge 2$ remain out of scope / unclaimed.
- Note `AUDIT.md` PASS (`0` blocking, `3` minor style/precision notes).
