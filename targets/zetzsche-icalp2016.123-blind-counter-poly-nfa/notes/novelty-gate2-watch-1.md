# Gate 2 Novelty Audit — `zetzsche-icalp2016.123-blind-counter-poly-nfa` (`watch-1`)

- **Timestamp (UTC):** `2026-12-24T15:22Z`
- **Reviewer:** `watch-1` (independent; excluded from Gate 3 on this target)
- **Target:** `zetzsche-icalp2016.123-blind-counter-poly-nfa` — Georg Zetzsche, *"The Complexity of Downward Closure Comparisons"*, *ICALP 2016* (LIPIcs Vol. 55, Article 123, pp. 123:1–123:14, `doi:10.4230/LIPIcs.ICALP.2016.123`, `arXiv:1605.03149v1`, CC-BY), §5, p. 123:10
- **Verdict:** **PASS** (no prior proof, counterexample, or collision found; **8/10 OCv2 records [7 distinct OA papers] + 2 extra LIPIcs downward-closure papers full-text PDF scanned clean**; residuals disclosed below)

## 1. Verbatim Statement Verification (VoR PDF & `arXiv:1605.03149v1`)

Downloaded and extracted VoR `icalp2016_123.pdf` (14 pp., `PDFKit`) and `1605.03149.pdf` (24 pp., `PDFKit`). Confirmed §5, p. 123:10 (lines 489–492; `1605.03149v1` p. 10 lines 473–476):

> "Fixed number of counters. Unfortunately, the size bound for the NFAs provided by Theorem 8 has the number of states in the exponent, meaning that if we fix the number $k$ of counters, we still have an exponential bound. In fact, we leave open whether one can construct polynomial-size NFAs for fixed $k$."

- Matches `TARGET.md` verbatim (`1605.03149v1` says *"polynomial-sized NFAs"* and refers to Theorem 5.1; VoR says *"polynomial-size NFAs"* and Theorem 8).

## 2. Citation & Full-Text PDF Audits

- **OpenCitations v2 (`-L`, `doi:10.4230/LIPIcs.ICALP.2016.123`):** `HTTP 200`, **`10` citing records**:
  1. `10.1145/3776716` — Aiswarya, Baumann, Saivasan, Schütze, Zetzsche, *"Bounded Treewidth, Multiple Context-Free Grammars, and Downward Closures"*, *POPL 2026* (`arXiv:2512.01973`, 50 pp.) — **PDF downloaded & scanned clean** (only cites Zetzsche 2016 in bibliography; treats MSO-definable bounded-stw / MCFLs, doubly exponential tree-height NFA bound).
  2. `arXiv:2601.19466` (`lics.2026.69`, downward closures of indexed languages / 2-PDAs) — **PDF downloaded & scanned clean** (cites `[62]` for co-2-NEXP / co-3-NEXP lower bounds and $\Delta(f)$ classes).
  3. `arXiv:2307.07460` — Anand & Zetzsche, *"Priority Downward Closures"* — **PDF downloaded & scanned clean** (only cites Zetzsche 2016 in bibliography; Theorem 4.3 is for NFAs / regular languages).
  4. `10.4230/LIPIcs.ICALP.2020.109` — tree languages / safe recursion schemes (18 pp.) — **PDF downloaded & scanned clean** (cites `[56]` for co-`k`-NEXP hardness of order-`k` safe recursion schemes).
  5. `arXiv:2208.14722` & **6.** `10.4204/EPTCS.367.2` — Kosche, Koß, Manea, Siemer, *"Combinatorial Algorithms for Subsequence Matching: A Survey"* (18 pp.) — **PDF downloaded & scanned clean** (cites `[66]` in bibliography only).
  7. `10.23638/DMTCS-22-4-2` — Paweł Parys, *"A Type System Describing Unboundedness"*, *DMTCS* 22:4:2 (`dmtcs.episciences.org/4748`, 84 pp.) — **PDF downloaded & scanned clean** (cites Zetzsche 2016 in §11 for downward-closure inclusion on recursion schemes).
  8. `10.1109/LICS.2019.8785796` — Leroux & Schmitz, *"Reachability in Vector Addition Systems is Primitive-Recursive in Fixed Dimension"*, *LICS 2019* (`arXiv:1903.08575`, 33 pp.) — **PDF downloaded & scanned clean** (cites `[32]` for Ackermann lower bound on VASS downward-closure inclusion).
  9. `10.53846/goediss-10344` — Stefan Siemer PhD thesis, *"Matching Patterns with Variables in Approximate Settings"* (Göttingen) — metadata checked, unrelated pattern matching (**residual**: full PDF unread).
  10. `10.1007/978-3-031-77019-7_10` — Fazekas & Huang, *"Generalized Parikh Matrices for Tracking Subsequence Occurrences"*, *ICTAC 2024* — Springer paywalled (**residual**: full PDF unread).
