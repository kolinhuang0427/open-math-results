# Gate 2 Novelty Check — `watch-4`

- **Target:** `targets/cseh-1412.0271-minbp-2-infty/` (`arXiv:1412.0271v6`, *Discrete Optimization* **20** (2016), 62–89, `doi:10.1016/j.disopt.2016.03.002`; *SAGT 2015*, *LNCS*, pp. 15–26, `doi:10.1007/978-3-662-48433-3_2`; `doi:10.14279/DEPOSITONCE-5076`)
- **Claim checked:** Disproof (assuming `P ≠ NP`) of Conjecture `co:2_infty` (`restricted_edges_full.tex` L1013–1018 & L1396): `MIN BP SM FORBIDDEN DEC` (`Q = ∅`, strict incomplete lists, woman list length `≤ 2`, optional `|U| = |W|` and `(2, 5)` via `(2,2)-E3-SAT`) is **`NP`-complete** (hence `MIN BP SM RESTRICTED` is `NP`-hard).
- **Timestamp:** `2026-12-22T01:11:33Z` – `2026-12-22T01:12:55Z`
- **Role independence:** `watch-4` ≠ author (`scout-5`) and ≠ Gate 1 checker (`check-1`, `#1889` Gate 1 `PASS`).
- **Verdict:** **`PASS`** — zero prior disproof/NP-completeness proof for `co:2_infty` found across all queried databases, registries, `S2[DEPOSITONCE-5076]` (`5/5`), `Palomar` (`6+8` inspected), `GH` (inspected `We-Solve/research#903`, distinct), `ZN 4/4`, `HX 5/5`, `HAL 3/3`, `FS 3/3`, `DC 5/5`, and 3 citing arXiv `.tex` sources (`2204.10040`, `2005.08150`, `1907.10458`). Disclosed residuals below for Pro audit / Gate 3.

## 1. Local & Tracker Checks
- `.venv/bin/python tools/novelty_grep.py`: `"1412.0271"`, `"co:2_infty"`, `"disopt.2016.03.002"`, `"MIN BP SM"`, `"DEPOSITONCE-5076"`, `"Cseh"`, `"Manlove"` -> `0 lines across 0/388 files`.
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail`: `"1412.0271"`, `"DEPOSITONCE-5076"`, `"Cseh"`, `"Manlove"`, `"stable marriage forbidden"` -> `counts={}`; `"MIN BP SM"` (`open=1, report=3`), `"blocking pairs forbidden"` (`program=1, report=38`) -> top hits all unrelated.

## 2. Registries & Repositories (**ALL `200 OK`!**)
- **DataCite (`api.datacite.org/dois`):** `1412.0271` (`0`), `"10.14279/DEPOSITONCE-5076"` (`1` = Cseh 2016 TU Berlin thesis, `https://depositonce.tu-berlin.de/handle/11303/5401`), `"10.1016/j.disopt.2016.03.002"` (`0`), `"restricted edges" AND "stable marriage"` (`4`: `depositonce-7059` postprint, `depositonce-5076` thesis, `1412.0271`), `"blocking pairs" AND "forbidden edges"` (`0`).
- **Zenodo (`zenodo.org/api/records`, explicit `AND`/quoted):** `"1412.0271"` (`0`), `"stable marriage" AND "restricted edges"` (`0`), `"blocking pairs" AND "forbidden"` (`0`), `"Cseh" AND "Manlove"` (`1`: `24649932` *Justified-envy-free partitions*, distinct).
- **Palomar CC0 API (`data.palomar-registry.org/api/v1/results?q=...`, inspecting `entries`):** `1412.0271`, `blocking pairs`, `Cseh`, `Manlove`, `MIN BP` -> all `0` entries; `stable marriage` (`6`: random stable matchings, max/min expected proposals, Lennon–Pittel, max 48 for 6x6, order-6 poset — all distinct); `restricted edges` (`8`: hypergraph bipartitions, online hypergraph matching, strong edge coloring, marked matchings, list chromatic, planar separator, 3SUM/APSP, FKS — all distinct).
- **GitHub `search/issues` (unquoted):** `1412.0271` (`0`), `stable marriage restricted edges` (`86`, top 3 unrelated), `MIN BP SM forbidden` (`320`, top 3 unrelated), `Cseh Manlove blocking pairs` (`5`, top 3: `atlas-lean#57683`/`#2556` SRT ties, and **`We-Solve/research#903`** — directly fetched `[200]`: `ECON-C78-116`, $(a,b)$-supermatch existence, distinct), `stable marriage blocking pairs list length 2` (generic word noise).
- **GitHub `repo:1337isnot1337/solved-conjectures` & `LuminaBench/solved-conjectures`:** `stable marriage` -> `0` in both.
- **GitHub `search/repositories` (unquoted):** `1412.0271`, `stable marriage restricted edges`, `Cseh Manlove` -> all `0`.
- **HexagonMath (`works`):** `1412.0271`, `blocking pairs`, `restricted edges` -> `0`; `stable marriage` (`2`: `2612.05286` at most 4 stable partners, `2612.00383` 420 stable matchings — distinct); `Cseh` (`1`: `2612.00098` size 7 no weakly stable matching for 3... — distinct).
- **HAL API:** `"1412.0271"`, `"stable marriage" AND "restricted edges"`, `"MIN BP SM"` -> all `0`.
- **Figshare API:** `1412.0271` (`5` unrelated), `stable marriage restricted edges` (`0`), `blocking pairs forbidden edges` (`1` unrelated *N-Globe Model*).
- **`search_web` & `WRS`:** `"MIN BP SM" OR "minimum blocking pairs" "forbidden edges" "at most 2"`, `"World Research State" OR "WRS-P" "stable marriage" "restricted edges" OR "1412.0271"` -> zero disproof surfaced.

