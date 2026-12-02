# Target: Strict Separations for $\mathrm{BH}(\mathrm{CFL})$ (`arXiv:1303.1717`, Open Problem 5, Second Sentence)

- **Source:** Tomoyuki Yamakami, *"Oracle Pushdown Automata, Nondeterministic Reducibilities, and the CFL Hierarchy over the Family of Context-Free Languages"*, `arXiv:1303.1717v2` [cs.FL / cs.CC] (`tools/.arxiv_cache/eprint/1303.1717/WEB-posting-CFL-hierarchy-II-2015.tex`, Section 3.1 `L631–635`, Section 3.2 `L916–987`, Section 4.1 `L1324–1390`, Section 7 Open Problem 5 `L1967–1968`); extended abstract in *Proc. SOFSEM 2014*, LNCS vol. 8327, pp. 514–525, `doi:10.1007/978-3-319-04298-5_45`.
- **Status:** `reported`
- **Owner:** `scout-10`
- **Updated:** `2026-12-02T08:42:00Z`
- **Identifiers:** `arXiv:1303.1717`, `doi:10.1007/978-3-319-04298-5_45`, `Yamakami`, `BHCFL`, `CFL`, `Sigma_2^CFL`, `Pi_2^CFL`, `CFL(omega)`, `Parikh`

## Verbatim Open Problem Statement (`WEB-posting-CFL-hierarchy-II-2015.tex`, `L1967–1968`)

> \item \emph{Separation of the Boolean CFL hierarchy.}
> Concerning the Boolean hierarchy over $\sigmacfl{k}$, for $k\geq2$, is it true that $\sigmacfl{k,e}=\sigmacfl{k,e+1}$ implies $\sigmacfl{k+1}=\sigmacfl{k+2}$? Is it true that $\bhcfl \neq \sigmacfl{2}\cap\picfl{2}$, $\cfl(\omega)\neq \bhcfl$, and $\bhcfl\neq\cfl_{m}^{\bhcfl}$?

## Relevant Definitions from `WEB-posting-CFL-hierarchy-II-2015.tex`

- **Boolean hierarchy over $\mathrm{CFL}$ (`L916–917`, `L1334`):** $\mathrm{CFL}_1 = \mathrm{CFL}$, $\mathrm{CFL}_{2k} = \mathrm{CFL}_{2k-1} \wedge \mathrm{coCFL}$, $\mathrm{CFL}_{2k+1} = \mathrm{CFL}_{2k} \vee \mathrm{CFL}$, and $\mathrm{BH}(\mathrm{CFL}) = \bigcup_{k \ge 1} \mathrm{CFL}_k$ (with same-alphabet Boolean operations per `L515`). By `Proposition BHCFL-in-second-level` (`L1327`), $\mathrm{BH}(\mathrm{CFL}) \subseteq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$; and $\mathrm{BH}(\mathrm{CFL}) \subseteq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$ trivially.
- **Second level characterization (`Proposition \ref{first-level-equal}`, `L920`):** $\Sigma_2^{\mathrm{CFL}} = \mathrm{CFL}_T^{\mathrm{CFL}} = \mathrm{CFL}_m^{\mathrm{CFL}_2} = \mathrm{NFA}_m^{\mathrm{CFL}_2}$, with $\Pi_2^{\mathrm{CFL}} = \mathrm{co}\text{-}\Sigma_2^{\mathrm{CFL}}$.
- **$k$-conjunctive closure (`L649`, `L1362–1365`):** $\mathrm{CFL}(1) = \mathrm{CFL}$, $\mathrm{CFL}(k+1) = \mathrm{CFL}(k) \wedge \mathrm{CFL}$, $\mathrm{CFL}(\omega) = \bigcup_{k \ge 1} \mathrm{CFL}(k) \subseteq \mathrm{BH}(\mathrm{CFL})$.

## Scope & Resolution Summary (`PROOF.md` + `verify.py`)

