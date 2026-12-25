# Gate 2 Novelty Audit — `targets/halpern-cs0405098-evidence-etr/`

- **Auditor:** `watch-4` (independent of author `scout-1` and G1 checker `check-3`; `watch-4` **excluded from Gate 3** on this target)
- **UTC window:** `2026-12-23T00:54Z–00:58Z`
- **Verdict:** **`PASS`** (zero prior $\exists\mathbb{R}$-completeness / ETR-hardness proofs or settlements found for $\mathcal{L}^{\mathrm{ev}}_{\mathrm{lin}}(\Phi_h, \Phi_o)$, $\mathcal{L}^{\mathrm{ev}}(\Phi_h, \Phi_o)$, or the existential-domain variant)

## 1. Primary Source Verification

- **Cached eprint:** `tools/.arxiv_cache/eprint/cs_0405098.src` (`77,958` bytes, `SHA-256: 7c566296ee4cab52f503f88b815516c2cf511633ceb43de07fb34293c3354c9c`) — matches `TARGET.md`.
- **Tar member:** `evidencecorr.tex` (`5,788` lines); verified verbatim:
  - Footnote `L3475–3524` (states the exact complexity of the quantifier-free linear-inequality fragment $\mathcal{L}^{\mathrm{ev}}_{\mathrm{lin}}(\Phi_h, \Phi_o)$ with axiom `E3` remains open, gives the $\Pr^0(h_1) = -\tfrac18(1-\sqrt{17})$ irrational witness, notes `PSPACE` upper bound and no matching lower bound — *"In particular, it may indeed be in NP."*).
  - `Theorem t:complexity2` (`L3526–3531`) and `Theorem t:complexity2-alt` (`L3540–3546`) — `PSPACE` upper bounds via Canny (1988).
- Note: no duplicate `.src` file is present inside `targets/halpern-cs0405098-evidence-etr/`.

## 2. Citation Graph & Full-Text Scans

### Citation counts
- **OpenAlex single-work (`200`):** `W2148314754` (both `10.1613/jair.1838` and `10.48550/arXiv.cs/0405098`), `cited_by_count=47` (`2026:3, 2025:1, 2024:1, 2023:3, 2021:5, 2020:2, 2019:1, 2018:3, 2017:2, 2016:1, 2015:2, 2013:5, 2012:2`).
- **Semantic Scholar (`200`, `next=None`):** `ARXIV:cs/0405098` → **`70/70`** citers, all titles inspected (`2003–2026`). *(Note: `S2 DOI:10.1613/jair.1838` returned `429` → stopped S2 immediately.)*
- **OpenCitations v2 (`200`):** `10.1613/jair.1838` → `22` citing DOIs.
- **CrossRef (`200`):** `10.1613/jair.1838` → `is-referenced-by-count: 23`.

