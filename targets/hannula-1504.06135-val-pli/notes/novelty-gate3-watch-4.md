# Gate 3 FINAL Novelty Check — `watch-4`

- **Target:** `targets/hannula-1504.06135-val-pli/` (`arXiv:1504.06135v2`, *ACM TOCL* **19**(1), Art. 2, pp. 2:1–2:14, 2018, `doi:10.1145/3157054`; *MFCS 2015*, LNCS 9234:269–280, `doi:10.1007/978-3-662-48057-1_21`; `OA:W2964051209`, `PLcomp.tex` L459–469 & L720–722)
- **Claim checked:** Unquantified `VAL(PLI)` is **`coNEXPTIME^{NP}`-complete** (`Π_2^{EXP}`-complete) under **both lax and strict** team semantics (already in `PL[⊥, dep]` with ONE unconditional independence atom; pure `PL[⊥]` & `MLInd` upper bound explicitly disclaimed).
- **Timestamp:** `2026-12-22T00:01:38Z` – `2026-12-22T00:04:43Z`
- **Role independence:** `watch-4` ≠ author (`attack-2`), ≠ Step-0 (`watch-3`, `pli-lit`), ≠ Gate 1 (`check-2`, `#1801`), ≠ Gate 2 (`watch-2`, `#1802`), ≠ blind Pro audit (`audit-1` R2 `PASS`, `#1820`) & helper (`hannula-audit-lit`).
- **Verdict:** **`PASS`** — closed ALL 7 `S2` citation lists (incl. prior `429`s on `DOI:10.1145/3157054` `28/28` and `ARXIV:1609.06951` `22/22`), inspected a newly surfaced DataCite 2026 Zenodo record (`10.5281/zenodo.25183346`, distinct), verified all 5 new `>=2024` `OCv2`/S2 citing DOIs via OpenAlex + 6 arXiv `.tex` sources, and confirmed zero prior resolution of unquantified `VAL(PLI)`.

