# Gate 3 Blind Pro Adversarial Audit (`audit-1`) — `targets/creignou-1006.0220-ael-affine/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Date:** `2026-11-30`
- **Target:** `targets/creignou-1006.0220-ael-affine/` (16-year-old open problem from Nadia Creignou, Arne Meier, Michael Thomas, & Heribert Vollmer, *"The Complexity of Reasoning for Fragments of Autoepistemic Logic"*, `arXiv:1006.0220v1` / *ACM TOCL* **13**(2), Article 17, 2012; restated in `arXiv:1009.1990v1` and `arXiv:2603.05055v1`)
- **Verdict:** **PASS** (`0` blocking defects; `3` minor non-blocking polish nits + `1` paywalled VoR / closed-theses disclosure to carry into `RESULTS.md`)

---

## 1. Blind Audit Methodology

I read the primary sources (`tools/.arxiv_cache/eprint/1006.0220/ae_logic.tex`, `tools/.arxiv_cache/eprint/1009.1990/nml_survey.tex`, `tools/.arxiv_cache/eprint/2603.05055/main.tex`), `TARGET.md`, `PROOF.md`, `verify.py`, `notes/watch-3-prior-art.md`, and `notes/novelty-gate2-watch-6.md`, and completed a full line-by-line adversarial proof audit **before** reading `notes/check-check-2.md` and `notes/indep_check_check-2.py`. Afterward, I read both `check-2` artifacts, executed both `verify.py` and `notes/indep_check_check-2.py` directly, ran an independent external AST purity audit on both scripts, and ran extra adversarial AEL edge-case and balanced ternary-tree tests.

---

## 2. Primary-Source & Prior-Art Verification

Checked verbatim against cached `.tex` sources:

- **`ae_logic.tex` (`arXiv:1006.0220v1`):**
  - Section numbering: Section 2 `Preliminaries` (`L118`), Section 3 `Autoepistemic Logic` (`L184`), Section 4 `Complexity Results` (`L276`), Section 5 `Counting Complexity` (`L900`), Section 6 `Conclusion` (`L991`).
  - Definitions match verbatim: $\mathcal{L}_L(B)$ (`L187–196`), stable expansions (`L209–215`), $\mathrm{EXP}(B)$, $\mathrm{MEMB}(B)$, $\mathrm{MEMC}(B)$ (`L224–230`), Niemelä $\Sigma$-full sets (`def:full-set`, `lem:correspondence-exp-fullset`, `L234–249`), $\mathrm{SF}^q(\varphi)$ and recursive $\models_L$ (`def:modelsL`, `lem:eqv_membership_SE`, `L252–273`), `Lemma \ref{lem:inconsistent-expansion}` (`L315–330`), and `Corollary \ref{cor:consistent-exp}` (`L701–706`, consistent expansion existence $\mathrm{EXP}^*(B)$).
  - Open problem quotes match verbatim: `Theorem \ref{thm:ext}` (`L339`), `Proposition \ref{prop:exp-L}` (`L561–564`), `Theorem \ref{thm:brave_cautious}` (`L726`), and `Section \ref{sect:conclusion}` (`L999–1005`).
- **`nml_survey.tex` (`arXiv:1009.1990v1`, `L695–709`):** `Theorem \ref{thm:ael-exp}` `L704` explicitly confirms the $\oplus\mathrm{L}$-hard and in-$\mathrm{P}$ gap for $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$.
- **`2603.05055/main.tex` (`L2264, L2316–2320`):** Cites `CreignouMVT12` and explicitly flags the affine clone interval $\{\oplus_3\} \preceq O \preceq \{\oplus, \top, \bot\}$ as an open recurring classification gap as of March 2026. `notes/watch-3-prior-art.md` and `notes/novelty-gate2-watch-6.md` confirm zero prior resolutions through Nov 2026.

---

## 3. Line-by-Line Mathematical Audit (`PROOF.md`, `L1–87`)

### Step 1 (`L9–15`): Clone Equivalence & Single-Occurrence $\mathrm{xor3}_B^{(t)}$ Across $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$

