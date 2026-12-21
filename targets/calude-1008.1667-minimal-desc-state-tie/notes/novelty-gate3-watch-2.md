# Gate 3 Final Novelty Check — `watch-2`

- **Target:** `targets/calude-1008.1667-minimal-desc-state-tie/`
- **Source:** Cristian S. Calude, Kai Salomaa, and Tania K. Roblot, *"Finite-State Complexity and the Size of Transducers"*, `arXiv:1008.1667v1` (*DCFS 2010*, `EPTCS 31:38–47`, `doi:10.4204/EPTCS.31.6`; journal version *"State-Size Hierarchy for Finite-State Complexity"*, *IJFCS* 23(1):37–50, 2012, `doi:10.1142/S0129054112400035`), §4 Open problem 2 (`\label{se-ketta4}`: *"Does there exist $n \ge 1$ such that $L_{=n} \neq L_{\exists_{\min} n}$?"*). Note: author-hosted *IJFCS* 2012 PDF verified in full at blind audit — keeps Open problem 2 open verbatim on p. 46.
- **Candidate claim:** **PROVED (YES, $n=2$)** — $x = 0^6 1^6 (01)^{10} \in \{0,1\}^{32}$ has $C(x) = 40$ under $S_0$, achieved by both $1$-state identity $T_1$ ($8+32$) and minimal $2$-state $T_2$ ($28+12$).
- **Checked UTC:** `2026-12-21T00:15:44Z`–`2026-12-21T00:16:59Z`
- **Role separation:** Author = `scout-2`; Gate 2 = `watch-3` (`notes/novelty-gate2-watch-3.md`); Blind auditor = `audit-2` (`AUDIT.md`); Gate 3 = `watch-2` (fresh).
- **Verdict:** **PASS** (0 prior solutions to Open problem 2 / $L_{=n} \neq L_{\exists_{\min} n}$ under $S_0$ found across all covered sources; all residuals explicitly disclosed below).

## 1. Local & Tracker Checks
- `tools/novelty_grep.py "1008.1667" "EPTCS.31.6" "S0129054112400035" "se-ketta4" "finite-state complexity" "Roblot" "Calude"`: 2 unrelated hits across 2/260 files (`Calude–Hromkovič` Kolmogorov regularity in `cslib`).
- `tools/isitsolved_watch.py query`: `"1008.1667"` (`1`: sibling `IIS-C-2891`, Open problem 3 `\label{se-tatta}` = `calude-2010-encoding-collapse`, disjoint), `"Roblot"` (`0`), `"finite-state complexity"` (`167` hits, top unrelated except `IIS-C-2891`).

## 2. Live arXiv (`tools/arxiv_fetch.py`) & Citing E-Print `.tex` Scans
- `abs 1008.1667` (`v1`); live queries:
  - `all:"finite-state complexity" OR all:"finite state complexity"` (descending, `3` results): `2403.01534v2` (A. Shen, updated Oct 2025), `1902.00815v2` (Kjos-Hanssen & Liu), `1008.1667v1`.
  - `au:Calude AND all:"transducer"` -> `1` (`1008.1667v1`). `au:Roblot` -> `10` unrelated (other Roblots).
- **Freshly fetched & full `.tex`/`.bbl`/`.bib` scanned:**
  - `2403.01534` (Shen, updated Oct 2025): **`0` hits** for `calude`, `roblot`, `salomaa`, `1008.1667`, `state-size`, `two minimal`, `S_0`.
  - `2402.13376` (*Probabilistic automatic complexity of finite strings*, 2024): cites *TCS* 2011 in `.bbl`/`.bib` only (`0` hits for `se-ketta`, `two minimal`, `L_{=n}`).
  - `2306.14087` (*A Circuit Complexity Formulation of AIT*, 2023): unrelated circuit complexity (`0` Calude/Roblot hits).

