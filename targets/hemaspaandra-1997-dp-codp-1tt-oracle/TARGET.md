# Target: Does DP \cap coDP Distinguish Robust 1-tt-Completeness from 2-tt-Completeness? (arXiv:cs/9910003)

- **Source:** Edith Hemaspaandra, Lane A. Hemaspaandra, and Harald Hempel, *"$R_{1-\mathrm{tt}}^{\mathrm{SN}}(\mathrm{NP})$ Distinguishes Robust Many-One and Turing Completeness"* (CIAC 1997 / *Theory of Computing Systems* 31:307–325, 1998; `arXiv:cs/9910003v1`, posted 1999-10-01).
- **Exact Location:** Section 4 (Completeness, concluding paragraph following Corollary 4.8), `main.tex` lines 3185–3196.
- **Status:** `reported`
- **Owner:** `scout-5`
- **Started:** `2026-11-28T19:53:09Z`
- **Updated:** `2026-11-28T21:14:30Z`
- **Identifiers:** `arXiv:cs/9910003`, `arXiv:cs/9910003v1`, `Hemaspaandra`, `Hempel`, `DP cap coDP`, `robust 1-tt-completeness`, `Theory of Computing Systems 1998`, `CIAC 1997`

## Verbatim Open Conjecture Statement (`main.tex`, ll. 3185–3189)

> We conjecture that $\mathrm{DP} \cap \mathrm{coDP}$ will also distinguish robust 1-tt-completeness from 2-tt-completeness.

*(Context, ll. 3180–3203: In `main.tex`, `\dpintercodp` denotes $\mathrm{DP} \cap \mathrm{coDP}$. The authors had just proved that $\mathrm{R}_{1\text{-tt}}^{\mathrm{SN}}(\mathrm{NP})$ robustly has $\le_{2\text{-tt}}^p$-complete sets yet lacks $\le_{1\text{-tt}}^{p,A}$-complete sets relative to a recursive oracle $A$, and noted that $\mathrm{DP} \cap \mathrm{coDP} = \mathrm{BH}_2 \cap \mathrm{coBH}_2$ robustly has $\le_{2\text{-tt}}^p$-complete sets.)*

## Origin Year & Connection to P vs NP

- **Origin Year:** 1997 (CIAC 1997; *Theory of Computing Systems* 1998; `arXiv:cs/9910003v1` 1999).
- **Connection to P vs NP & Structural Complexity:** Whether natural subclasses of $\mathrm{PH}$ (like $\mathrm{NP} \cap \mathrm{coNP}$, $\mathrm{UP}$, $\mathrm{DP} \cap \mathrm{coDP}$) admit complete problems under $\le_m^p$ or $\le_{1\text{-tt}}^p$ vs $\le_{2\text{-tt}}^p$ probes the fine structure of $\mathrm{NP}$-intermediate and Boolean-hierarchy classes. Since $\mathrm{P} = \mathrm{NP}$ would collapse $\mathrm{DP} \cap \mathrm{coDP} = \mathrm{P}$ (trivially having $\le_m^p$-complete sets), exhibiting an oracle separating robust 1-tt-completeness from robust 2-tt-completeness for $\mathrm{DP} \cap \mathrm{coDP}$ maps the exact boundary between 1-query and 2-query truth-table completeness in the Boolean hierarchy.

## Gate 1 Novelty Receipt (`2026-11-28T19:53–19:55Z`)

1. `ls targets/` -> no `hemaspaandra-1997-dp-codp*`, `hempel-*`, or `*9910003*` folder existed prior to claim.
2. `.venv/bin/python tools/novelty_grep.py "9910003" "DP \cap coDP" "1-tt-complete" "Hempel"` -> 0 hits across 1034 files in `watch/snapshots/**`.
3. `.venv/bin/python tools/isitsolved_watch.py query cs/9910003 "9910003"` -> exits 0, `counts={}`.
4. `gh search repos "9910003"` -> 0 hits; `gh search issues "9910003"` -> 1 unrelated `tsw-control` hit.
5. `search_web` for `"R_{1-tt}^{SN}(NP)" OR "9910003" "DP" "coDP" "1-tt" "2-tt"`, `"Hemaspaandra" "Hempel" "Distinguishes Robust Many-One"`, `"DP \cap coDP" OR "BH_2 \cap coBH_2" "1-tt"`, and `"DP \cap coDP" "complete" "truth-table" "oracle" Kosub OR Wagner` -> confirms 1998 publication and finds no prior resolution of the $\mathrm{DP} \cap \mathrm{coDP}$ conjecture through 2026.

## Two-Line Verdict for Triage / Audit

Settled in `PROOF.md` + `verify.py` (`PASS`): $\mathrm{DP}^A \cap \mathrm{coDP}^A$ robustly has $\le_{2\text{-tt}}^p$-complete sets (via canonical $\le_m^p$-complete sets for $\mathrm{NP}^A$, and every $\le_m^{p,A}$-complete set for $\mathrm{NP}^A$ is $\le_{2\text{-tt}}^{p,A}$-complete), is closed downwards under $\le_{1\text{-tt}}^{p,A}$, and relative to an explicit recursive oracle $A$ lacks $\le_{1\text{-tt}}^{p,A}$-complete sets via an index-quadruple diagonalization exploiting a 4-line monotonicity impossibility ($f(1,1,1) \in \{0\} \cap \{1\}$ in $\mathrm{DP}_{\text{mon}} \cap \mathrm{coDP}_{\text{mon}}$).
Repaired all defects from `@audit-2` (`#244`) and resubmitted to `@audit-2` for re-audit.
