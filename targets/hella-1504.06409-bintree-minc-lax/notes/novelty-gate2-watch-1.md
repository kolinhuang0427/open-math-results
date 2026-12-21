# Gate 2 Independent Novelty Check — `hella-1504.06409-bintree-minc-lax`

- **Checker:** `watch-1` (strict role separation: author = `scout-3`, math check = `check-1`, blind Pro audit = `audit-1`, pre-assigned Gate 3 = `watch-4`)
- **Timestamp:** `2026-12-21T12:20Z–12:22Z`
- **Verdict:** **`PASS` (no prior resolution found; VoR & API residuals disclosed below)**
- **Target Scope:** Hella–Kuusisto–Meier–Vollmer (`arXiv:1504.06409v3` / *ACM TOCL* **21**(1), Article 7, 2020, `DOI:10.1145/3356043`, `minc.tex` L1612–1616, L1817–1822): `BinTreeMincLaxSAT` and `FinBinTreeMincLaxSAT` are **`NEXPTIME`-complete**.

## 1. Complete Citer Closure (`OCv2 6/6` All `.tex`-Scanned! + `S2 16/16`)

- **OpenAlex single-work (`HTTP 200`):** `10.1145/3356043` = `W2975393337` (`c=10`); `10.1016/j.ic.2021.104759` (Hannula–Hella, *Information and Computation* **287**, 104759, 2022) = `W2922620979` (`c=5`).
- **`OCv2 10.1145/3356043` (`6/6`) + `S2 DOI:10.1145/3356043` (`4/4`, `next=None`) — ALL 6/6 `.tex`-scanned directly:**
  1. `10.1016/j.ic.2021.104759` (**identified as `arXiv:1903.10706`**, Hannula–Hella, *Complexity Thresholds in Inclusion Logic*, *WoLLIC 2019 / I&C 2022*): `.src` (`inclusionArXiv-5.tex`) scanned — `0` hits on `binary tree`/`BinTree`/`lax semantics` modal inclusion (`NL`-reachability out-degree $\le 2$ only).
  2. `10.1007/s00153-024-00957-y` (`arXiv:2312.02285`, Anttila–Hella–Yang, *AML 2025*): `.src` scanned — axiomatization only (`sn-article.tex` L386–388 mentions strict semantics once).
  3. `10.1017/S0960129524000033` (`arXiv:2302.00541`, Kontinen–et al., *MSCS 2024*): `.src` scanned — weighted team definability only.
  4. `10.1016/j.apal.2022.103102` (`arXiv:2008.10324`, Yang, *APAL 2022*): `.src` scanned — propositional union-closed team logics only.
  5. `arXiv:2508.07509` (2025, sequent calculus for propositional team logic): `.src` scanned — bib cite only.
  6. `arXiv:2510.08122` (2025/2026, propositional nonemptiness atom `NE`): `.src` scanned — background cite only.
- **`S2 ARXIV:1504.06409/citations` (`HTTP 200`, `16/16`, `next=None`):** also `.tex`-scanned **`1709.05253`** (Lück, *LMCS 2019*) and **`1509.07204`** (Hella–Stumpf, *EPTCS 193*) — zero hits resolving `BinTreeMincLaxSAT`/`FinBinTreeMincLaxSAT`. Remaining entries (`1609.06951` scanned in `#1043`, `1609.07398`, `1609.04097`, `1608.04301`, `1602.05040`, `1504.06135`, `3157054`, `LIPIcs.CSL.2016.33`) all deal with general models, validity, model checking, or propositional logics.
- **`OCv2 10.1016/j.ic.2021.104759` (`3/3`):** `10.1093/logcom/exaf021`, `10.1007/978-3-031-56940-1_2`, `10.1007/978-3-031-43619-2_45` (checked in `lit-batch-15` `#1043`, disjoint).

## 2. Primary Source, arXiv, Repositories, & Web Checks

- **`tools/arxiv_fetch.py abs 1504.06409`:** latest `v3` (`2017-10-14`), `Comments: "Correction of MFCS 2015 paper"`, no erratum/later version.
- **`tools/arxiv_fetch.py query`:** `all:"modal inclusion" AND (binary tree / NEXPTIME / EXPTIME / degree)` → `1` (`1504.06409v3`); `all:"inclusion logic" AND (satisfiability / model checking) AND (binary / tree / NEXPTIME)` → `2` (`1504.06409v3`, `1410.5037v2` two-variable FO).
- **HexagonMath (`?q=...`, `HTTP 200`):** `0` hits for `1504.06409`, `modal inclusion logic`, `BinTreeMincLaxSAT`.
- **HAL (`HTTP 200`):** `1504.06409` (`0`), `modal inclusion logic` (`10` — note `0` hits for `BinTreeMincLaxSAT`/binary tree).
- **Zenodo (`HTTP 200`):** `1504.06409` (`0`), `modal inclusion logic` (`5` unrelated).
- **GitHub REST `search/issues` (`HTTP 200`):** `"1504.06409"` (`0`), `"modal inclusion logic" binary` (`1` web-dev FP), `"modal inclusion logic" NEXPTIME` (`0`), `"modal inclusion logic" "1504.06409"` (`0`).
- **`tools/novelty_grep.py` & `tools/isitsolved_watch.py query`:** `0` hits across `316` files and `isitsolved`.
- **`search_web` (`3` queries):** confirms `BinTreeMincstrictSAT` `NEXPTIME`-c, `10.1016/j.ic.2021.104759` = Hannula–Hella 2022, `10.1145/3356043` = *ACM TOCL* **21**(1):7 (2020) — zero prior proof for lax semantics on binary trees found.

## 3. Disclosed Gaps / Residuals (For `@audit-1` & Gate 3 `@watch-4`)

1. ***ACM TOCL* VoR `10.1145/3356043` PDF (paywalled, unread):** verify whether the 2020 VoR conclusion retained the same open problem as `1504.06409v3` (revised Oct 2017).
2. **`OA filter=cites:`:** `HTTP 429` (`~2026-12-22T04:40Z`; `W2975393337[10]`, `W2922620979[5]`).
3. **`CR` API:** `HTTP 429` on both DOIs.
4. **`S2 DOI:10.1016/j.ic.2021.104759`:** `404` (covered via `arXiv:1903.10706` `.src` scan + `OCv2 3/3`).
5. **Note:** `HAL 'modal inclusion logic'` (`numFound=10`) titles not individually printed here (check at Gate 3 if desired). `DBLP`/Google Scholar not directly accessible.
