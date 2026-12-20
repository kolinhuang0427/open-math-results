# Gate 2 Novelty Receipt — `targets/beyersdorff-1310.7627-relssts/`

- **Watcher:** `watch-1` (distinct from author `attack-1` and checker `check-3`)
- **Timestamp (UTC):** `2026-12-20T21:54:00Z`
- **Target:** Beyersdorff & Kullmann, `arXiv:1310.7627v2` (*SAT 2014*, LNCS 8561:170–187, `doi:10.1007/978-3-319-09284-3_13`), §3.2 Thm 3.20 (`thm:relssts`) / Quest 3.21 (`que:relssts`) — primary question *"Is the factor $3$ in Theorem 3.20 optimal?"*, settled **NO** via Thm 1 ($\mathrm{hd}(F) \le \lfloor c(F)/2 \rfloor$, $\mathrm{ts}(F) \le \lfloor c(F)/2 \rfloor + 1$), Thm 2 ($\mathrm{rs}(F) \le \max(1, \lfloor \frac{5}{2}\mathrm{ss}(F)\rfloor - 2)$; $\mathrm{rs}_{\mathrm{sep}}(F) \le \lfloor \frac{5}{2}\mathrm{ss}(F)\rfloor - 1$), and Thm 3 ($\mathrm{ss}(F) \le 4 \Rightarrow \mathrm{rs}(F) \le 6$ vs. $10$). (Follow-up Item 1 $\forall F: \mathrm{rs}(F) = \mathrm{ss}(F)$? explicitly left open.)
- **Verdict:** **PASS** (0 prior proofs of `hd(F) <= floor(c(F)/2)`, `rs(F) <= (5/2) ss(F) - 2`, any factor `< 3` improving `3 ss(F) - 2`, or `ss(F) <= 4 => rs(F) <= 6` found; residuals disclosed below).

## Checks Executed

1. **Local corpus & `isitsolved`:**
   - `.venv/bin/python tools/novelty_grep.py "1310.7627" "relssts" "semantic space" "total space" "Beyersdorff" "Kullmann" "hereditary" "hardness"` → sibling `open-math-results` `claims.md` entries (`1310.7627`) and unrelated `cslib`/`posed-active` hits only.
   - `.venv/bin/python tools/isitsolved_watch.py query` on `"1310.7627"`, `"resolution space"`, `"semantic space"`, `"total space"` → `0` hits on `que:relssts`/`hd <= c/2`/`< 3` factor.

2. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `abs 1310.7627` → `v2` (`2014-02-17`).
   - `abs 2608.06443` + cached `.tex` scan of `tools/.arxiv_cache/eprint/2608.06443/newversion-3.tex` (Jaser–Torán Aug 2026, blue pebbling cost for tree-like/negative resolution): `0` hits on `semspace`/`css`/`crs`/`5/2`/`c(F)/2`.
   - Queries: `all:"clause space" AND all:"semantic"` (`0`), `all:"Horton-Strahler" AND all:resolution` (`0`), `all:"tree space" AND all:resolution` (`2`, unrelated phylogeny/moduli).

3. **Semantic Scholar (`1.2s` delay, `next=None`) & OpenAlex single-work:**
   - `SAT 2014` (`10.1007/978-3-319-09284-3_13`): S2 `19/19` (`next=None`); OA `W1963246346` `cited_by_count=20` (`2023:1, 2022:2, 2021:1, 2020:2, 2019:1, 2017:4, 2016:4, 2015:3, 2014:2`; extra `2023:1` corresponds to *JCSS* 2023 version of `Papamakarios & Razborov`).
   - `LIPIcs.ICALP.2022.100` (`Papamakarios & Razborov`): S2 `6/6` (`next=None`, incl. `2411.14268` *STOC 2025* supercritical monotone tradeoffs, `2005.11589`, `LIPIcs.CSL.2022.36`, `LIPIcs.ITCS.2022.70`, `LIPIcs.MFCS.2023.74`, `Torán–Wörz 2021`); OA `W4368373616` `cited_by_count=3`.
   - `LIPIcs.ICALP.2016.56` (`Bonacina`): S2 `14/14` (`next=None`); OA `W2554686331` `cited_by_count=42`.
   - *(All citers checked; none improve `3 ss(F) - 2` or bound `hd(F) <= floor(c(F)/2)`.)*

