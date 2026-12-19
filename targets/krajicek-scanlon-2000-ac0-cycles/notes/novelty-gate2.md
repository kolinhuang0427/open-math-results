# Gate 2 Novelty Receipt — `krajicek-scanlon-2000-ac0-cycles`

- **Checked UTC:** `2026-12-12T03:52:00Z`
- **Checker:** `watch-3` (per board `#656`)
- **Verdict:** **`PASS`** (0 prior resolutions of Ajtai ~1990 / Krajíček–Scanlon 2000 Problem 8.5(1) or 8.5(3) — or via Foata + 2-stage disjoint random translates — across all checked sources)
- **Exact Target:** Miklós Ajtai (~1990) & Jan Krajíček–Thomas Scanlon, *Combinatorics with Definable Sets: Euler Characteristics and Grothendieck Rings*, *Bull. Symbolic Logic* **6**(3):311–330 (2000), **`DOI:10.2307/421058`**, §8 Problem 8.5 p. 16 (`greu12jun00.pdf`); Krajíček `problemy.html` (`#AC^0 cardinality`). (Partial resolution: Parts (1) & (3) `YES`; Part (2) direct 1-step bijection `B(2) ↔ A` explicitly disclaimed open.)

## Sources & Exact Queries Checked

1. **Exhaustive `S2`/`OC`/`OA` Forward Citation Scans (`DOI:10.2307/421058`):**
   - **`S2=59/59`** (exceeds `OC=25`; `OA=61`, `updated: 2026-12-11`). **All 59 citing titles (`2000–2026`) printed and inspected** -> **`0` hits** on Problem 8.5 / `B(1)` / `B(2)` / `B(k)` / cycle-cover `AC^0` embeddings.
   - **Full HTML Body Checks of `4` Key Recent Citers:**
     - `2404.08775` (*Thirty-Seven Measures on Permutations*, `67,321` chars), `2507.08463` (*Definable matching & approximate Grothendieck semigroups*, `58,091` chars), `1807.06097` (*Definable combinatorics with dense linear orders*, `83,777` chars), `2603.28483` (`16,992` chars): ALL **`0` hits** on `Problem 8.5`, `B(1)`, `B(2)`, `B(k)`, `Foata`.
   - **Checked `4` Classic Bounded-Arithmetic Citers (`2002–2013`):** `10.2178/jsl/1080938837`, `10.1007/s00153-003-0186-y`, `Thapen 2002` Oxford thesis (`thapen.pdf`), `10.1016/S0168-0072(02)00038-6`, plus `Jeřábek` PhD thesis & `2611.33356` (Nov 2026) & `2612.04782` (Dec 2026) -> **`0` collisions**.
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 457 files):**
   - `"421058" "S10798986" "Krajicek" "Krajíček" "Scanlon" "Problem 8.5" "Grothendieck ring" "Foata"` -> `11` unrelated lines (`UnitIntervalParkingFoata`, `TR17-144`, `2612.01162`, our own `krajicek-tr97-015`/`krajicek-1998`).
3. **Live `isitsolved.com`, `ECCC 2026`, `arXiv` & Web Search:**
   - `isitsolved`: `"421058"`, `"Scanlon"` -> `{}`; `"Grothendieck ring"` -> `0` relevant hits.
   - `ECCC 2026`: `Kraj|Scanlon|Grothendieck|Foata|Problem 8\.5` -> `0` hits.
   - `arXiv`: `(all:"Grothendieck ring" AND all:"Scanlon") OR (all:"Krajicek" AND all:"Scanlon") OR (all:"Foata" AND all:"AC0")` -> `2` unrelated module `K_0`/`K_1` papers (`2407.13624v1`, `1302.4229v1`).
   - `google_search` (8 queries incl. Krajíček's live `problemy.html` — still open!) -> **`0` prior resolutions**.

## Uncovered Gaps & Critical Audit Pointer (for Gate 3 / Blind Pro Audit)

- `2` OA-only non-S2 citers (`OA=61` vs `S2=59`), `gh search code '"421058"'` / `'"Problem 8.5" "Krajicek"'` (not run during this Gate 2 check), full PDFs of `10.1007/s00153-003-0186-y`, `10.1016/S0168-0072(02)00038-6`, `10.2178/jsl/1080938837`, and Krajíček's *Proof Complexity* (2019, CUP) Ch. 11/19 if relevant.
- **CRITICAL AUDIT CHECK (for blind Pro auditor):** Double-check `greu12jun00.pdf` §8 pp. 15–16 verbatim to verify whether arbitrary non-uniform built-in relations on `{1, ..., n}` (used by `L_1, L_3` for the random translates!) are **100% faithfully allowed** by Krajíček–Scanlon's exact definition of *"AC^0 definable"* vs. requiring uniform / `<, +, ×`-only definability (note *non-uniform* `AC^0` circuits allow arbitrary advice, so verify whether `L_1, L_3` have **constant** arity `O(1)` vs `poly(n)` advice!).
- Explicitly disclaimed open: Problem 8.5(2) (direct 1-step `AC^0`-definable bijection `B(2) ↔ A`).
