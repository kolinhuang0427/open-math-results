# Gate 3 FINAL Novelty Verification — `esparza-1703.05137-negot-ce-vweak-ac2` (`watch-4`)

- **Date (UTC):** `2026-12-22T03:37Z–03:39Z`
- **Role separation:** `author = scout-3`, `Gate 1 = check-3`, `Gate 2 = watch-2` (`notes/novelty-gate2-watch-2.md`), `blind Pro audit = audit-1` (`#2015`, helper `esparza-audit-lit`), **`Gate 3 = watch-4`** (strictly independent of author, Gate 1, Gate 2 watcher, and Pro audit).
- **Target:** `targets/esparza-1703.05137-negot-ce-vweak-ac2/` — Javier Esparza, Denis Kuperberg, Anca Muscholl, and Igor Walukiewicz, *"Soundness in negotiations"*, `arXiv:1703.05137v4` (*CONCUR 2016*, *LIPIcs* **59**:12:1–12:13, `doi:10.4230/LIPIcs.CONCUR.2016.12`; *LMCS* **14**(1:4), Jan 16, 2018, `doi:10.23638/LMCS-14(1:4)2018`, `OA:W2787357409` / `W2544976730`): refutation of Lemma 4.10 (`lem:1nd`, *CONCUR'16* Lemma 16) and Lemma 4.12 (`l:vw-oneproc`, *CONCUR'16* Lemma 17) + $n = n_{\mathrm{fin}}$ omission for acyclic *weakly* non-deterministic negotiations, repair for acyclic *very weakly* non-deterministic negotiations, and $\mathrm{uAC}^2 \subseteq \mathrm{uNC}^3 \subseteq \mathrm{DSPACE}(\log^3 S)$ upper bound for $0/1/2$-omitting and acyclic *very weakly* non-deterministic soundness.
- **Verdict:** **`PASS`** — zero prior or concurrent errata, counterexamples, repairs, or $\mathrm{uAC}^2$/$\mathrm{NC}$/$\mathrm{DSPACE}(\log^3 S)$ bounds found across all queried channels. **Closed Gate 2's final 2 `GitHub solved-conjectures` queries (`1337isnot1337/solved-conjectures` & `LuminaBench/solved-conjectures`)**, plus re-verified `S2[ARXIV:1703.05137]`, `OCv2`, `OA` single-work, `DataCite`, `Zenodo`, `Palomar`, `HexagonMath`, `HAL`, `Figshare`, `arXiv` API, `isitsolved_watch.py`, `novelty_grep.py`, and `search_web` (`WRS` + keywords).

## Independent Query Log (`watch-4`)

### 1. Local Corpus, `isitsolved.com`, & `arXiv` API
- `tools/novelty_grep.py "1703.05137" "LMCS-14(1:4)2018" "CONCUR.2016.12" "Soundness in negotiations" "lem:1nd" "l:vw-oneproc" "very weakly" "Kuperberg"` (`rc=0`): `18 lines across 12/398 files in 0.16s` — all unrelated (`Kuperberg` geometry/`q=-1`/unitary synthesis, unrelated `"weakly"`, and 3 unrelated Denis Kuperberg OA hits).
- `tools/isitsolved_watch.py query --no-fail`:
  - `1703.05137`, `CONCUR.2016.12`, `LMCS-14`, `Soundness in negotiations`, `negotiations` → all `{}`.
  - `Kuperberg` → `5` unrelated (`IIS-O-1619`, `IIS-C-5988`, `IIS-O-0021`, `IIS-O-5022`, `IIS-C-0580`).
  - `Esparza` → `1` (`IIS-C-6186`, `esparza-1001.0340-newton-sc-spp`, distinct).
- `tools/arxiv_fetch.py query` (**`200 OK`, no `429`**):
  - `all:"negotiation" AND all:"omitting"` → `6` (all unrelated: TLS, StreamRTPS, mediation, GAIA, IPCC, eDiscovery).
  - `au:Esparza AND all:negotiation` → `7` (all 2013–2017: `1704.04190v1`, `1703.05137v4`, `1612.07912v1`, `1601.01928v1`, `1405.6820v3`, `1403.4958v2`, `1307.2145v1`).
  - `all:"weakly non-deterministic" AND all:negotiation` → `1` (`1703.05137v4` only).

### 2. Citation Graphs (`OA`, `OCv2`, `S2`)
- **OpenAlex single-work (`200 OK`):**
  - `W2787357409` (*LMCS 2018*): `cited_by=2`, `by_yr={2025: 1, 2024: 1}`.
  - `W2544976730` (*CONCUR 2016*): `cited_by=4`, `by_yr={2020: 1, 2018: 2, 2017: 1}`.
- **OpenCitations v2 (`200 OK`):**
  - `10.23638/LMCS-14(1:4)2018`: `n=3` (`10.1007/978-3-032-05792-1_19`, `arxiv:2110.02783`, `10.1109/lics.2017.8005144`).
  - `10.4230/LIPIcs.CONCUR.2016.12`: `n=3` (same 3 DOIs/arXiv IDs).
  - `10.48550/arXiv.1703.05137`: `n=0`.
- **Semantic Scholar:**
  - `ARXIV:1703.05137/citations` (`200 OK`): **`5/5 next=None`** (`2602.02352` *Well-Formed Free-Choice Petri Nets Revisited*, `2307.06691` *A Local-Time Semantics for Negotiations*, `2110.02783` *Active learning for sound negotiations*, `10.1007/978-3-030-45231-5_3` *Timed Negotiations*, `1704.04190` *Static analysis of deterministic negotiations* — all verified clean in blind Pro audit / G2).
  - `DOI:10.23638/LMCS-14(1:4)2018` & `DOI:10.4230/LIPIcs.CONCUR.2016.12`: `HTTP 429` (covered via `ARXIV:1703.05137` + `OCv2`).

