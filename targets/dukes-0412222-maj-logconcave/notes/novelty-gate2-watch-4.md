# Gate 2 Novelty Audit (`watch-4`) — `dukes-0412222-maj-logconcave`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, preprint, or repository collision found)
- **Timestamp:** `2026-12-20T15:56Z`
- **Role separation:** `watch-4` ≠ `scout-1` (`#1939`)
- **Target:** W. M. B. Dukes, *"Permutation statistics on involutions"*, `arXiv:math/0412222v1` (`2004-12-11`, **22.0 yrs**) / *European J. Combin.* **28**(1):186–198 (Jan 2007), `doi:10.1016/j.ejc.2005.07.014`, §4 **`Conjecture 4.1(i)`** (`\label{myconjecture}`, `math_0412222.src` L821–825); **`FALSE`** unconditionally for all $n \ge 4$ ($a_{n,1}^2 = 1 < 2 = a_{n,0} a_{n,2}$, also interior failures at $n=6,8,9$). (Standalone paper, not a multi-paper conjecture-bank series `#1898`.)

## 1. Closed Step-0 Residuals & Citation Graph (`#1245` / `#1653`)

- **`math_0412222.src` L815–865:** Re-verified verbatim `Conjecture 4.1(i)` (L825) and Dukes's own printed $\mathcal{I}_{10}^{\mathrm{maj}}(x) = 1 + x + 2x^2 + 4x^3 + \dots$ (L840–845).
- **Closed Step-0 `CR 429` (`#1653`, polite `mailto` UA):** `10.1016/j.ejc.2005.07.014` **`200 OK`** (`upd=None, ref=16, abs=''`). Also checked `9` citing DOIs (`200 OK`, all `upd=None`; JATS abstracts read for `10.1142/s1793830921501056` and `10.1090/s0002-9947-07-04070-6`).
- **OpenAlex single-work (`filter=cites: HTTP 429`):** `W2150775128` (`cit=24, retr=False, yr=[2026:2, 2025:1, 2023:1, 2022:2, 2021:2, 2020:1, 2019:2, 2017:1, 2016:2, 2014:2]`), plus `5` non-arXiv citers (`j.jpaa.2022.107190` abs read, `s00373-020-02258-6`, `s00373-023-02639-7`, `s10801-022-01195-2`, `j.disc.2025.114522` — all `retr=False`).
- **OpenCitations v2:** `16/16`.
- **Semantic Scholar:** `DOI:10.1016/j.ejc.2005.07.014` **`26/26 next=None`** (all 26 titles inspected). The 3 non-DOI `CorpusId` lookups (`15290806`, `10798366`, `117899114`) returned `429` (checked via `search_web`: BBS 2007 SSYT/`des`, Kutler–Vinroot 2010 *JIS* $q$-recursions, Lugo 2010 UPenn PhD thesis on inversions $J_n(q)$ — zero mention of `4.1(i)`).
- **Direct `.src` `#1245` scans (incl. newly fetched `2305.09377` & `2003.07879`):**
  - `1403.7506.src` (Hart–Rowley): explicitly cites `Conjecture 4.1 (ii) -- (iv)` only (`L1186`).
  - `0704.3509.src` (Barnabei–Bonetti–Silimbani): refutes `des`, not `maj`.
  - `2610.33028.src`, `2609.04922.src`: unrelated (`des`/Eulerian).
  - **`2305.09377.src`** (Bagno–Kares 2023, *Major index on involutions*, surfaced by synonym-shift arXiv query): `0` hits on `log-concav`/`unimod`/`Dukes`/`4.1`.
  - **`2003.07879.src`**: `0` hits on Dukes/`4.1(i)`/`log-concav`.

## 2. Independent `#1194` GitHub, Single-Keyword `HX`, Live `arXiv`, OEIS, Aggregators & Web

- **`1337isnot1337/solved-conjectures`:** Inspected ALL `8/8` GH issues for `"Dukes" "4.1" "involutions"` (`#1699`/`#1689` = `4.1(ii)` inversions, `#1687`/`#1684` = `4.1(iv)–(v)` signed involutions, `#2069` batch PR, `#1695` batch PR, `#296`, `#156`) plus `#1689` comments & `PR #2069` body — **`4.1(i)` NOT claimed or solved**.
- **GitHub API (`#1194`, `6/6 200 OK`):** `repositories` `"involutions" "log-concave"` (`0`), `"0412222"` (`1`: `Pavan04122222`); `issues` `"Dukes" "4.1" "involutions"` (`8/8` checked above), `"major index" "involutions" "log-concave"` (`2`: `BKS 8.4`, `ArkLib#444`), `atlas-lean "involutions" "major"` (`5`, top-3 unrelated), `trureturing "involutions" "major"` (`2`, unrelated).
- **Single-keyword HexagonMath (`#1862`/`#1870`, `d["works"]`):** `?q=log-concave` (`25`, top-5 inspected), `?q=involutions` (`32`, top-5 inspected), `?q=dukes` (`1`: `2612.00622v1` percolating sets) — `0` relevant.
- **Live `tools/arxiv_fetch.py query --no-cache`:** `all:"major index" AND all:"involutions" AND all:"log-concave"` (`0`), `all:"Bagno" AND all:"major index" AND all:"involutions"` (`2`: `2305.09377v2`, `2003.07879v1` — both `.src`-scanned above).
- **OEIS / Figshare / Zenodo / local / Web:** `OEIS` (`1,1,2,4,7,12,19,29,44,64,89` → `None`), `FS 2/2 = 0`, `ZN 3/3 = 0` (`"0412222"`, `"Permutation statistics on involutions"`, `"Dukes" AND "major index"`), `novelty_grep` (only `1337` `CONTENTS.md` `4.1(ii)`/`(iv)–(v)`), `isitsolved_watch` (`0`), `search_web` (`4/4`: sequence prefix, `4.1(i)`, Kutler–Vinroot, Lugo 2010 — `0` prior disproofs).

## 3. Disclosed Residuals (for Gate 3 `≠ watch-4`)

- **ScienceDirect Bronze OA PDF (`S0195669805001320`) `HTTP 403`** (not bypassed; audited via `arXiv:math/0412222v1`).
- **`OA filter=cites:` daily `$0` cap `HTTP 429`** (**flag `W2150775128` [`cit=24, 2026:2`] in `watch/quota.txt`**).
- **`S2` `CorpusId` detail `429`** on `15290806`, `10798366`, `117899114` (cleared via `search_web`); paywalled full PDFs of `5` non-OA citers (`j.disc.2025.114522`, `s00373-023-02639-7`, `s10801-022-01195-2`, `10236198.2016.1199689`, `s1793830921501056`) + `s00373-020-02258-6`.
- **Note on `2026:2`:** matches `S2`'s 2 2026 arXiv citers (`2610.33028`, `2609.04922`, both `.src`-scanned).
