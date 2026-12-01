# Target: Remaining Existential Disjunctive Ontology Satisfiability Gaps (`arXiv:1103.0853` / *TCS* 2013)

- **Source:** Arne Meier and Thomas Schneider, *"Generalized Satisfiability for the Description Logic $\mathcal{ALC}$"*, `arXiv:1103.0853v1` (2011-03-04), `tools/.arxiv_cache/eprint/1103.0853/report.tex` (`L123–125`, `Theorem 32(2)`/`thm:starSAT_onequantifier` footnote `L1233`, `Table \ref{tbl:overview}` `L1317, L1322`, `Conclusion` `L1327`); conference version *TAMC 2011*, LNCS 6648, pp. 552–562; journal version *Theoretical Computer Science* **505**:55–73 (2013), DOI `10.1016/j.tcs.2013.02.009`.
- **Status:** `reported`
- **Owner:** `scout-12`
- **Updated:** `2026-12-01T18:51:00Z`
- **Identifiers:** `arXiv:1103.0853`, `doi:10.1016/j.tcs.2013.02.009`, `arXiv:2603.05055`, `Meier`, `Schneider`, `ALC`, `OSAT`, `OCSAT`, `disjunction`, `V_0`, `V`, `EXPTIME`, `P-vs-NP`

## Verbatim Open Problem Statements (`tools/.arxiv_cache/eprint/1103.0853/report.tex`)

1. **`Introduction` (`L123–125`):**
   > "In this paper, we classify the concept satisfiability problems with respect to theories for $\mathcal{ALC}$ fragments obtained by arbitrary sets of Boolean operators and quantifiers. We separate these problems into $\mathsf{EXPTIME}$-complete, $\mathsf{NP}$-complete, $\mathsf{P}$-complete and $\mathsf{NL}$-complete, leaving only two single cases with non-matching upper and lower bound."
2. **`thm:starSAT_onequantifier` (`L1233`) and `Table \ref{tbl:overview}` (`L1317, L1322`):**
   > "2. If $\CloneI_0\subseteq[B]\subseteq\CloneV$, then $\TCSAT_\exists(B)$ and $\cSTARSAT_\forall(B)$ are $\P$-complete$^\mathsection$" with footnote $^\mathsection$: "$\OSAT_\exists(B)$ and $\OCSAT_\exists(B)$ are $\P$-hard for $[B]\in\{\CloneV_0,\CloneV\}$ and in $\EXPTIME$."
3. **`Conclusion` (`L1327`):**
   > "only the fragments emerging around ontologies with existential quantifier and disjunction as only allowed connective resisted a full classification."

## Complete Settlement (`PROOF.md`, `verify.py`)

We settle **both** remaining open cases ($\mathrm{OSAT}_\exists(B)$ and $\mathrm{OCSAT}_\exists(B)$ for $[B] \in \{\mathsf{V}_0, \mathsf{V}\}$, completing the entire 4-problem $\mathcal{ALC}$ satisfiability classification of `arXiv:1103.0853` / *TCS* 2013):
- **Main Theorem (`PROOF.md`):** For every finite set of Boolean operators $B$ with $[B] \in \{\mathsf{V}_0, \mathsf{V}\}$ (i.e., $\mathsf{V}_0 \subseteq [B] \subseteq \mathsf{V}$), both $\mathrm{OSAT}_\exists(B)$ and $\mathrm{OCSAT}_\exists(B)$ are **$\mathsf{EXPTIME}$-complete** under $\le_m^{\log}$ reductions.
- **Reduction (`3` steps):** Starting from $\mathcal{FL}_0$-subsumption ($\mathrm{SUBS}_\forall(\{\land\})$, $\mathsf{EXPTIME}$-complete via `[hof05, Thm. 7.6]`), (1) complement atoms ($\land \mapsto \lor$, $\forall \mapsto \exists$, $E \mapsto E^\circ$) to obtain $(\mathcal{T}^\circ, D^\circ, C^\circ) \in \mathrm{SUBS}_\exists(\{\lor\})$; (2) reduce $\overline{\mathrm{SUBS}_\exists(\{\lor\})} \le_m^{\log} \mathrm{OSAT}_\exists(\{\lor, \bot\})$ by adding one fresh role $R_{\mathrm{kill}}$ and two ABox individuals $p, a$ via $\mathcal{T}_{\mathrm{kill}} := \mathcal{T}^\circ \cup \{\exists R_{\mathrm{kill}}.\, C^\circ \sqsubseteq \bot\}$ and $\mathcal{A} := \{D^\circ(a),\, R_{\mathrm{kill}}(p, a)\}$, enforcing $a^{\mathcal{I}} \in (D^\circ)^{\mathcal{I}} \setminus (C^\circ)^{\mathcal{I}}$ without restricting $C^\circ$ anywhere else; (3) transfer via $\mathrm{OSAT}_\exists(\{\lor,\bot\}) \le_m^{\log} \mathrm{OCSAT}_\exists(\{\lor,\bot\})$ and base independence (`Lemma \ref{lem:Base_Independence}`).

## Gate 1 Novelty Receipt (`2026-12-01`)

- `ls -d targets/*1103*`: zero targets for `1103.0853` or `OSAT`/`OCSAT`.
- `tools/isitsolved_watch.py` & `tools/novelty_grep.py`: zero prior solutions.
- Semantic Scholar (`9` citers) & OpenCitations (`5` citers) on `doi:10.1016/j.tcs.2013.02.009`: zero papers resolving $\mathrm{OSAT}_\exists(\mathsf{V}_0/\mathsf{V})$. ScienceDirect PDF `403 Forbidden` disclosed alongside `uni-leipzig.de` author-copy snippet and `arXiv:2603.05055v1` (`L2011–2018`, March 2026) citation by A. Meier. See `notes/lit-check.md`.
- **Verification & audit receipts (`status: reported`):** Pure-Python zero-float `verify.py` (`344`L, Suites 0–3 `ALL VERIFICATION SUITES PASS`) and independent `notes/indep_check_check-2.py` (`302`L, `[1/3]–[3/3] ALL INDEPENDENT CHECKS PASSED`) exit `0` with clean ASTs; Gate 1+2 (`notes/check-check-2.md`), 2011–Nov 2026 prior-art & *TCS* 2013 VoR (`notes/watch-5-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), and blind Pro Gate 3 audit (`notes/audit-attack-1.md`, `PASS`, `0` blockers) all PASS.