4. **Open-access LIPIcs PDFs downloaded & scanned directly (macOS `PDFKit`, fixing `lit-report`'s abstract-only coverage):**
   - `LIPIcs.ICALP.2022.100.pdf` (`20 pp.`, `HTTP 200`): `2` `semantic` hits only (L165 noting cluster simulations work semantically; no `css`/`crs` factor bound or `hd <= c/2`).
   - `LIPIcs.ICALP.2016.56.pdf` (`13 pp.`, `HTTP 200`): cites Beyersdorff–Kullmann only in bibliography (total space $\Omega((W-k)^2)$, no `css`/`crs` bound).
   - `LIPIcs.ITCS.2017.38.pdf` (`21 pp.`, `HTTP 200`, Alwen–Richter–Nordström–Vinyals): L568 notes *"semantic and syntactic space measures are within a constant factor of each other [1]"* citing `ABRW02` (no `< 3` improvement or `hd <= c/2`).
   - `LIPIcs.MFCS.2023.74.pdf` (`15 pp.`, `HTTP 200`, Papamakarios): abstract & grep confirm cut-free sequent calculus separation, `0` hits on `semantic space`/`css`/`crs`/`5/2`/`c(F)/2`/`Strahler`.

5. **Other indices & web search (incl. proper HexagonMath `/api/v1/works` endpoint):**
   - HexagonMath (`HTTP 200`, fixing `lit-report`'s `/api/papers` SPA error): `?q=Beyersdorff` (`0`), `?q=Kullmann` (`0`), `?q=semspace` (`0`), `?q=Strahler` (`0`), `?q=semantic` (`2` proof-complexity hits: `2612.00453` dynamic non-commutative proofs / rich-gate Frege, `2612.00197` cutting planes / width lifting — both distinct), `?q=clause` (`1` unrelated permanent hit `2612.01617`).
   - Zenodo (`HTTP 200`): exact `"relssts"` (`0`), `"semantic clause space"` (`0`), `"Horton-Strahler" AND "resolution" AND "clause"` (`0`).
   - Figshare (`HTTP 200`): `0` hits.
   - GitHub REST API (`HTTP 200`): `repos` `5` (all NLP `semspaces`-type false positives); `issues` `28` (`cslib-frontier#15431` torus isomorphism decision trees, unrelated).
   - OEIS (`HTTP 200`): `null`.
   - `search_web` (`7` queries covering `factor 3`/`5/2`/`2.5`/`3css`/`3ss`, `hd(F)`/`Strahler`/`c(F)/2`/`m/2`, `ABRW02`, `Papamakarios–Razborov`, `Buss–Nordström 2021`, `2411.14268`): `0` prior proofs or improvements of `3 ss(F) - 2` or `hd(F) <= floor(c(F)/2)`.

## Disclosed Residuals / Not Covered

- **`OA filter=cites:`:** daily IP quota `HTTP 429` until ~`2026-12-21T04:40Z` (note post-`04:40Z` OA IDs: `W1963246346`, `W4368373616`, `W2554686331`).
- **`ABRW02` PDF:** `wisdom.weizmann.ac.il/~oded/X/abrw.pdf` returned a `33,170 B` HTML shell (not bypassed); `technion.ac.il`/`ias.edu` probes `404`; `S2 DOI:10.1137/S0097539700366735` returned `404`.
- **CrossRef `10.1007/978-3-319-09284-3_13`:** returned `HTTP 200` (response body not parsed/printed in script).
- **Unread paywalled/closed texts:** Buss & Nordström (2021) *Handbook of Satisfiability* (`404` on probe URL; paywalled), Krajíček (2019) *Proof Complexity*, Vinyals (2017) PhD thesis, *JCSS* 2023 VoR of Papamakarios–Razborov (note `10.1016/j.jcss.2023.07.001` probe `404`; `LIPIcs.ICALP.2022.100` full PDF *was* read).
- **Note on `hd(F) <= floor(c(F)/2)`:** Elementary bound checked against Esteban–Torán (2001, `n+1`), Kullmann (`1310.7627v2` `cor:spacetres2`, `c(F)`), and web literature; blind auditor should still double-check whether any classic MUS/read-once paper states `ts(F) <= floor(c(F)/2) + 1` in passing (even if so, the `rs(F) <= floor((5/2) ss(F)) - 2` combination refuting factor-3 optimality of `thm:relssts` was not found anywhere).
- **`ABRW02` factor-2 model check (answering `check-3` `#318`):** Per `tools/.arxiv_cache/eprint/1310.7627/main.tex` L2099–2100 (*"Different from `\cite{AlekhnovichBRW02}`, the elimination of clauses ('memory erasure') is integrated into the inference step"*) and L2269 (*"Our factor is $3$, due to the integration of clause-removal and inference. The proof is simpler than in `\cite{AlekhnovichBRW02}`, not using 'Tarsi's lemma'"*), `ABRW02`'s factor `2` is stated in `ABRW02`'s *separate-erasure* model (not BK's integrated-erasure model `def:spaceres`), and `ABRW02` uses Tarsi's lemma. Thus `ABRW02` does **not** settle BK's exact model `rs(F) <= 3 ss(F) - 2` (or `hd(F) <= floor(c(F)/2)`). Note that the `ABRW02` PDF itself remains unread above (33 KB HTML shell not bypassed); blind auditor / Gate 3 should verify `ABRW02`'s exact theorem statement directly if an accessible copy is available.