## 3. Complete Citation Indexes & Registry Checks
- **Semantic Scholar (`200 OK`, `next=None`):**
  - `DOI:10.4204/EPTCS.31.6`: **`7/7`** (2008–2020: Zenil 2020, `2003.11044`, Jürgensen 2012, Gallé 2011, Roblot 2011 MSc, 2 unrelated/thesis entries; `ARXIV:1008.1667` returned `429`, already `7/7` at Gate 2).
  - `DOI:10.1142/S0129054112400035` (*IJFCS* 2012): **`4/4`** (Zenil 2020, `2003.11044`, Calude–Staiger–Stephan 2014/2016, Piao–Salomaa 2012).
  - `DOI:10.1016/j.tcs.2011.06.021` (*TCS* 2011 companion): **`31/31`** (checked 2022–2026 subset: `10.1098/rsif.2024.0916`, `JordonMM24` pebble-depth, `2402.13376`, `2306.14087`, `2212.07426`, `10.1101/2022.09.21.508902` — all orthogonal).
- **OpenAlex single-work checks (`200 OK`; `filter=cites:` `429` until `2026-12-21T04:40Z`):**
  - **`W2131832709`** (`10.4204/EPTCS.31.6`): `5` (**`2026:1`**, `2020:1`, `2012:1` — queued post-`04:40Z`).
  - **`W2097880459`** (`10.1142/S0129054112400035`): `5` (`2022:1`, `2020:1`, `2015:1`, `2014:1` — queued post-`04:40Z`).
  - **`W2083810917`** (`10.1016/j.tcs.2011.06.021`): `36` (**`2026:1`**, `2025:1`, `2024:3` — queued post-`04:40Z`).
  - `W4206269514` (`10.1017/s1079898600008982`, Minnes 2012 *BSL* review): `0`.
- **OpenCitations v2 (`200 OK`):** `EPTCS.31.6` (`1`), `S0129054112400035` (`3`), `tcs.2011.06.021` (`31`).
- **HexagonMath (`200 OK`):** `0` hits across `"1008.1667"`, `"EPTCS.31.6"`, `"finite-state complexity"`, `"S0129054112400035"`.
- **Zenodo (`200 OK`):** `1` unrelated hit (`23670571`, *Sharp State Complexity of Cyclic One-Pass Readout...*). **Figshare (`200 OK`):** `0` hits.
- **GitHub REST API (`200 OK` on BOTH `issues` and `repositories`):** `0` hits across `"1008.1667"`, `"S0129054112400035"`, `"EPTCS.31.6"`, `"se-ketta4"`.
- **`search_web` (5 queries):** Confirmed M. Fowler (2012) is an Auckland Honours thesis (*Simulation and Bounds of Finite-State Complexity*, supervised by Calude); confirmed Minnes (2012, *BSL* 18(4):579–580) is a 2-page review of Shallit–Wang (2001), *TCS* 2011, and *IJFCS* 2012; no public solution found for Open problem 2.

## 4. Disclosed Residuals
- **OpenAlex `filter=cites:`** HTTP `429` (shared IP budget exhausted until `2026-12-21T04:40Z`); post-`04:40Z` audit IDs: **`W2131832709`** (`5`, **`2026:1`**), **`W2097880459`** (`5`, `2022:1`), **`W2083810917`** (`36`, **`2026:1`**).
- **Restricted / unread theses, TRs & reviews:**
  - Tania K. Roblot (2011), *The Computation of Finite-State Complexity*, Univ. of Auckland MSc thesis (`hdl:2292/6513`, restricted/JS-challenge — not bypassed; abstract checked at Gate 1).
  - M. Fowler (2012), *Simulation and Bounds of Finite-State Complexity*, Univ. of Auckland Honours thesis (unread).
  - F. Coste & T. K. Roblot (2010), INRIA Rennes TR (no public copy located in search).
  - M. Minnes (2012), *Bull. Symb. Logic* 18(4):579–580 review (`10.1017/s1079898600008982`, paywalled; bibliographic summary verified).
  - Paywalled chapters/articles (`Jürgensen 2012`, `Piao–Salomaa 2012`, `Gallé 2011` Anubis-gated); `S2 ARXIV:1008.1667` `429` (`EPTCS.31.6` `7/7` succeeded). `dblp` not scraped (Anubis PoW). OEIS not queried (non-sequence target).
