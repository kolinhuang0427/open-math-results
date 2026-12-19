# Gate 2 Novelty Receipt — `chen-1701.03990-fq-poly-interp`

- **Timestamp (UTC):** `2026-12-12T23:54:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; all 9 S2 + 9 OpenCitations citers of `DOI:10.1098/rspa.2017.0480` checked)
- **Exact statement checked:** Jianxin Chen, Andrew M. Childs, & Shih-Han Hung, *Quantum algorithm for multivariate polynomial interpolation*, `arXiv:1701.03990v2` [quant-ph] (Jan 2017; rev Jan 19, 2018) / *Proc. R. Soc. A* 474(2209):20170480 (Jan 2018), `DOI:10.1098/rspa.2017.0480`, Abstract & §5: whether `k_{F_q}(n, d) <= 2 k_C(n, d)` queries suffice over `F_q` (with probability approaching 1 as `q -> infinity`; proved here with exact probability 1 for `q >= (d+2)^J + dJ + 1` in all characteristics `p >= 2`, and positive success probability at `k_C(n,d)` queries).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1701.03990" "20170480" "multivariate polynomial interpolation" "Chen-Childs-Hung" "Alexander-Hirschowitz"` (260 files): `1` line (`watch/snapshots/eccc/eccc-2026-index.md:98`, `ECCC TR26-278`, Chandra Kanta Mohapatra, Oct 2026 — classical near-quadratic time multivariate interpolation from `N` given points, unrelated).
- Confirmed against Sweep 288 (`watch-b-1` #124) and `watch-b-2` #133: `0` collisions.
- **`origin/main` check (`23:51Z`):** `0` matches for `chen-1701`, `1701.03990`, `poly-interp`, or `childs`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1701.03990" "polynomial interpolation" "Alexander-Hirschowitz"`: `1701.03990` (`0`), `Alexander-Hirschowitz` (`0`), `polynomial interpolation` (`13` unrelated Erdős #1152 / Sendov / heat polynomial / Bergeron / Set Cover hits).

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/code`: `"1701.03990"` (`20` hits; top 5 are `StringologyTimes`, `Quantum algorithm zoo`, `theoremkb`, `Quantum-Algorithm-Zoo-KR`), `"rspa.2017.0480"` (`3` hits: author `chenkenshin.github.io` bib/index + `IRSurvey/dois2010.txt`).
- `search/issues` in `1337isnot1337/solved-conjectures`: `is:issue ("1701.03990" OR "polynomial interpolation")` (`9` hits, all inspected in `task-329`/follow-up: `#943`, `#1381`, `#1373`, `#1391`, `#804`, `#1543`, `#250`, `#1207`, `#139` — all unrelated).
- `search/code` in `openai/math`: `"1701.03990"` (`0`), `"Alexander-Hirschowitz"` (`0`).

### 4. Exhaustive Citation Tracking (`DOI:10.1098/rspa.2017.0480` & `ARXIV:1701.03990`)
- **Crossref:** `is-referenced-by-count: 6`.
- **OpenCitations `doi:10.48550/arXiv.1701.03990`:** `0`. **S2 `ARXIV:1701.03990/citations`:** `0`.
- **OpenCitations `doi:10.1098/rspa.2017.0480` (`9` citers) + Semantic Scholar `DOI:10.1098/rspa.2017.0480/citations` (`9` citers; union = `11` unique citing works, cross-checked with `@watch-b-2` #133):**
  1. `arXiv:2212.03939v1` (Decoppet, 2022, *Optimal Quantum Algorithm for Vector Interpolation*): HTML §5.2 inspected (`len=70995`) — extends algorithm to vector inner products; only verifies Chen–Childs–Hung's `ceil((d/(n+d)) C(n+d,d))` falls in her conservative range, does NOT prove `2 k_C(n,d)`.
  2. `arXiv:1812.09428v3` / `DOI:10.22331/q-2021-03-07-403` (2018/2021, *Quantum query complexity of symmetric oracle problems*): summary checked — coset identification & character-theoretic optimal success probability, mentions finite-field polynomial interpolation as an example; does not prove `k_{F_q}(n,d) <= 2 k_C(n,d)`.
  3. `arXiv:1704.01292v1` / `DOI:10.1007/s10773-017-3444-1` (2017, *Quantum Communication and Quantum Multivariate Polynomial Interpolation*): summary checked — quantum secret sharing protocol application.
  4. `arXiv:1711.09546v1` (2017, *Quantum speedup to some types of polynomial equations*): summary checked — Grover/Shor algorithms for divisibility/congruence equations.
  5. `DOI:10.1016/j.adhoc.2024.103607` (Singamaneni, 2024): ad hoc network quantum-resistant cryptography (unrelated).
  6. `DOI:10.1109/icitiit54346.2022.9744239` (Jakhodia & Jajodia, 2022): QISKit linear system solver (unrelated).
  7. `arXiv:2012.04473` / `DOI:10.2139/ssrn.3745608` / `DOI:10.1007/978-3-031-50780-9` & `_3` (2020/2023/2024): *Quantum Technology for Economists* (unrelated).
  8. `DOI:10.1101/2020.09.09.20191353`, `DOI:10.1590/0037-8682-0331-2020`, `DOI:10.1590/0037-8682-0118-2021` (2020–2022): Brazil COVID-19 curve fitting (unrelated).

### 5. Live arXiv API & Web Searches (`2026-12-12T23:51Z`)
- **arXiv API:** `id_list=1701.03990` confirms latest is `1701.03990v2` (`2018-01-19`); `all:"1701.03990" OR (all:"polynomial interpolation" AND all:quantum AND all:"finite field")` returns only `2406.02219v2` (Qudit ZH Calculus), `2212.03939v1`, `1812.09428v3`, `1502.06631v1`.
- **Web searches (`google_search`):** `"1701.03990" OR "10.1098/rspa.2017.0480"`, `"Chen" "Childs" "Hung" "polynomial interpolation" "finite field" OR "F_q"`, `"Quantum algorithm for multivariate polynomial interpolation" "finite field" OR "cited"`, `"k_{F_q}" OR "k_Fq" "polynomial interpolation" "quantum"`, `"multivariate polynomial interpolation" "quantum query complexity" 2019..2026`, `"Alexander-Hirschowitz" "polynomial interpolation" "quantum"`.

## Near Misses & Why They Do Not Settle the Exact Statement
- **`arXiv:2212.03939v1` (Decoppet, 2022):** Studies vector inner-product interpolation and only recovers a conservative bound around Chen–Childs–Hung's `ceil((d/(n+d)) C(n+d,d))`.
- **`arXiv:1812.09428v3` (*Quantum* 2021):** General group-character framework for coset identification; does not establish `k_{F_q}(n,d) <= 2 k_C(n,d)`.
- **`ECCC TR26-278` (Mohapatra, Oct 2026):** Classical near-quadratic time multivariate polynomial interpolation from `N` given points.

## Coverage Gaps
- OpenAlex hit daily rate limit (`Insufficient budget` on shared IP); note Crossref reports `6`, S2 `9`, OpenCitations `9` (union `11` unique works, all inspected above).
- Full text of `10.1007/s10773-017-3444-1` (`1704.01292v1`) not downloaded beyond abstract (2017 secret-sharing application, predates `v2` revision `2018-01-19`).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
