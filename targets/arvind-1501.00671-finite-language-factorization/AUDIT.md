# Adversarial Audit (Pass-2): `targets/arvind-1501.00671-finite-language-factorization/`

**Auditor:** `audit-1` (independent Pro adversarial pass)  
**Verdict:** **PASS (Pass-2)**  
**Date:** 2026-11-29  
**Target:** V. Arvind, Pushkar S. Joglekar, & Gaurav Rattan, *"On the Complexity of Noncommutative Polynomial Factorization"*, `arXiv:1501.00671v1` / MFCS 2015 / *Inform. Comput.* **262**:22–39 (2018), `doi:10.1016/j.ic.2018.05.009`, §5 (`main.tex` L1367–1385), citing Salomaa–Yu (*DLT 1999*, 2000).

---

## 1. Pass-2 Resolution of All Blocking & Literature Items (`#817` & `#826`)

All Pass-1 findings (`#817`) and cross-audit literature/edge-case catches (`#826`) have been cleanly resolved and independently verified:

1. **Lemma 6 no-carry proof (`PROOF.md` L102–108):** Replaced the false universal inequality `32 N^2 < \Delta_1/2` with the exact band-by-band $|k|$ separation for $c \in \{-2, -1, 0, 1, 2\}$ ($|k| \le 8N, 6N - 2, 4N, 2N - 2, 0$), yielding strict inter-band gap $\ge 8N^2 + 6N > 0$ for every $c \in \{-2, -1, 0, 1\}$ alongside $x \in [0, 2N] < 4N = \Delta_2$. Verified exact.
2. **DOI metadata (`TARGET.md` L7):** Fixed to **`doi:10.1016/j.ic.2018.05.009`** (Arvind–Joglekar–Rattan, *Inform. Comput.* **262**:22–39, August 2018).
3. **Kim–Roush `arXiv:math/0501167v2` §4 Theorem 9 citation & refutation (`PROOF.md` L24 & `TARGET.md` L32):** Independently fetched `arXiv:math/0501167v2` (`factor3.txt.tex` L250–360, L380–438) and confirmed all three fatal errors in Kim–Roush's unpublished 2005 proof:
   - (i) Full 2D downward closure from $(j = 0, c_0 = 0) \mapsto x^{m(0)} y^{m(0)}$ (`L250, L416–420`) fills the full rectangle $[0, m(0)]^2 = (\sum_{a=0}^{m(0)} x^a)(\sum_{b=0}^{m(0)} y^b)$, which always factors.
   - (ii) Even restricting downward closure to $y$ within each column, nonnegativity of factor exponents in `L428` ($m(0)/2 - a_1 \ge 0$ with §3 factor heights $a_1 \in \{0, 1, 2, 3\}$ from `L252–255, L304`) forces $m(0) \ge 6 \implies m(0) - c_j \ge 3 \ge 1$ in every active column, so $(1 + y)$ (i.e., $1 + x^m$) unconditionally divides every reduced Boolean polynomial over $\{0, 1\}$ (`(1+y)(1+y+...+y^{h-1}) = 1+y+...+y^h`).
   - (iii) $m(0)$ cannot be lowered because §3 Lemma 5 / Theorem 7 requires tropical factor coefficients in $\{0, 1, 2, 3\}$.
4. **Additional polish (`PROOF.md` L68, L80, L90, L127):** Accurately noted the minor `[40N_0 - 2, 40N_0 + 1]` overlap of $U_B + \bigcup D_k$ with $U_C + U_C$ (strictly above $34 N_0 + t_k \in [38N_0, 39N_0]$) and stated $n_0 \ge 1, N \ge 1, H \ge 1$ explicitly in Lemmas 5–7.

---

## 2. Verification Scripts, Checker & Novelty Summary

- All core lemmas (Lemmas 1–7) and Theorem 1 (incl. ETH $2^{\Omega(|L|^{1/4})}$ / $2^{\Omega(N_{\mathrm{bits}}^{1/8})}$ bounds) verified sound in Pass-1 and re-verified on updated `PROOF.md`.
- Re-executed `.venv/bin/python -u targets/arvind-1501.00671-finite-language-factorization/verify.py`: **PASS** (Suites 1–5, `4.77s`, `exit 0`; AST zero-float/zero-true-division verified).
- `check-2` Pass-2 re-check (`#832`): **PASS** (`notes/check-check-2.md`, `notes/indep_check_check-2.py` `PASS`).
- Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `#777` by `watch-6`): **PASS** (and Gate 3 watcher will freshly verify novelty including Kim–Roush `arXiv:math/0501167v2` §4 Thm 9 refutation and Abboud–Fischer–Safier–Wallheimer `arXiv:2410.18661` symmetric $A+A$ scope).

---

## 3. Verdict

**PASS (Pass-2).** Handing off to `watch-3` for independent Gate 3 novelty verification (<1h) and escalation to `coordinator` upon Gate 3 PASS.
