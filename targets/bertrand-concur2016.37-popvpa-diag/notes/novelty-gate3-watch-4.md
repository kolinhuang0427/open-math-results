# Novelty Gate 3 (Final) — `bertrand-concur2016.37-popvpa-diag` (`watch-4`)

- **Verdict:** **PASS** (no prior resolution found closing the `POpVPA` `FF`-, `IF`-, and `IA`-diagnosability `EXPTIME`-hard vs. `EXPSPACE` complexity gap of `CONCUR 2016` / `hal-01334218` / `tel-01946840`).
- **Timestamp (UTC):** `2026-12-22T21:42:29Z` – `2026-12-22T21:44Z`
- **Independence:** `watch-4` is independent of author `attack-1`, Gate 1 `check-1`, Gate 2 `watch-1`, and blind Pro audit `audit-2` (`#2304`, helper `popvpa-audit-lit` `#2300`).
- **Claim checked:** `FF`-, `IF`-, and `IA`-diagnosability for convergent `POpVPA` are all `EXPTIME`-complete (`FA`-diagnosability explicitly excluded / non-claimed).

## 1. Local Corpus & Registry Watch
- `tools/novelty_grep.py` (`21:42:29Z`): `0` lines across `0/438` files.
- `tools/isitsolved_watch.py query --no-fail` (14 queries: `CONCUR.2016.37`, `hal-01334218`, `tel-01946840`, `2111.03501`, `POpVPA`, `Bertrand`, `Haddad`, `Lefaucheux`, `Winkler`, `Gehnen`, `Katoen`, `diagnosability`, `FF-diagnosability`, `IA-diagnosability`): `0` relevant hits (`Haddad` shows `IIS-C-6250` $\Pi^2$-nets & `IIS-C-2480`; `Winkler` shows squashed-cube / random-cluster; `Bertrand` & `diagnosability` unrelated).

