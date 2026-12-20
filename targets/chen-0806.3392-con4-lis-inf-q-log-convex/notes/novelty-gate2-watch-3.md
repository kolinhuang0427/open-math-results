# Gate 2 Novelty Audit (`watch-3`) — `chen-0806.3392-con4-lis-inf-q-log-convex`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T15:54Z`
- **Role separation:** `watch-3` ≠ `scout-2` (`#1938`)
- **Target:** William Y. C. Chen, *"Log-concavity and q-Log-convexity Conjectures on the Longest Increasing Subsequences of Permutations"*, `arXiv:0806.3392v2` (`v1 2008-06-20`, `v2 2008-06-22`, **18.5 yrs**), §1 **`Conjecture 1.4`** (`\label{con4}`, L108–110; $\mathcal{H}$ def L274–286; empirical remark L288–292); **`FALSE`** unconditionally at $k=3, n=5$ ($[x^{34}](\mathcal{H}^3\{P_n\})_5 = -32 < 0$).

## 1. Primary Source & Closed Step-0 `CR`/`OA`/`S2` `429` Residuals

- **`0806.3392.src`:** Re-verified verbatim L108–110 (`\label{con4}`), L274–286 ($\mathcal{H}$, $k$- and $\infty$-$q$-log-convexity), and L288–292 (empirical remark for $1 \le n \le 16$). Live `tools/arxiv_fetch.py abs 0806.3392 --no-cache` confirms `v2` (`2008-06-22`) is sole latest. (Standalone preprint; no conjecture-bank series `#1898`.)
- **Closed Step-0 `CR 429` (`#1653`, polite `mailto` UA):** `CR` search (`William Chen Log-concavity q-log-convexity longest increasing subsequences`, `rows=10`): `200 OK`, no published journal VoR for `0806.3392`, no disproof/corrigendum of `Conjecture 1.4`.
- **Closed Step-0 `OA 429` (single-work):** `OA:W1522602455` (`doi:10.48550/arxiv.0806.3392`): `200 OK`, `cited_by_count: 15`, `counts_by_year: [{2026:3},{2025:5},{2024:4},{2019:1},{2018:1},{2017:1}]`, `is_retracted: False`.
- **Closed Step-0 `S2 429`:** `S2 ARXIV:0806.3392/citations`: **`200 OK`, `19/19 next=None`** (all `2015–2026` + 2 undated `CorpusId:259165867` & `CorpusId:278631057` orbit-harmonics papers). Note `OA`'s `2024–2026` year totals match journal-publication year shifts of `2510.25106`/`2507.11747`/`2409.06175`/`2306.08718`/`2205.05420`.
- **`OC v2`:** `doi:10.48550/arXiv.0806.3392` → `200 OK`, `0`.
- **Non-arXiv journal citers (`CR`+`OA` `200 OK`, all `upd=None`):** `10.1016/j.jcta.2019.105206` (Zhu 2020, generalized Eulerian triangle), `10.1016/j.laa.2019.12.006` (generalized ordered Bell polynomial), `10.1017/prm.2018.26` (binomial transform & Jacobi continued fractions; abs read).

## 2. Direct `.src` `#1245` Synonym-Shift Scans (`16` Papers)

- **All `14` arXiv citers in `S2 19/19` + `1609.01544` + `2106.12176`:** `2610.36483`, `2610.18235` (Yu-Peng Li Oct 2026: `Conjecture 1.1` only), `1807.01062` (Bao-Xuan Zhu 2018: read L129–142, cites Chen 2008 only for definition of $k$/$\infty$-$q$-log-convexity), `1511.08653` (Bóna–Lackner–Sagan 2017: read L1108–1143 verbatim — checks $1$-$q$-log-convexity up to $n=50$ and disproves the involution analogue $i_3 i_5 \not\ge i_4^2$, **never** tests $\mathcal{H}^3\{P_n\}$), `1703.06382`, `2006.13146`, `2306.08718`, `2205.05420`, `2412.15116`, `2510.25106`, `2510.23735`, `2507.11747`, `2503.19694`, `2409.06175`, `1609.01544`, `2106.12176`. Zero disproofs or mentions of `Conjecture 1.4` failing.

## 3. `#1194` GitHub, Single-Keyword `HX`, Aggregators, Local Tools & Web

- **Single-keyword HexagonMath (`#1870`, `d["works"]`):** `?q=0806.3392` (`0`), `?q=log-convex` (`3/3` unrelated), `?q=Plancherel` (`7/7`, top-4 unrelated), `?q=subsequence` (`63`, top-4 unrelated incl. `2612.04607v1` palindromic), `?q=RSK` (`53`, top-4 unrelated).
- **GitHub API (`#1194`, `5/5 200 OK`):** `search/issues`: `"0806.3392"` (`0`), `"q-log-convex" "longest increasing"` (`0`), `atlas-lean "log-convex"` (`111`, top-5 unrelated), `trureturing "log-convex"` (`57`, top-5 unrelated), `trureturing "increasing subsequence"` (`27`, top-5 unrelated).
- **Aggregators / Local:** `HAL` (`0`), `OEIS` (`0`), `FS` (`0` / `1` UK IPOs noise), `ZN` (`3` Sun binomial-power `q`-log-convexity Nov–Dec 2026 records, all unrelated to LIS `P_n`), `novelty_grep.py` (`3` hits: `IIS-C-4137` skew-merged permutations, `1337` `erz-big-descent-schur`, unrelated), `isitsolved_watch.py` (`{}`).
- **`search_web` (`6` queries, incl. Chinese `"陈永川" "最长上升子序列"`, `2-q-log-convex`/`3-q-log-convex`, `billchen.org`/`mathoverflow.net`, `CorpusId:259165867`):** zero prior disproofs of `Conjecture 1.4`.

## 4. Disclosed Residuals (for Gate 3 `watch-2`)

- **`OA filter=cites:` `HTTP 429`** daily IP cap (`W1522602455 cit=15` vs `S2 19/19 next=None`; optional `W1522602455` note for `watch/quota.txt`).
- **Unread full texts:** `10.1016/j.jcta.2019.105206` (Zhu 2020 *JCTA*, `OA`/`CR` abs empty, `upd=None`), `10.1016/j.laa.2019.12.006` (`OA`/`CR` abs empty, `upd=None`), `10.1017/prm.2018.26` (abs read), `CorpusId:259165867` / `278631057` (orbit harmonics / Viennot shadows, titles only).
- **`S2` detail `429`** (`ARXIV:0806.3392`, though `/citations` succeeded `19/19 next=None`).
- **Generic tails / unverified:** `GH repos "0806.3392"` (check in Gate 3 — dropped off async log tail), `GH` generic `log-convex`/`increasing subsequence` tails (`111`/`57`/`27`), `HX` `subsequence`/`RSK` tails (`63`/`53`), `CNKI`/`Wanfang` not directly searchable.