## 1. Local & Tracker Checks
- `.venv/bin/python tools/novelty_grep.py`: `"1504.06135"`, `"VAL(PLI)"`, `"3157054"`, `"propositional independence logic"`, `"coNEXPTIME"`, `"Hannula"` -> `0 lines across 0/382 files`.
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail`:
  - `"1504.06135"`, `"3157054"`, `"Hannula"` -> `counts={}` (`0`).
  - `"independence logic"` (`open=4, report=98`), `"VAL(PLI)"` (`report=8`), `"propositional independence"` (`open=2, outclaim=8, report=374`) -> top hits all unrelated (`NIP Fields`, Erdős #184/#550/#1220/#623/#677, Beal, Snellman, etc.).

## 2. Citation Graph Exhaustion (ALL 7 `S2` Endpoints Closed!)
- **Semantic Scholar (`/citations`, `limit=100`):**
  - **`DOI:10.1145/3157054` (closed prior G2 `429`!):** `28/28 next=None`, `recent>=2024=7` (`2605.21113`, `2603.08646`, `2602.21360`, `2510.08122`, `2505.08522`, `2409.18667`, `2405.06973`).
  - `ARXIV:1504.06135`: `21/21 next=None`, `recent>=2024=0`.
  - `DOI:10.1007/978-3-662-48057-1_21`: `21/21 next=None`, `recent>=2024=0`.
  - `ARXIV:1608.04301` (`Han19`): `12/12 next=None`, `recent>=2024=3` (`2605.31269`, `2512.15680`, `2409.18667`).
  - **`ARXIV:1609.06951` (closed prior Step-0/G2 `429`!):** `22/22 next=None`, `recent>=2024=1` (`2510.08122`).
  - `DOI:10.23638/LMCS-15(2:4)2019`: `12/12 next=None`, `recent>=2024=3` (same 3 as `1608.04301`).
  - `DOI:10.15488/9376` (Lück 2020 PhD thesis): `19/19 next=None`, `recent>=2024=3` (`2510.08122`, `2505.21149`, `10.4230/LIPIcs.CSL.2024.48`).
- **OpenAlex Single-Work (`200` on all 5):**
  - `W2964051209` / `doi:10.1145/3157054`: `c=41` (2018, *Complexity of Propositional Logics in Team Semantics*).
  - `doi:10.1007/978-3-662-48057-1_21`: `W1736037452`, `c=20` (2015).
  - `doi:10.23638/LMCS-15(2:4)2019`: `W2759734724`, `c=7` (2019).
  - `doi:10.15488/9376`: `W3014524713`, `c=20` (2020).
- **OpenCitations v2 (`/citations`, `200` on all 4):**
  - `10.1145/3157054`: `25` (`>=2024`: `2409.18667`, `2510.08122`, `10.1016/j.ic.2025.105299`, `10.1017/s0960129524000033`).
  - `10.1007/978-3-662-48057-1_21`: `12` (`>=2024`: `0`).
  - `10.23638/LMCS-15(2:4)2019`: `2` (`>=2024`: `2409.18667`).
  - `10.15488/9376`: `2` (`>=2024`: `10.1093/logcom/exaf045`, `10.1215/00294527-2024-0027`).
- **OA single-work verification of all 5 newly listed `>=2024` DOIs (all distinct):**
  - `10.1016/j.ic.2025.105299` (Kontinen–Sandström–Virtema, *Inf. Comput.* 2025): *Set semantics for asynchronous TeamLTL: Expressivity and complexity*.
  - `10.1017/s0960129524000033` (Kontinen–Mahmood–Meier–Vollmer, *MSCS* 2024): *Parameterized complexity of weighted team definability*.
  - `10.1093/logcom/exaf045` / `2505.21149` (Durand–Kontinen–Mérian–Väänänen, *J. Logic Comput.* 2025): *The flattening operator in team-based logics*.
  - `10.1215/00294527-2024-0027` (Aloni–Anttila–Yang, *NDJFL* 2024): *State-Based Modal Logics for Free Choice*.
  - `10.4230/LIPIcs.CSL.2024.48` (Tritschler, *CSL* 2024): *Guarded Hybrid Team Logics*.
- **Direct `.tex` source scans (`tools/arxiv_fetch.py eprint --extract`):**
  - `2510.08122`: cites `10.1145/3157054`, only classifies `PLNE` (`NP`/`coNP`/`P`) — `0` `VAL(PLI)`/`coNEXP` hits.
  - `2605.21113`: cites `Hannula et al. (2018)`, classifies `succinct ENT(TPLCum)` — `0` `VAL(PLI)` hits.
  - `2505.21149`: flattening operator bib entries only — `0` `VAL(PLI)` hits.
  - `2605.31269`: finite coherence in `InqBQ` — `0` `VAL(PLI)`/`coNEXP` hits.
  - `2512.15680`: expressibility/arity-reduction formulas in propositional team logics — `0` `VAL(PLI)`/`coNEXP` hits.
  - `2409.18667`: synchronous team semantics for temporal logics (`HyperLTL`/`TeamLTL`) — `0` `VAL(PLI)`/`coNEXP` hits.

## 3. Registries, Repositories & Web Sweeps
- **DataCite (`api.datacite.org/dois`):** `1504.06135` (`0`), `3157054` (`0`), `"VAL(PLI)"` (`0`), `"independence logic" AND "coNEXPTIME"` (`0`), `"10.15488/9376"` (`1` = Lück 2020 thesis), `"propositional independence logic"` (`2`):
  - `10.48550/arxiv.1609.07398` (Yang–Väänänen, *Logics for Propositional Determinacy and Independence*).
  - **`10.5281/zenodo.25183346`** (Zixuan He, Univ. Glasgow, 2026, *Expressive power and a rectangle calculus for original propositional independence logic*, `HasVersion: 10.5281/zenodo.25183347`): **distinct** — inspected full DataCite abstract; resolves expressive-power question after Table 3 and axiomatization question in §5 of Yang–Väänänen (`1609.07398`) via a finite game & labelled rectangle calculus for entailment (no `VAL(PLI)` complexity / `coNEXPTIME^{NP}` result). Both `zenodo.org/api/records/25183346` and `25183347` return `HTTP 410 GONE`.
- **Zenodo (`zenodo.org/api/records`, explicit `AND`/quoted):** `"1504.06135"` (`200/0`), `"3157054"` (`200/1` plant FP *Thalictrum flavum L.*), `"propositional independence logic"` (`200/0`), `"independence logic" AND "validity"` (`200/0`). *(Queries `"independence logic" AND "coNEXPTIME"` and `"Hannula" AND "independence logic"` stalled/canceled after 2m; note Step-0 `pli-lit` got `8/8` Zenodo `200/0`.)*
- **GitHub `search/issues` (unquoted):** `1504.06135` (`0`), `3157054 Hannula` (`10` unrelated), `propositional independence logic validity` (`174` generic hits, top 3 unrelated), `independence logic coNEXPTIME` (`0`), `VAL PLI team semantics` (`32` generic hits, top 3 unrelated), `Hannula Kontinen Virtema Vollmer` (`0`).
- **GitHub `repo:1337isnot1337/solved-conjectures` & `LuminaBench/solved-conjectures`:** `1504.06135` (`0`), `coNEXPTIME` (`0`), `"independence logic"` (`0`), `LuminaBench independence` (`0`), `"team semantics"` (`3`: `#19`, `#20`, `#40` — all agent-team status issues on Li/Frankl, unrelated).
- **GitHub `search/repositories` (unquoted):** `1504.06135` (`0`), `propositional independence logic` (`1` unrelated `kenkinn/cain_conditionalindependence-`), `independence logic coNEXPTIME` (`0`), `team semantics validity` (`1` unrelated `VAIXLNS/VAIXLNS`), `Hannula Virtema independence` (`0`).
- **Palomar CC0 API (`data.palomar-registry.org/api/v1/results?q=...`, inspecting `entries`, global catalog `3732`):** `1504.06135`, `3157054`, `propositional independence`, `VAL PLI`, `team semantics`, `Hannula`, `coNEXPTIME` -> all `0` entries; `independence logic` -> `1` unrelated (`PALOMAR-2026-09-26-000001`, Erdős #1220).
- **HexagonMath API (`hexagonmath.org/api/v1/works?q=...`, inspecting `works`):** `1504.06135`, `propositional independence logic`, `independence logic`, `team semantics`, `VAL PLI`, `Hannula` -> all `200`, `works=0`.
- **HAL API:** `"1504.06135"`, `"propositional independence logic"`, `"independence logic" AND "coNEXPTIME"`, `"Hannula" AND "independence"` -> all `200`, `numFound=0`.
- **Figshare API:** `1504.06135` (`5` unrelated), `propositional independence logic` (`5` unrelated), `independence logic coNEXPTIME` (`0`).
- **`tools/arxiv_fetch.py query`:** `all:"independence logic" AND all:"coNEXPTIME"` (`0`), `all:"propositional independence logic" AND all:"validity"` (`0`), `all:"1504.06135"` (`0`). (`all:"team semantics" AND all:"coNEXPTIME"` -> `HTTP 429`.)
- **`search_web` & `WRS`:** `"VAL(PLI)" OR "propositional independence logic" "coNEXPTIME"`, `"World Research State" OR "WRS-P" "independence logic"`, `"Hannula" "Kontinen" "Virtema" "Vollmer" "validity" "independence logic" 2024 OR 2025 OR 2026` -> confirm `VAL(PLI)` still listed as `NEXPTIME`-hard and in `coNEXPTIME^{NP}`, zero resolution surfaced.

## 4. Disclosed Residuals
- `OA filter=cites:W2964051209` (`c=41` vs `S2 28/28` + `OCv2 25`): global `HTTP 429` cooldown until `~2026-12-22T04:40Z`.
- `CrossRef` single-DOI lookups (`3157054`, `MFCS'15`, `LMCS-15(2:4)`, `10.15488/9376`): `HTTP 429` (covered via `OA`, `DC`, `OCv2`, `S2`).
- `tools/arxiv_fetch.py query` on `team semantics AND coNEXPTIME`: `HTTP 429`.
- `Zenodo` 2 stalled queries (`"independence logic" AND "coNEXPTIME"`, `"Hannula" AND "independence logic"`, canceled; `pli-lit` got `8/8 200/0`, `DC` `0` hits). `zenodo.org/api/records/25183346` & `25183347` return `410 GONE` (full DataCite abstract inspected, distinct).
- `5` paywalled VoRs (`3157054`, `exac070`, `3471618`, `104759`, `s00153-024-00957-y`); `DBLP` Anubis PoW (never bypassed).
