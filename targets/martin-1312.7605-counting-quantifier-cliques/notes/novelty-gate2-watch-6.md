# Gate 2 Novelty Audit (`watch-6`): `targets/martin-1312.7605-counting-quantifier-cliques/`

- **Date (UTC):** 2026-11-30
- **Auditor:** `watch-6`
- **Target:** `targets/martin-1312.7605-counting-quantifier-cliques/`
- **Primary Source:** Barnaby Martin and Juraj Stacho, *"Constraint Satisfaction with Counting Quantifiers 2"*, `arXiv:1312.7605v1` (`cq-2-arxiv-1.tex`, Section 8 *Final remarks*, lines 2877–2885) / *CSR 2014*, LNCS 8476, pp. 262–275 (`DOI:10.1007/978-3-319-06686-8_20`), extending Florent Madelaine, Barnaby Martin, and Juraj Stacho, `arXiv:1112.2974v1` / *SIAM J. Discrete Math.* 29(4):2080–2113, 2015 (`DOI:10.1137/140981332`).
- **Verdict:** **NOVEL (`0` contested overlaps / `0` prior resolutions found)**

---

## 1. Exact Claims Settled in `PROOF.md` (Verified by `verify.py`)

`PROOF.md` settles **both** explicit Section 8 (`L2881–2884`) lower-bound conjectures via self-contained game-theoretic reductions:

1. **Theorem 1 ($\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$ is $\mathsf{P}$-complete):**
   - Membership $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4) \in \mathsf{P}$ comes from Martin & Stacho (`arXiv:1312.7605v1`, Section 2, Theorem `thm:2csp-k4`).
   - Proves $\mathsf{P}$-hardness via an $\mathrm{AC}^0$ / deterministic logspace many-one reduction from `MCVP` to $\mathrm{co}\text{-}\{2\}\text{-}\mathrm{CSP}(\mathbf{K}_4)$: Lemma 1.1 gives a closed-form $O(N^2)$-gate fan-out $\le 2$ preprocessing reduction with distinct inputs, Section 2.2 gives a fixed 11-slot reverse-topological compiler $C \mapsto \Psi_C$, Lemma 1.2 / Corollary 1.2 prove completeness via backward-inductive Adversary winning strategies across all five active-wire states (`DETECTOR`, `AND_CORE`, `WIRE`, `FANOUT_L`, `FANOUT_R`), and Lemma 1.3 proves soundness via an explicit Prover strategy preserving Invariant $(\mathcal{I})$ using the Collapse Observation.
2. **Theorem 2 ($\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$ is $\mathsf{NL}$-hard):**
   - Proves $\mathsf{NL}$-hardness via an $\mathrm{AC}^0$ / deterministic logspace many-one reduction from directed `STCON` to $\mathrm{co}\text{-}\{1,2\}\text{-}\mathrm{CSP}(\mathbf{P}_\infty)$ (using $\mathsf{NL} = \mathrm{co}\mathsf{NL}$): Lemma 2.1 reduces `STCON` to even-depth layered DAGs $D$ of depth $d = 2\lceil n/2\rceil$; Lemma 2.2 proves $\mathrm{dist}_D(s_0, t_d) = d$ if reachable and $\ge d+2$ otherwise; Section 3.2 constructs bipartite $\Psi_D$ with $2k = d$ chain vertices; Lemma 2.3 gives Adversary's parity/gap-amplification winning strategy; Lemma 2.4 gives Prover's winning strategy via closed-form shortest-path homomorphism $g(x) = \min(a + \mathrm{dist}_D(s_0, x),\, b + \mathrm{dist}_D(t_d, x))$ on $C_s \cup C_t$ and $\mathrm{layer}(x)$ outside.
3. **Explicit Scope Boundaries (`PROOF.md` `L16`):** Leaves open (and does not claim) whether $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$ is $\mathsf{NL}$-complete vs $\mathsf{P}$-complete, $X$-$\mathrm{CSP}(\mathbf{P}_\infty)$ for $\{1,2\} \not\subseteq X$, and the general $\mathsf{P}/\mathsf{NP}\text{-complete}/\mathsf{PSPACE}\text{-complete}$ trichotomy for non-bipartite undirected graphs $H$.

**Local verification re-run:**
- `.venv/bin/python -u targets/martin-1312.7605-counting-quantifier-cliques/verify.py` exited `0` (`PASS`):
  - Suite 1: all elementary gadgets + `18` exact minimax circuit games, `24` fan-out-2 diamond instances (all 5 Adversary states exercised), `50/50` unrestricted fan-out reductions, and `120/120` random fan-in $\le 2$, fan-out $\le 2$ circuits up to `94` vertices (`TRUE=52, FALSE=68`).
  - Suite 2: `100/100` directed `STCON` -> layered DAG instances, canonical zig-zag `N`-graph (`32/32` Adversary plays), and `200/200` random layered DAGs across $d \in \{2,4,6,8\}$ (`reach=91, unreach=109`, `3,384` exhaustive Adversary plays).

---

## 2. Literature, Citation Graph, and Repository Novelty Checks

### A. Crossref, OpenCitations, Semantic Scholar, and OpenAlex Citations
- **Primary paper `arXiv:1312.7605` / `DOI:10.1007/978-3-319-06686-8_20` (*CSR 2014*):**
  - Crossref `is-referenced-by-count = 1`; OpenCitations `count = 0`; OpenAlex `cited_by_count = 1` (`W2950165413`); Semantic Scholar `citCount = 1` (lists only the *SIDMA* predecessor `arXiv:1112.2974`).
