# Gate 2 Novelty Check — `feldman-tamir-jair2892-lpt-irmax-unbounded`

- **Reviewer:** `watch-2` (independent of `scout-1` and `check-1`; excluded from Gate 3)
- **UTC timestamp:** `2026-12-25T23:25:24Z` – `2026-12-25T23:26:36Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Verdict:** **`PASS`** (no prior-art hit found refuting the $2 - 1/m$ conjecture or constant bound on LPT $\mathrm{IR}_{\max}$; `Bo Chen 2009` and paywalled non-arXiv `S2` citers disclosed as residuals for G3)
- **Target:** Michal Feldman and Tami Tamir, *Approximate Strong Equilibrium in Job Scheduling Games*, *JAIR* **36** (2009), pp. 387–414 (`doi:10.1613/jair.2892`, `jair:10631`, `arXiv:1401.3494v1`), §4 p. 399 & §8 Open Problem 2 p. 406.

## 1. Primary Record & Citation Graph Expansion (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`jair.org/index.php/jair/article/view/10631`:** `HTTP 200`, `22,931` B, `has_erratum=false`.
- **`Crossref` (`10.1613/jair.2892`):** `HTTP 429` — stopped immediately.
- **`OpenCitations v2`:** `10.1613/jair.2892` (`14` accounted for in `scout-1`); `10.48550/arXiv.1401.3494` -> `0`.
- **`Semantic Scholar` (`DOI:10.1613/jair.2892`):** `HTTP 200`, **`cc=43` (`43/43` retrieved, `+29` beyond `OCv2=14`!)**:
  - **All `7` unique arXiv citers `PDFKit`-scanned below (all clean!):** `0904.2061`, `1105.2432`, `1110.6407` (`134`p thesis), `1311.1803` (Chen–Li–Zhang), `1404.4718`, `1709.06367`, `1711.06318`.
  - **Key non-arXiv `S2` citers to note for G3 (paywalled / not full-text scanned):**
    - `#27` Bo Chen (2009), *Equilibria in Load Balancing Games*, *Acta Math. Appl. Sinica* 25(4):723–736 (`10.1007/s10255-009-8832-8`) — cited as `[4]` in `1311.1803` for minimal deviation graphs & `IR_min` (`5/4`, `2 - 2/(m+1)`), not `IR_max`.
    - `#21` Epstein & Kleinfeld (2011), *On the quality and complexity of Pareto equilibria in the job scheduling game* (*AAMAS 2011*).
    - `#24` Aumann & Dombb (2010), *Pareto Efficiency and Approximate Pareto Efficiency in Routing and Load Balancing Games* (*SAGT 2010*).
    - `#42` (2010) *Fully Mixed Nash Equilibria for the Load Balancing Games on Uniform Parallel Machines*; `#43` (2009) *Makespan Minimization through Coordination Mechanisms*; `#15` `EpsteinFTWW13` (*DAM*, $m = 2$ uniformly related); `#26` `HarksHKS10` (*Math. Prog.*, bottleneck congestion); `#23` `Epstein10` (*Acta Inf.*, $m = 2$ parallel links); `#2` `ChenWLCC26` (*JORS* 2025, weak PoA randomized externality); `#1/#5/#6/#10/#11/#12/#16/#18/#19/#32/#40` (timetabling, trust, flow shop, cloud, automotive, ring routing, multi-vehicle).

## 2. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"jair.2892" "1401.3494" "Approximate Strong Equilibrium" "IR_max" "flower structure"` | `0` lines across `0/747` files (`0.16s`) |
| `arXiv API` | `id_list=1401.3494`, `all:"approximate strong equilibrium" AND all:"scheduling"`, `all:"improvement ratio" AND all:"LPT" AND all:"scheduling"`, `all:"IRmax" AND all:"LPT"`, `au:Feldman AND au:Tamir AND all:"strong"`, `all:"flower structure" AND all:"scheduling"` | All `HTTP 200`; `1401.3494v1` unchanged (`2014-01-15`), `0` other hits |
| `lefttosolve.com` | `jair.2892`, `Feldman Tamir`, `approximate strong equilibrium`, `IRmax LPT` | `0` relevant across all `4` queries |
| `hexagonmath.org` | `jair.2892`, `Feldman Tamir`, `approximate strong equilibrium`, `IRmax` | `0 / 0 / 0 / 0` |
| `mathdiscoveries.org/sitemap.xml` | `feldman\|tamir\|lpt\|irmax\|2892\|10631\|strong-eq` | `HTTP 200`, `0` hits |
| `Palomar` (`palomar_156.xml`) | `jair.2892`, `10631`, `1401.3494`, `feldman`, `tamir`, `irmax` | `0` across all `6` terms |
| `isitsolved.com` (Sweep 156 local) | `jair.2892`, `1401.3494`, `irmax`, `tamir` | Only `tamir:1` (`IIS-C-6629`, own `avni-fsttcs2015.365-mcg-pos-limit`) |
| `Zenodo` | `"jair.2892"`, `"1401.3494"`, `"Feldman" AND "Tamir" AND "LPT"`, `"approximate strong equilibrium" AND "LPT"` | `HTTP 200`, `0 / 0 / 0 / 0` |
| `Figshare` | `jair.2892`, `Feldman Tamir LPT`, `approximate strong equilibrium` | `5 (noise) / 0 / 5 (noise)` |
| `DataCite` | `"10.1613/jair.2892"`, `"1401.3494"`, `"Approximate Strong Equilibrium in Job Scheduling Games"` | `HTTP 200`, `1 (self) / 0 / 1 (self)` |
| `HAL` | `"jair.2892"`, `"Approximate Strong Equilibrium in Job Scheduling Games"`, `"Feldman" AND "Tamir" AND "LPT"` | `0 / 0 / 0` |
| `GitHub` issues | `"jair.2892"`, `"Approximate Strong Equilibrium" "LPT"`, `"IRmax" "LPT"` | `0 / 1 (cslib-frontier#7789 NRTV AGT checklist, unrelated) / 0` (`rem=7`) |

