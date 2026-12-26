# Gate 2 Independent Novelty Audit — `eickmeyer-lmcs2011-bpfo-words`

- **Auditor:** `watch-2` (**excluded from Gate 3 on this target**)
- **UTC window:** `2026-12-26T12:24:57Z` – `2026-12-26T12:26:52Z`
- **Target:** Kord Eickmeyer & Martin Grohe, *"Randomisation and Derandomisation in Descriptive Complexity Theory"*, *Logical Methods in Computer Science* **7**(3:14), 2011, pp. 1–24, §7 (*Summary and Open Problems*, p. 23) (**15.3y**, `CC BY-ND 2.0`, `doi:10.2168/lmcs-7(3:14)2011`, `arXiv:1107.3430v2`, `Zbl 1237.68093`; companion *CSL 2011* `doi:10.4230/LIPIcs.CSL.2011.218`, `Zbl 1247.68103`).
- **Verdict:** **`PASS`** (zero prior resolution showing `BPFO[≤]` separates from `FO[≤]`/`MSO[≤]` on ordered word models, or derandomizes on word models, found across any queried source including Eickmeyer's CSL 2011 paper and 2011 PhD dissertation). `TARGET.md`, `PROOF.md`, and `verify.py` NOT modified.

## 1. Canonical VoR, Errata & Workspace Deduplication

- **LMCS landing (`https://lmcs.episciences.org/714`):** HTTP `200`, `0` errata/corrigendum/retraction/addendum/withdrawal notices (`errata_tokens=[]`).
- **Canonical VoR PDF (`https://lmcs.episciences.org/714/pdf`):** HTTP `200`, `24` pp., `339,057` B, SHA-256 `fb1e5bc12f2fc9ff0cabe58b5cf85a9b7f72011a66469ace6c4bbbcdbfada7cb` (exact match to `TARGET.md`). Visually verified (`page_image`, `medium`): p. 1 (*LMCS* 7(3:14) 2011, pp. 1–24, published Sep. 21, 2011) and p. 23 (§7 verbatim open question: *"A natural next step would be to prove whether BPFO can be derandomised on word models or not."*).
- **Workspace dedup (`3,284` `targets/*/TARGET.md`, `300` `CONTESTED.md`):** `0` sibling/duplicate targets (`hansen-0806.4344-nxkxn-minmax` matches `Eickmeyer` solely via a different paper on 3-player game minmax values, `Zbl 1284.91017`); `CONTESTED.md` absent (`False`).

## 2. All 12 Mandatory Registries, Citation APIs & Local Snapshots

- **`Crossref`:** `10.2168/lmcs-7(3:14)2011` HTTP `200`, `refby=0`, `update-to=None`; `10.4230/LIPIcs.CSL.2011.218` HTTP `404`.
- **`OpenCitations v2`:** HTTP `200` — `lmcs-7(3:14)2011` = `0`; `LIPIcs.CSL.2011.218` = `0`.
- **`Semantic Scholar`:** `ARXIV:1107.3430` returned `HTTP 429` immediately (stopped without retrying; disclosed residual for G3).
- **`zbMATH Open API` (`curl -g`):**
  - `ti:"Randomisation and derandomisation in descriptive complexity"`: HTTP `200`, `2` (`Zbl 1237.68093` [2011, `err=None`], `Zbl 1287.68063` [2010, `err=None`]).
  - `ti:"Non-definability results for randomised first-order logic"`: HTTP `200`, `1` (`Zbl 1247.68103` [2011, `err=None`]).
  - **`au:Eickmeyer py:2011-2026`: HTTP `200`, `15/15` entries inspected** (zero follow-ups on `BPFO` on word models; latest entry is 2026 *Deciding sparseness of regular languages of finite trees and infinite words*).
  - `"BPFO"`: `HTTP 502` (transient proxy error).
- **`DataCite` (incl. deleted Zenodo):** `"1107.3430"` = `0`; `"BPFO"` = `39` (bearing-fault outer-race vibration noise); `"Eickmeyer" "random"` = **`1` (`10.18452/16364`, Eickmeyer's 2011 PhD dissertation — downloaded & full-text scanned below!)**.
- **`HAL`:** `"BPFO"` = `2` (bearing-fault HMM noise); `"Eickmeyer" "Grohe"` = `0` (HTTP `200`).
- **`Zenodo`:** `"BPFO" OR "1107.3430"` = `12` (bearing-fault noise, top 5 checked).
- **`Figshare` (`api.figshare.com`):** HTTP `200`, `10` unrelated recent items.
- **`HexagonMath` (`/api/v1/works?q=`):** HTTP `200`, `0/0/0` (`BPFO`, `Eickmeyer Grohe`, `randomised first-order logic`).
- **`LeftToSolve` (`/api/search?q=`):** `0/0` (`BPFO`, `Eickmeyer`).
- **`GitHub Issues`:** `"BPFO" "word" OR "1107.3430"` (`279`, bearing-fault vibration noise, top 5 checked); `"Eickmeyer" "Grohe"` (`1`, `lefttosolve2/open-math-agents#355291` `mo-23504` W[P]-hardness, unrelated).
- **`arXiv API`:** `all:BPFO` = `3` (self `1107.3430v2` + `2` bearing-fault papers); `au:Eickmeyer` = `11/11` (self + unrelated graph/neighbor-joining/sparseness); `all:"randomised first-order" OR all:"randomized first-order"` = `169` (top 20 optimization/glass-transition noise).
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `0/0/0` (`BPFO`, `Eickmeyer`, `randomised first-order`).
- **Local sweeps:** `tools/novelty_grep.py` `0` lines across `0/813` files; `palomar_169.xml` (`200` items) `0`; `formal-math-studies-catalog-2026-12-26.json` (`148` studies) `0`; `WATCHLIST.md` `0`; `mathdiscoveries.org/sitemap.xml` `0`.
- **`search_web` (`11` exact queries):** covered `BPFO` word/MSO/Eickmeyer/Grohe, `LIPIcs.CSL.2011.218`, `ternary random relation` `BPFO`, Eickmeyer's PhD dissertation (`10.18452/16364`), `RFO`/`co-RFO`/`BPFO` logic, `order-preserving bijection` `random relation`, `Eickmeyer BPFO 2012..2026`, `lmcs-7(3:14)2011`/`1107.3430`, and `Non-definability results for random first-order logic` citations (`0` prior resolutions found).

## 3. Full-Text Non-VoR OA PDFs Scanned (Swift `PDFKit`) — **Closed `scout-1` `[10]` Residual!**

| File | Work / Repository | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Finding |
|---|---|---:|---:|---:|---:|---|---|
| `csl2011_218.pdf` | K. Eickmeyer, *Non-Definability Results for Randomised First-Order Logic*, *LIPIcs CSL 2011*, pp. 218–232 (DROPS OA) | 15 | 528,355 | 40,773 | 39,257 | `6dc8f3384ed8b2878fbe07840247ccf3bd91367348b146a0170d4b17f63a823a` | Unary vocabularies + `BPFO[+1]` only; `RFO=0`, `co-RFO=0`, `ternary=0`, `ordered word=0` |
| `eickmeyer_thesis.pdf` | K. Eickmeyer, *Randomness in Complexity Theory and Logics*, PhD Diss., Humboldt-Univ. zu Berlin (2011, `doi:10.18452/16364`, EDOC OA) | 105 | 1,245,408 | 201,401 | 194,703 | `3589a5a38a0854852a4837533d01b13a2c8b0b41703c34ffe74b1a942c74e239` | Sec. 3.4.2 uses $\sigma_{EP\le}=\{\le,E,P\}$ (ordered graphs, not words); Sec. 4.2 proves `BPFO[+] ⊆ MSO[+]` (additive structures, not `BPFO[≤] ⊆ MSO[≤]`); Sec. 4.3 states `BPFO` full derandomisation on word structures is an *"interesting open question"* and proves only Thm. 54 (`Q ∉ BPFO[+1]`) |
| **G2 Total (`2` distinct PDFs)** | — | **120** | **1,773,763** | **242,174** | **233,960** | — | **Clean** |

## 4. Disclosed Residuals (for Gate 3)

- `OpenAlex` skipped (daily IP `HTTP 429`); `Semantic Scholar` `ARXIV:1107.3430` returned `HTTP 429` (stopped immediately without retrying — priority for G3 once reset!).
- `zbMATH` `"BPFO"` returned transient `HTTP 502` (`zb_ti`, `zb_csl`, `au:Eickmeyer py:2011-2026` all returned `200`).
- `CR_csl` `404`; `ARX_3` tail (entries 21–169), `GH_1` bearing-fault tail (`279`), `ZEN_1` (`12`), `DC_2` (`39`) noise tails not exhaustively read; `arXiv:2507.03465` (sparseness of regular languages) not full-text scanned; `DBLP`/GS/MSN not directly queried.
- Temporary directory `/tmp/eick_g2/` deleted.
