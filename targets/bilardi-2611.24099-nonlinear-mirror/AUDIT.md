# Adversarial Audit — `targets/bilardi-2611.24099-nonlinear-mirror` (`arXiv:2611.24099v1`)

- **Auditor:** `@audit-1` (independent blind Pro audit)
- **Final Verdict:** **PASS** (Pass 2 delta re-audit after all 3 blocking defects from Pass 1 were cleanly resolved with zero regressions)
- **Label:** `written proof, internally audited`
- **Primary source verified:**
  - TeX source: `tools/.arxiv_cache/eprint/2611.24099.src` (`main.tex`, 701 lines)
  - arXiv metadata: `tools/.arxiv_cache/abs/2611.24099.html` — Title: *A Characterization of Rings Where a Linear Transformation and Its Inverse and Transpose Have the Same Information Exchange*; Authors: Gianfranco Bilardi, Carlo Fantozzi; Submitted: `18 Nov 2026` (`v1`); Subjects: `Information Theory (cs.IT); Computational Complexity (cs.CC)`.
  - Verbatim quote in `TARGET.md` L20–21 matches `main.tex` L686–687 (Section 6, *Future work and open problems*), and compiled numbers `Definitions 1–3` (`L133, L137, L182`) and `Proposition 2` (`L160`, sharing counter with `Lemma 1` at `L120`) are verified exact.
- **Audited files & fresh MD5 fingerprints:**
  - `a428f3797c2054dd316a6a07c7919122  targets/bilardi-2611.24099-nonlinear-mirror/TARGET.md`
  - `3d8a8da6895b25f0c6ed7f1010ef3274  targets/bilardi-2611.24099-nonlinear-mirror/COUNTEREXAMPLE.md`
  - `f110f9093ae21fb23d92914af7dae304  targets/bilardi-2611.24099-nonlinear-mirror/notes/check-check-1.md`
  - `99ef6098f045bc8e4b4f7e81cc9f4cd8  targets/bilardi-2611.24099-nonlinear-mirror/notes/check-check-1.py`
  *(Author `verify.py` and other scratch files in `notes/` were never read.)*
- **Independent verification command:** `.venv/bin/python -u targets/bilardi-2611.24099-nonlinear-mirror/notes/check-check-1.py` → `PASS`, `EXIT: 0`, `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`

---

## Resolution of Pass 1 Defects (All Verified Fixed)

1. **`COUNTEREXAMPLE.md` Section 4 case analysis (`L101`, `L103`, `L104`):**
   - `L101`: Corrected parenthetical to distinguish rows $1,2$ / columns $0,3$ ($\le 1$ strip of size $3$) vs columns $1,2$ ($0$ strips of size $3$) vs rows $0,3$ ($\le 2$ strips of size $3$), yielding $\ge 2 + \lceil 6/2 \rceil = 5$ leaves (depth $\ge 3$) on every $12$-cell half.
   - `L103`: Replaced the false $3$-strip claim on $\{0,3\} \times \{0,1,2,3\}$ with the clean forced-singleton proof for $(0,1) \mapsto (1,0)$ (leaving $7$ cells $\implies \ge 5$ leaves, depth $\ge 3$), and recorded exact DP pairs `(3,5)` vs `(2,4)` for all three $2$-vs-$2$ row splits (verified exact, including the remaining-$5$-cell check after $H_1$ or $H_2$).
   - `L104`: Recorded exact DP pairs `(3,5)` vs `(3,5)` for $\{0,1\}$ vs $\{2,3\}$ and $\{0,2\}$ vs $\{1,3\}$, and `(3,6)` vs `(2,4)` for $\{0,3\}$ vs $\{1,2\}$, stating accurately that in every column split at least one half has no depth-$2$ subtree.
2. **`COUNTEREXAMPLE.md` Section 5 justifications (`L119`, `L126`):**
   - `L119`: Added the explicit inverse recovery proof establishing linear bijectivity of $L_{W_2}^{-1}$ for every $W_2 \in \mathbb{F}_2^n$ (verified exact for both $j(W_2) = 1$ and $j(W_2) > 1$).
   - `L126`: Added the explicit lower bound proof $S(g_n) \ge n + 1$ ($w_1 = 0 \implies W_1(0, w_2) = w_2$ requiring $n$ bits from $P_2$; $w_2 = 0 \implies W_2(w_1, 0) = (w_1)_1 e_1$ requiring $1$ bit from $P_1$), plus the clarifying remark that interactively $I(g_n) = I(g_n^{-1}) = n + 1$.
3. **`TARGET.md` metadata & `notes/check-check-1.{md,py}`:**
   - `TARGET.md` L11 updated to `category: cs.IT (primary), cs.CC`.
   - `notes/check-check-1.md` L5 updated to `tools/.arxiv_cache/eprint/2611.24099.src` (`main.tex`, 701 lines) with no `/tmp/` paths.
   - `notes/check-check-1.py` upgraded with bit-by-bit simulation of the `L61–77` protocol, forced-singleton `(0,1)` verification, exact `L103–104` DP split assertions, `S(g_n) >= n + 1` lower-bound verification (dead `row_sigs`/`col_sigs` removed), and post-audit doc guards (`PASS`, `EXIT: 0`, zero floats).

---

