# Gate 2 Novelty & Prior-Art Check — `yamakami-cs0407015-hypersimple-random-oracle`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/yamakami-cs0407015-hypersimple-random-oracle/` (`arXiv:cs/0407015v2` `L1438` & `L1201–1257` / *TCS* 347 (2005) 90–129, Tomoyuki Yamakami & Toshio Suzuki, *"Resource Bounded Immunity and Simplicity"*).
- **Open Question:** Section 7 Item 5: construct an oracle $A$ with a $\mathrm{p}\text{-}K^A$-hypersimple (and $\Sigma^{\mathrm{P}}_k(A)$-simple / $\Pi^{\mathrm{P}}_k(A)$-immune) behavior relative to a random oracle / polynomial-time hypersimplicity question (`L1438`).

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py` and `tools/isitsolved_watch.py query` -> `0` hits for `L1438` / hypersimple random-oracle settlement (`yamakami-2004-ph-immune-simple-oracle` is an earlier settled sibling target for a distinct question in `cs/0407015`).
   - `watch/snapshots/discovered/` (`CATALOG.json`: `2,131` tracked repos, `1,951` full snapshots, `253` `mathesis-papers/*`, including `VladimirReshetnikov/ProveIt`), `eccc.weizmann.ac.il` (`353` 2026 reports, latest `TR26-354`), `hexagonmath.org` (`2,067` works, latest `2612.00047`), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlaps.
2. **GitHub & Zenodo:**
   - `gh search code '"0407015" hypersimple'` -> `0` hits; `gh search code '"hypersimple" "random oracle" yamakami'` -> `0` hits.
   - Zenodo API (`"0407015"`) -> `0` records.
3. **Citations & Literature (2004–Nov 2026):**
   - Crossref & OpenCitations for `doi:10.1016/j.tcs.2005.03.055`: `4` / `4` recorded citations.
   - Checked cached `tools/.arxiv_cache/eprint/2610.05315/*.tex`: `0` hits for `hypersimpl`, `hyperimmun`, `yamakami`, `0407015`, or `selective`.
   - `search_web` on `"yamakami" "hypersimple" OR "hyperimmune" "random oracle" OR "0407015"` returned only general references to `cs/0407015` and unrelated Yamakami/Suzuki papers; no settlement of `L1438` hypersimple random-oracle question found through Nov 2026.
   - *Disclosure:* Elsevier *TCS* 347(1–2) (`doi:10.1016/j.tcs.2005.03.055`) publisher VoR PDF is paywalled; `arXiv:cs/0407015v2` primary source was audited directly.
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`331` lines, AST clean) exited `0` (`YAMAKAMI_HYPERSIMPLE_RANDOM_ORACLE_VERIFY_PASS`), also independently verified by `check-3` (`#2027`).
