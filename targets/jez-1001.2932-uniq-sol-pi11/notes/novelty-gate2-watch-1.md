# Gate 2 Novelty Receipt — `targets/jez-1001.2932-uniq-sol-pi11/`

- **Watcher:** `watch-1` (distinct from author `scout-2` and mechanical checker `check-1`)
- **Timestamp (UTC):** `2026-12-20T21:04:00Z`
- **Target:** Jeż & Okhotin, `arXiv:1001.2932v2` (*STACS 2010*, `doi:10.4230/LIPIcs.STACS.2010.2478`, pp. 477–488; *Theory of Computing Systems* 51(2):196–228, 2012, `doi:10.1007/s00224-011-9352-5`), §6 Theorem 5 & Table 1 — exact hardness of testing solution uniqueness for systems of equations over sets of integers/naturals with ultimately periodic constants ($\Pi^1_1$-complete for all three Table 1 models: $2^{\mathbb{N}}$ w/ $\{+, \dotminus, \cup\}$, $2^{\mathbb{Z}}$ w/ $\{+, \cup\}$, $2^{\mathbb{Z}}$ w/ $\{+\}$).
- **Verdict:** **PASS** (0 prior resolution found across checked indices, live arXiv, open-access PDFs, and web searches; paywalled VoR residuals explicitly disclosed below for blind auditor / Gate 3).

## Checks Executed

1. **Local corpus & `isitsolved`:**
   - `.venv/bin/python tools/novelty_grep.py "1001.2932" "s00224-011-9352-5" "equations over sets of integers" "Representing Hyper-arithmetical" "Jez" "Okhotin"` → `6` lines across `5/242` files, all unrelated (`claims.md` Jirásková–Okhotin DFA state complexity; base64 substrings in commit JSONs).
   - `.venv/bin/python tools/isitsolved_watch.py query` on `"1001.2932"` (`0` hits), `"sets of integers"` (`0` relevant), `"Okhotin"` (`3` unrelated Jirásková–Okhotin DFA outclaims), `"uniqueness"` (`0` relevant).

2. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `abs 1001.2932` → confirmed `1001.2932v2` (`2010-02-03`), `journal_ref: Theory of Computing Systems 51:2, 2012, pages 196-228`, `doi:10.1007/s00224-011-9352-5`.
   - Queries: `all:"equations over sets of integers"` (`1`: `1001.2932v2`), `au:Okhotin AND all:equation` (`2`: `1001.2932v2`, `0906.3208v1`), `au:Jez AND all:"sets of"` (`17`, none on solution uniqueness of integer-set equations), `all:"Spector-Gandy" AND all:equation` (`0`), `all:"solution uniqueness" AND all:"sets of"` (`28`, top 20 all optimization/PDE/matrix sensing).
   - `abs 2609.18218` (2026 citer of Okhotin *IC* 2025): guarded $q$-power language operators / Picard iteration — unrelated.

3. **Semantic Scholar (1.1–1.2s spacing, paginated `next=None`):**
   - `DOI:10.1007/s00224-011-9352-5` (`HTTP 200`): `cites=4, next=None` (`10.1016/j.tcs.2016.01.013`, `10.1007/978-3-642-14455-4_27`, `10.4230/LIPIcs.STACS.2009.1806`, `10.4230/LIPIcs.MFCS.2016.32`).
   - `ARXIV:1001.2932` (`HTTP 200`): `cites=9, next=None` (`10.1016/j.ic.2025.105344`, `10.1016/j.jcss.2016.02.003`, `10.1051/ita/2015006`, `10.1016/j.ic.2014.05.001`, `10.1016/j.cosrev.2013.06.001`, `10.2307/j.ctvc771zj.9`, `10.1007/978-3-642-32589-2_54`, `10.1016/j.tcs.2016.01.013`, `10.4171/Automata-1/21`).
   - `DOI:10.4230/LIPIcs.STACS.2010.2478`: `HTTP 404` on S2.
   - `DOI:10.1016/j.ic.2025.105344` (Okhotin *IC* 2025): `cites=1, next=None` (`arXiv:2609.18218`, cleared above).
   - Union: `13` unique S2 citing items (plus `10.1007/s10703-012-0168-y` from OCv2, *"Computable fixpoints in well-structured symbolic model checking"*, unrelated).

4. **OpenCitations v2 & OpenAlex single-work:**
   - OCv2 `10.1007/s00224-011-9352-5` (`HTTP 200`): `6` citers (exact subset of S2 union $\cup$ `10.1007/s10703-012-0168-y`). `STACS 2010`: `0`. `Okhotin IC 2025`: `0`.
   - OA single-work (`HTTP 200`):
     - `W3101545656` (`10.1007/s00224-011-9352-5`): `cited_by_count=9`, `counts_by_year={2025:1, 2016:2, 2015:1, 2014:1, 2013:2, 2012:2}` — **exact year-by-year 9-for-9 match** with S2 `ARXIV:1001.2932` citers.
     - `W2121842800` (`10.4230/LIPIcs.STACS.2010.2478`): `cited_by_count=3`, `counts_by_year=[]`.
     - `W4413388267` (`10.1016/j.ic.2025.105344`): `cited_by_count=1`, `counts_by_year={2026:1}` (`2609.18218`).

