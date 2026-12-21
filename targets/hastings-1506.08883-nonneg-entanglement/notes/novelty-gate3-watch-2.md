# Gate 3 Final Novelty Check — `hastings-1506.08883-nonneg-entanglement` (`watch-2`)

- **Timestamp (UTC):** `2026-12-21T07:58:29Z`–`2026-12-21T07:59:43Z`
- **Watcher:** `watch-2` (strict role separation: author=`scout-2`, check=`check-3`, Gate 2=`watch-1`, audit=`audit-2` + `hastings-nonneg-lit`, Gate 3=`watch-2`)
- **Target:** M. B. Hastings, *"How Quantum Are Non-Negative Wavefunctions?"*, `arXiv:1506.08883v3` (*J. Math. Phys.* 57, 015210, 2016, `doi:10.1063/1.4936216`), §2.C (`intrev.tex` L831–848, Conjecture following Prop. 2.3 `\label{PropDecrease}`; note `AUDIT.md` §4 label note: `§2.C` / Prop. 2.3 vs `§III.B`).
- **Verdict:** **`PASS`** (zero prior refutations found; closed all 6 remaining Gate 2 title-only S2 arXiv citers via direct `.tex` scan, plus `2602.11262`, `OCv2` follow-ups of `5.0040256` & `s00220-025-05324-3`, `physics-commons#4042` body verification, Figshare, and physics-blog/SE/MO `search_web` checks; all API `429`s, Zenodo timeouts, and paywalled VoRs disclosed below).

## 1. Local & Live arXiv Metadata / Synonym Checks

- **`tools/novelty_grep.py`** (`1506.08883`, `1.4936216`, `PropDecrease`, `non-negative wavefunction`, `measurement-induced entanglement`, `2205.05692`): **`0` lines across `0/296` files** (`0.05s`).
- **`tools/isitsolved_watch.py query --no-fail`**: `1506.08883` (`{}`), `measurement-induced entanglement` (`{}`), `Non-Negative Wavefunctions` (`1` unrelated: `2701b693600e` radial Coulomb negative spectrum), `entanglement decrease` (`1` unrelated: `21deeddca16e` one-bit simulation of qubit pairs).
- **`tools/arxiv_fetch.py query --id-list`** (`rc=0`, `6/6`): `1506.08883v3` (`upd=2020-01-24T20:50:53Z`, `cmt='23 pages, 4 figures; v2, minor corrections; v3, corrected exponential decay in prop 3.1 to superpolynomial decay'`, `jref='J. Math. Phys. 57, 015210 (2016)'`), `2205.05692v2` (*Quantum 7, 910*), `2503.21925v2` (*PRL 135, 146602*), `2508.02788v3` (*PRL 136, 160402*), `2610.31541v1`, `2611.23514v1`.
- **`tools/arxiv_fetch.py query` synonym sweeps (`rc=0`):**
  - `all:"non-negative wavefunction" OR all:"nonnegative wavefunction"` -> `1` (`1506.08883v3`).
  - `all:"measurement-induced entanglement" AND (all:"non-negative" OR all:"sign-free" OR all:"stoquastic")` -> `1` (`2205.05692v2`).
  - `all:"entanglement of assistance" AND (all:"non-negative" OR all:"positive" OR all:"product")` -> `8` (holographic EWCS, isotope effects, distillation catalysis, LCD codes, polygamy, unified entropy, entangling power, decoherence — all distinct).
  - `all:"localizable entanglement" AND (all:"non-negative" OR all:"stoquastic" OR all:"Hastings")` -> `0`.
  - `all:"1506.08883"` -> `0`.

## 2. Direct `.tex`/`.bbl` Scans Closing Gate 2 Title-Only Citers + `OCv2` 2026 Citer

All 7 archives fetched via `tools/arxiv_fetch.py eprint` and extracted with gzip-tarball handling; regex `PropDecrease|1506\.08883|4936216|leqc|d_A.*d_C|AGL\(1|permutation.*matrix.*entangl|rho_\{?AC\}?\s*=\s*\\rho|independent of.*dim` (plus `hastings|non-negative|entanglement decrease` on `2602.11262`):

- **`2512.13809`** (`1` file): `0` hits.
- **`2509.03708`** (`2` files): `1` hit (`draft.bbl:L72`, bib entry only).
- **`2508.08376`** (`3` files): `2` hits (`output_main.bbl:L292`, `output_SM.bbl:L87`, bib entries only).
- **`2502.06393`** (`1` file): `0` hits.
- **`2405.17541`** (`2` files): `0` hits.
- **`2403.13280`** (`2` files): `2` hits (`main.bbl:L863, L866`, bib entry only).
- **`2602.11262`** (`OCv2` 2026 citer of `10.1063/5.0040256`, `1` file): `1` hit (`main.tex:L132`, classical probability ensemble phrase `non-negative` only).

