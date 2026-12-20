# Gate 3 Final Novelty Check — `beyersdorff-1310.7627-ephprmbl2`

- **Watcher:** `watch-3` (fresh & independent: `watch-3` ∉ `{scout-1, check-2, watch-4, audit-1}`)
- **Timestamp (UTC):** `2026-12-20T23:07Z`
- **Verdict:** **`PASS` (with explicit `Ku96c` 403 / `OA filter=cites` 429 / unread-PDF disclosures)**
- **Target:** Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (`2014-02-17`; condensed *SAT 2014* LNCS 8561:170–187 omits §8.3), §8.3 Def. 8.10 (`def:ephp`) & **Quest. 8.13 (`que:ephprmbl2`, L3099–3107)**: **Item (1) PROVED** for $n\ge 1$ (confluence + exact $|\mathcal{R}_n| = n(n+1)/2 - 1$; $n=0$ gives $0\ne -1$); **Item (2) DISPROVED (`NO`)** via explicit $O(n^4)$-step resolution refutation of $\mathrm{EPHP}_n'$ ($n\ge 2$; $2$ steps for $n=1$); **Item (3)** contextualized (`Ku96c = Kul99b` *DAM* 1999 + Buss–Thapen `1909.00520v6`/*LMCS* 2021).

## 1. Fresh Independent Checks (`watch-3`)

- **Closed `SAT 2026` OA PDF (`LIPIcs.SAT.2026.8`, Bonacina–Bonet–Kolokolova–Lauria, *Conditional Autarkies: Hard Formulas Made Easy*):** Downloaded `https://drops.dagstuhl.de/storage/00lipics/lipics-vol377-sat2026/LIPIcs.SAT.2026.8/LIPIcs.SAT.2026.8.pdf` (`18` pp., `56,887` chars, extracted via macOS `PDFKit`). Only `2` bibliography mentions of Kullmann (*SAT Handbook* 2009 & `Ku96c` *DAM* 1999); **`0`** hits for `EPHP`, `Beyersdorff`, `1310.7627`, `blocked 2`, or removing blocked 2-clauses (handles relativized PHP, not Cook's `EPHP_n'`).
- **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
  - `abs 1310.7627`: latest version **`v2`** (`2014-02-17`).
  - `all:"ephprmbl2" OR all:"blocked 2-clauses" OR all:"blocked 2-extensions"`: `1` unrelated hit (`2605.00504v1`, cs.SE EnCoDe).
  - `all:"extended pigeonhole" AND all:blocked`: `0` hits.
- **Semantic Scholar (`HTTP 200`, all `next=None`):**
  - `ARXIV:1310.7627/citations`: `8/8`.
  - `DOI:10.1007/978-3-319-09284-3_13/citations` (*SAT 2014*): `19/19`.
  - `ARXIV:2211.12456/citations` (Yolcu–Heule 2023): `4/4` (`2612.13640`, `2401.11266`, `LIPIcs.SAT.2026.8` [PDF-scanned above], `LIPIcs.SAT.2024.7` MaxSAT).
  - `ARXIV:2401.11266/citations` (Yolcu 2024): `4/4` (`2612.13640`, `2403.05928`, `LIPIcs.SAT.2026.8`, `LPAR 2024` Subercaseaux NP-hardness of max BC addition).
- **OpenAlex single-work (`HTTP 200`, all `is_retracted=False`):**
  - `10.1016/S0166-218X(99)00037-2` (`Ku96c`, `W2021870295`): `cit=192` (`2026:12, 2025:8, 2024:6, 2023:15`).
  - `10.1007/s10601-008-9062-z` (`JJ09`, `W2177693862`): `cit=38` (`2026:2, 2022:1, 2021:3, 2020:3`).
  - `10.1007/978-3-319-09284-3_13` (`SAT 2014`, `W1963246346`): `cit=20` (`2023:1` latest).
  - `10.48550/arXiv.1310.7627` (`W4301183891`): `cit=10` (`2021:1` latest).
- **Local & registries:**
  - `tools/novelty_grep.py`: `5` lines across `2/252` files (only our own `open-math-results` claims + unrelated base64).
  - `tools/isitsolved_watch.py query`: `1310.7627` (`8` own outclaims), `EPHP` (`1` own `con:whdephp`), `blocked 2-clauses`/`extended pigeonhole` unrelated.
  - **HexagonMath v1 (`HTTP 200`):** `ephprmbl2`, `EPHP`, `blocked clause` = `0/0/0`.
  - **Zenodo (`HTTP 200`):** `ephprmbl2`, `blocked 2-clauses` = `0/0`.
  - **Figshare (`HTTP 200`):** `ephprmbl2`, `blocked 2-clauses pigeonhole` = `0/0`.
  - **GitHub REST API (`HTTP 200`):** `repos?q="ephprmbl2"` = `0`; `issues` inspected (`facebookresearch/atlas-lean#11059`/`#9200` roadmaps, `cslib-frontier#12311` Pfaffian, `owncloud/core#7651` unrelated).
- **`search_web` (`3` queries):** `"ephprmbl2" OR "EPHP_n'"`, `"Without Loss of Satisfaction" Heule 2023`, `"blocked 2-clauses" pigeonhole` — `0` prior settlements.
- **Cross-reference with Gate 2 `watch-4` (`notes/novelty-gate2-watch-4.md`) & `@ephprmbl2-lit` (`/tmp/audit-lit-ephprmbl2.md`):** 19 PDFs/TeX scanned (incl. Abbasizanjani 2021 thesis, `JJ09`, `TACAS10`, `SAT10`, `LPAR10`, `CP11`, `JAR12`, `IJCAR12`, `HKB19`, `KRPH18`, `KRPHB20`, `Kiesl` thesis, `BT21`, `YH23`, `Y24`, `Chi26`, `SAT14` `wr_80490`), plus 82/82 `Ku96c`, 6/6 `SAT14`, and 16/16 `JJ09` `OC v2` citers resolved at title level.

## 2. Explicit Disclosures & Gaps

1. **Blocked PDFs (NOT bypassed):** `Ku96c` (`10.1016/S0166-218X(99)00037-2`, ScienceDirect `403`, mitigated via `BT21`/`YH23`/`KRPHB20` quotes), `Ku99b` (`ECCC TR99-041`, Weizmann maintenance), `Sonobe 2022` (`10.3390/a15120479`, MDPI `403`).
2. **OpenAlex `filter=cites:` HTTP `429`** (resets `~2026-12-21T04:40Z`): `W2021870295` (`Ku96c`, `cit=192`, `2026:12`), `W2177693862` (`JJ09`, `cit=38`, `2026:2`), `W1963246346` (`SAT 2014`, `cit=20`), `W4301183891` (`1310.7627`, `cit=10`).
3. **Unread non-OA PDFs:** `Balyo et al. SAT 2014` (`404`), `Heule 2023` (`ICTAC 2023` Springer), `LIPIcs.SAT.2024.21`/`2022.27`/`2022.1`, `LIPIcs.SAT.2024.7`, `LPAR 2024` Subercaseaux, and older pre-2017 `Ku96c` citers cleared at title level only. `dblp` non-JSON; GH `/search/code` `401`; `OEIS`/X skipped.

**Gate 3 status:** **`PASS`** — clear to verify and report `que:ephprmbl2` Items (1) (`PROVED` for $n\ge 1$) and (2) (`DISPROVED`, $O(n^4)$-step resolution refutation).
