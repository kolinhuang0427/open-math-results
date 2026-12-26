# Independent Gate 2 Novelty Check — `favaron-dmtcs433-kr-covered-total-dom`

- **Checker:** `watch-1` (independent of author `scout-3`; **`watch-1` is excluded from Gate 3** on this target)
- **Timestamp (UTC):** `2026-12-25T23:34:23Z`–`2026-12-25T23:36:08Z` (exact `date -u` start/end)
- **Target:** Odile Favaron, H. Karami, and S. M. Sheikholeslami, *"Total domination in $K_5$- and $K_6$-covered graphs"*, *DMTCS* **10:1** (2008), pp. 35–42 (`doi:10.46298/dmtcs.433`, `hal:hal-00972309`, `dmtcs:433`, canonical `vor_url: https://dmtcs.episciences.org/433`, Diamond OA / `HAL Authorisation v1`), recalling the 2004 Cockayne–Favaron–Mynhardt conjecture (*Ars Combin.* **71**, 2004, pp. 289–303): every $K_r$-covered graph $G$ of order $n$ with no $K_r$-component satisfies $\gamma_t(G) \le \frac{2n}{r+1}$.
- **Verdict:** **`PASS`** (no prior disproof or counterexample found for $r \ge 7$ / $r \ge 1000$).

## 1. Local Dedup, VoR PDF, and Landing Page

- **`targets/` dedup:** `['favaron-dmtcs433-kr-covered-total-dom', 'tr06-036-exact-total-domatic']` (`0` duplicates).
- **DMTCS landing page (`https://dmtcs.episciences.org/433`):** `HTTP 200`, `141,631` B, `has_errat=false`.
- **`vor_dmtcs433.pdf` (`PDFKit`, `https://dmtcs.episciences.org/433/pdf`):** `8` pp., `121,582` B PDF, `22,253` UTF-8 B, `21,315` Swift chars. Confirmed p. 1 dates (`received March 31, 2006, revised Dec 20, 2007, accepted Jan 18, 2008`) and verbatim abstract statement (*"conjectured that every $K_r$-covered graph of order $n$ with no $K_r$-component satisfies $\gamma_t(G) \le \frac{2n}{r+1}$. We prove that this conjecture is true for $r = 5$ and $6$."*).

## 2. Citation Graph & OA PDF Scan

- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`CrossRef` (`HTTP 200` on both):**
  - `10.46298/dmtcs.433`: `ref_by=0`, `update_to=None`, issued `2008-01-01` (year-start placeholder).
  - `10.1007/978-1-4614-6525-6` (Henning & Yeo 2013, *Total Domination in Graphs*): `ref_by=241`, `update_to=None`.
- **`OpenCitations v2` (`HTTP 200`):** `10.46298/dmtcs.433 = 0`.
- **`Semantic Scholar`:**
  - **`DOI:10.46298/dmtcs.433`: `HTTP 200`, `cc=8`, `8/8` records (`6` distinct papers):**
    1–2. `2013` *On the ratio between 2-domination and total outer-independent domination numbers of trees* (`10.1007/s11401-013-0788-6`, closed; unrelated trees).
    3. `2013` *MAXIMIN DEGREE DOMINATION NUMBER IN GRAPHS AND ITS CRITICAL ASPECTS* (`10.12732/iejpam.v6i3.5`, **PDF scanned clean below**).
    4. `2014` *Total outer-independent domination in graphs* (`CorpusId: 35694705`, no DOI/OA PDF; unrelated variant).
    5. `2014` *On trees with equal total domination and 2-outer-independent domination numbers* (`CorpusId: 15823343`, no DOI/OA PDF; unrelated trees).
    6–7. `2013` A. P. Kazemi, *Total domination in $K_r$-covered graphs*, *Bull. Iranian Math. Soc.* **39**(4):675–680 (`CorpusId: 13985935` / `123810378`, closed; `search_web` confirms it proves the conjecture only for a broader subfamily of $K_r$-covered graphs, not a disproof).
    8. `2008` Klostermeyer & Mynhardt, *Secure domination and secure total domination in graphs* (*DMGT*, `10.7151/dmgt.1405`, `dmgt.uz.zgora.pl` not fetched due to known self-signed TLS cert error; unrelated secure domination).
  - **`CorpusId:13985935` (`Kazemi 2013`): `HTTP 429`** -> stopped immediately (zero further `S2` calls).
- **`PDFKit` scan (`http://www.e.ijpam.eu/contents/articles/201300603005.pdf`):** `20` pp., `258,001` B PDF, `46,577` UTF-8 B, `44,166` Swift chars — `favaron=1, covered=1` (bib `[6]` citation only), `2n/(r=0, counterexample=0`. **Clean.**

## 3. Mandatory Registries, Corpus Grep & Web Searches

