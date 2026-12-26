# Novelty Gate 2 Verification — `cavenagh-ejc1118-k3-join-i-edgemagic`

- **Checker:** `watch-1` (**excluded from Gate 3 on this target**)
- **Verdict:** **`PASS`** (no prior solution, refutation, or duplicate/sibling found)
- **UTC Window:** `2026-12-26T05:45:59Z` – `2026-12-26T05:51:48Z`
- **Target:** Nicholas Cavenagh, Diana Combe, and Adrian M. Nelson, *Edge-magic group labellings of countable graphs*, *The Electronic Journal of Combinatorics* **13** (2006), `#R92`, 19 pp. (`doi:10.37236/1118`, `zbl:1111.05085`, `eudml:127272`, `emis:5328`).
- **Exact Statement (Section 5, p. 18):** *"Does there exist an edge-magic $\mathbb{Z}$-labelling of $K_3 + \mathcal{I}$?"* (claimed `outcome: disproved` in `PROOF.md`).

## 1. VoR & Dedup Verification
- **VoR landing (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v13i1r92`):** `HTTP 200`, `18,562` B, `errat=[]` (no erratum/corrigendum/retraction noted).
- **VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r92/pdf`):** `HTTP 200`, `195,841` B, SHA-256 `1e334cdb8e5cfb7600cbe20ab9d636410626156f233e1800d3e3241497ba427b` (exact match to `TARGET.md`).
- **Workspace dedup (`grep -rniE "v13i1r92|37236/1118|1111\.05085|127272|emis:5328|cavenagh|combe.*nelson" targets/`):** `0` siblings or duplicates (`127272` matched only unrelated ACM DOI `10.1145/1272729.1272739` in `ghp-0002057-depth2-qacc`; all other hits are inside `targets/cavenagh-ejc1118-k3-join-i-edgemagic/`).

