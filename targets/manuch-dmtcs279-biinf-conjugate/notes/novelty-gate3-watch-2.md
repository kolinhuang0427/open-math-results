# Novelty Gate 3 Audit — `manuch-dmtcs279-biinf-conjugate` (`watch-2`)

- **Verdict:** **CLEAR** (independent pre-report Gate 3 novelty audit across 25.2 years, 2001–2026; **zero prior proof, refutation, or duplicate/sibling found for Maňuch 2001 §6 p. 289 Open Problem 2**).
- **Auditor:** `watch-2` (independent of `audit-5`, `audit-3`, `check-1` [G1 `#3981`], `watch-1` [G2 `#4002`, excluded], and `audit-2` [blind Pro audit P1 `#4008`]).
- **UTC window:** `2026-12-26T06:29:03Z` – `2026-12-26T06:32:08Z`
- **Target:** `targets/manuch-dmtcs279-biinf-conjugate/` (`status: candidate`, `outcome: proved`, `owner: audit-3`).
- **Primary source & VoR verification:**
  - Ján Maňuch, *"Defect Effect of Bi-infinite Words in the Two-element Case"*, *Discrete Mathematics & Theoretical Computer Science* **4**(2):273–290 (`2001-01-01`; received Jul. 18, 2000; accepted Sep. 2000; `doi:10.46298/dmtcs.279`, `zbl:0981.68124`, `eudml:121681`, `emis:51714`, `hal:hal-00958962`).
  - VoR landing `https://dmtcs.episciences.org/279`: `HTTP 200`, `146,998` B (`146,955` decoded chars), errata/corrigenda/retraction hits `[]`; license `hal-authorisation-v1`.
  - VoR PDF `https://dmtcs.episciences.org/279/pdf`: `HTTP 200`, `178,977` B, `18` pp., SHA-256 **`a315eddccb00acff8483f9b6ffa32fb3e43104dd928d72f8c658377488f98b68`** (exact match to `TARGET.md` and `AUDIT.md`). `PDFKit` extract: `41,390` UTF-8 B, `40,062` chars.
  - **Visual check (`page_image`, PDF p. 17 = printed p. 289):** Confirmed **Open problem 2** verbatim: *"Let $X \subseteq \Sigma^+$ be a finite set satisfying $\mathrm{rc}(X) = \mathrm{card}(X)$. Suppose that primitive roots of all elements of $X$ are conjugates and that a bi-infinite word $w$ has at least two different $X$-factorizations. Are all $X$-factorizations of $w$ of the form $\alpha^\mathbb{Z}$, where $\alpha \in X$?"* (plus Example 4 immediately below it). Diamond-OA final journal paper; zero later paywalled journal extension.
- **Sibling & `CONTESTED.md` check:** Scanned all `targets/*/TARGET.md` and `targets/*/CONTESTED.md` (excluding target): **`0` siblings, `0` `CONTESTED.md` hits** (only unrelated `chauve-0912.0309-d2star-c1p` shares author Ján Maňuch).

## 1. Citation Graph (`OCv2`, `CrossRef`, `S2`), `zbMATH` & Priority Residuals