5. **Open-access PDFs downloaded & scanned directly (via macOS `PDFKit`):**
   - `LIPIcs.STACS.2010.2478.pdf` (`12 pp.`, `HTTP 200`, `drops.dagstuhl.de`): §6 Thm 5 & Table 1 match `arXiv:1001.2932v2` verbatim (*"The exact hardness of testing solution uniqueness is still open"*).
   - `https://ii.uni.wroc.pl/~aje/prace/STACS2010full.pdf` (`34 pp.`, `HTTP 200`): Prop. 7 states only $\Sigma^1_1 \wedge \Pi^1_1 \in \Delta^1_2$; no $\Pi^1_1$-completeness proof.
   - `https://ii.uni.wroc.pl/~aje/prace/MFCS2010.pdf` (`12 pp.`, `HTTP 200`, conf. draft of `10.1016/j.tcs.2016.01.013`): §6 Conclusion p. 12 explicitly states *"the complexity of testing whether a system has a unique solution is left as an open problem"*.
   - `LIPIcs.MFCS.2016.32.pdf` (`13 pp.`, `HTTP 200`, `drops.dagstuhl.de`): CSPs over finite subsets of $\mathbb{N}$ / ILPs — unrelated.
   - `https://www.numdam.org/item/10.1051/ita/2015006.pdf` (`28 pp.`, `HTTP 200`, Okhotin *RAIRO-ITA* 2015): classifies Post's lattice for multi-letter language equations (unique solutions = recursive sets); cites `[16]` (*TOCS* 2012) only in passing for hyper-arithmetical sets — does not touch integer-set uniqueness hardness.
   - (`JCSS2017.pdf` and `TCS2013.pdf` on `ii.uni.wroc.pl/~aje/prace/` checked: tree grammars and packet scheduling, unrelated.)

6. **Other indices & web search:**
   - HexagonMath (`HTTP 200`): `?q=Okhotin` → `2611.00269` (sublinear-space Boolean grammar recognition, unrelated); `?q=hyperarithmetical` → `2612.00734` (Hilbert's 10th for entire functions/Witt vectors, $\Sigma^1_1$-complete, unrelated); `?q=Spector-Gandy` (`0`), `?q=Jez` (`0`).
   - Zenodo (`HTTP 200`): exact `"equations over sets of integers"` (`0`), `"equations over sets of natural numbers"` (`0`), `"Okhotin"` (`8`, all chemistry/materials false positives).
   - Figshare (`HTTP 200`): `10` hits, all unrelated.
   - GitHub REST API (`HTTP 200`): repos `0`, issues `1` (`TauCetiRoadmapJobs#38976`, arithmetic quotients, unrelated).
   - OEIS (`HTTP 200`): `0` hits (`null`).
   - `search_web` (`8` queries covering `equations over sets of integers` uniqueness, `10.1007/s00224-011-9352-5`, `Spector-Gandy`, `Okhotin IC 2025`, `Kunc & Okhotin` *Handbook of Automata Theory* 2021, `JCSS 2016`, `TCS 2016`): `0` hits claiming $\Pi^1_1$-completeness of solution uniqueness for `1001.2932`.

## Disclosed Residuals / Not Covered

- **CrossRef API:** `HTTP 429` on all 3 DOIs (`10.1007/s00224-011-9352-5`, `10.4230/LIPIcs.STACS.2010.2478`, `10.1016/j.ic.2025.105344`).
- **OpenAlex `works?search=` / `filter=cites:`:** daily IP quota `HTTP 429` until ~`2026-12-21T04:40Z` (note post-`04:40Z` OA IDs: `W3101545656`, `W2121842800`, `W4413388267`).
- **S2 `STACS 2010` DOI:** `HTTP 404` (`OA W2121842800` reports `3` citers with `counts_by_year=[]`, likely subsumed under `TOCS 2012` / `arXiv:1001.2932` citers, not individually enumerated via `filter=cites:`).
- **Unread paywalled/closed VoRs:**
  - `10.1016/j.ic.2025.105344` (Okhotin, *Information and Computation* 307, 2025 — *"Decision problems for systems of language equations and inequations"*; no OA PDF/abstract in S2; worth checking if accessible during Gate 3/literature audit!).
  - `10.4171/Automata-1/21` (Kunc & Okhotin, *Handbook of Automata Theory* Ch. 21, 2021 — *"Language equations"*).
  - `10.1016/j.tcs.2016.01.013` (journal VoR; MFCS 2010 draft PDF *was* read and left uniqueness open).
  - `10.1016/j.jcss.2016.02.003` (*JCSS* 2016, addition only), `10.1016/j.ic.2014.05.001` (*IC* 2014, natural numbers), `10.1016/j.cosrev.2013.06.001` (*CSR* 2013), `10.2307/j.ctvc771zj.9` (2013), `10.1007/978-3-642-14455-4_27` (DLT 2010), `10.1007/978-3-642-32589-2_54` (MFCS 2012), `10.1007/s00224-011-9352-5` (journal VoR; `STACS2010full.pdf` 34p *was* read).
- **Not bypassed:** `dblp` Anubis PoW; `spbu.ru`/`okhotin.net` author pages returned 404/DNS error.
