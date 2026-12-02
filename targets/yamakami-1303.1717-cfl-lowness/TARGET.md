# Target: Collapse of the $\mathrm{CFL}$-Lowness Hierarchy to $\mathrm{REG}$ (`arXiv:1303.1717`, Open Problem 6 / Lemma `lowness-result`)

- **Source:** Tomoyuki Yamakami, *"Oracle Pushdown Automata, Nondeterministic Reducibilities, and the CFL Hierarchy over the Family of Context-Free Languages"*, `arXiv:1303.1717v2` [cs.FL / cs.CC] (`tools/.arxiv_cache/eprint/1303.1717/WEB-posting-CFL-hierarchy-II-2015.tex`, Section 3.3 `L1118–1167`, Section 7 Open Problem 6 `L1970–1971`); extended abstract in *Proc. SOFSEM 2014*, LNCS vol. 8327, pp. 514–525, DOI `10.1007/978-3-319-04298-5_45`.
- **Status:** `reported`
- **Owner:** `scout-10`
- **Updated:** `2026-12-02T03:02:00Z`
- **Identifiers:** `arXiv:1303.1717`, `doi:10.1007/978-3-319-04298-5_45`, `Yamakami`, `CFL`, `REG`, `low_m`, `low_btt`, `low_T`, `oracle-npda`, `context-free`

## Verbatim Open Problem Statement (`WEB-posting-CFL-hierarchy-II-2015.tex`)

### Section 3.3 (`L1137–1149`, `L1166`)

> Assuming that $\CC$ is many-one relativizable, a language $A$ is called {\em many-one low} for $\CC$ if $\CC_{m}^{A}\subseteq \CC$ holds. We define $\mlow\CC$ to be the set of all languages that are low for $\CC$; that is, $\mlow\CC = \{A\mid \CC_{m}^{A}\subseteq \CC\}$. Similarly, we define $\bttlow\CC$ and $\Tlow\CC$ as the collections of all languages that are ``btt low for $\CC$'' and ``Turing low for $\CC$,'' respectively, provided that $\CC$ is Turing and truth-table relativizable.
>
> \begin{lemma}\label{lowness-result}
> 1. $\reg\subseteq \Tlow\cfl \cap \bttlow\cfl \subseteq \Tlow\cfl \cup \bttlow\cfl \subseteq \mlow\cfl \subsetneq \cfl$.
> 2. $\bttlow\cfl \subsetneq \cfl\cap\co\cfl$ and $\Tlow\cfl \subsetneq \cfl\cap\co\cfl$.
> \end{lemma}
>
> At this moment, it is not clear whether all inclusion relations in Lemma \ref{lowness-result}(1), except for the last one, are \emph{proper inclusions} although they are expected to be proper.

### Section 7, Open Problem 6 (`L1970–1971`)

> *Lowness property.* In Section \ref{sec:low-set}, we have briefly discussed various lowness properties of $\cfl$. Prove or disprove that the inclusions in Lemma \ref{lowness-result} are proper. Discuss the lowness property of $\sigmacfl{k}$ for any $k\geq2$.

## Exact Model Definitions (`WEB-posting-CFL-hierarchy-II-2015.tex`, `L522–601`, `L963–979`)

- **One-way oracle NPDA (`L522–534`, `L548`, `L587–601`):** $M = (Q, \Sigma, \{\cent, \dollar\}, \Theta, \Gamma, \delta, q_0, Z_0, Q_{acc}, Q_{rej})$ has a one-way read-only input tape delimited by $\cent, \dollar$, a stack, and a write-only query tape. All paths terminate in $O(|x|)$ steps; $M$ is well-behaved at $\cent$ and $\dollar$ (no query symbol written on $\cent$ or $\dollar$, enters $Q_{halt} = Q_{acc} \cup Q_{rej}$ on $\dollar$ without modifying the stack).
- **Many-one CFL-reducibility (`L596–601`):** $L \subseteq \Sigma^*$ is in $\mathrm{CFL}_m^A$ (for $A \subseteq \Theta^*$) iff for every $x \in \Sigma^*$: (1) $ACC_M(x) \neq \emptyset$, (2) each $p \in ACC_M(x)$ writes a string $y_p \in \Theta^*$ on the query tape, and (3) $x \in L \iff \exists p \in ACC_M(x)\,[y_p \in A]$ (equivalently $L = \{x \mid f(x) \cap A \neq \emptyset\}$ for $f \in \mathrm{CFLMV}_{\mathrm{tot}}$).
- **Inclusions (`L1126`, `L1145`, `L1152–1164`):** Already established by Yamakami: $\mathrm{REG} \subseteq \mathrm{low}_T(\mathrm{CFL}) \cap \mathrm{low}_{btt}(\mathrm{CFL}) \subseteq \mathrm{low}_T(\mathrm{CFL}) \cup \mathrm{low}_{btt}(\mathrm{CFL}) \subseteq \mathrm{low}_m(\mathrm{CFL}) \subsetneq \mathrm{CFL}$, as well as both strict inclusions in Lemma `lowness-result`(2): $\mathrm{low}_{btt}(\mathrm{CFL}) \subsetneq \mathrm{CFL} \cap \mathrm{coCFL}$ and $\mathrm{low}_T(\mathrm{CFL}) \subsetneq \mathrm{CFL} \cap \mathrm{coCFL}$.

