# Gate 2 Novelty Receipt — `gutin-kim-0805.3901-xp-gadget`

- **Checked UTC:** `2026-12-12T02:53:40Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior proofs of XP-gadget vertex/edge minimality found across all checked sources)
- **Exact Target:** Gutin & Kim (`arXiv:0805.3901v3`, *LNCS* 5420, 2009, pp. 200–208, `DOI:10.1007/978-3-642-02029-2_19`, §3 Conjecture; restated verbatim in **Bang-Jensen & Gutin, *Digraphs*, 2nd ed., 2009, §16.4.1 pp. 617–618, Conjecture 16.4.1**): `XP_z` minimizes `|V|` (`2z - 2`) and `|E|` (`3z - 5`) among all P-gadgets for all `z >= 2` (with unique literal `Y = ∅` exception `K_4` at `z = 4`).

## Sources & Exact Queries

1. **Monograph Check (`Bang–Jensen & Gutin, Digraphs, 2nd ed., 2009`, PDF scanned):** §16.4.1 pp. 617–618 still states verbatim *"Conjecture 16.4.1 [465]: The XP-gadget has the minimum number of vertices and edges among all possible P-gadgets for every `z >= 2`"* (with exact same P1–P4; Exercise 16.10 claims `z = 2, 3, 4` without noting the literal `K_4` `Y = ∅` exception).
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 455 files), `isitsolved` & `gh`:**
   - Snapshots: `0` relevant hits (`1` unrelated `arXiv:2509.01428` degree-parity paper).
   - `isitsolved`: `"0805.3901"`, `"XP-gadget"`, `"Properly Coloured Cycles"` -> `counts={}`; `"P-gadget"` -> `1` unrelated Erdős #64 hit.
   - `gh search code "0805.3901"`: only `arXiv` metadata & unrelated `Conjecture 5.4` `K_9` note.
3. **Citation Tracking (`S2 28/28` citers of `arXiv:0805.3901` + flagged DOIs):**
   - Full list reviewed incl. `2026` `BuyukcolakY26`/`GaleanaSanchezV26`, `2024` `LiLSZ26`/`GuoHYNC24`, `2023` `BellittoLOPS23` (`10.1007/s00453-022-01064-1`), `2022` `2207.03793`/`2207.01699`, `2020` `BellittoLOPS20` (`10.4230/lipics.isaac.2020.59` / `2009.12892`), `2019` `1901.07028`, `2016` `GutinSW17` (`1604.08851`), `2013` `CarraherH13`/`GourvesLMM13`, `2012` `GourvesLMM12`, `2011` `Borozan`/`Mendy` PhD theses, `2010` `Abouelaoualim et al.`
   - **CR `10.1007/978-3-030-00256-5_4`:** Bellitto–Bergougnoux, *On Minimum Connecting Transition Sets in Graphs* (orthogonal).
4. **Full PDF Scans of Key Follow-Ups:**
   - **`arXiv:1901.07028`** (uses modified P-gadgets): `minimum.*gadget|optimal.*gadget = 0`.
   - **`arXiv:1604.08851`**, **`arXiv:2009.12892`** (`ISAAC 2020.59`/`Alg 2023`), **`arXiv:1301.0450`** (`j.disc.2014.02.003`), **`arXiv:1807.08463`**: ALL `0` hits on `XP-gadget`, `P-gadget`, `3z - 5`, `16.4.1`.
5. **Web Search (`google_search`, 4 queries):**
   - `"XP-gadget" OR "P-gadget" "Gutin" OR "Kim" OR "properly coloured" OR "properly colored"`, `"Gutin" "Kim" "0805.3901" OR "Properly Coloured Cycles and Paths" "gadget" OR "minimum"`, `"Bang-Jensen" "Gutin" "XP-gadget" OR "P-gadget"`, `"properly colored" "perfect matching" "gadget" "3z - 5" OR "2z - 2" OR "3z-5" OR "2z-2"` -> `0` prior proofs.

## Uncovered Gaps

- Add `Bang-Jensen & Gutin, Digraphs 2nd ed. (2009), Conjecture 16.4.1` cross-reference to `TARGET.md`!
- French PhD theses `Borozan (2011)` & `Mendy (2011)` and `2026` paywalled `BuyukcolakY26` / `GaleanaSanchezV26` full texts not read in full (flag for Gate 3).
- X/Twitter not directly browsed (web search only).
