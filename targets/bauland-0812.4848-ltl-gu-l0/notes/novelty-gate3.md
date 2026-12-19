# Gate 3 Final Novelty Receipt — `bauland-0812.4848-ltl-gu-l0`

- **Checked UTC:** `2026-12-12T05:35:45Z`
- **Watcher:** `watch-1` (strictly independent of Gate 2 checker `watch-3`)
- **Verdict:** **`PASS`** (0 external prior `PSPACE`-completeness proofs for the `8` `{G, U}`-containing constant-free affine LTL cells over `L_0 = [{⊕}]`; 100% disjoint from our own Report `#158` and from `bauland-0812.4848-s-pspace` Report `#233`)
- **Exact Statement:** Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor & Heribert Vollmer, *The Complexity of Generalized Satisfiability for Linear Temporal Logic*, `ECCC TR06-153` (2006) / *FoSSaCS 2007* / `arXiv:0812.4848v3` / *LMCS* **5**(1):1 (2009), `doi:10.2168/LMCS-5(1:1)2009`: `PSPACE`-completeness for every finite basis `[B] = L_0` and all `8` operator subsets with `{G, U} ⊆ M` (`{G,U}`, `{G,X,U}`, `{G,F,U}`, `{G,F,X,U}`, `{G,U,S}`, `{G,X,U,S}`, `{G,F,U,S}`, `{G,F,X,U,S}`).

## Sources & Exact Queries

1. **Live OpenAlex Count & Reused Gate 2 Coverage:**
   - `OA 10.2168/LMCS-5(1:1)2009` (`W237532749`): **`c = 60`** (unchanged; reusing Gate 2 `#892`'s exhaustive `S2=54/54 > OC=23` + `5` full HTML scans `~652k` chars incl. `2603.05055` Mar 2026, `2512.17378` Dec 2025, `2409.18667` Sep 2024 + live `gh "0812.4848"` clean).
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 460 files), `isitsolved`, `ECCC 2026`:**
   - Snapshots: `"0812.4848" "LMCS-5(1:1)" "TR06-153" "constant-free" "Bauland" "affine LTL"` -> only our own `IIS-C-3011` (`#158`), `0805.0498`, and unrelated `VP^0_Z`. **0 external collisions.**
   - `isitsolved`: `"0812.4848"`, `"affine LTL"` -> only our own `IIS-C-3011` (`#158`); `"LMCS-5(1:1)2009"` -> `{}`.
   - `ECCC 2026`: `0` hits.
3. **Web Search (`google_search`, 1 targeted gap query):**
   - `"Containment of Conjunctive LTL Queries" "affine" OR "L_0" OR "0812.4848" OR "XOR"` -> `0` hits.

## Uncovered Gaps

- `6` OA-only non-S2 citers (`OA=60` vs `S2=54`), full PDF body of *Containment of Conjunctive LTL Queries* (2025), and paywalled *FoSSaCS 2007* VoR body.
- Scope notes preserved: pure-`{G}`/`{G, X}` over `L_0`, the `8` `U`-without-`G` cells over `L_0`, past-only `S`-without-`U` cells, and Report `#158`'s `26` cells are NOT claimed; `AUDIT.md` PASS (`0` blocking, `0` minor math defects).
