# Disproof: Removing `x ∈ linear(f)` from Rule `(R13)` Breaks Termination and Strong Improvement

**Target:** Peter A. Jonsson and Johan Nordlander, *"Positive Supercompilation for a Higher-Order Call-By-Value Language"*, *Logical Methods in Computer Science*, Vol. **6** (3:5), 2010, pp. 1–39 (§8.1, p. 29 & Figure 6, p. 11; `doi:10.2168/LMCS-6(3:5)2010`, `arXiv:1005.5278v2`, VoR PDF `368,900` bytes, `39` pp., SHA-256 `466cd9ca597575cd33d812836d0f3e8bc68f25ac814c8020b01231db7ccb5934`).

**Result (`NO`):** Dropping the linearity guard `x ∈ linear(f)` from rule `(R13)` (referred to as `R14` in §8.1 p. 29; see editorial note below) yields a modified driving algorithm $\mathcal{D}'$ that **refutes both** main correctness properties proved in Section 5:
1. **Theorem 5.13 (Termination, p. 18) is FALSE:** the valid closed untyped term $\Omega = (\lambda x.\ x\ x)(\lambda x.\ x\ x)$ causes $\mathcal{D}'$ to enter an exact 2-step cycle (whereas original `(R13)` terminates cleanly in 4 rule-stages / `7` recursive calls to $\mathcal{D}$).
2. **Lemma 5.11 (Strict weight decrease, p. 18) is FALSE:** the first-order recursion-free term $\mathtt{let}\ x = g\ 0\ 1\ \mathtt{in}\ (x \oplus x) \oplus x$ strictly increases Definition 5.1 weight from `19` to `26`.
3. **Theorem 5.28 (Soundness = strong improvement $\trianglerighteq_s$, p. 21) is FALSE:** even on **closed, simply-typed, everywhere-terminating** programs obeying the literal pattern grammar `p ::= n | k x` (Figure 2, p. 8) and `KCase` (Figure 5, p. 9), $\mathcal{D}'$ produces an **exponential** call-count blowup ($2^{n+1} - 1$ vs. $n + 1$ calls for `Global` and `App`; `63` vs. `6` at $n = 5$), and open terms $e_2, e_3$ fail strong improvement with `2` vs. `3` and `2` vs. `4` calls (`5` vs. `6` total steps).

We also pinpoint the exact slip in **Appendix A.13.1 (p. 38)** that implicitly assumes single evaluation of `e`.

---

## 1. Exact Statement, Definition of "Soundness", and Rule-Number Erratum

In §8.1 (p. 29, verbatim):
> *"We believe that the linearity restriction of rule R14 is not necessary for the soundness of our transformation, but have not yet found a way to prove this. This is a natural topic for future work..."*

In Figure 6 (p. 11), rule `(R14)` is the `letrec`-binding rule (which has no linearity guard), whereas the rule carrying `x ∈ linear(f)` is **`(R13)`**:
$$\mathcal{D}\llbracket \mathtt{let}\ x = e\ \mathtt{in}\ f \rrbracket_{R, G, \rho} = \begin{cases} \mathcal{D}\llbracket R\langle [e/x]f \rangle \rrbracket_{\square, G, \rho} & \text{if } x \in \mathrm{strict}(f) \text{ and } x \in \mathrm{linear}(f), \\ \mathtt{let}\ x = \mathcal{D}\llbracket e \rrbracket_{\square, G, \rho}\ \mathtt{in}\ \mathcal{D}\llbracket R\langle f \rangle \rrbracket_{\square, G, \rho} & \text{otherwise.} \end{cases}$$

