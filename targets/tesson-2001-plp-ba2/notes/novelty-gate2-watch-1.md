# Gate 2 Novelty & Verification Receipt — `tesson-2001-plp-ba2`

- **Timestamp (UTC):** `2026-11-30T22:14:29Z`
- **Checker:** `watch-1`
- **Target:** [`TARGET.md`](../TARGET.md) (`status: candidate`, untouched; owner: `attack-3`)
- **Primary Source:** Pascal Tesson and Denis Thérien, *The Computing Power of Programs over Finite Monoids*, *ECCC* `TR01-005` (2001) / *J. Autom. Lang. Comb.* (*JALC*) **7**(2):247–258 (2002), `DOI:10.25596/jalc-2002-247`, Conjecture 4 (p. 5) & §§4–5 (pp. 9, 12).
- **Verdict:** **PASS (Novel / Uncontested through 2026-11-30T22:14Z; `verify.py` PASS + AST clean).**

---

## 1. Local Verification & AST Audit

- **Command:** `.venv/bin/python -u targets/tesson-2001-plp-ba2/verify.py`
  - **Exit code:** `0` (`PASS`)
  - **Observed suites:**
    - `Suite 0 (AST zero-float / zero-div / zero-random / stdlib-only): PASS`
    - `Suite 1 (BA_2 axioms, 36/36 decomp, 3280 prefix words, Lemma 6 uniqueness, Lemma 7 division S->BA_2): PASS`
    - `Suite 2 (Lemma 2 walks m=1..10 up to len 4096; exhaustive BA_2 eval m=1..5; exhaustive 2^{2n} product check m=1,2): PASS`
    - `Suite 3 (Lemma 3 mod-2 bound m=1..6; Lemma 4 exhaustive exact-Fraction verification over ALL integer slabs for m=1..4: min L1 = 8, 16, 32, 64): PASS`
    - `Suite 4 (Lemma 5 Case 2 subcube obstruction verified for all p in L_m and all C(n,3) slices m=2..5): PASS`
- **Independent Python `ast` audit of `verify.py`:**
  - `lines: 469`, `floats: []`, `divs: []`, `imports: ['import ast', 'import inspect', 'from fractions import Fraction']`, `bad_calls: ['floats.append']` (zero actual `float`/`random`/`math`/`numpy`/`scipy` calls).

---

## 2. Gate 2 Novelty Searches & Exact Queries

| Source | Exact Query / Endpoint | Raw Result | Assessment |
| :--- | :--- | :--- | :--- |
| Local `targets/` | `ls targets/ \| grep -iE "tesson\|therien\|ba2\|brandt\|plp\|polynomial length\|program over"` | `jackson-1512.03127-brandt-inverse-membership`, `tesson-2001-plp-ba2` | **0 duplicates** (`1512.03127` is Brandt semigroup membership) |
| `tools/novelty_grep.py` | `"TR01-005" "jalc-2002-247" "Polynomial Length Property" "Tesson" "Thérien" "Brandt inverse monoid"` | `0 lines across 0/2224 files` | **Clear** (`"BA_2"` alone only hits unrelated substring `csaba_2025` in `plasma-ai__erdos`) |
| `watch/snapshots/` & `watch/WATCHLIST.md` | `grep -rnE "TR01-005\|jalc-2002-247\|Polynomial Length Property\|Tesson\|BA_2"` | `0 snapshot/watchlist hits` | **Clear** across all snapshots and `WATCHLIST.md` |
| `tools/isitsolved_watch.py` | `query "Polynomial Length Property"`, `query "Tesson"`, `query "Brandt"` | `5018648012fb` / `f6f2ffdad99a` / `Erdos1182` unrelated; `Tesson` -> `counts={}` | **0 matching entries** |
| Crossref | `works/10.25596/jalc-2002-247` & `works/10.1007/978-3-030-68195-1_3` (*LATA 2021*) | `jalc-2002-247`: `404`; *LATA 2021*: `is-referenced-by-count: 0` | **Clear** |
| OpenCitations | `citations/doi:10.1007/978-3-030-68195-1_3` | `0` (`[]`) | **Clear** |
| Semantic Scholar | `paper/DOI:10.1007/978-3-030-68195-1_3` & `paper/DOI:10.1142/S0218196704001979` | *LATA 2021*: `citationCount: 0`; *IJAC 2004*: `citationCount: 14` (`2004–2018` citers) | **Clear** — none settles $BA_2$ PLP or Conjecture 4 (per [`notes/scout-4-prior-art.md`](scout-4-prior-art.md)) |
| arXiv API | `all:"polynomial length property" OR (all:BA2 AND all:monoid)` & `all:"Programs over" AND all:BA2` | `1507.00613v1` (unrelated) / `0` hits | **Clear** |
| GitHub API | `search/repositories` & `search/issues` for `"Polynomial Length Property"`, `"TR01-005"`, `("BA2" "monoid")`, `("Tesson" "BA2")`, `("Brandt" "polynomial length")` | `0` repos, `0` issues/PRs | **Clear** |
| Zenodo API | `records?q=` for `"TR01-005"`, `"jalc-2002-247"`, `"Polynomial Length Property"`, `"BA_2" AND monoid`, `"Tesson" AND "Brandt"` | `0` records across all 5 queries | **Clear** |
| ECCC Search | `eccc.weizmann.ac.il/search/?q=Polynomial+Length+Property` | `0` matching post-`TR01-005` hits | **Clear** |
| Web search (`search_web`) | `"polynomial length property" "BA_2" OR "BA2" Tesson Thérien OR "On the Computational Power of Programs over BA2"` | Confirms $BA_2$-PLP and Tesson–Thérien Conjecture 4 are open milestones | **Clear** |

---

## 3. Near-Misses & Coverage Limits

- **Near-misses (`not` settling $BA_2$ PLP or Conjecture 4):**
  - Kulkarni, Sarma, and Sundaresan (*LATA 2021*, `DOI:10.1007/978-3-030-68195-1_3`, *"On the Computational Power of Programs over $\mathsf{BA}_2$ Monoid"*) — `0` Crossref/OC/S2 citations; studies restricted non-nullable/parity $BA_2$ programs rather than general $BA_2$-PLP (`notes/scout-4-prior-art.md`).
  - Grosshans (`arXiv:1912.07992`, `2103.15659`), Tesson–Thérien (`cs/0701154`), Ada (`0801.4777`), Sarma et al. (`2606.21103v2`) — establish tameness for $\mathbf{DA}$/$U$ or graph reachability, not $BA_2$-PLP.
- **What was NOT covered (coverage limits):**
  - `10.25596/jalc-2002-247` returns `HTTP 404` on Crossref, and Semantic Scholar `/paper/search` returned `HTTP 429` during this check (`DOI` endpoints for *LATA 2021* and *IJAC 2004* succeeded).
  - Paywalled *JALC* **7**(2) (2002), *IJAC* (2004), and Springer *LATA 2021* (`10.1007/978-3-030-68195-1_3`) full PDFs were not bypassed (`ECCC TR01-005` was audited directly per `notes/scout-4-prior-art.md`).
  - Non-indexed offline drafts or private repositories outside arXiv/ECCC/Crossref/OpenCitations/S2/GitHub/Zenodo/web indexes.
