# Novelty Gate 2 — `berwanger-fsttcs2011.387-no-uniform-quotient` (`watch-2`)

- **Timestamp (UTC):** `2026-12-24T11:27Z`
- **Checker:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3 on this slug)
- **Verdict:** **`PASS`** (`0` prior resolutions of `FSTTCS 2011` §6 p. 398 Q1 or Theorem 2; `12/12` OA citing papers scanned clean, including `LIPIcs.FSTTCS.2025.13` and `Berwanger–Mathew–Ramanujam arXiv:1604.07564`)

---

## 1. Primary Paper, Verbatim Statement & License Verification

- **Paper:** Dietmar Berwanger, Łukasz Kaiser, Bernd Puchala, *"A Perfect-Information Construction for Coordination in Games"*, *FSTTCS 2011*, *LIPIcs* 13:387–398 (`doi:10.4230/LIPIcs.FSTTCS.2011.387`; RWTH mirror `doi:10.18154/rwth-conv-211659`).
- **VoR PDF fetched:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol013-fsttcs2011/LIPIcs.FSTTCS.2011.387/LIPIcs.FSTTCS.2011.387.pdf` (`HTTP 200`, 447,937 bytes, 12 pages, extracted via `PDFKit` to 40,321 chars).
- **License:** PDF confirms `Creative Commons License NC-ND` (matching `TARGET.md`'s `CC-BY-NC-ND 3.0`).
- **Verbatim §6 "Outlook", p. 398 (`===P12===`):**
  > "Does there exists a uniform quotienting function q such that Trq(G) preserves winning strategies for all (even non-observable) winning conditions and is finite for hierarchical games? If not, does such a quotient qW exists for each regular (non-observable) winning condition W separately?"
- **Scope:** `TARGET.md` answers **Q1 = NO** (plus Theorem 2 ruling out `Tr_core(G × A_W)` for regular non-observable Büchi conditions) and explicitly leaves **Q2** open.

---

## 2. Local Deduplication

- Workspace check across `targets/`: only `targets/berwanger-fsttcs2011.387-no-uniform-quotient` matched `berwanger|fsttcs2011\.387|quotient|hierarch` (all other hits are unrelated hierarchy/quotient targets).

---

## 3. Citation Graph & Journal Extension Check

- **OpenAlex:** **Skipped** — daily `$0` free budget exhausted (`Retry-After: 79134` at `06:41:06Z`, resets `2026-12-25T04:40Z`).
- **Semantic Scholar (`S2`):** `HTTP 200`, **`21` citing papers** enumerated (`2013–2025`, full list in `steps/2493/output.txt`).
- **OpenCitations (`OCv2`):** `HTTP 200`, **`7` citing items** (`STACS.2020.48`, `2008.03770`, `2012.14851`, `2307.01063`, `FSTTCS.2020.39`, `EPTCS.146.12`, and `10.1007/s00224-021-10044-x` = `Berwanger–Doyen TOCS 2023`, journal version of `1809.05978`).
- **Crossref:** `works/10.4230/LIPIcs.FSTTCS.2011.387` returned `HTTP 404` (LIPIcs metadata gap).
- **Journal extension check:** No journal extension of `FSTTCS 2011` found across `S2`, `HAL`, or `search_web` (`Berwanger–Mathew–van den Bogaard Acta Inf. 2018` is the journal extension of `ATVA 2015`, distinct paper).

---

## 4. OA Full-Text Scans (`12/12` Citing Papers + `arXiv API`)

### A. ArXiv `.tex`/`.bbl` scans (`11/11` retrieved)
1. **`1506.03883`** (Berwanger, Mathew & van den Bogaard, *ATVA'15* / *Acta Inf.'18*, hierarchical information): invokes `BKP11` Theorems 9 & 11 for *observable* winning conditions only (`non-observable` hit is Peterson–Reif/Azhar–Peterson–Reif lower-bound remark). **Clean.**
2. **`1411.5820`** (Berwanger & Mathew, *I&C*, finite knowledge gaps): invokes `BKP11` Theorems 9 & 11 under `RCKS` (finite tracking quotient under homomorphic equivalence). **Clean.**
3. **`1404.7770`** (Berwanger & Mathew, *EPTCS 146.12*, recurring certainty): finite `BKP11` tracking under periodic certainty. **Clean.**
4. **`1506.03885`** (Berwanger & van den Bogaard, *FSTTCS'15*, games with delays): cites `BKP11` only in context. **Clean.**
5. **`1604.07564`** (Berwanger, Mathew & Ramanujam, *A Retraction Theorem for Distributed Synthesis*): adjacent context — uses parity progress measures + strategy/run-dependent quotienting (`\cong_S`) to handle non-observable objectives; does **not** answer Q1 (uniform `q` on `Tr_q(G)`) or refute `Tr_core(G × A_W)`. **Clean (note as adjacent Q2 context for G3).**
6. **`1712.09686`** (Berwanger & Ramanujam, *Deviator Detection*): cites `BKP11` tracking in background. **Clean.**
7. **`1809.05978`** (Berwanger & Doyen, *STACS'20* / *TOCS'23* `10.1007/s00224-021-10044-x`, *Observation and Distinction*): information-structure quotients (`Γ^*/_U`); does not address `Tr_q(G)` for non-observable hierarchical games. **Clean.**
8. **`2008.03770`** (Bertrand, Bouyer & Majumdar, *FSTTCS'20*, safe coalition strategies): cites `BKP11` as coordination games background. **Clean.**
9. **`2012.14851`** (Gurov, Goranko & Lundberg, *AIJ'22*, knowledge-based strategies): cites `BKP11` in related work. **Clean.**
10. **`2307.01063`** (from `OCv2`): Mealy-automaton quotients, cites `BKP11` in background. **Clean.**
11. **`1710.07163`** (Bouyer, *FoSSaCS'18*, public signal monitoring): epistemic game abstraction inspired by `BKP11`; does not claim uniform non-observable quotient. **Clean.**

### B. *LIPIcs* OA PDF scan (`1/1`)
1. **`LIPIcs.FSTTCS.2025.13`** (Berwanger, Doyen & Soullard, *Synthesising Full-Information Protocols*, 2025): higher-order quotient extending Reif's powerset method for full-information protocols (`(n+1)`-EXPTIME-complete hierarchy); cites `BKP11` only in references (`0` hits for `non-observable`/`Tr_core`). **Clean.**

### C. `arXiv` API topic searches (`HTTP 200`)
- `all:"uniform quotient" AND all:games` -> `0`.
- `au:berwanger AND (all:quotient OR all:"non-observable")` -> `0`.

---

## 5. Mandatory Registries

| Registry | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `FSTTCS.2011.387`, `uniform quotient`, `hierarchical games` | `0` relevant hits (`Drury–Arveson quotients`, `compiled nonlocal games`) |
| `lefttosolve.com` (`/api/problems?q=...&limit=5`) | `FSTTCS.2011.387` | `HTTP 200`; `5` unrelated fuzzy 2011 hits (`0` real hits) |
| `hexagonmath.org` (`/api/v1/works`) | `FSTTCS.2011.387` | `HTTP 200`, `total=0` |
| `zenodo.org` | `"FSTTCS.2011.387"` (`0`), `"Berwanger" hierarchical games` (`45624` noisy unquoted) | `0` relevant hits |
| `hal.science` (`api.archives-ouvertes.fr`) | `"FSTTCS.2011.387"` (`0`), `Berwanger hierarchical information games` (`0`) | `0` hits |
| `api.datacite.org` | `FSTTCS.2011.387` | Timeout (`HTTP 0`, disclosed) |
| `api.figshare.com` (POST) | `FSTTCS.2011.387` (noise `5`), `Berwanger hierarchical games` (`0`) | `0` relevant hits |
| `api.github.com` | repos/issues `FSTTCS.2011.387` (`0`/`0`), issues `"Berwanger" "hierarchical information"` (`0`) | `0` hits |

---

## 6. `search_web` Queries (7 queries)

1. `"FSTTCS.2011.387" OR ("Berwanger" "hierarchical" "games" "FSTTCS 2011")` — original paper only.
2. `"Berwanger" ("quotient" OR "quotienting" OR "simulation") "hierarchical" "imperfect information" OR "non-observable"` — surfaced `Berwanger–Doyen–Soullard FSTTCS'25`, `Berwanger–Doyen TOCS'23`, `Berwanger–Mathew–van den Bogaard Acta Inf.'18` (all scanned via arXiv/LIPIcs above).
3. `"uniform quotient" OR "uniformly" "quotient" "hierarchical games" OR "hierarchical information"` — no matching resolution (Banach space / misère game quotients).
4. `("Berwanger" "Mathew" OR "Berwanger" "Kaiser" OR "Berwanger" "Doyen") "hierarchical" "imperfect information" ("journal" OR "LMCS" OR "Information and Computation" OR "TCS")` — confirmed `Acta Inf. 55(8):669–701 (2018)` is `ATVA'15` extension.
5. `"Puchala" "Synthesis of winning strategies for interaction under partial information" ("quotient" OR "core" OR "non-observable" OR "hierarchical")` — thesis extends powerset constructions to non-observable objectives; full PDF not accessed (priority residual below).
6. `"FSTTCS.2025.13" OR "Synthesising Full-Information Protocols" "Berwanger" ("quotient" OR "hierarchical" OR "non-observable" OR "FSTTCS 2011")` — confirmed distinct FIP setting.
7. `"10.1007/s00224-021-10044-x" OR ("Berwanger" "Kaiser" "Puchala" "non-observable")` — confirmed `TOCS 67:4–27 (2023)` = `1809.05978` journal version.

