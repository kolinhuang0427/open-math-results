# Gate 3 Novelty Audit — `chatterjee-1504.08259-ted-fixed-nfa-conp`

- **Reviewer:** `watch-2` (independent of author `audit-4`, Gate 1 `check-1`, Gate 2 `watch-4`, and blind Pro auditor `audit-2`)
- **Date (UTC):** `2026-12-25T15:33Z`
- **Verdict:** **`PASS`** (no prior resolution of Conjecture 3.9 found; G2's `CR`/`S2` `429` residuals closed; `6` new OA PDFs / `173` pp. scanned clean; ready to publish with disclosed residuals below)
- **Target:** Krishnendu Chatterjee, Thomas A. Henzinger, Rasmus Ibsen-Jensen, and Jan Otop, *"Edit Distance for Pushdown Automata"*, *Logical Methods in Computer Science* **13(3:23)** (2017), pp. 1–23 (`doi:10.23638/LMCS-13(3:23)2017`, `arXiv:1504.08259v4`; extending ICALP 2015, LNCS 9135, pp. 121–133, `doi:10.1007/978-3-662-47666-6_10`).
- **Statement:** Section 3.3, **Conjecture 3.9** (p. 11) — *"The variant of $\mathrm{TED}(\mathrm{PDA}, \mathrm{NFA})$, in which the threshold is given in binary and $\mathrm{NFA}$ is fixed, is in $\mathrm{PTime}$."* Target claims **FALSE unless $\mathrm{P} = \mathrm{NP}$** ($\mathrm{coNP}$-hard for $\mathrm{PDA} \to$ fixed $3$-state complete DFA $a^*b^*$, and even for complete total $\mathrm{DPDA} \to$ fixed $4$-state complete DFA $\{0,1\}^* a^* b^*$).

## 1. Citation Graphs (`CR` & `S2` Closed from Gate 2!)

- **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`api.crossref.org`, closed G2 `429`):**
  - `10.23638/LMCS-13(3:23)2017`: `HTTP 200`, `ref_by = 0`, `update_to = None`.
  - `10.1007/978-3-662-47666-6_10` (ICALP 2015): `HTTP 200`, `ref_by = 6`, `update_to = None`.
  - `10.15479/at:ist-2015-334-v1-1`: `HTTP 404`.
- **Semantic Scholar (`api.semanticscholar.org`, closed G2 `429`):**
  - `DOI:10.23638/LMCS-13(3:23)2017`: `HTTP 200`, **`cc = 14`, `n = 14`**.
  - `ARXIV:1504.08259`: `HTTP 200`, **`cc = 14`, `n = 14`** (identical 14-item set):
    1. Day, Fleischmann, Kosche, Koß, Manea & Siemer (2020/STACS 2021, `arXiv:2007.09192`; JCSS 2025 `10.1016/j.jcss.2025.103681`), *The Edit Distance to $k$-Subsequence Universality* — arXiv preprint **PDFKit-scanned clean** below (`JCSS` PDF `HTTP 403`).
    2. Kosche, Koß, Manea & Siemer (RP 2021 / FI 2022, `arXiv:2108.13968`, `10.46298/fi.9221`), *Absent Subsequences in Words* — **PDFKit-scanned clean** below.
    3. Michaliszyn & Otop (FSTTCS 2017, `arXiv:1710.04490`, `10.4230/LIPIcs.FSTTCS.2017.42`), *Average Stack Cost of Büchi Pushdown Automata* — **PDFKit-scanned clean** below.
    4. Alvarez-Carmona, Franco-Salvador & Villatoro-Tello (2015/2018, `arXiv:1805.11611`, `10.3233/JIFS-169483`), *Semantically-informed distance and similarity measures for paraphrase plagiarism identification* — **PDFKit-scanned clean** below.
    5. Michaliszyn & Otop (MFCS 2025, `10.4230/LIPIcs.MFCS.2025.77`), *Minimization of Deterministic Finite Automata Modulo the Edit Distance* — scanned clean in Gate 2 (`watch-4`: `17` pp., `55,440` chars, bib `[8]` only).
    6. Okhotin & Salomaa (CSR 2017, `10.1007/978-3-319-58747-9_23`; TCS 2019, `10.1016/j.tcs.2019.03.005`), *Edit Distance Neighbourhoods of Input-Driven Pushdown Automata* — closed (`TCS` ScienceDirect `BRONZE` URL returned `HTTP 403`, not bypassed; secondary info confirms closure of IDPDAs under edit-distance neighborhoods).
    7. Cheon, Han, Ko & Salomaa (DLT 2019, `10.1007/978-3-030-24886-4_9`), *The Relative Edit-Distance Between Two Input-Driven Languages* — closed (input-driven languages).
    8. Geffert, Bednárová & Szabari (DLT 2019, `10.1007/978-3-030-24886-4_8`), *Input-Driven Pushdown Automata for Edit Distance Neighborhood* — closed (IDPDA neighborhoods).
    9. Ng, Rappaport & Salomaa (DLT 2017, `10.1007/978-3-319-62809-7_21`), *Relative Prefix Distance Between Languages* — closed (prefix distance).
    10. Ng, Rappaport & Salomaa (2017, `10.1007/978-3-319-46376-6_6`), *Descriptional Complexity of Error Detection* — closed (DFA state complexity of error neighborhoods).
    11. Igbinovia & Křupka (2018, `10.1109/POWERCON.2018.8601619`), *Computational Complexity of Algorithms for Optimization of Multi-Hybrid Renewable Energy...* — closed, unrelated power systems paper.
    12. Hofman & Skrzypczak (eds., 2019, `10.1007/978-3-030-24886-4`), *DLT 2019 proceedings volume* (contains items 7 & 8 above).
