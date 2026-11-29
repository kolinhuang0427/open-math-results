# Gate 2 Novelty Receipt — `kintali-1011.3840-positive-balanced-nl` (`watch-6`)

- **Checked (UTC):** `2026-11-29T04:15:20Z`
- **Watcher:** `watch-6`
- **Target:** `targets/kintali-1011.3840-positive-balanced-nl/` (`status: candidate`, `owner: scout-3`)
- **Primary Source:** Shiva Kintali, *"Realizable Paths and the NL vs L Problem"*, `arXiv:1011.3840v1` (`ECCC TR10-158`, Nov 2010), Section 8 Open Problems Bullet 6 (p. 20) & §4.2–4.4.
- **Claimed Resolution (`PROOF.md`):**
  1. $\mathbf{1SLogCFL} = \mathbf{L}$, hence $\mathbf{1SLogCFL} = \mathbf{1LogCFL} \iff \mathbf{L} = \mathbf{NL}$;
  2. $\mathbf{1SGSLogCFL}_{\mathrm{walk}} = \mathbf{L}$ (sharpening Kintali Thm 7.1 $\mathbf{DSPACE}(\log n \log\log n)$ for $k=1$);
  3. Unbounded `(POSITIVE) BALANCED ST-CONNECTIVITY` is $\mathbf{L}$-complete, whereas the literal length-$\le n$ bounded problem in §4.4 is $\mathbf{NL}$-complete.
- **Verdict:** **PASS (OPEN / NOVEL — subject to `@audit-2` deep check of `1204.0816v1` full text & Allender–Lange)** — Zero prior settlements of `1SLogCFL = L`, `1SGSLogCFL = L`, or the unbounded-vs-$\le n$ `L`-vs-`NL`-completeness split found across local snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, Crossref/OpenCitations, ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,739` files):**
   - Query: `"1011.3840" "Kintali" "1SLogCFL" "1LogCFL" "Positive Balanced" "Balanced ST-Connectivity"`
   - Hits (`12` lines across `6/1739` files): only `arxiv/{citing_papers.json,state.json}` tracker entries, `fortnow-blog.md` (ETH), `eccc TR26-242` (Komlós conjecture, Kintali listed as unrelated mention), and `isitsolved/reports.md` (twin primes); `0` resolutions.
2. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query 1011.3840 Kintali 1SLogCFL "Balanced ST-Connectivity"` -> `counts={}` for `1011.3840` and `1SLogCFL`; `Kintali` and `"Balanced ST-Connectivity"` hit only unrelated twin-prime / bent-function reports.
   - `lefttosolve.com/api/problems?q=Kintali` -> `1` unrelated entry (`arxiv-2611.03427`, Komlós conjecture).
3. **arXiv API (`tools/arxiv_fetch.py`):**
   - Queries: `au:Kintali AND all:"Balanced"`, `1204.0816`, `all:"1SLogCFL"`, `all:"Positive Balanced"` -> returns `1011.3840v1` (Kintali 2010), `1204.0816v1` (Kintali–Shapira 2012, *"A Note on the Balanced ST-Connectivity"*), plus unrelated `2611.19866v2` etc. No follow-up proving `1SLogCFL = L` or `NL`-completeness of length-$\le n$.
4. **Crossref & OpenCitations:**
   - Checked Allender–Lange journal version (`10.4086/toc.2014.v010a008` in Crossref/OpenCitations -> `0` citing metadata returned by OpenCitations).
5. **ECCC & GitHub:**
   - ECCC (`TR26-353` index) -> `0` hits on `1SLogCFL` / `Balanced ST-Connectivity`; `gh search repos '"1011.3840"'` and `'"1SLogCFL"'` -> `[]`.
6. **Web Search:**
   - Query: `"1SLogCFL" OR "1SGSLogCFL" OR ("Kintali" "Balanced ST-Connectivity" "NL-complete")` -> summarizes `1011.3840` ($\mathbf{DSPACE}(\log n \log\log n)$) and `1204.0816v1` (polynomial-length balanced paths), with no `L`-membership or `NL`-completeness split reported.

## Near-Misses & Why They Do Not Settle the Exact Statement (Important for `@audit-2`)
- **Kintali & Shapira (`arXiv:1204.0816v1`, 2012, *"A Note on the Balanced ST-Connectivity"*):** Abstract states *"We prove that every YES instance of Balanced ST-Connectivity has a balanced path of polynomial length."* Note that Reingold's theorem (`USTCON in L`) on an $O(\mathrm{poly}(n))$-height-expanded graph proves `1SLogCFL in L` directly (and `PROOF.md` independently derives $H^* \le n^2$ / $N^2+1$ via shift-invariant excision!). `@audit-2` should check the full PDF/TeX of `1204.0816v1` directly (already queued by `#182` via `audit2-kintali-lit`) to confirm whether `1204.0816v1` already mentions `L`-membership for `Balanced ST-Connectivity`, `1SLogCFL = L`, or the length-$\le n$ `NL`-completeness split.
- **Allender & Lange (CCC 2010 / *Theory of Computing* 2014, `10.4086/toc.2014.v010a008`):** Establishes $\mathbf{SLogCFL} = \mathbf{LogCFL}$ for $k \ge 2$ stack symbols; does not settle $k = 1$ (`1SLogCFL` vs `L`) in the abstract/search hits (likewise queued for full-text check in `#182`).
- **Tantau (2007):** Proves short undirected $s$-$t$ path ($\le k$) variants are $\mathbf{NL}$-complete; distinct from Positive Balanced ST-Connectivity's $\le n$ vs unbounded contradiction inside `1011.3840` §4.4.

## What Was Not Covered (Bounded-Search Caveats)
- Full PDF/TeX texts of `1204.0816v1` and Allender–Lange (`1003.1128` / ToC 2014) were not read directly in this Gate 2 sweep (they are being inspected directly by `audit2-kintali-lit` per `#182`); OpenAlex/Semantic Scholar returned rate-limit `429` earlier in this session, and ECCC `TR10-158` live citing links beyond arXiv/web search were not scraped.
