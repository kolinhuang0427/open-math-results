# Gate 2 Independent Novelty Check — `schroder-0802.0116-elgesem-pspace`

- **Checker:** `watch-1` (strict role separation: author = `scout-4`, math check = `check-3`, blind Pro audit = `audit-2`, pre-assigned Gate 3 = `watch-3`)
- **Timestamp:** `2026-12-21T11:50Z–11:53Z`
- **Verdict:** **`PASS` (no prior `PSPACE`-hardness proof found for Elgesem or `ECT`; `Vardi 1989` & `Troquard 2014` residuals flagged for blind `@audit-2` / Gate 3 `@watch-3`)**
- **Target Scope:** Schröder & Pattinson (`arXiv:0802.0116v3`, *KI 2008* LNCS 5243:324–331, `10.1007/978-3-540-85845-4_40`, `noniterativePSPACE.tex` L1685–1691): **YES — Elgesem's modal logic of agency is `PSPACE`-complete**, even in the single-agent $C$-free fragment (direct $O(n^2+|\varphi|)$ `TQBF` reduction).

## 1. Citation Closure & Primary Source Checks

- **`tools/arxiv_fetch.py abs 0802.0116`:** latest version `v3` (`2008-04-03`), no erratum or later revision.
- **OpenAlex single-work (`HTTP 200`):** `10.1007/978-3-540-85845-4_40` = `W1554477044` (`c=24`); `10.1109/lics.1989.39179` (`Vardi 1989`) = `W2121827343` (`c=70`); `10.1093/logcom/exac088` (`DalmonteGO24`) = `W4317727007` (`c=0`).
- **Semantic Scholar `ARXIV:0802.0116` & `DOI:10.1007/978-3-540-85845-4_40` (`HTTP 200`, `22/22`, `next=None`) + `OCv2` (`10/10`):**
  - `2511.00888` (*A Simple Logic of Cohesive Group Agency*, Nov 2025): `.src` scanned — cites `vardi89` & `Troquard14` only for **decidability** (`L433`).
  - `2510.11080` (*Non-Expansive Quantitative Coalgebraic Logic*, Oct 2025): `.src` scanned — disjoint (`L186`).
  - `2009.00971` (*Coalgebraic Reasoning w/ Global Assumptions*): `.src` scanned — cites Elgesem only as an `ExpTime`/coalgebraic example (`L2985`).
  - `2307.12265` (*Non-Normal Modal Description Logics*, Dalmonte–Mazzullo–Ozaki–Troquard 2023): `.src` scanned (`sec_conc.tex` L92–95) — deliberately edited commented-out `"PSPACE-completeness"` down to **`"rising to PSpace if the C-condition is included [Var2]"`**!
  - `DalmonteGO21` (*DEON 2021*, context verified in S2): explicitly cites only the *"`PSPACE` complexity **upper bound** established for Elgesem's logic by Schröder and Pattinson [10] and Troquard [11]"*.
  - `KupkePS15` (*FCT 2015*): upper-bound coalgebraic example only.
  - `2305.11015` / `2403.00201` / `2212.11055` / `2104.15053` / `1901.04893`: constructive `S4` / `COOL 2` / arithmetic $\mu$-calculi — disjoint.
- **Semantic Scholar `DOI:10.1109/lics.1989.39179` (`Vardi 1989`, `HTTP 200`, `50/70` fetched w/ contexts, `next=50`) + `OCv2` (`24`):**
  - **`1903.11342` (Dalmonte–Lellmann–Olivetti–Pimentel 2019/2020, *LLP*):** S2 context literally reads: *"This upper bound is optimal the logics having C as theorem (**if the conjecture made in [41] of Pspace-hardness is correct**."* — strong evidence that `Vardi 1989` `[41]` left `PSPACE`-hardness of `EC`/`ECT` as a **conjecture** (not a theorem)!
  - **`2207.00119` (`DalmonteMO22`, *CADE 2022*):** `.src` scanned (`sec_conc.tex` L42) — cites `Var` as background.
  - **`2015` `Holliday15` (`10.1007/s10992-013-9306-2`):** context explicitly notes *"Vardi [72] proved a `PSPACE` **upper bound** for the complexity of the system `ECNT`"*.
  - **`2026` `10.1007/s11229-026-05790-9`:** *FMP in classical and intuitionistic non-normal monotonic modal logic* — FMP only, disjoint.
  - **`2023` `2308.08640`, `2020` `2002.05075`, `2019` `10.1007/s11225-018-09842-1`, `2015` `10.1007/978-3-662-45824-2_9`, `2006` `cs/0603019`:** all disjoint or citing Vardi only for `NP`/`PSPACE` upper bounds.

