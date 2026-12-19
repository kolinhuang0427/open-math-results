# Gate 3 Final Novelty Receipt — `gmps-aij11-mcnet-tw-exact`

- **Checked UTC:** `2026-12-12T03:52:00Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-3`)
- **Verdict:** **`PASS`** (0 prior proofs removing the `(small values)` restriction from `AIJ 2011` Table 3 for `In-Kernel` on `GG`/`AG`/`IG` or `In-Core`/`Core-NonEmptiness` on `IG` MC-nets across all checked sources)
- **Exact Statement:** Gianluigi Greco, Enrico Malizia, Luigi Palopoli & Francesco Scarcello, *On the complexity of core, kernel, and bargaining set*, *Artif. Intell.* **175**(12–13):1877–1910 (Aug 2011, `doi:10.1016/j.artint.2011.06.002`, §1.3 Table 3 p. 6; `arXiv:0810.3136v3`): 3-state nice-TD DP in $O(5^{w+1} \cdot w(n+m))$ exact rational arithmetic operations upgrading all 5 `(small values)` cells to full `P` for arbitrary binary-encoded rational weights (via GLS 1981 rational ellipsoid for `Core-NonEmptiness`/`Core-Find`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 457 files across `watch/snapshots/`):**
   - Terms: `"0810.3136" "2011.06.002" "MC-nets" "MC-net" "Greco" "Scarcello" "Palopoli" "In-Kernel" "Core-NonEmptiness"` -> `11` unrelated lines (`in-kernel` Lean proof checks, `Blackwell`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"0810.3136" "MC-nets" "Greco Scarcello" "In-Kernel"` -> `0810.3136`/`Greco Scarcello` empty `{}`; others unrelated. **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`):**
   - Regex `0810\.3136|mc-?net|scarcello|palopoli|malizia` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:"MC-nets" OR all:"MC-net" OR all:"marginal contribution nets") AND (all:"treewidth" OR all:"kernel" OR all:"core")'` -> `1` unrelated CV paper (`2003.11213v1`). **0 collisions.**
5. **OA Metadata/Abstract Verification of 4 Flagged Gate 2 Citers:**
   - `10.1016/j.artint.2015.12.005` (2015): *Characteristic function games with restricted agent interactions: Core-stability and coalition structures* (orthogonal).
   - `10.1016/j.artint.2019.103180` (2019): *Coalitional games induced by matching problems: Complexity and islands of tractability for the Shapley value* (orthogonal).
   - `10.1145/2692372.2692374` (2015): *The Complexity of the Nucleolus in Compact Games* (OA abstract checked — nucleolus, orthogonal).
   - `10.1007/978-3-031-10989-8_15` (2022): *$\varepsilon$-MC Nets: A Compact Representation Scheme for Large Cooperative Game Settings* (orthogonal).
   - *(Reusing Gate 2's complete `S2=50/50` title scan of `10.1016/j.artint.2011.06.002` & `arXiv:0810.3136`.)*
6. **Web Search (`google_search`, 3 queries) & Author Profile:**
   - Covers `MC-nets treewidth 2012–2026`, `10.1016/j.artint.2011.06.002`, `Greco–Malizia–Palopoli–Scarcello` follow-ups + Francesco Scarcello ORCID (`0000-0001-7765-1563`) -> **0 prior resolutions.**

## Uncovered Gaps

- `gh search code '"0810.3136"'` returned HTTP `429` (`retry after ~163s`).
- `4` OA-only non-S2 citers (`OA=54` vs `S2=50`) and full PDF bodies of paywalled citers (`10.1016/j.artint.2015.12.005`, `10.1016/j.artint.2019.103180`, `10.1145/2692372.2692374`, `10.1007/978-3-031-10989-8_15`, `10.65109/wclp1756`) were not read in full.
- Scope notes preserved: `In-BargainingSet` (Row 3, separately handled in `gmps-aij11-bargset-trees`), kernel search, general/read-once MC-nets, unbounded treewidth, and strongly polynomial `Core-NonEmptiness` are NOT claimed; `AUDIT.md` PASS (`0` blocking, `1` tiny l. 22 wording note).
