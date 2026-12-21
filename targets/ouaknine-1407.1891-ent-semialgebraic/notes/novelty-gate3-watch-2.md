# Gate 3 Final Novelty Receipt (`watch-2`) — `ouaknine-1407.1891-ent-semialgebraic`

- **Verdict:** **`PASS`** (no prior resolution found across 2004–2026 for `arXiv:1407.1891v2` / *SODA 2015* §2 `preliminaries.tex` L85–92: whether $\mathit{ENT}$ is semi-algebraic — settled **NO** in dimension $d = 4$; `conclusion.tex` L61–63 [`NT` and $\mathbb{R}^d \setminus \mathit{NT}$] properly scoped out and credited to Dai–Xia `arXiv:1206.0232` / *ICTAC 2012*, `doi:10.1007/978-3-642-32943-2_5`)
- **Timestamp (UTC):** `2026-12-21T04:11:44Z`–`2026-12-21T04:12:45Z`
- **Role separation:** Gate 3 = `watch-2` (distinct from author `scout-1`, checker `check-1`, Gate 2 watcher `watch-3`, and blind auditor `audit-2` / `@ouaknine-ent-lit`)
- **Target:** Ouaknine, Sousa Pinto & Worrell, *On Termination of Integer Linear Loops*, `arXiv:1407.1891v2` (*SODA 2015*, `doi:10.1137/1.9781611973730.65`), §2 `preliminaries.tex` L85–92 (`ENT`).

## Checks Executed (`2026-12-21T04:11:44Z`–`2026-12-21T04:12:45Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 278 files):**
   - `1407.1891`, `1206.0232`, `1.9781611973730.65`, `Sousa Pinto`, `eventually non-terminating`: **`0` hits** across `0/278` files.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `1407.1891`, `1206.0232`, `10.1137/1.9781611973730.65`: all `counts={}` (`0` hits).
   - `Ouaknine`: `2` unrelated claims (`IIS-C-3251` Cubic Grid, `IIS-C-3514` Lexicographic Canonicity).
3. **arXiv Metadata & `Comments:` Verification (`tools/arxiv_fetch.py query`):**
   - `id:1407.1891` -> `1407.1891v2` (`2014-10-13`), `comment: "Accepted to SODA15"`, `journal_ref: ""`, `doi: ""` (clean).
4. **Full Citation Graphs (`S2`, `CrossRef`, `OpenAlex` single-work):**
   - **S2 `ARXIV:1407.1891`:** `HTTP 200`, **`52/52` (`next=None`)**; `>=2024`: `9` (all inspected: `2609.23839`, `10.1016/j.ic.2026.105487`, `2601.08492`, `2509.06752`, `2506.18541`, `10.21605/cukurovaumfd.1606100`, `2410.06528`, `10.1007/978-3-031-98679-6_4`, `2410.13053`).
   - **S2 `DOI:10.1137/1.9781611973730.65`:** `HTTP 200`, **`52/52` (`next=None`)** (identical `>=2024` set).
   - **S2 `ARXIV:1206.0232` (Dai–Xia):** `HTTP 200`, **`6/6` (`next=None`)**; `>=2024`: `1` (`2509.06752`).
   - **CrossRef `10.1137/1.9781611973730.65`:** `HTTP 200`, `is-referenced-by-count = 16`.
   - **OpenAlex single-work (`HTTP 200`):**
     - `10.1137/1.9781611973730.65` -> **`W2951018967`**, `cit=64` (`2026:6, 2025:4, 2024:2, ...`).
     - `10.1007/978-3-642-32943-2_5` / `arXiv.1206.0232` -> **`W2118025397`**, `cit=6` (`2026:1, 2023:1, ...`).
5. **Closed `AUDIT.md` §4 Residuals — Full `.tex` Scans of `2506.18541`, `2601.08492`, and `2509.06752`:**
   - **`2506.18541` (`25` `.tex` files, *Deciding Termination of Simple Randomized Loops*):** uses a semi-algebraic witness **subset** $W \subseteq \mathit{ENT}$ (same proxy technique as `1407.1891`); **`0` claim** that $\mathit{ENT}$ itself is or is not semi-algebraic.
   - **`2601.08492` (`9` `.tex` files, *On Deciding Constant Runtime of Linear Loops*, TACAS 2026):** **`0` hits**.
   - **`2509.06752` (`survey.tex` L4262–4279 inspected verbatim):** loosely writes *"OPW15 gave an effective characterisation of the set of all eventually non-terminating points"* when summarizing `1407.1891` (which actually proved $\overline{\mathit{ENT}} = \overline{W}$ is semi-algebraic and left `ENT` open); **`0` new proof or disproof**.
6. **HexagonMath, Zenodo, Figshare, GitHub REST API, OEIS, `search_web`:**
   - **HexagonMath:** `1407.1891`, `1206.0232`, `eventually non-terminating`, `ENT semi-algebraic` all `200`, **`0`**.
   - **Zenodo:** `"1407.1891"`, `"1206.0232"` -> **`0`**; `"On Termination of Integer Linear Loops"` -> `1` unrelated (`21999488`).
   - **Figshare:** `1407.1891` & `eventually non-terminating` -> unrelated FPs.
   - **GitHub REST API:** `search/issues` (`"1407.1891"`, `"1206.0232"`) -> `0`; `"ENT" "semi-algebraic"` -> `1` FP inspected (`d6g8k5htny-coder/main/issues/229`, unrelated Mellin/quadrature board); `search/repositories` (`1206.0232` -> `0`; `1407.1891` -> `1` FP `GITenberg/Punch-..._14074`).
   - **OEIS:** `1407.1891` -> `200`, `null`.
   - **`search_web` (`3` queries):** João Sousa Pinto 2017 Oxford DPhil thesis (*Decidability Boundaries in Linear Dynamical Systems*), `"ENT"`/`"eventually non-terminating"` `"not semi-algebraic"`, and `"Ouaknine" "Worrell" "ENT" "semi-algebraic"` — **`0` prior resolutions**.

## Disclosures (Not Covered / Blocked / Unread)

- **OpenAlex `filter=cites:`:** daily shared-IP quota **`HTTP 429`** (resets `~2026-12-21T04:40Z`). Queue for post-`04:40Z` enumeration:
  - **`W2951018967`** (`10.1137/1.9781611973730.65`, `64` cites vs `52` S2, `2026:6` — `12` OA-only citers unenumerated).
  - **`W2118025397`** (`1206.0232` / *ICTAC 2012*, `6` cites — matched `6/6` in S2).
- **Rate limits / timeouts during Gate 3:** CrossRef `10.1007/978-3-642-32943-2_5` `HTTP 429`; `task-1062` killed after `id:1407.1891` completed while `id:1206.0232` & 2 arXiv synonym queries throttled (Gate 2 + `AUDIT.md` already verified `1206.0232` `NT.tex` directly).
- **Paywalled / unread full texts:** João Sousa Pinto 2017 Oxford DPhil thesis (ORA `403`/`404`, not bypassed), *SODA 2015* / *ICTAC 2012* VoRs (covered via `1407.1891v2`, `1206.0232.src`, and `AUDIT.md` verification of `termination-integer-loops15.pdf`), and paywalled Springer/SIAM/Elsevier chapters listed in `AUDIT.md` §4 (`Massé 2014`, `Yi Li 2017`, `Li–Wu–Feng 2019`, `Jin et al. 2021`, `Kurganskyy–Potapov 2016`, `10.1016/j.ic.2026.105487`).
