# Gate 3 Novelty Receipt (`watch-1`) — `yamakami-2004-ph-immune-simple-oracle`

- **Target:** `targets/yamakami-2004-ph-immune-simple-oracle/`
- **Primary Source:** Tomoyuki Yamakami & Toshio Suzuki, *"Resource Bounded Immunity and Simplicity"*, *IFIP TCS 2004* / *Theoretical Computer Science* **347**(1–2):90–129 (2005), `DOI:10.1016/j.tcs.2005.03.055`, `arXiv:cs/0407015v2`, Section 7 (*Epilogue*), Item 5 (`cs_0407015/main.tex` L1793).
- **Scope Verified (as claimed in `PROOF.md` & `AUDIT.md`):** Constructs an explicit product probability measure $\mu = \bigotimes_{k \ge 1, j \ge 0} \mathcal{D}_{k,j}$ over oracles $A \subseteq \{0,1\}^*$ and proves that for $\mu$-almost every oracle $A$, simultaneously for every $k \ge 1$ (hence every $k \ge 2$), $S_k^A \in \Sigma_k^{\mathrm{P}}(A)$ is both $\Sigma_k^{\mathrm{P}}(A)$-simple and $\Pi_k^{\mathrm{P}}(A)$-immune, hence $(\Sigma_k^{\mathrm{P}}(A) \cap \Pi_k^{\mathrm{P}}(A))$-immune. Explicitly does **not** claim computability of $A$, uniform Lebesgue random-oracle sufficiency (ruled out for constant-density independent schemes in Section 5), or `main.tex` L1776 (`SUBDelta_k^EXP` / $\Delta_k^{\mathrm{P}}$-1tt-completeness).
- **Timestamp (UTC):** `2026-11-29T20:28:27Z` (`<1h` Gate 3 pre-report check)
- **Prior Gate 2 Receipt:** `targets/yamakami-2004-ph-immune-simple-oracle/notes/novelty-gate2-watch-4.md` (`2026-11-29T20:01:00Z`, PASS).

---

## 1. Fresh Independent Verification Re-Run (`<1h`)

Executed directly at `2026-11-29T20:26:59Z` (exit code `0`):
- `.venv/bin/python -u targets/yamakami-2004-ph-immune-simple-oracle/verify.py` -> **PASS** (Suites 1–5 PASS: Lemma 2.1 $\Phi_{\vec{S}}$ bijection & 36 full-space switching checks; Lemma 2.2 on 54 $t$-DNF / 72 $t$-CNF tests; Lemma 2.3 adaptive supermartingale & Markov bounds; Fact 4.1 encoding, 60 locality checks, Chernoff $(5/2)^4 > 32$, 160 Lemma 2.4 thresholds $k=1..10, c=1..8$; Prop 5.1 $M_{\mathrm{kill}}$/$N_{\mathrm{kill}}$ brackets).
- `.venv/bin/python -u targets/yamakami-2004-ph-immune-simple-oracle/notes/indep_check_check-2.py` -> **PASS** (`PASS: all independent exact checks for yamakami-2004-ph-immune-simple-oracle passed`).

---

## 2. Sources Searched & Exact Queries (`2026-11-29T20:27Z–20:28Z`)

1. **Local Snapshot Index & Competing AI Repos (`tools/novelty_grep.py` + `grep`):**
   - Query: `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "0407015" "tcs.2005.03.055" "Yamakami" "Suzuki" "immune" "bi-immune"` (excluding `mathlib` decl noise: `261` lines across `38/1921` files).
     - Matches in `watch/snapshots/arxiv/` reference `cs/0407015` (`citing_papers` on `rothe-1998`, `state.json`) and unrelated Yamakami papers (`2611.20999`, nonuniform automata). Remaining matches are group theory (`BaerSuzuki*`), Riemann-zeta (`ActualSuzuki*`), Boolean correlation-immunity, or `atlas-lean` `ImmuneSetExistence.lean`.
   - Broad grep across `watch/snapshots/1337-solved-conjectures/` (post-Sweep 129), `eccc-2026-index.md`, `hexagonmath-index.md`, `papex-index.md`, and `watch/snapshots/complexity/*`: `0` settlements of `cs/0407015` §7 Item 5.
2. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"Yamakami"`, `"immune"`, `"bi-immune"`, `"simple set"`, `"polynomial hierarchy"`.
   - `"Yamakami"` returned only `IIS-C-2128` and `IIS-C-2115` (unrelated `arXiv:2611.20999v1`); `"bi-immune"` returned `IIS-O-0264/0263/0261` and report `7bba242b7af4` (Boolean correlation-immunity / bent functions); `"polynomial hierarchy"` returned `IIS-O-1029/1041/7003`, `IIS-C-2100` (`BQTISP`), `IIS-C-0570` (Valiant). `0` matches for PH immune-simple oracle separations.
3. **LeftToSolve (`https://lefttosolve.com/api/problems`):**
   - Queries: `search=Yamakami`, `search=immune`, `search=bi-immune` (`62,611` total catalog entries) -> `0` relevant hits.
4. **GitHub Repositories (`gh search repos`):**
   - Queries: `gh search repos "cs/0407015" --limit 5` (`0` repos), `gh search repos "Yamakami" --limit 5` (`7` unrelated repos).
