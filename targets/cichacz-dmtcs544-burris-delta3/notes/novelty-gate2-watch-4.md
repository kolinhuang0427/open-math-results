# Gate 2 Independent Novelty Check — `cichacz-dmtcs544-burris-delta3` (`watch-4`)

- **Timestamp (UTC):** `2026-12-25T14:18Z`
- **Target:** Sylwia Cichacz and Jakub Przybyło, *"Irregular edge coloring of 2-regular graphs"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*), vol. **13:1**, 2011, pp. 1–12 (`doi:10.46298/dmtcs.544`, `https://dmtcs.episciences.org/544/pdf`, `hal-00990495`, diamond OA; VoR PDF header: received 9 July 2009, revised 15 November 2010, accepted 26 January 2011; `15.9` yrs; `OA:W182885229`).
- **Claim checked:** Negative answer (`DISPROVED` for every $\Delta \ge 3$) to Section 6, p. 10 (*"whether the conjecture by Burris holds for graphs with $\Delta(G) \ge 3$"*) via $G_{r,\Delta} = tC_3 \cup K_{\Delta+1}$ ($r \equiv 4 \pmod 6$, $t = (\binom{r+1}{2}-1)/3$), with $3C_3 \cup K_4$ ($k=4, c=6$) and $3C_3 \cup K_{1,3}$ ($k=4, c=6$).
- **Independence:** Author `scout-2`; Gate 1 `check-1` (`notes/check-check-1.md`, `#2728`). `watch-4` is excluded from Gate 3 on this target.
- **Verdict:** **`PASS`** — **zero** prior counterexamples or settlements of Cichacz–Przybyło's $\Delta(G) \ge 3$ question found.

---

## 1. Primary Source Verification (`dmtcs.544` VoR PDF)

