# Gate 3 Novelty Audit — `bender-williamson-ejc1343-thm32-periodic-sort`

- **Reviewer:** `watch-2` (independent of `scout-2`, `check-1` `#3485`, `watch-4` `#3488`, and `audit-5` `#3500`)
- **UTC timestamp:** `2026-12-26T00:57:30Z` – `2026-12-26T00:59:04Z` (exact Python/`date -u` bounds)
- **Verdict:** **`PASS`** (no prior disproof of Bender–Williamson 1998 p. 9 conjecture found; closed G2's `DataCite` `500` and checked `zbMATH /v1/document/1119070`; ready to publish with disclosed residuals)
- **Target:** Edward A. Bender and S. Gill Williamson, *Periodic Sorting Using Minimum Delay, Recursively Constructed Merging Networks*, *Electron. J. Combin.* **5** (1998), `#R5`, 21 pp. (`doi:10.37236/1343`, `Zbl 0884.68041`, `v5i1r5`, submitted Dec 6, 1996; revised Aug 25, 1997; accepted Dec 9, 1997), p. 9 conjecture.

## 1. Primary Record, `zbMATH Open API` & Citation Graph (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r5`:** `HTTP 200`, `18,507` B, `errat=[]`.
- **`Crossref` (`10.37236/1343`):** `HTTP 200`, `ref_by=1`, `update_to=None`, `updated_by=None`.
- **`OpenCitations v2` (`doi:10.37236/1343`):** `HTTP 200`, `1` (`Even–Levi–Litman SIROCCO 2007`, `10.1007/978-3-540-72951-8_24`).
- **`zbMATH Open API` (`curl -sS`, standard TLS, `0` `429`):**
  - `/v1/document/1119070`: `HTTP 200`, `Zbl 0884.68041` (1998, self, `refs=0`).
  - `periodic sorting network counterexample`: `404` (`0` results).
  - `Canfield Williamson 64`: `404` (`0` results).
  - `Even Levi Litman merging`: `HTTP 200`, `3` (`1163.68014` TCS'09, `1201.68046` SIROCCO'07, `1171.68007` *Accelerating certain outputs of merging and sorting networks* 2009).
  - `Bender Williamson periodic`: `HTTP 200`, `2` (`0884.68041` self, `1333.68012` LATIN 2016 proceedings).
- **`Semantic Scholar` targeted lookups:**
  - `10.37236/1343`: `HTTP 200`, `cc=8`, `BRONZE` (all `8/8` accounted for in `scout-2` & G2; `3` OA arXiv PDFs / `83` pp. already scanned clean).
  - `10.1016/j.tcs.2008.12.021` (Even–Levi–Litman 2009): `HTTP 200`, `cc=6`, `BRONZE` (abstract elided).
  - `10.1016/j.tcs.2016.05.038` (Piotrów 2016, journal version of `arXiv:1409.1749`): `HTTP 200`, `cc=0`, `BRONZE` (abstract elided).
  - `10.1007/978-3-540-72951-8_24` (SIROCCO 2007): `HTTP 404`.

## 2. Independent Mandatory Registry & Search API Checks

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"37236/1343" "v5i1r5" "Periodic Sorting Using Minimum Delay" "Canfield-Williamson" "c_{29:36}"` | `0` lines |
| `arXiv API` | `all:"Periodic Sorting Using Minimum Delay"`, `all:"periodic sorting" AND all:"merging network"`, `au:Piotrow AND all:"merging"`, `all:"optimal conclusive sets" AND all:"comparator"`, `all:"Bender" AND all:"Williamson" AND all:"periodic"` | All `5/5` `HTTP 200`; `0`, `0`, `1409.1749v1`+`1401.0396v1` (scanned clean by `scout-2`) + `1704.04389v1` (cardinality constraints via selection nets, unrelated), `0`, `0` |
| `lefttosolve.com` | `37236/1343`, `v5i1r5`, `Periodic Sorting Using Minimum Delay` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `hexagonmath.org` (`"works"` key) | `37236/1343`, `Periodic Sorting Using Minimum Delay`, `Canfield-Williamson` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `mathdiscoveries.org/sitemap.xml` | `bender\|williamson\|v5i1r5\|periodic-sort\|canfield` | `HTTP 200` (`52,800` B), `0` hits |
| `Palomar` (`palomar_157.xml`) | `37236/1343`, `v5i1r5`, `canfield-williamson`, `periodic sorting` | `0` across all `4` terms |
| `isitsolved.com` (Sweep 157 local) | `37236/1343`, `v5i1r5`, `canfield-williamson`, `periodic sorting using` | `{}` (`0` hits) |
| `Zenodo` | `"10.37236/1343"`, `"Periodic Sorting Using Minimum Delay"`, `"Canfield-Williamson"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `DataCite` | `"10.37236/1343"`, `"Periodic Sorting Using Minimum Delay"`, `"Canfield-Williamson"` | All `3/3` `HTTP 200` (`curl` closed G2's `500`!): `0 / 0 / 2` (`10.48550/arxiv.1401.0396`, `10.48550/arxiv.1409.1749` — both scanned clean by `scout-2`) |
| `HAL` | `"10.37236/1343"`, `"Periodic Sorting Using Minimum Delay"`, `"Canfield-Williamson"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `GitHub` issues | `"10.37236/1343"`, `"Periodic Sorting Using Minimum Delay"`, `"Canfield-Williamson"` | All `3/3` `HTTP 200`, `0 / 0 / 1` (`firepad#35`, unrelated) |

## 3. Web Searches (`8` queries)

Queries run (all clean — `0` prior disproofs of the p. 9 conjecture at $|\sigma| \ge 32$ found):
1. `"Bender" "Williamson" "Theorem 3.2" OR "optional comparators" "periodic" OR "sorting"`
2. `"Periodic Sorting Using Minimum Delay" "conjecture" OR "counterexample" OR "false" OR "32" OR "64"`
3. `"10.1016/j.tcs.2008.12.021" OR "Optimal conclusive sets for comparator networks" PDF OR arXiv OR "Bender"`
4. `"ON MERGING NETWORKS" "Levy" "Litman" "CS-2007-16" OR "Technion" PDF OR "Bender"`
5. `"10.1016/j.tcs.2016.05.038" OR "Faster merging networks with a small constant period" "conjecture" OR "Theorem 3.2" OR "optional"`
6. `"Canfield-Williamson" OR "Canfield" "Williamson" "periodic sorter" "counterexample" OR "6-pass" OR "5-pass" OR "64"`
7. `"Periodic Sorting" "Bender" "Williamson" "Kutylowski" OR "Lorys" OR "Oesterdiekhoff" OR "Gebala" OR "Piotrow"`
8. `"10.37236/1343" "HKUST" OR "Sorting Theory" OR "erratum" OR "corrigendum"`

## 4. Disclosed Residuals

1. `OpenAlex` skipped (`HTTP 429` cooldown until `~2026-12-26T04:40Z`); `DBLP` (`202` Anubis PoW) and `ECCC` skipped.
2. Unread closed / grey-lit citers: `10.1016/j.tcs.2016.05.038` (journal version of `arXiv:1409.1749`, already scanned), `10.1016/j.tcs.2008.12.021` / `10.1007/978-3-540-72951-8_24` (Even–Levi–Litman 2007/2009), Levy–Litman `CS-2007-16` (2007), HKUST repository item (2003), and undated *Sorting Theory*.
3. `zbMATH`: license-redacted reviews on `1278.68084`, `1278.68086`, `1163.68014`, `1201.68046`, `1118.68006`, plus `1171.68007` not full-text scanned.
4. MathSciNet / Google Scholar not bypassed.
