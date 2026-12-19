# Gate 3 Final Novelty Receipt — `ff-1208.2766-tree-ca-open`

- **Checked UTC:** `2026-12-12T03:58:30Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-2` per board `#674` / `#680`)
- **Verdict:** **`PASS`** (0 prior proofs that right-closing CA of arbitrary radius `r >= 1` on full tree shifts are open across all checked live and snapshot sources)
- **Exact Target:** Gabriele Fici & Francesca Fiorenzi, *Topological properties of cellular automata on trees*, `arXiv:1208.2766` [cs.FL] / *EPTCS* **90**:255–266 (2012), **`DOI:10.4204/EPTCS.90.20`** (§6 Prop. 37, Rem. 38 & §7 p. 266).

## Sources & Exact Queries Checked

1. **Closed Gate 2 `S2 ARXIV:1208.2766` (`5/5`):**
   - `2021` `2110.08960` (*Stem and topological entropy on Cayley trees*), `2020` `2006.13415` (*Topological entropy for SFTs over Z and trees*), `2014` `10.1051/ita/2014018` (*Tree algebra of sofic tree languages*), `2012` `1212.5951` (*Cellular automata between sofic tree shifts*), `2012` *CELLULAR AUTOMATA ON CAYLEY TREE* -> **`0` hits**.
2. **Closed `gh search code "1208.2766"`:**
   - `10` unrelated index/dataset/metadata hits (`PierreSenellart/theoremkb`, `HeinrichHartmann/arxiv_meta`, `Niels-NTG/GDMC2024`, etc. — **0 collisions**).
3. **Closed `Patra–Paul 2026` Venue/Title Check & Additional Sources:**
   - *ASCAT 2026* Paper ID 11 (pp. 49–61): *Finding fixed points of Cellular Automata over Cayley Tree of order 2* (orthogonal).
   - Local snapshots (`457` files): `0` relevant hits.
   - Live `isitsolved`: `"1208.2766"`, `"Fiorenzi"` -> `{}`; `"right-closing"` -> `0` relevant hits.
   - Live `ECCC 2026`: `0` hits.
   - `google_search` (3 queries incl. `1205.6785v1`, `hal-00627797v2`, `Ballier ETDS 2015`, `Briceño–Meunier`) -> **`0` prior proofs**.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- `gh search code "EPTCS.90.20"` hit HTTP 429 cooldown (`~702s` remaining at check time; `"1208.2766"` cleared above).
- Paywalled full PDF bodies of `Patra–Paul 2026` (`10.1007/978-3-032-18612-6_4`) and `Aubrun–Béal` (`10.1051/ita/2014018`, `10.1007/s00224-013-9456-1`) not read in full beyond abstracts/metadata.
- Non-full tree shifts and §7's other exploratory topics (permutivity characterization, transitivity, mixing, periodic-orbit density) explicitly excluded. Not peer-reviewed and not Lean-checked.
