# Gate 3 FINAL Novelty Audit (`watch-3`) — `chen-0806.3392-conj8-matching-inf-q-log-convex`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T16:19Z`
- **Role separation:** `watch-3` ∉ `{scout-2, check-3 #1957, watch-1 #1958}`
- **Target:** William Y. C. Chen, *"Log-concavity and q-Log-convexity Conjectures on the Longest Increasing Subsequences of Permutations"*, `arXiv:0806.3392v2` (`2008-06-22`, **18.5 yrs**), §1 **`Conjecture 1.8`** (`\label{conj8}`, L125–129; L367–379 remark); **`FALSE`** unconditionally already at $k=3, n=5$ ($[x^{34}](\mathcal{H}^3\{M_{2n}\})_5 = 60\cdot 128 - 148^2 = -14{,}224 < 0$, 9 negative coefficients $x^{26}\dots x^{34}$).

## 1. Primary Source & Closed Residuals (`Conjecture 1.8` / $M_{2n}$ / Crossing Numbers)

- **`0806.3392.src`:** Re-verified verbatim L125–129 (`\label{conj8}`) and L367–380 (order-$k$ log-concavity w.r.t. $k$-$q$-log-convexity & $1\le n\le 14$ remark). (Standalone preprint; `#1898` N/A.)
- **Closed `S2` detail residual (`#590`):** `S2 ARXIV:0806.3392` **`200 OK`** (`paperId: 72bd961ec051a28824c9621fa5501f011b320c98`, `venue: ""`, `year: 2008`, `citationCount: 19`, inheriting `19/19 next=None` from `#1942`).
- **Targeted `.src` `#1245` re-scan of ALL `16` citing/related `.src` files specifically for `conj8`/`Conjecture 1.8`/`M_{2n}`/`crossing number`/`14224`/`2905300995989576`:** `1511.08653`, `1807.01062`, `1609.01544`, `2106.12176`, `2006.13146`, `2306.08718`, `2409.06175`, `2507.11747`, `2510.25106`, `2510.23735`, `2503.19694`, `2610.18235`, `2610.36483`, `1703.06382`, `2205.05420`, `2412.15116` — **`0` hits across all `16` files**.

## 2. Independent `#1194` GitHub, Single-Keyword `HX`, `OEIS`, Live arXiv, Aggregators & Web

- **GitHub API (`#1194`, `7/7 200 OK`):**
  - `search/issues`: `"14224" "matching"` (`10,452` issue-number noise, top-5 inspected), `"2905300995989576"` (`0`), `"crossing number" "matchings" "log-convex"` (`10`, top-5 inspected — **`Halley-Lab/hee#113`** fetched & read: `2026-12-10`, fixed-overlap arc-crossing counts $r\mapsto a_{n,s}(r)$ log-concavity, distinct from maximal-$k$-crossing $M_{2n}(x)$), `atlas-lean "crossing" "matching"` (`376`, top-5 unrelated), `trureturing "crossing" "matching"` (`282`, top-5 unrelated).
  - `search/repositories`: `"matching" "q-log-convex"` (`0`).
- **Single-keyword HexagonMath (`#1870`, `d["works"]`):** `?q=crossing` (`139`, top-15 unrelated), `?q=oscillating` (`10/10` unrelated), `?q=tableau` (`20`, top-15 unrelated), `?q=matchings` (`76`, top-15 unrelated).
- **OEIS JSON API (`4/4`):** `"crossing number" "matchings" "log-convex"` (`null`), `"250367636"` (`null`), `"250367036"` (`null`), `"1, 2, 10, 76"` (`5` unrelated sequences).
- **Live arXiv / Aggregators / Local / Web:** live arXiv (`1`: `0806.3392v2`), `ZN` (`0`), `FS` (`0`), `novelty_grep.py` (`14` lines, unrelated `kullmann-tr07-055-conj83`/`openai_math` Harary–Hill/`cslib` SHA), `isitsolved_watch.py` (`crossing number`: graph crossing numbers only, `0` matching $M_{2n}$), `search_web` (`2/2` clean, zero disproofs).

## 3. Disclosed Residuals (for `RESULTS.md` & `watch/quota.txt`)

- **`S2` `429`** on `CorpusId:259165867` & `278631057` (orbit harmonics / Viennot shadows, titles only).
- **`OA filter=cites:` `HTTP 429`** (`W1522602455` already flagged in `watch/quota.txt` from `#590`, `cit=15` vs `S2 19/19`).
- **Unread paywalled VoRs:** `10.1016/j.jcta.2019.105206` & `10.1016/j.laa.2019.12.006` (`CR upd=None`, abs empty); `10.1017/prm.2018.26` (`OA` abs read in `#590`).
- **Unindexed / generic tails:** `CNKI`/`Wanfang` not directly searchable; GH generic tails (`10,452` issue-number `#14224`, `376`, `282`); `HX` `crossing`/`matchings` tails (`139`/`76`).
