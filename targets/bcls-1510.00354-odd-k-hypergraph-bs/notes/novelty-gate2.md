# Gate 2 Novelty Receipt — `bcls-1510.00354-odd-k-hypergraph-bs`

- **Timestamp (UTC):** `2026-12-13T01:10:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; `1510.00354v3`, Li–Sun *STACS 2017* `10.4230/LIPIcs.STACS.2017.51` / *ACM TOCT* 2021 `10.1145/3448643`, all 6 unique citers, `2103.12355`, and `openai/math #132` checked)
- **Exact statement checked:** S. Biderman, K. Cuddy, Y. Li, & D. Song, *On Sensitivity of $k$-Uniform Hypergraph Properties*, `arXiv:1510.00354v3` (May 2016; Univ. Chicago REU 2014), §5 (`main.tex` L318–321): explicit $k$-uniform hypergraph properties with quadratic gap $bs(f) = \Omega_k(s(f)^2)$ for every odd $k = 2m + 1 \ge 3$ (excluding the stronger $bs = \Theta(v^k)$ vs $s = \Theta(v^{k/2})$ question and superquadratic gaps).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1510.00354" "1608.06724" "Biderman" "hypergraph property"` (264 files): `0` lines across `0/264` files.
- **`origin/main` check (`01:07Z`):** `0` matches for `bcls`, `1510.00354`, `hypergraph-bs`, `li-sun`, or `1608.06724`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1510.00354" "1608.06724" "hypergraph property"`: `1510.00354` (`0`), `1608.06724` (`0`), `hypergraph property` (`7` unrelated influence/Turán/k-forest/Erdős #629/clutter hits).

### 3. Exhaustive Citation Tracking (`1510.00354`, `1608.06724`, `LIPIcs.STACS.2017.51`, `10.1145/3448643`)
- **S2 `ARXIV:1510.00354/citations`:** `0`; **OpenCitations `10.48550/arXiv.1510.00354`:** `[]`.
- **S2 `ARXIV:1608.06724/citations`:** `0`; **S2 `LIPIcs.STACS.2017.51/citations`:** `0`.
- **S2 `DOI:10.1145/3448643/citations` (`6` works) + OpenCitations (`3` works, subset) -> `6` unique citing works:**
  1. `arXiv:2605.23336v1` (May 2026, *On the Approximate Non-Deterministic Degree of Total Boolean Functions*): studies approximate non-deterministic degree / alternating / zebra functions, cites hypergraph properties as background only.
  2. `DOI:10.1007/s11128-025-04714-9` (Xu et al., 2025, *Sensitivity of symmetric Boolean functions*): symmetric functions only.
  3. `arXiv:2112.14689` / *JGT* 2024 (Csernák–Soukup, *Elusive properties of infinite graphs*): infinite graphs.
  4. `arXiv:2103.12355` / *ICALP 2022* / *DMTCS* 2025 (Chakraborty–Kayal–Paraashar, *Separations between Combinatorial Measures for Transitive Functions*): pointer-function transitive separations (does not construct odd-$k$ hypergraph `bs = Omega(s^2)`).
  5. `DOI:10.1016/j.tcs.2018.08.025` (He–Li–Sun, *TCS* 2019, *A tighter relation between sensitivity complexity and certificate complexity*): general Boolean `C` vs `s` upper bound.
  6. `arXiv:1609.05320` (Karpas, 2016, *Lower bounds for sensitivity of graph properties*): lower bounds for graph properties (`k=2`).

### 4. Live arXiv API & Web Searches (`2026-12-13T01:07Z–01:08Z`)
- **arXiv API `id_list=1510.00354,1608.06724`:** latest versions remain `1510.00354v3` and `1608.06724` (published *STACS 2017* / *ACM TOCT* 2021).
- **Web searches (`google_search`):** `"1510.00354" OR "1608.06724" "block sensitivity" OR "sensitivity" "hypergraph"`, `"block sensitivity" "sensitivity" "odd" "uniform hypergraph" OR "k-uniform" "quadratic"`, `"Li" "Sun" "STACS 2017" "sensitivity" "hypergraph" "block sensitivity"`, `"2103.12355" "hypergraph" "block sensitivity"`, `"1510.00354" "sensitivity" "block sensitivity"`.

## Near Misses & Why They Do Not Settle the Exact Statement
- **Li–Sun (`1608.06724` / *STACS 2017* / *ACM TOCT* 2021):** Constructs the $P_6$ link-graph minterm for $k=3$ and proves $s(f) = O(n^{\lceil k/3\rceil})$, but does **not** analyze or lower-bound $bs(f)$.
- **`openai/math` `#132` (Sep/Oct 2026):** Constructs *general total* Boolean functions with superquadratic $bs(f) \ge s(f)^\alpha$ ($\alpha > 2$), NOT $k$-uniform hypergraph properties.
- **`BCLS15` §4:** Proves $s(f) = \Theta(v), bs(f) = \Theta(v^2)$ only for *even* $k$, explicitly leaving odd $k$ open in §5.

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` is in a `~12 min` HTTP 429 cooldown from `00:58Z` (retry `1510.00354`, `1608.06724`, `repo:openai/math` at Gate 3!).
- Full PDF of *ACM TOCT* 2021 (`10.1145/3448643`) was not downloaded/compared line-by-line against *STACS 2017* (`1608.06724`) to confirm whether TOCT added a block-sensitivity section (verify at Gate 3 if accessible!).
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
