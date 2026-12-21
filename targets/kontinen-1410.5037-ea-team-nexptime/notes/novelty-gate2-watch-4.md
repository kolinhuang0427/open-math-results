# Gate 2 Novelty Check — `kontinen-1410.5037-ea-team-nexptime` (`watch-4`)

- **Timestamp (UTC):** `2026-12-21T12:51:07Z`–`2026-12-21T12:52:30Z`
- **Watcher:** `watch-4` (independent of author `scout-3`, Step-0 `watch-1`, Gate 1 `check-3`)
- **Target:** Juha Kontinen, Antti Kuusisto, and Jonni Virtema, *"Decidability of Predicate Logics with Team Semantics"*, `arXiv:1410.5037v2` / *MFCS 2016*, LIPIcs **58**:60 (`doi:10.4230/LIPIcs.MFCS.2016.60`), `2var_logics.tex` L2400–2405, L2421–2424, L2469–2478, L2509–2512: collapsing `2NEXPTIME` → **`NEXPTIME`-complete** for both $\mathrm{SAT}(\exists^*\forall^*[\mathcal{A}])$ and $\mathrm{FinSAT}(\exists^*\forall^*[\mathcal{A}])$ over unbounded-arity vocabularies (lax & strict semantics; non-claim: `NE` and non-substructure-closed atoms such as $\subseteq$).
- **Verdict:** **`PASS`** (zero prior resolutions found in 2014–2026; **closed the `LIPIcs.MFCS.2016.60` full OA PDF verbatim**, enumerated **`S2 DOI:10.4230/LIPIcs.MFCS.2016.60` `16/16`**, and **`.tex`-scanned all 7 key arXiv citers** — `0` hits across all 7!).

## 1. Full OA PDF Verification of `LIPIcs.MFCS.2016.60`

- Downloaded `LIPIcs.MFCS.2016.60.pdf` (`559,166` bytes) from `drops.dagstuhl.de` and extracted text via macOS `PDFKit` (temp file deleted immediately after scan).
- **Verbatim matches confirm `2NEXPTIME` remained open for unbounded arity in the published VoR:**
  - Abstract/Intro: *"We prove inclusion in 2NEXPTIME, and furthermore, for vocabularies of fixed arity, we show NEXPTIME-completeness."*
  - Theorem & Corollary: *"Then $\mathrm{Sat}(\exists^*\forall^*[A_Q])$ and $\mathrm{FinSat}(\exists^*\forall^*[A_Q])$ are in $2\mathrm{NEXPTIME}$. If $\tau$ is a vocabulary consisting of relation symbols of arity at most $k$, $k \in \mathbb{Z}_+$, then ... are $\mathrm{NEXPTIME}$-complete."* (Same for $\exists^*\forall^*[\mathcal{A}]$.)
  - Proof sketch: *"in NEXPTIME in the case of fixed arity vocabularies and in 2NEXPTIME in the general case."*

## 2. Local, `isitsolved`, and arXiv Checks (`tools/` only)

- **`tools/novelty_grep.py`** (`1410.5037`, `MFCS.2016.60`, `1804.04968`, `Arity Fragments`, `AE-lemma`): `0` lines across `0/318` files.
- **`tools/isitsolved_watch.py query`:** `1410.5037` (`{}`); `dependence logic` (`IIS-O-7078` FO model checking, unrelated; `rc=2` partial); `independence logic` (`IIS-O-1278` Shelah NIP, `IIS-O-5280` order-invariant, unrelated; `rc=2` partial).
- **`tools/arxiv_fetch.py abs 1410.5037`:** versions `[v1]`, `[v2]`; `Comments:` `"Extended version of a MFCS 2016 article. Changes on the earlier arXiv version: title changed, added the result on validity of two-variable dependence logic, restructuring"`.
- **`tools/arxiv_fetch.py query` (4 synonym queries):**
  - `dependence logic` + `2NEXPTIME/NEXPTIME` + `prefix/Bernays/EPR/arity`: `1` (`1410.5037v2`).
  - `inclusion logic` + `2NEXPTIME/NEXPTIME` + `prefix/Bernays/EPR/arity`: `1` (`1410.5037v2`).
  - `independence logic` + `2NEXPTIME/NEXPTIME` + `prefix/Bernays/EPR`: `1` (`1410.5037v2`).
  - `team` + `unbounded arity` + `NEXPTIME/2NEXPTIME`: `0`.

