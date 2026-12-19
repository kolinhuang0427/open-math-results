# Independent Verification Report (`check-3`)

- **Target:** `targets/vontobel-1107.4196-bethe-perm-kernel`
- **Checker:** `check-3` (Flash)
- **Date (UTC):** `2026-12-19T19:01Z`
- **Verdict:** **PASS** (all 3 trivial repairs from Round 1 verified applied at `TARGET.md` L2 and `PROOF.md` L5, L84, L92–104; all core proofs, exact witnesses, Lemma 2.1, Claim 3.1, Lemma 4.1, Parts 1–3, and zero-float `verify.py` verified).

---

## 1. Round 1 Items — Verified Resolved

1. **Rational upper bound on $e$ (`PROOF.md` L84):** Fixed to $\sum_{k=0}^5 \frac{1}{k!} + \frac{1}{720}\sum_{j=0}^\infty \frac{1}{7^j} = \frac{163}{60} + \frac{7}{4320} = \frac{11743}{4320} < \frac{25}{9}$ ($11743 \cdot 9 = 105687 < 108000 = 25 \cdot 4320$), matching `verify.py`.
2. **Section number in `arXiv:1107.4196v3` (`TARGET.md` L2, `PROOF.md` L5):** Fixed `§VII.B` → `§IX.B` (`\label{sec:perm:kernels:1}`, `\section{Comments and Conjectures}` L6428, `\subsection{Permanent-Based Kernels}` L6496).
3. **Lemma 4.1 boundary nit (`PROOF.md` L92–104):** Restricted proof to $n \ge 3$ ($n = 2$ noted immediate from Lemma 2.1 since $Z = \emptyset$) and updated $\eta_t \to \max_{(p,q)\in P} A(0)_{p,q} = 1$ (since $(3,3) \in P$ for $n \ge 3$).

*(Unverified numerical remark noted: `PROOF.md` L120's parenthetical "`L = 3` already achieves `u^\top K^{(3)}(3) u \approx -0.0207 < 0`" was not verified by zero-float arithmetic and is not needed for Part 2.)*

---

## 2. Primary-Source Statement Check (`CHARTER.md` L15)

- Verified verbatim against `tools/.arxiv_cache/eprint/1107.4196v3.src` (`vontobel_bethe_permanent_final1.tex`, `cor:FBethe:as:function:of:gamma:1` L2750–2781, `lemma:permanent:Bethe:permanent:n:2:1` L4336–4377, `con:Bethe:perm:based:kernel:1` L6507–6525) and `tools/.arxiv_cache/eprint/0908.1769v1.src` (`permanentTR.tex` L569–581, L634–638).
- Exact conjecture quoted verbatim in `TARGET.md` L24–26.
- Complete settlement: `con:Bethe:perm:based:kernel:1` asserts positive definiteness for every positive integer $n$ and every kernel $\kappa$; `n = 1` is trivial ($\mathrm{perm}_{\mathrm{B}}([\theta]) = \theta$), and Theorem 1 disproves it for **every $n \ge 2$** (even for strictly PD, strictly entrywise positive, unit-diagonal kernels, and for the standard Gaussian RBF kernel on $\mathbb{R}^2$).

---

## 3. Independent Zero-Float Verification Script

Wrote `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_vontobel_verify.py` (using only `int` and `fractions.Fraction`, zero floats, zero `ast.Div`, without copying author `verify.py`).

### Raw Output (`check3_vontobel_verify.py`)
```
  [1] Unit-square G_r, Kronecker identity, K_r, u^T K_r u = 4(r-1)(5r-3): PASS
  [2] e partial sum (k<=10) = 9864101/3628800; 163/60 < s10 is True; 1631/600 < 25/9 is True
  [2] Exact rational proof e < 1631/600 < 25/9 (and L135 e < 163/60 + 1/500 < 25/9): PASS (L84 typo 163/60 flagged!)
  [3] Padded G_eps (n=2..5, eps=1/100): unit-diag, pos, PD, min_eig >= 1/(25(1+eps)): PASS
  [4] Part 3 integer witness B, G, det(B)=6, minors, K, v^T K v = -22: PASS
  [5] Normalized correlation kernel scaling check (exact rational squares): PASS

ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).
```

### Author `verify.py` & Zero-Float AST Audit
- `.venv/bin/python -B -W error -u targets/vontobel-1107.4196-bethe-perm-kernel/verify.py` exited `0` with `ALL CHECKS PASSED (ZERO FLOATS)`.
- AST audit: `check3_vontobel_verify.py` has `AST_BAD= []`; author `verify.py` uses zero floats/complex/`ast.Div` (the only `float`/`complex` name tokens are inside its own `check_no_floats_ast()` check on L285 & L288).

*(Note: `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.)*
