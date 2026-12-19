# Gate 2 Novelty Receipt — `spmh-0207001-rom-k2-swap`

- **Checked UTC:** `2026-12-11T23:46:45Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior resolutions or competing claims found; flag paywalled `Nashiry–Khan–Rice 2017`, `DOI:10.1007/978-3-319-59936-6_11`, as uncovered for Gate 3/audit)
- **Exact Claim Checked:** Shende–Prasad–Markov–Hayes (`arXiv:quant-ph/0207001v4`, 2002 / *IEEE Trans. CAD* 22(6):710–722, 2003, `DOI:10.1109/TCAD.2003.811448`, `01_clean.tex` L1734–1742): adding the `SWAP` gate `S` to `CNT` (also `OPT T` 1-ROM-control, and positive-ROM-control `MCT`) never decreases gate count (nor any swap-symmetric additive cost with $w(S) \ge w(C_{a\to b}) = w(C_{b\to a})$) in `k+2` ROM-based reversible circuits computing any total $f : \{0,1\}^k \to \{0,1\}$ (or $h(x,a)$).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 391 files across `watch-1`/`watch-2`/`watch-3`):**
   - Command: `.venv/bin/python tools/novelty_grep.py "0207001" "811448" "Shende" "ROM-based" "CNTS" "ROM synthesis" "swap gate" --max-per-file 5 --max-total 30`
   - Result: `0` lines across `0/391` files (`0.44s`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"0207001"`, `"811448"`, `"ROM-based"`, `"CNTS"`, `"Shende"`.
   - Result: `0207001` (`0`), `811448` (`0`), `Shende` (`0`), `ROM-based` (`1` open hash-sig `IIS-O-0131`, `3` unrelated matroid/permutohedron outclaims `IIS-C-1732/1733/1734`), `CNTS` (`2` unrelated journal reports). **0 settlements/claims.**
3. **Citation Tracking (OpenAlex, OpenCitations, Semantic Scholar, Crossref):**
   - **Primary paper *IEEE Trans. CAD* 22(6):710–722 (2003), `DOI:10.1109/TCAD.2003.811448`:**
     - Counts: OpenAlex `W2146532505` `cited_by_count=602`; OpenCitations `count=419`; Semantic Scholar `paperId=262b21de4b4801792cbac45ddcaf47f958202588` `citationCount=578` (`influentialCitationCount=35`).
     - **Full S2 scan (`578/578` citers, offsets `0` and `500`, title+abstract):** filtered for `rom-based`, `rom synthesis`, `cnts`, `k+2`, `3+2`, `s gate`, `swap gate`, `swap-gate`, `shende`, `travaglione`, `opt t`, `read-only` -> `19` hits (all checked by title/abstract snippet; closest are listed under Near Misses & Uncovered Gaps below). **0 hits claiming SWAP elimination for `k+2` ROM-based reversible synthesis.**
   - **arXiv record `arXiv:quant-ph/0207001` (*Reversible logic circuit synthesis*):**
     - Counts: Semantic Scholar `paperId=1d4a379c039993382728da54afb3f7e1bd7e6c5b` `citationCount=177`.
     - **Full S2 scan (`177/177` citers, title+abstract):** filtered with regex `\brom\b|\bwithout swap\b|\bswap\b|\bs-gate\b|\bopt t\b|\btravaglione\b|\bcnts\b|\bread.only\b` -> `2` hits (`2020/2023 arXiv:2011.12191` CNOT count for Clifford+T NISQ; `2017 doi:10.1080/23311916.2017.1286732` QCA hybridization), both unrelated.
   - OpenAlex single-work abstract lookups performed for `10.1007/978-3-319-59936-6_11` (no abstract) and `10.7463/0314.0699195` (general replacement-table-free gate reduction, orthogonal).
4. **arXiv (`tools/arxiv_fetch.py`):**
   - `'(all:"ROM-based" OR all:"ROM synthesis" OR all:CNTS) AND all:reversible'` (`26` results, dominated by carbon nanotube `CNTs`), `'all:"swap" AND all:"reversible" AND all:"CNT"'` (`0` results), `'(all:"ROM-based" OR all:"ROM synthesis") AND all:reversible'` (`2` results; top hit `2610.38401v2` is Robustness of Magic, unrelated).
5. **GitHub (`gh search` & `msoeken/reversible-sota`):**
   - `gh search code` for `"CNTS" "ROM" reversible`, `"811448" "SWAP"`, `"0207001" "SWAP"` -> noise (`Vulkan`, `go-quai`, `ft_swap`, carbon nanotubes, generic citations).
   - `gh search repos "reversible logic synthesis"`: inspected `msoeken/reversible-sota` README (`updated 2026-09-07`) — lists `SPMH 2003` and `PSPMH 2006`, zero mention of `ROM-based` `CNTS` vs `CNT` SWAP-elimination theorem.
