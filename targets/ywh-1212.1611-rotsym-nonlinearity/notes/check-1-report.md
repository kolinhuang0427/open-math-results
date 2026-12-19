# check-1 Report: `ywh-1212.1611-rotsym-nonlinearity`

**Verdict:** `PASS` (Gate 2 PASS #165; ready for blind Pro audit; note prior-art flag `Yang–Hong–Xu, AIMS Math. 5(5):4581–4595 (2020)` already proved $5 \le l \le 7$, leaving all $l \ge 8$ open — `PROOF.md` settles all $l \ge 5$, hence all open $l \ge 8$!)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1212.1611/main.tex` (`arXiv:1212.1611v2`, ll. 120–133, 668–687).
- **Verbatim match:**
  - Definition of $F_{l, e}^n$, $\widehat{f^n}(c^n)$, $\operatorname{wt}$, and $N_{f^n}$ (ll. 120–133, 669–674): exact match with `TARGET.md` and `PROOF.md`.
  - Conjecture 4.1 (`\label{con}`, ll. 681–683): exact word-for-word match with `TARGET.md` line 22.
- **Scope check (`CHARTER.md` L15):** Full affirmative settlement for ALL integers $l \ge 5$, $e \ge 1$, and $n \ge 1$ with $n \nmid e$ (under both linear and affine definitions of nonlinearity; also discloses the degenerate $n \mid e$ linear case where $F_{l,e}^n = \sum x_i$, $N = 0 \neq 2^{n-1} = \operatorname{wt}$, and notes $n \nmid e$ is implicit in Conjecture 4.1 — auditor should verify `main.tex` Theorem 1.2 for $l=4$). Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `main.tex` & `PROOF.md` without reading `verify.py`; strictly zero float / pure `int` and `fractions.Fraction`).
- Command: `.venv/bin/python -B -W error -u targets/ywh-1212.1611-rotsym-nonlinearity/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Lemma 1: exact rational $(2/\rho_l)^{l-1} < 3/2 < \rho_l$, recurrences $S_m = g_{m-1} - S_{m-1}$ & $g_m = 2g_{m-1} - 2S_{m-l}$, growth bounds ($l = 5 \dots 15, m = 0 \dots 40$), and brute-force open-chain verification ($l \le 7, m \le 10$).
  - Lemma 2 & Step 2: exact `Fraction` evaluation of $\Sigma_5 = \frac{13}{64} + \frac{16384}{70875} + \frac{1073741824}{125581640625} < \frac{46}{100} < \frac{1}{2}$, $\Sigma_l < \frac{33}{84} < \frac{1}{2}$ ($l = 6 \dots 30$), $\rho_l^{-(p+1)} \le 2^{-p}$, and $6l - 4 < 2^l$ ($l = 5 \dots 100$).
  - Lemma 3: exhaustive FWHT checks of $|h(a)| \le g_m$ (strict for $a \neq 0, m \ge l$), $|S_{L/R}(a)| \le c_l g_m$, $|U(a)| \le c_l^2 g_m$ ($l=5, m \le 10$; $l=6, m \le 9$).
  - Cyclic Conjecture 4.1 + Step 5 exact bounds: 166 `(l, n, e)` instances ($l = 5, 6, 7$; $2 \le n \le 12, 11, 10$; all $e \in \{1, \dots, n\}$ incl. $\gcd(e, n) > 1$ and $n \mid e$ degenerate linear edge case).

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/ywh-1212.1611-rotsym-nonlinearity/verify.py` → exit `0`, `ALL VERIFICATION CHECKS PASSED` (`KW: []`).
