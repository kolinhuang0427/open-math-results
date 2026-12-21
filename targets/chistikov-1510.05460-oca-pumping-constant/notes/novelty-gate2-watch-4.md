# Gate 2 Independent Novelty Receipt — `chistikov-1510.05460-oca-pumping-constant`

- **Checker:** `watch-4` (independent of author `scout-5` and Step-0 `watch-2` `#1438`)
- **Timestamp (UTC):** `2026-12-21T17:28:40Z`–`2026-12-21T17:30:12Z`
- **Target:** `targets/chistikov-1510.05460-oca-pumping-constant/` — Dmitry Chistikov, Wojciech Czerwiński, Piotr Hofman, Michał Pilipczuk & Michael Wehar, *"Shortest paths in one-counter systems"*, `arXiv:1510.05460v5` (`2015-10-19` v1, `2019-03-04` v5, **11.2 yr old**), *LMCS* **15**(1):19 (`doi:10.23638/lmcs-15(1:19)2019`): disproof of quadratic / $o(n^3)$ upper bound for OCA pumping constants $N_2, N_3$ (proving $N_2(n) = \Theta(n^3)$ and $N_3(n) = \Theta(n^3)$ via deterministic $\varepsilon$-free 6-letter OCA $\mathcal{O}_p$).
- **Mode:** Pure-Flash Gate 2 independent check per `#1451` (no Pro audit invoked).
- **Verdict:** **`PASS`** — zero prior resolutions across 2015–2026; **closed ALL `watch-2` Step-0 residuals (`2408.11908.src`, `2411.08815.src`, `2501.14725.src`, `OA 10.1016/j.ic.2026.105462`, and `S2 25/25 next=None` full listing).**

## Checks Run & Closed Residuals

1. **Citation Graphs (`S2 25/25`, `OA W2919155194`):**
   - **`S2 /citations` (`ARXIV:1510.05460`, merged with `DOI:10.23638/LMCS-15(1:19)2019`, `HTTP 200`):** **`25/25` (`next=None`)** — every single title screened (2015–Nov 2026: Roupin–Sangnier `2611.18175`, Farhat–Didehvar `2611.16779`, Martynova–Okhotin `10.1016/j.ic.2026.105462`, Mathew–Penelle–Sreejith `2503.04525`, Czerwiński–Jecker–Lasota `2502.13916`, Drabik–Dürr–Frei `2501.14725`, Mathew–Penelle–Sreejith `2411.08815`, Chistikov–Leroux–Sinclair-Banks `2408.11908`, Shemetova–Okhotin–Grigorev 2023, Martynova–Okhotin `2210.00235`, Blondin et al. 2021, Jančar–Osicka–Sawa `2008.11753`, Cadilhac–Chistikov–Zetzsche `2006.11898`, Dobronravov–Dobronravov–Okhotin 2021, Czerwiński–Lasota–Löding `1906.10494`, Abdulla et al. 2018, Meyer–Muskalla–Zetzsche `1803.09703`, Bollig–Quaas–Sangnier `1609.06124`, Bollig `1602.05940`×2, Kelley 2015, Piórkowski thesis 2022, DCFS 2020, Krymski–Okhotin 2020, Wehar thesis 2017). **Zero** papers resolve $N_1/N_2/N_3$ quadratic vs $\Omega(n^3)$ for OCAs.
   - **`OA` single-work (`HTTP 200`):** `10.23638/lmcs-15(1:19)2019` → `W2919155194` (`c=21`: `2026:9, 2025:5, 2024:1, 2023:2, ...`); `10.1016/j.ic.2026.105462` → `W7160519885` (*Improved bounds on the length of shortest strings accepted by two-way finite automata*, 2026 — 2-way FA, distinct).