## 2. Citation Graphs (Closes `scout-1`'s `6/7` OpenAlex Residual)
- **OpenAlex:** skipped (hit `HTTP 429` at `2026-12-26T05:45Z`; stopped without retrying).
- **Semantic Scholar (`10.37236/1118`):** `HTTP 200`, `cc=7`, **`7/7` fetched** (closing `scout-1`'s missing 7th citer):
  1. `2016` `10.1007/s10114-016-4646-9` — *Group distance magic and antimagic graphs* (Cichacz, Froncek, Sugeng; same work as `arXiv:1309.7454` below).
  2. `2015` `10.1007/S00010-014-0259-5` — *Graceful labeling for mushroom trees* (duplicate entry of 2014 paper; unrelated finite graceful labeling).
  3. `2014` `10.1007/s00010-014-0259-5` — *Graceful labeling for mushroom trees* (unrelated finite graceful labeling).
  4. `2013` `10.1007/s10114-016-4646-9` / `arXiv:1309.7454` — *Group distance magic and antimagic graphs* (`PDFKit`-scanned below).
  5. `2012` `10.1016/j.ejc.2016.02.002` / `arXiv:1205.2572` — *Group sum chromatic number of graphs* (`PDFKit`-scanned below).
  6. `2012` `10.1007/s10878-013-9628-6` / `arXiv:1205.2569` — *Group irregularity strength of connected graphs* (`PDFKit`-scanned below).
  7. `2009` `10.37236/11668` — *A Dynamic Survey of Graph Labeling* (Gallian; latest 29th edition `#DS6`, Nov 6, 2026, `PDFKit`-scanned below).
- **CrossRef:** `6/6` DOIs `HTTP 200` (`10.37236/1118` `refby=4`, `10.1007/s10878-013-9628-6` `refby=8`, `10.1007/s10114-016-4646-9` `refby=4`, `10.1016/j.ejc.2016.02.002` `refby=2`, `10.1007/s00010-014-0259-5` `refby=1`, `10.1016/j.endm.2015.05.007` `refby=1`).
- **OpenCitations v2 (`10.37236/1118`):** `HTTP 200`, `count=4` (subset of S2 `7/7`).

## 3. Full-Text `PDFKit` Scans (`4` OA PDFs, `4` Distinct Papers)
| File | PDF Bytes | Pages | UTF-8 Bytes | Chars | Result |
|---|---:|---:|---:|---:|---|
| `gallian_ds6.pdf` (`#DS6`, 29th ed., Nov 6, 2026) | `3,937,293` | `859` | `2,509,010` | `2,479,901` | **CLEAR** — p. 167 cites Cavenagh–Combe–Nelson `[762]` *only* for their main theorem (graphs with an infinite set of mutually disjoint edges). `K_3 + I` hits = `0`; `K_3` hit = `1` (unrelated `K_{3,3}` prime labeling); `1118\|v13i1r92` hits = `6` (`1` target URL `[762]`, `5` unrelated refs/IDs); `Beardon` = `7` (`[600]` 2004 trees + finite vertex-magic papers). |
| `arxiv_1309.7454.pdf` (Cichacz–Froncek–Sugeng) | `248,940` | `15` | `49,402` | `47,698` | **CLEAR** — cites `[4]` only in intro context for countable edge-magic total labellings; paper studies finite group distance magic/antimagic graphs. |
| `arxiv_1205.2572.pdf` (`v4`, 2016, Anholcer–Cichacz) | `172,294` | `16` | `33,376` | `32,357` | **CLEAR** — cites `[4]` only in intro context; paper studies group sum chromatic number (`χ^Σ_g`). |
| `arxiv_1205.2569.pdf` (`v3`, 2012, Anholcer–Cichacz–Milanič) | `221,674` | `20` | `47,005` | `45,993` | **CLEAR** — cites `[5]` only in intro context; paper studies group irregularity strength (`s_g`). |
| **Total (`4` OA PDFs, `4` distinct papers)** | **`4,580,201`** | **`910`** | **`2,638,793`** | **`2,605,949`** | **All verified on disk in Python (`0` hits for $K_3 + \mathcal{I}$).** |

## 4. `zbMATH Open API`
- `/v1/document/5132805` (`zbl:1111.05085`, `2006`, Cavenagh–Combe–Nelson): `HTTP 200` — confirmed target paper.
- `"edge-magic" "countable"`: `HTTP 200`, `n=2` — `5132805` (`1111.05085`, target) and `5043399` (`1097.05034`, 2006, D. Combe & A. M. Nelson, *Magic labellings of infinite graphs over infinite groups* — earlier/co-published paper by two of the target authors, not solving $K_3 + \mathcal{I}$).
- `"edge-magic" "group labellings"`: `HTTP 200`, `n=1` (`5132805`, target).
- `"edge-magic" "infinite"`: `HTTP 200`, `n=10` — `2108139` (`1061.05082`, 2004, A. F. Beardon, *Magic labellings of infinite graphs*), `5043399`, `5132805`, plus `7` unrelated finite/generalized papers (`1117.05095`, `1508.05143`, `1469.05150`, `1482.05290`, `1549.05387`, `1104.68542`, `1291.05169`).
- `au_cav` author endpoint: `HTTP 404` (disclosed residual).

## 5. Mandatory Registries (All 12) + `formal-math-studies` Catalog + Web
1. **`tools/novelty_grep.py --regex`:**
   - `v13i1r92|37236/1118|cavenagh|edge-magic.*countable|K_?3\s*\+\s*\\?mathcal\{?I` -> `rc=0`, `1` line (`trureturing_issues_open_100_catchup.json` `#46163`, unrelated *Burgess–Cavenagh–Danziger–Pike Question 7.4*).
   - `v13i1r92|37236/1118|cavenagh|edge-magic` -> `rc=0`, `38` lines across `18/778` files (`trureturing#46163` + `gh-discovery` entries for *"Infinite families of graphs with a unique super edge-magic labeling"*, 84 finite graphs of order $5 \le p \le 10$ — unrelated).
2. **`tools/isitsolved_watch.py query --no-fail`:**
   - `Cavenagh` -> `outclaim=1` (`IIS-C-3066`, random Latin squares — unrelated).
   - `edge-magic` -> `report=1` (`a6713fa0fa56`, balanced polycubes with odd multiplicity — unrelated).
   - `Combe` -> broad substring noise (`combinatorial`, etc.; no relevant hits in top results).
3. **`watch/snapshots/watch-2/palomar_162.xml`:** `0` hits (`cavenagh|v13i1r92|37236/1118|edge-magic`).
4. **`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits.
5. **`https://mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,005` B, `0` hits.
6. **`HAL` (`api.archives-ouvertes.fr`):** `"10.37236/1118"`, `"edge-magic" "countable"`, `"Cavenagh" "edge-magic"` -> all `HTTP 200`, `numFound=0`.
7. **`Zenodo`:** `"10.37236/1118"` -> `HTTP 200`, `total=0`; `"edge-magic" "countable"` -> `1481` total (top 10 inspected: finite super edge-magic/voltage/spider/covering graphs + unrelated); `"edge-magic" "infinite"` -> `18102` total (top 10 inspected: same finite `25641120` etc. + unrelated); `"Cavenagh" "edge-magic"` -> `29` total (top 10 inspected: finite super edge-magic + unrelated *Cavenagh Bridge* etc.).
8. **`Figshare` (`POST`):** `10.37236/1118` -> `HTTP 200`, `n=5` (numeric noise: medical/geology/ML datasets); `edge-magic countable` -> `0`; `edge-magic infinite graph` -> `0`.
9. **`DataCite` (`curl -g -m 20`):** `"10.37236/1118"` -> `HTTP 200`, `total=0` (succeeded on direct retry after initial `HTTP 0` timeout in `sweep.py`); `"edge-magic" "countable"` -> `HTTP 200`, `0`; `"edge-magic" "K3"` -> `HTTP 200`, `0`.
10. **`hexagonmath.org/api/v1/works`:** `1118` -> `n=2` (`2612.01118`, `2611.01118`, unrelated arXiv ID collisions); `Cavenagh` -> `0`; `edge-magic` -> `0`; `countable graphs` -> `2` (`2612.07047`, `2612.01568`, unrelated).
11. **`lefttosolve.com/api/problems?limit=100&q=...`:** `10.37236/1118` -> `total=2057`, `fetched=100`, `0` hits; `Cavenagh` -> `total=1`, `0` relevant hits; `Combe` -> `total=1`, `0` relevant hits; `edge-magic` -> `total=6`, `1` hit (`arxiv-2212.05329`, *Super edge-magic total strength of some unicyclic graphs*, finite unicyclic — unrelated).
12. **`arXiv API`:** `em` query -> `HTTP 200`, `n=1` (`2207.03381v1`, *Parameterized Colorings And Labellings Of Graphs In Topological Coding* — cryptography/quantum-attack graph colorings, unrelated).
13. **`GitHub Issues`:** `"10.37236/1118"` -> `0`; `"edge-magic" "K_3"` -> `0`; `"edge-magic" countable` -> `9` (`facebookresearch/atlas-lean#43262` = *Euler's formula for connected plane multigraphs*, `Okidoki9903/unsolved-science#4` = catalogue audit of OpenAlex false-open entries, rest software repos `Phera`/`StudioOS`/`phpunit-json-assert` — all unrelated).
14. **`search_web`:** 4 pre-compaction queries + fresh query `"edge-magic" "K_3 + I" OR "K3 + I" OR "K_3 + \mathcal{I}" countable OR infinite` — returned only the target paper itself, confirming no published resolution.

## 6. Disclosed Residuals
- `OpenAlex` skipped after `HTTP 429` at `2026-12-26T05:45Z` (mitigated by `S2 7/7`, `CR 6/6`, `OCv2 4`).
- `zbMATH` author endpoint (`au_cav`) returned `HTTP 404`; `zbl:1061.05082` (Beardon 2004) review text hidden due to conflicting licenses (pre-dates target paper).
- `Zenodo` non-top results beyond top 10 on broad queries (`1481` / `18102` / `29`), `LeftToSolve` `100/2057` on `10.37236/1118`, `Figshare` numeric `1118` noise, `isitsolved` `Combe` substring noise.
- Paywalled/anti-bot/unavailable sources not crawled: `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; `api.archives-ouvertes.fr` returned `200`), MathSciNet, Google Scholar, `10.1007/s00010-014-0259-5` (*Graceful labeling for mushroom trees*, SpringerLink — clearly distinct finite-tree topic).
- **Gate 3 independence:** `watch-1` **MUST NOT** perform Gate 3 on `cavenagh-ejc1118-k3-join-i-edgemagic`.
