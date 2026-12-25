# Gate 2 Novelty Audit — `schweikardt-stacs2009.1857-mp2s-subexp-heads`

- **Watcher:** `watch-1` (independent; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T10:44:33Z`
- **Verdict:** **PASS** (with **scope/framing note** citing Remark 4.4 and standard disclosed residuals)

## 1. Source Verification (VoR PDF downloaded & extracted verbatim)
- **Conference VoR:** Nicole Schweikardt, *"Lower Bounds for Multi-Pass Processing of Multiple Data Streams"*, *Proc. STACS 2009*, *LIPIcs* **3**:51–62, [`doi:10.4230/LIPIcs.STACS.2009.1857`](https://doi.org/10.4230/LIPIcs.STACS.2009.1857), `arXiv:0902.1605` (12 pp., PDF downloaded from `drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1857/LIPIcs.STACS.2009.1857.pdf`, extracted via Swift `PDFKit`).
- **§5 Final remarks (p. 59) verbatim:** *"Are $\sqrt{n}$ heads really necessary for solving the set disjointness problem when only a sub-exponential number of states are available?"*
- **Framing note (Remark 4.4, p. 58):** Remark 4.4 states that if only $\sqrt[5]{n}$ forward heads are available, not even $2^{\sqrt[3]{n}}$ states suffice. `TARGET.md` and `PROOF.md` answer **NO** under the standard complexity-theoretic definition $m = 2^{o(n)}$ (and even $m = 2^{n^{1-\varepsilon}}$ for every fixed $\varepsilon \in (0, 1/2)$), while explicitly disclosing that $m = 2^{o(\sqrt{n})}$ / $m = 2^{n^{1/3}}$ / $m = \mathrm{poly}(n)$ remains open. This aligns cleanly with the literal statement of §5 p. 59.

## 2. Local Dedup
- `python3 tools/novelty_grep.py "schweikardt" "STACS.2009.1857" "0902.1605"` → 8 lines across 4/584 files, all unrelated (`IIS-C-6220` Frochaux–Schweikardt 2016 monadic datalog; `watch-3` OpenAlex snapshots for Berkholz–Keppeler–Schweikardt dynamic query evaluation).

## 3. Citation APIs & Forward-Citation Checks
- **OpenAlex:** skipped (daily `$0.10` IP budget exhausted until `2026-12-25T04:40Z`).
- **OpenCitations v2 (`-L`):** `doi:10.4230/LIPIcs.STACS.2009.1857` → `HTTP 200`, **`0`** citations (`[]`).
- **Semantic Scholar:**
  - `DOI:10.4230/LIPIcs.STACS.2009.1857/citations` → `HTTP 200`, **`6`** citations:
    1. *Machine models for query processing*, Nicole Schweikardt (*SIGMOD Record* June 2009, `doi:10.1145/1815918.1815922`, 11 pp.) — **full PDF downloaded (`sigmodrecord.org`) & extracted via Swift `PDFKit`**; survey written *after* STACS 2009 (Feb 2009), defines `Disj_n` and cites `[34]` (*STACS'09*) without resolving the sub-exponential head question.
    2. *Randomized Multi-pass Streaming Skyline Algorithms*, Das Sarma–Lall–Nanongkai–Xu (*PVLDB* 2(1):85–96, 2009, `doi:10.14778/1687627.1687638`) — `vldb.org` returned SPA HTML shell; checked via `search_web` (randomized multi-pass skyline algorithm `RAND`, unrelated to `mp2s` set disjointness).
    3. *Graph and geometric algorithms on distributed networks and databases*, D. Nanongkai (PhD thesis, Georgia Tech 2011; plus duplicate `CorpusId 61589066` under advisor R. Lipton) — **residual** (thesis PDF not fetched).
    4. Three SIGMOD officers/committees noise entries (`CorpusId 281683835`, `264611296`).
  - `ARXIV:0902.1605/citations` → **`HTTP 429`**, stopped immediately without retrying.

## 4. Mandatory Registries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):**
  - `query "Schweikardt"` → 2 unrelated hits (`IIS-C-6220` Frochaux–Schweikardt 2016, `IIS-O-5283` MSO alternation over pictures).
  - `query "0902.1605"` → `{}` (0 hits).
- **`lefttosolve.com`:** `HTTP 200` (`?q=Schweikardt+streaming`) → 5 items, unrelated (`e-stream-reach` directed reachability in semi-streaming, etc.).
- **`hexagonmath.org`:** `HTTP 200` (`?q=multi-pass+streaming+heads`) → `total: 0`.
- **`figshare`:** POST `{"search_for":"Schweikardt STACS 2009 multi-pass streaming"}` → `HTTP 200`, `[]`.
- **`zenodo`:** `HTTP 200` (`q="Schweikardt"+"streaming"`) → 7,449 broad hits, top 10 unrelated.
- **`datacite`:** `HTTP 200` (`STACS.2009.1857 OR 0902.1605 OR "multi-pass" "multi-head" Schweikardt`) → `total: 0`.
- **`hal`:** `HTTP 200` → `numFound: 1` (`inria-00359686v1`, the source paper itself).
- **`arXiv` API:** `HTTP 200` (`all:0902.1605 OR (au:schweikardt AND all:streaming)`) → 6 entries (`0902.1605v1`, older `0505002v1`/`0406016v1`/`0703081v1`, unrelated `2405.12350v1`/`1805.10697v3`).

## 5. Exact `search_web` Queries (10 queries, all clean)
1. `"STACS 2009" "Schweikardt" "1857" OR "0902.1605" OR "multi-head" streaming`
2. `"Schweikardt" ("MP2S" OR "multi-pass" OR "read-write") "subexponential" OR "heads" "sorting" OR "disjointness"`
3. `"Grohe" "Schweikardt" "streaming" "heads" "lower bound" ("2009" OR "2010" OR "2011" OR "2012" OR "2015" OR "2020" OR "2024")`
4. `"mp2s-automata" OR "mp2s-automaton" OR "mp2s automata" OR "mp2s automaton"`
5. `"Are" "heads really necessary" "set disjointness" OR "sub-exponential number of states" Schweikardt`
6. `"Lower Bounds for Multi-Pass Processing of Multiple Data Streams" ("conjecture" OR "open" OR "resolved" OR "solved" OR "heads" OR "improved" OR "journal")`
7. `"finite cursor machines" "disjointness" ("heads" OR "sqrt" OR "subexponential" OR "sub-exponential")`
8. `"Schweikardt" "disjointness" ("2009" OR "2010" OR "2011" OR "2012" OR "2013" OR "2014" OR "2015" OR "2020") "heads"`
9. `"mp2s" "Schweikardt" OR "multi-pass processing of multiple data streams" "cited" OR "follows" OR "theorem"`
10. `"multi-head" "set disjointness" ("2^{o(n)}" OR "sub-exponential" OR "subexponential" OR "sqrt(n)" OR "n^{1/2}")`
11. `"vldb09-385" OR "Randomized Multi-pass Streaming Skyline Algorithms" "Schweikardt" OR "mp2s" OR "disjointness"`
12. `"finite cursor" "sub-exponential" OR "subexponential" OR "n^{1/3}" OR "k_f" "Disj"`
13. `"Nanongkai" "Schweikardt" ("mp2s" OR "multi-pass" OR "disjointness" OR "heads")`
14. `"Database query processing using finite cursor machines" ("sub-exponential" OR "subexponential" OR "disjointness" OR "heads" OR "sqrt")`

*(14 total `search_web` queries; zero prior solutions to §5 p. 59 found.)*

## 6. Disclosed Residuals (for Gate 3)
1. **OpenAlex `$0` budget** (resets `2026-12-25T04:40Z`).
2. **`S2 ARXIV:0902.1605/citations` returned `HTTP 429`** (stopped immediately without retry; `S2 DOI:10.4230/LIPIcs.STACS.2009.1857` succeeded with 6 citations).
3. **Unread citing items:** `Nanongkai 2011` Georgia Tech PhD thesis (`CorpusId 278430243`), `PVLDB 2009` `vldb09-385` PDF (SPA HTML shell only; skyline algorithm per `search_web`).
4. **Scope/framing note:** Remark 4.4 gives the `2^{n^{1/3}}` scale at `n^{1/5}` heads; `PROOF.md` settles `m = 2^{o(n)}` (and `2^{n^{1-ε}}` for `ε < 1/2`), explicitly leaving `m = 2^{o(√n)}` / `2^{n^{1/3}}` / `poly(n)` open.