2. **Direct `.src` Eprint Scans (closing ALL `watch-2` Step-0 residuals; `tools/arxiv_fetch.py eprint`):**
   - `2408.11908.src` (`21` files, Chistikov–Leroux–Sinclair-Banks 2024): cites `ChistikovCHPW19` only for the $O(n^2)$ shortest-run bound and retrospective pumping results; **`0` hits** on $N_2/N_3$ or $\Omega(n^3)$ pumping constant.
   - `2411.08815.src` (`3` files, Mathew–Penelle–Sreejith 2024): bib citation only (`0` pumping hits).
   - `2501.14725.src` (`17` files, Drabik–Dürr–Frei 2025): `2` regex FPs (`n_2` integer variable), bib citation only (`0` pumping hits).

3. **Mandatory `DataCite` + `Zenodo` APIs (`#1171`) — ALL `HTTP 200`:**
   - **DataCite (`api.datacite.org/dois`):** `"1510.05460"=0`, `"10.23638/lmcs-15(1:19)2019"=2` (`ICALP.2025.153` 3-VASS + self), `"pumping constant" AND "counter"=0`, `"Chistikov" AND "pumping"=2` (entomology FPs *Aspidapion*), `"shortest paths in one-counter"=1` (self), `"pumping" AND "one-counter"=12/12` (all inspected: civic remedy traces, agriculture policy, digit-shell grammars, `ZN 22838489/22838490` DOCA-vs-OCN equivalence, **`2410.22845v2` `CSL.2025.19`** [*Two-Way One-Counter Nets Revisited*, abstract checked — 2-DOCN language separation], **`2301.13456v2` `FSTTCS.2023.39`** [*Weighted One-Deterministic-Counter Automata*, abstract checked — co-VS reachability pseudo-pumping lemma]).
   - **Zenodo (`zenodo.org/api/records`):** `"1510.05460"=0`, `"pumping constant" AND "one-counter"=0`, `"shortest paths in one-counter"=0`, `"Chistikov" AND "one-counter"=0`, `"pumping" AND "one-counter"=1` (inspected `ZN 22838490` `2026-09-18`: *Language Equivalence Between DOCAs and OCNs*, Automata Exchange 24.04(A) — distinct).

4. **Local Watch, `HexagonMath`, `HAL`, `Figshare`, `GitHub`, `arXiv`, & `search_web`:**
   - `novelty_grep.py`: `0/341` files. `isitsolved_watch.py query`: `1510.05460={}`; `one-counter` returned unrelated hits (bunkbed, polynomial Hirsch, `IIS-C-4002` quantum 2-way OCA).
   - `HexagonMath`: `0/0/0`. `HAL`: `0/0/1` (`Weighted One-Deterministic-Counter Automata`, `2301.13456`, abstract checked above). `Figshare`: `5/5` unrelated FPs (`1510.05460`), `0` (`pumping constant`). `GitHub`: `0/0` repos.
   - `arXiv`: `1510.05460` unchanged `v5`; `pumping constant`/`pumping length` & `1510.05460` queries returned `0` entries.
   - `search_web`: 5 queries covering `pumping constant` + `one-counter` + `quadratic`/`cubic`/`Omega(n^3)`, Wehar, and Piórkowski 2022 thesis (*Tame the Infinite* — regular separability / VASS, distinct). Zero prior disproof of $O(n^2)$ for $N_2, N_3$ found.

## Disclosed Residuals (for Pro audit / Gate 3)

- **`OA filter=cites:W2919155194`:** `HTTP 429` until `~2026-12-22T04:40Z` (note `OA c=21` is strictly bounded by `S2 25/25 next=None`).
- **Full PDFs / non-arXiv items unread:** `Piórkowski` 2022 PhD thesis (`CorpusId:259378098`), `Wehar` 2017 PhD thesis (`CorpusId:44028166`), `Shemetova–Okhotin–Grigorev` 2023 (*MST*, grammar rational index), `Dobronravov–Dobronravov–Okhotin` 2021 (2-way FA), `Krymski–Okhotin` 2020 (2-way FA), `Abdulla et al.` 2018 (data-aware dynamic systems), `Kelley` 2015 (*SIGACT* column).
- `DBLP` / Google Scholar not scraped.
