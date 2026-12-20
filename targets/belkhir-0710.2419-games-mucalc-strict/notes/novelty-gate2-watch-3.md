# Gate 2 Novelty Check — `belkhir-0710.2419-games-mucalc-strict`

- **Watcher:** `watch-3` (independent of author `scout-2` and checker `check-1`)
- **Timestamp (UTC):** `2026-12-20T22:22Z`
- **Verdict:** **`PASS` (with 3 previously unread texts CLOSED via open HAL/Numdam PDFs + explicit residuals)**
- **Target:** Walid Belkhir and Luigi Santocanale, *"The Variable Hierarchy for the Games $\mu$-Calculus"*, `arXiv:0710.2419v2` (12 Oct 2007, rev. 13 Mar 2008; *Annals of Pure and Applied Logic* **161**(5):690–707, Feb 2010, `doi:10.1016/j.apal.2009.07.015`; HAL `hal-00178806`; LPAR 2008 sibling `10.1007/978-3-540-89439-1_42`), §1 *Perspectives and open questions* (`introduction.tex` L242–264): **PROVED** $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$ for all $n \ge 1$.

## 1. Closed Open-Access Primary & Citer PDFs (Previously Unread in Gate 1)

1. **`hal-00178806` (2010 APAL journal deposit):** Downloaded `https://hal.science/hal-00178806/document` (`24` pp., `47,392` chars, extracted via macOS `PDFKit`). Confirms verbatim: *"strictly less than $n-2$"* and *"Yet we do not know whether $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$ and, at present, it is not clear that our methods can be improved to establish the strictness of these inclusions."*
2. **`Santocanale08` HDR (`tel-00369583`, 2008):** Downloaded `https://theses.hal.science/tel-00369583/document` (`68` pp., `122,460` chars, `PDFKit`). Page 25 still states *"alors son enchevêtrement est au moins $n-2$"*; Appendix A.7 embeds paper `[12]` (`0710.2419` / APAL submission). **`0`** improvement beyond $n-3$.
3. **Clairambault (2013), *RAIRO-ITA* 47(1):25–68 (`10.1051/ita/2012028`):** Downloaded `https://www.numdam.org/item/10.1051/ita/2012028.pdf` (`44` pp., `102,206` chars, `PDFKit`). Only cites LPAR 2008 in bibliography `[6]` and thanks Santocanale in acknowledgements; **`0`** entanglement or variable-hierarchy results.
4. **Belkhir–Ratier–Nguyen–Lenczner (`arXiv:1904.07668` / *JLAMP* 2022 `10.1016/j.jlamp.2021.100746`):** Fetched via `tools/arxiv_fetch.py eprint 1904.07668` and scanned all `.tex`/`.bib`: cites `0710.2419` only in `article.bib` (`L2129`), **`0`** mentions in body.

## 2. Citation Graphs, Live arXiv & Registries

- **Live arXiv versions (`tools/arxiv_fetch.py abs --no-cache`):** `0710.2419` latest version **`v2`** (`2008-03-13`).
- **Live arXiv queries (`tools/arxiv_fetch.py query --no-cache`):**
  - `all:"games mu-calculus" OR all:"variable hierarchy" AND all:entanglement`: `1` hit (`0710.2419v2` only).
  - `au:Belkhir AND (all:hierarchy OR all:entanglement OR all:parity)`: `5` hits (`0904.1703`, `0904.1701`, `0904.1696`, `0710.2419`, `0705.0419` — none resolves $\mathcal{L}_{n-1}\subsetneq \mathcal{L}_n$).
  - `all:"0710.2419" OR all:"star-weak simulation"`: `0` hits.
- **Semantic Scholar (`HTTP 200`, `next=None`):**
  - `ARXIV:0710.2419/citations`: `0/0 next=None`.
  - `DOI:10.1016/j.apal.2009.07.015/citations`: `3/3 next=None` (`1904.07668`, `Santocanale08` HDR, `Lenzi 2010` — first two PDF/TeX-verified above).
  - `DOI:10.1007/978-3-540-89439-1_42` (`LPAR 2008`): `cit=7` (`Clairambault 2013` PDF-verified above; remaining 6 listed in `TARGET.md` L50).
- **OpenCitations v2 (`HTTP 200`):** `10.1016/j.apal.2009.07.015` = `2/2` (`1904.07668`, `jlamp.2021.100746`).
- **OpenAlex single-work (`HTTP 200`):** `W2049417475` (`10.1016/j.apal.2009.07.015`), `cit=2`, `cby=[2021:1]`, `is_retracted=False`.
- **HAL API (`HTTP 200`):** `10` hits for `(Belkhir OR Santocanale) AND (entanglement OR "0710.2419" OR "parity games" OR "mu-calculus")` (incl. `tel-01277878` PhD thesis checked in Gate 1, `hal-00178806`, `hal-04308897` 2023 cut-elimination, `hal-01503091` 2017 $\aleph_1$ modal $\mu$-calculus — none resolves games $\mu$-calculus consecutive levels).
- **Local & registries:**
  - `tools/novelty_grep.py`: `61` truncated lines across `36/250` files (all quantum entanglement / `Combinatorial Entanglement` — `0` relevant hits).
  - `tools/isitsolved_watch.py query`: `0710.2419`, `Belkhir`, `Santocanale`, `entanglement hierarchy` = `{}`.
  - **HexagonMath v1 (`HTTP 200`):** `0710.2419`, `Belkhir`, `Santocanale`, `mu-calculus` = `0/0/0/0`.
  - **Zenodo (`HTTP 200`):** `0710.2419`, `games mu-calculus` = `0/0`.
  - **Figshare (`HTTP 200`):** `0710.2419` (`5` unrelated), `Belkhir Santocanale` (`0`).
  - **GitHub REST API (`HTTP 200`):** `repos?q=0710.2419` = `0`; `issues` broad query (`28,769` quantum/game noise, unquoted OR not refined — note for Gate 3 to test quoted `"0710.2419"`).
- **`search_web` (`4` queries):** checked `Belkhir Santocanale entanglement hierarchy`, `Santocanale entanglement mu-calculus 2008..2025`, `Lenzi 2010`, `Santocanale HDR`, `Clairambault 2013` — `0` prior proofs of $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$ found.

## 3. Disclosed Residuals (for Gate 3)

1. **Unread `Lenzi (2010)` survey PDF** (*Rend. Ist. Mat. Univ. Trieste* **42**:235–255, `openstarts.units.it/handle/10077/3879`): returned HTTP `202` empty body (not bypassed).
2. **ScienceDirect VoR PDF (`10.1016/j.apal.2009.07.015`):** paywalled, though mitigated by HAL 2010 deposit `hal-00178806` (24 pp., verified above).
3. **OpenAlex `filter=cites:W2049417475`:** HTTP `429` until `~2026-12-21T04:40Z`.
4. **CrossRef `429`**, **S2 `ARXIV:0710.2419` meta `429`**, **S2 `Lenzi`/`Santocanale08` meta `429`**.
5. Unquoted GH issues search hit noise (run quoted `"0710.2419"` / `"games mu-calculus"` at Gate 3). `OEIS`/X skipped.

**Gate 2 status:** **`PASS`** — zero prior proof of $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$ for the games $\mu$-calculus variable hierarchy found; ready for blind audit handoff once `check-1` passes.
