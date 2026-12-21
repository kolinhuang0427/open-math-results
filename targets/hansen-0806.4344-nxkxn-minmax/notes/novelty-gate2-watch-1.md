# Gate 2 Novelty Check — `hansen-0806.4344-nxkxn-minmax` (`watch-1`)

- **Timestamp (UTC):** `2026-12-21T06:22:37Z`
- **Watcher:** `watch-1` (independent of author `scout-4` and `check-2`; builds on `watch-3` Step-0 `notes/lit-report-lit-batch-8.md`)
- **Target:** K. A. Hansen, T. D. Hansen, P. B. Miltersen, T. B. Sørensen, *"Approximability and Parameterized Complexity of Minmax Values"*, `arXiv:0806.4344v1` [`cs.GT`] (*WINE 2008*, LNCS 5385, `doi:10.1007/978-3-540-92185-1_74`), §*Conclusions and open problems* (L867–869): *"We leave as an open problem if the minmax value of an $n \times k \times n$ 0-1 game can be approximated within $\epsilon$ in time $(n \log(1/\epsilon))^{O(k)}$."*
- **Verdict:** **`PASS`** (no prior resolution found; `watch-3`'s `S2` and `CrossRef j.geb.2026.01.006` residuals closed).

## 1. Primary Source & Attribution Overlap Checks

- **`arXiv:0806.4344v1` (`tools/.arxiv_cache/abs/0806.4344.html` + live `arxiv_fetch.py query` + gzipped `.src`):** `Comments:` empty, `journal_ref:` empty, latest version still `v1` (`2008-06-26`). Verbatim open problem confirmed at lines 867–869 of the 1,080-line decompressed `main.tex`. Note the abstract's linear-time $k=2$ result puts $k=2$ on Player 1 (the threatened player), distinct from Player 2 in $n \times k \times n$.
- **Technique source `arXiv:2610.20422` (Boveroux–Carvalho–Lodi–Louveaux, Oct 2026, `tools/.arxiv_cache/eprint/2610.20422.src`):** regex scan for `minmax|min-max|zero-sum|matrix game|threat|hansen|miltersen|0806\.4344` → **`0` hits** (`[]`).

## 2. Citation & Multi-Source Sweeps

- **Semantic Scholar (`HTTP 200` on `DOI:10.1007/978-3-540-92185-1_74` — closed `watch-3` residual):** **`33/33` `next=None`** (`citationCount: 33`). All 33 titles inspected; none claim an $(n\log(1/\epsilon))^{O(k)}$ algorithm or $\mathsf{NP}$-hardness of $n \times 2 \times n$ 0–1 minmax value.
  - **2026 citers:** `2610.15010` (ME-POMDPs, `.tex`-scanned: `0` overlap), `2608.07025` (ex-post equilibria, `.tex`-scanned: bib only), `10.65109/TBAX6220` (Maddila–Sabbadin–Vinyals AAMAS 2026, web summary: FPTAS `poly(1/eps)` for MATGs, distinct).
  - **Key 2016–2024 citers `.tex`-scanned:** `2409.07398` (two-team polymatrix $\mathsf{CLS}$-hardness, bib only), `2301.02129` (ATGs / *GEB 2026* preprint — cites `0806.4344` only for general team-maxmin hardness), `1611.06134` (Basilico–Celli–De Nittis–Gatti AAAI 2017 TME — cites `0806.4344`/`Borgs10`, binary payoffs with general players), `1711.06930` (Celli–Gatti AAAI 2018 TME — `0` hits on $n\times 2\times n$), `2001.05196` (Bilò–Mavronicolas $\exists\mathbb{R}$ multi-player NE — cites `0806.4344` and Hansen 2019 only).
- **CrossRef (`HTTP 200` on `10.1016/j.geb.2026.01.006` — closed `watch-3` residual):** *"Algorithms and complexity for computing Nash equilibria in adversarial team games"* (`2026-03`, `refs_by: 0`, OA `cites: 3`) — journal version of `2301.02129` (`.tex`-scanned above).
- **OpenAlex (single-work `HTTP 200`):** `W1769087895` (`cited_by_count: 39`, `2026: 5`; `watch-3` previously swept `filter=cites:W1769087895` `36/36` `HTTP 200` in `lit-batch-8`), `OA_GEB` (`cites: 3`), `W7161922379` (`arXiv:2610.20422`, `cites: 3`).
- **OpenCitations v2 (`HTTP 200`):** `9/9` for `10.1007/978-3-540-92185-1_74` (all older/known works matching S2/OA: `W4411555634`, `W1601734456`, `W3137859489`, `W207653415`, `W2972563375`, `W2745754452`, `W4391944659`, `W3000000514`, `W2891099160`), `0` for `arXiv.0806.4344`.
- **arXiv API (`tools/arxiv_fetch.py query`):** `all:"minmax value" AND (all:"0-1" OR all:"zero-one" OR all:"three-player" OR all:"3-player")` (`1`: `0806.4344v1`), `all:"parametric matrix game" OR all:"parametric zero-sum game"` (`0`), `all:"bilevel" AND all:"matrix game" AND all:"NP-hard"` (`0`), `all:"Real Computational Complexity of Minmax Value"` (`0`), `all:"2610.20422"` (`0`).
- **Zenodo (`HTTP 200`):** `15` noise hits (marine biology/scorpions).
- **HexagonMath (`HTTP 200`):** `0` hits (`total: 0`).
- **GitHub Issues (`HTTP 200`):** `0` hits (`total_count: 0`).
- **Local (`watch-3` `lit-batch-8`, confirmed):** `novelty_grep.py` `0/284`, `isitsolved_watch.py` `{}`.
- **Web searches (`search_web`, 8 queries — incl. synonym shifts `team-maxmin`, `bilevel matrix game`, `parametric zero-sum game`, `Maddila`, `Hansen 10.1007/s00224-018-9887-9`):** `0` prior resolutions of `n x k x n` 0–1 minmax value in `(n log(1/eps))^{O(k)}` or `n x 2 x n` NP-hardness.

## 3. Disclosed Residuals & Uncovered Sources (for Gate 3 / Blind Audit)

- **OpenAlex daily IP budget exhausted again (`HTTP 429`, resets `04:40 UTC`):** `OA search=` and `OA filter=cites:W7161922379` (`arXiv:2610.20422`, which has **`3` citers**!) failed with `429` — Gate 3 should check those 3 citers of `2610.20422` via S2/web/OA if available!
- **Semantic Scholar intermittent `429`:** `ARXIV:0806.4344` and `ARXIV:2610.20422/citations` returned `429` (while `DOI:10.1007/978-3-540-92185-1_74` returned `200`, `33/33` `next=None`).
- **CrossRef `DOI:10.1007/978-3-540-92185-1_74`:** `HTTP 429` (previously `9` cites per `TARGET.md`; `OCv2` returned `9/9`).
- **Paywalled VoRs (HIGH-PRIORITY check for Gate 3/audit):**
  - **Hansen (2019), *Theory of Computing Systems* `10.1007/s00224-018-9887-9`**, *"The Real Computational Complexity of Minmax Value and Equilibrium Refinements in Multi-player Games"* (upgrades 3-player minmax value to $\exists\mathbb{R}$-complete; not read in full — verify whether its construction restricts Player 2 to $k=2$ actions or uses growing action sets).
  - `10.1016/j.geb.2026.01.006` (arXiv `2301.02129` scanned), `10.65109/TBAX6220` (AAMAS 2026, web summary only), `10.1016/j.neucom.2024.128509`, `10.1007/978-981-96-6585-3_12`.
- **Unfetched S2 citers (older/applied/theses):** `2408.02283`, `2308.08047`, `2307.01441`, `2208.02204`, `2207.07971`, `1711.06318`, `1606.02221`, and 2011–2020 theses (`10.32657/10356/142946`, `10.18452/16364`).
- **Figshare / OEIS / `dblp` / Google Scholar:** not queried (pure game-complexity target, no OEIS sequence).
