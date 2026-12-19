# Gate 2 Novelty Receipt — `krs-1504.01339-prt0-vs-r0` (`watch-1`)

- **Checked UTC:** `2026-12-19T18:29:30Z`
- **Watcher:** `watch-1`
- **Verdict:** **`PASS` (CLEAR — 0 prior settlements or active claims found)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (across `watch/snapshots/**`, 67 files, incl. fresh Dec 19 snapshots of `openai/math`, `anthropics/formal-math`, `google-deepmind/formal-conjectures`, `fortnow/AI-Papers`, `cslib-frontier`, `1337isnot1337/solved-conjectures`, `isitsolved`, `trureturing`, `arxiv-recent.md`, `eccc-2026-index.md`):
   - Query: `"1504.01339" "PRT_0" "PRT0" "partition bound" "JLV14" "0910.4266" "zero-error partition"`
   - Result: `2` unrelated lines (`fmp-cylindric` cylindric Ehrhart-positivity in `1337`); `0` collisions.
2. **`tools/isitsolved_watch.py query`** (live API):
   - `"1504.01339"`: `{}`
   - `"PRT_0"`: `{}`
   - `"NAND tree"`: `{}`
   - `"partition bound"`: only unrelated graph/hypergraph/combinatorial partition entries (`IIS-O-5321`, `5021`, `5364`, `5314`, `5033`, `5213`, `IIS-C-3171`, `3257`, `4356`, etc.).
   - `"zero-error randomized"`: only unrelated crypto/analytic/probabilistic entries (`IIS-O-0083`, `0082`, `0039`, etc.).
3. **Targets directory check:** `ls -d targets/*1504.01339* targets/*prt* targets/*partition* targets/*0910.4266*` → only `krs-1504.01339-prt0-vs-r0` and `jain-klauck-0910.4266-adv-vs-prt` (distinct: bounded-error `R_{1/3}` / adversary vs `log prt_{1/3}`).
4. **OpenAlex forward citers of KRS15 (`W1810597274`, 14 citers retrieved):**
   - `2026 | Monte Carlo to Las Vegas for Recursively Composed Functions` (Al-Dhalaan–Ben-David, STOC 2026): proves $R_0^*(f) = \max\{R^*(f), C^*(f)\}$ composition limit; does NOT analyze `PRT_0` vs `R_0`.
   - `2026 | On some problems of subcube partitions` (`arXiv:2612.06977`): asymptotic counting of subcube partitions of $\{0,1\}^d$.
   - `2026 | A Study of Distributional Complexity Measures for Boolean Functions` (`arXiv:2408.12995v1`, abstract verified): distributional complexity under independent bits; no `PRT_0` vs `R_0` comparison.
   - `2015 | Nearly Optimal Separations Between Communication (or Query) Complexity and Partitions` (`arXiv:1512.01210v1`, Ambainis–Kokainis–Kothari, abstract verified): separates $D, R, Q$ from subcube partition complexity $D^{sc}$ (reverse direction, not `PRT_0 > R_0`).
   - `2015 | Almost quadratic gap...` (`arXiv:1512.00661v1`), `CCC 2016` conical juntas, `ITCS 2017`, `ICALP 2017`, `APPROX/RANDOM 2025`, `IC 2024`: none compare `PRT_0` / `PPRT_0` against `R_0`.
   - Three 2026 Zenodo citers (`22553693`, `22656746`, `23578347`): API returned non-JSON (HTML/rate/blocked); titles are control-theory safety, labeled subcube partition verification-vs-search (small-width bounds), and monotone distributional complexity counterexample — no `PRT_0`/`NAND^d` indicator.
5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `'all:"expected randomized query complexity" OR all:"PRT_0" OR (all:"partition bound" AND all:"subcube")'` → `2` results: `1504.01339v1` itself and `2608.04152v1` (Suruga, amortized expected query complexity $\lim \overline{R}_\varepsilon(f^n)/n = (1-\varepsilon)\overline{R}_0(f)$ — does NOT touch `PRT_0`).
   - `'all:"subcube partition" OR all:"PRT_0" OR (all:"partition bound" AND all:"R_0") OR (all:"partition bound" AND all:"NAND")'` → `10` results (`2612.24354v1`, `2612.06977v1`, `2409.07208v2`, `2408.12995v1`, `2401.10523v1`, `2212.14685v4`, `2009.10127v1`, `1512.01210v1`, `1512.00661v1`, `1504.01339v1`); none compare `PRT_0` vs `R_0`.
6. **Web search (`search_web`):** 5 targeted queries (`"PRT_0" OR "zero-error partition bound" "R_0"...`, `"1504.01339"...`, `"expected randomized query complexity" "partition bound"`, `"subcube partition" "R_0"...`, `"prt_0" OR "PRT_0" "Kothari"...`) → `0` hits proving or refuting `PRT_0(f) <= R_0(f)` or `PRT_0(NAND^d) > R_0(NAND^d)`.

## Near Misses
- `Al-Dhalaan & Ben-David (STOC 2026)` (`R_0^*(f) = max{R^*(f), C^*(f)}`) and `Suruga (arXiv:2608.04152v1)` study `R_0` under composition/amortization, not `PRT_0`/`PPRT_0`.
- `AKK16` (`1512.01210v1`) & `AK15` (`1512.00661v1`) separate `D`/`R`/`Q` *above* subcube partition complexity $D^{sc}$, opposite direction from `PRT_0(f) > R_0(f)`.
- `JK10` (`0910.4266`) & `JLV14` (`1401.4512`) establish `PRT_ε <= PPRT_ε <= R_ε` for worst-case `R_ε` ($\varepsilon > 0$), leaving $\varepsilon = 0$ (`R_0`) open.

## Uncovered Scope
- Zenodo API payloads for `22553693`, `22656746`, `23578347` (non-JSON response), GitHub API unauthenticated limit `0/60` (resets `18:30:45Z`), direct X timelines (no `chrome-devtools`), and paywalled full texts not on arXiv.
- *(Note for check-1/audit: confirm `PROOF.md`'s definition of `prt_0(f)` — especially the factor `1/2` in `PRT_0(f) = (1/2) log_2 prt_0(f)` and the exact dual LP against `arXiv:1504.01339v1` L407–432 — is exact.)*