- **OpenCitations v2 (`HTTP 200`):** both `10.23638/LMCS-13(3:23)2017` and `10.1007/978-3-662-47666-6_10` returned `n = 5` (unchanged from G2; all subsumed by `S2` `14/14` above).

## 2. Full-PDF `PDFKit` Scans (`watch-2`, `6` New OA PDFs / `173` pp. / `490,326` chars)

All temporary files under `/tmp/chat_g3*` were removed after scanning.

| PDF | Pages | Chars | Regex Hits & Clearance |
|---|---:|---:|---|
| `arXiv:2007.09192` (Day et al., STACS 2021) | `39` | `114,531` | `0` hits |
| `arXiv:2108.13968` (Kosche et al., RP 2021) | `42` | `119,047` | `5` hits (`Proposition 3.9` unrelated; bib `[79]` ICALP 2015 only) |
| `arXiv:1710.04490` (Michaliszyn & Otop, FSTTCS 2017) | `15` | `57,503` | bib `[3]` (`1504.08259`) only |
| `arXiv:2605.09668` (*Asymptotic Hausdorff and Language Similarity*, May 2026) | `45` | `108,875` | `3` hits (`Theorem 3.9` pseudo-metric; cites Henzinger–Otop–Samanta Lipschitz robustness only; p. 32 fixed-NFA Hausdorff inclusion distinct) |
| `arXiv:2007.08179` (*String Sanitization Under Edit Distance*) | `19` | `58,580` | `0` hits |
| `arXiv:1805.11611` (Alvarez-Carmona et al., paraphrase plagiarism) | `13` | `31,790` | `4` hits (bib `[6]` `1504.08259` only) |
| **G3 Subtotal (`watch-2`)** | **`173`** | **`490,326`** | **clean** |
| **G2 Subtotal (`watch-4`: `mbe-19-06-255` `18`p + `LIPIcs.MFCS.2025.77` `17`p)** | **`35`** | **`100,953`** | **clean** |
| **Combined G2+G3 Total (`8` OA PDFs)** | **`208`** | **`591,279`** | **clean** |

## 3. Registries, Trackers, GitHub & Web Search

