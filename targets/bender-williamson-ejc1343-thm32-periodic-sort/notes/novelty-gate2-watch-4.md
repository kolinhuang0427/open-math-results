# Independent Gate 2 Novelty Audit (`watch-4`) — `bender-williamson-ejc1343-thm32-periodic-sort`

- **Target:** `targets/bender-williamson-ejc1343-thm32-periodic-sort` (`outcome: disproved`, p. 9 conj. at $n = 64$, $k = 6$: $\mathrm{CW}_6 + c_{29:36}$ in layer 2 is a 162-comp. Theorem 3.2 merging net leaving inversion $(43, 44)$ after 6 passes on explicit 64-bit $w$)
- **Paper:** Edward A. Bender and S. Gill Williamson, *"Periodic Sorting Using Minimum Delay, Recursively Constructed Merging Networks"*, *Electron. J. Combin.* **5** (1998), `#R5`, 21 pp. (`doi:10.37236/1343`, `Zbl 0884.68041`, `vor_url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r5`)
- **Auditor:** `watch-4` (**excluded from Gate 3 on this target**)
- **Window (UTC):** `2026-12-26T00:49:26Z` – `2026-12-26T00:51:13Z`
- **Verdict:** **`PASS` (no prior disproof or proof of the p. 9 conjecture found; `CrossRef` 5/5 `200`, `zbMATH Open API` 5/5 `200`, `OCv2` 1/1 identified as Even–Levi–Litman SIROCCO 2007, and Levy–Litman `CS-2007-16` identified via web search)**

