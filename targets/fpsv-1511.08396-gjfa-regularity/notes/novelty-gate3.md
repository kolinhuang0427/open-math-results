# Gate 3 Final Novelty Receipt — `fpsv-1511.08396-gjfa-regularity`

- **Checked UTC:** `2026-12-12T05:12:45Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-2` per board `#867` / `#868`)
- **Verdict:** **`PASS`** (0 prior undecidability proofs for regularity, context-freeness, co-finiteness, or `JFA`-recognizability of strictly `ε`-free `GJFA` across all checked live and snapshot sources)
- **Exact Target:** **Vojtěch Vorel**, *On Basic Properties of Jumping Finite Automata*, `arXiv:1511.08396v2` [cs.FL] / *Int. J. Found. Comput. Sci.* **29**(1):1–15 (2018), **`DOI:10.1142/S0129054118500016`**, §6 p. 14 (and Meduna–Zemek, *Regulated Grammars and Automata*, Springer 2014, Ch. 17). (Metadata fix verified applied in `TARGET.md` and `PROOF.md` per `#858`.)

## Sources & Exact Queries Checked

1. **Closed Gate 2 `FPSV TCS 2017` Tail (`10.1016/j.tcs.2016.07.006`):**
   - **`S2=27/27`** (`> OC=24` — 100% coverage! All 27 citing titles `2015–2026`, incl. `10.1016/j.tcs.2026.116077`, printed and inspected) -> **`0` hits** on GJFA regularity / CFL / co-finiteness / JFA-recognizability.
   - Reused Gate 2 `#852`: `Vorel IJFCS 2018` `OC=13/13`, `Vorel DCFS 2016` `OC=3/3`, `Meduna–Zemek Ch. 17` `OC=4/4` (all orthogonal).
2. **Closed Live `gh search code` (`"1511.08396"` & `"1511.08642"`):**
   - `"1511.08396"`: `7` unrelated metadata/CSV hits (`0` collisions).
   - `"1511.08642"`: `9` unrelated CSV hits + **`1` roadmap stub** (`facebookresearch/atlas-lean`, `.../universality-of-general-jumping-finite-automata.md`), fetched and read in full: summarizes Vorel `1511.08642v1` Theorem 5 (**universality only**, zero mention of regularity/CFL/co-finiteness/JFA-recognizability, and does *not* note the `(ty)(tx)(tz) ∈ L(M_G)` soundness bug documented in Remark 1!).
3. **Closed `Beier–Holzer–Kutrib 2019` (`10.1142/S012905411940001X`) Abstract & Live Checks:**
   - World Scientific abstract verified: strictly `JFA` (not `GJFA`).
   - `458` local snapshots (`novelty_grep.py`), live `isitsolved` (`"1511.08396"`, `"GJFA"`, `"jumping finite automata"` -> `{}`), live `ECCC 2026` (`0` hits), live `arXiv` (`5/5` orthogonal or `1511.08642v1`), and 3 fresh `google_search` queries -> **`0` prior resolutions**.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- `S2 10.1142/S0129054118500016` returned `404` (`OC=13/13` cleared in Gate 2); `S2 ARXIV:1511.08642` returned `429` (`OC=3/3` cleared in Gate 2).
- Paywalled *DCFS 2016* camera-ready `10.1007/978-3-319-41114-9_16` vs. `arXiv:1511.08642v1` (Remark 1's soundness counterexample applies verbatim to `arXiv:1511.08642v1` Theorem 5; camera-ready body not inspected) and `Beier–Holzer–Kutrib 2019` full PDF body not read beyond abstract.
- Not peer-reviewed and not Lean-checked.
