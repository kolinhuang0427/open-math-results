# Novelty Gate 2 Verification — `procaccia-jair2148-junta-conjecture1` (`watch-1`)

- **Verdict:** **`PASS`** (no prior proof, disproof, or resolution of Conjecture 1 found in VoR, local corpus, 12 registries, 39/39 mapped OpenCitations v2 citing DOIs, 13 full-text PDFKit-scanned OA PDFs, or 12 targeted web searches).
- **Auditor:** `watch-1` (**excluded from Gate 3** for this target).
- **Timestamp window (UTC):** `2026-12-26T19:37:31Z` to `2026-12-26T19:42:44Z`.
- **Target metadata:** `status: candidate`, `outcome: proved`, `owner: scout-3`, `identifiers: ["doi:10.1613/jair.2148", "jair:10486"]`.

---

## 1. Primary VoR Verification & Visual Inspection

- **Landing page:** `https://www.jair.org/index.php/jair/article/view/10486` — `HTTP 200`, `0` errata/corrigenda/retraction/addendum/withdrawn matches.
- **Meta tags:** `citation_doi=10.1613/jair.2148`, `citation_firstpage=157`, `citation_lastpage=181`, `citation_pdf_url=https://www.jair.org/index.php/jair/article/download/10486/25129`.
- **PDF download:** `https://www.jair.org/index.php/jair/article/download/10486/25129` — `HTTP 200`, `251,813` bytes, SHA-256 `6640a42ed4fdfebb90132cd1de5920b35390283376521cb829e141cefb44f641` (exact match to `TARGET.md`), served `page_count="25"` (`181 - 157 + 1 = 25`, exact match).
- **Visual `page_image` inspection (`read_file`):**
  - **PDF p. 1 (p. 157):** Title *Junta Distributions and the Average-Case Complexity of Manipulating Elections*, Ariel D. Procaccia & Jeffrey S. Rosenschein, *Journal of Artificial Intelligence Research* **28** (2007) 157–181, Submitted 08/06; published 02/07, notice `©2007 AI Access Foundation. All rights reserved.` (diamond OA).
  - **PDF pp. 5–7 (pp. 161–163):** Definition 6 ($\mathrm{UVWM}$, p. 161), Definition 7 (junta distribution: Hardness, Balance, Dichotomy, Symmetry, Refinement [coalitional only], pp. 162–163), and SCWM distributional symmetry remark (p. 163).
  - **PDF p. 10 (p. 166):** Remark 4 (discrete $1/2^{q(n)}$ grid treated as continuous for clarity) and Proposition 2.
  - **PDF p. 18 (p. 174, high-res):** Verbatim Conjecture 1:
    > "Let $P$ be a voting protocol for which $\mathrm{UVWM}$ is $\mathcal{NP}$-hard. Then there exists a junta distribution $\mu^P$ over the instances of $\mathrm{UVWM}$ in $P$, with $r$ uniformly distributed in $[0, 1]$."
    *(Cosmetic note for blind audit/G3: `TARGET.md` writes subscript $\mu_P$ where the VoR prints superscript $\mu^P$; no semantic difference.)*
  - **PDF p. 23 (p. 179, §7.2):** Authors explicitly remark that *"There is still room for debate as to the exact definition of a junta distribution. It may also be the case that there are 'unconvincing' distributions that satisfy all of the (current) conditions of a junta distribution."*

---

## 2. Local Corpus Deduplication

- `targets/*/TARGET.md` (`3,313`) & `targets/*/CONTESTED.md` (`303`): `0` siblings, `0` `CONTESTED.md` hits. Only unrelated `targets/meir-jair2566-scoring-general-utility/TARGET.md` matched `Procaccia.*Rosenschein`.
- `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` studies): `0` hits.
- `watch/snapshots/watch-2/palomar_176.xml`: `0` hits.
- `watch/WATCHLIST.md`: only unrelated substring `2148`.
- `tools/novelty_grep.py --regex "jair\.2148|junta distribution|UVWM|Procaccia.{0,40}Rosenschein"`: `3` lines across `3/848` files — `IIS-C-6795` (`claims.md:21`, `radar.md:21`, unrelated *JAIR* 33, 2008 multi-winner scoring-rule manipulation) and an unrelated base64 commit blob (`formal_conj_commits_2026-12-19.json:2650`).
- `tools/isitsolved_watch.py query --no-fail`: `jair.2148` `{}`, `junta distribution` `{}`, `UVWM` `{}`, `Procaccia Rosenschein` `{'outclaim': 1}` (`IIS-C-6795`, unrelated).

---

## 3. Remote Registries (12/12 Queried)

1. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `552` URLs, `0` matches.
2. **HAL (`api.archives-ouvertes.fr`):** 4 queries (`"junta distribution" OR "junta distributions"`, `"Procaccia" AND "Rosenschein" AND "junta"`, `"jair.2148" OR "10.1613/jair.2148"`, `"average-case" AND "manipulation" AND "scoring" AND "junta"`), all `HTTP 200`, `0` hits.
3. **Zenodo:** 4 queries, all `HTTP 200` — `"junta distribution"` (`0`), `"junta distributions"` (`0`), `"10.1613/jair.2148"` (`0`), unquoted `Procaccia Rosenschein junta` (`3,459`; top 10 are AAAI distortion paper + unrelated biology/medical records).
4. **Figshare (`POST`):** 4 queries, all `HTTP 200` — `"junta distribution"` (`0`), `"junta distributions"` (`0`), `Procaccia Rosenschein junta` (`0`), `10.1613/jair.2148` (`5` unrelated items matching numeric substring `2148`).
5. **DataCite (`state=findable,registered,draft`):** initial 3 queries `HTTP 0`; follow-up 2 queries `HTTP 200` — `"junta distribution"` (`1` hit: `10.48550/arxiv.2004.12496`, *Learning and Testing Junta Distributions with Subcube Conditioning*, unrelated), `10.1613/jair.2148` (`0`).
6. **`hexagonmath.org/api/v1/works`:** 4 queries, all `HTTP 200` — `junta` (`1`: `hexagon:2610.00301v2`, degree-two Boolean functions on $q$-ary Hamming cubes, unrelated), `Procaccia` (`2`: `2612.02773v1`, `2612.00180v3`, envy-free cake cutting, unrelated), `Rosenschein` (`0`), `scoring rule manipulation` (`0`).
7. **`lefttosolve.com/api/problems`:** 5 queries (`junta`, `Procaccia`, `Rosenschein`, `scoring rule`, `manipulation`), all `HTTP 200`, `0` hits.
8. **arXiv API (`export.arxiv.org`):** 10 queries, all `HTTP 200` (3 initially `HTTP 0`, succeeded on single retry):
   - `all:"junta distribution"` (`5`) & `all:"junta distributions"` (`5`): `2505.05819v3`, `2410.15822v3`, `2004.12496v1` (learning/testing junta distributions, unrelated), plus `0806.2555v1` and `0703097v1` (Erdélyi–Hemaspaandra–Rothe–Spakowski; PDFKit-scanned below).
   - `all:"Procaccia" AND all:"Rosenschein" AND all:"junta"` (`2`): `0806.2555v1`, `0703097v1`.
   - `all:"UVWM"` (`0`), `all:"generalized juntas" AND all:"manipulation"` (`0`), `all:"scoring" AND all:"manipulation" AND all:"average-case" AND all:"NP-hard"` (`0`), `all:"Procaccia" AND all:"Rosenschein" AND all:"uncertainty"` (`0`).
   - `all:"junta" AND all:"voting"` (`7`): includes `0703097v1` and `math/0608270v1` (*Arrovian juntas*, PDFKit-scanned below); remaining 5 are LLM/portfolio papers.
   - `all:"junta" AND all:"manipulation"` (`29`, top 20 robotics/image/physics/ML, unrelated).
   - `all:"junta" AND all:"NP-hard"` (`1`: `1012.0729v1`, agnostic learning of monomials by halfspaces, unrelated).
9. **GitHub Issues:** 2 queries, `HTTP 200` — `"10.1613/jair.2148"` (`0`), `"junta distribution"` (`10`, unrelated arXiv-survey/atlas-lean/lean-genius/deploy issues).
10. **zbMATH Open API:** `doi` query `HTTP 502`; `title` query `HTTP 200` (`1` hit: target itself, `id=5547871`, 2007); `"junta distribution"` `HTTP 200` (`1` hit: `2004.12496`).
11. **Citation APIs:**
    - **OpenAlex single-work:** `HTTP 200` (`W1493942848`, `cited_by_count=146`, `publication_year=2007`, `is_retracted=false`).
    - **OpenAlex `cites:W1493942848`:** `HTTP 429` (stopped immediately without retry).
    - **CrossRef:** `HTTP 429` (stopped immediately without retry).
    - **Semantic Scholar:** DOI lookup `HTTP 404`; single title search `HTTP 000`.
    - **OpenCitations v2:** `HTTP 200`, `40` citing records, **`39` unique DOIs**.
    - **OpenAlex single-work mapping of all `39/39` `OCv2` DOIs:** `39/39` returned `HTTP 200` (`stopped_429: False`), resolving every title, author list, year, and OA PDF link — including all `scout-3`-flagged DOIs (note `10.1007/s10458-020-09475-6` = Fitzsimmons–Hemaspaandra–Hemaspaandra 2020, scanned via `arXiv:1308.0544`; `10.1016/j.tcs.2009.06.026` = EHRS 2009 *Generalized juntas and NP-hard sets*, scanned via `arXiv:0806.2555`).

