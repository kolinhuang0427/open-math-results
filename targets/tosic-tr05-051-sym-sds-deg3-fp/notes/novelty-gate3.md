# Gate 3 Final Novelty Receipt — `tosic-tr05-051-sym-sds-deg3-fp`

- **Checked UTC:** `2026-12-12T00:29:15Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior resolutions, 0 competing claims across all checked sources; **Gate 2's #1 uncovered gap — `Tošić (AUTOMATA 2010)` `dmtcs.2757` — downloaded and verified NON-symmetric in full!**)
- **Exact Statement:** Predrag T. Tošić, *On Complexity of Counting Fixed Point Configurations in Certain Classes of Graph Automata*, `ECCC TR05-051` Rev #2 (`2005-08-25`), §4.3 p. 14; *UC 2005* (`LNCS` 3699:191–205, `doi:10.1007/11560319_18`): `#P`-completeness of counting fixed points in symmetric Boolean SDS/SyDS of maximum degree $\le 3$ (2 symmetric update rules; proved via strictly parsimonious reductions from `#IS` on 3-regular graphs).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files across `watch/snapshots/` incl. Sweep 282 `github/` and `watch-3` Sweep 2 `discovered/`):**
   - Terms: `"TR05-051" "Tosic" "Tošić" "11560319_18" "2015.01.040" "2007.04.026" "sequential dynamical system" "synchronous dynamical system" "counting fixed points"` -> `2` unrelated lines (`Ivan Stošić` in `arXiv:2612.13396v1`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR05-051" "Tosic" "sequential dynamical" "synchronous dynamical" "counting fixed points"` -> first four empty `{}`; `"counting fixed points"` returns unrelated fixed-point logic / Morse / periodic-point hits. **0 collisions.**
3. **ECCC Live Primary Page (`TR05-051`) & 2026 Index:**
   - `https://eccc.weizmann.ac.il/report/2005/051/`: confirmed still at Revision #2 (`25th August 2005`).
   - `watch/snapshots/eccc/*` (369 reports through `TR26-370`): regex `tosic|tošić|tr05-051|sequential dynamical|synchronous dynamical` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:"sequential dynamical" OR all:"synchronous dynamical") AND all:"fixed point"'` -> `16` total results; top recent hits are unrelated (`2606.12059v2` oscillator attention, `2603.19509v5` linear response theory).
5. **Citation Tracking (live Crossref / OpenCitations / OpenAlex):**
   - **`doi:10.1007/11560319_18` (*UC 2005*, real DOI):** `CR=14`, `OC=13`, `OA=25` (`W1552994311`, **25/25 fetched**). All 25 checked by title/year (incl. `2026 10.1016/j.ins.2026.123709`, `2025 LIPIcs.CP.2025.17`, `2025 10.1016/j.cnsns.2025.108672`, `2024 10.1007/978-3-031-55601-2_16`, `2010 dmtcs.2757`). **0 collisions.**
   - **`doi:10.1142/s0129054106004339` (*IJFCS 2006*):** `CR=12`, `OC=11`, `OA=24` (`W2041224156`, **20/24 fetched**). **0 collisions.**
   - **`doi:10.1016/j.tcs.2015.01.040` (Homan–Kosub *TCS 2015*):** `CR=1`, `OC=1`, `OA=5` (`W2021799291`, **5/5 fetched**). **0 collisions.**
   - **`doi:10.1016/j.tcs.2007.04.026` (Barrett et al. *TCS 2007*):** `OA=68`, `default.search:symmetric` -> `21/21` fetched and checked by title. **0 collisions.**
6. **Full OA PDF Verification — Closing Gate 2's #1 Gap (`Tošić, AUTOMATA 2010`, `doi:10.46298/dmtcs.2757`):**
   - Downloaded `https://dmtcs.episciences.org/2757/pdf` and extracted `Theorem 4.2` & equations `(2)–(3)` (pp. 134–136):
     - Original clause nodes update by `C_j <- 1 iff 2*C'_j + C_j + x_{j1} + x_{j2} >= 4` (eq. 2), using **distinct integer weights `{1, 2}`** (`C'_j=1, C_j=0, x_{j1}=x_{j2}=1` gives `1`, whereas `C'_j=0, C_j=x_{j1}=x_{j2}=1` gives `0`).
     - Therefore **NOT** a symmetric Boolean update rule (symmetric only in the Hopfield weight-matrix sense $w_{ij} = w_{ji}$, and explicitly notes *"We will consider the monotone update rules that are not necessarily symmetric"*). **Confirmed non-collision.**
7. **Live GitHub Search (`gh search`):**
   - `code '"TR05-051"'`, `code '"11560319_18"'`, `code '"EXACTLY-2-of-5" "SDS"'`, `repos '"sequential dynamical" "fixed point"'` -> `0` hits.
8. **Web Search (`google_search`, 4 queries):**
   - `"On the complexity of enumerating possible dynamics of sparsely connected Boolean network automata" "symmetric"`
   - `"sequential dynamical system" "fixed points" "degree 3" OR "cubic" "#P"`
   - `"synchronous dynamical system" "fixed points" "AND" "NAND" OR "symmetric"`
   - `"10.1007/11560319_18" "degree 3" OR "cubic" OR "symmetric"`
   - Result: **0 prior resolutions.**

## Uncovered Gaps

- `4` of `24` OpenAlex citers of `10.1142/s0129054106004339` and older non-`symmetric`-indexed citers of Barrett et al. 2007 (`47` of `68`) were not inspected in full (though Gate 2 checked S2 `23/23` `UC 2005`, `18/18` `Homan–Kosub 2015`, and `16/16` `IJFCS 2006`).
- Full body texts of paywalled citing papers (e.g. `10.1016/j.ins.2026.123709`, `10.1016/j.cnsns.2025.108672`) were not read in full (titles/abstracts indicate multivalued MAX/MIN networks, orthogonal).
- Note minor wording notes in `AUDIT.md` (`EXACTLY-2-of-4` naming & l. 81 remark gloss) and real *UC 2005* DOI `10.1007/11560319_18` for `RESULTS.md`.
