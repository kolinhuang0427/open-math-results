# Gate 3 Novelty & Pre-Promotion Check — `bastos-coregliano-dmtcs1313-layered-packing`

- **Checker:** `watch-3` (fresh independent Gate 3 check; `watch-2` ran Gate 2)
- **UTC timestamp:** `2027-01-02T01:38:03Z`
- **Verdict:** **`G3_PASS`** (unpreempted for Conjecture 4.6 refutation: $\sigma = (\widehat{2}, 2, 2) = 124365$ has $M_N < M_{N+1}$ for all $N \ge 2$; Conjecture 4.3, Question 4.8, and Myers' Conjecture 1.8 remain open)
- **OpenAlex credits:** `oa_cr=1`, `oa_rem=679` (`2` free single-DOI lookups `cu=0` + `1` billed `filter=cites:W2236114744&include_xpac=true&per-page=200`, `cu=1`)
- **Files untouched:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, `RESULTS.md` (`0` edits, `0` git/gh)

## 1. Primary Source, License, Hash & Dedup Verification

- **Paper:** Josefran de Oliveira Bastos and Leonardo Nagami Coregliano, *"Packing densities of layered permutations and the minimum number of monotone sequences in layered permutations"*, *Discrete Mathematics & Theoretical Computer Science* **18:2**, `#7` (received Oct. 28, 2015; revised June 14, 2016; accepted June 17, 2016; published June 23, 2016; `24` pp., `doi:10.46298/dmtcs.1313`, `arXiv:1510.07312v3`).
- **VoR PDF (`https://dmtcs.episciences.org/1313/pdf`):** Freshly fetched HTTP `200`, `212,232` B, SHA-256 `f8f2dfa308a6a341af3d3a153400a3528d5153012a81a6a3bdb5d2e1eb86478a` (exact match). Visually inspected pp. 1, 22, and 23: authors/order exact, p. 1 footer prints `Distributed under a Creative Commons Attribution 4.0 International License` (`CC BY 4.0`), and Conjectures 4.3 (p. 22) and 4.6 (p. 23) match `TARGET.md` verbatim.
- **DMTCS landing page (`https://dmtcs.episciences.org/1313`):** HTTP `200`, `145,173` B, `errat=0`, `corrig=0`, `cc-by=1`.
- **arXiv version check (via `tools/arxiv_fetch.py`):** `arXiv:1510.07312v3` (`v1`: 2015-10-25; `v2`: 2016-06-12; `v3`: 2016-06-21; no `v4`; eprint SHA-256 `e176debb66525555165d5ea3dc3524b36a9a496c5ac911538e34421c2ac5f209`, exact match).
- **Companion `verify.py`:** `16,055` B, SHA-256 `41a5375f4220c5097d37bdeceefffff6dfc0984fcb7a097d47dbbf067aee1cc6` (`sha8=41a5375f`, exact match); `0` `__pycache__` directories under target.
- **Dedup:** `targets/` has only `bastos-coregliano-dmtcs1313-layered-packing` (plus unrelated `oeis-A061313`); `RESULTS.md` (`0` hits), `CONTESTED.md` (`0` hits), `../open-conjectures` (`0` hits), `novelty_grep.py` (`0` hits for `1510.07312|dmtcs.1313|Coregliano|Bastos`), `isitsolved_watch.py` (`0` relevant hits across `Coregliano`, `layered permutation`, `packing density`).

## 2. Citation & Literature Checks (`2015–2027` + Pre-2015)

- **OpenAlex (`W2236114744`):** Both `10.46298/dmtcs.1313` and `10.48550/arXiv.1510.07312` merge to **`W2236114744`** (`cited_by_count=4`, `lic=cc-by`, `oa_cr=1`, `oa_rem=679`). All **`4/4`** citers inspected (including two brand-new Dec 2026 Zenodo preprints!):
  1. **`W7240221499`** — Scott Schubr, *"Layered maximizers and first-order corrections in permutation packing"*, Zenodo `10.5281/zenodo.24574968` (ed. 5, `2026-12-25`). Full PDF downloaded (`180,855` B, SHA-256 `6e56b996a2e1282e5578c4fc280429b62b35dc12e717f6061593b94fa496c293`) and `zlib`-scanned (`72,742` chars): cites Bastos–Coregliano Thm 1.3 solely for layered finite maximizers; answers KKNP 2022 Problem 3 and `1(\ell+1)\ell\cdots 2` first-order corrections (`0` hits on `124365`, `antilayer`, `4.6`).
  2. **`W7240224938`** — Scott Schubr, *"Unique maximizing permutons for the layered patterns of type (1,k,1)"*, Zenodo `10.5281/zenodo.24574970` (ed. 5, `2026-12-31`). Full PDF downloaded (`553,952` B, SHA-256 `03261c0a55c81d0ef690d1bb00c290c0d3d93b4d936cad7cf8bab4dc8c0609b7`) and `zlib`-scanned (`168,199` chars): cites Bastos–Coregliano Thm 1.4 solely to contrast `(1^{j_1}, n_1, \dots, n_{j_2})` with `(1, k, 1)` (`0` hits on `124365`, `antilayer`, `4.6`).
  3. **`W4408889723`** — Raphael Yuster, *"On the Minimum Density of Monotone Subwords"*, *E-JC* (`2025`, `10.37236/13478`; `arXiv:2407.20641v1`). `.src` scanned (`68,660` chars): monotone subwords (`0` hits on `4.6`, `4.3`, `124365`, `antilayer`).
  4. **`W7221839027`** — Jiahao Zhang, Sergey Kitaev, Artem V. Pyatkin, Xinyu Su, *"Equidistribution of mesh patterns of short length on layered permutations"*, *Discrete Math.* **350**(2):`115472` (`2027`, `10.1016/j.disc.2026.115472`). Web abstract checked: length-2 mesh-pattern equidistribution on layered permutations (unrelated enumerative combinatorics; paywalled PDF residual).
- **Adjacent recent Zenodo preprints checked (referenced by `24574968`):**
  - `10.5281/zenodo.25509327` — Scott Schubr, *"Optimal last layers in permutation packing and polynomial tolls in maximization recurrences"* (`2026-12-21`). Full PDF downloaded (`131,229` B) and `zlib`-scanned (`24,777` chars): `0` hits on `bastos`, `coregliano`, `124365`, `4.6`, `antilayer`, `block` (settles Hildebrand–Sagan–Vatter Conjs. 6.1/6.2 for `1(\ell+1)\ell\cdots 2`).
  - `10.5281/zenodo.24367714` — `mxym`, *"Every Maximizing Permuton of a Nontrivial Layered Pattern Is Layered"* (`2026-11-19`): API description confirms KKNP 2022 Problem 3 only (*"does not assert finite-order equality, uniqueness in general, or a uniform layer-count bound"*); zip download returned `HTTP 403` (stopped, residual).
  - `10.5281/zenodo.25705452` — `oscar030406/math-conjecture-blitz` (`2026-12-28`, `8` MB zip): API description lists Zhan–Bie and Hill–Luo–Trinh–Vindas-Meléndez conjectures (zip not downloaded; residual).
- **Key related paper scanned (`arXiv:2110.01723v4`):** Adam Kabela, Daniel Král', Jonathan A. Noel, Théo Pierron, *"Density maximizers of layered permutations"*, *E-JC* **29**(3):`#P3.56` (`2022`). `layer3.tex` & `layer3.bbl` scanned: cites `BasC16` only once in background; disproves Albert et al. (2002) Conjecture 2.9 using `(n, 1, \ell_1, \dots, \ell_k)` for sufficiently large $n$ (`0` hits on `124365`, `1,1,2,2`, `antilayer`, `packing complexity`).
- **Other indexes & web checks:**
  - DataCite `10.46298/dmtcs.1313`: `404` (not DataCite-registered).
  - CrossRef `10.46298/dmtcs.1313`: `HTTP 429` (not retried; residual).
  - OpenCitations v2 `doi:10.46298/dmtcs.1313`: `0` citations.
  - Semantic Scholar (`DOI:` and `ARXIV:1510.07312`): `HTTP 429` (not retried; residual).
  - HAL: `Bastos Coregliano layered` (`0`), `10.46298/dmtcs.1313` (`0`).
  - Zenodo: `1510.07312` (`0`), `layered permutations packing density` (`10` unrelated); `Schubr` queries (`25` hits each across `permutation`, `layered`, `Bastos`, `Coregliano`, `"4.6"`, `124365`) surfaced only the records checked above plus unrelated papers.
  - arXiv queries: `au:Coregliano AND layered` (`1`: self), `all:"layered permutations" AND all:"packing density"` (`1`: self), `all:"Density Maximizers of Layered Permutations"` (`1`: `2110.01723v4`).
  - Web searches (`7` queries, `2015–2027` + pre-2015 incl. Coregliano/Bastos/Price/Albert/Stromquist/Vargas/Balogh/Lidický/Volec, `124365`, `Equidistribution of mesh patterns`, `Scott Schubr`): `0` resolutions of Conjecture 4.6 (or Conjecture 4.3).

## 3. Explicit Residuals

- **Rate limits / unreachable:** CrossRef `HTTP 429`; Semantic Scholar `DOI:` and `ARXIV:` `HTTP 429`; `zenodo.24367714` zip download `HTTP 403` (API description checked); DataCite `404`.
- **Unread full texts:** `W7221839027` (Zhang–Kitaev–Pyatkin–Su *Discrete Math.* 2027, paywalled, web abstract checked); `zenodo.25705452` (`8` MB zip, API description checked).