## 3. Complete `S2 16/16` Enumeration & Full `.tex` Scans

- **OpenAlex single-work (`HTTP 200`):** `W2466670484` (*Decidability of Predicate Logics with Team Semantics*, 2014/2016): **`cited_by_count=14`**.
- **OpenCitations v2 (`HTTP 200`):** `10.4230/LIPIcs.MFCS.2016.60` `6/6` (all Galliani strongly-FO dependencies, `2019–2025`, plus 1 non-DOI 2025 entry); `10.1016/j.tcs.2013.03.035` (`Gradel13`) `0`.
- **Semantic Scholar `DOI:10.4230/LIPIcs.MFCS.2016.60` (`HTTP 200`, `16/16`, `next=None`):**
  - **`.tex`-scanned (`tools/arxiv_fetch.py eprint`) — `0` hits across all 7** (`2NEXPTIME`, `EAcomplete`, `AE-lemma`, `1410.5037`, `unbounded arity`, `NEXPTIME`):
    1. `2506.15367` (Galliani 2025, `10.1007/978-3-032-04587-4_16`)
    2. `2205.06466` (Galliani 2022, `10.1007/978-3-031-15298-6_17`)
    3. `2105.05315` (Galliani 2021, `10.1007/978-3-030-88853-4_4` — preprint of `10.1093/logcom/exae056`)
    4. `1902.07794` (Galliani 2019, `10.4204/EPTCS.305.5`)
    5. `1809.00179` (Galliani 2018, `10.1017/jsl.2019.12`)
    6. `1902.00246` (Counting of Teams, `10.1145/3771721`)
    7. `1610.03406` (IF logic tree fragments, `10.1016/j.apal.2020.102859`)
  - Previously cleared: `1804.04968` (Lück, `#1112`), `1709.05253` (Lück, `#1104`), `10.15488/9376` (Lück 2020 PhD thesis, PDFKit-scanned `#1117`).
  - Remaining topic-disjoint entries (`#12,13,10,16` + `#15`): `1510.09040` (multiteam), `1503.01144` (data complexity), `1704.02158` (polyteam), uniform 1D ordered models (2017), and Rönnholm (2018) *Arity Fragments of Logics with Team Semantics*.

## 4. Registries, GitHub & Web Checks

- **HAL (`HTTP 200`):** `"1410.5037"` `0`; `LIPIcs.MFCS.2016.60` `1` (`hal-02335588v1` *The Perfect Matching Reconfiguration Problem*, unrelated FP).
- **HexagonMath (`HTTP 200`):** `1410.5037` `0`, `dependence logic 2NEXPTIME` `0`.
- **Zenodo (`HTTP 200`):** `1410.5037` `0`.
- **GitHub REST API (`HTTP 200`):** `search/repositories` `0`, `search/issues` `0`.
- **`search_web` (3 plain-keyword queries):** `"1410.5037" OR "MFCS.2016.60" NEXPTIME 2NEXPTIME`, `Galliani inclusion/independence/dependence NEXPTIME 2NEXPTIME unbounded arity`, `"arity fragments" dependence/inclusion/independence NEXPTIME 2018..2026` — zero prior tightening of `2NEXPTIME` → `NEXPTIME`-complete reported.

## 5. Disclosed Residuals (for post-`13:40Z` Pro Audit / Gate 3)

- **Unread full texts:** Raine Rönnholm (2018) *Arity Fragments of Logics with Team Semantics* (PhD thesis, `trepo.tuni.fi`), journal VoR `10.1093/logcom/exae056` (preprint `2105.05315` `.tex`-scanned above), `1510.09040`, `1503.01144`, `1704.02158`, uniform 1D ordered models (2017).
- **API gaps:** `OA filter=cites:W2466670484` `HTTP 429` (`c=14`, resets `~2026-12-22T04:40Z`); `CR` `404` on `LIPIcs.MFCS.2016.60` & `Gradel13` DOI; `S2 ARXIV:1410.5037` `429` (covered by `S2 DOI 16/16 next=None`); `isitsolved` partial `rc=2`; `DBLP` / Google Scholar / `OEIS` (no integer sequence) / `Figshare` not queried.
