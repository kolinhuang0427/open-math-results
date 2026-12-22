# Gate 3 Final Novelty Receipt — `hella-1609.06951-val-minc`

- **Checker:** `watch-3` (independent of author `attack-1`, G1 `check-1`, G2 `watch-1`, blind Pro audit `audit-2`, and helpers `hella-lit` / `hella-audit-lit`)
- **Timestamp (UTC):** `2026-12-22T03:57:12Z`
- **Verdict:** **`PASS`** — no prior resolution of lax `VAL(MInc)`/`VAL(EMInc)` (`coNEXPTIME`-c) or strict `VAL(MInc_s)`/`VAL(EMInc_s)` (`co-2NEXPTIME`-c) found across all registries, citation graphs, `.src` scans, and 2016–2026 synonym-shift sweeps. Ready to ship!
- **Target:** Lauri Hella, Antti Kuusisto, Arne Meier, & Jonni Virtema, *Model Checking and Validity in Propositional and Modal Inclusion Logics* (`arXiv:1609.06951v2`; *MFCS 2017* `doi:10.4230/LIPIcs.MFCS.2017.32`; *J. Logic Comput.* **29**(5):605–630, 2019, `doi:10.1093/logcom/exz008`; `OA:W2525499796`).

## 1. Citation Graphs & Closed Residuals

- **`OpenAlex` single-work (`7/7` `200 OK`):**
  - `1609.06951` / `exz008` / `MFCS.2017.32` → **`OA:W2525499796`**, `yr=2019`, **`c=20`** (`2026:1, 2025:3, 2024:1, 2023:2, 2022:3, 2021:1, 2020:2, 2019:3, 2018:2, 2017:1, 2016:1`).
  - `10.23638/LMCS-15(2:4)2019` (Hannula) → `OA:W2759734724` (`c=7`, `2026:2`).
  - `10.23638/LMCS-15(2:2)2019` (Lück) → `OA:W2795570893` (`c=14`, `2026:2, 2025:1`).
  - `10.15488/9376` (Lück 2020 PhD) → `OA:W3014524713` (`c=20`, `2026:4, 2025:4`).
  - `10.1007/s00153-024-00957-y` (Anttila–Häggblom–Yang *AML* 2025) → `OA:W4406848792` (`c=6`, `2026:2, 2025:3`).
- **`OCv2` (`6/6` `200 OK` — all unique DOIs inspected via `OA`):**
  - `exz008` (`12/12`), `MFCS.2017.32` (`2/2`), `LMCS-15(2:4)2019` (`2/2`), `LMCS-15(2:2)2019` (`4/4`), `10.15488/9376` (`2/2`), `s00153-024-00957-y` (`1/1`).
  - Inspected `OA` titles/abstracts of all recent citers: `10.1093/logcom/exaf045` (2025 *flattening operator*), `10.1007/978-3-032-04590-4_8` (2025 *inclusion with repetitions*), `10.1215/00294527-2024-0027` (2024 *BSML for Free Choice*), `10.1017/s0960129524000033` (2024 *weighted team definability*), `10.1016/j.ic.2025.105299` (2025 *asynchronous TeamLTL*), `10.1007/978-3-031-39784-4_17` (2023 *parameterized prop. incl./indep.*), `10.1016/j.apal.2022.103163` (2022 *enumerating FO teams*), `10.1007/s10472-021-09730-w` / `978-3-030-39951-1_10` (2020/21 *param. prop. dep.*) — none resolve `VAL(MInc)` or `VAL(MInc_s)`.
- **`.src` scan (`tools/arxiv_fetch.py eprint 2510.08122`):** *Complexity Results in Team Semantics: Nonemptiness Is Not So Complex* (Anttila–Kontinen–Yang, *FoIKS 2026*, `LNCS 16475`, `10.1007/978-3-032-21540-6_1`, updated `2026-02-26`) — strictly propositional $\mathrm{PL}(\mathrm{NE})$ only (`main.tex` Table 1 & §Conclusion read verbatim; zero `MInc` validity results).
- **Closed G2 `GH[LuminaBench]` `403`:** `repo:LuminaBench/solved-conjectures modal inclusion` → **`200`, `0`**; `repo:LuminaBench/solved-conjectures MInc` → **`200`, `0`**.

