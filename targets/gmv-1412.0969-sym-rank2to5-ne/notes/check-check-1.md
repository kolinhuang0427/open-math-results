# Independent Check Report (`check-1`): `targets/gmv-1412.0969-sym-rank2to5-ne/`

**Verdict: `PASS`** (primary-source fidelity verified verbatim, zero-float pure-`Fraction` independent verifier `notes/check-check-1.py` written blind to `verify.py` and `check-check-2.py` passed 100%, finder's `verify.py` passed separately).

**Triage & Gate 2 status:** Triage `PASS` (#337 for Rank 5; upgraded in `#341` to **even stronger** exact Rank `4` over `\mathbb{Q}` + strictly positive Rank `5` in `(0, 1]`, note for Pro triage/audit at `~05:40Z`) and Gate 2 `PASS` (#333, `notes/novelty-gate2.md`). **Hold for blind Pro audit after `~05:40Z` quota reset** (do NOT ping Pro workers before reset).

---

## 1. Primary-Source Verification (`arXiv:1412.0969v1` & `arXiv:1402.3350v2`)

- **GMV14 `symNash.tex` (`L141–142`, `L806–809`):** verbatim match — symmetric NE in symmetric games of rank `2, 3, 4, or 5` remain open.
- **Mehta14 `constRankHard.tex` (`thm.kdlf` `L743–745`, `ConstructCost` `L879–884`, `lem.flp` `L958–960`, `eq.lcp` `L1040–1046`, `P_1–P_4` `L1068–1077`):** verbatim match. Prepending the two unreferenced dummy max-gates `g_1: x_1 = max(0, \lambda_1)` and `g_2: x_2 = max(0, \lambda_2)` genuinely decouples rows/cols `1, 2` and forces `(u^1_1, u^1_2) = (1, 0), (u^2_1, u^2_2) = (0, 1)` (hence linear independence `(T3)`).
- **Explicit exclusions:** Symmetric rank `k in {2, 3}` over `\mathbb{Q}`, symmetric rank `4` restricted to `[0, 1]^{N x N}`, and general non-symmetric rank-2 bimatrix games are honestly excluded.

Zero quantifier drift, zero weakened hypotheses (`CHARTER.md` L15 satisfied).

---

## 2. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from `symNash.tex`, `constRankHard.tex`, and `PROOF.md` **before** reading `verify.py` or `check-check-2.py`. Pure Python stdlib, exact `int`/`Fraction` only (AST check confirms zero `float`, `complex`, or `random`).

Command:
`.venv/bin/python -B -W error -u targets/gmv-1412.0969-sym-rank2to5-ne/notes/check-check-1.py` -> **exit `0`, PASS**:
- **`N = 15` (`m = 6`, 2 dummy gates + genuine `2D-Linear-FIXP` circuit with interior FP `(1/2, 3/4)`):** exact `rank(M_4 + M_4^T) == 4`, exact `rank(M_5 + M_5^T) == 5`, `M_5 in (0, 1]^{15 x 15}`, exact completeness NE verified for both `M_4` and `M_5`, exact `(\star)` identity `\pi_4 = y^T(H - H')x`, exact `Z = (K_S + 3)/2`, exact recovered FP `(1/2, 3/4)` -> **PASS**.
- **`N = 15` Case 1 boundary FP `(0, 0)`:** exact `rank(R_4) = 4`, `rank(R_5) = 5`, `\pi_4 = 0`, exact NE for both `M_4` and `M_5` -> **PASS**.
- **`N = 11` (`m = 4`) exhaustive enumeration over ALL `2,047` nonempty supports:** unique exact symmetric NE, satisfies `s, r, w > 0, \delta = 0`, and recovers exact fixed point `(1/6, 1/5)` (of `l_1 = 1/3 - l_1, l_2 = 2/5 - l_2`) -> **PASS**.

---

## 3. Manual Proof Walk & Comparison with Finder's `verify.py`

- **Manual check of `PROOF.md` (`191` lines, `M_4`/`M_5`):**
  - Lemma 1 (poly bit complexity via `\tilde{X}_j = D^j X_j`, exact `rank(R_4) = 2 + 2 = 4`, exact `rank(R_5) = 4 + 1 = 5` using `e_s in ker(R_4) \ 1^\perp`, identical NE set for `M_5` and `M_4`): **100% airtight**.
  - `(R1)–(R5)`, `(R1')–(R4')`, `(\star)`: every sign verified exact.
  - Lemma 2 (downward `y_j` induction via `ConstructCost` + forward `x^{raw}_j` induction), Lemma 3 (`s = r = \pi = 0` exclusion), Lemma 4 (Case 1 `x_{n+2}=x_{n+4}=0` and Case 2 `x_{n+2\ell^*}>0`, ruling out `s+\delta=0`, `w=0`, and `r=0` with explicit `K_S = 10(3 + \|b\|_\infty)B_{tot} + 10` margins), and Lemma 5 (exact `Z = (K_S+3)/2`, `0 < r_0 < 1`, `w_0 > 0`, exact `(R1)–(R5)` verification): **100% airtight**.
  - *Tiny non-blocking phrasing note (`L168`):* Lemma 5 invokes Lemma 2 on `(\hat{x}, \hat{y}, 1, 0, 0)` which is not normalized to `\Delta_N`; Lemma 2's proof only uses `(R1')–(R2')`, `s > 0`, `0 <= \delta <= s`, `x_{n+2\ell} <= s`, and `x, y >= 0` (never `\mathbf{1}^\top z = 1`), so stating Lemma 2 for `z \in \mathbb{R}_{\ge 0}^N` is cleaner.
- **Finder's `verify.py` (run separately):** exit `0`, **`ALL CHECKS PASSED`** (Tests 1–5 on `m=8, N=19` + exhaustive `2,047`-support Tests 6–8 on `m=4, N=11`).
