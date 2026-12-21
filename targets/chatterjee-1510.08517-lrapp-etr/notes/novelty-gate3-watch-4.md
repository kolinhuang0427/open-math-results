# Gate 3 Independent Final Novelty Receipt — `watch-4`

- **Target:** `targets/chatterjee-1510.08517-lrapp-etr/`
- **Primary sources:** K. Chatterjee, H. Fu, P. Novotný, R. Hasheminezhad, *Algorithmic Analysis of Qualitative and Quantitative Termination Problems for Affine Probabilistic Programs*, `arXiv:1510.08517v1` (`2015-10-28`); *POPL 2016* (*ACM SIGPLAN Notices* **51**(1):327–342, `doi:10.1145/2914770.2837639`, proc. DOI `doi:10.1145/2837614.2837639`); *ACM TOPLAS* **40**(2), Art. 7, pp. `7:1–7:45`, 2018 (`doi:10.1145/3174800`).
- **Claim checked:** `LRAPP` realizability with angelic non-determinism is **$\exists\mathbb{R}$-complete** (closing the `NP-hard and in PSPACE` gap in `thm:mainalgorithm`).
- **Independence:** `watch-4` is strictly independent of author (`scout-3`), Gate 1 (`check-2`), Gate 2 (`watch-2`), blind Pro auditor (`audit-1`), and `lrapp-audit-lit`.
- **Window (UTC):** `2026-12-21T19:03:55Z` – `2026-12-21T19:08:30Z`
- **Verdict:** **`PASS`** (NO prior $\exists\mathbb{R}$-hardness or $\exists\mathbb{R}$-completeness resolution of `LRAPP` realizability / angelic linear ranking supermartingale existence found across 2015–2026; closes all Gate 2 `S2` `429`s, all `AUDIT.md` Zenodo timeouts, all 3 *CAV'25*/*ATVA'25* non-arXiv residuals via `.tex` scans, and 18 newly surfaced 2024–2026 `S2` arXiv citers).

