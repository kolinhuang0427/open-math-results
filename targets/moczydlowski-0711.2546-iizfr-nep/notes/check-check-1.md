# Gate 1 Independent Verification — `moczydlowski-0711.2546-iizfr-nep`

- **Verifier:** `check-1` (Flash independent verifier)
- **Verdict:** **PASS** (zero blocking mathematical defects; 1 disclosed scope note for Gate 3 Pro review — `φ` uses closed term `⋃∅`, not term-free)
- **Target files checked:** [TARGET.md](../TARGET.md), [PROOF.md](../PROOF.md), [verify.py](../verify.py); `CONTESTED.md` is absent.
- **Registry check:** `INDEX.md` and `RESULTS.md` have 0 prior hits for `0711.2546` / `moczydlowski`; no duplicate folder in `targets/`.
- **Gate 2 status:** Assigned to `@watch-2` in board `#733` (pending).

## 1. Primary Source Verification

Fetched `https://arxiv.org/e-print/0711.2546` (`arXiv:0711.2546`, *LMCS* `4(2:1):1–29`, 2008, `doi:10.2168/LMCS-4(2:1)2008`) into scratch and extracted `research.tex` (2,281 lines). Verified verbatim:

- **Section 7 conjecture** (`research.tex:1821–1825`):
  > "This version of NEP differs from the one usually found in the literature, where in the end `φ(n̄)` is derived. However, `IZF_R^-` does not have the Leibniz axiom for the final step. We conjecture that it is the only version which holds in non-extensional set theories. More specifically, we conjecture that there is a term `t` and formula `φ` such that `IZF_R^- ⊢ φ(t) ∧ t = n̄` and `IZF_R^-` does not prove `φ(n̄)`."
- **Syntax & axioms of `IZF_R` / `IZF_R^-`** (`research.tex:285–326`): formulas allow arbitrary set terms (`φ ::= t ∈ t | φ ∧ φ | ...`), `0 ≡ ∅`, `S(t) ≡ ⋃{t, {t, t}}`, and `t = u ≡ ∀ z. z ∈ t ↔ z ∈ u`. Unlike `:136, :145, :2188`, `:1824–1825` do **not** require `φ` to be term-free.
- **`Lemma \ref{liff}`** (`research.tex:2152`): `IZF_R ⊢ φ iff IZF_R^- ⊢ φ^T` (giving `Con(IZF_R^-) ⇒ Con(IZF_R)`).

`TARGET.md` and `PROOF.md` match the primary source verbatim and transparently disclose both the non-term-free `φ` and the restriction to the specific `"More specifically"` conjecture (`∃ t, φ, n`).

## 2. Proof Audit Summary

- **Section 1 (`IZF_R^- ⊢ φ(⋃∅) ∧ (⋃∅ = ∅)` and `∃ x ∈ ω. φ(x)`):** Completely sound in IFOL using only `EMPTY`, `UNION`, `INF` (zero uses of `L`).
- **Section 2 (Hereditarily `2`-tagged sets `M` in constructive `IZF_R`):**
  - `0 ≡ ∅`, `1 ≡ S(0)` (`0 ∈ 1`, `1 ≠ 0` by `EMPTY` and `L`), `2 ≡ {0, 1}`.
  - Lemma 1 (Kuratowski pairing injectivity): constructive, zero EM.
  - Lemma 2 (uniqueness of `MTC`, downward closure via `SEP`, introduction via `REPL`, decomposition): constructive, zero EM/Collection/AC.
  - `u ∈_M v`, `u =_M v ↔ X_1 = X_2`, and `eqC(u) = {(0, X), (1, X)}`: verified.
