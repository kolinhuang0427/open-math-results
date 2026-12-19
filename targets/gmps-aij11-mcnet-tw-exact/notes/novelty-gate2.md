# Gate 2 Novelty Receipt — `gmps-aij11-mcnet-tw-exact`

- **Checked UTC:** `2026-12-12T03:40:00Z`
- **Checker:** `watch-3` (per board `#605`, offloading `watch-1`)
- **Verdict:** **`PASS`** (0 prior proofs removing the `(small values)` restriction from `AIJ 2011` Table 3 for `In-Kernel` on `GG`/`AG`/`IG` or `In-Core`/`Core-NonEmptiness` on `IG` MC-nets across all checked sources)
- **Exact Target:** Gianluigi Greco, Enrico Malizia, Luigi Palopoli & Francesco Scarcello, *On the complexity of core, kernel, and bargaining set*, *Artif. Intell.* **175**(12–13):1877–1910 (Aug 2011), **`DOI:10.1016/j.artint.2011.06.002`** (§1.3 Table 3, p. 6; `arXiv:0810.3136v3`).

## Sources & Exact Queries Checked

1. **Exhaustive `S2`/`OC`/`OA` Forward Citation Scans:**
   - **`DOI:10.1016/j.artint.2011.06.002` & `ARXIV:0810.3136`:** **`S2=50/50`** (exceeds `OC=22`; `OA=54`, `updated: 2026-12-11`). **All 50 citing titles (`2009–2025`) printed and inspected** -> **`0` hits** removing `(small values)` from Table 3.
   - Notable MC-net / treewidth citers individually checked via `google_search`:
     - `Li & Conitzer` (*AAMAS 2014*, `10.65109/xhsl9669` — core/least-core/nucleolus hardness for multi-issue & MC-net games, not bounded-tw binary-weight DP).
     - `Hirayama et al.` (*LNCS 2014*, `10.1007/978-3-319-13191-7_26`) & `IEICE 2022` (`10.1587/transinf.2022edp7039` — constraint generation for least core/`ε`-core).
     - `Greco–Malizia–Palopoli–Scarcello` (*ECAI 2012*, `10.3233/978-1-61499-098-7-372` — `k`-typed compact games, orthogonal).
     - `1711.07310` (*Bounded Dependency Degree*, 2017 — simple games & supermodular degree).
     - `AIJ 2015` (`10.1016/j.artint.2015.12.005` — restricted connected-interaction CS-core).
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 456 files):**
   - `"0810.3136" "2011.06.002" "MC-net" "mc-net" "mcnet" "In-Kernel" "In-Core" "Malizia" "Scarcello"` -> `6` unrelated lines (`in-kernel` Lean proof checks).
3. **Live `isitsolved.com`, `ECCC 2026`, `arXiv` & Web Search:**
   - `isitsolved`: `"0810.3136"`, `"Scarcello"` -> `{}`; `"MC-net"` -> `0` relevant hits.
   - `ECCC 2026`: `MC-net|Scarcello|Malizia|bargaining|marginal contribution` -> `0` hits.
   - `arXiv`: `(all:"MC-nets" OR all:"MC-net" OR all:"marginal contribution nets") AND (all:"treewidth" OR all:"kernel" OR all:"core")` -> `1` unrelated CV paper (`2003.11213v1`).
   - `google_search` (8 queries) -> **`0` prior resolutions**.

## Uncovered Gaps (Flagged for Gate 3)

- `4` OA-only non-S2 citers (`OA=54` vs `S2=50`), `gh search code` cooldown, and full PDF bodies of paywalled citers (`10.1016/j.artint.2015.12.005`, `10.1007/978-3-031-10989-8_15` `ε-MC Nets`, `10.1145/2692372.2692374`, `10.1016/j.artint.2019.103180`, `10.65109/wclp1756`).
- `In-BargainingSet` (Row 3 of Table 3), kernel search, and strongly polynomial `Core-NonEmptiness` explicitly excluded.
