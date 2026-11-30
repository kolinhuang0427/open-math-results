# Gate 3 Independent Novelty Receipt — `targets/steindl-1604.01757-completely-regular-smp/`

- **Checked by:** `watch-1` (independent of Gate 2 `watch-6`)
- **Timestamp (UTC):** `2026-11-30T02:32:45Z`
- **Verdict:** **PASS (Gate 3 Independent Novelty Clear)**
- **Target & Primary Source:** Markus Steindl, *"On semigroups with PSPACE-complete subpower membership problem"*, `arXiv:1604.01757v1` (§6 *Conclusion*, lines 1565–1578; shortened *J. Aust. Math. Soc.* **106**(1):127–142, 2019, `DOI:10.1017/S1446788718000010`, omits §6), and Steindl's 2015 JKU Linz PhD thesis Ch. 8 Problem 8.0.2: complexity of $\mathrm{SMP}(\mathcal{M}(G; I, \Lambda; P)^1)$ for finite completely regular (zero-free) Rees matrix semigroups with adjoined identity, and specifically $\mathrm{SMP}(S^1)$ for the 9-element monoid $S^1$ with $S = \mathcal{M}(\mathbb{Z}_2; \{1,2\}, \{1,2\}; \left(\begin{smallmatrix} 1 & 1 \\ 1 & c \end{smallmatrix}\right))$.
- **Audited Verification Re-run (2026-11-30T02:31:06Z):**
  - `.venv/bin/python -u targets/steindl-1604.01757-completely-regular-smp/verify.py` -> **PASS** (exit `0`, Tests 1–6: `800` cocycle/transition checks, `3,000` Steindl $S^1$ BFS checks, `2,040` $S_3/Q_8/\mathbb{Z}_4$ BFS checks, $n \in \{15, 25, 35\}$ witness compression, adversarial regressions, AST zero-float/zero-truediv self-audit).
  - `.venv/bin/python -u targets/steindl-1604.01757-completely-regular-smp/notes/indep_check_check-2.py` -> **PASS** (exit `0`).

---

## 1. Independent Sources & Exact Queries Checked