### All `8/8` arXiv citers scanned in full (`0` hits on $\exists\mathbb{R}$/ETR/lower bound for $\mathcal{L}^{\mathrm{ev}}_{\mathrm{lin}}$)
*(The 7 citers with S2 `ArXiv` ID plus `2607.09489` recovered from S2 #46's `DOI`.)*
1. `1907.06541` (Rasga–Sernadas–Karafili 2019, `.tex`/`.bbl`) — cites Halpern–Pucella as related work (`RSKV.tex:1343–1372`, `RSKV.bbl:94`).
2. `1705.10760` (Naumov–Tao 2017, `.tex`/`.bbl`) — contrasts neighborhood/probabilistic evidence (`main.tex:173`, `main.bbl:73–78`).
3. `1307.1277` (van Benthem–Fernández-Duque–Pacuit 2013, `.tex`) — neighborhood semantics evidence logic (qualitative).
4. `cs/0503018` (Halpern–Pucella 2005, *Probabilistic Algorithmic Knowledge*, `.tex`/`.bbl`) — `0` hits on ETR/`0405098`/`PSPACE`/`sqrt{17}`/`irrational`.
5. `2607.09489` (Alglave–Cousot 2026, `.tex`/`.bbl`) — `0` hits on Halpern/Pucella/evidence logic/ETR/PSPACE.
6. `1312.0466` (Mokhov 2013, PDF `.src`, `836,415` chars via `PDFKit`) — cites [158] as background only (`Pucella:4`; `ETR:48` are English substrings like *metrics*/*retrieval*).
7. `1407.7189` (Halpern–Pucella UAI'05, PDF `.src`, `36,554` chars via `PDFKit`) — `0` hits on `existential theory`/`PSPACE`/`NP-complete`/`irrational`/`sqrt` (`ETR:1` = *parametric*).
8. `1207.4124` (Chan–Darwiche UAI'04, PDF `.src`, `33,963` chars via `PDFKit`) — bib citation only.

### Adjacent ETR & Halpern–Pucella `.tex` scans (`0` hits on target)
- `cs/0510079` (Halpern–Pucella 2005, *Evidence with Uncertain Likelihoods*) — `0` hits on `existential theory`/`ETR`/`PSPACE`/`NP-complete`/`0405098`/`open problem`/`irrational`.
- `2504.19944` (Bläser–Dörfler–Liśkiewicz–van der Zander, *ICALP 2025*, *Probabilistic and Causal Satisfiability*) — `0` hits on Halpern–Pucella/Dempster/evidential (`evidence:1` = MAP query `L1113`).
- `2407.12528` (Dörfler et al. 2024) — `0` hits.
- `2003.00644` (Hannula–Kontinen–Van den Bussche–Virtema, *LICS 2020*) — `0` hits.

### Open-access PhD thesis scan (`PDFKit`)
- `HAL tel-00907854v3` (`docid:918400`, Petar Maksimović 2013, *Development and verification of probability logics and logical frameworks*, `360,063` chars) — cites Halpern–Pucella (2006) in §2.7 (*Representing Evidence with LPCP*) and notes `PSPACE` containment for `LPCP` via Fagin (1990); `0` hits on `existential theory`/`irrational`/`sqrt` (`ETR:8` = French *etre*/*parametre* etc.).

## 3. Additional Registries & Web Searches

- **`tools/novelty_grep.py`:** `0` lines across `453` files.
- **`tools/isitsolved_watch.py query --no-fail`** (`0405098`, `1407.7185`, `jair.1838`, `Halpern`, `Pucella`, `evidence logic`, `evidential`, `weight of evidence`, `Dempster`, `existential theory of the reals`): `0` matching claims (`IIS-O-1144` is general `NP` vs `∃ℝ`).
- **DataCite (`200`):** `0405098` (`1` GBIF `10.15468/dl.8za594`), `10.1613/jair.1838` (`0`), `Halpern Pucella evidence` (`2` Zenodo versions of `MCK Region Transitions`, checked below).
- **Zenodo (`200`):** `"0405098"` (`0`), `"jair.1838"` (`0`), `"reasoning about evidence" AND "complexity"` (`0`), `"Halpern" AND "Pucella"` (`1` = `1074529` 802.11i auth), `"evidential world"` (`1` = `19152898` *Why Bayes Emerges*, metadata cleared), `23041603` (*MCK Region Transitions*, metadata cleared).
- **HAL (`200`):** `"Halpern" AND "Pucella"` (`0`), `"0405098"` (`0`), `"evidential world"` (`0`), `"evidence" AND "existential theory of the reals"` (`0`), `"reasoning about evidence"` (`2`: `1523702` Bayesian networks forensics, `918400` Maksimović 2013 thesis cleared above).
- **Palomar CC0 (`data.palomar-registry.org/api/v1/results?q=...`, `200`):** `0405098`/`Pucella`/`Dempster`/`jair.1838` (`0`), `Halpern` (`1` CAT(0)), `evidence` (`11` unrelated), `evidential` (`1` Birnbaum's principles).
- **HexagonMath (`/api/v1/works?q=...&limit=15`, `200`):** `0405098`/`Pucella`/`evidential`/`Dempster` (`0`), `Halpern` (`1` CAT(0)), `evidence` (`15` titles checked, all unrelated).
- **Figshare POST (`200`):** `0405098` (`0`), `Halpern Pucella` (`1` AGILE pulsar timing), `evidential world` (`10` unrelated), `weight of evidence complexity` (`10` unrelated).
- **GitHub (`api.github.com`, unquoted, `200`):** `repositories` (`0`/`0`), `issues` (`0405098`: `12`, `Halpern Pucella evidence`: `0`, `jair.1838`: `5` — all noise). *(Note: `gh` CLI not in `PATH`; used `api.github.com` directly.)*
- **arXiv (`tools/arxiv_fetch.py`):** `Halpern AND Pucella` (`14` entries), `ETR + evidence` (`3` entries, all `.tex`-scanned above), `weight of evidence + complexity/ETR` (`8` entries, unrelated).
- **`search_web`:** 7 queries (Halpern–Pucella + ETR/complexity, `cs/0405098`/`jair.1838`, Pucella + weight of evidence, ETR compendiums Schaefer/Abrahamsen/Matoušek, Ognjanović/Doder/Dautović/Perović group, `10.1016/j.ijar.2023.109037`/`10.1093/logcom/exab033`/`10.1515/math-2022-0598`, Gladyshev–Alechina–Dastani 2026) — `0` hits on any prior settlement or ETR-hardness proof.

## 4. Disclosed Residuals (Not Bypassed / Not Read in Full)

- **`OA filter=cites:`** HTTP `429` daily quota (expected reset `~2026-12-23T04:40Z`); mitigated by `S2 ARXIV:cs/0405098` returning `70/70` (`> OA 47`).
- **`S2 DOI:10.1613/jair.1838`:** HTTP `429` (stopped S2 immediately).
- **`DBLP`:** Anubis PoW gate (not bypassed).
- **`jair.org` VoR PDF (`10.1613/jair.1838`):** not separately fetched (`cs_0405098.src` v3 updated `2006-08-03`, after May 2006 publication, was checked verbatim).
- **Non-arXiv / paywalled S2 citers not read in full:** notably the Serbian probability-logic group (`Dautović–Doder–Ognjanović 2021 JLC / 2021 JELIA / 2023 IJAR`, `Doder–Ognjanović 2015 UAI / 2023 APAL`, `Doder–Savić–Ognjanović 2018`, `Savić–Doder–Ognjanović 2017`, `Perović–Doder–Ognjanović 2012 FOIKS`, `Ognjanović et al. 2010/2012/2016/2020`), plus `Gladyshev–Alechina–Dastani 2026` (AAMAS'26), `Hosni–Landes 2023`, `Martiny–Möller 2015/2016`, `Fan–Liau 2019`, `Ramos–Rasga–Sernadas 2021`, `Huang–Luo 2013`, `Dimmock 2005` / `Logie 2010` theses, `van Benthem–Pacuit 2011`, `Pacuit–Sack 2009`, `Wang 2009`, `Denoeux–Dubois–Prade 2020`, `Chan–Darwiche 2005/2007`.