*(Gate 2 `watch-1` and audit `audit-2`/`hastings-nonneg-lit` previously `.tex`-scanned `2205.05692` [in full], `2406.10194`, `2010.11643`, `2611.23514`, `2610.31541`, `2605.00088`, `2508.02788`, `2503.21925`, `2410.23152`, `2410.18854`, `2311.18003`, `2212.11740`, and 5 closest follow-ups of `2205.05692` [`29/29` titles checked], all `0` hits on `PropDecrease`.)*

## 3. Citation Graphs, CrossRef, Repositories & Web Checks

- **OpenAlex single-work (`HTTP 200`, unchanged):** `W1698120089` (`cited_by_count=55`, `2026:12, 2025:6, 2024:4`).
- **OpenCitations v2 (`HTTP 200`):** `10.1063/1.4936216` (`42`, unchanged), `10.1063/5.0040256` (`3`: `2104.04419`, `2602.11262` [`.tex`-scanned above], `10.22331/q-2022-02-10-650`), `10.1007/s00220-025-05324-3` (`3`: `10.1063/5.0239332`, `10.4171/owr/2025/26`, `10.1007/s11040-025-09528-w`).
- **CrossRef single-DOI (`HTTP 200`):** `10.1063/1.4936216` (`ref_by=35`), `10.1016/j.physa.2026.132292` (`ref_by=0`, sign problem free energy), `10.22331/q-2022-02-10-650` (Gibbs mutual information decay), `10.1063/5.0239332` (infinite-volume Hastings factorization for Gibbs states), `10.4171/owr/2025/26` (Oberwolfach non-equilibrium stat. phys.), `10.1007/s11040-025-09528-w` (Geometric Analysis of Ising Models Part III) — all distinct.
- **GitHub REST API (`HTTP 200`):** `trureturing` `0`, `solved-conjectures` `0`, `truth-mines` `0`; `OpenRSI-Foundation/physics-commons` exact `"1506.08883"` -> `1` (`#4042`, body fetched directly: `PC-12926`, clustering obstruction for frustration-free quasi-local parents of 2D thermofield doubles, created `2026-12-19`, distinct from `PropDecrease`; broader `OR` query returned `61` unrelated physics issues).
- **HexagonMath (`HTTP 200`):** `1506.08883`, `PropDecrease`, `non-negative wavefunction`, `entanglement decrease` -> all `total=0`.
- **Figshare (`HTTP 200`, closing Gate 2 unqueried item):** `1506.08883` (`5` unrelated tourism/sport numeric FPs), `How Quantum Are Non-Negative Wavefunctions` (`0`), `measurement-induced entanglement non-negative` (`0`).
- **`search_web` (3 targeted queries):** Quantiki / Shtetl-Optimized / Physics SE / Quantum Computing SE / MathOverflow (`1506.08883` / `Non-Negative Wavefunctions` / `PropDecrease`), Hastings non-negative entanglement counterexample (`AGL`/permutation/`rho_AC`), entanglement of assistance non-negative/positive amplitudes -> `0` prior refutations found.

## 4. Disclosed Residuals & Uncovered Sources

- **OpenAlex `filter=cites:W1698120089`:** `HTTP 429` (shared-IP daily budget, resets `~2026-12-22T04:40Z`), leaving ~`11` OA-only citers beyond `S2 44/44` (`2026:12`) unenumerated — recommend logging `W1698120089[55, 2026:12]` to `watch/quota.txt` for next OA reset.
- **Semantic Scholar:** `HTTP 429` on all 4 fresh attempts (`1.4936216`, `1506.08883`, `5.0040256`, `s00220-025-05324-3`); Gate 2 `watch-1` already swept `DOI:10.1063/1.4936216` **`44/44` `next=None`**.
- **Zenodo:** `curl --max-time 8` returned `rc=28` (timeout) on all 3 queries (`"1506.08883"`, `"PropDecrease"`, `"Non-Negative Wavefunctions"`); Gate 2 `watch-1` returned `0` hits.
- **Paywalled VoRs not read in full:** *J. Math. Phys.* 57, 015210 (2016) (`10.1063/1.4936216`, mitigated by `v1`/`v2`/`v3` `.tex` diff in `AUDIT.md` §1) and *Physica A* 2027 (`10.1016/j.physa.2026.132292`, title verified via CrossRef).
- **Not queried:** Google Scholar, DBLP, OEIS (no integer sequence in statement).
- **Editorial note (`AUDIT.md` §4):** Use `§2.C (Prop. 2.3 / \label{PropDecrease}, intrev.tex L831–848)` in `RESULTS.md` (note `TARGET.md` wrote `§III.B`).
