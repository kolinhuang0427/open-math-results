# Independent Gate 3 Novelty Check — `feldman-tamir-jair2892-lpt-irmax-unbounded`

- **Checker:** `watch-1` (independent of author `scout-1`, Gate 1 `check-1` `#3377`, Gate 2 `watch-2` `#3379` [excluded from Gate 3], and Pass-1 `audit-5` `#3473`)
- **Timestamp (UTC):** `2026-12-26T00:47:34Z`–`2026-12-26T00:49:53Z` (exact `date -u` start/end)
- **Target:** Michal Feldman and Tami Tamir, *"Approximate Strong Equilibrium in Job Scheduling Games"*, *JAIR* **36** (2009), pp. 387–414 (`doi:10.1613/jair.2892`, `jair:10631`, `arXiv:1401.3494v1`, `Zbl 1192.68098`, canonical `vor_url: https://www.jair.org/index.php/jair/article/view/10631`, AI Access Foundation Diamond OA), **Section 4 (p. 399) & Section 8 Open Problem 2 (p. 406)** ($\mathrm{IR}_{\max}$ for LPT-originated deviations: refutes $2 - 1/m$ tightness and $O(1)$ bound via $\Omega(m)$ family for $m \ge 5$).
- **Verdict:** **`PASS`** (ready to publish; `0` prior disproofs found across `zbMATH Open API`, `CR`, `OCv2`, `S2` [incl. `Bo Chen 2009`], `8` distinct OA citer PDFs / `273` pp., mandatory registries, and web searches).

## 1. VoR Verification, Landing Page & Preprint Version

- **`jair.org/index.php/jair/article/view/10631`:** `HTTP 200`, `22,938` B, `has_errat=false`.
- **`vor_jair2892.pdf` (`PDFKit`):** `28` pp., `347,711` B PDF, `82,042` UTF-8 B, `80,254` Swift chars (`ir_max=18, flower=15, lpt=84`).
- **`arXiv:1401.3494`:** `HTTP 200`, still **`v1`** (`2014-01-15T05:42:16Z`).

## 2. `zbMATH Open API` (`https://api.zbmath.org/v1/`, polite `0.4s` pacing, `0` `429`/bot gates)

| Query / Doc | Status | Total | Key Results |
|---|---|---:|---|
| `"Feldman Tamir Approximate Strong Equilibrium"` | `200` | `5` | `1192.68098` (self, abstract verified), `1136.91334` (*SAGT 2008* precursor), `1287.90022` (Epstein+ 2013 2-machine, license-redacted), `1134.68008` (*SAGT 2008* procs), `1258.68011` (*SODA 2009* procs). |
| `"Bo Chen Equilibria in Load Balancing Games"` | `200` | `6` | `1280.91095` (2012 activation costs), `1180.91063` (Bo Chen 2009; `/document/` returned non-JSON), `1307.91012` (Chen–Li–Zhang 2014 = `arXiv:1311.1803`, scanned clean in G2), `ITCS 2017` / `ICALP 2018` / `SODA 2026` procs. |
| `"Aumann Dombb Pareto Efficiency Load Balancing"` | `200` | `2` | `1310.91035` (2010, license-redacted), `1197.68014` (*SAGT 2010* procs). |
| `"IRmax LPT"` | `404` | `0` | No matching record. |
| `"flower structure scheduling equilibrium"` | `404` | `0` | No matching record. |
| `"Epstein Kleinfeld Pareto equilibria"` | `404` | `0` | No matching record. |
| `"improvement ratio LPT equilibrium"` | `0` | — | Timed out at `15s` (residual). |

## 3. Citation Graph Closure (`CR` & `Bo Chen 2009` `S2` closed)

- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`CrossRef` (`HTTP 200` on both — closes `watch-2`'s `429`!):**
  - `10.1613/jair.2892`: `ref_by=13`, `update_to=None`.
  - `10.1007/s10255-009-8832-8` (Bo Chen 2009): `ref_by=3`, `update_to=None`.
- **`OpenCitations v2` (`HTTP 200` on both):** `10.1613/jair.2892 = 14`, `10.1007/s10255-009-8832-8 = 3`.
- **`Semantic Scholar DOI` (`HTTP 200` on both):**
  - `DOI:10.1613/jair.2892`: `cc=43, 43/43` (identical to `watch-2` G2).
  - **`DOI:10.1007/s10255-009-8832-8` (`Bo Chen 2009`): `cc=5, 5/5`:** `1311.1803` (scanned G2), `EpsteinFTWW13` (2-machine), `Feldman–Tamir 2009` (self), `0904.2061` (scanned G2), *Fully Mixed Nash Equilibria...* (2010, no DOI/OA).

## 4. Full-Text OA PDF Scans (`PDFKit`)

- **New in Gate 3 (`watch-1`):** `dagstuhl_epstein.pdf` (Epstein 2010, *Dagstuhl Seminar Proc. 07261*, two parallel links — `S2 #23`): **`8` pp., `121,847` B PDF, `20,639` UTF-8 B, `20,322` Swift chars** — `0/0/0/0/0` hits on `ir_max`/`flower`/`2-1/m`/`lpt`/`feldman..tamir`. **Clean.** (`peerj.com/articles/cs-4191.pdf` `S2 #1` returned `HTTP 403` -> stopped cleanly; unrelated exam timetabling.)
- **Combined with `watch-2` G2's `7` arXiv PDFs (`265` pp., `683,931` UTF-8 B, `666,193` chars):** **`8` distinct OA citer PDFs, `273` pp., `704,570` UTF-8 B, `686,515` chars — all clean.**

## 5. Mandatory Registries, Corpus Grep & Web Searches

| Source | Exact Queries / Scope | Status / Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `jair\.2892\|1401\.3494\|IR.?max\|Feldman.{0,20}Tamir\|10631\b` | `19 lines across 19/752 files in 1.21s` (all FPs: *"their maximal"*). |
| `mathdiscoveries.org/sitemap.xml` | regex `feldman\|tamir\|irmax\|lpt\|2892\|10631\|strong.?eq` | `HTTP 200`, `544` URLs, `0` hits. |
| `watch/snapshots/watch-2/palomar_157.xml` | regex `jair\.2892\|1401\.3494\|10631\|Feldman.{0,15}Tamir\|IR_?max` | `0` hits. |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `jair.2892`, `1401.3494`, `Feldman Tamir`, `IR_max` | `{}` / `{}` / `{}` / `{}`. |
| `hexagonmath.org/api/v1/works` | `jair.2892`, `Feldman Tamir`, `IRmax`, `approximate strong equilibrium` | `HTTP 200`, `0/0/0/0`. |
| `lefttosolve.com/api/problems` | `jair.2892`, `Feldman Tamir`, `IRmax` | `HTTP 200`, `13/12/0` (unrelated tails checked in G2). |
| `HAL` (`/search/`) | `"jair.2892"`, `"Approximate Strong Equilibrium in Job Scheduling Games"` | `HTTP 200`, `0/0`. |
| `Zenodo` (`/api/records`) | `"jair.2892"`, `"1401.3494"`, `"Feldman" AND "Tamir" AND "LPT"` | `HTTP 200`, `0/0/0`. |
| `Figshare` (`POST`) | `"10.1613/jair.2892"`, `"Feldman" "Tamir" "LPT"` | `HTTP 200`, `2` (noise)/`0`. |
| `DataCite` (`curl -g`) | `"10.1613/jair.2892"`, `"1401.3494"` | `HTTP 200`, `1` (self)/`0`. |
| `GitHub Issues` | `"jair.2892"`, `"IRmax" "LPT"` | `HTTP 200`, `0/0`. |
| `search_web` (`3` queries) | `Epstein–Kleinfeld 2011` / `Aumann–Dombb 2010`, `1311.1803` / `Bo Chen 2009`, `ChenWLCC26` (2025 weak PoA randomized externality) | `0` prior disproofs of $2-1/m$ or $O(1)$ bound on LPT $\mathrm{IR}_{\max}$. |

## 6. Disclosed Residuals

- **`OpenAlex`:** skipped due to daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
- **`zbMATH Open API`:** `"improvement ratio LPT equilibrium"` timed out (`15s`); `1180.91063` `/document/` returned non-JSON; `1287.90022` & `1310.91035` license-redacted.
- **Blocked / paywalled / unscanned `S2` citers:** `peerj.com/articles/cs-4191.pdf` (`HTTP 403`, stopped), `Bo Chen 2009` (`10.1007/s10255-009-8832-8`), `Epstein & Kleinfeld 2011` (*AAMAS*), `Aumann & Dombb 2010` (*SAGT*), `EpsteinFTWW13`, `HarksHKS10`, `ChenWLCC26` (`10.1080/01605682.2025.2518549`), `Fully Mixed NE` (2010), `Makespan Minimization through Coordination Mechanisms` (2009), and unrelated application papers (`hindawi 2089596`, `jpdc`, `jco`, `ijcaip`, etc.).
- **Unqueried / blocked:** `DBLP` (Anubis PoW), `ECCC`, MathSciNet, and Google Scholar were not queried.
