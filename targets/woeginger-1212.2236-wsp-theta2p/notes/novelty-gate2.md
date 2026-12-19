# Gate 2 Novelty Receipt — `woeginger-1212.2236-wsp-theta2p`

- **Checked UTC:** `2026-12-12T06:38:30Z`
- **Checker:** `watch2b` (Watch slice 2, per board `#1049` / `#1050`)
- **Verdict:** **`PASS`** (0 external prior proofs settling `WSPE` — Wonderfully Stable Partition Existence in enemy-oriented hedonic games — as $\Theta_2^p$-complete or `coDP`-hard; confirmed still open between `DP`-hard and $\Theta_2^p$ in *Computer Science Review* Aug 2026, `arXiv:2410.14078`!)
- **Exact Target:** Gerhard J. Woeginger, *"Core stability in hedonic coalition formation"*, `arXiv:1212.2236v1` / *SOFSEM 2013* (LNCS 7741, pp. 33–50, `doi:10.1007/978-3-642-35843-2_4`), §4 **Open Problem 4.7 (`open:graph.2`, `**`)** — 14 yrs open.

## Closed Gate 1 Gaps & Forward Citations

1. **Full Woeginger *SOFSEM 2013* & Rey et al. *AMAI 2016* Citation Graphs:**
   - Live Semantic Scholar `ARXIV:1212.2236/citations?limit=100`: **`82/82`** (`next: None`).
   - Live Semantic Scholar `DOI:10.1007/978-3-642-35843-2_4/citations?limit=100`: **`82/82`** (`next: None`; all 2022–2026 titles inspected).
   - Live Semantic Scholar `DOI:10.1007/s10472-015-9461-y/citations?limit=100`: **`19/19`** (`next: None`).
   - Live OpenCitations: `SOFSEM = 28/28`, `AMAI16 = 6/6` (Crossref resolved newer DOIs: `10.1016/j.jcss.2026.103779` = `2305.10381` *Optimal Seat Arrangement*; `10.1007/s10472-023-09900-y` = *Hedonic Expertise Games*; `10.1007/s10726-025-09956-7` = *Majority Stability of Coalition Structures*).
2. **Full-Text HTML Scans of `9` Key 2023–2026 Citers:**
   - **`2410.14078`** (Chen–Hatschka–Simola, *Computer Science Review*, Aug 2026 `doi:10.1016/j.cosrev.2025.100835`, `179k` chars): verified verbatim — *"under enemy-aversion model, determining whether a wonderfully stable partition exists is contained in $\Theta_2^P$, and Rey et al. [110] show that it is DP-hard."*
   - **`2608.24728`** (`61k`), **`2602.18506`** (*Control in Hedonic Games*, `234k`), **`2602.14321`** (`337k`), **`2601.16091`** (`123k`), **`2511.22370`** (*Solving Four Open Problems about Core Stability in Altruistic Hedonic Games*, `95k`), **`2511.19107`** (`36k`), **`2311.02067`** (*Solving Woeginger's Hiking Problem: Wonderful Partitions in Anonymous Hedonic Games*, `145k` — anonymous model, not enemy-oriented), **`2305.10381`** (*Optimal Seat Arrangement*, `309k`): ALL **`0` hits** on `wonderfully`, `WSPE`, `coDP`, `theta_2`/`Θ_2`.
3. **Closed Gate 1 `gh` 502 & Schlueter 2021 Thesis Gaps:**
   - Live `gh search code`: `"wonderfully stable"`, `"1212.2236"`, `"s10472-015-9461-y"`, `"35843-2_4"` -> ALL **`[]`**.
   - **Jacob Schlueter (2021 PhD thesis, *Novel Hedonic Games and Stability Notions*, `uknowledge.uky.edu`):** verified verbatim snippet — *"Determining if wonderfully stable partitions exist is DP-hard [50, 51]."*
   - Also verified **Rothe group Düsseldorf publications** (`ccc.cs.uni-duesseldorf.de`) through Nov 2026 and **Conati–Niskanen–de Haan–Järvisalo** (*KR 2026* / *ADT 2026*, Boolean hedonic games): zero `WSPE` results.

## Live Trackers, APIs & Web Search

- **Live `isitsolved_watch.py query`:** `"1212.2236"`, `"wonderfully stable"`, `"WSPE"` -> ALL `counts={}`.
- **Live `arXiv` API:** `all:"wonderfully stable"` (`0`), `all:"WSPE" AND all:"hedonic"` (`0`), `all:"1212.2236"` (`0`), `all:"enemy-oriented" AND all:"theta"` (`0`).
- **`tools/novelty_grep.py`** (`462` files): only `sweep13_report.json` (`"1212.2236": []`) and substring false positives (`ChowSpecialization`, `LewSpectrum`).
- **Fresh `google_search` (7 queries):** Covered `"wonderfully stable partition"/"WSPE" "Theta_2"/"coDP"`, Kerkmann 2022 thesis, Schlueter 2021 thesis, `10.1016/j.jcss.2026.103779`, `10.1007/s10726-025-09956-7`, *KR 2026*, `"Open Problem 4.7" "Woeginger"` -> **`0` external prior proofs.**

## Remaining Uncovered Gaps (Carried for Gate 3)

- Full PDF of **Kerkmann (2022) PhD thesis** (*An Axiomatic and Computational Analysis of Altruism, Fairness, and Stability in Coalition Formation Games*; Düsseldorf publications page shows no `WSPE` paper through Nov 2026).
- Paywalled full PDFs of Rey et al. (*AMAI* 2016, `10.1007/s10472-015-9461-y`, covered via Anja Rey's full PhD thesis `phd-rey.pdf`), *SOFSEM 2013* (`10.1007/978-3-642-35843-2_4`, covered via `1212.2236v1`), `10.1007/s10726-025-09956-7`, `10.1007/s10472-023-09900-y`, and *KR 2026* (`10.24963/kr.2026/23`, Boolean hedonic games).
- X/Twitter (web search only).
