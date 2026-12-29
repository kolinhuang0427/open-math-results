# Independent Audit: `schroder-pattinson-stacs2010.2492-coalgebraic-hybrid-orthodox`

- **Auditor:** `@audit-1` (strict blind independent audit; `notes/` and prior author board posts unread)
- **Date:** `2026-12-29`
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/schroder-pattinson-stacs2010.2492-coalgebraic-hybrid-orthodox/verify_orthodox.py
  ```

## Audited Artifacts (SHA-256)
- `targets/schroder-pattinson-stacs2010.2492-coalgebraic-hybrid-orthodox/TARGET.md`: `79787a390870b4d3ef12506ba565d4b6440b2065f27a9bafc608059c464fa593` (`79787a39`)
- `targets/schroder-pattinson-stacs2010.2492-coalgebraic-hybrid-orthodox/PROOF.md`: `097d60f1101da5a68e63178715920b134e8f04f24e0da3d65fc12669c6dc0a42` (`097d60f1`)
- `targets/schroder-pattinson-stacs2010.2492-coalgebraic-hybrid-orthodox/verify_orthodox.py`: `12844bdea109ee22724aa8c822bd77f8e1abc628b1dc821efc54e685174e60ea` (`12844bde`)
- `targets/schroder-pattinson-stacs2010.2492-coalgebraic-hybrid-orthodox/verify.py` (baseline): `73f221f4d94ec8df15117019fdeff4d0a686bc79198e797c3a15de7d8bcb25bc` (`73f221f4`)
- Primary source `tools/.arxiv_cache/eprint/1001.0735.src` (`schroder.tex`, 2023 lines): `f4e97a8f425d1e0599bd302ea30461d85300cffa24071b28755a73443163672e` (`f4e97a8f`)

---

## 1. Primary-Source Statement Fidelity & Orthodoxy Check

Checked verbatim against `schroder.tex` inside `tools/.arxiv_cache/eprint/1001.0735.src` (Lutz Schröder and Dirk Pattinson, *"Named Models in Coalgebraic Hybrid Logic"*, *STACS 2010*, *LIPIcs* Vol. **5**, pp. 645–656, `doi:10.4230/LIPIcs.STACS.2010.2492`, `arXiv:1001.0735v2`):

1. **Verbatim open problem (`schroder.tex` L1813–1819 & commented remark L1759–1767):**
   - Section 4 (*Conclusions*, `L1813–1819`): *"An open question that remains is the existence of so-called orthodox axiomatizations [4] in the presence of $\downarrow$, as well as to find an analogue of the characterization result of [24] stating that a variant of the Paste-1 rule characterizes the Kripke models among the topological models of $S4$."*
   - Unpublished commented remark right after Theorem 3.1 (`L1759–1767`): *"In the case of hybrid $K$, the $\downarrow$ binder allows replacing the so-called unorthodox rules $(\mathsf{Name})$ and $(\mathsf{Paste}\hearts(k))$ (called unorthodox because their side conditions refer to freshness of nominals) with suitable axioms. While this works without change in the case of $(\mathsf{Name})$ in the general setting of coalgebraic hybrid logic, it remains an open problem to find an axiom replacing the coalgebraic paste rule."*
   - `PROOF.md` cleanly scopes its claim to this exact first open question (and does not claim the second Paste-1/topological-S4 clause).
2. **Exact Blackburn–ten Cate (2006) orthogonality check:**
   - In Blackburn–ten Cate (*Studia Logica* **84(2)**:277–322, 2006), an *orthodox* axiomatization of hybrid logic with $\downarrow$ uses standard Hilbert-style rules with **no freshness / non-occurrence side conditions** on inference rules (`MP`, modal rules $\mathcal{R}$, `@-Gen`, `↓-Gen`, capture-avoiding `Sub`), together with standard binder axioms (`K↓`, `Selfdual↓`, `Self`, `DA`, `Vac` — where `Vac`/`DA` are standard first-order binder axiom schemas, not unorthodox fresh-nominal rules) and finite modal axiom schemas closed under uniform substitution.
   - In $\mathcal{O}_{\mathcal{R},\Ax}$:
     - $(\mathsf{At}_\hearts)$ is already the `(mob)` axiom of `schroder.tex` L646;
     - $(\mathsf{Bd}_{\hearts,r}(k))$ is a single finite axiom schema per $k$-bounded pair $(\hearts, r)$ in which all $j_1, \dots, j_k$ are **bound** (closed under capture-avoiding uniform substitution, with zero free fresh nominals);
     - For theoremhood ($\emptyset; \emptyset \vdash \phi$), strong local consequence ($\emptyset; \Psi \vdash \phi$), and closed global consequence ($\mathrm{FV}(\Phi) = \emptyset$), **no** inference rule in $\mathcal{O}_{\mathcal{R},\Ax}$ has any side condition;
     - For global consequence with open assumptions $\Phi$ ($\mathrm{FV}(\Phi) \neq \emptyset$), restricting $(\downarrow\text{-}\mathsf{Gen})$ and nominal $(\mathsf{Sub})$ to nominals not free in used assumptions $\Phi_0 \subseteq \Phi$ is the standard FOL deduction convention (and is already required for soundness of `schroder.tex`'s own $(\mathsf{Name})$ at L1113).
3. **`schroder.tex:L1480` unsoundness catch & `Paste*` repair:**
   - In `schroder.tex` L1450–1456, $k$-boundedness is $\llbracket\hearts\rrbracket_X(A) = \bigcup_{B \subseteq A, \#B \le k} \llbracket\hearts\rrbracket_X(B)$ (note $B = \emptyset$ is always included), and `L1479–1482` states $(\mathsf{Paste}\,\hearts(k))$ without an empty-set premise.
   - Independently confirmed that when $\llbracket\hearts\rrbracket_X(\emptyset) \neq \emptyset$ (e.g. $1$-bounded $\hearts\phi := \Box\bot \lor \Diamond\phi$ on Kripke frames), $(\mathsf{Paste}\,\hearts(1))$ is genuinely **unsound** on a dead-end state with $\phi = \psi = \bot$ (premise $@_{j_1}\bot \land @_i\hearts j_1 \to \bot$ is valid; conclusion $@_i\hearts\bot \to \bot$ is falsified).
   - Confirmed both that $(\mathsf{Bd}_{\hearts,r}(k))$ is unconditionally sound without requiring $\llbracket\hearts\rrbracket_X(\emptyset) = \emptyset$, and that adding premise $@_i\hearts\bot \to \psi$ yields the sound rule $(\mathsf{Paste}^*\,\hearts(k))$, which is derivable in $\mathcal{O}_{\mathcal{R},\Ax}$ via Theorem 2 and repairs `lem:ell-1` / `lem:nel2`. (Also note `schroder.tex` L1672 has a typo writing $C \subseteq A$ instead of $C \subseteq B$ in $2$nd-argument $k$-boundedness, which `PROOF.md` L24 correctly states as $B \subseteq A_r$.)

---

## 2. Line-by-Line Mathematical Verification

1. **Theorem 1 (Soundness of $\mathcal{O}_{\mathcal{R},\Ax}$, `PROOF.md` §3, `L75–103`):**
   - Verified $(\downarrow\text{-}\mathsf{Gen})$ preserves frame validity on $\mathcal{C}$ (pure axioms $\Ax$ are invariant under re-valuation $V[c/i]$).
   - Verified $(\mathsf{At}_\hearts)$: $(M, c) \models @_m\alpha \implies \llbracket @_m\alpha \rrbracket_M = C \implies \llbracket p_s \land @_m\alpha \rrbracket_M = \llbracket p_s \rrbracket_M$ for all $s$.
   - Verified $(\mathsf{Bd}_{\hearts,r}(k))$ by induction on $d = 0, \dots, k$:
     - Re-valuing pairwise distinct $j_1, \dots, j_k \notin \{i\} \cup \bigcup_s \mathrm{FV}(\phi_s)$ leaves $V'(i) = c$ and $\llbracket \phi_s \rrbracket_{M'} = A_s$ unchanged (even if some $j_m$ occurs *bound* inside $\phi_s$).
     - Base case $d = 0$: $|B \setminus \{w_1, \dots, w_t\}| \le 0 \implies B \subseteq \{w_1, \dots, w_t\} = \llbracket \beta^{(0)}(j_1, \dots, j_t) \rrbracket_{M'}$ (including $t = 0, B = \emptyset$).
     - Inductive step $d \to d+1$: for $w \in B \setminus \{w_1, \dots, w_t\}$, $|B \setminus \{w_1, \dots, w_t, w\}| = |B \setminus \{w_1, \dots, w_t\}| - 1 \le d$, so IH gives $B \subseteq \llbracket \beta^{(d)}(j_1, \dots, j_t, j_{t+1}) \rrbracket_{M''}$, monotonicity of $\hearts$ in argument $r$ gives $(M'', w) \models @_i\hearts(\dots, \beta^{(d)}(\dots), \dots)$, and $w \in B \subseteq A_r$ gives $(M'', w) \models \phi_r$, yielding $(M', w) \models \beta^{(d+1)}(j_1, \dots, j_t)$.
     - Instantiating at $d = k, t = 0$ gives $B \subseteq \llbracket \beta^{(k)}() \rrbracket_M$, hence $(M, x) \models @_i\hearts(\dots, \beta^{(k)}(), \dots)$ by monotonicity. Handles $B = \emptyset$ and $|B| < k$ seamlessly.

2. **Lemmas 1–2 (`PROOF.md` §4, `L105–134`):**
   - Verified every derivation step for `Q1`, `↓-At`, $\alpha$-equivalence (`Lemma 1(3)` via fresh $m$, `DA`, `K@`, `↓-Gen`, `↓-At`, `Vac` — derived from empty assumptions $\emptyset$, so replacement of $\alpha$-equivalent subformulas holds unconditionally even under global assumptions $\Phi$), Boolean distribution under $@_i$ and $\downarrow i.$, and admissibility of $(\mathsf{Name})$, $(\mathsf{Name'})$, and $(\mathsf{NameCong})$.

3. **Theorem 2 (Elimination of $(\mathsf{Paste})$ and $(\mathsf{Paste}^*)$, `PROOF.md` §5, `L136–194`):**
   - Checked every step including $k = 0$, $k \ge 1$, and $n \ge 2$:
     - $\alpha$-renaming removes all bound occurrences of $j_1, \dots, j_k$ in $\phi_1, \dots, \phi_n, \psi$ (theorem from $\emptyset$).
     - Step 1 normalizes both premises to $\chi := @_u\psi$ via `@-Gen`, `K@`, `Agree`.
     - Step 2 base case ($d = 0$): $t = 0$ is `(P0')`; for $1 \le t \le k$, capture-avoiding nominal `Sub` mapping $j_{t+1}, \dots, j_k \mapsto j_1$ (valid under global assumptions $\Phi$ since $j_1, \dots, j_k \notin \mathrm{FV}(\Phi)$) + propositional idempotence + congruence gives $(\star_{0,t})$.
     - Step 2 inductive step ($d \to d+1$, $0 \le t \le k - d - 1$): $\sigma = (\bigwedge_{s=1}^t @_{j_s}\phi_r) \land \neg\chi$ has $j_{t+1} \notin \mathrm{FV}(\sigma)$ and $\vdash \sigma \leftrightarrow @_u\sigma \leftrightarrow @_i\sigma$. Sub-steps (1)–(5) derive $\vdash @_i\hearts_r(\sigma \land \beta^{(d+1)}) \to @_i\hearts_r(C)$ via IH $(\star_{d, t+1})$, `Agree`, `↓-Gen` on $j_{t+1}$, `Q1`, `Selfdual↓`, `↓-At`, and monotonicity of $\hearts$ in argument $r$. Sub-step (6) uses the clever double application of $(\mathsf{At}_\hearts)$ plus congruence to derive single-coordinate pullout $\vdash \sigma \to (@_i\hearts_r(\beta^{(d+1)}) \leftrightarrow @_i\hearts_r(\sigma \land \beta^{(d+1)}))$ for arbitrary arity $n \ge 1$. Sub-steps (7)–(8) combine with base case $(\star_{0,t})$ to yield $(\star_{d+1,t})$.
     - Step 3 chains $(\mathsf{Bd}_{\hearts,r}(k))$ with $(\star_{k,0})$ and eliminates $u$ via `↓-Gen`, `Q1`, `↓-At`, `Vac`.

4. **Theorem 3 (Orthodox Strong Completeness, `PROOF.md` §6, `L198–229`):**
   - Checked soundness (Theorem 1), extended Lindenbaum lemma (`lem:ell-1`) and named existence lemma (`lem:nel2`) for $(\mathsf{Paste}^*)$, line-by-line translation of `schroder.tex` Theorem 3.1 / 2.11 / 2.22 derivations into $\mathcal{O}_{\mathcal{R},\Ax}$ over $\mathcal{F}_\downarrow(\Lambda)^+$ (never applying propositional-variable `Sub` to lines depending on $\Phi$, and applying `↓-Gen` / nominal `Sub` only to fresh nominals outside $\mathrm{FV}(\Phi_0)$), and finite bijective renaming back into $\mathsf{Nom}$.
   - Verified independently that `schroder.tex:L651–652`'s `@`-axioms `Sym` (`@_i j \leftrightarrow @_j i`) and `Nom` (`@_i j \land @_j p \to @_i p`) are derivable from $\mathcal{O}_{\mathcal{R},\Ax}$'s primitive `@`-axioms (`K@`, `Selfdual@`, `Ref`, `Agree`, `Intro`, `@-Gen`).

---

## 3. Computational & Clean-Room Verification

1. **Verbatim `verify_orthodox.py` execution:**
   Command: `.venv/bin/python -B -W error -u targets/schroder-pattinson-stacs2010.2492-coalgebraic-hybrid-orthodox/verify_orthodox.py` (exit `0`)
   ```text
   AST_SELF_AUDIT=PASS nodes=11554
   SUITE1_SEMANTIC_PASS bd_checks=8 paste_unsound_witness_state=3
   SUITE2_HILBERT_PASS total_checked_lines=5787 counts={'unary_k0': (114, 116), 'unary_k1': (226, 228), 'unary_k2': (567, 569), 'unary_k3': (1134, 1136), 'binary_r1_k1': (229, 231), 'binary_r1_k2': (575, 577)}
   SUITE3_ADVERSARIAL_PASS rejected=8/8
   ALL_SUITES_PASS
   ```
   - **AST inspection:** `1067` lines, `11554` AST nodes, imports `['ast', 'sys']` (pure stdlib), `0` floats, `0` `/` divisions, `0` `//` divisions, `0` `**` powers, `82` `assert` statements, `trailing_nl=True`.
2. **Baseline `verify.py` execution:** exit `0` (`AST_SELF_AUDIT=PASS nodes=1182`, `ALL_CHECKS_PASSED`).
3. **Clean-room Hilbert additions (verified in `verify_orthodox.py`'s primitive `Proof` checker):**
   - Lemma 1(3) ($\alpha$-equivalence via `DA`): `48` primitive lines PASS.
   - Derivability of `schroder.tex`'s `Nom` and `Sym` from $\mathcal{O}_{\mathcal{R},\Ax}$'s primitive `@`-axioms: `68` primitive lines PASS.

---

## 4. Defects & Minor Nits

- **Blocking defects:** **None (`0`).**
- **Minor non-blocking nits (`N1–N6`):**
  - **N1 (`PROOF.md` L8 line citation):** Cites the commented remark in `schroder.tex` as `L1679–1689`; actual lines in `1001.0735.src`'s `schroder.tex` are `L1759–1767` (and Section 4's open problem is `L1813–1819`).
  - **N2 (`PROOF.md` L71 one-step completeness phrasing):** Writes *"the set $\{p_r \land \neg q_r,\, \hearts(\vec p),\, \neg\hearts(\vec p[r:=q_r])\}$ is one-step unsatisfiable over every finite set"*. Strictly, $p_r \land \neg q_r$ is a rank-$0$ formula and the assumption is $p_r \to q_r$; what is one-step unsatisfiable in $\mathrm{Prop}(\Lambda(\mathcal{P}_{\mathrm{fin}}(X)))$ over any $(X, \tau)$ validating $p_r \to q_r$ (i.e. $\tau(p_r) \subseteq \tau(q_r)$) is $\{\hearts(\vec p),\, \neg\hearts(\vec p[r:=q_r])\}$. The resulting derivability of monotonicity from one-step complete $\mathcal{R}$ is completely correct.
  - **N3 (`PROOF.md` L218–219 `lem:nel2` $B = \emptyset$ detail):** For the $\llbracket\hearts\rrbracket(\emptyset) \neq \emptyset$ case, the patched `lem:nel2` also implicitly includes the $m = 0$ empty-subset formulas $\epsilon\hearts\emptyset$ (for $\epsilon\hearts\bot \in K_i$) in the one-step set $\Phi$ of `schroder.tex:L2002` (valid since $\emptyset \in \mathcal{P}_{\mathrm{fin}}(S_K)$).
  - **N4 (`PROOF.md` L221, L226–228 precision):** (a) At L221, `Sym` and `Nom` of `schroder.tex:L651–652` are *derivable* in $\mathcal{O}_{\mathcal{R},\Ax}$ (verified in 68 lines) rather than listed as primitive axioms. (b) At L226–228, if an infinite global assumption set $\Phi$ has $\mathrm{FV}(\Phi) = \mathsf{Nom}$, the finite derivation $D'$ uses only a finite subset $\Phi_0 \subseteq \Phi$, so renaming $a_s \mapsto b_s \in \mathsf{Nom}$ outside $D'$ preserves $\mathrm{FV}(\Phi_0)$-freeness (the standard FOL deduction condition for open assumptions).
  - **N5 (`PROOF.md` L242 vs `verify_orthodox.py` Suite 2):** `PROOF.md` L242 mentions $\alpha$-equivalence under Suite 2, whereas `verify_orthodox.py` tests `DA` in Suites 1 and 3 and omits a standalone Suite 2 call for Lemma 1(3) (verified clean-room above in 48 lines).
  - **N6 (`TARGET.md` frontmatter):** `TARGET.md` still retains pre-solve `status: screened` / `outcome: open` metadata from `2026-12-27` (administrative only).

---

## 5. Caveats & Gate 3 Residuals

- **R1 (Scope — first vs second open question in STACS 2010 §4):** As explicitly stated in `PROOF.md` L8, this resolves the first open question in Section 4 (orthodox axiomatizations with $\downarrow$ for bounded / strongly one-step complete / mixed coalgebraic hybrid logics), and does not address the second clause (ten Cate–Litak Paste-1 topological characterization of Kripke models of $S4$). For strong global completeness with open global assumptions $\Phi$ ($\mathrm{FV}(\Phi) \neq \emptyset$), `(↓-Gen)` and nominal `(Sub)` follow the standard FOL restriction to nominals not free in used assumptions $\Phi_0 \subseteq \Phi$ (vacuous for theoremhood, local consequence, and closed TBoxes).
- **R2 (2010–2026 literature novelty verification):** Gate 3 should confirm via Semantic Scholar / OpenAlex / zbMATH / MathSciNet citers of Schröder–Pattinson (*STACS 2010*, `10.4230/LIPIcs.STACS.2010.2492`, `arXiv:1001.0735`), Blackburn–ten Cate (2006), and coalgebraic hybrid logic papers (2010–2026) that no published paper already gave the nested-$\downarrow$ orthodox axiom $(\mathsf{Bd}_{\hearts,r}(k))$ eliminating $(\mathsf{Paste}\,\hearts(k))$.
