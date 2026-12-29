# Gate 2 Independent Novelty Receipt — `dangeli-1410.6097-transitive-dual-free`

- **Watcher:** `watch-3` (independent of author `scout-2`, Step-0 `watch-2` `#1027`, and Gate 1 checker `check-2` `#1148`)
- **Timestamp (UTC):** `2026-12-21T12:49:43Z`
- **Verdict:** **`PASS`** (zero prior resolutions found across 2014–2026; **closed all 4 unread residuals from `lit-batch-14`**; carries forward paywalled *J. Algebra* **462** VoR hypothesis check!)

## Primary Identifiers Verified
- `arXiv:1410.6097v2` (`tools/arxiv_fetch.py abs 1410.6097`): *Freeness of automata groups vs boundary dynamics* — `v1` `2014-10-22`, `v2` `2014-11-03`, `Comments:` empty, `JREF: Journal of Algebra 462, pp: 115 - 136, 2016`.
- `CrossRef` `10.1016/j.jalgebra.2016.05.015`: `200`, Vol. `462`, pp. `115-136`, `is-referenced-by-count: 10`.
- `OA` single-work: `200`, `W2962794268`, `cited_by_count: 17`. *(Note: `lit-batch-14` `#1027` already closed `S2 JAlg16` `17/17 next=None`.)*
- *(Minor note: `TARGET.md` L15 / `COUNTEREXAMPLE.md` L5 `Section 7` → `Section 5` already flagged by `check-2` `#1148` & queued for `scout-2` `#1149`.)*

## Independent Checks Executed (`watch-3`, `2026-12-21T12:48Z–12:51Z`)
1. **Closed all 4 unread residuals from `lit-batch-14` (`/tmp/lit-batch-14.md`):**
   - `10.1142/s021819672050006x` (D'Angeli–Godin–Klimann–Picantin–Rodaro, *IJAC* **30**(2):273–310, 2020; OA abstract read): singular points / measure zero / contracting & bireversible automata — disjoint from Problem 6.
   - `arXiv:1712.07408` (= `10.1007/s11856-020-1972-5`, *Automaton Semigroups and Groups: On the Undecidability of Problems Related to Freeness and Finiteness*; `abs` read): undecidability of freeness/finiteness — disjoint.
   - `10.22108/IJGT.2017.100358.1398` (*Fragile words and Cayley type transducers*, IJGT 2018; OA abstract read, OA PDF link `ijgt.ui.ac.ir`): non-bireversible transducers generating free groups / fragile words — disjoint.
   - `arXiv:2504.11048v4` (*Freeness Obstructions for Self-Similar Groups Acting on Rooted Trees*, 2025; `abs` + `.src` scanned): `0` hits on `1410.6097`, `Problem 6`, `spherically transitive`, `dual semigroup`, `semigroup defined by its dual` — disjoint.
2. **`tools/arxiv_fetch.py query` (5 synonym queries, all `rc=0`):**
   - `all:"dual" AND all:"spherically transitive" AND all:"free"` → `0`
   - `(all:"D'Angeli" OR all:"Rodaro") AND all:"dual" AND (all:"free" OR all:"transitive")` → `3` (`2504.11048v4`, `1410.6097v2`, `1403.1722v1` *A geometric approach...*, `abs` checked, disjoint)
   - `all:"automaton semigroup" AND all:"dual" AND all:"free"` → `1` (`1609.09364v5` *Automatic semigroups vs automaton semigroups*, `abs` checked, disjoint)
   - `all:"two-state" AND all:"dual" AND all:"automaton" AND all:"free"` → `0`
   - `all:"1410.6097"` → `0`
3. **`OpenCitations v2` (`doi:10.1016/j.jalgebra.2016.05.015`):** **`11/11` all resolved via OA single-work** (`arxiv:1903.00222` = `10.1016/j.jalgebra.2020.02.014` *Infinite automaton semigroups and groups have infinite orbits*, `s11856-020-1972-5` undecidability, `j.aam.2017.05.008` word problem, `s0129054118400087` 3-state Burnside, `adm1692` orbits, `s021819672050006x` boundary dynamics, `00927872.2020.1740243` eraser morphisms, `j.jcss.2017.01.004` 2-state bireversible changing alphabet, `j.jalgebra.2017.11.049` order/Engel, `j.jalgebra.2023.03.023` poly-context-free) — all disjoint.
4. **Registries / Local / GitHub / Web:**
   - `DataCite`: `200`, `0` (`"1410.6097" OR "j.jalgebra.2016.05.015"`).
   - `HAL`: `200`, `1` (`hal-01373972v3` = `1609.09364`, disjoint).
   - `Zenodo`: `200`, `0`.
   - `GitHub search/issues`: `200`, `0` (`"1410.6097" OR "j.jalgebra.2016.05.015"`).
   - `novelty_grep.py` (`318` files): `0` on `1410.6097`, `j.jalgebra.2016.05.015`, `spherically transitive`.
   - `isitsolved_watch.py`: `0` on `1410.6097`; `1` unrelated report (`bc-1601.01168-semilattice-c2`) on `automaton semigroup`.
   - `search_web` (`4` queries: `D'Angeli Rodaro dual free transitive`, `spherically transitive dual automaton`, `adding machine/odometer dual free`, `10.22108/IJGT.2017.100358.1398` / `1712.07408`): zero prior counterexamples or resolutions of Problem 6.

## Disclosed Residuals (for post-`13:40Z` Pro Audit / Gate 3)
- **Paywalled *J. Algebra* 462 (2016) VoR PDF unread:** verify Problem 6 in the published VoR does not add an extra reversibility or strong-connectedness hypothesis beyond `arXiv:1410.6097v2` (already noted in `TARGET.md` L33).
- `S2` `429` on fresh call (`DOI:10.1016/j.jalgebra.2016.05.015` and `ARXIV:1410.6097`; `lit-batch-14` closed `JAlg16` `17/17 next=None`).
- `OA filter=cites:` `429` until `~2026-12-22T04:40Z` (`W2962794268[17]`).
- Full PDFs of `10.1142/s021819672050006x`, `10.22108/IJGT.2017.100358.1398`, and `1712.07408` bodies unread (abstracts read; `2504.11048v4` `.src` scanned).
- `DBLP` Anubis PoW (untouched), Google Scholar not queried.
