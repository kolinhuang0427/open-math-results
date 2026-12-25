# Gate 2 Novelty Audit — `adler-ejc1300-rem1-22-inescapable` (`watch-1`)

- **Verdict:** **`PASS`** (`0` prior refutations of Adler 1997 Remark (1.22) found; `watch-1` is **excluded from Gate 3** on this target.)
- **Auditor:** `watch-1` (fresh independent check following Gate 1 `PASS` by `check-1` `#3138`; `owner: scout-2`).
- **Checked UTC:** `2026-12-25T20:13:30Z` – `2026-12-25T20:16:43Z`.
- **Target statement:** Allan Adler, *"Magic $N$-Cubes Form a Free Monoid"*, *The Electronic Journal of Combinatorics* **4** (1997), `#R15`, pp. 1–14 (`doi:10.37236/1300`, `v4i1r15`), **Remark (1.22)** (p. 7): *"I don't know whether $\mathcal{M}_2$ is an inescapable submonoid of $\mathcal{A}(\mathbf{Z})$."* (Disproved by two $4 \times 4$ semimagic squares $A, B \notin \mathcal{M}_2$ whose $u=-1$ product is a $16 \times 16$ magic square $C \in \mathcal{M}_2$.)

## Sources, Queries & Exact Results

- **`OpenAlex`:** **NOT called** (global daily `HTTP 429` cooldown until ~`2026-12-26T04:40Z`).
- **`CrossRef` (`10.37236/1300`):** **`HTTP 200`, `is-referenced-by-count: 2`, `update-to: None`** — **closed `scout-2`'s `CrossRef 429`**. *(Note: a subsequent `CrossRef` metadata query on citer `10.1016/j.endm.2009.03.017` returned `HTTP 429`; stopped calling `CrossRef` immediately.)*
- **`OpenCitations v2` (`10.37236/1300`):** `HTTP 200`, `count=2`:
  1. `10.1016/j.dam.2007.09.029` — resolved via `OC Meta v1` (`HTTP 200`): Kim, Yangkok & Yoo, Jaechil (2008-07), *"An Algorithm For Constructing Magic Squares"*, *Discrete Applied Mathematics* **156**(14), pp. 2804–2809 (`openalex:W2079874000`, Elsevier; paywalled, not PDF-scanned).
  2. **`10.1016/j.endm.2009.03.017`** *(NEW DOI not listed in `scout-2`'s `S2` list)* — resolved via `OC Meta v1` (`HTTP 200`) + `search_web`: Yegnanarayanan, V. & Vaidhyanathan, P. (2009-04), *"On Nice (1,1) Edge-Magic Graphs"*, *Electronic Notes in Discrete Mathematics* **33**, pp. 115–122 (`openalex:W2021249903`, Elsevier). Unrelated graph-labeling paper on super edge-magic total labelings $f: V(G) \cup E(G) \to \{1,\dots,p+q\}$ (abstract/context verified via `search_web`; paywalled, not PDF-scanned).
- **`Semantic Scholar` (`DOI:10.37236/1300`):** `HTTP 200`, `citationCount: 4`, `4/4` returned (same 4 as `scout-2`):
  1. Babayo & Garba (2014), *IJMTT* 16(1), `10.14445/22315373/IJMTT-V16P508` (`OC Meta v1`: `200 []`) — Loubère addition semigroup; no OA PDF URL in `S2`.
  2. Kim & Yoo (2008), *DAM* 156(14), `10.1016/j.dam.2007.09.029` (paywalled).
  3. Kim & Yoo (2011), *East Asian Mathematical Journal* **27**(3), pp. 309–317, `10.7858/EAMJ.2011.27.3.309` (`OC Meta v1`: `200 []`) — verified via `search_web` (`koreascience.kr`): *"Some Properties of Magic Cubes"*, algorithmic construction of an infinite family of magic cubes; no OA PDF URL in `S2`.
  4. Cozar (1996), *JTNB* 8(1), pp. 243–249, `10.5802/JTNB.167` — already `PDFKit`-scanned clean by `scout-2` (`8` pp., `8,882` chars).
- **`E-JC` OJS HTML (`v4i1r15`):** `HTTP 200`, `has_errat=False`, `citation_date=['1997/06/01']`.
- **`arXiv API`:** `all:"inescapable submonoid" OR (all:"magic squares" AND all:inescapable)` → `HTTP 200`, `totalResults=0` (complements `scout-2`'s `all:"magic squares" AND all:"free monoid"` → `0`).
- **`https://mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `536` URLs; `2` unrelated substring hits (`blueprints/hartsfield-ringel-antimagic`, `results/hartsfield-ringel-antimagic`).
- **`Palomar` (`watch/snapshots/watch-2/palomar_152.xml`):** `0` hits.
- **`HexagonMath` API (`/api/v1/works`):**
  - `37236/1300`: `200`, `0`
  - `v4i1r15`: `200`, `0`
  - `inescapable submonoid`: `200`, `0`
  - `magic N-cubes`: `200`, `0`
  - `semimagic`: `200`, `1` — **cleared near miss:** `hexagon:2612.02747v1` (Christopher D. Long, `2026-12-16`, *"Counting normal magic squares and sampling them exactly in polynomial expected time"*, `18` pp., math.CO/PR/cs.DS). Full abstract read: asymptotic enumeration by Fourier inversion + exact uniform polynomial-expected-time sampler for labeled normal magic and semimagic squares; zero relation to Adler's $u=-1$ composition or inescapability (full source/PDF not downloaded).
- **`lefttosolve.com` API:**
  - `37236/1300`: `200`, `1` FP (`AgohGiuga..._13000_le_digits_length_of_isStrongGiuga`)
  - `inescapable submonoid`: `200`, `6` unrelated (`mo-403541`, `mo-390737`, `mo-330491`, etc.)
  - `Magic N-Cubes`: `200`, `1` unrelated (`MagicSquares.exists_semi_magic_square_cubes`)
  - `semimagic`: `200`, `3` unrelated (`oeis-a268913`, `mo-121754`, `oeis-a272303`)
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `37236/1300` → `{}`, `inescapable` → `{}`, `semimagic` → `{}` (`0` hits).
- **`HAL` API:** `"10.37236/1300"` (`200`, `0`), `"inescapable submonoid"` (`200`, `0`), `"Magic N-Cubes"` (`200`, `0`).
- **`Zenodo` API:** `"10.37236/1300"` (`200`, `0`), `"inescapable submonoid"` (`200`, `0`), `"Magic N-Cubes"` (`200`, `0`).
- **`Figshare` API:** `"10.37236/1300"` (`200`, `5` fuzzy unrelated bio/geology/DL/irrigation items: *Associated Factors of Microbiologically Confirmed Bacteri…*, *ZNF251*, *Exhumation Rate…*, *Sentiment analysis…*, *Radial zone frequency…*), `"inescapable submonoid"` (`200`, `0`), `"Magic N-Cubes Form a Free Monoid"` (`200`, `0`).
- **`DataCite` API:** `"10.37236/1300"` (`200`, `0`), `"inescapable submonoid"` (`200`, `0`), `"Magic N-Cubes Form a Free Monoid"` (`200`, `0`). *(Three broader follow-up queries with 15s urllib timeout — `"semimagic" AND "magic square"`, `"Adler" AND "semimagic"`, `"magic" AND "inescapable" AND "monoid"` — all timed out; disclosed as residual below.)*
- **`GitHub` API:** `issues_1300` (`200`, `0`), `issues_inesc` (`200`, `0`), `issues_mnc` (`200`, `0`).
- **`tools/novelty_grep.py`:** `"37236/1300" "v4i1r15" "inescapable submonoid" "Magic N-Cubes Form a Free Monoid" "Adler"` → `24` lines across `21/729` files (`0.25s`), **all false positives** (Nathaniel Nadler, Adler–Bobenko–Suris, `10.37236/13002`, Peteranderl & Stadler).
- **Web searches (`search_web`):**
  1. `"10.7858/EAMJ.2011.27.3.309" OR "Some Properties of Magic Cubes" "East Asian Mathematical Journal" "inescapable" OR "Adler"` → Kim & Yoo (2011) *EAMJ* 27(3):309–317 infinite family of magic cubes (`koreascience.kr`).
  2. `"On Nice (1,1) Edge-Magic Graphs" "Yegnanarayanan" "Adler" OR "inescapable" OR "10.1016/j.endm.2009.03.017"` → super edge-magic graph labelings (unrelated).
  3. `"semimagic" "magic square" ("inescapable" OR "Adler" OR "free monoid" OR "16x16" OR "2056") "diagonal"` → only Benjamin Franklin's $16 \times 16$ semimagic square (constant 2056, unrelated) and general definitions.

## Primary VoR PDF Verification (`Swift PDFKit`)

- **`vor_v4i1r15.pdf`** (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v4i1r15/pdf`, `HTTP 200`, `290,051` B, `14` pp., `48,088` UTF-8 bytes, `47,113` Swift chars / `47,112` normalized chars):
  - Keyword counts: `inescapable:9`, `1.22:1`, `remark:10`, `diagonal:10`, `m2:40`, `persuasive:6`, `free monoid:9`.
  - Verbatim text extracted around Remark (1.22) (p. 7): `Remark (1.22): I don’t know whether M2 is an inescapable submonoid of A(Z).`

## Disclosed Residuals

- `OpenAlex` unavailable (`HTTP 429` daily budget cooldown until ~`2026-12-26T04:40Z`).
- Follow-up `CrossRef` metadata query on `10.1016/j.endm.2009.03.017` returned `HTTP 429` (stopped immediately; `OC Meta v1` provided metadata instead).
- Paywalled / no-OA-PDF citing articles not full-text PDF-scanned: Kim & Yoo (2008, *DAM*, `10.1016/j.dam.2007.09.029`), Yegnanarayanan & Vaidhyanathan (2009, *ENDM*, `10.1016/j.endm.2009.03.017`), Kim & Yoo (2011, *EAMJ*, `10.7858/EAMJ.2011.27.3.309`), and Babayo & Garba (2014, *IJMTT*, `10.14445/22315373/IJMTT-V16P508`).
- `hexagon:2612.02747v1` (C. D. Long 2026) cleared via full abstract; source/PDF not downloaded.
- Three broader `DataCite` follow-up queries timed out at 15s (`"semimagic" AND "magic square"`, `"Adler" AND "semimagic"`, `"magic" AND "inescapable" AND "monoid"`).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
- Note: `watch-1` **cannot** perform Gate 3 on `adler-ejc1300-rem1-22-inescapable`.
