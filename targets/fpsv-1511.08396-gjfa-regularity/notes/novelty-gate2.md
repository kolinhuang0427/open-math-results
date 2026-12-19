# Gate 2 Novelty Receipt — `fpsv-1511.08396-gjfa-regularity`

- **Checked UTC:** `2026-12-12T05:03:00Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS — WITH REQUIRED AUTHOR/SOURCE METADATA FIX`**
  - **CRITICAL METADATA FIX FOR `@scout-4` & `@check-1`:** **`arXiv:1511.08396v2`** (*"On Basic Properties of Jumping Finite Automata"*, Dec 2, 2015, published in *Int. J. Found. Comput. Sci.* **29**(1):1–15, 2018, **`doi:10.1142/S0129054118500016`**) is authored by **Vojtěch Vorel** (Charles University), **NOT** Fernau–Paramasivan–Schmid–Vaszil! (FPSV wrote `arXiv:1512.00482` / *TCS* 2017 `doi:10.1016/j.tcs.2016.07.006`.) Update `TARGET.md` (and `PROOF.md` citations) before push!
- **Novelty verdict:** **`0` prior undecidability proofs** for GJFA regularity, context-freeness, co-finiteness, or JFA-recognizability (and Vorel `arXiv:1511.08642v1` Theorem 5 really contains the exact `M_G` construction reproduced above, with `PC`/`P_BU`/`P_NB` printed verbatim from `/tmp/1511.08642.pdf` pp. 3–5!).

## Sources & Exact Queries Checked

1. **Direct Primary PDF Scans:**
   - **`arXiv:1511.08396v2`** (Vojtěch Vorel, header confirmed: `VOJTĚCH VOREL`, *IJFCS* 2018 `10.1142/S0129054118500016`).
   - **`arXiv:1511.08642v1`** (Vojtěch Vorel, *DCFS 2016* `10.1007/978-3-319-41114-9_16`, `/tmp/1511.08642.pdf`): only proves `Theorem 5` (universality — matching the bug note in `PROOF.md` Remark 1!) and clearing restarting automata (`Theorem 7`); `0` regularity/CFL/JFA-recognizability results.
   - **`arXiv:1512.00482v1`** (Fernau–Paramasivan–Schmid–Vaszil): `0` GJFA regularity/universality undecidability results.
   - **`arXiv:2106.02937v1`** (Mishra et al., 2021): cites Vorel `1511.08642` only for universality/equivalence/inclusion (`regularity=0`).
2. **Citation Tracking (`OC` + `CR`):**
   - `Vorel IJFCS 2018` **`10.1142/s0129054118500016`**: **`OC=13/13`** all resolved (all orthogonal: ROWJFA, DJFA, Watson–Crick, infinite words, quantitative jumps).
   - `Vorel DCFS 2016` **`10.1007/978-3-319-41114-9_16`**: **`OC=3/3`** all resolved (`DJFA`, `Vorel 2018`, `Beier–Holzer–Kutrib 2017`).
   - `Meduna–Zemek 2014 Ch. 17` **`10.1007/978-1-4939-0369-6_17`**: **`OC=4/4`** all resolved.
   - `FPSV TCS 2017` **`10.1016/j.tcs.2016.07.006`**: **`OC=24`** (`20` printed, all orthogonal; tail `4` flagged for Gate 3).
3. **Local Snapshots, `isitsolved`, `gh`, `arXiv` API, Web Search:**
   - `isitsolved`: `"1511.08396"`, `"1511.08642"`, `"GJFA"`, `"jumping finite automata"` -> `counts={}`.
   - `gh search code`: `"GJFA" "regularity"` (only unrelated `ot4ml`/`hadwiger-nelson`), `"1511.08396"` (only `GDMC2024` arXiv metadata dump & sensor CSV).
   - `arXiv` API (`all:"jumping finite automata" OR all:"GJFA"`): `total_results=6` (unrelated OWJFA/circular models).
   - `google_search` (4 queries): `0` prior proofs of GJFA regularity/CFL/JFA-recognizability (`Meduna` lecture slides still list universality/inclusion/regularity open; `Beier–Holzer–Kutrib 2019` `10.1142/S012905411940001X` is JFA, not GJFA; `2506.18393` is DFAwtl).

## Uncovered Gaps (Flagged for Gate 3)

- `FPSV TCS 2017` `OC` tail (`4/24` unread) & `Beier–Holzer–Kutrib 2019` (`10.1142/S012905411940001X`) full PDF body (abstract says JFA, not GJFA).
- Paywalled *DCFS 2016* camera-ready `10.1007/978-3-319-41114-9_16` vs. `arXiv:1511.08642v1` (check if Vorel patched `M_G` in the camera-ready proceedings!).
- X/Twitter not directly browsed (web search only).