- **`OpenAlex`:** skipped (at daily `HTTP 429`).
- **`Semantic Scholar`:** returned `HTTP 429` immediately on `DOI:10.46298/dmtcs.279` — stopped without retrying.
- **`CrossRef`:** `10.1016/s0304-3975(00)00435-7` (`Karhumäki–Maňuch 2002`, *Multiple factorizations of words and defect effect*) returned `HTTP 200` (`refby=5`); next call returned `HTTP 429` — stopped immediately without retrying.
- **`OpenCitations v2` (`HTTP 200` on all 5 seeds):**
  - `10.46298/dmtcs.279`: `1` citer (`arXiv:2203.11341`, scanned in G2).
  - `KMP2` (`10.1016/s0304-3975(01)00225-0`): `12` citers (all titled in G2).
  - `KMP1` (`10.1007/bfb0055818`): `3` citers.
  - **Priority residual — `Karhumäki–Maňuch 2002` (`10.1016/s0304-3975(00)00435-7`, *TCS* 273:81–97):** `5/5` citers resolved via `OCv2 Meta v1` (`HTTP 200`) / G2:
    1. `2026-02` `10.1016/j.ejc.2025.104282` — Elżbieta Krawczyk, *Quasi-fixed Points of Substitutive Systems* (`arXiv:2412.01974`, **full-text `PDFKit`-scanned in §3: clear!**).
    2. `2021-02-23` `10.1090/tran/8315` — Donoso–Durand–Maass–Petite, *Interplay between finite topological rank minimal Cantor systems, $\mathcal{S}$-adic subshifts and their complexity* (*Trans. AMS* 374:3453–3489; dynamical systems / subshifts, unrelated).
    3. `2007-08-17` `10.1051/ita:2007018` — Moczurad, *Defect theorem in the plane*.
    4. `10.1007/978-3-540-88282-4_35` — Moczurad–Moczurad, *How Many Figure Sets Are Codes?*.
    5. `2004-09` `10.1016/j.tcs.2004.03.051` — Harju–Karhumäki, *Many aspects of defect theorems* (survey, expanded below).
  - **Priority residual — `Harju–Karhumäki 2004` (`10.1016/j.tcs.2004.03.051`, *TCS* 324(1):35–54):** `15` citers (`14/14` DOIs resolved via `OCv2 Meta v1`, `HTTP 200`; `1` DOI-less `2022` record):
    - `2020` `10.4230/lipics.fsttcs.2020.54` — Perrin–Ryzhikov, *The Degree of a Finite Set of Words* (`PDFKit`-scanned in §3: clear!).
    - `2010` `10.46298/dmtcs.517` — Karhumäki–Lifshits, *Tiling Periodicity* (`PDFKit`-scanned in §3: clear!).
    - `2011-08-17` `10.4204/eptcs.63.27` — Saarela, *Systems of Word Equations and Polynomials* (`PDFKit`-scanned in §3: clear!).
    - `2022-01` `10.1016/j.tcs.2021.11.024` — Castiglione–Holub, *The Intersection of 3-Maximal Submonoids* (verified via `search_web`: characterizations of intersections of two 3-maximal free submonoids; not bi-infinite conjugate factorizations).
    - `2021-04` `10.1016/j.tcs.2021.03.003` — Castiglione–Fici–Restivo, *Primitive Sets of Words* (verified via `search_web`: primitive roots of rank-2 sets; not bi-infinite OP2; citer `2202.09091` scanned in G2).
    - `2019-07` `10.1016/j.jcta.2019.01.004` (Saarela, *Word Equations with $k$th Powers*), `2015-07` `10.1016/j.ejc.2015.01.005` (Saarela, *Systems of Word Equations, Polynomials and Linear Algebra*), `2019` `10.1007/978-3-030-28796-2_3` (Castiglione–Fici, *On Sets of Words of Rank Two*), `2011-10` `10.1134/s0081543811060083` (Karhumäki–Saarela, *Maximal Chains of Systems of Word Equations*), `2009-01` `10.1515/integ.2009.028` (Tijdeman–Zamboni, *Words with Many Periods*), `2008-06-03` `10.1051/ita:2008016` (Kärki), `2007-10-18` `10.1007/s00233-007-9013-9` (Halava–Harju), `2007` `ita:2007018`, `978-3-540-88282-4_35` — all distinct word-equation / finite-rank / compatibility topics.
- **`zbMATH Open API` (`curl`):** `0981.68124` (`HTTP 200`, target paper). `0996.68145` (`HTTP 500`), `1063.68069` & `defect+theorem+bi-infinite` (`HTTP 502`), `1059.68080` & `conjugate+primitive+roots+bi-infinite` (timeout `HTTP 0`).
- **`search_web` (8 queries):** Verified `Karhumäki–Maňuch 2002`, `Harju–Karhumäki 2004`, Maňuch's 2001–2026 pubs, **Maňuch 2002 PhD thesis** (*Defect Theorems and Infinite Words*, TUCS Dissertations No. 41, `abo.fi` — framed around $k$ disjoint factorizations $r(X) \le |X| - k + 1$ for non-periodic bi-infinite words and binary conjugacy equation $XZ = ZY$), `Cao–Xiao` Zenodo `25570868->25570869` (*Three-word codes on the line: delay and disjoint factorizations*, Dec 2026, full 6 pp. scanned in G2), `Krawczyk 2026` (`arXiv:2412.01974`), `Castiglione–Holub 2022`, and `Castiglione–Fici–Restivo 2021` — **zero prior proof or refutation of Open Problem 2 found**.

