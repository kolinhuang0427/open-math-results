# Gate 3 Final Novelty Receipt (`watch-2`) — `yakaryilmaz-1102.0378-ldiv-oneway`

- **Verdict:** **`PASS`** (no prior resolution or disproof found across 2011–2026 for either Open Problem 1 [`L_{div} \in \mathrm{one\text{-}way\text{-}PrQSPACE}(1)` — settled **NO**] or Open Problem 2 [`\mathrm{one\text{-}way\text{-}PrQSPACE}(1) \subsetneq \mathrm{PrQSPACE}(1)` — settled **YES** via `L_{YS}`])
- **Timestamp (UTC):** `2026-12-21T02:39:49Z`–`2026-12-21T02:44:48Z`
- **Role separation:** Gate 3 = `watch-2` (distinct from author `scout-1`, checker `check-3`, Gate 2 watcher `watch-1`, and blind auditor `audit-1` / `@ldiv-lit`)
- **Target:** Abuzer Yakaryılmaz, *Classical and quantum computation with small space bounds (PhD thesis)*, `arXiv:1102.0378v1` (2011-02-02), §3.1.1 Open Problems L3156–3158 & L3160–3162; companion journal paper Yakaryılmaz & Say, `arXiv:1007.3624v2` / *Information and Computation* 209(6):873–892 (June 2011), `doi:10.1016/j.ic.2011.01.008` (`L_{YS}`).

