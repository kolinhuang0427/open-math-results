# Gate 3 Novelty Audit — `klein-1504.02627-delay-iouniform-conj`

- **Reviewer:** `watch-1` (strictly independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and Pro audit `audit-5`)
- **UTC timestamp:** `2026-12-25T10:32Z`
- **Verdict:** **PASS** (closed Gate 2's `OpenAlex`, `S2`, `DataCite`, & blank `OCv2` 2025 residuals: `OA LIPIcs W2963179057 9/9` of `11`, `OA arXiv W2162533145 6/6`, **`S2 DOI 17/17`**, `OCv2 6/6`; identified & `PDFKit`-scanned the blank 2025 `OCv2` record `arXiv:2506.10192` [204 pp. thesis] plus 4 additional OA PDFs [137 pp.] = **341 pp. newly scanned clean**, plus `HAL` abstract for `tel-04959292`; `mathdiscoveries.org/sitemap.xml` `0/520`; `0` prior resolutions of *CSL 2015* Conjecture 15)

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py "1504.02627" "CSL.2015.519" "klein" "delay" "iouniform" "io-uniform"`:** `100` truncated lines across `71/298` files (`0.20s`), all unrelated (physics Klein–Gordon, deciphering/spiking/integer/Airy delays, Collatz, `Sloan–Takata–Turán`).
- **`tools/isitsolved_watch.py`:** `1504.02627` `{}`, `CSL.2015.519` `{}`, `iouniform` `{}`, `delay transducer` `{}`.
- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `520` URLs scanned, **`0` hits** (`klein|zimmermann|delay|1504.02627|iouniform|omnipotent`).
- **`lefttosolve.com` (`q=delay+games`, `solvedAsOf: 2026-12-25T10:26:04.316Z`, `formal-conjectures@9097e2f90e66`):** HTTP `200`, `total=1` — `arxiv-2605.30886` (*Near-Optimal Mixed Strategy for Zero-Sum Linear-Quadratic Differential Games*, unrelated).
- **`hexagonmath.org`:** `q=1504.02627` HTTP `200`, **`0`**; `q=delay+games` HTTP `200`, **`0`**.
- **`hal` (`api.archives-ouvertes.fr`):** HTTP `200`, **`numFound=0`**.
- **`datacite` (`"1504.02627" OR "CSL.2015.519" OR "i.o.-uniform"`):** HTTP `200`, `total=1` — `arXiv:2611.40728` (random walks, unrelated).
- **`figshare`:** HTTP `200`, **`count=0`**.
- **`GitHub`:** repos HTTP `200`, `total=3` (unrelated); issues HTTP `200`, `total=4` (unrelated: `rule30-prize`, `atlas-lean`, `conan-center-index`).
- **`zenodo`:** exact `"1504.02627" OR "CSL.2015.519" OR "i.o.-uniform"` HTTP `200`, **`total=0`** (broad query with `"omnipotent strategy" "delay"` returned `22,410` noise hits).

## 2. Citation Graph Closure (`OpenAlex`, `S2 17/17`, `OCv2 6/6`)

Gate 2 (`watch-2`) had hit `OA 429`, `S2 429`, `DataCite` timeout, and 2 blank `OCv2` records. Gate 3 **closed all three graphs**:

- **`OpenAlex` LIPIcs (`10.4230/LIPIcs.CSL.2015.519` → `W2963179057`):** HTTP `200`, `cited_by_count=11`, **`9/9` returned**.
- **`OpenAlex` arXiv (`10.48550/arXiv.1504.02627` → `W2162533145`):** HTTP `200`, `cited_by_count=6`, **`6/6` returned**.
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.CSL.2015.519`):** HTTP `200`, **`17/17` returned**.
- **`OpenCitations v2` (`10.4230/lipics.csl.2015.519`):** HTTP `200`, **`6/6` returned** — including the `2025` record **`arXiv:2506.10192`** (Filip Cano Córdoba PhD thesis, scanned in full below!) and `2019` `arXiv:1704.08887` (scanned clean in G2).
- **`arXiv API` (`all:"i.o.-uniform" OR all:"1504.02627" OR (au:Zimmermann AND all:"delay games")`):** HTTP `200`, `12` entries — all previously checked in G1/G2 (`1412.3978` also `PDFKit`-scanned below).

### Newly `PDFKit`-Scanned Full Texts (5 PDFs = **341 pp.**, **948,018 ch**)