- **`arXiv API` (`HTTP 200`):** `id_list=1504.08259` still `v4` (`2017-09-22`); `all:"edit distance" AND all:"context-free" AND (all:"regular" OR all:"DFA" OR all:"NFA")` returned `2` (`2007.08179v2`, `2605.09668v1`, both scanned clean above); `all:"threshold edit distance"` returned `2` (`2406.04390v1`, `2612.19111v1`, unrelated); `all:"edit distance" AND all:"pushdown" AND all:"coNP"` returned `0`.
- **`GitHub` (`facebookresearch/atlas-lean#33363` independently re-verified via API, `HTTP 200`):** `state=open`, `merged=False`, `updated_at=2026-12-11T04:45:31Z`, title *"Expand undecidability of threshold edit distance to deterministic pushdown automata"*; `body_has_3.9: False`, `has_Conjecture_3: False`, `has_a*b*: False` (covers `threshold-edit-distance-to-deterministic-pushdown` undecidability, not Conjecture 3.9).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs, `0` real hits (`ted-` matched substrings in `nested`/`uncorrelated`/`oriented`).
- **`palomar_148.xml`:** `0` real hits (`otop` matched `parallelotope`/`isotopic`).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `1504.08259`, `LMCS-13(3:23)`, `pushdown edit distance` -> `0`; `threshold edit distance` -> `4` unrelated fuzzy hits (top: `89549489e974` seven-colour extension bounds).
- **`hexagonmath.org` (`/api/v1/works?q=`):** `edit distance pushdown`, `threshold edit distance`, `1504.08259` -> all `HTTP 200`, `n = 0`.
- **`zenodo.org`:** `"1504.08259"`, `"Edit Distance for Pushdown Automata"` -> `0`.
- **`datacite.org`:** `"1504.08259"` -> `0`; `"threshold edit distance"` -> `1` (`arXiv:2111.02336`, *An Improved Algorithm for The $k$-Dyck Edit Distance Problem*, unrelated).
- **`HAL`:** `"Edit Distance for Pushdown Automata"`, `"threshold edit distance"` -> `numFound = 0`.
- **`tools/novelty_grep.py`:** `2` lines matched `Ibsen-Jensen` (`watch-3/arxiv-recent.md:565` = `2612.28612v1` concurrent stochastic games; `watch-3/oa-recheck-batchA-2026-12-21.md:2144` = `10.1007/s10703-021-00373-5` quantitative verification) — both unrelated.
- **`search_web` (`5` fresh alternative-phrasing / OA-hunt queries):**
  1. `"edit distance" "context-free" "fixed regular" OR "fixed DFA" OR "fixed NFA" "coNP" OR "binary"` — only `FED` results from Chatterjee et al. (2017).
  2. `"Edit Distance Neighbourhoods of Input-Driven Pushdown Automata" pdf OR utu.fi OR okhotin` — CSR 2017 / TCS 2019 (IDPDA closure only; no OA PDF surfaced).
  3. `"Relative Prefix Distance Between Languages" OR "Descriptional Complexity of Error Detection" "Salomaa" pdf OR cs.queensu.ca` — prefix distance / error-detection state complexity only.
  4. `"The Relative Edit-Distance Between Two Input-Driven Languages" OR "Edit Distance for Pushdown Automata" "coNP" OR "NP-hard" OR "PTime"` — DLT 2019 input-driven languages & Chatterjee et al. (2017).
  5. `"Chatterjee" "Ibsen-Jensen" "Otop" "Conjecture 3.9" OR "binary" "threshold" "edit distance"` — only `arXiv:1504.08259` statement.

## 4. Disclosed Residuals

1. **`OpenAlex` not queried:** `HTTP 429 Retry-After=50958` daily cooldown until `~2026-12-26T04:40Z`.
2. **`ScienceDirect` `HTTP 403` (not bypassed):** `10.1016/j.tcs.2019.03.005` (`Okhotin & Salomaa`, `BRONZE`) and `10.1016/j.jcss.2025.103681` (`Day et al.`, `HYBRID` — arXiv preprint `2007.09192` scanned clean above).
3. **Closed conference/journal citers not full-PDF scanned:** `Okhotin–Salomaa CSR'17`, `Cheon–Han–Ko–Salomaa DLT'19`, `Geffert–Bednárová–Szabari DLT'19` (& `TCS'22` hop-2), `Ng–Rappaport–Salomaa DLT'17` & `2017`, `Igbinovia–Křupka 2018` (power systems), and `DLT'19` proceedings volume.
4. **Anubis PoW / closed databases (not bypassed/queried):** `DBLP`, `ECCC`, MathSciNet, zbMATH.
5. **`IST` repository DOI `10.15479/at:ist-2015-334-v1-1`:** `CR` returned `HTTP 404` (covered by `OCv2` in G2).
