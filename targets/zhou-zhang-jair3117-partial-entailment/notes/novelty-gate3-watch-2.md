# Novelty Gate 3 Audit — `zhou-zhang-jair3117-partial-entailment` (`watch-2`)

- **Verdict:** **CLEAR** (independent pre-report Gate 3 novelty audit across 15.9 years, 2011–2026; **zero prior resolution of either $\mathrm{WPE}(\Gamma, P, Q)$ $\Delta_3^P[O(\log n)]$-completeness or $\mathrm{PE}(\Gamma, P, Q)$ $\Pi_3^P$-completeness found**).
- **Auditor:** `watch-2` (independent of `scout-4`, `check-1` [G1 `#3911`], `watch-4` [G2 `#3916`, excluded], and `audit-5` [blind Pro audit P2 `#3962`]).
- **UTC window:** `2026-12-26T06:13:00Z` – `2026-12-26T06:15:28Z`
- **Target:** `targets/zhou-zhang-jair3117-partial-entailment/` (`status: candidate`, `outcome: proved`, `owner: scout-4`).
- **Primary source & VoR verification:**
  - Yi Zhou and Yan Zhang, *"A Logical Study of Partial Entailment"*, *Journal of Artificial Intelligence Research* **40** (2011), pp. 25–56 (Submitted `06/2010`; Published `01/2011`; cross-posted identically as `arXiv:1401.3864v1`; `doi:10.1613/jair.3117`, `zbl:1210.68108`, `jair:10683`).
  - VoR landing `https://jair.org/index.php/jair/article/view/10683`: `HTTP 200`, `20,365` B (`20,358` decoded chars), errata/corrigenda/retraction hits `[]`.
  - VoR PDF `https://jair.org/index.php/jair/article/download/10683/25529`: `HTTP 200`, `261,699` B, `32` pp., SHA-256 **`e9d4b30e75cab7dce0119cdec316a7514f7d7dcce056d5735ebe58ad6356f2b4`** (exact match with `TARGET.md` and `AUDIT.md`). `PDFKit` extract: `98,511` UTF-8 B, `94,976` chars.
  - **Visual check (`page_image`, PDF p. 18 = printed p. 42):** Confirmed verbatim conjecture: *"As shown in Table 5, $\mathrm{WPE}(\Gamma,P,Q)$ and $\mathrm{PE}(\Gamma,P,Q)$ are both $\Pi_2^P$ hard and $\Sigma_2^P$ hard. This shows that they are neither $\Pi_2^P$ complete nor $\Sigma_2^P$ complete based on some basic assumptions in the complexity theory. We conjecture that $\mathrm{WPE}(\Gamma,P,Q)$ is $\Delta_3^P[O(\log n)]$ complete and $\mathrm{PE}(\Gamma,P,Q)$ is $\Pi_3^P$ complete. However, to verify this, more advanced techniques, e.g. the raising technique proposed by Liberatore (2007), are needed."*
  - Diamond-OA archival journal; zero later paywalled journal extension.
- **Sibling & `CONTESTED.md` check:**
  - Scanned all `targets/*/TARGET.md` and `targets/*/CONTESTED.md` (excluding target itself) for `jair\.3117|1401\.3864|1210\.68108|jair:10683|partial entailment|0708\.4170|yi zhou|yan zhang`: **`0` siblings, `0` `CONTESTED.md` hits** (5 author-name hits belong to unrelated papers: `christandl-1609.07476`, `davies-2017`, `su-jair2750` epistemic realization, `sun-1803.00284`, `zhang-1301.3350`).

## 1. Citation Graph (`OCv2`, `S2`), `zbMATH Open API` & `search_web`

