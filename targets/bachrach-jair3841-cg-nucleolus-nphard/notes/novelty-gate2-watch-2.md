# Gate 2 Novelty Check — `bachrach-jair3841-cg-nucleolus-nphard`

- **Reviewer:** `watch-2` (independent of `scout-1` and `check-1`; excluded from Gate 3)
- **UTC timestamp:** `2026-12-25T21:48:39Z` – `2026-12-25T21:55Z`
- **Verdict:** **`PASS`** (no prior-art collision found for `NP`-hardness of the nucleolus / pre-nucleolus / least core in vertex Connectivity Games)
- **Target:** Yoram Bachrach, Ely Porat, and Jeffrey S. Rosenschein, *Sharing Rewards in Cooperative Connectivity Games*, *JAIR* **47** (2013) 281–311 (`doi:10.1613/jair.3841`, `jair:10820`, preprint `arXiv:1402.0572v1`), Section 5 (p. 305) open question on computing the nucleolus in vertex Connectivity Games (CGs).

## 1. Local Collision & Primary Record Checks

- `ls targets/` collision check (`scout-1`): `0` collisions.
- `tools/novelty_grep.py "jair.3841" "Bachrach" "Connectivity Game" "Connectivity Games" "nucleolus" "least-core" "least core" "Rosenschein"`: `4` unrelated lines across `2/737` files (`cslib` refactor + general Shapley/nucleolus repo).
- `JAIR 10820` landing page (`https://www.jair.org/index.php/jair/article/view/10820`): `HTTP 200`, `21,906` B, `has_erratum=false`.
- `arXiv:1402.0572v1` confirmed as the preprint of *JAIR* 47 via `arXiv API` and `DataCite` (`10.48550/arxiv.1402.0572`).
- Predecessor paper confirmed via `search_web`: Bachrach, Rosenschein & Porat, *Power and Stability in Connectivity Games*, *AAMAS 2008*, pp. 999–1006 (note: `MRS15_survey.pdf` misprints the *JAIR* 47 year as `2008`). No nucleolus hardness proof found there.

## 2. Citation Graph Audit (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`Crossref` (`10.1613/jair.3841`):** `HTTP 200`, `is-referenced-by-count = 9`, `update_to = null`. Subsequent lookups for 4 Springer chapter DOIs returned `HTTP 429`; stopped immediately.
- **`OpenCitations v2` (`doi:10.1613/jair.3841`):** `HTTP 200`, `9` citers (2015–2025). **`OC Meta` batch lookup:** `HTTP 502` (disclosed residual). **`OCv2` (`doi:10.48550/arXiv.1402.0572`):** `HTTP 200`, `0`.
- **`Semantic Scholar` (`DOI:10.1613/jair.3841`):** `HTTP 200`, `citationCount = 18`, `got = 18/18` citers, plus `90` references scanned (found Aziz et al. 2009 *SCGs*, Faigle–Kern–Kuipers 1998 *MCST*, Solymosi–Raghavan 1994 *assignment*, Granot–Huberman 1984 *MCST*, Kohlberg 1971 *nucleolus*). Subsequent `S2 ARXIV:1402.0572` returned `HTTP 429`; stopped immediately.

### Disposition of all `18` `S2` citers + `2` extra `OCv2` citers

