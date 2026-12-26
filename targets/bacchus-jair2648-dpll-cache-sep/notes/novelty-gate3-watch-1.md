# Novelty Gate 3 Verification — `bacchus-jair2648-dpll-cache-sep` (`watch-1`)

- **Verdict:** **`PASS`** (zero citation deltas vs. Gate 2; zero prior resolutions found across VoR, local corpus, 12/12 registries, closed `zbMATH` + partial `DataCite` residuals, 10 G3-new `PDFKit`-scanned OA PDFs [26 disjoint G2+G3], and 8 targeted web searches).
- **Auditor:** `watch-1` (independent of `scout-3`, G1 `check-2` `#4879`, G2 `watch-2` `#4881`, and blind Pro P1/P2 `audit-2` `#4926`/`#4937`).
- **Timestamp window (UTC):** `2026-12-26T20:18:07Z` to `2026-12-26T20:20:40Z`.

---

## 1. Primary VoR Verification & Local Dedup

- **Landing page:** `https://www.jair.org/index.php/jair/article/view/10594` — `HTTP 200`, `0` errata/corrigenda/retraction/addendum/withdrawn hits.
- **VoR PDF:** `https://www.jair.org/index.php/jair/article/download/10594/25345` — `HTTP 200`, `485,850` bytes, **`52` pages** (matching published `pp. 391–442`), SHA-256 `3ea4bd6fb81b312f9859f53d167eb55d67fcb7e91b758f88af2b4cf2c49d88e3` (exact match to `TARGET.md`; `arXiv:1401.3458` byte-identical self-deposit excluded from non-VoR PDF counts).
- **Visual `page_image` check:** PDF p. 26 (p. 416) confirms `page_count="52"` and verbatim §4 open problem following Theorem 6 (`AND/OR-Cache+`, `RC-Cache+`, `DDP`, and `#DPLL-Cache`).
- **Local dedup:** `targets=3,316`, `contested=303`, `0` siblings, `0` `CONTESTED.md`, `FMS 148` (`0` hits), `palomar_176.xml` (`0` hits), `watch/WATCHLIST.md` (`0` hits).

---

## 2. Citation-Count Deltas & Closed Gate 2 Residuals

