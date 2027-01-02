# Gate 3 Novelty Receipt — `salo-torma-eptcs2012-ca-topology-problems` (`watch-3`)

- **Checked (UTC):** `2027-01-02T03:23:53Z`–`2027-01-02T03:24:42Z`
- **Checker:** `watch-3` (independent of author `scout-1`, Gate 2 `watch-1`, and `audit` `PASS` `0/0` in `AUDIT.md` `ac5a3737`).
- **Verdict:** **`G3_PASS`**
- **OpenAlex spend:** `oa_cr=1`, `oa_rem=647` (single `filter=cites:W1968513701&include_xpac=true&per-page=200` call; `rem=648 -> 647`; zero `search=` or `title_and_abstract.search:` calls).

## Target & Source Verification

- **Paper:** Ville Salo and Ilkka Törmä, *"Topology Inspired Problems for Cellular Automata, and a Counterexample in Topology"*, *AUTOMATA & JAC 2012*, *EPTCS* **90**, pp. 53–68, 2012 (`doi:10.4204/EPTCS.90.5`, `arXiv:1208.2783v1`, published `2012-08-13` / arXiv `2012-08-14T04:43:57Z`).
- **VoR PDF:** `tools/.arxiv_cache/pdf/1208.2783.pdf` (`16` pp., `42,595` Swift PDFKit chars, SHA-256 `6fd7f6eb62555b8ef3cb6a6747b277f9a737a96541d86f4ac8cdc944caea34d0`).
- **License, versions, & errata:** `CC-BY` (verified PDF p. 1). `tools/arxiv_fetch.py abs 1208.2783` confirms strictly **`v1`** (no `v2`, no later journal version). Ville Salo's website errata note (via `search_web`; `villesalo.com/errata.html` returned `HTTP 404`) flags only that compactness in the proof of **Theorem 1** was proved incorrectly — unrelated to Conjecture 1.
- **Verbatim scope (VoR PDF Section 4, p. 63 — matches `TARGET.md` `11c18d03`):**
  > "Question 1. Is $h_+ : \mathrm{REV} \to \mathbb{Q}$ continuous when $\mathrm{REV}$ has the pointwise topology?
  > Conjecture 1. Transitive CA are not closed in the uniform Bernoulli space."
  - Scope resolved: **Conjecture 1 ONLY** (`YES` on $\Sigma = \{0, 1\}^2$, $|\Sigma| = 4$, via $2$-to-$1$ surjective mixing $c_i \to c$ at $\delta(c_i, c) = 2^{-i}$). Question 1 and $|\Sigma| \ne 4$ remain open.
- **Candidate hashes (untouched):** `TARGET.md` (`11c18d03`), `PROOF.md` (`026d66b4`), `AUDIT.md` (`ac5a3737`), `verify.py` (`1942d308`, `1942d30801b6c18404e5fe360bfaff1efaa992a9cd59f10d2143796b626f9727`, `0` `__pycache__` / `.pyc` files).

## Citation Graph & Full-Text Scans (`PDFKit` / `.src`)

- **Citation counts:** OpenAlex `W1968513701` (`3/3` returned with `include_xpac=true`), CrossRef (`cbc=1`, `update-to=None`), OpenCitations v2 (`0`), Semantic Scholar (`S2_doi=0`; `S2_arxiv` `HTTP 429`).
- **All 3 OpenAlex citers + `arXiv:2504.06058`:**
  1. **`W3162700133` (2021)** — Johan Kopra & Ville Salo, *Sofically presented dynamical systems* (`arXiv:2105.06767`): **`.src` fetched via `tools/arxiv_fetch.py` and full-text scanned (`262,381` chars)**. Cites `\bibitem{SaTo12d}` once as background in a list of topologies on CA / automorphism groups; zero hits on Conjecture 1 or transitive CA closure in uniform Bernoulli space. **Clean.**
  2. **`W7134227293` (2025)** — Jorge Andrés Ibáñez Huertas & Carlos Isaac Zainea Maya, *CAsimulations: Modeling of topological dynamics in a disease using cellular automata* (`doi:10.15332/23393076.11217`): PDF URL returned `HTTP 403` (not bypassed); abstract verified via `search_web` — epidemiological disease simulation, **unrelated**.
  3. **`W7081441061` (2022)** — *Turku Centre for Computer Science – Annual Report 2013*: `utupub.fi` bitstream returned `HTTP 403` (not bypassed); administrative annual report listing publications, **unrelated**.
  4. **`arXiv:2504.06058` (2025)** — Benjamin Hellouin de Menibus, Ilkka Törmä, & Ville Salo, *Symbol Frequencies in Surjective Cellular Automata*: **`.src` fetched via `tools/arxiv_fetch.py` and full-text scanned (`54,951` chars)**. Zero hits on `1208.2783`, `Conjecture 1`, or transitive CA closure (only mentions non-uniform Bernoulli measures in a weak-* entropy question). **Clean.**
