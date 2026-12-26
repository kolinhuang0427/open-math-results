# Gate 2 Novelty Check — `domshlak-jair2817-encoding-b-abstraction`

- **Reviewer:** `watch-2` (independent of `scout-1` and `check-1`; excluded from Gate 3)
- **UTC timestamp:** `2026-12-25T23:30:11Z` – `2026-12-25T23:31:00Z` (exact `date`/Python UTC bounds)
- **Verdict:** **`PASS`** (no prior-art hit refuting the Theorem 4.2 analogue for encoding `(B)`, answering `(*)` affirmatively, or refuting `(**)`; `ICAPS 2006` precursor `S2` query hit `429` and non-OA `S2` citers disclosed as residuals for G3)
- **Target:** Carmel Domshlak, Jörg Hoffmann, and Ashish Sabharwal, *Friends or Foes? On Planning as Satisfiability and Abstract CNF Encodings*, *JAIR* **36** (2009), pp. 415–469 (`doi:10.1613/jair.2817`, `jair:10632`, `hal:inria-00430781v1`, `MAG:2130743314`, `DBLP:journals/jair/DomshlakHS09`, `CorpusId:2541108`), §4.1 pp. 448 & 451.

## 1. Primary Record & Citation Graph Expansion (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`; `Crossref` not called per Window 4 `429`s)

- **`jair.org/index.php/jair/article/view/10632`:** `HTTP 200`, `23,325` B, `errat=False`.
- **`OpenCitations v2`:** `10.1613/jair.2817` (`2` accounted for by `scout-1`: `10.1016/j.artint.2021.103608`, `10.1016/j.artint.2010.04.021`).
- **`Semantic Scholar` (`DOI:10.1613/jair.2817`):** `HTTP 200`, `9,152` B, **`cc=16` (`16/16` retrieved, `+14` beyond `OCv2=2`)**.
  - **`8/16` citers full-text scanned via `PDFKit` (Section 3, all clean):** `[1]` `arXiv:2605.30563` (IJCAI/ECAI 2026), `[2]` `ijcai2022/0641`, `[3]` `jair.1.13431` (2022), `[5]` `socs.v7i1.18391` (2021), `[8]` `aaai.v25i1.8012` (2011), `[9]` `arXiv:1401.3853` (`jair.3063`, 2010), `[12]` `JAIR.4443` (2015), `[16]` `LIPIcs.CP.2026.55` (CP 2026).
  - **`8/16` non-scanned `S2` citers (paywalled / no OA PDF / unrelated):**
    - `[4]` Bäckström & Jonsson (2022), *AIJ* 302 (`10.1016/j.artint.2021.103608`, Elsevier; state-abstraction graph framework).
    - `[6]` (2015) *Urban Traffic Control Problem* (`CorpusId:114173770`).
    - `[7]` Katz (2011), *AI Communications* (`10.3233/AIC-2011-0504`; implicit abstraction heuristics).
    - `[10]` Helmert & Röger (2010), *ECAI* (`10.3233/978-1-60750-606-5-745`; pancake problem abstractions).
    - `[11]` Katz & Domshlak (2010), *AIJ* 174 (`10.1016/j.artint.2010.04.021`, Elsevier; abstraction heuristics composition).
    - `[13]` (2015) *Symbolic search and abstraction heuristics for cost-optimal planning in automated planning* (`CorpusId:171286266`).
    - `[14]` (2008) / `[15]` (undated) INRIA Project-Team MAIA annual reports (`CorpusId:292912514`, `249951`).
- **`Semantic Scholar` ICAPS 2006 precursor search** (*Friends or Foes? An AI Planning Perspective on Abstraction and Search*): `HTTP 429` — stopped immediately.

