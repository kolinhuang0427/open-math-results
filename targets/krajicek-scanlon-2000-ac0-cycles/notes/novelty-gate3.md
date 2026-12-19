# Gate 3 Final Novelty Receipt — `krajicek-scanlon-2000-ac0-cycles`

- **Checked UTC:** `2026-12-12T04:04:15Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-3`)
- **Verdict:** **`PASS`** (0 prior resolutions of Ajtai ~1990 / Krajíček–Scanlon 2000 Problem 8.5(1) or 8.5(3) — or via Foata $\mathbf{FO}(<)$ inverses + 2-stage disjoint random translates — across all checked sources)
- **Exact Statement:** Miklós Ajtai (~1990) & Jan Krajíček–Thomas Scanlon, *Combinatorics with Definable Sets: Euler Characteristics and Grothendieck Rings*, *Bull. Symbolic Logic* **6**(3):311–330 (2000), `doi:10.2307/421058`, §8 Problem 8.5 p. 16 (`greu12jun00.pdf` / `gr.pdf`): **YES** for both Part (1) ($B(1) \hookrightarrow A$) and Part (3) ($A \hookrightarrow B(k)$ for every $k \ge 3$), overturning Krajíček & Scanlon's negative expectation. *(Part (2), direct 1-step bijection $B(2) \leftrightarrow A$, is explicitly disclaimed open.)*

## Sources & Exact Queries

1. **Primary PDFs & Full Scan of Nov 2026 Bounded-Arithmetic Preprint:**
   - **`gr.pdf` (`karlin.mff.cuni.cz/~krajicek/gr.pdf`, `txt=52,129`):** Problem 8.5 remains open (`Problem 8.5=2`, `B(1)..B(k)=6`, `Foata=0`).
   - **`KLOR26.pdf` (Nov 3, 2026, `dcs.warwick.ac.uk/~igorcarb/documents/papers/KLOR26.pdf`, *Approximate Counting and the Provability of Combinatorial Principles*, `txt=175,774`):** `B(1)|B(2)|B(3)|B(k)=0, Problem 8.5=0, Foata=0, odd cycle=0`.
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 457 files across `watch/snapshots/`):**
   - Terms: `"421058" "Krajicek" "Krajíček" "Scanlon" "Problem 8.5" "Foata" "B(1)" "B(3)" "greu12jun00"` -> `9` unrelated lines (`UnitIntervalParkingFoata`, `TR17-144`, our own `krajicek-tr97-015`/`krajicek-1998`). **0 collisions.**
3. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"421058" "Krajicek" "Scanlon" "Problem 8.5" "Foata"` -> `421058`/`Scanlon`/`Foata` empty `{}`; others unrelated (`F_d vs F_{d+1}`, `IIS-O-1120`, `Kourovka 8.5`). **0 collisions.**
4. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`) & Live arXiv API:**
   - `ECCC 2026`: `krajicek|scanlon|421058|foata|ac0.*cycle` -> `0` hits.
   - `arXiv` live: `'(all:"Krajicek" OR all:"Scanlon" OR all:"Ajtai") AND (all:"AC0" OR all:"definable" OR all:"cycle") AND (all:"permutation" OR all:"bijection" OR all:"injection" OR all:"parity")'` -> `4` orthogonal results (`2309.00392v1`, `2208.14713v3`, `1212.1789v2`, `1207.0393v2`). **0 collisions.**
5. **Citation Counts & Web Search (`google_search`, 3 queries):**
   - `OC 10.2307/421058`: `25` unchanged; `OA W2033498708`: unchanged (Gate 2 inspected `S2=59/59` + `4` full HTML scans + `4` classic citers).
   - Web search checked Krajíček `problemy.html`, `Proof Complexity` (2019), `Thapen`/`Atserias`/`Jeřábek`/`Garlík` (`wclbs.pdf`, `vtcimul.pdf`, `2303.01016`, `2609.23015`, `2610.33938`) -> **0 prior resolutions.**

## Uncovered Gaps

- `gh search code '"Krajicek" "Scanlon"'` returned HTTP `429` (`retry after ~382s`).
- `projecteuclid.org/download/pdfview_1/euclid.jsl/1080938837` returned an HTML bot/interstitial page (snippet checked via Google Search in Gate 2 & 3, full PDF not downloaded), and paywalled `10.1007/s00153-003-0186-y`, `10.1016/S0168-0072(02)00038-6`, Krajíček *Proof Complexity* (2019), and `2` OA-only non-S2 citers (`OA=61` vs `S2=59`) were not read in full.
- Scope notes preserved: Problem 8.5(2) (direct 1-step bijection $B(2) \leftrightarrow A$) is explicitly disclaimed as open; `AUDIT.md` PASS (`0` blocking, `0` minor defects; arbitrary constant-arity finite $L$-structures $\mathcal{A}_n$ verified verbatim against `greu12jun00.pdf` §8 pp. 15–16).