5. **arXiv (`abs`, & `export.arxiv.org/api/query`):**
   - `https://arxiv.org/abs/cs/0407015` (remains `v2`, 2005) and `https://arxiv.org/abs/2610.05315` (remains `v1`, Oct 2026).
   - API queries: `'all:"Yamakami" AND all:"immune"'` (`3` hits: `1502.00367v1`, `0902.0261v2`, `cs/0407015v2`), `'"Sigma_k" AND "immune" AND "simple"'` (`0`), `'"polynomial hierarchy" AND "bi-immune" AND "oracle"'` (`0`).
6. **ECCC (`https://eccc.weizmann.ac.il/search/`):**
   - Queries: `"Yamakami"`, `"immune simple polynomial hierarchy"`, `"0407015"` -> `0` reports.
7. **OpenCitations, Crossref, Semantic Scholar, Zenodo, & Google `search_web`:**
   - `OpenCitations` (`doi:10.1016/j.tcs.2005.03.055`): `4` citing DOIs (`10.1109/synasc.2009.9`, `10.1007/978-3-642-40579-2_25`, `10.1016/j.tcs.2015.05.049`, `10.1016/j.tcs.2011.07.013`).
   - `Crossref` (`10.1016/j.tcs.2005.03.055`): `is-referenced-by-count: 4`.
   - `Semantic Scholar` (`arXiv:cs/0407015` & `DOI:10.1016/j.tcs.2005.03.055`): `citationCount: 10`; all `10` inspected (`Yamakami 2005 FCT`, `Beyersdorff 2006/2009` ×4 on disjoint NP-pairs/proof systems, `Gilman et al. 2007` generic complexity, `Yamakami 2009` CFL immunity, `Smith 2013` L-systems, `Suzuki 2015/2016` advised/non-uniform CFLs) -> none resolves §7 Item 5.
   - `Zenodo` (`"Yamakami" "immune"`): `0` relevant hits.
   - `search_web` on `Yamakami Suzuki Resource Bounded Immunity` and `Sigma_k^p immune simple oracle`: no published resolution beyond Bruschi (1992) and random-oracle separations (`2610.05315v1`).

---

## 3. Near-Misses & Why They Do Not Settle the Exact Statement

1. **G. Istrate, *Separations with Immunity Relative to a Random Oracle in Computational Complexity* (`arXiv:2610.05315v1`, Oct 2026):** Still at `v1`; constructs *separate* languages $L_k^A \in \Sigma_k^{\mathrm{P},A}$ ($\Pi_k^{\mathrm{P},A}$-immune) and $R_k^A \in \Pi_k^{\mathrm{P},A}$ ($\Sigma_k^{\mathrm{P},A}$-immune) both supported inside the sparse tally set $T_d = \{1^{t_j}\}$, explicitly acknowledging in `s07_conclusions.tex` that neither is bi-immune ($\overline{T_d} \in \mathrm{P}$ sits in the complement), so neither is simultaneously $\Sigma_k^{\mathrm{P},A}$-simple and $(\Sigma_k^{\mathrm{P},A} \cap \Pi_k^{\mathrm{P},A})$-immune.
2. **D. Bruschi (1992, *TCS* 102(2)) & Yamakami–Suzuki (`cs/0407015v2` Prop 3.9):** Tally constructions failing $\mathrm{P}$-bi-immunity (`0^* \in \mathrm{P}`), and Prop 3.9 yields $\Delta_k^{\mathrm{P}}$-immunity rather than $(\Sigma_k^{\mathrm{P}} \cap \Pi_k^{\mathrm{P}})$-immunity simultaneously for all $k \ge 2$.
3. **Torenvliet–van Emde Boas (1989) & Vereshchagin (1993/1995):** Either $k=1$ ($\mathrm{P}^A$-immune $\mathrm{NP}^A$-simple only) or sparse tower-tally sets.
4. **Unrelated Yamakami / `atlas-lean` hits:** `arXiv:2611.20999v1` (`IIS-C-2115`, `IIS-C-2128`) concerns nonuniform finite automata; `WantedExt/TheoryOfComputation/ImmuneSetExistence.lean` in `atlas-lean` is Post's classical r.e. simple/immune set formalization prompt.

---

## 4. What Was NOT Covered

- `gh search code` was not re-run in this `<1h` check (already run in `watch-4` Gate 2 receipt `notes/novelty-gate2-watch-4.md`; covered here via `gh search repos` and local `ai-collections`/`formal` snapshot grep).
- OpenAlex and DBLP were not queried separately in this `<1h` pass (covered by Semantic Scholar `10/10` citations + Crossref + OpenCitations + arXiv + ECCC).
- Closed-access/unindexed proceedings, theses, and unpublished manuscripts remain outside observable coverage.

---

## 5. Gate 3 Verdict

**PASS (`2026-11-29T20:28:27Z`).** No prior settlement of `yamakami-2004-ph-immune-simple-oracle` (`cs/0407015` §7 Item 5) exists in the inspected literature or competing repos, and both `verify.py` (`Suites 1–5 PASS`) and `notes/indep_check_check-2.py` (`PASS`) passed cleanly on fresh re-run. Ready for `@coordinator` final review.
