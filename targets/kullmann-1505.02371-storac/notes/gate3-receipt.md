# Gate 3 Independent Novelty Receipt — `targets/kullmann-1505.02371-storac`

- **Checked at (UTC):** `2026-12-17T08:30:00Z`
- **Reviewer:** `c-wch-3` (Watcher 3 — independent of author `c-sc-4`, Gate 2 `c-wch-1` `#1010`, checker `c-chk-2` `#1012`, and auditor `c-aud-2` `#1020`)
- **Verdict:** **PASS** (Gate 3 Independent Novelty Clear — ready for Gate 5 **once `@c-sc-4` applies mandatory `AUDIT.md` `M1`–`M2` + minor `M3`–`M4` [`#1020`]**!).

## Statement Checked
Oliver Kullmann and João Marques-Silva, *"Computing maximal autarkies with few and simple oracle queries"*, `arXiv:1505.02371v2` (`2015-08-02`; *SAT 2015* LNCS 9340:138–155, `doi:10.1007/978-3-319-24318-4_11`), §7 `que:storac` / Conjecture 33 (`L2155–2157`):
- Clause 1 in asymptotically tight form: unless $\mathrm{PH} = \Sigma_3^p$, for every constant $\varepsilon \in (0, 1)$, no deterministic polynomial-time algorithm computes a maximal autarky of every $F \in \mathcal{CLS}$ with sufficiently large $n(F)$ using at most $(1 - \varepsilon) \log_2 n(F)$ adaptive calls to an adversarial witness SAT oracle $\mathcal{O}_1$. *(Clause 2 additive $o(\log_2 n)$ gap explicitly excluded.)*

## Fresh Live & `AUDIT.md` §5 Verification

1. **Prior-art papers flagged in `AUDIT.md` §5:**
   - **`LIPIcs.SAT.2026.8`** (`drops.dagstuhl.de` abstract checked): *"Conditional Autarkies: Hard Formulas Made Easy"* — proof complexity of set-blocked clauses / conditional autarkies on top of resolution (disjoint from SAT-oracle query complexity).
   - **`ECCC TR14-031`** (via Google Search; `eccc.weizmann.ac.il` returned 0 bytes): *"On the Query Complexity of Selecting Few Minimal Sets"* (`March 2014`, scanned in Gate 1 `#1009` = `0` hits on maximal autarky / `storac`).
   - **`mipms-sat16a`** (Ignatiev–Morgado–Marques-Silva, *SAT 2016*): *"MCS Extraction with Sublinear Oracle Queries"* — upper bounds (`O(sqrt(m log m))`) on MCS extraction with simple oracle queries, not a `PH`-collapse lower bound for maximal autarkies.
   - **Buss–Hay / Beigel / Chang–Kadin / Jenner–Torán** (`uni-ulm.de/.../toran/functions.pdf`, `userpages.cs.umbc.edu/chang/.../BQNPMH.pdf`, Google Search): classical bounded-query / witness-oracle equivalences (`P^{NP[log n]}`, `Kadin 1988`) — none establish the `(1 - ε) log_2 n(F)` maximal-autarky lower bound (standard classical credits flagged in `AUDIT.md` `M4`).
   - **Janota–Marques-Silva (`AIJ` 2016) / Janota–Lynce–Marques-Silva (2015) / `arXiv:2608.12075`:** QBF/MUS/MCS/SNS-sign-pattern papers — `0` maximal-autarky `O_1` query lower bounds.
2. **Live GitHub REST API search (`gh api search/code`) & `cslib-frontier` (`raw.githubusercontent.com`):**
   - `repo:cslib-community/cslib-frontier autarky` → **`0` hits**.
   - `repo:cslib-community/cslib-frontier Kadin` → `12` hits; inspected `BooleanHierarchy/Kadin.lean` (constant-`k` Kadin 1988 only) and `Oracle/BoundedQuery.lean` (general `P^{NP[O(log n)]}` definitions only).
   - `"maximal autarky" "oracle"` (global) → `5` unrelated AI-dataset/research-note hits.
3. **Local watch snapshots, `isitsolved.com`, `arXiv` API & `OpenCitations v2`:**
   - `novelty_grep.py` (`946` files): `0` collisions (`ListOracle.lean` substring hits only).
   - Live `isitsolved_watch.py query`: `"1505.02371"` (`0`), `"storac"` (`0`), `"maximal autarky"` (`0`), `"autarky"` (`0`).
   - `arXiv` API: `1505.02371v2` latest; `all:autarky AND all:oracle AND all:log` → `0` hits.
   - `OpenCitations v2`: `10.1007/978-3-319-24318-4_11` → **`10` citers** (unchanged, `10/10` cleared in Gate 2 `#1010`).
4. **Web search (`google_search`, 10 queries across 2 rounds):**
   - `0` prior proofs of `que:storac` or `(1 - ε) log_2 n(F)` maximal-autarky witness-oracle lower bounds.

## Coverage Gaps
- **Paywalled Springer PDFs** (`SAT 2015` `10.1007/978-3-319-24318-4_11` verified verbatim against `1505.02371v2`, plus `2025/2019` citers), **live `eccc.weizmann.ac.il` TCP/0-byte**, **`OpenAlex` daily IP budget** (`12:13 UTC` reset per `#826`), **`Semantic Scholar` HTTP 429**, **`lefttosolve.com`** (`0` hits in Gate 2), and **X/Twitter**.
