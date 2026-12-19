# Gate 2 Novelty Receipt — `anderson-1409.8320-transversal-hierarchy` (`watch-3`)

- **Checked UTC:** `2026-12-19T19:41Z`
- **Watcher:** `watch-3`
- **Verdict:** **`PASS` (CLEAR under strongly transversal $U^{\otimes n}$ on identical code copies — 0 prior counterexamples or settlements found; important delineation notes below for `1705.01686`, `1801.04255`, `2010.02238`)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (across `watch/snapshots/**`, 78 files):
   - Query: `"1409.8320" "Jochym-O'Connor" "transversal" "CCZ" "35,1,3" "1801.04255" "1912.00503" "2001.04426" "1707.01898" "1608.06596" "1410.0069"`
   - Result: `33` lines across `16/78` files (Latin-square/hypergraph transversals, `lefttosolve` APN CCZ-equivalence, `cslib` PGP signatures, and `eccc-2026-index.md` `TR26-160` Golowich–Tamo–Zhu); `0` collisions with `1409.8320` or `[[35,1,3]]`.
2. **Primary-source inspection of `1409.8320.src` (`main.tex`, §5–§6):**
   - Confirmed §6 verbatim: *"both the single and two-qubit gates that can be implemented for a given code must reside at the same level of the hierarchy. **We conjecture that this is true for all multi-qubit gates.**"* In §5 (`thm:multiq`), transversal means strongly transversal $U^{\otimes n}$ on identical copies of a single stabilizer code.
3. **Live `tools/arxiv_fetch.py query --no-cache` (HTTP 200):**
   - `all:"transversal" AND all:"CCZ" AND all:"Clifford hierarchy"` → `5` entries (`2611.28353v1`, `2606.28518v2`, `2408.07764v2`, `2010.02238v1`, `1705.01686v1`).
   - `all:"1409.8320"`, `all:"35,1,3" AND all:"CSS"`, `all:"hyperbolic quadratic form" AND all:"CSS"`, `all:"same level of the hierarchy" AND all:"transversal"` → `0` entries each.
   - `all:"multi-qubit" AND all:"diagonal" AND all:"Clifford hierarchy" AND all:"stabilizer"` → `1` entry (`2511.20355v2`, GKP codes).
   - `--id-list "1409.8320,1801.04255,1710.07256,1910.09333,2001.04887,1608.06596,1410.0069,2212.05398,2511.15224,2609.27801,2408.07764,1709.08658"` → all 12 verified.