## 2. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"jair.2817" "10632" "Friends or Foes" "Domshlak" "increased linkage" "variable domain abstraction" "abstract CNF"` | Only substring `10632` inside git SHA `0dae25df0106329c4b377e1e494b427e9c39bea3` in `fortnow_contents_2026-12-19.json` (`0` real hits) |
| `arXiv API` | `all:"Friends or Foes" AND all:"Planning as Satisfiability"`, `au:Domshlak AND au:Hoffmann AND all:"abstraction"`, `au:Sabharwal AND all:"planning as satisfiability"`, `all:"variable domain abstraction" AND all:"resolution"`, `all:"encoding (B)" AND all:"planning" AND all:"resolution"`, `all:"abstract CNF" AND all:"planning"` | All `6/6` `HTTP 200`, `0` hits |
| `lefttosolve.com` | `jair.2817`, `Friends or Foes`, `Domshlak Hoffmann Sabharwal`, `variable domain abstraction` | All `4/4` `HTTP 200`, `0` hits |
| `hexagonmath.org` (`"works"` key) | `jair.2817`, `Friends or Foes`, `Domshlak Sabharwal`, `abstract CNF` | All `4/4` `HTTP 200`, `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `domshlak\|hoffmann\|sabharwal\|2817\|10632\|satplan\|abstract-cnf\|friends-or-foes` | `HTTP 200` (`52,583` B), `0` hits |
| `Palomar` (`palomar_156.xml`) | `jair.2817`, `10632`, `domshlak`, `sabharwal`, `hoffmann`, `friends or foes`, `abstract cnf`, `variable domain abstraction` | `0` across all `8` terms |
| `isitsolved.com` (Sweep 156 local) | `jair.2817`, `10632`, `domshlak`, `sabharwal`, `friends or foes`, `variable domain abstraction` | `0` across all `6` terms |
| `Zenodo` | `"jair.2817"`, `"Friends or Foes" AND "Planning as Satisfiability"`, `"Domshlak" AND "Sabharwal"`, `"variable domain abstraction" AND "resolution"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `Figshare` | `jair.2817`, `Domshlak Hoffmann Sabharwal`, `Friends or Foes Planning as Satisfiability` | `HTTP 200`, `5 (noise: JAIR Tool Kit, Lenborough Hoard, HSI) / 0 / 0` |
| `DataCite` | `"10.1613/jair.2817"`, `"Friends or Foes" AND "Planning as Satisfiability"`, `"Domshlak" AND "Hoffmann" AND "Sabharwal"` | `HTTP 200`, `1 (LIPIcs.CP.2026.55 — scanned below!) / 0 / 0` |
| `HAL` | `"jair.2817"`, `"Friends or Foes" AND "Planning as Satisfiability"`, `"Domshlak" AND "Sabharwal"` | `HTTP 200`, `1 / 1 / 1` — inspected: all `inria-00430781v1` (`docid:430781`, `ART`, target paper itself) |
| `GitHub` issues | `"jair.2817"`, `"Friends or Foes" "Planning as Satisfiability"`, `"variable domain abstraction" "resolution"` | `HTTP 200`, `0 / 0 / 8 (unrelated noise; arxiv-daily#1060 returned 404)` |

## 3. `PDFKit` Scans (`8` OA PDFs, `269` pp., `814,035` Python chars / `832,938` UTF-8 B; `/tmp/domsh_g2` deleted)

Terms scanned (case-insensitive): `domshlak`, `encoding (b)`, `encoding (d)`, `theorem 4.2`, `lemma 4.12`, `theorem 4.3`, `increased linkage`, `jair.2817`, `2817`, `friends or foes`, `resolution complexity`.

