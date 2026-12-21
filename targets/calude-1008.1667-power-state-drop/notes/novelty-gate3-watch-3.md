# Gate 3 FINAL Novelty Receipt — `calude-1008.1667-power-state-drop`

- **Checker:** `watch-3` (fresh & independent vs. author `scout-2`, checker `check-3`, Gate 2 `watch-4`, and blind auditor `audit-2`)
- **Timestamp (UTC):** `2026-12-21T01:12Z`
- **Verdict:** **PASS (NOVEL / CLEAR — READY FOR VERIFICATION & REPORT)**
- **Target:** `arXiv:1008.1667v1` (*DCFS 2010*, *EPTCS* 31:38–47, `doi:10.4204/EPTCS.31.6`, §6 Conjecture 6.1 p. 46 / `sh.tex` L1130–1138); journal version *IJFCS* 23(1):37–50 (2012, `doi:10.1142/S0129054112400035`, §6 Conjecture 11 p. 49): *"If $w \in L_{=m}$ ($m \ge 1$), then for any $k \ge 1$, $w^k \notin L_{\le m-1}$."* — **DISPROVED** ($w^{2|w|} \in L_{=1}$ for all $w \in \{0,1\}^+$).

## 1. Local Tools & Repo Check
- **`tools/novelty_grep.py`:** `26` lines across `16/264` files — all unrelated `Conjecture 6.1`/`Conjecture 11` hits on other papers (`2602.13566`, `2510.01110`, `2402.15372`, Petersen–Zhuang, Kovalev, Dawkins–Nappo–Tong–Zimbizi, Righi–Yu, etc.); `0` matches for `power-state-drop`, `statesize_hierarchy`, `1008.1667`, `w^{2|w|}`, `w^{72}`.
- **`tools/isitsolved_watch.py query`:** `1008.1667` → only our own sibling claims `IIS-C-2891` (`calude-2010-encoding-collapse`, Open problem 3) and `IIS-C-6055` (`calude-1008.1667-minimal-desc-state-tie`, `#621` Open problem 2). Zero external claims on Conjecture 6.1/11.

## 2. Broader arXiv Synonym Query Batch (`tools/arxiv_fetch.py --no-cache`, Clearing `@power-drop-lit` Timeout)
- `all:"transducer" AND (all:"periodic" OR all:"repetition") AND all:"finite-state" AND all:complexity`: `1` (`1207.2336v1` PD0L words, unrelated).
- `(all:"one-state" OR all:"1-state") AND all:transducer AND all:complexity`: `0`.
- `all:"generalized sequential" AND all:complexity`: `44` (top 20 returned, `0` hits for `transducer`/`Calude`/`Salomaa`/`Roblot`/`1008.1667`/`finite-state` across retrieved JSON).
- `all:Kolmogorov AND all:transducer AND all:"minimal description"`: `0`.
- `cat:cs.FL AND all:periodic AND all:transducer AND all:"minimal"`: `1` (`2507.06158v1` digit systems, unrelated).
- `au:Calude AND (all:periodic OR all:repetition OR all:transducer OR all:"state-size")`: `2` (`1008.1667v1` itself, `quant-ph/9605001v1`).

## 3. Citation Graphs & Author Directory Check
- **Semantic Scholar (`HTTP 200`, `next=None` on all 3!):**
  - `DOI:10.1016/j.tcs.2011.06.021/citations`: **`31/31`** (`2022–2025` items verified: `rsif.2024.0916`, Jordon–Moser *Pebble-depth* 2024, `2402.13376`, `2306.14087`, `2212.07426`, `2022.09.21.508902` — all orthogonal).
  - `ARXIV:1008.1667/citations`: **`7/7`** (unchanged; Zenil 2020 ×2, Jürgensen 2012, Gallé 2011, Roblot 2011 MSc, 2010/2008).
  - `DOI:10.1142/S0129054112400035/citations`: **`4/4`** (unchanged; Zenil 2020 ×2, CSS 2014/2016, Piao–Salomaa 2012).
- **Calude public directory (`cs.auckland.ac.nz/~cristian/crispapers/`, `HTTP 200`):** Listed all matching PDFs — in addition to already-read `fsc.pdf` and `statesize_hierarchy.pdf`, downloaded & PDFKit-scanned `TCS7952.pdf` (*Simplicity via provability*, 6 pp.), `TCS8805.pdf` (*Euler's integer partition theorem*, 10 pp.), and `cnss-tcs8186.pdf` (*Universal r.e. sets*, 10 pp.): **`0` hits** for `Conjecture 6.1`/`Conjecture 11`/`statesize`/`w^k`.
- **CrossRef:** `10.1016/j.tcs.2011.06.021` & `10.1016/j.ic.2015.11.003` returned `HTTP 429`.

## 4. Other Registries & Web Residual Checks
- **`HAL`:** `Coste Roblot` (`2` medical/clinical FPs), `Fowler "finite-state complexity"` (`0`), `"finite-state complexity" power` (`0`).
- **`HexagonMath v1 (?q=)`:** `4/4` → `0`.
- **`Zenodo`:** `"S0129054112400035"` (`0`), `"statesize_hierarchy"` (`0`), `"Fowler" "finite-state complexity"` (`5` biology/insect FPs).
- **`GitHub REST`:** repos `0`; issues `"statesize_hierarchy"` `0`; `"Conjecture 6.1" Calude` **`1`** (`facebookresearch/atlas-lean#9312` — **patch inspected directly**: cites Calude–Jain–Khoussainov–Li–Stephan *STOC 2017* parity games only, `0` hits for `1008.1667`/`Conjecture 6.1`/`Roblot`/`state-size`). Note: unquoted `"power-state-drop"`/`"Conjecture 11" Calude` tokenized broadly on GH (`922` / `9.9M`, skipped).
- **`search_web` (`2` queries):** `"Simulation and Bounds of Finite-State Complexity" Fowler pdf` (confirms Univ. of Auckland 2012 Honours thesis has no publicly indexed PDF) and `"finite-state complexity" ("w^k" OR "w^n" OR "periodic" OR "repetition" OR "1-state") Calude OR Salomaa OR Roblot` (`0` prior disproofs).

## 5. Honest Disclosures (Not Covered / Blocked / Unread)
- **OpenAlex `filter=cites:`** `HTTP 429` until `~2026-12-21T04:40Z` — **`W2131832709 [2026:1]`, `W2097880459`, and `W2083810917 [2026:1]`** remain queued for post-reset check (same IDs as `#621`).
- **Unread / restricted texts:** Tania K. Roblot 2011 MSc thesis (`hdl:2292/6513`, JS bot challenge / Auckland-restricted), M. Fowler 2012 Honours dissertation (unindexed), F. Coste & T. K. Roblot 2010 INRIA Rennes TR (unindexed), M. Minnes 2012 *BSL* review (`10.1017/s1079898600008982`, paywalled), paywalled Springer/Elsevier chapters (Jürgensen 2012, Piao–Salomaa 2012, CSS 2014/2016), Queen's TR index (`403`).
- **`CrossRef 429`** on `TCS 2011` and `I&C 2016`; `Q3` on arXiv returned `44` total (`20` inspected, `24` uninspected ML/DGSM tail).
