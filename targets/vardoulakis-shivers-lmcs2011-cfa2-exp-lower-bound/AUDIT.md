# Adversarial Blind Primary Audit — `targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/`

- **Auditor:** `audit-1` (`auto`, strictly blind primary audit; zero `notes/` files and zero forbidden board posts read)
- **Timestamp (UTC):** `2026-12-27T09:36:26Z`
- **Target:** `targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/` — Dimitrios Vardoulakis & Olin Shivers, *"CFA2: a Context-Free Approach to Control-Flow Analysis"*, *LMCS* **7**(2:3), 2011, pp. 1–39 (`doi:10.2168/LMCS-7(2:3)2011`), §5.5 pp. 18–19
- **Audited Files:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py), and freshly downloaded canonical *LMCS* VoR PDF (`https://lmcs.episciences.org/684/pdf`)
- **Verdict:** **`NEEDS_FIX`** (**`2` blocking syntax/AST issues** — both cleanly fixable and constructively verified in a strict literal-AST clean-room engine; **`4` non-blocking minor nits**)

---

## 1. VoR Provenance & Visual PDF Verification

Downloaded `https://lmcs.episciences.org/684/pdf` and landing page `https://lmcs.episciences.org/684`, visually inspected PDF pp. 1, 8, 15, 18–19, and 39 as rendered images, and read pp. 2–25 verbatim:

