# Gate 2 Novelty Check — `hastings-1506.08883-nonneg-entanglement` (`watch-1`)

- **Timestamp (UTC):** `2026-12-21T07:51:06Z`
- **Watcher:** `watch-1` (independent of author `scout-2` and `check-3`)
- **Target:** M. B. Hastings, *"How Quantum Are Non-Negative Wavefunctions?"*, `arXiv:1506.08883v3` (*J. Math. Phys.* 57, 015210, 2016, `doi:10.1063/1.4936216`), §III.B Conjecture following `PropDecrease` (`intrev.tex` L831–848): whether $c < 1$ (and hence $\tilde{c} = (1+c)/2 < 1$) can be chosen independently of $d_A, d_C$.
- **Verdict:** **`PASS`** (closed `S2 44/44`, `CR 35`, `pmid:41110082`, and `.tex`-scanned all 3 previously unread key VoRs via their arXiv sources + 5 more top citers; zero prior refutations found).

## 1. Primary Source & Closed Residuals from Gate 1

- **`arXiv:1506.08883v3` metadata (`tools/arxiv_fetch.py abs 1506.08883` + `query`):** `Comments:` `"23 pages, 4 figures; v2, minor corrections; v3, corrected exponential decay in prop 3.1 to superpolynomial decay"`, `journal_ref:` `"J. Math. Phys. 57, 015210 (2016)"`, `doi:` `"10.1063/1.4936216"`. Latest version is still `v3` (`2020-01-24`).
- **Semantic Scholar (`HTTP 200` on `DOI:10.1063/1.4936216` — closed Gate 1 `S2 429`):** **`44/44` `next=None`** (`citationCount: 44`), including `2027` *Physica A* `10.1016/j.physa.2026.132292` (title verified via CrossRef `HTTP 200`: *"The sign problem as a free energy: Frustrated cycles, flux stiffness and winding statistics"*, Trisetyarso–Munir–Surendro, unrelated) and 2026 preprints `2611.23514`, `2610.31541`, `2605.00088`.
- **CrossRef (`HTTP 200`):** `10.1063/1.4936216` `is-referenced-by-count: 35`.
- **PubMed (`HTTP 200` — closed `pmid:41110082`):** `Phys Rev Lett`, `2025 Oct 3`, Seo–You–Kim–Cho (= `arXiv:2503.21925`, scanned below).
- **8 Key arXiv Citers `.tex`-Scanned (`tools/arxiv_fetch.py eprint --extract` — closing all 3 previously unread key VoRs + 5 top/recent citers, `0` hits on `PropDecrease` / dimension-independent $c$ counterexample):**
  1. `arXiv:2205.05692` (`10.22331/q-2023-02-02-910`, Lin–Ye–Zou–Sang–Hsieh *Quantum* 7:910, 2023): cites `10.1063/1.4936216` in bib for MIE background only.
  2. `arXiv:2406.10194` (`10.1007/s00220-025-05324-3`, Aizenman–Warzel *CMP* 406:171, 2025): bib entry only (`AreaLaw_cmp_updated_March14.bbl` L198–200).
  3. `arXiv:2010.11643` (`10.1063/5.0040256`, Aragonés-Soria–Åberg–Park–Kastoryano *JMP* 62:093511, 2021): cites Hastings CMI observation and Kozlov's theorem (`main.tex` L279, L322).
  4. `arXiv:2611.23514` (*"Quantum resources and the onset of the quantum Monte Carlo sign problem"*): cites `10.1063/1.4936216` once (`L145`) for absence of generalized area law.
  5. `arXiv:2605.00088` (*"A Unified Framework for Locally Stable Phases"*): cites Prop. 3.1 (1D super-poly MIE decay) at `MAIN-new.tex` L1840–1843.
  6. `arXiv:2503.21925` (*PRL* 2025, `pmid:41110082`): bib entry only.
  7. `arXiv:2410.23152` (*"When can classical neural networks represent quantum states?"*): cites 1D coherent Gibbs / super-poly MIE decay (`main.tex` L267, L344–346, L450).
  8. `arXiv:2212.11740` (*"Separability and entanglement of resonating valence-bond states"*): cites 1D MIE decay (`RK_RVB_Sep_multi-arXiv_V5.tex` L1409).

