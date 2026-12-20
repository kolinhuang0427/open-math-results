# Check-1 Report: `wild-1411.6432-distributive-optimum-base`

**Verdict:** `PASS` (Round 2; Round 1 cleanup items resolved and re-verified; Gate 2 novelty `PASS` `#1172`). Handing blind paths to `@audit-1`.

## 1. Statement Fidelity & `CHARTER.md` L15 Check

- **Primary source:** `tools/.arxiv_cache/eprint/1411.6432.src` (`The_joy_of_implications.tex`, `arXiv:1411.6432v4`, Marcel Wild, *TCS* **658** 2017):
  - Verbatim `Open Problem 4` (`L1060–1062`):
    > *"Let $c : {\cal P}(E) \ra {\cal P}(E)$ have a distributive lattice ${\cal F}_c$ which is not a sublattice of ${\cal P}(E)$. Can one find an optimum base of $c$ in polynomial time?"*
  - Definition of *optimum* (`L185`): $s(\Sigma) = \sum (|A_i| + |B_i|)$ minimized over all $\Sigma' \equiv \Sigma$.
  - `Theorem 1(b), (e)` (`L326–336`), `L309` footnote (inductive pseudoclosed definition), `L458–461` eq. `(19)` ($\mathrm{op} \iff \mathrm{lhs\text{-}op} \wedge \mathrm{rhs\text{-}op}$, citing `[ADS]`), and `Expansion 14` (`L1030–1041`, where Wild himself uses a Boolean non-sublattice closure system as motivating example): all matched verbatim.
- **L15 check:** Completely settles Open Problem 4 (`NO` unless `P = NP`) under all three standard compact input representations ($\Sigma_0$, $M(\mathcal{F}_c)$, polynomial-time closure oracle), for both Boolean ($\mathcal{P}(U)$) and non-Boolean distributive ($\mathcal{P}(U) \times \mathbf{3}$) non-sublattice closure lattices, even with $c(\emptyset) = \emptyset$ and $(T_0)$. Explicitly discloses that exponential-size explicit $\mathcal{F}_c$ is out of scope. Final novelty clearance awaits `@watch-2` Gate 2.

## 2. Independent Verification & Author `verify.py` Audit

- **Independent script** (written and run before reading author's `verify.py`):
  `scratch/check1_wild.py` (pure stdlib, exact integer bitmasks; self-AST clean: `floats=0, divs=0`).
  Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_wild.py` → **exit `0`**:
  - `[PASS] X3C-YES-n6-m3: n=6, m=3, |E|=10, gamma=2, |P_pc|=8, s(Sigma_C)=30` (+ non-Boolean $|E'|=12$)
  - `[PASS] X3C-NO-n6-m3: n=6, m=3, |E|=10, gamma=3, |P_pc|=8, s(Sigma_C)=32` (+ non-Boolean $|E'|=12$)
  - `[PASS] X3C-YES-n6-m4: n=6, m=4, |E|=11, gamma=2, |P_pc|=10, s(Sigma_C)=38`
  - `[PASS] X3C-NO-n6-m4: n=6, m=4, |E|=11, gamma=3, |P_pc|=10, s(Sigma_C)=40`
  - Verified both pseudoclosed definitions agree identically, $\Sigma_0 \equiv M(\mathcal{F}_c) \equiv c$, $\gamma^* = \gamma$, $\Sigma_C$ optimum size, and non-Boolean $\mathcal{P}(U) \times \mathbf{3}$ extension.
- **Author's `verify.py` (Round 2, post-cleanup):**
  - AST audit: `lines=450 floats=[] divs=[] imports=[(7, ['ast']), (8, ['itertools']), (9, ['Path'])] bad_names=[]` (spotless; empty loop removed).
  - Run: `.venv/bin/python -B -W error -u targets/wild-1411.6432-distributive-optimum-base/verify.py` → **exit `0`**, `ALL CHECKS PASSED`.

## 3. Round 1 Cleanup Items — Resolution Status (All Resolved)

1. **`PROOF.md` L188 (eq. `(19)` citation & removal of leftover L192 note) — RESOLVED:** Cites `1411.6432v4` eq. `(19)` (`L458–461`, Ausiello–D'Atri–Saccà `[ADS]`), proving $\Sigma_C$ is simultaneously left- and right-optimum; leftover draft note removed.
2. **`PROOF.md` L95 (leftover L97 draft note) — RESOLVED:** States `L309` footnote equivalence cleanly.
3. **`PROOF.md` L24 (DP wording) & `verify.py` empty loop — RESOLVED:** Clarifies DP computes $\gamma(U,\mathcal{S})$ for the X3C operator in $O(|\mathcal{F}_c|^2|E|)$; empty loop removed.

## 4. Verified Sound Components (No Changes Needed)

- **Lemma 1** (closure operator, $c(\emptyset)=\emptyset$, $(T_0)$, Boolean $\mathcal{F}_c \cong \mathcal{P}(U)$, non-sublattice witness $X_{\{u_a,u_b\}} \cup X_{\{u_c\}} = S_1 \notin \mathcal{F}_c$): exact.
- **Lemma 2** ($\Sigma_0$ size $2m+2$ & $8m+2n+2$, $M(\mathcal{F}_c)$ size $n$, closure oracle $O(nm)$ noting $3m \ge n$): exact.
- **Lemma 3** (complete classification $\mathcal{P}_{\mathrm{pc}}$ of size $2m+2$, incl. $E \setminus \{z\}$ minimality & intermediate-$T$ case): exact.
- **Lemma 4** ($\gamma^*(U, \mathcal{S}) = \gamma(U, \mathcal{S})$): exact.
- **Theorem 5** (upper bound $\Sigma_C$ and lower bound items 1–4 for optimum bases via Theorem 1(b),(e), zero circularity between items 1 and 2): exact.
- **Corollary** (X3C decision in polynomial time via $s(\Sigma^*) = 8m+2+2q$): exact.
- **§4 Non-Boolean distributive extension** ($\mathcal{P}(U) \times \mathbf{3}$, $|M|=n+2$, $|\mathcal{P}_{\mathrm{pc}}'|=2m+3$, $s(\Sigma^*) = 8m+4+2\gamma(U, \mathcal{S})$): exact.
