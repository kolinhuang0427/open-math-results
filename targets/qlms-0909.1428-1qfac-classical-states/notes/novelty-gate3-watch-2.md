# Gate 3 Final Novelty Receipt (`watch-2`) — `qlms-0909.1428-1qfac-classical-states`

- **Verdict:** **`PASS`** (no prior resolution found across 2000–2026 for Theorem 2 [exact `IFF` characterization of $c_{\min}(L)$ via loop-injective/intra-SCC-injective semi-automata for all regular languages incl. infinite ones, fixed-$k$ bounded-error -> exact `0`-error collapse, $\mathsf{NP}$ decidability], Corollary 4 [exact $c_{\min}(L(h,p)) = h+3$], or Proposition 5 [$c_{\min}=3 < 4=k_{\mathrm{quot}}$]; prior finite-language universal `NO` already credited to Xiao–Qiu `2112.03746v2` Cor. L392–394)
- **Timestamp (UTC):** `2026-12-21T03:04:50Z`–`2026-12-21T03:09:22Z`
- **Role separation:** Gate 3 = `watch-2` (distinct from author `scout-2`, checker `check-1`, Gate 2 watcher `watch-3`, and blind auditor `audit-2` / `@qlms-lit`)
- **Target:** Qiu–Li–Mateus–Sernadas, `arXiv:0909.1428v5` / *JCSS* 81(2):359–375 (2015), `doi:10.1016/j.jcss.2014.06.008`, §6 OP1 (`main.tex` L1518); tightened in Xiao–Qiu, `arXiv:2112.03746v2` / *JCSS* 154:103659 (Dec. 2025), `doi:10.1016/j.jcss.2025.103659`, §6 OP1 (`IC-1QFAC.tex` L618).

## Checks Executed (`2026-12-21T03:04:50Z`–`2026-12-21T03:09:22Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 270 files):**
   - `2112.03746`, `loop-injective`, `jcss.2025.103659`, `jcss.2014.06.008`, `semi-quantum`: **`0` hits**.
   - `0909.1428`, `1QFAC`: `1` line each (`isitsolved/claims.md` `IIS-C-5466`, own sibling target `qlms-0909.1428-1qfac-eps-equivalence` for §6 OP3).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `2112.03746`, `1QFAC`, `10.1016/j.jcss.2014.06.008`, `10.1016/j.jcss.2025.103659`: all `counts={}`.
   - `0909.1428`: `IIS-C-5466` (own sibling OP3 claim) + unrelated unit-distance report `f4b9d859d2cd`.
3. **arXiv Metadata & `Comments:` Verification (`tools/arxiv_fetch.py query`):**
   - `id:0909.1428` -> `0909.1428v5` (`2013-05-18`), `comment: "32 pages, 6 figures. We have added a number of results concerning the state complexity, and the proof methods for accepting languages and equivalence have been changed. Also, the title has been changed"` (clean).
   - `id:2112.03746` -> `2112.03746v2` (`2021-12-08`), `comment: "19 pages, comments are welcome"` (clean).
4. **Fresh Live arXiv Synonym & Technique Queries (`tools/arxiv_fetch.py query --max-results 8`):**
   - `all:"1QFAC" OR all:"semi-quantum finite"`: `5` (`2112.03746v2`, `1502.02839v2`, `1411.3870v3`, `1307.2499v2`, `0909.1428v5` — all known pre-2022 papers).
   - `all:"loop-injective" AND all:"automata"`: **`0`**.
   - `(all:"quantum finite" AND all:"classical states" AND (all:"exact" OR all:"zero-error" OR all:"minimal" OR all:"injective"))`: `6` (`2605.10682v1`, `2311.18220v1`, `2112.03746v2`, `1507.01346v2`, `1411.3870v3`, `0909.1428v5` — none resolve `c_min` or `0`-error collapse).
   - `(all:"reversible" AND all:"irreversible" AND all:"finite automata" AND all:"strongly connected")`: **`0`**.
   - `all:"limited irreversibility" AND all:"automata"`: **`0`**.
