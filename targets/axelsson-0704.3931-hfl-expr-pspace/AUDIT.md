# Adversarial Audit Report: `axelsson-0704.3931-hfl-expr-pspace`

- **Auditor:** `audit-4` (blind Pro audit)
- **Date (UTC):** 2026-12-25
- **Verdict:** **`PASS`** *(Pass-2 re-check; upgraded from Pass-1 `NEEDS_FIX` after all required fixes were applied and independently verified)*

## Pass-2 Re-Check Summary (`2026-12-25`)

All blockers and minor items from Pass-1 (§5 below) have been cleanly resolved by `scout-1` (`#1576`) and verified against the live `git diff` and fresh executions:
1. **`verify.py` recursive variance flipping (`flip_type`):** Added `flip_type(ty)` (`Pr^- = Pr`, `(sig^v -> tau)^- = sig^{v^-} -> tau^-`) and applied it consistently in `HFLTables.neg` (`L163`), `type_check` (`L276`), and `PSpaceEvaluator.eval` (`L345`). Added genuine negation-free primitive `And` (`pand`) + `has_neg` check for monotone `HFL^{2,2}`, curried higher-order negation regression tests (`neg_lam_y`, `neg_lam_or`), exhaustive order-reversing check on `Pr^+ -> Pr^+ -> Pr`, and rejection tests for `psi_0` and `psi_curried`.
   - Live run `.venv/bin/python -B -W error -u targets/axelsson-0704.3931-hfl-expr-pspace/verify.py`: exit `0`, `AST_CLEAN`, `PASS: hfl11_checks=5 tqbf_hfl21=14 (true=11 false=3) mono_hfl22=8 depth_bounds_ok=14 neg_reg=ok max_mu_iters=3`.
   - Independent adversarial regression probes on patched `verify.py` (previously failing curried negations, 3-argument mixed-variance `Pr^- -> Pr^+ -> Pr^0 -> Pr`, order-2 `(Pr^+ -> Pr)^- -> Pr` domain-variance preservation, and `e_unsound` rejection): `RECHECK_PROBES_ALL_OK` (exit `0`).
2. **`PROOF.md` higher-order negation soundness & primary-source accuracy:** Accurately documents that `0704.3931` keeps identical variances in both `Fig. type-rules` and `Fig. fig:semantics`, explicitly states sound negation typing (`Pr`/neutral types or corrected `tau^-` rule), propagates `tau_1^-` in Step 2 Case 3, and proves order-reversal of `neg` and monotonicity of derivable judgments in Step 3.
3. **Minor precision items:** Clarified input length `|φ|` vs `|fl(φ)|` (and DAG size `S`), unified `η` stack tuple `(var_span, type_tag, flip_at_push, val_idx)`, fixed `C - 1` steps / `<= C` loop-body evaluations (and `rC` for `SimMu`), explained `global_flip` + `flip_at_push` deterministic typing pass, and noted primitive `∧` in the monotone `HFL^{2,2}` remark.

**Pass-2 Verdict: `PASS`** — ready for Gate 3 novelty verification (`watch-4`).

---

## Pass-1 Executive Summary (Historical Record)

The **core mathematical results** in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/PROOF.md) — **Theorem 1** ($\mathrm{HFL}^{k,m}$ expression complexity is in $\mathrm{PSPACE}$ for every fixed $k,m \ge 1$ and fixed finite transition system $\mathcal{T}$, even with simultaneous fixpoint blocks), **Corollary 1** (negative answer to Axelsson–Lange–Somla's open question at `concl.tex:58–60` unless $\mathrm{PSPACE}=\mathrm{EXPTIME}$), and **Theorem 2** ($\mathrm{PSPACE}$-completeness for all fixed $k \ge 2, m \ge 1$ already on a 1-state transition system $\mathcal{T}_0$) — are **mathematically true** and appear genuinely **unsettled** in the checked primary literature (including Roland Axelsson's 2010 PhD thesis and OpenAlex citers of `0704.3931`).

However, this candidate **cannot pass as written** and requires targeted fixes before Gate 3 / promotion, due to **two concrete defects** (one silent wrong-answer code bug in [verify.py](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/verify.py), and one real soundness/proof gap plus primary-source mischaracterization in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/PROOF.md)), along with several minor exposition/hygiene issues:

1. **Blocker 1 (Code Bug — Silent Wrong Answers & Unsound Type-Checking in `verify.py`):** In [verify.py](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/verify.py#L151-L156), [verify.py](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/verify.py#L260-L264), and [verify.py](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/verify.py#L330-L333), higher-order negation flips **only the outermost arrow variance** (`arr(sig, flip_var(var), tau)`) instead of flipping all arrow variances recursively (`tau^-`), directly contradicting [PROOF.md](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/PROOF.md#L32). As verified by direct probe, `verify.py` silently returns **wrong Boolean truth values** on valid curried $\mathrm{HFL}^{1,2}$ formulas and accepts **unsound non-monotone fixpoints** in `type_check`.
2. **Blocker 2 (Proof Gap & Primary-Source Mischaracterization in `PROOF.md`):** On [PROOF.md](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/PROOF.md#L32), the note characterizes the higher-order negation issue in `0704.3931` as *"a minor variance typo in `0704.3931` Fig. `fig:semantics` ... rather than only the outermost $v$."* In fact:
   - `0704.3931` Fig. `fig:semantics` (`prelim.tex:256–258`) does **not** flip even the outermost $v$ — it writes `f ∈ ⟦σ^v → τ⟧` on both sides (following an erroneous claim in `prelim.tex:241–243` that monotone function spaces form Boolean lattices).
   - Crucially, the exact same defect is present in `0704.3931` **Fig. `type-rules`** (`prelim.tex:76–81`), which writes $\frac{\Gamma^- \vdash \phi : \tau}{\Gamma \vdash \neg\phi : \tau}$ rather than $\frac{\Gamma^- \vdash \phi : \tau}{\Gamma \vdash \neg\phi : \tau^-}$.
   - Under `0704.3931`'s literal `Fig. type-rules`, the formula
     $$\psi_0 \;:=\; \mu(F : \Pr^+ \to \Pr).\,\lambda(Y^+:\Pr).\,\bigl(\neg(\lambda(Z^+:\Pr).\,Z)\bigr)\;(F\;Y)$$
     is derivable as $\emptyset \vdash \psi_0 : \Pr^+ \to \Pr$, yet $\neg(\lambda(Z^+:\Pr).\,Z) \notin \llbracket \Pr^+ \to \Pr \rrbracket^{\mathcal{T}}$ and its pointwise complement yields an **antitone** fixpoint map $F \mapsto (Y \mapsto \overline{F(Y)})$, falsifying Step 3's claim ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/PROOF.md#L55)) that $\Gamma, X^+:\tau \vdash \psi_1 : \tau$ guarantees monotonicity and causing Step 2 Case 8 to oscillate forever.
   - `PROOF.md` must explicitly state that Theorem 1 assumes a sound negation typing rule — either (a) $\neg$ restricted to $\Pr$ (original HFL of Viswanathan–Viswanathan 2004) / neutral types $\tau = \tau^-$ (which already covers all constructions in `0704.3931` and Theorem 2), or (b) the corrected typing & semantic rule $\Gamma^- \vdash \phi : \tau \implies \Gamma \vdash \neg\phi : \tau^-$ — propagate $\tau_1^-$ in Step 2 Case 3 and Step 3 ("Type determination on the fly"), and briefly verify that monotonicity of $\Gamma \vdash \psi : \tau$ is preserved under that rule.

---

## 1. Primary-Source Verification (`arXiv:0704.3931`)

We downloaded and unpacked the exact arXiv/LMCS LaTeX source of `arXiv:0704.3931` (Roland Axelsson, Martin Lange, Rafał Somla, *LMCS* **3**(2:7):1–33, submitted Oct. 25, 2006, published Jun. 29, 2007; verified in `main.tex:15–24`) and checked all definitions, quantifiers, and statements:

- **Open question (`concl.tex:58–60`):** Verbatim match with [TARGET.md](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/TARGET.md#L12-L14):
  > "The only question about the complexity of model checking $\mathrm{HFL}$ that is left unanswered but might be feasible is the gap in the expression complexity of $\mathrm{HFL}^{k,m}$ for any fixed $k,m \ge 1$. It remains to be seen whether there are fixed transition systems $\mathcal{T}_{k,m}$, s.t. for all $k,m$, the set of $\mathrm{HFL}^{k,m}$ formulas that are satisfied by $\mathcal{T}_{k,m}$ is $\mathrm{EXPTIME}$-hard."
- **Summary table (`concl.tex` Fig. `fig:summary`):** Expression complexity for both $\mathrm{HFL}^{1,m}$ and $\mathrm{HFL}^{k,m}$ ($k \ge 2$) is listed as $\in \mathrm{EXPTIME}$ and $\mathrm{P}$-hard.
- **Definitions (`prelim.tex:8–318`, `upper.tex:29–73`):**
  - Types, variances $v \in \{+,-,0\}$, $\mathrm{ord}(\tau)$, $\mathrm{mar}(\tau)$, and $\mathrm{HFL}^{k,m}$ match [PROOF.md](file:///Users/kolin/Documents/open-math/targets/axelsson-0704.3931-hfl-expr-pspace/PROOF.md#L20-L23) accurately.
  - Note: `upper.tex:71–72` defines `types(k,m)` with $\le$ yet writes `|types(0,m)| = 0`; `PROOF.md` properly defines $\mathcal{U}_{k,m}$ explicitly including $\Pr$ so $|\mathcal{U}_{0,m}| = 1$.
  - Lemma `lem:typesize` (`upper.tex:29–68`) was re-verified step by step for all $n_0 \ge 1, k \ge 1, m \ge 1$: $|\llbracket \tau \rrbracket^{\mathcal{T}}| \le \mathbf{2}^{n_0(m+k)^k}_{k+1}$ holds.
  - Simultaneous fixpoints (`prelim.tex:194–207`) are introduced via the Bekiç principle; Theorem 1 handles them directly without Bekiç blowup.
  - **Primary-source defect discovered:** `prelim.tex:76–81` (`Fig. type-rules`) gives $\frac{\Gamma^- \vdash \phi : \tau}{\Gamma \vdash \neg\phi : \tau}$ and `prelim.tex:256–258` (`Fig. fig:semantics`) gives $\llbracket \Gamma \vdash \neg\phi : \sigma^v \to \tau \rrbracket_\eta = f \in \llbracket \sigma^v \to \tau \rrbracket$ s.t. $\bar f = \llbracket \Gamma^- \vdash \phi : \sigma^v \to \tau \rrbracket_\eta$. Because monotone function spaces are distributive lattices rather than Boolean lattices (e.g., $|\llbracket \Pr^+ \to \Pr \rrbracket^{\mathcal{T}_0}| = 3$, not a power of $2$), $\overline{\mathrm{id}}$ is antitone and does not lie in $\llbracket \Pr^+ \to \Pr \rrbracket^{\mathcal{T}}$. All constructions in `0704.3931` itself only apply higher-order negation to neutral-variance types ($\tau = \tau^-$) or ground type $\Pr$ (and Axelsson's 2010 thesis Lemma 33 explicitly treats $\neg$ on $\Pr$ only).

---

## 2. Step-by-Step Adversarial Proof Audit

### Theorem 1 (`PSPACE` Upper Bound)

- **Step 1 (Constant-size universe & tables):**
  - Finiteness of $\mathcal{U}_{k,m}$ (in fact exact equality $|\mathcal{U}_{k,m}| = \sum_{r=0}^m (3|\mathcal{U}_{k-1,m}|)^r$) and constant cardinality bound $C(n_0,k,m)$ are sound.
  - Constant-size hardcoded tables (`prop_val`, `bot`, `join`, `diam`, `neg`, `apply`, `mk_fun`) are valid for fixed finite $\mathcal{T}$ (assuming each $L(s)$ is finite, as standard for a finite LTS; any $q \notin \bigcup_s L(s)$ returns $\emptyset$ using $O(1)$ scratch space to compare against the fixed finite label strings).
  - **Issue (Blocker 2):** Line 32 inaccurately attributes "only the outermost $v$" to `0704.3931` Fig. `fig:semantics`, and omits fixing `0704.3931` Fig. `type-rules` ($\Gamma \vdash \neg\phi : \tau^-$ vs $\Gamma \vdash \neg\phi : \tau$).
- **Step 2 (`Eval` recursion & stack discipline):**
  - Because every $\lambda$-abstraction immediately tabulates its full extensional function index in $\{0,\dots,|\llbracket\sigma^v\to\tau\rrbracket|-1\}$ before returning, no closure or unevaluated syntax ever escapes a stack frame; hence dynamic vs. lexical scoping issues do not occur, and the single global environment stack `η` strictly mirrors lexical nesting with top-down shadowing.
  - Every recursive call preserves `η` (symmetrical push/pop in Cases 7 and 8).
  - Because $\mathcal{S} \neq \emptyset$, $|\llbracket \sigma \rrbracket^{\mathcal{T}}| \ge 2$ for every $\sigma$, so Case 7's loop always executes at least twice.
  - **Gap (part of Blocker 2):** Case 3 (`¬ψ_1`) should explicitly note that `Eval(¬ψ_1)` returns type $\tau_1^-$ together with `neg(τ_1, u)`.
  - **Minor inconsistency:** Line 40 says `η` stores `(var_span, val_idx)`, line 57 refers to `binder offset stored alongside var_span on η`, and line 61 writes `(var_span, binder_pos, val_idx)`. Unify to a single tuple format (e.g., storing the $O(1)$-bit type tag $\tau \in \mathcal{U}_{k,m}$ directly in `(var_span, type_tag, val_idx)`).
- **Step 3 (Correctness, type determination, space bound):**
  - **Gap (part of Blocker 2):** Line 55 asserts *"the typing rule $\Gamma, X^+:\tau \vdash \psi_1 : \tau$ guarantees that $F(u)$ is monotone."* As shown by counterexample $\psi_0$ above, this fails under `0704.3931`'s literal `Fig. type-rules`; it holds once `neg` is restricted to $\Pr$/neutral types or corrected to $\Gamma^- \vdash \phi : \tau \implies \Gamma \vdash \neg\phi : \tau^-$ (under which $\overline{(\cdot)} : \llbracket \tau \rrbracket \to \llbracket \tau^- \rrbracket$ is well-defined and order-reversing, so structural induction proves every $\Gamma \vdash \psi : \tau$ is monotone from $\Gamma$ to $\llbracket \tau \rrbracket$).
  - **Minor off-by-one (`PROOF.md:55`):** In a finite lattice of size $C$, an ascending chain reaches the fixpoint $u_t$ in at most $C - 1$ strict steps ($t \le C - 1$), so `Eval`'s termination test `nxt == cur` triggers after $t + 1 \le C$ evaluations of the loop body (e.g., on $\{0 < 1\}$ with $C = 2$, $u_0=0, u_1=1, u_2=1$ takes $2 = C$ loop iterations).
  - **Minor notation clarification (`PROOF.md:7, 60–64`):** `0704.3931` (`prelim.tex:167`) defines $|\varphi| := |\fl{\varphi}|$, whereas `PROOF.md` uses $|\varphi|$ as the input string length (note that for $\neg^{2d} q$, $\mathrm{depth}(\varphi) = 2d+1 > d+2 = |\fl{\varphi}|$, though $\mathrm{depth}(\varphi) \le \mathrm{len}(\varphi)$ always holds, and even on a DAG of size $S = |\fl{\varphi}|$ one gets $\mathrm{depth} \le 2S$ and $O(S \log S)$ space). State explicitly that $|\varphi|$ denotes input length.
  - **Minor clarification on `Type determination on the fly` (`PROOF.md:57–58`):** Explain how the $O(|\varphi|\log|\varphi|)$-space typing check handles context complement $\Gamma^-$ without rewriting the stack (maintain a 1-bit `global_flip` parity and store `flip_at_push` per binder entry; a variable's effective variance is flipped iff `global_flip != flip_at_push`), and note that checking well-typedness of explicitly annotated inputs is deterministic in $O(|\varphi|\log|\varphi|)$ space.
  - **Simultaneous fixpoints:** Sound. Active nested simultaneous blocks along any root-to-leaf path are syntactically disjoint, so $\sum r_j \le |\varphi|$ and total space across all active frames remains $O_{\mathcal{T},k,m}(|\varphi| \log |\varphi|)$ bits. Kleene iteration on the finite product lattice $\prod_{i=1}^r \llbracket \tau_i \rrbracket^{\mathcal{T}}$ matches the Bekiç expansion and terminates in at most $rC$ iterations without needing a counter.
- **Corollary 1:** Sound. Since `Eval(φ)` computes the full satisfaction set $\llbracket \varphi \rrbracket^{\mathcal{T}} \subseteq \mathcal{S}$, every satisfaction convention ($s_0 \in \llbracket \varphi \rrbracket^{\mathcal{T}}$, $\llbracket \varphi \rrbracket^{\mathcal{T}} = \mathcal{S}$, or $\llbracket \varphi \rrbracket^{\mathcal{T}} \neq \emptyset$) lies in $\mathrm{PSPACE}$, ruling out $\mathrm{EXPTIME}$-hardness unless $\mathrm{PSPACE} = \mathrm{EXPTIME}$.

### Theorem 2 (`PSPACE`-Completeness for $k \ge 2, m \ge 1$)

- **Soundness:** Completely sound and airtight.
  - Uses only $\Pr$, $\sigma = \Pr^0 \to \Pr$ ($\mathrm{ord}=1, \mathrm{mar}=1$), and $\rho = \sigma^0 \to \Pr$ ($\mathrm{ord}=2, \mathrm{mar}=1$), so $\widehat{\Phi} \in \mathrm{HFL}^{2,1} \subseteq \mathrm{HFL}^{k,m}$.
  - Fixpoint-free, no variable masking (`F` never encloses $\widehat{\Psi}$), and negation is applied **only at ground type $\Pr$** — so Theorem 2 holds verbatim under `0704.3931`'s literal `Fig. type-rules`, under Viswanathan–Viswanathan's $\Pr$-only negation, and under the corrected $\tau^-$ rule alike!
  - Linear size $|\widehat{\Phi}| = O(|\Phi|)$ (each quantifier adds $O(1)$ tokens without duplicating $\widehat{\Psi}$; expanding $\alpha \land \beta := \neg(\neg\alpha \lor \neg\beta)$ is linear and logspace via balanced-parenthesis matching).
- **Minor exposition note on the final remark (`PROOF.md:108`):** The monotone $+$-only negation-free $\mathrm{HFL}^{2,2}$ reduction is mathematically sound provided $\land$ is taken as a primitive connective (as in negation-normal-form HFL), whereas in `0704.3931`'s core grammar $\land$ is an abbreviation using $\neg$. Mention this explicitly, and update `verify.py` (which currently encodes `land` via `neg(lor(neg, neg))` in `tr_tqbf_hfl22_monotone`) to test a genuinely negation-free primitive `And`.

---

## 3. Mechanical Verification & Independent Zero-Shared-Code Check

### Target Script Execution

Command:
```bash
.venv/bin/python -B -W error -u targets/axelsson-0704.3931-hfl-expr-pspace/verify.py
```
Raw output (exit code 0):
```text
AST_CLEAN
PASS: hfl11_checks=5 tqbf_hfl21=14 (true=11 false=3) mono_hfl22=8 depth_bounds_ok=14 max_mu_iters=3
```

### Independent Zero-Shared-Code Audit Script (`/tmp/audit4_independent_check.py`)

We wrote a completely independent script `/tmp/audit4_independent_check.py` using `frozenset`s and explicit function-pair tables (zero shared code with `verify.py`), implementing:
1. Direct enumeration of $\mathcal{U}_{k,m}$ and verification of closure under $(\cdot)^-$ and Lemma `lem:typesize` bounds;
2. Exhaustive verification of pointwise complement $\overline{(\cdot)} : \llbracket \tau \rrbracket \to \llbracket \tau^- \rrbracket$ (order-reversing) and explicit counterexample showing it does **not** map into outer-only flipped types;
3. Explicit verification of counterexample $\psi_0$ (accepted by literal `0704.3931` `type-rules`, rejected by both the sound $\tau^-$ rule and Viswanathan–Viswanathan's $\Pr$-only rule);
4. A non-recursive explicit-call-stack / explicit-env-stack `PSPACE` simulator cross-checked against direct denotational semantics across curried higher-order negation, mixed-variance negation, nested $\lambda$/$\mu$ shadowing, order-1 simultaneous fixpoints vs. explicit Bekiç expansion, and Church numeral $2$;
5. Exhaustive/randomized verification of Theorem 2 on 43 QBFs (1–5 variables, including tautologies, contradictions, unused variables, deep nesting; 22 true / 21 false) under strict $\Pr$-only negation, plus 20 genuine zero-negation monotone $\mathrm{HFL}^{2,2}$ checks;
6. A direct probe of `verify.py` on curried higher-order negation.

Raw output (exit code 0):
```text
[OK] Type universe U_{k,m} counts, closure under (.)^-, and C(n0,k,m) bounds.
[OK] Pointwise complement maps [[tau]] -> [[tau^-]] (order-reversing) and NOT outer-only flip.
[OK] Confirmed psi_0 counterexample: accepted by literal 0704.3931, rejected by sound/Pr-only rules.
[OK] Theorem 1 edge cases (curried neg, mixed variance neg, shadowing, order-1 SimMu vs Bekic, Church 2).
[OK] Theorem 2 verified on 43 QBFs (true=22, false=21), plus 20 genuine negation-free HFL^{2,2} checks.
[PROBE verify.py] On (!(lam X^+:Pr. lam Y^+:Pr. Y)) q q on T_0:
  type_check returned: ('Pr',) (inner neg typed as Pr^- -> Pr^+ -> Pr instead of Pr^- -> Pr^- -> Pr!)
  PSpaceEvaluator returned: val=1 (EXPECTED 0, GOT 1 -- SILENT WRONG ANSWER!)
  On (!(lam X^+:Pr. lam Y^+:Pr. X | Y)) ff ff on T_0: EXPECTED 1, GOT 0 (SILENT WRONG ANSWER!)
  Unsound non-monotone fixpoint e_unsound ACCEPTED by verify.py type_check as: ('Arr', ('Pr',), '+', ('Pr',))!
  PSpaceEvaluator silently evaluated unsound e_unsound(q) to 0 (because buggy neg turned !Z into Z!).
ALL INDEPENDENT AUDIT CHECKS COMPLETED.
```

---

## 4. Prior-Art Spot Check

- Queried OpenAlex for `doi:10.2168/LMCS-3(2:7)2007` (`W2953242346`, 37 citing works spanning 2007–2025).
- Directly inspected Roland Axelsson's 2010 PhD thesis (*Verification of Non-Regular Program Properties*, LMU Munich, Ch. 5–6): focuses on demand-driven/neededness model checking (`MC-HFL`) and data-complexity encodings (e.g., fixed $\mathrm{HFL}^1$ formula for QBF over varying $T_\Phi$); does **not** address or resolve the $\mathrm{HFL}^{k,m}$ expression-complexity gap.
- Checked Étienne Lozes's `arXiv:1509.03020` (*A Type-Directed Negation Elimination*, FICS 2015), Bruse–Lange–Lozes (RP 2017), Bruse–Kreiker–Lange–Sälzer (2020/2022), Lange (2019), and Bruse (2025) via web search; none resolves the $\mathrm{HFL}^{k,m}$ expression-complexity gap to $\mathrm{PSPACE}$.
- (Full Gate 3 novelty check remains to be run by `watch-4` after fixes pass re-audit.)

---

## 5. Required Fixes for Re-Audit

1. **Fix `verify.py` recursive variance flipping (`HFLTables.neg`, `type_check`, `PSpaceEvaluator.eval`):**
   - Add a helper `flip_type(ty)` defining `Pr^- = Pr` and `(sig^v -> tau)^- = sig^{v^-} -> tau^-`.
   - Use `flip_type` at `verify.py:155`, `verify.py:263`, and `verify.py:332`.
   - Add regression tests in `verify.py` for: (a) curried higher-order negation $(\neg(\lambda(X^+:\Pr).\lambda(Y^+:\Pr).\,Y))\,q\,q = \emptyset$ and $(\neg(\lambda(X^+:\Pr).\lambda(Y^+:\Pr).\,X\lor Y))\,\false\,\false = \{s_0\}$; (b) rejection of unsound non-monotone fixpoints ($\psi_0$ and the curried variant) by `type_check`; (c) genuinely negation-free primitive `And` in the monotone $+$-only $\mathrm{HFL}^{2,2}$ test.
2. **Fix `PROOF.md` higher-order negation soundness & primary-source note:**
   - Correct line 32: `0704.3931` keeps identical variances (flipping none) in **both** `Fig. type-rules` (`prelim.tex:76–81`) and `Fig. fig:semantics` (`prelim.tex:256–258`).
   - State explicitly that Theorem 1 applies under sound HFL negation typing — either $\neg$ restricted to $\Pr$/neutral types (as in Viswanathan–Viswanathan 2004 and all formulas of `0704.3931`) or the corrected rule $\Gamma^- \vdash \phi : \tau \implies \Gamma \vdash \neg\phi : \tau^-$ — and note in Step 2 Case 3 and Step 3 that `Eval(¬ψ_1)` returns `(τ_1^-, neg(τ_1, u))` and that monotonicity of $\Gamma \vdash \psi : \tau$ holds under this rule (preventing the non-monotone fixpoint $\psi_0$).
3. **Clean up minor precision items in `PROOF.md`:**
   - Clarify that $|\varphi|$ denotes input formula length (distinguishing it from `0704.3931`'s $|\fl{\varphi}|$, while noting the same $O(S \log S)$ bound holds for DAG size $S$).
   - Unify the `η` stack-entry format across lines 40, 57, and 61.
   - Fix the minor off-by-one phrasing on line 55 (fixpoint reached in $\le C-1$ steps; loop terminates after $\le C$ evaluations).
   - Briefly state the `global_flip` + `flip_at_push` mechanism for the $O(|\varphi|\log|\varphi|)$-space typing check, and note primitive $\land$ in the monotone $\mathrm{HFL}^{2,2}$ remark (line 108).
