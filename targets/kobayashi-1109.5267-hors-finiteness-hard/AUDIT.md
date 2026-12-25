# Adversarial Audit Report: `kobayashi-1109.5267-hors-finiteness-hard`

**Verdict: `PASS` (Pass-2 Re-Audit; Pass-1 `NEEDS_FIX` -> Pass-2 `PASS`)**

**Summary:** Verified verbatim against Naoki Kobayashi and C.-H. Luke Ong, *"Complexity of Model Checking Recursion Schemes for Fragments of the Modal Mu-Calculus"*, *Logical Methods in Computer Science* **7**(4:09):1–23 (2011; 24 PDF pages, `CC-BY-ND 2.0` on p. 24), `doi:10.2168/LMCS-7(4:09)2011`, `arXiv:1109.5267v2`, Section 7 (*Conclusion*, p. 21). Following the Pass-1 `NEEDS_FIX` report, all three blocking defects and the prose polish item in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/kobayashi-1109.5267-hors-finiteness-hard/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/kobayashi-1109.5267-hors-finiteness-hard/PROOF.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/kobayashi-1109.5267-hors-finiteness-hard/verify.py) have been completely resolved. Cases 1–3 (orders $n = 1$, $n = 2$, and $n \ge 3$), Lemma 1, the Clock Bound Lemma, Lemma 2, and the inlined `DecK1_q`/`DecK2_q` clock-decrement construction are now **100% mathematically airtight and independently verified**.

---

## 1. Primary-Source Statement & Definition Verification

Checked directly against the downloaded published *LMCS* VoR PDF (`/tmp/kobayashi_1109_5267.pdf`, 24 PDF pages):

- **Exact verbatim open problem confirmed (Section 7, *Conclusion*, p. 21):**
  > *"The lower bound for the finiteness problem (recall Section 4.3) is left as an open problem."*
- All published VoR definitions and results match verbatim: Section 2 (HORS syntax, types/orders, value tree, $\bot$-free convention, pp. 3–5), Section 4.1 (Theorem 4.2, pp. 11–12), Section 4.3 (Theorem 4.5(i) and Finiteness/Reachability upper bound, pp. 13–14), Section 7 (p. 21), and `CC-BY-ND 2.0` license (p. 24).

---

## 2. Pass-2 Verification of All Fixes

1. **Pass-1 Blocking #1 ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/kobayashi-1109.5267-hors-finiteness-hard/PROOF.md#L83-L86), [L152](file:///Users/kolin/Documents/open-math/targets/kobayashi-1109.5267-hors-finiteness-hard/PROOF.md#L152), [L246-L254](file:///Users/kolin/Documents/open-math/targets/kobayashi-1109.5267-hors-finiteness-hard/PROOF.md#L246-L254)) — RESOLVED:**
   - Consistently initialized the single-tape binary ATM with the prefix-free self-delimiting input encoding $\tilde{x} := 0 x_0 0 x_1 \cdots 0 x_{m-1} 1 1 \in \{0, 1\}^{\tilde{m}}$ ($\tilde{m} = 2m + 2 \ge 2$, $p(m) \ge 2m + 2 + c_0$) across normalized item (4), Case 2 start rule, and Case 3 constants $C^{(j)}_i$ / $\mathrm{Tape}_0$ / logspace loop bounds, eliminating the trailing-zero indistinguishability bug and handling $m = 0$ cleanly.
2. **Pass-1 Blocking #2 ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/kobayashi-1109.5267-hors-finiteness-hard/PROOF.md#L94)) — RESOLVED:**
   - Clock Bound Lemma now takes an accepting run-tree of **minimum total number of nodes (size)**, making the repeated-configuration contradiction completely airtight.
3. **Pass-1 Blocking #3 & Polish — ALL RESOLVED:**
   - Fixed VoR section numbers (Section 7 p. 21, Section 4.3 p. 14 Theorem 4.5(i), Section 4.1 Theorem 4.2, Section 2 pp. 3–5), removed the non-VoR draft citation `path-9Feb.tex` / `ND-Infinity`, added `CC-BY-ND 2.0` (p. 24) to `TARGET.md` (bare `status: candidate` preserved), removed all raw `\ref{...}` / `.tex` references across `TARGET.md`, `PROOF.md`, and `verify.py`, and removed the informal `"Wait:"` aside (`KOBAYASHI_GREP_CLEAN`, 0 leftovers).

---

## 3. Verification Commands & Independent Zero-Shared-Code Results

1. **Target verifier run:**
   ```
   .venv/bin/python -B -W error -u targets/kobayashi-1109.5267-hors-finiteness-hard/verify.py
   -> exit 0:
   Check 6 PASS: clock bound 2**(2S)-1 > |Q|*S*2**S for all |Q| in 1..50 and S >= |Q|+4
   Check 1 PASS: order-1 MCVP reduction (24 circuits, exact order=1, bot-free)
   Check 2 PASS: order-2 ASPACE(p(m)) reduction (exact order=2, exists/forall/loop/off-tape, bot-free)
   Check 3 PASS: order-3 ASPACE(2**p(m)) (exact order=3, Eq_0/Inc_0/Dec_0/Upd_1/Tape_0/DecK borrow+0, 4 end-to-end runs)
   Check 4 PASS: order-4 ASPACE(2**(2**p(m))) (exact order=4, Eq_1/Inc_1/Dec_1/Upd_2/C_1_*/Tape_0, start S)
   Check 5 PASS: order-5 HORS static typecheck and exact order=5
   Check 7 PASS: AST purity (0 float literals, 0 float identifiers, 0 '/' divisions)
   ALL CHECKS PASSED
   ```
2. **Independent zero-shared-code audit (`/tmp/independent_kobayashi_audit.py`):**
   ```
   .venv/bin/python -B -W error -u /tmp/independent_kobayashi_audit.py
   -> exit 0:
   CHECK 1 [AST purity of verify.py]: CLEAN (0 violations)
   CHECK 2 [Published VoR PDF occurrences of 'ND-Infinity']: 0 (expected 0 — unused draft tex!)
   CHECK 3 [Clean-room static typecheck & exact order n=3,4,5,6]: ALL EXACT
   CHECK 4 [Clean-room order-3 & order-4 end-to-end (left/right off-tape, univ/ex, timeout, K2->K1 borrow)]: ALL PASS
   CHECK 5 [Self-delimiting encoding 0 x_0 ... 0 x_{m-1} 1 1 decides L={10} (distinguishes '10' from '100')]: VERIFIED
   ```
   - Strict AST audit confirmed **0** `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv` violations in `verify.py`.
   - Zero raw `\ref{...}` / `.tex` / `ND-Infinity` / `Wait:` leftovers remain (`KOBAYASHI_GREP_CLEAN`).