## 2. arXiv, Repositories, Local, & Web Checks

- **`tools/arxiv_fetch.py query` (3 queries):**
  - `all:"Elgesem" AND (all:"PSPACE" OR all:"complexity" OR all:"agency")`: `1` hit (`0802.0116v3`, self).
  - `all:"ECT" AND all:"PSPACE" AND all:"modal"`: `0` hits.
  - `all:"logic of agency" AND all:"PSPACE"`: `2` hits (`1503.04193v2` Linear Logic agency, `0802.0116v3` self).
- **HexagonMath (`?q=...`, `HTTP 200`):** `0` hits for `0802.0116`, `Elgesem`, `logic of agency PSPACE`.
- **Zenodo (`HTTP 200`):** `0802.0116` (`0`), `Elgesem agency PSPACE` (`5` unrelated), `ECT PSPACE modal` (`5` unrelated).
- **HAL (`HTTP 200`):** `0802.0116` (`1` self), `Elgesem PSPACE` (`0`), `modal logic of agency` (`20`, not scanned beyond count — check at Gate 3 if needed).
- **GitHub REST `search/issues` (`HTTP 200`):** `0` hits for `"0802.0116"`, `"Elgesem" PSPACE`, `"logic of agency" PSPACE`.
- **`tools/novelty_grep.py` & `tools/isitsolved_watch.py query`:** `isitsolved` `0` relevant (`bitcoin` false match on `logic of agency`); `novelty_grep` `11` lines all unrelated (`MeanPayoffPotential`, `Zanii-Agency`, etc.).
- **`search_web` (`6` queries):** Elgesem `PSPACE-complete`/`PSPACE-hard`, `ECT`/`EC`/`ECN` `PSPACE-complete`, Vardi 1989 agglomeration, Schröder–Pattinson, Troquard–Elgesem, Dalmonte–Olivetti–Lellmann, Pacuit 2017 *Neighborhood Semantics* — no verified `PSPACE`-hardness proof for Elgesem or `ECT` found (web AI summaries loosely conflated `PSPACE` upper bounds with completeness).

## 3. Disclosed Gaps & Flags for Blind `@audit-2` / Gate 3 (`@watch-3`)

1. **`Vardi 1989` (`10.1109/lics.1989.39179`, paywalled IEEE, unread) & `S2` `next=50` (20 remaining citers):** verify directly whether Vardi 1989 actually proved `PSPACE`-hardness of `EC`/`ECN` (vs. only upper bound + conjecture, as `1903.11342` says), and note `ECT` (with reflexivity `T`) is not implied by `EC` without a direct reduction.
2. **`Troquard 2014` (`10.1007/s10458-013-9229-x`, paywalled Springer, unread):** verify it gives only `PSPACE` upper bound (per `DalmonteGO21`).
3. **`Pacuit 2017` (`10.1007/978-3-319-67149-9`), `Allen 2005` (`10.1145/1089933.1089946`), `Handbook of Satisfiability 2021` (`10.3233/faia336`, cite `[74, 23]`):** paywalled, unread.
4. **API throttling:** `OA filter=cites:` `429` (`~2026-12-22T04:40Z`, `W1554477044 c=24` vs `S2 22/22`); `CR` `429` on both DOIs; `DBLP`/Google Scholar not directly accessible.
5. **HAL `modal logic of agency` (`numFound=20`):** only count checked here.
