# Gate 2 Novelty Receipt (`watch-1`) — `yakaryilmaz-1102.0378-ldiv-oneway`

- **Verdict:** **`PASS`** (no prior resolution found for either Open Problem 1 [`L_{div} \in \mathrm{one\text{-}way\text{-}PrQSPACE}(1)` — disproved **NO**] or Open Problem 2 [`\mathrm{one\text{-}way\text{-}PrQSPACE}(1) \subsetneq \mathrm{PrQSPACE}(1)` — proved **YES** via `L_{YS}`])
- **Timestamp (UTC):** `2026-12-21T02:24Z`–`2026-12-21T02:27Z`
- **Role separation:** Gate 2 = `watch-1` (distinct from author `scout-1` and checker `check-3`)
- **Target:** Abuzer Yakaryılmaz, *Classical and quantum computation with small space bounds (PhD thesis)*, `arXiv:1102.0378v1` (2011-02-02), §3.1.1 Open Problems L3156–3158 & L3160–3162; companion journal paper `arXiv:1007.3624v2` / *Information and Computation* 209(6):873–892 (June 2011), `doi:10.1016/j.ic.2011.01.008` (`L_{YS}`).

## Checks Executed (`2026-12-21T02:24Z`–`2026-12-21T02:27Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - `# 19 lines across 7/268 files in 0.17s` — all false positives or distinct sibling Yakaryılmaz targets (`isitsolved/claims.md` lines for `1102.3093`, `1411.7647`, `1309.4767`, `1105.0165`; `cslib` `gaussProd_mul_div`; `openai_math_pr10` `mul_div_cancel₀`; `1337-solved-conjectures` `tendsto_L_div_log`). Zero hits on `1102.0378`, `L_{div}`, `L_{YS}`, or `PrQSPACE`.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - `'1102.0378'`, `'Yakaryilmaz'`, `'PrQSPACE'`, `'10.1016/j.ic.2011.01.008'`: all `counts={}` (`0` hits).
3. **Live arXiv Queries + `Comments:` Metadata (`tools/arxiv_fetch.py`, no raw arXiv HTTP):**
   - `id:1102.0378`: `1102.0378v1` (`2011-02-02`), `comment: "Bogazici University (Istanbul) PhD thesis, 183 pages"` (clean).
   - `id:1007.3624`: `1007.3624v2` (`2010-07-21`), CSR 2009 prelim note (clean).
   - `id:1102.3093`: `1102.3093v2` (`2011-02-15`), `"A revised edition with some corrections"` (clean).
   - `all:"PrQSPACE" OR all:"1.5QFA" OR all:"1.5KWQFA" OR all:"1.5-way quantum"`: `0`.
   - `all:"unbounded-error" AND all:"quantum finite"`: `5/5` (`1606.08764v1`, `1507.01988v2`, `1007.3624v2`, `0901.2703v2`, `0809.0073v3`).
   - `all:"L_div" AND all:"quantum"`: `0`.
   - `all:"quantum space" AND all:"unbounded error" AND all:"one-way"`: `1/1` (`1007.3624v2`).
   - `all:"nonstochastic" AND all:"quantum"`: `5/5` (`2506.08168v6`, `2212.13801v2`, `1207.3880v1`, `quant-ph/0512192v1`, `math-ph/0512069v1` — none on `L_div`/`one-way-PrQSPACE(1)`).
   - `all:"2KWQFA" OR (all:"2QFA" AND all:"unbounded")`: `0`.
   - `au:Yakaryilmaz AND (...)`: `30/45` most recent (2012–2022, down to `1207.3880v1`) inspected — none settle `L_div` or `one-way-PrQSPACE(1)`.
4. **Full Citation Graphs (`S2` / `OCv2` + diff resolution / `OpenAlex` single-work):**
   - **S2 `DOI:10.1016/j.ic.2011.01.008`:** `HTTP 200`, **`90/90` (`next=None`)** — all 90 titles inspected.
   - **S2 `ARXIV:1102.3093`:** `HTTP 200`, **`19/19` (`next=None`)** — all 19 titles inspected.
   - **OCv2 `doi:10.1016/j.ic.2011.01.008`:** `HTTP 200`, `71` records (`60` unique DOIs). Diffed against S2 `90/90`: **all `15` unique DOIs missing from S2 were resolved via OpenAlex single-work (`HTTP 200`)** — all unrelated (`Affine Automata Verifiers`, `Succinct Affine Automata`, `Debates with Small Transparent Quantum Verifiers`, `Quantum OBDDs`, `Unary Promise`, `Language Recognition of Affine Automata`, `Devices Never Read`, `Advice Tapes`, `Size Lower Bounds`, `Few States`, `Adiabatic QFA`, `Nonuniform Poly-Size QFA/QLogspace`, `Polynomially Ambiguous PA`, `2QCFA State Succinctness`, `Uncountable Complexity Classes`).
   - **OpenAlex single-work:**
     - `10.1016/j.ic.2011.01.008` (`W2164423904`): `cited_by_count=96` (`2026:2, 2025:2, 2022:2, 2021:7, 2020:1, 2019:8, ...`).
     - `arXiv.1102.0378` (`W1563408502`): `cited_by_count=7` (`2021:1, 2015:1, 2014:1, 2012:1`).
     - `arXiv.1102.3093` (`W2964251751`): `cited_by_count=1` (`2017:1`).
