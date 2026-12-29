# Independent Second Audit (`audit-2`) — `vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound`

- **Auditor:** `audit-2` (strictly blind independent review; read only `TARGET.md`, `PROOF.md`, `verify.py`, freshly downloaded VoR PDF `lmcs684.pdf` & Episciences landing HTML; never read `AUDIT.md`, `notes/`, or prior auditor board posts).
- **Timestamp (UTC):** `2026-12-27T09:36:03Z`
- **Verdict:** **`NEEDS_FIX`**

---

## 1. Executive Summary

Both core complexity ideas — **`NP`-hardness** ($2^{\Omega(N)}$ under `ETH`) of unary `CFA2` via Dubé's heap merger + stack-filter splitting + 1-argument `NOR`/divergence-guard clauses (Theorem 1), and **`EXPTIME`-completeness** of multi-argument CPS `CFA2` via `ASPACE(n)` + $2^K - 1$ countdown clock + zero-heap singleton Church-Boolean circuits and summarization (Theorem 2) — are **mathematically sound in substance** and cleanly fixable.

However, **as currently written in `PROOF.md` and encoded in `verify.py`, BOTH reductions violate the formal CPS syntax of Vardoulakis & Shivers (2011) Fig. 1 (p. 3) / Appendix A (p. 25)** by using **cyclic ASTs** (`λ_loop` referencing itself literally in Theorem 1; mutually recursive `λ_node` ↔ `λ_step` in Theorem 2) and **shared global lambda tables** violating pairwise-distinct labels and alphatization (while Theorem 2 simultaneously asserts $H? = \emptyset$ without formalizing `letrec`/`define`, and `verify.py` does not accept genuine single-root finite ASTs or implement Fig. 8's `Inner-CEval`). Both blocking issues have short, exact, zero-overhead fixes that I verified independently in a VoR-exact finite-AST clean-room `CFA2` interpreter.

---

## 2. Primary Source & Bibliographic Verification (VoR PDF)

Downloaded canonical VoR PDF (`https://lmcs.episciences.org/684/pdf`) and Episciences landing page (`https://lmcs.episciences.org/684`) fresh to `/tmp/aud2_vs11/`:
- **Size & Hash:** `587,721` bytes, SHA-256 `ceae5301aac35b856f17f9b6c52a2be68b272b99c570f54ba72621130e27a6db` (exact match to `TARGET.md`).
- **Pages & Masthead (visual inspection of PDF pp. 1, 18–19, 39):** `page_count == 39` (`Vol. 7 (2:3) 2011, pp. 1–39`); PDF p. 1 reads `Submitted Jun. 11, 2010`, `Published May. 1, 2011` (landing HTML `publication_date = "2011-05-01"`, `citation_doi = "10.2168/LMCS-7(2:3)2011"`, `arXiv:1102.3676v6`).
- **Copyright / License:** PDF p. 1 shows `© D. Vardoulakis and O. Shivers` / `CC Creative Commons`; PDF p. 39 shows `Creative Commons Attribution-NoDerivs License ... http://creativecommons.org/licenses/by-nd/2.0/` (landing HTML lists `https://arxiv.org/licenses/nonexclusive-distrib/1.0` — discrepancy accurately documented in `TARGET.md`).
- **Verbatim Open Problem (§5.5, p. 19):** Exact character-for-character match to `TARGET.md` and `PROOF.md`.
- **Referenced VoR Definitions & Theorems Checked Verbatim:**
  - **Fig. 1 & §1 (pp. 2–4):** `pr ∈ Program ::= ULam`, `ULam ::= [[(λ_l(u k) call)]]`, `CLam ::= [[(λ_γ(u) call)]]`, `UCall ::= [[(f e q)^l]]`, `CCall ::= [[(q e)^γ]]`, `f, e ∈ UExp = ULam + UVar`, `q ∈ CExp = CLam + CVar`; **no `letrec`/`define` in Fig. 1** (*"For brevity, we develop the theory of CFA2 in the untyped $\lambda$-calculus. Primitive data, explicit recursion and side-effects can be added using standard techniques"*); **pairwise-distinct labels**, **distinct variable names (alphatization)**, no-`call/cc` constraint, `LV(ψ)`, **Def. 1.1 (`S?`, `H?`)**.
  - **Fig. 4 (p. 8), Fig. 7 (p. 14), Fig. 8 (p. 15):** `[UEA]` (with stack filtering), `[UAE]`, `[CEA]`, `[CAE]`, `Inner-CEval` (Fig. 8 L6), `Update` (L26–33, L31 stack filtering), `TCallers` (L19, L20–24), `Final` (L34–35).
  - **§5.5 (pp. 18–19):** Exact complexity bound $O(n^7 \cdot 2^{10n^2 + 6n})$ (all intermediate exponents match `verify.py`), Danny Dubé's $2^n$-frame program, and variants (`no stack filtering`, `heap widening`, `summary reuse`, `representation of the sets`).
  - **§6 Fig. 10 (p. 20) & Appendix A (pp. 25–39):** `len` / `tree-count` have `H? = 0` in the Scheme implementation with top-level `define`, while `len-Y` has `H? = 4`; Def. A.1 & Lemma A.2 explicitly require alphatized finite terms for Theorems 4.1, 5.3, and 5.4.

---

## 3. Blocking Issues

### Blocking Issue 1 — Theorem 1 (`PROOF.md` §2, L40–96; `verify.py` L257–307): Cyclic AST and Global Shared Lambda Table Violate Fig. 1 / Fig. 4 Syntax

Theorem 1 claims its reduction produces a closed program in **"the strictly one-user-argument CPS calculus of Fig. 4 (p. 8) and Fig. 8 (p. 15) — with zero `if`, zero primitives, zero multi-argument user lambdas, and a single heap variable $f_m$"**. As written, the construction is **not a valid Fig. 1 program (`pr ∈ ULam`)** for two independent reasons:
1. **Cyclic AST (`λ_loop`):** `PROOF.md` L42 defines $\lambda_{\mathrm{loop}} = (\lambda (u_{\mathrm{lo}}\ k_{\mathrm{lo}})\ (\lambda_{\mathrm{loop}}\ u_{\mathrm{lo}}\ k_{\mathrm{lo}}))$, and `verify.py` L264 literally places `("lam", "lam_loop")` inside `lam_loop`'s own body. Fig. 1 has **no** `letrec`, top-level `define`, or cyclic lambda literals — this is an infinite AST.
2. **Repeated shared lambda literals violating pairwise-distinct labels & alphatization:** `PROOF.md` L40–79 and `verify.py` L260–305 reuse `λ_d`, `λ_ok`, `λ_loop`, and `λ_merger` as literal lambdas at $O(n + m)$ call sites via a flat global dictionary (`lam_clos` is not even syntactically nested inside `lam_merger` in `verify.py`). Fig. 1 (p. 3) and Appendix A (Def. A.1, Lemma A.2, p. 25) require a single finite AST `pr ∈ ULam` with pairwise-distinct labels and distinct bound variable names.

**Clean Verified Fix (zero extra asymptotic cost, pure Fig. 1, literally `H? = {f_m}`):**
- Replace cyclic `λ_loop` with the finite Fig. 1 self-application combinator $\lambda_\omega = (\lambda (w\ k_w)\ (w\ w\ k_w))$, and change the clause divergence guard from `chk ← (o λ_loop); (chk λ_d)` to `chk ← (o v_omega); ig ← (chk chk)`:
  - When $o = \lambda_{\mathrm{ok}}$ (`TRUE`), `chk` binds to $\lambda_{d'}$ (fresh identity copy inside $\lambda_{\mathrm{ok}}$), and `(λ_d' λ_d')` returns $\lambda_{d'}$;
  - When $o \in \{\lambda_d, \lambda_{d'}\}$ (`FALSE`), `chk` binds to $\lambda_\omega$, and `(λ_omega λ_omega)` tail-loops on `(w w k_w)` forever with zero `Summary` entries.
- Give $\lambda_{\mathrm{ok}}$ its own fresh identity copy $\lambda_{d'} = (\lambda (u'\ k')\ (k'\ u'))$ (all Boolean identities on $\{\lambda_{\mathrm{ok}}, \lambda_d, \lambda_{d'}\}$ hold verbatim), keep $\lambda_{\mathrm{clos}}$ lexically nested inside $\lambda_{\mathrm{merger}}$, and bind `v_d`, `v_ok`, `v_omega`, `v_merger` **once** at the top of $\lambda_{\mathrm{top}}$ via Fig. 1's `Inner-CEval` continuation calls `((λ_γ(v) body) ulam)` (or non-tail identity calls). Every bound variable in $\lambda_{\mathrm{top}}$ is `S?`, only `f_m` is `H?`, all labels and variable names are pairwise distinct, and total AST size remains $O(n + m)$.

### Blocking Issue 2 — Theorem 2 (`PROOF.md` §3, L125–155; `verify.py` L310–392): Cyclic Mutual Recursion (`λ_node` ↔ `λ_step`) Contradicts Pure CPS / $H? = \emptyset$

`PROOF.md` §3 (L126–139) defines mutually recursive lambdas where `λ_node` directly calls `lam_step`, `λ_step` directly references `lam_leaf` and `lam_node`, and `λ_T`/`λ_F` appear literally at $O(n_0^2)$ circuit gates, while asserting:
> *"Every variable referenced in $\lambda_T, \lambda_F, \lambda_{\mathrm{leaf}}, \lambda_{\mathrm{node}}, \lambda_{\mathrm{step}}, \lambda_{\mathrm{top}}$ is bound either as a formal parameter of that user lambda or by a continuation lambda nested within it; no variable occurs free in any user lambda. Therefore $H? = \emptyset$, and $h = \emptyset$ in every reachable state."*

In pure multi-argument CPS (Fig. 1 generalized to arity $r$, without unformalized top-level `define`/`letrec`), `λ_node` calling `lam_step` while `λ_step` references `lam_node` is an **illegal cyclic AST**; conversely, if `lam_step`, `lam_node`, `lam_leaf`, `lam_T`, `lam_F` are bound lexically in an outer scope (`λ_top`), their references inside `λ_node`/`λ_step`/`λ_leaf` are **free** and therefore classified **`H?`** by Definition 1.1 (contradicting $H? = \emptyset$!).

**Clean Verified Fix (pure finite acyclic multi-argument CPS, zero `letrec`/`define`, literally $H? = \emptyset$):**
- Pass `(self_step, fn_leaf, fn_node, v_T, v_F)` as **5 extra formal user parameters** to `λ_step`, `λ_node`, and `λ_leaf`:
  - `λ_leaf(s_l, lf_l, nd_l, T_l, F_l, b_1, ..., b_N, k_lf)` uses only its formal parameters (`T_l`, `F_l`, `b_i`);
  - `λ_node(s_n, lf_n, nd_n, T_n, F_n, b_1, ..., b_N, k_nd)` makes its two non-tail recursive calls to `s_n`, passing `(s_n, lf_n, nd_n, T_n, F_n, c0...)` and `(s_n, lf_n, nd_n, T_n, F_n, c1...)`;
  - `λ_step(s_s, lf_s, nd_s, T_s, F_s, b_1, ..., b_N, k_st)` computes `disp ← (hflag lf_s nd_s)` and tail-calls `(disp s_s lf_s nd_s T_s F_s b_1 ... b_N k_st)`;
  - `λ_top` binds `v_T`, `v_F`, `v_leaf`, `v_node`, `v_step` **once** via `Inner-CEval` continuation calls `((λ_γ(v) body) ulam)` and invokes `(v_step v_step v_leaf v_node v_T v_F b_init_1 ... b_init_N (λ(ans) (k_top ans)))`.
- Result: a **100% genuine, finite, acyclic, alphatized, pairwise-distinct-label multi-argument CPS AST `pr ∈ ULam`** of size $O(n_0^2)$ with **literally $H? = \emptyset$** under Definition 1.1, zero dependence on unformalized `define`/`letrec`, and the exact same strong-induction proof!
- **Update `verify.py` accordingly:** Represent both Theorem 1 and Theorem 2 programs as genuine single-root finite ASTs (`pr ∈ ULam`), add a structural AST validator checking pairwise-distinct labels, alphatization, no-`call/cc`, and exact Def. 1.1 `LV(ψ)`/`S?`/`H?`, and implement `Inner-CEval` in `run_cfa2` (currently `verify.py` L257 raises `AssertionError` on `Inner-CEval`).

---

## 4. Verification of All Mathematical Arguments (Sound Pending AST Fix)

Once expressed as genuine finite ASTs via the fixes above, every proof step in `PROOF.md` is sound:
- **Theorem 1 Boolean algebra & clause check:** Verified all 8 truth combinations of `(ℓ_0, ℓ_1, ℓ_2)`: `x1 = ¬ℓ_0`, `n12 = ¬ℓ_0 ∧ ¬ℓ_1`, `n123 = (q_2 n12) = ¬ℓ_0 ∧ ¬ℓ_1 ∧ ¬ℓ_2`, `o123 = ℓ_0 ∨ ℓ_1 ∨ ℓ_2`. Verified Dubé merger (`H? = {f_m}`), stack-filter splitting on `S?(x_i)` yielding exact $2^n$-frame bijection with assignments, non-interference across shared combinator summaries, global-heap preservation (confirmed in clean-room test), and `ETH` + Sparsification $2^{\Omega(N)}$ bound. Also confirmed in clean-room test that disabling stack filtering causes `UNSAT` to produce a spurious `Final` state (`unsat_nosf=1`), validating `PROOF.md`'s remark that Theorem 1 relies essentially on stack filtering.
- **Theorem 2 `EXPTIME`-completeness:** Verified `EXPTIME` membership ($|\widehat{\mathit{UApply}}| \le n \cdot 2^{2n^2}$, total time $2^{O(n^2)}$), `ASPACE(n) = EXPTIME` normalization, minimal-height accepting tree depth $\le 2^K - 1$, $O(n_0 \log n_0) \subseteq O(n_0^2)$ CPS circuit sizes (multiplexer, per-cell head comparator, $K$-bit ripple-borrow clock decrement), strong induction on countdown clock $t \in \{0, \dots, 2^K - 1\}$, exact `TCallers`/`Callers`/`Summary` non-interference even when children collide (`c0 == c1` or shared subproblems), and simultaneous validity with/without stack filtering, per-state/global heaps, and summary reuse.
- **§5.5 exponent arithmetic & Dubé splitting:** All intermediate and final exponents ($O(n^7 \cdot 2^{10n^2 + 6n})$) and Dubé frame counts `[2, 4, 8, 16, 32, 64]` match VoR p. 18 verbatim.

---

## 5. Non-Blocking Minor Nits

1. **Loop-order wording mismatch in Theorem 1 (`PROOF.md` L69–72 vs. L87 & `verify.py` L295–303):** Step 2 (L69–72) writes a single `for i = 1..n` loop interleaving `x_i`, `sp_i`, `nx_i`, whereas invariant item 3 (L87) says *"after all $n$ splits, the reachable continuation-entry states entering the negation block..."* (matching `verify.py`'s three sequential loops). Aligning Step 2 with the three sequential loops (or updating L87) removes the minor mismatch.
2. **Edge case $s = 1$ in Theorem 2 (`PROOF.md` L112):** If $s = c \cdot n_0 = 1$, $\lceil \log_2 s \rceil = 0$; writing $\max(1, \lceil \log_2 s \rceil)$ avoids a $0$-bit head index.
3. **`ast_self_audit` `banned` set (`verify.py` L12):** `banned` omits `'__import__'` (0 occurrences exist in `verify.py`; harmless nit).

---

## 6. Mechanical Verification, AST Audit & Clean-Room Receipts

### 6.1 `verify.py` Execution & Independent AST Audit
- Command: `.venv/bin/python -B -W error targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py` (exit `0`).
- Verbatim stdout (exact match to `TARGET.md` and `PROOF.md`):
  ```text
  AST_SELF_AUDIT=PASS nodes=4282 | CFA2_BOUNDS_OK n_checked=6 dube_frames=[2, 4, 8, 16, 32, 64]
  CLEAN_VS11_CFA2_LB_OK UNARY_3SAT_SAT fin=1 heap=['f_m'] seen=568 | UNARY_3SAT_UNSAT1 fin=0 seen=176 | UNARY_3SAT_UNSAT2 fin=0 | MULTI_ALT_ZERO_HEAP=['lam_F', 'lam_F', 'lam_T', 'lam_T'] no_stack_filter=['lam_F', 'lam_F', 'lam_T', 'lam_T'] | ALL_CHECKS_PASSED
  ```
- Independent AST audit: `lines=478`, `nodes=4282`, `imports=['ast', 'sys']`, `froms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=[]`, `opens=[7]` (single `open` call in `ast_self_audit`), zero banned builtins, zero floats/divisions/mods/powers/shifts/bitwise/random. All audited keyword occurrences match `TARGET.md` and `PROOF.md` line-for-line.

### 6.2 Independent VoR-Exact Clean-Room Script (`/tmp/aud2_vs11/clean_audit2.py`)
- Implemented a zero-shared-code Fig. 1 / Def. 1.1 / Fig. 7 / Fig. 8 `CFA2` interpreter accepting ONLY validated finite, acyclic, alphatized, pairwise-distinct-label single-root ASTs (`pr ∈ ULam`) with exact lexical-scope `LV(ψ)`/`S?`/`H?` and full `Inner-CEval` + global-heap + no-stack-filter support.
- Verified both fixed finite-AST constructions (Theorem 1 with `λ_omega` + `Inner-CEval` binding and `H? = {f_m}` on SAT/UNSAT/global-heap/no-stack-filter; Theorem 2 with 5 self/combinator parameters + `Inner-CEval` binding and `H? = ∅` across all 4 leaf valuations under `sf`, `nosf`, and `gheap`).
- Verbatim stdout (exit `0`):
  ```text
  CLEAN_FIG1_THM1_FIXED_OK sat=1 sat_gheap=1 unsat=0 unsat_gheap=0 unsat_nosf=1 heap=['f_m']
  CLEAN_MULTI_THM2_FIXED_OK sf=['lam_F', 'lam_F', 'lam_T', 'lam_T'] nosf=['lam_F', 'lam_F', 'lam_T', 'lam_T'] gheap=['lam_F', 'lam_F', 'lam_T', 'lam_T'] heap=[]
  ALL_AUDIT2_VS11_CLEAN_CHECKS_DONE
  ```

### 6.3 Markdown Hygiene & Workspace Cleanliness
- `TARGET.md`: `bt=290` (even), raw & stripped `$$=0`, `$=36` (even); YAML `owner: scout-1` only.
- `PROOF.md`: `bt=400` (even), raw & stripped `$$=12`, `$=688` (even), `0` leaks, `0` `notes/` or `#seq` references.
- Temporary directory `/tmp/aud2_vs11/` deleted; `0` `__pycache__`/`.pyc`; `TARGET.md`, `PROOF.md`, `verify.py` untouched; `0` commits/pushes.
