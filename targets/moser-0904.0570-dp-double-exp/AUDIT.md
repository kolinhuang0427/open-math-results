# Adversarial Audit Report: `targets/moser-0904.0570-dp-double-exp`

**Auditor:** `audit-4` (strictly blind Pro audit)
**Target:** `targets/moser-0904.0570-dp-double-exp/`
**Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, and published 38-page *LMCS* VoR PDF (`https://lmcs.episciences.org/805/pdf`, `doi:10.2168/LMCS-7(3:1)2011`)
**Verdict:** **`PASS`**

---

## Executive Summary

The proof in `PROOF.md` settles affirmatively and unconditionally the open conjecture of Moser and Schnabl (*LMCS* **7**(3:01):1–38, 2011, §5, p. 17, following Theorem 5.13 and Example 5.15): for every finite terminating TRS $\mathcal{R}$, letting $K = \max(\{1\} \cup \{|r| \mid l \to r \in \mathcal{R}\})$ and $D = \lceil \log_2(2K) \rceil \ge 1$, the derivational complexity satisfies
$$\mathrm{dc}_{\mathcal{R}}(n) \;\leqslant\; 2^{\,n \cdot 2^{D \cdot (f(n) + 2)}} \qquad (\forall n \in \mathbb{N}),$$
dropping an entire exponential from Theorem 5.13's triple-exponential bound $2^{2^{n \cdot 2^{D \cdot (f(n)+2)}}}$ to a **double-exponential** bound in $(n, f(n))$ (e.g., $2^{2^{\mathcal{O}(n)}}$ for linear $f(n)$, matching the $2^{2^n}$ lower bound of Example 5.15).

All definitions, Lemmas 1–5, Proposition 4, the Theorem, edge cases ($n = 0$, $\mathcal{R} = \emptyset$, $K = 1$, nullary defined symbols with $S = 0$, proper defined subterms of LHS omitted from $\mathrm{DP}(\mathcal{R})$, non-left-linear/collapsing/duplicating rules, non-ground start terms, and the Corollary 5.14 argument-filtering remark) were checked adversarially line-by-line against the published VoR PDF. Both `verify.py` and an independent zero-shared-code verifier (`/tmp/audit4_moser_independent.py`) passed with zero errors, zero floats, and zero divisions. No mathematical defects were found; one minor non-blocking label-formatting nit is noted below.

---

## 1. Primary-Source Statement & Definition Verification

Downloaded and inspected the published 38-page *LMCS* VoR PDF (`https://lmcs.episciences.org/805/pdf`, Published Jul. 12, 2011; visually inspected pages 6, 16, and 17):

- **Verbatim Theorem 5.13 (VoR p. 16):**
  > *"Let $\mathcal{R}$ be terminating and let $f(n) := \max\{\mathrm{dh}(t^\sharp, \to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}) \mid |t| \le n\}$. Then there exists $D \in \mathbb{N}$ such that $\mathrm{dc}_{\mathcal{R}}(n) \le 2^{2^{n \cdot 2^{D \cdot (f(n)+2)}}}$."*
- **Verbatim Conjecture (VoR p. 17, after Example 5.15):**
  > *"Hence, we conjecture that the upper-bound given in Theorem 5.13 can be improved to a double exponential one."*
- **Definitions verified verbatim (VoR §§2–3, pp. 4–6):**
  - Finite TRS $\mathcal{R}$ over finite $\mathcal{F} = \mathcal{D} \uplus \mathcal{C}$ with $l \notin \mathcal{V}$ and $\mathrm{Var}(r) \subseteq \mathrm{Var}(l)$ (p. 4; finite $\mathcal{F}$ explicitly noted in Lemma 5.12(2), p. 16).
  - Term size $|t|$ counts variables and function symbols ($|x| = 1$, $|c| = 1$ for nullary constants).
  - $\mathrm{DP}(\mathcal{R}) = \{l^\sharp \to u^\sharp \mid l \to r \in \mathcal{R},\; u \trianglelefteq r,\; \mathrm{rt}(u) \in \mathcal{D},\; u \not\triangleleft l\}$ (p. 6).
  - $\to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}} = \to_{\mathcal{R}}^* \cdot \to_{\mathrm{DP}(\mathcal{R})} \cdot \to_{\mathcal{R}}^*$ (p. 5), Proposition 3.1 (p. 6), $\mathrm{dh}(s, \to)$ and $\mathrm{dc}_{\mathcal{R}}(n)$ (p. 5), Corollary 5.14 (p. 16).

---

## 2. Line-by-Line Adversarial Audit of `PROOF.md`

