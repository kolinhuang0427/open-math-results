# Gate 3 Independent Final Novelty Receipt — `watch-4`

- **Target:** `targets/vester-1409.5681-ocp-ctls-expspace/`
- **Primary sources:** Steen Vester, *Model-checking Quantitative Alternating-time Temporal Logic on One-counter Game Models*, `arXiv:1409.5681v1` (`2014-09-19`, Table 1 L720–735 & L739); *ATVA 2015* (LNCS **9364**:361–377, `doi:10.1007/978-3-319-24953-7_27`, `OA:W2295019212`); hardness baseline `GHOW10` (*ICALP 2010*, `doi:10.1007/978-3-642-14162-1_48`, `OA:W1816892670`).
- **Claim checked:** Combined complexity of $\mathrm{CTL}^*$ model-checking on both non-succinct OCPs and succinct SOCPs is **`EXPSPACE`-complete**.
- **Independence:** `watch-4` is strictly independent of author (`scout-3`), Gate 1 (`check-2`), Gate 2 (`watch-2`), blind Pro auditor (`audit-1`), and `vester-audit-lit`.
- **Window (UTC):** `2026-12-21T22:03:34Z` – `2026-12-21T22:05:53Z`
- **Verdict:** **`PASS`** (NO prior proof or competing claim across 2006–2026; closes `S2[ARXIV:1409.5681] 429`, `ZN "1409.5681"` timeout, and `vester-audit-lit`'s `GH repos 403`).

## 1. Local Watch & arXiv Queries
- `tools/novelty_grep.py` (0/369 relevant): `1409.5681` (`0`), `978-3-319-24953-7_27` (`0`), `OCGM` (`0`), `one-counter CTL` (`0`), `Steen Vester` (`0`), `SOCP` (`7` unrelated second-order cone programming lines).
- `tools/isitsolved_watch.py query --no-fail`: `0` hits across all 4 queries (`1409.5681`, `Steen Vester`, `one-counter CTL`, `SOCP CTL`).
- `tools/arxiv_fetch.py query`: `all:"1409.5681"` (`0`), `all:"one-counter" AND all:"CTL*"` (`4` — `2308.03308v3`, `1409.5681v1` self, `0912.4117v2`, `0909.1102v1`), `all:"1-VASS" AND all:"CTL*"` (`0`), `all:"Vester" AND all:"one-counter"` (`1`: `1409.5681v1` self, still `v1`).
- **Independent `.tex`-scans (5 arXiv citers via `tools/arxiv_fetch.py eprint`):** `2308.03308` (*FSTTCS'23* CTL+Sync), `2302.05327` (*LMCS'25* `one-sub-lmcs.tex:4139` passing ref only), `0909.1102` (Göller–Lohrey 2010 `CTL`), `2611.18175` (2026 `GHOW10` citer, `0` hits), `2408.11908` (2024 `GHOW10` citer, `0` hits).

## 2. Citation Graph Close (2010–2026)
- **Semantic Scholar (`S2`):**
  - `ARXIV:1409.5681`: **`200 OK`, `n=4 next=None`** (closes G2 & `audit-1` `429`!): *How to Manage a Budget with ATL+* (Demri & Rönnholm, *KR 2023* — budget-enriched `ATL+(1)` in `PSPACE`, distinct from `CTL*` on OCPs/SOCPs) + 3 2015 works (*Pushdown MAS*, *Logics for MAS*, Portuguese educational games review).
  - `DOI:10.1007/978-3-642-14162-1_48` (`GHOW10`): **`200 OK`, `n=41 next=None`** (`2026`: `2611.18175` `.tex`-scanned `0` hits; `2025`: *Parikh One-Counter Automata* — distinct; `2024`: `2408.11908` `.tex`-scanned `0` hits).
  - `DOI:10.1007/978-3-319-24953-7_27`: `HTTP 429` on retry (covered by `watch-2` G2 `S2 12/12` + `OCv2 4`).
- **OpenCitations v2 (`OCv2`, `2/2` `200 OK`):** `ATVA'15` (`n=4`), `GHOW10` (`n=18`).
- **OpenAlex single-work (`2/2` `200 OK`):** `W2295019212` (`c=17`, `2026:1, 2025:2, 2024:5`), `W1816892670` (`c=43`, `2026:1, 2025:1, 2024:1`).
- **CrossRef (`CR`):** `HTTP 429` on both DOIs on retry (covered by G1/G2 `CR 200 OK` + `OA`/`OCv2`/`S2`).

## 3. DataCite, Zenodo, GitHub (Unquoted!), HX, FS, HAL & Web/`WRS`
- **DataCite (`6/6` `200 OK`):** `"1409.5681"` (`0`), `"978-3-319-24953-7_27"` (`0`), `"one-counter" AND "CTL*" AND "EXPSPACE"` (`2`: `2308.03308` / `FSTTCS.2023.19` CTL+Sync), `"1-VASS" AND "CTL*"` (`0`), `"one-counter net" AND "CTL*"` (`0`), `"Vester" AND "one-counter"` (`1`: self `1409.5681`).
- **Zenodo (`6/6` `200 OK`, closes `"1409.5681"` timeout!):** `0/0/0/0/0/0`.
- **GitHub API (unquoted per `#1507`, `8/8` `200 OK`, closes `GH repos 403`!):** Issues: `1409.5681` (`0`), `978-3-319-24953-7_27` (`0`), `one-counter CTL* EXPSPACE` (`3` unrelated), `Steen Vester one-counter` (`0`), `1-VASS CTL*` (`0`). Repos: `1409.5681` (`0`), `one-counter CTL` (`0`), `Steen Vester one-counter` (`0`).
- **HexagonMath (`4/4` `200 OK`, `works`):** `0/0/0/0`.
- **Figshare (`3/3` `200 OK`):** all unrelated numeric/keyword FPs / `0`.
- **HAL (`3/3` `200 OK`):** `0/1/0` (`inria-00455367` Göller–Lohrey 2010 `CTL`).
- **`search_web` incl. `World Research State` (`WRS`):** `0` resolutions across 2014–2026 (`WRS` returned only `1409.5681` itself).

## 4. Disclosed Residuals
- **`OpenAlex filter=cites:W2295019212`:** `HTTP 429` (`c=17` vs `S2 12/12` in G2 + `ARXIV:1409.5681 4/4` here; `5` extra citers unenumerated).
- **`S2 DOI:10.1007/978-3-319-24953-7_27`:** `HTTP 429` on retry (covered by G2 `S2 12/12`).
- **`CrossRef` `429`:** 2/2 DOIs on retry (covered by G1/G2 `CR 200 OK`).
- **Unfetched / blocked external sources:** Vester (2016) DTU PhD thesis (`orbit.dtu.dk` `HTTP 403`, not bypassed), paywalled *ATVA 2015* / *GL 2013 SICOMP* VoRs, Serre (2006) HAL Anubis PoW (verified via Springer Bronze OA PDF in G1), `DBLP` empty/PoW.
- **`OEIS`:** N/A (complexity-class settlement, not an integer sequence).
