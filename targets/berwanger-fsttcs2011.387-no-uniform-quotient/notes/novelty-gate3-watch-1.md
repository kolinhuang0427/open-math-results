# Novelty Gate 3 — `berwanger-fsttcs2011.387-no-uniform-quotient` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T09:05:57Z`
- **Checker:** `watch-1` (strictly independent of owner `scout-1`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and Pass-2 Pro auditor `audit-4`)
- **Verdict:** **`PASS`** (`0` prior resolutions of *FSTTCS 2011* §6 p. 398 Q1 or Theorem 2 found; closed Gate 2's `OpenAlex` and `DataCite` residuals; `5` additional OA full-text PDFs scanned clean on top of Gate 2's `12/12` OA scans; **Q2 explicitly remains open** in `TARGET.md`)

---

## 1. Independence, Target & Prior-Resolution Check

- `notes/` contained `check-check-1.md` (`check-1`), `novelty-gate2-watch-2.md` (`watch-2`), and `prescreen-scout-4.md` (`scout-4`); zero prior involvement by `watch-1`.
- Target (`TARGET.md`, updated `2026-12-25` after `audit-4` Pass-2 `PASS`): answers **Q1 = NO** (no uniform finite-companion quotienting function `q` preserving winning strategies for all closed regular safety non-observable conditions on the 6-vertex hierarchical arena `A`) and proves **Theorem 2** (ruling out `Tr_core(G' × A_W)` for the minimal 2-state DBA `A_W` of `W = GF(g)` on the 8-vertex delayed game `G'` under both `G' ×_post A_W` and `G' ×_pre A_W`). Leaves general per-`W` quotienting `q_W` (**Q2**) open.
- **No prior resolution:** `0` collisions in workspace (`novelty_grep.py`), registries, citation graphs, or web searches.

---

## 2. Citation Graph (Closed Gate 2 `OpenAlex` Residual)

