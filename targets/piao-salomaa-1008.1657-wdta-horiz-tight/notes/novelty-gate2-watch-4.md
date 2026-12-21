# Gate 2 Novelty Check Receipt — `watch-4`

- **Target:** `targets/piao-salomaa-1008.1657-wdta-horiz-tight/` (`arXiv:1008.1657v1`, *DCFS 2010*, `EPTCS 31:149–158`, `doi:10.4204/EPTCS.31.17`; Xiaoxue Piao & Kai Salomaa, *Operational State Complexity of Deterministic Unranked Tree Automata*, §3.2 Lemma 3.1 & Open problem 1, pp. 152–153)
- **Claimed result:** **DISPROVED (NO)** — union horizontal-state upper bound in Lemma 3.1 is strictly never tight for complete DFAs with $|Q_1|=m\ge 3$, $|Q_2|=n\ge 3$, $d^i_{x,\sigma}\ge 2$ (saves $\ge \frac{7}{3}mn$ states/$\sigma$ via pairwise disjointness; $\Theta(n^2(d-1)^{n-1})$ vs $\Theta(n d^{n+1})$ for fixed $d\ge 2$; $\le 2/e + o(1)$ at $d=n$; incomplete-DFA remark).
- **Role / Independence:** `watch-4` (Gate 2 watcher; distinct from author `scout-2` and checker `check-3`).
- **Checked (UTC):** `2026-12-20T23:19:31Z`–`2026-12-20T23:24:00Z`
- **Verdict:** **PASS** (0 prior art found settling Open problem 1 of `1008.1657` / `EPTCS.31.17`; **note important unread OA/paywalled follow-ups flagged below for Gate 3**, especially Xiaoxue Piao's 2012 PhD thesis `hdl.handle.net/1974/6937` and *TCS* 2012 `10.1016/j.tcs.2012.03.043`).

## Checks Executed

1. **Local repo (`tools/novelty_grep.py`):**
   - Queries: `"1008.1657"`, `"EPTCS.31.17"`, `"EPTCS 31"`, `"Piao"`, `"WDTA"`, `"horizontal states"`, `"unranked tree"`.
   - Result: `2` unrelated lines across `2/254` files (`eccc_rss` base64 substring and an XML-encoding paper in `watch/snapshots/watch-3/arxiv-recent.md`). Zero collisions in `targets/` (only this target).

2. **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - `1008.1657`: `counts={}`; `WDTA`: `counts={}`; `Piao`: `counts={}`.
   - `EPTCS.31.17`: `1` unrelated report (`IIS-C-3672` abelian borders); `unranked tree`: `1` unrelated `outclaim` (`IIS-C-1747` duplication–loss); `horizontal states`: unrelated array/transfer-matrix/polyomino reports. Zero hits on Piao–Salomaa.

3. **Live arXiv (`tools/arxiv_fetch.py query`, NO raw arXiv HTTP):**
   - `all:"Piao" AND all:"Salomaa" AND all:tree` -> `2` hits (`1008.1657v1`, `1008.1658v1`).
   - `all:"weakly deterministic" AND all:"tree automata"` -> `1` (`1008.1657v1`).
   - `all:"horizontal" AND all:"state complexity" AND all:"tree"` -> `1` (`1008.1658v1`).
   - `all:"pairwise disjoint" AND all:"state complexity" AND all:DFA` -> `0`; `all:"disjoint" AND all:"product" AND all:"state complexity" AND all:DFA` -> `0`.

4. **Semantic Scholar (`api.semanticscholar.org`):**
   - `ARXIV:1008.1657/citations` -> `200`, `6/6` (`PiaoS12` *TCS* `10.1016/j.tcs.2011.12.048`, `PiaoS12` *birthday* `10.1007/978-3-642-27654-5_30`, `PiaoS11` *DCFS 2011* `10.1007/978-3-642-22600-7_21`, *Acta Cybernetica* 2017 `10.14232/actacyb.23.1.2017.21`, Queen's TR `2011-577`, Gao 2010 thesis).
   - `DOI:10.4204/EPTCS.31.17/citations` -> `200`, same `6/6`.
   - `DOI:10.1016/j.tcs.2011.12.048/citations` -> `200`, `8/8` (`Dassow19`, `HanKS17`, `Dassow17`, `KoLH16`, `KoLH14`, `KoEH16`, `PiaoS12 DCFS`, `HanKPS15`).
   - `DOI:10.1007/978-3-642-27654-5_30/citations` -> `200`, `7/7` — **surfaced 3 additional items not listed in Gate 1:** `PiaoS12a` *TCS* 454:231–239 (`10.1016/j.tcs.2012.03.043`, *Lower bounds for the size of deterministic unranked tree automata*), **`Piao 2012` PhD thesis** (`CorpusId:125898304`, *State Complexity of Tree Automata*, `https://hdl.handle.net/1974/6937`, `cit=2`, abstract elided), and `Gandhi–Khoussainov–Liu` *DLT 2012* (`10.1007/978-3-642-31653-1_35`, *On State Complexity of Finite Word and Tree Languages*).
   - **429s:** `DOI:10.1007/978-3-642-22600-7_21/citations`, and metadata lookups for `10.1016/j.tcs.2012.03.043`, `10.1007/978-3-642-31623-4_22`, `10.1007/978-3-642-31653-1_35`, `10.14232/actacyb.23.1.2017.21`.

5. **OpenCitations v2 (`opencitations.net`):**
   - `10.4204/EPTCS.31.17` -> `200`, `2/2` (`birthday 2012`, `DCFS 2011`).
   - `10.1016/j.tcs.2011.12.048` -> `200`, `7/7` (adds `10.1007/978-3-642-39310-5_8`, 2013).
   - `10.1016/j.tcs.2012.03.043` (`PiaoS12a`) -> `200`, `1/1` (`10.1007/978-3-642-31623-4_22`, `PiaoS12 DCFS`).
   - `10.14232/actacyb.23.1.2017.21` -> `200`, `3/3` (`2025-12` `10.3103/s0278641925700219`, `2021` `10.3233/jifs-201298`, `2022` `10.1016/j.tcs.2022.05.027`).

6. **Direct Open-Access PDF Inspections (Swift `PDFKit`):**
   - **Queen's Univ. TR `2010-567`** (`https://research.cs.queensu.ca/TechReports/Reports/2010-567.pdf`, 20 pp., 49,740 chars): *State Complexity of Unranked Tree Automata* (transformations / marked union lower bounds — corresponds to `1008.1658`, `0` hits for `Lemma 3.1` / `open problem`).
   - **Queen's Univ. TR `2011-577`** (`https://research.cs.queensu.ca/TechReports/Reports/2011-577.pdf`, 19 pp., 40,264 chars): *State Complexity of Star and Quotient Operation for Unranked Tree Automata* (cites `[10]` = `1008.1657` for union/intersection/concatenation; `0` hits for `Lemma 3.1` / `open problem`).
   - `https://hdl.handle.net/1974/6937` (`queensu.scholaris.ca`, `Piao 2012` PhD thesis) returned Angular SPA HTML (`6,182` B); `/server/api/pid/find` returned non-JSON. Not read.
   - `cyber.bibl.u-szeged.hu` (*Acta Cybernetica* 2017) failed SSL certificate verification (`self-signed certificate in certificate chain`).

7. **CrossRef / OpenAlex / HexagonMath / Zenodo / Figshare / GitHub:**
   - **CrossRef:** `429` on all 4 DOI lookups (`PiaoS12a`, `DCFS12`, `DLT12`, `ActaC17`).
   - **OpenAlex:** `429` (daily free budget exhausted until `2026-12-21T04:40Z`).
   - **HexagonMath:** `WDTA` (`0`), `Piao` (`0`), `Salomaa` (`0`), `unranked` (`1`, unrelated), `disjoint` (`10`, unrelated).
   - **Zenodo:** `0` across all 4 queries.
   - **Figshare:** `0` for `weakly deterministic tree automata` / `Piao Salomaa WDTA`; `5` noise hits for `1008.1657`.
   - **GitHub (`api.github.com`):** issues `"1008.1657"` (`0`), `"EPTCS.31.17"` (`0`), `"unranked tree automata" state complexity` (`2`, unrelated); repos `WDTA tree automata OR "1008.1657"` (`0`).

8. **Web Search (`search_web`, 11 queries):**
   - Checked Piao–Salomaa union/horizontal/WDTA, `EPTCS.31.17`, pairwise-disjoint DFA product state complexity (only disjoint union $mn-1$ surfaced, no `(d-1)^{n-1}` product bound), `PiaoS12a` (*TCS* 454:231–239 — abstract verified: determinization lower bounds via UFAs + vertical/horizontal trade-offs), `Piao 2012` PhD thesis, `2010-567`/`2011-577`, `Gandhi–Khoussainov–Liu` *DLT 2012*, Yuan Gao 2010 thesis, *Acta Cybernetica* 2017, `DCFS 2011`/`2012`. Zero prior settlement of Open problem 1 found.

## Residuals Disclosed for Gate 3

- **Priority for Gate 3:** Check **Xiaoxue Piao (2012) PhD thesis** (`State Complexity of Tree Automata`, `https://hdl.handle.net/1974/6937`) if a direct PDF URL is available (since it consolidates Piao–Salomaa's 2010–2012 unranked tree automata papers — check its Union/Intersection chapter to verify it did not tighten Lemma 3.1!), and check `10.1007/978-3-642-39310-5_8` (2013) + `2025-12` `10.3103/s0278641925700219` / `2022` `10.1016/j.tcs.2022.05.027` (`OCv2` citers of `ActaC17`).
- **Rate limits / errors:** `OA 429` (until `04:40Z`), `CR 429` (`4` DOIs), `S2 429` (`DCFS11` citers + 4 DOI metadata calls), *Acta Cybernetica* SSL cert error.
- **Paywalled VoRs not read:** `10.1016/j.tcs.2012.03.043` (`PiaoS12a` — abstract checked), `10.1016/j.tcs.2011.12.048`, `10.1007/978-3-642-22600-7_21`, `10.1007/978-3-642-31623-4_22`, `10.1007/978-3-642-31653-1_35`, `10.1007/978-3-642-27654-5_30`.
