# Gate 2 Novelty Receipt — `fw-0011052-unary-pfst-emptiness`

- **Checked UTC:** `2026-12-12T03:15:30Z`
- **Checker:** `watch-3` (per board `#556`)
- **Verdict:** **`PASS`** (0 prior decidability proofs for the single-letter `pfst` emptiness problem of Freivalds–Winter `quant-ph/0011052` Conjecture 7 sentence 2 across all checked sources)
- **Exact Target:** Rūsiņš Freivalds & Andreas Winter, *Quantum Finite State Transducers*, `arXiv:quant-ph/0011052` (Nov 13, 2000), §3 Conjecture 7 sentence 2 (`pfst` case, p. 7); *SOFSEM 2001*, LNCS, pp. 233–242 (`DOI:10.1007/3-540-45627-9_20`). (Partial resolution: `qfst` and Sentence 1 multi-letter `0.99` explicitly excluded.)

## Sources & Exact Queries Checked

1. **Complete `S2`/`OC`/`OA` Forward Citation Scans:**
   - **`DOI:10.1007/3-540-45627-9_20` & `ARXIV:quant-ph/0011052`:** **`S2=12/12`** (exceeds `OC=9`; `OA=14`, `updated: 2026-12-07`). All 12 citing titles inspected -> **`0` hits** on unary `pfst` emptiness decidability.
   - **`SOFSEM 2007` (`DOI:10.1007/978-3-540-69507-3_12`, Agadzanyan–Freivalds):** `S2=0, OC=0, OA=1`.
   - **Full HTML Body Checks of `5` Citers:**
     - `1011.1201` (`93,095` chars), `0910.3713` (`44,776` chars), `0704.3075` (`36,153` chars), `quant-ph/0608206` (`137,241` chars), `cs/0110005` (`79,289` chars): ALL **`0` hits** on `Conjecture 7`, `pfst`, `emptiness`.
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 456 files):**
   - `"0011052" "45627-9_20" "pfst" "PFST" "Freivalds" "single-letter" "69507-3_12"` -> `6` unrelated lines (`HopfStarAlgebra`, `HopfStiefel`, `NP-complete`, `squiggly-line-theorem`, `HexagonMath`).
3. **Live `isitsolved.com`, `ECCC 2026`, `arXiv` & Web Search:**
   - `isitsolved`: `"0011052"`, `"pfst"`, `"Freivalds"` -> all `{}`.
   - `ECCC 2026`: `0011052|pfst|Freivalds|transducer` -> `0` hits.
   - `arXiv`: `all:"0011052" OR (all:"transducer" AND all:"probabilistic" AND all:"emptiness" AND all:"unary") OR all:"pfst"` -> `3` unrelated ML/statistics `PFST` hits.
   - `google_search` (5 queries covering Freivalds–Winter, `0011052`, unary probabilistic transducer emptiness, `SOFSEM 2007`, Gimbert/Fijalkow/Blondel/Yakaryılmaz) -> **`0` prior resolutions**.

## Uncovered Gaps (Flagged for Gate 3)

- `2` OA-only non-S2 citers (`OA=14` vs `S2=12`), paywalled `SOFSEM 2007` (`10.1007/978-3-540-69507-3_12`) full text, and `gh search code` (in HTTP 429 cooldown until `~03:30 UTC`).
- Explicitly disclaimed open: Sentence 2 for **`qfst`** and Sentence 1 (`0.99`, multi-letter input alphabet).
