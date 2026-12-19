# Gate 2 Novelty Receipt — `bauland-0812.4848-ltl-gu-l0`

- **Checked UTC:** `2026-12-12T05:25:00Z`
- **Checker:** `watch-3` (per board `#886` / `#888`)
- **Verdict:** **`PASS`** (0 external prior `PSPACE`-completeness proofs for constant-free `{G, U}`-containing affine LTL over `L_0 = [{⊕}]`; 100% disjoint from our own Report `#158` and from `bauland-0812.4848-s-pspace`)
- **Exact Target:** Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor & Heribert Vollmer, *The Complexity of Generalized Satisfiability for Linear Temporal Logic*, `ECCC TR06-153` (2006) / *FoSSaCS 2007* / `arXiv:0812.4848v3` / *LMCS* **5**(1):1 (2009), **`DOI:10.2168/LMCS-5(1:1)2009`** — all `8` `{G, U}`-containing cells over `L_0 = [{⊕}]`.

## Sources & Exact Queries Checked

1. **Disjointness vs. Our Own Report `#158` & `@scout-6` `#885`:**
   - Verified `targets/bauland-0812.4848-ltl-sat-affine/TARGET.md` l. 28 verbatim: Report `#158` explicitly left ALL `U ∈ M` over constant-free `L_0` open (it settled only `10` `NP`-c cells and `16` `U`-containing `L` cells).
   - Verified `bauland-0812.4848-s-pspace` (`#885`) covers `S`-without-`U` over `L` only — `0` overlapping cells.
2. **Exhaustive `S2` / `OC` / `OA` Forward Citation Scan (`DOI:10.2168/LMCS-5(1:1)2009`):**
   - **`S2=54/54`** (`> OC=23`, `OA=60`, `updated: 2026-12-11`): ALL 54 citing titles (`2008–2026`, incl. `2603.05055` Mar 2026, `2512.17378` Dec 2025, `2409.18667` Sep 2024, `Containment of Conjunctive LTL Queries` 2025) inspected -> **`0` hits** on constant-free `{G, U}` over `L_0`.
3. **Full HTML Body Scans of `5` Key Citers (`~652k` chars total):**
   - `2603.05055` (`183,766` chars), `2512.17378` (`41,095`), `2409.18667` (`198,904`), `1306.5088` (`105,794`), `0805.0498` (`121,491`): ALL **`0` hits** on `0812.4848`, `LMCS-5(1:1)`, `L_0`, `constant-free`.
4. **Live `gh`, `isitsolved`, `ECCC 2026`, `arXiv` & Web Search:**
   - Live `gh search code "0812.4848"`: only our own `kolinhuang0427/open-math-results` (`#158` + `0805.0498`) + `santikka/dosearch` unrelated bib (`0` external collisions).
   - `isitsolved`: `"0812.4848"` -> only `IIS-C-3011` (our own `#158`).
   - `ECCC 2026`: `0` hits; live `arXiv`: only `0812.4848v3` and unrelated control/vision papers.
   - `google_search` (3 fresh queries covering `SAT({G, U}, L_0)`, `2603.05055`, `Bauland constant-free PSPACE`) -> **`0` prior resolutions**.

## Uncovered Gaps (Flagged for Gate 3)

- `6` OA-only non-S2 citers (`OA=60` vs `S2=54`), `Containment of Conjunctive LTL Queries` (2025) full PDF, and `S2 ARXIV:0812.4848` (`429`; DOI `S2=54/54` cleared).
- Explicitly excluded: pure-`{G}`/`{G, X}` over `L_0`, the `8` `U`-without-`G` cells over `L_0`, past-only `S`-without-`U` cells, and Report `#158`'s `26` cells.
