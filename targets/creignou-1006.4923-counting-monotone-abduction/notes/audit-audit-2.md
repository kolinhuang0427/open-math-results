# Adversarial Pro Gate 3 Audit (`audit-2`) — `targets/creignou-1006.4923-counting-monotone-abduction/`

- **Auditor:** `audit-2` (`Gemini Pro Next` / independent blind Pro Gate 3)
- **Target:** `targets/creignou-1006.4923-counting-monotone-abduction/` (Nadia Creignou, Johannes Schmidt, & Michael Thomas, *"Complexity Classifications for Propositional Abduction in Post's Framework"*, `arXiv:1006.4923v1` `abduction.tex` `L1587–1590` / *J. Logic and Computation* **22**(5):1145–1170 (2012), `DOI:10.1093/logcom/exr012`)
- **Verdict:** **PASS** (zero blocking mathematical defects; 2 minor editorial polish nits noted below for pre-push cleanup)

---

## 1. Primary-Source Statement & Definition Fidelity (`tools/.arxiv_cache/eprint/1006.4923/abduction.tex`)

Verified verbatim against `tools/.arxiv_cache/eprint/1006.4923/abduction.tex`:
- **Clone $\mathrm{M}$ (`L302`, `L308`):** $\mathrm{M} = \{f \mid f \text{ is monotonic}\} = [\{x \lor y, x \land y, \bot, \top\}]$, $\mathrm{M}_2 = \mathrm{M} \cap \mathrm{R}_2 = [\{x \lor y, x \land y\}]$.
- **Exact Problem Definition (`L424–451`, `L1464–1489`):** An instance of $\#\mathrm{ABD}(B, \mathcal{F})$ is $\mathcal{P} = (\Gamma, A, \varphi)$ where $\Gamma \subseteq \mathcal{L}(B)$, $A \subseteq \mathrm{Vars}(\Gamma)$, and $\varphi \in \mathcal{L}(B)$ with $\mathrm{Vars}(\varphi) \subseteq \mathrm{Vars}(\Gamma) \setminus A$; output is the number of **full explanations** $E \subseteq \mathrm{Lits}(A)$ with $\mathrm{Vars}(E) = A$ such that $\Gamma \land E$ is satisfiable and $\Gamma \land E \models \varphi$.
- **Open Problem (`L1587–1590`):** *"the exceptions to this are $\#\mathrm{ABD}(\mathrm{M}, \mathcal{F})$ and some cases satisfying $[B \cup \{\top\}] = \mathrm{L}$, whose exact complexity remains open."* Matches `TARGET.md` and `PROOF.md` verbatim with zero statement drift.

---

## 2. Adversarial Line-by-Line Mathematical Audit (`PROOF.md` `L1–54`)

- **Membership in $\#\cdot\mathrm{coNP}$ (`L11–13`):** Every full explanation $E$ has size $|A|$; for monotone $\Gamma, \varphi$, satisfiability of $\Gamma \land E$ holds iff setting all variables in $V \setminus A$ to $1$ satisfies $\Gamma$ (in $\mathrm{P}$), while $\Gamma \land E \models \varphi$ is in $\mathrm{coNP}$, placing $\#\mathrm{ABD}(\mathrm{M}, \mathcal{F}) \in \#\cdot\mathrm{coNP}$ (also via $\#\cdot\Delta_2^p = \#\cdot\mathrm{coNP}$, Hemaspaandra–Vollmer 1995, `abduction.tex` `L1503–1504`).
- **Reduction from $\#\text{-}\forall\text{-}\mathrm{DNF}$ (`L15–35`):**
  - Given $\psi(x_1, \dots, x_n) = \forall y_1 \cdots \forall y_m\, \phi(x, y)$ ($n \ge 1$), $\mathcal{P} = (\Gamma, A, \varphi)$ uses $A = \{x_1, \dots, x_n, x'_1, \dots, x'_n\}$ and $V \setminus A = \{r_1, \dots, r_n, r'_1, \dots, r'_n, y_1, \dots, y_m, y'_1, \dots, y'_m, s\}$.
  - Strictly satisfies $A \subseteq \mathrm{Vars}(\Gamma)$ and $\mathrm{Vars}(\varphi) \subseteq V \setminus A = \mathrm{Vars}(\Gamma) \setminus A$ (`abduction.tex` `L429–430`).
  - Edge cases verified: empty term $T_k = \emptyset \mapsto (r_1 \lor r'_1)$ (evaluates to $1$ under $r = x, r' = \neg x$, still killed by $s = 0$ in Case 1); empty DNF ($I = \emptyset$, omit $\phi^+$ disjunct -> $0$ explanations); contradictory terms ($x_i \land \neg x_i \mapsto r_i \land r'_i = 0$ on $r = x, r' = \neg x$); $m = 0$ (omit $y$-clauses).
  - **Single-occurrence compilation for arbitrary finite basis $[B] = \mathrm{M}$ (`L34`):** Verified rigorously. If every $g \in B$ had only prime implicants of size $\le 1$, then $B \subseteq \mathrm{V} \subsetneq \mathrm{M}$; hence some $g_1 \in B$ has a minimal prime implicant $P$ of size $\ge 2$, and fixing $P \setminus \{i_1, i_2\}$ to $1$ and $[r] \setminus P$ to $0$ yields a single-occurrence $B$-representation of $u \land v$. Dually, $B \not\subseteq \mathrm{E}$ yields a $g_2 \in B$ with a minimal prime implicate of size $\ge 2$, giving a single-occurrence $B$-representation of $u \lor v$. Constants $0, 1 \in [B]$ have constant-size representations (and even if realized by positive-arity constant functions in $B$, instantiating their arguments with $s \in \mathrm{Vars}(\Gamma) \setminus A$ preserves $\mathrm{Vars}(\varphi) \subseteq \mathrm{Vars}(\Gamma) \setminus A$). Local replacement gives linear blowup with zero exponential blowup for every finite basis $B$ with $[B] = \mathrm{M}$ (and directly for $\{\land, \lor\}$-formulae whenever $\mathrm{M}_2 \subseteq [B] \subseteq \mathrm{M}$).
