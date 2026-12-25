# Gate 3 Novelty Audit — `rodriguez-fsttcs2008.1764-picrwl-csubst` (watch-4)

- **UTC timestamp:** `2026-12-25T10:55Z` (queries run `2026-12-25T10:50Z–10:54Z`)
- **Reviewer:** `watch-4` (strictly independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, and Pass-1/2 auditor `audit-4`)
- **Target:** Juan Rodríguez-Hortalá, *"A Hierarchy of Semantics for Non-deterministic Term Rewriting Systems"*, *FSTTCS 2008*, *LIPIcs* **2**:328–339 ([`doi:10.4230/LIPIcs.FSTTCS.2008.1764`](https://doi.org/10.4230/LIPIcs.FSTTCS.2008.1764), `CC-BY-NC-ND 3.0`), Section 4 p. 335; consolidated in Riesco & Rodríguez-Hortalá, *TPLP* 14(1):65–116 (2014; `doi:10.1017/S147106841200004X`, accepted manuscript [`arXiv:1203.2431v1`](https://arxiv.org/abs/1203.2431)).
- **Verdict:** **PASS** — closed Gate 2's **`OpenAlex`** residual across **both** DOIs (`FSTTCS'08 W1584498345 6/6`, `TPLP'14 W2113029157 5/5` of `6`) and **`S2`** on `TPLP'14` (**`3/3`**), **`PDFKit`-scanned `Antoy–Hanus–Teegen (2018)` (`arXiv:1808.07401`, 17 pp.) clean**, attempted direct retrieval of `T32516.pdf` (2010 thesis), `tr-1304-bericht.pdf` (Hanus 2013), `Velasco'19`, and `Estévez'15` (documented bot/SPA/timeout blocks honestly without bypassing), and cleared all mandatory registries, `mathdiscoveries.org/sitemap.xml` (`526` locs), `GitHub`, `arXiv API`, and 7 web queries. Zero prior proofs of `CSubst_⊥^?`-closedness of $\pi\mathrm{CRWL}$ located.

## 1. Citation Graphs (Closed G2 `OpenAlex` & `S2` Residuals)
- **`OpenAlex` (`HTTP 200`, zero `429`s):**
  - **`FSTTCS'08` (`W1584498345`, `cited_by_count=6`):** **`6/6`** returned (`EPTCS.173.7` 2015, Hanus 2013 `tr-1304-bericht.pdf` *Adding Plural Arguments to Curry Programs*, `TPLP'14`/`1203.2431`, `ICTAC'12`, `ENTCS'10`, Rodríguez-Hortalá 2010 PhD thesis `T32516.pdf`).
  - **`TPLP'14` (`W2113029157`, `cited_by_count=6`):** **`5/5`** returned (`Antoy–Hanus–Teegen 2018/2019` `arXiv:1808.07401` scanned clean below, `Velasco Suárez 2019` Haskell impl., `Estévez Martín 2015` CFLP thesis, `Escobar 2014` *Functional Logic Programming in Maude*).
- **`S2` (`DOI:10.1017/S147106841200004X/citations`, `HTTP 200`):** **`3/3`** (`1808.07401`, `WFLP'18`, `Escobar'14`) — closes G2's `S2 429` on `1203.2431`.
- **`OCv2`:** `1/1` (`EPTCS.173.7`, covered in G2).

## 2. Full-Text OA PDF Scan & Priority Thesis / Tech-Report Checks
- **`antoy_1808.07401.pdf` (`arXiv:1808.07401`, 2018, 17 pp., `48,034` chars):** scanned in full via Swift `PDFKit` — **Clean.** Explicitly states on p. 5 fn. 3 that their notion of plural function differs from Riesco & Rodríguez-Hortalá `[22]`; `0` hits on `CSubst`, `πCRWL`, `piCRWL`, `closedness`, `closed under`, `conjecture`, or `FSTTCS'08`.
- **Priority residual checks (per `#2257`, no bot/SPA bypass):**
  1. **Juan Rodríguez-Hortalá (2010) UCM Ph.D. Thesis** (*Programación con indeterminismo: un enfoque basado en reescritura*): `docta.ucm.es/rest/bitstream/handle/20.500.14352/32516/T32516.pdf?sequence=1&isAllowed=y` -> **`HTTP 404`**; `eprints.ucm.es/id/eprint/11736/1/T32516.pdf` -> **timeout**. No alternate direct OA mirror found via web search.
  2. **Tech. Rep. `SIC-9/11`** (Adrián Riesco & Juan Rodríguez-Hortalá, Nov. 2011, *"Singular and Plural Functions for Functional Logic Programming: Detailed Proofs"*, UCM): exact title confirmed via Cambridge/TPLP references; **no open PDF URL located** on `ucm.es`/`fdi.ucm.es`/`sip.ucm.es`. *(High-value residual noted explicitly — companion proof report to `arXiv:1203.2431v1`, which omits `CSubst_⊥^?`-closedness.)*
  3. **Tech. Rep. `SIC-10/08` (`[19]`)**: internal UCM TR; **no open PDF URL located** via web search (predates/accompanies *FSTTCS 2008*).
  4. **Michael Hanus (2013) `tr-1304-bericht.pdf`** (*Adding Plural Arguments to Curry Programs*, *ICLP'13 TPLP Online Supp.*): `macau.uni-kiel.de` served Anubis bot-check HTML (`"Making sure you're not a bot!"`, **not bypassed**). Web summary confirms program transformation adding `Plural` type annotations to Curry/PAKCS (call-time choice), not proving `CSubst_⊥^?`-closedness of `πCRWL`.
  5. **`Velasco Suárez (2019)` & `Estévez Martín (2015)` UCM theses:** `eprints.ucm.es` returned Angular SPA HTML (**not bypassed**).

## 3. Local Dedup & Mandatory Registries
- **`tools/novelty_grep.py`:** `0` lines across `0/682` files.
- **`tools/isitsolved_watch.py`:** `{}`, `{}`, `{}`, `{}`.
- **`lefttosolve.com/api/search` (`HTTP 200`):** `"CRWL"` `0`; `"plural semantics"` `1` unrelated (*Theories of truth*).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `"CRWL plural semantics"` `0`.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`):** `526` `<loc>` entries, `0` hits on `rodriguez/hortala/crwl/picrwl/plural/1764`.
- **`zenodo.org/api/records` (`HTTP 200`):** `2` unrelated (`molecular convergence`, *Verification of CRWL Programs with Rewriting Logic*).
- **`api.datacite.org/dois` (`HTTP 200`):** `0`.
- **`api.archives-ouvertes.fr/search/` (HAL, `HTTP 200`):** `5` (`inria-00408964` = `0908.0494` scanned clean in G2 + 4 unrelated).
- **`api.figshare.com/v2/articles/search` (`HTTP 200`):** `0`.
- **`api.github.com/search/{repositories,issues}` (`HTTP 200`):** `0` issues; `3` unrelated bioinformatics/student repos matching `csubst`.
- **`export.arxiv.org/api/query` (`HTTP 200`):** `1/1` (`0908.0494v1`, scanned clean in G2).

## 4. Fresh Web Searches (7 queries)
Checked `T32516.pdf` / `Programación con indeterminismo`, `SIC-9/11` (*Detailed Proofs*), `SIC-10/08`, `CSubst`/`πCRWL`, `Adding Plural Arguments to Curry Programs`, `A Natural Implementation of Plural Semantics in Maude` / `PEPM'10`, and `fdi.ucm.es`/`sip.ucm.es`. Zero prior proofs of `CSubst_⊥^?`-closedness surfaced.

## 5. Disclosed Residuals (Prominent)
- **Unread priority documents (not bypassed / unavailable):**
  1. **Juan Rodríguez-Hortalá (2010) UCM Ph.D. thesis** (`T32516.pdf`: `docta.ucm.es` `404`, `eprints.ucm.es` timeout).
  2. **Tech. Rep. `SIC-9/11`** (Riesco & Rodríguez-Hortalá, Nov. 2011, *Singular and Plural Functions for Functional Logic Programming: Detailed Proofs* — no open PDF found).
  3. **Tech. Rep. `SIC-10/08`** (`[19]` — no open PDF found).
  4. **Hanus (2013) `tr-1304-bericht.pdf`** (`macau.uni-kiel.de` Anubis bot challenge, not bypassed).
- **Unread paywalled / SPA citers:** `ENTCS'10` (`10.1016/j.entcs.2010.08.039`), `PEPM'10` (`10.1145/1706356.1706373`), `ICTAC'12` (`10.1007/978-3-642-32943-2_10`), `Escobar'14` (`10.1007/978-3-642-54624-2_16`), `Velasco Suárez'19` & `Estévez Martín'15` (UCM Angular SPA).
- **`OA TPLP'14` index gap (`5/6`)**; **`DBLP` PoW** skipped.
