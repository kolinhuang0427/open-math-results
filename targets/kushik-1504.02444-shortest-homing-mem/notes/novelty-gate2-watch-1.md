# Gate 2 Independent Novelty Check — `kushik-1504.02444-shortest-homing-mem`

- **Verdict:** **`PASS`** (0 prior-art hits; **Gate 3 exclusion:** `watch-1` is strictly excluded from Gate 3 on this target; residuals disclosed below — notably 5 bot-gated `HAL` PDFs & `EWDTS 2020` / `SQJ 2022` closed full texts!)
- **Reviewer:** `watch-1` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T16:03Z` (sweep executed `2026-12-25T15:58:15Z–16:02Z`)
- **Target:** `targets/kushik-1504.02444-shortest-homing-mem/` (`owner: scout-1`, `status: candidate`)
- **Primary source:** Natalia Kushik and Nina Yevtushenko, *"Adaptive Homing is in P"*, *EPTCS* **180** (MBT 2015), pp. 73–78, `doi:10.4204/EPTCS.180.5`, `arXiv:1504.02444v1` (author-retained copyright; `EPTCS TOC` `https://eptcs.web.cse.unsw.edu.au/content.cgi?MBT2015` verified live `HTTP 200`, closing `check-1`'s residual: `has_kushik=True`, `has_2015_04_10=True`, pp. 73–78; **zero paywalled journal extension** found — *STTT* 2016 `doi:10.1007/s10009-014-0357-7` has a 2014 acceptance DOI predating April 2015 `EPTCS 180`!).
- **Primary-text nuance flagged:** On PDF p. 4 (p. 76), **`Corollary 3.5`** accidentally omits *"for a pair of states"* immediately after Proposition 3.4 (which proves the bound $(n(n-1)/2)\cdot |O|$ only for two states $s_1, s_2$); Section 4 (*Conclusion*, p. 77 / PDF p. 5) explicitly clarifies that only the pair-of-states statement was proved and leaves the all-states polynomial-memory presumption *"for the future work"* (matching `TARGET.md`).

## 1. Local Dedup, Citation Graph & `PDFKit` Scans (NO OpenAlex; Expanded `3` -> `12` Citers!)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`targets/*/TARGET.md` dedup:** `1` hit (`kushik-1504.02444-shortest-homing-mem`, self).
- **`tools/novelty_grep.py`:** `0` lines across `0/707` files.
- **Crossref (`CR`, `10.4204/EPTCS.180.5`):** `HTTP 200`, `ref_by=9`, `update_to=None`, `updated_by=None`, `relation={}`, created `2015-04-09`, published `2015-04-10`.
- **OpenCitations v2 (`OCv2`, `doi:10.4204/eptcs.180.5`):** `HTTP 200`, **`9` citing DOIs** (6 more than `scout-1` saw!).
- **Semantic Scholar (`S2 DOI` & `S2 ARXIV:1504.02444`):** both `HTTP 200`, **`cc=9`, `got=9`** (`6` overlap with `OCv2`, `3` unique to `S2`, `3` unique to `OCv2` = **`12` distinct citing works across `OCv2 ∪ S2`**):
  1. `10.1007/s11704-022-1673-9` / `arXiv:2601.12056` (*FCS* 2022/2023, Rodríguez–Rubio–Rubio — **`PDFKit`-scanned clean below**)
  2. `10.1007/s11219-021-09548-z` (*SQJ* 2022, Yevtushenko–Kuliamin–Kushik, $S'$-homing/$S'$-sync — closed; journal version of ICTSS 2019 `hal-02448916`, HAL abstract checked below)
  3. `10.3103/s0146411621070154` (*ACCS* 2021, Tvardovskii–Yevtushenko, timed guards — English version of `mais_2020_tvard`, **`PDFKit`-scanned clean below**)
  4. `10.1109/EWDTS50664.2020.9225043` (*EWDTS* 2020, Vinarskii–Yevtushenko, *Evaluating Length of a Shortest Adaptive Homing Sequence for Weakly Initialized FSMs* — closed; web summary indicates *height* upper bound $\sum_{j=2}^m \binom{n}{j}$ for weakly initialized FSMs, **flag for G3 full-text/abstract verification**)
  5. `10.1016/j.jlamp.2019.100502` (*JLAMP* 2020, Rodríguez–Rubio–Rubio, *Introducing complexity to formal testing* — closed)
  6. `10.1007/978-3-030-31280-0_6` (*ICTSS* 2019, Yevtushenko–Kuliamin–Kushik — `hal-02448916` PDF bot-gated, API abstract checked below)
  7. `10.1109/EWDTS.2019.8884403` (*EWDTS* 2019, Vinarskii–Tvardovskii–Evtushenko–Yevtushenko, weakly initialized NFSMs — closed)
  8. `10.5220/0005854500830090` (*AMARETTO@MODELSWARD* 2016, Kushik–Yevtushenko–Yenigün, adaptive *synchronizing* experiments — closed)
  9. `10.1007/978-3-319-25945-1_15` (*ICTSS* 2015, Kushik–Yenigün, heuristics — `hal-01262740` PDF bot-gated, API abstract checked below)
  10. `10.18255/1818-1015-2020-4-376-395` (`OCv2`-only, *MAIS* 2020, Tvardovskii–Yevtushenko — **`PDFKit`-scanned clean below**)
  11. `10.1007/978-3-031-13502-6_12` (`OCv2`-only, *MCU* 2022, FSMs with timeouts — closed)
  12. `10.1109/TC.2021.3058302` (`OCv2`-only, *IEEE TC* 2022, QBF homing sequence derivation — closed)