- **Target DOI:** `10.4230/LIPIcs.FSTTCS.2011.387` (*FSTTCS 2011*, *LIPIcs* 13:387–398; pure-OA VoR, no paywalled journal extension found).
- **OpenAlex (`W2101696653`):** `HTTP 200`, `cited_by_count=21`, `meta.count=19`, **`19/19` returned** (sorted by `publication_year:desc`, closed Gate 2's `OpenAlex` exhausted residual).
- **Semantic Scholar (`S2`):** `HTTP 200`, **`21/21` returned**. Diff vs. `OpenAlex` (`6` items not matched by title prefix in `OA`):
  1. `BerwangerMB15` (*ATVA 2015* `10.1007/978-3-319-24953-7_28`) — prelim of *Acta Inf. 2018* (already scanned via `arXiv:1506.03883` in Gate 2).
  2. `2022` MSc thesis *Analyzing AI players on different Ticket to Ride variants* (`CorpusId:253111577`) — unrelated board-game AI.
  3. `2019` Nilsson & Ekström KTH BSc thesis *Investigating the Epistemic Unfolding of Multi-Player Games of Imperfect Information* (`CorpusId:208091408`, `diva-255163`) — see residual #2.
  4. `2014` OCR duplicate *Innite games with nite knowledge gaps* (`CorpusId:124941483`) — already scanned via `arXiv:1411.5820`.
  5. `2013` **Bernd Puchala PhD thesis** (`phd/dnb/Puchala13`, RWTH Aachen `urn:nbn:de:hbz:82-opus-47110`, `CorpusId:9255458`) — see residual #1.
  6. `CorpusId:45010022` *Multiplayer games over graphs with imperfect monitoring* (Bouyer supervision/HDR stub) — see residual #3.
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, **`7/7` citing items** (`LIPIcs.STACS.2020.48`, `2008.03770`, `2012.14851`, `2307.01063`, `LIPIcs.FSTTCS.2020.39`, `EPTCS.146.12`, `10.1007/s00224-021-10044-x` [*TOCS 2023*]). All `7/7` covered via Gate 2 + Gate 3 scans.
- **Crossref:** `HTTP 429` (stopped immediately, no retry; Gate 2 recorded `404` on `LIPIcs`).

---

## 3. New Full-Text OA PDF Scans (`5` PDFs via Swift `PDFKit`)

1. **`lundberg17.pdf`** (Edvin Lundberg, KTH 2017 thesis, `diva2:1115157`, 66 pp., 106,609 chars): cites `BKP11` only in bibliography; `Example 3.5.1` counterexample concerns KBSC failing to recover all winning finite-state strategies, not uniform `Tr_q`/`Tr_core` quotienting. **Clean.**
2. **`kakalou18.pdf`** (Kakalou & Psannis, *IEEE Access 2018*, `10.1109/ACCESS.2018.2791519`, 13 pp., 53,676 chars): applies `BKP11`'s `Tr'_core(G)` strictly to *observable* safety games in cognitive radio networks. **Clean.**
3. **`arxiv:1703.00683v1`** (Bernd Puchala, *Parity Games, Imperfect Information and Structural Complexity*, 64 pp., 172,586 chars): studies DAG-width/entanglement of 1-player imperfect-information parity games with observable colors (`"does not preserve"` is monotonicity of cop strategies in Example 13; `quotient=0`). **Clean.**
4. **`arxiv:1110.5575v1`** (Bernd Puchala et al., *Graph Searching, Parity Games and Imperfect Information*, 32 pp., 83,950 chars): does not cite `BKP11` (`quotient` appears once in generic graph-transformation context). **Clean.**
5. **`arxiv:2307.01063v2`** (Berwanger, Doyen & Soullard, *Synthesising Full-Information Protocols*, Feb. 2024, 25 pp., 91,616 chars; pre-print of `LIPIcs.FSTTCS.2025.13` already scanned in G2): cites `BKP11` only in intro background; uses rectangular homomorphisms for Mealy-automaton quotients in FIP games. **Clean.**

*(Combined with Gate 2's `11` arXiv `.tex`/`.bbl` scans + `LIPIcs.FSTTCS.2025.13`, `16` unique citing/related full texts have been scanned clean across G2+G3.)*

---

## 4. Mandatory Registries, Local Grep, `arXiv API`, `GitHub` & Web

| Source | Exact Query | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"FSTTCS.2011.387"`, `"Berwanger"` | `0/672`, `0/672` |
| `tools/isitsolved_watch.py query --no-fail` | `FSTTCS.2011.387`, `hierarchical games quotient` | `{}`, `{}` |
| `lefttosolve.com` | `FSTTCS.2011.387`, `uniform quotient hierarchical games` | `HTTP 200`; `10` fuzzy hits each (`0` relevant) |
| `hexagonmath.org` | `FSTTCS.2011.387`, `Berwanger quotient` | `HTTP 200`; `total=0`, `total=0` |
| `api.datacite.org` | `FSTTCS.2011.387`, `Puchala synthesis winning strategies partial information` | `HTTP 200`; `total=0`, `total=0` (**closed G2 timeout**) |
| `api.archives-ouvertes.fr` (`HAL`) | `"FSTTCS.2011.387"`, `Berwanger ("non-observable" OR "uniform quotient" OR "FSTTCS 2011")` | `HTTP 200`; `numFound=0`, `numFound=0` (metadata checked for `tel-01417182`, `tel-03412980`) |
| `zenodo.org` | `"FSTTCS.2011.387"`, `"Berwanger" "quotient"` | `HTTP 200`; `total=0`; broad noise `6738` (top 10 irrelevant) |
| `api.figshare.com` (POST) | `FSTTCS.2011.387`, `Berwanger uniform quotient` | `HTTP 200`; `10` noisy numeric hits (`0` relevant); `0` |
| `arXiv API` | `all:"Berwanger" AND (all:"uniform quotient" OR all:"Tr_q" OR all:"Tr_core")`; `au:puchala AND all:games` | `HTTP 200`; `0`; `4` (`1703.00683` & `1110.5575` scanned clean; 2 quantum games) |
| `api.github.com` | repos `FSTTCS.2011.387`; issues `"uniform quotient" "Berwanger"`, `"Berwanger" "non-observable"` | `HTTP 200`; `0`; `0`, `0` (broader OR-query returned `atlas-lean#57388` [corridor tiling] & `#42618` [common-knowledge region undecidability], unrelated titles) |

- **`search_web` (`8` queries):** verified RWTH record `230317` for Puchala's 2013 dissertation (`urn:nbn:de:hbz:82-opus-47110`; abstract covers multi-player imperfect-information strategy problem up to context-free objectives), verified `Bulling–Jamroga–Popovici` (*ACM TOCL* 20(2):10, 2019, `10.1145/3309761` — ATL with truly perfect recall), verified DiVA entries for `Nylén–Jacobsson` (2018, `diva-231026`, `mkbsc` tool) and `Nilsson–Ekström` (2019, `diva-255163`, epistemic unfolding), and `0` web hits answering *FSTTCS 2011* §6 Q1 or Theorem 2 through 2026.

---

## 5. Disclosed Residuals

1. **Bernd Puchala PhD thesis (2013, RWTH Aachen, `publications.rwth-aachen.de/record/230317/files/4711.pdf`):** returned a 248-byte anti-bot JS challenge (`/fast-challenge/index.js`); stopped immediately without bypassing. Full text unread (author's later 2017 paper `arXiv:1703.00683` was scanned clean; thesis metadata/abstract only).
2. **Unread citing items / theses:** `Bulling–Jamroga–Popovici` (*ACM TOCL 2019*, `10.1145/3309761`, closed-access PDF; abstract indicates ATL strategic reasoning), `tel-01417182` (Marie van den Bogaard 2016 PhD thesis, `theses.hal.science` known bot shell — HAL metadata only), `tel-03412980` (Anirban Majumdar 2021 PhD thesis, HAL metadata only), `Kakalou` 2020 PhD thesis (`hdl.handle.net/10442/hedi/47924`, cognitive radio networks), `Nylén–Jacobsson` 2018 (`diva-231026`, MKBSC), `Nilsson–Ekström` 2019 (`diva-255163`, epistemic unfolding), `Bouyer` HDR stub (`CorpusId:45010022`), `Ticket to Ride` 2022 MSc thesis (`CorpusId:253111577`).
3. **API / breadth gaps:** `Crossref HTTP 429` (stopped cleanly); `Zenodo` `"Berwanger" "quotient"` returned `6738` unquoted/broad hits (top 10 checked); `OpenAlex` reports `cited_by_count=21` with `19` indexed citing works (`S2` returned `21/21` covering the remaining items).
4. **Adjacent Q2 context (non-blocking):** `arXiv:1604.07564` (Berwanger–Mathew–Ramanujam, retraction theorem via parity progress measures, scanned clean in Gate 2); Q2 remains explicitly open in `TARGET.md`.