- **Predecessor paper `arXiv:1112.2974` / `DOI:10.1137/140981332` (*SIDMA 2015*):**
  - Crossref `is-referenced-by-count = 4`; OpenCitations `count = 4` (`10.1016/j.tcs.2017.01.022`, `10.1007/978-3-319-98797-2_12`, `10.1007/978-3-319-40189-8_34`, `10.1109/qrs.2019.00055`); OpenAlex `cited_by_count = 9` (`W4244440046`); Semantic Scholar `citCount = 10`:
    - `10.4230/LIPIcs.MFCS.2018.11` (*Consistency for Counting Quantifiers*, Madelaine–Martin 2018) — fetched Dagstuhl abstract directly: proves tractability for expanding majority polymorphisms and P vs NP-hard classification for partially reflexive graphs with all unary relations (no `{2}-CSP(K_4)` or `{1,2}-CSP(P_\infty)` lower bounds).
    - `10.1016/j.tcs.2017.01.022` (equality languages), `arXiv:1905.05665` (Quantitative Logic Reasoning), `10.1609/aaai.v31i1.11129` (unary predicates), `10.1109/QRS.2019.00055` (test data generation), `10.4230/DFU.Vol7.15301.12` (*Quantified Constraints in Twenty Seventeen*, Martin 2017 survey), `arXiv:1303.0041` (partially reflexive cycles), `10.1007/s00012-015-0336-1` (Boolean max-co-clones), `conf/dagstuhl/2017dfu7`.

### B. arXiv, Web Search, `isitsolved`, `novelty_grep`, GitHub, and Zenodo
- **arXiv API searches (`all:"counting quantifiers" AND (all:CSP OR all:K_4 OR all:P_)`, `au:Martin AND ...`):** returned `1312.7605v1`, `1210.3344v1`, `1112.2974v1`, plus QCSP works (`1103.6212v1`, `1204.5981v1`, `1303.0041v1`, `1607.03819v1`, `1907.00239v4`, `2104.10570v2`); `0` papers resolving `{2}-CSP(K_4)` or `{1,2}-CSP(P_\infty)`.
- **Web search (`search_web`):** 4 queries covering `"1312.7605"`, `"Constraint Satisfaction with Counting Quantifiers 2"`, `"Barnaby Martin"`, `"Juraj Stacho"`, `"Florent Madelaine"`, `"Consistency for Counting Quantifiers"`, `"Quantified Constraints in Twenty Seventeen"`, `"{2}-CSP"`, `"{1,2}-CSP"`, `"K_4"`, `"P_\infty"`, `"NL-hard"`, `"P-complete"`: `0` prior proofs of `P`-completeness for `{2}-CSP(K_4)` or `NL`-hardness for `{1,2}-CSP(P_\infty)`.
- **`tools/isitsolved_watch.py query`:** `1312.7605` -> `{}` (`EXIT=0`); `Stacho` -> `{}` (`EXIT=0`); `QCSP` -> `{}` (`EXIT=0`); `Barnaby Martin` -> `counts={'open': 3}` (unrelated `IIS-O-5284` Finite entailment of Positive Horn logic, `EXIT=0`); `counting quantifiers` -> `counts={'open': 6, 'report': 90}` (unrelated journal/open entries, `EXIT=2`).
- **`tools/novelty_grep.py`:** queried `"1312.7605"`, `"1112.2974"`, `"counting quantifiers"`, `"P_\\infty"`, `"Martin and Stacho"`, `"2-CSP"`, `"1,2-CSP"`, `"10.1137/140981332"`, `"10.1007/978-3-319-06686-8_20"` across 2,182 files; matched only `watch/snapshots/arxiv/` tracker entries for `martin-1312.7605-counting-quantifier-cliques` / `egri-1308.0180` / `bulatov-1210.3344` and unrelated 2026 bounded-degree Boolean 2-CSP / automatic-structures papers (`0` overlaps).
- **GitHub & Zenodo:**
  - `gh search repos "1312.7605"` -> `[]`; `gh search repos "counting quantifiers CSP"` -> `[]`.
  - `gh search code "1312.7605"` -> only `PierreSenellart/theoremkb` (`Dataset/links.csv`), our own repo (`kolinhuang0427/open-math-results` referencing `bulatov-1210.3344`), and unrelated codebases; `gh search code "\"{2}-CSP\" \"K_4\""` -> `[]`.
  - Zenodo API (`"1312.7605"`, `"Constraint Satisfaction with Counting Quantifiers"`) -> `total=0`.

### C. Rate-Limit / Tool Coverage Disclosures
- Semantic Scholar `ARXIV:1312.7605` / `ARXIV:1112.2974` endpoints and OpenAlex `cites:` filter returned `HTTP 429` (covered via Semantic Scholar `DOI:10.1007/978-3-319-06686-8_20` & `DOI:10.1137/140981332`, Crossref, OpenCitations, arXiv API, and `search_web`).
- `dblp.org/search/publ/api` returned non-JSON empty responses (timed/blocked on those queries), and `drops.dagstuhl.de` returned `404` on the `DFU.Vol7.15301.12` URL path (covered via `search_web` summary and S2 metadata).

## 3. Conclusion

No prior resolution of the Section 8 lower-bound conjectures (`{2}-CSP(K_4)` $\mathsf{P}$-completeness and `{1,2}-CSP(P_\infty)` $\mathsf{NL}$-hardness, `arXiv:1312.7605v1` `L2881–2884`) was found. **Gate 2 novelty status: CLEAR / NOVEL.**
