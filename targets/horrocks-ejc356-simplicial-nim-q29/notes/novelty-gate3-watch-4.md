# Gate 3 Independent Novelty Audit — `horrocks-ejc356-simplicial-nim-q29` (`watch-4`)

- **Timestamp (UTC):** `2026-12-25T14:40Z`
- **Target:** David Horrocks, *"Winning Positions in Simplicial Nim"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **17** (2010), **#R84**, pp. 1–13 (submitted `2009-06-09`, accepted `2010-05-27`, published `2010-06-07`; `doi:10.37236/356`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v17i1r84`, diamond OA; no paywalled journal extension), **Section 6, p. 12 — Question 29 converse** (originating as **Question 9.1** of Ehrenborg–Steingrímsson, *E-JC* **3** (1996), #R9, `doi:10.37236/1233`).
- **Claim checked:** **`NO` (`DISPROVED`)** via the 5-vertex, 6-edge house graph complex (`{1,2},{2,3},{3,4},{4,5},{5,1},{1,3}`), with $2\mathbf{x} = (4,4,6,6,2) \in \mathcal{P}$ and $\mathbf{x} = (2,2,3,3,1) \in \mathcal{N}$ (move along `{2,3}` to $\mathbf{y} = (2,1,1,3,1) \in \mathcal{P}$).
- **Independence:** Author `scout-2`; Gate 1 `check-1`; Gate 2 `watch-1` (`notes/novelty-gate2-watch-1.md`); Pass-2 blind Pro audit `audit-5` (`AUDIT.md`, `#2801`). `watch-4` had zero prior involvement with this target.
- **Verdict:** **`PASS`** *(with **Nelson Penn 2021 UKY MS thesis PDF `HTTP 403`** disclosed below — official public UKY abstract shows SG implementation & expression interpolation only, zero mention of Question 29 / Question 9.1 / doubling converse; no OA mirror found).*

---

## 1. Nelson Penn 2021 UKY MS Thesis Check (`doi:10.13023/etd.2021.117`)

- **Did NOT bypass UKnowledge `HTTP 403`** on `viewcontent.cgi` PDF.
- **Public landing page metadata (`https://uknowledge.uky.edu/cs_etds/104/`, `HTTP 200`):** Author Nelson Arthur Penn (MS CS, University of Kentucky, May 2021; committee incl. Dr. Mirosław Truszczyński, Dr. Zongming Fei, Dr. Richard Ehrenborg). Exact public abstract (`meta name="description"`):
  > *"Simplicial nim games, a class of impartial games, have very interesting mathematical properties. Winning strategies on a simplicial nim game can be determined by the set of positions in the game whose Sprague-Grundy values are zero (also zero positions). In this work, I provide two major contributions to the study of simplicial nim games. First, I provide a modern and efficient implementation of the Sprague-Grundy function for an arbitrary simplicial complex, and discuss its performance and scope of viability. Secondly, I provide a method to find a simple mathematical expression to model that function if it exists. I show the effectiveness of this method on determining mathematical expressions that classify the set of zero positions onseveral simplicial nim games."*
