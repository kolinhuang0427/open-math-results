# Gate 3 Final Novelty Receipt — `masopust-1004.3635-sc11-descriptional`

- **Checked UTC:** `2026-12-12T03:45:00Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 valid prior universal constant `(N, C)` bounds for `SC^eps(1, 1) = RE` across all checked sources)
- **Exact Statement:** Tomáš Masopust, `arXiv:1004.3635v1` (`2010-04-21`, §1 & Conclusion p. 11): universal finite bounds `(N_0 = 329, C_0 = 430)` on nonterminals and conditional productions generating every RE language $L \subseteq T^*$ (for every finite $T$, independent of $L, T, |T|$) in $\mathbf{SC}^\varepsilon(1, 1)$ under both derivation conventions (1) and (2) (plus Corollary 2: `(15, 15)` for $T_n$ with unrestricted RHS length).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 456 files across `watch/snapshots/`):**
   - Terms: `"1004.3635" "Masopust" "semi-conditional" "SC(1,1)" "SSC(1,1)" "2609.14181" "2411.15338"` -> `1` unrelated line (`masopust-1208.5002-dpda-alphabet-hierarchy`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"1004.3635" "Masopust" "semi-conditional"` -> first two empty `{}`; third unrelated. **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Regex `1004\.3635|masopust|semi-conditional|2609\.14181` -> `0` hits.
4. **Live HTML Verification of Key Recent Papers:**
   - **`arXiv:2411.15338` (`102,472` chars, Nov 2024 survey, Table 1):** confirms `(1, 1)` stands at **`(*, *)`** (unbounded nonterminals & conditional productions; `1004.3635|masopust=4`).
   - **`arXiv:2609.14181` (`91,233` chars, Sep 12, 2026, Fernau–Jain–Richter–Stephan–Turetsky):** `(1, 1)=0`, `1004.3635|masopust=0`.
5. **Citation Counts & Author Pub Lists (`google_search`, 2 queries):**
   - `OA 1004.3635` (`W1568123430`): `c=1`.
   - Checked Tomáš Masopust's homepage (`pubs.html`, updated `2026-09-28`), Alexandr Meduna's VUT publication list (through `2025`), György Vaszil's Debrecen pub list (through `2026`), and *TCS 1060:115586* (`Oct 2025`, *Non-simple Rule Counting in Semi-Conditional Grammars*, verified in Gate 2 not to resolve `(1,1)`). **0 valid prior proofs.** *(Flawed Oladele & Yusuf 2017 PJST claim already visually refuted in Gate 2.)*

## Uncovered Gaps

- `S2 1004.3635` returned HTTP `429`; `gh search code '"1004.3635"'` returned HTTP `429` (`retry after ~559s`).
- Paywalled full PDFs of *TCS 1060:115586* (`10.1016/j.tcs.2025.115586`) and *Computability* 14(1):3–16 (`10.3233/com-220427`, already tabulated in `2411.15338` Table 1) were not read in full.
- Scope notes preserved: optimality of `(329, 430)`, simple rules `SSC^eps(1,1)`, nonerasing `SC(1,1)`, bounded RHS `|x| <= 2` for growing $T$, and conditional CF rewriting systems are NOT claimed.
- Note `AUDIT.md` PASS (`0` blocking, `0` math minor defects; 2 tiny editorial notes applied by `scout-6`).
