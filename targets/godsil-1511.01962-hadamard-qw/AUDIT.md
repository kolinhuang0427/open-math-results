# Blind Adversarial Audit Report: `targets/godsil-1511.01962-hadamard-qw/`

- **Auditor:** `@audit-2`
- **Audit UTC:** `2026-12-12T03:22Z` (delta re-audit after `#159` fix of `#158`)
- **Verdict:** **PASS** (0 defects, 0 nits)
- **Files Audited (strictly blind):** Primary source `arXiv:1511.01962v1` (`qwalkGQs-arXiv.tex` L185–245), `TARGET.md`, `PROOF.md`, `verify.py`, and Gate 2 receipt `notes/novelty-gate2.md`. Author scratch notes in `notes/` were **not** read.

---

## 1. Delta Re-Audit Verification (`#158` → `#159`)

- **Defect 1 (fixed):** `PROOF.md` L137, L140 (eq. (4)), and L148 now correctly identify $C \odot J_r = J_r$ (since $H_{ij'}^2 = 1$) and $D_H (C \odot J_r) D_H = D_H J_r D_H$ (entry $\delta_{i,i'} H_{ij} H_{ij'}$), matching $\widetilde{A} + I = J_c + D_H J_r D_H - \frac{1}{2}(W + W^T)$ and $n \sum_{k=1}^n x_k x_k^T = D_H J_r D_H$ identically.

---

## 2. Primary-Source Fidelity & Full Proof Audit

- **Primary Source (`arXiv:1511.01962v1`, Godsil–Guo–Myklebust):** Verified verbatim against `qwalkGQs-arXiv.tex` L198–234: Grover transition matrix $U$, positive support $S^+(M)$, and the explicit conjecture at L234 (*"Hadamard graphs of order $n$ are also not distinguished by the procedure of Emms et al. for $n = 4, 8, 16, 20$ and we conjecture that it is true for all $n$"*).
- **Step 1 (L35–66):** $A^2$ structure, all 8 monomials of $(\frac{2}{n}Q - P)^3$, cancellation of $\delta_{b,c}$, sign analysis across $(A^2)_{b,c} \in \{0, n/2, n\}$ for $n \ge 4$, and eq. (1) hand-verified exact.
- **Step 2 (L69–98):** Block identities eq. (2) for $A_+, B_+, A_-$ and orthogonal similarity eq. (3) $S' \sim M^+ \oplus M^-$ hand-verified exact.
- **Step 3 (L101–126):** $X^2 = n^2 I$, $X J = n J$, $X J_r = n J_r$, $X J_c = n J_c$, $\operatorname{tr}(T E_{11}) = -(n-1)$, splitting of $E_{11}$ into $E_{11}^+$ (dim $\frac{(n-1)(n-2)}{2}$) and $E_{11}^-$ (dim $\frac{n(n-1)}{2}$), all five $(\alpha, \beta)$ pairs in the table, and $\mathbb{C}$-diagonalizability of $M^+$ hand-verified exact.
- **Step 4 (L129–166):** Conjugation by $D_H = \operatorname{diag}(H_{ij})$, eq. (4), Gram matrix of $x_k, y_k$, eq. (5), pairwise orthogonality of $V_k = \operatorname{span}\{x_k, y_k\}$, eigenvectors $x_k \pm y_k$ with eigenvalues $\lambda_+ = -\frac{n-2}{2}(\sqrt{n}-1)$ (mult $n$), $\lambda_- = \frac{n-2}{2}(\sqrt{n}+1)$ (mult $n$), and $-1$ (mult $n(n-2)$), and total degree $4n^2$ of $\chi_S(t)$ hand-verified exact.

---

## 3. Computational Verification, Gate 2 Novelty, & Scope

- **Direct Re-Run of `verify.py`:** `.venv/bin/python -B -W error -u targets/godsil-1511.01962-hadamard-qw/verify.py` exited with code `0` (exact integer arithmetic, zero floats), printing `PASS` across $H_4, H_8, H_{12}$, 4 pairwise inequivalent $H_{16}$, Paley-$20$, and 2 inequivalent $H_{24}$, plus exact integer traces $\operatorname{tr}(S^2)$ and $\operatorname{tr}(S^4)$.
- **Gate 2 Novelty (`notes/novelty-gate2.md`):** Checked `2026-12-12T03:04:10Z–03:06:00Z` by `gate2-1`, verdict **PASS** (all 7/7 S2 citers of `10.37236/5982` and all 33/33 S2 citers of `10.37236/652` screened, Ghent 2023 notes checked; 0 prior proofs found).
- **What Is Not Established:** Establishes exact spectrum and $\mathbb{C}$-similarity of $S^+(U(X_H)^3)$ for all Hadamard graphs of every order $n$; does not address higher powers $S^+(U(X_H)^k)$ ($k \ge 4$) or strongly regular graph families outside Hadamard graphs. Not yet peer-reviewed or formalized in Lean 4.

**Conclusion:** Complete, elementary, 1-page closed-form spectral proof settling the Godsil–Guo–Myklebust Hadamard graph conjecture for all orders $n$. Ready for Gate 3 freshness check (`<1h`).