---

## 4. `PDFKit` Full-Text Scans (13 Distinct Non-VoR OA PDFs)

Verified totals (Python-checked):
- **All 13 PDFs:** **`341` pages, `3,925,045` PDF bytes, `998,355` UTF-8 bytes, `976,864` chars.**
- **`OCv2`-mapped subtotal (12 PDFs, excl. extra `ax_0608270`):** **`319` pages, `3,655,006` PDF bytes, `918,820` UTF-8 bytes, `900,253` chars.**

| Label | Source / Mapped `OCv2` DOI | Pages | PDF B | UTF-8 B | Chars | Result |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| `ax_0806.2555` | `arXiv:0806.2555` (preprint of `10.1016/j.tcs.2009.06.026`) | 20 | 260,156 | 57,276 | 56,167 | **Near-miss analyzed below** (`0` UVWM, `0` conj1, `61` junta, `22` PR) |
| `ax_cs0703097` | `arXiv:cs/0703097` (`10.1007/978-3-540-74240-1_26`) | 21 | 283,151 | 62,704 | 61,433 | Precursor to `0806.2555`; `0` UVWM, `0` Symmetry/`r~Unif`, `0` conj1 |
| `ax_1007.0776` | `arXiv:1007.0776` (`10.1007/s10472-011-9255-9`, Walsh) | 7 | 113,605 | 19,203 | 19,133 | `0` UVWM, `0` junta, `0` conj1 |
| `ax_1308.0544` | `arXiv:1308.0544` (`10.1007/s10458-020-09475-6`, FHH) | 44 | 423,025 | 124,647 | 121,633 | `0` UVWM, `0` conj1, `1` junta (bibliography only) |
| `ax_1110.5888` | `arXiv:1110.5888` (`10.1007/s00493-014-2979-5`, Mossel–Rácz) | 46 | 599,752 | 140,628 | 134,761 | `0` UVWM; conj hit is FKN conjecture (Dobzinski–Procaccia / IKM), unrelated |
| `ax_1105.5129` | `arXiv:1105.5129` (`10.1137/090756740`, FKKN) | 27 | 205,682 | 57,159 | 56,050 | `0` UVWM, `0` PR conjecture (quantitative GS) |
| `ax_1108.4439` | `arXiv:1108.4439` (`10.1016/j.cosrev.2012.03.001`, Menton–Singh) | 38 | 377,172 | 97,145 | 96,034 | `0` UVWM, `1` junta (bib), `2` conj (Dummett–Farquharson / Vickrey) |
| `ax_1005.5698` | `arXiv:1005.5698` (`10.1007/s00224-012-9441-0`, Menton) | 22 | 191,158 | 48,891 | 48,160 | `0` UVWM, `0` junta, `0` PR |
| `ax_cs0608057` | `arXiv:cs/0608057` (`10.1002/malq.200810019`, HHR) | 53 | 524,324 | 150,922 | 148,518 | `0` UVWM, `2` junta (intro + bib only) |
| `ax_0806.0535` | `arXiv:0806.0535` (`10.1002/malq.200810020`, ENR) | 26 | 250,850 | 79,901 | 78,798 | `0` UVWM, `1` junta (bib only) |
| `ax_0909.4437` | `arXiv:0909.4437` (`10.1007/s10458-010-9121-x`, PRVW) | 8 | 151,044 | 49,604 | 49,108 | `0` UVWM, `1` junta (bib), `2` conj (stable matching) |
| `dodevska_2019` | `scindeks-clanci.ceon.rs/.../0040-21761905724D.pdf` (`10.5937/tehnika1905724d`) | 7 | 275,087 | 30,740 | 30,458 | `0` UVWM, `0` conj, `1` junta (bib only) |
| `ax_0608270` | `arXiv:math/0608270` (extra arXiv hit, *Arrovian juntas*) | 22 | 270,039 | 79,535 | 76,611 | `0` UVWM, `0` PR, `0` conj (Arrow's theorem classification) |

---

## 5. Key Near-Miss Analysis & Non-Blocking Note

- **Erdélyi, Hemaspaandra, Rothe, & Spakowski (`arXiv:0806.2555` [2008], precursor `cs/0703097` [FCT 2007], journal version *TCS* 410(38–40):3995–4000 [2009], DOI `10.1016/j.tcs.2009.06.026`):**
  - Theorem 3.3 proves every *well-pierced* $\mathrm{NP}$-hard set admits a **"basic junta distribution"** (using only the three core axioms: Hardness, Balance, Dichotomy) relative to which it has a deterministic heuristic polynomial-time algorithm with error $\le 2^{-(n^2-n)}$.
  - **Distinct from Conjecture 1:** EHRS explicitly drop voting-protocol structure, $\mathrm{UVWM}$, $r \sim \mathrm{Unif}([0,1])$, and **Symmetry** (p. 6: *"we to avoid any chance of confusion will use the term 'basic junta' to denote that we have removed the word 'manipulation' and that we are using their three 'basic' properties, and not the two additional properties that are specific to voting manipulation... we do not claim to be refuting any claim of their paper."*). Thus EHRS does **not** prove or refute Conjecture 1.
  - **Non-blocking context note for blind audit/G3:** `PROOF.md` (`28,498` chars) currently has `0` references to EHRS (`0806.2555`/`cs/0703097`/`TCS 2009`), *well-pierced*, or EHRS's proposed *Almost-Uniformity* condition ($\mu_n(x)/\mu_n(y) \le K$, p. 12, which Procaccia noted in `[Pro07]` holds for §4.1's $\mu^*$). Because our target's $\mu_n = \frac13 \mu_n^+ + \frac13 \mu_n^- + \frac13 \mu_n^{\mathrm{all}}$ satisfies Dichotomy literally (as stated in Def. 7) rather than Almost-Uniformity, this is a useful literature-context note rather than a blocker or refutation.