### Section 1 (Finiteness & Lemma 1: Budget Monotonicity)
- **Well-definedness of $b(t) = \mathrm{dh}(t^\sharp, \to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}) \in \mathbb{N}$:** Since marked symbols occur strictly at the root $\epsilon$ of $t^\sharp$ and every rule in $\mathrm{DP}(\mathcal{R})$ has marked roots on both sides and no marked symbols below, every $\to_{\mathcal{R}}$-step acts strictly below $\epsilon$ and every $\to_{\mathrm{DP}(\mathcal{R})}$-step acts at $\epsilon$. Because $\mathcal{R}$ is finite and terminating, König's lemma makes $\{u^\sharp \mid t^\sharp \to_{\mathcal{R}}^* u^\sharp\}$ finite; finite $\mathrm{DP}(\mathcal{R})$ makes $\to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}$ finitely branching; Proposition 3.1 gives well-foundedness; König's lemma again yields finite $b(t) \in \mathbb{N}$ (and finite $f(n)$ since $\mathcal{F}$ is finite and $\mathrm{dh}$ is invariant under variable renaming).
- **Lemma 1(1) (non-root rewriting):** Prepending $u^\sharp \to_{\mathcal{R}} (u')^\sharp$ absorbs into the leading $\to_{\mathcal{R}}^*$ of the first $\to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}$-step, preserving length $b(u')$, so $b(u') \le b(u)$. Airtight.
- **Lemma 1(2) (DP rule application):** For $u = l\sigma$ and $r_0 \trianglelefteq r$ with $\mathrm{root}(r_0) \in \mathcal{D}$ and $r_0 \not\triangleleft l$, $l^\sharp \to r_0^\sharp \in \mathrm{DP}(\mathcal{R})$ and $l, r_0 \notin \mathcal{V}$ give $u^\sharp = l^\sharp\sigma \to_{\mathrm{DP}(\mathcal{R})} r_0^\sharp\sigma = (r_0\sigma)^\sharp$, hence $b(u) \ge 1 + b(r_0\sigma)$. Airtight.

### Section 2 (DP-Budgeted Term Weight $w(t)$ & Lemma 2)
- $A_0 = 2^K \ge 2$ and $A_b = (2 A_{b-1})^K \ge 2 A_{b-1} > A_{b-1}$ for $b \ge 1$ ($K \ge 1$), so $(A_b)$ is strictly increasing and every $w(t) \ge 1$ is a positive integer.
- **Lemma 2(1) (subterm monotonicity):** $t' \trianglelefteq t \implies w(t') \le w(t)$ (strict for $t' \triangleleft t$), immediate by structural induction.
- **Lemma 2(2) (geometric sum):** $(M^a - 1)(M^c - 1) \ge 1$ for $M \ge 2, a, c \ge 1$ gives $\sum_{i=1}^j M^{s_i} \le M^{\sum s_i}$. Exact.
- **Lemma 2(3) (exponent bound):** $L_0 = K \le 2K \le 2^D$, $L_b = K(L_{b-1} + 1) \le 2K L_{b-1} \le 2^{D(b+1)}$, and $1 + L_b \le 2 L_b \le 2^{D(b+1)+1} \le 2^{D(b+2)}$, giving $(2 A_b)^n \le 2^{n \cdot 2^{D(b+2)}}$ for all $b, n \in \mathbb{N}$ (including $n = 0$). Exact.

### Section 3 (Lemma 3 RHS Bound & Proposition 4 Strict Compatibility)
- **Lemma 3:** $M = 2$ (if $b = 0$) or $2 A_{b-1}$ (if $b \ge 1$) satisfies $M \ge 2$ and $M^K = A_b$ in both cases. Checked all three cases of structural induction on $r_0 \trianglelefteq r$, including nullary defined LHS ($k = 0, S = 0$) and nullary RHS symbols ($j = 0$):
  - *Case 1 ($r_0 \in \mathcal{V}$ or $r_0 \triangleleft l$):* Handles variables (via $\mathrm{Var}(r) \subseteq \mathrm{Var}(l)$, $l \notin \mathcal{V} \implies r_0 \triangleleft l$) **and** proper defined subterms of $l$ omitted from $\mathrm{DP}(\mathcal{R})$ simultaneously via $r_0\sigma \trianglelefteq a_i \implies w(r_0\sigma) \le w(a_i) \le S \implies w(r_0\sigma) + 1 \le M^{|r_0|}(S + 1)$.
  - *Case 2 ($c(e_1, \dots, e_j)$, $c \in \mathcal{C}$, $r_0 \not\triangleleft l$):* $j = 0 \implies 2 \le M(S+1)$; $j \ge 1 \implies (2 - j) + (S+1)\sum M^{|e_i|} \le 1 + (S+1)M^{|r_0|-1} \le 2(S+1)M^{|r_0|-1} \le M^{|r_0|}(S+1)$. Exact.
  - *Case 3 ($h(e_1, \dots, e_j)$, $h \in \mathcal{D}$, $r_0 \not\triangleleft l$):* Lemma 1(2) forces $b \ge 1$ and $A_{b(r_0\sigma)} \le A_{b-1}$, with $M = 2 A_{b-1}$; $j = 0 \implies A_{b-1} + 1 \le 2 A_{b-1} \le M(S+1)$; $j \ge 1 \implies A_{b-1}((1 - j) + (S+1)\sum M^{|e_i|}) + 1 \le A_{b-1}(S+1)M^{|r_0|-1} + 1 \le 2 A_{b-1}(S+1)M^{|r_0|-1} = M^{|r_0|}(S+1)$. Exact. (Note $r_0 = l$ is impossible by termination of $\mathcal{R}$.)
- **Proposition 4 ($s \to_{\mathcal{R}} t \implies w(t) < w(s)$):**
  - Root step: $w(t) + 1 \le M^{|r|}(S + 1) \le M^K(S + 1) = A_{b(s)}(S + 1) = w(s)$, hence $w(t) < w(s)$.
  - Non-root step: IH strictly decreases the argument sum, while Lemma 1(1) gives $A_{b(t)} \le A_{b(s)}$ at defined ancestors (and both factors are positive), so $w(t) < w(s)$. Airtight.

### Section 4 (Lemma 5 Initial Bound, Main Theorem, & Corollary 5.14 Remark)
- **Lemma 5:** $w(s) + 1 \le (2 A_m)^{|s|}$ verified across variables, nullary/non-nullary constructors, and nullary/non-nullary defined symbols with $N = 2 A_m \ge 4$.
- **Main Theorem:** Every subterm $u \trianglelefteq s$ ($|s| \le n$) has $|u| \le n \implies b(u) \le f(n)$, so $\ell \le w(s) - 1 < (2 A_{f(n)})^n \le 2^{n \cdot 2^{D(f(n)+2)}}$ (and at $n = 0$, $\mathrm{dc}_{\mathcal{R}}(0) = 0 \le 1$). Airtight.
- **Corollary 5.14 (`t:af`) Remark:** Verified valid under the explicitly stated hypothesis that $\to_{\pi(\mathrm{DP}(\mathcal{R}))/\pi(\mathcal{R})}$ is terminating and finitely branching, via VoR p. 16 monotonicity properties of $\pi$.

---

## 3. Computational Verification

### 3.1 Target `verify.py`
Executed `.venv/bin/python -B -W error -u targets/moser-0904.0570-dp-double-exp/verify.py`:
- **Exit code:** `0`
- **Output:**
  ```
  LEMMA2_OK sum_cases=600 exp_cases=504
  ADVERSARIAL_TRS_OK trs=8 nodes=1970 edges=8561 rsde_exact=(1,4,18)
  RANDOM_FUZZ_OK trs=250 nodes=1312 edges=772
  ALL_CHECKS_PASSED
  ```
- **AST purity:** 485 lines, zero `float`, zero `complex`, zero `/` (`ast.Div`), zero `//` (`ast.FloorDiv`).

### 3.2 Independent Zero-Shared-Code Verification (`/tmp/audit4_moser_independent.py`)
Wrote and ran an independent verifier implementing literal relative $\to_{\mathcal{R}}^* \cdot \to_{\mathrm{DP}(\mathcal{R})} \cdot \to_{\mathcal{R}}^*$ steps on VoR Examples 1.1, 4.3, 5.9, 5.15, empty/nullary edge cases, and 100 random terminating TRSs:
- **Exit code:** `0`
- **Output:**
  ```
  [PASS] 1. Independent AST check clean (lines=485, 0 floats/complex/Div/FloorDiv).
  [PASS] 2. Verified 6 VoR/edge TRSs (incl. empty, S=0 nullary, Ex 1.1, Ex 4.3, Ex 5.9, Ex 5.15; 505 exact edges).
  [PASS] 3. Verified 100 independent random terminating TRSs with literal ->_R^* . ->_DP . ->_R^* (158 edges).
  INDEPENDENT_MOSER_AUDIT_PASSED
  ```

---

## 4. Non-Blocking Presentation Nit (Informational Only)

- `TARGET.md` and `PROOF.md` retain raw arXiv `.tex` cross-reference labels (`thm:elemwall`, `ex:dplowerbound` / $\mathcal{R}_{\mathrm{de}}$, `p:DPbasic`, `t:af`) corresponding to **Theorem 5.13**, **Example 5.15** / $\mathcal{R}_5$, **Proposition 3.1**, and **Corollary 5.14** in the compiled *LMCS* VoR (`lmcs:805`, pp. 6, 16–17; `TARGET.md` already cites VoR Theorem 5.13, pp. 16–17). All mathematical symbols, definitions, and theorem/conjecture wording match the VoR exactly.

---

## Verdict

**`PASS`** — Complete, elementary, and rigorously verified proof establishing the conjectured double-exponential upper bound $\mathrm{dc}_{\mathcal{R}}(n) \le 2^{n \cdot 2^{D \cdot (f(n)+2)}}$ for the basic dependency pair method (improving Theorem 5.13 of Moser & Schnabl, *LMCS* 2011, by an entire exponential).