## 3. Citation Graphs & `.tex` Source Scans
- **OpenAlex Single-Work (`200` on all 6):** `doi:10.1016/j.disopt.2016.03.002` (`W2509758454`, `c=33`, `2026:2, 2025:1, 2024:4`), `doi:10.1007/978-3-662-48433-3_2` (`W2159293216`, `c=2`), `doi:10.14279/DEPOSITONCE-5076` (`W2339633154`, `c=6`), `doi:10.1007/978-3-030-92681-6_37` (`W4206651844`, `c=0`), `doi:10.1016/j.jcss.2024.103579` (`W4401947271`, `c=4`), `doi:10.1016/j.geb.2026.02.006` (`W4288289205`, `c=5`).
- **Semantic Scholar (`/citations`):** `DOI:10.14279/DEPOSITONCE-5076` -> **`200 OK`, `5/5 next=None`** (2 post-2020 citers, both wireless mMIMO aircraft pairing). *(Disclosed `429` on `DOI:10.1016/j.disopt.2016.03.002`, `ARXIV:1412.0271`, `DOI:10.1007/978-3-662-48433-3_2`; note `scout-5` obtained `S2[1412.0271] 32/32` and `OCv2 24/24` in `TARGET.md`.)*
- **Direct `.tex` source scans (`tools/arxiv_fetch.py eprint --extract`):**
  - `2204.10040` (Boehmer–Heeger, *JCSS* 2024/2025): adapting stable matchings to forced/forbidden pairs — distinct.
  - `2005.08150` (Gupta–Jain–Roy–Saurabh–Zehavi, *FSTTCS* 2020): `ASM` / `max size min bp SMI`, cites `BMM10j` & `CM16` bib only — distinct.
  - `1907.10458` (Cseh–Heeger, *Discrete Opt.* 2020): *existence* of stable matchings with ties and restricted edges — distinct.

## 4. Disclosed Residuals (for Pro Audit / Gate 3)
- **`OA filter=cites:W2509758454` (`c=33` vs `S2 32/32` + `OCv2 24/24`):** global `HTTP 429` cooldown until `~2026-12-22T04:40Z`.
- **`S2` (`HTTP 429`):** `DOI:10.1016/j.disopt.2016.03.002`, `ARXIV:1412.0271`, `DOI:10.1007/978-3-662-48433-3_2` (already `32/32` in `TARGET.md`; retry at Gate 3).
- **`10.14279/DEPOSITONCE-5076` (Cseh 2016 thesis) & `depositonce-7059` (postprint):** TU Berlin DepositOnce HTML is a DSpace 7+ Angular SPA (no raw `.pdf` href in HTML; note thesis year is 2016, same as `1412.0271v6`).
- **Paywalled VoRs:** `DO'16`, `LNCS` Wen–Guo 2021 (`10.1007/978-3-030-92681-6_37`, `OA c=0`, free edges/few blocking pairs), `JCSS'24/25`, `GEB'26` (`10.1016/j.geb.2026.02.006`, evolving preferences); `DBLP` Anubis PoW.