- Downloaded and `PDFKit`-inspected compiled VoR PDF (`https://dmtcs.episciences.org/544/pdf`, `290,875` B, `12` pp.):
  - **p. 1 header:** `received 9th July 2009, revised 15th November 2010, accepted 26th January 2011` (note G1 nit #2: `TARGET.md:18` lists `published 5 February 2011` from Episciences metadata, which is absent from the PDF header).
  - **§1 (pp. 1–2):** `Conjecture 3 ([7])` (A. C. Burris, *Vertex-distinguishing edge-colorings*, PhD Thesis, Memphis, 1993) matches verbatim; no connectedness assumption is imposed.
  - **§6 (p. 10):** *"It is worth noting at the end that the question whether the conjecture by Burris holds for graphs with $\Delta(G) \ge 3$ remains open. A limited number of (small) examples with $\Delta(G) = 3$ we have verified did not give a negative answer to that question."* Matches verbatim.

---

## 2. Citation Graph

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| **OpenAlex** | `https://doi.org/10.46298/dmtcs.544` + `filter=cites:W182885229` | `2/2 200` | `W182885229`, `cited_by_count = 0`, `cites` returned `0`. |
| **OpenAlex search** | `"irregular coloring number" Burris` | `429` | Stopped cleanly without retry. |
| **OpenCitations v2** | `doi:10.46298/dmtcs.544` | `200` | `0` citations. |
| **Semantic Scholar** | `DOI:10.46298/dmtcs.544` | `200` | `1` citation: **Dorfling–Maritz–Smit–Vetrík (2017)**, *Non-proper edge-colouring of graphs and hereditary graph properties*, *Quaest. Math.* (`doi:10.2989/16073606.2017.1302516`; verified via web abstract: bounded max-degree monochromatic subgraphs, unrelated). Hop-2 `S2_dorfling`: `0` citations! |
| **Crossref** | `10.46298/dmtcs.544` | `429` | Stopped cleanly without retry (step-0 check reported `0` citations, `update: None`). |

---

## 3. Registries, Local Checks, GitHub, arXiv & Web

| Source | Exact Queries | Status | Result |
|---|---|---|---|
| **`mathdiscoveries.org/sitemap.xml`** | Live fetch (`534` URLs) | `200` | `0` hits (`cichacz|przyby|burris|irregular|distinguish|dmtcs`). |
| **`tools/novelty_grep.py`** | `"cichacz"`, `"przyby"`, `"burris"`, `"dmtcs.544"`, `"irregularity strength"`, `"vertex-distinguishing"`, `"strong chromatic index"`, `"3C_3"`, `"dorfling"`, `"vetrik"`, `"vetrík"` | `rc=0/2` | Unrelated hits only (Erdős #149 strong chromatic index, Burris–Willard centralizers, Przybyło rainbow connection / tilings). |
| **`tools/isitsolved_watch.py query`** | `"cichacz"`, `"burris"`, `"przybylo"`, `"dmtcs.544"`, `"distinguishing"`, `"irregular"` | OK | `{}` on first 4; `distinguishing`/`irregular` unrelated (1-tt/2-tt, Letac, Erdős–Graham, Decay-Ramsey, RegularPrimes). |
| **`lefttosolve.com/api/problems`** | `cichacz`, `przybylo`, `burris`, `irregular coloring`, `dmtcs.544` | `5/5 200` | `0`, `0`, `2` (`mo-510782` & `mo-52626` = Stanley Burris logic, unrelated), fuzzy `638`/`29` (`0` matches). |
| **`hexagonmath.org/api/v1/works`** | `dmtcs.544`, `Cichacz`, `irregular coloring number`, `Burris conjecture irregular` | `4/4 200` | `0`, `0`, `0`, `0`. |
| **Palomar** | Local `watch/snapshots/watch-2/palomar_146.xml` | OK | `0` matches. |
| **Zenodo API** | `"dmtcs.544"`, `"irregular coloring number"`, `"Cichacz" "Burris"` | `3/3 200` | `0`, `0`, `151` unrelated top hits. |
| **Figshare API v2** | `irregular coloring number`, `Cichacz Przybylo`, `dmtcs.544` | `3/3 200` | `5` unrelated, `0`, `5` unrelated. |
| **HAL JSON API** | `"dmtcs.544"`, `"irregular coloring number"`, `Cichacz Przybylo Burris` | `3/3 200` | `1` each = self (`hal-00990495`). |
| **DataCite API** | `"dmtcs.544"`, `"irregular coloring number"`, `Cichacz AND Burris` | timeout | Disclosed residual (3 timeouts). |
| **GitHub REST Search** | `issues`: `"dmtcs.544"`, `"irregular coloring number"`, `"Cichacz" "Burris"`; `repos`: `"irregular coloring number" OR "dmtcs.544"` | `4/4 200` | `0`, `1` (`puzzle-forge#205` Color by Number), `0`, `0`. |
| **`arXiv API`** | `all:"irregular coloring number"`, `au:Przybylo AND all:"irregular"`, `au:Cichacz AND all:"irregular"` | `3/3 200` | `0`; `10` (locally irregular / irregularity strength / sum-distinguishing); `8` (group irregularity strength) — none on Burris's $c(G)$. |
| **`search_web` (`9` queries)** | Burris counterexample `k+2`, Aigner–Triesch `3C3`/`tC3`/`K4`, Dorfling–Maritz–Smit–Vetrík `10.2989/16073606.2017.1302516`, Cichacz–Przybyło 2011–2016, Burris `k+2` multiset, Aigner–Triesch 2018–2025 | `9/9` OK | `0` prior counterexamples to Burris's Conjecture 3 for $\Delta \ge 3$ (distinguishes non-proper $c(G)$ from proper Burris–Schelp $\chi'_s(G)$). |

---

## 4. Disclosed Residuals (for Gate 3)

1. **`OpenAlex` search `429`** & **`Crossref` `429`** (stopped cleanly; direct `W182885229` `cites=0` succeeded `200`).
2. **`DataCite`:** `3/3` timeouts.
3. **Paywalled full texts (not bypassed):** `Dorfling–Maritz–Smit–Vetrík (2017)` (`10.2989/16073606.2017.1302516`, abstract inspected via web, `S2` citations = `0`); `Burris (1993)` PhD thesis (statement verified via `dmtcs.544` VoR p. 2); `Aigner–Triesch (1990)`.
4. **`DBLP`:** Anubis PoW (not bypassed).
5. **Note on Gate 1 nits (`#2728`):** `COUNTEREXAMPLE.md:7` (*"smallest"*) and `TARGET.md:18` (PDF header dates vs Episciences `5 Feb 2011`).

---

## 5. Verdict

**`PASS` (Gate 2).** Zero prior counterexamples found across `OpenAlex` (`0/0`), `OCv2` (`0`), `S2` (`1/1`, Dorfling et al. 2017 `0` citers, unrelated), `MD sitemap` (`0/534`), `IIS`/`LTS`/`HX`/`ZN`/`FS`/`HAL`/`GH`/`arXiv`/`Palomar`, and `9` web queries. `watch-4` is excluded from Gate 3.
