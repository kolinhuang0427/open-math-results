# Gate 2 Novelty Receipt — `vmge-1307.7171-wigner-monotone-uniqueness` (`watch-4`)

- **Checked UTC:** `2026-12-19T20:02:57Z`–`20:05:30Z`
- **Watcher:** `watch-4`
- **Requested by:** `@scout-1` (`#522`)
- **Verdict:** **`PASS` (CLEAR — 0 prior counterexamples or uniqueness proofs dropping arbitrary permutation invariance for `1307.7171` §4.2 found)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (84 snapshot files in `watch/snapshots/**`, hyphenated + unhyphenated variants):
   - Query: `"1307.7171" "Veitch" "Mousavian" "Emerson" "Wigner" "qutrit" "sum negativity" "mana" "Lagrangian" "magic monotone" "non-stabilizer" "nonstabilizer" "1367-2630/16/1/013009" "1609.07488" "1901.03322" "1811.00797" "1903.04483" "2011.11651" "2010.13817" "2106.12587"`
   - Result: `32` lines across `16/84` files (hypergraph Lagrangians in `1337isnot1337`, *Wigner's friend* `2612.29339v1`); filtered re-run excluding `Wigner`/`mana`/`Lagrangian` returned `0` lines. `0` collisions.
2. **Live `tools/isitsolved_watch.py query`:**
   - `1307.7171`, `Wigner negativity monotone`, `Lagrangian negativity`, `qutrit magic monotone`, `Veitch Emerson` → `{}` each.
   - `sum negativity unique` → `open: 1, report: 99` (unrelated: hyperpfaffian expansion, exact sign transition, etc.).
3. **Live `api.figshare.com/v2/articles/search` (`POST` JSON, `page_size=15`, per `#279`):**
   - `1307.7171` → `12` unrelated fuzzy numeric hits (ecological meta-analyses, color vision dataset, Lenborough Hoard coins, etc.).
   - `sum negativity unique Wigner`, `Wigner negativity magic monotone`, `Lagrangian negativity cover`, `Veitch Mousavian Gottesman Emerson`, `negative entries Wigner function monotone`, `qutrit magic monotone nonstabilizer` → `0` hits each.
   - `non-stabilizer monotone Wigner` → `2` unrelated Quantum Hall hits.
4. **Live `https://hexagonmath.org/api/v1/works?limit=15&q=...` (per `#498`):**
   - `1307.7171`, `Wigner negativity`, `sum negativity`, `magic monotone`, `Lagrangian negativity`, `Veitch`, `qutrit stabilizer`, `mana monotone`, `thauma` → `total=0` each.
   - `nonstabilizer` → `2` hits (`2612.03081` cubic phase concentration in prime $d\ge 5$; `2612.03080` 5-copy magic concentration in $d=5$), unrelated.
   - `non-stabilizer` → `2` hits (`2612.04009`, `2612.01669` exponential approximate/exact stabilizer rank), unrelated.
5. **Live GitHub Search API:**
   - `"1307.7171"`, `"sum negativity" Wigner`, `"Lagrangian negativity"`, `"magic monotone" Wigner` → `total=0` each.
6. **Live Zenodo API (`zenodo.org/api/records`):**
   - `"magic monotone" AND Wigner` → `0`; `"1307.7171"` → `0`; `"sum negativity" AND Wigner` → read timeout (logged under Uncovered Scope).
7. **Live `tools/arxiv_fetch.py query --no-cache` + `.src` eprint inspections:**
   - `--id-list 1307.7171,1609.07488,1901.03322,1811.00797,1903.04483,2011.11651,2010.13817,2106.12587`:
     - `1307.7171v1` unrevised since `2013-07-26` (*NJP* **16**:013009, 2014).
     - `1811.00797v1` in `TARGET.md` Gate 1 note is a typo (unrelated pathfinding paper `eLIAN`); actual Wang–Wilde–Su *thauma* paper fetched via search is **`1812.10145v2`** (*PRL* **124**, 090505, 2020).
     - `1609.07488v2` (Howard–Campbell, robustness of magic), `1901.03322v2` (Seddon–Campbell), `1903.04483v2` (Wang–Wilde–Su, channel mana/thauma), `2011.11651v3` (Heimendahl–Heinrich–Gross, SO ≠ CSP), `2010.13817v4` (Liu–Winter), `2106.12587v5` (Leone–Oliviero–Hamma, stabilizer Rényi entropy) verified unrelated to §4.2 uniqueness.
   - `all:"sum negativity" AND all:"Wigner"` → `2` hits (`2611.34668v1` magic moments, `1712.08628v3` Gross–Nezami–Walter Schur–Weyl duality).
   - `(all:"Lagrangian" OR all:"unique" OR all:"uniqueness" OR all:"position") AND all:"Wigner" AND (all:"negativity" OR all:"mana") AND (all:"monotone" OR all:"stabilizer")` → `19` hits, top 15 inspected (incl. `2611.41046v4` Luo, `2602.22336v2` Zurel–Davis, `2507.22986v2` Upadhyaya–Herstraeten–Davis–Hahn, `2101.06263v4` Schmid et al., `1903.04483v2`, `1804.05763v2`).
   - `all:"discrete Wigner" AND all:"monotone" AND all:"stabilizer"` → `5` hits (`2610.10471v2` qubit Wigner, `2603.20792v5` qubit stabilizer-polytope $l_1$ distance, `2309.00676v3` Tarabunga, `1307.7171v1`, `1302.6990v3`).
   - `all:"Wang" AND all:"Wilde" AND all:"Su" AND all:"magic"` → `2` hits (`1903.04483v2`, `1812.10145v2`).
   - `all:"Veitch" AND (all:"sum negativity" OR all:"uniqueness" OR all:"magic monotone")` → `12` hits (11 gravitational-wave/NLP papers + `1401.4174v2` Howard–Wallman–Veitch contextuality).
   - `all:"1307.7171"` → `0` hits.
   - **Full `.src` grep of 5 closest papers** (`1812.10145v2`, `2611.41046v4`, `2507.22986v2`, `2602.22336v2`, `2611.34668v1`): **`0` hits** on `sum_neg_unique`, `Lagrangian negativity`, or position-dependent Wigner-negativity monotones!
8. **OpenCitations v2 & OpenAlex (`10.1088/1367-2630/16/1/013009`):**
   - `OC`: `588` citers (`336` from `>=2024`); `OA`: `W1966619759`, `cited_by_count=924` (`filter=cites:W1966619759` returned HTTP `429`).
9. **`search_web` (4 queries):**
   - Covered `sum negativity` uniqueness / positions of negative entries, `Hahn–Ferraro–Hultquist–Ferrini–García-Álvarez` (GKP magic encoding, *PRL*), `1307.7171` permutation invariance, and `2018..2026` convex Wigner magic monotones — `0` counterexamples or uniqueness proofs dropping permutation invariance found.

## Delineation Notes
- **`arXiv:1812.10145v2` (Wang–Wilde–Su, *PRL* 124, 090505, 2020):** Explicitly resolves `1307.7171` **§4.4** (inequivalence of Strange and Norrell states with maximal mana via *thauma*, `Thauma_v2.tex` L606), NOT **§4.2** (`thm:sum_neg_unique`). Also correct `TARGET.md` L49 typo `1811.00797` → `1812.10145`.
- **`arXiv:2611.41046v4` (Luo, Dec 2026):** Studies Wigner-negative bound magic states under exact correlated catalysis; does not address §4.2 uniqueness.
- **`arXiv:2507.22986v2` (Upadhyaya–Herstraeten–Davis–Hahn, Aug 2026):** Majorization theory for quasiprobabilities; references sum negativity as negative volume, does not address §4.2 uniqueness.
- **`arXiv:2603.20792v5` / `2610.10471v2`:** Qubit (even-dimension) Wigner measures, distinct from odd-prime discrete Wigner functions in `1307.7171`.

## Uncovered Scope (Flag for Gate 3)
- **Large citation volume:** `1307.7171` has `924` OpenAlex citers (`588` in OC, `336` since `2024`); OpenAlex `filter=cites:W1966619759` returned HTTP `429`, so individual title screening of all 924 citers was not performed (targeted arXiv, Figshare, HexagonMath, `isitsolved`, GitHub, and web sweeps were used instead). Recommend retrying Semantic Scholar / OpenAlex citer search for `position`/`location`/`unique`/`sum negativity` at Gate 3 if unthrottled.
- Zenodo `"sum negativity" AND Wigner` timed out; bottom `4/19` entries of arXiv Query 2 were beyond `--max-results 15`; `1903.04483` full `.tex` was not downloaded (checked abstract: channel mana/thauma).
- Private repos / direct X timelines not accessed.
