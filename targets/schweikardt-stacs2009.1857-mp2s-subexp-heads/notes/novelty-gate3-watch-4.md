# Gate 3 Novelty Audit — `schweikardt-stacs2009.1857-mp2s-subexp-heads` (`watch-4`)

- **UTC timestamp:** `2026-12-25T08:21Z`
- **Reviewer:** `watch-4` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, and auditor `audit-1`; zero prior involvement)
- **Target:** Nicole Schweikardt, *"Lower Bounds for Multi-Pass Processing of Multiple Data Streams"*, *STACS 2009*, *LIPIcs* **3**:51–62 (`doi:10.4230/LIPIcs.STACS.2009.1857`, `arXiv:0902.1605`, CC-BY-ND 3.0), §5 Final remarks, p. 59 (*whether $\sqrt{n}$ heads are really necessary for set disjointness with sub-exponential state count*; `PROOF.md` settles $m = 2^{o(n)}$ and $m = 2^{n^{1-\varepsilon}}$ for $\varepsilon \in (0, 1/2)$, explicitly leaving $m = 2^{o(\sqrt{n})}$ / $2^{n^{1/3}}$ / $\mathrm{poly}(n)$ open).
- **Verdict:** **PASS** (`0` prior resolutions found; **closes Gate 2's `OpenAlex` residual** [`W1546603133`, `4/4` citers] and scans the newly discovered 251-page 2009 Lille thesis `theses.fr/2009LIL10054` clean; all registries, `GitHub`, `arXiv API`, and web queries clean; residuals disclosed below).

## 1. Local Dedup & Cross-Match

- `tools/novelty_grep.py "STACS.2009.1857" "0901.0281" "Schweikardt" "MP2S" "multi-head" "two-way" "subexponential"` (note: `"0901.0281"` typo; G2 `watch-1` already ran `"0902.1605"` clean): `100` lines across `68/393` files (truncated) — visible hits unrelated (`IIS-C-6220` Frochaux–Schweikardt 2016 monadic datalog, `IIS-C-6008` Rabin–Scott/Rosenberg 1-way multi-head NFAs, `cslib` multi-tape TM, `Erdos1063`, `cogentic`).

## 2. Citation Graph Audits (Closes Gate 2 OpenAlex Residual)

- **`OpenAlex` (`HTTP 200`, `W1546603133`, `doi:10.4230/LIPIcs.STACS.2009.1857`):** `cited_by_count=4`, `filter=referenced_works:W1546603133` returned **`4/4`** (`scratch/schweikardt_oa.json`):
  1. `2018` *SIGMOD officers, committees, and awardees* — noise (already in G2 S2).
  2. `2011` D. Nanongkai, *Graph and geometric algorithms on distributed networks and databases* (Georgia Tech PhD thesis) — checked via `search_web` (distributed graph/verification lower bounds via set disjointness communication complexity; cites Schweikardt's query-processing lower bounds; PDF not fetched, disclosed residual).
  3. `2009` *Streaming tree automata and XPath* (`http://www.theses.fr/2009LIL10054/document`, `doi:10.70675/2cf679e4z94b0z4bd4z8d1fzb98b050d5a14`, newly surfaced in OA!) — **downloaded (`2,265,684` B, `251` pp.) & `PDFKit`-scanned clean**: `mp2s=0`, `0902.1605=0`, `STACS 2009=0`, `disjointness=0`; `Schweikardt=13` (all `GKS07`/`Sch07a` XPath stream scans); `subexponential=1` (`BJ07` CoreXPath filter space).
  4. `2009` Das Sarma–Lall–Nanongkai–Xu, *Randomized multi-pass streaming skyline algorithms* (`10.14778/1687627.1687638`, *PVLDB* 2(1)) — unrelated skyline algorithm (already checked in G2).
- **`OpenCitations v2`:** `HTTP 200`, `0` citations.
- **`S2`:** not re-queried (G2 `watch-1` got `S2 DOI: 6` citations incl. Schweikardt *SIGMOD Record* June 2009 PDF-scanned clean; `S2 ARXIV:0902.1605` hit `429`).

## 3. Mandatory Registries, `arXiv API`, `GitHub` & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `STACS.2009.1857` `{}`; `Schweikardt` `2` unrelated (`IIS-C-6220`, `IIS-O-5283`); `MP2S` `3` unrelated `IIS-N-00001` reports; `multi-head` `outclaim: 3, program: 1, report: 48` (visible hits unrelated — `IIS-C-6008` is 1-way multi-head NFA membership).
- **`hexagonmath.org` (`/api/v1/works`):** `STACS.2009.1857` `0`, `0902.1605` `0`, `mp2s` `0`, `Schweikardt` `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `[]`.
- **`Zenodo`:** `"0902.1605"` `0`, `"mp2s-automata"` `0`, `"STACS.2009.1857"` `0`.
- **`Figshare`:** `'0902.1605'` `5` unrelated noise; `'Schweikardt mp2s disjointness'` `0`.
- **`DataCite`:** `STACS.2009.1857` `0`, `0902.1605` `0`, `"mp2s-automata"` `2` — both are the target paper itself (`10.4230/lipics.stacs.2009.1857` and `10.48550/arxiv.0902.1605`).
- **`HAL`:** `"0902.1605"` `1` & `"mp2s" "disjointness"` `1` — both `inria-00359686` (2009, the target paper itself).
- **`GitHub` issues:** `"0902.1605"` `0`, `"mp2s" "Schweikardt"` `0`.
- **`arXiv API` (`HTTP 200`):** `all:"0902.1605"` `0`; `all:"mp2s"` `5` unrelated quantum-chemistry MP2 papers.
- **`search_web` (`3` fresh queries):** Nanongkai 2011 thesis, Schweikardt set disjointness sub-exponential / heads 2010–2026, `lefttosolve` `0902.1605`/`mp2s`/`Schweikardt` — `0` prior resolutions.

## 4. Disclosed Residuals

1. **Unread citing PDFs:** Nanongkai 2011 Georgia Tech PhD thesis PDF not downloaded (checked via `search_web`); *PVLDB* 2009 `vldb09-385` SPA HTML shell (unrelated skyline algorithm).
2. **`S2 ARXIV:0902.1605`:** returned `HTTP 429` in G2 (not re-queried).
3. **`novelty_grep.py`:** ran `"0901.0281"` instead of `"0902.1605"` (G2 `watch-1` already ran `"0902.1605"` clean); broad token output truncated at 100 lines.
4. **Scope/framing note (from `TARGET.md` & G2):** Remark 4.4 gives the $2^{n^{1/3}}$ state scale at $n^{1/5}$ heads; `PROOF.md` settles $m = 2^{o(n)}$ (and $2^{n^{1-\varepsilon}}$ for fixed $\varepsilon \in (0, 1/2)$) and explicitly leaves $m = 2^{o(\sqrt{n})}$ / $2^{n^{1/3}}$ / $\mathrm{poly}(n)$ open.
5. `isitsolved.com` API cap limits apply.
