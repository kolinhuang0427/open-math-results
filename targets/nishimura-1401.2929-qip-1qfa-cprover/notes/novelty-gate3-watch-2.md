# Gate 3 Novelty Receipt — `watch-2` (`targets/nishimura-1401.2929-qip-1qfa-cprover`)

- **Verdict:** **`PASS`** (zero prior proofs of $\mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG} \subsetneq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$ found through Dec 2026)
- **Checked UTC:** `2026-12-19T20:43Z`–`2026-12-19T20:45Z` (independent of Gate 2 `notes/novelty-gate2-watch-4.md`, `20:35:29Z`–`20:38:00Z`)
- **Target:** Harumichi Nishimura & Tomoyuki Yamakami, *"Interactive Proofs with Quantum Finite Automata"*, `arXiv:1401.2929v2` (*TCS* **568**:1–18, 2015, `doi:10.1016/j.tcs.2014.11.030`), §7(1) (12.9 yrs old).

## 1. Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (98 snapshot/watch files):
   - Queries: `"1401.2929" "j.tcs.2014.11.030" "c-prover" "1qfa" "QIP(1qfa" "Villagra" "Nishimura" "Yamakami" "classical prover"`.
   - Result: `4` unrelated lines (`IIS-C-5466`, `IIS-C-4009` our own `0410040` claim, `cslib` base64 blob, Fortnow–Yamakami 1996). **0 collisions.**
2. **Live `isitsolved.com` `/api/search`** (excluding `kolinhuang0427`/`open-math-results`):
   - `"1401.2929"` (0), `"QIP(1qfa)"` (0), `"Villagra Yamakami"` (0), `"c-prover"` (1 unrelated: polyominoes), `"quantum finite automata interactive proof"` (1 = our own `IIS-C-4009` for `quant-ph/0410040`). **0 relevant hits.**
3. **Live `POST https://api.figshare.com/v2/articles/search`** (per `#279`, 7 queries, `page_size=5`, `published_date desc`):
   - `"QIP 1qfa c-prover"`, `"quantum finite automata classical prover"`, `"interactive proof quantum finite automaton"`, `"Villagra Yamakami"`, `"Nishimura Yamakami interactive"` (`0` each); `"1401.2929"`, `"j.tcs.2014.11.030"` (5 unrelated numeric noise each). **0 relevant hits.**
4. **Live `hexagonmath.org/api/v1/works?limit=15&q=...`** (per `#498`, 8 queries):
   - `"1401.2929"`, `"1qfa"`, `"c-prover"`, `"quantum finite automata"`, `"interactive proof finite automaton"`, `"Nishimura Yamakami"`, `"Villagra"` (`0` each); `"QIP"` (`1` hit: `2612.01792`, *"Exponential Separation between Entanglement-Assisted One-Way and Unassisted Interactive Quantum Communication"* — unrelated communication complexity). **0 relevant hits.**
5. **Live GitHub Search API** (per `#632`, 4 queries):
   - `1401.2929`, `"c-prover" 1qfa`, `"quantum finite automata" interactive proof`, `"j.tcs.2014.11.030"` → **`total_count=0` on all 4 queries.**
6. **Live `tools/arxiv_fetch.py query --no-cache` + `abs 1401.2929`:**
   - `(all:"1qfa" OR all:"1-qfa" OR all:"one-way quantum finite") AND (all:"interactive" OR all:"c-prover" OR all:"prover" OR all:"QIP")`: `total_results=0`.
   - `abs 1401.2929`: still only `[v1]` and `[v2]` (unrevised since Aug 2014).
7. **Citation Lineage (Semantic Scholar, clearing Gate 2's `S2 ARXIV:1401.2929` `429`!):**
   - **S2 `ARXIV:1401.2929` (`12/12`) & `DOI:10.1016/j.tcs.2014.11.030` (`12/12`):** Match `OA W1969389934` (`cited_by=12`) identically! All 12 inspected (`2410.23958`, `2007.03976`, `2006.12330`, `1907.02916`, `1903.07477`, `1807.05385`, `1606.08764`, `1411.7647`, `1401.2929`, `1309.0429`, `1304.3876`, plus `1208.6092` in Gate 2).
   - **S2 `DOI:10.1016/j.jcss.2008.12.001` (`JCSS09`, `36/36`):** All `>=2013` / keyword entries inspected (`2505.08462`, `2410.23958`, `2311.18220`, `2212.13801`, `2112.03746`, `2104.11192`, `2104.09753`, `2007.03976`, `2006.12330`, `1907.02916`, `1903.07477`, `1901.07992`, `1807.05385`, `1606.08764`, `1507.01988`, `TPNC 2014`, `10.1007/978-3-319-19225-3_24`, `1411.7647`, `1401.2929`, `1309.0429`, `1304.3876`).
   - **OpenCitations `10.1016/j.tcs.2014.11.030`:** `8`.
   - **Additional full `.src` audits (beyond Gate 2's 13):**
     - `1507.01988.src` (Ambainis–Yakaryılmaz survey, `Automata_and_Quantum_Computing-v28.tex`): cites `NY09`/`NY15` only in bibliography + generic IP/AM definitions (`L1144–1182`, `L1268`); `0` `c-prover` hits.
     - `1903.07477.src` (Yamakami 2019, *One-way topological automata*): defines 1qfa QIP generically at `L1068–1069` citing `NY09,NY15`; `0` `c-prover` hits.
8. **Zenodo API:**
   - `"1401.2929"` (`total=0`); `"1qfa" "c-prover"` (`total=4` — all 4 inspected: `2LS` [2022, 2023, 2024], `JBMC` [2026], unrelated software verification tools).
9. **Web searches (`search_web`, 2 queries):**
   - `"Villagra" "Yamakami" "TPNC" "interactive" OR "1qfa" OR "prover" OR "quantum finite"` (confirms *TPNC 2014*, LNCS 8890 is constant-space proof verification / MA-type, not `c-prover` separation) and `"1401.2929" OR "QIP(1qfa" "c-prover" OR "classical prover" "REG"`. **0 resolutions found.**

## 2. Near Misses & Scope Boundary

- **Nishimura & Yamakami (`quant-ph/0410040` / *JCSS 2009* & `arXiv:1401.2929v2` / *TCS 2015*):** Prove `QIP(1qfa) = REG` and `QIP(1qfa) ⊆ QIP(1qfa, c-prover)` (Prop. `\ref{public-cprover}`), leaving strictness open in §7(1).
- **Yamakami (`arXiv:1309.0429v2`):** Separates `QIP(1qfa)` from `QMIP(1qfa)` (multiple provers), not single `c-prover`.
- **Scope boundary:** Does NOT claim `QIP(2qfa, poly-time) ≠ QIP(2qfa, poly-time, c-prover)` or `1401.2929v2` fn. 6's stricter measured-communication-cell variant.

## 3. Uncovered Scope (Explicitly Flagged)

- **Paywalled full PDFs not read byte-for-byte:** `10.1007/978-3-319-13749-0_13` (Villagra–Yamakami *TPNC 2014*, LNCS 8890:144–156), `10.1007/978-3-319-19225-3_24` (Villagra–Yamakami 2015), Elsevier VoR PDFs (`10.1016/j.tcs.2014.11.030`, `10.1016/j.jcss.2008.12.001`), and `2007.03976` (chemical reactions).
- Private repositories / unindexed social feeds.
