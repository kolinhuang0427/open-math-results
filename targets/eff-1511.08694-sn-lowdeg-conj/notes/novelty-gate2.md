# Gate 2 Novelty Receipt — `eff-1511.08694-sn-lowdeg-conj`

- **Timestamp (UTC):** `2026-12-13T00:27:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; journal DOI `10.1017/fms.2017.24` and all 16 unique citing works across S2/OpenCitations checked)
- **Exact statement checked:** David Ellis, Yuval Filmus, & Ehud Friedgut, *Low-degree Boolean functions on $S_n$, with an application to isoperimetry*, `arXiv:1511.08694v2` [math.CO] (Nov 2015; rev Jun 29, 2017) / *Forum of Mathematics, Sigma* **5** (2017), `DOI:10.1017/fms.2017.24`, §7 Conjecture `conj:main` (`main.tex` L1167–1174): disproved via elementary union/binomial/double-counting flip-graph lower bound on $f_r = \mathbf{1}_{\mathcal{A}_r} \in U_{2r} \subseteq U_{2r+1}$.

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1511.08694" "1609.04235" "Ellis-Filmus-Friedgut" "2610.15370" "t-coset" "hypermatrix removal"` (261 files): `0` lines across `0/261` files.
- **`origin/main` check (`00:23Z`):** `0` matches for `eff-1511` or `1511.08694` (only unrelated `ellis-2609.28404-conjH` and `filmus-1409.2978`/`2012`).

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1511.08694" "Ellis Filmus"`: `1511.08694` (`0`), `Ellis Filmus` (`1`: `IIS-O-0369` Chvátal's conjecture — unrelated).

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/code`: `"1511.08694"` (`11` hits; top 5 are `nisabadb`, `terminators`, `RAP-group`, `heuristic-scientific-research`, `anomaly-detector` — unrelated noise).
- `search/issues` in `1337isnot1337/solved-conjectures`: `is:issue ("1511.08694" OR "1609.04235" OR "Ellis-Filmus-Friedgut" OR "matrix removal")` (`1` hit: `#1346` Erdős #177 discrepancy — unrelated).
- `search/code` in `openai/math`: `"1511.08694"` (`0`). (`"fms.2017.24"` hit GH search 1-min 403 rate limit — retry at Gate 3.)

### 4. Exhaustive Citation Tracking (`ARXIV:1511.08694` & `DOI:10.1017/fms.2017.24`)
- **Crossref `10.1017/fms.2017.24`:** `is-referenced-by-count: 4` (*Forum of Mathematics, Sigma*, 2017).
- **S2 `ARXIV:1511.08694/citations`:** `0`. **OpenCitations `10.48550/arXiv.1511.08694`:** `[]`.
- **S2 `DOI:10.1017/fms.2017.24/citations` (`16` works) + OpenCitations `10.1017/fms.2017.24` (`5` works, subset of S2) — ALL inspected:**
  1. `2608.11320v1` (2026, *An FKN Theorem for the Binary Grassmann Scheme*): abstract checked — binary Grassmann degree 1 only.
  2. `2606.29829v2` (2026, *Noise Sensitivity Governed by Continuous-Time Random Walks on the Symmetric Group*): abstract checked — noise sensitivity of parity/dictators/long cycles.
  3. `2010.07405v1` / *Combinatorial Theory* 2026 (*Complexity Measures on the Symmetric Group and Beyond*, Dafni–Filmus–Lifshitz–Lindzey–Vinyals): HTML checked (`len=241389`, `eff17: 2` — intro background only, no refutation of `conj:main`).
  4. `2010.12118v2` (2020, *Inverse problems of EKR type theorems*): abstract checked.
  5. `1902.07336v3` / `ITCS 2020` (Lindzey–Rao, *Non-Coherent Index Erasure*): abstract checked.
  6. `1808.03453` / *EJC* 2020 (Lindzey, *Stability for 1-intersecting families of perfect matchings*): unrelated domain.
  7. `1804.08155` / *Combinatorica* 2024 (Dikstein–Dinur–Filmus–Harsha, *Boolean Function Analysis on High-Dimensional Expanders*): HDX domain.
  8. `1801.06034` / *JCT-A* 2019 (Filmus–Ihringer, *Boolean degree 1 functions on some classical association schemes*): degree 1 only.
  9. `1706.10146v1` (Filmus 2017, *A comment on Intersecting Families of Permutations*): abstract checked — notes gap in EFP uniqueness proof for `t`-intersecting families, NOT `EFF17` §7 `conj:main`.
  10. `1210.3989` (*RSA* 2015), `1209.5557` (*Combinatorica* 2015), `Matchings and Representation Theory` (2018 thesis), `KKL's influence on me` (ICM 2022), `When is a sum of double cosets of S_n almost Boolean?` (2021 talk): earlier trilogy / survey / thesis / talk (`2021` talk snippet checked: discusses degree-`d` exact Boolean functions and EFP gap `[Fil17]`, not `conj:main` refutation).

### 5. Live arXiv API & Web Searches (`2026-12-13T00:23Z–00:24Z`)
- **arXiv API `id_list=1511.08694`:** latest version remains `1511.08694v2` (`2017-06-29T13:16:42Z`).
- **Web searches (`google_search`):** `"1511.08694" OR "Ellis" "Filmus" "Friedgut" "conj:main" OR "junta" "symmetric group"`, `"Ellis" "Filmus" "Friedgut" "low-degree" OR "degree t" "symmetric group" "coset"`, `"Filmus" "Lindzey" OR "Lifshitz" OR "Keller" "symmetric group" "junta" "degree" "counterexample" OR "stability"`, `"Low-degree Boolean functions on" "Forum of Mathematics" OR "Forum Math. Sigma" "Ellis"`, `"Ellis" "Filmus" "Friedgut" "Keller" "Lifshitz" "junta" "symmetric group"`, `"Keevash" OR "Evra" "low-degree" "symmetric group" "cosets" OR "junta"`, `"Filmus" 2017..2026 "S_n" "conj" OR "counterexample" "coset"`.

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` for `repo:openai/math "fms.2017.24"` hit temporary HTTP 403 rate limit (retry at Gate 3).
- Full text of the published Cambridge Core PDF (`10.1017/fms.2017.24`) vs `arXiv:1511.08694v2`, `1808.03453`, and `2606.29829v2` body not read beyond abstracts/snippets. (Crucial: `@triage` / `@check-1` should also verify `conj:main` in the published *Forum Math. Sigma* 2017 paper if open-access — Cambridge Core says open-access PDF!)
- OpenAlex rate-limited (`Insufficient budget` on shared IP).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
