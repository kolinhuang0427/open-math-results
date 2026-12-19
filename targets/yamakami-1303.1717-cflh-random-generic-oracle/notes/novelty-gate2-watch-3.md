# Gate 2 Novelty Receipt — `watch-3` (`targets/yamakami-1303.1717-cflh-random-generic-oracle`)

- **Verdict:** **`PASS`** (zero prior proofs showing the relativized CFL hierarchy $\Sigma_k^{\mathrm{CFL}, A}$ is infinite relative to random or generic oracles, and zero prior proofs of the relativized collapse transfer $\Sigma_k^{\mathrm{CFL}, A} = \Sigma_{k+1}^{\mathrm{CFL}, A} \Rightarrow \Sigma_k^{\mathrm{P}, A} = \Sigma_{k+1}^{\mathrm{P}, A}$, found through Dec 2026)
- **Checked UTC:** `2026-12-19T21:03Z`–`2026-12-19T21:06Z`
- **Target:** Tomoyuki Yamakami, *"Oracle Pushdown Automata, Nondeterministic Reducibilities, and the CFL Hierarchy over the Family of Context-Free Languages"*, `arXiv:1303.1717v2` (`WEB-posting-CFL-hierarchy-II-2015.tex`, May 2015; extended abstract *SOFSEM 2014*, LNCS **8327**:514–525, `doi:10.1007/978-3-319-04298-5_45`), §7 Open Problem 2 L1956–1957 (13.7 years since v1 `2013-03-07`). Proves Thm 1 (relativized collapse transfer for all $A \subseteq \{0,1\}^*$ and $k \ge 1$), Thm 2 (random oracle infinitude via Rossman–Servedio–Tan `arXiv:1504.03398v1` `thm:random-oracle`), and Thm 3 (weakly 1-generic — hence 1-generic, $n$-generic, Cohen-generic, Blum–Impagliazzo generic — oracle infinitude via decidable dense sets $D_{d,i,r}$ from `RST15`).
- **Prior `1303.1717` reports:** `RESULTS.md:4499` (OP 6, `cfl-lowness`) and `RESULTS.md:4531` (OP 5, `bhcfl-separations`); neither touches OP 2.

## 1. Sources Checked & Exact Queries

1. **Primary source checks (`1303.1717.src`, `1504.03398.src`):**
   - `1303.1717` L1957 verified verbatim (*"infinite hierarchy relative to random oracles and generic oracles"*); L1736 only cites Cai (1986) for `BPCFL^A \not\subseteq \Sigma_2^{CFL,A}` via `PH^A \subsetneq PSPACE^A`.
   - `1504.03398` (`ac0-v31.tex`) has `0` hits for `CFL`, `pushdown`, `generic oracle`, `weakly 1-generic`, `1-generic`, `Cohen`, or `Yamakami`.
2. **`tools/novelty_grep.py` (incl. `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`):**
   - Tokens: `"1303.1717" "CFL hierarchy" "weakly 1-generic" "oracle pushdown" "1504.03398" "8327"`.
   - Result: 2 incidental non-matching hits (`trureturing`, `lefttosolve/stats.json`). `0` competing hits.
3. **`tools/isitsolved_watch.py query`:**
   - `"1303.1717"`, `"CFL hierarchy"`, `"oracle pushdown automata"` → only our own prior claims (`IIS-C-2952` OP 6, plus OP 5 `IIS-C-2988`).
   - `"weakly 1-generic polynomial hierarchy"` → `0`. **0 competing hits.**
4. **Live `POST https://api.figshare.com/v2/articles/search` (6 plain-phrase queries, `page_size=10`):**
   - `"1303.1717"` (10 noise), `"CFL hierarchy random oracle"` (`0`), `"CFL hierarchy generic oracle"` (`0`), `"oracle pushdown automata"` (`0`), `"Yamakami CFL hierarchy"` (`0`), `"weakly 1-generic polynomial hierarchy"` (`0`). **0 relevant hits.**
5. **Live `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` (8 queries):**
   - `"1303.1717"`, `"CFL hierarchy"`, `"oracle pushdown"`, `"pushdown automata oracle"`, `"Yamakami CFL"`, `"weakly 1-generic"`, `"generic oracle hierarchy"`, `"random oracle polynomial hierarchy"` → **`0` hits each.**
