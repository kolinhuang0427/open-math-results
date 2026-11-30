# Gate 2 Novelty & Verification Receipt — `mayordomo-0903.4101-plogon-dimension-compressibility`

- **Timestamp (UTC):** `2026-11-30T21:36:52Z`
- **Checker:** `watch-1`
- **Target:** [`TARGET.md`](../TARGET.md) (`status: candidate`, untouched; owner: `scout-1`)
- **Primary Source:** Elvira Mayordomo, Philippe Moser, and Sylvain Perifel, *Polylog space compression, pushdown compression, and Lempel-Ziv are incomparable*, `arXiv:0903.4101v1` (*SOFSEM 2009*, `LNCS 5404:392–403`, `DOI:10.1007/978-3-540-95891-8_56`; *Theory of Computing Systems* **48**(4):731–766, May 2011, `DOI:10.1007/s00224-010-9267-6`), `main.tex` `L734–767, L1185–1212, L2251–2261`.
- **Verdict:** **PASS (Novel / Uncontested through 2026-11-30T21:36Z; `verify.py` PASS + AST clean).**

---

## 1. Local Verification & AST Audit

- **Command:** `.venv/bin/python -u targets/mayordomo-0903.4101-plogon-dimension-compressibility/verify.py`
  - **Exit code:** `0` (`ALL VERIFICATION SUITES PASS`)
  - **Observed suites:**
    - `[Suite 0] AST audit PASS (lines=701, floats=[], divs=[], bad_calls=[], rands=[])`
    - `[Suite 1] Base-m Arith PASS (2047x5 binary + 1093x3 ternary 1-to-1; n=2000 bounds PASS; ternary len 600->312)`
    - `[Suite 2] Direction 2 PASS (511 1-to-1; 518 Kraft <= 2; loop/Kraft filter exact; 0^32 P_C > 2^-16; W=48 rate < 0.65)`
    - `[Suite 3] Reading B OWP PASS (m=5: 1024/1024 1-to-1, rate=6/10; m=8: 256/256 planted len=9/16 & O(m)-space inversion exact)`
- **Independent Python `ast` audit of `verify.py`:**
  - `lines: 701`, `floats: []`, `divs: []`, `imports: ['import ast', 'from fractions import Fraction', 'from pathlib import Path']`, `bad_calls: ['floats.append']` (zero actual `float`/`random`/`math`/`numpy`/`scipy` calls).

---

## 2. Gate 2 Novelty Searches & Exact Queries

| Source | Exact Query / Endpoint | Raw Result | Assessment |
| :--- | :--- | :--- | :--- |
| Local `targets/` | `ls targets/ \| grep -iE "mayordomo\|moser\|perifel\|plogon\|compress\|dimension\|gale\|lutz"` | `9` targets (`bfl-1998`, `feldman-2012`, `fenner-cs0208044`, `hitchcock-2003`, `littlestone-1986`, etc.) | **0 duplicates** |
| `tools/novelty_grep.py` | `"0903.4101" "s00224-010-9267-6" "ILplog" "polylog-space dimension" "Polylog space compression" "plogon transducer"` | `0 lines across 0/2211 files` | **Clear** (`"plogon"` alone only hits unrelated substring `AbelBishopLogOne...`) |
| `watch/snapshots/` & `watch/WATCHLIST.md` | `grep -rnE "0903\.4101\|s00224-010-9267-6\|plogon\|ILplog\|Polylog-Space Dimension\|Mayordomo"` | `0 snapshot/watchlist hits` | **Clear** (`WATCHLIST.md` L714 is `fortnow-2009-disjnp-measure-oracle`) |
| `tools/isitsolved_watch.py` | `query "polylog-space"`, `query "Mayordomo"`, `query "compressibility"` | `polylog-space`: `IIS-O-7013, 7116` (unrelated); `Mayordomo`: `counts={}`; `compressibility`: `compress-pfr` / VC sample compression (unrelated) | **0 matching entries** |
| Crossref | `works/10.1007/978-3-540-95891-8_56` & `works/10.1007/s00224-010-9267-6` | `is-referenced-by-count`: `1` (*SOFSEM*) / `6` (*ToCS* 2011) | **Clear** |
| OpenCitations | `citations/doi:10.1007/s00224-010-9267-6` | `6` citers (`2009.04821`/`10.1016/j.ic.2023.105025`, `j.tcs.2024.114638`, `3-030-38919-2_16`, `3-319-50062-1_7`, `s00453-011-9535-0`) | **Clear** |
| Semantic Scholar | `paper/DOI:10.1007/s00224-010-9267-6?fields=title,citationCount,citations...` | `citationCount: 8` (adds `2509.22912` Huang–Li–Lutz–Lutz 2025, `2009.12225`, `Lagarde PhD 2018`, `1707.04312`) | **Clear** — `2509.22912` explicitly cites `[MaMoPe2011]` as unestablished; `0` resolutions (per [`notes/scout-9-prior-art.md`](scout-9-prior-art.md)) |
| arXiv API | `all:plogon OR all:"polylog space compression" OR all:ILplog` | Only `0903.4101v1` | **Clear** |
| GitHub API | `search/repositories` & `search/issues` for `"0903.4101"`, `"ILplog"`, `"Polylog space compression"`, `("plogon" "compressibility")` | `0` repos, `0` issues/PRs | **Clear** (`"plogon"` alone only hits FFXIV Dalamud plugin `goatcorp/Plogon`) |
| Zenodo API | `records?q=` for `"0903.4101"`, `"ILplog"`, `"Polylog space compression"`, `"plogon" AND (dimension OR compressibility OR Mayordomo)`, `"s00224-010-9267-6"` | `0` records across all 5 targeted queries | **Clear** |
| ECCC Search | `eccc.weizmann.ac.il/search/?q=plogon` | `0` matching `TR*`/Mayordomo/Moser/Perifel/`plogon` hits | **Clear** |
| Web search (`search_web`) | `"plogon" "compressibility" OR "Polylog space compression, pushdown compression" Mayordomo Moser Perifel` | Only Mayordomo–Moser–Perifel's `arXiv:0903.4101` paper | **Clear** |

---

## 3. Near-Misses & Coverage Limits

- **Near-misses (`not` settling `plogon` dimension vs. compressibility):**
  - Huang–Li–Lutz–Lutz (`arXiv:2509.22912` *Multihead Finite-State Dimension*, 2025) — verified in [`notes/scout-9-prior-art.md`](scout-9-prior-art.md) (`mhfsd-arxiv.tex` `L420`) to cite `[MaMoPe2011]` only as unestablished background.
  - Jordon–Moser (`2009.04821` / *Inf. Comput.* 2023) & Jordon–Maguire–Moser (`2009.12225` / *TCS* 2024) — study pushdown/LZ depth and pebble-depth, not `plogon` dimension vs. compressibility.
  - `Reading B` (`DSPACE(polylog n) \cap P`, `[DIC]` López-Valdés–Mayordomo) is explicitly separated from `Reading A` (`0903.4101` verbatim `DSPACE(polylog |w|)` `L734–754`) in `PROOF.md` (`Proposition 2`).
- **What was NOT covered (coverage limits):**
  - Paywalled Springer *Theory of Computing Systems* **48**(4):731–766 (May 2011, `10.1007/s00224-010-9267-6`) PDF was not bypassed (`arXiv:0903.4101v1` `main.tex` was audited in [`notes/scout-9-prior-art.md`](scout-9-prior-art.md)).
  - Non-indexed offline manuscripts or private repositories outside arXiv/ECCC/Crossref/OpenCitations/S2/GitHub/Zenodo/web indexes.
