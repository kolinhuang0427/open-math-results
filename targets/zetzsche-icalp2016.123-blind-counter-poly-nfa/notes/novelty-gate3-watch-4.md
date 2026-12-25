# Gate 3 Novelty Audit — `zetzsche-icalp2016.123-blind-counter-poly-nfa` (`watch-4`)

- **UTC timestamp:** `2026-12-25T08:07Z`
- **Reviewer:** `watch-4` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, and auditor `audit-1`; zero prior involvement)
- **Target:** `zetzsche-icalp2016.123-blind-counter-poly-nfa` — Georg Zetzsche, *"The Complexity of Downward Closure Comparisons"*, *ICALP 2016*, *LIPIcs* 55:123:1–123:14 (`doi:10.4230/LIPIcs.ICALP.2016.123`, `arXiv:1605.03149v1`, CC-BY), §5, p. 123:10 (*whether fixed-$k$ blind $k$-counter automata admit polynomial-size downward-closure NFAs*, and poly-time constructibility for fixed $k$).
- **Verdict:** **PASS** (`0` prior proofs, counterexamples, or collisions found; **closes Gate 2's OpenAlex residual** with `W2963604037` `54/54` citers fetched and **closes the paywalled Fazekas–Huang *ICTAC 2024* residual** via `arXiv:2407.04462`; `12` fresh/extended OA PDFs `PDFKit`-scanned clean in Gate 3; residuals disclosed below).

## 1. Local Dedup & Cross-Match

- `tools/novelty_grep.py "1605.03149" "ICALP.2016.123" "Zetzsche" "downward closure" "blind counter" "blind k-counter"`: `6` lines across `6/668` local files — all unrelated (`ColorRefinement.lean`, `arxiv-recent.md`, `bansal-1212.1485`, `D'Osualdo–Meyer–Zetzsche`, `karandikar-1406.0690`).

## 2. Citation Graph Audits (Closes Gate 2 OpenAlex Residual)

- **`OpenAlex` (`HTTP 200`):** Work `W2963604037` (`doi:10.4230/LIPIcs.ICALP.2016.123`), `cited_by_count=57`. `filter=referenced_works:W2963604037` reported `meta.count=54`, **Page 1 (`50`) + Page 2 (`4`) = `54/54` fetched** (`scratch/zetzsche_oa_doi.json`).
  - Page 2 (`4` items, previously covered in G2): `FSTTCS.2017.45`, Schmitz `tel-01663266`, `STACS.2020.16`, `MFCS.2017.49`.
  - Recent 2024–2026 citers reviewed: `10.1145/3850139` (*Tractable Gap-Constraint Languages for Complex Event Recognition*), `arXiv:2610.17910` (*Jumbled Simon's Equivalence and Embeddings*), `10.1051/ita/2026036` (*Subsequence Matching and Analysis Problems for Formal Languages*), `EPTCS.451.10` (*Subsequence Analysis Problems for Binary Parikh Matrices*), Springer 2026 absent-subsequence / scattered-factor chapters (`978-3-032-31176-4_11`, `978-3-032-35967-4_11`, `978-3-032-31348-5_27`, `978-3-032-28404-4_2`), `arXiv:2603.20790` (scanned below), `10.1145/3776716` / `arXiv:2512.01973` (scanned below), `ssrn.6193155` / `ic.2025.105357` / `978-981-96-8312-3_2` ($k$-universality of regular languages), `LIPIcs.LICS.2026.69` (scanned below), `jcss.2025.103681`, `s00224-025-10223-0`, `arXiv:2504.21471`, `LIPIcs.MFCS.2025.9`, `LIPIcs.MFCS.2025.38` (scanned below), `10.1007/978-3-031-77019-7_10` = `arXiv:2407.04462` (scanned below), `arXiv:2410.00548` (same as `MFCS.2025.38`), `arXiv:2401.07106`, `LIPIcs.STACS.2024.5` (scanned below).
- **`OpenCitations v2`:** `10`/`0` (all 10 already accounted for in G2 `watch-1`).
- **`arXiv API` (`HTTP 200` on later retry `task-4076`):**
  - `all:"1605.03149"` -> `0`.
  - `all:"downward closure" AND all:blind AND all:counter` -> `1` (`1409.7922v1`, *Computing downward closures for stacked counter automata*, STACS'15, predates target).
  - `au:Zetzsche AND all:"downward closure"` -> `13` (top 8 listed: `2601.19466v2`, `2512.01973v2`, `2405.10296v2`, `2401.07106v2`, `2307.07460v2`, `2306.13058v1`, `2111.09022v1`, `1802.07397v1` — key ones PDF-scanned below; no blind-$k$-counter poly-NFA paper).

## 3. Full-Text OA PDF Scans (`PDFKit`, `12` PDFs, `0` Hits for Fixed-$k$ Blind-Counter Poly-NFA)

1. **`LIPIcs.FSTTCS.2023.42`** (`fsttcs23_42.pdf`, `869,287` B, `17` pp., Finkel–Krishna–Madnani) — `blind=1` (bib ref Jantzen–Kurganskyy), `reversal-bounded=50`, `downward closure=1`. Clean.
2. **`LIPIcs.MFCS.2025.38`** (`mfcs25_38.pdf`, `942,513` B, `21` pp., Rojas Collins–Köcher–Zetzsche, *Separability for Semilinear Sets and Parikh Automata*) — `blind=3` (Greibach'78), `reversal-bounded=6`, `downward closure=1`. Clean.
3. **`LIPIcs.ICALP.2024.136`** (`icalp24_136.pdf`, `894,026` B, `18` pp., Fu–Yang–Zheng, *$d$-VASS*) — `downward closure=1`. Clean.
4. **`LIPIcs.STACS.2024.5`** (`stacs24_5.pdf`, `1,004,491` B, `20` pp., Aiswarya–Mal–Saivasan) — `polynomial-size=2` (gadget constraints), `downward closure=4`. Clean.
5. **`LIPIcs.FSTTCS.2023.34`** (`fsttcs23_34.pdf`, `1,532,713` B, `24` pp., Ganardi–Sağlam–Zetzsche) — `hits={}`. Clean.
6. **`LMCS 19(4:35)2023`** (`lmcs19_35.pdf`, `468,335` B, `19` pp., Baumann–Ganardi–Thinniyam–Zetzsche) — `downward closure=8`. Clean.
7. **`arXiv:2407.04462`** (`fazekas_2407.pdf`, `266,950` B, `20` pp., Fazekas–Huang, *ICTAC 2024*, **closes G2's Springer paywalled residual**) — `downward closure=3`. Clean.
8. **`LIPIcs.LICS.2026.69`** (`lics26_69.pdf`, `1,260,025` B, `28` pp., Mandel–Mascle et al., *The Complexity of Downward Closures of Indexed Languages*) — `downward closure=74`; `poly-size` hit mentions 0-PDAs/1-PDAs/2-PDAs only. Clean.
9. **`arXiv:2512.01973v2`** (`arx_2512_01973.pdf`, `1,135,848` B, `50` pp., Aiswarya–Baumann–Saivasan–Schütze–Zetzsche, *POPL 2026*) — `downward closure=94`, `0` `blind counter`/`reversal-bounded`/`poly-size` hits. Clean.
10. **`arXiv:2405.10296v2`** (`arx_2405_10296.pdf`, `1,142,681` B, `33` pp., *Verifying Unboundedness via Amalgamation*) — `downward closure=46`, `reversal-bounded=3` (SUP/boundedness history for RBCMs, not poly-size NFAs). Clean.
11. **`arXiv:2307.07460v2`** (`arx_2307_07460.pdf`, `812,902` B, `25` pp., Anand–Zetzsche, *Priority Downward Closures*) — `downward closure=93`; `poly-size` hit is Theorem 4.3 for regular languages. Clean.
12. **`arXiv:2603.20790`** (`arx_2603_20790.pdf`, `621,246` B, `25` pp., *(Sets of) Complement Scattered Factors*) — `downward closure=1` (bib ref `[64]` to Zetzsche *ICALP 2016* only). Clean.

## 4. Mandatory Registries, GitHub & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `1605.03149` `{}`, `Zetzsche` `{}`, `blind counter` `outclaim: 2, report: 2` (`IIS-C-5487` alternation hierarchy for one-way blind-counter automata — unrelated; `c41f9fe846e0` Stanley sequence).
- **`hexagonmath.org`:** `0` / `0` / `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `[]` (no match).
- **`Zenodo`:** `"1605.03149"` `0`; `"downward closure" "blind counter"` `18` unrelated noise.
- **`Figshare`:** `5` unrelated noise / `0`.
- **`DataCite`:** `0` / `0` / `11` unrelated noise.
- **`HAL`:** `0` / `0`.
- **`GitHub` issues:** `"1605.03149"` `0`; `"downward closure" "blind counter"` `2` unrelated (`division-sh/swarm#2542`, `j15marti/pnp#328`).
- **`search_web` (`3` queries):** `lefttosolve`, `blind counter`/`reversal-bounded` downward closures 2017–2026, Zetzsche *ICALP 2016* follow-ups — `0` prior resolutions.

## 5. Disclosed Residuals

1. **`OpenAlex` unreturned delta:** `3/57` (`cited_by_count=57`, `meta.count=54`, all `54/54` fetched).
2. **`S2`:** not re-queried in Gate 3 (G2 `watch-1` hit `HTTP 429` on `ARXIV:1605.03149` and `404` on DOI).
3. **Earlier `arXiv API` `429`/timeout** in initial batch (subsequently succeeded on `task-4076`: `0` / `1` / `13` above, leaving 5 older hits of the 13 unscanned beyond titles).
4. **Inaccessible / unread citers:** `kluedo.ub.rptu.de` (`403`, Zetzsche June 2016 dissertation); `10.53846/goediss-10344` (Siemer pattern-matching thesis, OA link `ediss`) and `10.53846/goediss-10666` (Koß thesis); `FI 8485`, `10.1051/ita/2026036`, `10.1145/3850139`, `EPTCS.451.10`, and paywalled Springer 2026 absent-subsequence / scattered-factor chapters (titles unrelated to blind-counter downward-closure NFA size).
5. `isitsolved.com` API cap limits apply.