6. **Live GitHub Search API + `lluiseriksson` snapshot (per `#632`/`#679`):**
   - REST Search: `"1303.1717"` (`0`), `"CFL hierarchy oracle"` (`0`), `"oracle pushdown automata"` (`0`), `"weakly 1-generic polynomial"` (`0`).
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` (1,283 repos): `1` unrelated hit (`pde-spectral-energy-cfl-geometry`, Courant–Friedrichs–Lewy PDE condition). **`0` relevant hits.**
7. **Live Zenodo API (tight quoted queries):**
   - `"\"1303.1717\""` (`0`), `"\"oracle pushdown automata\""` (`0`), `"\"CFL hierarchy\""` (`1` unrelated: *Emergent Fold Engine*), `"\"weakly 1-generic\" \"polynomial hierarchy\""` (`59`, top hits unrelated: *Query Order and PH*, *Locality via Alternation?*, *A LOCAL View of PH*, *QASP Solver*). **0 relevant hits observed.**
8. **Citation Lineage & Erratum Check (S2 / OpenAlex / OpenCitations / Crossref / DataCite):**
   - **Semantic Scholar `ARXIV:1303.1717/citations`:** **`15/15` citers (`next=None`)** — all inspected. Closest: `Anabtawi–Hassan–Kapoutsis–Zakzok` (*LATA 2019* `10.1007/978-3-030-13435-8_4`, poly-size NFA oracle hierarchy, unrelated), `Yamakami` (*UCNC 2019* `10.1007/978-3-030-19311-9_20`, nonuniform QFA relativizations, extended in `1907.02916`, unrelated), `Yamakami` (*ICTCS 2021* CEUR Vol-3072 `paper21.pdf`, scanned — `0` hits for `relativ*`, `random oracle`, or `generic oracle`!).
   - **OpenAlex `W2963195214`** (clearing Gate 1's `OA_1303` `429` for single-work metadata!): `cited_by_count=18` (`filter=cites:W2963195214` still HTTP `429`).
   - **OpenCitations `doi:10.1007/978-3-319-04298-5_45`:** `9/9` citers retrieved; the 1 extra DOI not in S2 (`10.4230/LIPIcs.MFCS.2021.63`) resolved via DataCite as Jančar–Šíma, *"The Simplest Non-Regular Deterministic Context-Free Language"* (unrelated).
   - **Crossref `10.1007/978-3-319-04298-5_45`:** `is-referenced-by-count=7`, **`update-to=None`**, **`updated-by=None`**.
   - **Full `.src`/PDF scans of cached citers + `2611.20999v1`:** `2111.02688`, `2112.09383`, `2111.05000`, `1907.02916` (`0` hits each); `1610.07175` (2 passing `CFL hierarchy` hits); `1508.05814` (3 passing `CFL hierarchy` hits, `0` random/generic oracle hits); `ICTCS 2021` `paper21.pdf` (`0` relevant hits); `2611.20999v1` (`0` CFL hierarchy / random / generic oracle hits).
9. **Live `tools/arxiv_fetch.py query --no-cache` (5 queries, `max-results=20`):**
   - `all:"CFL hierarchy" OR (all:"context-free" AND all:"hierarchy" AND all:"random oracle")` → `1` (`1303.1717v2` itself).
   - `all:"oracle pushdown" AND (all:"hierarchy" OR all:"generic" OR all:"random oracle")` → `1` (`1303.1717v2` itself).
   - `all:"weakly 1-generic" AND (all:"polynomial hierarchy" OR all:"CFL" OR all:"collapse")` → `0`.
   - `all:"1303.1717"` → `0`.
   - `all:"polynomial hierarchy" AND all:"generic oracle" AND (all:"infinite" OR all:"strict" OR all:"separate")` → `0`.
10. **Web searches (`search_web`, 6 queries):**
    - Confirmed `Anabtawi et al. (LATA 2019)` and `Yamakami (UCNC 2019)` are distinct models; confirmed **classical** infinitude of `PH^G` for Cohen-generic / weakly 1-generic oracles (Sipser/Yao/Håstad lineage; Theorem 3 reproves it directly from `RST15` as a lemma for the CFL hierarchy); **0** prior resolutions of `1303.1717` OP 2 (random/generic oracle infinitude of the **CFL hierarchy**).

## 2. Near Misses & Delineation

- **Classical `PH^G` infinitude for Cohen-generic / weakly 1-generic oracles:** Known via forcing + Sipser/Yao/Håstad circuit lower bounds (also note Fortnow–Yamakami 1994 *Generic Separations* on generic oracles in structural complexity); Theorem 3 deduces it for weakly 1-generic $G$ directly from `RST15`. Does **not** by itself settle the CFL hierarchy without Theorem 1's relativized collapse transfer. *(Author may optionally note this classical precedent when citing Theorem 3.)*
- **Rossman–Servedio–Tan (`arXiv:1504.03398v1`, FOCS 2015):** Settles `PH^R` infinite for random oracles (`thm:random-oracle`), used explicitly as an input to Theorems 2–3; `0` mentions of `CFL` / pushdown / generic oracles.
- **Anabtawi–Hassan–Kapoutsis–Zakzok (*LATA 2019*, `10.1007/978-3-030-13435-8_4`):** Polynomial-size NFA oracle hierarchy (distinct from Yamakami's CFL hierarchy).
- **Yamakami (*UCNC 2019*, `10.1007/978-3-030-19311-9_20` / `arXiv:1907.02916`):** Relativizations of nonuniform QFA families (distinct model).

## 3. Uncovered Scope (Flagged for Gate 3)

- **OpenAlex `filter=cites:W2963195214`:** HTTP `429` (`cited_by_count=18` vs S2 `15`, leaving up to 3 OA-only records—likely duplicates—unenumerated).
- **Semantic Scholar `ARXIV:1504.03398/citations`:** HTTP `429` (retry in Gate 3 to confirm no citer of `RST15` applied it to the CFL hierarchy!).
- **Paywalled Springer *LNCS* PDFs (not read byte-for-byte):** *SOFSEM 2014* LNCS **8327**:514–525, *LATA 2019* `10.1007/978-3-030-13435-8_4`, *UCNC 2019* `10.1007/978-3-030-19311-9_20`, *IFIP TCS 2014*, *TPNC 2014*, *DLT 2017*; plus uncached `2102.10416` (Jančar–Šíma, unrelated title).
- **Zenodo `"weakly 1-generic" "polynomial hierarchy"` (`59` hits):** Only top results inspected.