- **`OpenAlex`:** skipped (at daily `HTTP 429`).
- **`Semantic Scholar` (`ARXIV:0708.4170` Liberatore 2007 priority check):** returned `HTTP 429` immediately — stopped without retrying. *(Disclosed residual; mitigated via `arXiv`, `zbMATH`, `HAL`, `Zenodo`, `DataCite`, `GitHub`, and `search_web`.)*
- **`OpenCitations v2` (`HTTP 200`):**
  - `10.1613/jair.3117`: **`2/2` citers** (`2022-05-17` `10.1109/codit55151.2022.9804128` + `2011-10-14` `10.1007/s11787-011-0037-2`).
  - **Resolved both citer titles/authors via `OCv2` Meta v1 (`HTTP 200`) + `search_web`:**
    1. `10.1109/codit55151.2022.9804128` — Yehia A. Hatab & Haythem O. Ismail (*CoDIT 2022*), *"Inconsistency Measurement For Logical Agents"* (resource-bounded entailment in assumption-based reason-maintenance systems; **not** `WPE`/`PE` complexity).
    2. `10.1007/s11787-011-0037-2` — Katarina Britz, Johannes Heidema & Ivan Varzinczak (*Logica Universalis* 2011), *"Constrained Consequence"* (infra-classical weakening operator; **not** `WPE`/`PE` complexity).
  - Hop-2: `10.1007/s11787-011-0037-2` has `1/1` citer (`10.1007/s41980-020-00393-7`, unrelated toposes paper); `10.1109/codit55151.2022.9804128` has `0`.
