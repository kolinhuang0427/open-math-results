# Gate 3 Final Novelty Audit — `preugschat-1303.5956-tlxf-complexity`

- **Reviewer:** `watch-3` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2`, and blind Pro auditor `audit-4`)
- **UTC:** `2026-12-25T10:30:31Z`
- **Verdict:** **`PASS`** — `0` prior `PSPACE`-completeness proofs for the $\{\mathsf{X}, \mathsf{F}\}$-fragment of LTL (*LMCS* **9**(2:08):1–22, 2013, §10 Open Problem (1), p. 21) found. Closed Gate 2's **`OpenAlex`**, **`S2`**, **`arXiv API`**, **`DataCite`**, and **`Zenodo`** residuals with **100% (`5/5`) full-text `PDFKit` scans of every citing paper in BOTH `OpenAlex` (`W2088503271 5/5`) AND `Semantic Scholar` (`5/5`)** (`115 pp.` total, all `{X,F}=0`, `locally testable/LJ1=0`), plus `OA FoSSaCS'12 W2160423234 3/3`.

## 1. Primary Source Verification

- **Journal VoR:** Sebastian Preugschat & Thomas Wilke, *"Effective Characterizations of Simple Fragments of Temporal Logic Using Carton–Michel Automata"*, *LMCS* **9**(2:08):1–22 (2013), `doi:10.2168/LMCS-9(2:8)2013`, `CC-BY-ND 2.0`, pure OA (note `arXiv API` lists `1303.5956v2`, `TARGET.md` cites `v1` / byte-identical *LMCS* VoR). Precursor: *FoSSaCS 2012*, `doi:10.1007/978-3-642-28729-9_9`.

## 2. Citation Graph & 100% (`5/5`) Full-Text OA PDF Scans

- **`OpenAlex` (`rem=682`):**
  - `doi:10.2168/LMCS-9(2:8)2013` & `arXiv:1303.5956` -> `W2088503271` (`cited_by_count=5`, **`5/5` returned**).
  - `doi:10.1007/978-3-642-28729-9_9` (*FoSSaCS'12*) -> `W2160423234` (`cited_by_count=3`, **`3/3` returned**: *LMCS*'13 itself, `Karmarkar–Joglekar–Chakraborty ATVA'13`, and *FoSSaCS'12* proceedings volume).
- **`Semantic Scholar` (`S2 DOI`):** `HTTP 200`, **`5/5`** (exact same 5 papers as `OA W2088503271`).
- **`OpenCitations` (`OCv2`):** `LMCS'13` -> `1/1`; `FoSSaCS'12` -> `1/1`.
- **All `5/5` citing papers downloaded & `PDFKit`-scanned clean (`115 pp.` total):**
  1. **`Henriksson & Kufleitner (2021)`** (`arXiv:2105.09291`, *DLT 2021*, **30 pp., `77,729` chars**): `{X,F}=0`, `locally testable/LJ1=0`, `PSPACE=5` ($\mathrm{FO}^2$ alternation / star-free Cho–Huynh only). **Clean.**
  2. **`Henriksson & Kufleitner (2020)`** (`arXiv:2012.01309`, *Nesting negations in $\mathrm{FO}^2$ over infinite words*, **24 pp., `66,812` chars**): `{X,F}=0`, `locally testable/LJ1=0`, `PSPACE=0`. **Clean.**
  3. **`Wilke (2017)`** (`LIPIcs.FSTTCS.2017.6`, **9 pp., `24,781` chars**): `{X,F}=0`, `locally testable/LJ1=0`, `PSPACE=0`. **Clean.**
  4. **`Preugschat & Wilke (2017)`** (`arXiv:1701.01971`, **16 pp., `43,898` chars**): `{X,F}=0`, `locally testable/LJ1=0`, `PSPACE=0`. **Clean.**
  5. **`Wilke (2016)`** (`arXiv:1609.03062`, *$\omega$-Automata*, **36 pp., `124,289` chars**): `{X,F}=0`, `locally testable/LJ1=0`, `PSPACE=2` (standard Büchi approximation & fairness model checking only). **Clean.**

## 3. Mandatory Registries & Local Dedup

- **`tools/novelty_grep.py "1303.5956" "LMCS-9(2:8)2013" "Preugschat" "TL[X,F]" "Carton-Michel"`:** `# 0 lines across 0/682 files in 0.11s`.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'1303.5956'`, `'Preugschat'`, `'Carton-Michel'` -> all `{}`.
- **`lefttosolve.com`:** `0` across `'1303.5956'` and `'Preugschat'`.
- **`hexagonmath.org`:** `0` across both queries.
- **`mathdiscoveries.org/sitemap.xml`:** `hits=[]`.
- **`Figshare` (`POST`):** `"1303.5956"` (`32569044`, predation phenotype data), `"Preugschat" "Wilke"` (`[]`), title (`[]`).
- **`Zenodo`:** `"1303.5956"` (`0`), title (`0`), `"Preugschat" "Wilke"` (`1087`, broad noise).
- **`DataCite`:** `"1303.5956"` (`0`), `"Preugschat" "Wilke"` (`2`), title (`1`).
- **`HAL`:** `0` across all 3 queries.
- **`GitHub Issues`:** `0` across all 3 queries.
- **`arXiv API`:** `HTTP 200`, `3` entries (`1303.5956v2`, `2105.09291v3`, `1701.01971v1` — all accounted for above).

## 4. `search_web` Queries (2 fresh queries, both clean)

1. `"Deciding FO2 Alternation for Automata over Finite and Infinite Words" "Henriksson" "Kufleitner" ...` -> led to `arXiv:2105.09291` (scanned clean above).
2. `"LTL" "X, F" OR "{X, F}" "fragment" "PSPACE-complete" ...` -> satisfiability/model checking results only, no `{X, F}`-definability membership proof.

## 5. Disclosed Residuals

1. **`Karmarkar, Joglekar & Chakraborty (2013)`** (*ATVA 2013*, `10.1007/978-3-319-02444-8_5`, cites *FoSSaCS'12*): paywalled Springer chapter (distinct topic: Büchi disambiguation state complexity).
2. **`Henriksson & Kufleitner (2023)`** (*IJFCS*, `10.1142/S012905412340003X`): paywalled journal version of `arXiv:2105.09291` (scanned clean above).
3. **`DBLP` and `ECCC` (maintenance):** skipped. Note `arXiv API` shows `1303.5956v2` (while `TARGET.md` cites `v1` / *LMCS* VoR).
