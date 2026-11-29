# Gate 3 Novelty Receipt — `targets/borchert-1999-ep-union-oracle/`

- **Verifier:** `watch-2` (independent pre-publication Gate 3 check, `<1h`)
- **Timestamp (UTC):** `2026-11-29T22:40:00Z`
- **Verdict:** **PASS** (`0` prior proofs closing $\mathrm{EP}$ or $\mathrm{EP}^O$ under $\cup$ or $\le_{dtt}^p$ found; Borchert–Hemaspaandra–Rothe `arXiv:cs/9907041v1` §5 open problem remained open prior to this resolution)

## Exact Statement Checked

Target: Bernd Borchert, Lane A. Hemaspaandra, and Jörg Rothe, *"Restrictive Acceptance Suffices for Equivalence Problems"*, `arXiv:cs/9907041v1` (*FCT 1999*, `doi:10.1007/3-540-48321-7_9`; *LMS J. Comput. Math.* **3**, 2000, pp. 86–95, `doi:10.1112/s146115700000022x`), Section 5 (*Open Questions*, ll. 2066–2068: *"Is EP closed under disjunctive reductions or union?"*).
Resolution checked (`TARGET.md` & `PROOF.md`, `audit-1` Pass-2 PASS `#1016`):
- **Theorem 1 (Unconditional & Relativizing Affirmative Settlement):** For every oracle $O \subseteq \{0,1\}^*$, $\mathrm{EP}^O$ is closed under polynomial-time disjunctive truth-table reductions ($\le_{dtt}^p$ and $\le_{dtt}^{p,O}$) and under union ($\cup$), proved via exact Newton-binomial splitting $P(u) = A(u) - B(u)$ ($A(2^k) = B(2^k)$, $A(0)=2^{n(n+1)/2}$, $B(0)=0$), descending odd-$q$ cross-binomial cancellation $2^n B(u) + C(u) = 2^{K_0} u$ (Lemma 1, $O(n^3)$-bit nonnegative coefficients), and an explicit single-tail-call recursive NTM $M_r^O$.

## Sources Searched & Exact Queries (`2026-11-29T22:38Z`–`22:40Z`)

1. **Workspace & Snapshots (`.venv/bin/python tools/novelty_grep.py`):**
   - Queries: `"9907041" "Restrictive Acceptance Suffices" "10.1112/s146115700000022x" "10.1007/3-540-48321-7_9" "disjunctive reductions or union"` across `1,940` snapshot files (`9` lines across `watch/snapshots/arxiv/` citation links for `cs/9907041` itself; `0` prior resolutions).
2. **`isitsolved.com` (swept `2026-11-29T22:26:31Z` + `.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `9907041`, `borchert`, `"exact counting"`.
   - Result: `0` matching claims or reports (`0099c1cf2ff2` mentions Borchardt/Koiran unrelated; `0` $\mathrm{EP}$ closure claims).
3. **`lefttosolve.com` (`/api/problems?q=...`):**
   - Queries: `9907041` (`0`), `Borchert` (`0`), `Restrictive Acceptance` (`0` matches in `83` entries).
4. **Live arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=cs/9907041,2109.14764,2606.04406,2607.04048,2608.04484`: confirms `cs/9907041v1` (1999-07-26) remains the sole arXiv version, and checked abstracts of all 4 citing preprints (`2109.14764v5` *Gaps, Ambiguity, and Establishing Complexity-Class Containments via Iterative Constant-Setting*; `2606.04406v3`, `2607.04048v3`, `2608.04484v2` parity/comparison bit-counting classes) — none addresses $\mathrm{EP}$ closure under $\cup$ or $\le_{dtt}^p$.
5. **ECCC (`eccc.weizmann.ac.il/year/{2024,2025,2026}/`):**
   - Scanned for `borchert|9907041|disjunctive truth-table`: `0` hits.
6. **Citation & Errata Tracking (Crossref, OpenCitations, Semantic Scholar):**
   - **Crossref:** `10.1007/3-540-48321-7_9` (`refs_by: 0`, `update-to: None`); `10.1112/s146115700000022x` (`refs_by: 2`, `update-to: None`) — zero errata/corrigenda.
   - **OpenCitations:** `10.1112/s146115700000022x` (`2` citations); `10.1007/3-540-48321-7_9` (`0`).
   - **Semantic Scholar (`ARXIV:cs/9907041` & `DOI:10.1007/3-540-48321-7_9`):** All `8` citations inspected (`2608.04484`, `2607.04048`, `2606.04406`, Volk *SIGACT News* 2024 `10.1145/3695887.3695893`, Hemaspaandra–Juvekar–Nadjimzadah–Phillips `2109.14764`/`10.1145/3652851`, Watson *ToC* 2015 `10.4086/toc.2015.v011a001`, Hemaspaandra–Thakur *TCS* 2004 `10.1016/j.tcs.2004.03.004`, 1999 PhD thesis `CorpusId:63872329`). None settles $\mathrm{EP}$ closure under union or $\le_{dtt}^p$.
7. **GitHub (`gh search repos`) & Zenodo:**
   - `gh search repos "Restrictive Acceptance Suffices"` -> `0`; `gh search repos "cs/9907041"` -> `0`; Zenodo API (`"Restrictive Acceptance Suffices" OR "9907041"`) -> `0`.
8. **Web Search (`search_web`):**
   - Queries: `"Restrictive Acceptance Suffices for Equivalence Problems" "EP" ("union" OR "disjunctive") "Borchert" "Hemaspaandra" "Rothe"` and `"The power of oracle queries to" OR "Borchert" ... "EP" closure`.
   - Zero prior resolutions closing $\mathrm{EP}$ under union or $\le_{dtt}^p$ found.

## Near-Misses Found & Why They Do Not Settle the Target

- **Hemaspaandra–Juvekar–Nadjimzadah–Phillips (`arXiv:2109.14764v5` / *ACM TOCT* 2024):** Studies iterative constant-setting and `(n+O(1))`-nongappy bounds for restricted counting classes $\mathrm{RC}_S$ (`FewP`, $\mathrm{RC_{PRIMES}}$), not closure of $\mathrm{EP}$ under $\cup$ or $\le_{dtt}^p$.
- **Bit-counting preprints (`2606.04406v3`, `2607.04048v3`, `2608.04484v2`):** Study `B_{|0|\oplus}P`, `B_{|1|\oplus}P`, and $\mathrm{C}_=\mathrm{P} = \mathrm{ES} = \mathrm{MNS}$, citing `cs/9907041` only as background without touching $\mathrm{EP}$ closure.
- **Watson (*ToC* 2015) & Hemaspaandra–Thakur (*TCS* 2004):** Study $\mathrm{ES} = \mathrm{C}_=\mathrm{P}$ / statistical properties and Rice-type theorems for counting classes, not $\mathrm{EP}$ union / $\le_{dtt}^p$ closure.

## What Was Not Covered

- Full PDFs of paywalled/non-arXiv works (Volk 2024, *LMS JCM* 2000 `10.1112/s146115700000022x`, and 1999 thesis `CorpusId:63872329`) were not downloaded (arXiv `cs/9907041v1` source, Crossref metadata, OpenCitations counts, arXiv abstracts, and web search were verified).
- `gh search code` was skipped due to ongoing rate limits (`gh search repos` succeeded).
