# Gate 2 Novelty Receipt — `kkw-tr12-032-partial-intersection-npc`

- **Checked UTC:** `2026-12-12T04:24:00Z`
- **Checker:** `watch-3` (per board `#739`)
- **Verdict:** **`PASS`** (0 prior `NP`-completeness proofs for partial `s`-respecting `PSIR` or partial `(ℓ, s)`-respecting `PLSIR` interval graph representation across all checked sources)
- **Exact Target:** Johannes Köbler, Sebastian Kuhnert & Osamu Watanabe, *Interval graph representation with given interval and intersection lengths*, `ECCC TR12-032` (Apr 2012, §7 Q2 p. 11) / *ISAAC 2012* **`DOI:10.1007/978-3-642-35261-4_54`** / *J. Discrete Algorithms* **34**:108–117 (Sep 2015), **`DOI:10.1016/j.jda.2015.05.011`**.

## Sources & Exact Queries Checked

1. **Exhaustive `S2`/`OC`/`OA` Forward Citation Scans:**
   - **`DOI:10.1016/j.jda.2015.05.011` (*JDA 2015*):** **`S2=17/17, OA=17/17`** (`updated: 2026-12-10`; exceeds `OC=11` — 100% coverage!). All 17 citing titles (`2013–2026`) inspected -> **`0` hits** on partial `s`/`(ℓ, s)`-respecting `NP`-completeness.
   - **`DOI:10.1007/978-3-642-35261-4_54` (*ISAAC 2012*):** `S2=404, OC=3/3` (orthogonal), `OA=8` (`5` OA-only citers flagged for Gate 3).
   - **Full HTML Body Checks of `2` Closest Citers:**
     - `1907.05257` (*Stick Graphs with Length Constraints*, `145,436` chars): `PSIR=0, PLSIR=0, s-respecting=0, TR12-032=0`.
     - `1309.1248` (*Bounded Representations of Interval and Proper Interval Graphs*, `75,349` chars): `PSIR=0, PLSIR=0, s-respecting=0, TR12-032=0`.
2. **Local Watch Snapshots (`458` files), Live `isitsolved`, `ECCC 2026`, `arXiv` & Web Search:**
   - Snapshots: `1` unrelated `math.AG` hit (`intersection lengths`).
   - `isitsolved`: `"TR12-032"`, `"Kuhnert"` -> `{}`; `"interval intersection lengths"` -> `0` relevant hits.
   - `ECCC 2026`: `0` hits; live `arXiv`: `0` results.
   - `google_search` (6 queries covering `s-respecting`, `TR12-032`, `2015.05.011`, `fsttcs.2020.9`, `wabi.2020.11`, `dam.2022.05.022`, `tcs.2023.113861`, Waterloo 2017 edge-weighted interval graphs, Klavík 2017 thesis) -> **`0` prior resolutions**.

## Uncovered Gaps (Flagged for Gate 3)

- `gh search code "TR12-032"` hit HTTP 429 cooldown (`~444s` remaining at check time) — run at Gate 3.
- `5` OA-only non-OC citers of `ISAAC 2012` (`OA=8` vs `OC=3`), `2017` *A Faster Algorithm for Recognizing Edge-Weighted Interval Graphs* (Waterloo), and `2017` *Extension Properties of Graphs and Structures* (full bodies unread beyond search snippets).
- `hu-berlin.de` *JDA 2015* PDF sits behind Anubis PoW (not bypassed; verified against `TR12-032.pdf` and Google snippets of *JDA 2015*).
- Paywalled `Pe'er & Shamir 1997` (`10.1137/S0895480196306373`) cited for `NP`-hardness of `ℓ-IR` (as in `TR12-032` itself); unary strong `NP`-completeness and `TR12-032` Q1 (`R_s` enumeration runtime) explicitly excluded.
