# Novelty Gate 3 — `mazowiecki-stacs2018.50-pumping-zero` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T09:33:27Z`
- **Checker:** `watch-1` (strictly independent of owner `scout-4`, Gate 1 `check-1`, Gate 2 `watch-3`, prescreen `scout-4`, and Pro auditor `audit-4`)
- **Verdict:** **`PASS`** (`0` prior proofs strengthening Theorem 7 / Theorem 3.1 from $i \ge N$ to $i \ge 0$ over $\mathbb{N}_{+,\times}$; **closed Gate 2's `OpenAlex` residual on both `STACS 2018` (`14/14`) and `LMCS 2021` (`15/15`)**, plus PDFKit-scanned **3 additional full-text OA citers totaling 796 pages** — including *SODA 2026* `arXiv:2503.23826`, `arXiv:2212.05529`, and `Daviaud 2020`)

---

## 1. Independence & Target Verification

- `notes/` contained `check-check-1.md` (`check-1`), `novelty-gate2-watch-3.md` (`watch-3`), and `prescreen-scout-4.md` (`scout-4`); zero prior involvement by `watch-1`.
- Primary sources (both pure OA, `CC-BY`, no paywalled version):
  - *STACS 2018*, *LIPIcs* **96**:50:1–50:14 (`doi:10.4230/LIPIcs.STACS.2018.50`), §3 p. 50:7.
  - *LMCS* **17**(3:7):7:1–7:21 (2021, `doi:10.46298/lmcs-17(3:7)2021`, `arXiv:2001.06272`), §3 p. 7:9.
- Verdict: **`YES`** — Theorem 7 (`theorem:pumping_refined` / `Theorem 3.1`) holds with $i \ge 0$ in place of $i \ge N$ for every recognisable $f : \Sigma^* \to \mathbb{N} \cup \{\infty\}$ over $\mathbb{N}_{+,\times}$ (both $\infty = +\infty$ and $\infty = -\infty$), with $N$ depending only on $\{M_a\}_{a \in \Sigma}$ (independent of $I, F, u, w$).

---

## 2. Citation Graph (Closed Gate 2 `OpenAlex` Residual on Both DOIs!)

- **OpenAlex *STACS 2018* (`W3186953423`):** `HTTP 200`, `cited_by_count=14`, `meta.count=14`, **`14/14` returned**.
- **OpenAlex *LMCS 2021* (`W2793321508`):** `HTTP 200`, `cited_by_count=15`, `meta.count=15`, **`15/15` returned**.
  - Union includes all `S2`/`OCv2` citers from Gate 2 plus `2026` `W7253976083` (*I&C* 2026, *"Ambiguity Hierarchies for Weighted Automata over Fields"*, closed access), `W7118688032` (*SODA 2026*, `arXiv:2503.23826`, scanned clean below), `W4311420001` (`arXiv:2212.05529`, scanned clean below), and `W3198906529` (Doleschal 2021 thesis, regex extraction).
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, *STACS 2018* **`4/4`**, *LMCS 2021* **`6/6`** (matches Gate 2).
- **Semantic Scholar / Crossref:** not re-queried on `429` cooldown (G2 captured `S2 LMCS 20/20`).

---

## 3. New Full-Text OA PDF Scans (`3` PDFs, `796` pp. via Swift `PDFKit`)

1. **`arXiv:2503.23826`** (*SODA 2026*, *"Determinization of Min-Plus Weighted Automata is Decidable"*, **137 pp.**, 445,990 chars): `non-stable=0`, `i >= 0=0`, `theorem 7=0`, `theorem 3.1=0`, `mazowiecki=2` (bibliography `[8]` *LMCS 2021* only). **Clean.**
2. **`arXiv:2212.05529`** (*"Weighted Tree Automata -- May it be a little more?"*, **644 pp.**, 1,517,954 chars): `non-stable=0`, `i >= 0=0`, `CMMR21` mentions the 5 pumping lemmas in passing only. **Clean.**
3. **`daviaud20.pdf`** (Laure Daviaud, *ACM SIGLOG News 2020*, `openaccess.city.ac.uk`, **15 pp.**, 30,536 chars — **closed G2 paywalled residual**): `non-stable=0`, `i >= 0=0`, `CMMR20` cited only for background examples. **Clean.**
- **`xiehs24`** (`link.springer.com/.../s00224-024-10169-9.pdf`): `HTTP 503` (stopped cleanly, disclosed).

*(Combined with Gate 2's `9` distinct OA citing full texts, **`12` unique citing/related full texts** have been scanned clean across G2+G3.)*

---

## 4. Mandatory Registries, Local Grep, `arXiv API`, `GitHub` & Web

| Source | Exact Query | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"2001.06272"`, `"STACS.2018.50"`, `"lmcs-17(3:7)"` | `0/677`, `1/677` (source paper in `oa-recheck`), `1/677` (source paper in `oa-recheck`) |
| `tools/isitsolved_watch.py query --no-fail` | `STACS.2018.50`, `2001.06272` | `report: 2` (`9941af4323d4` synchronizing automata FP; 2nd hidden by API, same as G2), `{}` |
| `lefttosolve.com` | `pumping weighted automata` | `HTTP 200`; `5` fuzzy hits (`0` relevant) |
| `hexagonmath.org` | `2001.06272`, `pumping weighted automata` | `HTTP 200`; `total=0`, `total=0` |
| `api.datacite.org` | `STACS.2018.50 OR 2001.06272` | `HTTP 200`; `total=0` |
| `api.archives-ouvertes.fr` (`HAL`) | `"STACS.2018.50" OR "2001.06272" OR "lmcs-17(3:7)2021"` | `HTTP 200`; `numFound=0` |
| `zenodo.org` | `"Mazowiecki" "pumping" "weighted"` | `HTTP 200`; broad `29,495` (G2 exact IDs `"STACS.2018.50"` & `"2001.06272"` = `0/0`) |
| `api.figshare.com` (POST) | `Pumping Lemmas for Weighted Automata` | `HTTP 200`; `0` |
| `arXiv API` | `all:"non-stable states" OR all:"non-stable registers" OR (au:mazowiecki AND all:"pumping")` | `HTTP 200`; `3` (`2001.06272v4`, `2502.07356v2` scanned G2, `2405.17534v2` ML SMR) |
| `api.github.com` | repos `2001.06272 OR STACS.2018.50`; issues `"2001.06272" OR "STACS.2018.50" OR "lmcs-17(3:7)2021"` | `HTTP 200`; `0`, `0` |

- **`search_web` (`2` queries):** `"Pumping Lemmas for Weighted Automata" "i >= 0" OR "non-stable states" OR "Theorem 3.1"`, `"Mazowiecki" "Riveros" "Chattopadhyay" "Muscholl" "pumping" 2024..2026`. **0 prior resolutions found.**

---

## 5. Disclosed Residuals

1. **Paywalled / closed citers unread in full:** `W7253976083` (*I&C 2026*, field-weighted automata ambiguity hierarchies), `Almagor26` (*SIGLOG News*), `XieHS24` (`link.springer.com 503`), `Kostolanyi24`/`23`/`22`, `InoueHS23`, `MalettiNSU23`, `Paul24`/`21` + `Paul20` PhD thesis (`qucosa.de`), `Doleschal 2021` thesis (regex extraction).
2. **API / PoW gaps:** `S2`/`Crossref` skipped on `429` cooldown (G2 had `S2 LMCS 20/20`); `isitsolved` `STACS.2018.50` hides 2nd of 2 `report` entries; `Zenodo` `"Mazowiecki" "pumping" "weighted"` broad noise `29,495` (exact IDs `0/0` in G2); `DBLP` PoW skipped.
3. **Minor note (also in `audit-4`):** `N` depends on the integer weights in $\{M_a\}_{a \in \Sigma}$ (independent of $I, F, u, w$), permitted by Theorem 7's statement (*"Let $f$ be recognisable... There exists $N$..."*).