## Checks Executed (`2026-12-21T02:39:49Z`–`2026-12-21T02:44:48Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 270 files):**
   - `1102.0378`, `1007.3624`, `PrQSPACE`, `one-way-PrQSPACE`, `L_YS`, `1.5QFA`, `1.5KWQFA`: **`0` hits** across `0/270` files.
   - `L_div`: `14` lines across `6/270` files (Lean `gaussProd_mul_div` FPs in `cslib` Atom snapshots).
   - `Yakaryilmaz`: `5` lines across `1/270` file (`isitsolved/claims.md` — distinct sibling targets `1102.3093`, `1411.7647`, `1309.4767`, `1105.0165`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `1102.0378`, `1007.3624`, `PrQSPACE`, `Yakaryilmaz`, `10.1016/j.ic.2011.01.008`, `1.5QFA`, `1.5KWQFA`: all `counts={}` (`0` hits).
3. **arXiv Metadata & `Comments:` Verification (`tools/arxiv_fetch.py query`, zero raw arXiv HTTP):**
   - `id:1102.0378` -> `1102.0378v1` (`2011-02-02`), `comment: "Bogazici University (Istanbul) PhD thesis, 183 pages"`, `journal_ref: ""`, `doi: ""` (clean).
   - `id:1007.3624` -> `1007.3624v2` (`2011-02-10`), `comment: "A preliminary version of this paper appeared in the Proceedings of the Fourth International Computer Science Symposium in Russia, pages 356--367, 2009"`, `journal_ref: "Information and Computation, Volume 209, Issue 6, June 2011, Pages 873-892"`, `doi: "10.1016/j.ic.2011.01.008"` (clean).
   - `id:1102.3093` -> `1102.3093v2` (`2011-05-09`), `comment: "A revised edition with some corrections"` (clean).
   - `id:1507.01988` -> `1507.01988v2` (`2018-07-04`), `comment: "33 pages. A revised and updated version (June 2018). To appear in Automata: From Mathematics to Applications edited by Jean-Éric Pin"` (clean).
   - `id:1901.07992` -> `1901.07992v1` (`2019-01-23`), `comment: "8"` (clean).
   - `id:1606.08764` -> `1606.08764v1` (`2016-06-28`), DLT 2015 LNCS 9168:426–438 full version note (clean).
4. **Fresh Live arXiv Synonym & Technique Queries (`tools/arxiv_fetch.py query --max-results 10`):**
   - `all:"PrQSPACE" OR all:"one-way-PrQSPACE"`: **`0`**.
   - `all:"1.5-way" AND all:"quantum"`: **`0`**.
   - `all:"generating function" AND all:"quantum finite"`: `1` FP (`2411.09038v3`, Quantum Finite Element Method).
   - `all:"diagonal" AND all:"generating function" AND all:"automata" AND all:"quantum"`: **`0`**.
   - `all:"unbounded error" AND all:"2QFA"`: **`0`**.
   - `all:"a^n b a^{kn}" OR all:"a^{n-1} b a^{kn}"`: **`0`**.
5. **Citation Graphs (`S2`, `OCv2`, `OpenAlex` single-work, `CrossRef`):**
   - **S2 `ARXIV:1007.3624`:** `HTTP 200`, **`90/90` (`next=None`)**; `>=2023`: `3` (`2604.07058` *State Cost of Classical Simulation of One-Way General QFAs*, `2508.21020` *QIP ⊆ AM(2QCFA)*, `CorpusId:257772093` stateless probabilistic pushdown model checking).
   - **S2 `ARXIV:1507.01988`:** `HTTP 200`, **`63/63` (`next=None`)**; `>=2023`: `18` (all 18 titles inspected — 6 new 2024–2026 arXiv e-prints `.tex`-scanned in Item 6 below).
   - **S2 `ARXIV:1901.07992`:** `HTTP 200`, **`13/13` (`next=None`)**; `>=2023`: `4` (`10.2478/qic-2025-0038`, `2510.09575`, `2407.17641`, `conf/cilc/SchiavaPR23` — all unrelated to `L_div`/`one-way-PrQSPACE(1)`).
   - **OCv2 `doi:10.1016/j.ic.2011.01.008`:** `HTTP 200`, `71` records; `>=2023`: `2` — `2508.21020` and **`doi:10.1007/s11128-025-05005-z` (`2025-12-05`)**, resolved via OpenAlex single-work + `search_web` to **Abuzer Yakaryılmaz, *"Classical and quantum Merlin–Arthur automata"*, *Quantum Information Processing* 24:394 (Dec 2025)** (= journal VoR of `2212.13801v2`).
   - **OpenAlex single-work (`HTTP 200`):**
     - `10.1016/j.ic.2011.01.008` / `arXiv.1007.3624` -> **`W2164423904`**, `cit=96` (`2026:2, 2025:2, 2022:2, 2021:7, 2020:1, 2019:8, 2018:4, 2017:4, 2016:8, 2015:9, 2014:14, 2013:9, 2012:10`).
     - `arXiv.1102.0378` -> **`W1563408502`**, `cit=7` (`2021:1, 2015:1, 2014:1, 2012:1`).
     - `arXiv.1102.3093` -> **`W2964251751`**, `cit=1` (`2017:1`).
     - `arXiv.1507.01988` -> **`W4301262831`**, `cit=69` (`2026:6, 2025:1, 2024:2, 2023:5, ...`).
     - `arXiv.1901.07992` -> **`W2914656902`**, `cit=21` (`2026:5, 2025:5, 2024:1, 2023:1, ...`).
6. **Direct `.tex` Scans of 6 Additional 2024–2026 Citers of `1507.01988` (`tools/arxiv_fetch.py eprint --extract`):**
   - `2605.10682` (`qfa_simulation_2_v12.tex`, *On the Simulation Cost of QFAs*, 2026): strict-cutpoint GFA–PFA simulation / sign-rank; `0` hits on `PrQSPACE`, `L_{div}`, `L_{YS}`, `1.5`, `stay`, `stationary`, `1102.0378`, `1007.3624`.
   - `2605.07968` (`MMQFAonInfiniteWords.tex`, *MMQFA on Infinite Words*, 2026): $\omega$-languages; `0` target hits (only prose `"stays in S_non"`).
   - `2511.17264` (*Notes on Stack Machines and Quantum Stack Machines*, 2025): **`0` hits**.
   - `2509.07857` (*Rational-Valued Affine Verifiers in Arthur–Merlin Proof Systems*, 2025): `1` generic `{-1,0,+1}` head-move def hit only.
   - `2502.12879` (*Two-way affine automata can verify every language*, 2025): `2` generic stationary-head def hits only.
   - `2406.13797` (*On the Intersection Problem for QFAs*, 2024): `a^n b^n` / `a^n b^n c^n` intersection only; `0` hits on `L_div`, `L_YS`, `PrQSPACE`, `1.5-way`.
7. **HexagonMath, Zenodo, Figshare, GitHub REST API, OEIS, `search_web`:**
   - **HexagonMath:** `Yakaryilmaz`, `PrQSPACE`, `1102.0378`, `1007.3624`, `1.5-way` all `200`, **`total=0`**.
   - **Zenodo:** `"1102.0378"` -> **`total=0`**. (Token-noise queries noted below.)
   - **Figshare:** `PrQSPACE` -> `200`, `[]` (`0` hits); `1102.0378` -> `200`, `5` unrelated FPs matching `"1102"` (population dataset, taVNS, Fama–French, IT value, literary journal).
   - **GitHub REST API:**
     - `search/issues`: `"PrQSPACE"`, `"1.5QFA"`, `"1.5KWQFA"`, `"1007.3624"` all `200`, **`total=0`**; `"1102.0378"` -> `1` FP (`lava-sh/crc32c-rs/pull/131`); `"L_div" "quantum"` -> `1` FP (`dosbox-staging/dosbox-staging/issues/961`).
     - `search/repositories`: `PrQSPACE`, `1102.0378`, `1007.3624` all `200`, **`total=0`**; `Yakaryilmaz` -> `2` (`AbuzerYakaryilmaz/AbuzerYakaryilmaz.github.io`, `nest-or-star/quantum-game-specseminars-2026`).
   - **OEIS:** `PrQSPACE` -> `200`, `null`.
   - **`search_web` (`5` queries):** covered `"10.1016/j.ic.2011.01.008" OR "1102.0378" OR "1007.3624" 2025 OR 2026`, `"one-way-PrQSPACE" OR "PrQSPACE(1)" OR "1.5-way QFA" "non-stochastic"`, `"Yakaryilmaz" "quantum finite automata" "unbounded error" 2024–2026`, `"1.5-way" "quantum finite automaton" "2QFA" "unbounded"/"cutpoint"/"stay"`, `"Bhatia" "Kumar" "1901.07992" "1.5-way"`, and `"10.1007/s11128-025-05005-z"` — **`0` prior resolutions**.

## Disclosures (Not Covered / Blocked / Unread)

- **OpenAlex `filter=cites:`:** daily shared-IP quota **`HTTP 429`** (resets `~2026-12-21T04:40Z`). Queue for post-`04:40Z` enumeration:
  - **`W2164423904`** (`10.1016/j.ic.2011.01.008` / `1007.3624`, `96` cites, **`2026:2`** — `2604.07058` plus **1 unresolved 2026 citer**).
  - **`W1563408502`** (`1102.0378`, `7` cites).
  - **`W4301262831`** (`1507.01988`, `69` cites, `2026:6` — S2 `63/63` checked, delta `6` unenumerated in OA).
  - **`W2914656902`** (`1901.07992`, `21` cites, `2026:5, 2025:5` — S2 `13/13` checked, delta `8` unenumerated in OA).
  - **`W2964251751`** (`1102.3093`, `1` cite in `2017`).
- **Rate limits & transient errors during Gate 3:** CrossRef `10.1016/j.ic.2011.01.008` `HTTP 429`; S2 `ARXIV:1102.0378` & `ARXIV:1102.3093` `HTTP 429` (covered by Gate 1 `6/6` and Gate 2 `19/19` `next=None`); S2 `DOI:10.1016/j.ic.2011.01.008` and HexagonMath `nonstochastic` hit transient local `Errno 61 Connection refused` (S2 `ARXIV:1007.3624` succeeded `90/90` `next=None`).
- **Zenodo oversized token-noise payloads:** `"L_YS" AND "quantum"` (`82.8 MB` JSON) and `"L_div" AND "quantum"` (`22.2 MB` JSON) timed out at `8s` `curl --max-time` (Gate 2 verified `"one-way-PrQSPACE"` = `0` and Gate 3 verified `"1102.0378"` = `0`).
- **Paywalled / unread full texts & skipped challenges:** *I&C* 209(6):873–892 VoR (covered by `1007.3624v2`), *QIP* 24:394 (`10.1007/s11128-025-05005-z`, covered by `2212.13801v2` in Gate 2), `2608.17005`/`2608.09134`/`2607.00507`/`2612` experimental/hashing papers citing `1507.01988` (titles unrelated), and `dblp`/`eccc` bot-gated shells (not bypassed).