Let **`(R13')`** denote `(R13)` with `and x ∈ linear(f)` deleted (keeping `if x ∈ strict(f)`), and let $\mathcal{D}'$ denote Figure 6 + Figure 8 with `(R13)` replaced by `(R13')`.

In Section 5, "soundness" of the transformation is formally stated as **Theorem 5.28** (strong improvement):
$$R\langle e \rangle \trianglerighteq_s \rho\bigl(\mathcal{D}\llbracket e \rrbracket_{R, G, \rho}\bigr),$$
where Definition 5.15 defines $e \trianglerighteq e'$ iff for every closing context $C$, if $C[e]$ terminates using $n$ function calls, then $C[e']$ also terminates using **at most $n$ function calls**, and $e \trianglerighteq_s e'$ iff $e \trianglerighteq e'$ and $e \cong e'$ (Def. 5.14).

| Paper Result (Section 5) | Status under `(R13')` | Witness |
| :--- | :---: | :--- |
| **Theorem 5.13** (Termination of $\mathcal{D}'$) | **FALSE** | Closed untyped $\Omega = (\lambda x.\ x\ x)(\lambda x.\ x\ x)$ (`2`-step cycle) |
| **Lemma 5.11** (Strict weight decrease) | **FALSE** | `let x = g 0 1 in (x ⊕ x) ⊕ x` (weight `19 → 26`) |
| **Theorem 5.28** (Strong improvement $\trianglerighteq_s$) | **FALSE** | Open $e_2$ (`2` vs. `3` calls), $e_3$ (`2` vs. `4` calls, `5` vs. `6` steps); closed simply-typed Peano `P_exp` (`2^{n+1}-1` vs. `n+1` calls) |
| Weak contextual equivalence $\cong$ (on terminating/typed runs without improvement) | **Not settled** | See Scope and Non-Claims (§6) |

---

## 2. Disproof of Theorem 5.13 (Termination) and Lemma 5.11 (Weight Decrease)

### 2.1 Theorem 5.13 fails: $\Omega$ loops in 2 steps

Figure 2 (p. 8) defines an **untyped** language with no type restriction in Sections 3–5 or Appendix A. The closed expression
$$\Omega := (\lambda x.\ x\ x)(\lambda x.\ x\ x)$$
satisfies $\mathrm{fv}(\Omega) = \emptyset$ and $\mathrm{fn}(\Omega) = \emptyset$, and is a valid program with $G = \emptyset$, $\rho = \emptyset$, and $R = \square$.

- **With original `(R13)` (`x ∈ linear(f)` retained):**
  1. `(R9)`: $\mathcal{D}\llbracket \Omega \rrbracket_{\square, \emptyset, \emptyset} = \mathcal{D}\llbracket \mathtt{let}\ x = (\lambda x.\ x\ x)\ \mathtt{in}\ x\ x \rrbracket_{\square, \emptyset, \emptyset}$.
  2. `(R11)`/`(R12)` do not match ($\lambda x.\ x\ x$ is neither an integer nor a variable).
  3. `(R13)`: $x \in \mathrm{strict}(x\ x) = \{x\}$, but $x \notin \mathrm{linear}(x\ x)$ (two occurrences of $x$). Takes the `otherwise` branch: $\mathtt{let}\ x = \mathcal{D}\llbracket \lambda x.\ x\ x \rrbracket_{\square, \emptyset, \emptyset}\ \mathtt{in}\ \mathcal{D}\llbracket x\ x \rrbracket_{\square, \emptyset, \emptyset}$.
  4. `(R6)`, `(R5)`, `(R2)` return $\mathtt{let}\ x = \lambda x.\ x\ x\ \mathtt{in}\ x\ x$ (**terminates cleanly in 4 rule-stages / `7` recursive calls to $\mathcal{D}$**: `R9, R13, R6, R5, R2, R5, R2`).

- **With `(R13')` (`x ∈ linear(f)` removed):**
  1. `(R9)`: $\mathcal{D}'\llbracket \Omega \rrbracket_{\square, \emptyset, \emptyset} = \mathcal{D}'\llbracket \mathtt{let}\ x = (\lambda x.\ x\ x)\ \mathtt{in}\ x\ x \rrbracket_{\square, \emptyset, \emptyset}$.
  2. `(R13')`: since $x \in \mathrm{strict}(x\ x) = \{x\}$ (Fig. 7: $\mathrm{strict}(f\ e) = \mathrm{strict}(f) \cup \mathrm{strict}(e)$), inlines to
     $$\mathcal{D}'\llbracket [(\lambda x.\ x\ x)/x](x\ x) \rrbracket_{\square, \emptyset, \emptyset} = \mathcal{D}'\llbracket (\lambda x.\ x\ x)(\lambda x.\ x\ x) \rrbracket_{\square, \emptyset, \emptyset} = \mathcal{D}'\llbracket \Omega \rrbracket_{\square, \emptyset, \emptyset}.$$

This is an exact 2-step infinite cycle $\Omega \to \mathtt{let}\ x = (\lambda x.\ x\ x)\ \mathtt{in}\ x\ x \to \Omega$, refuting Theorem 5.13. $\square$

### 2.2 Lemma 5.11 fails (first-order recursion-free term)

Under Definition 5.1 (p. 14), initial variables, integers, and function names have weight `2`, and $|s(e_1, \dots, e_n)| = 1 + \sum_i |e_i|$. For $e_w := \mathtt{let}\ x = g\ 0\ 1\ \mathtt{in}\ (x \oplus x) \oplus x$:
- $|g\ 0| = 1 + 2 + 2 = 5$ and $|g\ 0\ 1| = 1 + 5 + 2 = 8$.
- LHS weight: $|e_w| = 1 + |x| + |g\ 0\ 1| + |(x \oplus x) \oplus x| = 1 + 2 + 8 + (1 + (1 + 2 + 2) + 2) = 19$.
- RHS weight: $|((g\ 0\ 1) \oplus (g\ 0\ 1)) \oplus (g\ 0\ 1)| = 1 + (1 + 8 + 8) + 8 = 26 > 19$.
- Memoization list $\rho$ is unchanged ($|\rho| = 0$ on both sides).

Thus the lexicographic measure $(N - |\rho|, |R\langle e \rangle|, |e|)$ strictly increases, refuting Lemma 5.11. $\square$

*(Side observation on original `(R13)`: under the paper's extended linearity rule for `case` on p. 9—allowing a variable in multiple branches if absent from the scrutinee—the term $\mathtt{let}\ x = g\ 0\ 1\ 2\ \mathtt{in}\ \mathtt{case}\ z\ \mathtt{of}\ \{0 \to x;\ 1 \to x\}$ satisfies both $x \in \mathrm{strict}$ and $x \in \mathrm{linear}$, yet original `(R13)` increases Definition 5.1 weight from `25` to `29`. Under n-ary Definition 4.1 `apply`, the weights likewise strictly increase: `18 → 23` and `23 → 25`.)*

---

## 3. Disproof of Theorem 5.28 (Strong Improvement $\trianglerighteq_s$)

Under Figure 5 (p. 9), function-call reductions are `(App)` and `(Global)`.

### 3.1 Open counterexamples ($e_2$ and $e_3$)

Take $G = \emptyset$, $\rho = \emptyset$, $R = \square$, and closing context $C[\cdot] := (\lambda g.\ [\cdot])(\lambda z.\ z)$:

1. **$e_2 := \mathtt{let}\ x = g\ 0\ \mathtt{in}\ (x \oplus x)$:** Original `(R13)` leaves $e_2$ unchanged. `(R13')` fires ($x \in \mathrm{strict}(x \oplus x) = \{x\}$), followed by `(R8)` ($(g\ 0) \oplus (g\ 0)$ is annoying, p. 10), `(R5)`, `(R1)`, returning $e'_2 = (g\ 0) \oplus (g\ 0)$.
   - $C[e_2]$ evaluates to `0` in **`2` calls** (`4` total steps: `App`, `App`, `Let`, `Arith`).
   - $C[e'_2]$ evaluates to `0` in **`3` calls** (`4` total steps: `App`, `App`, `App`, `Arith`).
   Hence $e_2 \not\trianglerighteq e'_2$, so $e_2 \not\trianglerighteq_s e'_2$.

2. **$e_3 := \mathtt{let}\ x = g\ 0\ \mathtt{in}\ (x \oplus x) \oplus x$:** `(R13')` yields $e'_3 = ((g\ 0) \oplus (g\ 0)) \oplus (g\ 0)$.
   - $C[e_3]$ evaluates to `0` in **`2` calls and `5` total steps**.
   - $C[e'_3]$ evaluates to `0` in **`4` calls and `6` total steps**.
   Hence $e_3 \not\trianglerighteq_s e'_3$ under both function-call count and total reduction-step count. $\square$

### 3.2 Closed, simply-typed, terminating exponential-blowup counterexample

Even restricting to **closed, simply-typed, everywhere-terminating** programs using the literal constructor-pattern syntax `p ::= n | k x` (Figure 2, p. 8) and `KCase` (Figure 5, p. 9), Theorem 5.28 fails with **exponential** asymptotic blowup.

Let $Z$ (nullary) and $S$ (unary) be Peano constructors in $K$, and define
$$G := \bigl\{\bigl(f,\; \lambda n.\ \mathtt{case}\ n\ \mathtt{of}\ \{Z \to 0;\ S\ m \to \mathtt{let}\ x = f\ m\ \mathtt{in}\ x \oplus x\}\bigr)\bigr\}.$$
Here $f : \mathsf{Nat} \to \mathsf{Int}$ is closed ($\mathrm{fv}(f) = \emptyset$) and terminates with value `0` on every $S^n Z$. Driving $\mathcal{D}'\llbracket f \rrbracket_{\square, G, \emptyset}$:

1. `(R3)` / $\mathcal{D}_{\mathrm{app}}(f)$ rule `(4)` sets $\rho' = [(h_0, f)]$ and drives the body of $f$ under $R = \square$.
2. `(R6)`, `(R15)` recurse into the $S\ m$ branch $\mathcal{D}'\llbracket \mathtt{let}\ x = f\ m\ \mathtt{in}\ x \oplus x \rrbracket_{\square, G, \rho'}$.
3. `(R13')` ($x \in \mathrm{strict}(x \oplus x) = \{x\}$) inlines to $\mathcal{D}'\llbracket (f\ m) \oplus (f\ m) \rrbracket_{\square, G, \rho'}$.
4. `(R8)`, `(R10)`, `(R3)` focus on $f$ in context $(\square\ m) \oplus (f\ m)$. Since $f \unlhd (f\ m) \oplus (f\ m)$ (Def. 4.2), rule `(3)` splits into $y_1 \oplus y_2$ with subterms $(f\ m, f\ m)$.
5. Each $\mathcal{D}'\llbracket f\ m \rrbracket_{\square, G, \rho'}$ splits via rule `(3)` into $y_a\ y_b$ with subterms $(f, m)$, and $\mathcal{D}'\llbracket f \rrbracket_{\square, G, \rho'}$ folds via rule `(1)` to $h_0$, producing $h_0\ m \oplus h_0\ m$.
6. Returning to step 1, no subterm embeds $f$ and $h_0 \in \mathrm{fn}$, so rule `(4b)` outputs
   $$\mathcal{D}'\llbracket f \rrbracket_{\square, G, \emptyset} = \mathtt{letrec}\ h_0 = \lambda n.\ \mathtt{case}\ n\ \mathtt{of}\ \{Z \to 0;\ S\ m \to h_0\ m \oplus h_0\ m\}\ \mathtt{in}\ h_0,$$
   whereas original `(R13)` retains `let x = h_0 m in x ⊕ x` ($h_{\mathrm{lin}}$).

In the closed context $C_n[\cdot] := [\cdot]\ (S^n Z)$ (both returning `0`):
- **Direct `Global`+`App` evaluation:** $f$ and $h_{\mathrm{lin}}$ take $n + 1$ `Global` and $n + 1$ `App` steps (`2(n + 1)` total calls: `[2, 4, 6, 8, 10, 12, 14]` for $n = 0..6$; `6` `Global` at $n = 5$). By contrast, $h_0$ takes $2^{n+1} - 1$ `Global` and $2^{n+1} - 1$ `App` steps ($2^{n+2} - 2$ total calls: **`[2, 6, 14, 30, 62, 126, 254]`** for $n = 0..6$; `63` `Global` at $n = 5$).
- **Literal Definition 3.1 `letrec`/`fix` desugaring (`fix = λf. f (λn. fix f n)`):** $h_{\mathrm{lin}}$ takes `5n + 6` calls (`[6, 11, 16, 21, 26]` for $n = 0..4$), while $h_0$ takes `10 · 2^n - 4` calls (**`[6, 16, 36, 76, 156]`** for $n = 0..4$).

Thus $f \not\trianglerighteq h_0$, hence $f \not\trianglerighteq_s h_0$, refuting Theorem 5.28 even on closed, simply-typed, terminating programs. $\square$

---

## 4. Exact Slip in Appendix A.13.1 (p. 38)

In Appendix A.13.1 (*"Case: $x \in \mathrm{strict}(f)$"*, p. 38, verbatim):
> *"Evaluating the input term yields $\mathcal{R}\langle \mathtt{let}\ x = e\ \mathtt{in}\ f \rangle \mapsto^r \mathcal{R}\langle \mathtt{let}\ x = v\ \mathtt{in}\ f \rangle \mapsto \mathcal{R}\langle [v/x]f \rangle \mapsto^s \mathcal{E}\langle v \rangle$, and evaluating the input to the recursive call yields: $\mathcal{R}\langle [e/x]f \rangle \mapsto^s \mathcal{E}\langle e \rangle \mapsto^r \mathcal{E}\langle v \rangle$."*

This assumes `e` is evaluated **only once** inside $\mathcal{R}\langle [e/x]f \rangle$, which fails whenever `x ∉ linear(f)` (e.g., for $f = x \oplus x$, $[e/x]f = e \oplus e \mapsto^r v \oplus e \mapsto^r v \oplus v$), breaking the claimed cost equivalence and blocking the appeal to Lemma 5.21 and Theorem 5.27 (Local Improvement Theorem).

---

## 5. Verification Summary

Pure-integer script `verify.py` (`imports=['ast', 'sys']`, `binops=['Add', 'Sub']`, `augops=[]`, `unops=['Not']`, `fconsts=0`, `open_calls=1`, `opens=[32]`, `nodes=8015`; exact AST keyword lines: `open` at `32, 57, 841` plus comment word at `741`, `float` and `complex` at `49`, `pow`/`eval`/`exec` empty) implements Figures 5–8, Definitions 3.1, 4.2, 4.4, and 5.1 faithfully and checks every witness above.

Verbatim stdout (`.venv/bin/python -B -W error -u verify.py`, run from this target directory, exit `0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=8015
CLEAN_JN10_R13_DISPROOF_OK omega_cycle=2 weight=19_to_26 case_lin_weight=25_to_29 e2_calls=2_vs_3 e3_calls=2_vs_4 e3_steps=5_vs_6 pexp_n5_global=6_vs_63 pexp_calls=[2, 6, 14, 30, 62, 126, 254] fix_lin=[6, 11, 16, 21, 26] fix_nolin=[6, 16, 36, 76, 156]
ALL_CHECKS_PASSED
```

---

## 6. Scope and Non-Claims

- **Refuted:** Theorem 5.13 (termination), Lemma 5.11 (weight decrease), and Theorem 5.28 (strong improvement $\trianglerighteq_s$, the paper's stated soundness theorem) under `(R13')`.
- **Not established or refuted:** Plain weak contextual equivalence $\cong$ (Definition 5.14, ignoring function-call cost) restricted to typed, terminating inputs where $\mathcal{D}'$ terminates. Locally, `x ∈ strict(f)` preserves $\cong$ for pure deterministic CBV; globally, Theorem 5.28 routes recursive folding through Sands' Improvement Theorem, which requires non-increasing cost $\trianglerighteq$, so proving global $\cong$ would require a distinct argument (e.g., a Kleene-approximant denotational invariant).
- **Prior-art residual:** Jonsson's 2011 PhD thesis (*Time- and size-efficient supercompilation*, Luleå Univ. of Technology, `diva2:997995`) and *PEPM 2011* (`10.1145/1929501.1929507`, `diva2:1013417`) were not directly accessible (JS-shell HTML / closed ACM DL).
- This disproof and `verify.py` are **not externally peer reviewed** and **not formalized in Lean 4**.