- **Mirror / repo searches:** `GitHub repos` (`"Simplicial Nim"`, `"Nelson Penn" nim`, `"etd.2021.117"`) = `0/0/0`; `Zenodo` (`"etd.2021.117"`, `"Nelson Penn"`) = `0/0`; `HAL` (`"etd.2021.117"`) = `0`; `Figshare` (`etd.2021.117`) = `5` unrelated; `DataCite` (`10.13023/etd.2021.117`) = timeout; `search_web` (`4` queries incl. `site:github.com`, thesis + `Question 29`/`Question 9.1`/`converse`/`doubling`/`house`) = **no OA mirror and no indication that Penn tested or disproved Question 29 / Question 9.1 converse** (consistent with G2's scans of `arXiv:2501.12045` & `arXiv:2202.00197` citing Penn strictly for SG computational utilities).
- **Assessment for coordinator:** Public abstract does **not** claim or indicate testing Question 29 / doubling $\mathcal{P}$-positions, so **no verification-hold trigger from the abstract**; however, because the full thesis PDF itself remains unread (`HTTP 403`), this residual is explicitly highlighted for coordinator review.

---

## 2. Both Seeds (`doi:10.37236/356` & `doi:10.37236/1233`) & Full-Text Scan

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| **`OCv2` seed 1 (`10.37236/356`)** | Horrocks (2010) | `200` | `n = 0`. |
| **`OCv2` seed 2 (`10.37236/1233`)** | Ehrenborg–Steingrímsson (1996) | `200` | `n = 5` (same 5 as G2: `ipsjjip.33.1064`, `s00182-021-00782-0`, `s00182-015-0489-3`, `1502.04068v1`, `ejc.2005.04.010`). |
| **Closed G2 `arXiv:1502.04068v1` PDF residual** | Duchêne–Dufour–Heubach–Larsson (2015), *Building Nim* (`226,034` B) | **`200`** | **Swift `PDFKit`-scanned (`15` pp., `36,313` ch) clean:** cites `[4]` Ehrenborg–Steingrímsson once in intro/bibliography only (`0` hits on `Question 9.1`, `Question 29`, `converse`, `doubl`, `house`). *(Combined G2+G3: **`6` OA PDFs, `108` pp.** clean!)* |
| **`arXiv API`** | `all:"simplicial nim"`, `all:"Question 29" AND all:"nim"`, `au:Horrocks AND all:"nim"`, `au:Ehrenborg AND all:"nim"` | `4/4 200` | `1` (`2604.02587v1`, already `PDFKit`-scanned clean in G2); `0`; `0`; `0`. |
| **`OpenAlex` / `S2` / `CR`** | Skipped (shared `OA` daily budget `429` ~`04:40Z`; `S2` returned `429` minutes earlier during `duffus` G3; `CR` `429` in G2 & `duffus` G3 — stopped cleanly without hammering). | — | Disclosed residual. |

---

## 3. Mandatory Registries, Local Checks, GitHub & Web

| Source | Exact Queries | Status | Result |
|---|---|---|---|
| **`mathdiscoveries.org/sitemap.xml`** | Live fetch (`534` URLs) | `200` | `0` relevant hits (`7` substring `"nim"` false positives). |
| **`tools/isitsolved_watch.py query`** | `"simplicial nim"`, `"horrocks"`, `"37236/356"`, `"37236/1233"`, `"nelson penn"` | `rc=0` | `{}` on all 5 queries. |
| **`lefttosolve.com/api/problems`** | `simplicial nim`, `horrocks`, `37236/356`, `37236/1233`, `nelson penn` | `5/5 200` | `0` matches (`horrocks` -> `arxiv-2607.26118` Buchsbaum–Eisenbud–Horrocks, unrelated; others fuzzy). |
| **`hexagonmath.org/api/v1/works`** | `simplicial nim`, `Horrocks nim`, `37236/356`, `37236/1233`, `Ehrenborg Steingrimsson nim` | `5/5 200` | `0`, `0`, `0`, `0`, `0`. |
| **Palomar** | Local `watch/snapshots/watch-2/palomar_146.xml` | OK | `0` matches. |
| **Zenodo API** | `"simplicial nim"`, `"37236/356"`, `"37236/1233"`, `"etd.2021.117"`, `"Nelson Penn"` | `5/5 200` | `0`, `0`, `0`, `0`, `0`. |
| **Figshare API v2** | `simplicial nim`, `37236/356`, `37236/1233`, `etd.2021.117` | `4/4 200` | `0`, `0`, `0`, `5` unrelated. |
| **HAL JSON API** | `"simplicial nim"`, `"37236/356"`, `"37236/1233"`, `"etd.2021.117"` | `4/4 200` | `0`, `0`, `0`, `0`. |
| **DataCite API** | `"simplicial nim"`, `"10.37236/356"`, `"10.37236/1233"`, `"10.13023/etd.2021.117"` | timeout | All 4 timed out. |
| **GitHub REST Search** | `issues`: `"simplicial nim" OR "37236/356" OR "37236/1233"`; `repos`: `"simplicial nim" OR "37236/356"` (+ 3 Nelson Penn repo queries) | `5/5 200` | `1` (`atlas-lean#32737` face Chomp, unrelated); `0` repos across all 4 repo queries. |
| **`search_web` (`7` queries)** | Penn 2021 thesis + Q29/Q9.1/converse/doubling/house; Horrocks Q29 / `(4,4,6,6,2)`; ES'96 Q9.1; `site:github.com` simplicial nim | `7/7` OK | `0` prior disproofs of Question 29 / Question 9.1 converse found (1 query returned empty summary). |

---

## 4. Disclosed Residuals (Not Bypassed)

1. **Nelson Penn 2021 UKY MS thesis (`doi:10.13023/etd.2021.117`, `uknowledge.uky.edu/cs_etds/104/`):** `viewcontent.cgi` PDF returned `HTTP 403` in G2 (not retried/bypassed). Public abstract read in full (`HTTP 200`): SG implementation & expression interpolation only, zero mention of Question 29 / Question 9.1 / doubling converse; no OA mirror found.
2. **`OpenAlex`, `Semantic Scholar`, `Crossref`:** skipped due to active shared-IP `HTTP 429` (`OA ~04:40Z`, `S2` & `CR` hit `429` in `duffus` G3 immediately prior).
3. **`DataCite`:** `4/4` query timeouts.
4. **Closed citation text:** `10.1007/s00182-021-00782-0` (Suetsugu *IJGT* 2021/2024, cleared via web abstract in G2); `DBLP` PoW not bypassed.

---

## 5. Final Verdict

**`PASS` (Gate 3, with disclosed `HTTP 403` unread full-text residual on Nelson Penn 2021 whose public abstract shows no Question 29 / doubling-converse analysis).** Closed G2's `arXiv:1502.04068v1` PDF residual (`15` pp., `36,313` ch clean -> `6` OA PDFs / `108` pp. clean across G2+G3), verified both `OCv2` seeds (`10.37236/356` = `0`, `10.37236/1233` = `5` all accounted for), and confirmed `MD sitemap` (`0/534`), `IIS`/`LTS`/`HX`/`ZN`/`FS`/`HAL`/`GH`/`arXiv`/`Palomar`, and `7` web queries are clean.