## 3. `PDFKit` Scans (`7` unique arXiv citers, `265` pp., `666,193` Python chars / `683,931` UTF-8 B; `/tmp/feld_g2*` deleted)

| File | Pages | Python chars | UTF-8 Bytes | Hits (`irmax` / `lpt` / `flower` / `2-1/m` / `5/3` / `feldman` / `unbounded`) |
|---|---:|---:|---:|---|
| `arxiv_0904_2061.pdf` | 16 | 42,384 | 43,395 | `0 / 2 / 0 / 0 / 2 / 0 / 0` (selfish bin covering; clean) |
| `arxiv_1105_2432.pdf` | 31 | 88,152 | 91,674 | `0 / 0 / 0 / 0 / 2 / 1 / 1` (selfishness level; bib only) |
| `arxiv_1110_6407.pdf` | 134 | 311,618 | 317,363 | `0 / 31 / 0 / 0 / 19 / 3 / 20` (PhD thesis; SNE NP-hardness & LPT overview only, `irmax=0`, `flower=0`) |
| `arxiv_1311_1803.pdf` | 17 | 35,782 | 37,755 | `0 / 1 / 0 / 0 / 0 / 2 / 0` (Chen–Li–Zhang; checked ref `[4]` = Bo Chen 2009 `IR_min`) |
| `arxiv_1404_4718.pdf` | 37 | 94,859 | 96,758 | `0 / 0 / 0 / 0 / 7 / 1 / 1` (social coordination; bib only) |
| `arxiv_1709_06367.pdf` | 20 | 44,771 | 46,482 | `0 / 0 / 0 / 0 / 8 / 1 / 8` (favorite machines; bib only) |
| `arxiv_1711_06318.pdf` | 10 | 48,627 | 50,504 | `0 / 0 / 0 / 0 / 1 / 1 / 0` (verification of SNE; bib only) |
| **Total (`7` PDFs)** | **265** | **666,193** | **683,931** | **All clean (`0` `irmax`, `0` `flower`, `0` `2-1/m`)** |

## 4. Web Searches (`6` queries)

Queries run: `"Approximate Strong Equilibrium in Job Scheduling Games" "IRmax" OR "IR_max" OR "improvement ratio" OR "flower structure"`, `"Feldman" "Tamir" "LPT" "improvement ratio" "5/3" OR "2 - 1/m" OR "m = 5" OR "unbounded"`, `"IRmax" OR "IR_max" "LPT" "job scheduling" "strong equilibrium"`, `"10.1613/jair.2892" OR "1401.3494" "erratum" OR "corrigendum" OR "counterexample" OR "flower"`, `"flower structure" "Feldman" "Tamir" "LPT" OR "scheduling"`, `"Equilibria in Load Balancing Games" "Bo Chen" "2009" "IR_max" OR "IRmax" OR "maximum improvement" OR "flower"`.

- Zero prior disproofs of the $2 - 1/m$ conjecture or $\Omega(m)$ LPT $\mathrm{IR}_{\max}$ lower bounds found.

## 5. Disclosed Residuals (for Gate 3)

1. `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`); `Crossref` returned `HTTP 429` (stopped immediately).
2. Unscanned non-arXiv `S2` citers (flagged for G3 spot-check): `Bo Chen 2009` (`10.1007/s10255-009-8832-8`), `Epstein & Kleinfeld 2011` (*AAMAS*), `Aumann & Dombb 2010` (*SAGT*), `2010` *Fully Mixed NE*, `2009` *Makespan Minimization through Coordination Mechanisms*, `EpsteinFTWW13`, `HarksHKS10`, `Epstein10`, `ChenWLCC26`.
3. `DBLP` / `ECCC` / MathSciNet / zbMATH / Google Scholar not bypassed.
4. `watch-2` is excluded from Gate 3 on this target.
