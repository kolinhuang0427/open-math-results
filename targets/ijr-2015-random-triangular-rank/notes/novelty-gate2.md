# Gate 2 Novelty Receipt — `ijr-2015-random-triangular-rank`

- **Timestamp (UTC):** `2026-12-13T00:43:30Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution of Problem 3 [all 4 variants] or Problem 4 [variable `p_0(n), p_1(n)`] found; *Proc. AMS* 143(1):407–418 `DOI:10.1090/s0002-9939-2014-12301-x`, all 5 unique citers, and `eliottcassidy2000/math` Dec 12, 2026 near-miss checked)
- **Exact statement checked:** Zur Izhakian, Svante Janson, & John Rhodes, *Superboolean rank and the size of the largest triangular submatrix of a random matrix*, `arXiv:1109.5503v1` (Sep 26, 2011) / *Proc. AMS* **143**(1):407–418 (2015; online Sep 15, 2014, `DOI:10.1090/s0002-9939-2014-12301-x`):
  - **Theorem 1 (Problem 3, `L765–769`):** Almost-sure convergence `\tilde{X}_n / log_Q n -> 2 + sqrt(2)` for all `\tilde{X}_n in {T_n, T_n^s, T_n^p, T_n^{ps}}` on nested `X_n subset X_{n+1}`.
  - **Theorem 2 (Problem 4, `L772–776`):** First-order phase diagram for variable `p_0(n), p_1(n)` across `T_n, T_n^p` and `T_n^s, T_n^{ps}` (excluding critical surfaces, `p=c/n` constant, oscillating sequences, a.s. in Chebyshev regimes, and Problems 1–2).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1109.5503" "12301-x" "Izhakian" "triangular rank" "submatrix" "permuted triangular"` (262 files): `20` lines across `11/262` files (`task-571.log`: tensor rank, matrix rigidity, Hadamard submatrices, Zarankiewicz `z(13,15;3,4)`, DSRGs) — zero hits for `1109.5503` or random triangular rank.
- **`origin/main` check (`00:41Z`):** `0` matches for `ijr`, `1109.5503`, `izhakian`, or `triangular-rank`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1109.5503" "Izhakian" "triangular rank"`: `1109.5503` (`0`), `Izhakian` (`0`), `triangular rank` (`10` unrelated triangular billiards / Hilbert transform / hexagonal lattice / Fowler hits).

### 3. GitHub Live Search (`gh api` + raw check, no full clones)
- `search/code`: `"1109.5503"` (`114` hits; top 5 are quantum-chemistry `.xyz` / road `.csv` / turn-taking `.txt` / load `.csv` noise).
- `search/code`: `"s0002-9939-2014-12301-x"` (`1` hit: `eliottcassidy2000/math/05-knowledge/results/nemenyi_erdos151_random_tournament_hub_staircase_law_20261212.md`, **raw inspected** — see Near Miss below!).

### 4. Exhaustive Citation Tracking (`ARXIV:1109.5503` & `DOI:10.1090/s0002-9939-2014-12301-x`)
- **Crossref `10.1090/s0002-9939-2014-12301-x`:** `is-referenced-by-count: 1` (online Sep 15, 2014).
- **S2 `ARXIV:1109.5503/citations` (`3` works) + S2 `DOI:10.1090/s0002-9939-2014-12301-x/citations` (`5` works) + OpenCitations (`1` work) -> `5` unique citing works:**
  1. Pourmoradnasseri (2017, *EJC* `v24i2p37`, `10.37236/5576`, *The Rectangle Covering Number of Random Boolean Matrices*): abstract verified (`combinatorics.org`) — explicitly states IJR15's `p -> 0, 1` is an open problem, studies rectangle covering number / `G(M)` parameters (not triangular rank).
  2. Pourmoradnasseri (2017, PhD thesis, *Some Problems Related to Extensions of Polytopes*, Univ. Tartu, `dspace.ut.ee/.../56293`): abstract elided (flagged for Gate 3 check if open PDF accessible).
  3. Pourmoradnasseri (2016/2017, `arXiv:1611.08400v2` / *TAMC 2017*, `10.1007/978-3-319-55911-7_38`, *Nondeterministic Communication Complexity of Random Boolean Functions*): abstract checked — fooling sets / fractional covering number.
  4. *John Rhodes and the theory of finite semigroups* (2013/2014, `10.1007/s00233-013-9543-2`): survey tribute predating `Proc. AMS` 2015 publication.

### 5. Live arXiv API & Web Searches (`2026-12-13T00:41Z–00:42Z`)
- **arXiv API:** `id_list=1109.5503` confirms latest version is `1109.5503v1` (`2011-09-26`); `all:"superboolean rank" OR (all:"triangular submatrix" AND all:random)` returns only `1109.5503v1`.
- **Web searches (`google_search`):** `"10.1090/s0002-9939-2014-12301-x" OR "1109.5503"`, `"Izhakian" "Janson" "Rhodes" "triangular" "rank"`, `"triangular rank" "random" "boolean" OR "tropical" "matrix" "2+sqrt(2)" OR "sqrt(2)"`.

## Near Misses & Why They Do Not Settle the Exact Statement
- **`eliottcassidy2000/math` (`nemenyi_erdos151_random_tournament_hub_staircase_law_20261212.md`, Dec 12, 2026):** Studies Erdős #151 random tournament hub staircases at constant `p_0 = 1/2` (uses IJR15 Theorem 1.2 as a black box + a disjoint-block Borel–Cantelli argument for the *lower bound* on the weak above-diagonal-zero staircase pattern). It does NOT prove Problem 3 (upper tail or diagonal-`1`s special triangular `T_n, T_n^s, T_n^p, T_n^{ps}` convergence) and does NOT study Problem 4 (`p_0(n), p_1(n)`). *Disclose this Dec 12, 2026 related note transparently in `RESULTS.md`!*
- **Pourmoradnasseri (2017, *EJC* `v24i2p37` / `arXiv:1611.08400v2`):** Rectangle covering number & fooling sets of random Boolean matrices, not triangular rank / `T_n, T_n^s, T_n^p, T_n^{ps}`.

## Coverage Gaps (re-check at Gate 3)
- Full PDF of **Pourmoradnasseri's 2017 PhD thesis** (`dspace.ut.ee/bitstream/handle/10062/56293/pourmoradnasseri_mozhgan.pdf`) and **published *Proc. AMS* 143(1):407–418** (vs `sj261.pdf` / `arXiv:1109.5503v1`) were not inspected in full.
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP); S2 + OpenCitations + Crossref covered all 5 unique citing works.
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