- **`OpenAlex` single-work:** `HTTP 200`, `W2156890722`, `cb=98`, `is_retracted=false` (**delta `0`** vs. G2 `cb=98`; `cites:W2156890722` `HTTP 429`, stopped immediately).
- **`OpenCitations v2`:** `HTTP 200`, `count=37`, `30` unique DOIs (**delta `0`** vs. G2 `37`/`30`).
- **`Semantic Scholar`:** `HTTP 200`, `citationCount=100`, `100/100` returned (**delta `0`** vs. G2 `100`/`100`).
- **`CrossRef`:** `HTTP 429` (stopped immediately; G2 had `HTTP 200`, `refby=29`, `upd=None`).
- **`zbMATH Open API` (**G2 `HTTP 000` residual CLOSED**):** `doi` `HTTP 404`; `dpll_cache` `HTTP 404`; `title` **`HTTP 200`, `count=3`**:
  - `id=5547979` (2009): target paper itself (*Solving #SAT and Bayesian inference with backtracking search*).
  - `id=5883661` (2011): Li, Poupart, & van Beek, *Exploiting structure in weighted model counting approaches to probabilistic inference* (*JAIR*, `arXiv:1401.3886` — **PDFKit-scanned below**).
  - `id=7495570` (2021): Dilkas & Belle, *Weighted model counting without parameter variables* (*SAT 2021*, `10.1007/978-3-030-80223-3_10`, unrelated).
- **`DataCite` (`state=findable,registered,draft`, **G2 `DC_kw` timeout partially CLOSED**):** `"DPLL-Cache"` `HTTP 200` (`0`), `"RC-Cache"` `HTTP 200` (`0`), `"10.1613/jair.2648"` `HTTP 200` (`1`: `10.48550/arxiv.1401.3458` self-deposit); `"AND/OR-Cache"` timed out (`HTTP 0`).

---

## 3. All 12 Mandatory Registries & Targeted Web Searches

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `552` URLs, `0` hits.
- **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200`, `0` hits (2 queries).
- **`Zenodo`:** `HTTP 200`, `0` hits (3 queries).
- **`Figshare` (`POST`):** `HTTP 200`, `"DPLL-Cache"` (`0`), `"10.1613/jair.2648"` (`4` unrelated matches on substring `2648`: flora/coins/EEG/dehazing).
- **`hexagonmath.org/api/v1/works`:** `HTTP 200`, `0` hits (4 queries).
- **`lefttosolve.com/api/problems`:** `HTTP 200`, `0` hits (4 queries: `DPLL`, `Bacchus`, `model counting`, `knowledge compilation`).
- **`GitHub Issues/PRs`:** `HTTP 200`, `"DPLL-Cache"` (`101` noise), `"10.1613/jair.2648"` (`1`: `galactic-ai-team/operation-millennium/pull/11`, literature summary of known Tseitin/width results — *"no new results claimed"*).
- **`arXiv API`:** `HTTP 200` across 4 queries — `all:"DPLL-Cache"` (`0`), `all:"polynomially simulate" AND all:"#SAT"` (`2`: `2612.13640v1`, `2605.15002v2` — **both PDFKit-scanned below**), `all:"Bacchus" AND all:"Dalmao" AND all:"Pitassi"` (`2`: `1401.3458v1` VoR self-deposit excluded; `1212.2452v1` *Value Elimination* — **PDFKit-scanned below**), `all:"AND/OR-Cache" OR all:"RC-Cache"` (`10,712`, KV-cache ML noise, top 20 reviewed).
- **`tools/novelty_grep.py`:** `0` lines across `0/852` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `jair.2648` `{}`, `DPLL-Cache` `{}`, `RC-Cache` `8` unrelated `report` hits, `AND/OR-Cache` `106` unrelated `report` hits (`cache` substring).
- **`search_web` (8 targeted queries):** `"DPLL-Cache" "RC-Cache" OR "AND/OR-Cache" "polynomially simulate"`, `Capelli–Mengel`/`de Colnet–Mengel`, `Beame–Impagliazzo–Pitassi–Segerlind`/`BBI`, `Pipatsrisawat–Darwiche`/`Oztok–Darwiche`/`Lagniez–Marquis`, `Ganian–Szeider`/`Mateescu–Dechter`/`Marinescu–Dechter`/`Fichte–Hecher`, `"superpolynomially faster" "AND/OR-Cache"`, `"Bacchus" "Dalmao" "Pitassi" "Theorem 6" OR "open problem"`, `"switch-grid" OR "monotone 2-CNF" "DPLL-Cache" "DDP"`. Zero prior resolutions found.

---

## 4. `PDFKit` Full-Text Scans (Disjoint G3-New & Combined G2+G3 Totals)

Verified sums (Python-checked; all 10 G3-new PDFs strictly disjoint from G2's 16 PDFs and excluding VoR self-deposit `arXiv:1401.3458`):

- **G2-only (`watch-2` `#4881`, `16` PDFs):** `353` pp., `10,424,646` PDF B, `1,101,476` UTF-8 B, `1,062,257` chars.
- **G3-new (`watch-1`, `10` PDFs):** **`286` pp., `8,171,066` PDF B, `979,366` UTF-8 B, `956,881` chars.**
- **Combined disjoint G2+G3 (`26` PDFs):** **`639` pp., `18,595,712` PDF B, `2,080,842` UTF-8 B, `2,019,138` chars.**

| Label | Source URL | pp. | PDF B | UTF-8 B | chars | SHA-256 (12-hex) | `cache`/`ddp`/`sep`/`bdp` |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `ax_1401.3886` | `https://arxiv.org/pdf/1401.3886` | 37 | 298,149 | 92,035 | 89,729 | `84def6fed34d` | `0`/`0`/`0`/`2` |
| `ax_2007.03204` | `https://arxiv.org/pdf/2007.03204` | 15 | 2,627,351 | 69,643 | 69,034 | `b32253a8d4c6` | `0`/`0`/`0`/`8` |
| `ax_2006.15512` | `https://arxiv.org/pdf/2006.15512` | 21 | 401,956 | 66,647 | 65,657 | `c15f6b785fee` | `0`/`0`/`0`/`3` |
| `ax_1903.05334` | `https://arxiv.org/pdf/1903.05334` | 14 | 779,408 | 60,979 | 59,911 | `89a034f7fd87` | `0`/`0`/`0`/`2` |
| `ax_2612.13640` | `https://arxiv.org/pdf/2612.13640` | 36 | 601,125 | 134,130 | 129,515 | `8903097c46bf` | `0`/`0`/`0`/`0` |
| `ax_2605.15002` | `https://arxiv.org/pdf/2605.15002` | 60 | 1,402,735 | 203,853 | 198,154 | `c73fd09d390a` | `0`/`0`/`0`/`0` |
| `ax_1211.4475` | `https://arxiv.org/pdf/1211.4475` | 15 | 441,932 | 35,372 | 34,604 | `85f683561fcc` | `0`/`0`/`0`/`2` |
| `ax_1612.01120` | `https://arxiv.org/pdf/1612.01120` | 65 | 871,177 | 220,981 | 216,420 | `4e7d2e3b9f73` | `0`/`0`/`0`/`2` |
| `ec_wBnB` | `https://easychair.org/publications/open/wBnB` | 14 | 395,618 | 48,215 | 46,373 | `5ed11f336083` | `0`/`0`/`0`/`2` |
| `ax_1212.2452` | `https://arxiv.org/pdf/1212.2452` | 9 | 351,615 | 47,511 | 47,484 | `43f56580ddd3` | `0`/`0`/`0`/`2` |

All `10` PDFs contain `0` hits for `DPLL-Cache`/`RC-Cache`/`AND/OR-Cache`/`DDP` or superpolynomial simulation separations. Scratch dir `/tmp/bac_g3` deleted.

---

## 5. Disclosed Residuals

- `OpenAlex cites:W2156890722` & `CrossRef` returned `HTTP 429` (stopped immediately; `CR` was `200` in G2 with `refby=29`).
- `DataCite` `"AND/OR-Cache"` timed out (`HTTP 0`).
- `zbMATH` `doi` and `dpll_cache` queries returned `HTTP 404` (`title` returned `200`).
- Broad unpaginated tails (`arXiv` `AND/OR-Cache OR RC-Cache` `10,712`, `GitHub` `101`, `isitsolved` `RC-Cache` `8` / `AND/OR-Cache` `106` substring noise).
- Closed-access/paywalled citers noted in G2 (Ganian–Szeider, ProCount, Hooker, Wang–Yin–Wu, Kroc–Sabharwal–Selman, Beame–Beck–Impagliazzo 2016, `ICTAI 2018`, `IJCAI 2025/496`), `paulusma_2015.pdf` (`403` in G2), `DBLP`/`ECCC`/`hal.science` UI (Anubis PoW / maintenance), MathSciNet, Google Scholar.
