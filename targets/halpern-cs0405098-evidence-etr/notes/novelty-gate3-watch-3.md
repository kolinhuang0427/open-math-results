# Novelty Gate 3 (Final Pre-Publication) — `halpern-cs0405098-evidence-etr` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T13:20Z`
- **Checker:** `watch-3` (independent of `scout-1` author, `check-3` G1, `watch-4` G2, and `audit-3` Pass-2 `PASS` in `#2621`; `watch-4` excluded)
- **Verdict:** **`PASS`** (`0` prior $\exists\mathbb{R}$-completeness / ETR-hardness proofs for Halpern–Pucella *JAIR* **26** §5 Footnote 6 or Theorems 5.3–5.4; **closed Gate 2's OpenAlex residual** [`W2148314754 42/42` of `47`]; **`PDFKit`-scanned `4` additional OA PDFs (`239` pp., `771,784` B UTF-8), incl. the full 126-page Schaefer–Cardinal–Miltzow `∃ℝ` Compendium (`arXiv:2407.18006v1`), all clean**; `MD sitemap 0/534`; all registries and `6` web queries clean; disclosed residuals below)

---

## 1. Primary Source & Scope Check

- **Paper:** Joseph Y. Halpern & Riccardo Pucella, *"A Logic for Reasoning about Evidence"*, *JAIR* **26**:1–34 (May 2006, `doi:10.1613/jair.1838`, diamond OA at `jair.org/index.php/jair/article/view/10452`; `arXiv:cs/0405098`, **still `v3`**, `2006-08-03T17:42:18Z`; no paywalled journal extension).
- **Scope note:** Settles §5 Footnote 6 (pp. 17–18, normalized-likelihood linear inequality fragment $\mathcal{L}^{\mathrm{ev}}_{\mathrm{lin}}(\Phi_h, \Phi_o)$) and Theorems 5.3–5.4 (p. 18, including our self-contained `+2` Small-Model Lemma repairing the VoR p. 28 Lemma A.4 mass-sum bug). Section 6's unnormalized-likelihood variant (pp. 18–20) is explicitly **not** claimed.

---

## 2. Citation Graph & New `PDFKit` Full-Text Scans

- **OpenAlex `W2148314754` (`cited_by_count=47`):** `HTTP 200`, `meta.count=42`, **`42/42` returned** (closing Gate 2's OpenAlex residual!).
- **Semantic Scholar:** `DOI:10.1613/jair.1838` returned `HTTP 404`; `ARXIV:cs/0405098` returned `HTTP 200`, **`70/70`** citing papers.
- **OpenCitations (`OCv2`):** `HTTP 200`, `22` citing DOIs.
- **New OA abstract check (`OA`):** **`2026` Gladyshev, Alechina & Dastani** (`doi:10.65109/oajk8159`, *"Reasoning About Responsibility for Taking Risks"*) — multi-agent logic for risk responsibility with probability/strategic/time/knowledge modalities; distinct from Halpern–Pucella Footnote 6.
- **New Gate 3 `PDFKit` full-text scans (`4` PDFs, `239` pp., `771,784` B UTF-8 `.txt`):**
  1. **`etr_compendium` — Schaefer, Cardinal & Miltzow, *The Existential Theory of the Reals as a Complexity Class: A Compendium* (`arXiv:2407.18006v1`, `126` pp., `416,721` B):** `halpern` `1` hit (Fagin–Halpern–Megiddo 1990 bib entry only); `0` hits for `pucella`, `dempster`, `shafer`, `evidential`, `0405098`, `jair.1838`, `reasoning about evidence`, `weight of evidence`, `probabilistic logic`. **Clean.**
  2. **`martiny16_jair` — Martiny & Möller, *PDT Logic: A Probabilistic Doxastic Temporal Logic* (*JAIR* 2016, `doi:10.1613/jair.5182`, `74` pp., `223,075` B):** `pucella` `2` hits (background cite only); `0` hits for `existential theory`, `ETR`, `real closed`, `irrational`, `sqrt17`, `footnote 6`, `pspace-hard`/`pspace-complete`. **Clean.**
  3. **`wang09` — Wang, *Formalization of Evidence: A Comparative Study* (`doi:10.2478/v10229-011-0003-7`, `29` pp., `89,177` B):** `pucella` `3` hits (background cite only); `0` other hits. **Clean.**
  4. **`doder15_uai` — Doder & Ognjanović, *A probabilistic logic for reasoning about uncertain temporal information* (*UAI 2015*, `10` pp., `42,811` B):** `real closed` (`2`) and `pspace-complete` (`6`) refer solely to Doder–Ognjanović's own LTL+probability logic via Canny's decision procedure; `pucella` (`3`) is related-work/bibliography only. **Clean.**
- Combined with Gate 2's `8` arXiv citers + `4` adjacent `.tex` scans + `Maksimović 2013` PhD thesis (`tel-00907854v3`), **`16+` full-text documents scanned clean**.

---

## 3. Mandatory Registries & Web Searches (`2026-12-25T13:16–13:19Z`)

| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `'cs/0405098'`, `'jair.1838'`, `'Halpern Pucella evidence'`, `'existential theory of the reals evidence'` | `{}` / `{}` / `{}` / `{}` |
| `mathdiscoveries.org/sitemap.xml` | full sitemap fetch | `HTTP 200`, `534` URLs (`51,741` B), `0` relevant hits (12 regex hits were `etr` substrings in `tetrahedra`/`symmetric`) |
| `lefttosolve.com` | `'jair.1838'`, `'0405098'`, `'Halpern Pucella'` | `8` fuzzy (`arxiv-2403.18384`, `mse-1838931`), `0`, `6` fuzzy (`mo-110994`, `mo-243342`, `mo-509112`) |
| `hexagonmath.org/api/v1/works` | `'jair.1838'`, `'0405098'`, `'Halpern Pucella'` | `0` / `0` / `0` |
| `Figshare` (POST) | `"10.1613/jair.1838"`, `"0405098"`, `"Halpern" "Pucella" "evidence"` | `1+` unrelated (`1838` school report) / `0` / `0` |
| `Zenodo` | same 3 queries | `0` / `0` / `273,810` fuzzy (`Halpern 1970` marine biology) |
| `DataCite` | same 3 queries | `0` / read timeout / read timeout |
| `HAL` (`api.archives-ouvertes.fr`) | same 3 queries | `0` / `0` / `0` |
| `GitHub` issues | same 3 queries | `0` / `12` unrelated (`chara-pinnacle`, `badaas`) / `0` |
| `arXiv` API | `all:"jair.1838" OR (all:"Halpern" AND all:"Pucella" AND all:"evidence" AND (all:"reals" OR all:"PSPACE" OR all:"complexity" OR all:"ETR"))` | `2` self entries (*A Logic for Reasoning about Evidence*) |
| `search_web` (7 queries) | Halpern–Pucella + ETR/PSPACE/RCF, `jair.1838`, `Dautović–Doder–Ognjanović`, `Gladyshev–Alechina–Dastani 2026`, `uu.nl`, `Abrahamsen/Schaefer/Matoušek/Cardinal`, `ETR Compendium arXiv` | `0` prior settlements; confirmed `Dautović–Doder–Ognjanović` (*IJAR* 2023, *JLC* 2021) treat conditional-prob/confirmation logics rather than Halpern–Pucella's `E3` fragment |

---

## 4. Disclosed Residuals

1. **Unreturned `OA` lag:** `5/47` citers not returned by `filter=referenced_works:W2148314754` (mitigated by `S2 ARXIV:cs/0405098` `70/70` and `OCv2 22`).
2. **Skipped non-PDF / `503` OA links (single attempts, stopped cleanly):** `Hosni & Landes 2023` (De Gruyter returned 0-byte HTML), `van Benthem–Gerbrandy–Kooi 2009` (`Springer 503`).
3. **Closed / non-arXiv citers unread in full** (titles/abstracts checked; notably the Serbian probability-logic group `Doder–Ognjanović APAL'23`, `Dautović–Doder–Ognjanović IJAR'23 / JLC'21 / JELIA'21`, `Savić–Doder–Ognjanović IJAR'17`, plus `Denœux–Dubois–Prade 2020`, `van Benthem–Pacuit 2011/2013`, `Rasga–Sernadas–Karafili 2020`, `Ramos–Rasga–Sernadas 2021`, `Chan–Darwiche 2004`).
4. **`DataCite` read timeouts** on non-DOI queries, **`S2 DOI 404`**, **`DBLP` Anubis PoW** (skipped), broad `Zenodo` fuzzy tail.
