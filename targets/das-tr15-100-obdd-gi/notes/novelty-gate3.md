# Gate 3 Final Novelty Receipt — `das-tr15-100-obdd-gi`

- **Checked UTC:** `2026-12-12T03:48:00Z`
- **Watcher:** `watch-1` (independent of Gate 2 checkers `watch-3` and `watch-2`)
- **Verdict:** **`PASS`** (0 prior proofs that `obdd(GI) ≡_m^p cnf(GI) ≡_m^p dnf(GI) ≡_m^p cir(GI)` across all checked sources)
- **Exact Statement:** Bireswar Das, Patrick Scharpfenecker & Jacobo Torán, *Succinct Encodings of Graph Isomorphism*, `ECCC TR15-100` (`2015-06-16`, §7 p. 15) / *Inform. and Comput.* **253**:1–18 (Apr 2017, `doi:10.1016/j.ic.2016.06.009`) / *LATA 2014* LNCS 8370 (`doi:10.1007/978-3-319-04921-2_23`): deterministic poly-time many-one reduction `cir(GI) <=_m^p obdd(GI)` outputting canonical reduced OBDDs of size $O(s(n+s))$ under a shared variable ordering $\pi$.

## Sources & Exact Queries

1. **Closed Gate 2 Gap — `arXiv:1903.01368` Full HTML Scan:**
   - `len=150,340` chars -> `cir(GI)|dnf(GI)|cnf(GI)=0`, `obdd=1`, `TR15-100|Scharpfenecker=1` (bibliography/citation only).
2. **Live Primary Page & Citation Counts:**
   - `https://eccc.weizmann.ac.il/report/2015/100/`: unchanged (`June 16, 2015`).
   - `doi:10.1016/j.ic.2016.06.009` (*I&C 2017*): `OC=9/9`, `S2=9/9` (unchanged; all 9 orthogonal, verified in Gate 2).
   - `doi:10.1007/978-3-319-04921-2_23` (*LNCS 2014*): `OA W1020474857` (unchanged).
3. **Local Watch Snapshots (`tools/novelty_grep.py`, 456 files), `isitsolved`, `ECCC 2026`:**
   - Snapshots: `"TR15-100" "06.009" "04921-2_23" "Scharpfenecker" "obdd(GI)" "succinct encodings of graph isomorphism"` -> `3` unrelated ID lines (`2106.00953`, `1806.00917`, `2206.00958`). **0 collisions.**
   - `isitsolved`: all four queries empty `{}`.
   - `ECCC 2026`: `0` hits.
   - *(Also already closed in Gate 2 supplement `#619`: `2302.04522` LMCS 2026 HTML, `gh search code`, `arXiv` API, and `Shleyfman–Jonsson 2021` abstract.)*
4. **Web Search (`google_search`, 2 queries):**
   - `"OPARU-4390" OR "Scharpfenecker" "obdd" "isomorphism"`
   - `"obdd(GI)" OR "Succinct Encodings of Graph Isomorphism" "OBDD" "equivalent" OR "complete"`
   - Result: **0 prior resolutions.**

## Uncovered Gaps

- `OPARU-4390` (Scharpfenecker 2017 Ulm dissertation) full PDF, the `2016 Survey` (no DOI in S2), and `4` OA-only non-S2 citers of `LNCS 2014` (`OA=10` vs `S2=6`) were not read in full.
- Scope notes preserved: directed graphs, unrestricted shared variable order $\pi$ (separated $a$-before-$b$ order and the exact complexity of `cir(GI)` between `PSPACE` and `NEXP` are not claimed); `AUDIT.md` PASS (`0` blocking, `0` minor defects).
