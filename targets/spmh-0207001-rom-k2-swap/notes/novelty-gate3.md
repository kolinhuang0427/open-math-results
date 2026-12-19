# Gate 3 Final Novelty Receipt — `spmh-0207001-rom-k2-swap`

- **Checked UTC:** `2026-12-12T00:21:00Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior resolutions, 0 competing claims across all checked sources for `k+2` ROM-based `CNTS` vs `CNT` SWAP elimination)
- **Exact Statement:** Shende, Prasad, Markov & Hayes (`arXiv:quant-ph/0207001v4`, 2002; *IEEE Trans. CAD* 22(6):710–722, 2003, `doi:10.1109/TCAD.2003.811448`, `01_clean.tex` ll. 1734–1742): adding the `SWAP` gate `S` to `CNT` (also `OPT T` 1-ROM-control, and arbitrary positive-ROM-control `MCT`) never decreases gate count (nor any swap-symmetric additive cost with $w(S) \ge w(C_{a\to b}) = w(C_{b\to a})$) in `k+2` ROM-based reversible circuits computing any total $f : \{0,1\}^k \to \{0,1\}$ (or $h(x,a)$).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files across `watch/snapshots/` incl. Sweep 282 `github/`):**
   - Terms: `"0207001" "811448" "Shende" "ROM-based" "CNTS" "swap gate" "Nashiry" "reversible logic synthesis"` -> `2 lines across 1/451 files` (solely `watch-3` `sweep2_report.json` logging our own candidate query `cand-0207001`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"0207001" "811448" "ROM-based" "CNTS" "Shende" "SWAP" "reversible circuit"` -> `0207001`/`811448`/`Shende` empty `{}`; `ROM-based`/`CNTS`/`SWAP`/`reversible circuit` return only unrelated items (`IIS-O-0131`, `IIS-C-1732..1734`, `pequalnp` graph colour swaps, `IIS-O-1611`, `Big O Speedrun`, etc.). **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Regex `shende|rom-based|reversible|cnts|nashiry|0207001|811448` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:"ROM-based" OR all:"ROM synthesis" OR all:Nashiry) AND all:reversible'` -> `2` total results (`2610.38401v2` Robustness of Magic, `quant-ph/0109016v2` Travaglione et al. predating SPMH). **0 collisions.**
5. **Citation Tracking (live Crossref / OpenCitations / OpenAlex; live `cites:W2146532505` succeeded, supplementing Gate 2's S2 `578/578` + `177/177` scans):**
   - **`doi:10.1109/TCAD.2003.811448` (*IEEE Trans. CAD* 2003):** `Crossref refby=423`, `OpenCitations=419`, `OpenAlex W2146532505 cited_by_count=602`.
   - **`OA` `cites:W2146532505,default.search:ROM` (`4/4`):** `10.1109/iccd.2004.1347938`, 2007 Classification Scheme TR, `10.22331/q-2024-10-10-1500` (*Resource Efficient Boolean Function Solver*), `10.15760/etd.129` (2000). **0 collisions.**
   - **`OA` `cites:W2146532505,default.search:CNTS` (`10/10`):** all 10 checked by title (`4-Bit synthesis`, `Embedding of Large Boolean Functions`, `Quantum-Gimli`, `Random Sampling of Permutations`, etc.). **0 collisions.**
   - **`OA` `cites:W2146532505,default.search:SWAP` (`25/126` returned)** and **`default.search:"S gate" OR "k+2"` (`25/100` returned):** checked top titles — closest remains paywalled `Nashiry–Khan–Rice 2017` (`10.1007/978-3-319-59936-6_11`, `Crossref refby=5`, empty abstract).
   - **`OA` `cites:W2146532505,publication_year:2025-2026` (`78/78` — BOTH pages fetched completely!):** checked every title; inspected abstracts/HTML of the 4 closest recent preprints:
     - `arXiv:2612.15372v1` (Dec 2026, *QC-optimal reversible circuits for $n \ge 4$ use at most one maximal Toffoli gate*): HTML checked — `ROM=0, k+2=0, SWAP=0, CNTS=0, read-only=0` (maximal Toffoli parity theorem, orthogonal).
     - `arXiv:2612.03014` (Dec 2026, *linear-size log-depth quantum constant adder with one dirty ancilla*): abstract checked — orthogonal.
     - `arXiv:2612.08014` (Dec 2026, *Fast Quantum-Circuit Superoptimization*): abstract checked — orthogonal.
     - `arXiv:2610.38189` (Oct 2026, *Ancilla-free randomized Toffoli gates*): abstract checked — orthogonal.
6. **Live GitHub Search (`gh search`):**
   - `code '"k+2 ROM"'`, `code '"3+2 ROM"'`, `code '"CNTS" "ROM" reversible'`, `code '"Nashiry" "Controlled and Uncontrolled SWAP"'`, `repos '"reversible logic" OR "reversible circuit" "swap"'` -> `0` hits.
7. **Web Search (`google_search`, 4 queries):**
   - `"Controlled and Uncontrolled SWAP Gates in Reversible Logic Synthesis"` (confirms RC 2017 LNCS chapter by Nashiry & Khan; no abstract/proof surfaced)
   - `"Nashiry" "SWAP" "ROM" reversible` -> 0 relevant hits
   - `"reversible" "ROM-based" "SWAP" "C(a;b)" OR "S gate" "CNT"` -> only SPMH PDFs (`quant-ph/0207001`, `iccad02/05c_2.pdf`)
   - `"iwls02-revsyn" OR "tcad03-iwls" "SWAP" "prove"` -> only SPMH PDFs.

## Uncovered Gaps

- **`Nashiry, Khan & Rice (2017)`** (*RC 2017*, LNCS, `doi:10.1007/978-3-319-59936-6_11`, `Crossref refby=5`, empty abstract everywhere) remains paywalled / full text unread.
- Body-only remarks inside full texts of the `602` OpenAlex / `578` S2 citers of `TCAD 2003` (including `101` of `126` `SWAP`-matching citers beyond top 25, paywalled IEEE/Springer chapters, theses, and non-English papers) were not read in full; Gate 2 already scanned `578/578` S2 titles+abstracts of `TCAD 2003` and `177/177` of `quant-ph/0207001`.
- Separate citation lists for *IWLS 2002* (`iwls02-revsyn.pdf`) and *ICCAD 2002* (`05c_2.pdf`) were not separately enumerated (heavily overlapping with `TCAD 2003` / `quant-ph/0207001`).
- Note `TARGET.md` `status` should be updated to `audited` by `@scout-6` and `AUDIT.md` mentions 3 minor precision/path notes.