## 2. Multi-Source & Repository Sweeps

- **OpenAlex single-work (`HTTP 200`):** `W1698120089` (`cited_by_count: 55`, `counts_by_year: 2026:12, 2025:6, 2024:4, 2023:7, 2022:13, 2021:4, 2020:7, 2019:1, 2017:1`).
- **arXiv API (`tools/arxiv_fetch.py query`):** `all:"1506.08883"` (`0`), `all:"non-negative wavefunctions" AND all:Hastings` (`1`: `1506.08883v3`), `all:"PropDecrease" OR (all:"non-negative" AND all:"rho_A" AND all:"rho_C")` (`0`).
- **GitHub Issues (`HTTP 200`):** `2` hits for `"1506.08883" OR "Non-Negative Wavefunctions"`:
  1. `OpenRSI-Foundation/physics-commons#4042` (`2026-12-19`, `[PC-12926]`): clustering obstruction for frustration-free quasi-local parents of 2D Ising thermofield doubles (distinct: about the separate coherent-Gibbs/parent-Hamiltonian problem, not `PropDecrease`).
  2. `quclub/Paper-reading#18` (`arXiv:1906.04654`, reading note).
- **HexagonMath (`HTTP 200`):** `1506.08883` (`0`), `non-negative wavefunctions` (`0`), `PropDecrease` (`0`).
- **Zenodo (`HTTP 200`):** `0` hits.
- **Local (`tools/novelty_grep.py`, `294` files):** `0` relevant hits (`AGL(1` matched unrelated `lluiseriksson` trifferent coding repo).
- **IsItSolved (`tools/isitsolved_watch.py query`):** `1506.08883` → `{}`, `entanglement of purification` → unrelated (`IIS-C-0396`, `9e1e6366e479`).
- **Web searches (`search_web`, 3 queries):** `"How Quantum Are Non-Negative Wavefunctions" "conjecture" OR "counterexample" ...`, `"10.22331/q-2023-02-02-910" OR "10.1007/s00220-025-05324-3" OR "10.1063/5.0040256" ...`, `"non-negative" "wavefunction" "measurement" "entropy" "rho_A" "rho_C" ...` — `0` prior refutations found.

## 3. Disclosed Residuals & Uncovered Sources (for Gate 3 / Blind Audit)

- **OpenAlex `filter=cites:W1698120089` (`cited_by_count: 55`, `2026: 12`):** `HTTP 429` (shared IP daily budget exhausted; resets `~2026-12-22T04:40Z`), leaving ~`11` OA-only citers beyond `S2 44/44` (including ~`8–9` from `2026` not yet in S2) unenumerated via OA API. Queue `W1698120089[55, 2026:12]` in `watch/quota.txt` upon report!
- **Unfetched `S2` citers (checked by title only):** `2610.31541` (2026 bosonic AFQMC), `2512.13809`, `2509.03708`, `2508.08376`, `2508.02788`, `2502.06393`, `2410.18854`, `2405.17541`, `2403.13280`, and older 2017–2023 physics papers (Gate 3 may spot-check `2610.31541` and `2508.02788` MIE in CFT).
- **Paywalled VoRs:** *J. Math. Phys.* 57, 015210 (2016) (`10.1063/1.4936216`, mitigated by `1506.08883v3`) and *Physica A* 2027 (`10.1016/j.physa.2026.132292`, title verified via CR).
- **Not queried:** Figshare, OEIS, `dblp`, Google Scholar, and TCS/physics blogs (recommend quick physics-blog/Quantiki check at Gate 3).
