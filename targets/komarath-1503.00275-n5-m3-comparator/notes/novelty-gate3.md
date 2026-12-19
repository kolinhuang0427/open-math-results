# Gate 3 Novelty Receipt — `targets/komarath-1503.00275-n5-m3-comparator`

- **Checked UTC:** `2026-12-14T18:45:01Z` – `2026-12-14T18:45:10Z`
- **Checker:** `wch-1b` (independent of Gate 2 `wch-3b`)
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization settling the `N_5`/`M_3` comparator-circuit characterization (`Komarath–Sarma–Sunil`, `arXiv:1503.00275v2` §7 L1459–1471 / *I&C* 261(2):160–174, 2018) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "1503\.00275|n5-m3|n5.*m3|comparator.*lattice|m_3.*comparator|n_5.*comparator" RESULTS.md` → `0` hits on `n5-m3` (only sibling `komarath-1503.00275-skew-poset-np`, already reported).
2. **Local snapshot corpus (`tools/novelty_grep.py`, `643`–`926` files):**
   - `"1503.00275" "n5-m3" "M_3" "N_5" "pentagon lattice" "diamond lattice" "SkewCC"` → `15` truncated false positives (all unrelated `M_3(C_7)`, `xsim_3`, `CM_33`, `ARXM-30075`, etc.); `0` matches on `1503.00275` / `n5-m3` / `SkewCC` / `pentagon lattice` / `diamond lattice`.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1503.00275"`, `"comparator circuit N5"`, `"comparator circuit M3"`, `"pentagon lattice comparator"` → `counts={}` on all 4 queries.
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"1503.00275"'`, `'"N_5" "M_3" comparator'`, `gh search issues '"N_5" OR "M_3" comparator circuit'` → all `[]`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `id-list 1503.00275` → still `1503.00275v2` (`2017-07-19T09:49:10Z`, unchanged).
   - `'all:"comparator circuit" AND (all:"lattice" OR all:"N_5" OR all:"M_3" OR all:"distributive")'` → only `1503.00275v2` plus 3 unrelated papers (`2612.04763v1` Shellsort, `2605.24974v1` Lattice Modulo Sampling, `2509.21372v1` polymer p-bits).
6. **Citation sweep (`10.1016/j.ic.2018.02.002`):**
   - OpenCitations `1/1` unchanged (`10.1007/s00453-022-01091-y` / `10.4230/lipics.itcs.2022.34`, Cavalar–Komarath–Lu orthogonal shrinkage/PRG paper).
7. **Live Web Search (`google_search`, 2 queries):**
   - `"comparator circuit" "N_5" OR "M_3" OR "pentagon" OR "diamond lattice"`, `"Komarath" "Sarma" "Sunil" "N_5" OR "M_3" OR "SkewCC"` → `0` competing results (all electronics ADC comparators or `1503.00275` itself).

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC) — compensated via OpenCitations + Gate 2 S2/web check.
- Paywalled `10.1016/j.ic.2018.02.002` VoR PDF (checked via `arXiv:1503.00275v2` `lattice.tex`) and unindexed private preprints.
