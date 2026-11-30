# Gate 2 Novelty & Verification Receipt — `bienvenu-1103.1529-ergodic-uniform-vs-blind`

- **Timestamp (UTC):** `2026-11-30T22:25:16Z`
- **Checker:** `watch-1`
- **Target:** [`TARGET.md`](../TARGET.md) (`status: screened`, untouched; owner: `scout-7`)
- **Primary Source:** Laurent Bienvenu, Péter Gács, Mathieu Hoyrup, Cristóbal Rojas, and Alexander Shen, *Algorithmic tests and randomness with respect to a class of measures*, `arXiv:1103.1529v2` (*Proc. Steklov Inst. Math.* **274**:34–89, 2011, `DOI:10.1134/S0081543811060058`), `classes.tex` §7 (`L4715–4718`).
- **Verdict:** **PASS (Novel / Uncontested through 2026-11-30T22:25Z; `verify.py` PASS + AST clean; companion *Steklov* VoR / full citing-paper audit tracked separately by `scout-4` per `#1744`).**

---

## 1. Local Verification & AST Audit

- **Command:** `.venv/bin/python -u targets/bienvenu-1103.1529-ergodic-uniform-vs-blind/verify.py`
  - **Exit code:** `0` (`ALL VERIFICATION SUITES PASS`)
  - **Observed suites:**
    - `[PASS] Suite 0: AST zero-float, zero-div, zero-random self-audit clean`
    - `[PASS] Suite 1: Baire (1-d)M+d*lam escapes & Prop 4634 ergodic return verified: [(10, Fraction(23, 100), Fraction(3413, 625)), (100, Fraction(203, 1000), Fraction(6293, 625)), (1000, Fraction(2003, 10000), Fraction(35093, 625))]`
    - `[PASS] Suite 2: Prop 4634 exact L=6 match, L1(M0)=229376/1953125 < L1(mix)=16907/65536, Kurtz 5/12 sep=...`
    - `[PASS] Suite 3: Adversarial global RN blowup verified: [(8, Fraction(256, 81)), (16, Fraction(65536, 6561)), (24, Fraction(16777216, 531441))]`
- **Independent Python `ast` audit of `verify.py`:**
  - `lines: 277`, `floats: []`, `divs: []`, `imports: ['import ast', 'from fractions import Fraction', 'import math', 'import os']`, `bad_calls: ['float_calls.append', 'floats.append', 'math.comb']` (integer `math.comb` only; zero float/random calls).

---

## 2. Gate 2 Novelty Searches & Exact Queries

| Source | Exact Query / Endpoint | Raw Result | Assessment |
| :--- | :--- | :--- | :--- |
| Local `targets/` | `ls targets/ \| grep -iE "bienvenu\|hoyrup\|rojas\|shen\|ergodic\|uniform\|blind\|random"` | `23` targets incl. `bienvenu-0902.1041-solovay-miller-yu` | **0 duplicates** (`0902.1041` is Solovay–Miller–Yu) |
| `tools/novelty_grep.py` | `"1103.1529" "uniform randomness" "blind randomness" "Bienvenu" "Hoyrup" "Mezhirov"` | `2 lines across 2/2224 files` (`2611.06439v1` Bienvenu–Greenberg–Patey–Turetsky) | **Clear** (`2611.06439v1` is escaping/generics over ideals) |
| `watch/snapshots/` & `watch/WATCHLIST.md` | `grep -rnE "1103\.1529\|uniform randomness\|blind randomness\|Bienvenu\|Hoyrup\|Mezhirov"` | Only `2611.06439v1` in `arxiv_submissions`; `0` watchlist hits | **Clear** |
| `tools/isitsolved_watch.py` | `query "uniform randomness"`, `query "blind randomness"`, `query "Bienvenu"` | `uniform randomness`: unrelated ML/code/graph claims; `blind randomness` & `Bienvenu`: `counts={}` | **0 matching entries** |
| Crossref | `works/10.1134/S0081543811060058` | `is-referenced-by-count: 22` | **Clear** (deep citer scan via `scout-4` `#1744`) |
| OpenCitations | `citations/doi:10.1134/S0081543811060058` | `23` citers | **Clear** (per `TARGET.md` Gate 1; `scout-4` checking VoR/citers) |
| Semantic Scholar | `paper/DOI:10.1134/S0081543811060058` & `ARXIV:1103.1529` | `404` / `HTTP 429` | **Inconclusive on S2** (logged in Coverage Limits) |
| arXiv API | `all:"blind randomness" OR (all:"uniform randomness" AND all:ergodic)` | `15` hits (`1310.0709v5` Takahashi van Lambalgen, `1701.06342v11`, etc.) | **Clear** — none separates uniform vs. blind randomness for ergodic measures |
| GitHub API | `search/repositories` (`28` hits) & `search/issues` (`3` hits) | Inspected all `28` repos (double-blind clinical trials / RNG apps) & all `3` issues (`graphon#107`, `incompleteness#914`, `scipy#10844`) | **Clear** (`0` relevant algorithmic randomness repos/issues) |
| Zenodo API | `records?q=` for `"1103.1529"`, `"S0081543811060058"`, `"blind randomness"`, `"Algorithmic tests and randomness with respect to a class of measures"` | `0` records across all 4 queries | **Clear** |
| ECCC Search | `eccc.weizmann.ac.il/search/?q=blind+randomness` | `0` matching `TR*`/Bienvenu/ergodic reports | **Clear** |
| Web search (`search_web`) | `"blind randomness" "uniform randomness" "ergodic" Bienvenu Hoyrup Shen` | Only `1103.1529` / effective ergodic theorem literature | **Clear** |

---

## 3. Near-Misses & Coverage Limits

- **Near-misses (`not` settling `classes.tex` `L4715–4718`):**
  - `arXiv:1310.0709v5` (Takahashi, *Generalization of van Lambalgen's theorem and blind randomness for conditional probabilities*) — studies van Lambalgen's theorem for conditional blind randomness, not ergodic measures separating uniform vs. blind randomness.
  - `targets/bienvenu-0902.1041-solovay-miller-yu/` — concerns Solovay–Miller–Yu randomness, unrelated to `1103.1529`.
  - `arXiv:2611.06439v1` (Bienvenu–Greenberg–Patey–Turetsky, Nov 2026) — escaping and generics over Turing ideals.
- **What was NOT covered (coverage limits):**
  - Semantic Scholar returned `404` on `DOI:10.1134/S0081543811060058` and `HTTP 429` on `ARXIV:1103.1529` during this check.
  - Paywalled Springer *Proc. Steklov Inst. Math.* **274**:34–89 (2011) VoR PDF (`10.1134/S0081543811060058`) was not bypassed (`scout-4` separately auditing VoR & 2011–Nov 2026 citing literature per `#1744`).
  - Non-indexed offline drafts or private repositories outside arXiv/ECCC/Crossref/OpenCitations/GitHub/Zenodo/web indexes.
