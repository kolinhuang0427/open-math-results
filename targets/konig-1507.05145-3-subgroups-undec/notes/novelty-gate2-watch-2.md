# Gate 2 Novelty Check (`watch-2`): `konig-1507.05145-3-subgroups-undec`

- **Verdict:** **PASS** (no prior undecidability/decidability proof for membership in a product of three subgroups $G_1 G_2 G_3$ of a polycyclic or nilpotent group found; `watch-2` excluded from Gate 3 on this target)
- **UTC checked:** `2026-12-23T15:26:39Z` – `2026-12-23T15:29:30Z`
- **Target:** Daniel König, Markus Lohrey, and Georg Zetzsche, *"Knapsack and subset sum problems in nilpotent, polycyclic, and co-context-free groups"*, `arXiv:1507.05145v1` (`cs.FL`), *AMS Contemporary Mathematics* 677:129–144 (2016), `doi:10.1090/conm/677/13625`.
- **Statement checked:** `1507.05145/main.tex:733–738` (Remark following `Theorem~\ref{thm-4-subgroups}`, verified verbatim; `v1` is the sole arXiv version):
  > *"In contrast to Theorem~ \ref{thm-4-subgroups}, it was shown in \cite{LeWi79} that a product of two subgroups of a polycyclic group is closed in the profinite topology. Since polycyclic groups are finitely presented it follows that membership in a product of two subgroups of a polycyclic group is decidable. This leaves open whether membership in a product of three subgroups of a polycyclic (or nilpotent) group is decidable."*

## Local Dedup & Snapshot Sweep

- `ls -la targets/*1507.05145* targets/*konig* targets/*lohrey* targets/*subgroup*`: only `konig-1507.05145-3-subgroups-undec` (plus unrelated `aaronson-0902.3175`, `lohrey-1102.2782`, `lohrey-1502.04625`).
- `grep -nF "1507.05145" INDEX.md RESULTS.md`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail "1507.05145" "Konig" "Lohrey" "Heisenberg" "knapsack"`: `1507.05145` → `{}`; `Konig` (`3` open + `5` report), `Lohrey` (`3` outclaim), `Heisenberg` (`5` open + `10` outclaim + `1` posit + `1` receipt + `2` report) — all unrelated (Ryser/Aharoni–Berger/Pansu/quantum Heisenberg/Kuske–Lohrey/Göller–Lohrey).
- `tools/novelty_grep.py "1507.05145" "Lohrey" "Heisenberg" "product of subgroups" "G_1 G_2 G_3"`: all unrelated (spin/quantum Heisenberg, Weyl–Heisenberg SIC, `H_3(\mathbb{Z})` growth in `hexagonmath-probe.json`).

## Mandatory Registries

- **`lefttosolve.com`** (`/api/problems?q=...`):
  - `1507.05145`: HTTP `200`, `total=18` (all unrelated math/OEIS items).
  - `product of three subgroups`: HTTP `200`, `total=1` (*Haar measure decomposition*; unrelated).
- **`hexagonmath.org`**: `1507.05145` (`200`, `0`), `product of subgroups` (`200`, `0`).
- **`zenodo`**: `1507.05145` (`200`, `0`), `"product of three subgroups"` (`200`, `0`).
- **`hal`**: `1507.05145` (`200`, `0`), `"product of three subgroups"` (`200`, `0`).
- **`figshare`** (API v2 POST): `1507.05145` (`200`, `n=5`, unrelated), `"product of three subgroups Heisenberg"` (`200`, `n=0`).
- **`datacite`**: `1507.05145` timed out (`-1`); `"three subgroups" Heisenberg` timed out (`-1`).
- **`GitHub` REST API** (`search` remaining `10/10`):
  - repos `"1507.05145"`: `200`, `0`.
  - issues `"1507.05145"`: `200`, `0`.
  - issues `"product of three subgroups"`: `200`, `12` — **all 12 inspected & unrelated** (`Eianex/4d-strings#621`, `agalatan/math-lean#160/445`, `ualib/agda-groups#56`, `TauCetiProject/TauCeti#56928/60144/4337`, `AnabLab/kb#367`, `SamuelSmthSmth/lemmata#38`, `facebookresearch/atlas-lean#13256`, `definitely-stable/ChunkShift#221`, `emanuelelongoni/arche#572`).

## Citation Graph, Author Follow-Ups & `.src` Full-Text Checks