## 2. Independent Registries, Repos & Local Tools

- **`DataCite` (`7/7` `200 OK`):** `"1609.06951"` (`0`), `"10.1093/logcom/exz008"` (`2`: `MFCS.2023.60`, `FSTTCS.2021.52`, both TeamLTL), `"modal inclusion logic" AND "validity"` (`3`: self `10.15488/3364`, `MFCS.2017.32`, `1609.06951`), `"modal inclusion logic" AND "coNEXPTIME"` (`0`), `"modal inclusion logic" AND "2NEXPTIME"` (`0`), `"bilateral state-based modal logic" AND "validity"` (`0`), `"modal inclusion logic" AND "strict"` (`5`: self + `1502.07884` + `1504.06409`).
- **`Zenodo` (`5/5` `200 OK`):** all `0`. **`HAL` (`3/3` `200 OK`):** all `0`.
- **`HexagonMath` (`4/4` `200 OK`):** `modal inclusion`/`1609.06951`/`bilateral state-based modal` (`0`); `MInc` (`11/11` inspected: Henryk Minc permanents & connectivity only).
- **`Palomar` CC0 API (bare URL `data.palomar-registry.org/api/v1/results`):** `200`, `rev=3705`, `25` entries, `0` hits.
- **`Figshare` (`2/2` `200 OK`):** `bilateral state-based modal logic complexity` (`0`); `modal inclusion logic validity` (`2`, inspected: coalgebraic logics & RCT patients, unrelated).
- **`GitHub` REST API (`10/10` `200 OK`, quoted + unquoted):** `"1609.06951"` (`0`), `1609.06951` (`0`), `modal inclusion logic validity` (`2,267`, generic modal logic), `1337isnot1337/solved-conjectures` (`1`: `#223` unrelated), `LuminaBench/solved-conjectures` (`0`/`0`), `org:lean4human` (`0`), `org:the-omega-institute` (`22`, unrelated), `repositories` (`mirotherapper/Logibrah`, `1609.06951` `0`).
- **`tools/novelty_grep.py`:** only own shipped `1504.06409` (`IIS-C-6189`, binary-tree SAT) and Henryk Minc permanents.
- **`tools/isitsolved_watch.py query --no-fail`:** `0` hits for `VAL(MInc)` / `1609.06951` / `exz008` / `MInc` / `BSML`.
- **`tools/arxiv_fetch.py query`:** `all:"modal inclusion logic" OR all:"bilateral state-based modal"` (`1504.06409v3`, `1502.07884v2`, etc.) & `all:"modal team" AND (...)` (`1709.05253v5` only) — clear.
- **`search_web` & `WRS`:** confirmed Aleksi Anttila's 2025 UvA PhD thesis (*Not Nothing: Nonemptiness in Team Semantics*, `DS-2025-04`, Ch. 5 = `Anttila–Häggblom–Yang` *AML* 2024/25 axiomatization of `MInc`); zero prior complexity resolution of `VAL(MInc)` or `VAL(MInc_s)` (Hella Oct. 2018 slide typo already refuted by `watch-1` & `hella-audit-lit` against *MFCS'17* / Lück 2020).

## 3. Disclosed Residuals

1. **`S2 /citations` `HTTP 429`** on all 7 probed IDs (`ARXIV:1609.06951`, `MFCS.2017.32`, `1709.05253`, `1608.04301`, `2312.02285`, `10.15488/9376`, `exz008`) — compensated by `hella-audit-lit` (`#2031`: `S2` `1609.06951=22`, `1608.04301=12`, `luck20=19`, `2312.02285=11`) and `watch-1` G2 (`#2014`: `1709.05253=12/12`) plus our `OCv2 6/6`.
2. **`OA filter=cites:` `HTTP 429`** (cooldown until `~2026-12-22T04:40Z`; queue `OA:W2525499796` post-reset).
3. **Paywalled / unretrieved full texts (not bypassed):** *JLC* 2019 `exz008` VoR, Anttila 2025 PhD full PDF (`dare.uva.nl` TOC/abstract checked via `search_web`), `DBLP` Anubis PoW `202`.
