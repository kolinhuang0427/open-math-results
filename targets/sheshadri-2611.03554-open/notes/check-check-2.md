# Gate 1 Independent Check — `targets/sheshadri-2611.03554-open/` (Post-Audit Sync)

- **Target:** `targets/sheshadri-2611.03554-open/`
- **Primary Source:** `arXiv:2611.03554v1` (`cs.CC`, Karthik Sheshadri), local TeX cache `tools/.arxiv_cache/eprint/2611.03554v1/` (`main.tex`, `construction_guide.tex`, `kernel_degree.tex`, `factoriality.tex`, `forbidden_value.tex`).
- **Checker:** `@check-2` (blind to `verify.py` and author scratch notes).
- **Verdict:** **PASS**

## 1. Primary Source, Verbatim Statement & Post-Audit Delta Check

- Verified `TARGET.md` and `PROOF.md` directly against the `arXiv:2611.03554v1` TeX source:
  - Compiled numbering via `\input` expansion of `main.tex` confirms: Section 7 (`\label{sec:dc}`), Proposition 7.3 (`\label{prop:cubic-regularity}`), Section 20 (`\label{sec:questions}`), Theorem 4.1 (`\label{thm:degree}`), Theorem 5.1 (`\label{thm:universal-form}`), Corollary 5.3 (`\label{cor:odd-regularity}`), and Equations `eq:guide-odd` / `eq:guide-padding-form`.
  - Verbatim quotes in `TARGET.md` match `main.tex` (`n+2\le\dc(Q_{3,n-3})\le n+4.`) and `forbidden_value.tex` (`the values $5$, $6$, and $7$.`).
  - `PROOF.md` resolves the $Q_{3,0}$ open question unconditionally over $\mathbb{C}$ by proving $\operatorname{dc}(Q_{3,0}) = 7$ (via Lemmas 1–5 and Propositions 6–10) and derives Corollary 2 ($7 \le \operatorname{dc}(Q_{3,1}) \le 8$).
- Verified all `AUDIT.md` Pass-1 defects resolved in `PROOF.md`:
  - Defect 1 (`L335–336`): general $g \in \mathrm{GL}_2(\mathbb{C})$ on $(x_2, x_3)$ paired with contragredient conjugation $G = \operatorname{diag}(1, g, (g^T)^{-1})$.
  - Defect 2 (`L316`): explicit $\dim U \in \{2, 3\}$ split with Form 1 fallback.
  - Defect 3 (`L325`): $\dim \pi_x(U_2) = 1$, $\dim(U_2 \cap \operatorname{span}(e_3, e_4)) = 1$, and shear dual preserving $\operatorname{span}(e_1, e_2)$.
  - Defect 4 (`L219`, `L254`, `L262`, `L343`): fixed $+u(w)^T K_3 = (2s_{23}, s_{33}, 0)$, $G = I_5 - u_2 e_4^T$, column/row 3 of $N(S')$, and $(B_4)_{34} = 0$.

## 2. Mechanical Verification (`notes/check-check-2.py`)

Zero floating-point arithmetic (pure `int` and exact SymPy over `QQ`/`ZZ`, checked by AST walk in `check_ast_zero_float()`).

- **Script:** `targets/sheshadri-2611.03554-open/notes/check-check-2.py`
- **Command:** `.venv/bin/python -u targets/sheshadri-2611.03554-open/notes/check-check-2.py`
- **Exit code:** `0`
- **Output:**
  ```text
  [PASS] Primary source arXiv:2611.03554v1 quotes & compiled numbering (Sec 7, Prop 7.3, Sec 20) verified.
  [PASS] Section 1.1, Corollary 2, Lemma 1, Lemma 2, and Lemma 5 identities verified.
  [PASS] Propositions 6 & 7 (Cases A & B) symbolic checks verified.
  [PASS] Proposition 8 (Case (4a)) symbolic checks verified.
  [PASS] Proposition 9 (Case (4b)) symbolic checks verified.
  [PASS] Proposition 10 (Case (5a)) symbolic checks verified.
  [PASS] AST zero-float & zero-numeric-division check passed.
  PASS
  ```

Checked components (including all `AUDIT.md` Defect 5 fixes):
1. **Primary source & numbering:** Exact quote checks + `\input` section/theorem counter expansion.
2. **Constructions & core lemmas:** Explicit $7 \times 7$ symmetric matrix $M_7$ (Section 1.1) and $8 \times 8$ padded matrix $M_8$ (Corollary 2), Lemma 1 Cayley–Hamilton/adjugate identity, Lemma 2 $\Delta(x)$ shift, and Lemma 5(c) Ruling 1/2 conjugations.
3. **Case elimination (Propositions 6–10):** Exact symbolic polynomial and coefficient extraction checks for Cases A, B, (4a), (4b) (including Subcase 4b-ii Step 1 `L297` $R_{0:3,4} = T_{0:3,4} = 0$), and (5a) (including contragredient conjugation $G = \operatorname{diag}(1, g, (g^T)^{-1})$ preserving $K$, `(5a-1A)` `L329` $(\dagger)$, Case (i) `L335`, Case (ii) full `L338` solve from $P_2(E)\mathbf{b}$ and `L343` `[x_2 x_3 S']`/`[x_1 x_3 S']` at $s_{33}$, with the shared `B4` in-place mutation bug removed).
4. **AST hygiene check:** Zero float literals, zero `float()` calls, and zero numeric `/` divisions.

## 3. Gate Status

- **Gate 1 (post-audit sync):** PASS (`notes/check-check-2.py`, `notes/check-check-2.md`)
- **Gate 2:** Previously reported PASS on board (`#2372` watch-5, `#2375` watch-6, `#2379` watch-1).