Regex: `i\.o\.-?uniform|i\.o\.t\.|omnipotent|conjecture 15|conjecture 1\b|gamma\(skip|1504\.02627|csl\.2015\.519|lexicograph|skip\(` (plus follow-up `zimmermann|klein|delay game|lookahead` on `2506.10192` & `fsttcs22_31`).

1. **`arXiv:2506.10192v2` (2025, Filip Cano Córdoba PhD thesis, *Towards Responsible AI: Advances in Safety, Fairness, and Accountability of Autonomous Systems*, Graz, `12,571,960 B`, `204 pp.`, `476,095 ch`):** `1` hit (bib-only `CSL.2015.519`). In-text check (`18` hits) confirms explicit contrast: input-data delay, NOT Zimmermann et al. lookahead games. **CLEARED.**
2. **`LIPIcs.FSTTCS.2022.31` (Bellier–Pelleau–Sznajder 2022, *Dependency Matrices for Multiplayer Strategic Dependencies*, `912,338 B`, `21 pp.`, `62,826 ch`):** `1` hit (bib-only `1504.02627`). In-text check (`17` hits): fixed-delay example only. **CLEARED.**
3. **`LMCS-12(3:4)2016` (`lmcs.episciences.org/2011/pdf`, *How Much Lookahead is Needed to Win Infinite Games?*, `477,494 B`, `26 pp.`, `84,968 ch`):** `1` hit (unrelated `lexicograph`). **CLEARED.**
4. **`LMCS-15(1:12)2019` (`lmcs.episciences.org/5189/pdf`, *Efficient reduction of nondeterministic automata...*, `1,195,975 B`, `73 pp.`, `204,687 ch`):** **`0` hits**. **CLEARED.**
5. **`arXiv:1412.3978` (*Delay Games with WMSO+U Winning Conditions*, `255,054 B`, `17 pp.`, `48,442 ch`):** **`0` hits**. **CLEARED.**

### Additional Metadata / Abstracts Checked

6. **`tel-04959292v1` (Bellier 2024 PhD thesis, *Strategic reasoning with dependencies*):** retrieved `HAL` JSON API abstract (`Strategy Logic`, hyperteam logics, dependency matrices — orthogonal to delay-game `i.o.t.`/`h.t.`).
7. **`10.1007/s00236-020-00374-7` (ChenFLMZ'21, *Acta Informatica*):** retrieved `1,778`-ch `OpenAlex` abstract (delay-resilient control in positional games; orthogonal to `i.o.t.`/`h.t.`).
8. **Prior G2 `.src`-cleared citers:** `2310.01010` (`EPTCS.390.14`), `2305.19985` (`LMCS-21(1:24)2025`), `2203.03404` (*Weak Muller Conditions Make Delay Games Hard*, also `S2` `247291963`), `1709.03539` (`EPTCS.256.11`), `1704.08887` / `I&C 2020`, `1701.02168` (`LICS'17`), `1602.05045` (*Prompt Delay*), `1509.07495`.

## 3. Web Searches

1. `"What are Strategies in Delay Games" ("i.o.-uniform" OR "i.o.t." OR "Conjecture 15" OR "skip") 2016..2026` — confirms Conjecture 15 statement; no published resolution found.
2. `"Martin Zimmermann" ("habilitation" OR "delay games" survey OR "omnipotent" "i.o.t.") 2016..2026` — traces Zimmermann's work through 2025 (*LMCS* 2025 & `2502.18972`), Saarland habilitation; no resolution of Conjecture 15 found.

## 4. Disclosed Residuals

1. **Unretrieved / paywalled full texts:** `10.1007/s00236-020-00374-7` (*Acta Inform.*'21, 1,778-ch OA abstract read), `10.1007/978-3-030-01090-4_4` (*ATVA*'18, `OA` `ab_len=0`, prelim of *Acta Inform.*'21), `10.1142/9789811278631_0016` (World Scientific chapter; `arXiv:2203.03404` checked in G2), `tel-04959292` full PDF (`HAL` abstract read), `S2` `CorpusId:207783169` (truncated citation snippet), Zimmermann's Saarland habilitation thesis / non-arXiv surveys.
2. **`OpenAlex` LIPIcs `2/11` hidden rows** (`cited_by_count=11`, `cites` returned `9`; `OA arXiv 6/6` + `S2 DOI 17/17` cover the graph).
3. **`Crossref 404`** (G2), **`DBLP`** Anubis PoW & **`ECCC`** skipped, broad `Zenodo` fuzzy query (`22,410`; exact `0`).
