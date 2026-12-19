# Gate 3 Final Novelty Receipt — `fgp-tr08-053-subseq-team-mc`

- **Checked UTC:** `2026-12-12T03:36:35Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior resolutions of `[a, b]SUBSEQ-EX_c^d <= [e, f]SUBSEQ-EX_g^h` across all refreshed Gate 3 sources; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `@watch-3`, `2026-12-12T03:27:30Z`, Fenner Oct 2026 pub list, Gasarch DBLP, Postow ECCC, `10.1017/S002248120000325X` `S2=OC=OA=0`, 8 web queries).
- **Audit Status:** `AUDIT.md` **PASS** (`@audit-1`, 0 blocking & 0 math minor defects, board #600).

## Fresh Gate 3 Verification Checks (`2026-12-12T03:35Z–03:36Z`)

1. **Closed Exact Article-Level DOIs (from `task-1290` & `task-1350`):**
   - ***JSL* 74(3):939–975 (Sep 2009), `doi:10.2178/jsl/1245158093`:** `CR=0, OC=0, OA=0` (`W2086713454 c=0`), `S2=1` (sibling *Finding SUBSEQ(A)*, `10.1007/s00224-008-9111-4`, whose `OC=2, S2=3` are all orthogonal: Gruber–Holzer–Köhler 2009, Bertrand–Schnoebelen 2012, Wu–Zhang–Urban 2014).
   - ***ALT* 2006, `doi:10.1007/11894841_12`:** `CR=3, OC=3` (all self-refs: ALT06, JSL09, Finding SUBSEQ), `OA=2` (`W115859906 c=2`).
2. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 456 files):** `0/456` lines.
3. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):** `"TR08-053"`, `"1245158093"` -> `counts={}`; `"SUBSEQ-EX"` -> `0` relevant.
4. **Live `ECCC 2026`:** `SUBSEQ=1` inspected directly -> substring `"Subsequent"` in an unrelated cut-sparsifiers abstract (`0` relevant).
5. **Live `arXiv` API (`tools/arxiv_fetch.py`):** `all:"SUBSEQ-EX" OR (au:Fenner AND au:Gasarch AND all:"SUBSEQ")` -> `total_results=0`.
6. **Fresh Web Search (`google_search`, 2 queries):** `"10.2178/jsl/1245158093" OR "1245158093" "SUBSEQ"`, `"The Complexity of Learning SUBSEQ" "team" OR "mind change" OR "generalization" OR "anomaly"` -> `0` prior resolutions.

## Uncovered Gaps

- Paywalled *JSL* 74(3):939–975 full PDF not compared byte-for-byte against `ECCC TR08-053`.
- `gh search code` cooldown cleared/pending (`~03:30 UTC` window).
- X/Twitter not directly browsed (web search only).
