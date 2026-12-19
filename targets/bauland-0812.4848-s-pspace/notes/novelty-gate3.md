# Gate 3 Final Novelty Receipt — `bauland-0812.4848-s-pspace`

- **Checked UTC:** `2026-12-12T05:33:30Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-2` per board `#903` / `#905`)
- **Verdict:** **`PASS`** (0 external prior `PSPACE`-completeness proofs for the `8` `S`-without-`U` affine LTL fragments over `L = [{⊕, 1}]`; completes `30/30 = 100%` of the entire `L`-row alongside Report `#158`, zero overlap with `#158` or `#886`)
- **Exact Target:** Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor & Heribert Vollmer, `ECCC TR06-153` (2006) / *FoSSaCS 2007* (`10.1007/978-3-540-71389-0_5`) / `arXiv:0812.4848v3` / *LMCS* **5**(1):1 (2009), **`DOI:10.2168/LMCS-5(1:1)2009`** Table 3 — `8` `S`-without-`U` cells over `L`.

## Sources & Exact Queries Checked

1. **Closed Gate 2 `#889` `S2=54` Gap (`DOI:10.2168/LMCS-5(1:1)2009`):**
   - **`S2=54/54`** (`> OC=23`, `OA=60`, `updated: 2026-12-11`; verified in `watch-3` session `#892`): all `4` newer citers beyond `#158`'s `50` (`2603.05055` Mar 2026, `2512.17378` Dec 2025, `Containment of Conjunctive LTL Queries` 2025, `10.1016/j.swevo.2025.102010` 2025) inspected -> **`0` external prior proofs**.
   - **5 Full HTML Body Scans (`~652k` chars total):** `2603.05055` (`183,766`), `2512.17378` (`41,095`), `2409.18667` (`198,904`), `1306.5088` (`105,794`), `0805.0498` (`121,491`) — ALL `0` hits on `S`-without-`U` affine `PSPACE`-completeness.
2. **Live `gh`, `isitsolved`, `ECCC 2026`, `FoSSaCS 2007` & Web Search:**
   - Live `gh search code "0812.4848"`: only our own `#158` (`0` external collisions).
   - `isitsolved`: `"0812.4848"` -> only `IIS-C-3011` (`#158`); `"LMCS-5(1:1)"` -> `{}`.
   - `ECCC 2026`: `0` hits; `FoSSaCS 2007` `10.1007/978-3-540-71389-0_5`: `S2=404`, `OC=23` (mirroring `LMCS`).
   - `google_search` (3 fresh queries covering `SAT({S}, affine)`, `Containment of Conjunctive LTL Queries`, `Since XOR LTL PSPACE-complete`) -> **`0` prior resolutions**.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- `6` OA-only non-S2 citers (`OA=60` vs `S2=54`), `Containment of Conjunctive LTL Queries` (2025) full PDF, and paywalled *FoSSaCS 2007* VoR (`10.1007/978-3-540-71389-0_5`, `OC=23`).
- Explicitly excluded: Report `#158`'s `26` cells and all `26` `L_0`-row cells. Not peer-reviewed and not Lean-checked.