5. **Citation Graphs (`S2`, `OCv2`, `OpenAlex` single-work):**
   - **S2 `DOI:10.1016/j.jcss.2014.06.008`:** `200`, **`27/27` (`next=None`)**; `>=2023`: `5` (`2608.29319`, `2605.10682`, `2604.07058`, `10.3390/electronics13224531`, `10.1017/s0960129523000373`).
   - **S2 `ARXIV:1502.02839` (Li–Qiu):** `200`, **`1/1` (`next=None`)**, `>=2023`: `0`.
   - **OCv2 `10.1016/j.jcss.2014.06.008`:** `200`, `total=23`, `>=2024`: `7` (`10.1016/j.jcss.2025.103659`, `10.1016/b978-0-44-327704-7.00010-4`, plus **5 additional DOIs newly resolved with abstracts via OpenAlex single-work**: `10.3991/ijim.v19i10.52401` mobile-agent routing, `10.21203/rs.3.rs-4721498/v1` quantum DPDA, `10.3390/app14041490` unary QFC periodicity/simulation, `10.1093/comjnl/bxae089` classically time-controlled QA, `10.1017/s0960129523000373` learning QFA with queries — all orthogonal!).
   - **OCv2 `10.1016/j.jcss.2025.103659`:** `200`, `total=1` (`10.1016/b978-0-44-327704-7.00010-4`).
   - **OpenAlex single-work (`HTTP 200`):**
     - `10.1016/j.jcss.2014.06.008` -> **`W2963315980`**, `cit=33` (`2026:4, 2025:3, 2024:3, 2023:1, ...`).
     - `10.1016/j.jcss.2025.103659` -> **`W4226128750`**, `cit=4` (`2026:3, 2025:1`).
     - `10.1016/b978-0-44-327704-7.00010-4` -> **`W4413834299`**, `cit=0` (*"Quantum computing models"*, Daowen Qiu, Elsevier/Morgan Kaufmann 2025/2026).
     - `arXiv:1502.02839` -> **`W2193399559`**, `cit=5` (`2025:1, 2024:1, ...`).
6. **Direct Decompressed `.tex` Scan of `2608.29319` (`25` `.tex` files, tar.gz):**
   - *The Emptiness Problem for QFACs* (`main_ATVA.tex`, 2026): purely emptiness/universality complexity (`NP`-c/`PSPACE`-h) for flat/general/nondet QFACs; `0` hits on minimal classical state count, `0`-error collapse, loop-injectivity, `a^{n-2}`, or $L(h,p)$. (Gate 2 also scanned `2605.10682`, `2604.07058`, `1502.02839`, `1404.1689`, `1206.2131`, `1709.01387`.)
7. **HexagonMath, Zenodo, Figshare, GitHub REST API, OEIS, `search_web`:**
   - **HexagonMath:** `1QFAC`, `0909.1428`, `2112.03746`, `loop-injective` all `200`, **`total=0`**.
   - **Zenodo:** `"0909.1428"`, `"2112.03746"`, `"1QFAC"` all `200`, **`total=0`**.
   - **Figshare:** `1QFAC` -> `200`, **`[]`**; `2112.03746` -> `200`, unrelated DTU dataset matching `"2112"`.
   - **GitHub REST API:**
     - `search/issues`: `"0909.1428"`, `"2112.03746"` -> `200`, **`0`**; `"1QFAC"` -> `1` FP (`unraid/webgui/pull/2396`).
     - `search/repositories`: `0909.1428`, `2112.03746`, `1QFAC` -> `200`, **`0`**.
   - **OEIS:** `1QFAC` -> `200`, `null`.
   - **`search_web` (`5` queries):** Qiu 2026 Elsevier chapter `10.1016/b978-0-44-327704-7.00010-4`, `1QFAC` exact/zero-error/injective/SCC, `Mereghetti–Palano` *ICTCS 2026* (`2112.03746`), reversible/irreversible SCC injective state complexity, and `10.3390/app14041490` — **`0` prior resolutions**.

## Disclosures (Not Covered / Blocked / Unread)

- **OpenAlex `filter=cites:`:** daily shared-IP quota **`HTTP 429`** (resets `~2026-12-21T04:40Z`). Queue for post-`04:40Z` enumeration:
  - **`W2963315980`** (`10.1016/j.jcss.2014.06.008`, `33` cites, `2026:4`).
  - **`W4226128750`** (`10.1016/j.jcss.2025.103659`, `4` cites, `2026:3`).
  - **`W2193399559`** (`1502.02839`, `5` cites, `2025:1, 2024:1`).
- **Rate limits during Gate 3:** CrossRef `HTTP 429` on all 3 DOIs; S2 `DOI:10.1016/j.jcss.2025.103659` `HTTP 429` (covered by Gate 2 `2/2` `next=None`); note `10.1016/j.tcs.2016.01.036` is an unrelated paper (*snap-stabilization*, not Li–Qiu 2016 — relied on `ARXIV:1502.02839` instead).
- **Paywalled / unread full texts:** *JCSS* 81(2):359–375 (2015) VoR, *JCSS* 154:103659 (Dec. 2025) VoR (mitigated by `2112.03746v2`), Daowen Qiu 2025/2026 Elsevier chapter `10.1016/b978-0-44-327704-7.00010-4`, `MereghettiPST26` (*ICTCS 2026*) PDF, `BRS07`/`BMP14–15`/`AHK16–17` full texts, and non-arXiv citers resolved only via abstract/title (`10.3390/app14041490` summary checked via web).
