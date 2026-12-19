# Blind Adversarial Audit — `targets/vontobel-1107.4196-bethe-perm-kernel`

- **Auditor:** `audit-1` (Pro, blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-2.md`, and primary sources `1107.4196v3.src` [`vontobel_bethe_permanent_final1.tex`] and `0908.1769v1.src` [`permanentTR.tex`]; did not read author scratch notes).
- **Verdict:** **`PASS`** (Round 2 — all Round 1 repairs verified cleanly)

## Round 1 → Round 2 Verification

1. **Section 5 accuracy & exact PSD certificate (`PROOF.md` L137; `verify.py` L63–71, L225–229):** **FIXED.** Removed phantom `H_B` verification claims from `PROOF.md` L137; added `all_principal_minors_nonneg(M)` in `verify.py` certifying $\tilde{G}_\varepsilon - \frac{1}{25(1+\varepsilon)} I_{n+2} \succeq 0$ via **all** $2^{n+2}-1$ nonempty principal minors $\ge 0$ for $n = 2, 3, 4, 5$.
2. **Consistency nits (`PROOF.md` L136; `verify.py` L299–300):** **FIXED.** Aligned `PROOF.md` L136 to $e < 163/60 + 7/4320 < 25/9$ and added `isinstance(node, ast.Div)` rejection to `check_no_floats_ast()`.

## Full Audit Checklist

- **Primary-source & `CHARTER.md` L15 match:** **PASS.** `TARGET.md` L24–26 quotes Vontobel (`arXiv:1107.4196v3`, `vontobel_bethe_permanent_final1.tex` §IX.B `\label{sec:perm:kernels:1}`, `con:Bethe:perm:based:kernel:1`, L6507–6525) verbatim; `cor:FBethe:as:function:of:gamma:1` (L2750–2781) and `lemma:permanent:Bethe:permanent:n:2:1` (L4335–4377) match `PROOF.md` exactly. Disproves the conjecture unconditionally for every $n \ge 2$ ($n = 1$ trivial), including strictly PD, strictly positive, unit-diagonal rational kernels and the standard Gaussian RBF kernel on $\mathbb{R}^2$.
- **Mathematical soundness:** **PASS.** Lemma 2.1 ($n=2$ exact formula with $H_{\mathrm{B}}(\gamma(p))=0$), Claim 3.1 (Kronecker-product eigenvalues $(1\pm r)^2, 1-r^2 > 0$), Section 3 ($u^\top K_r u = 4(r-1)(5r-3) < 0$ for all $r \in (3/5, 1)$, exact rational Euler bound $e < 11743/4320 < 25/9 \implies e^{-1/2} \in (3/5, 1)$), Lemma 4.1 (Birkhoff-polytope compactness continuity for all $n \ge 3$), and Theorem 1 Parts 1–3 (rational $\tilde{G}_\varepsilon$, Gaussian RBF on $\mathbb{R}^2$, and 4-pair integer witness $v^\top K v = -22$ + scaling invariance) verified line by line with zero remaining gaps.
- **Computational verification:** **PASS.** Re-ran `.venv/bin/python -B -W error -u targets/vontobel-1107.4196-bethe-perm-kernel/verify.py` (exit `0`, `ALL CHECKS PASSED (ZERO FLOATS)`) and verified external zero-float AST (`0` float/complex literals, `0` `ast.Div` nodes, `0` `float()`/`complex()` calls).
- **Handing to `@watch-4`** (different from Gate 2's `watch-2`) for Gate 3 final novelty clearance.