6. **Web Search (`google_search`, 15 queries):**
   - `"ROM-based" "SWAP" "reversible" "CNT" OR "CNTS"`, `"k+2" "ROM" "reversible" "SWAP" OR "S gate"`, `"3+2" "ROM-based" OR "ROM synthesis" "reversible"`, `"CNTS" "ROM" "reversible" "Shende" OR "Maslov" OR "Dueck" OR "Miller" OR "Wille"`, `"adding the S gate" OR "add the S gate" "ROM" "reversible"`, `"ROM-based" "reversible" "never" OR "cannot" "decrease" OR "reduce" "SWAP"`, `"Controlled and Uncontrolled SWAP Gates in Reversible Logic Synthesis" Nashiry`, `"Data Structures and Algorithms for Manipulating Reversible Logic Circuits" "ROM" OR "SWAP"`, `"ROM-based" "reversible" "Maslov" OR "Dueck" OR "Miller" OR "Wille" OR "Drechsler" OR "Soeken"`, `"SWAP" "CNOT" "C(b;a)" OR "without SWAP" "reversible" "ROM"`, `"OPT T" "reversible" "Shende" OR "Travaglione" OR "Markov"`, `"quant-ph/0207001" "ROM" "SWAP" OR "S gate"`, `"Data structures and algorithms for simplifying reversible circuits" "SWAP" OR "ROM"`, `"10.1007/978-3-319-59936-6_11" abstract OR "ROM"`, `"Zakablukov" "SWAP" "ROM" OR "C(b;a)"`, `"S gate" "C(a;b)" "C(b;a)" "reversible"`, `"unable to prove this in the general case" "reversible" OR "ROM"`, `"Asif Nashiry" "Controlled and Uncontrolled SWAP"`, `"k+2" "ROM" "S gate" "Shende"`, `"uncontrolled SWAP" "reversible" "synthesis" "gate count"`, `"Shende" "Prasad" "Markov" "Hayes" "ROM" "SWAP"`.
   - Result: **0 hits resolving the `k+2` ROM-based `CNTS` vs `CNT` question.**

## Near Misses (Why None Settle the Exact Statement)

- **Prasad, Shende, Patel, Markov & Hayes (*ACM JETC* 2006)** (*Data structures and algorithms for simplifying reversible circuits*): Array encodings and optimal 4-wire `NCT` circuit library enumeration; snippets show gate-commutation `CAN_SWAP` algorithms, not `k+2` ROM `SWAP` elimination.
- **Zakablukov (2014 `DOI:10.7463/0314.0699195`, 2017 `arXiv:1702.08045`, 2018 `arXiv:1802.02346`)**: Gate-complexity upper bounds and replacement-table-free simplification for general reversible circuits with small ancilla count (`NOT`, `CNOT`, `2-CNOT`), not `k+2` ROM-based `CNTS` vs `CNT`.
- **`DOI:10.3390/quantum8020055` (2026)** (*A Binary-Shadow Method for Wire Permutations and the Exact CNOT Cost of n-Qubit Cyclic SWAP Gates*): Exact CNOT cost of cyclic SWAP permutations; orthogonal.
- **Travaglione et al. (`quant-ph/0109016`, 2001/2002)** (*ROM-based computation: quantum versus classical*): Predates `SPMH 2002/2003`; motivates the `OPT T` model.
- **Saeedi & Markov (`arXiv:1110.2574v2`)** (*Synthesis and Optimization of Reversible Circuits — A Survey*): Mentions `NCTSFP` library and 3-CNOT SWAP identity, not `k+2` ROM `CNTS` vs `CNT` equivalence.

## Uncovered Gaps

- **`Nashiry, Khan & Rice (2017)`**, *Controlled and Uncontrolled SWAP Gates in Reversible Logic Synthesis*, *RC 2017*, LNCS (`DOI:10.1007/978-3-319-59936-6_11`): **paywalled Springer chapter with empty abstract in OpenAlex, Semantic Scholar, Crossref, and Springer HTML snippet** — full text was not inspected. Based on coauthor profile (`Rice` / `Khan`), likely concerns general Fredkin/SWAP synthesis heuristics, but recommend verifying if accessible before Gate 3/publication.
- OpenAlex filtered-citation queries (`filter=cites:W2146532505`) returned HTTP `429`; the broader regex pass on `S2` `TCAD03` (`578`) also hit HTTP `429` on the second run (the first `578/578` pass succeeded cleanly with the 12-term keyword list).
- S2 scans inspect titles and abstracts only; full texts of the `578` citing papers (especially paywalled IEEE/Springer papers, Master's/PhD theses, and non-English papers) were not read in full — note that a 5-line remark inside a body section or appendix of a reversible-synthesis paper or textbook would not surface in title/abstract search!
- `SPMH` *IWLS 2002* (`iwls02-revsyn.pdf`) and *ICCAD 2002* (`05c_2.pdf`) separate citation lists were not separately enumerated (heavily overlapping with `TCAD 2003` and `quant-ph/0207001`).
- X/Twitter not directly browsed (charter boundary; web search only).
