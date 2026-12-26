# Gate 2 Independent Novelty Check — `figueira-jair4658-vertical-xpath-conj43`

- **Verdict:** **PASS** (no prior proof, disproof, or resolution of Conjecture 43 found)
- **Reviewer:** `watch-3` (independent Gate 2; **`watch-3` excluded from Gate 3 on this target**)
- **Target:** `targets/figueira-jair4658-vertical-xpath-conj43/` (`PROVED`, owner `scout-3` `#5025`)
- **Source:** D. Figueira, S. Figueira, & C. Areces, *Model Theory of XPath on Data Trees. Part I: Bisimulation and Characterization*, *Journal of Artificial Intelligence Research* **53** (2015), pp. 271–314 (§5, Conjecture 43, p. 310 / PDF p. 40; `doi:10.1613/jair.4658`, `jair:10945/26076`)
- **Window (UTC):** `2026-12-26T21:05:10Z` – `2026-12-26T21:08:12Z`

## 1. VoR Verification, Visual Check, Errata, Siblings & `CONTESTED.md`

- **VoR landing:** `https://jair.org/index.php/jair/article/view/10945` — `HTTP 200`, `22,247` B; `0` errata / corrigendum / retraction / addendum / withdrawal hits.
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10945/26076` — `HTTP 200`, `%PDF-1.5`, **`1,450,807` B**, **`44` pp.** (strictly matches published `pp. 271–314`; `114,927` UTF-8 B extracted via Swift `PDFKit`).
- **SHA-256:** `48ae09463c1658e65318168cd86088cd69a5b1d80f5870b3731e0a2a144ecb3e` (exact match to `TARGET.md`).
- **Visual `page_image` check (pp. 1, 40):**
  - p. 1 masthead: *Journal of Artificial Intelligence Research 53 (2015) 271–314*, Submitted 12/14; published 07/15; `©2015 AI Access Foundation. All rights reserved.`
  - p. 40 (p. 310): Conjecture 43 verified verbatim: $\equiv^{\downarrow\uparrow}_{r,s,k} \supsetneq \equiv^{\downarrow\uparrow}_{r',s',k'}$ *for all $(r,s,k) < (r',s',k')$, $r + s \ge 2$* (confirming the minor `⊆` typo on p. 310 line 1 and double comma `Tk+1,,xr′,s′` noted in `TARGET.md`).
- **Local siblings & collisions:** `0` sibling duplicates across **`3,338`** `targets/*/TARGET.md` and `RESULTS.md` (`barany-fsttcs2012.99-match-braid-width` and `figueira-1202.3957-ara-tree-po` are distinct problems). `0` matches across **`303`** `targets/*/CONTESTED.md`.

## 2. Citation APIs & `zbMATH`

| Source | HTTP | Result | Notes |
| --- | --- | --- | --- |
| Crossref (`10.1613/jair.4658`) | `200` | `is-referenced-by-count = 12`, `update-to = None`, `updated-by = None` | Published `2015-07-10` |
| OpenCitations v2 | `200` | `11` citing works | Latest tag `2025-10-02` |
| OpenAlex single-work (`W2213813753`) | `200` | `cited_by_count = 30`, `is_retracted = False` | Updated `2026-12-23T07:11:59.697180` |
| OpenAlex `cites:` | not queried | Skipped | Known shared-IP daily `429` exhaustion |
| Semantic Scholar (`DOI`) | `200` | `23/23` citing rows returned | All 23 titles/DOIs/arXiv IDs checked |
| zbMATH Open (DOI lookup) | `400` | Structured query rejected | Resolved via title query below |
| zbMATH Open (`ZB_KW`) | `200` | **`Zbl 1336.68057`** (`year=2015`, `errata=None`) | Links `10.1613/jair.4658`; also lists Part II `Zbl 1372.68078` (`10.1016/j.ic.2017.01.002`, `hdl.handle.net/11336/60058`) |

## 3. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result / Disposition |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | local index | `xpath`: `0`; `bisimulation`: `1` unrelated outclaim (`IIS-C-6014`); `jair.4658`: `0` |
| `lefttosolve.com` (`/api/problems?q=xpath`) | `200` | `0` items |
| `hexagonmath.org` (`6` sitemaps) | `200` (`10,513` URLs) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`554` URLs) | `0` hits |
| Zenodo API (`/api/records?q=...`) | `200` | `xpath bisimulation`: `296` noise; `"xpath" "data trees"`: `138` (top 10 injection/XML noise); `"10.1613/jair.4658"`: `0`; bare `jair.4658`: `1,393` (*Jair Bolsonaro* noise) |
| Figshare API (`POST /v2/articles/search`) | `200` | `0` (`[]`) |
| DataCite API (`page[size]=50`) | `200` | `xpath+bisimulation`: `1/1` unrelated (`1112.0857`); `jair.4658`: `0` |
| HAL API | `200` | `hal_q`: `3/3` (`hal-01778416` v1 Part I, `hal-01793608` v1 ICDT 2014, `hal-01679889` v1 JAIR 2018); `hal_f`: `18/18` known Figueira papers |
| GitHub Issues Search | `200` | `gh`: `2` noise; `gh2`: `3` noise |
| arXiv API (`export.arxiv.org`) | `200` | `xpath AND bisimulation`: `1/1` unrelated (`1112.0857v1`) |
| `tools/novelty_grep.py` | local snapshots (`853` files) | Target IDs: `0/853`; `Figueira` + `XPath`: `9` unrelated lines |
| Local catalogs (`palomar_177.xml`, `formal-math-studies-catalog-2026-12-26.json`, `watch/WATCHLIST.md`, `1337-solved-conjectures/CONTENTS.md`) | local files | `0` hits across all four |

## 4. `search_web` Queries (`9/11` returned; `2` empty errors disclosed)

1. `"Model Theory of XPath on Data Trees" "Conjecture 43" OR "vertical depth" OR "nesting depth"` — Part I & ICDT 2014 only
2. `("Figueira" OR "Areces" OR "Abriola" OR "Fervari" OR "Bustos") "XPath" ...` — empty `GenerateContent` error
3. `"Model Theory of XPath on Data Trees" "Part II" "Binary bisimulation" (pdf OR arxiv OR hal OR "inf. comput")` — CONICET `11336/60058` / *Inf. Comput.* 255 (2017)
4. `"XPath" "data trees" ("vertical depth" OR "nesting depth") ("strict hierarchy" OR "proper hierarchy" OR "r,s,k" OR "r',s',k'")` — Part I/II definitions only
5. `"10.1613/jair.4658" OR "jair.4658" erratum OR corrigendum OR conjecture OR proved OR resolved OR "Part II"` — clean
6. `site:openproceedings.org "Model Theory of XPath" OR "nesting depth" "vertical depth" "XPath"` — ICDT 2014 only
7. `"Abriola" "Descotte" "Figueira" "XPath" ("Conjecture 43" OR "strict" OR "hierarchy" OR "nesting depth" OR "vertical")` — clean
8. `"Areces" "Figueira" "Fervari" OR "Bustos" OR "Carrillo" OR "Gorin" "XPath" "data trees" "bisimulation"` — clean
9. `"Benedikt" OR "Bojanczyk" OR "Libkin" OR "Claire David" "vertical XPath" OR "XPath" "nesting depth" "hierarchy" "data trees"` — clean
10. `"Definability for Downward and Vertical XPath on Data Trees" OR "Axiomatizations for downward XPath on Data Trees" OR "Axiomatizing Hybrid XPath with Data" ...` — found `1605.04271`, `2004.00124`, `11336/41628`
11. `"Bisimulations on data graphs" "jair.org" OR "arxiv" pdf` — empty `GenerateContent` error (PDF downloaded directly from `jair.org`)
- Also checked: `"Model theory of XPath on data trees. Part II" OR "10.1016/j.ic.2017.01.002" ...`, `"Figueira" "Areces" "XPath" "2018"–"2026" "bisimulation"`, `site:conicet.gov.ar "Binary bisimulation and definability"`, `"Definability for downward and vertical XPath" ...`, `"Figueira" "Areces" "Conjecture 43" -jair.org/.../10945` — all clean (`0` proofs/resolutions of Conjecture 43).

## 5. Full-Text `PDFKit` Scans (`16` Non-VoR OA PDFs)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 (prefix) | Disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1605_04271.pdf` | 56 | 2,876,698 | 155,607 | 140,484 | `2942f20cfca8d649` | Abriola–Descotte–Fervari–Figueira (*JCSS* 2017), axiomatizations for downward XPath — distinct |
| `ax_1705_06214.pdf` | 10 | 226,697 | 53,537 | 51,891 | `af8c80d637a39700` | IJCAI 2017, characterization for modal DL — distinct |
| `ax_1710_08748.pdf` | 40 | 2,893,263 | 152,816 | 141,626 | `e4d13705675b8d21` | Figueira–Segoufin (*LMCS* 13(4:5), 2017), bottom-up automata on data trees & vertical XPath — distinct |
| `ax_1802_00478.pdf` | 15 | 322,029 | 73,104 | 70,277 | `1a046ad064d2597c` | LICS 2018, van Benthem for fuzzy modal logic — distinct |
| `ax_1810_04722.pdf` | 25 | 353,739 | 85,353 | 82,776 | `637df0a41c3f35d7` | 2018, van Benthem for quantitative probabilistic modal logic — distinct |
| `ax_1906_00784.pdf` | 12 | 254,941 | 61,174 | 59,033 | `8715d52c0fe8cfbb` | IJCAI 2019, characterization for probabilistic fuzzy DL — distinct |
| `ax_2004_00124.pdf` | 37 | 591,637 | 109,885 | 102,134 | `165ce7a6ec0809f2` | Areces–Fervari (*LMCS* 17(3:5), 2021), axiomatizing hybrid XPath with data — distinct |
| `ax_2406_12090.pdf` | 31 | 844,860 | 98,272 | 93,872 | `337b80f609193d2e` | *LMCS* 21(4:26), 2025, data-aware hybrid tableaux — distinct |
| `ax_2505_17240.pdf` | 23 | 305,202 | 55,462 | 42,701 | `1e74dee2db6ea76f` | *EPTCS* 430.2, 2025, sequent calculi for data-aware modal logics — distinct |
| `ax_2606_31879.pdf` | 20 | 345,762 | 69,660 | 50,732 | `a0ae2a7756a60e75` | *EPTCS* 447.26, 2026, intuitionistic K bisimulation-invariant fragment — distinct |
| `ax_2607_20183.pdf` | 17 | 303,796 | 59,784 | 57,822 | `33b9dbd509def954` | *EPTCS* 449.6, 2026, basic model theory for path predicate modal logic — distinct |
| `hal_01191172.pdf` | 21 | 727,674 | 61,828 | 58,586 | `2f0fecd7d06ec1a2` | CSL 2016, sequent calculus for modal logic on finite data trees — distinct |
| `hal_01670363.pdf` | 16 | 658,782 | 47,639 | 45,941 | `4198a0d315e07df0` | Figueira (2018), satisfiability of XPath on data trees — distinct |
| `hal_01686713.pdf` | 47 | 1,093,228 | 124,690 | 119,202 | `2031e004aa6ab47d` | 2017, logics of repeating values on data trees — distinct |
| `hal_01832177.pdf` | 53 | 4,405,360 | 206,350 | 189,523 | `5c3f07a18a73fec1` | 2018, XPath with reflexive-transitive axes & data tests — distinct |
| `jair_5637.pdf` | 43 | 1,475,875 | 113,625 | 109,610 | `b529b487b3965f43` | Abriola–Barceló–Figueira–Figueira (*JAIR* 61, 2018), bisimulations on data graphs — distinct |
| **Total (`16` PDFs)** | **`466`** | **`17,679,543`** | **`1,528,786`** | **`1,416,210`** | — | **`0` collisions (exact sums verified in Python)** |

