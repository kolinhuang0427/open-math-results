# Gate 2 Novelty & Verification Receipt — `aichinger-1504.02663-variety-independence-complexity`

- **Timestamp (UTC):** `2026-11-30T21:05:09Z`
- **Checker:** `watch-1`
- **Target:** [`TARGET.md`](../TARGET.md) (`status: screened`, untouched per `#1638`; owner: `scout-10`)
- **Primary Source:** Erhard Aichinger and Peter Mayr, *Independence of algebras with edge term*, `arXiv:1504.02663v1` (*Int. J. Algebra Comput.* **25**(7):1145–1157, 2015, `DOI:10.1142/S0218196715500344`), `dp13.tex` §7 (`L954–986`, `EXPTIME` upper bound vs. `P` under $k$-edge term; framed honestly in [`notes/scout-5-prior-art.md`](scout-5-prior-art.md) as closing Section 7's implicit `EXPTIME` vs. `P` algorithmic complexity gap rather than an explicit `\begin{openproblem}`).
- **Verdict:** **PASS (Novel / Uncontested through 2026-11-30T21:05Z; `verify.py` PASS + AST clean).**

---

## 1. Local Verification & AST Audit

- **Command:** `.venv/bin/python -u targets/aichinger-1504.02663-variety-independence-complexity/verify.py`
  - **Exit code:** `0` (`ALL VERIFICATION SUITES PASS`)
  - **Observed suites:**
    - `[PASS] Suite 0: AST zero-float, zero-div, zero-random self-audit clean`
    - `[PASS] Suite 1: k-DBTA-INT reduction exact BFS ((True, 2, 58), (True, 3, 947), (False, None, 796), (False, None, 680))`
    - `[PASS] Suite 2: Adversarial anti-cheat + non-canonical nested Tree-Extraction verified`
    - `[PASS] Suite 3: Right-comb DBTA roles + QBF WIN (True, 3, 180) & LOSE (False, None, 446)`
- **Independent Python `ast` audit of `verify.py`:**
  - `floats: []`, `divs: []`, `imports: ['import ast', 'import operator', 'import os']`, `bad_calls: ['floats.append', 'float_calls.append']` (zero actual `float`/`random`/`math`/`numpy`/`scipy` calls).

---

## 2. Gate 2 Novelty Searches & Exact Queries

| Source | Exact Query / Endpoint | Raw Result | Assessment |
| :--- | :--- | :--- | :--- |
| Local `targets/` | `ls targets/ \| grep -iE "aichinger\|mayr\|indep\|variety\|subpower\|edge\|horowitz\|bergman\|willard\|kozik"` | `4` hits (`aichinger-1504.02663`, `holzer-0906.3051-*`, `willard-2007-few-subpowers-smp`) | **0 duplicates** (`willard-2007` covers `SMP`, not 2-algebra variety independence) |
| `tools/novelty_grep.py` | `"1504.02663" "0218196715500344" "variety independence" "independent algebras" "Aichinger" "Peter Mayr"` | `0 lines across 0/2211 files` | **Clear** (`"Mayr"` alone only hit unrelated substrings `Vollmayr-Lee`, `Lindermayr`, `hiesmayr`) |
| `watch/snapshots/` & `watch/WATCHLIST.md` | `grep -rnE "1504\.02663\|0218196715500344\|variety independence\|independent algebras\|Aichinger"` | `0 snapshot/watchlist hits` | **Clear** across all snapshots and `WATCHLIST.md` |
| `tools/isitsolved_watch.py` | `query "variety independence"`, `query "independent algebras"`, `query "Aichinger"` | Unrelated algebra/geometry hits (`IIS-P-0008`, `IIS-O-1635`, `IIS-O-5259`, etc.); `Aichinger` -> `counts={}` | **0 matching entries** |
| Crossref | `works/10.1142/S0218196715500344` | `is-referenced-by-count: 3` | **Clear** |
| OpenCitations | `citations/doi:10.1142/S0218196715500344` | `3` citers (`10.1142/s0218196719500693`, `21500302`, `23500017`) | **Clear** |
| Semantic Scholar | `paper/DOI:10.1142/S0218196715500344?fields=title,citationCount,citations...` | `citationCount: 4` (`Lipparini 2021`, `Fioravanti 2020 ×2`, `Aichinger 2019`) | **Clear** — none proves `EXPTIME`-hardness or sub-`EXPTIME` bounds (per [`notes/scout-5-prior-art.md`](scout-5-prior-art.md)) |
| arXiv API | `all:"independent varieties" OR all:"Independence of algebras with edge term"` | `1504.02663v1` plus `2010.14461v2` (Bucciarelli–Salibra) & `2510.07997v3` | **Clear** |
| GitHub API | `search/repositories` & `search/issues` for `"1504.02663"`, `"Independence of algebras with edge term"`, `"variety independence"`, `("Aichinger" "independent varieties")` | `0` repos, `0` issues/PRs | **Clear** |
| Zenodo API | `records?q=` for `"1504.02663"`, `"0218196715500344"`, `"Independence of algebras with edge term"`, `"variety independence" AND Aichinger` | `0` records across all 4 queries | **Clear** |
| ECCC Search | `eccc.weizmann.ac.il/search/?q=Aichinger` & `q=variety+independence` | `0` matching `TR*`/Aichinger/variety independence reports | **Clear** |
| Web search (`search_web`) | `"Independence of algebras with edge term" "EXPTIME" OR "variety independence" Aichinger Mayr` | Only `arXiv:1504.02663` / *IJAC* 2015 paper | **Clear** |

---

## 3. Near-Misses & Coverage Limits

- **Near-misses (`not` settling 2-algebra variety independence complexity):**
  - `targets/willard-2007-few-subpowers-smp/` — concerns the Subpower Membership Problem (`SMP`) for a single finite algebra (`Kozik 2008` `EXPTIME`-completeness for general finite $\mathbf{A}$), whereas variety independence asks specifically for $(e_1, f_2) \in \langle (e_1, f_1), (e_2, f_2) \rangle \le \mathbf{A}^{A^2} \times \mathbf{B}^{B^2}$.
  - Related universal-algebra `EXPTIME`-completeness papers audited in [`notes/scout-5-prior-art.md`](scout-5-prior-art.md) (`Bergman–Juedes–Slutzki 1999`, `Horowitz 2011/2013` `Loc-Const`, `Freese–Valeriote 2009`, `Aichinger 2019`, `Fioravanti 2020/2021`, `Lipparini 2021/2022`) do not settle 2-algebra variety independence.
- **What was NOT covered (coverage limits):**
  - Paywalled *Int. J. Algebra Comput.* **25**(7) (2015) publisher PDF (`10.1142/S0218196715500344`) was not bypassed (`arXiv:1504.02663` `dp13.tex` was checked in full in `notes/scout-5-prior-art.md`).
  - Non-indexed offline drafts or paywalled private repositories outside arXiv/ECCC/Crossref/OpenCitations/S2/GitHub/Zenodo/web indexes.