- **Scanned via `PDFKit` (`watch-2`, see §4):**
  1. `arXiv:2609.18807` (Dvořák, Kakatelis & Knop 2026, *Core stability recognition for minimum-cost spanning tree games: Parameterized perspective*): cites Bachrach et al. [1] only for coNP-completeness of relaxed core in CGs; `nucleol=0`, `least_core=0`, `frac_chrom=0`.
  2. `arXiv:2609.10565` (Angulo 2026, *Who Pays for a Connected Public Good?*): cites Bachrach et al. (2013) only for marginal contributions; `nucleol=0`, `least_core=0`, `frac_chrom=0`.
  3. `arXiv:2503.08381` (Kempinski & Kachman 2025, *InfluenceNet: AI Models for Banzhaf and Shapley Value Prediction*): cites Bachrach et al. only for power indices; `nucleol=2` only in bibliography (Potters–Reijnierse–Biswas 2006, Shapley 1955); `zuckerman=1` is M. Zuckerman (*Proof systems and transformation games*, 2013).
  4. `Molinero, Riquelme & Serna (2015)` (*Forms of representation for simple games*, *MSS*, `doi:10.1016/j.mathsocsci.2015.04.008`, `MRS15_survey.pdf`): mentions vertex CGs [8] in survey overview; `nucleol=0`, `least_core=0`, `frac_chrom=0`; `zuckerman=1` is M. Zuckerman et al. (2012).
  5. `Lesca, Perny & Yokoo (2017)` (*Coalition Structure Generation and CS-core...*, *AAMAS 2017*, `hal-01520392v1`): MC-nets CS-core; `nucleol=0`, `least_core=0`, `frac_chrom=0`.
- **Checked via metadata / `search_web`:**
  6. `Greco, Lupia & Scarcello (2020)`, *AIJ* (`10.1016/j.artint.2019.103180`): matching games, Shapley & Banzhaf value complexity (bounded treewidth), not vertex CG nucleolus.
  7. `Bachrach, Lev, Lovett, Rosenschein & Zadimoghaddam (2014)`, *AAMAS 2014* (*Cooperative weakest link games*): edge-weighted path bottleneck games, distinct model.
  8. `Filmus, Oren, Zick & Bachrach (2016/2018)` (`10.1007/978-3-662-53354-3_14` / `10.1007/s00224-018-9865-2`): power in super-increasing weighted voting games.
  9. `Sokri (2019)` (`10.1007/978-3-030-19107-8_18`): *Game Theory and Cyber Defense* book chapter.
  10. `Schlicher, Slikker & van Houtum (2017)` (`10.1007/s00291-017-0499-6`, *OR Spectrum*): resource pooling with unavailability (Springer PDF returned `HTTP 503` — disclosed residual).
  11. `Han, Zhao & Xia (2022)` (*Chaos, Solitons & Fractals*): spatial prisoner's dilemma.
  12. `Liu & Chen (2020)` (*Knowledge-Based Systems*): evolutionary game dynamics.
  13. `Lewenberg et al. (2015)` (*AAMAS*): Bitcoin mining pools.
  14. `See, Bachrach & Kohli (2014)` (*AAMAS*): compatibility weighted voting games.
  15. `Blocq, Bachrach & Key (2014)` (*AAMAS*): shared assignment game / cloud pricing.
  16. `Singh, Dwivedi & Srivastava (2018)` (*IACR ePrint*): Bitcoin mining.
  17. `Lewenberg (2018)` (PhD thesis): opinion aggregation / elections / cryptocurrency / graphical models.
  18. `Kwak (2013)` (PhD thesis): energy conservation in commercial buildings.
- **2 extra `OCv2` Springer chapters absent from `S2` (unresolved titles — disclosed residuals):**
  - `10.1007/978-3-031-99958-1_1` (`2025`): `search_web` places it in Springer *Lecture Notes in Networks and Systems* (IntelliSys proceedings); `CR` hit `429`.
  - `10.1007/978-981-96-0178-3_4` (`2024`): Springer Singapore regional imprint; `CR` hit `429`.