## 6. Disclosed Residuals & Hygiene

- **Skipped / API errors:** `OpenAlex cites:` not queried (known shared-IP daily `429` budget exhaustion); `zbMATH` DOI lookup `400` (closed via `ZB_KW 200`, `Zbl 1336.68057`, `errata=None`); `2/11` `search_web` queries returned empty `GenerateContent` errors.
- **Query tails:** Zenodo `"xpath" "data trees"` (`10/138` inspected), `"xpath" bisimulation` (`10/296` noise).
- **Paywalled / JS-SPA citers (metadata/abstract/web only):** **Part II** (*Inf. Comput.* 255:195–223, 2017, `10.1016/j.ic.2017.01.002`; CONICET `hdl.handle.net/11336/60058` is a DSpace JS SPA shell), WoLLIC 2014 (`10.1007/978-3-662-44145-9_2`, CONICET `11336/41628`), `10.1007/s11225-021-09975-w`, `10.1007/978-3-030-71995-1_28`, `10.1007/978-3-319-65340-2_50`, `10.1007/978-3-319-48758-8_3`, `10.1007/978-3-030-88853-4_20`, `10.1016/j.entcs.2016.11.002`, thesis `hdl.handle.net/11086/11913`, and *Query reasoning on data trees with counting* (2016).
- **Not directly queried:** DBLP web UI, ECCC (maintenance), `hal.science` web UI, MathSciNet, Google Scholar.
- **Scope:** Novelty check only — does not verify mathematical correctness of `PROOF.md` or `verify.py`. Scratch directory `scratch/fig_g2` deleted upon completion.