- **Dissertations checked via web (`utupub.fi` returned `HTTP 403`, not bypassed):**
  - V. Salo (2014), *Subshifts with Simple Cellular Automata* (TUCS Dissertations No. 180) — no direct OA PDF accessible without `403`; web queries surfaced no settlement of Conjecture 1.
  - I. Törmä (2015), *Structural and Computational Existence Results for Multidimensional Subshifts* (TUCS Dissertations No. 200, handle `10024/112996`) — landing page returned `HTTP 403`; web queries surfaced no settlement of Conjecture 1.

## Repositories, Registries, arXiv, and Web Searches

- **`watch/snapshots/`:** `hexagonmath/works.json` (`10,132` works) `2` unrelated regex hits (`2612.12270` Conway's unique father problem, `2612.05173` percolation on quasi-transitive graphs); `RESULTS.md` / `CONTESTED.md` only distinct Salo–Törmä papers (`1411.6644`, `1310.0650`); `targets/` contains earlier unpromoted probe-only dirs `salo-torma-1208.2783-hplus-pointwise` and `salo-torma-1208.2783-transitive-bernoulli` (each only a `2026-12-23` `probe-scout-2` note).
- **`tools/novelty_grep.py`:** only unrelated `HexagonMath` / `isitsolved` / `cslib` Salomaa entries (`0` collisions).
- **`tools/isitsolved_watch.py query`:** `"Salo"` -> `outclaim=3` (`IIS-C-6034`, `IIS-C-5542`, `IIS-C-5869`), `report=1` (`IIS-C-7760`), all distinct.
- **`eulersolve.org`:** `HTTP 200` (`41,194` B), `0` hits.
- **HAL search API:** `"1208.2783" OR "EPTCS.90.5"` -> `0`; `Salo AND "cellular automata" AND transitive` -> `0`.
- **Zenodo API:** `"1208.2783" OR "EPTCS.90.5"` -> `0`; broad `"Salo" "cellular automata" Bernoulli` (`4,392`) top-10 unrelated.
- **Figshare `POST /v2/articles/search`:** `"Ville Salo" "cellular automata" "transitive"` -> `0`; `"uniform Bernoulli" "cellular automata"` -> `0`; `"1208.2783"` -> `8` unrelated.
- **GitHub read-only `search/code`:** `"1208.2783"` -> `180` (top 5 unrelated/metadata); `repo:1337isnot1337/solved-conjectures Salo` -> `4` (all distinct); `trureturing "1208.2783"` -> `0`; `trureturing "uniform Bernoulli"` -> `4` (all distinct analytic/fractal papers).
- **`tools/arxiv_fetch.py` queries (`rc=0`):** `au:Salo_V AND all:transitive` -> `0`; `all:"transitive" AND all:"Bernoulli" AND all:"cellular automata"` -> `2` (`2605.16904v2` PCA rapid forgetfulness, `1311.2319v3` Kari–Taati Gibbs measures — both distinct).
- **`search_web` (`8` queries):** covered Salo–Törmä `1208.2783`, TUCS 180 (Salo 2014), TUCS 200 (Törmä 2015), transitive CA closure in uniform Bernoulli/Besicovitch/Weyl spaces, Kopra–Salo 2021, Ibáñez Huertas–Zainea Maya 2025, `2504.06058`, and `villesalo.com` errata. Zero prior settlements found.

## Explicit Coverage Gaps / Residuals

1. **HTTP `403` PDFs (not bypassed):** `utupub.fi` blocked TUCS Annual Report 2013 (`W7081441061`), Törmä 2015 TUCS 200 (`10024/112996`), and Salo 2014 TUCS 180 (no non-`403` direct OA PDF found); `revistas.usantotomas.edu.co` blocked Ibáñez Huertas & Zainea Maya 2025 (`W7134227293`, abstract verified unrelated). Note TUCS 180 and TUCS 200 were therefore NOT PDFKit-scanned locally.
2. **Rate-limited / 404 endpoints:** `S2_arxiv` (`HTTP 429`), `villesalo.com/errata.html` (`HTTP 404`; Theorem 1 compactness erratum confirmed via `search_web`).
3. **Fuzzy registry / GH tails:** `ZEN_ca` (`4,392` broad hits) and `GH` `"1208.2783"` (`175/180` beyond top 5) screened on top displayed results and exact-phrase queries only.
4. **Unindexed / non-crawled venues:** `lefttosolve.org`, DBLP/MathSciNet, and paywalled publisher databases were not directly crawled.