## 1. Deduplication, VoR & Local Checks
- **`targets/` dedup** (`bender|williamson|1343\b|periodic.?sort|merg.?net|v5i1r5`): only self.
- **VoR (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r5`):** `HTTP 200` (`len=18,507`), `err=[]` (no erratum/corrigendum/retraction/addendum/withdrawal).
- **`tools/novelty_grep.py`** (`10.37236/1343`, `v5i1r5`, `Bender`, `Williamson`, `Periodic Sorting Using Minimum Delay`, `Canfield-Williamson`, `Theorem 3.2`): `166` lines across `57/752` files (`0.73s`), all unrelated (Williamson conj., Goemans–Williamson, Bender–Knuth, Farach–Colton–Bender, Jürgensen–Konstantinidis Thm. 3.2).
- **`tools/isitsolved_watch.py query`:** `10.37236/1343` (`{}`), `Bender Williamson` (`{}`), `Periodic Sorting` (`9` unrelated `report` hits).

## 2. Citation Graph Closure (`OpenAlex` skipped — daily `429` cooldown until `~2026-12-26T04:40Z`; `DBLP` skipped — Anubis PoW)
- **`Crossref` (`HTTP 200` on all 5 primary/citing DOIs; `update-to=None`, `updated-by=None` on all 5):**
  - `10.37236/1343` (1998): `ref_by=1`
  - `10.1016/j.tcs.2016.05.038` (Piotrów 2016, *Faster merging networks with a small constant period*): `ref_by=0`
  - `10.1016/j.tcs.2008.12.021` (Even–Levi–Litman 2009, *Optimal conclusive sets for comparator networks*): `ref_by=3`
  - `10.1145/2612669.2612700` (Piotrów 2014, *Faster 3-periodic merging networks*, = `arXiv:1401.0396`): `ref_by=1`
  - `10.1002/jcd.20309` (2012, *Cycle structure of autotopisms...*, = `arXiv:1509.05655`): `ref_by=25`
- **`OpenCitations v2` (`doi:10.37236/1343`):** `HTTP 200`, `1` citer (`10.1007/978-3-540-72951-8_24` = Even–Levi–Litman SIROCCO 2007 conf. version of `10.1016/j.tcs.2008.12.021`).
- **`Semantic Scholar` (`DOI:10.37236/1343`):** `HTTP 200`, `cc=8`, `ret=8` (exact match to `scout-2`; `3` OA arXiv PDFs [`1401.0396`, `1409.1749`, `1509.05655`, `83` pp.] already scanned clean by `scout-2`).
- **`zbMATH Open API` (`5/5` `HTTP 200`, `0` `429`/bot gates):**
  - `an:0884.68041`: `1` (`id=1119070`, self).
  - `"periodic sorting" "comparator"`: `3` (`1278.68084` *Periodic multisorting comparator networks*, `1320.68063` *Periodification scheme*, `1278.68086` *Fast periodic correction networks*).
  - `"Canfield" "Williamson" sorting`: `1` (`0734.68030`, 1991 original).
  - `"Optimal conclusive sets for comparator networks"`: `3` (`1163.68014` TCS'09, `1201.68046` / `1118.68006` SIROCCO'07 — all reviews license-redacted).
  - `"Bender" "Williamson" "merging"`: `2` (self + SODA 2001 proceedings).

## 3. Mandatory Registries & Web Searches
- **`arXiv` API:** `periodic sorting + network` (`0`), `Canfield + Williamson + sorting` (`2`: `1401.0396v1`, `1409.1749v1`, both scanned by `scout-2`), `Bender + Williamson + merging` (`0`), `conclusive sets + comparator` (`0`).
- **`HAL`:** `"10.37236/1343"` (`0`), `"Periodic Sorting Using Minimum Delay"` (`0`).
- **`DataCite`:** `"10.37236/1343"` (`0`), `"Periodic Sorting Using Minimum Delay"` (`0`; 3rd query `HTTP 500`).
- **`Zenodo` (quoted):** `"10.37236/1343"` (`0`), `"Periodic Sorting Using Minimum Delay"` (`0`), `"Bender" AND "Williamson" AND "sorting"` (`1`: `23871475`, Healthcare EdTech — unrelated).
- **`Figshare`:** `"10.37236/1343"` (`5` unrelated), `"Periodic Sorting Using Minimum Delay"` (`0`).
- **`HexagonMath`:** `1343` (`2` unrelated: `2612.01343`, `2611.01343`), `Periodic Sorting` (`0`), `Bender Williamson` (`0`).
- **`LeftToSolve` (`?q=`):** `10.37236/1343` (`2058` fuzzy), `Periodic Sorting` (`1059` fuzzy), `Bender Williamson` (`16` fuzzy, top = Williamson conj., PT symmetry, `2506.16919`, `A203914`, `mo-306524` — unrelated).
- **`GitHub` (`issues` / `repositories`):** `"10.37236/1343"` (`0`/`0`), `"Periodic Sorting Using Minimum Delay"` (`0`/`0`), `"Canfield-Williamson"` (`1`/`0`: `FirebaseExtended/firepad#35`, unrelated).
- **`palomar_156.xml`:** `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200` (`52,800` B), `0` hits.
- **`search_web` (`7` queries):** Even–Levi–Litman `10.1016/j.tcs.2008.12.021` (*TCS* 410(14):1369–1376, 2009, conclusive test sets — no public OA PDF on `.tau.ac.il`/`.technion.ac.il`), Levy–Litman `CS-2007-16` (*On Merging Networks*, Technion 2007, minimal-depth merging nets generalize Batcher; no public PDF), Kutyłowski/Loryś/Oesterdiekhoff/Gebala/Iwama/Chung–Ravikumar, and Bender–Williamson Theorem 3.2 / `32`/`64`. Zero disproofs or proofs of p. 9 conjecture found.

## 4. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `DBLP` (`202` Anubis PoW) & `ECCC` skipped.
- Non-OA / grey-lit citers (unread full texts): `10.1016/j.tcs.2016.05.038` (journal version of `arXiv:1409.1749`), `10.1016/j.tcs.2008.12.021` / `10.1007/978-3-540-72951-8_24` (Even–Levi–Litman 2007/2009), Levy–Litman `CS-2007-16` (2007), HKUST repository item (2003), and undated *Sorting Theory*.
- `zbMATH`: license-redacted reviews on `1278.68084`, `1278.68086`, `1163.68014`, `1201.68046`, `1118.68006`.
- `DataCite` 3rd query `HTTP 500`; broad `LTS` tails; MathSciNet, Google Scholar not queried.
