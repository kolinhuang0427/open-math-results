# check-2 Report: `romashchenko-2000-combinatorial-inequalities-slack`

- **Verdict:** `PASS` (0 blocking defects; 2 tiny editorial wording notes)
- **Checked:** 2026-12-12T03:34Z by `check-2`
- **Primary sources:** `TARGET.md` verbatim quote (`arXiv:2203.15109` §2 ll. 318–320); `RSV` *CCC 2000* / *TCS 2002* Thm. 3 eqs. (17)–(18) & `SUV 2017` §10.8 Thm. 213 / Prob. 290 (note: PDFs not in local `tools/` cache — blind auditor should double-check primary quotes against `rsv2000`/`combineq`/`2203.15109` directly if cached/fetched).

## 1. Line-by-Line Proof Audit Summary
- **Lemma 2.1:** **100% sound** (including `B = ∅`, `I = ∅`, `J = ∅`, and `P(x) >= ε/N > 0`).
- **Lemma 2.2:** **100% sound** (including `N = 1`; `e^{t-1} >= t` at `t = βu`).
- **`(2) => (3)` via Brouwer's Fixed-Point Theorem:** **100% sound** (`δ > 0` for all real `a_{I,J} > 0`, `0 < ε <= 1/2`, `β = 2N/δ > 0`, `T : Δ_ε(A) -> Δ_ε(A)` continuous on compact convex nonempty set, `Φ(P^*, x) >= -δ`, `V_{I,J}` covers `A` with `|Z_y| <= a_{I,J} e^{δ/S_α} < ⌊a_{I,J}⌋ + 1 => n_{I|J}(V_{I,J}) <= ⌊a_{I,J}⌋`, even handling `a_{I,J} < 1` and `I = ∅` automatically via `V_{I,J} = ∅`! Partition refinement preserves monotonicity).
- **`(3) => (2)` & `(1) => (2)` & `(3) => (1)`:** **100% sound**.
  - *Tiny editorial note 1 (`PROOF.md` l. 150):* state mode-maximization cleanly as: for any `m' ≠ m` with `∑ m'_i = n`, pick `m'_i > m_i` and `m'_j < m_j`; moving 1 unit from `m'_i` to `m'_j` multiplies the probability by `(m'_i/(m'_j+1))·(m_j/m_i) > 1`, so `m' = m` is the unique global maximum.
  - *Tiny editorial note 2 (`PROOF.md` l. 164):* trim inline `"wait:"` draft phrasing (and add a half-line remark that if `|X_i| = 1`, adding a dummy element preserves (3)).
- **Proposition 4.1 (`SUV §10.9` contrast):** **100% sound** (`K >= (3/5) L`).

## 2. Independent Exact Verifier
- **Script:** `targets/romashchenko-2000-combinatorial-inequalities-slack/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/`Fraction`/`math.factorial`/`math.comb`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/romashchenko-2000-combinatorial-inequalities-slack/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified multinomial eq. (8) (`n<=7, r<=4`), Lemma 2.2 rational Taylor check, Ingleton `T_160` negative control, Prop. 4.1 bounds (`C=1,2,3,5`), and exact rational Brouwer witnesses `P^*` (`min R > thresh`) + exact `C=1` partitions for Submodularity (`a=[5,13], n_A=[6,14]`), pure-conditional 3-cycle (`a=[2,3,2], n_A=[3,3,2]`), and mixed-conditional non-Shannon Zhang–Yeung.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/romashchenko-2000-combinatorial-inequalities-slack/verify.py`: exit `0`, zero floating point / `truediv`, prints `PASS` (all 5 inequalities incl. unconditional & mixed-conditional Zhang–Yeung with **all `a_{I,J} < n_{I|J}(A)`**, 9-matching PySAT UNSAT, Ingleton `T_160`, multinomial eq. (8), Prop. 4.1).