- **Extra LIPIcs downward-closure papers scanned (from `1903.08575` refs):**
  - `10.4230/LIPIcs.MFCS.2017.49` — Atig, Meyer, Muskalla, Saivasan, *"On the upward/downward closures of Petri nets"* (14 pp.) — **PDF downloaded & scanned clean** (bibliography cite `[44]` only).
  - `10.4230/LIPIcs.ICALP.2018.119` — Czerwiński, Hofman, Zetzsche, *"Unboundedness problems for languages of vector addition systems"* (15 pp.) — **PDF downloaded & scanned clean** (cites Greibach 1978, Habermehl–Meyer–Wimmel; no blind-counter poly-NFA construction).
- **Semantic Scholar:** `DOI:10.4230/LIPIcs.ICALP.2016.123` → `HTTP 404`; `ARXIV:1605.03149` → `HTTP 429` (stopped immediately without retrying).
- **OpenAlex:** skipped (`$0` daily IP budget until `2026-12-25T04:40Z`).
- **Author thesis / homepage:** `kluedo.ub.rptu.de/frontdoor/index/index/docId/4437` (*Monoids as Storage Mechanisms*, June 2016, contemporaneous with *ICALP 2016*) returned `HTTP 403` (stopped immediately); `zetzsche.xyz` timed out at 10 s.

## 3. Mandatory Registries & Local Snapshot Checks

- **`tools/novelty_grep.py`:** `"ICALP.2016.123" "zetzsche" "blind counter" "downward closure"` → `5` lines across `5/604` files, all unrelated (partially blind counters in pushdown automata `arxiv-recent.md`, `bansal-1212.1485`, `karandikar-1406.0690`, `D'Osualdo–Meyer–Zetzsche` FO reachability).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"Zetzsche"` → `{}`, `"ICALP.2016.123"` → `{}`, `"blind counter downward"` → `{}` (`0` hits each).
- **`lefttosolve.com` (`reg_lts.out`):** `HTTP 200`, `30` entries (`blind signatures` + MO hits; `0` blind counter / downward closure hits).
- **`hexagonmath.org` (`reg_hx.out`):** `HTTP 200`, `total: 0`.
- **`figshare` (POST JSON `{"search_for":"Zetzsche downward closure blind counter","page_size":10}`):** `HTTP 200`, `[]` (`0` hits).
- **`zenodo`:** `q="Zetzsche" "downward closure"` (`total: 123`, top 10 unrelated — chemistry Fritz Zetzsche, frequent itemsets, `25083749` *ten-label obstruction without downward closure*).
- **`datacite` (`-g`):** `total: 814` broad matches (`ICALP.2016.123 OR Zetzsche downward closure`, top 10 unrelated VIX/k-modal/etc.).
- **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200`, `numFound: 0`.
- **arXiv API (`all:"blind counter" AND all:"downward closure"`):** `1` entry (`1409.7922v1` *Computing downward closures for stacked counter automata*, STACS 2015 predecessor — non-elementary bound).