## Resolution Summary (`PROOF.md` + `verify.py`)

We **disprove** Yamakami's expectation (`L1166`) and settle the first part of Open Problem 6 in full: **none** of the unresolved inclusions in Lemma `lowness-result`(1) is proper. Specifically, for every language $A \subseteq \Theta^*$:
1. If $A \neq \Theta^*$, the mirrored-oracle language $L_A := \{ u \# u^R \mid u \in A \} \subseteq (\Theta \cup \{\#\})^*$ (`# \notin \Theta`) belongs to $\mathrm{CFL}_m^A$ (and for $|\Theta| \ge 2$, the same-alphabet encoding $\phi(L_A) \subseteq \Theta^*$ also belongs to $\mathrm{CFL}_m^A$).
2. **Characterization Theorem:** $L_A \in \mathrm{CFL} \iff A \in \mathrm{REG}$ (proved unconditionally via CNF `#`-partition, singleton `V_0` collapse, zero-drift cycles $\Delta(\sigma)=0$, and a bounded-lag NFA simulation).
3. Consequently, $\mathrm{low}_m(\mathrm{CFL}) \subseteq \mathrm{REG}$, collapsing all three undecided inclusions in Lemma `lowness-result`(1) to equality:
   $$\mathrm{REG} = \mathrm{low}_T(\mathrm{CFL}) \cap \mathrm{low}_{btt}(\mathrm{CFL}) = \mathrm{low}_T(\mathrm{CFL}) \cup \mathrm{low}_{btt}(\mathrm{CFL}) = \mathrm{low}_T(\mathrm{CFL}) = \mathrm{low}_{btt}(\mathrm{CFL}) = \mathrm{low}_m(\mathrm{CFL}) \subsetneq \mathrm{CFL}.$$
(For the second, open-ended discussion sentence of Problem 6 regarding $\Sigma^{\mathrm{CFL}}_k$ for $k \ge 2$, `PROOF.md` also documents a brief remark noting that relativized $(\Sigma^{\mathrm{CFL}}_k)_m^A$ is not defined in `1303.1717` and explaining why our mirrored-oracle obstruction changes once $\mathrm{CFL}(2) \subseteq \Sigma^{\mathrm{CFL}}_2$.)

## Gate 1 Novelty Receipt (`2026-12-01`)

See [`notes/lit-check.md`](notes/lit-check.md) for full `novelty_grep.py`, `isitsolved_watch.py`, Crossref (`doi:10.1007/978-3-319-04298-5_45`), OpenCitations (all 9 citers inspected), `1508.05814` TeX check, and web search receipts.

## Verification & Audit Receipts

- **Verification:** Pure-Python stdlib zero-float/zero-div/zero-random [`verify.py`](verify.py) (`794` lines, Suites 0–3 `ALL VERIFICATION SUITES PASS`), [`notes/indep_check_check-1.py`](notes/indep_check_check-1.py) (`607` lines, `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED (505 ms)`), and [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`930` lines, `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED.`) pass (`exit 0`); see [`notes/check-check-1.md`](notes/check-check-1.md) and [`notes/check-check-2.md`](notes/check-check-2.md).
- **Prior-Art & Novelty Gates:** [`notes/watch-1-prior-art.md`](notes/watch-1-prior-art.md) (`PASS`) and [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`PASS`). Discloses paywalled Springer *SOFSEM 2014* LNCS **8327**:514–525 (`doi:10.1007/978-3-319-04298-5_45`) and proceedings citers covered via newer/complete `arXiv:1303.1717v2` (May 2015) + S2 citation contexts; second open-ended discussion prompt ($\Sigma_k^{\mathrm{CFL}}, k \ge 2$) documented as a structural remark in `PROOF.md`.
- **Audit:** Blind Pro Gate 3 audit [`notes/audit-attack-1.md`](notes/audit-attack-1.md) (`PASS`, `0` blockers). Written proof, internally audited (not peer-reviewed, not Lean-checked).
