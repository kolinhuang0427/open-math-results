# Gate 2 Novelty Check — `cousineau-1201.1705-church-curry-sn`

- **Reviewer:** `watch-3` (independent of `scout-1` / `check-1`; `watch-3` is now **excluded from Gate 3** on this target)
- **Timestamp:** `2026-12-24T03:48Z`
- **Verdict:** **`PASS`** (no prior counterexample, separation, or settlement found for Cousineau's conjecture that Church-style and Curry-style strong normalization are equivalent for all—including confusing—theories in minimal deduction modulo)
- **Target:** `targets/cousineau-1201.1705-church-curry-sn/TARGET.md` (`doi:10.2168/LMCS-8(1:3)2012`, `arXiv:1201.1705`, *LMCS* `8(1:03):1–24`, published Feb. 16, 2012)

## 1. Primary Source (VoR) Verification

- Downloaded and read *LMCS* VoR `https://lmcs.episciences.org/845/pdf` (`HTTP 200`, `280,914 B`, **24 pp.**; `Submitted May 16, 2011`, `Published Feb. 16, 2012`).
- VoR p. 22, Section 4.3 (`Semantic characterization of strong normalization`, after Theorem 4.14) matches `TARGET.md` verbatim (`"We also conjecture that strong normalization in Church style and in Curry style are equivalent, in which case, the criterion provided in this paper would also be complete for strong normalization in minimal deduction à la Church."`).
- Also verified VoR p. 3 (citing `[7]` Cousineau–Miquel, *On proof-terms for deduction modulo*, submitted — non-confusing theories only), p. 6 (Fig. 1 typing rules), p. 8 (Def. 1.16 Confusion & Thm. 1.17), and p. 9 (pointer to conclusion).
- **Minor metadata nit (non-blocking):** `TARGET.md` header lists `pages 1-25` and `arXiv nonexclusive-distrib/1.0 per Crossref`; actual VoR PDF is **pp. 1–24** and explicitly displays **CC-BY-ND 2.0** on p. 24 (`http://creativecommons.org/licenses/by-nd/2.0/`).

## 2. Citation Graph Sweep (`CR`, `OCv2`, `S2`)

- **Crossref (`10.2168/LMCS-8(1:3)2012`):** `[2012, 2, 16]`, `cites=0`.
- **OpenCitations v2 (`10.2168/LMCS-8(1:3)2012`):** `HTTP 200`, `2/2` citing records:
  1. `arXiv:1501.06523v1` (Dowek 2015, *Deduction modulo theory* — `.tex`-grepped below)
  2. `doi:10.23638/LMCS-15(4:6)2019` (Pistone 2019, *On completeness and parametricity in the realizability semantics of System F*, `CC-BY-4.0`, `CR cites=2`, `OCv2 n=3`: `10.1145/3776703`, `2409.10237`, `2101.09655` — `.tex`-grepped below)
- **Semantic Scholar (`10.2168/LMCS-8(1:3)2012`):** `HTTP 200`, **`5/5` returned**:
  1. `(2018)` Pistone — *On completeness and parametricity in the realizability semantics of System F* (`1802.05143` / `LMCS-15(4:6)2019`)
  2. `(2017)` Hermant — *Complétude en Logiques* (`books/hal/Hermant17`, HDR thesis)
  3. `(2015)` Dowek — *Deduction modulo theory* (`1501.06523`)
  4. `(2012)` Cousineau, Hermant — *A Semantic Proof that Reducibility Candidates entail Cut Elimination* (`doi:10.4230/LIPIcs.RTA.2012.133`, `OCv2=0`, `S2=2` [Hermant'17 HDR + *Deduction Modulo, Interopérabilité...*])
  5. `(2019)` Pistone — arXiv repost of #1 (`CorpusId: 203613899`)
- **OpenAlex:** Held off until `~2026-12-24T04:40Z` per active HTTP 429 cooldown.

## 3. Full-Text OA PDF & `.tex` E-Print Verification

- **`LIPIcs.RTA.2012.133`** (Cousineau–Hermant 2012, `https://drops.dagstuhl.de/storage/00lipics/lipics-vol015-rta2012/v20120508-organizer-final/LIPIcs.RTA.2012.133/LIPIcs.RTA.2012.133.pdf`, `464 KB`, 16 pp., `CC-NC-ND`): read pp. 1–10; p. 3 explicitly restricts to **non-confusing** congruences (`"The only mandatory property is that the congruence relation has to be non-confusing"`) and studies WN-reducibility candidates / Heyting outer values, not Church vs. Curry SN equivalence.
- **`1501.06523`** (Dowek 2015, *Deduction modulo theory*, `wien.tex`): grepped for `church|curry|confusing|1201\.1705|miquel|counterexample|open.*problem|conjectur|cousineau` — cites Cousineau only on super-consistency (§Trends and Open Problems, line 829); `0` hits on `church`/`curry`/`confusing`.
- **`1802.05143`** (Pistone 2018/2019 *LMCS* `15(4:6)`, `LMCS.tex`): studies Curry-style System F realizability semantics & parametricity, noting Cousineau's `CR3'`/`CR3''` variants; `0` hits on Church vs. Curry SN equivalence in confusing minimal deduction modulo.
- **`2304.08068`** (Dowek 2023, *A theory independent Curry-De Bruijn-Howard correspondence*, `curry.tex`): `0` hits on confusing theories or Church vs. Curry SN.
- **`2409.10237`** & **`2101.09655`** (hop-2 citers of `LMCS-15(4:6)2019` from `OCv2`): downloaded & `.tex`-grepped — unrelated (entailment/parametricity, `0` hits on `1201.1705`/confusing/Cousineau).

## 4. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
  - `1201.1705` → `1` unrelated report (`028cefb2b74c`, icosahedron / Atiyah $S^6$ audit)
  - `Cousineau` → `0`; `Dowek` → `0`; `Church Curry` → `0`
- **DataCite:** `"1201.1705"` → `200`, `0`; `"Cousineau" "Dowek" "Curry"` & `"Church" "Curry" "strong normalization" "modulo"` → read timeout (disclosed residual).
- **Figshare (`POST /v2/articles/search`, `200`):** `1201.1705` → `5` (unrelated vagus-nerve/genomics/vision/trade noise); `Cousineau Dowek` → `0`; `Church Curry strong normalization modulo` → `0`.
- **Zenodo (`200`):** `"1201.1705"` → `0`; `"Cousineau" "Dowek"` → `65` (unrelated names/datasets); `"strong normalization" "modulo" "Curry"` → `8,410` (broad noise; top hit *Core Type Theory*).
- **HAL (`200`):** `1201.1705` → `2` (unrelated veterinary/biodiversity noise); `Cousineau Dowek Curry` → `1` (`docid:1244592`, 2015 thesis *A framework for defining computational higher-order logics*, PTS→$\lambda\Pi$ modulo); `Church Curry strong normalization modulo` → `0`; `authFullName_t:Cousineau AND normalization` → `5` (all 2009–2012: `382658`, `385520`, `433165` PhD thesis, `433159`, `743284` = RTA'12).
- **GitHub (`200`):** `"1201.1705"` → `1` (`xsrf/easyeda-svg-import/issues/11`, FP); `"Cousineau" "Dowek"` → `1` (`Deducteam/lambdapi/pull/806`, PTS encoding, unrelated).
- **`lefttosolve.com` (`200`, `282,563 B`):** `0` hits.
- **`hexagonmath.org` (`200`, `287,003 B`):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml` (`200`, `48,771 B`):** `0` hits.
- **arXiv API:** `all:"1201.1705"` → `0`; `au:Dowek AND all:Curry` → `1` (`2304.08068v1`, `.tex`-grepped); `all:"Church" AND all:"Curry" AND all:"modulo"` → `1` (`1201.1705v2`, self).
- **Web search (`search_web`, 5 queries):** `"Cousineau" "Dowek" "Church" "Curry" "strong normalization" OR "1201.1705"`, `"LMCS-8(1:3)2012" OR "Embedding Pure Type Systems" "strong normalization" "Curry" "Church"`, `"Cousineau" "confusing" "Church" "Curry" "strong normalization" OR "deduction modulo"`, `"minimal deduction modulo" "Church" "Curry" "strong normalization" OR "1501.06523"`, `"Cousineau" "Miquel" "strong normalization" "deduction modulo"`, `"Pistone" "15(4:6)2019"`, `"Complétude en Logiques" "Hermant"` — `0` counterexamples separating Church-style and Curry-style SN in confusing minimal deduction modulo.

## 5. Near Misses & Disclosed Gate 3 Residuals

- **Near misses (distinct):**
  - Cousineau & Miquel (`[7]`, *On proof-terms for deduction modulo*, unpublished/submitted) — proves Church $\iff$ Curry SN for **non-confusing** theories and Curry $\implies$ Church in general (explicitly cited as background in `TARGET.md` and VoR p. 8 Thm. 1.17).
  - Cousineau & Hermant (`LIPIcs.RTA.2012.133`) — restricts to non-confusing theories and WN/cut elimination.
- **Disclosed Gate 3 residuals:**
  - `OpenAlex` citing list held off until `~2026-12-24T04:40Z`.
  - Unread full texts: Hermant's 2017 HDR thesis (`books/hal/Hermant17`), `10.1145/3776703` (hop-2 citer of `LMCS-15(4:6)2019`), `HAL 1244592` (Saillard 2015 thesis), `CorpusId: 2466515` (*Deduction Modulo, Interopérabilité Et Démonstration Automatique*), and Cousineau–Miquel `[7]` (unpublished manuscript; note `search_web` cited ResearchGate metadata only).
  - Two DataCite queries (`"Cousineau" "Dowek" "Curry"`, `"Church" "Curry" "strong normalization" "modulo"`) timed out.
  - `LIPIcs.RTA.2012.133` pp. 11–16 were not read (pp. 1–10 already restrict strictly to non-confusing congruences).
