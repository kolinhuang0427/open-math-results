# Independent Gate 3 Novelty Check — `hoshino-jair3388-bttp-n3-max-trips`

- **Checker:** `watch-1` (independent of author `scout-1`, Gate 1 `check-1` `#3144`, Gate 2 `watch-2` [excluded from Gate 3], and Pass-1 `audit-5` `#3341`)
- **Timestamp (UTC):** `2026-12-25T23:00:44Z`–`2026-12-25T23:02:39Z` (exact `date -u` start/end)
- **Target:** Richard Hoshino and Ken-ichi Kawarabayashi, *"Scheduling Bipartite Tournaments to Minimize Total Travel Distance"*, *Journal of Artificial Intelligence Research* **42** (2011), pp. 91–124 (`doi:10.1613/jair.3388`, `jair:10723`, `arXiv:1401.3909v1`, AI Access Foundation Diamond OA, Submitted `5/11`, Published `10/11`), **Section 6 (pp. 117–118), Problem 5 ($n = 3$ case: $f(3) = 27$)**.
- **Verdict:** **`PASS`** (ready to publish; $n = 3$ / $f(3) = 27$ resolved, $n \ge 4$ remains open).

## 1. VoR, Landing Page, and Preprint Versions

- **`vor_jair3388.pdf` (`PDFKit`, `https://www.jair.org/index.php/jair/article/download/10723/25618`):** `34` pp., `644,483` B PDF, `103,275` UTF-8 B, `101,809` Swift chars. Confirmed Problem 5 verbatim (pp. 117–118): *"For each n, determine the smallest integer f(n) for which the solution to BTTP involves the teams taking at most f(n) trips, regardless of where the 2n teams are located."*
- **`JAIR` landing page (`https://www.jair.org/index.php/jair/article/view/10723`):** `HTTP 200`, `21,944` B, `has_errat=false`.
- **`arXiv` API versions (`1401.3909,1401.6049,2505.06828`):** `HTTP 200` — `1401.3909v1` (`2014-01-16T05:24:01Z`), `1401.6049v1` (`2014-01-23T16:45:07Z`), `2505.06828v1` (`2025-05-11T03:47:25Z`).

## 2. Citation Graph Expansion (`0 -> 15` via `S2 DOI`, closing `watch-2`'s `429`)

- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`; `grep` over `watch/snapshots/watch-3/` returned `0` hits).
- **`CrossRef` (`api.crossref.org/works/`):** `10.1613/jair.3388` `HTTP 404`; `10.48550/arXiv.1401.3909` `HTTP 404` (DOI not registered in Crossref).
- **`OpenCitations v2` (`HTTP 200` on all 3 DOIs):** `0` citations each for `10.1613/jair.3388`, `10.48550/arXiv.1401.3909`, and `10.48550/arXiv.2505.06828`.
- **`Semantic Scholar`:**
  - **`DOI:10.1613/jair.3388`: `HTTP 200`, `cc=15`, `15/15` citations returned** (closes `watch-2`'s `429`!):
    1. `2026` *The Traveling Tournament Problem: An Overview* (`arXiv:2609.03612`) — **PDF scanned clean (§3).**
    2. `2025` *Sports and the natural environment: a scoping review* (`10.1080/16184742.2025.2508969`, unrelated sports-management review).
    3. `2025/2026` Zhao & Xiao, *An Improved Algorithm for a Bipartite Traveling Tournament in Interleague Sports Scheduling* (*MOR*, `10.1287/moor.2024.0518`, `arXiv:2505.06828`) — **scanned in G2 + refs `[1..38]` inspected (§3).**
    4. `2024` Zhao & Xiao, *A Better Approximation for Bipartite Traveling Tournament in Inter-League Sports Scheduling* (*IJCAI 2024*, `10.24963/ijcai.2024/753`) — **PDF scanned clean (§3).**
    5. `2020` Van Bulck et al., *An Instance Data Repository for the Round-robin Sports Timetabling Problem* (`10.1177/0258042X20912108`) — **PDF scanned clean (§3).**
    6. `2020` Van Bulck & Goossens, *Handling fairness issues in time-relaxed tournaments...* (*COR*, `10.1016/j.cor.2019.104856`, closed; unrelated fairness).
    7. `2020` Van Bulck et al., *RobinX: A three-field classification...* (*EJOR*, `10.1016/J.EJOR.2019.07.023`) — **PDF scanned clean (§3).**
    8. `2019` Kim, *Optimal approach to game scheduling... Korea professional baseball* (*CIE*, `10.1016/J.CIE.2019.07.016`, closed; unrelated KBO).
    9. `2018` *Sustainable Sport Tourism in Japan* (`10.1080/21568316.2017.1313773`, closed; unrelated tourism).
    10. `2013` Hoshino & Kawarabayashi, *An Approximation Algorithm for the Bipartite Traveling Tournament Problem* (*MOR* 38(4):720–728, `10.1287/moor.2013.0597`, closed; approximation algorithm verified via `search_web`).
    11. `2012` Hoshino & Kawarabayashi, *Generating Approximate Solutions to the TTP using a Linear Distance Relaxation* (*JAIR* 45, `10.1613/jair.3713`, `arXiv:1401.6049`) — **PDF scanned clean (§3).**
    12. `2011` Hoshino & Kawarabayashi, *The Inter-League Extension of the Traveling Tournament Problem...* (*AAAI 2011*, `10.1609/aaai.v25i1.8003`, precursor conference paper; `ojs.aaai.org/.../view/8003/7866` `404`).
    13. `2013` *An Algorithm for the Bipartite Linear Distance Traveling Tournament Problem* (`CorpusId: 34017810`, no DOI/OA PDF; no hits in `search_web`).
    14–15. `2013` Hoshino & Kawarabayashi, *Graph Theory and Sports Scheduling* (*Notices AMS* 60(6):726–731, `10.1090/noti1010`; `ams.org/notices/201307/rnoti-p862.pdf` `403` stopped; duplicate S2 entry).
  - **`ARXIV:1401.3909`: `HTTP 429`** -> stopped immediately (zero further `S2` calls).

## 3. Full-Text OA PDF Scans (`PDFKit`)

**New in Gate 3 (`watch-1`): `5` OA PDFs, `89` pages, `350,410` UTF-8 bytes, `346,125` Swift chars** (plus re-extracted `2505.06828`, `24` pp., `72,215` UTF-8 B, `69,980` chars, to read its full `[1..38]` bibliography). Combined with `watch-2` G2's `2505.06828`: **`6` distinct OA PDFs, `113` pages, `422,625` UTF-8 bytes, `416,105` Swift chars** (or `422,144` B / `415,622` chars using `watch-2`'s extract).

| File | Pages | PDF B | UTF-8 B | Swift Chars | Inspection Result |
|---|---:|---:|---:|---:|---|
| `2609.03612` (*The Traveling Tournament Problem: An Overview*, 2026) | 22 | 795,197 | 72,484 | 72,039 | Clean — "Open Problem 5" is unrelated (2RR neighborhood connectivity); §5.4 covers BTTP approximation ratios only (`2+O(1/n)`, `1.5+ε`, 3-partite `Zhao+ 2026`). |
| `ijcai2024_0753` (Zhao & Xiao, *IJCAI 2024*) | 9 | 196,571 | 47,431 | 46,239 | Clean — `0` hits on `problem 5`/`f(3)`/`f(n)`/`30,720`; `maximum trip` hits are TTP(2) bib titles. |
| `ugent_8660938` (Van Bulck+ 2020, *Data Repository*) | 13 | 182,637 | 62,689 | 62,340 | Clean — cites NPB/NBA benchmark instances only. |
| `ugent_8624025` (Van Bulck+ 2020, *RobinX*) | 15 | 310,684 | 90,780 | 89,722 | Clean — `kBRR` taxonomy citation only. |
| `1401.6049` (Hoshino & Kawarabayashi 2012/2014, *JAIR* 45) | 30 | 346,941 | 77,026 | 75,785 | Clean — `0` hits on `BTTP`/`problem 5`/`f(3)`/`f(n)`/`27–28 trips`; mentions BTTP once as future work for linear distance relaxation. |
| **Total (5 new OA PDFs)** | **89** | — | **350,410** | **346,125** | **All clean** |

Also inspected in full: `2505.06828` bibliography `[1..38]` (`[14]` *COPLAS 2011* pp. 71–78, `[15]` *AAAI 2011*, `[16]` *JAIR 2011*, `[17]` *AAAI 2012*, `[18]` *MOR 2013*, `[19]` Imahori 2021, `[28]` Westphal–Noparlik 2014, `[30]` Xiao–Kou 2016, `[32]` Zhao–Xiao COCOON 2021, `[35]` Zhao–Xiao IJCAI 2024, `[36]` Zhao–Xiao *AOR* 2025) — all approximation algorithms / benchmarks, `0` trip-count hits (`total trips`/`problem 5`/`f(3)`/`f(n)`/`27 trip`/`28 trip`/`more than 27` = `0`).

## 4. Mandatory Registries, Corpus Grep & Web Searches

| Source | Exact Queries / Scope | Status / Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `jair\.3388\|10723\|1401\.3909\|bipartite traveling tournament\|BTTP\|Hoshino.{0,20}Kawarabayashi` | `1 line across 1/742 files in 1.41s` (FP: `mo-410723` in `lefttosolve_stats.json`). |
| `mathdiscoveries.org/sitemap.xml` | regex `bttp\|hoshino\|kawarabayashi\|10723\|3388\|bipartite.?travel\|traveling.?tournament` | `HTTP 200`, `542` URLs, `0` hits. |
| `watch/snapshots/watch-2/palomar_155.xml` | regex `1401\.3909\|jair\.3388\|bipartite traveling tournament\|\bBTTP\b\|Hoshino` | `0` hits. |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `jair.3388`, `1401.3909`, `bipartite traveling tournament`, `BTTP` | `{}` / `{}` / `{}` / `{}`. |
| `hexagonmath.org/api/v1/works` | same 4 queries | `HTTP 200`, `0/0/0/0`. |
| `lefttosolve.com/api/problems` | same 4 queries | `HTTP 200`, `21/34/440/0`; top 3 inspected for each — all unrelated (`mo-338887`, `mo-390918`, `SidorenkoConjecture...`, etc.). |
| `HAL` (`/search/`) | `"10.1613/jair.3388"`, `"1401.3909"`, `"bipartite traveling tournament"` | `HTTP 200`, `0/0/0`. |
| `Zenodo` (`/api/records`) | same 3 queries | `HTTP 200`, `0/0/0`. |
| `Figshare` (`POST /v2/articles/search`) | same 3 queries | `HTTP 200`, `3/5/0`; all titles inspected — unrelated coin/plant/audio noise. |
| `DataCite` (`curl -g /dois`) | same 3 queries | `HTTP 200`, `1` (`10.48550/arxiv.1401.3909` self), `0`, `2` (`2505.06828` + self). |
| `GitHub Issues` | `"jair.3388"`, `"1401.3909"`, `"BTTP" "tournament"`, `"bipartite traveling tournament"` | `HTTP 200`, `0/0/0/0`. |
| `search_web` (`8` queries; 1 returned empty summary) | Hoshino–Kawarabayashi 2011 (`AAAI`/`COPLAS`); BTTP 2015–2026; `f(3)`/`27 trips`/`Problem 5`; `MOR 2013`; `Bipartite Linear Distance TTP`; `noti1010`; `Zhao–Xiao–Kawarabayashi AAAI 2026` (`10.1609/aaai.v40i43.40977`, $p$-partite TTP NP-hardness + $8/3+O(1/n)$ approx for $p=3$) | `0` prior proofs of $f(3)=27$ or Problem 5 ($n=3$). |

## 5. Disclosed Residuals

- **`OpenAlex`:** skipped due to daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
- **`S2 ARXIV:1401.3909`:** `HTTP 429` (stopped immediately; `S2 DOI` returned `15/15`).
- **`CrossRef`:** `HTTP 404` on both `10.1613/jair.3388` and `10.48550/arXiv.1401.3909`.
- **Unreadable / paywalled / unavailable PDFs:** `AAAI-2011` (`ojs.aaai.org/.../view/8003/7866` `404`), `COPLAS 2011` (pp. 71–78 workshop paper, verified via summary/citations only), `AMS Notices 2013` (`ams.org/notices/201307/rnoti-p862.pdf` `403`, stopped — note Vol. 60 No. 6 is pp. 726–731), `Hoshino & Kawarabayashi 2013` *MOR* (`10.1287/moor.2013.0597`, closed), `CorpusId: 34017810` (*Bipartite Linear Distance TTP*, 2013, no DOI/OA PDF), closed `S2` citers (`COR 2020`, `CIE 2019`, `10.1080/21568316.2017.1313773`, `10.1080/16184742.2025.2508969`), and `Zhao–Xiao–Kawarabayashi` *AAAI 2026* (`10.1609/aaai.v40i43.40977`, abstract verified via `search_web`).
- **One `search_web` query** (`"bipartite traveling tournament" ("27 trips" OR ...)`) returned empty summary (covered by alternate phrasing).
- **Unqueried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not queried.
