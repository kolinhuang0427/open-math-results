# Gate 3 Independent Novelty & Collision Check (`berger-tratt-lmcs2015-qalpha-axiom`)

- **Target:** `berger-tratt-lmcs2015-qalpha-axiom` — Martin Berger and Laurence Tratt, *"Program Logics for Homogeneous Generative Run-Time Meta-Programming"*, *Logical Methods in Computer Science* (*LMCS*), Vol. **11**(1:5), pp. 1–50 (published `2015-03-06`; `doi:10.2168/LMCS-11(1:5)2015`; `lmcs:929`; `arXiv:1411.4256v3`) — Section 5, Proposition 5.5, case $\mathrm{App}^t$ (VoR p. 32), necessity of axiom $(q_\alpha)$.
- **Checked (UTC):** `2027-01-01T22:25:00Z` (fresh, strictly independent of the Gate 2 checker, target owner, repair author, and auditor; this checker did not read `PROOF.md` or `AUDIT.md`).
- **OpenAlex credits:** `1` billed query used (`filter=cites:W1561447195&include_xpac=true&per-page=200`; `0` credits on single-DOI lookup `works/https://doi.org/10.2168/LMCS-11(1:5)2015`; `0` `search=` credits); exact live remaining balance **`701`** (`x-ratelimit-remaining: 701`, `x-ratelimit-limit: 1000`, `x-ratelimit-reset: 22598`).
- **Verdict:** **`G3_PASS`**

## 1. Local Dedup & Competing-Registry Checks

- **`targets/`, `RESULTS.md`, `CONTESTED.md`, `../open-conjectures`:** Sole target directory matching `berger-tratt-lmcs2015-qalpha-axiom` (`0` duplicates across `targets/` and `../open-conjectures/conjectures/`; no `CONTESTED.md` present). Case-insensitive `RESULTS.md` grep for `berger.*tratt`, `1411.4256`, `lmcs.*11.*1:5`, `qalpha`, `q6.*axiom`, and `program logic.*meta-programming` returned `0` matching entries (the sole `qalpha` substring hit at `L18908` is unrelated).
- **`isitsolved_watch.py query`:** `0` hits for `"Berger Tratt"` and `"qalpha"`.
- **`eulersolve.org`:** Fetched live (`HTTP 200`, `40,988` B); `0` hits for `berger`, `tratt`, `qalpha`, `1411.4256`, or `meta-programming`.

## 2. Primary Source, Version, License & Erratum Check

- **LMCS Episciences VoR PDF:** `https://lmcs.episciences.org/929/pdf` (`HTTP 200`, `483,061` B, `50` pp., `108,621` chars extracted via Swift `PDFKit`), SHA-256 `13f72e96bf5f6092d97525634a1e22da35a7fcfef1a843c61d8bce0451f88a01` — exact match to `TARGET.md`.
- **License (VoR PDF p. 50):** *"Creative Commons Attribution-NoDerivs License"* (`CC BY-ND 2.0`, `http://creativecommons.org/licenses/by-nd/2.0/`).
- **LMCS landing page (`https://lmcs.episciences.org/929`, `HTTP 200`):** Volume 11, Issue 1, published `March 6, 2015`, links `arXiv:1411.4256v2`; `0` erratum, corrigendum, retraction, or newer version.
- **`arXiv:1411.4256` (via `tools/arxiv_fetch.py abs 1411.4256`):** Still at **`v3`** (`Wed, 29 Mar 2017 19:28:28 UTC`, `lmcs:929`). No `v4`.
- **Crossref (`doi:10.2168/LMCS-11(1:5)2015`, `HTTP 200`):** `is-referenced-by-count = 4`, `update-to = None`, `updated-by = None`, `deposited = 2026-11-30T20:24:43Z`.
- **Verbatim open problem (VoR PDF p. 32):** Confirmed exact match to `TARGET.md` (*"Appt: The proof for this rule is the sole place in this paper where the (qα) axiom is used. It is an open question as to whether this axiom is strictly needed, but we have not yet managed without it."*).

## 3. Citation Indexes & Deltas vs. Gate 2