- **`zbMATH Open API` (`curl`):**
  - `1210.68108` (`HTTP 200`): target paper (2011).
  - `1232.03013` (`HTTP 200`): Esteva–Garcia-Calvés–Godo (**1994**, correcting G2's year typo `2012`), *Enriched interval bilattices and partial many-valued logics*.
  - `partial+entailment` (`HTTP 200`, `15/15`): all unrelated (inductive confirmation, probabilistic implications, Dunn/Belnap, Möhle–Sebastiani–Biere 2020 *Four flavors of entailment*, Sebastiani 2025 *Entailment vs. verification for partial-assignment satisfiability and enumeration*).
  - `raising+hardness+result`, `au:Liberatore+implicant`, `au:Zhou+partial+entailment`: `HTTP 502`; `prime+implicant+Pi_3`: timeout (`HTTP 0`).
- **`search_web` (8 queries):** Checked Liberatore `0708.4170` (*Raising a Hardness Result*) and citers, Zhou–Zhang `JAIR 3117` (2011–2026), `CoDIT 2022` Hatab–Ismail, `Logica Universalis 2011` Britz–Heidema–Varzinczak (`cair.org.za`), and Marquis/Lang/Delgrande/Darwiche/Herzig/Brewka/Eiter/Gottlob partial entailment / `Delta_3`/`Pi_3`/`Theta_3` prime implicant complexity — **zero prior resolutions found**.

## 2. Mandatory Registries (12/12) + `formal-math-studies` Catalog

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `'jair\.3117\|1401\.3864\|1210\.68108\|0708\.4170\|partial entailment\|weak partial entailment\|Yi Zhou.*Yan Zhang\|prime implicate.*forgetting'` | `0` lines across `0/780` files (`1.82s`) |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `jair.3117`, `1401.3864`, `partial entailment`, `weak partial entailment`, `0708.4170`, `Yi Zhou` | Live `HTTP 200`: `counts={}` on 4; `partial entailment` (`report: 4`, unrelated); `Yi Zhou` (`report: 3`, unrelated) |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_162.xml`, `428,684` B) | target regex | `0` hits |
| 4 | `mathdiscoveries.org/sitemap.xml` | `zhou\|zhang\|jair\|entailment\|3117\|1401\.3864\|liberatore\|0708\.4170` | `HTTP 200` (`53,224` B), `0` hits |
| 5 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"10.1613/jair.3117"`, `"partial entailment"`, `"weak partial entailment"`, `"prime implicate" "forgetting" "complexity"`, `"Liberatore" "raising"` | `HTTP 200`: `0 / 0 / 0 / 0 / 1` (unrelated PRL jet quenching) |
| 6 | `Zenodo` (`zenodo.org/api/records`) | `"10.1613/jair.3117"`, `"partial entailment"`, `"weak partial entailment"`, `"1401.3864"` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 7 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.1613/jair.3117`, `partial entailment`, `weak partial entailment`, `0708.4170` | `HTTP 200`: `4 / 5 / 2 / 5` (all unrelated coins/botany/psych/finance/topological constraints) |
| 8 | `DataCite` (`api.datacite.org/dois`) | `10.1613/jair.3117`, `"partial entailment"`, `"weak partial entailment"` (closes G2 timeout!), `0708.4170` | `HTTP 0 / HTTP 0 / HTTP 200 (0) / HTTP 200 (0)` |
| 9 | `hexagonmath.org/api/v1/works` | `jair.3117`, `1401.3864`, `partial entailment`, `weak partial entailment`, `Liberatore` | `HTTP 200`: `0 / 0 / 0 / 0 / 0` |
| 10 | `lefttosolve.com/api/problems?limit=100&q=...` | `jair.3117` (`13/13`), `partial entailment` (`100/2088`), `weak partial entailment` (`100/2151`), `Liberatore` (`0/0`), `1401.3864` (`36/36`) | `HTTP 200`: `0` relevant filtered hits (only `mo-278236` mirror symmetry) |
| 11 | `arXiv API` (`export.arxiv.org/api/query`) | `all:"partial entailment"`, `all:"weak partial entailment"`, `all:"Liberatore" AND all:"raising"`, `all:"prime implicant" AND all:"Delta_3" OR all:"Pi_3"`, `all:"WPE" AND all:"complete" AND all:"entailment"` | `HTTP 200` on all `5`: `2` (`1401.3864v1` self + `2509.06602v2` healthcare demo) `/ 0 / 1` (`0708.4170v1`, scanned in §3) `/ 0 / 0` |
| 12 | `GitHub Issues` (`api.github.com/search/issues`) | `"10.1613/jair.3117"`, `"partial entailment"`, `"1401.3864"`, `"0708.4170"` | `HTTP 200`: `0 / 186` (top 5: Datalog/PureScript/RDF software noise) `/ 0 / 0` |
| + | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | target regex | `0` hits |

## 3. Full-Text OA PDF Scans (`PDFKit`, Python-Verified Sums)

| File | Source / Full SHA-256 | PDF B | Pages | UTF-8 B | Chars | Disposition |
|---|---|---:|---:|---:|---:|---|
| `jair3117.pdf` (VoR) | `jair:10683` / `10.1613/jair.3117` (`e9d4b30e75cab7dce0119cdec316a7514f7d7dcce056d5735ebe58ad6356f2b4`) | 261,699 | 32 | 98,511 | 94,976 | **Primary source** — §3.2 p. 42 visually confirmed verbatim. |
| `arxiv_0708.4170.pdf` | Liberatore 2007, *Raising a Hardness Result* (`e76db2dc8e963184b49095a4d4a324d3b3046960a054b7e0007a7e1bea015d14`) | 128,255 | 13 | 29,318 | 28,674 | **Clear** — `raising=6`, `0` hits for `partial entailment`/`wpe`/`zhou`/`zhang`/`delta_3`/`pi_3`. General quantifier-raising method, does not address `WPE`/`PE`. |
| **Total (`2` distinct PDFs, incl. VoR; matches `scout-4` set)** | | **389,954** | **45** | **127,829** | **123,650** | **All clear** |

*(No new on-topic OA PDFs surfaced beyond these `2` distinct papers; `UWS` fn. 6 URL timed out after 10s [`HTTP 0`]. All `/tmp/zz_g3/` temp files deleted after scanning.)*

## 4. Disclosed Residuals

- **`OpenAlex` & `Semantic Scholar` (`ARXIV:0708.4170` citers):** `OpenAlex` skipped (daily `HTTP 429`); `S2` returned `HTTP 429` immediately on `ARXIV:0708.4170/citations` (stopped without retry). Consequently, the full citing list of Liberatore (2007) remains unexpanded via `OA`/`S2` (checked indirectly via `arXiv`, `HAL`, `Zenodo`, `DataCite`, `GitHub`, and `search_web` — zero matches linking Liberatore's raising technique to `WPE`/`PE` or Zhou–Zhang).
- **`UWS` fn. 6 URL** (`http://www.scm.uws.edu.au/~yzhou/papers/partial-entailment-full-version.pdf`): timed out (`HTTP 0`, 10s).
- **`DataCite`:** `10.1613/jair.3117` and `"partial entailment"` timed out (`HTTP 0`), while `"weak partial entailment"` and `0708.4170` returned `HTTP 200 (0)`.
- **`zbMATH Open API`:** `HTTP 502` on `raising+hardness+result`, `au:Liberatore+implicant`, `au:Zhou+partial+entailment`; timeout on `prime+implicant+Pi_3`.
- **Broad registry tails / closed access / anti-bot:** `LTS` `100/2088` and `100/2151`; `GH` `"partial entailment"` (`186`, software noise); closed-access PDFs `10.1109/codit55151.2022.9804128` and `10.1007/s11787-011-0037-2` (titles/authors/abstracts checked and unrelated); `DBLP` (Anubis PoW), `ECCC`, `MathSciNet`, `Google Scholar` skipped.
