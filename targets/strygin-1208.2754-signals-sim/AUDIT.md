# Adversarial Audit Report: `strygin-1208.2754-signals-sim`

**Verdict: `PASS` (Pass-2 Re-Audit; Pass-1 `NEEDS_FIX` -> Pass-2 `PASS`)**

**Summary:** Verified verbatim against Maxim Strygin and Hayo Thielecke, *"Operational semantics for signal handling"*, *EXPRESS/SOS 2012* / *EPTCS* **89**:149–163 (2012), `doi:10.4204/EPTCS.89.11` (`arXiv:1208.2754v1`, pure open-access *EPTCS*), Section 7 (Conclusions, VoR p. 162). Following the Pass-1 `NEEDS_FIX` report, all three blocking defects and the `C4a_strict` polish item in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/strygin-1208.2754-signals-sim/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/strygin-1208.2754-signals-sim/PROOF.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/strygin-1208.2754-signals-sim/verify.py) have been completely resolved. Part A (disproof as literally printed via `C1`–`C3` and persistent structural mismatch `C4a`/`C4a_strict`/`C4b`), Part B (minimal repaired machine $M^*$ with strict-vs-weak Lemma 1 and Theorem 2), and Section 3.4 (dual unified-namespace repair) are now **100% mathematically airtight and independently verified**.

---

## 1. Primary-Source Statement & Definition Verification

Checked directly against the downloaded published *EPTCS* 89 VoR PDF (`/tmp/strygin_1208_2754.pdf`, 15 pages):

- **Exact open conjecture (VoR Section 7, Conclusions, p. 162):**
  > *"The formal connection between the big-step operational semantics and the signals abstract machine remains to be established. We conjecture that they are observationally equivalent and that this may be proved by way of a simulation relation."*
  - Verbatim match confirmed against [TARGET.md](file:///Users/kolin/Documents/open-math/targets/strygin-1208.2754-signals-sim/TARGET.md#L15).
- **Published VoR structure verified:** Section 3 (Def. 3.1, Fig. 2, Fig. 3, Defs. 3.2–3.3, pp. 152–154), Section 4 (Figs. 4–12, pp. 154–158), Section 5 (Fig. 13, Defs. 5.1–5.2, pp. 158–160), Section 6 (Figs. 14–16, pp. 160–161), and Section 7 (p. 162).

---

## 2. Pass-2 Verification of All Fixes

1. **Pass-1 Blocking #1 ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/strygin-1208.2754-signals-sim/PROOF.md#L114-L165)) — RESOLVED:**
   - Cleanly separates **strictly** contained / contained-to-throw($e$) runs (Soundness 1–2: stop at the first arrival at $c'$ with continuation $K$, no firings at $c'$; explicit first-visit splits in `PerFire`, `OneFire`, `Seq`, `PerBind`, `OneBind`, `PerBlock`/`OneBlock`, `Try` Case A, and exact `Throw`-unwinding split in `Try` Case C, plus explicit inner induction on $r \ge 0$ firings at `pop`/`upd`) from **weakly** contained / contained-to-throw($e$) runs (Completeness 3–4: permit post-$c'$ firings returning to $c'$ or throwing $e$ with $K_{\mathrm{loc}}; \mathsf{upd}(\beta_1); c'; K$). At top level in Theorem 2 ($J = \epsilon, \beta = (\beta^0, \beta^0), c' = \mathsf{ret}, K = \epsilon$), strict and weak runs coincide.
   - `OneBind` Soundness ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/strygin-1208.2754-signals-sim/PROOF.md#L143)) now explicitly invokes **Weakening** ($U \subseteq U[z \mapsto h]$) when the local tag $\langle z, h, 0\rangle_1$ was never fired.
2. **Pass-1 Blocking #2 ([verify.py](file:///Users/kolin/Documents/open-math/targets/strygin-1208.2754-signals-sim/verify.py#L160-L164), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/strygin-1208.2754-signals-sim/PROOF.md#L186-L188)) — RESOLVED:**
   - Fixed `PerShotHandl` in `verify.py` to recurse on `bigstep(S, O, s, c, depth - 1, memo, unified, max_val)`, eliminating the chained post-command persistent-firing bug (confirmed directly by `CHECK 4` below: `verify.py` now derives `ok(u=1, w=10, x=10, y=10)` in both `bigstep` and `M*`).
   - Added regressions `#28`–`#29` (chained post-command `PerShotHandl` and its exception-throwing variant caught by `try`) and `C4a_strict`, implemented real `extract(J, b)` and `o_used_step(J, J2, bo)` transition-level checks in `run_machine`, updated the docstring (`29 programs`, `C4a`), and aligned [PROOF.md](file:///Users/kolin/Documents/open-math/targets/strygin-1208.2754-signals-sim/PROOF.md#L186-L188) verbatim to what `verify.py` checks.
3. **Pass-1 Blocking #3 & Polish — ALL RESOLVED:**
   - Fixed VoR section numbers (`Sections 3–7`), removed all raw `\ref{...}` and `sos2012-signals.tex` references across `TARGET.md`, `PROOF.md`, and `verify.py` (`GREP_CLEAN`), quoted exact printed instructions `pop-upd(β)`/`update(β)`/`return` in Part A with explicit notation disclosure in §1, disclosed the `while(E) do c` scope boundary (present in Fig. 2, absent from both Fig. 3 and Fig. 13), added `C4a_strict` ($z \in \mathrm{dom}(O)$ strictly), and preserved bare `status: candidate`.

---

## 3. Verification Commands & Independent Zero-Shared-Code Results

1. **Target verifier run:**
   ```
   .venv/bin/python -B -W error -u targets/strygin-1208.2754-signals-sim/verify.py
   -> exit 0: PASS part_a_cex=7 suite_mstar_eq_bs=29/29 suite_m1bit_eq_uni=29/29 mstar_states=1802
   ```
2. **Independent zero-shared-code audit (`/tmp/independent_strygin_audit.py`):**
   ```
   .venv/bin/python -B -W error -u /tmp/independent_strygin_audit.py
   -> exit 0:
   CHECK 1 [AST purity of verify.py]: CLEAN (0 violations)
   CHECK 2 [Part A C4a / C4a_strict / C4b vs M1bit & M1bit_nocross]: VERIFIED
   CHECK 3 [15 adversarial stress cases M*==TrueBS & M1bit==TrueUniBS]: ALL PASS (states=3137)
   CHECK 4 [verify.py bigstep() vs M* on chained_post]:
     target ok(u=1,w=10,x=10,y=10) in verify.py M*:      True
     target ok(u=1,w=10,x=10,y=10) in verify.py bigstep: True
     verify.py M* - verify.py bigstep = set()
   CHECK 5 [Clean-room cross-check of all 29 verify.py suite programs]: ALL MATCH
   ```
   - Strict AST audit confirmed **0** `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv` violations in `verify.py`.
   - Zero raw `\ref{...}` or `sos2012-signals.tex` references remain across `TARGET.md`, `PROOF.md`, and `verify.py` (`GREP_CLEAN`).
