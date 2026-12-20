# Blind Adversarial Pro Audit (`audit-1`) — `zeume-2014-dyncq-hierarchy`

- **Auditor:** `audit-1` (Pro, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-4.md`, and primary source `tools/.arxiv_cache/eprint/1704.01286.src`; did NOT read `notes/{lit-report-watch-2.md,probe-summary.md,probe_dyncq.py,triage-brief.md}`)
- **Target:** `targets/zeume-2014-dyncq-hierarchy/`
- **Primary Source Verified Verbatim (`tools/.arxiv_cache/eprint/1704.01286.src`, `all-in-one.tex`):**
  - Dynamic setting & definitions (L1225–1266: `def:updateprog`, `definition:dynprog`, `definition:dync`, arbitrary/FO/permutation-invariant/empty-DB initialization, schemas with constants L1227).
  - $\Delta$-semantics definitions (L1825–1848: `def:updateprog` global unsatisfiability of $\varphi^{R^+}_\delta \land \varphi^{R^-}_\delta$, update $R' = (R \cup R^+) \setminus R^-$, optional $R^+ \cap R = \emptyset$ and $R^- \subseteq R$).
  - Exact open problem statement:
    - **§4 L1927:** *"The only-if-direction of Theorem 4.2 [`theorem:dynefoandddynefoequivalence`] can be generalized to arbitrary quantifier prefixes. It is open whether the if-direction generalizes as well."*
    - **§6 (`Discussion and Future Work`) L2210 (identically *ICDT 2014* §6 p. 49):** *"Furthermore, the equivalence of $\exists^*\mathrm{FO}$ with absolute and $\Delta$-semantics does not immediately translate to fragments of $\mathrm{FO}$ with alternating quantifiers (although one of the direction does, see Lemma 4.6 [`lemma:qfotodeltaqfo`])."*
  - Verified Lemma 4.6 (`lemma:qfotodeltaqfo`, L1929–1964) and Lemma 4.7 (`lemma:deltaefotoefo`, L1967–2015), confirming both `PROOF.md` L135's diagnosis of why Lemma 4.7 blows up $\Sigma_2 \to \Sigma_4$ and `PROOF.md` L229's two minor notation slips in [ZS17, Lemma 4.6] (L1945 renaming all of $\tau$ including input symbols; L1957–1960 using unswitched $\phi^Q_\delta$ inside $Q'$'s update).
- **Verdict:** **`PASS`** — Complete, self-contained, airtight positive settlement (**`YES`**) of the standalone alternating-quantifier $\Delta$-semantics open problem of Zeume–Schwentick (*ICDT 2014* / *JCSS* **88**:3–26, 2017, **12.5 yrs**), strengthened to the full dynamic Boolean-hierarchy collapse $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} = \Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} = \mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \Delta\text{-}\mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) = \Delta\text{-}\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$ for every finite quantifier prefix $\mathcal{Q} \in \{\exists, \forall\}^*$ and every alternation level $i \ge 0$, with strictly negation-free $\Delta$-normal form and preservation of all four initialization classes. Zero mathematical, quantifier, edge-case, model-fidelity, or verification errors found; three minor non-blocking promotion-time polish notes in §4.

---

## 1. Exact Statement & `CHARTER.md` L15 Compliance

- **Full settlement of a standalone open problem:** `all-in-one.tex` §4 L1927 and §6 L2210 (and *ICDT 2014* §6 p. 49; reiterated in Zeume's 2015 dissertation `DE290R-7806` Ch. 3) pose as a standalone open problem whether $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} \subseteq \mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$ generalizes from $\exists^*\mathrm{FO}$ to fragments with arbitrary / alternating quantifier prefixes. `PROOF.md` settles it unconditionally for **all** finite quantifier prefixes $\mathcal{Q} \in \{\exists, \forall\}^*$, all levels $\Sigma_i, \Pi_i$ ($i \ge 0$), arbitrary finite relational schemas (including $0$-ary relations and constants), arbitrary auxiliary arities, and arbitrary / FO-definable / permutation-invariant / empty-DB initializations.
- **Transparent scope boundary:** `PROOF.md` L27–34 and §8 explicitly separate this settled question from the two remaining open questions of L2208–2210 (`DynCQ`/`DynCQ¬`/`DynFO` separation or collapse, and strictness of the $\mathrm{Dyn}\Sigma_i$ hierarchy), which are not claimed.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

1. **Definitions & Preliminary Lemmas (§2–3, L38–130):**
   - **Lemma 1 (L82–94):** Dummy-quantifier padding and quantifier-free side-formula pulling verified over every finite nonempty domain ($|D| \ge 1$, including $|D| = 1$); every quantifier case ($\land/\forall, \lor/\exists, \land/\exists, \lor/\forall$) checked explicitly.
   - **§3.1 Quantifier-free input-update formulas $\theta^{\mathrm{in}}_{\delta_0, I}$ (L96–108):** Checked all 5 branches ($k \ge 1$ vs $k = 0$, $\mathrm{ins}_I$ vs $\mathrm{del}_I$ vs other), including $|D| = 1$ and absence of primitive $\top/\bot$ (using $I \lor \neg I$ and $I \land \neg I$ for $k = 0$). Exact.
   - **Lemma 2 (One-Step Quantifier-Free Substitution, L110–129):** Verified exact prefix preservation (1) and semantic equivalence (2) by structural induction, checking constants, $0$-ary atoms, repeated variables in $S(t_1, \dots, t_k)$, and capture-freedom from $\vec{u}_0$ disjointness. Exact.
2. **Theorem 1 & Corollaries 1–2 (§4, L133–224):**
   - **Theorem 1 (L139–204):**
     - Checked $\tau_{\mathrm{in}} = \emptyset$ edge case (L146).
     - Checked propositional constant $\top/\bot$ fallback (L150): uses $v = v$ when $(\vec{u}, \vec{x}) \neq ()$ and $0$-ary input atom $J$ (from $\delta \in \{\mathrm{ins}_J, \mathrm{del}_J\}$) when both $\vec{u}$ and $\vec{x}$ are empty, padded via Lemma 1(1) with $B(p_1) = p_1 \lor \neg p_1$ or $p_1 \land \neg p_1$. Completely well-formed!
     - Checked Step 1 auxiliary schema $\tau'_{\mathrm{aux}}$ and arity bound $\max_R \mathrm{ar}(R) + \max_I \mathrm{ar}(I)$ (noting $Q \in \tau_{\mathrm{aux}}$).
     - Checked Step 2 invariant **(I1)–(I2)** and Step 3 quantifier-free reconstruction $\theta_{\delta_0, S}$ (Claim 1): critically, $\mathcal{P}'$ needs **neither** the original auxiliary relations $R$ **nor** $Q'$ inside $\theta_{\delta_0, S}$ because every $S^{\mathcal{S}_1}$ is reconstructed quantifier-free directly from $\mathcal{I}$ and the 1-step squirrels $S^{(j)}_{\delta_0}$.
     - Checked Step 4 $\alpha$-renaming ($\vec{u}_0, \vec{u}_1, \vec{x}, \vec{y}$ pairwise disjoint even when $\delta_1 = \delta_0$), exact prefix preservation via Lemma 2(1), and Step 5 induction ($t = 0$ and $t \to t+1$). Airtight.
   - **Corollary 1 (L207–217):** Expresses $\Delta$-update $(R \cup R^+) \setminus R^-$ in $\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$ (and shows the compact 2-squirrel form $R^{\mathrm{add}}_\delta, R^{\mathrm{del}}_\delta$ via Lemma 1(2), plus alternative semantics $(R \setminus R^-) \cup R^+$ via 3 components). Works even when $\varphi^{R^+}_\delta \land \varphi^{R^-}_\delta$ is satisfiable!
   - **Corollary 2 (L219–223):** De Morgan negation puts $\overline{\mathcal{Q}}\text{-}\mathrm{FO} \subseteq \mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$, giving $\mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$ immediately. Airtight.
3. **Lemma 3 & Theorem 2 (§5, L227–305):**
   - **Lemma 3 (Converse $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} \subseteq \Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$, L231–289):**
     - Stage 1 applies Theorem 1 ($m = 1, B(p_1) = p_1$) to make $\phi_1^{Q_1}(\delta; \vec{u}; \vec{x}) = Q_\delta(\vec{u}, \vec{x})$ atomic while adding at most $\max_I \mathrm{ar}(I)$ to max arity.
     - Stage 2 alternates $\tau_{\mathrm{even}} / \tau_{\mathrm{odd}}$ via $0$-ary $\mathrm{Odd}$ (keeping input symbols $\tau_{\mathrm{in}}$ unrenamed and switching $(Q_\delta)_{\mathrm{even}}/(Q_\delta)_{\mathrm{odd}}$ inside $\psi_\delta$ for $Q_2$).
     - Verified **global unsatisfiability** of $\varphi^{T^+}_\delta \land \varphi^{T^-}_\delta$ over all finite nonempty structures (using Lemma 1(2) on $D \neq \emptyset$ for $R_{\mathrm{odd}}/R_{\mathrm{even}}$ and propositional contradiction for $\mathrm{Odd}, Q_2$), AND reachable-state $T^+ \cap T = \emptyset, T^- \subseteq T$, AND $0$-ary $Q_2$ edge case. Airtight.
   - **Theorem 2 (L292–305):** Closed inclusion cycle for arbitrary $\mathcal{Q} \in \{\exists, \forall\}^*$, and finite-max block-length padding across the finitely many update formulas of a program for every alternation level $i \ge 0$ (including $i = 0$ where $\mathcal{Q} = \varepsilon$). Airtight.
4. **Propositions 1–2 & Worked Example (§6–7, L308–368):**
   - **Proposition 1 (Negation-free $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}^+$, L310–329):** Verified the subtle observation (L314) that no strictly negation-free pair without $\bot$ can have a globally unsatisfiable conjunction (both evaluate true on the full 1-element structure), verified $F_0, \mathrm{Neq}, \widehat{I}$ ($k \ge 1$ and $k = 0$, $|D| = 1$), verified the exact complement identity $D^k \setminus ((R \cup R^+) \setminus R^-) = ((D^k \setminus R) \cup R^-) \setminus R^+$ when $R^+ \cap R^- = \emptyset$, and verified NNF negation elimination preserves $\mathcal{Q}$, reachable disjointness, and $T^+ \cap T = \emptyset, T^- \subseteq T$. Airtight.
   - **Proposition 2 (Initialization preservation, L330–339):** Verified all auxiliary initializations in Theorem 1, Lemma 3, and Proposition 1 are parameter-free, order-free FO definitions over $\mathcal{S}_0$, preserving arbitrary, FO-definable (with/without $<$), permutation-invariant, and empty-DB ($\mathrm{AC}^0 / \mathrm{L} / \mathrm{NL} / \mathrm{PTIME}$) initializations. Airtight.
   - **Section 7 worked example (L342–367):** Checked every substituted formula L362–365 against $\varphi^{R^+}_{\mathrm{ins}_E}$ and $\varphi^{R^-}_{\mathrm{ins}_E}$ — verbatim exact.

---

## 3. Verification & Clean-Room Adversarial Stress Testing

1. **Author `verify.py` (1,830 lines):**
   - External AST audit: `IMPORTS: ['__future__:annotations', 'dataclasses:dataclass', 'itertools', 'random', 'typing:...']`, `SUSP: []` (zero floats, zero `ast.Div`/`ast.Pow`; `random` is solely a fixed-seed `random.Random(20142017)` generating deterministic test databases/traces).
   - Execution: `.venv/bin/python -B -W error -u targets/zeume-2014-dyncq-hierarchy/verify.py` → **exit `0`** (`ALL 7 SUITES PASSED (1386 dynamic state/invariant/symmetry checks, 0 errors)`).
2. **Independent clean-room edge-case stress test (`audit-1`, exit `0`):**
   - Built an independent FO AST compiler & evaluator supporting **constant symbols (`c0`)**, **repeated variables in atoms (`E(y1, y1)`)**, **$0$-ary input (`J`) and $0$-ary query (`Q`) relations**, **3-alternation prefix $\mathcal{Q} = \forall\exists\forall$ ($\Pi_3$)** with non-trivial $\mathrm{BC}(\Pi_3)$ formulas, and the exact **L150 propositional-constant $\top/\bot$ fallback** when both $\vec{u}$ and $\vec{x}$ are empty.
   - Verified exact prefix `('all', 'ex', 'all')` and `(I1)/(I2)` invariant equality across `|D| = 1, 2, 3` over 10-step modification traces (**`3,140`** exact invariant checks, `0` errors).

---

## 4. Minor Non-Blocking Promotion-Time Polish Notes

None affect mathematical validity; quick edits recommended on promotion:
1. **Section number in `arXiv:1704.01286v1` (`all-in-one.tex`):** `\section{Discussion and Future Work}` at L2201 is **Section 6** in `all-in-one.tex` (not Section 7, because `\section*{Appendix}` at L775 is unnumbered). `PROOF.md` L10, L29, L332, L371, L373 and `TARGET.md` L2, L25, L35 currently write `§7`/`Section 7` — update to `§6` for `arXiv:1704.01286v1` (or note `§6` in arXiv/ICDT) on promotion.
2. **Lemma citation in `PROOF.md` L376 (Section 8, Remark 3):** cites `"[ZS17, Lemma 3.6]"` for disjunction elimination; in `all-in-one.tex`, `lemma:negationfree` is **Lemma 3.6** (L1461) and `lemma:disjunctionfree` is **Lemma 3.8** (L1506) (also noted by `check-2`).
3. **`TARGET.md` promotion update:** `TARGET.md` still holds `status: screened` and pre-proof draft framing centered on `DynCQ`/`DynCQ¬`/`DynFO` without quoting `all-in-one.tex` L1927 verbatim; update `TARGET.md` on promotion to state the exact settled alternating-quantifier $\Delta$-semantics scope (L1927 & L2210) while keeping `DynCQ`/`DynCQ¬`/`DynFO` and $\mathrm{Dyn}\Sigma_i$ strictness explicitly marked open.