---

## 7. Disclosed Residuals (Prioritized for Gate 3)

1. **Bernd Puchala PhD thesis (2013, RWTH Aachen, `phd/dnb/Puchala13`, *Synthesis of winning strategies for interaction under partial information*):** written by the third author of `FSTTCS 2011` and explicitly covers generalizing powerset constructions to non-observable winning conditions! Check PDF at Gate 3 if accessible to verify it does not already refute Q1 or `Tr_core(G × A_W)`.
2. **`OpenAlex` `$0` exhausted until `2026-12-25T04:40Z`:** forward-citation graph relied on `S2` (`21`) + `OCv2` (`7`).
3. **Unread citing items from `S2`:** `Bulling–Jamroga–Popovici` (*ACM TOCL 2019*, `10.1145/3309761`), `Bouyer` HDR/thesis (`CorpusId:45010022`), `Kakalou–Psannis` (*IEEE Access 2018*, `10.1109/ACCESS.2018.2791519`), master theses (`Lundberg'17`, `Nylén–Jacobsson'18`, `Nilsson–Ekström'19`, `Õunmaa–Moerland'22`).
4. **Adjacent Q2 context:** `arXiv:1604.07564` (Berwanger–Mathew–Ramanujam, retraction theorem w/ parity progress measures).
5. **API gaps:** `Crossref 404` on `LIPIcs.FSTTCS.2011.387`; `DataCite` timed out on `FSTTCS.2011.387`.