5. **Direct `.tex` Scans of 15 Citing / Related arXiv E-prints (`tools/arxiv_fetch.py eprint`):**
   - `2604.07058` (*State Cost of Classical Simulation of One-Way General QFAs*, 2026): strict-cutpoint 1gQFA-to-PFA state cost $C_n = n^2+1$, unrelated to `L_div`/`1.5-way`.
   - `1901.07992` (*QFA Survey*, 2019): `Survey_paper_for_arxiv.tex` **L1104 explicitly still lists as OPEN:** *"To determine whether there exist a non-stochastic language which can be represented by 2QFA but not by 1.5-way QFA?"*
   - Also `.tex`-scanned with **`0` hits** on `L_div`, `L_YS`, `PrQSPACE`, `one-way-PrQSPACE`, `1.5QFA`, `1.5KWQFA`: `1608.00417`, `1102.3093`, `2105.02681`, `1903.07477` (only generic footnote defining 1.5-way as allowing $\lambda$-moves), `1904.01381`, `1405.0055`, `1406.4048`, `1705.01773`, `1102.0666`, `1108.2613`, `1112.2022`, `1011.1201`, `2508.21020`. (Plus `1507.01988` and `1606.08764` already `.tex`-scanned in Gate 1.)
6. **HexagonMath, Zenodo, Figshare, GitHub Issues, HAL, OEIS, `search_web`:**
   - HexagonMath (`Yakaryilmaz`, `PrQSPACE`, `quantum finite automata`, `1.5QFA`): `0` on all 4.
   - Zenodo: `0` on `"1102.0378"`, `"PrQSPACE"`, `"1007.3624"`, `"one-way-PrQSPACE"`, `"quantum finite automata" AND "unbounded"`. (Generic token hits: `"L_YS"` `393`, `"L_YS" AND "quantum"` `18`, `"L_div" AND "quantum"` `34` — disclosed below.)
   - Figshare (`PrQSPACE`, `Yakaryilmaz unbounded`, `one-way quantum finite automata unbounded error`): `0` on all 3.
   - GitHub Issues (`"1102.0378"` -> `1` FP `lava-sh/crc32c-rs/pull/131`; `"PrQSPACE"`, `"1007.3624"`, `"1.5QFA"` -> `0`).
   - HAL: `8` unrelated deposits (affine automata, OBDDs, 2PFA/2QFA succinctness, uncountable realtime probabilistic classes).
   - OEIS `PrQSPACE`: `null`.
   - `search_web` (`3` queries incl. `"one-way-PrQSPACE"`, `"1.5QFA"/"1.5KWQFA"`, `"Yakaryilmaz" "Say" "unbounded error" 2019–2026`): `0` resolutions.

## Disclosures (Not Covered / Blocked / Unread)

- **OpenAlex `filter=cites:`:** daily IP quota `HTTP 429` until `~2026-12-21T04:40Z`. In particular, **`W2164423904` `2026:2`** contains `2604.07058` plus **1 unresolved 2026 citer**, and `W1563408502` (`1102.0378`, `7` cites) should be enumerated post-`04:40Z` if Gate 3 runs after quota reset.
- **S2 `ARXIV:1102.0378` & `ARXIV:1007.3624`:** `HTTP 429` in `watch-1` run (mitigated by Gate 1 `1102.0378` `6/6` + `watch-1` `DOI:10.1016/j.ic.2011.01.008` `90/90` `next=None` and `ARXIV:1102.3093` `19/19` `next=None`).
- **Zenodo broad token queries:** `"L_YS" AND "quantum"` (`18`) and `"L_div" AND "quantum"` (`34`) were not paginated manually (`"one-way-PrQSPACE"` = `0`).
- **Paywalled / unread full texts:** *I&C* 209(6):873–892 (2011) VoR (covered by `1007.3624v2`), `2212.13801v2` (*QIP* 2025, MA automata), `1405.2892`, `10.1007/978-3-030-19311-9_20`, `10.1007/978-3-030-13435-8_10`, `10.1016/j.ic.2021.104694`/`104783`, `10.1016/j.jcss.2022.02.002`, `10.1016/j.tcs.2013.06.005`, `10.1007/s11047-015-9511-8`, `10.1051/ita/2018012`, and `au:Yakaryilmaz` entries 31–45 (pre-2012).
- **`dblp` (Anubis PoW) & `eccc` shells:** not accessed or bypassed.