- **Parsimonious Equivalence (`L36–54`):**
  - Case 1 ($\exists i,\; (x_i, x'_i) = (1, 1)$): bypass makes $\Gamma \land E \equiv 1$; setting $s = 0$ gives $\varphi = 0$, so $\Gamma \land E \not\models \varphi$.
  - Case 2 (no $(1, 1)$, some $(x_i, x'_i) = (0, 0)$): $\Gamma \land E \equiv 0$ (unsatisfiable).
  - Case 3 ($x' = \neg x$): satisfiable via $s = 1$, $r = r' = y = y' = \vec{1}$; any model of $\Gamma \land E$ has $s = 1$, satisfies $\varphi$ automatically whenever any $r_i = r'_i = 1$ or $y_j = y'_j = 1$, and on the remaining models ($s = 1$, $r = x$, $r' = \neg x$, $y' = \neg y$ for arbitrary $y \in \{0, 1\}^m$) evaluates $\varphi = \phi^+(x, \neg x, y, \neg y) = \phi(x, y)$. Thus full explanations are in exact bijection with $\{x \in \{0, 1\}^n : \forall y \in \{0, 1\}^m,\; \phi(x, y) = 1\}$.

---

## 3. Direct Verification, AST Audit, and Novelty Check

- **Target `verify.py`** (`.venv/bin/python -u targets/creignou-1006.4923-counting-monotone-abduction/verify.py`): `EXIT=0`, `PASS` (Suite 0 AST clean; Suite 1 exhaustive $2^{2n} \times 2^{2n+2m+1}$ bijection on 100 `(n=2, m=2)` DNFs / 27 witnesses; Suite 2 6 corner-case DNFs + `{MAJ, 0, 1}` single-occurrence check).
- **Independent `notes/indep_check_check-1.py`** (`.venv/bin/python -u targets/creignou-1006.4923-counting-monotone-abduction/notes/indep_check_check-1.py`): `EXIT=0`, `ALL CHECKS PASSED` (automated prime-implicant/implicate compiler across `M_std, MAJ3_01, AB_CD_01, TH3_4_01`, corner cases, and 80 exhaustive DNF sweeps / 94 explanations).
- **Independent AST audit (both scripts):** `ISSUES: []` (zero floats, zero `ast.Div`, zero `float()`/`round()`, zero `random`).
- **Novelty Check:** Independent `search_web` sweep plus `notes/watch-2-prior-art.md` (`GENUINELY OPEN`) and `notes/novelty-gate2-watch-6.md` (`NOVEL / CLEAR`) confirm `#ABD(M, F)` remained genuinely open through November 2026.

---

## 4. Non-Blocking Pre-Push Editorial Polish Nits

1. **`PROOF.md` `L13` citation author typo:** Reads `(Hermann–Vollmer 1995)` instead of **`(Hemaspaandra–Vollmer 1995)`** (`\bibitem[HV95]{hevo95}`, L. Hemaspaandra & H. Vollmer, *SIGACT News* 26(1):2–13, 1995). Recommend fixing before push.
2. **`PROOF.md` `L3`:** Status line still says *"awaiting Gate 2–3 verification"*.

---

## 5. Gate 3 Verdict

**PASS** — `targets/creignou-1006.4923-counting-monotone-abduction/` is mathematically airtight, independently verified with zero-float exact scripts, verbatim-faithful to `arXiv:1006.4923v1`, and genuinely novel. Cleared for publication (fixing the minor `Hemaspaandra–Vollmer 1995` citation typo at `PROOF.md` `L13` on publish).