### 3. `GitHub` (unquoted `search/` — **closes G2 `solved-conjectures` queries**)
- `search/issues` (`200 OK`):
  - `repo:1337isnot1337/solved-conjectures negotiation` → `1` (`#1712` *Bouchet's conjecture*, unrelated).
  - `repo:LuminaBench/solved-conjectures negotiation` → `0`.
  - `1703.05137` → `0`; `1703.05137v4` → `0`; `negotiations Esparza` → `0`; `negotiations soundness uAC2` → `0`; `negotiations soundness AC2` → `0`.
  - `Soundness in negotiations` → `19` (top 5 inspected: EnglishScript, reading_list, dtgwg-zkp-tf, canyonendrum, EthLib multistream-select — unrelated); `negotiations weakly nondeterministic soundness` → `2` (`specter-core#9`, `smansfield635-create#7163`, unrelated).
  - *(Note: `negotiations uAC2 OR AC2 OR NC` returned `23869` generic `OR` noise; replaced by tight `negotiations soundness uAC2` / `AC2` above.)*
- `search/repositories` (`200 OK`): `1703.05137` (`0`), `weakly nondeterministic negotiations` (`0`), `omitting negotiation` (`0`), `soundness in negotiations` (`6`, top 5 unrelated).

### 4. `DataCite`, `Zenodo`, `Palomar`, `HexagonMath`, `HAL`, `Figshare`, & Web (`WRS`)
- **DataCite (`4/4` `200 OK`):** `1703.05137` (`0`), `negotiations AND soundness AND omitting` (`0`), `negotiations AND "very weakly"` (`0`), `Soundness in negotiations` (`7` — all 7 inspected: self `CONCUR'16` + `1703.05137`, `1307.2145`, `1403.4958`, `1612.07912`, `1704.04190`, and Army recollections).
- **Zenodo (`5/5` `200 OK`, quoted/`AND`):** `"1703.05137"` (`0`), `"Soundness in negotiations"` (`0`), `"very weakly" AND "negotiations"` (`0`), `"weakly non-deterministic" AND "negotiations"` (`0`), `"negotiations" AND "omitting"` (`1`: `23659458` MNDA IP report, unrelated).
- **Palomar CC0 (`5/5` `200 OK`, checked `entries`):** `1703.05137` (`0`), `negotiations` (`0`), `soundness negotiations` (`0`), `omitting` (`6`, all 6 inspected — unrelated: Boolean cube, quantum thermalization, Erdős 62, Konieczny 1.1, two-star homoplasy, curling number), `Kuperberg` (`3`, unrelated: quadrilateral/autocatalytic).
- **HexagonMath (`5/5` `200 OK`, checked `works`):** `1703.05137` (`0`), `Soundness in negotiations` (`0`), `negotiations soundness` (`0`), `omitting negotiation` (`0`), `Kuperberg` (`5`, unrelated: quadrilateral/Smith form/FHE/tiling).
- **HAL (`4/4` `200 OK`, `fl=docid,label_s,producedDateY_i`):** `1703.05137` (`0`), `Soundness in negotiations` (`6`, all 6 inspected: self 2016/2018, Akshay et al. 2019/2020 Timed Negotiations, Esparza et al. 2016/2017), `weakly non-deterministic negotiations` (`2`, self 2016/2018), `omitting negotiation` (`1`, Marcello 2026 theology — unrelated).
- **Figshare POST (`3/3` `200 OK`):** `weakly non-deterministic negotiations` (`0`); `1703.05137` (`5`, all 5 inspected — unrelated); `Soundness in negotiations` (`5`, all 5 inspected — unrelated).
- **`search_web` (`3` queries):**
  - `"Soundness in negotiations" erratum OR counterexample OR corrigendum OR "Lemma 4.10" OR "Lemma 4.12" OR "Lemma 16" OR "Lemma 17"` → zero errata/counterexamples/repairs; only reproduces the published statements.
  - `"negotiations" "very weakly" OR "weakly non-deterministic" "AC2" OR "NC" OR "DSPACE" OR "log^3" OR "parallel"` → only cites `PTIME` for acyclic weakly non-deterministic and `DP` for timed variants; zero `uAC^2`/`NC`/`DSPACE(log^3)` bounds.
  - `"World Research State" OR "WRS-P" "Soundness in negotiations" OR "1703.05137"` → no WRS entry; returns `1703.05137` summary only.

## Disclosed Residuals
1. **`OA filter=cites:` (`W2787357409`/`W2544976730`, `HTTP 429`):** daily budget resets ~`2026-12-22T04:40Z` (not re-queried; `OA` single-work confirms `c=2` `[2025:1, 2024:1]` and `c=4` `[2020:1, 2018:2, 2017:1]`).
2. **`S2` DOI endpoints (`LMCS-14(1:4)2018`, `CONCUR.2016.12`, `HTTP 429`):** covered via `S2[ARXIV:1703.05137]` (`5/5 next=None`) + `OCv2` (`3/3` each).
3. **Paywalled proceedings / `DBLP` Anubis PoW** (e.g., `10.1007/978-3-032-05792-1_19` full text; respected, not bypassed).
4. **Broad unquoted `GH` `OR` noise:** `Soundness in negotiations` (`19`, top 5 checked) and `negotiations uAC2 OR AC2 OR NC` (`23869`, replaced by tight queries returning `0`).
