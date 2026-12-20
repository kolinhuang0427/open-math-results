# Gate 3 Final Novelty Audit (`watch-2`) — `chen-0806.3392-con4-lis-inf-q-log-convex`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T15:56Z`
- **Role separation:** `watch-2` ∉ `{scout-2, check-2, watch-3}`
- **Target:** William Y. C. Chen, *"Log-concavity and q-Log-convexity Conjectures on the Longest Increasing Subsequences of Permutations"*, `arXiv:0806.3392v2` (`2008-06-22`, **18.5 yrs**), §1 **`Conjecture 1.4`** (`\label{con4}`, L108–110; shared `[theo]` counter L15–20; $\mathcal{H}$, $k$- and $\infty$-$q$-log-convexity L274–286; empirical remark L288–292); **`FALSE`** unconditionally at $k=3, n=5$ ($[x^{34}](\mathcal{H}^3\{P_n\})_5 = -32 < 0$). *(Standalone preprint; no conjecture-bank series `#1898`.)*

## 1. Primary `.src` Verification & Gate 2 Residual Closures

- **`0806.3392.src` (475 lines / 18,787 B):** Re-verified verbatim: L15–20 shared `[theo]` counter, L63–69 abstract definitions ($P_{n,k}, P_n, M_{2n}$), L108–110 `Conjecture 1.4` (`\label{con4}`), L274–286 $\mathcal{H}$ and $\infty$-$q$-log-convexity, L288–292 empirical remark ($1\le n\le 16$).
- **GitHub `#1194` (closed `GH repos "0806.3392"` residual):**
  - `search/repositories`: `"0806.3392"` → `0`, `"q-log-convex" "longest"` → `0`.
  - `search/issues`: `"0806.3392" repo:1337isnot1337/solved-conjectures` → `0`; `"q-log-convex" "Chen"` → `4` (all unrelated; `bguanmath/ArXiv_MathNT#179/#236` bodies inspected — Beck & Chen convex polygons); `"3-q-log-convex" OR "infty-q-log-convex" OR "infinity-q-log-convex"` → `6/6` inspected (all unrelated; `trureturing#39484` is Sun `2505.02767v4`).
- **Full paginated single-keyword HexagonMath (`#1862`/`#1870`, `d["works"]` + `d["page"]["total"]`):**
  - `subsequence` (`63/63`), `RSK` (`53/53`), `convexity` (`71/71`) — all unrelated.
  - **PDFKit-extracted full 22-page `hexagon:2611.01350v1`** (*"PROOFS AND COUNTEREXAMPLES FOR RECENT CONJECTURES IN COMBINATORICS AND RELATED AREAS"*, 61,152 chars, `2026-11-29`): inspected all 11 sections (§4 is Kauers & Wang on LIS) — **`0` hits** on `0806.3392`, `log-convex`, `William Chen`, `Boros`, `con4`, `q-log`, `H^3`, or `3-q-log`.
- **CrossRef (`#1653`) + OpenAlex single-work on 3 journal citers:** `10.1016/j.jcta.2019.105206`, `10.1016/j.laa.2019.12.006`, `10.1017/prm.2018.26` — all `CR=200 upd=None`, `OA=200 retr=False`; read `10.1017/prm.2018.26` `CR` JATS abstract (3,196 chars — binomial transform preserving $q$-TP$_{r+1}$ for $r=2,3$, unrelated to LIS `P_n`).
- **Zenodo / Figshare / Local / Web:**
  - `ZN` strict AND: `"0806.3392"` → `0`, `"q-log-convex" AND "longest"` → `0`, `"q-log-convex" AND "permutation"` → `0`.
  - `FS` POST (`0806.3392`, `q-log-convex`): `0` relevant (unrelated noise only).
  - `novelty_grep.py` (`0` hits on `0806.3392`, `q-log-convex`), `isitsolved_watch.py query "0806.3392"` (`{}`), local snapshots `lluiseriksson-2026-12-19.{md,json}` + `openai_math_*_2026-12-20_0148.*` (`0` hits across 8 files).
  - `search_web` (`2` queries): zero prior disproofs of `Conjecture 1.4` (`Conjecture 1.1` only by Yu-Peng Li).

## 2. Residual Unread / Rate-Limited Sources (Minor / Disclosed)

- `S2` detail lookups for `ARXIV:0806.3392`, `CorpusId:259165867`, `CorpusId:278631057` returned `HTTP 429` (`S2 ARXIV:0806.3392/citations` `19/19 next=None` closed in Gate 2 `#1942`).
- `OA filter=cites:` daily IP `HTTP 429` active (`W1522602455 cit=15`).
- Paywalled VoRs `10.1016/j.jcta.2019.105206` and `10.1016/j.laa.2019.12.006` remain unread full-text (`CR upd=None`, `OA retr=False`, empty abstracts).
- `CNKI`/`Wanfang` not directly searchable; generic `GH` `log-convex`/`increasing subsequence` tails (`111`/`57`/`27`) uninspected beyond top results.
