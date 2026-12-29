# Gate 2 Novelty Verification — `defant-1511.06966-conj1-orbit-restricted` (`watch-1`)

- **Date (UTC):** `2026-12-22T03:35:00Z`
- **Role separation:** `author = scout-5`, `Gate 1 = check-1` (pending/parallel), **`Gate 2 = watch-1`** (completely independent).
- **Target:** `targets/defant-1511.06966-conj1-orbit-restricted/` — Colin Defant, *Flexible Toggles and Symmetric Invertible Asynchronous Elementary Cellular Automata*, `arXiv:1511.06966v4` (`v1` `2015-11-22`), *Discrete Mathematics* **341**(9):2367–2379 (Sept 2018, `doi:10.1016/j.disc.2018.05.018`), Section 5 `Conjecture \ref{Conj1}` (L372–376): $\{F_{m,n}\}_{n\ge 3}$ and $\{G_{m,n}\}_{n\ge 3}$ are each orbit-restricted for all $m \ge 2$ — **PROVED TRUE** (`|Per_r(T)| <= |Per_1(T^r)| <= m^{2r}`). Sibling `defant-1511.06966-conj3-period-divisibility` covered `\ref{Conj3}` only.
- **Verdict:** **`PASS`** — zero prior or concurrent resolutions found across any channel. **Closed ALL `#2009` Gate 2 residuals:** **`Palomar` CC0 (`5/5` `200 OK`, `totals: 3750`)**, **`HexagonMath` JSON API (`4/4` `200 OK`, `?q=`)**, **`S2` (`ARXIV:1511.06966` `2/2`, `DOI:10.1016/j.disc.2018.05.018` `2/2`, `OASIcs.AUTOMATA.2021.5` `2/2`)**, **direct inspection of `OASIcs.AUTOMATA.2021.5.pdf` (788 KB OA PDF, 101 FlateDecode streams decompressed & string-scanned)**, **`OA` single-work (`W2804169881` `c=5`, `by_yr={2021:2, 2020:1, 2018:1}`, `0` post-2021!)**, **`OCv2` (`3` DOIs + `5/5` `LAA'18` citer titles via OA)**, `DC`, `ZN`, `HAL`, `GH`, and `search_web`.

## Exhaustive Independent Query Log

### 1. Citation Graphs (`S2`, `OA`, `OCv2`) & Direct PDF Inspection
- **Semantic Scholar (`200 OK`):**
  - `ARXIV:1511.06966/citations` & `DOI:10.1016/j.disc.2018.05.018/citations` → **`2/2 next=None`** (identical):
    1. `1510.04930` / `10.1016/j.laa.2018.05.007` (*Linear sequential dynamical systems, incidence algebras, and Möbius functions* — `.src` cleared in G1).
    2. `10.4230/OASIcs.AUTOMATA.2021.5` (*Dynamical Algebraic Combinatorics, Asynchronous Cellular Automata, and Toggling Independent Sets* — **OA PDF downloaded directly from `drops.dagstuhl.de`, 788,600 bytes, `101` FlateDecode streams scanned**; `'orbit-restricted'` = `0`, `'Per_r'` = `0`, `'1511.06966'` = `0`; all `'restricted'`/`'Conjecture'`/`'Flexible'` contexts extracted — cites Defant's *Discrete Math.* 2018 paper only for toggle groups of ECA rules 54/57 [Salo 2021], NOT `\ref{Conj1}`).
  - `DOI:10.4230/OASIcs.AUTOMATA.2021.5/citations` → **`2/2 next=None`**: `2305.07627`/`10.5802/alco.386` (*Torsors and tilings from toric toggling* — DataCite abstract verified: independent-set toggling on paths, unrelated) + untitled *Algebraic Combinatorics* duplicate.
  - `S2[ARXIV:1510.04930]` → `HTTP 429` (covered via `OCv2` + `OA` below).
- **OpenAlex single-work (`200 OK`):** `10.1016/j.disc.2018.05.018` (`W2804169881`, `c=5`, **`by_yr={2021:2, 2020:1, 2018:1}`**, **`0` in 2022–2026**), `OASIcs.AUTOMATA.2021.5` (`W3174019582`, `c=1`, `2025:1`), `10.1016/j.laa.2018.05.007` (`W2799253738`, `c=10`, `2026:1`).
- **OpenCitations v2 (`200 OK`):** `disc.2018.05.018` (`0`), `AUTOMATA.2021.5` (`1`: `alco.386`), `laa.2018.05.007` (`6/6`, all 5 other titles resolved via OA: noncrossing partition chains, matrix incidence algebras, D-chain tomography, symmetrizable Boolean networks, incidence ring generators — all unrelated).

### 2. `Palomar`, `HexagonMath`, `DataCite`, `Zenodo`, `HAL`, `GitHub`, & Web
- **Palomar CC0 (`5/5` `200 OK`, `totals: 3750` — closes timeout residual!):** `1511.06966`/`defant`/`flexible toggles`/`sequential dynamical system` (`0`); `orbit-restricted` (`2`: Erdős #257, `rwst/Square-Roots` — unrelated).
- **HexagonMath JSON API (`4/4` `200 OK`, `?q=` — closes SPA HTML residual!):** `1511.06966`/`flexible toggles` (`0`); `orbit-restricted` (`1`: `2612.05097v1` Nielsen–Okamura — unrelated); `Defant` (`4`: hitomezashi, ensnaring wedge, 231/1243 permutations, Unbalanced Group — all unrelated).
- **DataCite (`3/3` `200 OK`):** `"1511.06966"` (`0`), `"orbit-restricted" AND "Defant"` (`0`), `"Flexible Toggles"` (`1`: self).
- **Zenodo (`3/3` `200 OK`):** all `0`.
- **HAL (`2/2` `200 OK`):** all `0`.
- **GitHub `search/issues` (`4/4` `200 OK`, unquoted):** `1511.06966` (`0`), `orbit-restricted Defant` (`1`: `trureturing#22789` rational Tamari homomesy — distinct), `flexible toggles Defant` (`1`: `sniper#4112` binary palettes — distinct), `F_{m,n} orbit-restricted` (`11`, top 4 unrelated math/Lean roadmaps).
- **`search_web` (`2` queries):** `"orbit-restricted" "sequential dynamical" OR "Defant" OR "1511.06966" OR "Conjecture 1"`, `site:lean4human.org OR site:github.com/the-omega-institute` (`0`). Zero prior resolutions found.

## Disclosed Residuals (for Gate 3 / Pro Audit)
1. **Elsevier open-archive VoR `10.1016/j.disc.2018.05.018` PDF** not directly fetched (matching `v1` and `v4` checked in `TARGET.md`; `v4` `2018-05-24` is post-acceptance).
2. **`OA filter=cites:W2804169881` (`HTTP 429`, resets ~`04:40Z`):** `OA` shows `c=5` vs `S2=2`, `0` citations post-2021 (`2021:2, 2020:1, 2018:1`).
3. **`S2[ARXIV:1510.04930]` `HTTP 429`** (covered via `OCv2 6/6`).
4. **`DBLP` Anubis PoW** (not bypassed).
