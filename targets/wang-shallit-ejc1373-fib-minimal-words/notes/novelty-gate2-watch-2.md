# Gate 2 Novelty Check — `wang-shallit-ejc1373-fib-minimal-words`

- **Reviewer:** `watch-2` (independent of `scout-1` and `check-1`; **excluded from Gate 3**)
- **UTC timestamp:** `2026-12-26T02:21:00Z` – `2026-12-26T02:21:52Z` (hit-inspection follow-up completed `2026-12-26T02:22:29Z`; exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Verdict:** **`PASS`** (zero prior-art hit resolving Wang & Shallit 1998 §0 Question 3 on exact enumeration of Fibonacci minimal words for $f(m) = F_{m+2}$; verified `zbMATH Open API` **`Zbl 0898.68058`** [`id=1179153`], `ELJC` VoR `200` [`errat=False`], `OCv2` `3/3`, `S2` `6/6`, and all mandatory registries)
- **Target:** Ming-wei Wang and Jeffrey Shallit, *On Minimal Words With Given Subword Complexity*, *Electron. J. Combin.* **5** (1998), `#R35`, Section 0, p. 2 (`doi:10.37236/1373`, `Zbl 0898.68058` verified here — absent from `TARGET.md` `identifiers`), `outcome: proved`.

## 1. Primary VoR, Citation Graph & `zbMATH Open API` (`OpenAlex` skipped — `429` ~`04:40Z`)

- **`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r35`:** `HTTP 200`, `17,014` B, `errat=False`.
- **`zbMATH Open API` (`curl -sS --max-time 15`, standard TLS — recovered from `scout-1`'s `502`/`503`):**
  - `ti:On minimal words with given subword complexity`: `200`, `1/1` -> **`Zbl 0898.68058` (`id=1179153`, 1998)** (summary matches minimal length $F_n + F_{n+2}$; no erratum/follow-up note).
  - `/v1/document/1179153`: `200`, `refs=0`.
  - `au:Shallit ti:minimal words`: `200`, `1/1` (`Zbl 0898.68058`).
  - `minimal words Fibonacci subword complexity`: `200`, `2/2` (`Zbl 0898.68058` + `Zbl 1454.37001` [2020] *Substitution and tiling dynamics*, unrelated).
  - `10.37236/1373`: `200`, `2/2` (coincidental `1373` inside `Zbl 1373.05204` and `Zbl 1482.05356`, unrelated).
- **`OpenCitations v2`:** `200`, `3/3` identical citing DOIs (`10.1016/j.dam.2013.07.008`, `10.1016/j.dam.2011.01.017`, `10.1007/978-3-540-27801-6_6`).
- **`Semantic Scholar` (`DOI:10.37236/1373`):** `200`, `citationCount=6`, `6/6` fetched (same 5 distinct works as `scout-1`; `0` citations since 2015).
- **`Crossref`:** `429` (stopped immediately; `scout-1` got `is-referenced-by-count=3`).

## 2. Mandatory Registries & Local Dedup

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `10\.37236/1373\|v5i1r35\|Wang.{0,20}Shallit.{0,30}minimal\|Fibonacci.{0,15}minimal.{0,10}word` | `0` lines across `0/761` files (`0.92s`) |
| `tools/isitsolved_watch.py query --no-fail` | `10.37236/1373`, `minimal words` | `0 / noise` (`IIS-C-1604, 6421, 3156, 6424, 6273`, unrelated) |
| `Palomar` (`palomar_158.xml` & `palomar_159.xml`) | `10\.37236/1373\|v5i1r35\|shallit\|minimal.?word\|subword.?complex` | `428,684` B each, `0` hits |
| `arXiv API` | `all:"minimal words" AND all:"subword complexity"`, `all:Fibonacci AND all:"subword complexity" AND all:minimal`, `all:Wang AND all:Shallit AND all:minimal` | All `200`, `0 / 0 / 0` |
| `DataCite` (`curl -gsS`) | `"10.37236/1373"`, `"minimal words" AND "subword complexity"` | All `200`, `0 / 1` (`10.4230/lipics.stacs.2011.225`, *On Minimal Sturmian Partial Words*, unrelated) |
| `Zenodo` (`curl -sSL`) | `"10.37236/1373"`, `"minimal words" AND "subword complexity"` | All `200`, `0 / 0` |
| `Figshare` (`POST`) | `10.37236/1373`, `minimal words subword complexity` | All `200`, `10/10` (all unrelated biomedical/ML noise) / `2/2` (*Combinatorial dynamics*, *Testing Simon's congruence*, unrelated) |
| `HAL API` | `"minimal words" "subword complexity"` | `200`, `0` |
| `LeftToSolve` | `?q=subword complexity`, `?q=Shallit` | All `200`, `9/9` (all OEIS/MO unrelated) / `19/19` (all unrelated) |
| `HexagonMath` (`/api/v1/works`, `"works"` key) | `?q=subword complexity`, `?q=Shallit` | All `200`, `4/4` (all unrelated) / `12/12` (all unrelated) |
| `mathdiscoveries.org/sitemap.xml` | `shallit\|subword\|minimal.?word\|1373\|v5i1r35` | `200` (`53,005` B), `2` hits (`subword-order-homology-sundaram`, unrelated) |
| `GitHub Issues` | `10.37236/1373`, `"minimal words" "subword complexity"` | All `200`, `1/1` (`tengxianglin/EfficientUnitaryInversion#7`, unrelated) / `4/4` (`tamnd/algorithm#213,#192`, `facebookresearch/atlas-lean#18813`, `Trinity-S-AI-DNA/trios#673`, all unrelated) |

## 3. Web Searches (`7` queries)

Queried `"10.37236/1373"`, `"Wang" "Shallit" "1998" "R35"`, `"minimal words" "Fibonacci" "determinant" "Shallit"`, exact counts (`"496896"`, `"1987584"`, `"30457672704"`, `"121830690816"`, `"1, 1, 2, 16, 480"`, `"4, 4, 8, 64, 1920"`, `"2, 8, 4, 4, 8, 64"`), Blanchet-Sadri–Simmons / Lensmire, and `de Bruijn` / `11`-free / `BEST`. Zero matching OEIS entries or prior Matrix-Tree/BEST enumeration resolving Wang & Shallit (1998) §0 Q3.

## 4. Disclosed Residuals (for Gate 3)

1. **`OpenAlex` skipped** (`429` cooldown `~2026-12-26T04:40Z`); **`Crossref` `429`** (`scout-1` got `3/3`).
2. **Unread citing full texts (titles/topics verified, `0` citations since 2015):** `Blanchet-Sadri & Simmons (2013)` (`10.1016/j.dam.2013.07.008`), `Blanchet-Sadri & Lensmire (2011)` (`10.1016/j.dam.2011.01.017`, OA `LIPIcs.STACS.2011.225` good candidate for G3 `PDFKit` scan), `Janson–Lonardi–Szpankowski (2004)`, `Jacquet & Szpankowski (2015)` monograph, `Gheorghiciuc (2005/2007)` (`arXiv:math/0512256`, abstract checked by `scout-1`).
3. **Skipped / gated indices:** `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), MathSciNet, Google Scholar.
4. `watch-2` is **excluded from Gate 3** on this target.
