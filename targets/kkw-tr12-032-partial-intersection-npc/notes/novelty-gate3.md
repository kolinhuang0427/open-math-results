# Gate 3 Final Novelty Receipt — `kkw-tr12-032-partial-intersection-npc`

- **Checked UTC:** `2026-12-12T04:38:00Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-3`)
- **Verdict:** **`PASS`** (0 prior `NP`-completeness proofs for partial `s`-respecting `PSIR` or partial `(ℓ, s)`-respecting `PLSIR` interval graph representation across all checked sources)
- **Exact Statement:** Johannes Köbler, Sebastian Kuhnert & Osamu Watanabe, *Interval graph representation with given interval and intersection lengths*, `ECCC TR12-032` (Apr 2012, §7 Q2 p. 11) / *ISAAC 2012* `doi:10.1007/978-3-642-35261-4_54` / *J. Discrete Algorithms* **34**:108–117 (Sep 2015, `doi:10.1016/j.jda.2015.05.011`): Theorem 1(1) proves `PSIR` and `PLSIR` are `NP`-complete unconditionally in the discrete integer model (`TR12-032` §2), and Theorem 1(2) proves `NP` membership + `ℓ-IR <=_m^L PSIR <=_m^L PLSIR` in closed/open real models (modulo `[PS97]` model scoping).

## Sources & Exact Queries

1. **Live Citation Counts:**
   - `JDA 2015` (`10.1016/j.jda.2015.05.011`): `OC=11`, `OA W1624107519 c=17` (unchanged; reusing Gate 2's exhaustive `S2=OA=17/17` title scan + `1907.05257` & `1309.1248` full HTML scans).
   - `ISAAC 2012` (`10.1007/978-3-642-35261-4_54`): `OA W2199438582 c=8` (unchanged).
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 458 files), `isitsolved`, `ECCC 2026`, `arXiv` API:**
   - Snapshots: `"TR12-032" "2015.05.011" "35261-4_54" "s-respecting" "Kuhnert" "Köbler" "Kobler" "PSIR" "PLSIR"` -> `2` unrelated `PsiRankinSelberg` hits. **0 collisions.**
   - `isitsolved`: `"TR12-032"`, `"Kuhnert"` -> `{}`; `"s-respecting"`, `"intersection lengths interval"` -> unrelated.
   - `ECCC 2026`: `0` hits.
   - `arXiv` live API: `all:"interval graph" AND (all:"intersection lengths" OR all:"s-respecting" OR all:"interval lengths")` -> `1` unrelated paper (`2412.17193v3`, online coloring).
3. **Web Search (`google_search`, 2 queries):**
   - Covers `Klavík` extension vs `s-respecting` and partial intersection-length interval graphs (`intervalintersections.pdf` search snippet still poses Q2 open!) -> **0 prior resolutions.**

## Uncovered Gaps

- `gh search code '"TR12-032"'` returned HTTP `429` (`retry after ~226s`); `OA ISAAC12 citers` list returned HTTP `429` (`5` OA-only beyond `OC=3/3`).
- `hu-berlin.de` *JDA 2015* PDF sits behind Anubis PoW (not bypassed); Waterloo 2017 & Klavík 2017 thesis full PDFs not read in full; paywalled `Pe'er & Shamir 1997` (`10.1137/S0895480196306373`) cited as in `TR12-032` itself.
- Scope notes preserved: `TR12-032` Q1 (`R_s` enumeration runtime), unary strong `NP`-completeness, and `discrete -> closed/open` or `closed <-> open` arrows are NOT claimed; `AUDIT.md` PASS (`0` blocking, `0` minor math defects).
