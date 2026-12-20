# Gate 3 FINAL Novelty Audit (`watch-4`) — `sun-0805.1277-sdr-inverse`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, preprint, or repository collision found)
- **Timestamp:** `2026-12-20T14:58Z`
- **Role separation:** `watch-4` ∉ `{scout-1 (Step-0 #1906), watch-3 (Gate 2 #1910)}`
- **Target:** Yidong Sun, *"The Star of David Rule"*, `arXiv:0805.1277v1` (`2008-05-09`, **18.6 yrs**) / *Linear Algebra Appl.* **429**(8–9):1954–1961 (2008), `doi:10.1016/j.laa.2008.05.027`, §2 **`Conjecture 2.6`** (`0805.1277.src` L320–323, verified directly); **`FALSE`** unconditionally for all $m \in \{3, 4, \dots\} \cup \{\infty\}$ via unit lower-triangular $\{0,1\}$-matrices $\mathscr{M}$ and $\mathscr{A} = M_5 \oplus \mathscr{P}$. (Standalone paper, not a multi-paper conjecture-bank series `#1898`.)

## 1. Independent Citation Graph, CrossRef & Primary Verification (`#1245` / `#1653`)

- **`0805.1277.src` L315–328:** Re-verified unlabelled `Conjecture 2.6` verbatim (shared `[theorem]` counter).
- **CrossRef:** `10.1016/j.laa.2008.05.027` (`200 OK`, `upd=None`, `ref=0`).
- **OpenAlex single-work (`filter=cites: HTTP 429`):** `W2008018451` (`200 OK`, `cit=4, retr=False, yr=[2026:2, 2017:1]`).
- **OpenCitations v2:** `200 OK`, `0` citations.
- **Semantic Scholar (`DOI:10.1016/j.laa.2008.05.027`):** `200 OK`, **`3/3 next=None`** (`2607.01582`, `1706.04247`, `journals/jintseq/FlorezHM18` — all scanned in Gate 2 `#1910`).

## 2. Independent `#1194` GitHub, Single-Keyword `HX`, Live `arXiv`, Aggregators & Web

- **GitHub API (`#1194`, `6/6 200 OK`):**
  - `search/repositories`: `"Star of David" matrix` (`0`), `"SDR_m"` (`359` software-defined-radio noise; top-3 inspected).
  - `search/issues`: `"Star of David" "lower triangular"` (`0`), `"Yidong Sun" "inverse"` (`0`), `"SDR_3" "matrix"` (`0`), `"0805.1277" "Sun"` (`0`).
- **Single-keyword HexagonMath (`#1862`/`#1870`, `d["works"]`):**
  - `?q=Hoggatt` (`1`: `hexagon:2611.00431v2`, `.src` scanned in Gate 2), `?q=Hosoya` (`0`), `?q=Riordan` (`4`: `2612.04122v4`, `2612.02572v1`, `2611.00465v3`, `2610.00705v2` — all unrelated), `?q=0805.1277` (`0`).
- **Live `tools/arxiv_fetch.py query --no-cache` (`4/4`):**
  - `all:"Star of David" AND all:"lower triangular"` (`1`: `0805.1277v1`), `all:"hexagon property" AND all:"matrix"` (`0`), `all:"0805.1277"` (`0`), `all:"Yidong Sun" AND all:"matrix"` (`3`: `1305.2017v1`, `1305.2015v1`, `0805.1277v1`).
- **Figshare, Zenodo & local:**
  - `FS`: `0805.1277` (`5` unrelated wavelet/electricity/MENA/medical titles inspected), `Star of David rule Sun` (`0`), `SDR-matrix inverse` (`3` DNA/regression noise inspected).
  - `ZN` (quoted, `Accept: application/json`): `"0805.1277"` (`0`), `"Star of David rule"` (`0`), `"Yidong Sun" AND "inverse"` (`0`), `"SDR_m" OR "SDR_3"` (`2` dental/HIV titles inspected).
  - Local: `tools/novelty_grep.py` (`0`), `tools/isitsolved_watch.py` (`0`), `watch/snapshots/**/*` (`0`).
- **Web search (`search_web`, `5/5` queries, no `chrome-devtools`):**
  - Covered `"The Star of David rule" "2026"/"2025"/"counterexample"/"Conjecture 2.6"`, `"Yidong Sun" "Star of David" "inverse"/"SDR"`, `"hexagon property" "lower triangular" "inverse"/"Riordan"`, `"0805.1277"/"10.1016/j.laa.2008.05.027"`, and `hep.com.cn` (*Frontiers*-style q-binomial citation only) — zero prior disproofs found.

## 3. Disclosed Residuals

- **`OA filter=cites:` daily `$0` cap `HTTP 429`:** flag **`W2008018451`** (`cit=4` [`2026:2, 2017:1`] vs `S2:3` — 1 pre-2017 & 2nd `2026` citer unenumerated by OA) in `watch/quota.txt`.
- **Elsevier *LAA* VoR (`S002437950800284X/pdf`):** `HTTP 403` (not bypassed; audited via `arXiv:0805.1277v1`).
- **`CNKI`/`Wanfang`** not directly searchable; GH `"SDR_m"` (`359` radio noise) and `"SDR-matrix"` (`828` radio noise) tails.