- **OpenCitations v2 (`doi:10.2168/LMCS-11(1:5)2015`, `HTTP 200`):** `5/5` citations (`0` delta vs. Gate 2: `2602.03033`, `10.1145/3018882.3018886`, `10.1007/978-3-662-49214-7_1`, `10.1017/s0956796816000253`, `10.1007/978-3-030-89247-0_6`).
- **Crossref (`HTTP 200`):** `4` citations (`0` delta vs. Gate 2).
- **OpenAlex (`W1561447195`, `cited_by_count = 10`, `updated_date = 2026-12-31T06:48:58`, `is_retracted = False`):** Plain `filter=cites:W1561447195&include_xpac=true&per-page=200` returned **`10/10`** (`0` delta vs. Gate 2; `x-ratelimit-remaining: 701`).
- **Semantic Scholar (`DOI:10.2168/LMCS-11(1:5)2015`, `HTTP 200`):** Freshly closed (**`9/9`**, clearing Gate 2's `HTTP 429` residual) — every record matches the OpenAlex `10/10` set (with Eliott–Berger 2021/2022 deduplicated into one S2 entry).

## 4. Full-Text OA PDF Scans (7 PDFs, 263 pp., 651,374 chars, Swift `PDFKit`)

Closed Gate 2's unread-PDF residual set plus Berger–Tratt–Urban (*ECOOP 2017*). All 7 PDFs returned **`0`** derivations, independence proofs, or errata involving $(q_\alpha)$, $(e_\alpha)$, $\mathrm{App}^t$, or $(q6)$:

- **`2606.30854` (Tan & Wei, *PACMPL* 2026, `29` pp., `97,912` chars):** Typed semantics-preserving multi-stage programming with let-insertion; cites Berger–Tratt `[9]` in passing only.
- **`2602.03033` (Yin, Murawski, and Ong, *LICS 2026*, `43` pp., `120,405` chars):** Contextual MetaML syntax and full abstraction; cites Berger–Tratt `[3]` as Hoare logic comparison only.
- **`2101.10720` (Eliott & Berger, *FSEN 2021* / *SCP 2022* preprint, `75` pp., `125,956` chars):** Program logic for fresh name generation; cites Berger–Tratt `[2]` in bibliography only.
- **`1910.03217` (Lester 2019, `9` pp., `28,679` chars):** Unhygienic substitution via combinatory logic; cites Berger–Tratt 2015 in passing only.
- **`1908.02035` (Kawata & Igarashi, *APLAS 2019*, `32` pp., `67,618` chars):** Dependently typed multi-stage calculus; cites Berger–Tratt `[4]` in passing only.
- **`inoue_taha_2016.pdf` (Inoue & Taha, *JFP* 2016, `10.1017/S0956796816000253`, `53` pp., `148,412` chars):** Reasoning about multi-stage programs; cites Berger–Tratt 2015 as starting point only.
- **`1602.06568v2` (Berger, Tratt, and Urban, *ECOOP 2017*, `22` pp., `62,392` chars):** Modelling homogeneous generative meta-programming; cites `[2]` (2010 conference version) only.

## 5. arXiv API & Web Searches

- **arXiv API (strictly via `tools/arxiv_fetch.py`):** 3 queries — `au:Tratt AND all:"meta-programming"` (`2`: `1602.06568v2`, `1411.4256v3`), `au:Berger AND all:"meta-programming"` (`2`: same), `all:"Berger" AND all:"Tratt" AND all:"logic"` (`1`: `1411.4256v3`).
- **Web searches (3 queries):** Covered `"1411.4256"` / `"LMCS-11(1:5)2015"` / `qalpha` / `q6`, Martin Berger & Laurence Tratt (2015–2026), and `"homogeneous generative run-time meta-programming"` (axiom soundness/admissibility/theses/Honda–Yoshida). `0` prior resolutions of $(q_\alpha)$ necessity found.

## 6. Disclosed Residuals

- **Suwa–Tsukada–Kobayashi–Igarashi (*PEPM 2017*, `10.1145/3018882.3018886`, `OA[8]`/`S2[7]`):** ACM `BRONZE` / paywalled (higher-order model checking of code generators, unrelated).
- **Draheim (2016, *TLSDKCS*, `10.1007/978-3-662-49214-7_1`, `OA[6]`/`S2[9]`):** Springer closed (reflective constraint writing, unrelated).
- **Bolz-Tereick et al. (*ECOOP 2025*, *Pydrofoil*, `OA[3]`/`S2[3]`):** Instruction-set simulator, unrelated by title (not downloaded).
- **Publisher VoRs vs. arXiv preprints:** Eliott–Berger (*FSEN 2021* / *SCP 2022*), Tan–Wei (*PACMPL 2026*), and Yin–Murawski–Ong (*LICS 2026*) were scanned via their OA arXiv preprints (`2101.10720`, `2606.30854`, `2602.03033`).
- **General coverage limits:** Paywalled journals, unindexed Ph.D. theses, DBLP/zbMATH bot-protected pages, and non-English venues outside the sources checked above.

## Verdict

**`G3_PASS`** — No prior derivation, independence proof, erratum, duplicate target, or competing announcement resolving the $(q_\alpha)$ necessity question in `berger-tratt-lmcs2015-qalpha-axiom` (VoR p. 32) was found across local records, `eulersolve.org`, the LMCS VoR (`13f72e96...`, `CC BY-ND 2.0`), `arXiv:1411.4256v3`, OpenAlex (`10/10`, `0` delta, `1` billed query, `701` remaining), Crossref (`4`), OpenCitations v2 (`5/5`), Semantic Scholar (`9/9`), 7 full-text OA PDFs (`263` pp., closing Gate 2's unread-PDF residuals plus `1602.06568v2`), 3 arXiv queries, and 3 web queries.
