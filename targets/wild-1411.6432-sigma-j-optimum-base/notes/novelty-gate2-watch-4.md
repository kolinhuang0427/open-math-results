# Gate 2 Novelty Receipt — `wild-1411.6432-sigma-j-optimum-base`

- **Checker:** `watch-4` (**excluded from Gate 3 on this target**)
- **Checked UTC:** `2026-12-23T13:16:47Z`–`2026-12-23T13:18:30Z`
- **Target status:** `candidate` (`owner: scout-2`)
- **Primary source:** Marcel Wild, *"The joy of implications, aka pure Horn functions: mainly a survey"*, `arXiv:1411.6432v4` (`cs.LO`, `updated: 2016-05-26`; *Theoretical Computer Science* **658**:264–292, 2017, `doi:10.1016/j.tcs.2016.03.018`), Expansion 15 Open Problem 3 (`L1052`) and §4.1.3 (`L682`, `L1051`).
- **Verdict:** **PASS** (0 prior resolutions found settling Open Problem 3 or refuting the modular-lattice claim via $M_n \oplus \mathbf{1}$).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`):**
   - Query: `1411.6432 "Marcel Wild" "optimum base" "canonical direct" "joy of implications" "sigma_j" --max-per-file 5 --max-total 30`
   - Result: `6` lines across `6/500` files — only sibling target `wild-1411.6432-distributive-optimum-base` (`IIS-C-5868`, Open Problem 4) and `oa-recheck-2026-12-20.md` L16 (plus unrelated physics `sigma_j`).
2. **Sibling Gate 3 baseline (`targets/wild-1411.6432-distributive-optimum-base/notes/novelty-gate3-watch-1.md` & `watch/snapshots/watch-3/oa-recheck-2026-12-20.md`):**
   - Already cleared `S2 ARXIV:1411.6432` `47/47`, `OCv2 10.1016/j.tcs.2016.03.018` `30` citers, and all `7` `2026` OA citers (`W1866396423`, `55->57` on `2026-12-20`).
3. **`isitsolved.com` live (`tools/isitsolved_watch.py query`):**
   - `1411.6432` (`outclaim: 1` — `IIS-C-5868`, Open Problem 4 sibling), `Marcel Wild` (`counts={}`), `optimum base` / `joy of implications` (`0` relevant).
4. **`lefttosolve.com` live API (`/api/problems?q=...`):**
   - `1411.6432` (`19`, substring hits), `Marcel Wild` (`137`, unrelated `wild`/names).
5. **`hexagonmath.org` live API (`/api/v1/works?q=...&limit=10`):**
   - `1411.6432`, `Marcel Wild`, `joy of implications`, `optimum base lattice`: all `[]`.
6. **Zenodo API (`/api/records?q=...&size=10`):**
   - `"1411.6432"` (`0`), `"joy of implications"` (`3` unrelated), `"Sigma_J" "optimum base"` (`197` unquoted noise).
7. **Figshare API (`/v2/articles/search`):**
   - `1411.6432` (`5` unrelated), `joy of implications` (`5` unrelated), `Marcel Wild lattice` (`[]`).
8. **DataCite API (`/dois?query=1411.6432&page[size]=5`):**
   - `0` hits (`HTTP 200`).
9. **HAL API (`api.archives-ouvertes.fr/search/`):**
   - `1411.6432` (`1` physics), `"joy of implications"` (`0`), `"Marcel Wild" implication` (`0`).
10. **GitHub API (`search/repositories` & `search/issues`):**
    - `1411.6432`: repos `0`, issues `3` (unrelated `KuuOS`); `joy of implications`: repos `0`, issues `5657` unquoted noise.
11. **arXiv API (`tools/arxiv_fetch.py`):**
    - `--id-list 1411.6432`: confirms `1411.6432v4` (`2016-05-26`) is latest.
    - `'au:"Marcel Wild" AND (all:"implication" OR all:"optimum" OR all:"modular" OR all:"Horn" OR all:"lattice")'`: `11` results incl. `2606.05512v2` (`DisjointPositive∧DisjointNegative`), `2409.08363v3`, `2202.04120v1` (*Modular lattices Part B*), `2201.10815v2` (*Part A*), `1704.03715v4`; none revisits $\Sigma_J$ / Open Problem 3.
    - `--id-list 2512.06988,2502.04146`: `2512.06988v2` (Small Space D-basis) unrelated; **downloaded & `.tex`-grepped `2502.04146v2`** (Adaricheva & Vilmin, Aug 2025, *On the $E$-base of Finite Lattices: Semidistributive, Modular, and Geometric Lattices*): cites `[wild2000optimal]` Prop 4 for essential sets, `0` hits for `Sigma_J`, `M_3`/`M_n`, or Open Problem 3.
12. **Citation APIs (`OCv2`, `OA`, `Crossref`, `Semantic Scholar`):**
    - `OCv2` `10.1016/j.tcs.2016.03.018`: `30` citations (top 5 checked, latest `2512.06988`).
    - `OA` `10.1016/j.tcs.2016.03.018` (`W1866396423`): `cited_by_count=59` (`+2` vs `2026-12-20` `57`; list endpoint unqueried due to prior OA `filter=cites:` 429).
    - `S2` `DOI:10.1016/j.tcs.2016.03.018`: `citationCount=47` (HTTP 200; matches `2026-12-20` `47/47`).
    - **`OCv2` `[W2]` `10.2989/16073600009485964`:** `14` citations; Crossref titles verified for the `9` post-2016 non-`1411.6432`/`2502.04146` citers (`ijar.2025.109509` Baixeries–Napoli, `tcs.2023.114030` Nourine–Vilmin, `s11083-019-09516-0` Hirai–Nakashima, `disc.2021.112399` Defrain–Nourine–Vilmin, `dam.2018.03.030` Bazin, `dam.2017.06.009` Adaricheva convex geometry, `s021949881950004x` Chiaselotti–Gentile–Infusino, `tcs.2015.10.029` Beaudou–Mary–Nourine, `978-3-030-77867-5_4` Nourine–Vilmin) — none targets Open Problem 3 or refutes $\Sigma_J$ in modular lattices.
    - `Crossref` title query for `[W2]`: confirmed `10.2989/16073600009485964` (`cites: 16`).
13. **Web search (`search_web`):**
    - `("1411.6432" OR "The joy of implications") ("optimum base" OR "modular lattice" OR "M_3" OR "Expansion 15" OR ...)`
    - `"Optimal implicational bases for finite modular lattices" "Wild" OR "10.2989" OR "Quaest" "23" "153"`
    - `"Modular lattices of finite length" "Marcel Wild" ("optimum base" OR "implicational base" OR "Sigma_J" OR "M_3" OR ...)`

## Near Misses & Why They Do Not Settle Open Problem 3

- **Wild (`arXiv:1411.6432v4`, Open Problem 4; sibling `targets/wild-1411.6432-distributive-optimum-base`):** Covers distributive non-sublattice closure operators (`IIS-C-5868`), not $\mathcal{K}$ / $\Sigma_J$ / modular lattices.
- **Adaricheva & Vilmin (`arXiv:2502.04146v2`, 2025):** Characterizes modular lattices with valid $E$-bases; does not characterize $\mathcal{K}$ or refute $\Sigma_J \subseteq \Sigma$ for optimum bases.
- **Adaricheva (*DAM* 2017, `10.1016/j.dam.2017.06.009`):** Optimum basis for *convex geometries* (not modular/general lattices).

## Disclosed Residuals

- **Paywalled `[W2]` (`10.2989/16073600009485964`, *Quaest. Math.* 23:153–161, 2000) not read:** recommend verifying at Gate 3/audit whether `[W2]` actually contained an erratum, extra hypothesis, or different optimum convention vs `1411.6432v4` L682/L1051–1052.
- **`OA W1866396423` `cited_by_count=59` (`+2` vs `2026-12-20` `57`, `+12` vs `S2 47`):** check those `2` new OA citers after OA `filter=cites:` 429 resets.
- **Paywalled VoRs unread:** `10.1016/j.tcs.2016.03.018` (mitigated by `1411.6432v4.src`), `10.1016/j.dam.2017.06.009`, `10.1016/j.ijar.2025.109509`, `10.1007/s11083-019-09516-0`; GH code search unrun under unauth limits.
