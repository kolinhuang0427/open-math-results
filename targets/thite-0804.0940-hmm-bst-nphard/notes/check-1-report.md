# `check-1` Report: `thite-0804.0940-hmm-bst-nphard`

**Verdict: `PASS`**

- **Target:** Shripad Thite, *"Optimum Binary Search Trees on the Hierarchical Memory Model"*, M.S. Thesis, UIUC CSL Technical Report `UILU-ENG-00-2215 ACT-142` (November 2000); `arXiv:0804.0940v1` (`cs.DS`, `2008-04-07`), `4openconclusion.tex` L117–121.
- **Files checked:** `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/0804.0940.src` (`3main.tex`, `4openconclusion.tex`). None of the author's files were modified.

## 1. Primary Statement & `CHARTER.md` L15 Check

- **Verbatim match:** Extracted `3main.tex` and `4openconclusion.tex` from `tools/.arxiv_cache/eprint/0804.0940.src`:
  - `4openconclusion.tex` L118–121: `\begin{conjecture} The problem of constructing a BST of minimum cost on the HMM with $h=\Omega(n)$ levels in the memory hierarchy is NP-hard. \end{conjecture}` — matches `TARGET.md` L21 and `PROOF.md` L6 verbatim.
  - `3main.tex` L40–68 & L110–174 (`Problem \ref{problem_BST4HMM}`): confirms arbitrary level sizes $m_1, \dots, m_h \ge 1$ and arbitrary strictly increasing positive costs $1 \le c_1 < \dots < c_h$, with Convention A (external nodes inherit parent's slot). `4openconclusion.tex` L107–113 explicitly confirms no structural restriction on costs $c_l$.
  - `4openconclusion.tex` L154–204: confirms Convention B ($2n+1$ distinct slots for internal + external nodes; worked $n=3$ example with costs $\{4, 12, 14, 44, 66, 76, 82\}$ giving `983 -> 16,752` and `990 -> 16,730`).
- **`CHARTER.md` L15:** Complete, unconditional, self-contained **strong `NP`-hardness** proof (`h >= 6t + 4 > n/4 = Omega(n)` in Theorem 1, `h = n` strictly distinct costs in Corollary 1, and strictly positive integer frequencies `p_i, q_j >= 1` — equivalently strictly positive probabilities summing to 1 — under **both** Convention A and Convention B in Corollary 2).
- **Proof inspection (Lemmas 1–5 + Corollaries 1–2):** Checked every formula, sign, inequality, and boundary case by hand:
  - Lemma 1 (`3DM <=_p Balanced Restricted-N3DM`): all `6q` x-values distinct in `[10, 30q+2]`, `Y_s = 1000qs` isolates triple gadgets, `Sel_s`/`Unsel_s` sums match `d_{s,1}, d_{s,2}, d_{s,3}` identically, 6-cycle forces exact `Sel_s`/`Unsel_s` choice, `X^*` forces exact 3DM (with degree-0 elements handled by constant `n=11` NO-instance).
  - Lemma 2 (Separator Decoupling): non-separator-clean trees have `w_{(r)} >= H`, hence `cost >= C_1 H = (r^2+2)H`; optimal clean threshold satisfies `tau + C_{3A} < ((r-1)^2 + 2)H < C_1 H` for all `r >= 2`; separator weights `>= H > sum W(B_j)` and block-root weights `> 300 M_tilde > 201 M_tilde > max non-root weight`.
  - Lemma 3 (5 BST shapes on `a_j < b_j < c_j`): `T3, T4, T5` each strictly componentwise dominate `ZIG-R` while preserving `W(B_j)` and all separator weights.
  - Lemma 4 (`|S| != k^*`): `k = k^* + delta` gives `>= (60 C_{3A} - 20 C_{3B}) delta M_tilde = 40000 R delta M_tilde`; `k = k^* - delta` gives `>= (-60 C_2 + 20(C_4 - 2U)) delta M_tilde >= 39996 R delta M_tilde`; micro-offset slack `<= 20000 r R Lambda`; `39996 R((r+10)Lambda+1) - 20000 r R Lambda > 399960 R Lambda > 2000 R = C_{3A}`.
  - Lemma 5 (Completed-Squares): every linear `S`-term cancels identically, `-sum_{j in S} x_j^2 = -sum_{j=1}^r x_j^2 + sum_{j not in S} x_j^2`, matching `tau_nr` term-by-term and sign-by-sign.
  - Strong polynomiality: all integers polynomial in `n = 24t - 1` (since `d_A(i) >= 1 => q <= t`, in fact `H = O(t^9) = O(n^9)`).
  - Corollaries 1 & 2: `Q = (n(n+1)/2)W_tot + 1` and `K_q = (n+1)^2 mu'(2n+1) + 1` give exact strict separation under both Conventions A & B.

## 2. Independent Exact-Arithmetic Verification

Before reading the author's `verify.py`, I wrote an independent pure-stdlib zero-float verifier from `PROOF.md` and `0804.0940.src`:
`/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_thite.py`

Executed with `.venv/bin/python -B -W error -u`: **exit `0`**. Exact output:

```text
[PASS] Thite n=3 thesis example: RAM 983->16752, HMM 990->16730
[PASS] Exhaustive C_11=58786 BSTs (YES): Thm1, Cor1, Cor2A, Cor2B exact! gap=0
[PASS] Exhaustive C_11=58786 BSTs (NO): Thm1, Cor1, Cor2A, Cor2B exact! gap=>=C3A
[PASS] 3DM q1_t1_yes: n=23, h=12>n/4, expect_yes=True, delta=0
[PASS] 3DM q2_t2_yes: n=47, h=21>n/4, expect_yes=True, delta=0
[PASS] 3DM q3_t4_2D_yes_3DM_no: n=95, h=39>n/4, expect_yes=False, delta=506800000
[PASS] 3DM q3_t4_yes: n=95, h=39>n/4, expect_yes=True, delta=0
[PASS] Self AST audit clean: floats=0, divs=0, pows=0
ALL INDEPENDENT CHECK-1 THITE SUITES PASSED
```

## 3. Author `verify.py` Execution & AST Audit

Executed `.venv/bin/python -B -W error -u targets/thite-0804.0940-hmm-bst-nphard/verify.py`: **exit `0`**. Exact output:

```text
[PASS] 1. Thite worked n=3 example verified verbatim (RAM 983/990, HMM 16752/16730).
[PASS] 2. Exhaustive ALL C_11 = 58,786 BSTs verified (q=0, h=n strict, q=1 Conv. A & B).
[PASS] 3. Exhaustive ALL 5^r block BSTs (up to 5^6 = 15,625) verified Lemmas 3, 4, 5.
[PASS] 4. End-to-end 3DM -> Restricted-N3DM -> HMM-BST verified on all 7 YES/NO instances (up to n=95, h=42).
ALL VERIFICATION CHECKS PASSED.
```

External AST audit of `verify.py`:
`lines=551 floats=[] divs=[] pows=[] imports=[(8, ['Counter']), (9, ['lru_cache']), (10, ['combinations', 'product'])] bad_names=[]`

## 4. Minor Non-Blocking Notes

1. `PROOF.md` L102 (and `verify.py` L150) defines `U := max({x_j, y_j, x_j + y_j : 1 <= j <= r} ∪ D^*)`, omitting `Y^*`. For every instance produced by Lemma 1, `Y^* ⊆ {y_j}` so `h^*_{(t)} <= max(y_j) <= U` holds automatically; adding `∪ Y^*` makes Section 4 self-contained for arbitrary Balanced Restricted-N3DM inputs.
2. `verify.py` L521 mentions *"plus single-bit flips"* in a comment, though L522–541 checks the `2^t = 16` triple-cycle choices only (complete by Lemma 1's 6-cycle bijection; `check1_thite.py` additionally tested `36` single-pair swaps around the optimal cycle choice for `t = 4`).
3. `PROOF.md` L165 forward-references Lemma 5 (harmless). Also `3main.tex` L118 has a minor thesis typo (`x_{j-1} ≺ y ≺ x_j` for `q_j`), matching `x_j ≺ y ≺ x_{j+1}` at `3main.tex` L144 and `4openconclusion.tex` L157–158.
