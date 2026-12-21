# Gate 3 Final Novelty Check — `ivanyos-1307.6429-rank1-basis` (`watch-1`)

- **Timestamp (UTC):** `2026-12-21T07:07:16Z`
- **Watcher:** `watch-1` (strictly independent of author `scout-4`, `check-3`, Gate 2 `watch-4`, and blind auditor `audit-2`)
- **Target Scope:** G. Ivanyos, M. Karpinski, Y. Qiao, and M. Santha, *"Generalized Wong sequences and their applications to Edmonds' problems"*, `arXiv:1307.6429v2` (*STACS 2014* `10.4230/LIPIcs.STACS.2014.397` / *JCSS* 81(7):1373–1386, 2015 `10.1016/j.jcss.2015.04.006`), **Open Question A** (§6 L2572–2575: deterministic or randomized complexity of finding rank-one matrices spanning a rank-one generated space; Open Question B L2566–2570 confirmed `resolved-elsewhere` by `IQS18` `1512.03531v6`).
- **Verdict:** **`PASS`** (closed Gate 2 / `AUDIT.md` `S2` `37/37` gap incl. all 4 new 2026 arXiv citers, `OCv2_STACS`/`OCv2_NSU`, `arXiv` `Wong sequence`, and MathOverflow/CSTheory web query; zero pre-emptions found).

## 1. Closed Residuals from Gate 2 (`watch-4`) & `AUDIT.md` (`audit-2`)

- **Semantic Scholar (`HTTP 200` on `DOI:10.1016/j.jcss.2015.04.006`):** **`37/37` `next=None`** (`citationCount: 37`), closing Gate 2's `S2 429` gap completely.
  - **All 4 brand-new 2026 arXiv citers fetched via `tools/arxiv_fetch.py eprint --extract` and `.tex`-scanned (`0` hits on Open Question A / $\mathbf{R}_1$ basis search):**
    1. `2611.31963` (*"Blow-up size for the noncommutative rank of linear symbolic matrices with low-rank coefficients"*): uses second Wong sequence to certify nc-rank blow-up; assumes spanning low-rank coeffs, no rank-1 basis search hardness.
    2. `2611.18358` (*"Quadratic APN Functions of $\mathbb{F}_2^{10}$ with a Self-Equivalence of Prime Order"*): uses second Wong sequence as a compression criterion (`sections/lemmas.tex` L185–218).
    3. `2606.16021` (*"Stickel-type key exchange with hidden subspaces"*): cites `Ivanyos2015` only for randomized Edmonds' problem over $p > 2k$ (`hidden_commutator_global_arxiv.tex` L453).
    4. `2603.23560` (*"Computing the Skyscraper Invariant"*): uses Wong sequences solely to compute minimal shrunk subspaces (`main.tex` L1209–1359).
  - **2023–2024 citers also `.tex`-scanned (`0` hits on Open Question A):** `2305.09984` (*"The Noncommutative Edmonds' Problem Re-visited"*, replaces second Wong sequence with nc-ABP PIT), `2404.07986` (*"Trading Determinism for Noncommutativity in Edmonds' Problem"*, bib/overview only).
  - All remaining titles in `37/37` inspected (overlap with Gate 2's `21/21` `OCv2` + `1503.08601v2` already audited by `watch-4` and `audit-2`; older theses noted in §3).
- **OpenCitations v2 (`HTTP 200`):** `OCv2_STACS` (`10.4230/LIPIcs.STACS.2014.397`) **`21/21`** (same 21 works as Gate 2's `jcss.2015.04.006`), `OCv2_ARX` (`10.48550/arXiv.1307.6429`) **`0`**, `OCv2_NSU` (`10.1007/s10107-016-1042-2`) **`16/16`** (all 16 previously resolved via CrossRef in `audit-2` `/tmp/audit-lit-ivanyos-rk1.md`, 0 hits).
- **arXiv API (`tools/arxiv_fetch.py query` — closed `audit-2` `Wong sequence` `429`):**
  - `all:"Wong sequence"` (`7` entries, incl. `2511.17035v1` DAEs, `2305.09984v1` scanned above, `2201.07575v1` descriptor systems, `2004.10443v3` $2\times 2$ partitioned matrix — none addresses Q-A).
  - `all:"product basis" AND all:"NP-hard"` (incl. `2510.03225v3` quantum foundations, unrelated).
  - `all:"rank-one" AND all:"spanning" AND all:"matrix space"` (`2`: `2611.29017v1` Banach spaces/Dunford–Pettis property, unrelated; `1307.6429v2` itself).
  - `all:"1307.6429"` (`0`).
- **MathOverflow / CSTheory `search_web` (closed Gate 2 empty-summary failure):**
  - `"rank-one basis" OR "rank-1 basis" OR "rank-one generated" site:mathoverflow.net OR site:cstheory.stackexchange.com` → clear (ROG convex cones, low-rank matrix pursuit, $(\varphi,\Gamma)$-modules, local systems).
  - Two additional `search_web` queries (`"Generalized Wong sequences" OR "1307.6429" "2025" OR "2026" "rank-one" OR "rank-1" OR "basis"`, `"Ivanyos" "Qiao" "rank-one" OR "rank-1" "basis" "NP-hard" OR "hard" OR "polynomial" 2016..2026`) → clear (referencing `1307.6429` and `1503.08601` only).
- **Additional fresh checks (`HTTP 200`):** CrossRef `10.1016/j.jcss.2015.04.006` (`is-referenced-by-count: 18`), HexagonMath (`rank-one generated`: `0`, `Wong sequence`: `0`), Zenodo (`"rank-one basis" OR "rank-1 basis" OR "rank-one generated"`: `0`), `tools/novelty_grep.py` (`0/292` files), `tools/isitsolved_watch.py query` (`1307.6429` → `{}`, `Wong sequences` → `{}`).

## 2. Disclosed Residuals & Scope Notes

- **OpenAlex `filter=cites:W2200115418` (`cited_by_count: 41`, `2026: 7`):** still `HTTP 429` (shared IP daily budget exhausted; resets `~2026-12-22T04:40Z`). Log `W2200115418[41, 2026:7]` to `watch/quota.txt` for the next OA reset (~`4` net OA-only items beyond `S2 37/37` + `OCv2 21/21`, noting `3` of the `7` 2026 OA items may be non-arXiv/not yet in S2).
- **Semantic Scholar partial `429`/`404`:** `ARXIV:1307.6429` and `ARXIV:1503.08601` returned `429`, `DOI:10.4230/LIPIcs.STACS.2014.397` returned `404` (while `DOI:10.1016/j.jcss.2015.04.006` returned `200`, `37/37` `next=None`).
- **Paywalled / unread bodies:** Closed-access Elsevier *JCSS* 81(7):1373–1386 VoR PDF (verified via `arXiv:1307.6429v2` `rkone_journal_24062014.tex` + open-access *STACS 2014* PDF + CrossRef); older/thesis S2 entries `#24`–`#25` (*Algorithms for finite rings*, 2016) and `#32`–`#36` (incl. 2018 thesis *Applications of matrix spaces in quantum information and computational complexity*, no open PDF found).
- **Context note for `RESULTS.md`:** keep `hexagon:` prefix on `2612.04044`, and note `1503.08601v2` Appendix A L3029 decision remark (non-sequitur from Håstad/Hillar–Lim) and `Gurvits 2002` `HMIP` as flagged in `AUDIT.md` §4.
