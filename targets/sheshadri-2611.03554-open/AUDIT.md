# Blind Adversarial Pro Audit — `targets/sheshadri-2611.03554-open/`

- **Auditor:** `audit-1` (Pro `auto`, strict blind audit — read only `TARGET.md`, `PROOF.md`, `AUDIT.md`, `notes/check-check-2.md`, `notes/check-check-2.py`, and primary arXiv TeX/HTML cache `tools/.arxiv_cache/{abs/2611.03554.html,eprint/2611.03554v1/}`; never read author `verify.py` or other scratch notes).
- **Date:** 2026-11-28 UTC
- **Final Verdict (Pass 2 Delta Re-Audit):** **PASS** — All 5 Pass-1 defects cleanly resolved with zero regressions; unconditional proof of Theorem 1 ($\operatorname{dc}(Q_{3,0}) = 7$ over $\mathbb{C}$) and Corollary 2 ($7 \le \operatorname{dc}(Q_{3,1}) \le 8$) verified complete, airtight, and independently checked over $\mathbb{Z}/\mathbb{Q}$.
- **Charter Label:** `written proof, internally audited`

---

## 1. Final Audited Artifact Fingerprints (Pass 2 — PASS)

```text
32db655764bf08e645a082a00b9c1812  targets/sheshadri-2611.03554-open/TARGET.md
b6dbaa97ff63756567907f1776da99e7  targets/sheshadri-2611.03554-open/PROOF.md
f59706b51b55f9cf2f1f776baf41d8af  targets/sheshadri-2611.03554-open/notes/check-check-2.md
2e3c926fde339d752a73a8da4d12afea  targets/sheshadri-2611.03554-open/notes/check-check-2.py
```

- **Independent Checker Execution:**
  - Command: `.venv/bin/python -u targets/sheshadri-2611.03554-open/notes/check-check-2.py`
  - Result: **EXIT 0**, **`PASS`** (`816` lines, `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`, zero numeric `/` divisions).

---

## 2. Primary-Source, Metadata, and Structural Verification

- **Primary source (`arXiv:2611.03554v1`, `cs.CC`, submitted 2 Nov 2026):** Title (*Determinant boundaries and gaps in determinantal complexity*), author (Karthik Sheshadri), sole category (`cs.CC`), dateline, verbatim quotes in `TARGET.md` (`main.tex` L329–374, `forbidden_value.tex` L254–258), compiled shared-counter numbering (`Theorem 1.1`, `Theorem 4.1`, `Theorem 5.1`, `Corollary 5.3`, `Proposition 7.3`, `Section 7.1–7.2`, `Section 20`), and explicit scope boundary (`n = 3` base case completely resolved; `n >= 4` remains open) all verified exact.
- **Section 1 & Corollary 2:** Explicit $M_7$ and $M_8$ determinants, $z=1, u=v=0$ restriction, Corollary 5.3 (`cor:odd-regularity`, no conciseness/minimality restriction), Theorem 4.1 (`thm:degree`, $\min(\alpha, \beta) = 2$), unimodular column-normalization $L$, Cayley–Hamilton adjugate expansion, and derivation of (I)–(IV) verified 100% sound.
- **Section 2 (Lemmas 2–5):** Subspace classification $t \in \{0,1,2,3\}$ with $\operatorname{Stab}(Q_{3,0})$ unipotent shift $\Delta(x)$, skew-syzygy $c_{0:r_B} = K_{r_B} b_{0:r_B}$, elimination of `(5b),(5c),(4c)`, Master Rank Collapse (Lemma 3), rank-$\le 1$ classification (Lemma 4), and Square-Zero Upgrade + $\operatorname{Mat}_4/\operatorname{Mat}_5$ classifications (Lemma 5, including Ruling 1/2 conjugations) verified 100% sound.
- **Section 3 (Propositions 6–10):** Every branch (Cases A, B, (4a), (4b), (5a)) independently verified line-by-line and symbolically over $\mathbb{Z}/\mathbb{Q}$.

---

## 3. Resolution of Pass 1 Defects (All 5 Verified Fixed in Pass 2)