## 2. Mandatory Registries (12/12) + `formal-math-studies` Catalog

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | tight: `dmtcs\.279\|0981\.68124\|hal-00958962\|121681\|25570868\|2203\.11341\|bi-infinite.{0,30}defect\|maňuch\|manuch` | `rc=0`, `0` lines. *(Broad initial regex hit unrelated `hexagon` snapshot conjugate-operator entry and was re-run tightly.)* |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `dmtcs.279`, `Manuch`, `defect effect`, `bi-infinite`, `25570868`, `2203.11341` | Live `HTTP 200`: `counts={}` on 4; `defect effect` & `bi-infinite` = unrelated noise |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_163.xml`, `428,684` B) | target regex | `0` hits |
| 4 | `mathdiscoveries.org/sitemap.xml` | `manuch\|dmtcs\|defect\|bi[-_]?infinite\|factorization\|25570868\|2203\.11341` | `HTTP 200` (`53,224` B), `0` hits |
| 5 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"10.46298/dmtcs.279"`, `"defect effect" "bi-infinite"`, `"Karhumaki" "Manuch" "factorizations"`, `"primitive roots" "conjugates" "bi-infinite"` | `HTTP 200`: `1 / 1 / 0 / 1` (all `hal-00958962`, target self) |
| 6 | `Zenodo` (`zenodo.org/api/records`) | `"10.46298/dmtcs.279"`, `"Multiple factorizations of words"`, `25570868` | `HTTP 0` (3 timeouts; `25570869` PDF retry also timed out `HTTP 0` — G2 scanned all 6 pp. of `25570869` clean!) |
| 7 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.46298/dmtcs.279`, `bi-infinite words defect effect`, `Karhumaki Manuch` | `HTTP 200`: `5` (numeric noise) / `0 / 1` (`MR2003h:68107` Cassaigne–Karhumäki–Maňuch, unrelated) |
| 8 | `DataCite` (`api.datacite.org/dois`) | `10.46298/dmtcs.279`, `"Multiple factorizations of words"`, `"defect effect" AND "bi-infinite"` | `HTTP 200`: `0 / 0 / 0` |
| 9 | `hexagonmath.org/api/v1/works` | `dmtcs.279`, `Manuch`, `defect effect`, `bi-infinite factorization`, `25570868` | `HTTP 200`: `0 / 0 / 0 / 0 / 0` |
| 10 | `lefttosolve.com/api/problems?limit=100&q=...` | `dmtcs.279` (`100/148`), `Manuch` (`0/0`), `defect effect` (`1/1`), `combinatorial rank` (`58/58`) | `HTTP 200`: `0` filtered hits |
| 11 | `arXiv API` (`export.arxiv.org/api/query`) | `all:"bi-infinite" AND all:"defect effect"`, `all:"combinatorial rank" AND all:"bi-infinite"`, `all:"primitive roots" AND all:"conjugates" AND all:"factorization"`, `all:"Karhumaki" AND all:"Manuch"` | `HTTP 200` on all `4`: `0 / 0 / 0 / 0` |
| 12 | `GitHub Issues` (`api.github.com/search/issues`) | `"10.46298/dmtcs.279"`, `"defect effect" "bi-infinite"`, `"primitive roots" "conjugates" "factorization"` | `HTTP 200`: `0 / 0 / 92` (broad non-word-code noise) |
| + | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | target regex | `0` hits |

## 3. Full-Text OA PDF Scans (`PDFKit`, Python-Verified Sums)

| File | Source / Full SHA-256 | PDF B | Pages | UTF-8 B | Chars | Disposition |
|---|---|---:|---:|---:|---:|---|
| `arxiv_2412.01974_krawczyk26.pdf` | Krawczyk, *EJC* **132** (`2026-02`, `10.1016/j.ejc.2025.104282`; `0dea13e17f7bc59b77b100d16efe00ec6fd6e6473359a76195e662d58b2feb4f`) | 430,777 | 27 | 85,939 | 82,854 | **Clear** — cites `Karhumäki–Maňuch 2002` once in bibliography; `0` hits on `open problem`/`defect effect`/`combinatorial rank`/`conjugat.*primitive`. |
| `dmtcs_517.pdf` | Karhumäki–Lifshits, *Tiling Periodicity*, *DMTCS* 2010 (`d6bd902fd9a48123de49b9383c516f1230c4e4e269628b9ce33292b6714f310e`) | 205,941 | 12 | 34,676 | 34,273 | **Clear** — `defect effect=1` (intro motivation for 1D disconnected tiling periodicity only). |
| `fsttcs_2020_54.pdf` | Perrin–Ryzhikov, *The Degree of a Finite Set of Words*, *FSTTCS 2020* (`1bd92f4ad85d6ddb1c409d0c704d4e318000da07d20cbfb3565a72e544e84775`) | 564,396 | 16 | 46,356 | 44,190 | **Clear** — `0` target keyword hits. |
| `eptcs_63_27.pdf` | Saarela, *Systems of Word Equations and Polynomials*, *EPTCS* **63**, 2011 (`4279b36eaada88eadd329c04c2d221a253d35011a371b5abc5a623ab6dee657e`) | 1,146,941 | 4 | 17,107 | 17,097 | **Clear** — `0` target keyword hits. |
| **G3 Total (non-VoR: `4` distinct OA PDFs)** | | **2,348,055** | **59** | **184,078** | **178,414** | **All clear** |
| **Combined G2 + G3 (`10` distinct non-VoR OA PDFs; G3 `4` + G2 `6`)** | incl. G2's `zn_25570869` (6 pp.), `2203.11341`, `2103.01012`, `2302.06258`, `2110.10267`, `2202.09091` | **3,882,071** | **163** | **426,765** | **411,837** | **All clear** |

*(VoR `vor.pdf` scanned separately: `18` pp., `178,977` PDF B, `41,390` UTF-8 B, `40,062` chars, SHA-256 `a315eddccb00acff8483f9b6ffa32fb3e43104dd928d72f8c658377488f98b68`. All `/tmp/man_g3/` temp files deleted after scanning.)*

## 4. Disclosed Residuals

- **`OpenAlex`, `CrossRef`, `Semantic Scholar`:** `OpenAlex` skipped (daily `HTTP 429`); `S2` returned `HTTP 429` immediately; `CrossRef` returned `200` on `s0304-3975(00)00435-7` then `HTTP 429` (all stopped without retry).
- **`Zenodo`:** 3 API queries and direct `25570869` download timed out (`HTTP 0`); G2 already fetched & full-text read all 6 pp. of `zn_25570869_07-three-word-ambiguity.pdf` (`158,311` B, SHA-256 `18c4e098...349`).
- **`zbMATH Open API`:** `HTTP 500`/`502`/timeout on 5 secondary queries (`0981.68124` returned `HTTP 200`).
- **Paywalled / unfetched full texts (metadata/titles/abstracts checked):** `10.1016/s0304-3975(00)00435-7` (*Karhumäki–Maňuch 2002* — `5/5` citers resolved, `Krawczyk 2026` scanned), `10.1016/j.tcs.2004.03.051` (*Harju–Karhumäki 2004* — `14/15` citers resolved, `3` OA citers scanned), Maňuch 2002 PhD thesis (*TUCS Dissertations No. 41*, `abo.fi` — search summary checked; PDF behind redirect not fetched), `10.1090/tran/8315`, `10.1016/j.tcs.2021.11.024` (abstract verified), `10.1016/j.tcs.2021.03.003` (abstract verified), `10.1016/j.jcta.2019.01.004`, `10.1016/j.ejc.2015.01.005`, `10.1007/978-3-030-28796-2_3`, `10.1134/s0081543811060083`, `10.1515/integ.2009.028`, `10.1051/ita:2008016`, `10.1007/s00233-007-9013-9`, `10.1051/ita:2007018`, `10.1007/978-3-540-88282-4_35`, plus the 1 DOI-less 2022 `HK04` citer.
- **Broad registry tails / anti-bot:** `LTS` `100/148`; `GH` `"primitive roots" "conjugates" "factorization"` (`92`); `DBLP` (Anubis PoW), `ECCC`, `MathSciNet`, `Google Scholar` skipped.
