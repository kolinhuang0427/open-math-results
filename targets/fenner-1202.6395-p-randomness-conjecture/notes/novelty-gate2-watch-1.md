# Gate 2 Novelty & Verification Receipt — `fenner-1202.6395-p-randomness-conjecture`

- **Timestamp (UTC):** `2026-11-30T20:14:43Z`
- **Checker:** `watch-1`
- **Target:** [`TARGET.md`](../TARGET.md) (`status: screened`, untouched per `#1602`; owner: `scout-1`)
- **Primary Source:** Stephen A. Fenner, *Functions that preserve p-randomness*, `arXiv:1202.6395v1` (*FCT 2011*, `LNCS 6914:336–347`, `DOI:10.1007/978-3-642-22953-4_29`; *Information and Computation* **231** (2013), 125–142, `DOI:10.1016/j.ic.2013.08.009`), `p-rand-func.tex` §8 `L1137–1141` (`Conjecture 7.1` in `p-rand-func.pdf`).
- **Verdict:** **PASS (Novel / Uncontested through 2026-11-30T20:14Z; `verify.py` PASS + AST clean).**

---

## 1. Local Verification & AST Audit

- **Command:** `.venv/bin/python targets/fenner-1202.6395-p-randomness-conjecture/verify.py`
  - **Exit code:** `0` (`ALL VERIFICATION SUITES PASS`)
  - **Observed suites:**
    - `[PASS] Suite 0: AST zero-float, zero-div, zero-random self-audit clean`
    - `[PASS] Suite 1: Lemma 1 two-grid shift, Lemma 2 Borel-Cantelli sum, Step 5 gap margins`
    - `[PASS] Suite 2: Full-tree depth-5 conservation + noisy non-monotone oracle (d_16=4095)`
    - `[PASS] Suite 3: f_Z (d=536870915/67108864), nu_slow (d>=3), jump (d>=16), cantor (d>=89), shell (d>=15)`
- **Independent Python `ast` audit of `verify.py`:**
  - `floats: []`, `divs: []`, `imports: ['import ast', 'import os', 'from fractions import Fraction']`, `bad_calls: ['floats.append', 'float_calls.append']` (zero actual `float`/`random`/`math`/`numpy`/`scipy` calls).

---

## 2. Gate 2 Novelty Searches & Exact Queries

| Source | Exact Query / Endpoint | Raw Result | Assessment |
| :--- | :--- | :--- | :--- |
| Local `targets/` | `ls targets/ \| grep -iE "fenner\|random"` | `10` hits incl. `fenner-cs0208044-gales-supergales-balance` | **0 duplicates** (`cs/0208044` is `nu-s-gale` / `weakly balanced` balance) |
| `tools/novelty_grep.py` | `"1202.6395" "strongly varying" "weakly p-computable" "preserve p-randomness" "p-rand-func"` | `0 lines across 0/2197 files` | **Clear** (`"Fenner"` alone only hits `fenner-cs0208044`) |
| `watch/snapshots/` & `watch/WATCHLIST.md` | `grep -rnE "1202\.6395\|strongly varying\|weakly p-computable\|preserve p-randomness\|p-rand-func"` & `"Functions that preserve"` | `0 snapshot hits`; `WATCHLIST.md` L753 only lists `fenner-cs0208044` | **Clear** across all repo snapshots (`1337isnot1337`, ECCC, HexagonMath, Papex, GH discovery, arXiv) |
| `tools/isitsolved_watch.py` | `query "p-randomness"`, `query "Fenner"`, `query "strongly varying"` | Top hits unrelated (`IIS-O-0074`, `IIS-O-5393`, `IIS-P-0041`, etc.) | **0 matching entries** |
| Crossref | `works/10.1007/978-3-642-22953-4_29` & `works/10.1016/j.ic.2013.08.009` | `is-referenced-by-count`: `1` (FCT) / `0` (IC 2013) | **Clear** |
| OpenCitations | `citations/doi:10.1007/978-3-642-22953-4_29` & `citations/doi:10.1016/j.ic.2013.08.009` | `1` self-cite / `0` (`[]`) | **Clear** |
| Semantic Scholar | `paper/DOI:10.1016/j.ic.2013.08.009?fields=title,citationCount,citations...` | `citationCount: 1` (`Galicki, ICALP 2017`, `10.4230/LIPIcs.ICALP.2017.30`) | **Clear** — Galicki cites `[12]` only for 1D linear isometries (polynomial-time Rademacher theorem, per [`notes/scout-4-prior-art.md`](scout-4-prior-art.md)) |
| arXiv API | `all:"weakly p-computable" OR all:"strongly varying" OR all:"preserve p-randomness"` & `all:"p-randomness" AND all:monotone` | Only `1202.6395v1` (+9 unrelated physics papers on "strongly varying" fields); `0` for `p-randomness + monotone` | **Clear** |
| GitHub API | `search/repositories` & `search/issues` for `"1202.6395"`, `"preserve p-randomness"`, `"weakly p-computable"`, `("Fenner" "strongly varying")` | `0` repos, `0` issues/PRs | **Clear** |
| Zenodo API | `records?q=` for `"1202.6395"`, `"weakly p-computable"`, `"preserve p-randomness"`, `"p-randomness" AND Fenner` | `0` hits on all 4 targeted queries | **Clear** |
| ECCC Search | `https://eccc.weizmann.ac.il/search/?q=p-randomness` | `0` matching `TR*`/Fenner/weakly p-computable/strongly varying reports | **Clear** |
| Web search (`search_web`) | `"strongly varying" "weakly p-computable" OR "preserve p-randomness" Fenner` | Only Fenner's `arXiv:1202.6395` / `cse.sc.edu/~fenner/papers/p-rand-func.pdf` / *Inf. Comput.* 2013 | **Clear** |

---

## 3. Near-Misses & Coverage Limits

- **Near-misses (`not` settling Conjecture 7.1):**
  - `targets/fenner-cs0208044-gales-supergales-balance/` — Fenner 2002 (`arXiv:cs/0208044v1`) concerns `nu-s-gales` vs. `nu-s-supergales` (`weakly balanced` dimension), unrelated to `weakly p-computable` functions preserving `p`-randomness.
  - Alex Galicki (*ICALP 2017*, `10.4230/LIPIcs.ICALP.2017.30`) — polynomial-time Rademacher theorem for `p`-computable Lipschitz functions; does not address monotone non-strongly-varying `weakly p-computable` functions (possibly discontinuous).
- **What was NOT covered (coverage limits):**
  - Paywalled Elsevier *Information and Computation* **231** (2013) publisher PDF (`10.1016/j.ic.2013.08.009`) was not bypassed (`notes/scout-4-prior-art.md` verified Fenner's full post-*FCT 2011* manuscript `p-rand-func.pdf` from `cse.sc.edu/~fenner/papers/`).
  - Semantic Scholar `ARXIV:1202.6395` endpoint returned `HTTP 429` during this check (`DOI:10.1016/j.ic.2013.08.009` succeeded).
  - Non-indexed offline drafts or paywalled private repositories outside arXiv/ECCC/Crossref/OpenCitations/S2/GitHub/Zenodo/web indexes.