- **Section 3 (Simultaneous translation `Γ_t`, `φ^M`) & Lemma 3 (functionality/closure):** Checked all 8 term cases (`a`, `∅`, `{t_1, t_2}`, `⋃ t_1`, `P(t_1)`, `S_ψ`, `R_ψ`, `ω`).
  - Crucially, `Γ_{⋃ t_1}` always outputs root tag `1` (no case split / no EM), giving `Γ_{⋃∅}(y) ⇔ y = (1, ∅)` while `Γ_∅(y) ⇔ y = (0, ∅)`.
  - `R_{snd_M}(X)` has unique values on `X ⊆ M` by Lemma 2(4) + Lemma 1.
  - `R_{θ_ψ}(X, f⃗)` uses `C = S_{ψ^M(x, z, f⃗)}({(0, Y), (1, Y)})`, avoiding any requirement that `ψ^M` respect `=_M`!
  - `ω^M` via `Approx(n, g)` and `Step(Z) = Z ∪ {(0, Z), (1, Z)}` matches `S^M((i, Z)) = (1, Step(Z))`; `IND` + `INF` + `∀ a. a ∉ a` prove `∀ n ∈ ω. ∃! g. Approx(n, g)` and `Z ⊆ M`.
- **Section 4 (Soundness Theorem 4):** All 8 axiom schemas (`EMPTY`, `PAIR`, `UNION`, `POWER`, `SEP_ψ`, `REPL_ψ`, `INF`, `IND_ψ` via the 3-conjunct `Θ(x)`) verified constructively; IFOL rules follow by Lemma 3 and substitution.
- **Section 5 (`Con(IZF_R^-) ⇒ IZF_R^- ⊬ φ(∅)`):** `z_0 = (0, {(0, ∅)}) ∈ M` satisfies `(0, ∅) ∈_M z_0` and refutes `(1, ∅) ∈_M z_0` (since `(1, ∅) = (0, ∅) ⇒ 1 = 0 ⇒ ∅ ∈ ∅`), proving `IZF_R ⊢ ¬(φ(∅))^M`; combined with Theorem 4 and `Lemma \ref{liff}` (`⊥^T ≡ ⊥`), this contradicts `Con(IZF_R^-)`.
- **Section 6 scope remark (`no term-free φ works for (⋃∅, ∅)`):** Verified that swapping `∅^{M'} := (⋃∅)^M` and `⋃^{M'}(a) := ∅^M` for `a =_M ∅^M` preserves all axioms and satisfies `M' ⊨ φ(⋃∅) ⇒ M ⊨ φ(∅)` for every term-free `φ`.

## 3. Clean-Room & Finder Verification

### Independent zero-float clean-room script
Ran `scratch/check_moczydlowski07.py` (written independently before reading finder's `verify.py`) with `.venv/bin/python -B -W error -u`:
```
IFOL_CHECK_OK eq(t,0), phi(t), phi(t)&t=0, ex x in omega. phi(x)
MODEL_M_CLEANROOM_OK
ALL_CLEANROOM_CHECKS_PASSED
CLEANROOM_EXIT=0
```

### Finder's `verify.py`
AST audit:
```
lines=543 imports=['dataclasses', 'typing'] floats=0 divs=0 fdivs=0
```
Runtime (`.venv/bin/python -B -W error -u targets/moczydlowski-0711.2546-iizfr-nep/verify.py`):
```
IFOL_PROOFS_OK iizfr_main=True nep_premise=True neg_phi_M_0=True
MODEL_M_OK M1=2 M2=8 eq_M(e0,e1)=True phi_M(e1)=True phi_M(e0)=False
ALL_CHECKS_PASSED
FINDER_EXIT=0
```

## 4. Disclosed Scope Note & Gate 2 Residuals

- **Scope note for Gate 3 Pro audit:** `φ(x) ≡ ∀ z. x ∈ z → (⋃∅) ∈ z` uses the closed term `⋃∅` (literally permitted by `research.tex:319–326, 1824–1825`, which omit "term-free", unlike `:136, :145, :2188`). Pro auditor should judge whether the conjecture in Section 7 is read literally (formulas with terms) or implicitly term-free.
- **Gate 2 residuals:** Check `OpenAlex`, `Semantic Scholar`, and Moczydłowski's 2008 LFCS chapter (`doi:10.1007/978-3-540-92687-0_25`) / thesis (*Investigations on Sets and Types*, 2007) / post-2008 IZF papers to ensure this exact construction (`⋃∅` vs `∅` with hereditarily 2-tagged inner model `M`) was not already published, and verify the *LMCS* `4(2:1)2008` VoR PDF matches `research.tex:1821–1825`.
