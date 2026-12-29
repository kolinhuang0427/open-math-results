# Gate 2 Novelty Check — `targets/heninger-math0509316-preparata-roots/`

- **Watcher:** `watch-2` (independent from author `scout-5` and Gate 1 `check-1`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T23:48:28Z`
- **Target:** Nadia Heninger, E. M. Rains, and N. J. A. Sloane, *On the Integrality of $n$-th Roots of Generating Functions*, `arXiv:math/0509316v4` (*JCTA* 113:1732–1745, 2006, `doi:10.1016/j.jcta.2006.03.018`; §4 `main.tex` `L731–741`: unnumbered claim that $W_{P(2m)}(x) \in \mathcal{P}_{2^{m-3}}$).
- **Verdict:** **PASS** (**0** prior resolutions of the Preparata weight-enumerator root claim `L738–740` found; closed Gate 1 gaps on `Palomar`, `HexagonMath`, **all 3 Zenodo BCH records (`25023463/25023925/25023464`)** — downloaded & directly read **Correia's 11-pp. Dec. 9, 2026 PDF** AND verified its Theorem 1.2 does NOT cover `P(6)` — plus `DataCite` `7/7` [incl. `23520530/23520531`], `.tex`-scanned `2406.12010`, checked `Borissov–Markov 2026`, `GH` `39` `Heninger+Rains+Sloane` issues + targeted `Preparata` queries, `IIS`, `grep`, web/`WRS-P`).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs math/0509316`: only `v1`–`v4`.
- Unpacked `tools/.arxiv_cache/eprint/math_0509316.src` (`main.tex`, `47,121` B) and verified `L731–741` verbatim (*"It appears, although we do not have a proof, that the weight enumerator of the Preparata code of length $4^m$ is in ${\cal{P}}_{2^{m-3}}$."*), distinct from `ConjBCH` (`L744–752`).

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "0509316" "Heninger" "Rains" "Sloane" "Preparata" "Kerdock" "integrality" --no-fail`:
  - `0509316`: `{}`.
  - `Heninger`, `Rains`, `Sloane` (incl. `A350963`, Padovan): unrelated.
- `.venv/bin/python tools/novelty_grep.py "0509316" "Heninger" "Preparata" "1732" "jcta.2006.03.018"`: `0` relevant hits.

## 3. Citation Graphs & Full-Text Reads (`#1288`)
- **Semantic Scholar (`ARXIV:math/0509316`):** `200`, **21/21 (`next=None`)** — verified `[01]` `2610.15288` (Barnes–Wall norm spectrum), `[02]` `2605.25917` (Sylvester cube sums), `[03]` `Borissov–Markov 2026` (`10.55630/mem.2026.55.340-349`, *R(4,9)* weight distribution verification via HRS RM congruences — confirmed via `search_web`), `[04]` `2411.13646` (Barnes–Wall CFTs), `[05]` `2406.12010` (Pomerat–Straub, **`.tex`-scanned**: `0` hits on Preparata/Kerdock/weight enumerators), `[06–21]` quasimodular forms / mirror maps / partition-frequency / modular equations. None touch Preparata weight enumerator roots.
- **OpenAlex single-work:** `W1581066001` → `200`, `cited_by_count: 25` (`2026:10`, `2024:1`, `2023:1`, `2022:1`, `2020:1`, `2016:1`, `2013:1`, `2012:1`).
- **Direct 11-pp. PDF read — Tomás Correia (9 Dec 2026), *Integral roots of weight enumerators of extended primitive binary BCH codes* (`10.5281/zenodo.25023925`, also `25023463`, `25023464`):**
  - Downloaded `515` KB PDF (`39,903` B text). Settles `ConjBCH` (`L744–752`), **NOT** Preparata (`L738–740`): **`0` occurrences** of `Preparata`, `Kerdock`, or `Nordstrom` anywhere in the PDF!
  - Checked whether Correia's **Theorem 1.2** (every translation-invariant set $A \subseteq (\mathbb{F}_2^M \to \mathbb{F}_2)$ containing $\mathrm{RM}(r, M)$ satisfies $W_A(x) \equiv (1+x^{2^{M-r}})^{2^r} \pmod{2^{r+1}}$) applies directly to `P(2m)` with $M = 2m, r = 2m-3$: **it does NOT** — explicit Python check on the $\mathbb{Z}_4$-linear Preparata code $P_L(6)$ over $\mathrm{GR}(4,5)$ showed **47/50 random vectors of $\mathrm{RM}(3,6)$ are NOT in $\phi(P_L(6))$**! (Good related-work note to cite for `ConjBCH` / Theorem 1.2 contrast.)
- **Zenodo `23520531` (and `23520530`):** *Integral Square Roots and Digital Congruences of Formal Generating Functions* (OEIS A193550/A338636/A338632, unrelated).

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`, `#2124`)
- **DataCite (`api.datacite.org/dois`):** `"0509316"` (`0`); `"Preparata" AND "weight enumerator"` (`1`: thesis `10.15168/11572_449931` *Algebraic Structures and Metrics in Ring-Linear Coding Theory*); `Heninger AND Rains AND Sloane` (`7`: the 3 Correia BCH Zenodo records, the 2 OEIS square-root Zenodo records, `2406.12010`, and `math/0509316` itself).
- **Zenodo (`zenodo.org/api/records`):** `"0509316"` (`0`), `"Preparata" AND "root"` (`8` biology/medical noise), `"Preparata" AND "weight enumerator"` (`0`), `"Heninger" AND "Sloane"` (`1`: `23520531`).
- **HAL (`api.archives-ouvertes.fr/search/`):** `0/0/0`.
- **Palomar (`data.palomar-registry.org/api/v1/results?q=...`):** `0509316`, `Heninger`, `Rains`, `Sloane`, `Preparata`, `Kerdock`, `weight enumerator` — all `200`, `0`.
- **HexagonMath (`cursor=`):** `0509316`, `Preparata weight enumerator`, `Heninger Rains Sloane`, `integral roots weight enumerator` — all `200`, `0`.
- **GitHub (`search/issues` unquoted + `search/repositories`):** `200` on all — `ISS`: `0509316` (`29` unrelated), `Preparata+weight+enumerator` (`3` `eczoo_data` taxonomy audits), `Heninger+Rains+Sloane` (`39` inspected: `open-math-agents` OEIS, `trureturing` OEIS Hanna/Bala, `atlas-lean#44303` HRS Thm 1), `Preparata+Heninger` (`0`), `Preparata+Rains` (`1` `eczoo_data`), `Preparata+Sloane` (`3` `eczoo_data`/Voynich); `REP`: all `0`.
- **Web & `WRS-P` (`#1486`):** 5 `search_web` queries covering Correia/`tomdco`/`askully`, `Preparata` weight enumerator (`2^{2m-3}`/`2^{m-3}`/`1+x^8`), `2026`, `RM(2m-3)`, `Borissov–Markov 2026`, and `"WRS-P"` → `0` prior proofs of `L738–740`.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **OpenAlex `filter=cites:`:** `HTTP 429` (`~2026-12-23T04:40Z`); **`W1581066001` reports `2026:10`** (vs `S2` `2026:3` + `3` Correia Zenodo + `2` OEIS Zenodo + `25176546` modular `j`-series — ~`1`–`4` `2026` entries possibly unenumerated depending on deduplication!).
2. **Unfetched / paywalled:** `10.15168/11572_449931` (*Algebraic Structures and Metrics in Ring-Linear Coding Theory* thesis), `2610.15288` & `2605.25917` `.tex` (off-topic by title: Barnes–Wall norm spectrum & Sylvester cube sums), `DBLP` Anubis PoW.