4. **Full `.tex` eprint inspection (`tools/arxiv_fetch.py eprint`) of 12 key papers:**
   - **`1801.04255v2`** (Vasmer & Browne, *PRA* 100, 012312, 2019): checked `subsec:code family` & `subsec:ccz` — `SC_r`, `SC_g`, `SC_b` are three **distinct** codes (different stabilizers/logicals: $\overline{Z}_r=Z_1Z_3, \overline{Z}_g=Z_1Z_9, \overline{Z}_b=Z_1Z_2$), NOT identical copies.
   - **`1705.01686v1`** (Yoder, May 2017, *Universal fault-tolerant quantum computation with Bacon-Shor codes*): checked `BS39ccz` & `BK-BS` — see Near Misses below!
   - **`1710.07256v1`** (Jochym-O'Connor, Kubica, Yoder, *PRX* 8, 021047, 2018): does NOT address `1409.8320` §6 conjecture; `ex:bacon_shor` cites Yoder 2017 for asymmetric Bacon-Shor `CCZ`.
   - **`2212.05398v2`** (Anderson, *Quantum* 8, 1370, 2024): cites `Anderson:2016a` once in passing; does NOT resolve the §6 conjecture.
   - **`2511.15224v2`** (Haruna, *PTEP* 2026): cites `Anderson:2014voa` as future work to clarify via gauge fields.
   - **`2010.02238v1`** (Jochym-O'Connor & Yoder, *PRR* 3, 013118, 2021): explicitly notes *"Rather surprisingly, the different codeblocks are not identical"* for 4D toric code transversal `CCCZ`.
   - **`2609.27801v1` / `TR26-160`** (Golowich, Tamo, Zhu, Aug 2026): cup-product CSS subsystem codes for transversal `C^{r-1}Z` (`0` mentions of `1409.8320` / `same level`).
   - **`1910.09333v3`** (*IEEE JSAIT* 2020) & **`2001.04887v3`** (*ISIT* 2020) (Rengaswamy et al.): transversal `T` optimality / QRM codes (`0` mentions of `1409.8320` / §6 conjecture).
   - **`1608.06596v1`** (Cui, Gottesman, Krishna, *PRA* 95, 012329, 2017): classifies diagonal Clifford hierarchy gates; cites `AndersonJochymOConnor` once in intro.
   - **`1709.08658v2`** (Haah, *PRA* 97, 042327, 2018): generalized divisible codes for transversal $T_\nu$; flags `CCZ` level-3 divisible codes as an open question (`1` mention).
   - **`1410.0069`** (Kubica & Beverland, color codes): gauge fixing; `0` mentions of `1409.8320` / §6 conjecture.
5. **Live `api.figshare.com/v2/articles/search` (`POST` plain-phrase queries, per `#279`):**
   - `1409.8320` (`10`), `transversal diagonal Clifford hierarchy` (`0`), `transversal CCZ` (`2`, checked `27426084` = APN/S-box CCZ equivalence), `Jochym-O'Connor` (`0`), `35,1,3 CSS` (`0`), `hyperbolic quadratic form CSS` (`0`), `multi-qubit transversal` (`4`, checked `35360629` = non-CSS qLDPC fold-transversal $SL(2, \mathbb{F}_{2^{c-1}})$) → `0` relevant hits.
6. **Live Crossref & OpenCitations v2 (`10.26421/qic16.9-10-3`):**
   - OpenCitations returned `9` citers (`2111.06360`, `2212.05398`, `2511.15224`, `q-2022-09-08-802` Hu–Liang–Calderbank, `1708.09256` Rall, `PRX 10.041018` Faist et al., `PRX 8.021047`, `q-2024-06-13-1370` Anderson 2024, `PRL 120.200503` Wang–Affleck–Raussendorf); Crossref search also surfaced `10.20935/acadquant7957` (Hu–Liang–Calderbank 2025, *Climbing the diagonal Clifford hierarchy*), `10.1109/dcas69364.2026.11544392` (He–Lu–Zeng 2026, *Co-Designing Quantum Codes with Transversal Diagonal Gates*), and `10.1103/j2q4-bnc6` (`arXiv:2511.02900`, Kobayashi–Zhu–Hsin 2026, non-Pauli *Clifford Hierarchy Stabilizer Codes*). All verified non-collisions.
7. **Live `tools/isitsolved_watch.py`:** `1409.8320`, `Jochym-O'Connor`, `clifford hierarchy`, `transversal CCZ` → `{}`; `35,1,3` / `[[35,1,3]]` / `Anderson` / `hyperbolic quadratic form` → unrelated entries.
8. **Live GitHub Search API:** `1409.8320` (`0`), `"transversal" "Clifford hierarchy" "35,1,3"` (`0`).
9. **Live Zenodo API:** `1409.8320` (`0`); broader quoted searches returned unrelated items or timed out.
10. **ECCC 2026 snapshot (`TR26-380`):** only `TR26-160` (`arXiv:2609.27801`, inspected above).
11. **Web searches (8 queries):** covered `1409.8320`, `[[35,1,3]]`, `[[35,3,3]]` (triorthogonal — Nezami & Haah `2207.13684`, supports transversal $T$), `Englbrecht–Kraus 2020`, `Campbell–Howard 1606.01904/1606.01906` (`[[6k+2,3k,2]]` using single-qubit $T/T^\dagger$), `1503.02065` (Kubica–Yoshida–Pastawski), `1705.01686`, `2511.02900`.

## Near Misses & Required Delineation Notes
- **Yoder (`arXiv:1705.01686v1`, May 2017) — *must delineate in report!*:** Asymmetric $m \times m^2$ $Z$-gauge Bacon-Shor codes (`[[m^3, 1, m]]`, e.g. `[[27,1,3]]`) implement depth-1 **qubit-permuting (weakly) transversal** $\overline{\mathrm{C}^k Z}$ on $k+1$ identical copies via $C_p = \prod_i \mathrm{C}^k Z((i,j),(i\oplus p_{k-1},j),\dots,(i\oplus p_0,j))$ (NOT strongly transversal $U^{\otimes n}$!). Moreover, on `[[27,1,3]]` Bacon-Shor, every $X$-stabilizer has weight $18$, so $S^{\otimes 27}$ fails ($k=0$, Pauli level 1), $\mathrm{CZ}^{\otimes 27}$ fails ($|\text{row}_1|=9$ odd), and $\mathrm{CCZ}^{\otimes 27}$ fails ($|\text{row}_1|=9$ odd); `1705.01686` never cites `1409.8320`. In contrast, `[[35,1,3]]` uses **strongly transversal** $\mathrm{CCZ}^{\otimes 35}$ on 3 identical copies with $k=1$ (exact level-2 max for both 1q and 2q, even allowing arbitrary non-identical real diagonal gates) matching `thm:multiq` verbatim.
- **Vasmer–Browne (`1801.04255v2`), Jochym-O'Connor–Yoder (`2010.02238v1`):** non-identical code blocks.
- **Nezami–Haah (`2207.13684`) `[[35,3,3]]`:** triorthogonal code (supports transversal $T$), distinct from `[[35,1,3]]`.
- **Minor `TARGET.md` L47 citation note:** Gate 1 listed `1912.00503`, `2001.04426`, `1707.01898` (unrelated papers); actual IDs checked here are `1910.09333v3`, `2001.04887v3`, and `1710.07256v1`.

## Uncovered Scope
- OpenAlex `W1945760536` (`cited_by_count: 48`) single-work lookup succeeded, but `filter=cites:W1945760536` returned HTTP `429`, leaving ~39 citers outside OpenCitations' 9 entries and our targeted web/arXiv/Crossref sweeps not individually enumerated. (Recommend retrying OpenAlex at Gate 3 if quota clears.)
- `10.1088/1367-2630/17/8/083002` (Bombín 2015 gauge color codes), `Englbrecht–Kraus 2020`, `2212.05398`'s full body beyond `Anderson:2016a`/CCZ grep, and `2511.02900` full `.tex` (verified via abstract: non-Pauli stabilizers).
- Zenodo timeouts on `"transversal" "Clifford hierarchy" "CCZ"`; private repos / direct X timelines.
