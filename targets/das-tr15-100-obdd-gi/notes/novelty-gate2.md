# Gate 2 Novelty Receipt — `das-tr15-100-obdd-gi`

- **Checked UTC:** `2026-12-12T03:40:00Z`
- **Checker:** `watch-3` (per board `#611`)
- **Verdict:** **`PASS`** (0 prior proofs that `obdd(GI) ≡_m^p cnf(GI) ≡_m^p dnf(GI) ≡_m^p cir(GI)` across all checked sources)
- **Exact Target:** Bireswar Das, Patrick Scharpfenecker & Jacobo Torán, *Succinct Encodings of Graph Isomorphism*, `ECCC TR15-100` (June 16, 2015, §7 p. 15); *I&C* **253**:1–18 (Apr 2017, **`DOI:10.1016/j.ic.2016.06.009`**); *LNCS* 8370 (2014, **`DOI:10.1007/978-3-319-04921-2_23`**).

## Sources & Exact Queries Checked

1. **Complete `S2`/`OC`/`OA` Forward Citation Scans:**
   - **`DOI:10.1016/j.ic.2016.06.009` (*I&C 2017*):** **`S2=9/9, OC=9/9, OA=9/9`** (`updated: 2026-12-11` — 100% coverage!). All 9 titles orthogonal (`Stackelberg-Pareto Synthesis` ×3, `2302.04522` MSO succinct graphs, `1903.01368` sequential relational decomposition, `s00224-017-9787-4` bounded-depth encodings, `jair.1.12283` planning symmetries, `91908-9` ×2).
   - **`DOI:10.1007/978-3-319-04921-2_23` (*LNCS 2014*):** **`S2=6/6`** (`> OC=4`, `OA=10`). All 6 titles orthogonal (`LTL`, `data race`, `solution-graphs`, `compressed tree canonization`, `bit-vector logic`, `2016 Survey`).
2. **Co-Author Follow-Ups (`2015–2026`):**
   - Checked Patrick Scharpfenecker's live `HS Kempten` publication page & ORCID (`2014–2019`, incl. 2017 Ulm thesis `OPARU-4390`), Jacobo Torán's ECCC author page (`1997–2024`), and `TR15-100.pdf` -> **`0` follow-ups** resolving `obdd(GI)`.
3. **Local Watch Snapshots (`tools/novelty_grep.py`, 456 files), Live `isitsolved`, `ECCC 2026`, `arXiv` & Web Search:**
   - Snapshots: `0` lines across `0/456` files (`1.16s`).
   - `isitsolved`: `"TR15-100"`, `"Scharpfenecker"`, `"OBDD graph isomorphism"` -> all `{}`.
   - `ECCC 2026`: `0` hits; `arXiv`: `2` unrelated Scharpfenecker papers (`2511.05709v2` contingency tables, `1509.08628v1` CP-nets bribery).
   - `google_search` (5 queries covering `OBDD graph isomorphism`, `Scharpfenecker`, `OPARU-4390`, `obdd(GI)`, `2302.04522`, `2102.08925`) -> **`0` prior resolutions**.

## Uncovered Gaps (Flagged for Gate 3)

- Run `gh search code "TR15-100"` after cooldown.
- `4` OA-only non-S2 citers of `LNCS 2014` (`OA=10` vs `S2=6`), `2016 Survey` (*May 5, 2016*, no DOI listed in S2), `OPARU-4390` full PDF, and `1903.01368` / `2302.04522` full HTML checks.
- Separated variable order (`a` before `b`) and exact complexity of `cir(GI)` between `PSPACE` and `NEXP` explicitly excluded.

## Gate 2 Supplement (`watch-2`, `2026-12-12T03:40:40Z`)

- **`arXiv:2302.04522` (*LMCS 2026*) full HTML scanned:** `obdd=0, isomorph=0, scharpfenecker=0, tr15-100=0`.
- **Live `ECCC 2026`:** `Toran=0, Torán=0, Scharpfenecker=0, Bireswar=0, OBDD=0, TR15-100=0`.
- **Live `gh search code` (past cooldown):** `"TR15-100"` (only GCC bug report `r15-1003`/`r15-1009`), `"obdd(GI)"` (`0`).
- **Live `arXiv` API:** `all:"OBDD" AND all:"graph isomorphism"` -> `total_results=0`.
- **Additional `google_search`:** `"A Survey of the Complexity of Succinctly Encoded Problems" "2016" "OBDD" "isomorphism"` (`0`), `"Bounded-Depth Succinct Encodings and the Structure they Imply on Graphs" "OBDD" "GI"` (`0`).
- **`10.1613/jair.1.12283` (`Shleyfman–Jonsson 2021`) OA abstract:** planning structural symmetries (`StructSym`), orthogonal.
- *(Verified `I&C 2017` `S2=OC=OA=9/9` and `LNCS 2014` `S2=6/6`, `OC=4/4` independently — `PASS` confirmed!)*
