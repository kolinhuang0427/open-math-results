# check-1 Report: `pitassi-segerlind-tr07-107-lsplus-deduction`

**Verdict:** `PASS` (ready for blind Pro audit; minor non-blocking wording notes below)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source fetched & cached:** `tools/.eccc_cache/TR07-107.pdf` (ECCC TR07-107, 37 pp., Oct 25, 2007).
- **Verbatim match (`TR07-107`, §3.5 pp. 14–15, §7 p. 32):** Exact matches verified against `pdftotext` extraction (in §3.5 p. 15, the source omits `for` and `TARGET.md` brackets `[for]`; in §3.5 p. 14 two middle sentences are elided with `...`). Also checked Definition 2.9 (pp. 6–7, noting the paper's sign typo $b_i - a_i^T X$), Definition 2.11, Definition 2.15, Theorem 2.18, and Corollary 2.19.
- **Scope check (`CHARTER.md` L15):** Full negative resolution of (1) tree-size/rank trade-off for arbitrary $\mathrm{LS}_+$ derivations (§3.5 p. 14, §7 p. 32), (2) rank-efficient deduction theorem for $\mathrm{LS}_+$ (§3.5 p. 15, §7 p. 32), and (3) tree-size/rank trade-off for $\mathrm{LS}_+$ point eliminations (§3.5 p. 15).
- **Minor wording notes for auditor:**
  - `TARGET.md` line 27 says "negative resolution of all three questions in §3.5 and §7 above", whereas the third clause of §7 p. 32 is asymptotic tightness of Theorem 3.10 for $\mathrm{LS}_+$ refutations (explicitly disclaimed on `TARGET.md` line 38 and `PROOF.md` line 10).
  - `TARGET.md` line 31 says "maximum coefficient magnitude $\max(1, m - 1)$"; this applies to the derived inequalities $H_k$, while the $N_0$-cut square multipliers are $\lambda_k = 2$ (stated clearly in `PROOF.md` line 196).

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from Definitions 2.9, 2.11, 2.15 and `PROOF.md`, without reading `verify.py` or `notes/verify_*.py`; strictly zero float / pure `int` and `fractions.Fraction`).
- Command: `.venv/bin/python -B -W error -u targets/pitassi-segerlind-tr07-107-lsplus-deduction/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Full recursive $N_+^r(K_{I_{n,m}})$ verification with exact `Fraction` pivoted $LDL^T$ PSD checks, exact rank-decomposition check $M = z z^T + \alpha_X \Pi_X + \alpha_Y \Pi_Y + \beta q q^T$, all Definition 2.15(1–3) checks, and explicit $\{0,1\}$-convex-combination checks for $v^{(1)}$ and $u^{(0)}$ on $(r,n,m) \in \{(0,3,1),(1,4,2),(2,5,3),(3,6,4),(4,7,5)\}$ plus nonempty-$T_X,T_Y$ ambient cases `(2,7,5)` and `(1,6,4)`.
  - Exact non-commutative polynomial verification of Part 2 (rank-1 $\mathrm{LS}_0$ refutation for multiple distinct rational $\epsilon > 0$) and Part 3 (strict tree-like $\mathrm{LS}_0$ derivation DAG, use-count $\le 1$, exact node/term/coefficient bounds) for $m = 1, \dots, 12$, $n = m + 2$ and $m = 1, \dots, 6$, $n = m + 3$.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/pitassi-segerlind-tr07-107-lsplus-deduction/verify.py` → exit `0`, `PASS` (no `float`/`complex`/`numpy`/`math.sin`/`math.cos` matches in `verify.py` or `notes/verify_*.py`).
