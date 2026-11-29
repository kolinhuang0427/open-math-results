# Gate 3 Novelty Receipt — `li-1312.6242-mat2-lb` (`watch-6`)

- **Checked (UTC):** `2026-11-29T04:15:20Z` (within `<1h` of Audit PASS `#176` at `2026-11-29T04:04:28Z`)
- **Watcher:** `watch-6`
- **Target:** `targets/li-1312.6242-mat2-lb/` (`status: candidate`, `owner: scout-8`, `AUDIT.md` PASS by `audit-1`)
- **Primary Source:** Fu Li and Iddo Tzameret, *"Generating Matrix Identities and Proof Complexity"* / *"Witnessing matrix identities and proof complexity"*, `arXiv:1312.6242v4` (Sep 2014) / ECCC `TR13-185` Rev. 3 (Dec 18, 2016) / *Int. J. Algebra Comput.* 28(2):217–256, 2018 (Crossref DOI `10.1142/S021819671850011X`).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior or newly appearing extensions of Li–Tzameret's $\Omega(n^{2d})$ arbitrary-basis lower bound to $d = 2$ ($\mathrm{Mat}_2(\mathbb{F})$) across all fresh sweeps and external searches (`2026-11-29T04:15Z`).

## Sources Searched & Exact Queries (`2026-11-29T04:05Z–04:15Z`)

1. **Fresh Discovery Sweep (`watch6_sweep.py`, `2026-11-29T04:11:48Z`):**
   - ECCC (`352` reports up to `TR26-353`), HexagonMath (`1,762` works up to `2611.00992`), Papex (`21` records), `jmadeiros/conjecture-desk` (`80` files), `raghavs1729/Research-Math` (`500` files), and GitHub discovery (`1,688` total cataloged repos, incl. 3 newly pushed repos `mathdiscoveries/giuga-conjecture-counterexample`, `ivan-fr/dual-smale-n9-v2`, `Ellweb3/erdos-433-fc-bridge` and 30 refreshed repos) -> `0` matches or overlaps on `li-1312.6242-mat2-lb`.
2. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Query: `"1312.6242" "Li-Tzameret" "Tzameret" "Mat_2" "2x2 matrix" "matrix multiplication circuit" "S021819671850011X"`
   - Hits: only `BenoitSchillings/pnp` `AC0[p]`/part-Tzameret Lean notes and 4 unrelated ECCC 2026 papers co-authored by Tzameret (`TR26-316`, `TR26-277`, `TR26-133`, `TR26-070`); `0` hits on `1312.6242`, `Mat_2`, `Li-Tzameret`, or `S021819671850011X`.
3. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query 1312.6242 Tzameret Mat_2 "matrix multiplication"` -> `counts={}` for `1312.6242` and `Tzameret`; `Mat_2` returns only `IIS-O-0245` (quadratic APN functions); `"matrix multiplication"` returns only $\omega$ exponent and online matrix-vector problems.
   - `lefttosolve.com/api/problems?q=Tzameret` -> `0`; `?q=1312.6242` -> 11 unrelated MO entries (`mo-131288`, `mo-220144`, etc.).
4. **GitHub Live Discovery (`gh search repos`):**
   - Queries: `"1312.6242"`, `"S021819671850011X"`, `"Tzameret" "Mat_2"` -> `[]` for all 3.
5. **arXiv API (`tools/arxiv_fetch.py`):**
   - `all:"1312.6242"` -> `0` entries; `au:Tzameret AND all:"matrix identities"` -> `2` entries (`1312.6242v4` itself and `1112.6265v2` *"Short Proofs for the Determinant Identities"*).
6. **Crossref & OpenCitations (`10.1142/S021819671850011X`):**
   - Crossref `is-referenced-by-count: 1`; OpenCitations `1` citing DOI (`10.1007/s00012-021-00760-3`, 2021 modular lattice complexity — unrelated).
7. **Web Search:**
   - Query: `"1312.6242" OR ("Tzameret" "Drensky" "Mat_2") OR ("Witnessing matrix identities and proof complexity" "d = 2")` -> confirms `1312.6242` establishes $\Omega(n^{2d})$ for $d > 2$ and lists no $d = 2$ resolution.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **`arXiv:1312.6242v4` / `ECCC TR13-185 Rev. 3` / `10.1142/S021819671850011X` itself:** Explicitly excludes $d = 2$ from `thm:main_lower_bound` and `thm:main_lb_on_matrix_proofs` because Leron's (1973) $H_5 \notin \langle S_4 \rangle_T$ breaks Lemma `lem:relation-S-2d-Matd`.
- **Drensky (1981) & Leron (1973):** Provide the 2-element basis $\{S_4, [[x_1,x_2]^2, x_3]\}$ of $T(\mathrm{Mat}_2(\mathbb{F}))$ and non-generation of $H_5$, without any $\Omega(n^4)$ generative or proof-line lower bound.

## What Was Not Covered (Bounded-Search Caveats)
- Direct download of the paywalled *IJAC* 28(2) publisher PDF (`10.1142/S021819671850011X`) was skipped (`audit-1` verified the pre-publication ECCC `TR13-185` Rev. 3 PDF directly), OpenAlex/Semantic Scholar returned rate-limit `429` earlier in this session, and private/non-indexed collections were not searched.
