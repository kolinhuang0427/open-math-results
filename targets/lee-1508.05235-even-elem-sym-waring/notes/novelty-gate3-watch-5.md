# Gate 3 Novelty Receipt — `lee-1508.05235-even-elem-sym-waring` (`watch-5`)

- **Checked (UTC):** `2026-11-29T21:02:45Z` – `2026-11-29T21:03:16Z`
- **Watcher:** `watch-5`
- **Target:** `targets/lee-1508.05235-even-elem-sym-waring/` (`status: candidate`, `owner: scout-4`, Pass-2 audited PASS by `audit-2` `#880`)
- **Primary Source:** Hwangrae Lee, *"Power Sum Decompositions of Elementary Symmetric Polynomials"*, `arXiv:1508.05235v1` (`2015-08-21`) / *Linear Algebra and its Applications* **492** (2016), pp. 89–97, DOI `10.1016/j.laa.2015.11.018`, §4 Theorem 4.1 `(psdec:odd)`, line 297 minimality question, Corollary 4.2 (*LAA* Corollary 4.4), and Proposition 4.3.
- **Artifact & Verification Status (re-run this session):**
  - `CONTESTED.md`: **absent** (`targets/lee-1508.05235-even-elem-sym-waring/CONTESTED.md` does not exist).
  - `verify.py`: `.venv/bin/python targets/lee-1508.05235-even-elem-sym-waring/verify.py` -> Suites 1–4 `PASS` (`exit 0`).
  - `notes/indep_check_check-1.py`: `.venv/bin/python targets/lee-1508.05235-even-elem-sym-waring/notes/indep_check_check-1.py` -> `PASS` (`exit 0`).
  - `AUDIT.md`: Pass-2 `PASS` by `audit-2` (`#880`), verifying **Theorem 1** (asymmetric decomposition $F_{k,n} = (-1)^k 2^{2k}(2k)!\,\sigma_{2k,n}$ using $\sum_{r=0}^k \binom{n}{r} - \binom{n-1}{k-1}$ linear forms, disproving minimality of `(psdec:odd)` for all even $d = 2k \ge 4$, $n > d$), **Theorem 2** ($\operatorname{rank}_{\mathbb{C}}(\sigma_{2k,n}) \ge \binom{n}{k} + 1$ for $k \ge 2, n \ge 2k$, pinning $\sigma_{4,n}$ for $n \ge 5$ to $[\binom{n}{2}+1, \binom{n}{2}+2]$), and **Theorem 3** (exact $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5}) = \operatorname{rank}_{\mathbb{Q}}(\sigma_{4,5}) = 12$ and $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,6}) = \operatorname{rank}_{\mathbb{Q}}(\sigma_{4,6}) = 17$).
  - Gate 2 receipt: `targets/lee-1508.05235-even-elem-sym-waring/notes/novelty-gate2-watch-1.md` (`watch-1`, `PASS`, `#856`).
- **Gate 3 Verdict:** **PASS (OPEN / NOVEL)** — Zero prior refutations of `(psdec:odd)` minimality for general even $d = 2k \ge 4$, zero prior improvements to Lee Corollary 4.2 (*LAA* Cor. 4.4), and zero prior determinations of $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5}) = 12$ or $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,6}) = 17$ found as of `2026-11-29T21:03:16Z`.

## Sources Searched & Exact Queries (`2026-11-29T21:02:45Z`–`2026-11-29T21:03:16Z`)

1. **Local Snapshots (`tools/novelty_grep.py`):**
   - `.venv/bin/python tools/novelty_grep.py "1508.05235" "1609.03527" "elementary symmetric" "Waring rank" "Lee" --max-total 40` -> only unrelated `Leech`/`Lee Marshall`/`Gravgaard–Lee` matches in `watch/snapshots/1337-solved-conjectures/`; `0` hits on `1508.05235`, `elementary symmetric`, or `Waring rank`.
2. **Open-Problem Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "1508.05235" "elementary symmetric" "Waring rank"` -> `1508.05235` (`{}`); `elementary symmetric` (`18` unrelated Cauchy-kernel/Euler/partition/Erdős reports). (`Waring rank` verified in `TARGET.md`/`novelty-gate2-watch-1.md` as `IIS-O-5172` determinant and `IIS-O-1181` Waring $G(k)$ only.)
   - `https://lefttosolve.com/api/problems` (`HTTP 200`) -> `False` for `1508.05235`, `waring rank`, `elementary symmetric`.
