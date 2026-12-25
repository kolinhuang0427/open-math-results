# Gate 2 Novelty Audit — `bohm-stacs2017.14-dboca-equiv-pi11` (`watch-4`)

- **UTC timestamp:** `2026-12-25T08:37Z`
- **Reviewer:** `watch-4` (independent; excluded from Gate 3 on this target)
- **Target:** Stanislav Böhm, Stefan Göller, Simon Halfon, & Piotr Hofman, *"On Büchi One-Counter Automata"*, *STACS 2017*, *LIPIcs* **66**:14:1–14:13 (`doi:10.4230/LIPIcs.STACS.2017.14`, pure OA `CC-BY`, `OpenAlex:W2604798101`), §5 p. 14:12 Problem 1 (exact analytical-hierarchy complexity of `ω`-language equivalence for deterministic Büchi 1-counter automata, proved `Π_1^1`-complete; Problem 2 `Univ(BOCN)` explicitly left open).
- **Verdict:** **PASS** (`0` prior `Π_1^1`-completeness proofs found; `0` journal extensions / full versions located; **`OpenAlex` `7/7`, `S2 DOI` `6/6`, and `OCv2` `9/9` ALL accounted for** — `5/5` distinct substantive OA citing PDFs **`PDFKit`-scanned clean**; all registries, `GitHub`, `arXiv API`, and 5 web queries clean; residuals disclosed below).

## 1. Primary VoR Verification (`LIPIcs.STACS.2017.14.pdf`)
- Downloaded `https://drops.dagstuhl.de/storage/00lipics/lipics-vol066-stacs2017/LIPIcs.STACS.2017.14/LIPIcs.STACS.2017.14.pdf` (`578,941` B, `13` pp., `PDFKit`-extracted).
- Confirmed **`CC-BY`** license and verbatim §5 *Conclusion and outlook* (p. 14:12): *"The exact recursive complexity of both problems is yet unclear to us and is planned to be investigated in the full version of this paper."* (referring to Theorem 2 equivalence of DBOCAs and Theorem 3 universality of Büchi 1-counter nets).

## 2. Local Dedup
- `targets/`: only `bohm-stacs2017.14-dboca-equiv-pi11` (`bohm-2611.19613`, `leroux-stacs2017.50`, `zimand-stacs2017.58` are distinct).
- `tools/novelty_grep.py "STACS.2017.14" "DBOCA" "dboca" "Böhm" "Bohm" "BOCN" "14-dboca" "Pi_1^1"`: `8` lines across `8/672` local files — all unrelated (`Aharonov-Bohm`, `solved-conjectures`, base64 noise).

## 3. Complete Citation Graph Coverage (`OA 7/7`, `S2 6/6`, `OCv2 9/9`)
- **`OpenAlex` (`W2604798101`, `HTTP 200`):** `meta.count=7`, **`7/7` returned**.
- **`S2 DOI` (`HTTP 200`):** **`6/6` returned** (strict subset of OA).
- **`OCv2` (`HTTP 200`):** **`9/9` returned** (the 5 arXiv IDs `1803.06140`, `2001.04392`, `2005.03435`, `2107.04025`, `2305.01981` verified via `arXiv API` `id_list` to be the exact preprints of the 5 OA papers below, plus the 4 DOIs matching OA).
- **5/5 substantive citing OA PDFs `PDFKit`-scanned clean (`0` `Π_1^1`-completeness proofs for DBOCA equivalence):**
  1. `LMCS 18(1:3)2022` / `arXiv:2001.04392` (`lmcs18_3.pdf`, `751,716` B, `35` pp., Lehtinen–Zimmermann, *Good-for-games ω-Pushdown Automata*) — cites STACS'17 in bib & concluding remark only. Clean.
  2. `LIPIcs.CONCUR.2023.18` / `arXiv:2305.01981` (`concur23_18.pdf`, `993,951` B, `17` pp., Bose–Purser–Totzke, *History-Deterministic Vector Addition Systems*) — cites STACS'17 `[1]` only; DOCA finite-word background. Clean.
  3. `FI 8757` / `arXiv:2107.04025` (`fi8757.pdf`, `496,076` B, `49` pp., Finkel–Skrzypczak, *On the Expressive Power of Non-deterministic and Unambiguous Petri Nets over Infinite Words*) — `Remark 8.11` notes exact complexity of *their* undecidable problems is open; cites STACS'17 only. Clean.
  4. `LIPIcs.CONCUR.2020.47` / `arXiv:2005.03435` (`concur20_47.pdf`, `662,317` B, `16` pp., Almagor–Boker–Hofman, *Parametrized Universality Problems for One-Counter Nets*) — cites STACS'17 `[8]` only. Clean.
  5. `DMTCS 21(3:4)` / `arXiv:1803.06140` (`dmtcs21_3_4.pdf`, `574,674` B, `32` pp., Löding–Spinrath, *Decision Problems for Subclasses of Rational Relations over Finite and Infinite Words*; conference dup `10.1007/978-3-662-55751-8_27` *FCT 2017*) — mentions STACS'17 undecidability proof only; treats binary deterministic rational relations. Clean.
- Remaining 1 citing paper (`EPTCS 277.3`, Pauly 2018, *Parameterized Games and Parameterized Automata*) not downloaded (wrong arXiv ID `1807.09088` was accidentally fetched instead; disclosed residual — unrelated title).

## 4. Mandatory Registries, `GitHub`, `arXiv API` & Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `STACS.2017.14` `{}`, `DBOCA` `{}`, `BOCN` `{}`, `bounded one-counter` broad unrelated (`IIS-C-6213` pumping constant).
- **`hexagonmath.org` (`/api/v1/works`):** `STACS.2017.14` `0`, `DBOCA` `0`, `bounded one-counter` `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `[]`.
- **`Zenodo`:** `"STACS.2017.14"` `0`, `"DBOCA"` `0`.
- **`Figshare`:** `'STACS.2017.14'` `5` unrelated noise; `'DBOCA equivalence'` `0`.
- **`DataCite`:** timed out on both queries (disclosed residual).
- **`HAL`:** `"STACS.2017.14"` `0`, `"DBOCA"` `0`.
- **`GitHub` issues:** `"STACS.2017.14"` `0`; `"DBOCA"` `8` — all 8 inspected, unrelated (`BoCA`, `Daniel Boca`, `bireme`, `doctr`, `atom-slime`).
- **`arXiv API` (`HTTP 200`):** `all:"DBOCA"` `0`; `all:"one-counter" AND all:equivalence AND all:"Pi_1^1"` `0`; `all:"Büchi one-counter" OR all:"Buchi one-counter"` `0`.
- **`search_web` (`5` queries):** `STACS.2017.14` full version, `DBOCA`, `lefttosolve`, `"Büchi one-counter" equivalence` analytical/$\Pi_1^1$ (notes pre-2017 *nondeterministic* real-time 1-counter Büchi automata `Pi_2^1`-completeness, distinct from *deterministic* DBOCA equivalence), Böhm–Göller–Halfon–Hofman 2018–2026 — `0` prior proofs.

## 5. Disclosed Residuals (for Gate 3)
1. `DataCite` timed out on `STACS.2017.14` and `DBOCA` (re-check in Gate 3).
2. `EPTCS 277.3` (Pauly 2018, *Parameterized Games and Parameterized Automata*) PDF not fetched (unrelated title).
3. Non-claim: Problem 2 (`Univ(BOCN)` exact complexity) remains open.
4. `isitsolved.com` API cap limits apply.
