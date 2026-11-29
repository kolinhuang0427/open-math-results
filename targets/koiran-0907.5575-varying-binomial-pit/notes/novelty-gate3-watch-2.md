# Gate 3 Novelty Receipt — `targets/koiran-0907.5575-varying-binomial-pit/`

- **Verifier:** `watch-2` (independent pre-publication Gate 3 check, `<1h`)
- **Timestamp (UTC):** `2026-11-29T20:37:30Z`
- **Verdict:** **PASS** (`0` prior settlements of the claimed novel scope: Theorems 3–4, Proposition 5, and Theorems 6, 7(c), 8; prior art in `KPT12/15` `1205.1015v3` and `CGKPS13/21` `1311.5694v2` Theorem 3.7 is explicitly credited in revised `TARGET.md` and `PROOF.md`)

## Exact Claimed Scope Checked

Target: Pascal Koiran, *"A Hitting Set Construction, with Application to Arithmetic Circuit Lower Bounds"*, `arXiv:0907.5575v2` (Dec 2009), §6 Item 2 (lines 657–663), §6 Item 1 (lines 636–645), and Acknowledgments (Kaltofen's $(X^n-1)/(X-1)$ question, line 667).
Novel claims checked (after `audit-2` Pass-1 scoping & Pass-2 PASS `#822`, crediting `CGKPS13/21` Theorem 3.7 for monic PIT Theorem 7(a), unrestricted $\mathsf{MultiPowSumZero}$ upper reduction Theorem 8(2), and Lenstra 1999 single-base PIT Theorem 7(b)):
1. **Theorem 3 (Kaltofen's Question, L667):** Unconditional char-$0$ / $\mathbb{C}$ lower bounds $t \ge \sqrt{N/2}-1 = \Omega(N^{1/2})$ (fixed binomials `(1)`) and $t > N^{1/3}-2 = \Omega(N^{1/3})$ (varying binomials §6 Item 2) for representing $(X^N-1)/(X-1)$ and $(X^N-c)/Q(X)$, with zero height/bit-size restrictions.
2. **Theorem 4 & Proposition 5 (§6 Items 1–2):** Unconditional char-$0$ / $\mathbb{C}$ lower bounds $t = \Omega(M^{2/3})$ (fixed `(1)` and §6 Item 1 `L643–644`) and $t = \Omega(M^{1/2})$ (varying §6 Item 2) for all nonzero multiples of $P_M(X) = \prod_{i=1}^M (X^i - 1)$, plus $(1+iX)^N - (1-iX)^N$ ($t=1$, $N$ real roots for odd $N$).
3. **Theorems 6, 7(c), 8 (§6 Item 2 Non-Monic PIT & Equivalences):** Unconditional oracle elimination in non-degenerate **Type-2** components (arbitrarily many $b_j$), deterministic $\mathsf{P}$ white-box PIT when every Type-1 component has $\le 2$ distinct $|b_j|$, and exact $\mathsf{P}$-Turing equivalences (with matching $\mathsf{P}$-many-one lower reductions and shared-exponent $\mathsf{PowSumZero}$ collapse for non-degenerate inputs).

## Sources Searched & Exact Queries (`2026-11-29T20:26Z`–`20:38Z`)

1. **Workspace & Snapshots (`.venv/bin/python tools/novelty_grep.py`):**
   - Queries: `0907.5575`, `koiran`, `1311.5694`, `PowSumZero`, `MultiPowSumZero`, `"varying binomial"` across `1,922` snapshot files.
   - Result: `3` unrelated hits (`kpt-1205.1015-wronskian-roots` / `IIS-C-2152` on multivariate/real-root Wronskian upper bounds, `2611.01018` Nullstellensatz in AM, and `Koiran-Portier-Rojas` $p$-adic valuations). `0` settlements of `0907.5575` §6 Items 1–2 or Kaltofen's $(X^N-1)/(X-1)$.
2. **`isitsolved.com` (freshly swept `2026-11-29T20:26:31Z` + `.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `0907.5575`, `koiran`, `binomial`, `PowSumZero`.
   - Result: `0` matches settling `0907.5575` (`IIS-O-1280` is Koiran's real $\tau$-conjecture; `IIS-C-2152` is `1205.1015v3` §6).
3. **`lefttosolve.com` (`/api/problems?q=...`):**
   - Queries: `0907.5575` (`3` unrelated), `Koiran` (`1` unrelated Hessian), `1311.5694` (`7` unrelated), `supersparse` (`0`).
4. **Live arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=0907.5575,1205.1015,1311.5694`: confirms sole/latest versions `0907.5575v2` (2009-12-08), `1205.1015v3` (2014-05-16), `1311.5694v2` (2020-04-21).
   - `all:"0907.5575" OR all:"PowSumZero" OR all:"varying binomial"`: `0` results.
5. **ECCC (`eccc.weizmann.ac.il/year/{2024,2025,2026}/`):**
   - Scanned for `koiran|lacunary|binomial|0907.5575|1311.5694|power sum|powsum`: `0` hits.
6. **Citation & Errata Tracking (Crossref, OpenCitations, Semantic Scholar):**
   - **Crossref:** `10.1016/j.jsc.2020.06.006` (`CGKPS21`: `is-referenced-by-count: 2`, `update-to: None`); `10.1016/j.jsc.2014.09.007` (`KPT15`: `is-referenced-by-count: 18`, `update-to: None`) — zero errata/corrigenda.
   - **OpenCitations:** `10.1016/j.jsc.2020.06.006` (`3` entries; resolved `10.1145/3666000.3672621` *Corrigimus, verificamus, vincimus* and `10.1145/3476446.3535495` *Rank-Sensitive Computation of the Rank Profile of a Polynomial Matrix* — unrelated); `10.1016/j.jsc.2014.09.007` (`17` citations).
   - **Semantic Scholar:** `ARXIV:1205.1015` (`40` citations, incl. `2611.12613` Budan–Fourier, `2409.01651` fewnomials, `2304.11325` CCC 2021 depth-4 PIT); `ARXIV:0907.5575` (`1` indexed citation: `1004.4960`). Checked alongside `notes/novelty-gate2-watch-3.md` (`#803`).
7. **GitHub (`gh search repos`) & Zenodo:**
   - `gh search repos "0907.5575"`, `"1311.5694"`, `"PowSumZero"` -> `0` repos each. Zenodo API (`"0907.5575" OR "1311.5694" OR "PowSumZero"`) -> `0` hits.
8. **Web Search (`search_web`):**
   - Queries: `"0907.5575" OR "varying binomial" OR "X^n-1)/(X-1)" Koiran Kaltofen lower bound OR PIT OR "PowSumZero"`, `"1311.5694" OR "Chattopadhyay" "Grenet" "Koiran" "Portier" "Strozecki" "non-monic" OR "Kaltofen" OR "complex" lower bound`, `"Kaltofen" "(X^n-1)/(X-1)" Koiran OR "X^N-1)/(X-1)" lacunary lower bound`.
   - Zero prior resolutions found for Kaltofen's $(X^N-1)/(X-1)$ over $\mathbb{C}$, unconditional $\prod_{i=1}^M(X^i-1)$ bounds in §6 Items 1–2, Type-2 oracle elimination, $\le 2$-base PIT, or `PowSumZero` equivalence.

## Near-Misses Found & Why They Do Not Settle Claimed Novel Scope

- **`CGKPS13/21` (`arXiv:1311.5694v2` / *J. Symb. Comput.* 104, 2021, Thm 3.7 & Thm 3.5 + Lenstra 1999):** Settles monic PIT (`Thm 7(a)`), single-base PIT (`Thm 7(b)`), and unrestricted `MultiPowSumZero` upper reduction (`Thm 8(2)`); all credited explicitly in revised `TARGET.md` and `PROOF.md`. Leaves open Kaltofen's $(X^N-1)/(X-1)$, $\mathbb{C}$/char-$0$ lower bounds, Type-2 oracle elimination, $\le 2$-base PIT, and `PowSumZero` equivalence (`Thms 3, 4, Prop. 5, Thms 6, 7(c), 8`).
- **`KPT12/15` (`arXiv:1205.1015v3`) & `arXiv:2611.12613`:** Real-root counting ($O(t^4)$ over $\mathbb{R}$), inapplicable to $(X^N-1)/(X-1)$ / $\prod (X^i-1)$ over $\mathbb{C}$ and doubly exponential in $t$ for bit-model white-box PIT.
- **`GKPS11` (`1107.1434`) & `arXiv:2602.20832` (Shpilka–Tal 2026):** Unary-degree or uniform-exponent depth-4 powering models; do not handle binary varying exponents $(\alpha_j, \beta_j)$ or $(X^N-1)/(X-1)$.

## What Was Not Covered

- Semantic Scholar `ARXIV:1311.5694` citations endpoint returned `HTTP 429` (covered via Crossref, OpenCitations `10.1016/j.jsc.2020.06.006`, web search, and `novelty-gate2-watch-3.md` direct inspection).
- `gh search code` was omitted due to ongoing code-search rate limit (`gh search repos` and `watch-3`'s earlier `gh search code` check succeeded).
- Paywalled journal full texts beyond arXiv preprints (`0907.5575v2`, `1205.1015v3`, `1311.5694v2`) were not individually downloaded.