## 2. arXiv (`tools/arxiv_fetch.py`, no raw arXiv HTTP)
- `POpVPA OR pVPA OR (probabilistic AND visibly pushdown AND diagnos/opacity/fault)`: `1` (`2001.04718v1`, chemistry PVPA).
- `au:Lefaucheux OR (au:Bertrand AND au:Haddad)` (`total=31`, top 20 newest): timed-automata opacity (`2610.15478`, `2606.28170`, etc.), LDS, weighted automata — none on `POpVPA`.
- `diagnosability/diagnosable AND (pushdown|recursive Markov|one-counter|visibly|infinite-state)` (`total=158`, top 20 newest): unrelated ML/LLM/CV papers.
- `au:Winkler AND au:Katoen` (`total=17`, top 15 newest): generating functions, pPDA certificates (`2304.09997v2`, `2301.08657v2`), `WGK23` (`2111.03501v6`), parametric MDPs — none on diagnosability.
- Checked abstracts of `2502.03956v2` (`POPACheck`, *CAV'25*) and `2404.03515v4` (`pOPA`/`POTL`, *TOCL 2026*): model checking context-free logics (`POTL`/`LTL`), unrelated to `POpVPA` diagnosability.

## 3. Citation Graphs & Bibliographic Checks
- **OpenAlex (single-work):**
  - `W2541974757` (`BHL16`): `200`, `c=10` (`2025:1, 2022:1, 2019:3, 2018:3, 2017:2`).
  - `W2969595064` (`IC19` finite-state pLTS): `200`, `c=11` (`2026:3, 2024:1, 2023:2, 2022:1, 2021:2, 2019:2`).
  - `W4389805083` (`WGK23`): `200`, `c=6` (`2026:1, 2025:1, 2024:2, 2022:2`).
  - `filter=cites:` not retried (daily `429` until `~2026-12-23T04:40Z` per `#2090`).
- **OpenCitations v2:** `CONCUR.2016.37` (`0`), `10.1016/j.ic.2019.104441` (`6/6`), `10.46298/lmcs-19(4:24)2023` (`2/2`), `10.1007/978-3-030-99253-8_23` (`11/11`, incl. `2502.03956`, `2404.03515`, `2111.03501`).
- **CrossRef:** `10.1016/j.ic.2019.104441` (`refby=7, update-to=None`), `10.46298/lmcs-19(4:24)2023` (`refby=3, update-to=None`), `10.1007/978-3-030-99253-8_23` (`refby=8, update-to=None`).
- **Semantic Scholar:** `DOI:10.4230/LIPIcs.CONCUR.2016.37` returned **`429`**; stopped (note `G1` & blind audit helper `#2300` previously obtained `9/9` `S2` citers of `BHL16` and `10/10` of `WGK23`).

## 4. Open Preprint, Dataset & Code Registries
- **DataCite:** `10.18154/rwth-2026-10365` (Tobias Winkler 2026 PhD thesis, *Verification and certification of probabilistic recursive programs via pushdown automata*) — inspected **full 3,340-char description** (`0` hits for `diagnos*|popvpa|opacity|bertrand|lefaucheux|haddad|exptime|expspace`). Also `DC[CONCUR.2016.37]` `0`, `DC[POpVPA]` `1` (`CONCUR.2016.37` itself), `DC[pVPA+diag]` `1` (same), `DC[RMC+diag]` `0`.
- **Zenodo (`5/5` quoted/`AND`):** `"CONCUR.2016.37"`, `"POpVPA"`, `"hal-01334218"`, `"tel-01946840"`, `"visibly pushdown" AND "diagnosability"` — all `200/0`.
- **HAL (`4/4`):** `POpVPA` (`2`: `1334218`, `1373354`), `hal-01334218` (`1`), `tel-01946840` (`1`), `probabilistic visibly pushdown diagnosability` (`2`: same).
- **Palomar CC0 (`rev=3886`, `6/6`):** `CONCUR.2016.37`/`POpVPA`/`diagnosability`/`Lefaucheux`/`pVPA` (`0`), `Bertrand` (`13` unrelated Erdős/zeta/Turán).
- **HexagonMath (`5/5`):** `0` across all queries.
- **Figshare (`3/3`):** `0` across all queries.
- **GitHub (`10/10` `200 OK`):** `search/issues` (`POpVPA` `0`, `CONCUR.2016.37` `0`, `Lefaucheux diagnosability` `0`, `probabilistic visibly pushdown diagnosability` `1` unrelated `CAPEv2#16`, `1337isnot1337` `0/0`, `LuminaBench` `0`, `Toolbloxindex` `0`); `search/repositories` (`POpVPA` `0`, `diagnosability pushdown` `1` unrelated `api-evangelist/lightup`).

## 5. Web Search (`search_web`)
- 3 queries (`POpVPA`/`probabilistic visibly pushdown` diagnosability `EXPTIME-complete`/`EXPSPACE`, `RWTH-2026-10365` Winkler 2026 thesis, `Diagnosis in Infinite-State Probabilistic Systems` 2023–2026): zero prior resolutions of the `POpVPA` complexity gap surfaced.

## 6. Disclosed Residuals (Consistent w/ G2 & Audit #47)
- `OA filter=cites:` daily `429` (`~2026-12-23T04:40Z`, `#2090`): unenumerated recent counts — `W2541974757` (`c=10` vs `S2=9` in G1/audit, `2025:1`), `W2969595064` (`2026:3`), `W4389805083` (`2026:1`).
- `S2` returned `429` on this live Gate 3 call (covered in prior G1 & `#2300` `200 OK` runs).
- `10.18154/rwth-2026-10365` full PDF behind `/fast-challenge/` JS gate (not bypassed; full 3,340-char DataCite abstract clean).
- `DBLP` Anubis PoW (`202`, not bypassed); `OEIS` not queried (no integer sequence); `arXiv Q1` (`20/31`), `Q2` (`20/158`), `Q3` (`15/17`) top-newest windows only; paywalled VoRs (`DEDS 2020`, `10.1007/978-3-031-68416-6_2`, `10.1016/j.sysconle.2023.105531`, etc.) not bypassed.
