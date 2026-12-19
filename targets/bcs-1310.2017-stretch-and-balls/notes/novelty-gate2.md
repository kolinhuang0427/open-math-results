# Gate 2 Novelty Receipt — `bcs-1310.2017-stretch-and-balls`

- **Checked UTC:** `2026-12-12T00:04:05Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior resolutions found across checked sources; **exact statement of Jiang–Yehudayoff 2022 `arXiv:1807.00626v3` Theorem 1 verified**)
- **Exact Target:** Benjamini, Cohen & Shinkar (`arXiv:1310.2017v1` / `ECCC TR13-138`, Oct 2013; *FOCS 2014* `DOI:10.1109/focs.2014.17`; *Israel J. Math.* 2016 `DOI:10.1007/s11856-016-1302-0`), §5 ll. 1270–1285: sharp `2c_0 sqrt(n) + O(1)` maximum stretch bijection `{0,1}^n -> B_0 ∪ B_1` for diametrically opposed Hamming balls of size `2^{n-1}`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 114/391 files truncated on `"Cohen"` substring):**
   - Command: `.venv/bin/python tools/novelty_grep.py "1310.2017" "TR13-138" "Benjamini" "Cohen" "Shinkar" "maxstretch" "Hamming balls" --max-per-file 5 --max-total 20`
   - Result: `0` relevant hits (hits were Cohen–Lenstra, Cohen–Rider, Cohen–Addad, Benjamini–Kozma–Lovász–Romik–Tardos).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1310.2017"`, `"TR13-138"`, `"maxstretch"`, `"diametrically opposed"`.
   - Result: `counts={}` on all four queries.
3. **ECCC Primary Report Page:**
   - URL: `https://eccc.weizmann.ac.il/report/2013/138/` (Revision #1, Oct 31, 2013 — only added a reference from Viola; no later revisions).
4. **Published Versions & Citation Tracking (Crossref + OpenCitations + OpenAlex):**
   - ***FOCS 2014* (`DOI:10.1109/focs.2014.17`):** `CR cited=4`, `OA c=9`, **all `3/3` OC DOIs resolved:**
     - `2015-11-14` `10.1002/rsa.20623` (*Juntas in the $\ell_1$-grid and Lipschitz maps between discrete tori*)
     - `2020-07-23` `10.1145/3404858` (*A Lower Bound for Sampling Disjoint Sets*)
     - `2016-07-26` `10.1145/2934308` (*Quadratic Maps Are Hard to Sample*)
   - ***Israel J. Math.* 2016 (`DOI:10.1007/s11856-016-1302-0`):** `CR cited=3`, `OA c=8`, **all `3/3` OC DOIs resolved:**
     - `2015-11-26` `10.1007/s11856-015-1265-6` (*On the failure of concentration for the $\ell_\infty$-ball*)
     - `2017-12-19` `10.1017/s0963548317000578` (*On Lipschitz Bijections Between Boolean Functions*, `arXiv:1501.03016` — HTML verified: studies `Majority -> Dictator` bijections on `{0,1}^n`, not `{0,1}^n -> B_0 ∪ B_1`)
     - `2020-11-16` `10.1017/s0963548320000541` (*Lipschitz bijections between boolean functions* — answers 4 questions of Rao–Shinkar on Boolean-function bijections, not diametrically opposed balls)
5. **GitHub (`gh search code`):** `"1310.2017"` -> Chinese medical ISSN `0578-1310.2017.*` and Quake map coordinates noise only.
6. **Web Search (`google_search`, 3 queries):** `"Bi-Lipschitz Bijection between the Boolean Cube and the Hamming Ball"`, `"diametrically opposed" "Hamming balls" "stretch" OR "bijection"`, `"TR13-138" Benjamini Cohen Shinkar` -> **0 prior resolutions.**

## External Theorem Verification (`arXiv:1807.00626v3`, Jiang–Yehudayoff)

Fetched `https://arxiv.org/html/1807.00626v3` and verified **Theorem 1** (*Isoperimetric inequality for Hamming balls*) verbatim:
> For every $\rho \in (0, 1/2)$, there is a positive integer $n_0$ so that the following holds. For every $n \ge n_0$, $R \le n/2$, and $\mathcal{A} \subseteq \mathcal{B}_n(R)$, if $|\mathcal{B}_n(\lfloor \rho n\rfloor)| \le |\mathcal{A}| \le |\mathcal{B}_n(R)| - |\mathcal{B}_n(\lfloor \rho n\rfloor)|$, then the vertex boundary of $\mathcal{A}$ in the Hamming ball $B_n(R)$ satisfies $|\partial_{B_n(R)} \mathcal{A}| \ge \frac{\rho^{3/2}}{18\sqrt{n}} \min(|\mathcal{A}|, |\mathcal{B}_n(R)\setminus\mathcal{A}|)$.

## Uncovered Gaps

- Semantic Scholar `/citations` for `arXiv:1310.2017` returned HTTP `429` (`OA` reports `c=9` for `FOCS 2014` and `c=8` for `IJM 2016`, so `~5–6` citers beyond OC's `6` unique DOIs were not individually listed via S2/OA).
- Note metadata addition for `TARGET.md`: add published DOIs `10.1109/focs.2014.17` (*FOCS 2014*) and `10.1007/s11856-016-1302-0` (*Israel J. Math.* 2016).
- `10.1017/s0963548320000541` and `10.1002/rsa.20623` full texts not read (abstracts/titles indicate different problems).
- X/Twitter not directly browsed (web search only).