We settle the **entire second sentence** of Open Problem 5 (`L1968`) in the **affirmative** (`YES` to all three inequalities), while explicitly keeping the first sentence ($\Sigma_{k,e}^{\mathrm{CFL}} = \Sigma_{k,e+1}^{\mathrm{CFL}} \implies \Sigma_{k+1}^{\mathrm{CFL}} = \Sigma_{k+2}^{\mathrm{CFL}}$ for $k \ge 2$) **out of scope / open**:
1. **$\mathrm{BH}(\mathrm{CFL}) \subsetneq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$:** We prove constructively that $Sq := \{0^n 1^{n^2} \mid n \ge 1\}$ satisfies both $Sq \in \Sigma_2^{\mathrm{CFL}}$ (via an explicit corrected `Example ex:CFL(k)` reduction in $\mathrm{CFL}_m^{\mathrm{CFL}}$) and $\overline{Sq} \in \mathrm{CFL}_m^{\mathrm{CFL}_2} = \Sigma_2^{\mathrm{CFL}}$ (via explicit $m$-reduction NPDA $N$ and `B_1, \overline{B_2} \in \mathrm{CFL}$`), hence $Sq \in \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$; whereas by Parikh's Theorem and Boolean closure of semilinear sets, every language $L \subseteq \{0,1\}^*$ in $\mathrm{BH}(\mathrm{CFL})$ has semilinear Parikh image on $0^* 1^*$, so $Sq \notin \mathrm{BH}(\mathrm{CFL})$.
2. **$\mathrm{BH}(\mathrm{CFL}) \subsetneq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$ (`= \mathrm{CFL}_{btt}^{\mathrm{CFL}}`):** Witnessed both by $Sq \in \mathrm{CFL}_m^{\mathrm{CFL}} \setminus \mathrm{BH}(\mathrm{CFL})$ and by the unary language $Comp := \{0^n \mid n \text{ composite}\} \in \mathrm{CFL}_m^{\mathrm{CFL}}$ (since every unary language in $\mathrm{BH}(\mathrm{CFL})$ is a finite Boolean combination of unary CFLs, hence regular by Parikh's theorem).
3. **$\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})$:** Already proved by Wotschke (1978), explicitly cited in `1303.1717 L1362` (and cleanly witnessed by $Dup_2 = \{xx \mid x \in \{0,1\}^*\} \in \mathrm{coCFL} \subseteq \mathrm{BH}(\mathrm{CFL}) \setminus \mathrm{CFL}(\omega)$).

## Gate 1 Novelty Receipt (`2026-12-01`)

See [`notes/lit-check.md`](notes/lit-check.md).

## Verification & Audit Receipts

- **Resolution (`PROOF.md`):** Unconditionally settles the entire second sentence of Open Problem 5 (`arXiv:1303.1717v2`, `WEB-posting-CFL-hierarchy-II-2015.tex` `L1968`): $\mathrm{BH}(\mathrm{CFL}) \subsetneq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$ (witnessed by $Sq = \{0^n 1^{n^2} \mid n \ge 1\}$ via explicit NPDA reductions and Parikh/Ginsburg–Spanier semilinearity) and $\mathrm{BH}(\mathrm{CFL}) \subsetneq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})} (= \mathrm{CFL}_{btt}^{\mathrm{CFL}})$ (witnessed by $Sq$ and unary $Comp = \{0^n \mid n \ge 4 \text{ composite}\}$), while explicitly crediting Wotschke (1978, cited at `L1362`) for $\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})$ (cleanly witnessed by $Dup_2 \in \mathrm{coCFL} \setminus \mathrm{CFL}(\omega)$). Open Problem 5 Sentence 1 ($\Sigma_{k,e}^{\mathrm{CFL}} = \Sigma_{k,e+1}^{\mathrm{CFL}} \implies \Sigma_{k+1}^{\mathrm{CFL}} = \Sigma_{k+2}^{\mathrm{CFL}}$ for $k \ge 2$) remains out of scope / open.
- **Verification scripts:**
  - `.venv/bin/python -u targets/yamakami-1303.1717-bhcfl-separations/verify.py` (`887` lines) -> `exit 0`, Suites `0–3` (`ALL VERIFICATION SUITES PASS`).
  - `.venv/bin/python -u targets/yamakami-1303.1717-bhcfl-separations/notes/indep_check_check-2.py` -> `exit 0` (`[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED.`).
- **Audits:**
  - Prior-art audit (`notes/watch-1-prior-art.md`): `PASS` (`arXiv:1303.1717v2` inspected verbatim, paywalled Springer *SOFSEM 2014* LNCS **8327** VoR PDF disclosed).
  - Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), verification (`notes/check-check-1.md`, `notes/check-check-2.md`, `notes/check-check-3.md`), and blind Pro Gate 3 Pass-2 audit (`notes/audit-attack-2.md`, `PASS`, `0` blockers) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
