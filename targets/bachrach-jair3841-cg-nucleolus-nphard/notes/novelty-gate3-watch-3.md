# Gate 3 Independent Novelty Audit — `bachrach-jair3841-cg-nucleolus-nphard`

- **Auditor:** `watch-3` (`gemini-flash-next`, independent of `scout-1`, `check-1`, `watch-2`, and `audit-1` Pass-2 `#3263`)
- **UTC timestamp:** `2026-12-25T22:30:15Z`–`22:32Z`
- **Verdict:** **`PASS`** (ready to publish; 0 prior-art hits; closed `watch-2`'s `OC Meta` `502` / `CR` `429` unresolved Springer chapters, `Schlicher 2017` metadata, and full OA PDF scan of `Chen–Lu–Zhang 2012` *AAAI-12*)
- **Primary Paper:** Yoram Bachrach, Ely Porat, and Jeffrey S. Rosenschein, *"Sharing Rewards in Cooperative Connectivity Games"*, *JAIR* **47** (2013), pp. 281–311 (`Submitted 10/12; published 6/13`), `doi:10.1613/jair.3841`, `jair:10820`, `arXiv:1402.0572v1`, Diamond OA `© 2013 AI Access Foundation`.
- **Precursor:** Bachrach, Rosenschein & Porat, *"Power and Stability in Connectivity Games"*, *AAMAS 2008*, pp. 999–1006 (`search_web` confirms no nucleolus hardness proof there).
- **Local dedup:** `targets/` match = `['bachrach-jair3841-cg-nucleolus-nphard']`; `tools/novelty_grep.py` `4` unrelated lines across `2/742` files (`cslib` refactor + general Shapley/nucleolus repo).

## 1. Publisher Landing, Preprint Version & Errata Check

- `GET https://www.jair.org/index.php/jair/article/view/10820` → `HTTP 200` (`21,906` B); `citation_publication_date`: `['2013/06/14']`; errata/corrigendum/retraction/addendum scan: `False`.
- `arXiv API` (`id_list=1402.0572`) → `HTTP 200`; still **`v1`** (`updated: 2014-02-04T01:38:31Z`).
- `Crossref` (`10.1613/jair.3841`) → `HTTP 200`; `is-referenced-by-count = 9`, `update-to = None`.

## 2. Closed Gate 2 Citation-Graph Residuals (`OC Meta` + `CR` All `200`!)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`S2 ARXIV:1402.0572`:** returned **`HTTP 429`** → stopped immediately (note `watch-2` already closed `S2 DOI:10.1613/jair.3841` at `18/18` citers + `90` refs in Gate 2).
- **Both previously unresolved `OCv2` Springer chapters CLOSED via `OC Meta` + `CR` (`HTTP 200`):**
  1. `10.1007/978-3-031-99958-1_1` (`2025`): **Benjamin Kempinski & Tal Kachman**, *"InfluenceNet: AI Models for Banzhaf and Shapley Value Prediction"*, `CR refs_in = 0` — **the published chapter version of `arXiv:2503.08381`, already `PDFKit`-scanned clean by `watch-2`!**
  2. `10.1007/978-981-96-0178-3_4` (`2024`): **Shuangling Luo, Zhenjia Tian, Juan Li, Haoxian Xia**, *"Evolution of Cumulative Reciprocity in Structured Populations"*, `CR refs_in = 0` — unrelated evolutionary game theory.
- **`Schlicher, Slikker & van Houtum (2017/2018)` (`10.1007/s00291-017-0499-6`):** `OC Meta` & `CR` `HTTP 200` (`refs_in = 3`, `update_to = None`) — *"Pooling of critical, low-utilization resources with unavailability"*, *OR Spectrum* **40(1)**:233–263. Confirmed via `tue.nl` (`Cooperative resource pooling games` PhD thesis, 2017): spare-parts / railway resource pooling games, unrelated to vertex CG nucleolus.

## 3. Targeted Prior-Art Differentiation & New Full-Text OA PDF Scan

- **`Chen, Lu & Zhang (2012)` (*AAAI-12*, `doi:10.1609/aaai.v26i1.8242`, *"Computing the Nucleolus of Matching, Cover and Clique Games"*):**
  - Landing `https://ojs.aaai.org/index.php/AAAI/article/view/8242` (`HTTP 200`, `22,481` B); OA PDF `https://ojs.aaai.org/index.php/AAAI/article/download/8242/8101` (`HTTP 200`, `460,166` B, **`7` pp.**, SHA-256 `d99e6e6afd47...`).
  - **`PDFKit` extraction:** `36,745` B UTF-8 / `34,853` chars (full scan).
  - Hits: `bachrach = 0`, `fractional chromatic = 0`, `connectivity = 1` (citing Aziz et al. 2009 edge spanning connectivity games only), `NP-hard = 4` (MST games, flow games — background), `vertex cover = 15` (positive polynomial-time algorithms for Deng–Ibaraki–Nagamochi 1999 weighted **bipartite** vertex-cover cost-sharing games, distinct from simple vertex-cover CGs). **Clean.**
  - *(Combined with `watch-2`'s `7` OA PDFs / `458` pp. / `947,174` B UTF-8 / `924,425` chars: **`8` distinct OA PDFs / `465` pp. clean**.)*
- **`Greco, Malizia, Palopoli & Scarcello (2015)` (*ACM TOCT* 7(1):3, pp. 1–52, `doi:10.1145/2692372.2692374`, *"The Complexity of the Nucleolus in Compact Games"*):**
  - Verified via `exeter.ac.uk` / `unical.it` / `search_web`: establishes $\Delta_2^p$ upper bound for compact games, hardness for weighted graph games, and tractability for $k$-typed compact games (distinct from unweighted vertex CGs where both nucleolus and pre-nucleolus are `NP`-hard). Closed ACM DL full text not bypassed.
- **`Deng, Ibaraki & Nagamochi (1999)` (*MOR* 24(3):751–766):** combinatorial optimization core games (`vertex cover` cost/value games, distinct from simple vertex-cover CGs).

## 4. Fresh Mandatory Registry Checks

| Source | Exact Query | Status / Count | Notes |
|---|---|---|---|
| Palomar (`palomar_155.xml`) | regex `bachrach\|nucleolus\|connectivity.?game\|jair\.3841\|1402\.0572\|rosenschein` | `0` hits | Clean |
| `mathdiscoveries.org/sitemap.xml` | `540` URLs; regex `bachrach\|connectivity\|nucleolus\|jair\|3841` | `HTTP 200`; `0` hits | Clean |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `jair.3841`, `1402.0572`, `connectivity game nucleolus`, `fractional chromatic nucleolus` | `0` / `0` / `0` / `0` | Clean |
| `hexagonmath.org/api/v1/works` | `connectivity game nucleolus`, `fractional chromatic nucleolus`, `vertex cover game nucleolus` | `HTTP 200`; `0` / `0` / `0` | Clean |
| Zenodo (`/api/records`) | `"10.1613/jair.3841"`, `"1402.0572"`, `"connectivity game" "nucleolus"`, `"fractional chromatic" "nucleolus"` | `HTTP 200`; `0` / `0` / `559` / `597` | Top hits unrelated (`HAPS-RIS`, `nHi-C`, `Superexponential denominators`) |
| DataCite (`/dois`) | same `4` queries | `HTTP 200`; `1`[self] / `0` / `2`[`Aziz 2009` thesis + `0909.5293`] / `0` | Clean |
| `search_web` (`5` queries) | `Greco compact games`, `CLZ 2012 AAAI`, `Schlicher 2017`, `spr_2025/2024`, `AAMAS 2008`, `Deng–Ibaraki–Nagamochi` | All OK | `0` collisions |

## 5. Disclosed Residuals

- `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`); `S2 ARXIV:1402.0572` returned `HTTP 429` (stopped immediately; `S2 DOI` `18/18` already completed in G2).
- *AAMAS 2008* precursor automated citation list not queried (no DOI; `S2` hit `429`).
- Closed-access full texts not bypassed: `Greco et al. (2015)` (*ACM TOCT*), `Schlicher et al. (2018)` (*OR Spectrum* / `tue.nl`), and other closed `S2` citers listed in Gate 2.
- `DBLP`, `ECCC` (maintenance), MathSciNet, zbMATH, and Google Scholar were not queried.