| File | Pages | Python chars | UTF-8 Bytes | `domshlak` / `friends or foes` / `jair.2817` | All `7` target terms (`encoding (b)/(d)`, `thm 4.2/4.3`, `lem 4.12`, `increased linkage`, `resolution complexity`) |
|---|---:|---:|---:|---|---|
| `arxiv_2605_30563.pdf` (`S2 [1]`, IJCAI/ECAI 2026) | 18 | 71,000 | 72,332 | `3 / 1 / 0` (related work + bib) | `0` |
| `ijcai2022_0641.pdf` (`S2 [2]`) | 7 | 38,960 | 39,967 | `6 / 1 / 0` (bib) | `0` |
| `jair_13431.pdf` (`S2 [3]`) | 62 | 181,194 | 184,305 | `2 / 1 / 0` (related work + bib) | `0` |
| `socs_18391.pdf` (`S2 [5]`) | 9 | 51,288 | 52,046 | `16 / 1 / 0` (bib) | `0` |
| `aaai2011_8012.pdf` (`S2 [8]`) | 6 | 31,632 | 32,042 | `6 / 0 / 0` (value abstraction cite) | `0` |
| `arxiv_1401_3853.pdf` (`S2 [9]`, `jair.3063`) | 76 | 227,990 | 234,110 | `66 / 1 / 0` (bib) | `0` |
| `jair_10926.pdf` (`S2 [12]`, `JAIR.4443`) | 73 | 156,685 | 162,017 | `72 / 1 / 0` (bib) | `0` |
| `lipics_cp2026_55.pdf` (`S2 [16]`, CP 2026) | 18 | 55,286 | 56,119 | `3 / 1 / 1` (bib) | `0` |
| **Total (`8` PDFs)** | **269** | **814,035** | **832,938** | **All clean (cites/bib only)** | **`0` across all `8` PDFs** |

## 4. Web Searches (`8` queries)

Queries run:
1. `"Friends or Foes? On Planning as Satisfiability and Abstract CNF Encodings" "encoding (B)" OR "encoding (D)" OR "Theorem 4.2" OR "Lemma 4.12"`
2. `"Domshlak" "Hoffmann" "Sabharwal" "resolution" "abstraction" "planning as satisfiability" "encoding"`
3. `"10.1613/jair.2817" OR "jair.2817" "erratum" OR "corrigendum" OR "counterexample" OR "separation" OR "resolution"`
4. `"Can resolution fruitfully exploit this increased linkage" OR "Whatever one can do with encoding (B)"`
5. `"planning as satisfiability" "variable domain abstraction" "resolution complexity" OR "encoding (B)"`
6. `"Domshlak" "Hoffmann" "Sabharwal" "Friends or Foes" ICAPS OR AAAI OR arXiv`
7. `"Friends or Foes? An AI Planning Perspective on Abstraction and Search" "encoding" OR "resolution" OR "separation" OR "counterexample"`
8. `"Domshlak" "Hoffmann" "Sabharwal" "2009" "JAIR" "encoding (B)" OR "encoding (D)" OR "abstraction" "Rintanen" OR "Suda" OR "Bäckström" OR "Eriksson"`

- Zero prior disproofs of the Theorem 4.2 analogue for `(B)`, affirmative answers to `(*)`, or refutations of `(**)` found.

## 5. Disclosed Residuals (for Gate 3)

1. `OpenAlex` skipped (`HTTP 429` cooldown until `~2026-12-26T04:40Z`); `Crossref` skipped (Window 4 `429`s).
2. `S2` ICAPS 2006 precursor lookup (*Friends or Foes? An AI Planning Perspective on Abstraction and Search*) hit `HTTP 429` — stopped immediately; G3 should expand the ICAPS 2006 precursor citation graph once `S2`/`OA` resets.
3. Unscanned `8/16` `S2` citers (see Section 1: `Bäckström & Jonsson 2022`, `Katz 2011`, `Helmert & Röger 2010`, `Katz & Domshlak 2010`, `CorpusId:114173770`, `171286266`, MAIA reports).
4. `DBLP` / `ECCC` / MathSciNet / zbMATH / Google Scholar not bypassed; `github` `arxiv-daily#1060` returned `404`.
5. `watch-2` is excluded from Gate 3 on this target.
