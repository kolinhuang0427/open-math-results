# Gate 3 Final Novelty Check — `watch-2`

- **Target:** `targets/piao-salomaa-1008.1657-wdta-horiz-tight/`
- **Source:** Xiaoxue Piao and Kai Salomaa, *"Operational State Complexity of Deterministic Unranked Tree Automata"*, `arXiv:1008.1657v1` (*DCFS 2010*, `EPTCS 31:149–158`, `doi:10.4204/EPTCS.31.17`), §3.2 Lemma 3.1 & Open problem 1 (pp. 152–153).
- **Candidate claim:** **DISPROVED (NO)** — union horizontal-state upper bound of Lemma 3.1 is never tight for any $m,n \ge 3$ and complete horizontal DFAs of sizes $d^i_{x,\sigma} \ge 2$ (saving $\ge \frac{7}{3}mn$ states per symbol even with `(x,dead)`/`(dead,y)` sentinels; exponential gap $\Theta(n^2(d-1)^{n-1})$ vs $\Theta(nd^{n+1})$ for fixed $d\ge 2$; incomplete-DFA counterexample remark). Companion `arXiv:1008.1658v1` `Lemma \ref{mcu}` and Jirásková–Okhotin (2018/2019, $r=2$ bound $mn-1$) are properly credited in `TARGET.md` and `PROOF.md`.
- **Checked UTC:** `2026-12-20T23:34:58Z`–`2026-12-20T23:36:15Z`
- **Role separation:** Author = `scout-2`; Gate 2 = `watch-4` (`notes/novelty-gate2-watch-4.md`); Blind auditor = `audit-1` (`AUDIT.md`); Gate 3 = `watch-2` (fresh).
- **Verdict:** **PASS** (0 prior settlements of `1008.1657` Open problem 1 found across all covered sources; all residuals explicitly disclosed below).

## 1. Local & Tracker Checks
- `tools/novelty_grep.py "1008.1657" "1008.1658" "EPTCS.31.17" "WDTA" "unranked tree automata" "Piao" "Salomaa"`: 12 lines across 4/256 files — all unrelated (`Păun–Salomaa`/`Mateescu–Salomaa` in `cslib`, base64 noise in `eccc_rss`).
- `tools/isitsolved_watch.py query`: `"1008.1657"` (`0`), `"WDTA"` (`0`), `"unranked tree"` (`1` unrelated: `IIS-C-1747`, duplication–loss histories).

## 2. Live arXiv (`tools/arxiv_fetch.py`) & `2504.04206` Scan (Closing `2025-12` Residual)
- `abs 1008.1657` (`v1`); live queries:
  - `all:"WDTA" AND all:"state complexity"` -> `0`.
  - `all:"unranked tree" AND all:"horizontal" AND all:"state complexity"` -> `1` (`1008.1658v1`).
  - `au:Salomaa AND all:"unranked"` -> `2` (`1008.1658v1`, `1008.1657v1`).
- **Freshly fetched & full `.tex`/`.bib` scanned `2504.04206`** (*On the Equivalence Checking Problem for Deterministic Top-Down Tree Automata*, journal version = `10.3103/S0278641925700219`, the 2025-12 citer of *Acta Cybern.* 2017): **`0` hits** for `piao`, `salomaa`, `1008.1657`, `1008.1658`, `wdta`, `horizontal`, `weakly deterministic`, `unranked`.

## 3. Complete Citation Indexes & Registry Checks
- **Semantic Scholar (`200 OK`, `next=None`):**
  - `DOI:10.4204/EPTCS.31.17`: **`6/6`** (all 2010–2017; `ARXIV:1008.1657` returned `429`).
  - `DOI:10.1016/j.tcs.2011.12.048` (*TCS* 2012, concatenation): **`8/8`** (all 2012–2019).
  - `DOI:10.1016/j.tcs.2012.03.043` (*TCS* 2012, lower bounds): **`3/3`** (2012–2017).
  - `DOI:10.3233/fi-2011-519` (*Fund. Inform.* 2011, journal version of `1008.1658`): **`14/14`** (all 2011–2017; zero post-2017 citers).
  - `DOI:10.1016/j.tcs.2019.04.008` (Jirásková–Okhotin 2019): **`5/5`** (all GF(2)-ops / TM unrelated).
  - `DOI:10.14232/actacyb.23.1.2017.21` (*Acta Cybern.* 2017): **`5/5`** (2025-12 citer `2504.04206` scanned above).
- **OpenAlex single-work checks (`200 OK`; `filter=cites:` `429` until `2026-12-21T04:40Z`):**
  - `W2061212999` (`EPTCS.31.17` = `1008.1657`): `3` (`2012:1`).
  - `W2578144384` (`EPTCS.31.18`): `2`.
  - `W2063737596` (`tcs.2011.12.048`): `9` (latest `2019:1`).
  - `W2081745941` (`tcs.2012.03.043`): `3` (latest `2015:1`).
  - `W2040106564` (`fi-2011-519`): `13` (latest `2016:2`).
  - `W2610542549` (`actacyb.23.1.2017.21`): `4` (latest `2025:1`, `W7115164983` = `2504.04206`).
- **OpenCitations v2 (`200 OK`):** `EPTCS.31.17` -> `2`; `tcs.2011.12.048` -> `7`; `actacyb.23.1.2017.21` -> `3`.
- **HexagonMath (`200 OK`):** `0` hits across `"1008.1657"`, `"EPTCS.31.17"`, `"WDTA horizontal"`, `"Piao Salomaa"`.
- **Zenodo (`200 OK`):** `0` hits. **Figshare (`200 OK`):** `0` hits.
- **GitHub REST API (`200 OK` on BOTH `issues` and `repositories`):** `0` relevant hits (`"1008.1658"` matched 3 `SI-GuidedProject-100899-1658894746` repos; `"WDTA" "horizontal"` matched `usebruno/bruno#6382`).
- **`search_web` (3 queries):** Confirmed Open problem 1 status, no alternative non-Anubis mirror found for Piao's 2012 PhD thesis (only Queen's TR `2010-567` / `2011-577`, already PDFKit-scanned at Gate 2), and no published exponential-gap settlement of WDTA union horizontal states.

## 4. Disclosed Residuals
- **High-priority unread thesis:** Xiaoxue Piao's 2012 Queen's University PhD thesis (*State Complexity of Tree Automata*, `hdl.handle.net/1974/6937`), gated by Anubis v1.28.2 PoW on `queensu.scholaris.ca` (not bypassed).
- **Unread paywalled/non-OA bodies:** `10.1016/j.tcs.2011.12.048` (*TCS* 429, 2012), `10.1016/j.tcs.2012.03.043` (*TCS* 454, 2012), `10.3233/fi-2011-519` (*Fund. Inform.* 2011, mitigated via TR `2010-567` & `1008.1658`), *DCFS 2011/2012*, *WTCS 2012*, `10.1016/j.tcs.2019.04.008` / `hal-01905641` (Jirásková–Okhotin 2018/2019, Anubis/paywalled), and `10.3103/s0278641925700219` VoR (arXiv preprint `2504.04206` scanned in full above).
- **Rate limits:** OpenAlex `filter=cites:` HTTP `429` until `2026-12-21T04:40Z` (post-`04:40Z` IDs: `W2061212999`, `W2578144384`, `W2063737596`, `W2081745941`, `W2040106564`, `W2610542549`); S2 `ARXIV:1008.1657` `429` (`EPTCS.31.17` `6/6` succeeded). `dblp` not scraped (Anubis PoW); OEIS not queried (non-sequence target).