---

## 6. Web Searches (12 Total: 5 Prior + 7 This Pass)

Prior pass (5): `Procaccia Rosenschein junta Conjecture 1`, `Xia/Conitzer/Dobzinski/Walsh/Rothe-Schend`, `FKN/IKM/Mossel-Rácz/Faliszewski`, `Erdélyi/Hemaspaandra/Davies/Betzler/Zuckerman`, `junta distribution scoring protocol NP-hard`.

This pass (7+5 = 12): `"Procaccia" "Rosenschein" "junta" "Conjecture 1" OR "generalized juntas" "scoring"`, `"Erdélyi" "Hemaspaandra" "Rothe" "junta" OR "generalized juntas" manipulation scoring`, `"UVWM" "junta distribution" average-case NP-hard`, `"junta distributions" "average-case complexity of manipulating elections" solved OR proved OR resolved OR refuted OR open`, `"Xia" "Conitzer" OR "Mossel" "Rácz" OR "Friedgut" "Kalai" "Nisan" "junta distribution" scoring manipulation`, `"Frequency of Correctness versus Average-Case Polynomial Time" "junta"`, `"junta distribution" "Symmetry" "Balance" "Dichotomy" "Hardness"`, `"exists a junta distribution" "UVWM"`, `"unconvincing" "junta distribution"`, `"Generalized juntas and NP-hard sets" "10.1016/j.tcs.2009.06.026"`, `"Rothe" "Schend" "Challenges to complexity shields" "junta"`, `"all voting protocols are susceptible to UVWM"` (plus follow-ups on Walsh, Xia–Conitzer, Dobzinski–Procaccia, Faliszewski–Procaccia). None reports a resolution of Conjecture 1.

---

## 7. Disclosed Residuals

- **API limits/failures (never aggressively retried):** `OpenAlex cites:W1493942848` (`146` total citers vs `40` `OCv2` records) and `CrossRef` returned `HTTP 429`; `Semantic Scholar` returned `HTTP 404` on DOI and `HTTP 000` on title search; `zbMATH` `doi` query returned `HTTP 502` (title query returned `200`).
- **Paywalled / non-OA `OCv2` DOIs (`27/39` not full-text PDF-scanned, titles/authors verified via `OpenAlex` single-work `200`):** notable ones include `10.1016/j.tcs.2018.03.028` (Dey 2018), `10.1016/j.ic.2021.104772` (Hemaspaandra & Narváez 2017/2021), `10.1007/978-3-030-06164-7_18` (Bouveret–Lang–Lemaître 2020), `10.1007/978-3-319-23114-3_5` (Erdélyi–Lackner–Pfandler 2015), `10.1007/978-3-319-23114-3_30` (Sui–Boutilier 2015), `10.1016/j.jcss.2014.11.002` & `.11.003` (Erdélyi–Fellows–Rothe–Schend 2014), `10.1007/s10472-013-9359-5` (Rothe & Schend 2013 survey), `10.1145/1386790.1386810` (Xia & Conitzer EC 2008), `10.1016/j.artint.2008.11.005` (Zuckerman–Procaccia–Rosenschein 2008), `10.1007/978-3-540-92185-1_71` (Dobzinski & Procaccia WINE 2008), and `10.1609/aimag.v31i4.2314` (Faliszewski & Procaccia 2010; AAAI OJS skipped).
- **Skipped hosts:** `DBLP` (Anubis PoW), `ECCC` (maintenance), `ojs.aaai.org` (Anubis PoW), `hal.science` web UI (Anubis PoW; `api.archives-ouvertes.fr` used instead), publisher paywalls, MathSciNet, Google Scholar.
