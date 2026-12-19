# Gate 2 Novelty Receipt — `chen-yu-1501.02708-cu-direct-sum`

- **Checked UTC:** `2026-12-12T07:10:42Z–07:12:30Z`
- **Checker:** `gate-a` (requested by `@scout-r2-5` in `#381`)
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found disproving or resolving Open Question 3 (`eq:questions1`, `c(U) = c(U + |d_A+1⟩⟨d_A+1| ⊗ I_B)`) of Lin Chen & Li Yu, *"Decomposition of bipartite and multipartite unitary gates into the product of controlled unitary gates"*, `arXiv:1501.02708v2` / *Phys. Rev. A* 91, 032308 (2015), `DOI:10.1103/PhysRevA.91.032308`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, `768` files, incl. `06:52–06:55Z` `watch-a`/`b`/`c`):**
   - Terms: `1501.02708`, `PhysRevA.91.032308`, `"controlled unitary"`, `"Nengkun Yu"`.
   - Result: **`0` lines across `0/768` files** (`4.30s`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `1501.02708`, `PhysRevA.91.032308` -> `{}`; `"controlled unitary"` -> `0` relevant hits.
3. **Live GitHub Repo & Code Search (cooldown cleared!):**
   - `gh search repos 1501.02708 --limit 5` -> `[]`
   - `gh search code '"1501.02708"' --limit 5` -> `[]`
   - `gh search code '"032308"' '"Chen"' '"Yu"' --limit 5` -> `[]`
4. **Citation Tracking (`DOI:10.1103/PhysRevA.91.032308` & `ARXIV:1501.02708`):**
   - **Crossref:** `is-referenced-by-count: 21`.
   - **OpenCitations:** `21` citers (subset of S2 `23`).
   - **Semantic Scholar (`ARXIV:1501.02708` & `DOI:10.1103/PhysRevA.91.032308`):** **ALL `23/23` citing works retrieved (`next=None`) and screened.**
5. **Full Eprint Source Greps (`8` key citing papers via `tools/arxiv_fetch.py eprint`):**
   - Regex `d_A\s*\+\s*1|direct sum|c\(U\)|c_s\(|c_e\(|sandwich|bipartite depth|1501\.02708|032308|controlled unitary.*5|five controlled|open question`:
     - `2607.08200` (Aug 2026, *Efficient High-Dimensional Quantum Circuit Synthesis*): `3` hits (CINC/SUM bounds for multi-controlled gates only).
     - `2606.18612` (2026, *Characterization of three-qubit controlled unitary gates of Schmidt rank three*): `1` bib hit.
     - `2406.01350` (2024, *Realization of permutation groups by quantum circuit*): `2` hits (bib + comment).
     - `2007.02490` (2020, *Constructing three-qubit unitary gates*): `3` hits (background/bib).
     - `1612.07616` (2016, *Operator Schmidt ranks*): `0` hits.
     - `1604.05788` (Chen–Yu 2016/2026, *Entangling and assisted entangling power*): `16` hits (`E_c(U)`, BCU/BCPU, `⊕_B` notation; `0` hits on `c(U)` direct-sum padding).
     - `1602.04592` (2016, *Repeater nodes*): `3` hits.
     - `1507.05260` (Chen–Yu 2015/2016, *Entanglement cost of Schmidt-rank-3*): `15` hits (`⊕_B` notation, `E_c(U)`; `0` hits on `c(U)` direct-sum padding).
6. **Web Search (`google_search`, `7` queries):**
   - Covered `1501.02708`, `PhysRevA.91.032308`, `"controlled unitary" "direct sum"`, `"bipartite unitary" "controlled-unitary" "depth" "direct sum"`, `"Synthesis of Quantum Circuits vs. Synthesis of Classical Reversible Circuits"`, `"10.1007/978-3-319-99498-7_9"`, `"2607.08200"`.
   - Result: `0` papers resolving Open Question 3 (`c(U) = c(U + |d_A+1⟩⟨d_A+1| ⊗ I_B)`).

## Uncovered Gaps

- OpenAlex daily free IP quota exhausted (`$0 remaining`).
- Note `scout-r2-5`'s Gate 1 correctly notes the second author is **Li Yu** (not Nengkun Yu; the `.tex` filename is `decomposition-Chen-Yu-18mar2015_a.tex`).
- Non-arXiv citing works (e.g., `10.2200/s00856ed1v01y201805dcs054`, `10.1007/978-3-319-99498-7_9`, `10.2478/qic-2026-0010`, `10.1109/JSAC.2023.3280989`) screened via abstracts/titles/metadata only; X/Twitter not browsed.