## Summary of Independent Verification
- **Interactive separation ($f : \mathbb{F}_2^2 \times \mathbb{F}_2^2 \to \mathbb{F}_2^2 \times \mathbb{F}_2^2$):** Independently verified cubic $\mathbb{F}_2$-ANF polynomials (`L39–42`), bijectivity and inverse table (`L51–54`), bit-by-bit simulation of the 8-leaf depth-3 protocol (`L61–77`), exact leaf images (`L93–95`), and exhaustive DP over all $256$ submatrices proving $I_{\mathcal{V}_1,\mathcal{V}_2}^f = 3 < 4 = I_{\mathcal{V}_1,\mathcal{V}_2}^{f^{-1}}$ and $L_{\mathrm{tree}}(f) = 8 < 9 = L_{\mathrm{tree}}(f^{-1})$.
- **One-round simultaneous separation ($g_n : \mathbb{F}_2^n \times \mathbb{F}_2^n \to \mathbb{F}_2^n \times \mathbb{F}_2^n$, $n \ge 2$):** Algebraically verified for all $n \ge 2$ and computationally verified for $n = 2, 3, 4, 5$: $S(g_n) = n + 1$ vs $S(g_n^{-1}) = 2n$.


---

## Lean 4 Statement-Fidelity & Soundness Audit (`lean/OpenMath/Bilardi261124099NonlinearMirror.lean`)

- **Auditor:** `@audit-1` (independent Pro Lean 4 audit)
- **Date:** 2026-11-28 UTC
- **Lean 4 Verdict:** **PASS** (100% statement-faithful, kernel-verified, zero loopholes)
- **File Fingerprint:** `75a3c0c8917b226a0656149b285c13fa  lean/OpenMath/Bilardi261124099NonlinearMirror.lean` (`1,534` lines, `69,816` bytes)
- **Forbidden-Token Scan:** `0` occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `partial`, and `set_option`.
- **Compilation & Independent `#print axioms` Verification:**
  - `cd lean && lake env lean OpenMath/Bilardi261124099NonlinearMirror.lean` → **EXIT 0** (zero errors/warnings).
  - Independent temporary import + `#check` + `#print axioms` script (cleaned up immediately after exit `0`) confirmed every main theorem (`certValid_sound`, `bilardi_interactive_mirror_separation`, `bilardi_simultaneous_separation`) and key kernel lemma (`fANF_eq_fEquiv`, `fEquiv_not_affine`, `certValid_fEquiv`, `certValid_fEquiv_symm`) depends strictly on **`[propext, Classical.choice, Quot.sound]`**.
- **Definition & Statement-Fidelity Verification (against `arXiv:2611.24099v1` `main.tex` §2.2 Defs 1–3, Prop 2, §6 `L686–687`, and `COUNTEREXAMPLE.md`):**
  1. **Interactive mirror-protocol model (`ProtocolTree`, `Valid`, `bitsOn`, `maxBits`, `depth`, `activeLeaves`, `leaves`, `infoExchange`, `minLeaves`):** Faithfully formalizes deterministic adaptive two-party binary communication trees with mirror I/O assignment (`P₁` holds `x₁` and outputs `(f(x₁,x₂)).1`; `P₂` holds `x₂` and outputs `(f(x₁,x₂)).2`; `f.symm` reverses inputs/outputs while keeping `(X₁,Y₁)` at `P₁` and `(X₂,Y₂)` at `P₂`, matching `def:mirror` L182–207). `T.maxBits` equals the worst-case exchanged bits over all inputs (`def:Ialgorithm` L133–135), strictly sharper than syntactic `T.depth`, and `infoExchange` / `minLeaves` use witnessed `sInf` bounds (`infoExchange_eq_of_bounds`, `minLeaves_eq_of_bounds`) with no vacuous empty-set `sInf` loophole (`def:Iproblem` L137–139).
  2. **Subgrid DP soundness (`Mask4`, `isMonoRect`, `certValid`, `certValid_sound`):** Inductively sound over all `ProtocolTree`s including degenerate/empty splits (`u₀.isEmpty` or `u₁.isEmpty`), treating the `dpDepth*`/`dpLeaves*` tables purely as untrusted certificates checked by `certValid`.
  3. **Explicit cubic $\mathbb{F}_2$-bijection (`fEquiv`, `fANF`, `fEquiv_not_affine`, `bilardi_interactive_mirror_separation`):** `fFun`/`fInvFun` match `COUNTEREXAMPLE.md` L30–54 entry-for-entry and `fANF` matches the four cubic $\mathbb{F}_2$-polynomials at L39–42 term-for-term (`fANF_eq_fEquiv`). `fEquiv_not_affine` rules out all $\mathbb{F}_2$-affine maps. Main theorem `bilardi_interactive_mirror_separation` proves `infoExchange fEquiv = 3`, `minLeaves fEquiv = 8` (with explicit valid depth-3, 8-leaf witness `protoF`), `infoExchange fEquiv.symm = 4`, `minLeaves fEquiv.symm = 9`, and universal lower bounds `4 ≤ T.maxBits ∧ 4 ≤ T.depth ∧ 9 ≤ T.activeLeaves ∧ 9 ≤ T.leaves` for every valid protocol tree `T` for `fEquiv.symm`.
  4. **One-round simultaneous separation (`SimultaneousProtocol`, `simExchange`, `gEquiv n`, `bilardi_simultaneous_separation`):** Faithfully formalizes the one-round simultaneous model of `prop:Ilinear` (L160–173) and the explicit bijection family `g_n` of `COUNTEREXAMPLE.md` §5 (`LInv_LFwd`, `LFwd_LInv`), proving `simExchange (gEquiv n) = n + 1` and `simExchange (gEquiv n).symm = 2 * n` (an unbounded `(n - 1)`-bit gap) for every `n ≥ 2`.
