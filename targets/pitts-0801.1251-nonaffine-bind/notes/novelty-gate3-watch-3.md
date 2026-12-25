# Gate 3 Final Novelty Audit — `pitts-0801.1251-nonaffine-bind`

- **Reviewer:** `watch-3` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-1`, and blind Pro auditor `audit-5`)
- **UTC:** `2026-12-25T09:57:35Z`
- **Verdict:** **`PASS`** — `0` prior proofs or disproofs of Example 5.11 (*LMCS* **4**(1:4):1–33, 2008, p. 21, eqs. (5.16)/(5.17)) found. Closed Gate 2's **`OpenAlex`** (`W2028731306 8/8` of `10`, merging VoR + `arXiv:0801.1251`), **`GitHub`**, and **`arXiv API`** residuals, **and downloaded + `PDFKit`-scanned `Lakin & Pitts (2013)` (*JFP*, 43 pp. — Gate 2's #1 unread residual!) and `Ancona–Giannini–Zucca (2018)` (`LIPIcs.TYPES.2015.4`, 29 pp. — new OA citer!) clean**, bringing total full-text verified works to **`5/8` OA citers + `Lakin 2010` Ph.D. thesis (`TR-772`, 171 pp.)**.

## 1. Primary Source Verification

- **Journal VoR:** Andrew M. Pitts & Mark R. Shinwell, *"Generative Unbinding of Names"*, *LMCS* **4**(1:4):1–33 (2008), `doi:10.2168/LMCS-4(1:4)2008`, `arXiv:0801.1251v2` (`CC-BY-ND 2.0`, pure OA). Verbatim Example 5.11 / eqs. (5.16)–(5.17) / Theorem 2.4 numbering verified in Gate 2 and Pass-2 `AUDIT.md`.

## 2. Citation Graph & Newly Closed Full-Text OA Scans

- **`OpenAlex` (`W2028731306`, `rem=711`):** Both `doi:10.2168/LMCS-4(1:4)2008` and `arXiv:0801.1251` resolve to `W2028731306` (`cited_by_count=10`, `filter=referenced_works:W2028731306&per_page=100` returned **`8/8`**, `2/10` index gap disclosed).
- **`OpenCitations` (`OCv2`, `10.2168/LMCS-4(1:4)2008`):** `HTTP 200`, `5/5` (subset of `OA 8/8`).
- **2 newly downloaded & `PDFKit`-scanned OA PDFs (both clean):**
  1. **CLOSED — `Lakin & Pitts (2013)`** (*JFP* 23(6):658–700, `10.1017/s0956796813000245`, Cambridge Core `HTTP 200`, `396,599 B`, **43 pp., `132,439` chars**): `non-affine=0`, `affine=0`, `5.11|5.10=0`, `ord=0`, `generative unbinding=1` (bibliography ref only). **Clean.**
  2. **CLOSED — `Ancona, Giannini & Zucca (2018)`** (`LIPIcs.TYPES.2015.4`, *Constrained Polymorphic Types for a Calculus with Name Variables*, `HTTP 200`, `752,704 B`, **29 pp., `79,647` chars**): `non-affine=0`, `affine=0`, `5.11|5.10=0`, `ord=0`, `generative unbinding=1` (bibliography ref `[13]` only). **Clean.**
- Combined with Gate 2's full-text OA scans (`Lepigre & Raffalli 2018` `1807.01872`, `Pitts 2011` `howmho.pdf`, `Lakin & Pitts 2009` `residb.pdf`, `Lakin 2010` Ph.D. thesis `UCAM-CL-TR-772` 171 pp.), **`6` unique citing works** are full-text verified clean.

## 3. Mandatory Registries & Local Dedup

- **`tools/novelty_grep.py "0801.1251" "LMCS-4(1:4)2008" "Generative Unbinding" "exa:conjecture"`:** `# 0 lines across 0/677 files in 0.08s`.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'0801.1251'` -> `{}`; `'Generative Unbinding of Names'` -> `{}`.
- **`lefttosolve.com`:** `'0801.1251'` (`0`), `'LMCS-4(1:4)2008'` (`314`, fuzzy noise).
- **`hexagonmath.org`:** `0` across both queries.
- **`mathdiscoveries.org/sitemap.xml`:** `hits=[]`.
- **`Figshare` (`POST`):** `"0801.1251"` (`27186684`, unrelated medical data), `"Generative Unbinding of Names"` (`[]`), `"LMCS-4(1:4)2008"` (`[]`).
- **`Zenodo`:** `0` across all 3 queries.
- **`DataCite`:** `"0801.1251"` (`0`), `"Generative Unbinding of Names"` (`1`, `10.48550/arxiv.0801.1251` — self), `"LMCS-4(1:4)2008"` (`0`).
- **`HAL`:** `0` across all 3 queries.
- **`GitHub Issues`:** `0` across all 3 queries.
- **`arXiv API`:** `HTTP 200`, `4` entries (`0801.1251v2` self + 3 unrelated physics/bio "unbinding" papers).

## 4. `search_web` Queries (3 fresh queries, all clean)

1. `"Contextual equivalence for inductive definitions with binders..." "Lakin" "Pitts" ...` -> confirmed *JFP* 2013 (full PDF scanned above).
2. `"Generative Unbinding of Names" ("2019" OR ... OR "2026") OR "5.11" OR "non-affine"` -> only `0801.1251` itself.
3. `"Extensions of nominal terms" "Mulligan" ...` -> Heriot-Watt 2011 thesis on nominal/permissive nominal terms (no public PDF located).

## 5. Disclosed Residuals

1. **`Dominic Mulligan (2011)` Ph.D. thesis** (*Extensions of nominal terms*, Heriot-Watt Univ., `OA #6`, no DOI/OA URL): distinct topic (nominal & permissive nominal terms), unread full text.
2. **`Ancona, Giannini & Zucca (2016)`** (*ENTCS*, `10.1016/j.entcs.2016.03.003`, `OA #3`): Elsevier redirect, unread (same authors' `LIPIcs.TYPES.2015.4` scanned clean above).
3. **`OA` `2/10` index gap**, **`Semantic Scholar`** not re-queried (cooling `429`), **`DBLP`/`ECCC`** skipped.