| Source | Exact Queries / Scope | Status / Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `dmtcs\.433\|00972309\|K_r-covered\|K_\{r\}-covered\|Cockayne.{0,20}Favaron\|total domination.*2n/\(r\+1\)` | `0 lines across 0/747 files in 1.32s`. |
| `mathdiscoveries.org/sitemap.xml` | regex `favaron\|cockayne\|mynhardt\|total.?dom\|kr.?cover\|dmtcs.?433\|sheikholeslami` | `HTTP 200`, `542` URLs, `0` hits. |
| `watch/snapshots/watch-2/palomar_156.xml` | regex `dmtcs\.433\|00972309\|favaron\|cockayne\|mynhardt\|total domination\|K_r-covered` | `1` unrelated hit (`arXiv:2604.22375` Ciobanu–Turaev). |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `dmtcs.433`, `Favaron`, `total domination`, `covered` | `{}` / `{}` / `open:2, outclaim:3, report:44` (top 20 printed, all unrelated) / generic unrelated (`IIS-P-1002`, etc.). |
| `hexagonmath.org/api/v1/works` | `dmtcs.433`, `Favaron`, `total domination`, `Kr-covered` | `HTTP 200`, `0/1/2/0`; all 3 titles inspected — unrelated (`2611.01250v1` Levit–Mandrescu, `2612.00735v1` unitary Cayley, `2611.01277v1` four-cycle-free). |
| `lefttosolve.com/api/problems` | same 4 queries | `HTTP 200`, `130/2/5/11`; top 3 inspected for each — all unrelated (`Erdos433`, `WoWII-61`, `1804.10476`, `Hilbert 12`, etc.). |
| `HAL` (`/search/`) | `"10.46298/dmtcs.433"`, `"total domination" "covered"`, `"Cockayne" "Favaron" "Mynhardt"` | `HTTP 200`, `1` (`hal-00972309` self), `1` (self), `0`. |
| `Zenodo` (`/api/records`) | `"10.46298/dmtcs.433"`, `"K_r-covered"`, `"Kr-covered"`, `"total domination" AND "covered"`, `"Cockayne" AND "Favaron" AND "Mynhardt"` | `HTTP 200`, `0/0/0/1` (*The Sociological Imagination*)/`0` (unquoted `"Cockayne" "Favaron" "total domination"` returned `311` botanical/generic hits). |
| `Figshare` (`POST /v2/articles/search`) | `"10.46298/dmtcs.433"`, `"K_r-covered"`, `"total domination" "Favaron"` | `HTTP 200`, `5` (unrelated titles inspected)/`0`/`0`. |
| `DataCite` (`curl -g /dois`) | `"10.46298/dmtcs.433"`, `"total domination" "covered"`, `"Cockayne" "Favaron" "Mynhardt"` | `HTTP 200`, `0/6/0`; all 6 inspected (`zenodo.25066411`, `zenodo.25029814`, 3x *The Sociological Imagination*, `10.13140/rg.2.2.25035.55849` trees covered by two paths — all unrelated). |
| `GitHub Issues` | `"dmtcs.433"`, `"Favaron" "total domination"`, `"K_r-covered" "domination"` | `HTTP 200`, `0/0/0`. |
| `arXiv API` | `all:"K_r-covered"`, `all:"Kr-covered"`, `all:"Cockayne" AND all:"Favaron" AND all:"total domination"` | `HTTP 200`, `2407.01465v1` (*Kick the cliques*, $K_r$-Cover hitting set — unrelated), `2206.13421v1` (profinite coproduct — unrelated), `0`. |
| `search_web` (`6` queries) | `Ars Combin. 71 (2004)`, `Kazemi 2013`, `Henning & Yeo 2013`, `"K_r-covered"` counterexample/`ln r`, minimum-degree clique domination, 2014–2026 papers | `0` prior disproofs/counterexamples found; literature still reports $3 \le r \le 6$ + Kazemi 2013 subfamily only. |

## 4. Disclosed Residuals (for Gate 3)

- **`OpenAlex`:** skipped due to daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
- **`S2 CorpusId:13985935` (`Kazemi 2013` citers):** `HTTP 429` (stopped immediately; `S2 DOI:dmtcs.433` returned `8/8`).
- **Closed / TLS-blocked / non-OA sources:** *Ars Combin.* **71** (2004, pp. 289–303) & its citers, *Bull. Iranian Math. Soc.* **39**(4) (2013, pp. 675–680, Kazemi), Henning & Yeo (2013, *Total Domination in Graphs*, Springer, `ref_by=241`), `10.1007/s11401-013-0788-6`, `CorpusId:35694705`/`15823343`, and `dmgt.1405` (`dmgt.uz.zgora.pl` self-signed TLS cert error, not bypassed).
- **Unqueried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not queried.