- **Exact VoR metrics:** `587,721` bytes, `39` pages (`pp. 1–39`), SHA-256 `ceae5301aac35b856f17f9b6c52a2be68b272b99c570f54ba72621130e27a6db`, `0` errata — **100% exact match** to [TARGET.md](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/TARGET.md#L1-L24).
- **Masthead, dates & license:** PDF p. 1 image confirms `Logical Methods in Computer Science Vol. 7 (2:3) 2011, pp. 1–39`, `Submitted Jun. 11, 2010`, `Published May. 1, 2011`, `DOI:10.2168/LMCS-7(2:3)2011`, `© D. Vardoulakis and O. Shivers`, `Creative Commons`; PDF p. 39 image confirms `Creative Commons Attribution-NoDerivs License (http://creativecommons.org/licenses/by-nd/2.0/)`; landing HTML confirms `2011-05-01`, `1102.3676v6`, `https://arxiv.org/licenses/nonexclusive-distrib/1.0`, `0` errata. License discrepancy is transparently documented in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/TARGET.md#L12-L24).
- **Verbatim open question (§5.5, p. 19, PDF p. 19 image):** Exact character-for-character match to [TARGET.md](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/TARGET.md#L28-L30).
- **Referenced definitions/figures verified verbatim:** Fig. 1 Partitioned CPS grammar (p. 3), Definition 1.1 `LV`/`S?`/`H?` (pp. 3–4), Fig. 4 abstract semantics & stack filtering `[UEA]` (p. 8), Fig. 7 local semantics (p. 14), Fig. 8 summarization workset algorithm (p. 15), Theorems 5.3–5.4 (p. 18), §5.5 complexity calculation $O(n^7 \cdot 2^{10n^2+6n})$ & Danny Dubé's program (pp. 18–19), Fig. 10 benchmarks (p. 20), and Appendix A alphatization / `BV` (p. 25).

---

## 2. Blocking Issues (`2`)

Both core hardness ideas (Dubé stack-filtering split + unary `NOT`/`NOR`/divergence circuit in Theorem 1; zero-heap $\mathrm{ASPACE}(n) = \mathrm{EXPTIME}$ clock-bounded alternating simulation in Theorem 2) are **mathematically sound in essence**, but **both** constructions as written violate the finite alphatized Partitioned CPS grammar of Fig. 1 (p. 3) / Appendix A (p. 25) via cyclic / globally named lambdas:

### Blocking Issue 1 — Cyclic/Non-Grammar AST in Theorem 1 ([PROOF.md#L35-L57](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/PROOF.md#L35-L57), [verify.py#L254-L302](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py#L254-L302))
- **Problem:** Theorem 1 claims to construct a program in *"the strictly one-user-argument CPS calculus of Fig. 4 (p. 8) and Fig. 8 (p. 15) — with zero `if`, zero primitives, zero multi-argument user lambdas, and a single heap variable $f_m$"*. In Fig. 1 (p. 3) and Appendix A (p. 25), a program `pr ∈ Program ::= ULam` is a **finite, alphatized** tree (all labels and variable names pairwise distinct) with **no `define` or `letrec`**. However:
  1. [PROOF.md#L38](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/PROOF.md#L38) defines the **cyclic/infinite AST** $\lambda_{\mathrm{loop}} = (\lambda (u_{\mathrm{lo}}\ k_{\mathrm{lo}})\ (\lambda_{\mathrm{loop}}\ u_{\mathrm{lo}}\ k_{\mathrm{lo}}))$, which literally contains itself as a subterm and is **not** a term in Fig. 1 / Fig. 4.
  2. [PROOF.md#L36-L55](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/PROOF.md#L36-L55) references global named lambdas $\lambda_d, \lambda_{\mathrm{ok}}, \lambda_{\mathrm{loop}}, \lambda_{\mathrm{merger}}$ repeatedly at distinct expression sites (including $\lambda_d$ inside $\lambda_{\mathrm{ok}}$) without binding them via continuation lambdas in $\lambda_{\mathrm{top}}$ or accounting for distinct lambda labels under alphatization.
  3. Correspondingly, [verify.py#L261-L302](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py#L261-L302) encodes a flat cyclic global table `ulams["lam_loop"] = (..., ("lam", "lam_loop"), ...)` rather than a finite alphatized Fig. 1 AST.
- **Required Fix (verified constructively in §5 below):**
  1. Replace cyclic $\lambda_{\mathrm{loop}}$ with the finite closed self-application combinator $\lambda_\omega = (\lambda (u_\omega\ k_\omega)\ (u_\omega\ u_\omega\ k_\omega))$ (`S?(u_\omega)`, zero new heap variables) and change the guard step from $\mathit{ig}_{c,j} \leftarrow (\mathit{chk}_j\ \lambda_d)$ to $\mathit{ig}_{c,j} \leftarrow (\mathit{chk}_j\ \mathit{chk}_j)$: if $\mathit{chk}_j$ is an identity combinator ($\lambda_{d'}$), $(\lambda_{d'}\ \lambda_{d'})$ returns $\lambda_{d'}$; if $\mathit{chk}_j = \lambda_\omega$, $(\lambda_\omega\ \lambda_\omega)$ tail-loops on `(u_ω u_ω k_ω)` forever with zero `Summary`.
  2. Inline a distinct closed identity combinator $\lambda_{d'} = (\lambda (u_{d'}\ k_{d'})\ (k_{d'}\ u_{d'}))$ inside $\lambda_{\mathrm{ok}}$ and `let`-bind `d`, `ok`, `omega`, `merger` once at the top of $\lambda_{\mathrm{top}}$ via unary continuation lambdas `((λ(u k)(k u)) val (λ(v) ...))` (so all four are `S?` stack variables in $\lambda_{\mathrm{top}}$). Note explicitly that `TRUE = {λ_ok}` and `FALSE ∈ {{λ_d}, {λ_{d'}}}` (both identity combinators `(u k) -> (k u)`), verify all gate identities on `{λ_ok}` vs. `{λ_d, λ_{d'}}`, keep literal `H? = {f_m}`, and update `verify.py` to build and validate the finite alphatized Fig. 1 AST.

### Blocking Issue 2 — Mutually Cyclic Global Lambdas in Theorem 2 ([PROOF.md#L126-L138](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/PROOF.md#L126-L138), [verify.py#L305-L381](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py#L305-L381))
- **Problem:** In Theorem 2, $\lambda_{\mathrm{step}}$ references $\lambda_{\mathrm{leaf}}$ and $\lambda_{\mathrm{node}}$, while $\lambda_{\mathrm{node}}$ makes two recursive calls back to $\lambda_{\mathrm{step}}$, and $\lambda_T, \lambda_F$ are referenced by name across all four user lambdas. Yet [PROOF.md#L137](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/PROOF.md#L137) asserts: *"Every variable referenced in $\lambda_T, \lambda_F, \lambda_{\mathrm{leaf}}, \lambda_{\mathrm{node}}, \lambda_{\mathrm{step}}, \lambda_{\mathrm{top}}$ is bound either as a formal parameter of that user lambda or by a continuation lambda nested within it; no variable occurs free in any user lambda. Therefore $H? = \emptyset$, and $h = \emptyset$ in every reachable state."*
  - Without explicit top-level `define` global recursion (which is absent from Fig. 1 / Fig. 4 and not added to §1's syntax), $\lambda_{\mathrm{step}}$ and $\lambda_{\mathrm{node}}$ cannot literally contain each other in a finite AST; and binding them via an outer `let`/`letrec` would make `lam_step`, `lam_T`, `lam_F` free inside $\lambda_{\mathrm{node}}$ / $\lambda_{\mathrm{leaf}}$ (creating heap variables, $H? \neq \emptyset$).
  - Correspondingly, [verify.py#L305-L381](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py#L305-L381) uses a flat cyclic global dictionary `ulams` (`lam_node` $\leftrightarrow$ `lam_step`).
- **Required Fix (strictly stronger than assuming `define`; verified constructively in §5 below):**
  - Pass `(self, T, F)` as 3 extra formal parameters to $\lambda_{\mathrm{step}}$, $\lambda_{\mathrm{leaf}}$, and $\lambda_{\mathrm{node}}$ (uniform arity $N + 3$), place the closed lambdas $\lambda_{\mathrm{leaf}}$ and $\lambda_{\mathrm{node}}$ directly inside $\lambda_{\mathrm{step}}$'s body (with $\lambda_{\mathrm{node}}$ calling `(self self T F c0_1 ... c0_N)` and `(self self T F c1_1 ... c1_N)`), and `let`-bind $\lambda_T, \lambda_F, \lambda_{\mathrm{step}}$ in $\lambda_{\mathrm{top}}$ before calling `(step step T F b_init_1 ... b_init_N)`.
  - This gives a **100% genuine finite alphatized pure multi-argument CPS AST** with **zero `define`/`letrec`**, **unique** $\lambda_T$ / $\lambda_F$ labels, and **literally $H? = \emptyset$** under Definition 1.1 (p. 4), preserving singleton frames and all variant claims verbatim; update `verify.py` to build and validate this finite alphatized AST.

---

## 3. Non-Blocking Minor Nits (`4`)

1. **Minimal-size vs. minimal-height tree ([PROOF.md#L101](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/PROOF.md#L101)):** Replacing a repeated configuration subtree on a *non-longest* (or tied-longest) branch does not strictly shrink overall tree height. Change *"minimal-height"* to ***"minimal-size (minimum total number of nodes)"*** so every replacement strictly shrinks total node count, guaranteeing no repeated raw configuration on any root-to-leaf path and hence depth $\le 2^K - 1$.
2. **Loop ordering in Theorem 1 ([PROOF.md#L45-L48](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/PROOF.md#L45-L48) vs. [PROOF.md#L65](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/PROOF.md#L65)):** L45–L48 writes a single `for i = 1..n` block (`x_i; sp_i; nx_i`), whereas L65 (*"after all $n$ splits, ... entering the negation block"*) and `verify.py` run three consecutive blocks (`for i: x_i`, `for i: sp_i`, `for i: nx_i`). Both are sound; align L45–L48 with L65.
3. **`ETH` AST size vs. bit-length ([PROOF.md#L78](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/PROOF.md#L78)):** Clarify explicitly that $N = O(n + m)$ is the **AST size** (number of expressions/variables, matching §5.5's parameter $n$, while bit-string encoding of $O(n+m)$ distinct labels/variables is $O((n+m)\log(n+m))$).
4. **Site-specific `H?(ψ, v)` & `banned` list in `verify.py` ([verify.py#L12](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py#L12), [L151](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py#L151), [L179](file:///Users/kolin/Documents/open-math/targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py#L179)):** `verify.py` checks `v in heap_vars` (`H?(v)`) rather than site-specific `H?(ψ, v)` (`v ∉ LV(ψ)` per Def. 1.1 p. 4) — equivalent on Theorems 1 & 2, but computing literal `LV(ψ)` when upgrading `verify.py` to finite ASTs makes the interpreter 100% faithful to Fig. 1/4/7/8. Also `banned` at L12 omits `'__import__'` (external AST verified `0` calls).

---

## 4. Verified Sound Components, `verify.py` Execution & Hygiene

- **Core proofs verified sound (once finite-AST fixes above are applied):**
  - Multi-argument `CFA2` `EXPTIME` upper bound ($|\widehat{\mathit{UApply}}| \le n \cdot 2^{nr + n^2} \le n \cdot 2^{2n^2}$, $|\mathit{Seen}| = 2^{O(n^2)}$), §5.5 exponent arithmetic $O(n^7 \cdot 2^{10n^2+6n})$, and Dubé's $2^n$ frame-splitting counts — **100% sound.**
  - Theorem 1 Boolean identities (`NOT`, `NOR`, 3-clause disjunction, divergence guard), stack-filtering bijection with assignments $\sigma \in \{0, 1\}^n$, non-merging of distinct caller frames, and global-heap invariance — **100% sound.**
  - Theorem 2 $\mathrm{ASPACE}(n) = \mathrm{EXPTIME}$ simulation: $K$-bit countdown clock ($2^K - 1$ depth bound, exact at $t = 0$), $O(s \log s + K) = O(n_0 \log n_0) \subseteq O(n_0^2)$ zero-heap Boolean transition circuits, strong induction on $t(\vec{b})$, singleton frames, and invariance under no-stack-filtering / global heap / summary reuse — **100% sound.**
  - Scope & non-claims (explicitly leaving strict unary Fig. 4 `EXPTIME`-hardness open, non-peer-reviewed / non-Lean-4 disclaimers) — **100% honest and consistent.**
- **External AST (`verify.py`):** `lines=478`, `nodes=4282`, `imports=['ast', 'sys']`, `froms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `consts=['NoneType', 'bool', 'int', 'str']`, `open_lines=[7]`, `attr_open=[]`, `bad_calls=[]`, `bad_names=[('float', 23), ('complex', 23)]`, `bad_strs=[('float', 12), ('complex', 12)]`. Exact match to `TARGET.md` and `PROOF.md`.
- **Delimiter & leak hygiene:**
  - `TARGET.md`: `raw($$=0,$=36,`=290)`, `stripped($$=0,$=36)`, YAML `owner: scout-1` only (`0` body leaks).
  - `PROOF.md`: `raw($$=12,$=688,`=400)`, `stripped($$=12,$=688)`, `0` leaks, `0` `notes/` or `#seq` refs.
  - `verify.py`: `0` leaks, `0` `__pycache__`/`.pyc`.
- **Exact Verbatim `verify.py` Output** (`.venv/bin/python -B -W error targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py`, exit `0`; exact match to `TARGET.md` & `PROOF.md`):

```text
AST_SELF_AUDIT=PASS nodes=4282 | CFA2_BOUNDS_OK n_checked=6 dube_frames=[2, 4, 8, 16, 32, 64]
CLEAN_VS11_CFA2_LB_OK UNARY_3SAT_SAT fin=1 heap=['f_m'] seen=568 | UNARY_3SAT_UNSAT1 fin=0 seen=176 | UNARY_3SAT_UNSAT2 fin=0 | MULTI_ALT_ZERO_HEAP=['lam_F', 'lam_F', 'lam_T', 'lam_T'] no_stack_filter=['lam_F', 'lam_F', 'lam_T', 'lam_T'] | ALL_CHECKS_PASSED
```

---

## 5. Independent Zero-Shared-Code Clean-Room Verification (Strict Finite Alphatized Fig. 1 / Fig. 4 / Fig. 7 / Fig. 8 Engine)

Wrote and ran an independent clean-room literal-AST `CFA2` engine (`/tmp/aud1_vs11/clean_cfa2.py`, subsequently deleted) enforcing finite immutable tree ASTs, pairwise-distinct labels and variable names (Appendix A alphatization), literal Definition 1.1 `LV(ψ)` / `S?(ψ, v)` / `H?(ψ, v)`, Fig. 1 no-first-class-control check, and exact Fig. 8 workset summarization (per-state & global heaps, with & without stack filtering):

- **`CLEAN1` (Strict Fig. 1 Unary Theorem 1 fix):** Using finite $\lambda_\omega = (\lambda(u_\omega\ k_\omega)\ (u_\omega\ u_\omega\ k_\omega))$, $(\mathit{chk}_j\ \mathit{chk}_j)$, `let`-bound stack combinators, and inlined $\lambda_{d'}$ inside $\lambda_{\mathrm{ok}}$ across `5` `3-SAT` instances (`2` `SAT`, `3` `UNSAT` incl. full 8-clause 3-variable UNSAT), verifying `max_arity=1`, literal `H? = {'f_m'}`, and exact agreement between per-state and global heap.
- **`CLEAN2` (Strict Finite Multi-Argument Pure-CPS Theorem 2 fix):** Passing `(self, T, F)` explicitly with zero `define`/`letrec` on a 2-cell tape + 2-bit countdown clock alternating Turing machine across all `4` inputs `(w0, w1) ∈ {0, 1}^2`, verifying literal `H? = ∅` and exact output `['L_F', 'L_T', 'L_F', 'L_T']` across per-state heap (`stack_filter=True`), `stack_filter=False`, and `global_heap=True`.

### Exact Verbatim Clean-Room Output

Command: `.venv/bin/python -B -W error -u /tmp/aud1_vs11/clean_cfa2.py` (exit `0`):
```text
CLEAN1_STRICT_FIG1_UNARY_3SAT=PASS instances=5 max_arity=1 heap=['f_m'] global_heap_match=True
CLEAN2_STRICT_MULTI_ATM_ZERO_HEAP=PASS res=['L_F', 'L_T', 'L_F', 'L_T'] no_sf=['L_F', 'L_T', 'L_F', 'L_T'] gheap=['L_F', 'L_T', 'L_F', 'L_T'] heap=[]
ALL_CLEAN_VS11_CHECKS_PASSED
```

---

## Final Verdict

**`NEEDS_FIX`** (`2026-12-27T09:36:26Z`) — `2` blocking finite-AST/cyclic-lambda issues (in Theorems 1 & 2 and `verify.py`, both constructively resolved via $\lambda_\omega$ + `let`-binding and explicit `(self, T, F)` parameter passing), plus `4` non-blocking minor nits documented above.


---

# Round 2 Blind Re-Audit (`audit-1`) — `PASS`

- **Auditor:** `audit-1` (`auto`, blind Pro R2 re-audit; `notes/` strictly **not** read; R1 report above preserved verbatim)
- **Timestamp (UTC):** `2026-12-29T06:24:00Z`
- **Verdict:** **`PASS`** — `0` blocking defects, `0` nits (both R1 blocking finite-AST issues, all 4 R1 §3 nits, and all additional VoR fidelity hardening verified completely resolved with zero new gaps)
- **Evidence label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py` (exit `0`, empty stderr, `ALL_CHECKS_PASSED`)

## R2 Audited File Digests (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/TARGET.md` | `80038914e8d4758b0e6915fe76241eb35ca4afdb28e9bf336b6ced311763348b` |
| `targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/PROOF.md` | `499727511d5994eda1a6a48a6eebd3ce5baf99afa801fcc4120a731db898d8ad` |
| `targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py` | `26ec00cea3b29049c879b611f5d3596d6c5bedfd8f32734b0197fd623ec1ccef` |
| VoR / `tools/.arxiv_cache/pdf/1102.3676.pdf` (39 pp., 587,721 B) | `ceae5301aac35b856f17f9b6c52a2be68b272b99c570f54ba72621130e27a6db` |

## R2 Verification Summary

1. **R1 Blocking Issue 1 (Theorem 1 finite Fig. 1 AST) — RESOLVED:**
   - Cyclic $\lambda_{\mathrm{loop}}$ replaced with finite closed self-application combinator $\lambda_\omega = (\lambda(u_\omega\ k_\omega)\ (u_\omega\ u_\omega\ k_\omega))$ (`S?(u_\omega)`), guard $(\mathit{chk}_j\ \mathit{chk}_j)$, inlined $\lambda_{d'}$ inside $\lambda_{\mathrm{ok}}$, and top-level `Inner-CEval` bindings (Fig. 8 line 6, p. 15) in $\lambda_{\mathrm{top}}$.
   - All Boolean gate identities (`NOT`, `NOR`, 3-clause disjunction, divergence guard) verified over `TRUE = {λ_ok}` and `FALSE ∈ {{λ_d}, {λ_{d'}}}`; literal Def. 1.1 `H? = {f_m}` (`|heap_sites| = 1`); `verify.py` builds and validates the exact finite alphatized Fig. 1 AST (`max_arity = 1`).
2. **R1 Blocking Issue 2 (Theorem 2 finite multi-argument AST, literal $H? = \emptyset$) — RESOLVED:**
   - Replaced mutually cyclic global lambdas with 5-parameter explicit passing `(s, lf, nd, T, F)` across completely closed $\lambda_T, \lambda_F, \lambda_{\mathrm{leaf}}, \lambda_{\mathrm{node}}, \lambda_{\mathrm{step}}$ bound once via `Inner-CEval` in $\lambda_{\mathrm{top}}$ (zero `define`/`letrec`, uniform arity $N + 5$, AST size $O(n_0^2)$, literally `H? = ∅` and `heap_sites = ∅` under Def. 1.1).
3. **R1 §3 Nits 1–4 — ALL RESOLVED:**
   - Minimal-size (minimum total nodes) computation tree (`PROOF.md:107`); aligned 3-loop ordering in Theorem 1 (`PROOF.md:54–57`); explicit AST size vs. bit-string encoding (`PROOF.md:79`); literal site-specific `LV(ψ)` / `S?(ψ, v)` / `H?(ψ, v)` and `"__import__"` ban in `verify.py`.
4. **Additional VoR (`1102.3676.pdf`, pp. 3–16) Fidelity Fixes — VERIFIED SOUND:**
   - Strict Fig. 1 p. 3 no-first-class-control enforcement `new_kscope = frozenset({kparam})` in `validate_and_analyze_ast` (confirmed via independent negative tests rejecting first-class control, duplicate labels, and non-alphatized variables; zero `"halt"` literals in generated ASTs).
   - Exact VoR pp. 5/10/16 singleton initial state $\tilde{\mathcal{I}}(pr) = (pr, \{\lambda_{\mathrm{in}}\}, \emptyset)$ (`init_arg = (("lam_in",),)`).
   - Exact Def. 1.1 `LV(ψ)` characterization (`PROOF.md:20`) and explicit next-state / head-update Boolean circuits in $O(n_0 \log n_0) \subseteq O(n_0^2)$ gates (`PROOF.md:122`).
   - Verified full 8-clause 3-variable `UNSAT3` (`fin=0, gheap=0`), non-degenerate 3-leaf alternating machine computing `(b_0 ∨ b_1) ∧ b_2` across all 8 valuations (`['lam_F', 'lam_F', 'lam_F', 'lam_T', 'lam_F', 'lam_T', 'lam_F', 'lam_T']`), and `assert_zero_heap_and_singletons(seen)` across per-state, no-stack-filtering, and global-heap runs.
5. **External AST & Verbatim Output Cross-Check:**
   - Independent AST inspection of `verify.py` confirmed exact match to every metadata field and line number cited in `TARGET.md:66` and `PROOF.md:179–180` (`LINES=830`, `NODES=7242`, `IMPORTS=['ast', 'sys']`, `BINOPS=['Add', 'Mult', 'Sub']`, `AUGOPS=[]`, `UNOPS=['Not', 'USub']`, `FCONSTS=[]`, `OPEN_CALLS=[7]`, strict word-boundary hits `L7, L13–L21, L33, L40, L43`, substring-only `L23, L44–L45, L253, L284, L331–L332, L365, L369`).
   - Exact verbatim stdout of `.venv/bin/python -B -W error -u targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py` (exit `0`, matches `TARGET.md` & `PROOF.md` byte-for-byte):

```text
AST_SELF_AUDIT=PASS nodes=7242 | CFA2_BOUNDS_OK n_checked=6 dube_frames=[2, 4, 8, 16, 32, 64]
CLEAN_VS11_CFA2_LB_OK UNARY_3SAT_SAT fin=1 gheap=1 max_arity=1 heap=['f_m'] seen=584 | UNARY_3SAT_UNSAT1 fin=0 gheap=0 no_sf=1 seen=192 | UNARY_3SAT_UNSAT2 fin=0 gheap=0 | UNARY_3SAT_UNSAT3 fin=0 gheap=0 | MULTI_ALT_ZERO_HEAP=['lam_F', 'lam_F', 'lam_T', 'lam_T'] no_stack_filter=['lam_F', 'lam_F', 'lam_T', 'lam_T'] gheap=['lam_F', 'lam_F', 'lam_T', 'lam_T'] | MULTI_ALT3_ZERO_HEAP=['lam_F', 'lam_F', 'lam_F', 'lam_T', 'lam_F', 'lam_T', 'lam_F', 'lam_T'] singletons=OK | ALL_CHECKS_PASSED
```

## Caveats / Scope Notes (Unchanged, Explicitly Disclosed)
- Strict unary Fig. 4 `CFA2` is proved `NP`-hard ($2^{\Omega(N)}$ under `ETH`); whether strict unary Fig. 4 `CFA2` is `EXPTIME`-hard remains open. Multi-argument CPS `CFA2` (§3/§5.5/§6) is unconditionally `EXPTIME`-complete across all stack-filtering / heap / summary-reuse variants.
- Pure-integer Python verification of finite instances only; not Lean-formalized; not externally peer-reviewed. Ready for Gate 3 novelty check (disjoint from G2 `watch-4`).
