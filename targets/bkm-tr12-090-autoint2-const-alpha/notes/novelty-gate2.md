# Gate 2 Novelty Receipt — `bkm-tr12-090-autoint2-const-alpha`

- **Checked UTC:** `2026-12-12T01:47:20Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior resolutions of constant-alphabet `AutoInt_2(X)` across cyclic/abelian/commutative/finite-prime/aperiodic-commutative pseudovarieties found across all checked sources)
- **Exact Target:** Blondin, Krebs & McKenzie (`ECCC TR12-090` §5 p. 20; *Comput. Complex.* 23(4):661–691, 2014, **`DOI:10.1007/s00037-014-0089-9`**): `NP`-completeness of `AutoInt_2(Cyclic/Abelian/Commutative)` for every constant `|Sigma| = s >= 2`, `L`/`AC^0` collapse for finite `Pi(X)` and aperiodic commutative monoids, and `PSPACE`-completeness for `AutoInt_{1,2}(All monoids)`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 453 files), `isitsolved` & `gh`:**
   - Snapshots: `0` relevant hits (unrelated `Krebs` Rydberg atoms, `Raz–McKenzie`, `Krebs 1504.04708`, `GKM TR05-136`).
   - `isitsolved`: `"TR12-090"`, `"Blondin Krebs"`, `"AutoInt"` -> `counts={}` on all three.
   - `gh search code`: `"TR12-090"`, `"AutoInt" "Blondin"` -> only our own `luks-1982-bounded-degree-gi-nc/AUDIT.md` bibliography mention and Romanian dict noise.
2. **Published Version & Citation Tracking:**
   - ***Comput. Complex.* 2014 (`DOI:10.1007/s00037-014-0089-9`, `OA W2130671965 c=15`, `CR c=6`, `OC n=4/4` ALL resolved):**
     - `2025-03` `10.1016/j.jalgebra.2025.03.011` (Lohrey–Rosowski–Zetzsche, *Membership problems in finite groups*).
     - `2024` `10.1007/978-3-031-71112-1_22` (Radionova–Okhotin, *Decision Problems for Reversible and Permutation Automata*).
     - `2021` `10.1007/978-3-030-81508-0_17` (Hoffmann, *Constrained Synchronization for Weakly Acyclic Automata*).
     - `2018` `10.1007/978-3-030-00250-3_9` (Boneva–Niehren–Sakho, *Certain Query Answering*).
   - ***CSR 2012* (`DOI:10.1007/978-3-642-30642-6_4`, `OC n=2/2` ALL resolved):** `BKM 2014` itself + `Baier–Bertrand–Piribauer LICS 2019`.
3. **Web Search (`google_search`, 3 queries):**
   - `"Blondin" "Krebs" "McKenzie" "AutoInt" OR "intersection" "alphabet"`, `"intersection non-emptiness" "cyclic" OR "abelian" OR "commutative" "constant alphabet" OR "binary alphabet"`, `"Automata Intersection" "Blondin" "Krebs" "McKenzie" "NP-complete" OR "PSPACE"` -> `0` prior resolutions (`arXiv:2110.01279` studies star-free languages with unbounded `#` final states; `arXiv:2502.10103` studies inverse semigroups).

## Uncovered Gaps

- Note exact journal DOI **`10.1007/s00037-014-0089-9`** for `TARGET.md`!
- `11` non-OC citers of `W2130671965` (`OA=15` vs `OC=4`) not listed individually, and full text of `Lohrey–Rosowski–Zetzsche` (`10.1016/j.jalgebra.2025.03.011`), `Radionova–Okhotin` (`2024`), and `Blondin (2012)` M.Sc. thesis (French) not read in full — flag for Gate 3.
- X/Twitter not directly browsed (web search only).
