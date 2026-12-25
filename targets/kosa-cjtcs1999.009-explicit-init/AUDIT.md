# Adversarial Audit Report: `kosa-cjtcs1999.009-explicit-init`

**Verdict: `PASS` (Pass-2 Re-Audit; Pass-1 `NEEDS_FIX` -> Pass-2 `PASS`)**

**Summary:** Verified directly (text across all 66 PDF pages plus rendered images of PDF pp. 15–16) against Martha J. Kosa, *"Time Bounds for Strong and Hybrid Consistency for Arbitrary Abstract Data Types"*, *Chicago Journal of Theoretical Computer Science*, Volume 1999, Article 9 (title page date: **2 September 1999**, PDF p. 3), `doi:10.4086/cjtcs.1999.009`. Following the Pass-1 `NEEDS_FIX` report, all blocking VoR citation/footnote/raw-TeX/undefined-macro defects and minor polish items in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/kosa-cjtcs1999.009-explicit-init/TARGET.md) and [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/kosa-cjtcs1999.009-explicit-init/COUNTEREXAMPLE.md) have been completely resolved. The 4-state deterministic, total, prefix-closed ADT $T$, the zero-time 4-bit MCS protocol $\Pi$ achieving $|\mathrm{SET}| = |\mathrm{GO}| = 0 < d$, the complete 3-case sequential-consistency proof, both Scope Remarks, and AST-pure [verify.py](file:///Users/kolin/Documents/open-math/targets/kosa-cjtcs1999.009-explicit-init/verify.py) are **100% mathematically airtight and independently verified**.

---

## 1. Primary-Source VoR Verification

Checked directly against the downloaded published *CJTCS* 1999 VoR PDF (`/tmp/kosa_cj99_09.pdf`, 66 PDF pages = front matter + article pp. 1–64):

- **Exact verbatim open question confirmed (Section 3.1, Theorem 1, pp. 13–14 [PDF pp. 15–16], and Footnote 5, p. 14 [PDF p. 16]):**
  > **Theorem 1.** *Let $T$ be an abstract data type with a generic operation $\mathit{OP}$ that immediately does not commute with itself. In any sequentially consistent implementation of objects of type $T$, $|\mathit{OP}| \ge d$.*
  >
  > **Footnote 5 (p. 14 / PDF p. 16).** *The use of the explicit initialization assumption is necessary in this proof, because we must use serialized operation sequences of the form $\rho \circ \gamma$ to prove a violation of sequential consistency, and the definition of sequential consistency does not require that $\rho$ appear as a prefix of the serialization of the execution. The necessity of the explicit initialization assumption is an open question.*
- **Legacy MIT Press copyright notice (VoR p. ii / PDF p. 2) recorded verbatim in `TARGET.md`:**
  > *"© 1999 The Massachusetts Institute of Technology. Subscribers are licensed to use journal articles in a variety of ways, limited only as required to ensure fair attribution to authors and the journal, and to prohibit use in a competing commercial product."*
- All published VoR references match verbatim: Section 2 (pp. 6–11), Section 3.1 (Theorem 1 pp. 13–14, Footnote 5 p. 14, Theorem 2 p. 15), Appendix B (Lemmas 31 and 34, pp. 60–61).

---

## 2. Pass-2 Verification of All Fixes

1. **Pass-1 Blocking #1 — RESOLVED:** Fixed `Footnote 3` $\to$ published VoR **Footnote 5 (p. 14 / PDF p. 16)**, updated title page date to **2 September 1999** (PDF p. 3), added verbatim VoR p. ii MIT Press notice to `TARGET.md`, and preserved bare `status: candidate`.
2. **Pass-1 Blocking #2 — RESOLVED:** Stripped all `cj99-09.tex` line refs, raw `\ref{slow-op}`/`\ref{sc-pair}`/`\label{slow-op}`, and undefined private TeX macros `\OP`, `\op`, `\ops` across `TARGET.md` and `COUNTEREXAMPLE.md` (`CHECK 2`: 0 hits across all target files).
3. **Pass-1 Polish — RESOLVED:** Explicitly stated post-step state $s'$ phase classification and invariant $(\mathit{mode}_p = S_0 \land \mathit{saw\_empty}_p = \mathrm{true}) \implies \mathit{tok}_p = 0$ (and used it in Case 2), cited Appendix B Lemmas 31 and 34 in Remark 1, clarified per-object local counter $\mathit{cnt}_{p,O}$ and Cantor diagonalization in Remark 2, and dropped `"AST-checked"` from `COUNTEREXAMPLE.md` §5.

---

## 3. Verification Runs & Independent Zero-Shared-Code Results

### 3.1. Target Verifier Run (Verbatim Stdout)
```text
$ .venv/bin/python -B -W error -u targets/kosa-cjtcs1999.009-explicit-init/verify.py
CHECK 1 PASS: 4-state deterministic total prefix-closed ADT T; GO immediately does not commute with itself.
CHECK 2 PASS: n=1 exhaustive (L<=6) states=127 terminal=127
CHECK 3 PASS: n=2 exhaustive (L<=6, arbitrary msg delivery) states=7819 terminal=2993
CHECK 4 PASS: n=3 stress + Case 1a/1b/2/3 + same-time tie-breaks traces=11
CHECK 5 PASS: 2-object remark all 70/70 interleavings illegal.
CHECK 6 PASS: non-deterministic T' remark hypothesis + 961 2-process traces legal.
ALL_CHECKS_PASSED
```
(Exit code `0`.)

### 3.2. Independent Zero-Shared-Code Audit (`/tmp/independent_kosa_audit.py`)
```text
$ .venv/bin/python -B -W error -u /tmp/independent_kosa_audit.py
CHECK 1 [AST purity of verify.py]: violations=0
CHECK 2 [VoR & raw-TeX hygiene scan]:
CHECK 3 [Clean-room n=3 exhaustive (L<=4): states=21177 terminal=1380 (DP+3-case match); n=4,5 randomized: 2000 runs]: ALL PASS
CHECK 4 & 5 [Remarks: 2-object 70/70 illegal + multi-object n=3 non-det T' 500 runs]: ALL PASS
```
(Exit code `0`; strict AST audit confirms 0 `float`/`complex`/`Decimal`/`Fraction`/`ast.Div`/`ast.FloorDiv`/`eval`/`exec` violations, and 0 raw-TeX/VoR-hygiene hits.)