- If every $g \in B \subseteq \mathcal{L}$ has $|S_g| \le 1$, then $B \subseteq \mathcal{N}$ and $[B \cup \{0, 1\}] \subseteq \mathcal{N} \subsetneq \mathcal{L}$.
- Conversely, for any $g \in B \subseteq \mathcal{L}$ with $|S_g| \ge 2$:
  - **Even $|S_g| \ge 2$ (`L12`):** Substituting $j_1 \mapsto x$, $j_2 \mapsto y$, and every $j \notin \{j_1, j_2\}$ (both $S_g \setminus \{j_1, j_2\}$ and dummy coordinates $j \notin S_g$) to $t$ cancels all $|S_g| - 2$ (even) copies of $t$ mod $2$, giving $h_2(x, y) = c_g \oplus x \oplus y$ with $x, y$ occurring once each; then $h_2(h_2(x, y), z) = x \oplus y \oplus z$ identically (for both $t = 0$ and $t = 1$) with $x, y, z$ occurring **once each**.
  - **Odd $|S_g| \ge 3$ (`L13`):** Substituting $j_1, j_2, j_3 \mapsto x, y, z$ and all other $j \notin \{j_1, j_2, j_3\}$ to $t$ cancels all $|S_g| - 3$ (even) copies of $t$ mod $2$, giving $h_3(x, y, z) = c_g \oplus x \oplus y \oplus z$ (so $c' = c_g$) with $x, y, z$ occurring once each; if $c' = 1$, $h_3(h_3(x, y, z), t, t) = x \oplus y \oplus z$ identically with $x, y, z$ occurring **once each**.
- Setting $t = x$ directly shows $x \oplus y \oplus z \in [B]$, confirming $[B \cup \{0, 1\}] = \mathcal{L} \iff \mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$. **Airtight.**

### Step 2 (`L19–41`): Deterministic Logspace Linearization of $(\Sigma, \varphi)$

- **Logspace computability (`L37`):** Checked pointer-free balanced-parenthesis tree traversal in deterministic logspace $O(\log(|\Sigma| + |\varphi|))$: identifying canonical first occurrences in $\mathrm{SF}^L(\mathcal{F})$ by substring comparison, walking upward from each maximal leaf $v$ or internal node $u$ to the formula root while checking argument indices against $S_{g_w}$, and accumulating coefficients mod $2$ all fit in $O(\log(|\Sigma| + |\varphi|))$ space since $B$ is finite.
- **Block-matrix structure & correctness (`L34–40`):** Crucially, every fresh definitional variable $y_\psi$ (for non-atomic $L\psi \in \mathrm{SF}^L(\mathcal{F})$) and $y_\varphi$ appears on the $A$-side **only** in its own `def`-row (since every $L\psi$ occurrence is encoded on the $B_{\mathrm{mat}}$-side via $\mathbf{y}$). Ordering $\mathbf{x} = (\mathbf{x}_\Sigma,\, X_\varphi \setminus X_\Sigma,\, \mathbf{y}^{\mathrm{def}}_{\varphi \setminus \Sigma},\, y_\varphi)$ yields the block lower-triangular matrix
  $$A = \begin{pmatrix} A_\Sigma & 0 & 0 & 0 \\ * & * & I & 0 \\ * & * & 0 & 1 \end{pmatrix}.$$
  This proves simultaneously:
  1. For $\mathbf{y}_\Sigma = \mathbf{1}$, every `def`-row in $A_\Sigma$ is uniquely satisfied by setting $y_\psi := \psi'(X, \mathbf{1})$, so $A_\Sigma \mathbf{x}_\Sigma = B_\Sigma \mathbf{1} \oplus C_\Sigma$ is feasible iff $\Sigma \cup \mathrm{SF}^L(\Sigma)$ is propositionally consistent (`L49`).
  2. For every $j \in J_\Sigma$, $e_j \in \mathrm{rowspace}(A) \iff e_j \in \mathrm{rowspace}(A_\Sigma)$ (the unit diagonal blocks $I$ and $1$ force zero weight on $\varphi$-only rows).
  3. For $j$ corresponding to a $\varphi$-only variable $x \in X_\varphi \setminus X_\Sigma$, $e_j \notin \mathrm{rowspace}(A)$ (never entailed).
  4. For $y_\psi$ ($L\psi \in \mathrm{SF}^L(\varphi) \setminus \mathrm{SF}^L(\Sigma)$) and $y_\varphi$, $e_j \in \mathrm{rowspace}(A)$ iff its linearized body has zero coefficients on $X_\varphi \setminus X_\Sigma$ and its $X_\Sigma$-vector lies in $\mathrm{rowspace}(A_\Sigma)$, i.e., iff it is constant across all models of $A_\Sigma \mathbf{x}_\Sigma = B_\Sigma \mathbf{y}_\Sigma \oplus C_\Sigma$.
- **Airtight.**

### Step 3 (`L44–67`): Combined $\mathbb{F}_2$-System & $\oplus\mathrm{L}$-Membership

- **Claim (`L55–59`):** Verified both directions $(\Rightarrow)$ and $(\Leftarrow)$ across arbitrary $L$-nesting, constant subformulas $L(0), L(1)$, syntactically distinct semantically equivalent $L$-subformulas, duplicate $L$-occurrences (`L(x_1) \oplus L(x_1)`), and query-only variables.
- **Decision criteria (`L61–66`):** Verified all four formulas on all five expansion topologies (no expansions, inconsistent-only $\Sigma = \{0\}$, consistent-only, multiple consistent, and **dual-expansion theories** like $\Sigma = \{x_1, L x_1 \oplus L x_2\}$ admitting *both* $\mathcal{L}_L(B)$ and a consistent expansion!).
  - Notice `MEMC` (`L65`): since $\mathcal{L}_L(B)$ contains every formula $\varphi$, a counterexample expansion failing to contain $\varphi$ must be a **consistent** expansion — which exists iff either (`e_{y_\varphi} \notin \mathrm{rowspace}(A)` and a consistent expansion exists) or (`e_{y_\varphi} \in \mathrm{rowspace}(A)` and some consistent expansion has $x_{y_\varphi} = 0$). Exact even on dual-expansion and empty-expansion theories!
  - Complexity: Buntrock–Damm–Hertrampf–Meinel (1992) gives $\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$, so computing $S_{\mathrm{det}}$ via $\mathrm{FEAS}_2(A^T, e_j)$ on the fly in $\mathrm{FL}^{\oplus\mathrm{L}}$ and querying $\mathrm{FEAS}_2(M_{\mathrm{comb}}, C_{\mathrm{comb}})$ places all four problems in $\oplus\mathrm{L}^{\mathrm{FL}^{\oplus\mathrm{L}}} = \oplus\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$. **Airtight.**

### Step 4 (`L70–87`): Constant-Free $\oplus\mathrm{L}$-Hardness Across $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$

- Verified balanced ternary odd-list splitting for all odd $L \ge 3$ ($6q+3 \to (2q+1,2q+1,2q+1)$, $6q+5 \to (2q+1,2q+1,2q+3)$, $6q+1 \to (2q-1,2q+1,2q+1)$): every sublist is positive odd and $\le \lceil L/3 \rceil + 1 < L$, giving $O(\log |L_i|)$ depth and deterministic logspace preorder emission with linear formula size $O_B(|L_i|)$ (since $u, v, w$ each occur once in $\mathrm{xor3}_B^{(t)}$).
- Verified $\Sigma_M \cup \mathrm{SF}^L(\Sigma_M)$ is ALWAYS consistent (assign $t = 1, Lf = 1, x_1 = \dots = x_n = 1$, making every odd-length XOR equal to $1$), so $\Sigma_M$ never has the inconsistent expansion.
- Verified both subcases $Lf \in \mathrm{SF}^L(\Sigma_M)$ (where $f$ never appears outside $Lf \implies \neg Lf \in \Lambda$) and $Lf \notin \mathrm{SF}^L(\Sigma_M)$ (which happens iff $\mathbf{x} = \mathbf{1}$ solves $M\mathbf{x} = b$, where $\Lambda = \emptyset$ is consistent and $\Sigma_M$-full).
- Verified all four reductions: `FEAS_2` $\le_m^{\log}$ `EXP*`, `EXP`, `MEMB` (`(\Sigma_M, t)`), and $\overline{\mathrm{FEAS}_2} \le_m^{\log}$ `MEMC` (`(\Sigma_M, f)`). Since $\oplus\mathrm{L} = \mathrm{co}\text{-}\oplus\mathrm{L}$, all four are $\oplus\mathrm{L}$-complete. **Airtight.**

---

## 4. Direct Execution, AST Purity & Extra Adversarial Tests

Executed directly via `.venv/bin/python -u -B`:

1. **`targets/creignou-1006.0220-ael-affine/verify.py` (`576` lines):**
   - `exit 0`, Suites 0–4 `PASS`, `PASS` (`7` clone/arity-4/dummy gates, `200/200` `EXP/EXP*` matches, `120/120` `MEMB/MEMC` + `7` edge cases, `30` constant-free Step 4 reductions).
   - Independent AST audit: `floats=[]`, `truedivs=[]`, `floordivs=[]`, `float_calls=[]`, `rands=[]`.
2. **`targets/creignou-1006.0220-ael-affine/notes/indep_check_check-2.py` (`465` lines):**
   - `exit 0`, `[1/2]`–`[2/2]` `PASS`, `ALL INDEPENDENT CHECKS PASSED`.
   - Independent AST audit: `floats=[]`, `truedivs=[]`, `floordivs=[]`, `float_calls=[]`, `rands=[]`.
3. **Extra adversarial tests (`audit-1`):**
   - Tested `verify.parity_l_decide_all` against `brute_force_expansions` on `13` extra corner cases (`[L(0)]`, `[L(1)]`, `[L(L(x1))]`, `[L(1^L(x1))]`, `[L(x1)^L(x1)]`, syntactically distinct equivalent `L(x1^x2)` vs `L(x2^x1)`, dual-expansion `{x1, L(x1)^L(x2)}` with `x2, L(x2), L(x3)`, contradictory `{x1, x1^1}`, empty theory with `c0`/`c1`) AND verified the balanced ternary odd-list split depth across all odd $L \in \{1, 3, \dots, 501\}$ (`max_depth = 6`): `ADVERSARIAL AEL & BALANCED-TERNARY CHECKS PASS` (`exit 0`).

---

## 5. Non-Blocking Polish Nits & Disclosures

Zero blocking defects. Three minor polish nits and one mandatory catalog disclosure:

1. **Section numbering nit (`PROOF.md` `L5`):** Change `ae_logic.tex, Sections 2–3` to `Sections 2–4` (or `Sections 3–4`), since in `ae_logic.tex` Section 2 is `Preliminaries` (`L118`), Section 3 is `Autoepistemic Logic` (`L184`), and Section 4 is `Complexity Results` (`L276`).
2. **2-stage oracle precision nit (`PROOF.md` `L66`):** Generating $(M_{\mathrm{comb}}, C_{\mathrm{comb}})$ queries $\mathrm{FEAS}_2(A^T, e_j)$ in $\mathrm{FL}^{\oplus\mathrm{L}}$ before calling $\mathrm{FEAS}_2$ on $(M_{\mathrm{comb}}, C_{\mathrm{comb}})$, so strictly it invokes $\oplus\mathrm{L}^{\mathrm{FL}^{\oplus\mathrm{L}}} = \oplus\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$ (already stated at `L46`).
3. **Optional simplification (`PROOF.md` `L13`):** For odd $|S_g| \ge 3$, $|S_g \setminus \{j_1, j_2, j_3\}|$ is always even, so $c' = c_g$ and $\mathrm{xor3}_B^{(t)} = x \oplus y \oplus z$ identically for both $t = 0$ and $t = 1$ (which directly shows $x \oplus y \oplus z \in [B]$ at `L15` by setting $t = x$).
4. **Paywalled ACM DL VoR & closed-theses disclosure (for `RESULTS.md`):** Carry forward `watch-3`/`watch-6`'s disclosure that the *ACM TOCL* **13**(2), Article 17 (2012) VoR PDF (`10.1145/2159531.2159539`) and non-arXiv dissertations (Meier 2011, Thomas, Schindler 2018) were not opened directly; verified via verbatim `arXiv:1006.0220v1`, `arXiv:1009.1990v1`, Crossref/S2/OC/OA metadata, and `arXiv:2603.05055v1` (`L2264`, `L2316–2320`).

---

## Final Verdict

**PASS.** Exact $\oplus\mathrm{L}$-completeness of $\mathrm{EXP}(B)$, $\mathrm{EXP}^*(B)$, $\mathrm{MEMB}(B)$, and $\mathrm{MEMC}(B)$ across all five non-unary affine clones $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$ is complete, rigorous, faithful to `arXiv:1006.0220v1`, and verified by independent zero-float test suites.