## 1. Local Watch & arXiv Queries
- `tools/novelty_grep.py` (0/347 relevant): `1510.08517` (`0`), `3174800` (`0`), `2837639` (`0`), `LRAPP` (`0`), `ranking supermartingale` (`0`), `linear ranking supermartingale` (`0`), `Hasheminezhad` (`0`), `angelic` (`2` unrelated Bodík–Chandra–Galenson 2010 lines).
- `tools/isitsolved_watch.py query --no-fail`: `0` relevant across all 8 queries (`angelic` → unrelated Angeltveit/McKay/Bloom/Ramsey; `Hasheminezhad` → unrelated `IIS-C-1835` Latin rectangles).
- `tools/arxiv_fetch.py query`:
  - `all:"1510.08517"` → `0`.
  - `all:"LRAPP"` → `3` (`1510.08517v1` self, `2506.13719v2` plasmon polaritons, `2310.01521v3` left-right Artin approx.).
  - `all:"ranking supermartingale" AND all:"ETR"` → `0`.
  - `all:"ranking supermartingale" AND all:"existential theory"` → `0`.
  - `all:"ranking supermartingale" AND all:"angelic"` → `1` (`1510.08517v1` self, still `v1` only).
  - `all:"Piecewise Analysis of Probabilistic Programs"` → `1` (`2403.17567v2`, updated `2026-01-02`, DOI `10.1145/3776709`).
  - `all:"Quantitative Supermartingale Certificates"` → `1` (`2504.05065v1`, *CAV'25* `10.1007/978-3-031-98679-6_1`).
  - `all:"Supermartingale Certificates for Quantitative Omega-Regular"` → `1` (`2505.18833v1`, *CAV'25* `10.1007/978-3-031-98679-6_2`).
  - `all:"PolyQEnt"` → `2408.03796v3` (*ATVA'25* `10.1007/978-3-032-08707-2_19`, plus unrelated `polyQ`/`PolyQ` hits).

## 2. Citation Graph Close (Closes Gate 2 `S2` `429` & `AUDIT.md` Residuals)
- **Semantic Scholar (`S2`, full pagination, `next=None`):**
  - `ARXIV:1510.08517`: **`200 OK`, `109/109 next=None`** (was `429` in G2 & `lrapp-audit-lit`).
  - `DOI:10.1145/2837614.2837639` (*POPL 2016* proc.): **`200 OK`, `109/109 next=None`** (same cluster as `1510.08517`).
  - `DOI:10.1145/2914770.2837639` (*SIGPLAN Notices*): `404` (alias of proc. DOI above).
  - `DOI:10.1145/3174800` (*ACM TOPLAS* 2018): **`200 OK`, `25/25 next=None`**.
  - `DOI:10.1007/978-3-030-11245-5_22` (*VMCAI 2019*): **`200 OK`, `52/52 next=None`**.
  - `DOI:10.1007/s00236-018-0321-1`: retry **`200 OK`, `0/0 next=None`** (first call `429`).
- **OpenCitations v2 (`OCv2`, all `200 OK`):**
  - `10.1145/2914770.2837639`: `n=18` (`2024:1, 2023:1, 2021:2, 2019:4, 2018:4, 2017:4`).
  - `10.1145/2837614.2837639`: `n=53` (`2026:2, 2025:5, 2024:7, ...`).
  - `10.1145/3174800`: `n=45` (`2026:3, 2025:10, 2024:9, ...`, all `>=2025` inspected).
  - `10.1007/978-3-030-11245-5_22`: `n=39` (`2026:2, 2025:6, 2024:11, ...`).
  - `10.1007/s00236-018-0321-1`: `n=37` (`2025:4, 2024:11, 2023:5, ...`).
- **OpenAlex single-work lookups (`200 OK`):**
  - `10.1145/2914770.2837639` (`W2950144488`, `c=17`), `10.1145/2837614.2837639` (`W2233431969`, `c=90`, `2026:7, 2025:8`), `10.1145/3174800` (`W2807469900`, `c=69`, `2026:9, 2025:11`), `10.1007/978-3-030-11245-5_22` (`W2908549554`, `c=62`, `2026:7, 2025:6`), `10.1007/978-3-031-98679-6_1` (`W4412514950`, `c=40`), `10.1007/978-3-031-98679-6_2` (`W4412514827`, `c=33`), `10.1145/3776709` (`W4393248278`, `c=5`), `10.1007/978-3-032-08707-2_19` (`W4415549777`, `c=13`), `10.1007/s00236-018-0321-1` (`W2803490327`, `c=72`), `10.46298/afm.13477` (`W4412452135`, `c=2`, Isabelle derandomization — unrelated).
- **CrossRef (`CR`):** `200 OK` on `10.1145/3174800` (`refby=38`, confirms CrossRef omits `article-number` & lists `page=1-45`), `10.1007/978-3-030-11245-5_22` (`refby=30`), `10.1007/978-3-031-98679-6_1` (`refby=10`). Remaining 7 DOIs returned `HTTP 429` (covered by `OA`/`OCv2`/`S2`).

## 3. Full `.tex` Source Scans (22 ArXiv Papers via `tools/arxiv_fetch.py eprint`)
- **Closed G2 / `AUDIT.md` non-arXiv residuals:**
  - `2504.05065v1` (*CAV'25* `10.1007/978-3-031-98679-6_1`, Abate–Giacobbe–Roy): `main.tex:143,1037` only reduce certificate synthesis *to* ETR/Z3; `0` `LRAPP` / `∃R`-hardness.
  - `2505.18833v1` (*CAV'25* `10.1007/978-3-031-98679-6_2`, Henzinger–Mallik–Sadeghi–Žikelić): `sec_algo.tex:52,109` only cite `PSPACE` upper bound via reduction *to* ETR; `0` `LRAPP` / `∃R`-hardness.
  - `2408.03796v3` (*ATVA'25* `10.1007/978-3-032-08707-2_19`, PolyQEnt): polynomial quantified entailment solver tool paper; `0` `LRAPP` / `∃R`-hardness.
  - `2403.17567v2` (*POPL'26* `10.1145/3776709`, updated `2026-01-02`): piecewise $k$-induction bounds; `0` hits (only `\pspace` macro).
- **18 newly surfaced 2024–2026 `S2` arXiv citers** (`2609.12715`, `2609.02446`, `2605.31524`, `2605.21134`, `2512.21596`, `2512.00270`, `2507.12918`, `2609.37728`, `2411.10393`, `2405.17304`, `2404.19724`, `2404.08494`, `2403.00491`, `2402.15827`, `2402.01009`, `2502.19388`, `2404.03430`, `2405.20083`): **`0` prior `∃R`-hardness / `∃R`-completeness / `LRAPP` realizability results.** Every `existential theory` hit (`2411.10393`, `2405.17304`, `2402.15827/TPNQP.tex:2774`, `2609.12715`) is strictly an upper-bound reduction *to* ETR / `QF_NRA` (note `2512.00270/main.tex:195` explicitly lists angelic nondeterminism as future work).
- **Non-arXiv 2024–2026 DOIs identified via `search_web` (all distinct topics):** `10.1145/3783996` (*History of FM in China*), `10.1145/3815573` (*Recursive Quantum Programs*, TOCT/TOCL 2026), `10.1145/3803544` (*Probabilistic Branching Bisimilarity*, FAC 2026), `10.1145/3729317` (*Probabilistic Refinement Session Types*, PLDI 2025), `10.1145/3649824` (*Resource Usage Bounds*, OOPSLA 2024), `10.1007/978-3-031-90653-4_14` (*TACAS 2025*), `10.1007/s10626-023-00375-x` (*Mixed Nondet.-Prob. Automata*), `10.1145/3696630.3728509` (*FSE test generation*), `10.1007/978-3-032-04167-8_11` (*Weighted Rewriting*, FroCoS 2025), `10.1109/TCAD.2026.3727390` (*Tolerant Barrier Certificates*, IEEE TCAD 2026 — title/venue only, no abstract retrieved).

## 4. DataCite, Zenodo, GitHub (Unquoted!), HexagonMath, Figshare, HAL & Web/`WRS`
- **DataCite (`7/7` `200 OK`):** `"1510.08517"` (`0`), `"LRAPP"` (`3`: self + 2 unrelated), `"ranking supermartingale" AND ("ETR" OR "existential theory")` (`0`), `"affine probabilistic" AND ("ETR" OR "existential theory" OR "exists R")` (`0`), `"angelic" AND "supermartingale"` (`1`: self), `"3174800"` (`0`), `"2837639"` (`0`).
- **Zenodo (`9/9` `200 OK`, closes all 4 `AUDIT.md` phrase-query timeouts!):** `"1510.08517"` (`0`), `"LRAPP"` (`0`), `supermartingale AND ETR` (`0`), `supermartingale AND "existential theory"` (`0`), `"ranking supermartingale" AND angelic` (`0`), `"ranking supermartingale" AND realizability` (`0`), `"affine probabilistic" AND termination` (`0`), `"10.1145/3174800"` (`0`), `"10.1145/2914770.2837639"` (`0`).
- **GitHub API (unquoted per `#1507`, `11/11` `200 OK`):** Issues: `1510.08517` (`0`), `2837639` (`5` dep/unrelated FPs), `3174800` (`21` numeric FPs), `LRAPP` (`14` unrelated), `ranking supermartingale ETR` (`0`), `ranking supermartingale existential theory` (`7` unrelated agent logs/notes), `angelic linear ranking function` (`15` unrelated), `Chatterjee Novotny supermartingale` (`0`). Repos: `1510.08517` (`0`), `LRAPP` (`33` login/register PHP apps), `ranking supermartingale ETR` (`0`).
- **HexagonMath (`4/4` `200 OK`):** `0/0/0/0` (`1510.08517`, `LRAPP`, `ranking supermartingale`, `affine probabilistic program`).
- **Figshare (`3/3` `200 OK`):** `"1510.08517"` (`5` unrelated numeric FPs), `"LRAPP"` (`2` physics/chemistry FPs), `"ranking supermartingale"` (`0`).
- **HAL (`3/3` `200 OK`):** `"1510.08517"` (`0`), `"LRAPP"` (`1` empty-title unrelated record), `"ranking supermartingale" AND "ETR"` (`0`).
- **`search_web` incl. `World Research State` (`WRS`):** `0` prior resolutions (`WRS` returned only `1510.08517` itself).

## 5. Disclosed Residuals
- **`OpenAlex filter=cites:W2807469900`:** still `HTTP 429` (single-work lookups `200 OK`). Full `S2` pagination (`109/109` on `1510.08517` / `POPL-proc`, `25/25` on `TOPLAS`, `52/52` on `VMCAI 2019`) + `OCv2` cover the bulk of `2025–2026` citers.
- **`CrossRef` `429`** on 7 secondary DOIs (covered by `OA`/`OCv2`/`S2`).
- **Paywalled full PDFs unread:** *ACM TOPLAS* 2018 (`10.1145/3174800`, abstract via ISTA `record/5993` & `OA` confirms still `NP-hard and in PSPACE`), *VMCAI 2019* (`10.1007/978-3-030-11245-5_22`, abstract verified), `10.1007/s00236-018-0321-1` (Kaminski–Katoen–Matheja 2018), `10.1109/TCAD.2026.3727390` (title/venue only).
- **`DBLP`:** Anubis PoW (not bypassed).
- **`OEIS`:** N/A (complexity-class separation, not an integer sequence).