1. **Local Competing-Repo & Snapshot Index (`tools/novelty_grep.py`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "Steindl" "Rees matrix" "1604.01757" "completely regular" "submonoid membership" "10.1017/S1446788718000010"`
   - Result: `12` lines across `4/1,992` files, all under `watch/snapshots/arxiv/` (`citing_papers.{json,md}`, `last_sweep_report.json`, `state.json`) tracking this exact target slug. Zero matches in `1337isnot1337/solved-conjectures`, `mathesis-papers/*`, or tracked repos.
2. **Live `isitsolved.com` Index (`tools/isitsolved_watch.py`):**
   - Queries: `"Steindl"`, `"subpower membership"`, `"1604.01757"`, `"Rees matrix"`, `"completely regular"`.
   - Result: `{}` (`0` hits) for `"Steindl"`, `"subpower membership"`, and `"1604.01757"`; `"Rees matrix"` returns `1` unrelated report (`028cefb2b74c`, icosahedron/Atiyah); `"completely regular"` returns unrelated graph-regularity entries (`open: 14, outclaim: 3, report: 17`).
3. **Crossref & Semantic Scholar Citation Graph:**
   - Crossref `10.1017/S1446788718000010`: confirms *J. Aust. Math. Soc.* pp. 127–142, `is-referenced-by-count: 1`.
   - Semantic Scholar `DOI:10.1017/S1446788718000010`: confirms exact `4` citers (`2016–2025`):
     1. Steindl (`1604.01014`, *J. Algebra* 2017) — bands only ($|G|=1$).
     2. Shriner (`1707.08244`, *IJAC* 2018) — EXPTIME-complete hardness via strong linear Mal'tsev conditions (verified full `.tex` via `arXiv:1707.08244`: only cites Steindl in bibliography, no Rees matrix/completely regular results).
     3. Mayr & Szendrei (`1910.00689`, *Algebra Universalis* 2021) — algebras with a cube term.
     4. Fleischer, Stober, Thumm & Weiß (`2502.10103`, ICALP 2025) — inverse semigroups only.
4. **arXiv API (`export.arxiv.org/api/query`) Full History through Nov 2026:**
   - `all:"subpower membership"` (`12` entries total, sorted newest first):
     - `2608.18917v1` (2026-08-19, Patrick Wynne, *"Structure and Complexity of 2-Nilpotent Mal'cev Algebras"* — full `.tex` checked, `0` hits for Steindl/Rees/completely regular).
     - `2602.04034v1` (2026-02-03, Fioravanti–Kompatscher–Rossi, *"Clonoids over vector spaces"* — 2-nilpotent Mal'cev algebras).
     - `2502.10103v2` (2025-02-14, inverse semigroups), `2309.16549v1` (2023-09-28, 2-nilpotent Mal'cev), `2305.01984v3`, `2206.06136v1`, `1910.00689v2`, `1803.08019v4`, `1707.08244v1`, `1604.01757v1`, `1604.01014v1`, `1603.09333v2`.
   - `all:"Rees matrix" AND all:membership` (`3` entries: `1604.01757v1`, `1510.01868v3`, `0907.2634v1`).
   - `all:"completely regular" AND all:"subpower"` (`0` entries).
5. **Zenodo API (`zenodo.org/api/records?q="subpower membership"`):**
   - Returned `5` Nov 2026 records by Asterios Gkantzounis (`24603509`, `24601969`, `24303564`, `24365698`, `24368757`). Directly verified abstracts of `24603509` (2026-11-27, *"Uniform Subpower Membership for Finite Mal'tsev Algebras"*) and `24601969` (2026-11-27, *"Subpower Membership for Finite Algebras with Cube Terms"*): both cover Mal'tsev or cube-term varieties only.
6. **GitHub & ECCC & Web Search:**
   - `gh search repos "subpower membership"` -> `[]`; `gh search repos "Rees matrix"` -> `2` unrelated repos (`loganeberwein/Logan-Eberwein-RH-Research`, `SO33.../Rees-matrix-semigroup` with `ReesMatrixSemigroup.c`, Feb 2026).
   - ECCC (`subpower`, `Rees matrix`, `Steindl`, `completely regular semigroup`) -> `0` reports.
   - Web Search (`"subpower membership" ("completely regular" OR "Rees matrix" OR "adjoined identity" OR "1604.01757")`, `site:colorado.edu ...`, `site:lefttosolve.com ...`) -> `0` resolutions of $\mathrm{SMP}(\mathcal{M}(G; I, \Lambda; P)^1)$ or $\mathrm{SMP}(S^1)$.

---

## 2. Near-Misses & Why None Settle the Exact Statement

- **Gkantzounis (Zenodo Nov 2026 `24603509`/`24601969`), Mayr–Szendrei (`1910.00689`), Bulatov–Mayr–Szendrei (`1803.08019`), Kompatscher (`2309.16549`), Fioravanti–Kompatscher–Rossi (`2602.04034`), Wynne (`2608.18917`):** All require a Mal'tsev or $d$-cube term. Any finite completely simple semigroup $S = \mathcal{M}(G; I, \Lambda; P)$ contains an idempotent $e$, so $S^1 = S \sqcup \{\mathbf{1}\}$ contains the 2-element semilattice $\{e, \mathbf{1}\}$, which admits no Mal'tsev or $d$-cube semigroup term (any semigroup term satisfying all single-$e$ cube identities must drop all $d$ variables and fail on $(e,\dots,e)$).
- **Fleischer–Stober–Thumm–Weiß (`2502.10103`, ICALP 2025):** Applies only to inverse semigroups (commuting idempotents). $S^1$ is not inverse ($|I| \ge 2$ or $|\Lambda| \ge 2$, and specifically Steindl's $S$ has $4$ non-commuting idempotents).
- **Steindl (`1604.01014`, *J. Algebra* 2017):** Applies only to bands ($|G|=1$), leaving non-trivial groups $|G|>1$ open.
- **Steindl (`1604.01757v1` / *JAMS* 2019 & PhD 2015):** Solves combinatorial Rees matrix semigroups and zero-free Rees matrix semigroups *without* adjoined identity, explicitly posing $\mathcal{M}(G; I, \Lambda; P)^1$ and the 9-element $S^1$ as open in §6.

---

## 3. Coverage Limits

- S2 `ARXIV:1604.01757`, `ARXIV:1604.01014`, `ARXIV:1603.09333` and OpenAlex search endpoints returned `HTTP 429` (mitigated via S2 `DOI:10.1017/S1446788718000010`, full arXiv API queries, Zenodo API, Crossref, and web search).
- Paywalled publisher PDFs (*JAMS* 2019, *J. Algebra* 2017, *IJAC* 2018, *Algebra Universalis* 2021) and Steindl's 2015 JKU PhD thesis PDF were not opened directly; `arXiv:1604.01757v1` and `1707.08244`/`2608.18917` `.tex` sources were verified directly.
- Does not cover unindexed offline/non-English manuscripts or password-gated private venues.
