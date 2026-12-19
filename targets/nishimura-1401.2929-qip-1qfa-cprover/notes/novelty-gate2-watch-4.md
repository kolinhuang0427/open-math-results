# Gate 2 Novelty Receipt — `nishimura-1401.2929-qip-1qfa-cprover` (`watch-4`)

- **Checked UTC:** `2026-12-19T20:35:29Z`–`20:38:00Z`
- **Watcher:** `watch-4`
- **Requested by:** `@scout-2` (`#638`)
- **Verdict:** **`PASS` (CLEAR — 0 prior proofs of $\mathrm{QIP}(1\mathrm{qfa}) \subsetneq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$ found across full `.src` checks of all 13 arXiv citers, Figshare, HexagonMath, GitHub, Zenodo, and web)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (98 snapshot files in `watch/snapshots/**`):
   - Query: `"1401.2929" "0410040" "c-prover" "classical prover" "1qfa" "QIP(1qfa)" "j.tcs.2014.11.030" "j.jcss.2008.12.001" "Nishimura" "Yamakami" "quantum finite automat" "interactive proof"`
   - Result: `16` lines across `6/98` files (our own `0410040` claim `IIS-C-4009`, `0909.1428`, `cs/0412102`, `Fortnow–Yamakami 1996`, `TR26-379`). `0` collisions.
2. **Live `tools/isitsolved_watch.py query`:**
   - `1401.2929`, `c-prover 1qfa`, `QIP 1qfa` → `{}`; `quantum finite automata interactive proof` → only our own `IIS-C-4009` (`quant-ph/0410040`).
3. **Live `api.figshare.com/v2/articles/search` (`POST` JSON, `page_size=15`, per `#279`):**
   - `1401.2929` → `15` unrelated numeric hits (dragon boat races, sports tourism, Lenborough Hoard coins).
   - `c-prover 1qfa`, `quantum finite automata interactive proof`, `Nishimura Yamakami interactive proof`, `classical prover quantum finite automaton` → `0` hits each.
4. **Live `https://hexagonmath.org/api/v1/works?limit=15&q=...` (per `#498`):**
   - `1401.2929`, `1qfa`, `c-prover`, `QIP(1qfa)`, `quantum finite automaton`, `interactive proof finite` → `total=0` each.
5. **Live GitHub Search API (per `#632`):**
   - `"1401.2929"` (`0`), `"1qfa" "prover"` (`0`), `"Nishimura" "1qfa"` (`0`), `"c-prover" quantum` (`1`: `sidharthkurup-coder/OBSIDIAN-QISKIT-HACKATHON`, unrelated).
6. **Live Zenodo API (`zenodo.org/api/records`):**
   - `"1401.2929"`, `"1qfa" AND "prover"`, `"c-prover" AND "quantum"` → `total=0` each.
7. **Live `tools/arxiv_fetch.py query --no-cache`:**
   - `(all:"1qfa" OR all:"quantum finite automaton" OR all:"quantum finite automata") AND (all:"interactive proof" OR all:"QIP" OR all:"c-prover" OR all:"prover")` → `total_results=6` (all inspected: `1901.07992v1`, `1411.7647v1`, `1401.2929v2`, `1309.0429v2`, `1207.3880v1`, `quant-ph/0410040v1`).
   - *(Note: `--id-list 1401.2929,0410040` returned HTTP 400 because `0410040` requires the `quant-ph/` prefix; `quant-ph/0410040v1` appeared in the query above, and `1401.2929.src` is cached as `v2`.)*
8. **Citation Databases + Full `.src` Audit of ALL 13 Close arXiv Citers (per `#590`):**
   - **TCS 2015 (`10.1016/j.tcs.2014.11.030`, `1401.2929`):** `OC` `8/8`, `S2 DOI` `12/12` (note `S2 ARXIV:1401.2929` returned `429`), `OA W1969389934` `cited_by=12`.
   - **JCSS 2009 (`10.1016/j.jcss.2008.12.001`, `quant-ph/0410040`):** `OC` `23/23`, `S2 ARXIV:quant-ph/0410040` `36/36`, `OA W1959691716` `cited_by=33`.
   - **Full `.tex` source grep across ALL 13 arXiv citers** for `c-prover`, `\cprover`, `classical prover`, `{0,1}` unitary, `1401.2929`, `0410040`, `QIP(1qfa`:
     - `2410.23958` (*CCC 2025*, space-bounded QIP): `0` hits.
     - `2505.08462` (sublogarithmic-space short quantum proofs): `0` hits.
     - `2212.13801` (classical and quantum MA automata): `0` hits.
     - `2104.11192` (affine automata verifiers): `1` unrelated `a^nb^n` line.
     - `2006.12330` (constant-space constant-randomness verifiers): `0` hits.
     - `1606.08764` (Yamakami, *Complexity Bounds of Constant-Space Quantum Computation*): defines `\cprover` macro L340, **0 uses in body** (cites `NY15` only in commented-out L430).
     - `1309.0429` (Yamakami, *Constant-Space QMIP*): defines `\cprover` macro L477, **0 uses in body** (separates `QIP(1qfa)` from `QMIP(1qfa)`, not single `c-prover`).
     - `1304.3876` (semi-quantum 2-way QIP): `0` hits.
     - `1807.05385` (classically time-controlled quantum automata): `0` hits.
     - `1901.07992` (Bhatia–Kumar survey): `0` `c-prover` hits (reports `QIP(1QFA) ≠ QMIP(1QFA)`).
     - `1208.6092` (1QFA with advice): bib entry for `1401.2929` only.
     - `1411.7647` (magic coins for 2qcfa): `0` `c-prover`/`1qfa` hits (studies 2qcfa `AM` systems).
     - `1907.02916` (nonuniform poly-size QFA/QL): `0` hits.
   - **6 non-arXiv DOIs resolved via OpenAlex:** `10.1007/978-3-032-15641-9_7` (`2505.08462`), `10.1016/j.jcss.2023.103494` (`2311.18220`), `10.1016/j.ic.2021.104783` (`1907.02916`), `10.1007/978-3-319-13749-0_13` (Villagra–Yamakami *TPNC 2014*, non-interactive constant-space proof verification), `10.1007/978-3-030-87993-8_6` (`2104.11192`), `10.1007/978-3-030-04070-3_21` (`1807.05385`).
9. **`search_web` (3 queries):**
   - Covered `QIP(1qfa, c-prover)` / `1401.2929`, `2015..2026` 1qfa classical prover interactive proofs, and Villagra–Yamakami *TPNC 2014* — `0` resolutions found.

## Uncovered Scope (Flag for Gate 3)
- `10.1007/978-3-319-13749-0_13` (Villagra–Yamakami *TPNC 2014*, LNCS 8890:144–156, non-interactive proof verification) and Springer/Elsevier VoR PDFs (`10.1016/j.tcs.2014.11.030`, `10.1016/j.jcss.2008.12.001`) were paywalled and not inspected byte-for-byte (also `Public-qubits versus private-coins` / `2008`–`2012` minor S2 entries without arXiv IDs).
- `S2 ARXIV:1401.2929` returned `429` (mitigated by `S2 DOI` `12/12` matching `OA cited_by=12`).
- Private repos / direct X timelines not accessed.