- **`Crossref`:** `10.1090/conm/677/13625` (`is-referenced-by-count=13`).
- **`OpenCitations` (`OCv2`) on `10.1090/conm/677/13625`:** HTTP `200`, **`18` records** (3 blank dated `2018`, `2022`, `2025`; 15 DOIs resolved):
  - `10.4230/lipics.stacs.2018.32` (Ganardi–König–Lohrey–Zetzsche, *Knapsack Problems for Wreath Products*, STACS 2018)
  - `10.4230/lipics.icalp.2019.44` (Colcombet–Ouaknine–Semukhin–Worrell, *Reachability for Low-Dimensional Matrix Semigroups*, ICALP 2019)
  - `10.4230/lipics.icalp.2020.126` (Figelius–Ganardi–Lohrey–Zetzsche, *Knapsack in Wreath Products*, ICALP 2020)
  - `10.1007/978-3-031-45286-4_4` (Bell–Niskanen–Potapov, *Complex Heisenberg Matrices*, RP 2023 — Identity/Group problems in $\mathsf{P}$, unrelated via `search_web`)
  - `10.1142/s021819671950019x` (Macdonald–Miasnikov–Ovchinnikov, *Low-complexity computations for nilpotent subgroup problems*, IJAC 2019 — unread VoR)
  - `10.1137/22m1512612` (Diekert–Potapov–Semukhin, *Flat Rational Subsets of $\mathrm{GL}(2,\mathbb{Q})$*, SICOMP 2024)
  - `10.1145/3476446.3535482` (Figelius–Lohrey, *Exponent Equations in HNN-extensions*, ISSAC 2022)
  - `10.1142/s0218196723500285` (Ganardi–Lohrey–Zetzsche, *Knapsack/PWP in solvable BS groups*, IJAC 2023)
  - `10.1016/j.jalgebra.2021.08.016` (Figelius–Lohrey–Zetzsche, *Closure properties of knapsack semilinear groups*, J. Algebra 2022)
  - `10.1112/blms.12921` (Ciobanu–Levine–Logan, *PCP for hyperbolic & virtually nilpotent groups*, BLMS 2023)
  - `10.1007/s00224-017-9808-3` (Lohrey–Zetzsche, *Knapsack in Graph Groups*, ToCS 2018)
  - `10.1007/978-3-030-13435-8_6` (Bishop–Elder, *Bounded Automata Groups are co-ET0L*, LATA 2019)
  - `10.1007/978-1-4614-6624-6_86-1` (Gribanov–Malyshev, *Gomory Group Minimization*, 2025)
  - 2 unrelated CS/IT papers (`10.32628/cseit206285`, `10.1109/ispa-bdcloud-socialcom-sustaincom59178.2023.00119`).
- **`OCv2` on `10.1515/jgth-2023-0119`** (V. A. Roman'kov, *"On decidability of the product of subgroups membership problem for nilpotent groups"*, *J. Group Theory* 2024): HTTP `200`, `0` citers. Via `search_web`, Roman'kov (2024) proves decidability for **2** subgroups in class-2 nilpotent groups and undecidability for **4** subgroups in $H^n$, leaving **3** subgroups open.
- **Full-text `.src` scans (0 matches to 3-subgroup membership / `LeWi79` / `thm-4-subgroups`):**
  - `arXiv:2401.15504v6` (Corentin Bodart, *"Membership problems in nilpotent groups"*, 2024–2026): `sec4_Q.tex` + all `.tex`/`.bib` scanned — treats rational subset / bounded regular languages / knapsack in $H_3(\mathbb{Z})$, no 3-subgroup membership result.
  - `arXiv:2209.14786v1` (Vitaly Roman'kov, *"Undecidability of the submonoid membership problem for a sufficiently large finite direct power of the Heisenberg group"*): submonoid membership only, no 3-subgroup membership result.
- **`arXiv` follow-up queries:**
  - `all:"product of subgroups" AND (all:"Heisenberg" OR all:"nilpotent" OR all:"polycyclic")` (3 unrelated hits).
  - `all:"three subgroups" AND (all:"Heisenberg" OR all:"nilpotent" OR all:"polycyclic")` (2 unrelated hits).
  - `au:"Bodart"`, `au:"Dong"`, `au:"Roman'kov" OR au:"Romankov"` (only `2401.15504v6` & `2209.14786v1` relevant; both `.src`-checked above).
- **Web searches (`search_web`, 9 queries):** Checked `1507.05145`/`König`–`Lohrey`–`Zetzsche`, `Roman'kov` 2024–2026 (`10.1515/jgth-2023-0119`), `Dong`/`Bodart`/`Lohrey`/`Zetzsche`, `G_1 G_2 G_3` Heisenberg/nilpotent/polycyclic, `Lennox`–`Wilson`, `Macdonald–Miasnikov–Ovchinnikov`, `Bell–Niskanen–Potapov`, and `mathoverflow.net`. **0 prior settlements of 3-subgroup membership found.**

## Near Misses

- **Roman'kov (*J. Group Theory* 2024, `10.1515/jgth-2023-0119`):** proves undecidability for **4** finitely generated subgroups in $H^n$ (matching `Theorem~\ref{thm-4-subgroups}` of `1507.05145`), leaving **3** subgroups open.
- **Lennox–Wilson (1979):** proved product of 2 subgroups in polycyclic groups is profinitely closed (hence decidable), while product of 3 need not be closed — does not settle decidability of membership in $G_1 G_2 G_3$.

## Disclosed Residuals

- **Unread VoR PDFs:** *AMS Contemporary Mathematics* `677:129–144` (`10.1090/conm/677/13625`), `Roman'kov 2024` (`10.1515/jgth-2023-0119`), `Macdonald–Miasnikov–Ovchinnikov` (`10.1142/s021819671950019x`), `Figelius–Lohrey–Zetzsche` (`10.1016/j.jalgebra.2021.08.016`), `Figelius–Lohrey` (`10.1145/3476446.3535482`), `Ganardi–Lohrey–Zetzsche` (`10.1142/s0218196723500285`), and the 3 LIPIcs papers (`STACS'18.32`, `ICALP'19.44`, `ICALP'20.126` — titles/abstracts verified via web, full PDFs not read).
- **Blank `OCv2` records:** 3 of the 18 citations of `10.1090/conm/677/13625` (dated `2018`, `2022`, `2025`) carry no DOI/metadata in `OCv2`.
- **Rate-limited / timed-out / gated APIs (not bypassed):** `DataCite` (2× timeout), `OpenAlex` (`429`, held off until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429`), `DBLP` (Anubis PoW — skipped), `ECCC` (anti-bot — skipped), unauthenticated GitHub code search (`401`).