*(Pass 1 MD5s were `TARGET.md: 32db655764bf08e645a082a00b9c1812`, `PROOF.md: a42dfb5fcf07a827be2c25d062859ad7`, `notes/check-check-2.md: ab2f9c5dd6b017f38128254bae097122`, `notes/check-check-2.py: 0950529f42385262185da684e330d966`.)*

1. **Defect 1 (`PROOF.md` L335 & L336 — Prop 10 `(5a-1A)` Cases (i) & (ii) group action):**
   - **Verified Fixed:** Both L335 and L336 now apply general $g \in \mathrm{GL}_2(\mathbb{C})$ on $(x_2, x_3)$ paired with the contragredient conjugation $G = \operatorname{diag}(1, g, (g^T)^{-1})$ (acting by $g$ on $(e_1, e_2)$ and $(g^T)^{-1}$ on $(e_3, e_4)$), preserving the exact block form of $K$ (including $-I_2$ and $k_{03} = k_{04} = k_{34} = 0$) for every $g \in \mathrm{GL}_2(\mathbb{C})$, covering both isotropic and non-isotropic forms over $\mathbb{C}$.
2. **Defect 2 (`PROOF.md` L316 — Prop 10 Form 2 fallback to Form 1):**
   - **Verified Fixed:** L316 now defines $U := \sum_{S' \in Z_B} \operatorname{im} E_S(S') \subseteq W_3$, notes $\dim U \in \{2, 3\}$ from existence of a rank-$2$ matrix, explicitly routes $\dim U = 2$ to **Form 1** (Item 3), and deduces $K(W_3) = K(U) \subseteq \operatorname{span}(e_0, e_1, e_2)$ in the remaining $\dim U = 3$ ($U = W_3$) case.
3. **Defect 3 (`PROOF.md` L325 — Prop 10 `(5a-1B)` $\dim \pi_x(U_2) = 1$ justification):**
   - **Verified Fixed:** L325 now proves $N(S')(\pi_x(u), 0, 0)^T = 0$ and $\pi_x(u)^T S' \pi_x(u) = u^T N(S') u \equiv 0$ on $Z_B$ ($\dim 4$), deducing $\dim \pi_x(U_2) \le 1$, hence $\dim \pi_x(U_2) = 1$ and $\dim(U_2 \cap \operatorname{span}(e_3, e_4)) = 1$, and notes that the dual $(G^T)^{-1}$ of the shear $x_1 \mapsto x_1 - c_0 x_2$ fixes $\operatorname{span}(e_1, e_2)$ pointwise and preserves $K(U_2) \subseteq \operatorname{span}(e_1, e_2)$.
4. **Defect 4 (`PROOF.md` L219, L254, L262, L343 — sign & notation errors):**
   - **Verified Fixed:**
     - `L219`: corrected to `$u(w)^T K_3 = (2 s_{23}, s_{33}, 0)$`.
     - `L254`: corrected to `$G = I_5 - u_2 e_4^T$` (mapping $e_4 + u_2 \mapsto e_4$).
     - `L262`: replaced undefined `b(S') = 0` with *"forcing column $3$ and row $3$ of $N(S')$ to vanish"*.
     - `L343`: parenthetical now includes `$(B_4)_{34} = 0$` alongside `$X_{30} = X_{34} = (B_4)_{30} = 0$`.
5. **Defect 5 (`notes/check-check-2.py` mutation bug & missing checks):**
   - **Verified Fixed:** Removed the in-place `B4[3, 0] = 0` mutation (`L751–782` use `.subs(sub_last)` on an unmutated `B4`, so `L780` genuinely checks `B4[3, 0] + X[3, 4]`), and added full exact symbolic assertions for contragredient $G = \operatorname{diag}(1, g, (g^T)^{-1})$ preserving $K$ (`L628–644`), Proposition 9 Subcase 4b-ii Step 1 (`L511–524`), and Proposition 10 `(5a-1A)` `L329` ($\dagger$) (`L646–654`), full Case (i) (`L656–683`), full Case (ii) `L338` unique solve from `P_2(E)\mathbf{b}` (`L694–741`), and `L343` `[x_2 x_3 S']`/`[x_1 x_3 S']` at $s_{33}$ (`L743–749`). Re-run exited `0` (`PASS`) with zero floats.