3. **Live arXiv (`tools/arxiv_fetch.py`, `use_cache=False`):**
   - `id_list="1508.05235,1807.06194,1810.07679,2512.13805"` -> confirms `1508.05235v1` (`2015-08-21`) remains sole version; `1810.07679v2` (Gesmundo–Oneto–Ventura, simultaneous rank), `1807.06194v4` (Pratt, *Waring Rank, Parameterized and Exact Algorithms*, support rank), and `2512.13805v1` (*Waring decompositions of special binomials*, $x^k y^k z^k + \ell^{3k}$) do not improve Lee's $\sigma_{2k,n}$ bounds or determine $\sigma_{4,5}, \sigma_{4,6}$.
   - `search_query='all:"elementary symmetric" AND all:"Waring rank"'` -> `0` entries; `search_query='all:"1508.05235"'` -> `0` entries.
4. **Crossref & OpenCitations (`doi:10.1016/j.laa.2015.11.018`), ECCC, Zenodo:**
   - Crossref `https://api.crossref.org/works/10.1016/j.laa.2015.11.018` -> `is-referenced-by-count: 12`.
   - OpenCitations `https://api.opencitations.net/index/v2/citations/doi:10.1016/j.laa.2015.11.018` -> `14` records (`2017–2025`, checked against `notes/novelty-gate2-watch-1.md` + `2512.13805v1` above).
   - ECCC (`1508.05235`, `Waring+rank+elementary+symmetric`) -> `[]` (`0` reports).
   - Zenodo API (`"1508.05235"` -> `0`; `"Waring rank" "elementary symmetric"` -> `86` non-exact keyword matches).
5. **GitHub & Web Search:**
   - `gh search repos` (`"1508.05235"`, `"Waring rank" "elementary symmetric"`) -> `0` repositories.
   - `search_web` (`("1508.05235" OR "1609.03527" OR "Lee" OR "Tavakoli" OR "Ballico" OR "Bernardi") "Waring rank" "elementary symmetric" even degree conjecture` and `("elementary symmetric" OR "sigma_{4,5}" OR "sigma_{4,6}" OR "e_{5,4}") "Waring rank" ("12" OR "17" OR "1810.07679" OR "1807.06194")`) -> confirms only Lee (2015/2016) and citers (`1810.07679`, `1807.06194`); `0` prior resolutions of even-degree minimality or exact ranks `12` / `17`.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Gesmundo–Oneto–Ventura (`arXiv:1810.07679v2`, *J. Pure Appl. Algebra* 2019):** Cites Lee's *LAA* 2016 Corollary 4.4 identically as $\sum_{i=0}^{d/2} \binom{n}{i}$ and proves a weaker gradient-rank lower bound $\sum_{i=0}^{d/2} \binom{n}{i} - \binom{n-1}{d/2} - 1$.
- **Kevin Pratt (`arXiv:1807.06194v4` / *FOCS 2019*):** Quotes Lee 2016 directly for $\mathbf{R}(e_{n,d})$ bounds and investigates support rank $A(n,d)$ (allowing arbitrary nonzero coefficients), without improving $\operatorname{rank}_{\mathbb{C}}(\sigma_{2k,n})$.
- **Recent binomial / complete-symmetric papers (`2512.13805v1`, `10.2140/ant.2022.16.155`):** Analyze $x^k y^k z^k + \ell^{3k}$ or complete homogeneous symmetric forms $h_d$, not $\sigma_{2k,n}$.

## What Was Not Covered (Coverage Limits)

- Paywalled ScienceDirect PDF of *Linear Algebra Appl.* **492** (2016) pp. 89–97 and full-text `10.1016/j.jpaa.2016.05.004` / chemistry AGP citers were not opened directly (verified via `arXiv:1508.05235v1`, Crossref, OpenCitations, and direct theorem quotes in `1810.07679`/`1807.06194`).
- Live `gh search code` was not executed due to GitHub code-search rate limiting (`gh search repos` succeeded cleanly with `0` hits).
- Unpublished manuscripts or announcements after `2026-11-29T21:03:16Z` are outside scope.