## 4. Web Queries (`search_web`)

1. `"Zetzsche" "blind counter" "downward closure" ("polynomial" OR "NFA" OR "size" OR "automaton")` (only STACS'15 / ICALP'15 / ICALP'16).
2. `"Computing downward closures" "Zetzsche" ("ICALP 2016" OR "10.4230/LIPIcs.ICALP.2016.123" OR "journal" OR "thesis" OR "dissertation")` (pure LIPIcs + 2016 thesis).
3. `"downward closure" "blind counter" ("2017" ... "2026") ("NFA" OR "polynomial" OR "complexity" OR "size")` (no resolution found).
4. `"Georg Zetzsche" ("blind counter" OR "reversal-bounded" OR "subword") "downward closure" ("LICS" OR ... OR "JCSS")` (no resolution found).
5. `"Computing downward closures for stacked counter automata" Zetzsche pdf OR arxiv` (`1409.7922` STACS'15).
6. `site:zetzsche.xyz "downward closure" OR "blind counter" OR "reversal-bounded"` (no poly-size blind-counter NFA paper).
7. `"downward closure" ("reversal-bounded" OR "blind counter" OR "RBC") ("polynomial" OR "exponential" OR "single-exponential" OR "fixed") ("NFA" OR "automaton" OR "state")` (only ICALP'16 exponential bound).
8. `("Baumann" OR "Ganardi" OR "Majumdar" OR "Czerwiński" OR "Czerwinski" OR "Lasota" OR "Karandikar" OR "Schnoebelen") "downward closure" ("blind" OR "counter" OR "reversal")` (no resolution found).
9. `"10.1145/3776716" OR "10.1109/LICS.2019.8785796" OR "10.1007/978-3-031-77019-7_10"` (identified all 3).
10. `"goediss-10344" OR "Zetzsche" "Monoids as Storage Mechanisms" "blind counter" "polynomial"` (thesis overview).
11. `("blind counter" OR "reversal-bounded counter") ("downward closure" OR "downward closures") ("n^" OR "poly(n)" OR "polynomial-size" OR "polynomial size" OR "polynomial-time")` (no resolution found).
12. `("Zetzsche" OR "Baumann" OR "Ganardi" OR "Majumdar" OR "Clemente" OR "Czerwinski") "downward closure" ("2020" ... "2026") ("counter" OR "Parikh" OR "VASS" OR "NFA")` (only POPL'26 / priority / indexed languages).
13. `"Bounded Treewidth, Multiple Context-Free Grammars, and Downward Closures" arxiv` (`2512.01973`, scanned above).
14. `"10.1007/978-3-031-77019-7_10" title authors` (Fazekas–Huang *ICTAC 2024*).
15. `"DMTCS" "22" "4" "2" "unboundedness" OR "Zetzsche" OR "downward"` (Parys 2020, scanned above).
16. `"goediss-10344" title author` (Stefan Siemer thesis).

## 5. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`** skipped (`$0` until `2026-12-25T04:40Z`); **`S2 DOI`** `404`, **`S2 ARXIV:1605.03149`** `429` (stopped) — priority G3 re-check after OpenAlex reset to capture any citing papers missing from `OCv2`'s 10 records (e.g., *STACS*/*ICALP*/*LICS*/*FOSSACS* papers by Zetzsche/Czerwiński/Lasota/Baumann/Majumdar/Ganardi/Hague–Lin).
2. Unread `OCv2` records: `10.53846/goediss-10344` (Siemer approximate pattern-matching thesis) and `10.1007/978-3-031-77019-7_10` (Fazekas–Huang *ICTAC 2024*, paywalled Springer).
3. `kluedo.ub.rptu.de` (Zetzsche's June 2016 dissertation) returned `403`, and `zetzsche.xyz` timed out at 10 s.