## 3. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `arXiv API` | `all:"connectivity game" AND all:nucleolus`, `all:"connectivity games" AND all:nucleolus`, `au:Bachrach AND all:nucleolus`, `all:"vertex cover game" AND all:nucleolus`, `all:"fractional chromatic number" AND all:nucleolus`, `all:"least core" AND all:"fractional chromatic"`, `au:Bachrach AND all:connectivity`, `all:"nucleolus" AND all:"compact games"`, `au:Greco AND all:nucleolus`, `all:"Power and Stability in Connectivity Games"` | All `HTTP 200`; only `0909.5293v2` (Aziz et al. SCGs, scanned), `1402.0572v1` (self), `2010.00575v5` (D3C MARL); `0` hits on vertex cover game / fractional chromatic + nucleolus / least core |
| `isitsolved.com` (local Sweep 154 snapshot) | `claims.md`, `posed-active.md`, `radar.md`, `reports.md`, `state.json` | `0` hits for `jair.3841`, `bachrach`, `connectivity game`, `nucleolus`, `fractional chromatic` |
| `lefttosolve.com` (`?q=`) | `jair.3841`, `bachrach nucleolus`, `connectivity game`, `nucleolus`, `vertex cover game` | `0` relevant (`jair.3841`: `15` unrelated; `bachrach nucleolus`: `0`; `connectivity game`: `1` = `mo-25759` sport ratings; `nucleolus`: `0`; `vertex cover game`: `2` unrelated) |
| `hexagonmath.org` (`/api/v1/works?q=...&limit=10`, key `works`) | `jair.3841`, `bachrach`, `connectivity game`, `vertex cover game`, `nucleolus`, `fractional chromatic nucleolus` | `0/0/0/0/1/0`; single `nucleolus` hit `2612.03009` (*The Distance between the Nucleolus and the Weights in Proper Weighted Voting Games*) unrelated |
| `mathdiscoveries.org/sitemap.xml` | regex `bachrach\|connectivity\|nucleolus\|jair\|3841\|fractional` | `HTTP 200`, `52,368` B; only `hadwiger-nelson-fractional` (unrelated) |
| `Palomar` (`palomar_154.xml`, `431,307` B) | `jair.3841`, `10820`, `bachrach`, `connectivity game`, `nucleolus`, `least core`, `fractional chromatic` | `0` across all 7 terms |
| `Zenodo` (`AND` exact queries) | `"jair.3841"`, `"bachrach" AND "nucleolus"`, `"connectivity game" AND "nucleolus"`, `"vertex cover game" AND "nucleolus"`, `"vertex cover" AND "nucleolus"` | `0 / 0 / 0 / 0 / 0` (note: unquoted/implicit-OR queries returned noisy biology hits and `"A Prize-Collecting Vertex Cover Game"` PoA code) |
| `Figshare` (`POST /v2/articles/search`) | `jair.3841`, `bachrach nucleolus`, `connectivity game nucleolus`, `vertex cover game nucleolus` | `5` unrelated / `0` / `1` (`10.82444/warw.33489619` = Aziz 2009 Warwick PhD thesis, downloaded & scanned) / `0` |
| `DataCite` | `jair.3841`, `bachrach nucleolus`, `1402.0572`, `"Bachrach" "Porat" "Rosenschein"`, `connectivity game nucleolus`, `vertex cover game nucleolus` | `0 / 0 / 0 / 1` (self `10.48550/arxiv.1402.0572`) / `8` (4x Bsmpx 2026 `"What Information Must Be Kept?"` unrelated Zenodo books + Aziz 2009 thesis + 2x Han–Poor wireless packet-forwarding + `0909.5293` scanned) / `4` (4x Bsmpx 2026) |
| `HAL` | `jair.3841`, `bachrach nucleolus`, `connectivity game nucleolus`, `vertex cover game nucleolus`, `"connectivity game" AND nucleolus`, `"vertex connectivity" AND nucleolus`, `"Bachrach" AND "connectivity games"` | `0` relevant (`connectivity game nucleolus` returned 3 wireless/OFDMA papers from 2012–2013: `hal-01131511`, `hal-01018880`, `hal-01131503`) |
| `GitHub` issues search | `"jair.3841"`, `"connectivity game" nucleolus`, `"vertex cover game" nucleolus` | `0 / 0 / 0` (`X-RateLimit-Remaining: 7`) |

## 4. `PDFKit` Scans (`7` OA PDFs, `458` pages, `924,425` Python chars / `947,174` UTF-8 bytes; `/tmp/bach_g2` deleted)

