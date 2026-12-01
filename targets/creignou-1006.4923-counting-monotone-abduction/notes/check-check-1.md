# Independent Gate 1 + Gate 2 Verification Receipt (`check-1`)

**Target:** `targets/creignou-1006.4923-counting-monotone-abduction/`
**Primary Source:** `tools/.arxiv_cache/eprint/1006.4923/abduction.tex` (`L425–451`, `L1464–1532`, `L1587–1590`)
**Checker:** `check-1`
**Verdict:** **PASS** (Gate 1 verbatim fidelity + Gate 2 line-by-line proof audit + independent from-scratch verifier + existing `verify.py` + AST hygiene all pass with `0` blocking defects)

---

## 1. Gate 1 — Statement & Definition Fidelity

- **Open question (`abduction.tex` L1587–1590 vs `TARGET.md` L15):** Verbatim match (`#ABD(M, F)` for monotone $B$-formulae knowledge bases and $B$-formula manifestations).
- **Problem definition (`abduction.tex` L425–448, L1464–1466, L1480–1488):** Counting full explanations $E \subseteq \mathrm{Lits}(A)$ with $\mathrm{Vars}(E) = A$, $\Gamma \land E$ satisfiable, $\Gamma \land E \models \varphi$, and $\mathrm{Vars}(\varphi) \subseteq \mathrm{Vars}(\Gamma) \setminus A$. `PROOF.md` (`L7, L33, L37`) matches every quantifier and syntactic restriction verbatim.

---

## 2. Gate 2 — Line-by-Line Mathematical Audit of `PROOF.md`

- **$\#\cdot\mathrm{coNP}$ membership (`L11–13`):** Full explanation length is $|A|$; for monotone $\Gamma, \varphi$, satisfiability of $\Gamma \land E$ is decided in $\mathrm{P}$ by setting $V \setminus A$ to $1$, and $\Gamma \land E \models \varphi$ is in $\mathrm{coNP}$ (and `#\cdot \Delta_2^p = #\cdot \mathrm{coNP}$ per Hermann–Vollmer 1995).
- **Reduction construction (`L15–34`):**
  - Translates $\#\text{-}\forall\text{-}\mathrm{DNF}$ instance $\psi(x) = \forall y\, \phi(x, y)$ ($n \ge 1$) into $(\Gamma, A, \varphi)$ over $\{\land, \lor\}$ of size linear in $|\phi| + n + m$ with $A = \{x_i, x'_i\}$ disjoint from $\mathrm{Vars}(\varphi) \subseteq \{r_i, r'_i, y_j, y'_j, s\} = \mathrm{Vars}(\Gamma) \setminus A$ (even if some $x_i, y_j$ are absent from $\phi$). Empty terms $T_k = \emptyset$ map to $(r_1 \lor r'_1)$, which evaluates to $1$ on $r = x, r' = \neg x$ (and empty DNF $\phi \equiv \bot$ omits $\phi^+$ or uses `0 \in [B]`).
  - Arbitrary basis $B$ with $[B] = \mathrm{M}$ (`L34`): `0, 1 \in [B]` have constant-size representations; because $[B] = \mathrm{M}$ is neither $\subseteq \mathrm{V}$ nor $\subseteq \mathrm{E}$, $B$ contains functions with a minimal prime implicant of size $\ge 2$ and a minimal prime implicate of size $\ge 2$, yielding **single-occurrence** $B$-representations of $\land$ and $\lor$ with linear size preservation.
- **Parsimonious equivalence (`L36–54`):**
  - Case 1 (some $(x_i, x'_i) = (1, 1)$): bypass makes $\Gamma \land E \equiv 1$, falsified by $s = 0$ ($\varphi = 0$).
  - Case 2 (no $(1, 1)$, some $(0, 0)$): $\Gamma \land E \equiv 0$ (unsatisfiable).
  - Case 3 ($x' = \neg x$): satisfiable via $s = 1, r = r' = y = y' = \vec{1}$; all models with some $r_i = r'_i = 1$ or $y_j = y'_j = 1$ satisfy $\varphi$, while the remaining models satisfy $s = 1, r = x, r' = \neg x, y' = \neg y$, where $\varphi = \phi^+(x, \neg x, y, \neg y) = \phi(x, y)$. Thus valid full explanations are in exact bijection with $\{x \in \{0, 1\}^n : \forall y\, \phi(x, y) = 1\}$.

---

## 3. Verification Runs & AST Hygiene

1. **Independent from-scratch verifier (written before reading `verify.py`):** [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/creignou-1006.4923-counting-monotone-abduction/notes/indep_check_check-1.py)
   - Command: `.venv/bin/python -u targets/creignou-1006.4923-counting-monotone-abduction/notes/indep_check_check-1.py`
   - Result: Exit `0`, `ALL CHECKS PASSED`:
     - `[1/3]` Automated single-occurrence prime-implicant / prime-implicate compiler verified across bases `M_std`, `MAJ3_01`, `AB_CD_01`, `TH3_4_01`.
     - `[2/3]` Exact parsimonious bijection & corner cases (`empty DNF`, `empty term`, `m=0`, contradictory term, etc.) verified end-to-end across compiled `M_std`, `MAJ3_01`, `AB_CD_01` ASTs.
     - `[3/3]` Exhaustive $2^{2n} \times 2^{2n+2m+1}$ brute-force check across `80` DNF instances (`94` total explanations, zero mismatches).
2. **Existing verifier:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/creignou-1006.4923-counting-monotone-abduction/verify.py)
   - Command: `.venv/bin/python -u targets/creignou-1006.4923-counting-monotone-abduction/verify.py`
   - Result: Exit `0`, Suites 0–2 `PASS` (`100` literal `(n=2,m=2)` DNF reductions with `27` witnesses, `6` corner cases + `{MAJ, 0, 1}` single-occurrence check).
3. **AST hygiene audit (both files):**
   - `verify.py`: `lines=257 floats=[] divs=[] float_calls=[] random=[]`
   - `notes/indep_check_check-1.py`: `lines=393 floats=[] divs=[] float_calls=[] random=[]`
