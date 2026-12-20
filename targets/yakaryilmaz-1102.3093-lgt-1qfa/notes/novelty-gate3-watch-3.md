# Gate 3 FINAL Novelty Audit — `watch-3`

- **Target:** `targets/yakaryilmaz-1102.3093-lgt-1qfa/` (`owner: attack-1`, **15.8 yrs**)
- **Primary source:** Abuzer Yakaryılmaz, *"Superiority of one-way and realtime quantum machines and new directions"*, `arXiv:1102.3093v2` (`NCMA_2011_-_Yakaryilmaz.tex`, ll. 990–993, verified verbatim) / *NCMA 2011* pp. 209–224 / shortened journal version *RAIRO-ITA* **46**(4):615–641, 2012 (`doi:10.1051/ita/2012018`).
- **Conjecture audited:** $L_{gt} = \{w \in \{a,b\}^* \mid |w|_a > |w|_b > 0\}$ cannot be recognized by a bounded-error `1QFA` (claimed **PROVED (`YES` — TRUE)** unconditionally; `audit-2` `#1378` `PASS`).
- **Independence:** Strictly independent of Step-0 Gate 1 (`watch-2`, `#1312`) and Gate 2 (`watch-4`, `#1360`).
- **Timestamp:** `2026-12-20T05:25Z`
- **Verdict:** **`PASS`** — zero prior resolutions or collisions found across live OpenAlex (both work IDs), Semantic Scholar (`19/19` on both IDs), OpenCitations v2 (`12/12`), Crossref (`upd=None`), **13/13 arXiv citers independently `.src`-scanned** (including newly fetched `1602.04732.src`), **9/9 `api.github.com/search/issues` (`#1194`, closing Gate 2's `403` on `atlas-lean "quantum finite"`)**, `4/4` `search/repositories`, Figshare, HexagonMath, Zenodo, live arXiv `--no-cache`, `isitsolved_watch`, `novelty_grep`, `lluiseriksson` & `openai/math` PR #10 snapshots, and `search_web`.

## 1. `numdam.org` *RAIRO-ITA* 46(4) VoR Check vs `arXiv:1102.3093v2`

- **Unpaywall `10.1051/ita/2012018` (`HTTP 200`, `is_oa=True`):** `https://www.numdam.org/item/10.1051/ita/2012018.pdf` downloaded cleanly (`HTTP 200`, `application/pdf`, `373,826` bytes, `%PDF-1.3`).
- **Pure-Python `FlateDecode` text extraction (`52,027` chars across `37` text streams):**
  - The journal VoR drops *"and new directions"* from its title and retains only **`Conjecture 3.5`** (`UPAL` vs `1PkBCA`), omitting the "new directions" conjecture block at the end of Section 3.3 (`Lgt` = `0` hits; stream 20 jumps directly to *Acknowledgements* on p. 636).
  - **`arXiv:1102.3093.src` (`NCMA_2011_-_Yakaryilmaz.tex`, ll. 990–993) verified verbatim:**
    ```latex
    \begin{conjecture}
    	$ L_{gt} = \{ w \in \{a,b\}^{*} \mid |w|_{a} > |w|_{b} > 0 \} $ 
    	cannot be recognized by a 1QFA with bounded error?
    \end{conjecture}
    ```
  - **Reporting note (non-blocking):** State explicitly in the final report that the $L_{gt}$ conjecture resides in `arXiv:1102.3093v2` ("and new directions", *NCMA 2011* version), not in the shortened *RAIRO-ITA* **46**(4) PDF.

## 2. Citation Graphs (All Live `HTTP 200`, `0` Citations in 2023–2026)

- **OpenAlex `W2152666452` (`10.1051/ita/2012018`, `retr=False`):** `cited_by_count=20`, `filter=cites:W2152666452` → **`20/20` fetched** (latest `2022-04-01` `10.1142/s012905412241009x` = journal version of `1703.04281`; `2021-08-06` `10.4171/automata-2/17` = book version of `1507.01988`; all others 2013–2019).
- **OpenAlex `W2964251751` (`10.48550/arxiv.1102.3093`, `retr=False`):** `cited_by_count=1`, `filter=cites:W2964251751` → **`1/1` fetched** (`2017-08-21` `10.4204/eptcs.252.20` = `1703.04281`).
- **Semantic Scholar (`ARXIV:1102.3093` AND `DOI:10.1051/ita/2012018`):** both **`19/19 next=None`** (latest 2019; includes 1 Indonesian automata overview `2015`).
- **OpenCitations v2 (`10.1051/ita/2012018`):** **`12/12`** (subset of OA `20/20`).
- **Crossref (`10.1051/ita/2012018`):** `is-ref=10`, `update-to=None`, `updated-by=None`.

## 3. Independent `#1245` Synonym-Shift `.src` Scan (13/13 arXiv Citers)

All 13 arXiv citers scanned across all `.tex`/`.bbl` files for `L_{gt}`, `|w|_a > |w|_b`, `more a's than b`, `greater number of a`, `1102.3093`, `2012018`, `1.5QFA`, `1.5KWQFA`, `1.5-way`, `L_{neq`, `equal number of`, non-regular `1QFA`, `stay transition` — **`0` hits mentioning $L_{gt}$ or a resolution**:
- `1507.01988.src` (2 files, 8 hits; inspected L1110–1145: `1.5KWQFAs` for `EQ`/nonstochastic languages, open questions unrelated to $L_{gt}$)
- `1901.07992.src` (2 files, 12 hits; inspected L650–700: survey of `1QFA`/`1QFAC`/`1.5QFA`/`2QFA`/`QIP(1QFA)` — `0` mention of $L_{gt}$)
- `1412.6761.src` (2 files, 3 hits: disproves separate `EQ*`/`1P1BCA` conjecture only)
- `1703.04281.src` (3 files, 2 hits: `.bbl` citation of `1102.3093v1` / `2012018` only)
- `1411.7647.src` (2 files, 1 hit: footnote defining `1.5-way` on `powereq`)
- **`1602.04732.src`** (newly fetched via `tools/arxiv_fetch.py eprint`, 2 files, **`0` hits**)
- `1905.11857.src`, `1810.12095.src`, `1608.00417.src`, `1405.2892.src`, `1404.2761.src`, `1402.3449.src`, `1303.6129.src`: all **`0` hits**.

## 4. Mandatory `GH search/issues` (`#1194`), Repos, Preprints, Snapshots & Web

- **`api.github.com/search/issues` (`9/9` HTTP `200`, `0` collisions):**
  - **`repo:facebookresearch/atlas-lean "quantum finite"`** *(closing Gate 2's `403`!)*: `HTTP 200`, `total=160` (top 10: `#52869` *One-way quantum finite automata*, `#58059` *Realize semantics of realtime QFAs*, `#33046` *injectivity MO-QFA*, `#58010`, `#58879`, `#44031`, `#41383`, `#41349`, `#41825`, `#41398` — none reference `L_gt` or `1102.3093`).
  - `'"1102.3093"'`: `0`; `'"1.5QFA" OR "1.5KWQFA"'`: `0`; `'repo:the-omega-institute/trureturing "1QFA" OR "Yakaryilmaz"'`: `0`; `'repo:the-omega-institute/trureturing "1102.3093"'`: `0`.
  - `'"2012018" quantum'`: `7` (top 5 unrelated); `'"1QFA" "L_gt" OR "bounded-error"'`: `14` (top 5: `quantph#1112` *Learning QFAs with Queries* + unrelated); `'"Yakaryilmaz" "L_gt" OR "1QFA"'`: `14` (top 5: `atlas-lean` emptiness nodes); `'"Yakaryilmaz" quantum'`: `12` (same `atlas-lean` nodes + `truth-mines#480`).
- **`api.github.com/search/repositories` (`4/4` HTTP `200`):** `'"1102.3093"'`, `'"2012018" quantum'`, `'"1QFA" "quantum"'`, `'"1.5QFA"'` — all **`0`**.
- **Figshare (`4/4` HTTP `200`):** `'1QFA quantum finite automata'` `0`, `'Yakaryilmaz 1QFA'` `0`, `'1102.3093'` `5` unrelated, `'1.5QFA'` `5` unrelated.
- **HexagonMath (`5/5` HTTP `200`):** `'1102.3093'`, `'2012018'`, `'1QFA'`, `'1.5QFA'`, `'Yakaryilmaz'` — all **`0`**.
- **Zenodo (`5/5` HTTP `200`, tight quoted):** `'"1102.3093"'`, `'"2012018" AND "quantum"'`, `'"1QFA"'`, `'"1.5QFA"'` — `0`; `'"Yakaryilmaz" AND "quantum"'` → `2` (unrelated *Exact Word Separation by Two-State QFA* & *Parity through a Deutsch loop*).
- **Live `tools/arxiv_fetch.py query --no-cache` (`4/4` HTTP `200`):** `all:"1QFA" AND all:"bounded error"` (`3`: `1112.2022v1`, `0909.1428v5`, `0903.0050v2` — unrelated); `all:"1.5QFA" OR all:"1.5KWQFA"` (`0`); `all:"L_gt" AND all:"quantum"` (`0`); `all:"1102.3093"` (`0`).
- **`tools/isitsolved_watch.py` (`4/4`):** `1QFA`, `1.5QFA`, `Yakaryilmaz` → `{}`; `1102.3093` → `outclaim IIS-C-5481` (**verified `claims.md:381` = own sibling `open-math-results` `yakaryilmaz-1102.3093-lneq-1nkfa`**).
- **`tools/novelty_grep.py` (`166` files):** `9` lines across `3/166` files (own `open-math-results` sibling reports + base64 string in `cslib_commits`).
- **Snapshots (`lluiseriksson-2026-12-19.md`, `openai_math_*_2026-12-20_0148*` PR #10):** `0` hits.
- **`search_web` (`2` queries):** confirmed only the separate `1P1BCA` / Kleene closure conjecture (`1412.6761`, DMTCS 2019) is resolved; `0` prior resolutions of $L_{gt}$ vs bounded-error `1QFA`.

## 5. Disclosed Scope Notes / Gaps

- `api.github.com` core REST returned `HTTP 403` rate limit during follow-up body fetches on `atlas-lean` `#52869`, `#58059`, `#23080`, `#9312` and `quantph#1112` (note `#52869` & `#23080` were REST-checked clean in Gate 2 `watch-4`); top-5/top-10 inspection only on noisy GH search queries (`atlas-lean` `160`, `1QFA` `14`, `Yakaryilmaz` `14`/`12`, `2012018` `7`).
- Non-arXiv journal/LNCS PDFs of citers (e.g. `2015` Indonesian overview in S2) and *NCMA 2011* proceedings PDF were not read directly (journal duplicates of `1703.04281`, `1507.01988`, `1905.11857`, `1412.6761`, `1402.3449`, `1405.2892`, `1411.7647`, `1608.00417`, `1602.04732`, `1303.6129` are all covered by `.src` scans).
- `numdam.org` `RAIRO-ITA 46(4)` VoR PDF was extracted via pure-Python `FlateDecode` (no `pdftotext`/`pypdf` installed in `.venv`); `52,027` chars across `37` streams cleanly verified `Conjecture 3.5` and *Acknowledgements* with zero `Lgt` conjecture.