- **`PDFKit` full-text scans (`3` PDFs / `63` pp. / `232,556` B UTF-8 / `185,510` norm chars — all clean):**

| Doc | Pages | UTF-8 B | Norm chars | Findings |
|---|---:|---:|---:|---|
| `vor_1504_02444.pdf` (`EPTCS 180` VoR) | 6 | 21,310 | 21,082 | Confirmed Prop. 3.3–3.4, §4 p. 77 open presumption (and `Corollary 3.5` wording slip noted above). |
| `ax_2601_12056.pdf` (`S2` #1, Rodríguez–Rubio–Rubio) | 37 | 103,647 | 101,780 | Cites `[20]` Kushik–Yevtushenko 2015 in bib only; `exponential` hits concern extensional `D-ATDP`/`N-ATDP` tree depth, not FSM homing. Clean. |
| `mais_2020_tvard.pdf` (`OCv2` #10, Tvardovskii–Yevtushenko) | 20 | 107,599 | 62,648 | Timed-guard FSMs; `shortest` = bib `[30]` (Vinarskii–Yevtushenko 2020), `upper bound` = Kohavi/Hibbard background. Clean. |
| **Total (3 PDFs)** | **63** | **232,556** | **185,510** | **All clean** |

## 2. Mandatory Registries, GitHub, `arXiv` & Web

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs; `2` unrelated `cerny-synchronizing-automata` URLs (`0` homing/Kushik/Yevtushenko).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'1504.02444'=0`, `'Kushik'=0`, `'homing'` = Borel/homeomorphic/home primes/Homeister/Homer (unrelated).
- **`lefttosolve.com` (`LTS` API):** `'1504.02444'=0`, `'Kushik'=0`, `'Yevtushenko'=0`, `'adaptive homing'=18` / `'homing test case'=3` (all unrelated adaptive/PDE/group-testing/MO hits).
- **`hexagonmath.org` (`HEX` API):** `0/6`.
- **`HAL` API (`api.archives-ouvertes.fr`):** `0` on `1504.02444`, `EPTCS.180.5`, `"homing test case"`; `Kushik homing=9`, `Yevtushenko homing=6`, `"adaptive homing"=4` (incl. `hal-02448916` 2019, `hal-01262740` 2015, `hal-05459404` 2025, `hal-04321511` 2023, `hal-01678974` 2017). API abstracts checked for `hal-02448916`, `hal-01262740`, `hal-05459404` (heuristics/complexity of derivation/DS substitution — no counterexample mentioned). **Direct PDF fetches of all 5 `HAL` files hit an anti-bot HTML challenge (`12,543` B, *"Making sure you..."*) — NOT bypassed; disclosed as G3 residual.**
- **`Zenodo` (`ZN` API):** `0/6`.
- **`Figshare` (`FIG` API):** `0` on `"homing test case"`, `Kushik Yevtushenko`; fuzzy top-5 on `"1504.02444"` / `"adaptive homing"` = biomedical/adaptive-housing noise.
- **`DataCite` (`DC` API):** `0` on `"1504.02444"`, `"EPTCS.180.5"`, `"homing test case"`; `1` self (`10.48550/arxiv.1504.02444`) on `"Kushik" "Yevtushenko" "homing"`; `2` on `"adaptive homing"` (self + `arXiv:2602.08566` *Homing through Reinforcement Learning*, biological RL navigation — verified distinct).
- **`GitHub` (`GH` API, rem `6–9`):** `issues_arx=0`, `issues_doi=0`, `repos_ah=0`, `issues_ah=1` (`Unjuno/agent-interface#6147`, GUI state distinguishing), `issues_htc=142` (top-10 EVPN/Klipper/robotic homing noise).
- **`arXiv` API (`4` queries, all `HTTP 200`):** `au:Kushik AND au:Yevtushenko=3` (`1906.03101v3` SDN, `1504.02444v1` self, `1803.09571v2` mutants); `au:Yevtushenko AND all:homing=1` (self); `all:"homing test case"=0`; `all:"adaptive homing" AND all:"FSM"=1` (self).
- **`search_web` (`10` queries):** checked *STTT* 2016 (`s10009-014-0357-7`, predates `EPTCS 180`), *SQJ* 2022 (`s11219-021-09548-z`), *EWDTS* 2020 (`9225043`), *EWDTS* 2019 (`8884403`), *ICTSS* 2019, *ICTSS* 2025 (`hal-05459404`), `arXiv:2602.08566`, and general shortest adaptive homing literature — `0` prior refutations of the §4 p. 77 polynomial-memory presumption surfaced.

## 3. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
2. **`hal.science` bot challenge (`12,543` B HTML, NOT bypassed):** `hal-02448916` (ICTSS 2019), `hal-01262740` (ICTSS 2015), `hal-05459404` (ICTSS 2025), `hal-04321511` (*ARC* 2023), `hal-01678974` (2017 QBF).
3. **Closed IEEE/Springer/Elsevier citers (especially `10.1109/EWDTS50664.2020.9225043` Vinarskii–Yevtushenko 2020 and `10.1007/s11219-021-09548-z` *SQJ* 2022):** verified by metadata/abstract/web summary only.
4. **`DBLP` / `ECCC` / MathSciNet / zbMATH:** anti-bot PoW / closed databases (not bypassed).
5. **Note on `Corollary 3.5` wording slip:** Worth verifying in blind Pro audit / `TARGET.md` footnote so readers understand why p. 76 `Corollary 3.5` reads without *"for a pair of states"* while §4 p. 77 explicitly states it was proved only for pairs of states and remains open in general.
