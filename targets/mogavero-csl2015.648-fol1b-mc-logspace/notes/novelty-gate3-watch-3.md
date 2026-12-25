# Gate 3 Final Novelty Audit — `mogavero-csl2015.648-fol1b-mc-logspace`

- **Reviewer:** `watch-3` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-1`, and blind Pro auditor `audit-3`)
- **UTC:** `2026-12-25T09:38:10Z`
- **Verdict:** **`PASS`** — `0` prior `L`/`ALOGTIME`/`BFVP`/`NC^1` model-checking bounds for `FOL[1b]` found. Closed Gate 2's **`OpenAlex`** residual (`W2252339295 14/14` + `arXiv:1404.1531 W1572857229 1/1`, `rem=736`), **downloaded & `PDFKit`-scanned Marco Voigt (2019) PhD thesis in full** (`tel-02406821v1`, **344 pp., `1,081,080` chars — Gate 2's `403` residual CLOSED, clean!**), and **scanned Hongkai Yin (2026)** (`arXiv:2607.12970`, newly surfaced 2026 citer absent from `S2`, **`138,674` chars, clean!**).

## 1. Primary Source Verification

- **Journal VoR:** Fabio Mogavero & Giuseppe Perelli, *"Binding Forms in First-Order Logic"*, *CSL 2015*, *LIPIcs* **41**:648–665 (`doi:10.4230/LIPIcs.CSL.2015.648`, `CC-BY 3.0`, pure OA; preprint `arXiv:1404.1531v2`). Verbatim §3 p. 657 open question verified in Gate 2 and `AUDIT.md`.

## 2. Citation Graph & Newly Closed Full-Text OA Scans

- **`OpenAlex` (`rem=736`):**
  - `doi:10.4230/LIPIcs.CSL.2015.648` -> `W2252339295`, `cited_by_count=14` -> **`14/14` returned** (covering all 10 distinct Gate 2 `S2` works plus 3 new records: **#1 Yin 2026**, **#6 Bouyer–Schröder 2022** *FoSSaCS* proceedings volume, **#10 Voigt 2019** thesis, and a duplicate entry for Bova–Mogavero 2017):
    - **CLOSED — Marco Voigt (2019)**, *Decidable fragments of first-order logic and of first-order linear arithmetic with uninterpreted predicates* (PhD thesis, `doi:10.22028/d291-28428`, **`https://inria.hal.science/tel-02406821v1/document`**, `HTTP 200`, `2,734,651 B`, **344 pp., `1,081,080` chars, `PDFKit`-scanned clean**): `FOL[1b]=0`, `logspace=0`, `alogtime=0`, `bfvp=0`, `nc^1=0` (satisfiability of separated/prefix fragments only).
    - **CLOSED — Hongkai Yin (2026)**, *Complexity and Expressivity of the Uniform Fluted Fragment* (`doi:10.1007/978-3-032-32592-1_8` Springer `503` stopped; preprint **`https://arxiv.org/html/2607.12970`**, `138,674` chars, **scanned clean**): `mogavero=0`, `fol[1b]=0`, `binding form=0`, `logspace=0`, `alogtime=0`, `bfvp=0`, `model-check=0`.
  - `arXiv:1404.1531` -> `W1572857229`, `cited_by_count=1` -> **`1/1`**: **Giuseppe Perelli (2015)** PhD thesis, *Logics for Multi-Agent Systems Verification* (`doi:10.6092/unina/fedoa/10094`; SSL handshake timeout, not retrievable).
- **`OpenCitations` (`OCv2`, `10.4230/LIPIcs.CSL.2015.648`):** `HTTP 200`, `2/2` (same as G2).
- **`Semantic Scholar`:** Gate 2 closed `S2 12/12` (10 distinct works scanned clean in G2).

## 3. Mandatory Registries & Local Dedup

- **`tools/novelty_grep.py "CSL.2015.648" "FOL[1b]" "1404.1531"`:** `# 0 lines across 0/677 files in 0.08s`.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'CSL.2015.648'` -> `{}`; `'Binding Forms in First-Order Logic'` -> `{}`.
- **`lefttosolve.com`:** `'CSL.2015.648'` (`2`), `'FOL[1b]'` (`4`) — fuzzy noise.
- **`hexagonmath.org`:** `0` across both queries.
- **`mathdiscoveries.org/sitemap.xml`:** `hits=[]`.
- **`Figshare` (`POST`):** `"CSL.2015.648"` (`29398538`, unrelated editing copies), `"FOL[1b]"` (`[]`).
- **`Zenodo`:** `"CSL.2015.648"` (`0`), `"FOL[1b]"` (`1`: `2618373`, *Review of the Australian Cyllodini* beetles — verified).
- **`DataCite`:** `"CSL.2015.648"` (`0`), `"FOL[1b]"` (`235`, manuscript folio noise).
- **`HAL`:** `0` across both queries.
- **`GitHub Issues`:** `"CSL.2015.648"` (`0`), `"FOL[1b]"` (`25`, top 3 inspected: `srophe/britishLibrary-data` manuscript folio `fol. 1b` — unrelated).
- **`arXiv API`:** `HTTP 200`, `1` entry (`1404.1531v2`, self).

## 4. `search_web` Queries (2 fresh queries, both clean)

1. `"Binding Forms in First-Order Logic" "Mogavero" ("2023" OR "2024" OR "2025" OR "2026" OR "LOGSPACE" OR "BFVP" OR "NC1")` -> only `CSL 2015` itself.
2. `"FOL[1b]" "model checking" OR "P-hard" OR "PTime" OR "logspace"` -> no `L`/`BFVP`/`NC^1` bound found.
3. `"Complexity and Expressivity of the Uniform Fluted Fragment" "Yin" ...` -> led to `arXiv:2607.12970` (scanned clean above).

## 5. Disclosed Residuals

1. **`Giuseppe Perelli (2015)` PhD thesis (`doi:10.6092/unina/fedoa/10094`):** SSL handshake timeout.
2. **`Bova–Mogavero LICS 2017` (`10.1109/LICS.2017.8005073`):** IEEE paywall (search summary indicates `FOL[CB]` / Herbrand satisfiability scope, not `FOL[1b] MC`).
3. **`Benerecetti–Mogavero–Peron` *I&C 2023* (`10.1016/j.ic.2023.105081`):** paywalled journal extension of `LIPIcs.TIME.2022.14` (conf VoR scanned clean in G2).
4. **`Bouyer–Schröder (2022)` (*FoSSaCS 2022*, `10.1007/978-3-030-99253-8`):** paywalled Springer proceedings volume.
5. **`Yin (2026)` Springer VoR (`10.1007/978-3-032-32592-1_8`):** `HTTP 503` (stopped; preprint `arXiv:2607.12970` scanned clean above).
6. **`DBLP` and `ECCC` (maintenance):** skipped.
