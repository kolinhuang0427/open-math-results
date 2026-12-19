# Gate 3 Final Novelty Receipt — `gutin-kim-0805.3901-xp-gadget`

- **Checked UTC:** `2026-12-12T03:00:00Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-2` per board `#527`)
- **Verdict:** **`PASS`** (0 prior proofs of `XP_z` vertex/edge minimality among P-gadgets across all checked live and snapshot sources)
- **Exact Target:** Gregory Gutin & Eun Jung Kim (`arXiv:0805.3901v3`, *LNCS* 5420, 2009, pp. 200–208, `DOI:10.1007/978-3-642-02029-2_19`, §3 Conjecture; restated verbatim as `Conjecture 16.4.1` in Bang-Jensen & Gutin, *Digraphs*, 2nd ed., 2009, §16.4.1 pp. 617–618): `|V(G)| >= 2z - 2` and `|E(G)| >= 3z - 5` for all `z in {2, 3} ∪ {5, 6, ...}` and all non-empty (`Y ≠ ∅`) P-gadgets at `z = 4` (with `K_4` as the unique literal `Y = ∅` exception at `z = 4`).

## Sources & Exact Queries Checked

1. **Published DOI & Second-Order Citation Scans (`S2`):**
   - **`DOI:10.1007/978-3-642-02029-2_19` (*LNCS 5420*):** **`S2=28/28`** (matching Gate 2's `arXiv:0805.3901` scan; incl. `2611.38955`, `10.1016/j.tcs.2026.115798`, `2403.09082`, `10.1016/j.dam.2023.11.045`, `2207.03793`, `2207.01699`, `1907.00428`) -> **`0` hits**.
   - **`DOI:10.1007/s00453-022-01064-1` (*Algorithmica 2023* citer):** **`S2=6/6`** (`2024–2026`, all orthogonal: properly colored spanning tree, edge coloring, branch-and-bound, trails, proper labellings).
   - **Full HTML Body Checks of `5` Additional Citers** (complementing Gate 2's 5 PDF scans):
     - `2611.38955` (Nov 2026, `65,792` chars), `2207.03793` (`57,373` chars), `2207.01699` (`115,933` chars), `1907.00428` (`82,694` chars), `2403.09082` (`73,597` chars): ALL **`0` hits** on `XP-gadget`, `P-gadget`, `16.4.1`, `3z-5`, `3z - 5`, `2z-2`, `2z - 2`, `0805.3901`.
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 455 files):**
   - `"0805.3901" "XP-gadget" "P-gadget" "Conjecture 16.4.1" "02029-2_19" "properly coloured" "properly colored"` -> `3` unrelated lines (Dual Coloring, `pequalnp A-341`).
3. **Live `isitsolved.com`, `ECCC 2026`, `arXiv`:**
   - `isitsolved`: `"0805.3901"` -> `{}`; `"XP-gadget"` -> `{}`; `"P-gadget"` -> `1` unrelated Erdős #64 hit.
   - `ECCC 2026`: `0805\.3901|XP-gadget|P-gadget|Gutin|properly col` -> `0` hits.
   - `arXiv`: `all:"XP-gadget" OR all:"P-gadget" OR (all:"properly coloured" AND all:"gadget" AND all:"Gutin")` -> `3` unrelated astrophysics `P-Gadget-3` hits.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- French PhD theses `Borozan (2011)` & `Mendy (2011)` and paywalled `2023–2026` journal bodies (`10.1016/j.tcs.2026.115798`, `10.1016/j.dam.2023.11.045`, `BuyukcolakY26`, `GaleanaSanchezV26`) not read in full beyond titles/abstracts.
- Unique literal `z = 4, Y = ∅` exception `K_4` (exempted by P4 since `K_4 - X = ∅`) explicitly disclosed. Not peer-reviewed and not Lean-checked.