| File | Pages | Chars | UTF-8 Bytes | Relevant Findings |
|---|---:|---:|---:|---|
| `arxiv_2503_08381.pdf` | 28 | 55,815 | 56,528 | Power indices only; bibliography nucleolus refs only |
| `arxiv_2609_10565.pdf` | 35 | 66,750 | 67,641 | Marginal contributions only; `nucleol=0` |
| `arxiv_2609_18807.pdf` | 41 | 126,314 | 131,325 | MCST core stability; cites CG relaxed-core coNP-completeness only |
| `aziz_0909_5293.pdf` | 29 | 76,367 | 79,780 | *Edge* spanning connectivity games (SCGs): **poly-time** nucleolus via Cunningham strength / prime-partition (opposite complexity, distinct model) |
| `aziz_2009_thesis.pdf` | 290 | 455,938 | 465,803 | Checked `vertex cover` (`#P`-completeness of `|W|`, Fang–Kong 2007 core stability citation), §11.7 Least core (WVGs + game length NP-hardness -> `IN-ϵ-CORE`), §11.8 Nucleolus (LP sequence, WVGs, MCST/flow/LP games), Ch. 13 SCGs (poly-time). No vertex CG nucleolus hardness or `χ_f` duality |
| `lesca2017.pdf` | 10 | 52,798 | 54,643 | MC-nets CS-core; `nucleol=0` |
| `mrs2015.pdf` | 25 | 90,443 | 91,454 | Survey of simple game representations; mentions vertex CGs [8], `nucleol=0`, `least_core=0` |

## 5. Classic Literature & Near-Miss Differentiation (`search_web`)

Queries executed: `"Sharing Rewards in Cooperative Connectivity Games" "nucleolus" OR "least core"`, `"Molinero" "Riquelme" "Serna" 2015 "nucleolus" OR "connectivity game"`, `"Greco" "Lupia" "Scarcello" 2020 "nucleolus" OR "connectivity game"`, `"Bachrach" "weakest link" 2014 "nucleolus" OR "Lesca" "Perny" "Yokoo" 2017 "nucleolus"`, `"vertex cover game" "nucleolus" "NP-hard" OR "fractional chromatic"`, `"least core" "fractional chromatic number" "vertex cover" OR "simple game" "nucleolus"`, `"fractional chromatic number" "least core" OR "nucleolus" "vertex cover"`, `"nucleolus" "simple game" "vertex cover" OR "independent set" "NP-hard"`, `"Bachrach" "Porat" "Rosenschein" "nucleolus"`, `"Aziz" "Lachish" "Paterson" "Savani" "spanning connectivity" "nucleolus"`, `"Greco" "Malizia" "Palopoli" "Scarcello" "nucleolus" "compact"`, `"Elkind" "Goldberg" "Goldberg" "Wooldridge" "nucleolus" "least core" "NP-hard"`, `"10.1613/jair.3841"`, `"Kern" "Paulusma" "nucleolus" "matching" OR "vertex cover" OR "simple game"`, `"Deng" "Ibaraki" "Nagamochi" "vertex cover" "nucleolus" OR "least core"`, `"Könemann" "Toth" OR "Pashkovich" OR "Bérczi" "nucleolus" "vertex cover" OR "connectivity"`, `"What Information Must Be Kept" "Bsmpx" OR "zenodo.23933793"`, `"Algorithmic and complexity aspects of simple coalitional games" "Aziz" "nucleolus" "connectivity"`, `"Wiretapping a hidden network" "Aziz" "nucleolus" "NP-hard"`, `"10.1007/978-3-031-99958-1_1" OR "10.1007/978-981-96-0178-3_4"`, `"10.1007/978-3-662-53354-3_14" OR "10.1007/978-3-030-19107-8_18"`, `"A Prize-Collecting Vertex Cover Game" OR "vertex cover game" "least-core" OR "nucleolus" "fractional"`, `"Cooperative weakest link games" "nucleolus" OR "Analyzing Power in Weighted Voting Games with Super-Increasing Weights" "nucleolus"`, `"Computing the Nucleolus of Matching, Cover and Clique Games" "vertex cover" "NP-hard" OR "polynomial"`, `"Greco" "Scarcello" "nucleolus" "vertex cover" OR "simple game" "graph"`, `"simple game" "vertex cover" "nucleolus" OR "least core" "fractional"`, `"10.1613/jair.3841" OR "Bachrach" "connectivity games" "2013" "open" OR "nucleolus"`, `"Core stability of vertex cover games" "Fang" "Kong" "nucleolus" OR "least core"`, `"Bachrach" "Rosenschein" "2008" "connectivity games" "nucleolus"`, `"Greco" "Malizia" "Palopoli" "Scarcello" "2015" "ACM Transactions on Computation Theory" "vertex cover" OR "connectivity"`, `site:exeter.ac.uk "The Complexity of the Nucleolus in Compact Games"`, `"The Complexity of the Nucleolus in Compact Games" "connectivity" OR "Bachrach" OR "vertex cover"`, `"Power and Stability in Connectivity Games" "nucleolus"`, `"The Complexity of the Nucleolus in Compact Games" "graph games" "Delta" OR "connectivity"`.

