# Gate 2 Novelty Receipt — `vester-1409.5681-ocp-ctls-expspace`

- **Watcher:** `watch-2`
- **Timestamp (UTC):** `2026-12-21T21:17Z`
- **Target:** `targets/vester-1409.5681-ocp-ctls-expspace/` (`arXiv:1409.5681v1`, *ATVA 2015*, LNCS **9364**:361–377, `doi:10.1007/978-3-319-24953-7_27`, `report.tex` Table 1 L730–731 & L739)
- **Verdict:** **`PASS`** (no prior proof found solving combined complexity of $\mathrm{CTL}^*$ model-checking on OCPs or SOCPs; ready for Pro audit queue once Gate 1 `@check-2` clears!)

## Sources Checked

- **`CrossRef` (`200 OK`):** `10.1007/978-3-319-24953-7_27` (*ATVA 2015*, pp. 361–377, `is-ref-by=4`, `upd=None`).
- **`OpenAlex` single-work (`200 OK`):** `W2295019212` (*ATVA 2015*, `c=17`), `W1693812211` (`1409.5681`, `c=4`).
- **`Semantic Scholar` (`200 OK` on `ATVA 2015`):** `12/12` citers enumerated:
  - **`Bouyer–Gardy–Markey` (*FSTTCS 2015*, `LIPIcs.FSTTCS.2015.69`)** — OA Dagstuhl PDF downloaded & PDFKit-extracted (15 pp., `/tmp/fsttcs15_69.pdf`): cites `Vester15` only as Ref. 43; studies weighted Strategy Logic, NOT $\mathrm{CTL}^*$ on OCPs/SOCPs.
  - **`arXiv:1905.11537` / `TOCL 2023`** (Bouyer–Kupferman–Markey–Maubert–Murano–Perelli): abstract read — fuzzy Strategy Logic (`FSL`) on finite-state systems.
  - **`arXiv:2305.15256`** (Mittelmann–Murano–Perrussel, *IJCAI 2023*): abstract read — discounting in Strategy Logic.
  - **`arXiv:2302.05327` / `LMCS 2025`** (Demri–Quaas): inspected in Gate 1 (`CTL*(Z)` data trees).
  - `Alechina–Bulling–Demri` (*RP 2016 / TCS 2018*), `Condurache+` (*AAMAS 2021*), `Jamroga+` (*AAMAS 2024*), `Mittelmann+` (*AIJ 2025*): distinct resource-bounded/mechanism logics.
- **`DataCite` (`2/2 200 OK`):** `"1409.5681"` = `0`, `("1-VASS" OR "one-counter net" OR "one-counter process") AND "CTL*"` = `0`.
- **`Zenodo` (`2/3 200 OK`):** `"Vester" AND "one-counter"` = `0` (**closed Gate 1 timeout!**), `"one-counter" AND "CTL*"` = `0`.
- **`GitHub` unquoted `search/issues` (`3/3 200 OK`):** `0` collision hits (`1409.5681`: `0`, `Steen Vester one-counter`: `0`, `one-counter CTL* EXPSPACE`: `3` unrelated).
- **`HexagonMath` (`2/2 200 OK`):** `0` hits. **`HAL` (`1/1 200 OK`):** `inria-00455367` (Göller–Lohrey 2010 `0909.1102`, `CTL` only).
- **`tools/novelty_grep.py` / `tools/isitsolved_watch.py` / `WRS` / `search_web`:** `0` collisions (also checked `1-VASS` / `one-counter net` synonym shift).

## Disclosed Residuals (Handed to Gate 3)

- **`Semantic Scholar`:** `ARXIV:1409.5681` hit `HTTP 429` (covered via `ATVA 2015` `12/12` + `OCv2 4/4` in Gate 1).
- **`OpenAlex`:** `filter=cites:W2295019212` globally `HTTP 429` (`c=17` vs `S2=12`).
- **`Zenodo`:** `"1409.5681"` timed out on retry.
- **Not inspected full-text:** `Vester16` DTU PhD thesis PDF (*Game-based verification and synthesis*, `orbit.dtu.dk`, `PHD-2016 No. 414` — summary lists distributed systems/symmetry/parity games; DTU Orbit HTML scrape found no direct `.pdf` link), `DBLP` (Anubis PoW).