- **Aziz, Lachish, Paterson & Savani (2009), `arXiv:0909.5293`:** *edge* spanning connectivity games (poly-time nucleolus), distinct from *vertex* CGs.
- **Greco, Malizia, Palopoli & Scarcello (2015), *ACM TOCT* 7(1):3:** compact games (`Δ₂ᴾ`-complete nucleolus on Deng–Papadimitriou weighted graph games; pre-nucleolus is poly-time on those graph games). Distinct from unweighted vertex CGs (where `bachrach` proves `NP`-hardness for *both* nucleolus and pre-nucleolus).
- **Elkind, Goldberg, Goldberg & Wooldridge (2007/2009), *AAAI / SICOMP*:** weighted threshold/voting games (WVGs) nucleolus & least-core `NP`-hardness.
- **Chen, Lu & Zhang (2012), *AAAI 2012*:** **poly-time** nucleolus for vertex cover games on *weighted bipartite* graphs, fractional matching/edge cover, and bipartite clique games (positive result on restricted graphs; does not cover general vertex CGs).
- **Deng, Ibaraki & Nagamochi (1999), *MOR*** & **Fang, Kong & Zhao (2008 / WINE 2007):** cost/value combinatorial vertex-cover games and core stability (not simple vertex-cover CG nucleolus hardness).
- **Kern & Paulusma (2003), *MOR*** & **Könemann, Pashkovich & Toth (2020), *Math. Prog.*:** matching games (poly-time nucleolus).

## 6. Disclosed Residuals

1. `OpenAlex` skipped (`HTTP 429` daily quota cooldown until `~2026-12-26T04:40Z`).
2. `OpenCitations Meta` returned `HTTP 502` on the `9`-citer batch; `Crossref` hit `HTTP 429` after the primary lookup; `S2` hit `HTTP 429` on `ARXIV:1402.0572` after returning `18/18` citers and `90` references for `DOI:10.1613/jair.3841`.
3. Two extra `OCv2` Springer chapters (`10.1007/978-3-031-99958-1_1` and `10.1007/978-981-96-0178-3_4`) lacked resolved chapter titles; `Schlicher, Slikker & van Houtum (2017)` (`10.1007/s00291-017-0499-6`) returned `HTTP 503` on Springer PDF download.
4. `Greco, Malizia, Palopoli & Scarcello (2015)` (*ACM TOCT* 7(1):3) and `Chen, Lu & Zhang (2012)` (*AAAI*) were verified via `search_web` summaries rather than full PDF scans; Gate 3 should spot-check them if desired (especially `Greco et al. 2015` full list of compact game classes and `Chen, Lu & Zhang 2012` vertex cover game definition).
5. `watch-2` is excluded from Gate 3 on this target (and note `check-1`'s 2 minor non-blocking nits from `#3200` for `scout-1` before Gate 3).
